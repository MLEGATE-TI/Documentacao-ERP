**ERP --- ESPECIFICAÇÃO TÉCNICA · FASE 8 · MÓDULO 14**

**Jurídico**

*Processos judiciais e administrativos, contingências e provisão (CPC
25), depósitos e garantias, suspensão de exigibilidade, perícia,
societário e distribuição de lucros, beneficiário final, LGPD, regras de
uso de equipamentos, certificados digitais e procurações.*

*Revisão 18 --- consolidação da revisão 112 do dicionário (documentos 398 a 403; D-N1017 a D-N1026): **4 entidades novas** da LGPD (pedido de autoridade, suboperador, compartilhamento e eliminação) e campos novos no tratamento, no incidente e no parâmetro. Regras **PP1 a PP7** (anexo, seção 25).*

*Revisão 17 --- consolidação da revisão 89 do dicionário (documento 334; D-N909 a D-N911): **12 entidades com vigência ganham chave e trava de período**. A lista está no anexo, seção 24.*

*Revisão 16 --- consolidação da revisão 88 do dicionário (documento 332; D-N903 a D-N907): **correção das definições** (identidades, obrigatoriedade, tamanhos e unicidades). Campo novo: `Mov_Lgpd_Solicitacao_Titular.ID_Empresa`. A lista completa está no anexo, seção 23.*

*Revisão 15 --- consolidação da revisão 85 do dicionário (documento 326; D-N892 a D-N894: Q326-4 e Q326-5): **1 entidade nova** (anexo, seção 22: `Mov_Assinatura_Restricao_Procuracao`, 13 campos). Regra **AS1**: o módulo que trata o retorno (eSocial, DCTFWeb, nota fiscal) **avisa o assinador** de que um evento não está habilitado para uma procuração; o assinador **registra** o aviso e **recusa antes de assinar** o próximo pedido para a mesma procuração e o mesmo perfil ou alvo, até o usuário corrigir a procuração. O assinador **continua sem tratar o retorno e sem decidir o conteúdo**. Regra (11) do assinador; texto novo em `Cad_Certificado_Digital_Uso.ID_Procuracao`.*

*Revisão 14 --- consolidação da revisão 81 do dicionário (documentos 317 e 318; D-N878 a D-N880): **nenhuma entidade nem campo novo** (`Mov_Lgpd_Consentimento.Meio_Coleta` **já tem** `email`). Entram duas **regras do módulo de privacidade** (anexo, seção 21): **FE3** (o emissor confere o consentimento antes de pedir o envio) e **FE6** (este módulo reconhece a palavra de saída, revoga o consentimento e pede a confirmação ao motor de mensagens). Os dois motores deixam de conferir consentimento: a regra é do emissor.*

*Revisão 13 --- consolidação da revisão 73 do dicionário (documento 291 e D-N789: Q-MO01-2): `Cad_Certificado_Digital_Uso` ganha `ID_Empresa_Representada`, `ID_Procuracao` e `Papel` (um A1 de procurador, como o da Mlegate, pode transmitir ou assinar por vários clientes, com a procuração conferida pelo assinador); regra (10) do assinador; a regra (4) passa a refletir a Q-MO01-1; nenhuma entidade nova. O parâmetro `certificado_terceiro_aceito` e a carga estão na Fase 0, seção 46.*

*Revisão 12 --- consolidação da revisão 72 do dicionário (documentos 287 e 288 e D-N776, D-N777, D-N785): `Mov_Lgpd_Consentimento.Meio_Coleta` ganha `whatsapp` e `contrato`; `Cad_Lgpd_Tratamento.Nome` e `Cad_Politica_Uso_Equipamento.Nome` passam a `texto (200)`; carga de uma linha provisória «comunicação por WhatsApp» em `Cad_Lgpd_Tratamento` (Fase 0, seção 45).*

*Revisão 11 --- consolidação da revisão 70 do dicionário (documento 284 e D-N771: Q284-1 e Q284-2): `Cad_Certificado_Digital` ganha `Impressao_Digital`, `Cnpj_Titular`, `ID_Segredo_Arquivo` e `ID_Segredo_Senha` e perde `Referencia_Cofre` e `Dias_Aviso_Vencimento`; a chave e a senha passam a ficar **cifradas** no cofre (`Cad_Cofre_Segredo`, documento 01, seção 44); o assinador recusa certificado vencido em todo uso.*

*Revisão 10 --- consolidação da revisão 68 do dicionário (documentos 276 e 277 (D-N754 e D-N756 a D-N761): serviço de assinatura único e procuração do eSocial por perfil): 4 entidades novas (anexo, seção 20: `Cad_Assinatura_Perfil`, `Cad_Assinatura_Perfil_Alvo`, `Mov_Assinatura` e `Cad_Procuracao_Perfil_Esocial`); 6 domínios novos em `Cad_Classe_Sistema` (`formato_assinatura`, `algoritmo_digest_assinatura`, `algoritmo_assinatura`, `canonicalizacao_assinatura`, `alvo_assinatura` e `perfil_procuracao_esocial`; os outros 10 da revisão 68 estão nos documentos 01 e 11); nenhum módulo assina por conta própria, todos pedem ao assinador, que escolhe o certificado e o perfil vigentes (documento 276, seção 6.2); o perfil do eSocial está validado no Manual do Desenvolvedor v1.16 (documento 277, seção 4); a procuração do eSocial reaproveita `Cad_Procuracao` e ganha a entidade filha dos perfis 1 a 9.*

*Revisão 9 --- consolidação da revisão 66 do dicionário (documento 268 (versão 2) (D-N736 e D-N737: importação do S-1070; Q268-1 a Q268-8 respondidas)): 3 entidades existentes alteradas; Cad_Processo com Formato_Numero contestacao_fap (processo FAP anterior a 2019) e área fgts; indicativo de suspensão 14 (contestação administrativa do FAP) e a lista do eSocial por tipo de processo em Mov_Processo_Suspensao; o juízo inicial criado pelo S-1070 em Mov_Processo_Juizo (documento 268).*

*Revisão 8 --- consolidação da revisão 36 do dicionário (documentos 159 e 196, com as respostas de Alberto de 10/11/2026, e a D-N523): 2 entidades novas (anexo, seção 19); consulta tributária e uniformização da jurisprudência administrativa (documento 159).*

*Revisão 7 --- consolidação da revisão 16 do dicionário (documentos 80 e 82, decisões D-N236 a D-N240 e D-N243 a D-N248, aprovadas por Alberto em 19/10/2026): 1 entidades existentes alteradas; lista de indicativos de suspensão da Reinf (13 valores, sem 06 e 07) e regra por tipo de processo (documento 82, D-N246).*

*Revisão 6 --- consolidação da revisão 12 do dicionário (documento 74, decisões D-N202 a D-N214, aprovadas por Alberto em 19/10/2026): 1 entidades existentes alteradas; texto de ID_Calendario_Limite_Pagamento (Q72-2 respondida).*

*Revisão 5 --- consolidação da revisão 11 do dicionário (documento 72, decisões D-N191 a D-N201, aprovadas por Alberto em 19/10/2026): 1 entidades existentes alteradas. O dicionário passa de 890 para 888 entidades.*

*Revisão 4 --- consolidação da revisão 4 do dicionário (documento 51: LC 224/2025, Mafon 2024 e 2025; decisões D-N118 a D-N124, aprovadas por Alberto em 12/10/2026): 3 entidades novas (anexo, seção 18); 2 entidades existentes alteradas. O dicionário passa de 829 para 837 entidades.*

*Revisão 3 --- consolidação da revisão 3 do dicionário (documentos 33 a 46, aprovada por Alberto em 12/10/2026): 2 entidades novas (anexo, seção 17); 4 entidades existentes alteradas. O dicionário passa de 543 para 829 entidades, construída junto com a Fase 0 e os demais módulos alterados.*

*Revisão 2 --- Bloco 4 da validação geral (EFD-Reinf), construída junto
com a revisão 46 da Fase 0 e a revisão 18 de Contabilidade & Fiscal:
Cad_Processo ganha Autoria_Acao (indAutoria do R-1070). O R-1070 sai de
Cad_Processo, Mov_Processo_Suspensao e Mov_Processo_Juizo sem entidade
nova, e os eventos da Reinf citam só processos e códigos de suspensão
aceitos num R-1070 com vigência que cubra o período.*

*Revisão 1 --- primeira entrega do módulo, construída junto com o Bloco
3 da validação geral do dicionário (Fase 0 revisão 45, Folha & RH
revisão 16, Estoque 14, Gestão de Contratos 7, Contabilidade & Fiscal 17
e Contas a Pagar/Receber 12). Desenho aprovado por Alberto no documento
20 do Projeto.*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Introdução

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

Este documento leva a mesma estrutura dos demais: função e dados juntos,
entidade por entidade. Ele nasce na revisão 1, junto com a consolidação
deste bloco.

Convenções, as mesmas dos demais documentos: prefixo Cad\_ para cadastro
e Mov\_ para movimentação; identificador com prefixo ID\_; vigência com
Vigencia_Inicio, Vigencia_Fim (31/12/9999 quando o fim é indefinido) e
Motivo_Vigencia; cadastro mestre referenciado por outras entidades com
identidade e versão (Cad_Processo, Cad_Lgpd_Tratamento,
Cad_Politica_Uso_Equipamento e Cad_Procuracao); tabela oficial só de
código e descrição vira domínio de Cad_Classe_Sistema; valor que a lei
muda com o tempo vira parâmetro com vigência, nunca constante no código.

Dados legais provisórios: os parâmetros de distribuição de lucros e de
LGPD (Cad_Distribuicao_Lucro_Parametro e Cad_Lgpd_Parametro) entram na
carga inicial como provisórios (Situacao_Dado = provisorio) e só passam
a validados quando o RH e o contador aprovam pela régua de aprovação da
Fase 0 (área validacao_dado_legal, Fase 0 seção 9). O dado provisório
calcula em simulação; pagar distribuição de lucros com parâmetro
provisório fica bloqueado.

Nota sobre a confiança do texto: o que veio de norma lida inteira está
afirmado; o que veio de resumo de terceiros está marcado como não
confirmado nas Notas (seção 15). Nesses pontos a estrutura está fixada e
os valores são conferidos na carga.

2\. Processos, Partes e Advogados

Um cadastro único de processos, judiciais e administrativos, que serve a
todos os módulos. Substitui Cad_Rh_Processo_Administrativo_Judicial, que
só existia para o eSocial, e dá ao GED, à Reinf, à apuração de IRPJ e
CSLL e ao trabalhista um lugar comum para apontar.

Cad_Processo

O processo judicial ou administrativo. A numeração segue a Resolução CNJ
65/2008 (20 dígitos, NNNNNNN-DD.AAAA.J.TR.OOOO, dígito verificador
módulo 97) nos processos judiciais, o NUP de 17 dígitos nos
administrativos federais, e livre nos demais.
 Revisão 66 (documento 268; D-N736 e D-N737): **o S-1070 importado cria o processo** (lote `xml_s1070` da folha externa; `tpProc` 1 = administrativo, 2 = judicial, 4 = processo FAP de exercício anterior a 2019). Identidade = empresa do lote + `Formato_Numero` + `Numero_Processo`. **Processo que já existe só é comparado** nos campos que o evento traz (tipo, autoria, área, vara, suspensões por `codSusp`); o que o evento não traz (valor da causa, responsável, partes, processo principal) **nunca é alterado**. **Valores de criação fixos** do que o evento não traz: `Polo_Empresa` = `ativo` (administrativo, FAP e judicial com autoria própria) ou `terceiro_interessado` (judicial com autoria de terceiro), `Situacao` = `em_andamento`, `Sigiloso` = falso, `Objeto` = `observacao` do evento ou o texto «Importado do S-1070 (sem descrição do evento); o Jurídico completa». **`fimValid` não encerra o processo** (só a suspensão). O S-1070 **nunca move, encerra nem apaga** o que o Jurídico controla (aviso).

*Vigência: sim --- objeto, valor da causa, situação e responsável mudam;
o número e a empresa não (identidade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Processo** | *identificador* | --- |
| **ID_Processo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Processo_Versao). ID_Processo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | Empresa do grupo que é parte. |
| **Formato_Numero** | *enumeração {cnj, nup, outro, contestacao_fap} --- identidade* | Diz como validar Numero_Processo. Revisão 66 (documento 268; Q268-3, D-N737): `contestacao_fap` é o processo **FAP de exercício anterior a 2019** (`tpProc` 4 do S-1070), número de **16 dígitos**, administrativo; serve para o ERP devolver o tipo 4 (e não o 1) ao gerar o evento. Só o `cnj` tem o dígito verificador (módulo 97) conferido. |
| **Numero_Processo** | *código (30) --- identidade* | Só dígitos ou caracteres, sem máscara. cnj: 20 dígitos com dígito verificador módulo 97 validado; nup: 17 dígitos. Substitui o campo de 21 posições de Folha & RH, que não cabia no padrão do CNJ. |
| **Tipo_Processo** | *enumeração {judicial, administrativo, arbitral}* | Alimenta o tipo de processo do S-1070 e do R-1070 (judicial ou administrativo). Revisão 66 (documento 268): no S-1070 importado, `tpProc` 1 = `administrativo`, 2 = `judicial` e 4 = `administrativo` com `Formato_Numero` = `contestacao_fap`. |
| **ID_Area_Processo** | *referência (Cad_Classe_Sistema, domínio = area_processo)* | trabalhista, tributario, civel, consumidor, ambiental, previdenciario, familia, societario, regulatorio, outro. "familia" cobre a pensão alimentícia. Revisão 66 (documento 268; Q268-4, D-N737): **`fgts`** (matéria exclusivamente FGTS e Contribuição Social Rescisória da LC 110/2001, `indMatProc` 7 do S-1070); a matéria 1 (tributária ou tributária e FGTS) é `tributario`. Valor de cadastro no domínio aberto, sem Carga. |
| **Polo_Empresa** | *enumeração {ativo, passivo, terceiro_interessado}* | --- |
| **Data_Distribuicao** | *data, opcional* | Distribuição inicial. Onde o processo tramita em cada momento está em Mov_Processo_Juizo (Fase 8 --- Jurídico, seção 3). |
| **Valor_Causa** | *número, opcional* | --- |
| **Objeto** | *texto* | Resumo do que se discute. Revisão 66 (documento 268): no S-1070 importado recebe a `observacao` do evento; sem ela, o texto fixo «Importado do S-1070 (sem descrição do evento); o Jurídico completa». |
| **Situacao** | *enumeração {em_andamento, suspenso, arquivado_provisoriamente, encerrado}* | --- |
| **Data_Encerramento** | *data, opcional* | --- |
| **Sigiloso** | *booleano* | Processo em segredo de justiça: exige a permissão "ver dado sensível". |
| **ID_Processo_Principal** | *referência (Cad_Processo, autorreferência, opcional)* | Recurso, apenso ou execução ligados ao processo de origem. Recurso com número novo é processo novo apontando para o principal. |
| **ID_Participante_Responsavel** | *referência (Cad_Participante, opcional)* | Responsável interno pelo acompanhamento. |
| **Autoria_Acao** | *enumeração {proprio_contribuinte, terceiro}, opcional* | Adicionado na revisão 2 (Bloco 4). indAutoria do R-1070 da Reinf: a ação é do próprio contribuinte ou de terceiro (outra entidade, empresa ou pessoa) em que o contribuinte é beneficiário. Obrigatório quando o processo alimenta o R-1070. Revisão 66 (documento 268): o S-1070 importado traz `indAutoria` (1 = `proprio_contribuinte`, 2 = `terceiro`), obrigatório no processo judicial. |
| **ID_Origem_Processo_Efd** | *referência (Cad_Classe_Sistema, domínio = origem_processo_efd, opcional)* | Novo na revisão 3 (documento 44). Origem do processo na EFD-Contribuições (x111 e 1010.IND_PROC): Justiça Federal, Receita Federal ou outros. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 44): ID_Origem_Processo_Efd.*

*Revisão 66 --- valores de enumeração novos: Formato_Numero (+contestacao_fap); campos alterados: ID_Area_Processo (+fgts no domínio), Tipo_Processo, Objeto, Autoria_Acao (descrições).*

Cad_Processo_Parte

Quem é parte no processo, além da própria empresa.

*Vigência: sim --- a parte entra e sai do processo.*

*Único: (ID_Processo, ID_Participante, ID_Papel_Processual, Vigencia_Inicio).*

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
                                                   (versão vigente) --- convenção da Fase
                                                   0, seção 2.

  **Motivo_Vigencia**       *texto, opcional*      Por que esta versão foi criada.
  ------------------------- ---------------------- ----------------------------------------

Cad_Processo_Advogado

Advogado ou escritório que atua no processo.

*Vigência: sim --- troca de patrono.*

*Único: (ID_Processo, ID_Participante, Vigencia_Inicio).*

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
                               (Cad_Procuracao,        processo (Fase 8 --- Jurídico, seção
                               opcional)*              12).

  **ID_Contrato_Honorarios**   *referência             Contrato de honorários, se houver.
                               (Cad_Gestao_Contrato,   
                               opcional)*              

  **Vigencia_Inicio**          *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                  Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente) --- convenção da Fase
                                                       0, seção 2.

  **Motivo_Vigencia**          *texto, opcional*       Por que esta versão foi criada.
  ---------------------------- ----------------------- ----------------------------------------

O que este cadastro substitui ou liga nos demais módulos:
Cad_Rh_Processo_Administrativo_Judicial (Folha & RH) foi aposentada e o
número passa para cá; Cad_Rh_Pensao_Alimenticia.ID_Processo_Judicial
aponta para Cad_Processo; Mov_Rh_Processo_Disciplinar.ID_Processo passou
a ID_Processo_Disciplinar, porque é sindicância ou PAD interno, e não
contencioso; Cad_Documento_Retencao.Sob_Processo_Judicial (booleano) deu
lugar a ID_Processo, e o sistema calcula a guarda suspensa enquanto o
processo estiver em andamento ou suspenso; Mov_Titulo.Origem_Tipo ganhou
processo_judicial, processo_trabalhista e distribuicao_lucro;
Mov_Lote_Lancamento.Origem_Tipo ganhou os valores de provisão, depósito
e distribuição; Cad_Bloco_Fechamento ganhou o bloco juridico, que trava
criação e alteração de prognóstico, de movimento de depósito e de
deliberação de distribuição de lucros em competência fechada.

3\. Juízo, Andamentos e Prognóstico (CPC 25)

Mov_Processo_Juizo

Onde o processo tramita, com o histórico da movimentação. O processo
pode nascer numa vara e ser transferido para outra (redistribuição,
declínio de competência), ou subir para outra instância em recurso; cada
passagem é uma linha, e a vigente é a que cobre a data. O tribunal, a
vara e a classe processual saíram de Cad_Processo para cá, porque mudam
a cada movimentação.

*Vigência: sim --- a vigência é o período em que o processo esteve
naquele juízo. Regra de integridade: no mesmo processo, um único juízo
por data, sem buracos entre a distribuição e o encerramento.*

*Único: (ID_Processo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Juizo** | *identificador* | --- |
| **ID_Processo** | *referência (Cad_Processo)* | --- |
| **Instancia** | *enumeração {primeiro_grau, segundo_grau, tribunal_superior, supremo_tribunal_federal, administrativa}* | --- |
| **ID_Tribunal** | *referência (Cad_Classe_Sistema, domínio = orgao_judicial_cnj, opcional)* | Órgão do Judiciário (segmento e tribunal do número CNJ), ou o órgão administrativo. Domínio, com a carga da tabela do CNJ. |
| **ID_Estado** | *referência (Cad_Estado, opcional)* | UF da vara ou do órgão. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional)* | Comarca ou município da vara. |
| **Identificador_Vara** | *código (até 4), opcional* | Código da vara ou do órgão julgador (idVara do eSocial). Revisão 66 (documento 268; Q268-8, D-N737): o S-1070 importado (judicial com matéria 1) traz `ufVara`, `codMunic` e `idVara` e cria **só o primeiro juízo** (`Instancia` = `primeiro_grau`, `Motivo_Movimentacao` = `distribuicao_inicial`); **nunca muda** o juízo de processo que existe (aviso; a redistribuição é do Jurídico). |
| **Nome_Vara_Ou_Orgao** | *texto, opcional* | Ex.: "3ª Vara do Trabalho de Sorocaba", "2ª Turma". |
| **ID_Classe_Processual** | *referência (Cad_Classe_Sistema, domínio = classe_processual_cnj, opcional)* | Classe na instância, da Tabela Processual Unificada. Muda quando o processo sobe em recurso. |
| **Motivo_Movimentacao** | *enumeração {distribuicao_inicial, redistribuicao, declinio_competencia, remessa_em_recurso, retorno_do_recurso, outro}* | Por que o processo passou a tramitar aqui. A primeira linha é sempre distribuicao_inicial. |
| **ID_Juizo_Anterior** | *referência (Mov_Processo_Juizo, autorreferência, opcional)* | De onde veio. Vazio na distribuição inicial. |
| **ID_Andamento_Origem** | *referência (Mov_Processo_Andamento, opcional)* | O andamento que registrou a remessa ou a redistribuição. |
| **Numero_No_Orgao** | *código (30), opcional* | Número do processo no órgão de destino, quando o recurso recebe numeração própria. O número de Cad_Processo é o de origem. |
| **ID_Orgao_Administrativo** | *referência (Cad_Classe_Sistema, domínio = orgao_processo_administrativo, opcional)* | Novo na revisão 3 (documento 44). Órgão do processo administrativo (1020 e 1809): RFB, DRJ, CARF ou outro. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 66 --- campos alterados: Identificador_Vara (descrição).*

*Revisão 3 --- campos novos (documento 44): ID_Orgao_Administrativo.*

Mov_Processo_Andamento

Cada movimento do processo e cada prazo que ele cria.

*Vigência: não --- registra um evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Andamento** | *identificador* | --- |
| **ID_Processo** | *referência (Cad_Processo)* | --- |
| **Data_Hora_Andamento** | *data/hora* | --- |
| **ID_Tipo_Andamento** | *referência (Cad_Classe_Sistema, domínio = tipo_andamento_processo)* | Movimentos mais usados da TPU do CNJ. |
| **Descricao** | *texto* | --- |
| **ID_Documento** | *referência (Cad_Documento, opcional)* | Peça, decisão ou publicação guardada no GED. |
| **ID_Pericia** | *referência (Mov_Processo_Pericia, opcional)* | Preenchido quando o andamento trata de uma perícia (Fase 8 --- Jurídico, seção 6). |
| **Origem_Andamento** | *enumeração {manual, publicacao, integracao_tribunal}* | --- |
| **Data_Prazo_Fatal** | *data, opcional* | Preenchida quando o andamento abre um prazo. |
| **Data_Prazo_Cumprido** | *data, opcional* | --- |
| **ID_Participante_Responsavel_Prazo** | *referência (Cad_Participante, opcional)* | --- |
| **Tipo_Ciencia** | *enumeração {intimacao, comunicado}, opcional* | Novo na revisão 3 (documento 37). Tipo da ciência do e-Processo: intimação ou simples comunicado. |
| **Natureza_Ciencia** | *enumeração {eletronica, postal, pessoal, edital}, opcional* | Novo na revisão 3 (documento 37). Natureza da ciência; ela se efetiva conforme a natureza (no edital, no fim da validade ou no comparecimento). |
| **Data_Ciencia** | *data, opcional* | Novo na revisão 3 (documento 37). Data da ciência, de onde conta o prazo de manifestação. |
| **Prazo_Manifestacao_Dias** | *número, opcional* | Novo na revisão 3 (documento 37). Prazo para manifestação, em dias contados da ciência; informado pelo ato e nunca fixo. |
| **Situacao_Ciencia** | *enumeração {pendente, efetivada, arquivada}, opcional* | Novo na revisão 3 (documento 37). Situação da ciência: pendente, efetivada ou arquivada. |

*Revisão 3 --- campos novos (documento 37): Tipo_Ciencia, Natureza_Ciencia, Data_Ciencia, Prazo_Manifestacao_Dias, Situacao_Ciencia.*

Mov_Processo_Prognostico

Avaliação do risco de perda, pelo CPC 25, e a decisão da empresa sobre o
tratamento contábil. O sistema sugere pelo CPC 25 (provável: provisão;
possível: divulgação em nota explicativa; remoto: nada), mas quem decide
é a empresa. Só uma avaliação vale por vez (a janela de vigência não se
sobrepõe).

*Vigência: sim --- o prognóstico e o valor estimado mudam ao longo do
processo; o histórico responde à auditoria.*

*Único: (ID_Processo, Vigencia_Inicio).*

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
                                                              (versão vigente) --- convenção da Fase
                                                              0, seção 2.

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

4\. Depósitos Judiciais e Garantias

Mov_Processo_Deposito_Garantia

Depósito judicial ou recursal e qualquer garantia oferecida ou tomada no
processo (seguro-garantia, carta de fiança, penhora, bloqueio, caução).
Quando o depósito é integral e suspende a exigibilidade de tributo, é
Mov_Processo_Suspensao que aponta para ele.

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

Cada movimento do depósito, que gera lançamento contábil próprio.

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

5\. Suspensão de Exigibilidade (S-1070, R-1070, LC 224)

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

Uma suspensão de exigibilidade que um processo concede sobre um tributo
ou contribuição. A vigência é a da eficácia da decisão.

*Vigência: sim --- a liminar vale de uma data a outra; cassação ou
revogação encerra a vigência. O envio ao eSocial e à Reinf fica em
Mov_Esocial_Evento e no evento da Reinf.*

*Único: (ID_Processo, ID_Indicativo_Suspensao, Codigo_Suspensao, ID_Imposto, Abrangencia, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Processo_Suspensao** | *identificador* | --- |
| **ID_Processo** | *referência (Cad_Processo)* | --- |
| **ID_Indicativo_Suspensao** | *referência (Cad_Classe_Sistema, domínio = codigo_suspensao_esocial)* | indSusp: liminar, depósito, tutela antecipada, sentença, acórdão e demais valores (13 valores na Reinf: 01 a 05, 08 a 13, 90 e 92; os códigos 06 e 07 não existem, conferido no leiaute 2.1.2b, R-1070). Processo administrativo aceita só 03, 90 e 92; processo judicial aceita os demais. Mesmo domínio já existente; que o eSocial usa os mesmos 13 valores não foi conferido (revisão 16, documento 82, D-N246). Revisão 66 (documento 268; Q268-5, D-N737): **conferido no esquema S-1.3 do S-1070**: o eSocial usa os 13 valores **mais o 14** (contestação administrativa do FAP), que **entra no domínio** (valor de cadastro, sem Carga), e a **lista por tipo difere da da Reinf**: no S-1070, processo administrativo (`tpProc` 1) aceita **03, 14 e 92**; judicial (2), **01, 02, 04, 05, 08 a 13, 90 e 92**; FAP (4), **só 14**. A regra acima (03, 90 e 92) é a da **Reinf**; **cada destino confere a sua lista** na geração e na importação (o domínio é único). |
| **Codigo_Suspensao** | *código (14), opcional* | codSusp: número da decisão, do depósito ou do ato que suspende. Revisão 66 (documento 268): no S-1070 é **numérico, de 1 a 14 dígitos**, e é a **chave da suspensão dentro do processo**; a importação casa por ele (suspensão do Jurídico sem código não casa: aviso). |
| **Data_Decisao** | *data* | dtDecisao. Revisão 66 (documento 268; Q268-7): no S-1070 importado é também o `Vigencia_Inicio` da primeira versão da suspensão; o `fimValid` do evento é o `Vigencia_Fim`. |
| **Deposito_Integral** | *booleano* | indDeposito. Revisão 66 (documento 268): no S-1070 é **S** para 02 e 03 e **N** para 90; a importação **não cria o depósito** (aviso). |
| **ID_Deposito_Garantia** | *referência (Mov_Processo_Deposito_Garantia, opcional)* | O depósito que sustenta a suspensão. Revisão 66: fica **vazio** na suspensão importada do S-1070. |
| **ID_Imposto** | *referência (Cad_Imposto, opcional)* | Tributo ou contribuição que a decisão alcança. |
| **Abrangencia** | *enumeração {contribuicao_previdenciaria, rat, fap, terceiros, irrf_retencao, pis_cofins, irpj_csll, acrescimo_lc_224, outra}* | Escopo da decisão dentro do tributo. Revisão 66 (documento 268; Q268-6): na suspensão importada do S-1070, `fap` (processo FAP ou `indSusp` 14) ou `outra` (o evento não diz qual tributo a decisão alcança); o Jurídico completa. |
| **Situacao_Eficacia** | *enumeração {vigente, cassada, revogada, transitada_em_julgado}* | Revisão 66 (documento 268; Q268-6): na suspensão importada do S-1070, `transitada_em_julgado` para o `indSusp` 90 (decisão definitiva) e `vigente` para os demais; a importação **nunca encerra** uma suspensão (cassação e revogação são do Jurídico). |
| **Observacao** | *texto, opcional* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 16 --- campos alterados: ID_Indicativo_Suspensao.*

*Revisão 66 --- campos alterados: ID_Indicativo_Suspensao (+14 no domínio), Codigo_Suspensao, Data_Decisao, Deposito_Integral, ID_Deposito_Garantia, Abrangencia, Situacao_Eficacia (descrições).*

A decisão da empresa sobre recolher ou assumir o risco do acréscimo da
LC 224/2025, com a régua de aprovação, o depósito e a provisão, é
registrada em Mov_Apuracao_Decisao_Risco (Contabilidade & Fiscal,
revisão 17), que referencia esta suspensão, o prognóstico (seção 3) e o
depósito (seção 4).

6\. Perícia: Acompanhamento, Perito, Assistentes Técnicos e Fase

Requisito de Alberto: o processo pode passar por perícia, e o sistema
acompanha a perícia --- quem é o perito, quem são os assistentes
técnicos e em que momento ela está. O rito segue a prova pericial do
Código de Processo Civil (arts. 464 a 480): o juízo determina, nomeia o
perito, fixa honorários, as partes indicam assistentes técnicos e
apresentam quesitos, há a diligência, o laudo e a manifestação das
partes sobre ele. A fase atual é sempre a última do histórico de fases,
e a data do laudo aciona a reavaliação do prognóstico (seção 3).

Mov_Processo_Pericia

Uma perícia dentro de um processo. Um processo pode ter mais de uma
(contábil e médica, por exemplo).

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
                                                                            sensível (Fase 0, seção 13).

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

O histórico das fases da perícia: em que momento ela se encontra e por
onde passou.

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

O perito e os assistentes técnicos da perícia. Os dados de contato saem
de Cad_Participante; o registro no conselho profissional fica aqui.

*Vigência: sim --- a substituição do perito ou do assistente é uma nova
versão, com o motivo.*

*Único: (ID_Pericia, ID_Participante, Papel, Vigencia_Inicio).*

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
                                                                                (versão vigente) --- convenção da Fase
                                                                                0, seção 2.

  **Motivo_Vigencia**                    *texto, opcional*                      Por que esta versão foi criada.
  -------------------------------------- -------------------------------------- ----------------------------------------

Mov_Processo_Pericia_Quesito

Os quesitos da perícia e as respostas do perito.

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
Pagar e o depósito da seção 4; a mudança de fase que passa por laudo
entregue gera o aviso de reavaliação do prognóstico. O laudo em perícia
médica ou de insalubridade é dado de saúde: a classe de documento
correspondente é sensível.

7\. Capital Social e Atos Societários

Cad_Empresa_Socio e Cad_Empresa_Responsavel ficam na Fase 0, como
decidido. O Jurídico acrescenta o que faltava em volta deles: o capital
social, os atos que criam e mudam a sociedade, e a distribuição de
lucros e de juros sobre o capital próprio. A distribuição é o que
alimenta os valores pagos por sócio do registro Y600 da ECF, que o Bloco
2 deixou esperando (V-28); o pró-labore vem da folha.

Mov_Ato_Societario

Contrato social, alteração, ata de assembleia ou de reunião, distrato e
demais atos que mudam a sociedade ou deliberam sobre ela, com o
arquivamento na Junta Comercial.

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

Capital social da empresa, com histórico.

*Vigência: sim --- cada aumento ou redução é uma nova versão, com o ato
que a motivou.*

*Único: (ID_Empresa, Vigencia_Inicio).*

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
                                                        (versão vigente) --- convenção da Fase
                                                        0, seção 2.

  **Motivo_Vigencia**           *texto, opcional*       Por que esta versão foi criada.
  ----------------------------- ----------------------- ----------------------------------------

Nas entidades da Fase 0, ganham ID_Ato_Societario (opcional):
Cad_Empresa_Socio (o ato que admitiu ou alterou a participação) e
Cad_Empresa_Responsavel (o ato que nomeou o administrador ou o
procurador). Em Cad_Empresa_Responsavel, Tipo_Papel ganha
encarregado_dados (seção 10), e Registro_Crc, um texto que repete
Estado_Crc e Numero_Sequencial_Crc, é aposentado (Fase 0, seção 6).

8\. Distribuição de Lucros e JCP (Lei 15.270/2025)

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

Parâmetros da retenção sobre distribuição de lucros e JCP. Uma linha por
vigência.

*Vigência: sim --- a legislação mudou em 2025 e pode mudar de novo; a
distribuição usa a versão vigente na data do pagamento.*

*Único: (Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Parametro_Distribuicao** | *identificador* | --- |
| **Limite_Mensal_Retencao** | *número* | Carga inicial: R\$ 50 mil por fonte pagadora e beneficiário pessoa física no mês de pagamento. Provisório. |
| **Base_Incidencia** | *enumeração {total_pago_no_mes, excedente_ao_limite}* | Como a retenção incide quando o limite é passado. Carga inicial: total_pago_no_mes. Provisório. |
| **Criterio_Acumulo_Fonte** | *enumeração {cnpj_raiz, cnpj_completo}* | O que conta como "mesma fonte pagadora" no acúmulo. Carga inicial: cnpj_raiz (mesma pessoa jurídica). Provisório. |
| **Aliquota_Irrf_Residente** | *número* | Carga inicial: 10%. |
| **Aliquota_Irrf_Nao_Residente** | *número* | Carga inicial: 10%. |
| **Aliquota_Irrf_Jcp** | *número* | Carga: 17,5% desde 01/01/2026 (LC 224/2025, art. 8º, que reescreve o art. 9º, § 2º, da Lei 9.249). A linha anterior, de 15%, vale até 31/12/2025. |
| **ID_Calendario_Corte_Lucro** | *referência (Cad_Calendario_Transicao)* | Revisão 11 (documento 72, D-N193): A linha do calendário com o parâmetro corte_lucro_transicao (carga inicial 31/12/2025, provisório). Lucro apurado até essa data e deliberado até a data limite fica fora da retenção. Antes Data_Corte_Lucro_Transicao, data. |
| **ID_Calendario_Limite_Deliberacao** | *referência (Cad_Calendario_Transicao)* | Revisão 11 (documento 72, D-N193): A linha do calendário com o parâmetro limite_deliberacao_lucro_transicao (carga inicial 31/12/2025, provisório). Antes Data_Limite_Deliberacao_Transicao, data. |
| **ID_Calendario_Limite_Pagamento** | *referência (Cad_Calendario_Transicao, opcional)* | Revisão 11 (documento 72, D-N193): A linha do calendário com o parâmetro limite_pagamento_lucro_transicao (carga inicial 31/12/2028, parâmetro sem valor fixo, ajustável por versão nova da linha; antes só o ano 2028; Q72-2 respondida em 19/10/2026). Antes Ano_Limite_Pagamento_Transicao, número. |
| **Codigo_Receita_Darf** | *código (4), opcional* | Carga inicial: 1841. Não confirmado. |
| **ID_Natureza_Rendimento** | *referência (Cad_Natureza_Rendimento, opcional)* | Natureza do rendimento na Reinf, em geral a de lucros e dividendos. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | Fase 0, seção 9 (validação de dados legais provisórios). A carga inicial entra como provisória e só passa a validada com a aprovação de RH e contador. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia, opcional)* | Validação pela régua de aprovação (Fase 0, seção 9). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 4 --- campos alterados (documento 51): Aliquota_Irrf_Jcp.*

*Revisão 11 --- campos que mudam de nome e de tipo: Data_Corte_Lucro_Transicao → ID_Calendario_Corte_Lucro; Data_Limite_Deliberacao_Transicao → ID_Calendario_Limite_Deliberacao; Ano_Limite_Pagamento_Transicao → ID_Calendario_Limite_Pagamento.*

*Revisão 12 --- campos alterados: ID_Calendario_Limite_Pagamento.*

Mov_Distribuicao_Lucro

A deliberação de distribuir lucros ou pagar JCP, pelo ato societário que
a aprovou.

*Vigência: não --- registra a deliberação.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Distribuicao_Lucro** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Ato_Societario** | *referência (Mov_Ato_Societario)* | Ata ou alteração que deliberou. |
| **Tipo_Distribuicao** | *enumeração {dividendo, jcp, antecipacao_lucro}* | --- |
| **Data_Referencia_Lucro** | *data* | Data do balanço ou do período de que o lucro sai. |
| **Data_Deliberacao** | *data* | --- |
| **Data_Pagamento_Prevista** | *data, opcional* | --- |
| **Valor_Total_Deliberado** | *número* | --- |
| **Forma_Rateio** | *enumeração {proporcional_participacao, desproporcional_conforme_ato}* | A desproporcional exige que o ato societário a autorize. |
| **Lucro_Regime_Transicao** | *booleano* | Calculado e armazenado: verdadeiro quando Data_Referencia_Lucro e Data_Deliberacao cabem nas datas de corte do parâmetro vigente. |
| **ID_Lote** | *referência (Mov_Lote_Lancamento, opcional)* | Lançamento da deliberação (Origem_Tipo = distribuicao_lucro ou juros_capital_proprio). |
| **ID_Jcp_Calculo** | *referência (Mov_Jcp_Calculo, opcional)* | Novo na revisão 4 (documento 51). Cálculo do limite do JCP que sustenta a deliberação. Só no tipo jcp. Sem a condição do dobro atendida, a deliberação emite alerta com justificativa. |
| **Situacao** | *enumeração {deliberada, paga_parcialmente, paga, cancelada}* | --- |

*Revisão 4 --- campos novos (documento 51): ID_Jcp_Calculo.*

Mov_Distribuicao_Lucro_Socio

A parte de cada sócio na deliberação.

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

Cada pagamento ao sócio, com o cálculo da retenção do mês. O acúmulo é
sempre do mês do pagamento.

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

9\. Beneficiário Final (e-BEF, IN RFB 2.290/2025)

A Instrução Normativa RFB 2.290/2025 (e-BEF) obriga a informar quem,
pessoa física, controla a empresa, ainda que por cadeia de outras
empresas. Não estava no relatório 15; Alberto decidiu que entra agora, e
a decisão foi aplicada nesta revisão. Como o quadro societário direto
(Cad_Empresa_Socio) já está na Fase 0, o custo é uma entidade só.

Cad_Empresa_Beneficiario_Final

Pessoa física que controla a empresa, direta ou indiretamente.

*Vigência: sim.*

*Único: (ID_Empresa, ID_Participante, Tipo_Controle, ID_Socio_Intermediario, Vigencia_Inicio).*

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
                                                            (versão vigente) --- convenção da Fase
                                                            0, seção 2.

  **Motivo_Vigencia**          *texto, opcional*            Por que esta versão foi criada.
  ---------------------------- ---------------------------- ----------------------------------------

10\. LGPD

Hoje a LGPD só aparece no recrutamento (Cad_Pre_Cadastro). Faltam o
registro do que se trata e por quê, o consentimento fora do
recrutamento, o atendimento ao titular, o registro de incidentes e o
encarregado. O desenho segue os artigos 7, 8, 11, 18, 19, 37, 38, 41 e
48 e as Resoluções CD/ANPD 2/2022, 15/2024, 18/2024 e 19/2024. Prazos e
condições vão para parâmetro. Alberto acrescentou as regras de uso dos
equipamentos da empresa (celulares, computadores e outros), que entram
na seção 11 e se ligam à LGPD.

Cad_Lgpd_Parametro

Prazos legais que o sistema controla. Uma linha por vigência.

*Vigência: sim.*

*Único: (Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lgpd_Parametro** | *identificador* | --- |
| **Prazo_Resposta_Titular_Dias** | *número* | Carga inicial: 15 dias para a declaração completa (art. 19, II). Provisório. |
| **Prazo_Comunicacao_Incidente_Dias_Uteis** | *número* | Carga inicial: 3 dias úteis a partir da ciência (Resolução CD/ANPD 15/2024). Provisório. |
| **Prazo_Autoridade_Europeia_Horas** | *inteiro, opcional* | Revisão 112 (documento 400): 72 horas, só para o tratamento alcançado pelo regulamento europeu (art. 33). Vazio: não se aplica. |
| **Anos_Guarda_Incidente** | *inteiro* | Revisão 112 (documento 399): cinco anos do registro, mesmo do incidente não comunicado (art. 10). |
| **Dobra_Prazo_Pequeno_Porte** | *booleano* | Revisão 112 (documento 399): os prazos contam em dobro para agente de pequeno porte (arts. 6º, § 8º, e 9º, § 6º). |
| **Prazo_Complemento_Dias_Uteis** | *inteiro* | Revisão 112 (documento 399): 20 dias úteis para completar a comunicação à ANPD (Resolução CD/ANPD 15/2024, art. 6º, § 3º). |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | Fase 0, seção 9 (validação de dados legais provisórios). A carga inicial entra como provisória e só passa a validada com a aprovação de RH e contador. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia, opcional)* | Validação pela régua de aprovação (Fase 0, seção 9). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Lgpd_Tratamento

Registro das operações de tratamento (art. 37): o que se trata, para quê
e com qual base legal.

*Vigência: sim --- a finalidade e a base legal mudam por decisão.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tratamento** | *identificador* | --- |
| **ID_Tratamento_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Lgpd_Tratamento_Versao). ID_Tratamento é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | --- |
| **Nome** | *texto (200) --- identidade* | Ex.: "Folha de pagamento", "Banco de talentos". |
| **Finalidade** | *texto* | --- |
| **Categorias_Dado** | *texto (1000), opcional* | Revisão 112 (documento 400): que tipos de dado entram. Pede também o regulamento europeu, art. 30. |
| **Medidas_Seguranca** | *texto (1000), opcional* | Revisão 112 (documento 400): resumo da proteção. Idem. |
| **ID_Base_Legal** | *referência (Cad_Classe_Sistema, domínio = base_legal_lgpd)* | Arts. 7 e 11. |
| **ID_Categoria_Titular** | *referência (Cad_Classe_Sistema, domínio = categoria_titular_lgpd)* | colaborador, candidato, cliente, fornecedor, socio, visitante, dependente. |
| **Trata_Dado_Sensivel** | *booleano* | Verdadeiro liga o tratamento aos campos de Cad_Dado_Sensivel. |
| **Decisao_Automatizada** | *booleano* | Revisão 112 (documento 401): o sistema decide sozinho sobre a pessoa (LGPD, art. 20). Ex.: limite de crédito. |
| **Criterio_Decisao** | *texto (1000), opcional* | Revisão 112 (documento 401): o critério, em português simples. Obrigatório quando a decisão é automática. |
| **Compartilhado_Com** | *texto, opcional* | Órgãos e terceiros que recebem os dados. |
| **Transferencia_Internacional** | *booleano* | Art. 33. |
| **Mecanismo_Transferencia** | *enumeração {pais_reconhecido, clausulas_padrao, clausulas_especificas, normas_do_grupo, hipotese_da_lei}, opcional* | Revisão 112 (documento 400): obrigatório quando há transferência (Resolução CD/ANPD 19/2024, art. 9º). |
| **ID_Documento_Clausulas** | *referência (Cad_Documento), opcional* | Revisão 112 (documento 400): as cláusulas-padrão assinadas, sem mudar o texto (art. 16). |
| **ID_Documento_Classe** | *referência (Cad_Documento_Classe, opcional)* | A classe de documento cuja guarda sustenta o tratamento. |
| **Prazo_Retencao_Meses** | *número, opcional* | --- |
| **Exige_Relatorio_Impacto** | *booleano* | --- |
| **ID_Documento_Relatorio_Impacto** | *referência (Cad_Documento, opcional)* | --- |
| **ID_Participante_Responsavel** | *referência (Cad_Participante, opcional)* | Área ou pessoa dona do tratamento. |
| **ID_Participante_Controlador** | *referência (Cad_Participante), opcional* | Revisão 112 (documento 400): preenchido quando a empresa trata o dado **por conta de outra** (operadora). Vazio: ela mesma decide. |
| **ID_Participante_Controlador_Conjunto** | *referência (Cad_Participante), opcional* | Revisão 112 (documento 401): quando duas empresas decidem juntas sobre o dado. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Lgpd_Consentimento

Consentimento dado por um titular, fora ou dentro do recrutamento.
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
                              papel, whatsapp,         
                              contrato}*               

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

Pedido de um titular (art. 18) e o atendimento.

*Vigência: não.*

  ------------------------------- ---------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**              **Descrição / regra**

  **ID_Solicitacao**              *identificador*              ---

  **ID_Empresa**                  *referência (Cad_Empresa)*   Revisão 88 (documento 332; D-N907:
                                                               Q332-6): a empresa a que o titular fez o
                                                               pedido (o controlador).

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

Incidente de segurança com dado pessoal e a comunicação à ANPD e aos
titulares (art. 48).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Incidente** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Data_Ocorrencia** | *data/hora, opcional* | --- |
| **Data_Ciencia** | *data/hora* | Contagem do prazo de comunicação. |
| **Descricao** | *texto* | --- |
| **Natureza_Dados** | *texto (1000)* | Revisão 112 (documento 399): que dados e de que tipo (art. 6º, § 2º, I). |
| **Causa_Principal** | *texto (1000), opcional* | Revisão 112 (documento 399): a causa, quando se sabe. |
| **Afeta_Crianca_Ou_Idoso** | *booleano* | Revisão 112 (documento 399): um dos critérios de risco (art. 5º). |
| **Afeta_Dado_Financeiro** | *booleano* | Revisão 112 (documento 399): idem. |
| **Afeta_Dado_Acesso** | *booleano* | Revisão 112 (documento 399): idem: senha, código, chave. |
| **Total_Titulares_Tratados** | *número, opcional* | Revisão 112 (documento 399): quantas pessoas há na atividade afetada, e não só as atingidas. |
| **Avaliacao_Risco** | *texto* | Revisão 112 (documento 399): o que pode acontecer com as pessoas. |
| **Medidas_Antes** | *texto, opcional* | Revisão 112 (documento 399): a proteção que já havia. Dado cifrado pesa a favor (LGPD, art. 48, § 3º). |
| **Motivo_Demora** | *texto (1000), opcional* | Revisão 112 (documento 399): obrigatório fora do prazo. |
| **Motivo_Nao_Comunicar** | *texto (1000), opcional* | Revisão 112 (documento 399): obrigatório quando não comunica. |
| **ID_Participante_Operador** | *referência (Cad_Participante), opcional* | Revisão 112 (documento 399): o fornecedor em que o incidente aconteceu, se foi nele. |
| **Afeta_Dado_Sensivel** | *booleano* | --- |
| **Quantidade_Titulares_Afetados** | *número, opcional* | --- |
| **Risco_Relevante** | *booleano* | Risco ou dano relevante aos titulares: exige comunicação. |
| **Data_Limite_Comunicacao** | *data* | Calculada e armazenada: ciência mais o prazo, em dias úteis. |
| **Data_Limite_Complemento** | *data, opcional* | Revisão 112 (documento 399): vinte dias úteis da comunicação. |
| **Data_Complemento** | *data/hora, opcional* | Revisão 112 (documento 399): quando foi. |
| **Data_Comunicacao_Anpd** | *data/hora, opcional* | --- |
| **Numero_Protocolo_Anpd** | *código (30), opcional* | --- |
| **Data_Comunicacao_Titulares** | *data/hora, opcional* | --- |
| **Medidas_Adotadas** | *texto, opcional* | --- |
| **ID_Participante_Encarregado** | *referência (Cad_Participante, opcional)* | --- |
| **Situacao** | *enumeração {em_analise, comunicado, sem_risco_relevante, encerrado}* | --- |
| **Data_Fim_Guarda** | *data* | Revisão 112 (documento 399): o registro não se apaga antes. |

Encarregado (art. 41; Resolução CD/ANPD 18/2024):
Cad_Empresa_Responsavel.Tipo_Papel ganha encarregado_dados. A identidade
e o contato do encarregado saem do participante. A eliminação atendida
ao titular respeita a guarda obrigatória: Cad_Documento_Retencao impede
o descarte antes do vencimento, e a solicitação registra a negativa
justificada. Cad_Pre_Cadastro.Dados_Basicos (campo composto) é
desmembrado na Fase 0, seção 7.

11\. Regras de Uso de Equipamentos da Empresa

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

Equipamento que a empresa fornece, ou que o colaborador traz e a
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

A política de uso de equipamentos da empresa, com o texto integral no
GED.

*Vigência: sim --- cada revisão da política é uma versão. Nova versão
que muda regra exige novo aceite de quem já usa equipamento, e o sistema
abre a pendência.*

  ---------------------------- ------------------ ----------------------------------------
  **Campo**                    **Tipo lógico**    **Descrição / regra**

  **ID_Politica_Uso**          *identificador*    ---

  **ID_Politica_Uso_Versao**   *identificador da  Chave primária da versão (tabela física
                               versão*            Cad_Politica_Uso_Equipamento_Versao).
                                                  ID_Politica_Uso é a identidade, única e
                                                  referenciada pelas outras tabelas; cada
                                                  versão guarda a sua janela de vigência
                                                  --- Fase 0, seção 2.

  **ID_Empresa**               *referência        ---
                               (Cad_Empresa) ---  
                               identidade*        

  **Nome**                     *texto (200) ---   ---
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
                                                  (versão vigente) --- convenção da Fase
                                                  0, seção 2.

  **Motivo_Vigencia**          *texto, opcional*  Por que esta versão foi criada.
  ---------------------------- ------------------ ----------------------------------------

Cad_Politica_Uso_Equipamento_Regra

Uma regra da política, estruturada.

*Vigência: sim --- a regra muda com a política.*

*Único: (ID_Politica_Uso, ID_Tipo_Equipamento, ID_Tipo_Regra, Vigencia_Inicio).*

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
                                                              (versão vigente) --- convenção da Fase
                                                              0, seção 2.

  **Motivo_Vigencia**       *texto, opcional*                 Por que esta versão foi criada.
  ------------------------- --------------------------------- ----------------------------------------

Mov_Politica_Uso_Aceite

O aceite da política por um colaborador ou terceiro.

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

A quem o equipamento foi entregue, e a devolução.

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

Perda, furto, roubo, dano, uso indevido ou acesso indevido com um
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
                                                                    prazo de comunicação da Fase 8 ---
                                                                    Jurídico, seção 10.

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

12\. Certificados Digitais

Toda transmissão fiscal, trabalhista e bancária depende de certificado
ICP-Brasil (e-CNPJ ou e-CPF, tipo A1 ou A3, Resolução CG 211/2024)
dentro do prazo, e várias dependem de procuração (a eletrônica do e-CAC
segue a IN RFB 1.751/2017). O dicionário guarda quem tem qual
certificado, para quê, até quando, e quem tem poder de quê. A chave
privada e a senha nunca entram no banco do ERP: ficam **cifradas** no cofre (`Cad_Cofre_Segredo`, Fase 0, seção 44),
e o cadastro guarda só a referência a ele (revisão 70).

Cad_Certificado_Digital

Certificado digital de uma empresa ou de uma pessoa física que a
representa.

*Vigência: não --- a validade é do próprio certificado; renovação é
certificado novo apontado pelo substituto.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Certificado** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Participante_Titular** | *referência (Cad_Participante)* | Empresa (e-CNPJ) ou responsável (e-CPF). |
| **Modelo** | *enumeração {A1, A3}* | --- |
| **Numero_Serie** | *código (40)* | --- |
| **Impressao_Digital** | *código (64), opcional* | Revisão 70 (documento 284, Q284-2; D-N771): a impressão digital (SHA-256) do certificado, lida **ao carregar**. Identifica o certificado sem guardar a chave. |
| **Cnpj_Titular** | *código (14), opcional* | Revisão 70 (documento 284, Q284-2; D-N771): o CNPJ do titular, **alfanumérico** (D-N751), lido do certificado ao carregar. Tem de ser o da empresa, ou haver procuração vigente; divergência é ocorrência. Revisão 73: quem diz a empresa representada e a procuração é a linha de uso (`Cad_Certificado_Digital_Uso`). |
| **Autoridade_Certificadora** | *texto* | --- |
| **Data_Emissao** | *data* | --- |
| **Data_Validade** | *data* | A validade do próprio certificado. Revisão 70: o aviso antes do vencimento vem dos parâmetros `certificado_aviso_dias` e `certificado_bloquear_vencido`; uma rotina diária marca `vencido` e o assinador recusa o certificado vencido em todo uso. |
| **Local_Guarda** | *enumeração {arquivo_em_cofre, token, cartao, hsm, nuvem}* | --- |
| **ID_Segredo_Arquivo** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 70 (documento 284, Q284-2; D-N771): o arquivo do certificado A1 **cifrado** no cofre (tipo `certificado_pfx`). Vazio no A3 (a chave não sai do dispositivo). **Substitui** `Referencia_Cofre` (texto). |
| **ID_Segredo_Senha** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 70 (documento 284, Q284-2; D-N771): a senha do arquivo (A1) ou o PIN (A3, opcional) **cifrada** no cofre (tipo `senha_certificado`). |
| **ID_Certificado_Substituto** | *referência (Cad_Certificado_Digital, autorreferência, opcional)* | --- |
| **ID_Participante_Responsavel_Guarda** | *referência (Cad_Participante, opcional)* | Quem recebe o aviso de vencimento. |
| **Situacao** | *enumeração {ativo, vencido, revogado, substituido}* | --- |

*Revisão 70 --- campos novos: Impressao_Digital, Cnpj_Titular, ID_Segredo_Arquivo, ID_Segredo_Senha; campos retirados: Referencia_Cofre (substituído por ID_Segredo_Arquivo e ID_Segredo_Senha) e Dias_Aviso_Vencimento (agora parâmetro com vigência); documento 284, Q284-2, D-N771.*

Cad_Certificado_Digital_Uso

Para que o certificado serve **e em nome de quem**; o sistema escolhe o
certificado vigente pelo uso e pela empresa representada (revisão 73).

*Vigência: sim.*

*Único: (ID_Certificado, ID_Uso_Certificado, ID_Empresa_Representada, Papel, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Certificado_Uso** | *identificador* | --- |
| **ID_Certificado** | *referência (Cad_Certificado_Digital)* | --- |
| **ID_Uso_Certificado** | *referência (Cad_Classe_Sistema, domínio = uso_certificado_digital)* | nfe, nfse, sped, esocial, reinf, dctfweb, ecac, integracao_bancaria, assinatura_contrato, outro. |
| **ID_Empresa_Representada** | *referência (Cad_Empresa)* | Revisão 73 (documento 291, Q-MO01-2; D-N789): a empresa **em nome da qual** o certificado transmite ou assina nesta linha. Quando o titular do certificado é a própria empresa, é a empresa do certificado; quando é um procurador (por exemplo, um A1 da Mlegate valendo para vários clientes), é o cliente. |
| **ID_Procuracao** | *referência (Cad_Procuracao), opcional* | Revisão 73 (D-N789): a procuração que autoriza o titular a agir pela empresa representada. **Obrigatória quando o CNPJ do titular do certificado (`Cad_Certificado_Digital.Cnpj_Titular`) não é o da empresa representada.** O assinador **confere** que a procuração está vigente na data, não foi revogada e cobre o uso (no eSocial, o perfil, por `Cad_Procuracao_Perfil_Esocial`). O ERP não consulta a procuração na Receita nem na SEFAZ: quem informa é o usuário. **Revisão 85 (documento 326; D-N893 e D-N894):** o assinador confere só **certificado vigente** e **procuração ativa**; se o **retorno** da autoridade disser que o evento não está habilitado para a procuração (eSocial: erro 411 e MS0154), o módulo **avisa o assinador**, que registra a restrição em `Mov_Assinatura_Restricao_Procuracao` e recusa o próximo pedido até o usuário corrigir a procuração (**AS1**, anexo 22). |
| **Papel** | *enumeração {transmissao, assinatura, transmissao_e_assinatura}* | Revisão 73 (D-N789): o papel do certificado nesta linha. **A transmissão (TLS mútuo) e a assinatura do conteúdo são dois papéis**: o certificado de um procurador pode ser aceito num e não no outro, conforme o parâmetro `certificado_terceiro_aceito` (Fase 0, seção 46). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 73 --- campos novos: ID_Empresa_Representada, ID_Procuracao e Papel; documento 291, Q-MO01-2, D-N789.*

13\. Procurações

Cad_Procuracao

Procuração que a empresa outorga ou recebe.

*Vigência: sim --- a vigência é o prazo da procuração.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Procuracao** | *identificador* | --- |
| **ID_Procuracao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Procuracao_Versao). ID_Procuracao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | --- |
| **ID_Participante_Outorgante** | *referência (Cad_Participante) --- identidade* | --- |
| **ID_Participante_Outorgado** | *referência (Cad_Participante) --- identidade* | --- |
| **Forma** | *enumeração {instrumento_particular, escritura_publica, eletronica_ecac}* | --- |
| **Pode_Substabelecer** | *booleano* | --- |
| **Numero_Registro** | *código (40), opcional* | Cartório ou protocolo do e-CAC. |
| **ID_Documento** | *referência (Cad_Documento, opcional)* | --- |
| **Data_Revogacao** | *data, opcional* | Revogação encerra a vigência. |
| **Restringe_Processos** | *booleano* | Novo na revisão 3 (documento 37). Verdadeiro quando o outorgante restringiu o acesso do outorgado a processos específicos, listados em Cad_Procuracao_Processo; falso dá acesso a todos. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 37): Restringe_Processos.*

*Revisão 68 --- sem campo novo: o que a procuração cobre no eSocial (os perfis 1 a 9) está na entidade filha Cad_Procuracao_Perfil_Esocial (anexo 20, seção 20.2).*

Cad_Procuracao_Poder

O que a procuração autoriza.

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
a fazer o mesmo quando forem implementados. Revisão 68: a assinatura passa a ser um serviço único (anexo 20); o `ID_Certificado` dos módulos continua dizendo qual certificado assinou cada envio, e `Mov_Assinatura` guarda a evidência (perfil, alvo, certificado e resumo do conteúdo). Os avisos de vencimento de
certificado e de procuração e de prazo processual e de prazo LGPD usam o
mecanismo de notificação da Fase 0, que ganha quatro tipos novos.

14\. Como este módulo se conecta com a Fase 0 e outros módulos

  ------------------------------------------- --------------------------------------- ----------------
  **Entidade referenciada**                   **Como este módulo usa**                **Observação**

  **Cad_Participante /                        Partes, advogados, peritos, assistentes *Fase 0*
  Cad_Participante_Classe**                   técnicos, sócios, beneficiários finais, 
                                              titulares de dados, outorgantes e       
                                              outorgados são participantes do         
                                              cadastro único; nenhuma pessoa é        
                                              duplicada neste módulo.                 

  **Cad_Empresa / Cad_Empresa_Socio /         Os atos societários, o capital social e *Fase 0, revisão
  Cad_Empresa_Responsavel**                   a distribuição de lucros são da         45*
                                              empresa; Cad_Empresa_Socio e            
                                              Cad_Empresa_Responsavel continuam na    
                                              Fase 0 e ganharam ID_Ato_Societario (e  
                                              o responsável, ID_Procuracao e o papel  
                                              encarregado_dados).                     

  **Cad_Documento / Cad_Documento_Vinculo /   Peças, laudos, atas, procurações e      *Fase 0, revisão
  Cad_Documento_Classe /                      provas de consentimento são documentos  45*
  Cad_Documento_Retencao (GED)**              do GED. A guarda fica suspensa enquanto 
                                              o processo estiver em andamento         
                                              (Cad_Documento_Retencao.ID_Processo), e 
                                              o marco inicial do prazo vem de         
                                              Cad_Documento_Classe.                   

  **Cad_Classe_Sistema**                      Todas as listas de códigos deste módulo *Fase 0, revisão
                                              (área do processo, papel processual,    45*
                                              tipo de perícia, base legal, direito do 
                                              titular, tipo de equipamento, poder de  
                                              procuração e outras) são domínios.      

  **Mov_Aprovacao_Instancia /                 Validação dos parâmetros provisórios    *Fase 0, seção
  Cad_Regua_Aprovacao**                       (validacao_dado_legal), mudança de      9*
                                              prognóstico acima do limite             
                                              (prognostico_processo) e decisão de     
                                              risco fiscal (decisao_risco_fiscal)     
                                              passam pela mesma régua.                

  **Mov_Lote_Lancamento / Mov_Lancamento**    Provisão de contingência, depósito      *Fase 0, revisão
                                              judicial, distribuição de lucros e JCP  45 (novos
                                              geram lançamento contábil pelo Motor de Origem_Tipo)*
                                              Regras; o Jurídico não conhece plano de 
                                              contas.                                 

  **Cad_Periodo_Fechamento /                  Trava prognóstico, movimento de         *Fase 0, seção
  Cad_Bloco_Fechamento (bloco juridico)**     depósito e deliberação de distribuição  10*
                                              em competência fechada.                 

  **Cad_Dado_Sensivel /                       Laudos médicos, dados de deficiência e  *Fase 0, seção
  Mov_Acesso_Dado_Sensivel /                  dados pessoais do titular são tratados  13*
  Cad_Usuario_Escopo**                        como sensíveis; o escopo do usuário     
                                              restringe o acesso ao contencioso por   
                                              tipo de processo.                       

  **Mov_Titulo / Mov_Titulo_Baixa**           Condenação, acordo, custas, honorários, *Contas a
                                              depósitos, pagamento trabalhista e      Pagar/Receber,
                                              distribuição de lucros viram título a   revisão 12*
                                              pagar (Origem_Tipo processo_judicial,   
                                              processo_trabalhista e                  
                                              distribuicao_lucro).                    

  **Mov_Titulo_Retencao /                     A suspensão de exigibilidade (seção 5)  *Contabilidade &
  Mov_Apuracao_Irpj_Csll /                    alcança a retenção e a apuração de IRPJ Fiscal, revisão
  Mov_Apuracao_Decisao_Risco**                e CSLL; a retenção sobre lucros         17*
                                              distribuídos é uma Mov_Titulo_Retencao. 

  **Mov_Rh_Processo_Trabalhista /             O processo trabalhista (S-2500 e        *Folha & RH,
  Cad_Rh_Estabelecimento_Esocial /            S-2501) desdobra Cad_Processo por       revisão 16*
  Cad_Rh_Lotacao_Tributaria /                 trabalhador (um processo tem vários     
  Mov_Esocial_Evento**                        trabalhadores); a suspensão do RAT e da 
                                              lotação usa Mov_Processo_Suspensao; o   
                                              envio dos eventos registra o            
                                              certificado.                            

  **Cad_Gestao_Contrato**                     Garantias, penalidades, forma de        *Gestão de
                                              assinatura e foro do contrato ficam em  Contratos,
                                              Gestão de Contratos; o contrato pode    revisão 7*
                                              estar em litígio (Cad_Processo).        

  **Cad_Participante_Email_Tipo_Notificacao / Quatro tipos novos de aviso: vencimento *Fase 0, revisão
  tipo_notificacao_sistema**                  de certificado, vencimento de           45*
                                              procuração, prazo processual e prazo    
                                              LGPD.                                   
  ------------------------------------------- --------------------------------------- ----------------

15\. Notas para a sua revisão

-   Cad_Processo é um cadastro mestre com identidade e versão (D-1): a
    identidade é ID_Empresa, Formato_Numero e Numero_Processo (código de
    30 posições, para caber o padrão CNJ de 20 dígitos e os números
    administrativos). A movimentação do processo entre varas e
    instâncias não altera a identidade: fica em Mov_Processo_Juizo, e
    cada evento do eSocial aponta para o juízo em que a decisão foi
    proferida.

-   A provisão nasce da decisão da empresa (Tratamento_Contabil), e não
    do prognóstico isolado: o sistema sugere pelo CPC 25 (provável:
    provisão; possível: divulgação; remoto: nada) e registra o que a
    empresa decidiu, com justificativa quando diverge da sugestão.

-   A LC 224/2025 (acréscimo do IRPJ e da CSLL): o sistema sempre
    calcula com a majoração; a empresa decide, com aprovação, se recolhe
    ou assume o risco, se deposita em juízo e se lança provisão. O
    resultado das ADIs 7936 e 7982 e a divergência entre os tribunais
    regionais NÃO foram confirmados; a estrutura não depende do
    resultado.

-   Distribuição de lucros e JCP: a base da retenção (total pago no mês
    ou só o excedente), o critério de acúmulo por fonte pagadora, a
    alíquota do JCP, o código do DARF e o ano limite do pagamento da
    transição são parâmetros PROVISÓRIOS, sujeitos à validação de RH e
    contador; o texto da Lei 15.270/2025 foi lido por resumo, e a
    leitura de que a retenção incide sobre o total pago no mês precisa
    de confirmação.

-   Indicativos de suspensão: o desenho usa um só domínio
    (codigo_suspensao_esocial) para o eSocial e a Reinf. Não foi
    confirmado que as duas listas são idênticas; se divergirem, o
    domínio é separado.

-   Perícia: o rito segue os arts. 464 a 480 do CPC; a fase atual é
    sempre a última do histórico de fases; o laudo entregue gera o aviso
    de reavaliação do prognóstico. O laudo médico ou de insalubridade é
    dado sensível.

-   Equipamentos: dano com responsabilidade do colaborador não gera
    desconto automático em folha; o desconto exige previsão acordada ou
    dolo (CLT, art. 462, §1º) e confirmação do jurídico. Regra de
    monitoramento aponta para o tratamento LGPD correspondente.

-   Prazos de guarda sugeridos para carga inicial (documento fiscal e
    contábil, prontuário ocupacional, contrato, peças de processo) são
    propostas a confirmar pelo jurídico; só o prazo do CTN e o da NR-7
    vêm de norma citada.

-   Certificados e procurações: a chave privada e a senha nunca entram
    no banco do ERP; o cadastro guarda só a referência ao cofre.

-   Leiautes S-2500 e S-2501 (Folha & RH): conferidos na consolidação
    contra o XSD oficial do S-1.3.00, e o grupo foi refeito a partir
    deles (ver Folha & RH, seção 10). Continua por conferir a quantidade
    de códigos de cada tabela oficial do eSocial.

-   Revisão 1 (primeira entrega): 35 entidades neste documento. O Bloco
    3 completo acrescenta 58 entidades novas ao dicionário, distribuídas
    entre este documento e os demais módulos (ver o desenho e o
    histórico do bloco nos documentos 20 e 22 do Projeto).

16\. Próximo Passo

*Revisão 1 --- primeira entrega do módulo Jurídico, consolidada junto
com o Bloco 3 (Fase 0 revisão 45). Próximos passos combinados com
Alberto: conferir os pontos marcados como não confirmados nas Notas
(parâmetros de distribuição de lucros e de LGPD, prazos de guarda,
quantidade de códigos das tabelas do eSocial) e definir com o jurídico
da Mlegate a carga inicial das tabelas oficiais do CNJ. Depois deste
bloco, o dicionário passa para a fase de revisão de qualidade final
(auditoria de consistência entre os módulos).*

*Revisão 2 --- Bloco 4 consolidado junto com a Fase 0 (revisão 46),
Contabilidade & Fiscal (revisão 18) e Folha & RH (revisão 17).*



17\. Anexo --- Entidades e domínios da revisão 3 (documentos 33 a 46)

Revisão 3 do dicionário: este anexo reúne 2 entidades novas de Jurídico, vindas dos documentos de desenho 33 a 46, que Alberto aprovou e mandou consolidar em 12/10/2026. As alterações em entidades que já existiam aparecem nas próprias tabelas (campos marcados "Novo na revisão 3" ou "Alterado na revisão 3"). As regras legais citadas (alíquotas, prazos, versões de leiaute, códigos oficiais) são parâmetros com vigência, nunca valores fixos no código.

17.1. Manuais oficiais: EFD-ICMS/IPI, PGDAS-D, DOI, CNO, LCDPR, DEAP e Mafon (documento 37)

Mov_Processo_Juntada

Solicitação de juntada de documento a um processo digital do e-CAC (e-Processo): consulta, rascunho e conclusão, ligada à ciência respondida e ao documento no GED. Resposta a intimação por juntada.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Processo_Juntada** | *identificador* | --- |
| **ID_Processo** | *referência (Cad_Processo)* | Processo digital que recebe o documento. |
| **ID_Andamento_Ciencia** | *referência (Mov_Processo_Andamento, opcional)* | Ciência ou intimação respondida pela juntada. |
| **Numero_Solicitacao** | *código (até 20), opcional* | Número da solicitação de juntada, devolvido na conclusão. |
| **Descricao** | *texto* | Descrição do documento juntado. |
| **Situacao** | *enumeração {rascunho, concluida}* | Etapa da solicitação. |
| **Data_Hora_Solicitacao** | *data/hora* | Quando o rascunho foi aberto. |
| **Data_Hora_Conclusao** | *data/hora, opcional* | Quando a solicitação foi concluída. |
| **ID_Documento** | *referência (Cad_Documento, opcional)* | Documento juntado, guardado no GED. |

Cad_Procuracao_Processo

Restrição de procuração por processo: o outorgante limita o acesso do outorgado a processos digitais específicos; sem restrição o outorgado vê todos, e processo novo precisa ser incluído.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Procuracao_Processo** | *identificador* | --- |
| **ID_Procuracao** | *referência (Cad_Procuracao)* | Procuração restrita. |
| **ID_Processo** | *referência (Cad_Processo)* | Processo a que o outorgado tem acesso. |
| **Data_Inclusao** | *data* | Quando o processo entrou na restrição. |
| **Observacao** | *texto, opcional* | Observação. |



18\. Anexo --- Entidades e domínios da revisão 4 (documento 51)

Revisão 4 do dicionário: este anexo reúne 3 entidades novas, vindas das decisões D-N118 a D-N124 do documento 51 (LC 224/2025, Mafon 2024 e 2025), que Alberto aprovou e mandou consolidar em 12/10/2026. As alterações em entidades que já existiam aparecem nas próprias tabelas (campos marcados "Novo na revisão 4"). As regras legais citadas (alíquotas, limites, prazos, listas oficiais) são parâmetros com vigência, nunca valores fixos no código; a carga inicial é provisória até o texto oficial.

18.1. Cálculo do limite dos juros sobre capital próprio (documento 51, D-N123)

Cad_Conta_Contabil_Papel_Jcp

Diz que contas do patrimônio líquido compõem a base de cálculo do limite dos juros sobre capital próprio (documento 51, D-N123; Mafon 2025, código 5706, nota 4, p. 58): capital social integralizado, reservas de capital dos arts. 13, § 2º, e 14, parágrafo único, da Lei 6.404, reservas de lucros (exceto a de incentivo fiscal do art. 195-A), ações em tesouraria, e lucros ou prejuízos acumulados.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Papel_Jcp** | *identificador* | --- |
| **ID_Conta_Papel_Jcp_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Conta_Contabil_Papel_Jcp_Versao). ID_Conta_Papel_Jcp é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Conta** | *referência (Cad_Conta_Contabil) --- identidade* | Conta analítica de natureza patrimônio líquido. |
| **Categoria_Base_Jcp** | *enumeração {capital_social_integralizado, reserva_capital_art_13_14, reserva_lucros, acoes_tesouraria, lucros_prejuizos_acumulados, fora_da_base}* | fora_da_base marca a reserva de incentivo fiscal e qualquer conta que a lei exclui. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Jcp_Calculo

Cálculo do limite dos juros sobre capital próprio de uma empresa em um período (documento 51, D-N123): base do patrimônio líquido, limite pela TJLP e a condição de lucros de duas vezes os juros (Mafon 2025, códigos 5706 e 9453). Os JCP deliberados do período (Mov_Distribuicao_Lucro do tipo jcp) apontam para este cálculo.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Jcp_Calculo** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A pessoa jurídica. |
| **Data_Inicio_Periodo** | *data* | Início do período a que o limite se refere. |
| **Data_Fim_Periodo** | *data* | Fim do período a que o limite se refere. |
| **Data_Saldo_Base** | *data* | A data dos saldos das contas. O Mafon não diz se é o início ou o fim do período; confirmar na IN RFB 1.700, art. 75. |
| **Base_Patrimonio_Liquido** | *número* | Soma dos saldos das contas de Cad_Conta_Contabil_Papel_Jcp (credor positivo; ações em tesouraria e prejuízos reduzem). |
| **Limite_Pela_Tjlp** | *número* | Soma dos limites parciais de Mov_Jcp_Calculo_Tjlp. |
| **Lucro_Antes_Jcp** | *número* | Lucros do período antes da dedução dos juros. |
| **Lucros_Acumulados_E_Reservas** | *número* | Lucros acumulados e reservas de lucros. |
| **Valor_Deliberado_Periodo** | *número* | Soma dos JCP deliberados no período (Mov_Distribuicao_Lucro do tipo jcp). |
| **Condicao_Dobro_Atendida** | *booleano* | Verdadeiro quando Lucro_Antes_Jcp ou Lucros_Acumulados_E_Reservas é igual ou maior que duas vezes o valor deliberado. Quando falso, a deliberação do JCP emite alerta com justificativa, e não bloqueio. |
| **Excedente_Ao_Limite** | *número* | O que o valor deliberado passa de Limite_Pela_Tjlp. |
| **Situacao** | *enumeração {calculado, confirmado}* | Confirmado depois da revisão do contador. |

Mov_Jcp_Calculo_Tjlp

Faixas de TJLP dentro do período do cálculo, para o "pro rata dia" do limite dos juros sobre capital próprio (documento 51, D-N123). A série TJLP vive em Cad_Serie_Cotacao (tipo indice_financeiro, fonte banco_central) e os valores trimestrais em Mov_Serie_Cotacao_Valor; os valores não estão no Projeto.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Jcp_Calculo_Tjlp** | *identificador* | --- |
| **ID_Jcp_Calculo** | *referência (Mov_Jcp_Calculo)* | O cálculo. |
| **ID_Valor_Tjlp** | *referência (Mov_Serie_Cotacao_Valor)* | O valor da TJLP usado na faixa. |
| **Data_Inicio** | *data* | Início da faixa em que a taxa valeu. |
| **Data_Fim** | *data* | Fim da faixa em que a taxa valeu. |
| **Dias** | *número* | Dias da faixa. |
| **Dias_Base_Ano** | *número* | O divisor do ano. O Mafon não diz se é 360 ou 365; confirmar na IN RFB 1.700. |
| **Limite_Parcial** | *número* | Base vezes a taxa anual vezes Dias dividido por Dias_Base_Ano. |



19\. Anexo --- Entidades novas da revisão 36 (consulta tributária e uniformização)

Revisão 36 do dicionário (consolidação de 10/11/2026): 2 entidades novas neste módulo (documento 159, D-N525: Q159-3).

19.1. Consulta tributária e uniformização (Q159-3; documento 159, seções 4.3 e 4.4)

Mov_Processo_Consulta_Tributaria

Revisão 36 (documento 159, seção 4.3; D-N524 e D-N525: Q159-2, Q159-3 e Q159-5): A consulta sobre a legislação do IBS e da CBS que a empresa formula (LC 214, arts. 323-A a 323-F, incluídos pela LC 227), 1:1 com o `Cad_Processo` (Tipo_Processo = administrativo, área tributária). O processo guarda número, partes, andamento e prazos; esta extensão guarda o que é próprio da consulta e que decide os efeitos do art. 323-C (nenhum procedimento fiscal sobre a espécie consultada e pagamento sem penalidade em 15 dias) e do art. 323-D (consulta que não produz efeito). A consulta não suspende o prazo de recolhimento (art. 323-D); por isso a estrutura não tem campo de suspensão.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consulta** | *identificador* | --- |
| **ID_Processo** | *referência (Cad_Processo)* | 1:1. O processo administrativo a que a consulta pertence (relação 1:1). |
| **Tributos_Consultados** | *enumeração {cbs, ibs, ibs_e_cbs}* | O art. 323-B prevê a resposta conjunta da RFB e do CGIBS quando há matéria comum. |
| **Orgao_Competente** | *enumeração {rfb, cgibs, conjunto}* | Quem emite a solução (art. 323-B). |
| **Materia_De_Direito** | *texto* | A matéria de direito objeto da dúvida (art. 323-A, § 1º, II). Cada consulta trata de uma só matéria, salvo questões conexas (§ 2º). |
| **Descricao_Do_Fato** | *texto* | O fato determinado, completa e exatamente descrito (art. 323-A, caput). A descrição incompleta tira o efeito da consulta (art. 323-D, II). |
| **Data_Fato_Gerador** | *data, opcional* | Se o fato gerador já ocorreu (art. 323-A, § 1º, III). |
| **Declarou_Procedimento_Fiscal** | *booleano* | A declaração de existência ou não de procedimento fiscal contra o consulente (art. 323-A, § 1º, IV). Consulta feita depois de iniciado o procedimento não produz efeito (art. 323-D, VI). |
| **Data_Protocolo** | *data* | A data do protocolo. Os efeitos do art. 323-C exigem protocolo até o vencimento da obrigação a que a consulta se refere. |
| **Data_Vencimento_Obrigacao** | *data, opcional* | O vencimento da obrigação a que a consulta se refere; com a data do protocolo, o ERP avisa se os efeitos do art. 323-C estão em risco. Aviso, não bloqueio. |
| **Situacao** | *enumeração {protocolada, em_harmonizacao, respondida, ineficaz, revogada}* | em_harmonizacao: a minuta foi ao Comitê de Harmonização e a consulta fica suspensa até a resolução (art. 323-B, § 2º). ineficaz: o motivo vai no campo abaixo. A solução é definitiva e não admite recurso (art. 323-F). |
| **Data_Ciencia_Resposta** | *data, opcional* | A ciência da solução. Dela contam os 15 dias de pagamento sem penalidade (art. 323-C, parágrafo único, I; prazo em Cad_Parametro_Legal_Ibs_Cbs). |
| **Aceitacao_Tacita** | *booleano, opcional* | Verdadeiro quando a solução saiu em conjunto por aceitação tácita de um dos órgãos, passados 30 dias sem manifestação (art. 323-B, § 3º). |
| **ID_Motivo_Ineficacia** | *referência (Cad_Classe_Sistema, domínio = motivo_ineficacia_consulta), opcional* | Só quando Situacao = ineficaz: dados inexatos, fato não descrito exata e completamente, protelatória, exigência formal não suprida, inconstitucionalidade ou negativa de aplicação, formulada após o início de procedimento fiscal (art. 323-D, parágrafo único, I a VI). Domínio novo, seis valores. |
| **Data_Pagamento_Conforme_Resposta** | *data, opcional* | Quando o tributo devido segundo a resposta foi pago. O ERP compara com o prazo de 15 dias e avisa; a perda da isenção de penalidade é conclusão do contador. |
| **Observacao** | *texto, opcional* | --- |

Mov_Processo_Uniformizacao

Revisão 36 (documento 159, seção 4.4; D-N524 e D-N525: Q159-2, Q159-3 e Q159-5): O recurso especial e os incidentes de uniformização da jurisprudência administrativa comum ao IBS e à CBS (LC 214, arts. 323-G a 323-M, incluídos pela LC 227), ligados ao `Cad_Processo` em que a decisão foi proferida. A Câmara Nacional de Integração do Contencioso, o CGIBS e o Carf são órgãos públicos e ficam fora (D-N68); a empresa registra só o que ela, ou a Fazenda contra ela, propõe. O efeito sobre a exigibilidade é regra de Tipo, e não campo: o recurso especial suspende a exigibilidade (art. 323-G, § 4º); o incidente de matéria repetitiva não suspende (art. 323-J, parágrafo único); o incidente contra a decisão que deixou de aplicar provimento vinculante suspende (art. 323-L, parágrafo único).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Uniformizacao** | *identificador* | --- |
| **ID_Processo** | *referência (Cad_Processo)* | O processo cuja decisão se ataca ou cujo julgamento gera o incidente. |
| **Tipo** | *enumeração {recurso_especial, incidente_materia_repetitiva, incidente_provimento_vinculante}* | Decide o efeito sobre a exigibilidade do crédito (descrição da entidade). O ERP avisa que a exigibilidade está suspensa; a suspensão é regra do Tipo e não se grava em Mov_Processo_Suspensao (Q159-E1). |
| **Quem_Propos** | *enumeração {fazenda_publica, sujeito_passivo, presidente_de_orgao}* | Arts. 323-G, § 3º, 323-J e 323-L. O sujeito passivo só propõe o recurso especial e o incidente contra a decisão que deixou de aplicar provimento vinculante. |
| **Data_Interposicao** | *data* | --- |
| **Data_Ciencia_Decisao_Recorrida** | *data, opcional* | Do recurso especial: o prazo é de 10 dias úteis (art. 323-G; Cad_Parametro_Legal_Ibs_Cbs). O ERP avisa o prazo; não bloqueia. |
| **Numero_Decisao_Paradigma** | *texto, opcional* | A decisão paradigma, cuja ementa a petição deve transcrever (art. 323-G, § 2º). |
| **Situacao** | *enumeração {interposto, admitido, julgado, nao_conhecido}* | --- |
| **Data_Julgamento** | *data, opcional* | --- |
| **Numero_Sumula** | *texto, opcional* | A súmula de caráter vinculante publicada no DOU, quando o incidente de matéria repetitiva fixa tese (art. 323-H, § 1º). |
| **Observacao** | *texto, opcional* | --- |

**Regras de texto da revisão 36 (sem campo)**

| **Regra** | **Conteúdo** |
|---|---|
| Consulta e uniformização (Q159-3) | Ligadas ao Cad_Processo (processo administrativo, área tributária); o ERP avisa os 15 dias de pagamento sem penalidade e a exigibilidade suspensa; a conclusão é do contador. O lado dos órgãos públicos fica fora (D-N68) |


20\. Anexo --- Documentos 276 e 277: serviço de assinatura único e procuração do eSocial (entidades novas da revisão 68)

Revisão 68 do dicionário (consolidação de 04/12/2026, «consolidar» de Alberto): 4 entidades novas neste módulo (D-N754 e D-N756 a D-N761). **Um componente só assina, o assinador (D-N754).** Nenhum módulo (documentos fiscais, eSocial, Reinf, SPED, DES-IF, bancos) assina por conta própria: todos pedem *“assine este conteúdo, para este alvo, com a empresa tal, na data tal”*. O assinador (1) escolhe o certificado vigente por empresa e uso (`Cad_Certificado_Digital_Uso`), (2) escolhe o perfil de assinatura vigente para o alvo, (3) busca a chave no cofre, nunca no banco, (4) assina e (5) grava a evidência. **Os campos `ID_Certificado` que já existem nos módulos ficam.** CNPJ alfanumérico (D-N751): nenhum campo novo guarda CNPJ.

20.1. Perfil de assinatura, alvo e evidência (documentos 276 e 277)

Cad_Assinatura_Perfil

Revisão 68 (documento 276, seção 6.2; documento 277, seção 4.1; D-N754): **como assinar.** Um perfil descreve o formato, os algoritmos, a canonicalização, as transformações e a posição da assinatura de um tipo de conteúdo. **Os códigos de formato, digest, algoritmo e canonicalização ficam em domínios de `Cad_Classe_Sistema` com vigência por valor**: se o SHA-1 deixar de valer e o SHA-256 passar a ser o único, a estrutura não muda. **Sem perfil vigente para o alvo na data, o assinador recusa e avisa; nunca assina com padrão escondido.**

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Assinatura_Perfil** | *identificador* | --- |
| **ID_Assinatura_Perfil_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Assinatura_Perfil_Versao). ID_Assinatura_Perfil é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo_Perfil** | *código (até 40) --- identidade* | Ex.: ESOCIAL_XMLDSIG, ESOCIAL_MTLS. |
| **ID_Formato** | *referência (Cad_Classe_Sistema, domínio = formato_assinatura)* | xml_enveloped, cms_p7s_anexado, cms_p7s_destacado ou mtls_transporte. |
| **ID_Algoritmo_Digest** | *referência (Cad_Classe_Sistema, domínio = algoritmo_digest_assinatura), opcional* | O resumo do conteúdo. Vazio no `mtls_transporte`, que não assina conteúdo. |
| **ID_Algoritmo_Assinatura** | *referência (Cad_Classe_Sistema, domínio = algoritmo_assinatura), opcional* | O algoritmo da assinatura. Vazio no `mtls_transporte`. |
| **ID_Canonicalizacao** | *referência (Cad_Classe_Sistema, domínio = canonicalizacao_assinatura), opcional* | A canonicalização do XML. Vazio fora do XML assinado. |
| **Transformacoes** | *texto, opcional* | **Lista ordenada** das transformações do `Reference` (identificadores W3C separados por vírgula, na ordem em que se aplicam). No eSocial: `enveloped-signature` e depois a canonicalização C14N 1.0; `Reference URI=""`. Campo novo desta revisão (documento 277, seção 4.1): o desenho só tinha a canonicalização. |
| **Elemento_Assinado** | *texto, opcional* | A tag cuja identificação é referenciada (o evento, o lote ou o documento). No eSocial, o elemento raiz do evento (`Reference URI=""`). |
| **Posicao_Assinatura** | *texto, opcional* | Onde a assinatura entra. No eSocial: dentro do elemento raiz do evento, com o namespace da assinatura declarado nela mesma. |
| **Inclui_Cadeia_Certificado** | *booleano* | Falso: só o certificado do assinante vai em `KeyInfo/X509Data/X509Certificate` (eSocial). Verdadeiro: a cadeia inteira. |
| **Fonte_Norma** | *texto* | Norma, manual e seção que sustentam o perfil. Obrigatório. |
| **Situacao_Dado** | *enumeração {validado, provisorio}* | Como no resto do dicionário. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 68 --- entidade nova: Cad_Assinatura_Perfil.*

Cad_Assinatura_Perfil_Alvo

Revisão 68 (documento 276, seção 6.2; D-N754): **qual perfil vale para qual alvo.** Se o algoritmo do eSocial mudar, entra **linha nova** com a vigência nova; a linha antiga fecha.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Assinatura_Perfil_Alvo** | *identificador* | --- |
| **ID_Assinatura_Perfil_Alvo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Assinatura_Perfil_Alvo_Versao). ID_Assinatura_Perfil_Alvo é a identidade; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Alvo_Assinatura** | *referência (Cad_Classe_Sistema, domínio = alvo_assinatura) --- identidade* | O que é assinado: um dos 17 alvos do domínio (seção 20.3). |
| **ID_Assinatura_Perfil** | *referência (Cad_Assinatura_Perfil)* | O perfil que vale para o alvo na vigência. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 68 --- entidade nova: Cad_Assinatura_Perfil_Alvo.*

Mov_Assinatura

Revisão 68 (documento 276, seção 6.2; documento 277, seção 4.3; D-N754): **a evidência de cada assinatura.** Serve de prova de qual perfil e qual certificado assinaram cada envio e de auditoria quando uma regra mudar. **Imutável.** Guarda só o **resumo (hash)** do conteúdo, nunca o conteúdo nem a chave; a chave privada e a senha ficam no cofre.

*Vigência: não (imutável).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Assinatura** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa em nome de quem se assinou. |
| **ID_Certificado** | *referência (Cad_Certificado_Digital)* | O certificado que assinou (o do declarante ou o do procurador, dentro do cofre dele). |
| **ID_Assinatura_Perfil** | *referência (Cad_Assinatura_Perfil)* | O perfil aplicado (a versão vigente na data). |
| **ID_Alvo_Assinatura** | *referência (Cad_Classe_Sistema, domínio = alvo_assinatura)* | O alvo assinado. |
| **Hash_Conteudo_Assinado** | *código (até 64)* | SHA-256 do conteúdo assinado, em hexadecimal. |
| **Data_Hora** | *data e hora* | Quando assinou. |
| **Resultado** | *texto* | `assinado` ou o código de recusa. Quando o eSocial devolve erro de assinatura (404, 405, 411, MS0142 etc.), o código volta aqui; a resposta do eSocial continua mandando. |
| **Mensagem** | *texto, opcional* | Detalhe da recusa ou da ocorrência. |

*Revisão 68 --- entidade nova: Mov_Assinatura.*

**Regras do assinador (documento 276, seção 6.2; documento 277, seção 4.3).** (1) Sem perfil vigente para o alvo na data, o assinador **recusa e avisa**. (2) O assinador **não decide o conteúdo, só assina**; a validação do conteúdo continua no módulo (esquema e regras). (3) A chave privada e a senha ficam **cifradas** no cofre (`Cad_Cofre_Segredo`, revisão 70): o assinador as decifra **só em memória**, e cada uso gera o evento `usar_segredo` sem o valor. (4) **Certificado A3** (token ou cartão) não deixa a chave sair do dispositivo: assinar exige agente local ou HSM; o desenho do agente fica para quando houver um caso real (Q-MO01-1, D-N789: o **A1 é o padrão** de tudo o que roda sozinho; com só A3, a transmissão usa um A1 de procurador ou da empresa e o agente local fica só para a assinatura). (5) O provedor de assinatura e autorização do CT-e (PAA) continua só guardado (`Cnpj_Provedor_Paa`); o ERP não o implementa. (6) A assinatura de contrato (`Forma_Assinatura`) **não passa por aqui**. (7) **Pré-validação do eSocial (ocorrência, não bloqueio):** certificado vigente, não revogado, série A, ICP-Brasil; CNPJ base do e-CNPJ igual ao do declarante **ou** procuração vigente com o perfil do grupo do evento; uso para assinatura habilitado no certificado. (8) **O ERP nunca guarda a chave de certificado de terceiro** (MOS 8.2.1.1.2): só a do próprio declarante, ou o certificado do procurador dentro do cofre dele. (9) **Revisão 70 (D-N771): certificado vencido, revogado ou substituído é recusado em todo uso** (parâmetro `certificado_bloquear_vencido`), não só no eSocial. (10) **Revisão 73 (D-N789): certificado de procurador.** Quando o `Cnpj_Titular` do certificado não é o da empresa representada da linha de uso, o assinador exige `ID_Procuracao` **vigente na data, não revogada e que cubra o uso**, e consulta o parâmetro `certificado_terceiro_aceito` do uso: se o papel pedido (transmissão ou assinatura) não é aceito para certificado de terceiro, **recusa e registra a ocorrência** em `Mov_Assinatura.Resultado`; sem linha vigente do parâmetro, a validação falha com ocorrência (D-N752). A assinatura da NF-e com certificado de procurador **não está confirmada** (a carga a trata como não aceita até a conferência no MOC). (11) **Revisão 85 (documento 326; D-N893 e D-N894: Q326-4 e Q326-5): a conferência do perfil da procuração (item 7) é do que o usuário informou; quem manda é o retorno da autoridade.** O assinador **não trata retorno**: cada módulo trata o seu (mensagens e tratamento diferentes) e, quando o evento não está habilitado para a procuração, **avisa o assinador**, que registra a restrição (`Mov_Assinatura_Restricao_Procuracao`) e **recusa antes de assinar** o próximo pedido para a mesma procuração e o mesmo perfil ou alvo, com o motivo e a data do aviso. A restrição passa a `resolvida` **quando o usuário altera a procuração** (os perfis ou a troca da procuração), e o envio recomeça (**AS1**, anexo 22).

20.2. Procuração do eSocial por perfil (documento 277, seção 4.3)

Cad_Procuracao_Perfil_Esocial

Revisão 68 (documento 277, seção 4.3, item 4; D-N756 e D-N761): **o que a procuração cobre no eSocial.** A procuração (`Cad_Procuracao`, `Forma` = `eletronica_ecac`) liga o outorgante e o outorgado; esta entidade filha diz **quais dos perfis 1 a 9** ela concede. **Só vale procuração outorgada na Receita**; o ERP **não consulta a procuração na RFB**: quem informa é o usuário, e o eSocial decide (erro 411). A conferência do assinador: o titular do certificado que vai assinar é o declarante ou o outorgado de uma procuração vigente, `eletronica_ecac`, com o perfil do grupo do evento. **Sem vigência própria: vale a da procuração.**

*Vigência: não (vale a da procuração).*

*Único: (ID_Procuracao, ID_Perfil_Procuracao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Procuracao_Perfil_Esocial** | *identificador* | --- |
| **ID_Procuracao** | *referência (Cad_Procuracao)* | A procuração (a identidade, vale para todas as versões). |
| **ID_Perfil_Procuracao** | *referência (Cad_Classe_Sistema, domínio = perfil_procuracao_esocial)* | O perfil concedido (1 a 9). Único por (ID_Procuracao, ID_Perfil_Procuracao). |

*Revisão 68 --- entidade nova: Cad_Procuracao_Perfil_Esocial.*

20.3. Domínios novos de `Cad_Classe_Sistema` (Carga68)

**Domínio `formato_assinatura`.** Como o conteúdo é assinado. Aberto; vigência por valor.

| **Codigo** | **Descrição** | **Situação** |
|---|---|---|
| xml_enveloped | XML Digital Signature, assinatura dentro do XML (enveloped). | validado |
| cms_p7s_anexado | CMS (PKCS#7) com o conteúdo anexado. | provisorio |
| cms_p7s_destacado | CMS (PKCS#7) com a assinatura destacada do conteúdo. | provisorio |
| mtls_transporte | Autenticação mútua no transporte (TLS); não assina o conteúdo. | validado |

**Domínio `algoritmo_digest_assinatura`.** O resumo do conteúdo. O SHA-1 pode deixar de valer sem mudar a estrutura.

| **Codigo** | **Identificador (URI)** | **Situação** |
|---|---|---|
| sha256 | http://www.w3.org/2001/04/xmlenc#sha256 | validado |
| sha1 | http://www.w3.org/2000/09/xmldsig#sha1 | provisorio (conferir no manual de cada documento fiscal) |

**Domínio `algoritmo_assinatura`.** O algoritmo da assinatura.

| **Codigo** | **Identificador (URI)** | **Situação** |
|---|---|---|
| rsa_sha256 | http://www.w3.org/2001/04/xmldsig-more#rsa-sha256 | validado |
| rsa_sha1 | http://www.w3.org/2000/09/xmldsig#rsa-sha1 | provisorio (conferir no manual de cada documento fiscal) |

**Domínio `canonicalizacao_assinatura`.** A canonicalização do XML antes do resumo.

| **Codigo** | **Identificador (URI)** | **Situação** |
|---|---|---|
| c14n_1_0 | http://www.w3.org/TR/2001/REC-xml-c14n-20010315 | validado |

**Domínio `alvo_assinatura`.** O que o assinador assina. Só `esocial_evento`, `esocial_lote` e `mtls_webservice` foram fechados; os demais são os nomes do desenho e **entram provisórios**: o perfil de cada um será carregado quando o manual do respectivo documento for conferido.

| **Codigo** | **Situação** |
|---|---|
| nfe | provisorio |
| nfce | provisorio |
| cte | provisorio |
| mdfe | provisorio |
| nfse_nacional | provisorio |
| nfcom | provisorio |
| dere | provisorio |
| evento_dfe | provisorio |
| esocial_evento | validado |
| esocial_lote | validado |
| reinf_evento | provisorio |
| reinf_lote | provisorio |
| sped_arquivo | provisorio |
| desif_arquivo | provisorio |
| lcdpr_arquivo | provisorio |
| mtls_webservice | validado |
| mtls_banco | provisorio |

**Domínio `perfil_procuracao_esocial`.** Os perfis de procuração do eSocial, por grupo de eventos (MOS 8.2.1). Cada perfil dá inclusão, alteração e exclusão (o S-3000 confere o perfil do evento que exclui). **Vigência por valor.** O Manual do Desenvolvedor lista os mesmos grupos com “Grupo WEB” no 7 e sem o 6 e o 7 de download: vale o MOS (mais novo), e a diferença fica `provisorio` nos perfis 6 e 7.

| **Codigo** | **Descrição (grupo de eventos)** | **Situação** |
|---|---|---|
| 1 | Preliminar (S-2190) | validado |
| 2 | Rotinas: tabelas (S-1010, S-1020, S-1070), folha (S-1200 a S-1270), admissão e alterações (S-2190 a S-2306) etc. | validado |
| 3 | SST | validado |
| 4 | Desligamento (S-2299, S-2399) | validado |
| 5 | Especial (S-1000, S-1005, S-1298, S-1299) | validado |
| 6 | Acesso Web | provisorio |
| 7 | Download (o download pela web exige o 7 e o 6) | provisorio |
| 8 | Processo trabalhista (S-2500, S-2501, S-2555, S-3500) | validado |
| 9 | Exame toxicológico (S-2221) | validado |

20.4. Carga inicial dos perfis (Carga68)

**Só o que o Manual de Orientação do Desenvolvedor v1.16 (seções 6.6 a 6.8 e 9.10) fecha.** Início da vigência em 14/02/2017 (versão 1.2 do manual, que trocou SHA-1 por SHA-256). Os outros alvos **não têm perfil carregado**: sem perfil vigente o assinador recusa (regra 1), e é o que o desenho quer até a conferência.

| **Perfil** | **Formato** | **Digest** | **Algoritmo** | **Canonicalização** | **Transformações** | **Cadeia** | **Alvos** | **Situação** |
|---|---|---|---|---|---|---|---|---|
| ESOCIAL_XMLDSIG | xml_enveloped | sha256 | rsa_sha256 | c14n_1_0 | enveloped-signature, c14n_1_0 (nessa ordem); Reference URI="" | só o certificado do assinante (falso) | esocial_evento, esocial_lote (e as mensagens de consulta e download) | validado |
| ESOCIAL_MTLS | mtls_transporte | --- | --- | --- | --- | --- | mtls_webservice | validado (TLS 1.2 com autenticação mútua; as cifras e os endereços são parâmetros: esocial_tls_cifras e esocial_ws_endereco) |

Certificado aceito pelo eSocial: ICP-Brasil, **série A** (não aceita série S), A1 ou A3, X.509 v3, e-CPF ou e-CNPJ, chave de 2048 bits. Isto é conferência do assinador, não campo do perfil.

*Revisão 68 --- carga: 6 domínios novos (Cad_Classe_Sistema: 5 de assinatura e perfil_procuracao_esocial), 1 perfil de assinatura do eSocial por XML e 1 de transporte, com 3 linhas de alvo.*

21\. Anexo --- Documentos 317 e 318: consentimento e palavra de saída nos motores de mensagem (revisão 81)

Revisão 81 do dicionário (consolidação de 11/12/2026, depois das D-N878 a D-N880). **Nenhuma entidade e nenhum campo novo.** O motor de WhatsApp (arquivo 01, seção 45) **deixou de conferir consentimento e de reconhecer a palavra de saída**, e o motor de e-mail (anexo 52) **nasce sem conferir**: o consentimento e a saída da lista são **regras do emissor e deste módulo**.

21.1. Regras

| **Nº** | **Emissor** | **Regra** |
|---|---|---|
| **FE3** | Qualquer emissor | Quando a base do envio é **consentimento**, **confere** o `Mov_Lgpd_Consentimento` vigente **antes** de pedir o envio, e passa o `ID_Consentimento` |
| **FE6** | Módulo de privacidade (Fase 8) | **Reconhece a palavra de saída** nas mensagens recebidas, revoga o consentimento e pede a confirmação ao motor (documento 318, MS2) |

**Vai ao jurídico (a responder):** a **base legal de cada caso** de e-mail (`Base_Envio`: pedido do titular, obrigação legal, execução do contrato, consentimento) e o limite entre «pedido do titular» e aviso comercial; a **linha de tratamento** do e-mail em `Cad_Lgpd_Tratamento` (carga); e o parâmetro `email_retencao_texto_dias` (dono Jurídico, valor inicial 90). **Risco que o desenho assume:** sem trava no motor, **se o emissor errar, a mensagem sai** (documento 318, seção 8).

*Revisão 81 --- regras novas FE3 e FE6 (sem entidade e sem campo).*

22\. Anexo --- Documento 326: o aviso do módulo ao assinador sobre a procuração (revisão 85)

Revisão 85 do dicionário (consolidação de 18/12/2026, «consolidar» de Alberto, depois das D-N893 e D-N894). **1 entidade nova** (13 campos, 7 chaves estrangeiras). O assinador **continua sem tratar o retorno e sem decidir o conteúdo**: só guarda o que o módulo lhe disse e usa para recusar.

22.1. Regra (AS1)

| **Nº** | **Emissor** | **Regra** | **Vem de** |
|---|---|---|---|
| **AS1** | Cada módulo que transmite (eSocial, DCTFWeb, nota fiscal) e o assinador | O módulo que trata o retorno **avisa o assinador** quando a autoridade recusa por a procuração não habilitar o evento (eSocial: erro 411 e MS0154). O assinador **registra** a restrição `ativa` para a procuração e o perfil ou alvo; no **próximo pedido** para os mesmos, **recusa antes de assinar** e diz o motivo e a data do aviso. A restrição vira `resolvida` **quando o usuário altera a procuração** (perfis ou troca), e o envio recomeça; se a autoridade recusar de novo, nasce outra restrição | Q326-4 e Q326-5; D-N893 e D-N894 |

22.2. Entidade

Mov_Assinatura_Restricao_Procuracao

Revisão 85 (documento 326; D-N893 e D-N894: Q326-4 e Q326-5, opção A): **o aviso de um módulo ao assinador de que um evento não está habilitado para uma procuração.** O assinador confere só certificado vigente e procuração ativa; o **retorno** da autoridade é que diz se a procuração cobre aquele evento (o ERP não a consulta na Receita), e **cada módulo trata o seu retorno**. Quando o retorno diz que não, o módulo avisa o assinador, que guarda este registro e **recusa antes de assinar** o próximo pedido para a mesma procuração e o mesmo perfil ou alvo, até o usuário corrigir a procuração. Vale para **qualquer módulo** (eSocial, DCTFWeb, nota fiscal).

*Vigência: não (registro de controle; a situação muda de `ativa` para `resolvida`).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Assinatura_Restricao_Procuracao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa em nome de quem se tentou assinar. |
| **ID_Procuracao** | *referência (Cad_Procuracao)* | A procuração que o retorno da autoridade disse não habilitar o evento. |
| **ID_Perfil_Procuracao** | *referência (Cad_Classe_Sistema, domínio = perfil_procuracao_esocial), opcional* | O perfil (grupo de eventos) não habilitado, quando o módulo é o eSocial. Vazio nos módulos sem perfil. |
| **ID_Alvo_Assinatura** | *referência (Cad_Classe_Sistema, domínio = alvo_assinatura), opcional* | O alvo assinado, para os módulos em que a procuração não tem perfil (por exemplo, DCTFWeb ou nota fiscal). |
| **ID_Uso_Certificado** | *referência (Cad_Classe_Sistema, domínio = uso_certificado_digital)* | O uso do certificado (esocial, reinf, dctfweb, nfe e os demais) do módulo que avisou. |
| **ID_Assinatura_Origem** | *referência (Mov_Assinatura), opcional* | A assinatura da tentativa que a autoridade recusou. |
| **Codigo_Retorno** | *código (até 20), opcional* | O código devolvido pela autoridade, como veio (por exemplo, 411 ou MS0154 no eSocial). |
| **Mensagem_Retorno** | *texto, opcional* | O texto do retorno, como o módulo o tratou. |
| **Data_Hora_Aviso** | *data e hora* | Quando o módulo avisou o assinador. |
| **Situacao** | *enumeração {ativa, resolvida}* | ativa: o assinador recusa o próximo pedido para a mesma procuração e o mesmo perfil ou alvo. resolvida: o usuário alterou a procuração e o envio recomeçou. |
| **Data_Hora_Resolucao** | *data e hora, opcional* | Quando a restrição foi resolvida. |
| **ID_Usuario_Resolucao** | *referência (Cad_Usuario), opcional* | Quem alterou a procuração e resolveu a restrição. |

*Revisão 85 --- entidade nova: Mov_Assinatura_Restricao_Procuracao.*

**Leitura minha:** que a restrição seja resolvida **automaticamente** na alteração da procuração (e não por confirmação à parte) é a recomendação da Q326-5; se a autoridade recusar de novo, nasce outra. **Risco que o desenho assume:** se um módulo **esquecer de avisar** o assinador, o próximo envio vai à autoridade e volta recusado; o custo é só a tentativa.


23\. Anexo --- Documento 332: as definições corrigidas (revisão 88)

Revisão 88 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N903 a D-N907; documento 332).

23.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Mov_Lgpd_Solicitacao_Titular.ID_Empresa` | **campo novo** |
| `Cad_Procuracao_Perfil_Esocial` | único: (ID_Procuracao, ID_Perfil_Procuracao) |

As regras de troca de vigência (VG1 a VG7), a convenção da linha «Único» e a do tamanho do número estão no arquivo 01 (seção 2 e anexo 60).


24\. Anexo --- Documento 334: chave das entidades com vigência (revisão 89)

Revisão 89 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N909 a D-N911; documento 334).

24.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Cad_Processo_Parte` | único: (ID_Processo, ID_Participante, ID_Papel_Processual, Vigencia_Inicio) |
| `Cad_Processo_Advogado` | único: (ID_Processo, ID_Participante, Vigencia_Inicio) |
| `Mov_Processo_Prognostico` | único: (ID_Processo, Vigencia_Inicio) |
| `Mov_Processo_Pericia_Profissional` | único: (ID_Pericia, ID_Participante, Papel, Vigencia_Inicio) |
| `Cad_Empresa_Capital_Social` | único: (ID_Empresa, Vigencia_Inicio) |
| `Cad_Empresa_Beneficiario_Final` | único: (ID_Empresa, ID_Participante, Tipo_Controle, ID_Socio_Intermediario, Vigencia_Inicio) |
| `Cad_Lgpd_Parametro` | único: (Vigencia_Inicio) |
| `Cad_Politica_Uso_Equipamento_Regra` | único: (ID_Politica_Uso, ID_Tipo_Equipamento, ID_Tipo_Regra, Vigencia_Inicio) |
| `Mov_Processo_Juizo` | único: (ID_Processo, Vigencia_Inicio) |
| `Mov_Processo_Suspensao` | único: (ID_Processo, ID_Indicativo_Suspensao, Codigo_Suspensao, ID_Imposto, Abrangencia, Vigencia_Inicio) |
| `Cad_Distribuicao_Lucro_Parametro` | único: (Vigencia_Inicio) |
| `Cad_Certificado_Digital_Uso` | único: (ID_Certificado, ID_Uso_Certificado, ID_Empresa_Representada, Papel, Vigencia_Inicio) |

A convenção da linha «Único» com período está no arquivo 01, seção 2.2; as regras EB1 a EB6, no anexo 61 dele.

25\. Anexo --- Documentos 399 a 401: LGPD, transferência para outro país e a ISO/IEC 27701 (revisão 112)


Mov_Lgpd_Pedido_Autoridade

Pedido de autoridade, daqui ou de fora, para ver dado pessoal. As cláusulas da ANPD mandam registrar (Resolução 19/2024, Anexo II, cláusula 19).

*Vigência: não.*

*Único: (ID_Empresa, Numero_Pedido).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pedido_Autoridade** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Numero_Pedido** | *código (60)* | --- |
| **Data_Recebimento** | *data/hora* | --- |
| **ID_Pais** | *referência (Cad_Pais)* | --- |
| **Solicitante** | *texto (300)* | --- |
| **Finalidade** | *texto (1000)* | --- |
| **Tipo_Dados** | *texto (1000)* | --- |
| **Proibe_Avisar** | *booleano* | verdadeiro quando a lei do país proíbe avisar o cliente ou o titular. |
| **Data_Aviso_Controlador** | *data/hora, opcional* | --- |
| **Data_Aviso_Titular** | *data/hora, opcional* | --- |
| **Medidas_Legais** | *texto, opcional* | o que se fez para contestar. |
| **Resultado** | *enumeração {em_analise, contestado, atendido, atendido_em_parte, recusado}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |


Cad_Lgpd_Suboperador

Quem mais trata o dado do cliente por conta da Mlegate: hospedagem, chaves, e-mail, WhatsApp. O cliente recebe a lista.

*Vigência: sim.*

*Único: (ID_Participante, Servico, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lgpd_Suboperador** | *identificador* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Servico** | *texto (150)* | --- |
| **Tipo_Dados** | *texto (500)* | --- |
| **ID_Pais** | *referência (Cad_Pais)* | onde o dado fica. |
| **Data_Aviso_Clientes** | *data, opcional* | antes de começar. |
| **Data_Limite_Objecao** | *data, opcional* | até quando o cliente pode se opor. |
| **ID_Documento_Contrato** | *referência (Cad_Documento), opcional* | com os mesmos deveres que a Mlegate tem. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Lgpd_Compartilhamento

Cada entrega de dado pessoal a um terceiro fora da rotina legal: a quem, o quê, quando e por quê. A entrega ao governo fica na trilha de transmissão (Fase 0, seção 43).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lgpd_Compartilhamento** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Tratamento** | *referência (Cad_Lgpd_Tratamento), opcional* | --- |
| **Data_Hora** | *data/hora* | --- |
| **Destinatario** | *texto (300)* | --- |
| **ID_Pais** | *referência (Cad_Pais)* | --- |
| **Tipo_Dados** | *texto (1000)* | --- |
| **Quantidade_Titulares** | *número, opcional* | --- |
| **Motivo** | *texto (1000)* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | --- |

Mov_Lgpd_Eliminacao

O que já foi apagado ou anonimizado. Depois de restaurar uma cópia antiga, o ERP apaga de novo o que está aqui (CS9). Não guarda o dado apagado.

*Vigência: não.*

*Único: (Entidade, ID_Registro, Data_Hora).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lgpd_Eliminacao** | *identificador* | --- |
| **ID_Solicitacao** | *referência (Mov_Lgpd_Solicitacao_Titular), opcional* | vazio quando foi pelo prazo. |
| **Entidade** | *texto (200)* | --- |
| **ID_Registro** | *texto (60)* | só o número do registro. |
| **Campos** | *texto (1000), opcional* | quais, quando não foi o registro inteiro. |
| **Forma** | *enumeração {apagado, anonimizado}* | --- |
| **Data_Hora** | *data/hora* | --- |

| **Nº** | **Regra** |
|---|---|
| **PP1** | Para o cliente, a Mlegate é **operadora**: só trata o dado como o contrato manda. Para os seus empregados e usuários, é **controladora**. Cada papel tem os seus controles na ISO/IEC 27701 |
| **PP2** | O dado do cliente não serve a propaganda, estatística da Mlegate nem treino de inteligência artificial, salvo ordem escrita dele |
| **PP3** | Se uma ordem do cliente parece contrariar a LGPD, a Mlegate avisa por escrito antes de cumprir |
| **PP4** | Contratou ou trocou fornecedor que trata o dado: a lista muda, e o cliente é avisado **trinta dias antes**, com direito de se opor (prazo meu, para o contrato) |
| **PP5** | Arquivo temporário e exportação ficam numa pasta cifrada e somem em 24 horas (prazo meu) |
| **PP6** | Fim do contrato: o cliente recebe os seus dados e a cópia, e a Mlegate apaga tudo em noventa dias, com declaração. O que a lei manda guardar é dever do cliente, que recebeu os dados |
| **PP7** | Decisão automática sobre pessoa tem critério escrito, e alguém revê quando a pessoa pede (LGPD, art. 20) |
