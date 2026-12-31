# Fase 9 --- Contabilidade Pública --- Documento 22

*Mlegate · ERP · Dicionário de dados*

*Revisão 7 --- consolidação da revisão 111 do dicionário (documentos 395 e 396; D-N1009 a D-N1016): **52 entidades novas** e 5 campos no empenho e no movimento dele: licitação, ata, contrato público, emergência, guarda, fiscalização, PNCP e tribunais de contas. Regras **LI1 a LI106** (seção 16). Nasce desligado.*

*Revisão 6 --- consolidação da revisão 109 do dicionário (documento 390; D-N1003 e D-N1004): **24 entidades novas**, do custo do serviço público, dos consórcios, da venda de créditos e dos depósitos judiciais, e 18 fatos novos nos roteiros. Regras **CG1 a CG27**. A lista está na seção 15.*

*Revisão 5 --- consolidação da revisão 103 do dicionário (documento 375; D-N979 a D-N982): **7 entidades novas**, do bem público, da cessão, do desfazimento e da ocorrência, e 27 fatos novos nos roteiros. Regras **BP1 a BP12**, **AP1** e **AP2**. A lista está na seção 14.*

*Revisão 4 --- consolidação da revisão 100 do dicionário (documento 367; D-N965 a D-N968): **22 entidades novas**, dos convênios e emendas, dos precatórios, da dívida pública e dos adiantamentos, e **2 campos novos**. Regras **CD1 a CD27**. A lista está na seção 13.*

*Revisão 3 --- consolidação da revisão 99 do dicionário (documento 365; D-N963 e D-N964): **29 entidades novas**, dos tributos do município e da dívida ativa: imóvel, planta de valores, lançamento, ITBI, auto de infração, arrecadação, inscrição, certidão, cobrança e parcelamento. Regras **TM1 a TM21**. A lista está na seção 12. Os tributos podem ser instalados sem o resto do módulo.*

*Revisão 2 --- consolidação da revisão 98 do dicionário (documento 363; D-N960 a D-N962): **13 entidades novas**, para o fechamento do ano e os relatórios (balanços, RREO, RGF, matriz de encerramento e DCA), e **1 campo novo**. Regras **GP28 a GP43**. A lista está na seção 11.*

*Revisão 1 --- consolidação da revisão 97 do dicionário (documento 360; D-N956, D-N958 e D-N959): **módulo novo**, com 36 entidades: do orçamento ao resto a pagar, com o repasse à câmara, os limites da Constituição e da LRF e a matriz de saldos contábeis. Regras **GP1 a GP27**. Fechamento do ano e relatórios vêm na segunda etapa.*

*Só se instala no cliente do setor público. O arquivo tem o número 22 porque é o 15º módulo e os números até o 21 já eram usados.*

1\. Quem é quem


Cad_Orgao_Publico

Um poder ou órgão do ente e como ele aparece na matriz de saldos contábeis.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Codigo_Poder_Orgao, Codigo_Orgao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Orgao_Publico** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | O órgão, a autarquia, a fundação ou o fundo que escritura. |
| **Codigo_Orgao** | *código (10)* | O código do órgão no orçamento. |
| **Nome** | *texto (150)* | --- |
| **Poder** | *enumeração {executivo, legislativo, judiciario, ministerio_publico, defensoria}* | --- |
| **Codigo_Poder_Orgao** | *código (5)* | PO da matriz: 10131 prefeitura, 10132 regime próprio municipal, 20231 câmara. |
| **Papel_No_Siafic** | *enumeração {dono_do_siafic, usa_siafic_do_ente, excecao_tribunal_contas}* | dono_do_siafic: só o Executivo (Decreto 10.540/2020, art. 1º, § 6º). usa_siafic_do_ente: o ERP manda os fatos ao sistema do ente e não emite empenho (GP2). excecao_tribunal_contas: o Executivo ainda não oferece o sistema e o Tribunal de Contas do Estado admite o contrato próprio (GP23). |

Cad_Siafic_Externo

O sistema oficial do ente, quando não é este ERP.

*Vigência: sim.*

*Único: (ID_Orgao_Publico, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Siafic_Externo** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | O órgão que usa o sistema do ente, ou a prefeitura cujo sistema oficial é outro. |
| **Nome_Sistema** | *texto (100)* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O fornecedor. |
| **Modo_Integracao** | *enumeração {servico, arquivo, digitacao}* | A credencial do serviço fica no cofre de credenciais, nunca aqui. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O acordo entre os poderes, com ou sem rateio do custo. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Unidade_Orcamentaria

A repartição que recebe dotação.

*Vigência: não.*

*Único: (ID_Orgao_Publico, Codigo_Unidade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Unidade_Orcamentaria** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Codigo_Unidade** | *código (10)* | --- |
| **Nome** | *texto (150)* | --- |

Cad_Unidade_Gestora

Quem empenha, liquida e paga. Uma unidade não vê os dados de outra (Decreto 10.540/2020, art. 11).

*Vigência: não.*

*Único: (ID_Orgao_Publico, Codigo_Gestora).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Unidade_Gestora** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | A filial que recebe os lançamentos. |
| **Codigo_Gestora** | *código (10)* | --- |
| **Nome** | *texto (150)* | --- |

Cad_Ordenador_Despesa

A autoridade que autoriza empenho e pagamento, por período.

*Vigência: sim.*

*Único: (ID_Unidade_Gestora, ID_Participante, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ordenador_Despesa** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Papel** | *enumeração {titular, substituto, delegado}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O ato de designação. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

2\. Classificações

Cad_Fonte_Recurso

De onde vem o dinheiro e em que ele pode ser gasto. Três dígitos: 500 a 999 para Estados, Distrito Federal e municípios.

*Vigência: sim.*

*Único: (Codigo_Fonte, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Fonte_Recurso** | *identificador* | --- |
| **Codigo_Fonte** | *código (3)* | O primeiro dígito da matriz (1 exercício atual, 2 anteriores) não fica aqui: sai do movimento. |
| **Descricao** | *texto (255)* | --- |
| **Vinculada** | *booleano* | Falso só nos recursos livres. |
| **Finalidade** | *enumeração {livre, educacao, saude, assistencia, previdencia, operacao_credito, convenio, outra}* | --- |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Natureza_Receita

A classificação da receita, em oito dígitos: categoria, origem, espécie, desdobramentos e tipo.

*Vigência: sim.*

*Único: (Codigo_Natureza, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Natureza_Receita** | *identificador* | --- |
| **Codigo_Natureza** | *código (8)* | --- |
| **Descricao** | *texto (255)* | --- |
| **Tipo** | *enumeração {agregadora, principal, multa_juros, divida_ativa, multa_juros_divida_ativa, multa, juros, multa_divida_ativa, juros_divida_ativa}* | O oitavo dígito. A agregadora não recebe valor. |
| **Intraorcamentaria** | *booleano* | Categorias 7 e 8. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Natureza_Despesa

A classificação da despesa: categoria, grupo, modalidade, elemento e desdobramento.

*Vigência: sim.*

*Único: (Codigo_Natureza, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Natureza_Despesa** | *identificador* | --- |
| **Codigo_Natureza** | *código (8)* | Seis dígitos até o elemento e mais dois do desdobramento. 00 no desdobramento: só até o elemento. |
| **Descricao** | *texto (255)* | --- |
| **Grupo** | *enumeração {pessoal, juros, outras_correntes, investimentos, inversoes, amortizacao, reserva}* | --- |
| **Recebe_Execucao** | *booleano* | Falso na modalidade 99 e na reserva. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Programa_Publico

O programa do plano plurianual.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Codigo_Programa, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Programa_Publico** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Codigo_Programa** | *código (4)* | --- |
| **Nome** | *texto (150)* | --- |
| **Objetivo** | *texto (500), opcional* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Acao_Publica

A ação do programa.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Codigo_Acao, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Acao_Publica** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **ID_Programa_Publico** | *referência (Cad_Programa_Publico)* | --- |
| **Codigo_Acao** | *código (10)* | --- |
| **Tipo_Acao** | *enumeração {projeto, atividade, operacao_especial, reserva}* | --- |
| **Nome** | *texto (150)* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Conta_Contabil_Publica

O que a conta do PCASP tem a mais do que a conta comum.

*Vigência: sim.*

*Único: (ID_Conta, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Publica** | *identificador* | --- |
| **ID_Conta** | *referência (Cad_Conta_Contabil)* | --- |
| **Natureza_Informacao** | *enumeração {patrimonial, orcamentaria, controle}* | Classes 1 a 4, 5 e 6, 7 e 8. Um lançamento não mistura naturezas (GP5). |
| **Natureza_Saldo** | *enumeração {devedora, credora, mista}* | --- |
| **Indicador_Superavit** | *enumeração {financeiro, permanente, conforme_lancamento, nao_se_aplica}* | F e P da Lei 4.320/1964, art. 105. |
| **Codigo_Msc** | *código (9)* | A conta do PCASP Estendido que vai na matriz. |
| **Exige_Fonte** | *booleano* | --- |
| **Exige_Natureza_Receita** | *booleano* | --- |
| **Exige_Dotacao** | *booleano* | Leva função, subfunção e natureza da despesa. |
| **Exige_Ano_Resto** | *booleano* | --- |
| **Compoe_Divida_Consolidada** | *booleano* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

3\. Orçamento

Cad_Loa

A lei do orçamento do ano.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Exercicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Loa** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Exercicio** | *número* | O exercício é o ano civil (Lei 4.320/1964, art. 34). |
| **Relatorios_Semestrais** | *booleano* | Revisão 98 (documento 363): o município com menos de 50 mil habitantes optou por publicar o RGF e os anexos do art. 53 por semestre (LRF, art. 63). Padrão falso. |
| **Numero_Lei** | *texto (30), opcional* | --- |
| **Data_Publicacao** | *data, opcional* | --- |
| **Percentual_Suplementacao** | *número, opcional* | Quanto a própria lei autoriza o Executivo a suplementar por decreto. |
| **Situacao** | *enumeração {proposta, aprovada, encerrada}* | Só a aprovada abre a execução. |

Cad_Loa_Receita

A receita prevista.

*Vigência: não.*

*Único: (ID_Loa, ID_Orgao_Publico, ID_Natureza_Receita, ID_Fonte_Recurso).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Loa_Receita** | *identificador* | --- |
| **ID_Loa** | *referência (Cad_Loa)* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **ID_Natureza_Receita** | *referência (Cad_Natureza_Receita)* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Deducao** | *booleano* | Fundeb e outras deduções. |
| **Valor_Previsto** | *número* | --- |

Cad_Dotacao

A autorização de gasto: quem, em quê, com que dinheiro. A chave não muda; o valor muda pelos créditos.

*Vigência: não.*

*Único: (ID_Loa, ID_Unidade_Orcamentaria, ID_Funcao, ID_Subfuncao, ID_Acao_Publica, ID_Natureza_Despesa, ID_Fonte_Recurso, Codigo_Acompanhamento).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dotacao** | *identificador* | --- |
| **ID_Loa** | *referência (Cad_Loa)* | --- |
| **Numero_Dotacao** | *número* | O número reduzido, para digitar. |
| **ID_Unidade_Orcamentaria** | *referência (Cad_Unidade_Orcamentaria)* | --- |
| **ID_Funcao** | *referência (Cad_Classe_Sistema, domínio = funcao_publica)* | --- |
| **ID_Subfuncao** | *referência (Cad_Classe_Sistema, domínio = subfuncao_publica)* | --- |
| **ID_Acao_Publica** | *referência (Cad_Acao_Publica)* | O programa sai da ação. |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa)* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Fonte_Exercicio_Anterior** | *booleano* | Superávit do ano passado: primeiro dígito 2 na matriz. |
| **Codigo_Acompanhamento** | *código (4), opcional* | CO da matriz. |
| **Esfera** | *enumeração {fiscal, seguridade, investimento}* | --- |
| **Valor_Inicial** | *número* | Zero na dotação criada por crédito especial. |

Mov_Credito_Adicional

A mudança do orçamento no ano (Lei 4.320/1964, arts. 40 a 46).

*Vigência: não.*

*Único: (ID_Loa, Numero_Decreto).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Credito_Adicional** | *identificador* | --- |
| **ID_Loa** | *referência (Cad_Loa)* | --- |
| **Tipo_Credito** | *enumeração {suplementar, especial, extraordinario}* | --- |
| **Numero_Lei** | *texto (30), opcional* | Vazio quando a própria LOA autoriza, ou no extraordinário. |
| **Numero_Decreto** | *texto (30)* | --- |
| **Data_Abertura** | *data* | --- |
| **Justificativa** | *texto (500)* | Obrigatória no suplementar e no especial (art. 43). |
| **Situacao** | *enumeração {rascunho, aberto, anulado}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Credito_Adicional_Item

As dotações que sobem e as que descem.

*Vigência: não.*

*Único: (ID_Credito_Adicional, ID_Dotacao, Operacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Credito_Item** | *identificador* | --- |
| **ID_Credito_Adicional** | *referência (Mov_Credito_Adicional)* | --- |
| **ID_Dotacao** | *referência (Cad_Dotacao)* | --- |
| **Operacao** | *enumeração {acrescimo, reducao}* | --- |
| **Valor** | *número* | --- |

Mov_Credito_Adicional_Recurso

De onde sai o dinheiro do crédito (art. 43, § 1º).

*Vigência: não.*

*Único: (ID_Credito_Adicional, Origem_Recurso, ID_Fonte_Recurso).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Credito_Recurso** | *identificador* | --- |
| **ID_Credito_Adicional** | *referência (Mov_Credito_Adicional)* | --- |
| **Origem_Recurso** | *enumeração {superavit_financeiro, excesso_arrecadacao, anulacao_dotacao, operacao_credito, sem_indicacao}* | sem_indicacao só no extraordinário. |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Valor** | *número* | --- |

Mov_Dotacao_Bloqueio

O que segura saldo sem empenhar: a reserva da licitação e a limitação de empenho da LRF.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dotacao_Bloqueio** | *identificador* | --- |
| **ID_Dotacao** | *referência (Cad_Dotacao)* | --- |
| **Tipo_Bloqueio** | *enumeração {reserva_compra, limitacao_empenho, outro}* | limitacao_empenho: LRF, art. 9º. |
| **Data_Bloqueio** | *data* | --- |
| **Valor** | *número* | --- |
| **Valor_Liberado** | *número* | O que já voltou ou virou empenho. |
| **Origem_Tipo** | *enumeração {pedido_compra, folha, contrato, ato, contratacao_publica}* | Revisão 111 (documento 395): contratacao_publica: a reserva feita na abertura do processo. |
| **ID_Origem** | *identificador, opcional* | --- |
| **Motivo** | *texto (255), opcional* | --- |

Cad_Cronograma_Desembolso

A programação financeira do mês, por fonte (LRF, art. 8º).

*Vigência: não.*

*Único: (ID_Loa, ID_Orgao_Publico, ID_Fonte_Recurso, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cronograma_Desembolso** | *identificador* | --- |
| **ID_Loa** | *referência (Cad_Loa)* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Competencia** | *competência* | --- |
| **Valor_Cota** | *número* | --- |

4\. Despesa

Mov_Empenho

A nota de empenho: reserva o dinheiro para um credor (Lei 4.320/1964, arts. 58 a 61). Sem ela não há despesa.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Numero_Empenho).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Empenho** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Empenho** | *número* | Sequencial e sem buraco. |
| **ID_Dotacao** | *referência (Cad_Dotacao)* | --- |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa)* | Com o desdobramento, que a dotação não tem. |
| **ID_Participante** | *referência (Cad_Participante)* | O credor. |
| **Tipo_Empenho** | *enumeração {ordinario, estimativo, global}* | --- |
| **Data_Empenho** | *data* | --- |
| **Valor_Empenho** | *número* | O valor inicial. Reforço e anulação ficam no movimento. |
| **Historico** | *texto (500)* | --- |
| **Numero_Processo** | *texto (30), opcional* | Vai à transparência. |
| **ID_Contrato** | *referência (Cad_Gestao_Contrato), opcional* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | Revisão 111 (documento 395): o processo de licitação ou de contratação direta. |
| **ID_Ata_Item_Orgao** | *referência (Cad_Ata_Registro_Preco_Orgao), opcional* | Revisão 111 (documento 395): a compra que usa ata de registro de preços. |
| **Codigo_Motivo_Sem_Licitacao** | *código (20), opcional* | Revisão 111 (documento 396): no Rio, obrigatório quando o empenho não vem de licitação, dispensa, inexigibilidade ou adesão. |
| **Codigo_Motivo_Sem_Contrato** | *código (20), opcional* | Revisão 111 (documento 396): no Rio, obrigatório quando não há contrato. |
| **ID_Dotacao_Bloqueio** | *referência (Mov_Dotacao_Bloqueio), opcional* | A reserva que virou empenho. |
| **ID_Ordenador_Despesa** | *referência (Cad_Ordenador_Despesa)* | Quem autorizou. |
| **ID_Folha_Apuracao** | *referência (Mov_Rh_Folha_Apuracao), opcional* | Quando é a folha. |

Mov_Empenho_Movimento

Reforço ou anulação. O empenho original nunca é alterado (Decreto 10.540/2020, art. 5º).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Empenho_Movimento** | *identificador* | --- |
| **ID_Empenho** | *referência (Mov_Empenho)* | --- |
| **Tipo_Movimento** | *enumeração {reforco, anulacao}* | --- |
| **Data_Movimento** | *data* | --- |
| **Valor** | *número* | --- |
| **Motivo** | *texto (255)* | --- |
| **ID_Ordenador_Despesa** | *referência (Cad_Ordenador_Despesa), opcional* | Revisão 111 (documento 396): quem autorizou. O Sigfis pede o CPF na anulação. |

Mov_Liquidacao

A conferência de que o bem chegou ou o serviço foi feito (arts. 62 e 63). É ela que cria o título a pagar.

*Vigência: não.*

*Único: (ID_Empenho, Numero_Liquidacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Liquidacao** | *identificador* | --- |
| **ID_Empenho** | *referência (Mov_Empenho)* | --- |
| **Numero_Liquidacao** | *número* | --- |
| **Data_Liquidacao** | *data* | --- |
| **Data_Fato_Gerador** | *data* | Antes da liquidação, o empenho passa por «em liquidação». |
| **Valor** | *número* | --- |
| **Valor_Estornado** | *número* | --- |
| **ID_Nota_Entrada** | *referência (Mov_Nota_Fiscal_Entrada), opcional* | --- |
| **ID_Participante_Atesto** | *referência (Cad_Participante)* | Quem conferiu. |
| **Data_Atesto** | *data* | --- |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | O título no Contas a Pagar, já com as retenções. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Ordem_Pagamento

A ordem do ordenador para pagar (art. 64).

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Numero_Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ordem_Pagamento** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Ordem** | *número* | --- |
| **Data_Ordem** | *data* | --- |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | Conta da mesma fonte da despesa (GP11). |
| **ID_Ordenador_Despesa** | *referência (Cad_Ordenador_Despesa)* | --- |
| **Data_Pagamento** | *data, opcional* | --- |
| **Situacao** | *enumeração {emitida, autorizada, paga, cancelada}* | --- |
| **Justificativa_Ordem_Cronologica** | *texto (500), opcional* | Obrigatória quando fura a fila de pagamento. |

Mov_Ordem_Pagamento_Item

O que a ordem paga: liquidação do ano, resto a pagar ou valor de terceiro.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ordem_Item** | *identificador* | --- |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento)* | --- |
| **Tipo_Item** | *enumeração {liquidacao, resto_a_pagar, extraorcamentario}* | --- |
| **ID_Liquidacao** | *referência (Mov_Liquidacao), opcional* | --- |
| **ID_Resto_Pagar** | *referência (Mov_Resto_Pagar), opcional* | --- |
| **ID_Extraorcamentario** | *referência (Mov_Extraorcamentario), opcional* | --- |
| **Valor** | *número* | --- |

Mov_Resto_Pagar

O empenho que passou de ano sem ser pago (arts. 36 e 92).

*Vigência: não.*

*Único: (ID_Empenho, Ano_Inscricao, Tipo_Resto).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Resto_Pagar** | *identificador* | --- |
| **ID_Empenho** | *referência (Mov_Empenho)* | --- |
| **Ano_Inscricao** | *número* | AI da matriz. |
| **Tipo_Resto** | *enumeração {processado, nao_processado_a_liquidar, nao_processado_em_liquidacao}* | --- |
| **Valor_Inscrito** | *número* | --- |
| **Valor_Liquidado** | *número* | Só no não processado. |
| **Valor_Pago** | *número* | --- |
| **Valor_Cancelado** | *número* | --- |
| **Motivo_Cancelamento** | *texto (255), opcional* | --- |
| **Tinha_Disponibilidade** | *booleano* | Havia dinheiro na fonte em 31/12 (LRF, art. 55, III, b). |

5\. Receita e valores de terceiros

Mov_Receita_Arrecadacao

A entrada da receita, já dividida pelas fontes.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Receita_Arrecadacao** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **ID_Loa** | *referência (Cad_Loa)* | --- |
| **Data_Arrecadacao** | *data* | Pertence ao exercício a receita nele arrecadada (art. 35). |
| **Data_Recolhimento** | *data, opcional* | --- |
| **ID_Natureza_Receita** | *referência (Cad_Natureza_Receita)* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Tipo_Operacao** | *enumeração {arrecadacao, deducao, restituicao, estorno}* | --- |
| **Valor** | *número* | --- |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | --- |
| **Origem_Tipo** | *enumeração {tributo, transferencia, contribuicao_previdenciaria, comprev, rendimento, outra, divida_ativa, instrumento_repasse, operacao_credito, contrato_rateio, cessao_credito, deposito_judicial}* | Revisão 99 (documento 365): tributo e divida_ativa apontam Mov_Arrecadacao_Municipal. Revisão 100 (documento 367): instrumento_repasse aponta Mov_Instrumento_Repasse_Parcela; operacao_credito aponta Mov_Divida_Publica_Evento. Revisão 109 (documento 390): contrato_rateio aponta para `Mov_Contrato_Rateio_Parcela`, no consórcio; cessao_credito e deposito_judicial, para as tabelas da seção 15.3. |
| **ID_Origem** | *identificador, opcional* | --- |

Mov_Extraorcamentario

Dinheiro que passa pelo caixa e não é do ente: consignação, caução, retenção (art. 93).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Extraorcamentario** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Tipo_Valor** | *enumeração {consignacao, caucao, retencao_tributaria, deposito_judicial, outro, antecipacao_receita}* | Revisão 100 (documento 367): o empréstimo de curto prazo por antecipação de receita não é receita do orçamento. |
| **ID_Participante** | *referência (Cad_Participante)* | De quem é o dinheiro. |
| **Data_Ingresso** | *data* | --- |
| **Valor_Ingresso** | *número* | --- |
| **Valor_Devolvido** | *número* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **ID_Liquidacao** | *referência (Mov_Liquidacao), opcional* | De qual pagamento foi retido. |

6\. Câmara e prefeitura

Mov_Repasse_Poder

O dinheiro que o Executivo entrega ao Legislativo até o dia 20 de cada mês, e a sobra que volta (Constituição, arts. 29-A e 168).

*Vigência: não.*

*Único: (ID_Loa, ID_Orgao_Recebedor, Competencia, Tipo_Repasse, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Poder** | *identificador* | --- |
| **ID_Loa** | *referência (Cad_Loa)* | --- |
| **ID_Orgao_Cedente** | *referência (Cad_Orgao_Publico)* | --- |
| **ID_Orgao_Recebedor** | *referência (Cad_Orgao_Publico)* | --- |
| **Competencia** | *competência* | --- |
| **Tipo_Repasse** | *enumeração {duodecimo, complemento_credito, devolucao_saldo}* | --- |
| **Numero_Parcela** | *número* | 1, ou mais quando o mês é pago em partes. |
| **Valor_Previsto** | *número* | No duodécimo, a dotação do órgão dividida por doze. |
| **Valor_Deduzido** | *número* | A sobra do ano anterior abatida das primeiras parcelas (art. 168, § 2º). |
| **Valor_Repassado** | *número* | --- |
| **Data_Limite** | *data* | --- |
| **Data_Repasse** | *data, opcional* | Vazia: ainda não repassado. |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Mov_Siafic_Envio

O que o ERP manda ao sistema oficial do ente e o que volta dele.

*Vigência: não.*

*Único: (ID_Siafic_Externo, Chave_Envio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Siafic_Envio** | *identificador* | --- |
| **ID_Siafic_Externo** | *referência (Cad_Siafic_Externo)* | --- |
| **Chave_Envio** | *texto (60)* | A mesma chave no reenvio, para não duplicar. |
| **Tipo_Fato** | *enumeração {pedido_empenho, pedido_anulacao, documento_para_liquidar, pedido_pagamento, folha, bem_patrimonial, receita, outro}* | --- |
| **Entidade_Origem** | *texto (60)* | --- |
| **ID_Origem** | *número* | --- |
| **Valor** | *número* | --- |
| **Data_Envio** | *data e hora, opcional* | --- |
| **Situacao** | *enumeração {pendente, enviado, aceito, recusado, digitado, cancelado}* | digitado: alguém lançou no sistema do ente e informou o número. |
| **Numero_Oficial** | *texto (30), opcional* | O número do empenho, da liquidação ou da ordem no sistema do ente. |
| **Data_Oficial** | *data, opcional* | --- |
| **Motivo_Recusa** | *texto (500), opcional* | --- |

Cad_Limite_Fiscal

Os tetos de gasto da Constituição e da LRF, por poder e por população.

*Vigência: sim.*

*Único: (Tipo_Limite, Esfera, Populacao_De, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Limite_Fiscal** | *identificador* | --- |
| **Tipo_Limite** | *enumeração {despesa_total_legislativo, folha_camara, remuneracao_vereadores, subsidio_vereador, pessoal_legislativo, pessoal_executivo, pessoal_judiciario, pessoal_ministerio_publico, pessoal_ente, divida_consolidada_liquida, operacao_credito_ano, servico_divida, antecipacao_receita, garantia_concedida}* | Revisão 100 (documento 367): os cinco limites da dívida (Resoluções do Senado 40 e 43/2001). |
| **Esfera** | *enumeração {municipal, estadual, federal}* | --- |
| **Populacao_De** | *número* | Zero quando não depende da população. |
| **Populacao_Ate** | *número, opcional* | --- |
| **Percentual** | *número* | --- |
| **Base_Calculo** | *enumeração {receita_ano_anterior_art_29a, receita_da_camara, receita_do_municipio, receita_corrente_liquida, subsidio_deputado_estadual}* | --- |
| **Percentual_Alerta** | *número, opcional* | 90% do limite (LRF, art. 59, § 1º, II). |
| **Percentual_Prudencial** | *número, opcional* | 95% do limite (LRF, art. 22). |
| **Fundamento_Legal** | *texto (150)* | --- |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Limite_Fiscal

A conta de cada limite num período.

*Vigência: não.*

*Único: (ID_Limite_Fiscal, ID_Orgao_Publico, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Limite_Apurado** | *identificador* | --- |
| **ID_Limite_Fiscal** | *referência (Cad_Limite_Fiscal)* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Competencia** | *competência* | O último mês do período. |
| **Populacao** | *número, opcional* | A que valeu para achar a faixa. |
| **Valor_Base** | *número* | --- |
| **Valor_Limite** | *número* | --- |
| **Valor_Gasto** | *número* | --- |
| **Situacao** | *enumeração {dentro, alerta, prudencial, excedido}* | --- |

7\. Contabilização e matriz de saldos

Cad_Roteiro_Contabil_Publico

Para cada fato, os lançamentos que ele gera. O mesmo fato gera sempre o mesmo lançamento.

*Vigência: sim.*

*Único: (ID_Plano_de_Contas, Evento, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Roteiro_Publico** | *identificador* | --- |
| **ID_Plano_de_Contas** | *referência (Cad_Plano_de_Contas)* | --- |
| **Evento** | *enumeração {previsao_receita, fixacao_despesa, credito_acrescimo, credito_reducao, bloqueio, desbloqueio, empenho, anulacao_empenho, em_liquidacao, liquidacao, estorno_liquidacao, pagamento, arrecadacao, deducao_receita, restituicao_receita, ingresso_terceiros, devolucao_terceiros, repasse_concedido, repasse_recebido, saldo_repasse_a_devolver, devolucao_repasse, inscricao_rp_processado, inscricao_rp_a_liquidar, inscricao_rp_em_liquidacao, abertura_rp_processado, abertura_rp_a_liquidar, abertura_rp_em_liquidacao, rp_em_liquidacao, liquidacao_rp, pagamento_rp_processado, pagamento_rp_nao_processado, cancelamento_rp_processado, cancelamento_rp_a_liquidar, cancelamento_rp_em_liquidacao, cancelamento_rp_liquidado, encerramento, lancamento_tributo, recebimento_credito_lancado, inscricao_divida_ativa, recebimento_divida_ativa, atualizacao_divida_ativa, perda_credito, cancelamento_credito, concessao_adiantamento, prestacao_adiantamento, adiantamento_nao_comprovado, ingresso_operacao_credito, juros_divida, atualizacao_divida, divida_longo_para_curto, reconhecimento_precatorio, atualizacao_precatorio, aporte_precatorio, ingresso_convenio, execucao_convenio, devolucao_convenio, doacao_bem_recebida, transferencia_bem_saida, transferencia_bem_entrada, depreciacao_bem, perda_recuperavel_bem, reavaliacao_bem_aumento, reavaliacao_bem_reducao, baixa_bem_extravio, baixa_bem_inservivel, doacao_bem_concedida, alienacao_bem_ganho, alienacao_bem_perda, cessao_feita_condicao, cessao_feita_restricao, cessao_feita_cumprimento, cessao_recebida_condicao, cessao_recebida_restricao, cessao_recebida_cumprimento, consumo_almoxarifado, perda_estoque, ajuste_valor_estoque, doacao_estoque_recebida, doacao_estoque_concedida, arrendamento_inicio, arrendamento_juros, arrendamento_amortizacao, arrendamento_subsidio, rateio_inicio_municipio, rateio_inicio_consorcio, rateio_controle_municipio, rateio_controle_consorcio, participacao_consorcio_perda, participacao_consorcio_ganho, consorcio_prestacao_a_comprovar, consorcio_prestacao_entregue, consorcio_prestacao_aprovada, cessao_credito_titulo, cessao_credito_venda, cessao_credito_atualizacao, cessao_credito_valor_do_comprador, cessao_credito_apropriacao, cessao_credito_desconto, deposito_judicial_uso, beneficio_fiscal_previsto, beneficio_fiscal_concedido, contrato_registro, contrato_execucao, contrato_baixa_saldo, garantia_recebida, garantia_baixada, caucao_recebida, caucao_devolvida}* | Revisão 99 (documento 365): os fatos do crédito a receber e da dívida ativa. Revisão 100 (documento 367): os fatos de convênio, precatório, dívida e adiantamento. Revisão 99 (documento 365): os fatos do crédito a receber e da dívida ativa. Revisão 100 (documento 367): os fatos de convênio, precatório, dívida e adiantamento. Revisão 103 (documento 375): os fatos dos bens, do almoxarifado e do arrendamento. Revisão 109 (documento 390): 18 fatos novos, de consórcio, venda de créditos, depósito judicial e benefício fiscal (seção 15.6). Revisão 111 (documento 395): sete eventos do contrato e da garantia. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Roteiro_Contabil_Publico_Partida

Um débito e um crédito do roteiro, sempre da mesma natureza de informação.

*Vigência: não.*

*Único: (ID_Roteiro_Publico, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Roteiro_Partida** | *identificador* | --- |
| **ID_Roteiro_Publico** | *referência (Cad_Roteiro_Contabil_Publico)* | --- |
| **Ordem** | *número* | --- |
| **Natureza_Informacao** | *enumeração {patrimonial, orcamentaria, controle}* | --- |
| **ID_Conta_Debito** | *referência (Cad_Conta_Contabil), opcional* | Vazia: a conta sai do Motor de Regras (despesa, bem, fornecedor). |
| **ID_Conta_Credito** | *referência (Cad_Conta_Contabil), opcional* | Vazia: idem. |
| **Indicador_Debito** | *enumeração {financeiro, permanente}, opcional* | --- |
| **Indicador_Credito** | *enumeração {financeiro, permanente}, opcional* | --- |

Mov_Lancamento_Publico

As informações que a matriz pede de cada lançamento.

*Vigência: não.*

*Único: (ID_Lancamento).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lancamento_Publico** | *identificador* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento)* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | PO. |
| **Indicador_Superavit** | *enumeração {financeiro, permanente}, opcional* | FP. |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso), opcional* | FR. |
| **Fonte_Exercicio_Anterior** | *booleano, opcional* | Primeiro dígito do FR. |
| **ID_Natureza_Receita** | *referência (Cad_Natureza_Receita), opcional* | NR. |
| **ID_Dotacao** | *referência (Cad_Dotacao), opcional* | FS e CO. |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa), opcional* | ND. |
| **Ano_Inscricao_Resto** | *número, opcional* | AI. |
| **ID_Empenho** | *referência (Mov_Empenho), opcional* | --- |

Mov_Msc

A matriz de saldos contábeis de um mês, que só o Executivo envia ao Siconfi.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Exercicio, Mes, Tipo_Matriz, Numero_Envio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msc** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Exercicio** | *número* | --- |
| **Mes** | *número* | 1 a 12; 13 no encerramento. |
| **Tipo_Matriz** | *enumeração {agregada, encerramento}* | --- |
| **Numero_Envio** | *número* | Não se exclui: reenvia-se. |
| **Versao_Leiaute** | *texto (20)* | --- |
| **Data_Geracao** | *data/hora* | --- |
| **Data_Envio** | *data/hora, opcional* | --- |
| **Situacao** | *enumeração {gerada, com_erro, enviada, aceita, recusada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O arquivo. |

Mov_Msc_Linha

Uma combinação de conta e informações complementares.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msc_Linha** | *identificador* | --- |
| **ID_Msc** | *referência (Mov_Msc)* | --- |
| **Codigo_Conta** | *código (9)* | --- |
| **Poder_Orgao** | *código (5)* | PO. |
| **Indicador_Superavit** | *código (1), opcional* | FP: 1 financeiro, 2 permanente. |
| **Divida_Consolidada** | *código (1), opcional* | DC. |
| **Fonte_Recurso** | *código (4), opcional* | FR. |
| **Codigo_Acompanhamento** | *código (4), opcional* | CO. |
| **Natureza_Receita** | *código (8), opcional* | NR. |
| **Natureza_Despesa** | *código (8), opcional* | ND. |
| **Funcao_Subfuncao** | *código (5), opcional* | FS. |
| **Ano_Inscricao** | *código (4), opcional* | AI. |
| **Saldo_Inicial** | *número* | Sem sinal. |
| **Natureza_Saldo_Inicial** | *enumeração {D, C}* | --- |
| **Total_Debitos** | *número* | --- |
| **Total_Creditos** | *número* | --- |
| **Saldo_Final** | *número* | Sem sinal. |
| **Natureza_Saldo_Final** | *enumeração {D, C}* | --- |

8\. Regras

As três situações: **A**, a prefeitura usa o ERP como sistema oficial, e a câmara trabalha dentro dele; **B**, o órgão usa o ERP, e a contabilidade oficial fica no sistema do ente; **C**, a câmara tem contabilidade própria por exceção admitida pelo Tribunal de Contas.

| **Nº** | **Regra** |
|---|---|
| **GP1** | Um ente, um Siafic. O ERP só fecha a contabilidade oficial na situação A, ou na C com o ato do Tribunal de Contas |
| **GP2** | Situação B: o ERP **não emite empenho**. Envia o pedido, por serviço, arquivo ou digitação, e guarda o número oficial que volta |
| **GP3** | Uma unidade gestora só vê os próprios dados. A exceção é por perfil, com registro |
| **GP4** | Documento lançado não muda. Correção é reforço, anulação ou estorno |
| **GP5** | Débito igual a crédito em cada natureza de informação, e não só no total |
| **GP6** | O orçamento só abre com a receita igual à despesa e a lei publicada |
| **GP7** | Crédito adicional pede ato, justificativa e a origem do dinheiro. O extraordinário dispensa a origem |
| **GP8** | Empenho não passa do saldo da dotação, já sem os bloqueios. **O ERP impede** |
| **GP9** | Não se liquida mais do que foi entregue, nem se paga mais do que foi liquidado. **O ERP impede** |
| **GP10** | Data do empenho igual ou anterior à da nota e à do serviço. Posterior: o ERP avisa e pede justificativa |
| **GP11** | A conta bancária e o empenho são da mesma fonte. **O ERP impede** |
| **GP12** | Fila de pagamento por data de exigibilidade, em cada fonte e categoria. Furar a fila só nos casos da lei, com justificativa e aviso ao controle interno e ao Tribunal de Contas ([Lei 14.133/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm), art. 141) |
| **GP13** | Retenção e consignação saem do valor do credor e viram dinheiro de terceiro, com prazo de repasse |
| **GP14** | A entrega antes da liquidação reconhece a despesa no resultado e passa o empenho a «em liquidação» |
| **GP15** | A folha gera a proposta de empenho por dotação. O ordenador autoriza |
| **GP16** | Em 31/12, o ERP separa os restos a pagar em três tipos e mostra, por fonte, se há dinheiro para eles |
| **GP17** | Nos últimos oito meses do mandato, o ERP avisa a despesa sem dinheiro no caixa (LRF, art. 42) |
| **GP18** | A disponibilidade de cada fonte é o caixa, menos o que se deve, menos o que está empenhado. O ERP confere todo dia |
| **GP19** | O mês fecha até o dia 25 do seguinte. Depois disso, o sistema não aceita lançamento nele |
| **GP20** | A matriz só sai com o mês fechado, as três naturezas batendo e as informações que cada conta exige |
| **GP21** | Roteiros, contas e classificações têm vigência. Manual novo entra como versão nova |
| **GP22** | Empenho, liquidação, pagamento e receita ficam prontos para o portal da transparência no dia útil seguinte |
| **GP23** | Situação C: pede o ato do Tribunal de Contas do Estado e avisa todo mês que o contrato é provisório |
| **GP24** | Repasse à câmara até o dia 20. Caindo em dia sem banco, antecipa. Crédito aprovado no ano se divide pelos meses que faltam |
| **GP25** | Em 31/12, a sobra da câmara vira valor a devolver, ou a abater das primeiras parcelas |
| **GP26** | O ERP confere todo mês os limites da câmara e, a cada quadrimestre, os de pessoal. Avisa em 90% e em 95% |
| **GP27** | O empenho da câmara só o ordenador dela autoriza, mesmo dentro do sistema da prefeitura |

9\. Roteiros contábeis (`Carga97`; **provisórios**)

Contas do PCASP lidas na 11ª edição do MCASP, em cópia particular; as do repasse, em comunicado do Paraná. As marcadas com asterisco são de memória. O código está no nível em que o manual o mostra: a conta analítica e a letra F ou P saem do PCASP Estendido de 2027, **que ainda não foi carregado**. «Motor» quer dizer que a conta sai do Motor de Regras, pela natureza da despesa.

| **Fato** | **Natureza** | **Débito** | **Crédito** |
|---|---|---|---|
| `previsao_receita` | orçamentária | 5.2.1.1 | 6.2.1.1 |
| `fixacao_despesa` | orçamentária | 5.2.2.1.1 | 6.2.2.1.1 |
| `credito_acrescimo` | orçamentária | 5.2.2.1.2* | 6.2.2.1.1 |
| `credito_reducao` | orçamentária | 6.2.2.1.1 | 5.2.2.1.9* |
| `bloqueio` | orçamentária | 6.2.2.1.1 | 6.2.2.1.2* |
| `desbloqueio` | orçamentária | 6.2.2.1.2* | 6.2.2.1.1 |
| `empenho` | orçamentária | 6.2.2.1.1 | 6.2.2.1.3.01 |
| `empenho` | controle | 8.2.1.1.1 | 8.2.1.1.2 |
| `anulacao_empenho` | orçamentária | 6.2.2.1.3.01 | 6.2.2.1.1 |
| `anulacao_empenho` | controle | 8.2.1.1.2 | 8.2.1.1.1 |
| `em_liquidacao` | orçamentária | 6.2.2.1.3.01 | 6.2.2.1.3.02 |
| `em_liquidacao` | patrimonial | Motor | 2.1 (F) |
| `liquidacao` | orçamentária | 6.2.2.1.3.02 | 6.2.2.1.3.03 |
| `liquidacao` | controle | 8.2.1.1.2 | 8.2.1.1.3 |
| `pagamento` | orçamentária | 6.2.2.1.3.03 | 6.2.2.1.3.04 |
| `pagamento` | patrimonial | 2.1 (F) | 1.1.1 (F) |
| `pagamento` | controle | 8.2.1.1.3 | 8.2.1.1.4 |
| `arrecadacao` | orçamentária | 6.2.1.1 | 6.2.1.2 |
| `arrecadacao` | patrimonial | 1.1.1 (F) | 4 (Motor) |
| `arrecadacao` | controle | 7.2.1.1 | 8.2.1.1.1 |
| `ingresso_terceiros` | patrimonial | 2.1 (F) | 2.1.8.8* |
| `devolucao_terceiros` | patrimonial | 2.1.8.8* | 1.1.1 (F) |
| `devolucao_terceiros` | controle | 8.2.1.1.3 | 8.2.1.1.4 |
| `inscricao_rp_a_liquidar` | orçamentária | 6.2.2.1.3.01 | 6.2.2.1.3.05 |
| `inscricao_rp_a_liquidar` | orçamentária | 5.3.1.7 | 6.3.1.7.1 |
| `inscricao_rp_em_liquidacao` | orçamentária | 6.2.2.1.3.02 | 6.2.2.1.3.06 |
| `inscricao_rp_em_liquidacao` | orçamentária | 5.3.1.7 | 6.3.1.7.2 |
| `inscricao_rp_processado` | orçamentária | 6.2.2.1.3.03 | 6.2.2.1.3.07 |
| `inscricao_rp_processado` | orçamentária | 5.3.2.7 | 6.3.2.7 |
| `abertura_rp_a_liquidar` | orçamentária | 6.3.1.7.1 | 6.3.1.1 |
| `abertura_rp_em_liquidacao` | orçamentária | 6.3.1.7.2 | 6.3.1.2 |
| `abertura_rp_processado` | orçamentária | 6.3.2.7 | 6.3.2.1 |
| `rp_em_liquidacao` | orçamentária | 6.3.1.1 | 6.3.1.2 |
| `rp_em_liquidacao` | patrimonial | Motor | 2.1 (F) |
| `liquidacao_rp` | orçamentária | 6.3.1.2 | 6.3.1.3 |
| `liquidacao_rp` | controle | 8.2.1.1.2 | 8.2.1.1.3 |
| `pagamento_rp_nao_processado` | orçamentária | 6.3.1.3 | 6.3.1.4 |
| `pagamento_rp_nao_processado` | patrimonial | 2.1 (F) | 1.1.1 (F) |
| `pagamento_rp_nao_processado` | controle | 8.2.1.1.3 | 8.2.1.1.4 |
| `pagamento_rp_processado` | orçamentária | 6.3.2.1 | 6.3.2.2 |
| `pagamento_rp_processado` | patrimonial | 2.1 (F) | 1.1.1 (F) |
| `pagamento_rp_processado` | controle | 8.2.1.1.3 | 8.2.1.1.4 |
| `cancelamento_rp_a_liquidar` | orçamentária | 6.3.1.1 | 6.3.1.9 |
| `cancelamento_rp_a_liquidar` | controle | 8.2.1.1.2 | 8.2.1.1.1 |
| `repasse_concedido` | patrimonial | 3.5.1.1.2 | 1.1.1 (F) |
| `repasse_recebido` | patrimonial | 1.1.1 (F) | 4.5.1.1.2 |
| `saldo_repasse_a_devolver` | patrimonial | 3.5.1.2.2 | 2.1.8.9.2.01.07 |
| `saldo_repasse_a_devolver` | controle | 8.2.1.1.1 | 8.2.1.1.3 |

10\. Outras cargas (`Carga97`; pasta `carga_publica`)

| **O quê** | **Linhas** | **Situação** |
|---|---|---|
| `funcao_publica` | 29 | provisória: Portaria MOG 42/1999, em cópia da Fazenda de Santa Catarina que já traz as mudanças. Falta conferir com o arquivo do Ministério do Planejamento |
| `subfuncao_publica` | 111 | provisória, pela mesma razão. O código leva a função típica, mas a subfunção pode ser usada com outra (art. 1º, § 4º) |
| `Cad_Limite_Fiscal` | 27 | validada: Constituição, arts. 29 e 29-A, e LRF, arts. 19 e 20, lidos no Planalto |

**Sem carga, à espera dos arquivos de 2027:** plano de contas (PCASP), fontes de recursos, naturezas da receita e da despesa e o leiaute da matriz.

11\. Segunda etapa: fechamento do ano e relatórios (documento 363)

11.1. Modelos

Cad_Demonstrativo_Publico

Cada demonstrativo que a lei pede: balanço, anexo do RREO, anexo do RGF ou da DCA.

*Vigência: sim.*

*Único: (Codigo_Demonstrativo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demonstrativo_Publico** | *identificador* | --- |
| **Codigo_Demonstrativo** | *código (15)* | Por exemplo: RREO_01, RGF_05, BO. |
| **Nome** | *texto (150)* | --- |
| **Relatorio** | *enumeração {demonstracoes_contabeis, rreo, rgf, dca}* | --- |
| **Quem_Elabora** | *enumeração {executivo, cada_orgao}* | O RGF é de cada Poder; os outros, do Executivo, com os dados de todos. |
| **Periodicidade** | *enumeração {bimestral, quadrimestral, anual}* | O quadrimestral vira semestral com Cad_Loa.Relatorios_Semestrais. |
| **So_Ultimo_Periodo** | *booleano* | Sai só no último período do ano (LRF, arts. 53, § 1º, e 55, III). |
| **Fonte_Dados** | *enumeração {contabilidade, atuario, saude, educacao}* | atuario: a projeção vem do cálculo atuarial. saude e educacao vão ao Siops e ao Siope. |
| **Rascunho_Da_Matriz** | *booleano* | O Siconfi monta o rascunho com a matriz de saldos. |
| **ID_Estrutura_Demonstrativo** | *referência (Cad_Estrutura_Demonstrativo)* | As linhas do modelo. |
| **Ato_Legal** | *texto (150)* | --- |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Demonstrativo_Publico_Coluna

As colunas do modelo.

*Vigência: não.*

*Único: (ID_Demonstrativo_Publico, Codigo_Coluna).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demonstrativo_Coluna** | *identificador* | --- |
| **ID_Demonstrativo_Publico** | *referência (Cad_Demonstrativo_Publico)* | --- |
| **Codigo_Coluna** | *código (30)* | --- |
| **Titulo** | *texto (100)* | --- |
| **Ordem** | *número* | --- |
| **Medida** | *enumeração {saldo_inicial, saldo_final, movimento_periodo, movimento_ate_periodo, movimento_doze_meses, exercicio_anterior, formula}* | --- |
| **Formula** | *texto (255), opcional* | Só com medida formula: conta entre colunas, na mesma linguagem das verbas. |

Cad_Demonstrativo_Publico_Regra

De onde sai o valor: as contas e as classificações que somam numa linha e numa coluna.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demonstrativo_Regra** | *identificador* | --- |
| **ID_Linha** | *referência (Cad_Estrutura_Demonstrativo_Linha)* | --- |
| **ID_Demonstrativo_Coluna** | *referência (Cad_Demonstrativo_Publico_Coluna), opcional* | Vazia: vale para todas as colunas. |
| **Codigo_Conta** | *código (9)* | O começo do código no PCASP: 62213 pega todas as contas abaixo dela. |
| **Tipo_Movimento** | *enumeração {saldo, debito, credito}* | --- |
| **Sinal** | *enumeração {soma, subtrai}* | --- |
| **Natureza_Receita** | *código (8), opcional* | Também pelo começo do código. |
| **Natureza_Despesa** | *código (8), opcional* | --- |
| **ID_Funcao** | *referência (Cad_Classe_Sistema, domínio = funcao_publica), opcional* | --- |
| **ID_Subfuncao** | *referência (Cad_Classe_Sistema, domínio = subfuncao_publica), opcional* | --- |
| **Fonte_De** | *código (3), opcional* | --- |
| **Fonte_Ate** | *código (3), opcional* | --- |
| **Indicador_Superavit** | *enumeração {financeiro, permanente}, opcional* | --- |
| **Exclui_Intra** | *booleano* | Tira o que é entre órgãos do mesmo ente (LRF, art. 50, § 1º). |

Cad_Conferencia_Publica

Uma igualdade que tem de fechar entre dois demonstrativos ou entre um demonstrativo e as contas.

*Vigência: sim.*

*Único: (Codigo_Conferencia, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conferencia_Publica** | *identificador* | --- |
| **Codigo_Conferencia** | *código (15)* | --- |
| **Descricao** | *texto (255)* | Por exemplo: receita do balanço orçamentário igual à do financeiro. |
| **Lado_Esquerdo** | *texto (500)* | --- |
| **Lado_Direito** | *texto (500)* | --- |
| **Efeito** | *enumeração {impede_assinar, avisa}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

11.2. Fechamento

Mov_Encerramento_Exercicio

Os passos do fechamento do ano, em ordem, com quem fez e quando.

*Vigência: não.*

*Único: (ID_Orgao_Publico, Exercicio, Etapa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Encerramento_Exercicio** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Exercicio** | *número* | --- |
| **Etapa** | *enumeração {revisao_empenhos, inscricao_restos, transferencia_saldo_poder, apuracao_resultado, encerramento_orcamento, abertura_exercicio, troca_fonte_ano_anterior}* | A ordem é esta. Uma etapa só começa com a anterior concluída. |
| **Situacao** | *enumeração {pendente, em_andamento, concluida, desfeita}* | --- |
| **Data_Hora_Conclusao** | *data e hora, opcional* | --- |
| **ID_Usuario** | *referência (Cad_Usuario), opcional* | --- |
| **ID_Lote** | *referência (Mov_Lote_Lancamento), opcional* | Os lançamentos da etapa. |

Mov_Disponibilidade_Caixa

O dinheiro de cada fonte contra o que se deve com ele. É o anexo 5 do RGF e a prova dos arts. 41-A, 42 e 55 da LRF.

*Vigência: não.*

*Único: (ID_Orgao_Publico, Exercicio, Periodo, ID_Fonte_Recurso).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Disponibilidade_Caixa** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Exercicio** | *número* | --- |
| **Periodo** | *número* | Quadrimestre ou semestre. |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Caixa_Bruto** | *número* | --- |
| **Restos_Processados_Anteriores** | *número* | --- |
| **Restos_Processados_Exercicio** | *número* | --- |
| **Restos_Nao_Processados_Anteriores** | *número* | --- |
| **Outras_Obrigacoes** | *número* | Consignação, retenção e outros valores de terceiros. |
| **Disponibilidade_Antes_Inscricao** | *número* | --- |
| **Restos_Nao_Processados_Exercicio** | *número* | O que se quer inscrever. |
| **Empenhos_Sem_Caixa** | *número* | O que não tem dinheiro na fonte (art. 55, III, b, 4). |
| **Disponibilidade_Liquida** | *número* | Negativa: falta dinheiro naquela fonte. |

Mov_Receita_Corrente_Liquida

A base dos limites de pessoal e de dívida: a receita do mês, as deduções e a soma de doze meses.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Receita_Corrente_Liquida** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Competencia** | *competência* | --- |
| **Receita_Corrente** | *número* | --- |
| **Deducao_Contribuicao_Servidor** | *número* | LRF, art. 2º, IV, c. |
| **Deducao_Compensacao_Previdenciaria** | *número* | O que se recebe pelo Comprev também sai da conta. |
| **Outras_Deducoes** | *número* | Fundeb e, nos Estados, a parte dos municípios. |
| **Emendas_Parlamentares** | *número* | Revisão 100 (documento 367): as emendas impositivas recebidas. Saem da base dos limites de pessoal e de dívida (Constituição, arts. 166, § 16, e 166-A, § 1º). |
| **Valor_Mes** | *número* | --- |
| **Valor_Doze_Meses** | *número* | O mês e os onze anteriores (art. 2º, § 3º). |

Cad_Meta_Fiscal

As metas da lei de diretrizes e a sua divisão por bimestre.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Exercicio, Tipo_Meta, Bimestre).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Meta_Fiscal** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Exercicio** | *número* | --- |
| **Tipo_Meta** | *enumeração {arrecadacao, resultado_primario, resultado_nominal, divida_consolidada}* | --- |
| **Bimestre** | *número* | 1 a 6; 0 no valor do ano. |
| **Valor_Meta** | *número* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | A lei de diretrizes. |

11.3. Emissão

Mov_Demonstrativo_Publico

Um demonstrativo de um período: do rascunho à publicação.

*Vigência: não.*

*Único: (ID_Demonstrativo_Publico, ID_Orgao_Publico, Exercicio, Periodo, Numero_Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Emissao_Demonstrativo** | *identificador* | --- |
| **ID_Demonstrativo_Publico** | *referência (Cad_Demonstrativo_Publico)* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Exercicio** | *número* | --- |
| **Periodo** | *número* | Bimestre, quadrimestre ou semestre; 1 no anual. |
| **Numero_Versao** | *número* | A retificação é versão nova. A publicada não muda. |
| **Consolidado** | *booleano* | Verdadeiro: todos os órgãos do ente, sem o que é entre eles. |
| **Situacao** | *enumeração {rascunho, conferido, assinado, publicado, homologado, retificado}* | homologado: aceito no Siconfi. |
| **ID_Prazo_Empresa** | *referência (Mov_Obrigacao_Prazo_Empresa), opcional* | O prazo e o aviso. |
| **Data_Publicacao** | *data, opcional* | --- |
| **Endereco_Publicacao** | *texto (255), opcional* | A página ou a edição do diário oficial. |
| **Protocolo_Siconfi** | *texto (50), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O PDF assinado. |
| **Motivo_Retificacao** | *texto (500), opcional* | --- |

Mov_Demonstrativo_Publico_Valor

Cada valor impresso, para que o relatório antigo não mude quando o modelo mudar.

*Vigência: não.*

*Único: (ID_Emissao_Demonstrativo, ID_Linha, ID_Demonstrativo_Coluna).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demonstrativo_Valor** | *identificador* | --- |
| **ID_Emissao_Demonstrativo** | *referência (Mov_Demonstrativo_Publico)* | --- |
| **ID_Linha** | *referência (Cad_Estrutura_Demonstrativo_Linha)* | --- |
| **ID_Demonstrativo_Coluna** | *referência (Cad_Demonstrativo_Publico_Coluna)* | --- |
| **Valor_Calculado** | *número* | --- |
| **Valor_Publicado** | *número* | --- |
| **Justificativa_Ajuste** | *texto (500), opcional* | Obrigatória quando os dois são diferentes (Portaria STN 642/2019, art. 9º, § 2º). |

Mov_Demonstrativo_Publico_Nota

As notas explicativas.

*Vigência: não.*

*Único: (ID_Emissao_Demonstrativo, Numero_Nota).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demonstrativo_Nota** | *identificador* | --- |
| **ID_Emissao_Demonstrativo** | *referência (Mov_Demonstrativo_Publico)* | --- |
| **Numero_Nota** | *número* | --- |
| **ID_Linha** | *referência (Cad_Estrutura_Demonstrativo_Linha), opcional* | A linha que a nota explica. |
| **Texto** | *texto* | --- |

Mov_Demonstrativo_Publico_Assinatura

Quem tem de assinar e quem já assinou.

*Vigência: não.*

*Único: (ID_Emissao_Demonstrativo, Papel, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demonstrativo_Assinatura** | *identificador* | --- |
| **ID_Emissao_Demonstrativo** | *referência (Mov_Demonstrativo_Publico)* | --- |
| **Papel** | *enumeração {titular_poder, contador, administracao_financeira, controle_interno, mesa_diretora, outro}* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Obrigatoria** | *booleano* | --- |
| **Data_Hora** | *data e hora, opcional* | --- |
| **ID_Assinatura** | *referência (Mov_Assinatura), opcional* | A prova da assinatura digital, quando feita no ERP. |

Mov_Conferencia_Publica

O resultado de cada conferência de uma emissão.

*Vigência: não.*

*Único: (ID_Emissao_Demonstrativo, ID_Conferencia_Publica).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conferencia_Resultado** | *identificador* | --- |
| **ID_Emissao_Demonstrativo** | *referência (Mov_Demonstrativo_Publico)* | --- |
| **ID_Conferencia_Publica** | *referência (Cad_Conferencia_Publica)* | --- |
| **Valor_Esquerdo** | *número* | --- |
| **Valor_Direito** | *número* | --- |
| **Confere** | *booleano* | --- |
| **Data_Hora** | *data e hora* | --- |

11.4. Regras

| **Nº** | **Regra** |
|---|---|
| **GP28** | O fechamento segue os sete passos. Desfazer um passo desfaz os seguintes, com registro |
| **GP29** | Empenho sem entrega e sem dinheiro na fonte não vira resto a pagar sozinho: o ERP lista, e o ordenador anula ou justifica |
| **GP30** | A disponibilidade é por fonte e por Poder. O total nunca esconde a fonte negativa |
| **GP31** | A conta do art. 41-A roda todo mês, com a projeção até 31/12. O ERP avisa quando faltar dinheiro |
| **GP32** | Fonte vinculada não cobre outra. O recurso livre pode cobrir, por ato do ordenador |
| **GP33** | A receita corrente líquida soma o mês e os onze anteriores. O mês fechado não muda |
| **GP34** | Pessoal acima do limite: um terço do excesso sai no primeiro quadrimestre e o resto no segundo. O ERP mostra o valor (LRF, art. 23) |
| **GP35** | Fim do bimestre com receita abaixo da meta: o ERP calcula a limitação de empenho e avisa os 30 dias (LRF, art. 9º) |
| **GP36** | O relatório nasce em rascunho, sai das contas e guarda cada valor |
| **GP37** | Valor mudado à mão pede justificativa e nota explicativa |
| **GP38** | Conferência que não fecha impede assinar. O rascunho sai assim mesmo, com o erro marcado |
| **GP39** | Relatório publicado não muda. Correção é versão nova, com o motivo |
| **GP40** | No consolidado do ente, sai o que é entre os próprios órgãos |
| **GP41** | A matriz de encerramento começa com o saldo final da de dezembro. Os restos a pagar entram na de dezembro |
| **GP42** | Situação B: a despesa de pessoal do RGF da câmara é conferida com a folha do ERP |
| **GP43** | Os prazos do ano nascem em janeiro, por órgão, com aviso 15 e 5 dias antes |

11.5. As 13 conferências (carga de `Cad_Conferencia_Publica`, à espera dos modelos; todas com `impede_assinar`)

| **Código** | **O que tem de fechar** |
|---|---|
| `CP01` | A receita realizada do balanço orçamentário é a receita orçamentária do financeiro |
| `CP02` | A despesa empenhada do orçamentário é a despesa orçamentária do financeiro |
| `CP03` | No financeiro, ingressos mais saldo anterior são iguais a dispêndios mais saldo seguinte |
| `CP04` | Empenhada menos liquidada é a inscrição de restos não processados |
| `CP05` | Liquidada menos paga é a inscrição de restos processados |
| `CP06` | O saldo seguinte do financeiro é o caixa do patrimonial |
| `CP07` | Caixa anterior mais a geração do fluxo é o caixa do patrimonial |
| `CP08` | Ativo é igual a passivo mais patrimônio líquido |
| `CP09` | Patrimônio líquido é o anterior mais o resultado das variações |
| `CP10` | O superávit financeiro é a soma das fontes (8.2.1.1.1) |
| `CP11` | A disponibilidade líquida de todas as fontes é o superávit financeiro |
| `CP12` | A soma dos empenhos é a despesa empenhada das contas |
| `CP13` | A soma dos pagamentos é a despesa paga das contas |

11.6. Os demonstrativos (carga de `Cad_Demonstrativo_Publico`, à espera dos modelos)

| **Código** | **O quê** | **Quando** | **Quem elabora** |
|---|---|---|---|
| BO, BF, BP, DVP, DFC | Demonstrações contábeis | anual | Executivo e cada órgão |
| DMPL | Demonstração das mutações do patrimônio líquido | anual | empresa estatal dependente |
| RREO 1, 2, 3, 4, 6, 7 | Orçamento; função; receita corrente líquida; previdência; resultados; restos a pagar | bimestral | Executivo |
| RREO 9, 10, 11, 13, 14 | Operações de crédito; projeção atuarial; venda de ativos; parcerias; simplificado | bimestral ou só no último: conferir no MDF de 2027 | Executivo |
| RREO 8 e 12 | Educação e saúde; vão ao Siope e ao Siops | bimestral | Executivo |
| RGF 1 | Despesa com pessoal | quadrimestral | cada Poder |
| RGF 2, 3 e 4 | Dívida; garantias; operações de crédito | quadrimestral | Executivo |
| RGF 5 | Caixa e restos a pagar | último quadrimestre | cada Poder |
| RGF 6 | Simplificado | quadrimestral | cada Poder |
| DCA I-AB, I-C, I-D, I-E, I-F, I-G, I-HI | Balanço patrimonial; receita; despesa por natureza e por função; restos a pagar por natureza e por função; variações | anual | Executivo |

**Sem carga de linhas, colunas e contas.** Dependem da 16ª edição do MDF, da 12ª do MCASP e do PCASP de 2027. A lista do RGF vem do art. 55 da LRF e de citações, e não do manual.

11.7. O que mudou

| **Onde** | **O que mudou** |
|---|---|
| As 13 entidades das seções 11.1 a 11.3 | **entidades novas** |
| `Cad_Loa` | **campo novo** `Relatorios_Semestrais` |
| `Cad_Estrutura_Demonstrativo` (arquivo 10) | valores novos em `Tipo_Demonstrativo` e `Finalidade` |

12\. Terceira etapa, parte 1: tributos do município e dívida ativa (documento 365)

12.1. Cadastros

Cad_Zona_Fiscal

A região da cidade que tem o mesmo valor de terreno.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Codigo_Zona).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Zona_Fiscal** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Codigo_Zona** | *código (20)* | --- |
| **Nome** | *texto (150)* | --- |

Cad_Imovel_Fiscal

O imóvel no cadastro da prefeitura. Não é Cad_Imovel, que é o imóvel da empresa cliente.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Inscricao_Imobiliaria).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Imovel_Fiscal** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Inscricao_Imobiliaria** | *código (30)* | --- |
| **Codigo_Cib** | *código (8), opcional* | O «CPF do imóvel». O prazo para os municípios que não são capital é de 24 meses (LC 214/2025, art. 266, II). |
| **Numero_Matricula** | *código (30), opcional* | --- |
| **Cartorio_Registro** | *texto (150), opcional* | --- |
| **Logradouro** | *texto (150)* | --- |
| **Numero** | *texto (10)* | --- |
| **Complemento** | *texto (100), opcional* | --- |
| **Bairro** | *texto (100), opcional* | --- |
| **Cep** | *código (8)* | --- |
| **Quadra** | *código (20), opcional* | --- |
| **Lote** | *código (20), opcional* | --- |
| **ID_Imovel_Origem** | *referência (Cad_Imovel_Fiscal), opcional* | De qual imóvel nasceu, no desmembramento ou na unificação. |
| **Situacao** | *enumeração {ativo, desmembrado, unificado, cancelado}* | --- |

Cad_Imovel_Fiscal_Caracteristica

O que decide o valor do imóvel em cada época. O lançamento usa a versão da data do fato gerador (CTN, art. 144).

*Vigência: sim.*

*Único: (ID_Imovel_Fiscal, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Imovel_Caracteristica** | *identificador* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal)* | --- |
| **ID_Zona_Fiscal** | *referência (Cad_Zona_Fiscal)* | --- |
| **Area_Terreno** | *número* | --- |
| **Testada** | *número, opcional* | Frente do lote, em metros. |
| **Fracao_Ideal** | *número, opcional* | Só no condomínio. |
| **Area_Construida** | *número* | Zero no terreno sem construção. |
| **Uso** | *enumeração {residencial, nao_residencial, misto, territorial}* | --- |
| **Padrao_Construcao** | *código (20), opcional* | --- |
| **Ano_Construcao** | *número, opcional* | --- |
| **Fator_Correcao** | *número* | Produto dos fatores da lei: esquina, topografia, idade. 1 quando não há. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Imovel_Fiscal_Titular

Quem responde pelo imposto: proprietário, dono do domínio útil ou possuidor (CTN, art. 34).

*Vigência: sim.*

*Único: (ID_Imovel_Fiscal, ID_Participante, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Imovel_Titular** | *identificador* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Papel** | *enumeração {proprietario, titular_dominio_util, possuidor}* | --- |
| **Percentual** | *número* | --- |
| **Recebe_Notificacao** | *booleano* | Quem recebe o carnê. |
| **Origem_Mudanca** | *enumeração {cartorio, itbi, declaracao, oficio}* | cartorio: o aviso que ele manda a cada 60 dias, no máximo (Resolução CNJ 547/2024, art. 4º). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Inscricao_Mobiliaria

A empresa ou o autônomo no cadastro do ISS e das taxas.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Inscricao_Municipal).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inscricao_Mobiliaria** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Inscricao_Municipal** | *código (20)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal), opcional* | Onde funciona. |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data, opcional* | --- |
| **Forma_Iss** | *enumeração {sobre_o_preco, valor_fixo, estimativa, simples_nacional, mei, nao_contribui}* | --- |

12.2. O que a lei do município diz

Cad_Tributo_Municipal

Cada tributo, taxa ou preço que o município cobra.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Codigo_Tributo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tributo_Municipal** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Codigo_Tributo** | *código (20)* | --- |
| **Nome** | *texto (150)* | --- |
| **Especie** | *enumeração {iptu, itbi, iss, taxa_policia, taxa_servico, contribuicao_melhoria, iluminacao_publica, multa_administrativa, preco_publico, outra}* | Decide a ordem do pagamento parcial (CTN, art. 163). |
| **Modalidade** | *enumeração {oficio, declaracao, homologacao}* | --- |
| **ID_Natureza_Receita** | *referência (Cad_Natureza_Receita)* | A do principal. O último dígito muda na multa, nos juros e na dívida ativa. |
| **Dias_Para_Inscrever** | *número* | Dias úteis até a dívida ativa: 90, ou o que a lei disser (CTN, art. 201, § 3º). |
| **Ato_Legal** | *texto (255)* | A lei do município. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Tributo_Municipal_Aliquota

As alíquotas e os valores fixos, por faixa e por uso.

*Vigência: sim.*

*Único: (ID_Tributo_Municipal, Uso, Valor_De, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tributo_Aliquota** | *identificador* | --- |
| **ID_Tributo_Municipal** | *referência (Cad_Tributo_Municipal)* | --- |
| **Uso** | *enumeração {residencial, nao_residencial, misto, territorial}, opcional* | Só no IPTU. Alíquota por **área** do imóvel não existe aqui: o STF a proibiu (Tema 1455). |
| **ID_Zona_Fiscal** | *referência (Cad_Zona_Fiscal), opcional* | --- |
| **Valor_De** | *número* | --- |
| **Valor_Ate** | *número, opcional* | --- |
| **Metodo** | *enumeração {por_faixa, valor_inteiro, valor_fixo}* | por_faixa: cada alíquota só sobre a sua parte. |
| **Aliquota** | *número, opcional* | --- |
| **Valor_Fixo** | *número, opcional* | --- |
| **Ato_Legal** | *texto (255)* | A lei do município. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Planta_Valores

O valor do metro quadrado do terreno e da construção.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Tipo_Valor, ID_Zona_Fiscal, Uso, Padrao_Construcao, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Planta_Valores** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Tipo_Valor** | *enumeração {terreno, construcao}* | --- |
| **ID_Zona_Fiscal** | *referência (Cad_Zona_Fiscal), opcional* | --- |
| **Uso** | *enumeração {residencial, nao_residencial, misto, territorial}, opcional* | --- |
| **Padrao_Construcao** | *código (20), opcional* | --- |
| **Valor_M2** | *número* | --- |
| **Forma_Atualizacao** | *enumeração {lei, decreto_ate_indice, decreto_criterio_em_lei}* | Decreto acima da inflação só com critérios na lei (CF, art. 156, § 1º, III). |
| **Ato_Legal** | *texto (255)* | A lei do município. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Tributo_Municipal_Encargo

Correção, juros e multa do atraso, segundo a lei do município.

*Vigência: sim.*

*Único: (ID_Tributo_Municipal, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tributo_Encargo** | *identificador* | --- |
| **ID_Tributo_Municipal** | *referência (Cad_Tributo_Municipal)* | --- |
| **ID_Indexador** | *referência (Cad_Classe_Sistema, domínio = tipo_indexador_financeiro), opcional* | --- |
| **Percentual_Juros_Mes** | *número, opcional* | --- |
| **Percentual_Multa_Dia** | *número, opcional* | --- |
| **Percentual_Multa_Maximo** | *número, opcional* | --- |
| **Usa_Selic** | *booleano* | Verdadeiro: a lei adota a Selic no lugar da correção e dos juros. |
| **Ato_Legal** | *texto (255)* | A lei do município. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Beneficio_Tributario_Municipal

Imunidade, isenção, desconto e remissão previstos.

*Vigência: sim.*

*Único: (ID_Tributo_Municipal, Codigo_Beneficio, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Beneficio_Municipal** | *identificador* | --- |
| **ID_Tributo_Municipal** | *referência (Cad_Tributo_Municipal)* | --- |
| **Codigo_Beneficio** | *código (20)* | --- |
| **Nome** | *texto (150)* | --- |
| **Tipo_Beneficio** | *enumeração {imunidade, isencao, reducao, desconto_pagamento_a_vista, remissao, anistia}* | --- |
| **Percentual** | *número* | --- |
| **Exige_Pedido** | *booleano* | --- |
| **Renuncia_Receita** | *booleano* | Entra no demonstrativo da renúncia (LRF, art. 14). O art. 41-A pode proibir benefício novo. |
| **Medida_Compensacao** | *texto (500), opcional* | Revisão 100 (documento 367): de onde vem a receita que compensa a renúncia. Sem ela, salvo exceção, a norma é nula (Constituição, art. 164-B, da EC 143/2026). |
| **Ato_Legal** | *texto (255)* | A lei do município. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Beneficio_Tributario_Concessao

O benefício dado a um imóvel ou a uma pessoa.

*Vigência: não.*

*Único: (ID_Beneficio_Municipal, ID_Participante, ID_Imovel_Fiscal, Data_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Beneficio_Concessao** | *identificador* | --- |
| **ID_Beneficio_Municipal** | *referência (Cad_Beneficio_Tributario_Municipal)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal), opcional* | --- |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data, opcional* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | O pedido. |
| **Situacao** | *enumeração {pedido, concedido, negado, cancelado}* | --- |

12.3. O crédito, do lançamento ao pagamento

Mov_Lancamento_Tributario

O ato que cria o crédito: quanto, de quem e por quê (CTN, art. 142).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Lancamento).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lancamento_Tributario** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Lancamento** | *código (20)* | --- |
| **ID_Tributo_Municipal** | *referência (Cad_Tributo_Municipal)* | --- |
| **Exercicio** | *número* | --- |
| **Competencia** | *competência, opcional* | Só no tributo do mês, como o ISS. |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal), opcional* | --- |
| **ID_Inscricao_Mobiliaria** | *referência (Cad_Inscricao_Mobiliaria), opcional* | --- |
| **Data_Fato_Gerador** | *data* | --- |
| **Valor_Base** | *número* | --- |
| **Valor_Principal** | *número* | --- |
| **Data_Notificacao** | *data, opcional* | Sem notificação, o crédito não existe para o devedor (art. 145). |
| **Forma_Notificacao** | *enumeração {carne, domicilio_eletronico, correio, pessoal, edital}, opcional* | --- |
| **Data_Constituicao_Definitiva** | *data, opcional* | Daqui corre a prescrição (art. 174). |
| **ID_Lancamento_Substituido** | *referência (Mov_Lancamento_Tributario), opcional* | A revisão é lançamento novo (art. 149). |
| **Situacao** | *enumeração {rascunho, notificado, impugnado, definitivo, substituido, anulado}* | --- |

Mov_Lancamento_Tributario_Memoria

A conta, linha por linha, para o contribuinte conferir.

*Vigência: não.*

*Único: (ID_Lancamento_Tributario, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lancamento_Memoria** | *identificador* | --- |
| **ID_Lancamento_Tributario** | *referência (Mov_Lancamento_Tributario)* | --- |
| **Ordem** | *número* | --- |
| **Descricao** | *texto (255)* | Por exemplo: terreno, construção, faixa de 100.000,00 a 300.000,00. |
| **Quantidade** | *número, opcional* | --- |
| **Valor_Unitario** | *número, opcional* | --- |
| **Percentual** | *número, opcional* | --- |
| **Valor** | *número* | --- |

Mov_Transmissao_Imovel

A venda ou a cessão que paga ITBI.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Declaracao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Transmissao_Imovel** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Declaracao** | *código (20)* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal)* | --- |
| **ID_Participante_Transmitente** | *referência (Cad_Participante)* | --- |
| **ID_Participante_Adquirente** | *referência (Cad_Participante)* | --- |
| **Natureza_Transmissao** | *enumeração {compra_venda, permuta, dacao, arrematacao, cessao_direitos, integralizacao_capital, fusao_incorporacao_cisao, outra}* | --- |
| **Data_Transacao** | *data* | --- |
| **Percentual_Transmitido** | *número* | --- |
| **Valor_Declarado** | *número* | --- |
| **Valor_Venal_Estimado** | *número, opcional* | Pelos critérios técnicos que o município divulga (CTN, art. 38, §§ 2º e 3º). |
| **Valor_Base** | *número* | --- |
| **Motivo_Base** | *enumeração {declarado_aceito, estimado, arbitrado, avaliacao_contraditoria}* | --- |
| **ID_Lancamento_Tributario** | *referência (Mov_Lancamento_Tributario), opcional* | --- |
| **Situacao** | *enumeração {declarada, em_analise, lancada, paga, nao_incide, cancelada}* | --- |

Mov_Auto_Infracao_Municipal

O auto de infração, com o que a lei exige nele (CTN, art. 208-B).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Auto).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Auto_Infracao** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Auto** | *código (20)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Data_Hora_Lavratura** | *data e hora* | --- |
| **Local_Lavratura** | *texto (150)* | --- |
| **Descricao_Fatos** | *texto* | --- |
| **Dispositivo_Infringido** | *texto (255)* | --- |
| **Penalidade_Aplicada** | *texto (255)* | --- |
| **Conduta** | *enumeração {comum, fraude_sonegacao_conluio, reincidencia}* | Teto da multa: 75%, 100% e 150% do tributo (art. 113-A). |
| **Percentual_Multa** | *número* | --- |
| **ID_Participante_Autuante** | *referência (Cad_Participante)* | Com cargo e matrícula. |
| **Data_Ciencia** | *data, opcional* | Daqui correm 20 dias úteis para impugnar (art. 208-D). |
| **ID_Lancamento_Tributario** | *referência (Mov_Lancamento_Tributario), opcional* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | A impugnação e os recursos. |

Mov_Credito_Parcela

Cada parcela do carnê ou da guia.

*Vigência: não.*

*Único: (ID_Lancamento_Tributario, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Credito_Parcela** | *identificador* | --- |
| **ID_Lancamento_Tributario** | *referência (Mov_Lancamento_Tributario)* | --- |
| **Numero_Parcela** | *número* | 0 na cota única. |
| **Data_Vencimento** | *data* | --- |
| **Valor_Principal** | *número* | --- |
| **Valor_Desconto** | *número* | Só até o vencimento da cota única. |
| **Saldo_Principal** | *número* | --- |
| **Codigo_Barras** | *código (48), opcional* | --- |
| **Identificador_Pix** | *texto (77), opcional* | --- |
| **Situacao** | *enumeração {aberta, suspensa, inscrita, parcelada, paga, cancelada, prescrita}* | --- |

Mov_Credito_Evento

O que suspende, retoma, extingue o crédito ou mexe na prescrição (CTN, arts. 151, 156 e 174).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Credito_Evento** | *identificador* | --- |
| **ID_Lancamento_Tributario** | *referência (Mov_Lancamento_Tributario)* | --- |
| **Tipo_Evento** | *enumeração {impugnacao, recurso, decisao_final, moratoria, deposito_integral, liminar, parcelamento, rompimento_parcelamento, transacao, arbitragem, mediacao, seguro_garantia, pagamento, compensacao, remissao, dacao_pagamento, decadencia, prescricao, decisao_judicial, despacho_citacao, protesto, reconhecimento_divida, extincao_execucao_sem_bens, falencia, execucao_extrajudicial, anulacao}* | --- |
| **Data_Evento** | *data* | --- |
| **Efeito_Exigibilidade** | *enumeração {suspende, retoma, extingue, nenhum}* | --- |
| **Efeito_Prescricao** | *enumeração {interrompe, suspende, retoma, nenhum}* | Interrompida, a contagem recomeça do zero (art. 174, § 3º). |
| **Valor** | *número, opcional* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Arrecadacao_Municipal

Um pagamento que entrou, pelo banco ou pelo Pix.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Chave_Arrecadacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Arrecadacao_Municipal** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Chave_Arrecadacao** | *texto (60)* | Autenticação do banco ou identificador do Pix: impede baixa em dobro. |
| **Data_Pagamento** | *data* | --- |
| **Data_Credito** | *data* | --- |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | --- |
| **Valor_Pago** | *número* | --- |
| **Valor_A_Devolver** | *número* | Pago a mais ou em dobro. |

Mov_Arrecadacao_Municipal_Item

Como o pagamento se dividiu entre as dívidas e entre principal, correção, juros e multa.

*Vigência: não.*

*Único: (ID_Arrecadacao_Municipal, ID_Credito_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Arrecadacao_Item** | *identificador* | --- |
| **ID_Arrecadacao_Municipal** | *referência (Mov_Arrecadacao_Municipal)* | --- |
| **ID_Credito_Parcela** | *referência (Mov_Credito_Parcela)* | --- |
| **Valor_Principal** | *número* | --- |
| **Valor_Correcao** | *número* | --- |
| **Valor_Juros** | *número* | --- |
| **Valor_Multa** | *número* | --- |

12.4. Dívida ativa

Mov_Divida_Ativa

A inscrição: o ato que confere a legalidade e transforma a dívida em título (CTN, arts. 201 e 202; Lei 6.830/1980, art. 2º).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Inscricao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Divida_Ativa** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Inscricao** | *código (20)* | --- |
| **Livro** | *código (20)* | A certidão tem de citar o livro e a folha. |
| **Folha** | *código (20)* | --- |
| **Data_Inscricao** | *data* | --- |
| **Natureza** | *enumeração {tributaria, nao_tributaria}* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | O devedor. |
| **Valor_Originario** | *número* | --- |
| **Data_Inicio_Encargos** | *data* | --- |
| **Forma_Calculo_Encargos** | *texto (500)* | --- |
| **Origem_Natureza_Divida** | *texto (255)* | --- |
| **Fundamento_Legal** | *texto (255)* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | O processo administrativo, se houve. |
| **ID_Usuario_Controle** | *referência (Cad_Usuario)* | Quem conferiu a certeza, o valor e a exigibilidade (art. 201, § 2º). |
| **Data_Controle** | *data* | --- |
| **Data_Limite_Prescricao** | *data* | O ERP recalcula a cada evento. |
| **Situacao** | *enumeração {inscrita, parcelada, suspensa, protestada, em_execucao, quitada, cancelada, prescrita}* | --- |

Mov_Divida_Ativa_Credito

As parcelas que entraram na inscrição.

*Vigência: não.*

*Único: (ID_Credito_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Divida_Credito** | *identificador* | --- |
| **ID_Divida_Ativa** | *referência (Mov_Divida_Ativa)* | --- |
| **ID_Credito_Parcela** | *referência (Mov_Credito_Parcela)* | --- |
| **Valor_Inscrito** | *número* | --- |

Mov_Divida_Ativa_Corresponsavel

Os corresponsáveis, que têm de estar no termo.

*Vigência: não.*

*Único: (ID_Divida_Ativa, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Divida_Corresponsavel** | *identificador* | --- |
| **ID_Divida_Ativa** | *referência (Mov_Divida_Ativa)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Motivo** | *enumeração {coproprietario, adquirente_do_imovel, sucessor, socio_administrador, solidario, outro}* | --- |

Mov_Certidao_Divida_Ativa

A CDA, que vai a protesto e à Justiça. Pode ser trocada até a sentença (CTN, art. 203).

*Vigência: não.*

*Único: (ID_Divida_Ativa, Numero_Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Certidao_Divida** | *identificador* | --- |
| **ID_Divida_Ativa** | *referência (Mov_Divida_Ativa)* | --- |
| **Numero_Certidao** | *código (30)* | --- |
| **Numero_Versao** | *número* | --- |
| **Data_Emissao** | *data* | --- |
| **Valor_Atualizado** | *número* | --- |
| **ID_Assinatura** | *referência (Mov_Assinatura), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento)* | --- |
| **Situacao** | *enumeração {vigente, substituida, cancelada}* | --- |

Mov_Cobranca_Divida_Ativa

Cada passo da cobrança. É a prova exigida antes da ação na Justiça (Resolução CNJ 547/2024, arts. 2º e 3º).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cobranca_Divida** | *identificador* | --- |
| **ID_Divida_Ativa** | *referência (Mov_Divida_Ativa)* | --- |
| **Tipo_Cobranca** | *enumeração {notificacao, proposta_acordo, protesto, cadastro_inadimplentes, averbacao_bens, execucao_judicial, execucao_extrajudicial}* | --- |
| **Data_Cobranca** | *data* | --- |
| **Situacao** | *enumeração {enviada, aceita, paga, recusada, cancelada, extinta}* | --- |
| **Motivo_Dispensa_Protesto** | *texto (255), opcional* | Só quando a ação vai sem protesto. |
| **Valor_Cobrado** | *número* | --- |
| **Custo** | *número, opcional* | --- |
| **Protocolo** | *texto (50), opcional* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | A execução fiscal. |

Mov_Parcelamento_Municipal

O acordo de parcelamento. Suspende a cobrança e zera a contagem da prescrição.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Acordo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Parcelamento_Municipal** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Acordo** | *código (20)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Data_Acordo** | *data* | --- |
| **Valor_Consolidado** | *número* | --- |
| **Quantidade_Parcelas** | *número* | --- |
| **Parcelas_Atraso_Rompe** | *número* | Quantas em atraso desfazem o acordo. |
| **Ato_Legal** | *texto (255)* | A lei do município. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O termo assinado: vale como confissão. |
| **Situacao** | *enumeração {ativo, quitado, rompido, cancelado}* | --- |

Mov_Parcelamento_Municipal_Debito

O que entrou no acordo.

*Vigência: não.*

*Único: (ID_Parcelamento_Municipal, ID_Credito_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Parcelamento_Debito** | *identificador* | --- |
| **ID_Parcelamento_Municipal** | *referência (Mov_Parcelamento_Municipal)* | --- |
| **ID_Credito_Parcela** | *referência (Mov_Credito_Parcela)* | --- |
| **Valor_Consolidado** | *número* | --- |

Mov_Parcelamento_Municipal_Parcela

As parcelas do acordo.

*Vigência: não.*

*Único: (ID_Parcelamento_Municipal, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Parcelamento_Parcela** | *identificador* | --- |
| **ID_Parcelamento_Municipal** | *referência (Mov_Parcelamento_Municipal)* | --- |
| **Numero_Parcela** | *número* | --- |
| **Data_Vencimento** | *data* | --- |
| **Valor** | *número* | --- |
| **Data_Pagamento** | *data, opcional* | --- |

Mov_Certidao_Negativa_Municipal

A certidão que o município emite. Mov_Certidao_Fiscal guarda a que a empresa recebe.

*Vigência: não.*

*Único: (Codigo_Autenticidade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Certidao_Negativa** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Codigo_Autenticidade** | *código (40)* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | --- |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal), opcional* | A do imóvel libera o comprador da dívida antiga (CTN, art. 130). |
| **Resultado** | *enumeração {negativa, positiva_com_efeito_de_negativa, positiva}* | --- |
| **Data_Hora_Emissao** | *data e hora* | --- |
| **Data_Validade** | *data* | --- |

Mov_Perda_Credito_Municipal

Quanto do que se tem a receber provavelmente não entra, por tributo e idade da dívida.

*Vigência: não.*

*Único: (ID_Orgao_Publico, Exercicio, ID_Tributo_Municipal, Faixa_Idade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Perda_Credito** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Exercicio** | *número* | --- |
| **ID_Tributo_Municipal** | *referência (Cad_Tributo_Municipal)* | --- |
| **Faixa_Idade** | *enumeração {a_vencer, ate_1_ano, de_1_a_3_anos, de_3_a_5_anos, acima_de_5_anos}* | --- |
| **Valor_Bruto** | *número* | --- |
| **Percentual_Recebido_Historico** | *número* | Quanto se recebeu dessa faixa nos três últimos anos. |
| **Valor_Ajuste** | *número* | --- |

12.5. Regras

| **Nº** | **Regra** |
|---|---|
| **TM1** | Tudo o que é alíquota, valor, desconto, juro e multa é da lei do município, com vigência. O ERP não traz padrão |
| **TM2** | O lançamento usa o cadastro e a lei da data do fato gerador. Mudar o cadastro depois não muda o imposto lançado |
| **TM3** | Cada lançamento guarda a conta, linha por linha. O contribuinte a vê |
| **TM4** | Alíquota de IPTU por área do imóvel: o ERP não aceita |
| **TM5** | Valor venal acima da inflação por decreto: o ERP pede a lei que traz os critérios |
| **TM6** | ITBI: parte do valor declarado. Para usar outro, pede o motivo e a memória da estimativa, e abre prazo para contestar |
| **TM7** | ISS: a alíquota efetiva cai de 2029 a 2032 e acaba em 2033, sem mudar o cadastro |
| **TM8** | Correção e juros somados não passam da Selic do período. O ERP corta no teto e mostra o corte |
| **TM9** | Multa de ofício acima do teto da lei: **o ERP impede** |
| **TM10** | Pagamento parcial segue a ordem do art. 163. Pago a mais vira valor a devolver |
| **TM11** | O mesmo pagamento não baixa duas vezes: a chave do banco ou do Pix é única |
| **TM12** | Benefício novo mostra a renúncia e consulta o art. 41-A da LRF (documento 363) |
| **TM13** | O prazo de inscrever conta em dias úteis. O ERP avisa com 30 e 10 dias e monta o lote |
| **TM14** | Só entra em dívida ativa o que uma pessoa conferiu. Crédito suspenso ou não notificado fica fora |
| **TM15** | Termo e certidão sem algum item obrigatório: **o ERP impede** |
| **TM16** | Cada evento recalcula a prescrição. O ERP avisa com 12, 6 e 3 meses |
| **TM17** | Cobrança em ordem: notificação com proposta de acordo, protesto e, por último, a Justiça |
| **TM18** | Execução abaixo do limite, sem bens conhecidos: o ERP não propõe |
| **TM19** | Parcelamento suspende a cobrança e a prescrição. Rompido, a dívida volta com o que falta, e a conta dos cinco anos recomeça |
| **TM20** | Certidão sai na hora: negativa, positiva com efeito de negativa ou positiva. Dívida só parcelada ou suspensa não impede |
| **TM21** | Dado do contribuinte é sigiloso. Inscrição em dívida ativa e parcelamento podem ser publicados (CTN, art. 198) |

12.6. Roteiros do crédito a receber (`Carga99`; **provisórios**)

Contas da IPC 02 do Tesouro (2013) e de orientação do Paraná (2025), que divergem nos últimos dígitos. O código está no nível em que as duas concordam.

| **Fato** | **Natureza** | **Débito** | **Crédito** |
|---|---|---|---|
| `lancamento_tributo` | patrimonial | 1.1.2.2 | 4.1 (Motor, pelo tributo) |
| `recebimento_credito_lancado` | patrimonial | 1.1.1 (F) | 1.1.2.2 |
| `recebimento_credito_lancado` | orçamentária | 6.2.1.1 | 6.2.1.2 |
| `recebimento_credito_lancado` | controle | 7.2.1.1 | 8.2.1.1.1 |
| `inscricao_divida_ativa` | patrimonial | 1.2.1.1.1 | 1.1.2.2 |
| `inscricao_divida_ativa` | controle | 8.3.2.1 | 8.3.2.3 |
| `atualizacao_divida_ativa` | patrimonial | 1.2.1.1.1 | 4.4.2 |
| `recebimento_divida_ativa` | patrimonial | 1.1.1 (F) | 1.2.1.1.1 |
| `recebimento_divida_ativa` | orçamentária | 6.2.1.1 | 6.2.1.2 |
| `recebimento_divida_ativa` | controle | 7.2.1.1 | 8.2.1.1.1 |
| `perda_credito` | patrimonial | 3.6.1 | 1.1.2.9 ou 1.2.1.1.1.99 |
| `cancelamento_credito` | patrimonial | 3.6.5 | 1.1.2.2 ou 1.2.1.1.1 |

**Com tributo lançado, `arrecadacao` (seção 9) não serve:** ela reconheceria o ganho duas vezes. Fica para a receita que não tem lançamento antes, como a transferência.

12.7. O que mudou

| **Onde** | **O que mudou** |
|---|---|
| As 29 entidades das seções 12.1 a 12.4 | **entidades novas** |
| `Mov_Receita_Arrecadacao.Origem_Tipo` | valor novo `divida_ativa` |
| `Cad_Roteiro_Contabil_Publico.Evento` | sete fatos novos |

**Sem carga:** alíquotas, planta de valores, encargos e benefícios são da lei de cada município.

13\. Terceira etapa, parte 2: convênios, precatórios, dívida pública e adiantamentos (documento 367)

13.1. Convênios e emendas

Cad_Instrumento_Repasse

O convênio, o contrato de repasse ou a emenda: dinheiro com destino certo e com contas a prestar.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Numero_Instrumento, Posicao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Instrumento_Repasse** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Numero_Instrumento** | *código (30)* | O do Transferegov ou o do sistema do Estado. |
| **Posicao** | *enumeração {recebedor, concedente}* | O município recebe da União ou do Estado, ou repassa a uma entidade. |
| **Tipo_Instrumento** | *enumeração {convenio, contrato_repasse, transferencia_especial, transferencia_finalidade_definida, termo_colaboracao, termo_fomento, outro}* | transferencia_especial é a «emenda Pix» (Constituição, art. 166-A). |
| **ID_Participante** | *referência (Cad_Participante)* | A outra parte. |
| **Esfera_Origem** | *enumeração {uniao, estado, municipio, outra}* | --- |
| **Objeto** | *texto* | --- |
| **Data_Assinatura** | *data, opcional* | Vazia na transferência especial, que não tem convênio. |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data* | O prazo original. A prorrogação fica no aditivo. |
| **Valor_Repasse** | *número* | --- |
| **Valor_Contrapartida** | *número* | Zero quando não há. |
| **Valor_Capital** | *número* | Quanto do repasse é investimento. |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria), opcional* | Conta só deste instrumento. Vazia até o banco abrir. |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Numero_Emenda** | *código (20), opcional* | --- |
| **Autor_Emenda** | *texto (150), opcional* | Vai à transparência. |
| **ID_Participante_Gestor** | *referência (Cad_Participante), opcional* | Quem acompanha. |
| **Situacao** | *enumeração {proposta, condicao_suspensiva, vigente, em_prestacao_contas, aprovado, aprovado_com_ressalva, rejeitado, rescindido, cancelado}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Instrumento_Repasse_Aditivo

A mudança de prazo, valor ou meta.

*Vigência: não.*

*Único: (ID_Instrumento_Repasse, Numero_Aditivo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Aditivo** | *identificador* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse)* | --- |
| **Numero_Aditivo** | *número* | --- |
| **Data_Pedido** | *data* | Até 60 dias antes do fim (Decreto 11.531/2023, art. 15). |
| **Data_Aprovacao** | *data, opcional* | --- |
| **Nova_Data_Fim** | *data, opcional* | --- |
| **Valor_Repasse_Acrescimo** | *número* | Negativo quando diminui. |
| **Valor_Contrapartida_Acrescimo** | *número* | --- |
| **Justificativa** | *texto* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Cad_Instrumento_Repasse_Meta

As metas e as etapas do plano de trabalho.

*Vigência: não.*

*Único: (ID_Instrumento_Repasse, Numero_Meta, Numero_Etapa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Meta** | *identificador* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse)* | --- |
| **Numero_Meta** | *número* | --- |
| **Numero_Etapa** | *número* | Zero na linha da meta. |
| **Descricao** | *texto (500)* | --- |
| **Quantidade_Prevista** | *número* | --- |
| **Unidade_Medida** | *texto (20)* | --- |
| **Quantidade_Executada** | *número* | --- |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa), opcional* | --- |
| **Valor_Previsto** | *número* | --- |
| **Data_Inicio_Prevista** | *data* | --- |
| **Data_Fim_Prevista** | *data* | --- |

Mov_Instrumento_Repasse_Parcela

O cronograma: quanto cada parte põe, e quando.

*Vigência: não.*

*Único: (ID_Instrumento_Repasse, Origem_Parcela, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Parcela** | *identificador* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse)* | --- |
| **Origem_Parcela** | *enumeração {repasse, contrapartida}* | --- |
| **Numero_Parcela** | *número* | --- |
| **Data_Prevista** | *data* | --- |
| **Valor_Previsto** | *número* | --- |
| **Data_Realizada** | *data, opcional* | --- |
| **Valor_Realizado** | *número, opcional* | --- |
| **ID_Receita_Arrecadacao** | *referência (Mov_Receita_Arrecadacao), opcional* | Quando o ente recebe. |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | Quando o ente repassa. |

Mov_Instrumento_Repasse_Despesa

Cada gasto do instrumento, com a parte de cada origem.

*Vigência: não.*

*Único: (ID_Instrumento_Repasse, ID_Liquidacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Despesa** | *identificador* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse)* | --- |
| **ID_Liquidacao** | *referência (Mov_Liquidacao)* | A nota, o credor e a data vêm daqui. |
| **ID_Repasse_Meta** | *referência (Cad_Instrumento_Repasse_Meta), opcional* | --- |
| **Valor_Repasse** | *número* | --- |
| **Valor_Contrapartida** | *número* | --- |
| **Valor_Rendimento** | *número* | --- |
| **Situacao_Conferencia** | *enumeração {pendente, aceita, glosada}* | --- |
| **Motivo_Glosa** | *texto (500), opcional* | --- |

Mov_Instrumento_Repasse_Rendimento

Quanto o dinheiro parado rendeu no mês. Pertence ao instrumento, e não ao caixa livre.

*Vigência: não.*

*Único: (ID_Instrumento_Repasse, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Rendimento** | *identificador* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse)* | --- |
| **Competencia** | *competência* | --- |
| **Valor** | *número* | --- |
| **ID_Receita_Arrecadacao** | *referência (Mov_Receita_Arrecadacao), opcional* | --- |

Mov_Instrumento_Repasse_Prestacao

A prestação de contas: a do ano e a final.

*Vigência: não.*

*Único: (ID_Instrumento_Repasse, Tipo_Prestacao, Exercicio, Numero_Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Prestacao** | *identificador* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse)* | --- |
| **Tipo_Prestacao** | *enumeração {parcial, relatorio_gestao, final}* | relatorio_gestao é o da transferência especial, até 30/06. |
| **Exercicio** | *número* | --- |
| **Numero_Versao** | *número* | --- |
| **Data_Prazo** | *data* | Calculada pelo ERP. |
| **Data_Envio** | *data, opcional* | --- |
| **Protocolo** | *texto (50), opcional* | --- |
| **Total_Repasse** | *número* | --- |
| **Total_Contrapartida** | *número* | --- |
| **Total_Rendimento** | *número* | --- |
| **Total_Gasto** | *número* | --- |
| **Saldo_Devolver_Concedente** | *número* | --- |
| **Saldo_Ficar_Ente** | *número* | --- |
| **Data_Devolucao** | *data, opcional* | Até 30 dias do fim (Decreto 11.531/2023, art. 20, § 1º). |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | A devolução. |
| **Situacao** | *enumeração {rascunho, enviada, em_analise, em_diligencia, aprovada, aprovada_com_ressalva, rejeitada, tomada_contas_especial}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Instrumento_Repasse_Comunicacao

Os avisos que a lei manda fazer quando o dinheiro chega.

*Vigência: não.*

*Único: (ID_Repasse_Parcela, Destinatario).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Repasse_Comunicacao** | *identificador* | --- |
| **ID_Repasse_Parcela** | *referência (Mov_Instrumento_Repasse_Parcela)* | --- |
| **Destinatario** | *enumeração {poder_legislativo, tribunal_contas_uniao, tribunal_contas_local, conselho_controle_social}* | --- |
| **Data_Prazo** | *data* | 30 dias do recebimento (LC 210/2024, art. 8º, parágrafo único). |
| **Data_Envio** | *data, opcional* | --- |
| **Protocolo** | *texto (50), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

13.2. Precatórios

Mov_Precatorio

Dívida que a Justiça mandou o ente pagar (Constituição, art. 100).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Tribunal, Numero_Requisicao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Precatorio** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | O órgão ou a autarquia condenada. |
| **Tipo_Requisicao** | *enumeração {precatorio, pequeno_valor}* | --- |
| **Tribunal** | *texto (20)* | --- |
| **Numero_Requisicao** | *código (30)* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | --- |
| **Natureza_Credito** | *enumeração {alimentar, comum}* | --- |
| **Credito_Tributario** | *booleano* | Verdadeiro: corrige só pela Selic. |
| **Data_Expedicao** | *data* | --- |
| **Data_Apresentacao** | *data* | Decide o ano em que se paga. No pequeno valor, a data da entrega. |
| **Exercicio_Orcamento** | *número* | Apresentado até 1º de fevereiro: o ano seguinte. Depois: mais um. |
| **Data_Limite_Pagamento** | *data* | --- |
| **Valor_Principal** | *número* | --- |
| **Valor_Juros_Original** | *número* | Os que já vieram na conta do juiz. |
| **Data_Base** | *data* | --- |
| **Saldo_Atualizado** | *número* | --- |
| **Situacao** | *enumeração {recebido, em_conferencia, no_orcamento, em_mora, suspenso, parcelado, em_acordo, pago, cancelado}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O ofício. |

Mov_Precatorio_Credor

Quem recebe. Na venda do crédito entra uma linha para o comprador.

*Vigência: não.*

*Único: (ID_Precatorio, ID_Participante, Papel).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Precatorio_Credor** | *identificador* | --- |
| **ID_Precatorio** | *referência (Mov_Precatorio)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Papel** | *enumeração {titular, sucessor, cessionario, advogado}* | --- |
| **Valor** | *número* | --- |
| **Preferencia** | *enumeração {nenhuma, idade, doenca_grave, deficiencia}* | Art. 100, § 2º. Dado sensível: só com permissão. O cessionário não a herda (§ 13). |
| **Data_Comunicacao_Cessao** | *data, opcional* | A venda só vale depois de avisada ao tribunal e ao ente (§ 14). |
| **Data_Fim** | *data, opcional* | Quando deixou de ser o credor. |

Mov_Precatorio_Evento

O que muda o saldo ou a situação.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Precatorio_Evento** | *identificador* | --- |
| **ID_Precatorio** | *referência (Mov_Precatorio)* | --- |
| **Tipo_Evento** | *enumeração {atualizacao, pagamento_tribunal, acordo_direto, compensacao, parcelamento, suspensao, retomada, sequestro, retificacao, cancelamento}* | --- |
| **Data_Evento** | *data* | --- |
| **Valor_Correcao** | *número* | --- |
| **Valor_Juros** | *número* | --- |
| **Valor_Desagio** | *número* | Só no acordo. |
| **Valor_Baixa** | *número* | --- |
| **Aplicou_Selic** | *booleano* | Verdadeiro quando a Selic foi menor que a inflação mais 2%. |
| **Historico** | *texto (500), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Cad_Precatorio_Faixa_Limite

A tabela do art. 100, § 23: quanto da receita o ente destina aos precatórios.

*Vigência: sim.*

*Único: (Estoque_Acima_De, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Precatorio_Faixa** | *identificador* | --- |
| **Estoque_Acima_De** | *número* | Percentual da dívida em atraso sobre a receita. O valor exato fica na faixa de baixo. |
| **Estoque_Ate** | *número, opcional* | --- |
| **Percentual_Receita** | *número* | --- |
| **Fundamento_Legal** | *texto (150)* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Precatorio_Plano_Anual

A conta do ano: a dívida em atraso em 1º de janeiro, a faixa e o valor.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Exercicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Precatorio_Plano** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Exercicio** | *número* | --- |
| **Receita_Corrente_Liquida** | *número* | A do ano anterior. |
| **Estoque_Em_Mora** | *número* | Em 1º de janeiro, atualizado e com juros. |
| **Percentual_Estoque** | *número* | --- |
| **Percentual_Limite** | *número* | --- |
| **Valor_Limite** | *número* | --- |
| **Valor_Acima_Limite** | *número* | Pode, com dotação própria (§ 28). |
| **Valor_Previsto_Loa** | *número* | --- |
| **Situacao** | *enumeração {rascunho, informado_tribunal, cumprido, descumprido}* | Descumprido: o limite cai, e as contas podem ser bloqueadas (§ 27). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Precatorio_Aporte

O dinheiro que vai para a conta do tribunal. É ele que para a correção (§ 30).

*Vigência: não.*

*Único: (ID_Precatorio_Plano, Numero_Aporte).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Precatorio_Aporte** | *identificador* | --- |
| **ID_Precatorio_Plano** | *referência (Mov_Precatorio_Plano_Anual)* | --- |
| **Numero_Aporte** | *número* | --- |
| **Data_Prevista** | *data* | --- |
| **Valor_Previsto** | *número* | --- |
| **Data_Aporte** | *data, opcional* | --- |
| **Valor_Aporte** | *número, opcional* | --- |
| **ID_Empenho** | *referência (Mov_Empenho), opcional* | --- |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | --- |
| **Data_Certificacao** | *data, opcional* | Quando o tribunal confirmou. |

13.3. Dívida pública

Cad_Divida_Publica

Cada empréstimo, parcelamento ou dívida reconhecida do ente (Lei 4.320/1964, arts. 92 e 98).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Contrato).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Divida_Publica** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Numero_Contrato** | *código (30)* | --- |
| **Tipo_Divida** | *enumeração {operacao_credito_interna, operacao_credito_externa, antecipacao_receita, parcelamento_rgps, parcelamento_rpps, parcelamento_outros_tributos, refinanciamento_uniao, titulo, divida_reconhecida, outra}* | --- |
| **ID_Participante_Credor** | *referência (Cad_Participante)* | --- |
| **Objeto** | *texto (500)* | --- |
| **Lei_Autorizativa** | *texto (255)* | Sem lei, não há contrato (LRF, art. 32, § 1º, I). |
| **Processo_Verificacao** | *texto (30), opcional* | O número do pedido no Tesouro ou no banco. |
| **Data_Contratacao** | *data* | --- |
| **Data_Ultimo_Vencimento** | *data* | --- |
| **Valor_Contratado** | *número* | --- |
| **Moeda** | *código (3)* | --- |
| **ID_Indexador** | *referência (Cad_Classe_Sistema, domínio = tipo_indexador_financeiro), opcional* | --- |
| **Taxa_Juros_Ano** | *número* | --- |
| **Sistema_Amortizacao** | *enumeração {sac, price, parcela_unica, outro}* | --- |
| **Entra_Na_Divida_Consolidada** | *booleano* | Prazo acima de 12 meses, ou menos com receita no orçamento (LRF, art. 29, § 3º). |
| **Entra_No_Limite_Anual** | *booleano* | Se conta nos 16% do ano. |
| **Garantia_Dada** | *texto (255), opcional* | Por exemplo: retenção no Fundo de Participação. |
| **Situacao** | *enumeração {em_contratacao, vigente, quitada, cancelada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Divida_Publica_Evento

O que aumenta ou diminui o saldo sem ser parcela.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Divida_Evento** | *identificador* | --- |
| **ID_Divida_Publica** | *referência (Cad_Divida_Publica)* | --- |
| **Tipo_Evento** | *enumeração {liberacao, correcao, variacao_cambial, juros_incorporados, amortizacao_extraordinaria, renegociacao, reconhecimento, cancelamento}* | --- |
| **Data_Evento** | *data* | --- |
| **Valor** | *número* | Negativo quando diminui. |
| **ID_Receita_Arrecadacao** | *referência (Mov_Receita_Arrecadacao), opcional* | Na liberação. |
| **Historico** | *texto (500), opcional* | --- |

Mov_Divida_Publica_Parcela

Cada parcela, com o principal separado dos juros.

*Vigência: não.*

*Único: (ID_Divida_Publica, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Divida_Parcela** | *identificador* | --- |
| **ID_Divida_Publica** | *referência (Cad_Divida_Publica)* | --- |
| **Numero_Parcela** | *número* | --- |
| **Data_Vencimento** | *data* | Separa o curto do longo prazo no balanço. |
| **Valor_Principal** | *número* | --- |
| **Valor_Juros** | *número* | --- |
| **Valor_Encargos** | *número* | --- |
| **ID_Empenho** | *referência (Mov_Empenho), opcional* | --- |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | --- |
| **Data_Pagamento** | *data, opcional* | --- |
| **Valor_Pago** | *número, opcional* | --- |

Mov_Garantia_Publica

A garantia que o ente deu ou recebeu (LRF, art. 40).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Publica** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Sentido** | *enumeração {concedida, recebida}* | --- |
| **ID_Divida_Publica** | *referência (Cad_Divida_Publica), opcional* | Quando garante dívida própria. |
| **ID_Participante** | *referência (Cad_Participante)* | Quem foi garantido, ou quem garantiu. |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data* | --- |
| **Valor_Garantido** | *número* | --- |
| **Valor_Contragarantia** | *número* | Não pode ser menor que a garantia, salvo para órgão do próprio ente (§ 1º). |
| **Valor_Honrado** | *número* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Apuracao_Divida

A conta do quadrimestre: a dívida, o limite e o prazo para voltar a ele (LRF, arts. 30 e 31).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Exercicio, Quadrimestre).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Apuracao_Divida** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Exercicio** | *número* | --- |
| **Quadrimestre** | *número* | --- |
| **Divida_Contratual** | *número* | --- |
| **Precatorios_Vencidos** | *número* | Os não pagos no ano em que estavam no orçamento (art. 30, § 7º). |
| **Outras_Dividas** | *número* | --- |
| **Deducoes** | *número* | Caixa e aplicações, menos os restos a pagar processados. |
| **Divida_Consolidada_Liquida** | *número* | --- |
| **Receita_Corrente_Liquida** | *número* | --- |
| **Percentual** | *número* | --- |
| **Percentual_Limite** | *número* | --- |
| **Valor_Excesso** | *número* | --- |
| **Quadrimestre_Em_Excesso** | *número* | Zero dentro do limite. Do 1º ao 3º, o prazo para voltar. |
| **Operacoes_Credito_Ano** | *número* | --- |
| **Servico_Divida_Ano** | *número* | --- |
| **Garantias_Concedidas** | *número* | --- |
| **Despesa_Capital_Ano** | *número* | Para a regra de ouro (Constituição, art. 167, III). |

13.4. Adiantamentos

Cad_Suprimento_Regra

O que a lei do ente permite pagar por adiantamento, até quanto e em que prazo.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Codigo_Regra, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Suprimento_Regra** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Codigo_Regra** | *código (20)* | --- |
| **Descricao** | *texto (255)* | --- |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa), opcional* | Vazia: vale para todas as da regra. |
| **Valor_Maximo** | *número* | --- |
| **Valor_Maximo_Por_Compra** | *número, opcional* | --- |
| **Dias_Aplicacao** | *número* | Dias para gastar. Parâmetro de cada cliente: o ERP não traz valor de fábrica (Q367-2). |
| **Dias_Prestacao** | *número* | Dias para prestar contas, depois do prazo de gastar. Parâmetro de cada cliente, sem valor de fábrica (Q367-2). |
| **Ato_Legal** | *texto (255)* | A lei do ente (Lei 4.320/1964, art. 68). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Suprimento_Fundos

O adiantamento entregue a um servidor. Não é o adiantamento de salário.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Numero_Suprimento).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Suprimento_Fundos** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Suprimento** | *número* | --- |
| **ID_Suprimento_Regra** | *referência (Cad_Suprimento_Regra)* | --- |
| **ID_Participante_Servidor** | *referência (Cad_Participante)* | Quem recebe e responde. |
| **ID_Empenho** | *referência (Mov_Empenho)* | --- |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | --- |
| **Forma_Entrega** | *enumeração {cartao, conta_especifica, transferencia, especie}* | --- |
| **Finalidade** | *texto (500)* | --- |
| **Data_Concessao** | *data* | --- |
| **Valor_Concedido** | *número* | --- |
| **Data_Limite_Aplicacao** | *data* | --- |
| **Data_Limite_Prestacao** | *data* | --- |
| **Data_Prestacao** | *data, opcional* | --- |
| **Valor_Comprovado** | *número* | --- |
| **Valor_Devolvido** | *número* | --- |
| **Valor_Glosado** | *número* | --- |
| **ID_Participante_Aprovador** | *referência (Cad_Participante), opcional* | Não pode ser o próprio servidor. |
| **Situacao** | *enumeração {solicitado, concedido, em_prestacao, aprovado, aprovado_com_glosa, em_alcance, cancelado}* | em_alcance: não prestou contas no prazo ou deve dinheiro. |

Mov_Suprimento_Fundos_Despesa

Cada compra feita com o adiantamento.

*Vigência: não.*

*Único: (ID_Suprimento_Fundos, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Suprimento_Despesa** | *identificador* | --- |
| **ID_Suprimento_Fundos** | *referência (Mov_Suprimento_Fundos)* | --- |
| **Ordem** | *número* | --- |
| **Data_Despesa** | *data* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O fornecedor, quando cadastrado. |
| **Documento_Fiscal** | *texto (50)* | --- |
| **Chave_Acesso** | *código (50), opcional* | A mesma nota não entra duas vezes. |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa)* | --- |
| **Descricao** | *texto (255)* | --- |
| **Valor** | *número* | --- |
| **Situacao** | *enumeração {apresentada, aceita, glosada}* | --- |
| **Motivo_Glosa** | *texto (255), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O comprovante. |

13.5. Regras

| **Nº** | **Regra** |
|---|---|
| **CD1** | Cada instrumento tem a sua conta e a sua fonte. Pagar por outra conta: **o ERP impede** |
| **CD2** | Gasto fora do prazo do instrumento: **o ERP impede**. Fora do plano de trabalho: avisa e pede justificativa |
| **CD3** | Cada gasto diz quanto saiu do repasse, da contrapartida e do rendimento |
| **CD4** | O rendimento fica no instrumento e só paga o objeto dele (Lei 14.133, art. 184, § 4º) |
| **CD5** | O ERP calcula os prazos e avisa com 60, 30 e 10 dias |
| **CD6** | A sobra volta na proporção do que cada parte pôs |
| **CD7** | Dinheiro parado: avisa com 180, 300 e 350 dias. Em 365, a conta do convênio federal pode ser bloqueada |
| **CD8** | Emenda Pix paga pessoal ou dívida: **o ERP impede**. O dinheiro que entra já abre os avisos de 30 dias |
| **CD9** | A emenda sai da receita usada nos limites de pessoal e de dívida |
| **CD10** | O ano de pagar o precatório vem da data de apresentação. Digitar outro pede motivo |
| **CD11** | Correção pela menor das duas contas. Dívida tributária, só Selic |
| **CD12** | A faixa do limite compara valores, e não o percentual arredondado. O ERP propõe esse valor no orçamento, e a prefeitura pode pôr mais, com dotação própria |
| **CD13** | O ente deposita no tribunal, que paga o credor. O depósito para a correção na data dele |
| **CD14** | Depósito previsto e não feito: aviso ao prefeito e ao contador, com o que acontece |
| **CD15** | Dívida pequena: prazo de 2 meses contado da entrega. O limite local não pode ficar abaixo do maior benefício do INSS |
| **CD16** | Trocar o credor pede a data em que a venda foi avisada. Doença e deficiência só aparecem para quem tem permissão |
| **CD17** | Precatório não pago no ano do orçamento entra na dívida consolidada |
| **CD18** | Credor com dívida ativa no município: o ERP mostra. Não desconta sozinho |
| **CD19** | Empréstimo sem lei que autorize: **o ERP impede** |
| **CD20** | Antes de contratar, confere os limites, a regra de ouro e o fim do mandato |
| **CD21** | Antecipação de receita: de 10 de janeiro a 10 de dezembro, uma por vez e nunca no último ano do mandato |
| **CD22** | A cada quadrimestre apura a dívida. Avisa em 90% e, acima do limite, mostra o prazo para voltar |
| **CD23** | As parcelas dos próximos 12 meses são curto prazo. O ERP separa e propõe a dotação do ano |
| **CD24** | Adiantamento só no que a lei local permite. Com dois abertos ou contas em atraso: **o ERP impede** |
| **CD25** | Comprovado, mais devolvido, tem de dar o valor recebido. A diferença é dívida do servidor. O ERP monta a cobrança, e o desconto na folha pede autorização ou processo |
| **CD26** | Quem gastou não aprova as próprias contas |
| **CD27** | Os dias para gastar e para prestar contas são **parâmetros de cada cliente**, com vigência. O ERP não traz valor pronto. Mudar o parâmetro não altera o adiantamento já entregue |

13.6. Roteiros (`Carga100`; **provisórios**)

**De memória, menos a de suprimentos a pagar (2.1.8.9.1), lida no manual federal.** O código está no primeiro nível de que tenho segurança. As contas de precatório dependem da natureza da dívida e saem do Motor. Nada aqui é validado antes do PCASP de 2027.

| **Fato** | **Natureza** | **Débito** | **Crédito** |
|---|---|---|---|
| `concessao_adiantamento` | patrimonial | 1.1.3 | 2.1.8.9.1 |
| `prestacao_adiantamento` | patrimonial | 3 (Motor) | 1.1.3 |
| `ingresso_operacao_credito` | patrimonial | 1.1.1 (F) | 2.2.2 |
| `divida_longo_para_curto` | patrimonial | 2.2.2 | 2.1.2 |
| `juros_divida` | patrimonial | 3.4.1 | 2.1.2 |
| `reconhecimento_precatorio` | patrimonial | Motor | Motor |
| `aporte_precatorio` | patrimonial | Motor | 1.1.1 (F) |

**Sem roteiro, à espera do MCASP de 2027:** `adiantamento_nao_comprovado`, `atualizacao_divida`, `atualizacao_precatorio`, `ingresso_convenio`, `execucao_convenio` e `devolucao_convenio`.

13.7. Cargas (`Carga100`; pasta `carga_publica`)

| **Tabela** | **Linhas** | **Situação** |
|---|---|---|
| `Cad_Precatorio_Faixa_Limite` | 9 | validada: Constituição, art. 100, § 23, I a IX (EC 136/2025) |
| `Cad_Limite_Fiscal` | 10 | validada: Resoluções do Senado 40/2001, art. 3º, e 43/2001, arts. 7º, 9º e 10. A garantia pode chegar a 32% nas condições do art. 9º, parágrafo único |

**Sem carga:** `Cad_Suprimento_Regra`. Os prazos e os valores do adiantamento são parâmetros de cada cliente (CD27).

13.8. O que mudou

| **Onde** | **O que mudou** |
|---|---|
| As 22 entidades das seções 13.1 a 13.4 | **entidades novas** |
| `Cad_Beneficio_Tributario_Municipal.Medida_Compensacao` | campo novo (Constituição, art. 164-B) |
| `Mov_Receita_Corrente_Liquida.Emendas_Parlamentares` | campo novo |
| `Mov_Receita_Arrecadacao.Origem_Tipo` | valores novos `instrumento_repasse` e `operacao_credito` |
| `Cad_Limite_Fiscal.Tipo_Limite` | cinco limites da dívida |
| `Mov_Extraorcamentario.Tipo_Valor` | valor novo `antecipacao_receita` |
| `Cad_Roteiro_Contabil_Publico.Evento` | treze fatos novos |

14\. Quarta etapa: bens públicos, almoxarifado e arrendamento (documento 375)

14.1. O bem público

Cad_Bem_Publico

O que só o setor público precisa saber de um bem. O resto está no cadastro do ativo (arquivo 01).

*Vigência: não.*

*Único: (ID_Ativo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Bem_Publico** | *identificador* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Categoria** | *enumeração {movel, imovel, infraestrutura, patrimonio_cultural}* | --- |
| **Destinacao** | *enumeração {uso_comum, uso_especial, dominical}* | Código Civil, art. 99. Só o dominical pode ser vendido (arts. 100 e 101). |
| **No_Balanco** | *booleano* | Falso só quando não há medida confiável, como em parte do patrimônio cultural. |
| **Motivo_Fora_Balanco** | *texto (500), opcional* | Obrigatório quando No_Balanco é falso. Vai para a nota. |
| **ID_Liquidacao** | *referência (Mov_Liquidacao), opcional* | A despesa que comprou ou construiu. |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso), opcional* | --- |
| **ID_Instrumento_Repasse** | *referência (Cad_Instrumento_Repasse), opcional* | Bem comprado com convênio. |
| **ID_Imovel_Fiscal** | *referência (Cad_Imovel_Fiscal), opcional* | --- |
| **Matricula_Imovel** | *código (40), opcional* | --- |
| **Extensao** | *número, opcional* | Em rua, estrada e rede. |
| **Unidade_Extensao** | *enumeração {metro, quilometro, metro_quadrado}, opcional* | --- |
| **Manutencao_Adiada** | *número, opcional* | Quanto falta gastar para pôr o bem em ordem. Só informa. |

Cad_Politica_Mensuracao_Bem

Como cada classe é medida depois da compra (NBC TSP 37, itens 24 a 30).

*Vigência: sim.*

*Único: (ID_Empresa, ID_Ativo_Classe, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Politica_Mensuracao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Ativo_Classe** | *referência (Cad_Ativo_Imobilizado_Classe)* | A escolha vale para a classe toda. |
| **Modelo** | *enumeração {custo, valor_corrente}* | --- |
| **Base_Valor_Corrente** | *enumeração {valor_operacional, valor_justo}, opcional* | Valor operacional no bem de serviço; valor justo no bem que rende. |
| **Revisao_Meses** | *número, opcional* | De quanto em quanto tempo reavaliar. |
| **Valor_Minimo_Registro** | *número, opcional* | Abaixo dele, o bem fica só no controle físico. Escolha do ente. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O ato que aprovou a política. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

14.2. Cessão, desfazimento e ocorrência

Mov_Cessao_Bem

O empréstimo de um bem público, sem pagamento (IPC 12), visto por quem cede ou por quem recebe.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Numero).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cessao** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Numero** | *código (30)* | --- |
| **Papel** | *enumeração {cedente, cessionario}* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | A outra parte. |
| **Modalidade** | *enumeração {cessao_uso, comodato, permissao, autorizacao, direito_real_uso, aforamento, entrega}* | --- |
| **Clausula** | *enumeração {condicao, restricao, precaria}* | condicao: descumpriu, devolve. restricao: limita o uso, sem devolver. precaria: quem cede continua controlando, e o bem não sai do balanço dele (leitura minha). |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data, opcional* | --- |
| **Data_Devolucao** | *data, opcional* | --- |
| **Encargo** | *texto (500), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O termo. |

Mov_Cessao_Bem_Item

Cada bem do termo.

*Vigência: não.*

*Único: (ID_Cessao, ID_Ativo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cessao_Item** | *identificador* | --- |
| **ID_Cessao** | *referência (Mov_Cessao_Bem)* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | --- |
| **Valor** | *número* | Quem cede: valor contábil. Quem recebe: valor justo ou, sem ele, o contábil de quem cedeu. |
| **Valor_Cumprido** | *número* | A parte da condição já cumprida. |

Mov_Desfazimento

O processo de venda, doação, permuta ou descarte (Lei 14.133, art. 76).

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Numero_Processo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Desfazimento** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Numero_Processo** | *código (40)* | --- |
| **Forma** | *enumeração {leilao, doacao, permuta, dacao, venda_orgao_publico, investidura, descarte}* | --- |
| **Interesse_Publico** | *texto (1000)* | --- |
| **ID_Documento_Avaliacao** | *referência (Cad_Documento), opcional* | Sempre obrigatória, menos no descarte. |
| **Lei_Autorizativa** | *texto (200), opcional* | Obrigatória no imóvel, salvo o que veio de processo judicial ou de dação. |
| **Fundamento_Sem_Leilao** | *texto (200), opcional* | Obrigatório fora do leilão. |
| **ID_Participante_Destino** | *referência (Cad_Participante), opcional* | --- |
| **Data_Conclusao** | *data, opcional* | --- |
| **ID_Receita_Arrecadacao** | *referência (Mov_Receita_Arrecadacao), opcional* | Receita de capital. |
| **Status** | *enumeração {aberto, avaliado, autorizado, concluido, cancelado}* | --- |

Mov_Desfazimento_Item

Cada bem do processo.

*Vigência: não.*

*Único: (ID_Desfazimento, ID_Ativo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Desfazimento_Item** | *identificador* | --- |
| **ID_Desfazimento** | *referência (Mov_Desfazimento)* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | --- |
| **Classificacao** | *enumeração {em_uso, ocioso, recuperavel, antieconomico, irrecuperavel}* | --- |
| **Valor_Avaliacao** | *número* | --- |
| **Valor_Final** | *número, opcional* | --- |
| **ID_Ativo_Baixa** | *referência (Mov_Ativo_Baixa), opcional* | --- |

Mov_Bem_Ocorrencia

Extravio, furto ou dano: a apuração e a reposição.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Numero_Processo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ocorrencia** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Numero_Processo** | *código (40)* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado), opcional* | Vazio quando é material do almoxarifado. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | --- |
| **Tipo** | *enumeração {extravio, furto_roubo, dano, diferenca_inventario}* | --- |
| **Data_Ocorrencia** | *data* | --- |
| **Data_Comunicacao** | *data* | --- |
| **ID_Participante_Responsavel** | *referência (Cad_Participante), opcional* | Só depois da apuração. |
| **Resultado** | *enumeração {em_apuracao, sem_responsavel, uso_normal, responsavel_identificado}* | --- |
| **Reposicao** | *enumeração {conserto, substituicao, indenizacao}, opcional* | --- |
| **Valor_Apurado** | *número, opcional* | --- |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | A cobrança do responsável. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | Boletim, sindicância ou relatório. |

14.3. Regras

| **Nº** | **Regra** |
|---|---|
| **BP1** | Bem permanente não sai do almoxarifado sem plaqueta e termo assinado |
| **BP2** | Troca de responsável ou de local fecha o termo antigo e abre outro |
| **BP3** | Bem não encontrado abre a apuração. A baixa espera o resultado |
| **BP4** | Bem achado sem registro entra por avaliação |
| **BP5** | Parte que custa muito e dura diferente do resto deprecia separada |
| **BP6** | Trocar uma parte tira do balanço o valor da parte velha |
| **BP7** | Bem fora do balanço tem motivo escrito e vai para a nota |
| **BP8** | Bem de uso do povo ou do serviço não vai a leilão sem mudar a destinação antes |
| **BP9** | Sem avaliação, e sem lei no caso de imóvel, o processo de venda não anda |
| **BP10** | O dinheiro da venda entra em fonte própria e não paga despesa corrente |
| **BP11** | O inventário só fecha quando bate com a contabilidade, conta a conta |
| **BP12** | Bem de convênio não é vendido nem doado sem a prestação de contas aprovada (escolha do ERP) |
| **AP1** | Aluguel simbólico entra pelo preço de mercado, com a diferença em subsídio |
| **AP2** | Sem preço de mercado, entra pelo que se paga, com nota explicativa |

BP1 a BP6 valem também para a empresa que ligar o controle de bens (Q375-1). As tabelas de local, termo, inventário e baixa estão no arquivo 01, seção 75.

14.4. Roteiros (`Carga103`; **provisórios**)

Contas no nível em que a IPC 12 do Tesouro e as notas de Santa Catarina e de Curitiba não divergem.

| **Fato** | **Débito** | **Crédito** | **Fonte** |
|--------------------------------|----------------|----------------|----------------|
| Doação de bem recebida | 1.2.3 | 4.5.9.1 | SC, Curitiba |
| Transferência: quem manda | 3.5.9.1 | 1.2.3 | Curitiba |
| Transferência: quem recebe | 1.2.3 | 4.5.9.1 | SC, Curitiba |
| Depreciação | 3.3.3.1 | 1.2.3.8 | SC, Curitiba |
| Perda do valor recuperável | 3.6.1.5 | 1.2.3.9 | SC, Curitiba |
| Extravio, furto e sinistro | 3.6.3.1 | 1.2.3 | Curitiba |
| Bem inservível | 3.6.5.1 | 1.2.3 | SC, Curitiba |
| Doação de bem feita | 3.5.9.1 | 1.2.3 | SC, Curitiba |
| Cessão feita, com condição | 1.1.3.8 ou 1.2.1.2 | 1.2.3 | IPC 12 |
| Condição cumprida, quem cede | 3.6.5 | 1.1.3.8 | IPC 12 |
| Cessão feita, com restrição | 3.6.5 | 1.2.3 | IPC 12 |
| Cessão recebida, com condição | 1.2.3 | 2.1.8 ou 2.2.8 | IPC 12 |
| Condição cumprida, quem recebe | 2.1.8 | 4.5 | IPC 12 |
| Cessão recebida, com restrição | 1.2.3 | 4.5 | IPC 12 |
| Consumo do almoxarifado | 3 (Motor) | 1.1.5.6 | SC |
| Perda de estoque | 3.6.3.3 | 1.1.5 | SC |
| Ajuste do valor do estoque | 3.6.1.8 | 1.1.5.9 | SC |
| Doação de estoque recebida | 1.1.5.6 | 4.5.9.1 | SC |
| Doação de estoque feita | 3.5.9.1 | 1.1.5 | SC |

**Sem conta, à espera do PCASP de 2027:** arrendamento, reavaliação e ganho ou perda na venda.

15\. Quinta etapa: custo do serviço público, consórcios, venda de créditos e depósitos judiciais (documento 390)

15.1. Custo do serviço público

Cad_Modelo_Custo_Publico

Como o ente apura custo: o método, o estágio e o ato que criou o sistema.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Modelo_Custo** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Metodo_Custeio** | *enumeração {direto, absorcao_parcial, absorcao_integral}* | NBC TSP 34, itens 35 a 42. Mudar o método pede nota (item 36). |
| **Estagio** | *enumeração {inicial, estruturado, gerenciado, estrategico}* | O estágio do Guia de Custos, que o cliente escolhe (Q390-3). |
| **Periodicidade** | *enumeração {mensal, bimestral, quadrimestral, anual}* | A do relatório. A apuração é mensal. |
| **Diferenca_Tolerada** | *número* | Quanto a soma pode diferir do balanço sem impedir a publicação. O padrão é zero. |
| **Numero_Ato** | *código (40), opcional* | O decreto ou a portaria. |
| **Data_Ato** | *data, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Objeto_Custo_Publico

O que se quer medir: a escola, o posto, a creche ou o setor de apoio.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Objeto_Custo** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Codigo** | *código (30)* | --- |
| **Nome** | *texto (200)* | --- |
| **Tipo** | *enumeração {finalistico, suporte}* | suporte: trabalha para os outros, e o custo é repassado. |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **ID_Dimensao_Contabil_Valor** | *referência (Cad_Dimensao_Contabil_Valor)* | O **centro de custo que já existe** (Q390-2). Os lançamentos chegam por ele. |
| **ID_Objeto_Pai** | *referência (Cad_Objeto_Custo_Publico), opcional* | A secretaria a que pertence. |
| **Area** | *enumeração {educacao, saude, assistencia_social, seguranca, limpeza_urbana, transporte, cultura_esporte, administracao, legislativo, outra}* | --- |
| **Complexidade** | *enumeração {atencao_basica, media, alta, educacao_basica, educacao_especializada, educacao_profissional, educacao_superior}, opcional* | Guia, Anexo 3, item 4. |
| **Modelo_Gestao** | *enumeração {direta, indireta, organizacao_social, terceirizada, consorcio_publico, outro}* | Guia, Anexo 3, item 3.6. |
| **Localizacao** | *enumeração {urbana, rural, transicao}* | --- |
| **Turno** | *enumeração {matutino, vespertino, noturno, integral, ininterrupto}, opcional* | --- |
| **Ano_Ativacao** | *número, opcional* | --- |
| **Ano_Ultima_Reforma** | *número, opcional* | --- |
| **Unidade_Entrega** | *enumeração {aluno, atendimento, familia, beneficiario, tonelada, quilometro, metro_quadrado, processo, outra}, opcional* | Pelo que se divide o custo. Obrigatória no finalístico. |
| **ID_Participante_Responsavel** | *referência (Cad_Participante), opcional* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Objeto_Custo_Publico_Funcao

As funções de governo que a unidade atende. A soma dos percentuais é 100.

*Vigência: sim.*

*Único: (ID_Objeto_Custo, ID_Funcao, ID_Subfuncao, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Objeto_Funcao** | *identificador* | --- |
| **ID_Objeto_Custo** | *referência (Cad_Objeto_Custo_Publico)* | --- |
| **ID_Funcao** | *referência (Cad_Classe_Sistema, domínio = funcao_publica)* | --- |
| **ID_Subfuncao** | *referência (Cad_Classe_Sistema, domínio = subfuncao_publica), opcional* | --- |
| **Percentual** | *número* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Elemento_Custo

O tipo de gasto, na tabela do Guia de Custos.

*Vigência: sim.*

*Único: (Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Elemento_Custo** | *identificador* | --- |
| **Codigo** | *código (12)* | No formato N.DD.A.EE do Guia. Os níveis de cima também são linhas. |
| **Nome** | *texto (200)* | --- |
| **Nivel** | *enumeração {natureza, detalhamento, agrupamento, elemento}* | --- |
| **ID_Elemento_Pai** | *referência (Cad_Elemento_Custo), opcional* | --- |
| **Natureza** | *enumeração {custos, perdas, reparticao_receita, outras_reducoes, ajustes}* | Só custos chega às unidades. |
| **Atribuivel** | *booleano* | Verdadeiro em pessoal ativo e funcionamento. O resto sai só no total. |
| **Estagio** | *enumeração {inicial, estruturado, gerenciado, estrategico}, opcional* | A partir de quando o Guia pede este gasto. |
| **ID_Driver** | *referência (Cad_Driver_Custo), opcional* | A base de rateio padrão, para o que não for direto. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Elemento_Custo_Conta

As contas de despesa patrimonial de cada elemento. Cada conta entra em um elemento só.

*Vigência: sim.*

*Único: (ID_Conta, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Elemento_Conta** | *identificador* | --- |
| **ID_Elemento_Custo** | *referência (Cad_Elemento_Custo)* | --- |
| **ID_Conta** | *referência (Cad_Conta_Contabil)* | Conta da classe 3. As contas abaixo dela seguem o mesmo elemento, salvo linha própria. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Elemento_Custo_Criterio

A escolha do ente quando ele não usa a base padrão.

*Vigência: sim.*

*Único: (ID_Ente_Federativo, ID_Elemento_Custo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Elemento_Criterio** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **ID_Elemento_Custo** | *referência (Cad_Elemento_Custo)* | --- |
| **Forma** | *enumeração {direto, medida_de_consumo, base_de_rateio, nao_atribui}* | A ordem da NBC TSP 34, item 54. |
| **ID_Driver** | *referência (Cad_Driver_Custo), opcional* | --- |
| **Publico_Considerado** | *enumeração {atendidos_e_servidores, atendidos, servidores, conforme_o_caso}, opcional* | Quem conta na base de pessoas. |
| **Justificativa** | *texto (1000)* | Vai para a nota explicativa (itens 57 e 73). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Objeto_Custo_Medida

As quantidades do mês de cada unidade: alunos, atendimentos, servidores, metros quadrados.

*Vigência: não.*

*Único: (ID_Objeto_Custo, Competencia, Tipo_Medida, ID_Driver).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Objeto_Medida** | *identificador* | --- |
| **ID_Objeto_Custo** | *referência (Cad_Objeto_Custo_Publico)* | --- |
| **Competencia** | *competência* | --- |
| **Tipo_Medida** | *enumeração {entrega, capacidade, atendidos, servidores, area_util, base_propria}* | entrega divide o custo. capacidade é o máximo que a unidade atende. |
| **ID_Driver** | *referência (Cad_Driver_Custo), opcional* | Obrigatório em base_propria. |
| **Quantidade** | *número* | --- |
| **Origem** | *enumeração {folha, cadastro_imovel, sistema_externo, manual}* | --- |
| **ID_Usuario** | *referência (Cad_Usuario), opcional* | Quem digitou. Obrigatório em manual. |

Mov_Custo_Publico_Apuracao

A apuração do mês e a prova de que ela bate com o balanço.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Competencia, Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Custo_Apuracao** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Competencia** | *competência* | --- |
| **Versao** | *número* | 1 na primeira. Publicada não muda: a correção é versão nova. |
| **ID_Modelo_Custo** | *referência (Cad_Modelo_Custo_Publico)* | --- |
| **Total_Custos** | *número* | --- |
| **Total_Perdas** | *número* | --- |
| **Total_Reparticao_Receita** | *número* | --- |
| **Total_Outras_Reducoes** | *número* | --- |
| **Total_Ajustes** | *número* | --- |
| **Total_Vpd** | *número* | O total das contas da classe 3 no mês. |
| **Diferenca** | *número* | A soma dos cinco menos o total. |
| **Custo_Sem_Unidade** | *número* | Custo atribuível que ficou sem unidade. Tem de ser explicado. |
| **Situacao** | *enumeração {rascunho, conferida, publicada, substituida}* | --- |
| **Data_Publicacao** | *data, opcional* | --- |
| **Nota_Explicativa** | *texto, opcional* | NBC TSP 34, itens 72 e 73. |

Mov_Custo_Publico_Item

O custo de cada elemento em cada unidade, com o caminho por que chegou.

*Vigência: não.*

*Único: (ID_Custo_Apuracao, ID_Objeto_Custo, ID_Elemento_Custo, Forma, ID_Driver).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Custo_Item** | *identificador* | --- |
| **ID_Custo_Apuracao** | *referência (Mov_Custo_Publico_Apuracao)* | --- |
| **ID_Objeto_Custo** | *referência (Cad_Objeto_Custo_Publico)* | --- |
| **ID_Elemento_Custo** | *referência (Cad_Elemento_Custo)* | --- |
| **Forma** | *enumeração {direto, medida_de_consumo, base_de_rateio}* | --- |
| **ID_Driver** | *referência (Cad_Driver_Custo), opcional* | --- |
| **Quantidade_Base** | *número, opcional* | A da unidade. |
| **Total_Base** | *número, opcional* | A de todas as unidades. |
| **Valor** | *número* | --- |

Mov_Custo_Publico_Repasse

O custo do setor de apoio que passa às unidades que ele atende.

*Vigência: não.*

*Único: (ID_Custo_Apuracao, ID_Objeto_Origem, ID_Objeto_Destino).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Custo_Repasse** | *identificador* | --- |
| **ID_Custo_Apuracao** | *referência (Mov_Custo_Publico_Apuracao)* | --- |
| **ID_Objeto_Origem** | *referência (Cad_Objeto_Custo_Publico)* | --- |
| **ID_Objeto_Destino** | *referência (Cad_Objeto_Custo_Publico)* | --- |
| **ID_Driver** | *referência (Cad_Driver_Custo)* | --- |
| **Quantidade_Base** | *número* | --- |
| **Total_Base** | *número* | --- |
| **Valor** | *número* | --- |

Mov_Custo_Publico_Objeto

O resultado do mês em cada unidade.

*Vigência: não.*

*Único: (ID_Custo_Apuracao, ID_Objeto_Custo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Custo_Objeto** | *identificador* | --- |
| **ID_Custo_Apuracao** | *referência (Mov_Custo_Publico_Apuracao)* | --- |
| **ID_Objeto_Custo** | *referência (Cad_Objeto_Custo_Publico)* | --- |
| **Custo_Direto** | *número* | --- |
| **Custo_Rateado** | *número* | --- |
| **Custo_Recebido_Apoio** | *número* | --- |
| **Custo_Total** | *número* | --- |
| **Quantidade_Entrega** | *número, opcional* | --- |
| **Custo_Unitario** | *número (19,8), opcional* | Total dividido pela entrega. Vazio quando não houve entrega. |
| **Capacidade** | *número, opcional* | --- |
| **Custo_Unitario_Capacidade** | *número (19,8), opcional* | Só informa (Q390-4). Não muda o custo. |
| **Custo_Por_Consorcio** | *número* | O serviço que o consórcio prestou, tirado da prestação de contas (Q390-5). **Fica fora do Custo_Total e da conferência com o balanço.** |

15.2. Consórcio público

Cad_Consorcio_Publico

O consórcio, visto pelo município ou pelo próprio consórcio (Q390-6).

*Vigência: não.*

*Único: (ID_Empresa, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consorcio** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | O cliente: o município ou o consórcio. |
| **ID_Participante** | *referência (Cad_Participante)* | O consórcio. |
| **Posicao** | *enumeração {consorciado, proprio_consorcio}* | --- |
| **Natureza_Juridica** | *enumeração {associacao_publica, direito_privado}* | Lei 11.107, art. 1º, § 1º. A associação pública é da administração indireta de todos (art. 6º, § 1º). |
| **Objeto** | *texto (1000)* | --- |
| **Data_Inicio** | *data* | Quando ganhou personalidade jurídica. |
| **Data_Fim** | *data, opcional* | A extinção. |
| **ID_Tribunal_Contas** | *referência (Cad_Participante), opcional* | O tribunal do prefeito que representa o consórcio (art. 9º). |
| **Detalhe_Despesa_Rateio** | *enumeração {elemento, subelemento}* | O tribunal decide até onde abrir. O mínimo do Tesouro é o elemento. |
| **Informa_Irrf_Por_Ente** | *booleano* | Verdadeiro onde o tribunal exige, como em Minas (IN 01/2026, art. 25). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Cad_Consorcio_Ente

Cada ente do consórcio e a lei que o autorizou.

*Vigência: não.*

*Único: (ID_Consorcio, ID_Participante, Data_Entrada).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consorcio_Ente** | *identificador* | --- |
| **ID_Consorcio** | *referência (Cad_Consorcio_Publico)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | O município ou o Estado. |
| **Numero_Lei** | *código (40)* | A lei que ratificou o protocolo (art. 5º). |
| **Data_Entrada** | *data* | --- |
| **Situacao** | *enumeração {ativo, suspenso, retirado, excluido}* | A exclusão exige suspensão antes (art. 8º, § 5º). |
| **Data_Saida** | *data, opcional* | --- |
| **Motivo_Saida** | *texto (500), opcional* | A saída não apaga dívida já assumida (art. 11, § 2º). |

Mov_Contrato_Rateio

O contrato que autoriza mandar dinheiro ao consórcio. Um por ente e por ano.

*Vigência: não.*

*Único: (ID_Consorcio_Ente, Exercicio, Numero_Contrato).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Rateio** | *identificador* | --- |
| **ID_Consorcio_Ente** | *referência (Cad_Consorcio_Ente)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Contrato** | *código (30)* | --- |
| **Data_Assinatura** | *data, opcional* | Só com a dotação confirmada (Decreto 6.017, art. 13, § 2º). |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data* | Não passa da vigência da dotação, salvo projeto do plano plurianual (art. 16). |
| **Projeto_Plurianual** | *booleano* | --- |
| **Percentual_Participacao** | *número* | A parte do ente. Divide a falta de caixa do consórcio (Portaria 274, art. 11, § 3º). |
| **Valor_Total** | *número* | --- |
| **Situacao** | *enumeração {proposta, vigente, encerrado, rescindido}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | Sai na internet (art. 14). |

Mov_Contrato_Rateio_Item

A classificação da despesa do contrato. Despesa genérica é proibida.

*Vigência: não.*

*Único: (ID_Contrato_Rateio, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Rateio_Item** | *identificador* | --- |
| **ID_Contrato_Rateio** | *referência (Mov_Contrato_Rateio)* | --- |
| **Numero_Item** | *número* | --- |
| **ID_Dotacao** | *referência (Cad_Dotacao), opcional* | Obrigatória no município. |
| **ID_Empenho** | *referência (Mov_Empenho), opcional* | --- |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa)* | --- |
| **ID_Funcao** | *referência (Cad_Classe_Sistema, domínio = funcao_publica)* | --- |
| **ID_Subfuncao** | *referência (Cad_Classe_Sistema, domínio = subfuncao_publica), opcional* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | A mesma nos dois lados. |
| **Pessoal** | *booleano* | Verdadeiro: paga pessoal. É o que conta no limite quando a prestação não chega. |
| **Valor** | *número* | --- |

Mov_Contrato_Rateio_Parcela

Cada repasse do contrato.

*Vigência: não.*

*Único: (ID_Contrato_Rateio, Numero_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Rateio_Parcela** | *identificador* | --- |
| **ID_Contrato_Rateio** | *referência (Mov_Contrato_Rateio)* | --- |
| **Numero_Parcela** | *número* | --- |
| **Data_Vencimento** | *data* | --- |
| **Valor** | *número* | --- |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | No município. |
| **ID_Receita_Arrecadacao** | *referência (Mov_Receita_Arrecadacao), opcional* | No consórcio. |
| **Data_Pagamento** | *data, opcional* | --- |
| **Valor_Pago** | *número, opcional* | --- |

Mov_Consorcio_Prestacao

A prestação de contas do consórcio a cada ente, por período.

*Vigência: não.*

*Único: (ID_Contrato_Rateio, Competencia, Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consorcio_Prestacao** | *identificador* | --- |
| **ID_Contrato_Rateio** | *referência (Mov_Contrato_Rateio)* | --- |
| **Competencia** | *competência* | O último mês do período. |
| **Versao** | *número* | A correção é versão nova. |
| **Data_Limite** | *data* | 15 dias depois do período, ou o prazo da lei do ente (Portaria 274, art. 12). |
| **Data_Recebimento** | *data, opcional* | Vazia: não chegou. |
| **Valor_Transferido** | *número* | --- |
| **Insuficiencia_Caixa** | *número* | A parte do ente. Vai para a disponibilidade de caixa do RGF. |
| **Valor_Irrf_Retido** | *número* | O imposto de renda retido que é do ente (Constituição, art. 158, I). |
| **Tratamento** | *enumeração {aguardando, execucao_informada, pior_caso}* | pior_caso: passou do prazo (Q390-7). |
| **Situacao_Contas** | *enumeração {a_comprovar, a_aprovar, aprovada, rejeitada}* | --- |

Mov_Consorcio_Prestacao_Item

A despesa que o consórcio fez com o dinheiro do ente.

*Vigência: não.*

*Único: (ID_Consorcio_Prestacao, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_Item** | *identificador* | --- |
| **ID_Consorcio_Prestacao** | *referência (Mov_Consorcio_Prestacao)* | --- |
| **Numero_Item** | *número* | --- |
| **ID_Natureza_Despesa** | *referência (Cad_Natureza_Despesa)* | Até o elemento. |
| **ID_Funcao** | *referência (Cad_Classe_Sistema, domínio = funcao_publica)* | --- |
| **ID_Subfuncao** | *referência (Cad_Classe_Sistema, domínio = subfuncao_publica), opcional* | --- |
| **ID_Fonte_Recurso** | *referência (Cad_Fonte_Recurso)* | --- |
| **Pessoal** | *booleano* | --- |
| **ID_Objeto_Custo** | *referência (Cad_Objeto_Custo_Publico), opcional* | A unidade que recebeu o serviço. Alimenta o custo por consórcio. |
| **Valor_Empenhado** | *número* | --- |
| **Valor_Liquidado** | *número* | --- |
| **Valor_Pago** | *número* | --- |
| **Valor_Restos_Pagar** | *número* | --- |

Mov_Consorcio_Cota

O que muda a quantidade de cotas de cada ente (IPC 10).

*Vigência: não.*

*Único: (ID_Consorcio_Ente, Data_Movimento, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consorcio_Cota** | *identificador* | --- |
| **ID_Consorcio_Ente** | *referência (Cad_Consorcio_Ente)* | --- |
| **Data_Movimento** | *data* | --- |
| **Sequencia** | *número* | --- |
| **Tipo** | *enumeração {rateio, bem, dinheiro_sem_rateio, direito, saida, ajuste}* | Contrato comum de serviço não gera cota. |
| **Valor** | *número* | --- |
| **Valor_Cota** | *número (19,8)* | O patrimônio dividido pelas cotas, antes do movimento. O primeiro é 1. |
| **Quantidade** | *número (19,8)* | Valor dividido pelo valor da cota. Negativa na saída. |
| **ID_Rateio_Parcela** | *referência (Mov_Contrato_Rateio_Parcela), opcional* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado), opcional* | --- |

Mov_Consorcio_Cota_Posicao

Quanto vale a parte de cada ente numa data.

*Vigência: não.*

*Único: (ID_Consorcio_Ente, Data_Base).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cota_Posicao** | *identificador* | --- |
| **ID_Consorcio_Ente** | *referência (Cad_Consorcio_Ente)* | --- |
| **Data_Base** | *data* | --- |
| **Patrimonio_Liquido** | *número* | O do consórcio. |
| **Total_Cotas** | *número (19,8)* | --- |
| **Cotas_Ente** | *número (19,8)* | --- |
| **Percentual** | *número (19,8)* | --- |
| **Valor_Anterior** | *número* | --- |
| **Valor_Participacao** | *número* | Zero quando o patrimônio é negativo. Só vira dívida se o ente assumiu obrigação pelo consórcio (IPC 10, § 33). |
| **Resultado** | *número* | O ganho ou a perda do período. Vai ao resultado do ente. |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

15.3. Venda de créditos e depósitos judiciais

Mov_Cessao_Credito

A venda do direito de receber créditos do ente (Lei 4.320, art. 39-A).

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Contrato).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cessao_Credito** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Contrato** | *código (40)* | --- |
| **Numero_Lei_Autorizativa** | *código (40)* | A lei própria do ente (§ 1º, VI). |
| **ID_Participante_Comprador** | *referência (Cad_Participante)* | Empresa privada ou fundo da CVM. Não pode ser banco que o ente controla (§ 8º). |
| **Por_Empresa_Proposito_Especifico** | *booleano* | § 7º. |
| **Data_Contrato** | *data* | --- |
| **Data_Fim_Mandato** | *data* | --- |
| **Data_Limite** | *data* | 90 dias antes do fim do mandato (§ 1º, VII). Passou: só se o pagamento inteiro for depois do mandato. |
| **Valor_Nominal** | *número* | --- |
| **Percentual_Desconto** | *número* | --- |
| **Valor_Recebido** | *número* | Receita de capital. |
| **Valor_Previdencia** | *número* | Pelo menos metade (§ 6º). |
| **Valor_Investimento** | *número* | O resto. |
| **Situacao** | *enumeração {em_preparo, contratada, recebida, encerrada, cancelada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Cessao_Credito_Item

Cada crédito vendido e o que o contribuinte já pagou.

*Vigência: não.*

*Único: (ID_Cessao_Credito, ID_Credito_Parcela).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cessao_Item** | *identificador* | --- |
| **ID_Cessao_Credito** | *referência (Mov_Cessao_Credito)* | --- |
| **ID_Credito_Parcela** | *referência (Mov_Credito_Parcela)* | Só crédito reconhecido pelo devedor, como o parcelado (§ 1º, V). |
| **Valor_Nominal** | *número* | --- |
| **Percentual_Outro_Ente** | *número* | A parte que é de outro ente fica fora da venda (§ 3º). |
| **Valor_Pago_Contribuinte** | *número* | Conta nos mínimos de saúde e educação do ano do pagamento (§ 2º). |
| **Valor_Entregue_Comprador** | *número* | --- |

Mov_Deposito_Judicial_Usado

O dinheiro de depósito em processo que o ente usou.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Numero_Processo, Numero_Deposito).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Deposito_Usado** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Numero_Processo** | *código (30)* | --- |
| **Numero_Deposito** | *código (30)* | --- |
| **ID_Processo** | *referência (Cad_Processo), opcional* | --- |
| **Regime** | *enumeração {lc_151, adct_101}* | --- |
| **Parte** | *enumeração {ente_e_parte, terceiros}* | terceiros só existe no adct_101. O ERP controla o valor, e o lançamento espera a fonte (Q390-8). |
| **Data_Deposito** | *data* | --- |
| **Valor_Deposito** | *número* | Atualizado. |
| **Percentual_Usado** | *número* | Até 70 na LC 151. No ADCT, até 75 com o ente parte e até 30 com terceiros. |
| **Valor_Usado** | *número* | --- |
| **Valor_Fundo** | *número* | --- |
| **Uso** | *enumeração {precatorio, divida_fundada, despesa_capital, previdencia, garantia_ppp}* | A ordem da LC 151, art. 7º. No ADCT, só precatório. |
| **Resultado** | *enumeração {pendente, ente_ganhou, ente_perdeu, parcial}* | --- |
| **Data_Resultado** | *data, opcional* | --- |
| **ID_Receita_Arrecadacao** | *referência (Mov_Receita_Arrecadacao), opcional* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | --- |

Mov_Fundo_Reserva_Movimento

O fundo que garante a devolução.

*Vigência: não.*

*Único: (ID_Ente_Federativo, Regime, Data_Hora_Movimento, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Fundo_Movimento** | *identificador* | --- |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel)* | --- |
| **Regime** | *enumeração {lc_151, adct_101_ente, adct_101_terceiros}* | Um fundo por regime. |
| **Data_Hora_Movimento** | *data/hora* | --- |
| **Sequencia** | *número* | --- |
| **Tipo** | *enumeração {entrada_deposito, rendimento, devolucao_depositante, liberacao_ente, recomposicao}* | --- |
| **ID_Deposito_Usado** | *referência (Mov_Deposito_Judicial_Usado), opcional* | --- |
| **Valor** | *número* | Com sinal. |
| **Saldo** | *número* | --- |
| **Saldo_Minimo** | *número* | 30% dos depósitos que continuam abertos, na LC 151. |
| **Data_Hora_Aviso** | *data/hora, opcional* | O aviso do banco. Conta 48 horas (LC 151, art. 4º, IV). |
| **Falha_Recomposicao** | *booleano* | Três falhas tiram o ente do regime (art. 9º). |
| **ID_Ordem_Pagamento** | *referência (Mov_Ordem_Pagamento), opcional* | --- |

15.4. Regras: custo

| **Nº** | **Regra** |
|---|---|
| **CG1** | O custo nasce no consumo, e não no empenho nem no pagamento (NBC TSP 34, item 23). Material: a requisição. Folha: a competência, com um doze avos de férias e de 13º. Bem: a depreciação do mês |
| **CG2** | Custos + perdas + repartição de receita + outras reduções + ajustes = total das contas da classe 3. Diferença acima da tolerância impede publicar |
| **CG3** | Só pessoal ativo e funcionamento chegam às unidades. Previdência, subvenção, juros de dívida e transferências saem no total (Guia, Anexo 2) |
| **CG4** | A ordem é: direto, medida de consumo, base de rateio (item 54). O ERP usa a primeira que tiver dado e grava qual foi |
| **CG5** | Base zerada não rateia: o valor vai para `Custo_Sem_Unidade`, com aviso. Rateio arbitrário é proibido (item 57) |
| **CG6** | O centavo que sobra no rateio vai para a unidade de maior base. A soma das partes é sempre o total |
| **CG7** | Pessoal: pela lotação e pela carga horária. Cedido: a unidade que usa. Terceirizado que substitui servidor entra em pessoal |
| **CG8** | Imóvel dividido: metro quadrado. Água, energia e limpeza sem medidor: pessoas atendidas mais servidores |
| **CG9** | O repasse do apoio vem depois dos custos diretos e rateados. Setor de apoio não repassa para outro que já repassou |
| **CG10** | Perda por sinistro, multa de processo e queda de valor de bem não é custo (item 22) |
| **CG11** | Bem ou pessoa cedida de graça é custo de quem usa (item 58). Entra pela medida da cessão, e a contrapartida aparece em ajustes |
| **CG12** | A capacidade só gera o custo por vaga, ao lado. A norma não trata de ociosidade |
| **CG13** | O gasto só entra na unidade a partir do estágio dele. O cliente pode adiantar |
| **CG14** | Apuração publicada não muda. Relatório anual é o mínimo recomendado (item 70), com as notas dos itens 72 e 73 |

15.5. Regras: consórcio, créditos e depósitos

| **Nº** | **Regra** |
|---|---|
| **CG15** | Repasse a consórcio só com contrato de rateio vigente e parcela aberta (Lei 11.107, art. 8º). Serviço para um ente só é contrato comum (Decreto 6.017, art. 18) |
| **CG16** | O contrato não é assinado sem dotação que cubra o valor. Item sem natureza, função e fonte não grava |
| **CG17** | O consórcio recebe aviso para mandar o orçamento 30 dias antes do prazo do município (Portaria 274, art. 7º) |
| **CG18** | Prestação que não chega em 15 dias vira `pior_caso`: tudo o que era para pessoal conta no limite de pessoal, e nada conta em saúde e educação (art. 12, § 2º). O ERP avisa antes de fechar o relatório e refaz quando a prestação chega (§ 4º) |
| **CG19** | Com a prestação, o município soma a execução do consórcio e **tira** a própria transferência, para não contar duas vezes (art. 11, § 2º). Onde o tribunal manda contar no empenho, como no Paraná, vale o parâmetro do consórcio |
| **CG20** | Dinheiro do rateio que sobra continua na mesma fonte e na mesma finalidade no ano seguinte (art. 10) |
| **CG21** | Cota: valor entregue dividido pelo valor da cota no dia. Participação: patrimônio do consórcio vezes a parte do ente. A diferença é ganho ou perda |
| **CG22** | Consórcio com patrimônio negativo: participação zero. Dívida só com obrigação assumida |
| **CG23** | O imposto de renda retido pelo consórcio é do município. O consórcio informa o valor de cada um |
| **CG24** | O custo do serviço por consórcio sai em coluna própria, fora do total. Assim ele aparece na saúde e a conferência com o balanço continua valendo (leitura minha) |
| **CG25** | Venda de créditos: exige lei, crédito reconhecido pelo devedor, data até 90 dias antes do fim do mandato e metade para a previdência. Faltou um, o ERP não deixa contratar |
| **CG26** | Depósito usado: o ERP mostra todo dia o saldo e o mínimo do fundo, avisa quando faltar e conta as 48 horas |
| **CG27** | `adct_101` depende de o ente estar no regime especial de precatórios. Depois da EC 136, o ERP pede a confirmação do contador antes de usar (C416) |

15.6. Roteiros (`Carga109`; **provisórios**)

| **Fato** | **Débito** | **Crédito** | **Fonte** |
|----------------------------------------|----------------|----------------|----------------|
| Rateio: município, no início | 1.2.2.1.1.01.07 | 2.1.8.9.1.14 | IPC 10 |
| Rateio: consórcio, no início | 1.1.2.3.1.02 | 2.3.1.1.1 | IPC 10 |
| Rateio: controle, no município | 7.1.2.3.1.09 | 8.1.2.3.1.09.01 | IPC 10 |
| Rateio: controle, no consórcio | 7.1.1.3.1.08 | 8.1.1.3.1.08.01 | IPC 10 |
| Perda na participação | 3.9.2 | 1.2.2.1.1.01.07 | IPC 10 |
| Ganho na participação | 1.2.2.1.1.01.07 | 4.9.2 | IPC 10 |
| Prestação a comprovar | 7.5.2 | 8.5.2.1 | IPC 10 |
| Prestação entregue | 8.5.2.1 | 8.5.2.3 | IPC 10 |
| Prestação aprovada | 8.5.2.3 | 8.5.2.4 | IPC 10 |
| Venda de créditos: título criado | 1.1.4.1.1.05 | 2.2.9.1.1 | IPC 13 |
| Venda: dinheiro | 1.1.1.1.1 | 1.1.4.1.1.05 | IPC 13 |
| Venda: desconto | 2.2.9.2.1 | 1.1.4.1.1.05 | IPC 13 |
| Atualização do crédito vendido | 1.1.2.5.1 | 4.4.2 | IPC 13 |
| Contribuinte pagou, valor do comprador | 3.9.9.6.1 | 2.1.8.9.1.01.09 | IPC 13 |
| Apropriação da venda | 2.2.9.1.1 | 4.3.3.1.1 | IPC 13 |
| Apropriação do desconto | 3.4.4.1.1 | 2.2.9.2.1 | IPC 13 |
| Depósito judicial usado | 1.1.1.1.1 | (Motor) | IPC 15 |
| Benefício fiscal previsto | 7.6.1.1 | 8.6.1.1.1 | SC, sobre a IPC 16 |
| Benefício fiscal concedido | 8.6.1.1.1 | 8.6.1.1.2 | SC, sobre a IPC 16 |

**Sem roteiro, à espera da fonte:** provisão da previdência própria (IPC 14), retenções (IPC 11) e depósito de terceiros.

16\. Sexta etapa: licitações e contratos públicos (documento 395)

Os artigos sem outra indicação são da Lei 14.133/2021.

16.1. Planejamento

Cad_Agente_Contratacao

Quem foi designado para cada função: agente de contratação, equipe, gestor e fiscais (arts. 7º, 8º e 117).

*Vigência: sim.*

*Único: (ID_Orgao_Publico, ID_Participante, Papel, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Agente_Contratacao** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Papel** | *enumeração {agente_contratacao, pregoeiro, equipe_apoio, membro_comissao, gestor_contrato, fiscal_tecnico, fiscal_administrativo, fiscal_setorial, autoridade_competente}* | --- |
| **Servidor_Efetivo** | *booleano* | O agente de contratação tem de ser do quadro permanente (art. 8º). |
| **Data_Fim_Capacitacao** | *data, opcional* | Validade da certificação. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Demanda_Contratacao

O pedido da área: o que precisa, quanto e para quando (documento de formalização da demanda).

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Numero_Demanda).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demanda_Contratacao** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | O ano em que se quer contratar. |
| **Numero_Demanda** | *número* | --- |
| **ID_Unidade_Orcamentaria** | *referência (Cad_Unidade_Orcamentaria)* | A área que pede. |
| **ID_Participante_Responsavel** | *referência (Cad_Participante)* | --- |
| **Justificativa** | *texto* | --- |
| **Objeto** | *texto (1000)* | --- |
| **Data_Desejada** | *data* | --- |
| **Prioridade** | *enumeração {baixa, media, alta}* | --- |
| **Renovacao_Contrato** | *booleano* | --- |
| **ID_Demanda_Vinculada** | *referência (Mov_Demanda_Contratacao), opcional* | --- |
| **Valor_Estimado** | *número* | --- |
| **Situacao** | *enumeração {rascunho, enviada, no_plano, recusada, contratada, nao_realizada}* | --- |

Mov_Demanda_Contratacao_Item

Cada item pedido.

*Vigência: não.*

*Único: (ID_Demanda_Contratacao, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Demanda_Item** | *identificador* | --- |
| **ID_Demanda_Contratacao** | *referência (Mov_Demanda_Contratacao)* | --- |
| **Numero_Item** | *número* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Quantidade** | *número* | --- |
| **Valor_Unitario** | *número (21,10)* | --- |

Cad_Plano_Contratacao

O plano de contratações do ano (art. 12, VII).

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Plano_Contratacao** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Versao** | *número* | --- |
| **Situacao** | *enumeração {em_elaboracao, aprovado, publicado, substituido}* | --- |
| **ID_Agente_Autoridade** | *referência (Cad_Agente_Contratacao), opcional* | Quem aprovou. |
| **Data_Aprovacao** | *data, opcional* | --- |
| **Sequencial_Pncp** | *número, opcional* | O número que o PNCP devolve. |

Cad_Plano_Contratacao_Item

Cada item do plano, como o PNCP pede.

*Vigência: não.*

*Único: (ID_Plano_Contratacao, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Plano_Item** | *identificador* | --- |
| **ID_Plano_Contratacao** | *referência (Cad_Plano_Contratacao)* | --- |
| **Numero_Item** | *número* | --- |
| **ID_Demanda_Item** | *referência (Mov_Demanda_Contratacao_Item), opcional* | --- |
| **Categoria_Item_Pca** | *número* | O código do PNCP. |
| **Codigo_Catalogo** | *número* | O catálogo usado. O do governo federal é aceito por todos (art. 19, II). |
| **Classificacao** | *enumeração {material, servico}* | --- |
| **Codigo_Classe** | *código (100)* | A classe do material ou o grupo do serviço. |
| **Nome_Classe** | *texto (255)* | --- |
| **Codigo_Item_Catalogo** | *código (100), opcional* | --- |
| **Descricao** | *texto (2048), opcional* | --- |
| **Unidade_Fornecimento** | *texto (255), opcional* | --- |
| **Quantidade** | *número* | --- |
| **Valor_Unitario** | *número (21,10)* | --- |
| **Valor_Total** | *número* | --- |
| **Valor_Exercicio** | *número* | A parte que cabe no orçamento do ano. |
| **Data_Desejada** | *data* | --- |
| **Codigo_Grupo** | *código (100), opcional* | Junta itens que serão comprados no mesmo processo. |

16.2. O processo de contratação

Mov_Contratacao_Publica

Uma licitação, dispensa, inexigibilidade ou procedimento auxiliar, do início à homologação.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Numero_Processo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Publica** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Processo** | *código (50)* | --- |
| **Numero_Compra** | *código (50), opcional* | O número do edital ou do aviso. |
| **ID_Modalidade** | *referência (Cad_Classe_Sistema, domínio = modalidade_contratacao_pncp)* | --- |
| **ID_Instrumento_Convocatorio** | *referência (Cad_Classe_Sistema, domínio = instrumento_convocatorio_pncp)* | --- |
| **ID_Amparo_Legal** | *referência (Cad_Classe_Sistema, domínio = amparo_legal_pncp)* | O artigo que autoriza. |
| **ID_Modo_Disputa** | *referência (Cad_Classe_Sistema, domínio = modo_disputa_pncp)* | --- |
| **ID_Categoria_Processo** | *referência (Cad_Classe_Sistema, domínio = categoria_processo_pncp)* | --- |
| **Objeto** | *texto (5120)* | --- |
| **Informacao_Complementar** | *texto (5120), opcional* | Revisão 111 (documento 396): vai no edital do Audesp. |
| **Tipo_Objeto** | *enumeração {bens, servico_comum, servico_especial, servico_intelectual, engenharia_comum, engenharia_especial, obra_comum, obra_especial, alienacao, locacao}* | Decide o prazo do edital (LI11) e o limite da dispensa (LI6). |
| **Regime_Execucao** | *enumeração {fornecimento, preco_global, preco_unitario, tarefa, integral, integrada, semi_integrada, servico_associado}, opcional* | --- |
| **ID_Obra** | *referência (Cad_Obra), opcional* | A obra que vai ser contratada. Liga ao orçamento do arquivo 23, quando ele está instalado. |
| **Situacao_Licenca_Ambiental** | *enumeração {nao_se_aplica, pendente, obtida, com_o_contratado}* | Se for do órgão, sai antes do edital (art. 115, § 4º). |
| **Registro_Precos** | *booleano* | --- |
| **Presencial** | *booleano* | --- |
| **Justificativa_Presencial** | *texto (512), opcional* | Obrigatória no presencial (art. 17, § 2º). |
| **Habilitacao_Antes** | *booleano* | Inversão de fases (art. 17, § 1º). |
| **Aceita_Quantidade_Parcial** | *booleano* | Verdadeiro: o licitante pode oferecer menos que o total (art. 82, IV). |
| **Criterio_Distribuicao** | *enumeração {ordem_classificacao, rodizio, sorteio, partes_iguais, escolha_do_usuario}, opcional* | Quando há mais de um fornecedor para o mesmo item (LI61). |
| **Validade_Proposta_Dias** | *número* | Depois disso, ninguém é obrigado a aceitar (art. 90, § 3º). |
| **Orcamento_Sigiloso** | *booleano* | --- |
| **Grande_Vulto** | *booleano* | --- |
| **Dedicacao_Exclusiva_Mao_Obra** | *booleano* | Liga o controle de encargos da empresa contratada (LI37). |
| **Valor_Estimado** | *número* | --- |
| **Data_Orcamento_Estimado** | *data, opcional* | Data-base do reajuste (art. 25, § 7º). |
| **Data_Divulgacao** | *data, opcional* | --- |
| **Data_Hora_Abertura** | *data/hora, opcional* | --- |
| **Data_Hora_Encerramento** | *data/hora, opcional* | --- |
| **ID_Agente_Contratacao** | *referência (Cad_Agente_Contratacao), opcional* | Quem conduz. |
| **Fase** | *enumeração {preparatoria, divulgacao, propostas, julgamento, habilitacao, recursal, homologacao, encerrada}* | --- |
| **Situacao** | *enumeração {em_andamento, suspensa, homologada, deserta, fracassada, revogada, anulada}* | --- |
| **Motivo_Situacao** | *texto (1000), opcional* | Obrigatório na revogação e na anulação (art. 71). |
| **Data_Homologacao** | *data, opcional* | --- |
| **Sistema_Disputa** | *texto (100), opcional* | A plataforma da sessão pública. |
| **Endereco_Sistema_Disputa** | *texto (500), opcional* | Revisão 111 (documento 396): onde se manda a proposta ou o lance. |
| **Sequencial_Pncp** | *número, opcional* | O número que o PNCP devolve. |

Mov_Contratacao_Publica_Item

Cada item da contratação.

*Vigência: não.*

*Único: (ID_Contratacao_Publica, Numero_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Item** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **Numero_Item** | *número* | --- |
| **Codigo_Grupo** | *código (20), opcional* | Lote. Só com vantagem demonstrada (art. 82, § 1º). |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Plano_Item** | *referência (Cad_Plano_Contratacao_Item), opcional* | --- |
| **Descricao** | *texto (2048)* | --- |
| **Material_Ou_Servico** | *enumeração {material, servico}* | --- |
| **Categoria_Item** | *enumeração {bem_imovel, bem_movel, nao_se_aplica}* | Revisão 111 (documento 396): só importa na venda de bens do órgão. |
| **Codigo_Patrimonio** | *texto (255), opcional* | Revisão 111 (documento 396): na venda de bem móvel. |
| **Codigo_Registro_Imobiliario** | *texto (255), opcional* | Revisão 111 (documento 396): na venda de imóvel. |
| **Unidade_Medida** | *texto (30)* | --- |
| **Quantidade** | *número* | --- |
| **Quantidade_Minima_Oferta** | *número, opcional* | --- |
| **ID_Contratacao_Item_Principal** | *referência (Mov_Contratacao_Publica_Item), opcional* | Na cota da pequena empresa: o item grande de onde ela saiu. |
| **Valor_Unitario_Estimado** | *número (21,10)* | --- |
| **Valor_Total_Estimado** | *número* | --- |
| **ID_Criterio_Julgamento** | *referência (Cad_Classe_Sistema, domínio = criterio_julgamento_pncp)* | --- |
| **Beneficio_Pequena_Empresa** | *enumeração {exclusivo, subcontratacao, cota_reservada, sem_beneficio, nao_se_aplica, exclusivo_mei}* | exclusivo_mei: LC 238/2026, desde 01/01/2027. |
| **Motivo_Sem_Beneficio** | *texto (500), opcional* | Quando a lei mandaria dar (LC 123, art. 49). |
| **Margem_Preferencia_Normal** | *número, opcional* | Percentual (art. 26). |
| **Margem_Preferencia_Adicional** | *número, opcional* | --- |
| **Incentivo_Produtivo_Basico** | *booleano* | Revisão 111 (documento 396): produto feito no país pelo processo produtivo básico. |
| **Situacao** | *enumeração {em_andamento, homologado, cancelado, deserto, fracassado}* | --- |

Mov_Contratacao_Publica_Etapa

Cada documento ou decisão do processo: demanda, estudo técnico, termo de referência, riscos, pareceres, autorização, edital, atas.

*Vigência: não.*

*Único: (ID_Contratacao_Publica, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Etapa** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **Ordem** | *número* | --- |
| **ID_Tipo_Documento** | *referência (Cad_Classe_Sistema, domínio = tipo_documento_pncp)* | --- |
| **ID_Participante_Responsavel** | *referência (Cad_Participante)* | --- |
| **Data_Etapa** | *data* | --- |
| **Decisao** | *enumeração {emitido, aprovado, aprovado_com_ressalva, recusado, dispensado}* | --- |
| **Justificativa** | *texto, opcional* | Obrigatória no dispensado. Ex.: estudo técnico incompleto (art. 18, § 2º). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |
| **Vai_Ao_Pncp** | *booleano* | --- |

Mov_Contratacao_Publica_Planilha

A planilha de custo da obra ou do serviço: a do órgão e a de quem ganhou.

*Vigência: não.*

*Único: (ID_Contratacao_Item, ID_Proposta_Publica, Numero_Linha).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Planilha** | *identificador* | --- |
| **ID_Contratacao_Item** | *referência (Mov_Contratacao_Publica_Item)* | --- |
| **ID_Proposta_Publica** | *referência (Mov_Proposta_Publica), opcional* | Vazio: o orçamento do órgão. Preenchido: a planilha refeita pelo vencedor (art. 56, § 5º). |
| **Numero_Linha** | *número* | --- |
| **Codigo_Etapa** | *código (30), opcional* | Fundação, estrutura; ou o posto de trabalho, no serviço. |
| **Grupo** | *enumeração {material, mao_obra, equipamento, insumo, encargos_sociais, beneficios, administracao, bdi, lucro, tributo}* | --- |
| **Fonte** | *enumeração {sinapi, sicro, tabela_estadual, mercado, convencao_coletiva, propria}* | Obra: primeiro o Sicro ou o Sinapi (art. 23, § 2º). |
| **Codigo_Referencia** | *código (30), opcional* | --- |
| **Descricao** | *texto (500)* | --- |
| **Unidade_Medida** | *texto (30)* | --- |
| **Quantidade** | *número* | --- |
| **Preco_Unitario** | *número (21,10)* | --- |
| **Valor** | *número* | --- |

Mov_Contratacao_Publica_Risco

A matriz de riscos: o que pode dar errado e quem paga (arts. 22 e 103).

*Vigência: não.*

*Único: (ID_Contratacao_Publica, Numero_Risco).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Risco** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **Numero_Risco** | *número* | --- |
| **Descricao** | *texto (1000)* | --- |
| **Fase** | *enumeração {planejamento, disputa, execucao}* | --- |
| **Probabilidade** | *enumeração {baixa, media, alta}* | --- |
| **Impacto** | *enumeração {baixo, medio, alto}* | --- |
| **Responsavel** | *enumeração {contratante, contratado, compartilhado}* | Risco do contratado não dá direito a reequilíbrio (art. 103, § 5º). |
| **Medida** | *texto (1000), opcional* | --- |
| **Tem_Seguro** | *booleano* | --- |

Mov_Contratacao_Emergencial

O que prova a emergência e controla o prazo dela (art. 75, VIII, e § 6º).

*Vigência: não.*

*Único: (ID_Contratacao_Publica).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Emergencial** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **Tipo** | *enumeração {emergencia, calamidade_publica}* | --- |
| **Data_Ocorrencia** | *data* | O ano conta daqui, e não da assinatura. |
| **Data_Limite** | *data* | Um ano depois. Sem prorrogação. |
| **Descricao** | *texto* | O que aconteceu e o risco para pessoas, serviços ou bens. |
| **Nexo** | *texto (2000)* | Por que esta compra resolve esta emergência. |
| **Justificativa_Quantidade** | *texto (2000)* | Só o necessário para atender a situação. |
| **Numero_Ato_Calamidade** | *código (60), opcional* | --- |
| **Data_Inicio_Execucao** | *data, opcional* | Se começou antes do papel, o ERP mostra a diferença e pede o motivo. |
| **ID_Contratacao_Substituta** | *referência (Mov_Contratacao_Publica), opcional* | A licitação normal que vai tomar o lugar. |
| **Data_Limite_Licitacao** | *data, opcional* | A meta para concluir a licitação normal. |
| **Situacao_Apuracao** | *enumeração {nao_iniciada, em_andamento, sem_responsavel, com_responsavel}* | Quem deu causa à emergência. A lei manda apurar. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Contratacao_Publica_Dotacao

De onde sai o dinheiro, por ano (art. 150).

*Vigência: não.*

*Único: (ID_Contratacao_Publica, ID_Dotacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Dotacao** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **ID_Dotacao** | *referência (Cad_Dotacao)* | --- |
| **Valor** | *número* | --- |
| **ID_Dotacao_Bloqueio** | *referência (Mov_Dotacao_Bloqueio), opcional* | A reserva. |

Mov_Pesquisa_Preco

Cada preço achado no mercado para um item (art. 23).

*Vigência: não.*

*Único: (ID_Contratacao_Item, Numero_Linha).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pesquisa_Preco** | *identificador* | --- |
| **ID_Contratacao_Item** | *referência (Mov_Contratacao_Publica_Item)* | --- |
| **Numero_Linha** | *número* | --- |
| **Fonte** | *enumeração {pncp, contratacao_publica, midia_ou_site, tabela_oficial, fornecedor, nota_fiscal}* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | --- |
| **Descricao_Fonte** | *texto (500)* | Endereço, número da ata ou da nota. |
| **Data_Hora_Consulta** | *data/hora* | --- |
| **Data_Preco** | *data* | --- |
| **Preco** | *número (21,10)* | --- |
| **Preco_Atualizado** | *número (21,10), opcional* | Pelo índice, nas contratações de até um ano. |
| **Descartado** | *booleano* | --- |
| **Motivo_Descarte** | *texto (300), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Contratacao_Publica_Manifestacao

Esclarecimento, impugnação, recurso e contrarrazão, com os prazos (arts. 164 a 168).

*Vigência: não.*

*Único: (ID_Contratacao_Publica, Numero_Manifestacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Manifestacao** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **Numero_Manifestacao** | *número* | --- |
| **Tipo** | *enumeração {esclarecimento, impugnacao, intencao_recurso, recurso, contrarrazao, reconsideracao}* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | Qualquer pessoa pode impugnar. |
| **ID_Manifestacao_Origem** | *referência (Mov_Contratacao_Publica_Manifestacao), opcional* | --- |
| **Data_Hora_Recebimento** | *data/hora* | --- |
| **Data_Limite_Resposta** | *data* | --- |
| **Data_Resposta** | *data, opcional* | --- |
| **Decisao** | *enumeração {procedente, procedente_em_parte, improcedente, nao_conhecida}, opcional* | --- |
| **Texto** | *texto, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

16.3. Disputa e resultado

Mov_Licitante

Quem disputa, com a conferência dos cadastros de punidos.

*Vigência: não.*

*Único: (ID_Contratacao_Publica, ID_Participante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Licitante** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Porte** | *enumeração {mei, microempresa, pequeno_porte, demais, nao_se_aplica}* | --- |
| **Declarou_Limite_Contratos** | *booleano* | A pequena empresa declara que os contratos do ano não passam do teto dela (art. 4º, § 2º). |
| **Codigo_Consorcio** | *código (20), opcional* | O mesmo código junta os consorciados (art. 15). |
| **Lider_Consorcio** | *booleano* | --- |
| **Data_Hora_Consulta_Punidos** | *data/hora, opcional* | Ceis e Cnep (art. 91, § 4º). |
| **Tem_Impedimento** | *booleano* | --- |
| **Situacao_Habilitacao** | *enumeração {nao_analisado, habilitado, inabilitado, prazo_regularizacao}* | --- |
| **Data_Limite_Regularizacao** | *data, opcional* | Cinco dias úteis para a pequena empresa (LC 123, art. 43, § 1º). |
| **Motivo** | *texto (1000), opcional* | --- |

Mov_Licitante_Documento

Os documentos de habilitação (arts. 62 a 70).

*Vigência: não.*

*Único: (ID_Licitante, Numero_Linha).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Licitante_Documento** | *identificador* | --- |
| **ID_Licitante** | *referência (Mov_Licitante)* | --- |
| **Numero_Linha** | *número* | --- |
| **Grupo** | *enumeração {juridica, tecnica, fiscal_social_trabalhista, economico_financeira, declaracao}* | --- |
| **Descricao** | *texto (200)* | --- |
| **Data_Emissao** | *data, opcional* | --- |
| **Data_Validade** | *data, opcional* | --- |
| **Data_Hora_Recebimento** | *data/hora* | --- |
| **Origem** | *enumeração {plataforma, enviado_pelo_licitante, papel_digitalizado, cadastro_unificado, consulta_oficial}* | --- |
| **Hash_Sha256** | *código (64), opcional* | A impressão do arquivo. O ERP confere quando abre e acusa se mudou. |
| **Tem_Dado_Pessoal** | *booleano* | CPF, endereço ou salário. Sai da versão que o público vê. |
| **ID_Documento_Anterior** | *referência (Mov_Licitante_Documento), opcional* | Na diligência, o novo não apaga o antigo (art. 64). |
| **Resultado** | *enumeração {nao_analisado, aceito, recusado, em_diligencia, substituido_por_cadastro}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Proposta_Publica

A proposta de um licitante para um item.

*Vigência: não.*

*Único: (ID_Contratacao_Item, ID_Licitante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Proposta_Publica** | *identificador* | --- |
| **ID_Contratacao_Item** | *referência (Mov_Contratacao_Publica_Item)* | --- |
| **ID_Licitante** | *referência (Mov_Licitante)* | --- |
| **Data_Hora_Recebimento** | *data/hora, opcional* | --- |
| **Hash_Sha256** | *código (64), opcional* | Do arquivo da proposta. |
| **Marca_Modelo** | *texto (200), opcional* | --- |
| **Quantidade_Ofertada** | *número* | Menor que a do item só com `Aceita_Quantidade_Parcial`. |
| **Valor_Inicial** | *número (21,10)* | Unitário. |
| **Valor_Ultimo_Lance** | *número (21,10), opcional* | --- |
| **Valor_Negociado** | *número (21,10), opcional* | --- |
| **Percentual_Desconto** | *número, opcional* | No critério de maior desconto. |
| **Nota_Tecnica** | *número, opcional* | --- |
| **Classificacao** | *número, opcional* | --- |
| **Aceita_Preco_Vencedor** | *booleano, opcional* | Quer ficar na reserva pelo preço do primeiro. |
| **Uso_Direito_Pequena_Empresa** | *booleano* | Cobriu a melhor oferta pelo empate da LC 123, art. 44. |
| **Criterio_Desempate** | *enumeração {disputa_final, desempenho, equidade, integridade, local, brasileira, tecnologia, clima, sorteio}, opcional* | Art. 60, na ordem. |
| **Situacao** | *enumeração {classificada, desclassificada, vencedora, reserva, desistente}* | --- |
| **Motivo_Desclassificacao** | *enumeração {vicio, especificacao, inexequivel, acima_do_estimado, outro}, opcional* | --- |
| **Texto_Motivo** | *texto (1000), opcional* | --- |

Mov_Proposta_Publica_Lance

Os lances da sessão, digitados ou trazidos da plataforma.

*Vigência: não.*

*Único: (ID_Proposta_Publica, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Proposta_Lance** | *identificador* | --- |
| **ID_Proposta_Publica** | *referência (Mov_Proposta_Publica)* | --- |
| **Sequencia** | *número* | --- |
| **Data_Hora_Lance** | *data/hora* | --- |
| **Valor** | *número (21,10)* | --- |

Mov_Contratacao_Publica_Resultado

Quem ganhou cada item, e quanto. Um item pode ter mais de um vencedor.

*Vigência: não.*

*Único: (ID_Contratacao_Item, ID_Licitante, Tipo_Resultado, Ordem_Classificacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contratacao_Resultado** | *identificador* | --- |
| **ID_Contratacao_Item** | *referência (Mov_Contratacao_Publica_Item)* | --- |
| **ID_Licitante** | *referência (Mov_Licitante)* | --- |
| **Tipo_Resultado** | *enumeração {vencedor, vencedor_parcial, reserva_mesmo_preco, reserva_preco_proprio, remanescente, credenciado}* | O PNCP separa: remanescente é o código 2 e cadastro de reserva, o 3. |
| **Ordem_Classificacao** | *número* | --- |
| **ID_Resultado_Substituido** | *referência (Mov_Contratacao_Publica_Resultado), opcional* | De quem ele assumiu o saldo. |
| **Quantidade_Homologada** | *número* | --- |
| **Valor_Unitario** | *número (21,10)* | --- |
| **Valor_Total** | *número* | --- |
| **Percentual_Desconto** | *número* | Zero quando não se usa. O PNCP exige desde a versão 2.6 do manual. |
| **Data_Resultado** | *data* | --- |
| **Situacao** | *enumeração {informado, cancelado}* | --- |

Mov_Convocacao_Remanescente

A chamada do próximo colocado, quando o vencedor não assina, não entrega tudo ou não cobre a quantidade.

*Vigência: não.*

*Único: (ID_Contratacao_Item, Numero_Convocacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Convocacao_Remanescente** | *identificador* | --- |
| **ID_Contratacao_Item** | *referência (Mov_Contratacao_Publica_Item)* | --- |
| **Numero_Convocacao** | *número* | --- |
| **Motivo** | *enumeração {nao_assinou, contrato_extinto, registro_cancelado, quantidade_nao_coberta, inabilitado}* | --- |
| **ID_Resultado_Anterior** | *referência (Mov_Contratacao_Publica_Resultado), opcional* | --- |
| **ID_Contrato_Publico_Anterior** | *referência (Cad_Contrato_Publico), opcional* | --- |
| **ID_Ata_Item_Anterior** | *referência (Cad_Ata_Registro_Preco_Item), opcional* | --- |
| **Quantidade_Total** | *número* | --- |
| **Quantidade_Entregue** | *número* | O que o anterior já forneceu. |
| **Quantidade_Saldo** | *número* | Só isto passa ao próximo. |
| **Preco_Vencedor** | *número (21,10)* | --- |
| **Preco_Estimado_Atualizado** | *número (21,10)* | O teto da negociação (art. 90, § 4º). |
| **Data_Abertura** | *data* | --- |
| **Situacao** | *enumeração {aberta, atendida, atendida_em_parte, sem_interessado, cancelada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Convocacao_Remanescente_Resposta

A resposta de cada um, na ordem.

*Vigência: não.*

*Único: (ID_Convocacao_Remanescente, ID_Licitante, Etapa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Convocacao_Resposta** | *identificador* | --- |
| **ID_Convocacao_Remanescente** | *referência (Mov_Convocacao_Remanescente)* | --- |
| **ID_Licitante** | *referência (Mov_Licitante)* | --- |
| **Etapa** | *enumeração {preco_do_vencedor, negociacao, preco_proprio}* | --- |
| **Ordem_Chamada** | *número* | --- |
| **Data_Hora_Chamada** | *data/hora* | --- |
| **Data_Hora_Limite** | *data/hora* | --- |
| **Resposta** | *enumeração {aceitou, aceitou_em_parte, recusou, nao_respondeu, inabilitado}, opcional* | --- |
| **Quantidade_Aceita** | *número, opcional* | --- |
| **Preco_Aceito** | *número (21,10), opcional* | --- |
| **ID_Contratacao_Resultado** | *referência (Mov_Contratacao_Publica_Resultado), opcional* | O resultado novo. |

16.4. Registro de preços

Mov_Intencao_Registro_Preco

A consulta a outros órgãos, antes da licitação (art. 86).

*Vigência: não.*

*Único: (ID_Contratacao_Publica).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Intencao_Registro** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **Data_Divulgacao** | *data* | --- |
| **Data_Limite** | *data* | No mínimo oito dias úteis. |
| **Dispensada** | *booleano* | Quando o órgão é o único contratante. |
| **Sequencial_Pncp** | *número, opcional* | O número que o PNCP devolve. |

Cad_Ata_Registro_Preco

A ata: o compromisso do fornecedor com o preço, por um ano.

*Vigência: não.*

*Único: (ID_Unidade_Gestora, Exercicio, Numero_Ata).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ata_Registro_Preco** | *identificador* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Ata** | *código (50)* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | Vazio quando a ata é de outro órgão. |
| **Papel_Do_Orgao** | *enumeração {gerenciador, participante, nao_participante}* | nao_participante é a adesão, a «carona». |
| **ID_Participante_Gerenciador** | *referência (Cad_Participante), opcional* | --- |
| **Data_Assinatura** | *data* | --- |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data* | --- |
| **Prorrogada** | *booleano* | Uma vez, por mais um ano, com preço vantajoso (art. 84). |
| **Permite_Adesao** | *booleano* | --- |
| **Reserva_Atende_Sem_Cancelar** | *booleano* | Falso no início, como no decreto federal (LI60). |
| **Renova_Quantidade** | *booleano* | Verdadeiro: na prorrogação a quantidade recomeça. Só se o edital e a ata disserem (LI22). |
| **Situacao** | *enumeração {vigente, encerrada, cancelada, suspensa}* | --- |
| **Numero_Controle_Pncp** | *código (40), opcional* | --- |
| **Sequencial_Pncp** | *número, opcional* | O número que o PNCP devolve. |

Cad_Ata_Registro_Preco_Item

Cada item da ata com cada fornecedor.

*Vigência: não.*

*Único: (ID_Ata_Registro_Preco, Numero_Item, ID_Participante_Fornecedor).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ata_Item** | *identificador* | --- |
| **ID_Ata_Registro_Preco** | *referência (Cad_Ata_Registro_Preco)* | --- |
| **Numero_Item** | *número* | --- |
| **ID_Contratacao_Item** | *referência (Mov_Contratacao_Publica_Item), opcional* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Participante_Fornecedor** | *referência (Cad_Participante)* | --- |
| **Ordem_Classificacao** | *número* | A ordem de chamada. Pode haver mais de um `ativo` no mesmo item. |
| **Quantidade_Registrada** | *número* | Só do gerenciador e dos participantes. É a base dos limites de adesão. |
| **Preco_Registrado** | *número (21,10)* | --- |
| **Situacao** | *enumeração {ativo, cancelado, liberado, reserva}* | --- |

Cad_Ata_Registro_Preco_Orgao

A cota de cada órgão em cada item.

*Vigência: não.*

*Único: (ID_Ata_Item, ID_Participante_Orgao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ata_Item_Orgao** | *identificador* | --- |
| **ID_Ata_Item** | *referência (Cad_Ata_Registro_Preco_Item)* | --- |
| **ID_Participante_Orgao** | *referência (Cad_Participante)* | --- |
| **Papel** | *enumeração {gerenciador, participante, nao_participante}* | --- |
| **Quantidade** | *número* | Com os remanejamentos. |
| **Quantidade_Usada** | *número* | --- |
| **Data_Aceite_Fornecedor** | *data, opcional* | Na adesão, antes da autorização do gerenciador. |
| **Data_Autorizacao_Gerenciador** | *data, opcional* | --- |
| **Data_Limite_Compra** | *data, opcional* | 90 dias, na regra federal. |

Mov_Ata_Registro_Preco_Movimento

O que muda a ata: uso, remanejamento, preço, cancelamento.

*Vigência: não.*

*Único: (ID_Ata_Item, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ata_Movimento** | *identificador* | --- |
| **ID_Ata_Item** | *referência (Cad_Ata_Registro_Preco_Item)* | --- |
| **Sequencia** | *número* | --- |
| **Tipo** | *enumeração {uso, estorno_uso, remanejamento, adesao, revisao_preco, cancelamento, prorrogacao, liberacao_fornecedor}* | --- |
| **Data_Movimento** | *data* | --- |
| **ID_Ata_Item_Orgao** | *referência (Cad_Ata_Registro_Preco_Orgao), opcional* | --- |
| **ID_Ata_Item_Orgao_Destino** | *referência (Cad_Ata_Registro_Preco_Orgao), opcional* | No remanejamento. |
| **Quantidade** | *número, opcional* | --- |
| **Preco_Novo** | *número (21,10), opcional* | --- |
| **ID_Pedido** | *referência (Mov_Pedido), opcional* | --- |
| **ID_Empenho** | *referência (Mov_Empenho), opcional* | --- |
| **Motivo** | *texto (1000), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

16.5. O contrato público

Cad_Contrato_Publico

O que o contrato com a administração tem a mais. Preço, prazo e medição ficam no arquivo 12.

*Vigência: não.*

*Único: (ID_Contrato).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Publico** | *identificador* | --- |
| **ID_Contrato** | *referência (Cad_Gestao_Contrato)* | Um para um. |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora)* | --- |
| **Exercicio** | *número* | --- |
| **Numero_Contrato** | *código (50)* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | --- |
| **ID_Ata_Registro_Preco** | *referência (Cad_Ata_Registro_Preco), opcional* | --- |
| **ID_Tipo_Contrato** | *referência (Cad_Classe_Sistema, domínio = tipo_contrato_pncp)* | Contrato, nota de empenho, carta-contrato (art. 95). |
| **Gera_Receita** | *booleano* | Verdadeiro: quem paga é a empresa. Ex.: concessão de uso. |
| **Natureza_Prazo** | *enumeração {escopo, continuo, continuo_estendido, monopolio, receita, tecnologia_estruturante, emergencia}* | Decide o prazo máximo (LI31). |
| **Data_Limite_Total** | *data, opcional* | A última data possível, com todas as prorrogações. |
| **Valor_Inicial** | *número* | --- |
| **Valor_Inicial_Atualizado** | *número* | A base dos 25% (LI33). |
| **Limite_Acrescimo_Percentual** | *número* | 25, ou 50 na reforma. |
| **Acrescimo_Acumulado** | *número* | --- |
| **Supressao_Acumulada** | *número* | Conta à parte. Não compensa o acréscimo. |
| **Fruto_Adesao** | *booleano* | --- |
| **Matriz_Risco** | *booleano* | --- |
| **ID_Obra** | *referência (Cad_Obra), opcional* | --- |
| **ID_Participante_Responsavel_Tecnico** | *referência (Cad_Participante), opcional* | O engenheiro ou o arquiteto. |
| **Numero_Responsabilidade_Tecnica** | *código (40), opcional* | ART ou RRT. |
| **Data_Ordem_Inicio** | *data, opcional* | --- |
| **Data_Limite_Precos_Obra** | *data, opcional* | Obra: 25 dias úteis da assinatura para publicar quantidades e preços (art. 94, § 3º). |
| **Data_Limite_Executado_Obra** | *data, opcional* | Obra: 45 dias úteis da conclusão para publicar o executado. |
| **Data_Limite_Divulgacao** | *data* | 20 dias úteis, ou 10 na contratação direta (art. 94). |
| **Data_Divulgacao** | *data, opcional* | Sem ela, o contrato não tem eficácia. |
| **Sequencial_Pncp** | *número, opcional* | O número que o PNCP devolve. |

Cad_Contrato_Publico_Agente

O gestor e os fiscais do contrato.

*Vigência: não.*

*Único: (ID_Contrato_Publico, ID_Agente_Contratacao, Data_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Agente** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **ID_Agente_Contratacao** | *referência (Cad_Agente_Contratacao)* | --- |
| **Substituto** | *booleano* | --- |
| **Data_Inicio** | *data* | --- |
| **Data_Fim** | *data, opcional* | --- |

Cad_Contrato_Publico_Etapa

O cronograma físico-financeiro da obra ou do serviço.

*Vigência: não.*

*Único: (ID_Contrato_Publico, Numero_Etapa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Etapa** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Numero_Etapa** | *número* | --- |
| **Descricao** | *texto (300)* | --- |
| **Data_Inicio_Prevista** | *data* | --- |
| **Data_Fim_Prevista** | *data* | Muda sozinha quando o contrato é paralisado (art. 115, § 5º). |
| **Percentual_Fisico** | *número* | A soma é 100. |
| **Valor** | *número* | --- |
| **Data_Aprovacao** | *data, opcional* | A etapa seguinte só começa depois (art. 46, § 6º). |
| **ID_Medicao** | *referência (Mov_Gestao_Contrato_Medicao), opcional* | --- |

Cad_Contrato_Publico_Indicador

O nível de serviço combinado: o que se mede e quanto se desconta (art. 144).

*Vigência: não.*

*Único: (ID_Contrato_Publico, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Indicador** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Codigo** | *código (20)* | --- |
| **Descricao** | *texto (300)* | --- |
| **Meta** | *número* | --- |
| **Sentido** | *enumeração {maior_melhor, menor_melhor}* | --- |
| **Desconto_Por_Ponto** | *número* | Percentual da fatura. |
| **Desconto_Maximo** | *número* | --- |

Mov_Contrato_Publico_Indicador

O resultado do mês.

*Vigência: não.*

*Único: (ID_Contrato_Indicador, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Indicador_Mes** | *identificador* | --- |
| **ID_Contrato_Indicador** | *referência (Cad_Contrato_Publico_Indicador)* | --- |
| **Competencia** | *competência* | --- |
| **Resultado** | *número* | --- |
| **Percentual_Desconto** | *número* | --- |
| **Valor_Desconto** | *número* | Entra como glosa no recebimento. |
| **Justificativa** | *texto (1000), opcional* | --- |

Mov_Contrato_Publico_Termo

Aditivo, apostila ou extinção.

*Vigência: não.*

*Único: (ID_Contrato_Publico, Tipo_Termo, Numero_Termo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Termo** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Tipo_Termo** | *enumeração {aditivo, apostilamento, rescisao}* | --- |
| **Numero_Termo** | *código (50)* | --- |
| **ID_Aditivo** | *referência (Cad_Gestao_Contrato_Aditivo), opcional* | O valor e o prazo novos, no arquivo 12. |
| **Motivo** | *enumeração {acrescimo, supressao, prorrogacao, reajuste, repactuacao, reequilibrio, troca_garantia, regime_ou_pagamento, razao_social, dotacao, extincao_unilateral, extincao_consensual, decisao_judicial_arbitral, outro}* | --- |
| **Objeto** | *texto (5120)* | --- |
| **Data_Assinatura** | *data* | --- |
| **Valor_Acrescido** | *número, opcional* | --- |
| **Valor_Suprimido** | *número, opcional* | --- |
| **Prazo_Dias** | *número, opcional* | --- |
| **Data_Inicio_Nova** | *data, opcional* | --- |
| **Data_Fim_Nova** | *data, opcional* | --- |
| **Data_Limite_Divulgacao** | *data* | --- |
| **Data_Divulgacao** | *data, opcional* | --- |
| **Sequencial_Pncp** | *número, opcional* | O número que o PNCP devolve. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Contrato_Publico_Renovacao

A conferência de cada aniversário do contrato contínuo: limpeza, vigilância, manutenção (arts. 106 e 107).

*Vigência: não.*

*Único: (ID_Contrato_Publico, Data_Aniversario).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Renovacao** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Data_Aniversario** | *data* | --- |
| **Data_Aviso** | *data* | --- |
| **Tem_Credito** | *booleano* | Dotação para o ano. Sem ela, o órgão pode encerrar sem custo. |
| **Preco_Vantajoso** | *booleano* | --- |
| **Valor_Pesquisado** | *número, opcional* | --- |
| **Regularidade_Conferida** | *booleano* | Fiscal, Ceis e Cnep (art. 91, § 4º). |
| **Decisao** | *enumeração {manter, prorrogar, negociar, encerrar}, opcional* | --- |
| **ID_Contrato_Termo** | *referência (Mov_Contrato_Publico_Termo), opcional* | O aditivo de prazo. |
| **Data_Decisao** | *data, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Contrato_Publico_Ocorrencia

O registro próprio do fiscal (art. 117, § 1º).

*Vigência: não.*

*Único: (ID_Contrato_Publico, Numero_Ocorrencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Ocorrencia** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Numero_Ocorrencia** | *número* | --- |
| **Data_Ocorrencia** | *data* | --- |
| **ID_Agente_Contratacao** | *referência (Cad_Agente_Contratacao)* | --- |
| **Tipo** | *enumeração {visita, falha, atraso, orientacao, paralisacao, retomada, pedido_do_contratado, outra}* | --- |
| **Descricao** | *texto* | --- |
| **Prazo_Correcao** | *data, opcional* | --- |
| **Data_Solucao** | *data, opcional* | --- |
| **Data_Limite_Decisao** | *data, opcional* | Pedido do contratado: um mês, que pode dobrar (art. 123). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Contrato_Publico_Recebimento

O recebimento provisório e o definitivo (art. 140).

*Vigência: não.*

*Único: (ID_Contrato_Publico, Numero_Recebimento, Etapa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Recebimento** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Numero_Recebimento** | *número* | --- |
| **Etapa** | *enumeração {provisorio, definitivo}* | --- |
| **ID_Medicao** | *referência (Mov_Gestao_Contrato_Medicao), opcional* | --- |
| **ID_Nota_Fiscal_Entrada** | *referência (Mov_Nota_Fiscal_Entrada), opcional* | --- |
| **ID_Agente_Contratacao** | *referência (Cad_Agente_Contratacao)* | Quem recebeu. |
| **Data_Recebimento** | *data* | --- |
| **Valor_Aceito** | *número* | A parte sem dúvida é paga no prazo (art. 143). |
| **Valor_Glosado** | *número* | --- |
| **Motivo_Glosa** | *texto (1000), opcional* | --- |
| **ID_Liquidacao** | *referência (Mov_Liquidacao), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Contrato_Publico_Encargo

A prova, mês a mês, de que a contratada pagou os empregados (art. 121).

*Vigência: não.*

*Único: (ID_Contrato_Publico, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Contrato_Encargo** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Competencia** | *competência* | --- |
| **Quantidade_Empregados** | *número* | --- |
| **Salario_Comprovado** | *booleano* | --- |
| **Fgts_Comprovado** | *booleano* | --- |
| **Previdencia_Comprovada** | *booleano* | --- |
| **Cota_Pcd_Aprendiz_Comprovada** | *booleano* | Art. 116. |
| **Valor_Retido** | *número* | O que se segura do pagamento. |
| **Situacao** | *enumeração {pendente, regular, irregular, pago_direto}* | pago_direto: o órgão paga o empregado e desconta (§ 3º, IV). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Conta_Vinculada_Contrato

A conta que guarda férias, 13º e rescisão dos empregados da contratada.

*Vigência: não.*

*Único: (ID_Contrato_Publico, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Vinculada_Movimento** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Sequencia** | *número* | --- |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria), opcional* | --- |
| **Data_Movimento** | *data* | --- |
| **Verba** | *enumeração {ferias, decimo_terceiro, rescisao, encargos, rendimento, tarifa}* | --- |
| **Tipo** | *enumeração {deposito, liberacao, devolucao_final}* | --- |
| **Valor** | *número* | --- |
| **Saldo** | *número* | Não pode ser penhorada (§ 4º). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Sancao_Contratacao

O processo de punição do licitante ou do contratado (arts. 155 a 163).

*Vigência: não.*

*Único: (ID_Orgao_Publico, Numero_Processo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Sancao_Contratacao** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Numero_Processo** | *código (50)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico), opcional* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | --- |
| **Infracao** | *enumeração {inexecucao_parcial, inexecucao_parcial_grave, inexecucao_total, documentacao_nao_entregue, proposta_nao_mantida, contrato_nao_assinado, atraso, declaracao_falsa, fraude, conduta_inidonea, ato_ilicito, ato_lesivo}* | Os doze incisos do art. 155. |
| **Sancao** | *enumeração {advertencia, multa, impedimento, inidoneidade, nenhuma}, opcional* | --- |
| **Cumulada_Com_Multa** | *booleano* | --- |
| **Percentual_Multa** | *número, opcional* | De 0,5% a 30% do contrato. |
| **Valor_Multa** | *número, opcional* | --- |
| **Data_Ciencia_Infracao** | *data* | A prescrição é de cinco anos daqui (art. 158, § 4º). |
| **Data_Intimacao** | *data, opcional* | --- |
| **Data_Limite_Defesa** | *data, opcional* | 15 dias úteis. |
| **Data_Decisao** | *data, opcional* | --- |
| **Data_Inicio_Sancao** | *data, opcional* | --- |
| **Data_Fim_Sancao** | *data, opcional* | --- |
| **Data_Limite_Cadastro** | *data, opcional* | 15 dias úteis para mandar ao Ceis e ao Cnep (art. 161). |
| **Data_Cadastro** | *data, opcional* | --- |
| **Data_Reabilitacao** | *data, opcional* | --- |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | A multa a receber. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Avaliacao_Contratado

A nota do contratado no fim do contrato ou do ano (art. 88, § 3º).

*Vigência: não.*

*Único: (ID_Contrato_Publico, Data_Avaliacao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Avaliacao_Contratado** | *identificador* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico)* | --- |
| **Data_Avaliacao** | *data* | --- |
| **Nota_Prazo** | *número* | 0 a 10. |
| **Nota_Qualidade** | *número* | --- |
| **Nota_Atendimento** | *número* | --- |
| **Nota_Final** | *número* | --- |
| **Observacao** | *texto (1000), opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

16.6. O PNCP

Cad_Pncp_Conformidade

As combinações que o PNCP aceita. Fora delas, ele recusa o envio.

*Vigência: sim.*

*Único: (Regra, Codigo_Instrumento, Codigo_Modalidade, Codigo_Complemento, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pncp_Conformidade** | *identificador* | --- |
| **Regra** | *enumeração {modalidade_amparo, instrumento_modo_disputa, modalidade_criterio}* | --- |
| **Codigo_Instrumento** | *número, opcional* | --- |
| **Codigo_Modalidade** | *número, opcional* | --- |
| **Codigo_Complemento** | *número* | O código do amparo, do modo de disputa ou do critério. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Pncp_Envio

Cada envio ao PNCP, com o prazo e a resposta.

*Vigência: não.*

*Único: (ID_Orgao_Publico, Numero_Envio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pncp_Envio** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Numero_Envio** | *número* | --- |
| **Objeto_Tipo** | *enumeração {plano, contratacao, item, resultado, intencao_registro, ata, contrato, termo, empenho, instrumento_cobranca, documento}* | --- |
| **ID_Objeto** | *identificador* | O registro enviado, conforme o tipo. |
| **Operacao** | *enumeração {incluir, retificar, excluir}* | --- |
| **Ambiente** | *enumeração {treinamento, producao}* | --- |
| **Data_Limite** | *data, opcional* | --- |
| **Data_Hora_Envio** | *data/hora, opcional* | --- |
| **Situacao** | *enumeração {na_fila, enviado, aceito, recusado, cancelado}* | --- |
| **Codigo_Retorno** | *código (10), opcional* | --- |
| **Mensagem_Retorno** | *texto, opcional* | --- |
| **Numero_Controle_Pncp** | *código (40), opcional* | --- |
| **Justificativa** | *texto (255), opcional* | Obrigatória na retificação e na exclusão. |

16.7. A guarda dos documentos, a fiscalização e a prestação de contas

Cad_Guarda_Documento_Publico

Por quanto tempo cada tipo de processo fica guardado. É a tabela de temporalidade do ente.

*Vigência: sim.*

*Único: (ID_Orgao_Publico, Tipo_Conjunto, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Guarda_Regra** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Tipo_Conjunto** | *enumeração {processo_licitacao, processo_fracassado, contratacao_direta, licitante_nao_vencedor, contrato, ata_registro_preco, cadastro_fornecedor}* | --- |
| **Codigo_Classificacao** | *código (20), opcional* | O código do plano de arquivo do ente. |
| **Marco** | *enumeração {fim_processo, fim_contrato, contas_aprovadas}* | De quando se conta. |
| **Meses_Corrente** | *número* | --- |
| **Meses_Intermediario** | *número* | --- |
| **Destinacao** | *enumeração {eliminacao, guarda_permanente}* | --- |
| **Norma** | *texto (300)* | O ato que aprovou a tabela. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Guarda_Documento_Publico

O conjunto guardado: um por processo e um por licitante.

*Vigência: não.*

*Único: (ID_Contratacao_Publica, ID_Licitante).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Guarda_Documento** | *identificador* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica)* | --- |
| **ID_Licitante** | *referência (Mov_Licitante), opcional* | Vazio: o processo inteiro. |
| **ID_Guarda_Regra** | *referência (Cad_Guarda_Documento_Publico), opcional* | Sem regra, nada se elimina. |
| **Data_Marco** | *data, opcional* | --- |
| **Data_Limite** | *data, opcional* | --- |
| **Suspensa** | *booleano* | Ação judicial, tribunal de contas ou punição em curso param o prazo. |
| **Motivo_Suspensao** | *texto (500), opcional* | --- |
| **Situacao** | *enumeração {em_uso, guardado, prazo_vencido, autorizado_eliminar, eliminado, permanente}* | --- |
| **Data_Autorizacao** | *data, opcional* | Do arquivo público do ente (Lei 8.159/1991, art. 9º). |
| **Data_Edital_Ciencia** | *data, opcional* | --- |
| **Data_Eliminacao** | *data, opcional* | --- |
| **ID_Participante_Responsavel** | *referência (Cad_Participante), opcional* | --- |
| **ID_Documento_Termo** | *referência (Cad_Documento), opcional* | A lista e o termo de eliminação. Esses ficam para sempre. |

Cad_Exigencia_Processo_Publico

A lista do que cada tipo de processo precisa ter, e em que fase.

*Vigência: sim.*

*Único: (ID_Orgao_Publico, Tipo_Processo, ID_Tipo_Documento, Fase, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Exigencia_Processo** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico), opcional* | Vazio: vale para todos. |
| **Tipo_Processo** | *enumeração {licitacao, dispensa_valor, dispensa_outras, emergencial, inexigibilidade, adesao_ata, obra, servico_mao_obra, contrato, pagamento}* | --- |
| **ID_Tipo_Documento** | *referência (Cad_Classe_Sistema, domínio = tipo_documento_pncp), opcional* | --- |
| **Descricao** | *texto (200)* | --- |
| **Fase** | *enumeração {antes_da_divulgacao, antes_da_homologacao, antes_da_assinatura, antes_do_pagamento, encerramento}* | --- |
| **Efeito** | *enumeração {impede, avisa}* | --- |
| **Fundamento** | *texto (200)* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Controle_Externo

Cada pedido, alerta ou decisão de quem fiscaliza: controle interno, tribunal de contas, Ministério Público (arts. 169 a 171).

*Vigência: não.*

*Único: (ID_Orgao_Publico, Numero_Interno).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Controle_Externo** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Numero_Interno** | *número* | --- |
| **Orgao_Controle** | *enumeração {controle_interno, tribunal_contas, ministerio_publico, camara, cidadao, outro}* | --- |
| **Tipo** | *enumeração {requisicao, alerta, representacao, suspensao_cautelar, determinacao, recomendacao, julgamento}* | --- |
| **Numero_Processo_Controle** | *código (60), opcional* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico), opcional* | --- |
| **Data_Recebimento** | *data* | --- |
| **Data_Limite_Resposta** | *data, opcional* | Suspensão da licitação: dez dias úteis (art. 171, § 2º). |
| **Data_Resposta** | *data, opcional* | --- |
| **Protocolo_Resposta** | *código (60), opcional* | --- |
| **Decisao** | *texto, opcional* | --- |
| **Situacao** | *enumeração {aberto, respondido, em_cumprimento, cumprido, em_recurso, encerrado}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Cad_Prestacao_Tribunal

O que cada tribunal de contas quer receber e em que prazo. Muda por Estado.

*Vigência: sim.*

*Único: (ID_Estado, Sistema, Modulo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_Tribunal** | *identificador* | --- |
| **ID_Estado** | *referência (Cad_Estado)* | --- |
| **ID_Municipio** | *referência (Cad_Municipio), opcional* | Revisão 111 (documento 396): só nos tribunais municipais, que são dois: o da capital de São Paulo e o da capital do Rio. |
| **Sistema** | *texto (60)* | Em São Paulo, Audesp, Fase IV. |
| **Modulo** | *enumeração {edital, contratacao_direta, licitacao, ata, ajuste, empenho, execucao, pagamento, termo, outro, julgamento, anulacao, deserta_fracassada, adesao_ata, obra, cadastro, planejamento, acompanhamento_mensal, balancete, demonstrativo, folha, ato_pessoal, conciliacao_bancaria, terceiro_setor, emergencial, restos_a_pagar}* | Revisão 111 (documento 396): os módulos do Sicom, do Sigfis e das outras fases do Audesp. |
| **ID_Obrigacao** | *referência (Cad_Obrigacao_Acessoria)* | Revisão 111 (documento 396): liga ao leiaute e às datas publicadas (arquivo 10). |
| **Tipo_Prazo** | *enumeração {dias_apos_marco, fim_do_mes_seguinte, ultimo_dia_util_mes_seguinte, data_publicada}* | Revisão 111 (documento 396): data_publicada: a data vem de `Cad_Obrigacao_Prazo_Entrega`. |
| **Prazo_Dias** | *número, opcional* | Revisão 111 (documento 396): vazio quando o prazo é o fim do mês seguinte ou uma data publicada. |
| **Dias_Uteis** | *booleano* | --- |
| **Marco** | *enumeração {publicacao, homologacao_ou_adjudicacao, assinatura, assinatura_ou_publicacao, medicao, pagamento, fim_do_mes, ato}* | Revisão 111 (documento 396): ato: a data do próprio ato (julgamento, anulação, adesão). |
| **Valor_Minimo** | *número, opcional* | Em reais, já convertido. |
| **Quantidade_Unidade_Fiscal** | *número, opcional* | Revisão 111 (documento 396): em São Paulo, 2.500 UFESP. O ERP converte pelo valor do ano (LI89). |
| **ID_Prestacao_Exigida** | *referência (Cad_Prestacao_Tribunal), opcional* | Revisão 111 (documento 396): o envio que precisa ter sido aceito antes. |
| **Dia_Inicio_Troca** | *número, opcional* | Revisão 111 (documento 396): no Sicom, 8. |
| **Dia_Fim_Troca** | *número, opcional* | Revisão 111 (documento 396): no Sicom, 17. |
| **Troca_Invalida_Seguintes** | *booleano* | Revisão 111 (documento 396): trocar um mês do acompanhamento mensal derruba os meses seguintes, que precisam ir de novo. |
| **Formato** | *enumeração {json, xml, texto, digitacao, outro}* | --- |
| **Norma** | *texto (300)* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Prestacao_Tribunal_Envio

Cada envio ao tribunal, com o prazo e a resposta.

*Vigência: não.*

*Único: (ID_Orgao_Publico, Numero_Envio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_Envio** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **Numero_Envio** | *número* | --- |
| **ID_Prestacao_Tribunal** | *referência (Cad_Prestacao_Tribunal)* | --- |
| **ID_Leiaute_Versao** | *referência (Cad_Obrigacao_Leiaute_Versao), opcional* | Revisão 111 (documento 396): o leiaute usado. Obrigatório para enviar. |
| **Ambiente** | *enumeração {teste, oficial}* | Revisão 111 (documento 396): o Audesp tem um ambiente piloto. |
| **Operacao** | *enumeração {incluir, retificar, trocar_mes, excluir}* | Revisão 111 (documento 396): o que se está mandando. |
| **ID_Envio_Anterior** | *referência (Mov_Prestacao_Tribunal_Envio), opcional* | Revisão 111 (documento 396): o envio que este corrige. |
| **Competencia** | *data, opcional* | Revisão 111 (documento 396): primeiro dia do mês, nos envios mensais. |
| **Periodo** | *enumeração {normal, abertura, encerramento_13, encerramento_14}* | Revisão 111 (documento 396): o Sigfis tem os meses 0 e 13; o Audesp, 13 e 14. |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico), opcional* | --- |
| **ID_Ata_Registro_Preco** | *referência (Cad_Ata_Registro_Preco), opcional* | --- |
| **Data_Marco** | *data* | --- |
| **Data_Limite** | *data* | --- |
| **Impressao_Arquivo** | *código (64), opcional* | Revisão 111 (documento 396): a impressão digital do arquivo que saiu. |
| **Data_Hora_Envio** | *data/hora, opcional* | --- |
| **Situacao** | *enumeração {a_enviar, enviado, aceito, recusado, dispensado, invalidado}* | dispensado: abaixo do valor mínimo. Revisão 111 (documento 396): invalidado: precisa ir de novo, porque um mês anterior foi trocado. |
| **Protocolo** | *código (60), opcional* | --- |
| **Mensagem_Retorno** | *texto, opcional* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

16.8. Regras: planejamento e disputa

| **Nº** | **Regra** |
|---|---|
| **LI1** | A parte se liga por órgão, em `modulo_fiscal_opcional` (`licitacao`), e nasce **desligada**. Órgão que licita em outro sistema traz só o resultado, a ata e o contrato |
| **LI2** | Uma pessoa não faz duas funções que se fiscalizam: quem conduz a licitação não é fiscal nem gestor do mesmo contrato, e quem pede não homologa (art. 7º, § 1º). A lei não lista os pares (leitura minha; o órgão pode mudar) |
| **LI3** | Plano, processo e contrato saem das demandas. Demanda fora do plano pede justificativa. Os prazos do plano são do regulamento de cada ente |
| **LI4** | O processo só sai da fase preparatória com demanda, estudo técnico (ou justificativa), termo de referência, preço estimado, dotação reservada e parecer jurídico |
| **LI5** | Preço estimado: o menor entre a média, a mediana e o menor preço dos que sobraram, ou outro que o órgão escolher com motivo. Pede três preços, ou justificativa. Orçamento de fornecedor vale seis meses; contratação pública, um ano (art. 23) |
| **LI6** | Dispensa por valor: soma o que a unidade gestora já **gastou no ano** com objetos do mesmo ramo (art. 75, § 1º). O valor tem de ser **menor** que o limite, e não igual. O limite dobra para consórcio público e agência executiva (§ 2º) |
| **LI7** | Os limites mudam todo 1º de janeiro (art. 182) e ficam em `parametro_vigente`. Sem o valor do ano novo, o ERP avisa e não conclui a dispensa por valor |
| **LI8** | Aviso de dispensa: três dias úteis, preferencialmente (art. 75, § 3º) |
| **LI9** | Emergência: até um ano da ocorrência, sem prorrogar (art. 75, VIII). A mesma empresa pode ser chamada de novo na **mesma** emergência, desde que tudo caiba nesse ano, ou em outra emergência (STF, ADI 6890, pela tese que o TCE-SP publicou) |
| **LI10** | Pregão: bem comum, serviço comum e serviço **comum** de engenharia. Obra, serviço especial de engenharia e serviço intelectual vão por concorrência ou outra modalidade (art. 29) |
| **LI11** | Prazo do edital, em dias úteis (art. 55): bens 8 ou 15; serviços e obras 10, 25, 35 ou 60; maior lance 15; técnica 35. Mudou o edital, o prazo recomeça |
| **LI12** | Conta de prazo: sai o dia do começo, entra o do vencimento, e o começo é o primeiro dia útil depois da publicação (art. 183) |
| **LI13** | Modo de disputa: só fechado é proibido em menor preço e maior desconto; aberto é proibido em técnica e preço (art. 56) |
| **LI14** | Obra ou serviço de engenharia abaixo de 75% do orçado é inexequível. Abaixo de 85%, garantia adicional igual à diferença até o orçado (art. 59, §§ 4º e 5º). O ERP mostra e quem decide é o agente |
| **LI15** | Empate da pequena empresa: até 10% acima da melhor oferta, ou 5% no pregão, se a melhor não for de pequena empresa. Ela pode cobrir (LC 123, arts. 44 e 45). No pregão, tem **cinco minutos** depois dos lances (art. 45, § 3º) |
| **LI16** | Exclusivo para pequena empresa: item de até 80.000,00 em 2026. **Desde 01/01/2027**, até o limite do art. 75, I, atualizado (LC 238/2026, art. 8º) |
| **LI17** | Exclusivo para MEI: **opcional**, desde 01/01/2027, em item de até metade do limite do art. 75, II |
| **LI18** | Cota de até 25% para pequena empresa em bem divisível (LC 123, art. 48, III). Os benefícios não valem se o item, ou a obra, passar do teto da empresa de pequeno porte (art. 4º, § 1º) |
| **LI19** | Pequena empresa com pendência fiscal tem cinco dias úteis para regularizar, prorrogáveis |
| **LI20** | Punido no Ceis ou no Cnep não é habilitado nem contratado. A consulta se repete antes de assinar e de prorrogar |
| **LI21** | Impugnação: até três dias úteis antes da abertura. Resposta em três dias úteis. Recurso: três dias úteis, com a intenção na hora |

16.9. Regras: ata, contrato e PNCP

| **Nº** | **Regra** |
|---|---|
| **LI22** | Ata: um ano, mais um se o preço continuar vantajoso (art. 84). A quantidade só recomeça se o edital e a ata previrem, se o plano tratou disso e se a prorrogação for assinada antes do fim (Parecer AGU 75/2024/Decor; TCE-PR, Acórdão 392/26). Sem isso, segue só o saldo. Outros tribunais podem pensar diferente |
| **LI23** | Uso da ata nunca passa da cota do órgão. O saldo é a cota menos o usado |
| **LI24** | Adesão: cada órgão até **50%** do registrado no item, e todos juntos até **o dobro** (art. 86, §§ 4º e 5º) |
| **LI25** | Município adere a ata de outro município só se ela veio de licitação. Órgão federal não adere a ata estadual nem municipal (art. 86, §§ 3º e 8º) |
| **LI26** | O fornecedor aceita antes, o gerenciador autoriza depois |
| **LI27** | Preço da ata acima do mercado: negociar. Sem acordo, o fornecedor é liberado sem punição, e chama-se a reserva (regra federal, Decreto 11.462, art. 26) |
| **LI28** | Ata não obriga a comprar (art. 83) |
| **LI29** | Contrato e aditivo só valem depois de divulgados no PNCP: 20 dias úteis da assinatura na licitação, 10 na contratação direta (art. 94). O ERP avisa e segura o pagamento |
| **LI30** | Sem termo de contrato: só na dispensa por valor e na entrega imediata sem obrigação futura (art. 95). Compra verbal, até o limite do § 2º |
| **LI31** | Prazo máximo: contínuo, cinco anos e até dez com prorrogação; sistema estruturante, 15; receita sem investimento, dez, e com investimento, 35. Escopo se prorroga até acabar (arts. 106 a 114) |
| **LI32** | Garantia de até 5% do valor inicial, 10% com motivo e 30% na obra de grande vulto com seguro de retomada (arts. 98 e 99) |
| **LI33** | Aditivo: acréscimo de até 25% do valor inicial **atualizado**, ou 50% na reforma. A supressão tem o mesmo limite de 25% e conta separada |
| **LI34** | Reajuste, repactuação, multa e troca de razão social vão por apostila, sem aditivo (art. 136) |
| **LI35** | Reajuste pelo índice, um ano depois do orçamento estimado. Com mão de obra exclusiva, repactuação com planilha, um ano depois da proposta ou da convenção (arts. 25, § 8º, e 135) |
| **LI36** | Pagamento segue a **ordem cronológica** por fonte e por tipo: bens, locação, serviço e obra. Furar a fila pede motivo da lista do art. 141, § 1º, e aviso ao Tribunal de Contas. A fila é publicada todo mês |
| **LI37** | Mão de obra exclusiva: sem a prova do mês, o ERP segura a parte dos empregados. O órgão pode pagar direto a eles |
| **LI38** | Recebimento provisório pelo fiscal, definitivo por outra pessoa ou comissão. A liquidação sai do definitivo; a parte sem dúvida é paga |
| **LI39** | Atraso de mais de dois meses no pagamento dá ao contratado o direito de extinguir ou suspender (art. 137, § 2º, IV). O ERP avisa antes |
| **LI40** | Multa de 0,5% a 30%. Impedimento de até três anos, só no ente. Inidoneidade de três a seis anos, em todo o País. Defesa em 15 dias úteis; cadastro em 15 dias úteis da sanção |
| **LI41** | Multa se desconta do pagamento, depois da garantia e, por fim, se cobra (art. 156, § 8º) |
| **LI42** | O ERP confere a combinação de modalidade, artigo, modo e critério em `Cad_Pncp_Conformidade` antes de enviar |
| **LI43** | Ordem de envio: plano, contratação com itens e um arquivo, resultado, ata, contrato e termo. Contrato de registro de preços é recusado sem a ata publicada |
| **LI44** | Retificar manda tudo de novo, com justificativa. A senha do PNCP fica no cofre, e a chave vale uma hora |
| **LI45** | Município de até 20.000 habitantes: a lei deu seis anos da publicação, que foi em 01/04/2021, para usar o PNCP, a forma eletrônica e os agentes do quadro (art. 176). O prazo acaba em **01/04/2027** |

16.10. Regras: guarda dos documentos

| **Nº** | **Regra** |
|---|---|
| **LI46** | Todo documento do licitante fica no GED, com data, hora, origem e a impressão do arquivo (hash). Arquivo trocado vira versão nova, e o antigo continua |
| **LI47** | Proposta e documentos ficam **fechados** até a abertura (art. 13). Nem o administrador do sistema abre antes. Violar o sigilo é crime (Código Penal, art. 337-J) |
| **LI48** | Guarda-se de **todos**: vencedor, perdedor, inabilitado e desclassificado. O recurso e o controle dependem disso |
| **LI49** | O público vê o processo. Dado pessoal sai da versão pública, e a original fica com acesso restrito e registrado |
| **LI50** | Prazo e destino vêm da tabela do ente. O ERP não tem padrão: sem a regra, guarda sem prazo |
| **LI51** | Prazo vencido **não apaga nada**. A eliminação pede autorização do arquivo público, edital de ciência e termo (Lei 8.159/1991, art. 9º) |
| **LI52** | Ação judicial, tomada de contas ou punição em curso para o prazo |
| **LI53** | Papel digitalizado: 300 dpi, PDF/A e assinatura ICP-Brasil, para valer como original (Decreto 10.278/2020, art. 5º). O papel só sai depois disso, se não tiver valor histórico |

16.11. Regras: mais de um vencedor e o próximo colocado

| **Nº** | **Regra** |
|---|---|
| **LI54** | Uma licitação pode ter vários vencedores: um por item, um por lote, um na cota da pequena empresa e outro no resto, ou vários no **mesmo item** quando o edital aceita quantidade parcial |
| **LI55** | Quantidade parcial: o ERP atribui na ordem de classificação, até completar. O que falta é oferecido aos seguintes, primeiro pelo preço do vencedor (art. 82, IV e VII). Não se desclassifica quem não igualou o preço: ele pode ser chamado para o saldo (TCU, Acórdão 1564/2025-Plenário, pelo informativo 510) |
| **LI56** | A soma das quantidades dos vencedores nunca passa da quantidade do item |
| **LI57** | Vencedor não assinou: chama-se o próximo, **na ordem**. Primeiro nas condições do vencedor. Ninguém aceitou: negocia, mesmo acima do preço do vencedor. Sem acordo: contrata pelo preço de cada um, na ordem. Nas duas últimas, o teto é o estimado atualizado (art. 90, §§ 2º e 4º) |
| **LI58** | Contrato extinto: o próximo assume **só o saldo**, pela mesma ordem e pelos mesmos critérios (art. 90, § 7º). «Remanescente» é a parte que resta de objeto **já começado** (TCE-MG, Consulta 1210457, de 02/09/2026). Se nada foi entregue, chama-se do mesmo jeito, pela regra do § 2º. O saldo do empenho pode ser aproveitado (§ 8º) |
| **LI59** | Fornecedor entregou só parte: o ERP registra a falha e o prazo de correção. Sem correção, extingue-se **o contrato**, com defesa. O entregue é pago, e o saldo vai ao próximo. A chamada do próximo pode começar antes, mas o contrato novo só se assina depois de extinto o anterior. Recurso do fornecedor suspende a extinção (art. 168). Na ata sem cadastro de reserva, a AGU entende que não dá para contratar o que restou (Enunciado 53): o ERP avisa. Tirar do fornecedor só alguns itens e manter os outros (rescisão parcial): a lei não prevê, e não achei decisão que autorize ou proíba. O ERP só aceita com parecer jurídico. Para evitar o problema, o órgão pode fazer um contrato ou empenho por item |
| **LI60** | Ata com mais de um fornecedor `ativo` no item, pelo mesmo preço: o seguinte pode atender o que o primeiro não alcança, sem cancelar o registro (leitura minha do art. 82, VII). O decreto federal é mais fechado: reserva só entra se o vencedor não assinar ou tiver o registro cancelado (Decreto 11.462, art. 18, § 3º). É escolha do órgão |
| **LI61** | Credenciamento: todos os que cumprem podem ser contratados juntos. O edital diz como se divide a demanda (art. 79, § 1º, II) |
| **LI62** | Quem não assina ou não entrega responde: perde a garantia de proposta e pode ser punido (art. 90, § 5º). Quem é chamado depois e não aceita negociar **não** é punido (§ 6º) |
| **LI63** | Serviço: o mesmo órgão não contrata duas empresas para o mesmo serviço, salvo justificativa (Lei 14.133, art. 49; Decreto 11.462, art. 15, XIII). Para material não há essa proibição |

16.12. Regras: obras e serviços

| **Nº** | **Regra** |
|---|---|
| **LI64** | Obra e engenharia: não se faz sem projeto executivo, salvo obra ou serviço comum de engenharia com qualidade garantida só no termo de referência ou no projeto básico (arts. 46, § 1º, e 18, § 3º). Na contratação integrada, basta o anteprojeto |
| **LI65** | Orçamento da obra: Sicro para transporte, Sinapi para o resto, mais o BDI e os encargos. Município e Estado podem usar outra tabela se não houver dinheiro da União (art. 23, §§ 2º e 3º) |
| **LI66** | Preço global, integral, tarefa, integrada e semi-integrada: paga-se por **etapa concluída** do cronograma, e não por quantidade medida. Só o preço unitário paga por quantidade (art. 46, § 9º) |
| **LI67** | **Pagamento por medição, em obra e em serviço.** Obra: medição mensal, quando o regime permite (art. 92, § 5º). Serviço: por posto, por hora, por unidade, por ordem de serviço ou por etapa, no período do contrato. A medição passa pelo fiscal (provisório) e pelo gestor (definitivo), com o desconto do nível de serviço, e daí vai à liquidação. Usa a medição do arquivo 12, com preço, saldo e retenção de garantia |
| **LI68** | O desconto que o vencedor deu se mantém nos aditivos da planilha (art. 128). Serviço novo, sem preço no contrato: preço de referência com o mesmo desconto (art. 127) |
| **LI69** | Contratação integrada ou semi-integrada: não se muda o valor, salvo os quatro casos do art. 133. Matriz de riscos é obrigatória, como na obra de grande vulto (art. 22, § 3º) |
| **LI70** | Obra parada por mais de um mês: aviso público com o motivo, o responsável e a data de volta (art. 115, § 6º) |
| **LI71** | Obra concluída: garantia mínima de cinco anos (art. 140, § 6º). O ERP segue os consertos |
| **LI72** | Serviço contínuo com mão de obra exclusiva: planilha por posto, repactuação e prova mensal dos encargos (LI35 e LI37). O órgão não escolhe o empregado nem dá ordem direta a ele (art. 48) |
| **LI73** | Nível de serviço: resultado abaixo da meta desconta da fatura, até o máximo do contrato. O desconto não é multa |
| **LI74** | INSS da obra, CNO e retenção de 11% seguem o arquivo 10. O recebimento definitivo pede a regularidade da obra na Receita |

16.13. Regras: contínuos, emergência, fiscalização e contas

| **Nº** | **Regra** |
|---|---|
| **LI75** | Serviço contínuo (limpeza, vigilância, manutenção): até cinco anos, e até dez com prorrogação. O ERP avisa seis meses antes do fim e confere todo ano crédito e vantagem (arts. 106 e 107) |
| **LI76** | Limpeza e vigilância com empregado só para o órgão: LI37 e LI72. Se o órgão falhar na fiscalização, responde pelas verbas trabalhistas e, junto com a empresa, pela previdência (art. 121, § 2º) |
| **LI77** | Emergência: o processo precisa da prova do fato, do nexo, da quantidade necessária, da escolha do fornecedor, do preço, do parecer e da autorização (arts. 72 e 75, VIII). O ERP avisa 90 dias antes do fim do ano |
| **LI78** | Emergência não dispensa papel. Se a execução começou antes, os documentos entram depois, com a data verdadeira e o motivo. O ERP não aceita data para trás |
| **LI79** | Toda emergência abre a apuração de quem deu causa (art. 75, § 6º) e pede a licitação normal que vai tomar o lugar dela |
| **LI80** | Fim previsto de contrato não é emergência nova (TCE-PR, Acórdão 1435/26) |
| **LI81** | O processo só muda de fase com os documentos da lista de `Cad_Exigencia_Processo_Publico`. Faltou, o ERP impede ou avisa. Quem segue assume, com motivo |
| **LI82** | Quem fiscaliza vê tudo, até o sigiloso (art. 169, § 2º): usuário próprio, só de leitura, com a trilha do que abriu |
| **LI83** | Pasta para a fiscalização: um clique junta o processo inteiro em ordem, com índice e a impressão de cada arquivo |
| **LI84** | Pedido do tribunal tem prazo e responsável. Suspensão de licitação: dez dias úteis para responder (art. 171, § 2º) |
| **LI85** | O envio ao tribunal de contas muda por Estado e tem leiaute próprio. O ERP controla prazo e situação de todos. Em São Paulo, contrato vindo de ata vai sempre, qualquer que seja o valor. O **arquivo** só existe para o Estado cujo leiaute for desenhado |
| **LI86** | Antes de assinar a ata, o ERP avisa quais itens ficaram **sem cadastro de reserva** e pede que se consultem os outros licitantes. Sem reserva, o que restar de uma ata cancelada pede licitação nova (AGU, Enunciado 53) |

16.14. Roteiros (`Carga111`; **provisórios**)

| **Fato** | **Débito** | **Crédito** | **Fonte** |
|----------------------------------------|----------------|----------------|----------------|
| Contrato assinado, ou acréscimo | 7.1.2.3.1* | 8.1.2.3.1* (em execução) | Hospital da UFGD, 2025 |
| Medição ou nota liquidada | 8.1.2.3.1* (em execução) | 8.1.2.3.1* (executado) | Idem, com leitura minha |
| Supressão ou fim com saldo | 8.1.2.3.1* (em execução) | 7.1.2.3.1* | Leitura minha |
| Garantia recebida: seguro ou fiança | 7.1.1.1.1* | 8.1.1.1.1* (a executar) | Manual contábil do MPU, 02.08, 31/03/2026 |
| Garantia devolvida ou vencida | 8.1.1.1.1* | 7.1.1.1.1* | Idem |
| Caução em dinheiro | 1.1.1 (F) | 2.1.8.8.1.04* | Idem |
| Devolução da caução | 2.1.8.8.1.04* | 1.1.1 (F) | Idem |

O asterisco pede o último nível, que varia de uma fonte para outra (C420). Na garantia e na caução, o débito e o crédito são os do MPU. No contrato, a fonte dá a conta, e o par é leitura minha. A baixa do contrato acontece na liquidação (UFRJ, 2022). O órgão só pode detalhar **abaixo** do último nível do plano nacional (Portaria STN 1.952/2025, art. 1º, parágrafo único): o último nível vem do plano do ente.

16.15. Envio aos tribunais de contas de São Paulo, de Minas Gerais e do Rio de Janeiro (documento 396)

Cad_Orgao_Tribunal

Como o órgão é conhecido no tribunal de contas do Estado dele, e com que acesso envia.

*Vigência: sim.*

*Único: (ID_Orgao_Publico, ID_Unidade_Gestora, Sistema, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Orgao_Tribunal** | *identificador* | --- |
| **ID_Orgao_Publico** | *referência (Cad_Orgao_Publico)* | --- |
| **ID_Unidade_Gestora** | *referência (Cad_Unidade_Gestora), opcional* | Vazio: vale para o órgão inteiro. |
| **ID_Estado** | *referência (Cad_Estado)* | --- |
| **Sistema** | *texto (60)* | Audesp, Sicom, Sigfis, ou o da capital. |
| **Codigo_Municipio** | *código (10), opcional* | O código do tribunal, e não o do IBGE. |
| **Codigo_Entidade** | *código (10), opcional* | --- |
| **Codigo_Unidade_Compradora** | *código (20), opcional* | --- |
| **Forma_Envio** | *enumeração {erp, contratos_gov_br, outro_sistema}* | Órgão do Estado de São Paulo que usa o Contratos.gov.br não envia pelo ERP. |
| **Ambiente** | *enumeração {teste, oficial}* | Nasce em teste. |
| **ID_Segredo_Acesso** | *referência (Cad_Cofre_Segredo), opcional* | Usuário e senha do tribunal, no cofre. |
| **ID_Participante_Responsavel** | *referência (Cad_Participante)* | Quem responde pelo envio. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Prestacao_Campo_Origem

De onde sai cada campo do leiaute do tribunal. Leiaute novo é carga nova, e não programa novo.

*Vigência: sim.*

*Único: (ID_Leiaute_Campo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_Campo_Origem** | *identificador* | --- |
| **ID_Leiaute_Campo** | *referência (Cad_Obrigacao_Leiaute_Campo)* | --- |
| **Tipo_Origem** | *enumeração {campo, valor_fixo, conta, codigo_traduzido}* | --- |
| **Tabela_Origem** | *código (60), opcional* | --- |
| **Campo_Origem** | *código (60), opcional* | --- |
| **Valor_Fixo** | *texto (100), opcional* | --- |
| **Regra** | *texto (500), opcional* | A conta, em palavras, quando não é cópia direta. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Prestacao_De_Para

O código do ERP e o código que o tribunal espera.

*Vigência: sim.*

*Único: (ID_Leiaute_Campo, Codigo_Erp, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_De_Para** | *identificador* | --- |
| **ID_Leiaute_Campo** | *referência (Cad_Obrigacao_Leiaute_Campo)* | --- |
| **Codigo_Erp** | *código (60)* | --- |
| **Codigo_Tribunal** | *código (20), opcional* | Vazio quando não há par. |
| **Situacao** | *enumeração {tem_par, sem_par}* | sem_par: o ERP não envia e não escolhe um código parecido (LI95). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Prestacao_Tribunal_Codigo

O código que cada edital, licitação, ata, contrato ou obra recebeu para o tribunal. Não muda nunca.

*Vigência: não.*

*Único: (ID_Orgao_Tribunal, Tipo, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_Codigo** | *identificador* | --- |
| **ID_Orgao_Tribunal** | *referência (Cad_Orgao_Tribunal)* | --- |
| **Tipo** | *enumeração {edital, licitacao, dispensa, inexigibilidade, adesao_ata, ata, ajuste, obra}* | --- |
| **Codigo** | *código (30)* | --- |
| **ID_Contratacao_Publica** | *referência (Mov_Contratacao_Publica), opcional* | --- |
| **ID_Ata_Registro_Preco** | *referência (Cad_Ata_Registro_Preco), opcional* | --- |
| **ID_Contrato_Publico** | *referência (Cad_Contrato_Publico), opcional* | --- |
| **Origem** | *enumeração {erp, tribunal, sistema_anterior}* | tribunal: o Sigfis gera o número, e o empenho precisa dele. sistema_anterior: já tinha sido enviado antes do ERP. |
| **Data_Atribuicao** | *data* | --- |

Mov_Prestacao_Tribunal_Erro

Cada erro ou aviso que o tribunal devolveu.

*Vigência: não.*

*Único: (ID_Prestacao_Envio, Ordem).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Prestacao_Erro** | *identificador* | --- |
| **ID_Prestacao_Envio** | *referência (Mov_Prestacao_Tribunal_Envio)* | --- |
| **Ordem** | *número* | --- |
| **Classificacao** | *enumeração {impeditivo, aviso}* | --- |
| **Codigo_Erro** | *código (60), opcional* | --- |
| **Campo** | *texto (200), opcional* | --- |
| **Mensagem** | *texto* | --- |
| **Situacao** | *enumeração {aberto, corrigido, aceito_com_aviso}* | --- |
| **ID_Usuario** | *referência (Cad_Usuario), opcional* | Quem tratou. |

16.16. Regras: tribunais de contas

| **Nº** | **Regra** |
|---|---|
| **LI87** | O leiaute do tribunal é **dado**, no cadastro que já guarda o da ECF. Módulo sem leiaute carregado e conferido controla prazo, mas não envia. Liga-se por órgão, em `modulo_fiscal_opcional` (`tribunal_contas`), e nasce **desligado** |
| **LI88** | Audesp: edital, licitação, ata, contrato e empenho, nessa ordem. A ata pede a licitação já enviada (Comunicado SDG 50/2026, item 2.3). Nos outros, a espera é leitura minha |
| **LI89** | Audesp: vai a contratação com valor estimado de **2.500 UFESP** ou mais. Conta o valor estimado do processo de origem, e a UFESP do ano da publicação (leitura minha). Contrato vindo de ata vai sempre |
| **LI90** | Audesp: licitação deserta, fracassada ou revogada no caminho não vai. Revogada ou anulada depois da homologação vai |
| **LI91** | Audesp, obra que já estava na fase antiga: continua lá até acabar, sem passar para a nova. O ERP avisa as duas atualizações do ano, em abril e em outubro |
| **LI92** | Audesp, o que ficou para trás: 90 dias corridos desde 03/11/2026. Acaba em **01/02/2027** |
| **LI93** | Sicom, edital e licitação: cinco dias úteis depois de **cada ato**: publicação, julgamento, homologação, dispensa ou inexigibilidade, anulação, deserta ou fracassada e adesão a ata (IN TCEMG 02/2023, art. 3º). Não achei valor mínimo: vai tudo |
| **LI94** | Sicom mensal: até o fim do mês seguinte. A troca de um mês é só do dia 8 ao dia 17. Trocar o acompanhamento mensal **derruba os meses seguintes**, e o ERP monta a lista do que vai de novo. O balancete não se troca: o acerto vai no mês em que o erro apareceu |
| **LI95** | Código do ERP sem par no tribunal impede o envio. Exemplo: item só para MEI, que não aparece na lista de benefícios do edital do Audesp que consegui ler |
| **LI96** | O código dado ao edital, à licitação, à ata e ao contrato não muda. Correção vai com o mesmo código |
| **LI97** | Todo órgão começa no ambiente de teste, quando o tribunal tem um. Passa ao oficial com a decisão do responsável |
| **LI98** | Erro impeditivo volta para quem fez, com o campo. Aviso não para, mas fica até alguém tratar |
| **LI99** | O envio ao tribunal não substitui o PNCP, e o PNCP não substitui o tribunal. O ERP usa o mesmo dado nos dois, e não pede digitação de novo |
| **LI100** | Sigfis, edital: dois dias úteis da publicação (Deliberação TCE-RJ 312/2020, art. 2º). Licitação, dispensa e contrato: até o último dia **útil** do mês seguinte (Deliberação 281/2017, art. 4º). O manual diz em outro ponto «último dia»; o ERP usa o mais curto |
| **LI101** | Sigfis: edital e atos são **digitados** no site. O ERP monta a folha com os dados na ordem da tela, e guarda o protocolo e o número que o Sigfis gera |
| **LI102** | Sigfis, contas do mês: arquivos **XML**, 14 remessas por ano: abertura, doze meses e encerramento. O empenho leva o número do contrato e o da licitação no Sigfis. Sem eles, o motivo |
| **LI103** | Sigfis: corrigir um mês exige mandar de novo **todos os arquivos dele e dos meses seguintes** já enviados |
| **LI104** | As duas capitais não respondem ao tribunal do Estado, e sim ao próprio (Constituição, art. 31, §§ 1º e 4º). O ERP escolhe o tribunal pelo **ente**: a prefeitura de Campinas usa o do Estado, e a de São Paulo, o do município. O governo do Estado, mesmo com sede na capital, usa o do Estado |
| **LI105** | Capital do Rio: edital de concorrência em três dias úteis; ata, contrato e convênio acima do valor mínimo, em 30 dias da publicação. Aditivo não vai (quadro do TCMRJ de 2019, a conferir) |
| **LI106** | Capital de São Paulo: contratação emergencial tem processo aberto em **um dia útil**, com acesso ao tribunal e a palavra «emergencial» na especificação (Resolução TCM 16/2022). Não achei regra geral de envio de edital e contrato |
