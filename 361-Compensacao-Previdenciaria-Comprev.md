# Compensação Previdenciária (Comprev) — Documento 361

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 2 (**aplicada na revisão 97**; documento 362)*

*Pedido seu de 28/12/2026: «ler o documento do comprev que é a compensacao previdenciaria» (D-N957). Não achei um arquivo com esse nome nas suas pastas, e por isso li os documentos oficiais. Se era outro, me mande.*

# 1. Resposta

**O que é.** O servidor contribuiu 10 anos ao INSS e 20 ao município, e se aposentou pelo município. O município paga a aposentadoria inteira, mas **o INSS lhe deve a parte dos 10 anos, todo mês**, enquanto o benefício existir. O contrário também acontece. O Comprev é o sistema que faz esse acerto.

**O ERP não tinha nada disso.** Proponho **12 tabelas, 125 campos e 16 regras**. O ERP monta o pedido, controla os prazos, confere a conta do Comprev e gera o título e a contabilidade.

**Vale dinheiro.** Na competência de outubro de 2025, o instituto de Sorocaba tinha **3,78 milhões** a receber do INSS e 151 mil a pagar: **3,63 milhões** pela diferença ([relatório](https://funservsorocaba.sp.gov.br/images/Arquivos/Administracao_Planejamento/Relatorios_COMPREV/RELATORIO_MENSAL_COMPREV_102025.pdf)).

**Um prazo já passou.** Os benefícios registrados no Tribunal de Contas até 01/01/2021 deveriam ter sido pedidos **até 31/12/2025**, segundo o [caderno do INSS](https://www.gov.br/inss/pt-br/centrais-de-conteudo/publicacoes/cartilhas-e-folders/caderno-orientacoes-tecnicas-sobre-compensacao-financeira-previdenciaria-do-regime-proprio.pdf). Não achei prorrogação. Ver a Q361-5.

# 2. Como funciona

| **Nome** | **O que é** |
|----------------------------|------------------------------------------|
| **Regime instituidor** | Quem paga o benefício. Tem **a receber** |
| **Regime de origem** | Quem recebeu as contribuições antes. Tem **a pagar** |
| **Certidão (CTC)** | O papel que prova o tempo no outro regime |
| **Estoque** | O atrasado antigo: até 05/05/1999 com o INSS; até 31/12/2020 entre regimes próprios |
| **Fluxo acumulado** | Do fim do estoque até o mês anterior ao deferimento. Pago de uma vez |
| **Fluxo mensal** | O valor de cada mês, dali em diante |
| **Glosa** | O que se pagou depois do óbito e volta |

Base: [Lei 9.796/1999](https://www.planalto.gov.br/ccivil_03/leis/l9796.htm), [Decreto 10.188/2019](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/D10188.htm) e [Portaria MPS 1.400/2024](https://www.gov.br/previdencia/pt-br/assuntos/rpps/legislacao-dos-rpps/portarias/portarias_todas/portaria-mps-no-1-400-de-27-de-maio-de-2024.pdf).

**Prazos:**

| **O quê** | **Prazo** |
|--------------------------------------|--------------------------------------|
| Pedir | Cinco anos depois do registro no Tribunal de Contas. Mês não pedido se perde |
| Analisar | 360 dias em 2024, 2025 e 2026 ([Portaria 3.717/2024](https://www.gov.br/previdencia/pt-br/assuntos/rpps/legislacao-dos-rpps/portarias/portarias_todas/PortariaMPSn3.717de22nov2024.pdf)), e também **de 2027 em diante**, pela Portaria 1.745, de 17/12/2026 ([notícia](https://atlaspublico.com.br/noticias/previdencia-fixa-em-360-dias-a-partir-de-2027-prazo-da-112867)) |
| Atender exigência | 60 dias |
| Pagar | Quinto dia útil do segundo mês seguinte. Outubro venceu em 05/12 |
| Informar o óbito | 45 dias. Depois disso, a devolução é **em dobro** |

Aposentadoria por invalidez de acidente em serviço ou de doença grave **não gera compensação** (Decreto 10.188, art. 2º).

# 3. A conta

**Quatro passos** (Portaria 1.400, arts. 47 a 54):

1. **Proporção:** dias no regime de origem ÷ dias totais.
2. **Renda:** a menor entre o benefício pago e o que ele teria no regime de origem. Nunca abaixo do salário mínimo nem acima do teto.
3. **Valor inicial:** proporção × renda.
4. **Reajuste:** nas datas e nos índices do INSS. O 13º é pago pelos meses do ano.

**Exemplo:** benefício de 8.000,00; no INSS seria de 6.000,00; 4.000 dias de INSS em 10.000.

| **Passo** | **Valor** |
|------------------------------------------|----------------|
| Proporção | 40% |
| Renda, a menor | 6.000,00 |
| **O INSS deve por mês** | **2.400,00** |
| 13º, se foram oito meses no ano | 1.600,00 |
| Pago um mês depois do óbito, informado no prazo | − 2.400,00 |
| O mesmo, informado depois de 45 dias | − 4.800,00 |

**No fim do mês, os dois regimes se acertam pela diferença.** Se temos 100.000,00 a receber e 40.000,00 a pagar, recebemos 60.000,00. Menos de 10,00 passa para o mês seguinte.

# 4. A contabilidade

O dinheiro entra pela diferença, mas **a contabilidade é pelo bruto**, com receita e despesa separadas ([IPC 14](https://www.fazenda.mg.gov.br/governo/contadoria_geral/legislacao/tipolegisl/ipc14.pdf), itens 159 e 160). Contas com o INSS:

| | **A receber** | **A pagar** |
|----------------------|--------------------------|--------------------------|
| Direito ou obrigação | 1.1.3.6.3.03.01 | 2.1.1.2.3.05.01 |
| Resultado | 4.9.9.1.3 | 3.9.9.1.3 |
| Orçamento | Receita 1.9.9.0.03.1.1 | Despesa 3.3.90.98 |

O texto que li é de 2018. O código da receita mudou de formato em 2023, e **precisa ser conferido** na tabela de 2027. O dinheiro recebido só pode pagar benefícios (Decreto 10.188, art. 15).

# 5. A ligação com o Comprev

A Dataprev oferece um serviço para sistemas, com ambiente de teste ([guia](https://www.gov.br/previdencia/pt-br/assuntos/rpps/sistemas/comprev/api-comprev/arquivos/guia-para-acesso-a-api-comprev-v1-0.pdf)). Dá para **abrir, consultar e corrigir** pedidos de aposentadoria e de pensão, e anexar documentos em PDF de até 3 MB. Os nomes dos campos do guia já estão no desenho, com os 18 estados do pedido.

**O que o guia não mostra é o pagamento do mês:** não achei serviço para os valores. O relatório teria de ser importado ou digitado.

A chave é ligada ao **CPF de uma pessoa** do instituto. Ela pede o acesso; o ERP não guarda a senha dela.

# 6. O que muda no dicionário

| **Tabela** | **Para quê** |
|--------------------------------------|--------------------------------------|
| `Cad_Comprev_Entidade` e `Cad_Comprev_Adesao` | Os regimes, com o código de cinco dígitos, e a nossa adesão |
| `Mov_Certidao_Tempo_Contribuicao` e `Mov_Certidao_Tempo_Periodo` | A certidão, emitida ou recebida, e os períodos |
| `Mov_Comprev_Requerimento` | O pedido, nos dois sentidos |
| `_Dependente`, `_Exigencia`, `_Documento` e `_Estado` | O que acompanha o pedido |
| `Mov_Comprev_Competencia` e `_Item` | O acerto do mês, por regime e por pedido |
| `Mov_Comprev_Parcelamento` | O estoque pago em até 180 meses |

| **Nº** | **Regra** |
|------------|------------------------------------------------------------------------|
| **CV1** | Benefício concedido com tempo de outro regime e certidão: o ERP abre a proposta de pedido, um para cada regime de origem |
| **CV2** | Invalidez por acidente em serviço ou doença grave, e a pensão dela, não geram pedido |
| **CV3** | Sem o registro no Tribunal de Contas, o pedido fica em espera, e o ERP cobra a data |
| **CV4** | Cinco anos do registro: avisa com 12, 6 e 1 mês de antecedência |
| **CV5** | Pedido em exigência: 60 dias, com aviso. Só nesse estado o Comprev aceita correção |
| **CV6** | Pedido que recebemos: prazo de análise do ano em que ficou disponível, na ordem de chegada. Atraso custa Selic |
| **CV7** | Antes de deferir, o ERP confere se emitimos a certidão e se o tempo já não foi usado |
| **CV8** | Tempo concomitante não conta. A soma dos regimes de origem não passa do tempo total |
| **CV9** | O ERP calcula, mas **vale o valor do Comprev**. Diferença abre conferência |
| **CV10** | A pensão pede a aposentadoria antes. A data da pensão não é anterior ao fim da aposentadoria |
| **CV11** | Óbito registrado na folha encerra o pedido no mesmo dia, para não devolver em dobro |
| **CV12** | Revisão do benefício recalcula o pedido e avisa o outro regime |
| **CV13** | O título é pela diferença do mês. A contabilidade é pelo bruto, com receita e despesa |
| **CV14** | Mês em que pagamos vence no quinto dia útil do segundo mês seguinte. Não pagar suspende o que o INSS nos deve |
| **CV15** | O dinheiro entra na fonte da previdência e só paga benefício |
| **CV16** | Laudo e capacidade do dependente são dados de saúde, com acesso restrito |

# 7. O que foi testado

- **A conta:** 24 casos certos e 6.000 conferências sorteadas. A parte de cada regime sempre soma o benefício inteiro.
- **Contra documento real:** do relatório de Sorocaba, o vencimento de outubro de 2025, a soma de Porto Feliz e a diferença com o INSS (3.777.364,27 − 151.111,63 = 3.626.252,64).
- **Banco:** a mesma cópia do documento 360, com 3.206 testes certos.

**Como li.** No site oficial: a lei e o decreto. Por leitor de páginas: o manual de consulta e o caderno do INSS, inteiros, e a Portaria 1.400 até o art. 81. Do guia da API, as páginas 1 a 57 e 69 a 81; o resto são listas de municípios e suporte. **Não li** os anexos da Portaria 1.400 nem o texto da Portaria 1.745. As telas dos manuais são imagens. **Nada foi enviado ao Comprev.**

O exemplo da seção 3 é meu. Os documentos não trazem uma conta completa.

# 8. Perguntas (respondidas em 28/12/2026: «seguir com as recomendações»)

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q361-1** | Fazer os dois sentidos: o que temos a receber e o que temos a pagar? | **Sim** |
| **Q361-2** | Começar com o ERP preparando e controlando, e a pessoa digitando no Comprev? | **Sim.** A ligação direta entra quando houver um instituto com a chave da Dataprev |
| **Q361-3** | Havendo diferença, vale o valor do Comprev, e o ERP abre uma conferência? | **Sim** |
| **Q361-4** | Contabilidade pelo bruto e título pela diferença? | **Sim.** É o que a instrução do Tesouro manda |
| **Q361-5** | Benefício antigo não pedido até 31/12/2025: o ERP marca o prazo como vencido, sem descartar, e o jurídico decide? | **Sim.** Pode haver meses recentes que ainda se cobram |
