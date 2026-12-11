# Registro de revisões e validações (R1), volume 5 de 5: documentos 25, 27, 28, 30

*Mlegate · ERP · 07/12/2026 · versão 2*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 5 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 5 de 5** do **R1**, com os documentos 25, 27, 28, 30. O índice abaixo lista só os relatórios **deste** volume. Os volumes anteriores trazem o resumo e o «Como usar».*

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| A. Validação dos blocos 1 a 5 | 25 | Validação do bloco 5: desenho | 125 |
| A. Validação dos blocos 1 a 5 | 27 | Histórico de decisões --- Validação Geral, Bloco 5 (MIT, DCTFWeb e recolhimento dos tributos federais) | 7 |
| A. Validação dos blocos 1 a 5 | 28 | Validação dos ajustes da folha: desenho | 33 |
| A. Validação dos blocos 1 a 5 | 30 | Revisão Final Cruzada do Dicionário — Documento 30 | 14 |

# 3. Os relatórios (continuação)

## Documento 25: Validação do bloco 5: desenho

*Origem: documento 25 (`25-Validacao-Bloco5-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 5**

**Desenho do Bloco 5 --- MIT, DCTFWeb e Recolhimento dos Tributos
Federais**

*Calendário de feriados e regras de vencimento, códigos de receita, os
totalizadores do eSocial que alimentam a DCTFWeb, o arquivo JSON do MIT,
o retorno da DCTFWeb com DARF e vinculações, a provisão da folha e o
título a pagar, o ajuste de DARF pago (SISTAD) e a compensação
(PER/DCOMP).*

Proposta para aprovação. Nada foi alterado nos documentos do dicionário;
a consolidação só acontece depois do comando "consolidar".

Mlegate

Alberto Beyeler

Outubro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
"Atualizar campo").*

1\. Escopo e Decisões Aplicadas

Este bloco fecha o que o Bloco 4 deixou para trás: os totais que a
Receita devolve na Reinf (R-9011 e R-9015) e no eSocial (S-5011, S-5012
e S-5501) dizem quanto a DCTFWeb vai cobrar, mas o dicionário ainda não
tinha a declaração, o DARF nem o título a pagar que nasce dele. O bloco
cobre:

-   O MIT (Módulo de Inclusão de Tributos): o arquivo JSON de importação
    que leva à DCTFWeb os tributos que não vêm do eSocial nem da Reinf
    (IRPJ, CSLL, IRRF, IPI, IOF, PIS/Pasep, Cofins, contribuições
    diversas, CPSS e RET/pagamento unificado).
-   A DCTFWeb: o retorno da declaração (XML de saída), com os débitos,
    as quotas, as vinculações (suspensão, compensação, parcelamento,
    deduções) e os DARFs.
-   Os três totalizadores do eSocial que alimentam a DCTFWeb (S-5011,
    S-5012 e S-5501), que ainda não existiam no dicionário.
-   O calendário de feriados, os códigos de receita e as regras de
    vencimento e de prazo de entrega.
-   O recolhimento: a provisão da folha, o título a pagar, o ajuste de
    DARF pago no SISTAD e o registro do PER/DCOMP.

Decisões que orientam o desenho:

-   Base única: as decisões seguem os documentos de Alberto. Onde o
    material oficial pede algo que o dicionário não tinha, a entidade
    nova entra no módulo dono do assunto e as existentes só ganham campo
    quando não há alternativa.
-   Integra Contador (Serpro) fica para depois, por decisão de Alberto.
    O desenho parte do fluxo manual: o ERP gera o JSON do MIT, uma
    pessoa o importa no e-CAC, transmite a DCTFWeb e importa de volta o
    XML de saída. Cada envio e cada retorno registra o canal (manual ou
    API) e uma referência do canal, para que a API entre depois sem
    mudar o dicionário.
-   Folha e recolhimento (decisão de 01/10/2026, a confirmar pelo
    Alberto na aprovação do bloco): a folha lança INSS e IRRF só como
    provisão contábil, sem gerar título. Quando chegam o S-5011 e o
    S-5012, nasce o título no Contas a Pagar e o lançamento contábil
    baixa a provisão contra o a pagar, o mesmo padrão da comissão e do
    royalty (Contas a Pagar/Receber, seção 7). O DARF da DCTFWeb passa a
    se ligar aos títulos que já existem.
-   A DCTFWeb não calcula nada: recebe valores prontos do eSocial, da
    Reinf e do MIT. O ERP controla as três origens e confere cada uma.
-   O MIT não informa forma de quitação. Pagamento, compensação e
    parcelamento são reconhecidos pela Receita automaticamente; o ERP só
    registra o que a Receita devolve no XML.
-   Declaração, MIT, DARF e PER/DCOMP são sempre da matriz (CNPJ raiz).
    O MIT bloqueia o encerramento por filial desde setembro de 2025, e o
    PER/DCOMP exige acesso pela matriz mesmo quando o crédito foi
    apurado por uma filial.

Material usado: Manual da DCTFWeb (janeiro/2025), Perguntas e Respostas
da DCTFWeb (23/09/2025), guia rápido da DCTFWeb, XSD do XML de saída da
DCTFWeb (08/08/2025, mais o da reclamatória trabalhista de 29/03/2023),
Manual do MIT (janeiro/2025), leiaute do JSON do MIT (retificado em
20/02/2025), esquema JSON e exemplos, pacote XSD do eSocial S-1.3 de
26/10/2026 (S-5011, S-5012 e S-5501), Manual do SISTAD v03
(setembro/2024), Orientações do e-CAC e do PER/DCOMP Web (21/07/2026), a
consulta pública de códigos de receita da Receita (SIEF Receitas) e o
catálogo do Integra Contador, só como referência futura.

2\. Como o Desenho Está Organizado

O ciclo do mês, na ordem em que acontece:

1.  A folha fecha e lança o INSS e o IRRF só como provisão contábil, sem
    título. O eSocial processa e devolve o S-5011 (contribuições e
    PIS/Pasep sobre a folha) e o S-5012 (IRRF). Cada um vira um
    Mov_Esocial_Retorno, com uma linha por código de receita; cada linha
    gera o título a pagar e o lançamento que baixa a provisão contra o a
    pagar.
2.  A Reinf fecha as séries R-2000 e R-4000 e devolve o R-9011 e o
    R-9015. Esses retornos já existem no dicionário (Mov_Reinf_Retorno,
    Bloco 4).
3.  O fiscal fecha as apurações de IRPJ, CSLL, PIS, Cofins, IPI, IOF e
    RET. Cada valor a recolher vira um Mov_Mit_Debito, com o código de
    receita resolvido pelo cadastro.
4.  O sistema valida a apuração do MIT, gera o JSON com o nome oficial e
    guarda o arquivo. Uma pessoa o importa no MIT (e-CAC, pela matriz),
    confere e encerra a apuração.
5.  A pessoa transmite a DCTFWeb no e-CAC, com certificado ou
    procuração, até o prazo de entrega.
6.  A pessoa baixa o XML de saída e o importa no ERP. A importação cria
    a declaração, os débitos, as vinculações e os DARFs.
7.  O sistema concilia: cada débito contra a origem (S-5011, S-5012,
    S-5501, R-9011, R-9015, MIT) e o vencimento calculado contra o
    oficial (dtVenc).
8.  A Tesouraria paga o DARF e a baixa fecha os títulos ligados a ele;
    só os débitos que não têm título anterior (MIT e, se for o caso,
    Reinf) geram título a partir do DARF.
9.  Se um DARF pago precisar de ajuste, o SISTAD gera um novo DARF no
    mesmo valor; se houver crédito para usar, o PER/DCOMP registra a
    compensação.

  -------------------------- -------------------------------------------------------------- ----------------------
  **Etapa**                  **Entidades**                                                  **Onde está**

  **Calendário e prazos**    Cad_Feriado, Cad_Regra_Vencimento                              *Seção 3.*

  **Códigos de receita**     Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita                    *Seção 3.*

  **Origem eSocial**         Mov_Esocial_Retorno, \_Cr e \_Base_Pis_Pasep (Folha & RH)      *Seção 4.*

  **Origem Reinf**           Mov_Reinf_Retorno e filhos (já existem)                        *Bloco 4.*

  **MIT**                    Mov_Mit_Apuracao, \_Evento_Especial, \_Debito, \_Suspensao e   *Seção 5.*
                             \_Suspensao_Debito

  **DCTFWeb**                Mov_Dctfweb_Declaracao, \_Origem, \_Debito, \_Debito_Quota,    *Seção 6.*
                             \_Vinculacao, \_Darf e \_Darf_Item

  **Título a pagar e         Mov_Titulo (três valores novos de Origem_Tipo), a reversão da  *Seção 7.*
  provisão**                 provisão da folha e Mov_Retencao_Consolidacao e \_Item

  **Ajuste e compensação**   Mov_Sistad_Ajuste, \_Item, Mov_Perdcomp e \_Debito,            *Seção 8.*
                             Mov_Pagamento_A_Maior
  -------------------------- -------------------------------------------------------------- ----------------------

3\. Fase 0 --- Revisão 47

Quatro cadastros nascem na Fase 0, pelo mesmo motivo que levou o ente
federativo responsável para lá no Bloco 4: mais de um módulo os consome.
O calendário de feriados e as regras de vencimento servem ao Fiscal, à
Folha (vencimento de INSS, FGTS e IRRF) e à Tesouraria; os códigos de
receita servem a todos os módulos que geram guia. Esta posição foi
confirmada em 01/10/2026 (registrado na conversa; o Alberto a confirma
na aprovação do bloco).

3.1. Calendário de feriados

O dicionário não tinha calendário. Qualquer regra de "antecipa" ou
"prorroga" precisa dele. A fonte oficial dos feriados bancários é o
calendário do Banco Central; o dia não útil para fins de pagamento é
sábado, domingo ou feriado bancário. Estado e município entram para os
módulos que dependem do calendário local (Folha e Tesouraria); para
tributo federal vale o calendário nacional (premissa, seção 13).

Cad_Feriado

Nova. Um dia que não é útil para o calendário indicado. Carga anual pelo
mecanismo de Cad_Tabela_Oficial (feriados_bancarios_bcb); feriados
estaduais e municipais são cadastrados à mão. A unicidade é por data,
abrangência, estado e município.

*Vigência: não --- cada linha é um dia; um feriado revogado é excluído da lista.*

  ---------------------- -------------------------------------- ----------------------------------------------
  **Campo**              **Tipo lógico**                        **Descrição / regra**

  **ID_Feriado**         *identificador*                        ---

  **Data**               *data*                                 O dia do feriado.

  **Descricao**          *texto (100)*                          Nome do feriado.

  **Abrangencia**        *enumeração {nacional, estadual,       Nacional vale para todo o país.
                         municipal}*

  **ID_Estado**          *referência (Cad_Estado, opcional)*    Obrigatório quando Abrangencia = estadual.

  **ID_Municipio**       *referência (Cad_Municipio, opcional)* Obrigatório quando Abrangencia = municipal.

  **Feriado_Bancario**   *booleano*                             Verdadeiro quando não há expediente bancário
                                                                no dia. Só os feriados bancários tornam o dia
                                                                não útil para pagamento de tributo.

  **Fonte**              *texto, opcional*                      Calendário do Banco Central, ato legal ou
                                                                lançamento manual.
  ---------------------- -------------------------------------- ----------------------------------------------

3.2. Códigos de receita

Os campos Codigo_Receita já existentes (Mov_Titulo_Retencao e
Cad_Natureza_Rendimento_Codigo_Receita) continuam como texto de 6
posições e passam a ser validados contra estes cadastros. Há duas
camadas, porque as duas fontes oficiais têm formas diferentes: a
consulta pública da Receita (SIEF Receitas) traz só a raiz de 4 dígitos,
com denominação, base legal, criação e extinção, e a tabela do Manual do
MIT traz o código completo de 6 dígitos (raiz mais extensão), com grupo
e periodicidade. A tabela do manual é de janeiro/2025, não tem as
extensões criadas depois (8109-19, 8109-20, 2172-19 e 2172-20, do
Perguntas e Respostas) e é complementada pela carga.

Cad_Codigo_Receita_Raiz

Nova. A raiz de 4 dígitos de um código de receita de DARF. Carga da
consulta pública da Receita (1.128 códigos, dos quais 944 ativos na data
da carga). A criação e a extinção da raiz são o início e o fim da
vigência.

*Vigência: sim.*

  ----------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                           **Tipo lógico**                        **Descrição / regra**

  **ID_Codigo_Receita_Raiz**          *identificador*                        ---

  **ID_Codigo_Receita_Raiz_Versao**   *identificador da versão*              Chave primária da versão (tabela física
                                                                             Cad_Codigo_Receita_Raiz_Versao).
                                                                             ID_Codigo_Receita_Raiz é a identidade, única e
                                                                             referenciada pelas outras tabelas; cada versão
                                                                             guarda a sua janela de vigência --- Fase 0,
                                                                             seção 2.

  **Codigo**                          *código (4) --- identidade*            Texto com zeros à esquerda preservados.

  **Denominacao**                     *texto (250)*                          Denominação oficial. A consulta pública a
                                                                             corta em alguns códigos; a carga guarda o que
                                                                             veio.

  **Base_Legal**                      *texto, opcional*                      Base legal da consulta pública.

  **ID_Imposto**                      *referência (Cad_Imposto, opcional)*   O tributo a que a raiz pertence, quando o
                                                                             catálogo de tributos o tiver.

  **Vigencia_Inicio**                 *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                    *data*                                 Último dia em que esta versão vale
                                                                             (inclusive). Sempre preenchida: 31/12/9999
                                                                             quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**                 *texto, opcional*                      Por que esta versão foi criada.
  ----------------------------------- -------------------------------------- ----------------------------------------------

Cad_Codigo_Receita

Nova. O código de receita completo, de 6 dígitos, como o MIT, a DCTFWeb,
a Reinf e o eSocial o enxergam. Carga da tabela do Manual do MIT (240
códigos, com periodicidade), do Anexo I do Manual da DCTFWeb (origem) e
do Anexo II (suspensão direta), mais as extensões criadas depois de
janeiro/2025.

*Vigência: sim.*

  ------------------------------ -------------------------------------- ----------------------------------------------
  **Campo**                      **Tipo lógico**                        **Descrição / regra**

  **ID_Codigo_Receita**          *identificador*                        ---

  **ID_Codigo_Receita_Versao**   *identificador da versão*              Chave primária da versão (tabela física
                                                                        Cad_Codigo_Receita_Versao). ID_Codigo_Receita
                                                                        é a identidade, única e referenciada pelas
                                                                        outras tabelas; cada versão guarda a sua
                                                                        janela de vigência --- Fase 0, seção 2.

  **ID_Codigo_Receita_Raiz**     *referência (Cad_Codigo_Receita_Raiz)  A raiz do código. Os 4 primeiros dígitos de
                                 --- identidade*                        Codigo.

  **Codigo**                     *código (6) --- identidade*            Raiz mais extensão (por exemplo 022012), zeros
                                                                        à esquerda preservados.

  **Descricao**                  *texto (250)*                          Descrição do código.

  **Grupo_Tributo_Mit**          *enumeração {irpj, csll, irrf, ipi,    O grupo do arquivo JSON do MIT a que o código
                                 iof, pis_pasep, cofins,                pertence. Vazio nos códigos que o MIT não
                                 contribuicoes_diversas, cpss,          aceita (os que vêm do eSocial e da Reinf).
                                 ret_pagamento_unificado}, opcional*

  **Periodicidade**              *enumeração {diaria, semanal,          Periodicidade do débito. Define se PaDebito é
                                 decendial, quinzenal, mensal,          exigido (diária, decendial e quinzenal) e se o
                                 trimestral, anual}, opcional*          ano e o trimestre postergados se aplicam.

  **Origem_Declaracao**          *enumeração {esocial, reinf_cp,        A origem na DCTFWeb (Anexo I do manual). Vazio
                                 reinf_ret, mit, sero}, opcional*       quando o mesmo código aparece em mais de uma
                                                                        origem; nesse caso a validação não usa a
                                                                        origem.

  **Permite_Suspensao_Direta**   *booleano*                             Verdadeiro para os códigos do Anexo II do
                                                                        Manual da DCTFWeb, que aceitam suspensão
                                                                        direta.

  **Fonte**                      *texto*                                De onde a linha veio: tabela do Manual do MIT,
                                                                        Perguntas e Respostas, Anexo I, consulta
                                                                        pública ou lançamento manual.

  **Vigencia_Inicio**            *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*                                 Último dia em que esta versão vale
                                                                        (inclusive). Sempre preenchida: 31/12/9999
                                                                        quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**            *texto, opcional*                      Por que esta versão foi criada.
  ------------------------------ -------------------------------------- ----------------------------------------------

3.3. Regras de vencimento e de prazo de entrega

A DCTFWeb tem duas datas que não se confundem: o prazo de entrega da
declaração (último dia útil do mês seguinte, na categoria Geral) e o
vencimento do DARF (dia 20 do mês seguinte, para a contribuição
previdenciária, e outros dias para os demais tributos). O ERP calcula as
duas como previsão, a partir desta tabela e do calendário. O vencimento
oficial vem no XML de saída (dtVenc do grupo PerfilDarf) e prevalece
sobre a previsão; a diferença vira pendência (seção 9).

Cada regra diz a quem se aplica (origem, periodicidade e, se preciso,
uma raiz de código de receita), a partir de que fim de período conta e
como cai quando o dia não é útil. A regra mais específica vence: raiz de
código antes de origem e periodicidade. A carga inicial é provisória até
o contador validar, pelo mecanismo do Bloco 3 (Situacao_Dado e
ID_Instancia_Aprovacao). Os valores iniciais que já tenho:

  -------------------------------------- ---------------------------------------------------- ----------------------
  **Aplica-se a**                        **Prazo**                                            **Dia não útil**

  **Contribuição previdenciária (eSocial Dia 20 do mês seguinte (confirmado pelo guia rápido) *Antecipa.*
  e Reinf CP, pela DCTFWeb)**

  **IRPJ e CSLL, estimativa mensal**     Último dia útil do mês seguinte                      *Já é dia útil.*

  **IRPJ e CSLL, trimestral**            Último dia útil do mês seguinte ao trimestre; quotas *Já é dia útil.*
                                         nos dois meses seguintes

  **IRPJ e CSLL, ajuste anual (lucro     Último dia útil de março do ano seguinte             *Já é dia útil.*
  real)**

  **PIS/Pasep e Cofins**                 Dia 25 do mês seguinte (financeiras: dia 20, a       *Antecipa.*
                                         confirmar)

  **IPI**                                Dia 25 do mês seguinte (exceções por produto, a      *Antecipa.*
                                         confirmar)

  **FGTS Digital**                       Dia 7 do mês seguinte                                *Antecipa.*

  **DAS (Simples Nacional)**             Dia 20 do mês seguinte                               *Prorroga.*

  **Entrega: DCTFWeb Geral e             Último dia útil do mês seguinte                      *Já é dia útil.*
  Reclamatória**

  **Entrega: DCTFWeb 13º salário**       Dia 20 de dezembro                                   *Conforme a regra.*

  **Entrega: Espetáculo Desportivo e     Segundo dia útil após o evento; último dia útil do   *Já é dia útil.*
  Aferição**                             mês da aferição

  **IRRF (mensal, diário, decendial,     *Sem valor inicial: a tabela completa depende do     *A definir.*
  quinzenal e semanal), IOF, CIDE e      contador.*
  demais**
  -------------------------------------- ---------------------------------------------------- ----------------------

Cad_Regra_Vencimento

Nova. Uma regra de prazo para pagamento de tributo ou entrega de
declaração, por vigência. A data vem da regra, e nunca de uma exceção
escrita no código.

*Vigência: sim.*

  -------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                        **Tipo lógico**                        **Descrição / regra**

  **ID_Regra_Vencimento**          *identificador*                        ---

  **ID_Regra_Vencimento_Versao**   *identificador da versão*              Chave primária da versão (tabela física
                                                                          Cad_Regra_Vencimento_Versao).
                                                                          ID_Regra_Vencimento é a identidade, única e
                                                                          referenciada pelas outras tabelas; cada versão
                                                                          guarda a sua janela de vigência --- Fase 0,
                                                                          seção 2.

  **Finalidade**                   *enumeração {pagamento,                O vencimento do DARF ou o prazo de entrega da
                                   entrega_declaracao}*                   declaração.

  **Origem_Declaracao**            *enumeração {esocial, reinf_cp,        A que fonte a regra se aplica. Vazio vale para
                                   reinf_ret, mit, sero, fgts_digital,    qualquer origem.
                                   das, outra}, opcional*

  **Periodicidade**                *enumeração {diaria, semanal,          Periodicidade do débito. Vazio vale para
                                   decendial, quinzenal, mensal,          qualquer uma.
                                   trimestral, anual}, opcional*

  **ID_Codigo_Receita_Raiz**       *referência (Cad_Codigo_Receita_Raiz,  Regra específica de uma raiz de código de
                                   opcional)*                             receita; vence as de origem e periodicidade.

  **Referencia_Fim**               *enumeração {fim_do_mes,               O ponto a partir do qual o prazo conta.
                                   fim_do_trimestre, fim_do_decendio,
                                   fim_da_quinzena, fim_da_semana,
                                   dia_do_fato, ano_calendario}*

  **Meses_Deslocamento**           *número*                               Quantos meses depois do ponto de referência
                                                                          (por exemplo 1 para o mês seguinte).

  **Tipo_Dia**                     *enumeração {dia_fixo,                 Como o dia é escolhido dentro do mês.
                                   ultimo_dia_util, dias_uteis_apos}*

  **Dia_Fixo**                     *número, opcional*                     O dia do mês quando Tipo_Dia = dia_fixo.

  **Mes_Fixo**                     *número, opcional*                     O mês do ano quando o prazo cai em mês fixo
                                                                          (março no ajuste anual, dezembro no 13º).

  **Dias_Uteis_Apos**              *número, opcional*                     Quando Tipo_Dia = dias_uteis_apos (por exemplo
                                                                          2 no espetáculo desportivo).

  **Dia_Nao_Util**                 *enumeração {antecipa, prorroga}*      Para onde vai a data quando cai em sábado,
                                                                          domingo ou feriado bancário.

  **Fundamento_Legal**             *texto, opcional*                      A norma que fixa o prazo.

  **Situacao_Dado**                *enumeração {provisorio, validado}*    A carga inicial sai provisória até o contador
                                                                          validar (mecanismo do Bloco 3).

  **ID_Instancia_Aprovacao**       *referência (Mov_Aprovacao_Instancia,  A validação do contador, pela área de
                                   opcional)*                             aprovação validacao_dado_legal.

  **Vigencia_Inicio**              *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                                 Último dia em que esta versão vale
                                                                          (inclusive). Sempre preenchida: 31/12/9999
                                                                          quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*                      Por que esta versão foi criada.
  -------------------------------- -------------------------------------- ----------------------------------------------

3.4. Domínios, tabelas oficiais e demais ajustes da Fase 0

  ---------------------------- ------------------------------------------------------------ ------------------------
  **Onde**                     **O que muda**                                               **Observação**

  **Cad_Classe_Sistema**       Domínios novos: categoria_dctfweb (os sete códigos do XSD:   *Quais códigos são quais
                               40, 41, 44, 45, 46, 50 e 51; o manual lista sete categorias  categorias: ver seção
                               --- Geral, Geral PF, 13º salário, 13º salário PF, Espetáculo 13.*
                               Desportivo, Aferição e Reclamatória Trabalhista --- mas não
                               diz qual código é qual); qualificacao_pj_mit (as 12
                               qualificações da pessoa jurídica); motivo_suspensao (os 13
                               motivos que o XML da DCTFWeb aceita: 1, 2, 3, 4, 5, 8, 9,
                               10, 11, 12, 13, 14 e 15; o MIT usa só 10 deles: 1, 2, 4, 5,
                               8, 9, 10, 11, 12 e 13).

  **Cad_Classe_Sistema**       tipo_evento_esocial ganha S-5011, S-5012 e S-5501.           *Domínio que já existe.*

  **Cad_Classe_Sistema**       meio_recolhimento_tributo (domínio que já existe) passa a    *Valor novo.*
                               distinguir o DARF da DCTFWeb do DARF avulso.

  **Mov_Lote_Lancamento**      Origem_Tipo ganha reversao_provisao_encargos_folha e         *Padrão da reversão da
                               estorno_reversao_provisao_encargos_folha, os dois com        comissão.*
                               ID_Origem apontando para Mov_Esocial_Retorno_Cr. Campo novo
                               ID_Lote_Estornado (referência a Mov_Lote_Lancamento,
                               autorreferência, opcional): o lote que o estorno desfaz. O
                               estorno traz sempre a descrição "Reversão de dados
                               contabilizados".

  **Cad_Classe_Sistema**       campo_criterio_regra (domínio que já existe) ganha           *Valor novo.*
                               natureza_titulo_folha, para o Motor de Regras escolher a
                               conta de provisão de INSS e IRRF em vez do contas a pagar.

  **Cad_Obrigacao_Acessoria**  Linha nova: MIT. DCTFWEB e REINF já existem.                 *Cadastro aberto.*

  **Cad_Tabela_Oficial**       Entradas novas: feriados_bancarios_bcb (anual),              *codigo_receita_darf já
                               codigo_receita_mit (tabela do manual, 240 códigos),          foi criada no Bloco 4.*
                               codigo_receita_dctfweb (Anexos I e II).
  ---------------------------- ------------------------------------------------------------ ------------------------

4\. Folha & RH --- Revisão 18: Retornos do eSocial para a DCTFWeb

O eSocial devolve três totalizadores que alimentam a DCTFWeb. O S-5011
traz as contribuições sociais por código de receita, consolidadas e por
estabelecimento, com o valor suspenso, e as bases do PIS/Pasep sobre a
folha. O S-5012 traz o IRRF por código de receita, mensal e diário
(residentes no exterior). O S-5501 traz os tributos de um processo
trabalhista e alimenta a DCTFWeb de Reclamatória Trabalhista. As bases
de remuneração por lotação e categoria do S-5011 ficam só no XML
guardado: a conciliação desta seção compara apenas os valores por código
de receita.

Decisão de 01/10/2026 (P-15): a liquidação da folha não gera mais título
de INSS nem de IRRF retido; lança só a provisão contábil. O S-5011 e o
S-5012 passam a ser o gatilho do título e da baixa da provisão (seção
7). O FGTS Digital, a pensão alimentícia, o consignado e o líquido do
colaborador não mudam.

Mov_Esocial_Retorno

Nova. Um totalizador recebido do eSocial (S-5011, S-5012 ou S-5501).

*Vigência: não.*

  -------------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                              **Tipo lógico**                        **Descrição / regra**

  **ID_Retorno_Esocial**                 *identificador*                        ---

  **ID_Empresa**                         *referência (Cad_Empresa)*             O empregador (matriz).

  **ID_Tipo_Evento**                     *referência (Cad_Classe_Sistema,       S-5011, S-5012 ou S-5501.
                                         domínio = tipo_evento_esocial)*

  **Indicador_Apuracao**                 *enumeração {mensal, anual_13o}*       indApuracao do S-5011, valores 1 e 2 (XSD de
                                                                                26/10/2026): 2 é a apuração anual do 13º
                                                                                salário. O S-5012 e o S-5501 são sempre
                                                                                mensais.

  **Periodo_Apuracao**                   *competência, opcional*                perApur no formato AAAA-MM, quando a apuração
                                                                                é mensal. Vazio no S-5501, que traz o período
                                                                                de referência por linha, e na apuração anual.

  **Ano_Referencia**                     *número, opcional*                     perApur no formato AAAA, quando
                                                                                Indicador_Apuracao = anual_13o. Exatamente um
                                                                                entre Periodo_Apuracao e Ano_Referencia é
                                                                                preenchido, como em Mov_Rh_Folha_Apuracao.

  **ID_Processo_Trabalhista_Apuracao**   *referência                            Só no S-5501: a apuração do processo
                                         (Mov_Rh_Processo_Trabalhista_Apuracao, trabalhista (nrProcTrab) que o originou.
                                         opcional)*

  **Numero_Recibo_Base**                 *texto (60)*                           nrRecArqBase: o recibo do evento de origem,
                                                                                como veio.

  **ID_Evento_Esocial**                  *referência (Mov_Esocial_Evento,       O evento enviado que originou o totalizador,
                                         opcional)*                             achado pelo recibo.

  **Situacao_Vigencia**                  *enumeração {vigente, substituido}*    substituido quando um totalizador posterior da
                                                                                mesma chave (empresa, tipo de evento,
                                                                                indicador de apuração e período) o substitui,
                                                                                depois da reabertura e do novo fechamento da
                                                                                folha (seção 7.6).

  **ID_Retorno_Anterior**                *referência (Mov_Esocial_Retorno,      O totalizador que este substitui.
                                         autorreferência, opcional)*

  **Existencia_Informacao**              *enumeração {ha_valores,               indExistInfo, valores 1 a 3 (S-5011 e S-5012).
                                         movimento_sem_valores, sem_movimento}*

  **Valor_Desconto_Segurado**            *número, opcional*                     vrDescCP do S-5011 (infoCPSeg): o total
                                                                                descontado dos segurados. Base de comparação
                                                                                com o INSS retido que a folha provisionou.

  **Valor_Contribuicao_Segurado**        *número, opcional*                     vrCpSeg do S-5011: a contribuição do segurado
                                                                                calculada pelo eSocial.

  **Valor_Provisao_Folha**               *número, opcional*                     A provisão de INSS (S-5011) ou de IRRF retido
                                                                                (S-5012) que as folhas contabilizadas da
                                                                                competência lançaram, somada na matriz.
                                                                                Calculada na conciliação, e não digitada.

  **Valor_Diferenca_Provisao**           *número, opcional*                     O valor oficial menos Valor_Provisao_Folha,
                                                                                pela base que a P-31 definir. Diferente de
                                                                                zero (acima da tolerância) marca o retorno
                                                                                como divergente.

  **ID_Lote_Diferenca**                  *referência (Mov_Lote_Lancamento,      O lançamento que levou a diferença para a
                                         opcional)*                             conta de diferença (seção 7.2).

  **Origem_Recebimento**                 *enumeração {consulta_webservice,      Como o totalizador chegou ao ERP.
                                         importacao_manual}*

  **Data_Hora_Recebimento**              *data/hora*                            ---

  **Xml_Retorno**                        *texto*                                O totalizador como recebido, com as bases de
                                                                                remuneração por lotação e categoria.

  **Situacao_Conciliacao**               *enumeração {nao_conferido, conferido, Resultado da comparação com o que a folha
                                         divergente}*                           apurou (seção 9).

  **Data_Hora_Conciliacao**              *data/hora, opcional*                  ---
  -------------------------------------- -------------------------------------- ----------------------------------------------

Mov_Esocial_Retorno_Cr

Nova. Um valor por código de receita de um totalizador. O S-5011 e o
S-5501 trazem o nível do contribuinte (infoCRContrib) e, no S-5011, o do
estabelecimento (infoCREstab); o S-5012 traz o IRRF mensal (infoCRMen) e
o diário (infoCRDia).

*Vigência: não.*

  ---------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                    **Tipo lógico**                        **Descrição / regra**

  **ID_Retorno_Cr**            *identificador*                        ---

  **ID_Retorno_Esocial**       *referência (Mov_Esocial_Retorno)*     ---

  **Nivel**                    *enumeração {contribuinte,             infoCRContrib ou infoCREstab.
                               estabelecimento}*

  **ID_Filial**                *referência (Cad_Filial, opcional)*    O estabelecimento (ideEstab) quando Nivel =
                                                                      estabelecimento.

  **Grupo**                    *enumeração                            S-5011: contribuição; S-5012: IRRF; S-5501
                               {contribuicao_previdenciaria, irrf}*   traz os dois (infoCRContrib e infoCRIRRF).

  **Periodicidade**            *enumeração {mensal, diaria}*          Mensal (CRMen) ou diária (CRDia, residente no
                                                                      exterior).

  **Dia_Apuracao**             *número, opcional*                     perApurDia do IRRF diário.

  **Competencia_Referencia**   *competência, opcional*                perRef do S-5501.

  **Codigo_Receita**           *código (6)*                           tpCR, CRMen ou CRDia. Validado contra
                                                                      Cad_Codigo_Receita na data do fato.

  **Valor_Cr**                 *número*                               vrCR, vrCRMen ou vrCRDia: o valor do código de
                                                                      receita.

  **Valor_Cr_Suspenso**        *número, opcional*                     vrCRSusp ou vrSuspCR: a parte com
                                                                      exigibilidade suspensa.

  **ID_Titulo**                *referência (Mov_Titulo, opcional)*    O título a pagar que nasceu desta linha (seção
                                                                      7). Só as linhas de nível contribuinte com
                                                                      valor maior que zero geram título; o nível
                                                                      estabelecimento serve à conciliação.

  **ID_Lote_Reversao**         *referência (Mov_Lote_Lancamento,      O lançamento que baixou a provisão da folha
                               opcional)*                             contra o contas a pagar (Origem_Tipo =
                                                                      reversao_provisao_encargos_folha).

  **ID_Lote_Estorno**          *referência (Mov_Lote_Lancamento,      O lançamento que estornou a reversão quando o
                               opcional)*                             totalizador foi substituído (Origem_Tipo =
                                                                      estorno_reversao_provisao_encargos_folha,
                                                                      seção 7.6).

  **Tratamento_Retificacao**   *enumeração {integral, complementar,   Como a linha foi tratada quando substituiu
                               sem_alteracao, pagamento_a_maior},     outra: integral (estorno e valor correto
                               opcional*                              integral, seção 7.6), complementar (título só
                                                                      pela diferença, título anterior já pago),
                                                                      sem_alteracao (valor igual) ou
                                                                      pagamento_a_maior (valor menor depois do
                                                                      pagamento: registrado em
                                                                      Mov_Pagamento_A_Maior, seção 8.2).
  ---------------------------- -------------------------------------- ----------------------------------------------

Mov_Esocial_Retorno_Base_Pis_Pasep

Nova. A base do PIS/Pasep sobre a folha (basesPisPasep do S-5011),
enviada quando o empregador optou por esse regime (indTribFolhaPisPasep
do S-1000 e do S-5011, em vigor desde janeiro/2025).

*Vigência: não.*

  ------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                 **Tipo lógico**                        **Descrição / regra**

  **ID_Base_Pis_Pasep**     *identificador*                        ---

  **ID_Retorno_Esocial**    *referência (Mov_Esocial_Retorno)*     ---

  **ID_Filial**             *referência (Cad_Filial, opcional)*    O estabelecimento, quando o totalizador a
                                                                   informa por estabelecimento.

  **Valor_Base**            *número*                               vrBcPisPasep.

  **Valor_Base_Suspensa**   *número, opcional*                     vrBcPisPasepSusp.
  ------------------------- -------------------------------------- ----------------------------------------------

5\. Contabilidade & Fiscal --- Revisão 19: o MIT

O MIT reúne os tributos federais não previdenciários que não vêm do
eSocial nem da Reinf. O ERP guarda a apuração do mês em entidades
próprias, valida as regras que o esquema JSON oficial não traz (as
regras condicionais entre qualificação da pessoa jurídica e grupos de
tributo, o balanço de redução, os débitos após evento especial) e gera o
arquivo. O nome do arquivo é a raiz do CNPJ da matriz (8 caracteres,
aceitando o CNPJ alfanumérico), mais "-MIT-" e o período AAAAMM, mais
".json" (exemplo 87654321-MIT-202504.json).

Os valores dos débitos não são digitados: cada Mov_Mit_Debito aponta
para a apuração que o gerou (IRPJ e CSLL, PIS, Cofins, IPI, ou a
apuração imobiliária do RET). Só o que não tem apuração no ERP (IOF,
CIDE, CPSS, contribuições diversas e IRRF que não vem do eSocial nem da
Reinf) é lançado à mão, com justificativa.

Mov_Mit_Apuracao

Nova. A apuração do MIT de uma empresa para um mês. Cada retificação é
uma nova apuração, ligada à anterior.

*Vigência: não.*

  --------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                         **Tipo lógico**                        **Descrição / regra**

  **ID_Apuracao_Mit**               *identificador*                        ---

  **ID_Empresa**                    *referência (Cad_Empresa)*             A matriz. O MIT é sempre da raiz do CNPJ.

  **Competencia**                   *competência*                          MesApuracao e AnoApuracao.

  **Sem_Movimento**                 *booleano*                             SemMovimento. Verdadeiro dispensa débitos.

  **ID_Qualificacao_Pj**            *referência (Cad_Classe_Sistema,       QualificacaoPj, valores 1 a 12. Cópia do
                                    domínio = qualificacao_pj_mit)*        perfil fiscal na época.

  **Tributacao_Lucro**              *enumeração {real_anual,               TributacaoLucro, valores 1 a 7. Obrigatória
                                    real_trimestral, presumido, arbitrado, quando não é sem movimento e a qualificação
                                    imune_irpj, isenta_irpj,               não é 11. Vem de
                                    optante_simples}, opcional*            Cad_Empresa_Perfil_Fiscal.Forma_Apuracao_Irpj.

  **Variacoes_Monetarias**          *enumeração {caixa, competencia,       VariacoesMonetarias, valores 1 a 3.
                                    caixa_oscilacao_cambial}, opcional*    Obrigatória quando não é sem movimento.

  **Regime_Pis_Cofins**             *enumeração {nao_cumulativa,           RegimePisCofins, valores 1 a 4. Obrigatório
                                    cumulativa,                            nas combinações de qualificação e tributação
                                    nao_cumulativa_e_cumulativa,           que o leiaute lista. Vem de
                                    nao_se_aplica}, opcional*              Cad_Empresa_Perfil_Fiscal.Incidencia_Pis_Cofins.

  **Balanco_Lucro_Real**            *booleano, opcional*                   BalancoLucroReal: a empresa levantou balanço
                                                                           ou balancete de suspensão ou redução no mês.
                                                                           Obrigatório no lucro real anual, salvo nas
                                                                           exceções de evento especial do leiaute.

  **ID_Participante_Responsavel**   *referência (Cad_Participante)*        O responsável pelo preenchimento. CPF,
                                                                           telefone e e-mail saem do cadastro do
                                                                           participante; o sistema barra a geração se
                                                                           faltar o CPF.

  **ID_Empresa_Responsavel_Crc**    *referência (Cad_Empresa_Responsavel,  O registro no CRC do responsável (UfRegistro e
                                    opcional)*                             NumRegistro), quando houver.

  **Numero_Retificacao**            *número*                               0 na apuração original; cresce a cada
                                                                           retificação.

  **ID_Apuracao_Anterior**          *referência (Mov_Mit_Apuracao,         A apuração que esta retifica.
                                    autorreferência, opcional)*

  **Resultado_Validacao**           *enumeração {nao_validado, valido,     Resultado do esquema JSON e das regras
                                    invalido}*                             condicionais. Apuração inválida não gera
                                                                           arquivo.

  **Mensagem_Validacao**            *texto, opcional*                      Erros campo a campo, para o usuário corrigir.

  **Status**                        *enumeração {em_preparo,               encerrada_no_ecac: a pessoa confirma que
                                    arquivo_gerado, encerrada_no_ecac,     importou e encerrou a apuração no MIT.
                                    substituida}*                          substituida: uma retificação a substituiu.

  **Nome_Arquivo**                  *texto (40), opcional*                 Raiz do CNPJ, "-MIT-", AAAAMM e ".json".

  **Arquivo_Json**                  *texto, opcional*                      O JSON efetivamente gerado.

  **Hash_Arquivo**                  *código (64), opcional*                Hash do arquivo gerado.

  **Data_Hora_Geracao**             *data/hora, opcional*                  ---

  **Canal_Envio**                   *enumeração {manual,                   Hoje só manual. A API entra depois sem mudar o
                                    api_integra_contador}, opcional*       dicionário.

  **Referencia_Canal**              *texto, opcional*                      Protocolo ou identificador do canal, quando
                                                                           houver.

  **Data_Hora_Encerramento**        *data/hora, opcional*                  ---

  **ID_Declaracao_Dctfweb**         *referência (Mov_Dctfweb_Declaracao,   A declaração que consumiu a apuração,
                                    opcional)*                             preenchida quando o XML de saída é importado.
  --------------------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Evento_Especial

Nova. Um evento especial da apuração (extinção, fusão, cisão ou
incorporação), até cinco por apuração, em ordem cronológica e sem
repetir o dia.

*Vigência: não.*

  --------------------- -------------------------------------- ----------------------------------------------
  **Campo**             **Tipo lógico**                        **Descrição / regra**

  **ID_Evento_Mit**     *identificador*                        ---

  **ID_Apuracao_Mit**   *referência (Mov_Mit_Apuracao)*        ---

  **Numero_Evento**     *número*                               IdEvento: sequencial de 1 a 5.

  **Dia_Evento**        *número*                               DiaEvento.

  **Tipo_Evento**       *enumeração {extincao, fusao,          TipoEvento, valores 1 a 6.
                        cisao_total, cisao_parcial,
                        incorporacao_incorporada,
                        incorporacao_incorporadora}*
  --------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Debito

Nova. Um débito da apuração, por grupo de tributo. Os débitos de depois
de um evento especial (ListaDebitosAposEvento) são marcados no campo
próprio.

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Debito_Mit**               *identificador*                        ---

  **ID_Apuracao_Mit**             *referência (Mov_Mit_Apuracao)*        ---

  **Numero_Debito**               *número*                               IdDebito: sequencial de 1 até a quantidade de
                                                                         débitos da apuração.

  **ID_Evento_Mit**               *referência (Mov_Mit_Evento_Especial,  IdEventoDebito: o evento até cuja data os
                                  opcional)*                             fatos geradores foram considerados.

  **Apos_Evento**                 *booleano*                             Verdadeiro para os débitos de
                                                                         ListaDebitosAposEvento.

  **Grupo_Tributo**               *enumeração {irpj, csll, irrf, ipi,    O objeto do JSON. A ordem de apresentação no
                                  iof, pis_pasep, cofins,                arquivo segue a desta lista.
                                  contribuicoes_diversas, cpss,
                                  ret_pagamento_unificado}*

  **ID_Codigo_Receita**           *referência (Cad_Codigo_Receita)*      CodigoDebito (6 dígitos). O código tem de ser
                                                                         vigente na data do fato e pertencer ao grupo.

  **Numero_Periodo**              *número, opcional*                     PaDebito: dia (1 a 31, diária), decêndio (1 a
                                                                         3) ou quinzena (1 ou 2).

  **Ano_Postergado**              *número, opcional*                     AnoPostergado, obrigatório no IRPJ e na CSLL
                                                                         quando o código termina em 10.

  **Trimestre_Postergado**        *número, opcional*                     TrimPostergado, quando há ano postergado e a
                                                                         periodicidade é trimestral.

  **Ano_Debito**                  *número, opcional*                     AnoDebito: ano do ajuste anual do IRPJ e da
                                                                         CSLL declarado junto com o do ano anterior
                                                                         (apurações de janeiro a março, lucro real
                                                                         anual).

  **Cnpj_Estabelecimento**        *código (6), opcional*                 Seis últimos dígitos do CNPJ do
                                                                         estabelecimento. Obrigatório no IPI e nos
                                                                         códigos da CIDE.

  **Cnpj_Incorporacao**           *código (14), opcional*                Seis últimos dígitos do CNPJ da incorporação,
                                                                         ou o CNPJ completo da SCP, no RET/pagamento
                                                                         unificado.

  **Cnpj_Scp**                    *código (14), opcional*                CNPJ da SCP, nos códigos de SCP do IRPJ, CSLL,
                                                                         PIS/Pasep e Cofins posteriores a 2024.

  **Codigo_Municipio_Ouro**       *código (7), opcional*                 Município de origem do ouro, obrigatório no
                                                                         código 402802 do IOF.

  **Valor_Debito**                *número*                               ValorDebito, com até 2 casas decimais.

  **Origem_Tipo**                 *enumeração {apuracao_irpj_csll,       Referência genérica do fato que gerou o
                                  apuracao_tributo,                      débito.
                                  apuracao_imobiliaria,
                                  lancamento_manual}*

  **ID_Origem**                   *referência genérica*                  Conforme Origem_Tipo:
                                                                         Mov_Apuracao_Irpj_Csll_Item,
                                                                         Mov_Apuracao_Tributo_Item ou
                                                                         Mov_Apuracao_Imobiliaria. Vazio no lançamento
                                                                         manual.

  **Justificativa**               *texto, opcional*                      Obrigatória no lançamento manual.

  **Data_Vencimento_Calculada**   *data*                                 Previsão pela regra de Cad_Regra_Vencimento e
                                                                         pelo calendário.
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Suspensao

Nova. Uma suspensão de exigibilidade informada na apuração. O número do
processo, a data da decisão, a vara e o município da vara saem dos dados
do processo no Jurídico (Cad_Processo, Mov_Processo_Suspensao e
Mov_Processo_Juizo); aqui ficam só as classificações próprias do MIT. A
suspensão só existe em apuração com movimento e sem evento especial.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Suspensao_Mit**        *identificador*                        ---

  **ID_Apuracao_Mit**         *referência (Mov_Mit_Apuracao)*        ---

  **ID_Processo_Suspensao**   *referência (Mov_Processo_Suspensao)*  A decisão no Jurídico (Fase 8, seção 5).

  **Tipo_Suspensao**          *enumeração {administrativa,           TipoSuspensao, valores 1 e 2.
                              judicial}*

  **ID_Motivo_Suspensao**     *referência (Cad_Classe_Sistema,       MotivoSuspensao: só os 10 valores do leiaute
                              domínio = motivo_suspensao, opcional)* do MIT (1, 2, 4, 5, 8, 9, 10, 11, 12 e 13).
                                                                     Obrigatório na suspensão judicial.

  **Com_Deposito**            *booleano, opcional*                   ComDeposito. Obrigatório na suspensão judicial
                                                                     cujo motivo não é o depósito do montante
                                                                     integral (motivo 2).

  **Processo_Terceiro**       *booleano, opcional*                   ProcessoTerceiro: falso quando o contribuinte
                                                                     é o autor. Obrigatório na suspensão judicial.
  --------------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Suspensao_Debito

Nova. O débito objeto de uma suspensão, com o valor suspenso.

*Vigência: não.*

  ------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                 **Tipo lógico**                        **Descrição / regra**

  **ID_Suspensao_Debito**   *identificador*                        ---

  **ID_Suspensao_Mit**      *referência (Mov_Mit_Suspensao)*       ---

  **ID_Debito_Mit**         *referência (Mov_Mit_Debito)*          IdDebitoSuspenso.

  **Valor_Suspenso**        *número*                               ValorSuspenso. Não pode passar do valor do
                                                                   débito.
  ------------------------- -------------------------------------- ----------------------------------------------

6\. Contabilidade & Fiscal --- Revisão 19: a DCTFWeb

O XML de saída da DCTFWeb (esquema de 08/08/2025; o da Reclamatória
Trabalhista é um esquema à parte, de 29/03/2023) é a declaração como a
Receita a recebeu: identificação, dados iniciais, o conjunto de créditos
tributários apurados por código de receita e, para cada um, o que foi
vinculado (exclusão, suspensão, dedução de salário-família e
salário-maternidade, retenção da Lei 9.711, retenção antecipada,
compensação e parcelamento), as quotas e os DARFs. A importação valida o
XML contra o esquema, guarda o arquivo e abre as linhas abaixo.

A categoria da declaração cobre as sete do manual. Para a Reclamatória
Trabalhista, o processo (tipo, número, CCP, decisão, vara e município)
sai de Mov_Rh_Processo_Trabalhista e de Mov_Processo_Juizo. A categoria
Aferição (Sero) é importada, mas o ERP não gera nada dela (seção 12).

Mov_Dctfweb_Declaracao

Nova. Uma declaração DCTFWeb transmitida, como devolvida no XML de
saída. Retificar ou excluir gera nova linha, ligada à anterior.

*Vigência: não.*

  ----------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                     **Tipo lógico**                        **Descrição / regra**

  **ID_Declaracao_Dctfweb**     *identificador*                        ---

  **ID_Empresa**                *referência (Cad_Empresa)*             A matriz (inscContrib).

  **Periodo_Apuracao**          *competência, opcional*                perApuracao nas categorias mensais: no XSD é
                                                                       texto de até 8 posições (PAString8Type); a
                                                                       importação converte para competência. O
                                                                       formato exato depende do primeiro XML real
                                                                       (seção 13).

  **Ano_Referencia**            *número, opcional*                     perApuracao na categoria 13º salário, cujo
                                                                       período é o ano (AAAA, que cabe nas 8
                                                                       posições). Exatamente um entre
                                                                       Periodo_Apuracao e Ano_Referencia é
                                                                       preenchido.

  **ID_Categoria**              *referência (Cad_Classe_Sistema,       categoriaDCTF.
                                domínio = categoria_dctfweb)*

  **Tipo**                      *enumeração {original, retificadora,   Derivado na importação: original quando não há
                                exclusao}*                             recibo anterior e o indicador vem vazio
                                                                       (informação do usuário sobre os XMLs reais);
                                                                       retificadora ou exclusão pelo indicador. A
                                                                       exclusão não se aplica às categorias Geral e
                                                                       13º salário.

  **Indicador_Retificacao**     *número, opcional*                     indRetificacao como veio (valores 1 a 3). No
                                                                       XSD o elemento é obrigatório e só aceita 1, 2
                                                                       ou 3; a importação aceita também vazio e trata
                                                                       como original. Quais valores são retificadora
                                                                       e exclusão fica a confirmar com o primeiro XML
                                                                       de retificação (seção 13).

  **Sem_Movimento**             *booleano*                             indZerada.

  **Numero_Recibo**             *código (19)*                          numeroRecibo.

  **Numero_Recibo_Anterior**    *código (19), opcional*                O recibo da declaração retificada ou excluída
                                                                       (numRecibo).

  **ID_Declaracao_Anterior**    *referência (Mov_Dctfweb_Declaracao,   A declaração que esta retifica ou exclui.
                                autorreferência, opcional)*

  **Data_Hora_Transmissao**     *data/hora*                            dataHoraTransmissao.

  **Indicador_Decadencia**      *booleano, opcional*                   indicadorDecadencia.

  **ID_Certificado**            *referência (Cad_Certificado_Digital,  O certificado que assinou a transmissão
                                opcional)*                             (numeroSerieCertificado e
                                                                       entidadeEmissoraCertificado).

  **ID_Procuracao**             *referência (Cad_Procuracao,           A procuração eletrônica, quando quem
                                opcional)*                             transmitiu foi um procurador.

  **ID_Processo_Trabalhista**   *referência                            Só na Reclamatória Trabalhista.
                                (Mov_Rh_Processo_Trabalhista,
                                opcional)*

  **Data_Prazo_Entrega**        *data*                                 Previsão pela regra de entrega e pelo
                                                                       calendário.

  **Status**                    *enumeração {importada, conciliada,    substituida: uma retificadora a substituiu.
                                com_divergencia, substituida,          excluida: uma exclusão a anulou.
                                excluida}*

  **Canal_Retorno**             *enumeração {manual,                   Hoje só manual.
                                api_integra_contador}*

  **Referencia_Canal**          *texto, opcional*                      Protocolo ou identificador do canal, quando
                                                                       houver.

  **Versao_Esquema**            *código (20)*                          O esquema com que o XML foi validado (por
                                                                       exemplo 20250808).

  **Xml_Retorno**               *texto*                                O XML de saída como importado.

  **Hash_Xml**                  *código (64)*                          ---

  **Data_Hora_Importacao**      *data/hora*                            ---

  **Situacao_Conciliacao**      *enumeração {nao_conferido, conferido, Resultado da conciliação (seção 9).
                                divergente}*

  **Data_Hora_Conciliacao**     *data/hora, opcional*                  ---
  ----------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Origem

Nova. Os retornos e apurações que alimentaram a declaração, por origem
(eSocial, Reinf CP, Reinf RET, MIT e Sero), para a conciliação.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Origem_Dctfweb**       *identificador*                        ---

  **ID_Declaracao_Dctfweb**   *referência (Mov_Dctfweb_Declaracao)*  ---

  **Origem_Declaracao**       *enumeração {esocial, reinf_cp,        A origem do débito ou crédito (seção 8.2 do
                              reinf_ret, mit, sero}*                 manual).

  **Origem_Tipo**             *enumeração {esocial_retorno,          Referência genérica do que alimentou a
                              reinf_retorno, mit_apuracao}*          declaração. O Sero não tem origem no ERP.

  **ID_Origem**               *referência genérica*                  Conforme Origem_Tipo: Mov_Esocial_Retorno,
                                                                     Mov_Reinf_Retorno (R-9011 ou R-9015) ou
                                                                     Mov_Mit_Apuracao.
  --------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Debito

Nova. Um crédito tributário apurado da declaração (A050), por código de
receita e período, com o saldo a pagar e o vencimento.

*Vigência: não.*

  --------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                         **Tipo lógico**                        **Descrição / regra**

  **ID_Debito_Dctfweb**             *identificador*                        ---

  **ID_Declaracao_Dctfweb**         *referência (Mov_Dctfweb_Declaracao)*  ---

  **Origem_Declaracao**             *enumeração {esocial, reinf_cp,        De onde o débito veio.
                                    reinf_ret, mit, sero}*

  **ID_Codigo_Receita**             *referência (Cad_Codigo_Receita)*      codReceita.

  **Codigo_Grupo**                  *código (2), opcional*                 ctCodGrupo; a descrição vem de
                                                                           ctDescricaoTributo e ctDescGrupo, guardadas no
                                                                           XML.

  **Periodo_Apuracao**              *competência, opcional*                paDebito: texto de exatamente 8 posições no
                                                                           XSD; convertido na importação.

  **Ano_Referencia**                *número, opcional*                     O período do débito da categoria 13º salário,
                                                                           que é o ano.

  **Periodicidade**                 *enumeração {diaria, semanal,          Periodicidade do código.
                                    decendial, quinzenal, mensal,
                                    trimestral, anual}*

  **Numero_Periodo**                *número, opcional*                     Dia, decêndio, quinzena ou semana, quando a
                                                                           periodicidade pede.

  **ID_Filial**                     *referência (Cad_Filial, opcional)*    O estabelecimento do débito (ctCnpjDebito).
                                                                           Vazio quando o débito é da matriz ou de outro
                                                                           CNPJ.

  **Numero_Inscricao_Debito**       *código (14), opcional*                ctCnpj ou ctCnpjDebito, como veio.

  **Codigo_Municipio_Debito**       *código (4), opcional*                 codMunicipioDebito como veio: 4 dígitos no XSD
                                                                           (CodMunicipioType), o mesmo tipo do município
                                                                           do endereço do contribuinte (cadMunicipio, que
                                                                           vem com a sigla da UF em cadUf).

  **ID_Municipio_Debito**           *referência (Cad_Municipio, opcional)* O município resolvido a partir do código de 4
                                                                           dígitos. A tabela de que o código vem
                                                                           (Codigo_Siafi de Cad_Municipio, ou o miolo de
                                                                           4 dígitos do Codigo_IBGE, que são os dígitos 3
                                                                           a 6) é calibrada na primeira importação (seção
                                                                           13). Sem resolução, vira pendência e o código
                                                                           bruto é preservado.

  **Cno_Obra**                      *código (até 13), opcional*            cnoObra (CnoType, até 13 posições).

  **Numero_Processo_Trabalhista**   *código (30), opcional*                nrProcTrab, na Reclamatória Trabalhista.

  **Valor_Apurado**                 *número*                               ctValor.

  **Valor_Creditos_Vinculados**     *número*                               vlTotalCred.

  **Saldo_A_Pagar**                 *número*                               saldoaPagar.

  **ID_Regra_Vencimento**           *referência (Cad_Regra_Vencimento,     A regra que calculou a previsão.
                                    opcional)*

  **Data_Vencimento_Calculada**     *data*                                 Previsão pela regra e pelo calendário.

  **Data_Vencimento_Oficial**       *data, opcional*                       dtVenc do PerfilDarf. Prevalece sobre a
                                                                           previsão.

  **Valor_Esperado_Origem**         *número, opcional*                     Soma da origem (S-5011, S-5012, S-5501,
                                                                           R-9011, R-9015 ou MIT) para o mesmo código e
                                                                           período.

  **Situacao_Conciliacao**          *enumeração {nao_conferido, conferido, Valor_Apurado contra Valor_Esperado_Origem e
                                    divergente}*                           vencimento oficial contra o calculado.
  --------------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Debito_Quota

Nova. Uma quota do débito (IRPJ e CSLL trimestrais pagos em até três
quotas).

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Quota**                    *identificador*                        ---

  **ID_Debito_Dctfweb**           *referência (Mov_Dctfweb_Debito)*      ---

  **Numero_Quota**                *número*                               sqQuota.

  **Valor_Quota**                 *número*                               vlQuota.

  **Data_Vencimento_Calculada**   *data*                                 Previsão pela regra (quotas nos meses
                                                                         seguintes ao trimestre).
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Vinculacao

Nova. Um valor vinculado a um débito: o que reduz ou suspende o saldo a
pagar. As nove formas do XML (blocos A100 a A400, com os dados dos
blocos A010 a A040) ficam numa só entidade, com o tipo no campo.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Vinculacao_Dctfweb**   *identificador*                        ---

  **ID_Debito_Dctfweb**       *referência (Mov_Dctfweb_Debito)*      ---

  **Tipo_Vinculacao**         *enumeração {exclusao, suspensao,      Qual bloco do XML a linha representa.
                              deposito_judicial,
                              deducao_salario_familia,
                              deducao_salario_maternidade,
                              retencao_lei_9711,
                              retencao_antecipada, compensacao,
                              parcelamento}*

  **Valor**                   *número*                               vlExcluido, vlSuspenso, vlDeposito,
                                                                     vlCompensado, vlParcVinculado ou o valor da
                                                                     dedução ou retenção.

  **ID_Processo_Suspensao**   *referência (Mov_Processo_Suspensao,   A decisão de suspensão, no Jurídico. A DCTFWeb
                              opcional)*                             exige número do processo, motivo, autor da
                                                                     ação e vara.

  **Tipo_Suspensao**          *enumeração {administrativa,           tpSusp, valores 1 e 2.
                              judicial}, opcional*

  **ID_Motivo_Suspensao**     *referência (Cad_Classe_Sistema,       motivoSusp: no XML da DCTFWeb tem 13 valores
                              domínio = motivo_suspensao, opcional)* (1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14 e
                                                                     15).

  **Autor_Acao**              *enumeração {valor_1, valor_2},        autorAcao, valores 1 e 2: quem é o autor da
                              opcional*                              ação. A correspondência com contribuinte e
                                                                     terceiro depende do primeiro XML real.

  **Indicador_Deposito**      *booleano, opcional*                   indDeposito.

  **ID_Deposito_Movimento**   *referência                            O depósito judicial vinculado (idDeposito e
                              (Mov_Processo_Deposito_Movimento,      seqDeposito).
                              opcional)*

  **Numero_Processo**         *código (até 17), opcional*            numProc (NumProcesso17Type), quando não houver
                                                                     processo no Jurídico.

  **Numero_Documento**        *código (até 24), opcional*            numDoc: o PER/DCOMP da compensação.

  **ID_Perdcomp**             *referência (Mov_Perdcomp, opcional)*  O PER/DCOMP registrado no ERP que originou a
                                                                     compensação.

  **Numero_Parcelamento**     *código (até 17), opcional*            numProc do parcelamento.
  --------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Darf

Nova. Um DARF emitido a partir da declaração (A500). O número é lido do
XML ou informado pelo usuário depois da emissão no e-CAC, pelo mesmo
caminho do Numero_Guia da apuração imobiliária. Um DARF cobre um código
de receita, com multa e juros em códigos próprios.

*Vigência: não.*

  ----------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                     **Tipo lógico**                        **Descrição / regra**

  **ID_Darf_Dctfweb**           *identificador*                        ---

  **ID_Declaracao_Dctfweb**     *referência (Mov_Dctfweb_Declaracao)*  ---

  **Numero_Darf**               *código (até 17)*                      numDarf: texto de até 17 posições no XSD
                                                                       (NumProcesso17Type). A estrutura interna do
                                                                       número não é publicada nos manuais lidos; o
                                                                       ERP não a interpreta.

  **Periodo_Apuracao**          *competência, opcional*                paDarf: texto de até 8 posições no XSD;
                                                                       convertido na importação.

  **Ano_Referencia**            *número, opcional*                     paDarf do DARF da categoria 13º salário, em
                                                                       que o período é o ano.

  **ID_Codigo_Receita**         *referência (Cad_Codigo_Receita)*      codReceita.

  **Referencia**                *texto (até 17), opcional*             referencia do DARF (também NumProcesso17Type).

  **Data_Vencimento**           *data*                                 dtVenc do DARF.

  **Data_Validade**             *data, opcional*                       dtValidDarf.

  **Valor_Principal**           *número*                               vlPrincipal.

  **ID_Codigo_Receita_Multa**   *referência (Cad_Codigo_Receita,       codReceMulta.
                                opcional)*

  **Valor_Multa**               *número, opcional*                     vlMulta.

  **ID_Codigo_Receita_Juros**   *referência (Cad_Codigo_Receita,       codReceJuros.
                                opcional)*

  **Valor_Juros**               *número, opcional*                     vlJuros.

  **Valor_Total**               *número*                               vlTotal: principal, multa e juros.

  **Data_Recolhimento**         *data, opcional*                       dtRecol: a data de recolhimento que a Receita
                                                                       conhece. Conferida com a baixa do título.

  **Situacao**                  *enumeração {emitido, substituido,     substituido: o SISTAD trocou o número do DARF
                                cancelado}*                            (seção 8.1). O pagamento é derivado da baixa
                                                                       do título.

  **ID_Darf_Substituido**       *referência (Mov_Dctfweb_Darf,         O DARF original que este substituiu.
                                autorreferência, opcional)*
  ----------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Darf_Item

Nova. O perfil de um DARF (A510): quais débitos, em que valor, entram
nele.

*Vigência: não.*

  ----------------------- -------------------------------------- ----------------------------------------------
  **Campo**               **Tipo lógico**                        **Descrição / regra**

  **ID_Darf_Item**        *identificador*                        ---

  **ID_Darf_Dctfweb**     *referência (Mov_Dctfweb_Darf)*        ---

  **ID_Debito_Dctfweb**   *referência (Mov_Dctfweb_Debito)*      ---

  **Valor_Principal**     *número*                               vlPrincipal.

  **Valor_Multa**         *número, opcional*                     vlMulta.

  **Valor_Juros**         *número, opcional*                     vlJuros.

  **Valor_Total**         *número*                               vlTotal.

  **Valor_Utilizado**     *número, opcional*                     vlUtilizado.

  **Data_Vencimento**     *data*                                 dtVenc do item: a base da conferência com a
                                                                 previsão.

  **ID_Titulo**           *referência (Mov_Titulo, opcional)*    O título que este item quita: o do S-5011 ou
                                                                 do S-5012, ou o criado a partir do DARF (seção
                                                                 7.3).
  ----------------------- -------------------------------------- ----------------------------------------------

7\. Provisão da Folha e Título a Pagar

Decisão de 01/10/2026 (fecha a P-15): a folha lança INSS e IRRF só como
provisão contábil, sem título; o título nasce quando chega o movimento
do S-5011 e do S-5012, e o lançamento contábil baixa a provisão contra o
contas a pagar. É o mesmo mecanismo que Alberto definiu para a comissão
e o royalty (Contas a Pagar/Receber, seção 7): a estimativa fica na
contabilidade como provisão e, no fato que a confirma, reverte contra as
obrigações a pagar, e só então entra no financeiro.

7.1. No fechamento da folha

A liquidação de Mov_Rh_Folha_Apuracao continua gerando um título por
natureza para o líquido do colaborador, o FGTS, a pensão alimentícia, o
consignado e as demais, mas deixa de gerar para inss e irrf_retido. O
lançamento contábil da folha (Mov_Lote_Lancamento, Origem_Tipo =
folha_pagamento) segue igual, com uma diferença: nas pernas de INSS e
IRRF retido, o crédito vai para a conta de provisão de encargos a
recolher, e não para o contas a pagar. A conta é resolvida pelo Motor de
Regras, com o critério novo natureza_titulo_folha. Os valores inss e
irrf_retido continuam no domínio de Natureza_Titulo_Folha só para os
dados migrados.

7.2. Na chegada do S-5011 e do S-5012

Para cada linha de Mov_Esocial_Retorno_Cr de nível contribuinte e com
valor maior que zero, nascem juntos dois registros, como na reversão da
comissão: (1) um Mov_Titulo, com Tipo = pagar, Origem_Tipo =
esocial_retorno_cr, ID_Origem = a linha, participante a Receita Federal,
filial a matriz, Valor_Titulo = Valor_Cr e vencimento calculado pela
regra e pelo calendário; (2) um Mov_Lote_Lancamento com Origem_Tipo =
reversao_provisao_encargos_folha, que debita a provisão da competência e
credita o contas a pagar. O título nasce com o valor oficial do eSocial.
A diferença entre esse valor e a provisão que a folha lançou vira
pendência para o contador e fica numa conta de diferença (P-31); nunca é
absorvida em silêncio. O mesmo vale para o S-5012, que traz o IRRF
mensal e o diário.

7.3. Na DCTFWeb

Cada item do DARF (Mov_Dctfweb_Darf_Item) aponta para o título que ele
quita: o título criado no S-5011 ou no S-5012, para os débitos de origem
eSocial, o título da consolidação de retenções (seção 7.7), para os
débitos de retenção da Reinf, ou um título criado a partir do próprio
DARF (Origem_Tipo = dctfweb_darf, ID_Origem = o DARF), para os débitos
que não têm título anterior, como os do MIT e a Reinf própria
(confirmado em 01/10/2026, P-36). As vinculações da declaração (dedução
de salário-família e de salário-maternidade, retenção da Lei 9.711,
compensação, suspensão, exclusão) reduzem o saldo a pagar sem passar
pelo caixa: viram uma baixa do título sem movimento de caixa
(Mov_Titulo_Baixa, Origem_Tipo = vinculacao_dctfweb), e o Valor_Titulo
não é recalculado. A contabilização dessa baixa depende do contador
(P-32). O vencimento do título, calculado pela regra, é ajustado para o
vencimento oficial (dtVenc) quando a declaração é importada; a diferença
vira pendência (seção 9).

7.4. No pagamento

A Tesouraria paga o DARF pelo valor total. A baixa de cada título ligado
ao DARF registra o principal em Valor_Baixado e a multa e os juros em
Valor_Juros_Multa. A data de recolhimento do XML (A500) é conferida com
a data da baixa. Se um DARF pago precisar de ajuste, o SISTAD gera um
novo número no mesmo valor e a cadeia dos DARFs é mantida (seção 8).

7.5. O que não muda

FGTS Digital, pensão alimentícia, consignado e líquido do colaborador
continuam gerando título na liquidação da folha. O FGTS Digital não
passa pela DCTFWeb e agora tem o vencimento calculado pela regra e pelo
calendário. O IRRF e a contribuição previdenciária retidos de
fornecedores continuam por Mov_Titulo_Retencao (Bloco 4) e entram na
DCTFWeb pela Reinf.

7.6. Quando o S-5011 ou o S-5012 é retificado

Decisão de 01/10/2026 (fecha a P-33): o ERP reverte o lançamento
anterior, identificado como reversão de dados contabilizados, e lança o
valor correto integral, para manter a rastreabilidade com as guias. Não
há lançamento de diferença. A retificação acontece quando a folha é
reaberta e fechada de novo, e o eSocial devolve um novo totalizador para
a mesma chave (empresa, tipo de evento, indicador de apuração e
período). Para cada linha de código de receita do totalizador
substituído, na ordem:

1.  Estorno: um Mov_Lote_Lancamento com Origem_Tipo =
    estorno_reversao_provisao_encargos_folha, ID_Origem na linha
    substituída e ID_Lote_Estornado no lote da reversão original,
    descrição "Reversão de dados contabilizados". Ele desfaz a reversão:
    a provisão volta e o contas a pagar sai.
2.  Título anterior: cancelado (Status = cancelado), com
    ID_Titulo_Substituto apontando para o novo título, desde que não
    tenha baixa. Se tiver baixa, vale o tratamento do título já pago,
    logo abaixo.
3.  Valor correto integral: novo Mov_Titulo com o valor do totalizador
    novo, e novo lote de reversão da provisão pelo valor integral. A
    diferença para a provisão da folha continua sendo calculada como na
    seção 9, sobre o valor integral.
4.  Cadeia: o totalizador antigo passa a substituido, o novo é vigente e
    aponta para ele (ID_Retorno_Anterior).

A rastreabilidade com as guias fica assim: cada DARF liga-se aos títulos
pelos itens (seção 7.3); o título cancelado aponta para o seu
substituto; a declaração retificadora
(Mov_Dctfweb_Declaracao.ID_Declaracao_Anterior) e o DARF substituído
(Mov_Dctfweb_Darf.ID_Darf_Substituido) completam a cadeia. Do lançamento
contábil até a guia, nada é sobrescrito.

Título já pago (decisão de 01/10/2026, fecha a P-35): se o título
anterior tem baixa, o tratamento é por diferença, porque a retificadora
da DCTFWeb gera uma guia da diferença para pagamento. O ERP não estorna
nem cancela o título pago. Compara o valor novo com o Valor_Titulo
anterior: se o valor novo é maior, nasce um título complementar só pela
diferença (Origem_Tipo = esocial_retorno_cr, ID_Titulo_Complementado
apontando para o título pago), com o lançamento da reversão da provisão
pela diferença, e a guia da diferença se liga a ele pelos itens do DARF;
se é igual, nada nasce, e só a cadeia dos totalizadores é atualizada; se
é menor, o excesso pago é registrado como pagamento a maior e só pode
ser recuperado por PER/DCOMP, nunca usado diretamente (P-37, seção 8.2).
O pagamento anterior aparece no XML da retificadora como valor utilizado
no perfil do DARF (vlUtilizado), o que se confere no primeiro XML real.

Resumo da regra: título sem baixa, estorno e valor correto integral
(P-33); título com baixa e valor novo maior, título complementar pela
diferença (P-35); título com baixa e valor novo menor, pagamento a maior
recuperável só por PER/DCOMP (P-37). A coluna Tratamento_Retificacao de
cada linha registra qual caminho foi seguido.

7.7. Retenções acumuladas e guia única

Decisão de 01/10/2026 (fecha a P-34): as retenções acumulam, e a guia é
única. As retenções feitas pela Mlegate ao pagar fornecedores
(Mov_Titulo_Retencao, Tipo = retido_por_mlegate, com código de receita)
não geram título uma a uma. Elas ficam acumuladas por código de receita
e período, e quem consolida é o operador do sistema, que gera um título
único, e portanto uma só guia, por código e período. A consolidação é um
ato do operador, e não automática. As retenções que o cliente faz sobre
a Mlegate (retido_pelo_cliente) são crédito a compensar, e não entram. O
ISS retido, o IBS e a CBS também não, porque não vão em DARF federal.

O operador escolhe o grupo (código de receita, período e, quando o
código pede, o estabelecimento). O sistema lista as retenções do grupo
que ainda não foram consolidadas, e o operador confirma. A confirmação
gera o título (Origem_Tipo = consolidacao_retencoes, participante a
Receita Federal, vencimento pela regra e pelo calendário) e registra o
operador e a hora. Uma retenção entra em uma única consolidação ativa.
Desfazer a consolidação só é possível enquanto o título não tem baixa. A
obrigação de recolher já foi contabilizada na retenção (ID_Lote de
Mov_Titulo_Retencao), então a consolidação não gera lançamento novo; é
premissa a confirmar com o contador (P-31). A retenção do tipo
retido_por_mlegate que continua sem consolidação depois do dia de corte
aparece na lista de pendências.

Mov_Retencao_Consolidacao

Nova. A consolidação, feita pelo operador, das retenções de um código de
receita e de um período, que dá origem a um título e a uma guia únicos.

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Consolidacao**             *identificador*                        ---

  **ID_Empresa**                  *referência (Cad_Empresa)*             A matriz.

  **ID_Codigo_Receita**           *referência (Cad_Codigo_Receita)*      O código de receita das retenções
                                                                         consolidadas.

  **Periodicidade**               *enumeração {diaria, semanal,          Periodicidade do código de receita (Tabela 01
                                  decendial, quinzenal, mensal}*         da Reinf).

  **Periodo_Apuracao**            *competência*                          O mês do período de apuração.

  **Numero_Periodo**              *número, opcional*                     O dia, a semana, o decêndio ou a quinzena,
                                                                         quando a periodicidade pede.

  **ID_Filial**                   *referência (Cad_Filial, opcional)*    O estabelecimento do débito, quando o código
                                                                         de receita o exige.

  **Valor_Total**                 *número*                               A soma dos itens.

  **Status**                      *enumeração {consolidada, desfeita}*   desfeita: o operador a desfez antes de haver
                                                                         baixa no título.

  **ID_Titulo**                   *referência (Mov_Titulo, opcional)*    O título único gerado (Origem_Tipo =
                                                                         consolidacao_retencoes, ID_Origem = esta
                                                                         consolidação). Vazio quando desfeita.

  **ID_Usuario_Operador**         *referência (Cad_Usuario)*             O operador que consolidou. A permissão segue o
                                                                         controle de acesso da Fase 0.

  **Data_Hora_Consolidacao**      *data/hora*                            ---

  **Data_Vencimento_Calculada**   *data*                                 Previsão pela regra de Cad_Regra_Vencimento e
                                                                         pelo calendário.

  **ID_Debito_Dctfweb**           *referência (Mov_Dctfweb_Debito,       O débito da declaração que corresponde a esta
                                  opcional)*                             consolidação, preenchido na importação do XML.

  **Situacao_Conciliacao**        *enumeração {nao_conferido, conferido, Valor_Total contra o Valor_Dctf do R-9015 (ou
                                  divergente}*                           do R-9011, na retenção previdenciária) do
                                                                         mesmo código e período, e contra o débito da
                                                                         DCTFWeb.

  **Observacao**                  *texto, opcional*                      ---
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Retencao_Consolidacao_Item

Nova. Uma retenção incluída numa consolidação.

*Vigência: não.*

  -------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                  **Tipo lógico**                        **Descrição / regra**

  **ID_Consolidacao_Item**   *identificador*                        ---

  **ID_Consolidacao**        *referência                            ---
                             (Mov_Retencao_Consolidacao)*

  **ID_Retencao**            *referência (Mov_Titulo_Retencao)*     A retenção consolidada.

  **Valor**                  *número*                               O valor retido no momento da consolidação.
  -------------------------- -------------------------------------- ----------------------------------------------

8\. Ajuste de DARF Pago e Compensação

8.1. O ajuste de DARF pago (SISTAD)

O SISTAD ajusta os dados de um DARF já pago (período de apuração, código
de receita, valores). Quando o ajuste é confirmado, o DARF pago é
cancelado e substituído por um novo, no mesmo valor, com outro número, e
o comprovante registra o documento anterior; o ajuste pode deixar saldo
a restituir ou saldo devedor por código. O ERP registra o pedido, o
resultado e a cadeia dos números sem perder o histórico: o DARF original
fica com Situacao = substituido, o novo nasce em Mov_Dctfweb_Darf com
ID_Darf_Substituido, e o título continua apontando para o original (o
DARF vigente é o último da cadeia).

Mov_Sistad_Ajuste

Nova. Um pedido de ajuste de DARF pago no SISTAD.

*Vigência: não.*

  -------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                  **Tipo lógico**                        **Descrição / regra**

  **ID_Ajuste_Sistad**       *identificador*                        ---

  **ID_Empresa**             *referência (Cad_Empresa)*             A matriz.

  **ID_Titulo_Baixa**        *referência (Mov_Titulo_Baixa)*        O pagamento do DARF que será ajustado.

  **ID_Darf_Original**       *referência (Mov_Dctfweb_Darf,         Vazio quando o DARF pago não veio da DCTFWeb.
                             opcional)*

  **Numero_Darf_Original**   *código (30)*                          O número que o ajuste substitui.

  **Numero_Darf_Novo**       *código (30), opcional*                O número do DARF que o SISTAD gerou,
                                                                    preenchido na confirmação.

  **ID_Darf_Novo**           *referência (Mov_Dctfweb_Darf,         O DARF novo no ERP.
                             opcional)*

  **Situacao**               *enumeração {solicitado, confirmado,   ---
                             rejeitado}*

  **Data_Pedido**            *data*                                 ---

  **Data_Confirmacao**       *data, opcional*                       ---

  **Numero_Comprovante**     *código (30), opcional*                O comprovante do ajuste, que cita o DARF
                                                                    anterior.

  **Observacao**             *texto, opcional*                      ---
  -------------------------- -------------------------------------- ----------------------------------------------

Mov_Sistad_Ajuste_Item

Nova. A composição de um ajuste, por código de receita: o valor antes e
depois e o que sobrou.

*Vigência: não.*

  ----------------------- -------------------------------------- ----------------------------------------------
  **Campo**               **Tipo lógico**                        **Descrição / regra**

  **ID_Ajuste_Item**      *identificador*                        ---

  **ID_Ajuste_Sistad**    *referência (Mov_Sistad_Ajuste)*       ---

  **ID_Codigo_Receita**   *referência (Cad_Codigo_Receita)*      ---

  **Periodo_Apuracao**    *competência, opcional*                ---

  **Valor_Anterior**      *número*                               ---

  **Valor_Novo**          *número*                               ---

  **Resultado**           *enumeração {sem_saldo,                O saldo por código que o ajuste deixou.
                          saldo_a_restituir, saldo_devedor}*

  **Valor_Saldo**         *número, opcional*                     ---
  ----------------------- -------------------------------------- ----------------------------------------------

8.2. O PER/DCOMP

O PER/DCOMP Web requer ou usa créditos de tributos federais. O ERP não
transmite nada; registra o que foi feito no e-CAC e liga o crédito ao
débito. Há cinco tipos de documento: declaração de compensação (quita
débitos, e não gera direito a receber o remanescente em conta), pedido
de restituição (devolução em conta nos casos gerais), pedido de
ressarcimento (IPI, PIS/Pasep e Cofins não cumulativos e Reintegra; é
obrigatório mesmo que o contribuinte depois queira compensar), pedido de
reembolso (salário-família e salário-maternidade) e pedido de
cancelamento. O cancelamento é irreversível, e os débitos compensados
voltam a ser cobrados; ele não é possível depois que a Receita analisou
o documento ou intimou o contribuinte.

Mov_Perdcomp

Nova. Um documento do PER/DCOMP Web da empresa. O acesso é pela matriz;
quando o crédito é de empresa incorporada, fundida ou cindida, quem o
usa é a sucessora.

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Perdcomp**                 *identificador*                        ---

  **ID_Empresa**                  *referência (Cad_Empresa)*             A matriz que transmitiu.

  **ID_Empresa_Origem_Credito**   *referência (Cad_Empresa, opcional)*   A empresa sucedida que apurou o crédito,
                                                                         quando for outra.

  **Tipo_Documento**              *enumeração {declaracao_compensacao,   ---
                                  pedido_restituicao,
                                  pedido_ressarcimento,
                                  pedido_reembolso,
                                  pedido_cancelamento}*

  **Numero_Perdcomp**             *código (40), opcional*                Preenchido na transmissão.

  **ID_Credito_Fiscal**           *referência (Mov_Credito_Fiscal,       O crédito de origem.
                                  opcional)*

  **ID_Pagamento_Maior**          *referência (Mov_Pagamento_A_Maior,    O pagamento a maior que originou o documento.
                                  opcional)*                             Só um entre ID_Credito_Fiscal e
                                                                         ID_Pagamento_Maior é preenchido.

  **Valor_Credito**               *número*                               ---

  **ID_Perdcomp_Cancelado**       *referência (Mov_Perdcomp,             O documento que o pedido de cancelamento
                                  autorreferência, opcional)*            desfaz.

  **Situacao**                    *enumeração {rascunho, transmitido,    ---
                                  cancelado}*

  **Analisado_Pela_Receita**      *booleano*                             Verdadeiro bloqueia o cancelamento.

  **Intimado**                    *booleano*                             Verdadeiro bloqueia o cancelamento.

  **Data_Transmissao**            *data, opcional*                       ---

  **ID_Documento**                *referência (Cad_Documento, opcional)* A cópia do documento e do recibo, guardada no
                                                                         GED.
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Perdcomp_Debito

Nova. O débito que uma declaração de compensação quita.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Perdcomp_Debito**      *identificador*                        ---

  **ID_Perdcomp**             *referência (Mov_Perdcomp)*            ---

  **ID_Vinculacao_Dctfweb**   *referência (Mov_Dctfweb_Vinculacao,   A vinculação na DCTFWeb, quando o débito está
                              opcional)*                             nela.

  **ID_Codigo_Receita**       *referência (Cad_Codigo_Receita)*      ---

  **Periodo_Apuracao**        *competência*                          ---

  **Valor_Compensado**        *número*                               ---
  --------------------------- -------------------------------------- ----------------------------------------------

Pagamento a maior (decisão de 01/10/2026, fecha a P-37): quando uma
retificação do S-5011 ou do S-5012 reduz o valor de um título que já foi
pago, o excesso não pode ser usado diretamente, nem abatido de um DARF
futuro. Ele é registrado como pagamento a maior e só se recupera por
PER/DCOMP: pedido de restituição ou declaração de compensação, conforme
o operador decidir ao transmitir. O ERP não aplica o excesso em nenhuma
baixa. O saldo do pagamento a maior é derivado dos PER/DCOMP que o
citam, e nunca armazenado.

Mov_Pagamento_A_Maior

Nova. O valor pago a mais que o devido, apurado numa retificação depois
do pagamento, à espera de recuperação por PER/DCOMP.

*Vigência: não.*

  ------------------------ -------------------------------------- ----------------------------------------------
  **Campo**                **Tipo lógico**                        **Descrição / regra**

  **ID_Pagamento_Maior**   *identificador*                        ---

  **ID_Empresa**           *referência (Cad_Empresa)*             A matriz, que é quem faz o PER/DCOMP.

  **ID_Codigo_Receita**    *referência (Cad_Codigo_Receita)*      ---

  **Periodo_Apuracao**     *competência, opcional*                Vazio na categoria 13º salário.

  **Ano_Referencia**       *número, opcional*                     Na categoria 13º salário.

  **Origem_Tipo**          *enumeração {esocial_retorno_cr,       Referência genérica do fato que reduziu o
                           retencao_consolidacao}*                valor.

  **ID_Origem**            *referência genérica*                  Mov_Esocial_Retorno_Cr (a linha do totalizador
                                                                  retificado) ou Mov_Retencao_Consolidacao.

  **ID_Titulo_Pago**       *referência (Mov_Titulo)*              O título que recebeu o pagamento.

  **ID_Darf_Dctfweb**      *referência (Mov_Dctfweb_Darf,         O DARF pago.
                           opcional)*

  **Valor_Excesso**        *número*                               O valor pago menos o valor novo do título.

  **Data_Identificacao**   *data*                                 Quando a retificação foi importada.

  **ID_Lote**              *referência (Mov_Lote_Lancamento,      O lançamento que reconhece o tributo a
                           opcional)*                             recuperar. A conta é definida com o contador
                                                                  (P-31).

  **Status**               *enumeração {identificado, cancelado}* cancelado: reconhecido por engano. O uso do
                                                                  excesso (saldo e documentos) é sempre derivado
                                                                  de Mov_Perdcomp.ID_Pagamento_Maior.

  **Observacao**           *texto, opcional*                      ---
  ------------------------ -------------------------------------- ----------------------------------------------

9\. Conciliação

Cada importação compara o que a Receita devolveu com o que o ERP tem. A
divergência nunca é corrigida sozinha: marca Situacao_Conciliacao =
divergente e vira pendência para o contador, e a correção passa pela
retificação do evento ou da declaração de origem (mesma regra do Bloco
4). As comparações:

-   Débito contra origem: para cada código de receita e período,
    Mov_Dctfweb_Debito.Valor_Apurado contra a soma de
    Mov_Esocial_Retorno_Cr (S-5011, S-5012, S-5501),
    Mov_Reinf_Retorno_Total_Previdenciario e
    Mov_Reinf_Retorno_Total_Retencao (Valor_Dctf do R-9011 e do R-9015),
    ou Mov_Mit_Debito, conforme a origem. O resultado vai para
    Valor_Esperado_Origem.
-   Origem contra a folha e a apuração: o S-5011 e o S-5012 contra o que
    a folha apurou, e o MIT contra as apurações de IRPJ, CSLL, PIS,
    Cofins, IPI e RET.
-   Vencimento: Data_Vencimento_Calculada contra
    Data_Vencimento_Oficial. A diferença de um dia que seja é pendência,
    porque indica regra de vencimento ou calendário errados.
-   Provisão da folha contra o retorno: na chegada do S-5011 e do
    S-5012, o ERP soma a provisão de INSS e de IRRF retido que as folhas
    contabilizadas da competência lançaram (todas as filiais, porque o
    totalizador é da matriz) e compara com o valor oficial. No S-5011 a
    comparação direta é com vrDescCP, o que foi descontado dos
    segurados; a parte patronal, o RAT e os terceiros só entram se a
    provisão da folha os cobrir (P-31). A diferença vai para a conta de
    diferença, o retorno fica divergente e a pendência traz as duas
    pontas. É o que permite ao contador pegar o erro de base ou de regra
    entre a folha do ERP e o cálculo do eSocial antes do vencimento.
-   Provisão sem reversão: o saldo da provisão de uma competência que
    continua aberto depois do dia de corte (parâmetro, provisório)
    indica S-5011 ou S-5012 que não chegou, evento de fechamento não
    enviado ou folha reprocessada sem reenvio. O saldo aberto aparece na
    lista de pendências e no balancete.
-   Pagamento a maior sem PER/DCOMP: o excesso identificado que nenhum
    Mov_Perdcomp cobre aparece na lista de pendências, com a idade, até
    o documento ser registrado.
-   Consolidação de retenções: Valor_Total contra o Valor_Dctf do R-9015
    (ou do R-9011) do mesmo código e período e contra o débito da
    DCTFWeb; a diferença marca a consolidação como divergente e abre
    pendência, e nada é ajustado em silêncio.
-   DARF: Valor_Total contra o título; Data_Recolhimento contra a data
    da baixa.
-   Declaração sem movimento: não pode haver débito nem apuração do MIT
    com valor para o mês.

10\. Ajustes em Entidades Existentes

  ---------------------------------- -------------------------------------------------------- ----------------------
  **Entidade**                       **O que muda**                                           **Onde**

  **Mov_Titulo**                     Origem_Tipo ganha esocial_retorno_cr (ID_Origem =        *Contas a
                                     Mov_Esocial_Retorno_Cr) dctfweb_darf (ID_Origem =        Pagar/Receber, revisão
                                     Mov_Dctfweb_Darf) e consolidacao_retencoes (ID_Origem =  13.*
                                     Mov_Retencao_Consolidacao). Campo novo
                                     ID_Titulo_Substituto (referência a Mov_Titulo,
                                     autorreferência, opcional): o título que substituiu este
                                     quando o S-5011 ou o S-5012 foi retificado. Campo novo
                                     ID_Titulo_Complementado (referência a Mov_Titulo,
                                     autorreferência, opcional): o título já pago que este
                                     complementa pela diferença. Natureza_Titulo_Folha: inss
                                     e irrf_retido deixam de ser gerados pela folha; os
                                     valores ficam no domínio só para dados migrados.

  **Mov_Titulo_Baixa**               Origem_Tipo ganha vinculacao_dctfweb: baixa sem          *Contas a
                                     movimento de caixa, nascida da vinculação na DCTFWeb     Pagar/Receber, revisão
                                     (dedução, compensação, suspensão, exclusão).             13.*

  **Mov_Rh_Folha_Apuracao e títulos  A liquidação deixa de gerar título de INSS e de IRRF     *Folha & RH, revisão
  da folha**                         retido e lança só a provisão (seção 7.1). O vencimento   18.*
                                     do título de FGTS passa a vir de Cad_Regra_Vencimento e
                                     do calendário; a política de folha continua valendo para
                                     o líquido.

  **Cad_Empresa_Perfil_Fiscal**      Campos novos ID_Qualificacao_Pj_Mit (referência a        *Contabilidade &
                                     Cad_Classe_Sistema, domínio qualificacao_pj_mit) e       Fiscal, revisão 19.*
                                     Criterio_Variacao_Monetaria (enumeração {caixa,
                                     competencia, caixa_oscilacao_cambial}).
                                     Forma_Apuracao_Irpj e Incidencia_Pis_Cofins já existem e
                                     alimentam o MIT. Campos confirmados em 01/10/2026,
                                     sempre com vigência: a tabela já guarda Vigencia_Inicio,
                                     Vigencia_Fim e Motivo_Vigencia, então uma mudança de
                                     qualificação ou de critério é uma linha nova, e a
                                     apuração do MIT copia o valor vigente na competência.

  **Mov_Credito_Fiscal_Aplicacao**   Campo novo ID_Perdcomp (referência a Mov_Perdcomp,       *Contabilidade &
                                     opcional): a compensação que consumiu o crédito.         Fiscal, revisão 19.*

  **Mov_Esocial_Evento**             Sem mudança: o retorno aponta para o evento enviado.     *Folha & RH.*

  **Cad_Classe_Sistema,              Conforme a seção 3.4.                                    *Fase 0.*
  Cad_Obrigacao_Acessoria e
  Cad_Tabela_Oficial**

  **Mov_Titulo_Retencao e            Sem mudança de estrutura: Codigo_Receita continua texto  *Contabilidade &
  Cad_Natureza_Rendimento_Codigo_Receita**de 6 posições, agora validado contra Cad_Codigo_Receita.Fiscal.*

  **Modelo entidade-relacional**     26 entidades novas e os campos acima nos diagramas.      *Regerado.*
  ---------------------------------- -------------------------------------------------------- ----------------------

11\. Regras de Validação e de Negócio

-   Matriz: declaração, MIT, DARF, SISTAD e PER/DCOMP são da matriz
    (raiz do CNPJ, 8 posições, aceitando o CNPJ alfanumérico). Nenhum
    fato de filial gera declaração própria.
-   Esquema: o XML de saída é validado contra o esquema da DCTFWeb de
    08/08/2025 (ou o da Reclamatória Trabalhista de 29/03/2023) antes de
    abrir as linhas; o JSON do MIT é validado contra o esquema oficial e
    as regras que o esquema não traz. O esquema JSON oficial tem um erro
    de grafia ("mininum" em VariacoesMonetarias), que faz o mínimo não
    ser validado; o ERP valida o mínimo por conta própria.
-   Regras condicionais do MIT, validadas pelo motor de regras: Irpj e
    Csll só existem para qualificação diferente de 11;
    RetPagamentoUnificado só para as qualificações 1, 7, 10 e 12; Cpss
    só para as qualificações que o leiaute lista; TributacaoLucro e
    RegimePisCofins obrigatórios nas combinações do leiaute;
    BalancoLucroReal obrigatório no lucro real anual, salvo as exceções
    de evento especial.
-   Vigência do perfil: a apuração do MIT usa o perfil fiscal vigente na
    competência e guarda uma cópia dos valores. Se a qualificação da
    pessoa jurídica mudou dentro do mês (duas linhas de perfil com
    qualificações diferentes cobrindo a competência), a apuração assume
    a qualificação 12, "mais de uma qualificação durante o mês", que o
    leiaute prevê. Mudança de tributação do lucro no meio do mês não é
    aceita: vira pendência.
-   Eventos especiais: no máximo cinco, em ordem cronológica, sem
    repetir o dia; IdEvento sequencial de 1 a 5. Com evento especial, os
    débitos se dividem entre ListaDebitos e ListaDebitosAposEvento e a
    apuração não aceita suspensão.
-   Débitos: ao menos um em apuração com movimento; IdDebito sequencial;
    PaDebito só em periodicidade diária, decendial ou quinzenal; ano e
    trimestre postergados exigidos no IRPJ e na CSLL de código terminado
    em 10; CnpjEstabelecimento no IPI e na CIDE; município do ouro no
    código 402802 do IOF. Os grupos seguem a ordem do leiaute.
-   Código de receita: tem de existir em Cad_Codigo_Receita, vigente na
    data do fato, e pertencer ao grupo do débito. Uma raiz extinta
    bloqueia o lançamento novo.
-   Suspensão: o valor suspenso não passa do valor do débito; o processo
    e o motivo vêm do Jurídico e têm de estar aceitos; o código de
    receita tem de permitir suspensão direta quando a suspensão é
    direta.
-   Prazo e vencimento: o prazo de entrega e o vencimento do DARF são
    regras diferentes. A data é sempre a de Cad_Regra_Vencimento
    ajustada pelo calendário; o vencimento oficial do XML prevalece e a
    diferença é pendência.
-   Declaração e retificação: a retificadora e a exclusão nascem como
    nova linha com ID_Declaracao_Anterior; a anterior passa a
    substituida ou excluida. O DARF que ela substituiu fica com Situacao
    = substituido.
-   Provisão e título: a folha não gera título de INSS nem de IRRF
    retido. O título nasce no S-5011 e no S-5012, um por linha de código
    de receita de nível contribuinte, com valor e vencimento copiados; o
    lançamento da reversão sai no mesmo ato. O título do DARF só nasce
    para débito sem título anterior. Valor_Titulo nunca é recalculado: a
    vinculação reduz o saldo por baixa sem caixa. Retificação do
    totalizador: estorno da reversão anterior, cancelamento do título
    (se não houver baixa) e lançamento do valor correto integral; se o
    título já tem baixa, só a diferença a maior gera título complementar
    (seção 7.6). Retenções: acumulam por código de receita e período, e
    o operador as consolida em um título único (seção 7.7); só o tipo
    retido_por_mlegate entra.
-   PER/DCOMP: o pedido de cancelamento só é aceito se o documento não
    foi analisado nem intimado; o ressarcimento de IPI, PIS/Pasep e
    Cofins não cumulativos e do Reintegra vem antes da compensação. O
    pagamento a maior não é usado diretamente em nenhuma baixa: só se
    recupera por PER/DCOMP.
-   Período fechado: a apuração do MIT encerrada não muda; a correção é
    retificação. Não há bloco de fechamento novo, porque o encerramento
    do MIT já trava a apuração.
-   Parâmetros legais: os prazos e os dias de vencimento da seção 3.3
    entram como parâmetros com vigência e ficam provisórios até o
    contador validar, pelo mecanismo do Bloco 3.

12\. Correções, Desvios e Limitações

-   Pendência do Bloco 4 resolvida: eu tinha deixado a geração do título
    a pagar dos totais R-9011 e R-9015 para depois de estudar o Manual
    da DCTFWeb. O estudo mostrou que o título nasce do DARF (A500), e
    não dos totais da Reinf, e que os totais servem à conciliação.
-   Desvio do que o dicionário indicava: a liquidação da folha gerava
    título de INSS e de IRRF retido (Contas a Pagar/Receber, revisão 8,
    a pedido de Alberto: "lança tudo no a pagar"); passa a lançar só a
    provisão, e o título nasce no S-5011 e no S-5012 (seção 7). O FGTS e
    as demais naturezas não mudam.
-   Posição confirmada em 01/10/2026: os quatro cadastros novos ficam na
    Fase 0, e não em Contabilidade & Fiscal (seção 3), pelo mesmo
    critério do ente federativo responsável.
-   Material oficial com defeito: o esquema JSON do MIT tem o erro de
    grafia citado na seção 11, e não traz as regras condicionais; a
    tabela de códigos de receita do manual é de janeiro/2025 e não tem
    as extensões criadas depois.
-   Limitação: a categoria Aferição (Sero) é importada, mas o ERP não
    gera nem concilia nada dela, porque o Sero é um sistema à parte. O
    mesmo vale para as categorias de empregador pessoa física (Geral PF
    e 13º salário PF), que não são modeladas, porque Cad_Empresa é
    pessoa jurídica (a mesma limitação do Bloco 4).
-   Limitação: o Integra Contador não é usado. As entidades registram o
    canal e uma referência do canal, mas nenhuma chamada de API é
    desenhada. As páginas de detalhe dos serviços não foram lidas.
-   Limitação: a DCTFWeb de espetáculo desportivo (diária, origem na
    Reinf) tem estrutura prevista (categoria e prazo de entrega), mas
    não foi testada com um XML real.

13\. Pontos em Aberto e Premissas, Salvo Objeção

-   Contas da provisão e da diferença (P-31): a conta de provisão de
    encargos a recolher, a conta de diferença entre a provisão e o valor
    oficial e as regras do Motor de Regras para INSS e IRRF precisam ser
    definidas com o contador.
-   Vinculações da DCTFWeb (P-32): como contabilizar a baixa sem caixa
    de salário-família, salário-maternidade, retenção da Lei 9.711,
    compensação e suspensão, e confirmar na primeira importação que o
    vrCR do S-5011 não inclui o vrCRSusp.
-   Retificação do S-5011 e do S-5012 (P-33 e P-35, decididas em
    01/10/2026): sem baixa no título, reverte o lançamento anterior,
    identificado como reversão de dados contabilizados, e lança o valor
    correto integral; com baixa, tratamento por diferença, com título
    complementar e guia da diferença (seção 7.6). Valor menor depois do
    pagamento: o excesso é recuperado só por PER/DCOMP (P-37, decidida
    em 01/10/2026; seções 7.6 e 8.2).
-   Retenções (P-34, decidida em 01/10/2026): acumulam, e o operador
    consolida em uma guia única por código de receita e período (seção
    7.7). Os débitos que não são retenção, o MIT e a Reinf própria
    (CPRB, comercialização rural, espetáculo desportivo), têm o título
    criado pelo DARF, um por DARF (P-36, confirmado em 01/10/2026).
-   Vencimentos: os valores iniciais da seção 3.3 são provisórios.
    Faltam as regras do IRRF por periodicidade (diária, decendial,
    quinzenal e semanal), do IOF e da CIDE, do PIS/Cofins das
    instituições financeiras e as exceções do IPI. O contador valida
    pela tela de dados legais.
-   Calendário: a premissa é que, para tributo federal, o dia não útil é
    sábado, domingo ou feriado bancário nacional do calendário do Banco
    Central. Feriado estadual e municipal só vale para Folha e
    Tesouraria.
-   Categorias da DCTFWeb: o XSD tem sete códigos (40, 41, 44, 45, 46,
    50 e 51), sem nomes, e o manual lista sete categorias. Recebi uma
    lista de nomes para os códigos que não bate com o manual: ela
    dispensa Geral PF e 13º salário PF e inclui "Mudança de Regime" e
    "Extinção/Fusão/Cisão/Incorporação", que não são categorias no
    manual (a situação especial vai no grupo A051, campo codEvento). Não
    a adotei; o domínio guarda os códigos e os nomes ficam a confirmar
    com o primeiro XML real ou com a fonte da lista.
-   Tipo de declaração: no XSD, indRetificacao é obrigatório e aceita 1,
    2 ou 3; o que é opcional é numRecibo (o recibo da declaração
    retificada), que fica ausente na original. Foi informado que, na
    original, indRetificacao vai em branco nos XMLs reais; um valor
    vazio não passaria no XSD, então a importação aceita vazio e trata
    como original. Como o manual tem três tipos (original, retificadora
    e exclusão) e o indicador traz três valores, a correspondência dos
    valores 1 a 3 com retificadora e exclusão só se fecha com um XML
    real de retificação e de exclusão.
-   Município de 4 dígitos (codMunicipioDebito, codMunicipio e
    cadMunicipio): o código IBGE tem 7 dígitos --- 2 da UF, 4
    sequenciais do município e 1 verificador --- e o XML traz 4 dígitos,
    no mesmo tipo do município do endereço do contribuinte. Duas
    leituras cabem: o miolo de 4 dígitos do IBGE (dígitos 3 a 6), que só
    identifica o município junto com a UF, ou o código SIAFI de 4
    dígitos, que a Receita usa nos cadastros e que é único no país.
    Cad_Municipio já guarda os dois (Codigo_IBGE e Codigo_Siafi). A
    primeira importação se calibra sozinha: o cadMunicipio e o cadUf do
    XML têm de bater com o município da matriz, e o código que casar
    (SIAFI ou miolo do IBGE) vira a regra, que fica registrada. Enquanto
    isso, o código bruto é guardado e o município resolvido é opcional.
-   Formatos no XML: o eSocial (7 posições, AAAA-MM) e a Reinf (AAAA-MM)
    têm período com formato fixado nos seus esquemas, e o ERP os lê
    assim. O XML de saída da DCTFWeb é outro esquema: perApuracao e
    paDarf são texto de até 8 posições, então AAAA-MM (7) cabe, mas
    paDebito tem exatamente 8 posições e não pode ser AAAA-MM;
    AAAA-MM-DD (10 posições) não cabe em nenhum. O paDebito aparece nas
    apurações de débito (ApuracaoDebito), nas suspensões (A020), nas
    compensações (A035), nos parcelamentos (A040) e nos créditos
    tributários apurados (A050); as datas do mesmo esquema (dtVenc,
    dtRecol, dtDecisao) são numéricas de 8 dígitos no formato AAAAMMDD,
    e a hipótese de trabalho é que o paDebito siga o mesmo formato, o
    que serviria à periodicidade diária. O formato real só se vê no
    primeiro XML. Até lá, a importação aceita AAAA-MM, AAAAMM, MM/AAAA e
    AAAAMMDD e preserva o texto bruto. numDarf é texto de até 17
    posições, sem estrutura publicada. codReceita é numérico de 6
    dígitos no XML, e a importação completa os zeros à esquerda.
-   13º salário (confirmado em 01/10/2026): o período da DCTFWeb do 13º
    é o ano, e não uma competência. No eSocial o S-5011 traz indApuracao
    = 2 e perApur no formato AAAA (XSD de 26/10/2026), e o S-5012 só tem
    apuração mensal. As entidades guardam o ano em Ano_Referencia,
    exclusivo com a competência, o mesmo padrão da folha; o prazo de
    entrega é o dia 20 de dezembro, pela regra de vencimento. Só o
    formato exato do texto no XML da DCTFWeb continua pendente (P-03).
-   Códigos de receita: a carga junta a tabela do manual do MIT, as
    quatro extensões de 2025 e a consulta pública da Receita. Qualquer
    extensão nova é linha nova, sem mudança de estrutura. O código 6518
    (IOF, seguro de vida) foi criado em 2025 e não está na tabela do
    manual; a extensão com que entra no MIT não é conhecida.
-   Perfil fiscal (confirmado em 01/10/2026, sempre com vigência): a
    qualificação da pessoa jurídica e o critério de variações monetárias
    ficam em Cad_Empresa_Perfil_Fiscal, que já tem vigência. A carga
    inicial dos dois valores é tarefa de implantação, a cargo do
    contador, pela tela de dados legais (premissa nossa, a confirmar).
    Sem perfil vigente com os dois campos, a apuração do MIT não é
    gerada.
-   Integra Contador (Serpro): adiado por Alberto. Quando for retomado,
    o desenho precisa das páginas de detalhe de encerrar apuração do
    MIT, transmitir declaração e consultar o XML.
-   Notas técnicas posteriores: mudanças na tabela de códigos, nos
    esquemas ou nos prazos mudam a carga ou os parâmetros, e não a
    estrutura.

14\. Documentos Afetados

  -------------------------------- -------------------------------------------------------------- ------------------
  **Documento**                    **O que muda**                                                 **Efeito**

  **Fase 0 --- Dicionário de       Cad_Feriado, Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e     *Revisão 47*
  Dados**                          Cad_Regra_Vencimento; três domínios novos e valores novos em
                                   tipo_evento_esocial e meio_recolhimento_tributo; linha MIT em
                                   Cad_Obrigacao_Acessoria; três entradas em Cad_Tabela_Oficial;
                                   Origem_Tipo reversao_provisao_encargos_folha e
                                   estorno_reversao_provisao_encargos_folha e campo
                                   ID_Lote_Estornado em Mov_Lote_Lancamento; critério
                                   natureza_titulo_folha no Motor de Regras; lista de mestres.

  **Folha & RH**                   Mov_Esocial_Retorno, \_Cr (com ID_Titulo e ID_Lote_Reversao) e *Revisão 18*
                                   \_Base_Pis_Pasep; a liquidação deixa de gerar título de INSS e
                                   IRRF retido e lança só a provisão; vencimento do FGTS pela
                                   regra e pelo calendário.

  **Contabilidade & Fiscal**       Seção 22 nova (MIT, DCTFWeb, recolhimento, SISTAD e PER/DCOMP, *Revisão 19*
                                   19 entidades novas); Cad_Empresa_Perfil_Fiscal e
                                   Mov_Credito_Fiscal_Aplicacao ganham campos; conexões, notas e
                                   próximo passo atualizados.

  **Contas a Pagar/Receber**       Mov_Titulo: Origem_Tipo esocial_retorno_cr, dctfweb_darf e     *Revisão 13*
                                   consolidacao_retencoes e campos ID_Titulo_Substituto e
                                   ID_Titulo_Complementado; inss e irrf_retido deixam de ser
                                   gerados; Mov_Titulo_Baixa: Origem_Tipo vinculacao_dctfweb.

  **Fase 8 --- Jurídico**          Sem mudança de estrutura: Mov_Processo_Suspensao e             *Só o texto*
                                   Mov_Processo_Deposito_Movimento passam a ser referenciados.

  **Demais módulos**               ---                                                            *Sem alteração*

  **Modelo entidade-relacional**   Entidades e campos novos em Fase 0, Folha & RH, Contabilidade  *Regerado*
                                   & Fiscal e Contas a Pagar/Receber; diagramas regerados.
  -------------------------------- -------------------------------------------------------------- ------------------

## Documento 27: Histórico de decisões --- Validação Geral, Bloco 5 (MIT, DCTFWeb e recolhimento dos tributos federais)

*Origem: documento 27 (`27-Historico-Decisoes-Validacao-Bloco5`).*

Consolidado em 01/10/2026, depois do comando "consolidar". Revisões:
Fase 0 → 47; Folha & RH → 18; Contabilidade & Fiscal → 19; Contas a
Pagar/Receber → 13. Os demais módulos não mudaram em estrutura. O
desenho está em `documentos/25-Validacao-Bloco5-Desenho.md` e as
pendências em `documentos/26-Pendencias-Para-Definicao-Futura.md`. As
decisões abaixo foram registradas pela conversa com a equipe de TI; o
Alberto as confirma na aprovação do bloco.

#### Requisito que orientou o bloco

O Bloco 4 deixou em aberto o que a Receita cobra: os totais da Reinf
(R-9011 e R-9015) e do eSocial (S-5011, S-5012 e S-5501) dizem quanto a
DCTFWeb vai cobrar, mas o dicionário não tinha a declaração, o DARF nem
o título a pagar. O bloco entrega o ciclo do mês dos tributos federais:
o calendário e os prazos, os códigos de receita, os totalizadores do
eSocial, o arquivo do MIT, o retorno da DCTFWeb, a provisão e o título,
as retenções, o ajuste de DARF pago (SISTAD) e a compensação
(PER/DCOMP).

#### Material usado

-   Manual da DCTFWeb (janeiro/2025), Perguntas e Respostas
    (23/09/2025), guia rápido e XSD do XML de saída (08/08/2025, mais o
    da reclamatória trabalhista de 29/03/2023).
-   Manual do MIT (janeiro/2025), leiaute do JSON (retificado em
    20/02/2025), esquema JSON e exemplos.
-   Pacote XSD do eSocial S-1.3 de 26/10/2026 (S-5011, S-5012 e S-5501).
-   Manual do SISTAD v03 (setembro/2024) e Orientações do e-CAC e do
    PER/DCOMP Web (21/07/2026).
-   Consulta pública de códigos de receita da Receita (SIEF Receitas),
    1.128 códigos.
-   Catálogo do Integra Contador (Serpro), só como referência futura.

#### Decisões, na ordem em que aconteceram

-   Integra Contador (Serpro): a contratação fica para depois. O desenho
    parte do fluxo manual (o ERP gera o JSON do MIT, uma pessoa o
    importa no e-CAC, transmite a DCTFWeb e importa o XML de volta), e
    cada envio e retorno guarda o canal e uma referência do canal, para
    que a API entre depois (P-18).
-   P-15 --- títulos de INSS e IRRF da folha: a folha lança só a
    provisão contábil, sem título. Na chegada do S-5011 e do S-5012,
    nasce o título no Contas a Pagar e o lançamento baixa a provisão
    contra o a pagar, no padrão da comissão e do royalty. A comparação
    entre a provisão da folha e o valor oficial pega a divergência.
-   P-16 --- Cad_Feriado, Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e
    Cad_Regra_Vencimento ficam na Fase 0.
-   P-17 --- a qualificação da pessoa jurídica no MIT e o critério de
    variações monetárias ficam em Cad_Empresa_Perfil_Fiscal, sempre com
    vigência. Duas qualificações no mesmo mês geram a qualificação 12 no
    MIT.
-   P-07 --- o período da DCTFWeb de 13º salário é o ano (confirmado
    também no S-5011, com indApuracao = 2 e perApur AAAA).
-   P-33 --- retificação do S-5011 e do S-5012: reverte o lançamento
    anterior, como reversão de dados contabilizados, e lança o valor
    correto integral, para manter a rastreabilidade com as guias.
-   P-35 --- se o título já foi pago, o tratamento é por diferença:
    título complementar quando o valor novo é maior (a retificadora da
    DCTFWeb gera a guia da diferença); nada quando igual.
-   P-37 --- se o valor novo é menor depois do pagamento, o excesso é
    registrado como pagamento a maior e só se recupera por PER/DCOMP,
    nunca usado diretamente.
-   P-34 --- as retenções que a Mlegate faz ao pagar fornecedores
    acumulam, e o operador do sistema as consolida em uma guia única por
    código de receita e período.
-   P-36 --- os débitos que não são retenção (MIT e Reinf própria) têm o
    título gerado pelo DARF, um por DARF.

#### Conferência contra os esquemas e correções

-   O esquema JSON do MIT tem um erro de grafia ("mininum" em
    VariacoesMonetarias) e não traz as regras condicionais; o ERP valida
    o mínimo e as regras por conta própria.
-   Os tamanhos de campos do XML de saída da DCTFWeb foram ajustados ao
    XSD: número do DARF até 17 posições, processo até 17, PER/DCOMP até
    24, CNO até 13, município do débito 4 dígitos, motivo de suspensão
    com 13 valores (o MIT usa 10).
-   Período: o eSocial e a Reinf têm AAAA-MM fixado nos esquemas deles;
    o campo paDebito da DCTFWeb tem exatamente 8 posições, e perApuracao
    e paDarf até 8. O formato exato só se vê no primeiro XML real
    (P-03).
-   Indicador de retificação: o XSD exige indRetificacao com valores 1 a
    3; foi informado que na original o campo vai em branco. A importação
    aceita vazio e trata como original, e a correspondência dos valores
    fica a confirmar (P-02).
-   Município de 4 dígitos: a leitura do miolo do código IBGE (dígitos 3
    a 6) e a do código SIAFI cabem; a primeira importação se calibra
    comparando o município do endereço da matriz (P-05).
-   Uma lista de nomes para os códigos de categoria da DCTFWeb recebida
    de fora do manual não foi adotada: ela dispensa as categorias de
    pessoa física e inclui "Mudança de Regime" e
    "Extinção/Fusão/Cisão/Incorporação", que no XML são situações
    especiais e não categorias (P-01).
-   O XSD da DCTFWeb parece ter os tipos de paDarf e paDebito trocados
    no PerfilDarf de dois dos três blocos de declaração (P-03).

#### Resultado da consolidação

-   26 entidades novas: 4 na Fase 0 (Cad_Feriado,
    Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e Cad_Regra_Vencimento),
    3 em Folha & RH (Mov_Esocial_Retorno, Mov_Esocial_Retorno_Cr e
    Mov_Esocial_Retorno_Base_Pis_Pasep) e 19 em Contabilidade & Fiscal
    (a apuração do MIT e seus eventos, débitos e suspensões; a
    declaração da DCTFWeb com origens, débitos, quotas, vinculações,
    DARF e itens; a consolidação de retenções e seus itens; o ajuste de
    DARF pago e seus itens; o PER/DCOMP e seus débitos; o pagamento a
    maior).
-   Contabilidade & Fiscal: nova seção 22 (MIT, DCTFWeb e recolhimento);
    as seções 22 a 24 anteriores passam a 23 a 25.
    Cad_Empresa_Perfil_Fiscal ganha a qualificação da pessoa jurídica no
    MIT e o critério de variações monetárias;
    Mov_Credito_Fiscal_Aplicacao ganha ID_Perdcomp;
    Cad_Obrigacao_Acessoria ganha a linha MIT.
-   Contas a Pagar/Receber: Mov_Titulo ganha três valores de Origem_Tipo
    (esocial_retorno_cr, dctfweb_darf e consolidacao_retencoes) e os
    campos ID_Titulo_Substituto e ID_Titulo_Complementado;
    Mov_Titulo_Baixa ganha vinculacao_dctfweb; INSS e IRRF retido deixam
    de ser gerados pela folha.
-   Fase 0: três domínios novos (categoria_dctfweb, qualificacao_pj_mit
    e motivo_suspensao), valores novos em tipo_evento_esocial,
    meio_recolhimento_tributo e campo_criterio_regra;
    Mov_Lote_Lancamento ganha reversao_provisao_encargos_folha,
    estorno_reversao_provisao_encargos_folha e ID_Lote_Estornado; três
    entradas em Cad_Tabela_Oficial.
-   Modelo entidade-relacional regerado nos módulos 01, 08, 10 e 11 e no
    índice mestre: 538 entidades, 1.417 chaves estrangeiras diretas e 21
    referências genéricas (eram 512, 1.324 e 18). Nenhuma chave
    estrangeira sem alvo, nenhum nome duplicado, nenhuma entidade sem
    chave primária. Os diagramas novos estão em notação Mermaid (P-19).

#### Pontos que seguem em aberto

Estão no documento 26. Em resumo: o formato e o significado de vários
códigos do XML de saída da DCTFWeb, que dependem do primeiro XML real;
os vencimentos por periodicidade e as contas da provisão, da diferença e
do tributo a recuperar, que dependem do contador; os ajustes da Folha
trazidos pela NT 07/2026 do eSocial, três deles com vigência a partir de
26/10/2026; o Integra Contador; e os diagramas. Também seguem abertas as
limitações assumidas (declarante pessoa física e categoria Aferição).

#### Próximo bloco

A definir pelo Alberto.

## Documento 28: Validação dos ajustes da folha: desenho

*Origem: documento 28 (`28-Validacao-Ajustes-Folha-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · AJUSTES DA FOLHA**

**Desenho dos Ajustes da Folha --- NT 07/2026 do eSocial (S-1.3)**

*Afastamento com a mesma doença (S-2230), cargo e local de trabalho do
S-2500, horário contratual e limite de horas do tempo parcial (S-2200 e
S-2206), unidade de pagamento do salário (mensalista e horista),
salário-paternidade e PIS/Pasep sobre a folha.*

Aprovado por Alberto em 04/10/2026 (comando "consolidar") e aplicado na
Fase 0, revisão 48, e na Folha & RH, revisão 19, nos arquivos Markdown do
Projeto; os documentos Word e os diagramas do modelo entidade-relacional
ficam para quando os scripts de geração estiverem disponíveis. Corresponde
à pendência P-28 do registro de pendências (documento 26).

Mlegate

Alberto Beyeler

Outubro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
"Atualizar campo").*

1\. Escopo e o que a Conferência Mostrou

A lista da pendência P-28 trazia seis mudanças do leiaute S-1.3 que a
Folha não cobria. Antes de desenhar, conferi cada uma contra o
dicionário da Folha (revisão 18) e contra o leiaute S-1.3 consolidado
até a NT 07/2026 (revisada), o Anexo I (tabelas), o Anexo II (regras) e
o pacote XSD de 26/10/2026. A conferência corrigiu a lista original em
quatro pontos, e acrescentou dois itens que não estavam nela: o
PIS/Pasep sobre a folha, que estava marcado como "já em vigor" mas não
tem o lado da Folha, e a unidade de pagamento do salário, que a Mlegate
precisa porque tem empregados mensalistas e horistas:

-   O campo infoCota do S-2200 e do S-2205 nunca foi modelado. O
    dicionário já registra isso (Obrigatoriedade_Pcd, nota na seção do
    S-1005). Não há o que ajustar, e a lista dizia o contrário ("campo
    existe, falta o fim de vigência").
-   A regra do 14º algarismo do número do processo (a partir de
    27/04/2026) já está no dicionário, na descrição de
    Mov_Rh_Processo_Trabalhista.ID_Processo, com os dois casos: 5 na
    origem judicial e 4 ou 8 na Justiça Comum. Não há o que ajustar.
-   O cargo e o local de trabalho do S-2500 existem em
    Mov_Rh_Processo_Trabalhista_Contrato. Faltam as regras de
    obrigatoriedade com data, que hoje estão descritas de forma vaga
    ("posterior à regra do leiaute").
-   O limite de horas do tempo parcial é regra do S-2200 e do S-2206
    (campo qtdHrsSem do horário contratual). O dicionário só tem o
    Tempo_Parcial do S-2500, que não leva horas. O horário contratual do
    S-2200 não está modelado, e por isso a regra não tem onde ser
    aplicada.
-   O salário do colaborador (Cad_Participante_Historico_Salario, Fase
    0) é só um número, sem a unidade. O S-2200 e o S-2206 exigem o campo
    undSalFixo (1 por hora, 2 por dia, 3 por semana, 4 por quinzena, 5
    por mês, 6 por tarefa e 7 salário exclusivamente variável). Sem ele,
    a Folha atende o mensalista por convenção implícita, mas não declara
    o horista; o dicionário só tem a unidade no S-2500
    (Mov_Rh_Processo_Trabalhista_Remuneracao.Unidade_Salario_Fixo).

A tabela mostra o resultado da conferência para as nove mudanças, e o
que este documento propõe em cada uma.

  -------------------------------- -------------------- ------------------------------------------ ----------------------------------------
  **Mudança**                      **Vigência**         **Situação encontrada**                    **Ajuste proposto**

  **infoMesmoMtv no S-2230**       *2026-10-26*         *A ficha de evento é genérica e não guarda *Dois campos novos em
  (afastamento pela mesma doença,                       o motivo de afastamento (Tabela 18).*      Mov_Rh_Ficha_Evento e um domínio novo
  dentro de 60 dias)                                                                               (seção 3.1).*

  **infoCota no S-2200 e no        *2026-10-26*         *Nunca foi modelado.*                      *Nenhum.*
  S-2205** (cota PCD)

  **Cargo e CBO no S-2500**        *2026-10-26*         *Os campos existem; a regra não traz a     *Regra datada na descrição dos campos
                                                        data.*                                     (seção 3.3).*

  **Local de trabalho no S-2500**  *2026-10-26*         *Os campos existem; falta a regra por      *Regra datada por categoria (seção
                                                        categoria.*                                3.3).*

  **14º algarismo do processo no   *2026-04-27*         *Já está no dicionário.*                   *Nenhum.*
  S-2500**

  **Limite de horas do tempo       *2026-11-23*         *O horário contratual não está modelado.*  *Entidade nova,
  parcial no S-2200 e no S-2206**                                                                  Cad_Vinculo_Horario_Contratual (seção
                                                                                                   3.2).*

  **Salário-paternidade**          *2026-12-01 para as  *O dicionário já prevê os códigos de       *Cargas e regras, sem estrutura nova
  (codIncCP 23, 24, 27 e 28;       naturezas; 2027-01   incidência; faltam as naturezas e as       (seção 3.4).*
  natRubr 4052, 4053, 9928 e 9929; para o vrSalPat*     regras.*
  vrSalPat)

  **Unidade de pagamento do        *já exigida; sem     *Cad_Participante_Historico_Salario guarda *Dois campos novos na Fase 0 e regras de
  salário** (undSalFixo no S-2200  data nova*           só o valor, sem a unidade.*                cálculo do horista (seção 3.5).*
  e no S-2206, e dscSalVar)

  **PIS/Pasep sobre a folha**      *desde 2025-01*      *O S-1000 tem o indicador (Bloco 4); a     *Tributo novo na tabela de incidência e
  (codIncPisPasep no S-1010)                            rubrica não tem o código.*                 campo novo na verba (seção 3.4).*
  -------------------------------- -------------------- ------------------------------------------ ----------------------------------------

2\. Fase 0 --- Revisão 48

A Fase 0 ganha dois campos no histórico salarial e o que é domínio ou
carga. Nenhuma entidade nova.

  ---------------------------- ------------------------------------------------------------------ ------------------------------
  **Onde**                     **O que muda**                                                     **Observação**

  **Cad_Participante_Historico_Salario**Dois campos novos: Unidade_Pagamento {hora, dia, semana, quinzena,*Entidade que já existe na
                               mes, tarefa, nao_aplicavel} e Descricao_Salario_Variavel (seção    Fase 0.*
                               3.5). Mudam com a mesma vigência do valor.

  **Cad_Classe_Sistema**       Domínio novo motivo_afastamento_esocial: os motivos de afastamento *Domínio, porque é só código e
                               da Tabela 18 do eSocial (codMotAfast). Os motivos 01 (acidente ou  descrição.*
                               doença do trabalho) e 03 (acidente ou doença não relacionada ao
                               trabalho) são os que acionam o infoMesmoMtv.

  **Cad_Tabela_Oficial**       Entrada nova esocial_tabela_18 (motivos de afastamento, com início *Cargas pelo mecanismo
                               e fim de vigência por motivo). Na carga, os motivos 18 e 20 têm    existente.*
                               fim de vigência em 31/12/2026, segundo o Anexo I. Carga das
                               naturezas de rubrica 4052 e 4053 (salário-paternidade) e 9928 e
                               9929 (informativas do salário-paternidade pago pela Previdência),
                               todas com início em 01/12/2026, no domínio
                               natureza_rubrica_esocial (Tabela 03).
  ---------------------------- ------------------------------------------------------------------ ------------------------------

3\. Folha & RH --- Revisão 19

3.1. Afastamento pela mesma doença (S-2230)

O S-2230 informa o afastamento temporário do trabalhador. A partir de
26/10/2026, o campo infoMesmoMtv indica se o afastamento decorre da
mesma doença que gerou os afastamentos anteriores dentro de 60 dias. O
dicionário registra o afastamento na ficha do colaborador
(Mov_Rh_Ficha_Evento), com um tipo de evento que aponta para o S-2230,
mas guarda o detalhamento em texto livre ("sem campos estruturados
dedicados por tipo") e não guarda o motivo da Tabela 18. Como a regra
depende do motivo, ele passa a ser um campo.

Campos novos em Mov_Rh_Ficha_Evento:

  --------------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                               **Tipo lógico**                        **Descrição / regra**

  **ID_Motivo_Afastamento_Esocial**       *referência (Cad_Classe_Sistema,       codMotAfast. Obrigatório quando o tipo do
                                          domínio = motivo_afastamento_esocial,  evento aponta para o S-2230. A ficha continua
                                          opcional)*                             aceitando eventos sem motivo para os tipos que
                                                                                 não vão ao eSocial.

  **Mesma_Doenca_Afastamento_Anterior**   *booleano, opcional*                   infoMesmoMtv: o afastamento decorre da mesma
                                                                                 doença que gerou o afastamento anterior. Se
                                                                                 Data_Evento é igual ou posterior a 26/10/2026,
                                                                                 o campo é obrigatório e exclusivo quando o
                                                                                 motivo é 01 ou 03 e existe, no mesmo vínculo,
                                                                                 outro afastamento anterior com o mesmo motivo
                                                                                 dentro de 60 dias. Em qualquer outro caso, não
                                                                                 é informado. É declaração do RH, e o sistema
                                                                                 só cobra o preenchimento e acusa o excesso.
  --------------------------------------- -------------------------------------- ----------------------------------------------

A busca do afastamento anterior é feita sobre a própria ficha: mesmo
vínculo, mesmo motivo e Data_Fim do anterior até 60 dias antes do
Data_Evento do novo. O leiaute não diz de onde os 60 dias são contados;
a premissa é do término do afastamento anterior até o início do novo
(P-38).

3.2. Horário contratual e limite de horas do tempo parcial (S-2200 e S-2206)

O S-2200 (admissão) e o S-2206 (alteração contratual) informam o horário
contratual: horas semanais, tipo de jornada, tempo parcial, horário
noturno e a descrição da jornada. O dicionário tem a escala do
colaborador (Cad_Rh_Escala, por dia da semana e turno), mas não tem esse
conjunto de dados contratuais, e a NT cria regras sobre ele a partir de
23/11/2026. A proposta é uma entidade com vigência, pelo mesmo padrão de
Cad_Vinculo_Lotacao: o S-2200 abre a primeira linha e cada S-2206 abre
uma nova, e o histórico do contrato fica de graça.

Cad_Vinculo_Horario_Contratual

Nova na revisão 19 (Bloco de ajustes da Folha). O horário contratual de
um vínculo, por vigência, como o S-2200 e o S-2206 o informam.

*Vigência: sim.*

  ------------------------ -------------------------------------- ----------------------------------------------
  **Campo**                **Tipo lógico**                        **Descrição / regra**

  **ID_Vinculo_Horario**   *identificador*                        ---

  **ID_Vinculo**           *referência (Cad_Vinculo_Emprego)*     ---

  **Horas_Semanais**       *número, opcional*                     qtdHrsSem: quantidade média de horas da
                                                                  jornada semanal (até 4 dígitos, 2 decimais).
                                                                  Obrigatório quando a categoria é diferente de
                                                                  111 (intermitente); se informado, maior que
                                                                  zero. Pode ser sugerido pela soma da escala
                                                                  (Cad_Rh_Escala e Cad_Rh_Turno), mas o valor
                                                                  contratual é o que vale.

  **Tipo_Jornada**         *enumeração {doze_por_trinta_e_seis,   tpJornada, valores 2 a 7 e 9. Obrigatório.
                           folga_variavel, folga_fixa_domingo,
                           folga_fixa_exceto_domingo,
                           folga_fixa_outro_dia_com_domingo_periodico,
                           turno_ininterrupto_revezamento,
                           demais}*

  **Tempo_Parcial**        *enumeração {nao_e_tempo_parcial,      tmpParc, valores 0 a 3, como em
                           ate_25_horas, ate_30_horas,            Mov_Rh_Processo_Trabalhista_Contrato. O código
                           ate_26_horas}*                         1 só vale na categoria 104; os códigos 2 e 3
                                                                  não valem na 104.

  **Horario_Noturno**      *booleano, opcional*                   horNoturno: a jornada semanal tem horário
                                                                  noturno, no todo ou em parte. Obrigatório
                                                                  quando a categoria é diferente de 111.

  **Descricao_Jornada**    *texto (999)*                          dscJorn: os dias da semana e os horários
                                                                  contratuais (entrada, saída e intervalos).
                                                                  Obrigatório. Pode ser gerado a partir da
                                                                  escala.

  **Vigencia_Inicio**      *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                                 Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida: 31/12/9999
                                                                  quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*                      Por que esta versão foi criada.
  ------------------------ -------------------------------------- ----------------------------------------------

Regras datadas, validadas pelo motor de regras antes do envio. A data de
referência é a maior entre a admissão e a transferência (S-2200), ou a
data da alteração (S-2206), que é o Vigencia_Inicio da linha:

-   A partir de 23/11/2026, se Tempo_Parcial = ate_25_horas,
    Horas_Semanais não passa de 25; se ate_30_horas, não passa de 30; se
    ate_26_horas, não passa de 26.
-   A partir de 23/11/2026, se Tipo_Jornada = doze_por_trinta_e_seis (12
    x 36), Tempo_Parcial tem de ser nao_e_tempo_parcial.
-   Antes de 23/11/2026, valem só as regras que já existiam (o código 1
    só na categoria 104, os códigos 2 e 3 nunca na 104).

O Tempo_Parcial do S-2500 (Mov_Rh_Processo_Trabalhista_Contrato) não
muda: o S-2500 não leva horas semanais, e a NT não cria regra de horas
para ele.

3.3. Cargo e local de trabalho do S-2500

Mov_Rh_Processo_Trabalhista_Contrato já tem os campos. O ajuste é só nas
regras, que passam a constar na descrição de cada campo, com as datas e
as categorias do leiaute. Elas só se aplicam quando o grupo infoCompl é
enviado, isto é, quando o vínculo não foi declarado ao eSocial
(Vinculo_Informado_Esocial = falso), como o dicionário já registra.

  -------------------------------------- ----------------------------------------------------------------------------------------------------
  **Campo**                              **Regra nova ou corrigida**

  **Nome_Cargo** (nmCargo)               *Obrigatório quando a categoria é diferente de 901, 903, 904 e 906 e (Data_Sentenca_Acordo, na
                                         origem judicial e na Justiça Comum, ou a data do acordo na CCP/Ninter) é igual ou posterior a
                                         26/10/2026. Substitui "posterior à regra do leiaute".*

  **ID_Cbo** (codCBO)                    *Obrigatório quando a categoria é diferente de 901, 903, 904 e 906, sem limite de data.*

  **Grupo do local de trabalho**         *Obrigatório quando a categoria é 1XX, 301, 302, 303, 306, 307, 309, 310, 312 ou 314 e
  (Tipo_Inscricao_Local_Trabalho,        Data_Admissao_Reconhecida é igual ou posterior a 26/10/2026; ou quando a categoria é 2XX, 304, 305,
  Numero_Inscricao_Local_Trabalho,       4XX, 721, 722, 723, 731, 734, 738, 761, 771, 901, 902 ou 906 e Data_Inicio_Tsve é igual ou posterior
  Descricao_Complemento_Local_Trabalho e a 26/10/2026. Proibido nas mesmas categorias com data anterior. Não informado nas demais.*
  ID_Endereco_Trabalho_Temporario)

  **Local de trabalho geral**            *Não informado na categoria 104; obrigatório nas demais categorias do grupo.*
  (Tipo_Inscricao_Local_Trabalho e
  Numero_Inscricao_Local_Trabalho)
  -------------------------------------- ----------------------------------------------------------------------------------------------------

3.4. Salário-paternidade e PIS/Pasep sobre a folha

Salário-paternidade. O dicionário já prevê, em Cad_Rh_Codigo_Incidencia,
os novos códigos de incidência previdenciária (revisão 16). O leiaute
traz os códigos 23 e 24 (salário-paternidade mensal e do 13º, pago pelo
empregador) e 27 e 28 (pago pelo INSS). As naturezas de rubrica 4052 e
4053 (salário-paternidade pago pelo empregador ou órgão público) e 9928
e 9929 (informativas, pago pela Previdência) começam em 01/12/2026, pelo
Anexo I. O leiaute relaciona o salário-paternidade (tpValor 33 do
S-5001) às rubricas com o código 23 ou 24, ou com a natureza 4052 ou
4053 e o código 9X. Nada disso exige estrutura nova: são cargas em
Cad_Rh_Codigo_Incidencia (quatro linhas novas) e em
natureza_rubrica_esocial (Fase 0, seção 2). O valor devolvido no S-5011
(vrSalPat, a partir de 2027-01) fica no XML guardado, no mesmo critério
que o Bloco 5 adotou para as bases por categoria.

Datas. As naturezas começam em 01/12/2026 (Anexo I), e a devolução do
vrSalPat começa com o período de apuração 2027-01 (leiaute). A revisão
16 do dicionário registra 14/12/2026 como início dos novos códigos de
incidência previdenciária, e não consegui confirmar esse dia nos
arquivos que tenho (a nota técnica em si não veio no pacote). Proponho
usar 14/12/2026 como Vigencia_Inicio dos quatro códigos, que é o mais
restritivo, e confirmar (P-39).

PIS/Pasep sobre a folha. O S-1010 tem o campo codIncPisPasep (valores
00, 11, 12, 91 e 92), usado quando o empregador tem indTribFolhaPisPasep
= S no S-1000, e o S-5011 devolve as bases de PIS/Pasep (basesPisPasep)
para períodos de apuração a partir de 2025-01 e calcula os códigos de
receita 8301-02 e 8301-22 sobre elas. Esses dois códigos precisam
constar da carga de Cad_Codigo_Receita (Bloco 5), o que se confere na
carga. O Bloco 4 modelou o indicador
(Cad_Rh_Empregador_Esocial.Tributa_Folha_Pis_Pasep), e o Bloco 5, o
retorno (Mov_Esocial_Retorno_Base_Pis_Pasep). A rubrica, porém, não tem
o código. Atenção: o leiaute presume o valor 00 quando o campo não é
informado, o que faria uma rubrica esquecida entrar com base zero, sem
aviso.

Alterações:

  ------------------------------------ ----------------------------------------------------------------------------------------------------
  **Entidade**                         **O que muda**

  **Cad_Rh_Codigo_Incidencia**         *Tributo ganha o valor pis_pasep, com os códigos 00, 11, 12, 91 e 92. Os códigos 91 e 92 (incidência
                                       suspensa por decisão judicial) só valem com o grupo de processo (Cad_Processo, Fase 8). Quatro
                                       linhas novas de contribuicao_previdenciaria: 23, 24, 27 e 28.*

  **Cad_Rh_Verba**                     *Campo novo ID_Incidencia_Pis_Pasep (referência a Cad_Rh_Codigo_Incidencia, tributo = pis_pasep,
                                       opcional): codIncPisPasep. Obrigatório de forma explícita quando o empregador vigente tem
                                       Tributa_Folha_Pis_Pasep verdadeiro, para a rubrica nunca assumir 00 por omissão. Vazio nos demais
                                       casos.*
  ------------------------------------ ----------------------------------------------------------------------------------------------------

3.5. Mensalista e horista (unidade de pagamento do salário)

A Mlegate tem empregados nos dois modelos: o mensalista, com valor fixo
por mês, e o horista, pago por hora. O dicionário calcula a folha por
verbas com fórmula (Cad_Rh_Verba.Formula) e guarda o salário do
colaborador em Cad_Participante_Historico_Salario, com vigência, step da
tabela salarial e origem da alteração. O que falta é dizer a unidade em
que o Valor_Salario é expresso. Sem isso, o horista só funciona se
alguém escrever uma fórmula que presuma "por hora", sem campo que a
sustente, e o S-2200 e o S-2206 não podem ser montados corretamente,
porque o campo undSalFixo é obrigatório.

Campos novos em Cad_Participante_Historico_Salario (Fase 0):

  -------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                        **Tipo lógico**                        **Descrição / regra**

  **Unidade_Pagamento**            *enumeração {hora, dia, semana,        undSalFixo, valores 1 a 7 nesta ordem (por
                                   quinzena, mes, tarefa, nao_aplicavel}* hora, por dia, por semana, por quinzena, por
                                                                          mês, por tarefa, não aplicável --- salário
                                                                          exclusivamente variável). Obrigatório. Muda
                                                                          com a mesma vigência do Valor_Salario. Quando
                                                                          é nao_aplicavel, o Valor_Salario é zero (regra
                                                                          do leiaute para o vrSalFx).

  **Descricao_Salario_Variavel**   *texto (999), opcional*                dscSalVar: a descrição do salário por tarefa
                                                                          ou variável e de como é calculado (por
                                                                          exemplo, comissão de 10% sobre as vendas).
                                                                          Obrigatório quando Unidade_Pagamento é tarefa
                                                                          ou nao_aplicavel.
  -------------------------------- -------------------------------------- ----------------------------------------------

Migração: todo Valor_Salario existente assume a unidade mes. Como a
Mlegate tem horistas, o RH precisa indicar, vínculo a vínculo, quais são
horistas (e quais usam as demais unidades) antes do primeiro envio do
S-2200 ou do S-2206 depois da consolidação (P-41).

Regras de cálculo, que são de aplicação e não de estrutura:

-   Mensalista (Unidade_Pagamento = mes): o salário-base entra como
    valor fixo da competência. O Valor_Salario não é multiplicado por
    horas.
-   Horista (Unidade_Pagamento = hora): o salário-base é Valor_Salario
    multiplicado pelas horas pagas na competência. A Quantidade do
    Mov_Rh_Folha_Item (já existente) leva as horas, vindas de
    Mov_Rh_Ponto e do banco de horas, e o Valor é o resultado. O
    descanso semanal remunerado do horista e o divisor do valor-hora
    ficam para definição com o RH e o contador (P-42).
-   Mensalista que faz hora extra ou tem desconto por falta em horas: o
    valor-hora é derivado do salário mensal e das horas contratuais
    (Cad_Vinculo_Horario_Contratual.Horas_Semanais, seção 3.2). O
    divisor é parâmetro (P-42).
-   Dia, semana e quinzena seguem o mesmo princípio: a unidade diz por
    que o Valor_Salario é multiplicado, e a Quantidade leva dias,
    semanas ou quinzenas.

Campo novo em Mov_Rh_Folha_Item, para o S-1200 de horista e de hora
extra:

  ------------------- -------------------------------------- ----------------------------------------------
  **Campo**           **Tipo lógico**                        **Descrição / regra**

  **Fator_Rubrica**   *número, opcional*                     fatorRubr: o fator ou percentual da rubrica,
                                                             quando necessário (por exemplo, 50 para o
                                                             adicional de 50% de hora extra). Maior que
                                                             zero. A Quantidade, que já existe, é o qtdRubr
                                                             (horas, dias ou outra referência), também
                                                             maior que zero quando informada.
  ------------------- -------------------------------------- ----------------------------------------------

A conferência não encontrou campo equivalente ao fatorRubr no dicionário
da Folha. O Mov_Rh_Folha_Item.Quantidade já cobre o qtdRubr.

4\. Regras Datadas

Todas as regras abaixo são validadas pelo motor de regras antes do
envio, junto com a validação de esquema, e entram na descrição de cada
campo, como no S-1000 do Bloco 4. Nenhuma depende de código: a data de
cada uma é parâmetro.

  ---------------------------------------------------------- -------------------- ---------------------------------------- --------------
  **Regra**                                                  **Vigência**         **Campos**                               **Evento**

  **infoMesmoMtv** obrigatório e exclusivo quando o motivo é *Data_Evento >=      *Mov_Rh_Ficha_Evento*                    *S-2230*
  01 ou 03 e há afastamento anterior com o mesmo motivo      2026-10-26*
  dentro de 60 dias

  **Cargo (nmCargo)** obrigatório fora das categorias 901,   *sentença ou acordo  *Mov_Rh_Processo_Trabalhista_Contrato*   *S-2500*
  903, 904 e 906                                             >= 2026-10-26*

  **CBO** obrigatório fora das categorias 901, 903, 904 e    *sem data*           *Mov_Rh_Processo_Trabalhista_Contrato*   *S-2500*
  906

  **Local de trabalho** obrigatório, proibido ou não         *admissão ou início  *Mov_Rh_Processo_Trabalhista_Contrato*   *S-2500*
  informado, por categoria                                   >= 2026-10-26*

  **Horas semanais** limitadas a 25, 30 ou 26 conforme o     *>= 2026-11-23*      *Cad_Vinculo_Horario_Contratual*         *S-2200 e
  tempo parcial                                                                                                            S-2206*

  **Jornada 12 x 36** não pode ser tempo parcial             *>= 2026-11-23*      *Cad_Vinculo_Horario_Contratual*         *S-2200 e
                                                                                                                           S-2206*

  **undSalFixo** obrigatório; valor zero quando é 7;         *sem data (já        *Cad_Participante_Historico_Salario*     *S-2200 e
  dscSalVar obrigatório quando é 6 ou 7                      exigido)*                                                     S-2206*

  **qtdRubr e fatorRubr** maiores que zero quando informados *sem data (já        *Mov_Rh_Folha_Item*                      *S-1200*
                                                             exigido)*

  **codIncPisPasep** explícito quando o empregador tributa a *desde 2025-01*      *Cad_Rh_Verba*                           *S-1010*
  folha

  **Códigos 23, 24, 27 e 28** de incidência previdenciária   *a partir de         *Cad_Rh_Codigo_Incidencia*               *S-1010*
                                                             2026-12-14 (P-39)*
  ---------------------------------------------------------- -------------------- ---------------------------------------- --------------

5\. Correções, Desvios e Limitações

-   Correção da minha lista anterior: o infoCota e o 14º algarismo do
    processo não precisavam de ajuste, e o limite de horas do tempo
    parcial não era um ajuste de regra, mas de estrutura. A lista da
    P-28 e do capítulo 14 do relatório de validação foi atualizada.
-   Desvio: uma entidade nova, Cad_Vinculo_Horario_Contratual, que o
    dicionário não tinha. A alternativa seria não modelar o horário
    contratual e deixar a regra de horas para o momento em que o S-2200
    for desenhado. Escolhi modelar agora porque a regra entra em vigor
    em 23/11/2026, e a entidade serve ao S-2200 e ao S-2206.
-   Limitação: o salário-paternidade é tratado só como carga e regra. O
    dicionário não calcula o benefício, e o S-5001 (bases por
    trabalhador) continua não modelado.
-   Limitação: as regras de cálculo do horista (divisor do valor-hora,
    descanso semanal remunerado, horas pagas) são de aplicação e não
    ficam no dicionário. O desenho só garante o campo que as sustenta e
    a Quantidade que já existia (P-42).
-   Limitação: não conferi as regras do S-2200 para a categoria
    intermitente (111), que pode combinar com o pagamento por hora. As
    regras de horas já desenhadas na seção 3.2 não se aplicam a ela.
-   Limitação: a Tabela 18 completa entra por carga. Os motivos 18 e 20
    têm fim de vigência em 31/12/2026 e deixam de ser aceitos depois
    dessa data.

6\. Pontos em Aberto e Premissas, Salvo Objeção

-   Contagem dos 60 dias do infoMesmoMtv (P-38): do término do
    afastamento anterior até o início do novo. O leiaute não esclarece.
    A confirmar com o RH.
-   Data dos códigos 23, 24, 27 e 28 (P-39): o dicionário (revisão 16)
    diz 14/12/2026, e as naturezas do Anexo I começam em 01/12/2026.
    Proponho a data mais restritiva até confirmar com a nota técnica.
-   Salário-paternidade na DCTFWeb (P-40): o Bloco 5 modelou as deduções
    de salário-família e de salário-maternidade
    (Mov_Dctfweb_Vinculacao). Não sei se a DCTFWeb passará a trazer uma
    dedução de salário-paternidade a partir de 2027-01. Se trouxer, o
    tipo de vinculação ganha um valor novo. A confirmar com o primeiro
    XML do período.
-   Horas semanais: a sugestão de preenchimento pela escala é uma
    conveniência. Se a soma da escala diferir do valor contratual, o
    sistema avisa, mas não impede.
-   Migração da unidade (P-41): todo salário existente assume a unidade
    mes, e o RH confirma quais vínculos são horistas antes do primeiro
    S-2200 ou S-2206 depois da consolidação. Se houver horista migrado
    como mês, o S-2200 sai com o valor mensal declarado errado.
-   Regras de cálculo do horista (P-42): o divisor do valor-hora do
    mensalista, o descanso semanal remunerado do horista e a origem das
    horas pagas precisam ser definidos com o RH e o contador. Não
    verifiquei como o motor de verbas trata essas regras hoje.
-   Prazo: as regras de 26/10/2026 e de 23/11/2026 precisam estar em
    vigor antes das datas. A aprovação deste documento, e o comando
    "consolidar", são o que as coloca no dicionário.

7\. Documentos Afetados

  ------------------------------ ---------------------------------------------------------------------------------- ------------------
  **Documento**                  **O que muda**                                                                     **Efeito**

  **Fase 0 --- Dicionário de     Cad_Participante_Historico_Salario: Unidade_Pagamento e                            *Revisão 48*
  Dados**                        Descricao_Salario_Variavel; domínio motivo_afastamento_esocial em
                                 Cad_Classe_Sistema; entrada esocial_tabela_18 e cargas das naturezas 4052, 4053,
                                 9928 e 9929 em Cad_Tabela_Oficial.

  **Folha & RH**                 Mov_Rh_Ficha_Evento: dois campos novos. Cad_Vinculo_Horario_Contratual: entidade   *Revisão 19*
                                 nova. Mov_Rh_Processo_Trabalhista_Contrato: regras de cargo, CBO e local.
                                 Cad_Rh_Codigo_Incidencia: tributo pis_pasep e quatro códigos novos. Cad_Rh_Verba:
                                 ID_Incidencia_Pis_Pasep. Mov_Rh_Folha_Item: Fator_Rubrica.

  **Modelo entidade-relacional** Cad_Vinculo_Horario_Contratual (entidade nova) e os campos novos em                *Regerado*
                                 Mov_Rh_Ficha_Evento, Cad_Rh_Verba, Mov_Rh_Folha_Item e
                                 Cad_Participante_Historico_Salario; contagens e índice regerados.

  **Demais módulos**             ---                                                                                *Sem alteração*
  ------------------------------ ---------------------------------------------------------------------------------- ------------------

## Documento 30: Revisão Final Cruzada do Dicionário — Documento 30

*Origem: documento 30 (`30-Revisao-Final-Cruzada`).*

*Verificações adicionais sobre o modelo consolidado até a Fase 0 revisão 49 (Folha & RH 20, Contabilidade & Fiscal 20, CRM & Vendas 15, Portal do Cliente 3). Relatório de achados; não altera o dicionário. Documento de controle da equipe.*

Mlegate · Alberto Beyeler · Outubro de 2026

**Situação em 04/10/2026.** Os sete achados abaixo foram aprovados por Alberto ("pode fazer de r-1 a r-7") e aplicados: Fase 0 revisão 50, Contabilidade & Fiscal 21, Compras 20, CRM & Vendas 16 e Produção 14. O texto abaixo é o relatório original; cada achado traz, ao final, o que foi feito. Dois diagnósticos precisaram de correção ao aplicar (R-3 e R-7). Números depois da aplicação: 1.417 campos de referência direta, 29 campos de referência genérica, nenhum campo com alvo alternativo, 118 domínios em Cad_Classe_Sistema (só area_rh sem campo próprio, por ser usado por referência genérica).

### 1. Escopo e método

Os scripts originais de geração não estavam disponíveis; esta revisão foi feita por programas novos que leem os arquivos Markdown do dicionário (539 entidades, 1417 campos de referência direta, 4963 campos). Além da auditoria de nomenclatura (documento 29), foram verificados: domínios de Cad_Classe_Sistema, enumerações repetidas, referências genéricas, tipos de código, chaves estrangeiras para versão, campos compostos, ciclos de chaves estrangeiras, cadastros sem uso, referências da Fase 0 para os módulos, cadastros de janela de vigência que outras entidades referenciam e alvos alternativos ("A ou B"). Foram lidos só os Markdown; os Word não entram.

### 2. Resumo

| Verificação | Resultado |
|---|---|
| Domínios usados em Cad_Classe_Sistema e não definidos no enum | 0 de 117 usados |
| Domínios definidos no enum e nunca usados por um campo | 4 (area_rh); 2 são achados (R-1, R-2) e 2 são uso por referência genérica ou texto (R-3 e nota 4.1) |
| Campo de referência a domínio sem o rótulo "domínio =" | 1 (R-3) |
| Referências genéricas sem campo que diga o alvo | 1 de 29 (R-4) |
| Chaves estrangeiras apontando para a chave da versão | 0 |
| Campos de código declarados como número | 0 (3 contadores de inventário são números de verdade) |
| Campos compostos (lista em texto) | 0 |
| Ciclos de chaves estrangeiras | 4, todos com pelo menos uma ponta opcional (nenhum impede gravar) |
| Autorreferências (hierarquias) | 30 entidades |
| Entidades de janela de vigência referenciadas por outras | 11 (R-5) |
| Referências da Fase 0 para entidades de módulos | 15 (R-6) |
| Campos de referência com alvo alternativo ("A ou B") | 11 (R-7) |

### 3. Achados que pedem decisão

Nenhum bloqueia a implementação. Cada um traz uma recomendação; nada é alterado sem o seu "consolidar".

#### R-1. Domínio "outro" em Cad_Classe_Sistema.Dominio

A lista de domínios tem um valor literalmente chamado `outro`, entre `tipo_beneficio_rh` e `tipo_item_sped`. Nenhum campo o usa e nenhum texto o descreve; parece resíduo de edição. **Recomendação:** remover da lista.

**Aplicado (04/10/2026).** Valor `outro` removido de Cad_Classe_Sistema.Dominio (Fase 0 revisão 50).

#### R-2. Domínio natureza_conta sem uso

O domínio está na lista, mas Cad_Conta_Contabil.Natureza é uma enumeração inline (ativo, passivo, patrimonio_liquido, receita, despesa, custo, compensacao, outras), consolidada no Bloco 2. Nenhum campo referencia o domínio. **Recomendação:** remover da lista e manter a enumeração inline, que é a regra da Fase 0 para listas pequenas e fechadas. Migrar o campo para o domínio é possível, mas ficaria com dois lugares para o mesmo conjunto.

**Aplicado (04/10/2026).** Valor `natureza_conta` removido do mesmo enum; Cad_Conta_Contabil.Natureza continua enumeração inline.

#### R-3. Cad_Rh_Beneficio.ID_Tipo_Beneficio sem o rótulo de domínio

O tipo está escrito como `referência (Cad_Classe_Sistema, tipo_beneficio_rh)`, sem "domínio =", ao contrário dos outros 115 campos. A ferramenta que gera o modelo ER não mostra a condição por isso. **Recomendação:** acrescentar "domínio =" (só texto).

**Aplicado (04/10/2026), com diagnóstico corrigido.** O texto já dizia "domínio =" (estava na linha de baixo da célula). O defeito era de layout: a linha da tabela estava deslocada, resultado do renomear para ID_Tipo_Beneficio, e a leitura automática perdia o rótulo. A linha foi realinhada, e pelo mesmo motivo outras cinco linhas renomeadas na correção anterior (ID_Cargo_Comercial, ID_Papel_Comissionado em duas tabelas, ID_Tipo_Valor_Inicial, ID_Tipo_Componente e ID_Estado). Nenhum texto mudou.

#### R-4. Mov_Credito_Fiscal_Aplicacao.ID_Periodo_Apuracao

O campo está declarado como "referência genérica", mas não tem campo-tipo irmão e a descrição fala em "mês/ano de referência". Hoje ele não aponta para nada definido. Duas saídas: (a) tipo `competência`, com o nome Competencia; (b) referência a Cad_Periodo_Fechamento (empresa, bloco e competência), que já existe na Fase 0. **Recomendação:** (a), por ser o que a descrição diz; se o consumo precisar ficar preso ao período fechado, (b).

**Aplicado (04/10/2026).** Opção (a): o campo passa a Competencia, tipo competência (Contabilidade & Fiscal revisão 21).

#### R-5. Entidades de janela de vigência referenciadas por outras

A Fase 0, seção 2.2, diz que o cadastro mestre referenciado tem identidade e versão, e que o histórico ou associação com vigência não tem identidade, porque cada linha já é um período. Onze entidades com vigência (191 no total, das quais 90 são mestres) são referenciadas e ficaram só como janela:

| Entidade | Referenciada por |
|---|---|
| Cad_Empresa_Responsavel | Mov_Mit_Apuracao.ID_Empresa_Responsavel_Crc |
| Cad_Empresa_Socio | Mov_Distribuicao_Lucro_Socio.ID_Socio; Cad_Empresa_Beneficiario_Final.ID_Socio_Intermediario |
| Cad_Presuncao_Acrescimo | Cad_Presuncao_Acrescimo_Periodo.ID_Presuncao_Acrescimo |
| Cad_Regra_Imobiliaria | Cad_Empreendimento_Imobiliario.ID_Regra_Imobiliaria; Cad_Regra_Imobiliaria_Composicao.ID_Regra_Imobiliaria; Mov_Apuracao_Imobiliaria.ID_Regra_Imobiliaria; Cad_Locacao_Opcao.ID_Regra_Imobiliaria |
| Cad_Regra_Imobiliaria_Composicao | Mov_Apuracao_Imobiliaria_Item.ID_Regra_Imobiliaria_Composicao |
| Cad_Deducao_Imobiliaria_Fator | Mov_Empreendimento_Deducao.ID_Deducao_Fator |
| Mov_Rh_Processo_Trabalhista | Mov_Dctfweb_Declaracao.ID_Processo_Trabalhista; Mov_Rh_Processo_Trabalhista_Contrato.ID_Processo_Trabalhista; Mov_Rh_Processo_Trabalhista_Apuracao_Trabalhador.ID_Processo_Trabalhista |
| Cad_Rh_Pensao_Alimenticia | Mov_Rh_Processo_Trabalhista_Pensao.ID_Pensao; Cad_Rh_Pensao_Alimenticia.ID_Pensao_Origem |
| Mov_Processo_Juizo | Mov_Rh_Processo_Trabalhista.ID_Juizo_Decisao; Mov_Processo_Juizo.ID_Juizo_Anterior; Mov_Processo_Pericia.ID_Juizo |
| Mov_Processo_Prognostico | Mov_Apuracao_Decisao_Risco.ID_Prognostico |
| Mov_Processo_Suspensao | Mov_Apuracao_Irpj_Csll.ID_Processo_Suspensao; Mov_Apuracao_Decisao_Risco.ID_Processo_Suspensao; Mov_Reinf_Suspensao.ID_Processo_Suspensao; Mov_Mit_Suspensao.ID_Processo_Suspensao (+8) |

Quatro delas são movimentações (Mov_), em que cada linha é um evento e a referência a uma linha específica é o esperado. Em Cad_Regra_Imobiliaria e Cad_Regra_Imobiliaria_Composicao o desenho diz de propósito que a composição herda a vigência da regra. **Recomendação:** aceitar as onze e registrar a exceção na seção 2.2 da Fase 0 ("janela referenciada pelas filhas, resolvida pelo período da própria filha"). A alternativa é promover as sete Cad_ a mestre (identidade e versão), o que cria 7 tabelas físicas a mais e exige decidir qual versão cada filha referencia.

**Aplicado (04/10/2026).** Exceção registrada na Fase 0, seção 2.2 (revisão 50). Nenhuma entidade promovida.

#### R-6. Fase 0 referencia módulos

Há 15 referências da Fase 0 para entidades de outros módulos (Folha & RH, Jurídico, Contabilidade & Fiscal e Gestão de Contratos); 6 são obrigatórias:

| Entidade da Fase 0 | Campo | Aponta para | Módulo | Obrigatória |
|---|---|---|---|---|
| Cad_Participante_Historico_Cargo | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Cargo | ID_Cargo | Cad_Rh_Cargo | Folha & RH | sim |
| Cad_Participante_Historico_Departamento | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Filial | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Salario | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Salario | ID_Step_Tabela_Salarial | Cad_Rh_Tabela_Salarial_Step | Folha & RH | não |
| Cad_Produto_Servico | ID_Cprb_Atividade | Cad_Cprb_Atividade | Contabilidade & Fiscal | não |
| Cad_Habilitacao_Regime_Especial | ID_Contrato | Cad_Gestao_Contrato | Gestão de Contratos | não |
| Cad_Filial | ID_Categoria_Sindical_Padrao | Cad_Rh_Categoria_Sindical | Folha & RH | não |
| Cad_Empresa_Responsavel | ID_Ato_Societario | Mov_Ato_Societario | Jurídico | não |
| Cad_Empresa_Responsavel | ID_Procuracao | Cad_Procuracao | Jurídico | não |
| Cad_Empresa_Socio | ID_Ato_Societario | Mov_Ato_Societario | Jurídico | não |
| Mov_Pre_Cadastro_Conversao | ID_Vaga_Candidato | Mov_Rh_Vaga_Candidato | Folha & RH | não |
| Cad_Documento_Retencao | ID_Processo | Cad_Processo | Jurídico | não |
| Cad_Obra | ID_Contrato | Cad_Gestao_Contrato | Gestão de Contratos | sim |

Não é erro, mas a Fase 0 não pode ser entregue sozinha e completa: as cinco entidades com referência obrigatória (Cad_Participante_Historico_Cargo, _Departamento, _Filial, _Salario e Cad_Obra) só podem existir junto com Folha & RH e Gestão de Contratos. O plano de implementação (documento 31) as coloca fisicamente nessas ondas, sem mudar o dicionário. **Recomendação:** manter no dicionário e tratar no plano.

**Aplicado (04/10/2026).** Sem mudança no dicionário; tratado no documento 31.

#### R-7. Campos com alvo alternativo

Onze campos apontam para uma entre duas entidades: ID_Proponente (Mov_Cotacao_Proposta) e ID_Solicitante (Mov_Cotacao_Venda), para Cad_Participante ou Cad_Pre_Cadastro; e ID_Valor, em nove entidades de Produção, para Cad_Dimensao_Contabil_Valor ou Cad_Area_Producao. Um banco relacional não faz chave estrangeira para duas tabelas na mesma coluna. **Recomendação** (muda o dicionário, só com o seu "consolidar"): duas colunas opcionais, cada uma com a sua chave estrangeira, e uma regra de que exatamente uma é preenchida. Até lá, o DDL do documento 31 cria esses onze campos sem chave estrangeira.

**Aplicado (04/10/2026), com solução mais simples que a recomendada.** A análise ao aplicar mostrou que a premissa estava errada. (a) ID_Proponente (Compras revisão 20) e ID_Solicitante (CRM & Vendas revisão 16) já têm o campo-tipo irmão e já eram descritos como o padrão de referência genérica da Fase 0; passam a ser declarados como referência genérica, sem mudar a estrutura. (b) Os nove ID_Valor de Produção (revisão 14) não tinham dois alvos: Cad_Area_Producao é extensão de Cad_Dimensao_Contabil_Valor e as duas compartilham a chave primária, e em todos os nove campos o valor é uma área; o tipo passa a referência (Cad_Area_Producao). A proposta de duas colunas com uma só preenchida não foi necessária.

### 4. Verificações sem achado

#### 4.1. Domínios

Dos 118 domínios do enum, 117 são usados por algum campo de referência; nenhum campo usa um domínio que não esteja no enum. `area_rh` não tem campo próprio porque é usado como valor de restrição em Cad_Usuario_Escopo, por referência genérica (Fase 0, seção 13), e como classificador de área na régua de aprovação.

#### 4.2. Ciclos de chaves estrangeiras

| Ciclo | Ponta opcional |
|---|---|
| Cad_Vinculo_Emprego, Mov_Rh_Ficha_Evento | Cad_Vinculo_Emprego.ID_Evento_Ficha_Origem_Obito |
| Cad_Equipamento, Mov_Nota_Fiscal_Saida_Item, Mov_Ordem_Servico, Mov_Ordem_Servico_Item | Mov_Nota_Fiscal_Saida_Item.ID_Ordem_Servico_Item |
| Mov_Processo_Andamento, Mov_Processo_Juizo, Mov_Processo_Pericia | Mov_Processo_Juizo.ID_Andamento_Origem; Mov_Processo_Andamento.ID_Pericia; Mov_Processo_Pericia.ID_Juizo |
| Mov_Gestao_Contrato_Entregavel, Mov_Gestao_Contrato_Medicao | Mov_Gestao_Contrato_Medicao.ID_Entregavel; Mov_Gestao_Contrato_Entregavel.ID_Medicao |

Em todos os ciclos dá para gravar um registro de cada vez, sem que um exija o outro já existir. Cad_Equipamento exige a nota de saída que o vendeu porque, pelo desenho, a unidade só nasce depois da venda.

#### 4.3. Outros

Autorreferências em 30 entidades (hierarquias de contas, participantes, classificação de mercadoria, dimensões, processos e outras). Nenhum campo de código é numérico. Nenhuma lista em texto separada por vírgula.

### 5. Informativos

**Enumerações repetidas.** 25 conjuntos de valores aparecem em mais de uma entidade. O maior é o tipo de sucessão (desmembramento, fusão, incorporação, novo_código), em 9 tabelas de sucessão. Seguem a regra da Fase 0 (listas pequenas e fechadas ficam inline); a regra de Alberto de não repetir cadastro vale para cadastros, não para listas de 3 a 6 valores. Nada a fazer; só não esquecer de mudar todas se um conjunto mudar.

**Cadastros sem nenhuma referência de entrada.** 126 entidades Cad_ não são referenciadas por outra; 101 são tabelas filhas, histórico ou versão (nascem de um pai e ninguém mais as referencia) e 25 são cadastros independentes, lidos pelo motor de regras ou por rotinas: Cad_Feriado, Cad_NCM_Imposto_Seletivo, Cad_Motor_Aprendizado_Parametro, Cad_Permissao, Cad_Banda_Aging, Cad_Redutor_Base_Dere, Cad_Obrigacao_Acessoria, Cad_Percentual_Presuncao, Cad_Redutor_Social_Imobiliario, Cad_Empreendimento_Parceiro, Cad_Contribuinte_Reinf, Cad_Rh_Politica_Retencao_Candidato, Cad_Rh_Parametro_Irrf, Cad_Rh_Escala, Cad_Rh_Politica_Ferias, Cad_Rh_Empregador_Esocial, Cad_Rh_Estabelecimento_Esocial, Cad_Rh_Lotacao_Terceiros, Cad_Vinculo_Lotacao, Cad_Vinculo_Horario_Contratual, Cad_Rh_Plano_Acao_Equidade, Cad_Rh_Salario_Minimo, Cad_Rh_Limite_Renda_Dependente_Irrf, Cad_Distribuicao_Lucro_Parametro, Cad_Lgpd_Parametro. São parâmetros e cadastros de consulta; nenhuma parece esquecida.

**Números do índice mestre antigo.** Duas diferenças de 1 continuam sem explicação (Contabilidade & Fiscal → Motores Transversais, 176 contra 177; Cad_Classe_Sistema referenciada 120 vezes contra 121) e os 28 campos de referência genérica contra os 21 do índice antigo, cujo critério não consegui reconstituir. Não afetam o modelo.

**Diagramas (P-19).** Os diagramas deste pacote foram feitos em Graphviz (imagens PNG) e não em Mermaid. Se a preferência da pendência P-19 for Mermaid, o gerador é trocado sem tocar no dicionário.
