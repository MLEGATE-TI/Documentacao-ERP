# MO-08 Motor de Apuração de CBS, IBS e Imposto Seletivo, volume 2: documentos 150, 153, 156, 196

*Mlegate · ERP · 07/12/2026 · versão 2*

*Volume 2 de 4 do **destino MO-08** (motor nº 22). O volume 1 traz o resumo do desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e os limites. Aqui estão, **inteiros e sem alteração**, os documentos 150, 153, 156, 196.*

# Origem: documento 150

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho do B5: regimes setoriais da CBS (bares e restaurantes, cooperativa, locação por temporada e agência de turismo) — Documento 150

*Terceiro dos seis desenhos que você liberou com o reenvio da LC 214, da LC 227 e do Decreto 12.955 (Q161-4), na ordem que você escolheu (156, 157, 150, 158, 159 e 160). Responde à Q148-5 (bares e restaurantes é o próximo desenho), à Q148-15 (modelo de relação com agência e plataforma) e à Q94-4 (onde fica o tipo de serviço da agência). **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O B5 do documento 94 reunia os regimes setoriais que a LC 214 trata em capítulos próprios. Antes de desenhar, conferi o que o dicionário já tem para cada um. **O dicionário já cobre mais do que parecia**: o Motor de Regras escolhe o código de tributação e o percentual de redução vive em `Cad_Cclasstrib`; a base especial já tem catálogo (`Cad_Regra_Base_Calculo_Cbs`) e linhas por item (`Mov_Apuracao_Tributo_Item_Base_Especial`); a dedução da agência já tem `Mov_Agencia_Turismo_Repasse`; o regime específico e a listagem da cooperativa já existem; o hotel e o TEF foram consolidados na revisão 27. Por isso este documento desenha **só o que falta**.

O desenho acrescenta **5 entidades novas (71 campos)** e altera **11 existentes**, com **17 campos novos**, 2 valores novos em enumerações existentes e 3 grupos de valores de domínio (seção 8). Tudo na Contabilidade & Fiscal.

| Regime | O que a lei diz | O que o dicionário já tinha | O que este documento acrescenta |
|---|---|---|---|
| **Bares e restaurantes** (LC, arts. 273 a 276; Decreto, arts. 396 a 401) | Redução de 40%; crédito vedado ao adquirente; gorjeta e valores de plataforma saem da base se segregados e dentro do limite de 15%; sem segregação, a base é o total (§ 4º) ou o regime geral (art. 398) | Catálogo de base especial, linhas por item, Motor de Regras, hotel com o mesmo regime | Limite da exclusão (cinco colunas na regra, três na linha), conferência do repasse da gorjeta, fornecimento sob contrato |
| **Cooperativa** (LC, arts. 271 e 272; Decreto, arts. 391 a 395) | Alíquota zero entre associado e cooperativa optante; o associado transfere crédito até o menor de dois limites, com nota de débito específica | Regime específico, associados, listagem, créditos e taxas de depreciação | Transferência de crédito (`Mov_Cooperativa_Transferencia_Credito`), tipo da cooperativa, associado fora do regime regular, tipo de envio da listagem |
| **Locação por temporada** (LC, art. 253; Decreto, art. 410) | Locação de imóvel residencial por até 90 dias ininterruptos segue as regras da hotelaria | Só a locação de longo prazo, mensal | `Mov_Locacao_Temporada` e `Cad_Locacao_Temporada_Regra` |
| **Agência de turismo** (LC, arts. 288 a 291; Decreto, arts. 417 a 420) | Dedução do repasse na intermediação; sem dedução no fornecimento direto; crédito do adquirente | Repasse, conferência de valor e câmbio | `Tipo_Servico_Agencia` (Q94-4) e o modelo de relação com a agência (Q148-15) |

**Seis achados que você precisa ler.**

1. **A numeração do Decreto não é a da LC.** Cooperativa: LC, arts. 271 e 272 = Decreto, arts. 391 a 395. Bares e restaurantes: LC, arts. 273 a 276 = Decreto, arts. 396 a 401. Locação de temporada: LC, art. 253 = Decreto, art. 410. Agência: LC, arts. 288 a 291 = Decreto, arts. 417 a 420. Cito sempre os dois.
2. **O limite de 15% da gorjeta tem três pontos que o texto não resolve** (sobre o quê se mede, o que acontece com o excesso e como o § 3º rateia). Modelei os três como **parâmetros com vigência** e carreguei uma leitura conservadora e provisória; o contador decide (Q150-C1 a Q150-C3). Nenhum percentual ou regra fica escondido no código.
3. **O repasse da gorjeta ao empregado é fato de folha, não de nota.** A exclusão da base depende dele (art. 399, § 1º, I, a), mas o ERP de vendas não o enxerga. Criei uma conferência mensal que **avisa, não bloqueia**; a exclusão da base não espera por ela.
4. **A LC 227 incluiu a locação de temporada na receita e na contagem de imóveis dos limites da pessoa física** (LC, art. 253, § 2º). O dicionário já tinha `Mov_Locacao_Limite_Pf`; o texto dele passa a dizer isso, sem campo novo. O Decreto repete no art. 410, § 1º (a pessoa física é contribuinte do regime regular se atender ao art. 382).
5. **A LC limita a transferência de crédito da cooperativa mais do que o Decreto.** O art. 272, parágrafo único, da LC diz que a transferência alcança **apenas os bens e serviços usados na produção do que o associado fornece à cooperativa**; o art. 394 do Decreto não repete a frase e usa só os dois limites dos §§ 1º a 3º. Carrego a leitura do Decreto como provisória e pergunto ao contador (Q150-C7).
6. **Q140-7 (`Cad_Aliquota_Combustivel`) não é deste desenho.** O B5 do documento 94 e a Q148-5 só falam de bares e restaurantes e hotelaria; combustíveis é regime monofásico. Mantive a linha de pendência e pergunto na Q150-11.

## 2. Regras que segui

Valem as dos documentos 156 e 157 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória com `Situacao_Dado = provisorio` até o contador validar; o ERP avisa e nunca bloqueia; extensão 1:1 para o que a minoria usa; nomes em português com sublinhado; prefixo `Valor_` só em número, referência, texto e enumeração). Mais estas:

1. **O percentual de redução fica em `Cad_Cclasstrib`.** Os 40% de bares e restaurantes, da hotelaria e da locação de temporada não aparecem em nenhuma tabela nova: o Motor escolhe o cClassTrib e o percentual vem dele (D-N426, Q148-13). Este documento não inventa código de classificação tributária; as regras do Motor são cadastro do usuário e do contador.
2. **Cito sempre "LC, art. X" e "Decreto, art. Y".**
3. **O ERP só registra o que não se deriva.** Limite, parcela da gorjeta, teto da transferência de crédito, dias de ocupação e enquadramento saem de cálculo; guardo o valor calculado só quando um evento posterior pode mudá-lo e o cálculo precisa se repetir sem ambiguidade.
4. **Reaproveito o padrão de `Mov_Apuracao_Tef`** para o que depende de decisão: `Status` {calculada, pendente_decisao, confirmada}, com a pendência escrita por extenso.
5. **Uma leitura minha é sempre dita como minha.** Onde o texto não decide, a coluna e a pergunta dizem; a carga sai provisória.


## 3. Bares e restaurantes (LC, arts. 273 a 276; Decreto, arts. 396 a 401)

### 3.1 O que o texto pede

O regime vale para a alimentação e as bebidas **não alcoólicas** preparadas e manipuladas no próprio estabelecimento de bares, restaurantes, lanchonetes, pastelarias, padarias, casas de chá, de sucos, de doces e salgados, cafeterias e sorveterias (Decreto, art. 396). A alíquota tem redução de 40% (art. 400) e o adquirente não toma crédito (art. 401).

Ficam **fora do regime** e seguem o regime geral (art. 397): a alimentação para pessoa jurídica sob contrato, ainda que não formalizado, classificada nas posições 1.0301.31.00, 1.0301.32.00 e 1.0301.39.00 da NBS ou fornecida por empresa de CNAE 5620-1/01; o produto comprado de terceiros e não preparado no estabelecimento; e a bebida alcoólica, ainda que preparada no local.

O documento fiscal precisa **segregar** o que é do regime e o que é do regime geral; sem segregação, o valor total vai para o regime geral (art. 398, parágrafo único).

A base é o valor da operação de fornecimento (art. 399). **Saem da base** (§ 1º): (I) a gorjeta do fornecimento de alimentação no regime, desde que (a) seja repassada integralmente ao empregado, sem prejuízo do que o empregador retiver por determinação legal, e (b) não passe de 15% do valor total do fornecimento de alimentação e de bebidas; (II) os valores não repassados ao bar ou restaurante pelo serviço de entrega e intermediação de pedidos por plataforma digital. A exclusão exige que gorjeta e valores da plataforma estejam **segregados** no documento (§ 2º); o percentual se calcula pela relação entre o fornecimento no regime e o valor total da operação (§ 3º); sem segregação, a base é o valor total do fornecimento no regime (§ 4º). **A LC só tem as exclusões e o teto** (art. 274, parágrafo único); a segregação, o rateio do § 3º e o § 4º são do Decreto, e as linhas de carga correspondentes levam `Origem_Regra = decreto` e vão ao contador.

### 3.2 O que o dicionário já tem

| Peça | O que faz |
|---|---|
| `Cad_Regra_Base_Calculo_Cbs` | Uma linha por componente da base, com `Efeito_Na_Base` {integra, exclui, substitui, reduz_percentual, …}, `Percentual_Reducao` e as marcas `Exige_Constar_No_Documento_Fiscal` e `Exige_Sem_Evento_Posterior`. Serve ao desconto incondicional e ao reembolso |
| `Mov_Apuracao_Tributo_Item_Base_Especial` | A linha filha da apuração, com `Valor_Ajuste` com sinal (positivo integra, negativo exclui) e `ID_Regra_Base_Calculo` |
| Motor de Regras | Escolhe `id_cst_ibs_cbs` e `id_classtrib` por critérios (NBS, CNAE do item, cliente) |
| Documento 148 (hotel) | O hotel usa as mesmas regras de bares e restaurantes e a nota sem item próprio gera aviso |

**O que falta**, em quatro pontos: (1) o dicionário não sabe de **limite**: nenhuma linha da base especial tem teto; (2) não há **componente** para a gorjeta nem para o valor da plataforma; (3) o Motor não tem como dizer, no resultado, "este item é um componente da base" (ele só devolve código de tributação, alíquota e destinação); (4) nada confere o **repasse ao empregado**. O art. 397, I (alimentação a pessoa jurídica sob contrato) também não tem critério: o CNAE do emitente e a marca "sob contrato" não existem como critério do Motor.

### 3.3 Desenho

**Componentes.** Dois valores novos no domínio `componente_base_calculo_ibs_cbs`: `gorjeta_bar_restaurante` e `intermediacao_plataforma_pedido`. O usuário ou o PDV lança cada um como item próprio da nota (a segregação do § 2º); o Motor reconhece o item e devolve o novo resultado `componente_base_calculo`, e o ERP gera a linha de base especial.

**Limite.** Cinco colunas novas em `Cad_Regra_Base_Calculo_Cbs` (sobre o quê se mede, qual percentual, se rateia pelo § 3º, o que acontece com o excesso, e se exige repasse); três colunas novas em `Mov_Apuracao_Tributo_Item_Base_Especial` (o valor informado, o teto calculado e a situação do limite). A leitura provisória carregada é: o teto é 15% do valor total do fornecimento de alimentação e de bebidas **do documento** (`total_alimentacao_e_bebidas`); a gorjeta entra na conta pela **parcela** do § 3º (fornecimento no regime dividido pelo valor total da operação, com a gorjeta); se passa do teto, **todo o valor integra a base** (`todo_valor_integra`), a leitura literal de "desde que não exceda". A outra leitura possível (`so_excesso_integra`) fica a um valor de enumeração de distância.

**Fornecimento sob contrato.** `Indicador_Fornecimento_Sob_Contrato` na nota de saída (o usuário marca; art. 397, I diz "ainda que não formalizado", então o contrato não é prova), mais três critérios novos do Motor (`cnae_do_emitente`, `tipo_pessoa_do_destinatario`, `fornecimento_sob_contrato`). O critério de NBS já existe.

**Repasse da gorjeta.** `Mov_Gorjeta_Repasse_Periodo` (seção 3.5): um registro por estabelecimento e mês que confere a gorjeta cobrada, a retida por lei e a repassada. Avisa; não bloqueia.

### 3.4 Exemplo calculado

Nota de um restaurante com alimentação preparada no local de R$ 1.000,00 (regime), uma bebida alcoólica de R$ 200,00 (regime geral) e gorjeta segregada de R$ 120,00. Valor total do fornecimento de alimentação e bebidas: R$ 1.200,00; valor total da operação com a gorjeta: R$ 1.320,00; teto de 15%: R$ 180,00; relação do § 3º: 75,76%.

| Caso | Gorjeta | Dentro do teto? | Parcela da gorjeta que cabe ao regime | Exclusão (`Valor_Ajuste`) | Base do regime |
|---|---|---|---|---|---|
| 1. Dentro do teto, repassada | R$ 120,00 | Sim | R$ 90,91 | −R$ 90,91 | R$ 1.000,00 |
| 2. Acima do teto, `todo_valor_integra` | R$ 250,00 | Não (teto R$ 180,00) | R$ 172,41 | R$ 0,00 | R$ 1.172,41 |
| 3. Acima do teto, `so_excesso_integra` (outra leitura) | R$ 250,00 | Não | R$ 172,41 | −R$ 124,14 | R$ 1.048,28 |

No caso 2 o aviso `acima_do_limite` aparece na linha da base especial e o ERP não exclui nada. No caso 3 a exclusão chega ao teto proporcional e o excesso integra. A base do regime sai de R$ 1.000,00 de alimentação mais a parcela da gorjeta, menos a exclusão. **Esta é uma leitura minha** (Q150-C1 e Q150-C3); os números acima saem do mesmo cálculo que o ERP faria.

### 3.5 Entidade nova: `Mov_Gorjeta_Repasse_Periodo`

O fato que prova uma das duas condições da exclusão da gorjeta (art. 399, § 1º, I, a): a gorjeta cobrada no mês pelo estabelecimento, o que a empresa reteve por determinação legal e o que repassou aos empregados. É conferência: o ERP registra e avisa, e a exclusão da base não depende dela (o repasse é fato de folha, não de nota). Um registro por estabelecimento e mês.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Gorjeta_Repasse` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) --- identidade | O estabelecimento que cobrou a gorjeta. |
| `Competencia` | competência --- identidade | O mês. |
| `Valor_Gorjeta_Cobrada` | número | Calculado e armazenado: soma dos itens de gorjeta das notas de saída do mês (o item cujo resultado do Motor é o componente `gorjeta_bar_restaurante`). |
| `Valor_Gorjeta_Excluida_Base` | número | Calculado e armazenado: soma das exclusões aplicadas nas linhas filhas da regra da gorjeta. Fica abaixo da cobrada quando o limite não foi cumprido. |
| `Valor_Retido_Por_Lei` | número, opcional | Informado: o que o empregador reteve por determinação legal, que o art. 399, § 1º, I, a, ressalva do repasse integral. A norma que fixa a retenção não está no Project; o contador a indica (Q150-C2). |
| `Valor_Repassado_Empregados` | número, opcional | O total repassado aos empregados no mês. |
| `Origem_Repasse` | enumeração {informado_pelo_usuario, folha}, opcional | `folha` só quando a Folha tiver rubrica de gorjeta (Q150-E3); até lá, informado. |
| `Valor_Diferenca` | número, opcional | Calculado: cobrada menos retida por lei menos repassada. Vazio enquanto faltar dado. |
| `Situacao_Repasse` | enumeração {sem_dado, conferido, divergente} | `conferido` com diferença zero; `divergente` gera aviso ao contador, nunca bloqueio. |
| `ID_Usuario_Informante` | referência (Cad_Usuario), opcional | Quem informou o repasse. |
| `Observacao` | texto, opcional | --- |


### 3.6 Mudanças em entidades existentes (bares e restaurantes)

**`Cad_Regra_Base_Calculo_Cbs`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Percentual_Limite_Exclusao` | número, opcional | O teto da exclusão, em percentual: 15 na gorjeta (art. 399, § 1º, I, b). Vazio nos componentes sem teto. |
| `Base_Do_Limite` | enumeração {fornecimento_no_regime, total_alimentacao_e_bebidas}, opcional | Sobre o que o teto se mede. Provisório na gorjeta: `total_alimentacao_e_bebidas`, a leitura literal de "valor total do fornecimento de alimentação e de bebidas" (Q150-C1). |
| `Rateia_Pela_Proporcao_Do_Regime` | booleano, opcional | Verdadeiro: só a parcela da gorjeta que cabe ao fornecimento do regime entra na conta, pela relação do § 3º (fornecimento no regime dividido pelo valor total da operação, com a gorjeta). Provisório: verdadeiro (Q150-C3). |
| `Excesso_Sobre_Limite` | enumeração {todo_valor_integra, so_excesso_integra}, opcional | O que acontece quando passa do teto. Provisório: `todo_valor_integra`, a leitura literal da condição "desde que não exceda" (Q150-C1). |
| `Exige_Repasse_Aos_Empregados` | booleano, opcional | Verdadeiro na gorjeta (art. 399, § 1º, I, a): o ERP confere `Mov_Gorjeta_Repasse_Periodo` e avisa, sem bloquear. |

**`Mov_Apuracao_Tributo_Item_Base_Especial`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Valor_Informado` | número, opcional | O valor que o documento traz do componente (a gorjeta ou o valor de plataforma), antes do limite. |
| `Valor_Limite` | número, opcional | O teto calculado pela regra (`Percentual_Limite_Exclusao` sobre a base escolhida). Vazio quando a regra não tem teto. |
| `Situacao_Limite` | enumeração {sem_limite, dentro_do_limite, acima_do_limite}, opcional | `acima_do_limite` gera aviso; o efeito na base vem de `Excesso_Sobre_Limite`. |

**`Cad_Motor_Regra_Resultado`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| Valor novo em `Tipo_Resultado` | `componente_base_calculo` | O item é um componente da base e o `Valor` do resultado é o código do componente (domínio `componente_base_calculo_ibs_cbs`). O ERP gera a linha filha de `Mov_Apuracao_Tributo_Item_Base_Especial`. |

**`Mov_Nota_Fiscal_Saida`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Indicador_Fornecimento_Sob_Contrato` | booleano, opcional | Alimentação a pessoa jurídica sob contrato, ainda que não formalizado (art. 397, I). O usuário marca; o Motor lê (critério `fornecimento_sob_contrato`). Vazio: o Motor trata como falso e avisa quando o cliente é pessoa jurídica. |


## 4. Cooperativa (LC, arts. 271 e 272; Decreto, arts. 391 a 395)

### 4.1 O que o texto pede

A cooperativa **opta** pelo regime específico (Decreto, art. 393): o pedido vale para o ano-calendário inteiro e é irretratável, feito entre 1º de setembro e 31 de outubro do ano anterior (§ 1º) ou, no início de atividade, junto do registro no cadastro, com efeito desde a data do registro (§ 3º). O pedido leva a listagem de associados com identificação e data de admissão (§ 4º); mudanças na listagem são comunicadas (§ 5º). Dentro do regime, a alíquota é **zero** quando o associado fornece à cooperativa de que participa e quando a cooperativa fornece a associado sujeito ao regime regular (art. 391, I e II); vale também entre cooperativas associadas entre si (§ 2º, I) e na venda de bem material de cooperativa de produção agropecuária a associado fora do regime regular, desde que anulados os créditos do bem (§ 2º, II; não vale nos insumos com diferimento, § 3º). Ficam de fora as operações com não associados, com associados fora do regime regular (exceto o § 2º, II), alheias aos objetivos sociais e de uso ou consumo pessoal (art. 392).

O **associado** sujeito ao regime regular pode transferir à cooperativa os créditos das operações antecedentes e os créditos presumidos (art. 394). A transferência só ocorre **depois de concluída a apuração** e fica limitada ao saldo credor (§ 1º, art. 44); entre cooperativas optantes, vai na proporção dos fornecimentos a cada uma (§ 2º); e cada cooperativa recebe, no máximo, a soma dos créditos do período (exceto os do ativo, mais a depreciação do ativo pelas taxas do Anexo I) multiplicada pela proporção dos fornecimentos à cooperativa sobre o total dos fornecimentos do associado (§ 3º). A transferência exige **documento fiscal com débito do tributo**, código de tributação específico e a expressão "Transferência de crédito de tributo nos termos do art. 394 do Regulamento da CBS" na descrição da operação (art. 395). A **LC** (art. 272, parágrafo único) acrescenta que a transferência alcança apenas os bens e serviços utilizados na produção do que o associado fornece à cooperativa; o Decreto não repete a frase (Q150-C7).

### 4.2 O que o dicionário já tem e o que falta

| Peça | Situação |
|---|---|
| `Cad_Participante_Regime_Especifico` (`sociedade_cooperativa`) | Existe. Falta o **tipo** da cooperativa, que decide o art. 391, § 2º, II (produção agropecuária) |
| `Cad_Cooperativa_Associado` | Existe (documento, admissão e saída). Falta saber se o associado **sem cadastro** é do regime regular |
| `Mov_Cooperativa_Listagem_Envio` | Existe. Falta separar a opção anual, a opção no início de atividade e a alteração da listagem (art. 393, § 5º) |
| `Cad_Taxa_Depreciacao_Cbs`, `Mov_Credito_Fiscal_Aplicacao` | Existem (taxas do Anexo I; uso do crédito) |
| Transferência de crédito | **Não existe.** Nenhuma entidade guarda o saldo credor, os dois limites, o rateio entre cooperativas e a nota do art. 395 |
| Qualificação do associado (B2, documento 116) | Existe: o associado é lido de `Cad_Participante_Qualificacao_Cbs` |
| `Mov_Apuracao_Pis_Cofins_Item` | Já tem `ID_Tipo_Cooperativa` (IND_TIP_COOP, domínio `tipo_sociedade_cooperativa`); reaproveito o domínio |

### 4.3 Entidade nova: `Mov_Cooperativa_Transferencia_Credito`

A transferência de crédito do associado à cooperativa (art. 394 do Decreto; art. 272 da LC): o limite do § 1º, o rateio entre cooperativas do § 2º, o teto do § 3º, o valor a transferir e a nota emitida (art. 395). Um registro por associado, cooperativa e mês. Mesmo padrão de `Mov_Apuracao_Tef`: calcula, fica pendente quando falta decisão e só confirma com a nota emitida. O associado é quem apura; a cooperativa recebe pela nota de entrada.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Transferencia_Credito` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | O associado sujeito ao regime regular que transfere o crédito. |
| `ID_Participante_Cooperativa` | referência (Cad_Participante) --- identidade | A cooperativa que recebe, optante do regime específico na competência (Cad_Participante_Regime_Especifico). |
| `Competencia` | competência --- identidade | O período de apuração da CBS a que o crédito se refere. |
| `Status` | enumeração {calculada, pendente_decisao, confirmada, cancelada} | `pendente_decisao` enquanto houver `Pendencia`; `confirmada` com a nota emitida. |
| `Valor_Saldo_Credor_Apuracao` | número | O saldo credor da apuração do período (art. 44), que é o teto do § 1º: lido da conta `saldo_credor_periodo_seguinte` de `Mov_Cbs_Apuracao_Espelho_Conta` (domínio `conta_apuracao_cbs`). A transferência só ocorre depois de concluída a apuração (`Mov_Cbs_Apuracao_Espelho.Situacao_Periodo = concluida`). |
| `Valor_Creditos_Exceto_Ativo` | número | § 3º, I, a: o total de créditos apropriados no período, inclusive os presumidos, menos os do ativo imobilizado. Leitura provisória do Decreto: todos os créditos do período; a restrição do art. 272, parágrafo único, da LC (só os insumos do que foi fornecido à cooperativa) espera o contador (Q150-C7). |
| `Valor_Creditos_Depreciacao_Ativo` | número | § 3º, I, b: a parte dos créditos de bens do ativo correspondente à depreciação do período, pela vida útil e pelas taxas de `Cad_Taxa_Depreciacao_Cbs` (Anexo I). |
| `Valor_Fornecimentos_A_Cooperativa` | número | § 3º, II, a: o que o associado forneceu a esta cooperativa no período, com a redução de alíquota do art. 391, I. |
| `Valor_Fornecimentos_Total_Associado` | número | § 3º, II, b: todos os fornecimentos do associado no período, inclusive os sem a redução. |
| `Valor_Fornecimentos_Cooperativas_Optantes` | número | § 2º: o que o associado forneceu ao conjunto das cooperativas optantes de que participa, no período. |
| `Percentual_Rateio_Cooperativas` | número (7,4) | § 2º: fornecimentos a esta cooperativa divididos pelos fornecimentos ao conjunto das optantes. Igual a 100 quando o associado é de uma cooperativa só. |
| `Percentual_Proporcao_Fornecimento` | número (7,4) | § 3º, II: fornecimentos a esta cooperativa divididos pelos fornecimentos totais do associado. |
| `Limite_Pelo_Rateio` | número | Saldo credor vezes o percentual de rateio (§§ 1º e 2º). |
| `Limite_Pela_Proporcao` | número | Soma dos créditos do § 3º, I, vezes a proporção do § 3º, II. |
| `Valor_A_Transferir` | número | O menor dos dois limites; zero se o saldo credor não é positivo. |
| `Valor_Transferido` | número, opcional | O que o associado decidiu transferir (o art. 394 diz "poderá transferir"); não passa de `Valor_A_Transferir` (aviso). |
| `ID_Nota_Fiscal_Saida` | referência (Mov_Nota_Fiscal_Saida), opcional | A nota com débito do tributo, código de tributação específico e a expressão do art. 395 na descrição da operação. |
| `Pendencia` | enumeração {nenhuma, apuracao_nao_concluida, saldo_nao_apurado, cooperativa_sem_opcao, associado_sem_qualificacao} | O que impede a confirmação. A apuração só confirma com `nenhuma`. |
| `ID_Usuario_Confirmacao` | referência (Cad_Usuario), opcional | Quem confirmou (padrão da Fase 0). |
| `Data_Hora_Confirmacao` | data/hora, opcional | Quando confirmou. |

**Pendências.** `apuracao_nao_concluida` (o § 1º só deixa transferir depois da apuração), `saldo_nao_apurado` (não há saldo credor do art. 44 para o período), `cooperativa_sem_opcao` (a cooperativa não é optante na competência) e `associado_sem_qualificacao` (o associado não é do regime regular pela qualificação do B2). O ERP avisa e deixa a transferência em `pendente_decisao`.

### 4.4 Exemplo calculado

Associado de duas cooperativas optantes (A e B) com saldo credor apurado de R$ 10.000,00; créditos do período exceto os do ativo de R$ 30.000,00 e depreciação do ativo de R$ 2.000,00; fornecimentos de R$ 60.000,00 à A, R$ 20.000,00 à B e R$ 100.000,00 no total (R$ 20.000,00 a quem não é cooperativa).

| Cooperativa | Rateio do § 2º | Limite pelo rateio (saldo × rateio) | Proporção do § 3º, II | Limite pela proporção (R$ 32.000,00 × proporção) | **A transferir** (o menor) |
|---|---|---|---|---|---|
| A | 75,00% | R$ 7.500,00 | 60,00% | R$ 19.200,00 | **R$ 7.500,00** |
| B | 25,00% | R$ 2.500,00 | 20,00% | R$ 6.400,00 | **R$ 2.500,00** |

Com o mesmo associado e **saldo credor de R$ 40.000,00**, o limite pelo rateio sobe (A: R$ 30.000,00; B: R$ 10.000,00) e passa a valer o do § 3º: **A: R$ 19.200,00; B: R$ 6.400,00**. O teto do § 3º é sempre calculado; o do rateio é o que decide quando o saldo credor é pequeno.

### 4.5 Mudanças em entidades existentes (cooperativa)

**`Cad_Participante_Regime_Especifico`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `ID_Tipo_Cooperativa` | referência (Cad_Classe_Sistema, domínio = tipo_sociedade_cooperativa), opcional | Só quando `Tipo_Regime_Especifico` é `sociedade_cooperativa`. O mesmo domínio do IND_TIP_COOP da EFD-Contribuições: `01` (produção agropecuária) liga o regime do art. 391, § 2º, II. |

**`Cad_Cooperativa_Associado`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Sujeito_Regime_Regular_Cbs` | booleano, opcional | Só quando `ID_Participante_Associado` está vazio (o associado tem só o documento): informado pelo usuário. Com participante cadastrado, vale o `Indicador_Contribuinte_Cbs` da qualificação (B2). |

**`Mov_Cooperativa_Listagem_Envio`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Tipo_Envio` | enumeração {opcao, alteracao_da_listagem} | `alteracao_da_listagem` é a comunicação do art. 393, § 5º. |
| `Tipo_Opcao` | enumeração {periodo_anual, inicio_de_atividade}, opcional | Só em `opcao`: no período de 1º/09 a 31/10 ou simultânea ao registro (art. 393, §§ 1º e 3º). |
| `Data_Inicio_Efeito` | data, opcional | Só no início de atividade: a data do registro, a partir da qual a opção produz efeito. Nos demais, vale `Ano_Efeito`. |

**`Mov_Credito_Fiscal_Aplicacao`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `ID_Transferencia_Credito` | referência (Mov_Cooperativa_Transferencia_Credito), opcional | A transferência que consumiu o crédito, só com `Forma_Utilizacao = transferencia_cooperativa`. |
| Valor novo em `Forma_Utilizacao` | `transferencia_cooperativa` | O crédito do associado usado na transferência do art. 394. |



## 5. Locação por temporada (LC, art. 253; Decreto, art. 410)

### 5.1 O que o texto pede

A locação, a cessão onerosa ou o arrendamento de **imóvel residencial**, por contribuinte do regime regular, **por período não superior a noventa dias ininterruptos**, segue as mesmas regras dos serviços de hotelaria (Decreto, art. 410; LC, art. 253): redução de 40% e crédito vedado ao adquirente (Decreto, arts. 405 e 407). A pessoa física é contribuinte do regime regular quando atende ao art. 382 (§ 1º), e o fornecedor emite o documento fiscal quando identificada a condição (§ 2º). A LC 227 mexeu nos §§ 1º e 2º do art. 253; o § 2º põe a locação de temporada na receita e na contagem de imóveis dos limites da pessoa física.

### 5.2 O que o dicionário já tem e o que falta

`Mov_Locacao_Faturamento` guarda a locação de longo prazo, uma linha por mês de faturamento, sem data de entrada e saída. `Mov_Locacao_Limite_Pf` apura os limites da pessoa física (art. 382). `Cad_Imovel` tem `Uso_Imovel` {residencial, nao_residencial}. **Faltam**: a ocupação por período (início, fim e dias ininterruptos), o parâmetro dos 90 dias, a ligação da prorrogação com a ocupação anterior e a marca de enquadramento que o Motor lê.

### 5.3 Desenho

Duas entidades: o parâmetro (`Cad_Locacao_Temporada_Regra`, uma linha, com vigência) e o fato (`Mov_Locacao_Temporada`). O **enquadramento** (`Enquadra_Hotelaria`) é calculado: dias não maiores que o máximo, imóvel residencial e locador do regime regular. O Motor lê a marca pelo critério novo `ocupacao_ininterrupta_ate_90_dias` e escolhe o cClassTrib da hotelaria; o ERP não escreve a redução. Sem a marca, vale o regime geral da locação.

**Contagem dos dias.** O texto não diz como se conta. A carga provisória usa `dias_corridos_inclusivos`: de 1º/01 a 31/03 são 90 dias; de 1º/01 a 1º/04, 91. A prorrogação sem interrupção soma: uma ocupação de 1º/01 a 20/02 (51 dias) prorrogada de 21/02 a 31/03 (39 dias) soma 90 e **enquadra**; a de 1º/01 a 1º/04 (91 dias) **não enquadra**. O contador decide a contagem (Q150-C9).

### 5.4 Entidade nova: `Cad_Locacao_Temporada_Regra`

O parâmetro do art. 410 e do art. 253 da LC: o máximo de dias, como contar e o que a locação de temporada segue. Uma linha; mudar o prazo ou o critério é versão nova.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Locacao_Temporada_Regra` | identificador | --- |
| `ID_Locacao_Temporada_Regra_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Locacao_Temporada_Regra_Versao). ID_Locacao_Temporada_Regra é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `Codigo_Regra` | código (até 30) --- identidade | `LOCACAO-TEMPORADA-RESIDENCIAL`. |
| `Dias_Maximo_Ocupacao` | número | 90 (art. 410: "período não superior a noventa dias ininterruptos"). |
| `Criterio_Contagem` | enumeração {dias_corridos_inclusivos, noites} | Provisório: `dias_corridos_inclusivos` (de 1º/01 a 31/03 são 90). O texto não diz como contar (Q150-C9). |
| `Equipara_Hotelaria` | booleano | Verdadeiro: a locação dentro do prazo segue as regras dos serviços de hotelaria (redução de 40%, crédito vedado ao adquirente), lidas pelo Motor. |
| `Conta_Nos_Limites_Pessoa_Fisica` | booleano | Verdadeiro: a locação de temporada entra na receita e na contagem de imóveis dos limites da pessoa física (LC, art. 253, § 2º, incluído pela LC 227). |
| `Fundamento_Legal` | texto | LC 253 e Decreto 410. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 5.5 Entidade nova: `Mov_Locacao_Temporada`

Uma ocupação de imóvel residencial por período curto (art. 410 do Decreto; art. 253 da LC): quem aluga, o imóvel, as datas, os dias de ocupação ininterrupta e o enquadramento nas regras de hotelaria. O dicionário só tinha a locação de longo prazo (`Mov_Locacao_Faturamento`, mensal), sem data de entrada e saída.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Locacao_Temporada` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) | O locador, emitente da nota. |
| `ID_Imovel` | referência (Cad_Imovel) | O imóvel; `Uso_Imovel` residencial (aviso se não for). |
| `ID_Participante_Locatario` | referência (Cad_Participante), opcional | O hóspede ou locatário, quando identificado. |
| `ID_Contrato` | referência (Cad_Gestao_Contrato), opcional | O contrato ou a reserva, quando existe no sistema. |
| `Data_Inicio` | data | O primeiro dia da ocupação. |
| `Data_Fim` | data | O último dia da ocupação. |
| `ID_Ocupacao_Anterior` | referência (Mov_Locacao_Temporada), opcional | A ocupação que esta prorroga sem interrupção, para somar os dias do art. 410 ("ininterruptos"). |
| `Dias_Ocupacao_Ininterrupta` | número | Calculado: os dias desta ocupação mais os das anteriores ligadas, pelo critério de contagem da regra vigente. |
| `ID_Locacao_Temporada_Regra` | referência (Cad_Locacao_Temporada_Regra) | A regra e a versão vigentes na data de início. |
| `Enquadra_Hotelaria` | booleano | Calculado: os dias não passam do máximo da regra, o imóvel é residencial e o locador é do regime regular. Lido pelo Motor (critério `ocupacao_ininterrupta_ate_90_dias`). |
| `Locador_Regime_Regular` | booleano, opcional | Pessoa jurídica: verdadeiro. Pessoa física: pelo resultado de `Mov_Locacao_Limite_Pf` (art. 382). Vazio enquanto não apurado: aviso. |
| `Valor_Total` | número | O valor cobrado pela ocupação. |
| `ID_Nota_Fiscal_Saida` | referência (Mov_Nota_Fiscal_Saida), opcional | A nota emitida. |
| `Status` | enumeração {prevista, em_curso, encerrada, cancelada} | --- |

### 5.6 Mudança em entidade existente

**`Mov_Locacao_Limite_Pf`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Receita_Locacao` | texto | Passa a dizer que inclui a locação de temporada (LC, art. 253, § 2º, e Decreto, art. 410, § 1º); sem campo novo. |

A locação de temporada entra na receita e na contagem de imóveis dos limites da pessoa física pela marca `Conta_Nos_Limites_Pessoa_Fisica` da regra; `Mov_Locacao_Limite_Pf` lê as ocupações encerradas do ano, sem campo novo.

## 6. Agência de turismo (LC, arts. 288 a 291; Decreto, arts. 417 a 420)

### 6.1 O que o texto pede

O serviço da agência é de dois tipos (Decreto, art. 417, § 1º): a **intermediação remunerada** entre prestadores e usuários (passagens, reservas, roteiros, ingressos, excursões, seguros de viagem; § 2º) e o **fornecimento direto** de serviços turísticos. Na intermediação a base é o valor da operação **menos** o que a agência repassa aos fornecedores intermediados; no fornecimento direto, é o valor da operação, sem dedução (art. 418, I e II). O valor da operação inclui o total cobrado do usuário, com a margem e outros acréscimos, e as comissões e incentivos pagos por terceiros (§ 1º). A dedução exige coincidência de valor com o documento do fornecedor, que referencia o da agência, e a conversão da moeda estrangeira pela taxa de fechamento do dia anterior (§ 2º). O adquirente toma crédito da intermediação (art. 419) e a agência toma crédito das aquisições, **menos** o que deduziu da base (art. 420).

### 6.2 O que o dicionário já tem e o que falta

`Mov_Agencia_Turismo_Repasse` já confere o repasse (valor, câmbio, referência do documento) e entrega o `Valor_Deduzido`. **Falta saber, no item da nota, se ele é intermediação ou fornecimento direto**, para que a dedução só valha na intermediação. A Q94-4 perguntou onde esse tipo fica; você respondeu "entra no cadastro" (D-N389) e a pergunta ficou em aberto só quanto a qual cadastro. A leitura que adoto: **no cadastro do produto ou serviço** (`Cad_Produto_Servico`), copiado para o item da nota na emissão e editável. Um pacote que mistura os dois tipos vira dois itens na nota, um de cada tipo (Q150-C10).

**Modelo de relação com a agência ou plataforma (Q148-15, D-N426).** O hotel, o parque ou o prestador se relaciona com cada agência ou plataforma de um de três modos, que você descreveu na Q148-11: **comissão** (o prestador emite a nota ao cliente e a agência emite ao prestador a nota de serviço de intermediação), **repasse ou revenda** (o prestador emite a nota contra a agência, que agrega o seu valor e emite ao consumidor) e **taxa de serviço própria** (receita da agência, sem dedução e sem relação com a nota do prestador). Só o repasse conversa com `Mov_Agencia_Turismo_Repasse`. O modelo é cadastro por participante, com vigência: `Cad_Participante_Modelo_Intermediacao` (seção 6.3), lendo o domínio aberto `modelo_intermediacao` com três valores.

### 6.3 Entidade nova: `Cad_Participante_Modelo_Intermediacao`

Como o prestador se relaciona com cada agência, plataforma ou revendedor que vende o seu serviço (comissão, repasse ou taxa de serviço própria). Resposta à Q148-15 (D-N426): é cadastro, com vigência, e o Motor lê o modelo para decidir quem emite a nota e se há dedução.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante_Modelo_Intermediacao` | identificador | --- |
| `ID_Participante_Modelo_Intermediacao_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Participante_Modelo_Intermediacao_Versao). ID_Participante_Modelo_Intermediacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | O prestador (o hotel, por exemplo). |
| `ID_Participante_Intermediario` | referência (Cad_Participante) --- identidade | A agência, a plataforma ou o revendedor. |
| `ID_Modelo_Intermediacao` | referência (Cad_Classe_Sistema, domínio = modelo_intermediacao) | `comissao`, `repasse_revenda` ou `taxa_servico_propria` (carga de 3 valores, seção 7.3). |
| `ID_Contrato` | referência (Cad_Gestao_Contrato), opcional | O contrato que sustenta o modelo, quando existe. |
| `Observacao` | texto, opcional | --- |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 6.4 Mudanças em entidades existentes (agência de turismo)

**`Cad_Produto_Servico`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Tipo_Servico_Agencia` | enumeração {intermediacao, fornecimento_direto}, opcional | Só nos serviços de agência de turismo. Resposta à Q94-4 (D-N389): o campo entra no cadastro, não no repasse. |

**`Mov_Nota_Fiscal_Saida_Item`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `Tipo_Servico_Agencia` | enumeração {intermediacao, fornecimento_direto}, opcional | Copiado do cadastro na emissão e editável: o serviço da agência de turismo (art. 417, § 1º). Decide a base: com a dedução do art. 418, I, ou sem dedução (art. 418, II). |

**Exemplo.** Pacote de R$ 10.000,00 com hospedagem repassada de R$ 6.000,00 e passagem aérea repassada de R$ 2.500,00, ambas conferidas em `Mov_Agencia_Turismo_Repasse`. Item `intermediacao`: base = 10.000,00 − 6.000,00 − 2.500,00 = **R$ 1.500,00**, e a agência não toma crédito dos R$ 8.500,00 deduzidos (art. 420). Se o mesmo valor fosse `fornecimento_direto` (a agência presta o serviço), a base seria **R$ 10.000,00**, sem dedução.

## 7. Motor de Regras e domínios

O Motor de Regras (`Cad_Motor_Regra`, `_Criterio` e `_Resultado`) decide o cClassTrib; os regimes deste documento só pedem **nove critérios novos** e **um tipo de resultado novo**. Nenhum código de classificação tributária é criado aqui: as regras são cadastro do usuário e do contador, com a carga provisória marcada e validada pelo contador (Fase 0, seção 9).

| Valor novo em `campo_criterio_regra` | O que lê |
|---|---|
| `cnae_do_emitente` | O CNAE do emitente na data da operação (art. 397, I: 5620-1/01). |
| `tipo_pessoa_do_destinatario` | Pessoa jurídica ou física (art. 397, I: alimentação a pessoa jurídica sob contrato). |
| `fornecimento_sob_contrato` | A marca `Indicador_Fornecimento_Sob_Contrato` da nota (art. 397, I). |
| `associado_da_cooperativa` | O participante consta em `Cad_Cooperativa_Associado` na data, com a cooperativa optante (art. 391, I e II). |
| `regime_especifico_do_emitente` | O emitente tem `Cad_Participante_Regime_Especifico` vigente (por exemplo, `sociedade_cooperativa`). |
| `regime_especifico_do_destinatario` | O destinatário tem regime específico vigente (por exemplo, o associado que compra da cooperativa). |
| `ocupacao_ininterrupta_ate_90_dias` | A marca `Enquadra_Hotelaria` da locação de temporada (art. 410). |
| `modelo_intermediacao_do_participante` | O modelo vigente em `Cad_Participante_Modelo_Intermediacao` (comissão, repasse ou taxa de serviço própria). |
| `tipo_servico_agencia` | O `Tipo_Servico_Agencia` do item (intermediação ou fornecimento direto; art. 417, § 1º). |

O resultado novo `componente_base_calculo` (em `Cad_Motor_Regra_Resultado.Tipo_Resultado`, seção 3.6) existe porque a gorjeta e o valor da plataforma não escolhem código de tributação: escolhem **o componente da base** a que pertencem. O `Valor` do resultado é o código do componente.

**Domínios novos em `Cad_Classe_Sistema`:** `modelo_intermediacao` (3 valores: `comissao`, `repasse_revenda`, `taxa_servico_propria`) e dois valores novos em `componente_base_calculo_ibs_cbs` (`gorjeta_bar_restaurante` e `intermediacao_plataforma_pedido`). O domínio `tipo_sociedade_cooperativa` já existe (documento da EFD-Contribuições).


## 8. O que entra no próximo "consolidar"

**5 entidades novas (71 campos)**, todas na Contabilidade & Fiscal.

| Entidade | Tipo | Campos | Vigência | Capítulo |
|---|---|---|---|---|
| `Mov_Gorjeta_Repasse_Periodo` | conferência mensal da gorjeta | 12 | não | 3 |
| `Mov_Cooperativa_Transferencia_Credito` | transferência de crédito do associado | 21 | não | 4 |
| `Mov_Locacao_Temporada` | ocupação por período | 15 | não | 5 |
| `Cad_Locacao_Temporada_Regra` | parâmetro (1 linha) | 13 | sim | 5 |
| `Cad_Participante_Modelo_Intermediacao` | cadastro por agência ou plataforma (carga vazia) | 10 | sim | 6 |

**11 entidades alteradas** (17 campos novos; as demais mudanças são valores de enumeração ou texto).

| Entidade | O que muda |
|---|---|
| `Cad_Regra_Base_Calculo_Cbs` | 5 colunas de limite (`Percentual_Limite_Exclusao`, `Base_Do_Limite`, `Rateia_Pela_Proporcao_Do_Regime`, `Excesso_Sobre_Limite`, `Exige_Repasse_Aos_Empregados`); 2 linhas de carga |
| `Mov_Apuracao_Tributo_Item_Base_Especial` | `Valor_Informado`, `Valor_Limite`, `Situacao_Limite` |
| `Cad_Motor_Regra_Resultado` | `Tipo_Resultado` + `componente_base_calculo` |
| `Mov_Nota_Fiscal_Saida` | `Indicador_Fornecimento_Sob_Contrato` |
| `Mov_Nota_Fiscal_Saida_Item` | `Tipo_Servico_Agencia` |
| `Cad_Produto_Servico` | `Tipo_Servico_Agencia` |
| `Cad_Participante_Regime_Especifico` | `ID_Tipo_Cooperativa` |
| `Cad_Cooperativa_Associado` | `Sujeito_Regime_Regular_Cbs` |
| `Mov_Cooperativa_Listagem_Envio` | `Tipo_Envio`, `Tipo_Opcao`, `Data_Inicio_Efeito` |
| `Mov_Credito_Fiscal_Aplicacao` | `ID_Transferencia_Credito`; `Forma_Utilizacao` + `transferencia_cooperativa` |
| `Mov_Locacao_Limite_Pf` | só o texto de `Receita_Locacao` |

**Domínios e valores novos.**

| Onde | O que entra |
|---|---|
| `Cad_Classe_Sistema.Dominio` | `modelo_intermediacao` (3 valores: comissao, repasse_revenda, taxa_servico_propria) |
| `componente_base_calculo_ibs_cbs` | 2 valores: `gorjeta_bar_restaurante` e `intermediacao_plataforma_pedido` |
| `campo_criterio_regra` | 9 valores: `cnae_do_emitente`, `tipo_pessoa_do_destinatario`, `fornecimento_sob_contrato`, `associado_da_cooperativa`, `regime_especifico_do_emitente`, `regime_especifico_do_destinatario`, `ocupacao_ininterrupta_ate_90_dias`, `modelo_intermediacao_do_participante`, `tipo_servico_agencia` |

**Cargas provisórias** (todas com `Situacao_Dado = provisorio` até o contador validar; seção 11, Anexo A):

| Carga | Linhas | Observação |
|---|---|---|
| `Cad_Regra_Base_Calculo_Cbs` | 2 novas | Gorjeta (exclui, teto de 15%, rateio pelo § 3º, `todo_valor_integra`, exige repasse e segregação) e valor de plataforma (exclui, sem teto, exige segregação). `Origem_Regra`: `lei` no teto e nas exclusões; `decreto` na segregação e no rateio |
| `Cad_Locacao_Temporada_Regra` | 1 | `LOCACAO-TEMPORADA-RESIDENCIAL`, 90 dias, `dias_corridos_inclusivos`, equipara à hotelaria e conta nos limites da pessoa física |
| `Cad_Classe_Sistema` (`modelo_intermediacao`) | 3 | comissão, repasse ou revenda, taxa de serviço própria |
| `Cad_Classe_Sistema` (`componente_base_calculo_ibs_cbs`) | 2 | gorjeta e valor de plataforma |
| `Cad_Classe_Sistema` (`campo_criterio_regra`) | 9 | Os critérios da seção 7 |
| `Cad_Participante_Modelo_Intermediacao` | 0 | Cadastro do usuário, por agência ou plataforma |

**Textos que a consolidação corrige:** `Mov_Locacao_Limite_Pf.Receita_Locacao` passa a dizer que inclui a locação de temporada (LC, art. 253, § 2º; Decreto, art. 410, § 1º). **Nada deste documento mexe** no TEF, na hotelaria já consolidada (revisão 27) nem em `Cad_Aliquota_Combustivel` (Q150-11).

## 9. Perguntas

### 9.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q150-1** | Bares e restaurantes: cinco colunas de limite em `Cad_Regra_Base_Calculo_Cbs`, três em `Mov_Apuracao_Tributo_Item_Base_Especial`, dois componentes novos e o resultado `componente_base_calculo` no Motor? | Sim |
| **Q150-2** | `Mov_Gorjeta_Repasse_Periodo` como conferência mensal por estabelecimento, que avisa e não bloqueia, com a origem `folha` só quando a Folha tiver rubrica de gorjeta? | Sim |
| **Q150-3** | Fornecimento a pessoa jurídica sob contrato (art. 397, I): `Indicador_Fornecimento_Sob_Contrato` na nota e os critérios `cnae_do_emitente`, `tipo_pessoa_do_destinatario` e `fornecimento_sob_contrato` no Motor? | Sim |
| **Q150-4** | Cooperativa: `Mov_Cooperativa_Transferencia_Credito` com os dois limites, o rateio entre cooperativas e a nota do art. 395, mais `transferencia_cooperativa` e `ID_Transferencia_Credito` no uso do crédito? | Sim |
| **Q150-5** | Cooperativa, cadastro: `ID_Tipo_Cooperativa` no regime específico, `Sujeito_Regime_Regular_Cbs` no associado sem cadastro e `Tipo_Envio`, `Tipo_Opcao` e `Data_Inicio_Efeito` na listagem? | Sim |
| **Q150-6** | Locação por temporada: `Cad_Locacao_Temporada_Regra` (90 dias, parâmetro com vigência) e `Mov_Locacao_Temporada`, e o texto de `Mov_Locacao_Limite_Pf` passa a dizer que a temporada entra nos limites da pessoa física? | Sim |
| **Q150-7** | Q94-4: o `Tipo_Servico_Agencia` fica no **cadastro do produto ou serviço**, copiado para o item da nota na emissão e editável? | Sim |
| **Q150-8** | Q148-15: o modelo de relação com a agência ou plataforma é `Cad_Participante_Modelo_Intermediacao` (por participante, com vigência) mais o domínio `modelo_intermediacao` de três valores? | Sim |
| **Q150-9** | Motor: os nove critérios novos da seção 7 e nenhum código de classificação tributária criado neste documento? | Sim |
| **Q150-10** | A leitura provisória da gorjeta (teto de 15% sobre o total de alimentação e bebidas do documento, parcela pelo § 3º, todo o valor integra se passa do teto) vai como carga provisória até o contador responder? | Sim |
| **Q150-11** | `Cad_Aliquota_Combustivel` (Q140-7) não pertence ao B5 de regimes setoriais (é monofásico); sai da espera do B5 e vira desenho próprio, quando você quiser, na fila? | Sim |
| **Q150-12** | Aplico tudo no próximo "consolidar", junto com o documento 157? | Sim |

### 9.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q150-C1** | Teto de 15% da gorjeta (LC, art. 274, parágrafo único, I, b; Decreto, art. 399, § 1º, I, b): (a) sobre quê se mede (o total do fornecimento de alimentação e bebidas do documento, só o do regime ou o valor total da operação com a gorjeta)? (b) passando do teto, **toda** a gorjeta integra a base ou só o excesso? | (a) total de alimentação e bebidas do documento; (b) todo o valor integra |
| **Q150-C2** | "Valores da gorjeta retidos pelo empregador em virtude de determinação legal" (art. 399, § 1º, I, a): qual norma fixa a retenção e como se comprova? | `Valor_Retido_Por_Lei` informado, sem norma na carga |
| **Q150-C3** | Rateio do § 3º: o percentual se calcula com o **valor total da operação com a gorjeta** no denominador? E a parcela da gorjeta do regime sai da base inteira ou só até o teto? | Denominador com a gorjeta; parcela inteira se dentro do teto |
| **Q150-C4** | A exclusão vale também para a gorjeta de **bebida** do regime, ou só para a de alimentação (a lei diz "gorjeta incidente no fornecimento de alimentação")? | Gorjeta de qualquer item do regime |
| **Q150-C5** | Valores da plataforma (art. 399, § 1º, II): é o que a plataforma retém do restaurante (taxa de entrega e de intermediação)? Quem os segrega no documento do restaurante e como o restaurante os conhece? | Item próprio do documento, informado pelo usuário |
| **Q150-C6** | "Sob contrato, ainda que não formalizado" (art. 397, I): que prova basta (fornecimento recorrente, pedido corporativo, convênio de vale-refeição)? E a pessoa jurídica que come uma vez no restaurante sem contrato fica no regime? | Marca informada pelo usuário; sem contrato, regime específico |
| **Q150-C7** | Cooperativa: (a) a restrição do art. 272, parágrafo único, da LC (só os bens e serviços usados na produção do que o associado fornece à cooperativa) vale além dos limites do art. 394 do Decreto? Como se separa esse crédito? (b) créditos de períodos anteriores e o saldo credor acumulado entram nos limites? (c) o crédito do ativo é a depreciação do mês pelas taxas do Anexo I? | (a) só os limites do Decreto; (b) só os do período; (c) taxa do Anexo I dividida por 12 |
| **Q150-C8** | Transferência de crédito da cooperativa: o valor transferido reduz o saldo credor que o associado leva ao período seguinte? A nota do art. 395 tem a mesma alíquota da operação ou outra? | Reduz o saldo; débito pelo valor transferido |
| **Q150-C9** | Locação por temporada: (a) como se contam os 90 dias (dias corridos inclusivos ou noites)? (b) novo contrato com o mesmo locatário logo depois do primeiro soma os dias? (c) pessoa física que ultrapassa o limite do art. 382 no meio do ano: as ocupações anteriores mudam? | (a) dias corridos inclusivos; (b) soma só se declarado como prorrogação; (c) vale a situação na data de início |
| **Q150-C10** | Agência de turismo: pacote com serviços de intermediação e de fornecimento direto na mesma venda: dois itens, um de cada tipo, com a margem de agregação distribuída? Como a margem entra na dedução? | Dois itens; margem no item de intermediação |

### 9.3 Para a equipe

| Nº | Pergunta |
|---|---|
| **Q150-E1** | A Folha terá rubrica de gorjeta repassada ao empregado, para a origem `folha` da conferência (`Mov_Gorjeta_Repasse_Periodo`)? Até lá o repasse é informado. |
| **Q150-E2** | O PDV de bares e restaurantes consegue lançar gorjeta e valor de plataforma como itens próprios da nota (a segregação do art. 399, § 2º)? |
| **Q150-E3** | Há sistema de reservas ou de hospedagem que entregue início e fim da ocupação à locação por temporada, ou o cadastro será feito no ERP? |
| **Q150-E4** | O total de fornecimentos do associado à cooperativa sai da apuração por cClassTrib da nota; confirmar que as notas à cooperativa carregam o cClassTrib da redução do art. 391, I. |
| **Q150-E5** | A conferência da transferência de crédito lê o saldo credor da conta `saldo_credor_periodo_seguinte` do espelho da apuração (`Mov_Cbs_Apuracao_Espelho_Conta`) e a situação `concluida` do período: confirmar que essa conta é o saldo credor do art. 44 e que ela fica disponível quando o período conclui. |
| **Q150-E6** | Agência de turismo (Decreto, art. 420): o cálculo do crédito da agência já deixa de fora o valor que ela deduziu da base (`Valor_Deduzido` em `Mov_Agencia_Turismo_Repasse`), ou precisa de regra? |

## 10. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **Não crio código de classificação tributária.** O cClassTrib da cooperativa (200054, IT 2025.002) e os da hotelaria e de bares e restaurantes são cadastro do Motor, validado pelo contador.
3. **Os documentos do restaurante, da cooperativa e da agência continuam sendo emitidos pelo mesmo modelo de nota de saída.** Não há documento fiscal novo.
4. **Os valores de gorjeta, plataforma e repasse são informados.** O ERP de vendas não os deriva; a conferência avisa.
5. **O produtor rural e o limite dele** (B5-rural, documento 116) **ficam fora**: dependem do B2 e de documento próprio.
6. **Q140-7 (`Cad_Aliquota_Combustivel`)** continua pendente (Q150-11).
7. **As leituras minhas** (teto da gorjeta, rateio do § 3º, contagem dos 90 dias, local do tipo de serviço da agência) estão marcadas e vão ao contador; nenhuma vira regra no código.


## Anexo A. Carga provisória (todas com `Situacao_Dado = provisorio`)

### A.1 `Cad_Regra_Base_Calculo_Cbs`: 2 linhas novas

| Campo | Gorjeta | Valor da plataforma |
|---|---|---|
| `ID_Componente_Base` | `gorjeta_bar_restaurante` | `intermediacao_plataforma_pedido` |
| `Efeito_Na_Base` | `exclui` | `exclui` |
| `Percentual_Limite_Exclusao` | 15 | vazio |
| `Base_Do_Limite` | `total_alimentacao_e_bebidas` | vazio |
| `Rateia_Pela_Proporcao_Do_Regime` | verdadeiro | verdadeiro |
| `Excesso_Sobre_Limite` | `todo_valor_integra` | vazio |
| `Exige_Repasse_Aos_Empregados` | verdadeiro | falso |
| `Exige_Constar_No_Documento_Fiscal` | verdadeiro (art. 399, § 2º) | verdadeiro (art. 399, § 2º) |
| `Exige_Sem_Evento_Posterior` | falso | falso |
| `Aplica_Ibs` / `Aplica_Cbs` | verdadeiro / verdadeiro (LC, art. 274: "IBS e CBS") | verdadeiro / verdadeiro |
| `Origem_Regra` | `lei` (exclusão e teto); `decreto` na segregação e no rateio | `lei` (exclusão); `decreto` na segregação |
| `Fundamento_Legal` | LC, art. 274, parágrafo único, I; Decreto, art. 399, § 1º, I, e §§ 2º a 4º | LC, art. 274, parágrafo único, II; Decreto, art. 399, § 1º, II |
| `Vigencia_Inicio` / `Vigencia_Fim` | 01/01/2027 / 31/12/9999 (Q150-C1: o contador confirma o início) | idem |

### A.2 `Cad_Locacao_Temporada_Regra`: 1 linha

`Codigo_Regra` `LOCACAO-TEMPORADA-RESIDENCIAL`; `Dias_Maximo_Ocupacao` 90; `Criterio_Contagem` `dias_corridos_inclusivos`; `Equipara_Hotelaria` verdadeiro; `Conta_Nos_Limites_Pessoa_Fisica` verdadeiro; `Fundamento_Legal` "LC, art. 253 (com os §§ 1º e 2º da LC 227); Decreto, art. 410"; vigência 01/01/2027 a 31/12/9999.

### A.3 `Cad_Classe_Sistema`

`modelo_intermediacao`: `comissao` (Comissão), `repasse_revenda` (Repasse ou revenda), `taxa_servico_propria` (Taxa de serviço própria). `componente_base_calculo_ibs_cbs`: `gorjeta_bar_restaurante`, `intermediacao_plataforma_pedido`. `campo_criterio_regra`: os nove da seção 7.

## Anexo B. Cobertura dispositivo por dispositivo

| Dispositivo | Assunto | Onde está |
|---|---|---|
| LC, arts. 271 e Decreto, art. 391 | Opção e alíquota zero da cooperativa | `Cad_Participante_Regime_Especifico` (+ `ID_Tipo_Cooperativa`); cClassTrib pelo Motor (critérios `associado_da_cooperativa` e `regime_especifico_*`) |
| Decreto, art. 392 | Operações fora do regime | Motor (critérios acima); associado fora do regime regular: `Sujeito_Regime_Regular_Cbs` |
| Decreto, art. 393 | Opção, prazo, listagem | `Mov_Cooperativa_Listagem_Envio` (+ `Tipo_Envio`, `Tipo_Opcao`, `Data_Inicio_Efeito`) e `Cad_Cooperativa_Associado` |
| LC, art. 272 e Decreto, art. 394 | Transferência de crédito | `Mov_Cooperativa_Transferencia_Credito` (os §§ 1º a 3º); a restrição do parágrafo único da LC espera o contador (Q150-C7) |
| Decreto, art. 395 | Nota da transferência | `ID_Nota_Fiscal_Saida` da transferência; expressão na descrição da operação (texto do documento fiscal) |
| LC, art. 273 e Decreto, arts. 396 e 397 | Escopo e exclusões do regime | Motor (NBS, CNAE do emitente, destinatário, marca de contrato) |
| Decreto, art. 398 | Segregação | Já existe: o item sem regra cai no regime geral com aviso (D-N427) |
| LC, art. 274 e Decreto, art. 399 | Base, gorjeta, plataforma | Regra da base especial e linhas por item (capítulo 3); `Mov_Gorjeta_Repasse_Periodo` |
| LC, art. 275 e Decreto, art. 400 | Redução de 40% | `Cad_Cclasstrib` (percentual), escolhido pelo Motor |
| LC, art. 276 e Decreto, art. 401 | Crédito vedado ao adquirente | `Credito_Vedado_Adquirente` (revisão 27) |
| LC, art. 253 e Decreto, art. 410 | Locação por até 90 dias | `Cad_Locacao_Temporada_Regra`, `Mov_Locacao_Temporada`, critério do Motor |
| LC, arts. 288 e Decreto, art. 417 | Agência: tipos de serviço | `Tipo_Servico_Agencia` no produto e no item |
| LC, art. 289 e Decreto, art. 418 | Base e dedução | `Mov_Agencia_Turismo_Repasse` (já existe) e o tipo do item |
| LC, art. 290 e Decreto, art. 419 | Crédito do adquirente | Sem campo novo: o adquirente toma o crédito da intermediação; o cClassTrib e `Credito_Vedado_Adquirente` vêm do Motor |
| LC, art. 291 e Decreto, art. 420 | Crédito da agência, menos o deduzido | Sem campo novo neste documento; **não verifiquei** se o cálculo do crédito da agência já exclui `Mov_Agencia_Turismo_Repasse.Valor_Deduzido`: pergunta à equipe (Q150-E6) |
| Q148-15 e D-N424 | Modelo comissão, repasse ou taxa | `Cad_Participante_Modelo_Intermediacao` |

# Origem: documento 153

*Título original, texto inteiro e sem alteração (os títulos descem um nível). O «# Sumário» vazio do início (resto da conversão do Word) foi retirado. Data da origem (linha de autoria): 29 de outubro de 2026.*

## Adiantamento de clientes: local, IBS e CBS no recebimento e abatimento na aplicação — Documento 153

> **Versão 7 (29/10/2026).** Li o resto da **cartilha do CG-IBS** (páginas 29 a 42: eventos 4.9 a 4.12 e cenários 1 a 4) e você respondeu à **Q153-15** (“Sim, registrar a regra (Recomendado)”): o **abatimento do adiantamento vale na competência do débito da nota de fornecimento** (data prevista de entrega, depois data de saída, depois data de emissão; cartilha, item 1.1), e não no “mês da emissão”. É **texto de regra, sem campo novo**. Também entrou o **código do evento 4.4: 112140** (planilha do documento 34). Nada mais nessas páginas muda o desenho do adiantamento.
>
> **Versão 6 (29/10/2026).** Você mandou a **Cartilha do IBS (volume 1, CG-IBS)**, o **Ato Técnico Conjunto RFB/CGIBS nº 8/2026**, o **Manual da Plataforma da CBS (maio de 2026)** e o artigo da **SEFIN-RO** sobre o pagamento antecipado, e respondeu às Q153-11 a Q153-14 (todas com a recomendação): (1) o **documento de ajuste** da devolução do adiantamento sem uso passa a ter nome para a NF-e: o evento “não ocorrência de fornecimento com pagamento antecipado” (cartilha, item 4.4); (2) **sem item identificado**, o ERP avisa e não gera a nota de débito 06 (Cenário 6 da cartilha); (3) a **base** do IBS e da CBS no recebimento entra como parâmetro provisório: valor recebido sem o tributo; (4) o **rascunho da nota de débito 06** liga por parâmetro, sem esperar o contador. A nota de débito 06 deixou de ser achado de fonte secundária: está na cartilha, no manual da Receita e no artigo da SEFIN-RO. Entra **+1 campo** em `Mov_Credito_Ajuste_Documento` (`ID_Dfe_Evento`, leitura minha). O resto mudou nas seções 3.2, 3.3, 3.6, 4.1, 4.2, 4.4, 4.5, 6, 7 e 8. Este documento **continua sem pergunta aberta para você**.
>
> **Versão 5 (29/10/2026).** Você aprovou a Q153-9 (“ok”: o ajuste pendente, `Mov_Credito_Ajuste_Documento`) e respondeu “Sim” à Q153-10 (a nota de débito do recebimento, com a minha leitura de que o rascunho automático depende da confirmação do contador, Q153-C6). Entra **+1 campo** em `Mov_Credito_Destino_Item` (`ID_Nota_Debito_Antecipacao`). Este documento **não tem mais pergunta aberta para você**.
>
> **Versão 4 (29/10/2026).** Você respondeu à Q153-8: (a) “Correto” (o contas a pagar do caso 2 leva só a parte de banco ou caixa) e (b) o adiantamento sem uso que o cliente quer de volta **gera o contas a pagar** e também **uma nota de ajuste de IBS e CBS**, “pois neste caso tem que entrar com um documento de ajuste, hoje ainda não definido”. A seção 3.6 foi atualizada, entra a entidade proposta `Mov_Credito_Ajuste_Documento` (seção 4.5), e sobram duas perguntas (Q153-9 e Q153-10).
>
> **Versão 3 (29/10/2026).** Você respondeu à Q153-6 (“Gera automaticamente, pelo valor recebido da empresa”) e à Q153-7 e **separou dois casos** que a versão 2 misturava: (1) o título baixado **contra o adiantamento**, em que o cancelamento da nota devolve o valor ao **saldo do adiantamento, sem contas a pagar**; (2) o título **recebido em banco ou caixa**, em que o cancelamento gera um **contas a pagar pelo montante recebido**. A seção 3.6 foi reescrita, a origem do título mudou de nome (`devolucao_nota_cancelada`) e sobra uma confirmação (Q153-8).
>
> **Versão 2 (29/10/2026).** Você respondeu às Q153-1 a Q153-5: **sim** às quatro primeiras (as três entidades, o imposto na apuração por item e o local pendente com sugestão) e, na Q153-5, descreveu como a devolução é feita hoje (nota cancelada e contas a pagar para devolver o dinheiro; sem pagamento, só estorno). A seção 3.6 foi reescrita e a seção 6 traz as respostas e uma confirmação (Q153-6).
>
> **Estado.** O desenho aprovado nas Q153-1 a Q153-4 **entrou no dicionário na revisão 28** (documento 154: 995 entidades e 10.844 campos). O que muda nesta versão (a seção 3.6 e o valor `devolucao_nota_cancelada`) **não foi aplicado** e entra na **revisão 29**, depois da Q153-8 e de você mandar “consolidar”. As leituras de norma são minhas e não foram conferidas com o texto oficial nem com o contador (seção 8). As Q153-11 a Q153-14 (versão 6) **não foram aplicadas** e entram na **revisão 29**.

*Fontes: suas respostas Q127-6, Q128-6 e Q152-3 (documentos 128 e 152; D-N435 e D-N436); o documento 127 (IRPJ e CSLL por caixa); os documentos 146 a 149 (o adiantamento no TEF da SAF, D-N428 e D-N430); o dicionário na revisão 27 (*`Mov_Credito`*,* `Mov_Credito_Aplicacao`*,* `Mov_Apuracao_Tributo_Item`*,* `Cad_Local_Operacao`*,* `Mov_Pedido_Venda_Item`*,* `Cad_Gestao_Contrato_Item`*,* `Cad_Aliquota`*); na versão 6, a Cartilha do IBS vol. 1 (CG-IBS, v1.00, itens 1.3, 2.6 e 4.4 e cenários 5 e 6), o Ato Técnico Conjunto RFB/CGIBS nº 8/2026, o Manual da Plataforma da CBS (maio de 2026, seção Apuração Assistida) e o artigo “Como a CBS/IBS mudam a sistemática do recolhimento antecipado de tributos” (SEFIN-RO, atualizado em 10/09/2026).*

Mlegate · Alberto Beyeler · 29 de outubro de 2026

## 1. Resumo

- **Regra decidida por você.** O adiantamento de clientes é tributado por **IBS e CBS no recebimento**, com a alíquota do **local da operação** (para o serviço, onde ele é executado). O **PIS e a Cofins**, no regime de caixa, **não** são tributados no recebimento: nascem na **emissão da nota**. O **IRPJ e a CSLL** do presumido por caixa nascem na **aplicação** do adiantamento contra a nota (Q127-6).
- **O que falta no dicionário.** O adiantamento (`Mov_Credito`, tipo receber) **não tem imposto, não tem local e não sabe a que item pertence**. Hoje ele só abate o saldo de um título (`Mov_Credito_Aplicacao`). O IBS e a CBS do recebimento não têm onde nascer, e o que foi pago no recebimento não tem como ser descontado quando a nota é emitida (o risco é pagar duas vezes o mesmo tributo).
- **Proposta (3 entidades novas e 32 campos novos, mais um valor novo em um domínio existente).** (1) `Mov_Credito_Destino_Item`: **para que item** do pedido ou do contrato o adiantamento foi dado, com o **local copiado** na data do recebimento. (2) `Cad_Adiantamento_Regra_Tributacao`: um **parâmetro com vigência** que diz, por tributo e regime, **quando** o adiantamento é tributado (recebimento, aplicação ou emissão da nota). (3) `Mov_Credito_Aplicacao_Tributo`: o **abatimento** do tributo já pago no recebimento quando o adiantamento é aplicado contra a nota. O imposto do adiantamento **não ganha entidade própria**: nasce em `Mov_Apuracao_Tributo_Item` com o valor novo `adiantamento_cliente` em `Origem_Tipo`, o mesmo padrão que o documento 44 usou para a baixa de título a receber.
- **Sem valor padrão.** Sem local, o recebimento é registrado normalmente e o imposto fica **pendente de decisão**, com aviso; o ERP **sugere** o endereço do cliente e o usuário confirma. Sem linha de parâmetro para o tributo e o regime, o ERP **avisa e não presume** (nem zero, nem “no recebimento”).
- **Custo.** **+3 entidades e +32 campos.** Sobre a revisão 28 prevista só com o documento 152 (992 entidades e 10.811 campos), ficaria em **995 entidades e 10.843 campos**; com as Q152-1 e Q152-2, em **996 e 10.855**.
- **Perguntas.** Você aprovou o desenho (Q153-1 a Q153-4) e descreveu a devolução (Q153-5); você separou os dois casos da devolução (Q153-6 e Q153-7); fica **uma confirmação** (Q153-8) e sete perguntas para o contador (seção 7). A **Q128-7** você respondeu (D-N437): vale o documento fiscal, e a seção 3.7 diz como isso entra no desenho. Na versão 6, as fontes oficiais fecharam o documento de ajuste da NF-e (evento 4.4), a nota de débito 06 e a base do recebimento (Q153-11 a Q153-14; seção 6).

## 2. O que o dicionário já tem

| Peça                          | Onde está                                                                                                                                                                                                                 | O que falta para o adiantamento                                                       |
|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| O adiantamento                | `Mov_Credito` (`Tipo` = receber, `Origem_Tipo` = adiantamento_financeiro): valor, moeda, taxa, conta de banco, data, lote contábil                                                                                        | Imposto, local e item de destino. Hoje tem 17 campos e nenhum fala de tributo         |
| A aplicação                   | `Mov_Credito_Aplicacao`: crédito, título liquidado, `Data_Aplicacao`, `Valor_Aplicado`, moeda de paridade                                                                                                                 | O que da aplicação já foi tributado no recebimento                                    |
| O local                       | `Cad_Local_Operacao`; `Mov_Pedido_Venda_Item.ID_Local_Operacao` (ou `ID_Endereco_Contratante`, com `Local_Na_Contratante`); `Cad_Indicador_Operacao.ID_Criterio_Local_Operacao` (a regra do local por código de operação) | O adiantamento não aponta para o item, então não herda o local                        |
| A alíquota por local          | `Cad_Aliquota` (IBS por UF e município, com vigência; linhas de teste de 2026 marcadas) e o Motor de Regras (enquadramento, CST e cClassTrib)                                                                             | Nada: o Motor e `Cad_Aliquota` servem, **desde que** recebam o item, o local e a data |
| O imposto por item            | `Mov_Apuracao_Tributo_Item` (base, alíquota, valor, CST, cClassTrib, calendário de transição); `Origem_Tipo` já tem `baixa_titulo_receber`, `evento_conta_financeira` e `operacao_fiscal_diversa`                         | Um valor de `Origem_Tipo` para o adiantamento                                         |
| O mesmo assunto no TEF da SAF | `Cad_Regime_Tef_Parametro.Incide_Adiantamento_Recebido` (federal na aplicação; CBS e IBS no recebimento; cada tributo conta uma vez, Q149-14)                                                                             | O regime geral não tem o equivalente; o TEF já tem                                    |

## 3. Desenho

### 3.1 Para que item foi o adiantamento

O adiantamento pode ser dado para **um item do pedido de venda** (`Mov_Pedido_Venda_Item`) ou para **um item do contrato** (`Cad_Gestao_Contrato_Item`), e um mesmo adiantamento pode cobrir **mais de um item**, cada um com um local diferente (uma reforma em Osasco e outra em Barueri). Por isso a ligação é uma **linha por item**, não um campo no `Mov_Credito`.

`Mov_Credito_Destino_Item` guarda: o crédito, o tipo e o item de destino, o **valor alocado**, e o **local copiado** na data da alocação (`ID_Local_Operacao` ou `ID_Endereco_Contratante`, o mesmo par que o item usa). A cópia é necessária porque o local do item pode ser mudado depois e **o imposto do recebimento foi calculado com o local daquela data** (mesma fidelidade que o dicionário já pede ao valor).

- A soma dos valores alocados não passa do valor do crédito. A **parte não alocada** é derivada (não é guardada) e gera aviso: sem item, sem local, sem imposto calculado.
- A alocação pode ser **feita a qualquer momento até a aplicação** (por exemplo, o cliente paga um sinal antes do pedido existir). Mudar a alocação **desfaz** a linha (`Status` = desfeita, com motivo) e cria outra; o imposto da linha desfeita é estornado e o da nova é calculado (seção 3.3).
- Só vale para `Mov_Credito` de `Tipo` = receber e `Origem_Tipo` = adiantamento_financeiro. O crédito não financeiro (bonificação, cashback) não passa por aqui.

### 3.2 Quando cada tributo incide: um parâmetro com vigência

A regra tem três respostas suas e uma do TEF. Em vez de escrevê-las em código, entram em `Cad_Adiantamento_Regra_Tributacao`, **por tributo e por regime de apuração**, com vigência, fundamento legal e `Situacao_Dado`:

| Tributo | Regime   | Momento             | Origem                                                                                                                                | Carga proposta |
|---------|----------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------|----------------|
| CBS     | qualquer | **recebimento**     | Sua resposta (D-N436); art. 10, § 4º, da LC 214: o pagamento antecipado é fato gerador (cartilha, manual da CBS e artigo da SEFIN-RO) | provisória     |
| IBS     | qualquer | **recebimento**     | Idem                                                                                                                                  | provisória     |
| PIS     | caixa    | **emissão da nota** | Sua resposta (D-N435)                                                                                                                 | provisória     |
| Cofins  | caixa    | **emissão da nota** | Idem                                                                                                                                  | provisória     |
| IRPJ    | caixa    | **aplicação**       | Sua resposta (Q127-6)                                                                                                                 | provisória     |
| CSLL    | caixa    | **aplicação**       | Idem                                                                                                                                  | provisória     |

Para o regime de **competência** do PIS, da Cofins, do IRPJ e da CSLL **não há linha**, de propósito: você respondeu só o caixa, e o ERP **não presume** nada para a competência (aviso, sem bloquear). É pergunta do contador (Q153-C4).

- O campo `Base_Calculo` (só para CBS e IBS) diz se a base do recebimento é o **valor recebido cheio** ou o valor **sem o tributo**. Pela Q153-13 a carga passa a `valor_recebido_sem_tributo`: base = valor recebido ÷ (1 + soma das alíquotas do item), como nos exemplos da cartilha (100,00 recebidos a 25% viram item de 80,00 e imposto de 20,00; no Cenário 5, 1.000,00 ÷ 1,14 = 877,19). **Leitura minha:** o exemplo do Cenário 5 só mostra o IBS (a CBS aparece como reticências), então incluir a CBS no divisor **não está provado**; o contador valida (Q153-C1). A alíquota é a **vigente na data de cada pagamento** (artigo da SEFIN-RO; a cartilha diz “a mesma alíquota do que será fornecido”). A linha segue `provisorio`, e **só a base deixa de ficar pendente**: local, item e alíquota continuam podendo deixar o imposto pendente (3.3).
- O parâmetro **não troca** o `Incide_Adiantamento_Recebido` do TEF da SAF, que já está aprovado (D-N428 e D-N430). Os dois convivem: o TEF lê o dele; o regime geral lê o novo (Q153-2).
- Se a lei mudar o momento, é **versão nova** da linha, sem mudar estrutura.

### 3.3 O imposto do recebimento: em `Mov_Apuracao_Tributo_Item`

No recebimento, para cada linha de `Mov_Credito_Destino_Item`, o ERP cria **uma linha de** `Mov_Apuracao_Tributo_Item` **por tributo** (CBS, IBS estadual e IBS municipal) com `Origem_Tipo` = `adiantamento_cliente` (valor novo) e `ID_Item_Origem` apontando para a linha de destino. Ela leva a **base**, a **alíquota do local** (por `Cad_Aliquota`, na data do recebimento, com as linhas de teste de 2026 como hoje), o CST e o cClassTrib que o Motor de Regras dá ao item de destino, o calendário de transição e o valor. **Não há campo novo** em `Mov_Apuracao_Tributo_Item`: o domínio ganha um valor.

- **Data do fato.** `Mov_Credito.Data_Credito` (a data do recebimento). A linha entra na **apuração de IBS e CBS do mês do recebimento**.
- **Moeda estrangeira.** A base é o valor **em reais** (`Valor_Pago_Reais`, a mesma do Y520); o adiantamento em moeda já guarda a taxa.
- **Pendências, sem bloquear.** A linha nasce `pendente_decisao` (e o mês não confirma) quando falta o **local**, o **item** ou a **alíquota do ano**. O recebimento do dinheiro **nunca** é bloqueado. **Sem item**, o ERP também **não gera o rascunho da nota de débito 06** (Cenário 6 da cartilha: se não há como identificar o que será entregue, a nota de antecipação não deve ser emitida): avisa, sem bloquear, e o imposto fica pendente até o item ser alocado (Q153-12; o que fazer quando o item chega depois do recebimento é do contador, Q153-C9).
- **Sem local: o ERP sugere, o usuário confirma.** A sugestão é o **endereço do cliente**; sem confirmação, a linha continua pendente. Mesmo critério da Q127-4: o ERP indica, o usuário decide (Q153-4).
- **Empresa sujeita ao TEF da SAF** (`Sujeita_Tef_Saf` verdadeiro): o IBS e a CBS do adiantamento entram na **apuração do TEF** (documento 149), não na apuração regular. Este documento só **fornece o item e o local** (leitura minha; o contador confirma, Q153-C6).

### 3.4 A aplicação e o abatimento (cada tributo conta uma vez)

Quando o adiantamento é aplicado contra o título de uma nota (`Mov_Credito_Aplicacao`), o IBS e a CBS **da nota inteira** são calculados normalmente nos itens da nota (`nota_fiscal_saida`). O que foi pago no recebimento **não pode ser pago de novo**. `Mov_Credito_Aplicacao_Tributo` guarda, por tributo, **quanto do imposto do recebimento foi abatido**: aponta para a linha do recebimento, para a linha do item da nota, o valor abatido e a **competência do abatimento**. O saldo de cada linha do recebimento (valor do imposto menos abatimentos) é **derivado**.

**Exemplo** (valores inventados, **não** são as alíquotas oficiais): adiantamento de R\$ 100.000,00 recebido em março para um serviço executado em Osasco; CBS de 10% e IBS de 20% (base: valor recebido cheio). No recebimento nascem R\$ 10.000,00 de CBS e R\$ 20.000,00 de IBS. Em junho emite-se a nota de R\$ 200.000,00: o imposto da nota é de R\$ 60.000,00 (R\$ 20.000,00 de CBS e R\$ 40.000,00 de IBS). A aplicação de R\$ 100.000,00 abate R\$ 30.000,00; ficam R\$ 30.000,00 a pagar em junho. O PIS e a Cofins (caixa) incidem na **emissão da nota**, sobre a nota, sem tributo no recebimento; o IRPJ e a CSLL, sobre a **aplicação**, em junho.

- **Aplicação parcial** abate na proporção do valor aplicado sobre o valor alocado ao item.
- **Imposto do recebimento maior que o da nota** (por exemplo, a nota saiu com alíquota menor): o excesso é **crédito do contribuinte**, derivado; o ERP **avisa** e o contador decide o destino (Q153-C2). Não é guardado.
- **Competência do abatimento (versão 7, Q153-15).** O abatimento vale na competência do **débito da nota de fornecimento**: a data prevista de entrega (`Data_Previsao_Entrega`, dPrevEntrega); sem ela, a data de saída; sem esta, a data de emissão (cartilha, item 1.1). O evento de atualização da data (112150) pode mudar o mês, e o abatimento acompanha. Vale para a NF-e de bem móvel; para serviço **não conferi** regra equivalente. Provisório até o contador validar (Q153-C2).
- **Estorno** de uma aplicação estorna o abatimento (`Status` = estornado).

### 3.5 Contabilização

O lançamento do recebimento em si (banco contra adiantamento de clientes) **já existe** (`Mov_Credito.ID_Lote`). O IBS e a CBS do recebimento pedem **dois eventos contábeis novos** no catálogo de eventos (só **carga**, sem campo): o tributo reconhecido no recebimento e a baixa dele na aplicação. As **contas** e o tratamento (ativo a recuperar contra o tributo a recolher, ou redução da receita) são do contador (Q153-C3). Até ele definir, o evento fica **sem conta** e o lote sai pendente com aviso, como o dicionário já faz para evento sem conta.

### 3.6 Cancelamento e devolução (suas respostas à Q153-5, Q153-6 e Q153-7)

Você separou **duas situações diferentes**; a versão 2 as misturava.

**Caso 1: o título foi baixado contra o adiantamento.** O cliente fez um adiantamento, recebeu o produto ou o serviço, gerou-se o contas a receber da nota e ele foi baixado contra o adiantamento (`Mov_Credito_Aplicacao`). Se a nota é cancelada, a **aplicação é desfeita** (o abatimento do imposto também, `Status` = estornado) e o valor **volta ao saldo do adiantamento de cliente**, **sem gerar contas a pagar**. O adiantamento continua existindo e o IBS e a CBS do recebimento (seção 3.3) ficam como estavam: o imposto do recebimento **não** é estornado, porque o dinheiro não saiu da empresa. O cliente pode usar o saldo em outra nota.

**Caso 2: o título foi recebido em banco ou caixa.** A nota foi faturada e recebida, total ou parcialmente, com baixa contra banco ou caixa. Se a nota é cancelada, as parcelas **pendentes** do contas a receber são **estornadas** (nada a pagar por elas) e o ERP **gera automaticamente um contas a pagar** ao cliente pelo **montante efetivamente recebido**, que zera o que foi recebido da operação. Exemplo (seu): nota de R\$ 1.000,00 em 10 parcelas de R\$ 100,00; recebidas 3 (R\$ 300,00); as 7 pendentes (R\$ 700,00) são estornadas; nasce um contas a pagar de **R\$ 300,00**. O título tem a origem nova `devolucao_nota_cancelada` (valor novo em `Mov_Titulo.Origem_Tipo`; `ID_Origem` aponta a nota de saída cancelada; sem campo novo). O pagamento dele é a devolução do dinheiro, pelo fluxo normal do contas a pagar.

- **Nota com as duas coisas (leitura minha).** Se parte foi baixada contra adiantamento e parte contra banco ou caixa, cada parte segue o seu caso: a baixa contra adiantamento volta ao saldo do adiantamento; a baixa em banco ou caixa gera o contas a pagar. O valor do contas a pagar **nunca inclui** o que foi baixado contra adiantamento (Q153-8).
- **Impostos da nota.** Saem com o cancelamento da nota, pelas regras normais. O PIS, a Cofins, o IRPJ e a CSLL por caixa, sobre recebimentos que agora são devolvidos, são do contador (Q153-C7): até lá, o ERP **avisa** e a devolução entra pela competência em que é feita, sem refazer período fechado.
- **Adiantamento sem uso (terceira situação; resposta da Q153-8, b; versão 6).** Se o adiantamento não foi aplicado em nota nenhuma e o cliente quer o dinheiro de volta, o cancelamento do próprio adiantamento **gera o contas a pagar** (origem `devolucao_adiantamento`, `ID_Origem` aponta `Mov_Credito`) e exige o **ajuste de IBS e CBS**. Você disse que o documento ainda não estava definido; a **cartilha do CG-IBS (item 4.4 e Cenário 5)** o nomeou para a **NF-e**, e o artigo da SEFIN-RO o cita também: o evento **“não ocorrência de fornecimento com pagamento antecipado”** (código 112140 na planilha do documento 34), emitido pelo fornecedor **sobre a nota de débito 06**, com o IBS e a CBS **proporcionais ao efetivamente devolvido** (por item, em `Mov_Dfe_Evento_Item`: `Valor_Ibs`, `Valor_Cbs`, quantidade), e **só quando não haverá mais nenhum fornecimento** com aquele pagamento. Você respondeu **“Sim, registrar o evento”** (Q153-11). O ERP, ao cancelar o adiantamento: (1) gera o contas a pagar; (2) estorna o IBS e a CBS do recebimento **no cálculo**, com sinal negativo na competência do estorno; (3) abre **um registro de ajuste** por tributo (`Mov_Credito_Ajuste_Documento`, seção 4.5): com a situação `pendente_emissao` e o tipo `evento_nao_ocorrencia_fornecimento_pagamento_antecipado` quando o adiantamento tem **nota de débito 06 autorizada** (`ID_Nota_Debito_Antecipacao`); e com `documento_nao_definido` nos outros casos (sem nota 06, ou serviço na NFS-e, onde **não conferi** se há evento equivalente). O usuário revisa e o ERP emite o evento; ao ser autorizado, o registro passa a `emitido` e guarda o evento (`ID_Dfe_Evento`). **Até o evento ser autorizado, o estorno não entra na apuração do IBS e da CBS** (leitura minha: a cartilha faz do evento o ato que desfaz o débito, mas **não diz em que competência**; Q153-C8): o imposto do recebimento permanece na apuração, com aviso. **Limite do manual da CBS:** na versão de maio de 2026 a Apuração Assistida da CBS **ainda não processa cancelamento nem devolução**; por isso o ERP guarda o estorno por conta própria e **não presume** que a plataforma o reflita.
- **Nota de débito do recebimento (versão 6: fonte primária).** A **cartilha do CG-IBS** (itens 1.3 e 2.6), o **Manual da Plataforma da CBS** (maio de 2026: a nota de débito 06 está disponível “a partir de maio/2026”) e o artigo da SEFIN-RO confirmam que o recebimento antecipado é documentado por **uma nota de débito tipo 06 (pagamento antecipado) para cada recebimento**, no momento do recebimento, com a **mesma classificação** do que será fornecido; o débito entra na apuração do mês do recebimento; a **nota de fornecimento sai pelo valor total** e **referencia as notas de antecipação** (`gPagAntecipado`, já em `Mov_Nota_Fiscal_Saida_Referenciada`), e a apuração abate o imposto já destacado, sem nova tributação desde que corresponda ao que foi antecipado; o adquirente pode apropriar o crédito quando o débito é extinto. Não há tipo de nota de crédito específico para devolução de adiantamento: o ajuste é o evento da Q153-11. Você respondeu **“Ligar por parâmetro já”** (Q153-14): o ERP gera o **rascunho** da nota de débito no recebimento e o guarda em `Mov_Credito_Destino_Item.ID_Nota_Debito_Antecipacao` quando o parâmetro `gera_rascunho_nota_debito_antecipacao` (booleano, por empresa, com vigência, no catálogo central do documento 155) estiver ligado; a carga o deixa **ligado e provisório**, e **sem linha o ERP avisa e não presume**. O rascunho **não é transmitido sozinho**: segue o fluxo normal de emissão e aprovação da nota. Sem item definido, não há rascunho (3.3). Nenhuma das fontes é norma (a cartilha diz que não tem caráter normativo; é de 2025, sobre a NT 2025.002 v1.30), e o contador ainda confirma na Q153-C6.
- **Sem recebimento (nada pago).** É só estorno: não há dinheiro a devolver e não se gera título.
- O prazo e a forma de recuperar o tributo no distrato continuam do contador (Q153-C5).

### 3.7 Qual nota conta (sua resposta à Q128-7)

Você respondeu que, se a nota de entrega sai como **simples remessa**, vale sempre a **nota de faturamento**; se é uma **nota fiscal de entrega** (de venda), vale ela e o adiantamento é tributado por ela; na **conclusão** do serviço vale o faturamento, que é o documento fiscal (D-N437, leitura minha). Para este desenho isso quer dizer:

- A **aplicação** do adiantamento (`Mov_Credito_Aplicacao`) é feita contra o título da **primeira nota de venda**: a nota de entrega, se for de venda, ou a de faturamento. É essa nota que dá a data do IRPJ e da CSLL por caixa, a emissão do PIS e da Cofins e a competência do abatimento do IBS e da CBS (seção 3.4).
- **Simples remessa** não recebe aplicação e não abate imposto. O ERP **avisa**, sem bloquear, se o usuário tentar aplicar adiantamento contra ela.
- A nota é identificada pelo **enquadramento do Motor de Regras** (CFOP da nota); não há evento de entrega nem campo novo. Se o Motor não souber dizer se a nota é de venda ou de remessa, o ERP pergunta ao usuário e guarda a decisão no histórico de decisões do Motor.
- Se uma nota de entrega **de venda** sai e o adiantamento continua sem aplicação, o ERP **avisa** (o faturamento posterior estaria tributando de novo).

## 4. Entidades e campos propostos

### 4.1 `Mov_Credito_Destino_Item` (nova, 12 campos com o da Q153-10, sem vigência)

| Campo                        | Tipo                                               | Regra                                                                                                                                                                                                                                                                                                         |
|------------------------------|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ID_Credito_Destino`         | identificador                                      |                                                                                                                                                                                                                                                                                                               |
| `ID_Credito`                 | referência (`Mov_Credito`)                         | Só adiantamento financeiro de `Tipo` = receber                                                                                                                                                                                                                                                                |
| `Tipo_Destino`               | enumeração {pedido_venda_item, contrato_item}      |                                                                                                                                                                                                                                                                                                               |
| `ID_Item_Destino`            | referência genérica                                | O item do pedido (`Mov_Pedido_Venda_Item`) ou do contrato (`Cad_Gestao_Contrato_Item`), conforme o tipo                                                                                                                                                                                                       |
| `Valor_Alocado`              | número                                             | Na moeda do crédito. A soma das linhas ativas não passa de `Valor_Credito`                                                                                                                                                                                                                                    |
| `ID_Local_Operacao`          | referência (`Cad_Local_Operacao`), opcional        | Copiado do item na data da alocação, quando o local não é o do cliente                                                                                                                                                                                                                                        |
| `ID_Endereco_Contratante`    | referência (`Cad_Participante_Endereco`), opcional | Copiado do item quando o local é o do cliente; um dos dois, ou nenhum (aviso)                                                                                                                                                                                                                                 |
| `Data_Alocacao`              | data                                               |                                                                                                                                                                                                                                                                                                               |
| `ID_Usuario`                 | referência (`Cad_Usuario`)                         | Quem alocou ou confirmou o local                                                                                                                                                                                                                                                                              |
| `Status`                     | enumeração {ativa, desfeita}                       | Desfeita quando a alocação é trocada (3.1)                                                                                                                                                                                                                                                                    |
| `Motivo_Desfazimento`        | texto, opcional                                    | Obrigatório quando desfeita                                                                                                                                                                                                                                                                                   |
| `ID_Nota_Debito_Antecipacao` | referência (`Mov_Nota_Fiscal_Saida`), opcional     | **Novo (Q153-10).** O rascunho ou a nota de débito (finalidade `debito`, tipo 06 pagamento antecipado, confirmada pela cartilha, pelo manual da CBS e pelo artigo da SEFIN-RO) do recebimento; a nota do fornecimento a referencia para abater o imposto já pago. Vazio sem item ou com o parâmetro desligado |

### 4.2 `Cad_Adiantamento_Regra_Tributacao` (nova, 13 campos, com vigência)

| Campo                                     | Tipo                                                                         | Regra                                                                                                                                                |
|-------------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ID_Adiantamento_Regra_Tributacao`        | identificador                                                                | Identidade, referenciada pelas outras tabelas                                                                                                        |
| `ID_Adiantamento_Regra_Tributacao_Versao` | identificador da versão                                                      | Chave da versão (tabela física `..._Versao`), padrão da Fase 0, seção 2                                                                              |
| `Tributo`                                 | enumeração {pis, cofins, cbs, ibs, irpj, csll}                               | Identidade                                                                                                                                           |
| `Regime_Apuracao`                         | enumeração {competencia, caixa, qualquer}                                    | Identidade. `qualquer` vale para IBS e CBS (sem regime de caixa próprio no dicionário, fora o TEF)                                                   |
| `Momento_Tributacao`                      | enumeração {recebimento, aplicacao, emissao_nota}                            | Quando o adiantamento é tributado                                                                                                                    |
| `Base_Calculo`                            | enumeração {valor_recebido, valor_recebido_sem_tributo, a_definir}, opcional | Só para CBS e IBS. `valor_recebido_sem_tributo` = valor recebido ÷ (1 + alíquotas do item) (Q153-13); `a_definir` deixa o imposto pendente (Q153-C1) |
| `Fundamento_Legal`                        | texto                                                                        | Artigo e parágrafo, com a fonte                                                                                                                      |
| `Origem_Valor`                            | enumeração {texto_expresso, resposta_do_gestor, a_confirmar}                 | Como no parâmetro do TEF                                                                                                                             |
| `Situacao_Dado`                           | enumeração {provisorio, validado}                                            | A carga sai provisória até o contador validar                                                                                                        |
| `ID_Instancia_Aprovacao`                  | referência (`Mov_Aprovacao_Instancia`), opcional                             | A validação do contador                                                                                                                              |
| `Vigencia_Inicio`                         | data                                                                         |                                                                                                                                                      |
| `Vigencia_Fim`                            | data                                                                         | Sempre preenchida (31/12/9999 quando em aberto)                                                                                                      |
| `Motivo_Vigencia`                         | texto, opcional                                                              |                                                                                                                                                      |

Carga de **6 linhas** provisórias (tabela da seção 3.2). Na revisão 28 as linhas de CBS e IBS saíram com `Base_Calculo` = `a_definir`; a revisão 29 grava **versão nova** das duas com `valor_recebido_sem_tributo` (`Origem_Valor` = `resposta_do_gestor`, `Situacao_Dado` = `provisorio`, fundamento: cartilha do CG-IBS, item 1.3 e Cenário 5), sem mudar estrutura.

### 4.3 `Mov_Credito_Aplicacao_Tributo` (nova, 8 campos, sem vigência)

| Campo                     | Tipo                                               | Regra                                                                                                               |
|---------------------------|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| `ID_Aplicacao_Tributo`    | identificador                                      |                                                                                                                     |
| `ID_Aplicacao`            | referência (`Mov_Credito_Aplicacao`)               | A aplicação que abate                                                                                               |
| `ID_Apuracao_Antecipacao` | referência (`Mov_Apuracao_Tributo_Item`)           | A linha do recebimento (`Origem_Tipo` = adiantamento_cliente); dela vêm o tributo e o item                          |
| `ID_Apuracao_Documento`   | referência (`Mov_Apuracao_Tributo_Item`), opcional | A linha do item da nota onde o abatimento vale; vazia até a nota ter itens apurados                                 |
| `Valor_Abatido`           | número                                             | Em reais; proporcional ao valor aplicado                                                                            |
| `Competencia_Abatimento`  | competência                                        | A competência do débito da nota (data prevista de entrega, saída ou emissão; Q153-15); o contador valida na Q153-C2 |
| `Status`                  | enumeração {efetivado, estornado}                  | Estornado quando a aplicação é estornada                                                                            |
| `Data_Hora`               | data/hora                                          |                                                                                                                     |

### 4.4 Mudança em entidade existente (sem campo novo)

| Entidade                                       | Mudança                                                                                                                                                                                                                                                                                                   |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Apuracao_Tributo_Item`                    | O domínio de `Origem_Tipo` ganha o valor `adiantamento_cliente` (aponta para `Mov_Credito_Destino_Item`)                                                                                                                                                                                                  |
| `Mov_Titulo`                                   | O domínio de `Origem_Tipo` ganha o valor `devolucao_nota_cancelada` (`ID_Origem` aponta para `Mov_Nota_Fiscal_Saida`), para o título a pagar do caso 2 (3.6); e `devolucao_adiantamento` (`ID_Origem` aponta para `Mov_Credito`), para o título do caso do adiantamento sem uso, **confirmado na Q153-8** |
| Domínio novo em `Cad_Classe_Sistema`           | `tipo_documento_ajuste_ibs_cbs`, **aberto, com um valor de partida**: `evento_nao_ocorrencia_fornecimento_pagamento_antecipado` (cartilha, item 4.4; Q153-11). Outros tipos entram quando a norma os definir (4.5)                                                                                        |
| Catálogo de eventos contábeis                  | Dois eventos novos, em carga (3.5)                                                                                                                                                                                                                                                                        |
| Regra de texto (sem campo)                     | A competência do débito de IBS e CBS da nota de fornecimento de bem móvel segue `Data_Previsao_Entrega`, depois a data de saída, depois a de emissão (cartilha, item 1.1); o evento 112150 recalcula (Q153-15)                                                                                            |
| Catálogo central de parâmetros (documento 155) | Uma linha de definição e uma de valor: `gera_rascunho_nota_debito_antecipacao` (Q153-14). Só carga, sem campo (proposta minha; a obrigação dona do parâmetro é a da apuração do IBS e da CBS, e a carga a cria se não existir)                                                                            |

### 4.5 `Mov_Credito_Ajuste_Documento` (nova, 13 campos com o da versão 6, sem vigência; aprovada na Q153-9)

Guarda o **ajuste pendente** do IBS e da CBS quando um adiantamento sem uso é devolvido (seção 3.6). Uma linha por tributo e por linha de recebimento estornada.

| Campo                      | Tipo                                                                                 | Regra                                                                                                                                                                                                                                     |
|----------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ID_Credito_Ajuste`        | identificador                                                                        |                                                                                                                                                                                                                                           |
| `ID_Credito`               | referência (`Mov_Credito`)                                                           | O adiantamento devolvido                                                                                                                                                                                                                  |
| `ID_Titulo_Devolucao`      | referência (`Mov_Titulo`), opcional                                                  | O contas a pagar da devolução (`devolucao_adiantamento`)                                                                                                                                                                                  |
| `ID_Apuracao_Antecipacao`  | referência (`Mov_Apuracao_Tributo_Item`)                                             | A linha do recebimento (`Origem_Tipo` = adiantamento_cliente) que está sendo estornada; dela vêm o tributo e o local                                                                                                                      |
| `Valor_Ajuste`             | número                                                                               | Em reais, o imposto estornado                                                                                                                                                                                                             |
| `Competencia_Estorno`      | competência                                                                          | O mês do estorno                                                                                                                                                                                                                          |
| `Situacao`                 | enumeração {documento_nao_definido, pendente_emissao, emitido, dispensado}           | Nasce `pendente_emissao` quando o adiantamento tem nota de débito 06 autorizada (tipo = evento 4.4) e `documento_nao_definido` nos outros casos; `emitido` quando o evento ou a nota é autorizado; `dispensado` só com motivo do contador |
| `ID_Tipo_Documento_Ajuste` | referência (`Cad_Classe_Sistema`, domínio = tipo_documento_ajuste_ibs_cbs), opcional | O tipo do documento. Domínio aberto com o valor de partida `evento_nao_ocorrencia_fornecimento_pagamento_antecipado`; vazio quando `documento_nao_definido`                                                                               |
| `ID_Nota_Ajuste`           | referência (`Mov_Nota_Fiscal_Saida`), opcional                                       | A nota emitida, quando o tipo for nota (finalidade `credito`, ou a que a norma indicar); vazia no caso do evento                                                                                                                          |
| `ID_Dfe_Evento`            | referência (`Mov_Dfe_Evento`), opcional                                              | **Novo (versão 6, leitura minha).** O evento autorizado; os valores por item ficam em `Mov_Dfe_Evento_Item`                                                                                                                               |
| `ID_Usuario`               | referência (`Cad_Usuario`)                                                           | Quem abriu, escolheu o tipo ou emitiu                                                                                                                                                                                                     |
| `Data_Hora`                | data/hora                                                                            |                                                                                                                                                                                                                                           |
| `Observacao`               | texto, opcional                                                                      |                                                                                                                                                                                                                                           |

**Sem estrutura nova de documento fiscal:** o evento sai por `Mov_Dfe_Evento` e `Mov_Dfe_Evento_Item`, que já existem (IBS e CBS por item e quantidade), e uma eventual nota de ajuste sai pela `Mov_Nota_Fiscal_Saida`, que já tem as finalidades `credito` e `debito`. Esta entidade **segura o pendente** e diz, com `Situacao`, se o ERP já pode emitir.

## 5. Contagem

| Item                                                     | Entidades | Campos     |
|----------------------------------------------------------|-----------|------------|
| Revisão 27                                               | 991       | 10.795     |
| Revisão 28 prevista só com o documento 152 (já aprovado) | 992       | 10.811     |
| Documento 153 (aprovado nas Q153-1 a Q153-4)             | +3        | +32        |
| **Revisão 28 com o documento 153**                       | **995**   | **10.843** |
| Com as Q152-1 e Q152-2                                   | 996       | 10.855     |

*Com a Q153-9 e a Q153-10, a revisão 29 recebe ainda* `Mov_Credito_Ajuste_Documento` *(+1 entidade, +13 campos: os 12 da Q153-9 e o* `ID_Dfe_Evento` *da versão 6) e* `ID_Nota_Debito_Antecipacao` *(+1 campo). Total previsto da revisão 29: 999 entidades e 10.907 campos. Contagem prevista antes da consolidação. O resultado real da revisão 28 (995 entidades e 10.844 campos, porque o mapa da atividade de presunção tem 13 campos e a Q152-1 virou linha de catálogo) está no documento 154.*

## 6. Respostas (nenhuma pergunta sobra para você)

| Id          | Sua resposta                                                                                                                                                                                                                                                                                                                                                                                                                          | Como li                                                                                                                                                                                                                                                         | O que entra                                                                  |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **Q153-1**  | “sim”                                                                                                                                                                                                                                                                                                                                                                                                                                 | `Mov_Credito_Destino_Item` aprovada: uma linha por item do pedido ou do contrato                                                                                                                                                                                | +1 entidade, 11 campos                                                       |
| **Q153-2**  | “sim”                                                                                                                                                                                                                                                                                                                                                                                                                                 | `Cad_Adiantamento_Regra_Tributacao` aprovada, com 6 linhas de carga provisória; o `Incide_Adiantamento_Recebido` do TEF fica como está                                                                                                                          | +1 entidade, 13 campos                                                       |
| **Q153-3**  | “Sim as duas”                                                                                                                                                                                                                                                                                                                                                                                                                         | O imposto do adiantamento nasce em `Mov_Apuracao_Tributo_Item` (valor novo `adiantamento_cliente`) e `Mov_Credito_Aplicacao_Tributo` faz o abatimento                                                                                                           | +1 entidade, 8 campos; +1 valor de domínio                                   |
| **Q153-4**  | “Sim”                                                                                                                                                                                                                                                                                                                                                                                                                                 | Sem item ou sem local: recebimento registrado, imposto pendente, o ERP sugere o endereço do cliente e o usuário confirma                                                                                                                                        | Regra, sem campo                                                             |
| **Q153-5**  | “O cancelamento que você esta falando é quando já teve recebimento do item? Se for o que é feito nesta hora A nota é cancelada e gera um contas a pagar, para devolução do dinheiro. Se não tiver pagamento, é só um estorno.”                                                                                                                                                                                                        | Lida na seção 3.6: com recebimento, a nota é cancelada, a aplicação é desfeita e **o ERP gera o contas a pagar** da devolução; sem pagamento, só estorno                                                                                                        | Ver as Q153-6 e Q153-7 abaixo                                                |
| **Q153-6**  | “Gera automaticamente, pelo valor recebido da empresa”                                                                                                                                                                                                                                                                                                                                                                                | O título a pagar da devolução é **gerado automaticamente** (caso 2 da seção 3.6)                                                                                                                                                                                | +1 valor de domínio em `Mov_Titulo.Origem_Tipo` (`devolucao_nota_cancelada`) |
| **Q153-7**  | “São duas coisas distintas.” Adiantamento aplicado e nota cancelada: o valor **volta ao adiantamento de cliente, sem contas a pagar**. Faturamento recebido, parcial ou totalmente, e baixado contra banco ou caixa: o cancelamento da nota **gera um contas a pagar no montante recebido** (exemplo: nota de R\$ 1.000,00 em 10 x R\$ 100,00, recebidas 3 x R\$ 100,00; as 7 pendentes são estornadas; contas a pagar de R\$ 300,00) | Os dois casos da seção 3.6; o valor do título é **o montante recebido em banco ou caixa**, e não o saldo do crédito (corrige a leitura da versão 2)                                                                                                             | Nenhum campo novo                                                            |
| **Q153-8**  | \(a\) “Correto”. (b) “Sim gera um contas a pagar e tem que gerar uma nota de ajuste de ibs e cbs, pois neste caso tem que entrar com um documento de ajuste, hoje ainda não definido”                                                                                                                                                                                                                                                 | \(a\) O contas a pagar do caso 2 leva só a parte de banco ou caixa. (b) O adiantamento sem uso gera o contas a pagar (`devolucao_adiantamento`) e um ajuste de IBS e CBS com documento ainda não definido (seção 3.6)                                           | +1 valor de domínio em `Mov_Titulo.Origem_Tipo` (`devolucao_adiantamento`)   |
| **Q153-9**  | “ok”                                                                                                                                                                                                                                                                                                                                                                                                                                  | Aprovado o ajuste pendente: `Mov_Credito_Ajuste_Documento` (+1 entidade, 12 campos), o domínio aberto `tipo_documento_ajuste_ibs_cbs` sem valores, e o estorno do IBS e da CBS só entrando na apuração com o documento emitido                                  | +1 entidade, 12 campos, 1 domínio                                            |
| **Q153-10** | “Sim”                                                                                                                                                                                                                                                                                                                                                                                                                                 | O ERP gera o rascunho da nota de débito no recebimento e a guarda no destino do adiantamento; o rascunho automático só ligaria depois da confirmação do contador (leitura minha, Q153-C6; **substituída na Q153-14**)                                           | +1 campo (`ID_Nota_Debito_Antecipacao`)                                      |
| **Q153-11** | “Sim, registrar o evento (Recomendado)”                                                                                                                                                                                                                                                                                                                                                                                               | O evento “não ocorrência de fornecimento com pagamento antecipado” (cartilha, 4.4) é o primeiro valor de `tipo_documento_ajuste_ibs_cbs`; o ajuste nasce `pendente_emissao` quando há nota 06 autorizada                                                        | +1 valor de domínio; +1 campo (`ID_Dfe_Evento`, leitura minha)               |
| **Q153-12** | “Avisar e não gerar nota 06 (Recomendado)”                                                                                                                                                                                                                                                                                                                                                                                            | Sem item identificado, o ERP avisa, não gera o rascunho da nota 06 e o imposto do recebimento fica pendente (Cenário 6 da cartilha); o que fazer quando o item chega depois vai ao contador (Q153-C9)                                                           | Regra, sem campo                                                             |
| **Q153-13** | “Sim, como parâmetro (Recomendado)”                                                                                                                                                                                                                                                                                                                                                                                                   | `Base_Calculo` das linhas de CBS e IBS passa a `valor_recebido_sem_tributo`, provisório; o contador valida (Q153-C1)                                                                                                                                            | Versão nova de 2 linhas de carga, sem campo                                  |
| **Q153-14** | “Ligar por parâmetro já (Recomendado)”                                                                                                                                                                                                                                                                                                                                                                                                | O rascunho da nota de débito 06 liga pelo parâmetro `gera_rascunho_nota_debito_antecipacao` (ligado e provisório na carga), sem esperar a Q153-C6; não é transmitido sozinho                                                                                    | 1 linha de definição e 1 de valor no catálogo do documento 155; sem campo    |
| **Q153-15** | “Sim, registrar a regra (Recomendado)”                                                                                                                                                                                                                                                                                                                                                                                                | A competência do débito da nota de fornecimento de bem móvel é a data prevista de entrega, depois a de saída, depois a de emissão (cartilha, 1.1); o abatimento do adiantamento vale nessa competência, no lugar do “mês da emissão”; o evento 112150 recalcula | Regra de texto, sem campo                                                    |

## 7. Para o contador (entram no documento 38, seção 2.2)

| Id          | Pergunta                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Tratamento provisório                                                                         |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **Q153-C1** | **Validar a base do IBS e da CBS no recebimento:** valor recebido ÷ (1 + alíquotas), como nos exemplos da cartilha (Q153-13)? A CBS entra no divisor? A leitura do art. 10, § 4º, da LC 214 continua sendo minha                                                                                                                                                                                                                                                           | `Base_Calculo` = `valor_recebido_sem_tributo`, provisório                                     |
| **Q153-C2** | **Em que mês o abatimento vale:** o do **débito da nota** (data prevista de entrega, saída ou emissão, como na cartilha 1.1) ou o da **aplicação**? E o excesso do imposto do recebimento sobre o da nota: crédito, restituição ou compensação? O artigo da SEFIN-RO diz que, se as antecipações superam o valor definitivo, a diferença é **apropriada como crédito** (fonte educativa, não norma).                                                                       | Competência do débito da nota (Q153-15); excesso só avisado                                   |
| **Q153-C3** | **Contas e eventos contábeis** do IBS e da CBS do adiantamento (recebimento e aplicação)                                                                                                                                                                                                                                                                                                                                                                                   | Evento sem conta; lote pendente com aviso                                                     |
| **Q153-C4** | **Competência:** como o PIS, a Cofins, o IRPJ e a CSLL tratam o adiantamento no regime de **competência**? E no **Simples Nacional**?                                                                                                                                                                                                                                                                                                                                      | Sem linha de parâmetro; aviso                                                                 |
| **Q153-C5** | **Distrato e devolução:** prazo e forma de recuperar o IBS e a CBS pagos no recebimento quando o adiantamento é devolvido                                                                                                                                                                                                                                                                                                                                                  | Estorno na competência do estorno                                                             |
| **Q153-C6** | **Empresa sujeita ao TEF da SAF:** o IBS e a CBS do adiantamento vão só para a apuração do TEF, e o regime geral não incide? A nota de débito 06 saiu desta pergunta (está na cartilha, no manual da CBS e no artigo da SEFIN-RO); resta saber se a empresa do TEF a emite                                                                                                                                                                                                 | TEF só; sem rascunho 06 para a empresa do TEF até a resposta (leitura minha)                  |
| **Q153-C7** | **Devolução do recebido de nota cancelada** (caso 2 da seção 3.6): como ficam o PIS, a Cofins, o IRPJ e a CSLL por caixa sobre recebimentos que são devolvidos, quando a nota é cancelada em período diferente do recebimento?                                                                                                                                                                                                                                             | A devolução entra na competência em que é feita, sem refazer período fechado; o ERP avisa     |
| **Q153-C8** | **Evento de não ocorrência de fornecimento (cartilha, 4.4):** em que competência o estorno vale na apuração (na autorização do evento ou na data da devolução)? Há evento equivalente na **NFS-e**? Quando o adiantamento tem **mais de um destino** e só um é desfeito, o evento vale (ele só vale quando não haverá mais fornecimento)? O manual da CBS de maio de 2026 diz que a Apuração Assistida **ainda não trata cancelamento nem devolução**: desde quando passa? | Estorno só com o evento autorizado; sem evento para serviço (`documento_nao_definido`); aviso |
| **Q153-C9** | **Adiantamento sem item no recebimento (Cenário 6):** quando o item é definido depois, emite-se a nota de débito 06 atrasada (em que competência, e com que efeito sobre multa) ou o débito nasce só no fornecimento?                                                                                                                                                                                                                                                      | Imposto pendente com aviso; sem rascunho de nota 06                                           |

## 8. Limites

- **Não li o texto oficial da LC 214 nem do Decreto 12.955** sobre o pagamento antecipado: o que escrevi do art. 10, § 4º, vem de uma citação parcial em artigo de terceiros e do que você decidiu. O texto exato, a base e o distrato ficam com o contador.
- **Não desenhei** o **regime de competência** do federal no adiantamento nem o **Simples Nacional**.
- **Fontes novas e seus limites (versão 6).** A cartilha do CG-IBS (v1.00, 2025) **não é normativa** e se apoia na NT 2025.002 v1.30; o manual da CBS é de maio de 2026 e a Apuração Assistida ainda **não trata cancelamento nem devolução**; o artigo da SEFIN-RO é educativo e cita a “NT 2025.002-RTC v1.01”; o Ato Técnico Conjunto nº 8/2026 só aprova a documentação (NT 2025.002 v1.52). **Não li a NT**; li a cartilha inteira. Nas páginas 29 a 42 só achei a regra de competência (Q153-15) e uma divergência: o evento 211120 (consumo pessoal, item 4.1 e Cenário 3), que a NT 2025.002 v1.52 eliminou (documento 34) e a cartilha, baseada na v1.30, ainda usa; o dicionário segue a v1.52. Os exemplos numéricos ilustram a base, mas não provam a CBS no divisor (3.2). Os campos do XML do rascunho (`finNFe` 6, `tpNFDebito` 06, `gPagAntecipado`) seguem o dicionário atual; o **código do evento 4.4** é **112140** (planilha do documento 34), que **não conferi no esquema**.
- As alíquotas do exemplo da seção 3.4 são **inventadas** para mostrar a conta.
- O local por item segue o que o dicionário já tem; **não revi** o critério de local por código de operação (`ID_Criterio_Local_Operacao`), só o usei.

# Origem: documento 156

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho dos arts. 5º, 57 e 12 da LC 214 (com a LC 227): operação equiparada, uso ou consumo pessoal e base de cálculo — Documento 156

*Primeiro dos seis desenhos que você liberou com o reenvio da LC 214, da LC 227 e do Decreto 12.955 (Q161-4). Este documento refaz o 156 perdido e vale como o desenho único dos três artigos que a Q138-4 pedia. **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

Li os três artigos **no texto consolidado** da LC 214 (com as marcas da LC 227) e **o que o Decreto 12.955 regulamenta**, e conferi o que o dicionário já tem. O desenho acrescenta **13 entidades novas** e altera **9 existentes** (7 com campos ou valores novos e 2 só de texto). Nenhum campo é removido. Todas as entidades novas ficam na Contabilidade & Fiscal.

| Artigo | O que a LC 227 mudou | O que o dicionário tinha | O que este documento acrescenta |
|---|---|---|---|
| **5º** (operação equiparada) | Inciso I reescrito (alíneas a, b e c, com cônjuges, companheiros e parentes até o 3º grau); §§ 8º, 9º e 10 novos | `Cad_Regra_Operacao_Equiparada_Cbs`, `Tipo_Onerosidade`, regra no participante (D-N285 a D-N290) | "Valor inferior ao de mercado", exceção do uso preponderante, tributação pelo valor de mercado, dois tipos novos de operação, extensão 1:1 do item de saída |
| **57** (uso ou consumo pessoal) | Alínea g nova; inciso II só com bens e serviços **adquiridos**; § 3º, IV, f e h; §§ 4º, 6º e 7º **revogados**; § 9º novo | Só o valor `uso_consumo_pessoal` no estoque de abertura (D-N158 e D-N166) | Catálogo de hipóteses e de critérios, registro por item da aquisição, estorno pelo documento fiscal vinculado, exclusão da base na alienação |
| **12** (base de cálculo) | § 9º novo (energia elétrica multilateral, CCEE) | Cálculo disperso (NFS-e, locação, bem usado); os nomes do B0a-1 e B0a-2 não existem no dicionário | Regra de composição da base, valor de mercado em três entidades, conversão cambial, base especial (derivativo, dação, transporte internacional, alienação), liquidação da CCEE |

**Três achados que mudam o que estava escrito antes.**

1. **A D-N290 não conflita com a LC 227.** O documento 138 leu a D-N290 ("sem vínculo de parentesco") como conflito com os parentes até o 3º grau. A D-N290 diz outra coisa: dispensa **tipos novos de vinculação** e consulta ao quadro societário; ela já cita "parentes" e manda decidir tudo no cadastro do participante. Mantenho a decisão como está (Q156-1).
2. **O brinde a preço de aquisição está no Decreto.** A D-N285 anotou que a base presumida do brinde "não foi conferida". Conferi: o art. 14, § 8º do Decreto diz que o valor de mercado do brinde é o preço de aquisição. O Decreto também define brinde e bonificação (art. 5º, § 1º), definições que a LC não traz.
3. **A numeração do Decreto não segue a da LC.** O art. 57 da LC é regulamentado pelos arts. 62 a 64 do Decreto, e o art. 12 da LC pelos arts. 13 e 14. O art. 57 do **Decreto** trata de devolução e cancelamento, e o art. 12 do **Decreto** trata do local da operação. Quando os documentos 94 e 115 falam do B0a-1 ("arts. 11, 13 e 57 a 64"), são artigos do Decreto. Daqui em diante cito sempre os dois, "LC" e "Decreto".

## 2. Regras que segui

1. **Parâmetro com vigência, sem valor escondido.** Percentuais, prazos e listas da lei (25% de desconto, 31 dias, 50% do transporte internacional, seis meses do plano de saúde) ficam em tabelas com `Vigencia_Inicio` e `Vigencia_Fim`, nunca no código.
2. **As condições do Motor são colunas, não texto livre** (Q90-5).
3. **Carga provisória.** Toda linha de carga entra com `Situacao_Dado = provisorio` até o contador validar, com o artigo da LC e o do Decreto no fundamento.
4. **O Motor sugere e o usuário confirma, sem bloquear** (padrão da Q116-8 e da D-N286/D-N287): classificar como uso pessoal, aplicar a exceção do uso preponderante ou aceitar o valor de mercado exige a confirmação do usuário com a ação `aprovar`, e a falta de dado vira aviso.
5. **O ERP só registra.** O que se deriva (valor total de mercado, valor excluído na alienação) não ganha coluna redundante quando já sai de outros campos; guardo só o que muda por data ou por decisão.
6. **Extensão 1:1 para o que a minoria dos itens usa** (padrão da D-N67).
7. **Uma regra legal, uma tabela.** Os critérios de uso preponderante servem ao art. 57, § 3º e ao art. 5º, § 8º; ficam numa tabela só.
8. **Nomes** em português com sublinhado; o prefixo `Valor_` só nos campos número, referência, texto e enumeração (regra H2 da auditoria).
9. **Onde o Decreto vai além da LC**, a linha de carga traz `Origem_Regra = decreto` e vai para o contador conferir; não escondo a diferença.

## 3. Desenho do art. 5º: operação equiparada

### 3.1 O que o texto pede

O art. 5º da LC 214 diz que o IBS e a CBS **também** incidem sobre: **(I)** fornecimento não oneroso ou a valor inferior ao de mercado de bens e serviços, em três alíneas (a: adquiridos com crédito, para o próprio contribuinte pessoa física, sócios, acionistas, administradores, conselheiros, empregados e seus cônjuges, companheiros e parentes até o 3º grau; b: produzidos ou prestados pelo contribuinte para as mesmas pessoas, menos o próprio contribuinte; c: demais hipóteses da lei); **(II)** brindes e bonificações; **(III)** transmissão a sócio ou acionista que não seja contribuinte do regime regular; **(IV)** demais fornecimentos não onerosos ou a valor inferior ao de mercado a parte relacionada.

A LC 227 acrescentou três regras que o dicionário não tinha: o **§ 8º** (as alíneas a e b não alcançam bens e serviços usados preponderantemente na atividade, pelos critérios do art. 57, § 3º, IV e V), o **§ 9º** (a tributação das alíneas a e b é "em montante equivalente" ao IBS e à CBS sobre o **valor de mercado**) e o **§ 10** (o regulamento dispõe sobre critérios simplificados e opcionais para a **utilização temporária** pelas pessoas físicas). O **§ 7º** (já existente) deixa o regulamento flexibilizar a verificação do valor de mercado entre partes relacionadas, em programas de conformidade.

O Decreto 12.955 repete o art. 5º (com os parágrafos deslocados: o § 2º da LC é o § 3º do Decreto), **define brinde e bonificação** (§ 1º), fixa o valor de mercado do brinde no **preço de aquisição** (art. 14, § 8º) e remete o § 8º aos critérios do art. 63, §§ 1º e 2º. Ele **não regulamenta** o § 7º nem o § 10 da LC: o art. 5º do Decreto termina no § 9º.

### 3.2 O que decidi

**Mantenho a regra no cadastro do participante** (D-N286, D-N287 e D-N290). O campo `Regra_Fornecimento_Gratuito_Cbs` com `equiparado_art5` continua sendo o que diz "este participante é sócio, administrador, empregado ou parente do art. 5º, I". O Motor escolhe a alínea pelo **item**: se o bem foi adquirido com crédito, é a alínea a; se foi produzido ou o serviço foi prestado pelo contribuinte, é a alínea b. As duas alíneas viram dois valores novos no domínio `tipo_operacao_equiparada`, porque a carga de cada uma é diferente (a alínea a exige crédito na aquisição; a b não).

**"Valor inferior ao de mercado" vira um valor novo de `Tipo_Onerosidade`** (`valor_inferior_mercado`) e uma **extensão 1:1 do item de saída**, no padrão da D-N67, porque só uma minoria dos itens é equiparada.

**A exceção do § 8º** usa a tabela de critérios do art. 57 (capítulo 4): o item da extensão aponta o critério aplicado, e o Tipo_Onerosidade volta a `nao_oneroso`.

### 3.3 Entidade nova: `Mov_Nota_Fiscal_Saida_Item_Equiparada` (extensão 1:1 do item de saída)

Uma linha por item de saída que o Motor tratou como operação equiparada, ou que seria e foi liberado pela exceção do § 8º. Fica na Contabilidade & Fiscal. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Item` | referência (`Mov_Nota_Fiscal_Saida_Item`) --- identidade | A chave é a do item (1:1). |
| `ID_Regra_Operacao_Equiparada` | referência (`Cad_Regra_Operacao_Equiparada_Cbs`) | A linha da regra, na versão que valia na data da operação. Dela vêm o tipo (brinde, bonificação, alínea a ou b, retirada por sócio, parte relacionada) e o critério da base. |
| `Valor_Praticado` | número | O que foi cobrado pelo item (zero quando não oneroso). Serve para comparar com o valor de mercado e identificar o "valor inferior". |
| `ID_Apuracao_Valor_Mercado` | referência (`Mov_Valor_Mercado_Apuracao`), opcional | O valor de mercado aplicado (§ 9º do art. 5º). Obrigatório quando a regra pede base em valor de mercado ou em preço de aquisição. Sem ele, a geração **avisa** e a operação fica pendente, sem bloquear. |
| `Bonificacao_Sem_Evento_Posterior` | booleano, opcional | Só para bonificação: o desconto em bens consta do documento fiscal e não depende de evento posterior (art. 5º, § 1º, I da LC; § 2º, I do Decreto). Sem o registro, a regra trata como tributada. |
| `ID_Criterio_Uso_Preponderante` | referência (`Cad_Criterio_Uso_Preponderante`), opcional | Preenchido quando a exceção do § 8º foi aplicada. Só aceita critério com `Aplica_Art5_Par8 = verdadeiro`. |
| `ID_Usuario_Confirmacao` | referência (`Cad_Usuario`), opcional | Quem confirmou a exceção ou o valor de mercado. Exige a ação `aprovar` (D-N287). |
| `Data_Hora_Confirmacao` | data/hora, opcional | Quando confirmou. |

### 3.4 Alterações em entidades existentes

**`Cad_Regra_Operacao_Equiparada_Cbs` (altera; entidade com vigência)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Alcanca_Valor_Inferior_Mercado` | booleano | A regra vale também quando o fornecimento é a valor inferior ao de mercado (inciso I e inciso IV), e não só quando é gratuito. |
| `Exige_Credito_Na_Aquisicao` | booleano | O bem só entra se a aquisição permitiu crédito (inciso I, alínea a, e inciso III). O Motor lê isso do crédito do item. |
| `Aplica_Excecao_Preponderancia` | booleano | A regra admite a exceção do § 8º (só as alíneas a e b do inciso I). |
| `Tributa_Se_Aliquota_Especifica` | booleano | O § 1º, II diz que o bem em bonificação com alíquota específica por unidade de medida continua tributado, mesmo constando do documento. Verdadeiro na bonificação. |
| `Permite_Dispensa_Verificacao_Conformidade` | booleano | Gancho do § 7º: o regulamento **poderá** flexibilizar a verificação do valor de mercado entre partes relacionadas em programas de conformidade. Nasce `falso`, porque o Decreto não regulamentou. |
| `Prazo_Maximo_Dias` | número, opcional | Amostra grátis de serviço ou bem imaterial: período máximo de 31 dias corridos (Decreto, art. 6º, § 4º, II). Achei ao ler o art. 6º; o campo evita um valor legal no código. |

O domínio `tipo_operacao_equiparada` ganha os valores `fornecimento_art5_i_a` e `fornecimento_art5_i_b`. O campo `Fundamento_Legal` passa a trazer **os dois artigos** (por exemplo, "LC 214, art. 5º, § 1º, I; Decreto 12.955, art. 5º, § 2º, I"), porque a numeração difere. A carga completa está no Anexo B.

**`Mov_Nota_Fiscal_Saida_Item` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Tipo_Onerosidade` | enumeração {oneroso, nao_oneroso, equiparado, valor_inferior_mercado}, opcional | Valor novo `valor_inferior_mercado`: o item tem valor, mas abaixo do valor de mercado, para participante com regra `equiparado_art5` ou parte relacionada. O Motor compara `Valor_Praticado` com o valor de mercado apurado. |

**`Cad_Participante` (altera só o texto)**

A descrição de `Regra_Fornecimento_Gratuito_Cbs` passa a dizer que `equiparado_art5` cobre as **alíneas a e b** do inciso I (a LC 227 inclui cônjuges, companheiros e parentes até o 3º grau), que a categoria do beneficiário fica no `Fundamento` em texto (D-N290), que a exceção do § 8º é decidida no item, e que a tributação é pelo valor de mercado (§ 9º), sem opção e sem perguntar.

### 3.5 O que o art. 5º deixa sem desenho

- **§ 7º (flexibilização por programa de conformidade):** só o gancho `Permite_Dispensa_Verificacao_Conformidade`, com carga `falso`.
- **§ 10 (critérios simplificados para utilização temporária por pessoa física):** o Decreto não regulamentou. Não crio campo; entra como pendência (seção 7).
- **Alínea c do inciso I ("demais hipóteses previstas na lei"):** não precisa de valor próprio; cada hipótese tem a sua regra.

## 4. Desenho do art. 57: uso ou consumo pessoal

### 4.1 O que o texto pede

A LC 214 (art. 57) lista o que é de **uso ou consumo pessoal**: joias, pedras e metais preciosos; obras de arte e antiguidades; bebidas alcoólicas; derivados do tabaco; armas e munições; bens e serviços recreativos, esportivos e estéticos; e, desde a LC 227, os **bens e serviços relacionados** à aquisição ou manutenção desses bens (alínea g). Também são de uso pessoal os bens e serviços **adquiridos** pelo contribuinte e fornecidos de forma não onerosa ou a valor inferior ao de mercado ao próprio contribuinte pessoa física, a sócios, acionistas, administradores, conselheiros, empregados e seus cônjuges, companheiros e parentes até o 3º grau (inciso II). Entram ainda, "entre outros", o imóvel residencial e o veículo com o que se relaciona a eles (§ 1º) e, no *family office*, os bens e serviços de gestão (§ 2º). O § 5º veda o crédito.

**O que a LC 227 tirou ou moveu.** O inciso II falava em bens "adquiridos **ou produzidos**"; agora só fala em **adquiridos**. O bem produzido pelo contribuinte e dado a sócio ou empregado passou para o art. 5º, I, b, que só tributa (capítulo 3). A LC 227 **revogou o § 4º** (pessoa física sem relação com a atividade), **o § 6º** (débito equivalente ao crédito tomado, com acréscimos) e **o § 7º** (débito proporcional ao tempo de vida útil na utilização temporária). Criou o **§ 9º**: quem aliena bem que não permitiu crédito na aquisição pode excluir da base o valor de aquisição, até o valor da alienação, se identificar o bem sem dúvida.

**O que o Decreto traz** (arts. 62 a 64): repete a lista, **acrescenta critérios para serviços** recreativos, esportivos e estéticos (art. 62, parágrafo único, IV), acrescenta a **locação** ao imóvel residencial e ao veículo (art. 63, § 3º), dá **seis meses após o fim do acordo coletivo** para o plano de saúde de empregados (art. 63, § 5º), fixa os **critérios de preponderância do § 3º, V da LC** (art. 63, § 2º, I a IV, com o inciso V delegado a ato conjunto da RFB e do CGIBS) e regulamenta o **estorno**: documento fiscal **vinculado ao de aquisição**, com o valor da CBS e a **pessoa física destinatária** (art. 64, § 1º), e, se não for possível identificar a aquisição, ordem cronológica a partir da mais recente (art. 64, § 2º). O Decreto não diz que o dado de identificação é o CPF, não fixa prazo e não define modelo ou evento do documento; isso depende dos arts. 112 e 116 e de ato conjunto.

Os §§ 4º, 6º e 7º revogados **não são citados** em nenhum texto do dicionário (conferi o D-N158, o D-N166 e o estoque de abertura), então a revogação não obriga a corrigir nada. O que a LC 227 revogou no § 4º reaparece, em parte, no art. 4º, § 6º do Decreto: a pessoa física contribuinte, em bens e serviços "não relacionados ao desenvolvimento de sua atividade econômica", sujeita-se às regras dos não contribuintes. Trato como uma hipótese à parte (linha 12 da carga, Anexo C) e deixo para o contador (Q156-10).

### 4.2 Entidade nova: `Cad_Criterio_Uso_Preponderante` (catálogo com vigência)

Um catálogo só serve aos dois artigos: o art. 57, § 3º (o que **não** é uso pessoal por ser preponderante na atividade) e o art. 5º, § 8º (a exceção da equiparação). Fica na Contabilidade & Fiscal. **Tem vigência.** A carga proposta tem **21 linhas** (Anexo A), das quais 13 têm base na própria LC (os incisos I a III e IV do § 3º, com o detalhe do Decreto) e 8 só no Decreto (os três critérios de serviços recreativos, esportivos e estéticos e os cinco do § 2º do art. 63, que a LC remete ao regulamento).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Criterio_Uso_Preponderante` | identificador | Chave da linha. |
| `Codigo_Criterio` | código (10) --- identidade | `UP-01` a `UP-21` na carga inicial. |
| `ID_Grupo_Criterio` | referência (`Cad_Classe_Sistema`, domínio = `grupo_criterio_uso_preponderante`) | `bem_art57_i` (§ 3º, I a III), `beneficio_empregado` (§ 3º, IV; Decreto, art. 63, § 1º), `criterio_regulamento` (§ 3º, V; Decreto, art. 63, § 2º) e `servico_recreativo` (Decreto, art. 62, parágrafo único, IV). Domínio aberto, com vigência. |
| `Descricao` | texto | O que o critério diz, em palavras do dicionário. |
| `Tipo_Item_Alcancado` | enumeração {bem, servico, ambos} | |
| `Aplica_Art57_Par3` | booleano | O critério exclui o item do uso pessoal do art. 57. |
| `Aplica_Art5_Par8` | booleano | O critério vale também para a exceção do § 8º do art. 5º. Só os grupos de benefício a empregado e de critério do regulamento (a LC remete aos incisos IV e V do § 3º). |
| `Exige_Comercializacao_Ou_Insumo` | booleano | O bem é comercializado ou usado na fabricação de bens a comercializar (§ 3º, I, e I do parágrafo único do art. 62). |
| `Exige_Atividade_Preponderante_Do_Adquirente` | booleano | A atividade preponderante do adquirente é a do bem ou serviço (empresa de segurança; prestador do mesmo serviço). O Motor lê o CNAE da empresa e o usuário confirma. |
| `Exige_Uso_Exclusivo_No_Estabelecimento_Do_Cliente` | booleano | Usado exclusivamente em estabelecimento físico pelos clientes. |
| `Exige_Fornecimento_Oneroso_A_Clientes` | booleano | Serviço fornecido onerosamente aos clientes (Decreto, art. 62, parágrafo único, IV, b). |
| `Exige_Uso_No_Estabelecimento_Do_Contribuinte` | booleano | Disponibilizado no estabelecimento do contribuinte (alimentação, saúde, creche). |
| `Exige_Durante_Jornada` | booleano | Durante a jornada de trabalho. |
| `Exige_Acordo_Ou_Convencao_Coletiva` | booleano | Decorre de acordo ou convenção coletiva (o Decreto, no plano de saúde, diz "cláusula compulsória"). |
| `Meses_Apos_Fim_Acordo` | número, opcional | Janela depois do fim do acordo (6, no plano de saúde; Decreto, art. 63, § 5º). |
| `Exige_Oferta_A_Todos_Empregados` | booleano | Benefício educacional oferecido a todos, com diferenciação permitida só a favor dos de menor renda ou maior núcleo familiar. |
| `Exige_Compatibilidade_Funcao_E_Quantidade` | booleano | As características e a quantidade do bem são compatíveis com as funções do empregado (veículo, informática, comunicação, transporte, telefonia, dados). |
| `Percentual_Desconto_Maximo` | número, opcional | Desconto especial a pessoas do inciso II do caput: até 25% (Decreto, art. 63, § 2º, IV, b). |
| `Exige_Preco_Nao_Inferior_Custo` | booleano | Revenda de bem material: preço não inferior ao custo de aquisição (Decreto, art. 63, § 2º, IV, a). |
| `Credito_Igual_Debito_Fornecedor` | booleano | O crédito do adquirente é igual ao débito do fornecedor, apurado e extinto no regime específico de planos de saúde ou de serviços financeiros (plano de saúde e vales). Liga ao B0b-2 e ao B4. |
| `Origem_Regra` | enumeração {lei, decreto, ato_conjunto} | De onde vem o critério. O que só o Decreto traz vai para o contador. |
| `Fundamento_Legal` | texto | Os dois artigos, LC e Decreto. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória. |
| `ID_Instancia_Aprovacao` | referência (`Mov_Aprovacao_Instancia`), opcional | A validação. |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Convenção da Fase 0 (31/12/9999 quando em aberto). |

**Ato conjunto.** O inciso V do § 2º do art. 63 do Decreto manda listar outros critérios em ato conjunto da RFB e do CGIBS. O catálogo aceita a linha nova sem alterar a tabela (`Origem_Regra = ato_conjunto`); **não há carga** até o ato existir.

### 4.3 Entidades novas: `Cad_Regra_Uso_Consumo_Pessoal` e `Cad_Regra_Uso_Consumo_Pessoal_Codigo`

**`Cad_Regra_Uso_Consumo_Pessoal`** guarda as **hipóteses** do art. 57 (12 linhas na carga, Anexo C). **Tem vigência.**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Uso_Consumo_Pessoal` | identificador | Chave da linha. |
| `ID_Hipotese_Uso_Pessoal` | referência (`Cad_Classe_Sistema`, domínio = `hipotese_uso_consumo_pessoal`) --- identidade | joias, obras de arte, bebidas alcoólicas, derivados do tabaco, armas e munições, recreativos, esportivos e estéticos, relacionados (alínea g), fornecido a pessoa do inciso II, imóvel residencial, veículo, *family office* e pessoa física contribuinte fora da atividade. Domínio aberto. |
| `Tipo_Item_Alcancado` | enumeração {bem, servico, ambos} | |
| `Classifica_Por` | enumeração {codigo_ncm_nbs, destinatario, natureza_do_bem, perfil_da_empresa} | Como o Motor reconhece a hipótese: pelos códigos do filho (alíneas a a f), pelo destinatário (inciso II), pelo tipo de bem (imóvel e veículo) ou pelo perfil (*family office*). |
| `Admite_Excecao_Preponderancia` | booleano | A hipótese admite os critérios do catálogo (§ 3º). |
| `Origem_Regra` | enumeração {lei, decreto, ato_conjunto} | |
| `Fundamento_Legal` | texto | LC e Decreto. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

**`Cad_Regra_Uso_Consumo_Pessoal_Codigo`** (filho 1:N) guarda os códigos NCM ou NBS que o Motor usa para **sugerir** a hipótese.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Codigo` | identificador | |
| `ID_Regra_Uso_Consumo_Pessoal` | referência (`Cad_Regra_Uso_Consumo_Pessoal`) | A hipótese. |
| `Tipo_Codigo` | enumeração {ncm, nbs} | |
| `Prefixo_Codigo` | código (10) | Prefixo do código (capítulo, posição ou código inteiro). |
| `Situacao_Dado` | enumeração {provisorio, validado} | |

A lista de partida está no Anexo C e é **só uma proposta**: capítulos 71, 97 e 93, e posições de bebidas e de tabaco. O contador valida e ajusta (por exemplo, o álcool etílico da posição 22.07) e preenche a lista dos bens e serviços recreativos, esportivos e estéticos, que não tem NCM natural (Q156-C1). O Motor **sugere**; quem classifica é o usuário, com a ação `aprovar`.

### 4.4 Entidade nova: `Mov_Uso_Consumo_Pessoal_Item` (registro por item da aquisição)

Uma linha por item adquirido que o Motor sugeriu ou o usuário classificou, com o resultado, o crédito e o estorno. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Uso_Consumo_Pessoal_Item` | identificador | |
| `ID_Empresa` | referência (`Cad_Empresa`) | O contribuinte. |
| `ID_Item_Nota_Entrada` | referência (`Mov_Nota_Fiscal_Entrada_Item`), opcional | A aquisição, quando a nota está no ERP. |
| `Chave_Dfe_Aquisicao` | código (até 50), opcional | A chave do documento de aquisição, quando a nota não está no ERP. Um dos dois é obrigatório, salvo no estorno por ordem cronológica. |
| `Data_Aquisicao` | data | |
| `ID_Regra_Uso_Consumo_Pessoal` | referência (`Cad_Regra_Uso_Consumo_Pessoal`), opcional | A hipótese do art. 57. |
| `Resultado_Classificacao` | enumeração {uso_consumo_pessoal, preponderante_atividade, a_confirmar} | `a_confirmar` é o estado inicial da sugestão do Motor. |
| `ID_Criterio_Uso_Preponderante` | referência (`Cad_Criterio_Uso_Preponderante`), opcional | Obrigatório quando o resultado é `preponderante_atividade`. |
| `Origem_Classificacao` | enumeração {sugerido_motor, informado_usuario} | |
| `ID_Usuario_Confirmacao` | referência (`Cad_Usuario`), opcional | Exige a ação `aprovar`. |
| `Data_Hora_Confirmacao` | data/hora, opcional | |
| `ID_Participante_Destinatario` | referência (`Cad_Participante`), opcional | A pessoa física destinatária (art. 64, § 1º, II do Decreto). Sem ela, e sendo uso pessoal, a geração **avisa**. |
| `Quantidade` | número, opcional | Para o estorno proporcional. |
| `Credito_Ja_Apropriado` | booleano | Verdadeiro quando o crédito já foi tomado antes da classificação; só então há estorno. |
| `ID_Credito_Fiscal` | referência (`Mov_Credito_Fiscal`), opcional | O crédito a estornar. |
| `Estorno_Por_Ordem_Cronologica` | booleano | Verdadeiro quando não se identifica a aquisição e o valor sai da mais recente para a mais antiga (Decreto, art. 64, § 2º). |
| `Valor_Cbs_Credito_Estornar` | número, opcional | O valor da CBS a estornar (Decreto, art. 64, § 1º, I). |
| `Valor_Ibs_Credito_Estornar` | número, opcional | O do IBS, quando o regulamento do CGIBS vier. |
| `Valor_Acrescimos` | número, opcional | Acréscimos do art. 27, §§ 2º a 4º do Decreto, calculados pelo parâmetro do B0a (documento 157). |
| `ID_Documento_Fiscal_Estorno` | referência (`Mov_Documento_Fiscal`), opcional | O documento fiscal vinculado ao de aquisição. O modelo e o evento **dependem de ato conjunto** (Decreto, arts. 112 e 116). |
| `Status` | enumeração {calculado, lancado, cancelado} | `lancado` quando o estorno entrou na apuração. |

### 4.5 Entidade nova: `Mov_Uso_Consumo_Pessoal_Alienacao` (art. 57, § 9º)

Registra a exclusão da base na venda de bem que não permitiu crédito. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Alienacao` | identificador | |
| `ID_Uso_Consumo_Pessoal_Item` | referência (`Mov_Uso_Consumo_Pessoal_Item`) | O bem adquirido sem direito a crédito. |
| `ID_Item_Nota_Saida` | referência (`Mov_Nota_Fiscal_Saida_Item`) | O item da venda. |
| `Identificacao_Bem` | texto | A identificação inequívoca do bem (número de série, chassi, matrícula ou equivalente). O Decreto exige que seja possível identificar sem dúvida. |
| `Valor_Aquisicao` | número | Valor de aquisição do bem. |
| `Valor_Alienacao` | número | Valor da venda. |
| `Valor_Exclusao_Base` | número | O menor entre os dois, gravado (como no bem usado, D-N174). Alimenta a base especial do capítulo 5. |
| `Elegivel` | booleano | Falso quando alguma condição não vale. |
| `ID_Motivo_Inelegibilidade` | referência (`Cad_Classe_Sistema`, domínio = `motivo_inelegibilidade_alienacao_uso_pessoal`), opcional | Obrigatório quando `Elegivel` é falso: `sem_identificacao_inequivoca`, `bem_permitiu_credito` ou `nao_era_uso_pessoal`. |

### 4.6 Outras alterações do capítulo

- **`Cad_Empresa_Perfil_Fiscal`:** campo novo `Atividade_Principal_Family_Office` (booleano, opcional). Verdadeiro quando a atividade principal da sociedade é a gestão de bens e ativos financeiros de pessoas físicas (art. 57, § 2º; Decreto, art. 63, § 4º). Vazio quer dizer que a empresa não declarou. A hipótese de *family office* da carga só vale com ele verdadeiro.
- **`Mov_Estoque_Abertura_Cbs_Item` (só texto):** a descrição de `ID_Motivo_Inelegibilidade` passa a citar o art. 57 **com as alterações da LC 227** e os arts. 62 a 64 do Decreto.

### 4.7 O que o art. 57 deixa sem desenho

- **Rateio de bens de uso misto:** o Decreto usa "preponderantemente" e não prevê rateio. Não crio campo.
- **Prazo do documento fiscal de estorno:** vale a regra geral dos ajustes (Decreto, art. 44, §§ 1º, 2º e 6º). O prazo próprio não existe.
- **Modelo e evento do documento vinculado:** dependem do ato conjunto; o campo `ID_Documento_Fiscal_Estorno` espera.

## 5. Desenho do art. 12: base de cálculo

### 5.1 O que o texto pede

A LC 214 (art. 12) diz que a base é o **valor da operação**, "o valor integral cobrado pelo fornecedor a qualquer título" (§ 1º), com seis parcelas que integram (acréscimos de ajuste, juros e multas, descontos **condicionais**, transporte cobrado, tributos e preços públicos, demais importâncias), e que **não integram** (§ 2º) o próprio IBS e CBS, o IPI, os descontos **incondicionais**, os reembolsos por conta e ordem com documento em nome do terceiro, o ICMS, o ISS, o PIS e a Cofins de 2026 a 2032, e a COSIP. O § 3º define desconto incondicional: o que consta do documento fiscal e não depende de evento posterior. O § 4º manda usar o **valor de mercado** quando falta o valor, o valor é indeterminado, não é em dinheiro ou a operação é entre partes relacionadas (art. 5º, IV). Os §§ 5º a 8º tratam de moeda estrangeira, derivativos fora do mercado, devolução com a mesma base e transporte internacional de passageiros (metade do valor se ida e volta forem vendidas juntas). **A LC 227 acrescentou o § 9º**: na compra de energia elétrica multilateral, a base é a liquidação financeira da CCEE, na participação proporcional dos estabelecimentos. Os incisos V e VI do § 2º **não** foram alterados pela LC 227 (conferi no texto original do DOU).

O Decreto regulamenta o art. 12 nos **arts. 13 e 14**: fixa a taxa de câmbio (PTAX de venda do dólar do dia anterior ao fato gerador, última taxa disponível, regra para outras moedas e para moeda sem cotação; art. 13, § 4º), acrescenta a **dação em pagamento** (art. 13, § 9º, sem equivalente na LC consolidada) e traz o **método do valor de mercado** (art. 14): operações dos últimos três meses com seis critérios de comparação (§ 1º), critérios sucessivos (§ 3º: operações anteriores até um ano, custo mais lucro bruto, custo mais despesas indispensáveis), bolsa (§ 4º), ativo virtual (§ 5º), permuta (§ 6º) e preço de aquisição para o brinde (§ 8º). A **forma simplificada** e a **memória de cálculo** ficam para ato conjunto (§ 7º).

### 5.2 Entidade nova: `Cad_Regra_Base_Calculo_Cbs` (regra de composição da base)

É o `Cad_Regra_Base_Calculo_Cbs` que o B0a-1 prometia. Uma linha por componente da base. **Tem vigência** (a exclusão do ICMS, ISS, PIS e Cofins só vale de 01/01/2026 a 31/12/2032; vira a janela da linha). A carga tem **19 linhas** (Anexo D). Vale para o IBS e a CBS: a lei é a mesma e o Decreto só traz a CBS; a coluna `Aplica_Ibs` deixa o IBS ligado quando o regulamento do CGIBS vier (Q156-12).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Base_Calculo` | identificador | |
| `ID_Componente_Base` | referência (`Cad_Classe_Sistema`, domínio = `componente_base_calculo_ibs_cbs`) --- identidade | Acréscimos de ajuste, juros e multas, desconto condicional, transporte cobrado, tributos e preços públicos, outras importâncias, dação em pagamento, ganho em derivativo, IBS e CBS, IPI, desconto incondicional, reembolso por conta e ordem, tributos da transição, COSIP, transporte internacional, energia da CCEE, alienação de bem sem crédito, valor de mercado e devolução. Domínio aberto. |
| `Efeito_Na_Base` | enumeração {integra, exclui, substitui, reduz_percentual, repete_base_original} | `substitui` é o valor de mercado e a liquidação da CCEE; `reduz_percentual` é a metade do transporte internacional; `repete_base_original` é a devolução (§ 7º). |
| `Percentual_Reducao` | número, opcional | 50, no transporte internacional (§ 8º). |
| `Exige_Constar_No_Documento_Fiscal` | booleano | Desconto incondicional (§ 3º). |
| `Exige_Sem_Evento_Posterior` | booleano | Idem: não depende de evento posterior. |
| `Exige_Documento_Em_Nome_Terceiro` | booleano | Reembolso por conta e ordem (§ 2º, IV). |
| `Aplica_Ibs` | booleano | A linha vale para o IBS. A carga nasce `verdadeiro` onde a LC fala em "IBS e CBS" e `falso` onde só o Decreto fala da CBS. |
| `Aplica_Cbs` | booleano | A linha vale para a CBS. |
| `Origem_Regra` | enumeração {lei, decreto, ato_conjunto} | |
| `Fundamento_Legal` | texto | LC (art. 12) e Decreto (arts. 13 e 14). |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como no capítulo 4 | |

### 5.3 Entidades novas: valor de mercado

**`Cad_Regra_Valor_Mercado`** (catálogo com vigência) guarda os **métodos** do Decreto, na ordem em que valem. A carga tem 8 linhas (Anexo E).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Valor_Mercado` | identificador | |
| `ID_Metodo_Valor_Mercado` | referência (`Cad_Classe_Sistema`, domínio = `metodo_valor_mercado`) --- identidade | operações recentes, operações anteriores, custo mais lucro bruto, custo mais despesas, cotação de bolsa, cotação de ativo virtual, valor do bem recebido em permuta e preço de aquisição (brinde). Domínio aberto. |
| `Ordem_Aplicacao` | número | Os critérios do § 3º do art. 14 são **sucessivos**; a ordem é parâmetro. |
| `Periodo_Maximo_Meses` | número, opcional | 3 nas operações recentes (§ 1º); 12 nas anteriores (§ 3º, I, "preferencialmente"). |
| `Exige_Criterios_Comparacao` | booleano | Pede os seis critérios do § 1º: natureza e qualidade, quantidade, condições de pagamento, prazo, mercado geográfico e demais circunstâncias. |
| `Exige_Escrita_Contabil` | booleano | Custo mais lucro bruto "apurado com base na escrita contábil ou fiscal". |
| `Depende_De_Ato_Conjunto` | booleano | Bolsa e ativo virtual: as bolsas e as prestadoras são definidas em ato conjunto (§§ 4º e 5º). |
| `Fundamento_Legal` | texto | LC e Decreto. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

**`Mov_Valor_Mercado_Apuracao`** é a apuração de um valor de mercado, com a memória de cálculo. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Apuracao_Valor_Mercado` | identificador | |
| `ID_Empresa` | referência (`Cad_Empresa`) | |
| `ID_Item_Origem` | referência genérica, opcional | O item da nota, o título ou o documento a que o valor se refere. |
| `ID_Produto_Servico` | referência (`Cad_Produto_Servico`) | |
| `ID_Hipotese_Valor_Mercado` | referência (`Cad_Classe_Sistema`, domínio = `hipotese_valor_mercado`) | falta de valor, operação sem valor determinado, valor não em dinheiro, parte relacionada (art. 5º, IV), fornecimento do art. 5º, I, brinde e permuta. |
| `ID_Regra_Valor_Mercado` | referência (`Cad_Regra_Valor_Mercado`) | O método aplicado. |
| `Data_Referencia` | data | O fato gerador. |
| `Quantidade` | número | O valor total de mercado sai de quantidade vezes o unitário e não é gravado. |
| `Valor_Mercado_Unitario` | número | |
| `Periodo_Amostra_Inicio`, `Periodo_Amostra_Fim` | data, opcionais | O período das operações comparadas. |
| `Valor_Custo_Total` | número, opcional | Custo direto e indireto, nos métodos de custo. |
| `Percentual_Lucro_Bruto` | número, opcional | No método custo mais lucro bruto. |
| `Valor_Despesas_Indispensaveis` | número, opcional | No método custo mais despesas. |
| `Fonte_Cotacao` | texto, opcional | A bolsa ou a prestadora de ativos virtuais. |
| `Criterios_Considerados` | texto, opcional | Quais dos seis critérios do § 1º foram usados. |
| `Memoria_Calculo` | texto, opcional | A memória. **A forma definitiva depende de ato conjunto** (art. 14, § 7º, IV); até lá é texto. |
| `Situacao` | enumeração {calculado, confirmado, substituido} | |
| `ID_Usuario_Confirmacao` | referência (`Cad_Usuario`), opcional | Exige a ação `aprovar`. |
| `Data_Hora_Confirmacao` | data/hora, opcional | |

**`Mov_Valor_Mercado_Comparavel`** (filho 1:N) guarda as operações comparadas.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Comparavel` | identificador | |
| `ID_Apuracao_Valor_Mercado` | referência (`Mov_Valor_Mercado_Apuracao`) | |
| `Origem_Comparavel` | enumeração {operacao_propria, cotacao_externa, informado_usuario} | As operações de **terceiros** ficam na base da administração tributária (art. 14, § 2º); o contribuinte só tem as suas e o que informar. |
| `ID_Documento_Fiscal` | referência (`Mov_Documento_Fiscal`), opcional | A nota da operação própria. |
| `Data_Operacao` | data | |
| `Quantidade` | número | |
| `Valor_Unitario` | número | |
| `Parte_Nao_Relacionada` | booleano | A contraparte não é parte relacionada (a LC compara com "partes não relacionadas"). |
| `Descricao` | texto, opcional | |

**Imóveis** ficam fora: o art. 364 do Decreto (valor de referência do Sinter) é do B0a-2 (`Cad_Valor_Mercado_Locacao_Parametro`, documento 157).

### 5.4 Entidade nova: `Mov_Apuracao_Tributo_Item_Base_Especial`

As parcelas que **não vêm do campo da nota** (valor de mercado, ganho em derivativo, dação em pagamento, metade do transporte internacional, liquidação da CCEE, exclusão da alienação do art. 57, § 9º) entram como linha filha da apuração do item, apontando a regra da base. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Base_Especial` | identificador | |
| `ID_Apuracao_Tributo_Item` | referência (`Mov_Apuracao_Tributo_Item`) | A linha de apuração (item e tributo). |
| `ID_Regra_Base_Calculo` | referência (`Cad_Regra_Base_Calculo_Cbs`) | A regra e a versão aplicadas. |
| `Valor_Ajuste` | número | Com sinal: positivo integra, negativo exclui. |
| `Percentual_Aplicado` | número, opcional | 50, no transporte internacional. |
| `ID_Origem` | referência genérica, opcional | A apuração de valor de mercado, a alienação do art. 57 ou a liquidação da CCEE. |
| `Observacao` | texto, opcional | Para o derivativo e a dação, que não têm entidade de origem no dicionário. O Decreto não fixa critério para dizer que o derivativo está "fora de condições de mercado" (Q156-C4). |

### 5.5 Entidade nova: `Cad_Regra_Conversao_Cambial_Base` e campos nos documentos

**`Cad_Regra_Conversao_Cambial_Base`** (parâmetro com vigência) diz como converter o valor em moeda estrangeira para a base.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Conversao_Cambial` | identificador | |
| `Aplica_Em` | enumeração {operacao_geral, importacao_bens_materiais} | A importação de bens usa a taxa do Imposto de Importação, sem ajuste posterior (Decreto, art. 81); é do B1. |
| `Tipo_Taxa` | enumeração {ptax_venda, taxa_imposto_importacao} | |
| `Defasagem_Dias_Fato_Gerador` | número | -1: o dia imediatamente anterior ao fato gerador (Decreto, art. 13, § 4º, I). |
| `Usa_Ultima_Taxa_Disponivel` | booleano | Na falta de divulgação (inciso II). |
| `Converte_Via_Dolar` | booleano | Moeda sem cotação no País: converte para dólar e depois aplica a regra (inciso IV). |
| `ID_Moeda_Intermediaria` | referência (`Cad_Moeda`), opcional | USD. |
| `Fundamento_Legal` | texto | LC, art. 12, § 5º; Decreto, art. 13, § 4º. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

A série de cotação já existe (`Cad_Serie_Cotacao`, tipo taxa de câmbio, fonte Banco Central). O que falta é a nota guardar a taxa usada.

**Variação cambial: onde fica cada parte (regra de Alberto na Q156-8, 04/11/2026).** A nota de saída e a DPS guardam o valor **convertido na data do fato gerador**, pela taxa da regra acima; esse é o valor da venda e o que forma a base. A **variação cambial da venda é esse valor convertido na data**: a nota não calcula nem guarda variação posterior. A variação do **recebimento ou do pagamento** vem da **baixa do contas a pagar e receber**: `Mov_Titulo_Baixa` com a `Taxa_Cambio` do contrato de câmbio (documentos 101 e 121), que lança a variação cambial realizada no lote da baixa. A taxa do contrato **não volta à nota** e **não muda a base** do IBS e da CBS. Sem campo novo por causa desta regra.

**`Mov_Nota_Fiscal_Saida` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Moeda_Operacao` | referência (`Cad_Moeda`), opcional | A moeda em que a operação foi contratada, quando não é o real. |
| `Valor_Operacao_Moeda` | número, opcional | O valor na moeda estrangeira. |
| `Taxa_Cambio_Base` | número, opcional | A taxa aplicada à base, pela regra acima. |
| `Data_Cotacao_Base` | data, opcional | A data da cotação (o dia anterior ao fato gerador, ou a última disponível). |
| `ID_Serie_Cotacao_Base` | referência (`Cad_Serie_Cotacao`), opcional | A série usada. |

**`Mov_Nfse_Dps` (altera)**: `Taxa_Cambio_Base`, `Data_Cotacao_Base` e `ID_Serie_Cotacao_Base`, com a mesma descrição. A DPS já tem `Valor_Servico_Moeda` e a moeda.

### 5.6 Entidade nova: `Mov_Energia_Ccee_Liquidacao` (art. 12, § 9º)

Registra a liquidação financeira da CCEE que serve de base na compra de energia elétrica multilateral. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Energia_Ccee_Liquidacao` | identificador | |
| `ID_Empresa` | referência (`Cad_Empresa`) | O agente. |
| `ID_Filial` | referência (`Cad_Filial`) | O estabelecimento do agente (ou do representado). |
| `ID_Participante_Representado` | referência (`Cad_Participante`), opcional | O representado, quando o agente atua por outros. |
| `ID_Participante_Ccee` | referência (`Cad_Participante`) | A Câmara de Comercialização de Energia Elétrica. |
| `Competencia` | competência | |
| `Data_Liquidacao` | data | |
| `Valor_Liquidacao_Financeira` | número | O valor apurado pela CCEE. |
| `Percentual_Participacao_Estabelecimento` | número | A participação proporcional do estabelecimento (Decreto, art. 13, § 8º). A base do estabelecimento sai do valor vezes o percentual e não é gravada. |
| `Posicao_Liquidacao` | enumeração {devedora, credora} | O local da operação é o estabelecimento do agente na posição devedora (Decreto, art. 12, § 8º). |

O domínio `qualificacao_cbs` de `Cad_Participante_Qualificacao_Cbs` ganha o valor `agente_ccee` (31º tipo).

### 5.7 Descontos condicionais e incondicionais nas notas

O item da nota de produto (entrada e saída) tem um só `Valor_Desconto_Item`; a NFS-e já separa os dois (`vDescCond` e `vDescIncond`). A lei trata os dois de forma oposta: o incondicional **sai** da base; o condicional **integra**. Proponho um campo novo, **`Valor_Desconto_Condicional_Item`** (número, opcional), em `Mov_Nota_Fiscal_Saida_Item` e em `Mov_Nota_Fiscal_Entrada_Item`: o desconto concedido sob condição, que **não** reduz a base. O `Valor_Desconto_Item` passa a significar só o incondicional (que consta do documento e não depende de evento posterior). Não sei se o leiaute da NF-e separa os dois; se não separar, o campo vira controle do ERP (Q156-E1).

### 5.8 O que o art. 12 deixa sem desenho

- **Derivativo fora de condições de mercado:** só a linha `Observacao` da base especial. Não há critério numérico no Decreto (Q156-C4).
- **Forma simplificada do valor de mercado e a obrigação acessória:** ato conjunto (art. 14, § 7º, III).
- **Valor "notoriamente inferior ao de mercado" (arbitramento, art. 16 do Decreto):** não é art. 12; vai para o B0a.

## 6. O que entra no próximo "consolidar"

**13 entidades novas**, todas na Contabilidade & Fiscal.

| Entidade | Tipo | Vigência | Capítulo |
|---|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item_Equiparada` | extensão 1:1 do item de saída | não | 3 |
| `Cad_Criterio_Uso_Preponderante` | catálogo (21 linhas) | sim | 4 |
| `Cad_Regra_Uso_Consumo_Pessoal` | catálogo (12 linhas) | sim | 4 |
| `Cad_Regra_Uso_Consumo_Pessoal_Codigo` | filho 1:N (códigos NCM e NBS) | não | 4 |
| `Mov_Uso_Consumo_Pessoal_Item` | registro por item da aquisição | não | 4 |
| `Mov_Uso_Consumo_Pessoal_Alienacao` | filho da alienação (§ 9º) | não | 4 |
| `Cad_Regra_Base_Calculo_Cbs` | catálogo (19 linhas) | sim | 5 |
| `Cad_Regra_Valor_Mercado` | catálogo (8 linhas) | sim | 5 |
| `Mov_Valor_Mercado_Apuracao` | apuração com memória | não | 5 |
| `Mov_Valor_Mercado_Comparavel` | filho 1:N da apuração | não | 5 |
| `Mov_Apuracao_Tributo_Item_Base_Especial` | filho da apuração do item | não | 5 |
| `Cad_Regra_Conversao_Cambial_Base` | parâmetro (2 linhas) | sim | 5 |
| `Mov_Energia_Ccee_Liquidacao` | liquidação da CCEE | não | 5 |

**9 entidades alteradas.**

| Entidade | O que muda |
|---|---|
| `Cad_Regra_Operacao_Equiparada_Cbs` | seis colunas novas, dois valores novos no domínio do tipo, fundamento com LC e Decreto, duas linhas novas de carga |
| `Mov_Nota_Fiscal_Saida_Item` | valor `valor_inferior_mercado` em `Tipo_Onerosidade`; `Valor_Desconto_Condicional_Item` |
| `Mov_Nota_Fiscal_Entrada_Item` | `Valor_Desconto_Condicional_Item` |
| `Mov_Nota_Fiscal_Saida` | cinco campos de moeda e taxa da base |
| `Mov_Nfse_Dps` | três campos de taxa da base |
| `Cad_Empresa_Perfil_Fiscal` | `Atividade_Principal_Family_Office` |
| `Cad_Participante_Qualificacao_Cbs` | valor `agente_ccee` no domínio `qualificacao_cbs` |
| `Cad_Participante` | só o texto de `Regra_Fornecimento_Gratuito_Cbs` |
| `Mov_Estoque_Abertura_Cbs_Item` | só o texto de `ID_Motivo_Inelegibilidade` |

**Domínios novos** em `Cad_Classe_Sistema`: `grupo_criterio_uso_preponderante`, `hipotese_uso_consumo_pessoal`, `motivo_inelegibilidade_alienacao_uso_pessoal`, `componente_base_calculo_ibs_cbs`, `metodo_valor_mercado` e `hipotese_valor_mercado`. **Valores novos** em domínios existentes: `tipo_operacao_equiparada` (dois) e `qualificacao_cbs` (um).

**Cargas provisórias:** 21 critérios (Anexo A), 8 linhas da regra de operação equiparada (Anexo B, duas novas), 12 hipóteses e a lista de códigos de partida (Anexo C), 19 componentes da base (Anexo D), 8 métodos de valor de mercado (Anexo E) e 2 regras de conversão cambial. A contagem de comandos do T-SQL e dos scripts de carga é refeita na consolidação.

**Correções de texto que a consolidação faz:** (1) a nota "não foi conferida" sobre o brinde a preço de aquisição, na D-N285 e em `Cad_Regra_Operacao_Equiparada_Cbs`, passa a citar o art. 14, § 8º do Decreto; (2) os documentos 94 e 115 passam a dizer que "arts. 11, 13 e 57 a 64" do B0a-1 são do Decreto; (3) a leitura do documento 138 de que a D-N290 conflita com a LC 227 é substituída pela da seção 1.

## 7. Perguntas

*Respondidas "Sim" por Alberto em 04/11/2026 (Q156-1 a Q156-15). Na Q156-8 ele fixou a regra do câmbio da seção 5.5: a variação cambial da venda é o valor convertido na data; a da baixa vem da baixa do contas a pagar e receber, com a taxa do contrato de câmbio. O texto abaixo é o da proposta.*

### 7.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q156-1** | Mantém a D-N290 como está (regra no cadastro do participante, categoria do beneficiário no `Fundamento` em texto, sem entidade de parentesco), agora que a LC 227 nomeia cônjuges, companheiros e parentes até o 3º grau? | Sim |
| **Q156-2** | "Valor inferior ao de mercado" entra como valor novo de `Tipo_Onerosidade` e pela extensão 1:1 `Mov_Nota_Fiscal_Saida_Item_Equiparada`, em vez de campos soltos no item? | Sim |
| **Q156-3** | Um catálogo único de critérios de uso preponderante (`Cad_Criterio_Uso_Preponderante`, 21 linhas provisórias) serve ao art. 57, § 3º e ao art. 5º, § 8º? | Sim |
| **Q156-4** | As hipóteses do art. 57 e os códigos NCM e NBS de partida ficam em duas tabelas com vigência, e o Motor só **sugere** (o usuário confirma com `aprovar`, sem bloqueio)? | Sim |
| **Q156-5** | O estorno do uso pessoal fica em `Mov_Uso_Consumo_Pessoal_Item` (documento fiscal vinculado, ordem cronológica e acréscimos), e a exclusão da base do § 9º em `Mov_Uso_Consumo_Pessoal_Alienacao`; o documento 157 reaproveita em vez de criar outro estorno? | Sim |
| **Q156-6** | A base de cálculo ganha `Cad_Regra_Base_Calculo_Cbs` (19 componentes com vigência) e a linha filha `Mov_Apuracao_Tributo_Item_Base_Especial` para o que não vem da nota? | Sim |
| **Q156-7** | O valor de mercado fica em três entidades (método, apuração e comparáveis), com a memória de cálculo em **texto** até o ato conjunto definir a forma? | Sim |
| **Q156-8** | A conversão cambial da base vira parâmetro (`Cad_Regra_Conversao_Cambial_Base`) e a nota de saída e a DPS guardam a taxa usada? | Sim |
| **Q156-9** | A liquidação da CCEE ganha `Mov_Energia_Ccee_Liquidacao` e o valor `agente_ccee` em `qualificacao_cbs`, mesmo que poucos clientes usem? (o ERP não limita o tipo de cliente) | Sim |
| **Q156-10** | A pessoa física contribuinte fora da atividade (Decreto, art. 4º, § 6º, depois que a LC 227 revogou o § 4º do art. 57) entra como hipótese 12 da carga, provisória, para o contador confirmar? | Sim |
| **Q156-11** | O *family office* entra como campo do perfil fiscal da empresa (`Atividade_Principal_Family_Office`)? | Sim |
| **Q156-12** | As colunas `Aplica_Ibs` e `Aplica_Cbs` em `Cad_Regra_Base_Calculo_Cbs` ficam, para o IBS ser ligado quando o regulamento do CGIBS vier? | Sim |
| **Q156-13** | `Valor_Desconto_Condicional_Item` entra nas notas de entrada e saída, e `Valor_Desconto_Item` passa a ser só o incondicional? | Sim |
| **Q156-14** | O § 7º e o § 10 do art. 5º, o inciso V do § 2º do art. 63 do Decreto e a forma simplificada do valor de mercado ficam como **pendência sem desenho** (só o gancho do § 7º), até o regulamento ou o ato conjunto existir? | Sim |
| **Q156-15** | Posso aplicar tudo isto no seu próximo "consolidar", junto com os documentos 164 e 168? | Sim |

**Duas respostas que li por ação e peço que confirme.** (a) **Q138-4:** li a ordem de trabalho que você escolheu (começar pelo 156) como "sim" ao desenho único dos arts. 5º, 57 e 12 antes do B0a-3. (b) **Q138-7:** os arts. 5º, 6º, 12 e 57 foram relidos direto no texto consolidado, então a reextração desses artigos não é mais necessária; os demais artigos mal extraídos (14, 22, 28, 41, 59, 60, 195, 243 e 271) seguem para o documento 159.

### 7.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q156-C1** | Validar e ajustar a lista de partida de NCM e NBS do art. 57 (capítulos 71, 97 e 93; posições de bebidas e de tabaco) e preencher a dos bens e serviços recreativos, esportivos e estéticos | Lista do Anexo C, provisória |
| **Q156-C2** | O Decreto vai além do texto da LC em três pontos: critérios para **serviços** recreativos, esportivos e estéticos (art. 62, parágrafo único, IV), **locação** de imóvel residencial e de veículo (art. 63, § 3º) e janela de seis meses do plano de saúde (art. 63, § 5º). Valem como estão? | Valem, com `Origem_Regra = decreto` |
| **Q156-C3** | Quando o bem de uso pessoal teve o crédito **estornado** depois, ele "não permitiu a apropriação de crédito" para a exclusão do § 9º? | Não: `bem_permitiu_credito` vale também depois do estorno |
| **Q156-C4** | Qual critério numérico diz que um derivativo está "fora de condições de mercado" (art. 12, § 6º)? | Sem critério; registro manual |

### 7.3 Para a equipe

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q156-E1** | O leiaute da NF-e (NT 2025.002 e as seguintes) separa o desconto condicional do incondicional no item? | Se não separar, `Valor_Desconto_Condicional_Item` é controle do ERP e não vai no XML |

## 8. Limites

- **Li os arts. 5º, 12 e 57 da LC 214 consolidada e os arts. 4º, 5º, 6º, 13, 14, 62, 63 e 64 do Decreto**, mais os artigos que eles citam (44, 48, 81, 112 a 116, 364). Não li as demais regras que dependem deles.
- **O art. 6º** (não incidência) só entrou no que toca ao art. 5º: doação com crédito, amostra grátis e retirada por sócio. O desenho completo do art. 6º, inclusive o novo inciso XII (contribuições associativas), vai para o documento 159.
- **Os Decretos 13.075 e 13.133** alteram o Decreto 12.955, mas nenhuma alteração toca os artigos acima (conferi no texto consolidado).
- **O estorno do uso pessoal** pode virar tipo do ajuste genérico do B0a-3 (documento 157). Se o 157 criar `Mov_Cbs_Ajuste_Operacao`, a consolidação liga as duas, sem duplicar o campo.
- **Os valores legais da carga** (25%, 31 dias, 50%, três e doze meses, seis meses) saíram do texto; o contador valida a carga inteira.
- **Nenhum campo deste documento foi visto por você.** Os nomes e as listas são meus até você responder.

## Anexo A. Carga provisória de `Cad_Criterio_Uso_Preponderante` (21 linhas)

Todas com `Situacao_Dado = provisorio`. "LC" é a LC 214 consolidada; "Dec." é o Decreto 12.955. `Art57` e `Art5§8` são as colunas `Aplica_Art57_Par3` e `Aplica_Art5_Par8`.

| Código | Grupo | O que diz | Tipo | Art57 | Art5§8 | Condições (colunas verdadeiras) | Fundamento | Origem |
|---|---|---|---|---|---|---|---|---|
| UP-01 | bem_art57_i | Bens das alíneas a a d do inciso I (joias, obras de arte, bebidas alcoólicas, tabaco) comercializados ou usados na fabricação de bens a comercializar | bem | sim | não | `Exige_Comercializacao_Ou_Insumo` | LC 57, § 3º, I; Dec. 62, p. único, I | lei |
| UP-02 | bem_art57_i | Armas e munições que cumpram o UP-01 | bem | sim | não | `Exige_Comercializacao_Ou_Insumo` | LC 57, § 3º, II; Dec. 62, p. único, II, a | lei |
| UP-03 | bem_art57_i | Armas e munições usadas por empresas de segurança | bem | sim | não | `Exige_Atividade_Preponderante_Do_Adquirente` | LC 57, § 3º, II; Dec. 62, p. único, II, b | lei |
| UP-04 | bem_art57_i | Bens recreativos, esportivos e estéticos que cumpram o UP-01 | bem | sim | não | `Exige_Comercializacao_Ou_Insumo` | LC 57, § 3º, III; Dec. 62, p. único, III, a | lei |
| UP-05 | bem_art57_i | Bens recreativos, esportivos e estéticos usados exclusivamente em estabelecimento físico pelos clientes | bem | sim | não | `Exige_Uso_Exclusivo_No_Estabelecimento_Do_Cliente` | LC 57, § 3º, III; Dec. 62, p. único, III, b | lei |
| UP-06 | servico_recreativo | Serviços recreativos, esportivos e estéticos adquiridos por quem tem esses serviços como atividade preponderante | serviço | sim | não | `Exige_Atividade_Preponderante_Do_Adquirente` | Dec. 62, p. único, IV, a | decreto |
| UP-07 | servico_recreativo | Serviços recreativos, esportivos e estéticos fornecidos onerosamente aos clientes | serviço | sim | não | `Exige_Fornecimento_Oneroso_A_Clientes` | Dec. 62, p. único, IV, b | decreto |
| UP-08 | servico_recreativo | Serviços recreativos, esportivos e estéticos fornecidos aos clientes exclusivamente no estabelecimento físico do adquirente | serviço | sim | não | `Exige_Uso_Exclusivo_No_Estabelecimento_Do_Cliente` | Dec. 62, p. único, IV, c | decreto |
| UP-09 | beneficio_empregado | Uniformes e fardamentos | bem | sim | sim | nenhuma | LC 57, § 3º, IV, a; Dec. 63, § 1º, I | lei |
| UP-10 | beneficio_empregado | Equipamentos de proteção individual | bem | sim | sim | nenhuma | LC 57, § 3º, IV, b; Dec. 63, § 1º, II | lei |
| UP-11 | beneficio_empregado | Alimentação e bebida não alcoólica disponibilizada no estabelecimento a empregados e administradores durante a jornada | ambos | sim | sim | `Exige_Uso_No_Estabelecimento_Do_Contribuinte`, `Exige_Durante_Jornada` | LC 57, § 3º, IV, c; Dec. 63, § 1º, III | lei |
| UP-12 | beneficio_empregado | Serviços de saúde disponibilizados no estabelecimento durante a jornada | serviço | sim | sim | `Exige_Uso_No_Estabelecimento_Do_Contribuinte`, `Exige_Durante_Jornada` | LC 57, § 3º, IV, d; Dec. 63, § 1º, IV | lei |
| UP-13 | beneficio_empregado | Serviços de creche disponibilizados no estabelecimento durante a jornada | serviço | sim | sim | `Exige_Uso_No_Estabelecimento_Do_Contribuinte`, `Exige_Durante_Jornada` | LC 57, § 3º, IV, e; Dec. 63, § 1º, V | lei |
| UP-14 | beneficio_empregado | Planos de assistência à saúde de empregados e dependentes por acordo ou convenção coletiva (cláusula compulsória, no Decreto); crédito igual ao débito do fornecedor | serviço | sim | sim | `Exige_Acordo_Ou_Convencao_Coletiva`, `Credito_Igual_Debito_Fornecedor`; `Meses_Apos_Fim_Acordo` = 6 | LC 57, § 3º, IV, f; Dec. 63, § 1º, VI e § 5º | lei (prazo: decreto) |
| UP-15 | beneficio_empregado | Vale-transporte, vale-refeição e vale-alimentação; crédito igual ao débito do fornecedor | serviço | sim | sim | `Credito_Igual_Debito_Fornecedor` | LC 57, § 3º, IV, h; Dec. 63, § 1º, VII | lei |
| UP-16 | beneficio_empregado | Benefícios educacionais a empregados e dependentes por acordo ou convenção coletiva, oferecidos a todos (diferenciação a favor dos de menor renda ou maior núcleo familiar) | serviço | sim | sim | `Exige_Acordo_Ou_Convencao_Coletiva`, `Exige_Oferta_A_Todos_Empregados` | LC 57, § 3º, IV, g; Dec. 63, § 1º, VIII | lei |
| UP-17 | criterio_regulamento | Fornecimento por obrigação legal ou regulamentar da legislação trabalhista | ambos | sim | sim | nenhuma | LC 57, § 3º, V; Dec. 63, § 2º, I | decreto |
| UP-18 | criterio_regulamento | Veículo, equipamento de informática e aparelho de comunicação a empregado para atividades estritamente vinculadas às funções | bem | sim | sim | `Exige_Compatibilidade_Funcao_E_Quantidade` | LC 57, § 3º, V; Dec. 63, § 2º, II | decreto |
| UP-19 | criterio_regulamento | Serviços de transporte, telefonia e conexão de dados custeados para empregados em atividades estritamente vinculadas às funções | serviço | sim | sim | `Exige_Compatibilidade_Funcao_E_Quantidade` | LC 57, § 3º, V; Dec. 63, § 2º, III | decreto |
| UP-20 | criterio_regulamento | Fornecimento às pessoas do inciso II, III ou IV do caput a valor inferior ao de mercado por desconto especial, até 25% | ambos | sim | sim | `Percentual_Desconto_Maximo` = 25 | LC 57, § 3º, V; Dec. 63, § 2º, IV, b | decreto |
| UP-21 | criterio_regulamento | Revenda de bem material às mesmas pessoas com preço não inferior ao custo de aquisição | bem | sim | sim | `Exige_Preco_Nao_Inferior_Custo` | LC 57, § 3º, V; Dec. 63, § 2º, IV, a | decreto |

O inciso V do § 2º do art. 63 do Decreto (outros critérios por ato conjunto) **não tem linha** até o ato existir.

## Anexo B. Carga provisória de `Cad_Regra_Operacao_Equiparada_Cbs` (8 linhas, 2 novas)

As linhas existentes (D-N285 a D-N290) ganham as colunas novas; os valores de `Tributa`, `ID_Efeito_Credito`, `ID_Criterio_Base` e as demais colunas anteriores **não mudam**. `Inferior` é `Alcanca_Valor_Inferior_Mercado`; `Créd. aquis.` é `Exige_Credito_Na_Aquisicao`; `Exceção §8` é `Aplica_Excecao_Preponderancia`; `Alíq. esp.` é `Tributa_Se_Aliquota_Especifica`.

| Tipo | Inferior | Créd. aquis. | Exceção §8 | Alíq. esp. | Outras colunas novas | Fundamento (LC; Decreto) |
|---|---|---|---|---|---|---|
| brinde | não | não | não | não | | LC 5º, II; Dec. 5º, § 1º, I e 14, § 8º (base: preço de aquisição) |
| bonificacao | não | não | não | **sim** | `Exige_Registro_No_Documento` já existente | LC 5º, II e § 1º; Dec. 5º, § 1º, II e § 2º |
| doacao | não | não | não | não | | LC 6º, VIII e § 2º; Dec. 6º, § 2º |
| amostra_gratis | não | não | não | não | `Prazo_Maximo_Dias` = 31 | Dec. 6º, § 4º |
| retirada_socio | não | **sim** | não | não | `Restringe_Contribuinte_Regime_Regular` já existente | LC 5º, III; Dec. 5º, III |
| parte_relacionada | **sim** | não | não | não | `Permite_Dispensa_Verificacao_Conformidade` = falso | LC 5º, IV e § 7º; Dec. 5º, IV e 14, IV |
| **fornecimento_art5_i_a** (nova) | **sim** | **sim** | **sim** | não | critério da base: valor de mercado; efeito no crédito: nenhum | LC 5º, I, a, §§ 8º e 9º; Dec. 5º, I, a, §§ 8º e 9º |
| **fornecimento_art5_i_b** (nova) | **sim** | não | **sim** | não | critério da base: valor de mercado; efeito no crédito: nenhum | LC 5º, I, b, §§ 8º e 9º; Dec. 5º, I, b, §§ 8º e 9º |

A linha do brinde passa a dizer, no `Fundamento_Legal`, que o preço de aquisição vem do art. 14, § 8º do Decreto.

## Anexo C. Carga provisória de `Cad_Regra_Uso_Consumo_Pessoal` (12 linhas) e códigos de partida

| Nº | Hipótese | Tipo | Classifica por | Admite exceção | Fundamento (LC; Decreto) | Origem |
|---|---|---|---|---|---|---|
| 1 | joias, pedras e metais preciosos | bem | código NCM | sim | LC 57, I, a; Dec. 62, I | lei |
| 2 | obras de arte e antiguidades de valor histórico ou arqueológico | bem | código NCM | sim | LC 57, I, b; Dec. 62, II | lei |
| 3 | bebidas alcoólicas | bem | código NCM | sim | LC 57, I, c; Dec. 62, III | lei |
| 4 | derivados do tabaco | bem | código NCM | sim | LC 57, I, d; Dec. 62, IV | lei |
| 5 | armas e munições | bem | código NCM | sim | LC 57, I, e; Dec. 62, V | lei |
| 6 | bens e serviços recreativos, esportivos e estéticos | ambos | código NCM ou NBS | sim | LC 57, I, f; Dec. 62, VI | lei |
| 7 | bens e serviços relacionados à aquisição ou manutenção dos bens acima (LC 227) | ambos | natureza do bem | sim | LC 57, I, g; Dec. 62, VII | lei |
| 8 | bens e serviços adquiridos e fornecidos sem ônus ou abaixo do mercado ao contribuinte pessoa física, sócios, acionistas, administradores, conselheiros, empregados e seus familiares até o 3º grau | ambos | destinatário | sim | LC 57, II; Dec. 63, I a IV | lei |
| 9 | imóvel residencial e bens e serviços relacionados a aquisição, locação (decreto) e manutenção | ambos | natureza do bem | sim | LC 57, § 1º, I; Dec. 63, § 3º, I | lei (locação: decreto) |
| 10 | veículo e bens e serviços relacionados a aquisição, locação (decreto) e manutenção, inclusive seguro e combustível | ambos | natureza do bem | sim | LC 57, § 1º, II; Dec. 63, § 3º, II | lei (locação: decreto) |
| 11 | *family office*: bens e serviços relacionados à gestão | ambos | perfil da empresa | não | LC 57, § 2º; Dec. 63, § 4º | lei |
| 12 | pessoa física contribuinte: bens e serviços não relacionados à atividade econômica (regras de não contribuinte) | ambos | destinatário | não | Dec. 4º, § 6º (a LC 227 revogou o § 4º do art. 57) | decreto |

**Códigos de partida (`Cad_Regra_Uso_Consumo_Pessoal_Codigo`), a validar pelo contador (Q156-C1).**

| Hipótese | Tipo | Prefixos propostos |
|---|---|---|
| 1 | NCM | capítulo 71 |
| 2 | NCM | capítulo 97 |
| 3 | NCM | posições 22.03, 22.04, 22.05, 22.06 e 22.08 (decidir o 22.07, álcool etílico) |
| 4 | NCM | posições 24.02 e 24.03 (decidir o 24.01, fumo em bruto) |
| 5 | NCM | capítulo 93 |
| 6 | NCM e NBS | sem lista de partida; o contador preenche |

## Anexo D. Carga provisória de `Cad_Regra_Base_Calculo_Cbs` (19 linhas)

`Vigencia_Inicio` de partida: 01/01/2026 (início da CBS), a confirmar pelo contador. A linha 13 tem janela própria da lei: 01/01/2026 a 31/12/2032.

| Nº | Componente | Efeito | Condições | Fundamento (LC; Decreto) | Origem |
|---|---|---|---|---|---|
| 1 | acréscimos decorrentes de ajuste do valor da operação | integra | | LC 12, § 1º, I; Dec. 13, § 1º, I | lei |
| 2 | juros, multas, acréscimos e encargos | integra | | LC 12, § 1º, II; Dec. 13, § 1º, II | lei |
| 3 | descontos concedidos sob condição | integra | | LC 12, § 1º, III; Dec. 13, § 1º, III | lei |
| 4 | transporte cobrado como parte do valor da operação | integra | | LC 12, § 1º, IV; Dec. 13, § 1º, IV | lei |
| 5 | tributos e preços públicos, inclusive tarifas, incidentes ou suportados pelo fornecedor | integra | | LC 12, § 1º, V; Dec. 13, § 1º, V | lei |
| 6 | demais importâncias cobradas ou recebidas, inclusive seguros e taxas | integra | | LC 12, § 1º, VI; Dec. 13, § 1º, VI | lei |
| 7 | acréscimo na dação em pagamento (valor de mercado do bem recebido acima da dívida) | integra | | Dec. 13, § 9º | decreto |
| 8 | ganho em derivativo contratado fora de condições de mercado | integra | | LC 12, § 6º; Dec. 13, § 5º | lei |
| 9 | IBS e CBS incidentes sobre a operação | exclui | | LC 12, § 2º, I; Dec. 13, § 2º, I | lei |
| 10 | IPI | exclui | | LC 12, § 2º, II; Dec. 13, § 2º, II | lei |
| 11 | descontos incondicionais | exclui | `Exige_Constar_No_Documento_Fiscal`, `Exige_Sem_Evento_Posterior` | LC 12, § 2º, III e § 3º; Dec. 13, § 2º, III e § 3º | lei |
| 12 | reembolsos e ressarcimentos por conta e ordem de terceiros | exclui | `Exige_Documento_Em_Nome_Terceiro` | LC 12, § 2º, IV; Dec. 13, § 2º, IV | lei |
| 13 | ICMS, ISS, PIS/Cofins e PIS/Pasep (transição, 01/01/2026 a 31/12/2032) | exclui | janela própria | LC 12, § 2º, V; Dec. 13, § 2º, V | lei |
| 14 | contribuição do art. 149-A da Constituição (COSIP) | exclui | | LC 12, § 2º, VI; Dec. 13, § 2º, VI | lei |
| 15 | transporte internacional de passageiros, ida e volta vendidas juntas | reduz_percentual | `Percentual_Reducao` = 50 | LC 12, § 8º; Dec. 13, § 7º | lei |
| 16 | energia elétrica multilateral: liquidação da CCEE | substitui | | LC 12, § 9º; Dec. 13, § 8º | lei (LC 227) |
| 17 | alienação de bem que não permitiu crédito (uso pessoal): valor de aquisição, até o valor da venda | exclui | | LC 57, § 9º; Dec. 64, § 3º | lei (LC 227) |
| 18 | valor de mercado nas hipóteses do § 4º do art. 12 | substitui | | LC 12, § 4º; Dec. 14 | lei |
| 19 | devolução ou cancelamento: mesma base da operação original | repete_base_original | | LC 12, § 7º; Dec. 13, § 6º e 18 | lei |

## Anexo E. Carga provisória de `Cad_Regra_Valor_Mercado` (8 linhas)

| Nº | Método | Ordem | Período máximo | Condições | Fundamento (Decreto) |
|---|---|---|---|---|---|
| 1 | operações recentes (do contribuinte e de terceiros) | 1 | 3 meses | `Exige_Criterios_Comparacao` | art. 14, § 1º |
| 2 | operações anteriores, com ajustes | 2 | 12 meses (preferencialmente) | `Exige_Criterios_Comparacao` | art. 14, § 3º, I |
| 3 | custo total mais lucro bruto | 3 | | `Exige_Escrita_Contabil` | art. 14, § 3º, II |
| 4 | custo total mais despesas indispensáveis | 4 | | | art. 14, § 3º, III |
| 5 | cotação de bolsa de mercadorias e futuros (média do fechamento do dia) | 1, na hipótese própria | | `Depende_De_Ato_Conjunto` | art. 14, § 4º |
| 6 | cotação de ativo virtual na data da operação | 1, na hipótese própria | | `Depende_De_Ato_Conjunto` | art. 14, § 5º |
| 7 | valor do bem ou serviço recebido em troca (permuta) | 1, na hipótese própria | | | art. 14, § 6º; art. 4º, § 5º |
| 8 | preço de aquisição do bem ou serviço (brinde) | 1, na hipótese própria | | | art. 14, § 8º |

Os métodos 1 a 4 se aplicam em sequência quando a lei não impõe um só; as hipóteses 5 a 8 têm método próprio. A carga de `Cad_Regra_Conversao_Cambial_Base` tem duas linhas: `operacao_geral` com PTAX de venda do dólar, defasagem de -1 dia, última taxa disponível e conversão via dólar para moeda sem cotação (Decreto, art. 13, § 4º), e `importacao_bens_materiais` com a taxa do Imposto de Importação (Decreto, art. 81), que o B1 usa.

## Anexo F. Matriz de cobertura: dispositivo por dispositivo

"Gancho" quer dizer que o dispositivo espera regulamento e só tem coluna ou linha preparada.

| Dispositivo da LC 214 | O que diz | Onde fica |
|---|---|---|
| Art. 5º, I, a | Fornecimento de bem adquirido com crédito a contribuinte PF, sócios, administradores, empregados e familiares | Regra `fornecimento_art5_i_a`; `Regra_Fornecimento_Gratuito_Cbs` no participante (D-N290) |
| Art. 5º, I, b | Bem ou serviço produzido ou prestado a sócios, administradores, empregados e familiares | Regra `fornecimento_art5_i_b` |
| Art. 5º, I, c | Demais hipóteses da lei | Cada hipótese tem a sua regra; sem valor próprio |
| Art. 5º, II | Brindes e bonificações | Regras `brinde` e `bonificacao`; `Bonificacao_Sem_Evento_Posterior` |
| Art. 5º, III | Transmissão a sócio não contribuinte do regime regular | Regra `retirada_socio` |
| Art. 5º, IV | Fornecimento a parte relacionada | Regra `parte_relacionada`; `Cad_Participante_Vinculacao` (D-N288) |
| Art. 5º, § 1º | Bonificação em documento; bem com alíquota específica | `Bonificacao_Sem_Evento_Posterior`; `Tributa_Se_Aliquota_Especifica` |
| Art. 5º, §§ 2º a 6º | Partes relacionadas | `Cad_Participante_Vinculacao` (D-N288 e D-N289) |
| Art. 5º, § 7º | Flexibilização da verificação do valor de mercado | Gancho: `Permite_Dispensa_Verificacao_Conformidade` |
| Art. 5º, § 8º | Exceção do uso preponderante | `Cad_Criterio_Uso_Preponderante`; `ID_Criterio_Uso_Preponderante` na extensão |
| Art. 5º, § 9º | Tributação pelo valor de mercado | `ID_Apuracao_Valor_Mercado` na extensão; `Mov_Valor_Mercado_Apuracao` |
| Art. 5º, § 10 | Critérios simplificados para uso temporário | **Pendência** (nada no Decreto) |
| Art. 57, I, a a g | Bens e serviços de uso pessoal | `Cad_Regra_Uso_Consumo_Pessoal` (hipóteses 1 a 7) |
| Art. 57, II | Bens adquiridos e fornecidos às pessoas do inciso II | Hipótese 8; `Mov_Uso_Consumo_Pessoal_Item` |
| Art. 57, § 1º | Imóvel residencial e veículo | Hipóteses 9 e 10 |
| Art. 57, § 2º | *Family office* | Hipótese 11; `Atividade_Principal_Family_Office` |
| Art. 57, § 3º, I a V | Uso preponderante na atividade | `Cad_Criterio_Uso_Preponderante`; o inciso V do Decreto (ato conjunto) é gancho |
| Art. 57, § 4º | (revogado) | Hipótese 12, pelo art. 4º, § 6º do Decreto |
| Art. 57, § 5º | Vedação do crédito | `Resultado_Classificacao = uso_consumo_pessoal` deixa o crédito do item vedado |
| Art. 57, §§ 6º e 7º | (revogados) | Estorno pelo art. 64 do Decreto: `Mov_Uso_Consumo_Pessoal_Item` |
| Art. 57, § 8º | Identificação da pessoa física destinatária | `ID_Participante_Destinatario` |
| Art. 57, § 9º | Exclusão da base na alienação | `Mov_Uso_Consumo_Pessoal_Alienacao`; linha 17 da base |
| Art. 12, caput e § 1º | Valor da operação e o que integra | `Cad_Regra_Base_Calculo_Cbs` (linhas 1 a 7) |
| Art. 12, § 2º | O que não integra | Linhas 9 a 14 |
| Art. 12, § 3º | Desconto incondicional | Linha 11; `Valor_Desconto_Condicional_Item` |
| Art. 12, § 4º | Valor de mercado | Linha 18; `Cad_Regra_Valor_Mercado`, `Mov_Valor_Mercado_Apuracao`, `Mov_Valor_Mercado_Comparavel` |
| Art. 12, § 5º | Moeda estrangeira | `Cad_Regra_Conversao_Cambial_Base`; campos na nota de saída e na DPS |
| Art. 12, § 6º | Derivativos fora do mercado | Linha 8; `Mov_Apuracao_Tributo_Item_Base_Especial` |
| Art. 12, § 7º | Devolução com a mesma base | Linha 19 (o efeito na apuração é do B0a-3) |
| Art. 12, § 8º | Transporte internacional de passageiros | Linha 15 (metade do valor) |
| Art. 12, § 9º | Energia elétrica multilateral | Linha 16; `Mov_Energia_Ccee_Liquidacao` |

# Origem: documento 196

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Detalhamento da Q159-4, Q159-10 e Q159-11: multas, documento fiscal consolidado e Imposto Seletivo — Documento 196

> **O que este documento faz.** Responde ao seu pedido de 10/11/2026: "Q159-4 — Detalhar" e "Q159-10 e Q159-11 detalhar o que precisa". Para cada uma ele lê o texto da lei de novo, confere o que o dicionário da revisão 35 já tem, mostra o que falta, com exemplos numéricos, e propõe o desenho mínimo. **Nada foi aplicado ao dicionário**; o que você aprovar entra no próximo "consolidar".

*Fontes: LC 214 consolidada (Planalto) e texto da LC 227, os dois já na sessão; dicionário da revisão 35 (1.138 entidades e 12.769 campos); documentos 10, 14, 34, 90, 157 e 159; três páginas de imprensa e consultoria sobre a MP 1.399/2026 (o texto oficial da MP não abriu, seção 5.3).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **Respostas registradas (D-N525).** Q159-1 a Q159-3 e Q159-5 a Q159-9 aprovadas ("Sim"), entram no próximo "consolidar". Ficam abertas só a Q159-4, a Q159-10 e a Q159-11, que este documento detalha, e a Q159-E1 (equipe).
- **Multas (Q159-4).** Recomendo a **opção A+**: manter a D-N284 (o ERP só registra a penalidade do auto) e registrar **nove avisos do Motor** nos momentos em que o usuário cria o risco de multa (por exemplo, cancelar um documento depois do fato gerador). Não custa entidade nova. A opção B (calcular a multa) fecha em **3 entidades e 51 campos**; os exemplos da seção 3.2 mostram onde ela depende de leitura que o contador ainda não deu (C230).
- **Duas correções ao documento 159.** (1) O art. 341-F, § 3º, traz um **quinto percentual (50%)** que o anexo A do 159 não listou: o domínio passa de 28 para **29 valores**. (2) O art. 330, § 1º, VII, exige no auto do IBS o **ente federativo responsável pelo lançamento**; `Mov_Auto_Infracao` não tem esse dado (+1 campo).
- **Documento fiscal consolidado (Q159-10).** A lei só diz que o ato conjunto **deve permitir** o documento consolidado (art. 60, § 7º) e que a plataforma substituta pode emiti-lo (art. 22, § 13, I). Não achei leiaute, nota técnica nem prazo. O dicionário liga **um documento a uma só origem**; o consolidado exigiria várias. Listo na seção 4.4 os **10 pontos que o ato precisa responder** e mostro um esboço (1 entidade, 12 campos), que **não recomendo aplicar** antes do leiaute.
- **Imposto Seletivo (Q159-11).** A conferência achou **cinco lacunas**: o dicionário não registra a hipótese do fato gerador nem a base do art. 414, nem quem é o contribuinte do art. 424, nem o valor de referência, e tem **dois caminhos para a alíquota do IS** (`Cad_NCM_Imposto_Seletivo` e a lista legal com `ID_Aliquota`). Proponho **1 entidade nova (`Cad_Is_Hipotese_Base`, 15 campos, 11 linhas de carga)**, 2 campos no item da apuração, 1 campo em `Cad_NCM_Imposto_Seletivo` (o grupo do art. 409, § 1º) e 4 domínios novos. **Tudo parte do NCM, como você lembrou (e como o art. 409, § 1º, diz):** o NCM do produto dá o grupo (fumígeno, bebida, veículo e os outros) e a alíquota, e o grupo escolhe a base; nada é digitado pelo usuário (seção 5.4).
- **Fato novo: MP 1.399/2026.** Três páginas de imprensa e consultoria dizem que a MP, publicada em 04/11/2026, fixa as alíquotas do IS a partir de 02/02/2027 (cigarros: 66,7% mais R$ 3,50 por vintena, sobre um valor de referência de 15% do preço de varejo). **Não consegui abrir o texto oficial.** Nada do desenho depende desses números, mas a seção 5.3 lista o que eles exigiriam. Peço o texto na Q196-10.
- **Perguntas.** Q196-1 a Q196-11 na seção 6, cada uma com recomendação. Do contador: C230 a C232, só no documento 188 (Parte 7). Total, se tudo for aprovado: +1 entidade e +19 campos sobre o documento 159 (**1.144 entidades e 12.860 campos** na revisão 36, soma minha).

## 2. As respostas de 10/11/2026 ao documento 159

| Pergunta | Resposta | O que acontece |
|---|---|---|
| Q159-1 a Q159-3 | Sim | Lista refeita dos 131 artigos, conciliação com o CSV e correção do "art. 95" para art. 22; ordem de aplicação (art. 7º-A); consulta e contencioso. Entram no próximo "consolidar". |
| Q159-4 | Detalhar | Seção 3 deste documento. |
| Q159-5 a Q159-9 | Sim | PNCT sem `Participa_Pnct`; penalidades do prestador de pagamento no B7; devolução ao turista só com cliente; destino dos artigos em bloco (inclusive os 19 do anexo B); energia elétrica como texto de regra. Entram no próximo "consolidar". |
| Q159-10 e Q159-11 | Detalhar o que precisa | Seções 4 e 5 deste documento. |

**Leitura minha a confirmar.** A Q159-1 foi lida como aprovando a lista e a conciliação do anexo B, inclusive a correção que faço agora ao próprio anexo (o art. 348 está desenhado no documento 157, seção 7.4, e não "parcial"; no anexo B, 19 artigos ALTO e MÉDIO têm desenho ou decisão, 1 é parcial e 19 só têm destino).

## 3. Q159-4: multas — registrar, avisar ou calcular

### 3.1 O que a lei fixa

A LC 227 criou o capítulo de infrações e penalidades do IBS e da CBS (arts. 341-A a 341-H). Em resumo:

| Bloco | O que diz | Onde está no texto |
|---|---|---|
| **Multa de ofício** | 75% do tributo não declarado ou declarado a menor e não pago, ou do crédito indevido; **50%** se a declaração descreve corretamente o bem ou serviço, as quantidades e o valor da operação; 100% na sonegação, fraude, simulação ou conluio; 150% na reincidência dessas condutas (3 anos). | Art. 341-F, caput, §§ 1º e 3º |
| **Obrigações acessórias** | 22 incisos: **24 penalidades** (os incisos IV e XVII têm duas alíneas). Parte em **UPF** (de 1 a 150 UPF, conforme o inciso, por período, equipamento, documento, número, evento, informação, dispositivo ou requisito); parte em **percentual** do "tributo de referência", do crédito ou da diferença. Majoração de 50% na reincidência específica (mesmo inciso, 3 anos). O inciso IV não se aplica a mera falha ou erro material. | Art. 341-G, caput, §§ 1º a 4º |
| **Tributo de referência** | Alíquota de referência vezes o valor da operação, ainda que imune, isenta, de alíquota zero, reduzida, diferida ou suspensa. CBS desde 2027; IBS de 2027 a 2032 pelo **dobro** da alíquota de referência da CBS; IBS desde 2033 pela própria alíquota de referência. Em 2026: **6%** (CBS) e **12%** (IBS) do valor da operação. | Art. 341-G, § 5º |
| **Piso e teto** | Informação de comércio exterior omitida (inciso XIX): 100 UPF por informação, no máximo 1% do valor da operação, no mínimo 50 UPF. | Art. 341-G, § 7º, III |
| **UPF** | R$ 200,00, atualizada por ano pelo IPCA (ou índice que o substitua); o valor atualizado sai em ato conjunto do CGIBS e da RFB. Não achei o ato com o valor de 2026. | Art. 341-C |
| **Cumulação e mora** | As penalidades se somam quando houver falta de obrigação acessória e principal. Se o tributo já serviu de base à multa punitiva, a multa de mora não se aplica **até a notificação** do lançamento. A multa punitiva se calcula depois dos juros do art. 29, § 2º, II. | Arts. 341-B e 341-D |
| **Redução** | Pagamento ou parcelamento: 50%, 40%, 30% ou 20% da penalidade, conforme a hipótese; 60%, 50%, 40% ou 30% para quem participa do PNCT ou tem "bons antecedentes" (que o regulamento ainda não define). | Art. 341-H |
| **2026** | Auto de infração por obrigação acessória do art. 341-G: intimação para suprir a omissão em 60 dias, e o atendimento extingue a penalidade. **Já desenhado** no documento 157, seção 7.4 (`Mov_Auto_Infracao`). | Art. 348, §§ 3º e 4º |

### 3.2 Quatro exemplos com números

As alíquotas de referência abaixo são **hipotéticas, só para o exemplo**; a da CBS de 2027 (9%) e a do IBS (o dobro, 18%) não são as oficiais. A UPF é a de R$ 200,00 da lei.

**Exemplo 1: a UPF.** Arquivo fiscal entregue em atraso (art. 341-G, IV). Sem intimação, a alínea "a" cobra 20 UPF por período: 20 × R$ 200,00 = **R$ 4.000,00**. Com intimação, a alínea "b" cobra 30 UPF por período e a cada intimação: 30 × R$ 200,00 = **R$ 6.000,00**. Se for o mesmo inciso, repetido em até 3 anos, a majoração de 50% leva a alínea "a" a **R$ 6.000,00**. O ERP só tem como conferir isso se souber o valor da UPF do ano, que muda por ato.

**Exemplo 2: o tributo de referência.** Bem fornecido sem documento fiscal (inciso XI): 100% do tributo de referência. Operação de R$ 100.000,00. Em **2026**: CBS 6% = R$ 6.000,00 e IBS 12% = R$ 12.000,00. Em **2027** (alíquotas hipotéticas): CBS R$ 9.000,00 e IBS R$ 18.000,00 (o dobro). **Dúvida:** o texto não diz se o percentual incide em separado sobre o IBS e sobre a CBS (duas multas, soma de R$ 27.000,00 em 2027) ou sobre a soma. Vai ao contador (C230).

**Exemplo 3: ofício e redução.** Tributo de R$ 10.000,00 declarado a menor e não pago. Multa de 75% = **R$ 7.500,00**; se a declaração descreve corretamente o bem, as quantidades e o valor (art. 341-F, § 3º), 50% = **R$ 5.000,00**; com sonegação, fraude ou conluio, 100% = **R$ 10.000,00**; reincidente, 150% = **R$ 15.000,00**. Sobre a multa de 75%, o art. 341-H dá:

| Hipótese | Redução | Multa a pagar | Com PNCT ou bons antecedentes |
|---|---|---|---|
| Pagamento até o fim do prazo da impugnação | 50% | R$ 3.750,00 | 60% → R$ 3.000,00 |
| Parcelamento até o fim do prazo da impugnação | 40% | R$ 4.500,00 | 50% → R$ 3.750,00 |
| Pagamento depois do prazo e antes da dívida ativa | 30% | R$ 5.250,00 | 40% → R$ 4.500,00 |
| Parcelamento depois do prazo e antes da dívida ativa | 20% | R$ 6.000,00 | 30% → R$ 5.250,00 |

**Exemplo 4: 2026.** Auto de infração lavrado em 2026 por falta de uma obrigação acessória do art. 341-G. O contribuinte é intimado e tem 60 dias para suprir a omissão; se atende, a penalidade se extingue (art. 348, § 4º). O ERP já guarda a data da intimação, a do atendimento e a marca de penalidade extinta (documento 157, seção 7.4).

### 3.3 O que já está desenhado e o que o documento 159 propôs (opção A)

Hoje o dicionário tem `Mov_Auto_Infracao` (a D-N284: só registra, sem calcular multa) com os quatro campos do suprimento de 2026 (documento 157). O documento 159, opção A, acrescentaria 8 campos (tipo da penalidade, percentual, valor, reincidência específica, regime especial de fiscalização, hipótese e percentual de redução, valor pago) e o domínio `tipo_penalidade_ibs_cbs`, com 28 valores. O catálogo de números da lei (UPF de R$ 200,00 e os 8 percentuais do art. 341-H) já entra em `Cad_Parametro_Legal_Ibs_Cbs` (Q159-3, aprovada), **de modo que a opção A já guarda os números da lei, sem calcular com eles**.

**Correção ao anexo A do documento 159.** O art. 341-F, § 3º, fixa **50%** no lançamento de ofício do inciso I quando a declaração descreve o bem, a quantidade e o valor. O anexo A tinha 28 penalidades (4 do art. 341-F e 24 do art. 341-G) e não listou esse caso. Proponho o valor `oficio_50_declaracao_correta` (29 valores) e `Percentual_Multa_Aplicado` com 50, 75, 100 ou 150 no art. 341-F. A frase "28 penalidades de obrigação acessória" da tabela de triagem do 159 também estava errada: são **24** de obrigação acessória e 4 (agora 5) de ofício.

### 3.4 Opção A+ (recomendada): registrar e avisar

A+ é a opção A mais **nove avisos do Motor**, registrados como texto (a regra da casa: o ERP avisa, não bloqueia, e os avisos do Motor ficam registrados sem programação). Cada um nasce do **momento em que o usuário faz algo que a lei pune**:

| Nº | Quando o ERP avisa | Penalidade possível | O aviso diz |
|---|---|---|---|
| 1 | Cancelar documento fiscal depois do fato gerador, ou depois do prazo de cancelamento | Art. 341-G, XVII, a e b: 66% ou 33% do tributo de referência | "Cancelar depois do fato gerador pode gerar multa de 66% do tributo de referência." |
| 2 | Documento recebido sem manifestação do adquirente (confirmação, desconhecimento, devolução) | Art. 341-G, IX: 1 UPF por documento | "Falta manifestar este documento; a omissão tem multa de 1 UPF por documento." |
| 3 | Inutilizar número de documento sem comunicar no prazo | Art. 341-G, VIII: 1 UPF por número | "A inutilização precisa ser comunicada no prazo." |
| 4 | Arquivo ou declaração fiscal em atraso, ou já intimada | Art. 341-G, IV, a e b: 20 UPF por período; 30 UPF por período e intimação | "Entrega em atraso: 20 UPF por período (30 UPF se houver intimação)." |
| 5 | Apropriar crédito de documento recebido marcado como não idôneo | Art. 341-G, XIII e XV: 66% do tributo de referência e 66% do crédito | "Este documento está como não idôneo; crédito indevido tem multa de 66%." |
| 6 | Deixar de estornar ou anular crédito quando a regra exige | Art. 341-G, XV: 66% do crédito | "A regra pede estorno; sem ele a multa é de 66% do crédito." |
| 7 | Aquisição que exige documento de entrada e ele não foi emitido | Art. 341-G, XVI: 100% do tributo de referência | "Falta o documento de entrada desta aquisição." |
| 8 | Contingência (DPEC) com valor diferente do documento definitivo | Art. 341-G, XVIII: 33% da diferença | "O valor da contingência diverge do documento; multa de 33% da diferença." |
| 9 | Operação de importação ou exportação sem as informações que o controle fiscal exige | Art. 341-G, XIX: 100 UPF por informação, de 50 UPF até 1% da operação | "Informação de comércio exterior incompleta." |

Cada aviso **cita** a multa e **não a calcula**: o texto vem do valor do domínio `tipo_penalidade_ibs_cbs` e do parâmetro de `Cad_Parametro_Legal_Ibs_Cbs`. Não há entidade nova. O aviso 4 já tem par no documento 157 para 2026 (prazo de 60 dias).

### 3.5 Opção B: calcular e simular

B acrescentaria **3 entidades e 51 campos** (a estimativa do documento 159, "cerca de 40", ficou curta): o catálogo das penalidades (`Cad_Infracao_Regra`, 20), os valores anuais da UPF (`Cad_Upf_Valor`, 11) e a simulação (`Mov_Multa_Simulacao`, 20). A simulação responderia a "quanto seria a multa se eu cancelar este documento agora" e "o auto veio com este valor, confere?".

**Cad_Infracao_Regra** — uma linha por penalidade (29 linhas de carga provisória). Mestre com identidade e versão.

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Infracao_Regra** | *identificador* | Identidade. |
| **ID_Infracao_Regra_Versao** | *identificador da versão* | Chave da versão. |
| **ID_Tipo_Penalidade** | *referência (Cad_Classe_Sistema, domínio = tipo_penalidade_ibs_cbs) — identidade* | A penalidade do domínio do documento 159, anexo A. |
| **Artigo** | *código (até 10)* | 341-F ou 341-G. |
| **Inciso** | *código (até 10)* | Inciso ou parágrafo. |
| **Alinea** | *código (1), opcional* | a ou b (incisos IV e XVII). |
| **Descricao_Infracao** | *texto* | O texto da infração, resumido. |
| **Tipo_Medida** | *enumeração {upf, percentual_tributo_referencia, percentual_tributo_lancado, percentual_credito, percentual_diferenca}* | Como a penalidade se mede. |
| **Quantidade_Upf** | *número, opcional* | Quantas UPF, quando a medida é a UPF. |
| **Percentual** | *número, opcional* | O percentual, quando a medida é percentual. |
| **Unidade_Cobranca** | *enumeração {por_infracao, por_periodo_apuracao, por_periodo_e_intimacao, por_equipamento, por_numero, por_documento, por_evento, por_informacao, por_dispositivo, por_requisito, unica}* | Por que unidade a UPF se multiplica. |
| **Admite_Majoracao_Reincidencia** | *booleano* | Verdadeiro nos incisos do art. 341-G (50% na reincidência específica). |
| **Valor_Minimo_Upf** | *número, opcional* | Piso em UPF (inciso XIX: 50). |
| **Percentual_Teto_Valor_Operacao** | *número, opcional* | Teto sobre o valor da operação (inciso XIX: 1%). |
| **Fundamento_Legal** | *texto* | Dispositivo. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | Provisório até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale; 31/12/9999 quando em aberto. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**Cad_Upf_Valor** — uma linha por ano. A carga inicial é só a UPF de R$ 200,00; os valores seguintes dependem do ato conjunto, que não achei.

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Upf_Valor** | *identificador* | Identidade. |
| **Valor_Upf** | *número* | R$ 200,00 na criação; atualizado por ano. |
| **Ano_Referencia** | *número* | O ano a que o valor se aplica. |
| **Indice_Atualizacao** | *texto* | IPCA ou o índice que o substituir (art. 341-C). |
| **Percentual_Variacao_Indice** | *número, opcional* | A variação aplicada. |
| **Ato_Divulgacao** | *texto, opcional* | O ato conjunto do CGIBS e da RFB que divulgou o valor (art. 341-C, parágrafo único). |
| **Fundamento_Legal** | *texto* | Art. 341-C. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | Provisório até o ato ser conferido. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale; 31/12/9999 quando em aberto. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**Mov_Multa_Simulacao** — cada simulação feita, para a auditoria. Não é lançamento.

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Multa_Simulacao** | *identificador* | Identidade. |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa. |
| **ID_Infracao_Regra** | *referência (Cad_Infracao_Regra)* | A penalidade simulada. |
| **ID_Auto_Infracao** | *referência (Mov_Auto_Infracao), opcional* | O auto, quando a simulação conferir um auto recebido. |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal), opcional* | O documento que motivou a simulação. |
| **Data_Referencia** | *data* | A data do fato; define UPF, alíquota de referência e ano. |
| **Tributo** | *enumeração {ibs, cbs, nao_se_aplica}* | O tributo da base. |
| **Valor_Base** | *número* | Valor da operação, do tributo, do crédito ou da diferença, conforme a medida. |
| **Valor_Tributo_Referencia** | *número, opcional* | Art. 341-G, § 5º: alíquota de referência vezes o valor da operação. |
| **Quantidade_Unidades** | *número, opcional* | Períodos, equipamentos, documentos, números ou eventos. |
| **ID_Upf_Valor** | *referência (Cad_Upf_Valor), opcional* | A UPF aplicada. |
| **Reincidencia_Especifica** | *booleano* | Aplica a majoração de 50% (art. 341-G, § 1º). |
| **Valor_Calculado** | *número* | A penalidade simulada, antes da redução. |
| **Valor_Minimo_Aplicado** | *número, opcional* | O piso, quando houver. |
| **Valor_Teto_Aplicado** | *número, opcional* | O teto, quando houver. |
| **ID_Hipotese_Reducao** | *referência (Cad_Classe_Sistema, domínio = hipotese_reducao_multa), opcional* | A hipótese do art. 341-H usada. |
| **Valor_Apos_Reducao** | *número, opcional* | A penalidade depois da redução. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | Provisório: simulação não é lançamento. |
| **Data_Inclusao** | *data/hora* | Preenchida pelo sistema. |
| **Observacao** | *texto, opcional* | Livre. |

**O que B exige que hoje não existe.** (1) Manter a UPF de cada ano. (2) Ler o "tributo de referência" de cada ano e tributo (hoje há linhas de alíquota de referência em `Cad_Aliquota`, mas o ERP teria de decidir se a multa de 100% incide sobre cada tributo ou sobre a soma, C230). (3) Decidir o que é "período de apuração" e "intimação" para multiplicar a UPF. (4) Acompanhar o regulamento dos "bons antecedentes". Cada leitura errada vira número errado numa tela.

### 3.6 Comparação e recomendação

| | **A** | **A+** | **B** |
|---|---|---|---|
| Registra a penalidade do auto | Sim | Sim | Sim |
| Guarda os números da lei (UPF, reduções) | Sim, como parâmetro | Sim, como parâmetro | Sim, e usa para calcular |
| Avisa antes da multa | Não | Sim, 9 avisos | Sim, com valor |
| Calcula a multa | Não | Não | Sim |
| Entidades e campos novos | 0 e 1 (ente do lançamento) | 0 e 1 | 3 e 51, mais o 1 |
| Risco de número errado na tela | Nenhum | Nenhum (o aviso cita, não calcula) | Alto até o contador responder C230 e o ato da UPF existir |
| Relação com a D-N284 | Mantém | Mantém | Reverte em parte |

**Recomendo A+.** Dá ao usuário o que a multa tem de útil (saber **antes** que o ato é punível) sem o ERP assumir uma conta que depende de uma UPF que ainda não achei e de leituras do contador. B só se justifica se um cliente quiser provisionar multa ou simular autuação; nesse caso entra com o texto da C230 respondido. Os avisos custam texto, e esse texto serve a B se um dia ela vier.

## 4. Q159-10: documento fiscal consolidado

### 4.1 O que a lei diz

- **Art. 60, § 7º (LC 227).** "Para fins de simplificação", o ato conjunto do CGIBS e da RFB (que fixa forma, conteúdo e prazos dos documentos fiscais, § 3º) **deverá permitir** a emissão de documentos fiscais consolidados. A lei não define "consolidado".
- **Art. 22, § 13, I (LC 227).** A plataforma digital que optar por ser **substituta tributária** do fornecedor residente no País deve emitir os documentos fiscais eletrônicos das operações dele, "inclusive de forma consolidada".
- **Art. 22, § 14.** Se a plataforma emitir o documento em até 30 dias depois do prazo do fornecedor e pagar o tributo, os acréscimos do art. 29, § 2º, e a multa pela falta de documento só se exigem do fornecedor.
- **Art. 60, § 1º.** As informações do documento têm caráter declaratório e constituem confissão do valor devido: o consolidado carregaria essa confissão por muitas operações.

### 4.2 O que se sabe fora da lei

Só fontes secundárias e nada oficial: uma matéria do Portal da Reforma Tributária (17/09/2025) conta que a emenda do PLP 108 nasceu para atender plataformas e empresas de tecnologia com regimes especiais de ISS, que emitem uma nota consolidada com relatório de milhares de transações; cita o risco de o número de documentos passar de cerca de 300 mil para 100 milhões em alguns setores. O **Ato Conjunto RFB/CGIBS nº 1/2025** (republicação lida) não trata de documento consolidado, e **não achei leiaute, nota técnica nem prazo**. Em suma: a lei autoriza, e quem define é o ato que ainda não existe.

### 4.3 O que o dicionário tem

| O que existe | O que faz | Serve ao consolidado? |
|---|---|---|
| `Mov_Documento_Fiscal` (40 campos) | Um documento, **uma origem** (`Origem_Tipo` e `ID_Origem`: nota de saída, nota de entrada, expedição ou outro). | Não: o consolidado reúne várias origens num documento. |
| `Mov_Bilhete_Passagem_Consolidado` (23 campos) | Linhas do bilhete de passagem consolidado (D300 e D410), com número inicial e final e valores por CST e CFOP. | Só como analogia: é **escrituração** consolidada de documentos já emitidos. |
| EFD-Contribuições consolidada (`Forma_Escrituracao`) | Escolhe registros consolidados (C180, C190, C490) em vez de um por documento. | Idem: escrituração, não emissão. |
| `Mov_Dfe_Vinculo_Pagamento` (documento 34) | Liga o documento fiscal à transação de pagamento (split). | Parcial: a ligação documento–pagamento existe; a ligação documento–várias operações não. |
| Plataforma substituta (art. 22) | Não existe entidade; o B7 (marketplace e PSP) ainda não foi desenhado (Q159-8, aprovada). | Não. |

### 4.4 O que o ato conjunto precisa responder (dez pontos)

O que o ERP **precisa** para suportar o consolidado, com onde cada ponto cairia no dicionário. Sem a resposta do ato, qualquer campo seria palpite.

| Nº | O que precisa ser definido | Onde cairia |
|---|---|---|
| 1 | Quem pode emitir: o próprio fornecedor (art. 60, § 7º) e a plataforma substituta (art. 22, § 13, I). Em quais setores ou situações. | `Mov_Documento_Fiscal.Papel`; a substituta, no B7. |
| 2 | O critério de agrupamento: período, adquirente, estabelecimento, classificação tributária ou alíquota. | Parâmetro com vigência (entidade nova se o critério variar por setor). |
| 3 | Se o documento leva o **relatório das operações** (e em que formato) ou se o relatório fica com o emitente. | Guarda de arquivo (GED) e, se exigido, uma linha por operação. |
| 4 | Como o documento aponta **várias origens**. Hoje: uma. | Entidade de ligação documento–origem. |
| 5 | Se o documento mistura classificações tributárias (`cClassTrib`) e como os totais se abrem por classificação. | Itens do documento consolidado com `ID_Cclasstrib`. |
| 6 | Quem pode receber consolidado: só adquirente não contribuinte (varejo) ou também contribuinte, e como o adquirente contribuinte apropria o crédito (art. 47). | Regra do Motor e do crédito (`Mov_Credito_Fiscal`). |
| 7 | Como se cancela, devolve ou ajusta **uma** operação dentro de um documento consolidado (art. 47, §§ 8º e 12; ajuste da operação do documento 157). | Situação por operação na entidade de ligação e referência ao documento de ajuste. |
| 8 | Prazo para emitir o consolidado depois do fato gerador (a lei só fixa os 30 dias da plataforma, art. 22, § 14). | Parâmetro em `Cad_Parametro_Legal_Ibs_Cbs`. |
| 9 | Se o consolidado é um **novo modelo de documento** ou um tipo de emissão dos modelos atuais (NF-e, NFS-e). | `Cad_Modelo_Documento_Fiscal` e `Cad_Dfe_Leiaute` (carga, sem estrutura). |
| 10 | Leiaute, nota técnica, autorizador e data de uso. | `Cad_Dfe_Leiaute` e `Cad_Autoridade_Fiscal_Servico` (carga). |

### 4.5 Esboço, para o dia em que o leiaute chegar

Se o ato seguir o que a lei sugere, bastariam **uma entidade de ligação e três campos**. Está aqui para você ver o tamanho, **não para aplicar**:

**Mov_Documento_Fiscal_Operacao** (esboço, 12 campos).

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Documento_Fiscal_Operacao** | *identificador* | Identidade. |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal)* | O documento consolidado. |
| **Origem_Tipo** | *enumeração (os valores de Mov_Documento_Fiscal.Origem_Tipo)* | O tipo da origem desta operação. |
| **ID_Origem** | *referência genérica* | A operação incluída. |
| **Data_Operacao** | *data* | Data do fato gerador da operação. |
| **ID_Participante_Adquirente** | *referência (Cad_Participante), opcional* | O adquirente, quando o ato exigir. |
| **ID_Cclasstrib** | *referência (Cad_Cclasstrib)* | A classificação desta operação. |
| **Valor_Operacao** | *número* | Valor da operação. |
| **Valor_Ibs** | *número, opcional* | IBS da operação. |
| **Valor_Cbs** | *número, opcional* | CBS da operação. |
| **Situacao** | *enumeração {incluida, cancelada, devolvida, ajustada}* | O que aconteceu com a operação depois. |
| **ID_Documento_Fiscal_Ajuste** | *referência (Mov_Documento_Fiscal), opcional* | O documento que cancelou, devolveu ou ajustou. |

Em `Mov_Documento_Fiscal`, mais três campos: `Indicador_Consolidado` (booleano), `Periodo_Inicio` e `Periodo_Fim` (datas, opcionais). Total do esboço: **1 entidade e 15 campos**.

### 4.6 Recomendação

**Não aplicar o esboço agora.** O documento fiscal é o centro do ERP e o consolidado mexe na regra "um documento, uma origem". Mudar isso sem leiaute arrisca refazer. Peço duas coisas: (a) aprovar os **dez pontos** da seção 4.4 como a lista que eu uso para ler o ato conjunto quando ele sair; (b) aprovar o **gatilho** para desenhar: a publicação do ato ou da nota técnica, **ou** um cliente que emita consolidado (plataforma ou empresa com regime especial de ISS). Se você preferir preparar já, o esboço da seção 4.5 é o ponto de partida.

## 5. Q159-11: Imposto Seletivo

### 5.1 O que a LC 227 mudou

| Artigo | Redação da LC 227 | Efeito |
|---|---|---|
| 414, III, c | O valor de referência é a base na **comercialização e na importação de produtos fumígenos**. | Os fumígenos passam a ter base própria, não a de venda. |
| 414, VI | Nas demais hipóteses, a base é o **valor de mercado do bem**. | Inciso novo: fecha o artigo com uma base de reserva. |
| 424, I | O contribuinte é o **fabricante**, no primeiro fornecimento, na incorporação do bem ao ativo imobilizado, na tradição em transação não onerosa ou no consumo do bem. | O contribuinte passa a ser identificado por quatro momentos, não só pelo primeiro fornecimento. |
| 434, § 2º-A | Na importação de fumígenos com alíquota ad valorem, a base é a **maior** entre a do art. 414, III, c, e a do § 2º (valor aduaneiro mais Imposto de Importação). | Duas bases calculadas e a maior vale. |

O texto anterior desses dispositivos não está no ambiente (só o consolidado, que já traz a nova redação).

Outros artigos do IS que a LC 227 alterou e já têm destino: art. 422, §§ 2º e 5º (teto de 0,25% para minerais e escalonamento 2029 a 2033), tratados como linhas com vigência (anexo B do documento 159).

### 5.2 O que o dicionário tem e o que falta

| Ponto | O que o dicionário tem hoje | Falta |
|---|---|---|
| Quais bens e serviços | `Cad_NCM_Imposto_Seletivo` (11 campos; NCM em qualquer nível, `Ex_Descricao`, tipo de alíquota ad valorem, específica ou **mista**, valor específico com unidade) e a lista legal `imposto_seletivo` em `Cad_Lista_Legal_Item` (pertinência e exceção da ZFM); `Sujeito_Imposto_Seletivo` no produto. | **Dois caminhos para a alíquota**: `Cad_NCM_Imposto_Seletivo` (suporta mista e específica) e a lista legal com `ID_Aliquota` (D-N295), cuja entidade `Cad_Aliquota` só tem percentual e não carrega valor por unidade. Precisa de uma regra única. |
| Fato gerador e contribuinte | Nada específico. O IS usa `Mov_Apuracao_Tributo_Item` com `ID_Imposto` = imposto seletivo. | Nenhum campo diz **qual** dos oito momentos do art. 412 ocorreu nem **quem** é o contribuinte (art. 424: fabricante, importador, arrematante, produtor-extrativista, fornecedor do serviço). |
| Base de cálculo | `Base_Calculo_Bruta`, `Base_Calculo_Efetiva`, `Forma_Tributacao` (ad valorem, específica, pauta), `Quantidade_Tributada`, `Valor_Especifico_Unidade`. | Nenhum campo diz **qual das seis bases do art. 414** foi usada (venda, arremate, valor de referência, valor contábil, receita própria, valor de mercado), e a importação tem outra (valor aduaneiro mais II). |
| Valor de referência | Não existe. Há valor de mercado (`Mov_Valor_Mercado_Apuracao`, `Cad_Regra_Valor_Mercado`) para o art. 5º e para locação. | O valor de referência (art. 414, § 2º: metodologia por ato do chefe do Executivo; § 3º: nos fumígenos, o preço de venda no varejo) não tem campo. |
| Valor de mercado (art. 414, VI) | `hipotese_valor_mercado` tem os casos do art. 5º, brinde e permuta. | Valor novo no domínio: IS, demais hipóteses (sem campo novo). |
| Importação | A Duimp e o Imposto de Importação existem (documentos 141 a 144). | Falta a regra de duas bases e o ponto de comparação (art. 434, § 2º-A); cabe em `Cad_Is_Hipotese_Base` e no aviso do Motor. |
| Cálculo misto | `Forma_Tributacao` tem um valor por linha de apuração; o documento 10 lê o IS misto como duas linhas (ad valorem e específica). | Confirmar que as duas linhas somam no documento e aparecem juntas (Q196-7). |

### 5.3 A MP 1.399/2026 (fonte secundária)

**Atenção.** Li três páginas (Fiscoplan, TaxUp e DGABC). O texto oficial da MP no Planalto não abriu (a permissão não foi respondida), e uma quarta página (Canal Rural) falhou. **Tudo abaixo é leitura de terceiros e pode mudar** (a MP precisa ser votada em até 120 dias). O que as páginas dizem, e o que cada ponto exigiria do dicionário:

| O que as fontes dizem | O dicionário comporta? |
|---|---|
| MP 1.399/2026, publicada em 04/11/2026; efeitos desde **02/02/2027**; regime transitório até 31/12/2027. | Sim: alíquota com vigência. |
| **Cigarros: alíquota mista**, 66,7% ad valorem mais R$ 3,50 por vintena (as fontes divergem: maço ou vintena). | Em parte: `Cad_NCM_Imposto_Seletivo` tem tipo mista, valor específico e unidade; confirmar a unidade "vintena" em `Cad_Unidade_Medida`. |
| **Base dos cigarros:** valor de referência = 15% do preço de venda a varejo, quando o preço é tabelado; sem preço tabelado, o valor líquido da primeira operação entre partes não relacionadas, sem ICMS, CBS e IBS. | **Não.** Não há preço de varejo tabelado nem metodologia (seção 5.4, Q196-9). |
| **Importação:** base = valor aduaneiro mais II, com **fatores de ajuste** (1,17 para veículos, embarcações e aeronaves; 1,45 para bebidas). | **Não.** Os fatores não têm campo. |
| **Veículos:** alíquota-base de 6,3% (passeio) ou 3,9% (comerciais), com **ajustes em pontos percentuais por cinco critérios** e fator de conversão 1,21. | **Não.** Uma alíquota por NCM não comporta ajustes por critério do veículo. |
| Bebidas: cerveja 4,2%; alcoólicas em geral 8%; vermutes 12%; destilados 24%; açucaradas 2,6%. Minerais: 0% até 31/12/2027. | Sim: alíquota por NCM com vigência. |

Por isso **nenhum número da MP entra em carga**, e o desenho abaixo não depende deles. Se o texto oficial confirmar os fatores de importação e os ajustes dos veículos, abre-se um documento próprio (Q196-10).

### 5.4 O desenho proposto

**Regra de partida (sua, 10/11/2026): o NCM é a base da segregação dos tributos.** O art. 409, § 1º, diz o mesmo: o IS incide sobre os bens "classificados nos códigos da NCM/SH" (e o carvão mineral) e sobre os serviços listados no Anexo XVII, em sete grupos. O desenho segue esse caminho, sem escolha digitada pelo usuário:

1. o produto tem NCM (`Cad_Produto_Servico` e `Cad_Classificacao_Mercadoria`);
2. o NCM, em qualquer nível (vale para os descendentes), acha a linha de `Cad_NCM_Imposto_Seletivo`, que dá a alíquota, o tipo e o **grupo**;
3. o grupo e o momento do fato gerador (art. 412) acham a linha de `Cad_Is_Hipotese_Base`, que dá o contribuinte e a base; a linha com grupo vale sobre a linha sem grupo.

**Três consequências.** (a) O fumígeno deixa de ser um escopo digitado: a primeira versão deste documento tinha um campo `Escopo_Produto` com três valores, que **substituí** pelo grupo que vem do NCM (`ID_Grupo_Produto_Is`). (b) O `Sujeito_Imposto_Seletivo` do produto passa a ser **derivado** do NCM, e não digitado (Q196-11). (c) Os **serviços** do Anexo XVII (concursos de prognósticos e fantasy sport) não têm NCM: ficam pela NBS (`Cad_NBS`) na lista legal do tipo `imposto_seletivo`, com a alíquota em `Cad_Aliquota` (só percentual; confirmar na Q196-8). **Embalagem:** o art. 409, § 2º, só alcança fumígenos e bebidas alcoólicas "em embalagem primária"; o grupo vindo do NCM diz quando o aviso vale, e o Motor pede para conferir a embalagem (Q196-11).

**Cad_Is_Hipotese_Base** (entidade nova, mestre com identidade e versão). Uma linha por hipótese do art. 412, aberta quando a base muda por fumígeno. Ela responde, para cada fato gerador do IS, **quem é o contribuinte** e **qual é a base**, e fica fora do cálculo da alíquota.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Is_Hipotese_Base** | *identificador* | Identidade da linha. |
| **ID_Is_Hipotese_Base_Versao** | *identificador da versão* | Chave da versão, padrão da Fase 0. |
| **ID_Hipotese_Fato_Gerador_Is** | *referência (Cad_Classe_Sistema, domínio = hipotese_fato_gerador_is) — identidade* | Qual momento do art. 412: primeiro fornecimento, arrematação, transferência não onerosa, incorporação ao ativo imobilizado, extração de bem mineral, consumo pelo fabricante, fornecimento ou pagamento do serviço, importação. Domínio novo, 8 valores. |
| **ID_Grupo_Produto_Is** | *referência (Cad_Classe_Sistema, domínio = grupo_produto_is), opcional — identidade* | O grupo do art. 409, § 1º, que vem do **NCM** do produto (`Cad_NCM_Imposto_Seletivo.ID_Grupo_Produto_Is`). Vazio = linha padrão, que vale para todos os grupos; a linha com grupo vale sobre a linha sem grupo (por exemplo, fumígenos: art. 414, III, c, e art. 434, § 2º-A). |
| **ID_Contribuinte_Tipo** | *referência (Cad_Classe_Sistema, domínio = tipo_contribuinte_is)* | Quem é o contribuinte nesta hipótese (art. 424): fabricante, importador, arrematante, produtor-extrativista, fornecedor do serviço. Domínio novo, 5 valores. |
| **ID_Base_Calculo_Tipo** | *referência (Cad_Classe_Sistema, domínio = tipo_base_calculo_is)* | A base do art. 414: valor de venda, valor de arremate, valor de referência, valor contábil de incorporação ao ativo, receita própria da entidade, valor de mercado; e, na importação, valor aduaneiro mais o Imposto de Importação (art. 434, § 2º). Domínio novo, 7 valores. |
| **ID_Base_Calculo_Tipo_Alternativa** | *referência (Cad_Classe_Sistema, domínio = tipo_base_calculo_is), opcional* | Só na importação de fumígenos com alíquota ad valorem: a base é a **maior** entre esta e a principal (art. 434, § 2º-A). |
| **Base_Minima_Valor_Mercado_Parte_Relacionada** | *booleano* | Verdadeiro quando a comercialização entre partes relacionadas, com alíquota ad valorem e sem valor de referência, não pode ter base inferior ao valor de mercado (art. 416). O valor de mercado usa `Mov_Valor_Mercado_Apuracao`. |
| **Descricao_Momento** | *texto* | O texto do art. 412 para a tela (por exemplo, "o que ocorrer primeiro: fornecimento ou pagamento do serviço"). |
| **Fundamento_Legal** | *texto* | Arts. 412, 414, 416, 424 e 434 da LC 214, com a LC 227. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale; 31/12/9999 quando em aberto. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**Carga proposta (11 linhas, todas provisórias):**

| Hipótese (art. 412) | Grupo (do NCM) | Contribuinte (art. 424) | Base (art. 414 e 434) |
|---|---|---|---|
| Primeiro fornecimento (I) | vazio (padrão) | Fabricante | Valor de venda (414, I); partes relacionadas: não inferior ao valor de mercado (416) |
| Primeiro fornecimento (I) | fumígenos | Fabricante | Valor de referência (414, III, c) |
| Arrematação em leilão (II) | vazio (padrão) | Arrematante | Valor de arremate (414, II) |
| Transferência não onerosa (III) | vazio (padrão) | Fabricante | Valor de referência (414, III, a) |
| Incorporação ao ativo imobilizado (IV) | vazio (padrão) | Fabricante | Valor contábil de incorporação (414, IV) |
| Extração de bem mineral (V) | vazio (padrão) | Produtor-extrativista | Valor de referência (414, III, b) |
| Consumo pelo fabricante (VI) | vazio (padrão) | Fabricante | Valor de referência (414, III, a) |
| Fornecimento ou pagamento do serviço (VII) | vazio (padrão) | Fornecedor do serviço | Receita própria da entidade (414, V) |
| Importação (VIII) | vazio (padrão) | Importador | Valor aduaneiro mais II (434, § 2º) |
| Importação (VIII) | fumígenos | Importador | A maior entre o valor de referência (414, III, c) e o valor aduaneiro mais II (434, § 2º-A) |
| Demais hipóteses | vazio (padrão) | conforme o caso | Valor de mercado (414, VI) |

**Domínios novos (4, 27 valores):** `hipotese_fato_gerador_is` (8), `tipo_contribuinte_is` (5), `tipo_base_calculo_is` (7) e `grupo_produto_is` (7, os incisos do art. 409, § 1º: veículos; embarcações e aeronaves; produtos fumígenos; bebidas alcoólicas; bebidas açucaradas; bens minerais; concursos de prognósticos e fantasy sport). Mais um valor em `hipotese_valor_mercado` (IS, demais hipóteses), sem campo.

**Campos novos nas existentes (4):**

**Mov_Apuracao_Tributo_Item** (+2)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Is_Hipotese_Base** | *referência (Cad_Is_Hipotese_Base), opcional* | Só quando ID_Imposto = imposto_seletivo: a linha da hipótese e da base aplicada, para a auditoria. |
| **Valor_Referencia_Informado** | *número, opcional* | Só quando a base é o valor de referência (art. 414, III): o valor informado pelo usuário ou sugerido pelo Motor. O ERP avisa se estiver vazio; enquanto não houver ato do Poder Executivo com a metodologia (art. 414, § 2º), o valor é digitado. |

**Mov_Auto_Infracao** (+1)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **Ente_Federativo_Lancamento** | *enumeração {uniao, estado, distrito_federal, municipio}, opcional* | Art. 330, § 1º, VII: o auto de infração do IBS traz o ente federativo responsável pelo lançamento. Quem autuou (nome do órgão) continua em Orgao_Autuante. |

**Cad_NCM_Imposto_Seletivo** (+1)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Grupo_Produto_Is** | *referência (Cad_Classe_Sistema, domínio = grupo_produto_is)* | Qual dos sete grupos do art. 409, § 1º, este NCM (e o `Ex_Descricao`) alcança. É o que liga o NCM à hipótese e à base de `Cad_Is_Hipotese_Base`. Carga provisória: o grupo de cada linha existente. |

**O que não faz.** Não calcula a alíquota (continua em `Cad_NCM_Imposto_Seletivo`), não calcula o valor de referência e não decide quem é "fabricante" numa industrialização por encomenda (C232). O ERP avisa quando falta a hipótese ou o valor de referência.

**Regra única para a alíquota do IS (Q196-8).** Para os **bens (NCM)**, recomendo que **`Cad_NCM_Imposto_Seletivo` seja a única fonte da alíquota e do grupo** (ela já suporta a alíquota mista, a específica e a unidade); a lista legal do tipo `imposto_seletivo` guarda só a **exceção da ZFM**, sem `ID_Aliquota` para bens (o `ID_Aliquota` continua para o IPI e os demais). Para os **serviços (NBS, Anexo XVII)**, a lista legal com `ID_Aliquota` e `Cad_Aliquota`, que só carrega percentual e basta para o serviço. Isso corrige a D-N295 só para os bens.

**Valor de referência (Q196-9).** `Cad_Is_Valor_Referencia` (um esboço de cerca de 12 campos: grupo ou NCM, método, percentual do preço de varejo, fundamento, situação do dado e vigência) **só depois** do texto oficial da MP e do ato do Executivo do art. 414, § 2º. Até lá, `Valor_Referencia_Informado` no item, com aviso.

## 6. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q196-1** | **Multas:** (A+) manter a D-N284 e registrar os nove avisos do Motor da seção 3.4; (A) só registrar, sem avisos; ou (B) catálogo, UPF e simulação (3 entidades, 51 campos)? | **A+.** Não custa entidade, e B espera a C230 e o ato da UPF. |
| **Q196-2** | Corrigir o domínio `tipo_penalidade_ibs_cbs` para **29 valores** (acrescentar `oficio_50_declaracao_correta`, art. 341-F, § 3º) e `Percentual_Multa_Aplicado` para 50, 75, 100 ou 150 no art. 341-F? | Sim. É correção do anexo A do 159. |
| **Q196-3** | Acrescentar `Ente_Federativo_Lancamento` (+1 campo) em `Mov_Auto_Infracao` (art. 330, § 1º, VII)? | Sim. |
| **Q196-4** | Registrar os **nove avisos** da seção 3.4 como texto do Motor (sem programar)? | Sim. É a regra da casa. |
| **Q196-5** | **Documento consolidado:** aprovar os **dez pontos** da seção 4.4 como a lista de leitura do ato conjunto e o **gatilho** (ato ou nota técnica publicado, ou cliente que emita consolidado), sem campo agora? | Sim. |
| **Q196-6** | Preferir preparar já o esboço da seção 4.5 (1 entidade, 12 campos e 3 campos no documento)? | Não agora. Mexe na regra "um documento, uma origem" sem leiaute. |
| **Q196-7** | **Imposto Seletivo:** aprovar `Cad_Is_Hipotese_Base` (15 campos, 11 linhas de carga provisória), os 4 domínios novos (inclusive `grupo_produto_is`), o campo `ID_Grupo_Produto_Is` em `Cad_NCM_Imposto_Seletivo` e os 2 campos de `Mov_Apuracao_Tributo_Item`? E confirmar que o IS misto do cigarro é gravado em duas linhas de apuração (ad valorem e específica) que somam no documento? | Sim. |
| **Q196-8** | Para **bens**, `Cad_NCM_Imposto_Seletivo` passa a ser a **única fonte da alíquota e do grupo do IS**, e a lista legal `imposto_seletivo` guarda só a exceção da ZFM (sem `ID_Aliquota` para bens); para **serviços** (NBS, Anexo XVII), a lista legal com `ID_Aliquota`? Corrige a D-N295 só para bens. | Sim. `Cad_Aliquota` não carrega valor por unidade, e o serviço só tem percentual. |
| **Q196-9** | **Valor de referência:** até haver o ato do art. 414, § 2º, ele é informado no item (`Valor_Referencia_Informado`), com aviso; `Cad_Is_Valor_Referencia` só com o texto oficial? | Sim. |
| **Q196-10** | Você envia o **texto oficial da MP 1.399/2026** (e, quando sair, o ato do Executivo do art. 414, § 2º)? Com ele, confiro os ajustes dos veículos, os fatores de importação, a unidade da vintena e a base dos fumígenos. | Sim. Sem ele, nada da seção 5.3 entra em carga. |
| **Q196-11** | **O NCM manda:** o `Sujeito_Imposto_Seletivo` de `Cad_Produto_Servico` passa a ser **derivado** do NCM (ou da NBS) e não digitado, com aviso quando o NCM do produto não achar linha? E, para fumígenos e bebidas alcoólicas (só tributados em embalagem primária, art. 409, § 2º), o Motor avisa para conferir a embalagem, sem campo? | Sim aos dois. É a sua regra: o NCM é a base da segregação dos tributos. |

**Perguntas ao contador.** Ficam só no documento 188 (D-N501), na Parte 7, com campo de resposta.

| Nº | Pergunta | No documento 188 |
|---|---|---|
| **Q196-C1** | A multa de 100% ou 66% do "tributo de referência" (art. 341-G, § 5º) incide **em separado** sobre o IBS e sobre a CBS, ou sobre a soma? E o IBS de 2027 a 2032 é mesmo o dobro da alíquota de referência da CBS? | C230 |
| **Q196-C2** | O adquirente contribuinte do regime regular pode apropriar crédito com base em **documento fiscal consolidado**, e como a operação é identificada para o crédito (art. 47)? | C231 |
| **Q196-C3** | No IS, quem é o **fabricante** (art. 424, I) quando a industrialização é por encomenda, e o valor de referência dos fumígenos vem do preço de varejo tabelado? | C232 |

## 7. Como conferi e limites

- **Texto da lei.** Li os arts. 341-A a 341-H, 330, 348, 22, 60, 414, 424 e 434 no texto da LC 227 e no consolidado do Planalto. O texto anterior dos arts. 414, 424 e 434 não está no ambiente.
- **Dicionário.** Procurei pelo nome de entidade e de campo, e pela descrição, no modelo da revisão 35 (1.138 entidades). "O dicionário tem" é por busca, não por conferência campo a campo.
- **Fontes secundárias.** A MP 1.399/2026 e a história do documento consolidado vêm de páginas de terceiros. O texto oficial da MP não abriu e não tentei outro caminho. Nada do que é número da MP entra em carga.
- **Exemplos.** As alíquotas de referência dos exemplos são hipotéticas. Os resultados são aritmética sobre o texto, e não parecer.
- **Contagens.** São a revisão 35, mais o documento 159 e mais este, somadas por mim; a conferência pelo gerador só acontece no "consolidar".
- **Nada foi validado pelo contador.** As cargas são provisórias.

## 8. Resultado

Nada aplicado (1.138 entidades e 12.769 campos). Se você aprovar o recomendado (A+ nas multas, sem campo no consolidado, `Cad_Is_Hipotese_Base` no IS), este documento acrescenta **+1 entidade e +19 campos** ao que o 159 propôs: **1.144 entidades, 12.860 campos, 3.365 campos de referência e 353 domínios** na revisão 36 (soma minha, a conferir no "consolidar"). A opção B das multas acrescentaria 3 entidades e 51 campos, e o esboço do consolidado, 1 entidade e 15 campos.

