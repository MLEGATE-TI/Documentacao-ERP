# Etapa 4: Pós-Emprego, Segmentos, Partes Relacionadas, Lucro por Ação e ANTT — Documento 386

*Mlegate · ERP · Dicionário de dados · 29/12/2026 · versão 2 (**aplicada na revisão 108**; documento 387)*

*É a etapa 4 do documento 371, o próximo passo depois da revisão 107 (D-N995).*

# 1. Resposta

**O ERP tem hoje só o começo de três temas:** o vínculo com partes relacionadas (feito para a ECF), a quantidade de ações do capital e o cadastro das demonstrações. O resto falta.

| **Tema** | **O que o ERP passa a fazer** | **Tabelas novas** |
|--------------------|--------------------------------------------------|----------|
| **Pós-emprego** | Lança a pensão e o plano de saúde do aposentado com o laudo do atuário | 3 |
| **Ações a empregados** | Reconhece a despesa ao longo do prazo e controla o imposto | 3 |
| **Segmentos** | Abre o resultado por negócio, produto e país | 3 |
| **Partes relacionadas** | Monta a nota, a remuneração dos diretores e o aviso à CVM | 3 |
| **Lucro por ação** | Calcula o básico e o diluído | 4 |
| **ANTT** | Mantém o livro da ferrovia e gera os relatórios | 2 |

São **18 tabelas**, numa estimativa.

**Quem usa:** segmentos e lucro por ação são de **companhia aberta**. Partes relacionadas serve também à CAIXA Cartões Holding, que é estatal. A ANTT é só para ferrovia.

# 2. Pós-emprego

| **Tipo de plano** ([CPC 33](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol110.pdf)) | **Quem corre o risco** | **No ERP** |
|--------------------------|----------------|------------------------------|
| **Contribuição definida** | O empregado | Despesa do mês. Já funciona |
| **Benefício definido** e saúde do aposentado | A empresa | Dívida no balanço, com laudo |

**O ERP não faz o cálculo do atuário.** Recebe o laudo e divide o resultado.

**Exemplo de um ano, com taxa de 10%:**

| **Movimento** | **Dívida com os empregados** | **Dinheiro do plano** |
|------------------------------|----------------|----------------|
| Início | 100.000,00 | 80.000,00 |
| Juros | 10.000,00 | 8.000,00 |
| Direito ganho no ano | 5.000,00 | |
| Contribuição da empresa | | 4.000,00 |
| Benefícios pagos | -6.000,00 | -6.000,00 |
| Esperado | 109.000,00 | 86.000,00 |
| Laudo do fim do ano | 112.000,00 | 85.000,00 |

| **Para onde vai** | **Conta** | **Valor** |
|------------------------------|--------------------------|----------------|
| **Resultado** | 5.000 + (10.000 - 8.000) | **7.000,00** |
| **Patrimônio** | 3.000 da dívida + 1.000 do plano | **4.000,00** |
| **Dívida no balanço** | De 20.000 para 112.000 - 85.000 | **27.000,00** |

- **O que vai ao patrimônio não volta ao resultado** depois.
- **Plano com sobra:** o ativo tem teto. Só entra o que a empresa pode receber de volta ou pagar a menos.
- **Imposto de renda, previdência privada:** a contribuição é dedutível até **20%** dos salários de quem participa do plano ([Lei 9.532](https://www.planalto.gov.br/ccivil_03/leis/l9532.htm), art. 11, § 2º).
- **Plano de saúde:** é dedutível ([Lei 9.249](https://www.planalto.gov.br/ccivil_03/leis/l9249.htm), art. 13, V). A provisão espera o pagamento (leitura minha).

# 3. Ações a empregados

A empresa promete ações a quem ficar um certo tempo. A despesa é dividida por esse tempo ([CPC 10](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_10_R1_rev_14.pdf)).

> 1.000 opções de 12,00 cada, por três anos, e 10% das pessoas devem sair: 1.000 x 90% x 12,00 ÷ 3 = **3.600,00 por ano**.

- **Paga em ações:** o preço é o do dia da promessa e não muda mais. O valor vai ao patrimônio.
- **Paga em dinheiro:** vira dívida, com o preço refeito em cada balanço.
- **Imposto de renda:** o ERP soma de volta a despesa. Ela só é dedutível quando a ação é entregue ou o valor é pago ([Lei 12.973](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12973.htm), art. 33).

# 4. Segmentos

É o resultado de cada negócio, **como a diretoria olha** ([CPC 22](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_22_rev_08.pdf)). A Vale tem dois: minério de ferro e metais básicos.

**Quem entra:** o segmento que chega a **10%** da receita, do lucro ou do ativo. Os que entram precisam somar **75%** da receita de fora.

| **Segmento** | **Receita** | **Parte** | **Aparece?** |
|------------------------|------------|------------|------------------------|
| A | 700,00 | 70% | Sim |
| B | 200,00 | 20% | Sim |
| C | 60,00 | 6% | Não, se o lucro e o ativo também ficarem abaixo de 10% |
| D | 40,00 | 4% | Não, pela mesma regra |
| **A + B** | **900,00** | **90%** | Passou de 75%. C e D viram "outros" |

- **O ERP usa as dimensões que já existem** (unidade de negócio, centro de custo). A empresa só diz qual vai para qual segmento.
- **O total tem de bater** com a demonstração do resultado. A diferença aparece explicada.
- **Também saem:** receita por produto, por país e cada cliente com 10% ou mais.
- **Mudou a estrutura:** o ERP refaz os anos anteriores.

# 5. Partes relacionadas

O cadastro de vínculos existe, mas só com a lista da ECF. **Proponho completar esse cadastro**, sem criar outro, com o que falta: influência significativa, controle conjunto, plano de pensão, diretor e família próxima ([CPC 05](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_05_R1_rev06_Consolidado.pdf), item 9).

| **O que sai** | **Detalhe** |
|------------------------------|--------------------------------------------------|
| **Nota das transações** | Valor, saldo, prazo, garantia e perda, por tipo de parte (itens 18 e 19) |
| **Remuneração dos diretores** | Total e cinco partes: curto prazo, pós-emprego, longo prazo, rescisão e ações (item 17) |
| **Controladora** | O nome sai mesmo sem transação (item 13) |
| **Estatal** | Nota mais curta para operações com o governo (itens 25 a 27) |

**Aviso à CVM, só para companhia aberta:** a transação que passar de **R$ 50 milhões ou 1% do ativo**, o que for menor, precisa ser comunicada em **sete dias úteis** ([Resolução CVM 80](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/legislacao/resolucoes/anexos/001/resol080consolid.pdf), art. 33, XXXII, e Anexo F). O ERP soma as transações ligadas entre si e avisa antes de assinar. Ficam fora, em regra, as controladas e o salário dos diretores.

**Estatal:** a política de partes relacionadas é revista todo ano ([Decreto 8.945](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8945.htm), art. 13, VII). O ERP avisa o prazo.

# 6. Lucro por ação

**Exemplo:** lucro de 1.200.000,00. São 1.000.000 de ações, e a empresa recompra 100.000 em 01/07/2027. Há 50.000 opções a 8,00, com a ação valendo 10,00 em média.

| **Conta** ([CPC 41](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol113.pdf)) | **Ações** | **Por ação** |
|----------------------------------------------|----------------|------------|
| **Básico:** média pelos dias em circulação | 949.589 | **1,2637** |
| Opções: 50.000 menos as que o dinheiro delas compraria (40.000) | 10.000 | |
| **Diluído** | 959.589 | **1,2505** |

- **Ação em tesouraria** não conta.
- **Bonificação e desdobramento** refazem todos os anos mostrados.
- **Ação preferencial negociada** tem a sua conta, por classe.
- **O que aumentaria o lucro por ação** fica fora do diluído.

# 7. ANTT

A ferrovia segue o [Manual de Contabilidade da ANTT](https://www.gov.br/antt/pt-br/assuntos/ferrovias/manuais-das-ferrovias/arquivos/manual-de-contabilidade-3a-edicao-revisao-02.pdf), obrigatório desde 02/01/2021 ([Resolução 5.915](https://anttlegis.antt.gov.br/action/ActionDatalegis.php?acao=abrirTextoAto&link=S&tipo=RES&numeroAto=00005915&seqAto=000&valorAno=2020&orgao=DG/ANTT/MI&cod_modulo=161&cod_menu=7796)).

**O ponto que muda o desenho:** o manual exige o plano de contas **dele** e não aceita montar o balancete convertendo saldos de outro plano. Um de-para de saldos, como o da ECD, não serve.

| **Empresa** | **Proposta** |
|------------------------------|--------------------------------------------------|
| **Só ferrovia** | Usa o plano da ANTT como o seu plano |
| **Ferrovia dentro de outra empresa**, como na Vale | Um **segundo livro**: cada lançamento da ferrovia já nasce também na conta da ANTT |

| **Envio** ([Resolução 2.495](https://anttlegis.antt.gov.br/action/ActionDatalegis.php?acao=abrirTextoAto&link=S&tipo=RES&numeroAto=00002495&seqAto=000&valorAno=2007&orgao=DG/ANTT/MT&cod_modulo=424&cod_menu=7148), art. 1º) | **Prazo** |
|----------------------------------------------|------------------------------|
| Balancetes dos três meses, até o 3º grau | 45 dias depois do trimestre |
| Balanço completo, com notas e auditoria | 15 de maio |

O envio é pelo sistema SIREF. O atraso tem multa, calculada pela maior tarifa da malha (art. 2º). O manual pede ainda cinco relatórios: bens, receitas alternativas, conciliação, pessoal e obras em andamento.

# 8. O que muda no dicionário

| **Onde** | **O quê** |
|------------------------|------------------------------------------------------|
| **Vínculo do participante** | A categoria do CPC 05, ao lado da lista da ECF |
| **Plano de contas** | Uma finalidade nova: **regulatório** |
| **Capital social** | Continua com o total. As ações por classe e os eventos ficam nas tabelas novas |
| **Imposto diferido** | Duas origens novas: pós-emprego e ações a empregados |

Tudo nasce **desligado** e se liga por empresa.

# 9. O que o balanço da Vale já mostra

Achei as [demonstrações de 2025](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/a07481cc-5a25-5356-cffa-99bdb817cb90?origin=2) e li até a nota 14. Valores em milhões de reais.

| **Tema** | **O que está lá** | **O ERP atende?** |
|------------------|----------------------------------------|------------------------|
| **Segmentos** | Dois, medidos pelo EBITDA ajustado. Nenhum cliente com 10% em 2025 | Com esta etapa |
| **Lucro por ação** | R$ 3,24 básico e R$ 3,23 diluído | Com esta etapa |
| **Desmobilização e barragens** | 4.774 no curto prazo e 29.128 no longo | Sim, desde a revisão 107 |
| **Hedge** | Em 2024 e 2025, só o de investimento no exterior | Sim |
| **Juros da obra** | 126 em 2025 | Sim |
| **Estéril** | Na produção vai ao estoque, menos em campanhas para chegar a depósitos mais fundos | Sim. A campanha entra como uma **área** |

# 10. Como li as fontes

- **Direto no texto, no Planalto:** as leis e o Decreto 8.945, nos artigos citados.
- **Inteiros, por programa:** CPC 05, CPC 22 e as duas resoluções da ANTT.
- **Em parte:** no CPC 33, os itens 1 a 37; a divisão entre resultado e patrimônio veio de resumo. No CPC 10, os itens 1 a 31. No CPC 41, os itens 2 a 53.
- **Manual da ANTT:** li cerca de um terço. A exigência do plano único veio de **resumo**. É o que mais precisa ser conferido, nas seções 5.3.1, 5.3.2 e 6.
- **Resolução CVM 80:** o artigo, no texto da CVM. O Anexo F, numa cópia de 2022 de site privado.
- **Vale:** não li as notas 14 a 34 (hedge, pós-emprego, partes relacionadas e ações).
- **Não achei:** o formato do arquivo do SIREF.

# 11. Perguntas

*Todas aprovadas em 29/12/2026, pela recomendação (D-N996). O que mudou na aplicação está no documento 387, seções 3 e 4.*

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q386-1** | Entra o pós-emprego, com o laudo do atuário informado? | **Sim.** O ERP não calcula o laudo |
| **Q386-2** | Entram as ações a empregados? | **Sim** |
| **Q386-3** | O segmento sai das dimensões contábeis que já existem? | **Sim** |
| **Q386-4** | As partes relacionadas usam o cadastro que já existe, completado? | **Sim.** Continua só o contador alterando |
| **Q386-5** | Entra o aviso de sete dias úteis à CVM? | **Sim**, só para companhia aberta |
| **Q386-6** | Entra o lucro por ação, básico e diluído? | **Sim** |
| **Q386-7** | Na ferrovia dentro de outra empresa, segundo livro, lançamento por lançamento? | **Sim.** Antes de aplicar, eu leio as seções do manual que faltam |
| **Q386-8** | Os relatórios da ANTT saem em planilha até termos o formato do SIREF? | **Sim** |
| **Q386-9** | Depois, a etapa 5: custos públicos e consórcios? | **Sim** |
