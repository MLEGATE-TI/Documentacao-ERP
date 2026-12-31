# Folha do Servidor Público — Documento 358

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 3 (**aplicada na revisão 97**; documento 362)*

*Versão 2: você escreveu «Q358 seguir as recomendacoes». As seis perguntas ficam como recomendado, e a Q358-4 virou a C410 do contador. O terço das férias na saída ganhou verba própria (`P131` e `P132`), por causa do documento 359 (D-N954).*

*Continua o documento 337 (ativos e inativos no setor público) e o que ficou pendente no 340 (D-N953).*

# 1. Resposta

**O evento do eSocial já estava coberto. O cálculo, não.**

Comparei o S-1202, que é a remuneração do servidor, campo a campo. Dos 34 campos de conteúdo, 33 têm origem no dicionário, e os 9 que se repetem no bloco de meses anteriores também. O que não tem é a observação livre do desconto do consignado, que é opcional e pode ir vazia. Falta uma regra, a do servidor que saiu antes de um órgão suceder o outro (SV18).

O que faltava era a folha em si:

| **O que faltava** | **Efeito** |
|----------------------------|------------------------------------|
| **Verbas do servidor.** As 113 do modelo são da CLT, do estágio, do sócio e do autônomo | Nenhuma folha de servidor podia ser calculada |
| **Tabela de contribuição do regime próprio**, por ente | Não havia onde pôr a lei do Estado ou do município |
| **Contribuição do órgão e o repasse do mês** | O eSocial não soma nem gera essa guia: a conta é do órgão |
| **Teto remuneratório** | Havia a marca na verba, mas não o valor nem o corte |
| **Abono de permanência** | Havia o indicador, mas não o cálculo |
| **Imposto sobre valores de anos anteriores** | Havia os campos do evento, mas não a conta. **Serve também para a CLT** |

A proposta são **7 tabelas, 78 campos, 54 verbas e 19 regras**. Testei tudo em cópia (seção 7). As perguntas estão na seção 8.

# 2. O que a lei manda

**Quem contribui para quê.** O servidor efetivo contribui para o regime próprio. Quem tem **só** cargo em comissão e o temporário contribuem para o INSS ([Constituição](https://www.planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm), art. 40, § 13). Nenhum deles tem FGTS no modelo.

**Alíquota: é a lei de cada ente.** O [guia do Ministério da Previdência](https://www.gov.br/previdencia/pt-br/assuntos/rpps/legislacao-dos-rpps/2025/GUIAORIENTATIVOPARACADASTRODOPLANODECUSTEIONOGESCON.pdf) mostra três formas, e o ERP aceita as três:

| **Forma** | **Como funciona** | **Exemplo** |
|----------------|----------------------------------|--------------------------|
| **Linear** | Uma alíquota para todos; no mínimo 14% quando há déficit | 10.000,00 → 1.400,00 |
| **Progressiva** | Cada alíquota só sobre a sua faixa, como no INSS. É a da União | 10.000,00 → 1.209,14 |
| **Escalonada** | A alíquota da faixa vale para o valor inteiro | 11% até 3.000,00 e 12% acima: 3.000,00 → 330,00; 3.001,00 → 360,12 |

A tabela da União em 2026 tem oito faixas, de 7,5% a 22% ([Portaria MPS/MF 13/2026](https://www.normaslegais.com.br/legislacao/portaria-interministerial-mps-mf-13-2026.htm), anexo III; conferida com a do [TRF2](https://www.trf2.jus.br/system/files/2026-05/tabela-serv-2026_jan.pdf)). Estado e município não podem cobrar menos que ela, salvo se não houver déficit ([EC 103/2019](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc103.htm), art. 9º, § 4º).

**Sobre o que se contribui:**

| **Entra** | **Não entra** |
|--------------------------------|--------------------------------|
| Vencimento ou subsídio, gratificação permanente, tempo de serviço, 13º (em separado) | Terço de férias, hora extra, noturno, insalubridade e abono de permanência ([Tema 163 do STF](https://tesesesumulas.com.br/tese/stf/163)) |
| Remuneração na licença de saúde e na maternidade, que é paga pelo órgão | Função e cargo em comissão, **salvo se a lei permite e o servidor pede** |

A base é a da [Portaria MTP 1.467/2022](https://www.gov.br/previdencia/pt-br/assuntos/rpps/legislacao-dos-rpps/2025/12PortariaMTPn1.467de02jun2022Atualizadaat29dez2025.pdf), art. 12. Quem entrou depois da previdência complementar contribui só até o teto do INSS. O mínimo da base é um salário mínimo.

**Parte do órgão.** Vai de uma a duas vezes a do servidor ([Lei 9.717/1998](https://www.planalto.gov.br/ccivil_03/leis/l9717.htm), art. 2º). A contribuição suplementar fica fora desse limite. O repasse vence, no máximo, no último dia útil do mês seguinte (Portaria 1.467, art. 7º).

**Teto.** Nenhuma remuneração passa do teto do ente (Constituição, art. 37, XI):

- **O corte vem primeiro.** Imposto e contribuição são calculados sobre o que sobrou ([Tema 639 do STF](https://tesesesumulas.com.br/tese/stf/639)).
- **Dois cargos acumuláveis:** cada um com o seu teto ([Tema 377](https://tesesesumulas.com.br/tese/stf/377)).
- **Remuneração e pensão por morte:** somam ([Tema 359](https://tesesesumulas.com.br/tese/stf/359)).
- **Verba indenizatória prevista em lei** fica fora, até vir a lei nacional ([EC 135/2024](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc135.htm), art. 3º).
- **A decisão do STF de março de 2026** sobre os "penduricalhos", com o limite de 35%, é da magistratura e do Ministério Público. O item 14 dela diz que **não se estende às outras carreiras** ([Migalhas](https://www.migalhas.com.br/quentes/452673/quais-penduricalhos-stf-manteve-e-quais-suspendeu-confira)).

**Abono de permanência.** Quem já pode se aposentar e fica recebe de volta, **no máximo**, o valor da contribuição; quanto, a lei do ente diz (Constituição, art. 40, § 19). Paga imposto de renda ([Tema 424 do STJ](https://www.contabeis.com.br/noticias/1878/incide-ir-sobre-o-abono-de-permanencia/)). E **entra no terço de férias e no 13º** ([Tema 1233 do STJ](https://tesesesumulas.com.br/tese/stj/1233)), o que muitas folhas ainda não fazem (leitura minha).

**O resto do estatuto** também é de cada ente. O modelo sai com o da União ([Lei 8.112/1990](https://www.planalto.gov.br/ccivil_03/leis/l8112cons.htm)): hora extra com 50%, noturno com 25% e hora de 52 minutos e 30 segundos, 13º de 1/12 por mês e férias de 30 dias.

**Insalubridade e periculosidade** seguem a lei do ente e as regras do documento 356: um adicional só, com laudo.

# 3. Exemplo

Servidor efetivo da União: vencimento de 8.000,00, tempo de serviço de 800,00, função de 3.000,00 e abono de permanência.

| **Verba** | **Valor** |
|------------------------------------------|----------------|
| Vencimento, tempo de serviço e função | 11.800,00 |
| Abono de permanência | 1.035,14 |
| Contribuição, só sobre 8.800,00 | − 1.035,14 |
| Imposto de renda | − 2.336,27 |
| **Líquido** | **9.463,73** |

Se a função entrasse na base, a contribuição seria de 1.470,14. É o que acontece quando ele pede para contribuir sobre ela.

# 4. As verbas

Todas saem com FGTS zero e com as três incidências: INSS, imposto e regime próprio. A mesma verba serve ao efetivo e ao comissionado, porque o eSocial usa a incidência do evento em que ela vai.

| **Grupo** | **Verbas** |
|--------------------|----------------------------------------|
| **Remuneração** | `P101` vencimento · `P102` subsídio · `P103` e `P104` função, sem e com a opção de contribuir · `P105` gratificação permanente · `P106` transitória · `P107` tempo de serviço · `P108` VPNI · `P109` insalubridade · `P110` periculosidade · `P111` penosa ou de localidade · `P112` complemento até o mínimo |
| **Variável** | `P113` hora extra · `P114` noturno · `P128` jeton · `P129` curso ou concurso |
| **Férias** | `P115` e `P116` remuneração, com e sem contribuição · `P117` um terço |
| **13º** | `P118` e `P119`, com e sem contribuição · `P120` parte do abono · `P121` primeira parcela · `D111` desconto dela |
| **Abono e licenças** | `P122` abono de permanência · `P123` licença de saúde · `P124` maternidade · `P127` licença-prêmio em dinheiro |
| **Saída** | `P125` férias vencidas · `P126` férias proporcionais · `P131` e `P132` um terço de cada uma |
| **Contribuição** | `D101` do mês · `D102` do 13º · `D103` das férias · `D112` e `D113` previdência complementar |
| **Teto** | `D105` e `D106` do mês · `D107` e `D108` das férias · `D109` e `D110` do 13º |
| **Outros descontos** | `D114` e `D115` faltas e atrasos · `D116` ressarcimento ao erário · `D117` consignado |
| **Anos anteriores** | `P130` juros e correção · `D118` contribuição · `D119` INSS · `D120` imposto |
| **Custo do órgão** | `R301` normal · `R302` suplementar · `R303` taxa de administração |

**Por que algumas vêm em par:** no eSocial, a incidência é da verba, e não do valor. Se só uma parte das férias contribui, são duas verbas.

Nove verbas que já existem passam a valer também para eles: o imposto das férias e do 13º, a mensalidade sindical e, para comissionado e temporário, o INSS do empregado e o da empresa.

# 5. Valores de anos anteriores (servidor e CLT)

É o que se paga agora e pertence a **ano passado ou antes**, sem ser processo da Justiça do Trabalho, que vai pelo S-2500.

- **Folha própria**, separada da mensal. O imposto não se mistura com o do mês.
- **Tabela do imposto vezes a quantidade de meses** ([IN RFB 1.500/2014](https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/57670), art. 37). O 13º conta como um mês.
- **Deduz** a contribuição, a pensão alimentícia e a despesa com a ação, inclusive advogado (arts. 38 e 39). A norma não lista dependente nem desconto simplificado, e por isso o ERP não os usa.
- **Juros de mora** ficam fora do imposto (art. 36, § 4º).
- **Pago em parcelas:** os meses se dividem na proporção (art. 45). No exemplo do manual, 13 meses em 10.000,00 e 15.000,00 dão **5,2** e **7,8**.
- **Contribuição e INSS:** pela tabela de cada mês antigo, e não pela de hoje.

**Um ponto está em conflito, e muda muito o valor.** A Receita alterou o art. 37 em dezembro de 2025: a conta deve observar a **redução do imposto** da Lei 15.270, que zera até 5.000,00. Mas não disse como combiná-la com os meses. Dois sites afirmam que o simulador da própria Receita **não** aplica a redução ([Sijur](https://www.sijur.com.br/ferramentas/calculadora-ir-rra/) e [Anexo 3](https://anexo3contabilidade.com.br/calculadora-rra-rendimentos-recebidos-acumuladamente.html)).

| **50.000,00 de 10 meses** | **Imposto** |
|------------------------------------|----------------|
| Sem a redução | 4.662,79 |
| Com a redução, pela média mensal (leitura minha) | 0,00 |

Procurei solução de consulta e não achei. **Dá para testar em um minuto:** abrir o [simulador da Receita](https://www27.receita.fazenda.gov.br/simulador-irpf-rra/#/), com 50.000,00 e 10 meses. Não o abri, porque o navegador ainda não tem a sua permissão para esse endereço. Ver a Q358-4.

# 6. O que muda no dicionário

| **Tabela nova** | **Para quê** |
|----------------------------------|--------------------------------------|
| `Cad_Rh_Regime_Proprio` | O regime de cada ente e quem recebe o repasse |
| `Cad_Rh_Regime_Proprio_Regra` | O que a lei escolheu: abono, opção pela comissão, aposentado, prazo e multa |
| `Cad_Rh_Regime_Proprio_Custeio` | Quem paga quanto: servidor, aposentado, pensionista e ente |
| `Cad_Rh_Teto_Remuneratorio` e `Cad_Rh_Teto_Remuneratorio_Valor` | O teto de cada poder e o valor em cada época |
| `Cad_Rh_Teto_Outra_Renda` | Outro cargo, aposentadoria ou pensão da mesma pessoa |
| `Mov_Rh_Repasse_Previdencia` | A guia do mês e o título no Contas a Pagar |

**Tabelas que mudam:** `Cad_Vinculo_Estatutario` (4 campos), `Cad_Rh_Tabela_Progressiva` e `Cad_Rh_Empregador_Esocial` (1 cada). `Mov_Rh_Folha_Apuracao` ganha o tipo de folha `rendimento_acumulado`. Entram também os códigos de incidência do regime próprio, que estavam sem carga: 00, 11, 12, 31, 32, 91 e 92.

A seção 20 do arquivo 11 dizia que a contribuição do servidor cabia no que já existia. Não cabe, e esta proposta corrige.

| **Nº** | **Regra** |
|------------|------------------------------------------------------------------------|
| **SV1** | Efetivo: regime próprio e S-1202. Só cargo em comissão e temporário: INSS e S-1200. Sem FGTS |
| **SV2** | A alíquota, a base opcional, o abono e o teto são da lei do ente, com vigência. Sem a lei cadastrada, a folha não fecha |
| **SV3** | A tabela pode ser linear, progressiva ou escalonada. Aumento só vale 90 dias depois da lei: o ERP avisa quando a data é anterior |
| **SV4** | A base não fica abaixo do salário mínimo no mês cheio. Quem está na previdência complementar para no teto do INSS |
| **SV5** | Função, cargo em comissão e parcela temporária só contribuem se a lei permite e há pedido assinado |
| **SV6** | Subsídio é parcela única: o ERP recusa gratificação e adicional junto, e aceita o que a lei permite, como 13º, terço e indenização |
| **SV7** | O teto vem antes do imposto e da contribuição. O corte sai primeiro das parcelas que não contribuem (Q358-2) |
| **SV8** | Cargos acumuláveis não somam para o teto. Remuneração com pensão por morte soma. O que cada verba faz com o teto está na própria verba |
| **SV9** | Verba marcada como fora do teto pede a lei que a criou |
| **SV10** | Abono de permanência: percentual da lei sobre a contribuição do mês. Paga imposto, não contribui e entra no terço e no 13º |
| **SV11** | Nas férias, o mês continua inteiro, e a contribuição é uma só, dividida entre os dias trabalhados e os de férias |
| **SV12** | Um terço no primeiro período das férias, sobre os 30 dias, quando a lei do ente segue a da União |
| **SV13** | 13º pela remuneração de dezembro, por mês com 15 dias ou mais. A contribuição dele é em separado |
| **SV14** | Valor de ano anterior vai em folha e demonstrativo próprios. O do próprio ano fica na folha mensal, com o mês de referência |
| **SV15** | Os meses contam o 13º como um. Em parcelas, dividem na proporção, com uma casa decimal |
| **SV16** | Contribuição e INSS de mês antigo usam a tabela daquele mês, já com o que se contribuiu na época |
| **SV17** | O ERP não fecha a folha de anos anteriores enquanto o contador não escolher se aplica a redução da Lei 15.270 |
| **SV18** | Servidor que saiu antes da sucessão de órgãos: o vínculo guarda o órgão e a matrícula antigos, e a diferença leva a marca de sucedida |
| **SV19** | Fechada a folha, o ERP calcula o repasse por regime e por fundo e gera o título. Repasse atrasado leva a correção, os juros e a multa da lei |

# 7. O que foi testado

- **Cálculo:** 78 casos novos, mais 4.761 conferências sorteadas. Os 236 casos que já existiam continuam certos: **314 no total**.
- **Contra fonte oficial:** a tabela da União em sete faixas, os exemplos do guia do Ministério e os meses do manual do eSocial.
- **Banco:** a cópia gerou o PostgreSQL sem erro, com 3.111 testes de gravação certos. O SQL Server só foi gerado, não executado.
- **Medido na cópia:** 1.465 entidades e 17.296 campos (hoje, 1.458 e 17.218).

**Como li as fontes.** No site oficial: Constituição, EC 103 (art. 9º), EC 135, Leis 8.112 e 9.717 e a IN 1.500, só nos artigos citados. Por leitor de páginas: a Portaria 1.467 até o art. 13; os artigos seguintes, de cessão e licença sem remuneração, **não li**. As teses do STF e do STJ e a decisão de março de 2026 vêm de sites que as reproduzem, e não do acórdão. A Súmula Vinculante 16, a Súmula 136 do STJ e o Tema 808 citei sem abrir o texto.

**O que não está aqui:** a contribuição dos militares. Os aposentados, os pensionistas e as provisões do setor público estão no documento 359.

# 8. Perguntas (todas aprovadas como recomendado em 28/12/2026)

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q358-1** | A contribuição do servidor arredonda para cima, como você decidiu para o INSS? | **Sim.** É a mesma natureza, e a guia não fica faltando centavo |
| **Q358-2** | Quando passa do teto, o corte sai primeiro das parcelas que não contribuem? A lei não diz | **Sim.** A contribuição só diminui quando o próprio vencimento passa do teto |
| **Q358-3** | O abono de permanência entra no 13º uma vez só? Pagar também um abono sobre a contribuição do 13º seria pagar duas vezes | **Sim**, uma vez, dentro do 13º |
| **Q358-4** | Nos valores de anos anteriores, o ERP espera o contador dizer se aplica a redução da Lei 15.270? | **Sim.** Vira a pergunta C410. O teste no simulador pode responder antes |
| **Q358-5** | As férias do servidor ficam em verba separada do vencimento, como na CLT? | **Sim.** O imposto das férias é calculado em separado |
| **Q358-6** | Faço em seguida os aposentados e pensionistas e as provisões do setor público? | **Sim**, no documento 359 |

**Do que preciso:** se algum cliente é órgão público com regime próprio, a lei de contribuição, a do teto e o estatuto dele. Sem isso, o ERP leva só a tabela da União.
