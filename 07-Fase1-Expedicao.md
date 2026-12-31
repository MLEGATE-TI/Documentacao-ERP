**ERP — ESPECIFICAÇÃO TÉCNICA · FASE 1 · MÓDULO 9**

**Expedição**

*Separação, aval de qualidade e embarque em três fases; transportadora real ou veículo próprio, com rastreio por trecho; custo real de frete pago à transportadora; envio multimodal como rede de trechos*

*Revisão 13 --- consolidação da revisão 119 do dicionário (documento 425; D-N1062 e D-N1064): sem entidade nova. O painel passa a 37 colunas: a situação da qualidade.*

*Revisão 12 --- consolidação da revisão 118 do dicionário (documento 423; D-N1058, D-N1060 e D-N1061): sem entidade nova. O painel passa a 36 colunas: a origem da mercadoria e o aviso de que falta a ficha de importação.*

*Revisão 11 --- consolidação da revisão 117 do dicionário (documentos 420 e 421; D-N1055 a D-N1057): **2 entidades novas**: a confirmação da entrega. O painel e a rota passam a mostrar o conserto e a transferência a embarcar.*

*Revisão 10 --- consolidação da revisão 116 do dicionário (documento 418; D-N1053 e D-N1054): **4 entidades novas** (anexo, seção 12): a restrição de circulação, com horário e contorno, e a autorização do veículo. A rota ganha hora de saída, viagem do dia e espera. O painel passa a 34 colunas. Regras HR1 a HR10.*

*Revisão 9 --- consolidação da revisão 115 do dicionário (documentos 410 a 416; D-N1035 a D-N1051): **4 entidades novas**: a coleta e a rota sugerida, com paradas e itens (anexos, seções 10 e 11), e a descrição do **painel de gerenciamento da expedição** (anexo, seção 10). O item do embarque aceita outras origens além da venda. Regras PE1 a PE16.*

*Revisão 8 — construída junto com a revisão 42 da Fase 0: tipo lógico "código (n)" definido por Alberto — todo campo que identifica algo (inscrição, documento, agência, conta, número e série de nota, matrícula, código oficial) é caractere, nunca numérico: os zeros à esquerda fazem parte do código, e o padrão pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos revistos: Codigo_Rastreio.*

*Revisão 7 — Bloco 1 (fundação) da validação geral do dicionário pedida por Alberto, construído junto com a revisão 41 da Fase 0 — vigência explícita em todas as tabelas com o trio Vigencia_Inicio/Vigencia_Fim/Motivo_Vigencia (fim inclusivo e sempre preenchido, 31/12/9999 quando indefinido) e ID da versão nos cadastros mestres referenciados; origem e destino do trecho desmembrados; chave primária de Mov_Expedicao_Trecho_Precedencia.*

*Revisão 6 — fechamento de período (bloco=expedicao, Cad_Periodo_Fechamento_Filial, Fase 0) passa a travar toda saída física registrada por este módulo: nenhuma criação ou alteração de Mov_Expedicao_Saida ou Mov_Expedicao_Trecho é aceita numa competência fechada, para a Filial correspondente, cobrindo sem distinção saída para cliente, consumo por produção e transferência entre filiais — confirmado literalmente por Alberto ("não sairia nenhum produto nem para produção nem para envio ao cliente, nem transferências"); sem validação de pendência associada, diferente de Compras*

*Revisão 5 — fecha o gancho pendente desde a Revisão 1: contrato de frete pré-estabelecido (por km ou por entrega, Cad_Gestao_Contrato, Fase 6) — Mov_Expedicao_Saida e Mov_Expedicao_Trecho ganham ID_Contrato opcional; quando preenchido, o custo é calculado na hora do embarque/trecho pela tarifa do contrato, sem medição/aceite (confirmado por Alberto — a quilometragem já é conhecida), gerando um Mov_Gestao_Contrato_Consumo que se acumula até fechar contra a nota fiscal da transportadora; frete eventual, sem contrato, continua como compra avulsa*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o sumário e pressione F9 (ou clique com o botão direito e escolha "Atualizar campo").*

1\. Introdução

Esta Revisão 2 reestrutura a Expedição a partir de uma sequência de comentários seus sobre a Revisão 1, todos já registrados e agora incorporados juntos: a separação física precisa aparecer como uma fase explícita, com posição de estoque própria para os itens já separados aguardando inspeção; o embarque pode ser tanto por transportadora quanto por veículo próprio da Mlegate; e o envio multimodal não é uma sequência linear de trechos — é uma rede real, com trechos que consolidam cargas de várias origens e depois redistribuem para vários destinos (seu exemplo: N caminhões agrupados em 1 vagão, depois redistribuídos em N vans).

Três módulos já constroem a base que este documento consome, sem redefinir nada: CRM & Vendas deixou Mov_Pedido_Venda_Item_Entrega_Programada com data, quantidade, local de estoque, modalidade de entrega (retirada/endereço do cliente/porto/centro de distribuição — o espectro tipo Incoterm que você pediu) e transportadora de REFERÊNCIA (só base de custo, nunca quem executa de fato); deixou também Modalidade_Cobranca_Frete/Valor_Frete_Negociado (o que é cobrado do cliente) e Mov_Nota_Fiscal_Saida.Valor_Frete (o valor definitivo na emissão), e registrou explicitamente, nas próprias Notas daquele módulo, que código de rastreio e transportadora real ficam para uma futura entidade de Expedição. Compras já tem o padrão de inspeção de qualidade (Mov_Pedido_Item_Inspecao) e é onde o CT-e de frete entra — "frete é tratado como uma compra normal", confirmado desde a contextualização original, nunca um módulo fiscal à parte. Estoque já tem local, posição física, lote e Mov_Estoque_Bloqueio. A física da baixa de estoque em si (Mov_Estoque_Movimento) já acontece na emissão da nota fiscal de saída (CRM & Vendas, revisão 3) — este módulo não a repete; ele é a camada logística que cerca esse evento: separar, inspecionar quando exigido, confirmar quem executa o transporte, e registrar o rastreio.

Você também confirmou, num comentário à parte, que a tela que mostra o que falta separar (Fase 1, seção 2) cruza saldo de Estoque, previsão de conclusão de Produção (inclusive por fase, para produção personalizada) e previsão de entrada de pedidos de compra em aberto — e que ela também expõe a posição física do item e permite consultar saldo de outras filiais, sempre de forma informativa, sem disparar nada automaticamente. Os dois pontos são consulta pura, sem estrutura de armazenamento nova — mesmo princípio de nunca guardar o que pode ser derivado já usado em todo o dicionário — e por isso aparecem aqui só como comportamento (seção 2) e na tabela de Conexões (seção 7), não como campo novo.

O que a Revisão 2 modelou, por seção: separação física em fase própria, com posição de estoque para os itens já separados (seção 2); aval de qualidade antes do embarque, espelhando o padrão de inspeção de entrada já usado em Compras (seção 3); a confirmação da transportadora real ou veículo próprio, e do código de rastreio (seção 4); o custo real de frete pago à transportadora, amarrado ao cliente atendido (seção 5); e envio multimodal como rede de trechos, com consolidação e redistribuição (seção 6).

A Revisão 3 fechou dois comentários seus depois da entrega da Revisão 2: veículo próprio deixou de ser texto livre e passou a referenciar o novo Cad_Ativo_Imobilizado (Fase 0, seção 12) — manutenção preventiva/corretiva e depreciação inteiramente lá; e a inspeção de saída ganhou registro fotográfico/documental via o GED já existente na Fase 0 (seção 11), sem entidade nova aqui.

Esta Revisão 4 fecha dois comentários seus a partir de outro tema, condição de estoque e rateio de frete: (1) um produto rejeitado na inspeção de saída precisa de uma classificação formal (Condicao) e de um caminho de resolução — reparar (volta a disponível) ou descartar (saldo separado, para destruição ou venda como defeituoso) — você confirmou que isso não é específico deste módulo (a Produção também pode avaliar um item fabricado), então o motor (Mov_Estoque_Condicao) nasceu no Estoque, transversal, e este módulo só passa a disparar/consultar; (2) o rateio de frete por trecho, no envio multimodal (seção 6), estava sem base definida — você confirmou que é sempre por PEDIDO, nunca peso/volume, para o BI chegar ao cliente e calcular custo de vendas por cliente. Comente o que estiver errado ou faltando, como sempre, e no final me avise para consolidar.

Fica FORA desta revisão, por decisão de escopo: cadastro estruturado de motorista fixo por veículo (Cad_Motorista) — a escolha entre veículo próprio e transportadora já referencia o ativo de verdade (Cad_Ativo_Imobilizado, Fase 0, desde a Revisão 3), mas quem dirige não foi modelado; a interface de redirecionamento ao link de rastreio da própria transportadora — este dicionário guarda o dado (Codigo_Rastreio, seções 2 e 6), mas a tela que redireciona o cliente pertence ao Portal do Cliente, módulo futuro; o CRITÉRIO de sugestão de Percentual_Rateio_Frete por pedido (seção 6) — a dimensão (pedido) está fixada nesta revisão, mas a fórmula de sugestão (por valor, peso, ou quantidade) não; cálculo automático de prazo de entrega — segue em aberto desde Produção, sem mudança aqui; e Comércio Exterior/aduaneira — tratado à parte, dentro de Compras e Vendas, quando aquele tema for endereçado.

2\. Fase 1 — Separação

Fase 1 do ciclo físico do embarque: localizar e reunir fisicamente o material antes de qualquer aval de qualidade. A Revisão 1 já tinha Mov_Expedicao_Saida e Mov_Expedicao_Saida_Item, mas tratava a separação como algo que já havia acontecido ao nascer a linha — sem um estado explícito para "ainda falta separar". Esta revisão corrige isso com um campo de status por item, cobrindo as três fases seguidas por Alberto (separação → qualidade → embarque), e acrescenta o destino físico do material já separado, aguardando inspeção.

Mov_Expedicao_Saida

O cabeçalho de um embarque físico — um caminhão, uma coleta, um envio — que agrupa uma ou mais entregas programadas sendo despachadas juntas (a mesma carga pode atender mais de um pedido, ou até mais de um cliente, numa mesma rota).

*Vigência: não — cada embarque é um evento; uma correção (ex.: item retirado da carga antes de sair) edita a própria linha enquanto Status ainda não é embarcado.*

*Único: (ID_Filial, Numero).*

|                                         |                                                                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------------------------------------|-----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                               | **Tipo lógico**                                                                   | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **ID_Expedicao**                        | *identificador*                                                                   | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **ID_Filial**                           | *referência (Cad_Filial, Fase 0)*                                                 | A filial de onde a mercadoria sai.                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Numero** | *código (20)* | Revisão 117 (documento 421): o número que a pessoa vê, sem buraco e por filial. Sai de `Cad_Numerador`. O identificador do banco é um só para todas as empresas e não serve para isso (NR1). |
| **Data_Hora_Abertura**                  | *data/hora*                                                                       | Quando o embarque foi aberto — o momento em que os itens abaixo passam a existir com Status=a_separar (Fase 1 começando).                                                                                                                                                                                                                                                                                                                                          |
| **Agrupamento** | *enumeração {avulso, ordem_producao, projeto, cliente, proximidade}, opcional* | Revisão 115 (documento 415, versão 5): por que estes itens estão juntos: a mesma ordem, o mesmo projeto, o mesmo cliente ou a mesma cidade (PE6 e PE7). Vazio vale `avulso`. Revisão 115 (documento 415, versões 5 e 7): por que estes itens estão juntos: a mesma ordem, o mesmo projeto, o mesmo cliente ou endereços vizinhos (PE6 e PE7). Vazio vale `avulso`. |
| **Data_Hora_Prevista_Saida** | *data/hora, opcional* | Revisão 115 (documento 410): quando o caminhão deve sair. A Expedição só guardava a abertura e o embarque já feito. |
| **Status**                              | *enumeração {em_separacao, aguardando_qualidade, liberado, embarcado, cancelado}* | Adicionado nesta revisão (2) como um ROLL-UP explícito do Status de cada Mov_Expedicao_Saida_Item, não mais um campo independente: em_separacao enquanto existir item em a_separar; aguardando_qualidade quando todos os itens já estão pelo menos separado, mas ao menos um segue aguardando_qualidade; liberado quando todos os itens estão liberado. embarcado e cancelado continuam sendo transições do próprio cabeçalho — eventos, não deriváveis dos itens. |
| **Tipo_Execucao_Transporte**            | *enumeração {veiculo_proprio, transportadora}, opcional*                          | Adicionado nesta revisão (2), pedido pela especificação: corrige a Nota da Revisão 1, que tinha assumido frota própria fora de escopo — confirmado que o embarque pode ser executado por veículo próprio da Mlegate ou por transportadora terceirizada. Preenchido só na confirmação do embarque (Fase 3, seção 4).                                                                                                                                                |
| **ID_Participante_Transportadora_Real** | *referência (Cad_Participante, opcional)*                                         | Preenchido só quando Tipo_Execucao_Transporte=transportadora. Distinto de Mov_Pedido_Venda_Item_Entrega_Programada.ID_Participante_Transportadora_Referencia (CRM & Vendas), que é só a base de custo cotada na venda — o vendedor pode ter cotado Correios, e a Mlegate acabar enviando pela DHL.                                                                                                                                                                 |
| **ID_Ativo_Imobilizado**                | *referência (Cad_Ativo_Imobilizado, Fase 0, opcional)*                            | SUBSTITUI nesta revisão (3) o antigo Identificacao_Veiculo (texto livre, Revisão 2): preenchido só quando Tipo_Execucao_Transporte=veiculo_proprio — o veículo, agora um ativo de verdade (Fase 0, seção 12), com contador de uso, plano de manutenção preventiva/corretiva e depreciação, em vez de uma string solta.                                                                                                                                             |
| **Codigo_Rastreio**                     | *código (até 50), opcional*                                                       | Usado no envio DIRETO, sem trechos multimodais (seção 6) — a maioria dos casos. Quando o embarque tem trechos, o rastreio de referência por responsabilidade de execução passa a ser o de cada Mov_Expedicao_Trecho (seção 6); este campo do cabeçalho fica então opcional/informativo, a critério da operação.                                                                                                                                                    |
| **ID_Contrato**                         | *referência (Cad_Gestao_Contrato, Fase 6 — Gestão de Contratos), opcional*        | Adicionado nesta revisão (5): preenchido quando o frete deste embarque é coberto por um contrato de frete pré-estabelecido com a transportadora (posição Contratante daquele contrato) — vazio para frete eventual, que continua entrando como compra avulsa (seção 5).                                                                                                                                                                                            |
| **Data_Hora_Embarque**                  | *data/hora, opcional*                                                             | Preenchida ao confirmar Status=embarcado.                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **Data_Hora_Aviso_Embarque** | *data/hora, opcional* | Revisão 115 (documento 412): quando o aviso de embarque foi mandado ao cliente. |
| **Protocolo_Aviso_Embarque** | *código (50), opcional* | Revisão 115 (documento 412): a resposta do cliente. |

Mov_Expedicao_Saida_Item

Uma linha de um embarque — a fração de uma entrega programada que está sendo fisicamente separada/enviada nesta carga específica.

*Vigência: não — evento por embarque; o Status do item avança numa via só (a_separar → separado → aguardando_qualidade/liberado), sem retroceder — uma correção depois de embarcado edita a linha diretamente, fora do fluxo normal.*

|                               |                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------------------------------|-----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                     | **Tipo lógico**                                                       | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Item**                   | *identificador*                                                       | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_Expedicao**              | *referência (Mov_Expedicao_Saida)*                                    | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_Entrega_Programada** | *referência (Mov_Pedido_Venda_Item_Entrega_Programada, CRM & Vendas, opcional)* | O compromisso de entrega sendo cumprido — o mesmo gancho que CRM & Vendas já deixou apontado para uma futura Expedição. Revisão 115 (documento 415): passa a opcional. Só a venda, a consignação e a troca têm entrega programada. |
| **Origem_Tipo** | *enumeração {entrega_programada, faccao, retorno_industrializacao, transferencia, devolucao_compra, residuo, outro, producao, ordem_servico}* | Revisão 115 (documento 415): a Expedição só conhecia a venda. O tecido que vai para a facção e a transferência entre filiais saíam sem passar por ela. Revisão 115 (documento 415, versão 5): `producao`: o material que vai para a fábrica. |
| **ID_Origem** | *identificador do registro de origem, opcional* | Revisão 115 (documento 415): conforme a origem: a fase da ordem, o movimento de transferência, a devolução de compra ou o manifesto. Vazio na entrega programada. |
| **ID_Participante_Destino** | *referência (Cad_Participante), opcional* | Revisão 115 (documento 415, versão 4): para quem vai, quando não há entrega programada: a oficina, o fornecedor, o destinador ou a outra filial. O painel precisa mostrar. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | Revisão 115 (documento 415, versão 4): o que vai, quando não há entrega programada. Obrigatório nesse caso. |
| **ID_Item_Ordem_Producao** | *referência (Mov_Ordem_Producao_Item), opcional* | Revisão 115 (documento 415, versão 5): o material que a Expedição separa para uma ordem de produção ou um projeto. É por ele que o painel separa tudo de uma ordem de uma vez (PE6). |
| **Quantidade_Expedida**       | *número*                                                              | Pode ser menor que Mov_Pedido_Venda_Item_Entrega_Programada.Quantidade_Programada — cobre o caso, já citado no levantamento original, de uma entrega saindo em mais de um embarque físico (várias linhas, em Mov_Expedicao_Saida diferentes, apontando para a mesma entrega programada — inclusive de filiais diferentes, ver comportamento abaixo).                                                                                                                                                                    |
| **Status**                    | *enumeração {a_separar, separado, aguardando_qualidade, liberado}*    | Adicionado nesta revisão (2), pedido pela especificação: a_separar ao nascer a linha — ainda não localizado/reunido fisicamente (Fase 1, a lista de separação em si); separado quando a separação física termina e o item é transferido para ID_Posicao_Separacao (abaixo); a partir daí, aguardando_qualidade ou liberado dependendo de Requer_Inspecao_Saida (Fase 0) e do resultado da inspeção (seção 3) — mesmo critério já usado na Revisão 1, agora explícito neste campo em vez de calculado só implicitamente. |
| **ID_Posicao_Separacao**      | *referência (Cad_Posicao_Estoque, Fase 1 — Estoque, opcional)*        | Adicionado nesta revisão (2): a posição física (buffer/área de separação) para onde o item vai ao passar para Status=separado, pronta para a inspeção de qualidade — preenchida pela mesma transferência física (Mov_Estoque_Movimento, Estoque) que move o item da posição original para ali; nenhum tipo de movimento novo, ver seção 7 (Conexões) e Notas.                                                                                                                                                           |
| **ID_Lote**                   | *referência (Cad_Lote_Produto, Fase 1 — Estoque, opcional)*           | Preenchido quando o produto controla lote — o lote sendo de fato validado pela inspeção de qualidade abaixo, quando exigida.                                                                                                                                                                                                                                                                                                                                                                                            |
| **ID_Nota_Fiscal_Saida_Item** | *referência (Mov_Nota_Fiscal_Saida_Item, CRM & Vendas, opcional)*     | A linha da nota fiscal que acompanha esta mercadoria — vazio enquanto a separação está em andamento e a nota ainda não foi emitida; preenchido antes ou no momento do embarque (a baixa física do estoque em si já aconteceu na emissão daquela nota, CRM & Vendas seção 7 — este campo só amarra o embarque físico ao documento fiscal que o acompanha).                                                                                                                                                               |

*Comportamento de aplicação: a lista do que precisa ser separado — a tela da Fase 1 que você pediu — é a listagem dos itens com Status=a_separar, ordenada e filtrada como a operação preferir; não é uma estrutura nova, é uma consulta sobre Mov_Expedicao_Saida_Item. Você confirmou, num comentário à parte, que essa mesma tela também cruza três fontes para saber o que está realmente disponível: o saldo em Estoque; o status/previsão de conclusão de Mov_Ordem_Producao — inclusive por fase, para produção personalizada só disponível após a ordem terminar (Produção, seção 5/6); e, quando falta saldo, a previsão de entrada via Mov_Pedido_Item.Data_Entrega_Prevista de pedidos de compra em aberto (Compras). Confirmou também que a mesma tela expõe a posição física do item (Cad_Posicao_Estoque, já existente em Estoque) e permite consultar o saldo de OUTRAS filiais, não só da filial do embarque — de forma puramente informativa: a tela não dispara nem sugere transferência automaticamente, a decisão fica com o usuário da Expedição. Nenhum desses pontos exige estrutura de armazenamento nova — mesmo princípio de nunca guardar o que pode ser derivado já usado em todo o dicionário; ver seção 7 (Conexões) para as referências de leitura envolvidas.*

*Quando falta saldo suficiente numa única filial, você confirmou duas saídas possíveis, ambas já cobertas sem campo novo: uma transferência prévia entre filiais (Mov_Estoque_Movimento, Estoque) para manter um embarque único, ou simplesmente dividir a entrega — parte saindo de uma filial, parte de outra. A segunda opção já é natural neste desenho: como Mov_Expedicao_Saida tem ID_Filial por cabeçalho (um embarque é de uma filial só) e Mov_Expedicao_Saida_Item permite Quantidade_Expedida parcial referenciando a MESMA ID_Entrega_Programada a partir de embarques diferentes, dividir uma entrega entre duas filiais já é, naturalmente, dois Mov_Expedicao_Saida distintos — um por filial —, cada um com suas próprias linhas apontando para a mesma entrega programada. Você confirmou que não precisa de vínculo explícito novo entre eles: "tudo vai ter um vínculo que é o pedido" — e, mais precisamente, a rede pedido↔nota fiscal↔item já referenciável via ID_Entrega_Programada e ID_Nota_Fiscal_Saida_Item, já que um pedido pode ser faturado em várias notas e uma nota pode reunir itens de pedidos diferentes (CRM & Vendas, Mov_Nota_Fiscal_Saida_Item.ID_Item_Pedido por linha).*

*Condição do item, adicionada nesta revisão (4): a mesma tela da Fase 1 também precisa consultar a Condicao vigente do produto+lote(+posição) em Mov_Estoque_Condicao (Fase 1 — Estoque, seção 11) — um item cuja condição vigente não é disponível (rejeitado, em_reparo, ou descarte) não entra no saldo disponível normal. Você confirmou que um item em Condicao=descarte ainda pode ser vendido — venda normal, sem tratamento fiscal específico — mas, como não está em condição normal, a Expedição precisa SABER disso ao processar essa saída: a tela de separação exibe a Condicao vigente do item, para o operador lidar com ele conscientemente, em vez de uma venda cega. Nenhum campo novo neste módulo — é consulta pura sobre Mov_Estoque_Condicao (Estoque), mesmo princípio de nunca guardar o que pode ser derivado já usado em todo o dicionário.*

*Comportamento de aplicação — fechamento de período (bloco=expedicao), adicionado nesta revisão (6): antes de aceitar uma criação ou alteração de Mov_Expedicao_Saida — o cabeçalho do embarque, seção 2 —, o sistema consulta Cad_Periodo_Fechamento_Filial (Fase 0, seção 10) pela combinação Bloco=expedicao + Filial do embarque (ID_Filial) + competência derivada de Data_Hora_Abertura (numa alteração posterior, a competência já registrada na própria linha); a ausência de linha aberta para essa combinação é tratada como fechado — fail-closed, mesmo princípio já usado em toda a Fase 0 — e a operação é bloqueada. Confirmado literalmente por Alberto: com o bloco fechado, "não sairia nenhum produto nem para produção nem para envio ao cliente, nem transferências" — a trava cobre TODA saída física registrada por este cabeçalho, sem distinguir o destino: venda ao cliente, consumo interno por produção (a mesma entrega programada pode atender as duas finalidades, seção 1), ou transferência entre filiais (a divisão de uma entrega entre filiais, acima, já gera um Mov_Expedicao_Saida por filial — cada um sujeito à trava da sua própria Filial+Competência). Sem validação de pendência associada a este fechamento — diferente de Compras, este bloco não verifica nenhum documento em aberto antes de travar.*

3\. Fase 2 — Aval de Qualidade Antes do Embarque

Confirma o levantamento original: Expedição "trabalha lado a lado com o Estoque — o mapeamento de posição reduz o tempo de separação — e é responsável por localizar material e obter o aval da Qualidade antes do embarque, validando o lote". O padrão de inspeção já existe em Compras (Mov_Pedido_Item_Inspecao, com Requer_Inspecao herdado por produto/família) — mas aquele campo foi explicitamente escrito para "a entrada". A Fase 0 ganhou, na Revisão 1, o espelho exato para a saída: Requer_Inspecao_Saida, em Cad_Produto_Servico e Cad_Produto_Servico_Dimensao_Valor, com a mesma herança-com-sobreposição (família → produto específico) já usada em todo o dicionário.

Mov_Expedicao_Item_Inspecao

O registro de uma inspeção de qualidade sobre uma linha de embarque, antes da saída — espelha exatamente Mov_Pedido_Item_Inspecao (Compras), no sentido oposto.

*Vigência: não.*

|                              |                                         |                                                    |
|------------------------------|-----------------------------------------|----------------------------------------------------|
| **Campo**                    | **Tipo lógico**                         | **Descrição / regra**                              |
| **ID_Inspecao**              | *identificador*                         | —                                                  |
| **ID_Item**                  | *referência (Mov_Expedicao_Saida_Item)* | —                                                  |
| **Data_Inspecao**            | *data*                                  | —                                                  |
| **ID_Participante_Inspetor** | *referência (Cad_Participante)*         | Quem inspecionou — mesmo cadastro único do Fase 0. |
| **Resultado**                | *enumeração {aprovado, reprovado}*      | —                                                  |
| **Observacao**               | *texto, opcional*                       | —                                                  |

*Comportamento de aplicação: um item entra em Status=aguardando_qualidade (seção 2) assim que termina a separação (Status=separado) e o produto exige Requer_Inspecao_Saida; passa a liberado quando tem uma Mov_Expedicao_Item_Inspecao com Resultado=aprovado, ou direto de separado para liberado quando o produto não exige inspeção. Um Resultado=reprovado mantém o item em aguardando_qualidade neste módulo, mas, adicionado nesta revisão (4), dispara automaticamente um Mov_Estoque_Condicao (Fase 1 — Estoque, seção 11) com Condicao=rejeitado, Origem_Tipo=mov_expedicao_item_inspecao — é ali, não aqui, que a resolução acontece: reparar (volta a disponível) ou descartar (saldo segregado, disponível depois para destruição ou venda como defeituoso). Como na Revisão 1, esse gate é deliberadamente mais fino que Mov_Estoque_Bloqueio (Estoque) e não o aciona (ver Notas).*

*Registro fotográfico/documental, adicionado nesta revisão (3), pedido por você: para permitir, se houver avaria relatada depois do embarque, verificar se o produto já saiu com o problema ou se ele aconteceu no transporte. Você mesmo identificou que isso é "o controle de documentos que falamos" — e de fato já existe pronto na Fase 0: o GED (Cad_Documento_Classe/Cad_Documento/Cad_Documento_Vinculo, seção 11 daquele documento), com uma nova Cad_Documento_Classe ("Registro Fotográfico de Inspeção") e um Cad_Documento_Vinculo apontando Entidade_Relacionada_Tipo=mov_expedicao_item_inspecao/ID_Entidade_Relacionada=ID_Inspecao. Nenhuma entidade nova neste módulo — a foto/documento vive inteiramente no GED, só referenciada a partir daqui, mesmo padrão genérico usado em todo o dicionário para amarrar um documento a qualquer entidade de negócio. Você também pediu que, se Compras não tivesse o mesmo mecanismo na inspeção de entrada, fosse adicionado lá também — Compras ganhou a mesma referência nesta rodada (ver aquele documento, seção 7).*

4\. Fase 3 — Embarque: Transportadora Real, Veículo Próprio e Código de Rastreio

Fecha o gancho que CRM & Vendas deixou explícito desde a sua Revisão 3 — "quem executa de fato é dado de uma futura entidade de Expedição" — e incorpora seu comentário pós-Revisão 1: o embarque pode ser tanto por veículo próprio da Mlegate quanto por transportadora terceirizada, corrigindo a Nota da Revisão 1, que tinha assumido frota própria fora de escopo por falta de sinal no levantamento original. Nesta Revisão 3, o veículo próprio deixou de ser texto livre — Tipo_Execucao_Transporte, ID_Participante_Transportadora_Real, ID_Ativo_Imobilizado, Codigo_Rastreio e Data_Hora_Embarque já estão em Mov_Expedicao_Saida, seção 2; esta seção descreve o comportamento de quando/como eles se preenchem.

Comportamento de aplicação: confirmar o embarque (Status: liberado → embarcado) exige que todos os itens do embarque estejam com Status=liberado (seção 2), e preenche, na mesma operação, Tipo_Execucao_Transporte; quando transportadora, ID_Participante_Transportadora_Real — escolhida livremente entre qualquer Cad_Participante de Classe=transportadora (Fase 0), sugerida mas não travada pelas transportadoras aptas para o produto (Cad_Produto_Servico_Transportadora) e pela transportadora de referência cotada na venda, sem que nenhuma das duas obrigue a escolha final, exatamente como você descreveu: "no momento da venda o vendedor pode até cotar \[...\] mas no final foi enviado por outra"; quando veiculo_proprio, ID_Ativo_Imobilizado — o veículo escolhido entre os ativos da classe apropriada (Fase 0, seção 12), sujeito ao mesmo controle de manutenção e depreciação de qualquer outro ativo próprio; e, nos dois casos, Codigo_Rastreio e Data_Hora_Embarque — o primeiro relevante sobretudo no envio direto (sem trechos, seção 6), já que um embarque com trechos tem seu rastreio por trecho. Quando um Mov_Expedicao_Saida agrupa itens de entregas programadas com transportadoras de referência diferentes (carga consolidada), a transportadora real (ou o veículo próprio) registrada aqui é uma só, para o embarque inteiro — ela pode divergir da referência de qualquer uma das entregas que carrega, sem que isso seja tratado como inconsistência.

*Adicionado nesta revisão (5): quando o frete deste embarque é coberto por um contrato de frete pré-estabelecido com a transportadora, a mesma confirmação de embarque preenche ID_Contrato (Cad_Gestao_Contrato, Fase 6, seção 2) — nesse caso o custo do frete deixa de depender de uma nota fiscal de frete avulsa e passa a ser calculado na hora do embarque, pela tarifa já negociada no contrato (ver seção 5). Vazio para frete eventual, fora de qualquer contrato, cujo fluxo segue exatamente como antes desta revisão.*

5\. Frete — Custo Real Pago à Transportadora

Confirma a decisão de princípio já registrada desde a contextualização original e reafirmada em CRM & Vendas: frete é tratado como uma compra normal, nunca um módulo fiscal à parte — o CT-e da transportadora entra pelo mesmo Mov_Nota_Fiscal_Entrada/Mov_Nota_Fiscal_Entrada_Item já especificado em Compras, sem nenhuma entidade fiscal nova aqui. O que faltava — pedido explícito do levantamento original — era marcar qual CLIENTE foi atendido por aquele custo de frete, para o BI calcular resultado por cliente incluindo o frete real, e amarrar qual(is) embarque(s) uma nota de frete cobre. A entidade abaixo segue igual desde a Revisão 1; a Revisão 5 fecha, no comportamento de aplicação ao final desta seção, o contrato de frete pré-estabelecido que ficava em aberto.

Compras ganhou, na Revisão 1, ID_Participante_Cliente_Atendido em Mov_Nota_Fiscal_Entrada_Item (opcional, preenchido só quando o item é uma despesa de frete atribuível a um cliente específico) — ver aquele documento, seção 6. A amarração entre o embarque físico e a nota de frete que o cobre fica aqui, numa entidade de vínculo leve, pelo mesmo motivo de sempre: uma nota de frete pode cobrir mais de um embarque (rota com várias entregas, cobrança única do CT-e) e, mais raramente, um embarque pode ter seu frete faturado em mais de uma nota (serviço cobrado por trecho, seção 6).

Mov_Expedicao_Saida_Custo_Frete

O vínculo N:N entre um embarque (Mov_Expedicao_Saida) e a linha da nota fiscal de entrada (Compras) que cobra o frete real correspondente.

*Vigência: não — vínculo simples; uma nota de frete emitida/lançada errada é corrigida no próprio Mov_Nota_Fiscal_Entrada_Item (Compras), não aqui.*

|                                 |                                                               |                                                                                                                                                                                                                                                                     |
|---------------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                       | **Tipo lógico**                                               | **Descrição / regra**                                                                                                                                                                                                                                               |
| **ID_Vinculo**                  | *identificador*                                               | —                                                                                                                                                                                                                                                                   |
| **ID_Expedicao**                | *referência (Mov_Expedicao_Saida)*                            | —                                                                                                                                                                                                                                                                   |
| **ID_Nota_Fiscal_Entrada_Item** | *referência (Mov_Nota_Fiscal_Entrada_Item, Fase 1 — Compras)* | A linha de frete — o mesmo item que carrega ID_Participante_Cliente_Atendido (Compras, seção 6).                                                                                                                                                                    |
| **Valor_Frete_Rateado**         | *número, opcional*                                            | Preenchido só quando a mesma nota de frete cobre mais de um embarque, para dividir o Valor_Total daquela linha entre os embarques atendidos — vazio quando a relação é 1:1 (caso mais comum), e o Valor_Total do item já representa o custo inteiro deste embarque. |

*Comportamento de aplicação (não é um campo novo): o valor NEGOCIADO com o cliente (Mov_Pedido_Venda_Item_Entrega_Programada.Valor_Frete_Negociado ou Mov_Nota_Fiscal_Saida.Valor_Frete, ambos CRM & Vendas) nunca é recalculado a partir do custo real pago à transportadora aqui — os dois são, por decisão explícita sua naquele módulo, conceitos separados ("o valor do frete negociado na venda tem que ser mantido; o que pode mudar é o que vou pagar, posso ganhar ou perder no frete"). O ganho/perda no frete de um cliente específico é, portanto, sempre um cálculo derivado — Valor_Frete_Negociado (ou Valor_Frete da nota) menos a soma dos Valor_Frete_Rateado (ou Valor_Total, quando 1:1) das notas de frete vinculadas àquele(s) embarque(s) — nunca um campo armazenado, mesmo princípio de nunca guardar o que pode ser derivado já usado em todo o dicionário.*

*Fechado nesta Revisão 5: quando Mov_Expedicao_Saida.ID_Contrato ou Mov_Expedicao_Trecho.ID_Contrato (seções 4 e 6) está preenchido, o custo do frete NÃO passa mais por Mov_Expedicao_Saida_Custo_Frete/nota fiscal avulsa — é calculado na hora do embarque/trecho, pela tarifa já negociada no item do contrato (Cad_Gestao_Contrato_Item, Fase 6), aplicada à quilometragem ou quantidade de entregas já conhecida daquele envio específico, e gera automaticamente um Mov_Gestao_Contrato_Consumo (Fase 6, seção 4.2) — Origem_Tipo=expedicao_saida ou expedicao_trecho, ID_Origem=o próprio ID_Expedicao/ID_Trecho, Quantidade=km ou número de entregas, Valor_Calculado=a tarifa aplicada. Sem medição/aceite: confirmado por Alberto — "no caso do frete se já saber qual é a quilometragem de entrega, acaba não passando por medição", reservada só para casos que exigem validação formal (ex. obra). Esses consumos se acumulam no período do contrato até fechar contra a nota fiscal de cobrança que a transportadora enviar (Mov_Gestao_Contrato_Apuracao.ID_Nota_Fiscal_Entrada, Fase 6, seção 4.1), com alerta de divergência, mesmo princípio de conferência já usado em Compras. Quando ID_Contrato fica vazio (frete eventual, fora de qualquer contrato), o fluxo continua exatamente como antes desta revisão: Mov_Expedicao_Saida_Custo_Frete ligado a uma nota fiscal de entrada avulsa, nascida de um pedido de compra comum.*

6\. Envio Multimodal — Rede de Trechos

Você confirmou, depois da entrega da Revisão 1, que o envio multimodal não é uma sequência linear presa a um único embarque — é uma rede real: uma carga pode ser CONSOLIDADA a partir de várias origens (ex.: N caminhões agrupados em 1 vagão) e depois REDISTRIBUÍDA para vários destinos (o mesmo vagão se dividindo em N vans). A Revisão 1 tinha modelado Mov_Expedicao_Trecho como uma sequência simples (Sequencia, 1:N fixo sob um único Mov_Expedicao_Saida) — exatamente o ponto que eu tinha deixado sinalizado como pergunta aberta naquela revisão. Esta revisão reconstrói a seção inteira: Mov_Expedicao_Trecho deixa de pertencer a um único embarque e passa a ser a unidade central, ligada aos embarques que carrega por um vínculo N:N (Mov_Expedicao_Trecho_Carga) e a outros trechos por um grafo de precedência (Mov_Expedicao_Trecho_Precedencia) — o mesmo padrão de lista de adjacência já usado em Produção (Cad_Estrutura_Producao_Fase_Precedencia / Mov_Ordem_Producao_Fase_Precedencia) para fases com convergência e paralelismo, reaproveitado aqui como um desenho novo e dedicado — a fusão de Produção continua amarrada especificamente a Mov_Ordem_Producao (Notas da Revisão 1), então não foi reutilizada literalmente, só o padrão.

Mov_Expedicao_Trecho

Um trecho/perna de transporte dentro de uma rota — ex.: rodoviário até o porto, depois marítimo até o destino final. Deixou de pertencer a um único embarque (ver Mov_Expedicao_Trecho_Carga, abaixo).

*Vigência: não — cada trecho é um evento de planejamento/acompanhamento; uma mudança de rota edita a própria linha enquanto Status não é concluido.*

|                                           |                                                                            |                                                                                                                                                                                                                                                                                                                                                                                             |
|-------------------------------------------|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                                 | **Tipo lógico**                                                            | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_Trecho**                             | *identificador*                                                            | —                                                                                                                                                                                                                                                                                                                                                                                           |
| **Modalidade_Transporte**                 | *enumeração {rodoviario, maritimo, aereo, ferroviario, outro}*             | —                                                                                                                                                                                                                                                                                                                                                                                           |
| **ID_Participante_Transportadora_Trecho** | *referência (Cad_Participante, opcional)*                                  | Quem executa especificamente este trecho — pode divergir da transportadora real do(s) embarque(s) que ele carrega (seções 2 e 4); quando vazio e o trecho carrega um único embarque, assume-se a transportadora real daquele embarque também.                                                                                                                                               |
| **Local_Origem_Descricao**                | *texto*                                                                    | Descrição livre (ex.: "Porto de Santos", "Armazém do cliente") — sem cadastro estruturado de portos/terminais nesta revisão. Desmembrado na revisão 7.                                                                                                                                                                                                                                      |
| **Local_Destino_Descricao**               | *texto*                                                                    | —                                                                                                                                                                                                                                                                                                                                                                                           |
| **Codigo_Rastreio**                       | *código (até 50), opcional*                                                | Adicionado nesta revisão (2), MOVIDO do cabeçalho do embarque para cá, pedido pela especificação: cada trecho tem seu próprio código quando transportadoras diferentes cobrem trechos diferentes; quando UMA ÚNICA transportadora é responsável por vários trechos seguidos, o mesmo código se repete/vale para o conjunto — comportamento de preenchimento, não uma trava estrutural nova. |
| **ID_Contrato**                           | *referência (Cad_Gestao_Contrato, Fase 6 — Gestão de Contratos), opcional* | Adicionado nesta revisão (5): preenchido quando o frete deste trecho específico (não o embarque inteiro) é coberto por um contrato — relevante porque um trecho pode ser executado por uma transportadora diferente da transportadora real do embarque (ID_Participante_Transportadora_Trecho, acima), então o contrato de frete também pode ser por trecho.                                |
| **Data_Prevista_Chegada**                 | *data, opcional*                                                           | —                                                                                                                                                                                                                                                                                                                                                                                           |
| **Status**                                | *enumeração {previsto, em_transito, concluido}*                            | —                                                                                                                                                                                                                                                                                                                                                                                           |
| **Sequencia**                             | *número, opcional*                                                         | Usado só como ordem de exibição PADRÃO quando não há precedência declarada (abaixo) — mesmo padrão já usado em Produção (Cad_Estrutura_Producao_Fase.Ordem_Sequencia): um trecho com múltiplos predecessores ou sucessores tem sua topologia real definida pelo grafo, não por este campo.                                                                                                  |

Mov_Expedicao_Trecho_Precedencia

O grafo de precedência entre trechos — lista de adjacência, mesmo padrão de Cad_Estrutura_Producao_Fase_Precedencia / Mov_Ordem_Producao_Fase_Precedencia (Produção). Múltiplos predecessores para o mesmo sucessor = CONSOLIDAÇÃO (N:1, ex.: vários caminhões convergindo para 1 vagão); múltiplos sucessores do mesmo predecessor = REDISTRIBUIÇÃO (1:N, ex.: 1 vagão se dividindo em várias vans).

*Vigência: não — lista de adjacência simples; uma mudança de topologia edita ou remove a linha, sem histórico.*

|                           |                                                                 |                       |
|---------------------------|-----------------------------------------------------------------|-----------------------|
| **Campo**                 | **Tipo lógico**                                                 | **Descrição / regra** |
| **ID_Trecho_Predecessor** | *referência (Mov_Expedicao_Trecho) — chave primária (composta)* | —                     |
| **ID_Trecho_Sucessor**    | *referência (Mov_Expedicao_Trecho) — chave primária (composta)* | —                     |

Mov_Expedicao_Trecho_Carga

O vínculo entre um trecho e o(s) embarque(s) (Mov_Expedicao_Saida) cuja carga fisicamente viaja nele — substitui o ID_Expedicao fixo 1:N que a Revisão 1 tinha em Mov_Expedicao_Trecho. Nesta revisão (4), desce mais um nível: por PEDIDO dentro de cada embarque, não só por embarque inteiro.

*Vigência: não — vínculo simples; uma correção de carga edita ou remove a linha.*

*Único: (ID_Trecho, ID_Expedicao, ID_Pedido_Venda).*

|                             |                                               |                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------------------------|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                   | **Tipo lógico**                               | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                |
| **ID_Vinculo**              | *identificador*                               | —                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **ID_Trecho**               | *referência (Mov_Expedicao_Trecho)*           | —                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **ID_Expedicao**            | *referência (Mov_Expedicao_Saida)*            | —                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **ID_Pedido_Venda**         | *referência (Mov_Pedido_Venda, CRM & Vendas)* | Adicionado nesta revisão (4), pedido por Alberto: o pedido de venda ao qual esta fatia de carga pertence — é através dele que se chega ao cliente (Mov_Pedido_Venda.ID_Participante_Cliente) para apurar custo de vendas por cliente depois. Quando o embarque carrega itens de mais de um pedido (carga consolidada, ver seção 2), o mesmo par trecho+embarque gera uma linha por pedido, não uma linha só para o embarque inteiro. |
| **Percentual_Rateio_Frete** | *número, opcional*                            | A fração do custo do trecho atribuível a este pedido, dentro deste embarque — sugerido, sobreponível, mesmo princípio de sugestão-nunca-obrigação já usado em todo o dicionário; o critério de sugestão (por valor, por peso, por quantidade de itens do pedido dentro do embarque) fica em aberto (ver Notas).                                                                                                                      |

*Necessário porque um trecho deixou de pertencer a um único embarque: um trecho consolidado carrega mais de um embarque ao mesmo tempo (o vagão leva a carga de vários caminhões/embarques diferentes), e um mesmo embarque pode aparecer em vários trechos ao longo da rota (sua carga segue redistribuída em mais de uma van). Um Mov_Expedicao_Saida sem nenhum Mov_Expedicao_Trecho_Carga associado é o caso comum — envio direto, um único modal, sem rede. Quando existe, a rota completa de um embarque é reconstruída navegando Mov_Expedicao_Trecho_Carga (em quais trechos a carga dele viaja, e de qual pedido) e Mov_Expedicao_Trecho_Precedencia (em que ordem/topologia esses trechos se conectam).*

*Comportamento de aplicação — rateio de frete por trecho, adicionado nesta revisão (4): Alberto confirmou que o rateio do custo de um trecho é sempre feito por PEDIDO, nunca por peso/volume/quantidade física — é a dimensão pedido que permite ao BI navegar até o cliente (Mov_Pedido_Venda.ID_Participante_Cliente) e calcular o custo de vendas por cliente incluindo o frete de trechos multimodais, o mesmo objetivo que Mov_Expedicao_Saida_Custo_Frete (seção 5) já cobre para o envio direto. Quando um embarque consolidado carrega um único pedido, Percentual_Rateio_Frete fica implicitamente 100% (o trecho inteiro pertence àquele pedido); quando carrega vários, cada linha desta entidade guarda a fração daquele pedido específico.*

*Comportamento de aplicação — fechamento de período (bloco=expedicao), adicionado nesta revisão (6): a mesma trava de Cad_Periodo_Fechamento_Filial (Fase 0, seção 10) descrita na seção 2 se aplica também a Mov_Expedicao_Trecho — nenhum trecho novo, nem alteração de um trecho existente, é aceito numa competência fechada para o bloco expedicao. Como o trecho não tem Filial própria, a Filial verificada é a de cada Mov_Expedicao_Saida que ele carrega, via Mov_Expedicao_Trecho_Carga: quando o trecho carrega um único embarque, basta a Filial+competência daquele embarque; num trecho consolidado carregando embarques de mais de uma Filial, cada vínculo é conferido contra a Filial+competência do seu próprio embarque, e a operação é bloqueada se qualquer uma delas estiver fechada. Cobre igualmente o caso de transferência entre filiais que uma rede de trechos pode representar, sem exceção — confirmado por Alberto. Sem validação de pendência associada, mesma decisão da seção 2.*

7\. Como este módulo se conecta com a Fase 0, Estoque, Compras, Produção e CRM & Vendas

Referência rápida do que este módulo consome — nunca redescrito aqui, só referenciado por chave estrangeira.

|                                                                                      |                                                                                                                                                                                                                                                                                              |                                                                      |
|--------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Entidade referenciada**                                                            | **Como este módulo usa**                                                                                                                                                                                                                                                                     | **Observação**                                                       |
| **Cad_Filial**                                                                       | A filial de onde o embarque sai (seção 2).                                                                                                                                                                                                                                                   | *Fase 0, só referenciado*                                            |
| **Cad_Participante (classe transportadora)**                                         | A transportadora real que executa o embarque, e cada transportadora de um trecho (seções 2, 4 e 6).                                                                                                                                                                                          | *Mesmo cadastro único do Fase 0*                                     |
| **Mov_Nota_Fiscal_Entrada_Item.ID_Participante_Cliente_Atendido (Compras)**    | O cliente cujo frete real está sendo apurado (seção 5).                                                                                                                                                                                                                                      | *Fase 1 — Compras, revisão 9*                                        |
| **Cad_Produto_Servico_Transportadora**                                               | Sugestão de transportadoras aptas para um produto, usada como referência (não trava) na escolha da transportadora real (seção 4).                                                                                                                                                            | *Fase 0, só referenciado*                                            |
| **Cad_Produto_Servico / Cad_Produto_Servico_Dimensao_Valor (Requer_Inspecao_Saida)** | Decide se um item exige aval de qualidade antes do embarque (seção 3).                                                                                                                                                                                                                       | *Fase 0, revisão 25*                                                 |
| **Cad_Ativo_Imobilizado (Fase 0)**                                                   | O veículo próprio escolhido no embarque quando Tipo_Execucao_Transporte=veiculo_proprio — cadastro, contador de uso, plano de manutenção preventiva/corretiva e depreciação (seções 2 e 4).                                                                                                  | *Fase 0, revisão 26, novo transversal*                               |
| **Cad_Documento / Cad_Documento_Vinculo (GED, Fase 0)**                              | O registro fotográfico/documental da inspeção de saída, amarrado a Mov_Expedicao_Item_Inspecao via vínculo genérico (seção 3).                                                                                                                                                               | *Fase 0, revisão 26*                                                 |
| **Cad_Lote_Produto (Estoque)**                                                       | O lote sendo validado pela inspeção e enviado nesta linha de embarque (seção 2).                                                                                                                                                                                                             | *Fase 1 — Estoque, sem patch*                                        |
| **Cad_Posicao_Estoque (Estoque)**                                                    | A posição física de buffer/separação para onde um item vai ao ser separado (seção 2), e a posição exibida pela tela de disponibilidade da Fase 1.                                                                                                                                            | *Fase 1 — Estoque, sem patch*                                        |
| **Mov_Estoque_Movimento (Estoque)**                                                  | A transferência física real disparada quando um item passa a separado (seção 2) — mesmo tipo de movimento de transferência já usado em Estoque, sem tipo novo.                                                                                                                               | *Fase 1 — Estoque, sem patch*                                        |
| **Mov_Pedido_Item (Compras)**                                                        | Previsão de entrada via Data_Entrega_Prevista de pedidos de compra em aberto, lida pela tela de disponibilidade da Fase 1 quando falta saldo em Estoque (seção 2).                                                                                                                           | *Fase 1 — Compras, consulta, sem patch*                              |
| **Mov_Ordem_Producao / Mov_Ordem_Producao_Item (Produção)**                          | Status e previsão de conclusão de ordens de produção — inclusive por fase —, lidos pela mesma tela quando o item depende de produção personalizada ainda não concluída (seção 2).                                                                                                            | *Fase 1 — Produção, consulta, sem patch*                             |
| **Mov_Pedido_Venda_Item_Entrega_Programada (CRM & Vendas)**                          | O compromisso de entrega que este embarque cumpre — data, quantidade, local, modalidade de entrega (Incoterm), transportadora de referência e condição de cobrança do frete (seções 2 e 4).                                                                                                  | *Fase 1 — CRM & Vendas, gancho já deixado naquele módulo, sem patch* |
| **Mov_Nota_Fiscal_Saida / Mov_Nota_Fiscal_Saida_Item (CRM & Vendas)**                | O documento fiscal que acompanha fisicamente a mercadoria — a baixa de estoque já acontece na emissão dela; este módulo amarra o embarque físico à nota, e a rede pedido↔nota↔item resolve entregas divididas entre filiais (seção 2).                                                       | *Fase 1 — CRM & Vendas, sem patch*                                   |
| **Mov_Nota_Fiscal_Entrada / Mov_Nota_Fiscal_Entrada_Item (Compras)**                 | O CT-e/nota de serviço de frete, tratado como uma compra normal — a origem do custo real pago à transportadora (seção 5).                                                                                                                                                                    | *Fase 1 — Compras, revisão 9*                                        |
| **Mov_Pedido_Item_Inspecao (Compras)**                                               | O padrão espelhado por Mov_Expedicao_Item_Inspecao (seção 3) — mesma estrutura, sentido oposto (saída em vez de entrada).                                                                                                                                                                    | *Fase 1 — Compras, referência de padrão, sem vínculo direto de dado* |
| **Mov_Estoque_Condicao (Estoque)**                                                   | Adicionado nesta revisão (4): uma reprovação na inspeção de saída (seção 3) dispara Condicao=rejeitado, Origem_Tipo=mov_expedicao_item_inspecao; a tela de disponibilidade da Fase 1 (seção 2) consulta a Condicao vigente do item, incluindo o caso de venda a partir de Condicao=descarte. | *Fase 1 — Estoque, revisão 9, novo transversal*                      |
| **Mov_Pedido_Venda (CRM & Vendas)**                                                  | Adicionado nesta revisão (4): o pedido ao qual uma fatia de carga pertence, em Mov_Expedicao_Trecho_Carga (seção 6) — base do rateio de frete por trecho, permitindo chegar ao cliente (Mov_Pedido_Venda.ID_Participante_Cliente) depois.                                                    | *Fase 1 — CRM & Vendas, só referenciado*                             |
| **Cad_Gestao_Contrato / Mov_Gestao_Contrato_Consumo (Gestão de Contratos)**          | Adicionado nesta revisão (5): contrato de frete pré-estabelecido (por km ou por entrega) referenciado por Mov_Expedicao_Saida/Mov_Expedicao_Trecho (seções 4 e 6); cada embarque/trecho coberto gera um Mov_Gestao_Contrato_Consumo lá.                                                      | *Fase 6 — Gestão de Contratos, revisão 4, novo transversal*          |

8\. Notas para a sua revisão

Mesma lógica dos documentos anteriores: estas são decisões técnicas que assumi por conta própria para fechar uma estrutura concreta — nenhuma está travada.

- Frota própria, modelada de forma mínima na Revisão 2 (Tipo_Execucao_Transporte + texto livre), passou nesta revisão (3) a referenciar o Ativo Imobilizado de verdade (Cad_Ativo_Imobilizado, Fase 0, seção 12, revisão 26) — cadastro, contador de uso, plano de manutenção preventiva/corretiva e depreciação, todo ele mantido na Fase 0; este módulo só escolhe o ativo no embarque (ID_Ativo_Imobilizado, seção 2), sem entidade nova aqui.

- O registro fotográfico/documental da inspeção de saída (seção 3) vive inteiramente no GED (Cad_Documento e correlatas, Fase 0, seção 11) — este módulo não modela upload, formato de arquivo, nem limite de tamanho; isso é comportamento do GED, reaproveitado aqui como em qualquer outro módulo.

- A transição de Status=a_separar para separado (Mov_Expedicao_Saida_Item, seção 2) dispara um Mov_Estoque_Movimento de transferência comum para ID_Posicao_Separacao (Estoque) — este documento não modela se a posição de buffer é fixa por filial/área ou livre, nem distingue estruturalmente uma "posição de separação" de qualquer outra Cad_Posicao_Estoque; assumido que é uma posição comum, sem tipo especial.

- Confirmado por você: a tela de disponibilidade da Fase 1 (o que falta separar, cruzando Estoque, Produção e Compras) e a consulta de saldo/posição de outras filiais são leitura pura, sem estrutura de armazenamento nova, e sem disparar nada automaticamente — a decisão de transferir entre filiais ou dividir a entrega fica com o usuário (seção 2).

- Confirmado por você: dividir uma entrega entre filiais não exige vínculo explícito novo entre os Mov_Expedicao_Saida envolvidos — o vínculo comum é a rede pedido↔nota fiscal↔item, já referenciável via ID_Entrega_Programada e ID_Nota_Fiscal_Saida_Item (seção 2), reforçado pela sua observação de que pedido↔nota fiscal não é 1:1 (CRM & Vendas já cobre isso desde revisões anteriores).

- O gate de qualidade (Mov_Expedicao_Item_Inspecao, seção 3) segue deliberadamente desconectado de Mov_Estoque_Bloqueio (Estoque) — mesma decisão da Revisão 1. O que acontece depois de um Resultado=reprovado passou, nesta revisão (4), a ser modelado — mas no Estoque (Mov_Estoque_Condicao, seção 11 daquele documento), não aqui.

- Mov_Expedicao_Saida_Item.ID_Nota_Fiscal_Saida_Item (seção 2) segue podendo nascer vazio e ser preenchido depois — mesma decisão da Revisão 1, sem trava de sequência entre separação/nota/embarque.

- Mov_Expedicao_Saida_Custo_Frete e o ganho/perda de frete por cliente (seção 5) seguem exatamente como na Revisão 1 — nenhuma mudança nesta rodada.

- Mov_Expedicao_Trecho_Carga.Percentual_Rateio_Frete (seção 6) fixa a DIMENSÃO do rateio (pedido, confirmado por Alberto), mas não a fórmula de sugestão do percentual em si (por valor, peso, ou quantidade de itens do pedido dentro do embarque) — fica como camada de aplicação/motor de regra futuro, mesmo padrão de sugestão-nunca-obrigação já usado em todo o dicionário.

- Codigo_Rastreio agora existe tanto no cabeçalho (Mov_Expedicao_Saida, envio direto) quanto no trecho (Mov_Expedicao_Trecho, envio multimodal) sem validação cruzada entre os dois — quando há trechos, o do cabeçalho fica a critério da operação (vazio, ou replicando o rastreio de referência, por exemplo o do primeiro trecho).

- Não modelei Comércio Exterior/aduaneira nesta revisão — mesma decisão da Revisão 1; o tema pertence a Compras e Vendas.

- Este módulo segue sem construir nenhuma tela ou lógica de redirecionamento de rastreio — só armazena o dado (Codigo_Rastreio), agora em dois níveis possíveis (cabeçalho e trecho); a decisão de UX de redirecionamento ao link da transportadora segue pertencendo ao Portal do Cliente, módulo futuro.

- Revisão 5: contrato de frete pré-estabelecido (por km ou por entrega) fechado — Mov_Expedicao_Saida e Mov_Expedicao_Trecho ganham ID_Contrato opcional (Cad_Gestao_Contrato, Fase 6); quando preenchido, o custo é calculado na hora do embarque/trecho e gera Mov_Gestao_Contrato_Consumo (Fase 6, revisão 4), acumulando até fechar contra a nota fiscal da transportadora. Frete eventual (sem contrato) continua como compra avulsa, sem mudança.

- Revisão 6: fechamento de período (bloco=expedicao, Cad_Periodo_Fechamento_Filial, Fase 0, seção 10) passa a bloquear toda criação/alteração de Mov_Expedicao_Saida (seção 2) e Mov_Expedicao_Trecho (seção 6) numa competência fechada, sem distinguir saída para cliente, para produção, ou transferência entre filiais — confirmado literalmente por Alberto. Como Mov_Expedicao_Trecho não tem Filial própria, assumi que a verificação é feita por embarque carregado (via Mov_Expedicao_Trecho_Carga), não por um campo de competência independente no cabeçalho do trecho — nenhum campo novo adicionado a Mov_Expedicao_Trecho para isso. Assumi também, seguindo a regra confirmada por Alberto, que não há validação de pendência associada a este fechamento neste módulo (diferente de Compras, onde ela existe) — nenhuma outra trava ou aviso além do próprio bloqueio da entrada/alteração.

- Revisão 7 — Bloco 1 da validação geral (Relatório de Validação Geral e Desenho do Bloco 1): origem e destino do trecho desmembrados; chave primária de Mov_Expedicao_Trecho_Precedencia. A convenção completa (vigência, identidade + versão, sucessão de códigos oficiais, competência, CNPJ alfanumérico, um campo por informação, saldos guardados de período fechado, sequência de fechamento) vive na Fase 0, seções 2 e 10 (revisão 41).

- Revisão 8 — tipo lógico "código (n)" definido por Alberto — todo campo que identifica algo (inscrição, documento, agência, conta, número e série de nota, matrícula, código oficial) é caractere, nunca numérico: os zeros à esquerda fazem parte do código, e o padrão pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos revistos: Codigo_Rastreio. Convenção completa na Fase 0, seção 2.6 (revisão 42).

9\. Próximo Passo

A Revisão 2 incorporou os sete comentários trazidos depois da entrega da Revisão 1: separação em três fases explícitas com posição física de buffer; embarque por veículo próprio ou transportadora; rastreio por trecho/responsabilidade de execução; a tela de disponibilidade da Fase 1 como consulta cruzando Estoque, Produção e Compras; e o envio multimodal como rede de trechos com consolidação (N:1) e redistribuição (1:N).

A Revisão 3 fechou dois comentários: veículo próprio passou a referenciar o Ativo Imobilizado de verdade (Cad_Ativo_Imobilizado, Fase 0, seção 2); e a inspeção de saída ganhou registro fotográfico/documental via o GED já existente na Fase 0 (seção 3), o mesmo mecanismo replicado também em Compras, na entrada.

Esta Revisão 4 fecha mais dois: um item rejeitado na inspeção de saída (seção 3) passa a classificar Condicao no Estoque (Mov_Estoque_Condicao, novo transversal, Fase 1 — Estoque revisão 9) — rejeitado, reparar (volta a disponível) ou descartar (saldo separado); e o rateio de frete por trecho no envio multimodal (seção 6) passa a ter dimensão fixada — sempre por pedido, nunca peso/volume — permitindo custo de vendas por cliente a partir de rotas multimodais, o mesmo objetivo que o frete de envio direto já atende desde a Revisão 1. Nenhuma entidade nova neste módulo para o primeiro ponto — só referência e consulta ao novo motor do Estoque.

Esta Revisão 6 fecha o comportamento de fechamento de período para o módulo: com o bloco expedicao fechado (Cad_Periodo_Fechamento_Filial, Fase 0) para uma Filial+Competência, nenhuma criação ou alteração de Mov_Expedicao_Saida (seção 2) ou de Mov_Expedicao_Trecho (seção 6) é aceita — cobrindo, sem distinção de destino, saída para cliente, consumo por produção e transferência entre filiais, confirmado literalmente por Alberto. Nenhuma entidade nova neste módulo: a trava reaproveita inteiramente o mecanismo transversal já construído na Fase 0, e, diferente de Compras, sem validação de pendência associada.

*Fica de fora, sinalizado nas Notas: a fórmula de sugestão do Percentual_Rateio_Frete (por valor, peso, ou quantidade); a tela de redirecionamento de rastreio (Portal do Cliente); cadastro de motorista fixo por veículo; e Comércio Exterior/aduaneira. Como sempre, vá comentando o que estiver errado ou faltando nesta Revisão 6, e no final me avise para consolidar.*

*Revisão 7 — Bloco 1 da validação geral consolidado junto com a Fase 0 (revisão 41). Próximos passos combinados com Alberto: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação antes de consolidar.*

*Revisão 8 — tipo lógico "código" aplicado junto com a revisão 42 da Fase 0. Próximos passos combinados com Alberto: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação antes de consolidar.*

10\. Anexo --- Documento 415: coleta e painel da expedição (revisão 115)


Mov_Expedicao_Coleta

O caminhão que vai buscar: a sobra da safra na loja, as peças prontas na facção, o produto do recall.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Coleta** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Para onde vem. |
| **Origem_Tipo** | *enumeração {devolucao_venda, devolucao_consignacao, faccao, recall, outro, ordem_servico}* | --- |
| **ID_Origem** | *identificador do registro de origem, opcional* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | Onde buscar. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | --- |
| **Quantidade_Prevista** | *número, opcional* | --- |
| **Data_Prevista** | *data* | --- |
| **Data_Hora_Agendada** | *data/hora, opcional* | Revisão 116 (documento 418): a hora marcada para buscar, quando o endereço exige (HR4). |
| **Senha_Agendamento** | *texto (60), opcional* | Revisão 116 (documento 418): --- |
| **ID_Expedicao** | *referência (Mov_Expedicao_Saida), opcional* | A viagem que vai passar lá, quando aproveita a entrega. |
| **ID_Participante_Transportadora** | *referência (Cad_Participante), opcional* | --- |
| **Data_Hora_Chegada** | *data/hora, opcional* | --- |
| **Quantidade_Chegada** | *número, opcional* | O que foi contado na chegada. |
| **Status** | *enumeração {a_coletar, em_viagem, recebida, cancelada}* | --- |

10.1. O painel de gerenciamento da expedição

É consulta, sem tabela. Uma linha por entrega, com o que falta para ela sair.

| **Grupo** | **Coluna** | **De onde vem** |
|---|---|---|
| O quê | Tipo e número | Entrega, embarque, coleta, produção, conserto ou transferência a embarcar (revisão 117) |
| O quê | Filial | Pedido, embarque ou coleta |
| O quê | Pedido | O pedido de venda da entrega |
| O quê | Parceiro | O cliente, a oficina, o fornecedor, a outra filial ou o lugar da coleta |
| O quê | Produto | Item do pedido, do embarque ou da coleta |
| O quê | Quantidade | O que falta sair ou buscar |
| Quando | Último dia para sair | Data prometida menos os dias de transporte. Se o cliente não recebe no dia prometido, volta para o último dia em que recebe (HR2). Na coleta, a data prevista |
| Quando | Recebe no dia | O endereço recebe no dia prometido? Vazio: ninguém cadastrou |
| Quando | Agendado | A hora marcada com o cliente |
| Quando | Previsão | Fim da ordem de produção, ou a próxima entrega de compra |
| Quando | Em risco | O último dia já passou, ou a previsão é depois dele |
| Para onde | Ordem de produção | A ordem que vai usar o material, ou a que atende esta entrega |
| Para onde | Fase | A fase da ordem que precisa do material |
| Para onde | Projeto | A ordem marcada como projeto: a própria, a mãe ou a avó |
| Para onde | Cidade de destino | Do endereço de entrega do pedido. Sem ele, do endereço de entrega ou fiscal do parceiro. Só informa: quem junta é a distância |
| Para onde | Localização | `endereco`: o ponto é do próprio endereço. `cep`: é aproximado. Vazio: não há ponto, e a rota não calcula |
| Para onde | Forma de entrega | A do pedido. `uso_interno`: a peça vai para a bancada do conserto e não embarca |
| Para onde | Peso bruto | Quantidade × peso bruto do produto |
| Juntar | Mesmo cliente | Quantas outras linhas prontas vão para o mesmo parceiro, no mesmo endereço ou em endereço vizinho |
| Juntar | Vizinhos | Quantas outras linhas prontas vão para até `rota_raio_juntar_km`, de qualquer parceiro e em qualquer cidade, contando as coletas |
| Juntar | Dias, com o cliente | Quantos dias esta entrega anda para sair junto com a primeira do mesmo cliente |
| Juntar | Dias, com o vizinho | Quantos dias anda para sair junto com a primeira da vizinhança |
| Juntar | Consultar cliente | `nao`; `so_vizinho`: só para juntar com o vizinho passa do que ele aceitou; `sim`: passa até para juntar com as entregas dele mesmo |
| Estoque | Coberto | Disponível dividido pela ordem de aprovação dos pedidos (R11 do documento 251) |
| Estoque | Posição | Onde está a maior parte do produto. No item separado, a posição de separação |
| Estoque | Fora de condição | Rejeitado, em reparo ou descarte: não entra no coberto, e o operador precisa saber |
| Estoque | Vencido | Lote vencido na filial (VC8) |
| Estoque | Outras filiais | O disponível nas outras filiais. Só informa: a transferência é decisão da pessoa |
| Andamento | Situação | `separar`, `parcial`, `aguardando_producao`, `aguardando_compra`, `sem_previsao`, ou a situação do embarque ou da coleta |
| Andamento | Embarque | A viagem em que o item está |
| Andamento | Lote | O lote separado |
| Andamento | Nota fiscal | A nota que acompanha a mercadoria |
| Andamento | Transportadora | A do embarque ou da coleta |
| Andamento | Ficha de importação | `falta` quando a entrega vai para outro Estado, a origem é 3, 5 ou 8 e não há número (revisão 118, FI10). Vazio no resto |
| Andamento | Origem da mercadoria | A do lote; sem lote, a do produto (revisão 118) |
| Andamento | Qualidade | Só no que já está em separação: `nao_conforme`, o lote tem não conformidade sem destino; `inspecao`, espera o resultado; `reprovada`, a última inspeção da saída reprovou (revisão 119, QL19). Vazio no resto |

| **Nº** | **Regra** |
|---|---|
| **PE1** | O painel mostra **tudo** o que sai e o que tem de ser buscado, e não só a venda |
| **PE2** | A venda passa na frente da produção, e entre vendas vale a ordem de aprovação. Quem não tem cobertura diz por quê |
| **PE3** | A entrega que já está num embarque aparece uma vez só, com a situação do embarque. O que falta dela aparece em outra linha |
| **PE4** | A nota já emitida e a mercadoria ainda na doca continuam no painel até o embarque |
| **PE5** | A grade fechada só fica `separar` quando a caixa inteira está coberta |
| **PE6** | **Separar tudo da ordem ou do projeto.** A pessoa filtra pela ordem, pela fase ou pelo projeto e manda separar. O ERP abre uma separação só, com tudo o que está coberto, e mostra o que ficou faltando. O projeto traz as ordens filhas. O estoque continua sendo da venda primeiro, e depois da produção |
| **PE7** | **Juntar: primeiro o cliente, depois a distância** (decisão de 30/12/2026). O que é do mesmo cliente vai junto. Depois entra quem está perto, até `rota_raio_juntar_km`. **A cidade não junta nem separa:** a zona oeste de São Paulo junta com Osasco, e não com a zona leste. O mesmo cliente com endereços longe um do outro são dois destinos. A coleta entra na conta, e a retirada pelo cliente fica de fora |
| **PE8** | **Adiantar.** Só se adianta o que já está coberto, sem tirar de pedido aprovado antes. Se passa de `Dias_Antecipacao_Aceitos`, a pessoa consulta o cliente antes. A nota adiantada sai com a mercadoria |
| **PE9** | **O vencimento não anda** (decisão de 30/12/2026). A parcela da nota copia a data da parcela do pedido (`Mov_Pedido_Venda_Parcela.Data_Vencimento`), e o título copia a da nota (revisão 117, PN1). O ERP não conta o prazo de novo pela emissão da nota adiantada. Só muda se o cliente aceitar outra data. O ERP avisa quando o título vence antes da parcela, e quando o adiantamento muda o mês do faturamento e do imposto |
| **PE10** | **Onde fica.** Vale o ponto do endereço; sem ele, o do CEP, que é aproximado. Entrega confirmada com localização propõe o ponto certo para o cadastro, e a pessoa aceita. Sem ponto nenhum, a rota não inventa: mostra a linha à parte |
| **PE11** | **O ERP sugere a rota, e a pessoa decide.** Ele lê do painel o que está pronto e não está em viagem, e não vai por transportadora. A sugestão não reserva, não separa e não emite nota. Aceita, ela abre o embarque |
| **PE12** | **A ordem da conta.** (1) Entra tudo o que precisa sair naquele dia. (2) Junta os vizinhos, e quem está no caminho. (3) Com o lugar que sobra, entram as entregas futuras **do mesmo cliente**. (4) Só depois, as futuras dos **vizinhos**. O que passa do que o cliente aceitou não entra: aparece ao lado, para consultar. O adiantado nunca tira o lugar do que vence |
| **PE13** | **O que nunca passa:** o peso e o volume do veículo, em cada trecho, porque a coleta sobe enquanto a entrega desce; o número de paradas; e o tempo da viagem. O cliente que sozinho passa do tempo vai sozinho, com aviso |
| **PE14** | **A ordem das paradas** é a mais curta. Até 9 paradas, a conta é exata. Com mais, é aproximada. O carregamento é ao contrário: a última entrega entra primeiro no caminhão |
| **PE15** | **A pessoa muda o que quiser:** tira parada, troca a ordem, troca o veículo. O ERP refaz os quilômetros e confere o peso. O motivo de descartar fica guardado |
| **PE16** | **A distância** é a linha reta mais o fator, e serve para comparar caminhos, não para pagar frete. Com serviço de mapa, vale a dele (`Fonte_Distancia`) |
| **PE17** | **Conserto e transferência (revisão 117).** A peça reservada para uma ordem de serviço e a mercadoria reservada para outra filial são linhas do painel. Entram na mesma fila da venda, pela hora da reserva, e na frente da produção. O último dia da peça é a data em que o conserto precisa dela ou, sem essa data, o prazo do conserto |
| **PE18** | O que já está num embarque sai desta linha e aparece na do embarque (PE3). A peça de uso interno aparece para separar, e não entra na rota nem na conta de juntar |
| **PE19** | Falta peça para o conserto, e o produto não tem política de reposição: a sugestão de compra pede só a parte do conserto, com o motivo `garantia`. Com política, é ela que sugere |

11\. Anexo --- Documento 415: a rota sugerida (revisão 115)


Mov_Expedicao_Rota

Uma viagem sugerida pelo ERP: que caminhão, que paradas e quantos quilômetros. Só vira embarque quando alguém aceita (PE11).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Rota** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | De onde sai. |
| **Data_Saida** | *data* | --- |
| **Hora_Saida** | *código (5), opcional* | Revisão 116 (documento 418): No formato `HH:MM`. O ERP atrasa a saída quando chegar cedo só faria o caminhão esperar (HR3). |
| **Viagem_Do_Dia** | *número* | Revisão 116 (documento 418): 1, ou 2 quando o mesmo caminhão volta e sai de novo (HR10). |
| **ID_Veiculo_Transporte** | *referência (Cad_Veiculo_Transporte), opcional* | O menor que leva a carga. Vazio: não há veículo livre para ela. |
| **ID_Expedicao** | *referência (Mov_Expedicao_Saida), opcional* | O embarque que nasceu quando a rota foi aceita. |
| **Fonte_Distancia** | *enumeração {linha_reta, mapa}* | --- |
| **Km_Previsto** | *número* | Com a volta, se o parâmetro mandar. |
| **Minutos_Previsto** | *número* | Direção e paradas. |
| **Peso_Kg** | *número* | O maior peso no caminhão em algum trecho. |
| **Volume_M3** | *número, opcional* | O maior volume em algum trecho. |
| **Km_Separado** | *número, opcional* | Quantos quilômetros seriam com uma viagem para cada parceiro. A diferença é a economia. |
| **Raio_Km** | *número* | O `rota_raio_juntar_km` usado nesta sugestão. A pessoa pode ter mudado na tela. |
| **Economia_Percentual** | *número* | O `rota_economia_minima_percentual` usado nesta sugestão. |
| **Km_Realizado** | *número, opcional* | --- |
| **Status** | *enumeração {sugerida, aceita, descartada, concluida}* | --- |
| **ID_Usuario** | *referência (Cad_Usuario), opcional* | Quem aceitou ou descartou. |
| **Data_Hora_Decisao** | *data/hora, opcional* | --- |
| **Motivo** | *texto (300), opcional* | Por que descartou ou mudou. |

Mov_Expedicao_Rota_Parada

Cada lugar em que o caminhão para, na ordem.

*Vigência: não.*

*Único: (ID_Rota, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Parada** | *identificador* | --- |
| **ID_Rota** | *referência (Mov_Expedicao_Rota)* | --- |
| **Sequencia** | *número* | A ordem da visita. O carregamento é na ordem contrária (PE14). |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Endereco** | *referência (Cad_Participante_Endereco), opcional* | --- |
| **Km_Desde_Anterior** | *número* | --- |
| **Hora_Prevista** | *data/hora, opcional* | --- |
| **Minutos_Espera** | *número, opcional* | Revisão 116 (documento 418): quanto o caminhão espera até poder descarregar. |

Mov_Expedicao_Rota_Parada_Item

O que se entrega ou se busca em cada parada.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item** | *identificador* | --- |
| **ID_Parada** | *referência (Mov_Expedicao_Rota_Parada)* | --- |
| **ID_Entrega_Programada** | *referência (Mov_Pedido_Venda_Item_Entrega_Programada), opcional* | Quando é entrega. |
| **ID_Coleta** | *referência (Mov_Expedicao_Coleta), opcional* | Quando é para buscar. Um dos dois é obrigatório, e só um. Revisão 117 (documento 421): as origens agora são quatro, e só uma é preenchida. |
| **ID_Ordem_Servico_Item** | *referência (Mov_Ordem_Servico_Item), opcional* | Revisão 117 (documento 420): quando é peça ou produto de garantia. Só uma das origens é preenchida. |
| **ID_Transferencia_Item** | *referência (Mov_Transferencia_Filial_Item), opcional* | Revisão 117 (documento 421): quando é transferência entre filiais. |
| **Quantidade** | *número* | --- |
| **Peso_Kg** | *número, opcional* | Vazio: o produto não tem peso no cadastro, e a rota avisa. |
| **Motivo_Entrada** | *enumeração {prazo, mesmo_cliente, vizinho}* | Por que entrou nesta viagem (PE12). |
| **Dias_Adiantados** | *número* | Zero quando saiu no prazo. |

12\. Anexo --- Documento 418: horário do cliente e restrição de caminhão (revisão 116)


Cad_Restricao_Circulacao

Uma regra de cidade que proíbe caminhão numa área: zona de restrição ou rodízio. Serve para qualquer município.

*Vigência: sim.*

*Único: (ID_Municipio, Nome, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Restricao** | *identificador* | --- |
| **ID_Restricao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Restricao_Circulacao_Versao). ID_Restricao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Municipio** | *referência (Cad_Municipio)* | --- |
| **Nome** | *texto (100)* | --- |
| **Peso_Bruto_Acima_Kg** | *número, opcional* | Atinge o veículo cujo peso (tara mais capacidade) passa disto. |
| **Comprimento_Acima_M** | *número, opcional* | Atinge o que passa disto. |
| **Largura_Acima_M** | *número, opcional* | --- |
| **Eixos_Acima** | *número, opcional* | --- |
| **Vale_Feriado** | *booleano* | Falso: no feriado, a regra não vale. |
| **Fundamento** | *texto (200)* | O ato da prefeitura. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Restricao_Circulacao_Horario

Quando a regra proíbe. No rodízio, cada linha traz os finais de placa do dia.

*Vigência: sim.*

*Único: (ID_Restricao, Dia_Semana, Hora_Inicio, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Restricao_Horario** | *identificador* | --- |
| **ID_Restricao** | *referência (Cad_Restricao_Circulacao)* | --- |
| **Dia_Semana** | *enumeração {segunda, terca, quarta, quinta, sexta, sabado, domingo}* | --- |
| **Hora_Inicio** | *código (5)* | No formato `HH:MM`. |
| **Hora_Fim** | *código (5)* | No formato `HH:MM`. `24:00` é o fim do dia. |
| **Finais_Placa** | *código (10), opcional* | Os finais atingidos, juntos: `12`. Vazio: todas as placas. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Restricao_Circulacao_Ponto

O contorno da área, ponto a ponto, na ordem. O último liga ao primeiro. Com menos de três pontos, a rota não enxerga a regra, e o ERP avisa.

*Vigência: sim.*

*Único: (ID_Restricao, Sequencia, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Restricao_Ponto** | *identificador* | --- |
| **ID_Restricao** | *referência (Cad_Restricao_Circulacao)* | --- |
| **Sequencia** | *número* | --- |
| **Latitude** | *número* | --- |
| **Longitude** | *número* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Veiculo_Autorizacao

A licença que deixa o veículo rodar na área proibida: a autorização do caminhão pequeno, a de perecível, a de mudança.

*Vigência: sim.*

*Único: (ID_Veiculo_Transporte, ID_Restricao, Dia_Semana, Hora_Inicio, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Veiculo_Autorizacao** | *identificador* | --- |
| **ID_Veiculo_Transporte** | *referência (Cad_Veiculo_Transporte)* | --- |
| **ID_Restricao** | *referência (Cad_Restricao_Circulacao)* | --- |
| **Numero** | *texto (60)* | --- |
| **Dia_Semana** | *enumeração {todos, segunda, terca, quarta, quinta, sexta, sabado, domingo}* | --- |
| **Hora_Inicio** | *código (5), opcional* | No formato `HH:MM`. Vazio: vale o dia inteiro. |
| **Hora_Fim** | *código (5), opcional* | No formato `HH:MM`. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | A autorização guardada. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

12.1. Regras HR1 a HR10

| **Nº** | **Regra** |
|---|---|
| **HR1** | **Na venda.** Ao marcar a data da entrega, o ERP avisa se o cliente não recebe naquele dia. É o momento de corrigir, porque ainda não há caminhão nem nota |
| **HR2** | **No painel.** Se a data ficou num dia sem recebimento, o último dia para sair volta para o dia anterior em que o cliente recebe. O feriado conta como dia sem recebimento, salvo linha própria |
| **HR3** | **Na rota.** A descarga inteira tem de caber dentro do horário. O caminhão pode chegar antes e esperar, e a espera conta no tempo da viagem. A saída da filial atrasa quando isso evita a espera |
| **HR4** | **Agendamento.** Quem exige hora marcada só entra na rota com ela. A janela é a hora marcada, mais ou menos a tolerância |
| **HR5** | **Caminhão que não entra.** A regra atinge o veículo que passa de **qualquer** medida informada. Sem medida informada, atinge todos. No endereço, vale o tamanho máximo do acesso |
| **HR6** | **Zona e rodízio** proíbem a parada, a saída e a volta à filial dentro da área, naquele dia e horário. A autorização vigente do veículo libera o período dela |
| **HR7** | **O caminho não é conferido.** A rota sabe onde o caminhão para, e não por que rua passa. Avenida proibida continua com o motorista, até haver serviço de mapa com perfil de caminhão |
| **HR8** | **Sem peso, tamanho ou placa** no cadastro do veículo, o ERP trata como atingido. Assim erra para o lado seguro |
| **HR9** | **Quem fica de fora** aparece com o motivo: não recebe no dia, falta agendar, caminhão não entra, ou não dá tempo. A pessoa decide |
| **HR10** | **Segunda viagem.** Faltou caminhão, e um volta cedo: o ERP sugere outra viagem para ele, com o tempo de carregar. As duas juntas não passam do tamanho da viagem. Nelas não entra entrega adiantada, para não atrasar a que vence |

13\. Anexo --- Documento 421: a entrega (revisão 117)


Mov_Entrega

O que aconteceu na chegada ao cliente. O ERP parava no embarque.

*Vigência: não.*

*Único: (ID_Expedicao, ID_Nota_Fiscal_Saida, Numero_Tentativa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Entrega** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **ID_Expedicao** | *referência (Mov_Expedicao_Saida)* | --- |
| **ID_Nota_Fiscal_Saida** | *referência (Mov_Nota_Fiscal_Saida), opcional* | --- |
| **ID_Parada** | *referência (Mov_Expedicao_Rota_Parada), opcional* | Quando saiu pela rota. |
| **Numero_Tentativa** | *número* | --- |
| **Data_Hora_Chegada** | *data/hora* | --- |
| **Resultado** | *enumeração {entregue, recusa_parcial, recusa_total, ausente, endereco_errado, extraviada}* | --- |
| **Nome_Recebedor** | *texto (100), opcional* | --- |
| **Documento_Recebedor** | *código (14), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O canhoto ou a foto. |
| **ID_Dfe_Evento** | *referência (Mov_Dfe_Evento), opcional* | O comprovante ou o insucesso enviado à Sefaz. |
| **Origem** | *enumeração {motorista, transportadora, cliente, edi, manual}* | --- |
| **Observacao** | *texto (300), opcional* | --- |

Mov_Entrega_Item

O que o cliente aceitou e o que voltou.

*Vigência: não.*

*Único: (ID_Entrega, ID_Item_Expedicao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Entrega_Item** | *identificador* | --- |
| **ID_Entrega** | *referência (Mov_Entrega)* | --- |
| **ID_Item_Expedicao** | *referência (Mov_Expedicao_Saida_Item)* | --- |
| **Quantidade_Aceita** | *número* | --- |
| **Quantidade_Recusada** | *número* | --- |
| **Quantidade_Avariada** | *número* | --- |
| **ID_Motivo** | *referência (Cad_Classe_Sistema, domínio = motivo_devolucao), opcional* | --- |

13.1. Regras EN1 a EN6

| **Nº** | **Regra** |
|---|---|
| **EN1** | Embarque não é entrega. O pedido só passa a **entregue** com este registro. Quando o cliente retira, a saída já é a entrega |
| **EN2** | Recusa abre a devolução e a coleta, e a mercadoria volta ao estoque como rejeitada até alguém ver |
| **EN3** | Avaria no caminho: o ERP separa o que cobrar da transportadora |
| **EN4** | **Receita:** a venda vira receita quando o cliente recebe, ou no embarque, conforme o frete combinado. Nota do mês com mercadoria ainda no caminho sai do resultado do mês e volta no seguinte (`Mov_Receita_Em_Transito`) |
| **EN5** | O início da garantia e o prazo de devolução contam daqui |
| **EN6** | Sem confirmação depois do prazo, o ERP cobra a transportadora ou o motorista |
