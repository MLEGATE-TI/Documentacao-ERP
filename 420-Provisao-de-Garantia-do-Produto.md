# Provisão de Garantia do Produto — Documento 420

*Mlegate · ERP · 30/12/2026 · versão 3, de 31/12/2026 (**aplicada na revisão 117**; documento 422). Atende à Q412-7. Decisões D-N1055, D-N1057 e D-N1059.*

# 1. Resposta

Quem vende com garantia já deve, no dia da venda, os consertos que virão. O ERP passa a **estimar, contabilizar e acompanhar** esse valor, venda por venda e mês a mês.

O que existe hoje só atende **máquina própria com número de série**, e não cria provisão. O desenho novo serve a qualquer produto: máquina, veículo, móvel, roupa, eletrônico.

| **Onde** | **O que muda** |
|--------------------|------------------------------------------------------|
| **Venda** | A nota cria a garantia de cada item, com início e fim |
| **Assistência** | A ordem de serviço aceita produto sem número de série, mostra o prazo do conserto e guarda o custo |
| **Estoque** | A peça do conserto fica **reservada**. A peça com defeito vai para um local à parte, fora do disponível |
| **Sugestão de compra** | Faltou peça para um conserto: o ERP sugere comprar ou produzir |
| **Painel da expedição** | O que vai ao cliente entra no painel e na rota. O que ele devolve entra na coleta |
| **Contabilidade** | Provisão mensal, com a nota explicativa e o ajuste do imposto de renda |

# 2. Três garantias, dois tratamentos

| **Garantia** | **Exemplo** | **Tratamento** |
|--------------------|----------------------------|------------------------------------|
| **Da lei** | 90 dias no produto durável, 30 no não durável, contados da entrega | Provisão |
| **Do certificado** | Um ano, que soma com a da lei | Provisão |
| **Vendida**, ou que faz mais que consertar defeito | Mais um ano, pago à parte | **Receita mês a mês**, depois que a outra acaba |

**Prazo do conserto:** 30 dias, ou o que foi combinado entre 7 e 180. Passou, o cliente escolhe outro produto, o dinheiro ou um desconto. O ERP avisa sete dias antes.

# 2-A. Garantia estendida: própria ou de seguradora

Você confirmou que há venda de garantia estendida e que ela é **da própria empresa** (31/12/2026). Vale a primeira coluna; a segunda fica pronta, sem uso. O tratamento depende de **quem promete o conserto**:

| | **A própria empresa** | **Uma seguradora** |
|------------------|------------------------------------|------------------------------------|
| **Receita da loja** | O valor todo, mês a mês, no prazo da garantia | Só a **comissão** |
| **O resto do dinheiro** | É da empresa | É da **seguradora**. Fica como conta a pagar até o repasse |
| **Conserto** | Gasto da empresa | Conta da seguradora |
| **O que o ERP exige** | Contrato ou certificado próprio | Contrato de representante e número do bilhete |

Para a de seguradora, a Resolução CNSP 431/2021 diz ainda: a compra é **à parte** e ninguém é obrigado a levar; a comissão aparece no bilhete; o cliente cancela quando quiser. O prazo do repasse é o do contrato, e o ERP avisa quando ele passa (GS1 a GS5).

# 3. Como o ERP estima

A empresa junta em **classes** os produtos com defeitos parecidos e escolhe um jeito para cada classe:

| **Jeito** | **Como é** | **Quando usar** |
|--------------------|------------------------------------|----------------------------|
| **Histórico** | Quanto cada mês de venda gastou, por unidade, em cada mês de vida | Quem já tem um ano ou mais de consertos |
| **Valor esperado** | A chance de cada defeito vezes o custo dele | Produto novo |
| **Percentual da venda** | Uma parte da receita | Começo, sem dados |

O ERP mostra o **gasto real ao lado da estimativa**. A conta é refeita todo mês, e a diferença vai ao resultado.

**Exemplo inventado.** A fábrica vende 500 unidades por mês, com um ano de garantia. Cada unidade gasta R$ 10 em média: R$ 2 no 1º mês, R$ 5 no 3º e R$ 3 no 6º. Depois de um ano vendendo:

| **Dezembro** | **Valor, em reais** |
|------------------------------------|----------------|
| Provisão no início do mês | 28.000 |
| Vendas do mês: 500 unidades, a R$ 11 pela conta do mês | + 5.500 |
| Consertos pagos | – 5.000 |
| Conta refeita com o gasto real | – 5.500 |
| **Provisão no fim do mês** | **23.000** |

A estimativa inicial era R$ 12 por unidade. Conforme os meses passam, o gasto real toma o lugar dela, e a provisão desce sozinha.

# 4. Impostos

| **Tributo** | **Regra** | **Fonte** |
|--------------|--------------------------------------------|--------------------------------|
| **IRPJ e CSLL** | A provisão não diminui o imposto. O **gasto real** diminui, quando acontece. O ERP soma, exclui e controla na Parte B | Lei 9.249, art. 13, I; Cosit 169/2025 |
| **IPI, conserto grátis** | Não é industrialização. O crédito das peças usadas tem de ser estornado | Cosit 207/2023 |
| **IPI, produto novo no lugar** | Paga IPI, e a volta do defeituoso dá crédito. O caso lido é de importador | Cosit 207/2023 |
| **ICMS, peça com defeito** | Entra por 10% do preço da nova, sem imposto. Volta ao fabricante isenta até **30 dias depois do fim da garantia** | Convênio ICMS 27/07; veículos, 129/06 |
| **ICMS, peça nova** | Paga, sobre o que o fabricante cobrou | Os mesmos |

- **ICMS é por Estado.** Os convênios são a base. O de veículos não vale no Paraná.
- **CBS e IBS:** não achei regra própria para troca em garantia. Li a lei e o decreto só até o art. 57. **Não achar não quer dizer que não exista.** Vira pergunta ao contador (C424).

# 5. Fornecedor que paga a parte dele

Quando a peça do fornecedor causou o defeito, o ERP abre a cobrança. O valor só entra no balanço quando é **praticamente certo**, separado da provisão e nunca maior que ela.

O **recall** tem provisão própria, porque é uma obrigação só.

# 6. Uma parte que serve para mais coisas

A garantia vendida precisa virar receita aos poucos. O ERP **não tinha como dividir um valor por vários meses**. A mesma rotina passa a servir ao **seguro, à assinatura e ao imposto anual** pagos de uma vez.

# 7. O que testei

- **Calculadora:** o exemplo do CPC 25 (75% sem defeito, 20% pequeno, 5% grande) dá os R$ 400 mil da norma. Em 1.000 histórias sorteadas, todo gasto aparece uma vez e, no fim, o resultado é igual ao gasto real. Das 24 falhas que plantei, 23 foram pegas; a outra não muda a conta.
- **Banco:** as tabelas foram criadas numa cópia do PostgreSQL, junto com as do documento 421.
- **Estoque, painel, rota e sugestão de compra:** testados na consolidação (documento 422, seção 3).

**Tamanho:** 11 entidades. Regras GA1 a GA16 e GS1 a GS5, sete parâmetros e um módulo que nasce desligado.

# 8. Leituras minhas, para você corrigir

- **CPC 25:** li os itens 14 a 62. A divulgação e os exemplos do fim vieram em resumo.
- **CPC 47:** os itens da garantia (B28 a B33) vieram **só em resumo**. O documento completo não abriu. A separação entre provisão e receita bate com o CPC 25 e com o material do CRC-MG.
- **Cosit 169/2025 e 207/2023:** li as ementas.
- **Garantia estendida como seguro:** a Resolução CNSP 436/2022 trata a que é vendida por seguradora. Nesse caso a loja recebe comissão, e não a receita da garantia. A resolução **não diz** se o próprio fabricante pode vender a dele sem ser seguro. É pergunta para o jurídico.

# 9. Perguntas para você

| **Nº** | **Pergunta** | **Recomendação** |
|--------|------------------------------------------|------------------------------------------|
| Q420-1 | Aprova o desenho e as regras GA1 a GA16? | **Aprovada em 30/12/2026.** Sim |
| Q420-2 | A provisão aparece na DRE em **despesa de venda** ou em **custo da venda**? | **Aprovada em 30/12/2026.** Despesa de venda, como parâmetro por empresa |
| Q420-3 | Quem não tem história começa pelo custo por unidade que informar, e o real substitui aos poucos? | **Aprovada em 30/12/2026.** Sim |
| Q420-4 | A divisão por vários meses já serve ao seguro, à assinatura e ao imposto anual? | **Aprovada em 30/12/2026.** Sim |
| Q420-5 | Algum cliente **vende** garantia estendida, própria ou de seguradora? | **Respondida: sim, vende.** Ficam prontos os dois casos: a própria e a de seguradora (seção 2-A) |
| Q420-6 | Incluo os avisos: conserto vencendo, peça perto do fim da isenção, produto sem garantia definida, gasto acima da provisão e garantia sem data de início? | **Aprovada em 30/12/2026.** Sim, os cinco |

**No documento do contador (188):** C424 (CBS e IBS na peça e no produto trocados em garantia) e C425 (crédito de PIS e Cofins sobre peças da garantia, enquanto existirem: segundo o artigo que li, a Receita nega; os advogados que o escreveram defendem que cabe).

# 10. Fontes

- [CPC 25, CVM](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_25_rev_14.pdf); [CPC 47, IBET](https://www.ibet.com.br/wp-content/uploads/2021/10/CPC_47_aud022016.pdf) (parte em resumo); [slides do CRC-MG](https://crcmg.org.br/wp-content/uploads/2022/05/cf4e399fdd614122d88584ff53a51d56.pdf)
- [Código de Defesa do Consumidor](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), arts. 18, 24 a 26, 32 e 50
- [Cosit 169/2025](https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-169-2025.htm); [Cosit 207/2023, PwC](https://www.pwc.com.br/pt/consultoria-tributaria-societaria/thinking-about-taxes/tax-juris/2023/solucao-de-consulta-cosit-ipi-reparo-de-equipamentos-dentro-da-garantia-partes-e-pecas-utilizadas-no-reparo.html); [artigo sobre os créditos](https://www.conjur.com.br/2022-ago-21/zaha-ribeiro-creditos-gastos-garantias//?print=1)
- [Convênio ICMS 27/07](https://www.normaslegais.com.br/legislacao/convenioicms27_2007.htm); [Convênio ICMS 129/06](https://www.contabeis.com.br/legislacao/191535/convenio-icms-129-2006/); [informativo de Pernambuco](https://www.sefaz.pe.gov.br/Legislacao/Tributaria/Documents/Legislacao/Informativos%20Fiscais/SUBSTITUI%C3%87%C3%83O%20DE%20PRODUTOS%20EM%20GARANTIA.pdf)
- [Resolução CNSP 431/2021](https://www.normasbrasil.com.br/norma/resolucao-431-2021_422842.html), lida inteira
- [Resolução CNSP 436/2022](https://www.normaslegais.com.br/legislacao/resolucao-cnsp-436-2022.htm)

*Mlegate · Alberto Beyeler · Dezembro de 2026*
