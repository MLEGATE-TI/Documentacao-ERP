# Desenho do Preço de Gôndola da NF-e e da NFC-e — Documento 315

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Versão 4 (10/12/2026): conferi a **emissão da NFC-e** (documento 316) e achei **uma regra nova, a GD8**: quando o `vNFTot` está preenchido, a NT 2025.002 v1.60 compara a **soma dos pagamentos** (e o troco) com o `vNFTot`, e não com o `vNF`. Li também que o **`vItem` e o `vNFTot` já existem no XML** (item e total **com todos os tributos**): o **limite** da seção 7 fica respondido. **O desenho não muda** (continua até 4 campos e 1 parâmetro); **passam a ser 8 regras (GD1 a GD8)**. Nada aplicado.*

*Versão 3 (10/12/2026): você respondeu **«sim o arredondamento no total do item»** e **«sim guarda do vNFTot»** (D-N867). **Q315-2 e Q315-3 aprovadas como recomendação:** o ERP **arredonda o total do item** (`Valor_Total_Gondola` a 2 casas), **ajusta a diferença de centavos no último item da nota**, com aviso, e a regra é **parâmetro**; e **guarda o `vNFTot`** em `Valor_Total_Final_Nf`. **Sobra só a Q315-4** (a fórmula, ao contador). **Nada aplicado**: o desenho entra no próximo «consolidar».*

*Versão 2 (10/12/2026): você escreveu **«o preço de gôndola é o preço com os tributos»** (D-N866). **Li como resposta à Q315-1:** o preço de venda **já vem com IBS, CBS e IS**, então vale a **GD2 (a)**: o ERP **guarda** o preço como veio e o **líquido** (e o `vUnCom`) **sai por subtração**; a GD2 (b) fica só como reserva para o item cujo preço venha sem tributos (por exemplo, uma venda fora do varejo). Se você quis dizer só a definição, e não que a Mlegate fixa o preço assim, diga e a Q315-1 volta. **Nada aplicado.***

*Alberto respondeu à Q-N5-7 (MO-05): **«preço de gôndola, tem que guardar e calcular ele também»** (D-N865). Depois de responder «sim emite NFC-e» à Q-N5-6 (D-N864), o preço de gôndola passa a valer para a NFC-e e para a NF-e. Este documento é **proposta**: **nada foi aplicado ao dicionário** (só entra no próximo «consolidar»). Li o texto da **NT 2026.010 v1.10** (DANFE da NF-e) e do **Manual do DANFE da NFC-e v6.1** (proposta); o que é leitura minha vem dito.*

# 1. Resumo

O **preço de gôndola** é o preço unitário **anunciado ao adquirente, já com IBS, CBS e IS**. As duas fontes mandam o DANFE imprimir esse preço no **valor unitário** e no **valor total do item**, **mesmo que difiram de `vUnCom` e de `vProd` do XML**, até o leiaute ganhar campos próprios dos valores finais. O XML **não muda**: o preço de gôndola é um **valor do ERP**, fora do XML.

Pela sua decisão, o ERP **guarda** o preço de gôndola no item da nota de saída e **o calcula** quando o preço de venda não foi fixado já com os tributos. O dicionário **já tem** o valor unitário e o valor total **líquidos** do item (`Valor_Unitario_Liquido` e `Valor_Total_Liquido`, a `vUnComLiq` e a `vProdLiq` da NT 2026.008, «sem IBS, CBS e Imposto Seletivo»), e os valores de IBS, CBS e IS de cada item vêm do cálculo tributário que já existe. Falta o **resultado comercial**.

**Proposta, se você aprovar:** **nenhuma entidade nova e até quatro campos** (três no item da nota de saída e um no cabeçalho da nota), **um parâmetro com vigência** e **oito regras (GD1 a GD8)**. Uma pergunta aberta (seção 5): a Q315-1, a Q315-2 e a Q315-3 foram respondidas (versões 2 e 3).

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
- **GD2. Como se obtém (guardar e calcular).** (a) Se o preço de venda **foi fixado já com os tributos** (a tabela ou o pedido diz que inclui IBS, CBS e IS), o ERP **guarda** o preço como veio (`Origem_Valor_Gondola` = informado) e o **líquido** sai por subtração. (b) Se o preço foi fixado **sem** os tributos, o ERP **calcula**: `Valor_Unitario_Gondola` = `Valor_Unitario_Liquido` + (IBS + CBS + IS do item) ÷ `Quantidade` (`Origem_Valor_Gondola` = calculado). A fórmula é **leitura minha**: as notas técnicas definem o preço como «já incluindo» os três tributos e o líquido como «sem» eles, mas **não trazem a fórmula** (Q315-4).
- **GD3. Total do item.** `Valor_Total_Gondola` = `Quantidade` × `Valor_Unitario_Gondola`, antes dos descontos e acréscimos destacados no item (NT 4.9). O desconto, o frete, o seguro e as outras despesas **comerciais** seguem as colunas próprias do DANFE (NT 4.10).
- **GD4. Total da nota.** O «valor total da nota» comercial é o **preço final cobrado do adquirente**, sem somar de novo os tributos (NT 4.11 e 4.12). Se o `vNFTot` foi informado, **os dois coincidem**; a diferença gera **aviso** (não bloqueia a emissão: o DANFE não altera o XML). Quando o `vNFTot` for obrigatório, a diferença passa a **bloquear** (parâmetro com vigência).
- **GD5. DANFE da NFC-e.** Valor unitário e valor total do item impressos **vêm do preço de gôndola**; o bloco «tributos meramente informativos» traz os **totais de IBS, CBS e IS do XML**, **sem estimativa e sem valor fictício**, depois do «Valor a Pagar» e das formas de pagamento; a exibição por item é facultativa. No DANFE **resumido** só vão os totais.
- **GD6. Quando valer (parâmetro).** Um parâmetro com vigência, `danfe_imprime_valor_gondola`, liga a regra **enquanto** o leiaute não tiver campo próprio dos valores finais; quando a NT ou o MOC mudarem, a vigência fecha e o preço final passa a vir do campo oficial. **A data não é código.**
- **GD7. O XML não muda.** `vUnCom`, `vProd`, `vFrete`, `vSeg`, `vDesc`, `vOutro` e `vNF` ficam como o cálculo fiscal os produziu; o preço de gôndola **não substitui** nenhum deles.
- **GD8. Pagamento e troco (NFC-e e NF-e).** Se `Valor_Total_Final_Nf` (`vNFTot`) está preenchido, a **soma dos pagamentos** (`Mov_Nota_Fiscal_Saida_Pagamento.Valor_Pagamento`) **não pode ser menor** que ele (rejeição 865), **exige troco** se for maior (866) e o **troco** se confere com a diferença (869) (NT 2025.002 v1.60, YA03-10, YA03-20 e YA09-10; para o modelo 55 a YA03-10 é «implementação futura», e **para o 65 o texto não diz «futura»**: leitura minha). **Aviso** até a vigência da obrigação, **bloqueio** depois (parâmetro com vigência, como a GD4). Com o arredondamento da Q315-2, o `vNFTot` é a **soma dos totais dos itens** (`vItem`), que é o que a W60-10 pede.

## 4.3 Parâmetro novo (proposto)

| Parâmetro | Dono | Valor inicial | Observação |
|---|---|---|---|
| `danfe_imprime_valor_gondola` | Fiscal | verdadeiro, a partir de **01/01/2027** | Valor inicial meu: a NT 2026.010 diz «implantação até 01/2027»; a data da NFC-e depende da aprovação do manual v6.1 |

# 5. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q315-1** | *Respondida em 10/12/2026 (D-N866):* o preço de gôndola é o preço **com os tributos** (lido como: o preço de venda já vem com IBS, CBS e IS; GD2 (a)). Se existir venda com preço **sem** tributos, a GD2 (b) calcula | *Sem recomendação pendente* |
| **Q315-2** | *Respondida em 10/12/2026 (D-N867): «sim o arredondamento no total do item».* Arredonda-se o **total do item** a 2 casas; a diferença de centavos vai para o **último item** da nota, com aviso; parâmetro, para trocar a regra sem código | *Aprovada* |
| **Q315-3** | *Respondida em 10/12/2026 (D-N867): «sim guarda do vNFTot».* `Valor_Total_Final_Nf` (opcional) entra no cabeçalho da nota de saída | *Aprovada* |
| **Q315-4** | **(Contador)** A fórmula `líquido + (IBS + CBS + IS) ÷ quantidade` é a que a Receita espera para o preço de gôndola? O IBS e a CBS entram **por dentro** do preço, o que pode mudar a conta quando o preço é fixado sem tributos | Levar ao **documento 188** como pergunta nova **se você aprovar o desenho**; até a resposta, o cálculo vale como **provisório** e o preço de gôndola não vai a nenhum arquivo fiscal |

# 6. Efeito se você aprovar

**Dicionário (o cálculo do líquido por subtração entra na GD2 (a)):** nenhuma entidade nova e **até 4 campos** (3 no item e 1 no cabeçalho da nota), 1 parâmetro e 8 regras. **Documento 38:** a Q-N5-7 já saiu daqui (respondida); a Q315-4 entra quando o desenho for aprovado (as Q315-2 e Q315-3 foram respondidas). **Documento 188:** a Q315-4.

# 7. Limites

- **Respondido na versão 4 (documento 316):** o leiaute **já tem** o `vItem` (VB01, total do item com todos os tributos) e o `vNFTot` (W60, soma dos `vItem`), implementação em homologação em 29/03/2027 e em produção em 26/04/2027 para a W60 (NT 2025.002 v1.60). O `vItem` **não é** o preço de gôndola (vem **depois** dos descontos e acréscimos do item) e continua **derivado**. O DANFE segue o preço de gôndola **até a NT mudar**.
- A **fórmula da GD2** é minha. As notas técnicas só dizem o que o preço **inclui**.
- O **manual do DANFE da NFC-e v6.1** é **proposta**, ainda sujeita a mudança.
- A conferência da **emissão da NFC-e** (QR Code, CSC, contingência off-line) está no **documento 316**.
