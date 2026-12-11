# Registro de revisões e validações (R1), volume 4 de 5: documentos 23, 24

*Mlegate · ERP · 07/12/2026 · versão 2*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 5 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 4 de 5** do **R1**, com os documentos 23, 24. O índice abaixo lista só os relatórios **deste** volume. Os volumes anteriores trazem o resumo e o «Como usar».*

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| A. Validação dos blocos 1 a 5 | 23 | Validação do bloco 4: desenho | 148 |
| A. Validação dos blocos 1 a 5 | 24 | Histórico de decisões — Validação Geral, Bloco 4 (EFD-Reinf e cadastro do empregador do eSocial) | 8 |

# 3. Os relatórios (continuação)

## Documento 23: Validação do bloco 4: desenho

*Origem: documento 23 (`23-Validacao-Bloco4-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 4**

**Desenho do Bloco 4 --- Ente Federativo Responsável, S-1000 e
EFD-Reinf**

*O ente responsável da administração pública, o cadastro do empregador
no eSocial e os 23 eventos da EFD-Reinf 2.1.2b: cadastros do
contribuinte, dados de origem que faltavam nas notas e nos pagamentos,
suspensão de exigibilidade, lotes, fechamento e conciliação dos retornos
da Receita.*

Proposta para aprovação. Nada foi alterado nos documentos do dicionário;
a consolidação só acontece depois do comando \"consolidar\".

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 4 da validação geral: o Ente Federativo
Responsável (EFR), o cadastro do empregador do eSocial (evento S-1000) e
os 23 eventos da EFD-Reinf, versão 2.1.2b (leiaute atualizado até a NT
03/2025), com as tabelas de 15/01/2026, a NT 04/2026 e o Manual do
Desenvolvedor versão 2.8 (25/08/2026, que adequa o envio ao CNPJ
alfanumérico).

Decisões de Alberto aplicadas: (1) modelar o EFR e o S-1000 completo,
com a carga do arquivo de entes federados que ele enviou; (2) modelar os
23 eventos da Reinf, sem deixar nenhum de fora; (3) completar a origem:
em vez de copiar para o dicionário cada grupo do leiaute, o desenho
acrescenta às notas, aos pagamentos e às retenções o que faltava para
que o evento saia deles, e guarda em separado o que é próprio do evento
(envio, lote, recibo, retorno); (4) dois cadastros de contribuinte, um
para o eSocial em Folha & RH e outro para a Reinf em Contabilidade &
Fiscal; (5) consolidar tudo em uma só rodada: Fase 0 revisão 46, Folha &
RH revisão 17, Contabilidade & Fiscal revisão 18 e Fase 8 --- Jurídico
revisão 2.

Material lido: o leiaute 2.1.2b completo, com o Anexo I (tabelas 01, 02,
03, 06, 07, 08, 09 e 10) e o Anexo II (regras), o controle de alterações
das versões 2.1.2a e 2.1.2b, as planilhas de tabelas de 15/01/2026
(natureza de rendimento e códigos de receita dos eventos R-4010, R-4020,
R-4040 e R-4080), a NT 04/2026, o Manual do Desenvolvedor 2.8, o XSD do
S-1000 (pacote S-1.3.00 de 18/01/2027), o capítulo do MOS sobre órgãos
públicos e o arquivo CSV de entes federados responsáveis (5.596 linhas).

Nota sobre a confiança do texto: o que está afirmado vem do leiaute, das
tabelas e do manual acima. Os XSD da Reinf não foram enviados; a
estrutura dos eventos foi conferida contra o texto do leiaute e não
contra o esquema oficial, e a conferência contra o XSD fica como ponto
em aberto (seção 15). As regras REGRA\_\* do Anexo II não foram
reproduzidas uma a uma: o desenho registra as que mudam a estrutura ou
que o motor de regras precisa aplicar antes do envio (seção 13).

Premissas de modelagem, as mesmas dos blocos anteriores: tabela oficial
só de código e descrição vira domínio de Cad_Classe_Sistema; tabela com
atributos vira entidade; lista fechada do leiaute entra como enumeração
no campo; código guarda zeros à esquerda e é texto; valor legal muda por
vigência e nunca por reescrita; o que o sistema calcula é \"calculado e
armazenado\"; carga oficial que diverge de edição do usuário vira
pendência e nunca sobrescreve; e os campos de inscrição aceitam CNPJ
alfanumérico de 14 posições.

2\. Como o Desenho Está Organizado

A Reinf declara fatos que já acontecem no ERP: uma nota de serviço com
retenção de INSS, um pagamento a autônomo com IRRF, a venda de produção
rural, o borderô de um espetáculo. O leiaute, porém, pede muito mais
detalhe do que o ERP guardava (o tipo de serviço da nota, o CNO da obra,
as deduções do beneficiário, o processo que suspende a retenção). O
desenho separa três camadas.

-   Origem: os fatos declaráveis. Cada fato é uma linha que nasce da
    nota, do pagamento ou da apuração e que o usuário e as regras
    conseguem corrigir antes do envio. É aqui que entram os campos que
    faltavam (seções 7, 8 e 9).

-   Evento: o registro do que foi montado, enviado e aceito.
    Mov_Reinf_Evento guarda o XML efetivamente transmitido, o recibo e a
    ligação com o evento retificado ou excluído; Mov_Reinf_Evento_Origem
    liga o evento aos fatos que ele carrega; Mov_Reinf_Lote registra o
    envio assíncrono (seção 10).

-   Retorno: o que a Receita devolve (R-9001, R-9005, R-9011 e R-9015),
    guardado por recibo, com os totais por código de receita, e
    conciliado com o que o ERP apurou (seção 11).

Os grupos do leiaute que só repetem dados que o ERP já tem não viram
entidade: o endereço do beneficiário no exterior vem do endereço do
participante, os dependentes vêm de Cad_Participante_Dependente, o
contato e o responsável vêm de Cad_Participante, a razão social das
empresas vêm do participante. O que o evento precisa em cópia fiel fica
no XML guardado em Mov_Reinf_Evento.

Mapa dos 23 eventos e das entidades que os sustentam:

  -------------------- ------------------------------------------ -------------
  **Evento da Reinf**  **Entidades**                              **Onde está**

  **R-1000 Informações Cad_Contribuinte_Reinf e                   *Seção 5.1.*
  do contribuinte**    Cad_Contribuinte_Reinf_Software_House      
                       (Contabilidade & Fiscal), com a            
                       classificação tributária no mesmo domínio  
                       do S-1000.                                 

  **R-1050 Entidades   Cad_Entidade_Ligada_Reinf.                 *Seção 5.2.*
  ligadas**                                                       

  **R-1070 Processos** Cad_Processo, Mov_Processo_Suspensao e     *Seção 5.3.
                       Mov_Processo_Juizo, do Jurídico.           Não cria
                       Cad_Processo ganha Autoria_Acao.           entidade
                                                                  nova.*

  **R-2010 Serviços    Mov_Reinf_Servico_Previdenciario (sentido  *Seção 7.1.*
  tomados**            tomado) e \_Tipo, ligados à nota de        
                       entrada.                                   

  **R-2020 Serviços    As mesmas duas entidades, no sentido       *Seção 7.1.*
  prestados**          prestado, ligadas à nota de saída.         

  **R-2030 e R-2040    Mov_Reinf_Repasse_Associacao_Desportiva,   *Seção 7.2.*
  Associação           um sentido para cada evento.               
  desportiva**                                                    

  **R-2050             Mov_Reinf_Comercializacao_Producao e       *Seção 7.3.*
  Comercialização de   \_Tipo; o item da nota de saída indica o   
  produção**           tipo de comercialização.                   

  **R-2055 Aquisição   Mov_Reinf_Aquisicao_Producao, ligada à     *Seção 7.4.*
  de produção rural**  nota de entrada do produtor.               

  **R-2060 CPRB**      Cad_Cprb_Atividade (Tabela 09),            *Seções 6.3 e
                       Mov_Reinf_Cprb_Apuracao e                  7.5.*
                       Mov_Reinf_Cprb_Ajuste.                     

  **R-3010 Espetáculos Mov_Reinf_Espetaculo, \_Boletim,           *Seção 7.6.*
  desportivos**        \_Ingresso e \_Outra_Receita.              

  **R-4010 Pagamentos  Mov_Reinf_Rendimento e os filhos de        *Seção 8.*
  a pessoa física**    dedução, isenção, decisão judicial,        
                       exterior e plano de saúde.                 

  **R-4020 Pagamentos  Mov_Reinf_Rendimento, com as retenções de  *Seção 8.*
  a pessoa jurídica**  Mov_Titulo_Retencao separadas por tributo. 

  **R-4040             Mov_Reinf_Rendimento sem participante.     *Seção 8.*
  Beneficiários não                                               
  identificados**                                                 

  **R-4080 Retenção no Mov_Reinf_Rendimento no sentido recebido,  *Seção 8.*
  recebimento**        com a fonte pagadora como contraparte.     

  **R-2098, R-2099 e   Mov_Reinf_Fechamento e dois blocos novos   *Seção 10.4.*
  R-4099 Fechamento e  em Cad_Bloco_Fechamento.                   
  reabertura**                                                    

  **R-9000 Exclusão**  Mov_Reinf_Evento com Operacao = exclusao,  *Seção 10.2.*
                       apontando o evento excluído.               

  **R-9001, R-9005,    Mov_Reinf_Retorno, \_Ocorrencia,           *Seção 11.*
  R-9011 e R-9015      \_Total_Previdenciario e \_Total_Retencao. 
  Retornos**                                                      

  **Suspensão de       Mov_Reinf_Suspensao, \_Deducao e           *Seção 9.*
  exigibilidade em     \_Deducao_Beneficiario.                    
  todos os eventos**                                              
  -------------------- ------------------------------------------ -------------

3\. Fase 0 --- Revisão 46

3.1. Ente Federativo Responsável

O ente federativo responsável (EFR) é a União, o Estado, o Distrito
Federal ou o Município a que a administração pública está subordinada. O
MOS (capítulo 20) e o item 7 do S-1000 tratam dele para os órgãos
públicos: na forma unificada, o S-1000 de um órgão traz outros CNPJs no
S-1005; na não unificada, cada raiz de CNPJ envia o seu S-1000 e o seu
fechamento; na administração direta federal (naturezas 101-5, 104-0,
107-4, 116-3 e 134-1) a inscrição enviada tem os 14 dígitos do CNPJ, e
não a raiz de 8. Um estabelecimento cadastrado no S-1005 com raiz de
CNPJ diferente da do S-1000 tem de pertencer ao mesmo EFR.

O EFR serve aos dois governos: o S-1000 informa cnpjEFR (obrigatório
para natureza jurídica do grupo 1, administração pública) e o R-1000
informa ideEFR e, quando o órgão é uma unidade autônoma, cnpjEFR. Por
isso a entidade sai de Folha & RH, onde eu a tinha proposto, e vai para
a Fase 0. Esta é a única mudança em relação ao módulo que Alberto
escolheu, e ela existe porque o cadastro é comum aos dois módulos que o
consomem (Folha & RH e Contabilidade & Fiscal) e a Fase 0 é onde ficam
os cadastros compartilhados.

O arquivo enviado por Alberto tem três colunas (CNPJ, UF e Ente
Federativo) e 5.596 linhas: a União (UF \"BR\"), o Governo do Distrito
Federal, os 26 governos estaduais e os municípios, sem CNPJ repetido. Em
1.870 linhas o CNPJ vem com 9 a 13 dígitos, porque o arquivo perdeu os
zeros à esquerda; a carga completa os zeros até 14 posições e rejeita o
que continuar diferente. O tipo do ente é deduzido na carga (UF \"BR\" é
a União, o nome que começa por \"Governo\" é estado ou Distrito Federal,
o resto é município); o município é casado por nome e UF, e o que não
casar vira pendência da carga, porque o sistema nunca escolhe sozinho.

Cad_Ente_Federativo_Responsavel

Nova. Tabela oficial dos entes federativos que podem ser responsáveis
por órgãos públicos no eSocial e na Reinf. Cadastro mestre, carregado
pelo mecanismo do Bloco 2 (Cad_Tabela_Oficial e
Mov_Carga_Tabela_Oficial).

*Vigência: sim --- o ente pode mudar de nome ou de CNPJ; o registro
antigo continua valendo para os períodos em que foi usado.*

  ------------------------ ------------------- ----------------------------------------
  **Campo**                **Tipo lógico**     **Descrição / regra**

  **ID_Ente_Federativo**   *identificador*     ---

  **Cnpj_Ente**            *código (14) ---    Texto com zeros à esquerda preservados e
                           identidade*         aceitando caracteres alfanuméricos (CNPJ
                                               alfanumérico, Manual do Desenvolvedor
                                               2.8).

  **Nome_Ente**            *texto*             Coluna \"Ente Federativo\" do arquivo de
                                               carga.

  **Tipo_Ente**            *enumeração {uniao, Deduzido na carga, conforme o texto
                           estado,             acima.
                           distrito_federal,   
                           municipio}*         

  **ID_Estado**            *referência         A União não tem UF.
                           (Cad_Estado,        
                           opcional)*          

  **ID_Municipio**         *referência         Preenchido só quando Tipo_Ente =
                           (Cad_Municipio,     municipio. Casado por nome e UF; o que
                           opcional)*          não casar fica como pendência.

  **Vigencia_Inicio**      *data*              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*              Último dia em que esta versão vale
                                               (inclusive). Sempre preenchida:
                                               31/12/9999 quando o fim é indefinido
                                               (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*   Por que esta versão foi criada.
  ------------------------ ------------------- ----------------------------------------

3.2. Domínios novos em Cad_Classe_Sistema

Seis domínios novos, todos de tabelas oficiais numeradas da Reinf (os
textos completos vêm por carga oficial, no mecanismo de
Cad_Tabela_Oficial). A lista de códigos da Tabela 08, que eu tinha dito
não estar nos manuais enviados, está no Anexo I da Reinf (a Tabela 08 da
Reinf e a do eSocial são a mesma), e por isso o domínio é um só para os
dois governos.

  ------------------------------------------- ------------------------------------- ---------------------------
  **Domínio**                                 **Conteúdo**                          **Observação**

  **classificacao_tributaria_contribuinte**   Tabela 08, 19 códigos: 01, 02, 03,    *Os códigos 21 e 22 exigem
                                              04, 06, 07, 08, 09, 10, 11, 13, 14,   inscrição por CPF; os
                                              21, 22, 60, 70, 80, 85 e 99. Usado    demais, por CNPJ.*
                                              pelo S-1000 e pelo R-1000. Substitui  
                                              o nome                                
                                              classificacao_tributaria_esocial que  
                                              eu tinha proposto.                    

  **tipo_evento_reinf**                       Tabela 10, os 23 eventos de R-1000 a  *Usado por Mov_Reinf_Evento
                                              R-9015.                               e Mov_Reinf_Retorno.*

  **forma_tributacao_exterior**               Tabela 02, 11 códigos: 10, 11, 12, 13 *Para beneficiário
                                              e 30 (com retenção) e 40, 41, 42, 43, domiciliado no exterior.*
                                              44 e 50 (sem retenção).               

  **relacao_fonte_pagadora_exterior**         Tabela 03, 9 códigos: 500, 510, 520,  *Relação da fonte pagadora
                                              530, 540, 550, 560, 570 e 900.        com o beneficiário no
                                                                                    exterior (só R-4020).*

  **grupo_natureza_rendimento**               Os 11 grupos da Tabela 01, de 10 a    *Classifica
                                              20.                                   Cad_Natureza_Rendimento.*

  **codigo_ajuste_cprb**                      11 códigos de ajuste da CPRB          *Usado por
                                              (R-2060): regime de caixa,            Mov_Reinf_Cprb_Ajuste.*
                                              diferimento, adição de valores        
                                              diferidos, exportações diretas,       
                                              transporte internacional de cargas,   
                                              vendas canceladas e descontos         
                                              incondicionais, IPI, ICMS de          
                                              substituto, receita de infraestrutura 
                                              em concessão, aporte da Lei           
                                              11.079/2004 e demais ajustes.         
  ------------------------------------------- ------------------------------------- ---------------------------

Já existem e não mudam: tipo_servico_reinf (Tabela 06, 31 códigos de 9
dígitos) e codigo_suspensao_esocial (indicativos de suspensão, o mesmo
domínio para o eSocial e para a Reinf; o valor 14 existe só no eSocial).
A Tabela 07 (países) usa o código do Siscomex, que Cad_Pais já guarda em
Codigo_Siscomex; a carga apenas confere a lista. Um domínio existente
muda de valores: tipo_retencao_pagamento troca pis_cofins_csll_retido
por csll, cofins, pis_pasep e agregado_csll_cofins_pis, porque o R-4020
informa base e valor de cada um, ou do conjunto agregado (seção 12).

3.3. Blocos de fechamento, catálogo de tabelas oficiais e conexões

  ------------------------------ ------------------------------------- ------------------------
  **Onde**                       **O que muda**                        **Observação**

  **Cad_Bloco_Fechamento**       Dois blocos novos:                    *O R-3010 não tem
                                 reinf_previdenciario (série R-2000;   indicador no R-2099 e
                                 trava criação e alteração dos fatos   por isso é travado pela
                                 da contribuição previdenciária na     data do espetáculo
                                 competência fechada) e                dentro do bloco
                                 reinf_retencoes (série R-4000, idem   reinf_previdenciario.*
                                 para os fatos de retenção na fonte).  

  **Cad_Tabela_Oficial**         Entradas novas:                       *A Tabela 09 tem cerca
                                 entes_federativos_responsaveis        de 276 códigos e 1.106
                                 (arquivo CSV, carga manual),          linhas de vigência.*
                                 reinf_natureza_rendimento (Tabela 01  
                                 e planilhas de R-4010, R-4020, R-4040 
                                 e R-4080, de 15/01/2026),             
                                 reinf_tabelas_dominio (Tabelas 02,    
                                 03, 06, 07, 08 e 10) e                
                                 reinf_cprb_atividade (Tabela 09).     

  **Mov_Carga_Tabela_Oficial**   A NT 04/2026 acrescenta a natureza    *Ato legal: NT 04/2026.*
                                 11009 (R-4010 e R-4020, códigos de    
                                 receita 047305, 188904 e 189502) e a  
                                 natureza 20011 (R-4080, vigente a     
                                 partir de 01/10/2026), que não estão  
                                 na planilha de janeiro. A carga       
                                 registra o ato legal e trata as duas  
                                 como inclusões.                       

  **Conexões da Fase 0**         Cad_Ente_Federativo_Responsavel com   *Tabela de conexões da
                                 Cad_Estado e Cad_Municipio; o         Fase 0.*
                                 cadastro do empregador do eSocial com 
                                 Cad_Empresa, Cad_Natureza_Juridica e  
                                 o EFR; o cadastro do contribuinte da  
                                 Reinf com os mesmos.                  
  ------------------------------ ------------------------------------- ------------------------

4\. Folha & RH --- Revisão 17: o Cadastro do Empregador (S-1000)

O S-1000 informa os dados do empregador ao eSocial: um registro por
empresa e por vigência, com iniValid e fimValid transformados no trio de
vigência. Ele não existia no dicionário. As regras de \"só vale se\" do
XSD entram na descrição de cada campo e são validadas pelo motor de
regras antes do envio, junto com a validação de esquema já prevista. O
indicador indOptRegEletron deixa de ser enviado a partir de 02/2026
(validação do XSD); o campo fica só para o histórico.

Cad_Rh_Empregador_Esocial

Nova. O S-1000: dados do empregador no eSocial, um por empresa e por
vigência. A inscrição enviada vem do participante da matriz e tem 8
posições (raiz do CNPJ), ou 14 para a administração direta federal
(101-5, 104-0, 107-4, 116-3 e 134-1).

*Vigência: sim --- a classificação tributária, as opções e o EFR mudam
por decisão da empresa ou da lei; o histórico serve à retificação de
períodos passados.*

  --------------------------------------- ----------------------------------------- ------------------------------------------
  **Campo**                               **Tipo lógico**                           **Descrição / regra**

  **ID_Empregador_Esocial**               *identificador*                           ---

  **ID_Empresa**                          *referência (Cad_Empresa) --- identidade* ---

  **ID_Classificacao_Tributaria**         *referência (Cad_Classe_Sistema, domínio  classTrib, Tabela 08. Os códigos 21 e 22
                                          = classificacao_tributaria_contribuinte)* exigem inscrição por CPF (ver seção 14).
                                                                                    Para administração pública só valem 80, 85
                                                                                    e 99.

  **Indicador_Cooperativa**               *enumeração {nao_e, de_trabalho,          indCoop, valores 0 a 3. Só pode ser
                                          de_producao, outras}*                     diferente de 0 se a natureza jurídica for
                                                                                    214-3.

  **Indicador_Construtora**               *booleano*                                indConstr, obrigatório para pessoa
                                                                                    jurídica.

  **Indicador_Desoneracao_Folha**         *enumeração {nao_aplicavel,               indDesFolha, valores 0 a 2. O valor 1
                                          empresa_enquadrada,                       exige classTrib 02, 03 ou 99. O valor 2 só
                                          municipio_enquadrado}*                    vale para as naturezas 103-1, 106-6, 124-4
                                                                                    e 133-3.

  **Opcao_Contribuicao_Produtor_Rural**   *enumeração {comercializacao, folha},     indOpcCP, só para classTrib 07 ou 21.
                                          opcional*                                 Vazio significa comercialização.

  **Micro_Pequena_Empresa**               *booleano*                                indPorte. Não vale para classTrib 21 e 22.

  **Opcao_Registro_Eletronico**           *booleano, opcional*                      indOptRegEletron. Não é mais enviado a
                                                                                    partir de 02/2026; guardado só para o
                                                                                    histórico.

  **ID_Ente_Federativo_Responsavel**      *referência                               cnpjEFR. Obrigatório e exclusivo quando a
                                          (Cad_Ente_Federativo_Responsavel,         natureza jurídica é do grupo 1
                                          opcional)*                                (administração pública) da tabela CONCLA
                                                                                    (campo Grupo de Cad_Natureza_Juridica).

  **Forma_Envio_Orgao_Publico**           *enumeração {unificada, nao_unificada},   Vem do MOS, item 7.3, e não existe no XSD.
                                          opcional*                                 Na unificada, o S-1000 de um órgão traz
                                                                                    outros CNPJs no S-1005; na não unificada,
                                                                                    cada raiz envia o seu S-1000 e o seu
                                                                                    fechamento.

  **Data_Transformacao_Lei_11096**        *data, opcional*                          dtTrans11096. Tem de ser posterior a
                                                                                    21/11/2005 e não pode ser futura; não vale
                                                                                    para classTrib 21 e 22.

  **Tributa_Folha_Pis_Pasep**             *booleano*                                indTribFolhaPisPasep.

  **Pertence_Irrf**                       *booleano, opcional*                      indPertIRRF. Só para as naturezas 126-0,
                                                                                    127-9, 129-5 e 130-9.

  **Usa_Siafi**                           *booleano, opcional*                      indSiafi. Só para órgãos federais com as
                                                                                    naturezas 101-5, 104-0, 107-4, 110-4,
                                                                                    113-9, 116-3, 125-2, 128-7, 131-7, 134-1,
                                                                                    201-1 e 203-8.

  **Acordo_Isencao_Multa**                *booleano, opcional*                      infoOrgInternacional/indAcordoIsenMulta,
                                                                                    só para organismos internacionais.

  **Vigencia_Inicio**                     *data*                                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                        *data*                                    Último dia em que esta versão vale
                                                                                    (inclusive). Sempre preenchida: 31/12/9999
                                                                                    quando o fim é indefinido (versão
                                                                                    vigente).

  **Motivo_Vigencia**                     *texto, opcional*                         Por que esta versão foi criada.
  --------------------------------------- ----------------------------------------- ------------------------------------------

Cad_Rh_Empregador_Esocial_Isencao

Nova. Os dadosIsencao do S-1000 (certificado de entidade beneficente,
como o CEBAS, e similares), um por empresa e por vigência, opcional. A
vigência precisa estar contida na do S-1000.

*Vigência: sim --- o certificado é renovado periodicamente; cada
renovação é uma versão.*

  --------------------------------- ----------------- ----------------------------------------
  **Campo**                         **Tipo lógico**   **Descrição / regra**

  **ID_Isencao**                    *identificador*   ---

  **ID_Empresa**                    *referência       ---
                                    (Cad_Empresa) --- 
                                    identidade*       

  **Ministerio_Ou_Lei**             *texto (70)*      ideMinLei.

  **Numero_Certificado**            *texto (40)*      nrCertif.

  **Data_Emissao_Certificado**      *data*            dtEmisCertif.

  **Data_Vencimento_Certificado**   *data*            dtVencCertif. Gera alerta de vencimento
                                                      pelo mecanismo de notificações.

  **Numero_Protocolo_Renovacao**    *texto (40),      nrProtRenov.
                                    opcional*         

  **Data_Protocolo_Renovacao**      *data, opcional*  dtProtRenov.

  **Data_Dou**                      *data, opcional*  dtDou.

  **Pagina_Dou**                    *número,          pagDou, de 1 a 5 dígitos.
                                    opcional*         

  **Vigencia_Inicio**               *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*            Último dia em que esta versão vale
                                                      (inclusive). Sempre preenchida:
                                                      31/12/9999 quando o fim é indefinido
                                                      (versão vigente).

  **Motivo_Vigencia**               *texto, opcional* Por que esta versão foi criada.
  --------------------------------- ----------------- ----------------------------------------

Cad_Rh_Estabelecimento_Esocial (S-1005) muda só na descrição: um
estabelecimento com raiz de CNPJ diferente da do S-1000 tem de pertencer
ao mesmo EFR, e essa raiz diferente só pode enviar o S-1000 e o evento
sem movimento. Fundos especiais sem personalidade jurídica que sejam
unidade pagadora entram aqui. A classificação tributária 21 e 22 (pessoa
física como empregadora) não é modelada, pelo mesmo motivo do R-1000:
Cad_Empresa é pessoa jurídica (seção 14).

5\. Contabilidade & Fiscal --- Revisão 18: Cadastros da Reinf (R-1000,
R-1050 e R-1070)

5.1. O contribuinte (R-1000)

O R-1000 é o cadastro do contribuinte na Reinf e precede todos os outros
eventos. Alberto decidiu manter dois cadastros, o do eSocial em Folha &
RH e o da Reinf aqui, porque cada governo tem a sua vigência (mês
inicial e final da validade) e alguns indicadores diferem: o indicador
de desoneração da folha vai de 0 a 2 no eSocial e só de 0 a 1 na Reinf,
e a lista de naturezas jurídicas do indicador de vínculo com a União
(indUniao, na Reinf) não é a mesma do indSiafi do S-1000. Para os dois
não se afastarem por acidente, o sistema cria o R-1000 a partir do
S-1000 vigente e, depois, alerta (sem bloquear) quando a classificação
tributária de um difere da do outro.

Só o declarante pessoa jurídica é modelado (Cad_Empresa é pessoa
jurídica). O leiaute admite declarante pessoa física (tpInsc = 2,
classificações 21 e 22, data de óbito, CAEPF); esse caso fica fora e
está listado na seção 14. Os campos de inscrição seguem o CNPJ
alfanumérico de 14 posições. A Reinf informa a raiz de 8 posições do
CNPJ, exceto na administração direta federal, em que informa os 14
dígitos.

Cad_Contribuinte_Reinf

Nova. O R-1000: dados do contribuinte na EFD-Reinf, um por empresa e por
vigência. O início e o fim da validade (iniValid e fimValid, formato
AAAA-MM) viram o trio de vigência: o início é sempre o primeiro dia do
mês e o fim, quando existe, o último dia do mês.

*Vigência: sim --- a classificação, os indicadores e o contato mudam por
decisão da empresa ou da lei; o histórico serve à retificação de
períodos passados.*

  ---------------------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                                **Tipo lógico**                           **Descrição / regra**

  **ID_Contribuinte_Reinf**                *identificador*                           ---

  **ID_Empresa**                           *referência (Cad_Empresa) --- identidade* ---

  **ID_Classificacao_Tributaria**          *referência (Cad_Classe_Sistema, domínio  classTrib, Tabela 08, o mesmo domínio do
                                           = classificacao_tributaria_contribuinte)* S-1000.

  **Obrigada_Ecd**                         *booleano*                                indEscrituracao: a empresa é obrigada à
                                                                                     Escrituração Contábil Digital. Vem do
                                                                                     perfil fiscal da empresa.

  **Indicador_Desoneracao_Folha**          *enumeração {nao_aplicavel,               indDesoneracao, artigos 7º a 9º da Lei
                                           empresa_enquadrada}*                      12.546/2011. O valor empresa_enquadrada
                                                                                     só vale para as classificações 02, 03 e
                                                                                     99.

  **Acordo_Isencao_Multa**                 *booleano*                                indAcordoIsenMulta: existe acordo
                                                                                     internacional para isenção de multa.

  **Situacao_Pj**                          *enumeração {normal, extincao, fusao,     indSitPJ. Obrigatório e exclusivo para
                                           cisao, incorporacao}, opcional*           pessoa jurídica.

  **Vinculada_Uniao**                      *booleano, opcional*                      indUniao: órgão da administração federal
                                                                                     direta, autarquia, fundação, empresa
                                                                                     pública, sociedade de economia mista ou
                                                                                     entidade em que a União tem a maioria do
                                                                                     capital com voto, que recebe recursos do
                                                                                     Tesouro e registra a execução
                                                                                     orçamentária no Siafi. Obrigatório e
                                                                                     exclusivo para as naturezas 101-5,
                                                                                     104-0, 107-4, 110-4, 113-9, 116-3,
                                                                                     121-0, 122-8, 125-2, 126-0, 128-7,
                                                                                     131-7, 201-1 e 203-8.

  **Data_Transformacao_Fins_Lucrativos**   *data, opcional*                          dtTransfFinsLucr: transformação de
                                                                                     entidade beneficente de assistência
                                                                                     social isenta em sociedade com fins
                                                                                     lucrativos.

  **Pertence_Irrf**                        *booleano, opcional*                      indPertIRRF. Exclusivo para as naturezas
                                                                                     126-0, 127-9, 129-5 e 130-9.

  **Indicador_Efr**                        *booleano, opcional*                      ideEFR: verdadeiro quando o órgão é o
                                                                                     próprio EFR; falso quando é unidade
                                                                                     administrativa autônoma vinculada a um
                                                                                     EFR. A Receita valida a informação no
                                                                                     cadastro do CNPJ.

  **ID_Ente_Federativo_Responsavel**       *referência                               cnpjEFR. Obrigatório e exclusivo quando
                                           (Cad_Ente_Federativo_Responsavel,         Indicador_Efr é falso.
                                           opcional)*                                

  **ID_Participante_Contato**              *referência (Cad_Participante)*           A pessoa de contato para assuntos da
                                                                                     Reinf (nmCtt, cpfCtt, foneFixo, foneCel
                                                                                     e email). O leiaute exige nome e CPF e
                                                                                     ao menos um telefone; o sistema lê tudo
                                                                                     do cadastro do participante e barra o
                                                                                     envio se algo faltar.

  **Vigencia_Inicio**                      *data*                                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                         *data*                                    Último dia em que esta versão vale
                                                                                     (inclusive). Sempre preenchida:
                                                                                     31/12/9999 quando o fim é indefinido
                                                                                     (versão vigente).

  **Motivo_Vigencia**                      *texto, opcional*                         Por que esta versão foi criada.
  ---------------------------------------- ----------------------------------------- ----------------------------------------

Cad_Contribuinte_Reinf_Software_House

Nova. As empresas desenvolvedoras dos aplicativos que geram os arquivos
da Reinf (softHouse do R-1000, de 0 a 99). Para o Mlegate ERP a própria
Mlegate é a primeira; sistemas de terceiros que também transmitem
eventos entram como linhas adicionais.

*Vigência: sim --- acompanha a vigência do cadastro do contribuinte.*

  ------------------------------------ --------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**       **Descrição / regra**

  **ID_Software_House**                *identificador*       ---

  **ID_Empresa**                       *referência           ---
                                       (Cad_Empresa) ---     
                                       identidade*           

  **ID_Participante_Software_House**   *referência           CNPJ e razão social da desenvolvedora
                                       (Cad_Participante)*   (cnpjSoftHouse e nmRazao) saem do
                                                             participante.

  **Nome_Contato**                     *texto (70)*          nmCont.

  **Telefone**                         *código (13),         Somente números, com DDD e ao menos dez
                                       opcional*             dígitos.

  **Email**                            *texto (60),          ---
                                       opcional*             

  **Vigencia_Inicio**                  *data*                Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*     Por que esta versão foi criada.
  ------------------------------------ --------------------- ----------------------------------------

5.2. Entidades ligadas (R-1050)

O R-1050 cadastra os fundos, clubes de investimento e sociedades em
conta de participação (SCP) a que os pagamentos dos eventos R-4010 e
R-4020 se referem. O CNPJ do fundo ou clube tem de ter a CNAE 6499-9/01,
6470-1/01, 6470-1/02 ou 6470-1/03 e o número de ordem 0001, e a situação
cadastral não pode ser baixada nem nula em pelo menos um dia da
validade. A entidade ligada é participante (D-2).

Cad_Entidade_Ligada_Reinf

Nova. O R-1050: uma entidade ligada ao contribuinte, por vigência.

*Vigência: sim --- o cadastro vale por período (iniValid e fimValid,
formato AAAA-MM).*

  ------------------------ --------------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**                   **Descrição / regra**

  **ID_Entidade_Ligada**   *identificador*                   ---

  **ID_Empresa**           *referência (Cad_Empresa) ---     O contribuinte que administra o fundo ou
                           identidade*                       clube, ou que é sócio ostensivo da SCP.

  **ID_Participante**      *referência (Cad_Participante)*   A entidade ligada (cnpjLig).

  **Tipo_Entidade**        *enumeração {fundo_investimento,  tpEntLig, valores 1 a 4.
                           fundo_investimento_imobiliario,   
                           clube_investimento,               
                           sociedade_conta_participacao}*    

  **Vigencia_Inicio**      *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                            Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*                 Por que esta versão foi criada.
  ------------------------ --------------------------------- ----------------------------------------

5.3. Processos (R-1070) --- sem entidade nova

O R-1070 informa os processos administrativos e judiciais que suspendem
a exigibilidade de tributo ou dão direito a compensação, e os demais
eventos apontam para ele (nrProc e codSusp). Os dados já existem no
Jurídico: Cad_Processo (tpProc e nrProc), Mov_Processo_Suspensao
(codSusp, indSusp, dtDecisao e indDeposito) e Mov_Processo_Juizo
(ufVara, codMunic e idVara). Falta um campo, que entra na revisão 2 do
Jurídico:

Cad_Processo

Alterada. Um campo novo na Fase 8 --- Jurídico.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  ------------------ ------------------------ ----------------------------------------
  **Campo**          **Tipo lógico**          **Descrição / regra**

  **Autoria_Acao**   *enumeração              indAutoria do R-1070: a ação é do
                     {proprio_contribuinte,   próprio contribuinte ou de terceiro
                     terceiro}, opcional*     (outra entidade, empresa ou pessoa) em
                                              que o contribuinte é beneficiário.
                                              Obrigatório quando o processo alimenta o
                                              R-1070.
  ------------------ ------------------------ ----------------------------------------

Regras do R-1070 que o sistema aplica antes do envio: o número do
processo tem no máximo 21 posições e é válido segundo o formato do
processo (CNJ ou NUP); cada processo admite de 1 a 50 indicativos de
suspensão; e nenhum evento de fato (R-2010, R-2020, R-2030, R-2040,
R-2050, R-2055, R-2060, R-3010, R-4010, R-4020, R-4040 ou R-4080) pode
citar processo ou código de suspensão que ainda não tenha sido aceito
num R-1070 com vigência que cubra o período. A vigência de
Mov_Processo_Suspensao é a da eficácia da decisão; o intervalo enviado
no R-1070 sai dela, arredondado para meses inteiros.

6\. Tabelas Oficiais da Reinf

6.1. Natureza de rendimento (Tabela 01)

A Tabela 01 tem 297 códigos em 11 grupos e dita, para cada natureza, o
que o evento pode conter: quem pode declarar (pessoa física ou
jurídica), se aceita fundo ou clube de investimento, décimo terceiro e
rendimento recebido acumuladamente (RRA), quais tipos de dedução e de
isenção são permitidos, e se aceita beneficiário no exterior.
Cad_Natureza_Rendimento hoje guarda só código, descrição e evento. Ela
ganha esses atributos, e os tipos de dedução e de isenção permitidos,
que formam uma lista, ganham entidade própria.

Cad_Natureza_Rendimento

Alterada. Campos novos vindos da Tabela 01; Evento_Reinf sai porque cada
linha de código de receita já diz a que evento pertence (uma natureza
pode aparecer em mais de um evento).

*Vigência: sim --- já vigente; a natureza tem início e fim de vigência
na tabela oficial.*

  ----------------------------------------- ----------------------------- -----------------------------------------
  **Campo**                                 **Tipo lógico**               **Descrição / regra**

  **ID_Grupo_Natureza**                     *referência                   Novo. Grupos 10 a 20 da Tabela 01.
                                            (Cad_Classe_Sistema, domínio  
                                            = grupo_natureza_rendimento)* 

  **Declarante_Permitido**                  *enumeração {pessoa_juridica, Novo. Coluna Declarante. No arquivo de
                                            pessoa_fisica_ou_juridica}*   15/01/2026, 244 naturezas são só de
                                                                          pessoa jurídica e 53 de ambos.

  **Aceita_Fci**                            *booleano*                    Novo. Coluna FCI: aceita fundo ou clube
                                                                          de investimento.

  **Aceita_Decimo_Terceiro**                *booleano*                    Novo. Coluna 13º.

  **Aceita_Rra**                            *booleano*                    Novo. Coluna RRA.

  **Residencia_Exterior_Pessoa_Fisica**     *enumeração                   Novo. Coluna País Exterior --- PF (O, F,
                                            {somente_exterior,            N e N/A): vale para o R-4010.
                                            brasil_ou_exterior,           
                                            somente_brasil, nao_aceita}*  

  **Residencia_Exterior_Pessoa_Juridica**   *enumeração                   Novo. Coluna País Exterior --- PJ: vale
                                            {somente_exterior,            para o R-4020.
                                            brasil_ou_exterior,           
                                            somente_brasil, nao_aceita}*  

  **Evento_Reinf**                          *---*                         Aposentado. Substituído pelo Evento_Reinf
                                                                          de cada linha de
                                                                          Cad_Natureza_Rendimento_Codigo_Receita.
  ----------------------------------------- ----------------------------- -----------------------------------------

Cad_Natureza_Rendimento_Tipo_Permitido

Nova. Os tipos de dedução e de isenção que a Tabela 01 permite para cada
natureza (colunas Deduções e Rendim. isento). O R-4010 só aceita os
tipos que a natureza permite.

*Vigência: sim --- acompanha a versão da natureza.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Tipo_Permitido**        *identificador*              ---

  **ID_Natureza_Rendimento**   *referência                  ---
                               (Cad_Natureza_Rendimento)*   

  **Categoria**                *enumeração {deducao,        ---
                               isencao}*                    

  **Codigo_Tipo**              *código (2)*                 Categoria = deducao: valor de
                                                            indTpDeducao (1 previdência oficial, 2
                                                            previdência privada, 3 Fapi, 4 Funpresp,
                                                            5 pensão alimentícia, 7 dependentes, 8
                                                            desconto simplificado mensal). Categoria
                                                            = isencao: valor de tpIsencao (1 a 8,
                                                            10, 11 e 99), conforme
                                                            Mov_Reinf_Rendimento_Isento.

  **Vigencia_Inicio**          *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                       Último dia em que esta versão vale
                                                            (inclusive). Sempre preenchida:
                                                            31/12/9999 quando o fim é indefinido
                                                            (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*            Por que esta versão foi criada.
  ---------------------------- ---------------------------- ----------------------------------------

6.2. Códigos de receita por natureza

As planilhas de R-4010, R-4020, R-4040 e R-4080 dão, para cada natureza,
o tributo, o código de receita do DARF, o período de apuração e a
vigência, e distinguem o pagamento a residente no exterior (que se apura
por dia) do pagamento no Brasil. Nas planilhas do R-4020 há ainda a
coluna Classificação tributária 85, que aparece em pares S e N da mesma
natureza, com códigos de receita que diferem no último dígito (por
exemplo 622806 e 622805). O leiaute não explica a coluna; a leitura mais
provável é que o código muda conforme o declarante tenha ou não a
classificação 85 (administração pública), e o desenho a guarda como
enumeração para conferência com o contador. O código de receita tem 6
dígitos: o campo Codigo_Receita do dicionário tem 4, o que é um erro que
a consolidação corrige (também em Mov_Titulo_Retencao).

Cad_Natureza_Rendimento_Codigo_Receita

Alterada. Cada linha passa a representar uma combinação de natureza,
evento, tributo, residência e classificação, com o código de receita e o
período de apuração.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  -------------------------------- ------------------------------ ----------------------------------------
  **Campo**                        **Tipo lógico**                **Descrição / regra**

  **Codigo_Receita**               *código (6)*                   Alterado de código (4) para código (6).
                                                                  Código de receita do DARF, com zeros à
                                                                  esquerda preservados.

  **Evento_Reinf**                 *enumeração {r4010, r4020,     Novo. O evento a que a linha pertence.
                                   r4040, r4080}*                 

  **Tributo**                      *enumeração {irpf, rra, irpj,  Novo. Coluna Tributo das planilhas: irpf
                                   csll, cofins, pis_pasep,       e rra no R-4010; irpj, csll, cofins,
                                   agregado}*                     pis_pasep e agregado no R-4020; irpj nos
                                                                  R-4040 e R-4080.

  **Residencia_Fiscal_Exterior**   *booleano*                     Novo. Verdadeiro para o pagamento a
                                                                  residente ou domiciliado no exterior.

  **Aplica_Classificacao_85**      *enumeração {nao_se_aplica,    Novo, só R-4020. Interpretação a
                                   declarante_classificacao_85,   confirmar, conforme o texto acima.
                                   demais_declarantes}, opcional* 

  **Periodo_Apuracao**             *enumeração {mensal,           Novo. Como o tributo é apurado. O
                                   decendial, semanal, quinzenal, pagamento a residente no exterior é
                                   diario}*                       diário.
  -------------------------------- ------------------------------ ----------------------------------------

6.3. Atividades da CPRB (Tabela 09)

A Tabela 09 lista as atividades, produtos e serviços sujeitos à
contribuição previdenciária sobre a receita bruta, com alíquota, código
de receita e vigência: cerca de 276 códigos e 1.106 linhas de vigência.
Como a alíquota muda por ano (por exemplo, a atividade de TI e TIC passa
de 4,5% a 3,6%, 2,7% e 1,8% entre 2018 e 2027), cada linha de vigência é
uma versão da atividade. Alguns códigos são o próprio NCM do produto,
com 8 dígitos.

Cad_Cprb_Atividade

Nova. Tabela 09 da Reinf.

*Vigência: sim --- a alíquota e o código de receita mudam por lei; cada
mudança é uma versão.*

  ----------------------- ------------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**                 **Descrição / regra**

  **ID_Cprb_Atividade**   *identificador*                 ---

  **Codigo**              *código (8) --- identidade*     codAtivEcon.

  **Descricao**           *texto*                         ---

  **ID_Nomenclatura**     *referência                     Preenchido quando a linha da tabela traz
                          (Cad_Nomenclatura_Mercadoria,   o NCM.
                          opcional)*                      

  **Aliquota**            *número*                        Percentual da CPRB para a vigência.

  **Codigo_Receita**      *código (6)*                    Código de receita da contribuição.

  **Vigencia_Inicio**     *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**        *data*                          Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**     *texto, opcional*               Por que esta versão foi criada.
  ----------------------- ------------------------------- ----------------------------------------

7\. Origem --- Contribuição Previdenciária (R-2010 a R-2060 e R-3010)

A série R-2000 declara a contribuição previdenciária que a empresa
retém, sofre ou deve por atividades específicas. Cada evento é montado a
partir de fatos que o ERP conhece pelas notas fiscais, pelas retenções e
pela apuração. As entidades desta seção são esses fatos, no nível de
detalhe que o leiaute pede. Os totais do cabeçalho de cada evento
(vlrTotalBruto, vlrTotalBaseRet, vlrTotalRetPrinc e semelhantes) são
somas dos fatos e não são guardados: o evento os recalcula no momento da
montagem.

7.1. Serviços com retenção de INSS (R-2010 e R-2020)

O R-2010 declara o serviço tomado com cessão de mão de obra ou
empreitada, e o R-2020 o serviço prestado; os dois são espelhos. A
retenção é de 11% da base, ou de 3,5% quando o prestador é contribuinte
da CPRB, e há um adicional sobre os serviços prestados por segurados em
condições especiais (4% sobre os de 15 anos, 3% sobre os de 20 e 2%
sobre os de 25). Hoje o dicionário registra a retenção por baixa de
título, com o tipo de serviço e o CNO. A Reinf exige o dado por nota
fiscal, na competência de emissão, e por tipo de serviço dentro da nota,
com base, retenção principal, adicional, retenção da subcontratada e o
valor não retido por decisão. Os percentuais são parâmetros com vigência
do motor de regras, não constantes.

A nota fiscal fornece série, número, data de emissão e valor bruto. A
série da nota de entrada e da de saída hoje tem no máximo 3 caracteres,
e o campo serie da Reinf aceita até 5 (série da nota fiscal, da fatura
ou do Recibo Provisório de Serviço): a consolidação amplia Serie para
até 5 nas duas notas (seção 12).

Mov_Reinf_Servico_Previdenciario

Nova. Uma nota fiscal de serviço sujeita à retenção previdenciária, no
sentido tomado (R-2010, nota de entrada) ou prestado (R-2020, nota de
saída).

*Vigência: não --- é um fato ligado à nota; uma correção altera o
registro antes do envio, e depois do envio gera retificação do evento.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **ID_Servico_Previdenciario**     *identificador*             ---

  **Sentido**                       *enumeração {tomado,        ---
                                    prestado}*                  

  **ID_Nota_Fiscal_Entrada**        *referência                 Obrigatório e exclusivo no sentido
                                    (Mov_Nota_Fiscal_Entrada,   tomado.
                                    opcional)*                  

  **ID_Nota_Fiscal_Saida**          *referência                 Obrigatório e exclusivo no sentido
                                    (Mov_Nota_Fiscal_Saida,     prestado.
                                    opcional)*                  

  **ID_Filial**                     *referência (Cad_Filial)*   O estabelecimento contratante
                                                                (ideEstabObra, R-2010) ou prestador
                                                                (ideEstabPrest, R-2020). Não pode ser o
                                                                próprio prestador ou tomador da nota.

  **ID_Participante_Contraparte**   *referência                 O prestador (cnpjPrestador, R-2010) ou o
                                    (Cad_Participante)*         tomador (R-2020). No R-2010 não pode
                                                                pertencer ao declarante.

  **Indicador_Obra**                *enumeração {nao_e_obra,    indObra, valores 0 a 2. No R-2010,
                                    empreitada_total,           nao_e_obra usa o CNPJ do declarante como
                                    empreitada_parcial}*        estabelecimento; empreitada_total exige
                                                                um CNO de propriedade do prestador;
                                                                empreitada_parcial, um CNO do
                                                                declarante.

  **Cno**                           *código (30), opcional*     Cadastro Nacional de Obras. Obrigatório
                                                                quando Indicador_Obra não é nao_e_obra e
                                                                o estabelecimento ou tomador é
                                                                identificado por CNO.

  **Prestador_Contribuinte_Cprb**   *booleano, opcional*        indCPRB, só no sentido tomado.
                                                                Verdadeiro reduz a retenção de 11% para
                                                                3,5%. Vem do cadastro do prestador
                                                                quando ele é participante do grupo;
                                                                senão é informado.

  **Competencia_Apuracao**          *competência*               Calculado e armazenado: mês da data de
                                                                emissão da nota (perApur). O evento
                                                                inclui só as notas do mês.

  **Observacao**                    *texto (250), opcional*     obs da nota no evento.
  --------------------------------- --------------------------- ----------------------------------------

Mov_Reinf_Servico_Previdenciario_Tipo

Nova. Um tipo de serviço dentro da nota (infoTpServ, de 1 a 9 por nota),
com a base, a retenção e o adicional.

*Vigência: não --- é um fato ligado à nota.*

  ---------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                       **Descrição / regra**

  **ID_Servico_Tipo**                *identificador*                       ---

  **ID_Servico_Previdenciario**      *referência                           ---
                                     (Mov_Reinf_Servico_Previdenciario)*   

  **ID_Tipo_Servico**                *referência (Cad_Classe_Sistema,      tpServico, Tabela 06.
                                     domínio = tipo_servico_reinf)*        

  **Valor_Base_Retencao**            *número*                              vlrBaseRet.

  **Valor_Retencao**                 *número*                              vlrRetencao: 11% ou 3,5% da base, e
                                                                           nunca mais que 11%.

  **Valor_Retencao_Subcontratada**   *número, opcional*                    vlrRetSub. Não pode ser maior que
                                                                           Valor_Retencao.

  **Valor_Nao_Retido_Principal**     *número, opcional*                    vlrNRetPrinc: a retenção principal que
                                                                           deixou de ser feita, ou foi depositada
                                                                           em juízo, por decisão. A decisão fica em
                                                                           Mov_Reinf_Suspensao.

  **Valor_Servicos_15**              *número, opcional*                    vlrServicos15: serviços de segurados que
                                                                           dão aposentadoria especial aos 15 anos.

  **Valor_Servicos_20**              *número, opcional*                    vlrServicos20.

  **Valor_Servicos_25**              *número, opcional*                    vlrServicos25. A soma dos três não pode
                                                                           ser maior que Valor_Base_Retencao.

  **Valor_Adicional**                *número, opcional*                    vlrAdicional: 4% do de 15 anos mais 3%
                                                                           do de 20 mais 2% do de 25.

  **Valor_Nao_Retido_Adicional**     *número, opcional*                    vlrNRetAdic.
  ---------------------------------- ------------------------------------- ----------------------------------------

7.2. Recursos de associação desportiva (R-2030 e R-2040)

O R-2030 é enviado pela associação desportiva que mantém equipe de
futebol profissional e declara os recursos que recebeu de empresas a
título de patrocínio, licenciamento de marcas, publicidade, propaganda e
transmissão de espetáculos, com a retenção que essas empresas fizeram. O
R-2040 é o espelho, enviado pela empresa que repassou. Os dois têm a
mesma forma e por isso são uma entidade só, com o sentido. Uma empresa
domiciliada no exterior e sem CNPJ (recEmprExt e nmEmprExt do R-2030) é
participante estrangeiro; não há campo próprio.

Mov_Reinf_Repasse_Associacao_Desportiva

Nova. Um repasse de recurso de ou para associação desportiva que mantém
equipe de futebol profissional.

*Vigência: não --- é um fato.*

  --------------------------------- -------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                  **Descrição / regra**

  **ID_Repasse_Associacao**         *identificador*                  ---

  **Sentido**                       *enumeração {recebido,           recebido alimenta o R-2030; repassado, o
                                    repassado}*                      R-2040.

  **ID_Filial**                     *referência (Cad_Filial)*        O estabelecimento que recebeu (R-2030)
                                                                     ou repassou (R-2040).

  **ID_Participante_Contraparte**   *referência (Cad_Participante)*  A empresa que repassou o recurso
                                                                     (cnpjOrigRecurso, R-2030) ou a
                                                                     associação desportiva que o recebeu
                                                                     (cnpjAssocDesp, R-2040).

  **Competencia_Apuracao**          *competência*                    Calculado e armazenado a partir da data
                                                                     do recurso.

  **Tipo_Repasse**                  *enumeração {patrocinio,         tpRepasse, valores 1 a 5.
                                    licenciamento_marcas_simbolos,   
                                    publicidade, propaganda,         
                                    transmissao_espetaculos}*        

  **Descricao**                     *texto (20)*                     descRecurso.

  **Valor_Bruto**                   *número*                         vlrBruto.

  **Valor_Retencao**                *número*                         vlrRetApur: contribuição previdenciária
                                                                     retida. O que deixou de ser retido por
                                                                     decisão vai em Mov_Reinf_Suspensao.
  --------------------------------- -------------------------------- ----------------------------------------

7.3. Comercialização da produção (R-2050)

O produtor rural pessoa jurídica e a agroindústria declaram a receita
bruta da comercialização da produção, por tipo (produção própria,
produção isenta da Lei 13.606/2018, venda a entidade do Programa de
Aquisição de Alimentos e mercado externo), e a contribuição
previdenciária, o RAT e o Senar que dela resultam. A origem é o item da
nota de saída, que ganha o tipo de comercialização (seção 12). As
alíquotas de CP, RAT e Senar são parâmetros com vigência.

Mov_Reinf_Comercializacao_Producao

Nova. A apuração mensal de um estabelecimento (R-2050). É recalculada a
partir dos itens de saída marcados e fica travada com o fechamento do
bloco reinf_previdenciario.

*Vigência: não --- é um fato mensal; uma correção gera retificação do
evento.*

  --------------------------------------- ----------------- ----------------------------------------
  **Campo**                               **Tipo lógico**   **Descrição / regra**

  **ID_Comercializacao_Producao**         *identificador*   ---

  **ID_Filial**                           *referência       O estabelecimento que comercializou a
                                          (Cad_Filial)*     produção (CNPJ).

  **Competencia_Apuracao**                *competência*     ---

  **Valor_Receita_Bruta_Total**           *número*          Calculado e armazenado: soma dos valores
                                                            por tipo (vlrRecBrutaTotal).

  **Valor_Contribuicao_Previdenciaria**   *número*          Calculado e armazenado (vlrCPApur).

  **Valor_Rat**                           *número*          Calculado e armazenado (vlrRatApur, o
                                                            GILRAT).

  **Valor_Senar**                         *número*          Calculado e armazenado (vlrSenarApur).
  --------------------------------------- ----------------- ----------------------------------------

Mov_Reinf_Comercializacao_Producao_Tipo

Nova. A receita bruta da comercialização por tipo (tipoCom, de 1 a 4 por
estabelecimento e mês).

*Vigência: não --- é um fato.*

  --------------------------------- --------------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                         **Descrição / regra**

  **ID_Comercializacao_Tipo**       *identificador*                         ---

  **ID_Comercializacao_Producao**   *referência                             ---
                                    (Mov_Reinf_Comercializacao_Producao)*   

  **Tipo_Comercializacao**          *enumeração {producao_propria,          indCom, valores 1, 7, 8 e 9.
                                    producao_isenta_lei_13606,              
                                    entidade_paa, mercado_externo}*         

  **Valor_Receita_Bruta**           *número*                                vlrRecBruta.
  --------------------------------- --------------------------------------- ----------------------------------------

7.4. Aquisição de produção rural (R-2055)

Quem adquire produção rural de produtor pessoa física ou segurado
especial, ou de produtor pessoa jurídica no caso de entidade executora
do PAA, desconta e declara a contribuição previdenciária, o RAT e o
Senar. O leiaute agrupa por produtor e por tipo de aquisição; o fato é
gravado por nota e por tipo, e o evento soma. A origem é a nota de
entrada do produtor.

Mov_Reinf_Aquisicao_Producao

Nova. Uma aquisição de produção rural, por nota e por tipo (detAquis).

*Vigência: não --- é um fato.*

  ------------------------------ ----------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**               **Descrição / regra**

  **ID_Aquisicao_Producao**      *identificador*               ---

  **ID_Nota_Fiscal_Entrada**     *referência                   A nota de entrada do produtor, quando
                                 (Mov_Nota_Fiscal_Entrada,     existe.
                                 opcional)*                    

  **ID_Filial**                  *referência (Cad_Filial)*     O estabelecimento adquirente (CNPJ).

  **ID_Participante_Produtor**   *referência                   O produtor rural, pessoa física ou
                                 (Cad_Participante)*           jurídica (CPF ou CNPJ).

  **Opcao_Contribuicao_Folha**   *booleano, opcional*          indOpcCP: o produtor optou pela
                                                               contribuição sobre a folha; vazio
                                                               significa comercialização. Copiado do
                                                               S-1000 do produtor quando ele é do
                                                               grupo; senão é informado.

  **Competencia_Apuracao**       *competência*                 ---

  **Tipo_Aquisicao**             *enumeração                   indAquis, valores 1 a 7. Produtor pessoa
                                 {pf_ou_segurado_especial,     jurídica só aceita pj_por_entidade_paa e
                                 pf_por_entidade_paa,          pj_por_entidade_paa_isenta; pessoa
                                 pj_por_entidade_paa,          física ou segurado especial aceita os
                                 pf_isenta_lei_13606,          demais. Declarante pessoa física só
                                 pf_por_entidade_paa_isenta,   aceita pf_ou_segurado_especial,
                                 pj_por_entidade_paa_isenta,   pf_isenta_lei_13606 e pf_exportacao.
                                 pf_exportacao}*               

  **Valor_Bruto**                *número*                      vlrBruto.

  **Valor_Cp_Descontada**        *número*                      vlrCPDescPR.

  **Valor_Rat_Descontada**       *número*                      vlrRatDescPR.

  **Valor_Senar_Descontada**     *número*                      vlrSenarDesc. O que deixou de ser
                                                               descontado por processo vai em
                                                               Mov_Reinf_Suspensao.
  ------------------------------ ----------------------------- ----------------------------------------

7.5. Contribuição previdenciária sobre a receita bruta (R-2060)

A empresa desonerada declara, por estabelecimento, a receita bruta de
cada atividade da Tabela 09, as exclusões e adições, a base e a CPRB
apurada, mais os ajustes de redução e de acréscimo. A receita vem dos
itens de nota de saída cujo produto ou serviço aponta uma atividade da
tabela; para isso Cad_Produto_Servico ganha ID_Cprb_Atividade (seção
12).

Mov_Reinf_Cprb_Apuracao

Nova. A apuração da CPRB de uma atividade, num estabelecimento e mês
(tipoCod).

*Vigência: não --- é um fato mensal.*

  ----------------------------- ----------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**         **Descrição / regra**

  **ID_Cprb_Apuracao**          *identificador*         ---

  **ID_Filial**                 *referência             ---
                                (Cad_Filial)*           

  **Competencia_Apuracao**      *competência*           ---

  **ID_Cprb_Atividade**         *referência             codAtivEcon.
                                (Cad_Cprb_Atividade)*   

  **Valor_Receita_Atividade**   *número*                vlrRecBrutaAtiv.

  **Valor_Exclusoes**           *número*                vlrExcRecBruta.

  **Valor_Adicoes**             *número*                vlrAdicRecBruta.

  **Valor_Base_Calculo**        *número*                Calculado e armazenado: receita menos
                                                        exclusões mais adições (vlrBcCPRB).

  **Valor_Cprb_Apurada**        *número, opcional*      Calculado e armazenado: base vezes a
                                                        alíquota vigente da atividade
                                                        (vlrCPRBapur).
  ----------------------------- ----------------------- ----------------------------------------

Mov_Reinf_Cprb_Ajuste

Nova. Um ajuste de redução ou de acréscimo da CPRB (tipoAjuste).

*Vigência: não --- é um fato.*

  ---------------------- ---------------------------- ----------------------------------------
  **Campo**              **Tipo lógico**              **Descrição / regra**

  **ID_Cprb_Ajuste**     *identificador*              ---

  **ID_Cprb_Apuracao**   *referência                  ---
                         (Mov_Reinf_Cprb_Apuracao)*   

  **Tipo_Ajuste**        *enumeração {reducao,        tpAjuste, valores 0 e 1.
                         acrescimo}*                  

  **ID_Codigo_Ajuste**   *referência                  codAjuste, 11 códigos.
                         (Cad_Classe_Sistema, domínio 
                         = codigo_ajuste_cprb)*       

  **Valor_Ajuste**       *número*                     vlrAjuste.

  **Descricao**          *texto (20)*                 descAjuste.

  **Mes_Referencia**     *competência*                dtAjuste: o mês do ajuste, que pode ser
                                                      diferente do mês do evento.
  ---------------------- ---------------------------- ----------------------------------------

7.6. Receita de espetáculos desportivos (R-3010)

O R-3010 tem uma particularidade: o período é uma data, a do espetáculo,
e não um mês. O promotor declara os boletins do espetáculo, a receita de
ingressos e as outras receitas, e a contribuição sobre a receita bruta.
O clube mandante e o visitante são participantes (o visitante pode ser
só um nome). O R-3010 não entra no fechamento do R-2099.

Mov_Reinf_Espetaculo

Nova. Os totais de um espetáculo desportivo declarado por um
estabelecimento promotor, numa data (receitaTotal).

*Vigência: não --- é um fato por data.*

  --------------------------------------- ----------------- ----------------------------------------
  **Campo**                               **Tipo lógico**   **Descrição / regra**

  **ID_Espetaculo**                       *identificador*   ---

  **ID_Filial**                           *referência       O estabelecimento promotor (CNPJ).
                                          (Cad_Filial)*     

  **Data_Apuracao**                       *data*            dtApuracao: a data de realização do
                                                            espetáculo. Não pode ser futura.

  **Valor_Receita_Bruta_Total**           *número*          Calculado e armazenado: soma dos
                                                            ingressos e das outras receitas de todos
                                                            os boletins (vlrReceitaTotal).

  **Valor_Contribuicao_Previdenciaria**   *número*          Calculado e armazenado (vlrCP).

  **Valor_Receita_Clubes**                *número*          vlrReceitaClubes: a parte da receita
                                                            destinada aos clubes participantes.

  **Valor_Retido_Parcelamento**           *número*          vlrRetParc: valor retido do clube para
                                                            amortizar o parcelamento especial da Lei
                                                            8.641/1993. Zero quando não há retenção.
  --------------------------------------- ----------------- ----------------------------------------

Mov_Reinf_Espetaculo_Boletim

Nova. Um boletim do espetáculo (de 1 em diante por espetáculo).

*Vigência: não --- é um fato.*

  ------------------------------- ------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**           **Descrição / regra**

  **ID_Boletim**                  *identificador*           ---

  **ID_Espetaculo**               *referência               ---
                                  (Mov_Reinf_Espetaculo)*   

  **Numero_Boletim**              *código (7)*              nrBoletim. Não pode repetir.

  **Tipo_Competicao**             *enumeração {oficial,     tpCompeticao.
                                  nao_oficial}*             

  **Categoria_Evento**            *enumeração               categEvento.
                                  {internacional,           
                                  interestadual, estadual,  
                                  local}*                   

  **Modalidade**                  *texto (100)*             modDesportiva.

  **Nome_Competicao**             *texto (100)*             nomeCompeticao.

  **ID_Participante_Mandante**    *referência               cnpjMandante.
                                  (Cad_Participante)*       

  **ID_Participante_Visitante**   *referência               cnpjVisitante.
                                  (Cad_Participante,        
                                  opcional)*                

  **Nome_Visitante**              *texto (80), opcional*    nomeVisitante. Obrigatório quando não há
                                                            participante visitante.

  **Praca_Desportiva**            *texto (100)*             pracaDesportiva.

  **ID_Estado**                   *referência (Cad_Estado)* uf.

  **ID_Municipio**                *referência               codMunic.
                                  (Cad_Municipio,           
                                  opcional)*                

  **Quantidade_Pagantes**         *número*                  qtdePagantes.

  **Quantidade_Nao_Pagantes**     *número*                  qtdeNaoPagantes.
  ------------------------------- ------------------------- ----------------------------------------

Mov_Reinf_Espetaculo_Ingresso

Nova. A receita de um tipo de ingresso num boletim (receitaIngressos,
até 999).

*Vigência: não --- é um fato.*

  ------------------------------- --------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                   **Descrição / regra**

  **ID_Ingresso**                 *identificador*                   ---

  **ID_Boletim**                  *referência                       ---
                                  (Mov_Reinf_Espetaculo_Boletim)*   

  **Tipo_Ingresso**               *enumeração {arquibancada, geral, tpIngresso.
                                  cadeiras, camarote}*              

  **Descricao**                   *texto (30)*                      descIngr.

  **Quantidade_Colocada_Venda**   *número*                          qtdeIngrVenda.

  **Quantidade_Vendida**          *número*                          qtdeIngrVendidos. Não pode passar da
                                                                    quantidade colocada à venda.

  **Quantidade_Devolvida**        *número*                          qtdeIngrDev. Não pode passar da
                                                                    quantidade vendida.

  **Preco_Individual**            *número*                          precoIndiv.

  **Valor_Total**                 *número*                          Calculado e armazenado: quantidade
                                                                    vendida vezes o preço (vlrTotal).
  ------------------------------- --------------------------------- ----------------------------------------

Mov_Reinf_Espetaculo_Outra_Receita

Nova. Uma receita do boletim que não é ingresso (outrasReceitas, até
999).

*Vigência: não --- é um fato.*

  ---------------------- --------------------------------- ----------------------------------------
  **Campo**              **Tipo lógico**                   **Descrição / regra**

  **ID_Outra_Receita**   *identificador*                   ---

  **ID_Boletim**         *referência                       ---
                         (Mov_Reinf_Espetaculo_Boletim)*   

  **Tipo_Receita**       *enumeração {transmissao,         tpReceita.
                         propaganda, publicidade, sorteio, 
                         outros}*                          

  **Valor_Receita**      *número*                          vlrReceita.

  **Descricao**          *texto (20)*                      descReceita.
  ---------------------- --------------------------------- ----------------------------------------

8\. Origem --- Retenções na Fonte (R-4010, R-4020, R-4040 e R-4080)

Desde 2023, com a extinção da DIRF, a Reinf recebe os pagamentos e
créditos com retenção de imposto de renda, CSLL, COFINS e PIS/Pasep: o
R-4010 para beneficiário pessoa física, o R-4020 para pessoa jurídica, o
R-4040 para beneficiário não identificado e o R-4080 para a retenção
sofrida no recebimento. O dicionário já tem Mov_Titulo_Retencao, uma
linha por baixa e por tributo, com natureza do rendimento, base,
alíquota, código de receita e data do fato gerador. O que falta é o fato
gerador do rendimento como um todo (quem recebeu, em que natureza, com
quais deduções e isenções, se veio de decisão judicial ou do exterior),
porque a retenção sozinha não carrega isso. Nasce Mov_Reinf_Rendimento,
e cada Mov_Titulo_Retencao passa a apontar o rendimento a que pertence
(seção 12).

Uma premissa que precisa de confirmação: o leiaute não diz quando o
R-4010 substitui o eSocial. A natureza 10001 (trabalho com vínculo
empregatício) e a 10002 (sem vínculo) existem na Tabela 01, e o sistema
parte de que o rendimento já declarado no eSocial (S-1200, S-1210,
S-2500 e S-2501) não gera Mov_Reinf_Rendimento. Isto vai para os pontos
em aberto.

Mov_Reinf_Rendimento

Nova. O fato gerador de um rendimento pago, creditado, empregado,
remetido ou recebido, por natureza e por data. Um rendimento gera de
zero a várias retenções (Mov_Titulo_Retencao) e, no R-4010, os filhos de
dedução, isenção, decisão judicial, exterior e plano de saúde. Sem
participante, o rendimento é de beneficiário não identificado (R-4040).

*Vigência: não --- é um fato ligado ao pagamento; uma correção altera o
registro antes do envio e gera retificação depois.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Rendimento**                 *identificador*                    ---

  **Sentido**                       *enumeração {pago_ou_creditado,    pago_ou_creditado alimenta o R-4010, o
                                    recebido_com_retencao}*            R-4020 e o R-4040;
                                                                       recebido_com_retencao, o R-4080.

  **ID_Filial**                     *referência (Cad_Filial)*          O estabelecimento declarante (ideEstab).

  **ID_Participante_Contraparte**   *referência (Cad_Participante,     O beneficiário (cpfBenef ou cnpjBenef)
                                    opcional)*                         quando o sentido é pago_ou_creditado; a
                                                                       fonte pagadora (cnpjFont) quando é
                                                                       recebido_com_retencao. Vazio só para
                                                                       natureza do grupo 19 (beneficiário não
                                                                       identificado). O beneficiário no
                                                                       exterior, sem CPF ou CNPJ, é
                                                                       participante estrangeiro; o nome vem do
                                                                       participante.

  **ID_Baixa**                      *referência (Mov_Titulo_Baixa,     A baixa que pagou ou recebeu. Vazio para
                                    opcional)*                         o crédito sem baixa (por exemplo, o
                                                                       R-4040).

  **ID_Natureza_Rendimento**        *referência                        natRend, Tabela 01. Tem de admitir o
                                    (Cad_Natureza_Rendimento)*         declarante, o beneficiário e o evento
                                                                       (seção 6.1).

  **Data_Fato_Gerador**             *data*                             dtFG. No R-4010, quando o rendimento é
                                                                       não tributável, a data do pagamento.

  **Competencia_Rendimento**        *competência, opcional*            compFP. Só para as naturezas do grupo 10
                                                                       ou que aceitam 13º. É AAAA (só o ano)
                                                                       quando Decimo_Terceiro é verdadeiro e
                                                                       AAAA-MM nos demais casos. Não pode ser
                                                                       futura.

  **Decimo_Terceiro**               *booleano*                         indDecTerc. Só para naturezas que
                                                                       aceitam 13º.

  **Decisao_Judicial**              *booleano, opcional*               indJud: rendimento que não é RRA e vem
                                                                       de decisão judicial. Obrigatório para as
                                                                       naturezas 11001, 11002, 11003 e 11006.
                                                                       Quando verdadeiro, o RRA fica vazio.

  **ID_Entidade_Ligada**            *referência                        nrInscFciScp: o fundo, clube de
                                    (Cad_Entidade_Ligada_Reinf,        investimento ou SCP de que o
                                    opcional)*                         beneficiário faz parte. Precisa estar no
                                                                       R-1050. O tipo do vínculo (indFciScp)
                                                                       sai do tipo da entidade: fundo ou clube
                                                                       é 1; SCP é 2.

  **Percentual_Scp**                *número, opcional*                 percSCP: participação do beneficiário na
                                                                       SCP, obrigatório para a natureza 12001
                                                                       com SCP. Até 100.

  **ID_Pais_Residencia_Exterior**   *referência (Cad_Pais, opcional)*  paisResidExt: país de destino da
                                                                       remessa, Tabela 07 (código do Siscomex),
                                                                       exceto o Brasil (105). Vazio para
                                                                       pagamento feito no Brasil.

  **Isencao_Imunidade**             *enumeração {nao_se_aplica,        isenImun do R-4020, valores 2 e 3. Só é
                                    educacao_assistencia_art_12,       aceito de declarante federal com
                                    filantropica_recreativa_art_15},   Vinculada_Uniao verdadeiro.
                                    opcional*                          

  **Data_Escrituracao_Contabil**    *data, opcional*                   dtEscrCont: data da escrituração
                                                                       contábil dos juros sobre capital
                                                                       próprio. Obrigatório para a natureza
                                                                       12052 e igual ou anterior ao período de
                                                                       apuração.

  **Valor_Bruto**                   *número, opcional*                 vlrRendBruto (R-4010) ou vlrBruto
                                                                       (R-4020 e R-4080).

  **Valor_Tributavel**              *número, opcional*                 vlrRendTrib do R-4010. A base e o valor
                                                                       retido de cada tributo ficam nas linhas
                                                                       de Mov_Titulo_Retencao.

  **Valor_Liquido**                 *número, opcional*                 vlrLiq do R-4040.

  **Observacao**                    *texto (200), opcional*            observ. No R-4040 é a descrição do
                                                                       pagamento (descr), obrigatória.
  --------------------------------- ---------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Deducao

Nova. Uma dedução do rendimento tributável (detDed, até 25 por
rendimento). Só no R-4010.

*Vigência: não --- é um fato.*

  ------------------------------------------ -------------------------------- -------------------------------------------
  **Campo**                                  **Tipo lógico**                  **Descrição / regra**

  **ID_Deducao**                             *identificador*                  ---

  **ID_Rendimento**                          *referência                      ---
                                             (Mov_Reinf_Rendimento)*          

  **Tipo_Deducao**                           *enumeração                      indTpDeducao, valores 1, 2, 3, 4, 5, 7 e 8.
                                             {previdencia_oficial,            Tem de constar entre os tipos permitidos da
                                             previdencia_privada, fapi,       natureza
                                             funpresp, pensao_alimenticia,    (Cad_Natureza_Rendimento_Tipo_Permitido).
                                             dependentes,                     
                                             desconto_simplificado_mensal}*   

  **Valor_Deducao**                          *número*                         vlrDeducao.

  **ID_Participante_Entidade_Previdencia**   *referência (Cad_Participante,   nrInscPrevComp: a entidade de previdência
                                             opcional)*                       complementar, quando há. O indicador
                                                                              infoEntid sai da existência do campo.

  **Valor_Patrocinio_Funpresp**              *número, opcional*               vlrPatrocFunp: contribuição do ente público
                                                                              patrocinador da Funpresp.
  ------------------------------------------ -------------------------------- -------------------------------------------

Mov_Reinf_Rendimento_Deducao_Beneficiario

Nova. O beneficiário de uma dedução por dependente ou por pensão
alimentícia (benefPen, até 99).

*Vigência: não --- é um fato.*

  ----------------------------- --------------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**                   **Descrição / regra**

  **ID_Deducao_Beneficiario**   *identificador*                   ---

  **ID_Deducao**                *referência                       ---
                                (Mov_Reinf_Rendimento_Deducao)*   

  **ID_Dependente**             *referência                       cpfDep: o dependente ou o beneficiário
                                (Cad_Participante_Dependente)*    da pensão. O CPF é obrigatório para este
                                                                  uso.

  **Valor_Deducao**             *número*                          vlrDepen.
  ----------------------------- --------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Isento

Nova. Um rendimento isento ou não tributável (rendIsento, até 25). Só no
R-4010.

*Vigência: não --- é um fato.*

  ------------------- ----------------------------------------- ----------------------------------------
  **Campo**           **Tipo lógico**                           **Descrição / regra**

  **ID_Isento**       *identificador*                           ---

  **ID_Rendimento**   *referência (Mov_Reinf_Rendimento)*       ---

  **Tipo_Isencao**    *enumeração {parcela_isenta_65_anos,      tpIsencao, valores 1 a 8, 10, 11 e 99.
                      diaria_viagem, indenizacao_rescisao,      Tem de constar entre os tipos permitidos
                      abono_pecuniario,                         da natureza.
                      titular_socio_microempresa,               
                      molestia_grave_ou_acidente,               
                      complementacao_aposentadoria_1989_1995,   
                      ajuda_custo, juros_mora_remuneracao,      
                      resgate_previdencia_molestia_grave,       
                      outros}*                                  

  **Valor_Isento**    *número*                                  vlrIsento.

  **Descricao**       *texto (100), opcional*                   descRendimento. Obrigatório quando o
                                                                tipo é outros.

  **Data_Laudo**      *data, opcional*                          dtLaudo: data da moléstia grave
                                                                atribuída pelo laudo, para
                                                                molestia_grave_ou_acidente e
                                                                resgate_previdencia_molestia_grave.
  ------------------- ----------------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Judicial

Nova. As informações complementares de rendimento recebido
acumuladamente (infoRRA, só no R-4010) ou decorrente de decisão judicial
(infoProcJud, no R-4010 e no R-4020).

*Vigência: não --- é um fato.*

  ------------------------------------ ------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**           **Descrição / regra**

  **ID_Judicial**                      *identificador*           ---

  **ID_Rendimento**                    *referência               ---
                                       (Mov_Reinf_Rendimento)*   

  **Tipo_Informacao**                  *enumeração {rra,         rra alimenta infoRRA; decisao_judicial,
                                       decisao_judicial}*        infoProcJud.

  **Tipo_Processo**                    *enumeração               tpProcRRA, valores 1 a 3, só para rra.
                                       {administrativo,          Para decisao_judicial o processo é
                                       judicial, sem_processo}*  sempre judicial.

  **ID_Processo**                      *referência               nrProcRRA ou nrProc. Obrigatório quando
                                       (Cad_Processo, opcional)* judicial. O número só admite letras
                                                                 maiúsculas e dígitos e não pode ser só
                                                                 de letras.

  **Origem_Recurso**                   *enumeração               indOrigRec. terceiros significa que o
                                       {proprio_declarante,      declarante é a instituição financeira
                                       terceiros}*               que repassa o valor; só admitido para
                                                                 declarante do grupo 1 ou 2 da tabela de
                                                                 naturezas jurídicas. Para RRA de
                                                                 processo administrativo ou sem processo,
                                                                 só proprio_declarante.

  **ID_Participante_Origem_Recurso**   *referência               cnpjOrigRecurso: a empresa que repassou
                                       (Cad_Participante,        os recursos. Exclusivo quando a origem é
                                       opcional)*                terceiros.

  **Descricao**                        *texto (50), opcional*    descRRA ou desc. Ao menos 4 caracteres,
                                                                 com uma letra.

  **Quantidade_Meses_Rra**             *número, opcional*        qtdMesesRRA, com uma casa decimal. Só
                                                                 para rra.

  **Valor_Despesa_Custas**             *número, opcional*        vlrDespCustas (despProcJud).

  **Valor_Despesa_Advogados**          *número, opcional*        vlrDespAdvogados.
  ------------------------------------ ------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Judicial_Advogado

Nova. Um advogado das despesas do processo (ideAdv, até 99).

*Vigência: não --- é um fato.*

  ------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                    **Descrição / regra**

  **ID_Judicial_Advogado**       *identificador*                    ---

  **ID_Judicial**                *referência                        ---
                                 (Mov_Reinf_Rendimento_Judicial)*   

  **ID_Participante_Advogado**   *referência (Cad_Participante)*    tpInscAdv e nrInscAdv: CPF ou CNPJ do
                                                                    advogado.

  **Valor_Advogado**             *número, opcional*                 vlrAdv.
  ------------------------------ ---------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Exterior

Nova. As informações de pagamento a residente ou domiciliado no exterior
(infoPgtoExt), um por rendimento. O endereço do beneficiário sai do
endereço do participante (Cad_Participante_Endereco), que já tem cidade,
região e código postal do exterior.

*Vigência: não --- é um fato.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Rendimento_Exterior**        *identificador*                    ---

  **ID_Rendimento**                 *referência                        ---
                                    (Mov_Reinf_Rendimento)*            

  **Indicador_Nif**                 *enumeração {com_nif, dispensado,  indNIF, valores 1 a 3.
                                    pais_nao_exige}*                   

  **Numero_Identificacao_Fiscal**   *código (30), opcional*            nifBenef. Obrigatório e exclusivo quando
                                                                       o indicador é com_nif.

  **ID_Relacao_Fonte_Pagadora**     *referência (Cad_Classe_Sistema,   relFontPg, Tabela 03. Só no R-4020.
                                    domínio =                          
                                    relacao_fonte_pagadora_exterior,   
                                    opcional)*                         

  **ID_Forma_Tributacao**           *referência (Cad_Classe_Sistema,   frmTribut, Tabela 02. Códigos de 10 a 30
                                    domínio =                          exigem imposto retido; de 40 a 50 não
                                    forma_tributacao_exterior)*        admitem.

  **ID_Endereco_Beneficiario**      *referência                        endExt.
                                    (Cad_Participante_Endereco,        
                                    opcional)*                         
  --------------------------------- ---------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Plano_Saude

Nova. Uma operadora de plano de saúde coletivo empresarial com dedução
do titular (ideOpSaude, até 99). Só no R-4010.

*Vigência: não --- é um fato.*

  ------------------------------- ------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**           **Descrição / regra**

  **ID_Plano_Saude**              *identificador*           ---

  **ID_Rendimento**               *referência               ---
                                  (Mov_Reinf_Rendimento)*   

  **ID_Participante_Operadora**   *referência               nrInsc: CNPJ da operadora.
                                  (Cad_Participante)*       

  **Registro_Ans**                *código (6), opcional*    regANS.

  **Valor_Saude_Titular**         *número*                  vlrSaude: dedução do titular.
  ------------------------------- ------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Plano_Saude_Dependente

Nova. Um dependente do titular no plano de saúde (infoDependPl, até 99).

*Vigência: não --- é um fato.*

  ------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                       **Descrição / regra**

  **ID_Plano_Saude_Dependente**   *identificador*                       ---

  **ID_Plano_Saude**              *referência                           ---
                                  (Mov_Reinf_Rendimento_Plano_Saude)*   

  **ID_Dependente**               *referência                           cpfDep.
                                  (Cad_Participante_Dependente)*        

  **Valor_Saude**                 *número*                              vlrSaude: dedução do dependente.
  ------------------------------- ------------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Plano_Saude_Reembolso

Nova. Um reembolso de despesa de saúde ao titular ou a um dependente
(infoReemb e infoReembDep, até 99 cada).

*Vigência: não --- é um fato.*

  ------------------------------------- ----------------------------------------------- ----------------------------------------
  **Campo**                             **Tipo lógico**                                 **Descrição / regra**

  **ID_Plano_Saude_Reembolso**          *identificador*                                 ---

  **ID_Plano_Saude**                    *referência (Mov_Reinf_Rendimento_Plano_Saude)* ---

  **ID_Plano_Saude_Dependente**         *referência                                     Vazio quando o reembolso é do titular.
                                        (Mov_Reinf_Rendimento_Plano_Saude_Dependente,   
                                        opcional)*                                      

  **ID_Participante_Prestador**         *referência (Cad_Participante)*                 tpInsc e nrInsc: o prestador de serviços
                                                                                        de assistência à saúde, pessoa física ou
                                                                                        jurídica.

  **Valor_Reembolso**                   *número, opcional*                              vlrReemb: reembolso do período de
                                                                                        apuração.

  **Valor_Reembolso_Anos_Anteriores**   *número, opcional*                              vlrReembAnt.
  ------------------------------------- ----------------------------------------------- ----------------------------------------

9\. Suspensão de Exigibilidade nos Eventos

Quase todos os eventos de fato têm um grupo de processos: retenção que
deixou de ser feita, contribuição com exigibilidade suspensa, depósito
judicial, compensação. As formas variam (o R-2010 informa a retenção
principal e a adicional por processo, o R-2050 a contribuição, o RAT e o
Senar, o R-4010 a base, o valor não retido, o depósito e as compensações
do IRRF, o R-4020 os mesmos para quatro tributos), mas todas ligam um
fato a uma decisão já cadastrada no R-1070 e dizem um valor por tributo.
Uma entidade só as reúne, com o fato de origem identificado por
Origem_Tipo e ID_Origem, o mesmo padrão de referência genérica que o
dicionário usa em outros lugares. As deduções suspensas do R-4010
(dedSusp e benefPen) são filhos dessa linha.

Mov_Reinf_Suspensao

Nova. Um valor de um tributo com exigibilidade suspensa (ou não retido,
ou depositado) por causa de uma decisão, numa linha de fato. Substitui o
par ID_Processo_Suspensao e Valor_Suspenso de Mov_Titulo_Retencao.

*Vigência: não --- é um fato.*

  -------------------------------------- --------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**             **Descrição / regra**

  **ID_Suspensao_Reinf**                 *identificador*             ---

  **Origem_Tipo**                        *enumeração                 Referência genérica de qual fato, entre
                                         {servico_previdenciario,    as seções 7 e 8, a suspensão afeta.
                                         repasse_associacao,         
                                         comercializacao, aquisicao, 
                                         cprb_apuracao, espetaculo,  
                                         rendimento}*                

  **ID_Origem**                          *identificador do registro  Conforme Origem_Tipo.
                                         de origem*                  

  **ID_Processo_Suspensao**              *referência                 A decisão (nrProc, tpProc e codSusp).
                                         (Mov_Processo_Suspensao)*   Precisa estar aceita num R-1070 com
                                                                     vigência que cubra o período.

  **Tributo**                            *enumeração {cp_principal,  Qual tributo ou contribuição a decisão
                                         cp_adicional, rat, senar,   suspende neste fato.
                                         cprb, irrf, csll, cofins,   
                                         pis_pasep}*                 

  **Valor_Base_Suspensa**                *número, opcional*          vlrBaseSuspIR e similares: a base com
                                                                     exigibilidade suspensa.

  **Valor_Suspenso**                     *número, opcional*          O valor que deixou de ser retido ou
                                                                     pago: valorPrinc, valorAdic, vlrNRet,
                                                                     vlrCPSusp, vlrCPNRet, vlrCPRBSusp,
                                                                     vlrNIR e semelhantes.

  **Valor_Deposito_Judicial**            *número, opcional*          vlrDepJud, vlrDepIR e semelhantes. Só
                                                                     quando o processo tem depósito do
                                                                     montante integral (indDeposito
                                                                     verdadeiro no R-1070).

  **Valor_Compensado_Ano_Calendario**    *número, opcional*          vlrCmpAnoCal. Só para IRRF do R-4010 em
                                                                     processo judicial.

  **Valor_Compensado_Anos_Anteriores**   *número, opcional*          vlrCmpAnoAnt.

  **Valor_Rendimento_Suspenso**          *número, opcional*          vlrRendSusp do R-4010.
  -------------------------------------- --------------------------- ----------------------------------------

Mov_Reinf_Suspensao_Deducao

Nova. Uma dedução da base do imposto de renda com exigibilidade suspensa
(dedSusp, até 25). Só no R-4010.

*Vigência: não --- é um fato.*

  ---------------------------- -------------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**                  **Descrição / regra**

  **ID_Suspensao_Deducao**     *identificador*                  ---

  **ID_Suspensao_Reinf**       *referência                      ---
                               (Mov_Reinf_Suspensao)*           

  **Tipo_Deducao**             *enumeração                      indTpDeducao, os mesmos valores de
                               {previdencia_oficial,            Mov_Reinf_Rendimento_Deducao.
                               previdencia_privada, fapi,       
                               funpresp, pensao_alimenticia,    
                               dependentes,                     
                               desconto_simplificado_mensal}*   

  **Valor_Deducao_Suspensa**   *número, opcional*               vlrDedSusp.
  ---------------------------- -------------------------------- ----------------------------------------

Mov_Reinf_Suspensao_Deducao_Beneficiario

Nova. O beneficiário de uma dedução suspensa por dependente ou pensão
alimentícia (benefPen de dedSusp, até 99).

*Vigência: não --- é um fato.*

  ------------------------------- -------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                  **Descrição / regra**

  **ID_Suspensao_Beneficiario**   *identificador*                  ---

  **ID_Suspensao_Deducao**        *referência                      ---
                                  (Mov_Reinf_Suspensao_Deducao)*   

  **ID_Dependente**               *referência                      cpfDep.
                                  (Cad_Participante_Dependente)*   

  **Valor_Deducao_Suspensa**      *número*                         vlrDepenSusp.
  ------------------------------- -------------------------------- ----------------------------------------

10\. Eventos, Lotes e Fechamento

10.1. O evento e a ligação com os fatos

Mov_Reinf_Evento guarda cada evento montado, na mesma forma de
Mov_Esocial_Evento: o XML efetivamente enviado, o resultado da validação
de esquema, o recibo e a ligação com o evento retificado ou excluído.
Uma retificação nasce como evento novo apontando o original. A
identidade do evento (o campo Id e o hash) não pode mudar entre uma
tentativa de envio e a seguinte, porque o Manual 2.8 (item 6) recupera o
recibo de um evento já aceito reenviando o mesmo evento, com o mesmo Id
e o mesmo hash.

Cada evento carrega vários fatos (uma nota, uma retenção, um pagamento).
Mov_Reinf_Evento_Origem liga os dois, e um fato pode aparecer em mais de
um evento ao longo do tempo (o original e as retificações). O
agrupamento dos fatos em eventos segue a chave que o próprio Manual usa
para consultar recibos: no R-2010, estabelecimento, período e prestador;
no R-4010, estabelecimento, beneficiário e identificador de evento
adicional; e assim por diante. O identificador de evento adicional
(ideEvtAdic) existe para o declarante separar em mais de um evento o que
passaria dos limites do leiaute.

Mov_Reinf_Evento

Nova. Um evento da Reinf a transmitir, ou já transmitido, do R-1000 ao
R-4099. Os retornos da Receita (R-9001, R-9005, R-9011 e R-9015) ficam
em Mov_Reinf_Retorno.

*Vigência: não --- é um evento; uma retificação é um novo evento.*

  ------------------------------------ --------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**             **Descrição / regra**

  **ID_Evento_Reinf**                  *identificador*             ---

  **ID_Empresa**                       *referência (Cad_Empresa)*  O contribuinte declarante.

  **ID_Filial**                        *referência (Cad_Filial,    O estabelecimento do evento, quando o
                                       opcional)*                  evento é por estabelecimento.

  **ID_Tipo_Evento**                   *referência                 Tabela 10.
                                       (Cad_Classe_Sistema,        
                                       domínio =                   
                                       tipo_evento_reinf)*         

  **Operacao**                         *enumeração {original,      Nos eventos das séries R-2000, R-3000 e
                                       retificacao, inclusao,      R-4000: original ou retificacao
                                       alteracao, exclusao}*       (indRetif 1 e 2). Nos eventos R-1000,
                                                                   R-1050 e R-1070: inclusao, alteracao ou
                                                                   exclusao. No R-9000: exclusao. Nos
                                                                   fechamentos: original.

  **Periodo_Apuracao**                 *competência, opcional*     perApur.

  **Data_Apuracao**                    *data, opcional*            dtApuracao, só do R-3010.

  **Identificador_Evento_Adicional**   *código (8), opcional*      ideEvtAdic, nos R-4010, R-4020 e R-4040.

  **ID_Natureza_Juridica_Declarada**   *referência                 natJur dos R-4010 e R-4020: só quando a
                                       (Cad_Natureza_Juridica,     natureza jurídica na Receita está
                                       opcional)*                  desatualizada.

  **Identificador_Evento**             *código (36)*               Id: identificação única do evento.

  **Ambiente**                         *enumeração {producao,      tpAmb.
                                       producao_restrita}*         

  **Versao_Processo_Emissao**          *código (20)*               verProc: a versão do Mlegate ERP que
                                                                   montou o evento.

  **Versao_Leiaute**                   *código (10)*               Ex.: 2.1.2b.

  **Xml_Evento**                       *texto, opcional*           O XML efetivamente montado para envio,
                                                                   guardado como registro do que foi
                                                                   transmitido.

  **Hash_Evento**                      *código (60), opcional*     Hash do arquivo enviado.

  **Resultado_Validacao_Esquema**      *enumeração {nao_validado,  Evento inválido não passa para em_lote.
                                       valido, invalido}*          

  **Mensagem_Validacao_Esquema**       *texto, opcional*           Erros do esquema, campo a campo, para o
                                                                   usuário corrigir.

  **Data_Hora_Validacao**              *data/hora, opcional*       ---

  **Status**                           *enumeração {pendente,      excluido: um R-9000 aceito apagou o
                                       em_lote, enviado,           evento. retificado: um evento posterior
                                       processando, aceito,        o substituiu.
                                       rejeitado, excluido,        
                                       retificado}*                

  **Numero_Recibo**                    *código (52), opcional*     nrRecibo: preenchido quando Status =
                                                                   aceito.

  **Data_Hora_Envio**                  *data/hora, opcional*       ---

  **ID_Lote_Reinf**                    *referência                 ---
                                       (Mov_Reinf_Lote, opcional)* 

  **ID_Evento_Relacionado**            *referência                 O evento retificado (Operacao =
                                       (Mov_Reinf_Evento,          retificacao) ou o excluído (R-9000).
                                       autorreferência, opcional)* 

  **ID_Certificado**                   *referência                 O certificado que assinou o evento (Fase
                                       (Cad_Certificado_Digital,   8 --- Jurídico).
                                       opcional)*                  
  ------------------------------------ --------------------------- ----------------------------------------

Mov_Reinf_Evento_Origem

Nova. Os fatos, ou os cadastros, que um evento carrega.

*Vigência: não --- é um registro de ligação.*

  ---------------------- ------------------------- ----------------------------------------
  **Campo**              **Tipo lógico**           **Descrição / regra**

  **ID_Evento_Origem**   *identificador*           ---

  **ID_Evento_Reinf**    *referência               ---
                         (Mov_Reinf_Evento)*       

  **Origem_Tipo**        *enumeração               Referência genérica de qual registro
                         {contribuinte_reinf,      entra no evento.
                         entidade_ligada,          
                         processo_suspensao,       
                         servico_previdenciario,   
                         repasse_associacao,       
                         comercializacao,          
                         aquisicao, cprb_apuracao, 
                         espetaculo, rendimento}*  

  **ID_Origem**          *identificador do         Conforme Origem_Tipo.
                         registro de origem*       
  ---------------------- ------------------------- ----------------------------------------

10.2. Exclusão (R-9000)

O R-9000 exclui um evento já aceito das séries R-2000, R-3000 e R-4000
(R-2010 a R-2060, R-3010 e R-4010 a R-4080), informando o tipo, o recibo
e o período. Não tem entidade própria: é um Mov_Reinf_Evento com
Operacao = exclusao e ID_Evento_Relacionado apontando o excluído, que
passa a Status = excluido quando o R-9000 é aceito. A exclusão de linhas
dos cadastros R-1000, R-1050 e R-1070 é feita dentro do próprio evento,
com Operacao = exclusao.

10.3. Lote de envio

O envio é sempre assíncrono: o lote é recebido, a Receita devolve um
protocolo e o resultado é consultado depois. O lote tem no máximo 50
eventos e 54 MB (acima disso a resposta é HTTP 413). O código de
resposta do envio é 1 (em processamento), 7 (lote não recebido por
ocorrências a corrigir) ou 99 (erro interno); o da consulta é 1 (ainda
em processamento), 2 (processado sem ocorrências), 3 (processado com
ocorrências em algum evento), 8 (a consulta tem ocorrências), 9 (lote
não encontrado) ou 99. Consultas em excesso recebem HTTP 429 e podem ser
tratadas como uso abusivo; o sistema espaça as consultas.

Mov_Reinf_Lote

Nova. Um lote de eventos enviado à Reinf.

*Vigência: não --- é um registro de envio.*

  ------------------------------- ----------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**               **Descrição / regra**

  **ID_Lote_Reinf**               *identificador*               ---

  **ID_Empresa**                  *referência (Cad_Empresa)*    ---

  **Ambiente**                    *enumeração {producao,        ---
                                  producao_restrita}*           

  **Data_Hora_Envio**             *data/hora, opcional*         ---

  **Quantidade_Eventos**          *número*                      Até 50.

  **Tamanho_Bytes**               *número*                      Até 54 MB.

  **Numero_Protocolo**            *código (30), opcional*       Protocolo de recebimento do lote
                                                                assíncrono.

  **Codigo_Resposta**             *código (2), opcional*        cdResposta do último envio ou consulta.

  **Situacao**                    *enumeração {montado,         ---
                                  enviado, em_processamento,    
                                  processado,                   
                                  processado_com_ocorrencias,   
                                  nao_recebido, erro}*          

  **Data_Hora_Ultima_Consulta**   *data/hora, opcional*         ---

  **ID_Certificado**              *referência                   O certificado da comunicação mútua por
                                  (Cad_Certificado_Digital,     TLS.
                                  opcional)*                    
  ------------------------------- ----------------------------- ----------------------------------------

10.4. Fechamento e reabertura (R-2098, R-2099 e R-4099)

O R-2099 fecha o período da série R-2000 e informa, em sete indicadores,
quais eventos existem no período; o R-2098 o reabre. O R-4099 fecha ou
reabre o período da série R-4000 (só é aceito se houver algum evento
R-4000 no período). O Manual recomenda enviar o fechamento em lote
separado, só depois do processamento dos eventos do período, e o sistema
assim o faz; e, enquanto o R-2099 é processado, um evento do período que
chegue é rejeitado, por isso o sistema segura o envio até o fim do
processamento. No sistema, o fechamento é o do bloco
(reinf_previdenciario ou reinf_retencoes, em Cad_Periodo_Fechamento):
fechado o bloco, nenhum fato da competência muda, e reabrir exige o
evento de reabertura aceito. Mov_Reinf_Fechamento guarda o que é próprio
da Reinf.

Mov_Reinf_Fechamento

Nova. Um fechamento ou reabertura de período da Reinf, com os
indicadores do R-2099.

*Vigência: não --- é um evento de controle.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **ID_Fechamento_Reinf**           *identificador*             ---

  **ID_Empresa**                    *referência (Cad_Empresa)*  ---

  **ID_Evento_Reinf**               *referência                 O evento R-2098, R-2099 ou R-4099.
                                    (Mov_Reinf_Evento,          
                                    opcional)*                  

  **ID_Periodo_Fechamento**         *referência                 O período do bloco reinf_previdenciario
                                    (Cad_Periodo_Fechamento)*   ou reinf_retencoes.

  **Serie**                         *enumeração                 ---
                                    {r2000_previdenciaria,      
                                    r4000_retencoes}*           

  **Acao**                          *enumeração {fechamento,    No R-4099: fechRet 0 e 1.
                                    reabertura}*                

  **ID_Participante_Responsavel**   *referência                 ideRespInf: nome, CPF, telefone e e-mail
                                    (Cad_Participante,          do responsável pelas informações.
                                    opcional)*                  

  **Informa_Servico_Tomado**        *booleano, opcional*        evtServTm. Calculado e armazenado:
                                                                existe R-2010 aceito no período. Só no
                                                                fechamento da série R-2000.

  **Informa_Servico_Prestado**      *booleano, opcional*        evtServPr (R-2020).

  **Informa_Recurso_Recebido**      *booleano, opcional*        evtAssDespRec (R-2030).

  **Informa_Repasse**               *booleano, opcional*        evtAssDespRep (R-2040).

  **Informa_Comercializacao**       *booleano, opcional*        evtComProd (R-2050).

  **Informa_Cprb**                  *booleano, opcional*        evtCPRB (R-2060).

  **Informa_Aquisicao**             *booleano, opcional*        evtAquis (R-2055).
  --------------------------------- --------------------------- ----------------------------------------

11\. Retornos da Receita e Conciliação

Depois de processar os eventos, a Reinf devolve quatro eventos: o R-9001
(bases e tributos da contribuição previdenciária de um evento), o R-9005
(bases e tributos das retenções de um evento), o R-9011 (consolidação da
contribuição previdenciária do período) e o R-9015 (consolidação das
retenções). Cada um traz o recibo do evento de origem, o protocolo, as
datas de recepção e de processamento, ocorrências e totais. O R-9011 e o
R-9015 trazem também o identificador da escrituração na DCTFWeb
(identEscritDCTF), que liga a Reinf ao débito na DCTFWeb, e os valores
para a DCTF. Como os quatro têm a mesma forma de cabeçalho, ocorrências
e totais, são uma entidade só, com o tipo do evento.

Os totais de R-9005 e R-9015 repetem o mesmo bloco cinco vezes, para os
tributos de apuração mensal, quinzenal, decendial, semanal e diária. O
desenho guarda uma linha por código de receita e período, com a
periodicidade no campo, em vez de cinco entidades.

Mov_Reinf_Retorno

Nova. Um retorno da Receita (R-9001, R-9005, R-9011 ou R-9015).

*Vigência: não --- é um registro recebido.*

  ---------------------------------------- ------------------------ ----------------------------------------
  **Campo**                                **Tipo lógico**          **Descrição / regra**

  **ID_Retorno_Reinf**                     *identificador*          ---

  **ID_Empresa**                           *referência              ---
                                           (Cad_Empresa)*           

  **ID_Tipo_Evento**                       *referência              R-9001, R-9005, R-9011 ou R-9015.
                                           (Cad_Classe_Sistema,     
                                           domínio =                
                                           tipo_evento_reinf)*      

  **ID_Evento_Reinf**                      *referência              O evento enviado que originou o retorno,
                                           (Mov_Reinf_Evento,       achado pelo recibo em
                                           opcional)*               Numero_Recibo_Base.

  **Periodo_Apuracao**                     *competência, opcional*  perApur.

  **Data_Apuracao**                        *data, opcional*         O R-9001 de um R-3010 traz o dia.

  **Numero_Recibo_Base**                   *código (52), opcional*  nrRecArqBase.

  **Numero_Protocolo**                     *código (49), opcional*  nrProtEntr (R-9001 e R-9011) ou
                                                                    nrProtLote (R-9005 e R-9015).

  **Codigo_Retorno**                       *enumeração {sucesso,    cdRetorno, valores 0 a 2. O R-9005 e o
                                           erro, em_processamento}* R-9015 só têm sucesso e erro.

  **Descricao_Retorno**                    *texto (1000)*           descRetorno.

  **Data_Hora_Recepcao**                   *data/hora*              dhRecepcao.

  **Data_Hora_Processamento**              *data/hora*              dhProcess.

  **Tipo_Evento_Processado**               *código (6)*             tpEv.

  **Identificador_Evento_Processado**      *código (36)*            idEv.

  **Hash_Processado**                      *código (60)*            hash.

  **ID_Filial**                            *referência (Cad_Filial, ideEstab dos totais.
                                           opcional)*               

  **ID_Participante_Beneficiario**         *referência              nrInscBenef e nmBenef do R-9005: o
                                           (Cad_Participante,       beneficiário do pagamento.
                                           opcional)*               

  **Identificador_Evento_Adicional**       *código (8), opcional*   ideEvtAdic do R-9005.

  **Finalidade_Fechamento**                *enumeração {fechamento, fechRet do R-9015.
                                           reabertura}, opcional*   

  **Existencia_Informacao**                *enumeração {ha_valores, indExistInfo do R-9011 e do R-9015,
                                           movimento_sem_valores,   valores 1 a 3.
                                           sem_movimento},          
                                           opcional*                

  **Identificador_Escrituracao_Dctfweb**   *código (até 40),        identEscritDCTF: número sequencial único
                                           opcional*                da escrituração da Reinf na DCTFWeb.

  **Xml_Retorno**                          *texto, opcional*        O retorno como recebido.

  **Situacao_Conciliacao**                 *enumeração              Resultado da comparação com o que o ERP
                                           {nao_conferido,          apurou (abaixo).
                                           conferido, divergente}*  

  **Data_Hora_Conciliacao**                *data/hora, opcional*    ---
  ---------------------------------------- ------------------------ ----------------------------------------

Mov_Reinf_Retorno_Ocorrencia

Nova. Uma ocorrência (erro, aviso ou informação) devolvida num retorno
ou na resposta do lote (regOcorrs).

*Vigência: não --- é um registro recebido.*

  ------------------------ --------------------- ----------------------------------------
  **Campo**                **Tipo lógico**       **Descrição / regra**

  **ID_Ocorrencia**        *identificador*       ---

  **ID_Retorno_Reinf**     *referência           Exatamente um entre este campo e
                           (Mov_Reinf_Retorno,   ID_Lote_Reinf.
                           opcional)*            

  **ID_Lote_Reinf**        *referência           Ocorrência da resposta de envio ou de
                           (Mov_Reinf_Lote,      consulta do lote (cdResposta 7 e 8).
                           opcional)*            

  **Tipo_Ocorrencia**      *enumeração {erro,    tpOcorr.
                           aviso, informacao}*   

  **Local_Erro_Aviso**     *texto (200),         localErroAviso: o campo que originou a
                           opcional*             ocorrência.

  **Codigo_Resposta**      *código (6)*          codResp.

  **Descricao_Resposta**   *texto (999)*         dscResp.
  ------------------------ --------------------- ----------------------------------------

Mov_Reinf_Retorno_Total_Previdenciario

Nova. Um total da contribuição previdenciária (R-9001 e R-9011), por
grupo: serviço tomado (RTom), prestado (RPrest), repasse a associação
desportiva (RRecRepAD), comercialização (RComl), aquisição (RAquis),
CPRB (RCPRB) e espetáculo (RRecEspetDesp).

*Vigência: não --- é um registro recebido.*

  ---------------------------------- ---------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**        **Descrição / regra**

  **ID_Total_Previdenciario**        *identificador*        ---

  **ID_Retorno_Reinf**               *referência            ---
                                     (Mov_Reinf_Retorno)*   

  **Grupo**                          *enumeração            ---
                                     {servico_tomado,       
                                     servico_prestado,      
                                     repasse_associacao,    
                                     comercializacao,       
                                     aquisicao, cprb,       
                                     espetaculo}*           

  **ID_Participante_Contraparte**    *referência            O prestador (RTom), o tomador (RPrest)
                                     (Cad_Participante,     ou a associação desportiva (RRecRepAD),
                                     opcional)*             achado pela inscrição. Vazio se não for
                                                            participante.

  **Numero_Inscricao_Contraparte**   *código (14),          cnpjPrestador, nrInscTomador ou
                                     opcional*              cnpjAssocDesp, como veio.

  **Cno**                            *código (30),          cno do RTom.
                                     opcional*              

  **Codigo_Receita**                 *código (6), opcional* CRTom, CRRecRepAD, CRComl, CRAquis,
                                                            CRCPRB ou CRRecEspetDesp.

  **Valor_Base**                     *número, opcional*     vlrTotalBaseRet.

  **Valor_Retencao_Principal**       *número, opcional*     vlrTotalRetPrinc (RPrest).

  **Valor_Retencao_Adicional**       *número, opcional*     vlrTotalRetAdic (RPrest).

  **Valor_Nao_Retido_Principal**     *número, opcional*     vlrTotalNRetPrinc (RPrest).

  **Valor_Nao_Retido_Adicional**     *número, opcional*     vlrTotalNRetAdic (RPrest).

  **Valor_Receita_Ou_Repasse**       *número, opcional*     vlrTotalRep (RRecRepAD) ou
                                                            vlrReceitaTotal (RRecEspetDesp).

  **Valor_Contribuicao**             *número, opcional*     vlrCRTom, vlrCRRecRepAD, vlrCRComl,
                                                            vlrCRAquis, vlrCRCPRB ou
                                                            vlrCRRecEspetDesp.

  **Valor_Contribuicao_Suspensa**    *número, opcional*     Os campos \...Susp correspondentes.
  ---------------------------------- ---------------------- ----------------------------------------

Mov_Reinf_Retorno_Total_Retencao

Nova. Um total das retenções na fonte (R-9005 e R-9015), por código de
receita, natureza e período de apuração. No R-9015, o bloco infoTotalCR
(consolidado por código de receita, sem natureza) é uma linha sem
natureza.

*Vigência: não --- é um registro recebido.*

  ------------------------------ --------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**             **Descrição / regra**

  **ID_Total_Retencao**          *identificador*             ---

  **ID_Retorno_Reinf**           *referência                 ---
                                 (Mov_Reinf_Retorno)*        

  **Periodicidade_Apuracao**     *enumeração {mensal,        Qual dos cinco blocos (totApurMen, Qui,
                                 quinzenal, decendial,       Dec, Sem, Dia) a linha veio.
                                 semanal, diaria}*           

  **Numero_Periodo**             *número, opcional*          perApurQui, perApurDec, perApurSem ou
                                                             perApurDia. Vazio no mensal.

  **Codigo_Receita**             *código (6)*                CRMen, CRQui, CRDec, CRSem ou CRDia.

  **ID_Natureza_Rendimento**     *referência                 natRend. Vazio nas linhas consolidadas
                                 (Cad_Natureza_Rendimento,   por código de receita do R-9015.
                                 opcional)*                  

  **Valor_Base**                 *número, opcional*          vlrBaseCR\...: rendimento tributável ou
                                                             base do tributo (R-9005).

  **Valor_Base_Suspensa**        *número, opcional*          vlrBaseCR\...Susp.

  **Valor_Informado**            *número, opcional*          vlrCR\...Inf: o tributo retido, como
                                                             informado no evento.

  **Valor_Calculado**            *número, opcional*          vlrCR\...Calc: o tributo calculado pela
                                                             Receita.

  **Valor_Dctf**                 *número, opcional*          vlrCR\...DCTF: o valor que segue para a
                                                             DCTFWeb (R-9015).

  **Valor_Suspenso_Informado**   *número, opcional*          vlrCR\...SuspInf.

  **Valor_Suspenso_Calculado**   *número, opcional*          vlrCR\...SuspCalc.

  **Valor_Suspenso_Dctf**        *número, opcional*          vlrCR\...SuspDCTF.
  ------------------------------ --------------------------- ----------------------------------------

Conciliação. Para cada retorno recebido o sistema compara os totais com
o que o ERP apurou no mesmo período e marca a Situacao_Conciliacao. No
R-9005 e no R-9015, compara Valor_Informado com a soma de
Mov_Titulo_Retencao por código de receita e natureza, e Valor_Informado
com Valor_Calculado (a Receita pode calcular um valor diferente do
informado). No R-9001 e no R-9011, compara Valor_Contribuicao com o que
os fatos da seção 7 e a retenção previdenciária somam por código de
receita. Uma divergência não altera nada sozinha: vira pendência para o
contador, e a correção passa pela retificação do evento de origem.

12\. Ajustes em Entidades Existentes

  ------------------------------------------ ------------------------------------- ----------------
  **Entidade**                               **O que muda**                        **Onde**

  **Mov_Titulo_Retencao**                    Codigo_Receita passa de código (4)    *Revisão 18. Em
                                             para código (6). ID_Tipo_Retencao     base com dados,
                                             troca o valor pis_cofins_csll_retido  os valores dos
                                             por csll, cofins, pis_pasep e         campos que saem
                                             agregado_csll_cofins_pis. Entram      são migrados
                                             ID_Rendimento (opcional, para a       para as
                                             retenção de IRRF, CSLL, COFINS e      entidades
                                             PIS/Pasep) e                          novas.*
                                             ID_Servico_Previdenciario (opcional,  
                                             para a de INSS); só um dos dois pode  
                                             ser preenchido. Saem                  
                                             ID_Tipo_Servico_Inss, Cno,            
                                             ID_Processo_Suspensao e               
                                             Valor_Suspenso: o tipo e o CNO vão    
                                             para a nota (seção 7.1) e a suspensão 
                                             para Mov_Reinf_Suspensao (seção 9).   

  **Mov_Nota_Fiscal_Entrada e                Serie passa de código (até 3) para    *Compras e CRM &
  Mov_Nota_Fiscal_Saida**                    código (até 5), porque o campo serie  Vendas: só o
                                             da Reinf aceita até 5 caracteres      texto do campo.*
                                             (nota fiscal, fatura ou Recibo        
                                             Provisório de Serviço).               

  **Mov_Nota_Fiscal_Saida_Item**             Campo novo                            *CRM & Vendas.*
                                             Tipo_Comercializacao_Rural,           
                                             enumeração {producao_propria,         
                                             producao_isenta_lei_13606,            
                                             entidade_paa, mercado_externo},       
                                             opcional. Alimenta o R-2050.          

  **Cad_Produto_Servico**                    Campo novo ID_Cprb_Atividade,         *Fase 0.*
                                             referência a Cad_Cprb_Atividade,      
                                             opcional. Alimenta o R-2060.          

  **Cad_Natureza_Rendimento e                Conforme as seções 6.1 e 6.2.         *Contabilidade &
  Cad_Natureza_Rendimento_Codigo_Receita**                                         Fiscal.*

  **Cad_Processo**                           Campo novo Autoria_Acao (seção 5.3).  *Fase 8 ---
                                                                                   Jurídico,
                                                                                   revisão 2.*

  **Mov_Esocial_Evento**                     Origem_Tipo ganha o valor             *Folha & RH.*
                                             cad_rh_empregador_esocial, para o     
                                             S-1000.                               

  **Cad_Classe_Sistema**                     Seis domínios novos e a troca de      *Fase 0.*
                                             valores de um (seção 3.2). O total de 
                                             domínios sobe de acordo.              

  **Cad_Bloco_Fechamento, Cad_Tabela_Oficial Conforme a seção 3.3.                 *Fase 0.*
  e Mov_Carga_Tabela_Oficial**                                                     

  **Cad_Rh_Estabelecimento_Esocial**         Só a descrição (seção 4).             *Folha & RH.*
  ------------------------------------------ ------------------------------------- ----------------

13\. Regras de Validação e de Negócio

Estas são as regras que mudam a estrutura ou que o motor de regras
aplica antes do envio. As demais regras do Anexo II do leiaute (as
REGRA\_\*) são implementadas na validação do evento e não são
reproduzidas aqui.

-   Ordem: o R-1000 vem primeiro; R-1050 e R-1070 antes dos eventos que
    os citam; os fatos antes do fechamento; o fechamento em lote
    separado (recomendação do Manual) e sem novos eventos do período
    enquanto ele é processado.

-   Inscrição: o CNPJ é a raiz de 8 posições, exceto na administração
    direta federal (101-5, 104-0, 107-4, 116-3 e 134-1), em que são os
    14 dígitos. Todo campo de CNPJ aceita 14 caracteres alfanuméricos.

-   Período aberto: nenhum fato de uma competência fechada muda; a
    alteração depois do envio gera retificação do evento (Operacao =
    retificacao, com o recibo do original).

-   Correspondência do dependente: cônjuge, companheiro, filho ou
    enteado, irmão, neto ou bisneto sob guarda, pais, avós e bisavós,
    menor sob guarda, incapaz sob curatela, ex-cônjuge e agregado
    (domínio tipo_dependente_esocial) correspondem a 1, 2, 3, 6, 9, 10,
    11, 12 e 99 do relDep do R-4010.

-   Correspondência dos tipos de dedução e de isenção: as enumerações de
    Mov_Reinf_Rendimento_Deducao e \_Isento correspondem, na ordem em
    que estão escritas, aos códigos 1, 2, 3, 4, 5, 7 e 8 (dedução) e 1 a
    8, 10, 11 e 99 (isenção) do leiaute.

-   Fronteira com o eSocial: o rendimento já declarado nos eventos
    S-1200, S-1210, S-2500 e S-2501 não gera Mov_Reinf_Rendimento
    (premissa, seção 15).

-   Natureza de rendimento: a natureza tem de admitir o tipo de
    declarante (Declarante_Permitido), o beneficiário no Brasil ou no
    exterior, o FCI, o 13º e o RRA; e o tributo e o código de receita
    têm de existir para o evento e a residência, na vigência do fato.

-   Processo: nenhum fato pode citar processo ou código de suspensão não
    aceito no R-1070 com vigência que cubra o período; a soma dos
    valores por processo é igual ao total do fato.

-   Recibo: um evento já aceito só é reenviado com o mesmo Id e o mesmo
    hash, e serve para recuperar o recibo; a alteração de conteúdo gera
    outro evento.

-   Conciliação: divergência entre o retorno e o apurado nunca é
    corrigida sozinha (seção 11).

-   Parâmetros legais: os percentuais de retenção (11%, 3,5%, 4%, 3% e
    2%), as alíquotas de CP, RAT, Senar e CPRB e os prazos entram como
    parâmetros com vigência e ficam provisórios até o contador validar,
    pelo mecanismo do Bloco 3 (Situacao_Dado e ID_Instancia_Aprovacao).

14\. Correções, Desvios e Limitações

-   Correção: eu tinha afirmado que a lista de códigos da Tabela 08 não
    estava nos manuais enviados. Ela está no Anexo I da Reinf (19
    códigos), e é a mesma do eSocial; por isso o domínio
    classificacao_tributaria_contribuinte é único.

-   Desvio do que Alberto escolheu: o EFR sai de Folha & RH e vai para a
    Fase 0, porque o consomem dois módulos (seção 3.1).

-   Defeito do dicionário: Codigo_Receita tem 4 posições em
    Cad_Natureza_Rendimento_Codigo_Receita e em Mov_Titulo_Retencao, e o
    código de receita tem 6. Corrigido nas duas.

-   Defeito do dicionário: Serie das notas tem no máximo 3 posições, e a
    Reinf aceita 5. Corrigido nas duas notas.

-   Campos aposentados: Evento_Reinf de Cad_Natureza_Rendimento, e
    ID_Tipo_Servico_Inss, Cno, ID_Processo_Suspensao e Valor_Suspenso de
    Mov_Titulo_Retencao (estes dois últimos tinham sido acrescentados na
    revisão 17).

-   Limitação: o declarante pessoa física (tpInsc = 2, classificações
    tributárias 21 e 22, data de óbito e CAEPF) não é modelado, no
    S-1000 nem no R-1000, porque Cad_Empresa é pessoa jurídica. Isso
    afeta um produtor rural pessoa física ou um empregador doméstico que
    use o ERP; para a Mlegate e para incorporadoras e órgãos públicos,
    não.

-   Referências genéricas (Origem_Tipo e ID_Origem): passam de 16 para
    18, com Mov_Reinf_Suspensao e Mov_Reinf_Evento_Origem.

15\. Pontos em Aberto e Premissas, Salvo Objeção

-   XSD da Reinf: não foi enviado. A estrutura dos eventos foi conferida
    contra o texto do leiaute; a conferência contra o esquema oficial, e
    a validação de esquema antes do envio, ficam para quando o XSD for
    obtido. As versões do leiaute mudam com frequência (a 2.1.2b
    atualizada até a NT 03/2025 é a última do material enviado).

-   Fronteira com o eSocial: o leiaute não diz quando o R-4010 substitui
    a declaração do rendimento de trabalho no eSocial. A premissa do
    desenho é que o rendimento declarado no eSocial não gera R-4010.
    Precisa de confirmação do contador.

-   Coluna Classificação tributária 85 do R-4020: a leitura de que o
    código de receita muda conforme o declarante tenha ou não a
    classificação 85 (administração pública) vem do padrão dos pares S
    e N. O leiaute não a explica.

-   Recolhimento: os totais de R-9011 e R-9015 (inclusive Valor_Dctf)
    dizem o que a DCTFWeb vai cobrar, mas não desenhei a geração do
    título a pagar a partir deles, nem li o manual da DCTFWeb. Proponho
    tratar quando esse manual for estudado.

-   Parâmetros legais: os percentuais e as alíquotas citados entram como
    valores provisórios, sujeitos à validação do contador.

-   Premissa, salvo objeção: manter Cad_Ente_Federativo_Responsavel na
    Fase 0 (e não em Folha & RH); aposentar em Mov_Titulo_Retencao os
    campos de tipo de serviço, CNO e suspensão; e unificar a suspensão
    de todos os eventos em Mov_Reinf_Suspensao.

-   Notas técnicas posteriores: a NT 04/2026 entra na carga (naturezas
    11009 e 20011); notas futuras mudam a tabela oficial, e não a
    estrutura.

16\. Documentos Afetados

  ----------------------- ------------------------------------- -------------
  **Documento**           **O que muda**                        **Efeito**

  **Fase 0 --- Dicionário Cad_Ente_Federativo_Responsavel; seis *Revisão 46*
  de Dados**              domínios novos em Cad_Classe_Sistema  
                          e a troca de valores de               
                          tipo_retencao_pagamento; dois blocos  
                          em Cad_Bloco_Fechamento; catálogo de  
                          Cad_Tabela_Oficial;                   
                          Cad_Produto_Servico                   
                          (ID_Cprb_Atividade); lista de         
                          mestres; tabela de conexões           

  **Folha & RH**          Seção 4: Cad_Rh_Empregador_Esocial e  *Revisão 17*
                          \_Isencao;                            
                          Cad_Rh_Estabelecimento_Esocial        
                          (texto); Mov_Esocial_Evento           
                          (Origem_Tipo)                         

  **Contabilidade &       Seção 21 reescrita e ampliada com as  *Revisão 18*
  Fiscal**                seções 5 a 11 deste documento (38     
                          entidades novas e 2 alteradas);       
                          Mov_Titulo_Retencao; lista de mestres 
                          (Cad_Cprb_Atividade)                  

  **Fase 8 --- Jurídico** Cad_Processo (Autoria_Acao)           *Revisão 2*

  **Compras**             Serie de Mov_Nota_Fiscal_Entrada      *Só o texto*

  **CRM & Vendas**        Serie de Mov_Nota_Fiscal_Saida;       *Só o texto e
                          Tipo_Comercializacao_Rural do item    um campo*

  **Demais módulos**      ---                                   *Sem
                                                                alteração*

  **Modelo                Entidades e campos novos em Fase 0,   *Regerado*
  entidade-relacional**   Folha & RH, Contabilidade & Fiscal e  
                          Jurídico; diagramas regerados         
  ----------------------- ------------------------------------- -------------

## Documento 24: Histórico de decisões — Validação Geral, Bloco 4 (EFD-Reinf e cadastro do empregador do eSocial)

*Origem: documento 24 (`24-Historico-Decisoes-Validacao-Bloco4`).*

Consolidado em 01/10/2026, depois do comando "consolidar" de Alberto, com a escolha de conferir o desenho contra o XSD e o MOR antes de consolidar. Revisões: Fase 0 → 46; Folha & RH → 17; Contabilidade & Fiscal → 18; Fase 8 — Jurídico → 2; Compras → 19 e CRM & Vendas → 14 (série da nota com 5 posições; o CRM & Vendas ganha também um campo). Estoque, Produção, Expedição, Tesouraria, Contas a Pagar/Receber, Gestão de Contratos, Planejamento & Orçamento e Portal do Cliente não mudaram. O desenho aprovado está em `documentos/23-Validacao-Bloco4-Desenho.md`.

#### Requisito que orientou o bloco

A Reinf declara fatos que o ERP já conhece (nota de serviço com retenção de INSS, pagamento com IRRF, venda de produção rural, borderô de espetáculo), mas o leiaute pede mais detalhe do que o ERP guardava. O desenho separa três camadas: a origem (os fatos declaráveis, corrigíveis antes do envio), o evento (o que foi montado, enviado e aceito) e o retorno (o que a Receita devolve, conciliado com o que o ERP apurou). Toda tabela oficial entra como linha com vigência, carregada por catálogo, e nunca como regra fixa no código.

#### Material usado na conferência

- XSD da EFD-Reinf v2.1.2 de 23/09/2026 (namespace v2_01_02), pacote de CNPJ alfanumérico de maio/2026 (lote assíncrono e consulta de recibos), tabelas de 15/01/2026, Tabela 01 e Anexo I do MOR.
- Manual de Orientação do Usuário (MOR) 2.1.2.1, Manual do Desenvolvedor 2.8 e manual da comunicação assíncrona 1.00.00.
- Pacote XSD do eSocial S-1.3 de 26/10/2026 (para o S-1000) e leiaute da NT 07/2026.
- Consulta pública de códigos de receita da Receita (SIEF Receitas), 1.128 códigos.

#### Decisões de Alberto e instruções da rodada, na ordem em que aconteceram

- O desenho do Bloco 4 foi aprovado como proposto, com o comando "consolidar" e a escolha de conferir contra o XSD e o MOR antes (as três opções eram: conferir e consolidar junto, consolidar como estava, ou confirmar com Alberto antes).
- A contratação do Integra Contador (Serpro) fica para depois. O desenho do bloco seguinte parte do fluxo manual (JSON do MIT importado no e-CAC e XML de saída da DCTFWeb importado no ERP), com um campo de canal (manual ou API) em cada envio e retorno, para que a API entre depois sem mudar o dicionário.
- A remoção de documentação duplicada do projeto foi autorizada; o Claude não tem permissão de apagar arquivos do projeto, e a lista do que pode sair foi entregue (cópias idênticas do XSD de 2022, XSDs superados, tabelas de 30/09/2025, pacote de lote assíncrono de 2021, pacote de comunicação do eSocial 1.6 sem a versão Alfa, XSDs antigos da saída da DCTFWeb).

#### Resultado da conferência contra o XSD e o MOR

O desenho estava correto na estrutura. O que mudou:

- **Fronteira eSocial × R-4010.** Era premissa. Agora segue o MOR 2.1.2.1: rendimento do trabalho vai só ao eSocial; vão à Reinf a pensão a ex-empregado ou dependente, o plano de saúde e outros pagamentos posteriores à rescisão sem contrato ativo; no pagamento de ação trabalhista por depósito judicial, quem declara é o banco. Casos que o sistema não consiga decidir pela competência viram pendência para o contador.
- **Classificação tributária 85 do R-4020.** Era hipótese. O Anexo I lista 217 pares Sim e Não por natureza e tributo, com código de receita diferente só na extensão. A linha válida é escolhida pela classificação do declarante no R-1000. Para a Mlegate valem as linhas Não. A regra de interpretação continua como observação ao contador.
- **identEscritDCTF** tem 19 posições (o desenho dizia 40).
- **Id do evento:** regra de 36 posições (ID, tipo de inscrição, 14 caracteres alfanuméricos, AAAAMMDDHHMMSS e sequencial de 5 dígitos), do Manual do Desenvolvedor 2.8.
- **Validação de esquema** antes de entrar em lote passou a ser regra.
- **Código de receita** com 6 posições (raiz de 4 e extensão de 2). A planilha do Anexo I perdeu os zeros à esquerda de 92 códigos (52 do R-4010 e 40 do R-4020); a carga trata o código como texto.
- **Raiz de 4 dígitos** conferida contra a consulta pública SIEF Receitas. Todas as raízes da tabela do MIT existem e estão ativas. Cinco códigos foram criados depois de janeiro/2025 (4948, 4977, 6491, 6518 e 6524); o 6518 (IOF) é o único que pode interessar à Mlegate.
- **XSD da Reinf com grafia fora do padrão:** vlrCRQuisSuspCalc no R-9015. O leitor de retorno usa o nome do esquema oficial.
- **S-1000 conferido contra o XSD do eSocial:** todos os campos do desenho existem, menos indSiafi, que está no leiaute mas ainda não no pacote XSD de 26/10/2026. O campo fica e só é enviado quando o esquema o aceitar.
- **Versão nas entidades mestre:** Cad_Natureza_Rendimento, Cad_Entidade_Ligada_Reinf, Cad_Cprb_Atividade e Cad_Ente_Federativo_Responsavel ganham o campo de versão (identidade + versão, Fase 0, seção 2).
- Pontos do desenho que dependiam de material ainda não enviado (XSD, MOR, Manual do Desenvolvedor) ficaram resolvidos com a chegada dele; a seção 15 do desenho (pontos em aberto) não entra no documento consolidado.

#### Resultado da consolidação

- 38 entidades novas e 2 alteradas na Contabilidade & Fiscal (seção 21 reescrita e renumerada em 21.1 a 21.9), 2 novas na Folha & RH (Cad_Rh_Empregador_Esocial e Cad_Rh_Empregador_Esocial_Isencao) e 1 na Fase 0 (Cad_Ente_Federativo_Responsavel).
- Mov_Titulo_Retencao: Codigo_Receita de 4 para 6 posições; entram ID_Rendimento e ID_Servico_Previdenciario (só um dos dois); saem ID_Tipo_Servico_Inss, Cno, ID_Processo_Suspensao e Valor_Suspenso.
- 6 domínios novos em Cad_Classe_Sistema (classificacao_tributaria_contribuinte, tipo_evento_reinf, forma_tributacao_exterior, relacao_fonte_pagadora_exterior, grupo_natureza_rendimento e codigo_ajuste_cprb) e troca dos valores de tipo_retencao_pagamento.
- Blocos de fechamento reinf_previdenciario e reinf_retencoes.
- Cad_Tabela_Oficial: entes_federativos_responsaveis, reinf_natureza_rendimento, reinf_tabelas_dominio, reinf_cprb_atividade e codigo_receita_darf.
- NT 04/2026: naturezas 11009 e 20011 tratadas como inclusões na carga.
- Mov_Esocial_Evento.Origem_Tipo ganha cad_rh_empregador_esocial; Cad_Processo ganha Autoria_Acao; Cad_Produto_Servico ganha ID_Cprb_Atividade; Mov_Nota_Fiscal_Saida_Item ganha Tipo_Comercializacao_Rural; a série das notas passa de 3 para 5 posições.
- Auditoria do modelo ER: 512 entidades, 1.324 chaves estrangeiras diretas e 18 referências genéricas; 0 chaves estrangeiras sem alvo, 0 nomes duplicados e 0 entidades sem chave primária. O modelo foi regerado nos módulos 01, 10, 11 e 14 e no índice mestre. Os 4 diagramas novos do módulo 10 e os dos módulos 01 e 11 estão em notação Mermaid, e não em imagem, porque o gerador original não estava disponível. Os módulos 03 e 05 não precisaram de regeração.

#### Pontos que seguem em aberto

- Percentuais de retenção (11%, 3,5%, 4%, 3% e 2%), alíquotas de CP, RAT, Senar e CPRB e prazos: provisórios até o contador validar, pelo mecanismo do Bloco 3.
- Declarante pessoa física (classificações 21 e 22, CAEPF, data de óbito): não modelado, porque Cad_Empresa é pessoa jurídica.
- Geração do título a pagar a partir dos totais R-9011 e R-9015: tratada no bloco MIT e DCTFWeb.
- Ajustes da Folha trazidos pela NT 07/2026, a aprovar por Alberto em documento próprio: salário-paternidade a partir de 2027-01 (ainda não no XSD de 26/10/2026), infoMesmoMtv no S-2230 e fim de infoCota a partir de 2026-10-26, cargo e local de trabalho do S-2500 a partir de 2026-10-26, limite de horas do tempo parcial a partir de 2026-11-23 e indTribFolhaPisPasep.
- Tabela de códigos de receita do MIT com as extensões posteriores a janeiro/2025: quatro conhecidas (8109-19, 8109-20, 2172-19 e 2172-20) entram na carga; qualquer outra é linha nova.
- Vencimentos tributários por periodicidade (principalmente IRRF diária, decendial e quinzenal): a validar pelo contador no bloco seguinte.

#### Próximo bloco

MIT e DCTFWeb: totalizadores S-5011, S-5012 e S-5501 e R-9011 e R-9015 como origem, JSON do MIT como saída, XML de saída da DCTFWeb como retorno com conferência do vencimento oficial (dtVenc), calendário de feriados (Banco Central) e regras de antecipa ou prorroga, SISTAD (troca do número do DARF sem perder o histórico) e PER/DCOMP (a matriz atua; sucessora usa o crédito da sucedida; cancelamento irreversível).
