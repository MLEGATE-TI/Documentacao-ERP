# Requisição de Compra — Documento 427

*Mlegate · ERP · 31/12/2026 · versão 2 (**aplicada na revisão 120**; documento 428). É a função F3 do documento 421. Decisões D-N1065 e D-N1066.*

# 1. Resposta

Até a revisão 119, a compra começava no **pedido** ou na **cotação**. Não havia onde uma pessoa dissesse «preciso disto, para tal dia, por este motivo». A requisição cria essa etapa, e o ERP olha o que já existe na empresa **antes** de comprar.

**Corrigiu outro ponto.** O ERP tratava toda compra em andamento como mercadoria que ia entrar no estoque comum. Se parte dela era de alguém, a sugestão comprava de menos, e o painel prometia ao cliente uma peça que já tinha dono. Agora o ERP sabe de quem é cada parte.

# 2. Como funciona

1. **Pede.** Produto ou descrição livre, quantidade, data e motivo.
2. **O ERP procura:** o disponível da filial, depois o que sobra nas outras.
3. **Aprova** quem tem alçada, pela régua que já existe.
4. **O comprador** junta pedidos iguais, cota e compra.
5. **Chega** e fica guardado para quem pediu.

**Exemplo inventado.** O setor pede 100 pares de luvas.

| **De onde vem** | **Pares** |
|----------------------------------------|----------|
| Estoque da própria filial | 30 |
| Sobra em outra filial | 40 |
| **Compra** | **30** |

# 3. Os controles

| **Risco** | **O que o ERP faz** |
|------------------------------|------------------------------------------------------|
| **Pedido fatiado** para fugir da alçada | Soma os parecidos dos últimos 30 dias, do mesmo centro de custo. Dois pedidos, de R$ 2.800 e R$ 3.000, vão a quem aprova R$ 5.800 |
| **Aprovar o próprio pedido** | Não deixa. Nem quem digitou, nem o suplente no lugar deles |
| **Preço maior que o aprovado** | Dentro da folga, segue. Passou, volta à aprovação |
| **Compra feita sem pedir** | Aceita regularizar, com motivo, e conta quantas são |
| **Fornecedor indicado** | Pede o motivo. A indicação não dispensa cotação |
| **Aprovação velha** | Depois de 90 dias, a pessoa confirma de novo |

**A folga, num exemplo:** estimado de R$ 10.000, folga de 5% com teto de R$ 300. Comprou por R$ 10.250, segue. Por R$ 10.400, volta.

# 4. As ligações de sempre

| **Onde** | **O que muda** |
|--------------------------|------------------------------------------------------|
| **Estoque** | O que chega para quem pediu fica **reservado** e sai do disponível |
| **Painel da expedição** | A previsão da venda não usa mais a compra que já tem dono |
| **Sugestão de compra** | Desconta a requisição que repõe estoque. Não conta a que é de alguém |
| **Almoxarifado** | O que falta numa requisição de material vira requisição de compra |
| **Orçamento** | A requisição aprovada reserva o valor. O pedido entra no lugar dela, sem contar duas vezes |
| **Fornecedor** | Vale a homologação e a nota da revisão 119 |

# 5. O que testei

- **As contas:** 20.000 sorteios conferidos por outro caminho, sem diferença.
- **Falhas plantadas nas contas:** 44. Pegas 43; a outra não muda o resultado.
- **O banco:** criei as tabelas numa cópia do PostgreSQL, com 4.297 conferências e nenhuma falha.
- **Estoque, sugestão e painel:** 35 casos novos e os 193 antigos, todos certos.
- **Avisos e fila do comprador:** testados na consolidação (documento 428, seção 3).

**Tamanho:** 5 entidades, 78 campos e 30 referências. O dicionário foi a 1.975 entidades e 23.219 campos. São 18 regras (RQ1 a RQ18) e dez parâmetros. O módulo nasce **desligado**.

# 6. Leituras minhas, para você corrigir

- **Lei:** não conheço nenhuma que obrigue a requisição na empresa privada, e não pesquisei isso a fundo. Trato como controle interno.
- **O que pesquisei:** a ajuda de três sistemas (Senior, Infor e SAP) e um artigo sobre alçada. Usam etapas parecidas. **Nenhum** traz a folga de preço nem a junção de pedidos: essas duas regras são minhas.
- **Setor público:** segue a licitação, que já está no ERP. Esta parte não se aplica.
- **Os valores** das faixas são escolha minha, só para começar.

# 7. Perguntas para você

| **Nº** | **Pergunta** | **Recomendação** |
|--------|------------------------------------------|------------------------------------------|
| Q427-1 | Aprova o desenho e as regras RQ1 a RQ18? | **Aprovada em 31/12/2026.** Sim |
| Q427-2 | Faixas iniciais: até R$ 500, sem requisição; até R$ 5.000, uma cotação; acima, três? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q427-3 | Folga de 5%, com teto de R$ 500? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q427-4 | Dentro da folga, o pedido **aproveita a aprovação** da requisição, sem aprovar de novo? | **Aprovada em 31/12/2026.** Sim |
| Q427-5 | A sugestão de compra aceita vira **pedido direto**, sem passar por requisição? | **Aprovada em 31/12/2026.** Sim, como parâmetro. A política de estoque já foi aprovada |
| Q427-6 | Somar os pedidos parecidos dos últimos **30 dias** para escolher quem aprova? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q427-7 | Aceitar regularizar a compra feita sem pedir? | **Aprovada em 31/12/2026.** Sim, com motivo e aprovação |
| Q427-8 | O orçamento é reservado já na **aprovação da requisição**? | **Aprovada em 31/12/2026.** Sim |
| Q427-9 | Incluo nove avisos: parada na aprovação, aprovada sem comprador, não chega a tempo, aprovação velha, pedido sem requisição, cotações a menos, preço acima da folga, pedidos fatiados e muitas regularizações? | **Aprovada em 31/12/2026.** Sim, os nove |

# 8. Fontes

- [Senior, requisições](https://documentacao.senior.com.br/seniorxplatform/manual-do-usuario/erp/Subsystems/index/backoffice/suprimentos/requisicao/requisicao.htm)
- [Infor LN, solicitação de compra](https://docs.infor.com/ln/10.5/pt-br/lnolh/docs/ln_10.5_procrequg__pt-br.pdf)
- [SAP, compras de bens de consumo](https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-sourcing-and-procurement-br/execu-o-das-etapas-do-processo-de-solu-o-compras-de-bens-de-consumo)
- [Confidata, alçada e segregação de funções](https://confidata.com.br/blog/aprovacao-por-alcada-e-segregacao-de-funcoes)

*Mlegate · Alberto Beyeler · Dezembro de 2026*
