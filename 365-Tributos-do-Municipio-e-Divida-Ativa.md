# Tributos do Município e Dívida Ativa — Documento 365

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 2 (**aplicada na revisão 99**; documento 366)*

*Primeira parte da terceira etapa da contabilidade pública (Q360-3): «consolidar e próximo passo» (D-N963). A segunda parte traz convênios, precatórios, dívida pública e adiantamentos.*

# 1. Resposta

É o sistema com que a prefeitura **cobra**: IPTU, ITBI, ISS, taxas e contribuições, do cadastro do imóvel até a execução da dívida. São **29 tabelas, 293 campos e 21 regras**, no arquivo 22.

**O ERP já tinha impostos, mas do lado de quem paga.** Aqui é o lado de quem cobra. Por isso o cadastro de imóveis é outro.

**Quatro mudanças recentes que o sistema da prefeitura tem de seguir:**

| **O que mudou** | **Efeito** |
|--------------------------------|------------------------------------------|
| **O Código Tributário foi reformado** em 04/09/2026 ([LC 236/2026](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp236.htm)) | Prazo para inscrever a dívida, teto de multa, desconto na multa e regras de defesa |
| **Juros têm teto** (STF, 25/02/2026, [Tema 1217](https://tesesesumulas.com.br/tese/stf/1217)) | Correção e juros do município não passam da Selic |
| **IPTU por área é proibido** (STF, agosto de 2026, [Tema 1455](https://jusdocs.com/blog/iptu-aliquota-area-imovel-stf-tema-1455)) | A alíquota pode variar por valor, uso e localização, e não por metragem |
| **CIB, o «CPF do imóvel»** ([LC 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm), art. 266) | Prazo de 24 meses para os municípios que não são capital. Segundo um escritório, a Receita indica **01/01/2027** ([artigo](https://www.barbieriadvogados.com/cib-e-tributos-municipais-a-convergencia-inevitavel/)) |

# 2. O que a lei manda

**Criar o crédito.** O lançamento diz quanto, de quem e por quê, e só vale depois da notificação ([CTN](https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm), arts. 142 e 145). O município tem cinco anos para lançar (art. 173).

**IPTU.** Incide sobre o valor venal (art. 33). A prefeitura pode atualizá-lo **por decreto**, mas acima da inflação só com critérios escritos em lei ([Constituição](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm), art. 156, § 1º, III; [Súmula 160 do STJ](https://scon.stj.jus.br/SCON/sumstj/toc.jsp?sumula=160.num.)).

**ITBI.** A base é o preço à vista em condições normais de mercado. O município tem de **divulgar os critérios** da estimativa, e o comprador pode contestar com outra avaliação (CTN, art. 38, mudado em 2026).

**ISS.** Diminui de 2029 a 2032 e acaba em 2033. As alíquotas caem para 90%, 80%, 70% e 60%.

**Multa por auto de infração:**

| **Caso** | **Teto** |
|------------------------------------------|----------------|
| Comum | 75% do tributo |
| Fraude, sonegação ou conluio | 100% |
| Reincidência | 150% |

Quem paga no prazo da defesa tem 50% de desconto na multa. Parcelando no mesmo prazo, 40%. Depois, até a inscrição, 30% e 20% (arts. 113-A e 142, § 5º). A defesa é em **20 dias úteis** (art. 208-D). O município tem até setembro de 2028 para pôr os descontos na sua lei.

**Dívida ativa:**

- **Inscrever em 90 dias úteis** depois de vencido o prazo de pagar. A lei local pode dizer outro prazo (art. 201, § 3º).
- **Alguém confere antes:** se a dívida é certa, qual o valor e se pode ser cobrada (art. 201, § 2º).
- **O termo tem itens obrigatórios.** Faltando um, a cobrança é nula (arts. 202 e 203).
- **Prescreve em cinco anos.** Protesto, citação ou confissão da dívida **recomeçam a conta do zero** (art. 174).

**Justiça só no fim.** Antes da ação é preciso tentar acordo e protestar a dívida. Execução abaixo de **10.000,00**, parada há mais de um ano, é extinta ([Resolução CNJ 547/2024](https://atos.cnj.jus.br/files/compilado212506202607206a5e92325a6f2.pdf), arts. 1º a 3º).

# 3. Exemplos

As alíquotas e os índices são inventados. Cada município tem os seus.

**IPTU** de uma casa com terreno de 300 m² e 150 m² construídos:

| **Conta** | **Valor** |
|----------------------------------------------|----------------|
| Terreno: 300 × 800,00 | 240.000,00 |
| Construção: 150 × 2.000,00 × 0,80 pela idade | 240.000,00 |
| **Valor venal** | **480.000,00** |
| Até 100.000,00: 0,6% | 600,00 |
| De 100.000,00 a 300.000,00: 0,8% | 1.600,00 |
| Acima de 300.000,00: 1,0% | 1.800,00 |
| **IPTU do ano** | **4.000,00** |

**O teto da Selic.** Dívida de 1.000,00 com 24 meses de atraso, lei que manda cobrar inflação (10%) mais 1% ao mês, e Selic de 28% no período:

| | **Pela lei do município** | **Com o teto** |
|----------------------|----------------|----------------|
| Correção | 100,00 | 100,00 |
| Juros | 264,00 | 180,00 |
| **Correção e juros** | **364,00** | **280,00** |

A multa é cobrada à parte, e não entra nesse teto (leitura minha).

**Pagamento que não cobre tudo.** O contribuinte paga 1.600,00 e deve 2.900,00. A ordem é da lei (CTN, art. 163), e não da escolha dele:

| **Ordem** | **Dívida** | **Devia** | **Baixa** |
|------------|--------------------------------|----------------|----------------|
| 1 | Contribuição de melhoria | 300,00 | 300,00 |
| 2 | Taxa do lixo de 2024 | 200,00 | 200,00 |
| 3 | IPTU de 2023, que prescreve antes | 900,00 | 900,00 |
| 4 | IPTU de 2024 | 1.000,00 | 200,00 |
| 5 | Taxa que herdou com a empresa comprada | 500,00 | 0,00 |

# 4. O que muda no dicionário

| **Grupo** | **Tabelas** |
|--------------------|----------------------------------------|
| **Cadastros** | `Cad_Zona_Fiscal` · `Cad_Imovel_Fiscal`, com `_Caracteristica` e `_Titular` · `Cad_Inscricao_Mobiliaria` |
| **A lei do município** | `Cad_Tributo_Municipal`, com `_Aliquota` e `_Encargo` · `Cad_Planta_Valores` · `Cad_Beneficio_Tributario_Municipal` · `Mov_Beneficio_Tributario_Concessao` |
| **O crédito** | `Mov_Lancamento_Tributario` e `_Memoria` · `Mov_Transmissao_Imovel` · `Mov_Auto_Infracao_Municipal` · `Mov_Credito_Parcela` · `Mov_Credito_Evento` · `Mov_Arrecadacao_Municipal` e `_Item` |
| **Dívida ativa** | `Mov_Divida_Ativa`, com `_Credito` e `_Corresponsavel` · `Mov_Certidao_Divida_Ativa` · `Mov_Cobranca_Divida_Ativa` |
| **Acordos e certidões** | `Mov_Parcelamento_Municipal`, com `_Debito` e `_Parcela` · `Mov_Certidao_Negativa_Municipal` · `Mov_Perda_Credito_Municipal` |

**Aproveita o que já existe:** contribuintes, bancos e Pix, processos do jurídico, assinatura digital e a arrecadação da primeira etapa.

| **Nº** | **Regra** |
|------------|------------------------------------------------------------------------|
| **TM1** | Tudo o que é alíquota, valor, desconto, juro e multa é da lei do município, com vigência. O ERP não traz padrão |
| **TM2** | O lançamento usa o cadastro e a lei da data do fato gerador. Mudar o cadastro depois não muda o imposto lançado |
| **TM3** | Cada lançamento guarda a conta, linha por linha. O contribuinte a vê |
| **TM4** | Alíquota de IPTU por área do imóvel: o ERP não aceita |
| **TM5** | Valor venal acima da inflação por decreto: o ERP pede a lei que traz os critérios |
| **TM6** | ITBI: parte do valor declarado. Para usar outro, pede o motivo e a memória da estimativa, e abre prazo para contestar |
| **TM7** | ISS: a alíquota efetiva cai de 2029 a 2032 e acaba em 2033, sem mudar o cadastro |
| **TM8** | Correção e juros somados não passam da Selic do período. O ERP corta no teto e mostra o corte |
| **TM9** | Multa de ofício acima do teto da lei: **o ERP impede** |
| **TM10** | Pagamento parcial segue a ordem do art. 163. Pago a mais vira valor a devolver |
| **TM11** | O mesmo pagamento não baixa duas vezes: a chave do banco ou do Pix é única |
| **TM12** | Benefício novo mostra a renúncia e consulta o art. 41-A da LRF (documento 363) |
| **TM13** | O prazo de inscrever conta em dias úteis. O ERP avisa com 30 e 10 dias e monta o lote |
| **TM14** | Só entra em dívida ativa o que uma pessoa conferiu. Crédito suspenso ou não notificado fica fora |
| **TM15** | Termo e certidão sem algum item obrigatório: **o ERP impede** |
| **TM16** | Cada evento recalcula a prescrição. O ERP avisa com 12, 6 e 3 meses |
| **TM17** | Cobrança em ordem: notificação com proposta de acordo, protesto e, por último, a Justiça |
| **TM18** | Execução abaixo do limite, sem bens conhecidos: o ERP não propõe |
| **TM19** | Parcelamento suspende a cobrança e a prescrição. Rompido, a dívida volta com o que falta, e a conta dos cinco anos recomeça |
| **TM20** | Certidão sai na hora: negativa, positiva com efeito de negativa ou positiva. Dívida só parcelada ou suspensa não impede |
| **TM21** | Dado do contribuinte é sigiloso. Inscrição em dívida ativa e parcelamento podem ser publicados (CTN, art. 198) |

# 5. A contabilidade

O imposto lançado já é **a receber**, antes de alguém pagar. A receita do orçamento só entra com o dinheiro.

| **Fato** | **Débito** | **Crédito** |
|------------------------------|----------------------|----------------------|
| Lançamento do IPTU | 1.1.2.2 A receber | 4.1.1.2 Receita patrimonial |
| Provável perda | 3.6.1 | 1.1.2.9 |
| Inscrição em dívida ativa | 1.2.1.1.1 Dívida ativa | 1.1.2.2 |
| Recebimento | 1.1.1 Caixa | 1.1.2.2 ou dívida ativa |
| Cancelamento | 3.6.5 | Dívida ativa |

**Isso muda um roteiro da primeira etapa:** o recebimento de imposto já lançado não é ganho novo, e sim troca de crédito por caixa.

As contas vêm da [instrução do Tesouro de 2013](https://helios.fazenda.mg.gov.br/governo/contadoria_geral/legislacao/tipolegisl/ipc02.pdf) e da [orientação do Paraná de 2025](https://siafic.fazenda.pr.gov.br/sites/siafic/arquivos_restritos/files/documento/2025-05/otc_n_007x_2025_divida_ativa_vf.pdf). As duas **divergem** nos últimos números, e por isso só mostrei o começo. Entram como provisórias, até o PCASP de 2027.

# 6. O que foi testado

- **Cálculo:** 37 casos certos e 24.000 conferências sorteadas, de IPTU, encargos, multa, pagamento parcial, prescrição e certidão.
- **Banco:** a cópia gerou o PostgreSQL sem erro, com 3.310 testes certos. O SQL Server foi só gerado.
- **Medido:** 1.555 entidades e 18.179 campos (antes, 1.526 e 17.886).

# 7. Como li as fontes

- **No site oficial:** o CTN já com as mudanças de 2026, a LC 236, a Lei 6.830, a LC 214 e a Constituição, nos artigos citados.
- **Por leitor de páginas:** a Resolução CNJ 547 inteira e a Súmula 160. O Tema 1217 li num site que reproduz a tese. O **Tema 1455, só num blog de advogados**: as páginas do STF não abriram.
- **Não achei confirmação** de que o prazo do CIB é 01/01/2027. A lei fala em 24 meses, e a data é a que um escritório atribui à Receita.
- **Não li** o formato do envio ao Sinter, o sistema que dá o CIB.
- **De memória:** a Justiça não aplica à dívida **tributária** a pausa de 180 dias da Lei 6.830 (art. 2º, § 3º), e o prazo do IPTU corre do dia seguinte ao vencimento. Ver a Q365-4.
- **Sem carga:** alíquotas, planta de valores e prazos são de cada município.

# 8. Perguntas

*Aprovadas em 28/12/2026, todas pela recomendação (D-N964).*

| **Nº** | **Pergunta** | **Recomendação** |
|------------|--------------------------------|------------------------------|
| **Q365-1** | Correção e juros acima da Selic: o ERP corta no teto e avisa, mesmo que a lei do município diga outra coisa? | **Sim.** É tese do STF |
| **Q365-2** | O ERP monta o lote da dívida ativa, e uma pessoa confere e assina? | **Sim.** A lei exige o controle |
| **Q365-3** | Dívida abaixo de 10.000,00 vai a protesto, e não à Justiça, salvo com bens conhecidos? | **Sim** |
| **Q365-4** | A prescrição é contada **sem** a pausa de 180 dias, que é a conta mais curta? | **Sim.** Se a pausa valer, sobra prazo. Se não valer, a dívida não se perde |
| **Q365-5** | A nota de serviço continua no sistema nacional, e o ERP só importa as notas para cobrar o ISS? | **Sim** |
| **Q365-6** | Tributos pode ser vendido sozinho, a uma prefeitura que já tem outra contabilidade? | **Sim.** Arrecadação é um sistema que se integra ao oficial (documento 360) |

**De você, se houver cliente:** o código tributário do município, a planta de valores e os decretos do ano. Sem eles, o ERP não calcula.
