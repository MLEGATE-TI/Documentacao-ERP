**ERP --- ESPECIFICAÇÃO TÉCNICA · FASE 1 · MÓDULO 3**

**Estoque**

*Locais de estoque, tipos de movimento parametrizáveis, movimentação,
posição física, custo médio (diário/mensal) e inventário*

*Revisão 30 --- consolidação da revisão 120 do dicionário (documento 427; D-N1065 e D-N1066): sem entidade nova. O que falta no almoxarifado aponta para a requisição de compra.*

*Revisão 29 --- consolidação da revisão 119 do dicionário (documento 425; D-N1062 e D-N1064): **13 entidades novas**: plano de inspeção, inspeção, não conformidade, concessão, ação corretiva e instrumentos. Correção: cada rejeição conta à parte no estoque. Regras QL1 a QL21.*

*Revisão 28 --- consolidação da revisão 118 do dicionário (documento 423; D-N1058, D-N1060 e D-N1061): sem entidade nova. O lote guarda a origem da mercadoria e o número da ficha de importação. A alíquota de 4% entra no limite do crédito da transferência (TF4).*

*Revisão 27 --- consolidação da revisão 117 do dicionário (documentos 420 e 421; D-N1055 a D-N1057): **6 entidades novas**: transferência entre filiais, com a escolha do ICMS por ano, e remessa que precisa voltar, com o prazo por Estado. Reserva e sugestão de compra para o conserto. Inventário por lote.*

*Revisão 26 --- consolidação da revisão 115 do dicionário (documentos 410 a 416; D-N1035 a D-N1051): **11 entidades novas**: análise e mistura de lote, ficha do produto químico, resíduos com manifesto e produto vencido. O local diz se conta no disponível. A sugestão de compra passa a ser uma por produto **e data de necessidade** (LG7, muda a R9 do documento 251). Regras LG1 a LG9 e VC1 a VC10.*

*Revisão 25 --- consolidação da revisão 103 do dicionário (documento 375; D-N979 a D-N982): **4 entidades novas**, das normas de inventário, da perda do estoque e da requisição de material. Regras **IV1 a IV7** e **AX1 a AX3**. A lista está na seção 21.*

*Revisão 24 --- consolidação da revisão 94 do dicionário (documento 351, Q351-3): **1 campo novo**, `Cad_Tipo_Movimento_Estoque.Perda_Com_Estorno_Credito`: a perda registrada no estoque sugere a nota de débito 07. A regra NF2 está no arquivo 10, anexo 70.*

*Revisão 23 --- consolidação da revisão 89 do dicionário (documento 334; D-N909 a D-N911): **a reclassificação passa a abrir e montar embalagem**. A lista está no anexo, seção 20.*

*Revisão 22 --- consolidação da revisão 88 do dicionário (documento 332; D-N903 a D-N907): **correção das definições** (identidades, obrigatoriedade, tamanhos e unicidades). Nenhuma entidade nem campo novo. A lista completa está no anexo, seção 19.*

*Revisão 21 --- consolidação da revisão 86 do dicionário (documento 328; D-N897): **nenhuma entidade nem campo novo**. Entram **MG1 e MG4** no `Mov_Estoque_Movimento.Origem_Tipo`: o movimento de origem `migracao` nasce **pelo caminho de criação do Estoque** e o módulo **responde por consulta o valor em estoque por conta contábil** (Fase 0, anexo 58).*

*Revisão 20 --- consolidação da revisão 77 do dicionário (documento 298 e D-N828: Q298-1 a Q298-6): um valor de enumeração novo, `migracao`, em `Mov_Estoque_Movimento.Origem_Tipo` (o saldo inicial do estoque trazido do sistema anterior, na data de corte; Fase 0, anexo 48). Nenhuma entidade nova.*

*Revisão 19 --- consolidação da revisão 57 do dicionário (documento 251, versão 5 (D-N640, D-N661 e D-N662: estoque proativo, com a fila de produção, aprovado por Alberto)): 2 entidades novas (anexo, seção 18); o estoque proativo: política de reposição (`Cad_Estoque_Politica_Reposicao`) e sugestão de reposição (`Mov_Estoque_Sugestao`), com o disponível sempre derivado, FEFO e FIFO por produto e compra automática só em rascunho (documento 251).*

*Revisão 18 --- consolidação da revisão 32 do dicionário (documentos 172, 175 e 176, com as respostas de Alberto de 05/11/2026): 2 entidades existentes alteradas; texto e conta contábil do item do inventário (H010) e os quatro motivos novos da reclassificação do K220 (documentos 175 e 176).*

*Revisão 17 --- consolidação da revisão 30 do dicionário (documentos 156, 161, 164 e 168 e a Q138-3, com as respostas de Alberto de 03/11/2026): 3 entidades existentes alteradas; material de terceiros sem valor: Propriedade_Movimento no tipo de movimento, Propriedade e participante proprietário no movimento e no saldo (documento 168, G10; Q168-2).*

*Revisão 16 --- consolidação da revisão 27 do dicionário (documentos 146, 147, 148 e 149, com as respostas de Alberto de 29/10/2026): 1 entidades existentes alteradas; valor consumo_servico na origem do movimento de estoque (documento 148, Q148-12).*

*Revisão 15 --- consolidação da revisão 3 do dicionário (documentos 33 a 46, aprovada por Alberto em 12/10/2026): 1 entidades novas (anexo, seção 17); 3 entidades existentes alteradas. O dicionário passa de 543 para 829 entidades, construída junto com a Fase 0 e os demais módulos alterados.*

*Revisão 14 --- Bloco 3 da validação geral do dicionário (folha e
eSocial, jurídico), construída junto com a revisão 45 da Fase 0 e com o
novo módulo Fase 8 --- Jurídico: Cad_Estoque_Escopo_Usuario aposentada
(seção 13): o recorte de dado por local, produto e classificação passa
para Cad_Usuario_Escopo da Fase 0, com Modulo = estoque, sem mudança da
regra de aplicação.*

*Revisão 13 --- construída junto com a revisão 42 da Fase 0: tipo lógico
\"código (n)\" definido por Alberto --- todo campo que identifica algo
(inscrição, documento, agência, conta, número e série de nota,
matrícula, código oficial) é caractere, nunca numérico: os zeros à
esquerda fazem parte do código, e o padrão pode passar a aceitar letras
ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos
revistos: Cep, Chave_Acesso, Codigo_Postal_Exterior, Numero_Nota_Fiscal,
Serie_Nota_Fiscal.*

*Revisão 12 --- Bloco 1 (fundação) da validação geral do dicionário
pedida por Alberto, construído junto com a revisão 41 da Fase 0 ---
vigência explícita em todas as tabelas com o trio
Vigencia_Inicio/Vigencia_Fim/Motivo_Vigencia (fim inclusivo e sempre
preenchido, 31/12/9999 quando indefinido) e ID da versão nos cadastros
mestres referenciados; Cad_Local_Estoque_Endereco padronizado (CEP,
campos próprios, sem ID_Estado); Cad_Estoque_Periodo_Custo_Medio
rebaixada a registro histórico; novas Mov_Saldo_Estoque e
Mov_Saldo_Estoque_Valor (saldos guardados por período fechado, definidos
por Alberto); chave primária de Cad_Tipo_Movimento_Estoque_Empresa;
número e série da nota de ajuste desmembrados; competência e chave de
acesso de 44 caracteres (CNPJ alfanumérico).*

*Revisão 11 --- fechamento de estoque por categoria, decorrente da
revisão geral de módulos pedida por Alberto (\"o fechamento_estoque de
estoque tem que fazer os lançamentos por categoria, não da para ser um
pacotão so\"): o lançamento agregado mensal (seção 7) deixa de ser um
valor único e passa a gerar um Mov_Lancamento por Classe/Família de
produto (Cad_Produto_Servico_Dimensao_Valor, Fase 0), resolvido pelo
Motor de Regras; a categoria de produção sai deste agregado (seção 8),
porque passou a se contabilizar sozinha, em tempo real, pelo módulo de
Produção (Fase 1, revisão 11)*

*Revisão 10 --- migração do status de fechamento do Estoque para o motor
genérico da Fase 0 (Cad_Periodo_Fechamento_Filial, bloco \"estoque\"):
Cad_Estoque_Periodo_Custo_Medio aposentado como mecanismo de status;
travamento por competência fechada passa a cobrir TODA movimentação de
estoque, nos dois modos de custo médio*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Introdução

Este documento especifica o terceiro módulo da Fase 1 --- Estoque --- no
mesmo formato usado nos módulos anteriores: função e dados juntos,
entidade por entidade, sempre referenciando os motores transversais da
Fase 0 (Cad_Participante, Cad_Filial, Cad_Empresa, Cad_Produto_Servico,
Cad_Motor_Regra) e o módulo de Compras (Mov_Pedido_Item,
Mov_Nota_Fiscal_Entrada_Item, Mov_Pedido_Item_Inspecao) em vez de
redefini-los. A movimentação física de estoque ficou deliberadamente
fora do Fase 0 --- combinado com você desde a revisão original do
dicionário --- para ser tratada aqui.

A Revisão 3 incorporou identificação do participante terceiro,
recebimento sem pedido amarrado direto na nota, e inventário com
múltiplas contagens e nota fiscal de ajuste. A Revisão 4, resultado de
uma autorrevisão que fiz a pedido seu sobre a própria Revisão 3, trouxe:
tipo de movimento por empresa/grupo societário; ajuste de inventário
desmembrado em positivo/negativo; devolução amarrada na saída original;
data/hora em toda movimentação; nota fiscal de ajuste do inventário como
entidade própria; bloqueio de estoque; e controle de acesso por
local/produto/classificação de produto. A Revisão 5 modelou
Cad_Lote_Produto, e o custo médio de produtos controlados passou a poder
ser apurado por lote. As Revisões 6 a 8 fecharam fronteiras com CRM &
Vendas e Produção. A Revisão 9 acrescentou a seção 11, Condição do
Estoque e Resolução de Rejeição (Mov_Estoque_Condicao), pedida por
Alberto a partir de um comentário sobre a inspeção de saída da
Expedição. Continua no mesmo ritmo: comente o que ainda estiver errado
ou faltando, e no final me avise para consolidar.

Esta é a Revisão 10, pedida por Alberto ao confirmar que o bloco de
fechamento genérico da Fase 0 (Cad_Bloco_Fechamento /
Cad_Periodo_Fechamento / Cad_Periodo_Fechamento_Filial, Fase 0 seção 10)
se aplica também ao Estoque --- \"estoque, correto\" --- travando TUDO,
não só o custeio: Cad_Estoque_Periodo_Custo_Medio é aposentado como
mecanismo de status de período (o ponteiro único por filial, usado só no
modo mensal), substituído pelo controle por Filial+competência de
Cad_Periodo_Fechamento_Filial, bloco=\"estoque\";
Mov_Estoque_Fechamento_Custo_Medio continua existindo, agora
referenciando o período genérico em vez do antigo ponteiro; e o
travamento por competência fechada passa a cobrir TODA movimentação de
estoque (entrada, saída, transferência, ajuste), não só a apuração de
custo médio, e nos dois modos (diário e mensal) --- ver seção 5
(Movimentação), seção 7 (Custo Médio) e Notas para o registro explícito
desta extensão de escopo.

Fica FORA desta revisão, por decisão de escopo (não por esquecimento):
controle de número de série individual (equipamentos, ativos); reserva
de estoque para pedido de venda (depende do módulo de CRM & Vendas,
ainda não especificado); requisição interna de consumo como um processo
formal (fica só o gancho de origem do movimento, ver seção 5); e o
controle do que está \"em elaboração\" dentro de uma ordem de produção
--- o material sai do Estoque por um movimento normal e só volta por
outro movimento normal quando o produto fica pronto; o que acontece
entre esses dois pontos é assunto de um futuro Módulo de Produção (ver
seção 8).

2\. Locais de Estoque

Uma filial (Cad_Filial, Fase 0) pode ter mais de um local físico de
estoque --- um depósito e uma loja, por exemplo --- e é o local, não a
filial, que carrega saldo.

Cad_Local_Estoque

Um local físico onde produtos ficam guardados ou em trânsito.

*Vigência: não --- é um cadastro simples de local; o que varia no tempo
é o saldo nele, nunca armazenado (ver seção 5).*

*Único: (ID_Filial, Nome_Local).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Local** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Nome_Local** | *texto* | --- |
| **Descricao** | *texto, opcional* | Adicionado nesta revisão: o Nome_Local sozinho pode não ser suficiente para identificar o local, ex.: um depósito terceirizado (\"Openbox --- Galpão 3\"). O endereço estruturado, quando existir, fica em Cad_Local_Estoque_Endereco (abaixo) --- este campo é só um complemento textual livre. |
| **Tipo** | *enumeração {deposito, loja, producao, transito, terceiros, consignacao, faccao, garantia}* | \"transito\" cobre mercadoria em deslocamento entre locais/filiais. \"terceiros\" adicionado na revisão anterior, para armazenagem em local de um operador logístico (ex.: Openbox) --- nesse caso o endereço em Cad_Local_Estoque_Endereco normalmente é obrigatório. \"producao\" é mantido como redundância útil para consulta --- um local físico dentro da área fabril que ainda guarda material disponível, não confundir com o material já consumido dentro de uma ordem de produção, que fica fora do escopo deste módulo (ver seção 8). Revisão 115 (documento 415): `consignacao`: o que é nosso e está na loja do cliente. `faccao`: o que está na oficina. |
| **Conta_No_Disponivel** | *booleano* | Revisão 115 (documento 415): se o que está aqui pode ser prometido a um cliente. Verdadeiro no depósito, na loja própria e no armazém contratado. Falso no trânsito, na facção e na loja do consignatário (LG1). |
| **ID_Participante_Terceiro** | *referência (Cad_Participante, opcional)* | Adicionado nesta revisão: obrigatório na prática quando Tipo=terceiros --- identifica QUEM (o operador logístico) está de posse do bem, informação exigida no SPED para mercadoria em poder de terceiros. Reaproveita o cadastro único de participante do Fase 0, sem duplicar dado do terceiro aqui. |
| **Status** | *enumeração {ativo, inativo}* | --- |

Cad_Local_Estoque_Endereco

Endereço estruturado de um local de estoque --- mesmo conjunto de campos
de Cad_Participante_Endereco (Fase 0, revisão 41), aplicado por local.
Padronizado na revisão 12: CEP, número, complemento e bairro em campos
próprios, estado derivado do município e campos de texto para endereço
no exterior.

*Vigência: sim --- o endereço pode mudar (o operador logístico troca de
galpão, por exemplo) independente do resto do cadastro do local.*

  ---------------------------- ---------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**        **Descrição / regra**

  **ID_Endereco**              *identificador*        ---

  **ID_Local**                 *referência            ---
                               (Cad_Local_Estoque)    
                               --- identidade*        

  **Cep**                      *código (8)*           Adicionado na revisão 12: obrigatório
                                                      para endereço no Brasil. Só dígitos, sem
                                                      máscara.

  **ID_Tipo_Logradouro**       *referência            Tabela 20 do eSocial.
                               (Cad_Classe_Sistema,   
                               Fase 0, domínio =      
                               tipo_logradouro,       
                               opcional)*             

  **Logradouro**               *texto*                Só o nome do logradouro --- número,
                                                      complemento e bairro têm campo próprio.

  **Numero**                   *texto*                Aceita \"S/N\".

  **Complemento**              *texto, opcional*      ---

  **Bairro**                   *texto, opcional*      ---

  **ID_Municipio**             *referência            Obrigatório no Brasil; o estado sai do
                               (Cad_Municipio, Fase   município (ID_Estado removido na revisão
                               0, opcional)*          12).

  **ID_Pais**                  *referência (Cad_Pais, ---
                               Fase 0)*               

  **Cidade_Exterior**          *texto, opcional*      Só fora do Brasil.

  **Regiao_Exterior**          *texto, opcional*      Estado, província ou região no exterior.

  **Codigo_Postal_Exterior**   *código (até 12),      ---
                               opcional*              

  **Vigencia_Inicio**          *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                 Último dia em que esta versão vale
                                                      (inclusive). Sempre preenchida:
                                                      31/12/9999 quando o fim é indefinido
                                                      (versão vigente) --- convenção da Fase
                                                      0, seção 2.

  **Motivo_Vigencia**          *texto, opcional*      Por que esta versão foi criada.
  ---------------------------- ---------------------- ----------------------------------------

3\. Recebimento Físico e Conferência

O módulo de Compras já trata a fidelidade fiscal/financeira da nota
(nunca recalcular valores), a divergência acumulada entre nota e pedido,
e a inspeção de QUALIDADE quando exigida. O que falta, e é função deste
módulo, é a contagem física em si --- quanto de fato chegou e foi
guardado, e em qual local.

Mov_Recebimento_Fisico

O registro da contagem física de uma mercadoria recebida --- pode haver
mais de um recebimento por item, no caso de entrega parcelada em
diversas notas.

*Vigência: não.*

  ------------------------------- -------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                  **Descrição / regra**

  **ID_Recebimento**              *identificador*                  ---

  **ID_Pedido_Item**              *referência (Mov_Pedido_Item,    A linha do pedido sendo recebida
                                  Fase 1 --- Compras, opcional)*   fisicamente, quando existir. Passou a
                                                                   ser opcional nesta revisão.

  **ID_Nota_Item**                *referência                      Adicionado nesta revisão: amarração
                                  (Mov_Nota_Fiscal_Entrada_Item,   direta com a nota fiscal, para o caso de
                                  Fase 1 --- Compras, opcional)*   nota SEM pedido (já suportado em Compras
                                                                   --- pequenas despesas, cartão
                                                                   corporativo) cujo item ainda assim
                                                                   precisa entrar fisicamente no estoque.
                                                                   Pelo menos um entre ID_Pedido_Item e
                                                                   ID_Nota_Item precisa estar preenchido
                                                                   --- todo recebimento fica sempre
                                                                   rastreável até o documento de origem.

  **Data_Hora_Recebimento**       *data/hora*                      Passou de \"data\" para \"data/hora\" na
                                                                   Revisão 4 --- necessário para sequenciar
                                                                   o movimento de entrada automático gerado
                                                                   por este recebimento (seção 5).

  **Quantidade_Recebida**         *número*                         A contagem física real --- pode divergir
                                                                   da nota fiscal (essa divergência
                                                                   fiscal/financeira já é tratada em
                                                                   Compras; aqui é especificamente a
                                                                   contagem física que confirma ou não o
                                                                   que a nota diz).

  **ID_Local_Estoque**            *referência (Cad_Local_Estoque)* Onde a mercadoria foi de fato guardada.

  **ID_Participante_Recebedor**   *referência (Cad_Participante)*  Quem contou/recebeu --- mesmo cadastro
                                                                   único do Fase 0.
  ------------------------------- -------------------------------- ----------------------------------------

*Comportamento de aplicação: a confirmação de um Mov_Recebimento_Fisico
dispara automaticamente um Mov_Estoque_Movimento de entrada (seção 5) no
Local de Estoque informado --- é assim que a mercadoria de fato entra no
saldo. Quando há pedido, combinado com a inspeção de qualidade
(Mov_Pedido_Item_Inspecao, Fase 1 --- Compras), fecha a condição
completa de encerramento de uma linha de pedido: Mov_Pedido_Item só
conta como efetivamente recebida quando (a) existe
Mov_Recebimento_Fisico com Quantidade_Recebida compatível, e (b) o item
não requer inspeção, ou requer e tem Resultado=aprovado. Quando não há
pedido (ID_Nota_Item preenchido, ID_Pedido_Item vazio), não existe linha
de pedido para encerrar --- o recebimento só serve para dar entrada
física no estoque, rastreada até a nota.*

4\. Tipos de Movimento

Adicionado na Revisão 3: cada empresa define seus próprios tipos de
movimento de estoque, e cada tipo pode afetar o saldo e ser valorizado
de uma forma diferente. Os exemplos abaixo --- envio para produção,
entrada por compras, as três devoluções, entrada por bonificação --- são
ilustrativos, não uma lista fechada do sistema. O que é fixo é a
estrutura: todo tipo tem uma Direção (o efeito estrutural sobre o saldo)
e um Método de Valorização (de onde vem o valor do movimento). Nesta
revisão, o tipo de movimento também passou a valer por empresa --- a
empresa onde é criado, por padrão, podendo ser estendido a outras do
mesmo grupo societário (ver Cad_Tipo_Movimento_Estoque_Empresa, abaixo).

Cad_Tipo_Movimento_Estoque

Cadastro parametrizável --- cada empresa cria os tipos de movimento que
fizer sentido para sua operação.

*Vigência: não --- parametrização de configuração, não histórico de
valor.*

*Único: (ID_Empresa_Criadora, Nome).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tipo_Movimento** | *identificador* | --- |
| **ID_Empresa_Criadora** | *referência (Cad_Empresa, Fase 0)* | Adicionado nesta revisão: a empresa onde este tipo foi criado --- dona por padrão. Um tipo pode valer só para ela ou ser estendido a outras empresas do mesmo grupo societário, via Cad_Tipo_Movimento_Estoque_Empresa, abaixo. |
| **Nome** | *texto* | Ex.: \"Envio para Produção\", \"Entrada por Compras\", \"Devolução de Produção\", \"Devolução de Compra\", \"Devolução de Cliente\", \"Entrada por Bonificação\" --- nomes livres, definidos pela empresa. |
| **Direcao** | *enumeração {entrada, saida, transferencia, ajuste_positivo, ajuste_negativo}* | O efeito estrutural sobre o saldo --- mesmo enum que era fixo em Mov_Estoque_Movimento na Revisão 1, agora parametrizado por tipo em vez de fixo no cabeçalho do movimento: entrada soma; saída subtrai; transferência subtrai de um local/posição e soma em outro. Alterado nesta revisão: o valor único \"ajuste\" foi desmembrado em ajuste_positivo (sobra apurada em inventário, seção 10) e ajuste_negativo (falta apurada) --- cada um pode ter Método de Valorização próprio, já que a natureza econômica de um ganho e de uma perda/quebra costuma ser diferente. |
| **Operacao_Mapa_Quimico** | *enumeração {EC, ET, ED, EA, EP, EI, ER, SV, ST, SA, SI, SD, SR, SP, SO}, opcional* | Revisão 115 (documento 412): a operação deste movimento no mapa da Polícia Federal (manual técnico do Siproquim 2, versão 1.1, seção 6.1). Vazio: o movimento não vai como movimentação nacional. |
| **Consumo_Mapa_Quimico** | *enumeração {limpeza_manutencao, analise_laboratorial, outros, processo_produtivo, tratamento_efluente}, opcional* | Revisão 115 (documento 412): o código 1 a 5 do consumo no mesmo mapa (seção 6.3). |
| **Metodo_Valoracao** | *enumeração {custo_medio, valor_documento_origem, valor_movimento_origem, informado_manualmente, sem_valor}* | Define de onde vem o valor do movimento. \"custo_medio\": a saída é valorizada pelo custo médio vigente da filial (ex.: Envio para Produção). \"valor_documento_origem\": o valor vem de um documento externo, via ID_Valor_Referencia (ex.: Entrada por Compras → Mov_Nota_Fiscal_Entrada_Item.Valor_Total; Entrada por Bonificação → Mov_Nota_Fiscal_Entrada_Item.Valor_Credito_Tributario, não o Valor_Total do item). \"valor_movimento_origem\": o valor é o mesmo pelo qual o material tinha saído/entrado antes, via ID_Valor_Referencia apontando para o movimento original --- cobre as três devoluções (Produção, Compra, Cliente) com a MESMA regra, não três regras distintas: nenhuma delas recalcula, todas reusam o valor do movimento de origem. \"informado_manualmente\": o usuário digita o valor no lançamento --- cobre casos residuais de ajuste avulso. Revisão 30 (documento 168, seção 3.10, G10; Q167-3, opção a): "sem_valor": o movimento não tem valor (Valor_Total é zero) e não entra no custo médio, no saldo de valor nem na contabilidade; só para os tipos de material de terceiros. |
| **Propriedade_Movimento** | *enumeração {proprio, de_terceiros_em_poder_da_empresa}* | Revisão 30 (documento 168, seção 3.10, G10; D-N460 e D-N461): De quem é o material que o tipo movimenta. A carga dos tipos existentes é proprio. A remessa da Mlegate para terceiros continua sendo transferência para um local Tipo = terceiros (que já tem o participante do operador), e o saldo dela é derivado do local, sem tipo próprio. Tipos novos de carga (nomes livres): "Entrada de material de terceiros (remessa para industrialização)", "Consumo de material de terceiros" e "Retorno de material de terceiros". |
| **Perda_Com_Estorno_Credito** | *booleano* | Revisão 94 (documento 351): verdadeiro nos tipos de perecimento, perda, roubo ou furto. O movimento faz o ERP montar a nota de débito 07 e pôr na fila do Fiscal (regra NF2). Padrão falso. |

*Revisão 30 --- campos novos: Propriedade_Movimento; valores de enumeração novos: Metodo_Valoracao (+sem_valor).*

Cad_Tipo_Movimento_Estoque_Empresa

Adicionado nesta revisão: lista as empresas autorizadas a usar um tipo
de movimento, além da criadora --- relação N:N. Ao criar um tipo, o
sistema insere automaticamente a linha da empresa criadora
(Cad_Tipo_Movimento_Estoque.ID_Empresa_Criadora); estender a outras
empresas do mesmo grupo societário (Cad_Grupo_Societario, Fase 0) é
adicionar novas linhas aqui.

*Vigência: sim --- uma empresa pode ganhar ou perder acesso a um tipo de
movimento ao longo do tempo, sem apagar o histórico de movimentos já
lançados com ele.*

*Único: (ID_Tipo_Movimento, ID_Empresa, Vigencia_Inicio).*

  ------------------------------- ------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                 **Descrição / regra**

  **ID_Tipo_Movimento_Empresa**   *identificador*                 Adicionado na revisão 12 (chave primária
                                                                  declarada). Único por
                                                                  (ID_Tipo_Movimento, ID_Empresa,
                                                                  Vigencia_Inicio).

  **ID_Tipo_Movimento**           *referência                     ---
                                  (Cad_Tipo_Movimento_Estoque)*   

  **ID_Empresa**                  *referência (Cad_Empresa, Fase  ---
                                  0)*                             

  **Vigencia_Inicio**             *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                          Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente) --- convenção da Fase
                                                                  0, seção 2.

  **Motivo_Vigencia**             *texto, opcional*               Por que esta versão foi criada.
  ------------------------------- ------------------------------- ----------------------------------------

*Comportamento de aplicação (não é um campo novo de dados): o sistema
aprende a sugerir o ID_Tipo_Movimento a partir da chave de entrada da
nota fiscal --- mesmo mecanismo já usado para sugerir o CFOP de entrada
em Compras: critério = ID_CFOP_Entrada + ID_CST_IBS_CBS de
Mov_Nota_Fiscal_Entrada_Item (podendo considerar também
fornecedor/produto/destinação), resultado = ID_Tipo_Movimento sugerido,
via Cad_Motor_Regra (Fase 0). Como o tipo já traz consigo Direcao e
Metodo_Valoracao, essa única sugestão resolve ao mesmo tempo \"qual
movimento gerar\" e \"como valorizá-lo\". Toda confirmação ou correção
do usuário realimenta a regra, mesmo comportamento de aprendizado já
usado no CFOP.*

5\. Movimentação de Estoque

Mesma filosofia já usada na Contabilidade (Fase 0): não existe uma
tabela de saldo de estoque. O saldo de um produto, num local (e, quando
aplicável, numa posição dentro do local --- ver seção 6, e num lote ---
ver Cad_Lote_Produto, abaixo), num momento, é sempre a soma das
quantidades de Mov_Estoque_Movimento_Item até aquele momento,
considerando a Direção do Tipo de Movimento de cada um. Adicionado nesta
revisão: quando o produto tem controle por lote, esse mesmo saldo é
sempre apurável também por produto+local(+posição)+lote --- a mesma
soma, só filtrada também por ID_Lote. Uma tabela de saldo materializada,
se for necessária por performance, é decisão de implementação --- não
deste dicionário --- mas precisa carregar lote como dimensão quando
aplicável.

Mov_Estoque_Movimento

O cabeçalho de um evento de movimentação --- o que aconteceu, de que
tipo e de onde veio.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Movimento** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Data_Hora_Movimento** | *data/hora* | Passou de \"data\" para \"data/hora\" nesta revisão --- necessário para sequenciar corretamente múltiplos movimentos no mesmo dia, crítico no modo de custo médio diário (ver seção 7). |
| **ID_Tipo_Movimento** | *referência (Cad_Tipo_Movimento_Estoque)* | Substituiu o enum fixo \"Tipo_Movimento\" da Revisão 1 --- Direção e Método de Valorização agora vêm do cadastro do tipo (seção 4), não são mais definidos aqui. |
| **Origem_Tipo** | *enumeração {recebimento_fisico, requisicao_interna, transferencia, inventario, movimento_estoque, pedido_venda, venda_avulsa, ordem_producao, outro, consumo_servico, migracao, consignacao, ordem_corte, residuo}* | Referência genérica --- mesmo padrão já usado em Mov_Aprovacao_Instancia.Origem_Tipo/ID_Origem (Fase 0). \"requisicao_interna\" é só o gancho de origem --- o processo formal de requisição (quem pediu, aprovação) ainda não foi modelado (ver Notas). \"movimento_estoque\" foi adicionado na Revisão 4: usado nas devoluções (Produção, Compra, Cliente), que precisam estar amarradas na saída original sendo revertida, não só num documento externo --- o próprio Mov_Estoque_Movimento vira sua própria origem (self-reference). \"pedido_venda\" foi adicionado na revisão anterior, pedido pela especificação do módulo Fase 1 CRM & Vendas: a baixa física gerada pela nota fiscal de saída referencia o item do pedido de venda sendo atendido, não a nota em si --- a nota pode agrupar itens de mais de um pedido. \"venda_avulsa\" foi adicionado na revisão 7, pedido pela mesma especificação: cobre a venda balcão/avulsa, emitida sem pedido prévio --- não existe item de pedido para referenciar, então a baixa aponta direto para o item da nota fiscal de saída. \"ordem_producao\" foi adicionado nesta revisão (8), pedido pela especificação do módulo Fase 1 Produção: cobre tanto o ENVIO de matéria-prima/componente para uma ordem de produção (saída, Tipo_Movimento \"Envio para Produção\") quanto o RETORNO do produto acabado (entrada, Tipo_Movimento \"Entrada de Produção\") --- os dois pontos de fronteira que a seção 8 deste documento já reservava para um futuro módulo de Produção, agora especificado. Revisão 27 (documento 148, Q148-12): consumo_servico é o consumo de estoque incluso no preço de um serviço (por exemplo, a refeição incluída na diária do hotel); ID_Origem aponta o item da nota que cobra o serviço, e o consumo vira custo daquele item. A nota traz só o valor do serviço, sem rateio. **Revisão 20 (documento 298; D-N828):** migracao é o **saldo inicial** do estoque trazido do sistema anterior na data de corte (um movimento de entrada por produto, local e lote, com a quantidade, o valor e o custo médio de partida); `ID_Origem` aponta o item do lote de migração (`Mov_Migracao_Lote_Item`). Revisão 86 (documento 328; D-N897: MG1 e MG4): o movimento de origem `migracao` nasce **pelo caminho de criação do Estoque** (as mesmas validações de produto, local e lote; a recusa vira `erro` do item da migração, com a mensagem do módulo). O módulo **responde por consulta o valor em estoque por conta contábil**; a migração compara com o saldo da conta. **Sem campo novo.** Revisão 115 (documento 415): a remessa e o acerto da consignação; o tecido que sai para um corte de várias ordens; a saída de resíduo. |
| **ID_Origem** | *identificador do registro de origem, opcional* | Conforme Origem_Tipo --- ex.: o ID_Recebimento quando Origem_Tipo=recebimento_fisico, o ID_Movimento da saída original sendo devolvida quando Origem_Tipo=movimento_estoque, o ID_Item do pedido de venda (Mov_Pedido_Venda_Item, Fase 1 --- CRM & Vendas) quando Origem_Tipo=pedido_venda, o ID_Item da nota fiscal de saída (Mov_Nota_Fiscal_Saida_Item, Fase 1 --- CRM & Vendas) quando Origem_Tipo=venda_avulsa, ou o ID_Item de Mov_Ordem_Producao_Item (Fase 1 --- Produção) quando Origem_Tipo=ordem_producao. Revisão 88 (documento 332; D-N907; F3): passa a **opcional**: vazio quando a origem não é um registro do ERP (Origem_Tipo = outro). |
| **ID_Liquidacao** | *referência (Mov_Liquidacao), opcional* | Revisão 103 (documento 375): só no setor público: a liquidação que pagou a entrada no almoxarifado. |

*Revisão 27 --- valores de enumeração novos: Origem_Tipo (+consumo_servico).*

Mov_Estoque_Movimento_Item

Uma linha do movimento --- o produto, a quantidade, o valor, os locais e
as posições envolvidas.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item** | *identificador* | --- |
| **ID_Movimento** | *referência (Mov_Estoque_Movimento)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Local_Estoque_Origem** | *referência (Cad_Local_Estoque, opcional)* | Vazio para entrada pura (nada saiu de um local --- veio de fora). |
| **ID_Local_Estoque_Destino** | *referência (Cad_Local_Estoque, opcional)* | Vazio para saída pura (nada foi guardado --- saiu de vez). Numa transferência, origem e destino são preenchidos juntos (ver seção 9). |
| **ID_Posicao_Estoque_Origem** | *referência (Cad_Posicao_Estoque, opcional)* | Adicionado nesta revisão: posição física dentro do local de origem, mais granular que o local sozinho (ver seção 6). |
| **ID_Posicao_Estoque_Destino** | *referência (Cad_Posicao_Estoque, opcional)* | Idem, para o local de destino. |
| **Quantidade** | *número, opcional* | Passou a ser opcional nesta revisão: um movimento pode ser só de valor, sem quantidade --- ex.: entrada de custo de importação que chegou depois da nota fiscal de entrada já lançada. Quando preenchida, é sempre positiva --- o efeito sobre o saldo vem da Direção do Tipo de Movimento, nunca do sinal aqui, exceto o caso de bonificação abaixo, em que a quantidade é positiva mas o Valor_Total é negativo. |
| **Valor_Total** | *número* | Substituiu Custo_Unitario (Revisão 1). Campo principal, sempre presente e não recalculado a partir de Quantidade × custo unitário --- mesmo princípio de fidelidade ao valor real já usado em Compras --- EXCETO na saída valorizada por Metodo_Valoracao=custo_medio, em que não existe documento externo e o valor É genuinamente calculado: Quantidade × custo médio vigente (seção 7). Pode ser negativo mesmo numa entrada --- caso de bonificação, ver exemplo abaixo. |
| **ID_Valor_Referencia_Tipo** | *enumeração {nota_fiscal_entrada_item, movimento_estoque_item, ordem_producao_custo_apurado, nenhum}* | Adicionado nesta revisão: de onde vem o Valor_Total, quando Metodo_Valoracao=valor_documento_origem ou valor_movimento_origem --- mesmo padrão de referência genérica já usado em Mov_Aprovacao_Instancia (Fase 0). \"ordem_producao_custo_apurado\" foi adicionado na revisão 8, pedido pela especificação do módulo Fase 1 Produção: a entrada de produto acabado (Tipo_Movimento \"Entrada de Produção\", Metodo_Valoracao=valor_documento_origem) não tem nota fiscal de origem nem reusa um movimento anterior --- o valor vem do custo total apurado daquela ordem (materiais diretos/indiretos, mão de obra direta/indireta, serviços de terceiros, industrialização em terceiros), calculado pelo próprio módulo de Produção. |
| **ID_Valor_Referencia** | *identificador do registro de referência, opcional* | Ex.: o ID_Item de Mov_Nota_Fiscal_Entrada_Item (compra: Valor_Total; bonificação: Valor_Credito_Tributario --- Fase 1, Compras), o ID_Item de um Mov_Estoque_Movimento_Item anterior (as três devoluções, que reusam o valor do movimento de origem), ou o ID_Custo_Apurado de Mov_Ordem_Producao_Custo_Apurado (Fase 1 --- Produção) quando ID_Valor_Referencia_Tipo=ordem_producao_custo_apurado. |
| **ID_Lote** | *referência (Cad_Lote_Produto, opcional)* | Controle de lote --- Cad_Lote_Produto modelado nesta revisão (abaixo). Vazio para produtos sem controle de lote; preenchido quando o produto exige rastreabilidade por lote, tipicamente um Produto_Controlado (Fase 0). Participa do saldo derivado (ver acima) e do custo médio por lote (seção 7). |
| **Propriedade** | *enumeração {proprio, de_terceiros_em_poder_da_empresa}* | Revisão 30 (documento 168, seção 3.10, G10; D-N460 e D-N461): Copiado do tipo de movimento no lançamento, e guardado para que a mudança futura do tipo não reescreva o passado. |
| **ID_Participante_Proprietario** | *referência (Cad_Participante), opcional* | Revisão 30 (documento 168, seção 3.10, G10; D-N460 e D-N461): O dono do material. Obrigatório (aviso) quando Propriedade não é proprio. |

*Revisão 30 --- campos novos: Propriedade, ID_Participante_Proprietario.*

*Comportamento de aplicação --- travamento por competência fechada
(adicionado na Revisão 10): a confirmação de qualquer
Mov_Estoque_Movimento --- entrada, saída, transferência ou ajuste
(positivo ou negativo), qualquer que seja o Metodo_Valoracao do Tipo de
Movimento envolvido, e independente de Cad_Empresa.Modo_Custo_Medio ser
diário ou mensal --- é bloqueada quando a competência de
Data_Hora_Movimento, para a Filial do movimento, estiver fechada em
Cad_Periodo_Fechamento_Filial (Fase 0, seção 10), bloco=\"estoque\".
Este é o mecanismo genérico de fechamento da Fase 0 substituindo e
ampliando o antigo controle de Cad_Estoque_Periodo_Custo_Medio
(aposentado --- ver seção 7): antes, só a apuração de custo médio no
modo mensal ficava protegida por um período fechado; agora, qualquer
movimentação física de estoque, nos dois modos, é travada por
competência fechada. Diferente de Compras, este bloco não valida
pendência alguma no fechamento --- ver Notas para o registro explícito
desta extensão de escopo.*

*Exemplo --- bonificação/amostra grátis: a empresa recebe um produto sem
cobrança, mas o emitente da nota pagou imposto sobre a saída da
mercadoria; quem recebe pode se creditar (beneficiar) desse imposto.
Nesse caso, Quantidade é positiva (o produto entrou fisicamente) e
Valor_Total é negativo --- só o crédito de imposto entra em valor, não o
valor de face do produto --- com
ID_Valor_Referencia_Tipo=nota_fiscal_entrada_item e ID_Valor_Referencia
apontando para o Valor_Credito_Tributario da linha da nota (Fase 1 ---
Compras), não para o Valor_Total do item.*

Cad_Lote_Produto

Adicionado nesta revisão: um lote específico de um produto ---
necessário para rastreabilidade e, quando o produto é controlado, para
custo médio apurado por lote (seção 7), não só por produto+filial.

*Vigência: não --- assumido estável; um lote não muda de identidade ao
longo do tempo.*

*Único: (ID_Produto_Servico, Numero_Lote, ID_Participante_Origem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lote** | *identificador* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Numero_Lote** | *texto (60)* | Identificação do lote, normalmente a mesma que consta na nota fiscal/documento de origem. |
| **ID_Participante_Origem** | *referência (Cad_Participante), opcional* | Revisão 117 (documento 421): quem fez o lote. Dois fornecedores podem usar o mesmo número. Vazio: nós. |
| **ID_Origem_Mercadoria** | *referência (Cad_Classe_Sistema, domínio = origem_mercadoria), opcional* | Revisão 118 (documento 423): a origem com que o lote entrou. O mesmo produto pode ter lote nacional e importado (FI12). |
| **Numero_Fci** | *código (36), opcional* | Revisão 118 (documento 423): a ficha do fabricante, copiada da nota de compra (FI11). |
| **Data_Fabricacao** | *data, opcional* | --- |
| **Data_Validade** | *data, opcional* | --- |
| **Situacao** | *enumeração {quarentena, liberado, reprovado, bloqueado}, opcional* | Revisão 115 (documento 411): só o lote `liberado` sai do estoque. Vazio vale `liberado`, para quem não analisa lote (LQ1). |
| **Data_Hora_Liberacao** | *data/hora, opcional* | Revisão 115 (documento 411): quando foi liberado. |
| **ID_Usuario_Liberacao** | *referência (Cad_Usuario), opcional* | Revisão 115 (documento 411): quem liberou. |
| **Densidade** | *número, opcional* | Revisão 115 (documento 411): quilos por litro, medida neste lote. Converte quilo em litro sem depender de um fator fixo do produto (LQ3). |
| **Percentual_Teor** | *número, opcional* | Revisão 115 (documento 411): quanto do lote é o princípio ativo ou a substância. Corrige a quantidade da receita (LQ4). |
| **Lote_Tingimento** | *código (30), opcional* | Revisão 115 (documento 413): a tonalidade. Dois rolos da mesma cor e de tingimentos diferentes não vão na mesma peça (CF4). |
| **Largura_Util** | *número, opcional* | Revisão 115 (documento 413): em metros. Cada rolo de tecido é um lote. |

*Nem todo produto usa controle por lote --- fica a critério de cada
empresa/produto, tipicamente produtos perecíveis, farmacêuticos, ou os
Produto_Controlado do Fase 0, que costumam ter exigência regulatória de
rastreabilidade. Quando um produto usa lote, todo
Mov_Estoque_Movimento_Item que o movimenta preenche ID_Lote (acima) ---
inclusive o Mov_Estoque_Custo_Medio correspondente (seção 7).*

6\. Posição Física dentro do Local

Adicionado nesta revisão: além do local (seção 2), muitas operações
precisam saber ONDE dentro do local o item está --- útil para localizar
fisicamente o item, ex.: filial X, estante Z, prateleira W.

Cad_Posicao_Estoque

Uma posição física específica dentro de um local de estoque.

*Vigência: não --- assumido estável; ver Notas se for necessário
histórico de mudança de identificação.*

*Único: (ID_Local_Estoque, Identificacao).*

  ---------------------- ---------------------- ----------------------------------------
  **Campo**              **Tipo lógico**        **Descrição / regra**

  **ID_Posicao**         *identificador*        ---

  **ID_Local_Estoque**   *referência            ---
                         (Cad_Local_Estoque)*   

  **Identificacao**      *texto (60)*           Ex.: \"Estante Z / Prateleira W\".
  ---------------------- ---------------------- ----------------------------------------

*Livre/ocupada nunca é um campo armazenado --- é sempre derivado do
saldo (soma de Mov_Estoque_Movimento_Item apontando para aquela
posição): saldo zero é posição livre, saldo diferente de zero é posição
ocupada, mesma filosofia de saldo nunca armazenado já usada na seção 5.
Uma posição NÃO é fixa para um produto específico --- pode ser ocupada
por produtos diferentes ao longo do tempo (ex.: um produto personalizado
para um cliente ocupa uma posição enquanto durar aquele saldo; quando
esvazia, a posição fica livre para qualquer outro produto). Um mesmo
produto também pode estar em mais de uma posição simultaneamente --- um
saldo por posição, não um saldo único por local.*

*Transferência entre posições do mesmo local usa o mesmo
Mov_Estoque_Movimento (Tipo com Direcao=transferencia), com o MESMO
ID_Local_Estoque nos dois lados do item e
ID_Posicao_Estoque_Origem/Destino diferentes. Não há recálculo de custo
médio nesse caso --- nem o produto nem a quantidade total no local
mudam, só a posição física dentro dele.*

7\. Custo Médio

Assumi o método de custo médio ponderado móvel (o mais comum na prática
brasileira) --- se a Mlegate ou seus clientes usam outro método
(PEPS/FIFO, custo padrão), a estrutura muda bastante: FIFO, por exemplo,
exigiria rastrear camadas de custo por entrada, não uma média única (ver
Notas). Nesta revisão, além do método de cálculo, a CADÊNCIA da apuração
(diário ou mensal) também passou a ser parametrizável, por empresa.

Mov_Estoque_Custo_Medio

O custo médio vigente de um produto numa filial, recalculado a cada
movimento que afeta o valor do estoque.

*Vigência: sim --- histórico de custo ao longo do tempo, necessário para
apurar custo de mercadoria vendida (CMV) por período (ver Notas).*

  -------------------------- ------------------------ --------------------------------------------------
  **Campo**                  **Tipo lógico**          **Descrição / regra**

  **ID_Custo**               *identificador*          ---

  **ID_Produto_Servico**     *referência              ---
                             (Cad_Produto_Servico)*   

  **ID_Filial**              *referência              O custo médio é apurado por filial, não por local
                             (Cad_Filial)*            de estoque individual --- todos os locais de uma
                                                      mesma filial compartilham o mesmo custo médio.

  **ID_Lote**                *referência              Vazio para produtos sem controle de lote --- custo
                             (Cad_Lote_Produto,       médio único por produto+filial, como antes.
                             opcional)*               Preenchido quando o produto é controlado
                                                      (Cad_Produto_Servico.Produto_Controlado=true, Fase
                                                      0) E a empresa optou por descer a apuração até o
                                                      lote
                                                      (Cad_Empresa.Controla_Custo_Medio_Por_Lote=true,
                                                      adicionado na Fase 0 revisão 13): a apuração passa
                                                      a ser por produto+filial+lote, cada lote com seu
                                                      próprio custo médio. Quando a empresa mantém essa
                                                      flag falsa, este campo fica sempre vazio, mesmo
                                                      para produto com controle de lote --- a apuração
                                                      permanece por produto+filial.

  **Data_Hora_Referencia**   *data/hora*              Passou de \"data\" para \"data/hora\" nesta
                                                      revisão --- necessário para saber a sequência
                                                      exata de recálculo, sobretudo no modo diário.

  **Custo_Medio**            *número*                 Fórmula generalizada nesta revisão para cobrir
                                                      movimento só de valor e movimento de bonificação:
                                                      novo Custo_Medio = (saldo de quantidade anterior ×
                                                      custo médio anterior + Valor_Total do movimento) ÷
                                                      (saldo de quantidade anterior + Quantidade do
                                                      movimento, ou 0 quando Quantidade vier vazia).

  **Vigencia_Inicio**        *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**           *data*                   Último dia em que esta versão vale (inclusive).
                                                      Sempre preenchida: 31/12/9999 quando o fim é
                                                      indefinido (versão vigente) --- convenção da Fase
                                                      0, seção 2.

  **Motivo_Vigencia**        *texto, opcional*        Por que esta versão foi criada.
  -------------------------- ------------------------ --------------------------------------------------

*Modo_Custo_Medio (Cad_Empresa, Fase 0) decide a cadência, por empresa:
no modo \"diario\", cada movimento recalcula o médio no momento, na
sequência de Data_Hora_Movimento --- e isso já é imutável por
construção: um movimento passado nunca é reaberto por um movimento
futuro, porque o cálculo incremental só olha para trás, nunca para
frente. No modo \"mensal\", o custo do período fica provisório até o
fechamento (abaixo); no fechamento, o médio final do período é apurado e
os Valor_Total das saídas por custo_medio ocorridas dentro daquele mesmo
período --- inclusive envio para produção --- são ajustados
retroativamente, uma única vez. Depois de fechado, o período é imutável:
um fechamento posterior nunca reabre nem ajusta um período anterior já
fechado, e o que já foi requisitado num período fechado não muda por
causa de um fechamento de período seguinte.*

*Custo médio por lote: quando ID_Lote está preenchido (produto
controlado E Cad_Empresa.Controla_Custo_Medio_Por_Lote=true), a fórmula
de Custo_Medio é a mesma, mas aplicada dentro do lote --- o saldo de
quantidade anterior e o custo médio anterior usados na fórmula são os do
próprio lote (produto+filial+lote), não do produto como um todo. Uma
saída daquele lote específico (Mov_Estoque_Movimento_Item.ID_Lote
preenchido) busca o custo médio vigente do lote, não a média geral do
produto na filial. Para produtos sem controle de lote, ou quando a
empresa mantém a flag falsa mesmo para produto controlado, nada muda: o
cálculo continua por produto+filial, como antes.*

*Cad_Estoque_Periodo_Custo_Medio --- APOSENTADO na Revisão 10 como
mecanismo de status (substituído por
Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial, Fase 0, bloco
\"estoque\") e retirado da lista de entidades na Revisão 12, para não
aparecer no modelo entidade-relacional como entidade viva: era um
ponteiro único do período mensal aberto por filial (ID_Filial,
Periodo_Aberto), atualizado no lugar a cada fechamento. Mantido aqui só
como registro histórico.*

*Cad_Estoque_Periodo_Custo_Medio, acima, foi APOSENTADO como mecanismo
de status nesta revisão (10) --- Alberto confirmou (\"estoque,
correto\") que o bloco de fechamento genérico da Fase 0
(Cad_Bloco_Fechamento / Cad_Periodo_Fechamento /
Cad_Periodo_Fechamento_Filial, Fase 0 seção 10) se aplica também ao
Estoque, travando TUDO, não só o custeio. O status de aberto/fechado por
Filial+competência passa a viver em Cad_Periodo_Fechamento_Filial (Fase
0), bloco=\"estoque\" --- fail-closed, mesma regra da Fase 0: nenhuma
linha para uma combinação Filial+competência é tratada como aberta por
omissão. Diferente do antigo ponteiro único, que só existia (e só
protegia, na prática, a apuração de custo médio) no modo mensal, o novo
mecanismo vale nos dois modos de custo médio --- ver seção 5
(Movimentação) para o comportamento de travamento, agora aplicado a toda
movimentação de estoque, e Notas para o registro explícito desta
extensão de escopo. Mov_Estoque_Fechamento_Custo_Medio (abaixo) continua
existindo --- é só o evento/detalhe do fechamento do custo médio em si
(o cálculo do médio final, o ajuste retroativo das saídas do período),
não mais a fonte do status de aberto/fechado.*

Mov_Estoque_Fechamento_Custo_Medio

O evento de fechamento do período mensal de custo médio, numa filial ---
continua existindo sem mudança de papel nesta revisão (10): é só o
detalhe do cálculo do fechamento, nunca foi a fonte do status de
aberto/fechado.

*Vigência: não --- é um evento histórico, não um cadastro; cada
fechamento é um novo registro.*

  -------------------------- --------------------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**                   **Descrição / regra**

  **ID_Fechamento**          *identificador*                   ---

  **ID_Filial**              *referência (Cad_Filial)*         Mantido por conveniência de consulta
                                                               direta --- deve sempre coincidir com o
                                                               ID_Filial de ID_Periodo_Filial (abaixo).

  **ID_Periodo_Filial**      *referência                       Adicionado nesta revisão (10),
                             (Cad_Periodo_Fechamento_Filial,   substituindo a referência implícita ao
                             Fase 0)*                          antigo Cad_Estoque_Periodo_Custo_Medio
                                                               (aposentado --- ver acima): aponta para
                                                               a linha Filial+competência,
                                                               bloco=\"estoque\", que este evento
                                                               fechou. É isto, e não mais o ponteiro
                                                               único, que determina a que
                                                               período/filial o fechamento se refere.

  **Periodo_Fechado**        *competência*                     Ano/Mês da competência fechada. Até a
                                                               Revisão 9, era o período que estava
                                                               aberto em
                                                               Cad_Estoque_Periodo_Custo_Medio; a
                                                               partir desta revisão (10), é um espelho
                                                               de leitura direta do período genérico
                                                               (alcançável via ID_Periodo_Filial →
                                                               Cad_Periodo_Fechamento, Fase 0), mantido
                                                               aqui para evitar um JOIN a mais em telas
                                                               e relatórios. Tipo lógico competência
                                                               desde a revisão 12.

  **Data_Hora_Fechamento**   *data/hora*                       ---
  -------------------------- --------------------------------- ----------------------------------------

Saldos guardados de período fechado --- revisão 12, definição de Alberto
(Fase 0, seção 2.4): no fechamento do bloco estoque de cada filial e
competência, o saldo passa a ser gravado, porque o período fechado não
muda e, com anos de uso, recalcular a partir de todo o histórico de
movimentos pesa diretamente na performance. O saldo do período aberto
continua calculado: último saldo fechado + movimentos do período até a
data. Se o período for reaberto (em cascata para frente, Fase 0 seção
10), os saldos daquela competência e das seguintes são refeitos nos
novos fechamentos, em ordem cronológica.

Mov_Saldo_Estoque

Nova na revisão 12. A quantidade ao fim da competência, no menor nível
físico usado nas consultas --- local, posição e lote ---, gravada no
fechamento. Nunca digitada nem editada.

*Vigência: não --- retrato de um período fechado.*

*Único: (ID_Local_Estoque, ID_Posicao_Estoque, ID_Produto_Servico, ID_Lote, Competencia, Propriedade, ID_Participante_Proprietario).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Saldo_Estoque** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial, Fase 0)* | --- |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque)* | --- |
| **ID_Posicao_Estoque** | *referência (Cad_Posicao_Estoque, opcional)* | Vazio quando o local não usa posição. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico, Fase 0)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto, opcional)* | Vazio para produto sem controle de lote. |
| **Competencia** | *competência* | Único por (ID_Local_Estoque, ID_Posicao_Estoque, ID_Produto_Servico, ID_Lote, Competencia) --- índice principal. |
| **ID_Fechamento** | *referência (Mov_Estoque_Fechamento_Custo_Medio)* | O fechamento que gerou este saldo. |
| **Quantidade_Inicial** | *número* | --- |
| **Quantidade_Entradas** | *número* | --- |
| **Quantidade_Saidas** | *número* | --- |
| **Quantidade_Final** | *número* | --- |
| **Data_Hora_Geracao** | *data/hora* | Quando foi gravado, ou regravado depois de uma reabertura. |
| **Propriedade** | *enumeração {proprio, de_terceiros_em_poder_da_empresa, da_empresa_em_poder_de_terceiros}* | Novo na revisão 3 (documento 37). IND_EST do K200 e IND_PROP do H010; mesma lista de Mov_Inventario_Item.Propriedade (documento 33). O material do encomendante (de terceiros em poder) entra no saldo sem valorização. Revisão 30 (documento 168, seção 3.10, G10; Q168-2): o saldo passa a ser único por local, posição, produto, lote, competência, propriedade e participante; o K200 e o H010 saem do saldo por propriedade, e o custo médio (Mov_Estoque_Custo_Medio) ignora tudo o que não é proprio. O material do encomendante em poder da Mlegate é controlado no estoque de terceiros, sem valor, como movimento de propriedade de terceiros (corrige o documento 06, seção 8.2). |
| **ID_Participante_Proprietario** | *referência (Cad_Participante, opcional)* | Novo na revisão 3 (documento 37). COD_PART do K200: dono ou possuidor do item; obrigatório quando a propriedade não é própria em poder da empresa. Revisão 30 (documento 168, Q168-2): faz parte da unicidade do saldo, junto com Propriedade. |

*Revisão 3 --- campos novos (documento 37): Propriedade, ID_Participante_Proprietario.*

*Revisão 30 --- campos alterados: Propriedade, ID_Participante_Proprietario.*

Mov_Saldo_Estoque_Valor

Nova na revisão 12. O valor do estoque ao fim da competência, no nível
em que o custo médio é apurado --- filial, produto e lote. Separado da
quantidade por local porque o custo médio é da filial, e é este valor
que tem de bater com a conta de estoque na contabilidade. Alimenta os
Blocos H (inventário) e K do SPED.

*Vigência: não --- retrato de um período fechado.*

*Único: (ID_Filial, ID_Produto_Servico, ID_Lote, Competencia).*

  ---------------------------- --------------------------------------- --------------------------------------------
  **Campo**                    **Tipo lógico**                         **Descrição / regra**

  **ID_Saldo_Estoque_Valor**   *identificador*                         ---

  **ID_Filial**                *referência (Cad_Filial, Fase 0)*       ---

  **ID_Produto_Servico**       *referência (Cad_Produto_Servico, Fase  ---
                               0)*                                     

  **ID_Lote**                  *referência (Cad_Lote_Produto,          Preenchido só quando
                               opcional)*                              Cad_Empresa.Controla_Custo_Medio_Por_Lote.

  **Competencia**              *competência*                           Único por (ID_Filial, ID_Produto_Servico,
                                                                       ID_Lote, Competencia).

  **ID_Fechamento**            *referência                             ---
                               (Mov_Estoque_Fechamento_Custo_Medio)*   

  **Quantidade_Final**         *número*                                Soma das quantidades finais dos locais da
                                                                       filial.

  **Valor_Inicial**            *número*                                ---

  **Valor_Entradas**           *número*                                ---

  **Valor_Saidas**             *número*                                ---

  **Valor_Final**              *número*                                Guardado como está no fechamento, sem
                                                                       recalcular Quantidade × Custo.

  **Custo_Medio_Final**        *número*                                O custo médio vigente no fechamento
                                                                       (Mov_Estoque_Custo_Medio).

  **Data_Hora_Geracao**        *data/hora*                             ---
  ---------------------------- --------------------------------------- --------------------------------------------

*Comportamento de aplicação (não são campos novos, exceto onde
indicado): ao fechar, o sistema (a) apura o médio final do período
recém-fechado; (b) ajusta o Valor_Total das saídas por custo_medio
ocorridas dentro daquele período (ver seção 8, com a exceção da revisão
11 abaixo); (c) marca Cad_Periodo_Fechamento_Filial.Status=fechado (Fase
0) para a Filial+competência, bloco=\"estoque\" --- substituindo, nesta
revisão (10), o antigo avanço de
Cad_Estoque_Periodo_Custo_Medio.Periodo_Aberto; e (d) gera um
Mov_Lote_Lancamento (Fase 0, Origem_Tipo=fechamento_estoque,
ID_Origem=ID_Fechamento) com os lançamentos contábeis decorrentes --- é
assim, e só assim, que o fechamento do estoque alimenta a Contabilidade.
Este período de custo médio é um controle próprio do Estoque
(bloco=\"estoque\"), independente do período contábil
(bloco=\"contabilidade\" --- ambos hoje instâncias do mesmo mecanismo
genérico, Cad_Periodo_Fechamento, Fase 0) --- os dois nunca se misturam,
mesmo quando ambos forem mensais na prática.*

*Revisão 11 --- fechamento por categoria, decorrente da revisão geral de
módulos pedida por Alberto (\"o fechamento_estoque de estoque tem que
fazer os lançamentos por categoria, não da para ser um pacotão so\"): o
item (d) acima deixa de gerar um único Mov_Lancamento pelo valor total
da filial --- passa a gerar um Mov_Lancamento por Classe/Família de
produto (Cad_Produto_Servico_Dimensao_Valor, Fase 0, nível de
classificação já usado para tabela de preço/comissão), cada um na sua
própria conta contábil, resolvida pelo mesmo Motor de Regras (Fase 0) já
usado no resto do dicionário --- matéria-prima numa conta, produto
acabado noutra, mercadoria para revenda noutra, e assim por diante,
nunca somadas num lançamento único. Quando um produto não tem nenhum
valor classificado no nível de Classe/Família configurado pela empresa,
cai numa categoria \"outro\", resolvida pela mesma regra, para nenhum
saldo ficar sem conta. Revisão 11, segundo tema: a categoria de produção
(Origem_Tipo=ordem_producao, movimentos \"Envio para Produção\" e
\"Entrada de Produção\", seção 8) é EXCLUÍDA deste agregado mensal ---
desde a revisão correspondente do módulo de Produção (Fase 1, seção 7),
esses dois movimentos passaram a gerar seu próprio lançamento em tempo
real, evento a evento (Origem_Tipo=producao_consumo_material e
producao_entrada_produto_acabado, Fase 0); mantê-los também no
fechamento agregado duplicaria o lançamento. Todas as demais categorias
(matéria-prima ainda não requisitada, produto acabado, mercadoria de
revenda, entre outras) continuam pelo fechamento mensal, só que agora
quebradas por Classe/Família em vez de um valor único.*

8\. Escopo: Produção e Produto em Elaboração

O envio de matéria-prima para uma ordem de produção é, do ponto de vista
deste módulo, uma saída normal (ex.: Tipo_Movimento \"Envio para
Produção\", Metodo_Valoracao=custo_medio, Origem_Tipo=ordem_producao ---
seção 5) --- a partir do momento em que sai, o material deixa de ser
saldo disponível no Estoque. O que acontece com ele dentro da ordem de
produção (estágios de elaboração, consumo, sobra, rateio de custo
indireto) fica INTEIRAMENTE fora do escopo deste módulo --- é assunto do
módulo de Produção, especificado nesta revisão (8) como Fase 1, Módulo
8. O Estoque não tenta modelar um saldo de \"produto em elaboração\"
como se fosse mais uma posição ou local: seria um saldo que este módulo
não tem como enxergar nem controlar corretamente.

Quando o produto acabado sai da produção, ele volta ao Estoque por uma
entrada normal (ex.: Tipo_Movimento \"Entrada de Produção\",
Metodo_Valoracao=valor_documento_origem,
ID_Valor_Referencia_Tipo=ordem_producao_custo_apurado --- seção 5) e
passa a ser saldo disponível como qualquer outro Cad_Produto_Servico ---
podendo, inclusive, ser consumido de novo como matéria-prima de um
terceiro produto, sem nenhuma distinção estrutural entre
\"matéria-prima\" e \"produto acabado\" no cadastro. Isso reforça, não
muda, o desenho unificado de Cad_Produto_Servico já usado desde o Fase
0.

*Confirmado nesta revisão (8): o valor que entra no Estoque por este
caminho é o custo TOTAL apurado da ordem (soma de todos os componentes
--- materiais, mão de obra, serviços de terceiros, industrialização em
terceiros), calculado pelo módulo de Produção. A quebra desse valor POR
TIPO fica preservada na origem, em Mov_Ordem_Producao_Custo_Apurado
(Fase 1 --- Produção, por ordem/lote) --- este módulo, por construção
(custo médio ponderado móvel, seção 7), não preserva prospectivamente
uma quebra por tipo dentro do próprio saldo médio: a partir do momento
em que o valor entra aqui, ele se mistura ao custo médio do
produto+filial(+lote) como um número único, junto com entradas de outras
origens. Fica como ponto de atenção explícito (ver Notas) se a Mlegate
precisar consultar a quebra por tipo de um saldo em estoque já
misturado, e não só da produção de origem.*

Cad_Local_Estoque.Tipo=producao (seção 2) é mantido como redundância
útil para consulta --- um local físico dentro da área fabril que ainda
guarda material disponível, não o material já consumido dentro de uma
ordem de produção.

*Revisão 11 --- os dois movimentos deste fluxo (\"Envio para Produção\"
e \"Entrada de Produção\") passaram a gerar lançamento contábil em TEMPO
REAL, evento a evento, por decisão de Alberto (\"sim dispara lançamentos
contábeis\"): a saída, no momento em que acontece; a entrada, no momento
da conclusão da ordem, já pela quebra por tipo de
Mov_Ordem_Producao_Custo_Apurado, não mais só pelo valor total
misturado. O desenho completo (contas de Estoque em Elaboração por
categoria,
Origem_Tipo=producao_consumo_material/producao_entrada_produto_acabado)
vive no módulo de Produção (Fase 1, seção 7); a única mudança PARA ESTE
módulo é que os dois movimentos passam a ficar de fora do fechamento
mensal agregado (seção 7) --- já contabilizados sozinhos, não precisam
(e não podem, sob risco de duplicar) entrar de novo no agregado por
Classe/Família.*

*Estabilidade de custo do que já saiu para produção: a regra de
fechamento de período (seção 7) garante que, no modo diário, o valor de
saída já registrado nunca é tocado por movimentos futuros; no modo
mensal, o valor só pode ser ajustado uma vez, no fechamento do próprio
período em que a saída ocorreu --- nunca depois de fechado, nem por um
fechamento de um período posterior.*

9\. Transferência entre Locais e Filiais

Transferência entre POSIÇÕES do mesmo local está na seção 6. Esta seção
trata de transferência entre LOCAIS (mesma filial) e entre FILIAIS
diferentes.

Transferência entre locais da MESMA filial usa só Mov_Estoque_Movimento
(Tipo com Direcao=transferencia, com ID_Local_Estoque_Origem e
ID_Local_Estoque_Destino preenchidos na mesma linha) --- sem nenhuma
estrutura adicional.

*Transferência entre FILIAIS diferentes provavelmente exige nota fiscal
de transferência --- uma operação fiscal própria, sem venda envolvida
--- fora do escopo desta revisão, mesma decisão já tomada para a nota
fiscal de saída (módulo de CRM & Vendas, ainda não especificado). Fica
como ponto de atenção para quando esse módulo for tratado; a estrutura
de Mov_Estoque_Movimento já comporta ID_Filial no cabeçalho e locais de
filiais diferentes nos dois lados do item, então a extensão futura deve
ser pequena.*

10\. Inventário e Ajuste

A contagem física periódica (inventário) compara o saldo apurado pelos
movimentos com a contagem real, e qualquer diferença vira um ajuste ---
que, por sua vez, tem implicação fiscal e precisa de nota fiscal
própria.

Mov_Inventario

O cabeçalho de um processo de contagem física.

*Vigência: não.*

*Único: (ID_Filial, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inventario** | *identificador* | --- |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque)* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Revisão 117 (documento 421): a filial do local. Dá o número e o acesso. |
| **Numero** | *código (20)* | Revisão 117 (documento 421): o número que a pessoa vê, sem buraco e por filial. Sai de `Cad_Numerador`. O identificador do banco é um só para todas as empresas e não serve para isso (NR1). |
| **Data_Hora_Inventario** | *data/hora* | Passou de \"data\" para \"data/hora\" na Revisão 4, mesmo motivo das demais datas do módulo. |
| **Status** | *enumeração {aberto, encerrado}* | \"encerrado\" dispara os ajustes (ver abaixo). Enquanto Status=aberto, um Mov_Estoque_Bloqueio (seção 12) normalmente cobre o local, impedindo movimentação concorrente durante a contagem. |
| **Numero_Contagens_Planejadas** | *número* | Quantas contagens o gestor do inventário decidiu fazer (ex.: até 3, sendo a 3ª um desempate). |
| **Numero_Contagens_Necessarias_Bater** | *número* | Quantas contagens, entre as feitas, precisam coincidir entre si para o resultado ser aceito (ex.: 2 contagens que precisam bater) --- pode ser igual ou menor que Numero_Contagens_Planejadas. |
| **ID_Motivo_Inventario** | *referência (Cad_Classe_Sistema, domínio = motivo_inventario)* | Novo na revisão 3 (documento 33). Motivo do inventário (MOT_INV do registro H005 da EFD ICMS/IPI): final do período, mudança de tributação, baixa cadastral, mudança de regime de pagamento, determinação do fisco ou controle de mercadoria sujeita à ST. |
| **ID_Inventario_Obrigacao** | *referência (Cad_Inventario_Obrigacao), opcional* | Revisão 103 (documento 375): a norma que pede este inventário. |
| **Data_Base** | *data, opcional* | Revisão 103 (documento 375): a data do saldo que vai ao livro. Vazia é o dia da contagem. Diferente dele, o ERP soma e tira os movimentos do intervalo. |
| **ID_Documento_Relatorio** | *referência (Cad_Documento), opcional* | Revisão 103 (documento 375): folhas de contagem e relatório assinados. |

*Revisão 3 --- campos novos (documento 33): ID_Motivo_Inventario.*

Mov_Inventario_Nota_Fiscal_Ajuste

O(s) documento(s) fiscal(is) que sustentam o ajuste de estoque apurado
neste inventário --- passou a ser entidade própria na Revisão 4: um
mesmo inventário pode ter sobra (entrada) e falta (saída) ao mesmo
tempo, e cada uma costuma exigir documento fiscal separado na prática
brasileira.

*Vigência: não.*

  ------------------------ ------------------- ----------------------------------------
  **Campo**                **Tipo lógico**     **Descrição / regra**

  **ID_Nota_Ajuste**       *identificador*     ---

  **ID_Inventario**        *referência         ---
                           (Mov_Inventario)*   

  **Numero_Nota_Fiscal**   *código (até 15)*   Desmembrado na revisão 12.

  **Serie_Nota_Fiscal**    *código (até 3)*    ---

  **Data_Nota_Fiscal**     *data*              ---

  **Chave_Acesso**         *código (44),       Adicionado nesta revisão (7), princípio
                           opcional*           geral pedido por Alberto: toda
                                               referência a nota fiscal no dicionário
                                               precisa carregar a chave de acesso da
                                               NFe.

  **Tipo**                 *enumeração         Sobra apurada vira entrada; falta
                           {entrada, saida}*   apurada vira saída. Não modelei uma
                                               entidade cheia de nota fiscal de
                                               ajuste/saída aqui --- o módulo Fase 1
                                               CRM & Vendas já modelou
                                               Mov_Nota_Fiscal_Saida separadamente;
                                               fica só o dado básico do documento por
                                               ora (ver Notas).
  ------------------------ ------------------- ----------------------------------------

Mov_Inventario_Item

Uma linha contada --- o produto e a quantidade que os movimentos
indicavam no momento da contagem.

*Vigência: não.*

*Único: (ID_Inventario, ID_Produto_Servico, ID_Lote, ID_Posicao_Estoque, Propriedade, ID_Participante_Proprietario).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item** | *identificador* | --- |
| **ID_Inventario** | *referência (Mov_Inventario)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | Revisão 117 (documento 421): a contagem era só por produto. Quem controla lote não sabia qual lote faltou. |
| **ID_Posicao_Estoque** | *referência (Cad_Posicao_Estoque), opcional* | Revisão 117 (documento 421): quando a contagem é por posição. |
| **Quantidade_Sistema** | *número* | O saldo derivado dos movimentos (seção 5) no momento da contagem --- guardado aqui como registro histórico da divergência, já que o saldo em si nunca é armazenado. |
| **Propriedade** | *enumeração {proprio, de_terceiros_em_poder_da_empresa, da_empresa_em_poder_de_terceiros}* | Novo na revisão 3 (documento 33). Indicador de propriedade e de posse do item (IND_PROP do H010). |
| **ID_Participante_Proprietario** | *referência (Cad_Participante, opcional)* | Novo na revisão 3 (documento 33). O proprietário ou possuidor do item quando não é próprio em poder da empresa (COD_PART). |
| **Valor_Unitario** | *número (21,10)* | Novo na revisão 3 (documento 33). Valor unitário do item no inventário (VL_UNIT). Revisão 88 (F10): 10 decimais, como na NF-e. |
| **Valor_Item** | *número* | Novo na revisão 3 (documento 33). Valor do item (VL_ITEM = quantidade x valor unitário). |
| **Valor_Item_Ir** | *número, opcional* | Novo na revisão 3 (documento 33). Valor do item para efeito do Imposto de Renda (VL_ITEM_IR). |
| **Texto_Complementar** | *texto, opcional* | Revisão 32 (documento 175, seção 8.2; D-N480; Q175-1 a Q175-9 pela recomendação): TXT_COMPL do H010. |
| **ID_Conta_Contabil** | *referência (Cad_Conta_Contabil), opcional* | Revisão 32 (documento 175, seção 8.2; D-N480; Q175-1 a Q175-9 pela recomendação): COD_CTA do H010: a conta contábil do item. Sem o campo o dado só se deduzia do lançamento do fechamento de estoque. |

*Revisão 3 --- campos novos (documento 33): Propriedade, ID_Participante_Proprietario, Valor_Unitario, Valor_Item, Valor_Item_Ir.*

*Revisão 32 --- campos novos: Texto_Complementar, ID_Conta_Contabil.*

Mov_Inventario_Contagem

Uma contagem física individual de um item --- substituiu
Quantidade_Contada (Revisão 2, um valor único por item) para suportar
múltiplas contagens.

*Vigência: não.*

*Único: (ID_Item, Numero_Contagem).*

  ------------------------------ ------------------------ ---------------------------------------------
  **Campo**                      **Tipo lógico**          **Descrição / regra**

  **ID_Contagem**                *identificador*          ---

  **ID_Item**                    *referência              ---
                                 (Mov_Inventario_Item)*   

  **Numero_Contagem**            *número*                 1ª, 2ª, 3ª contagem, etc. --- até o limite de
                                                          Mov_Inventario.Numero_Contagens_Planejadas.

  **Quantidade_Contada**         *número*                 A contagem física real, nesta rodada
                                                          específica.

  **ID_Participante_Contador**   *referência              Quem contou nesta rodada --- mesmo cadastro
                                 (Cad_Participante)*      único do Fase 0.

  **Data_Hora_Contagem**         *data/hora*              Passou de \"data\" para \"data/hora\" na
                                                          Revisão 4, mesmo motivo das demais datas do
                                                          módulo.
  ------------------------------ ------------------------ ---------------------------------------------

*Comportamento de aplicação (não são campos novos): a quantidade final
de um item só é aceita para o ajuste quando o número de contagens
exigido em Mov_Inventario.Numero_Contagens_Necessarias_Bater coincidir
entre si (ex.: 1ª e 2ª contagem batem); se divergirem, uma nova contagem
é necessária, até o limite de Numero_Contagens_Planejadas. Ao encerrar o
inventário (Status=encerrado), cada item cuja quantidade aceita for
diferente de Quantidade_Sistema gera um Mov_Estoque_Movimento ---
Direcao=ajuste_positivo quando a contagem for maior que o sistema
(sobra), ajuste_negativo quando for menor (falta),
Origem_Tipo=inventario --- que reconcilia o saldo derivado dos
movimentos com a contagem física real, respaldado pela nota fiscal de
ajuste correspondente em Mov_Inventario_Nota_Fiscal_Ajuste (Tipo=entrada
para sobra, Tipo=saida para falta). O encerramento também encerra o
Mov_Estoque_Bloqueio associado (seção 12), liberando o local para
movimentação normal.*

11\. Condição do Estoque e Resolução de Rejeição

Novo nesta revisão (9), pedido por Alberto a partir de um comentário
sobre a inspeção de saída da Expedição: quando um produto é rejeitado
numa inspeção de qualidade, ele precisa de uma CLASSIFICAÇÃO formal ---
condição --- e de um caminho de resolução: reparar (volta a disponível)
ou descartar (fica num saldo separado, para destruição ou venda como
defeituoso). Alberto confirmou que isso não é específico da Expedição
--- um item PRODUZIDO também pode ser avaliado pela própria Produção ---
por isso este motor mora aqui, no Estoque, transversal a qualquer módulo
que precise classificar uma quantidade de saldo, no mesmo espírito dos
demais motores transversais deste dicionário.

Mov_Estoque_Condicao

A classificação de condição de uma quantidade de saldo de um produto ---
disponível, rejeitada, em reparo, ou descartada.

*Vigência: não --- evento; a condição vigente de um
produto+lote(+posição) é sempre a Condicao do registro mais recente para
aquela combinação, nunca reescrita.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Condicao** | *identificador* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto, opcional)* | Preenchido quando o produto usa controle de lote (seção 5); quando não usa, a classificação vale por produto+posição (abaixo), sem nível de lote. |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque), opcional* | Revisão 115 (documento 415): o local da quantidade classificada, quando não há posição. Sem ele não se sabia de que filial descontar. |
| **ID_Posicao_Estoque** | *referência (Cad_Posicao_Estoque, opcional)* | Refinamento físico --- em qual posição a quantidade classificada está (ou para onde vai, no caso de descarte; ver comportamento de aplicação, abaixo). |
| **Quantidade** | *número* | A fração do saldo sendo classificada --- pode ser menor que o saldo total do lote/posição (ex.: só 2 das 10 unidades recebidas foram reprovadas na inspeção). |
| **Condicao** | *enumeração {rejeitado, em_reparo, disponivel, descarte}* | O novo estado. Um produto sem nenhum registro aqui é, por definição, disponível --- mesmo princípio de nunca guardar o padrão já usado em todo o dicionário. |
| **Origem_Tipo** | *enumeração {mov_expedicao_item_inspecao, mov_pedido_item_inspecao, outro, devolucao_venda, analise_lote, nao_conformidade}* | Referência genérica de quem disparou esta classificação --- mesmo padrão já usado em Mov_Estoque_Bloqueio.Origem_Tipo (seção 12) e Mov_Aprovacao_Instancia (Fase 0). \"outro\" cobre qualquer avaliação manual, inclusive a Produção reavaliando um item fabricado (Alberto: \"se for um produto produzido a produção pode avaliar\") --- sem inspeção dedicada modelada ainda naquele módulo (Fase 1 --- Produção). Revisão 115 (documento 415): a devolução que chegou com defeito e o lote reprovado no laboratório. |
| **ID_Nao_Conformidade** | *referência (Mov_Nao_Conformidade), opcional* | Revisão 119 (documento 425): cada não conformidade conta à parte. Antes, a segunda rejeição do mesmo produto no mesmo local apagava a primeira (QL5). |
| **ID_Origem** | *identificador do registro de origem, opcional* | O ID_Inspecao de Mov_Expedicao_Item_Inspecao (Fase 1 --- Expedição) ou de Mov_Pedido_Item_Inspecao (Fase 1 --- Compras), conforme Origem_Tipo; vazio quando Origem_Tipo=outro e não há registro estruturado de origem. |
| **Data_Hora** | *data/hora* | --- |
| **ID_Participante_Avaliador** | *referência (Cad_Participante)* | Quem avaliou/decidiu --- mesmo cadastro único do Fase 0. |
| **Observacao** | *texto, opcional* | --- |

*Comportamento de aplicação --- classificação: uma reprovação em
Mov_Expedicao_Item_Inspecao (Resultado=reprovado, Fase 1 --- Expedição,
seção 3) ou em Mov_Pedido_Item_Inspecao (Resultado=reprovado, Fase 1 ---
Compras, seção 7) dispara automaticamente um Mov_Estoque_Condicao com
Condicao=rejeitado, Origem_Tipo apontando para a inspeção de origem.*

*Comportamento de aplicação --- resolução: a partir de
Condicao=rejeitado, um novo Mov_Estoque_Condicao decide o caminho.
Reparar: Condicao=em_reparo (o item some do saldo disponível enquanto
aguarda) e, concluído o reparo, mais um novo registro com
Condicao=disponivel devolve o item ao saldo normal --- sem exigir
necessariamente um Mov_Estoque_Movimento físico, já que o reparo pode
acontecer na própria posição. Descartar: Condicao=descarte, sempre
acompanhado de um Mov_Estoque_Movimento (Direcao=transferencia, seção 5)
para uma Cad_Posicao_Estoque/Cad_Local_Estoque dedicado a descarte,
segregando fisicamente o saldo descartado do saldo disponível normal ---
mesmo padrão já usado para a posição de separação da Expedição: nenhum
tipo estrutural novo em Cad_Posicao_Estoque, só uma posição como outra
qualquer, dedicada por convenção de uso.*

*Comportamento de aplicação --- saldo disponível e venda de descarte: o
saldo \"disponível\" de um produto (usado, por exemplo, pela tela de
disponibilidade da Expedição, Fase 1 --- Expedição seção 2) passa a
excluir a quantidade cuja Condicao vigente não seja disponivel. Alberto
confirmou que um item em Condicao=descarte ainda pode ser vendido --- é
uma venda normal, sem tratamento fiscal específico --- mas, como a
quantidade não está classificada como disponível, a tela de separação da
Expedição precisa CONSULTAR explicitamente a Condicao vigente do
lote/posição ao processar essa saída, para o operador saber que está
lidando com um item fora da condição normal, em vez de uma venda cega.
Quando o item vendido é uma máquina produzida (Cad_Equipamento, Fase 1
--- Produção, seção 9) originada de uma venda a partir de
Condicao=descarte, a máquina nasce sem garantia --- ver aquele
documento.*

12\. Bloqueio de Estoque

Adicionado nesta revisão: durante um inventário, uma inspeção, ou outra
obrigação que exija que o saldo fique estável por um período, o local
(ou um produto específico dentro dele) pode ser bloqueado para outras
movimentações --- evitando que um movimento concorrente desalinhe a
contagem ou verificação em andamento.

Mov_Estoque_Bloqueio

Um período em que um local (ou um produto específico dentro de um local)
fica impedido de receber novas movimentações.

*Vigência: não --- é um evento de bloqueio, não um cadastro; cada
bloqueio é um novo registro.*

  ------------------------ ----------------------- --------------------------------------------------
  **Campo**                **Tipo lógico**         **Descrição / regra**

  **ID_Bloqueio**          *identificador*         ---

  **ID_Filial**            *referência             Revisão 117 (documento 421): bloqueio só por
                           (Cad_Filial)*           produto, sem local, valia para todas as empresas.

  **ID_Local_Estoque**     *referência             Preenchido para bloquear o local inteiro.
                           (Cad_Local_Estoque,     
                           opcional)*              

  **ID_Produto_Servico**   *referência             Preenchido para bloquear só este produto dentro do
                           (Cad_Produto_Servico,   local --- os dois campos podem ser combinados
                           opcional)*              (local + produto) ou usados isoladamente.

  **Origem_Tipo**          *enumeração             O motivo do bloqueio --- referência genérica,
                           {inventario, inspecao,  mesmo padrão já usado neste módulo (seção 5) e no
                           outro}*                 Fase 0
                                                   (Mov_Aprovacao_Instancia.Origem_Tipo/ID_Origem).

  **ID_Origem**            *identificador do       Ex.: o ID_Inventario, quando
                           registro de origem*     Origem_Tipo=inventario.

  **Data_Hora_Inicio**     *data/hora*             ---

  **Data_Hora_Fim**        *data/hora, opcional*   Vazio enquanto o bloqueio está ativo; preenchido
                                                   ao encerrar.

  **Status**               *enumeração {ativo,     ---
                           encerrado}*             
  ------------------------ ----------------------- --------------------------------------------------

*Comportamento de aplicação: enquanto existir um Mov_Estoque_Bloqueio
com Status=ativo cobrindo um local (ou um produto dentro dele), o
sistema impede a confirmação de novos Mov_Estoque_Movimento que afetem
aquele saldo. O encerramento do inventário (seção 10) ou da inspeção
correspondente encerra automaticamente o bloqueio associado --- a
estrutura não impede, por si só, dois bloqueios simultâneos sobre o
mesmo local/produto por motivos diferentes (ver Notas).*

13\. Acesso e Restrição por Usuário

Adicionado nesta revisão: usuários do Estoque precisam de acesso
limitado ao(s) local(is) sob sua responsabilidade, e por vezes também
por tipo/classificação de produto --- ex.: um usuário do estoque geral
não deveria enxergar o estoque de produtos químicos; um produto de uso
restrito (ex.: nitrocelulose) só deveria ser acessível a quem tem
permissão explícita. Este controle é um filtro ADICIONAL sobre
Cad_Permissao (Fase 0), que já cobre módulo + ação --- aqui é o RECORTE
de dado dentro do módulo Estoque que aquele usuário pode ver/operar.

*Cad_Estoque_Escopo_Usuario --- APOSENTADA na revisão 14 (Bloco 3).
Restringia o recorte de dado do Estoque por local, produto ou
classificação de produto. Foi substituída por Cad_Usuario_Escopo (Fase
0, seção 13), com Modulo = estoque: Tipo_Escopo vira ID_Tipo_Restricao
(local_estoque, produto, classificacao_produto) e ID_Escopo vira
ID_Valor_Restricao. A regra de combinação é a mesma que este módulo já
aplicava, agora generalizada: a AUSÊNCIA de linha de um tipo significa
acesso pleno naquele tipo, e a PRESENÇA restringe aos valores listados.*

*Comportamento de aplicação: a AUSÊNCIA de qualquer registro para um
usuário, num Tipo_Escopo, significa acesso pleno (sem restrição) naquele
tipo --- ex.: um usuário sem nenhuma linha Tipo_Escopo=local_estoque
enxerga todos os locais. A PRESENÇA de ao menos um registro restringe o
usuário aos valores explicitamente listados naquele tipo.
Cad_Produto_Servico.Produto_Controlado (Fase 0, ver Notas) inverte esse
padrão para um produto específico: fechado por padrão --- só quem tem
uma linha explícita cobrindo aquele produto (Tipo_Escopo=produto ou
classificacao_produto) o enxerga, mesmo que o usuário não tenha nenhuma
outra restrição de produto.*

14\. Como este módulo se conecta com a Fase 0, Compras, Expedição e
Produção

Referência rápida do que este módulo consome --- nunca redescrito aqui,
só referenciado por chave estrangeira.

  ---------------------------------------- --------------------------------------------------------- ------------------------------------------------------------------------
  **Entidade referenciada**                **Como este módulo usa**                                  **Observação**

  **Cad_Produto_Servico**                  O item movimentado, recebido, custeado, inventariado e    *Mesmo cadastro único do Fase 0*
                                           (adicionado nesta revisão) eventualmente marcado como     
                                           Produto_Controlado para restrição de acesso.              

  **Cad_Filial**                           Cada Local de Estoque pertence a uma filial; o custo      *---*
                                           médio e o fechamento de período são apurados por filial.  

  **Cad_Empresa**                          Modo_Custo_Medio decide a cadência (diário/mensal) da     *---*
                                           apuração do custo médio; e, adicionado nesta revisão,     
                                           Cad_Tipo_Movimento_Estoque.ID_Empresa_Criadora e          
                                           Cad_Tipo_Movimento_Estoque_Empresa referenciam quais      
                                           empresas do grupo societário podem usar cada tipo de      
                                           movimento.                                                

  **Cad_Participante**                     Quem recebe/conta fisicamente a mercadoria, e quem é o    *Mesmo cadastro único do Fase 0*
                                           terceiro depositário em                                   
                                           Cad_Local_Estoque.ID_Participante_Terceiro.               

  **Cad_Usuario**                          Adicionado nesta revisão: Cad_Usuario_Escopo referencia o *Fase 0*
                                           usuário cujo acesso está sendo restrito por               
                                           local/produto/classificação.                              

  **Cad_Produto_Servico_Dimensao_Valor**   Adicionado nesta revisão: alvo de                         *Fase 0*
                                           Cad_Usuario_Escopo.ID_Valor_Restricao quando              
                                           ID_Tipo_Restricao=classificacao_produto.                  

  **Cad_Motor_Regra**                      Sugere o Tipo de Movimento a partir do CFOP/CST da nota,  *Mesmo mecanismo já usado para o CFOP de entrada em Compras*
                                           aprendendo com a confirmação do usuário.                  

  **Cad_Bloco_Fechamento /                 Adicionado nesta revisão (10): trava a confirmação de     *Fase 0, seção 10, mecanismo transversal (revisão 37)*
  Cad_Periodo_Fechamento /                 qualquer Mov_Estoque_Movimento datado numa competência    
  Cad_Periodo_Fechamento_Filial**          fechada da Filial, bloco=\"estoque\" --- substitui        
                                           Cad_Estoque_Periodo_Custo_Medio (aposentado) como fonte   
                                           do status de aberto/fechado.                              

  **Mov_Lote_Lancamento / Mov_Lancamento** O fechamento do período de custo médio mensal gera        *Origem_Tipo=fechamento_estoque, ID_Origem=ID_Fechamento; produção ---
                                           lançamento contábil --- revisão 11: um Mov_Lancamento por Origem_Tipo=producao_consumo_material/producao_entrada_produto_acabado
                                           Classe/Família (Cad_Produto_Servico_Dimensao_Valor, Fase  (Fase 1 --- Produção)*
                                           0), não mais um valor único; a categoria de produção sai  
                                           deste agregado, contabilizada à parte em tempo real pelo  
                                           módulo de Produção.                                       

  **Mov_Pedido_Item (Compras)**            A linha do pedido sendo recebida fisicamente, quando      *Opcional*
                                           existir.                                                  

  **Mov_Nota_Fiscal_Entrada_Item           Fonte do Valor_Total (entrada por compra) ou do           *Fidelidade ao valor real --- mesmo princípio de Compras*
  (Compras)**                              Valor_Credito_Tributario (entrada por bonificação), via   
                                           ID_Valor_Referencia; e referenciada diretamente por       
                                           Mov_Recebimento_Fisico.ID_Nota_Item quando não há pedido. 

  **Mov_Pedido_Item_Inspecao (Compras)**   Combinado com Mov_Recebimento_Fisico, fecha o             *Nenhuma estrutura nova --- só a combinação das duas condições*
                                           encerramento da linha do pedido --- só se aplica quando   
                                           há pedido. Adicionado nesta revisão (9):                  
                                           Resultado=reprovado dispara Mov_Estoque_Condicao (seção   
                                           11), Origem_Tipo=mov_pedido_item_inspecao.                

  **Mov_Expedicao_Item_Inspecao            Adicionado nesta revisão (9): Resultado=reprovado dispara *Fase 1 --- Expedição, revisão 4, novo*
  (Expedição)**                            Mov_Estoque_Condicao (seção 11),                          
                                           Origem_Tipo=mov_expedicao_item_inspecao.                  

  **Mov_Pedido_Venda_Item (CRM & Vendas)** A linha do pedido de venda sendo baixada fisicamente pela *Origem_Tipo=pedido_venda, ID_Origem=ID_Item*
                                           nota fiscal de saída.                                     

  **Mov_Nota_Fiscal_Saida_Item (CRM &      Adicionado nesta revisão (7): a baixa física de uma venda *Origem_Tipo=venda_avulsa, ID_Origem=ID_Item*
  Vendas)**                                avulsa/balcão, sem pedido --- aponta direto para o item   
                                           da nota.                                                  

  **Cad_Empresa                            Adicionado na Fase 0 revisão 13: decide se o custo médio  *Fase 0*
  (Controla_Custo_Medio_Por_Lote)**        por lote (seção 7) desce até o lote ou fica só por        
                                           produto+filial.                                           

  **Mov_Ordem_Producao_Item /              Adicionado nesta revisão (8): origem do envio de material *Fase 1, construído em revisão anterior*
  Mov_Ordem_Producao_Custo_Apurado         para produção (Origem_Tipo=ordem_producao, saída) e da    
  (Produção)**                             entrada de produto acabado, valorizada pelo custo apurado 
                                           da ordem                                                  
                                           (ID_Valor_Referencia_Tipo=ordem_producao_custo_apurado,   
                                           entrada) --- seções 5 e 8. Uma avaliação de condição      
                                           feita pela própria Produção sobre um item fabricado       
                                           (seção 11) usa Mov_Estoque_Condicao.Origem_Tipo=outro,    
                                           apontando ID_Origem para o item da ordem --- sem inspeção 
                                           dedicada modelada ainda naquele módulo.                   
  ---------------------------------------- --------------------------------------------------------- ------------------------------------------------------------------------

15\. Notas para a sua revisão

Mesma lógica dos documentos anteriores: estas são decisões técnicas que
assumi por conta própria para fechar uma estrutura concreta --- nenhuma
está travada.

-   Cad_Lote_Produto foi modelado nesta revisão (Numero_Lote,
    Data_Fabricacao/Validade) --- assumi que o controle por lote é
    opcional por produto (nem todo produto precisa), tipicamente
    perecíveis, farmacêuticos ou controlados; não modelei uma regra de
    sistema que OBRIGUE lote quando Produto_Controlado=true, fica como
    convenção de uso, não uma restrição estrutural. O nome evita colisão
    com Mov_Lote_Lancamento (Fase 0, contábil) --- são conceitos
    diferentes.

-   Requisição interna de consumo (material saindo do estoque sem venda,
    ex.: uso interno) só o gancho de origem
    (Origem_Tipo=requisicao_interna) foi reservado --- o processo formal
    (quem pediu, aprovação) não foi modelado.

-   Custo médio ponderado móvel foi a premissa assumida para o MÉTODO de
    cálculo --- se a Mlegate ou seus clientes precisam de FIFO/PEPS ou
    custo padrão, a estrutura de Mov_Estoque_Custo_Medio muda
    significativamente (FIFO exige rastrear camadas de custo por
    entrada, não uma média única). A CADÊNCIA (diário/mensal), por outro
    lado, já é parametrizável nesta revisão via
    Cad_Empresa.Modo_Custo_Medio.

-   Assumi que o fechamento do período de custo médio mensal acontece
    por FILIAL (mesma granularidade de Mov_Estoque_Custo_Medio), mesmo o
    Modo_Custo_Medio sendo decidido a nível de empresa --- ou seja,
    todas as filiais de uma empresa usam o mesmo modo, mas cada filial
    fecha seu próprio período independentemente. Se as filiais precisam
    fechar sempre juntas, isso é regra de aplicação, não mudança na
    estrutura de dados.

-   Classificação explícita de matéria-prima / em-elaboração /
    produto-acabado em Cad_Produto_Servico não foi modelada nesta
    revisão --- ficou definido que não é necessária para o controle de
    saldo (produto acabado pode virar matéria-prima sem mudança de
    cadastro), mas pode fazer sentido para relatórios gerenciais; fica
    em aberto para quando o futuro Módulo de Produção for especificado.

-   Ordem de Produção --- o controle do que está \"em elaboração\" entre
    a saída do Estoque e o retorno do produto acabado --- é
    deliberadamente fora do escopo deste módulo (ver seção 8); o Estoque
    participa só das bordas (saída para produção, entrada de produto
    acabado).

-   **Revisão 57 (documento 251):** a reserva passa a ser também **empenho de produção**, na mesma tabela `Mov_Estoque_Reserva` (módulo 05), e o **disponível** continua derivado: físico na condição "disponível" menos as reservas ativas (venda e empenho). Estoque mínimo, segurança, sugestão de reposição, FEFO e FIFO entram na seção do anexo desta revisão.

-   Reserva de estoque para pedido de venda (evitar vender o que já está
    comprometido por outro pedido) continua fora deste módulo --- o
    módulo de CRM & Vendas, agora especificado, modela a reserva como um
    controle PRÓPRIO (Mov_Estoque_Reserva), separado dos movimentos
    reais: o saldo derivado deste módulo (seção 5) continua estritamente
    a soma de Mov_Estoque_Movimento_Item, sem reserva nenhuma entrando
    nessa conta --- \"disponível\" (saldo menos reservado) é uma leitura
    combinada das duas tabelas, calculada no módulo de CRM & Vendas, não
    uma mudança na fórmula de saldo aqui.

-   Mov_Estoque_Movimento.Origem_Tipo ganhou pedido_venda nesta revisão
    --- pedido pela especificação do módulo Fase 1 CRM & Vendas, para a
    baixa física gerada pela nota fiscal de saída referenciar o item do
    pedido de venda sendo atendido.

-   Controle de número de série individual (equipamentos, ativos
    rastreados um a um, não por lote) não foi modelado --- se for
    necessário, é uma extensão parecida com lote, mas por unidade.

-   Transferência entre filiais diferentes provavelmente exige nota
    fiscal de transferência --- ver seção 9; fica como ponto de atenção
    para quando a nota fiscal de saída for modelada.

-   Cad_Posicao_Estoque não tem vigência --- assumi que a identificação
    de uma posição (estante/prateleira) é estável; se precisar de
    histórico de mudança de identificação física, o mesmo padrão de
    vigência das demais entidades pode ser reaplicado aqui.

-   Cad_Estoque_Periodo_Custo_Medio guardava só o período aberto (um
    ponteiro por filial), não uma tabela de status por período ---
    decisão explícita, à época, para evitar abrir ou lançar num mês
    futuro antes da hora; APOSENTADO como mecanismo de status na Revisão
    10 (ver seção 7) --- o histórico de fechamentos continua em
    Mov_Estoque_Fechamento_Custo_Medio.

-   Mov_Inventario_Nota_Fiscal_Ajuste guarda só o dado básico do
    documento (número/série/data/chave de acesso) --- não modela uma
    entidade cheia de nota fiscal, porque o módulo Fase 1 CRM & Vendas
    já modelou Mov_Nota_Fiscal_Saida separadamente para a venda
    propriamente dita.

-   Revisão 7 --- pedida pela consolidação do módulo Fase 1 CRM &
    Vendas: Mov_Estoque_Movimento.Origem_Tipo ganhou venda_avulsa, para
    a baixa física da venda balcão/avulsa (sem pedido, sem reserva, sem
    histórico de status, sem comissão) apontar direto para o item da
    nota fiscal de saída; Chave_Acesso adicionada em
    Mov_Inventario_Nota_Fiscal_Ajuste (princípio geral de chave de
    acesso em toda referência a nota fiscal); e a descrição de
    Mov_Estoque_Custo_Medio.ID_Lote atualizada para refletir a nova flag
    Cad_Empresa.Controla_Custo_Medio_Por_Lote (Fase 0, revisão 13) ---
    produto controlado só desce ao lote quando a empresa também optar
    por isso.

-   Assumi que Mov_Inventario.Numero_Contagens_Planejadas e
    Numero_Contagens_Necessarias_Bater são definidos no cabeçalho do
    inventário (valem para todos os itens dele) --- se a Mlegate ou seus
    clientes precisam variar o número de contagens por produto dentro do
    mesmo inventário (ex.: itens de alto valor exigem mais contagens que
    os demais), a granularidade precisa descer para Mov_Inventario_Item.

-   Cad_Tipo_Movimento_Estoque_Empresa assume uma lista aberta, gerida
    manualmente empresa a empresa --- se a intenção for \"todas as
    empresas do grupo societário automaticamente\", a estrutura pode ser
    simplificada para referenciar Cad_Grupo_Societario direto em vez de
    listar empresa por empresa.

-   Metodo_Valoracao de ajuste_positivo e ajuste_negativo é
    parametrizado por tipo, igual às demais direções --- não assumi um
    valor padrão fixo (ex.: custo médio) para nenhum dos dois; cada
    empresa decide isso ao cadastrar o tipo.

-   Mov_Estoque_Bloqueio não impede, pela própria estrutura, dois
    bloqueios simultâneos sobre o mesmo local/produto por motivos
    diferentes (ex.: inventário e inspeção ao mesmo tempo) --- a
    validação desse tipo de conflito fica para a camada de aplicação,
    mesmo padrão já usado em Cad_Regua_Aprovador_Escopo (Fase 0).

-   Cad_Usuario_Escopo cobre o RECORTE de dado (quais locais/produtos),
    não a AÇÃO (visualizar/movimentar) --- essa distinção continua sendo
    papel de Cad_Permissao (Fase 0); o escopo se aplica igualmente a
    qualquer ação que o perfil do usuário já tiver naquele módulo.

-   Revisão 8 --- pedida pela especificação do módulo Fase 1 Produção:
    Mov_Estoque_Movimento.Origem_Tipo e
    Mov_Estoque_Movimento_Item.ID_Valor_Referencia_Tipo ganharam,
    respectivamente, ordem_producao e ordem_producao_custo_apurado
    (seção 5), fechando os dois pontos de fronteira que a seção 8 já
    reservava. Classificação explícita de
    matéria-prima/intermediário/acabado (apontada como gancho na
    revisão 5) permanece não modelada AQUI --- o módulo de Produção
    decidiu resolvê-la no próprio cadastro de extensão do produto
    (Cad_Produto_Servico_Dados_Producao), não neste módulo, já que é uma
    classificação de uso da produção, não do estoque em si. Fica como
    ponto de atenção explícito, também nesta revisão: a quebra de custo
    por tipo (materiais/mão de obra/terceiros) apurada pela Produção não
    é preservada prospectivamente dentro do custo médio deste módulo,
    que continua sendo um número único por produto+filial(+lote) --- ver
    seção 8.

-   Revisão 9 (Mov_Estoque_Condicao, seção 11): a posição de descarte
    não ganhou um Tipo estrutural novo em Cad_Posicao_Estoque --- é uma
    posição comum, dedicada por convenção de uso, mesmo padrão já usado
    para a posição de separação da Expedição (Fase 1, Expedição revisão
    2). O caminho de reparo (Condicao=em_reparo → disponivel) não exige,
    por estrutura, nenhum Mov_Estoque_Movimento físico associado --- se
    a Mlegate sempre move fisicamente o item para uma área de reparo,
    isso é convenção de uso, cabendo à camada de aplicação disparar o
    movimento quando fizer sentido.

-   Revisão 9: Mov_Estoque_Condicao.Origem_Tipo tem hoje dois valores
    estruturados (mov_expedicao_item_inspecao, mov_pedido_item_inspecao)
    e um catch-all (outro). Quando a Produção ganhar uma inspeção de
    qualidade própria e dedicada (hoje ela só tem, seção 5 daquele
    documento, a menção a \"inspeção de qualidade\" como exemplo de
    recurso de uma fase, sem entidade), Origem_Tipo pode ganhar um
    terceiro valor estruturado --- não modelado agora porque essa
    inspeção em si ainda não existe.

-   Revisão 9: não modelei uma trava que impeça
    Mov_Estoque_Condicao.Quantidade de exceder o saldo disponível do
    produto+lote(+posição) no momento do registro --- mesma filosofia de
    nunca travar estruturalmente o que é regra de processo, fica como
    validação de camada de aplicação.

-   Revisão 9: a venda de um item em Condicao=descarte não ganhou nenhum
    campo novo em CRM & Vendas nem em Expedição --- Alberto confirmou
    que é uma venda normal; o único requisito é que a Expedição CONSULTE
    a Condicao vigente ao separar (seção 11 acima, e Fase 1 ---
    Expedição seção 2), não que o pedido/nota carreguem uma marcação
    estrutural própria de \"venda de defeituoso\".

-   Revisão 10 (migração do status de fechamento para o motor genérico
    da Fase 0): Cad_Estoque_Periodo_Custo_Medio foi aposentado como
    mecanismo de status --- Alberto confirmou (\"estoque, correto\") que
    o bloco de fechamento genérico (Cad_Bloco_Fechamento /
    Cad_Periodo_Fechamento / Cad_Periodo_Fechamento_Filial, Fase 0
    seção 10) se aplica ao Estoque. O status de aberto/fechado por
    Filial+competência passa a viver em Cad_Periodo_Fechamento_Filial,
    bloco=\"estoque\" (fail-closed, seção 7).
    Mov_Estoque_Fechamento_Custo_Medio continua existindo como o
    evento/detalhe do cálculo de custo médio do fechamento, agora
    referenciando o período genérico via ID_Periodo_Filial em vez do
    antigo ponteiro único.

-   Revisão 10 --- EXTENSÃO DE ESCOPO registrada aqui como suposição
    minha, repassada para confirmação, NÃO como confirmação literal de
    Alberto sobre este ponto específico: o travamento por competência
    fechada (seção 5) passa a cobrir TODA movimentação de estoque
    (entrada, saída, transferência, ajuste positivo/negativo),
    independente de Cad_Empresa.Modo_Custo_Medio ser diário ou mensal.
    Isso é mais amplo que o antigo Cad_Estoque_Periodo_Custo_Medio, que
    só existia --- e, na prática, só protegia a apuração de custo médio
    --- no modo mensal; no modo diário nunca houve conceito de período
    fechado bloqueando lançamento. A extensão decorre do princípio geral
    que Alberto confirmou para todos os blocos de fechamento (fechar
    trava tudo, sem exceção específica de tipo de movimento), mas a
    aplicação literal desse princípio ao modo diário do Estoque
    especificamente é a parte que extrapolei ao escrever esta revisão
    --- se a intenção for manter o modo diário sempre livre para
    lançamento (já que ali não existe período provisório de custo médio
    a proteger), a seção 5 precisa ser revista para restringir o
    travamento só ao modo mensal.

-   Revisão 10: sem validação de pendência no fechamento deste bloco
    (\"estoque\") --- diferente de Compras, que valida pendência antes
    de aceitar o fechamento do próprio bloco. Se a Mlegate quiser o
    mesmo tipo de validação para o Estoque (ex.: impedir fechar um
    período com inventário em aberto, Mov_Inventario.Status=aberto,
    seção 10), isso precisa ser pedido e modelado explicitamente, não
    foi assumido por mim.

-   Revisão 12 --- Bloco 1 da validação geral (Relatório de Validação
    Geral e Desenho do Bloco 1): Cad_Local_Estoque_Endereco padronizado
    (CEP, campos próprios, sem ID_Estado);
    Cad_Estoque_Periodo_Custo_Medio rebaixada a registro histórico;
    novas Mov_Saldo_Estoque e Mov_Saldo_Estoque_Valor (saldos guardados
    por período fechado, definidos por Alberto); chave primária de
    Cad_Tipo_Movimento_Estoque_Empresa; número e série da nota de ajuste
    desmembrados; competência e chave de acesso de 44 caracteres (CNPJ
    alfanumérico). A convenção completa (vigência, identidade + versão,
    sucessão de códigos oficiais, competência, CNPJ alfanumérico, um
    campo por informação, saldos guardados de período fechado, sequência
    de fechamento) vive na Fase 0, seções 2 e 10 (revisão 41).

-   Revisão 13 --- tipo lógico \"código (n)\" definido por Alberto ---
    todo campo que identifica algo (inscrição, documento, agência,
    conta, número e série de nota, matrícula, código oficial) é
    caractere, nunca numérico: os zeros à esquerda fazem parte do
    código, e o padrão pode passar a aceitar letras ou mudar de tamanho,
    como aconteceu com o CNPJ alfanumérico. Campos revistos: Cep,
    Chave_Acesso, Codigo_Postal_Exterior, Numero_Nota_Fiscal,
    Serie_Nota_Fiscal. Convenção completa na Fase 0, seção 2.6 (revisão
    42).

-   Revisão 14 --- Cad_Estoque_Escopo_Usuario aposentada (seção 13): o
    recorte de dado por local, produto e classificação passa para
    Cad_Usuario_Escopo da Fase 0, com Modulo = estoque, sem mudança da
    regra de aplicação. Desenho aprovado e histórico do bloco nos
    documentos 20 e 22 do Projeto.

16\. Próximo passo

*O módulo de CRM & Vendas foi especificado numa rodada anterior, por
decisão de Alberto --- fora da ordem original do Documento Analítico,
que colocava Contas a Pagar/Receber (Fase 2) antes dele. Contas a
Pagar/Receber, Tesouraria e Contabilidade & Fiscal (Fase 2) foram
especificados nas rodadas seguintes, e a Revisão 8 fechou a fronteira
com o módulo de Produção. A Revisão 9 fechou um comentário pós-entrega
da Expedição --- condição de estoque e resolução de rejeição (seção 11)
--- transversal a Expedição, Compras e Produção, todos patcheados
naquela mesma rodada. Esta Revisão 10 migra o status de
abertura/fechamento do Estoque para o motor genérico de fechamento da
Fase 0 (Cad_Periodo_Fechamento_Filial, bloco=\"estoque\"), a pedido de
Alberto (\"estoque, correto\") --- aposentando
Cad_Estoque_Periodo_Custo_Medio como mecanismo de status e estendendo o
travamento por competência fechada a toda movimentação física de
estoque, nos dois modos de custo médio (ver seção 7 e Notas, inclusive o
registro explícito da extensão de escopo ao modo diário). Esta Revisão
11, decorrente da revisão geral de módulos pedida por Alberto, corrige o
fechamento agregado (seção 7) para lançar por Classe/Família em vez de
um valor único, e exclui a categoria de produção desse agregado, já que
ela passou a se contabilizar sozinha em tempo real (seção 8, ver módulo
de Produção). Nenhum outro ponto pendente de construção neste momento.*

*Revisão 12 --- Bloco 1 da validação geral consolidado junto com a Fase
0 (revisão 41). Próximos passos combinados com Alberto: Bloco 2 (fiscal)
e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação
antes de consolidar.*

*Revisão 13 --- tipo lógico \"código\" aplicado junto com a revisão 42
da Fase 0. Próximos passos combinados com Alberto: Bloco 2 (fiscal) e
Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação
antes de consolidar.*

*Revisão 14 --- Bloco 3 consolidado junto com a Fase 0 (revisão 45). Sem
pendência própria deste módulo.*



17\. Anexo --- Entidades e domínios da revisão 3 (documentos 33 a 46)

Revisão 3 do dicionário: este anexo reúne 1 entidades novas de Estoque, vindas dos documentos de desenho 33 a 46, que Alberto aprovou e mandou consolidar em 12/10/2026. As alterações em entidades que já existiam aparecem nas próprias tabelas (campos marcados "Novo na revisão 3" ou "Alterado na revisão 3"). As regras legais citadas (alíquotas, prazos, versões de leiaute, códigos oficiais) são parâmetros com vigência, nunca valores fixos no código.

17.1. Manuais oficiais: EFD-ICMS/IPI, PGDAS-D, DOI, CNO, LCDPR, DEAP e Mafon (documento 37)

Mov_Estoque_Reclassificacao

Reclassificação de item em estoque, quando o código muda por pedido do cliente ou por controle de qualidade (K220). Hoje só existe transferência entre locais, que não troca o item. **Revisão 89 (documento 334; D-N911: Q334-7):** é também o caminho para **abrir e montar embalagem** (EB3, arquivo 01, anexo 61): abrir uma caixa com 12 tira 1 caixa e põe 12 unidades, com o **mesmo valor total**. A quantidade de destino é conferida com `Cad_Produto_Servico_Atomico.Quantidade_Contida`.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Estoque_Reclassificacao** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Estabelecimento do estoque reclassificado. |
| **Data_Movimento** | *data* | DT_MOV: data da reclassificação. |
| **ID_Produto_Servico_Origem** | *referência (Cad_Produto_Servico)* | COD_ITEM_ORI: item que sai do estoque. |
| **ID_Produto_Servico_Destino** | *referência (Cad_Produto_Servico)* | COD_ITEM_DEST: item que entra no estoque, diferente do de origem. |
| **Quantidade_Origem** | *número* | QTD_ORI: quantidade do item de origem, maior que zero. |
| **Quantidade_Destino** | *número* | QTD_DEST: quantidade do item de destino, maior que zero. |
| **Motivo_Reclassificacao** | *enumeração {solicitacao_cliente, controle_qualidade, outro, deterioracao, obsolescencia_reaproveitamento, estoque_por_cliente, aglutinacao_insumo, abertura_embalagem, montagem_embalagem}* | Por que o código mudou, conforme o Guia. Revisão 32 (documento 176, seção 7.2, Q176-9; D-N482): deterioracao (item deteriorado que passa a subproduto vendável, FAQ 16.4.1.21), obsolescencia_reaproveitamento (16.4.1.15), estoque_por_cliente (estoque segregado por cliente com código próprio, 16.4.1.20) e aglutinacao_insumo (insumos de cores diferentes num código único, 16.4.1.18). O campo é interno (não vai ao arquivo); outro continua para o que não couber. Revisão 89 (documento 334; D-N911: Q334-7): abertura_embalagem (a caixa vira unidades soltas) e montagem_embalagem (o contrário). |
| **ID_Movimento_Estoque_Item_Saida** | *referência (Mov_Estoque_Movimento_Item, opcional)* | Saída do item de origem. |
| **ID_Movimento_Estoque_Item_Entrada** | *referência (Mov_Estoque_Movimento_Item, opcional)* | Entrada do item de destino. |

*Revisão 32 --- valores de enumeração novos: Motivo_Reclassificacao (+deterioracao, obsolescencia_reaproveitamento, estoque_por_cliente, aglutinacao_insumo).*



18\. Anexo --- Documento 251: estoque proativo (entidades novas da revisão 57)

Revisão 57 do dicionário (consolidação de 23/11/2026, "consolidar" de Alberto): 2 entidades novas neste módulo, do documento 251 (versão 5; D-N640, D-N661 e D-N662): a **política de reposição** por produto (com vigência) e a **sugestão de reposição**. O **disponível continua sempre derivado** (físico na condição "disponível" menos as reservas ativas); reserva de venda e empenho de produção são a mesma tabela (`Mov_Estoque_Reserva`, módulo 05), com duas origens; a ordem de atendimento é venda, depois produção (pela posição na fila), depois as demais áreas (R11). Compra automática só em **rascunho**, dentro da régua de aprovação. Os avisos usam o domínio aberto `tipo_notificacao_sistema`, com 5 valores novos (dados, não estrutura).

18.1. Estoque proativo: política de reposição por produto e sugestão de reposição (documento 251)

Cad_Estoque_Politica_Reposicao

Revisão 57 (documento 251; D-N640, D-N661 e D-N662): **A política de reposição por produto.** Um registro por produto e filial (e, se quiser, por local), com a história de cada mudança de parâmetro. Quem **não** tem política não gera sugestão nem aviso de mínimo: o estoque proativo é opt-in por produto (R15). A mudança de mínimo fica registrada, e as sugestões antigas continuam apontando para a política vigente na época (R14).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Politica_Reposicao** | *identificador* | --- |
| **ID_Politica_Reposicao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Estoque_Politica_Reposicao_Versao). ID_Politica_Reposicao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | O produto (só produtos de estoque). |
| **ID_Filial** | *referência (Cad_Filial)* | A filial a que a política vale. |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque), opcional* | Vazio = soma dos locais "disponíveis" da filial. |
| **Estoque_Minimo** | *número, opcional* | O ponto de pedido: abaixo dele (já contado o "a receber"), o ERP propõe repor (R5). |
| **Estoque_Seguranca** | *número, opcional* | O colchão: abaixo dele (só com o físico disponível) o aviso é crítico (R5). |
| **Estoque_Maximo** | *número, opcional* | O teto da reposição; a quantidade sugerida chega até ele, quando houver (R6). |
| **Lote_Minimo_Reposicao** | *número, opcional* | Arredondamento da quantidade proposta: nunca abaixo deste lote (R6). |
| **Multiplo_Reposicao** | *número, opcional* | A quantidade proposta é arredondada para cima a um múltiplo deste valor (R6). |
| **Lead_Time_Dias** | *número, opcional* | Prazo de reposição informado à mão; se vazio, vale a média real lida do histórico de pedidos e recebimentos (janela de 12 meses, a ajustar) (R7). |
| **Origem_Reposicao** | *enumeração {compra, producao, transferencia, consignacao}* | Como o produto é reposto: compra (rascunho de pedido), produção (OP) ou transferência entre filiais (movimento com o local "transito", R13). Revisão 115 (documento 415): repor a loja do cliente. Vale só com `ID_Local_Estoque` de um local de consignação (LG8). |
| **ID_Participante_Fornecedor_Padrao** | *referência (Cad_Participante), opcional* | Fornecedor sugerido no rascunho de compra. |
| **ID_Filial_Origem_Transferencia** | *referência (Cad_Filial), opcional* | Filial que abastece, quando a origem é transferência. |
| **Regra_Saida_Lote** | *enumeração {fefo, fifo, manual}* | Como o ERP escolhe o lote ao reservar: FEFO (vence primeiro, sai primeiro) para quem tem validade, FIFO para o resto, manual quando o operador escolhe. |
| **Dias_Aviso_Validade** | *número, opcional* | Quantos dias antes do vencimento do lote (Cad_Lote_Produto.Data_Validade) o ERP avisa. O ERP avisa; não baixa lote vencido sozinho. |
| **Modo_Reposicao** | *enumeração {somente_sugerir, gerar_rascunho}* | somente_sugerir: nasce só a sugestão. gerar_rascunho: o ERP também cria o pedido em rascunho (ou a OP em rascunho, ou o movimento de transferência pendente), que só sai pela régua de aprovação (R8). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Estoque_Sugestao

Revisão 57 (documento 251; D-N640, D-N661 e D-N662): **A sugestão de reposição.** O registro do evento: cada vez que o ERP propõe uma reposição, nasce uma linha que guarda por que, quanto, para quando, o que o usuário decidiu e qual documento saiu dali. Nunca é saldo: o disponível é sempre derivado (R1). No máximo uma sugestão pendente por produto, filial, tipo **e data de necessidade** (R9, mudada pela LG7 na revisão 115).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Sugestao** | *identificador* | --- |
| **ID_Politica_Reposicao** | *referência (Cad_Estoque_Politica_Reposicao), opcional* | A política que disparou; vazio quando o gatilho é a falta de material de uma OP. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | O produto a repor. |
| **ID_Filial** | *referência (Cad_Filial)* | A filial. |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque), opcional* | O local, quando a política é por local. |
| **ID_Item_Ordem_Producao** | *referência (Mov_Ordem_Producao_Item), opcional* | Revisão 115 (documento 410): o item da ordem que ficou sem material. A `Data_Necessidade` vem do início programado da fase dele (AG7). |
| **ID_Ordem_Servico_Item** | *referência (Mov_Ordem_Servico_Item), opcional* | Revisão 117 (documento 420): a peça que falta para um conserto (GA13). |
| **ID_Plano_Producao_Item** | *referência (Mov_Plano_Producao_Item), opcional* | Revisão 115 (documento 415): a linha do plano que pediu este material (LG7). |
| **Tipo_Sugestao** | *enumeração {compra, producao, transferencia, remessa_consignacao}* | O que o ERP propõe fazer. Revisão 115 (documento 415): mandar mais para a loja. |
| **Quantidade_Sugerida** | *número* | Já com mínimo, máximo, lote mínimo e múltiplo aplicados (R6). |
| **Data_Necessidade** | *data* | Quando o material faz falta. |
| **Data_Limite_Pedido** | *data* | Data de necessidade menos o prazo de reposição: o último dia para pedir (R7). |
| **Motivo** | *enumeração {abaixo_minimo, abaixo_seguranca, necessidade_producao, necessidade_venda, plano_producao, reposicao_loja, garantia}* | O gatilho da sugestão (R5 e R10). Revisão 115 (documento 415): a necessidade do plano aprovado; o mínimo da loja. |
| **Disponivel_No_Calculo** | *número* | O disponível usado na conta, **congelado como evidência do evento**: não é saldo, ninguém lê o disponível daqui; serve para o usuário ver "por que o ERP sugeriu isso" mesmo depois de o saldo mudar. |
| **A_Receber_No_Calculo** | *número* | O "a receber" (pedidos de compra abertos, OPs abertas e transferências em trânsito) usado na conta, congelado como evidência. |
| **Vencido_No_Calculo** | *número, opcional* | Revisão 115 (documento 416): quanto havia vencido na filial quando o ERP sugeriu. Não entra na conta. Serve para a pessoa pensar em reaproveitar antes de comprar (VC8). |
| **Conteudo_Importacao_Previsto** | *número (6,2), opcional* | Revisão 118 (documento 423): o conteúdo do produto fabricado, se o insumo for comprado do fornecedor sugerido. Só informa (FI14). |
| **ID_Participante_Fornecedor** | *referência (Cad_Participante), opcional* | Revisão 119 (documento 425): de quem o ERP sugere comprar (QL17). |
| **Motivo_Fornecedor** | *enumeração {padrao, homologado, sem_fornecedor}, opcional* | Revisão 119 (documento 425): `padrao`: o da política de reposição. `homologado`: o padrão está suspenso, ou não há. `sem_fornecedor`: nenhum serve, e alguém precisa escolher (QL17). |
| **Status** | *enumeração {pendente, aceita, descartada, expirada}* | Pendente que perde a condição (chegou mercadoria, o saldo subiu) vira expirada sozinha (R9). |
| **Tipo_Documento_Gerado** | *enumeração {pedido_compra, ordem_producao, movimento_transferencia, pedido_venda, requisicao_compra}, opcional* | O tipo do documento que saiu da sugestão (sempre em rascunho ou pendente, R8). Revisão 115 (documento 415): o pedido de consignação em rascunho. |
| **ID_Documento_Gerado** | *identificador do registro de origem, opcional* | Referência genérica ao pedido em rascunho, à OP ou ao movimento de transferência, conforme Tipo_Documento_Gerado. |
| **ID_Usuario_Decisao** | *referência (Cad_Usuario), opcional* | Quem aceitou ou descartou. |
| **Data_Hora_Decisao** | *data/hora, opcional* | Quando decidiu. |
| **Motivo_Decisao** | *texto, opcional* | Obrigatório ao descartar (R9). |
| **Data_Hora_Geracao** | *data/hora* | Quando o ERP gerou a sugestão. |


19\. Anexo --- Documento 332: as definições corrigidas (revisão 88)

Revisão 88 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N903 a D-N907; documento 332).

19.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Mov_Estoque_Movimento.ID_Origem` | passa a **opcional** (F3) |
| `Cad_Tipo_Movimento_Estoque_Empresa` | único: (ID_Tipo_Movimento, ID_Empresa, Vigencia_Inicio) |
| `Mov_Saldo_Estoque_Valor` | único: (ID_Filial, ID_Produto_Servico, ID_Lote, Competencia) |
| `Mov_Saldo_Estoque` | único: (ID_Local_Estoque, ID_Posicao_Estoque, ID_Produto_Servico, ID_Lote, Competencia, Propriedade, ID_Participante_Proprietario) |
| `Mov_Inventario_Item.Valor_Unitario` | tamanho **21,10** (F10) |

As regras de troca de vigência (VG1 a VG7), a convenção da linha «Único» e a do tamanho do número estão no arquivo 01 (seção 2 e anexo 60).


20\. Anexo --- Documento 334: abertura e montagem de embalagem (revisão 89)

Revisão 89 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N909 a D-N911; documento 334).

20.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Mov_Estoque_Reclassificacao.Motivo_Reclassificacao` | valores novos `abertura_embalagem` e `montagem_embalagem` (EB3) |

A convenção da linha «Único» com período está no arquivo 01, seção 2.2; as regras EB1 a EB6, no anexo 61 dele.

21\. Anexo --- Documento 375: normas de inventário, perda do estoque e almoxarifado (revisão 103)

Cad_Inventario_Obrigacao

Cada norma que manda contar ou registrar: o que contar, em que data, até quando e onde escriturar.

*Vigência: sim.*

*Único: (Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inventario_Obrigacao** | *identificador* | --- |
| **Codigo** | *código (40)* | --- |
| **Nome** | *texto (200)* | --- |
| **Objeto** | *enumeração {estoque, estoque_controlado, combustivel, almoxarifado_publico, bens_moveis, bens_imoveis}* | --- |
| **Esfera** | *enumeração {federal, estadual, municipal, contabil, setorial, escolha_empresa}* | --- |
| **ID_Estado** | *referência (Cad_Estado), opcional* | Regra de ICMS é sempre por Estado. |
| **Gatilho** | *enumeração {data_fixa, fim_periodo_apuracao, evento, mensal, diario}* | --- |
| **Mes_Base** | *número, opcional* | Só em data_fixa. |
| **Dia_Base** | *número, opcional* | Só em data_fixa. |
| **Descricao_Evento** | *texto (200), opcional* | Só em evento: mudança de tributação, troca de responsável, encerramento. |
| **Prazo_Dias** | *número, opcional* | Dias, depois da data-base, para escriturar ou entregar. |
| **Meses_Apos_Base** | *número, opcional* | Na EFD: quantos meses depois da data-base o Bloco H vai. |
| **ID_Motivo_Inventario** | *referência (Cad_Classe_Sistema, domínio = motivo_inventario), opcional* | O MOT_INV do registro H005. |
| **Contagem_Fisica** | *enumeração {obrigatoria, livro_de_saldos}* | livro_de_saldos: a norma pede o registro, e não diz como contar. |
| **Fundamento** | *texto (300)* | --- |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Estoque_Perda_Estimada

A perda do estoque que vale menos do que custou (CPC 16, itens 28 a 33).

*Vigência: não.*

*Único: (ID_Empresa, ID_Produto_Servico, Data_Base).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Perda_Estimada** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | Item a item. |
| **Data_Base** | *data* | --- |
| **Quantidade** | *número* | --- |
| **Custo_Unitario** | *número* | --- |
| **Preco_Venda_Estimado** | *número* | --- |
| **Custo_Para_Vender** | *número* | Inclui o que falta para terminar o produto. |
| **Valor_Realizavel** | *número* | Preço menos custo para vender. |
| **Valor_Perda** | *número* | Zero quando o realizável é maior que o custo. |
| **Motivo** | *enumeração {dano, obsolescencia, queda_preco, validade, custo_maior}, opcional* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Mov_Requisicao_Material

O pedido de material ao almoxarifado.

*Vigência: não.*

*Único: (ID_Empresa, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Requisicao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Numero** | *código (30)* | --- |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque)* | O almoxarifado que atende. |
| **ID_Unidade_Orcamentaria** | *referência (Cad_Unidade_Orcamentaria), opcional* | Só no setor público: quem consome. |
| **ID_Centro_Custo** | *referência (Cad_Dimensao_Contabil_Valor), opcional* | --- |
| **ID_Participante_Requisitante** | *referência (Cad_Participante)* | --- |
| **Data_Requisicao** | *data* | --- |
| **Finalidade** | *texto (300), opcional* | --- |
| **Status** | *enumeração {rascunho, enviada, autorizada, atendida_parcial, atendida, recusada, cancelada}* | --- |
| **ID_Participante_Autorizador** | *referência (Cad_Participante), opcional* | --- |
| **ID_Movimento** | *referência (Mov_Estoque_Movimento), opcional* | A saída que atendeu. |

Mov_Requisicao_Material_Item

Cada material pedido.

*Vigência: não.*

*Único: (ID_Requisicao, ID_Produto_Servico).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Requisicao_Item** | *identificador* | --- |
| **ID_Requisicao** | *referência (Mov_Requisicao_Material)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Quantidade_Pedida** | *número* | --- |
| **Quantidade_Autorizada** | *número, opcional* | --- |
| **Quantidade_Atendida** | *número* | --- |
| **ID_Requisicao_Compra_Item** | *referência (Mov_Requisicao_Compra_Item), opcional* | Revisão 120 (documento 427): quando o almoxarifado não tem e pede a compra do que faltou (RQ3). |

21.1. Regras

| **Nº** | **Regra** |
|---|---|
| **IV1** | Em janeiro, o ERP monta o calendário de inventários de cada filial, pelas normas do Estado, do regime e do ramo |
| **IV2** | Mudança de tributação, de responsável ou encerramento cria o inventário sozinho, com a data que a norma manda |
| **IV3** | Contou fora da data-base: o ERP soma e tira os movimentos do intervalo e guarda os dois saldos |
| **IV4** | Diferença só vira ajuste depois de aprovada, com motivo |
| **IV5** | Estoque de terceiro é contado à parte e não entra no valor |
| **IV6** | A perda do estoque é calculada item a item, vai ao resultado e volta como adição no lucro real |
| **IV7** | Se a norma da CBS mudar a data, o ERP usa a posição de 28/02/2027 guardada |
| **AX1** | A saída do almoxarifado sai pelo preço médio, na data da entrega |
| **AX2** | Requisição acima do autorizado: o ERP impede |
| **AX3** | Material para distribuir de graça que ficou mais barato de repor gera ajuste |

21.2. Carga (`Carga103`)

`Cad_Inventario_Obrigacao`: 20 linhas, na pasta `carga_inventario`. Regra de ICMS sem Estado é só o padrão; a linha do Estado vale mais que ela. O prazo e a comissão do órgão público são de cada cliente.

22\. Anexo --- Documento 411: análise e mistura de lote (revisão 115)


Cad_Produto_Especificacao

O que se mede em cada lote do produto e os limites aceitos.

*Vigência: sim.*

*Único: (ID_Produto_Servico, Codigo_Ensaio, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Produto_Especificacao** | *identificador* | --- |
| **ID_Produto_Especificacao_Versao** | *identificador da versão* | Revisão 115 (documento 416): chave primária da versão (tabela física Cad_Produto_Especificacao_Versao). ID_Produto_Especificacao é a identidade, e é ela que as outras tabelas apontam. Sem isto, mudar uma data deixava os registros antigos presos à versão velha. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Codigo_Ensaio** | *código (30)* | ex.: ph, viscosidade, densidade, gramatura. |
| **Descricao** | *texto (150)* | --- |
| **Metodo** | *texto (150), opcional* | A norma ou o método do laboratório. |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida), opcional* | --- |
| **Valor_Minimo** | *número, opcional* | Vazio: sem limite de baixo. |
| **Valor_Maximo** | *número, opcional* | Vazio: sem limite de cima. |
| **Obrigatorio_Para_Liberar** | *booleano* | Verdadeiro: sem este resultado o lote não é liberado. |
| **Critica** | *booleano, opcional* | Revisão 119 (documento 425): uma peça fora reprova o lote inteiro (QL4). |
| **Confere_Entrada** | *booleano, opcional* | Revisão 119 (documento 425): medida na chegada. |
| **Confere_Producao** | *booleano, opcional* | Revisão 119 (documento 425): medida na fase. |
| **Confere_Saida** | *booleano, opcional* | Revisão 119 (documento 425): medida antes do embarque. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Lote_Analise

O resultado de cada ensaio de um lote. É a base do certificado de análise.

*Vigência: não.*

*Único: (ID_Lote, ID_Produto_Especificacao, Data_Hora_Analise).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lote_Analise** | *identificador* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto)* | --- |
| **ID_Produto_Especificacao** | *referência (Cad_Produto_Especificacao)* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | Quando a amostra saiu no meio do processo. |
| **Data_Hora_Analise** | *data/hora* | --- |
| **Valor_Medido** | *número, opcional* | --- |
| **Resultado_Texto** | *texto (200), opcional* | Ensaio que não é número, como cor ou aspecto. |
| **Aprovado** | *booleano* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem lançou. |
| **ID_Instrumento** | *referência (Cad_Instrumento_Medicao), opcional* | Revisão 119 (documento 425): com que foi medido (QL14). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O laudo, quando vem de fora. |

Mov_Lote_Mistura

De que lotes um tanque foi formado. Sem isto, misturar dois lotes apaga a origem dos dois.

*Vigência: não.*

*Único: (ID_Lote_Destino, ID_Lote_Origem, Data_Hora).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lote_Mistura** | *identificador* | --- |
| **ID_Lote_Destino** | *referência (Cad_Lote_Produto)* | --- |
| **ID_Lote_Origem** | *referência (Cad_Lote_Produto)* | --- |
| **Quantidade** | *número* | Quanto do lote de origem entrou. |
| **Data_Hora** | *data/hora* | --- |
| **ID_Movimento_Estoque_Item** | *referência (Mov_Estoque_Movimento_Item), opcional* | --- |

Cad_Produto_Quimico

A ficha do produto químico: perigo, controle e ficha de segurança.

*Vigência: sim.*

*Único: (ID_Produto_Servico, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Produto_Quimico** | *identificador* | --- |
| **ID_Produto_Quimico_Versao** | *identificador da versão* | Revisão 115 (documento 416): chave primária da versão (tabela física Cad_Produto_Quimico_Versao). ID_Produto_Quimico é a identidade, e é ela que as outras tabelas apontam. Sem isto, mudar uma data deixava os registros antigos presos à versão velha. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Numero_Cas** | *código (20), opcional* | Da substância. A mistura fica vazia. |
| **Numero_Onu** | *código (4), opcional* | Vai sozinho para o MDF-e. |
| **Nome_Apropriado_Embarque** | *texto (150), opcional* | --- |
| **Classe_Risco** | *código (40), opcional* | --- |
| **Grupo_Embalagem** | *código (6), opcional* | --- |
| **Classificacao_Perigo** | *texto (500), opcional* | Pelo sistema GHS. |
| **Controlado_Policia_Federal** | *booleano* | Verdadeiro: entra no mapa mensal (IN DG/PF 338/2026, art. 8º). |
| **Codigo_Produto_Pf** | *código (11), opcional* | Revisão 115 (documento 412): o código do produto na tabela oficial do Siproquim. Vazio no produto composto, que vai pela NCM. |
| **Eh_Composto** | *booleano, opcional* | Revisão 115 (documento 412): verdadeiro: mistura com uma ou mais substâncias controladas. Cada uma vai em `Cad_Produto_Quimico_Composicao`. |
| **Percentual_Concentracao** | *número, opcional* | A IN 338/2026, art. 25, IV, pune quem não informa. |
| **Numero_Revisao_Fds** | *código (10), opcional* | --- |
| **Data_Fds** | *data, opcional* | --- |
| **ID_Documento_Fds** | *referência (Cad_Documento), opcional* | A ficha com dados de segurança, que substituiu a FISPQ. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

23\. Anexo --- Documento 412: composição do produto químico e resíduos (revisão 115)


Cad_Produto_Quimico_Composicao

As substâncias controladas dentro de um produto composto.

*Vigência: não.*

*Único: (ID_Produto_Quimico, Codigo_Produto_Pf).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Quimico_Composicao** | *identificador* | --- |
| **ID_Produto_Quimico** | *referência (Cad_Produto_Quimico)* | --- |
| **Codigo_Produto_Pf** | *código (11)* | --- |
| **Descricao** | *texto (150)* | --- |
| **Percentual_Concentracao** | *número* | De 1 a 99. |

Cad_Residuo

Os resíduos que a empresa gera.

*Vigência: não.*

*Único: (ID_Empresa, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Residuo** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Codigo** | *código (30)* | --- |
| **Descricao** | *texto (200)* | --- |
| **Codigo_Lista_Ibama** | *código (10), opcional* | O código do resíduo no manifesto. |
| **Classe** | *enumeração {perigoso, nao_perigoso}* | --- |
| **Estado_Fisico** | *enumeração {solido, liquido, pastoso, gasoso}* | --- |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | --- |
| **Destinacao** | *enumeração {reciclagem, reuso, aterro, incineracao, coprocessamento, tratamento, outro}, opcional* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | Quando também é vendido, como a apara. |
| **Ativo** | *booleano* | --- |

Mov_Residuo_Geracao

Quanto de resíduo cada ordem ou área gerou.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Residuo_Geracao** | *identificador* | --- |
| **ID_Residuo** | *referência (Cad_Residuo)* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Data** | *data* | --- |
| **Quantidade** | *número* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao), opcional* | --- |
| **ID_Area_Producao** | *referência (Cad_Area_Producao), opcional* | --- |

Mov_Residuo_Manifesto

Cada carga de resíduo que sai, com o manifesto (MTR) e o certificado de destinação (CDF).

*Vigência: não.*

*Único: (ID_Filial, Sistema, Numero_Manifesto).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Residuo_Manifesto** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Quem gerou. Só o gerador emite (Portaria MMA 280/2020, art. 7º). |
| **Sistema** | *enumeração {sinir, estadual}* | SP, RJ, SC, MG, RS, ES e GO têm sistema próprio. |
| **Numero_Manifesto** | *código (40)* | --- |
| **Data_Emissao** | *data* | Vale por 90 dias. |
| **ID_Participante_Transportador** | *referência (Cad_Participante)* | --- |
| **ID_Participante_Destinador** | *referência (Cad_Participante)* | --- |
| **ID_Participante_Armazenador** | *referência (Cad_Participante), opcional* | Quando a carga para no caminho. |
| **Data_Saida** | *data, opcional* | --- |
| **Placa** | *código (10), opcional* | --- |
| **Data_Recebimento** | *data, opcional* | --- |
| **Numero_Cdf** | *código (40), opcional* | Só o destinador emite (art. 14). |
| **Data_Cdf** | *data, opcional* | --- |
| **ID_Documento_Cdf** | *referência (Cad_Documento), opcional* | --- |
| **ID_Nota_Fiscal_Saida** | *referência (Mov_Nota_Fiscal_Saida), opcional* | --- |
| **Status** | *enumeração {emitido, em_transito, recebido, certificado, cancelado}* | --- |

Mov_Residuo_Manifesto_Item

O que vai em cada manifesto.

*Vigência: não.*

*Único: (ID_Residuo_Manifesto, ID_Residuo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Residuo_Manifesto_Item** | *identificador* | --- |
| **ID_Residuo_Manifesto** | *referência (Mov_Residuo_Manifesto)* | --- |
| **ID_Residuo** | *referência (Cad_Residuo)* | --- |
| **Quantidade** | *número* | --- |
| **Quantidade_Recebida** | *número, opcional* | O que o destinador pesou. |

24\. Anexo --- Documento 415: ligações com o estoque, a expedição e a sugestão de compra (revisão 115)

| **Nº** | **Regra** |
|---|---|
| **LG1** | **Disponível** = o que está em local que conta no disponível, em lote liberado e dentro da validade (VC1), em condição boa e que é nosso, menos as reservas ativas. Material de terceiro só conta quando somos o consignatário. Completa a R1 do documento 251 |
| **LG2** | **A receber** = cada entrega **firme** da compra ainda não recebida (ou o item inteiro, quando não há programa), as ordens de produção **própria** e o que está em trânsito. Ordem de facção para terceiro não conta |
| **LG3** | A devolução que ainda pode vir **não** conta como a receber. O ERP mostra ao lado, como informação |
| **LG4** | **Volta de mercadoria.** O que volta entra em condição a avaliar e não é prometido a ninguém antes da avaliação. Na confecção, a peça de segunda entra no produto de segunda |
| **LG5** | **Corte.** O tecido sai uma vez, por rolo, com origem na ordem de corte. No mesmo momento baixa o empenho de todas as ordens daquele corte, cada uma com os seus metros |
| **LG6** | Lote em quarentena, reprovado ou bloqueado não é reservado. Se já estava, a reserva fica sem cobertura e o ERP procura outro lote |
| **LG7** | **Sugestão por necessidade.** Uma pendente por produto, filial, tipo **e data de necessidade**. Muda a R9, que aceitava uma só: a safra compra o mesmo papel em vários meses. Quando a ordem abre, o empenho dela substitui a necessidade do plano. As duas não somam |
| **LG8** | **Loja em consignação.** A política com o local da loja compara o saldo **na loja** com o mínimo dela, e sugere remessa. Antes de sugerir a remessa, o ERP confere o disponível da filial |
| **LG9** | **Condição que já saiu.** Quando a quantidade rejeitada, em reparo ou descartada deixa o local, o ERP grava a classificação de novo, com o que sobrou lá. Sem isso, ela continuaria descontando do disponível para sempre. O desconto nunca passa do que há no local |

25\. Anexo --- Documento 416: produto vencido (revisão 115)


Cad_Produto_Uso_Vencido

O que pode e o que não pode ser feito com um produto depois de vencido. A tinta pode virar zarcão; a mesma tinta pode ser proibida em outro produto. É a ajuda para quem vai decidir.

*Vigência: sim.*

*Único: (ID_Produto_Servico, ID_Produto_Servico_Destino, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Uso_Vencido** | *identificador* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | O produto que vence. |
| **ID_Produto_Servico_Destino** | *referência (Cad_Produto_Servico), opcional* | O produto que se quer fazer com ele. Vazio: vale para qualquer destino. A linha com destino vence a linha sem destino (VC3). |
| **Situacao** | *enumeração {permitido, proibido}* | --- |
| **Exige_Analise** | *booleano* | Verdadeiro: só com laudo do lote feito depois do vencimento. |
| **Dias_Maximo_Apos_Vencimento** | *número, opcional* | Até quantos dias depois de vencido ainda serve. Vazio: sem limite. |
| **Percentual_Maximo** | *número, opcional* | Quanto do produto novo pode ser feito com o vencido. Vazio: sem limite. |
| **Motivo** | *texto (300)* | A lei, a norma técnica ou a experiência da fábrica. É o que a pessoa lê antes de decidir. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Lote_Vencido_Decisao

O que alguém decidiu fazer com um lote vencido, por quê e até quando. Sem decisão, o lote fica parado e à vista.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Decisao_Vencido** | *identificador* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto)* | --- |
| **ID_Filial** | *referência (Cad_Filial), opcional* | Onde está a mercadoria. Vazio só em `revalidar`, que vale para o lote todo. |
| **Decisao** | *enumeração {reprocessar, revalidar, vender_como_outro, devolver_fornecedor, descartar}* | `reprocessar`: usar numa ordem de produção. `revalidar`: o laudo dá nova validade. `vender_como_outro`: trocar de código e vender como outra coisa. |
| **Quantidade** | *número, opcional* | Obrigatória, salvo em `revalidar`. Um lote pode ter mais de uma decisão. |
| **ID_Produto_Servico_Destino** | *referência (Cad_Produto_Servico), opcional* | O produto que vai nascer. Obrigatório em `reprocessar` e em `vender_como_outro`. Pode ser o mesmo produto. |
| **ID_Uso_Vencido** | *referência (Cad_Produto_Uso_Vencido), opcional* | A regra que estava valendo. Vazio: não havia regra, e a pessoa assumiu a decisão. |
| **Nova_Data_Validade** | *data, opcional* | Só em `revalidar`. A data original do lote não é apagada (VC5). |
| **Data_Limite_Uso** | *data, opcional* | Até quando a decisão vale. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O laudo ou o parecer. |
| **Justificativa** | *texto (500)* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem pediu. Em geral, a produção. |
| **Data_Hora** | *data/hora* | Quando pediu. |
| **ID_Usuario_Aprovacao** | *referência (Cad_Usuario), opcional* | Quem aprovou ou recusou. Em geral, a qualidade. |
| **Data_Hora_Aprovacao** | *data/hora, opcional* | --- |
| **Status** | *enumeração {solicitada, ativa, recusada, concluida, cancelada}* | Só `ativa` e `concluida` valem. `solicitada` espera a aprovação (VC10). |

25.1. Regras VC1 a VC10

| **Nº** | **Regra** |
|---|---|
| **VC1** | **Vencido** é conta, e não campo: a validade do lote é antes de hoje. Vale a validade nova quando o lote foi revalidado. O vencido sai do disponível e **aparece em coluna própria**, com o que já tem decisão e o que falta decidir |
| **VC2** | **Ninguém é obrigado a baixar.** O lote vencido fica no estoque, com o seu custo, até alguém decidir. O ERP mostra e avisa, e não decide |
| **VC3** | **A tela da decisão** mostra os dias de vencido, os ensaios do lote, para que produtos pode ir, para quais é proibido e o motivo. A regra com destino vence a regra sem destino. A **proibida** trava. **Sem regra**, só decide quem tem a permissão, com justificativa |
| **VC4** | **Usar na produção.** A ordem só reserva e consome lote vencido com decisão ativa de `reprocessar` para o produto dela, dentro da quantidade e do prazo. Essa reserva não desconta do disponível bom |
| **VC5** | **Revalidar** pede laudo feito depois do vencimento, ou reteste previsto pelo fabricante. O que a norma do setor não deixa revalidar fica proibido em `Cad_Produto_Uso_Vencido` |
| **VC6** | **O produto novo tem o seu próprio lote e a sua própria validade**, vinda da fórmula dele. A origem fica em `Mov_Ordem_Producao_Consumo_Lote`, e o recall encontra os dois lados. Completa a LQ5, que vale só para mistura do mesmo produto |
| **VC7** | **Venda.** O lote vencido não sai com o código original. Para vender como outra coisa, troca de código antes (`Mov_Estoque_Reclassificacao`, motivo `deterioracao`) |
| **VC8** | **Compra e expedição.** O vencido não conta como estoque na sugestão, e o painel não manda separar. As duas telas mostram ao lado quanto há de vencido |
| **VC9** | **Imposto.** Quem descarta estorna o crédito: ICMS pela regra do Estado, e CBS e IBS. Quem reaproveita numa saída tributada não teve perda (leitura, a confirmar) |
| **VC10** | **Quem decide.** A produção pede e a qualidade aprova, e as duas são pessoas diferentes. A permissão é por perfil, e cada empresa muda. Com o parâmetro `vencido_exige_aprovacao` em falso, o pedido já nasce `ativa` |

26\. Anexo --- Documento 421: transferência entre filiais e remessa com volta (revisão 117)


Mov_Transferencia_Filial

A mercadoria que vai de uma filial para outra da mesma empresa.

*Vigência: não.*

*Único: (ID_Filial_Origem, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Transferencia** | *identificador* | --- |
| **Numero** | *código (20)* | --- |
| **ID_Filial_Origem** | *referência (Cad_Filial)* | --- |
| **ID_Filial_Destino** | *referência (Cad_Filial)* | Da mesma empresa. Entre empresas diferentes é venda. |
| **ID_Local_Origem** | *referência (Cad_Local_Estoque)* | --- |
| **ID_Local_Destino** | *referência (Cad_Local_Estoque)* | --- |
| **Data** | *data* | --- |
| **Regime_Icms** | *enumeração {transfere_credito, equiparada, sem_icms}* | Vem da opção do ano (TF3). |
| **ID_Nota_Fiscal_Saida** | *referência (Mov_Nota_Fiscal_Saida), opcional* | --- |
| **ID_Nota_Fiscal_Entrada** | *referência (Mov_Nota_Fiscal_Entrada), opcional* | A mesma nota, na filial que recebe. |
| **ID_Estoque_Sugestao** | *referência (Mov_Estoque_Sugestao), opcional* | Quando nasceu da sugestão. |
| **Situacao** | *enumeração {rascunho, reservada, em_transito, recebida, recebida_com_diferenca, cancelada}* | --- |
| **Motivo_Diferenca** | *texto (300), opcional* | O que explica a falta ou a sobra na chegada. Preenchido, o aviso TF03 some. |

Mov_Transferencia_Filial_Item

Cada produto da transferência.

*Vigência: não.*

*Único: (ID_Transferencia, ID_Produto_Servico, ID_Lote).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Transferencia_Item** | *identificador* | --- |
| **ID_Transferencia** | *referência (Mov_Transferencia_Filial)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **Quantidade** | *número* | --- |
| **Quantidade_Recebida** | *número, opcional* | --- |
| **Valor_Custo** | *número* | O custo sai de uma filial e entra na outra igual. Não há lucro. |
| **Base_Icms** | *número, opcional* | Custo médio, ou custo de produção (Convênio ICMS 109/24, cláusula quarta). |
| **Aliquota_Interestadual** | *número, opcional* | --- |
| **Icms_Anterior** | *número, opcional* | O crédito que a origem tomou nestas unidades. |
| **Icms_Transferido** | *número, opcional* | O menor entre o anterior e o teto (TF4). |
| **ID_Movimento_Item_Saida** | *referência (Mov_Estoque_Movimento_Item), opcional* | --- |
| **ID_Movimento_Item_Entrada** | *referência (Mov_Estoque_Movimento_Item), opcional* | --- |

Cad_Transferencia_Icms_Opcao

A escolha do ano: transferir o crédito, ou tratar a transferência como operação tributada.

*Vigência: não.*

*Único: (ID_Empresa, Ano, ID_Estado).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Transferencia_Opcao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Ano** | *número* | --- |
| **ID_Estado** | *referência (Cad_Estado)* | Onde foi registrada. A escolha é a mesma em todo o país, e cada Estado tem o seu lugar de registro. |
| **Opcao** | *enumeração {transfere_credito, equiparada}* | --- |
| **Data_Registro** | *data, opcional* | Até 31 de dezembro do ano anterior. |
| **Protocolo** | *código (50), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Cad_Remessa_Prazo

Em quantos dias tem de voltar o que saiu sem venda. Cada Estado tem o seu.

*Vigência: sim.*

*Único: (ID_Empresa, ID_Estado, Motivo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Remessa_Prazo** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | Vazia: vale para todas. |
| **ID_Estado** | *referência (Cad_Estado), opcional* | --- |
| **Motivo** | *enumeração {conserto, demonstracao, mostruario, exposicao, comodato, locacao, armazenagem, molde, teste, outro}* | A industrialização fica em `Cad_Icms_Industrializacao_Prazo`. |
| **Dias** | *número, opcional* | Vazio: o Estado não fixa prazo. |
| **Dias_Prorrogacao** | *número, opcional* | --- |
| **Numero_Prorrogacoes** | *número, opcional* | --- |
| **Consequencia** | *texto (300), opcional* | O que a norma diz para quem passa do prazo. |
| **Fundamento** | *texto (300)* | --- |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Remessa_Retorno

O que saiu e tem de voltar, ou o que recebemos e temos de devolver.

*Vigência: não.*

*Único: (ID_Filial, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Remessa_Retorno** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Numero** | *código (20)* | --- |
| **Sentido** | *enumeração {enviado, recebido}* | --- |
| **Motivo** | *enumeração {industrializacao, conserto, demonstracao, mostruario, exposicao, comodato, locacao, armazenagem, molde, teste, outro}* | A consignação tem controle próprio (CG15). |
| **ID_Participante** | *referência (Cad_Participante)* | Com quem está, ou de quem é. |
| **ID_Nota_Item_Saida** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | --- |
| **ID_Nota_Item_Entrada** | *referência (Mov_Nota_Fiscal_Entrada_Item), opcional* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado), opcional* | Quando é um bem da empresa. |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **Quantidade** | *número* | --- |
| **Data_Saida** | *data* | --- |
| **ID_Remessa_Prazo** | *referência (Cad_Remessa_Prazo), opcional* | --- |
| **ID_Industrializacao_Prazo** | *referência (Cad_Icms_Industrializacao_Prazo), opcional* | Só em `industrializacao`. A facção segue em `Mov_Faccao_Acerto`. |
| **Data_Limite** | *data, opcional* | A partir daqui o Estado pode cobrar o imposto da saída. |
| **Situacao** | *enumeração {aberta, parcial, encerrada, vencida}* | --- |

Mov_Remessa_Retorno_Baixa

Cada volta, ou outro fim: venda, perda, prorrogação.

*Vigência: não.*

*Único: (ID_Remessa_Retorno, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Remessa_Baixa** | *identificador* | --- |
| **ID_Remessa_Retorno** | *referência (Mov_Remessa_Retorno)* | --- |
| **Sequencia** | *número* | --- |
| **Tipo** | *enumeração {retorno, venda, perda, prorrogacao}* | --- |
| **Data** | *data* | --- |
| **Quantidade** | *número, opcional* | --- |
| **Nova_Data_Limite** | *data, opcional* | Só na prorrogação. |
| **ID_Nota_Item_Saida** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | --- |
| **ID_Nota_Item_Entrada** | *referência (Mov_Nota_Fiscal_Entrada_Item), opcional* | --- |

26.1. Regras TF1 a TF7 e RM1 a RM4

| **Nº** | **Regra** |
|---|---|
| **TF1** | Entre filiais da mesma empresa, a transferência sai com nota, passa pelo **painel da expedição** e fica **em trânsito** até alguém contar na chegada. Diferença gera aviso até alguém escrever o motivo, e não acerta sozinha |
| **TF2** | Em trânsito, a mercadoria não está no disponível de ninguém. Na sugestão de compra do destino, ela já conta como a receber |
| **TF3** | **ICMS:** não há imposto na transferência (LC 87, art. 12, § 4º). A empresa manda o crédito junto, ou escolhe tratar como operação tributada. A escolha vale o ano inteiro, no país todo, e se registra até 31 de dezembro do ano anterior |
| **TF4** | Entre Estados, o crédito que vai é o **menor** entre o que a origem tomou e a alíquota interestadual sobre o valor (4% quando a origem da mercadoria é 1, 2, 3 ou 8; revisão 118, FI13), com o imposto dentro dele. O resto fica na origem. Dentro do Estado, vale a regra dele |
| **TF5** | **CBS e IBS:** não incidem entre estabelecimentos do mesmo contribuinte, com nota emitida (LC 214, art. 6º, II) |
| **TF6** | O custo sai de uma filial e entra na outra igual, sem lucro |
| **TF7** | Entre empresas diferentes do grupo, é venda |
| **RM1** | Toda nota com CFOP de remessa (`Indicador_Remessa`) abre um controle com prazo. A de retorno fecha |
| **RM2** | O ERP avisa antes do prazo. Vencido, mostra o imposto que pode ser cobrado e não emite nada sozinho |
| **RM3** | O que está com outros continua no nosso estoque e fora do disponível. O que é de outros não entra no valor |
| **RM4** | Estado sem linha cadastrada: o ERP avisa. Não supõe o de outro. Linha com o prazo vazio quer dizer que o Estado não fixa prazo |

27\. Anexo --- Documento 425: qualidade (revisão 119)


Cad_Inspecao_Plano

Quanto olhar de cada lote. Vale a linha mais específica: produto com fornecedor, produto, fornecedor, geral.

*Vigência: sim.*

*Único: (ID_Empresa, Momento, ID_Produto_Servico, ID_Participante, ID_Fase, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inspecao_Plano** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | Vazio: vale para todas. A linha da empresa manda. |
| **Momento** | *enumeração {entrada, producao, saida, devolucao}* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O fornecedor, na entrada; o cliente, na saída. |
| **ID_Fase** | *referência (Cad_Estrutura_Producao_Fase), opcional* | Só em `producao`. |
| **Tipo** | *enumeração {total, amostra, isento}* | --- |
| **Lotes_Aprovados_Para_Isentar** | *inteiro, opcional* | Depois de tantos seguidos sem defeito, o lote passa sem inspeção. Um reprovado volta ao começo. Vazio: nunca isenta (QL3). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Inspecao_Plano_Faixa

A amostra de cada tamanho de lote.

*Vigência: não.*

*Único: (ID_Inspecao_Plano, Quantidade_De).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inspecao_Plano_Faixa** | *identificador* | --- |
| **ID_Inspecao_Plano** | *referência (Cad_Inspecao_Plano)* | --- |
| **Quantidade_De** | *número* | --- |
| **Quantidade_Ate** | *número, opcional* | Vazio: sem fim. |
| **Amostra** | *número* | Quantas peças olhar. |
| **Aceita** | *inteiro* | Até quantas ruins o lote passa. |

Mov_Inspecao

Uma inspeção: na chegada, na produção, na saída ou na devolução.

*Vigência: não.*

*Único: (ID_Filial, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inspecao_Qualidade** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Numero** | *código (20)* | De `Cad_Numerador`. |
| **Momento** | *enumeração {entrada, producao, saida, devolucao, reverificacao}* | --- |
| **ID_Nota_Fiscal_Entrada_Item** | *referência (Mov_Nota_Fiscal_Entrada_Item), opcional* | Só uma das origens é preenchida. |
| **ID_Recebimento_Fisico** | *referência (Mov_Recebimento_Fisico), opcional* | Quando a mercadoria chega antes da nota. |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | --- |
| **ID_Expedicao_Saida_Item** | *referência (Mov_Expedicao_Saida_Item), opcional* | --- |
| **ID_Devolucao_Venda_Item** | *referência (Mov_Devolucao_Venda_Item), opcional* | --- |
| **ID_Nao_Conformidade_Destino** | *referência (Mov_Nao_Conformidade_Destino), opcional* | Só em `reverificacao`: o retrabalho conferido de novo. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque), opcional* | Onde a mercadoria espera. Enquanto `pendente`, não está disponível (QL2). |
| **ID_Inspecao_Plano** | *referência (Cad_Inspecao_Plano), opcional* | --- |
| **Quantidade_Lote** | *número* | --- |
| **Quantidade_Amostra** | *número* | A do plano, copiada. |
| **Aceita** | *inteiro* | A do plano, copiada. |
| **Quantidade_Ruim** | *número, opcional* | --- |
| **Resultado** | *enumeração {pendente, aprovada, reprovada, isenta, cancelada}* | --- |
| **Data_Hora_Abertura** | *data/hora* | --- |
| **Data_Hora_Resultado** | *data/hora, opcional* | --- |
| **ID_Participante_Inspetor** | *referência (Cad_Participante), opcional* | --- |
| **Observacao** | *texto (500), opcional* | --- |

Mov_Inspecao_Medida

O que se mediu em cada peça da amostra.

*Vigência: não.*

*Único: (ID_Inspecao_Qualidade, Numero_Peca, ID_Produto_Especificacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inspecao_Medida** | *identificador* | --- |
| **ID_Inspecao_Qualidade** | *referência (Mov_Inspecao)* | --- |
| **Numero_Peca** | *inteiro* | --- |
| **ID_Produto_Especificacao** | *referência (Cad_Produto_Especificacao)* | --- |
| **Valor_Medido** | *número, opcional* | --- |
| **Resultado_Texto** | *texto (200), opcional* | Quando não é número. |
| **Aprovado** | *booleano* | --- |
| **ID_Instrumento** | *referência (Cad_Instrumento_Medicao), opcional* | --- |

Mov_Nao_Conformidade

Um problema achado num produto, de qualquer origem. É uma folha só para a empresa inteira.

*Vigência: não.*

*Único: (ID_Filial, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Nao_Conformidade** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Numero** | *código (20)* | De `Cad_Numerador`. |
| **Data_Hora_Abertura** | *data/hora* | --- |
| **ID_Usuario_Abertura** | *referência (Cad_Usuario)* | --- |
| **Origem** | *enumeração {entrada, producao, saida, devolucao, garantia, analise_lote, estoque, instrumento}* | --- |
| **ID_Inspecao_Qualidade** | *referência (Mov_Inspecao), opcional* | Quando nasceu de uma inspeção. |
| **ID_Nota_Fiscal_Entrada_Item** | *referência (Mov_Nota_Fiscal_Entrada_Item), opcional* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao), opcional* | --- |
| **ID_Nota_Fiscal_Saida_Item** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | --- |
| **ID_Devolucao_Venda_Item** | *referência (Mov_Devolucao_Venda_Item), opcional* | --- |
| **ID_OS** | *referência (Mov_Ordem_Servico), opcional* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque), opcional* | Onde está separada. Vazio: já está com o cliente. |
| **Quantidade** | *número* | --- |
| **ID_Defeito** | *referência (Cad_Classe_Sistema, domínio = defeito_qualidade)* | --- |
| **Descricao** | *texto (1000)* | --- |
| **Gravidade** | *enumeração {critica, maior, menor}* | --- |
| **Responsavel** | *enumeração {fornecedor, producao, projeto, transporte, cliente, nao_definido}* | De quem é a causa. Só `fornecedor` entra na nota dele (QL15). |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O fornecedor ou o cliente envolvido. |
| **Data_Aviso_Participante** | *data, opcional* | Quando ele foi avisado. |
| **Motivo_Sem_Acao** | *texto (500), opcional* | Obrigatório para fechar sem ação corretiva (QL9). |
| **Custo** | *número (15,2), opcional* | Refugo, retrabalho e frete, somados pelo ERP. |
| **Status** | *enumeração {aberta, decidida, fechada, cancelada}* | --- |
| **Data_Hora_Fechamento** | *data/hora, opcional* | --- |
| **ID_Usuario_Fechamento** | *referência (Cad_Usuario), opcional* | --- |

Mov_Nao_Conformidade_Destino

O que se fez com cada parte da quantidade.

*Vigência: não.*

*Único: (ID_Nao_Conformidade, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Nao_Conformidade_Destino** | *identificador* | --- |
| **ID_Nao_Conformidade** | *referência (Mov_Nao_Conformidade)* | --- |
| **Sequencia** | *inteiro* | --- |
| **Quantidade** | *número* | --- |
| **Destino** | *enumeração {retrabalho, concessao, reclassificacao, devolucao_fornecedor, refugo, liberada}* | `liberada`: a conferência mostrou que estava boa. |
| **ID_Concessao** | *referência (Mov_Concessao), opcional* | Só em `concessao`. |
| **ID_Producao_Reprocesso** | *referência (Mov_Producao_Reprocesso), opcional* | Só em `retrabalho`. |
| **ID_Devolucao** | *referência (Mov_Devolucao_Compra), opcional* | Só em `devolucao_fornecedor`. |
| **ID_Produto_Servico_Novo** | *referência (Cad_Produto_Servico), opcional* | Só em `reclassificacao`: a segunda linha. |
| **ID_Movimento_Estoque_Item** | *referência (Mov_Estoque_Movimento_Item), opcional* | A baixa do refugo. |
| **Data_Hora_Decisao** | *data/hora* | --- |
| **ID_Usuario_Decisao** | *referência (Cad_Usuario)* | --- |
| **Data_Hora_Conclusao** | *data/hora, opcional* | No retrabalho, só depois da nova conferência (QL7). |

Mov_Concessao

Licença para usar ou vender algo fora do especificado, por quantidade ou por prazo.

*Vigência: não.*

*Único: (ID_Empresa, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Concessao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Numero** | *código (20)* | De `Cad_Numerador`. |
| **Quem_Pede** | *enumeração {interna, fornecedor, para_cliente}* | `para_cliente`: nós pedimos, e ele autoriza. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | --- |
| **Desvio** | *texto (1000)* | O que está fora. |
| **Quantidade_Maxima** | *número, opcional* | Vazio: só o prazo limita. |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data* | --- |
| **Status** | *enumeração {pedida, aprovada, negada, encerrada}* | --- |
| **ID_Usuario_Aprovacao** | *referência (Cad_Usuario), opcional* | --- |
| **Data_Hora_Aprovacao** | *data/hora, opcional* | --- |
| **Exige_Cliente** | *booleano* | Se o cliente também precisa autorizar. |
| **Data_Aprovacao_Cliente** | *data, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Cad_Qualidade_Prazo

Quantos dias cada etapa tem. O cliente ou o fornecedor pode ter prazo próprio.

*Vigência: sim.*

*Único: (ID_Empresa, ID_Participante, Gravidade, Etapa, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Qualidade_Prazo** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | Vazio: vale para todas. A linha da empresa manda. |
| **ID_Participante** | *referência (Cad_Participante), opcional* | Vazio: o prazo da casa. |
| **Gravidade** | *enumeração {critica, maior, menor}, opcional* | Vazio: todas. |
| **Etapa** | *enumeração {contencao, causa, plano, implantacao, eficacia}* | --- |
| **Dias** | *inteiro* | --- |
| **Conta** | *enumeração {corridos, uteis}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Acao_Corretiva

O trabalho para o problema não voltar. Serve a uma ou a várias não conformidades.

*Vigência: não.*

*Único: (ID_Empresa, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Acao_Corretiva** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Numero** | *código (20)* | De `Cad_Numerador`. |
| **ID_Participante** | *referência (Cad_Participante), opcional* | Quando quem responde é o fornecedor, ou quem cobra é o cliente. |
| **Titulo** | *texto (200)* | --- |
| **ID_Usuario_Responsavel** | *referência (Cad_Usuario)* | --- |
| **Data_Abertura** | *data* | --- |
| **Causa_Raiz** | *texto (2000), opcional* | --- |
| **Alcanca_Outros** | *booleano, opcional* | Se o mesmo pode estar em outros produtos ou lotes. |
| **Eficaz** | *booleano, opcional* | Vazio: ainda não conferida. |
| **ID_Acao_Anterior** | *referência (Mov_Acao_Corretiva), opcional* | Quando a primeira não resolveu. |
| **Status** | *enumeração {aberta, concluida, cancelada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Acao_Corretiva_Etapa

As etapas, com prazo e responsável.

*Vigência: não.*

*Único: (ID_Acao_Corretiva, Etapa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Acao_Corretiva_Etapa** | *identificador* | --- |
| **ID_Acao_Corretiva** | *referência (Mov_Acao_Corretiva)* | --- |
| **Etapa** | *enumeração {contencao, causa, plano, implantacao, eficacia}* | --- |
| **Descricao** | *texto (2000), opcional* | --- |
| **ID_Usuario_Responsavel** | *referência (Cad_Usuario), opcional* | --- |
| **Data_Limite** | *data* | --- |
| **Data_Conclusao** | *data, opcional* | --- |

Mov_Acao_Corretiva_Nao_Conformidade

Que não conformidades a ação trata.

*Vigência: não.*

*Único: (ID_Acao_Corretiva, ID_Nao_Conformidade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Acao_Corretiva_Nc** | *identificador* | --- |
| **ID_Acao_Corretiva** | *referência (Mov_Acao_Corretiva)* | --- |
| **ID_Nao_Conformidade** | *referência (Mov_Nao_Conformidade)* | --- |

Cad_Instrumento_Medicao

Paquímetro, balança, termômetro: tudo que mede e decide se o produto está bom.

*Vigência: não.*

*Único: (ID_Empresa, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Instrumento** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Codigo** | *código (30)* | --- |
| **Descricao** | *texto (150)* | --- |
| **ID_Filial** | *referência (Cad_Filial), opcional* | --- |
| **Numero_Serie** | *código (50), opcional* | --- |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida), opcional* | --- |
| **Dias_Entre_Calibracoes** | *inteiro, opcional* | Vazio: a validade vem do certificado. |
| **Usado_Em_Venda** | *booleano* | Balança que pesa para vender passa também pela verificação do Inmetro (QL13). |
| **ID_Ativo_Imobilizado** | *referência (Cad_Ativo_Imobilizado), opcional* | --- |
| **Status** | *enumeração {em_uso, fora_de_uso, baixado}* | --- |

Mov_Instrumento_Calibracao

Cada calibração ou verificação, com o resultado.

*Vigência: não.*

*Único: (ID_Instrumento, Tipo, Data).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Instrumento_Calibracao** | *identificador* | --- |
| **ID_Instrumento** | *referência (Cad_Instrumento_Medicao)* | --- |
| **Tipo** | *enumeração {calibracao, verificacao_inmetro, conferencia_interna}* | --- |
| **Data** | *data* | --- |
| **Data_Validade** | *data* | --- |
| **Dentro** | *booleano* | Falso: o que ele mediu desde a última boa entra na lista de suspeitos (QL14). |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O laboratório ou o órgão. |
| **Numero_Certificado** | *código (50), opcional* | --- |
| **Erro_Encontrado** | *número, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

27.1. Regras QL1 a QL21

| **Nº** | **Regra** |
|---|---|
| **QL1** | A **não conformidade** vale para toda empresa, porque é ela que tira do disponível a quantidade certa. Planos, ação corretiva, nota do fornecedor e instrumentos nascem **desligados**: módulo `qualidade`, por empresa |
| **QL2** | **Inspeção:** produto com `Requer_Inspecao` abre uma inspeção `pendente` na chegada, e a quantidade **não está disponível** até o resultado. Na saída, vale `Requer_Inspecao_Saida`. As inspeções simples de compra e de expedição continuam; com plano, elas copiam o resultado |
| **QL3** | **Quanto olhar** sai do plano: tudo, amostra ou nada. Lote maior que as faixas cadastradas: olha tudo. Depois de tantos lotes bons seguidos, o fornecedor pode ficar isento; um reprovado volta ao começo. Característica crítica nunca fica isenta |
| **QL4** | O lote passa se as peças ruins não passam do número aceito. Uma característica **crítica** ruim reprova o lote inteiro |
| **QL5** | Reprovou, o ERP abre a não conformidade e **separa a quantidade**. Cada não conformidade conta à parte no estoque |
| **QL6** | Toda a quantidade precisa de destino: retrabalho, concessão, segunda linha, volta ao fornecedor, refugo ou liberada. Pode dividir. A soma não passa da quantidade |
| **QL7** | **Retrabalho só volta** ao disponível depois de conferido de novo. O custo e o Bloco K seguem o reprocesso que já existe |
| **QL8** | **Concessão** tem quem autorizou, prazo e, se quiser, quantidade. Vencida ou esgotada, não vale mais. Se o cliente exige, ele também autoriza. Exigência de lei ou de segurança não se dispensa por concessão |
| **QL9** | Nem todo problema pede ação corretiva, mas a pessoa **escreve por quê**. O mesmo defeito repetido faz o ERP sugerir uma |
| **QL10** | **Ação corretiva** tem cinco etapas: conter, achar a causa, planejar, implantar e conferir. Os prazos são cadastrados, por gravidade, e cada cliente ou fornecedor pode ter os seus |
| **QL11** | A ação só fecha depois de **conferir que resolveu**. Se não resolveu, abre outra, ligada à primeira |
| **QL12** | Quem fecha a não conformidade crítica não é quem a abriu |
| **QL13** | **Instrumento** tem calibração com validade. Balança que pesa para vender tem também a verificação do Inmetro. Vencido, o ERP avisa, pede justificativa ou impede, por parâmetro |
| **QL14** | Instrumento achado **fora**: o ERP lista tudo o que ele mediu desde a última calibração boa, com o lote e a venda, para alguém decidir |
| **QL15** | **Nota do fornecedor**, por mês, sobre os últimos meses: peças ruins por milhão, entrega no prazo, quantidade certa e resposta no prazo. Critério sem movimento sai da conta, e os outros crescem na proporção. Sem movimento nenhum, não há nota. Só conta contra ele o que é causa dele |
| **QL16** | A classe que sai da nota muda a compra: livre, avisa, pede justificativa ou não sugere. **Ninguém é bloqueado sozinho:** a pessoa pode comprar, com justificativa |
| **QL17** | **Homologação** por produto ou geral. A sugestão usa o fornecedor da política de reposição. Se ele está suspenso, ou a classe dele é `nao_sugere`, passa ao homologado do produto com a melhor nota, ou diz que não há |
| **QL18** | A quantidade reprovada na chegada **volta a ser necessidade** na sugestão de compra, até o destino mostrar que ela volta ao estoque |
| **QL19** | No **painel da expedição**, a entrega que espera inspeção aparece com o motivo. Lote com não conformidade ainda sem destino não é oferecido para separar |
| **QL20** | Problema achado depois da venda: o ERP mostra os clientes que receberam o mesmo lote. Se há risco à segurança, sugere abrir o recall, que já existe |
| **QL21** | O retrabalho e o refugo causados pelo fornecedor podem virar **cobrança** dele, em `Mov_Garantia_Reembolso`. O ERP soma o custo, e uma pessoa aprova antes de mandar |
