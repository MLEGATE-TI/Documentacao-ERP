# MD-02 Módulo Setor Automotivo, volume 2: documentos 207, 209, 215, 235, 238, 239

*Mlegate · ERP · 07/12/2026 · versão 1*

*Volume 2 de 2 do **destino MD-02** (parte do nº 31 do inventário). O volume 1 traz o resumo, o desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e os limites. Aqui estão, **inteiros e sem alteração**, os documentos 207, 209, 215, 235, 238, 239.*

# Origem: documento 207

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Alíquota de IPI de 31/12/2025 das posições 8702 a 8704 e as Notas Complementares: carga provisória da `Al` da Lei 9.826 — Documento 207

> **O que este documento faz.** Na Q205-4 você aprovou que eu preparasse, em documento próprio, a **tabela da alíquota de IPI de 31/12/2025** das posições 8702 a 8704, como carga provisória da `Al` do crédito presumido da Lei 9.826 (documento 202). Li o **Decreto 12.549/2025** que você enviou (Anexos I a V) e a Tipi que você enviou antes. A tabela está no Anexo A (**85 linhas**: 56 códigos de NCM e 29 destaques "Ex"). Ao montá-la achei que **uma tabela por NCM não basta**: as Notas Complementares NC (87-13) e NC (87-14), em vigor até 31/12/2026, mudam a alíquota **veículo a veículo** (propulsão, eficiência, potência, desempenho estrutural e reciclabilidade). Por isso o documento também propõe **onde o ERP guarda a `Al` calculada para cada ficha de veículo**.
>
> **Resposta (11/11/2026, D-N566):** "Q207-1 a Q207-6 - Seguir com as recomendações" (a Q207-7 já estava respondida, D-N565). O documento está **aprovado inteiro**; as recomendações "sim, provisório" das Q207-1 (carga de 85 linhas) e Q207-6 (`Al` zero da versão sustentável) valem como provisórias. **Ainda não aplicado ao dicionário**: entra no próximo "consolidar".

> **Nada foi aplicado ao dicionário.** Ele está na revisão 41 (1.201 entidades e 13.801 campos). Este documento só vale com a sua resposta às Q207-1 a Q207-6 (a Q207-7 foi respondida em 11/11/2026: a Receita não publica outra Tipi).

*Fontes: Decreto 12.549, de 10/07/2025 (arts. 1º a 8º; Anexos I, II, III, IV e V; texto do Planalto, impresso em 10/11/2026), que você enviou, **e o texto do DOU de 11/07/2025, edição 129, seção 1, página 1 (três PDFs, impressos em 11/11/2026), que você enviou depois**; Tipi 2022 com atualizações até o ADE RFB 1/2026 (posições 87.02 a 87.08 e as Notas Complementares NC 87-1 a NC 87-12), que você enviou em 10/11/2026 (**e em planilha, "TIPI 2022 - Atualizada ADE 001-2026.xlsx", enviada em 11/11/2026: a coluna "Tipi enviada" das 85 linhas confere com ela, sem diferença; a planilha só traz a tabela, sem as Notas Complementares**); documentos 202, 204 e 205 e o dicionário na revisão 41.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **A alíquota que vale em 31/12/2025 é a do Decreto 12.549, e não a da Tipi enviada.** O decreto altera as posições 87.03 e 87.04 (e seus "Ex") e produz efeitos desde **01/11/2025** (art. 8º, II; só o art. 4º e a NC (87-15) valem desde a publicação, **11/07/2025**, art. 8º, I). Na 87.03 ele fixa **6,30%** em 19 códigos (a Tipi enviada mostra 5,27%, 9,78% e 18,81%); na 87.04 fixa 0%, 3,90% e 6,50% por destaque. A **87.02 não foi alterada**: a alíquota vem da Tipi (16,25%, 6,5% e 0%).
- **O Anexo A tem 85 linhas.** 47 vêm do decreto (34 mudam a Tipi e 13 repetem o valor dela) e 38 vêm da Tipi enviada (87.02, os códigos de 87.04 que o decreto não tocou e o código 8703.10.00). Duas linhas da Tipi, os "Ex 01" dos códigos 8703.23.10 e 8703.23.90, **ficam de fora** porque o decreto não os cita e a alíquota deles (9,78%) seria maior que a nova geral (Q207-3, C304).
- **A `Al` não é uma alíquota por NCM.** A NC (87-13) (87.03) e a NC (87-14) (87.04), "até 31 de dezembro de 2026", **somam à alíquota-base cinco ajustes** (propulsão, eficiência energética, potência, desempenho estrutural e reciclabilidade), com piso de 0%. Os mesmos ajustes já estão no dicionário (`Cad_Is_Veiculo_Ajuste`, 62 linhas de IPI de 01/11/2025 a 31/12/2026, documento 204) e os dados de cada veículo estão em `Cad_Veiculo_Versao`. A NC (87-15) **zera** o IPI da versão sustentável registrada no MDIC.
- **Efeito na fórmula da Lei 9.826** (`CP = V × Al × (1 − Al) × F`): o fator `Al × (1 − Al)` vale **0,0590** com a base de 6,30% e valia **0,1527** com os 18,81% da Tipi antiga, ou seja, **61% menos** crédito para a mesma base. Com a NC (87-15) a `Al` é zero e **o crédito do veículo é zero**. Um exemplo completo está no Anexo C.
- **Proposta:** **1 entidade nova**, `Mov_Aliquota_Ipi_Veiculo` (21 campos, 7 de referência), que guarda a `Al` de cada ficha de veículo na data de referência (alíquota-base, os cinco ajustes, a nota complementar aplicada e o resultado); **1 valor novo** (`calculada_pelo_motor`) em `Origem_Aliquota_Ipi` de `Mov_Credito_Automotivo_Apuracao_Ncm`, cuja descrição passa a dizer que a linha é **por NCM e por `Al`**; a **carga provisória de 85 linhas** nas tabelas que já existem (`Cad_Classificacao_Mercadoria.Aliquota_Ipi` e `Cad_NCM_Ex_Tipi`); 6 regras e 6 avisos do Motor. Nenhum campo novo em entidade existente e nenhum domínio novo.
- **O que não está fechado:** as NC (87-7) a (87-12) da Rota 2030 foram revogadas pelo art. 7º, mas o parágrafo único manda continuar aplicando as reduções "enquanto não vigorar a revogação"; li que **não somam** com os critérios da NC (87-13) (que já os absorvem) e **pergunto ao contador** (C303 a C307).
- **Contador:** 5 perguntas novas, C303 a C307 (documento 188, Parte 19).

## 2. O que li

| Fonte | O que li | O que tirei |
|---|---|---|
| Decreto 12.549/2025, arts. 1º a 8º | O texto inteiro | Altera as alíquotas das posições 87.03 e 87.04 e dos "Ex" (art. 1º); cria o "Ex 01" do código 8704.60.00 (art. 2º, Anexo V, 3,9%); inclui as NC (87-13), (87-14) e (87-15) (art. 3º, com alíquota mínima de 0%); condiciona a NC (87-15) a requerimento, ato de registro dos compromissos e ato do MDIC (art. 4º); revoga as NC (87-4) a (87-12) (art. 7º); efeitos na publicação para o art. 4º e a NC (87-15) e **no primeiro dia do quarto mês seguinte (01/11/2025)** para o resto (art. 8º) |
| Decreto 12.549, Anexo I | A tabela inteira (47 linhas) | 6,30% em 19 códigos de 87.03 (todos de 8703.21.00 a 8703.90.00); em 87.04, 0, 3,90 e 6,50 por código e destaque |
| DOU de 11/07/2025, edição 129 (291 páginas), e o Anexo I isolado | A página 1 (decreto e Anexos) e a procura de outros atos de IPI e das posições 87.02 a 87.04 no resto da edição | **O decreto é o mesmo** do texto do Planalto: artigos, Notas Complementares, Anexos e as 47 linhas do Anexo I, com os mesmos valores (conferi um a um com a tabela de 85 linhas). A edição não traz outro ato sobre IPI nem sobre 87.02 a 87.04; o outro decreto do dia (12.550) é da reserva da Aeronáutica. Isso vale só para a edição do dia, e não para os atos de 2025 inteiro (C307) |
| Decreto 12.549, Anexo II | NC (87-13), (87-14) e (87-15) inteiras | Cinco critérios, os mesmos valores já carregados no documento 204; listas de códigos de cada nota; versão sustentável: até 83 gCO₂/km, reciclabilidade de 80% ou mais, etapas fabris no País e categoria subcompacto, compacto, utilitário esportivo compacto ou picape compacta |
| Decreto 12.549, Anexos III e IV | As definições e as fórmulas CE2 e CE3; o índice de desempenho estrutural | Iguais ao que o documento 205 já conferiu |
| Tipi enviada, posições 87.02 a 87.08 e NC (87-1) a (87-12) | As alíquotas e as notas | A 87.02 (16,25%, 6,5% e 0%), os códigos de 87.04 não alterados pelo decreto e o 8703.10.00 (33,86%); NC (87-1): os "Ex" da 87.02 dependem de manifestação da RFB; NC (87-2): zero para ambulâncias, carros celulares e carros funerários da 87.03; NC (87-3): 6,02% no 8703.22.90 com habitáculo acima de 6 m³, com manifestação da RFB. **A Tipi enviada não incorpora o Decreto 12.549 no capítulo 87** (documento 205, C266) |
| Documentos 202, 204 e 205 | A fórmula, o uso da `Al` e os ajustes de IPI | A `Al` é a de 31/12/2025 "conforme a Tipi, inclusive Notas Complementares" (LC 214, art. 312, II); a `Al` pode ser informada no produto do projeto; `Cad_Is_Veiculo_Ajuste` tem as linhas de IPI de 01/11/2025 a 31/12/2026 |
| Dicionário, revisão 41 | `Cad_Classificacao_Mercadoria`, `Cad_NCM_Ex_Tipi`, `Cad_Veiculo_Versao`, `Cad_Is_Veiculo_Ajuste`, `Cad_Credito_Automotivo_Parametro`, `Cad_Habilitacao_Automotiva_Produto`, `Mov_Credito_Automotivo_Apuracao_Ncm`, `Mov_Nota_Fiscal_Saida_Item` | Ver a seção 3 |

## 3. O que o dicionário já tem

| O quê | Onde | O que falta |
|---|---|---|
| Alíquota de IPI por NCM, com vigência | `Cad_Classificacao_Mercadoria.Aliquota_Ipi` (só em código analítico, com `Vigencia_Inicio` e `Vigencia_Fim`) | A **carga** das posições 8702 a 8704 na versão de 01/11/2025 |
| Alíquota de IPI por destaque "Ex", com vigência | `Cad_NCM_Ex_Tipi` (`Numero_Ex`, `Aliquota_Ipi`) | A carga dos 29 destaques |
| Data de referência da `Al` | `Cad_Credito_Automotivo_Parametro` (tipo `data_referencia_aliquota_ipi`, 31/12/2025) | Nada |
| Os ajustes da NC (87-13) e (87-14) | `Cad_Is_Veiculo_Ajuste` (62 linhas de IPI, 01/11/2025 a 31/12/2026) | Nada: o Motor lê as linhas vigentes na data de referência |
| Os dados do veículo para os cinco critérios | `Cad_Veiculo_Versao` (tecnologia de propulsão, potência em kW, nível de eficiência, desempenho estrutural, nível de reciclabilidade, massa) | Nada |
| A versão sustentável | `Cad_Veiculo_Versao_Sustentavel` (documento 204) | Nada |
| A `Al` no crédito | `Cad_Habilitacao_Automotiva_Produto.Aliquota_Ipi_Referencia` (informada) e `Mov_Credito_Automotivo_Apuracao_Ncm.Aliquota_Ipi_Referencia` (gravada por NCM) | **Onde guardar a `Al` calculada com as Notas Complementares para cada ficha de veículo**, e a regra de que a linha da apuração é por NCM e por `Al` |
| A ficha do veículo no item da nota | `Mov_Nota_Fiscal_Saida_Item.ID_Veiculo_Versao` | Nada |

## 4. Achados e leituras minhas

- **(1)** **O decreto só mexe na 87.03 e na 87.04.** O art. 1º diz "posição 87.03 e 87.04 e nos respectivos destaques Ex". A 87.02 (ônibus) fica com a Tipi.
- **(2)** **A alíquota-base mudou em 01/11/2025.** O Anexo I fixa 6,30% nos códigos de 8703.21.00 a 8703.90.00, e na 87.04 muda 34 linhas da Tipi (por exemplo, o Ex 01 do 8704.21.10 passa de 5,2% para 3,9%, e os códigos 8704.31.x passam de 6,5%, 2,6% e 5,2% para 3,9%). O 8703.10.00 (neve e golfe) não está no anexo e segue com 33,86%.
- **(3)** **A `Al` depende do veículo.** As NC (87-13) e (87-14) alteram a alíquota "de acordo com o enquadramento nos critérios", e a LC 214 manda usar a alíquota "inclusive Notas Complementares". Um carro flex de 110 kW que cumpre os itens de eficiência, de desempenho estrutural e de reciclabilidade tem `Al` de 2,80%, e um diesel de mais de 290 kW (códigos 8703.3x), sem nenhuma redução, chega a 24,80% (6,30 mais 12,0 mais 6,5). **Por isso a `Al` é por ficha de veículo.**
- **(4)** **A versão sustentável zera o IPI e zera o crédito.** A NC (87-15) fixa 0% quando o veículo obtém o registro de versão sustentável do MDIC (art. 4º, III, exige um ato do MDIC que ainda não localizei). Com `Al` = 0, `Al × (1 − Al)` = 0 e o crédito presumido da Lei 9.826 daquele veículo é zero (leitura minha da fórmula do documento 202).
- **(5)** **As NC da Rota 2030 estão no limite.** O art. 7º revoga as NC (87-4) a (87-12), com efeito em 01/11/2025 (art. 8º, II). O parágrafo único diz que, "enquanto não vigorar a revogação" das NC (87-7) a (87-12), aplicam-se as reduções dos itens 3 e 4 do Anexo III e do item 6 do Anexo IV do Decreto 9.557. Li assim: em 31/12/2025 as NC (87-4) a (87-12) **já estão revogadas**; as reduções da Rota 2030 estão **dentro** da NC (87-13) (critérios de eficiência, de 2 e 1 ponto, e de desempenho estrutural, 1 ponto), e **somar as duas contaria duas vezes**. É leitura minha (C303).
- **(6)** **Os "Ex 01" de 8703.23.10 e 8703.23.90.** A Tipi enviada traz 9,78% (cilindrada de 1.500 a 2.000 cm³). O Anexo I não os cita, e a base nova de 6,30% é menor. **Não carreguei** as duas linhas: o Motor usa os 6,30% do código (C304).
- **(7)** **A NC (87-2) e a NC (87-3) continuam.** O decreto não as revoga. A NC (87-2) zera ambulâncias, carros celulares e carros funerários; a NC (87-3) fixa 6,02% no 8703.22.90 com habitáculo acima de 6 m³ (com manifestação da RFB), valor **menor** que os 6,30%. Como elas convivem com os critérios da NC (87-13), o decreto não diz (C305). Entram como hipóteses do Motor, com a ordem provisória do item 5.3.
- **(8)** **Um Ex novo.** O art. 2º e o Anexo V criam o "Ex 01" do 8704.60.00 (camionetas, furgões e semelhantes elétricos), com 3,9%.
- **(9)** **A Tipi enviada não serve para 87.03 e 87.04** (já registrado no documento 205). Para a 87.02 e para os códigos de 87.04 que o decreto não cita ela é a única fonte que tenho, e pode haver alteração de 2025 que não vi (C307).
- **(10)** **A linha da apuração tem de ser por NCM e por `Al`.** A fórmula não é linear: somar as bases de veículos com `Al` diferentes e aplicar uma `Al` só dá resultado errado. Hoje `Mov_Credito_Automotivo_Apuracao_Ncm` já grava a `Al`; basta a regra de que há **uma linha para cada par NCM e `Al`**.
- **(11)** **Depois de 31/12/2026.** As NC (87-13) a (87-15) valem "até 31 de dezembro de 2026" e o IPI do veículo cai a zero em 2027, salvo o que concorre com a Zona Franca de Manaus (documento 204, C264). Nada disso altera a `Al`, que é congelada em 31/12/2025.

## 5. Proposta

### 5.1 Como as peças se encaixam

O ERP **só registra, calcula o que a norma fecha e avisa; não bloqueia** (D-N284). A ordem é:

- **(1)** **A carga** põe na tabela de NCM e na de Ex as alíquotas do Anexo A, versão de 01/11/2025 a 31/12/9999, **provisórias** (a marca fica em `Motivo_Vigencia`, porque essas duas tabelas não têm situação do dado).
- **(2)** **O Motor lê a data de referência** (`Cad_Credito_Automotivo_Parametro`, 31/12/2025) e escolhe a versão de NCM e de Ex vigente nessa data: é a **alíquota-base**.
- **(3)** **O Motor aplica as Notas Complementares** à ficha do veículo (`Cad_Veiculo_Versao`) e grava o resultado em `Mov_Aliquota_Ipi_Veiculo`: a alíquota-base, os cinco ajustes, a nota aplicada e a `Al` final.
- **(4)** **A apuração do crédito** (`Mov_Credito_Automotivo_Apuracao_Ncm`) agrupa os itens vendidos por NCM e por `Al` e calcula `V × Al × (1 − Al) × F` em cada grupo.
- **(5)** **Avisos** (seção 6) dizem o que falta.

### 5.2 A entidade nova

#### `Mov_Aliquota_Ipi_Veiculo` (Contabilidade & Fiscal, movimento, 21 campos)

A `Al` de uma ficha de veículo na data de referência, com a conta feita: alíquota-base, ajustes das Notas Complementares e resultado. Uma linha por ficha de veículo (e produto do projeto, quando houver) e por data de referência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Aliquota_Ipi_Veiculo` | identificador | Chave. |
| `ID_Veiculo_Versao` | referência (Cad_Veiculo_Versao) | A ficha do veículo, na versão vigente na data de referência. |
| `ID_Habilitacao_Automotiva_Produto` | referência (Cad_Habilitacao_Automotiva_Produto), opcional | O produto do projeto da Lei 9.826 a que a alíquota serve. |
| `ID_Classificacao` | referência (Cad_Classificacao_Mercadoria) | A NCM analítica da ficha (posição 8702, 8703 ou 8704). |
| `ID_Ex_Tipi` | referência (Cad_NCM_Ex_Tipi), opcional | O destaque "Ex" em que a ficha se enquadra, quando houver. |
| `ID_Credito_Automotivo_Parametro` | referência (Cad_Credito_Automotivo_Parametro) | A linha `data_referencia_aliquota_ipi` que escolheu as versões lidas. |
| `Data_Referencia` | data | A data lida do parâmetro (31/12/2025), copiada para a conta ficar reproduzível. |
| `Aliquota_Base` | número | A alíquota do Ex, se houver, ou da NCM, na versão vigente na data de referência. |
| `Hipotese_Nota_Complementar` | enumeração {nenhuma, nc_87_1_ex_certificado, nc_87_2_zero, nc_87_3_fixada, nc_87_13_14_criterios, nc_87_15_versao_sustentavel} | A Nota Complementar que decidiu a alíquota. `nenhuma`: vale a base. |
| `Ajuste_Propulsao` | número, opcional | Pontos do critério 1 (NC 87-13 ou 87-14). |
| `Ajuste_Eficiencia` | número, opcional | Pontos do critério 2. |
| `Ajuste_Potencia` | número, opcional | Pontos do critério 3. |
| `Ajuste_Desempenho_Estrutural` | número, opcional | Pontos do critério 4. |
| `Ajuste_Reciclabilidade` | número, opcional | Pontos do critério 5. |
| `Aliquota_Apos_Criterios` | número | Base mais os cinco ajustes, com piso de 0 (Decreto 12.549, art. 3º, parágrafo único). Igual à base quando não há critérios. |
| `Aliquota_Referencia_Final` | número | A `Al`: a alíquota que vai para a apuração do crédito. |
| `Origem_Calculo` | enumeração {calculada_pelo_motor, informada_pelo_usuario} | Quem decidiu a `Al`. |
| `ID_Documento_Condicao` | referência (Cad_Documento), opcional | A manifestação da RFB (NC 87-1 e 87-3) ou o registro de versão sustentável do MDIC (NC 87-15). |
| `Dados_Provisorios` | booleano | Verdadeiro se alguma linha lida (carga, ajuste ou ficha) está provisória; o relatório avisa. |
| `Memoria_Calculo` | texto | O texto da conta, para auditoria. |
| `ID_Usuario_Confirmacao` | referência (Cad_Usuario), opcional | Quem confirmou a `Al`. |

Regra de conferência: a unicidade é por `ID_Veiculo_Versao`, `ID_Habilitacao_Automotiva_Produto` e `Data_Referencia`.

### 5.3 Como o Motor calcula a `Al`

A **primeira** condição que vale define a alíquota:

| Ordem | Condição | `Hipotese_Nota_Complementar` | `Al` |
|---|---|---|---|
| 1 | A ficha é versão sustentável com registro do MDIC (NC 87-15) e a NCM está nas listas das NC (87-13) ou (87-14) | `nc_87_15_versao_sustentavel` | 0 |
| 2 | Ambulância, carro celular ou carro funerário da 87.03, com a prova da condição (NC 87-2) | `nc_87_2_zero` | 0 |
| 3 | 8703.22.90 com habitáculo acima de 6 m³ e manifestação da RFB (NC 87-3) | `nc_87_3_fixada` | 6,02 |
| 4 | NCM nas listas da NC (87-13) (8703.21.00 a 8703.80.00) ou da NC (87-14) (87.04, itens listados) | `nc_87_13_14_criterios` | Máximo entre 0 e (base + cinco ajustes de `Cad_Is_Veiculo_Ajuste` do IPI vigentes na data, tabela `tabela_87_03` ou `tabela_8704`) |
| 5 | 8702 com "Ex 01" ou "Ex 02" e manifestação da RFB (NC 87-1) | `nc_87_1_ex_certificado` | A do Ex |
| 6 | Qualquer outro caso (8702 sem Ex, 8703.10.00, 8703.90.00, códigos de 87.04 fora da lista) | `nenhuma` | A base |

A ordem 1, 2 e 3 é **leitura minha** (a mais específica primeiro); o decreto não diz como a NC (87-3) e a NC (87-2) convivem com a NC (87-13) (C305). O Motor **propõe** o Ex e a nota pela ficha e o usuário confirma (nada bloqueia).

### 5.4 Ajustes nas entidades que já existem

| Entidade | Campo | Mudança |
|---|---|---|
| `Mov_Credito_Automotivo_Apuracao_Ncm` | `Origem_Aliquota_Ipi` | Valor novo `calculada_pelo_motor` (a `Al` veio de `Mov_Aliquota_Ipi_Veiculo`). Hoje: `tipi_na_data_referencia` e `informada_no_projeto`. |
| `Mov_Credito_Automotivo_Apuracao_Ncm` | `Aliquota_Ipi_Referencia` | A descrição passa a dizer que a linha é **por NCM e por `Al`**: o Motor soma, em cada linha, as bases dos itens que têm a mesma `Al`. |

**Qual `Al` vale para um item vendido:** (a) a de `Mov_Aliquota_Ipi_Veiculo` da ficha do item (`Mov_Nota_Fiscal_Saida_Item.ID_Veiculo_Versao`) na data de referência; (b) sem ela, a informada no produto do projeto (`Cad_Habilitacao_Automotiva_Produto.Aliquota_Ipi_Referencia`, C252); (c) sem as duas, a da versão de NCM (ou de Ex) vigente em 31/12/2025, **sem** Notas Complementares (e com aviso).

### 5.5 Parâmetro documentado e ligações

- **Parâmetro documentado (documento 201).** Não nasce parâmetro novo. A linha `credito_auto_aliquota_ipi_tipi` (documento 202) passa a registrar que a carga tem 85 linhas, de duas fontes (Decreto 12.549 e Tipi enviada), e a linha `credito_auto_data_referencia_ipi` continua escolhendo a versão.
- **Documento 204.** O Motor reaproveita as 62 linhas de IPI de `Cad_Is_Veiculo_Ajuste`; se o contador mudar um ajuste, muda a `Al`.
- **Documento 202.** A fórmula e o fator `F` não mudam.

## 6. Regras de texto: o que o Motor avisa

| N | Aviso | Quando |
|---|---|---|
| 1 | Ficha sem dado de critério | `Cad_Veiculo_Versao` sem potência, nível de eficiência, desempenho estrutural ou reciclabilidade: o critério entra com ajuste zero |
| 2 | Item sem ficha de veículo | O item vendido não tem `ID_Veiculo_Versao`: a `Al` é a do produto do projeto ou a da NCM, sem Notas Complementares |
| 3 | Ex não indicado | A NCM tem destaque "Ex" e a ficha não diz qual: vale o código sem Ex |
| 4 | Condição sem documento | NC (87-1), (87-2), (87-3) ou (87-15) escolhida sem `ID_Documento_Condicao` |
| 5 | `Al` zero | `Aliquota_Referencia_Final` = 0: o crédito do veículo é zero |
| 6 | Dados provisórios | `Dados_Provisorios` verdadeiro: a carga, o ajuste ou a ficha ainda não foi validado |

## 7. Perguntas

A Q205-4 está **respondida** (D-N544). As novas começam na Q207-1.

| Id | Pergunta | Recomendação |
|---|---|---|
| Q207-1 | Aprova a **carga provisória de 85 linhas** do Anexo A (56 códigos de NCM em `Cad_Classificacao_Mercadoria.Aliquota_Ipi` e 29 destaques em `Cad_NCM_Ex_Tipi`), versão de 01/11/2025 a 31/12/9999, com a marca "provisório (documento 207)" em `Motivo_Vigencia`? | Sim, provisório |
| Q207-2 | Aprova a leitura de que as **NC (87-4) a (87-12)** (Rota 2030) estão **revogadas** em 31/12/2025 e **não somam** com os critérios da NC (87-13) e (87-14) (C303)? | Sim |
| Q207-3 | Aprova **não carregar** os "Ex 01" de 8703.23.10 e 8703.23.90 (9,78% na Tipi, sem alíquota no Anexo I), de modo que valem os 6,30% do código (C304)? | Sim |
| Q207-4 | Aprova **`Mov_Aliquota_Ipi_Veiculo`** (21 campos), as **6 regras** de cálculo da seção 5.3 e os **6 avisos**, com a ordem provisória das Notas Complementares (C305)? | Sim |
| Q207-5 | Aprova os **2 ajustes** em `Mov_Credito_Automotivo_Apuracao_Ncm` (valor `calculada_pelo_motor` e linha por NCM e por `Al`) e a ordem de escolha da `Al` do item (ficha, produto, NCM)? | Sim |
| Q207-6 | Aceita que a `Al` de uma versão sustentável (NC 87-15) seja **zero** e que, por isso, o crédito daquele veículo seja zero (C306)? | Sim, provisório |
| Q207-7 | Envia, quando puder, a **Tipi consolidada com o Decreto 12.549 incorporado** e confirma se houve outro ato de 2025 sobre 87.02 a 87.04 (C307)? | **Respondida (11/11/2026, D-N565):** não há outra Tipi publicada no site da Receita; a carga fica com o decreto e a Tipi enviada, provisória. A confirmação de outros atos de 2025 fica na C307 |

## 8. O que acontece se você aprovar

- **Tudo (Q207-1 a Q207-6):** **1 entidade nova**, **21 campos** (7 de referência), **1 valor novo** de enumeração em `Mov_Credito_Automotivo_Apuracao_Ncm.Origem_Aliquota_Ipi` e **1 descrição alterada**, nenhum campo novo em entidade existente e nenhum domínio novo. Sobre a revisão 41: **1.202 entidades, 13.822 campos, 3.575 campos de referência e 360 domínios**. **Ensaio feito** (sem entregar nada): a auditoria fechou com **0 achados** e o gerador de DDL deu **1.447 tabelas**, **3.820 chaves estrangeiras, 3.911 índices e 11.599 comentários**. As entidades mestres seguem em 245 e **nenhuma chave opcional nova espera onda de destino** (seguem as 81): todas as referências da entidade nova apontam para a mesma onda ou para uma anterior.
- **Carga:** 85 linhas provisórias (56 de NCM, 29 de Ex), 6 regras e 6 avisos em texto. Arquivo `carga207_aliquota_ipi.csv` com as mesmas linhas do Anexo A.
- **Ao contador:** cinco perguntas novas, C303 a C307 (documento 188, Parte 19).
- **Se a Q207-4 vier "não":** fica só a carga por NCM, e a `Al` vem da versão de NCM ou da informada no produto, **sem** as Notas Complementares; os valores do crédito ficam sobrestimados para os veículos que têm ajuste negativo e subestimados para os que têm ajuste positivo.
- **Nada é aplicado antes de "consolidar".**

## 9. Limites

- **Não li:** a **Tipi consolidada com o Decreto 12.549** (você informou em 11/11/2026 que a Receita não publica outra; a enviada não o incorpora no capítulo 87); o **ato do MDIC** que o art. 4º, III, exige para a versão sustentável; o **Decreto 9.557** além do que o documento 205 conferiu; a **LC 214, art. 312** e o **Decreto 12.955, art. 522** nesta rodada (li-os no documento 202).
- **A `Al` das posições 87.02 e dos códigos de 87.04 que o decreto não cita** vem da Tipi enviada (atualizada até o ADE RFB 1/2026, mas sem o decreto no capítulo 87). Pode haver alteração que não vi (C307).
- **Leituras minhas:** as NC da Rota 2030 revogadas e sem soma (C303); o Ex de 8703.23 fora da carga (C304); a ordem entre NC (87-1), (87-2), (87-3), (87-13) e (87-15) (C305); o crédito zero da versão sustentável (C306).
- **Não conferi a alíquota código por código** com um segundo exemplar do Anexo I: li o do Planalto, em duas colunas, e conferi a contagem (47 linhas).
- **O IPI de 2027** (zero, salvo Zona Franca de Manaus) não entra: a `Al` é a de 31/12/2025.

## Anexo A. Tabela de IPI de 31/12/2025, posições 8702 a 8704 (carga provisória, 85 linhas)

Alíquotas em %. A coluna "Alíquota carregada" é a do decreto, quando ele lista o código, e a da Tipi enviada nos demais casos. "—" quer dizer que a fonte não traz a linha. Versão de 01/11/2025 a 31/12/9999, provisória.

| Código | Destaque | Descrição | Tipi enviada | Decreto 12.549 | Alíquota carregada |
|---|---|---|---|---|---|
| 8702.10.00 |  | Só motor diesel | 16,25 | — | 16,25 |
| 8702.10.00 | Ex 01 | Só motor diesel, habitáculo de 6 a menos de 9 m³ | 6,5 | — | 6,5 |
| 8702.10.00 | Ex 02 | Só motor diesel, habitáculo de 9 m³ ou mais | 0 | — | 0 |
| 8702.20.00 |  | Diesel e elétrico | 16,25 | — | 16,25 |
| 8702.20.00 | Ex 01 | Diesel e elétrico, habitáculo de 6 a menos de 9 m³ | 6,5 | — | 6,5 |
| 8702.20.00 | Ex 02 | Diesel e elétrico, habitáculo de 9 m³ ou mais | 0 | — | 0 |
| 8702.30.00 |  | Centelha e elétrico | 16,25 | — | 16,25 |
| 8702.30.00 | Ex 01 | Centelha e elétrico, habitáculo de 6 a menos de 9 m³ | 6,5 | — | 6,5 |
| 8702.30.00 | Ex 02 | Centelha e elétrico, habitáculo de 9 m³ ou mais | 0 | — | 0 |
| 8702.40.90 |  | Só elétrico, exceto trólebus | 16,25 | — | 16,25 |
| 8702.40.90 | Ex 01 | Só elétrico, exceto trólebus, habitáculo de 6 a menos de 9 m³ | 6,5 | — | 6,5 |
| 8702.40.90 | Ex 02 | Só elétrico, exceto trólebus, habitáculo de 9 m³ ou mais | 0 | — | 0 |
| 8702.90.00 |  | Outros | 16,25 | — | 16,25 |
| 8702.90.00 | Ex 01 | Outros, habitáculo de 6 a menos de 9 m³ | 6,5 | — | 6,5 |
| 8702.90.00 | Ex 02 | Outros, habitáculo de 9 m³ ou mais | 0 | — | 0 |
| 8702.40.10 |  | Trólebus | 0 | — | 0 |
| 8703.10.00 |  | Veículos para neve, campo de golfe e semelhantes | 33,86 | — | 33,86 |
| 8703.21.00 |  | Centelha, até 1.000 cm³ | 5,27 | 6,3 | 6,3 |
| 8703.22.10 |  | Centelha, 1.000 a 1.500 cm³, até 6 pessoas | 9,78 | 6,3 | 6,3 |
| 8703.22.90 |  | Centelha, 1.000 a 1.500 cm³, outros | 9,78 | 6,3 | 6,3 |
| 8703.23.10 |  | Centelha, 1.500 a 3.000 cm³, até 6 pessoas | 18,81 | 6,3 | 6,3 |
| 8703.23.90 |  | Centelha, 1.500 a 3.000 cm³, outros | 18,81 | 6,3 | 6,3 |
| 8703.24.10 |  | Centelha, acima de 3.000 cm³, até 6 pessoas | 18,81 | 6,3 | 6,3 |
| 8703.24.90 |  | Centelha, acima de 3.000 cm³, outros | 18,81 | 6,3 | 6,3 |
| 8703.31.10 |  | Diesel, até 1.500 cm³, até 6 pessoas | 18,81 | 6,3 | 6,3 |
| 8703.31.90 |  | Diesel, até 1.500 cm³, outros | 18,81 | 6,3 | 6,3 |
| 8703.32.10 |  | Diesel, 1.500 a 2.500 cm³, até 6 pessoas | 18,81 | 6,3 | 6,3 |
| 8703.32.90 |  | Diesel, 1.500 a 2.500 cm³, outros | 18,81 | 6,3 | 6,3 |
| 8703.33.10 |  | Diesel, acima de 2.500 cm³, até 6 pessoas | 18,81 | 6,3 | 6,3 |
| 8703.33.90 |  | Diesel, acima de 2.500 cm³, outros | 18,81 | 6,3 | 6,3 |
| 8703.40.00 |  | Híbrido centelha, sem recarga externa | 18,81 | 6,3 | 6,3 |
| 8703.50.00 |  | Híbrido diesel, sem recarga externa | 18,81 | 6,3 | 6,3 |
| 8703.60.00 |  | Híbrido centelha recarregável | 18,81 | 6,3 | 6,3 |
| 8703.70.00 |  | Híbrido diesel recarregável | 18,81 | 6,3 | 6,3 |
| 8703.80.00 |  | Só elétrico | 18,81 | 6,3 | 6,3 |
| 8703.90.00 |  | Outros | 18,81 | 6,3 | 6,3 |
| 8704.10.10 |  | Dumpers fora de rodovia, 85 t ou mais | 0 | — | 0 |
| 8704.10.90 |  | Dumpers fora de rodovia, outros | 0 | — | 0 |
| 8704.21.10 |  | Diesel até 5 t, chassis com motor e cabina | 0 | 0 | 0 |
| 8704.21.10 | Ex 01 | De camionetas, furgões, pick-ups e semelhantes | 5,2 | 3,9 | 3,9 |
| 8704.21.20 |  | Diesel até 5 t, caixa basculante | 0 | 0 | 0 |
| 8704.21.20 | Ex 01 | De camionetas, furgões, pick-ups e semelhantes | 2,6 | 3,9 | 3,9 |
| 8704.21.30 |  | Diesel até 5 t, frigoríficos ou isotérmicos | 0 | 0 | 0 |
| 8704.21.30 | Ex 01 | De camionetas, furgões, pick-ups e semelhantes | 2,6 | 3,9 | 3,9 |
| 8704.21.90 |  | Diesel até 5 t, outros | 0 | 0 | 0 |
| 8704.21.90 | Ex 01 | De camionetas, furgões, pick-ups e semelhantes | 5,2 | 3,9 | 3,9 |
| 8704.21.90 | Ex 02 | Carro-forte para valores | 6,5 | 6,5 | 6,5 |
| 8704.22.10 |  | Diesel 5 a 20 t, chassis com motor e cabina | 0 | — | 0 |
| 8704.22.20 |  | Diesel 5 a 20 t, caixa basculante | 0 | — | 0 |
| 8704.22.30 |  | Diesel 5 a 20 t, frigoríficos ou isotérmicos | 0 | — | 0 |
| 8704.22.90 |  | Diesel 5 a 20 t, outros | 0 | — | 0 |
| 8704.23.10 |  | Diesel acima de 20 t, chassis com motor e cabina | 0 | — | 0 |
| 8704.23.20 |  | Diesel acima de 20 t, caixa basculante | 0 | — | 0 |
| 8704.23.30 |  | Diesel acima de 20 t, frigoríficos ou isotérmicos | 0 | — | 0 |
| 8704.23.40 |  | Chassis articulado para troncos (forwarder), 126 kW ou mais | 3,25 | — | 3,25 |
| 8704.23.90 |  | Diesel acima de 20 t, outros | 0 | — | 0 |
| 8704.23.90 | Ex 01 | Trator florestal (forwarder), exceto 8704.23.40 | 3,25 | — | 3,25 |
| 8704.31.10 |  | Centelha até 5 t, chassis com motor e cabina | 6,5 | 3,9 | 3,9 |
| 8704.31.10 | Ex 01 | De caminhão | 0 | 0 | 0 |
| 8704.31.20 |  | Centelha até 5 t, caixa basculante | 2,6 | 3,9 | 3,9 |
| 8704.31.20 | Ex 01 | Caminhão | 0 | 0 | 0 |
| 8704.31.30 |  | Centelha até 5 t, frigoríficos ou isotérmicos | 2,6 | 3,9 | 3,9 |
| 8704.31.30 | Ex 01 | Caminhão | 0 | 0 | 0 |
| 8704.31.90 |  | Centelha até 5 t, outros | 5,2 | 3,9 | 3,9 |
| 8704.31.90 | Ex 01 | Caminhão | 0 | 0 | 0 |
| 8704.32.10 |  | Centelha acima de 5 t, chassis com motor e cabina | 0 | — | 0 |
| 8704.32.20 |  | Centelha acima de 5 t, caixa basculante | 0 | — | 0 |
| 8704.32.30 |  | Centelha acima de 5 t, frigoríficos ou isotérmicos | 0 | — | 0 |
| 8704.32.90 |  | Centelha acima de 5 t, outros | 0 | — | 0 |
| 8704.41.00 |  | Híbrido diesel até 5 t | 0 | 0 | 0 |
| 8704.41.00 | Ex 01 | Chassis com motor e cabina de camionetas, furgões, pick-ups e semelhantes | 5,2 | 3,9 | 3,9 |
| 8704.41.00 | Ex 02 | Camionetas, furgões, pick-ups e semelhantes com caixa basculante, frigoríficos ou isotérmicos | 2,6 | 3,9 | 3,9 |
| 8704.41.00 | Ex 03 | Outros camionetas, furgões, pick-ups e semelhantes | 5,2 | 3,9 | 3,9 |
| 8704.41.00 | Ex 04 | Carro-forte para valores | 6,5 | 6,5 | 6,5 |
| 8704.42.00 |  | Híbrido diesel, 5 a 20 t | 0 | — | 0 |
| 8704.43.00 |  | Híbrido diesel, acima de 20 t | 0 | — | 0 |
| 8704.43.00 | Ex 01 | Trator florestal (forwarder) | 3,25 | — | 3,25 |
| 8704.51.00 |  | Híbrido centelha até 5 t | 5,2 | 3,9 | 3,9 |
| 8704.51.00 | Ex 01 | Chassis com motor e cabina, exceto de caminhão | 6,5 | 3,9 | 3,9 |
| 8704.51.00 | Ex 02 | Caixa basculante, frigoríficos ou isotérmicos, exceto caminhões | 2,6 | 3,9 | 3,9 |
| 8704.51.00 | Ex 03 | Caminhões e chassis de caminhão | 0 | 0 | 0 |
| 8704.52.00 |  | Híbrido centelha acima de 5 t | 0 | — | 0 |
| 8704.60.00 |  | Só elétrico | 0 | 0 | 0 |
| 8704.60.00 | Ex 01 | Camionetas, furgões, pick-ups e semelhantes (Ex criado pelo Decreto 12.549, art. 2º e Anexo V) | — | 3,9 | 3,9 |
| 8704.90.00 |  | Outros | 0 | — | 0 |

**Fora da carga (Q207-3):** `8703.23.10 Ex 01` e `8703.23.90 Ex 01` (cilindrada de 1.500 a 2.000 cm³; 9,78% na Tipi enviada, sem alíquota no Anexo I).

## Anexo B. Notas Complementares que decidem a `Al`

| Nota | Alcance | Efeito | Condição | Vigência |
|---|---|---|---|---|
| NC (87-1) | "Ex 01" e "Ex 02" de 8702.10.00, .20.00, .30.00, .40.90 e .90.00 | Alíquota do Ex (6,5% ou 0%) | Manifestação da RFB certificando que o veículo cumpre as exigências | Tipi |
| NC (87-2) | Ambulâncias, carros celulares e carros funerários da 87.03 | Zero | Prova da condição | Tipi |
| NC (87-3) | 8703.22.90 com habitáculo acima de 6 m³ | Fixa 6,02% | Manifestação da RFB | Tipi |
| NC (87-13) | 8703.21.00 a 8703.80.00 | Base mais cinco ajustes (piso 0) | Critérios da ficha do veículo | Até 31/12/2026 |
| NC (87-14) | 8704.21.10 Ex 01, 8704.21.20 Ex 01, 8704.21.30 Ex 01, 8704.21.90 Ex 01, 8704.31.10 a .90 (exceto Ex 01), 8704.41.00 Ex 01 a 03, 8704.51.00 (exceto Ex 03) e 8704.60.00 Ex 01 | Base mais cinco ajustes (piso 0) | Critérios da ficha do veículo | Até 31/12/2026 |
| NC (87-15) | Posições 87.03 e 87.04 das NC (87-13) e (87-14) | Zero | Registro de versão sustentável no MDIC (até 83 gCO₂/km, reciclabilidade de 80% ou mais, etapas fabris no País, categoria subcompacto, compacto, SUV compacto ou picape compacta) | Até 31/12/2026 |
| NC (87-4) a (87-12) | Rota 2030 | Revogadas pelo art. 7º do Decreto 12.549 (C303) | — | Revogadas |

Os valores dos cinco critérios estão no Anexo A do documento 204 e na carga de `Cad_Is_Veiculo_Ajuste` (62 linhas de IPI).

## Anexo C. Exemplo

**Carro flex, 8703.23.10, 110 kW**, eficiência no item 2 do Anexo III, cumpre os requisitos do Anexo IV (desempenho estrutural) e reciclabilidade do item 17, base de vendas no mês de R$ 50.000.000,00, ano de 2027 (`F` = 32%):

| Passo | Valor |
|---|---|
| Alíquota-base (Decreto 12.549, Anexo I) | 6,30 |
| Propulsão (flex-fuel) | 0,00 |
| Eficiência (item 2) | −2,00 |
| Potência (acima de 105 e até 132 kW) | +1,50 |
| Desempenho estrutural (atende) | −1,00 |
| Reciclabilidade (item 17) | −2,00 |
| **`Al` final** | **2,80** |
| Crédito = 50.000.000 × 0,028 × 0,972 × 0,32 | **R$ 435.456,00** |

Com a base de 6,30% e sem critérios, o crédito seria R$ 944.496,00; com os 18,81% da Tipi antiga, R$ 2.443.494,24; com a NC (87-15) (`Al` zero), zero.

## Anexo D. Perguntas ao contador (C303 a C307, documento 188, Parte 19)

| Id | Assunto |
|---|---|
| C303 | Rota 2030 em 31/12/2025: as NC (87-4) a (87-12) estão revogadas desde 01/11/2025 (art. 7º e art. 8º, II do Decreto 12.549) ou o parágrafo único do art. 7º mantém as reduções do Decreto 9.557; e, se mantém, elas somam com os critérios da NC (87-13) e (87-14) |
| C304 | "Ex" da Tipi que o Anexo I não cita (8703.23.10 Ex 01 e 8703.23.90 Ex 01, de 1.500 a 2.000 cm³) e os "Ex" de 8704.23.90 e 8704.43.00 (3,25%): continuam valendo em 31/12/2025 |
| C305 | Convivência da NC (87-2) (zero) e da NC (87-3) (6,02%) com os critérios da NC (87-13): qual prevalece e se os critérios se aplicam sobre a alíquota fixada |
| C306 | `Al` por ficha de veículo (com as Notas Complementares) em vez de por NCM, e o crédito zero da versão sustentável (NC 87-15), em ligação com a C252 (a) e (b) |
| C307 | Alterações de 2025 em 87.02 a 87.04 além do Decreto 12.549 (a Tipi enviada não o incorpora), e se a `Al` dos códigos que ele não cita é a da Tipi |

# Origem: documento 209

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Autopeças: tributação por destinação, fabricação de veículos × reposição (PIS/Cofins, IPI, ICMS ST, CBS e IBS) — Documento 209

> **O que este documento faz.** Você disse que, nas autopeças, a tributação muda conforme a peça vá para a **fabricação de veículos** ou para a **reposição no mercado**, e escolheu os quatro tributos: PIS e Cofins de 2026 (Lei 10.485), IPI (suspensão da Lei 9.826, art. 5º), ICMS com substituição tributária e CBS e IBS de 2027 em diante. Li a Lei 10.485/2002 compilada (o PDF que você enviou), o Convênio ICMS 142/18 (também enviado, com o Anexo II de autopeças e o Anexo XVI de pneus) e, na LC 214 e no Decreto 12.955, os artigos que tratam do fim da Lei 10.485 e do estoque. Desenhei **uma entidade nova, sete campos novos em três entidades existentes, dois domínios novos e uma carga provisória de regras**.
>
> **Nada foi aplicado ao dicionário.** Ele está na revisão 39 (1.173 entidades e 13.339 campos). Este documento só vale com a sua resposta às Q209-1 a Q209-11.

*Fontes: Lei 10.485/2002 (texto compilado, arts. 1º a 7º; arts. 1º e 2º só para o contexto), Lei 9.826/1999, art. 5º (na redação do art. 4º da Lei 10.485), Convênio ICMS 142/18 (cláusulas 1ª a 21ª, Anexo II e Anexo XVI; texto impresso em 11/11/2026, com alterações até o Convênio ICMS 107/26), LC 214/2025 (arts. 316, 381 e 542) e Decreto 12.955 (art. 605). Dicionário: revisão 39. **Não li** o Protocolo ICMS 41/2008 nem a legislação de ST de nenhuma UF.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **A diferença está no comprador, não na peça.** A mesma peça dos Anexos I e II da Lei 10.485 paga PIS e Cofins de **1,65% e 7,6%** quando a venda é para fabricante de veículos e máquinas (ou para fabricante de autopeças, se a peça vai para a fabricação deles) e de **2,3% e 10,8%** quando a venda é para atacadista, varejista ou consumidor (art. 3º, I e II). O atacadista e o varejista, quando vendem, pagam **0%** (art. 3º, § 2º). Por isso o desenho guarda a **destinação por item de pedido e de nota**, e não por produto.
- **Quem fabrica veículos e revende peça cai na alíquota da reposição** (art. 3º, § 6º) e, no ICMS, perde a inaplicabilidade da ST quando comercializa o mesmo bem (Convênio 142, cláusula nona, III). Um só marcador, `Comercializa_Mesmo_Item`, serve aos dois.
- **A retenção de 0,1% de PIS e 0,5% de Cofins é de quem compra**, quando o comprador é fabricante de veículos e máquinas do art. 1º e a peça é dos Anexos I e II, exceto pneumáticos; não vale para fornecedor do Simples nem para atacadista e varejista (art. 3º, §§ 3º a 7º). O dicionário já tem onde guardar (`Cad_Retencao_Federal_Parametro` e `Mov_Titulo_Retencao`); falta o **código de receita**, que vai ao contador (C278).
- **IPI:** as peças dos autopropulsados saem com **suspensão do IPI** do estabelecimento industrial para o estabelecimento industrial que as emprega na produção ou na montagem; a destinação diferente obriga a sair com imposto (Lei 9.826, art. 5º, §§ 2º e 5º). A filial ou controlada de fabricante que vende reposição também recebe com suspensão (§ 6º).
- **ICMS:** o Convênio 142 **não cria** a ST de autopeças (ela depende de acordo entre as UFs: cláusula segunda); ele só diz quando a ST **não se aplica**. Na operação interestadual para estabelecimento industrial que emprega a peça como matéria-prima, produto intermediário ou embalagem, e que não comercializa o mesmo bem, a ST não vale (cláusula nona, I e III). O texto do Protocolo ICMS 41/2008, que fixa a regra de autopeças, **ainda não foi lido**.
- **CBS e IBS de 2027:** a LC 214 **revoga os arts. 1º a 3º, 5º e 6º da Lei 10.485 em 01/01/2027** (art. 542, XVI) e não traz regra por destinação (busca "autope" nos dois textos: vazia). A destinação deixa de mudar o imposto da venda e passa a importar só para o **crédito presumido do estoque de 01/01/2027** (art. 381, II, "b": bens do art. 3º, II, e do art. 5º) e para o histórico.
- **Proposta:** 1 entidade nova (`Cad_Autopecas_Perfil`, 16 campos), 7 campos novos (3 em `Mov_Pedido_Venda_Item`, 3 em `Mov_Nota_Fiscal_Saida_Item` e 1 em `Mov_Nota_Fiscal_Saida_Item_St_Informacao`), 2 domínios novos (15 valores), 1 valor novo em `tipo_lista_legal`, 2 linhas de NCM de pneus, 1 linha de retenção que espera o código de receita e **18 regras provisórias** no Motor (Anexo A): as de PIS, Cofins e IPI terminam em 31/12/2026, as de ICMS não têm fim fixado e as de CBS e IBS começam em 01/01/2027.
- **Contador:** 8 perguntas novas, C278 a C285 (documento 188, Parte 15).

## 2. O que li

| Fonte | O que li | O que tirei |
|-------------------|----------------------------------------|----------------------------------------|
| Lei 10.485/2002 (compilada) | Arts. 3º (todos os parágrafos), 4º, 5º, 6º e 7º | As alíquotas por comprador, a retenção, a regra do fabricante que revende, os pneus e a exclusão de produtos usados |
| Lei 9.826/1999, art. 5º | O artigo inteiro, na redação do art. 4º da Lei 10.485 | As condições da suspensão do IPI, a obrigação de sair com imposto se a destinação mudar e a filial de reposição |
| Convênio ICMS 142/18 | Cláusulas 1ª a 21ª, a lista dos anexos, o Anexo II (autopeças) e o Anexo XVI (pneus) | Quando a ST não se aplica, o texto obrigatório na nota, a lista de CEST e a regra de que o convênio só vale com acordo entre as UFs |
| LC 214/2025 e Decreto 12.955 | Arts. 316, 381, 542 (XVI) e 605 | O fim da Lei 10.485 em 01/01/2027 e o crédito presumido do estoque |

**O que o Convênio 142 diz sobre autopeças.** O Anexo II traz **130 CESTs** do segmento 01 (identificados por varredura automática do texto, a conferir item a item na carga) e o Anexo XVI traz **10 CESTs** de pneus, câmaras de ar e protetores (segmento 16). O convênio é **geral**: a cláusula segunda condiciona a ST a acordo específico entre as UFs, e a cláusula quarta manda seguir a legislação da UF de destino. Por isso a regra de autopeças em si (quem retém, qual MVA) está no protocolo, que não li.

## 3. O que o dicionário já tem

| Peça | Entidade | Uso no 209 |
|-------------------|----------------------------------------|----------------------------------------|
| Lista legal | `Cad_Lista_Legal_Item` (20 campos; tipo `autopecas_lei_10485` com 66 linhas: 51 do Anexo I e 15 do Anexo II) | Diz se a NCM da peça é do regime; já tem `Condicao_Comprador` (`qualquer` ou `orgao_publico_ou_entidade_saude_imune`), que **não serve** para este caso e não muda |
| Destinação da compra | `Cad_Destinacao` e `Mov_Nota_Fiscal_Entrada_Item_Destinacao` | É a destinação do **comprador** (estoque, produção, imobilizado, despesa); fica para o crédito e para o estoque de abertura |
| Retenção federal | `Cad_Retencao_Federal_Parametro` (24 campos) e `Mov_Titulo_Retencao` (com `Valor_Retido_Pis_Pasep` e `Valor_Retido_Cofins`) | A retenção de 0,1% e 0,5%; o domínio `natureza_retencao_pis_cofins` já tem o valor "05: retenção por fabricante de máquinas e veículos" |
| Qualificação do participante | `Cad_Participante_Qualificacao_Cbs` (20 campos) | **Não reaproveito:** exige `Indicador_Contribuinte_Cbs` e é da CBS; o perfil de autopeças acaba em 2026 |
| Estoque de abertura | `Mov_Estoque_Abertura_Cbs_Item` (`ID_Motivo_Sem_Credito_Anterior` e `Fundamento_Hipotese`) | Já cobre a monofasia do art. 381, II, "b", e cita a Lei 10.485 |
| ICMS ST | `Cad_Cest`, `Cad_Cest_Classificacao`, `Mov_Nota_Fiscal_Saida_Item_St_Informacao` (7 campos), `Mov_Icms_St_Complemento_*` | A lista de CEST e o cálculo da ST; faltam só o texto e o dispositivo da inaplicabilidade |
| Motor de regras | `Cad_Motor_Regra`, `Cad_Motor_Regra_Criterio` (domínio aberto `campo_criterio_regra`), `Cad_Motor_Regra_Resultado` | Recebe os critérios e os resultados do Anexo A |
| Itens de venda | `Mov_Pedido_Venda_Item` (13 campos) e `Mov_Nota_Fiscal_Saida_Item` (129 campos) | **Nenhum dos dois tem campo para o uso da peça pelo comprador**; é a lacuna que o documento fecha |

## 4. Achados e leituras minhas

- **(1)** **A lei fala em "venda para fabricante", não em "peça de fabricação".** O art. 3º, I, "a", é a venda a fabricante de veículos e máquinas do art. 1º; o "b" é a venda a fabricante de autopeças **quando a peça é destinada à fabricação** dos produtos dos Anexos. A destinação então depende de quem compra **e** do que ele faz com a peça. O ERP não consegue provar isso: ele registra a declaração do comprador e avisa (D-N284).
- **(2)** **O mesmo teste do "fabricante que revende" aparece três vezes.** No PIS e na Cofins, o fabricante de veículos que revende peça paga a alíquota do inciso II (art. 3º, § 6º). No ICMS, a ST só deixa de valer para o industrial que **não comercializa o mesmo bem** (cláusula nona, III). No IPI, a suspensão exige emprego na produção ou na montagem (art. 5º, § 2º, da Lei 9.826) e a destinação diversa obriga a sair com imposto (§ 5º). Um marcador no perfil do comprador, `Comercializa_Mesmo_Item`, e a destinação por item cobrem os três.
- **(3)** **O IPI tem uma terceira via que o PIS e a Cofins não têm.** A filial ou controlada de fabricante que opera na **reposição** compra com suspensão do IPI (art. 5º, § 6º), mas, no PIS e na Cofins, é comerciante e entra na alíquota de 2,3% e 10,8%. Por isso a destinação tem o valor próprio `reposicao_filial_controlada`.
- **(4)** **A retenção é do comprador e já está meio desenhada.** O § 3º do art. 3º manda o **fabricante pagador** reter. Como o dicionário já tem a retenção federal com PIS e Cofins separados, a linha nova de `Cad_Retencao_Federal_Parametro` basta. O que falta é o código de receita da guia (entidade obriga o campo `ID_Codigo_Receita`), e eu **não** inventei um: a linha só entra depois da C278.
- **(5)** **Pneus são outro caso.** O art. 5º da Lei 10.485 cobra 2% e 9,5% de fabricante e importador de pneus (4011) e câmaras de ar (4013), com 0% para atacadista e varejista, **sem distinção por destinação**, e a retenção do § 3º não vale para pneus. Os pneus não estão nos Anexos I e II; precisam de uma lista própria.
- **(6)** **O Convênio 142 só trata da ST que não se aplica.** A inaplicabilidade vem de duas hipóteses: I (destinatário é industrial fabricante do **mesmo** bem) e III (destinatário é industrial que emprega a peça como matéria-prima, produto intermediário ou embalagem e não comercializa o mesmo bem), ambas só em **operação interestadual**. Quando a ST não se aplica, a cláusula vigésima, § 2º, manda indicar o dispositivo em "Informações Complementares", e a cláusula nona, § 3º, passa a sujeição passiva por substituição ao **destinatário**, salvo disposição da UF.
- **(7)** **Em 2027 a destinação some do imposto da venda.** A LC 214, art. 542, XVI, revoga os arts. 1º a 3º, 5º e 6º da Lei 10.485 a partir de 01/01/2027. O art. 4º, que traz a suspensão do IPI, **não** está na lista, mas o IPI vira zero em 2027, salvo a Zona Franca de Manaus (art. 454). O que sobrevive é o crédito presumido do estoque: o art. 381, II, "b", e o art. 605, II, "b", do Decreto 12.955, listam os bens do **art. 3º, II** (reposição) e do **art. 5º** (pneus); o **inciso I** (fabricação) **não** entra. (Leitura minha: quem comprou para fabricar usou a peça no processo e não tem estoque a creditar.)
- **(8)** **Leitura minha, a confirmar (C285):** o estoque de peças de reposição que o comprador adquiriu de fabricante na condição do inciso I não dá direito ao crédito presumido, mesmo que depois seja revendido.
- **(9)** **O que não resolvi:** a regra de ST na reposição. Sem o Protocolo ICMS 41/2008, o desenho só cobre a inaplicabilidade; a ST na reposição segue os mecanismos que o dicionário já tem (CEST, MVA e complemento por UF).

## 5. Proposta

### 5.1 Como as peças se encaixam

A decisão do Motor segue uma ordem fixa, e o ERP **só registra, calcula o que a lei fecha e avisa; não bloqueia** (D-N284):

- **(1)** **A peça é do regime?** A NCM do item está na lista `autopecas_lei_10485` (Anexos I e II) ou na lista nova `pneus_lei_10485` (4011 e 4013), e o item não é usado (art. 6º).
- **(2)** **Em que data?** As regras da Lei 10.485 e da suspensão do IPI valem até 31/12/2026.
- **(3)** **Quem vende?** O perfil da empresa vendedora (`Cad_Autopecas_Perfil` com `ID_Empresa`): fabricante, importador, atacadista, varejista ou fabricante de veículos que revende.
- **(4)** **Para que o comprador usa a peça?** A destinação do item (`ID_Destinacao_Autopeca`). Se estiver vazia, o Motor sugere pelo perfil do comprador (5.4) e o usuário confirma ou muda.
- **(5)** **Resultado:** alíquotas de PIS e Cofins, CST, IPI com suspensão ou com imposto, texto obrigatório na nota, ST aplicável ou não, e avisos.

| Entidade ou campo | Para quê | Vigência | Campos |
|-----------------------------------|----------------------------------------------|--------|-----------|
| `Cad_Autopecas_Perfil` (nova) | O perfil do comprador ou do vendedor para a Lei 10.485, a Lei 9.826 e o Convênio 142 | sim | 16 |
| `Mov_Pedido_Venda_Item`: 3 campos | A destinação da peça, a origem da informação e a declaração do comprador | não | 13 para 16 |
| `Mov_Nota_Fiscal_Saida_Item`: 3 campos | Os mesmos três, copiados do pedido e congelados na nota | não | 129 para 132 |
| `Mov_Nota_Fiscal_Saida_Item_St_Informacao`: 1 campo | O dispositivo do convênio que afasta a ST | não | 7 para 8 |

### 5.2 A entidade nova

#### `Cad_Autopecas_Perfil` (Contabilidade & Fiscal, com vigência, 16 campos)

O perfil de uma pessoa (participante ou a própria empresa) perante a Lei 10.485, a Lei 9.826 e o Convênio ICMS 142: tipo de pessoa, se o estabelecimento é industrial, se comercializa o mesmo bem e a declaração que prova isso. Existe porque o dicionário não tem o campo que diz "este comprador é fabricante de veículos" nem "este industrial também revende a peça", e porque a mesma pessoa pode mudar de perfil no tempo. Não substitui nenhuma entidade; é lida pelo Motor.

| Campo | Tipo | Descrição |
|------------------|-----------------------------------------|-----------------------------------------|
| `ID_Autopecas_Perfil` | identificador | Chave. |
| `ID_Autopecas_Perfil_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Autopecas_Perfil_Versao). Fase 0, seção 2. |
| `ID_Participante` | referência (Cad_Participante), opcional | O comprador ou fornecedor. Exatamente um entre este campo e `ID_Empresa` é preenchido. |
| `ID_Empresa` | referência (Cad_Empresa), opcional | A própria empresa do ERP, quando ela é a vendedora ou a pagadora da retenção. |
| `ID_Tipo_Perfil` | referência (Cad_Classe_Sistema, domínio = tipo_perfil_autopecas) | O tipo da pessoa (Anexo B): fabricante de veículo ou máquina do art. 1º, fabricante de autopeças, importador, atacadista, varejista, consumidor final, filial ou controlada de reposição, fabricante de pneus e câmaras. |
| `Estabelecimento_Industrial` | booleano | O estabelecimento é industrial ou equiparado (condição da suspensão do IPI e da inaplicabilidade da ST). |
| `Comercializa_Mesmo_Item` | booleano | O estabelecimento também vende, sem industrializar, o mesmo bem (Lei 10.485, art. 3º, § 6º; Convênio 142, cláusula nona, III). O padrão é falso e o aviso 8 lembra de conferir. |
| `Origem_Declaracao` | enumeração {declaracao_do_comprador, consulta_cadastral, informado_pelo_usuario} | De onde veio a informação. |
| `ID_Documento_Declaracao` | referência (Cad_Documento), opcional | A declaração do comprador sobre o uso das peças. O ERP guarda e não valida. |
| `Data_Validade` | data, opcional | Até quando a declaração vale; depois disso, o Motor avisa. |
| `Fundamento_Legal` | texto, opcional | A norma ou o documento que sustenta o perfil. |
| `ID_Usuario_Registro` | referência (Cad_Usuario), opcional | Quem registrou. |
| `Situacao_Dado` | enumeração {provisorio, validado} | Provisório até o contador ou o usuário validar. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

Regra de conferência: `ID_Participante` ou `ID_Empresa`, nunca os dois e nunca nenhum.

### 5.3 Campos novos nas entidades que já existem

| Entidade | Campo | Tipo | Para quê |
|--------------------|----------------|--------------------------------|--------------------------------|
| `Mov_Pedido_Venda_Item` | `ID_Destinacao_Autopeca` | referência (Cad_Classe_Sistema, domínio = destinacao_autopeca_venda), opcional | Para que o comprador vai usar a peça (7 valores, Anexo B) |
| `Mov_Pedido_Venda_Item` | `Origem_Destinacao_Autopeca` | enumeração {perfil_do_comprador, declaracao_do_item, informado_pelo_usuario}, opcional | De onde veio o valor; só a declaração do item prova a destinação |
| `Mov_Pedido_Venda_Item` | `ID_Documento_Declaracao` | referência (Cad_Documento), opcional | A declaração do comprador para aquele item ou pedido |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Destinacao_Autopeca` | referência (Cad_Classe_Sistema, domínio = destinacao_autopeca_venda), opcional | Copiado do pedido; a nota guarda o que valeu na emissão |
| `Mov_Nota_Fiscal_Saida_Item` | `Origem_Destinacao_Autopeca` | enumeração (os mesmos 3 valores), opcional | Idem |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Documento_Declaracao` | referência (Cad_Documento), opcional | Idem |
| `Mov_Nota_Fiscal_Saida_Item_St_Informacao` | `Dispositivo_Inaplicabilidade_St` | texto, opcional | O dispositivo do Convênio 142 que afasta a ST (cláusula nona, I ou III), que a cláusula vigésima, § 2º, manda pôr em "Informações Complementares" |

**Valores, textos e carga** (sem campo novo):

| Entidade | Mudança |
|---------------------------------------|-------------------------------------------------------------|
| `Cad_Classe_Sistema` | **Carga:** os domínios novos `destinacao_autopeca_venda` (7 valores) e `tipo_perfil_autopecas` (8 valores), ambos abertos, e 1 valor em `tipo_lista_legal` (`pneus_lei_10485`) |
| `Cad_Classe_Sistema` (`campo_criterio_regra`) | **Carga:** 4 critérios novos para o Motor: `perfil_vendedor_autopecas`, `perfil_comprador_autopecas`, `destinacao_autopeca_venda` e `lista_autopecas` |
| `Cad_Lista_Legal_Item` | **Carga:** 2 linhas (NCM 4011 e 4013) do tipo `pneus_lei_10485`, provisórias, vigência inicial 01/11/2002 |
| `Cad_Retencao_Federal_Parametro` | **Carga:** 1 linha (PIS 0,1%, Cofins 0,5%, IR e CSLL zero, `Dispensa_Optante_Simples` verdadeiro, natureza "05"), que **espera o código de receita** (C278) |
| `Cad_Motor_Regra` e filhas | **Carga:** 18 regras do Anexo A, provisórias |
| `Mov_Estoque_Abertura_Cbs_Item` | **Nenhum campo novo:** o motivo "monofasia" e o `Fundamento_Hipotese` já cobrem o art. 381, II, "b" |
| `Mov_Titulo_Retencao` | **Nenhum campo novo:** já guarda PIS e Cofins retidos |

### 5.4 Como o Motor sugere a destinação

Quando o item não tem destinação, o Motor sugere pelo perfil do comprador e deixa o usuário mudar. **O ERP nunca bloqueia** (D-N284); só avisa.

| Perfil do comprador | Destinação sugerida | Observação |
|--------------------------------|----------------------|-----------------------------------------------|
| Fabricante de veículo ou máquina do art. 1º | `fabricacao_veiculo_maquina` | Se `Comercializa_Mesmo_Item` for verdadeiro, o aviso 8 pergunta se a peça é para revenda |
| Fabricante de autopeças | `fabricacao_autopecas` | A lei exige que a peça vá para a fabricação dos produtos dos Anexos; o aviso 3 pede a declaração |
| Atacadista ou varejista | `reposicao_atacado_varejo` | |
| Filial ou controlada de reposição | `reposicao_filial_controlada` | Alíquota de PIS e Cofins de reposição, IPI com suspensão |
| Consumidor final | `consumidor_final` | |
| Comprador no exterior | `exportacao` | A exportação tem as regras gerais; o desenho só marca |

### 5.5 Como o ERP calcula

**PIS e Cofins até 31/12/2026 (Anexo A, R1 a R9).** Vendedor fabricante ou importador de peça dos Anexos I e II: destinação `fabricacao_veiculo_maquina` ou `fabricacao_autopecas`, **1,65% e 7,6%**; destinações de reposição ou consumidor, **2,3% e 10,8%**. Vendedor atacadista ou varejista, **0% e 0%**. Vendedor fabricante de veículo que revende, **2,3% e 10,8%** quaisquer que sejam a destinação e o perfil do comprador. Pneus e câmaras: **2% e 9,5%** do fabricante e do importador, **0%** do atacadista e do varejista. Item usado fica de fora. O CST e a natureza da receita de cada caso são a C280.

**Retenção na fonte (R9).** O comprador fabricante de veículo ou máquina do art. 1º que paga peça dos Anexos I e II (exceto pneus) retém **0,1% de PIS e 0,5% de Cofins** sobre o valor a pagar, a título de antecipação do fornecedor, **salvo** fornecedor do Simples, atacadista ou varejista; alcança também a industrialização por encomenda. O valor retido na quinzena é recolhido até o último dia útil da quinzena seguinte à do pagamento. O ERP calcula, grava em `Mov_Titulo_Retencao` com a natureza "05" e avisa; o código de receita espera a C278.

**IPI até 31/12/2026 (R10 a R13).** A saída de peça, componente, acessório ou carroçaria dos autopropulsados das posições 84.29, 84.32, 84.33, 87.01 a 87.06 e 87.11 vai com **suspensão** para o estabelecimento industrial que a emprega na produção de peças ou na montagem; na nota entra a expressão "Saída com suspensão do IPI" com o dispositivo legal e **sem destaque do imposto** (art. 5º, § 4º); o crédito de IPI do adquirente se mantém (§ 3º). Para peça destinada a **produzir peça**, a suspensão vale só se a peça final é dos Anexos I e II da Lei 10.485 (art. 4º, parágrafo único). O comprador que recebe com suspensão e dá **destinação diversa** emite a saída com imposto (§ 5º): o aviso 4 cobre. Reposição e consumidor saem com IPI.

**ICMS ST (R14 a R16).** Operação **interestadual** para estabelecimento industrial que é fabricante do **mesmo** bem (cláusula nona, I) ou que emprega a peça como matéria-prima, produto intermediário ou embalagem **e não comercializa o mesmo bem** (III): ST não se aplica, o Motor grava o dispositivo em `Dispositivo_Inaplicabilidade_St` e monta o texto de "Informações Complementares" (cláusula vigésima, § 2º). Nos demais casos, e em toda operação interna, vale a regra da UF de destino (cláusulas segunda, § 3º, e quarta); o desenho não cria nada novo. O CEST vai em todo item, mesmo sem ST (cláusula vigésima, I).

**CBS e IBS (R17 e R18).** A partir de 01/01/2027 a destinação **não muda** a alíquota da venda. No estoque de 01/01/2027, as peças compradas **para estoque** (destinação do comprador com rota `estoque`) cuja NCM está na lista `autopecas_lei_10485` ou `pneus_lei_10485` entram no `Mov_Estoque_Abertura_Cbs_Item` com motivo de monofasia e `Fundamento_Hipotese` "LC 214, art. 381, II, 'b'; Lei 10.485, art. 3º, II, ou art. 5º". As peças compradas para produção (rota `producao`) ficam fora. O ERP **sugere**; a elegibilidade é do usuário e do contador (C285).

### 5.6 Ligações com os outros blocos

- **B6 (documento 202).** O regime automotivo da LC 214 (crédito presumido de CBS) é de quem **fabrica** veículos; o 209 é de quem **vende peça**. Não se misturam.
- **IPI (documento 207, a preparar).** A tabela de IPI de 31/12/2025 trata das posições 8702 a 8704; as peças e o IPI das autopeças ficam neste documento.
- **Documento 206 (Mover).** O regime de autopeças **não produzidas** (isenção do II) é outro assunto e não depende deste.
- **Estoque de abertura (documento 65).** O 209 só liga o perfil e a destinação à elegibilidade do art. 381, II, "b".

## 6. Regras de texto: o que o Motor avisa

| N | Aviso | Quando |
|------|-----------------------------------------|-----------------------------------------------------|
| 1 | Venda de peça do regime sem destinação | O item tem NCM da lista e `ID_Destinacao_Autopeca` vazia, a data é até 31/12/2026 |
| 2 | Destinação sugerida pelo perfil, não declarada | `Origem_Destinacao_Autopeca` é `perfil_do_comprador` e a alíquota é a de fabricação (1,65% e 7,6%) |
| 3 | Fabricante de autopeças sem declaração | Destinação `fabricacao_autopecas` e `ID_Documento_Declaracao` vazio |
| 4 | Entrada com suspensão do IPI e destinação diversa | O item entrou com IPI suspenso e a saída ou o consumo não é produção ou montagem |
| 5 | Retenção de PIS e Cofins não calculada | O pagador é fabricante do art. 1º, a peça é dos Anexos e o fornecedor não é do Simples, atacadista ou varejista, e não há retenção no título |
| 6 | Perfil do comprador vencido | `Data_Validade` passou |
| 7 | Peça usada | O item é marcado como usado e a NCM é do regime (art. 6º: fora da lei) |
| 8 | Fabricante que também revende | `Comercializa_Mesmo_Item` verdadeiro: PIS e Cofins pela alíquota II e ST pode se aplicar |
| 9 | ST afastada sem dispositivo | Operação interestadual sem ST e `Dispositivo_Inaplicabilidade_St` vazio |
| 10 | ST afastada para comprador sem perfil industrial | `Estabelecimento_Industrial` falso ou sem perfil |
| 11 | Venda interestadual com CEST, sem regra de ST na UF | A UF de destino não tem regra carregada para o CEST |
| 12 | Regra de 2026 em nota de 2027 | A nota é de 01/01/2027 em diante e a regra da Lei 10.485 foi aplicada |
| 13 | Estoque de 31/12/2026 sem classificação | Peça do regime em estoque sem motivo no estoque de abertura |
| 14 | Destinação do pedido diferente da nota | Os dois itens têm valores diferentes |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|---------|----------------------------------------------------------|---------------------------------|
| Q209-1 | Aprova **a destinação por item** (7 valores) e o **perfil** (8 valores), com a entidade nova `Cad_Autopecas_Perfil` (16 campos) como no 5.2? | Sim |
| Q209-2 | Aprova os **7 campos novos** do 5.3 (3 no pedido, 3 na nota e 1 na informação de ST)? | Sim |
| Q209-3 | Aceita que o **perfil da própria empresa** (vendedor e pagador da retenção) fique na mesma entidade, com `ID_Empresa`? | Sim |
| Q209-4 | Aprova as **regras de PIS e Cofins** R1 a R9 do Anexo A como carga provisória, com vigência até 31/12/2026? | Sim |
| Q209-5 | Aceita que a **linha de retenção** (0,1% e 0,5%) só entre quando o contador responder o código de receita (C278)? | Sim: não invento código |
| Q209-6 | Aprova as regras de **IPI** R10 a R13 com fim em 31/12/2026, deixando a Zona Franca de Manaus de 2027 em diante **fora**? | Sim |
| Q209-7 | Aprova, no ICMS, **só a inaplicabilidade** da cláusula nona (R14), o dispositivo na nota e o CEST em todo item? A ST na reposição segue os mecanismos que já existem. | Sim, até o Protocolo 41/2008 chegar |
| Q209-8 | Aceita que, em 2027, a **destinação não mude o cálculo** de CBS e IBS e só sirva ao estoque de abertura e ao histórico? | Sim |
| Q209-9 | Envia o **Protocolo ICMS 41/2008** (com as alterações de dezembro de 2025) e o regulamento de ST de uma UF de partida? Sem eles, a regra de ST na reposição fica sem desenho. | Enviar |
| Q209-10 | Aprova a **lista própria de pneus e câmaras** (`pneus_lei_10485`, 2 linhas)? | Sim |
| Q209-11 | Aceita que a **declaração do comprador** seja só guardada, sem validação automática (D-N284)? | Sim |

## 8. O que acontece se você aprovar

- **Tudo (Q209-1 a Q209-11):** 1 entidade nova, 23 campos (16 na entidade e 7 nas existentes), 9 campos de referência (5 na entidade e 4 nos itens) e 2 domínios novos. Sobre a revisão 39, só o 209: 1.174 entidades, 13.362 campos, 3.472 campos de referência e 357 domínios. **Com o 204, o B1 e o 206** (somas do documento 208): 1.198 entidades, 13.738 campos, 3.553 referências e 360 domínios. São somas minhas, a conferir no "consolidar". Nada é aplicado antes.
- **Carga:** 15 valores de domínio, 1 valor em `tipo_lista_legal`, 4 critérios do Motor, 2 linhas de pneus, 1 linha de retenção (espera a C278) e 18 regras (Anexo A).
- **Ao contador:** oito perguntas novas, C278 a C285 (documento 188, Parte 15).
- **Se a Q209-1 vier "não":** a destinação por item cai e o ERP só calcula pela lista legal, sem distinguir a fabricação da reposição; o PIS e a Cofins das autopeças ficam com a alíquota de reposição e o usuário corrige à mão.

## 9. Limites

- **Não li:** o **Protocolo ICMS 41/2008** e as suas alterações, a **legislação de ST de qualquer UF**, a Lei 10.485 arts. 1º e 2º (veículos e máquinas: 2% e 9,6%; fora deste desenho), o art. 17, § 5º, da MP 2.189-49 (exceção do art. 3º, § 2º, II), e o Decreto 12.955 além do art. 605.
- **O texto da lei vale até 31/12/2026.** As regras de PIS e Cofins e a suspensão do IPI **terminam** nessa data; o desenho não projeta 2027, salvo o estoque de abertura.
- **A ST na reposição não foi desenhada.** O Convênio 142 só dá o quadro geral; a regra de autopeças está no protocolo.
- **A declaração do comprador** é só guardada. O ERP não prova que a peça foi mesmo para a fabricação.
- **O Anexo II do Convênio 142** (130 CESTs) e o **Anexo XVI** (10 CESTs) foram contados por varredura automática; a carga confere item a item.
- **Art. 1º da Lei 10.485** (venda de veículos e máquinas) não está desenhado aqui. Se você quiser, é outro documento.

## Anexo A. As 18 regras provisórias do Motor

| Regra | Imposto | Se (vendedor; comprador ou destinação; peça) | Resultado | Fundamento | Vigência |
|---|----------|-------------------------|-------------------------|-------------------------|-------------|
| R1 | PIS e Cofins | Vendedor fabricante ou importador; `fabricacao_veiculo_maquina`; NCM nos Anexos I e II | 1,65% e 7,6% | Lei 10.485, art. 3º, I, "a" | até 31/12/2026 |
| R2 | PIS e Cofins | Vendedor fabricante ou importador; `fabricacao_autopecas`; NCM nos Anexos | 1,65% e 7,6% | Art. 3º, I, "b" | até 31/12/2026 |
| R3 | PIS e Cofins | Vendedor fabricante ou importador; `reposicao_atacado_varejo`, `reposicao_filial_controlada` ou `consumidor_final`; NCM nos Anexos | 2,3% e 10,8% | Art. 3º, II | até 31/12/2026 |
| R4 | PIS e Cofins | Vendedor atacadista ou varejista; NCM nos Anexos | 0% e 0% | Art. 3º, § 2º, I | até 31/12/2026 |
| R5 | PIS e Cofins | Vendedor fabricante de veículo ou máquina do art. 1º que revende; NCM nos Anexos | 2,3% e 10,8%, qualquer destinação | Art. 3º, § 6º | até 31/12/2026 |
| R6 | PIS e Cofins | Vendedor fabricante ou importador; NCM 4011 ou 4013 | 2% e 9,5% | Art. 5º | até 31/12/2026 |
| R7 | PIS e Cofins | Vendedor atacadista ou varejista; NCM 4011 ou 4013 | 0% e 0% | Art. 5º, parágrafo único | até 31/12/2026 |
| R8 | PIS e Cofins | Item usado | Fora da lei | Art. 6º | até 31/12/2026 |
| R9 | Retenção PIS e Cofins | Pagador fabricante do art. 1º; fornecedor que não é do Simples, atacadista ou varejista; NCM nos Anexos, exceto pneus | 0,1% e 0,5% do valor a pagar | Art. 3º, §§ 3º a 7º | até 31/12/2026 (espera a C278) |
| R10 | IPI | Destinação `fabricacao_veiculo_maquina`; peça dos autopropulsados (84.29, 84.32, 84.33, 87.01 a 87.06, 87.11) | Suspensão; texto "Saída com suspensão do IPI" e dispositivo; sem destaque | Lei 9.826, art. 5º, caput, §§ 2º, II, e 4º | até 31/12/2026 |
| R11 | IPI | Destinação `fabricacao_autopecas`; peça final dos Anexos I e II | Suspensão (idem) | Art. 5º, § 2º, I, e art. 4º, parágrafo único, da Lei 10.485 | até 31/12/2026 |
| R12 | IPI | Destinação `reposicao_filial_controlada` | Suspensão (idem) | Lei 9.826, art. 5º, § 6º | até 31/12/2026 |
| R13 | IPI | Destinação de reposição ou consumidor; entrada com suspensão sem destinação válida | Saída com imposto; aviso 4 | Art. 5º, § 5º | até 31/12/2026 |
| R14 | ICMS ST | Operação interestadual; CEST do segmento 01 ou 16; comprador `Estabelecimento_Industrial` e fabricante do mesmo bem, ou industrial que emprega a peça e `Comercializa_Mesmo_Item` falso | ST não se aplica; grava dispositivo; sujeição passiva ao destinatário | Convênio 142, cláusula nona, I e III, e § 3º; cláusula vigésima, § 2º | sem fim fixado (ICMS) |
| R15 | ICMS ST | Demais casos interestaduais | Regra da UF de destino, com o CEST no item | Convênio 142, cláusulas segunda, quarta e vigésima, I | sem fim fixado |
| R16 | ICMS ST | Operação interna | Regra da UF | Convênio 142, cláusula segunda, § 3º | sem fim fixado |
| R17 | CBS e IBS | Venda a partir de 01/01/2027 | Destinação sem efeito no cálculo | LC 214, art. 542, XVI | a partir de 01/01/2027 |
| R18 | CBS e IBS (estoque) | Estoque em 01/01/2027; compra com rota `estoque`; NCM nas listas | Sugere crédito presumido de monofasia no estoque de abertura | LC 214, art. 381, II, "b"; Decreto 12.955, art. 605, II, "b" | 01/01/2027 |

## Anexo B. Valores dos dois domínios novos

**`destinacao_autopeca_venda` (7 valores, domínio aberto):**

| Código | Rótulo | Quando |
|----------------------|--------------------------------|----------------------------------------------|
| `fabricacao_veiculo_maquina` | Fabricação de veículos e máquinas | Venda a fabricante de veículo ou máquina do art. 1º (Lei 10.485, art. 3º, I, "a") |
| `fabricacao_autopecas` | Fabricação de autopeças | Venda a fabricante de autopeças, peça destinada à fabricação (art. 3º, I, "b") |
| `reposicao_atacado_varejo` | Reposição, atacado e varejo | Venda a atacadista ou varejista (art. 3º, II) |
| `reposicao_filial_controlada` | Reposição, filial ou controlada de fabricante | Venda a filial ou controlada de fabricante que opera reposição (Lei 9.826, art. 5º, § 6º) |
| `consumidor_final` | Consumidor final | Venda ao consumidor (art. 3º, II) |
| `exportacao` | Exportação | Comprador no exterior |
| `outra` | Outra | Qualquer outra destinação; exige o aviso 1 |

**`tipo_perfil_autopecas` (8 valores, domínio aberto):**

| Código | Rótulo | Observação |
|---------------------|----------------------------------|---------------------------------------------|
| `fabricante_veiculo_maquina` | Fabricante de veículo ou máquina do art. 1º | Retém PIS e Cofins na compra de peça (art. 3º, § 3º) |
| `fabricante_autopecas` | Fabricante de autopeças | Vende com alíquota de fabricação se a peça vai para a fabricação dos Anexos |
| `importador` | Importador | Mesmas alíquotas do fabricante nas vendas |
| `atacadista` | Atacadista | 0% na venda (art. 3º, § 2º) |
| `varejista` | Varejista | 0% na venda |
| `consumidor_final` | Consumidor final | Alíquota de reposição do vendedor |
| `filial_controlada_reposicao` | Filial ou controlada de fabricante, na reposição | Recebe com suspensão do IPI (Lei 9.826, art. 5º, § 6º) |
| `fabricante_pneus_camaras` | Fabricante de pneus e câmaras de ar | Art. 5º da Lei 10.485 |

## Anexo C. Convênio ICMS 142/18: o que o texto diz para autopeças

| Dispositivo | O que diz | Uso no desenho |
|------------------|-----------------------------------------|-----------------------------------------|
| Cláusula 2ª, caput e § 3º | A ST nas operações interestaduais depende de acordo específico entre as UFs; a UF que a institui deve instituí-la também nas operações internas | O convênio sozinho não cria a ST de autopeças; o protocolo (não lido) cria |
| Cláusula 4ª | O substituto observa a legislação da UF de destino | R15 e R16 |
| Cláusula 7ª | Os bens são os dos Anexos II a XXVI, com descrição, NCM e CEST; só vale se a descrição bate | A lista de CEST do segmento 01 |
| Cláusula 9ª, I | A ST não se aplica à operação interestadual para estabelecimento industrial fabricante do mesmo bem | R14 |
| Cláusula 9ª, III | Idem, para industrial que emprega o bem como matéria-prima, produto intermediário ou embalagem e **não comercializa o mesmo bem** | R14 e `Comercializa_Mesmo_Item` |
| Cláusula 9ª, § 3º | Nas hipóteses da cláusula (exceto a do inciso V), a sujeição passiva por substituição cabe ao estabelecimento destinatário | R14 |
| Cláusula 20, I e § 2º | O CEST vai em todo item, mesmo sem ST; nas hipóteses da cláusula nona, a nota traz o dispositivo em "Informações Complementares" | R14, R15 e `Dispositivo_Inaplicabilidade_St` |
| Anexo II | Autopeças (segmento 01): 130 CESTs identificados | Lista de CEST |
| Anexo XVI | Pneumáticos, câmaras de ar e protetores de borracha (segmento 16): 10 CESTs | Lista de CEST |

## Anexo D. Perguntas ao contador (C278 a C285, documento 188, Parte 15)

| Id | Assunto |
|-----------|-----------------------------------------------------------------------------------------|
| C278 | Código de receita, base, prazo e cumulação da retenção de PIS e Cofins do art. 3º, §§ 3º a 7º, da Lei 10.485 |
| C279 | O que prova que a peça foi "destinada à fabricação" (art. 3º, I, "b") e quem responde quando a destinação muda |
| C280 | CST e natureza da receita (EFD-Contribuições) de cada caso R1 a R8 |
| C281 | A exceção do art. 3º, § 2º, II (art. 17, § 5º, da MP 2.189-49) para o atacadista e o varejista |
| C282 | O teste "não comercializa o mesmo bem" da cláusula nona, III: pelo estabelecimento comprador ou pela operação |
| C283 | A regra de ST de autopeças no Protocolo ICMS 41/2008 e nas UFs: destinação, MVA e inaplicabilidade |
| C284 | IPI: a base e o responsável na saída com imposto do § 5º, a prova do vínculo da filial ou controlada do § 6º e a Zona Franca em 2027 |
| C285 | CBS e IBS: o crédito presumido do estoque de 01/01/2027 para peças compradas na condição do inciso I e revendidas |

# Origem: documento 215

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## ST de autopeças: o Protocolo ICMS 41/2008 e as variações por UF que o modelo precisa aceitar — Documento 215 (nova versão)

> **O que este documento faz.** Na primeira versão li o **Protocolo ICMS 41/2008** e propus 3 entidades. Você respondeu que o ICMS é estadual, que o ERP tem de respeitar a regra de **todos** os estados, e mandou os RICMS de MG, SP e PB, o RICMS-MT (índice de correspondência), o RICMS-BA e a página de regime especial de MS. Depois disse: **"temos que desenhar somente as variações que tem por estado; depois damos as cargas nas tabelas, mas o modelo tem que aceitar estas variações por estado"**. Esta versão faz isso. Li o que consegui de **MG, SP, PB, RJ, PA, MA, PI, AP, AL, PR, AM, DF, RR e BA**; **AC, AM e DF li depois, em 12/11/2026**; do **MT** só li uma resposta de consulta (a SEFAZ-MT não entrega o texto do Anexo X). Das leituras saíram **18 variações** (seção 4.2), e delas, **7 entidades novas, 6 campos novos em 2 entidades existentes, 4 domínios abertos novos, 18 regras e 18 avisos** do Motor, e **16 perguntas ao contador**.
>
> **Não há carga de UF neste documento.** Os números que li (MVAs, prazos, listas) estão no **Anexo B como quadro de referência**, com o grau da fonte, para a carga por UF depois. **Nada foi aplicado ao dicionário.** Ele está na revisão 42 (1.206 entidades e 13.895 campos). Você já aprovou as Q215-1 a Q215-4 (D-N571); a Q215-6 também foi aprovada (D-N573); falta só a Q215-5.

> **Atualização de 12/11/2026 (D-N572).** Depois da aprovação, li no navegador do app o **RICMS/AC** (Decreto 8/1998, até o Decreto 11.947/2026), o **RICMS/AM** (Decreto 20.686/99, versão multivigente), o **RICMS/DF** (Decreto 18.955/97, Caderno I do Anexo IV, item 28), a **Resolução SEFA 20/2017 do PR** e a **Resposta à Consulta 18/2024 da SEFAZ-MT**; o **Anexo 1 do RICMS/BA** eu já tinha lido. **O modelo aprovado não mudou, não há carga de UF e nada foi aplicado ao dicionário.** Mudaram o Anexo B (AC, AM, DF, MT, PR e BA), a descrição do PA (achado 19) e a lista de perguntas (C321 reescrita, C323 nova e a Q215-6). **Resultado principal:** o MT **não implementou** a MVA de fidelidade de 36,56% do Protocolo 41/08; DF, AC, AM e PR aplicam 36,56% e 71,78%; os percentuais do PA são MVA ajustada, e não antecipação.

*Fontes: Protocolo ICMS 41/2008 (texto do CONFAZ consolidado até o Protocolo 93/26); RICMS/MG 2023, Anexo VII, na página oficial da Fazenda de MG (consolidado até o Decreto 49.301, de 27/10/2026); RICMS/SP, arts. 313-O e 313-P, Portaria SRE 34/2026 e Portaria SRE 16/23 (Fazenda SP); Anexo 05 do RICMS/PB, versão de 05/02/2025 (SEFAZ-PB); RICMS/BA (Decreto 13.780/2012, texto de 29/12/2020, enviado por você); Anexo I do Livro II do RICMS/RJ, Anexo X do RICMS/PR, Anexo 4.5 do RICMS/MA e Anexo XXXII do RICMS/AL (cópias de terceiros); Decreto 3.637/2024 e Decreto 2.588/2022 do Pará; Decreto 13.076/2008 do PI, Resolução Administrativa 25/2012 do MA (Anexo 4.41), Decretos 1.517/2008 e 145/2009 do AP, Portaria SF 198/2008 do DF e Decreto 99.605/2024 de AL (portais jurídicos privados); Consulta 7/2021 do AM; Consulta 2/2015 da SEFAZ-RR; Protocolos ICMS 97/10 e 129/10 (cópias de portais privados, truncadas); Despacho Confaz 43/2026 (DOU de 15/09/2026). Dicionário: revisão 42. Documento 209, com o Convênio ICMS 142/18.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **A ST de autopeças não é uma regra: é uma família de regras por UF.** O Protocolo 41/08 diz como o remetente retém, mas cada UF muda **o acordo que usa** (41/08, 97/10, nenhum), **a MVA** (36,56% e 71,78%; 26,50% e 40%; 33,08% e 59,60%; IVA-ST de 47,19% e 72,15%; alíquota fixa de 10,79% sobre a nota de entrada), **a lista de itens** (por NCM ou por CEST, com numeração própria), **a ordem dos preços da base**, **a alíquota interna usada**, **o prazo e a guia**, **as hipóteses em que a ST não se aplica** e **os regimes especiais** do contribuinte.
- **O que o Protocolo 97/10 acrescenta.** Ele é um segundo protocolo de autopeças, com 18 UFs no preâmbulo (AC, AL, AP, BA, GO, MA, MT, PA, PB, PR, PE, PI, RJ, RN, RR, SC, SE e TO); **SP não é signatária**. Os RICMS de BA, MA, PA, PB e RJ citam os **dois**. O 129/10 (só PE e SP) e o 22/08 (SP e CE) foram **revogados** pelos Protocolos 96/26 e 94/26 e o 41/08 perdeu SP pelo 93/26, tudo com efeitos de **01/10/2026**; SP revogou também o Anexo XIV da Portaria CAT 68/19 e a Portaria SRE 16/23 (Portaria SRE 34/2026).
- **Os valores mudam por UF e por data.** Os percentuais do PI e do AP (26,50% e 40%) e do MA (33,08% e 59,60%) vêm de atos de 2008 e 2012, **provavelmente superados**. O Protocolo 93/26 manda AL, BA, MT, PR e PI usarem a MVA da legislação interna. O ERP não pode gravar "36,56 e 71,78" como regra do protocolo; tem de gravar o percentual **por UF, por perfil do remetente, por CEST quando a UF der por item, e por vigência**.
- **O que o modelo passa a aceitar:** acordo de origem por UF (com prioridade quando o item está em dois acordos); método de cálculo por UF; MVA por perfil, por CEST e por alíquota interestadual (a tabela ajustada que PB, RJ, PI e MA publicam); ordem e condição dos preços da base; definição da alíquota interna; tratamento do remetente do Simples; prazo, guia e parcelas por tipo de operação; hipóteses de não aplicação por UF, com efeito (afasta ou mantém); lista de itens por UF e por acordo; adicional de fundo; fonte e lugar da publicação.
- **Proposta:** 7 entidades novas (`Cad_Icms_St_Acordo_Regra`, `Cad_Icms_St_Uf_Mva`, `Cad_Icms_St_Uf_Base_Criterio`, `Cad_Icms_St_Uf_Recolhimento`, `Cad_Icms_St_Uf_Nao_Aplicacao`, `Cad_Icms_St_Lista_Item` e `Mov_Icms_St_Base_Calculo_Item`), 3 campos em `Cad_Autopecas_Perfil`, 3 em `Cad_Filial_Regime_Icms`, 4 domínios abertos, 18 regras, 18 avisos. **Sem carga de UF.**
- **O que não li e pesa:** o Anexo X do RICMS-MT e a Portaria 195/2019, os valores do Anexo 1 do RICMS-BA (li, mas não transcrevi), o regulamento atual de ST do PR, o Decreto 90.309/2023 de AL, os textos oficiais dos Protocolos 97/10, 93/26, 94/26 e 96/26, e a versão atual de PI, AP e MA. Nada disso trava o desenho; trava a carga.

## 2. O que li

| Fonte | Grau | O que li | Para quê |
|---|---|---|---|
| Protocolo ICMS 41/2008 (CONFAZ) | Oficial, lido inteiro | Cláusulas 1ª a 7ª, parágrafos e redações anteriores | O texto-base e a história das UFs |
| RICMS/MG 2023, Anexo VII (Fazenda de MG) | Oficial, lido em partes | Parte 1 (arts. 1 a 20, 57 a 92), Parte 2 item 1 (autopeças) | MVA 71,78% na lista, art. 71 (montadora), arts. 18 e 20, art. 73 (uso automotivo), art. 74 (dia 9) |
| RICMS/SP, arts. 313-O e 313-P; Portarias SRE 16/23 e 34/2026 (Fazenda SP) | Oficial; 313-P e partes só por resumo | Caput e §§ do 313-O, a base da SRE 16/23, a revogação da SRE 34/26 | Saída de SP em 01/10/2026, IVA-ST, não aplicação a fabricante |
| Anexo 05 do RICMS/PB, versão de 05/02/2025 | Oficial, lido inteiro | Capítulo 1 (CEST 01, 89 itens) | Tabela com MVA ajustada por alíquota, lista por CEST |
| RICMS/BA (Decreto 13.780/2012), texto de 29/12/2020 | Texto enviado por você; desatualizado | Arts. 289, 290, 291, 292 e 295 | §§ 14 a 16 e 21, Simples, GNRE por protocolo |
| Anexo I do Livro II do RICMS/RJ | Cópia de terceiro, sem data | Item 7 (autopeças) | MVA por fidelidade, ajustada por alíquota, lista 7.1 a 7.132 |
| Anexo X do RICMS/PR (CEST) | Cópia de terceiro | Seção I, itens 1.0 a 128.0 e 999.0 | Lista de CEST (não traz MVA nem prazo) |
| Decretos 3.637/2024 e 2.588/2022 do Pará | Cópia da Assembleia (3.637) e de terceiro (2.588, parcial) | Art. 713-D, anexos de ST e de antecipação | Protocolos 41/08 e 97/10, antecipação na entrada |
| Decreto 13.076/2008 do PI e RA 25/2012 do MA (Anexo 4.41) | Portal privado, lidos até o item 38 e o item 55 | Arts. 1º a 6º e tabelas | MVAs de 2008 e 2012, prazo interno do PI, itens por protocolo no MA |
| Decretos 1.517/2008 e 145/2009 do AP; Portaria SF 198/2008 do DF | Portal privado | Seção de autopeças e estoque | Estoque na entrada da ST (12 parcelas, código 1837) |
| Decreto 99.605/2024 de AL | Portal privado, lido inteiro | Credenciamento de atacadistas de peças para motos | Alíquota fixa sobre a nota de entrada |
| Protocolos ICMS 97/10 e 129/10 | Cópias de portais privados, truncadas | Cláusulas 1ª a 8ª e início do Anexo | Segundo acordo de autopeças, definições da ALQ intra |
| Consulta 7/2021 do AM; Consulta 2/2015 da SEFAZ-RR | Portal privado; oficial | Íntegras | AM manda aplicar o agregado de convênio ou protocolo; RR: uso não automotivo fora da ST |
| Página de regime especial da SEFAZ-MS | Oficial, lida no navegador do app | Carta de serviço | Regime especial de obrigação acessória, prazo de 6 meses, renovação automática |
| RICMS/AC (Decreto 8/1998, até o Decreto 11.947/2026), Título VII, Anexo I, Tabela I, item 2 | Oficial (PDF da SEFAZ-AC, lido no navegador, autorizado por você) | Tabela de autopeças, 2.1 em diante, MVA original e ajustada por alíquota | MVA 36,56% e 71,78% e ajustada com interna de 17% |
| RICMS/AM (Decreto 20.686/99, versão multivigente), Anexo II-A, itens 1 a 4 | Oficial (SILT) | Tabela de autopeças e histórico do art. 15 (§§ 10 a 14, revogados em 27/04/2015) | MVA 36,56% e 71,78% desde 01/01/2016 |
| RICMS/DF (Decreto 18.955/97), Caderno I do Anexo IV, itens 23 (revogado) e 28 | Oficial (Receita do DF) | Subitens 28.1 a 28.18, lista com CEST, notas | Base, MVA ajustada, prazo do dia 9, MVA do destino para MT, PR, PI, RS e SP |
| Resolução SEFA 20/2017 do PR, art. 5º (atualizada até a Resolução 928/2018) | Oficial, mas só até 2018 | Seção V, autopeças | MVA original 36,56% e 71,78% |
| Resposta à Consulta 18/2024 da SEFAZ-MT (DOE de 15/02/2024) | Oficial, em cópia de terceiro (Normas Brasil) | Íntegra | MVA minorada do 41/08 não implementada no MT; artigos 5º e 6º do Anexo X; Portaria 195/2019 |
| Anexo 1 do RICMS/BA, item 1.0 (2026) | Oficial, lido no navegador | Listas de UFs dos Protocolos 41/08 e 97/10 e MVA ajustada | Alíquota interna de 20,5% na conta |
| Documento 209 e dicionário, revisão 42 | Projeto | `Cad_Aliquota`, `Cad_Icms_Obrigacao_Recolher`, `Cad_Filial_Regime_Icms`, `Cad_Cest`, `Cad_Classificacao_Mercadoria`, `Mov_Inventario_Item_Complemento_St` e `Cad_Autopecas_Perfil` | O que existe e o que falta |

**Não li:** o Anexo X do RICMS/MT (o site da SEFAZ-MT não entrega o texto; só a consulta de 2024), o regulamento atual de ST do PR (só a Resolução SEFA 20/2017, de 2018), a Portaria 195/2019 do MT, o Decreto 90.309/2023 de AL (site em manutenção), os textos oficiais dos Protocolos 97/10, 93/26, 94/26 e 96/26 (só o despacho do DOU), a Portaria CAT 68/19 além do início, a IN SEFA 2/2026 do Pará e a notícia de 2026 do PI. Do RICMS/BA li o item 1.0 do Anexo 1, mas **não transcrevi os valores**: a leitura precisa ser refeita antes da carga.

## 3. O que o dicionário já tem

| Peça | O que faz | O que falta |
|---|---|---|
| `Cad_Cest`, `Cad_Cest_Classificacao`, `Cad_Classificacao_Mercadoria` | O CEST, a NCM e o vínculo entre eles, com vigência | Dizer **qual item cada UF alcança ou exceta**, com a numeração da lista da UF |
| `Cad_Aliquota` (ICMS, `ID_Estado`) | A alíquota interna e interestadual por UF | Nada: a ALQ intra vem daqui; falta dizer **qual definição de alíquota** a UF usa |
| `Cad_Icms_Obrigacao_Recolher` | O código de receita por UF, com vigência | Ligar o código ao **tipo de operação** da ST e à guia |
| `Cad_Filial_Regime_Icms` | O regime especial de ICMS concedido ao estabelecimento, com ato e vigência | Regimes de ST (credenciamento de AL, dispensa de MG) e de **obrigação acessória** (MS), com **prazo e renovação** |
| `Mov_Nota_Fiscal_Saida_Item_St_Informacao` | Base de ST na origem ou no destino, repasse, complemento e o dispositivo de inaplicabilidade (209) | A **memória de cálculo**: método, MVA, alíquotas, critério da base |
| `Mov_Inventario_Item_Complemento_St` | O complemento de ST do inventário (Bloco H, motivo 06) | O prazo e as parcelas do **estoque na entrada no regime** (DF, AP) |
| `Mov_Apuracao_Icms_St`, `Mov_Icms_St_Complemento_*` | Apuração mensal, restituição e complemento (EFD) | Nada: a EFD não muda |
| `Cad_Autopecas_Perfil` (209) | Tipo de pessoa, industrial, comercializa o mesmo bem, declaração | O **regime de fidelidade**, o **papel de substituto** e a **autorização do fisco de destino** |
| Regra por UF | Não existe | **Tudo da seção 4.2** |

## 4. O que o texto diz e o que cada UF muda

### 4.1 O texto do Protocolo, dispositivo por dispositivo

| Dispositivo | O que diz | Uso no desenho |
|---|---|---|
| Cláusula 1ª, caput (Prot. 93/26, efeitos de 01/10/2026) | Operações interestaduais com os bens do Anexo II do Convênio 142, exceto seis CESTs, destinadas a 15 UFs: o **remetente** retém e recolhe o ICMS das operações subsequentes | `Cad_Icms_St_Acordo_Regra`, `Cad_Icms_St_Lista_Item`, R1 |
| Cláusula 1ª, § 1º (Prot. 95/22) | Só vale para peças **de uso especificamente automotivo**, adquiridas ou revendidas por indústria ou comércio de veículos, máquinas e equipamentos agrícolas ou rodoviários, **e desde que a mercadoria esteja sujeita à ST nas operações internas do destino** | R1 e aviso 9 |
| Cláusula 1ª, § 2º, I e II | Não se aplica a remessa a estabelecimento industrial e a outro estabelecimento do mesmo titular, desde que não varejista, **salvo se a UF de destino dispuser diferente** | R2 e aviso 4 |
| Cláusula 1ª, § 2º, III e § 2º-A | **Revogados** pelo Protocolo 93/26 (eram: estabelecimento em SP com origem no DF; CEST 01.015.00 com origem ou destino em SP) | Sem regra; só história |
| Cláusula 1ª, § 3º | Aplica-se também à peça para renovação, recondicionamento ou beneficiamento e à de ativo ou uso e consumo, **pelo diferencial de alíquotas** | R3 |
| Cláusula 1ª, §§ 4º e 5º | O regime se estende, **para as saídas subsequentes de todas as peças** (mesmo as excetuadas no caput), ao **fabricante** que vende a distribuidor com índice de fidelidade (Lei 6.729, art. 8º) ou com distribuição exclusiva por contrato de fidelidade, esta **autorizada por acordo com o fisco do destino**; as convenções de marca podem designar outros estabelecimentos | R4 e `Papel_Substituto_St` |
| Cláusula 1ª, § 6º (rótulo "cláusula segunda" na página) | Equipara a fabricante o **atacadista de peças controlado** por fabricante, que opera só com concessionários da rede, por contrato de fidelidade | R4 |
| Cláusula 2ª, caput | Base: preço máximo de venda a varejo fixado por autoridade; na falta, o preço sugerido ao público pelo fabricante ou importador; em ambos, mais o frete se não incluído | R5 |
| Cláusula 2ª, § 1º | Sem esses valores: preço do remetente mais frete, seguro, impostos e encargos, mais a MVA ajustada, pela fórmula; ALQ intra é a alíquota interna **ou a carga efetiva, se menor** | R6 e R7 |
| Cláusula 2ª, § 2º | MVA original: **36,56%** (fidelidade) e **71,78%** (demais casos); valores vigentes desde 01/12/2015 (GO desde 01/04/2015, PI desde 01/07/2015) | R6 |
| Cláusula 2ª, § 4º | Se o frete não puder entrar na base, o **destinatário** recolhe o imposto correspondente, com as MVAs | R13 |
| Cláusula 2ª, § 5º | Destino em ativo imobilizado ou consumo: base é o **preço efetivo**, com frete, seguro, impostos e encargos | R3 e R5 |
| Cláusula 2ª, § 6º (Prot. 93/26, efeitos de 01/10/2026) | Em **AL, BA, MT, PR e PI** a MVA original é a da **legislação interna** dessas UFs | `Cad_Icms_St_Uf_Mva.Origem_Valor` = `legislacao_uf`, R6 |
| Cláusula 2ª, § 7º | Se a ALQ intra é **menor** que a ALQ inter, aplica-se a **MVA original** | R8 |
| Cláusula 2ª, § 8º | A UF do destinatário pode exigir **autorização prévia do fisco** para a MVA de fidelidade (alínea "b") | `Exige_Autorizacao_Fisco_Destino`, R17 e aviso 5 |
| Cláusula 3ª | Imposto retido = diferença entre o calculado na cláusula 2ª e o devido pela **operação própria** | R11 |
| Cláusula 4ª | Recolhimento a favor da UF de destino **até o dia 9 do mês seguinte** à saída | R12 |
| Cláusula 5ª | As UFs signatárias adotam a ST **também nas operações internas**, com as MVAs e o prazo | R14 |
| Cláusulas 6ª e 7ª | Denúncia com 30 dias de antecedência; vigência desde 01/05/2008 | Só história |
### 4.2 O que as leituras por UF mostram: as 18 variações

A coluna "Grau" diz de onde veio: **O** oficial, **T** cópia de terceiro, **S** portal jurídico ou notícia, **E** enviado por você. Onde o ato é de 2008 a 2012, o valor está provavelmente superado e vale só como prova de que a variação existe.

| N | Variação | O que cada UF mostra | Grau | Onde fica no modelo |
|---|---|---|---|---|
| V1 | **Mais de um acordo por UF** | BA (art. 289, § 21), MA (art. 6º do Anexo 4.41), PA (art. 713-D), PB e RJ citam o 41/08 **e** o 97/10; no MA, os itens 1 a 124 vão pelo 41/08 e os itens 1 a 98, 100, 125 e 126 pelo 97/10 | O, T, S | `Cad_Icms_St_Acordo_Regra` (uma linha por acordo e UF, com `Prioridade_Aplicacao`) |
| V2 | **MVA diferente** | 36,56% e 71,78% (MG, PB, RJ e a lista interna do PA); 26,50% e 40% (PI e AP, atos de 2008); 33,08% e 59,60% (MA, 2012); IVA-ST de 47,19% e 72,15% (SP até 30/09/2026); MG, art. 71: 36,56% interna, 46,55% (12% e interna 18%), 59,88% (4% e 18%) e 48,97% (4% e 12%) | O, T, S | `Cad_Icms_St_Uf_Mva` (por UF, perfil, CEST e vigência) |
| V3 | **MVA ajustada publicada em tabela** | PB: 36,56% vira 50,22%, 58,75% e 63,87% (12%, 7%, 4%); 71,78% vira 88,96%, 99,69% e 106,14%; RJ: os mesmos 50,22%, 63,87%, 88,96% e 106,14%; PI e MA: tabelas com interna de 17%; AP: igual ao PI. A conta bate com a fórmula com alíquota interna de 20% (PB e RJ) | O, T, S | `Cad_Icms_St_Uf_Mva` (`Aliquota_Interestadual_Percentual`) |
| V4 | **Método de cálculo diferente** | SP: IVA-ST (Portaria SRE 16/23, até 30/09/2026); AL: alíquota fixa de 10,79% sobre o valor da nota de entrada, no credenciamento de atacadistas de peças de motos (14% em pneus); PA: **nenhum** (os percentuais do PA são MVA ajustada; ver achado 19); a variação de método fica só com SP e AL | O, S | `Cad_Icms_St_Acordo_Regra.ID_Metodo_Calculo` e `Tipo_Percentual` |
| V5 | **Preços da base e ordem** | Protocolo: preço máximo, preço sugerido, preço do remetente com MVA; MT (Anexo X, cap. III): PMPF, preço sugerido, preço praticado com MVA, e nas compras interestaduais o terceiro critério quando for maior que o PMPF; MG: preço fixado por órgão público, PMPF por portaria, preço praticado; AL: valor do documento de entrada; SP: preço praticado com frete, carreto e seguro | O, T, S | `Cad_Icms_St_Uf_Base_Criterio` |
| V6 | **Definição da alíquota interna da fórmula** | 41/08 e BA (art. 289, § 14, III): interna ou carga efetiva, se menor; 97/10: a "praticada pelo contribuinte substituto" no destino; 129/10: a "prevista para as operações substituídas" no destino | O, S | `Cad_Icms_St_Acordo_Regra.Definicao_Alq_Intra` |
| V7 | **Remetente do Simples Nacional** | BA (art. 295, § 3º): vale a MVA original do convênio ou protocolo ou a MVA interna, no lugar da ajustada; MG (art. 20, § 6º): o ajuste não se aplica a microempresa e EPP | O, E | `Cad_Icms_St_Acordo_Regra.Remetente_Simples_Usa` |
| V8 | **Lista de itens própria** | MG: 128 itens mais o 999.0, com CEST 01.xxx e NBM/SH; PB: itens 1.0 a 89.0 (CEST 01.001.00 a 01.089.00); RJ: 7.1 a 7.132, com o 7.131 residual (CEST 01.999.00); PR: CEST 1.0 a 128.0 e 999.0; MA: 126 itens sem CEST; PI: 84 itens sem CEST; AP: Anexo V, 100 itens sem CEST. Parte das listas é por **NCM**, parte por **CEST** | O, T, S | `Cad_Icms_St_Lista_Item` |
| V9 | **Âmbito: interno e interestadual** | MG: item 1.1 vale no interno e nas UFs do protocolo; item 1.2 (seis CEST) só no interno; PI e MA aplicam a ST também na operação interna (cláusula 5ª) | O, S | `Cad_Icms_St_Lista_Item.Ambito`; `Cad_Icms_St_Acordo_Regra.Alcance_Operacao` |
| V10 | **Prazo, guia e parcelas por operação** | Interestadual: dia 9 do mês seguinte (protocolo, MG, PI, MA, AP); interna do PI: dia 15; SP: período de apuração da entrada ou o art. 426-A (duas redações no texto); AL: entrada dia 9 e importação dia 15 do mês seguinte ao desembaraço; BA: GNRE específica para cada convênio ou protocolo (art. 295, § 2º); estoque: 12 parcelas (DF e AP) | O, S | `Cad_Icms_St_Uf_Recolhimento` |
| V11 | **Hipóteses de não aplicação** | MG (art. 18): industrial da mesma mercadoria, retorno ao encomendante, transferência do fabricante exceto para varejista, remessa a industrial como insumo desde que não comercialize a mesma mercadoria, destinatário com regime especial de substituto, item com isenção interna, escala industrial não relevante; **o documento deve indicar o dispositivo** (§ 4º); SP (art. 313-O, § 3º): saída para fabricante de veículo **ou de autopeças**; protocolo, PI, MA e AP: industrial e mesmo titular não varejista; MG (art. 73) e RR (consulta de 2015): uso não automotivo fica fora | O, S | `Cad_Icms_St_Uf_Nao_Aplicacao` (com `Efeito`) |
| V12 | **Autorização do fisco de destino** | Protocolo, cláusula 2ª, § 8º; BA, art. 289, § 21: a MVA original só vale se o destinatário tiver autorização do titular da inspetoria do seu domicílio fiscal | O, E | `Exige_Autorizacao_Fisco_Destino`; `Cad_Autopecas_Perfil` |
| V13 | **Regimes especiais do contribuinte** | MG (art. 73, § 1º): dispensa por regime especial, com percentual mínimo de revenda a estabelecimentos automotivos; MG (art. 72): responsabilidade de concessionárias por regime especial; AL: credenciamento opcional, negável e com exclusão de ofício (arts. 5º e 8º); MS: regime de obrigação acessória, 6 meses, renovação automática, taxa de 5 Uferms | O, S | `Cad_Filial_Regime_Icms` (+ campos e valores de domínio) |
| V14 | **Vigência por UF e acordo** | SP sai do 41/08, do 129/10 e do 22/08 em 01/10/2026 e revoga o Anexo XIV da CAT 68/19; RS sai do 41/08 em 01/11/2024; AL, MT, PR, PI e BA passam à MVA interna (BA em 01/06/2023) | O | A vigência de cada tabela |
| V15 | **Onde a UF publica** | BA publica entradas e saídas de UF e a MVA ajustada no **portal da SEFAZ**, não no regulamento (art. 289, § 16); MT fixa PMPF e MVA por **portaria** (Portarias 195/2019 e 199/2019 citadas no Anexo X); SP define a lista por portaria da CAT | O, T | `Fonte_Publicacao`, `Referencia_Publicacao` |
| V16 | **Adicional de fundo** | AL: FECOEP de 1% no credenciamento (Decreto 99.605, art. 4º, § 3º) | S | `Adicional_Fundo_Percentual` |
| V17 | **Estoque na entrada no regime** | DF: declaração até 31/07/2008, pagamento em até 12 cotas, mínimo de R$ 200,81; AP: 12 parcelas e código de receita 1837 ("ICMS Estoque Remanescente") | S | `Tipo_Operacao` = `estoque_na_entrada_no_regime` e `Numero_Parcelas_Maximo`; o inventário já existe |
| V18 | **Uso, consumo e ativo** | Protocolo, § 3º: ST com diferencial de alíquotas e base no preço efetivo; MT, art. 8º: base é o valor da operação mais o diferencial, com fórmula própria do ICMS ST DIFAL; MG e BA: valor da operação mais a diferença de alíquotas | O, T | `Cad_Icms_St_Uf_Base_Criterio.Tipo_Criterio` e `Cad_Icms_St_Uf_Recolhimento.Tipo_Operacao` |

## 5. Achados e leituras minhas

- **(1) O protocolo fecha a lacuna do 209.** O R15 ("demais casos interestaduais: regra da UF de destino") deixava a ST de reposição sem desenho. O protocolo traz a **lista de UFs, a lista de CESTs, a base, a MVA, a dedução do imposto próprio e o prazo**. Só a MVA de cinco UFs fica fora (item 4).
- **(2) A lista de UFs mudou duas vezes em dois anos.** Na redação do Protocolo 95/22 (de 01/02/2023 a 31/10/2024) a lista incluía **RS e SP**; o 32/24 tirou o RS em 01/11/2024; o 93/26 tirou SP em 01/10/2026. **Nota de saída com data de 2024 ou 2025 para SP ainda está sob o protocolo**; por isso a regra por UF **precisa de vigência**.
- **(3) O texto da página tem um rótulo trocado.** A linha de efeitos do Protocolo 93/26 sobre o caput da cláusula primeira diz "01.10.**24**", mas as redações anteriores dizem "efeitos de 01.11.24 até 30.09.26" e o cabeçalho diz "01.10.26". Adotei **01/10/2026** (C314). O § 6º da cláusula primeira também aparece rotulado "cláusula segunda".
- **(4) Em AL, BA, MT, PR e PI o protocolo manda usar a MVA da legislação interna.** Essas UFs entram na lista de destinos, mas a MVA é a delas. Desde 01/02/2023: **AL, MT, PR e PI** (BA entrou em 01/06/2023, pelo Protocolo 5/23). Sem o regulamento dessas UFs, o ERP **registra** que a MVA é da UF (`Origem_Valor` = `legislacao_uf`) e **avisa** (aviso 3); não inventa percentual. Essa é a segunda parte da Q209-9; os textos dessas UFs são pedidos na Q215-5.
- **(5) A fidelidade tem duas condições diferentes.** O índice de fidelidade da Lei 6.729, art. 8º, vale para **fabricante de veículos automotores**; a distribuição exclusiva por contrato vale para fabricante de **veículos, máquinas e equipamentos agrícolas ou rodoviários** e, pelo § 4º, II, **precisa de autorização** por acordo com o fisco do destino. O § 8º da cláusula segunda deixa a **UF exigir a autorização prévia**. O ERP guarda a autorização como documento (`ID_Documento_Autorizacao_Fisco`) e não a valida.
- **(6) O protocolo não diz a alíquota que se aplica à base.** O texto diz como formar a base e que o imposto é a diferença para a operação própria, mas não diz "alíquota interna". Li como a **alíquota interna do destino (ou a carga efetiva, se menor)**, a mesma ALQ intra da fórmula (C312). O FCP da ST fica para a UF.
- **(7) O ICMS da operação própria entra pelo que a nota destaca.** O ERP não recalcula a operação própria; usa o valor do item.
- **(8) O DF tem história contraditória no cabeçalho.** O cabeçalho diz "Denunciado pelo DF (Despacho 88/08)" e também "adesão do DF com efeitos em data prevista em ato do Poder Executivo (Prot. 5/11)"; o caput lista o DF como destino. Não carreguei nada de UF neste documento; o DF fica para a carga, com a pergunta C308.
- **(9) O Anexo Único do protocolo é história.** Revogado em 01/02/2023; a lista vigente é o Anexo II do Convênio 142. O documento 209 já tem os 130 CESTs do segmento 01. Notas de 2021 a janeiro de 2023 seguem o Anexo Único e **não** foram carregadas (C310).
- **(10) O imposto da ST de ICMS acaba com a transição.** A ST de ICMS sai de cena com a extinção do imposto (2029 a 2033). O desenho não projeta isso; a vigência da regra por UF aceita o fim quando a norma o disser.
- **(11) A ST de autopeças é por UF, não por protocolo.** A mesma peça, vendida para a PB e para o RJ, entra na ST com a mesma MVA de 71,78%, mas a lista, o prazo, a guia e as hipóteses de não aplicação são de cada UF. Gravar só "acordo" e "UF alcançada" (a primeira versão) não bastava.
- **(12) O Protocolo 97/10 existe e a primeira versão não o tinha.** Os RICMS de BA, MA, PA, PB e RJ citam os dois protocolos. O 97/10 não tem SP como signatária e, pelas fontes que li, **não foi revogado** em 2026 (a notícia da Senior não o lista, mas a lista dela é de "destaques").
- **(13) As revogações de 2026 não terminam a ST de autopeças.** O Protocolo 93/26 só exclui SP do 41/08; o 94/26 e o 96/26 revogam protocolos de pares de UFs (SP e CE; SP e PE). SP revogou, por portaria, a lista e a base de cálculo internas. O que SP aplica a partir de 01/10/2026 às autopeças **não aparece em nenhum texto que li** (C318).
- **(14) A tabela de MVA ajustada que a UF publica confere com a fórmula.** Com alíquota interna de 20%: (1 + 0,3656) × (1 − 0,12) ÷ (1 − 0,20) − 1 = 50,22%; (1 + 0,7178) × (1 − 0,04) ÷ (1 − 0,20) − 1 = 106,14%. A tabela existe porque a UF fixou a alíquota interna na conta. O modelo guarda o percentual publicado **e** a alíquota interna usada, e o Motor confere com `Cad_Aliquota`.
- **(15) O prazo interno do PI é diferente do interestadual.** O Decreto 13.076/2008 do PI manda recolher a ST interestadual até o dia 9 e a interna até o dia 15 (art. 5º, redação de 2008). Por isso o prazo é por tipo de operação.
- **(16) A BA mantém parte da regra fora do regulamento.** O art. 289, § 16, diz que as entradas e saídas de UF dos acordos e as MVAs ajustadas são "atualizadas na página da Secretaria da Fazenda". A regra por UF precisa de **fonte e data de publicação por linha** (campos `Fonte_Publicacao` e `Referencia_Publicacao`).
- **(17) AL tem um regime que não usa MVA.** O credenciamento do Decreto 99.605/2024 aplica 10,79% sobre o valor da nota de entrada, para atacadistas de peças de motos (CNAE 4541-2/02), opcional e negável. Cabe em `ID_Metodo_Calculo` e em `Cad_Filial_Regime_Icms`.
- **(18) O que li de PI, AP e MA é de 2008 a 2012 e não vale como valor.** O Decreto 13.076/2008 do PI (efeitos desde 01/06/2008), o Decreto 1.517/2008 do AP, a RA 25/2012 do MA e a Portaria SF 198/2008 do DF (estoque) são atos antigos; o Protocolo 93/26 já diz que o PI usa a MVA interna. Servem como prova das variações e, no Anexo B, como história.

- **(19) Os percentuais do PA são MVA ajustada, e não antecipação.** Com a MVA original de 71,78% e a fórmula do protocolo: (1 + 0,7178) × (1 − 0,12) ÷ (1 − 0,17) − 1 = 82,13% e, com 7%, 92,48% (interna de 17%, decreto de 2022); com interna de 19%, 7% dá 97,23%, 12% dá 86,63% e 4% dá 103,59% (lista de 2024). Os números de 2022 são **os mesmos** da tabela do AC. O PA não é exemplo de método por antecipação; a coluna de cada percentual é a alíquota interestadual (4%, 7%, 12%).
- **(20) O MT não implementou a MVA de fidelidade do Protocolo 41/08.** A Resposta à Consulta 18/2024 diz que a regra do § 2º, I e II, da cláusula 2ª "não foi implementada na legislação mato-grossense", e que ela só alcançaria saída de estabelecimento fabricante. As peças estão na Tabela II do Apêndice do Anexo X; a base segue os arts. 5º e 6º do Anexo X (preço fixado por órgão público; preço sugerido, desde que a tabela seja enviada antes à SEFAZ, RICMS art. 460, §§ 5º e 6º; preço do remetente mais a MVA da Portaria 195/2019 ou, na falta, a do convênio ou protocolo). O DF registra o mesmo para MT, PR, PI, RS e SP: vale a MVA da legislação interna do destino (item 28.17, redação de 2020). Isso cabe no modelo: `Cad_Icms_St_Uf_Mva` por UF e perfil, e `Cad_Icms_St_Uf_Nao_Aplicacao` para a fidelidade.
- **(21) AC, AM, DF e PR repetem os 36,56% e 71,78%.** AC: tabela de 2.1 em diante com ajustada para 12%, 7% e 4% (interna de 17%). AM: Anexo II-A, itens 1 e 2 (lista do 41/08) e 3 e 4 (outras peças), desde 01/01/2016; os §§ 10 a 14 do art. 15 foram revogados em 27/04/2015. DF: item 28 (lista com CEST, protocolos 54/13, 53/11, 5/11 e 41/08, desde 01/06/2011), MVA ajustada pela fórmula com ALQ intra "interna ou carga efetiva, se menor" (28.4), MVA original quando a interna é menor que a interestadual (28.18), substituto interno industrial, importador e atacadista conforme portaria (28.1), prazo até o dia 9 do mês seguinte (28.10) e fidelidade de fabricante de máquinas agrícolas só com autorização do fisco do DF (28.5, I, b). O item 23 do DF (Protocolo 36/04) foi revogado em 2008. PR: Resolução SEFA 20/2017, art. 5º, para os produtos do art. 27 do Anexo X (texto de 2018).
- **(22) A tabela do AC tem um valor que não confere com a fórmula.** Para 36,56% com interestadual de 4% e interna de 17%, a fórmula dá 57,95%; a tabela traz 53,90% (os outros cinco valores conferem). Pode ser erro de digitação do PDF; vai para o contador (C323). O ERP deve carregar o valor publicado e avisar a diferença (aviso de conferência com a fórmula).

## 6. Proposta

### 6.1 Como as peças se encaixam

1. O item de saída (ou de entrada) de peça vai para **`Cad_Icms_St_Acordo_Regra`** pela UF de destino, pela data da nota e pelo tipo de operação. Se a UF tem duas regras (dois acordos), vale a de menor `Prioridade_Aplicacao` cujo item esteja na lista.
2. **`Cad_Icms_St_Lista_Item`** diz se o CEST ou a NCM é alcançado ou excetuado **naquela UF e naquele acordo**.
3. **`Cad_Icms_St_Uf_Nao_Aplicacao`** diz se alguma hipótese afasta (ou mantém) a ST, com a condição.
4. **`Cad_Icms_St_Uf_Base_Criterio`** dá a ordem dos preços da base; **`Cad_Icms_St_Uf_Mva`** dá o percentual por perfil do remetente, por CEST e por alíquota interestadual; **`Cad_Aliquota`** dá a ALQ intra, conforme `Definicao_Alq_Intra`.
5. **`Cad_Icms_St_Uf_Recolhimento`** dá o prazo, a guia, as parcelas e o código de receita por tipo de operação.
6. O Motor calcula e grava a memória em **`Mov_Icms_St_Base_Calculo_Item`**, e o resultado alimenta os campos que já existem.
7. **`Cad_Autopecas_Perfil`** (remetente e destinatário) e **`Cad_Filial_Regime_Icms`** (regimes especiais) dizem quem é o contribuinte.
8. **O ERP nunca bloqueia** (D-N284): sem regra, sem percentual ou com regra provisória, calcula o que a lei fecha e **avisa**.

**Regra de desenho (sua instrução):** o modelo aceita a variação; o dado entra depois, UF por UF, com a fonte e o grau. Variação que ainda não tem campo vai para `Observacao_Regra` e gera o aviso 17, para virar campo quando se repetir.

### 6.2 As entidades novas

#### `Cad_Icms_St_Acordo_Regra` (Contabilidade & Fiscal, com vigência, 21 campos)

A regra de ST de autopeças de uma UF de destino em um acordo: o método de cálculo, a definição da alíquota interna, o tratamento do remetente do Simples, a prioridade entre acordos, a autorização do fisco, o adicional de fundo e onde a UF publica. É a cabeça das outras cinco tabelas por UF.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Acordo_Regra` | identificador | Chave. |
| `ID_Icms_St_Acordo_Regra_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Icms_St_Acordo_Regra_Versao). Fase 0, seção 2. |
| `ID_Acordo_St` | referência (Cad_Classe_Sistema, domínio = acordo_st_icms) --- identidade | O instrumento que cria a ST para a UF. Domínio aberto: `protocolo_icms_41_08`, `protocolo_icms_97_10`, `convenio_icms_142_18` e `legislacao_propria_uf`; os acordos que saíram em 2026 entram como valor quando houver carga. |
| `ID_Estado_Destino` | referência (Cad_Estado) --- identidade | A UF de destino a que a regra vale nesta versão. Se a UF sai do acordo, a versão termina; não existe linha de "UF excluída". |
| `Prioridade_Aplicacao` | número | Quando o item está na lista de dois acordos da mesma UF (MA, itens 1 a 98 em 41/08 e 97/10), vale a regra de menor número. Padrão 1. |
| `Alcance_Operacao` | enumeração {interestadual, interna, ambas} | As operações a que a regra vale. O 41/08 estende à operação interna (cláusula 5ª); o PI, a MG e o MA distinguem prazo e lista. |
| `ID_Metodo_Calculo` | referência (Cad_Classe_Sistema, domínio = metodo_calculo_st_uf) | Como a UF calcula: `mva_do_protocolo`, `mva_da_legislacao_uf`, `iva_st_divulgado_pela_uf` (SP até 30/09/2026), `aliquota_fixa_sobre_documento_entrada` (AL) e `percentual_na_antecipacao_entrada` (nenhuma UF conhecida hoje; ver Q215-6). Domínio aberto. |
| `Definicao_Alq_Intra` | enumeração {interna_ou_carga_efetiva_menor, praticada_pelo_substituto_no_destino, prevista_para_operacao_substituida} | O que é a ALQ intra da fórmula: o 41/08 e a BA usam a primeira, o 97/10 a segunda e o 129/10 a terceira. A alíquota vem de `Cad_Aliquota` (ICMS, UF de destino). |
| `Usa_Mva_Original_Se_Alq_Intra_Menor` | booleano | A ALQ intra menor que a ALQ inter leva à MVA original (41/08, cláusula 2ª, § 7º; BA, art. 289, § 15). Padrão verdadeiro. |
| `Remetente_Simples_Usa` | enumeração {mva_ajustada, mva_original, nao_aplica_ajuste} | O que a UF manda usar quando o remetente é do Simples Nacional: a BA usa a MVA original (art. 295, § 3º); MG não aplica o ajuste a microempresa e EPP (art. 20, § 6º do Anexo VII). Padrão `mva_ajustada`. |
| `Exige_Autorizacao_Fisco_Destino` | booleano | A UF exige a autorização prévia para a MVA de fidelidade (41/08, cláusula 2ª, § 8º; BA, art. 289, § 21: autorização do titular da inspetoria do domicílio fiscal do destinatário). Padrão falso. |
| `Adicional_Fundo_Percentual` | número, opcional | O adicional de fundo (FECOEP ou FECP) que a UF soma ao imposto da ST nesta regra, quando a própria regra o fixa (AL: 1% no credenciamento). Vazio quando o fundo vem de `Cad_Aliquota`. |
| `Fonte_Publicacao` | enumeração {regulamento, anexo_do_regulamento, portaria, portal_sefaz, protocolo} | Onde a UF publica o que muda: BA no portal (art. 289, § 16); MT, o PMPF e a MVA por portaria; SP, a lista por portaria da CAT. |
| `Referencia_Publicacao` | texto, opcional | O ato, a portaria ou o endereço da publicação, para o contador conferir. |
| `Observacao_Regra` | texto, opcional | O que a UF faz e não cabe em campo (por exemplo, o adicional de 5,39% do credenciamento de AL). Quem preenche ganha o aviso 17. |
| `Fundamento_Legal` | texto | O artigo e o ato da UF ou do acordo que fixam a regra. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Icms_St_Uf_Mva` (Contabilidade & Fiscal, com vigência, 16 campos)

O percentual da UF: a MVA, o IVA-ST ou o percentual de antecipação, por perfil do remetente, por CEST e, quando a UF publica a tabela ajustada, por alíquota interestadual.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Uf_Mva` | identificador | Chave. |
| `ID_Icms_St_Uf_Mva_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Icms_St_Uf_Mva_Versao). Fase 0, seção 2. |
| `ID_Icms_St_Acordo_Regra` | referência (Cad_Icms_St_Acordo_Regra) --- identidade | A regra da UF e do acordo a que o percentual pertence. |
| `ID_Perfil_Remetente_St` | referência (Cad_Classe_Sistema, domínio = perfil_remetente_st) --- identidade | O perfil do remetente: `fabricante_indice_fidelidade`, `distribuicao_exclusiva_contrato`, `atacadista_controlado` e `demais`. Domínio aberto: MG (art. 71) trata a montadora com contrato de fidelidade à parte. |
| `ID_Cest` | referência (Cad_Cest), opcional --- identidade | O CEST a que o percentual vale; vazio quando vale para toda a lista da regra. Existe porque a lista de uma UF pode trazer percentual por item. |
| `Tipo_Percentual` | enumeração {mva_st, iva_st, antecipacao_entrada} --- identidade | O que o número é: a MVA do protocolo ou da UF, o IVA-ST (SP) ou o percentual de antecipação na entrada (nenhuma UF conhecida hoje; Q215-6). |
| `Aliquota_Interestadual_Percentual` | número, opcional --- identidade | A alíquota interestadual (4, 7 ou 12) quando a UF publica o percentual já ajustado por alíquota (PB, RJ, PI, MA e MG, art. 71); vazio na linha do percentual original. |
| `Aliquota_Interna_Referencia_Percentual` | número, opcional | A alíquota interna com que a UF calculou o percentual ajustado publicado (17% no PI, MA e AP; 20% na PB e no RJ). O Motor confere com `Cad_Aliquota` e avisa se diferir. |
| `Percentual` | número | O percentual: a MVA, o IVA-ST ou a antecipação original, ou, na linha com alíquota interestadual, o ajustado publicado. |
| `Origem_Valor` | enumeração {protocolo, legislacao_uf, tabela_publicada_uf} | De onde vem o número: o protocolo (36,56 e 71,78), a legislação interna (AL, BA, MT, PR e PI desde 2023) ou a tabela que a UF publica. |
| `Fundamento_Legal` | texto | O artigo, o anexo ou o item da lista que traz o número. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Icms_St_Uf_Base_Criterio` (Contabilidade & Fiscal, com vigência, 14 campos)

A ordem dos preços com que a UF forma a base da ST: cada linha é um critério, com a ordem, a condição de uso e se o frete entra.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Uf_Base_Criterio` | identificador | Chave. |
| `ID_Icms_St_Uf_Base_Criterio_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Icms_St_Uf_Base_Criterio_Versao). Fase 0, seção 2. |
| `ID_Icms_St_Acordo_Regra` | referência (Cad_Icms_St_Acordo_Regra) --- identidade | A regra da UF e do acordo. |
| `Ordem` | número --- identidade | A posição do critério na sequência; o Motor usa o primeiro que tem valor. |
| `Tipo_Criterio` | enumeração {preco_maximo_orgao_publico, pmpf, preco_sugerido_fabricante, preco_praticado_com_encargos_e_mva, valor_documento_entrada, preco_efetivo_ativo_consumo, valor_operacao_mais_diferencial} | O preço da base: o fixado por órgão público, o PMPF, o sugerido pelo fabricante ou importador, o preço do remetente com encargos e MVA, o valor da nota de entrada (AL), o preço efetivo no ativo ou consumo (41/08, cláusula 2ª, § 5º) e o valor da operação mais o diferencial de alíquotas (MT, art. 8º). |
| `Inclui_Frete_Na_Base` | booleano | O frete entra na base. Quando falso e o frete não pode entrar, o destinatário recolhe o imposto do frete (R13). |
| `Condicao_Uso` | enumeração {sempre, somente_se_maior_que_pmpf, somente_interestadual, somente_ativo_consumo} | Quando o critério vale: MT usa o preço praticado com MVA nas compras interestaduais quando o resultado for maior que o PMPF (art. 6º, § 4º). Padrão `sempre`. |
| `Ato_Divulgacao` | texto, opcional | A portaria que divulga o PMPF ou a MVA (MT: Portarias 195/2019 e 199/2019, citadas no Anexo X). |
| `Fundamento_Legal` | texto | O artigo da UF ou do acordo que fixa o critério. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Icms_St_Uf_Recolhimento` (Contabilidade & Fiscal, com vigência, 16 campos)

O prazo, a guia, as parcelas e o código de receita da ST em uma UF, por tipo de operação.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Uf_Recolhimento` | identificador | Chave. |
| `ID_Icms_St_Uf_Recolhimento_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Icms_St_Uf_Recolhimento_Versao). Fase 0, seção 2. |
| `ID_Icms_St_Acordo_Regra` | referência (Cad_Icms_St_Acordo_Regra) --- identidade | A regra da UF e do acordo. |
| `Tipo_Operacao` | enumeração {interestadual_saida, interna_saida, entrada_antecipacao, importacao, ativo_consumo_diferencial, estoque_na_entrada_no_regime} --- identidade | A operação a que o prazo vale: PI tem prazo diferente para a interna; AL, para a importação; DF e AP, para o estoque na entrada no regime. |
| `Regra_Prazo` | enumeração {dia_do_mes_seguinte, periodo_apuracao_da_entrada, dias_apos_desembaraco, regra_geral_da_uf} | Como o prazo se conta: no dia tal do mês seguinte (protocolo, MG, AP), no período de apuração da entrada (SP, em uma das redações), depois do desembaraço (AL) ou pela regra geral da UF. |
| `Dia_Numero` | número, opcional | O dia (9 ou 15) ou o número de dias. |
| `Guia` | enumeração {gnre, dae, gare, outra} | A guia: a GNRE nas operações interestaduais; DAE, GARE ou outra na interna e na entrada. |
| `Guia_Especifica_Por_Acordo` | booleano | A UF exige GNRE própria para cada convênio ou protocolo (BA, art. 295, § 2º). Padrão falso. |
| `Numero_Parcelas_Maximo` | número, opcional | O número de parcelas do pagamento: 12 no estoque do DF e do AP. Vazio quando à vista. |
| `ID_Icms_Obrigacao_Recolher` | referência (Cad_Icms_Obrigacao_Recolher), opcional | O código de receita da UF para esta operação; vazio até a carga. |
| `Fundamento_Legal` | texto | O artigo e o ato da UF. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Icms_St_Uf_Nao_Aplicacao` (Contabilidade & Fiscal, com vigência, 14 campos)

Uma hipótese em que a UF afasta a ST, ou a mantém quando o acordo a afastaria, com a condição.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Uf_Nao_Aplicacao` | identificador | Chave. |
| `ID_Icms_St_Uf_Nao_Aplicacao_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Icms_St_Uf_Nao_Aplicacao_Versao). Fase 0, seção 2. |
| `ID_Icms_St_Acordo_Regra` | referência (Cad_Icms_St_Acordo_Regra) --- identidade | A regra da UF e do acordo. |
| `ID_Hipotese_Nao_Aplicacao` | referência (Cad_Classe_Sistema, domínio = hipotese_nao_aplicacao_st) --- identidade | A hipótese. Domínio aberto: `destinatario_industrial`, `mesmo_titular_nao_varejista`, `destino_fabricante_veiculo_ou_autopecas`, `remessa_industrial_insumo`, `retorno_encomendante`, `destinatario_regime_especial_substituto`, `item_com_isencao_interna`, `escala_industrial_nao_relevante` e `uso_nao_automotivo`. |
| `Efeito` | enumeração {afasta_st, mantem_st} | `afasta_st`: a ST não se aplica; `mantem_st`: a UF "dispõe de forma diferente" (41/08, cláusula 1ª, § 2º) e a ST se aplica mesmo na hipótese. |
| `Condicao_Texto` | texto, opcional | A condição escrita (MG: "desde que o industrial não comercialize a mesma mercadoria"). |
| `Exige_Nao_Comercializar_Mesmo_Item` | booleano | A hipótese só vale se o destinatário industrial não comercializa o mesmo bem (campo `Comercializa_Mesmo_Item` do perfil, documento 209). Padrão falso. |
| `Exige_Indicar_Dispositivo_Na_Nota` | booleano | A UF exige que o documento indique o dispositivo que afasta a ST (MG, art. 18, § 4º). Padrão falso. |
| `Fundamento_Legal` | texto | O artigo e o ato da UF ou do acordo. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Icms_St_Lista_Item` (Contabilidade & Fiscal, com vigência, 16 campos)

O item (CEST ou NCM) que um acordo, ou uma UF dentro do acordo, alcança ou exceta, com a numeração da lista da UF. Substitui o `Cad_Icms_St_Acordo_Cest` da primeira versão, que não tinha UF.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Lista_Item` | identificador | Chave. |
| `ID_Icms_St_Lista_Item_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Icms_St_Lista_Item_Versao). Fase 0, seção 2. |
| `ID_Acordo_St` | referência (Cad_Classe_Sistema, domínio = acordo_st_icms) --- identidade | O acordo a que a lista pertence. |
| `ID_Estado_Destino` | referência (Cad_Estado), opcional --- identidade | A UF da lista; vazio quando a lista vale para todas as UFs do acordo (a exceção de seis CEST do 41/08). |
| `ID_Cest` | referência (Cad_Cest), opcional --- identidade | O CEST do item; vazio quando a lista da UF é só por NCM (PI, MA e AP). |
| `ID_Classificacao` | referência (Cad_Classificacao_Mercadoria), opcional --- identidade | A NCM do item, de qualquer nível; vazio quando o item é por CEST. |
| `Condicao` | enumeração {alcancado, excetuado} | `excetuado`: o acordo ou a UF não alcança o item. O Motor trata como alcançado todo CEST do Anexo II do Convênio 142 que não tem linha `excetuado`, salvo UF que tenha lista positiva própria. |
| `Ambito` | enumeração {interestadual, interno, ambos} | Onde a regra vale: MG, item 1.1 (interno e acordo) e 1.2 (só interno). |
| `Numero_Item_Lista` | código (até 20), opcional | O número do item na lista da UF (MG 1.8, RJ 7.8, PB 85.0), para o contador conferir. |
| `Condicao_Texto` | texto, opcional | A ressalva da lista ("exceto os itens do CEST 01.077.00"; "uso especificamente automotivo"). |
| `Fundamento_Legal` | texto | O anexo, o item e o ato. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Mov_Icms_St_Base_Calculo_Item` (Contabilidade & Fiscal, sem vigência, 27 campos)

A memória do cálculo da base e do imposto retido de um item sob uma regra de ST: a regra que valeu, o método, o critério da base, o percentual e de onde veio, as alíquotas, a base, o imposto, o vencimento e quem recolhe. Existe para auditoria e para os avisos; o resultado alimenta `Mov_Nota_Fiscal_Saida_Item_St_Informacao` e `Mov_Apuracao_Tributo_Item.Valor_Mva`.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Base_Calculo_Item` | identificador | Chave. |
| `ID_Item_Saida` | referência (Mov_Nota_Fiscal_Saida_Item) | O item de saída. 1:1: um item tem uma memória de ST. |
| `ID_Icms_St_Acordo_Regra` | referência (Cad_Icms_St_Acordo_Regra), opcional | A regra da UF que valeu. Vazio quando o item não está sob regra carregada (aviso 1). |
| `ID_Estado_Destino` | referência (Cad_Estado) | A UF de destino do imposto retido. |
| `Tipo_Operacao` | enumeração {interestadual_saida, interna_saida, entrada_antecipacao, importacao, ativo_consumo_diferencial, estoque_na_entrada_no_regime} | A operação, que escolhe o prazo e a guia em `Cad_Icms_St_Uf_Recolhimento`. |
| `ID_Metodo_Calculo` | referência (Cad_Classe_Sistema, domínio = metodo_calculo_st_uf), opcional | O método da regra, copiado para a memória (a regra pode mudar depois). |
| `Criterio_Base_Aplicado` | enumeração {preco_maximo_orgao_publico, pmpf, preco_sugerido_fabricante, preco_praticado_com_encargos_e_mva, valor_documento_entrada, preco_efetivo_ativo_consumo, valor_operacao_mais_diferencial}, opcional | O critério de `Cad_Icms_St_Uf_Base_Criterio` que formou a base. |
| `Valor_Preco_Referencia` | número, opcional | O preço máximo, o PMPF ou o sugerido, quando o critério é um deles. |
| `Valor_Frete_Acrescido` | número, opcional | O frete somado à base quando não estava no preço. |
| `Valor_Preco_Remetente_Com_Encargos` | número, opcional | O preço do remetente com frete, seguro, impostos e encargos, nos critérios que o usam. |
| `ID_Icms_St_Uf_Mva` | referência (Cad_Icms_St_Uf_Mva), opcional | A linha de percentual que valeu. Vazia quando o método não usa percentual ou quando não há carga (aviso 3). |
| `ID_Perfil_Remetente_St` | referência (Cad_Classe_Sistema, domínio = perfil_remetente_st), opcional | O perfil do remetente que escolheu a linha. |
| `Mva_Original` | número, opcional | O percentual original usado, em percentual. |
| `Aliquota_Interestadual` | número, opcional | A ALQ inter da operação. |
| `Aliquota_Interna_Ou_Carga_Efetiva` | número | A ALQ intra, conforme `Definicao_Alq_Intra` da regra. Vale também para o imposto sobre a base. |
| `Mva_Ajustada` | número, opcional | O resultado da fórmula, ou o ajustado publicado pela UF, em percentual. |
| `Regra_Mva_Aplicada` | enumeração {mva_ajustada, mva_ajustada_tabelada_uf, mva_original_alq_intra_menor, mva_original_remetente_simples}, opcional | Qual regra escolheu o percentual: a fórmula, a tabela da UF, a ALQ intra menor ou o remetente do Simples. |
| `Base_Calculo_St` | número | A base do imposto retido. Copiada para `Base_Calculo_St_Origem_Destino` da informação de ST do item. |
| `Valor_Adicional_Fundo` | número, opcional | O adicional de fundo somado ao imposto (`Adicional_Fundo_Percentual`). |
| `Valor_Icms_Sobre_Base` | número | A base vezes a ALQ intra. |
| `Valor_Icms_Operacao_Propria` | número | O ICMS da operação própria, como destacado na nota. |
| `Valor_Icms_St_Retido` | número | A diferença entre os dois, mais o adicional de fundo. |
| `Data_Vencimento` | data, opcional | A data pela `Regra_Prazo` e `Dia_Numero` da UF. |
| `Recolhe_Destinatario` | booleano | O frete não pôde entrar na base e o destinatário recolhe. Padrão falso. |
| `ID_Apuracao` | referência (Mov_Apuracao_Tributo_Item), opcional | A linha de apuração que recebeu o resultado. |
| `Dados_Provisorios` | booleano | Verdadeiro se a regra, o percentual ou o critério usado está `provisorio`: o relatório avisa. |
| `Memoria_Calculo` | texto | O texto da conta, para auditoria. |

### 6.3 Campos novos em entidades existentes

| Entidade | Campo | Tipo | Para quê |
|---|---|---|---|
| `Cad_Autopecas_Perfil` | `Regime_Fidelidade_Distribuicao` | enumeração {nenhum, indice_fidelidade_lei_6729_art_8, distribuicao_exclusiva_contrato_fidelidade} | A condição do fabricante que dá a MVA de fidelidade (41/08, cláusula 2ª, § 2º, I, "a" e "b") |
| `Cad_Autopecas_Perfil` | `Papel_Substituto_St` | enumeração {nao_substituto_subsequentes, fabricante_par_4, designado_convencao_marca_par_5, atacadista_controlado_par_6} | Quem retém nas saídas subsequentes de todas as peças, mesmo as excetuadas (cláusula 1ª, §§ 4º a 6º) |
| `Cad_Autopecas_Perfil` | `ID_Documento_Autorizacao_Fisco` | referência (Cad_Documento), opcional | A autorização do fisco de destino (41/08, § 4º, II e § 8º; BA, § 21). O ERP guarda e não valida |
| `Cad_Filial_Regime_Icms` | `Natureza_Regime` | enumeração {tributo, obrigacao_acessoria}, opcional | Distingue o regime de imposto (credenciamento de AL, dispensa de MG) do de obrigação acessória (substituir documento, centralizar escrita, dispensa, do MS). Vazio nas linhas anteriores |
| `Cad_Filial_Regime_Icms` | `Renovacao_Automatica` | booleano, opcional | O regime se renova sozinho se o contribuinte não tem pendência (MS) |
| `Cad_Filial_Regime_Icms` | `Prazo_Meses` | número, opcional | O prazo da concessão, quando a UF o fixa (MS: 6 meses) |

**Valores e domínios** (sem campo novo):

| Entidade | Mudança |
|---|---|
| `Cad_Classe_Sistema` | **4 domínios abertos novos:** `acordo_st_icms`, `metodo_calculo_st_uf`, `perfil_remetente_st` e `hipotese_nao_aplicacao_st`, com os valores das descrições acima. **Sem carga de UF** |
| `Cad_Classe_Sistema` (domínio `tipo_regime_icms`) | **6 valores novos**: `credenciamento_substituto_atacadista_pecas` (AL), `dispensa_st_autopecas_regime_especial` (MG, art. 73, § 1º), `acessorio_substituir_modificar_documento`, `acessorio_centralizar_escrita`, `acessorio_periodicidade_diferente` e `acessorio_dispensa_emissao_escrituracao_informacao` (MS) |
| `Cad_Motor_Regra` e filhas | **Carga:** 18 regras (Anexo A), provisórias |
| `Mov_Nota_Fiscal_Saida_Item_St_Informacao` | **Nenhum campo novo:** `Base_Calculo_St_Origem_Destino` recebe a base da memória; `Dispositivo_Inaplicabilidade_St` continua valendo para a cláusula nona do Convênio 142 |
| `Cad_Icms_Obrigacao_Recolher` | **Nenhum campo novo:** o código de receita de cada UF entra na carga e `Cad_Icms_St_Uf_Recolhimento` aponta para ele |
| `Mov_Inventario_Item_Complemento_St` | **Nenhum campo novo:** o estoque na entrada no regime reaproveita o complemento; o prazo e as parcelas estão em `Cad_Icms_St_Uf_Recolhimento` |

### 6.4 Exemplos numéricos

As alíquotas abaixo são **hipotéticas** (o protocolo não as fixa); servem só para conferir a fórmula. Preço do remetente R$ 1.000,00, frete R$ 50,00 na nota, base antes da MVA R$ 1.050,00, ICMS da operação própria sobre R$ 1.050,00.

| Caso | MVA original | ALQ inter | ALQ intra | MVA aplicada | Base de ST | ICMS sobre a base | ICMS próprio | Retido |
|---|---|---|---|---|---|---|---|---|
| A. Demais casos, destino com protocolo | 71,78% | 12% | 18% | ajustada, 84,3493% | R$ 1.935,67 | R$ 348,42 | R$ 126,00 | **R$ 222,42** |
| B. Fabricante com fidelidade | 36,56% | 12% | 18% | ajustada, 46,5522% | R$ 1.538,80 | R$ 276,98 | R$ 126,00 | **R$ 150,98** |
| C. Demais casos, origem em UF de 7% | 71,78% | 7% | 18% | ajustada, 94,8237% | R$ 2.045,65 | R$ 368,22 | R$ 73,50 | **R$ 294,72** |
| D. ALQ intra menor que a inter (§ 7º) | 71,78% | 12% | 7% | original, 71,78% | R$ 1.803,69 | R$ 126,26 | R$ 126,00 | **R$ 0,26** |
| E. Preço máximo de varejo fixado de R$ 2.400,00 | não usa | 12% | 18% | não usa | R$ 2.450,00 | R$ 441,00 | R$ 126,00 | **R$ 315,00** |

Na fórmula, o caso A é (1 + 0,7178) × (1 − 0,12) ÷ (1 − 0,18) − 1 = 0,843493. O caso D mostra o efeito do § 7º: sem ele, a MVA ajustada seria 62,54%, a base R$ 1.706,72 e o ICMS sobre a base (R$ 119,47) ficaria abaixo do ICMS próprio (R$ 126,00), com imposto retido negativo.

**F. Tabela publicada pela UF (PB, Anexo 05).** Mesmos R$ 1.050,00 e ICMS próprio de R$ 126,00 (12%). A tabela traz 88,96% para 71,78% com interestadual de 12% e alíquota interna de 20%: base de ST R$ 1.984,08 (1.050 × 1,8896), ICMS sobre a base R$ 396,82, retido **R$ 270,82**. O Motor usa o ajustado publicado (`Regra_Mva_Aplicada` = `mva_ajustada_tabelada_uf`) e confere com a fórmula: bate.

**G. Credenciamento de AL.** Valor do documento de entrada (com IPI, frete e seguros) R$ 1.000,00: imposto da ST R$ 107,90 (10,79%), sem o adicional de fundo. Não há MVA, base de preço nem ajuste: `ID_Metodo_Calculo` = `aliquota_fixa_sobre_documento_entrada` e `Criterio_Base_Aplicado` = `valor_documento_entrada`.

As alíquotas e os valores dos exemplos são **hipotéticos**, só para conferir a conta; os percentuais F e G são os lidos nas fontes da seção 2 e valem como ilustração, não como dado de carga.

## 7. Regras de texto: o que o Motor avisa

| N | Aviso | Quando |
|---|---|---|
| 1 | UF sem regra de ST carregada | Peça com CEST ou NCM de autopeça e a UF de destino não tem linha vigente em `Cad_Icms_St_Acordo_Regra` na data e na operação da nota |
| 2 | Item fora da lista da UF | O CEST ou a NCM está como `excetuado` em `Cad_Icms_St_Lista_Item`, não está na lista positiva da UF, ou o CEST está vazio (o CEST vai em todo item: Convênio 142, cláusula 20ª) |
| 3 | Percentual da UF sem carga | O método usa percentual e não há linha vigente em `Cad_Icms_St_Uf_Mva` para o perfil do remetente, o CEST e a alíquota interestadual |
| 4 | Hipótese de não aplicação | A regra da UF tem hipótese com `Efeito` = `afasta_st` e o destinatário a cumpre; se `Exige_Indicar_Dispositivo_Na_Nota`, o aviso lembra de indicar o dispositivo |
| 5 | MVA de fidelidade sem autorização | `Regime_Fidelidade_Distribuicao` é `distribuicao_exclusiva_contrato_fidelidade` e `ID_Documento_Autorizacao_Fisco` está vazio, ou a UF exige a autorização |
| 6 | ALQ intra menor que a inter | O Motor aplicou a MVA original (`Usa_Mva_Original_Se_Alq_Intra_Menor`) |
| 7 | Frete fora da base | `Recolhe_Destinatario` verdadeiro: o destinatário recolhe o imposto do frete |
| 8 | UF fora do acordo | O destino saiu do acordo na data da nota (SP em 01/10/2026, RS em 01/11/2024; ES, GO e SC denunciaram): sem regra do acordo; conferir a regra própria da UF |
| 9 | Peça sem uso automotivo comprovado | O § 1º do 41/08 (e MG, art. 73) exige uso especificamente automotivo e o destinatário não tem perfil automotivo |
| 10 | Regra provisória | A regra, o percentual, o critério, o prazo ou a lista usada está `provisorio` |
| 11 | Nota anterior a 01/02/2023 | A data da nota é anterior à redação do Protocolo 95/22: valia o Anexo Único, que não foi carregado |
| 12 | Preço de referência não informado | O critério é `preco_maximo_orgao_publico`, `pmpf` ou `preco_sugerido_fabricante` e `Valor_Preco_Referencia` está vazio |
| 13 | Item em dois acordos da mesma UF | O item está na lista de duas regras da UF (por exemplo, 41/08 e 97/10 no MA): o Motor usou a de menor `Prioridade_Aplicacao` |
| 14 | Remetente do Simples Nacional | A regra tem `Remetente_Simples_Usa` diferente de `mva_ajustada` e o remetente é do Simples: usou a MVA original ou não ajustou |
| 15 | Método especial sem percentual | O método é IVA-ST, alíquota fixa ou antecipação na entrada e a linha de percentual não está carregada |
| 16 | Regime especial ativo | O remetente ou o destinatário tem em `Cad_Filial_Regime_Icms` um regime que dispensa ou altera a ST ou a obrigação acessória (credenciamento de AL, dispensa de MG, regime de MS) |
| 17 | Variação fora de campo | A regra da UF tem `Observacao_Regra` preenchida: a variação ainda não tem campo; conferir a observação e propor o campo |
| 18 | Regra da UF publicada fora do regulamento | `Fonte_Publicacao` é `portal_sefaz` ou `portaria`: conferir a publicação vigente na data da nota (BA, MT e SP) |

## 8. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| Q215-1 | Aprova as **7 entidades novas** como no 6.2: `Cad_Icms_St_Acordo_Regra` (21 campos), `Cad_Icms_St_Uf_Mva` (16), `Cad_Icms_St_Uf_Base_Criterio` (14), `Cad_Icms_St_Uf_Recolhimento` (16), `Cad_Icms_St_Uf_Nao_Aplicacao` (14), `Cad_Icms_St_Lista_Item` (16) e `Mov_Icms_St_Base_Calculo_Item` (27)? | Sim |
| Q215-2 | Aprova os **6 campos novos** em entidades existentes (3 em `Cad_Autopecas_Perfil` e 3 em `Cad_Filial_Regime_Icms`), os **4 domínios abertos** e os **6 valores novos** de `tipo_regime_icms` (6.3)? | Sim |
| Q215-3 | Aprova que **não haja carga de UF neste documento**: o que li fica no Anexo B como referência e a carga entra depois, UF por UF, com a fonte oficial e o grau de cada linha? | Sim |
| Q215-4 | Aprova as **18 regras** (Anexo A) e os **18 avisos** (seção 7) como texto do Motor, sempre sem bloquear (D-N284)? | Sim |
| Q215-5 | Quando for dar a carga, envia os textos oficiais que ainda faltam: o **Anexo X do RICMS-MT** e a **Portaria 195/2019**, o **Anexo 1 do RICMS-BA** (para eu transcrever os valores), o regulamento atual de ST do **RICMS-PR**, o **Decreto 90.309/2023 de AL** e os Protocolos **97/10, 93/26, 94/26 e 96/26** em PDF do CONFAZ? (AC, AM e DF já foram lidos.) | Enviar, sem pressa (só trava a carga) |
| Q215-6 | O domínio `antecipacao_entrada` (em `Tipo_Percentual`) e `percentual_na_antecipacao_entrada` (em `ID_Metodo_Calculo`) ficam como valores previstos mesmo sem UF que os use hoje, já que o PA era o único exemplo e era MVA ajustada? | Manter (domínio aberto, custo zero). **Aprovada em 12/11/2026 (D-N573).** |

## 9. O que acontece se você aprovar

- **Tudo (Q215-1 a Q215-5):** 7 entidades novas e 130 campos (124 nas entidades novas e 6 nas existentes, 3 no perfil de autopeças e 3 no regime de ICMS da filial), 29 campos de referência novos (28 nas entidades novas e 1 no perfil) e 4 domínios abertos novos. Sobre a revisão 42 (1.206 entidades, 13.895 campos, 3.586 campos de referência, 360 domínios e 247 mestres): **1.213 entidades, 14.025 campos, 3.615 campos de referência, 364 domínios e 253 mestres** (as seis entidades com vigência viram mestres). No ensaio com o gerador de DDL: 1.466 tabelas físicas (+13, com as seis tabelas de versão), 3.868 chaves estrangeiras (+35), 3.959 índices (+35) e 11.791 comentários (+123); a auditoria fecha com **0 achados em aberto**; as seis tabelas de cadastro entram na onda 3 (Contabilidade & Fiscal, de 642 para 648 entidades) e `Mov_Icms_St_Base_Calculo_Item`, na onda 4 (de 124 para 125). São somas do ensaio, a conferir no "consolidar".
- **Carga:** 4 domínios com 22 valores (4 de acordo, 5 de método de cálculo, 4 de perfil do remetente e 9 de hipótese de não aplicação), 6 valores novos em `tipo_regime_icms`, 18 regras e 18 avisos do Motor, tudo provisório. **Nenhuma linha de UF** (percentual, lista, prazo ou critério de base): isso entra depois, tabela por tabela, com o Anexo B como referência.
- **Ao contador:** dezesseis perguntas novas, C308 a C323 (documento 188, Parte 20); a Parte 20 da primeira versão (C308 a C316) é substituída por esta.
- **Se a Q215-1 vier "não":** a ST de autopeças segue o R15 do 209 (regra da UF, sem lugar para ela), e o usuário digita a MVA em `Mov_Apuracao_Tributo_Item.Valor_Mva` sem memória do cálculo e sem lugar para as variações por UF.

## 10. Limites

- **MT: só li uma resposta de consulta.** A SEFAZ-MT não entrega o texto do Anexo X pelo navegador e eu não contorno; a Portaria 195/2019 e o PMPF ficam sem leitura. **BA:** li o item 1.0 do Anexo 1, mas os valores não foram transcritos. **AC, AM e DF:** lidos em 12/11/2026 (AC e AM, versão atual; DF, texto compilado); **PR:** só a Resolução SEFA 20/2017, de 2018.
- **O que li de PI, AP, MA e DF é de 2008 a 2012** e as de AL, PR e RJ são cópias de terceiros sem data de atualização. Valem como prova de variação, não como valor para a carga.
- **SP:** não sei o que a UF aplica às autopeças depois de 01/10/2026 (C318). Os arts. 313-O e 313-P foram lidos em parte; o 313-P só por resumo.
- **A BA que li é o texto de 29/12/2020**, anterior à MVA própria de 2023 e ao Decreto 24.540/2026. O Anexo 1 não está no arquivo.
- **Os Protocolos 97/10 e 129/10** foram lidos em cópias truncadas de portais privados; as revogações de 2026, no despacho do DOU (93/26, texto lido) e em notícia da Senior (94/26 e 96/26, por notícia).
- **Dois resumos de leitura automática foram descartados por contradizerem o texto literal** (o do Anexo I do RJ e o do Anexo 05 da PB sobre o item 1.0); usei só o literal.
- **A ALQ intra** e a **ordem dos critérios** em cada UF são, quando não lidas no texto, leitura minha (C312, C322, C323).
- **O imposto da ST de ICMS acaba com a transição** (2029 a 2033). O desenho não projeta isso; a vigência das tabelas por UF aceita o fim quando a norma o disser.

## Anexo A. As 18 regras provisórias do Motor

| Regra | Se | Resultado | Fundamento | Vigência |
|---|---|---|---|---|
| R1 | Operação com peça de autopeça, regra vigente da UF e do tipo de operação em `Cad_Icms_St_Acordo_Regra`, item na lista (`alcancado`, ou CEST do Anexo II sem linha `excetuado`) e nenhuma hipótese de não aplicação cumprida | O **remetente** é o substituto e retém o ICMS das operações seguintes (ou o método da UF se aplica) | Protocolo 41/08, cláusula 1ª, caput e § 1º; regra da UF | conforme a regra da UF |
| R2 | A UF tem hipótese em `Cad_Icms_St_Uf_Nao_Aplicacao` cumprida pelo destinatário | `afasta_st`: a ST não se aplica e o Motor grava o dispositivo; `mantem_st`: a ST se aplica | 41/08, cláusula 1ª, § 2º; MG, art. 18; SP, art. 313-O, § 3º | conforme a regra da UF |
| R3 | Peça para renovação, recondicionamento ou beneficiamento, ou para ativo imobilizado ou uso e consumo | A ST se aplica; no ativo e no consumo vale o diferencial de alíquotas e o critério de base próprio | 41/08, cláusula 1ª, § 3º; cláusula 2ª, § 5º; MT, art. 8º | conforme a regra da UF |
| R4 | Remetente com `Papel_Substituto_St` diferente de `nao_substituto_subsequentes` | Responde pela retenção das saídas seguintes de **todas** as peças do § 1º, mesmo as excetuadas no caput | 41/08, cláusula 1ª, §§ 4º a 6º | 01/02/2023 |
| R5 | A regra tem critérios em `Cad_Icms_St_Uf_Base_Criterio` | O Motor percorre por `Ordem`, respeitando `Condicao_Uso`, e usa o primeiro critério com valor; o frete entra conforme `Inclui_Frete_Na_Base` | 41/08, cláusula 2ª; MT, art. 6º; MG, art. 20 | conforme a regra da UF |
| R6 | O critério usa percentual | Escolhe a linha de `Cad_Icms_St_Uf_Mva` pelo perfil do remetente, pelo CEST (a linha do CEST antes da geral) e pelo `Tipo_Percentual`; se há linha com a alíquota interestadual da operação, usa o ajustado publicado; senão calcula a fórmula | 41/08, cláusula 2ª, §§ 1º e 2º; PB, Anexo 05; RJ, item 7 | conforme a regra da UF |
| R7 | A fórmula da MVA ajustada | ALQ intra pela `Definicao_Alq_Intra` da regra, lida em `Cad_Aliquota` (ICMS, UF de destino), ou a carga efetiva se menor | 41/08, cláusula 2ª, § 1º, III; 97/10; 129/10; BA, art. 289, § 14 | conforme a regra da UF |
| R8 | A ALQ intra é menor que a ALQ inter e `Usa_Mva_Original_Se_Alq_Intra_Menor` é verdadeiro | Usa a MVA original, sem ajuste | 41/08, cláusula 2ª, § 7º; BA, art. 289, § 15 | conforme a regra da UF |
| R9 | O remetente é do Simples Nacional e a regra tem `Remetente_Simples_Usa` diferente de `mva_ajustada` | Usa a MVA original ou não aplica o ajuste | BA, art. 295, § 3º; MG, art. 20, § 6º | conforme a regra da UF |
| R10 | O método da UF não é MVA (IVA-ST, alíquota fixa sobre a nota de entrada, antecipação) | Aplica o percentual da linha correspondente sobre a base do critério, sem ajuste por alíquota, salvo se a linha for ajustada | SP, SRE 16/23; AL, Decreto 99.605, art. 4º | conforme a regra da UF |
| R11 | A base de ST foi formada | Imposto retido = base × ALQ intra, menos o ICMS da operação própria, mais o adicional de fundo, se a regra o fixa | 41/08, cláusula 3ª; AL, art. 4º, § 3º | conforme a regra da UF |
| R12 | Há imposto retido | Vencimento pela `Regra_Prazo` e `Dia_Numero` do `Tipo_Operacao`, com a guia e o código de receita da UF; GNRE específica por acordo quando `Guia_Especifica_Por_Acordo` | 41/08, cláusula 4ª; PI, art. 5º; BA, art. 295, § 2º | conforme a regra da UF |
| R13 | O frete não pode entrar na base | O destinatário recolhe o imposto correspondente, com o percentual | 41/08, cláusula 2ª, § 4º; MG, art. 20, § 1º, II | conforme a regra da UF |
| R14 | Operação interna e `Alcance_Operacao` inclui a interna | ST com o percentual, o prazo e a lista da regra interna | 41/08, cláusula 5ª; PI, art. 5º | conforme a regra da UF |
| R15 | Hipótese da cláusula nona do Convênio 142 (R14 do documento 209) | A inaplicabilidade continua valendo; o dispositivo vai à nota | Convênio 142, cláusulas 9ª e 20ª | sem fim fixado |
| R16 | O item está na lista de duas regras da UF | Vale a regra de menor `Prioridade_Aplicacao`; aviso 13 | MA, art. 6º do Anexo 4.41; BA, art. 289, § 21 | conforme a regra da UF |
| R17 | A UF exige autorização prévia (`Exige_Autorizacao_Fisco_Destino`) e o perfil não tem o documento | A MVA de fidelidade não vale: usa a de `demais`; aviso 5 | 41/08, cláusula 2ª, § 8º; BA, § 21 | conforme a regra da UF |
| R18 | Estoque na entrada no regime (`Tipo_Operacao` = `estoque_na_entrada_no_regime`) | O imposto do estoque segue o prazo, a guia e o número máximo de parcelas da linha; o inventário é o do Bloco H (motivo 06) | DF, Portaria SF 198/2008; AP, Decreto 145/2009 | conforme a regra da UF |

## Anexo B. Quadro de referência para a carga (não é carga)

Os números abaixo **não entram no dicionário neste documento**. Servem à carga futura, UF por UF; cada linha diz o grau da fonte (**O** oficial, **T** terceiro, **S** portal privado) e se está provavelmente superada.

| UF | Acordo e lista | MVA original (fidelidade e demais) | Ajustada publicada | Prazo | Grau e observação |
|---|---|---|---|---|---|
| MG | Anexo VII, Parte 2, item 1 (128 itens e o 999.0): 41/08 em 15 UFs; seis CEST só no interno | 71,78% na lista; art. 71: 36,56% interna, 46,55% (12%/18%), 59,88% (4%/18%), 48,97% (4%/12%) | Fórmula do art. 20, § 5º | Dia 9 do mês seguinte (art. 74) | O; código de receita não achado |
| SP | Art. 313-O (lista da CAT 68/19, Anexo XIV, **revogado em 01/10/2026**) | IVA-ST 47,19% e 72,15% (SRE 16/23, **revogada em 01/10/2026**) | Fórmula do § 2º do art. 1º da SRE 16/23 | Período de apuração da entrada ou art. 426-A (duas redações) | O; a regra posterior a 01/10/2026 não foi encontrada |
| PB | Anexo 05, itens 1.0 a 89.0 (CEST 01.001.00 a 01.089.00), alíquota 20% | 36,56% e 71,78% | 50,22%, 58,75%, 63,87% (fidelidade) e 88,96%, 99,69%, 106,14% (demais), para 12%, 7% e 4% | Não consta no Anexo | O, versão de 05/02/2025 |
| RJ | Anexo I, item 7 (7.1 a 7.132), 41/08 e 97/10 | 36,56% e 71,78% | 50,22% e 63,87% (fidelidade); 88,96% e 106,14% (demais) | Não consta | T, sem data |
| PA | Decreto 3.637/2024, art. 713-D (41/08 e 97/10); itens 42, 56, 63, 85, 90, 105 e 106 | 71,78% na lista interna | **MVA ajustada** (achado 19): 82,13% (12%) e 92,48% (7%) com interna de 17% (2022); 86,63% (12%), 97,23% (7%) e 103,59% (4%) com interna de 19% (2024) | Não consta | O (3.637) e T (2.588); colunas deduzidas pela fórmula, a confirmar (C321) |
| MA | Anexo 4.41, 126 itens sem CEST; 41/08 (itens 1 a 124) e 97/10 (1 a 98, 100, 125, 126) | 33,08% e 59,60% | Tabela com interna de 17% (não transcrita). Pela fórmula: fid. 41,09% (12%) e 49,12% (7%); demais 69,22% e 78,83% | Dia 9 | S, RA 25/2012: provavelmente superada |
| PI | Decreto 13.076/2008, Anexo Único (84 itens sem CEST) | 26,50% e 40% | Tabela com interna de 17% (não transcrita). Pela fórmula: fid. 34,1% (12%) e 41,7% (7%); demais 48,4% e 56,9% | Interestadual dia 9; interna dia 15 | S, 2008: superada (MVA hoje é da legislação interna) |
| AP | Decreto 1.517/2008 (Anexo V, 100 itens sem CEST) | 26,50% e 40% | Igual ao PI | Dia 9 | S, 2008: superada; estoque (Decreto 145/2009): 34,10% e 48,40%, 12 parcelas, código 1837 |
| AL | Decreto 99.605/2024: credenciamento de atacadistas de peças de motos; ST geral no Decreto 90.309/2023 (não lido) | Sem MVA: 10,79% sobre a nota de entrada (14% em pneus); FECOEP 1% | Não se aplica | Entrada dia 9; importação dia 15 do mês seguinte ao desembaraço | S; adicional de 5,39% acima de 20% de saídas para uma mesma empresa |
| BA | RICMS art. 289 (texto de 2020, desatualizado) e **Anexo 1 de 2026, item 1.0**: listas de 15 UFs para o 41/08 e para o 97/10 | MVA da legislação interna desde 01/06/2023; valores não transcritos | MVA ajustada com alíquota interna de 20,5%; valores não transcritos | GNRE específica por protocolo (art. 295, § 2º) | O (Anexo 1, 2026); **reler antes da carga** |
| PR | Resolução SEFA 20/2017, art. 5º (produtos do art. 27 do Anexo X, CEST, itens 1.0 a 128.0 e 999.0) | 36,56% (fidelidade) e 71,78% (demais) | Não consta | Não consta | O, mas só até a Resolução 928/2018; regulamento atual não lido |
| MT | Tabela II do Apêndice do Anexo X; base nos arts. 5º e 6º do Anexo X; MVA pela Portaria 195/2019 ou, na falta, pelo convênio ou protocolo | **Fidelidade de 36,56% não implementada**; MVA da Portaria 195/2019 (não lida) | Não lida | Não consta | O em cópia de terceiro (Consulta 18/2024); Anexo X e portaria não lidos |
| DF | Caderno I do Anexo IV, item 28 (lista com CEST; protocolos 54/13, 53/11, 5/11 e 41/08; desde 01/06/2011); item 23 revogado em 2008; Portaria SF 198/2008 (estoque) | 36,56% (fidelidade, com autorização do fisco do DF para máquinas agrícolas) e 71,78% (demais); MT, PR, PI, RS e SP: MVA do destino (28.17) | Fórmula do 28.4; MVA original se interna < interestadual (28.18) | Até o dia 9 do mês seguinte (28.10); estoque: declaração até 31/07/2008, 12 cotas (ato pontual) | O |
| AC | RICMS Título VII, Anexo I, Tabela I, item 2 (lista de 2.1 em diante); art. 36, I (estoque) e art. 93, II (dia 10), conforme minha leitura anterior | 36,56% e 71,78% | Fidelidade: 44,79% (12%), 53,01% (7%) e 53,90% (4%, **não confere**: a fórmula dá 57,95%); demais: 82,13%, 92,48% e 98,69% (interna de 17%) | Dia 10 (art. 93, II) | O |
| AM | Anexo II-A, itens 1 a 4 (desde 01/01/2016); art. 15, §§ 10 a 14 revogados em 27/04/2015 | 36,56% e 71,78% | Não consta | Não lido | O (multivigente) |
| RR | Consulta de 2015 (uso não automotivo fora da ST) | Não lida | Não lida | Não lida | O; regulamento não lido |

## Anexo C. Perguntas ao contador (C308 a C323, documento 188, Parte 20)

| Id | Assunto |
|---|---|
| C308 | Distrito Federal: o cabeçalho do 41/08 diz "Denunciado pelo DF (Despacho 88/08)" e também "adesão do DF por ato do Poder Executivo (Prot. 5/11)"; o caput lista o DF. A ST do protocolo vale hoje no DF e desde quando? |
| C309 | MVA original da legislação interna de AL, BA, MT, PR e PI para as peças: percentual por CEST ou NCM, por perfil do remetente, e vigência |
| C310 | Notas de 2021 a janeiro de 2023 (Anexo Único, revogado em 01/02/2023) e adesões anteriores: precisam ser carregadas? |
| C311 | "Uso especificamente automotivo" e "sujeita à ST nas operações internas do destino" (§ 1º): quem comprova e como tratar item do Anexo II vendido a quem não é do setor automotivo |
| C312 | A alíquota aplicada à base de ST e o tratamento do FCP da ST em cada UF, e qual definição da ALQ intra vale (interna ou carga efetiva; praticada pelo substituto; prevista para a operação substituída) |
| C313 | Autorização prévia do fisco de destino para a MVA de fidelidade (41/08, cláusula 2ª, § 8º; BA, art. 289, § 21): quais UFs exigem, formato e validade |
| C314 | Efeitos do Protocolo 93/26 e do 85/25: a linha de efeitos do caput diz "01.10.24"; confirmar 01/10/2026 e se o 85/25 (§ 2º-A) deixou efeito |
| C315 | Remessa a outro estabelecimento do mesmo titular não varejista: em que UFs a legislação "dispõe de forma diferente" (§ 2º, II) |
| C316 | Operação interna (cláusula 5ª) em cada UF signatária: adotou a ST de autopeças, com que MVA, prazo (PI: dia 15) e código de receita? |
| C317 | Protocolo 97/10 (e o 129/10, revogado pelo 96/26): quais UFs estão em vigor hoje em cada um, o que o 94/26 e o 96/26 mudam e se a lista de itens do 97/10 ainda é a do Anexo Único ou a do Convênio 142 |
| C318 | SP a partir de 01/10/2026: com o Anexo XIV da Portaria CAT 68/19 e a Portaria SRE 16/23 revogados, a ST de autopeças continua por outra portaria? Qual lista, qual IVA-ST e qual prazo valem (art. 313-O e 313-P)? |
| C319 | BA: o Anexo 1 atual (MVA própria de autopeças desde 01/06/2023, Decreto 24.540/2026), a tabela de MVA ajustada do portal da SEFAZ (art. 289, § 16), a autorização do § 21 e o tratamento do remetente do Simples (art. 295, § 3º) |
| C320 | AL: o credenciamento do Decreto 99.605/2024 (10,79% sobre a nota de entrada, FECOEP de 1% e adicional de 5,39%) se aplica a quais empresas; e qual a ST geral de autopeças do Decreto 90.309/2023 (Anexo I)? |
| C321 | PA: confirmar que os percentuais do decreto de 2022 (92,48% e 82,13%) e da lista de 2024 (103,59%, 97,23% e 86,63%) são a MVA ajustada para 4%, 7% e 12% (interna de 17% e de 19%) e qual coluna é qual; existe alguma antecipação na entrada de autopeças no PA? |
| C322 | MG: remessas de UF fora da lista do item 1.1 (arts. 13 e 15 do Anexo VII), a MVA de montadora do art. 71 por combinação de alíquotas e a dispensa por regime especial do art. 73, § 1º; e, nas demais UFs, a ordem dos preços da base (PMPF, preço sugerido, preço praticado) |
| C323 | AC: a tabela do item 2 traz 53,90% para a MVA de 36,56% com interestadual de 4% e interna de 17%; a fórmula dá 57,95%. Qual vale? E MT: a MVA da Portaria 195/2019 por CEST e a vigência da fidelidade (não implementada) |

# Origem: documento 235

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Lista de Autopeças Não Produzidas e Documentos do Setor Automotivo — Documento 235

*Em 18/11/2026 você avisou que ia anexar vários documentos do setor automotivo e depois escreveu "foram todos". Chegaram 70 arquivos: a lista oficial de autopeças não produzidas do MDIC (a de outubro de 2026 e o histórico desde 2020), os formulários dos pleitos, três portarias do Mover para veículos pesados, cinco avisos de consulta pública, um ofício, o plano dos semicondutores e o arquivo do ciclo de condução do VECTO. Este documento fecha a **Q206-10** (a lista que faltava), corrige o que escrevi sobre ela nas D-N549 e D-N550 e propõe o desenho em campos. **Nada foi aplicado ao dicionário**: espera as respostas e o "consolidar" (revisão 51).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| **Assunto** | **Resultado** |
|---|---|
| Lista de autopeças não produzidas (Q206-10) | **Chegou.** O arquivo de outubro de 2026 tem **10.717 ex-tarifários** (Anexo I 9.609; Anexo II 1.108) em **438 NCM**; todos os NCM existem na tabela vigente de 16/11/2026. A carga está pronta: **Carga235** (10.717 linhas de `Cad_Lista_Legal_Item`). |
| Correções ao que eu escrevi | Eram 9.658 ex em 422 NCM (fonte não oficial): o oficial tem 10.717 em 438. O Anexo II **não** é de bens de capital: os arquivos o chamam de "autopeças grafadas na Nomenclatura Comum do Mercosul". A lista oficial **não traz o regime** (isenção ou redução) de cada item. |
| Prazo | **3.713 ex-tarifários (35%) vencem em 31/12/2026**, daqui a 43 dias; 9.586 (89%) vencem até 30/09/2027, nos quatro lotes da Resolução 935/2026. |
| Mudança no desenho | Faltam dois campos em `Cad_Lista_Legal_Item`: o número do Ex e a descrição do item (Q235-2). Sem eles a chave de negócio colide (um NCM chega a ter 693 ex). Contagem prevista: 1.242 entidades e **14.436 campos** (+2). |
| Portarias e avisos do Mover (pesados) | **Nenhum campo novo.** O que existe (`Mov_Mover_Requisito_Ano`) já cobre eficiência de pesados, desempenho estrutural, rotulagem e pegada de carbono. As consultas públicas são minutas; esperam a portaria final (Q235-6). |
| Perguntas para você | **Q235-1 a Q235-6** (seção 1.49 do documento 38). Para o contador, a **C286** foi reescrita (não há pergunta nova). |

## 2. O que chegou

**Grupo A — lista de autopeças não produzidas (MDIC).** Três fotos atuais (julho, agosto e outubro de 2026, todas com NCM, Ex, descrição, resolução e fim da vigência, em dois anexos), uma versão "sem ex excluídos" (aparenta ser uma foto de meados de 2026: o fim de alguns itens é 30/09/2026), e o histórico: lista geral de maio de 2022 a fevereiro de 2024 (nove versões), listas das Resoluções 284 e 285 de maio a novembro de 2022 e as listas de 2020 e 2021 (arquivos chamados "redução, Resolução 23" e "isenção, Resolução 102"; não li essas resoluções). Os arquivos repetidos (versões "_1" e cópias) são idênticos aos originais.

**Grupo B — formulários do processo de pleito.** Ficha técnica dos Anexos I e II, comprovante de capacidade de produção nacional, manifestação de produção nacional equivalente, pleitos de alteração e de revogação, prorrogação de vigência e os dois catálogos em Word. São modelos para a empresa pedir inclusão, alteração, revogação ou prorrogação de um Ex. A planilha de pontuação da prorrogação tem 14 perguntas (eficiência energética, segurança, conectividade, novos materiais, inovação, escala, complexidade, patentes e outras) e parte dela com erro `#REF!`.

**Grupo C — Mover e veículos pesados.** Portaria GM/MDIC 176/2025 (cronograma do programa de eficiência energética de pesados), 167/2026 (implementos do Grupo 01 e procedimentos de ensaio), 294/2026 (ciclo de condução do Grupo 01, DOU de 09/10/2026, com o arquivo `.vdri` de velocidade e gradiente e os hashes SHA-256 e SHA-512), avisos de consulta pública 3, 5, 6, 7 e 8/2026, o Ofício SEI 3219/2024 do MDIC à AEA e o plano de ação dos semicondutores (dezembro de 2021, só contexto).

## 3. A lista de outubro de 2026

| **Medida** | **Anexo I** | **Anexo II** | **Total** |
|---|---|---|---|
| Linhas (ex-tarifários) | 9.609 | 1.108 | **10.717** |
| NCM distintos | 401 | 112 | **438** (75 estão nos dois anexos) |
| NCM fora da tabela vigente de 16/11/2026 | 0 | 0 | **0** |
| Chave (NCM + Ex) repetida dentro do anexo | 0 | 0 | 0 (1 par aparece nos dois anexos) |
| Resoluções distintas | 36 | 27 | **37 atos** (resolução e data do DOU) |
| Sem fim de vigência | 6 | 0 | 6 |

**Datas de fim.** 31/12/2026: 3.713 (Anexo I 3.353; II 360). 31/03/2027: 1.338. 30/06/2027: 1.580. 30/09/2027: 2.955 (esses quatro são os lotes que as fontes secundárias atribuíam à Resolução 935/2026: 9.586 linhas). Depois: 30/11/2027 a 30/09/2028, 1.125 linhas (resoluções mais novas, entre elas a 974, DOU de 07/10/2026). Dos 3.713 que vencem em 31/12/2026, 2.702 vêm da Resolução 284/2021 e 817 da 545 (republicada em 18/12/2023).

**Os seis sem fim:** `3917.22.90 ex 1` (Res. 898/2026), `8511.40.00 ex 7 e 8`, `8536.50.90 ex 71 e 98` e `8536.90.40 ex 40`. A carga os leva com 31/12/9999 e um aviso (Q235-3).

**Como a lista muda.** De julho para agosto entraram 11 (Res. 946) e saíram 78; de agosto para outubro entraram 190 (Res. 974, DOU de 07/10/2026) e saíram 29; nenhum item mudou de resolução ou de data. Ou seja, o MDIC publica a lista nova por foto e o ERP precisa comparar a foto nova com a vigente (chave: anexo, NCM e Ex).

**O texto.** Descrições de até 1.706 caracteres; 4.175 têm ponto e vírgula, aspas ou quebra de linha (a carga troca a quebra por espaço e usa aspas, como as outras).

**Datas do DOU.** 10.706 linhas trazem "DOU dd/mm/aaaa" na resolução; as 11 da Res. 946 estão sem espaço ("DOU06/08/2026") e a carga corrige. As 1.201 republicações (545: 839; 665: 253; 589: 109) trazem a primeira data.

## 4. Correções ao que escrevi (D-N549, D-N550 e C286)

1. **Quantidade.** 10.717 ex-tarifários em 438 NCM (eu tinha 9.658 em 422, de um buscador não oficial).
2. **Anexo II.** Os títulos dos arquivos são "Anexo I: lista de autopeças destinadas à produção" e "Anexo II: lista de autopeças grafadas na Nomenclatura Comum do Mercosul". Eu tinha escrito "bens de capital, informática e telecomunicações" (era o outro regime, o de BIT e BK). Corrijo na carga e no doc 188.
3. **284 e 285.** Em novembro de 2022 a lista geral era a soma das duas listas (6.514 = 5.291 da 284 + 1.226 da 285 − 3 em comum). Na lista de 2026 **a 285 não aparece mais pelo nome**: 824 dos seus ex estão lá, 820 deles sob a Resolução 545 (republicada em 18/12/2023). Não li a 545; **o arquivo não diz se o item é de isenção ou de redução**.
4. **Vencimento.** A lista confirma os quatro lotes de 31/12/2026, 31/03/2027, 30/06/2027 e 30/09/2027 (89% dos itens). Os demais têm resoluções novas e datas de 2027 e 2028.
5. **Fonte.** A lista oficial e atual existe (planilha do MDIC por foto, com data), o que responde a letra (d) da C286.

## 5. Desenho proposto (nada aplicado)

**5.1 Onde entra.** Em `Cad_Lista_Legal_Item`, sem entidade nova. Cada ex-tarifário é uma linha com vigência própria, `ID_Tipo_Lista` = `autopecas_nao_produzidas` (Q235-1), `Codigo_Anexo` = "Anexo I" ou "Anexo II", `ID_Classificacao_Mercadoria` = NCM, `Fundamento_Legal` = resolução e data do DOU, `Situacao_Dado` = provisório até o contador validar, `Eh_Excecao` falso, `Condicao_Comprador` qualquer.

**5.2 Dois campos novos (Q235-2).** `Numero_Ex` (código até 10, opcional, entra na chave de negócio) e `Descricao_Item` (texto, opcional). Hoje a chave é tipo da lista, anexo, NCM (ou NBS ou registro da Anvisa) e restrição; sem o número do Ex, as 693 linhas do NCM 8708.29.99 se chocam. Alternativa sem campo novo: pôr o número em `Grupo_Item` e a descrição em `Restricao_Tecnica`, com o inconveniente de misturar o sentido desses campos (o `Restricao_Tecnica` é potência, capacidade e "exceto"; a chave já o usa).

**5.3 Vigência (Q235-3).** `Vigencia_Inicio` = data do DOU da resolução (leitura minha: a resolução pode fixar outra data de início); `Vigencia_Fim` = "Fim da Vigência" da lista; os seis sem fim ficam com 31/12/9999 e aviso. Sem prorrogação automática: a prorrogação vem por resolução e vira versão nova da linha. O Motor avisa 90 dias antes do fim (proposta do doc 206) e, **no dia 01/01/2027, trata como sem benefício** a linha que não foi prorrogada.

**5.4 Atualização por foto.** A foto nova é comparada com a vigente pela chave (anexo, NCM, Ex): o que entrou vira linha; o que mudou de fim ou de resolução vira versão nova; o que saiu fecha na véspera da data do arquivo, ou na data da resolução quando ela vier (Q235-3). A carga é manual, por usuário com permissão, como as outras listas.

**5.5 Habilitação e regime.** Como o arquivo não traz o regime, **a habilitação decide** (tipo `autopecas_nao_produzidas` em `Cad_Habilitacao_Regime_Especial`, como no doc 206), e não cada linha da lista. Isso substitui os dois instrumentos `autopecas_isencao` e `autopecas_reducao` da D-N550, que eu só poderia carregar se soubesse a origem de cada item (a C286 continua com o contador).

**5.6 Histórico.** A carga leva só a lista vigente (foto de outubro de 2026). Os arquivos de 2020 a 2024 ficam guardados para consulta; se a Mlegate precisar das datas antigas (importação passada), peço depois (Q235-4).

**5.7 Contagem se tudo for aprovado.** 1.242 entidades, 14.436 campos (+2), 3.701 referências, 374 domínios; DDL com 1.508 tabelas e 12.177 comentários (a conferir na consolidação).

## 6. Formulários, portarias e avisos do Mover

**6.1 Formulários dos pleitos.** São o roteiro do processo (identificação da empresa, ficha técnica de uma autopeça, comprovação da capacidade nacional, pontuação). O ERP não precisa dos campos para emitir nota ou apurar tributo. **Proposta (Q235-5): não guardar os pleitos no ERP**; se a Mlegate for pedir inclusão ou prorrogação de Ex, o controle fica fora do sistema.

**6.2 Portaria 176/2025 (pesados).** Define o Grupo 01 (caminhão-trator 6x2 e 6x4 acima de 12 t) e o cronograma: primeiro ciclo 2025-2026 (normativos de ensaio e implementos até 31/03/2026; rotas até 30/06/2026; adaptação do VECTO até 31/12/2026); segundo ciclo 2027-2028 (validação da ferramenta até 01/06/2027; resultados de 01/10/2027 a 30/09/2028, relatório de 01/10 a 01/11/2028; linha de base até 31/12/2028); terceiro ciclo 2029-2030 (metas até 30/04/2029; relatório anual até 01/11; etiquetagem pública a partir de 01/01/2030; verificação das metas a partir de 01/10/2033). O prazo corre mais devagar se o VECTO atrasar (art. 3º, § 3º). Cada grupo seguinte tem dois anos de diferença.

**6.3 Portarias 167/2026 e 294/2026.** A 167 (DOU de 19/06/2026) fixa os implementos "Furgão" e "RB" e remete os ensaios ao Regulamento (UE) 2017/2400 e ao 2025/258; a 294 (DOU de 09/10/2026) fixa o ciclo de condução do Grupo 01 pelo arquivo `Ciclo_Conducao_VECTO_BR_Grupo01.vdri` (valendo só o arquivo com os hashes do § 2º) e muda o art. 3º da 167 (a remissão aos apêndices 8, 9 e 10 passa do Anexo IX para o Anexo VI do regulamento europeu). São normas técnicas de ensaio do **fabricante**; o ERP guarda só o resultado em `Mov_Mover_Requisito_Ano` (tipo `relatorio_eficiencia_pesados`).

**6.4 Avisos de consulta pública (minutas, sem força de norma).** Aviso 3/2026 (DOU de 25/09/2026): rotulagem veicular de conteúdo e origem de componentes e a **Etiqueta Nacional de Origem de Componentes (ENOC)**; aviso 5: metas de desempenho estrutural e de tecnologias assistivas à direção (Índice de Tecnologias Embarcadas, **InTec**) para M2, M3, N2 e N3, com **créditos e débitos** compensáveis; aviso 6: inventário de carbono, pegada de carbono e informações de desmontagem; avisos 7 e 8: pegada de carbono parcial de veículos leves e pesados. Todos pedem manifestação em 15 dias por e-mail ao MDIC. **Proposta (Q235-6): esperar a publicação das portarias** antes de qualquer campo; os conceitos de crédito e débito do InTec e a ENOC só entram quando o texto final disser o que o importador ou o fabricante deve registrar.

**6.5 Ofício 3219/2024 e plano dos semicondutores.** O ofício (14/05/2024) pede apoio da AEA para a metodologia de pegada de carbono e o manual de auditoria do Mover; o plano (dezembro de 2021) é de contexto (Programa Padis e demanda automotiva). Nenhum dos dois muda o dicionário.

## 7. Perguntas para você (documento 38, seção 1.49)

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q235-1 | Um só tipo de lista, `autopecas_nao_produzidas`, e o regime (isenção ou redução) vem da habilitação, já que a lista oficial não diz o regime de cada item? | **Sim** |
| Q235-2 | Acrescentar `Numero_Ex` e `Descricao_Item` a `Cad_Lista_Legal_Item` (14.436 campos)? | **Sim** |
| Q235-3 | Início = data do DOU da resolução; fim = "Fim da Vigência"; os 6 sem fim com 31/12/9999 e aviso; sem prorrogação automática; sem benefício a partir de 01/01/2027 para o Ex que não foi prorrogado? | **Sim** |
| Q235-4 | Carregar só a lista vigente de outubro de 2026 (o histórico de 2020 a 2024 fica de consulta)? | **Sim** |
| Q235-5 | Não guardar no ERP os formulários e os pleitos de Ex-tarifário? | **Sim** |
| Q235-6 | Esperar a portaria final antes de desenhar ENOC, InTec, pegada de carbono e desmontagem (consultas 3, 5, 6, 7 e 8/2026)? | **Sim** |

## 8. O que fica aberto

- **Você:** Q235-1 a Q235-6; **depois da aprovação, "consolidar"** (revisão 51: os 2 campos e a Carga235); enviar uma lista nova quando o MDIC publicar a próxima resolução (a 951/2026 permite prorrogar até dois anos, e 3.713 Ex vencem em 31/12/2026). A Q206-10 está **atendida** (a lista chegou).
- **Contador:** C286 reescrita (regime de cada item depois da Resolução 545/2023; alíquota de 0% e contrapartida; fonte já resolvida). Nenhuma pergunta nova.
- **Eu:** conferir o texto da Resolução 545/2023 e da 974/2026 se você enviar; recalcular a carga se a lista mudar.

## 9. Respostas de 18/11/2026 e ajuste (revisão 2 do documento)

**Respostas.** "Q235-1 a Q235-6 - Sim para todos". Ficam aprovados o tipo único, os campos `Numero_Ex` e `Descricao_Item`, a vigência pela data do DOU, só a lista vigente, os pleitos fora do ERP e a espera das portarias finais. Nada aplicado: falta o "consolidar".

**Princípio que você pediu para lembrar (D-N608).** As peças **produzidas ou compradas** ficam todas agrupadas no **cadastro de produtos** (`Cad_Produto_Servico`); só entram **atributos** para os casos específicos, como as autopeças. Conferi o desenho com esse princípio:

1. **A carga não cria produto.** Cada linha da Carga235 é uma linha da **lista legal** (a descrição do Ex, como o MDIC publica), não um produto da Mlegate. O produto continua um só, no `Cad_Produto_Servico`, produzido ou comprado.
2. **Falta o elo.** Hoje o produto se liga ao Ex da Tipi por `Cad_Produto_Servico_Dados_Produto.ID_Ex_Tipi`, mas não há campo que diga em qual Ex-tarifário de autopeças ele se enquadra, e o item da importação (`Mov_Autopecas_Importacao_Item`) guarda a habilitação, mas não o Ex usado. Um NCM chega a ter 693 ex; sem o elo o Motor só poderia sugerir e o usuário escolheria de novo a cada importação.
3. **Estruturas que já seguem o princípio** (atributo ligado ao produto, sem lista paralela): `Cad_Is_Produto_Ficha` (ficha do Imposto Seletivo por produto) e `Cad_Habilitacao_Automotiva_Produto` (aponta para o produto do cadastro). `Cad_Produto_Catalogo` é o catálogo do Portal Único (externo, com a versão do governo) e se liga ao produto do ERP por `Mov_Duimp_Item.ID_Produto`; não é uma segunda lista de produtos.

**Proposta nova (Q235-7).** Dois campos, os dois opcionais e referências a `Cad_Lista_Legal_Item` (do tipo `autopecas_nao_produzidas`):

| **Entidade** | **Campo** | **Regra** |
|---|---|---|
| `Cad_Produto_Servico_Dados_Produto` | `ID_Lista_Legal_Item_Ex` | O Ex-tarifário de autopeça não produzida em que o produto se enquadra, como o `ID_Ex_Tipi` faz com a Tipi. Preenchido só nos produtos de que isso interessa. O NCM do produto tem que ser o do item da lista; senão o Motor avisa. Vazio: o Motor lista os Ex vigentes do NCM e o usuário escolhe na importação. |
| `Mov_Autopecas_Importacao_Item` | `ID_Lista_Legal_Item` | O Ex usado na importação (vem do produto, quando preenchido). Exigido na importação com benefício. O Motor confere a vigência na data do desembaraço e avisa se o Ex venceu (31/12/2026 para 3.713 deles). |

Contagem se tudo for aprovado (Q235-2 e Q235-7): 1.242 entidades e **14.438 campos** (+4).

# Origem: documento 238

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência das cargas das listas legais contra a chave nova e a fonte da Res. 553 — Documento 238

*Você respondeu "1 e 2" ao "próximo passo": (1) conferir as cargas das outras listas legais contra a chave nova de `Cad_Lista_Legal_Item` (D-N616) e (2) procurar na internet o Anexo Único atual da Res. Gecex 553/2024. **Nada foi aplicado ao dicionário** (você ainda não escreveu "consolidar"); a Carga238 é só proposta. Achei **um problema**: a Carga26 (listas da LC 214 e do IS) repete a chave em 49 casos, só no SQL Server.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| **Lista (carga)** | **Linhas** | **Chaves repetidas** | **Situação** |
|---|---|---|---|
| LC 214 e Imposto Seletivo (Carga26, `03-lista-legal`) | 708 | **49 chaves, 151 linhas** | **Problema** (seção 2); proposta de correção na Carga238 (Q238-1) |
| Lista da Lei 10.485 (Carga35) | 66 | 0 | Limpa |
| Mover, anexo I (Carga40) | 80 | 0 depois dos 46 ajustes da Carga51 | Limpa (antes dos ajustes, o número do Ex ficava em `Restricao_Tecnica` e não na chave) |
| Pneus de autopeças (Carga40) | 2 | 0 | Limpa |
| Autopeças não produzidas e Res. 553 (Carga51) | 11.456 + 7.128 | 0 | Limpa (a de 553 é a lista original de 2024, provisória) |
| Decreto 12.955 (Repetro, GNL, Reporto, arts. 196 e 197), IPI, ZFM e medicamentos do art. 146 | — | — | **Não conferi:** não há carga dessas listas no meu ambiente (seção 4) |

A chave usada na conferência é a da revisão 51: (tipo da lista, anexo, NCM, NBS, registro na Anvisa, `Numero_Ex`), com o código sem pontos e o vazio valendo como valor igual (regra do SQL Server). No PostgreSQL o nulo vale como valor diferente e a chave única nunca recusa essas linhas; por isso o problema só aparece quando o banco inicial, o SQL Server, receber a Carga26.

## 2. O problema da Carga26 (LC 214 e Imposto Seletivo)

A Carga26 trouxe **uma linha por item do anexo**. Quando o mesmo NCM (ou NBS) aparece em **dois ou mais itens do mesmo anexo**, as linhas diferem só no texto de `Fundamento_Legal` ("LC 214, Anexo IV, item 2", "…item 29" e assim por diante). Como `Fundamento_Legal` não faz parte da chave, no SQL Server a segunda linha seria recusada. Conferi por programa que, dentro de cada grupo repetido, **todas as outras colunas são iguais** (vigência, restrição técnica, exceção, situação do dado e marca de revisão); só muda o item do anexo.

| **Anexo (tipo da lista)** | **Chaves repetidas** | **Linhas envolvidas** |
|---|---|---|
| Anexo I | 1 | 2 |
| Anexo II | 1 | 2 |
| Anexo III | 1 | 10 |
| Anexo IV | 16 | 52 |
| Anexo V | 2 | 11 |
| Anexo VI | 8 | 30 |
| Anexo IX | 15 | 31 |
| Anexo XI | 4 | 10 |
| Anexo XII | 1 | 3 |
| **Total** | **49** | **151** |

Das 49 chaves, 44 são de NCM e 5 de NBS. O caso mais extremo é uma chave do Anexo III que aparece em 10 itens (18 a 26 e 28). Os números decimais de item (por exemplo, 1.1 a 1.7 do Anexo V e 2.22, 2.23 e 2.26 do Anexo XI) foram tratados como itens distintos.

**Correção proposta (Q238-1):** reunir as linhas repetidas **numa só linha por chave**, escrevendo no `Fundamento_Legal` todos os itens ("LC 214, Anexo IV, itens 2, 29, 30, 31, 32, 68, 72, 92 e 105, versão LC 227/2026"). Isso leva a Carga26 de **708 para 606 linhas** (708 − 151 + 49) e não muda o dicionário, só a carga. A Carga238 traz os dois arquivos: as 151 linhas que repetem a chave (com o número da linha no arquivo original e o item) e a carga de 606 linhas pronta para substituir a do `03-lista-legal` da Carga26.

**Alternativa (não recomendada):** acrescentar à chave um campo `Numero_Item_Anexo` (campo novo, mudança no dicionário e no T-SQL). Mantém uma linha por item, mas aumenta a chave de seis para sete colunas e não traz informação que o motor use: a alíquota e o tratamento dependem do NCM e do anexo, não do número do item. Só valeria a pena se o Motor precisasse citar o item exato na tela (hoje o `Fundamento_Legal` já cita todos).

## 3. O que não muda

- A identidade de `Cad_Lista_Legal_Item` continua a da D-N614 e D-N616 (seis colunas, as quatro últimas opcionais).
- As Cargas 35, 40 e 51 ficam como estão.
- Nenhuma tabela, campo, chave estrangeira ou índice do dicionário muda: a revisão 51 segue com 1.242 entidades, 14.438 campos e 1.508 tabelas.

## 4. O que não consegui conferir

Não há, no meu ambiente, carga das listas do **Decreto 12.955** (Repetro, GNL, Reporto, arts. 196 e 197), do **IPI**, da **Zona Franca de Manaus** e dos **medicamentos do art. 146**; por isso essas cinco listas **continuam com a equipe**: ao carregar, aplicar a mesma chave (tipo, anexo, NCM, NBS, Anvisa, Ex) e, se houver repetição, usar a regra da Q238-1 (uma linha por chave, itens no `Fundamento_Legal`). A conferência da chave também não substitui a execução do T-SQL num SQL Server, que continua pendente.

## 5. Res. Gecex 553/2024: o Anexo Único atual

Procurei a lista vigente (item 2 do seu pedido). Resultado:

- **Fonte oficial:** a página do MDIC sobre o regime de ex-tarifários e a lista "sem similar nacional" (Lessin), atualizada em **16/10/2026**, oferece o arquivo **"Lista Vigente"** em Excel (`lessin_16_10_2026.xlsx`). O endereço do arquivo veio de um resumo de modelo que **não consegui confirmar**; peço que você o confirme na página.
- **Por que não carreguei:** minhas ferramentas de leitura da internet devolveram o xlsx como binário ilegível, e a regra do projeto é não tentar outro caminho depois de uma falha. Também falharam, por erro do servidor, as páginas que reproduziam a Res. 813 (Okai) e um blog (Econet).
- **Cadeia de alterações da Res. 553 que encontrei:** a **575/2024** (revogada pela **645/2024**), a **645/2024**, a **708/2025**, a **785/2025** (revogada pela **822/2025**), a **813/2025** (altera condições) e a **822/2025** (vigência 01/12/2025). O Anexo pode ter mudado em 645, 708, 822 e, talvez, 813.
- **Consequência:** a Carga51/02 (7.128 linhas) continua sendo a **lista original de 2024**, provisória, como já estava.

**O que peço:** baixar o "Lista Vigente" na página do MDIC e me enviar o arquivo (ou, se preferir, os textos das Res. 645, 708, 822 e 813). Com o arquivo, comparo com a Carga51/02 e entrego a diferença (linhas novas, retiradas e com condição nova) para a sua aprovação.

## 6. Pergunta para você

| Id | Pergunta | Recomendação |
|---|---|---|
| Q238-1 | Reunir as **151 linhas** da Carga26 que repetem a chave (LC 214 e IS) em **49 linhas**, escrevendo todos os itens no `Fundamento_Legal`, e trocar a carga de 708 por 606 linhas? (sem mudança no dicionário; a alternativa é um campo novo `Numero_Item_Anexo`) | **Sim** |

## 7. Arquivos

A **Carga238-20261118** (zip) traz, em CSV UTF-8 com BOM, vírgula e CRLF (mesmo formato da Carga26):

| **Arquivo** | **Conteúdo** |
|---|---|
| `01-colisoes/Carga26_LC214_chaves_repetidas_49.csv` | 151 linhas: linha no arquivo original, tipo, anexo, NCM, NBS, item do anexo, `Fundamento_Legal` e tamanho do grupo |
| `02-proposta/Cad_Lista_Legal_Item_lc214_e_is_sem_repeticao_606.csv` | A carga da LC 214 e do IS com uma linha por chave (606 linhas) |
| `LEIA-ME.txt` | Descrição dos arquivos |

**Nada disso foi carregado nem aplicado.** Quando você escrever "consolidar", a Q238-1 entra com a sua resposta.

# Origem: documento 239

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Anexos do Decreto 12.955/2026 e Anexo Único da Res. Gecex 553/2024 na versão da Res. 822 — Documento 239

*Você respondeu "Q238-1 (recomendo Sim) - Seguir com a recomendação" e enviou o Decreto 12.955/2026 (Diário Oficial de 30/04/2026), as Res. Gecex 822, 785, 708, 813 e 645, as páginas do MDIC (Lessin e ACE-14), a apresentação sobre a ZFM, a página da PGFN e as NT 2026.007, 2026.008 e 2025.002. **Nada foi aplicado ao dicionário** (você ainda não escreveu "consolidar"): este documento registra a decisão, entrega a Carga239 e traz três perguntas novas.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| **Assunto** | **Resultado** |
|---|---|
| Q238-1 (uma linha por chave em `Cad_Lista_Legal_Item`) | **Aprovada** (D-N618). Aplicada na Carga239; a Carga26 (LC 214 e IS) passa de 708 para 606 linhas na hora da consolidação (Carga238, já entregue) |
| Anexo Único da Res. 553/2024 | Obtive a **versão atual**: a Res. Gecex 822/2025 (DOU de 02/12/2025, **em vigor em 01/02/2026**) tem 7.189 NCM. Em relação à lista original de 2024: **+60 e −27** NCM. A Carga239/03 tem **7.188 linhas** e substitui a Carga51/02 (7.128) |
| Listas do Decreto 12.955 (Repetro, GNL, Reporto, arts. 196 e 197) | Eram as listas que a equipe não tinha. **738 itens viraram 373 chaves e 369 linhas** de carga (Carga239/01) |
| Depreciação (Anexo I do decreto, art. 48, § 1º) | **208 linhas** (Carga239/02); a chave atual do dicionário não comporta o NCM 3926.90 (duas taxas) nem as linhas sem NCM: **Q239-2** |
| NCM que não existem mais na tabela de 16/11/2026 | 14 no decreto, 2 na lista da 822 e 28 na lista original de 2024 ficam fora: **Q239-3** |
| ACE-14, ZFM, NT, PGFN | Sem efeito no dicionário (seção 6) |

## 2. Decisão: Q238-1 aprovada (D-N618)

Fica a regra: **uma linha por chave** (tipo da lista, anexo, NCM, NBS, registro na Anvisa, `Numero_Ex`); quando vários itens do mesmo anexo têm a mesma chave, todos os itens vão no `Fundamento_Legal` ("itens 2, 29 e 30"), as descrições em `Descricao_Item` e as restrições em `Restricao_Tecnica`. A Carga239 já usa a regra: os 738 itens do decreto reduziram-se a 373 chaves (111 chaves repetidas, 476 itens reunidos; arquivo de conferência `Decreto_12955_chaves_repetidas_111.csv`). **Não há mudança de dicionário** por causa da Q238-1.

## 3. Res. Gecex 553/2024: o Anexo Único atual

**Cadeia de alterações do Anexo Único** (cada ato foi lido no Diário Oficial):

| Ato | Publicação | Vigor | NCM no Anexo | Entraram | Saíram |
|---|---|---|---|---|---|
| Res. Gecex 553/2024 (original) | 14/02/2024 | 14/02/2024 | 7.156 | — | — |
| Res. Gecex 645/2024 | 20/09/2024 | 01/10/2024 | 7.129 | 51 | 78 |
| Res. Gecex 785/2025 | 01/09/2025 | 01/10/2025 | 7.185 | 56 | 0 |
| **Res. Gecex 822/2025** | 02/12/2025 | **01/02/2026** | **7.189** | 5 | 1 |

A 575/2024 foi revogada pela 645; a 785 pela 822. As Res. **708/2025** (14/03/2025) e **813/2025** (30/10/2025, em vigor na publicação) **não mexem no Anexo**: só ampliam as condições do art. 1º (Anexo X da Res. 272, que traz a Lista de Exceções Temporárias do ACE-14, no inciso I, alínea a, e no III; Res. 322 e 323, Anexo I, 780 e 781, nas alíneas e a h do inciso I).

**Correções ao que eu tinha escrito antes** (documentos 236, 237 e 238 e Carga51):

1. A Res. 822 **não** valia desde 01/12/2025: foi publicada em 02/12/2025 e vale desde **01/02/2026**.
2. O art. 1º **não** exige "I a III" juntos: os incisos I, II e III são **alternativas**; o NCM precisa estar no Anexo Único **e** o bem precisa cumprir um deles (I: Imposto de Importação de até 2% por um dos atos listados; II: inexistência de similar nacional atestada e constante da relação do Portal Único; III: alíquota de até 2% pelos Anexos V, VI e X da Res. 272 em elevação gradual).
3. A lista de 2024 (Carga51/02) estava **desatualizada** em 87 NCM.

**Carga239/03** (`Cad_Lista_Legal_Item`, tipo `sem_similar_nacional_senado13`, anexo "Anexo Único"): 7.187 NCM da 822 que existem na tabela de 16/11/2026, mais o **7502.10.10** do art. 3º (enquanto durar a decisão judicial; ele não está no Anexo da 822). Início 01/02/2026 (Q239-1), sem fim, provisório. Dois NCM da 822 (8412.90.20 e 8504.50.00) não existem na tabela e ficam fora (Q239-3). A Carga51/02 sai da consolidação e é trocada por esta.

**O que continua faltando:** a **lista consolidada do art. 2º** (MDIC, "Lista Vigente" de 16/10/2026, em Excel), que traz os itens do inciso I com Ex e é a que o desembaraço usa. Minhas ferramentas não leem esse arquivo. Peço que você o baixe e envie (seção 0 do documento 38). **Sem ele, a lista do dicionário diz só se o NCM pode ser "sem similar"; não diz se o bem concreto cumpre o art. 1º** (o Motor sugere e o usuário confirma, como nas outras listas).

## 4. Decreto 12.955/2026: os anexos viraram carga

O Decreto foi publicado e entrou em vigor em 30/04/2026 (art. 619; algumas exceções em 2027). Li os Anexos I a V no Diário Oficial (páginas 214 a 251) e converti as tabelas:

| Anexo | Dispositivo | Tipo da lista | Itens | Linhas da carga |
|---|---|---|---|---|
| Anexo I | art. 48, § 1º (depreciação) | — (tabela própria, seção 5) | 258 linhas | 208 |
| Anexo II, Tabelas I, III e IV | art. 164 (Repetro) | `repetro` | 256 | 109 |
| Anexo II, Tabela II | art. 164 (GNL) | `gnl` | 325 | 107 |
| Anexo III | art. 186, § 5º (Reporto) | `reporto` | 59 | 55 |
| Anexo IV | art. 196 | `bem_capital_art196` | 17 | 17 |
| Anexo V, Tabelas I e II | art. 197 | `bem_capital_art197` | 81 | 81 |
| **Listas (sem depreciação)** | | | **738** | **369** |

Os cinco valores do domínio `tipo_lista_legal` já existem (D-N269). Os itens vão com a posição de 4 dígitos como o decreto publicou (o NCM "em qualquer nível" já é regra da D-N269). Início 30/04/2026 (Q236-1: entrada em vigor quando o texto fixa), provisório.

**Achado para a equipe:** os arts. 196 e 197 do decreto citam "Tabela I, II e III do Anexo IV"; o Diário Oficial traz os **Anexos IV e V** (o V com duas tabelas). Usei os rótulos do Diário Oficial. Quem ler o artigo deve conferir.

## 5. Depreciação (Anexo I): a chave não comporta duas linhas

O Anexo I do decreto tem **258 linhas**: 38 cabeçalhos de grupo (sem taxa), 2 linhas sem NCM ("instalações" e "edificações"), 10 com NCM que não existe mais na tabela e **208 carregáveis** (taxas 10% por 10 anos: 144; 20% por 5: 41; 25% por 4: 8; 5% por 20: 6; 50% por 2: 4; 4% por 25: 4; 33,3% por 3: 1; a do item 214 não traz a taxa e calculei 100 ÷ prazo).

**Problema (Q239-2):** `Cad_Taxa_Depreciacao_Cbs` tem como chave de negócio **NCM mais `Vigencia_Inicio`** e `ID_Classificacao_Mercadoria` obrigatório. O NCM **3926.90 aparece em dois itens com taxas diferentes** (item 15, correias: 50%; item 16, artigos de laboratório e farmácia: 20%): na chave atual a segunda linha seria recusada. E as duas linhas sem NCM (instalações, edificações) não cabem. A solução é a mesma da Q238-1, na outra tabela.

## 6. O que não muda o dicionário

- **NT 2026.007, 2026.008 e 2025.002**: são versões **anteriores** às que o dicionário já usa (revisões 49 a 51); nada novo.
- **Página da PGFN** (cidadania tributária): sem conteúdo de CBS/IBS que o dicionário use.
- **ACE-14** (página do MDIC): confirma que a Lista de Exceções Temporárias é o **Anexo X da Res. 272/2021** (veículos, ônibus, caminhões, tratores rodoviários, chassis, reboques, carrocerias e cabinas, fora dos BK), instituída pela Res. 708. **A lista em si fica em outro link, que não veio.** Ela só interessa à condição do art. 1º, I, a (Q236-4: ACE-14 sem desenho).
- **Apresentação da ZFM** (CBS e IPI, Decreto 12.955, arts. 443 a 550): resumo didático de importação com suspensão (art. 443/528), internamento com alíquota zero (445/529), bens intermediários (448/530), crédito presumido de 6% e 2% (450/531), operações internas (451/532) e as ALC (461 a 467, 536 a 539). **Não traz lista de NCM**; as regras seguem no documento 158 (Q158-E1 a E4).

## 7. Perguntas novas

| Id | Pergunta | Recomendação |
|---|---|---|
| Q239-1 | A lista da Res. 822 entra com `Vigencia_Inicio` = **01/02/2026** (entrada em vigor da 822) e **sem registrar as versões 2024 a 2025** (só a lista vigente, Q235-4)? A alternativa é 02/12/2025 (data do Diário Oficial) | **Sim** (01/02/2026) |
| Q239-2 | Em `Cad_Taxa_Depreciacao_Cbs`, acrescentar o campo **`Numero_Item_Anexo`** (inteiro) à chave de negócio e tornar `ID_Classificacao_Mercadoria` **opcional**, para guardar o 3926.90 duas vezes e as linhas "instalações" e "edificações" (14.438 → 14.439 campos; a revisão 52 teria 1.242 entidades e 1.508 tabelas) | **Sim** |
| Q239-3 | Os NCM de listas oficiais que **não existem mais** na tabela de 16/11/2026 (Reporto 4, depreciação 10, Res. 553 original 28 e Res. 822 2) ficam **fora da carga** e são listados para a equipe e o contador (a chave estrangeira falharia); ou se mapeia cada um pelo NCM sucessor (Res. Gecex 926/2026)? | **Ficam fora** e listados; o mapeamento exige o texto da correlação |

## 8. Arquivos

A **Carga239** (zip, 9 arquivos, com LEIA-ME): 01-decreto-12955 (369), 02-depreciacao (208, depende da Q239-2), 03-sem-similar-553-res822 (7.188) e 04-conferencia (5 arquivos, não carregar).

## 9. Pendências com você

- **Lista Vigente** da Res. 553 (xlsx do MDIC; seção 0 do documento 38).
- **Lista do Anexo X da Res. 272** (ACE-14): só se quiser o inciso I, a, na lista.
- Q239-1, Q239-2 e Q239-3 (seção 1.50 do documento 38).
- Para a equipe: os 14 NCM fora da tabela (arquivo de conferência) e o rótulo dos arts. 196 e 197.

