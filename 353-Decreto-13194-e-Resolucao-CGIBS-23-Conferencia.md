# Regulamentos do IBS e da CBS: o que os Atos de Dezembro Mudam no ERP — Documento 353

*Mlegate · ERP · Dicionário de dados · 23/12/2026 · versão 2 (**aplicada na revisão 95**; documento 354)*

*Fecha a segunda metade da Q347-7: a conferência do Decreto 13.194 (CBS) e da Resolução CGIBS 23 (IBS), artigo por artigo (D-N945).*

# 1. Resumo

- **Os dois atos dizem quase a mesma coisa**, um para a CBS e outro para o IBS. Valem desde 02/12/2026; a Zona Franca, em 2027 e em 2029.
- **O principal já entrou na revisão 93:** adiantamento, data da entrega, curva DI e contrato com tributos inclusos.
- **O ERP não tinha a data de pagamento da CBS e do IBS.** E ela não segue a regra dos outros tributos federais (seção 2).
- **Imóveis é o que mais muda:** redutor com valor estimado, recálculo no fim da obra, sinal, caução e torna.
- **Um crédito podia sair a mais:** o da antecipação de cartão.
- **Tamanho:** 1 tabela e 38 campos, 19 deles na tabela nova. **Aplicado na revisão 95:** você mandou seguir as cinco recomendações (D-N946).

# 2. Quando se paga

**O IBS e a CBS vencem no último dia útil do mês seguinte.** O dia útil é o da **cidade da matriz**: contam o feriado nacional, o do Estado, o do município e o dia sem expediente bancário ([Decreto 12.955](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12955.htm), art. 45). O contador respondeu na C28 que só o feriado nacional muda a data. Isso continua valendo para as obrigações federais de que ele tratou, mas não para estes dois.

O pagamento de janeiro de 2027 vence em **26/02/2027**, se não for feriado na cidade da matriz.

**Arranjo de pagamento** (cartões) tem datas próprias, por papel (art. 312-A):

| Papel | Fornecimento | Vence |
|---------------|---------------|------------------------|
| **Instituidor** | dia 1 ao 10 | 1º dia útil após o dia 20 do mesmo mês |
| | dia 11 ao fim | 1º dia útil após o dia 20 do mês seguinte |
| **Emissor** | dia 1 ao 15 | 2º dia útil após o dia 20 do mesmo mês |
| | dia 16 ao fim | 2º dia útil após o dia 20 do mês seguinte |
| **Credenciadora sem contrato direto** com o lojista | dia 1 ao 15 | 3º dia útil após o dia 20 do mesmo mês |
| | dia 16 ao fim | 3º dia útil após o dia 20 do mês seguinte |

A credenciadora com contrato direto segue a regra geral.

# 3. O que muda no ERP

| Assunto | Hoje no ERP | Passa a ser |
|---------------|------------------|--------------------------|
| **Vencimento** | Sem regra para o IBS e a CBS | A regra geral e as seis dos arranjos, com o feriado da matriz |
| **Venda na planta e loteamento** | Não dizia a data da alíquota | Cada parcela paga a alíquota do **dia da venda** |
| **Sinal e caução** | Não separava | O sinal paga como adiantamento. A caução só paga se ficar com a empresa |
| **Troca de imóveis com torna** | Torna num valor só | A torna paga em bens ou serviços é uma venda à parte |
| **Terreno pago com parte das vendas, ou contrapartida ainda não entregue** | Sem valor estimado | Aceita a estimativa e avisa o recálculo |
| **Antecipação de cartão** | Crédito inteiro | Segue a parte do imposto que o fornecedor pagou |
| **Doação recebida** | Não dizia | O imposto destacado na nota **não** dá crédito |
| **Empresa que quer voltar ao Simples** | Travava só com ressarcimento de CBS | Trava com o de CBS **ou** o de IBS |
| **Cooperativa** | Opção até 31/10 | Até **30/11**. Leitura minha: serve para 2028, porque o decreto saiu depois de 30/11/2026 |
| **Importação na Zona Franca** | Seis saídas permitidas | Oito: entram o ensaio em laboratório e o treinamento de pessoal. E o motivo de o imposto voltar a ser devido |
| **Automotivo** | Só peças de elétricos; fração só com veículos | Entram as peças de veículos a combustão, e peças e pneus na fração |
| **DeRE** | Um mês por documento | O documento é informado no mês da **emissão**, mesmo que a dedução venha depois |

**Tabela nova:** `Mov_Empreendimento_Redutor_Recalculo`. Guarda o recálculo do fim da obra, até o último dia útil do mês seguinte, e o de cada ano, até o último dia útil de dezembro. A conta depende de um ato conjunto que não achei. Até lá, o ERP avisa as datas e guarda o que o contador informar.

# 4. As regras

| Nº | Regra |
|---|---------------------------------------|
| **RG1** | IBS e CBS vencem no último dia útil do mês seguinte, pelo calendário da cidade da matriz |
| **RG2** | A nota do adiantamento pode sair **antes** do pagamento |
| **RG3** | Se tudo o que foi adiantado é imune ou isento, basta a nota da entrega |
| **RG4** | Se só uma parte foi entregue em 5 dias, o adiantamento do resto leva nota |
| **RG5** | Os 5 dias são **corridos**. Leitura minha, pelo [Código Tributário](https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm), art. 210. Fecha a dúvida da revisão 93 |
| **RG6** | A previsão de entrega só muda **antes** de vencer, e nunca passa de 90 dias da emissão da nota |
| **RG7** | Obra: material vendido sem o serviço, ou que não fica preso ao imóvel, segue a regra geral, e não a da construção civil |
| **RG8** | Quando o pagamento atrasado do fornecedor sai por *split payment* ou pelo comprador, o crédito é o valor inteiro recolhido |
| **RG9** | Crédito do estoque de 31/12/2026: a memória de cálculo, item por item, fica guardada **5 anos**, contados do primeiro uso |
| **RG10** | Securitização: quem cede os créditos se credita do imposto que a securitizadora pagou |
| **RG11** | Dedução da base (saúde, seguro, apostas, serviços financeiros): o documento deduzido **não** dá crédito |

# 5. Conferido, sem mudança

- **O Fisco faz, e não o ERP:** a ordem em que os débitos são pagos passa a contar da **recepção** da nota, e não da autorização.
- **Já coberto:** cancelamento do pedido de ressarcimento, fundos por classe de cotas, uso pessoal, produtor rural, definição de brinde e motivos da Suframa.
- **Depende de ato conjunto:** trocar uma nota errada por outra depois da entrega (art. 61-A).
- **Só para quem declara a DeRE:** proteção patrimonial mutualista, seguros e bolsas. Segue a Q-N8-1, no documento 38. O emissor de cartão pré-pago pode estar entre os declarantes (leitura minha).
- **IBS na Zona Franca a partir de 2029:** pagamento no dia útil seguinte ao evento, e 60 dias para apresentar a nota. Só o prazo entra como parâmetro.

# 6. Perguntas (todas respondidas: vale a recomendação)

**Q353-1. Carrego os vencimentos do IBS e da CBS, com o feriado da matriz, e os dos cartões?** **Recomendo sim.** Sem isso o ERP não sabe avisar o primeiro pagamento, de 26/02/2027.

**Q353-2. Aplico o pacote de imóveis?** São a alíquota do dia da venda, o sinal, a caução, a torna, o valor estimado e a tabela do recálculo. **Recomendo sim.** O redutor fica definitivo na primeira venda de 2027.

**Q353-3. Corrijo os créditos?** São a antecipação de cartão, a doação recebida, a securitização e a trava do Simples. **Recomendo sim.** Nos dois primeiros, o ERP poderia tomar crédito a mais.

**Q353-4. Aplico os ajustes de cooperativa, Zona Franca, automotivo e DeRE, e as regras RG2 a RG11?** **Recomendo sim.** São pequenos.

**Q353-5. Deixo dois assuntos de fora, até um cliente precisar?**

- **Venda de produto agropecuário *in natura* com imposto suspenso** para indústria exportadora. O mínimo de exportação dela caiu de 50% para **30%** da receita (art. 99).
- **Programa de pontos vendidos,** com controle por cliente e por parceiro (arts. 315 a 315-D).

O ERP não tem nenhum dos dois. **Recomendo deixar de fora** e registrar no documento 38.

# 7. Limites

- **Decreto 13.194:** li inteiro, no Planalto. **Resolução CGIBS 23:** por ferramenta, que resumiu cada artigo; não li o PDF. Comparei os dois por esse resumo, e não achei diferença de regra fora da Zona Franca.
- **Dos regulamentos de abril,** li só os artigos que os dois atos mudam.
- **Teste na cópia, em PostgreSQL:** 2.969 conferências, todas certas. O script do SQL Server só foi gerado.
- **Os vencimentos dos arranjos** foram testados como cadastro. A conta das datas de 2027 está no documento 354.
