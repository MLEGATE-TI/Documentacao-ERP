# Aposentados, Pensionistas e Provisões do Setor Público — Documento 359

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 3 (**aplicada na revisão 97**; documento 362)*

*Versão 2: a contabilidade pública **vai ser feita** (Q359-5: «tem que ser feita a contabilidade publica»), e está no documento 360. As outras cinco perguntas ficam como recomendado: «seguir com as recomendacoes». A Q359-3 virou a C411 do contador (D-N956).*

*Vem da Q358-6, que você aprovou. Continua os documentos 337 e 358 (D-N955).*

# 1. Resposta

**O cadastro do aposentado e do pensionista já existia** (documento 337). **Faltava o cálculo.** Esta proposta traz:

- **Folha do inativo:** provento, pensão, 13º, contribuição, imposto e teto.
- **Isenções do imposto:** a parcela a partir dos 65 anos e a doença grave.
- **Dois benefícios juntos:** a redução do menor.
- **Férias e 13º do setor público mês a mês**, para ativos, e só o 13º para inativos.

São **34 verbas, 2 campos e 14 regras, sem tabela nova**. Entraram junto com o documento 358, na revisão 97.

O evento do eSocial (S-1207) está coberto. Dos 26 campos de conteúdo, só a observação livre do consignado não tem origem, e ela é opcional.

**Dois limites que você precisa saber:** o ERP não tem contabilidade pública, com empenho (seção 5), e não calcula o direito à aposentadoria.

# 2. O que a lei manda

**Contribuição.** O aposentado e o pensionista contribuem só sobre o que passa do teto do INSS, que é 8.475,55 em 2026 ([Constituição](https://www.planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm), art. 40, § 18). Com déficit, a lei do ente pode cobrar sobre o que passa do salário mínimo (art. 149, § 1º-A).

- **Alíquota:** sai do valor total do benefício, mas incide só sobre a parte que passa ([EC 103/2019](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc103.htm), art. 11, § 4º).
- **Pensão dividida:** a conta é sobre a pensão inteira, e cada dependente paga a sua parte ([Portaria MTP 1.467/2022](https://www.gov.br/previdencia/pt-br/assuntos/rpps/legislacao-dos-rpps/2025/12PortariaMTPn1.467de02jun2022Atualizadaat29dez2025.pdf), art. 12, IV). Numa pensão de 12.000,00 para dois, cada cota de 6.000,00 contribui. Olhando a cota sozinha, não pagaria nada.
- **Doença incapacitante:** a lei do ente pode dobrar o limite.

**Imposto de renda** ([IN RFB 1.500/2014](https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/57670), art. 6º):

- **65 anos ou mais:** 1.903,98 por mês não pagam imposto, a partir do mês do aniversário. O 13º tem outra parcela igual (art. 13, § 6º).
- **A redução da Lei 15.270 vem depois:** compara-se com 5.000,00 o que sobra **sem** a parcela isenta. Por isso, com 65 anos, provento até **6.903,98** não tem retenção ([Fundação IBM](https://www.fundacaoibm.com.br/blog/2025/12/19/nova-lei-no-15-270-altera-calculo-do-irpf-a-partir-de-janeiro-de-2026/)).
- **Doença grave, com laudo oficial:** o provento inteiro é isento, inclusive o atrasado. **A contribuição continua.**

**Quem acumula dois benefícios**, como aposentadoria e pensão do cônjuge, recebe o maior inteiro e **só uma parte do outro** (EC 103, art. 24):

| **Parte do menor benefício** | **Recebe** |
|------------------------------------|----------------|
| Até 1 salário mínimo | 100% |
| De 1 a 2 mínimos | 60% |
| De 2 a 3 mínimos | 40% |
| De 3 a 4 mínimos | 20% |
| Acima de 4 mínimos | 10% |

Uma pensão de 5.000,00 cai para **3.269,40**. A redução não vale para quem já tinha os dois direitos antes da EC 103 (art. 24, § 4º).

**Pensão nova.** Na União, é metade da aposentadoria mais 10% por dependente. A cota de quem perde a condição **não passa** para os outros (EC 103, art. 23). Estado e município seguem a lei deles, enquanto não a mudarem (art. 23, § 8º).

**Teto.** Pensão e remuneração somam ([Tema 359 do STF](https://tesesesumulas.com.br/tese/stf/359)). E o valor de quem faleceu é cortado no teto **antes** de calcular a pensão, decisão do STF de fevereiro de 2026 ([Tema 1.167](https://www.mprj.mp.br/documents/20184/10039034/stf_recurso_extraordinario_com_agravo_1314490_sp.pdf/)).

# 3. Exemplo

Aposentado da União com provento de 10.000,00:

| | **60 anos** | **65 anos** | **Doença grave** |
|------------------------------|----------------|----------------|----------------|
| Provento | 10.000,00 | 10.000,00 | 10.000,00 |
| Contribuição, sobre 1.524,45 | − 221,05 | − 221,05 | − 221,05 |
| Imposto de renda | − 1.674,29 | − 1.150,70 | 0,00 |
| **Líquido** | **8.104,66** | **8.628,25** | **9.778,95** |

# 4. As verbas do inativo

| **Grupo** | **Verbas** |
|--------------------|----------------------------------------|
| **Benefício** | `P140` proventos · `P141` vantagens incorporadas · `P142` pensão por morte · `P143` complementação · `P144` pensão especial |
| **13º** | `P145` com contribuição · `P146` sem contribuição · `P147` primeira parcela · `D136` desconto dela |
| **Contribuição** | `D131` do mês · `D132` do 13º · `D134` de meses anteriores |
| **Teto** | `D133` do mês · `D135` do 13º |
| **Isenção dos 65 anos** | `I108` e `I109` do mês · `I110` e `I111` do 13º |
| **Isenção por doença grave** | `I112` e `I113` do mês · `I114` e `I115` do 13º |

**Por que as isenções vêm em par.** O eSocial soma como tributável todo o provento e **não desconta sozinho** a parcela isenta. Está no leiaute do S-5002. Então uma verba informa o valor isento e a outra o tira do tributável. Um fornecedor de folha faz do mesmo jeito ([Senior](https://documentacao.senior.com.br/gestao-de-pessoas-hcm/6.10.4/vetorh/caracteristicas-eventos/59a-isencao-aposentadoria-65-anos)). As duas não mudam o líquido.

Os valores atrasados de anos anteriores usam a folha do documento 358, com o imposto pelos meses.

**Um cuidado com a empresa pública.** A norma dá a parcela dos 65 anos ao que é pago pela previdência oficial, por **pessoa de direito público** ou por entidade de previdência complementar. A empresa pública é de direito privado. Pela letra, a complementação que **ela mesma** paga fica fora. Ver a Q359-3.

# 5. Férias e 13º mês a mês

**No setor público não se chama provisão.** É obrigação do mês em que a pessoa trabalhou, com valor certo. A norma é a [NBC TSP 15](https://www.fazenda.mg.gov.br/governo/contadoria_geral/legislacao/tipolegisl/nbctsp15.pdf), itens 11 a 16. A conta é a mesma que já temos para a CLT, e o motor é o mesmo:

| **O que muda para o servidor** | **Como fica** |
|------------------------------------|------------------------------------|
| **Encargo do efetivo** | Contribuição do órgão, só sobre a parte que contribui, **sem o terço** |
| **Encargo do comissionado e do temporário** | INSS da empresa, com o terço |
| **FGTS** | Não há |
| **Quem está no teto** | A obrigação já nasce cortada |
| **Abono de permanência** | Entra no terço e no 13º |
| **Aposentado e pensionista** | Só o 13º |

São 12 verbas: `R321` a `R323`, `R325` e `R326` para reconhecer, `R331` a `R333`, `R335` e `R336` para reverter, `R343` e `R346` para baixar o encargo.

**Exemplo:** efetivo com vencimento de 6.000,00 e função de 1.200,00, órgão que paga 22%. Depois de seis meses:

| **Obrigação** | **Valor** |
|----------------------------------|----------------|
| Férias | 3.600,00 |
| Um terço | 1.200,00 |
| Contribuição do órgão sobre as férias | 660,00 |
| 13º | 3.600,00 |
| Contribuição do órgão sobre o 13º | 660,00 |

**Onde lançar.** O plano de contas é de cada ente. Como referência, estas são as contas do guia do [Rio Grande do Sul](https://cage.fazenda.rs.gov.br/download/20250103093558guia_beneficios_devidos_a_agentes_publicos_atualiz_01012025.pdf). Os últimos números são só dele:

| **O quê** | **Despesa** | **A pagar** |
|----------------------|------------------------|------------------------|
| 13º do servidor | 3.1.1.1.1.01.22 | 2.1.1.1.1.01.02 |
| Férias | 3.1.1.1.1.01.23 | 2.1.1.1.1.01.03 |
| Contribuição do órgão | 3.1.2.1.2.01.02 | 2.1.1.4.2.01.01 |
| 13º do aposentado | 3.2.1.1.1.01.01 | 2.1.1.1.1.01.02 |
| Primeira parcela do 13º | — | 1.1.3.1.1.01.02 (adiantamento) |

**O que o ERP não faz:** empenho, liquidação e orçamento público. Ele calcula e lança nas contas que o cliente cadastrar. A contabilidade pública está no documento 360 (Q359-5).

**Licença-prêmio:** a norma a trata como benefício de longo prazo (item 5, c). Para reconhecê-la mês a mês é preciso saber quanto cada lei dá e em quanto tempo. O ERP ainda não guarda isso (Q359-6).

# 6. O que muda no dicionário

| **Onde** | **Campo novo** |
|----------------------------------|--------------------------------------|
| `Cad_Vinculo_Beneficio_Publico_Condicao` | `Reduz_Por_Acumulacao`: este é o menor de dois benefícios |
| `Cad_Rh_Regime_Proprio_Regra` (documento 358) | `Dobra_Limite_Doenca`: a lei dobra o limite na doença incapacitante |

As faixas da acumulação entram como uma tabela progressiva (`acumulacao_beneficios`), que muda junto com o salário mínimo. O laudo da doença grave e o valor da parcela dos 65 anos **já existem** no dicionário.

| **Nº** | **Regra** |
|------------|------------------------------------------------------------------------|
| **IN9** | O provento sai das parcelas do ato de concessão. Mês incompleto é por dia, em base 30 |
| **IN10** | Contribuição do inativo: alíquota pelo valor total, sobre o que passa do limite. Na pensão, sobre a pensão inteira, dividida pela cota |
| **IN11** | Cota de quem perde a condição não passa aos outros, salvo lei do ente. O ERP propõe a nova cota, e o RH confirma |
| **IN12** | Acumulação: quando o RH marca, o ERP paga o menor benefício pelas faixas e refaz a conta a cada mudança do mínimo |
| **IN13** | 65 anos: a parcela isenta vale desde o mês do aniversário, uma vez por pessoa em cada órgão e mês. O 13º tem a sua |
| **IN14** | Doença grave: isenta com laudo oficial vigente e não soma com a parcela dos 65 anos. O ERP avisa antes de o laudo vencer |
| **IN15** | A parcela isenta sai antes de comparar com os limites da Lei 15.270 |
| **IN16** | Cada valor isento vai ao eSocial em duas verbas: a que informa e a que reduz o tributável |
| **IN17** | Na pensão, o provento de quem faleceu é cortado no teto antes das cotas |
| **PV10** | Setor público: férias, terço, 13º e encargos são reconhecidos todo mês, pelo saldo, como na PV2. No relatório, o nome é obrigação, e não provisão |
| **PV11** | Encargo do efetivo: percentual do órgão sobre a parte que contribui. Comissionado e temporário: INSS da empresa. FGTS, nunca |
| **PV12** | Aposentado e pensionista: só o 13º, por conta de quem paga o benefício |
| **PV13** | O corte do teto reduz a obrigação e a baixa |
| **PV14** | O ERP lança nas contas do ente. Sem conta cadastrada, avisa e não lança |

# 7. O que foi testado

- **Cálculo:** 57 casos novos e 4.500 conferências sorteadas. Com os anteriores, **371 casos, todos certos**.
- **Imposto aos 65 anos:** nove valores publicados, de 5.000,00 a 15.000,00, conferem no centavo.
- **Obrigações:** férias tiradas, 13º pago e exoneração zeram o saldo, com diferença de até cinco centavos (dez, em quem está no teto).
- **Banco:** a cópia gerou o PostgreSQL sem erro, com 3.114 testes certos. O SQL Server foi só gerado.
- **Medido na cópia, com o 358:** 1.465 entidades e 17.298 campos.

**Mudou no documento 358:** o terço das férias na saída virou verba própria (`P131` e `P132`), porque a obrigação do terço é separada. Ele passa de 52 para 54 verbas.

**Como li as fontes.** No site oficial: a Constituição, a EC 103 (arts. 11, 23 e 24) e a IN 1.500, nos artigos citados. No arquivo oficial: o manual do S-1207 inteiro e o leiaute do S-5002, nos campos do imposto. Da NBC TSP 15 li o texto de 2018 até o item 51. Há uma versão nova, a R1, que **não consegui abrir**, e não sei se já vale. **Não li** o manual da contabilidade pública (MCASP). Os exemplos dos 65 anos vêm de sites privados.

**Não testei com arquivo real no eSocial** as duas verbas da isenção. A natureza do 13º do aposentado (5001) é leitura minha, porque a tabela não traz uma só para ele.

**Fora desta proposta:** militares.

# 8. Perguntas (respondidas em 28/12/2026)

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q359-1** | Mandar as isenções em duas verbas, a que informa e a que reduz? | **Sim.** Sem a segunda, o informe de rendimentos sai com o provento inteiro como tributável |
| **Q359-2** | Na acumulação, o RH marca o benefício menor e o ERP faz a conta? | **Sim.** O ERP não enxerga o benefício pago por outro órgão |
| **Q359-3** | A complementação paga pela própria empresa pública fica sem a parcela dos 65 anos até o contador responder? | **Sim.** Vira a pergunta C411 |
| **Q359-4** | Reconhecer férias e 13º do setor público no mesmo motor da provisão da CLT? | **Sim** |
| **Q359-5** | Deixar a contabilidade pública (empenho e orçamento) fora do ERP por enquanto? | Recomendei deixar para depois. **Você decidiu fazer agora:** documento 360 |
| **Q359-6** | Deixar a licença-prêmio mês a mês para quando houver a lei de um cliente? | **Sim.** Cada lei dá uma quantidade e um prazo |
