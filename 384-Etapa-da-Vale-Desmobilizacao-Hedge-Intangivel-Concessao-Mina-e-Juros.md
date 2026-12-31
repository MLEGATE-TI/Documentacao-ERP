# Etapa da Vale: Desmobilização, Hedge, Intangível, Concessão, Mina e Juros da Obra — Documento 384

*Mlegate · ERP · Dicionário de dados · 29/12/2026 · versão 2 (**aplicada na revisão 107**; documento 385)*

*É a etapa 3 do documento 371, o próximo passo depois da revisão 106 (D-N992).*

# 1. Resposta

**Nenhum dos seis temas funciona hoje no ERP.** Procurei no dicionário inteiro. Achei só três pontas soltas:

- O projeto já pode terminar em **intangível** (regra PJ15), mas não há onde cadastrar esse bem.
- O tipo de depreciação já prevê **unidades produzidas** como valor futuro.
- O estoque inicial da CBS já conhece o bem de **concessionária**, só para negar o crédito.

| **Tema** | **O que o ERP passa a fazer** | **Tabelas novas** |
|------------------|----------------------------------------------------|----------|
| **Desmobilização** | Guarda o custo futuro de fechar e recuperar, a valor de hoje, e refaz a conta todo ano | 3 |
| **Hedge** | Liga o contrato de proteção ao que ele protege e separa o que vai ao resultado | 4 |
| **Intangível** | Usa o mesmo cadastro e o mesmo motor do imobilizado | 1 |
| **Concessão** | Separa o que é da empresa do que volta ao governo no fim | 3 |
| **Mina** | Calcula a exaustão pela produção e separa o estéril que vira ativo | 4 |
| **Juros da obra** | Soma ao custo os juros do período de construção | 1 |

São **16 tabelas**, numa estimativa. A economia vem de aproveitar o que já temos: depreciação, imposto diferido, subconta e lançamento.

**Serve também para outras empresas:** a CAIXA Cartões tem intangível (software). Qualquer fábrica que constrói tem juros da obra.

# 2. Desmobilização

É o gasto para fechar a mina, desfazer a barragem ou recuperar a área. A empresa registra a dívida **no dia em que a obrigação nasce**, e não quando paga ([ICPC 12](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/ICPC_12_Rev_13.pdf)).

**Exemplo:** vai custar 1.000.000,00 daqui a 10 anos, com taxa de 8% ao ano.

| **Momento** | **O que acontece** | **Valor** |
|------------------------|--------------------------------------------|----------------|
| Início | Entra no custo do ativo e na dívida | 463.193,49 |
| Ano 1 | Depreciação (um décimo) | 46.319,35 |
| Ano 1 | Juros da dívida, na despesa financeira | 37.055,48 |
| Fim do ano 1 | Dívida | 500.248,97 |
| A taxa cai para 7% | Dívida nova, com 9 anos pela frente | 543.933,74 |
| Diferença | Aumenta o ativo, e **não** a despesa | 43.684,77 |

- **Quando a dívida cai** mais do que o ativo vale, a sobra vai ao resultado.
- **Depois que o ativo acabou**, toda mudança vai direto ao resultado. É o caso da barragem parada (leitura minha).
- **Imposto de renda:** nada é dedutível antes de **gastar** ([Lei 12.973](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12973.htm), art. 45). O ERP soma de volta os juros e a parte da depreciação, e controla o imposto diferido.
- **PIS e Cofins:** o gasto depois que a mina acabou **não dá crédito** (Cosit 193/2024, pelo [resumo de um escritório](https://jba.adv.br/02-07-2024-alerta-tributario/)).

# 3. Hedge

É o contrato que protege a empresa do dólar, dos juros ou do preço do minério. A regra é o [CPC 48](https://www.normasbrasil.com.br/norma/resolucao-76-2022_429142.html), capítulo 6.

**Sem documento assinado no início, não há contabilidade de hedge** (item 6.4.1). O ERP exige o documento antes de ligar a proteção.

| **Tipo** | **Protege** | **O ganho ou a perda do contrato** |
|--------------------|--------------------------|--------------------------------|
| **Valor justo** | Algo que já está no balanço, ou um contrato fechado | Resultado, junto com a variação do que foi protegido |
| **Fluxo de caixa** | Uma venda, compra ou juro futuro | Patrimônio, até a venda acontecer |
| **Investimento no exterior** | A participação lá fora | Patrimônio, até vender a participação |

**Exemplo de fluxo de caixa:** a empresa vai vender em dólar e vendeu dólar a termo.

| **Até agora** | **Valor** |
|----------------------------------------------------|----------------|
| Perda no contrato | 100.000,00 |
| Ganho na venda futura | 90.000,00 |
| **Vai ao patrimônio** (o menor dos dois) | **90.000,00** |
| **Vai ao resultado** (o que não protegeu) | **10.000,00** |

- **O ERP não calcula o valor justo.** Recebe o número do banco ou da tesouraria, como já faz no teste do ágio, e calcula a divisão.
- **Imposto de renda:** a marcação a mercado só conta na **liquidação**, e precisa de subconta. Sem a subconta, o ganho paga na hora e a perda se perde (Lei 12.973, arts. 13 e 14). Ajuste diário de futuro não é liquidação ([Regulamento do IR](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/decreto/d9580.htm), art. 391).
- **Perda sem limite só no hedge.** Fora dele, a perda só abate até o ganho do mesmo tipo de operação ([Lei 8.981](https://www.planalto.gov.br/ccivil_03/leis/l8981.htm), arts. 76 e 77).
- **PIS e Cofins:** zero no hedge de bolsa ou de balcão organizado ligado à atividade ([Decreto 8.426](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/decreto/d8426.htm), art. 1º, § 4º). Vale enquanto existirem PIS e Cofins: 28/02/2027 no ERP, data ainda **provisória** (depende do STF).
- **CBS e IBS:** o ganho só entra se o contrato foi feito **fora do preço de mercado** para esconder o valor de uma operação ([LC 214](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm), art. 12, § 6º).

# 4. Intangível

Software, licença, marca comprada, direito de lavra e concessão. **Proponho o mesmo cadastro do imobilizado**, com um campo que diz a natureza do bem. A amortização, a perda de valor e a baixa já funcionam ali.

| **Regra** ([CPC 04](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_04_R1_rev_14.pdf)) | **No ERP** |
|--------------------------------------------|------------------------------------|
| **Pesquisa** é sempre despesa | O projeto separa a fase de pesquisa |
| **Desenvolvimento** só vira ativo com seis condições | Uma lista de conferência, com data e quem aprovou |
| Marca e lista de clientes **criadas em casa** nunca viram ativo | O ERP barra |
| Prazo: o menor entre o uso e o contrato | Data do fim do direito |
| Prazo indefinido: não amortiza e testa todo ano | O campo já existe. Falta o aviso |

**Imposto de renda:** a amortização é dedutível (Lei 12.973, art. 41). O gasto com inovação pode ser deduzido **já no ano em que ocorre** e somado de volta depois (art. 42).

# 5. Concessão

O trilho da Estrada de Ferro Vitória a Minas não é da Vale: volta ao governo em 2057. Por isso é **intangível**, e não imobilizado ([demonstrações da ferrovia](https://vale.com/documents/d/guest/df-efvm-2t25-vf)). O que não volta fica no imobilizado.

| **Como a empresa recebe** ([ICPC 01](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/ICPC_01_R1_rev_14.pdf)) | **O que vai ao balanço** |
|--------------------------------------------|------------------------------------|
| Cobra do usuário (pedágio, frete) | Intangível |
| O governo garante o valor | Conta a receber |
| Os dois | Separa as partes |

- **Outorga e investimento obrigatório:** viram dívida a valor de hoje, contra o intangível. Na ferrovia, eram R$ 10,9 bilhões em 30/06/2025.
- **Obra na concessão** é receita de construção, com custo e margem.
- **Manutenção obrigatória** (recapear, trocar trilho) é provisão, medida todo ano.
- **Imposto de renda:** o lucro da obra pago com intangível só é tributado conforme o intangível é amortizado (Lei 12.973, art. 35). No presumido, essa receita não entra na base (art. 44).

# 6. Mina

**Exaustão:** o custo da mina vira despesa pela **produção**, e não pelo tempo.

> 50.000.000,00 de custo ÷ 10.000.000 t de reserva = 5,00 por tonelada. Com 100.000 t no mês, a exaustão é de **500.000,00**.

No imposto, vale a produção ou o prazo da concessão, sempre sobre o custo de compra ou de pesquisa (Regulamento do IR, art. 336). **Água mineral não tem exaustão** no imposto (§ 3º).

**Estéril:** é a terra que se tira para chegar ao minério. O que passa do previsto abre caminho para a produção futura e vira ativo ([ICPC 18](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/ICPC_18_rev_14.pdf)).

| **Mês, numa área que prevê 2 t de estéril por t de minério** | **Toneladas** | **Valor** |
|----------------------------------------------------|------------|----------------|
| Minério produzido | 100.000 | |
| Estéril retirado, a 10,00 por tonelada | 260.000 | 2.600.000,00 |
| Previsto (100.000 × 2): vai ao **estoque** | 200.000 | 2.000.000,00 |
| Acima do previsto: vira **ativo** | 60.000 | 600.000,00 |

Esse ativo se gasta pela produção **daquela área**, e não da mina toda.

**CFEM**, a compensação que a mineradora paga: 3,5% no ferro, 1,5% no ouro, 3% em bauxita, manganês, nióbio e sal-gema, 2% no diamante e nos demais, 1% em pedra e areia de construção e em água mineral ([Lei 8.001](https://www.planalto.gov.br/ccivil_03/leis/l8001.htm), anexo). O ERP não calcula hoje.

| **Situação** (art. 2º) | **Base da CFEM** |
|------------------------|------------------------------------------------------|
| **Venda** | Receita, sem os tributos da venda |
| **Consumo próprio** | Preço corrente do minério, ou um valor de referência |
| **Exportação** | No mínimo, o preço parâmetro da Receita. Sem ele, o valor de referência |

# 7. Juros da obra

Os juros pagos enquanto a obra está em andamento entram no custo dela ([CPC 20](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_20_R1_rev_14.pdf)). Vale para obra demorada.

**Exemplo de um ano:** a obra tem 6.000.000,00 gastos, em média.

| **Parte** | **Conta** | **Valor** |
|------------------------|------------------------------------------|----------------|
| Empréstimo feito para a obra | 2.000.000 a 9%, menos 20.000 que renderam no banco | 160.000,00 |
| Dívidas gerais | Os outros 4.000.000 a 11%, a taxa média da empresa | 440.000,00 |
| **Soma ao custo** | Nunca mais do que os juros pagos no ano | **600.000,00** |

- **Obra parada por muito tempo:** para de somar.
- **Obra pronta:** para de somar, por parte, se cada parte já pode ser usada.
- **Imposto de renda:** a empresa escolhe. Deixa no custo, ou deduz na hora e soma de volta com a depreciação (Decreto-Lei 1.598/1977, art. 17, §§ 1º e 3º).

# 8. O que muda no dicionário

| **Onde** | **O quê** |
|------------------------|------------------------------------------------------|
| **Cadastro do imobilizado** | Natureza (imobilizado, intangível, direito mineral, bem da concessão), data do fim do direito e a área da mina |
| **Tipo de depreciação** | Entra o cálculo já previsto: **unidades produzidas** |
| **Imposto diferido** | Quatro origens novas: desmobilização, hedge, concessão e juros da obra |
| **Empréstimo** | A obra que ele financia |

**Fica para a etapa 4:** pós-emprego, segmentos, partes relacionadas, lucro por ação e o manual da ANTT.

# 9. Como li as fontes

- **Direto no texto:** as leis e os decretos, no Planalto, nos artigos citados; e o CPC 48, itens 6.4.1 a 6.5.16, em cópia de site privado. Essa resolução já foi substituída por outra. Falta comparar com o texto vigente da CVM.
- **Inteiros, por programa, no site da CVM:** ICPC 12, 13 e 18 e CPC 20.
- **Em parte:** o CPC 04 (as seis condições e os prazos vieram de resumo) e a ICPC 01 (sem os últimos exemplos).
- **Ferrovia:** as demonstrações do primeiro semestre de 2025. É a mais nova que abri.
- **Não li:** as notas contábeis da Vale. Não sei a taxa, o saldo nem os hedges dela. Os exemplos são meus.
- **Não abriram:** as soluções de consulta no site da Receita. A Cosit 193/2024 veio de resumo.

# 10. Perguntas

*Todas aprovadas em 29/12/2026, pela recomendação (D-N993). O que mudou na aplicação está no documento 385, seção 3.*

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q384-1** | Entra a desmobilização, com a conta refeita em cada balanço anual e quando algo mudar? | **Sim** |
| **Q384-2** | O hedge fica com o valor justo informado, e não calculado? | **Sim.** O ERP divide o resultado e exige o documento |
| **Q384-3** | O intangível usa o mesmo cadastro do imobilizado? | **Sim.** Evita duplicar o motor de depreciação |
| **Q384-4** | Entra a concessão, com os três modelos? | **Sim** |
| **Q384-5** | Entra a mina: exaustão pela produção e estéril por área? | **Sim** |
| **Q384-6** | Entra o cálculo da CFEM? | **Sim.** É obrigação do dia a dia de qualquer mineradora. Falta ler como a agência de mineração define o valor de referência |
| **Q384-7** | Juros da obra: quem escolhe o tratamento no imposto? | **A empresa**, por obra |
| **Q384-8** | A empresa que usa a norma de PME fica de fora? | **Sim.** Cada tema é ligado por empresa e nasce desligado |
| **Q384-9** | Depois, a etapa 4 do documento 371? | **Sim** |
