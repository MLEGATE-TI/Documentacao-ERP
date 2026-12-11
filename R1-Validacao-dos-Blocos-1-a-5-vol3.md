# Registro de revisões e validações (R1), volume 3 de 5: documentos 20, 22

*Mlegate · ERP · 07/12/2026 · versão 2*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 5 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 3 de 5** do **R1**, com os documentos 20, 22. O índice abaixo lista só os relatórios **deste** volume. Os volumes anteriores trazem o resumo e o «Como usar».*

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| A. Validação dos blocos 1 a 5 | 20 | Validação do bloco 3: desenho | 205 |
| A. Validação dos blocos 1 a 5 | 22 | Histórico de decisões — Validação Geral, Bloco 3 (folha e jurídico) | 9 |

# 3. Os relatórios (continuação)

## Documento 20: Validação do bloco 3: desenho

*Origem: documento 20 (`20-Validacao-Bloco3-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 3**

**Desenho do Bloco 3 --- Folha e Jurídico**

*Tabelas progressivas, incidências e lotação do eSocial, dados pessoais,
processo trabalhista, o novo módulo Jurídico (processos, contingências,
garantias, societário, dividendos, LGPD, certificados e procurações),
contratos e guarda de documentos.*

Proposta para aprovação. Nada foi alterado nos documentos do dicionário;
a consolidação só acontece depois do comando "consolidar".

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 3 do Relatório de Validação Geral: os
achados V-30 a V-34 (folha e eSocial), J-02 a J-07 (jurídico), V-12 e
V-13 (processo e escopo de acesso, que dependiam do módulo Jurídico) e
os itens que o Bloco 2 remanejou para cá. O desenho parte do texto do
relatório 15 e do que a pesquisa deste bloco leu nos leiautes do eSocial
S-1.3, no Guia da EFD-Reinf, na Lei 15.270/2025, na Resolução CNJ
65/2008, no CPC 25 e na LGPD.

Decisões de Alberto aplicadas: (1) LGPD, certificados digitais,
procurações e o societário (atos, capital social, distribuição de lucros
e JCP) ficam no novo módulo Fase 8 --- Jurídico; Cad_Empresa_Socio e
Cad_Empresa_Responsavel continuam na Fase 0 e o Jurídico só as
referencia. (2) Cria-se o Cad_Usuario_Escopo genérico na Fase 0 e as
três estruturas paralelas de escopo (Estoque, Folha & RH e régua de
aprovação) deixam de existir como entidades vivas. (3) Dado sensível
ganha cadastro próprio (Cad_Dado_Sensivel) e uma permissão própria, "ver
dado sensível". (4) O processo trabalhista (S-2500 e S-2501) é modelado
por inteiro: contrato reconhecido, vínculo, desligamento, remuneração
por período de apuração, bases, FGTS e tributos decorrentes. Decisões
anteriores mantidas: D-1 (identidade mais versão nos cadastros mestres
referenciados), D-2 (a filial é um participante), D-3 opção B (processos
no módulo Jurídico) e D-4 (consolidar em três blocos).

Premissas de modelagem, as mesmas dos blocos anteriores: tabela oficial
só de código e descrição vira domínio de Cad_Classe_Sistema (já tem
vigência); tabela com atributos ou relações próprias vira entidade;
valor que a lei muda com o tempo (alíquota, limite, faixa, data de
corte) é linha com vigência ou parâmetro, nunca constante no código; e a
carga inicial de qualquer valor legal sai marcada como provisória até o
contador da Mlegate conferir.

Respostas de Alberto ao desenho: aprovou as cinco decisões da seção 11
como recomendadas (sexo e cor ou raça na extensão de pessoa física;
escopo sem linha = sem restrição; beneficiário final entra agora;
ID_Aprovador no escopo genérico; rótulo Fase 8). Acrescentou requisitos,
já incorporados: (a) os leiautes S-2500 e S-2501 são conferidos contra o
XSD oficial e os eventos passam por validação de esquema antes do envio
(seção 2.5); (b) os valores iniciais de INSS, IRRF e dividendos entram
como provisórios, com tela de validação pelo RH e pelo contador para
efetivar os dados (seção 5.3); (c) o processo pode passar por perícia,
com acompanhamento de perito, assistentes técnicos e fase (seção 4.7);
(d) as regras de uso de equipamentos da empresa entram junto da LGPD
(seção 7.2); (e) o acréscimo da LC 224/2025 é sempre calculado, e a
empresa decide, com registro, se cumpre ou assume o risco, se deposita
em juízo e se lança provisão (seções 4.2 e 4.6).

Nota sobre a confiança do texto: o que veio de norma que li inteira está
afirmado; o que veio de resumo de terceiros ou de leiaute que não
consegui baixar no formato oficial (tabelas de campos do S-2500 e do
S-2501, quantidade de códigos de cada tabela do eSocial, subcódigos do
DARF, resultado final das ADIs contra a LC 224) está marcado "não
confirmado" e listado na seção 11. Nesses pontos o desenho fixa a
estrutura, e o tamanho e os valores dos campos são conferidos contra o
leiaute oficial no momento da consolidação.

2\. Folha e eSocial (V-30 a V-34)

Cinco blocos de mudança em Folha & RH e na Fase 0: as tabelas
progressivas do INSS e do IRRF, a rubrica com as incidências oficiais, o
estabelecimento e a lotação tributária, os dados pessoais do trabalhador
e o processo trabalhista. Um sexto item recolhe as tabelas oficiais do
eSocial que viram domínio.

2.1. Tabelas progressivas do INSS e do IRRF (V-30)

Hoje só existem o salário mínimo e o limite de renda do dependente; as
faixas ficam em fórmula livre dentro de Cad_Rh_Verba, sem vigência. A
proposta separa três coisas: a tabela (qual imposto e como se calcula),
as faixas (com vigência, uma linha por faixa e por ato legal) e os
parâmetros do IRRF que não são faixa (desconto simplificado, dedução por
dependente e a redução da Lei 15.270/2025).

Cad_Rh_Tabela_Progressiva

Nova. Uma linha por tabela de cálculo. Não tem vigência própria: quem
muda com o tempo são as faixas.

*Vigência: não --- o que muda é a faixa
(Cad_Rh_Tabela_Progressiva_Faixa).*

  --------------------------- ---------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**              **Descrição / regra**

  **ID_Tabela_Progressiva**   *identificador*              ---

  **ID_Tipo_Tabela**          *referência                  Valores iniciais: inss_empregado,
                              (Cad_Classe_Sistema, domínio irrf_mensal. Outros tributos
                              = tipo_tabela_progressiva)*  progressivos entram como novo valor do
                                                           domínio.

  **Metodo_Calculo**          *enumeração {faixa_marginal, faixa_marginal: cada faixa é aplicada só
                              aliquota_parcela_deduzir}*   sobre a parte do valor que cai nela
                                                           (INSS do empregado).
                                                           aliquota_parcela_deduzir: acha-se a
                                                           faixa do valor total, aplica-se a
                                                           alíquota e subtrai-se a parcela (IRRF
                                                           mensal).

  **Nome**                    *texto*                      ---
  --------------------------- ---------------------------- ----------------------------------------

Cad_Rh_Tabela_Progressiva_Faixa

Nova. Uma faixa da tabela, com o ato legal que a instituiu.

*Vigência: sim --- o INSS muda a cada janeiro; o IRRF muda por ato.
Regra de integridade: as faixas de uma tabela, na mesma data, não têm
buracos nem sobreposição.*

  ---------------------------- ------------------------------ ----------------------------------------
  **Campo**                    **Tipo lógico**                **Descrição / regra**

  **ID_Faixa**                 *identificador*                ---

  **ID_Tabela_Progressiva**    *referência                    ---
                               (Cad_Rh_Tabela_Progressiva)*   

  **Ordem**                    *número*                       Posição da faixa dentro da tabela, da
                                                              menor para a maior.

  **Valor_Inicial**            *número*                       Limite inferior (exclusive na primeira,
                                                              inclusive nas demais, conforme o
                                                              método).

  **Valor_Final**              *número, opcional*             Vazio = última faixa, sem teto. No INSS,
                                                              o Valor_Final da última faixa é o teto
                                                              do salário de contribuição.

  **Aliquota**                 *número*                       Percentual da faixa.

  **Parcela_Deduzir**          *número, opcional*             Só no método aliquota_parcela_deduzir.

  **Ato_Legal**                *texto*                        Portaria, medida provisória ou lei que
                                                              fixou a faixa. Obrigatório para que a
                                                              folha antiga possa ser recalculada e
                                                              conferida.

  **Situacao_Dado**            *enumeração {provisorio,       Seção 5.3. A carga inicial entra como
                               validado}*                     provisória e só passa a validada com a
                                                              aprovação de RH e contador.

  **ID_Instancia_Aprovacao**   *referência                    Validação pela régua de aprovação (seção
                               (Mov_Aprovacao_Instancia,      5.3).
                               opcional)*                     

  **Vigencia_Inicio**          *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                         Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*              Por que esta versão foi criada.
  ---------------------------- ------------------------------ ----------------------------------------

Cad_Rh_Parametro_Irrf

Nova. Parâmetros do IRRF que não são faixa. Guarda a redução da Lei
15.270/2025, que zera o imposto até um limite e reduz gradualmente a
partir dele até outro limite.

*Vigência: sim --- a carga inicial reproduz a Lei 15.270/2025 (janeiro
de 2026) e sai marcada como provisória; o contador confere os valores
antes da folha real.*

  ---------------------------- --------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**             **Descrição / regra**

  **ID_Parametro_Irrf**        *identificador*             ---

  **Desconto_Simplificado**    *número*                    Valor do desconto simplificado mensal.

  **Deducao_Dependente**       *número*                    Dedução mensal por dependente elegível.
                                                           Continua valendo com
                                                           Cad_Rh_Limite_Renda_Dependente_Irrf, que
                                                           fica como está.

  **Limite_Reducao_Total**     *número, opcional*          Renda mensal até a qual o redutor zera o
                                                           imposto.

  **Limite_Reducao_Parcial**   *número, opcional*          Renda mensal acima da qual o redutor
                                                           deixa de existir.

  **Redutor_Valor_Fixo**       *número, opcional*          Parte fixa da fórmula do redutor na
                                                           faixa intermediária.

  **Redutor_Coeficiente**      *número, opcional*          Coeficiente multiplicado pela renda na
                                                           fórmula do redutor.

  **Ato_Legal**                *texto*                     ---

  **Situacao_Dado**            *enumeração {provisorio,    Seção 5.3. A carga inicial entra como
                               validado}*                  provisória e só passa a validada com a
                                                           aprovação de RH e contador.

  **ID_Instancia_Aprovacao**   *referência                 Validação pela régua de aprovação (seção
                               (Mov_Aprovacao_Instancia,   5.3).
                               opcional)*                  

  **Vigencia_Inicio**          *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                      Último dia em que esta versão vale
                                                           (inclusive). Sempre preenchida:
                                                           31/12/9999 quando o fim é indefinido
                                                           (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*           Por que esta versão foi criada.
  ---------------------------- --------------------------- ----------------------------------------

Como a folha usa: o cálculo do INSS lê a tabela vigente na competência e
aplica o método da tabela; o do IRRF calcula a base (remuneração menos
INSS, dependentes e o maior entre desconto simplificado e deduções
legais), acha a faixa, subtrai a parcela e depois aplica o redutor de
Cad_Rh_Parametro_Irrf. O 13º e as férias usam a mesma tabela vigente no
mês do pagamento. Nada disso fica em Formula de Cad_Rh_Verba: a fórmula
da verba chama a tabela pelo tipo, e a Formula deixa de guardar
constantes legais.

2.2. Rubrica e incidências (V-31)

A rubrica do eSocial (S-1010) é a tabela do próprio empregador: o código
é escolhido por ele (até 30 caracteres) e cada rubrica declara a
natureza (Tabela 03) e um código de incidência para a contribuição
previdenciária, o IRRF, o FGTS e, no regime próprio, a contribuição do
RPPS. Hoje Cad_Rh_Verba tem três booleanos de incidência, um tipo com
três valores e aponta para um domínio rubrica_esocial, como se o eSocial
fornecesse a lista de rubricas. Ele não fornece: a rubrica é a verba.

Cad_Rh_Codigo_Incidencia

Nova. Os códigos oficiais de incidência (codIncCP, codIncIRRF,
codIncFGTS e codIncCPRP) com a leitura que o cálculo precisa: incide ou
não incide. É entidade, e não domínio, porque cada código carrega um
atributo próprio.

*Vigência: sim --- o eSocial cria e encerra códigos por nota técnica (a
NT 07/2026 prevê novos códigos de incidência previdenciária a partir de
14/12/2026).*

  --------------------------------- ------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                 **Descrição / regra**

  **ID_Codigo_Incidencia**          *identificador*                 ---

  **ID_Codigo_Incidencia_Versao**   *identificador da versão*       Chave primária da versão --- mestre
                                                                    referenciado (Fase 0, seção 2).

  **Tributo**                       *enumeração                     Identidade, junto com Codigo.
                                    {contribuicao_previdenciaria,   
                                    irrf, fgts, contribuicao_rpps}* 

  **Codigo**                        *código (2) --- identidade*     Como no leiaute: 00, 11, 12, 13...
                                                                    conforme o tributo.

  **Descricao**                     *texto*                         ---

  **Incide**                        *booleano*                      Verdadeiro quando o código faz a rubrica
                                                                    entrar na base do tributo, ainda que só
                                                                    em parte (ex.: só no 13º). Alimenta os
                                                                    booleanos derivados de Cad_Rh_Verba.

  **Restrito_Ao_Tipo_Rubrica**      *enumeração {qualquer,          Alguns códigos só valem para certos
                                    vencimento, desconto,           tipos; o sistema recusa a combinação
                                    informativa,                    inválida.
                                    informativa_dedutora},          
                                    opcional*                       

  **Vigencia_Inicio**               *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*                          Último dia em que esta versão vale
                                                                    (inclusive). Sempre preenchida:
                                                                    31/12/9999 quando o fim é indefinido
                                                                    (versão vigente).

  **Motivo_Vigencia**               *texto, opcional*               Por que esta versão foi criada.
  --------------------------------- ------------------------------- ----------------------------------------

Cad_Rh_Verba (campos novos e alterados)

Campos que mudam em Cad_Rh_Verba, na revisão seguinte de Folha & RH. Os
demais campos ficam como estão.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  ---------------------------------- ------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                 **Descrição / regra**

  **Codigo_Rubrica**                 *código (30)*                   Novo. Código da rubrica no eSocial
                                                                     (codRubr), escolhido pela empresa.
                                                                     Identidade dentro da empresa e da tabela
                                                                     de rubricas.

  **Identificador_Tabela_Rubrica**   *código (8)*                    Novo. ideTabRubr: identifica qual tabela
                                                                     de rubricas do empregador a rubrica
                                                                     integra. Padrão único por empresa.

  **ID_Natureza_Rubrica**            *referência                     Novo. Tabela 03 do eSocial (natRubr, 4
                                     (Cad_Classe_Sistema, domínio =  dígitos). Domínio, porque é só código e
                                     natureza_rubrica_esocial)*      descrição.

  **Tipo**                           *enumeração {provento,          Alterado. Antes: provento, desconto,
                                     desconto, informativa,          informativo. Mapeia para tpRubr 1 a 4. A
                                     informativa_dedutora}*          informativa dedutora entra em Formula
                                                                     como redutora de base (ex.: dedução de
                                                                     pensão na base do IRRF).

  **ID_Incidencia_Previdenciaria**   *referência                     Novo. codIncCP.
                                     (Cad_Rh_Codigo_Incidencia,      
                                     tributo =                       
                                     contribuicao_previdenciaria)*   

  **ID_Incidencia_Irrf**             *referência                     Novo. codIncIRRF.
                                     (Cad_Rh_Codigo_Incidencia,      
                                     tributo = irrf)*                

  **ID_Incidencia_Fgts**             *referência                     Novo. codIncFGTS. Vazio quando a rubrica
                                     (Cad_Rh_Codigo_Incidencia,      é de vínculo sem FGTS.
                                     tributo = fgts, opcional)*      

  **ID_Incidencia_Rpps**             *referência                     Novo. codIncCPRP. Só para vínculo
                                     (Cad_Rh_Codigo_Incidencia,      estatutário.
                                     tributo = contribuicao_rpps,    
                                     opcional)*                      

  **Sujeita_Teto_Remuneratorio**     *booleano*                      Novo. tetoRemun: a rubrica entra no
                                                                     cálculo do teto constitucional do setor
                                                                     público.

  **Observacao_Esocial**             *texto, opcional*               Novo. Obrigatório para a rubrica
                                                                     informativa dedutora a partir de
                                                                     23/11/2026 (NT 07/2026).

  **Incide_Inss, Incide_Fgts,        *booleano*                      Alterados. Passam a ser calculados a
  Incide_Irrf**                                                      partir do código de incidência e
                                                                     armazenados; o usuário não edita. O
                                                                     motor de cálculo continua lendo os
                                                                     booleanos, o que evita mexer nas
                                                                     fórmulas.

  **ID_Rubrica_Esocial**             *---*                           Aposentado. Substituído por
                                                                     Codigo_Rubrica: a lista de rubricas é da
                                                                     empresa, e não uma tabela oficial. O
                                                                     domínio rubrica_esocial sai de
                                                                     Cad_Classe_Sistema depois de conferido
                                                                     que nenhum outro campo o usa.
  ---------------------------------- ------------------------------- ----------------------------------------

2.3. Estabelecimento e lotação tributária (V-32)

O S-1005 descreve cada estabelecimento para a folha (CNAE preponderante,
RAT, FAP, contratação de aprendiz e de pessoa com deficiência, ponto
eletrônico) e o S-1020 descreve cada lotação tributária (onde o
trabalhador está para fins de contribuição: FPAS, terceiros, tipo). O
trabalhador aponta para uma lotação, e ela pode mudar sem mudar o
vínculo.

Cad_Rh_Estabelecimento_Esocial

Nova. Dados do estabelecimento que o S-1005 exige, um por filial e por
vigência. A filial é um participante (D-2), então a inscrição (CNPJ,
CAEPF ou CNO) vem do participante.

*Vigência: sim --- RAT, FAP e CNAE mudam por ano ou por decisão; o
histórico serve à DCTFWeb de períodos passados.*

  ------------------------------------ -------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**            **Descrição / regra**

  **ID_Estabelecimento_Esocial**       *identificador*            ---

  **ID_Filial**                        *referência (Cad_Filial)*  ---

  **Tipo_Inscricao_Esocial**           *enumeração {cnpj, caepf,  tpInsc: 1 CNPJ, 3 CAEPF, 4 CNO. O número
                                       cno}*                      sai de Cad_Participante_Inscricao ou do
                                                                  documento principal do participante.

  **ID_Cnae_Preponderante**            *referência (Cad_CNAE)*    cnaePrep, 7 posições.

  **Aliquota_Rat**                     *enumeração {1, 2, 3}*     Alíquota do RAT do estabelecimento, em
                                                                  percentual.

  **Fap**                              *número*                   Fator Acidentário de Prevenção, de
                                                                  0,5000 a 2,0000.

  **ID_Processo_Suspensao_Rat**        *referência                Processo que suspende a exigibilidade do
                                       (Mov_Processo_Suspensao,   RAT (procAdmJudRat). Ver seção 4.5.
                                       opcional)*                 

  **ID_Processo_Suspensao_Fap**        *referência                Processo que suspende a exigibilidade do
                                       (Mov_Processo_Suspensao,   FAP (procAdmJudFap).
                                       opcional)*                 

  **ID_Regime_Ponto**                  *referência                regPt: não utiliza, manual, mecânico,
                                       (Cad_Classe_Sistema,       eletrônico ou outros. Casa com
                                       domínio =                  Mov_Rh_Ponto.
                                       regime_ponto_esocial)*     

  **Obrigatoriedade_Aprendiz**         *enumeração {dispensado,   contApr. Quando por decisão, aponta o
                                       obrigado,                  processo em
                                       dispensado_por_decisao}*   ID_Processo_Suspensao_Aprendiz.

  **ID_Processo_Suspensao_Aprendiz**   *referência                ---
                                       (Mov_Processo_Suspensao,   
                                       opcional)*                 

  **Obrigatoriedade_Pcd**              *enumeração {dispensado,   contPCD, cota do art. 93 da Lei
                                       obrigado,                  8.213/1991. O campo infoCota do S-2200
                                       dispensado_por_decisao}*   sai do leiaute em 26/10/2026 (NT
                                                                  07/2026) e por isso não é modelado.

  **ID_Processo_Suspensao_Pcd**        *referência                ---
                                       (Mov_Processo_Suspensao,   
                                       opcional)*                 

  **Substituicao_Patronal_Obra**       *booleano, opcional*       Só para inscrição por CNO.

  **Vigencia_Inicio**                  *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                     Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*          Por que esta versão foi criada.
  ------------------------------------ -------------------------- ----------------------------------------

Cad_Rh_Lotacao_Tributaria

Nova. Lotação tributária do S-1020, da empresa. Uma lotação pode reunir
vários estabelecimentos ou uma obra.

*Vigência: sim --- FPAS e terceiros mudam por enquadramento.*

  ---------------------------------- -------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**            **Descrição / regra**

  **ID_Lotacao**                     *identificador*            ---

  **ID_Lotacao_Versao**              *identificador da versão*  Chave primária da versão --- mestre
                                                                referenciado.

  **ID_Empresa**                     *referência (Cad_Empresa)  ---
                                     --- identidade*            

  **Codigo_Lotacao**                 *código (30) ---           codLotacao, escolhido pela empresa.
                                     identidade*                

  **ID_Tipo_Lotacao**                *referência                Tabela 10 do eSocial.
                                     (Cad_Classe_Sistema,       
                                     domínio =                  
                                     tipo_lotacao_esocial)*     

  **ID_Filial**                      *referência (Cad_Filial,   Estabelecimento da lotação, quando a
                                     opcional)*                 lotação é o próprio estabelecimento.

  **Tipo_Inscricao_Lotacao**         *enumeração {cnpj, cpf,    Quando a lotação tem inscrição diferente
                                     caepf, cno}, opcional*     do estabelecimento (obra, tomador).

  **Numero_Inscricao_Lotacao**       *código (14), opcional*    CNPJ alfanumérico quando for CNPJ.

  **ID_Fpas**                        *referência                Código do FPAS (3 dígitos).
                                     (Cad_Classe_Sistema,       
                                     domínio = fpas_esocial)*   

  **Tipo_Inscricao_Contratante**     *enumeração {cnpj, cpf},   infoEmprParcial: empresa contratante
                                     opcional*                  quando a lotação é de empreitada
                                                                parcial.

  **Numero_Inscricao_Contratante**   *código (14), opcional*    ---

  **ID_Processo_Suspensao**          *referência                infoProcJud: decisão que altera a
                                     (Mov_Processo_Suspensao,   alíquota de terceiros ou de
                                     opcional)*                 contribuição.

  **Vigencia_Inicio**                *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                     Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*          Por que esta versão foi criada.
  ---------------------------------- -------------------------- ----------------------------------------

Cad_Rh_Lotacao_Terceiros

Nova. Os códigos de terceiros (Sistema S, salário-educação, INCRA) de
cada lotação.

*Vigência: sim.*

  --------------------------- ------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                **Descrição / regra**

  **ID_Lotacao_Terceiros**    *identificador*                ---

  **ID_Lotacao**              *referência                    ---
                              (Cad_Rh_Lotacao_Tributaria)*   

  **ID_Codigo_Terceiros**     *referência                    codTercs, 4 posições.
                              (Cad_Classe_Sistema, domínio = 
                              codigo_terceiros_esocial)*     

  **Suspenso**                *booleano*                     Verdadeiro quando a contribuição desse
                                                             terceiro está suspensa por decisão.

  **ID_Processo_Suspensao**   *referência                    Obrigatório quando Suspenso.
                              (Mov_Processo_Suspensao,       
                              opcional)*                     

  **Vigencia_Inicio**         *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                         Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*              Por que esta versão foi criada.
  --------------------------- ------------------------------ ----------------------------------------

Cad_Vinculo_Lotacao

Nova. Histórico da lotação tributária de cada vínculo. A lotação entra
na admissão (S-2200) e muda por alteração contratual (S-2206). Substitui
a ausência de lotação em Cad_Vinculo_Emprego.

*Vigência: sim --- janela sem sobreposição por vínculo.*

  ------------------------ ------------------------------ ----------------------------------------
  **Campo**                **Tipo lógico**                **Descrição / regra**

  **ID_Vinculo_Lotacao**   *identificador*                ---

  **ID_Vinculo**           *referência                    ---
                           (Cad_Vinculo_Emprego)*         

  **ID_Lotacao**           *referência                    ---
                           (Cad_Rh_Lotacao_Tributaria)*   

  **Vigencia_Inicio**      *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                         Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*              Por que esta versão foi criada.
  ------------------------ ------------------------------ ----------------------------------------

2.4. Dados pessoais do trabalhador (V-33)

O S-2200 pede dados que o cadastro do participante não tem. Como valem
só para pessoa física, entram em extensões de Cad_Participante, no mesmo
padrão de Cad_Produto_Servico_Dados_Produto. Sexo e cor ou raça, que
hoje estão em Cad_Participante e só existem para pessoa física, mudam
para a extensão. A cor ou raça, a deficiência e o estado de saúde entram
em Cad_Dado_Sensivel (seção 5).

Cad_Participante_Dados_Pessoa_Fisica

Nova. Extensão 1:1 de Cad_Participante, só para pessoa física. Recebe
Sexo e Cor_Raca, que saem de Cad_Participante.

*Vigência: sim --- estado civil, grau de instrução e nome social mudam
ao longo da vida.*

  ----------------------------- ------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**           **Descrição / regra**

  **ID_Participante**           *referência               Extensão 1:1.
                                (Cad_Participante) ---    
                                chave primária            
                                compartilhada*            

  **Nome_Social**               *texto, opcional*         nmSoc do S-2200.

  **Sexo**                      *enumeração {M, F},       Movido de Cad_Participante. Alimenta a
                                opcional*                 Lei 14.611/2023.

  **Cor_Raca**                  *enumeração {branca,      Movido de Cad_Participante. Dado
                                preta, parda, amarela,    sensível (LGPD art. 11).
                                indigena, nao_informada}, 
                                opcional*                 

  **ID_Estado_Civil**           *referência               Códigos de 1 a 5.
                                (Cad_Classe_Sistema,      
                                domínio =                 
                                estado_civil_esocial,     
                                opcional)*                

  **ID_Grau_Instrucao**         *referência               Códigos de 01 a 12.
                                (Cad_Classe_Sistema,      
                                domínio =                 
                                grau_instrucao_esocial,   
                                opcional)*                

  **Data_Nascimento**           *data, opcional*          ---

  **ID_Pais_Nascimento**        *referência (Cad_Pais,    Tabela 06 do eSocial; respeita a
                                opcional)*                sucessão de países do Bloco 1.

  **ID_Pais_Nacionalidade**     *referência (Cad_Pais,    ---
                                opcional)*                

  **ID_Municipio_Nascimento**   *referência               Só quando nasceu no Brasil.
                                (Cad_Municipio,           
                                opcional)*                

  **Reabilitado_Inss**          *booleano*                reabReadap do S-2200: beneficiário
                                                          reabilitado ou readaptado do INSS. Dado
                                                          sensível (saúde). Fica aqui porque é do
                                                          trabalhador, e não de uma deficiência
                                                          específica.

  **Vigencia_Inicio**           *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                    Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*         Por que esta versão foi criada.
  ----------------------------- ------------------------- ----------------------------------------

Cad_Participante_Deficiencia

Nova. Uma linha por deficiência do trabalhador (infoDeficiencia do
S-2200), cada uma com a sua data de início: algumas a pessoa tem desde o
nascimento, outras aparecem ao longo da vida. Substitui os cinco
indicadores em uma linha só, que não guardavam data. Dado sensível: base
legal de cumprimento de obrigação legal (LGPD art. 11, II, a), acesso só
com a permissão "ver dado sensível".

*Vigência: sim --- a linha é corrigida por versão (por exemplo, se a
data de início foi informada errada); cada deficiência é uma identidade
própria. Cada deficiência tem seu início, e uma nova deficiência é uma
nova linha, sem alterar as demais.*

  ----------------------------- ---------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**        **Descrição / regra**

  **ID_Deficiencia**            *identificador*        ---

  **ID_Participante**           *referência            ---
                                (Cad_Participante) --- 
                                identidade*            

  **ID_Tipo_Deficiencia**       *referência            fisica, visual, auditiva, mental,
                                (Cad_Classe_Sistema,   intelectual. A pessoa pode ter mais de
                                domínio =              uma, cada uma em sua linha.
                                tipo_deficiencia) ---  
                                identidade*            

  **Origem_Deficiencia**        *enumeração            congenita: desde o nascimento.
                                {congenita,            adquirida: surgiu depois (doença,
                                adquirida}*            acidente ou outra causa).

  **Data_Inicio_Deficiencia**   *data*                 Quando a deficiência começou. Na
                                                       congênita, o sistema propõe a data de
                                                       nascimento de
                                                       Cad_Participante_Dados_Pessoa_Fisica, e
                                                       o usuário pode corrigir. Na adquirida, é
                                                       obrigatória e informada.

  **Observacao**                *texto, opcional*      ---

  **Vigencia_Inicio**           *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                 Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*      Por que esta versão foi criada.
  ----------------------------- ---------------------- ----------------------------------------

O indicador de reabilitado do INSS (reabReadap) é do trabalhador, e não
de cada deficiência, e por isso fica em
Cad_Participante_Dados_Pessoa_Fisica (campo Reabilitado_Inss, abaixo),
também como dado sensível. Os cinco indicadores do S-2200 (defFisica,
defVisual, defAuditiva, defMental, defIntelectual) passam a ser
derivados: verdadeiros quando há linha vigente daquele tipo na data do
evento.

Cad_Participante_Estrangeiro

Nova. Dados do trabalhador estrangeiro (trabEstrangeiro do S-2200).

*Vigência: sim.*

  ------------------------------- ------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                 **Descrição / regra**

  **ID_Participante**             *referência (Cad_Participante)  Extensão 1:1.
                                  --- chave primária              
                                  compartilhada*                  

  **Data_Chegada_Brasil**         *data, opcional*                ---

  **ID_Classe_Condicao**          *referência                     Condição de ingresso e permanência.
                                  (Cad_Classe_Sistema, domínio =  
                                  classe_condicao_estrangeiro)*   

  **Casado_Com_Brasileiro**       *booleano*                      ---

  **Possui_Filhos_Brasileiros**   *booleano*                      ---

  **Vigencia_Inicio**             *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                          Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente).

  **Motivo_Vigencia**             *texto, opcional*               Por que esta versão foi criada.
  ------------------------------- ------------------------------- ----------------------------------------

Cad_Participante_Documento_Fiscal (campos novos)

Ajustes para receber os documentos do S-2200 (RG, CTPS, CNH, RIC,
registro de classe, RNE ou CRNM) sem criar entidade nova.

*Vigência: sim --- já vigente.*

  ----------------------- ------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**           **Descrição / regra**

  **Data_Emissao**        *data, opcional*          Novo.

  **ID_Estado_Emissor**   *referência (Cad_Estado,  Novo.
                          opcional)*                

  **Data_Validade**       *data, opcional*          Novo. Usado na CNH e no registro de
                                                    classe.

  **ID_Tipo_Documento**   *referência               Ganha valores para os documentos
                          (Cad_Classe_Sistema,      pessoais do S-2200. O nome do domínio
                          domínio =                 continua; um documento pessoal também é
                          tipo_documento_fiscal)*   documento de identificação para fins
                                                    fiscais.
  ----------------------- ------------------------- ----------------------------------------

Endereço residencial: Cad_Participante_Endereco.Tipo_Endereco ganha o
valor residencial, que o S-2200 exige e que hoje não existe (fiscal,
cobranca, entrega, outro). O endereço no exterior já está coberto pelos
campos do Bloco 1. Dependentes: o CPF do dependente passa a ser validado
contra a base da Receita a partir de 23/11/2026 (NT 07/2026); a regra
fica como validação de aplicação, sem campo novo, e vale para o CPF de
Cad_Participante_Dependente.

2.5. Processo trabalhista --- S-2500 e S-2501 (V-34)

O S-2500 informa ao governo a decisão ou o acordo de uma reclamatória
trabalhista: quem é o reclamante, qual contrato foi reconhecido, o
vínculo, o desligamento e a remuneração de cada período. O S-2501
informa os valores pagos e os tributos que decorrem deles, por período
de apuração. A partir de 01/05/2026 o FGTS dessa origem é recolhido pelo
FGTS Digital (retorno pelo S-5503). Alberto decidiu modelar completo. O
processo em si (número, partes, andamentos) vive no Jurídico; aqui entra
só o que é da folha.

Mov_Rh_Processo_Trabalhista

Nova. A parte trabalhista de um processo. Extensão 1:1 de Cad_Processo
(Fase 8), com os dados do S-2500 que só existem em ação trabalhista.
Vara, comarca e órgão não ficam aqui: o processo pode nascer numa vara e
ser transferido, e essa movimentação está em Mov_Processo_Juizo.

*Vigência: sim --- o processo tem retificação de sentença e novo acordo;
o S-2500 é enviado de novo.*

  ------------------------------------------- ------------------------------ ----------------------------------------
  **Campo**                                   **Tipo lógico**                **Descrição / regra**

  **ID_Processo**                             *referência (Cad_Processo,     O processo tem de ter Area =
                                              Fase 8) --- chave primária     trabalhista.
                                              compartilhada*                 

  **ID_Participante_Reclamante**              *referência                    O trabalhador (CPF no participante).
                                              (Cad_Participante)*            

  **ID_Participante_Responsavel_Pagamento**   *referência (Cad_Participante, ideResp: quem paga em nome do
                                              opcional)*                     empregador, quando não é a empresa
                                                                             (responsabilidade indireta, ex.:
                                                                             subsidiária).

  **Origem_Processo**                         *enumeração {judicial,         Origem da decisão ou do acordo.
                                              comissao_conciliacao_previa,   
                                              negociacao_previa}*            

  **Data_Sentenca_Acordo**                    *data*                         Data da sentença, do acórdão ou da
                                                                             homologação do acordo.

  **ID_Juizo_Decisao**                        *referência                    O juízo em que a decisão ou o acordo foi
                                              (Mov_Processo_Juizo)*          proferido: o vigente em
                                                                             Data_Sentenca_Acordo. Daí saem ufVara,
                                                                             codMunic e idVara do S-2500. O processo
                                                                             pode ter sido transferido depois; o
                                                                             evento continua apontando para o juízo
                                                                             da decisão, e a movimentação posterior
                                                                             fica em Mov_Processo_Juizo (seção 4.2).

  **Contribuicao_Previdenciaria_Devida**      *booleano*                     Se a decisão ou o acordo gera
                                                                             contribuição previdenciária.

  **Observacao**                              *texto, opcional*              ---

  **Vigencia_Inicio**                         *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                            *data*                         Último dia em que esta versão vale
                                                                             (inclusive). Sempre preenchida:
                                                                             31/12/9999 quando o fim é indefinido
                                                                             (versão vigente).

  **Motivo_Vigencia**                         *texto, opcional*              Por que esta versão foi criada.
  ------------------------------------------- ------------------------------ ----------------------------------------

Mov_Rh_Processo_Trabalhista_Contrato

Nova. Um contrato reconhecido ou declarado na decisão (infoContr). Um
processo pode reconhecer mais de um.

*Vigência: não --- registra o que a decisão reconheceu.*

  ------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                    **Descrição / regra**

  **ID_Contrato_Processo**        *identificador*                    ---

  **ID_Processo**                 *referência                        ---
                                  (Mov_Rh_Processo_Trabalhista)*     

  **ID_Tipo_Contrato**            *referência (Cad_Classe_Sistema,   tpContr: reconhecimento de vínculo,
                                  domínio =                          alteração de dados de vínculo já
                                  tipo_contrato_processo_esocial)*   existente, desligamento, entre outros
                                                                     valores do leiaute.

  **ID_Vinculo**                  *referência (Cad_Vinculo_Emprego,  Vínculo existente na folha. Vazio quando
                                  opcional)*                         o contrato é reconhecido só pela
                                                                     decisão; nesse caso o vínculo pode ser
                                                                     criado depois com Origem = processo.

  **ID_Filial**                   *referência (Cad_Filial)*          Estabelecimento onde o contrato foi
                                                                     reconhecido (ideEstab).

  **ID_Categoria_Esocial**        *referência (Cad_Classe_Sistema,   ---
                                  domínio =                          
                                  categoria_trabalhador_esocial)*    

  **Data_Admissao_Reconhecida**   *data*                             ---

  **Data_Admissao_Original**      *data, opcional*                   Quando a decisão altera a data de um
                                                                     vínculo já registrado.

  **Reintegracao**                *booleano*                         indReint.

  **ID_Cargo**                    *referência (Cad_Rh_Cargo,         CBO sai do cargo.
                                  opcional)*                         

  **ID_Lotacao**                  *referência                        ---
                                  (Cad_Rh_Lotacao_Tributaria)*       

  **Data_Desligamento**           *data, opcional*                   ---

  **ID_Motivo_Desligamento**      *referência                        ---
                                  (Cad_Rh_Motivo_Desligamento,       
                                  opcional)*                         

  **Tipo_Aviso_Previo**           *enumeração {trabalhado,           Mesmos valores de Cad_Vinculo_Emprego.
                                  indenizado, descontado,            
                                  dispensado_cumprimento}, opcional* 

  **Dias_Aviso_Previo**           *número, opcional*                 ---

  **Data_Projecao_Termino**       *data, opcional*                   Projeção do aviso, quando o vínculo
                                                                     termina depois da data de saída.

  **Observacao**                  *texto, opcional*                  ---
  ------------------------------- ---------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Remuneracao

Nova. Remuneração reconhecida por período de apuração (remunPerApur).

*Vigência: não.*

  ------------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                           **Descrição / regra**

  **ID_Remuneracao_Processo**     *identificador*                           ---

  **ID_Contrato_Processo**        *referência                               ---
                                  (Mov_Rh_Processo_Trabalhista_Contrato)*   

  **Competencia**                 *competência*                             Mês a que a remuneração se refere.

  **Valor_Remuneracao**           *número*                                  ---

  **Indicador_Ferias**            *booleano*                                A competência inclui férias.

  **Indicador_Decimo_Terceiro**   *booleano*                                A competência é a do 13º.
  ------------------------------- ----------------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Apuracao

Nova. O S-2501: valores pagos e tributos decorrentes, por trabalhador e
por período de apuração do pagamento.

*Vigência: não.*

  --------------------------- ---------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                    **Descrição / regra**

  **ID_Apuracao_Processo**    *identificador*                    ---

  **ID_Processo**             *referência                        ---
                              (Mov_Rh_Processo_Trabalhista)*     

  **Competencia_Pagamento**   *competência*                      perApurPgto.

  **Data_Pagamento**          *data*                             ---

  **Valor_Total_Pago**        *número*                           ---

  **ID_Deposito_Garantia**    *referência                        Depósito judicial ou garantia que serviu
                              (Mov_Processo_Deposito_Garantia,   ao pagamento.
                              opcional)*                         

  **ID_Titulo**               *referência (Mov_Titulo,           Título de Contas a Pagar do pagamento.
                              opcional)*                         

  **Status**                  *enumeração {calculada, enviada,   ---
                              fechada}*                          

  **Observacao**              *texto, opcional*                  ---
  --------------------------- ---------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Apuracao_Base

Nova. Bases e valores devidos por competência de referência dentro de
uma apuração (calcTrib).

*Vigência: não.*

  --------------------------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                                     **Tipo lógico**                           **Descrição / regra**

  **ID_Apuracao_Base**                          *identificador*                           ---

  **ID_Apuracao_Processo**                      *referência                               ---
                                                (Mov_Rh_Processo_Trabalhista_Apuracao)*   

  **ID_Contrato_Processo**                      *referência                               ---
                                                (Mov_Rh_Processo_Trabalhista_Contrato)*   

  **Competencia_Referencia**                    *competência*                             Mês a que a base se refere (perRef).

  **Base_Contribuicao_Mensal**                  *número*                                  vrBcCpMensal.

  **Base_Contribuicao_Decimo_Terceiro**         *número*                                  vrBcCp13.

  **Base_Fgts**                                 *número*                                  Base do FGTS Digital.

  **Valor_Fgts_Devido**                         *número*                                  O recolhimento em si é feito pelo FGTS
                                                                                          Digital; o retorno (S-5503) chega em
                                                                                          Mov_Esocial_Mensagem.

  **Base_Irrf**                                 *número*                                  ---

  **Valor_Desconto_Contribuicao_Trabalhador**   *número*                                  Parte da contribuição descontada do
                                                                                          trabalhador.
  --------------------------------------------- ----------------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Tributo

Nova. Tributos decorrentes da apuração, um por código de receita
(contribuição previdenciária do empregador e do trabalhador, IRRF sobre
a decisão).

*Vigência: não.*

  -------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**                           **Descrição / regra**

  **ID_Tributo_Processo**    *identificador*                           ---

  **ID_Apuracao_Processo**   *referência                               ---
                             (Mov_Rh_Processo_Trabalhista_Apuracao)*   

  **ID_Imposto**             *referência (Cad_Imposto)*                ---

  **Codigo_Receita**         *código (6), opcional*                    Código do DARF ou da guia do DCTFWeb.

  **Base_Calculo**           *número*                                  ---

  **Aliquota_Aplicada**      *número, opcional*                        ---

  **Valor_Tributo**          *número*                                  ---

  **ID_Titulo**              *referência (Mov_Titulo, opcional)*       Título a pagar da guia.
  -------------------------- ----------------------------------------- ----------------------------------------

Ligação com o resto: Mov_Esocial_Evento.Origem_Tipo ganha
mov_rh_processo_trabalhista e mov_rh_processo_trabalhista_apuracao, para
que o envio do S-2500 e do S-2501 fique rastreado como os demais
eventos. O pagamento passa a ser título em Contas a Pagar com
Origem_Tipo = processo_trabalhista (valor novo em
Mov_Titulo.Origem_Tipo). A provisão da contingência trabalhista sai do
prognóstico (seção 4.2), e o pagamento baixa a provisão.

Como no resto dos leiautes que não consegui ler no formato oficial: as
entidades acima fixam a estrutura (processo, contrato, remuneração,
apuração, base e tributo), e a lista final de campos, o tamanho e os
valores das enumerações do leiaute S-1.3 são conferidos no momento da
consolidação, item por item, contra o XSD oficial. Pontos ainda não
confirmados estão na seção 11.

Mov_Esocial_Evento (campos novos)

Validação de esquema antes do envio. Alberto pediu que os dados dos
eventos, em especial S-2500 e S-2501, sejam validados: o sistema valida
o XML contra o XSD oficial da versão do leiaute em vigor e não envia
evento inválido. Entra também o certificado que assinou o envio (seção
8).

*Vigência: não --- registra o evento; já sem vigência.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **Versao_Leiaute**                *código (10)*               Versão do leiaute do eSocial usada para
                                                                montar o evento (ex.: S-1.3).

  **Resultado_Validacao_Esquema**   *enumeração {nao_validado,  Evento inválido não passa para o status
                                    valido, invalido}*          enviado.

  **Mensagem_Validacao_Esquema**    *texto, opcional*           Erros do esquema, campo a campo, para o
                                                                usuário corrigir.

  **Data_Hora_Validacao**           *data/hora, opcional*       ---

  **ID_Certificado**                *referência                 Certificado que assinou o envio (seção
                                    (Cad_Certificado_Digital,   8).
                                    opcional)*                  
  --------------------------------- --------------------------- ----------------------------------------

2.6. Tabelas oficiais do eSocial que viram domínio

Conforme a premissa, cada tabela do eSocial que é só código e descrição
entra como domínio de Cad_Classe_Sistema. Domínios novos deste bloco (a
quantidade de códigos de cada um não foi confirmada e a carga inicial
vem do manual oficial na consolidação):

  ------------------------------------ ------------------------------------- ----------------------------------------
  **Domínio**                          **Fonte oficial**                     **Onde é usado**

  **natureza_rubrica_esocial**         Tabela 03 --- natureza da rubrica     *Cad_Rh_Verba.ID_Natureza_Rubrica*

  **tipo_lotacao_esocial**             Tabela 10 --- tipo de lotação         *Cad_Rh_Lotacao_Tributaria*
                                       tributária                            

  **fpas_esocial**                     FPAS                                  *Cad_Rh_Lotacao_Tributaria*

  **codigo_terceiros_esocial**         Códigos de terceiros                  *Cad_Rh_Lotacao_Terceiros*

  **regime_ponto_esocial**             Registro de ponto do S-1005           *Cad_Rh_Estabelecimento_Esocial*

  **estado_civil_esocial**             Estado civil (1 a 5)                  *Cad_Participante_Dados_Pessoa_Fisica*

  **grau_instrucao_esocial**           Grau de instrução (01 a 12)           *Cad_Participante_Dados_Pessoa_Fisica*

  **classe_condicao_estrangeiro**      Condição do trabalhador estrangeiro   *Cad_Participante_Estrangeiro*

  **tipo_contrato_processo_esocial**   Tipo de contrato do S-2500            *Mov_Rh_Processo_Trabalhista_Contrato*

  **tipo_tabela_progressiva**          Tipos de tabela progressiva           *Cad_Rh_Tabela_Progressiva*

  **tipo_deficiencia**                 Tipos de deficiência do S-2200        *Cad_Participante_Deficiencia*
                                       (física, visual, auditiva, mental,    
                                       intelectual)                          
  ------------------------------------ ------------------------------------- ----------------------------------------

Já existem e continuam: categoria_trabalhador_esocial,
tipo_dependente_esocial, tipo_evento_esocial, codigo_suspensao_esocial,
cbo. Os domínios area_rh e tipo_servico_lote_cnab, hoje usados por
campos mas ausentes da lista de Cad_Classe_Sistema.Dominio, entram na
lista na consolidação (correção de anomalia, seção 10).

3\. O Módulo Fase 8 --- Jurídico

Por decisão de Alberto (D-3, opção B), o contencioso vira módulo
próprio, com documento próprio, chamado aqui de Fase 8 --- Jurídico. O
rótulo segue a numeração de entrega dos documentos e não reclassifica o
módulo no plano geral: o Jurídico não depende de fase nova, ele
reaproveita Fase 0 (participante, documento, motor de regras, régua de
aprovação), Contas a Pagar/Receber (depósitos, pagamentos e dividendos
viram título), Contabilidade & Fiscal (provisão, retenção, IRPJ/CSLL) e
Folha & RH (processo trabalhista). Quando qualquer desses módulos
precisa de um dado jurídico, ele aponta para o Jurídico; o inverso nunca
acontece, exceto pelas entidades de Fase 0 que o Jurídico referencia
(Cad_Empresa_Socio e Cad_Empresa_Responsavel).

  -------------------- ------------------------------------- -------------
  **Bloco do módulo**  **Entidades**                         **Onde está
                                                             neste
                                                             documento**

  **Processos e        Cad_Processo, \_Parte, \_Advogado;    *Seção 4*
  contencioso (J-02,   Mov_Processo_Juizo, \_Andamento,      
  V-12)**              \_Pericia (com \_Fase, \_Profissional 
                       e \_Quesito), \_Prognostico,          
                       \_Deposito_Garantia,                  
                       \_Deposito_Movimento, \_Suspensao     

  **Societário e       Cad_Empresa_Capital_Social;           *Seção 6*
  distribuição de      Mov_Ato_Societario;                   
  lucros (J-05,        Cad_Distribuicao_Lucro_Parametro;     
  V-28)**              Mov_Distribuicao_Lucro, \_Socio,      
                       \_Pagamento                           

  **LGPD (J-03)**      Cad_Lgpd_Parametro,                   *Seção 7*
                       Cad_Lgpd_Tratamento;                  
                       Mov_Lgpd_Consentimento,               
                       \_Solicitacao_Titular, \_Incidente    

  **Certificados e     Cad_Certificado_Digital, \_Uso;       *Seção 8*
  procurações (J-04)** Cad_Procuracao, \_Poder               

  **Fica na Fase 0**   Cad_Empresa_Socio,                    *Seções 5 e
                       Cad_Empresa_Responsavel,              6*
                       Cad_Usuario_Escopo,                   
                       Cad_Dado_Sensivel,                    
                       Mov_Acesso_Dado_Sensivel              

  **Fica em Gestão de  Garantias, penalidades e campos       *Seção 9*
  Contratos**          jurídicos do contrato                 
  -------------------- ------------------------------------- -------------

O novo documento leva a mesma estrutura dos demais: função e dados
juntos, entidade por entidade. Ele nasce na revisão 1, junto com a
consolidação deste bloco.

4\. Processos e Contencioso (J-02, V-12)

Um cadastro único de processos, judiciais e administrativos, que serve a
todos os módulos. Substitui Cad_Rh_Processo_Administrativo_Judicial, que
só existia para o eSocial, e dá ao GED, à Reinf, à apuração de IRPJ e
CSLL e ao trabalhista um lugar comum para apontar.

4.1. O processo, as partes e os advogados

Cad_Processo

Nova. O processo judicial ou administrativo. A numeração segue a
Resolução CNJ 65/2008 (20 dígitos, NNNNNNN-DD.AAAA.J.TR.OOOO, dígito
verificador módulo 97) nos processos judiciais, o NUP de 17 dígitos nos
administrativos federais, e livre nos demais.

*Vigência: sim --- objeto, valor da causa, situação e responsável mudam;
o número e a empresa não (identidade).*

  --------------------------------- ---------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**              **Descrição / regra**

  **ID_Processo**                   *identificador*              ---

  **ID_Processo_Versao**            *identificador da versão*    Chave primária da versão --- mestre
                                                                 referenciado (Fase 0, seção 2).

  **ID_Empresa**                    *referência (Cad_Empresa)    Empresa do grupo que é parte.
                                    --- identidade*              

  **Formato_Numero**                *enumeração {cnj, nup,       Diz como validar Numero_Processo.
                                    outro} --- identidade*       

  **Numero_Processo**               *código (30) --- identidade* Só dígitos ou caracteres, sem máscara.
                                                                 cnj: 20 dígitos com dígito verificador
                                                                 módulo 97 validado; nup: 17 dígitos.
                                                                 Substitui o campo de 21 posições de
                                                                 Folha & RH, que não cabia no padrão do
                                                                 CNJ.

  **Tipo_Processo**                 *enumeração {judicial,       Alimenta o tipo de processo do S-1070 e
                                    administrativo, arbitral}*   do R-1070 (judicial ou administrativo).

  **ID_Area_Processo**              *referência                  trabalhista, tributario, civel,
                                    (Cad_Classe_Sistema, domínio consumidor, ambiental, previdenciario,
                                    = area_processo)*            familia, societario, regulatorio, outro.
                                                                 "familia" cobre a pensão alimentícia.

  **Polo_Empresa**                  *enumeração {ativo, passivo, ---
                                    terceiro_interessado}*       

  **Data_Distribuicao**             *data, opcional*             Distribuição inicial. Onde o processo
                                                                 tramita em cada momento está em
                                                                 Mov_Processo_Juizo (seção 4.2).

  **Valor_Causa**                   *número, opcional*           ---

  **Objeto**                        *texto*                      Resumo do que se discute.

  **Situacao**                      *enumeração {em_andamento,   ---
                                    suspenso,                    
                                    arquivado_provisoriamente,   
                                    encerrado}*                  

  **Data_Encerramento**             *data, opcional*             ---

  **Sigiloso**                      *booleano*                   Processo em segredo de justiça: exige a
                                                                 permissão "ver dado sensível".

  **ID_Processo_Principal**         *referência (Cad_Processo,   Recurso, apenso ou execução ligados ao
                                    autorreferência, opcional)*  processo de origem. Recurso com número
                                                                 novo é processo novo apontando para o
                                                                 principal.

  **ID_Participante_Responsavel**   *referência                  Responsável interno pelo acompanhamento.
                                    (Cad_Participante,           
                                    opcional)*                   

  **Vigencia_Inicio**               *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*                       Último dia em que esta versão vale
                                                                 (inclusive). Sempre preenchida:
                                                                 31/12/9999 quando o fim é indefinido
                                                                 (versão vigente).

  **Motivo_Vigencia**               *texto, opcional*            Por que esta versão foi criada.
  --------------------------------- ---------------------------- ----------------------------------------

Cad_Processo_Parte

Nova. Quem é parte no processo, além da própria empresa.

*Vigência: sim --- a parte entra e sai do processo.*

  ------------------------- ---------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**        **Descrição / regra**

  **ID_Processo_Parte**     *identificador*        ---

  **ID_Processo**           *referência            ---
                            (Cad_Processo)*        

  **ID_Participante**       *referência            ---
                            (Cad_Participante)*    

  **ID_Papel_Processual**   *referência            autor, reu, litisconsorte,
                            (Cad_Classe_Sistema,   terceiro_interessado, assistente,
                            domínio =              perito, testemunha.
                            papel_processual)*     

  **Polo**                  *enumeração {ativo,    ---
                            passivo, neutro}*      

  **Parte_Do_Grupo**        *booleano*             Verdadeiro quando a parte é empresa do
                                                   grupo (Cad_Grupo_Economico).

  **Vigencia_Inicio**       *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                 Último dia em que esta versão vale
                                                   (inclusive). Sempre preenchida:
                                                   31/12/9999 quando o fim é indefinido
                                                   (versão vigente).

  **Motivo_Vigencia**       *texto, opcional*      Por que esta versão foi criada.
  ------------------------- ---------------------- ----------------------------------------

Cad_Processo_Advogado

Nova. Advogado ou escritório que atua no processo.

*Vigência: sim --- troca de patrono.*

  ---------------------------- ----------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**         **Descrição / regra**

  **ID_Processo_Advogado**     *identificador*         ---

  **ID_Processo**              *referência             ---
                               (Cad_Processo)*         

  **ID_Participante**          *referência             Advogado (pessoa física) ou escritório
                               (Cad_Participante)*     (pessoa jurídica).

  **Tipo_Atuacao**             *enumeração {interno,   ---
                               escritorio_externo,     
                               correspondente}*        

  **Numero_Oab**               *código (até 10),       ---
                               opcional*               

  **ID_Estado_Oab**            *referência             Seccional da OAB.
                               (Cad_Estado, opcional)* 

  **ID_Procuracao**            *referência             Procuração que lhe dá poderes neste
                               (Cad_Procuracao,        processo (seção 8).
                               opcional)*              

  **ID_Contrato_Honorarios**   *referência             Contrato de honorários, se houver.
                               (Cad_Gestao_Contrato,   
                               opcional)*              

  **Vigencia_Inicio**          *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                  Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*       Por que esta versão foi criada.
  ---------------------------- ----------------------- ----------------------------------------

4.2. Juízo e movimentação, andamentos, prazos e prognóstico (CPC 25)

Mov_Processo_Juizo

Nova. Onde o processo tramita, com o histórico da movimentação. O
processo pode nascer numa vara e ser transferido para outra
(redistribuição, declínio de competência), ou subir para outra instância
em recurso; cada passagem é uma linha, e a vigente é a que cobre a data.
O tribunal, a vara e a classe processual saíram de Cad_Processo para cá,
porque mudam a cada movimentação.

*Vigência: sim --- a vigência é o período em que o processo esteve
naquele juízo. Regra de integridade: no mesmo processo, um único juízo
por data, sem buracos entre a distribuição e o encerramento.*

  -------------------------- --------------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**             **Descrição / regra**

  **ID_Juizo**               *identificador*             ---

  **ID_Processo**            *referência (Cad_Processo)* ---

  **Instancia**              *enumeração {primeiro_grau, ---
                             segundo_grau,               
                             tribunal_superior,          
                             supremo_tribunal_federal,   
                             administrativa}*            

  **ID_Tribunal**            *referência                 Órgão do Judiciário (segmento e tribunal
                             (Cad_Classe_Sistema,        do número CNJ), ou o órgão
                             domínio =                   administrativo. Domínio, com a carga da
                             orgao_judicial_cnj,         tabela do CNJ.
                             opcional)*                  

  **ID_Estado**              *referência (Cad_Estado,    UF da vara ou do órgão.
                             opcional)*                  

  **ID_Municipio**           *referência (Cad_Municipio, Comarca ou município da vara.
                             opcional)*                  

  **Identificador_Vara**     *código (até 4), opcional*  Código da vara ou do órgão julgador
                                                         (idVara do eSocial).

  **Nome_Vara_Ou_Orgao**     *texto, opcional*           Ex.: "3ª Vara do Trabalho de Sorocaba",
                                                         "2ª Turma".

  **ID_Classe_Processual**   *referência                 Classe na instância, da Tabela
                             (Cad_Classe_Sistema,        Processual Unificada. Muda quando o
                             domínio =                   processo sobe em recurso.
                             classe_processual_cnj,      
                             opcional)*                  

  **Motivo_Movimentacao**    *enumeração                 Por que o processo passou a tramitar
                             {distribuicao_inicial,      aqui. A primeira linha é sempre
                             redistribuicao,             distribuicao_inicial.
                             declinio_competencia,       
                             remessa_em_recurso,         
                             retorno_do_recurso, outro}* 

  **ID_Juizo_Anterior**      *referência                 De onde veio. Vazio na distribuição
                             (Mov_Processo_Juizo,        inicial.
                             autorreferência, opcional)* 

  **ID_Andamento_Origem**    *referência                 O andamento que registrou a remessa ou a
                             (Mov_Processo_Andamento,    redistribuição.
                             opcional)*                  

  **Numero_No_Orgao**        *código (30), opcional*     Número do processo no órgão de destino,
                                                         quando o recurso recebe numeração
                                                         própria. O número de Cad_Processo é o de
                                                         origem.

  **Vigencia_Inicio**        *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**           *data*                      Último dia em que esta versão vale
                                                         (inclusive). Sempre preenchida:
                                                         31/12/9999 quando o fim é indefinido
                                                         (versão vigente).

  **Motivo_Vigencia**        *texto, opcional*           Por que esta versão foi criada.
  -------------------------- --------------------------- ----------------------------------------

Mov_Processo_Andamento

Nova. Cada movimento do processo e cada prazo que ele cria.

*Vigência: não --- registra um evento.*

  --------------------------------------- --------------------------- ----------------------------------------
  **Campo**                               **Tipo lógico**             **Descrição / regra**

  **ID_Andamento**                        *identificador*             ---

  **ID_Processo**                         *referência (Cad_Processo)* ---

  **Data_Hora_Andamento**                 *data/hora*                 ---

  **ID_Tipo_Andamento**                   *referência                 Movimentos mais usados da TPU do CNJ.
                                          (Cad_Classe_Sistema,        
                                          domínio =                   
                                          tipo_andamento_processo)*   

  **Descricao**                           *texto*                     ---

  **ID_Documento**                        *referência (Cad_Documento, Peça, decisão ou publicação guardada no
                                          opcional)*                  GED.

  **ID_Pericia**                          *referência                 Preenchido quando o andamento trata de
                                          (Mov_Processo_Pericia,      uma perícia (seção 4.7).
                                          opcional)*                  

  **Origem_Andamento**                    *enumeração {manual,        ---
                                          publicacao,                 
                                          integracao_tribunal}*       

  **Data_Prazo_Fatal**                    *data, opcional*            Preenchida quando o andamento abre um
                                                                      prazo.

  **Data_Prazo_Cumprido**                 *data, opcional*            ---

  **ID_Participante_Responsavel_Prazo**   *referência                 ---
                                          (Cad_Participante,          
                                          opcional)*                  
  --------------------------------------- --------------------------- ----------------------------------------

Mov_Processo_Prognostico

Nova. Avaliação do risco de perda, pelo CPC 25, e a decisão da empresa
sobre o tratamento contábil. O sistema sugere pelo CPC 25 (provável:
provisão; possível: divulgação em nota explicativa; remoto: nada), mas
quem decide é a empresa. Só uma avaliação vale por vez (a janela de
vigência não se sobrepõe).

*Vigência: sim --- o prognóstico e o valor estimado mudam ao longo do
processo; o histórico responde à auditoria.*

  ------------------------------- --------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**             **Descrição / regra**

  **ID_Prognostico**              *identificador*             ---

  **ID_Processo**                 *referência (Cad_Processo)* ---

  **Data_Avaliacao**              *data*                      ---

  **ID_Participante_Avaliador**   *referência                 Advogado interno ou externo que emitiu o
                                  (Cad_Participante)*         parecer.

  **Classificacao_Risco**         *enumeração {provavel,      ---
                                  possivel, remoto}*          

  **Valor_Estimado_Perda**        *número, opcional*          ---

  **Base_Estimativa**             *enumeração {laudo_externo, ---
                                  avaliacao_interna,          
                                  valor_causa,                
                                  calculo_pericial, outro}*   

  **Fundamentacao**               *texto*                     ---

  **Tratamento_Sugerido**         *enumeração {provisionar,   Calculado e armazenado pelo CPC 25 a
                                  divulgar_sem_provisao,      partir de Classificacao_Risco: provável
                                  sem_registro}*              = provisionar; possível =
                                                              divulgar_sem_provisao; remoto =
                                                              sem_registro.

  **Tratamento_Contabil**         *enumeração {provisionar,   A decisão da empresa. Começa igual à
                                  divulgar_sem_provisao,      sugestão e pode ser mudada por quem tem
                                  sem_registro}*              alçada.

  **Justificativa_Tratamento**    *texto, opcional*           Obrigatória quando Tratamento_Contabil
                                                              difere de Tratamento_Sugerido. O
                                                              contador e o auditor leem essa
                                                              justificativa; a divergência do CPC 25
                                                              fica visível no relatório de
                                                              contingências.

  **Valor_Provisionado**          *número*                    Igual a Valor_Estimado_Perda quando
                                                              Tratamento_Contabil = provisionar; zero
                                                              nos demais.

  **Valor_Divulgado**             *número*                    Valor a divulgar em nota explicativa
                                                              quando Tratamento_Contabil =
                                                              divulgar_sem_provisao.

  **ID_Lote**                     *referência                 Lançamento da diferença de provisão
                                  (Mov_Lote_Lancamento,       contra a avaliação anterior.
                                  opcional)*                  

  **ID_Instancia_Aprovacao**      *referência                 Mudança de classificação ou de valor
                                  (Mov_Aprovacao_Instancia,   acima do limite da régua de aprovação da
                                  opcional)*                  Fase 0 exige aprovação.

  **Vigencia_Inicio**             *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                      Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**             *texto, opcional*           Por que esta versão foi criada.
  ------------------------------- --------------------------- ----------------------------------------

Como a provisão sai: a provisão nasce da decisão da empresa
(Tratamento_Contabil), e não da classificação de risco isolada. Quando a
nova avaliação aumenta o valor provisionado, o lote sai com Origem_Tipo
= provisao_contingencia; quando diminui ou muda para possível ou remoto,
com reversao_provisao_contingencia; a atualização monetária e os juros
da provisão saem como atualizacao_provisao_contingencia. Os três valores
são novos em Mov_Lote_Lancamento.Origem_Tipo. O contador escolhe as
contas de resultado e de passivo no Motor de Regras, como nas demais
provisões da Fase 0; o Jurídico não conhece plano de contas.

4.3. Depósitos judiciais e garantias

Mov_Processo_Deposito_Garantia

Nova. Depósito judicial ou recursal e qualquer garantia oferecida ou
tomada no processo (seguro-garantia, carta de fiança, penhora, bloqueio,
caução). Quando o depósito é integral e suspende a exigibilidade de
tributo, é Mov_Processo_Suspensao que aponta para ele.

*Vigência: não --- o saldo e as mudanças estão em
Mov_Processo_Deposito_Movimento.*

  ----------------------------- ---------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**        **Descrição / regra**

  **ID_Deposito_Garantia**      *identificador*        ---

  **ID_Processo**               *referência            ---
                                (Cad_Processo)*        

  **Tipo_Garantia**             *enumeração            ---
                                {deposito_judicial,    
                                deposito_recursal,     
                                seguro_garantia,       
                                carta_fianca, penhora, 
                                bloqueio_judicial,     
                                caucao, outro}*        

  **Data_Constituicao**         *data*                 ---

  **Valor_Original**            *número*               ---

  **Data_Vencimento**           *data, opcional*       Apólice ou fiança com prazo.

  **ID_Participante_Emissor**   *referência            Seguradora ou banco.
                                (Cad_Participante,     
                                opcional)*             

  **Numero_Documento**          *código (40),          Guia, apólice ou carta de fiança.
                                opcional*              

  **ID_Conta_Bancaria**         *referência            Conta judicial ou conta debitada.
                                (Cad_Conta_Bancaria,   
                                opcional)*             

  **ID_Baixa**                  *referência            Pagamento que originou o depósito,
                                (Mov_Titulo_Baixa,     quando passou por Contas a Pagar.
                                opcional)*             

  **ID_Documento**              *referência            ---
                                (Cad_Documento,        
                                opcional)*             

  **Situacao**                  *enumeração {vigente,  ---
                                levantado,             
                                convertido_em_renda,   
                                substituido,           
                                expirado}*             

  **Data_Encerramento**         *data, opcional*       ---
  ----------------------------- ---------------------- ----------------------------------------

Mov_Processo_Deposito_Movimento

Nova. Cada movimento do depósito, que gera lançamento contábil próprio.

*Vigência: não.*

  --------------------------- ----------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                     **Descrição / regra**

  **ID_Deposito_Movimento**   *identificador*                     ---

  **ID_Deposito_Garantia**    *referência                         ---
                              (Mov_Processo_Deposito_Garantia)*   

  **Tipo_Movimento**          *enumeração {constituicao,          ---
                              complemento, atualizacao,           
                              levantamento, conversao_em_renda}*  

  **Data_Movimento**          *data*                              ---

  **Valor**                   *número*                            ---

  **ID_Lote**                 *referência (Mov_Lote_Lancamento,   Origem_Tipo = deposito_judicial
                              opcional)*                          (constituição e complemento),
                                                                  atualizacao_deposito_judicial ou
                                                                  levantamento_deposito_judicial
                                                                  (levantamento e conversão em renda).
  --------------------------- ----------------------------------- ----------------------------------------

4.4. Substituições e vínculos com os demais módulos

  ---------------------------------------------------- ------------------------------------- ----------------
  **Onde**                                             **Mudança**                           **Módulo**

  **Cad_Rh_Processo_Administrativo_Judicial (Folha &   Aposentada. Vira parágrafo histórico. *Folha & RH*
  RH)**                                                O número passa para Cad_Processo, e o 
                                                       código de suspensão do eSocial passa  
                                                       para Mov_Processo_Suspensao.          

  **Cad_Rh_Pensao_Alimenticia.ID_Processo_Judicial**   Passa a apontar para Cad_Processo     *Folha & RH*
                                                       (área família ou civil).              

  **Mov_Rh_Processo_Disciplinar.ID_Processo**          Renomeado para                        *Folha & RH*
                                                       ID_Processo_Disciplinar: o nome hoje  
                                                       colide com a chave de Cad_Processo    
                                                       (seção 10). É sindicância ou PAD      
                                                       interno, não contencioso.             

  **Cad_Documento_Retencao.Sob_Processo_Judicial**     Campo booleano sai; entra ID_Processo *Fase 0*
                                                       (opcional). O sistema calcula a       
                                                       guarda suspensa enquanto o processo   
                                                       estiver em andamento ou suspenso,     
                                                       judicial ou administrativo (V-12).    

  **Mov_Titulo_Retencao**                              Ganha ID_Processo_Suspensao           *Contabilidade &
                                                       (opcional) e Valor_Suspenso           Fiscal*
                                                       (opcional) para a retenção suspensa   
                                                       por decisão (R-1070, R-4010, R-4020). 
                                                       Cno passa de 12 para 30 posições,     
                                                       igual ao código da obra decidido no   
                                                       Bloco 2.                              

  **Mov_Apuracao_Irpj_Csll**                           Ganha ID_Processo_Suspensao           *Contabilidade &
                                                       (opcional) e Valor_Suspenso           Fiscal*
                                                       (opcional): parte do tributo com      
                                                       exigibilidade suspensa, como a do     
                                                       acréscimo da LC 224/2025 sob liminar. 

  **Mov_Lote_Lancamento.Origem_Tipo**                  Novos valores: provisao_contingencia, *Fase 0*
                                                       reversao_provisao_contingencia,       
                                                       atualizacao_provisao_contingencia,    
                                                       deposito_judicial,                    
                                                       atualizacao_deposito_judicial,        
                                                       levantamento_deposito_judicial,       
                                                       distribuicao_lucro e                  
                                                       juros_capital_proprio.                

  **Mov_Titulo.Origem_Tipo**                           Novos valores: processo_judicial      *Contas a
                                                       (condenação, acordo, custas e         Pagar/Receber*
                                                       honorários pagos),                    
                                                       processo_trabalhista e                
                                                       distribuicao_lucro.                   

  **Cad_Bloco_Fechamento**                             Novo bloco "juridico": trava criação  *Fase 0*
                                                       e alteração de prognóstico, movimento 
                                                       de depósito e deliberação de          
                                                       distribuição de lucros em competência 
                                                       fechada.                              
  ---------------------------------------------------- ------------------------------------- ----------------

4.5. Suspensão de exigibilidade (S-1070, R-1070, LC 224)

O processo pode suspender a cobrança de um tributo por liminar,
depósito, tutela ou sentença (CTN art. 151). O eSocial (S-1070) e a
Reinf (R-1070) pedem que essa suspensão seja cadastrada antes de ser
usada na declaração. Uma entidade só serve às duas obrigações e aos usos
internos: a retenção, o estabelecimento do eSocial, a lotação, a
apuração de IRPJ e CSLL. É a peça que liga o processo à tributação. As
liminares contra a LC 224/2025 usam o mesmo caminho: o Tribunal Regional
Federal decide caso a caso e há ações diretas de inconstitucionalidade
pendentes (7936 e 7982; resultado não confirmado), então o sistema
guarda a decisão e o efeito de cada empresa, sem assumir qual lado
vence.

Mov_Processo_Suspensao

Nova. Uma suspensão de exigibilidade que um processo concede sobre um
tributo ou contribuição. A vigência é a da eficácia da decisão.

*Vigência: sim --- a liminar vale de uma data a outra; cassação ou
revogação encerra a vigência. O envio ao eSocial e à Reinf fica em
Mov_Esocial_Evento e no evento da Reinf.*

  ----------------------------- ---------------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**                    **Descrição / regra**

  **ID_Processo_Suspensao**     *identificador*                    ---

  **ID_Processo**               *referência (Cad_Processo)*        ---

  **ID_Indicativo_Suspensao**   *referência (Cad_Classe_Sistema,   indSusp: liminar, depósito, tutela
                                domínio =                          antecipada, sentença, acórdão e demais
                                codigo_suspensao_esocial)*         valores (01 a 13, 90 e 92). Mesmo
                                                                   domínio já existente; a igualdade da
                                                                   lista entre eSocial e Reinf não foi
                                                                   confirmada.

  **Codigo_Suspensao**          *código (14), opcional*            codSusp: número da decisão, do depósito
                                                                   ou do ato que suspende.

  **Data_Decisao**              *data*                             dtDecisao.

  **Deposito_Integral**         *booleano*                         indDeposito.

  **ID_Deposito_Garantia**      *referência                        O depósito que sustenta a suspensão.
                                (Mov_Processo_Deposito_Garantia,   
                                opcional)*                         

  **ID_Imposto**                *referência (Cad_Imposto,          Tributo ou contribuição que a decisão
                                opcional)*                         alcança.

  **Abrangencia**               *enumeração                        Escopo da decisão dentro do tributo.
                                {contribuicao_previdenciaria, rat, 
                                fap, terceiros, irrf_retencao,     
                                pis_cofins, irpj_csll,             
                                acrescimo_lc_224, outra}*          

  **Situacao_Eficacia**         *enumeração {vigente, cassada,     ---
                                revogada, transitada_em_julgado}*  

  **Observacao**                *texto, opcional*                  ---

  **Vigencia_Inicio**           *data*                             Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                             Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*                  Por que esta versão foi criada.
  ----------------------------- ---------------------------------- ----------------------------------------

4.6. Decisão da empresa sobre o risco: o acréscimo da LC 224

Requisito de Alberto: o sistema considera sempre a majoração da LC
224/2025 no cálculo, e a empresa decide se cumpre ou assume o risco,
porque o assunto está na Justiça e não há clareza. Ou seja, a apuração
de IRPJ e CSLL calcula os dois valores (com e sem o acréscimo), e as
escolhas ficam com a empresa: pagar ou não pagar, depositar em juízo ou
não, lançar provisão ou não. Cada uma é uma decisão registrada, aprovada
e rastreável. O mesmo desenho serve depois para outra matéria
contestada, porque a abrangência é um domínio.

Mov_Apuracao_Decisao_Risco

Nova (Contabilidade & Fiscal, referenciando o Jurídico). A decisão da
empresa, por apuração e por matéria contestada, de recolher ou não o
valor em discussão.

*Vigência: não --- a mudança de decisão (por decisão judicial nova, por
exemplo) é outro registro, que substitui o anterior na apuração
retificadora.*

  ------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                    **Descrição / regra**

  **ID_Decisao_Risco**           *identificador*                    ---

  **ID_Apuracao_Irpj**           *referência                        ---
                                 (Mov_Apuracao_Irpj_Csll)*          

  **ID_Abrangencia_Risco**       *referência (Cad_Classe_Sistema,   acrescimo_lc_224 na carga inicial.
                                 domínio =                          Outras matérias contestadas entram como
                                 abrangencia_risco_fiscal)*         novo valor do domínio.

  **Valor_Com_Majoracao**        *número*                           Tributo calculado considerando a
                                                                    majoração. Calculado e armazenado.

  **Valor_Sem_Majoracao**        *número*                           Tributo calculado sem a majoração.
                                                                    Calculado e armazenado.

  **Valor_Em_Discussao**         *número*                           Diferença entre os dois. Calculado e
                                                                    armazenado.

  **Decisao_Recolhimento**       *enumeração {recolher,             recolher: paga a majoração.
                                 nao_recolher}*                     nao_recolher: a empresa não paga o valor
                                                                    em discussão.

  **ID_Processo_Suspensao**      *referência                        Decisão judicial que ampara o não
                                 (Mov_Processo_Suspensao,           recolhimento, quando existe (liminar,
                                 opcional)*                         depósito). Sem ela, o não recolhimento é
                                                                    risco assumido pela empresa.

  **Deposita_Em_Juizo**          *booleano*                         A empresa decide se deposita o valor em
                                                                    juízo. Vale com ou sem processo
                                                                    suspendendo a exigibilidade; o depósito
                                                                    integral é o que a suspende quando não
                                                                    há liminar.

  **ID_Deposito_Garantia**       *referência                        Obrigatório quando Deposita_Em_Juizo.
                                 (Mov_Processo_Deposito_Garantia,   
                                 opcional)*                         

  **ID_Prognostico**             *referência                        Avaliação de risco e decisão de
                                 (Mov_Processo_Prognostico,         provisionar, divulgar ou nada registrar
                                 opcional)*                         (seção 4.2). Obrigatória em
                                                                    nao_recolher: é ali que a empresa decide
                                                                    se lança provisão.

  **Valor_Nao_Recolhido**        *número*                           Parte de Valor_Em_Discussao que a
                                                                    empresa decidiu não pagar. Alimenta
                                                                    Mov_Apuracao_Irpj_Csll.Valor_Suspenso
                                                                    quando amparado.

  **Valor_Encargos_Estimados**   *número, opcional*                 Multa e juros que incidiriam se a
                                                                    empresa perder, para dimensionar o
                                                                    risco.

  **Justificativa**              *texto*                            Por que a empresa decidiu assim.

  **ID_Participante_Decisor**    *referência (Cad_Participante)*    ---

  **ID_Instancia_Aprovacao**     *referência                        A decisão passa pela régua de aprovação
                                 (Mov_Aprovacao_Instancia)*         da Fase 0, por faixa de
                                                                    Valor_Em_Discussao.

  **Data_Decisao**               *data*                             ---

  **ID_Titulo**                  *referência (Mov_Titulo,           Guia do valor recolhido.
                                 opcional)*                         
  ------------------------------ ---------------------------------- ----------------------------------------

Regras: enquanto houver valor em discussão sem decisão registrada, a
apuração fica com pendência e não pode ser confirmada (Status =
confirmada); o cálculo do LALUR e da ECF continua com a majoração, e o
valor não recolhido aparece como tributo devido não pago; se a empresa
decidir provisionar, o lançamento sai pelo prognóstico
(provisao_contingencia) e é revertido se ela ganhar
(reversao_provisao_contingencia); se decidir depositar, o depósito e
seus movimentos seguem a seção 4.3 e o valor sai do caixa para a conta
de depósito. O sistema sugere o tratamento pelo CPC 25, mas não impõe:
mostra os dois valores, o encargo estimado e o prognóstico vigente do
processo, quando existir, e registra o que a empresa decidiu, com
justificativa quando diverge da sugestão. mostra os dois valores, o
encargo estimado e o prognóstico vigente do processo, quando existir, e
registra o que a empresa decidiu. O resultado final das ADIs 7936 e 7982
e a divergência entre os tribunais regionais não alteram a estrutura.

4.7. Perícia: acompanhamento, perito, assistentes técnicos e fase

Requisito de Alberto: o processo pode passar por perícia, e o sistema
acompanha a perícia --- quem é o perito, quem são os assistentes
técnicos e em que momento ela está. O rito segue a prova pericial do
Código de Processo Civil (arts. 464 a 480): o juízo determina, nomeia o
perito, fixa honorários, as partes indicam assistentes técnicos e
apresentam quesitos, há a diligência, o laudo e a manifestação das
partes sobre ele. A fase atual é sempre a última do histórico de fases,
e a data do laudo aciona a reavaliação do prognóstico (seção 4.2).

Mov_Processo_Pericia

Nova. Uma perícia dentro de um processo. Um processo pode ter mais de
uma (contábil e médica, por exemplo).

*Vigência: não --- o andamento da perícia está em
Mov_Processo_Pericia_Fase.*

  -------------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                    **Descrição / regra**

  **ID_Pericia**                         *identificador*                    ---

  **ID_Processo**                        *referência (Cad_Processo)*        ---

  **ID_Juizo**                           *referência (Mov_Processo_Juizo,   O juízo que determinou a perícia.
                                         opcional)*                         

  **ID_Tipo_Pericia**                    *referência (Cad_Classe_Sistema,   contabil, medica, engenharia,
                                         domínio = tipo_pericia)*           insalubridade_periculosidade,
                                                                            grafotecnica, informatica_forense,
                                                                            avaliacao_de_bens, outra.

  **Objeto**                             *texto*                            O que o juízo mandou periciar.

  **Requerente**                         *enumeração {mlegate,              ---
                                         parte_contraria, juizo_de_oficio}* 

  **Data_Determinacao**                  *data*                             ---

  **Responsavel_Honorarios**             *enumeração {mlegate,              ---
                                         parte_contraria, dividido,         
                                         justica_gratuita}*                 

  **Valor_Honorarios_Proposto**          *número, opcional*                 Proposta do perito.

  **Valor_Honorarios_Fixado**            *número, opcional*                 Valor arbitrado pelo juízo.

  **ID_Deposito_Garantia**               *referência                        Depósito dos honorários, quando a
                                         (Mov_Processo_Deposito_Garantia,   Mlegate é a responsável.
                                         opcional)*                         

  **ID_Titulo_Honorarios**               *referência (Mov_Titulo,           Título a pagar dos honorários
                                         opcional)*                         (Origem_Tipo = processo_judicial).

  **ID_Fase_Atual**                      *referência (Cad_Classe_Sistema,   Calculada e armazenada: a última fase de
                                         domínio = fase_pericia)*           Mov_Processo_Pericia_Fase.

  **Data_Prazo_Proxima_Etapa**           *data, opcional*                   Calculada e armazenada a partir do prazo
                                                                            da última fase. Alimenta o aviso de
                                                                            prazo da Fase 0.

  **Data_Laudo**                         *data, opcional*                   ---

  **ID_Documento_Laudo**                 *referência (Cad_Documento,        Laudo no GED. Em perícia médica ou de
                                         opcional)*                         insalubridade, a classe do documento é
                                                                            sensível (seção 5.2).

  **Resultado_Laudo**                    *enumeração {pendente, favoravel,  Do ponto de vista da Mlegate.
                                         parcialmente_favoravel,            
                                         desfavoravel}*                     

  **Valor_Apurado_Laudo**                *número, opcional*                 Valor que o laudo apura. Serve de base
                                                                            ao prognóstico (Base_Estimativa =
                                                                            calculo_pericial).

  **Reavaliacao_Prognostico_Pendente**   *booleano*                         Calculado e armazenado: verdadeiro
                                                                            quando há laudo e nenhuma avaliação de
                                                                            Mov_Processo_Prognostico posterior à
                                                                            data do laudo.

  **ID_Ambiente_Trabalho**               *referência                        Na perícia de insalubridade ou
                                         (Cad_Rh_Ambiente_Trabalho,         periculosidade, o ambiente periciado.
                                         opcional)*                         
  -------------------------------------- ---------------------------------- ----------------------------------------

Mov_Processo_Pericia_Fase

Nova. O histórico das fases da perícia: em que momento ela se encontra e
por onde passou.

*Vigência: não --- registra um evento.*

  --------------------------------- -------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**            **Descrição / regra**

  **ID_Pericia_Fase**               *identificador*            ---

  **ID_Pericia**                    *referência                ---
                                    (Mov_Processo_Pericia)*    

  **ID_Fase_Pericia**               *referência                determinada, perito_nomeado,
                                    (Cad_Classe_Sistema,       proposta_de_honorarios,
                                    domínio = fase_pericia)*   honorarios_fixados,
                                                               honorarios_depositados,
                                                               assistentes_e_quesitos_indicados,
                                                               diligencia_agendada,
                                                               diligencia_realizada, laudo_entregue,
                                                               manifestacao_sobre_laudo,
                                                               esclarecimentos_solicitados,
                                                               laudo_complementar, encerrada,
                                                               cancelada. A lista é do sistema, e não
                                                               oficial, e acompanha o rito; os códigos
                                                               são numerados na ordem usual (10, 20,
                                                               30...), mas a perícia pode pular ou
                                                               repetir fases.

  **Data_Hora_Fase**                *data/hora*                ---

  **Data_Prazo**                    *data, opcional*           Prazo da etapa seguinte, quando a fase
                                                               abre um.

  **ID_Andamento_Origem**           *referência                O andamento do processo que registrou a
                                    (Mov_Processo_Andamento,   fase.
                                    opcional)*                 

  **ID_Participante_Responsavel**   *referência                Quem na Mlegate acompanha a etapa.
                                    (Cad_Participante,         
                                    opcional)*                 

  **Observacao**                    *texto, opcional*          ---
  --------------------------------- -------------------------- ----------------------------------------

Mov_Processo_Pericia_Profissional

Nova. O perito e os assistentes técnicos da perícia. Os dados de contato
saem de Cad_Participante; o registro no conselho profissional fica aqui.

*Vigência: sim --- a substituição do perito ou do assistente é uma nova
versão, com o motivo.*

  -------------------------------------- -------------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                        **Descrição / regra**

  **ID_Pericia_Profissional**            *identificador*                        ---

  **ID_Pericia**                         *referência (Mov_Processo_Pericia)*    ---

  **ID_Participante**                    *referência (Cad_Participante)*        Pessoa física ou empresa.

  **Papel**                              *enumeração {perito_judicial,          ---
                                         assistente_tecnico_mlegate,            
                                         assistente_tecnico_parte_contraria}*   

  **ID_Conselho_Profissional**           *referência (Cad_Classe_Sistema,       CRC, CREA, CRM, CORECON, CAU e outros.
                                         domínio = conselho_profissional,       
                                         opcional)*                             

  **Numero_Registro**                    *código (20), opcional*                ---

  **ID_Estado_Registro**                 *referência (Cad_Estado, opcional)*    ---

  **Especialidade**                      *texto, opcional*                      ---

  **Data_Indicacao**                     *data*                                 Nomeação do perito ou indicação do
                                                                                assistente.

  **Data_Fim**                           *data, opcional*                       Substituição ou dispensa.

  **Impedimento_Ou_Suspeicao_Arguida**   *booleano*                             ---

  **Data_Arguicao**                      *data, opcional*                       ---

  **Resultado_Arguicao**                 *enumeração {pendente, acolhida,       ---
                                         rejeitada}, opcional*                  

  **Valor_Honorarios_Acordado**          *número, opcional*                     Só do assistente técnico da Mlegate.

  **ID_Contrato_Honorarios**             *referência (Cad_Gestao_Contrato,      ---
                                         opcional)*                             

  **Data_Parecer**                       *data, opcional*                       Parecer do assistente técnico sobre o
                                                                                laudo.

  **ID_Documento_Parecer**               *referência (Cad_Documento, opcional)* ---

  **Vigencia_Inicio**                    *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                       *data*                                 Último dia em que esta versão vale
                                                                                (inclusive). Sempre preenchida:
                                                                                31/12/9999 quando o fim é indefinido
                                                                                (versão vigente).

  **Motivo_Vigencia**                    *texto, opcional*                      Por que esta versão foi criada.
  -------------------------------------- -------------------------------------- ----------------------------------------

Mov_Processo_Pericia_Quesito

Nova. Os quesitos da perícia e as respostas do perito.

*Vigência: não.*

  --------------------- ------------------------- ----------------------------------------
  **Campo**             **Tipo lógico**           **Descrição / regra**

  **ID_Quesito**        *identificador*           ---

  **ID_Pericia**        *referência               ---
                        (Mov_Processo_Pericia)*   

  **Autoria**           *enumeração {mlegate,     ---
                        parte_contraria, juizo}*  

  **Numero_Quesito**    *número*                  ---

  **Texto_Quesito**     *texto*                   ---

  **Resposta_Perito**   *texto, opcional*         ---

  **Data_Resposta**     *data, opcional*          ---
  --------------------- ------------------------- ----------------------------------------

Ligações: Mov_Processo_Andamento ganha ID_Pericia (opcional), para o
andamento que trata da perícia; o pagamento dos honorários usa Contas a
Pagar e o depósito da seção 4.3; a mudança de fase que passa por laudo
entregue gera o aviso de reavaliação do prognóstico. O laudo em perícia
médica ou de insalubridade é dado de saúde: a classe de documento
correspondente é sensível.

5\. Escopo de Acesso, Dado Sensível e Validação de Dados Provisórios
(V-13, J-03)

5.1. Escopo genérico do usuário

Cada módulo criou a sua restrição de acesso: Estoque restringe por
local, produto e classificação; Folha & RH por filial, departamento e
área de RH; a régua de aprovação por valor de dimensão contábil. A
decisão de Alberto é um único cadastro genérico e a aposentadoria dos
três.

Cad_Usuario_Escopo

Nova (Fase 0). Restrição de dados por usuário: em cada módulo, o usuário
só enxerga ou só age sobre os registros dos tipos indicados.

*Vigência: sim --- o escopo muda com a função do usuário e o histórico
serve à auditoria de acesso.*

  ------------------------ ------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**           **Descrição / regra**

  **ID_Usuario_Escopo**    *identificador*           ---

  **ID_Usuario**           *referência               ---
                           (Cad_Usuario)*            

  **Modulo**               *texto*                   Mesmo valor de Cad_Permissao.Modulo.
                                                     "aprovacao" para as restrições da régua.

  **ID_Tipo_Restricao**    *referência               filial, departamento, area_rh,
                           (Cad_Classe_Sistema,      local_estoque, produto,
                           domínio =                 classificacao_produto,
                           tipo_restricao_escopo)*   valor_dimensao_contabil.

  **ID_Valor_Restricao**   *referência genérica*     Registro restringido, conforme o tipo (a
                                                     mesma técnica de
                                                     Cad_Estoque_Escopo_Usuario, que já usava
                                                     um identificador genérico).

  **ID_Aprovador**         *referência               Só nas restrições de aprovação: a
                           (Cad_Regua_Aprovador,     restrição vale para o aprovador daquela
                           opcional)*                faixa, e não para toda aprovação do
                                                     usuário. Ajuste ao que foi decidido,
                                                     aprovado por Alberto e explicado abaixo.

  **Vigencia_Inicio**      *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                    Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*         Por que esta versão foi criada.
  ------------------------ ------------------------- ----------------------------------------

Regra de combinação: linhas do mesmo tipo somam (o usuário vê a filial 1
ou a filial 2); linhas de tipos diferentes se cruzam (a filial 1 e o
departamento X). Usuário sem nenhuma linha de um tipo no módulo não tem
restrição desse tipo. Premissa aprovada por Alberto.

Ajuste ao decidido (aprovado por Alberto): Cad_Regua_Aprovador_Escopo
não é escopo do usuário, é escopo do aprovador de uma faixa (o mesmo
usuário pode aprovar dimensões diferentes em faixas diferentes). Por
isso o genérico ganha ID_Aprovador opcional. Sem esse campo, a migração
perderia a ligação com a faixa.

  -------------------------------- ------------------------------------- --------------
  **Entidade aposentada**          **Como migra**                        **Situação**

  **Cad_Estoque_Escopo_Usuario**   Tipo_Escopo → ID_Tipo_Restricao       *Aposentada*
                                   (local_estoque, produto,              
                                   classificacao_produto); ID_Escopo →   
                                   ID_Valor_Restricao; Modulo = estoque  

  **Cad_Rh_Escopo_Usuario**        ID_Filial, ID_Departamento,           *Aposentada*
                                   ID_Area_Rh → uma linha por valor      
                                   preenchido (filial, departamento,     
                                   area_rh); Modulo = folha_rh. Corrige  
                                   a falta de vigência da entidade       
                                   antiga.                               

  **Cad_Regua_Aprovador_Escopo**   ID_Aprovador → ID_Aprovador;          *Aposentada*
                                   ID_Valor_Dimensao →                   
                                   ID_Valor_Restricao                    
                                   (valor_dimensao_contabil); ID_Usuario 
                                   sai do participante do aprovador;     
                                   Modulo = aprovacao                    
  -------------------------------- ------------------------------------- --------------

As três aposentadas viram parágrafo histórico, o mesmo tratamento de
Cad_Estoque_Periodo_Custo_Medio e de Cad_ClassTrib, e deixam de aparecer
como entidades no modelo ER.

5.2. Cadastro de dado sensível e a permissão "ver dado sensível"

Dado sensível é o do art. 11 da LGPD: origem racial ou étnica, convicção
religiosa, opinião política, filiação sindical, saúde, vida sexual, dado
genético ou biométrico. O dicionário tem pouco dele hoje, e vai ter mais
(deficiência, atestados, ASO). O cadastro diz quais campos são
sensíveis; o sistema esconde o valor de quem não tem permissão e
registra quem viu.

Cad_Dado_Sensivel

Nova (Fase 0). Catálogo dos campos sensíveis do dicionário.

*Vigência: sim --- um campo passa a ser tratado como sensível a partir
de uma data.*

  ----------------------------- --------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**             **Descrição / regra**

  **ID_Dado_Sensivel**          *identificador*             ---

  **ID_Dado_Sensivel_Versao**   *identificador da versão*   Chave primária da versão --- mestre
                                                            referenciado.

  **Entidade**                  *texto --- identidade*      Nome da entidade, como no dicionário.

  **Campo**                     *texto --- identidade*      Nome do campo. "\*" quando a entidade
                                                            inteira é sensível (ex.:
                                                            Cad_Participante_Deficiencia).

  **ID_Categoria_Sensivel**     *referência                 origem_racial_etnica,
                                (Cad_Classe_Sistema,        convicao_religiosa, opiniao_politica,
                                domínio =                   filiacao_sindical, saude, vida_sexual,
                                categoria_dado_sensivel)*   genetico, biometrico.

  **ID_Base_Legal**             *referência                 Base do art. 11 que autoriza o
                                (Cad_Classe_Sistema,        tratamento (obrigação legal, tutela da
                                domínio = base_legal_lgpd)* saúde, consentimento, exercício regular
                                                            de direitos, entre outras).

  **Mascarar_Por_Padrao**       *booleano*                  Verdadeiro: a tela mostra o valor
                                                            mascarado a quem não tem a permissão.

  **Registrar_Acesso**          *booleano*                  Verdadeiro: cada visualização vai para
                                                            Mov_Acesso_Dado_Sensivel.

  **Vigencia_Inicio**           *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                      Último dia em que esta versão vale
                                                            (inclusive). Sempre preenchida:
                                                            31/12/9999 quando o fim é indefinido
                                                            (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*           Por que esta versão foi criada.
  ----------------------------- --------------------------- ----------------------------------------

Mov_Acesso_Dado_Sensivel

Nova (Fase 0). Registro de acesso: quem viu, quando, o quê. A negativa
por falta de permissão também fica registrada.

*Vigência: não --- registra um evento.*

  ---------------------- ------------------------ ----------------------------------------
  **Campo**              **Tipo lógico**          **Descrição / regra**

  **ID_Acesso**          *identificador*          ---

  **ID_Usuario**         *referência              ---
                         (Cad_Usuario)*           

  **ID_Dado_Sensivel**   *referência              ---
                         (Cad_Dado_Sensivel)*     

  **ID_Registro**        *referência genérica*    Registro consultado.

  **Data_Hora**          *data/hora*              ---

  **Acao**               *enumeração {visualizou, ---
                         exportou, alterou,       
                         negado_sem_permissao}*   

  **Canal**              *enumeração {tela,       ---
                         relatorio, exportacao,   
                         api}*                    

  **Motivo**             *texto, opcional*        Justificativa pedida em exportação.
  ---------------------- ------------------------ ----------------------------------------

Cad_Permissao.Acao ganha o valor ver_dado_sensivel. Sem ela, o valor
aparece mascarado e o acesso vira uma linha de log; com ela, aparece e
vira linha de log de qualquer forma. Para documentos,
Cad_Documento_Classe ganha ID_Categoria_Sensivel (opcional): a classe
ASO, atestado, laudo de PCD ou prontuário ocupacional torna sensíveis
todos os seus documentos, e a permissão vale para abrir o arquivo.

Carga inicial proposta, achada na varredura do dicionário:
Mov_Processo_Pericia (quando o tipo é médica ou de insalubridade),
Cad_Participante_Dados_Pessoa_Fisica.Cor_Raca (origem racial),
Cad_Participante_Deficiencia inteira e
Cad_Participante_Dados_Pessoa_Fisica.Reabilitado_Inss (saúde),
Mov_Rh_Ficha_Evento.Detalhe e Mov_Rh_Estabilidade_Provisoria
(afastamento, acidente, gestação: saúde), Cad_Pre_Cadastro.Dados_Basicos
e as classes de documento de saúde ocupacional (seção 9). A biometria do
ponto não é modelada: o modelo guarda a marcação, e o gabarito
biométrico fica no relógio ou no aplicativo. Filiação sindical: o
dicionário guarda o enquadramento da categoria
(Cad_Rh_Categoria_Sindical), que é do cargo e não do trabalhador; o
desconto da contribuição sindical do vínculo ainda não existe e, quando
existir, entra no catálogo. A lista final é fechada na consolidação, por
nova varredura.

5.3. Validação de dados legais provisórios

Requisito de Alberto: os valores legais que entram na carga inicial
(faixas do INSS e do IRRF, parâmetros do IRRF e da Lei 15.270/2025,
parâmetros de dividendos e de LGPD) entram como provisórios, com uma
tela de validação pelo RH e pelo contador, e só depois disso são
efetivados. O mecanismo reaproveita a régua de aprovação da Fase 0, em
vez de criar uma estrutura nova: uma área de aprovação chamada
validacao_dado_legal, com dois aprovadores obrigatórios (o de RH e o de
contabilidade), e a tela de validação é a caixa de aprovação filtrada
nessa área.

  ---------------------------- ------------------------------------- -------------
  **Elemento**                 **Como funciona**                     

  **Situacao_Dado**            Campo novo nas entidades de parâmetro 
                               legal:                                
                               Cad_Rh_Tabela_Progressiva_Faixa,      
                               Cad_Rh_Parametro_Irrf,                
                               Cad_Distribuicao_Lucro_Parametro e    
                               Cad_Lgpd_Parametro. Valores:          
                               provisorio e validado. A carga        
                               inicial sempre entra provisorio.      

  **ID_Instancia_Aprovacao**   Aponta a instância de aprovação em    
                               que RH e contador validaram.          
                               Situacao_Dado passa a validado quando 
                               as duas aprovações obrigatórias       
                               existem; rejeição devolve o registro  
                               para edição.                          

  **Uso do dado provisório**   Premissa, salvo objeção: o dado       
                               provisório calcula normalmente em     
                               simulação e em folha aberta, com      
                               aviso na tela; fechar a folha real,   
                               gerar guia ou pagar distribuição de   
                               lucros com dado provisório exige que  
                               ele esteja validado. Sem a validação, 
                               o fechamento fica com pendência.      

  **Nova versão**              Toda nova versão de valor legal (nova 
                               faixa, novo ano, nova alíquota) nasce 
                               provisória e passa pelo mesmo         
                               caminho, o que atende também às       
                               mudanças de lei.                      

  **Outros valores             Proposta, salvo objeção: estender o   
  provisórios**                mesmo campo às linhas de              
                               Cad_Regra_Imobiliaria_Composicao (a   
                               divisão do 1,92% e do 0,47% entre     
                               IRPJ e CSLL e a primeira competência  
                               do RET, que o Bloco 2 deixou como     
                               carga provisória).                    
  ---------------------------- ------------------------------------- -------------

6\. Societário e Distribuição de Lucros (J-05, V-28)

Cad_Empresa_Socio e Cad_Empresa_Responsavel ficam na Fase 0, como
decidido. O Jurídico acrescenta o que faltava em volta deles: o capital
social, os atos que criam e mudam a sociedade, e a distribuição de
lucros e de juros sobre o capital próprio. A distribuição é o que
alimenta os valores pagos por sócio do registro Y600 da ECF, que o Bloco
2 deixou esperando (V-28); o pró-labore vem da folha.

6.1. Capital social e atos societários

Mov_Ato_Societario

Nova. Contrato social, alteração, ata de assembleia ou de reunião,
distrato e demais atos que mudam a sociedade ou deliberam sobre ela, com
o arquivamento na Junta Comercial.

*Vigência: não --- registra o ato. Ato de retificação é outro registro.*

  ------------------------- ----------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**         **Descrição / regra**

  **ID_Ato_Societario**     *identificador*         ---

  **ID_Empresa**            *referência             ---
                            (Cad_Empresa)*          

  **ID_Tipo_Ato**           *referência             contrato_social, alteracao_contratual,
                            (Cad_Classe_Sistema,    distrato, ata_assembleia,
                            domínio =               ata_reuniao_socios, ata_conselho,
                            tipo_ato_societario)*   ata_diretoria,
                                                    protocolo_incorporacao_cisao_fusao.

  **Data_Ato**              *data*                  ---

  **Descricao**             *texto*                 O que o ato decide.

  **ID_Junta_Comercial**    *referência             ---
                            (Cad_Junta_Comercial,   
                            opcional)*              

  **Numero_Arquivamento**   *código (até 20),       NIRE ou número do protocolo de
                            opcional*               arquivamento.

  **Data_Arquivamento**     *data, opcional*        ---

  **ID_Documento**          *referência             O ato assinado, no GED.
                            (Cad_Documento,         
                            opcional)*              

  **ID_Ato_Retificado**     *referência             ---
                            (Mov_Ato_Societario,    
                            autorreferência,        
                            opcional)*              

  **Situacao**              *enumeração {rascunho,  ---
                            assinado, arquivado,    
                            cancelado}*             
  ------------------------- ----------------------- ----------------------------------------

Cad_Empresa_Capital_Social

Nova. Capital social da empresa, com histórico.

*Vigência: sim --- cada aumento ou redução é uma nova versão, com o ato
que a motivou.*

  ----------------------------- ----------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**         **Descrição / regra**

  **ID_Capital_Social**         *identificador*         ---

  **ID_Empresa**                *referência             ---
                                (Cad_Empresa)*          

  **Valor_Subscrito**           *número*                ---

  **Valor_Integralizado**       *número*                ---

  **Quantidade_Quotas_Acoes**   *número, opcional*      ---

  **Valor_Nominal**             *número, opcional*      Valor de cada quota ou ação.

  **ID_Ato_Societario**         *referência             O ato que fixou esse capital.
                                (Mov_Ato_Societario)*   

  **Vigencia_Inicio**           *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                  Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*       Por que esta versão foi criada.
  ----------------------------- ----------------------- ----------------------------------------

Nas entidades da Fase 0, ganham ID_Ato_Societario (opcional):
Cad_Empresa_Socio (o ato que admitiu ou alterou a participação) e
Cad_Empresa_Responsavel (o ato que nomeou o administrador ou o
procurador). Em Cad_Empresa_Responsavel, Tipo_Papel ganha
encarregado_dados (seção 7), e Registro_Crc, um texto que repete
Estado_Crc e Numero_Sequencial_Crc, é aposentado (seção 10).

6.2. Distribuição de lucros e JCP (Lei 15.270/2025)

A Lei 15.270/2025 passou a reter 10% de imposto de renda na fonte sobre
lucros e dividendos que uma mesma pessoa jurídica paga a uma mesma
pessoa física acima de R\$ 50 mil no mês (pelo que li, incidindo sobre o
total pago no mês, e não só sobre o excedente; o parâmetro abaixo aceita
as duas leituras), com transição para lucros apurados até 2025 e
deliberados até 31/12/2025, e 10% também para o beneficiário no
exterior. O JCP tem alíquota própria. Como a legislação mudou há pouco e
pode mudar de novo, todos os números vão para parâmetro com vigência, e
a carga inicial sai marcada como provisória.

Cad_Distribuicao_Lucro_Parametro

Nova. Parâmetros da retenção sobre distribuição de lucros e JCP. Uma
linha por vigência.

*Vigência: sim --- a legislação mudou em 2025 e pode mudar de novo; a
distribuição usa a versão vigente na data do pagamento.*

  --------------------------------------- --------------------------- ----------------------------------------
  **Campo**                               **Tipo lógico**             **Descrição / regra**

  **ID_Parametro_Distribuicao**           *identificador*             ---

  **Limite_Mensal_Retencao**              *número*                    Carga inicial: R\$ 50 mil por fonte
                                                                      pagadora e beneficiário pessoa física no
                                                                      mês de pagamento. Provisório.

  **Base_Incidencia**                     *enumeração                 Como a retenção incide quando o limite é
                                          {total_pago_no_mes,         passado. Carga inicial:
                                          excedente_ao_limite}*       total_pago_no_mes. Provisório.

  **Criterio_Acumulo_Fonte**              *enumeração {cnpj_raiz,     O que conta como "mesma fonte pagadora"
                                          cnpj_completo}*             no acúmulo. Carga inicial: cnpj_raiz
                                                                      (mesma pessoa jurídica). Provisório.

  **Aliquota_Irrf_Residente**             *número*                    Carga inicial: 10%.

  **Aliquota_Irrf_Nao_Residente**         *número*                    Carga inicial: 10%.

  **Aliquota_Irrf_Jcp**                   *número*                    Carga inicial: 17,5%, confirmada na revisão 4 pelo art. 8º da LC 224/2025 (desde 01/01/2026).

  **Data_Corte_Lucro_Transicao**          *data*                      Carga inicial: 31/12/2025. Lucro apurado
                                                                      até essa data e deliberado até a data
                                                                      limite fica fora da retenção.

  **Data_Limite_Deliberacao_Transicao**   *data*                      Carga inicial: 31/12/2025.

  **Ano_Limite_Pagamento_Transicao**      *número, opcional*          Carga inicial: 2028. Provisório.

  **Codigo_Receita_Darf**                 *código (4), opcional*      Carga inicial: 1841. Não confirmado.

  **ID_Natureza_Rendimento**              *referência                 Natureza do rendimento na Reinf, em
                                          (Cad_Natureza_Rendimento,   geral a de lucros e dividendos.
                                          opcional)*                  

  **Situacao_Dado**                       *enumeração {provisorio,    Seção 5.3. A carga inicial entra como
                                          validado}*                  provisória e só passa a validada com a
                                                                      aprovação de RH e contador.

  **ID_Instancia_Aprovacao**              *referência                 Validação pela régua de aprovação (seção
                                          (Mov_Aprovacao_Instancia,   5.3).
                                          opcional)*                  

  **Vigencia_Inicio**                     *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                        *data*                      Último dia em que esta versão vale
                                                                      (inclusive). Sempre preenchida:
                                                                      31/12/9999 quando o fim é indefinido
                                                                      (versão vigente).

  **Motivo_Vigencia**                     *texto, opcional*           Por que esta versão foi criada.
  --------------------------------------- --------------------------- ----------------------------------------

Mov_Distribuicao_Lucro

Nova. A deliberação de distribuir lucros ou pagar JCP, pelo ato
societário que a aprovou.

*Vigência: não --- registra a deliberação.*

  ----------------------------- -------------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**                  **Descrição / regra**

  **ID_Distribuicao_Lucro**     *identificador*                  ---

  **ID_Empresa**                *referência (Cad_Empresa)*       ---

  **ID_Ato_Societario**         *referência                      Ata ou alteração que deliberou.
                                (Mov_Ato_Societario)*            

  **Tipo_Distribuicao**         *enumeração {dividendo, jcp,     ---
                                antecipacao_lucro}*              

  **Data_Referencia_Lucro**     *data*                           Data do balanço ou do período de que o
                                                                 lucro sai.

  **Data_Deliberacao**          *data*                           ---

  **Data_Pagamento_Prevista**   *data, opcional*                 ---

  **Valor_Total_Deliberado**    *número*                         ---

  **Forma_Rateio**              *enumeração                      A desproporcional exige que o ato
                                {proporcional_participacao,      societário a autorize.
                                desproporcional_conforme_ato}*   

  **Lucro_Regime_Transicao**    *booleano*                       Calculado e armazenado: verdadeiro
                                                                 quando Data_Referencia_Lucro e
                                                                 Data_Deliberacao cabem nas datas de
                                                                 corte do parâmetro vigente.

  **ID_Lote**                   *referência                      Lançamento da deliberação (Origem_Tipo =
                                (Mov_Lote_Lancamento, opcional)* distribuicao_lucro ou
                                                                 juros_capital_proprio).

  **Situacao**                  *enumeração {deliberada,         ---
                                paga_parcialmente, paga,         
                                cancelada}*                      
  ----------------------------- -------------------------------- ----------------------------------------

Mov_Distribuicao_Lucro_Socio

Nova. A parte de cada sócio na deliberação.

*Vigência: não.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **ID_Distribuicao_Lucro_Socio**   *identificador*             ---

  **ID_Distribuicao_Lucro**         *referência                 ---
                                    (Mov_Distribuicao_Lucro)*   

  **ID_Socio**                      *referência                 Sócio na data da deliberação.
                                    (Cad_Empresa_Socio)*        

  **Percentual_Rateio**             *número*                    ---

  **Valor_Deliberado**              *número*                    ---

  **ID_Titulo**                     *referência (Mov_Titulo,    Obrigação a pagar ao sócio (Origem_Tipo
                                    opcional)*                  = distribuicao_lucro).
  --------------------------------- --------------------------- ----------------------------------------

Mov_Distribuicao_Lucro_Pagamento

Nova. Cada pagamento ao sócio, com o cálculo da retenção do mês. O
acúmulo é sempre do mês do pagamento.

*Vigência: não --- registra o pagamento.*

  --------------------------------- --------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                   **Descrição / regra**

  **ID_Pagamento_Lucro**            *identificador*                   ---

  **ID_Distribuicao_Lucro_Socio**   *referência                       ---
                                    (Mov_Distribuicao_Lucro_Socio)*   

  **ID_Baixa**                      *referência (Mov_Titulo_Baixa)*   O pagamento real.

  **Data_Pagamento**                *data*                            ---

  **Valor_Pago**                    *número*                          ---

  **Beneficiario_No_Exterior**      *booleano*                        Calculado do país do endereço vigente do
                                                                      sócio na data.

  **Valor_Acumulado_Antes**         *número*                          Total já pago no mês pela mesma fonte ao
                                                                      mesmo beneficiário.

  **Valor_Isento_Transicao**        *número*                          Parte que pertence ao lucro de
                                                                      transição.

  **Valor_Base_Irrf**               *número*                          Base da retenção, conforme
                                                                      Base_Incidencia do parâmetro.

  **Valor_Irrf**                    *número*                          ---

  **ID_Retencao**                   *referência (Mov_Titulo_Retencao, Retenção gerada, com natureza de
                                    opcional)*                        rendimento e código de receita para a
                                                                      Reinf e a DIRF substituta.
  --------------------------------- --------------------------------- ----------------------------------------

Como usa: o pagamento que faz o acumulado do mês passar do limite gera a
retenção do mês inteiro (ou do excedente, conforme o parâmetro) naquele
mesmo pagamento; a retenção é um Mov_Titulo_Retencao, com natureza do
rendimento (Bloco 2) e, quando a parte isenta é declarada, o tipo de
isenção da Reinf. O ECF Y600 soma por sócio e por ano os valores pagos
desta seção e o pró-labore da folha. Os títulos de pagamento passam pela
mesma régua de aprovação e pela mesma conciliação bancária dos demais.

6.3. Beneficiário final (e-BEF, IN RFB 2.290/2025) --- aprovado por
Alberto

A Instrução Normativa RFB 2.290/2025 (e-BEF) obriga a informar quem,
pessoa física, controla a empresa, ainda que por cadeia de outras
empresas. Não estava no relatório 15; Alberto decidiu que entra agora.
Como o quadro societário direto (Cad_Empresa_Socio) já está na Fase 0, o
custo é uma entidade só.

Cad_Empresa_Beneficiario_Final

Nova. Pessoa física que controla a empresa, direta ou indiretamente.

*Vigência: sim.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Beneficiario_Final**    *identificador*              ---

  **ID_Empresa**               *referência (Cad_Empresa)*   ---

  **ID_Participante**          *referência                  ---
                               (Cad_Participante, classe    
                               pessoa física)*              

  **Tipo_Controle**            *enumeração                  ---
                               {participacao_capital,       
                               direitos_de_voto,            
                               controle_por_outros_meios,   
                               direcao}*                    

  **Percentual_Direto**        *número, opcional*           Vem de Cad_Empresa_Socio quando é sócio
                                                            direto.

  **Percentual_Indireto**      *número, opcional*           Soma dos percentuais na cadeia.

  **ID_Socio_Intermediario**   *referência                  Primeira empresa da cadeia, quando
                               (Cad_Empresa_Socio,          indireto.
                               opcional)*                   

  **Vigencia_Inicio**          *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                       Último dia em que esta versão vale
                                                            (inclusive). Sempre preenchida:
                                                            31/12/9999 quando o fim é indefinido
                                                            (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*            Por que esta versão foi criada.
  ---------------------------- ---------------------------- ----------------------------------------

7\. LGPD e Regras de Uso de Equipamentos (J-03)

Hoje a LGPD só aparece no recrutamento (Cad_Pre_Cadastro). Faltam o
registro do que se trata e por quê, o consentimento fora do
recrutamento, o atendimento ao titular, o registro de incidentes e o
encarregado. O desenho segue os artigos 7, 8, 11, 18, 19, 37, 38, 41 e
48 e as Resoluções CD/ANPD 2/2022, 15/2024, 18/2024 e 19/2024. Prazos e
condições vão para parâmetro. Alberto acrescentou as regras de uso dos
equipamentos da empresa (celulares, computadores e outros), que entram
na seção 7.2 e se ligam à LGPD.

7.1. LGPD

Cad_Lgpd_Parametro

Nova. Prazos legais que o sistema controla. Uma linha por vigência.

*Vigência: sim.*

  -------------------------------------------- --------------------------- ----------------------------------------
  **Campo**                                    **Tipo lógico**             **Descrição / regra**

  **ID_Lgpd_Parametro**                        *identificador*             ---

  **Prazo_Resposta_Titular_Dias**              *número*                    Carga inicial: 15 dias para a declaração
                                                                           completa (art. 19, II). Provisório.

  **Prazo_Comunicacao_Incidente_Dias_Uteis**   *número*                    Carga inicial: 3 dias úteis a partir da
                                                                           ciência (Resolução CD/ANPD 15/2024).
                                                                           Provisório.

  **Situacao_Dado**                            *enumeração {provisorio,    Seção 5.3. A carga inicial entra como
                                               validado}*                  provisória e só passa a validada com a
                                                                           aprovação de RH e contador.

  **ID_Instancia_Aprovacao**                   *referência                 Validação pela régua de aprovação (seção
                                               (Mov_Aprovacao_Instancia,   5.3).
                                               opcional)*                  

  **Vigencia_Inicio**                          *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                             *data*                      Último dia em que esta versão vale
                                                                           (inclusive). Sempre preenchida:
                                                                           31/12/9999 quando o fim é indefinido
                                                                           (versão vigente).

  **Motivo_Vigencia**                          *texto, opcional*           Por que esta versão foi criada.
  -------------------------------------------- --------------------------- ----------------------------------------

Cad_Lgpd_Tratamento

Nova. Registro das operações de tratamento (art. 37): o que se trata,
para quê e com qual base legal.

*Vigência: sim --- a finalidade e a base legal mudam por decisão.*

  ------------------------------------ -------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**            **Descrição / regra**

  **ID_Tratamento**                    *identificador*            ---

  **ID_Tratamento_Versao**             *identificador da versão*  Chave primária da versão --- mestre
                                                                  referenciado.

  **ID_Empresa**                       *referência (Cad_Empresa)  ---
                                       --- identidade*            

  **Nome**                             *texto --- identidade*     Ex.: "Folha de pagamento", "Banco de
                                                                  talentos".

  **Finalidade**                       *texto*                    ---

  **ID_Base_Legal**                    *referência                Arts. 7 e 11.
                                       (Cad_Classe_Sistema,       
                                       domínio =                  
                                       base_legal_lgpd)*          

  **ID_Categoria_Titular**             *referência                colaborador, candidato, cliente,
                                       (Cad_Classe_Sistema,       fornecedor, socio, visitante,
                                       domínio =                  dependente.
                                       categoria_titular_lgpd)*   

  **Trata_Dado_Sensivel**              *booleano*                 Verdadeiro liga o tratamento aos campos
                                                                  de Cad_Dado_Sensivel.

  **Compartilhado_Com**                *texto, opcional*          Órgãos e terceiros que recebem os dados.

  **Transferencia_Internacional**      *booleano*                 Art. 33.

  **ID_Documento_Classe**              *referência                A classe de documento cuja guarda
                                       (Cad_Documento_Classe,     sustenta o tratamento.
                                       opcional)*                 

  **Prazo_Retencao_Meses**             *número, opcional*         ---

  **Exige_Relatorio_Impacto**          *booleano*                 ---

  **ID_Documento_Relatorio_Impacto**   *referência                ---
                                       (Cad_Documento, opcional)* 

  **ID_Participante_Responsavel**      *referência                Área ou pessoa dona do tratamento.
                                       (Cad_Participante,         
                                       opcional)*                 

  **Vigencia_Inicio**                  *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                     Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*          Por que esta versão foi criada.
  ------------------------------------ -------------------------- ----------------------------------------

Mov_Lgpd_Consentimento

Nova. Consentimento dado por um titular, fora ou dentro do recrutamento.
Generaliza Consentimento_Banco_Talentos e Data_Consentimento de
Cad_Pre_Cadastro, que passam a ser calculados a partir daqui.

*Vigência: não --- a revogação é a data preenchida na mesma linha.*

  --------------------------- ------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**          **Descrição / regra**

  **ID_Consentimento**        *identificador*          ---

  **ID_Tratamento**           *referência              ---
                              (Cad_Lgpd_Tratamento)*   

  **ID_Participante**         *referência              Titular já cadastrado.
                              (Cad_Participante,       
                              opcional)*               

  **ID_Pre_Cadastro**         *referência              Titular ainda em pré-cadastro
                              (Cad_Pre_Cadastro,       (candidato, lead). Uma das duas
                              opcional)*               referências é obrigatória.

  **Finalidade_Especifica**   *texto*                  ---

  **Data_Consentimento**      *data/hora*              ---

  **Meio_Coleta**             *enumeração {portal,     ---
                              formulario_web,          
                              aplicativo, email,       
                              papel}*                  

  **Versao_Texto**            *código (20)*            Versão do texto de consentimento
                                                       apresentada.

  **ID_Documento_Prova**      *referência              ---
                              (Cad_Documento,          
                              opcional)*               

  **Data_Revogacao**          *data/hora, opcional*    Revogar não apaga: a linha fica e o
                                                       tratamento cessa.

  **Situacao**                *enumeração {vigente,    ---
                              revogado, expirado}*     
  --------------------------- ------------------------ ----------------------------------------

Mov_Lgpd_Solicitacao_Titular

Nova. Pedido de um titular (art. 18) e o atendimento.

*Vigência: não.*

  ------------------------------- ---------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**              **Descrição / regra**

  **ID_Solicitacao**              *identificador*              ---

  **ID_Participante**             *referência                  Titular.
                                  (Cad_Participante)*          

  **ID_Direito_Titular**          *referência                  confirmacao_tratamento, acesso,
                                  (Cad_Classe_Sistema, domínio correcao,
                                  = direito_titular_lgpd)*     anonimizacao_bloqueio_eliminacao,
                                                               portabilidade, eliminacao_consentimento,
                                                               informacao_compartilhamento,
                                                               informacao_consequencia_nao_consentir,
                                                               revogacao_consentimento,
                                                               revisao_decisao_automatizada.

  **Canal_Recebimento**           *enumeração {portal, email,  ---
                                  telefone, presencial,        
                                  encarregado}*                

  **Data_Recebimento**            *data/hora*                  ---

  **Data_Limite_Resposta**        *data*                       Calculada e armazenada: recebimento mais
                                                               o prazo do parâmetro.

  **ID_Participante_Atendente**   *referência                  ---
                                  (Cad_Participante,           
                                  opcional)*                   

  **Data_Resposta**               *data/hora, opcional*        ---

  **Resultado**                   *enumeração {pendente,       Negativa por guarda obrigatória cita a
                                  atendida,                    retenção de Cad_Documento_Retencao.
                                  atendida_parcialmente,       
                                  negada_com_justificativa}*   

  **Justificativa**               *texto, opcional*            ---

  **ID_Documento_Resposta**       *referência (Cad_Documento,  ---
                                  opcional)*                   
  ------------------------------- ---------------------------- ----------------------------------------

Mov_Lgpd_Incidente

Nova. Incidente de segurança com dado pessoal e a comunicação à ANPD e
aos titulares (art. 48).

*Vigência: não.*

  ----------------------------------- ---------------------- ----------------------------------------
  **Campo**                           **Tipo lógico**        **Descrição / regra**

  **ID_Incidente**                    *identificador*        ---

  **ID_Empresa**                      *referência            ---
                                      (Cad_Empresa)*         

  **Data_Ocorrencia**                 *data/hora, opcional*  ---

  **Data_Ciencia**                    *data/hora*            Contagem do prazo de comunicação.

  **Descricao**                       *texto*                ---

  **Afeta_Dado_Sensivel**             *booleano*             ---

  **Quantidade_Titulares_Afetados**   *número, opcional*     ---

  **Risco_Relevante**                 *booleano*             Risco ou dano relevante aos titulares:
                                                             exige comunicação.

  **Data_Limite_Comunicacao**         *data*                 Calculada e armazenada: ciência mais o
                                                             prazo, em dias úteis.

  **Data_Comunicacao_Anpd**           *data/hora, opcional*  ---

  **Numero_Protocolo_Anpd**           *código (30),          ---
                                      opcional*              

  **Data_Comunicacao_Titulares**      *data/hora, opcional*  ---

  **Medidas_Adotadas**                *texto, opcional*      ---

  **ID_Participante_Encarregado**     *referência            ---
                                      (Cad_Participante,     
                                      opcional)*             

  **Situacao**                        *enumeração            ---
                                      {em_analise,           
                                      comunicado,            
                                      sem_risco_relevante,   
                                      encerrado}*            
  ----------------------------------- ---------------------- ----------------------------------------

Encarregado (art. 41; Resolução CD/ANPD 18/2024):
Cad_Empresa_Responsavel.Tipo_Papel ganha encarregado_dados. A identidade
e o contato do encarregado saem do participante. A eliminação atendida
ao titular respeita a guarda obrigatória: Cad_Documento_Retencao impede
o descarte antes do vencimento, e a solicitação registra a negativa
justificada. Cad_Pre_Cadastro.Dados_Basicos (campo composto) é
desmembrado na seção 10.

7.2. Regras de uso de equipamentos da empresa

Requisito de Alberto: além da LGPD, o sistema guarda as regras de uso
dos equipamentos da empresa (celulares, computadores, tablets e
semelhantes). Quatro coisas: o cadastro do equipamento, a política de
uso com as suas regras, o aceite de quem recebe e a ocorrência (perda,
furto, dano, uso indevido). As regras são dado estruturado, e não só um
documento anexado, para que o sistema consiga listar quem aceitou qual
versão, quais equipamentos estão sob qual regra e o que fazer quando o
colaborador sai. Regra que envolve monitoramento aponta para o
tratamento LGPD correspondente, porque a transparência sobre o
monitoramento é dever da empresa (LGPD art. 6º, VI).

Cad_Equipamento_Corporativo

Nova. Equipamento que a empresa fornece, ou que o colaborador traz e a
política cobre (BYOD). Vale para o que é ativo imobilizado e para o que
é despesa (o celular de baixo valor, por exemplo).

*Vigência: não --- o uso está em Mov_Equipamento_Atribuicao.*

  -------------------------------- -------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                  **Descrição / regra**

  **ID_Equipamento_Corporativo**   *identificador*                  ---

  **ID_Empresa**                   *referência (Cad_Empresa)*       ---

  **ID_Filial**                    *referência (Cad_Filial,         ---
                                   opcional)*                       

  **ID_Tipo_Equipamento**          *referência (Cad_Classe_Sistema, celular, notebook, desktop, tablet,
                                   domínio =                        monitor, impressora, chip_linha,
                                   tipo_equipamento_corporativo)*   token_ou_cartao_de_acesso, outro.

  **Marca**                        *texto, opcional*                ---

  **Modelo**                       *texto, opcional*                ---

  **Numero_Serie**                 *código (50), opcional*          ---

  **Imei**                         *código (17), opcional*          Celular e tablet com chip.

  **Numero_Linha**                 *código (15), opcional*          Linha telefônica do chip.

  **ID_Participante_Operadora**    *referência (Cad_Participante,   Operadora da linha.
                                   opcional)*                       

  **Patrimonio**                   *código (30), opcional*          Etiqueta patrimonial.

  **ID_Ativo**                     *referência                      Quando o equipamento é imobilizado.
                                   (Cad_Ativo_Imobilizado,          
                                   opcional)*                       

  **Propriedade**                  *enumeração {da_empresa, locado, do_colaborador: BYOD, coberto pelas
                                   do_colaborador}*                 regras da política.

  **Data_Aquisicao**               *data, opcional*                 ---

  **Situacao**                     *enumeração {em_estoque, em_uso, ---
                                   em_manutencao, extraviado,       
                                   baixado}*                        

  **Data_Baixa**                   *data, opcional*                 ---
  -------------------------------- -------------------------------- ----------------------------------------

Cad_Politica_Uso_Equipamento

Nova. A política de uso de equipamentos da empresa, com o texto integral
no GED.

*Vigência: sim --- cada revisão da política é uma versão. Nova versão
que muda regra exige novo aceite de quem já usa equipamento, e o sistema
abre a pendência.*

  ---------------------------- ------------------ ----------------------------------------
  **Campo**                    **Tipo lógico**    **Descrição / regra**

  **ID_Politica_Uso**          *identificador*    ---

  **ID_Politica_Uso_Versao**   *identificador da  Chave primária da versão --- mestre
                               versão*            referenciado.

  **ID_Empresa**               *referência        ---
                               (Cad_Empresa) ---  
                               identidade*        

  **Nome**                     *texto ---         ---
                               identidade*        

  **Aplica_A**                 *enumeração        ---
                               {colaborador,      
                               terceiro, ambos}*  

  **Versao_Texto**             *código (20)*      Versão do texto da política.

  **ID_Documento**             *referência        Texto integral.
                               (Cad_Documento)*   

  **Exige_Aceite**             *booleano*         Verdadeiro: sem aceite não há entrega de
                                                  equipamento.

  **Vigencia_Inicio**          *data*             Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*             Último dia em que esta versão vale
                                                  (inclusive). Sempre preenchida:
                                                  31/12/9999 quando o fim é indefinido
                                                  (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*  Por que esta versão foi criada.
  ---------------------------- ------------------ ----------------------------------------

Cad_Politica_Uso_Equipamento_Regra

Nova. Uma regra da política, estruturada.

*Vigência: sim --- a regra muda com a política.*

  ------------------------- --------------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**                   **Descrição / regra**

  **ID_Regra_Uso**          *identificador*                   ---

  **ID_Politica_Uso**       *referência                       ---
                            (Cad_Politica_Uso_Equipamento)*   

  **ID_Tipo_Equipamento**   *referência (Cad_Classe_Sistema,  Vazio: vale para todos os tipos.
                            domínio =                         
                            tipo_equipamento_corporativo,     
                            opcional)*                        

  **ID_Tipo_Regra**         *referência (Cad_Classe_Sistema,  uso_pessoal, instalacao_de_software,
                            domínio =                         email_pessoal, redes_sociais,
                            tipo_regra_uso_equipamento)*      nuvem_pessoal,
                                                              uso_de_equipamento_do_colaborador,
                                                              monitoramento_de_uso, geolocalizacao,
                                                              bloqueio_remoto,
                                                              criptografia_obrigatoria, senha_minima,
                                                              bloqueio_de_tela_minutos, backup,
                                                              uso_fora_do_expediente, uso_no_exterior,
                                                              devolucao_no_desligamento,
                                                              responsabilidade_por_dano_ou_perda.

  **Permitido**             *booleano*                        Verdadeiro: a conduta é permitida;
                                                              falso: proibida ou não exigida, conforme
                                                              o tipo.

  **Valor_Parametro**       *número, opcional*                Para as regras com número (tamanho
                                                              mínimo da senha, minutos do bloqueio,
                                                              dias de devolução).

  **Descricao**             *texto, opcional*                 Explicação da regra em linguagem
                                                              simples.

  **ID_Tratamento**         *referência (Cad_Lgpd_Tratamento, Obrigatório nas regras de
                            opcional)*                        monitoramento_de_uso e geolocalizacao: é
                                                              o tratamento de dados pessoais que o
                                                              monitoramento faz.

  **Vigencia_Inicio**       *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                            Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**       *texto, opcional*                 Por que esta versão foi criada.
  ------------------------- --------------------------------- ----------------------------------------

Mov_Politica_Uso_Aceite

Nova. O aceite da política por um colaborador ou terceiro.

*Vigência: não --- registra o aceite.*

  --------------------------- --------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                   **Descrição / regra**

  **ID_Aceite**               *identificador*                   ---

  **ID_Politica_Uso**         *referência                       A versão aceita é a vigente na data do
                              (Cad_Politica_Uso_Equipamento)*   aceite.

  **ID_Participante**         *referência (Cad_Participante)*   ---

  **ID_Vinculo**              *referência (Cad_Vinculo_Emprego, ---
                              opcional)*                        

  **Data_Hora_Aceite**        *data/hora*                       ---

  **Meio_Aceite**             *enumeração                       ---
                              {assinatura_eletronica, portal,   
                              papel}*                           

  **ID_Documento_Assinado**   *referência (Cad_Documento,       ---
                              opcional)*                        
  --------------------------- --------------------------------- ----------------------------------------

Mov_Equipamento_Atribuicao

Nova. A quem o equipamento foi entregue, e a devolução.

*Vigência: não.*

  -------------------------------- -------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                  **Descrição / regra**

  **ID_Atribuicao**                *identificador*                  ---

  **ID_Equipamento_Corporativo**   *referência                      ---
                                   (Cad_Equipamento_Corporativo)*   

  **ID_Participante**              *referência (Cad_Participante)*  Colaborador ou terceiro responsável.

  **ID_Vinculo**                   *referência                      ---
                                   (Cad_Vinculo_Emprego, opcional)* 

  **ID_Aceite**                    *referência                      Obrigatório quando a política vigente
                                   (Mov_Politica_Uso_Aceite,        Exige_Aceite.
                                   opcional)*                       

  **Data_Entrega**                 *data*                           ---

  **Estado_Na_Entrega**            *enumeração {novo, bom,          ---
                                   com_avarias}*                    

  **ID_Documento_Termo**           *referência (Cad_Documento,      Termo de responsabilidade assinado.
                                   opcional)*                       

  **Data_Devolucao**               *data, opcional*                 ---

  **Estado_Na_Devolucao**          *enumeração {bom, com_avarias,   ---
                                   nao_devolvido}, opcional*        
  -------------------------------- -------------------------------- ----------------------------------------

Mov_Equipamento_Ocorrencia

Nova. Perda, furto, roubo, dano, uso indevido ou acesso indevido com um
equipamento.

*Vigência: não.*

  -------------------------------- -------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                  **Descrição / regra**

  **ID_Ocorrencia**                *identificador*                  ---

  **ID_Equipamento_Corporativo**   *referência                      ---
                                   (Cad_Equipamento_Corporativo)*   

  **ID_Atribuicao**                *referência                      ---
                                   (Mov_Equipamento_Atribuicao,     
                                   opcional)*                       

  **Tipo_Ocorrencia**              *enumeração {perda, furto,       ---
                                   roubo, dano, uso_indevido,       
                                   acesso_indevido}*                

  **Data_Hora_Ocorrencia**         *data/hora*                      ---

  **Descricao**                    *texto*                          ---

  **Data_Hora_Bloqueio_Remoto**    *data/hora, opcional*            ---

  **ID_Documento_Boletim**         *referência (Cad_Documento,      Boletim de ocorrência.
                                   opcional)*                       

  **ID_Incidente**                 *referência (Mov_Lgpd_Incidente, Perda ou acesso indevido de aparelho com
                                   opcional)*                       dado pessoal abre incidente LGPD, com o
                                                                    prazo de comunicação da seção 7.1.

  **Responsabilidade_Apurada**     *enumeração {empresa,            ---
                                   colaborador, terceiro,           
                                   indeterminada}, opcional*        

  **Situacao**                     *enumeração {aberta, apurada,    ---
                                   encerrada}*                      
  -------------------------------- -------------------------------- ----------------------------------------

Regras de integração: o vínculo com desligamento e equipamento sem
devolução gera pendência no fechamento da rescisão (aviso, sem bloquear
o pagamento); a ocorrência com dano e responsabilidade do colaborador
não gera desconto em folha automático: o desconto exige previsão
acordada em contrato ou no termo, ou dolo (CLT, art. 462, §1º), e o
jurídico confirma o caso; nova versão da política que altera regra abre
pendência de novo aceite para cada atribuição em aberto.

8\. Certificados Digitais e Procurações (J-04)

Toda transmissão fiscal, trabalhista e bancária depende de certificado
ICP-Brasil (e-CNPJ ou e-CPF, tipo A1 ou A3, Resolução CG 211/2024)
dentro do prazo, e várias dependem de procuração (a eletrônica do e-CAC
segue a IN RFB 1.751/2017). O dicionário guarda quem tem qual
certificado, para quê, até quando, e quem tem poder de quê. A chave
privada e a senha nunca entram no banco do ERP: ficam num cofre externo,
e o cadastro guarda só a referência.

Cad_Certificado_Digital

Nova. Certificado digital de uma empresa ou de uma pessoa física que a
representa.

*Vigência: não --- a validade é do próprio certificado; renovação é
certificado novo apontado pelo substituto.*

  ---------------------------------------- --------------------------- ----------------------------------------
  **Campo**                                **Tipo lógico**             **Descrição / regra**

  **ID_Certificado**                       *identificador*             ---

  **ID_Empresa**                           *referência (Cad_Empresa)*  ---

  **ID_Participante_Titular**              *referência                 Empresa (e-CNPJ) ou responsável (e-CPF).
                                           (Cad_Participante)*         

  **Modelo**                               *enumeração {A1, A3}*       ---

  **Numero_Serie**                         *código (40)*               ---

  **Autoridade_Certificadora**             *texto*                     ---

  **Data_Emissao**                         *data*                      ---

  **Data_Validade**                        *data*                      ---

  **Local_Guarda**                         *enumeração                 ---
                                           {arquivo_em_cofre, token,   
                                           cartao, hsm, nuvem}*        

  **Referencia_Cofre**                     *texto, opcional*           Onde a chave está guardada, sem a chave
                                                                       nem a senha.

  **Dias_Aviso_Vencimento**                *número*                    Antecedência do aviso de vencimento.

  **ID_Certificado_Substituto**            *referência                 ---
                                           (Cad_Certificado_Digital,   
                                           autorreferência, opcional)* 

  **ID_Participante_Responsavel_Guarda**   *referência                 ---
                                           (Cad_Participante,          
                                           opcional)*                  

  **Situacao**                             *enumeração {ativo,         ---
                                           vencido, revogado,          
                                           substituido}*               
  ---------------------------------------- --------------------------- ----------------------------------------

Cad_Certificado_Digital_Uso

Nova. Para que o certificado serve; o sistema escolhe o certificado
vigente pelo uso e pela empresa.

*Vigência: sim.*

  ------------------------ ---------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**              **Descrição / regra**

  **ID_Certificado_Uso**   *identificador*              ---

  **ID_Certificado**       *referência                  ---
                           (Cad_Certificado_Digital)*   

  **ID_Uso_Certificado**   *referência                  nfe, nfse, sped, esocial, reinf,
                           (Cad_Classe_Sistema, domínio dctfweb, ecac, integracao_bancaria,
                           = uso_certificado_digital)*  assinatura_contrato, outro.

  **Vigencia_Inicio**      *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                       Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*            Por que esta versão foi criada.
  ------------------------ ---------------------------- ----------------------------------------

Cad_Procuracao

Nova. Procuração que a empresa outorga ou recebe.

*Vigência: sim --- a vigência é o prazo da procuração.*

  -------------------------------- -------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**            **Descrição / regra**

  **ID_Procuracao**                *identificador*            ---

  **ID_Procuracao_Versao**         *identificador da versão*  Chave primária da versão --- mestre
                                                              referenciado.

  **ID_Empresa**                   *referência (Cad_Empresa)  ---
                                   --- identidade*            

  **ID_Participante_Outorgante**   *referência                ---
                                   (Cad_Participante) ---     
                                   identidade*                

  **ID_Participante_Outorgado**    *referência                ---
                                   (Cad_Participante) ---     
                                   identidade*                

  **Forma**                        *enumeração                ---
                                   {instrumento_particular,   
                                   escritura_publica,         
                                   eletronica_ecac}*          

  **Pode_Substabelecer**           *booleano*                 ---

  **Numero_Registro**              *código (40), opcional*    Cartório ou protocolo do e-CAC.

  **ID_Documento**                 *referência                ---
                                   (Cad_Documento, opcional)* 

  **Data_Revogacao**               *data, opcional*           Revogação encerra a vigência.

  **Vigencia_Inicio**              *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                     Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*          Por que esta versão foi criada.
  -------------------------------- -------------------------- ----------------------------------------

Cad_Procuracao_Poder

Nova. O que a procuração autoriza.

*Vigência: não --- muda com a procuração.*

  ---------------------------- ---------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**        **Descrição / regra**

  **ID_Procuracao_Poder**      *identificador*        ---

  **ID_Procuracao**            *referência            ---
                               (Cad_Procuracao)*      

  **ID_Poder**                 *referência            representar_perante_receita,
                               (Cad_Classe_Sistema,   transmitir_obrigacoes,
                               domínio =              assinar_contratos, representar_em_juizo,
                               poder_procuracao)*     receber_citacao,
                                                      movimentar_conta_bancaria,
                                                      substabelecer, outro.

  **Limite_Valor**             *número, opcional*     Teto de valor para o poder, quando há.

  **Descricao_Complementar**   *texto, opcional*      ---
  ---------------------------- ---------------------- ----------------------------------------

Vínculos: Cad_Empresa_Responsavel (tipo procurador) ganha ID_Procuracao
(opcional); Cad_Processo_Advogado aponta para a procuração do processo;
Mov_Esocial_Evento ganha ID_Certificado (opcional) para registrar qual
certificado assinou cada envio; os demais módulos de transmissão passam
a fazer o mesmo quando forem implementados. Os avisos de vencimento de
certificado e de procuração e de prazo processual e de prazo LGPD usam o
mecanismo de notificação da Fase 0, que ganha quatro tipos novos.

9\. Gestão de Contratos e Guarda de Documentos (J-06, J-07)

9.1. Contratos: garantias, penalidades e forma de assinatura

Cad_Gestao_Contrato (campos novos)

Campos que entram no cabeçalho do contrato, na revisão seguinte de
Gestão de Contratos.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  ------------------------------- ------------------------------------ ----------------------------------------
  **Campo**                       **Tipo lógico**                      **Descrição / regra**

  **Forma_Assinatura**            *enumeração {manuscrita,             Lei 14.063/2020. Decide se o contrato é
                                  eletronica_simples,                  título executivo sem testemunhas (Código
                                  eletronica_avancada,                 de Processo Civil, art. 784, III e §4º).
                                  eletronica_qualificada_icp_brasil,   
                                  nao_assinado}*                       

  **Data_Assinatura**             *data, opcional*                     ---

  **Quantidade_Testemunhas**      *número, opcional*                   Dispensadas quando a assinatura é
                                                                       eletrônica verificada.

  **Renovacao_Automatica**        *booleano*                           ---

  **Prazo_Aviso_Denuncia_Dias**   *número, opcional*                   Antecedência com que uma das partes
                                                                       avisa que não renova ou denuncia o
                                                                       contrato.

  **ID_Municipio_Foro**           *referência (Cad_Municipio,          Foro eleito.
                                  opcional)*                           

  **Clausula_Arbitral**           *booleano*                           ---
  ------------------------------- ------------------------------------ ----------------------------------------

Cad_Gestao_Contrato_Garantia

Nova. Caução, fiança, seguro-garantia e demais garantias do contrato, a
favor da Mlegate ou da contraparte.

*Vigência: não.*

  ----------------------------- -------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**            **Descrição / regra**

  **ID_Garantia**               *identificador*            ---

  **ID_Contrato**               *referência                ---
                                (Cad_Gestao_Contrato)*     

  **Lado**                      *enumeração                ---
                                {a_favor_da_mlegate,       
                                a_favor_da_contraparte}*   

  **Tipo_Garantia**             *enumeração                ---
                                {caucao_dinheiro,          
                                titulos_divida_publica,    
                                seguro_garantia,           
                                fianca_bancaria,           
                                fianca_pessoal, outra}*    

  **Valor_Garantia**            *número*                   ---

  **Percentual_Contrato**       *número, opcional*         ---

  **ID_Participante_Emissor**   *referência                Seguradora ou banco.
                                (Cad_Participante,         
                                opcional)*                 

  **Numero_Documento**          *código (40), opcional*    ---

  **Data_Emissao**              *data*                     ---

  **Data_Vencimento**           *data, opcional*           Alimenta o aviso de vencimento da Fase
                                                           0.

  **Situacao**                  *enumeração {vigente,      ---
                                liberada, executada,       
                                vencida}*                  

  **ID_Documento**              *referência                ---
                                (Cad_Documento, opcional)* 
  ----------------------------- -------------------------- ----------------------------------------

Cad_Gestao_Contrato_Penalidade

Nova. Multas e penalidades previstas no contrato.

*Vigência: não --- muda por aditivo, já registrado em
Cad_Gestao_Contrato_Aditivo.*

  ------------------------- ------------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**                 **Descrição / regra**

  **ID_Penalidade**         *identificador*                 ---

  **ID_Contrato**           *referência                     ---
                            (Cad_Gestao_Contrato)*          

  **Lado**                  *enumeração                     ---
                            {aplicavel_a_mlegate,           
                            aplicavel_a_contraparte}*       

  **ID_Gatilho**            *referência                     atraso_entrega, atraso_pagamento,
                            (Cad_Classe_Sistema, domínio =  rescisao_antecipada,
                            gatilho_penalidade_contrato)*   descumprimento_nivel_servico,
                                                            quebra_confidencialidade, outro.

  **Tipo_Calculo**          *enumeração                     ---
                            {percentual_sobre_valor,        
                            valor_fixo,                     
                            percentual_por_dia}*            

  **Percentual**            *número, opcional*              ---

  **Valor**                 *número, opcional*              ---

  **Teto_Percentual**       *número, opcional*              ---

  **Prazo_Carencia_Dias**   *número, opcional*              ---

  **Clausula**              *texto, opcional*               Referência da cláusula no contrato.
  ------------------------- ------------------------------- ----------------------------------------

A aplicação da penalidade (cálculo e título a pagar ou a receber)
continua como gancho, como está hoje em Gestão de Contratos; o cadastro
só guarda a regra.

9.2. Guarda de documentos: o marco inicial (J-07)

Retencao_Padrao_Anos existe, mas não diz de quando o prazo conta, e cada
norma conta de um marco diferente.

Cad_Documento_Classe (campos novos)

Campos que entram na classe de documento.

*Vigência: não --- já sem vigência; o marco e o fundamento acompanham a
classe.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **Marco_Inicial_Retencao**   *enumeração {data_documento, De onde o prazo em anos passa a contar.
                               inicio_exercicio_seguinte,   
                               desligamento,                
                               encerramento_contrato,       
                               encerramento_processo,       
                               encerramento_vigencia,       
                               quitacao}*                   

  **Fundamento_Legal**         *texto, opcional*            Norma que fixa o prazo.

  **ID_Categoria_Sensivel**    *referência                  Classe de documento sensível (seção
                               (Cad_Classe_Sistema, domínio 5.2).
                               = categoria_dado_sensivel,   
                               opcional)*                   
  ---------------------------- ---------------------------- ----------------------------------------

Cad_Documento_Retencao passa a ter Data_Vencimento_Retencao opcional:
fica vazia enquanto o marco não aconteceu (o desligamento, o
encerramento do contrato ou do processo) e o sistema a calcula e
armazena quando o evento acontece, lendo a data no registro apontado por
Cad_Documento_Vinculo. Prazos sugeridos para as Notas do GED, todos a
confirmar pelo jurídico:

  -------------------- ------------------------------------- ----------------
  **Classe de          **Prazo sugerido**                    **Marco
  documento**                                                inicial**

  **Documento fiscal e 5 anos                                *início do
  contábil**                                                 exercício
                                                             seguinte*

  **Prontuário         20 anos                               *desligamento*
  ocupacional (PCMSO,                                        
  ASO, laudos)**                                             

  **PPP e laudos       conforme a norma previdenciária       *desligamento*
  ambientais**                                               

  **Contrato**         10 anos                               *encerramento do
                                                             contrato*

  **Peças e decisões   conforme a área                       *encerramento do
  de processo**                                              processo*
  -------------------- ------------------------------------- ----------------

10\. Anomalias Corrigidas Junto

A leitura do dicionário para este bloco achou pontos que estão errados
ou incompletos, alguns por causa do que o bloco muda. Entram na
consolidação, mesmo sem estarem no relatório 15.

  ------------------------------------------- ----------------------------------------- --------------------------------
  **Ponto**                                   **Situação hoje**                         **Correção**

  **Domínios area_rh e                        Usados por campos, ausentes da lista de   *Entram na lista.*
  tipo_servico_lote_cnab**                    Cad_Classe_Sistema.Dominio                

  **Chave ID_Processo repetida**              Cad_Rh_Processo_Administrativo_Judicial e *A primeira é aposentada; a
                                              Mov_Rh_Processo_Disciplinar               segunda passa a
                                                                                        ID_Processo_Disciplinar.*

  **Numero_Processo com 21 posições**         Padrão CNJ tem 20 dígitos                 *Resolvido em Cad_Processo
                                                                                        (seção 4.1).*

  **Mov_Titulo_Retencao.Cno com 12 posições** O Bloco 2 decidiu 30 para o código da     *Passa para código (30).*
                                              obra e o CIB                              

  **Cad_Pre_Cadastro.Dados_Basicos, "texto /  Campo composto                            *Desmembrado em Nome,
  estrutura"**                                                                          Documento_Principal,
                                                                                        Email_Contato e
                                                                                        Telefone_Contato.*

  **Cad_Empresa_Responsavel.Registro_Crc,     Repete Estado, Numero_Sequencial e        *Aposentado.*
  texto**                                     Validade do CRC                           

  **Cad_Rh_Escopo_Usuario sem vigência**      ---                                       *Resolvido pela migração para
                                                                                        Cad_Usuario_Escopo.*

  **Origem_Tipo declarado como texto**        Campos de origem sem lista de valores     *Passam a enumeração, com os
                                                                                        valores do módulo, na varredura
                                                                                        da consolidação.*

  **Mov_Lote_Lancamento.Origem_Tipo**         Sem contingência, depósito e distribuição *Recebe os valores da seção
                                                                                        4.4.*

  **Cad_Bloco_Fechamento**                    Sem bloco jurídico                        *Recebe o bloco juridico.*

  **Cad_Rh_Reajuste_Coletivo.ID_Documento**   Aponta para Cad_Documento_Vinculo         *Aponta para Cad_Documento, como
                                                                                        os demais.*

  **Domínio tipo_afastamento_esocial**        Sem uso                                   *Removido se nenhum campo o usar
                                                                                        na conferência da consolidação.*

  **Data_Fato_Generador**                     Erro de grafia                            *Data_Fato_Gerador.*

  **Cad_NCM em convencao_vigencia.js**        Nome antigo na lista de mestres           *Atualizado para
                                              versionados                               Cad_Classificacao_Mercadoria.*
  ------------------------------------------- ----------------------------------------- --------------------------------

11\. Decisões de Alberto e Pontos em Aberto

Decisões aprovadas por Alberto, todas como recomendadas:

-   Sexo e Cor_Raca saem de Cad_Participante e vão para
    Cad_Participante_Dados_Pessoa_Fisica.

-   Escopo do usuário: usuário sem linha de um tipo no módulo não tem
    restrição desse tipo.

-   Beneficiário final (e-BEF) entra agora (seção 6.3).

-   Cad_Usuario_Escopo ganha ID_Aprovador para não perder a ligação com
    a faixa da régua (seção 5.1).

-   "Fase 8 --- Jurídico" é rótulo de entrega, sem reordenar o plano.

Requisitos acrescentados por Alberto ao aprovar, já incorporados ao
desenho:

-   Leiautes S-2500 e S-2501 conferidos contra o XSD oficial na
    consolidação, e validação de esquema dos eventos antes do envio
    (seção 2.5, Mov_Esocial_Evento).

-   Valores iniciais de INSS, IRRF e dividendos entram provisórios, com
    validação por RH e contador para efetivar (seção 5.3).

-   Perícia dentro do processo: perito, assistentes técnicos, quesitos e
    a fase em que ela se encontra (seção 4.7).

-   Regras de uso de equipamentos da empresa (celulares, computadores e
    outros), além da LGPD (seção 7.2).

-   LC 224/2025: o sistema sempre calcula com a majoração; a empresa
    decide, com registro e aprovação, se recolhe ou assume o risco, se
    deposita em juízo e se lança provisão; o sistema só sugere pelo CPC
    25 (seções 4.2 e 4.6).

Pontos ainda não confirmados, que o desenho deixa parametrizados ou para
conferência na consolidação:

-   Leiautes S-2500 e S-2501: a estrutura está desenhada, e a lista
    final de campos, tamanhos e valores de enumeração é conferida no XSD
    oficial na consolidação. Se eu não conseguir obter o XSD oficial, o
    ponto continua marcado como não confirmado e eu aviso.

-   Quantidade de códigos de cada tabela do eSocial e valores das
    enumerações do S-1005 (aprendiz, pessoa com deficiência, ponto):
    conferidos no manual na carga.

-   Distribuição de lucros: base da retenção (total ou excedente),
    critério de acúmulo por fonte pagadora, alíquota do JCP, código do
    DARF e ano limite do pagamento da transição: todos parâmetros
    provisórios, sujeitos à validação da seção 5.3.

-   Premissa da seção 5.3, salvo objeção: fechar a folha real ou pagar
    distribuição com dado ainda provisório fica bloqueado.

-   Liminares contra a LC 224/2025: a divergência entre os tribunais
    regionais e o resultado das ações diretas (7936 e 7982) não estão
    confirmados; a estrutura independe do resultado, porque a decisão da
    empresa é registrada caso a caso.

-   Indicativos de suspensão: não confirmei que o eSocial e a Reinf usam
    exatamente a mesma lista; o desenho usa um domínio só e separa
    depois se divergir.

-   Prazos de guarda sugeridos: o jurídico confirma; só o prazo do CTN e
    o da NR-7 vêm de norma que citei.

-   Regime geral de bens imóveis (Bloco 2): segue em aberto até o
    regulamento.

12\. Documentos Afetados

  ----------------------- ----------------------------------------- -------------
  **Documento**           **O que muda**                            **Efeito**

  **Fase 0 --- Dicionário Cad_Usuario_Escopo; Cad_Dado_Sensivel e   *Revisão 45*
  de Dados**              Mov_Acesso_Dado_Sensivel;                 
                          Cad_Permissao.Acao (ver_dado_sensivel);   
                          Cad_Participante_Dados_Pessoa_Fisica,     
                          \_Deficiencia e \_Estrangeiro (Sexo e     
                          Cor_Raca saem de Cad_Participante);       
                          Cad_Participante_Documento_Fiscal e       
                          Cad_Participante_Endereco (residencial);  
                          Cad_Empresa_Socio e                       
                          Cad_Empresa_Responsavel (ato societário,  
                          procuração, encarregado, Registro_Crc);   
                          Cad_Documento_Classe e                    
                          Cad_Documento_Retencao; Cad_Pre_Cadastro; 
                          Mov_Lote_Lancamento.Origem_Tipo;          
                          Cad_Bloco_Fechamento; novos domínios de   
                          Cad_Classe_Sistema; área de aprovação     
                          validacao_dado_legal                      

  **Folha & RH**          Seção 2 inteira; Cad_Rh_Verba;            *Próxima
                          Cad_Vinculo_Lotacao; Mov_Esocial_Evento;  revisão*
                          Mov_Rh_Processo_Disciplinar               
                          (ID_Processo_Disciplinar);                
                          Cad_Rh_Pensao_Alimenticia; aposentadoria  
                          de                                        
                          Cad_Rh_Processo_Administrativo_Judicial e 
                          Cad_Rh_Escopo_Usuario;                    
                          Cad_Rh_Reajuste_Coletivo.ID_Documento     

  **Estoque**             Aposentadoria de                          *Próxima
                          Cad_Estoque_Escopo_Usuario                revisão*

  **Gestão de Contratos** Seção 9.1: campos do contrato, garantias  *Próxima
                          e penalidades                             revisão*

  **Contabilidade &       Mov_Titulo_Retencao (processo, valor      *Próxima
  Fiscal**                suspenso, Cno de 30);                     revisão*
                          Mov_Apuracao_Irpj_Csll (suspensão e       
                          pendência de decisão);                    
                          Mov_Apuracao_Decisao_Risco (seção 4.6);   
                          validação provisória de                   
                          Cad_Regra_Imobiliaria_Composicao (seção   
                          5.3)                                      

  **Contas a              Mov_Titulo.Origem_Tipo (novos valores)    *Próxima
  Pagar/Receber**                                                   revisão*

  **Fase 8 --- Jurídico   Seções 3, 4, 6, 7 e 8                     *Revisão 1*
  (documento novo)**                                                

  **Demais módulos**      ---                                       *Sem
                                                                    alteração*

  **Modelo                Novo módulo Jurídico (diagrama próprio);  *Regerado*
  entidade-relacional**   entidades e campos novos nos demais       
  ----------------------- ----------------------------------------- -------------

## Documento 22: Histórico de decisões — Validação Geral, Bloco 3 (folha e jurídico)

*Origem: documento 22 (`22-Historico-Decisoes-Validacao-Bloco3`).*

Consolidado em 30/09/2026, depois do comando "consolidar" de Alberto. Revisões: Fase 0 → 45; Folha & RH → 16; Estoque → 14; Gestão de Contratos → 7; Contabilidade & Fiscal → 17; Contas a Pagar/Receber → 12; Fase 8 — Jurídico → 1 (módulo novo, documento `documentos/21-Fase8-Juridico.md`). Compras (18), CRM & Vendas (13) e Planejamento & Orçamento (8) só tiveram o texto ajustado, sem entidade nova. Produção, Expedição, Tesouraria e Portal do Cliente não mudaram. O desenho aprovado, com o texto das normas lidas, está em `documentos/20-Validacao-Bloco3-Desenho.md`.

#### Requisito que orientou o bloco

Folha, eSocial e jurídico têm em comum dados que a lei muda e que o sistema não pode fixar no código: tabelas progressivas, códigos oficiais, limites, prazos de guarda. Todo valor legal é linha com vigência ou parâmetro, e a carga inicial sai marcada como provisória até o contador e o RH conferirem. Onde a lei está em disputa (acréscimo da LC 224/2025), o sistema calcula sempre e a decisão de risco é da empresa.

#### Decisões de Alberto, na ordem em que aconteceram

- LGPD, certificados digitais, procurações e o societário (atos, capital social, distribuição de lucros e JCP) ficam no módulo novo Fase 8 — Jurídico. Cad_Empresa_Socio e Cad_Empresa_Responsavel continuam na Fase 0; o Jurídico só as referencia. Processos ficam no Jurídico (D-3, opção B).
- Cad_Usuario_Escopo genérico na Fase 0; as três estruturas paralelas de escopo (Estoque, Folha & RH e régua de aprovação) deixam de existir. Escopo sem linha significa sem restrição; o aprovador é ID_Aprovador no escopo genérico.
- Dado sensível tem cadastro próprio (Cad_Dado_Sensivel) e a permissão "ver dado sensível". Sexo e cor ou raça ficam na extensão de pessoa física do participante.
- O processo trabalhista (S-2500 e S-2501) é modelado por inteiro. O beneficiário final entra agora. O rótulo do módulo é Fase 8. O e-BEF entra agora.
- Os leiautes S-2500 e S-2501 (campos e enumerações) são conferidos contra o XSD oficial na consolidação, e os eventos passam por validação de esquema antes do envio. Alberto enviou depois os manuais do eSocial (MOS S-1.3 consolidado, manual web do processo trabalhista e outros) e os pacotes de XSD do S-1.3.00; a conferência foi feita com eles.
- Valores iniciais de INSS, IRRF e dividendos entram como provisórios, com tela de validação pelo RH e pelo contador para efetivar os dados (mecanismo Situacao_Dado com ID_Instancia_Aprovacao e área de aprovação validacao_dado_legal).
- LC 224/2025: o sistema sempre calcula o acréscimo; a empresa decide, com registro, se cumpre ou assume o risco, se deposita em juízo e se lança provisão (Mov_Apuracao_Decisao_Risco, no Jurídico). O resultado final das ADIs 7936 e 7982 não foi confirmado, e o desenho não depende dele.
- Cad_Participante_Deficiencia: uma linha por deficiência, cada uma com a sua data de início (há as de nascença e as que vêm ao longo da vida).
- O processo pode nascer numa vara e ser transferido: a movimentação é prevista (Mov_Processo_Juizo e andamentos).
- Perícia: acompanhamento com dados do perito, assistentes técnicos, quesitos e fase em que a perícia se encontra.
- Além da LGPD, regras de uso dos equipamentos da empresa (celulares, computadores e outros): Cad_Equipamento_Corporativo, Cad_Politica_Uso_Equipamento e ocorrências.

#### Resultado da consolidação

- 73 entidades novas (58 do desenho aprovado e 15 acrescentadas na consolidação, ver abaixo), 4 aposentadas (Cad_Rh_Escopo_Usuario, Cad_Estoque_Escopo_Usuario, Cad_Regua_Aprovador_Escopo, Cad_Rh_Processo_Administrativo_Judicial). O módulo Fase 8 — Jurídico tem 35 entidades.
- 33 domínios novos em Cad_Classe_Sistema: 30 do Bloco 3 e três que já eram usados por campos e faltavam na lista (area_rh, tipo_servico_lote_cnab, tipo_deducao_dere). rubrica_esocial e tipo_afastamento_esocial foram aposentados. Quatro tipos novos de notificação (vencimento de certificado, vencimento de procuração, prazo processual e prazo LGPD).
- Origem_Tipo de Mov_Lote_Lancamento ganhou processo_judicial, processo_trabalhista e distribuicao_lucro, entre outros; três novos gatilhos de aprovação; bloco de fechamento juridico.
- Auditoria: 471 entidades (eram 402), 1.224 chaves estrangeiras diretas, 16 referências genéricas, 0 chaves estrangeiras sem alvo, 0 nomes duplicados, 0 entidades sem chave primária, 0 campos compostos, 0 campos duplicados, 0 entidades com vigência sem o trio de campos. Há 25 nomes de campo com tipos diferentes em módulos diferentes (por exemplo data e data/hora); são diferenças de contexto, não erros. Modelo entidade-relacional regerado: 14 módulos, 46 diagramas mais o índice mestre.

#### Conferência do S-2500 e do S-2501 contra o XSD oficial

Alberto enviou os esquemas XSD do S-1.3.00 (seis pacotes, de 27/04/2026 a 18/01/2027, segundo o nome dos arquivos) e o MOS consolidado. A conferência usou o pacote mais recente: evtProcTrab é o S-2500 e evtContProc é o S-2501. Entre os pacotes o S-2500 mudou em julho e em outubro (CBO e cargo, nome social, observações do contrato, tipos de contrato permitidos na Justiça Comum) e o S-2501 mudou em novembro e dezembro (validação de CPF e regra do código de receita 188951); o dicionário segue o último. Uma primeira conferência, feita antes com a documentação de um fornecedor, já tinha mostrado que o desenho estava incompleto; o XSD oficial mostrou mais, e o grupo Mov_Rh_Processo_Trabalhista* foi refeito por inteiro (21 entidades; seis eram do desenho aprovado):

- Mov_Rh_Processo_Trabalhista deixou de ser extensão 1:1 de Cad_Processo. Cada S-2500 tem um trabalhador, um processo pode ter vários, e o mesmo trabalhador pode ter mais de um S-2500 no processo (ideSeqTrab); a chave passou a ser própria (ID_Processo_Trabalhista).
- A remuneração do S-2500 (dtRemun, vrSalFx, undSalFixo, dscSalVar) estava modelada como a do S-1200 (remunPerApur). Corrigida.
- Origem do processo: judicial, CCP/Ninter e Justiça Comum (com cota patronal e vara obrigatórias); tipo de CCP, sindicato, data e responsável direto ficam no processo. UF, município e vara saem de Mov_Processo_Juizo, que já previa a transferência de vara.
- Contrato: os nove tipos de contrato (tpContr), os indicadores, cargo, função, regime, tempo parcial, duração, sucessão, desligamento, término de diretor não empregado (categoria 721), local de trabalho, estabelecimento e os períodos e valores (repercussão de 1 a 5, indenizações substitutivas). Tabelas próprias para observações, mudança de categoria, unicidade contratual, abono, período (bases de contribuição, grau de exposição, FGTS e mudança de categoria) e trabalho intermitente.
- S-2501: passou a ter a camada de trabalhador (o evento é do processo e admite vários), com bases por competência, códigos de receita do IRRF, imposto de renda (rendimentos, moléstia grave, RRA, despesas), advogados, dedução por dependente, pensão alimentícia, retenção com exigibilidade suspensa (por tipo de apuração) e deduções suspensas com beneficiários. Os dependentes de infoDep saem de Cad_Participante_Dependente.
- Campos do desenho aprovado que não existem no leiaute e saíram: Contribuicao_Previdenciaria_Devida (deriva da repercussão do contrato), Tipo_Aviso_Previo e Dias_Aviso_Previo no contrato do processo (só existe a data projetada do fim do aviso indenizado). Campos de cálculo do sistema (base e valor do FGTS, base do IRRF, desconto do trabalhador) ficaram na base da apuração, identificados como não pertencentes ao leiaute.
- As listas fechadas do XSD (origem, tipo de CCP, tempo parcial, unidade do salário, repercussão, grau de exposição, tipo de rendimento e outras) entraram como enumeração no campo; só tipo_contrato_processo_esocial ficou como domínio, com os nove valores. O XSD não traz as listas de códigos da Tabela 19 (motivo de desligamento), CBO e códigos de receita das contribuições; elas vêm das cargas oficiais.

Ajustes gerais além do desenho aprovado: pela regra de identidade + versão, os cadastros mestres referenciados receberam ID de versão; a tabela de conexões da Fase 0 foi atualizada com as referências ao Jurídico.

#### Pontos em aberto

- Leiautes do S-2500 e do S-2501: conferidos contra o XSD oficial (versão mais recente enviada). Não há mais ponto aberto neles, salvo a troca de versão do esquema, que o eSocial publica com frequência.
- Lista de códigos de receita do IRRF do S-2501 (593656, 056152 e 188951): o XSD lista os três, e o MOS só nomeia o 188951 (IRRF sobre RRA). O significado dos outros dois não foi lido.
- Quantidade de códigos de cada tabela oficial do eSocial e subcódigos do DARF: não conferidos.
- Resultado final das ADIs 7936 e 7982 contra a LC 224/2025: não confirmado; o desenho não depende dele.
- Prazos de guarda de documentos e demais parâmetros legais: entram provisórios e passam pela validação de RH e contador.
- Regime geral de bens imóveis (vindo do Bloco 2): aguarda o regulamento.

#### Próximo passo

Revisão final do conjunto dos três blocos e definição do plano de implementação.
