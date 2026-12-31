# Insalubridade e Periculosidade: a Lei e o ERP — Documento 356

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 4 (**aplicada na revisão 96**; documento 357)*

*Versão 2: você aprovou as seis perguntas. O 13º fica com a média (Q356-4), e ruído acima de 85 dB é insalubre (regra IP18) (D-N950).*

*Versão 3: os cálculos entraram na planilha das verbas do documento 342, e os avisos pedem confirmação (D-N951).*

*Pedido seu de 24/12/2026: conferir a lei vigente e ver se o ERP atende (D-N949).*

# 1. Resposta

**Atende só em parte.** As alíquotas, a base mais comum e os reflexos estão certos. Mas há **quatro erros de regra**, que pagariam a mais ou a menos, e **sete faltas**.

| **O que estava errado** | **Exemplo** |
|----------------------------|------------------------------------|
| Pagava os **dois adicionais juntos**. A lei manda pagar um só | Salário de 3.000,00 com grau médio e periculosidade: pagaria 1.224,20. O certo é **900,00** |
| O risco valia para o **CBO em todas as empresas** do ERP, e não para o local que o laudo descreve | Um laudo de uma filial pagaria adicional em todas |
| O **sobreaviso** levava periculosidade | 30 horas sobre 3.300,00: pagaria 195,00. O certo é **150,00** |
| **Férias:** quem deixou de receber o adicional no período perdia a média | Seis meses com 900,00: a base é 3.450,00, e não 3.000,00 |

**Não achei lei de 2025 ou de 2026 que mude os artigos 189 a 197 da CLT.** O que mudou foi a norma do Ministério e a posição do TST:

- **Motocicleta:** o anexo novo da NR-16 vale desde **03/04/2026**.
- **Laudos à disposição:** desde a mesma data, trabalhador, sindicato e fiscalização podem pedir o laudo.
- **TST:** em 2025 e 2026 virou tese obrigatória boa parte do que antes era súmula, inclusive sobre moto.

A correção são **3 tabelas, 45 campos, 4 fórmulas alteradas e 2 verbas novas**. Entra na revisão 96, junto com o documento 355. As suas respostas estão na seção 6.

# 2. O que a lei manda hoje

| **Assunto** | **Insalubridade** | **Periculosidade** |
|---------------|----------------------------|----------------------------|
| **Quando existe** | Agente nocivo acima do limite, ou atividade dos anexos da NR-15 ([CLT](https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm), art. 189) | Inflamáveis, explosivos, eletricidade, segurança pessoal ou patrimonial, agentes de trânsito e motocicleta (art. 193) |
| **Quanto** | 10%, 20% ou 40% (art. 192) | 30% (art. 193, § 1º) |
| **Sobre quê** | Salário mínimo | Salário, sem gratificação, prêmio e participação nos lucros |
| **Mais de um risco** | Só o grau mais alto ([NR-15](https://www.normaslegais.com.br/legislacao/trabalhista/nr/nr15.htm), 15.3) | Um adicional só |
| **Quem define** | Laudo de médico ou engenheiro do trabalho (art. 195) | O mesmo |
| **Quando acaba** | Quando o risco é eliminado ou neutralizado (arts. 191 e 194) | Quando o risco é eliminado (art. 194) |

**Os dois juntos:** não. O empregado escolhe um (art. 193, § 2º). O TST confirmou, mesmo com causas diferentes ([Tema 17](https://tesesesumulas.com.br/tema/insalubridade)).

**A base da insalubridade continua sendo o salário mínimo**, embora o Supremo tenha dito que ele não pode ser indexador (Súmula Vinculante 4). Enquanto não vier lei ou norma coletiva, ela fica. Três exceções importam:

- **Agente comunitário de saúde e de combate às endemias:** sobre o salário-base ([Lei 11.350/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11350.htm), art. 9º-A, § 3º).
- **Norma coletiva** com base melhor.
- **Norma interna** que já pagava sobre o salário. Em 2025, o Supremo manteve essa base num caso da EBSERH ([Reclamação 53.157](https://www.migalhas.com.br/quentes/443568/stf-afasta-salario-minimo-no-calculo-de-adicional-de-insalubridade)). Vale para aquele processo.

**Motocicleta:** gera periculosidade quando se trabalha em via pública. Ficam fora o trajeto de casa, as vias internas e o uso eventual, mas isso precisa de laudo ([NR-16](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-16-atualizada-2025-ii.pdf), anexo V; [Tema 101 do TST](https://tesesesumulas.com.br/tema/adicional-de-periculosidade)).

**Gestante e lactante:** saem da atividade insalubre e **continuam recebendo** o adicional. A empresa **desconta esse valor do INSS** que recolhe (art. 394-A, § 2º).

**Hora extra em atividade insalubre:** precisa de licença do Ministério, menos na escala 12x36 (art. 60). A CLT aceita norma coletiva no lugar da licença (art. 611-A, XIII), mas **turmas do TST têm recusado**, a última notícia em [novembro](https://conjur.com.br/2026-nov-25/norma-coletiva-nao-prorroga-jornada-de-empregado-insalubre-sem-aval-tecnico/) e [dezembro de 2026](https://tagdlaw.com.br/tst-afasta-norma-que-permite-ampliar-jornada-em-ambiente-insalubre-sem-aval-de-autoridade/). O Pleno ainda vai decidir.

**Menor de 18 anos:** proibido nos dois (arts. 405 e 611-B, XXIII).

**Aposentadoria especial é outra conta.** Quem trabalha com agente nocivo que dá aposentadoria especial custa mais **12, 9 ou 6 pontos** de INSS à empresa ([Lei 8.213](https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm), art. 57, §§ 6º e 7º). Pode haver insalubridade sem isso, e o contrário.

**Servidor federal:** 5%, 10% e 20% de insalubridade e 10% de periculosidade, sobre o vencimento do cargo ([Lei 8.270](https://www.planalto.gov.br/ccivil_03/leis/l8270.htm), art. 12), e também só um dos dois ([Lei 8.112](https://www.planalto.gov.br/ccivil_03/leis/l8112cons.htm), art. 68). Estado e município têm lei própria.

# 3. Ponto a ponto

| **Regra** | **O ERP hoje** | **Situação** |
|----------------------|----------------------------|------------|
| Alíquotas por grau e 30% | Cadastro com vigência | Atende |
| INSS, imposto e FGTS sobre os dois | As duas verbas têm as três incidências ([Tema 1252 do STJ](https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2024/06082024-Incide-contribuicao-previdenciaria-patronal-sobre-adicional-de-insalubridade--decide-Primeira-Secao-em-repetitivo.aspx)) | Atende |
| Entram na hora extra, no noturno, nas férias, no 13º e no aviso | Fazem parte da remuneração fixa | Atende |
| Não geram repouso à parte | Não geram | Atende |
| Laudo próprio, separado do PGR | Está no documento 355 | Atende com a revisão 96 |
| Só um adicional | Pagava os dois | **Errado** |
| O laudo é do local e da função | Valia para o CBO, em todas as empresas | **Errado** |
| Sobreaviso sem periculosidade (Súmula 132, II) | Entrava na hora | **Errado** |
| Férias pela média, quando o adicional mudou (art. 142, § 6º) | Só o valor de hoje | **Errado** |
| Só o maior grau | O texto não dizia | Falta |
| Salário mínimo nacional, e base de lei ou de norma coletiva | Não dizia se era o nacional ou o do Estado, e não aceitava outra base | Falta |
| Desconto do INSS na gestante | Não havia a verba. **A empresa perderia o crédito** | Falta |
| INSS a mais da aposentadoria especial | O grau ia ao eSocial, mas o custo e a provisão não contavam os 6, 9 ou 12 pontos | Falta |
| Motocicleta | Nada avisava | Falta |
| Laudo à disposição | Não registrava pedido nem entrega | Falta |
| Licença para hora extra em atividade insalubre | Não havia | Falta |

# 4. O que proponho

**Regras novas**

| **Nº** | **Regra** |
|---|----------------------------------------|
| **IP1** | **Um adicional só.** Vale a escolha assinada do empregado. Sem ela, o ERP paga o de maior valor e pede a escolha (Q356-1) |
| **IP2** | Na insalubridade, só o maior grau |
| **IP3** | A base é o salário mínimo **nacional**. O piso do Estado nunca entra. Outra base só por lei, norma coletiva ou norma interna, com o documento |
| **IP4** | Norma coletiva pode melhorar, nunca ficar abaixo da lei (art. 611-B, XVIII; Súmula 364, II) |
| **IP5** | O risco é da empresa e, se preciso, do estabelecimento, do cargo e da área **juntos**. A exceção de uma pessoa tem registro próprio |
| **IP6** | Só o laudo que **caracteriza** gera adicional, e a atividade precisa estar no anexo da norma (Súmula 448, I) |
| **IP7** | Pagar sem laudo é permitido, com aviso a confirmar: pagar periculosidade por conta própria a torna incontroversa na Justiça (Súmula 453) |
| **IP8** | Tirar o adicional pede motivo e laudo. **Entregar EPI não basta** (Súmula 289) |
| **IP9** | Exposição intermitente paga o mês inteiro (Súmulas 47 e 364, I). Quem entra ou sai do risco no meio do mês recebe pelos dias (Q356-2) |
| **IP10** | Sobreaviso sem periculosidade |
| **IP11** | Férias: se o adicional começou, acabou ou mudou no período, vale a média de 12 meses. **13º: vale a média dos meses trabalhados no ano** (Q356-4). Quem entrou em julho e recebeu três meses divide por seis |
| **IP12** | Gestante e lactante: o ERP abre o afastamento do risco, **mantém o adicional** e lança a dedução. Sem lugar salubre, vale a licença com o motivo 53 do eSocial, que já existe |
| **IP13** | Menor de 18 anos não entra em cargo ou área com risco (Q356-3) |
| **IP14** | Hora extra ou banco de horas em atividade insalubre sem licença: aviso. As horas feitas são pagas do mesmo jeito |
| **IP15** | Cargo com moto em via pública sem periculosidade: aviso |
| **IP16** | O laudo fica no portal do colaborador. Todo pedido e toda entrega ficam registrados |
| **IP17** | O grau da aposentadoria especial da lotação tem de bater com o do laudo. Se não bater, aviso |
| **IP18** | **Ruído acima de 85 dB na jornada de 8 horas é insalubre** (decisão sua), em grau médio, **mesmo com protetor eficaz**. Conta também para os 6 pontos de INSS da aposentadoria especial. O limite é um parâmetro com vigência |

**O que a IP18 muda na prática**

- **É mais do que a Justiça do Trabalho exige.** O TST tem afastado o adicional quando o laudo prova que o protetor neutraliza o ruído, como num caso de [2025](https://www.migalhas.com.br/quentes/444654/uso-eficaz-de-protetores-auriculares-afasta-adicional-de-insalubridade), da 1ª Turma. Pela sua regra, a empresa paga mesmo assim.
- **No INSS, acompanha a Receita,** que [cobra os 6 pontos](https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/revisao-de-declaracao-malha/pj-parametro-50.006) mesmo com protetor. A ação no Supremo ainda estava pendente [em setembro](https://debatejuridico.com.br/adicional-por-exposicao-ao-ruido-reabertura-do-debate-e-pontos-de-atencao-para-empresas/).
- **Puxa as outras regras:** menor de 18 anos bloqueado, gestante afastada e aviso na hora extra.
- **O adicional só sai com medição nova,** de 85 dB ou menos, ou com mudança de função. O que o laudo concluiu fica guardado como está.
- **Jornada menor:** a norma aceita mais ruído por menos tempo, como 90 dB por 4 horas ([NR-15, anexo 1](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-15-anexo-01.pdf)). Por isso o nível comparado é o equivalente a 8 horas.

**Tabelas novas:** `Mov_Rh_Vinculo_Condicao_Risco` (a exceção de uma pessoa), `Mov_Rh_Adicional_Risco_Opcao` (a escolha) e `Mov_Rh_Laudo_Disponibilizacao` (pedido e entrega do laudo).

**Campos novos em tabelas que já existem**

| **Tabela** | **Campos** |
|----------------------------|------------------------------------|
| `Cad_Rh_Condicao_Risco` | Empresa, grau, anexo da norma, base, valor da base, origem da regra e fundamento |
| `Mov_Rh_Cargo_Condicao_Risco` | Empresa, estabelecimento, cargo, área, laudo e motivo do fim |
| `Mov_Rh_Area_Condicao_Risco` | Estabelecimento, laudo e motivo do fim |
| `Cad_Rh_Condicao_Risco_Avaliacao` | Conclusão do laudo e grau da aposentadoria especial |
| `Cad_Rh_Cargo` | Uso de motocicleta |
| `Cad_Rh_Parametro_Jornada` | Autorização para prorrogar em atividade insalubre e o documento |

**Verbas**

| **Verba** | **O que muda** |
|------------------|----------------------------------------|
| `P004` periculosidade | Conta os dias na condição |
| `P005` insalubridade | Conta os dias e usa a base do cadastro |
| `P009` sobreaviso | Valor da hora sem a periculosidade |
| `P042` 13º complementar | Aceita média para menos, de quem começou a receber no ano |
| `I007` **nova** | Dedução da insalubridade da gestante, com a incidência 51, como manda o manual do eSocial (S-1010, 10.1) |
| `R014` **nova** | INSS a mais da aposentadoria especial, no custo e na provisão |

**Onde estão os cálculos:** na planilha `342-Verbas-Iniciais-da-Folha.xlsx`, agora com 113 verbas. As abas da folha do mês, das férias, do 13º e da rescisão calculam a escolha do adicional, o ruído, os dias na condição, a gestante, o sobreaviso, a média e os pontos da aposentadoria especial. Todos os avisos desta seção pedem confirmação (regra PR13 do documento 355).

A média não muda a fórmula das férias nem a do 13º: muda o que `MEDIA_FERIAS`, `MEDIA_13` e `MEDIA_13_FINAL` somam.

# 5. Exemplos conferidos

| **Caso** | **Resultado** |
|----------------------------------------|----------------|
| Insalubridade mínima, média e máxima, com o mínimo de 1.621,00 | 162,10 · 324,20 · 648,40 |
| Periculosidade sobre 2.200,00, mês inteiro | 660,00 |
| A mesma, em 10 dos 30 dias | 220,00 |
| Agente de saúde, grau médio, salário de 3.036,00 | 607,20 |
| Dez horas extras a 50%, salário de 3.300,00 com periculosidade | 292,50 |
| Férias de quem começou a receber 900,00 no meio do período | 3.450,00 |
| 13º de quem recebeu 900,00 em 6 dos 12 meses | 3.450,00 |
| 13º de quem entrou em julho e recebeu em 3 dos 6 meses | 1.725,00 |
| Gestante em grau máximo: recebe e a empresa deduz | 648,40 e 648,40 |
| Aposentadoria especial de 6 pontos sobre 3.324,20 | 199,46 por mês |

# 6. Perguntas respondidas em 28/12/2026

| **Nº** | **Decisão** |
|-----|----------------------------------------|
| **Q356-1** | Sem a escolha assinada, paga o maior, com aviso até ela chegar |
| **Q356-2** | Quem entra ou sai do risco no meio do mês recebe pelos dias |
| **Q356-3** | O ERP bloqueia menor de 18 anos em atividade com risco. Os outros avisos da CLT continuam só avisando |
| **Q356-4** | No 13º, quem recebeu só parte do ano fica com a **média** |
| **Q356-5** | O servidor público fica para o desenho das verbas dele |
| **Q356-6** | Eletricitário contratado antes de dezembro de 2012 e vigilante com adicional por acordo: só aviso, até aparecer um cliente |
| **Ruído** | Acima de 85 dB, insalubre (regra IP18) |

**Para o contador, uma pergunta:** a dedução do adicional da gestante no INSS alcança também o 13º e as férias? É a **C409**, no documento 188. Até a resposta, o ERP deduz só o adicional pago no mês.

# 7. Limites

- **Li no Planalto:** os artigos citados da CLT, da Lei 8.112, da Lei 8.270, da Lei 8.213 e da Lei 11.350.
- **Li por ferramenta:** a NR-16 oficial até o anexo V e parte do VI, o dos agentes de trânsito. O resto do anexo VI **não li**.
- **A cópia da NR-15 que li é de 2021.** A regra do laudo à disposição (item 15.4.1.3) vem de [informe da Findes](https://findes.com.br/wp-content/uploads/2026/04/Informe-Estrategico-%E2%80%93-Inicio-da-obrigatoriedade-de-disponibilizacao-dos-laudos-de-insalubridade-e-periculosidade.pdf) e de um artigo, e bate com o item igual da NR-16 oficial.
- **O site do TST e a página da Súmula Vinculante 4 não abriram para a ferramenta.** Súmulas e temas vêm de sites jurídicos. As decisões sobre hora extra vêm de notícias, não do acórdão. **Confira no TST antes de citar.**
- **«Não achei lei nova» não é certeza.** O texto da CLT no Planalto não traz mudança nesses artigos, e duas páginas de 2026 dizem o mesmo.
- **Leitura minha, para o contador ou o técnico confirmar:** o piso do Estado não serve de base, porque a lei fala em salário mínimo e o TST já recusou o piso profissional; e o adicional pelos dias (Q356-2).
- **O grau médio do ruído (20%) não estava nas cópias que li:** o anexo 1 não traz o grau. É o que se usa, e o técnico de segurança deve confirmar.
- **A planilha** foi recalculada e bate com a calculadora de testes em 856 valores.
- **Testes:** as fórmulas, com 236 casos certos (47 novos, com a escolha do adicional e o ruído) e 400 contratos sorteados, sem falha. A cópia do banco, em PostgreSQL, com 3.074 conferências certas, 17 com casos deste documento. O script do SQL Server só foi gerado.
