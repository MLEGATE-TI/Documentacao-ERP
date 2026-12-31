# Revisão Geral das Definições: o que Ainda Falta — Documento 421

*Mlegate · ERP · 30/12/2026 · versão 2 (**as sete lacunas e os acertos foram aplicados na revisão 117**; documento 422). Decisões D-N1056 e D-N1057. A revisão geral anterior é o documento 332, da revisão 88.*

# 1. Resposta

**Sim, há lacunas. Sete delas atrapalham o uso ou dão valor errado.** As sete já têm desenho pronto e testado numa cópia. Outras nove são funções que faltam e dependem da sua escolha.

| | **Lacuna que recomendo fechar já** | **O que acontece hoje** |
|----|----------------------------------|--------------------------------------------|
| **L1** | **Pedido faturado em mais de uma nota** | Cada nota copia a parcela **inteira** do pedido. O cliente seria cobrado duas vezes |
| **L2** | **O ERP para no embarque** | Não há registro da entrega. A venda vira receita na nota, mesmo com a mercadoria no caminho |
| **L3** | **Transferência entre filiais** | Estava anotada desde a primeira versão do Estoque para «quando a nota existir». A nota existe, e ninguém voltou |
| **L4** | **Documento sem número** | Pedido, cotação, ordem, embarque, inventário, contrato e chamado só têm o código interno do banco |
| **L5** | **Cadastro repetido** | O banco aceita a mesma conta contábil, o mesmo lote ou a mesma unidade de medida duas vezes |
| **L6** | **O que sai e tem de voltar** | Conserto, demonstração, exposição, comodato e industrialização fora saem sem prazo controlado |
| **L7** | **Inventário só por produto** | Quem controla lote ou posição não sabe qual lote faltou |

**O que está firme:** toda referência aponta para algo que existe, nenhum nome se repete, nenhum domínio usado está fora da lista e o banco passa nas 4.219 conferências de gravação.

# 2. Prazo que vence amanhã

**31/12/2026** é o último dia para a empresa escolher, para 2027, tratar a **transferência entre Estados como operação tributada** (Convênio ICMS 109/24, cláusula sexta). A escolha vale o ano todo e no país inteiro. Quem não escolher segue a regra comum: o crédito vai junto com a mercadoria. Quem já escolheu continua, porque renova sozinha.

Em Minas Gerais, o registro é no Siare. **Vale avisar os clientes com filial em outro Estado.**

# 3. As sete, e como ficam

## L1. Parcelas

O título passa a nascer da **parcela da nota**, e não da parcela do pedido.

**Exemplo inventado.** Pedido de R$ 1.200 em três parcelas de R$ 400, entregue em duas vezes:

| | **1ª parcela** | **2ª parcela** | **3ª parcela** | **Total** |
|--------------------|-----------|-----------|-----------|-----------|
| **Hoje**, na primeira nota | 400,00 | 400,00 | 400,00 | 1.200,00 |
| **Hoje**, na segunda nota | 400,00 | 400,00 | 400,00 | 1.200,00 |
| **Novo:** nota de R$ 700 | 233,34 | 233,33 | 233,33 | 700,00 |
| **Novo:** nota de R$ 500 | 166,66 | 166,67 | 166,67 | 500,00 |

- IPI, ICMS-ST e frete fora do pedido entram na primeira parcela, ou em todas, por parâmetro.
- Parcela que já venceu quando a nota sai: vence no dia da emissão, ou ganha o mesmo prazo, por parâmetro. A NF-e recusa vencimento antes da emissão.
- A nota **adiantada** continua com a data do pedido, como você decidiu.
- Na compra, o título passa a seguir as duplicatas da nota do fornecedor, e o ERP avisa se forem diferentes do combinado.

## L2. Entrega

Um registro novo guarda quem recebeu, quando, o que foi aceito, recusado ou avariado, e o canhoto. A recusa abre a devolução e a coleta.

**Na contabilidade,** nota emitida em dezembro com entrega em janeiro sai do resultado de dezembro e volta em janeiro. A Receita diz algo parecido no faturamento antecipado de mercadoria **ainda por produzir**: a receita é da entrega (Cosit 295/2023). Na venda para entrega futura com a mercadoria **já em estoque**, a orientação é outra: a receita é do contrato (Cosit 507/2017, que li num artigo).

## L3. Transferência entre filiais

- Sai com nota, passa pelo **painel da expedição** e fica em trânsito até alguém contar na chegada.
- **ICMS, por Estado:** não há imposto. O crédito que vai é o menor entre o que a origem tomou e a alíquota interestadual sobre o valor. O resto fica na origem.
- **CBS e IBS:** não incidem, com nota emitida (LC 214, art. 6º, II).
- **Sugestão de compra:** o que está a caminho já conta como a receber no destino.

## L4. Número

Cada tipo de documento ganha uma sequência, por filial ou por empresa, com prefixo e recomeço por ano, se quiser. Número cancelado não volta.

## L5. Repetidos

Gravei duas vezes a mesma linha em 35 tabelas, e a mesma conta contábil com dois códigos internos. **O banco aceitou tudo.** A trava nova entra em **76 cadastros e movimentos**.

- **O lote ganha quem o fabricou,** porque dois fornecedores podem usar o mesmo número.
- **Sobram 843 tabelas sem trava.** Em parte delas repetir é normal, como no histórico. Olhei as que têm código, número ou nome. As outras precisam de leitura uma a uma.

## L6. Remessa com volta

Toda nota de remessa abre um controle com prazo, por motivo e por Estado. O ERP avisa antes. Estado sem prazo cadastrado gera aviso, e o ERP não supõe o de outro.

**Correção:** a industrialização fora **já tinha** prazo e controle na facção, desde a revisão 115. O que faltava era o resto. A remessa nova usa a mesma tabela de prazo.

**São Paulo e Minas Gerais, pesquisados** (entram como provisórios):

| **Motivo** | **São Paulo** | **Minas Gerais** |
|----------------------|--------------------------|--------------------------|
| **Conserto** | Sem prazo | 180 dias, até duas prorrogações |
| **Industrialização** | 180 dias, uma prorrogação | 180 dias, até duas prorrogações |
| **Demonstração** | 60 dias | 60 dias |
| **Mostruário** | 180 dias | Não achei |
| **Exposição ou feira** | 60 dias | 60 dias; mais, só com autorização do fisco |
| **Molde e matriz** | Não achei | 180 dias, até duas prorrogações |
| **Comodato e locação** | Sem prazo | Não achei |

Minas Gerais foi lido no site da Fazenda. São Paulo veio **só de sites de terceiros**, porque o oficial não abre daqui: alguém precisa conferir.

## L7. Inventário

A contagem passa a ser por produto, lote e posição.

**Tamanho das sete:** 12 entidades, 140 campos e 55 referências. Com a garantia (documento 420), o dicionário vai a **1.945 entidades, 22.817 campos e 5.843 referências**. O banco foi criado inteiro, com 2.244 tabelas e 4.249 conferências sem falha.

# 4. Funções que faltam

Nenhuma existe no dicionário. Procurei pelo nome e pelo assunto. Algumas ficaram de fora **por escolha**, em revisões antigas.

| | **Função** | **Quem precisa** | **Recomendação** |
|----|----------------------------|------------------------------|------------------------------|
| **F1** | **Ficha de Conteúdo de Importação (FCI).** O ERP só guarda o número dela | **Obrigatória** para a indústria que usa insumo importado e vende para outro Estado | **Fazer primeiro** |
| **F2** | **Qualidade:** não conformidade, ação corretiva e nota do fornecedor. Hoje só há aprovado ou reprovado | Montadora, química, quem tem ISO 9001 | Segundo |
| **F3** | **Requisição de compra.** Existe o pedido ao almoxarifado, e falta o caminho até a compra | Empresa em que quem pede não é quem compra | Segundo |
| **F4** | **Adiantamento e prestação de contas** de viagem e de caixa pequeno | Quase toda empresa. No setor público já existe | Segundo |
| **F5** | **Relacionamento com o cliente:** oportunidade, visita, tarefa e meta de venda. O módulo se chama CRM e começa na cotação | Quem tem equipe de vendas | Terceiro |
| **F6** | **Frota:** motorista e habilitação, abastecimento, multa e licenciamento | Quem entrega com caminhão próprio. A rota sugerida já pede o motorista | Terceiro |
| **F7** | **Seguros da empresa:** apólice, vencimento e sinistro | Quase toda empresa | Terceiro, simples |
| **F8** | **Contagem de estoque aos poucos,** pelos itens de maior valor | Quem não para para inventário | Junto com a L7, se quiser |
| **F9** | **Prazo de resposta do chamado** no portal | Quem atende por contrato | Terceiro |

# 5. Acertos menores

Entram junto, se você aprovar:

- **Quatro textos** citam campo ou cadastro que não existe mais (arquivos 03, 05, 07 e 10).
- **Textos antigos** ainda dizem que o setor imobiliário e os eventos do eSocial estão fora do desenho. Os dois já foram feitos.
- **22 listas** (20 de energia e gás, 2 do RH) não dizem os valores aceitos, e o banco grava qualquer coisa. Já apareciam na revisão geral anterior.
- **O bloqueio de estoque por produto,** sem local, valia para todas as empresas. Ganha a filial.
- **A devolução** só guardava o número da nota digitado. Passa a apontar para a nota.
- **O documento 306** (pendências por responsável) parou em 09/12 e engana quem lê. Recomendo arquivar: o 38 e o 188 estão em dia.
- **A Q307-1 ficou sem resposta** e sumiu do 38: a contratação cria o compromisso no orçamento dos meses seguintes? Recomendo que sim.

# 6. Perguntas para você

| **Nº** | **Pergunta** | **Recomendação** |
|--------|------------------------------------------|------------------------------------------|
| Q421-1 | Fecho as sete lacunas (L1 a L7) na revisão 117, junto com a garantia? | **Aprovada em 30/12/2026.** **Sim** |
| Q421-2 | Pedido em várias notas: cada nota leva uma parte de **todas** as parcelas? | **Aprovada em 30/12/2026.** Sim, como parâmetro. A outra opção enche as primeiras antes |
| Q421-3 | Parcela já vencida quando a nota sai: vence **no dia da emissão** ou ganha o mesmo prazo do pedido? | **Aprovada em 30/12/2026.** Dia da emissão, como parâmetro |
| Q421-4 | Na contabilidade, a venda vira receita na **entrega** ou no **embarque**? | **Aprovada em 30/12/2026.** Entrega, como parâmetro por empresa |
| Q421-5 | Pesquiso os prazos de remessa de cada Estado, começando por São Paulo e Minas Gerais? | **Aprovada em 30/12/2026.** Sim |
| Q421-6 | Das funções F1 a F9, quais entram, e em que ordem? | **Aprovada em 30/12/2026.** F1; depois F2, F3 e F4; o resto quando houver cliente |
| Q421-7 | A contratação cria o compromisso no orçamento (Q307-1)? | **Aprovada em 30/12/2026.** Sim |
| Q421-8 | Aprova os acertos menores e arquivar o documento 306? | **Aprovada em 30/12/2026.** Sim |

# 7. Como revisei, e até onde

- **Por programa,** nos 16 arquivos: nomes citados, chaves, listas, ligação de cada movimento com a empresa e repetição.
- **No texto,** busquei tudo o que dizia «fora do escopo», «ponto de atenção», «extensão futura» e parecidos nos 16 arquivos. Foi assim que achei a L3.
- **No banco,** com gravações reais no PostgreSQL. SQL Server e Oracle continuam sem teste meu.
- **Não li o dicionário linha a linha.** Regra errada, mas bem escrita, não aparece aqui.
- **A conta das parcelas** passou em 20.000 pedidos sorteados. Das 14 falhas que plantei, 13 foram pegas; a outra não muda a conta.

# 8. Fontes

- [Convênio ICMS 109/24](https://www.normaslegais.com.br/legislacao/convenio-icms-109-2024.htm); [cartilha de Minas Gerais](https://www.fazenda.mg.gov.br/empresas/legislacao_tributaria/orientacao/2025.01.16_Cartilha_Remessa_M_Titular.pdf), de janeiro de 2025
- [LC 214, art. 6º](https://www.planalto.gov.br/ccivil_03/LEIS/LCP/Lcp214compilado.htm)
- [Cosit 295/2023](https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-295-2023.htm); [artigo sobre a Cosit 507/2017](https://www.tributodevido.com.br/portal/reconhecimento-de-receitas-em-vendas-para-entrega-futura/)
- [Convênio ICMS 38/13, da FCI](https://www.normasbrasil.com.br/norma/convenio-38-2013_254622.html)
- [Anexo IX do RICMS de Minas Gerais](https://www.fazenda.mg.gov.br/empresas/legislacao_tributaria/ricms_2023_seco/anexoix2023_2.html)
- [Parcelas na NF-e](https://buscadorncm.com.br/nfe/tags-xml/dup) (site de terceiro)

*Mlegate · Alberto Beyeler · Dezembro de 2026*
