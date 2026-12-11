# Registro de revisões e validações (R1), volume 2 de 5: documentos 18, 19

*Mlegate · ERP · 07/12/2026 · versão 2*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 5 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 2 de 5** do **R1**, com os documentos 18, 19. O índice abaixo lista só os relatórios **deste** volume. Os volumes anteriores trazem o resumo e o «Como usar».*

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| A. Validação dos blocos 1 a 5 | 18 | Validação do bloco 2: desenho | 213 |
| A. Validação dos blocos 1 a 5 | 19 | Histórico de decisões — Validação Geral, Bloco 2 (fiscal) | 7 |

# 3. Os relatórios (continuação)

## Documento 18: Validação do bloco 2: desenho

*Origem: documento 18 (`18-Validacao-Bloco2-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 2**

**Desenho do Bloco 2 --- Fiscal**

*Produto e serviço, documento fiscal, perfil fiscal da empresa,
tributos, IRPJ/CSLL, ECD/ECF, EFD-Reinf e o rastro das decisões fiscais
para sugerir tratamentos*

Consolidado em 29 de setembro de 2026, por decisão de Alberto
(\"consolidar\"): Fase 0 (revisão 43), Compras (17), CRM & Vendas (12) e
Contabilidade & Fiscal (15). Este documento guarda o desenho aprovado e
as decisões.

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 2 do Relatório de Validação Geral --- os
achados V-18 a V-29 --- e acrescenta o requisito que Alberto fez depois
do desenho preliminar: no módulo fiscal o sistema tem de deixar rastros
do que foi decidido em cada operação, para poder sugerir tratamentos
fiscais com base nos parâmetros da empresa (seções 4 e 9).

Decisões de Alberto aplicadas: (1) o rastro das decisões vive no Motor
de Regras, na Fase 0, e vale para todas as áreas (fiscal, tesouraria,
estoque, contabilidade, folha); (2) uma regra aprendida só entra em
vigor com aprovação de uma pessoa autorizada; (3) o perfil fiscal reúne
regime e Simples, incidência de PIS/COFINS, apuração de IRPJ/CSLL,
benefícios fiscais por UF e regimes de ICMS (o REIDI e o REPES, pela
resposta mais recente de Alberto, ficam na linha de destinação do
pedido, e não no perfil; seção 4.1); (4) a tabela de precedentes é
guardada e pode ser recalculada, pelo critério de otimização das
consultas.

Respostas de Alberto à primeira versão deste desenho, já incorporadas:
(a) o acréscimo da LC 224/2025 incide só sobre o que excede os R\$ 5
milhões, e esse limite não é fixo --- pode ser revisado ano a ano (seção
6); (b) REIDI e REPES estão vinculados à destinação dos produtos e
serviços, isto é, onde vão ser aplicados, conforme a Lei 11.488/2007 e o
Decreto 6.144/2007; e, em seguida, que essa destinação está ligada ao
pedido de compra, e não ao participante: concreto para uma estrada entra
no REIDI, o mesmo concreto para ampliar a fábrica não (seção 4.1); (c) o
Código de Tributação Nacional passa a prever 12 caracteres, para não ser
preciso reescrever se a estrutura for ampliada (seção 2.3); (d) a
Chave_Contexto foi aprovada (seção 9.3); (e) os parâmetros ficam na
pessoa jurídica, mas um estabelecimento pode estar em outro estado,
então PIS/COFINS (e o futuro IBS e CBS) admite diferenças por estado, e
IRPJ e CSLL são pelo CNPJ raiz (seção 4); para IBS e CBS o estado que
decide é o do local da operação, informado no pedido (seção 3.1); (f) as
cargas iniciais das tabelas oficiais são confirmadas, com manutenção
pelo usuário e atualização automática pela base oficial, e, quando a
carga automática divergir de uma edição do usuário, ela fica com
pendência para o usuário decidir, sem sobrescrever (seção 10); (i) no
item do pedido de venda e da nota de saída entra a habilitação do
cliente (seção 4.1); (j) IBS e CBS dependem do local do serviço ou do
material, e não só do estado do estabelecimento: no pedido o sistema
pergunta se o local é o do contratante e, se não for, exige o local de
destino (seção 3.1); (l) a pergunta do local é por linha do pedido, o
contratante da compra é o estabelecimento do CNPJ do pedido (matriz ou
filial) e Cad_Aliquota ganha estado e município (seções 3.1 e 4.2); (n)
Alberto disse que o sistema pode ser vendido para incorporadora, então o
RET da incorporação imobiliária fica no desenho (seção 6.1), ativo só
para a empresa que tiver incorporação; (m) Alberto indicou também a Lei
15.504/2026 (REPES; o REDATA, que expira em 31/12/2026, ficou fora do
desenho), a Lei 10.931/2004 e a Lei 12.024/2009 (RET da incorporação
imobiliária), tratadas nas seções 4.1 e 6.1, e a Instrução Normativa RFB
2.179/2024, já lida (seção 6.1); (k) os valores iniciais da proporção do
limite, divididos por meses (mensal 1/12, bimestral 2/12, trimestral
25%, semestral 50%, anual 100%), estão aprovados (seção 6); (h) o
usuário escolhe a habilitação REIDI/REPES na própria linha de destinação
do pedido, entre as vigentes do comprador, e o motor valida (seção 4.1);
ligar a habilitação à obra ou ao item do orçamento, para o sistema
sugerir sozinho, fica como evolução futura, sem mudar o que está
desenhado; (g) a proporção do limite de R\$ 5 milhões para cada
periodicidade de apuração (mensal, bimestral, trimestral, semestral,
anual) passa a ser cadastro, com o período e o valor da proporção (seção
6); (o) o RET na reforma tributária, lido na LC 214 com as alterações da
LC 227 que Alberto colou: a regra fica fixada por empreendimento na data
da opção, a composição tem vigência própria por competência, CBS e IBS
entram como tributos com repartição pelas alíquotas de referência, e os
efeitos do art. 485, §§ 2º a 6º, são indicadores da regra (seção 6.1);
(p) os regimes dos arts. 486 e 487 (3,65% definitivo) entram no Bloco 2
(seção 6.2); (q) o regime geral de bens imóveis, arts. 251 a 270 e 488
da LC 214, entra no Bloco 2 (seção 6.3).

Já resolvidos no Bloco 1 e na revisão 42, e por isso não repetidos aqui:
tipo do item do SPED, Ex da TIPI, Cad_Participante_Inscricao (IE,
indicador da IE, IM, SUFRAMA, IE de substituto), Nome_Fantasia, número e
série separados, NCM hierárquico e o NCM como base do Imposto Seletivo.

Remanejados para o Bloco 3, para não criar estrutura que o módulo
Jurídico vai redesenhar: o vínculo da retenção com o processo que a
suspende (R-1070), a marcação da apuração como suspensa por decisão
judicial (a liminar contra o acréscimo da LC 224/2025 só ganha vínculo
com o processo quando o cadastro de processos existir) e os valores
pagos a cada sócio (distribuição de lucros, J-05).

*Premissa do relatório, mantida: tabela oficial só de código e descrição
vira domínio de Cad_Classe_Sistema (já tem vigência); tabela com
atributos ou relações próprias vira entidade. As tabelas de campos
seguem o formato do dicionário; nas entidades novas com vigência, o trio
de vigência está listado.*

2\. Produto e Serviço (V-18, V-20)

O produto ganha os atributos que a NF-e e a EFD ICMS/IPI exigem por
item, e o serviço ganha o Código de Tributação Nacional da NFS-e
nacional, obrigatória desde janeiro de 2026.

2.1. Cad_Produto_Servico_Dados_Produto --- campos novos

Cad_Produto_Servico_Dados_Produto (campos novos)

Campos que passam a existir na extensão de produto, além de
ID_Classificacao_NCM e ID_Ex_Tipi (revisão 42). Na exportação, a unidade
tributável tem de ser a unidade estatística do NCM.

*Vigência: sim --- os atributos fiscais mudam sem trocar o produto
(mesma vigência de Dados_Produto).*

  --------------------------- ---------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**        **Descrição / regra**

  **ID_Origem_Mercadoria**    *referência            Tabela A do ICMS, de 0 a 8. Obrigatória
                              (Cad_Classe_Sistema,   em todo item; hoje está embutida no
                              domínio =              texto do CST --- passa a ser atributo do
                              origem_mercadoria)*    produto e do item da nota.

  **Gtin**                    *código (até 14),      GTIN-8, 12, 13 ou 14. Vazio = a nota sai
                              opcional*              com \"SEM GTIN\".

  **Gtin_Tributavel**         *código (até 14),      GTIN da unidade tributável, quando
                              opcional*              diferente da comercial.

  **ID_Cest**                 *referência (Cad_Cest, Obrigatório em item sujeito a
                              opcional)*             substituição tributária. Sugerido pelo
                                                     NCM (Cad_Cest_Classificacao).

  **Codigo_Anp**              *código (9), opcional* Combustíveis e lubrificantes --- casa
                                                     com o Indicador_Combustivel do CFOP
                                                     (revisão 40).

  **Peso_Liquido**            *número, opcional*     Em quilos --- volumes da NF-e e
                                                     Expedição.

  **Peso_Bruto**              *número, opcional*     Em quilos.

  **ID_Unidade_Tributavel**   *referência            Vazio = a própria unidade comercial.
                              (Cad_Unidade_Medida,   Diferente = usar
                              opcional)*             Cad_Produto_Servico_Conversao_Unidade.
  --------------------------- ---------------------- ----------------------------------------

Cad_Produto_Servico_Conversao_Unidade

Nova. Conversão entre a unidade comercial e a tributável de um produto
--- registro 0220 da EFD ICMS/IPI.

*Vigência: sim --- o fator pode mudar por embalagem ou fornecedor.*

  ------------------------ ------------------------ ----------------------------------------
  **Campo**                **Tipo lógico**          **Descrição / regra**

  **ID_Conversao**         *identificador*          ---

  **ID_Produto_Servico**   *referência              ---
                           (Cad_Produto_Servico)*   

  **ID_Unidade_Origem**    *referência              ---
                           (Cad_Unidade_Medida)*    

  **ID_Unidade_Destino**   *referência              ---
                           (Cad_Unidade_Medida)*    

  **Fator**                *número*                 Quantidade na unidade de destino por
                                                    unidade de origem.

  **Vigencia_Inicio**      *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                   Último dia em que esta versão vale
                                                    (inclusive). Sempre preenchida:
                                                    31/12/9999 quando o fim é indefinido
                                                    (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*        Por que esta versão foi criada.
  ------------------------ ------------------------ ----------------------------------------

2.2. CEST

Cad_Cest

Nova. Código Especificador da Substituição Tributária (Convênio ICMS
142/2018 e atualizações).

*Vigência: sim --- descrição e segmento mudam em nova versão; código
novo é registro novo (Fase 0, seção 2.3).*

  ---------------------- ---------------------- ----------------------------------------
  **Campo**              **Tipo lógico**        **Descrição / regra**

  **ID_Cest**            *identificador*        ---

  **ID_Cest_Versao**     *identificador da      Chave primária da versão --- mestre
                         versão*                referenciado (Fase 0, seção 2).

  **Codigo**             *código (7) ---        Sem pontos.
                         identidade*            

  **Descricao**          *texto*                ---

  **ID_Segmento_Cest**   *referência            Os segmentos de 01 a 28 do convênio.
                         (Cad_Classe_Sistema,   
                         domínio =              
                         segmento_cest)*        

  **Vigencia_Inicio**    *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**       *data*                 Último dia em que esta versão vale
                                                (inclusive). Sempre preenchida:
                                                31/12/9999 quando o fim é indefinido
                                                (versão vigente).

  **Motivo_Vigencia**    *texto, opcional*      Por que esta versão foi criada.
  ---------------------- ---------------------- ----------------------------------------

Cad_Cest_Classificacao

Nova. Quais NCMs cada CEST cobre. O vínculo pode ser feito em qualquer
nível da árvore do NCM e vale para todos os descendentes (mesmo critério
do Imposto Seletivo, revisão 42).

*Vigência: sim --- o convênio muda a lista por ato.*

  --------------------------- --------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                   **Descrição / regra**

  **ID_Cest_Classificacao**   *identificador*                   ---

  **ID_Cest**                 *referência (Cad_Cest)*           ---

  **ID_Classificacao**        *referência                       Da nomenclatura NCM, de qualquer nível.
                              (Cad_Classificacao_Mercadoria)*   

  **Vigencia_Inicio**         *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                            Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*                 Por que esta versão foi criada.
  --------------------------- --------------------------------- ----------------------------------------

2.3. Serviço --- Código de Tributação Nacional (cTribNac)

Cad_Servico_Tributacao_Nacional

Nova. O enquadramento do serviço na lista da LC 116/2003, como a NFS-e
nacional exige. É hierárquico: item, subitem e desdobro. Não há
correspondência automática com o CNAE --- um CNAE pode levar a mais de
um enquadramento.

*Vigência: sim --- descrição muda em nova versão; código novo é registro
novo.*

  ---------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                     **Descrição / regra**

  **ID_Servico_Tributacao**          *identificador*                     ---

  **ID_Servico_Tributacao_Versao**   *identificador da versão*           Chave primária da versão --- mestre
                                                                         referenciado.

  **Codigo**                         *código (12) --- identidade*        Sem pontos. Hoje o código tem 6 posições
                                                                         (item, subitem e desdobro, 2 cada); o
                                                                         campo prevê 12 caracteres, por decisão
                                                                         de Alberto, para o caso de a estrutura
                                                                         ser ampliada sem exigir reescrita. O
                                                                         nível é dado pelo tamanho do código
                                                                         usado.

  **ID_Servico_Tributacao_Pai**      *referência                         O nível acima. Vazio no item.
                                     (Cad_Servico_Tributacao_Nacional,   
                                     opcional)*                          

  **Nivel**                          *enumeração {item, subitem,         ---
                                     desdobro}*                          

  **Analitico**                      *booleano*                          Verdadeiro só no nível que a nota
                                                                         aceita.

  **Descricao**                      *texto*                             ---

  **Vigencia_Inicio**                *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                              Último dia em que esta versão vale
                                                                         (inclusive). Sempre preenchida:
                                                                         31/12/9999 quando o fim é indefinido
                                                                         (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*                   Por que esta versão foi criada.
  ---------------------------------- ----------------------------------- ----------------------------------------

Cad_Servico_Tributacao_Nacional_Correlacao

Nova. A tabela de correlação entre o serviço, o NBS, o cClassTrib e o
indicador da operação, publicada pela Receita no anexo da NFS-e --- o
próprio anexo é descrito como trabalho em desenvolvimento, por isso a
estrutura é só de consulta e sugestão.

*Vigência: sim --- a Receita ainda revisa a tabela.*

  --------------------------- ------------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                      **Descrição / regra**

  **ID_Correlacao**           *identificador*                      ---

  **ID_Servico_Tributacao**   *referência                          ---
                              (Cad_Servico_Tributacao_Nacional)*   

  **ID_NBS**                  *referência (Cad_NBS)*               ---

  **ID_Cclasstrib**           *referência (Cad_Cclasstrib,         ---
                              opcional)*                           

  **ID_Indicador_Operacao**   *referência (Cad_Classe_Sistema,     cIndOp.
                              domínio = indicador_operacao_nfse,   
                              opcional)*                           

  **Vigencia_Inicio**         *data*                               Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                               Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*                    Por que esta versão foi criada.
  --------------------------- ------------------------------------ ----------------------------------------

Cad_Produto_Servico_Dados_Servico ganha ID_Servico_Tributacao
(referência, Cad_Servico_Tributacao_Nacional, opcional até a implantação
da NFS-e nacional), e o item da nota de serviço passa a copiar esse
código, junto com o NBS e o código municipal que já copia.

3\. Documento Fiscal --- Compras e CRM & Vendas (V-19)

Hoje a mesma entidade recebe NF-e, CT-e de frete e NFS-e sem distinguir
o modelo, e a situação se resume a lançada, recusada e cancelada. Os
campos abaixo entram dos dois lados, simetricamente (o padrão já adotado
entre Compras e CRM & Vendas). O Status que existe hoje continua sendo o
andamento interno da nota; a Situacao_Documento é a situação fiscal.

Mov_Nota_Fiscal_Entrada e Mov_Nota_Fiscal_Saida --- campos novos no
cabeçalho

Os mesmos campos nas duas entidades.

*Vigência: não --- campos de documento; o histórico de situação é
registrado como evento.*

  -------------------------------- ----------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**               **Descrição / regra**

  **ID_Modelo_Documento**          *referência                   Tabela 4.1.1 da EFD ICMS/IPI (55, 57,
                                   (Cad_Classe_Sistema, domínio  65, NFS-e e demais).
                                   = modelo_documento_fiscal)*   

  **ID_Situacao_Documento**        *referência                   Tabela 4.1.2 --- regular, cancelado,
                                   (Cad_Classe_Sistema, domínio  denegado, inutilizado, complementar,
                                   = situacao_documento_fiscal)* extemporâneo e demais.

  **Finalidade**                   *enumeração {normal,          finNFe.
                                   complementar, ajuste,         
                                   devolucao}*                   

  **Natureza_Operacao**            *texto*                       natOp.

  **Indicador_Consumidor_Final**   *booleano*                    Na nota, porque no leiaute é por
                                                                 operação. O padrão vem do indicador da
                                                                 IE do destinatário (não contribuinte =
                                                                 consumidor final).

  **ID_Indicador_Presenca**        *referência                   indPres.
                                   (Cad_Classe_Sistema, domínio  
                                   = indicador_presenca)*        

  **Protocolo_Autorizacao**        *código (até 15), opcional*   Vazio até a autorização (saída) ou
                                                                 quando o documento não é eletrônico.

  **Data_Hora_Autorizacao**        *data/hora, opcional*         ---

  **ID_Modalidade_Frete**          *referência                   modFrete: emitente, destinatário,
                                   (Cad_Classe_Sistema, domínio  terceiros, sem frete.
                                   = modalidade_frete)*          

  **Data_Hora_Saida_Entrada**      *data/hora*                   Prazo de escrituração e DIFAL.
  -------------------------------- ----------------------------- ----------------------------------------

Mov_Nota_Fiscal_Entrada_Item e Mov_Nota_Fiscal_Saida_Item --- campos
novos

Os mesmos campos nas duas entidades. Desconto, frete, seguro e outras
despesas entram na base de cálculo e por isso são rateados por item, e
não só no total. O restante é cópia congelada no momento da emissão,
mesmo princípio já aplicado a NCM e NBS.

*Vigência: não --- cópia congelada.*

  -------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                     **Descrição / regra**

  **Numero_Item**                  *número*                            nItem --- sequencial dentro da nota.

  **Valor_Desconto_Item**          *número, opcional*                  ---

  **Valor_Frete_Item**             *número, opcional*                  Rateio do frete do cabeçalho.

  **Valor_Seguro_Item**            *número, opcional*                  ---

  **Valor_Outras_Despesas_Item**   *número, opcional*                  ---

  **ID_Origem_Mercadoria**         *referência (Cad_Classe_Sistema,    Cópia do produto.
                                   domínio = origem_mercadoria)*       

  **ID_Cest**                      *referência (Cad_Cest, opcional)*   Cópia.

  **ID_Ex_Tipi**                   *referência (Cad_NCM_Ex_Tipi,       Cópia.
                                   opcional)*                          

  **Gtin**                         *código (até 14), opcional*         Cópia.

  **ID_Beneficio_Fiscal_Icms**     *referência                         cBenef --- exigido por várias UFs quando
                                   (Cad_Beneficio_Fiscal_Icms,         o CST indica isenção, redução ou
                                   opcional)*                          diferimento.

  **ID_Servico_Tributacao**        *referência                         cTribNac --- só em item de serviço.
                                   (Cad_Servico_Tributacao_Nacional,   
                                   opcional)*                          
  -------------------------------- ----------------------------------- ----------------------------------------

3.1. Local da operação --- onde o serviço é prestado ou o material é
entregue

Alberto pediu que o sistema pergunte, no pedido, onde o serviço vai ser
prestado ou o material entregue. O exemplo dele: uma empresa de Sorocaba
contrata uma empresa de Suzano para fazer uma obra em Andradas. A nota
tem de indicar o comprador (Sorocaba) e o local da prestação (Andradas).
Por isso, no pedido, a primeira pergunta é se o local é o do
contratante; se não for, o usuário informa o local de destino.

Por que isso pesa: na LC 214/2025 (art. 11; li no site do Planalto os
incisos I, II, III, V e X, este com a redação da LC 227/2026) o IBS e a
CBS seguem o local da operação, e esse local muda conforme o caso. Para
bem móvel material, é o local da entrega ao destinatário. Para serviço
em geral, é o domicílio do adquirente. Para bem imóvel, direito
relacionado a imóvel e serviço prestado fisicamente sobre imóvel, o que
inclui a obra de construção civil, é o local onde o imóvel está situado
(inciso II). Para serviço prestado fisicamente sobre a pessoa, é o local
da prestação (inciso III); o mesmo vale para serviço sobre bem móvel
material e para serviços portuários (inciso V). Um resumo de terceiros
diz que, se o imóvel estiver em mais de um município, vale onde fica a
maior parte da área, e isso não confirmei no texto. Quais dados do local
o documento fiscal deve trazer não está na lei complementar: fica para a
regulamentação e para os leiautes da NF-e e da NFS-e. Na NFS-e nacional
o município de incidência do ISS (cLocIncid) é devolvido pelo ambiente
nacional, a partir do cTribNac e do local da prestação (cLocPrestacao).
Como o ISS e o IBS convivem na transição e têm regras de local
diferentes, o item da nota guarda os dois municípios.

-   Onde se pergunta: em cada linha do pedido de compra e do pedido de
    venda, com o preenchimento de uma vez só para todas as linhas quando
    o local é o mesmo. Uma linha de material pode ir para uma obra e uma
    de serviço para outra.

-   Se o local é o do contratante (resposta padrão), o sistema usa o
    endereço vigente do contratante e congela a versão usada. O
    contratante é quem compra: no pedido de venda, o cliente; no pedido
    de compra, o estabelecimento do CNPJ do pedido (ID_Filial), que pode
    ser a matriz ou uma filial, cada uma com o seu endereço, porque o
    IBS e a CBS podem variar por estado e município.

-   Se não é, o usuário escolhe um local já cadastrado ou cadastra na
    hora, com o facilitador de CEP. O local é um cadastro próprio, e não
    um endereço de participante, porque uma obra em Andradas não é
    endereço de ninguém e pode ser usada por vários pedidos.

-   A regra do art. 11 aplicada (entrega do bem, domicílio do
    adquirente, local do imóvel, local da prestação) é resolvida pelo
    Motor de Regras, pelo tipo do item (NCM ou cTribNac). O resultado, o
    município de incidência, fica gravado na nota.

-   Se o local é uma obra, o código da obra e o CIB são obrigatórios
    (regra de Alberto): o sistema não deixa gravar o pedido nem emitir a
    nota sem eles.

-   Um local que aponta para uma obra pode, no futuro, ajudar o sistema
    a sugerir a habilitação REIDI/REPES (seção 4.1), mas isso continua
    como evolução futura, como Alberto decidiu.

Cad_Local_Operacao

Nova, na Fase 0. Um local de prestação de serviço ou de entrega de
material que não é o endereço do contratante --- a obra, o canteiro, o
depósito. Usa os mesmos campos e as mesmas regras de validação do
endereço de Cad_Participante_Endereco (CEP, município do IBGE, endereço
no exterior em texto).

*Vigência: não --- um local é um fato: se o endereço muda, cria-se outro
local. Depois de usado num documento autorizado, o registro não é
alterado.*

  ---------------------------- ---------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**        **Descrição / regra**

  **ID_Local_Operacao**        *identificador*        ---

  **Descricao**                *texto*                Nome que o usuário reconhece, ex.:
                                                      \"Obra Andradas --- Rodovia X\".

  **Tipo_Local**               *enumeração {obra,     ---
                               entrega,               
                               prestacao_servico,     
                               outro}*                

  **ID_Participante**          *referência            O cliente ou fornecedor a quem o local
                               (Cad_Participante,     está associado, só para o usuário
                               opcional)*             reencontrá-lo.

  **ID_Obra**                  *referência (Cad_Obra, Quando o local é uma obra de construção
                               opcional)*             civil.

  **Codigo_Obra**              *código (até 30),      Obrigatório quando Tipo_Local = obra
                               opcional*              (regra de Alberto). Identificação da
                                                      obra exigida pela NFS-e (CNO); tamanho a
                                                      conferir no leiaute.

  **Codigo_Cib**               *código (até 30),      Obrigatório quando Tipo_Local = obra
                               opcional*              (regra de Alberto). Cadastro Imobiliário
                                                      Brasileiro; tamanho a conferir no
                                                      leiaute.

  **Cep**                      *código (8)*           Obrigatório para local no Brasil.

  **ID_Tipo_Logradouro**       *referência            ---
                               (Cad_Classe_Sistema,   
                               domínio =              
                               tipo_logradouro,       
                               opcional)*             

  **Logradouro**               *texto*                ---

  **Numero**                   *texto*                Aceita \"S/N\".

  **Complemento**              *texto, opcional*      ---

  **Bairro**                   *texto, opcional*      Obrigatório para local no Brasil.

  **ID_Municipio**             *referência            Obrigatório para local no Brasil. O
                               (Cad_Municipio,        estado sai do município.
                               opcional)*             

  **ID_Pais**                  *referência            ---
                               (Cad_Pais)*            

  **Cidade_Exterior**          *texto, opcional*      Só fora do Brasil.

  **Regiao_Exterior**          *texto, opcional*      ---

  **Codigo_Postal_Exterior**   *código (até 12),      ---
                               opcional*              
  ---------------------------- ---------------------- ----------------------------------------

Mov_Pedido_Item, Mov_Pedido_Venda_Item, Mov_Nota_Fiscal_Entrada_Item e
Mov_Nota_Fiscal_Saida_Item --- campos novos

O local da operação em cada linha. Nas duas notas é cópia congelada do
pedido; na nota de entrada sem pedido, vem do XML do fornecedor ou é
informado pelo usuário.

*Vigência: não --- cópia congelada na nota.*

  --------------------------------- ----------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**               **Descrição / regra**

  **Local_Na_Contratante**          *booleano*                    Padrão sim. Sim = o local é o endereço
                                                                  do contratante; não = o local está em
                                                                  ID_Local_Operacao.

  **ID_Endereco_Contratante**       *referência                   A versão do endereço do contratante
                                    (Cad_Participante_Endereco,   usada; preenchida quando
                                    opcional)*                    Local_Na_Contratante = sim.

  **ID_Local_Operacao**             *referência                   Obrigatória quando Local_Na_Contratante
                                    (Cad_Local_Operacao,          = não; vazia quando = sim.
                                    opcional)*                    

  **ID_Criterio_Local_Operacao**    *referência                   Só nas notas. A regra aplicada: entrega
                                    (Cad_Classe_Sistema, domínio  do bem, domicílio do adquirente, local
                                    = criterio_local_operacao,    do imóvel, local da prestação, entre
                                    opcional)*                    outras.

  **ID_Municipio_Incidencia_Ibs**   *referência (Cad_Municipio,   Só nas notas. O município de destino do
                                    opcional)*                    IBS, e, por ele, a UF.

  **ID_Municipio_Incidencia_Iss**   *referência (Cad_Municipio,   Só nas notas. Na NFS-e de saída, o
                                    opcional)*                    cLocIncid devolvido pelo ambiente
                                                                  nacional.
  --------------------------------- ----------------------------- ----------------------------------------

4\. Regime e Perfil Fiscal da Empresa (V-21 e Parâmetros da Empresa)

O regime tributário continua num lugar só:
Cad_Participante.Regime_Tributario, que tem vigência e vale para a
matriz e para as filiais, que já são participantes. O CRT da NF-e (1
Simples, 2 Simples com excesso de sublimite, 3 normal, 4 MEI) deixa de
ser um dado e passa a ser derivado do regime mais o excesso de
sublimite.

O que faltava é o resto dos parâmetros que decidem o tratamento fiscal
de uma operação. Como Alberto definiu, ficam na pessoa jurídica (a
empresa, identificada pelo CNPJ raiz) --- mas um estabelecimento pode
estar em outro estado, e por isso PIS/COFINS, e no futuro IBS e CBS,
admitem diferenças por estado. IRPJ e CSLL são apurados pelo CNPJ raiz,
sem diferença por estado. ICMS, IPI e o excesso de sublimite (que é por
UF) são do estabelecimento. A regra de resolução para uma operação:
parâmetro do estado do estabelecimento, se existir; senão, o padrão da
empresa. No IBS e na CBS há uma diferença que Alberto apontou: o estado
que decide o imposto de uma operação não é o do estabelecimento, e sim o
do local da operação (seção 3.1). No exemplo dele, com comprador em
Sorocaba, fornecedor em Suzano e obra em Andradas, o IBS segue Andradas.
Por isso as duas coisas ficam separadas: Cad_Empresa_Perfil_Fiscal_Uf
guarda os parâmetros da empresa em cada estado onde tem estabelecimento,
e o estado e o município do local da operação vêm da linha do pedido e
da nota.

Cad_Empresa_Perfil_Fiscal

Nova. Parâmetros fiscais da pessoa jurídica (CNPJ raiz), valendo como
padrão para todos os estados.

*Vigência: sim --- a opção é feita por período (em regra, anual) e pode
mudar com data.*

  --------------------------- ------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**          **Descrição / regra**

  **ID_Perfil_Empresa**       *identificador*          ---

  **ID_Empresa**              *referência              Uma empresa é a pessoa jurídica: a
                              (Cad_Empresa) ---        matriz e as filiais compartilham o CNPJ
                              identidade*              raiz.

  **Incidencia_Pis_Cofins**   *enumeração {cumulativo, Padrão para todos os estados. \"ambos\"
                              nao_cumulativo, ambos}*  cobre a pessoa jurídica com parte da
                                                       receita em cada regime, por lei. Decide
                                                       quais CSTs e créditos o motor sugere.

  **Forma_Apuracao_Irpj**     *enumeração {trimestral, Vale para IRPJ e CSLL, sempre pelo CNPJ
                              anual_por_estimativa}*   raiz. Presumido apura por trimestre;
                                                       Real escolhe.

  **Vigencia_Inicio**         *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                   Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*        Por que esta versão foi criada.
  --------------------------- ------------------------ ----------------------------------------

Cad_Empresa_Perfil_Fiscal_Uf

Nova. Diferenças por estado dos parâmetros da pessoa jurídica: uma linha
só existe quando o estado diverge do padrão de
Cad_Empresa_Perfil_Fiscal. Hoje cobre PIS/COFINS; os parâmetros do IBS e
da CBS que forem da empresa em cada estado entram nesta mesma tabela
quando o Comitê Gestor os definir. A alíquota, porém, depende do local
da operação, e não desta tabela (seção 4.2). O regime do Simples para
IBS/CBS continua em Cad_Participante_Regime_Ibs_Cbs, por participante.

*Vigência: sim --- uma linha por período.*

  --------------------------- ----------------- ----------------------------------------
  **Campo**                   **Tipo lógico**   **Descrição / regra**

  **ID_Perfil_Empresa_Uf**    *identificador*   ---

  **ID_Empresa**              *referência       ---
                              (Cad_Empresa) --- 
                              identidade*       

  **ID_Estado**               *referência       A UF do estabelecimento.
                              (Cad_Estado) ---  
                              identidade*       

  **Incidencia_Pis_Cofins**   *enumeração       Sobrepõe o padrão da empresa neste
                              {cumulativo,      estado.
                              nao_cumulativo,   
                              ambos}*           

  **Vigencia_Inicio**         *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*            Último dia em que esta versão vale
                                                (inclusive). Sempre preenchida:
                                                31/12/9999 quando o fim é indefinido
                                                (versão vigente).

  **Motivo_Vigencia**         *texto, opcional* Por que esta versão foi criada.
  --------------------------- ----------------- ----------------------------------------

Cad_Filial_Perfil_Fiscal

Nova. Parâmetros fiscais do estabelecimento.

*Vigência: sim --- uma linha por período de validade.*

  --------------------------------- ---------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**              **Descrição / regra**

  **ID_Perfil_Filial**              *identificador*              ---

  **ID_Filial**                     *referência (Cad_Filial) --- ---
                                    identidade*                  

  **Excesso_Sublimite**             *booleano*                   O sublimite do Simples é por UF, por
                                                                 isso está no estabelecimento. Junto com
                                                                 o regime do participante, define o CRT.

  **ID_Indicador_Atividade_Sped**   *referência                  Industrial ou equiparado, ou outros ---
                                    (Cad_Classe_Sistema, domínio registro 0000 da EFD ICMS/IPI.
                                    = indicador_atividade_sped)* 

  **ID_Perfil_Efd**                 *referência                  Perfil A, B ou C.
                                    (Cad_Classe_Sistema, domínio 
                                    = perfil_efd)*               

  **Contribuinte_Icms**             *booleano*                   ---

  **Contribuinte_Ipi**              *booleano*                   ---

  **ID_Regime_Apuracao_Icms**       *referência                  Periódico (conta corrente fiscal),
                                    (Cad_Classe_Sistema, domínio estimativa e os demais que a UF prevê. A
                                    = regime_apuracao_icms)*     estimativa é determinada pelo Fisco
                                                                 estadual, com reconciliação semestral.

  **Vigencia_Inicio**               *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*                       Último dia em que esta versão vale
                                                                 (inclusive). Sempre preenchida:
                                                                 31/12/9999 quando o fim é indefinido
                                                                 (versão vigente).

  **Motivo_Vigencia**               *texto, opcional*            Por que esta versão foi criada.
  --------------------------------- ---------------------------- ----------------------------------------

Cad_Filial_Regime_Icms

Nova. Regimes especiais de ICMS concedidos pelo Fisco estadual ao
estabelecimento --- diferimento, crédito presumido, redução de base,
substituição tributária com MVA ajustada, crédito acumulado, TARE e
outros. Cada estado segue o seu processo, e a concessão vem por ato, com
prazo.

*Vigência: sim --- a concessão tem prazo.*

  --------------------------- ---------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**        **Descrição / regra**

  **ID_Filial_Regime_Icms**   *identificador*        ---

  **ID_Filial**               *referência            ---
                              (Cad_Filial)*          

  **ID_Estado**               *referência            A UF que concedeu.
                              (Cad_Estado)*          

  **ID_Tipo_Regime_Icms**     *referência            Domínio aberto.
                              (Cad_Classe_Sistema,   
                              domínio =              
                              tipo_regime_icms)*     

  **Numero_Ato**              *código (até 30)*      Ato ou processo da concessão.

  **Fundamento_Legal**        *texto, opcional*      ---

  **Vigencia_Inicio**         *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                 Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*      Por que esta versão foi criada.
  --------------------------- ---------------------- ----------------------------------------

Cad_Filial_Beneficio_Fiscal

Nova. Os benefícios fiscais de ICMS (cBenef) que o estabelecimento pode
usar.

*Vigência: sim.*

  ------------------------------ ------------------------------ ----------------------------------------
  **Campo**                      **Tipo lógico**                **Descrição / regra**

  **ID_Filial_Beneficio**        *identificador*                ---

  **ID_Filial**                  *referência (Cad_Filial)*      ---

  **ID_Beneficio_Fiscal_Icms**   *referência                    ---
                                 (Cad_Beneficio_Fiscal_Icms)*   

  **Vigencia_Inicio**            *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*                         Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**            *texto, opcional*              Por que esta versão foi criada.
  ------------------------------ ------------------------------ ----------------------------------------

4.1. REIDI, REPES e a destinação dos produtos e serviços

Segundo Alberto, o REIDI e o REPES não são atributo do comprador nem do
fornecedor: acompanham a destinação, isto é, onde o produto ou serviço
vai ser aplicado, e essa destinação é decidida no pedido de compra,
linha a linha. O exemplo dele: comprar concreto para fazer uma estrada
entra no REIDI; comprar o mesmo concreto, do mesmo fornecedor, para
ampliar a fábrica não entra. O modelo segue exatamente isso e usa o
mecanismo que já existe, a linha de destinação do pedido
(Mov_Pedido_Item_Destinacao, Compras), sem criar um caminho paralelo:

-   Quem dispara o benefício é a linha de destinação do pedido (e da
    nota sem pedido). Se a linha cita uma habilitação, o item foi
    comprado para ser aplicado no projeto habilitado; se não cita, não
    há regime especial. A mesma linha do pedido pode ser dividida em
    duas destinações (Quantidade para produto, Fator para serviço):
    parte do concreto na estrada, com a habilitação, e parte na fábrica,
    sem ela.

-   Cad_Destinacao não muda. \"Imobilizado --- obra em andamento\" é a
    mesma destinação para a estrada e para a ampliação da fábrica; o que
    as diferencia é o projeto em que o item será aplicado, e não o tipo
    de destinação. Por isso a proposta anterior, de pôr
    ID_Tipo_Regime_Especial em Cad_Destinacao, foi retirada.

-   A habilitação é um cadastro próprio de atos de aprovação
    (Cad_Habilitacao_Regime_Especial, Fase 0): o participante aparece
    ali apenas como titular do ato, porque a portaria é emitida para uma
    pessoa jurídica e o fornecedor precisa citá-la na nota. O titular
    não decide nada sozinho; o que decide é a linha que cita a
    habilitação.

-   O que a lei e o decreto dizem (Lei 11.488/2007, arts. 1º a 5º, e
    Decreto 6.144/2007, os dois lidos no site do Planalto): o REIDI é
    para a pessoa jurídica titular de projeto aprovado de obra de
    infraestrutura, em setores como transportes, energia, saneamento
    básico e irrigação; quem é optante do Simples não pode aderir; o
    projeto é aprovado por portaria do ministério, publicada no Diário
    Oficial, e a habilitação é um ato da Receita Federal; a
    co-habilitação (Decreto, art. 5º, § 2º) é da pessoa jurídica que
    executa, por empreitada, a obra de construção civil contratada pela
    habilitada, o que cobre o construtor do exemplo do concreto; a venda
    de máquinas e equipamentos novos, materiais de construção, serviços
    e locação de máquinas para a obra sai com suspensão de PIS/COFINS; a
    nota tem de citar o número da portaria do projeto, o número do ato
    de habilitação ou co-habilitação e uma frase, uma para bens e outra
    para serviços (Decreto, art. 11); a suspensão se converte em
    alíquota zero depois da incorporação ou utilização na obra (Decreto,
    art. 14); e o benefício vale para as aquisições e importações de 5
    anos, contados da habilitação do titular do projeto, acrescidos do
    tempo entre a aprovação do projeto e a habilitação, quando for o
    caso.

-   Cancelamento (Decreto, art. 10): a habilitação é cancelada a pedido
    ou de ofício, quando o beneficiário não cumpre os requisitos; o
    cancelamento da habilitação cancela automaticamente as
    co-habilitações ligadas a ela; e, depois de cancelada, a pessoa
    jurídica não pode mais comprar ao amparo do REIDI para aquele
    projeto. No modelo, o cancelamento encerra a vigência (Vigencia_Fim,
    com o motivo em Motivo_Vigencia), e o encerramento da habilitação
    principal encerra as co-habilitações ligadas a ela.

-   REPES (Lei 11.196/2005, lida no site do Planalto): é para a pessoa
    jurídica que exerce preponderantemente o desenvolvimento de software
    ou a prestação de serviços de tecnologia da informação, com
    exportação de pelo menos 50% da receita bruta anual; quem é optante
    do Simples não pode aderir; a compra de bens novos para o ativo
    imobilizado e de serviços sai com suspensão de PIS/COFINS (e de IPI
    na importação de bem sem similar nacional), e a suspensão se
    converte em alíquota zero depois de cumprida a condição de
    exportação, e não depois da utilização do bem, como no REIDI; a nota
    traz uma frase para bens e outra para serviços, com o dispositivo
    legal (art. 4º, § 1º, e art. 5º, § 1º). O descumprimento cancela a
    habilitação, obriga a recolher o tributo com juros e multa desde a
    aquisição, proíbe nova adesão por 2 anos e pode gerar multa
    proporcional ao que faltou de exportação (art. 8º). O Decreto
    5.712/2006, que regulamenta o REPES, acrescenta que a habilitação é
    concedida pela Receita Federal à pessoa jurídica, e não por projeto;
    que a nota cita o número do ato de habilitação e a frase; que a
    utilização do bem não pode começar mais de um ano depois da
    aquisição; que a exportação se apura sobre a média de três
    anos-calendário ou sobre as vendas do ano seguinte; e que o decreto
    não fixa a validade da habilitação. Ele ainda traz percentuais de
    exportação de redações antigas (80% e depois 60%), enquanto a lei
    lida hoje diz 50%. A Lei 15.504/2026 confirma os 50% e passa a
    excluir do REPES os serviços de datacenter, que ganharam o REDATA
    (fora deste desenho, como descrito abaixo). Por isso o percentual é
    dado cadastrado, e não regra no código. O mesmo cadastro atende os
    regimes: o REIDI tem uma linha por projeto, e o REPES, uma linha por
    pessoa jurídica.

-   Quais tributos ficam suspensos depende do regime e é regra do Motor
    de Regras, não coluna: no REIDI, PIS/COFINS; no REPES, PIS/COFINS e,
    na importação, IPI.

-   REDATA (regime de datacenter da Lei 15.504/2026): fica fora do
    desenho. Alberto decidiu desconsiderá-lo porque os benefícios de
    PIS/Cofins e IPI expiram em 31/12/2026. O domínio de tipos de regime
    é aberto, então o REDATA pode entrar depois sem mudar o dicionário.

-   Validações na linha, na data do fato: a habilitação está vigente e
    ativa; o titular é quem compra (a filial ou a empresa) e não é
    optante do Simples; a rota operacional da destinação é compatível
    com o regime (por exemplo, obra de infraestrutura e imobilizado); e
    o produto ou serviço é elegível ao regime. As duas últimas são
    regras do Motor de Regras, por NCM, serviço e destinação, e não
    colunas fixas. Quando uma validação falha, o sistema avisa o usuário
    e registra o motivo no rastro.

-   A habilitação é escolhida pelo usuário na própria linha, entre as
    vigentes do comprador (decisão de Alberto); ligar a habilitação à
    obra ou ao item do orçamento, para o sistema sugerir sozinho, fica
    como evolução futura. O motor usa a habilitação da linha como
    critério: com habilitação vigente, sugere a suspensão da
    contribuição; ao vencer a habilitação, deixa de sugerir. O perfil
    fiscal da empresa (seção 4) não guarda mais REIDI e REPES; guarda só
    os regimes que são da empresa como um todo.

-   Nas vendas, o raciocínio é o mesmo, na linha: o cliente informa em
    que vai aplicar o item e qual habilitação vale. Alberto confirmou
    que Mov_Pedido_Venda_Item e Mov_Nota_Fiscal_Saida_Item ganham
    ID_Habilitacao (opcional), com o titular igual ao destinatário, para
    a nota poder citar a habilitação e suspender a contribuição.

Cad_Habilitacao_Regime_Especial

Nova, na Fase 0 (no lugar da Cad_Participante_Habilitacao_Fiscal da
primeira versão). Ato de habilitação num regime especial federal ---
REIDI, REPES e os que vierem (Reporto, Recof, Padis, entre outros), por
domínio aberto. O REIDI é por projeto: cada projeto aprovado é uma
linha. O REPES é por pessoa jurídica. O participante é apenas o titular
do ato.

*Vigência: sim --- a habilitação tem início e fim. Para o REIDI, o
início é a data da habilitação e o fim vem dos 5 anos do art. 5º,
acrescidos do tempo entre a aprovação do projeto e a habilitação. Como a
reforma tributária extingue PIS/COFINS em 2027, o fim de cada
habilitação decide até quando o motor sugere a suspensão.*

  ---------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                     **Descrição / regra**

  **ID_Habilitacao**                 *identificador*                     ---

  **ID_Participante_Titular**        *referência (Cad_Participante)*     Pessoa jurídica titular do ato: a
                                                                         empresa própria, quando compra, ou o
                                                                         cliente, quando vende.

  **ID_Tipo_Regime_Especial**        *referência (Cad_Classe_Sistema,    REIDI, REPES e demais.
                                     domínio =                           
                                     tipo_regime_especial_federal)*      

  **Numero_Habilitacao**             *código (até 30)*                   O número do ato da Receita Federal que
                                                                         concedeu a habilitação ou a
                                                                         co-habilitação. A nota cita esse número.

  **Tipo_Habilitacao**               *enumeração {habilitacao,           Habilitação é do titular do projeto;
                                     co_habilitacao}*                    co-habilitação é da empresa que executa
                                                                         a obra por empreitada contratada pelo
                                                                         titular (Decreto 6.144/2007, art. 5º, §
                                                                         2º).

  **ID_Habilitacao_Principal**       *referência                         Na co-habilitação, a habilitação do
                                     (Cad_Habilitacao_Regime_Especial,   titular do projeto. Obrigatória quando
                                     opcional)*                          Tipo_Habilitacao = co_habilitacao.

  **ID_Contrato**                    *referência (Cad_Gestao_Contrato,   Na co-habilitação, o contrato de
                                     Fase 6, opcional)*                  empreitada entre o titular e a
                                                                         executora.

  **ID_Setor_Infraestrutura**        *referência (Cad_Classe_Sistema,    O setor da obra, conforme a lei e o
                                     domínio =                           decreto. Domínio aberto, porque a lista
                                     setor_infraestrutura_reidi,         muda por lei. Só para o REIDI.
                                     opcional)*                          

  **Situacao_Habilitacao**           *enumeração {ativa, suspensa,       Ativa é a única que aceita novas
                                     cancelada}*                         aquisições. Suspensa: os benefícios
                                                                         ficam suspensos para novas aquisições
                                                                         até a regularização. Cancelada:
                                                                         encerrada (a pedido ou de ofício). A
                                                                         mudança de situação abre nova linha de
                                                                         vigência.

  **Percentual_Minimo_Exportacao**   *número, opcional*                  Só para o REPES: o percentual mínimo de
                                                                         exportação da receita bruta anual. 50 na
                                                                         Lei 11.196/2005 e na Lei 15.504/2026; o
                                                                         Decreto 5.712/2006 ainda cita 80 e 60,
                                                                         de redações antigas.

  **Numero_Ato_Aprovacao**           *código (até 30), opcional*         Número da portaria do ministério que
                                                                         aprovou o projeto (REIDI), publicada no
                                                                         Diário Oficial. A nota cita esse número.

  **Data_Aprovacao_Projeto**         *data, opcional*                    Entra no cálculo do prazo: o período
                                                                         entre a aprovação do projeto e a
                                                                         habilitação é acrescido aos 5 anos (art.
                                                                         5º).

  **Texto_Nota_Fiscal_Bens**         *texto, opcional*                   A frase que o decreto manda constar na
                                                                         venda de bens. Fica no cadastro, e não
                                                                         no código, para acompanhar o regime.

  **Texto_Nota_Fiscal_Servicos**     *texto, opcional*                   A frase para a venda de serviços.

  **Descricao_Projeto**              *texto, opcional*                   Nome do projeto habilitado, o \"onde
                                                                         será aplicado\".

  **Fundamento_Legal**               *texto, opcional*                   Ex.: Lei 11.488/2007 e Decreto
                                                                         6.144/2007, para o REIDI.

  **Vigencia_Inicio**                *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                              Último dia em que esta versão vale
                                                                         (inclusive). Sempre preenchida:
                                                                         31/12/9999 quando o fim é indefinido
                                                                         (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*                   Por que esta versão foi criada.
  ---------------------------------- ----------------------------------- ----------------------------------------

Mov_Pedido_Item_Destinacao, Mov_Nota_Fiscal_Entrada_Item_Destinacao,
Mov_Pedido_Venda_Item e Mov_Nota_Fiscal_Saida_Item --- campos novos

A habilitação, e o acompanhamento da suspensão até a conversão em
alíquota zero, na linha onde a aplicação do item é decidida.

*Vigência: sim --- a destinação e o item têm vigência própria.*

  ------------------------------------------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                                                           **Tipo lógico**                       **Descrição / regra**

  **Mov_Pedido_Item_Destinacao.ID_Habilitacao**                       *referência                           Preenchido quando essa parcela do item
                                                                      (Cad_Habilitacao_Regime_Especial,     será aplicada em projeto habilitado.
                                                                      opcional)*                            

  **Mov_Nota_Fiscal_Entrada_Item_Destinacao.ID_Habilitacao**          *referência                           Idem, para a nota sem pedido. Com
                                                                      (Cad_Habilitacao_Regime_Especial,     pedido, herda da destinação do pedido.
                                                                      opcional)*                            

  **Mov_Pedido_Item_Destinacao.ID_Situacao_Suspensao**                *referência (Cad_Classe_Sistema,      Suspensa, convertida em alíquota zero ou
                                                                      domínio =                             revertida (tributo recolhido com juros e
                                                                      situacao_suspensao_regime_especial,   multa por descumprimento). Preenchida
                                                                      opcional)*                            quando há habilitação. No REIDI, a
                                                                                                            conversão vem depois da incorporação ou
                                                                                                            utilização do bem na obra; no REPES,
                                                                                                            depois de cumprida a condição de
                                                                                                            exportação.

  **Mov_Pedido_Item_Destinacao.Data_Conversao**                       *data, opcional*                      Quando a suspensão virou alíquota zero
                                                                                                            ou foi revertida.

  **Mov_Nota_Fiscal_Entrada_Item_Destinacao.ID_Situacao_Suspensao**   *referência (Cad_Classe_Sistema,      Idem, para a nota sem pedido.
                                                                      domínio =                             
                                                                      situacao_suspensao_regime_especial,   
                                                                      opcional)*                            

  **Mov_Nota_Fiscal_Entrada_Item_Destinacao.Data_Conversao**          *data, opcional*                      Idem.

  **Mov_Pedido_Venda_Item.ID_Habilitacao**                            *referência                           Habilitação do cliente, informada por
                                                                      (Cad_Habilitacao_Regime_Especial,     ele para essa linha (confirmado por
                                                                      opcional)*                            Alberto).

  **Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao**                       *referência                           Herdada do pedido de venda; citada na
                                                                      (Cad_Habilitacao_Regime_Especial,     nota.
                                                                      opcional)*                            
  ------------------------------------------------------------------- ------------------------------------- ----------------------------------------

4.2. Alíquotas por estado e município do local da operação

A alíquota do IBS depende do estado e do município do local da operação.
Cad_Aliquota (Fase 0) hoje distingue a alíquota só pela descrição. Para
o sistema achar a alíquota pela chave, sem depender de texto, e pela
regra de otimização das consultas, ela ganha o estado e o município.

Cad_Aliquota --- campos novos

Chaves de consulta da alíquota por localidade.

*Vigência: sim --- a alíquota já tem vigência.*

  ---------------------------- ----------------- ----------------------------------------
  **Campo**                    **Tipo lógico**   **Descrição / regra**

  **ID_Estado**                *referência       A UF a que a alíquota se aplica; no IBS,
                               (Cad_Estado,      a UF do local da operação. Vazio para
                               opcional)*        alíquota federal.

  **ID_Municipio**             *referência       O município a que a alíquota se aplica,
                               (Cad_Municipio,   para o IBS e para o ISS. Vazio quando a
                               opcional)*        alíquota vale para o estado inteiro.

  **Eh_Aliquota_Referencia**   *booleano*        Se a linha é a alíquota de referência do
                                                 tributo e do ente, e não a alíquota
                                                 própria que o estado ou o município
                                                 fixou. A repartição dos regimes
                                                 especiais de imóveis (arts. 485, § 8º,
                                                 486, § 13, e 487, § 12, da LC 214) usa a
                                                 alíquota de referência (art. 344,
                                                 parágrafo único, IV; seção 6.1).
  ---------------------------- ----------------- ----------------------------------------

5\. Tributos e Apuração (V-22 a V-25)

5.1. CST, CSOSN e direção de uso (V-22)

Cad_Cst ganha o campo Aplicacao (enumeração {entrada, saida, ambas}) ---
o CST de IPI e o de PIS/COFINS têm faixas diferentes para entrada e
saída --- e a família csosn (101, 102, 103, 201, 202, 203, 300, 400, 500
e 900, publicados pelo Comitê Gestor do Simples Nacional e pelo CONFAZ).
Assim, a nota de um fornecedor do Simples passa a ter onde apontar.

5.2. DIFAL e Fundo de Combate à Pobreza (V-23)

Não entram colunas novas por tributo. O modelo do dicionário já é uma
linha de Mov_Apuracao_Tributo_Item por tributo; DIFAL e FCP entram como
tributos em Cad_Imposto (ICMS da UF de destino, FCP, FCP da substituição
tributária e FCP da UF de destino), cada um com a sua base e a sua
alíquota. Mov_Apuracao_Tributo_Item ganha ID_Estado_Destino, e a
apuração passa a ser por UF de destino quando houver DIFAL (registro
E300). As alíquotas de FCP por UF ficam em Cad_Aliquota.

5.3. Códigos complementares da NF-e (V-24)

Mov_Apuracao_Tributo_Item --- campos novos

Códigos complementares exigidos pela NF-e e pela EFD.

*Vigência: não.*

  -------------------------------- ----------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**               **Descrição / regra**

  **ID_Estado_Destino**            *referência (Cad_Estado,      UF de destino do DIFAL e do FCP de
                                   opcional)*                    destino.

  **ID_Beneficio_Fiscal_Icms**     *referência                   cBenef.
                                   (Cad_Beneficio_Fiscal_Icms,   
                                   opcional)*                    

  **ID_Enquadramento_Ipi**         *referência                   cEnq --- 3 dígitos.
                                   (Cad_Classe_Sistema, domínio  
                                   = enquadramento_ipi,          
                                   opcional)*                    

  **ID_Motivo_Desoneracao_Icms**   *referência                   Valor_Desonerado já existe; faltava o
                                   (Cad_Classe_Sistema, domínio  motivo.
                                   = motivo_desoneracao_icms,    
                                   opcional)*                    

  **ID_Modalidade_Base_Icms**      *referência                   modBC.
                                   (Cad_Classe_Sistema, domínio  
                                   = modalidade_base_icms,       
                                   opcional)*                    

  **ID_Modalidade_Base_Icms_St**   *referência                   modBCST.
                                   (Cad_Classe_Sistema, domínio  
                                   = modalidade_base_icms_st,    
                                   opcional)*                    
  -------------------------------- ----------------------------- ----------------------------------------

Cad_Beneficio_Fiscal_Icms

Nova. Código de benefício fiscal do ICMS, tabela por UF.

*Vigência: sim --- a UF revisa a tabela.*

  ------------------------------------- ----------------- ----------------------------------------
  **Campo**                             **Tipo lógico**   **Descrição / regra**

  **ID_Beneficio_Fiscal_Icms**          *identificador*   ---

  **ID_Beneficio_Fiscal_Icms_Versao**   *identificador da Chave primária da versão --- mestre
                                        versão*           referenciado.

  **ID_Estado**                         *referência       ---
                                        (Cad_Estado) ---  
                                        identidade*       

  **Codigo**                            *código (até 10)  Único por UF.
                                        --- identidade*   

  **Descricao**                         *texto*           ---

  **Vigencia_Inicio**                   *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                      *data*            Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**                   *texto, opcional* Por que esta versão foi criada.
  ------------------------------------- ----------------- ----------------------------------------

Cad_Beneficio_Fiscal_Icms_Cst

Nova. Quais CSTs cada benefício admite.

*Vigência: não --- a validade é a do benefício.*

  ------------------------------ ----------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**               **Descrição / regra**

  **ID_Beneficio_Fiscal_Icms**   *referência                   ---
                                 (Cad_Beneficio_Fiscal_Icms)   
                                 --- chave primária            
                                 (composta)*                   

  **ID_Cst**                     *referência (Cad_Cst) ---     ---
                                 chave primária (composta)*    
  ------------------------------ ----------------------------- ----------------------------------------

5.4. EFD-Contribuições (V-25)

As tabelas 4.3.5 (contribuição social), 4.3.6 (tipo de crédito) e 4.3.7
(base do crédito) são só código e descrição, e entram como domínios. A
natureza da receita (tabelas 4.3.10 a 4.3.17) tem relações próprias e
vira entidade. É obrigatória na receita com CST 04 a 09 (monofásica,
alíquota zero, suspensão, não incidência). Continua necessária depois da
extinção de PIS/COFINS em 2027, para retificar períodos dentro dos 5
anos de decadência.

Mov_Apuracao_Tributo_Item --- campos novos de PIS/COFINS

Preenchidos só na apuração de PIS/COFINS.

*Vigência: não.*

  ---------------------------- ----------------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**                     **Descrição / regra**

  **ID_Contribuicao_Social**   *referência (Cad_Classe_Sistema,    Tabela 4.3.5.
                               domínio =                           
                               contribuicao_social_pis_cofins,     
                               opcional)*                          

  **ID_Tipo_Credito**          *referência (Cad_Classe_Sistema,    Tabela 4.3.6 --- para todo crédito
                               domínio = tipo_credito_pis_cofins,  tomado.
                               opcional)*                          

  **ID_Base_Credito**          *referência (Cad_Classe_Sistema,    Tabela 4.3.7 --- natureza da base do
                               domínio = base_credito_pis_cofins,  crédito.
                               opcional)*                          

  **ID_Natureza_Receita**      *referência                         Obrigatória na receita com CST 04 a 09.
                               (Cad_Natureza_Receita_Pis_Cofins,   
                               opcional)*                          
  ---------------------------- ----------------------------------- ----------------------------------------

Cad_Natureza_Receita_Pis_Cofins

Nova. Natureza da receita para CST 04 a 09.

*Vigência: sim.*

  -------------------------------- -------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**            **Descrição / regra**

  **ID_Natureza_Receita**          *identificador*            ---

  **ID_Natureza_Receita_Versao**   *identificador da versão*  Chave primária da versão --- mestre
                                                              referenciado.

  **Codigo**                       *código (3) ---            ---
                                   identidade*                

  **Descricao**                    *texto*                    ---

  **ID_Grupo_Natureza**            *referência                Tabelas 4.3.10 a 4.3.17: monofásico,
                                   (Cad_Classe_Sistema,       alíquota zero, suspensão e demais.
                                   domínio =                  
                                   grupo_natureza_receita)*   

  **Fundamento_Legal**             *texto, opcional*          ---

  **Vigencia_Inicio**              *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                     Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*          Por que esta versão foi criada.
  -------------------------------- -------------------------- ----------------------------------------

Cad_Natureza_Receita_Pis_Cofins_Cst

Nova. Quais CSTs cada natureza admite.

*Vigência: não.*

  ------------------------- ----------------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**                     **Descrição / regra**

  **ID_Natureza_Receita**   *referência                         ---
                            (Cad_Natureza_Receita_Pis_Cofins)   
                            --- chave primária (composta)*      

  **ID_Cst**                *referência (Cad_Cst) --- chave     ---
                            primária (composta)*                
  ------------------------- ----------------------------------- ----------------------------------------

Cad_Natureza_Receita_Pis_Cofins_Classificacao

Nova. A quais NCMs cada natureza se aplica --- é o que permite sugerir a
natureza pelo NCM, subindo a árvore (nas tabelas oficiais o vínculo é
por posição ou por código).

*Vigência: sim.*

  ------------------------------- ------------------------------------ ----------------------------------------
  **Campo**                       **Tipo lógico**                      **Descrição / regra**

  **ID_Natureza_Classificacao**   *identificador*                      ---

  **ID_Natureza_Receita**         *referência                          ---
                                  (Cad_Natureza_Receita_Pis_Cofins)*   

  **ID_Classificacao**            *referência                          Da nomenclatura NCM, de qualquer nível.
                                  (Cad_Classificacao_Mercadoria)*      

  **Vigencia_Inicio**             *data*                               Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                               Último dia em que esta versão vale
                                                                       (inclusive). Sempre preenchida:
                                                                       31/12/9999 quando o fim é indefinido
                                                                       (versão vigente).

  **Motivo_Vigencia**             *texto, opcional*                    Por que esta versão foi criada.
  ------------------------------- ------------------------------------ ----------------------------------------

6\. IRPJ e CSLL (V-26)

Seção nova em Contabilidade & Fiscal. O regime (real, presumido,
arbitrado) é o do participante; a forma de apuração vem de
Cad_Empresa_Perfil_Fiscal (seção 4). O IRPJ e a CSLL são da pessoa
jurídica, apuradas pelo CNPJ raiz e sem diferença por estado, conforme
Alberto: a apuração é por empresa, e o fechamento do bloco fiscal
referencia a filial matriz.

Cad_Percentual_Presuncao

Nova. Percentuais de presunção do Lucro Presumido, por atividade.

*Vigência: sim --- a lei altera percentuais por data.*

  ----------------------------- ----------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**         **Descrição / regra**

  **ID_Percentual_Presuncao**   *identificador*         ---

  **ID_Atividade_Presuncao**    *referência             Comércio, indústria, serviços em geral,
                                (Cad_Classe_Sistema,    transporte, entre outras.
                                domínio =               
                                atividade_presuncao)*   

  **Percentual_Irpj**           *número*                ---

  **Percentual_Csll**           *número*                ---

  **Vigencia_Inicio**           *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                  Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*       Por que esta versão foi criada.
  ----------------------------- ----------------------- ----------------------------------------

Cad_Presuncao_Acrescimo

Nova. O acréscimo da LC 224/2025 sobre os percentuais de presunção: 10%,
e só sobre o que exceder o limite de receita bruta anual --- hoje R\$ 5
milhões. Como o limite pode ser revisado ano a ano, é uma linha com
vigência, e não um valor no código.

*Vigência: sim --- o limite e o acréscimo podem ser revistos ano a ano.*

  ---------------------------- ----------------- ----------------------------------------
  **Campo**                    **Tipo lógico**   **Descrição / regra**

  **ID_Presuncao_Acrescimo**   *identificador*   ---

  **Limite_Receita_Anual**     *número*          A receita bruta anual acima da qual se
                                                 aplica o acréscimo. Só a parcela que
                                                 exceder o limite recebe o acréscimo.

  **Percentual_Acrescimo**     *número*          10, hoje. Incide sobre os percentuais de
                                                 presunção de IRPJ e CSLL.

  **Fundamento_Legal**         *texto, opcional* ---

  **Vigencia_Inicio**          *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*            Último dia em que esta versão vale
                                                 (inclusive). Sempre preenchida:
                                                 31/12/9999 quando o fim é indefinido
                                                 (versão vigente).

  **Motivo_Vigencia**          *texto, opcional* Por que esta versão foi criada.
  ---------------------------- ----------------- ----------------------------------------

Cad_Presuncao_Acrescimo_Periodo

Nova, por sugestão de Alberto. A proporção do limite anual para cada
periodicidade de apuração: hoje a apuração é trimestral, mas o cadastro
prevê mensal, bimestral, semestral e anual, cada uma com a sua
proporção. O limite do período é o limite anual multiplicado pela
proporção; nada disso fica no código.

*Vigência: não --- pertence à linha de Cad_Presuncao_Acrescimo e herda a
vigência dela; quando o limite é revisto, a nova linha traz as suas
proporções.*

  ------------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**                    **Descrição / regra**

  **ID_Presuncao_Acrescimo_Periodo**   *identificador*                    ---

  **ID_Presuncao_Acrescimo**           *referência                        A linha do limite a que a proporção
                                       (Cad_Presuncao_Acrescimo)*         pertence; único por
                                                                          (ID_Presuncao_Acrescimo,
                                                                          ID_Periodicidade).

  **ID_Periodicidade**                 *referência (Cad_Classe_Sistema,   Mensal (1 mês), bimestral (2),
                                       domínio =                          trimestral (3), semestral (6) e anual
                                       periodicidade_limite_presuncao)*   (12). O número de meses de cada valor
                                                                          faz parte da definição do domínio.

  **Percentual_Limite**                *número*                           A proporção do limite anual válida para
                                                                          essa periodicidade, em percentual. Carga
                                                                          inicial aprovada por Alberto, dividindo
                                                                          por meses: mensal 1/12, bimestral 2/12,
                                                                          trimestral 25, semestral 50, anual 100.
  ------------------------------------ ---------------------------------- ----------------------------------------

Cálculo da base presumida: a receita do período até o limite do período
usa o percentual de presunção; a parcela que excede esse limite usa o
percentual multiplicado pelo acréscimo (por exemplo, 8% passa a 8,8%). O
limite do período é Limite_Receita_Anual × Percentual_Limite ÷ 100, na
linha de Cad_Presuncao_Acrescimo vigente e na periodicidade da apuração:
o sistema conta os meses entre Competencia_Inicio e Competencia_Fim de
Mov_Apuracao_Irpj_Csll e procura a periodicidade com esse número de
meses. Se a periodicidade não estiver cadastrada, a apuração fica com
pendência em vez de assumir uma proporção. Como a proporção é dado, e
não regra no código, uma correção depois da leitura do texto da lei não
exige mudar o dicionário.

Mov_Apuracao_Irpj_Csll

Nova. Uma apuração de IRPJ e CSLL de uma empresa, para um período.

*Vigência: não.*

  ------------------------ ----------------------- ----------------------------------------
  **Campo**                **Tipo lógico**         **Descrição / regra**

  **ID_Apuracao_Irpj**     *identificador*         ---

  **ID_Empresa**           *referência             ---
                           (Cad_Empresa)*          

  **Competencia_Inicio**   *competência*           Primeiro mês do período apurado.

  **Competencia_Fim**      *competência*           Último mês (igual ao início na
                                                   estimativa mensal).

  **Tipo_Apuracao**        *enumeração             Estimativa mensal e balancete de
                           {trimestral,            suspensão ou redução ficam em
                           estimativa_mensal,      estimativa_mensal.
                           anual}*                 

  **Regime_Aplicado**      *enumeração             Cópia do regime vigente na época.
                           {lucro_real,            
                           lucro_presumido,        
                           arbitrado}*             

  **Receita_Bruta**        *número*                ---

  **Status**               *enumeração {calculada, Confirmada = gerou o lançamento
                           confirmada}*            contábil.

  **ID_Lote**              *referência             O lote que contabilizou a provisão.
                           (Mov_Lote_Lancamento,   
                           opcional)*              
  ------------------------ ----------------------- ----------------------------------------

Mov_Apuracao_Irpj_Csll_Item

Nova. Uma linha por tributo da apuração: IRPJ, adicional de 10% do IRPJ
e CSLL.

*Vigência: não.*

  -------------------------------- --------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**             **Descrição / regra**

  **ID_Apuracao_Item**             *identificador*             ---

  **ID_Apuracao_Irpj**             *referência                 ---
                                   (Mov_Apuracao_Irpj_Csll)*   

  **ID_Imposto**                   *referência (Cad_Imposto,   ---
                                   Fase 0)*                    

  **Base_Calculo**                 *número*                    Presumida ou real.

  **Aliquota**                     *número*                    ---

  **Valor_Bruto**                  *número*                    ---

  **Valor_Deducoes**               *número*                    Incentivos, retenções na fonte e
                                                               estimativas já pagas.

  **Valor_Compensacao_Prejuizo**   *número*                    Limitada a 30% do lucro no Lucro Real.

  **Valor_A_Pagar**                *número*                    ---
  -------------------------------- --------------------------- ----------------------------------------

Lucro Real (e-LALUR e e-LACS): a Parte A registra as adições, exclusões
e compensações do período; a Parte B controla o que passa de um período
para outro. O saldo da Parte B é guardado por período fechado, pelo
mesmo critério dos saldos contábeis e de estoque.

Cad_Lalur_Tabela_Dinamica

Nova. A tabela dinâmica oficial da ECF (M300/M350): as linhas de adição,
exclusão e compensação.

*Vigência: sim --- muda a cada leiaute da ECF.*

  --------------------- ----------------- ----------------------------------------
  **Campo**             **Tipo lógico**   **Descrição / regra**

  **ID_Lalur_Tabela**   *identificador*   ---

  **Codigo**            *código (até 10)  Como publicado no leiaute da ECF.
                        --- identidade*   

  **Descricao**         *texto*           ---

  **Tipo_Lancamento**   *enumeração       ---
                        {adicao,          
                        exclusao,         
                        compensacao}*     

  **Tributo**           *enumeração       ---
                        {irpj, csll,      
                        ambos}*           

  **Vigencia_Inicio**   *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*            Último dia em que esta versão vale
                                          (inclusive). Sempre preenchida:
                                          31/12/9999 quando o fim é indefinido
                                          (versão vigente).

  **Motivo_Vigencia**   *texto, opcional* Por que esta versão foi criada.
  --------------------- ----------------- ----------------------------------------

Mov_Lalur_Lancamento_Parte_A

Nova. Um lançamento da Parte A.

*Vigência: não.*

  ------------------------- ------------------------------ ----------------------------------------
  **Campo**                 **Tipo lógico**                **Descrição / regra**

  **ID_Lalur_Lancamento**   *identificador*                ---

  **ID_Apuracao_Irpj**      *referência                    ---
                            (Mov_Apuracao_Irpj_Csll)*      

  **ID_Lalur_Tabela**       *referência                    ---
                            (Cad_Lalur_Tabela_Dinamica)*   

  **Valor**                 *número*                       ---

  **ID_Conta_Contabil**     *referência                    A conta que originou o ajuste.
                            (Cad_Conta_Contabil,           
                            opcional)*                     

  **ID_Lancamento**         *referência (Mov_Lancamento,   O lançamento contábil de origem.
                            opcional)*                     

  **Historico**             *texto, opcional*              ---
  ------------------------- ------------------------------ ----------------------------------------

Cad_Lalur_Conta_Parte_B

Nova. Uma conta de controle da Parte B: prejuízo fiscal, base negativa
da CSLL e demais.

*Vigência: sim.*

  ---------------------------- --------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**       **Descrição / regra**

  **ID_Lalur_Conta_Parte_B**   *identificador*       ---

  **ID_Empresa**               *referência           ---
                               (Cad_Empresa)*        

  **Tipo_Conta**               *enumeração           ---
                               {prejuizo_fiscal,     
                               base_negativa_csll,   
                               outra_controle}*      

  **Descricao**                *texto*               ---

  **Data_Constituicao**        *data*                Origem do saldo.

  **Vigencia_Inicio**          *data*                Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*     Por que esta versão foi criada.
  ---------------------------- --------------------- ----------------------------------------

Mov_Lalur_Parte_B_Movimento

Nova. Constituição, utilização, baixa ou ajuste de uma conta da Parte B.

*Vigência: não.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Lalur_Movimento**       *identificador*              ---

  **ID_Lalur_Conta_Parte_B**   *referência                  ---
                               (Cad_Lalur_Conta_Parte_B)*   

  **ID_Apuracao_Irpj**         *referência                  ---
                               (Mov_Apuracao_Irpj_Csll)*    

  **Tipo_Movimento**           *enumeração {constituicao,   ---
                               utilizacao, baixa, ajuste}*  

  **Valor**                    *número*                     ---

  **Data_Movimento**           *data*                       ---
  ---------------------------- ---------------------------- ----------------------------------------

Mov_Lalur_Parte_B_Saldo

Nova. Saldo de uma conta da Parte B ao fim da competência, guardado no
fechamento do bloco fiscal.

*Vigência: não --- retrato de um período fechado.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Lalur_Saldo**           *identificador*              ---

  **ID_Lalur_Conta_Parte_B**   *referência                  ---
                               (Cad_Lalur_Conta_Parte_B)*   

  **Competencia**              *competência*                Único por (conta, competência).

  **Saldo_Inicial**            *número*                     ---

  **Valor_Constituicoes**      *número*                     ---

  **Valor_Utilizacoes**        *número*                     ---

  **Saldo_Final**              *número*                     ---

  **Data_Hora_Geracao**        *data/hora*                  Quando foi gravado, ou regravado depois
                                                            de uma reabertura.
  ---------------------------- ---------------------------- ----------------------------------------

6.1. Regime Especial de Tributação da incorporação imobiliária (RET) e a
opção do art. 485 da LC 214

Alberto indicou a Lei 10.931/2004 e a Lei 12.024/2009 e depois colou o
texto da Instrução Normativa RFB 2.179, de 5 de março de 2024, que
regulamenta os regimes especiais de tributação e o pagamento unificado
de tributos das incorporações imobiliárias e das construções do Minha
Casa, Minha Vida e do Casa Verde e Amarela. Esta seção segue o texto da
instrução normativa, que reúne três regimes, cada um com regra própria:
(1) o RET da incorporação imobiliária em geral, com 4% da receita mensal
recebida, dividido em 1,71% de Cofins, 0,37% de PIS/Pasep, 1,26% de IRPJ
e 0,66% de CSLL, com o código de receita 4095 no DARF; (2) o RET da
incorporação ou construção de interesse social do Minha Casa, Minha Vida
(Faixa Urbano 1), com 1% da receita, dividido em 0,44% de Cofins, 0,09%
de PIS/Pasep, 0,31% de IRPJ e 0,16% de CSLL, com o código 1068, e sem
depender do valor da unidade; (3) o regime da construtora contratada no
Minha Casa, Minha Vida e no Casa Verde e Amarela (art. 29), com 1% da
receita auferida pelo contrato, quando a unidade custa até R\$ 100 mil
(contratos de 2009 a 2018), ou 4%, quando a unidade custa até R\$ 124
mil (contratos a partir de 2020).

O que mais a instrução normativa fixa e que o desenho usa: a opção é
feita pela incorporadora, por incorporação, com o Ato Declaratório
Executivo emitido pela Receita e a inscrição do CNPJ específico da
incorporação (evento 109); o pagamento é unificado, feito até o dia 20
do mês seguinte (o próximo dia útil quando cair em dia sem expediente) e
é definitivo; a base admite deduzir vendas canceladas, devoluções e
descontos incondicionais, e o excesso não deduzido no mês passa para o
seguinte; a escrituração contábil é segregada por incorporação; a
incorporação pode ser feita em sociedade em conta de participação (SCP);
o loteamento vinculado à construção de unidades é tratado como
incorporação desde 28/06/2022; o regime termina com o recebimento
integral das vendas das unidades ou do contrato; a baixa do CNPJ da
incorporação segue o art. 36; e os requisitos do art. 38 têm de ser
mantidos durante toda a fruição. Enquanto a exigibilidade estiver
suspensa, o DARF usa um código por tributo (4112, 4153, 4138 e 4166), e
não o código unificado.

Como Alberto disse que o sistema pode ser vendido para incorporadora,
esta seção fica no produto: as tabelas existem para todas as empresas, e
só a empresa que tiver um empreendimento cadastrado passa a apurar o
RET. Percentuais, composições, códigos de DARF e limites de valor são
dados com vigência, e não regra no código. Como Alberto apontou, o
limite de valor da unidade oscila ao longo do tempo. Pela instrução
normativa, o limite só se aplica ao regime da construtora do art. 29
(R\$ 100 mil e R\$ 124 mil conforme a época do contrato), e não ao RET
de interesse social do item 2, e por isso fica na regra, com vigência.

O RET na reforma tributária, lido no texto da Lei Complementar 214/2025
com as alterações da Lei Complementar 227/2026, que Alberto colou. O
art. 485 permite à incorporação imobiliária com patrimônio de afetação,
que tenha a opção pelo RET efetivada antes de 1º de janeiro de 2029,
optar pelo recolhimento do IBS e da CBS: 2,08% da receita mensal
recebida no RET geral (inciso I) e 0,53% no RET do Minha Casa, Minha
Vida (inciso II). O art. 510 unifica o IRPJ e a CSLL desses regimes em
1,92% e 0,47%, e o art. 542, XXVI, revoga o PIS e a COFINS; pelo art.
544, III, os arts. 509 a 515 e 542 valem desde 1º de janeiro de 2027.
Assim o total continua em 4% e em 1%, e só a composição muda: em vez de
PIS, COFINS, IRPJ e CSLL, passam a ser IRPJ e CSLL (1,92% no geral) mais
IBS e CBS (2,08% no geral). As alíquotas de 2,08%, 0,53% e 3,65% são
uniformes em todo o país (art. 472, parágrafo único, II), e o valor pago
é repartido entre a CBS e as parcelas estadual, distrital e municipal do
IBS na proporção das alíquotas de referência (art. 485, § 8º; art. 344,
parágrafo único, IV). Por isso o desenho não guarda um percentual fixo
por estado: guarda o percentual conjunto de IBS e CBS e faz a repartição
pelas alíquotas de referência de Cad_Aliquota.

Três ajustes do desenho, aprovados por Alberto: (1) a regra que vale
para o empreendimento fica fixada na data da opção
(Cad_Regra_Imobiliaria, referenciada por
Cad_Empreendimento_Imobiliario), e a composição do percentual tem
vigência própria e vale pela competência (a mesma regra é paga com PIS e
COFINS até dezembro de 2026 e com IBS e CBS depois); (2) CBS e IBS
entram na composição como tributos de Cad_Imposto, com a linha conjunta
de 2,08% repartida na apuração; (3) os efeitos do art. 485, §§ 2º a 6º
(créditos vedados, redutores não usados, aquisição por contribuinte do
regime regular, estorno dos créditos de custos indiretos) são
indicadores da regra, e não lógica no código. O mesmo mecanismo passa a
atender o parcelamento do solo do art. 486 e a locação do art. 487, com
3,65% (seção 6.2), e a incorporação que não optou pelo RET segue o
regime geral do Livro sobre bens imóveis (seção 6.3). Como o mecanismo
deixou de ser só do RET, as entidades ganharam nomes gerais:
Cad_Empreendimento_Imobiliario, Cad_Regra_Imobiliaria,
Cad_Regra_Imobiliaria_Composicao, Mov_Apuracao_Imobiliaria e
Mov_Apuracao_Imobiliaria_Item.

-   O empreendimento é um cadastro próprio, ligado à obra (Cad_Obra tem
    a modalidade incorporação imobiliária) e a um participante que
    representa o CNPJ específico do empreendimento, como já se faz com a
    matriz e as filiais (art. 270: a apuração é por empreendimento,
    vinculada a um CNPJ ou CPF específico, com cada obra, incorporação
    ou parcelamento como centro de custo distinto). A mesma tabela
    atende a construtora do art. 29, que não tem patrimônio de afetação:
    nesse caso o empreendimento aponta para o contrato de construção
    (Cad_Gestao_Contrato) em vez do memorial de incorporação.

-   A escrituração segregada usa o mecanismo de dimensão contábil que a
    obra já usa. Os custos e despesas indiretos são apropriados a cada
    empreendimento na proporção dos custos diretos próprios (Lei 10.931,
    art. 4º, § 4º; LC 214, art. 486, § 10), pela entidade
    Mov_Alocacao_Custo_Indireto_Imobiliario (seção 6.2).

-   As receitas e os custos de um empreendimento no RET ficam fora da
    apuração regular de IRPJ, CSLL, PIS e COFINS da empresa (Lei 12.024,
    art. 2º, § 3º) e, com a opção do art. 485, fora da apuração regular
    do IBS e da CBS (§ 1º). A apuração de IRPJ e CSLL da seção 6 passa a
    excluir as linhas ligadas a um empreendimento no RET, e a apuração
    de tributos por item (Mov_Apuracao_Tributo_Item) não gera crédito
    para as compras marcadas com o empreendimento (art. 485, § 2º; seção
    6.3).

Cad_Empreendimento_Imobiliario

Nova, em Contabilidade & Fiscal (antes Cad_Incorporacao_Imobiliaria). Um
empreendimento da empresa: a incorporação imobiliária, com o patrimônio
de afetação, o parcelamento do solo, ou a construção contratada no Minha
Casa, Minha Vida ou no Casa Verde e Amarela. É a unidade de apuração do
art. 270 da LC 214: cada empreendimento tem CNPJ ou CPF específico e é
um centro de custo distinto.

*Vigência: não --- a opção é irretratável e o fim é um fato, a data do
recebimento integral; a regra fica fixada na data da opção
(ID_Regra_Imobiliaria) e o que muda por competência está na composição.*

  ---------------------------------------- ------------------------- ------------------------------------------------------------
  **Campo**                                **Tipo lógico**           **Descrição / regra**

  **ID_Empreendimento**                    *identificador*           ---

  **ID_Empresa**                           *referência               A incorporadora, a loteadora ou a construtora.
                                           (Cad_Empresa)*            

  **Tipo_Empreendimento**                  *enumeração               A construção contratada é o caso do art. 29 da IN 2.179; o
                                           {incorporacao,            parcelamento do solo é o do art. 486 da LC 214.
                                           parcelamento_solo,        
                                           construcao_contratada}*   

  **ID_Participante_Especifico**           *referência               O participante com o CNPJ ou o CPF específico do
                                           (Cad_Participante,        empreendimento, exigido no DARF (Lei 10.931, art. 5º,
                                           opcional)*                parágrafo único; IN 2.179, inscrição no evento 109) e na
                                                                     apuração do IBS e da CBS (LC 214, art. 270).

  **ID_Obra**                              *referência (Cad_Obra,    A obra do empreendimento.
                                           opcional)*                

  **ID_Contrato**                          *referência               O contrato de construção, quando o empreendimento é a
                                           (Cad_Gestao_Contrato,     construção contratada do art. 29.
                                           Fase 6, opcional)*        

  **ID_Municipio**                         *referência               O município onde fica o imóvel; é ele que decide a parcela
                                           (Cad_Municipio)*          municipal e a estadual do IBS na repartição do pagamento.

  **Descricao**                            *texto*                   O nome do empreendimento.

  **Codigo_Obra_Cadastro**                 *código (até 30),         A identificação cadastral da obra de construção civil no
                                           opcional*                 cadastro imobiliário (LC 214, art. 269 e 265). O tamanho
                                                                     definitivo depende do leiaute oficial (seção 12).

  **Estrutura_Juridica**                   *enumeração {direta,      Se o empreendimento é feito direto pela empresa ou por
                                           scp}*                     sociedade em conta de participação; na SCP o sócio ostensivo
                                                                     recolhe (LC 214, art. 264).

  **Numero_Registro_Incorporacao**         *código (até 30),         O registro do memorial de incorporação no cartório de
                                           opcional*                 imóveis. Vazio na construção do art. 29 e no parcelamento.

  **Data_Registro_Memorial**               *data, opcional*          ---

  **Data_Afetacao**                        *data, opcional*          O registro da afetação, requisito da opção pelo RET da
                                                                     incorporação e do art. 485.

  **Numero_Registro_Parcelamento**         *código (até 30),         O registro do parcelamento do solo (Lei 6.766/1979); o
                                           opcional*                 pedido de registro tem de estar efetivado antes de 1º de
                                                                     janeiro de 2029 para a opção do art. 486.

  **Data_Registro_Parcelamento**           *data, opcional*          ---

  **ID_Regra_Imobiliaria**                 *referência               A regra fixada na data da opção (RET, ou art. 485/486);
                                           (Cad_Regra_Imobiliaria,   vazio se o empreendimento não optou por regime especial e
                                           opcional)*                segue o regime geral da seção 6.3. Cada linha de
                                                                     Cad_Regra_Imobiliaria é uma versão, e a referência guarda a
                                                                     que valia na data da opção.

  **Numero_Ade_Opcao**                     *código (até 30),         O número do Ato Declaratório Executivo da Receita que
                                           opcional*                 reconhece a opção pelo RET.

  **Data_Ade_Opcao**                       *data, opcional*          A data do Ato Declaratório Executivo; é a data da opção que
                                                                     fixa a regra. A opção é irretratável.

  **Opcao_Ibs_Cbs**                        *booleano*                Se a empresa optou pelo recolhimento de IBS e CBS na forma
                                                                     do art. 485 (RET) ou do art. 486 (parcelamento do solo).
                                                                     Verdadeiro muda a composição aplicada
                                                                     (Cad_Regra_Imobiliaria_Composicao.Condicao_Opcao_Ibs_Cbs).

  **Data_Opcao_Ibs_Cbs**                   *data, opcional*          A data da opção pelo IBS e pela CBS; só preenchida quando
                                                                     Opcao_Ibs_Cbs é verdadeiro. A forma e o prazo da opção
                                                                     dependem de regulamento (seção 12).

  **Data_Inscricao_Cnpj_Empreendimento**   *data, opcional*          A inscrição do CNPJ específico do empreendimento (evento
                                                                     109).

  **Data_Baixa_Cnpj_Empreendimento**       *data, opcional*          A baixa do CNPJ do empreendimento, feita depois do fim do
                                                                     regime (IN 2.179, art. 36).

  **Data_Recebimento_Integral**            *data, opcional*          O recebimento integral das vendas das unidades ou do
                                                                     contrato, quando o RET termina.
  ---------------------------------------- ------------------------- ------------------------------------------------------------

Cad_Regra_Imobiliaria

Nova, em Contabilidade & Fiscal (antes Cad_Ret_Regra). Os parâmetros de
cada regime especial de tributação de imóveis: os três tipos de RET e as
opções dos arts. 486 e 487 da LC 214. Alberto apontou que o limite de
valor oscila ao longo do tempo, por isso é dado com vigência, e não
valor no código. Os efeitos do art. 485, §§ 2º a 6º, e dos artigos
correspondentes são indicadores da regra.

*Vigência: sim --- a lei muda critérios, códigos, limites e efeitos por
data; uma mudança é uma nova linha, e a antiga continua valendo para os
empreendimentos que optaram na sua época.*

  ------------------------------------ --------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**             **Descrição / regra**

  **ID_Regra_Imobiliaria**             *identificador*             ---

  **ID_Tipo_Regime_Imobiliario**       *referência                 Um de cinco: ret_geral (4%),
                                       (Cad_Classe_Sistema,        ret_interesse_social (1%),
                                       domínio =                   ret_construtora_art29,
                                       tipo_regime_imobiliario)*   parcelamento_art486 (3,65%) ou
                                                                   locacao_art487 (3,65%).

  **Criterio_Receita**                 *enumeração {recebida,      Recebida no RET da incorporação, no
                                       auferida}*                  parcelamento e na locação; auferida pelo
                                                                   contrato na construtora do art. 29.

  **Codigo_Receita_Darf**              *código (até 6), opcional*  O código de arrecadação unificado no
                                                                   DARF (carga inicial: 4095 no RET geral,
                                                                   1068 no de interesse social). Vazio nas
                                                                   linhas cujo recolhimento não é por DARF.

  **Valor_Maximo_Unidade**             *número, opcional*          O limite de valor da unidade. Só existe
                                                                   no regime da construtora do art. 29 (R\$
                                                                   100 mil ou R\$ 124 mil, conforme a
                                                                   vigência). Vazio nos outros.

  **Data_Limite_Opcao**                *data, opcional*            A data antes da qual o pedido de opção
                                                                   tem de estar efetivado: 1º de janeiro de
                                                                   2029 no art. 485, no art. 486 e no RET
                                                                   que conta para a opção do IBS e da CBS.

  **Pagamento_Definitivo**             *booleano*                  Se o pagamento é definitivo, sem
                                                                   restituição nem compensação (RET; art.
                                                                   486, § 8º; art. 487, § 7º).

  **Restituicao_No_Distrato**          *booleano*                  Se há restituição em caso de distrato da
                                                                   operação (só o art. 486, § 8º).

  **Veda_Credito_Ibs_Cbs**             *booleano*                  Se o crédito de IBS e CBS das aquisições
                                                                   do empreendimento é vedado (art. 485, §
                                                                   2º; art. 486, § 3º; art. 487, § 4º).

  **Veda_Redutores_Ajuste_Social**     *booleano*                  Se a opção impede o redutor de ajuste e
                                                                   o redutor social na alienação do imóvel
                                                                   (art. 485, § 3º; art. 486, § 4º; art.
                                                                   487, § 5º, só o social).

  **Estorna_Credito_Custo_Indireto**   *booleano*                  Se os créditos de IBS e CBS dos custos e
                                                                   despesas indiretos apropriados ao
                                                                   empreendimento têm de ser estornados
                                                                   (art. 485, § 6º; art. 486, § 11; art.
                                                                   487, § 10).

  **Impede_Deducao_Art_488**           *booleano*                  Se a dedução do art. 488 (seção 6.3) não
                                                                   pode ser usada por quem tem a opção
                                                                   (art. 488, § 5º).

  **Gera_Redutor_Ajuste_Adquirente**   *booleano*                  Se o adquirente do regime regular
                                                                   constitui redutor de ajuste como se
                                                                   comprasse de não contribuinte (art. 485,
                                                                   § 5º; art. 486, § 6º) e não tem crédito
                                                                   da aquisição (art. 485, § 4º; art. 486,
                                                                   § 5º).

  **Fundamento_Legal**                 *texto, opcional*           A lei ou a norma que fixou os parâmetros
                                                                   desta linha.

  **Vigencia_Inicio**                  *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                      Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*           Por que esta versão foi criada.
  ------------------------------------ --------------------------- ----------------------------------------

Cad_Regra_Imobiliaria_Composicao

Nova, em Contabilidade & Fiscal (antes Cad_Ret_Composicao). A composição
do percentual por tributo: quanto de IRPJ, CSLL, PIS, COFINS, CBS e IBS
há em cada linha da regra, em cada período. Tem vigência própria porque
a mesma regra é paga com uma composição até dezembro de 2026 e com outra
depois (LC 214, arts. 485, 510 e 542, XXVI).

*Vigência: sim --- própria, pela competência; o percentual conjunto e o
de cada tributo mudam por lei, e uma mudança é uma nova linha.*

  ------------------------------------- -------------------------- -------------------------------------------------
  **Campo**                             **Tipo lógico**            **Descrição / regra**

  **ID_Regra_Imobiliaria_Composicao**   *identificador*            ---

  **ID_Regra_Imobiliaria**              *referência                Única por (ID_Regra_Imobiliaria, ID_Imposto,
                                        (Cad_Regra_Imobiliaria)*   Tipo_Linha, Condicao_Opcao_Ibs_Cbs,
                                                                   Vigencia_Inicio).

  **Tipo_Linha**                        *enumeração {tributo,      tributo = uma linha de um tributo de Cad_Imposto.
                                        conjunto_ibs_cbs}*         conjunto_ibs_cbs = o percentual conjunto de IBS e
                                                                   CBS (2,08% no RET geral e 0,53% no de interesse
                                                                   social), sem ID_Imposto, que a apuração reparte
                                                                   pelas alíquotas de referência.

  **ID_Imposto**                        *referência (Cad_Imposto,  IRPJ, CSLL, PIS, COFINS, CBS ou IBS. Vazio quando
                                        Fase 0, opcional)*         Tipo_Linha é conjunto_ibs_cbs.

  **Percentual_Receita**                *número*                   Percentual sobre a receita mensal. Carga inicial
                                                                   do RET geral até dezembro de 2026: 1,26 de IRPJ,
                                                                   0,66 de CSLL, 0,37 de PIS e 1,71 de COFINS,
                                                                   somando 4. A partir de janeiro de 2027, com a
                                                                   opção: 1,92 de IRPJ e CSLL (a divisão entre os
                                                                   dois é ponto de confirmação) e 2,08 conjuntos de
                                                                   IBS e CBS, somando 4. No de interesse social:
                                                                   0,31, 0,16, 0,09 e 0,44 (soma 1) e, a partir de
                                                                   2027, 0,47 de IRPJ e CSLL e 0,53 de IBS e CBS
                                                                   (soma 1). No art. 486 e no 487: 3,65 conjuntos.

  **Condicao_Opcao_Ibs_Cbs**            *enumeração {qualquer,     Se a linha vale só para o empreendimento que
                                        com_opcao, sem_opcao}*     optou pelo IBS e pela CBS
                                                                   (Cad_Empreendimento_Imobiliario.Opcao_Ibs_Cbs),
                                                                   só para o que não optou, ou para os dois.

  **Codigo_Receita_Darf_Suspensa**      *código (até 6), opcional* O código do DARF deste tributo enquanto a
                                                                   exigibilidade está suspensa (carga inicial: 4112,
                                                                   4153, 4138 e 4166, conforme o tributo). Vazio se
                                                                   a linha não previr.

  **Vigencia_Inicio**                   *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                      *data*                     Último dia em que esta versão vale (inclusive).
                                                                   Sempre preenchida: 31/12/9999 quando o fim é
                                                                   indefinido (versão vigente).

  **Motivo_Vigencia**                   *texto, opcional*          Por que esta versão foi criada.
  ------------------------------------- -------------------------- -------------------------------------------------

Mov_Apuracao_Imobiliaria

Nova, em Contabilidade & Fiscal (antes Mov_Apuracao_Ret). A apuração
mensal de um empreendimento com regime especial, ou de uma locação
optante do art. 487, com pagamento unificado.

*Vigência: não.*

  -------------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                    **Descrição / regra**

  **ID_Apuracao_Imobiliaria**            *identificador*                    ---

  **ID_Empreendimento**                  *referência                        O empreendimento apurado. Exatamente um
                                         (Cad_Empreendimento_Imobiliario,   entre ID_Empreendimento e
                                         opcional)*                         ID_Locacao_Opcao é preenchido.

  **ID_Locacao_Opcao**                   *referência (Cad_Locacao_Opcao,    A opção de locação apurada (art. 487,
                                         opcional)*                         seção 6.2).

  **ID_Regra_Imobiliaria**               *referência                        A regra do empreendimento ou da opção,
                                         (Cad_Regra_Imobiliaria)*           fixada na data da opção; guarda de onde
                                                                            vieram os parâmetros. As linhas de
                                                                            composição são escolhidas pela
                                                                            competência.

  **Competencia**                        *competência*                      ---

  **Valor_Receita_Bruta**                *número*                           A receita do mês pelo critério da regra:
                                                                            recebida das unidades, mais receitas
                                                                            financeiras e variações monetárias (art.
                                                                            486, § 7º; art. 487, § 6º), ou auferida
                                                                            pelo contrato.

  **Valor_Deducoes**                     *número*                           Vendas canceladas, devoluções e
                                                                            descontos incondicionais do mês, mais o
                                                                            excesso não deduzido de meses
                                                                            anteriores, limitado à receita.

  **Valor_Excesso_Deducao_Proximo**      *número*                           O que sobrou de dedução e passa para o
                                                                            mês seguinte.

  **Valor_Base_Calculo**                 *número*                           A receita menos as deduções.

  **Valor_Total_A_Pagar**                *número*                           A soma dos itens. Pagamento definitivo,
                                                                            quando a regra assim previr.

  **Data_Vencimento**                    *data*                             O dia 20 do mês seguinte à receita, ou o
                                                                            próximo dia útil.

  **Indicador_Exigibilidade_Suspensa**   *booleano*                         Se a exigibilidade estava suspensa;
                                                                            nesse caso o DARF sai por tributo, com o
                                                                            código da composição.

  **Codigo_Receita_Darf**                *código (até 6), opcional*         O código unificado da regra, que leva o
                                                                            CNPJ do empreendimento. Vazio quando a
                                                                            exigibilidade estava suspensa e o código
                                                                            está nos itens, e quando o recolhimento
                                                                            do IBS e da CBS não é por DARF (seção
                                                                            12).

  **Status**                             *enumeração {calculada,            Confirmada = gerou o lançamento
                                         confirmada}*                       contábil.

  **ID_Lote**                            *referência (Mov_Lote_Lancamento,  O lote que contabilizou a apuração.
                                         opcional)*                         
  -------------------------------------- ---------------------------------- ----------------------------------------

Mov_Apuracao_Imobiliaria_Item

Nova, em Contabilidade & Fiscal (antes Mov_Apuracao_Ret_Item). Uma linha
por tributo, e por ente destinatário no caso do IBS e da CBS, da
apuração.

*Vigência: não.*

  ------------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                             **Tipo lógico**                       **Descrição / regra**

  **ID_Apuracao_Imobiliaria_Item**      *identificador*                       ---

  **ID_Apuracao_Imobiliaria**           *referência                           ---
                                        (Mov_Apuracao_Imobiliaria)*           

  **ID_Regra_Imobiliaria_Composicao**   *referência                           A linha de composição usada, escolhida
                                        (Cad_Regra_Imobiliaria_Composicao)*   pela competência; guarda a origem do
                                                                              percentual.

  **ID_Imposto**                        *referência (Cad_Imposto, Fase 0)*    O tributo. Na linha conjunta de IBS e
                                                                              CBS, o item gera uma linha para a CBS e
                                                                              uma para o IBS de cada ente.

  **Percentual_Aplicado**               *número*                              O percentual da composição na época; na
                                                                              linha conjunta, o percentual conjunto
                                                                              multiplicado pela proporção da alíquota
                                                                              de referência do tributo e do ente.

  **Valor_Tributo**                     *número*                              ---

  **Ente_Destino**                      *enumeração {uniao, estado,           A quem o valor pertence: união (CBS e
                                        municipio}*                           tributos federais), estado (parcela
                                                                              estadual do IBS) ou município (parcela
                                                                              municipal). O Distrito Federal tem a
                                                                              parcela estadual e a municipal, e cada
                                                                              uma vira uma linha.

  **ID_Estado**                         *referência (Cad_Estado, opcional)*   O estado, quando Ente_Destino é estado.

  **ID_Municipio**                      *referência (Cad_Municipio,           O município, quando Ente_Destino é
                                        opcional)*                            município.

  **ID_Aliquota_Referencia**            *referência (Cad_Aliquota, opcional)* A alíquota de referência
                                                                              (Cad_Aliquota.Eh_Aliquota_Referencia)
                                                                              que deu a proporção da repartição; vazio
                                                                              nos tributos que não são repartidos.

  **Codigo_Receita_Darf**               *código (até 6), opcional*            O código deste tributo no DARF quando a
                                                                              exigibilidade estava suspensa.
  ------------------------------------- ------------------------------------- ----------------------------------------

6.2. Parcelamento do solo e locação optantes: arts. 486 e 487 da LC 214

Alberto decidiu que estes dois regimes entram no Bloco 2. Pelo art. 486,
quem aliena imóvel decorrente de parcelamento do solo, com o pedido de
registro efetivado antes de 1º de janeiro de 2029, pode optar pelo
recolhimento de IBS e CBS de 3,65% da receita bruta recebida, e o
pagamento é definitivo, salvo distrato. Pelo art. 487, quem faz locação,
cessão onerosa ou arrendamento de imóvel por prazo determinado pode
optar pelos mesmos 3,65%, só para os contratos que a lei descreve: os
não residenciais, firmados até a publicação da LC 227 e registrados em
cartório até 31 de dezembro de 2025 (ou disponibilizados à Receita e ao
Comitê Gestor), pelo prazo original; e os residenciais, firmados até a
publicação, pelo prazo original ou até 31 de dezembro de 2028, o que
ocorrer primeiro. Os dois regimes usam Cad_Regra_Imobiliaria, a
composição e a apuração da seção 6.1. O parcelamento do solo é um
empreendimento (Tipo_Empreendimento = parcelamento_solo), e a locação é
uma opção por contrato, que a entidade abaixo registra.

Cad_Locacao_Opcao

Nova, em Contabilidade & Fiscal. A opção do art. 487 da LC 214 para um
contrato de locação, cessão onerosa ou arrendamento de imóvel por prazo
determinado, com os dados que a lei exige para a opção valer.

*Vigência: não --- a opção nasce de um contrato com data certa e o fim é
um fato calculado na criação; um aditivo que mude o prazo é tratado na
consolidação.*

  --------------------------------- -------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**            **Descrição / regra**

  **ID_Locacao_Opcao**              *identificador*            ---

  **ID_Empresa**                    *referência (Cad_Empresa)* O locador, cedente ou arrendador.

  **ID_Contrato**                   *referência                O contrato de locação, quando existe no
                                    (Cad_Gestao_Contrato, Fase sistema.
                                    6, opcional)*              

  **ID_Regra_Imobiliaria**          *referência                A regra do art. 487, fixada na data da
                                    (Cad_Regra_Imobiliaria)*   opção.

  **ID_Participante_Locatario**     *referência                O locatário, cessionário ou
                                    (Cad_Participante)*        arrendatário.

  **Finalidade**                    *enumeração {residencial,  Decide o critério de prazo e a data de
                                    nao_residencial}*          fim da opção (art. 487, § 1º, I e II).

  **Data_Assinatura_Contrato**      *data*                     A data de assinatura, que tem de ser
                                                               anterior à publicação da LC 227.

  **Forma_Comprovacao_Data**        *enumeração                Como a data foi comprovada; o pagamento
                                    {firma_reconhecida,        da locação até o último dia do mês
                                    assinatura_eletronica,     seguinte ao primeiro mês do contrato
                                    pagamento_locacao}*        vale só para o residencial.

  **Data_Registro_Cartorio**        *data, opcional*           O registro no Registro de Imóveis ou no
                                                               Registro de Títulos e Documentos; até 31
                                                               de dezembro de 2025 no não residencial,
                                                               quando não houver a disponibilização.

  **Data_Disponibilizacao_Fisco**   *data, opcional*           A disponibilização do contrato à Receita
                                                               e ao Comitê Gestor do IBS, que substitui
                                                               o registro no não residencial, nos
                                                               termos do regulamento.

  **Data_Opcao**                    *data*                     A data da opção.

  **Data_Fim_Prazo_Original**       *data*                     O fim do prazo original do contrato.

  **Data_Fim_Regime**               *data*                     Até quando a opção vale: o fim do prazo
                                                               original no não residencial; o menor
                                                               entre o fim do prazo original e 31 de
                                                               dezembro de 2028 no residencial.
  --------------------------------- -------------------------- ----------------------------------------

Cad_Locacao_Opcao_Imovel

Nova, em Contabilidade & Fiscal. Os imóveis de cada contrato com opção
do art. 487; um contrato pode abranger mais de um imóvel.

*Vigência: não.*

  ----------------------------- ---------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**        **Descrição / regra**

  **ID_Locacao_Opcao_Imovel**   *identificador*        ---

  **ID_Locacao_Opcao**          *referência            Único por (ID_Locacao_Opcao, ID_Imovel).
                                (Cad_Locacao_Opcao)*   

  **ID_Imovel**                 *referência            ---
                                (Cad_Imovel, seção     
                                6.3)*                  
  ----------------------------- ---------------------- ----------------------------------------

Mov_Alocacao_Custo_Indireto_Imobiliario

Nova, em Contabilidade & Fiscal. O rateio mensal dos custos e despesas
indiretos da empresa aos empreendimentos e às locações com regime
especial: na proporção dos custos diretos próprios, no RET e no
parcelamento (Lei 10.931, art. 4º, § 4º; LC 214, art. 486, § 10), e na
proporção das receitas, na locação (art. 487, § 9º). Também serve para
os custos indiretos alocados à dedução do art. 488 (seção 6.3).

*Vigência: não.*

  -------------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                    **Descrição / regra**

  **ID_Alocacao_Custo_Indireto**         *identificador*                    ---

  **ID_Empresa**                         *referência (Cad_Empresa)*         ---

  **Competencia**                        *competência*                      ---

  **ID_Empreendimento**                  *referência                        Exatamente um entre ID_Empreendimento e
                                         (Cad_Empreendimento_Imobiliario,   ID_Locacao_Opcao é preenchido.
                                         opcional)*                         

  **ID_Locacao_Opcao**                   *referência (Cad_Locacao_Opcao,    ---
                                         opcional)*                         

  **Finalidade_Alocacao**                *enumeração {regime_especial,      Se o rateio serve à apuração do regime
                                         deducao_art_488}*                  especial (estorno dos créditos) ou à
                                                                            dedução do art. 488.

  **Criterio_Rateio**                    *enumeração {custo_direto,         custo_direto no RET, no parcelamento e
                                         receita}*                          no art. 488; receita na locação.

  **Valor_Custo_Indireto_Total**         *número*                           Os custos e despesas indiretos pagos
                                                                            pela empresa no mês.

  **Valor_Base_Rateio_Empreendimento**   *número*                           Os custos diretos (ou a receita) do
                                                                            empreendimento ou da locação no mês.

  **Valor_Base_Rateio_Total**            *número*                           A soma dos custos diretos de todas as
                                                                            atividades da empresa (ou a receita
                                                                            total) no mês.

  **Percentual_Alocado**                 *número*                           A razão entre as duas bases.

  **Valor_Alocado**                      *número*                           O custo indireto que coube ao
                                                                            empreendimento ou à locação.

  **Valor_Credito_A_Estornar**           *número, opcional*                 Os créditos de IBS e CBS desses custos
                                                                            que a regra manda estornar
                                                                            (Estorna_Credito_Custo_Indireto); vazio
                                                                            quando Finalidade_Alocacao é
                                                                            deducao_art_488.

  **ID_Lote**                            *referência (Mov_Lote_Lancamento,  O lote que contabilizou o rateio e o
                                         opcional)*                         estorno.
  -------------------------------------- ---------------------------------- ----------------------------------------

6.3. Regime geral de bens imóveis e dedução do art. 488: arts. 251 a 270
e 488 da LC 214

O empreendimento que não optou por regime especial, e o contribuinte do
regime regular que aliena, aluga ou administra imóveis, seguem o
Capítulo dos bens imóveis (arts. 251 a 270). Alberto decidiu que ele
entra no Bloco 2. O dicionário não tem cadastro de imóvel, de unidade
imobiliária nem de redutor; Cad_Obra guarda só a classificação de obra
do PAIC. O que a lei cria e o desenho registra: (1) o redutor de ajuste,
vinculado a cada imóvel do contribuinte a partir de 1º de janeiro de
2027, que reduz a base na alienação (arts. 257 e 258), corrigido pelo
IPCA, composto do valor inicial e do que entra depois (ITBI, laudêmio e
contrapartidas urbanísticas e ambientais), e que se mantém na alienação
para contribuinte do regime regular, se funde na fusão e se reparte na
divisão do imóvel; (2) o redutor social, de R\$ 100 mil por imóvel
residencial novo, R\$ 30 mil por lote residencial e R\$ 600 por mês na
locação residencial, corrigido pelo IPCA e usado uma vez por imóvel
(arts. 259 e 260); (3) a alíquota reduzida em 50% e, na locação, em 70%
(art. 261); (4) o fato gerador por tipo de operação, e o IBS e a CBS
devidos em cada pagamento na locação, na administração e, na
incorporação e no parcelamento, na alienação das unidades (arts. 254, §
2º, e 262); (5) a permuta, não tributada salvo a torna, com regras
próprias para o redutor (art. 252, §§ 2º, 5º e 5º-A); (6) o CIB, código
do imóvel no cadastro nacional (art. 265); e (7) a apuração por
empreendimento, com CNPJ ou CPF específico (art. 270). O art. 488
acrescenta a dedução, a partir de 1º de janeiro de 2029, do IBS pago nas
aquisições de 2027 a 2032 usadas na obra, com fatores de 1,0 (2027 e
2028), 0,9, 0,8, 0,7 e 0,6 (2029 a 2032), que não vale para quem optou
pelo art. 485 ou pelo art. 486.

Cad_Imovel

Nova, em Contabilidade & Fiscal. O imóvel urbano ou rural que a empresa
tem, ou teve, e sobre o qual há operação, redutor ou opção: a unidade
autônoma, o lote, o terreno, o prédio para venda ou o imóvel locado. É a
chave do redutor de ajuste e do CIB.

*Vigência: não --- o imóvel é a identidade; uso e área que valeram em
cada operação ficam copiados na operação, e a divisão ou a fusão gera
novos imóveis por Cad_Imovel_Sucessao.*

  -------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                    **Descrição / regra**

  **ID_Imovel**                    *identificador*                    ---

  **ID_Empresa**                   *referência (Cad_Empresa)*         A empresa proprietária. Muda na
                                                                      alienação, pelo evento de
                                                                      Mov_Operacao_Imobiliaria.

  **ID_Empreendimento**            *referência                        O empreendimento de que o imóvel é
                                   (Cad_Empreendimento_Imobiliario,   unidade; vazio no imóvel que não veio de
                                   opcional)*                         empreendimento.

  **Descricao**                    *texto*                            ---

  **ID_Tipo_Imovel**               *referência (Cad_Classe_Sistema,   terreno, lote, unidade_autonoma,
                                   domínio = tipo_imovel)*            predio_isolado, imovel_rural, outro
                                                                      (art. 262, § 1º, define unidade
                                                                      imobiliária).

  **Uso_Imovel**                   *enumeração {residencial,          Decide o redutor social. O uso que valeu
                                   nao_residencial}*                  em cada operação é copiado para a
                                                                      operação.

  **Codigo_Cib**                   *código (até 30), opcional*        O código do imóvel no CIB, do Sistema
                                                                      Nacional de Gestão de Informações
                                                                      Territoriais (art. 265). O tamanho
                                                                      definitivo depende do leiaute oficial
                                                                      (seção 12).

  **Numero_Matricula**             *código (até 30), opcional*        A matrícula do imóvel no cartório.

  **Numero_Inscricao_Municipal**   *código (até 30), opcional*        A inscrição do imóvel na prefeitura
                                                                      (IPTU).

  **ID_Municipio**                 *referência (Cad_Municipio)*       O município onde fica o imóvel.

  **Area_M2**                      *número, opcional*                 A área, critério de repartição do
                                                                      redutor quando não se identifica o valor
                                                                      de mercado (art. 257, § 6º, II).

  **Data_Primeira_Ocupacao**       *data, opcional*                   A primeira ocupação; sem ela o imóvel é
                                                                      novo, conceito do redutor social (art.
                                                                      259, § 1º, III, conforme regulamento).
  -------------------------------- ---------------------------------- ----------------------------------------

Cad_Imovel_Sucessao

Nova, em Contabilidade & Fiscal. A sucessão entre imóveis em divisão
(desmembramento, subdivisão, parcelamento) e em fusão (remembramento,
unificação), que decide o que acontece com o redutor de ajuste: soma na
fusão (art. 257, § 5º) e repartição na divisão (§ 6º). Mesmo padrão das
demais tabelas de sucessão do dicionário.

*Vigência: não --- registra um evento.*

  --------------------------------- ------------------ ----------------------------------------
  **Campo**                         **Tipo lógico**    **Descrição / regra**

  **ID_Imovel_Sucessao**            *identificador*    ---

  **ID_Imovel_Origem**              *referência        ---
                                    (Cad_Imovel)*      

  **ID_Imovel_Destino**             *referência        ---
                                    (Cad_Imovel)*      

  **Tipo_Sucessao**                 *enumeração        desmembramento cobre a divisão em geral;
                                    {desmembramento,   fusao cobre remembramento e unificação;
                                    fusao,             novo_codigo é a troca de código sem
                                    novo_codigo}*      mudança do imóvel.

  **Criterio_Alocacao_Redutor**     *enumeração        valor_mercado ou area na divisão (art.
                                    {valor_mercado,    257, § 6º, I e II); integral na fusão e
                                    area, integral}*   no novo código.

  **Percentual_Alocacao_Redutor**   *número*           A parcela do redutor da origem que vai
                                                       para este destino; 100 na fusão e no
                                                       novo código.

  **Data_Evento**                   *data*             ---
  --------------------------------- ------------------ ----------------------------------------

Cad_Imovel_Redutor_Ajuste

Nova, em Contabilidade & Fiscal. O redutor de ajuste vinculado a um
imóvel (art. 257): o valor inicial, a data de constituição e a situação.
O valor corrigido na data da alienação é calculado a partir do índice.

*Vigência: não --- o valor muda por componentes
(Mov_Imovel_Redutor_Componente) e pela correção do índice; a situação
muda pela alienação.*

  ------------------------------ ------------------------------ ----------------------------------------
  **Campo**                      **Tipo lógico**                **Descrição / regra**

  **ID_Imovel_Redutor**          *identificador*                ---

  **ID_Imovel**                  *referência (Cad_Imovel)*      Único: um imóvel tem um redutor vigente.
                                                                Com a extinção, a mesma linha guarda a
                                                                data.

  **ID_Tipo_Valor_Inicial**      *referência                    aquisicao_2026 (art. 258, I, a),
                                 (Cad_Classe_Sistema, domínio = valor_referencia (I, b), construcao_2026
                                 tipo_valor_inicial_redutor)*   (II), aquisicao_nao_contribuinte (III),
                                                                mantido_do_alienante (art. 257, § 4º, I,
                                                                e art. 258, § 10), alocado_sucessao
                                                                (art. 257, §§ 5º e 6º).

  **Data_Constituicao**          *data*                         31 de dezembro de 2026 nos casos I e II
                                                                do art. 258; a data da operação no caso
                                                                III.

  **Valor_Inicial**              *número*                       O valor inicial, já atualizado pelo IPCA
                                                                até a data de constituição quando
                                                                aplicável (art. 258, § 4º).

  **ID_Serie_Cotacao**           *referência                    A série do IPCA, ou do índice que o
                                 (Cad_Serie_Cotacao)*           substituir, que corrige o valor da
                                                                constituição até a data em que o imposto
                                                                é devido (art. 257, § 3º).

  **Limitado_Valor_Aquisicao**   *booleano*                     Se o redutor fica limitado ao valor de
                                                                aquisição corrigido, na venda em menos
                                                                de 3 anos de imóvel comprado de
                                                                contribuinte sem comprovação do ganho de
                                                                capital e do ITBI (art. 258, § 5º).

  **Situacao**                   *enumeração {vigente,          Extinto quando o imóvel é vendido para
                                 extinto}*                      quem não é do regime regular (art. 257,
                                                                § 4º, II).

  **Data_Extincao**              *data, opcional*               ---

  **ID_Operacao_Extincao**       *referência                    A alienação que extinguiu o redutor.
                                 (Mov_Operacao_Imobiliaria,     
                                 opcional)*                     
  ------------------------------ ------------------------------ ----------------------------------------

Mov_Imovel_Redutor_Componente

Nova, em Contabilidade & Fiscal. O que entra no redutor depois do valor
inicial (art. 257, § 2º, II, e art. 258, §§ 6º e 7º): o ITBI e o
laudêmio da aquisição, e as contrapartidas urbanísticas e ambientais
pagas ao poder público. Um evento por pagamento.

*Vigência: não --- registra um evento; uma correção gera uma nova
linha.*

  --------------------------- ------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                **Descrição / regra**

  **ID_Redutor_Componente**   *identificador*                ---

  **ID_Imovel_Redutor**       *referência                    ---
                              (Cad_Imovel_Redutor_Ajuste)*   

  **ID_Tipo_Componente**      *referência                    itbi, laudemio,
                              (Cad_Classe_Sistema, domínio = outorga_onerosa_construir,
                              tipo_componente_redutor)*      outorga_onerosa_uso,
                                                             contrapartida_urbanistica,
                                                             contrapartida_ambiental,
                                                             doacao_area_publica, outra.

  **Data_Constituicao**       *data*                         A data do pagamento dos tributos e das
                                                             contrapartidas, ou da transferência ao
                                                             poder público dos bens cedidos (art.
                                                             258, § 9º); é daí que corre a correção.

  **Valor**                   *número*                       ---

  **ID_Titulo_Baixa**         *referência (Mov_Titulo_Baixa, O pagamento que originou o componente,
                              opcional)*                     quando existe no sistema.

  **Credito_Origem_Vedado**   *booleano*                     Se o crédito de IBS e CBS das aquisições
                                                             feitas para a contrapartida é vedado
                                                             (art. 258, § 8º).
  --------------------------- ------------------------------ ----------------------------------------

Cad_Redutor_Social_Imobiliario

Nova, em Contabilidade & Fiscal. Os valores do redutor social (arts. 259
e 260): dado com vigência, e não valor no código.

*Vigência: sim --- o valor e o índice mudam por lei.*

  ---------------------------- ----------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**         **Descrição / regra**

  **ID_Redutor_Social**        *identificador*         ---

  **ID_Tipo_Redutor_Social**   *referência             venda_imovel_residencial_novo,
                               (Cad_Classe_Sistema,    venda_lote_residencial ou
                               domínio =               locacao_residencial.
                               tipo_redutor_social)*   

  **Valor_Base**               *número*                R\$ 100.000 por imóvel residencial novo,
                                                       R\$ 30.000 por lote residencial, R\$ 600
                                                       por mês na locação residencial.

  **Periodicidade_Uso**        *enumeração             Uma vez por imóvel na venda (art. 259, §
                               {uma_vez_por_imovel,    2º); por mês na locação (art. 260).
                               por_mes_por_imovel}*    

  **Data_Base_Atualizacao**    *data*                  A data de publicação da LC 214 (16 de
                                                       janeiro de 2025), de onde corre a
                                                       atualização mensal pelo IPCA (art. 259,
                                                       § 3º; art. 260, parágrafo único).

  **ID_Serie_Cotacao**         *referência             A série do IPCA, ou do índice que o
                               (Cad_Serie_Cotacao)*    substituir.

  **Fundamento_Legal**         *texto, opcional*       ---

  **Vigencia_Inicio**          *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                  Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*       Por que esta versão foi criada.
  ---------------------------- ----------------------- ----------------------------------------

Cad_Regime_Geral_Imobiliario

Nova, em Contabilidade & Fiscal. Os parâmetros do regime geral por tipo
de operação com imóvel: redução de alíquota, momento do fato gerador e
efeitos sobre os redutores (arts. 253, 254, 261 e 262). Dado com
vigência, e não regra no código.

*Vigência: sim --- a lei muda percentuais e momentos por data; uma
mudança é uma nova linha.*

  ---------------------------------- ----------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**               **Descrição / regra**

  **ID_Regime_Geral_Imobiliario**    *identificador*               ---

  **ID_Tipo_Operacao_Imobiliaria**   *referência                   alienacao,
                                     (Cad_Classe_Sistema, domínio  alienacao_incorporacao_parcelamento,
                                     = tipo_operacao_imobiliaria)* cessao_direitos_reais,
                                                                   locacao_cessao_arrendamento,
                                                                   locacao_ate_90_dias (art. 253, regras de
                                                                   hotelaria), administracao_intermediacao,
                                                                   construcao_civil.

  **Percentual_Reducao_Aliquota**    *número*                      50 nas operações do Capítulo; 70 na
                                                                   locação, cessão onerosa e arrendamento
                                                                   (art. 261 e parágrafo único).

  **Momento_Fato_Gerador**           *enumeração {ato_alienacao,   Art. 254: no ato da alienação, na
                                     celebracao_ato, pagamento,    celebração do ato de direito real, no
                                     fornecimento}*                pagamento (locação, administração e
                                                                   intermediação) ou no fornecimento
                                                                   (construção civil).

  **Devido_Em_Cada_Pagamento**       *booleano*                    Se o imposto é devido em cada pagamento,
                                                                   o caso da locação e da administração
                                                                   (art. 254, § 2º) e da alienação na
                                                                   incorporação e no parcelamento (art.
                                                                   262).

  **Permite_Redutor_Ajuste**         *booleano*                    Se o redutor de ajuste reduz a base
                                                                   (alienação, art. 257, § 1º).

  **Permite_Redutor_Social**         *booleano*                    Se o redutor social reduz a base
                                                                   (alienação residencial nova, lote e
                                                                   locação residencial).

  **Fundamento_Legal**               *texto, opcional*             ---

  **Vigencia_Inicio**                *data*                        Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                        Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*             Por que esta versão foi criada.
  ---------------------------------- ----------------------------- ----------------------------------------

Mov_Operacao_Imobiliaria

Nova, em Contabilidade & Fiscal. Uma operação com imóvel no regime
geral: alienação, cessão de direitos reais, locação, administração ou
intermediação, ou construção civil. Guarda o valor, os redutores
aplicados e a base; a apuração do imposto vai para
Mov_Apuracao_Tributo_Item (Origem_Tipo = pagamento_imobiliario).

*Vigência: não.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Operacao_Imobiliaria**       *identificador*                    ---

  **ID_Empresa**                    *referência (Cad_Empresa)*         ---

  **ID_Imovel**                     *referência (Cad_Imovel)*          ---

  **ID_Empreendimento**             *referência                        O empreendimento, quando a operação é
                                    (Cad_Empreendimento_Imobiliario,   dele; a apuração é por empreendimento
                                    opcional)*                         (art. 270).

  **ID_Regime_Geral_Imobiliario**   *referência                        A linha vigente na data do fato gerador.
                                    (Cad_Regime_Geral_Imobiliario)*    

  **ID_Participante_Contraparte**   *referência (Cad_Participante)*    O adquirente, locatário, ou tomador.

  **Contraparte_Regime_Regular**    *booleano*                         Se a contraparte é contribuinte do
                                                                       regime regular; decide se o redutor se
                                                                       mantém ou se extingue (art. 257, § 4º) e
                                                                       se o adquirente tem direito ao crédito.

  **Data_Fato_Gerador**             *data*                             A data do ato, na alienação (art. 254, §
                                                                       1º), ou do primeiro pagamento nos
                                                                       demais.

  **Uso_Imovel**                    *enumeração {residencial,          O uso na operação, copiado do cadastro.
                                    nao_residencial}*                  

  **Eh_Imovel_Novo**                *booleano*                         Se o imóvel era novo na operação,
                                                                       conceito do redutor social.

  **Valor_Operacao**                *número*                           O valor total da operação, com juros e
                                                                       variações monetárias (art. 255, § 1º).

  **ID_Pedido_Venda**               *referência (Mov_Pedido_Venda,     O pedido de venda que originou a
                                    opcional)*                         operação, quando existe.

  **ID_Nota_Fiscal_Saida**          *referência                        O documento fiscal emitido, quando
                                    (Mov_Nota_Fiscal_Saida, opcional)* existe.

  **Status**                        *enumeração {calculada,            Confirmada = gerou o lançamento
                                    confirmada}*                       contábil.
  --------------------------------- ---------------------------------- ----------------------------------------

Mov_Operacao_Imobiliaria_Pagamento

Nova, em Contabilidade & Fiscal. Cada pagamento de uma operação, com a
parte do redutor de ajuste e do redutor social que cabe a ele: os
redutores são deduzidos de cada parcela na proporção do valor total do
imóvel (art. 262, § 4º), inclusive as pagas antes de 1º de janeiro de
2027 (§ 5º).

*Vigência: não.*

  ---------------------------------- ----------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**               **Descrição / regra**

  **ID_Operacao_Pagamento**          *identificador*               ---

  **ID_Operacao_Imobiliaria**        *referência                   ---
                                     (Mov_Operacao_Imobiliaria)*   

  **Data_Pagamento**                 *data*                        ---

  **Valor_Pago**                     *número*                      ---

  **Percentual_Sobre_Valor_Total**   *número*                      A razão entre o valor pago e o valor
                                                                   total da operação, que rateia os
                                                                   redutores.

  **Valor_Redutor_Ajuste**           *número*                      A parte do redutor de ajuste, corrigido
                                                                   na data, que reduz a base desta parcela.

  **Valor_Redutor_Social**           *número*                      A parte do redutor social que reduz a
                                                                   base desta parcela, até o limite da
                                                                   base.

  **Valor_Base_Calculo**             *número*                      O valor pago menos os redutores.

  **ID_Titulo_Baixa**                *referência                   A baixa do título que recebeu o
                                     (Mov_Titulo_Baixa, opcional)* pagamento.
  ---------------------------------- ----------------------------- ----------------------------------------

Mov_Permuta_Imovel

Nova, em Contabilidade & Fiscal. A permuta de imóveis, não tributada
salvo a torna (art. 252, § 2º, I), e o que acontece com o redutor de
ajuste do imóvel dado e do recebido (§§ 5º e 5º-A; § 6º para a dação em
pagamento).

*Vigência: não --- registra um evento.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Permuta_Imovel**             *identificador*                    ---

  **ID_Empresa**                    *referência (Cad_Empresa)*         ---

  **ID_Participante_Contraparte**   *referência (Cad_Participante)*    ---

  **ID_Imovel_Dado**                *referência (Cad_Imovel)*          O imóvel que a empresa entrega.

  **ID_Imovel_Recebido**            *referência (Cad_Imovel,           O imóvel que a empresa recebe; vazio
                                    opcional)*                         enquanto a unidade a construir não
                                                                       existe.

  **ID_Empreendimento**             *referência                        O empreendimento das unidades a
                                    (Cad_Empreendimento_Imobiliario,   construir, na permuta para entrega
                                    opcional)*                         futura.

  **Data_Permuta**                  *data*                             ---

  **Contraparte_Regime_Regular**    *booleano*                         Se a contraparte é contribuinte do
                                                                       regime regular; decide qual regra do
                                                                       art. 252, § 5º ou § 5º-A vale para o
                                                                       redutor.

  **Fracao_Ideal_Percentual**       *número, opcional*                 A fração ideal das unidades permutadas,
                                                                       que rateia o redutor na permuta para
                                                                       entrega de unidades a construir (art.
                                                                       252, § 5º, II).

  **Valor_Torna**                   *número, opcional*                 A torna, que é tributada; vazio se não
                                                                       houver.

  **Sentido_Torna**                 *enumeração {paga, recebe},        Se a empresa paga ou recebe a torna;
                                    opcional*                          decide o cálculo do redutor do imóvel
                                                                       recebido (art. 252, § 5º-A, II, alíneas
                                                                       a a c).

  **ID_Criterio_Redutor**           *referência (Cad_Classe_Sistema,   mantido_do_dado (§ 5º, I),
                                    domínio =                          proporcional_fracao_ideal (§ 5º, II),
                                    criterio_redutor_permuta)*         sem_redutor_nao_contribuinte (§ 5º-A,
                                                                       I), igual_ao_dado (§ 5º-A, II, a),
                                                                       dado_mais_torna (b) ou dado_menos_torna
                                                                       (c).

  **Valor_Redutor_Recebido**        *número*                           O redutor constituído para o imóvel
                                                                       recebido; vazio se ele não existe ainda
                                                                       ou se não é constituído.

  **ID_Operacao_Torna**             *referência                        A operação que tributa a torna.
                                    (Mov_Operacao_Imobiliaria,         
                                    opcional)*                         
  --------------------------------- ---------------------------------- ----------------------------------------

Cad_Empreendimento_Parceiro

Nova, em Contabilidade & Fiscal. Os parceiros de um empreendimento de
loteamento por contrato de parceria e o percentual de cada um, que
rateia o redutor de ajuste e o redutor social (art. 257, § 7º; art. 259,
§ 4º).

*Vigência: sim --- o contrato de parceria pode ser aditado.*

  -------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                     **Descrição / regra**

  **ID_Empreendimento_Parceiro**   *identificador*                     ---

  **ID_Empreendimento**            *referência                         Único por (ID_Empreendimento,
                                   (Cad_Empreendimento_Imobiliario)*   ID_Participante, Vigencia_Inicio).

  **ID_Participante**              *referência (Cad_Participante)*     ---

  **Percentual_Parceria**          *número*                            O percentual do parceiro no contrato de
                                                                       parceria.

  **Vigencia_Inicio**              *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                              Último dia em que esta versão vale
                                                                       (inclusive). Sempre preenchida:
                                                                       31/12/9999 quando o fim é indefinido
                                                                       (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*                   Por que esta versão foi criada.
  -------------------------------- ----------------------------------- ----------------------------------------

Cad_Deducao_Imobiliaria_Fator

Nova, em Contabilidade & Fiscal. Os fatores da dedução do art. 488 (a
partir de 2029) por período de aquisição do bem ou serviço. A vigência
desta tabela é o período de aquisição.

*Vigência: sim --- o fator é por período de aquisição: Vigencia_Inicio e
Vigencia_Fim são o primeiro e o último dia do período em que o bem ou
serviço foi adquirido.*

  ---------------------------- ----------------- ----------------------------------------
  **Campo**                    **Tipo lógico**   **Descrição / regra**

  **ID_Deducao_Fator**         *identificador*   ---

  **Fator**                    *número*          1 (aquisições de 2027 e 2028), 0,9
                                                 (2029), 0,8 (2030), 0,7 (2031) e 0,6
                                                 (2032) (art. 488, § 3º).

  **Data_Inicio_Utilizacao**   *data*            A data a partir da qual a dedução pode
                                                 ser usada: 1º de janeiro de 2029.

  **Fundamento_Legal**         *texto, opcional* ---

  **Vigencia_Inicio**          *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*            Último dia em que esta versão vale
                                                 (inclusive). Sempre preenchida:
                                                 31/12/9999 quando o fim é indefinido
                                                 (versão vigente).

  **Motivo_Vigencia**          *texto, opcional* Por que esta versão foi criada.
  ---------------------------- ----------------- ----------------------------------------

Mov_Empreendimento_Deducao

Nova, em Contabilidade & Fiscal. A dedução do art. 488 gerada por uma
aquisição do empreendimento (bem ou serviço adquirido entre 2027 e 2032,
com incidência de ICMS ou ISS, contabilizado como custo direto e com
documento fiscal idôneo), ou por um custo indireto alocado (art. 488, §
2º).

*Vigência: não --- registra um evento; uma correção gera uma nova
linha.*

  --------------------------------- ------------------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                             **Descrição / regra**

  **ID_Empreendimento_Deducao**     *identificador*                             ---

  **ID_Empreendimento**             *referência                                 ---
                                    (Cad_Empreendimento_Imobiliario)*           

  **ID_Nota_Fiscal_Entrada_Item**   *referência (Mov_Nota_Fiscal_Entrada_Item,  O item da nota de entrada, no custo
                                    opcional)*                                  direto. Exatamente um entre este e
                                                                                ID_Alocacao_Custo_Indireto é preenchido.

  **ID_Alocacao_Custo_Indireto**    *referência                                 O rateio de custo indireto sujeito a
                                    (Mov_Alocacao_Custo_Indireto_Imobiliario,   ICMS ou ISS.
                                    opcional)*                                  

  **Data_Aquisicao**                *data*                                      Decide o fator.

  **Tributo_Incidente**             *enumeração {icms, iss}*                    O imposto sobre o qual a aquisição
                                                                                incidiu (art. 488, § 1º, I).

  **Valor_Base_Documento**          *número*                                    A base de cálculo do IBS e da CBS
                                                                                registrada no documento fiscal (art.
                                                                                488, § 3º).

  **ID_Deducao_Fator**              *referência                                 O fator do período de aquisição.
                                    (Cad_Deducao_Imobiliaria_Fator)*            

  **Fator_Aplicado**                *número*                                    Cópia do fator na época.

  **Valor_Dedutivel**               *número*                                    A base do documento multiplicada pelo
                                                                                fator.
  --------------------------------- ------------------------------------------- ----------------------------------------

Mov_Empreendimento_Deducao_Uso

Nova, em Contabilidade & Fiscal. O uso da dedução do art. 488 na base do
IBS de um pagamento, ou o ajuste da base de períodos anteriores ou
seguintes do mesmo empreendimento, quando a dedução excede a base do
período (art. 488, § 6º).

*Vigência: não --- registra um evento.*

  ------------------------------- -------------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Deducao_Uso**              *identificador*                        ---

  **ID_Empreendimento_Deducao**   *referência                            ---
                                  (Mov_Empreendimento_Deducao)*          

  **ID_Operacao_Pagamento**       *referência                            O pagamento cuja base foi reduzida.
                                  (Mov_Operacao_Imobiliaria_Pagamento,   
                                  opcional)*                             

  **Competencia_Ajustada**        *competência, opcional*                O período anterior ou seguinte ajustado,
                                                                         quando a dedução excedeu a base do
                                                                         período de origem.

  **Valor_Utilizado**             *número*                               O saldo da dedução é o valor dedutível
                                                                         menos a soma dos usos.
  ------------------------------- -------------------------------------- ----------------------------------------

Ligações com o resto do desenho, fora das entidades acima: o item do
pedido de compra e o item das notas de entrada e de saída ganham o
empreendimento, para a apuração por empreendimento e para negar o
crédito onde a regra o veda; Mov_Credito_Fiscal ganha o empreendimento,
para separar o crédito que o empreendimento gerou;
Mov_Apuracao_Tributo_Item ganha o valor pagamento_imobiliario em
Origem_Tipo, apontando o item de origem para
Mov_Operacao_Imobiliaria_Pagamento; e Cad_Aliquota ganha o indicador de
alíquota de referência (seção 4.2).

Mov_Pedido_Item, Mov_Nota_Fiscal_Entrada_Item,
Mov_Nota_Fiscal_Saida_Item, Mov_Credito_Fiscal --- campos novos

Ligação com o empreendimento.

*Vigência: não --- segue a tabela de origem.*

  ----------------------- ---------------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**                    **Descrição / regra**

  **ID_Empreendimento**   *referência                        O empreendimento a que a compra, a venda
                          (Cad_Empreendimento_Imobiliario,   ou o crédito pertence. Vazio na maior
                          opcional)*                         parte das empresas, que não têm
                                                             empreendimento.
  ----------------------- ---------------------------------- ----------------------------------------

Mov_Apuracao_Tributo_Item --- Origem_Tipo

Novo valor na enumeração existente.

*Vigência: não --- segue a tabela de origem.*

  ----------------- -------------------------- ----------------------------------------
  **Campo**         **Tipo lógico**            **Descrição / regra**

  **Origem_Tipo**   *enumeração                pagamento_imobiliario: a linha nasce de
                    {nota_fiscal_entrada,      um pagamento de
                    nota_fiscal_saida,         Mov_Operacao_Imobiliaria_Pagamento, e
                    evento_conta_financeira,   ID_Item_Origem aponta para ele.
                    pagamento_imobiliario}*    
  ----------------- -------------------------- ----------------------------------------

Domínios novos de Cad_Classe_Sistema desta seção:
tipo_regime_imobiliario, tipo_imovel, tipo_valor_inicial_redutor,
tipo_componente_redutor, tipo_redutor_social, tipo_operacao_imobiliaria
e criterio_redutor_permuta. O domínio tipo_ret, previsto na versão
anterior desta seção, é substituído por tipo_regime_imobiliario. Não
modelei os limites de pessoa física do art. 251 (R\$ 240 mil de locação
e mais de três imóveis), porque a empresa da Mlegate e as incorporadoras
são pessoas jurídicas; se o sistema for vendido a quem tenha esse
controle, entram como parâmetro.

7\. ECD e ECF (V-27, V-28)

7.1. ECD --- natureza da conta e signatários (V-27)

Cad_Conta_Contabil.Natureza ganha compensacao e outras, e o mapeamento
para o COD_NAT do registro I050 passa a ser explícito:

  ------------------------ ------------------------------------- -----------------
  **Natureza no            **COD_NAT (I050)**                    **Significado**
  dicionário**                                                   

  **ativo**                01                                    *Ativo*

  **passivo**              02                                    *Passivo*

  **patrimonio_liquido**   03                                    *Patrimônio
                                                                 líquido*

  **resultado**            04                                    *Contas de
                                                                 resultado*

  **compensacao (novo)**   05                                    *Contas de
                                                                 compensação*

  **outras (novo)**        09                                    *Outras*
  ------------------------ ------------------------------------- -----------------

Cad_Empresa_Responsavel --- campos novos

Registro J930 da ECD (signatários). Tipo_Papel ganha
auditor_independente, obrigatório na ECD de sociedade de grande porte.

*Vigência: sim --- mesma vigência de Cad_Empresa_Responsavel.*

  --------------------------------- ------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**           **Descrição / regra**

  **ID_Qualificacao_Assinante**     *referência               Ex.: 203 diretor, 205 administrador, 309
                                    (Cad_Classe_Sistema,      procurador, 900 contador, 920 auditor
                                    domínio =                 independente.
                                    qualificacao_assinante,   
                                    opcional)*                

  **ID_Estado_Crc**                 *referência (Cad_Estado,  UF do CRC --- só para contador.
                                    opcional)*                

  **Numero_Sequencial_Crc**         *código (até 12),         Número sequencial da certidão de
                                    opcional*                 regularidade profissional.

  **Data_Validade_Crc**             *data, opcional*          Validade da certidão.

  **Indicador_Responsavel_Legal**   *booleano*                ---
  --------------------------------- ------------------------- ----------------------------------------

7.2. ECF --- quadro societário (V-28)

Cad_Empresa_Socio --- campos novos

Registro Y600 da ECF.

*Vigência: sim --- mesma vigência de Cad_Empresa_Socio.*

  ----------------------------------------- ---------------------- ----------------------------------------
  **Campo**                                 **Tipo lógico**        **Descrição / regra**

  **ID_Qualificacao_Socio**                 *referência            Tabela de qualificação do QSA da
                                            (Cad_Classe_Sistema,   Receita.
                                            domínio =              
                                            qualificacao_socio,    
                                            opcional)*             

  **Percentual_Capital_Votante**            *número, opcional*     Separado do percentual do capital total
                                                                   (Percentual_Participacao, que já
                                                                   existe).

  **ID_Participante_Representante_Legal**   *referência            Sócio estrangeiro ou menor.
                                            (Cad_Participante,     
                                            opcional)*             

  **ID_Qualificacao_Representante**         *referência            Qualificação do representante.
                                            (Cad_Classe_Sistema,   
                                            domínio =              
                                            qualificacao_socio,    
                                            opcional)*             
  ----------------------------------------- ---------------------- ----------------------------------------

Os valores pagos a cada sócio no ano (pró-labore, lucros e dividendos,
juros sobre capital próprio e IR retido) não são gravados: são derivados
da folha, da distribuição de lucros (Bloco 3) e de Mov_Titulo_Retencao.

8\. EFD-Reinf (V-29)

Desde 2023, com a extinção da DIRF, a natureza do rendimento é
obrigatória nos eventos R-4010 e R-4020. A retenção hoje guarda tipo e
valor, mas não a base, a alíquota, o código de receita do DARF nem a
data do fato gerador.

Mov_Titulo_Retencao --- campos novos

Campos exigidos pela EFD-Reinf.

*Vigência: não.*

  ---------------------------- --------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**             **Descrição / regra**

  **ID_Natureza_Rendimento**   *referência                 Obrigatória nas retenções dos eventos
                               (Cad_Natureza_Rendimento,   R-4010 e R-4020.
                               opcional)*                  

  **Base_Calculo**             *número, opcional*          ---

  **Aliquota_Aplicada**        *número, opcional*          ---

  **Codigo_Receita**           *código (4), opcional*      Código de receita do DARF; validado
                                                           contra o que a natureza admite.

  **Data_Fato_Gerador**        *data*                      ---

  **ID_Tipo_Servico_Inss**     *referência                 Tabela 06 da Reinf --- cessão de mão de
                               (Cad_Classe_Sistema,        obra e empreitada (R-2010).
                               domínio =                   
                               tipo_servico_reinf,         
                               opcional)*                  

  **Cno**                      *código (12), opcional*     Cadastro Nacional de Obras, quando o
                                                           serviço é de obra.
  ---------------------------- --------------------------- ----------------------------------------

Cad_Natureza_Rendimento

Nova. Tabela 01 da EFD-Reinf.

*Vigência: sim.*

  ----------------------------------- ------------------------ ----------------------------------------
  **Campo**                           **Tipo lógico**          **Descrição / regra**

  **ID_Natureza_Rendimento**          *identificador*          ---

  **ID_Natureza_Rendimento_Versao**   *identificador da        Chave primária da versão --- mestre
                                      versão*                  referenciado.

  **Codigo**                          *código (5) ---          ---
                                      identidade*              

  **Descricao**                       *texto*                  ---

  **Evento_Reinf**                    *enumeração              ---
                                      {r4010_pessoa_fisica,    
                                      r4020_pessoa_juridica,   
                                      ambos}*                  

  **Vigencia_Inicio**                 *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                    *data*                   Último dia em que esta versão vale
                                                               (inclusive). Sempre preenchida:
                                                               31/12/9999 quando o fim é indefinido
                                                               (versão vigente).

  **Motivo_Vigencia**                 *texto, opcional*        Por que esta versão foi criada.
  ----------------------------------- ------------------------ ----------------------------------------

Cad_Natureza_Rendimento_Codigo_Receita

Nova. Os códigos de receita do DARF associados a cada natureza.

*Vigência: sim.*

  -------------------------------- ---------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**              **Descrição / regra**

  **ID_Natureza_Codigo_Receita**   *identificador*              ---

  **ID_Natureza_Rendimento**       *referência                  ---
                                   (Cad_Natureza_Rendimento)*   

  **Codigo_Receita**               *código (4)*                 ---

  **Aliquota_Padrao**              *número, opcional*           Sugestão de alíquota.

  **Vigencia_Inicio**              *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                       Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*            Por que esta versão foi criada.
  -------------------------------- ---------------------------- ----------------------------------------

9\. Rastro das Decisões e Sugestão de Tratamento (Requisito de Alberto)

9.1. O que existe hoje e o que falta

O Motor de Regras (Fase 0) tem regras, critérios, resultados e
Mov_Motor_Regra_Aplicacao_Log, que registra qual regra foi aplicada e o
resultado. O \"aprender com o tempo\" --- no CFOP de entrada de Compras
e no de saída de CRM & Vendas --- está descrito só como comportamento
(\"não é um campo novo de dados\"): não há onde gravar o rastro. O log
registra apenas quando uma regra bateu; não guarda o que foi sugerido, o
que o usuário fez, o contexto da operação nem o perfil da empresa
naquele dia.

9.2. Como o sistema sugere

-   Ordem: (1) a regra vigente, com a mais específica vencendo; (2) o
    precedente da própria filial, com o mesmo contexto e o mesmo
    perfil; (3) o padrão do cadastro do produto; (4) sem sugestão.

-   Sempre mostra a origem e o motivo, e nunca grava sozinho: o usuário
    aceita ou corrige.

-   O perfil da empresa (seção 4) entra na decisão como contexto:
    regime, incidência de PIS/COFINS, excesso de sublimite, regimes de
    ICMS. A habilitação em regime especial (REIDI, REPES) não vem do
    perfil: vem da linha de destinação da operação, como parte do
    contexto. Assim, o precedente de uma operação sob um perfil não vale
    para outro perfil. Não há chave estrangeira do Motor (Fase 0) para
    as tabelas de perfil (Contabilidade & Fiscal), o que inverteria a
    dependência entre os documentos.

9.3. A trilha

Mov_Decisao_Motor

Nova, na Fase 0. Uma linha por tratamento decidido --- CFOP, CST,
cClassTrib, natureza da receita, cBenef, tipo de crédito, natureza do
rendimento, conta contábil e os demais. Imutável: corrigir depois de
gravado gera uma nova decisão ligada à anterior.

*Vigência: não --- registro histórico imutável. Índice principal:
(ID_Filial, ID_Tipo_Tratamento, Data_Fato).*

  ---------------------------- -------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**            **Descrição / regra**

  **ID_Decisao**               *identificador*            ---

  **ID_Decisao_Anterior**      *referência                A decisão que esta corrige.
                               (Mov_Decisao_Motor,        
                               opcional)*                 

  **ID_Filial**                *referência (Cad_Filial)*  ---

  **ID_Tipo_Transacao**        *referência                Ex.: item de nota de entrada, item de
                               (Cad_Classe_Sistema,       nota de saída, lançamento, retenção.
                               domínio =                  
                               tipo_transacao_motor)*     

  **ID_Transacao**             *referência genérica*      ---

  **Data_Fato**                *data*                     A data do fato --- decide o perfil e a
                                                          regra vigentes.

  **ID_Area_Negocio**          *referência                Mesmo domínio de Cad_Motor_Regra.
                               (Cad_Classe_Sistema,       
                               domínio =                  
                               area_negocio_regra)*       

  **ID_Tipo_Tratamento**       *referência                O que foi decidido: cfop, cst_icms,
                               (Cad_Classe_Sistema,       cst_ipi, cst_pis_cofins, cst_ibs_cbs,
                               domínio =                  cclasstrib, natureza_receita, cbenef,
                               tipo_tratamento_motor)*    tipo_credito, natureza_rendimento,
                                                          conta_contabil, destinacao e demais.

  **Codigo_Sugerido**          *código (até 30),          Vazio quando não havia sugestão.
                               opcional*                  

  **Origem_Sugestao**          *enumeração {regra,        ---
                               precedente,                
                               cadastro_produto,          
                               nenhuma}*                  

  **ID_Regra**                 *referência                Quando Origem_Sugestao = regra.
                               (Cad_Motor_Regra,          
                               opcional)*                 

  **Quantidade_Precedentes**   *número, opcional*         Quantos precedentes sustentaram a
                                                          sugestão, quando Origem_Sugestao =
                                                          precedente.

  **Codigo_Decidido**          *código (até 30)*          ---

  **Acao_Usuario**             *enumeração {aceitou,      ---
                               corrigiu, sem_sugestao}*   

  **ID_Motivo_Correcao**       *referência                Só quando Acao_Usuario = corrigiu.
                               (Cad_Classe_Sistema,       Valores iniciais: erro_anterior (o
                               domínio =                  passado estava errado), mudanca_politica
                               motivo_correcao_decisao,   (a política mudou daqui pra frente),
                               opcional)*                 mudanca_legislacao, excecao_operacao,
                                                          outro. Só o que não é erro alimenta o
                                                          aprendizado.

  **Justificativa**            *texto, opcional*          Obrigatória ou não, por parâmetro do
                                                          tratamento.

  **ID_Usuario**               *referência (Cad_Usuario)* ---

  **Data_Hora_Decisao**        *data/hora*                ---
  ---------------------------- -------------------------- ----------------------------------------

Mov_Decisao_Motor_Contexto

Nova, na Fase 0. Uma linha por característica da operação no momento da
decisão: UF de origem e de destino (a de destino é a do local da
operação), município do local, NCM, CFOP, indicador da IE do
destinatário, consumidor final, finalidade, origem da mercadoria --- e
os parâmetros do perfil fiscal vigentes. Usa o mesmo vocabulário dos
critérios das regras, então uma regra nova nasce direto do padrão.

*Vigência: não --- histórico imutável.*

  ----------------------- ----------------------- ---------------------------------------------
  **Campo**               **Tipo lógico**         **Descrição / regra**

  **ID_Decisao**          *referência             ---
                          (Mov_Decisao_Motor) --- 
                          chave primária          
                          (composta)*             

  **ID_Campo_Criterio**   *referência             O mesmo domínio de
                          (Cad_Classe_Sistema,    Cad_Motor_Regra_Criterio.ID_Campo_Criterio.
                          domínio =               
                          campo_criterio_regra)   
                          --- chave primária      
                          (composta)*             

  **Valor**               *código (até 30)*       ---
  ----------------------- ----------------------- ---------------------------------------------

Mov_Decisao_Motor_Precedente

Nova, na Fase 0. O agregado guardado, para a sugestão não varrer a
trilha: quantas vezes cada tratamento foi decidido em cada contexto.
Atualizado a cada decisão e recalculável a partir da trilha, pelo
critério de otimização das consultas.

*Vigência: não --- agregado recalculável.*

  ------------------------- ------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**           **Descrição / regra**

  **ID_Precedente**         *identificador*           Único por (ID_Filial,
                                                      ID_Tipo_Tratamento, Chave_Contexto,
                                                      Codigo_Decidido).

  **ID_Filial**             *referência (Cad_Filial)* ---

  **ID_Area_Negocio**       *referência               ---
                            (Cad_Classe_Sistema,      
                            domínio =                 
                            area_negocio_regra)*      

  **ID_Tipo_Tratamento**    *referência               ---
                            (Cad_Classe_Sistema,      
                            domínio =                 
                            tipo_tratamento_motor)*   

  **Chave_Contexto**        *código (64)*             Chave técnica derivada: resumo (SHA-256)
                                                      das linhas de contexto em ordem fixa. É
                                                      o único campo do dicionário que resume
                                                      vários valores, e existe só para o
                                                      índice --- a fonte de verdade é
                                                      Mov_Decisao_Motor_Contexto.

  **Codigo_Decidido**       *código (até 30)*         ---

  **Quantidade_Decisoes**   *número*                  Só decisões que não foram correção de
                                                      erro.

  **Data_Ultima_Decisao**   *data*                    ---
  ------------------------- ------------------------- ----------------------------------------

9.4. Aprendizado com aprovação

Quando o mesmo tratamento se repete no mesmo contexto, o sistema propõe
uma regra. A proposta nunca vira regra sozinha: uma pessoa com a
permissão de aprovar sugestões de regra a aprova ou rejeita, e a
aprovação gera a regra no Motor. O mínimo de decisões e o percentual de
concordância são parâmetros, por área e por tipo de tratamento.

Mov_Motor_Regra_Sugestao

Nova, na Fase 0. Uma regra proposta a partir da trilha.

*Vigência: não --- registra um evento.*

  ------------------------------------- ------------------------- ----------------------------------------
  **Campo**                             **Tipo lógico**           **Descrição / regra**

  **ID_Sugestao**                       *identificador*           ---

  **ID_Area_Negocio**                   *referência               ---
                                        (Cad_Classe_Sistema,      
                                        domínio =                 
                                        area_negocio_regra)*      

  **ID_Tipo_Tratamento**                *referência               ---
                                        (Cad_Classe_Sistema,      
                                        domínio =                 
                                        tipo_tratamento_motor)*   

  **Codigo_Proposto**                   *código (até 30)*         ---

  **Quantidade_Decisoes_Base**          *número*                  Quantas decisões sustentam.

  **Quantidade_Decisoes_Divergentes**   *número*                  Quantas, no mesmo contexto, decidiram
                                                                  outro tratamento.

  **Data_Inicio_Base**                  *data*                    Janela analisada.

  **Data_Fim_Base**                     *data*                    ---

  **Status**                            *enumeração {pendente,    ---
                                        aprovada, rejeitada}*     

  **ID_Usuario_Decisor**                *referência (Cad_Usuario, ---
                                        opcional)*                

  **Data_Hora_Decisao**                 *data/hora, opcional*     ---

  **Motivo_Rejeicao**                   *texto, opcional*         ---

  **ID_Regra_Gerada**                   *referência               Preenchida quando aprovada.
                                        (Cad_Motor_Regra,         
                                        opcional)*                

  **Data_Hora_Geracao**                 *data/hora*               ---
  ------------------------------------- ------------------------- ----------------------------------------

Mov_Motor_Regra_Sugestao_Criterio

Nova, na Fase 0. Os critérios da regra proposta.

*Vigência: não.*

  ----------------------- ---------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**              **Descrição / regra**

  **ID_Sugestao**         *referência                  ---
                          (Mov_Motor_Regra_Sugestao)   
                          --- chave primária           
                          (composta)*                  

  **ID_Campo_Criterio**   *referência                  ---
                          (Cad_Classe_Sistema, domínio 
                          = campo_criterio_regra) ---  
                          chave primária (composta)*   

  **Valor**               *código (até 30)*            ---
  ----------------------- ---------------------------- ----------------------------------------

Cad_Motor_Aprendizado_Parametro

Nova, na Fase 0. Quando o sistema deve propor uma regra.

*Vigência: sim.*

  ------------------------------------ ------------------------ ----------------------------------------
  **Campo**                            **Tipo lógico**          **Descrição / regra**

  **ID_Parametro_Aprendizado**         *identificador*          ---

  **ID_Area_Negocio**                  *referência              ---
                                       (Cad_Classe_Sistema,     
                                       domínio =                
                                       area_negocio_regra)*     

  **ID_Tipo_Tratamento**               *referência              Vazio = vale para toda a área.
                                       (Cad_Classe_Sistema,     
                                       domínio =                
                                       tipo_tratamento_motor,   
                                       opcional)*               

  **Minimo_Decisoes**                  *número*                 ---

  **Percentual_Minimo_Concordancia**   *número*                 ---

  **Meses_Janela**                     *número*                 ---

  **Vigencia_Inicio**                  *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                   Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*        Por que esta versão foi criada.
  ------------------------------------ ------------------------ ----------------------------------------

9.5. Ajustes no Motor existente

-   Cad_Motor_Regra_Criterio.Campo, hoje uma lista fixa, passa a
    ID_Campo_Criterio: domínio aberto (campo_criterio_regra), com os
    valores atuais e os novos campos fiscais --- UF de origem e de
    destino (a de destino é a do local da operação, e não a do cadastro
    do comprador), município do local da operação e regra do local
    aplicada, regime do emitente e do destinatário, tipo de operação,
    consumidor final, origem da mercadoria, CEST, incidência de
    PIS/COFINS, excesso de sublimite, regime de apuração do ICMS, UF do
    estabelecimento, destinação e habilitação em regime especial (REIDI,
    REPES).

-   Mov_Motor_Regra_Aplicacao_Log continua e ganha ID_Decisao
    (referência, Mov_Decisao_Motor, opcional). Transacao_Tipo, hoje
    texto livre, passa a ID_Tipo_Transacao (domínio
    tipo_transacao_motor).

-   Retenção: a trilha e os precedentes ficam pelo menos 5 anos, pelo
    prazo de decadência, e nunca são apagados; partição por ano é
    permitida.

10\. Cargas e Manutenção das Tabelas Oficiais

Confirmado por Alberto: as tabelas oficiais (NCM, CEST, natureza da
receita, cBenef, cTribNac, natureza do rendimento, CST, cClassTrib,
CFOP, tabela dinâmica do LALUR e as demais) têm carga inicial, o usuário
pode fazer a manutenção, e o sistema pode buscar automaticamente na base
do órgão para atualizar. A revisão 42 criou uma carga só para a
classificação de mercadorias (Mov_Classificacao_Mercadoria_Carga); como
o mesmo mecanismo serve a todas as tabelas, ela é generalizada aqui e
passa a ser substituída por Mov_Carga_Tabela_Oficial.
Cad_Classificacao_Mercadoria_Sucessao.ID_Carga passa a apontar para ela.

-   A busca automática segue a arquitetura de plugin do sistema: a fonte
    de cada tabela é um plugin, e pode mudar sem mudar a estrutura.

-   A atualização automática nunca sobrescreve em silêncio uma edição do
    usuário: quando o registro oficial diverge do que o usuário editou,
    a carga fica com pendência e o usuário decide.

-   Toda edição feita pelo usuário numa tabela oficial é uma nova versão
    do registro, com Motivo_Vigencia, e é registrada como carga do tipo
    edição manual.

Cad_Tabela_Oficial

Nova, na Fase 0. O catálogo das tabelas oficiais mantidas por carga, com
a forma de atualização de cada uma.

*Vigência: não --- configuração.*

  ----------------------- ----------------- ----------------------------------------
  **Campo**               **Tipo lógico**   **Descrição / regra**

  **ID_Tabela_Oficial**   *identificador*   ---

  **Codigo**              *código (até 40)  Ex.: ncm, cest,
                          --- identidade*   natureza_receita_pis_cofins,
                                            cbenef_icms, ctribnac,
                                            natureza_rendimento_reinf, cst,
                                            cclasstrib, cfop, lalur_tabela_dinamica.

  **Nome**                *texto*           ---

  **Orgao_Responsavel**   *texto*           Ex.: Receita Federal, Confaz, Comitê
                                            Gestor, Sefaz da UF.

  **Forma_Atualizacao**   *enumeração       ---
                          {automatica,      
                          manual, ambas}*   

  **Periodicidade**       *enumeração       Com que frequência a busca automática
                          {diaria, semanal, consulta a fonte.
                          mensal, anual,    
                          por_ato}*         

  **Fonte_Oficial**       *texto, opcional* Onde a tabela é publicada.

  **Ativa**               *booleano*        ---
  ----------------------- ----------------- ----------------------------------------

Mov_Carga_Tabela_Oficial

Nova, na Fase 0 --- substitui Mov_Classificacao_Mercadoria_Carga
(revisão 42). Cada carga de uma tabela oficial, automática ou manual.

*Vigência: não --- registra um evento.*

  ------------------------------ ------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                 **Descrição / regra**

  **ID_Carga**                   *identificador*                 ---

  **ID_Tabela_Oficial**          *referência                     ---
                                 (Cad_Tabela_Oficial)*           

  **ID_Nomenclatura**            *referência                     Só nas cargas da classificação de
                                 (Cad_Nomenclatura_Mercadoria,   mercadorias.
                                 opcional)*                      

  **Origem_Carga**               *enumeração {automatica,        ---
                                 arquivo_manual, edicao_manual}* 

  **Data_Hora_Carga**            *data/hora*                     ---

  **ID_Usuario**                 *referência (Cad_Usuario)*      Na carga automática, o usuário de
                                                                 serviço do plugin.

  **Ato_Legal**                  *texto, opcional*               O ato do cabeçalho da tabela oficial.

  **Data_Atualizacao_Oficial**   *data, opcional*                A data da última atualização informada
                                                                 pela fonte.

  **ID_Documento**               *referência (Cad_Documento,     O arquivo baixado, guardado no GED.
                                 opcional)*                      

  **Quantidade_Incluidos**       *número*                        ---

  **Quantidade_Alterados**       *número*                        ---

  **Quantidade_Encerrados**      *número*                        ---

  **Status**                     *enumeração {processada,        com_pendencia: há desmembramento ou
                                 com_pendencia, rejeitada}*      divergência de edição do usuário à
                                                                 espera de decisão.
  ------------------------------ ------------------------------- ----------------------------------------

11\. Documentos Afetados

  -------------------------- ------------------------------------------ -------------
  **Documento**              **O que muda**                             **Efeito**

  **Fase 0 --- Dicionário de Cad_Produto_Servico_Dados_Produto e        *Revisão 43*
  Dados**                    \_Dados_Servico;                           
                             Cad_Produto_Servico_Conversao_Unidade;     
                             Cad_Cest e Cad_Cest_Classificacao;         
                             cTribNac (a correlação com NBS e           
                             cClassTrib fica em Contabilidade & Fiscal, 
                             porque a Fase 0 não aponta para a Fase 2); 
                             Cad_Habilitacao_Regime_Especial            
                             (Cad_Destinacao não muda);                 
                             Cad_Local_Operacao e campos de estado e    
                             município em Cad_Aliquota;                 
                             Cad_Tabela_Oficial e                       
                             Mov_Carga_Tabela_Oficial (em lugar de      
                             Mov_Classificacao_Mercadoria_Carga); Motor 
                             de Regras: trilha, contexto, precedente,   
                             sugestão, parâmetro e ajustes; domínios    
                             novos                                      

  **Compras**                Cabeçalho e item da nota de entrada (seção *Nova
                             3); local da operação no item do pedido e  revisão*
                             da nota (seção 3.1); habilitação nas       
                             linhas de destinação do pedido e da nota   
                             sem pedido (seção 4.1); empreendimento no  
                             item do pedido e da nota (seção 6.3)       

  **CRM & Vendas**           Cabeçalho e item da nota de saída (seção   *Nova
                             3); habilitação no item do pedido de venda revisão*
                             e da nota de saída (seção 4.1); local da   
                             operação no item do pedido e da nota       
                             (seção 3.1); empreendimento no item da     
                             nota de saída (seção 6.3)                  

  **Contabilidade & Fiscal** Perfil fiscal (5 tabelas: empresa, empresa *Nova
                             por UF, estabelecimento, regimes de ICMS e revisão*
                             benefícios); Cad_Cst; DIFAL e FCP; códigos 
                             complementares; cBenef; EFD-Contribuições; 
                             IRPJ/CSLL; regimes especiais e regime      
                             geral de bens imóveis (seções 6.1 a 6.3:   
                             Cad_Empreendimento_Imobiliario,            
                             Cad_Regra_Imobiliaria e \_Composicao,      
                             Mov_Apuracao_Imobiliaria e \_Item,         
                             Cad_Locacao_Opcao e \_Imovel,              
                             Mov_Alocacao_Custo_Indireto_Imobiliario,   
                             Cad_Imovel e \_Sucessao,                   
                             Cad_Imovel_Redutor_Ajuste,                 
                             Mov_Imovel_Redutor_Componente,             
                             Cad_Redutor_Social_Imobiliario,            
                             Cad_Regime_Geral_Imobiliario,              
                             Mov_Operacao_Imobiliaria e \_Pagamento,    
                             Mov_Permuta_Imovel,                        
                             Cad_Empreendimento_Parceiro,               
                             Cad_Deducao_Imobiliaria_Fator,             
                             Mov_Empreendimento_Deducao e \_Uso, e      
                             campos novos de empreendimento e de        
                             Origem_Tipo em Mov_Apuracao_Tributo_Item e 
                             Mov_Credito_Fiscal), acréscimo da LC 224   
                             com a proporção do limite por              
                             periodicidade                              
                             (Cad_Presuncao_Acrescimo_Periodo) e LALUR; 
                             natureza do rendimento;                    
                             Mov_Titulo_Retencao                        

  **Fase 0 ---               ECD e ECF (seção 7)                        *Revisão 43*
  Cad_Conta_Contabil,                                                   
  Cad_Empresa_Responsavel,                                              
  Cad_Empresa_Socio**                                                   

  **Demais módulos**         ---                                        *Sem
                                                                        alteração*

  **Modelo                   Novas entidades e campos                   *Regerado*
  entidade-relacional (14                                               
  documentos)**                                                         
  -------------------------- ------------------------------------------ -------------

12\. Pontos em Aberto Depois da Consolidação

-   Proporção do limite de R\$ 5 milhões: os valores iniciais foram
    aprovados por Alberto, divididos por meses. Não conferi essa divisão
    no texto da LC 224; como a proporção é dado cadastrado, uma correção
    depois não muda o dicionário. Continua havendo liminar suspendendo a
    cobrança em alguns casos.

-   REIDI e REPES, textos legais: li a Lei 11.488/2007 (arts. 1º a 5º),
    o Decreto 6.144/2007, a Lei 11.196/2005, o Decreto 5.712/2006 e a
    Lei 15.504/2026, todos no Planalto. A Lei 15.504 confirma os 50% do
    REPES, e assim a divergência com o decreto antigo fica resolvida. O
    REDATA, criado pela mesma lei, ficou fora do desenho, porque Alberto
    decidiu que, como os benefícios expiram em 31/12/2026, pode ser
    desconsiderado.

-   RET da incorporação imobiliária e regimes de imóveis: Alberto
    confirmou que as seções 6.1 a 6.3 ficam no Bloco 2. Li o texto da
    Instrução Normativa RFB 2.179/2024 e o da LC 214/2025 com as
    alterações da LC 227/2026, que ele colou (arts. 251 a 270, 485 a
    488, 510, 542 e 544). O art. 544, III, confirma que os arts. 509 a
    515 e 542 valem desde 1º de janeiro de 2027. A carga inicial dos
    percentuais e dos códigos de DARF confere com o texto vigente. Não
    modelei as hipóteses de exclusão da opção e os requisitos do art. 38
    da instrução normativa além da data de fim do regime.

-   Divisão do 1,92% e do 0,47% entre IRPJ e CSLL: o art. 510 unifica os
    dois percentuais na redação da Lei 10.931, art. 8º, e eu não li a
    divisão entre eles. A composição guarda uma linha para cada tributo,
    então a carga inicial é dado, e não estrutura; falta confirmar a
    divisão e o momento em que ela passa a valer.

-   Primeira competência com a nova composição: minha leitura é que a
    receita de janeiro de 2027, paga em fevereiro de 2027, é a primeira
    com IBS e CBS no lugar de PIS e COFINS. Não encontrei no texto uma
    regra de transição por competência. O tratamento em 2026 da opção do
    art. 485 (alíquotas de teste, art. 348, § 1º) e o art. 408, § 2º,
    também ficam para confirmar; como a composição tem vigência própria,
    o que for definido entra como linha nova.

-   Opção do art. 485 e do art. 486: o texto não diz como a opção é
    feita (forma, prazo, se é irretratável) e o desenho assume que segue
    a opção pelo RET (irretratável), com a data em Data_Opcao_Ibs_Cbs. O
    veículo do pagamento da parcela de IBS e CBS (não é DARF) também
    depende do regulamento e do Comitê Gestor; até lá,
    Codigo_Receita_Darf fica vazio nessa parcela.

-   Tamanhos e leiautes: o código da obra e o CIB (Codigo_Obra_Cadastro
    e Codigo_Cib estão com 30 posições, provisório), e o grupo de local
    na NF-e e na NFS-e, dependem dos leiautes oficiais.

-   Regime geral de imóveis, pontos que a lei deixa ao regulamento: o
    que são imóveis distintos (art. 251, § 6º), o conceito de imóvel
    novo (art. 259, § 1º, III), a forma de uso do redutor de ajuste
    (art. 257, § 8º) e o valor de referência do imóvel (art. 256). Não
    modelei os limites de pessoa física do art. 251, e a multa em UPF só
    entra se o sistema calcular penalidades. O Simples Nacional não foi
    tratado nesta seção.

-   Local da operação, leiautes: o código da obra e o CIB são
    obrigatórios quando o local é obra, e falta só conferir nos leiautes
    oficiais da NFS-e e da NF-e o tamanho de cada campo e o grupo do
    local de entrega. O texto da LC 214/2025 que Alberto colou traz os
    incisos IV e VI a IX do art. 11 (transporte, telefonia, exploração
    de vias e outros) e o parágrafo sobre imóvel em mais de um
    município, que ainda não conferi contra o critério do local; o
    critério é domínio aberto, então o que faltar entra sem mudar a
    estrutura.

## Documento 19: Histórico de decisões — Validação Geral, Bloco 2 (fiscal)

*Origem: documento 19 (`19-Historico-Decisoes-Validacao-Bloco2`).*

Consolidado em 29/09/2026, depois do comando "consolidar" de Alberto. Revisões: Fase 0 → 43 (44 depois dos ajustes de 30/09/2026); Compras → 17; CRM & Vendas → 12; Contabilidade & Fiscal → 15 (16 depois dos ajustes de 30/09/2026). Os demais módulos não mudaram. O desenho completo, com o texto das leis lidas, está em `documentos/18-Validacao-Bloco2-Desenho.md`.

#### Requisito que orientou o bloco

No módulo fiscal o sistema deixa rastro do que foi decidido em cada operação, para poder sugerir tratamentos fiscais com base nos parâmetros da empresa. O rastro vive no Motor de Regras (Fase 0) e vale para todas as áreas. Uma regra aprendida só entra em vigor com a aprovação de uma pessoa autorizada.

#### Decisões de Alberto, na ordem em que aconteceram

- Parâmetros fiscais ficam na pessoa jurídica (CNPJ raiz); PIS/COFINS, e no futuro IBS e CBS, admitem diferença por estado; IRPJ e CSLL são pelo CNPJ raiz; ICMS, IPI e excesso de sublimite são do estabelecimento.
- Acréscimo da LC 224/2025 só sobre o que excede R$ 5 milhões, e o limite pode ser revisto ano a ano (linha com vigência). A proporção do limite por periodicidade é cadastro (Cad_Presuncao_Acrescimo_Periodo): mensal 1/12, bimestral 2/12, trimestral 25%, semestral 50%, anual 100%.
- REIDI e REPES seguem a destinação do produto ou serviço, decidida na linha do pedido, e não o participante. O usuário escolhe a habilitação na linha, entre as vigentes do comprador. Nas vendas, o cliente informa a habilitação. O REDATA ficou fora (benefícios expiram em 31/12/2026).
- Código de Tributação Nacional (cTribNac) com 12 caracteres previstos.
- Local da operação para IBS e CBS: o pedido pergunta, por linha, se o local é o do contratante; se não for, exige o local de destino. Se o local é uma obra, o código da obra e o CIB são obrigatórios. O contratante da compra é o CNPJ do pedido (matriz ou filial). Cad_Aliquota ganhou estado e município.
- Cargas das tabelas oficiais: carga inicial, manutenção pelo usuário e atualização automática pela base oficial; quando a carga automática diverge de uma edição do usuário, fica pendência e nada é sobrescrito.
- O sistema pode ser vendido para incorporadora, então o RET da incorporação imobiliária entra no produto, ativo só para a empresa que tiver empreendimento. O limite de valor da unidade do Minha Casa, Minha Vida é parâmetro com vigência.
- RET na reforma tributária (LC 214 com as alterações da LC 227/2026): a regra fica fixada por empreendimento na data da opção; a composição do percentual tem vigência própria por competência; CBS e IBS entram como impostos, com o percentual conjunto repartido pelas alíquotas de referência; os efeitos do art. 485, §§ 2º a 6º, são indicadores da regra.
- Entram também no Bloco 2 os arts. 486 e 487 (3,65% definitivo) e o regime geral de bens imóveis (arts. 251 a 270 e 488).

#### O que entrou em cada módulo

- **Fase 0 (revisão 43):** atributos fiscais do produto e Cad_Produto_Servico_Conversao_Unidade; Cad_Cest e Cad_Cest_Classificacao; Cad_Servico_Tributacao_Nacional; Cad_Local_Operacao; Cad_Habilitacao_Regime_Especial; campos de estado, município e alíquota de referência em Cad_Aliquota; ECD e ECF (natureza da conta, signatários, quadro societário); trilha de decisões (Mov_Decisao_Motor, _Contexto, _Precedente), sugestão e aprendizado (Mov_Motor_Regra_Sugestao e _Criterio, Cad_Motor_Aprendizado_Parametro); Cad_Tabela_Oficial e Mov_Carga_Tabela_Oficial, que substituem Mov_Classificacao_Mercadoria_Carga; 39 domínios novos em Cad_Classe_Sistema.
- **Compras (17) e CRM & Vendas (12):** campos fiscais do cabeçalho e do item das notas; local da operação por linha do pedido e da nota; habilitação nas linhas de destinação e nos itens de venda; empreendimento no item.
- **Contabilidade & Fiscal (15):** perfil fiscal (5 tabelas); CST com direção de uso e CSOSN; DIFAL e FCP como tributos; cBenef; EFD-Contribuições; correlação do cTribNac; IRPJ e CSLL; LALUR; regimes especiais e regime geral de bens imóveis (seção 20 do documento); natureza do rendimento e campos da Reinf em Mov_Titulo_Retencao.

#### Ajustes feitos na consolidação, além do desenho aprovado

- A correlação do cTribNac com NBS e cClassTrib ficou em Contabilidade & Fiscal, e não na Fase 0, porque a Fase 0 não aponta para a Fase 2.
- Pela regra de identidade + versão para cadastros mestres referenciados, ganharam ID de versão: Cad_Habilitacao_Regime_Especial, Cad_Regime_Geral_Imobiliario, Cad_Lalur_Tabela_Dinamica e Cad_Lalur_Conta_Parte_B (Cad_Cest, Cad_Servico_Tributacao_Nacional, Cad_Beneficio_Fiscal_Icms, Cad_Natureza_Receita_Pis_Cofins e Cad_Natureza_Rendimento já tinham).
- Cad_Conta_Contabil.Natureza mantém receita, despesa e custo (o desenho falava em "resultado"), todos mapeados para o COD_NAT 04 do registro I050; compensacao (05) e outras (09) foram acrescentadas.
- Cad_Motor_Regra_Criterio.Campo virou ID_Campo_Criterio (domínio aberto) e Mov_Motor_Regra_Aplicacao_Log.Transacao_Tipo virou ID_Tipo_Transacao.

#### Resultado da auditoria

402 entidades (eram 345), 981 chaves estrangeiras diretas, 14 referências genéricas, 0 chaves estrangeiras sem alvo, 0 nomes duplicados, 0 entidades sem chave primária, 0 campos compostos, 0 entidades com vigência sem o trio de campos. Modelo entidade-relacional regerado (39 diagramas de módulo mais o índice).

#### Pontos em aberto respondidos por Alberto (30/09/2026)

Consolidados em Fase 0 → 44 e Contabilidade & Fiscal → 16; a auditoria seguiu limpa, com 402 entidades e 983 chaves estrangeiras diretas (duas a mais: ID_Forma_Opcao e ID_Meio_Recolhimento).

- Divisão do 1,92% e do 0,47% entre IRPJ e CSLL: parâmetro, porque pode mudar. A estrutura já era dado com vigência (Cad_Regra_Imobiliaria_Composicao); a carga inicial reproduz a divisão anterior (1,26 e 0,66; 0,31 e 0,16, cujas somas dão exatamente 1,92 e 0,47), marcada como provisória.
- Primeira competência da nova composição do RET: em princípio janeiro de 2027, pago em fevereiro, sem definição clara; é a vigência das linhas de composição, editável.
- Forma, prazo e irretratabilidade da opção dos arts. 485 e 486: parâmetros da regra (Opcao_Irretratavel, ID_Forma_Opcao, Data_Inicio_Opcao e Data_Limite_Opcao); Numero_Ade_Opcao e Data_Ade_Opcao viraram Numero_Ato_Opcao e Data_Ato_Opcao; Data_Retratacao_Opcao no empreendimento e na locação optante.
- Pagamento do IBS e da CBS: guia gerada no site do governo. Mov_Apuracao_Imobiliaria ganhou ID_Meio_Recolhimento (novo domínio meio_recolhimento_tributo), Numero_Guia e Data_Emissao_Guia.
- Código da obra, CIB e grupo de local: 30 caracteres, definitivo.
- O que a lei deixa ao regulamento no regime geral de bens imóveis: indefinido; segue em aberto e nada pode ser modelado antes.

#### Pontos ainda em aberto

O que o regulamento definir no regime geral de bens imóveis; limites de pessoa física do art. 251 e Simples Nacional, não modelados.

#### Próximo passo

Bloco 3 (folha e jurídico), com desenho próprio para aprovação antes de consolidar.
