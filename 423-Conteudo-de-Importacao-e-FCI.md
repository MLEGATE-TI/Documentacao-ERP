# Conteúdo de Importação e FCI — Documento 423

*Mlegate · ERP · 31/12/2026 · versão 3 (**aplicada na revisão 118**; documento 424). É a função F1 do documento 421. Decisões D-N1058, D-N1060 e D-N1061.*

# 1. Resposta

A fábrica que usa insumo importado precisa saber **quanto do produto é importado**. Esse número decide a alíquota na venda para outro Estado e obriga a entregar a **Ficha de Conteúdo de Importação (FCI)**.

Até a revisão 117, o ERP só guardava o número da ficha na nota. **Ninguém calculava, ninguém enviava e ninguém avisava.** Agora ele faz a conta todo mês, monta o arquivo, guarda o número que a Fazenda devolve e coloca esse número na nota.

| **Conteúdo de importação** | **Origem na nota** | **ICMS para outro Estado** | **Tem ficha?** |
|----------------------|------------|----------------------|------------|
| Zero | 0 | 7% ou 12% | Não |
| Até 40% | 5 | 7% ou 12% | **Sim** |
| De 40% a 70% | 3 | **4%** | Sim |
| Acima de 70% | 8 | **4%** | Sim |

**Atenção à segunda linha:** o produto com pouco importado também precisa de ficha, mesmo sem mudar a alíquota. Minas Gerais respondeu isso numa consulta de 2014.

# 2. A conta

**Conteúdo = parte importada ÷ valor da venda**, por unidade, sem ICMS e sem IPI.

| **Insumo** | **Quanto conta como importado** |
|--------------------------------------------------|------------------------------|
| Importado por nós | Tudo, pelo **valor aduaneiro** |
| Importado comprado no Brasil, ou nacional acima de 70% | Tudo, pelo valor da nota |
| Nacional com conteúdo de 40% a 70% | **Metade** |
| Nacional até 40% | Nada |
| Sem similar nacional (lista da Gecex) e processo produtivo básico | Nada |

A ficha de março usa as médias de **janeiro**: é o penúltimo período. Faltou compra ou venda naquele mês, vale o último mês anterior que teve. Produto novo usa o preço de venda.

**Exemplo inventado.** Uma bomba é vendida a R$ 1.000, sem impostos. Leva um motor importado, uma placa de R$ 200 com origem 3 e uma carcaça nacional.

| | **Motor a R$ 280** | **Motor a R$ 310** |
|------------------------------|----------------|----------------|
| Motor: conta tudo | 280 | 310 |
| Placa: conta metade | 100 | 100 |
| Carcaça: não conta | 0 | 0 |
| **Conteúdo de importação** | **38%** | **41%** |
| **ICMS, em venda que seria de 12%** | **12%** | **4%** |

Um motor R$ 30 mais caro muda a alíquota da bomba. Por isso o ERP **avisa quando a conta chega perto** de 40% ou de 70%.

# 3. Quando enviar ficha nova

O ERP refaz a conta todo mês e só pede ficha nova em três casos:

1. É a primeira daquele produto.
2. A conta **mudou de faixa**.
3. Mudou o NCM, o código ou a unidade.

Nos outros meses, vale o número que já existe. Em São Paulo, a ficha nova não apaga a antiga: se a faixa voltar, **a antiga serve de novo** (Consulta 33.527, de julho de 2026).

A pessoa **confere e aprova** antes do envio. A origem do produto só muda quando a ficha é aceita.

# 4. As ligações de sempre

| **Onde** | **O que muda** |
|--------------------------|------------------------------------------------------|
| **Estoque** | O **lote guarda a origem e o número da ficha**. O mesmo produto pode ter lote nacional e lote importado. Sem lote, sai primeiro o que entrou primeiro |
| **Painel da expedição** | Coluna nova: avisa que **falta a ficha** antes de separar, e não na hora de emitir a nota |
| **Sugestão de compra** | Mostra o conteúdo que o produto terá se comprar do fornecedor sugerido. Trocar o nacional pelo importado pode mudar a alíquota |
| **Compra** | Fornecedor que manda origem 3, 5 ou 8 sem o número da ficha: aviso na entrada |
| **Revenda** | A nota copia a origem e o número da compra. Quem só revende não faz ficha |
| **Transferência entre filiais** | O limite do crédito usa 4% quando a origem é 1, 2, 3 ou 8. Corrige um ponto da revisão 117 |

# 5. Por Estado

| | **São Paulo** | **Minas Gerais** |
|------------------------------|------------------------------|------------------------------|
| **Ficha na venda dentro do Estado** | Sim (Portaria CAT 64/2013, art. 5º) | Não exigia, em 2014 |
| **Ficha antiga serve de novo** | Sim | Não achei |
| **Multa por não entregar** | Não achei | 1.000 Ufemgs por intimação, num caso de 2016 |

O tribunal de São Paulo decidiu em 2026 que **erro no preenchimento** da ficha não derruba os 4%, se a empresa provar a conta. Li a notícia, e não o acórdão. É mais um motivo para o ERP guardar as notas que formaram cada média.

# 6. O que testei

- **A conta:** 25.000 produtos sorteados, conferidos por outro caminho, sem diferença.
- **O arquivo:** o ERP gera **iguais, linha por linha,** os dois exemplos do manual, e acerta os cinco exemplos de arredondamento.
- **Falhas plantadas:** 54, na conta e no arquivo. Pegas 53; a outra não muda o resultado.
- **O banco:** criei as tabelas numa cópia do PostgreSQL, com 4.260 conferências e nenhuma falha.
- **Avisos, painel e sugestão:** testados na consolidação (documento 424, seção 3).
- **Não testei:** o arquivo no Validador verdadeiro.

**Tamanho:** 6 entidades, 86 campos, 21 referências e um domínio, com as 67 unidades do manual. O dicionário foi a 1.952 entidades e 22.928 campos. São 20 regras (FI1 a FI20), cinco parâmetros e um módulo que nasce desligado.

# 7. O arquivo, pelo manual oficial

Li inteiro o manual 1.0.8 que você mandou. Ele fechou o que faltava e **mudou quatro pontos** do desenho:

| **O que o manual diz** | **O que o ERP faz** |
|--------------------------------------------|--------------------------------------------|
| O validador refaz a divisão com os valores da ficha, que só têm centavos | Calcula o conteúdo com os **mesmos centavos** |
| Valor ou conteúdo zero é recusado | Produto com 0,00% fica sem ficha |
| Ficha enviada **não se corrige, não se troca e não se cancela** | Manda outra e passa a usar o número novo |
| O protocolo é do arquivo; o número é de cada produto | Só o número vai na nota |

**Produto barato é o caso perigoso.** Um parafuso de R$ 0,05 com R$ 0,021 importado tem 42%, e a venda paga 4%. Na ficha, viraria 0,02 ÷ 0,05 = 40%, e a alíquota mudaria. Nesse caso, o ERP faz a ficha por 10, 100 ou 1.000 unidades.

**Como fica o envio:**

1. O ERP confere e grava o arquivo, com até 100.000 produtos.
2. **Uma pessoa** valida e envia, com o e-CNPJ, pelo programa Validador da Fazenda. O manual não prevê envio automático.
3. Uma ou duas horas depois, a pessoa baixa o retorno na consulta da Fazenda.
4. O ERP lê o retorno, casa pelo código do produto e guarda o número. Produto que voltou sem número foi recusado.

**Dois cuidados.** O manual é de fevereiro de 2014, e o Validador sempre exige a versão mais nova. E ele só fala de CNPJ com números: não sei se já aceita o **CNPJ com letras**. A equipe precisa testar.

# 8. Leituras minhas, para você corrigir

- **Resolução 13/2012 do Senado:** li inteira, no site do Planalto.
- **Convênio ICMS 38/13:** li inteiro, em site de terceiro, com as mudanças de 2013 e 2014. Não achei mudança depois disso, e **não achar não quer dizer que não exista**.
- **Componente feito aqui dentro:** abro até os insumos comprados. O convênio não fala desse caso.
- **Conta com duas casas antes de comparar:** 40,004% vira 40,00% e fica na faixa de baixo. O manual manda arredondar, mas não fala da faixa.
- **Ficha por 100 ou 1.000 unidades:** o manual pede o valor «por unidade de medida» e não trata do produto barato.
- **Fabricação por encomenda:** quem manda os insumos faz a ficha; se o fabricante usa os dele, faz ele. Li num artigo de 2014 que cita consulta de São Paulo.
- **Lista sem similar nacional:** já está na carga do ERP, com a Resolução Gecex 822/2025. Não achei outra em 2026. Falta conferir.

# 9. Perguntas para você

| **Nº** | **Pergunta** | **Recomendação** |
|--------|------------------------------------------|------------------------------------------|
| Q423-1 | Aprova o desenho e as regras FI1 a FI20? | **Aprovada em 31/12/2026.** Sim |
| Q423-2 | A quantidade de cada insumo vem do **gasto real** das ordens ou da **receita**? | **Aprovada em 31/12/2026.** Gasto real, como parâmetro |
| Q423-3 | A **transferência entre filiais** fica fora da média de venda? Ela sai pelo custo e aumentaria o conteúdo | **Aprovada em 31/12/2026.** Sim, fora. Pergunto também ao contador (C426) |
| Q423-4 | A ficha antiga serve de novo só nos Estados em que isso estiver confirmado? | **Aprovada em 31/12/2026.** Sim. Por enquanto, São Paulo |
| Q423-5 | O aviso de «perto do limite» começa a **2 pontos** de 40% e de 70%? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q423-6 | Nota para outro Estado sem o número da ficha: o ERP **pede justificativa**, sem travar? | **Aprovada em 31/12/2026.** Sim |
| Q423-7 | Incluo os oito avisos: conta do mês não feita, faixa mudou sem ficha nova, nota sem número, fornecedor sem número, perto do limite, origem diferente da ficha, arquivo sem resposta e alíquota que não combina com a origem? | **Aprovada em 31/12/2026.** Sim, os oito |
| Q423-8 | Produto barato: a ficha sai por 10, 100 ou 1.000 unidades quando os centavos mudariam a faixa? | **Aprovada em 31/12/2026.** Sim, com a pessoa aprovando |

# 10. Fontes

- [Convênio ICMS 38/13](https://www.normasbrasil.com.br/norma/convenio-38-2013_254622.html); [Convênio ICMS 88/13](https://www.contadores.cnt.br/legislacoes/convenio-icms-88-de-26-de-julho-de-2013-d-o-u-30-07-13.html); [Convênio ICMS 76/14](https://www.normasbrasil.com.br/norma/convenio-76-2014_273770.html)
- São Paulo: [Portaria CAT 64/2013](https://www.contabeis.com.br/legislacao/61113/portaria-cat-64-2013/); [Portaria CAT 98/2013](https://www.normasbrasil.com.br/norma/portaria-98-2013-sp_258627.html); [Consulta 33.527/2026](https://rotadajurisprudencia.com.br/wp-content/uploads/2026/07/RC_33527_2026.pdf); [notícia da decisão do tribunal](https://rotadajurisprudencia.com.br/?p=52947)
- Minas Gerais: [Consulta 12/2014](https://www.normasbrasil.com.br/norma/consulta-de-contribuinte-12-2014-mg_292950.html); [Consulta 18/2014](https://www.normasbrasil.com.br/norma/consulta-de-contribuinte-18-2014-mg_292956.html); [Acórdão 22.185/16](https://www.fazenda.mg.gov.br/secretaria/conselho_contribuintes/acordaos/2016/1/22185161.pdf)
- [Resolução Gecex 553/2024](https://www.gov.br/mdic/pt-br/assuntos/camex/resolucoes/gecex/resolucoes-compiladas/resolucao-gecex-no-553-de-9-de-fevereiro-de-2024) (lida em parte)
- Manual do Sistema FCI, versão 1.0.8, de 20/02/2014, enviado por você ([endereço oficial](https://portal.fazenda.sp.gov.br/servicos/fci/downloads/manual_fci_1.0.8.pdf)); [Ato COTEPE 61/2012](https://www.normaslegais.com.br/legislacao/ato-cotepe-confaz-icms-61-2012.htm), sem o anexo
- [Resolução do Senado 13/2012](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/congresso/rsf-13-2012.htm)
- [projeto aberto da FCI](https://github.com/OCA/l10n-brazil/pull/4986); [artigo de 2014](https://apet.org.br/?p=63504)

*Mlegate · Alberto Beyeler · Dezembro de 2026*
