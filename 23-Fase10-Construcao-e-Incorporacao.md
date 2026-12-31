# Fase 10 --- Construção e Incorporação --- Documento 23

*Mlegate · ERP · Dicionário de dados*

*Revisão 1 --- consolidação da revisão 110 do dicionário (documento 393): **módulo novo**, com 48 entidades: orçamento e controle da obra, venda de unidades e lotes, receita pelo avanço, patrimônio de afetação, Sero, segurança do canteiro e assistência depois da entrega. Regras **OB1 a OB51**.*

*Só se instala em construtora, incorporadora e loteadora. Os impostos do ramo (RET, redutores, NF-e ABI, DIMOB, DOI) e o CNO continuam no arquivo 10. O contrato e a medição continuam no arquivo 12.*

1\. Orçamento da obra

Cad_Tabela_Preco_Obra

Uma tabela de preços de um mês, um Estado e um regime. O Sinapi entra por importação da planilha da Caixa (Q392-4).

*Vigência: não.*

*Único: (Fonte, ID_Empresa, ID_Estado, Competencia, Regime).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tabela_Preco_Obra** | *identificador* | --- |
| **Fonte** | *enumeração {sinapi, sicro, estadual, propria, outra}* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | Só na tabela própria. |
| **ID_Estado** | *referência (Cad_Estado), opcional* | --- |
| **Competencia** | *competência* | --- |
| **Regime** | *enumeração {sem_desoneracao, com_desoneracao, sem_encargos}* | Se o preço inclui os encargos da folha, e quais. |
| **Data_Importacao** | *data, opcional* | --- |
| **Observacao** | *texto (500), opcional* | --- |

Cad_Insumo_Obra

O material, a mão de obra, o equipamento ou o serviço que entra no preço.

*Vigência: não.*

*Único: (Fonte, ID_Empresa, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Insumo_Obra** | *identificador* | --- |
| **Fonte** | *enumeração {sinapi, sicro, estadual, propria, outra}* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | --- |
| **Codigo** | *código (30)* | --- |
| **Descricao** | *texto (500)* | --- |
| **Tipo** | *enumeração {material, mao_obra, equipamento, servico}* | --- |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | O item que a empresa compra. Liga o orçamento a compras e estoque. |

Cad_Composicao_Obra

A receita de um serviço: quanto de cada insumo para fazer uma unidade.

*Vigência: sim.*

*Único: (Fonte, ID_Empresa, Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Composicao_Obra** | *identificador* | --- |
| **Fonte** | *enumeração {sinapi, sicro, estadual, propria, outra}* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | --- |
| **Codigo** | *código (30)* | --- |
| **Descricao** | *texto (1000)* | --- |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Composicao_Obra_Item

Cada insumo, ou outra composição, dentro dela.

*Vigência: não.*

*Único: (ID_Composicao_Obra, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Composicao_Item** | *identificador* | --- |
| **ID_Composicao_Obra** | *referência (Cad_Composicao_Obra)* | --- |
| **Ordem** | *número* | --- |
| **ID_Insumo_Obra** | *referência (Cad_Insumo_Obra), opcional* | Um dos dois é obrigatório. |
| **ID_Composicao_Filha** | *referência (Cad_Composicao_Obra), opcional* | Não pode formar círculo. |
| **Coeficiente** | *número (19,8)* | --- |

Cad_Preco_Obra

O preço de um insumo ou de uma composição numa tabela.

*Vigência: não.*

*Único: (ID_Tabela_Preco_Obra, ID_Insumo_Obra, ID_Composicao_Obra).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Preco_Obra** | *identificador* | --- |
| **ID_Tabela_Preco_Obra** | *referência (Cad_Tabela_Preco_Obra)* | --- |
| **ID_Insumo_Obra** | *referência (Cad_Insumo_Obra), opcional* | --- |
| **ID_Composicao_Obra** | *referência (Cad_Composicao_Obra), opcional* | --- |
| **Preco** | *número (21,10), opcional* | Vazio quando a fonte publica sem preço. Vazio não é zero. |

Cad_Bdi

O que se soma ao custo para chegar ao preço: administração, seguro, risco, lucro e tributos.

*Vigência: sim.*

*Único: (ID_Empresa, Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Bdi** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Codigo** | *código (30)* | --- |
| **Administracao_Central** | *número* | Percentual. |
| **Seguro_Garantia** | *número* | --- |
| **Risco** | *número* | --- |
| **Despesa_Financeira** | *número* | --- |
| **Lucro** | *número* | --- |
| **Tributos** | *número* | Os que incidem sobre a receita. |
| **Percentual_Bdi** | *número* | Calculado (OB4). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Obra_Orcamento

Uma versão do orçamento. Versão aprovada não muda: a revisão é versão nova.

*Vigência: não.*

*Único: (ID_Obra, Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Obra_Orcamento** | *identificador* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Versao** | *número* | --- |
| **Tipo** | *enumeração {estimativa, proposta, executivo, revisao}* | --- |
| **Data_Base** | *data* | --- |
| **ID_Tabela_Preco_Obra** | *referência (Cad_Tabela_Preco_Obra), opcional* | --- |
| **ID_Bdi** | *referência (Cad_Bdi), opcional* | --- |
| **Valor_Terreno** | *número* | Zero na obra de cliente. Entra no avanço da incorporação. |
| **Valor_Custo** | *número* | Sem terreno e sem juros. |
| **Valor_Venda** | *número, opcional* | Com o BDI. |
| **Motivo** | *texto (1000), opcional* | Obrigatório na revisão. |
| **Situacao** | *enumeração {rascunho, em_aprovacao, aprovado, substituido}* | --- |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | --- |

Mov_Obra_Orcamento_Etapa

As etapas da obra, em árvore: fundação, estrutura, alvenaria.

*Vigência: não.*

*Único: (ID_Obra_Orcamento, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Orcamento_Etapa** | *identificador* | --- |
| **ID_Obra_Orcamento** | *referência (Mov_Obra_Orcamento)* | --- |
| **Codigo** | *código (30)* | 1, 1.1, 1.1.2. |
| **Nome** | *texto (200)* | --- |
| **ID_Etapa_Pai** | *referência (Mov_Obra_Orcamento_Etapa), opcional* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | A fase do cronograma do projeto. |
| **Peso_Fisico** | *número, opcional* | Quanto a etapa vale no avanço físico. A soma é 100. |

Mov_Obra_Orcamento_Item

Cada serviço orçado.

*Vigência: não.*

*Único: (ID_Orcamento_Etapa, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Orcamento_Item** | *identificador* | --- |
| **ID_Orcamento_Etapa** | *referência (Mov_Obra_Orcamento_Etapa)* | --- |
| **Numero_Item** | *número* | --- |
| **ID_Composicao_Obra** | *referência (Cad_Composicao_Obra), opcional* | --- |
| **ID_Insumo_Obra** | *referência (Cad_Insumo_Obra), opcional* | --- |
| **Descricao** | *texto (500)* | --- |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | --- |
| **Quantidade** | *número* | --- |
| **Custo_Unitario** | *número (21,10)* | Copiado na data-base. |
| **Valor_Custo** | *número* | --- |
| **Valor_Venda** | *número, opcional* | --- |

2\. A obra no dia a dia

Mov_Obra_Medicao_Vinculo

Liga o item medido do empreiteiro, ou para o cliente, à etapa do orçamento.

*Vigência: não.*

*Único: (ID_Item_Medicao, ID_Orcamento_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Medicao_Vinculo** | *identificador* | --- |
| **ID_Item_Medicao** | *referência (Mov_Gestao_Contrato_Medicao_Item)* | --- |
| **ID_Orcamento_Item** | *referência (Mov_Obra_Orcamento_Item)* | --- |
| **Quantidade** | *número* | --- |
| **Valor** | *número* | --- |

Mov_Obra_Custo_Etapa

O orçado contra o gasto, por etapa, no fim do mês.

*Vigência: não.*

*Único: (ID_Orcamento_Etapa, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Custo_Etapa** | *identificador* | --- |
| **ID_Orcamento_Etapa** | *referência (Mov_Obra_Orcamento_Etapa)* | --- |
| **Competencia** | *competência* | --- |
| **Valor_Orcado** | *número* | --- |
| **Valor_Comprometido** | *número* | Pedido e contrato assinados, ainda não medidos nem recebidos. |
| **Valor_Realizado** | *número* | O que já entrou no custo. |
| **Valor_A_Gastar** | *número* | A estimativa do que falta contratar. Informada pelo engenheiro. |
| **Previsao_Final** | *número* | Realizado, comprometido e a gastar. |
| **Percentual_Fisico** | *número* | --- |
| **Desvio** | *número* | Previsão final menos o orçado. |

Mov_Obra_Apropriacao

De onde veio cada valor da etapa: o pedido, a nota, a saída do estoque, a medição, as horas.

*Vigência: não.*

*Único: (ID_Obra_Apropriacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Obra_Apropriacao** | *identificador* | --- |
| **ID_Orcamento_Etapa** | *referência (Mov_Obra_Orcamento_Etapa)* | --- |
| **Data_Apropriacao** | *data* | --- |
| **Natureza** | *enumeração {comprometido, baixa_comprometido, realizado}* | --- |
| **Origem** | *enumeração {pedido, nota_entrada, saida_estoque, medicao, horas, equipamento, folha, lancamento}* | --- |
| **ID_Item_Pedido** | *referência (Mov_Pedido_Item), opcional* | Só a referência da origem é preenchida. |
| **ID_Item_Nota_Entrada** | *referência (Mov_Nota_Fiscal_Entrada_Item), opcional* | --- |
| **ID_Item_Movimento_Estoque** | *referência (Mov_Estoque_Movimento_Item), opcional* | --- |
| **ID_Medicao_Vinculo** | *referência (Mov_Obra_Medicao_Vinculo), opcional* | --- |
| **ID_Apontamento** | *referência (Mov_Apontamento_Tempo), opcional* | --- |
| **ID_Equipamento_Uso** | *referência (Mov_Equipamento_Obra_Uso), opcional* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |
| **Quantidade** | *número, opcional* | --- |
| **Valor** | *número* | --- |

Mov_Obra_Diario

O diário da obra.

*Vigência: não.*

*Único: (ID_Obra, Data_Diario).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Obra_Diario** | *identificador* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Data_Diario** | *data* | --- |
| **Clima_Manha** | *enumeração {bom, nublado, chuva, impraticavel}, opcional* | --- |
| **Clima_Tarde** | *enumeração {bom, nublado, chuva, impraticavel}, opcional* | --- |
| **Atividades** | *texto* | --- |
| **ID_Participante_Responsavel** | *referência (Cad_Participante)* | O engenheiro ou o mestre. |
| **Data_Hora_Assinatura** | *data/hora, opcional* | Depois de assinado, não muda. A correção é nota no dia seguinte. |
| **Data_Hora_Ciencia_Cliente** | *data/hora, opcional* | --- |

Mov_Obra_Diario_Efetivo

Quem e o que trabalhou no dia.

*Vigência: não.*

*Único: (ID_Obra_Diario, Numero_Linha).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Diario_Efetivo** | *identificador* | --- |
| **ID_Obra_Diario** | *referência (Mov_Obra_Diario)* | --- |
| **Numero_Linha** | *número* | --- |
| **Tipo** | *enumeração {equipe_propria, empreiteiro, equipamento}* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O empreiteiro. |
| **Funcao** | *texto (100), opcional* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado), opcional* | O equipamento próprio. |
| **Quantidade** | *número* | --- |
| **Horas** | *número, opcional* | --- |
| **ID_Orcamento_Etapa** | *referência (Mov_Obra_Orcamento_Etapa), opcional* | --- |

Mov_Obra_Diario_Ocorrencia

Acidente, visita, atraso, falta de material, parada.

*Vigência: não.*

*Único: (ID_Obra_Diario, Numero_Linha).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Diario_Ocorrencia** | *identificador* | --- |
| **ID_Obra_Diario** | *referência (Mov_Obra_Diario)* | --- |
| **Numero_Linha** | *número* | --- |
| **Tipo** | *enumeração {acidente, fiscalizacao, visita, atraso, falta_material, paralisacao, chuva, outra}* | --- |
| **Descricao** | *texto* | --- |
| **Horas_Paradas** | *número, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Equipamento_Obra_Uso

As horas do equipamento próprio em cada obra.

*Vigência: não.*

*Único: (ID_Ativo, ID_Obra, Data_Uso).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Equipamento_Uso** | *identificador* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **ID_Orcamento_Etapa** | *referência (Mov_Obra_Orcamento_Etapa), opcional* | --- |
| **Data_Uso** | *data* | --- |
| **Horas_Produtivas** | *número* | --- |
| **Horas_Paradas** | *número* | --- |
| **Custo_Hora** | *número (21,10)* | Depreciação, combustível, manutenção e operador. |
| **Valor** | *número* | Vai para o custo da obra. |

3\. Venda de unidades e lotes

Cad_Unidade_Imobiliaria

A unidade, ou o lote, no espelho de vendas.

*Vigência: não.*

*Único: (ID_Empreendimento, Bloco, Numero_Unidade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Unidade_Imobiliaria** | *identificador* | --- |
| **ID_Empreendimento** | *referência (Cad_Empreendimento_Imobiliario)* | --- |
| **ID_Imovel** | *referência (Cad_Imovel)* | O imóvel, com matrícula, área e CIB. |
| **Bloco** | *código (20), opcional* | Torre, bloco ou quadra. |
| **Numero_Unidade** | *código (20)* | --- |
| **Tipologia** | *texto (100), opcional* | --- |
| **Fracao_Ideal** | *número (19,8)* | --- |
| **Area_Privativa** | *número* | --- |
| **Vagas_Garagem** | *número* | --- |
| **Percentual_Custo** | *número (19,8)* | A parte do custo do empreendimento. A soma das unidades é 100. |
| **Situacao** | *enumeração {bloqueada, disponivel, reservada, vendida, permutada, alugada, entregue}* | --- |

Cad_Tabela_Venda_Imovel

A tabela de preços do empreendimento.

*Vigência: sim.*

*Único: (ID_Empreendimento, Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tabela_Venda** | *identificador* | --- |
| **ID_Empreendimento** | *referência (Cad_Empreendimento_Imobiliario)* | --- |
| **Codigo** | *código (30)* | --- |
| **Desconto_Maximo** | *número* | Percentual que o corretor pode dar sem aprovação. |
| **Prazo_Reserva_Horas** | *número* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Tabela_Venda_Imovel_Preco

O preço de cada unidade na tabela.

*Vigência: não.*

*Único: (ID_Tabela_Venda, ID_Unidade_Imobiliaria).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tabela_Venda_Preco** | *identificador* | --- |
| **ID_Tabela_Venda** | *referência (Cad_Tabela_Venda_Imovel)* | --- |
| **ID_Unidade_Imobiliaria** | *referência (Cad_Unidade_Imobiliaria)* | --- |
| **Preco** | *número* | --- |

Cad_Tabela_Venda_Imovel_Condicao

O plano de pagamento padrão.

*Vigência: não.*

*Único: (ID_Tabela_Venda, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tabela_Venda_Condicao** | *identificador* | --- |
| **ID_Tabela_Venda** | *referência (Cad_Tabela_Venda_Imovel)* | --- |
| **Ordem** | *número* | --- |
| **Tipo_Parcela** | *enumeração {entrada, mensal, intermediaria, chaves, financiamento, permuta}* | --- |
| **Percentual** | *número* | A soma é 100. |
| **Quantidade** | *número* | --- |
| **Intervalo_Meses** | *número* | --- |

Mov_Reserva_Unidade

A unidade segurada para um interessado, por pouco tempo.

*Vigência: não.*

*Único: (ID_Unidade_Imobiliaria, Data_Hora_Reserva).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Reserva_Unidade** | *identificador* | --- |
| **ID_Unidade_Imobiliaria** | *referência (Cad_Unidade_Imobiliaria)* | --- |
| **ID_Participante_Interessado** | *referência (Cad_Participante)* | --- |
| **ID_Participante_Corretor** | *referência (Cad_Participante), opcional* | --- |
| **Data_Hora_Reserva** | *data/hora* | --- |
| **Data_Hora_Vencimento** | *data/hora* | --- |
| **Preco_Proposto** | *número, opcional* | --- |
| **Situacao** | *enumeração {ativa, vencida, cancelada, em_aprovacao, virou_venda}* | --- |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | Desconto acima do limite. |

Mov_Venda_Imovel

O contrato de venda, com o quadro-resumo que a lei exige (Lei 4.591, art. 35-A; lote: Lei 6.766, art. 26-A).

*Vigência: não.*

*Único: (ID_Empresa, Numero_Contrato).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Venda_Imovel** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Numero_Contrato** | *código (30)* | --- |
| **ID_Unidade_Imobiliaria** | *referência (Cad_Unidade_Imobiliaria)* | --- |
| **ID_Reserva_Unidade** | *referência (Mov_Reserva_Unidade), opcional* | --- |
| **ID_Operacao_Imobiliaria** | *referência (Mov_Operacao_Imobiliaria), opcional* | O fato que gera o IBS e a CBS. |
| **Tipo_Contrato** | *enumeração {promessa, compra_venda, alienacao_fiduciaria, cessao, permuta}* | --- |
| **Data_Assinatura** | *data* | --- |
| **Assinado_Em_Estande** | *booleano* | Verdadeiro: sete dias para desistir (art. 67-A, § 10). |
| **Preco_Total** | *número* | --- |
| **Valor_Entrada** | *número* | --- |
| **Valor_Corretagem** | *número* | Com o nome de quem recebe, em `Mov_Corretagem_Imovel`. |
| **Pena_Distrato_Percentual** | *número* | O do contrato. Não passa do limite da lei. |
| **Data_Prometida_Entrega** | *data* | --- |
| **Tolerancia_Dias** | *número* | Até 180, e só se o contrato disser (art. 43-A). |
| **Contagem_Multa_Atraso** | *enumeração {fim_da_tolerancia, data_prometida}* | A lei não é clara. O padrão é fim_da_tolerancia. |
| **Prazo_Quitacao_Dias** | *número, opcional* | Depois do habite-se. |
| **Onus_Imovel** | *texto (1000), opcional* | --- |
| **Assinatura_Destacada_Distrato** | *booleano* | O comprador assinou junto às cláusulas de distrato (art. 35-A, § 2º). |
| **Data_Limite_Saneamento** | *data, opcional* | 30 dias para completar o quadro-resumo (§ 1º). |
| **Data_Condicao_Suspensiva** | *data, opcional* | Quando a condição que segurava a venda se cumpriu. |
| **Taxa_Valor_Presente** | *número, opcional* | Percentual ao mês, na assinatura. Traz a valor de hoje as parcelas até a chave (OB45). |
| **Risco_Assumido_Por** | *enumeração {incorporadora, banco}* | banco: crédito associativo, como no Minha Casa, Minha Vida. |
| **Situacao** | *enumeração {rascunho, assinado, em_dia, em_atraso, quitado, distratado, retomado, arrependido}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Venda_Imovel_Comprador

Os compradores e a parte de cada um.

*Vigência: não.*

*Único: (ID_Venda_Imovel, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Venda_Comprador** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Percentual** | *número* | A soma é 100. |
| **Papel** | *enumeração {comprador, conjuge, fiador}* | --- |

Mov_Venda_Imovel_Indice

O índice e os juros de cada período do contrato: INCC na obra e outro depois, por exemplo.

*Vigência: não.*

*Único: (ID_Venda_Imovel, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Venda_Indice** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Ordem** | *número* | --- |
| **Inicio** | *enumeração {assinatura, habite_se, chaves, data_fixa}* | --- |
| **Data_Inicio_Fixa** | *data, opcional* | --- |
| **ID_Serie** | *referência (Cad_Serie_Cotacao), opcional* | Vazio: sem correção. |
| **Defasagem_Meses** | *número* | Qual mês do índice se usa. |
| **Juros_Mensal** | *número* | Percentual. |
| **Sistema_Amortizacao** | *enumeração {sem_juros, price, sac, simples}* | --- |
| **Periodicidade_Correcao** | *enumeração {mensal, anual}* | --- |

Mov_Venda_Imovel_Parcela

As parcelas do contrato. A cobrança vira título quando é emitida.

*Vigência: não.*

*Único: (ID_Venda_Imovel, Tipo_Parcela, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Venda_Parcela** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Tipo_Parcela** | *enumeração {entrada, mensal, intermediaria, chaves, financiamento, permuta, renegociacao}* | --- |
| **Numero_Parcela** | *número* | --- |
| **Data_Vencimento** | *data* | --- |
| **Valor_Original** | *número* | Na data do contrato. |
| **Saldo_Corrigido** | *número* | Até o último mês fechado. |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | --- |
| **Situacao** | *enumeração {futura, emitida, paga, renegociada, cancelada}* | --- |

Mov_Venda_Imovel_Correcao

A correção e os juros de cada parcela no mês.

*Vigência: não.*

*Único: (ID_Venda_Parcela, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Venda_Correcao** | *identificador* | --- |
| **ID_Venda_Parcela** | *referência (Mov_Venda_Imovel_Parcela)* | --- |
| **Competencia** | *competência* | --- |
| **ID_Venda_Indice** | *referência (Mov_Venda_Imovel_Indice)* | --- |
| **Fator** | *número (19,8)* | --- |
| **Valor_Correcao** | *número* | --- |
| **Valor_Juros** | *número* | --- |
| **Saldo_Final** | *número* | --- |

Mov_Venda_Imovel_Evento

O que muda no contrato depois de assinado.

*Vigência: não.*

*Único: (ID_Venda_Imovel, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Venda_Evento** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Sequencia** | *número* | --- |
| **Tipo** | *enumeração {aditivo, cessao, renegociacao, antecipacao, arrependimento, quitacao, termo_quitacao, mudanca_risco}* | --- |
| **Data_Evento** | *data* | --- |
| **Descricao** | *texto (1000)* | --- |
| **Valor** | *número, opcional* | --- |
| **Data_Limite** | *data, opcional* | No termo de quitação da alienação fiduciária: 30 dias. Depois, multa de 0,5% ao mês (Lei 9.514, art. 25). |
| **ID_Venda_Imovel_Nova** | *referência (Mov_Venda_Imovel), opcional* | Na cessão. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Corretagem_Imovel

A corretagem de cada pessoa que participou da venda.

*Vigência: não.*

*Único: (ID_Venda_Imovel, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Corretagem_Imovel** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Papel** | *enumeração {corretor, imobiliaria, coordenador, gerente, outro}* | --- |
| **Paga_Por** | *enumeração {incorporadora, comprador}* | --- |
| **Percentual** | *número, opcional* | --- |
| **Valor** | *número* | --- |
| **Liberacao** | *enumeração {assinatura, pagamento_entrada, parcelado}* | --- |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | --- |

Mov_Repasse_Imovel

O financiamento do comprador no banco, que quita o saldo na entrega.

*Vigência: não.*

*Único: (ID_Venda_Imovel, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Imovel** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Sequencia** | *número* | --- |
| **ID_Participante_Banco** | *referência (Cad_Participante)* | --- |
| **Data_Envio** | *data, opcional* | --- |
| **Data_Aprovacao** | *data, opcional* | --- |
| **Data_Registro** | *data, opcional* | No cartório. |
| **Data_Credito** | *data, opcional* | --- |
| **Valor_Financiado** | *número, opcional* | --- |
| **Valor_Fgts** | *número, opcional* | --- |
| **Valor_Recursos_Proprios** | *número, opcional* | --- |
| **Etapa** | *enumeração {documentos, analise, aprovado, recusado, assinado, registrado, creditado}* | --- |
| **Motivo_Recusa** | *texto (500), opcional* | --- |

Mov_Distrato_Imovel

O fim do contrato antes da entrega, com a conta da devolução.

*Vigência: não.*

*Único: (ID_Venda_Imovel).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Distrato_Imovel** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Data_Distrato** | *data* | --- |
| **Causa** | *enumeração {acordo, falta_de_pagamento, atraso_da_obra, arrependimento, culpa_da_incorporadora}* | --- |
| **Regra** | *enumeração {incorporacao_com_afetacao, incorporacao_sem_afetacao, loteamento, acordo_livre, devolucao_total}* | Lei 4.591, arts. 43-A e 67-A; Lei 6.766, art. 32-A. |
| **Valor_Pago_Corrigido** | *número* | --- |
| **Desconto_Corretagem** | *número* | --- |
| **Percentual_Pena** | *número* | --- |
| **Desconto_Pena** | *número* | --- |
| **Desconto_Fruicao** | *número* | Só depois que o comprador recebeu a unidade. |
| **Desconto_Impostos_Condominio** | *número* | --- |
| **Outros_Descontos** | *número* | --- |
| **Multa_A_Favor_Comprador** | *número* | No atraso da obra. |
| **Valor_Devolver** | *número* | Nunca negativo, salvo a fruição. |
| **Data_Limite_Devolucao** | *data* | --- |
| **Quantidade_Parcelas** | *número* | 1 na incorporação. Até 12 no lote. |
| **ID_Venda_Nova** | *referência (Mov_Venda_Imovel), opcional* | A revenda antecipa a devolução para 30 dias. |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Retomada_Imovel

A retomada da unidade vendida com alienação fiduciária (Lei 9.514, arts. 26 a 27).

*Vigência: não.*

*Único: (ID_Venda_Imovel, Data_Intimacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Retomada_Imovel** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Data_Intimacao** | *data* | --- |
| **Data_Limite_Pagamento** | *data* | 15 dias. |
| **Data_Consolidacao** | *data, opcional* | No imóvel residencial, 30 dias depois do prazo (art. 26-A). |
| **Valor_Divida** | *número* | --- |
| **Valor_Despesas** | *número* | --- |
| **Valor_Imovel_Leilao** | *número* | O do contrato, ou o do ITBI, se for maior. |
| **Data_Primeiro_Leilao** | *data, opcional* | Até 60 dias depois da consolidação. |
| **Data_Segundo_Leilao** | *data, opcional* | 15 dias depois do primeiro. |
| **Valor_Arrematacao** | *número, opcional* | --- |
| **Valor_Sobra_Devedor** | *número, opcional* | Entregue em cinco dias. |
| **Situacao** | *enumeração {intimado, pago, consolidado, primeiro_leilao, segundo_leilao, arrematado, ficou_com_credor}* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | --- |

Mov_Entrega_Unidade

A vistoria, as chaves e a multa por atraso.

*Vigência: não.*

*Único: (ID_Venda_Imovel, Numero_Vistoria).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Entrega_Unidade** | *identificador* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Numero_Vistoria** | *número* | --- |
| **Data_Vistoria** | *data* | --- |
| **Resultado** | *enumeração {aceita, aceita_com_ressalva, recusada}* | --- |
| **Pendencias** | *texto, opcional* | --- |
| **Data_Chaves** | *data, opcional* | Muda o controle: o que falta reconhecer entra no resultado. |
| **Dias_Atraso** | *número* | Depois da tolerância, ou da data prometida, conforme o contrato. |
| **Valor_Pago_Base** | *número* | O que o comprador já tinha pago. |
| **Valor_Multa_Atraso** | *número* | 1% ao mês, por dia (art. 43-A, § 2º). |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Cessao_Carteira_Imovel

A venda de parcelas a receber a banco, fundo ou securitizadora.

*Vigência: não.*

*Único: (ID_Empresa, Numero_Operacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cessao_Carteira** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Numero_Operacao** | *código (60)* | --- |
| **ID_Antecipacao_Recebivel** | *referência (Mov_Antecipacao_Recebivel), opcional* | A operação financeira e o crédito de IBS e CBS. |
| **ID_Participante_Cessionario** | *referência (Cad_Participante)* | --- |
| **Data_Operacao** | *data* | --- |
| **Mantem_Risco** | *booleano* | Verdadeiro: a empresa recompra, garante ou cobre quem não pagar. O dinheiro é dívida, e as parcelas ficam no ativo. |
| **Quem_Cobra** | *enumeração {empresa, cessionario, terceiro}* | --- |
| **Valor_Face** | *número* | --- |
| **Valor_Recebido** | *número* | --- |
| **Situacao** | *enumeração {em_preparo, efetivada, recomprada, encerrada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Cessao_Carteira_Imovel_Item

Cada parcela cedida.

*Vigência: não.*

*Único: (ID_Cessao_Carteira, ID_Venda_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cessao_Carteira_Item** | *identificador* | --- |
| **ID_Cessao_Carteira** | *referência (Mov_Cessao_Carteira_Imovel)* | --- |
| **ID_Venda_Parcela** | *referência (Mov_Venda_Imovel_Parcela)* | --- |
| **Valor_Face** | *número* | --- |
| **Valor_Recebido** | *número* | --- |
| **Data_Recompra** | *data, opcional* | --- |

4\. Contabilidade e patrimônio de afetação

Cad_Politica_Receita_Obra

Como a empresa reconhece a receita. A decisão é do contador (Q392-5).

*Vigência: sim.*

*Único: (ID_Empresa, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Politica_Receita** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Metodo_Incorporacao** | *enumeração {avanco_custo, na_entrega}, opcional* | Vazio: não incorpora. avanco_custo: Ofício CVM 02/2018. |
| **Metodo_Loteamento** | *enumeração {avanco_custo, medicao_fisica, na_entrega}, opcional* | Lote com infraestrutura a fazer. Vazio: não vende lote. Quem vende não fecha o mês sem a escolha. |
| **Metodo_Obra_Cliente** | *enumeração {avanco_custo, medicao_fisica, na_entrega}, opcional* | CPC 47, itens 35 a 45. Vazio: não faz obra para cliente. |
| **Avanco_Minimo_Percentual** | *número* | Abaixo dele, a receita ainda não começa. |
| **Dias_Atraso_Risco** | *número* | A partir de quantos dias de atraso o contrato é revisto. |
| **Garantia_Percentual** | *número* | Do custo, para os consertos de cinco anos. |
| **Volta_Valor_Presente** | *enumeração {receita_financeira, receita_atividade}* | OCPC 01, item 34, c. O mais usado é a receita financeira. |
| **Base_Fechada_Cvm** | *booleano* | Verdadeiro: empresa fechada que segue o Ofício da CVM. Quem adota segue todas as normas da CVM (CTA 27, item 18). |
| **Fundamento** | *texto (1000)* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Empreendimento_Avanco

O avanço do empreendimento no mês.

*Vigência: não.*

*Único: (ID_Empreendimento, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Empreendimento_Avanco** | *identificador* | --- |
| **ID_Empreendimento** | *referência (Cad_Empreendimento_Imobiliario)* | --- |
| **Competencia** | *competência* | --- |
| **ID_Obra_Orcamento** | *referência (Mov_Obra_Orcamento)* | A versão usada. |
| **Custo_Orcado** | *número* | Com terreno e sem juros. |
| **Custo_Incorrido** | *número* | Idem. Material parado no canteiro não conta. |
| **Percentual_Avanco** | *número (19,8)* | --- |
| **Percentual_Vendido** | *número (19,8)* | Pela parte de cada unidade no custo. |
| **Juros_No_Custo** | *número* | À parte: seguem a venda, e não o avanço. |
| **Custo_Estoque** | *número* | O das unidades não vendidas. |
| **Receita_Recebida_Mes** | *número* | A base do RET. |
| **Perda_Prevista** | *número* | Quando o custo que falta passa da receita que falta. |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Mov_Empreendimento_Avanco_Venda

A receita de cada contrato no mês. O contrato é a unidade de conta (Ofício CVM 02/2018, item 21).

*Vigência: não.*

*Único: (ID_Empreendimento_Avanco, ID_Venda_Imovel).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Avanco_Venda** | *identificador* | --- |
| **ID_Empreendimento_Avanco** | *referência (Mov_Empreendimento_Avanco)* | --- |
| **ID_Venda_Imovel** | *referência (Mov_Venda_Imovel)* | --- |
| **Reconhece_Receita** | *booleano* | Falso: cláusula suspensiva, avanço mínimo ou risco de não pagar. |
| **Motivo_Nao_Reconhece** | *enumeração {condicao_suspensiva, avanco_minimo, risco_de_pagamento, distratado}, opcional* | --- |
| **Receita_Acumulada** | *número* | --- |
| **Custo_Acumulado** | *número* | --- |
| **Valor_Recebido** | *número* | --- |
| **Conta_A_Receber** | *número* | Receita acima do recebido. |
| **Adiantamento_Cliente** | *número* | Recebido acima da receita. |
| **Provisao_Distrato** | *número* | O que se devolveria. |
| **Receita_Estornada** | *número* | --- |
| **Ajuste_Valor_Presente** | *número* | --- |
| **Corretagem_A_Apropriar** | *número* | No ativo, até virar despesa junto com a receita. |
| **Provisao_Garantia** | *número* | --- |
| **Lucro_Fiscal** | *número, opcional* | No lucro real: na proporção do recebido. |

Mov_Obra_Resultado

A receita da obra feita para cliente, no mês.

*Vigência: não.*

*Único: (ID_Obra, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Obra_Resultado** | *identificador* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Competencia** | *competência* | --- |
| **ID_Obra_Orcamento** | *referência (Mov_Obra_Orcamento)* | --- |
| **Preco_Contrato** | *número* | Com aditivos aprovados. |
| **Custo_Orcado** | *número* | --- |
| **Custo_Incorrido** | *número* | --- |
| **Percentual_Avanco** | *número (19,8)* | --- |
| **Receita_Acumulada** | *número* | --- |
| **Valor_Medido_Acumulado** | *número* | O já faturado. |
| **Ativo_Contrato** | *número* | Feito e ainda não medido (CPC 47, item 107). |
| **Passivo_Contrato** | *número* | Recebido antes de fazer (item 106). |
| **Perda_Prevista** | *número* | Contrato que vai dar prejuízo: a perda inteira entra já. |
| **Valor_Recebido** | *número* | --- |
| **Lucro_Adiado** | *número* | Só cliente do governo, no lucro real (Decreto-Lei 1.598, art. 10, § 3º). |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Mov_Obra_Garantia

A provisão para os consertos depois da entrega. Cresce com a obra, só pelas unidades vendidas (OCPC 01, itens 24 e 25).

*Vigência: não.*

*Único: (ID_Obra, Competencia, Tipo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Obra_Garantia** | *identificador* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Competencia** | *competência* | --- |
| **Tipo** | *enumeração {constituicao, uso, reversao}* | --- |
| **Valor** | *número* | Com sinal. |
| **Saldo** | *número* | --- |
| **Data_Fim_Garantia** | *data, opcional* | Cinco anos (Código Civil, art. 618). |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Mov_Financiamento_Obra_Liberacao

O dinheiro que o banco solta conforme a obra anda.

*Vigência: não.*

*Único: (ID_Emprestimo, Numero_Liberacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Financiamento_Liberacao** | *identificador* | --- |
| **ID_Emprestimo** | *referência (Mov_Emprestimo)* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Numero_Liberacao** | *número* | --- |
| **Percentual_Fisico_Previsto** | *número* | --- |
| **Percentual_Fisico_Vistoriado** | *número, opcional* | O do engenheiro do banco. |
| **Data_Prevista** | *data* | --- |
| **Data_Credito** | *data, opcional* | --- |
| **Valor_Previsto** | *número* | --- |
| **Valor_Liberado** | *número, opcional* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Cad_Afetacao_Comissao

A comissão de representantes dos compradores: três ou mais.

*Vigência: não.*

*Único: (ID_Empreendimento, ID_Participante, Data_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Afetacao_Comissao** | *identificador* | --- |
| **ID_Empreendimento** | *referência (Cad_Empreendimento_Imobiliario)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Data_Inicio** | *data* | A eleição, em até seis meses do registro do memorial (Lei 4.591, art. 50). |
| **Data_Fim** | *data, opcional* | --- |

Mov_Afetacao_Prestacao

A prestação de contas do trimestre aos compradores (Lei 4.591, art. 31-D).

*Vigência: não.*

*Único: (ID_Empreendimento, Data_Base).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Afetacao_Prestacao** | *identificador* | --- |
| **ID_Empreendimento** | *referência (Cad_Empreendimento_Imobiliario)* | --- |
| **Data_Base** | *data* | Fim do trimestre civil. |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | A conta exclusiva. |
| **Saldo_Conta** | *número* | --- |
| **Recebido_Trimestre** | *número* | --- |
| **Gasto_Trimestre** | *número* | --- |
| **Custo_A_Concluir** | *número* | --- |
| **Valor_A_Receber** | *número* | --- |
| **Saldo_Financiamento** | *número* | --- |
| **Sobra_Liberavel** | *número* | O que passa do necessário para acabar a obra (art. 31-A, § 8º, I). |
| **Percentual_Fisico** | *número* | --- |
| **Prazo_Obra** | *enumeração {no_prazo, atrasada, adiantada}* | --- |
| **ID_Participante_Tecnico** | *referência (Cad_Participante)* | Quem assina o estado da obra. |
| **Data_Entrega** | *data, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

5\. Sero, segurança e assistência

Mov_Sero_Afericao

A conta do INSS da obra. O ERP prepara; o envio é feito no Sero (Q392-7).

*Vigência: não.*

*Único: (ID_Cno_Obra, Numero_Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Sero_Afericao** | *identificador* | --- |
| **ID_Cno_Obra** | *referência (Cad_Cno_Obra)* | --- |
| **Numero_Ordem** | *número* | --- |
| **Tipo** | *enumeração {total, parcial_habite_se, inacabada, adquirente}* | --- |
| **Base** | *enumeração {contabilidade, area_e_custo, nota_fiscal}* | contabilidade: a empresa com escrituração regular (IN 2.021, art. 17). |
| **Area_Aferida** | *número, opcional* | --- |
| **Valor_Unitario_Referencia** | *número, opcional* | O VAU do mês, informado. |
| **Custo_Obra** | *número, opcional* | --- |
| **Mao_Obra_Total** | *número* | --- |
| **Mao_Obra_Comprovada** | *número* | A soma dos itens. |
| **Mao_Obra_A_Regularizar** | *número* | --- |
| **Contribuicao** | *número* | --- |
| **Data_Envio** | *data, opcional* | --- |
| **Data_Vencimento** | *data, opcional* | Dia 20 do mês seguinte (art. 6º, § 3º). |
| **Tipo_Certidao** | *enumeração {cnd, cpend, cpd}, opcional* | --- |
| **Numero_Certidao** | *código (40), opcional* | --- |
| **Data_Validade_Certidao** | *data, opcional* | --- |
| **Situacao** | *enumeração {em_preparo, enviada, paga, regularizada, a_retificar}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Sero_Afericao_Item

O que comprova mão de obra: folha própria, empreiteiro, concreto e pré-moldado.

*Vigência: não.*

*Único: (ID_Sero_Afericao, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Sero_Item** | *identificador* | --- |
| **ID_Sero_Afericao** | *referência (Mov_Sero_Afericao)* | --- |
| **Numero_Item** | *número* | --- |
| **Tipo** | *enumeração {folha_propria, empreiteiro, concreto_argamassa_asfalto, pre_moldado, autonomo, auto_infracao}* | --- |
| **Competencia** | *competência, opcional* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | --- |
| **ID_Nota_Fiscal_Entrada** | *referência (Mov_Nota_Fiscal_Entrada), opcional* | --- |
| **Valor_Declarado** | *número* | --- |
| **Valor_Atualizado** | *número* | Pela Selic, mais 1% no mês do envio (art. 31). |
| **Declaracao_Confirmada** | *booleano* | O empreiteiro só abate com folha e DCTFWeb dele (art. 32, II). |

Cad_Obra_Seguranca

A comunicação prévia e o programa de riscos do canteiro (NR-18).

*Vigência: não.*

*Único: (ID_Obra).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Obra_Seguranca** | *identificador* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Data_Comunicacao_Previa** | *data, opcional* | Antes de começar (NR-18, 18.3.1, b). |
| **Protocolo_Comunicacao** | *código (40), opcional* | --- |
| **Maximo_Trabalhadores** | *número* | --- |
| **Altura_Metros** | *número* | --- |
| **ID_Programa_Sst** | *referência (Cad_Rh_Programa_Sst), opcional* | O PGR do canteiro. O inventário e o plano de ação ficam no arquivo 11. |
| **ID_Profissional_Sst** | *referência (Cad_Rh_Profissional_Sst), opcional* | Acima de 7 metros ou de 10 trabalhadores, tem de ser legalmente habilitado (18.4.2). |
| **Projetos_Entregues** | *texto (1000), opcional* | Vivência, elétrica, proteção coletiva e queda (18.4.3). |

Cad_Obra_Seguranca_Empreiteiro

O inventário de riscos que cada empreiteiro entrega (NR-18, 18.4.4).

*Vigência: não.*

*Único: (ID_Obra_Seguranca, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Seguranca_Empreiteiro** | *identificador* | --- |
| **ID_Obra_Seguranca** | *referência (Cad_Obra_Seguranca)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Data_Recebimento** | *data, opcional* | Sem ele, o ERP avisa antes de liberar a medição. |
| **Data_Validade** | *data, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Assistencia_Obra

O pedido de conserto depois da entrega.

*Vigência: não.*

*Único: (ID_Obra, Numero_Chamado).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Assistencia_Obra** | *identificador* | --- |
| **ID_Obra** | *referência (Cad_Obra)* | --- |
| **Numero_Chamado** | *número* | --- |
| **ID_Unidade_Imobiliaria** | *referência (Cad_Unidade_Imobiliaria), opcional* | Vazia na área comum. |
| **ID_Chamado** | *referência (Mov_Portal_Chamado), opcional* | Quando o cliente abriu pelo portal. |
| **ID_Participante_Cliente** | *referência (Cad_Participante), opcional* | --- |
| **Data_Abertura** | *data* | --- |
| **Sistema** | *enumeração {estrutura, impermeabilizacao, hidraulica, eletrica, revestimento, esquadria, equipamento, outro}* | --- |
| **Descricao** | *texto* | --- |
| **Data_Fim_Garantia** | *data, opcional* | Do sistema, pelo manual da unidade. |
| **Procedente** | *booleano, opcional* | --- |
| **ID_Participante_Culpado** | *referência (Cad_Participante), opcional* | O empreiteiro de quem se cobra. |
| **Data_Conclusao** | *data, opcional* | --- |
| **Situacao** | *enumeração {aberto, vistoria, em_execucao, concluido, recusado}* | --- |

Mov_Assistencia_Obra_Custo

O gasto do conserto. Baixa a provisão.

*Vigência: não.*

*Único: (ID_Assistencia_Obra, Numero_Linha).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Assistencia_Custo** | *identificador* | --- |
| **ID_Assistencia_Obra** | *referência (Mov_Assistencia_Obra)* | --- |
| **Numero_Linha** | *número* | --- |
| **Tipo** | *enumeração {material, mao_obra, servico}* | --- |
| **ID_Nota_Fiscal_Entrada** | *referência (Mov_Nota_Fiscal_Entrada), opcional* | --- |
| **Valor** | *número* | --- |
| **Reembolsavel** | *booleano* | Verdadeiro: cobrado do empreiteiro. |

6\. Regras

6.1. Obra

| **Nº** | **Regra** |
|---|---|
| **OB1** | Cada parte se liga por empresa, em `modulo_fiscal_opcional`, e nasce **desligada**: `obra_orcamento`, `venda_imovel`, `receita_obra`, `afetacao_prestacao`, `sero` e `obra_assistencia` |
| **OB2** | Obra de cliente exige contrato. Obra própria não. Toda obra em andamento tem centro de custo próprio |
| **OB3** | O preço da composição é a soma dos coeficientes vezes os preços da tabela. Faltou o preço de um insumo, o ERP avisa e não trata como zero |
| **OB4** | BDI = (1 + administração + seguro + risco) x (1 + financeiro) x (1 + lucro) / (1 - tributos) - 1, com os percentuais em fração. Imposto de renda e CSLL ficam fora na obra pública (Súmula TCU 254, citada pelo TCE-MT) |
| **OB5** | Orçamento aprovado não muda. A revisão é versão nova, com motivo, e muda o avanço só dali em diante |
| **OB6** | Comprometido é o que foi contratado e ainda não entrou no custo. A nota baixa o comprometido do pedido dela. A etapa de cada valor fica em `Mov_Obra_Apropriacao`, e o total por mês fecha com a contabilidade |
| **OB7** | Compra ou contrato que estoura a etapa: o ERP avisa ou impede, conforme a alçada |
| **OB8** | Quantidade medida acima da contratada pede aditivo |
| **OB9** | Retenção de garantia sai do pagamento e vira título próprio. A nota e os impostos são sobre o valor cheio |
| **OB10** | A medição não é liberada se faltar o CNO na nota, a folha do empreiteiro ou o inventário de riscos dele. O ERP avisa; quem libera assume, com motivo |
| **OB11** | Diário assinado não muda. A correção é registro novo |
| **OB12** | Hora de equipamento próprio entra no custo da obra e sai do centro de custo do equipamento |

6.2. Venda

| **Nº** | **Regra** |
|---|---|
| **OB13** | Só se vende unidade com o memorial registrado (Lei 4.591, art. 32), ou o loteamento registrado. Antes, o ERP aceita só a reserva sem pagamento |
| **OB14** | Uma unidade tem uma reserva ativa e um contrato vivo por vez. A reserva vence sozinha |
| **OB15** | O contrato só fica pronto com o quadro-resumo completo. Faltou item depois de assinado: 30 dias para corrigir |
| **OB16** | A soma das parcelas é o preço, e a dos compradores é 100% |
| **OB17** | Correção: valor x índice do mês, com a defasagem do contrato. Índice trocado no habite-se ou na chave: cada período usa o seu. Mês sem índice publicado usa o último e acerta depois |
| **OB18** | A parcela vira título quando a cobrança é emitida, já corrigida. Até lá, o saldo fica na carteira. Atraso segue as regras do contas a receber |
| **OB19** | Arrependimento em sete dias, na venda em estande: devolve tudo, até a corretagem (art. 67-A, § 10) |
| **OB20** | Distrato na incorporação: desconta a corretagem e a pena, de até 25% do pago, ou 50% com patrimônio de afetação (art. 67-A) |
| **OB21** | Prazo da devolução: sem afetação, 180 dias depois do distrato; com afetação, até 30 dias depois do habite-se. Revendeu antes: 30 dias da revenda (§§ 5º a 7º) |
| **OB22** | Fruição: 0,5% ao mês do valor do contrato, só para quem já tinha a unidade. A lei diz 0,5% «pro rata die» e não escreve «ao mês» (leitura minha) |
| **OB23** | Lote: pena e despesas até 10% do valor do contrato, fruição até 0,75%, devolução em até 12 parcelas. Carência: 180 dias depois do prazo da obra, ou 12 meses do distrato com a obra pronta (Lei 6.766, art. 32-A) |
| **OB24** | Lote só pode ser vendido de novo depois de começar a devolução (art. 32-A, § 2º) |
| **OB25** | Atraso da obra: 180 dias de tolerância, se o contrato disser. Depois, 1% do valor pago por mês, por dia, até a chave. O começo da conta é parâmetro do contrato; o padrão é o fim da tolerância |
| **OB26** | O comprador que rompe por atraso recebe tudo o que pagou, com a multa, em 60 dias (art. 43-A, § 1º). As duas multas não se somam (§ 3º) |
| **OB27** | Alienação fiduciária não segue a conta do distrato: vai a leilão (Lei 9.514). O ERP controla os 15 dias, a consolidação, os 60 e os 15 dias dos leilões e a sobra em cinco dias |
| **OB28** | Contrato quitado com alienação fiduciária: termo em 30 dias. Depois, multa de 0,5% ao mês |

6.3. Contabilidade e afetação

| **Nº** | **Regra** |
|---|---|
| **OB29** | Avanço = custo incorrido / custo orçado, com terreno e sem juros (Ofício CVM 02/2018, item 16 e exemplo) |
| **OB30** | Receita do contrato = avanço x preço. Custo = parte da unidade x custo incorrido. O mês recebe a diferença |
| **OB31** | Recebeu mais do que reconheceu: adiantamento de cliente. Recebeu menos: conta a receber. Nunca os dois no mesmo contrato |
| **OB32** | Risco antes de reconhecer: não começa, o custo fica no estoque e o recebido é dívida. Risco depois: volta toda a receita e todo o custo do contrato, e entra a provisão do que se devolveria (item 24) |
| **OB33** | Distrato: a unidade volta ao estoque pelo custo e à venda. O que a empresa retém é receita de indenização, em linha própria |
| **OB34** | Permuta por unidade a construir: o terreno entra pelo valor justo, e a obrigação de entregar é adiantamento, que vira receita com o avanço |
| **OB35** | Obra de cliente: receita pelo avanço ou pela medição física, conforme a política. Prejuízo previsto entra inteiro e já |
| **OB36** | RET: 4% do **recebido** no mês (ou a alíquota do interesse social), com correção e juros. Não depende do avanço. O imposto da receita ainda não recebida é diferido |
| **OB37** | Lucro real sem RET: o lucro da venda a prazo pode seguir o recebido (Decreto-Lei 1.598, art. 29). Custo real mais de 15% abaixo do orçado: há juros sobre o imposto adiado (art. 28, § 2º) |
| **OB38** | Obra pública no lucro real: o lucro da parte não recebida é adiado (art. 10, § 3º). Subempreiteiro tem o mesmo direito, na proporção dele |
| **OB39** | Afetação: conta bancária e balancete só do empreendimento. O ERP impede pagar despesa de outra obra com esse dinheiro |
| **OB40** | Prestação de contas: até o fim de cada trimestre, o estado da obra e o balancete. O terreno só é reembolsado com o que foi recebido das vendas (art. 31-A, § 7º) |

6.4. Sero, segurança e assistência

| **Nº** | **Regra** |
|---|---|
| **OB41** | Empresa com contabilidade regular afere pela escrituração. Sem ela, a Receita calcula pela área ou pela nota: 40% do valor dos serviços é mão de obra (IN 2.021, arts. 17 e 22) |
| **OB42** | Quem afere: a construtora na empreitada total, o incorporador e o dono da obra nos outros casos (art. 8º). Mão de obra de empreiteiro só abate com a declaração dele |
| **OB43** | Obra não começa sem a comunicação prévia e o programa de riscos. Até 7 metros e 10 trabalhadores, o programa pode ser de profissional qualificado |
| **OB44** | Garantia: o ERP forma a provisão junto com o avanço, só das unidades vendidas, como custo do imóvel. Usa nos consertos e só reverte a sobra no fim da garantia (OCPC 01, item 25). Culpa do empreiteiro: cobra dele, primeiro da retenção de garantia |

6.5. Outras regras contábeis da incorporação

| **Nº** | **Regra** |
|---|---|
| **OB45** | Valor presente: a parcela sem juros até a chave entra pelo valor de hoje, com a taxa do dia da assinatura. A diferença volta com o tempo, como receita financeira ou da atividade, conforme a política (OCPC 01, item 34). Adiantamento de cliente não se ajusta |
| **OB46** | Corretagem paga pela empresa fica no ativo e vira despesa no mesmo ritmo da receita. No distrato, vira despesa na hora (OCPC 01, itens 10 e 11; CPC 47, itens 91 a 94) |
| **OB47** | Estande e apartamento-modelo: imobilizado, com depreciação em despesa de venda. Uso menor que 12 meses: despesa direta. Propaganda é despesa do mês. Nada disso entra no avanço (itens 12 a 17) |
| **OB48** | Juros da obra: a parte das unidades vendidas vai para o resultado. A das não vendidas fica no estoque (item 8) |
| **OB49** | Parcela vendida a banco ou fundo só sai do balanço se o risco também saiu. Senão, o dinheiro é dívida (itens 27 a 32) |
| **OB50** | Dinheiro do financiamento da obra só entra depois da vistoria do banco. O ERP compara o previsto com o vistoriado e avisa o atraso |
| **OB51** | Lote pronto: a receita entra na entrega da posse. Lote com infraestrutura a fazer: segue `Metodo_Loteamento`. A OCPC 01 não fala de loteamento (decisão do contador) |
