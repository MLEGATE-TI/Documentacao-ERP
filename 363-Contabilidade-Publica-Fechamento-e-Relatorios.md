# Contabilidade Pública, Segunda Etapa: Fechamento do Ano e Relatórios — Documento 363

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 3 (**aplicada na revisão 98**; documento 364)*

*Versão 2: você escreveu «seguir com as recomendacoes». As seis perguntas ficam como recomendado (D-N961).*

*Vem da Q360-3, que você aprovou: «seguir com as recomendações, consolidar e proximo passo» (D-N960). Continua o documento 360.*

# 1. Resposta

A primeira etapa registra os fatos. **Esta fecha o ano e entrega o que a lei manda publicar.** São **13 tabelas, 124 campos e 16 regras**, no arquivo 22.

| **O que sai** | **Quando** | **Quem assina** |
|------------------------------------|--------------------------|--------------------------|
| **Demonstrações contábeis**: orçamentário, financeiro, patrimonial, variações e fluxo de caixa | Uma vez por ano | Prefeito e contador (leitura minha) |
| **RREO**, o relatório do orçamento | A cada dois meses | Prefeito |
| **RGF**, o relatório de gestão fiscal | A cada quatro meses | **Cada Poder o seu:** o prefeito e a mesa da câmara |
| **Matriz de saldos** | Todo mês, e mais uma de encerramento | — |
| **DCA**, as contas do ano | Uma vez por ano | Prefeito e contador |

**São 23 prazos por ano.** Atrasar as contas do ano, o RREO ou o RGF corta transferências voluntárias e novos empréstimos ([LRF](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm), arts. 51 a 55).

**Uma regra nova começa em 1º de janeiro de 2027.** Se em 31/12 o caixa não cobre os restos a pagar, o Poder fica **proibido de dar ou ampliar benefício de imposto**. Depois de dois anos seguidos, também não pode dar aumento, criar cargo nem mudar carreira que aumente a despesa (LRF, art. 41-A). Por isso o ERP mostra essa conta o ano inteiro, e não só no fim.

# 2. O que a lei manda

| **Entrega** | **Prazo** | **Base** |
|------------------------------|--------------------------------------|--------------------|
| RREO | 30 dias depois de cada bimestre | LRF, art. 52 |
| RGF | 30 dias depois de cada quadrimestre | LRF, art. 55, § 2º |
| Matriz do mês | Último dia do mês seguinte | [Portaria STN 642](https://siconfi.tesouro.gov.br/siconfi/pages/public/arquivo/conteudo/PORTARIA_N_642_DE_20_DE_SETEMBRO_DE_2019.pdf), art. 8º |
| Matriz de encerramento | Fim de março | [Regras de 2026](https://siconfi.tesouro.gov.br/siconfi/pages/public/arquivo/conteudo/2026_Anexo_I_Portaria_STN_642_Regras_Gerais_MSC.pdf) |
| DCA | **30 de abril**, para município e Estado | LRF, art. 51, § 1º |

- **Município com menos de 50 mil habitantes** pode publicar o RGF por semestre (LRF, art. 63). Perde a opção, na prática, se passar do limite de pessoal ou de dívida.
- **O modelo de 2027 é novo.** A 16ª edição do manual dos relatórios (MDF) saiu em 29/10/2026 e vale a partir de 2027 ([Tesouro](https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/manuais/manual-de-demonstrativos-fiscais-mdf)). Ela inclui o IBS e muda os anexos da saúde e da educação ([resumo](https://libertas-mg.com.br/portaria-stn-mf-no-3-209-aprova-a-16a-edicao-do-mdf-manual-de-demonstrativos-fiscais/)).
- **O Tesouro monta o rascunho** dos relatórios com a matriz de saldos. Quem mudar um valor tem de justificar (Portaria 642, art. 9º).
- **O Comprev diminui a receita que serve de base aos limites.** A compensação recebida sai da receita corrente líquida (LRF, art. 2º, IV, c).

# 3. Exemplo

Um município, no fim do ano. Todos os números saem das contas:

| **Orçamento** | **Valor** |
|------------------------------|------------------|
| Receita realizada | 1.280.000,00 |
| Despesa empenhada | 1.290.000,00 |
| Despesa liquidada | 1.150.000,00 |
| Despesa paga | 1.100.000,00 |
| **Déficit do orçamento** | **− 10.000,00** |

**O dinheiro de cada fonte em 31/12:**

| | **Livre** | **Educação** | **Total** |
|------------------------------|----------------|----------------|----------------|
| Caixa | 328.000,00 | 10.000,00 | 338.000,00 |
| Restos processados e valores de terceiros | 48.000,00 | 20.000,00 | 68.000,00 |
| Restos não processados a liquidar | 130.000,00 | 0,00 | 130.000,00 |
| **Sobra ou falta** | **150.000,00** | **− 10.000,00** | **140.000,00** |

**O total engana.** Sobram 140.000,00, mas a educação deve 10.000,00 que não tem. O dinheiro livre pode cobrir a falta; o contrário, não. O ERP mostra fonte por fonte.

Três resultados diferentes, e todos certos:

| **Resultado** | **Valor** | **O que mede** |
|------------------------------|------------------|------------------------------|
| Do orçamento | − 10.000,00 | Arrecadado menos empenhado |
| Financeiro | 140.000,00 | Caixa menos o que se deve e o que está empenhado |
| Patrimonial | 350.000,00 | Aumento do patrimônio, com os 250.000,00 de obras |

# 4. Como o ERP faz

**O fechamento tem sete passos, nesta ordem:**

1. Rever os empenhos: o que não vai ser entregue se anula.
2. Inscrever os restos a pagar, conferindo o dinheiro de cada fonte.
3. Acertar a sobra da câmara.
4. Apurar o resultado.
5. Encerrar o orçamento.
6. Abrir o ano novo.
7. Passar as fontes para «ano anterior».

**Os relatórios são cadastro, e não programa.** Cada modelo tem linhas, colunas e as contas que somam em cada uma, com vigência. Quando o Tesouro muda o manual, entra um modelo novo, e o relatório antigo continua como foi publicado.

**Antes de assinar, o ERP confere.** São 13 igualdades. As principais:

- a receita e a despesa são as mesmas nos dois balanços;
- empenhado menos liquidado é o resto não processado; liquidado menos pago, o processado;
- o caixa é igual no financeiro, no patrimonial e no fluxo;
- o ativo é igual ao passivo mais o patrimônio;
- o superávit é a soma das fontes.

**A câmara** faz o próprio RGF, com a despesa de pessoal e, no último, o caixa e os restos a pagar (LRF, art. 55, § 1º). Os outros relatórios saem pela prefeitura.

# 5. O que muda no dicionário

| **Grupo** | **Tabelas** |
|--------------------|----------------------------------------|
| **Modelos** | `Cad_Demonstrativo_Publico`, com `_Coluna` e `_Regra` · `Cad_Conferencia_Publica` |
| **Fechamento** | `Mov_Encerramento_Exercicio` · `Mov_Disponibilidade_Caixa` · `Mov_Receita_Corrente_Liquida` · `Cad_Meta_Fiscal` |
| **Emissão** | `Mov_Demonstrativo_Publico`, com `_Valor`, `_Nota` e `_Assinatura` · `Mov_Conferencia_Publica` |

**O que já existe e se aproveita:** as linhas usam `Cad_Estrutura_Demonstrativo`, a mesma da DRE e do balanço da empresa. Os prazos usam `Mov_Obrigacao_Prazo_Empresa`, e a assinatura, `Mov_Assinatura`. `Cad_Loa` ganha um campo, o da opção por semestre.

| **Nº** | **Regra** |
|------------|------------------------------------------------------------------------|
| **GP28** | O fechamento segue os sete passos. Desfazer um passo desfaz os seguintes, com registro |
| **GP29** | Empenho sem entrega e sem dinheiro na fonte não vira resto a pagar sozinho: o ERP lista, e o ordenador anula ou justifica |
| **GP30** | A disponibilidade é por fonte e por Poder. O total nunca esconde a fonte negativa |
| **GP31** | A conta do art. 41-A roda todo mês, com a projeção até 31/12. O ERP avisa quando faltar dinheiro |
| **GP32** | Fonte vinculada não cobre outra. O recurso livre pode cobrir, por ato do ordenador |
| **GP33** | A receita corrente líquida soma o mês e os onze anteriores. O mês fechado não muda |
| **GP34** | Pessoal acima do limite: um terço do excesso sai no primeiro quadrimestre e o resto no segundo. O ERP mostra o valor (LRF, art. 23) |
| **GP35** | Fim do bimestre com receita abaixo da meta: o ERP calcula a limitação de empenho e avisa os 30 dias (LRF, art. 9º) |
| **GP36** | O relatório nasce em rascunho, sai das contas e guarda cada valor |
| **GP37** | Valor mudado à mão pede justificativa e nota explicativa |
| **GP38** | Conferência que não fecha impede assinar. O rascunho sai assim mesmo, com o erro marcado |
| **GP39** | Relatório publicado não muda. Correção é versão nova, com o motivo |
| **GP40** | No consolidado do ente, sai o que é entre os próprios órgãos |
| **GP41** | A matriz de encerramento começa com o saldo final da de dezembro. Os restos a pagar entram na de dezembro |
| **GP42** | Situação B: a despesa de pessoal do RGF da câmara é conferida com a folha do ERP |
| **GP43** | Os prazos do ano nascem em janeiro, por órgão, com aviso 15 e 5 dias antes |

# 6. O que foi testado

- **O exemplo e os prazos:** 37 casos certos.
- **500 anos sorteados** de um município com três fontes e restos do ano anterior, com 14.062 fatos. As 13 igualdades fecharam em todos.
- **Banco:** a cópia gerou o PostgreSQL sem erro, com 3.252 testes certos. O SQL Server foi só gerado.
- **Medido na cópia:** 1.526 entidades e 17.886 campos (hoje, 1.513 e 17.762).

# 7. Como li as fontes

- **No site oficial:** a LRF, nos artigos citados.
- **Por leitor de páginas:** a Portaria 642 e as regras da matriz, inteiras. As regras do [RREO](https://siconfi.tesouro.gov.br/siconfi/pages/public/arquivo/conteudo/2026_Regras_Gerais_e_Instrucoes_de_preenchimento_RREO.pdf) e da [DCA](https://siconfi.tesouro.gov.br/siconfi/pages/public/arquivo/conteudo/2026_Regras_Gerais_e_Instrucoes_de_preenchimento_DCA_2025.pdf), só a primeira parte.
- **As linhas dos balanços** vêm de uma [apresentação do Tesouro de 2015](https://www.tce.mt.gov.br/conteudo/download/stn-demonstracoes-contabeis-aplicadas-ao-setor-publico-dcasp/50172) e do [manual do Paraná](https://siafic.fazenda.pr.gov.br/sites/siafic/arquivos_restritos/files/documento/2024-07/manual_dcasp_2021.pdf). São antigos. Servem para desenhar as tabelas, e **não para carregar os modelos**.
- **Não li:** a 16ª edição do MDF, a 12ª do MCASP e as regras do RGF. Por isso **os modelos não entram com carga agora**.
- **Leitura minha:** o recurso livre pode cobrir a falta de uma fonte vinculada (GP32); a lei só diz que o vinculado não muda de finalidade.
- **A conferir:** o prazo da matriz de encerramento, porque o texto oficial fala em «dados de 2024» com data de 2026; e o da DCA dos Estados, que na Portaria 642 ainda é 31 de maio.

# 8. Perguntas (aprovadas como recomendado em 28/12/2026)

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q363-1** | Conferência que não fecha **impede** a assinatura, e o rascunho sai assim mesmo? | **Sim** |
| **Q363-2** | Empenho sem dinheiro na fonte em 31/12: o ERP lista, e o ordenador decide? | **Sim.** Anular sozinho seria decidir por ele |
| **Q363-3** | Os modelos entram como cadastro com vigência, e a carga espera os manuais de 2027? | **Sim** |
| **Q363-4** | O ERP gera os arquivos, e a pessoa envia e homologa no Siconfi com o certificado dela? | **Sim** |
| **Q363-5** | Valor mudado à mão só com justificativa e nota? | **Sim.** A Portaria 642 exige |
| **Q363-6** | A conta do art. 41-A roda todo mês, com projeção? | **Sim.** A regra vale já em 2027 |

**Do que preciso, na pasta `documentos`:** a **16ª edição do MDF** e as **regras do RGF** no Siconfi, além dos arquivos de 2027 já pedidos (PCASP, matriz, MCASP, fontes e naturezas).
