# Desenho do Preço de Gôndola da NF-e e da NFC-e — Documento 315

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Versão 7 (11/12/2026): você escreveu **«o preço de gôndola não vai para nenhum registro fiscal, pois ele é só para demonstrar ao consumidor final o preço que ele realmente vai pagar»** (D-N873). **Regra nova, a GD10:** o preço de gôndola é **valor só de demonstração**, nunca vai a registro fiscal nenhum (XML, SPED, EFD, ECD, apuração, livros) e nunca é base de cálculo de tributo. Antes isso estava escrito como «provisório até o contador responder»; agora é **regra definitiva**. O que fica provisório é só **a fórmula** (C388), porque o consumidor vê o valor no DANFE. Nada aplicado.*

*Versão 6 (11/12/2026): você respondeu **«Q315-5 - Sim tem que usar as duas formulas, pois se for ler um DANFE ele vai ter esta interpretação. Lembrando que este preço de gôndola é para um processo de transição até aparecer os campos específicos na nota para isto»** (D-N872). **Q315-5 aprovada:** a GD2 usa **a ida e a volta** (ICMS por dentro) e o ajuste de texto da GD9 entra (**leitura minha**: o «sim» vale para as duas partes da pergunta). **Razão que você deu:** quem lê o DANFE vai interpretar o preço de gôndola assim, então as duas contas têm de bater com o que está impresso. **Reforço da natureza transitória** na GD6 (leitura minha): os campos e o parâmetro existem **só até o leiaute ter campos próprios**; depois a vigência fecha e o valor vem do XML. **Resta só a Q315-4, ao contador (C388).** Nada aplicado.*

*Versão 5 (11/12/2026): você colou um texto sobre a Reforma Tributária (IBS e CBS **por fora**, ICMS e ISS **por dentro** na transição) com a **fórmula de formação** do preço de gôndola (ida) e a **fórmula reversa** (volta), e eu li quatro das páginas citadas. **Mudanças:** (1) a **GD2** passa a usar **as suas duas fórmulas**, com o ICMS (ou o ISS) **por dentro**, **como regra provisória e em parâmetro**; a minha fórmula da versão 4 (`líquido + tributos ÷ quantidade`) **ignorava o ICMS por dentro**; (2) **GD9 nova**: o **líquido** da NT 2026.008 é «sem qualquer tributo», e o texto do dicionário diz só «sem IBS, CBS e IS»; (3) **parâmetro novo** `gondola_regra_formacao`; (4) **Q315-5 nova** (usar as suas fórmulas); (5) **C388 ampliada** no documento 188. **As páginas são fontes secundárias, não são a lei, e divergem entre si na ordem das bases** (seção 2.1). Nada aplicado.*

*Versão 4 (10/12/2026, com ajuste de 11/12/2026): a **Q315-4 foi escrita no documento 188 (C388)**, com a redação corrigida («por fora», e não «por dentro»), porque você aprovou o desenho (D-N867) e as Q316-1 a Q316-4 (D-N869).*

*Versão 4 (10/12/2026): conferi a **emissão da NFC-e** (documento 316) e achei **uma regra nova, a GD8**: quando o `vNFTot` está preenchido, a NT 2025.002 v1.60 compara a **soma dos pagamentos** (e o troco) com o `vNFTot`, e não com o `vNF`. Li também que o **`vItem` e o `vNFTot` já existem no XML** (item e total **com todos os tributos**): o **limite** da seção 7 fica respondido. **O desenho não muda** (continua até 4 campos e 1 parâmetro); **passam a ser 8 regras (GD1 a GD8)**. Nada aplicado.*

*Versão 3 (10/12/2026): você respondeu **«sim o arredondamento no total do item»** e **«sim guarda do vNFTot»** (D-N867). **Q315-2 e Q315-3 aprovadas como recomendação:** o ERP **arredonda o total do item** (`Valor_Total_Gondola` a 2 casas), **ajusta a diferença de centavos no último item da nota**, com aviso, e a regra é **parâmetro**; e **guarda o `vNFTot`** em `Valor_Total_Final_Nf`. **Sobra só a Q315-4** (a fórmula, ao contador). **Nada aplicado**: o desenho entra no próximo «consolidar».*

*Versão 2 (10/12/2026): você escreveu **«o preço de gôndola é o preço com os tributos»** (D-N866). **Li como resposta à Q315-1:** o preço de venda **já vem com IBS, CBS e IS**, então vale a **GD2 (a)**: o ERP **guarda** o preço como veio e o **líquido** (e o `vUnCom`) **sai por subtração**; a GD2 (b) fica só como reserva para o item cujo preço venha sem tributos (por exemplo, uma venda fora do varejo). Se você quis dizer só a definição, e não que a Mlegate fixa o preço assim, diga e a Q315-1 volta. **Nada aplicado.***

*Alberto respondeu à Q-N5-7 (MO-05): **«preço de gôndola, tem que guardar e calcular ele também»** (D-N865). Depois de responder «sim emite NFC-e» à Q-N5-6 (D-N864), o preço de gôndola passa a valer para a NFC-e e para a NF-e. Este documento é **proposta**: **nada foi aplicado ao dicionário** (só entra no próximo «consolidar»). Li o texto da **NT 2026.010 v1.10** (DANFE da NF-e) e do **Manual do DANFE da NFC-e v6.1** (proposta); o que é leitura minha vem dito.*

# 1. Resumo

O **preço de gôndola** é o preço unitário **anunciado ao adquirente, já com IBS, CBS e IS**. As duas fontes mandam o DANFE imprimir esse preço no **valor unitário** e no **valor total do item**, **mesmo que difiram de `vUnCom` e de `vProd` do XML**, até o leiaute ganhar campos próprios dos valores finais. O XML **não muda**: o preço de gôndola é um **valor do ERP**, fora do XML.

Pela sua decisão, o ERP **guarda** o preço de gôndola no item da nota de saída e **o calcula** quando o preço de venda não foi fixado já com os tributos. O dicionário **já tem** o valor unitário e o valor total **líquidos** do item (`Valor_Unitario_Liquido` e `Valor_Total_Liquido`, a `vUnComLiq` e a `vProdLiq` da NT 2026.008, «sem IBS, CBS e Imposto Seletivo»), e os valores de IBS, CBS e IS de cada item vêm do cálculo tributário que já existe. Falta o **resultado comercial**.

**Proposta, se você aprovar:** **nenhuma entidade nova e até quatro campos** (três no item da nota de saída e um no cabeçalho da nota), **dois parâmetros com vigência** e **dez regras (GD1 a GD10)**. Uma pergunta aberta (seção 5): a Q315-4, ao contador (C388); a Q315-1, a Q315-2, a Q315-3 e a Q315-5 foram respondidas (versões 2, 3 e 6).

# 2. O que as duas fontes dizem

| Ponto | NT 2026.010 v1.10 (DANFE da NF-e) | Manual do DANFE da NFC-e v6.1 (proposta) |
|---|---|---|
| **Valor unitário impresso** | O preço **efetivamente anunciado ou pactuado**, **já incluindo IBS, CBS e IS**, quando incidentes. No varejo, é o **valor de gôndola** (4.8) | O valor unitário corresponde ao preço anunciado (valor de gôndola), incluindo IBS, CBS e IS, **ainda que não corresponda a `vUnCom`** |
| **Valor total do item** | **Quantidade (`qCom`) × o preço unitário comercial impresso**, antes dos descontos e acréscimos destacados no item (4.9) | A **quantidade comercializada × o preço anunciado**, ainda que não corresponda a `vProd` |
| **Frete, seguro, outras despesas, desconto** | Os valores **comerciais** efetivamente acrescidos ou deduzidos, considerando os efeitos dos novos tributos; podem divergir de `vFrete`, `vSeg`, `vOutro` e `vDesc` (4.10) | Não trata |
| **Total da nota** | O «VALOR TOTAL DA NOTA» é o **preço final efetivamente cobrado**, sem duplicidade; **coincide com `vNFTot` (W60) quando informado**; a igualdade será exigida quando o `vNFTot` for obrigatório (4.11) | Não trata separadamente |
| **Tributos no DANFE** | Os valores de IBS, CBS e IS vêm dos campos do XML e **não podem ser somados de novo**, porque já estão no preço comercial (4.12) | Bloco «meramente informativo»: **o tributo já integra o valor exibido, não pode ser somado de novo ao total do item**; sem estimativa; podem ser omitidos os que não incidem |
| **Regra transitória** | Vale **até o leiaute da NF-e ter campo próprio** de valor final; a informação impressa **não altera nem substitui o XML autorizado** (4.8, 4.9, 4.13) | Vale **até o leiaute da NFC-e ter os campos específicos** |
| **Prazo** | Implantação **até 01/2027** (leitura do documento MO-05) | Proposta (manual ainda em consulta) |

## 2.1 As fórmulas que você colou e o que as páginas dizem (v5)

O texto que você colou diz: **(ida, preço fixado sem tributos)** preço de gôndola = valor líquido × (1 + alíquota de IBS + CBS + IS) ÷ (1 − alíquota de ICMS); **(volta, preço final conhecido)** valor líquido = preço de gôndola × (1 − alíquota de ICMS) ÷ (1 + alíquota de IBS + CBS + IS). Ou seja: IBS, CBS e IS entram **por fora** (sobre o líquido) e o ICMS entra **por dentro** (sobre o total já com IBS, CBS e IS).

Li quatro das páginas que você citou (SACFiscal, Contábeis, Vectigalia e APET). **Nenhuma é a lei** e elas **dizem coisas diferentes**: a **SACFiscal** traz **exatamente essa ida e volta** com exemplo, mas diz que **não é fórmula universal** e que parte de uma **orientação da Receita Estadual do Paraná** (outubro de 2026) de que IBS, CBS e IS **integram a base do ICMS**; a **Vectigalia** cita a LC 214, art. 12, § 2º, I e V (ICMS, ISS, PIS e Cofins **fora da base** do IBS e da CBS de 2026 a 2032) e dá só a ida do IBS e da CBS; a **Contábeis** não dá fórmula; a **APET** diz que a **maioria dos Estados** entende que a CBS entra na base do ICMS e que o ponto é **litigioso**. **Leitura minha:** as quatro são compatíveis com **duas bases diferentes** (a do IBS e da CBS **sem** o ICMS, que está na lei; a do ICMS **com** o IBS e a CBS, que é **orientação estadual em disputa**), mas **a segunda parte não está na lei que li**. O que **já está** nos seus documentos: o dicionário tem `Cad_Regra_Base_Calculo_Cbs` (documento 156, D-N463), com a exclusão do ICMS, do ISS, do PIS e da Cofins da base do IBS e da CBS **de 01/01/2026 a 31/12/2032**.

# 3. Onde isto entra no dicionário

Pontos que já existem (`Mov_Nota_Fiscal_Saida_Item`, arquivo 05): `Valor_Unitario` e `Valor_Total` (o que foi para o XML), `Valor_Unitario_Liquido` e `Valor_Total_Liquido` (líquidos de IBS, CBS e IS), `Valor_Desconto_Item`, `Valor_Frete_Item` e `Valor_Tributos_Aproximados` (Lei 12.741, que **continua separado** do bloco de IBS, CBS e IS). **Não achei** no dicionário o preço de gôndola nem o `vNFTot` (W60); o MO-05 já os listava como faltantes.

# 4. O desenho proposto

## 4.1 Campos (nenhuma entidade nova)

| Entidade | Campo | O que é |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item` | `Valor_Unitario_Gondola` (número, opcional) | O preço unitário comercial anunciado ao adquirente, **com IBS, CBS e IS**. Congelado na emissão, como os outros campos do item. **Não vai no XML** |
| `Mov_Nota_Fiscal_Saida_Item` | `Valor_Total_Gondola` (número, opcional) | **`Quantidade` × `Valor_Unitario_Gondola`**, antes dos descontos e acréscimos do item (NT 4.9) |
| `Mov_Nota_Fiscal_Saida_Item` | `Origem_Valor_Gondola` (enumeração {informado, calculado}, opcional) | Se o preço veio **já com tributos** (informado, do pedido ou da tabela) ou foi **calculado** pelo ERP |
| `Mov_Nota_Fiscal_Saida` | `Valor_Total_Final_Nf` (número, opcional) | O `vNFTot` (W60): o total final cobrado, com os novos tributos. **Facultativo hoje, obrigatório depois**; você disse sim à Q315-3 (D-N867) |

## 4.2 Regras (leitura minha, a confirmar)

- **GD1. O que é.** O preço de gôndola é o preço unitário **anunciado ou pactuado com o adquirente, com IBS, CBS e IS incluídos**. Vale para **NFC-e e NF-e**; no varejo o preço de gôndola é o preço do produto na prateleira ou na tela.
- **GD2. Como se obtém (guardar e calcular; v5).** (a) Se o preço de venda **foi fixado já com os tributos** (a tabela ou o pedido diz que inclui IBS, CBS e IS), o ERP **guarda** o preço como veio (`Origem_Valor_Gondola` = informado) e o **líquido** sai pela **fórmula reversa**: `Valor_Unitario_Liquido` = preço de gôndola × (1 − alíquota do ICMS ou ISS) ÷ (1 + alíquotas de IBS, CBS e IS) (**na versão 3 eu tinha dito «por subtração»; a subtração não separa o ICMS por dentro**). (b) Se o preço foi fixado **sem** os tributos, o ERP **calcula** a **ida**: `Valor_Unitario_Gondola` = `Valor_Unitario_Liquido` × (1 + alíquotas de IBS, CBS e IS) ÷ (1 − alíquota do ICMS ou ISS) (`Origem_Valor_Gondola` = calculado). **As fórmulas são as do texto que você colou (seção 2.1), valem como regra provisória e ficam no parâmetro `gondola_regra_formacao`**: o valor `icms_por_dentro` é essa ida e volta; o valor `tributos_novos_por_fora` é a fórmula da versão 4 (`líquido + (IBS + CBS + IS) ÷ quantidade`, sem ICMS por dentro), que **só serve** se o contador disser que o líquido da NT já traz o ICMS. **Item sem ICMS nem ISS** (alíquota zero) usa o denominador 1. **Alíquota específica do IS** (por unidade, e não percentual) e **PIS e Cofins de 2026** (também por dentro no preço) **não estão no texto colado**: ficam para a C388.
- **GD3. Total do item.** `Valor_Total_Gondola` = `Quantidade` × `Valor_Unitario_Gondola`, antes dos descontos e acréscimos destacados no item (NT 4.9). O desconto, o frete, o seguro e as outras despesas **comerciais** seguem as colunas próprias do DANFE (NT 4.10).
- **GD4. Total da nota.** O «valor total da nota» comercial é o **preço final cobrado do adquirente**, sem somar de novo os tributos (NT 4.11 e 4.12). Se o `vNFTot` foi informado, **os dois coincidem**; a diferença gera **aviso** (não bloqueia a emissão: o DANFE não altera o XML). Quando o `vNFTot` for obrigatório, a diferença passa a **bloquear** (parâmetro com vigência).
- **GD5. DANFE da NFC-e.** Valor unitário e valor total do item impressos **vêm do preço de gôndola**; o bloco «tributos meramente informativos» traz os **totais de IBS, CBS e IS do XML**, **sem estimativa e sem valor fictício**, depois do «Valor a Pagar» e das formas de pagamento; a exibição por item é facultativa. No DANFE **resumido** só vão os totais.
- **GD6. Quando valer (parâmetro).** Um parâmetro com vigência, `danfe_imprime_valor_gondola`, liga a regra **enquanto** o leiaute não tiver campo próprio dos valores finais; quando a NT ou o MOC mudarem, a vigência fecha e o preço final passa a vir do campo oficial. **A data não é código.** **Transitório (v6, D-N872):** o preço de gôndola é um **processo de transição**: os três campos do item (`Valor_Unitario_Gondola`, `Valor_Total_Gondola`, `Origem_Valor_Gondola`) e o parâmetro `gondola_regra_formacao` valem **até aparecerem os campos específicos na nota**; quando a vigência fechar, o DANFE passa a imprimir o valor oficial do XML e as notas já emitidas **mantêm** o preço de gôndola que tinham (leitura minha: o histórico não se apaga).
- **GD7. O XML não muda.** `vUnCom`, `vProd`, `vFrete`, `vSeg`, `vDesc`, `vOutro` e `vNF` ficam como o cálculo fiscal os produziu; o preço de gôndola **não substitui** nenhum deles.
- **GD8. Pagamento e troco (NFC-e e NF-e).** Se `Valor_Total_Final_Nf` (`vNFTot`) está preenchido, a **soma dos pagamentos** (`Mov_Nota_Fiscal_Saida_Pagamento.Valor_Pagamento`) **não pode ser menor** que ele (rejeição 865), **exige troco** se for maior (866) e o **troco** se confere com a diferença (869) (NT 2025.002 v1.60, YA03-10, YA03-20 e YA09-10; para o modelo 55 a YA03-10 é «implementação futura», e **para o 65 o texto não diz «futura»**: leitura minha). **Aviso** até a vigência da obrigação, **bloqueio** depois (parâmetro com vigência, como a GD4). Com o arredondamento da Q315-2, o `vNFTot` é a **soma dos totais dos itens** (`vItem`), que é o que a W60-10 pede.

- **GD9. O que é «líquido» (v5).** A NT 2026.008 define `vProdLiq` e `vUnComLiq` **«sem qualquer tributo»** (e «sem a inclusão de tributos»), e o `vProd` como o valor com os tributos **desconsiderados IBS, CBS e IS**. O dicionário descreve `Valor_Unitario_Liquido` e `Valor_Total_Liquido` como **«sem IBS, CBS e IS»**, **mais estreito** que o texto da NT: a diferença é o **ICMS, o ISS, o PIS e a Cofins**. **Proposta de ajuste de texto, sem campo:** a descrição dos dois campos passa a dizer «sem tributo algum (NT 2026.008)». É a base da fórmula da GD2. **Releio a NT na carga**; e a NT tem uma **tensão interna** (a regra VB01-10 escreve o `vItem` a partir do `vProd` «que contém vIBS, vCBS e vIS», e o texto do campo diz que o IBS e a CBS são calculados **por fora**), que vai ao contador (C388, item e).

- **GD10. Só demonstração, nunca registro fiscal (v7, D-N873).** O preço de gôndola (`Valor_Unitario_Gondola`, `Valor_Total_Gondola` e `Origem_Valor_Gondola`) existe **só para mostrar ao consumidor final o preço que ele realmente vai pagar**. Ele **não entra** em XML, SPED, EFD, ECD, escrituração, livro nem apuração, **não serve de base** de nenhum tributo e **não alimenta** nenhum cálculo fiscal: o cálculo fiscal parte do que o motor tributário produziu (`vUnCom`, `vProd`, IBS, CBS, IS e os demais). Os campos ficam no item da nota de saída **como valor do ERP**, fora de qualquer exportação fiscal; as rotinas de geração de arquivo **ignoram** esses campos (leitura minha: a carga e a auditoria conferem que nenhuma exportação os lê). Aparece **só** onde o consumidor lê: DANFE, tela, recibo e etiqueta. **Não confundir** com o `Valor_Total_Final_Nf` (`vNFTot`, W60), que **é** campo oficial do XML e **não** é o preço de gôndola.

## 4.3 Parâmetros novos (propostos)

| Parâmetro | Dono | Valor inicial | Observação |
|---|---|---|---|
| `danfe_imprime_valor_gondola` | Fiscal | verdadeiro, a partir de **01/01/2027** | Valor inicial meu: a NT 2026.010 diz «implantação até 01/2027»; a data da NFC-e depende da aprovação do manual v6.1 |
| `gondola_regra_formacao` (v5) | Fiscal | `icms_por_dentro` | {icms_por_dentro, tributos_novos_por_fora}: a regra da GD2. Valor inicial = as fórmulas que você colou, **provisório até a C388** |

# 5. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q315-1** | *Respondida em 10/12/2026 (D-N866):* o preço de gôndola é o preço **com os tributos** (lido como: o preço de venda já vem com IBS, CBS e IS; GD2 (a)). Se existir venda com preço **sem** tributos, a GD2 (b) calcula | *Sem recomendação pendente* |
| **Q315-2** | *Respondida em 10/12/2026 (D-N867): «sim o arredondamento no total do item».* Arredonda-se o **total do item** a 2 casas; a diferença de centavos vai para o **último item** da nota, com aviso; parâmetro, para trocar a regra sem código | *Aprovada* |
| **Q315-3** | *Respondida em 10/12/2026 (D-N867): «sim guarda do vNFTot».* `Valor_Total_Final_Nf` (opcional) entra no cabeçalho da nota de saída | *Aprovada* |
| **Q315-4** | **(Contador)** *Escrita no documento 188 como **C388** em 11/12/2026 (D-N869), **ampliada na versão 5** (D-N871).* A fórmula do preço de gôndola: o IBS e a CBS são calculados **por fora** (NT 2026.008) e o ICMS **por dentro**; qual é a **ordem das bases**, o que a NT chama de líquido e como tratar PIS, Cofins, ISS e a alíquota específica do IS | Aguarda o contador; até a resposta, vale a fórmula **provisória** da GD2; o preço de gôndola **nunca vai a registro fiscal** (GD10, regra definitiva) |
| **Q315-5** | *Respondida em 11/12/2026 (D-N872): «Sim tem que usar as duas fórmulas, pois se for ler um DANFE ele vai ter esta interpretação.»* Usar a ida e a volta (ICMS por dentro) na GD2, com o ajuste de texto da GD9 | *Aprovada.* Parâmetro `gondola_regra_formacao` para trocar quando o contador responder (C388) |

# 6. Efeito se você aprovar

**Dicionário (v6):** nenhuma entidade nova e **até 4 campos** (3 no item e 1 no cabeçalho da nota), **2 parâmetros**, **10 regras** (GD1 a GD10) e **1 ajuste de texto** (a descrição de `Valor_Unitario_Liquido` e `Valor_Total_Liquido`, GD9). **Documento 38:** a Q-N5-7 já saiu daqui (respondida); a Q315-5 foi respondida (nada entra no 38). **Documento 188:** a Q315-4 está escrita e foi ampliada (C388).

# 7. Limites

- **Respondido na versão 4 (documento 316):** o leiaute **já tem** o `vItem` (VB01, total do item com todos os tributos) e o `vNFTot` (W60, soma dos `vItem`), implementação em homologação em 29/03/2027 e em produção em 26/04/2027 para a W60 (NT 2025.002 v1.60). O `vItem` **não é** o preço de gôndola (vem **depois** dos descontos e acréscimos do item) e continua **derivado**. O DANFE segue o preço de gôndola **até a NT mudar**.
- As **fórmulas da GD2** vêm de **fontes secundárias** (páginas de contabilidade) que **não li como lei**: a ordem das bases do ICMS e do IBS e da CBS **não conferi na LC 214 nem em norma estadual**; as notas técnicas só dizem o que o preço **inclui**. As outras páginas do seu texto (Mannrich e Vasconcelos, o vídeo e o fórum da Contábeis) **não foram lidas**.
- O **manual do DANFE da NFC-e v6.1** é **proposta**, ainda sujeita a mudança.
- A conferência da **emissão da NFC-e** (QR Code, CSC, contingência off-line) está no **documento 316**.
