# Construtora e Incorporadora: o que o ERP atende — Documento 392

*Mlegate · ERP · 29/12/2026 · versão 2 (**verificação**; o desenho completo está no documento 393)*

*Você pediu: «verificar se o sistema atende construtora» e «e incorporadora».*

# 1. Resposta

**Ainda não atende.** O ERP cuida bem dos impostos e da folha dos dois ramos. **Falta o negócio em si:** a obra, a venda da unidade e a contabilidade da incorporação.

| **Parte** | **Construtora** | **Incorporadora** |
|--------------------------------|----------------------|----------------------|
| **Impostos** | Quase completo | Quase completo |
| **Folha e INSS da obra** | Falta a aferição (Sero) | Falta a aferição (Sero) |
| **Orçamento e controle da obra** | **Falta** | **Falta** |
| **Medição de empreiteiro** | Pela metade | Pela metade |
| **Venda de unidades** | Não se aplica | **Falta** |
| **Contabilidade do ramo** | **Falta** | **Falta** |

Para atender, proponho cerca de **35 tabelas**, em quatro etapas (seção 7).

# 2. O que já existe

- **Imposto da incorporação:** o RET de 4% e o de interesse social, com patrimônio de afetação, e as regras da reforma para imóveis: redutores, permuta, parceria e loteamento.
- **Notas:** nota de serviço com dedução de material e subempreitada, e a nota de venda de imóvel (NF-e ABI).
- **Retenção de INSS** de 11% ou 3,5%, com os mínimos de mão de obra.
- **Cadastro da obra** na Receita (CNO), com responsáveis e situação.
- **Declarações:** DIMOB, DOI e PAIC, do IBGE.
- **Contratos:** aditivo, garantia, multa e medição.
- **Projetos:** cronograma, caminho crítico e linha de base.

# 3. Defeitos no que já existe

Achei três pontos que atrapalham, mesmo antes de criar algo novo:

1. **A obra exige um contrato com cliente.** A incorporadora que constrói para vender não tem esse contrato, e não consegue cadastrar a própria obra.
2. **A medição não tem preço por item, saldo a medir nem retenção de garantia.** Só guarda a quantidade.
3. **O contrato aceita um índice de reajuste só, e a parcela a receber não tem correção própria.** A venda corrigida pelo INCC até a chave, e por outro índice depois, não cabe.

# 4. O que falta na obra

| **Assunto** | **O que falta** |
|--------------------------------|--------------------------------------------------|
| **Orçamento** | Etapas, composições de preço, tabela de referência (como o Sinapi) e BDI, com versões |
| **Orçado x gasto** | Comparar por etapa, com o que já foi comprado e o que falta gastar |
| **Diário de obra** | Equipe, equipamento, clima e ocorrências do dia |
| **Medição** | Preço, saldo, retenção de garantia e devolução no fim |
| **Equipamento próprio** | Horas usadas em cada obra e o custo delas |
| **Sero** | A conta do INSS da obra na Receita e a certidão no fim |
| **Segurança** | Comunicação prévia da obra e o programa de riscos do canteiro, com os riscos de cada empreiteiro |
| **Pós-obra** | Chamados dos clientes e a garantia de **cinco anos** ([Código Civil, art. 618](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm)) |

**Exemplo de medição:** serviço de 100.000,00, com 50.000,00 de mão de obra.

| | **Valor** |
|------------------------------|--------------|
| Medição | 100.000,00 |
| Retenção de garantia, 5% | -5.000,00 |
| INSS, 11% da mão de obra | -5.500,00 |
| **A pagar** | **89.500,00** |

O ERP já calcula o INSS. Falta a retenção de garantia.

# 5. O que falta na venda da unidade

| **Assunto** | **O que falta** |
|--------------------------------|--------------------------------------------------|
| **Espelho de vendas** | Cada unidade: livre, reservada, vendida, permutada |
| **Tabela de preço e proposta** | Entrada, mensais, semestrais, chaves e financiamento |
| **Contrato de venda** | O quadro-resumo que a lei exige, com 12 informações |
| **Corretagem** | Quem recebe, quanto e quando |
| **Parcelas** | Correção por índice, juros e renegociação |
| **Repasse ao banco** | O financiamento do comprador na entrega |
| **Distrato** | A conta da devolução e a unidade de volta à venda |
| **Entrega** | Vistoria, chaves e multa por atraso |

**O distrato tem conta certa na [Lei 4.591](https://www.planalto.gov.br/ccivil_03/leis/l4591compilado.htm), art. 67-A.** O comprador pagou 100.000,00, e a corretagem foi de 20.000,00:

| | **Sem patrimônio de afetação** | **Com patrimônio de afetação** |
|------------------------------|----------------|----------------|
| Multa máxima | 25% | 50% |
| Desconto da multa | 25.000,00 | 50.000,00 |
| Desconto da corretagem | 20.000,00 | 20.000,00 |
| **Devolve** | **55.000,00** | **30.000,00** |
| Quando | Depois de 180 dias | Até 30 dias depois do habite-se |

- Se a unidade for revendida antes, devolve em 30 dias da revenda.
- **Atraso na entrega:** 180 dias de tolerância, se estiver no contrato. Depois, 1% do valor pago por mês (art. 43-A).
- **Arrependimento:** 7 dias, para venda em estande.

# 6. O que falta na contabilidade

## 6.1. Incorporadora: a receita acompanha a obra

A CVM manda reconhecer pelo avanço do custo ([Ofício 02/2018](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/legislacao/oficios-circulares/snc-sep/anexos/oc-snc-sep-0218.pdf)). O terreno entra na conta. Os juros, não.

> Vinte unidades de 500.000,00, com 12 vendidas (6.000.000,00). Custo orçado de 6.000.000,00, com terreno. Gasto até hoje: 2.400.000,00. **Avanço: 40%.**

| | **Valor** |
|------------------------------|----------------|
| Receita: 40% de 6.000.000 | 2.400.000,00 |
| Custo das 12 vendidas: 60% do gasto | -1.440.000,00 |
| **Lucro** | **960.000,00** |
| Custo das não vendidas, no estoque | 960.000,00 |
| Recebido dos clientes | 1.500.000,00 |
| A receber no balanço | 900.000,00 |
| **RET: 4% do recebido** | **60.000,00** |

- **O orçamento manda no resultado.** Se o custo subir para 6.400.000,00, a receita cai para 2.250.000,00.
- **Cliente que talvez não pague:** a receita volta e entra a provisão para distrato.
- **Imposto e contabilidade andam separados:** um pelo recebido, o outro pelo avanço.
- **Empresa fechada também pode usar** o Ofício, segundo o [CFC](https://www.in.gov.br/materia/-/asset_publisher/Kujrw0TZC2Mb/content/id/64575181/do1-2019-02-22-norma-brasileira-de-contabilidade-cta-27-de-15-de-fevereiro-de-2019-64575028).

## 6.2. Construtora

- **Receita durante a obra**, quando o cliente controla o que está sendo construído ([CPC 47](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_47_Rev_14.pdf), item 35). O que foi feito e ainda não medido vira um ativo.
- **Obra pública no lucro real:** o imposto pode esperar o governo pagar ([Decreto-Lei 1.598](https://www.planalto.gov.br/ccivil_03/decreto-lei/del1598.htm), art. 10, § 3º). Receita de 400.000,00, custo de 320.000,00 e 100.000,00 recebidos: do lucro de 80.000,00, **60.000,00 ficam para depois**. Não achei isso no ERP.

## 6.3. Patrimônio de afetação

A lei exige conta bancária separada, contabilidade completa e, **a cada três meses**, um relatório da obra e um balancete para os compradores (Lei 4.591, art. 31-D). O ERP tem o cadastro, mas não gera a prestação de contas.

# 7. Etapas que proponho

| **Etapa** | **O que entra** | **Serve a** | **Tabelas** |
|------------|------------------------------------------|----------------|----------|
| **A** | Corrigir os três defeitos; orçamento, orçado x gasto, medição, diário e equipamento | Os dois | 11 |
| **B** | Unidades, preço, contrato, corretagem, correção, repasse, distrato e entrega | Incorporadora | 12 |
| **C** | Receita pelo avanço, provisões, afetação e obra pública | Os dois | 7 |
| **D** | Sero, segurança do canteiro e pós-obra | Os dois | 5 |

As quantidades são estimativa. Tudo nasce **desligado** e se liga por empresa.

**Quando programar:** são só dois programadores. O **desenho** pode ser feito agora, mas a **programação** entraria depois do financeiro, a não ser que você já tenha cliente do ramo.

# 8. O que foi testado e como li

- **Contas:** os exemplos acima e 200 mil conferências sorteadas. O avanço do exemplo da CVM (46,47%) também bateu.
- **O que o ERP tem:** busca por palavra e leitura das tabelas do assunto. «Falta» quer dizer que **não achei**.
- **Direto no Planalto:** Lei 4.591, Lei 10.931, Decreto-Lei 1.598 e Código Civil, nos artigos citados.
- **Inteiros, por programa:** o Ofício da CVM e a norma do CFC (CTA 27). Do CPC 47, os itens 1 a 118.
- **Sero** ([IN 2.021](https://www.normaslegais.com.br/legislacao/instrucao-normativa-rfb-2021-2021.htm)): os arts. 1º a 41. Os últimos, sobre certidão, não carregaram.
- **Segurança** ([NR-18](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-18-atualizada-2026.pdf)): um terço do texto. Houve mudança em 2026 que só vi em site privado.
- **Não confirmei** se o Ofício da CVM ainda vale. Não achei revogação.
- **Não achei** regra clara de quando começa a contar a multa de 1% por atraso: do fim da tolerância, como fiz no teste, ou da data prometida.

# 9. Perguntas

*Em 29/12/2026 você disse que há um possível cliente e pediu para deixar tudo previsto (D-N1006). Isso responde a Q392-1 e a Q392-2: as quatro etapas foram desenhadas juntas, no documento 393. As outras se confirmam lá, na Q393-1. A Q392-8 virou a Q393-7.*

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q392-1** | Já existe cliente construtora ou incorporadora? | **Só você sabe.** Decide se isso passa à frente das licitações |
| **Q392-2** | Faço a etapa A primeiro? | **Sim.** Serve aos dois ramos e corrige o que existe |
| **Q392-3** | A obra passa a existir sem contrato com cliente? | **Sim** |
| **Q392-4** | A tabela do Sinapi entra por importação de planilha? | **Sim.** Cada cliente também pode ter a sua |
| **Q392-5** | A incorporadora reconhece a receita pelo avanço do custo, como manda a CVM? | **Sim**, com a opção de reconhecer só na chave, a critério do contador |
| **Q392-6** | O distrato segue os limites da lei, com percentual menor se o contrato disser? | **Sim** |
| **Q392-7** | O ERP prepara a conta do Sero, e o envio é feito na Receita? | **Sim** |
| **Q392-8** | A programação fica para depois do financeiro? | **Sim**, se não houver cliente |
