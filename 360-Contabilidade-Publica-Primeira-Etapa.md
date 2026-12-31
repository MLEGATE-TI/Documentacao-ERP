# Contabilidade Pública, Primeira Etapa — Documento 360

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 3 (**aplicada na revisão 97**; documento 362)*

*Versão 2: você respondeu a Q360-1: «Qualquer um, pode ser prefeituras, ou cameras». O desenho atende os dois, e a seção 5 é nova (D-N958).*

*Pedido seu de 28/12/2026: «Q359-5, tem que ser feita a contabilidade publica» (D-N956).*

# 1. Resposta

**Dá para fazer, e boa parte do ERP serve.** Plano de contas, lançamentos, contas a pagar, bancos, compras, contratos e folha continuam os mesmos. Falta o que só o setor público tem: **orçamento aprovado em lei, empenho, liquidação, restos a pagar, fonte do dinheiro e três contabilidades ao mesmo tempo**.

Dividi em etapas. Esta é a primeira: do orçamento ao resto a pagar, com a matriz que vai ao Tesouro. São **36 tabelas, 339 campos e 27 regras**, num arquivo novo do dicionário (o 22).

**Prefeitura e câmara não compram a mesma coisa.** Cada município só pode ter **um** sistema de contabilidade, o Siafic, contratado pelo Executivo e usado por todos ([Decreto 10.540/2020](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/decreto/D10540.htm), art. 1º, §§ 1º, 3º e 6º; LRF, art. 48, § 6º):

| **Situação** | **O que o ERP faz** |
|--------------------------------|------------------------------------------|
| **A. A prefeitura usa o ERP** | É o sistema oficial do município. **A câmara trabalha dentro dele**, com acesso próprio |
| **B. Só a câmara usa o ERP**, e a prefeitura tem outro sistema | Faz folha, compras, contratos e patrimônio. O empenho é feito **no sistema do município**, e o ERP guarda o número |
| **C. Só a câmara usa o ERP**, e a prefeitura não oferece sistema | Contabilidade completa, **por exceção**, só onde o Tribunal de Contas admite |

**Para vender:** a contabilidade se vende à **prefeitura**. À câmara sozinha, vende-se o resto do ERP.

# 2. O que a lei manda

**A despesa tem uma ordem que não se pula** ([Lei 4.320/1964](https://www.planalto.gov.br/ccivil_03/leis/l4320.htm)):

| **Passo** | **O que é** | **Artigo** |
|----------------|------------------------------------------|------------|
| **Dotação** | A lei do orçamento autoriza o gasto. Muda só por crédito adicional | 40 a 46 |
| **Empenho** | Reserva o valor para um credor. Sem ele não há despesa, e ele não passa do saldo da dotação | 58 a 61 |
| **Liquidação** | Confere que o bem chegou ou o serviço foi feito | 62 e 63 |
| **Pagamento** | Só depois da liquidação, por ordem do ordenador | 62, 64 e 65 |
| **Resto a pagar** | O empenhado e não pago até 31/12 | 36 e 92 |

**A receita** pertence ao ano em que entra, e a despesa, ao ano em que é empenhada (art. 35).

**O dinheiro tem dono.** Recurso vinculado, como o da educação, só paga a sua finalidade, mesmo em outro ano ([LRF](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm), arts. 8º e 50, I). É o controle por **fonte**.

**Três contabilidades em cada fato.** O plano de contas do setor público (PCASP) separa o patrimônio, o orçamento e o controle do dinheiro. Um lançamento não mistura as três ([manual, item 3.5](https://contas.cnt.br/mcasp/3-5-regras-de-integridade-do-pcasp/)).

**O que muda agora.** O Tesouro publicou em 15/12/2026 a **12ª edição do manual (MCASP)**, que vale para 2027 ([Ministério da Fazenda](https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/dezembro/tesouro-nacional-publica-a-12a-edicao-do-manual-de-contabilidade-aplicada-ao-setor-publico)). A parte de benefícios a empregados fica para **2028**. Por isso os roteiros entram com vigência.

**Exigências do sistema** (Decreto 10.540):

- lançamento feito não se altera: corrige-se com outro (art. 5º);
- o mês fecha até o dia **25** do seguinte, os atos do ano até **30 de janeiro** e os ajustes até **30 de março** (art. 6º);
- empenho, liquidação e pagamento na internet até o primeiro dia útil seguinte (arts. 2º, IX, e 7º);
- cada usuário com o seu CPF, e uma unidade não vê a outra (art. 11).

**A matriz de saldos contábeis (MSC)** vai ao Tesouro todo mês, e só o Executivo a envia ([regras de 2026](https://siconfi.tesouro.gov.br/siconfi/pages/public/arquivo/conteudo/2026_Anexo_I_Portaria_STN_642_Regras_Gerais_MSC.pdf)). Cada saldo leva até seis informações: poder, fonte, natureza da receita ou da despesa, função e ano do resto a pagar.

# 3. Exemplo

Um empenho de 100.000,00 de uma escola, na fonte da educação. Foram entregues 60.000,00, liquidados 50.000,00 e pagos 30.000,00:

| **Em 31/12** | **Valor** | **Vira** |
|----------------------------------|----------------|----------------------------------|
| Pago | 30.000,00 | — |
| Liquidado e não pago | 20.000,00 | Resto a pagar **processado** |
| Entregue e não liquidado | 10.000,00 | Não processado, em liquidação |
| Não entregue | 40.000,00 | Não processado, a liquidar, **ou se anula** |

A despesa no resultado é de **60.000,00**, o que foi entregue. A despesa do orçamento é de **100.000,00**, o que foi empenhado. São as duas contabilidades mostrando coisas diferentes, e as duas certas.

# 4. O que o ERP já tem e o que falta

| **Assunto** | **Aproveita** | **Novo** |
|------------------|--------------------------------|--------------------------------|
| **Plano de contas** | O cadastro de contas e as vigências | O que o PCASP tem a mais, por conta |
| **Lançamentos** | Lote, lançamento, saldo e fechamento | Fonte, natureza, dotação e poder em cada lançamento |
| **Orçamento** | Nada: o nosso é gerencial, e este é lei | Lei do orçamento, dotação, crédito adicional e bloqueio |
| **Despesa** | Título, retenção, banco, contrato e nota de entrada | Empenho, liquidação, ordem de pagamento e resto a pagar |
| **Folha** | A folha dos documentos 358 e 359 | O empenho da folha, por dotação |
| **Receita** | Conta bancária e conciliação | Arrecadação por natureza e fonte |

# 5. A câmara

**Pode ter contabilidade própria?** Os Tribunais de Contas não respondem igual:

| **Tribunal** | **Posição** |
|----------------|----------------------------------------------------|
| **Paraná** | Não pode, nem em dificuldade extrema ([Acórdão 1692/2025](https://revista.tce.pr.gov.br/wp-content/uploads/2025/08/12-Acordao-8-N48-2025-2.pdf)) |
| **Mato Grosso** | Pode por exceção, se a prefeitura não oferecer o sistema. O contrato acaba quando ela oferecer ([Resolução de Consulta 5/2024](https://www.tce.mt.gov.br/index.php/conteudo/download/resolucao-de-consulta-no-52024-pv-processo-no-48052-52023/133593)) |

Li também Santa Catarina, só em [notícia](https://www.tcesc.tc.br/radiover/58334): a contratação cabe ao Executivo. **Os outros Estados eu não procurei.**

**Folha, compras, contratos e patrimônio** não fazem parte do Siafic e podem ficar em outro sistema, segundo as [perguntas e respostas](https://pontapora.ms.gov.br/v2/wp-content/uploads/2026/06/perguntas_e_respostas.pdf) do grupo do Tesouro e dos Tribunais de Contas. É o que permite a situação B.

**O dinheiro da câmara** vem da prefeitura, até o dia **20** de cada mês, em doze partes. A sobra do ano volta, ou se abate das primeiras parcelas do ano seguinte ([Constituição](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm), art. 168).

**Os limites da câmara** (Constituição, arts. 29 e 29-A; LRF, art. 20):

| **Limite** | **Quanto** |
|------------------------------|------------------------------------------|
| **Gasto total** | De 7% (até 100 mil habitantes) a 3,5% (acima de 8 milhões) da receita do município no ano anterior. Desde 2025 inclui aposentados e pensionistas |
| **Folha** | 70% da receita da câmara, com os vereadores |
| **Subsídio do vereador** | De 20% (até 10 mil habitantes) a 75% (acima de 500 mil) do subsídio do deputado estadual |
| **Todos os vereadores** | 5% da receita do município |
| **Pessoal** | 6% da receita corrente líquida. A prefeitura tem 54% |

**Exemplo:** município de 80 mil habitantes, receita-base de 60.000.000,00 no ano anterior e orçamento da câmara de 3.600.000,00.

| **Conta** | **Valor** |
|----------------------------------------|------------------|
| Teto do gasto total (7%) | 4.200.000,00 |
| Repasse de cada mês (3.600.000 ÷ 12) | 300.000,00 |
| Teto da folha no ano (70%) | 2.520.000,00 |
| Janeiro, se sobraram 90.000,00 do ano anterior e a sobra não voltou | 210.000,00 |

# 6. As tabelas

| **Grupo** | **Tabelas** |
|--------------------|----------------------------------------|
| **Quem é quem** | `Cad_Orgao_Publico` · `Cad_Siafic_Externo` · `Cad_Unidade_Orcamentaria` · `Cad_Unidade_Gestora` · `Cad_Ordenador_Despesa` |
| **Classificações** | `Cad_Fonte_Recurso` · `Cad_Natureza_Receita` · `Cad_Natureza_Despesa` · `Cad_Programa_Publico` · `Cad_Acao_Publica` · `Cad_Conta_Contabil_Publica` |
| **Orçamento** | `Cad_Loa` · `Cad_Loa_Receita` · `Cad_Dotacao` · `Mov_Credito_Adicional`, com `_Item` e `_Recurso` · `Mov_Dotacao_Bloqueio` · `Cad_Cronograma_Desembolso` |
| **Despesa** | `Mov_Empenho` e `_Movimento` · `Mov_Liquidacao` · `Mov_Ordem_Pagamento` e `_Item` · `Mov_Resto_Pagar` |
| **Receita e terceiros** | `Mov_Receita_Arrecadacao` · `Mov_Extraorcamentario` |
| **Câmara e prefeitura** | `Mov_Repasse_Poder` · `Mov_Siafic_Envio` · `Cad_Limite_Fiscal` · `Mov_Limite_Fiscal` |
| **Contabilização** | `Cad_Roteiro_Contabil_Publico` e `_Partida` · `Mov_Lancamento_Publico` · `Mov_Msc` e `_Linha` |

`Cad_Plano_de_Contas` ganha a finalidade `setor_publico`, e entram as listas de função e de subfunção.

# 7. Regras

| **Nº** | **Regra** |
|------------|------------------------------------------------------------------------|
| **GP1** | Um ente, um Siafic. O ERP só fecha a contabilidade oficial na situação A, ou na C com o ato do Tribunal de Contas |
| **GP2** | Situação B: o ERP **não emite empenho**. Envia o pedido, por serviço, arquivo ou digitação, e guarda o número oficial que volta |
| **GP3** | Uma unidade gestora só vê os próprios dados. A exceção é por perfil, com registro |
| **GP4** | Documento lançado não muda. Correção é reforço, anulação ou estorno |
| **GP5** | Débito igual a crédito em cada natureza de informação, e não só no total |
| **GP6** | O orçamento só abre com a receita igual à despesa e a lei publicada |
| **GP7** | Crédito adicional pede ato, justificativa e a origem do dinheiro. O extraordinário dispensa a origem |
| **GP8** | Empenho não passa do saldo da dotação, já sem os bloqueios. **O ERP impede** |
| **GP9** | Não se liquida mais do que foi entregue, nem se paga mais do que foi liquidado. **O ERP impede** |
| **GP10** | Data do empenho igual ou anterior à da nota e à do serviço. Posterior: o ERP avisa e pede justificativa |
| **GP11** | A conta bancária e o empenho são da mesma fonte. **O ERP impede** |
| **GP12** | Fila de pagamento por data de exigibilidade, em cada fonte e categoria. Furar a fila só nos casos da lei, com justificativa e aviso ao controle interno e ao Tribunal de Contas ([Lei 14.133/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm), art. 141) |
| **GP13** | Retenção e consignação saem do valor do credor e viram dinheiro de terceiro, com prazo de repasse |
| **GP14** | A entrega antes da liquidação reconhece a despesa no resultado e passa o empenho a «em liquidação» |
| **GP15** | A folha gera a proposta de empenho por dotação. O ordenador autoriza |
| **GP16** | Em 31/12, o ERP separa os restos a pagar em três tipos e mostra, por fonte, se há dinheiro para eles |
| **GP17** | Nos últimos oito meses do mandato, o ERP avisa a despesa sem dinheiro no caixa (LRF, art. 42) |
| **GP18** | A disponibilidade de cada fonte é o caixa, menos o que se deve, menos o que está empenhado. O ERP confere todo dia |
| **GP19** | O mês fecha até o dia 25 do seguinte. Depois disso, o sistema não aceita lançamento nele |
| **GP20** | A matriz só sai com o mês fechado, as três naturezas batendo e as informações que cada conta exige |
| **GP21** | Roteiros, contas e classificações têm vigência. Manual novo entra como versão nova |
| **GP22** | Empenho, liquidação, pagamento e receita ficam prontos para o portal da transparência no dia útil seguinte |
| **GP23** | Situação C: pede o ato do Tribunal de Contas do Estado e avisa todo mês que o contrato é provisório |
| **GP24** | Repasse à câmara até o dia 20. Caindo em dia sem banco, antecipa. Crédito aprovado no ano se divide pelos meses que faltam |
| **GP25** | Em 31/12, a sobra da câmara vira valor a devolver, ou a abater das primeiras parcelas |
| **GP26** | O ERP confere todo mês os limites da câmara e, a cada quadrimestre, os de pessoal. Avisa em 90% e em 95% |
| **GP27** | O empenho da câmara só o ordenador dela autoriza, mesmo dentro do sistema da prefeitura |

# 8. O que foi testado

- **Um ano inteiro de um município**, do orçamento ao pagamento do resto no ano seguinte: 26 casos certos, entre eles oito que o ERP tem de recusar.
- **400 anos sorteados**, com 24.400 conferências: as três naturezas fecham, a dotação não estoura e o dinheiro de cada fonte bate.
- **A câmara:** 17 casos certos (faixas de população, repasse, sobra e data) e 3.000 sorteios.
- **Banco:** a cópia gerou o PostgreSQL sem erro, já com os documentos 358, 359 e 361, com 3.224 testes certos. O SQL Server foi só gerado.
- **Medido na cópia:** 1.513 entidades e 17.762 campos.

# 9. O que vem depois

| **Etapa** | **O quê** |
|----------------|------------------------------------------------------|
| **2** | Fechamento do ano e os relatórios: balanços orçamentário, financeiro e patrimonial, variações, fluxo de caixa, RREO (a cada dois meses) e RGF (a cada quatro) |
| **3** | Lançamento de tributos do município, dívida ativa, convênios, precatórios, dívida e adiantamentos |
| **4** | Compra pública da Lei 14.133, que também serve à câmara na situação B, e o arquivo do Tribunal de Contas de cada Estado |

# 10. Como li as fontes

- **No site oficial:** a Lei 4.320, a LRF e o Decreto 10.540 (até o art. 11), nos artigos citados, o art. 141 da Lei 14.133, os arts. 29, 29-A e 168 da Constituição e o art. 7º da Emenda 109.
- **Por leitor de páginas:** as regras da matriz de 2026, inteiras. Também as posições dos Tribunais de Contas. Os lançamentos vêm de um **site particular** que reproduz a 11ª edição do manual, porque o arquivo do Tesouro veio cortado.
- **Não li:** o texto da 12ª edição, o PCASP de 2027 e a planilha da matriz de 2027. Da 12ª edição li só notícias.
- **Repasse à câmara:** as contas 3.5.1.1.2 e 4.5.1.1.2 vêm de um [comunicado do Paraná](https://siafic.fazenda.pr.gov.br/sites/siafic/arquivos_restritos/files/documento/2024-01/comu_n_010_2022_dcg_sefa_repasse_duodecimo.pdf), e a sobra a devolver (2.1.8.9.2.01.07), do [Tribunal de Contas de São Paulo](https://www.tce.sp.gov.br/legislacao/comunicado/procedimentos-contabeis-para-registro-e-regularizacao-saldos-duodecimos). Não achei o lançamento da prefeitura quando a sobra volta.
- **Leitura minha:** antecipar o repasse quando o dia 20 não tem banco, e dividir o crédito novo pelos meses que faltam.
- **De memória, a conferir:** quatro contas dos roteiros (créditos adicionais, crédito bloqueado e valores de terceiros). **Os roteiros entram como provisórios.**

# 11. Perguntas (respondidas em 28/12/2026: «seguir com as recomendações»)

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q360-1** | Quem é o cliente? | **Respondida:** prefeituras e câmaras |
| **Q360-2** | Módulo próprio, no arquivo 22 do dicionário? | **Sim.** Empresa privada nem o instala |
| **Q360-3** | As etapas 2, 3 e 4 nessa ordem? | **Sim** |
| **Q360-4** | O ERP **impede** empenho sem saldo, pagamento sem liquidação e uso de outra fonte, em vez de só avisar? | **Sim.** A lei proíbe os três |
| **Q360-5** | A folha gera a proposta de empenho, e o ordenador autoriza? | **Sim** |
| **Q360-6** | A contabilidade própria da câmara (situação C) só abre com o ato do Tribunal de Contas anexado? | **Sim.** No Paraná, por exemplo, ela é proibida |

**Do que preciso, na pasta `documentos`**, porque não consigo abrir estes arquivos daqui:

- a planilha do **PCASP Estendido 2027**;
- o **leiaute da matriz de 2027** ([planilha do Tesouro](https://cdn.tesouro.gov.br/sistemas-internos/apex/producao/sistemas/thot/arquivos/publicacoes/33495_1895463/anexos/29088_965443/2027_Anexo_II_Portaria_STN_642_Leiaute_MSC_03092026.xlsx));
- a **12ª edição do MCASP**;
- a tabela de **naturezas de receita** e a de **fontes** de 2027.
