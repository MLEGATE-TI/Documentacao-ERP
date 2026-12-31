# Etapa 5: Custos Públicos, Consórcios e Roteiros do Tesouro — Documento 390

*Mlegate · ERP · Dicionário de dados · 29/12/2026 · versão 2 (**aplicada na revisão 109**; documento 391)*

*É a etapa 5 do documento 371 (Q386-9). Só se instala em cliente do setor público.*

# 1. Resposta

**O ERP ainda não tem nenhum dos três temas.** Proponho cerca de **24 tabelas**, sem criar outro centro de custo nem outro cadastro de rateio: os que existem servem.

| **Tema** | **O que o ERP passa a fazer** | **Tabelas** |
|--------------------|--------------------------------------------------|----------|
| **Custos** | Diz quanto custa cada escola, posto e aluno, e confere com a contabilidade | 11 |
| **Consórcio** | Controla o contrato de rateio, a prestação de contas e a parte de cada município | 9 |
| **Venda de créditos e depósitos judiciais** | Calcula limites, prazos e lançamentos | 4 |

**Custo é obrigação.** A [LRF](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm) (art. 50, § 3º) manda manter sistema de custos. A [NBC TSP 34](https://www.legisweb.com.br/legislacao/?id=424130) vale desde 01/01/2024. O [Decreto 10.540](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/decreto/D10540.htm) exige que o sistema oficial acumule por centro de custo (art. 4º, § 9º).

# 2. Custo do serviço público

## 2.1. O padrão novo

Em novembro de 2026 saiu o [Guia de Custos](https://s3-cte-custos.irbcontas.org.br/ctecustos/2026/11/GCSP-IRB-V_19.pdf), do Instituto Rui Barbosa com o Tesouro. Ele **não é obrigatório**, mas o CFC já [recomendou o uso a todos os Tribunais de Contas](https://cfc.org.br/noticias/cfc-assina-recomendacao-para-implementacao-do-guia-de-custos-para-o-setor-publico/). **Proponho seguir o Guia.**

## 2.2. O que é custo

O custo nasce quando o recurso é **usado**, e não quando é empenhado ou pago (NBC TSP 34, item 23).

> Comprou 60.000,00 de merenda e consumiu 30.000,00 no mês: o custo do mês é **30.000,00**.

O Guia separa toda conta de despesa patrimonial (as contas 3 do plano) em cinco grupos, e a soma tem de bater com o balanço:

| **Grupo** | **Exemplo** | **Vai para a escola ou o posto?** | **Valor** |
|------------------------|------------------------------|----------------------|--------------|
| **Custos** | Pessoal, material, energia, depreciação | Pessoal ativo e funcionamento, sim. O resto só no total | 820.000,00 |
| **Perdas** | Sinistro, extravio | Não | 30.000,00 |
| **Repartição de receita** | Estado repassando ICMS ao município | Não | 0,00 |
| **Outras reduções** | Processo na Justiça, desvalorização | Não | 50.000,00 |
| **Ajustes** | Operação dentro do próprio ente | Não | 100.000,00 |
| **Total do balanço** | | | **1.000.000,00** |

Se não bater, o ERP mostra a diferença e não deixa publicar.

## 2.3. Como chega à escola

A ordem é obrigatória (NBC TSP 34, item 54):

1. **Direto**, quando dá para identificar: folha pela lotação, material pela requisição, bem pela plaqueta.
2. **Por medida de consumo:** quilômetros, horas, medidor de energia.
3. **Por rateio**, só no que sobrar: pessoas, metros quadrados, unidades atendidas.

Rateio arbitrário é proibido (item 57). O ERP pede a justificativa e guarda para a nota.

**Exemplo.** Limpeza de 33.000,00 dividida por alunos mais servidores (440 e 220). Secretaria de 40.000,00 dividida por alunos.

| | **Escola A** | **Escola B** |
|------------------------------|--------------|--------------|
| Folha, material e depreciação | 206.000,00 | 125.000,00 |
| Limpeza | 22.000,00 | 11.000,00 |
| Parte da secretaria | 26.666,67 | 13.333,33 |
| **Total do mês** | **254.666,67** | **149.333,33** |
| Alunos | 400 | 200 |
| **Custo por aluno** | **636,67** | **746,67** |

**Vaga vazia.** A escola B tem 300 vagas e 200 alunos. Com todas ocupadas, e o mesmo gasto, seriam 497,78 por aluno. A norma não fala de capacidade ociosa. Proponho mostrar a diferença **ao lado**, sem mexer no custo.

## 2.4. Por onde começar

| **Estágio do Guia** | **O que entra** | **De onde o ERP tira** |
|--------------------|----------------------------------|------------------------|
| **1. Inicial** | Pessoal ativo | Folha |
| **2. Estruturado** | Material e depreciação | Almoxarifado e bens |
| **3. Gerenciado** | Água, energia, limpeza, vigilância, viagens | Contas a pagar |
| **4. Estratégico** | Os outros serviços | Contas a pagar |

Cada cliente escolhe o seu estágio. Pode adiantar.

# 3. Consórcio público

## 3.1. As regras

| **Regra** | **Fonte** | **O que o ERP faz** |
|------------------------------|------------------------|------------------------------|
| Dinheiro só vai ao consórcio por **contrato de rateio**, feito a cada ano | [Lei 11.107](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11107.htm), art. 8º | Não paga sem contrato |
| Sem dotação antes, é ato de improbidade | [Decreto 6.017](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6017.htm), art. 13, § 2º | Impede assinar |
| Despesa genérica é proibida | Decreto 6.017, art. 15 | Exige a classificação |
| O consórcio informa o orçamento 30 dias antes do prazo do município | [Portaria STN 274](https://www.normasbrasil.com.br/norma/portaria-274-2016_320544.html), art. 7º | Avisa |
| O consórcio presta contas em **15 dias** | Portaria 274, art. 12 | Cobra e registra o atraso |
| A verba parada continua presa à finalidade | Portaria 274, art. 10 | Mantém a fonte |

**Serviço para um município só** não entra no rateio: é contrato comum, para os outros não pagarem (Decreto 6.017, art. 18).

**Cada Tribunal de Contas tem regra própria.** O do [Paraná](https://www.tce.pr.gov.br/data/files/13/C7/1D/76/4D2EC9108FA80CC9026B6394/Acordao%20n%20357.26.pdf) exige abrir a despesa mais do que o Tesouro. O de [Minas](https://libertas-mg.com.br/tcemg-publicada-a-in-no-01-2026-consorcios-publicos/) manda informar a cada município o imposto de renda retido, que é dele. Isso vira parâmetro por Tribunal.

## 3.2. Se o consórcio não prestar contas

A Portaria 274 (art. 12, § 2º) manda o município contar pelo pior caso.

> Mandou 100.000,00: 60.000,00 para saúde, e desse total 40.000,00 para pagar pessoal. A prestação não chegou.

| **Relatório** | **O que entra** |
|------------------------------|------------------------------|
| Limite de pessoal | **40.000,00**, tudo |
| Mínimo da saúde | **Zero** |

O ERP aplica sozinho e avisa antes de fechar o relatório. Quando a prestação chega, ele refaz.

## 3.3. A parte de cada município

O município é dono de um pedaço do consórcio, contado em **cotas** ([IPC 10](https://helios.fazenda.mg.gov.br/governo/contadoria_geral/legislacao/tipolegisl/ipc10.pdf)). O exemplo do Tesouro:

| | **Município A** | **Município B** | **Total** |
|------------------------------|--------------|--------------|--------------|
| Entregou (terreno e dinheiro) | 125.000,00 | 35.000,00 | 160.000,00 |
| Parte | 78,125% | 21,875% | 100% |
| Gastou em remédios distribuídos | | | -45.000,00 |
| **Vale no fim do ano** | **89.843,75** | **25.156,25** | **115.000,00** |
| **Perda lançada pelo município** | **35.156,25** | **9.843,75** | **45.000,00** |

**Um problema que achei.** Pelo Guia, essa perda não é custo. O remédio que o consórcio entregou **sumiria do custo da saúde**. Proponho uma linha separada, «custo por consórcio», tirada da prestação de contas (leitura minha).

O ERP atende **os dois lados**: o município e o próprio consórcio.

# 4. Venda de créditos a receber

O município pode vender o direito de receber a dívida ativa ([Lei 4.320](https://www.planalto.gov.br/ccivil_03/leis/l4320.htm), art. 39-A).

> Dívida de 3.000.000,00 vendida com 40% de desconto: entram **1.800.000,00**. Pelo menos **900.000,00** vão para a previdência. O resto, só para investimento.

- **Precisa de lei própria** do município e só vale para crédito já reconhecido pelo devedor.
- **Prazo:** até 90 dias antes do fim do mandato. Para mandato até 31/12/2028, o último dia é **02/10/2028**.
- **Não é empréstimo.** O município não garante o pagamento.
- **Saúde e educação** continuam contando quando o contribuinte pagar.
- **A parte de outro ente** não pode ser vendida.

# 5. Depósitos judiciais

O ente usa parte do dinheiro parado em processos e mantém um fundo de reserva.

| **Regime** | **Pode usar** | **Fica no fundo** |
|----------------------------------------|----------------|----------------|
| [LC 151](https://legis.senado.leg.br/norma/572906/publicacao/15617846): processo em que o ente é parte | Até 70% | 30% |
| Constituição, ADCT, art. 101: o ente é parte | Até 75% | 25% |
| ADCT, art. 101: processo de outras pessoas | Até 30% | Valor igual ao usado |

> Dez depósitos de 1.000,00 pela LC 151: usa 7.000,00 e deixa 3.000,00. Perdeu um processo: o fundo paga 1.000,00 e cai para 2.000,00. O mínimo agora é 2.700,00. O ente repõe **700,00 em 48 horas**.

Quem falha três vezes sai do regime (LC 151, art. 9º). O ERP avisa quando o fundo chega perto do mínimo.

**Dúvida aberta:** a Emenda 136, de 2025, tirou o prazo do regime do art. 101. O texto do uso dos depósitos continua lá, mas não achei norma que diga se ele ainda vale para quem não está em atraso.

# 6. Roteiros contábeis (provisórios)

| **Fato** | **Débito** | **Crédito** | **Fonte** |
|----------------------------------------|----------------|----------------|----------------|
| Rateio: município, no início | 1.2.2.1.1.01.07 | 2.1.8.9.1.14 | IPC 10 |
| Rateio: consórcio, no início | 1.1.2.3.1.02 | 2.3.1.1.1 | IPC 10 |
| Rateio: controle do contrato | 7.1.2.3.1.09 | 8.1.2.3.1.09.01 | IPC 10 |
| Perda na participação | 3.9.2 | 1.2.2.1.1.01.07 | IPC 10 |
| Ganho na participação | 1.2.2.1.1.01.07 | 4.9.2 | IPC 10 |
| Prestação de contas a comprovar | 7.5.2 | 8.5.2.1 | IPC 10 |
| Venda de créditos: título criado | 1.1.4.1.1.05 | 2.2.9.1.1 | IPC 13 |
| Venda: dinheiro | 1.1.1.1.1 | 1.1.4.1.1.05 | IPC 13 |
| Venda: desconto | 2.2.9.2.1 | 1.1.4.1.1.05 | IPC 13 |
| Contribuinte pagou, valor é do comprador | 3.9.9.6.1 | 2.1.8.9.1.01.09 | IPC 13 |
| Depósito judicial usado pelo ente | 1.1.1.1.1 | O crédito em disputa, ou receita | IPC 15 |
| Benefício fiscal previsto | 7.6.1.1 | 8.6.1.1.1 | Santa Catarina |

As instruções [13](https://cdn.tesouro.gov.br/sistemas-internos/apex/producao/sistemas/thot/arquivos/publicacoes/53671_1738671/anexos/27522_939716/IPC13%20-%20Cessao%20de%20Direitos%20Credit%C3%B3rios%20%28R1%29%20-%20Revisada%20em%20outubro%20de%202025.pdf) e [15](https://cdn.tesouro.gov.br/sistemas-internos/apex/producao/sistemas/thot/arquivos/publicacoes/52831_1712631/anexos/25959_896132/cea50858-d000-4099-a3a5-4c44e4de62c8.pdf) são de 2025, e a 10 é de 2016. O benefício fiscal vem de uma [nota de SC](https://www.sef.sc.gov.br/api-portal/Documento/Ver/6588) que aplica a IPC 16.

**Ficam de fora, por falta de fonte:** a provisão da previdência própria (IPC 14), as retenções (IPC 11) e o depósito de processo de outras pessoas. A IPC 11 veio com o texto ilegível, e as outras não abriram ou vieram só em resumo.

# 7. O que muda no dicionário

| **Onde** | **O quê** |
|------------------------|------------------------------------------------------|
| **22, público: custos** | Modelo do cliente, unidade medida e suas funções, elemento de custo, contas e critérios, quantidades do mês, apuração, itens, repasse do apoio e resultado por unidade |
| **22, público: consórcio** | Consórcio, entes, contrato de rateio com itens e parcelas, prestação de contas com itens, cotas e posição do ano |
| **22, público: créditos** | Venda e seus itens, depósito usado e movimento do fundo |
| **06, produção** | O cadastro de rateio (`Cad_Driver_Custo`) passa a servir também ao setor público |
| **01, plano e dimensões** | Nada novo. O centro de custo é o que já existe |

# 8. O que foi testado

- **Conta:** os exemplos acima e 180 mil conferências sorteadas. Nenhum centavo se perde no rateio.
- **Exemplos do Tesouro:** refiz os dois da IPC 10, com entrada e saída de municípios. Os números batem.
- **Banco:** o PostgreSQL rodou sem erro, com 3.709 conferências certas (documento 391).

# 9. Como li as fontes

- **Direto no Planalto ou no Senado:** Lei 11.107, Decreto 6.017 (arts. 2º e 13 a 29), LC 151, LC 208 e o ADCT, art. 101. Da LRF, da Lei 4.320 e do Decreto 10.540, os artigos citados.
- **Inteiras, por programa:** NBC TSP 34, Portaria 274 e IPC 13, as duas primeiras em site que reproduz normas.
- **Guia de Custos:** o Anexo 2 inteiro e partes do 3. **Não li os capítulos 4 a 8**, com a lista de unidades medidas e os relatórios mínimos. O arquivo travou.
- **IPC 10:** até a página 24. O exemplo da seção 3.3 veio de **resumo**, mas refiz a conta e ela fecha.
- **IPC 15:** a parte em que o ente é parte do processo.
- **Minas:** a instrução, num blog que copia o texto.
- **Não sei** se a NBC TSP 34 obriga empresa estatal. Ela remete a outra norma, que não li.

**Ajudaria ter na pasta `documentos`:** as IPC 11, 14 e 16, e o plano de contas público de 2027.

# 10. Perguntas

*Todas aprovadas em 29/12/2026, pela recomendação (D-N1003).*

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q390-1** | O custo segue o Guia novo dos Tribunais de Contas? | **Sim** |
| **Q390-2** | Usa o centro de custo e o cadastro de rateio que já existem? | **Sim** |
| **Q390-3** | Cada cliente escolhe o estágio (1 a 4)? | **Sim** |
| **Q390-4** | A vaga vazia aparece ao lado, sem mudar o custo? | **Sim** |
| **Q390-5** | O serviço feito por consórcio aparece como linha separada de custo? | **Sim** |
| **Q390-6** | O ERP atende o município e o próprio consórcio? | **Sim** |
| **Q390-7** | Sem prestação de contas, aplica sozinho o pior caso da Portaria 274? | **Sim**, com aviso |
| **Q390-8** | Entram a venda de créditos e os depósitos judiciais? | **Sim.** O depósito de outras pessoas espera a fonte |
| **Q390-9** | Depois, licitações e contratos públicos (Lei 14.133)? | **Sim.** A etapa 6 só vale com cliente do ramo |
