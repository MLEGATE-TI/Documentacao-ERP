# Registro de revisões 3 a 38 (volume 2): destino R2

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este é um dos três volumes do **Registro de revisões e validações** (primeiro destino do plano de concentração, documento 289, Q289-3). Reúne, **em ordem cronológica e com o texto inteiro**, 24 relatórios que estavam em documentos numerados separados. **Nenhum texto foi alterado**: cada relatório está numa seção com o número e o título originais, e os arquivos originais **não foram apagados**. O registro é dividido em três volumes porque, junto, passa de 1,6 MB (a regra do plano é dividir por tema quando um destino passa de cerca de 300 KB): **R1** validação dos blocos 1 a 5; **R2** revisões 3 a 38; **R3** revisões 39 a 71.*

# 1. Como usar

1. **O que é.** O histórico do que entrou no dicionário a cada «consolidar» (entidades, campos, conferências e pendências do dia) e dos relatórios de validação dos cinco primeiros blocos. **Não é o desenho de um motor ou de um módulo**: o desenho vigente mora no documento do motor ou do módulo (documento 289, seção 3).
2. **Os números dentro de cada relatório valem para a data dele.** As contagens de entidades, campos e tabelas mudam a cada revisão; para o número de hoje vale a auditoria do dicionário (documento 29) e o relatório da última revisão (revisão 71, documento 286, no volume R3).
3. **As referências antigas continuam achando o caminho.** Quem citou «documento 154» procura a seção dele no volume que o índice indicar.
4. **Revisões sem relatório próprio.** As revisões 6 a 16, 18 e 27 **não têm relatório no acervo que li**: os números 59 a 83, 92 e 151 **não foram achados** nas pastas do computador nem no repositório. O que entrou nelas está no **histórico de decisões** (documento 14). A **revisão 50** tem relatório **misturado com desenho** no documento 234, que fica no motor de documentos fiscais eletrônicos (MO-05).

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| B. Revisão 3 | 47 | Consolidação da Revisão 3 do Dicionário — Documento 47 | 14 |
| B. Revisão 4 | 52 | Consolidação da Revisão 4 do Dicionário — Documento 52 | 11 |
| B. Revisão 5 | 58 | Consolidação da Revisão 5 do Dicionário — Documento 58 | 20 |
| B. Revisão 17 | 89 | Consolidação da Revisão 17 do Dicionário — Documento 89 | 18 |
| B. Revisão 19 | 95 | Consolidação da Revisão 19 — Documento 95 | 9 |
| B. Revisão 20 | 97 | Consolidação da Revisão 20 — Documento 97 | 9 |
| B. Revisão 21 | 108 | Consolidação da Revisão 21 — Documento 108 | 15 |
| B. Revisão 22 | 113 | Consolidação da Revisão 22 — Documento 113 | 20 |
| B. Revisão 23 | 117 | Consolidação da Revisão 23 — Documento 117 | 15 |
| B. Revisão 24 | 122 | Consolidação da Revisão 24 — Documento 122 | 12 |
| B. Revisão 25 | 123 | Respostas de 27/10/2026 e o que Entra na Revisão 25 — Documento 123 | 14 |
| B. Revisão 25 | 133 | Consolidação da Revisão 25 — Documento 133 | 21 |
| B. Revisão 26 | 145 | Consolidação da Revisão 26 — Documento 145 | 17 |
| B. Revisão 28 | 154 | Consolidação da Revisão 28 — Documento 154 | 17 |
| B. Revisão 29 | 166 | Consolidação da Revisão 29 — Documento 166 | 16 |
| B. Revisão 30 | 169 | Consolidação da Revisão 30 — Documento 169 | 19 |
| B. Revisão 31 | 174 | Consolidação da Revisão 31 — Documento 174 | 23 |
| B. Revisão 32 | 178 | Consolidação da Revisão 32 — Documento 178 | 20 |
| B. Revisão 33 | 182 | Consolidação da Revisão 33 — Documento 182 | 4 |
| B. Revisão 34 | 186 | Consolidação da Revisão 34 — Documento 186 | 11 |
| B. Revisão 35 | 195 | Consolidação da Revisão 35 — Documento 195 | 12 |
| B. Revisão 36 | 197 | Consolidação da Revisão 36 — Documento 197 | 12 |
| B. Revisão 37 | 199 | Consolidação da Revisão 37 — Documento 199 | 13 |
| B. Revisão 38 | 203 | Consolidação da Revisão 38 — Documento 203 | 11 |

# 3. Os relatórios

## Revisão 3: documento 47

*Origem: documento 47 (`47-Consolidacao-Revisao-3`), título original: Consolidação da Revisão 3 do Dicionário — Documento 47.*

*Relatório da consolidação feita em 12/10/2026, depois do "consolidar" de Alberto: o que entrou no dicionário vindo dos documentos 33 a 46, os números antes e depois, os conflitos entre documentos e como foram resolvidos, o resultado da conferência das suspeitas do documento 45 e o que continua em aberto. Documento de controle: descreve a alteração, não é a especificação (a especificação está nos documentos dos módulos).*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

Você mandou consolidar a revisão 3 completa (tudo o que os documentos 33 a 46 propõem, com uma recontagem única), incluir as três entidades de ECF, SAT-CF-e e MFE (D-N93) e conferir as suspeitas S-1 a S-14 durante a consolidação. O dicionário passou de **543 para 829 entidades**: 286 novas e 63 existentes alteradas. Os campos foram de 5.013 para 8.754 e as referências entre entidades (FK) de 1.434 para 2.325; a lista de domínios de Cad_Classe_Sistema foi de 118 para 217 (101 novos e 2 removidos). A auditoria fechou com **0 achados**. O DDL foi regerado: 997 tabelas físicas, 2.493 chaves estrangeiras e 2.557 índices; o PostgreSQL 16 executou os oito arquivos em ordem sem erro e os 12.986 comandos do T-SQL passaram pelo analisador de sintaxe, sem erro.

As decisões D-N52 a D-N105 que não tinham resposta explícita seguiram a recomendação do documento de origem. As regras legais (alíquotas, prazos, versões de leiaute, códigos oficiais) continuam parâmetros com vigência, nunca valores fixos.

### 2. Números por módulo

| Módulo | Antes | Entidades novas | Depois | Existentes alteradas |
|---|---:|---:|---:|---:|
| Motores Transversais | 138 | 37 | 175 | 19 |
| Planejamento & Orçamento | 8 | 0 | 8 | 0 |
| Compras | 15 | 0 | 15 | 2 |
| Estoque | 19 | 1 | 20 | 3 |
| CRM & Vendas | 16 | 0 | 16 | 2 |
| Produção | 29 | 6 | 35 | 3 |
| Expedição | 7 | 0 | 7 | 0 |
| Contas a Pagar/Receber | 11 | 0 | 11 | 1 |
| Tesouraria | 12 | 0 | 12 | 0 |
| Contabilidade & Fiscal | 132 | 240 | 372 | 27 |
| Folha & RH | 109 | 0 | 109 | 2 |
| Gestão de Contratos | 11 | 0 | 11 | 0 |
| Portal do Cliente | 1 | 0 | 1 | 0 |
| Jurídico | 35 | 2 | 37 | 4 |
| **Total** | **543** | **286** | **829** | **63** |

Contabilidade & Fiscal concentra 240 das 286 entidades novas; os Motores Transversais ficaram com 37 (framework de comunicação, modelos de documento, parâmetros e catálogos); Produção recebeu 6 (apontamento, correção, desmontagem, reprocesso e reclassificação), Jurídico 2 (juntada e procuração de processo) e Estoque 1 (código anterior e produto atômico).

### 3. Entidades novas por documento de origem

| Documento | Tema | Entidades novas |
|---|---|---:|
| 33 (A.1 a A.4) | Framework de comunicação, documento, NFS-e e conteúdo da NF-e | 30 |
| 33 (A.5 e B) | CT-e, MDF-e, Simples Nacional e MEI | 35 |
| 33 (C e D) | Apuração estadual, CIAP, arquivos de escrituração e DIMOB | 27 |
| 34 | Conteúdo da NF-e e da NFS-e e API da NFS-e Nacional (11 da lista e 11 do pacote opcional) | 22 |
| 35 e 36 | NFS-e de São Paulo, NFTS e Plataforma da CBS | 11 |
| 37 | Manuais oficiais (EFD-ICMS/IPI, PGDAS-D, DOI, CNO, LCDPR, DEAP, Mafon; Bloco K e DEFIS campo a campo) | 53 |
| 39 | DES-IF e DeSTDA | 24 |
| 40 e 41 | NFCom e NFS-e Nacional NT 009 | 14 |
| 42 | CT-e e MDF-e (modelos 57 e 58) | 16 |
| 43 e 46 | Tabelas externas do SPED; contabilidade como origem de PIS/Cofins, SUP, modelos, prazos, recibo, subvenções | 25 |
| 44 | EFD-Contribuições (inclui ECF, SAT e MFE pela D-N93) | 29 |
| | **Total** | **286** |

O documento 37 foi o que mais cresceu na recontagem porque as respostas posteriores trouxeram o Bloco K inteiro, a DEFIS campo a campo, o DOI e o LCDPR. As três entidades de ECF, SAT-CF-e e MFE (D-N93) entraram junto com o documento 44. Condomínios (D-N61) e a segunda onda do CT-e (D-N68) ficaram fora, como as decisões mandam.

### 4. Entidades existentes alteradas

63 entidades que já existiam foram alteradas. Nos documentos dos módulos cada uma teve a tabela reescrita, com os campos novos marcados "Novo na revisão 3" e uma linha de resumo depois da tabela.

| Entidade | Módulo | O que mudou |
|---|---|---|
| Cad_Ativo_Imobilizado | Motores Transversais | 6 campos novos |
| Cad_CFOP | Motores Transversais | 3 campos novos |
| Cad_Classe_Sistema | Motores Transversais | 1 campo novo |
| Cad_Conta_Contabil | Motores Transversais | 1 campo novo |
| Cad_Dimensao_Contabil | Motores Transversais | 1 campo novo |
| Cad_Empresa | Motores Transversais | 3 campos novos |
| Cad_Empresa_Responsavel | Motores Transversais | 1 campo novo |
| Cad_Local_Operacao | Motores Transversais | 4 campos novos; alterados: Tipo_Local, Codigo_Obra |
| Cad_Motor_Regra_Resultado | Motores Transversais | alterados: Tipo_Resultado |
| Cad_Municipio | Motores Transversais | alterados: Codigo_IBGE |
| Cad_Participante_Documento_Fiscal | Motores Transversais | 1 campo novo; alterados: Valor |
| Cad_Participante_Inscricao | Motores Transversais | 6 campos novos; alterados: Tipo_Inscricao |
| Cad_Produto_Servico | Motores Transversais | 1 campo novo |
| Cad_Produto_Servico_Codigo_Municipal | Motores Transversais | 1 campo novo |
| Cad_Produto_Servico_Dados_Produto | Motores Transversais | 1 campo novo; retirados: Codigo_Anp |
| Cad_Regra_Vencimento | Motores Transversais | 2 campos novos; alterados: Finalidade, Origem_Declaracao |
| Cad_Servico_Tributacao_Nacional | Motores Transversais | 7 campos novos |
| Cad_Tabela_Oficial | Motores Transversais | 6 campos novos |
| Mov_Carga_Tabela_Oficial | Motores Transversais | 7 campos novos |
| Mov_Nota_Fiscal_Entrada | Compras | 29 campos novos; alterados: Chave_Acesso, ID_Modelo_Documento |
| Mov_Nota_Fiscal_Entrada_Item | Compras | 72 campos novos |
| Mov_Inventario | Estoque | 1 campo novo |
| Mov_Inventario_Item | Estoque | 5 campos novos |
| Mov_Saldo_Estoque | Estoque | 2 campos novos |
| Mov_Nota_Fiscal_Saida | CRM & Vendas | 34 campos novos; alterados: ID_Participante_Cliente, Chave_Acesso, ID_Modelo_Documento, Finalidade, Protocolo_Autorizacao |
| Mov_Nota_Fiscal_Saida_Item | CRM & Vendas | 74 campos novos; alterados: ID_CFOP_Saida |
| Cad_Estrutura_Producao_Subproduto | Produção | 1 campo novo |
| Mov_Ordem_Producao | Produção | 1 campo novo |
| Mov_Ordem_Producao_Subproduto | Produção | 1 campo novo |
| Mov_Titulo | Contas a Pagar/Receber | alterados: Origem_Tipo |
| Cad_Cclasstrib | Contabilidade & Fiscal | 10 campos novos |
| Cad_Cprb_Atividade | Contabilidade & Fiscal | 1 campo novo; alterados: ID_Nomenclatura |
| Cad_Cst | Contabilidade & Fiscal | 4 campos novos; alterados: Codigo |
| Cad_Empresa_Perfil_Fiscal | Contabilidade & Fiscal | 4 campos novos |
| Cad_Entidade_Ligada_Reinf | Contabilidade & Fiscal | 1 campo novo |
| Cad_Filial_Perfil_Fiscal | Contabilidade & Fiscal | 2 campos novos |
| Cad_Imovel | Contabilidade & Fiscal | 13 campos novos |
| Cad_Natureza_Receita_Pis_Cofins | Contabilidade & Fiscal | 1 campo novo; alterados: Codigo, ID_Grupo_Natureza |
| Cad_Natureza_Receita_Pis_Cofins_Classificacao | Contabilidade & Fiscal | 2 campos novos |
| Cad_Participante_Regime_Especifico | Contabilidade & Fiscal | alterados: Tipo_Regime_Especifico |
| Cad_Participante_Regime_Ibs_Cbs | Contabilidade & Fiscal | 4 campos novos; alterados: Regime |
| Cad_Servico_Tributacao_Nacional_Correlacao | Contabilidade & Fiscal | 1 campo novo; alterados: ID_Indicador_Operacao |
| Mov_Apuracao_Tributo_Item | Contabilidade & Fiscal | 10 campos novos; alterados: Origem_Tipo, ID_Item_Origem |
| Mov_Credito_Fiscal | Contabilidade & Fiscal | 10 campos novos; alterados: Origem, Status |
| Mov_Credito_Fiscal_Aplicacao | Contabilidade & Fiscal | 3 campos novos |
| Mov_Dctfweb_Debito | Contabilidade & Fiscal | 1 campo novo |
| Mov_Dctfweb_Declaracao | Contabilidade & Fiscal | 1 campo novo; alterados: Status |
| Mov_Dctfweb_Vinculacao | Contabilidade & Fiscal | 1 campo novo |
| Mov_Mit_Apuracao | Contabilidade & Fiscal | 1 campo novo; alterados: Status |
| Mov_Mit_Debito | Contabilidade & Fiscal | alterados: Origem_Tipo |
| Mov_Operacao_Imobiliaria | Contabilidade & Fiscal | 4 campos novos |
| Mov_Pagamento_A_Maior | Contabilidade & Fiscal | alterados: Origem_Tipo |
| Mov_Perdcomp | Contabilidade & Fiscal | 2 campos novos |
| Mov_Reinf_Cprb_Ajuste | Contabilidade & Fiscal | 2 campos novos |
| Mov_Reinf_Retorno_Total_Previdenciario | Contabilidade & Fiscal | 1 campo novo |
| Mov_Reinf_Servico_Previdenciario | Contabilidade & Fiscal | 1 campo novo |
| Mov_Titulo_Retencao | Contabilidade & Fiscal | 7 campos novos |
| Cad_Rh_Estabelecimento_Esocial | Folha & RH | 1 campo novo |
| Mov_Rh_Processo_Trabalhista_Contrato | Folha & RH | 1 campo novo |
| Cad_Processo | Jurídico | 1 campo novo |
| Cad_Procuracao | Jurídico | 1 campo novo |
| Mov_Processo_Andamento | Jurídico | 5 campos novos |
| Mov_Processo_Juizo | Jurídico | 1 campo novo |

### 5. Domínios

Em Cad_Classe_Sistema.Dominio entraram 101 domínios novos, 12 existentes receberam valores e saíram dois: **modelo_documento_fiscal** (agora é a entidade Cad_Modelo_Documento_Fiscal, com os códigos por obrigação em Cad_Modelo_Documento_Fiscal_Codigo, documento 46) e **indicador_operacao_nfse** (agora é Cad_Indicador_Operacao, documento 41). Todos os campos que apontavam para o domínio de modelo foram repontados. A lista dos domínios novos está no anexo da Fase 0 e no anexo Excel. Dezenove domínios não têm campo que os referencie por enquanto: os seis do documento 42 e três do documento 44 espelham enumerações de campo; os de doc 43 (tabelas externas do SPED) são carga de dados.

### 6. Conflitos entre documentos e como foram resolvidos

| Ponto | Resolução |
|---|---|
| `Mov_Documento_Fiscal.Tipo_Emissao`: os documentos 33, 34 e 42 usavam listas diferentes | Vale a do documento 34, que distingue cada forma de contingência: normal, fs, nota_fiscal_facil, epec, fs_da, svc_an, svc_rs, offline, nao_eletronico |
| `Mov_Titulo.Origem_Tipo`, `Mov_Credito_Fiscal.Origem`, `Mov_Apuracao_Tributo_Item.Origem_Tipo`, `Cad_Autoridade_Fiscal_Atendimento.Perfil_Contribuinte`, `Cad_Simples_Opcao.Situacao`, `Tipo_Referencia` | Cada documento acrescentou valores à mesma enumeração; ficou a união, sem repetição |
| `Indicador_Destinatario` aparecia na nota e na DPS | Ficou só em `Mov_Nota_Fiscal_Saida` (a DPS nacional e o RPS paulistano compartilham a nota) |
| `Mov_Nfse_Deducao_Documento` (documento 34) e `Mov_Nfse_Ajuste_Bc_Documento` (documento 41) | Vale a do documento 41 (D-N60 e D-N64); contada uma vez |
| `Mov_Escrituracao_Arquivo`: documentos 33, 39 e 46 acrescentam campos | Todos entram; os cinco campos de recibo e hash do documento 46 (D-N104) não se repetem |
| `Mov_Efd_Contribuicoes_Periodo` e o arquivo gerado (D-N94) | O período guarda o retrato e o fechamento; `Mov_Escrituracao_Arquivo` guarda o arquivo, com `ID_Periodo_Efd`, um período para vários arquivos |
| Rendimento de aplicação financeira (documento 10, seção 12 e documento 46) | `Origem_Tipo` passa de `evento_conta_financeira` a `operacao_fiscal_diversa` para PIS e Cofins (D-N100) |
| `Cad_Natureza_Operacao`, que o documento 44 citava e nunca foi proposta | Os dois itens de nota guardam `Natureza_Operacao` como texto, como já era; criar o catálogo fica como decisão futura |

Correções que fiz durante a consolidação (todas pequenas):

(1) Mov_Escrituracao_Arquivo: Criterio_Detalhe_Receita_Recebida renomeado para ID_Criterio_Detalhe_Receita_Recebida (referência a domínio leva o prefixo ID_).

(2) Cad_Dfe_Leiaute: campo novo ID_Autoridade (opcional, na identidade) para as duas linhas da autoridade paulistana (S-3 do doc 45).

(3) Indicador_Destinatario ficou só em Mov_Nota_Fiscal_Saida (a DPS e o RPS paulistano compartilham a nota); retirado de Mov_Nfse_Dps (duplicidade apontada nos documentos 34 e 35).

(4) Cad_Obrigacao_Leiaute_Versao.Numero_Leiaute passa de texto a código (até 10) na identidade (a chave única exige tamanho; versões como 2.01A e 3.1.0).

### 7. Suspeitas do documento 45

As 14 foram conferidas durante a consolidação; o texto completo de cada resultado está na seção 2.4 do documento 45.

| Suspeita | Resultado |
|---|---|
| S-1 | Resolvida. |
| S-2 | Não era erro. |
| S-3 | Confirmada e corrigida. |
| S-4 | Resolvida. |
| S-5 | Segue em dúvida. |
| S-6 | Conferida, sem mudança. |
| S-7 | Confirmada em parte, mantida. |
| S-8 | Confirmada, sem efeito no dicionário. |
| S-9 | Resolvida no dicionário. |
| S-10 | Confirmada, só texto. |
| S-11 | Resolvida pela recontagem. |
| S-12 | Parcial. |
| S-13 | Mantida, sem decisão. |
| S-14 | Confirmada, só texto. |

Três seguem em dúvida e viraram perguntas para você: S-5 (P-R3-01), S-7 (P-R3-02) e S-13 (P-R3-03).

### 8. O que continua em aberto

(1) Tipo de documento da NFTS na Reinf (R-2010) e a fonte do COD_MOD 03 (P46-02 e P46-01).

(2) Blocos X, Y e W da ECF: quais o perfil exige (P46-09).

(3) A Mlegate tem subvenção para investimento concedida hoje? (P46-12). As validações do contador (P46-03, 04, 07, 08, 10 e 11) e o crédito de PIS/Cofins na competência da operação (D-N86).

(4) Empregador pessoa física no eSocial (classificações tributárias 21 e 22, que exigem inscrição por CPF) e categorias PF da DCTFWeb: `Cad_Empresa` já aceita pessoa física (Tipo_Pessoa, Caepf, Data_Obito), mas o cadastro do empregador do eSocial ainda não modela a inscrição por CPF (limitação P-25).

(5) Materiais que faltam (documento 45, seção 6): páginas do catálogo do Integra Contador, tabela de valores do ISS fixo da SUP, Guia atual da EFD-Contribuições, PL_010g, IT 2026.001 (meios de pagamento), leiaute da DIMOB, entre outros.

(6) Dados a carregar (não são estrutura): as tabelas externas do SPED, os códigos de modelo, os parâmetros NFCOM-* e CTE-*/MDFE-*, os códigos de indicador da operação e as tabelas oficiais de domínio. Ficam provisórios até a validação do contador.

(7) As três perguntas novas da conferência: P-R3-01, P-R3-02 e P-R3-03 (documento 45, seção 4).

### 9. O que foi regerado

Documentos dos módulos (Fase 0 revisão 52, Contabilidade & Fiscal 22, Folha & RH 22, Compras 21, Estoque 15, CRM & Vendas 17, Produção 15, Contas a Pagar/Receber 14 e Jurídico 3), os 15 documentos do modelo entidade-relacional e os 76 arquivos de diagrama, o DDL nos dois dialetos, os documentos 14, 29, 31 e 45 e o anexo Excel com as 829 entidades.

## Revisão 4: documento 52

*Origem: documento 52 (`52-Consolidacao-Revisao-4`), título original: Consolidação da Revisão 4 do Dicionário — Documento 52.*

*Relatório da consolidação feita em 12/10/2026, depois do "consolidar" de Alberto: o que entrou no dicionário vindo do documento 51 (LC 224/2025, Mafon 2024 e 2025), os números antes e depois, o que mudou nos documentos dos módulos, o que continua provisório e o que foi regerado. Documento de controle: descreve a alteração, não é a especificação (a especificação está nos documentos dos módulos 01, 10 e 21).*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

Você mandou consolidar o desenho do documento 51, com as sete decisões D-N118 a D-N124 (as quatro primeiras "como recomendado" e as três perguntas P-R6-01 a P-R6-03, que viraram D-N122 a D-N124 quando você escolheu incluir cada uma). O dicionário passou de **829 para 837 entidades**: 8 novas e 12 existentes alteradas. Os campos foram de 8.754 para 8.857 (103 novos: 88 nas entidades novas e 15 nas alteradas) e as referências entre entidades (FK) de 2.325 para 2.352 (27 novas); as referências genéricas seguem em 49. A lista de domínios de Cad_Classe_Sistema foi de 217 para 219 (dois novos, nenhum removido). A auditoria fechou com **0 achados**.

O DDL foi regerado nos dois dialetos: 1.009 tabelas físicas (eram 997), 2.524 chaves estrangeiras (eram 2.493), 2.588 índices (eram 2.557) e 7.033 comentários (eram 6.938). O PostgreSQL executou os arquivos em ordem sem erro e os 13.155 comandos do T-SQL passaram pelo analisador de sintaxe, sem erro. Os cinco alertas do DDL são de texto sem tamanho em chave única (Cad_Imposto.Sigla, Cad_Dado_Sensivel.Entidade e Campo, Cad_Lgpd_Tratamento.Nome e Cad_Politica_Uso_Equipamento.Nome), todos em entidades que já existiam; nenhum veio da revisão 4.

Tudo o que depende do texto oficial das instruções normativas entrou como **provisório** (Situacao_Dado = provisorio, com ID_Instancia_Aprovacao para a validação do contador). As regras legais continuam parâmetros com vigência, nunca valores fixos no código.

### 2. Números por módulo

| Módulo | Antes | Entidades novas | Depois | Existentes alteradas |
|---|---:|---:|---:|---:|
| Motores Transversais | 175 | 0 | 175 | 3 |
| Planejamento & Orçamento | 8 | 0 | 8 | 0 |
| Compras | 15 | 0 | 15 | 0 |
| Estoque | 20 | 0 | 20 | 0 |
| CRM & Vendas | 16 | 0 | 16 | 0 |
| Produção | 35 | 0 | 35 | 0 |
| Expedição | 7 | 0 | 7 | 0 |
| Contas a Pagar/Receber | 11 | 0 | 11 | 0 |
| Tesouraria | 12 | 0 | 12 | 0 |
| Contabilidade & Fiscal | 372 | 5 | 377 | 7 |
| Folha & RH | 109 | 0 | 109 | 0 |
| Gestão de Contratos | 11 | 0 | 11 | 0 |
| Portal do Cliente | 1 | 0 | 1 | 0 |
| Jurídico | 37 | 3 | 40 | 2 |
| **Total** | **829** | **8** | **837** | **12** |

As cinco entidades novas de Contabilidade & Fiscal cobrem o lucro presumido (duas), a redução dos benefícios federais (uma) e a tributação favorecida (duas). As três de Jurídico cobrem o cálculo do limite dos juros sobre capital próprio (JCP), porque as deliberações de JCP vivem em Mov_Distribuicao_Lucro, no Jurídico.

### 3. Entidades novas

| Entidade | Módulo | Decisão | O que guarda | Campos |
|---|---|---|---|---:|
| Mov_Apuracao_Presuncao_Atividade | Contabilidade & Fiscal | D-N119 | Receita e base presumida de cada atividade na apuração do IRPJ e da CSLL, com a faixa padrão e a faixa majorada | 11 |
| Mov_Apuracao_Presuncao_Limite | Contabilidade & Fiscal | D-N119 | Limite proporcional do período, receita acumulada no ano, excedente e ajuste entre períodos | 12 |
| Cad_Reducao_Beneficio_Federal | Contabilidade & Fiscal | D-N120 | Parâmetro da redução de 10% dos benefícios federais (art. 4º): uma linha por tributo, regime e forma de benefício, com a regra do crédito do adquirente; com vigência | 16 |
| Cad_Jurisdicao_Tributacao_Favorecida | Contabilidade & Fiscal | D-N124 | Países e dependências de tributação favorecida (lista da IN RFB 1.037/2010, no Mafon 2025); com vigência | 10 |
| Cad_Regime_Fiscal_Privilegiado | Contabilidade & Fiscal | D-N124 | Regimes fiscais privilegiados do art. 2º da IN RFB 1.037/2010; com vigência | 11 |
| Cad_Conta_Contabil_Papel_Jcp | Jurídico | D-N123 | Quais contas do patrimônio líquido entram na base do limite do JCP e em que categoria; com vigência | 7 |
| Mov_Jcp_Calculo | Jurídico | D-N123 | Cálculo do limite do JCP de uma empresa em um período: base, limite pela TJLP e condição de lucros de duas vezes os juros | 13 |
| Mov_Jcp_Calculo_Tjlp | Jurídico | D-N123 | Faixas de TJLP dentro do período, para o "pro rata dia" | 8 |
| | | | **Total** | **88** |

As quatro entidades de parâmetro com vigência (Cad_Reducao_Beneficio_Federal, Cad_Jurisdicao_Tributacao_Favorecida, Cad_Regime_Fiscal_Privilegiado e Cad_Conta_Contabil_Papel_Jcp) seguem o padrão da Fase 0, seção 2: tabela física com sufixo _Versao, identificador da versão, janela de vigência sempre preenchida (31/12/9999 quando em aberto) e motivo da vigência. As outras quatro são movimentos, sem vigência.

### 4. Entidades existentes alteradas

| Entidade | Módulo | Decisão | O que mudou |
|---|---|---|---|
| Cad_Presuncao_Acrescimo | Contabilidade & Fiscal | D-N118 | Campos novos: ID_Imposto (na identidade), Situacao_Dado e ID_Instancia_Aprovacao; alterado: Limite_Receita_Anual (descrição e carga: IRPJ R$ 5 milhões desde 01/01/2026; CSLL R$ 3,75 milhões de 01/04 a 31/12/2026) |
| Cad_Retencao_Federal_Parametro | Contabilidade & Fiscal | D-N121 | 2 campos novos: Criterio_Dispensa_Ir (soma do dia por beneficiário) e Criterio_Dispensa_Contribuicoes (por pagamento) |
| Cad_Empresa_Perfil_Fiscal | Contabilidade & Fiscal | D-N122 | 1 campo novo: ID_Segmento_Csll |
| Cad_Beneficio_Fiscal_Pis_Cofins | Contabilidade & Fiscal | D-N120 | 1 campo novo: ID_Excecao_Reducao (exceções do art. 4º, § 8º) |
| Cad_Natureza_Receita_Pis_Cofins_Aliquota | Contabilidade & Fiscal | D-N120 | 1 campo novo: ID_Excecao_Reducao |
| Mov_Reinf_Rendimento_Exterior | Contabilidade & Fiscal | D-N124 | 3 campos novos: Situacao_Tributacao_Favorecida, ID_Jurisdicao_Favorecida e ID_Regime_Privilegiado |
| Cad_Natureza_Rendimento_Codigo_Receita | Contabilidade & Fiscal | D-N124 | 1 campo novo: Aliquota_Padrao_Tributacao_Favorecida (carga 25 nos códigos em que o Mafon traz 25%) |
| Cad_Aliquota | Motores Transversais | D-N122 | 1 campo novo: ID_Segmento_Contribuinte (segmento da CSLL; vazio vale para as demais pessoas jurídicas) |
| Mov_Decisao_Motor | Motores Transversais | D-N120 | 1 campo novo: ID_Reducao_Beneficio, para rastrear o benefício reduzido |
| Cad_Classe_Sistema | Motores Transversais | D-N120 e D-N122 | 2 domínios novos na lista de Dominio |
| Mov_Distribuicao_Lucro | Jurídico | D-N123 | 1 campo novo: ID_Jcp_Calculo (só no tipo jcp) |
| Cad_Distribuicao_Lucro_Parametro | Jurídico | D-N123 | Só texto: Aliquota_Irrf_Jcp perde o rótulo "não confirmado" (17,5% desde 01/01/2026, art. 8º da LC 224/2025; a linha de 15% vale até 31/12/2025) |

Nos documentos dos módulos cada entidade teve a tabela reescrita, com os campos novos marcados "Novo na revisão 4" e uma linha de resumo depois da tabela.

### 5. Domínios

Em Cad_Classe_Sistema.Dominio entraram dois domínios novos, ambos referenciados por campo: **excecao_reducao_lc224** (13 valores: as exceções do art. 4º, § 8º, entre elas imunidade, Zona Franca e áreas de livre comércio, cesta básica e Anexo XV da LC 214, entidade sem fins lucrativos, Simples, Minha Casa Minha Vida e Prouni) e **segmento_contribuinte_csll** (5 valores: seguros e os incisos da LC 105 de alíquota de 15%; bancos, de 20%; instituições de pagamento, de 12% até 31/12/2027 e 15% depois; os incisos da LC 105 de 17,5% até 31/12/2027 e 20% depois; e, em vazio, as demais pessoas jurídicas). A lista completa está no documento 10 e no anexo Excel.

### 6. O que mudou nos documentos dos módulos

| Documento | Revisão | Novas | Alteradas | Seção nova |
|---|---|---:|---:|---|
| 01 — Fase 0 | 53 | 0 | 3 | Seção 20 (revisão 4) |
| 10 — Contabilidade & Fiscal | 23 | 5 | 7 | Seção 27 |
| 21 — Jurídico | 4 | 3 | 2 | Seção 18 |

O documento 20 (validação do bloco 3) perdeu o rótulo "não confirmado" da alíquota do JCP; o texto agora cita o art. 8º da LC 224/2025. Os documentos de controle 14, 29, 31, 45 e 51 foram atualizados, e o documento 51 teve a contagem corrigida: ele dizia dez entidades alteradas, e o certo são 12 (faltavam Cad_Distribuicao_Lucro_Parametro e Cad_Classe_Sistema).

### 7. O que continua provisório ou em aberto

| Ponto | Situação | O que falta |
|---|---|---|
| Limite de 2026 da CSLL no lucro presumido (R$ 3,75 milhões, três trimestres de R$ 1,25 milhão) e saldo de limite entre períodos | Entra marcado provisório; Saldo_Limite_Periodo_Anterior fica vazio | Texto oficial da IN RFB 2.305/2025 e da IN RFB 2.306/2026 (lidas só em fontes secundárias, que divergem) |
| Carga da redução do art. 4º por produto e por tributo | A estrutura está pronta; a carga fica para depois | Decreto 12.808/2025 e Portaria 3.278/2025 |
| Alíquotas de CSLL anteriores a 01/04/2026 e descrição dos incisos da LC 105 | Carga só a partir de 01/04/2026 | Texto anterior do art. 3º da Lei 7.689 e art. 1º, § 1º, da LC 105 |
| Valores da TJLP, data dos saldos e divisor do ano do JCP | Campos existem; os valores ficam sem carga | Valores trimestrais da TJLP (Banco Central) e IN RFB 1.700, art. 75 (Mafon não diz se é 360 ou 365 nem se a data é início ou fim do período) |
| Lista de jurisdições de tributação favorecida | Carga provisória: a IN RFB 1.037 usa o critério de 20% e a lei, desde 2024, usa 17% | Texto atual da IN RFB 1.037 e a saída dos Emirados Árabes Unidos, sem data |
| LC 235/2026 | Não lida | Texto da lei |

As decisões D-N118 a D-N124 estão respondidas e aplicadas. Nenhuma decisão nova ficou aberta por causa da consolidação.

### 8. O que foi regerado

Modelo e auditoria (837 entidades, 8.857 campos, 2.352 FK, 0 achados); diagramas ER por módulo (76); os 15 documentos do modelo entidade-relacional; DDL nos dois dialetos (um arquivo por onda mais o de comentários); o plano de implementação (documento 31, com a nova contagem de tabelas por onda) e a auditoria reconstruída (documento 29). Os números por onda do plano de implementação foram conferidos pela mesma fórmula da revisão 3.

Anexos desta entrega: planilha Excel com as entidades novas e alteradas e os domínios; DDL (SQL Server e PostgreSQL); diagramas; documentos do modelo entidade-relacional em Word; e os Word dos documentos de módulo alterados.

### 9. Fontes e verificação

Fontes: documento 51 (seções 6.2 a 6.8), Mafon 2025 (códigos 5706 e 9453, p. 58, 157 e 207 a 211) e texto da LC 224/2025 colado por Alberto. Conferi a consolidação por recontagem: os totais do modelo regerado batem com a soma das entidades novas e dos campos novos dos documentos de módulo (829 + 8 = 837; 8.754 + 88 + 15 = 8.857), e a auditoria rodou sobre os Markdown regerados sem achados.

**Não verificado.** O texto oficial das INs RFB 2.305/2025 e 2.306/2026, do Decreto 12.808/2025, da Portaria 3.278/2025 e da LC 235/2026 não está no Projeto; os valores provisórios da seção 7 vêm de fontes secundárias ou do Mafon.

## Revisão 5: documento 58

*Origem: documento 58 (`58-Consolidacao-Revisao-5`), título original: Consolidação da Revisão 5 do Dicionário — Documento 58.*

*Relatório da consolidação feita em 13/10/2026, depois do "consolidar" de Alberto: o que entrou no dicionário vindo dos documentos 48 a 50 e 53 a 57 (decisões D-N106 a D-N117 e D-N125 a D-N139), os números antes e depois, o que mudou nos documentos dos módulos, o que não entrou e o que continua provisório ou em aberto. Documento de controle: descreve a alteração, não é a especificação (a especificação está nos documentos dos módulos 01 e 10).*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

Você mandou consolidar as decisões respondidas nos documentos 48 a 50 (Resoluções CGSN 190, 191 e 192, Ajuste SINIEF 12/2015, manual da Dimob e CNPJ alfanumérico: D-N106 a D-N117, que a revisão 4 não tinha aplicado) e nos documentos 53 a 57 (IN RFB 2.305, 2.306 e 2.345, Lei 15.525/2026, tabela do ISS fixo de São Paulo, API de Débitos da CBS, Anexo da IN 2.345, Decreto 12.808/2025, Portaria MF 3.278/2025 e Integra Contador: D-N125 a D-N139). O dicionário passou de **837 para 846 entidades**: 9 novas e 29 existentes alteradas (o documento 57 dizia "no mínimo 24"; a recontagem fechou em 29). Os campos foram de 8.857 para 9.018 (161 a mais: 124 nas entidades novas, 39 nas alteradas e 2 removidos) e as referências entre entidades (FK) de 2.352 para 2.389 (37 novas); as referências genéricas passaram de 49 para 50 (Mov_Integra_Contador_Chamada.ID_Origem). A lista de domínios de Cad_Classe_Sistema foi de 219 para 223 (quatro novos, nenhum removido), e três domínios existentes ganharam valores. A auditoria fechou com **0 achados**, depois de uma correção de nome (seção 7).

O DDL foi regerado nos dois dialetos: 1.022 tabelas físicas (eram 1.009), 2.565 chaves estrangeiras (eram 2.524), 2.629 índices (eram 2.588) e 7.185 comentários (eram 7.033). O PostgreSQL executou os oito arquivos de onda e o de comentários em ordem, sem erro, e os 13.402 comandos do T-SQL passaram pelo analisador de sintaxe, sem erro (eram 13.155). Os cinco alertas do DDL são de texto sem tamanho em chave única (Cad_Imposto.Sigla, Cad_Dado_Sensivel.Entidade e Campo, Cad_Lgpd_Tratamento.Nome e Cad_Politica_Uso_Equipamento.Nome), todos em entidades que já existiam; nenhum veio da revisão 5.

O dicionário guarda **estrutura**, não dados: as cargas iniciais citadas nos documentos 53 a 57 (142 linhas da tabela do ISS fixo, 34 itens do Anexo Único, 14 serviços do Integra Contador, a carga genérica do Decreto 12.808/2025 e outras) não fazem parte desta consolidação e seguem para a etapa de carga (seção 8). As regras legais continuam parâmetros com vigência, nunca valores fixos no código, e tudo o que depende de texto oficial ainda não lido entra marcado como provisório.

### 2. Números por módulo

| Módulo | Antes | Entidades novas | Depois | Existentes alteradas |
|---|---:|---:|---:|---:|
| Motores Transversais | 175 | 1 | 176 | 4 |
| Planejamento & Orçamento | 8 | 0 | 8 | 0 |
| Compras | 15 | 0 | 15 | 0 |
| Estoque | 20 | 0 | 20 | 0 |
| CRM & Vendas | 16 | 0 | 16 | 0 |
| Produção | 35 | 0 | 35 | 0 |
| Expedição | 7 | 0 | 7 | 0 |
| Contas a Pagar/Receber | 11 | 0 | 11 | 0 |
| Tesouraria | 12 | 0 | 12 | 0 |
| Contabilidade & Fiscal | 377 | 8 | 385 | 25 |
| Folha & RH | 109 | 0 | 109 | 0 |
| Gestão de Contratos | 11 | 0 | 11 | 0 |
| Portal do Cliente | 1 | 0 | 1 | 0 |
| Jurídico | 40 | 0 | 40 | 0 |
| **Total** | **837** | **9** | **846** | **29** |

As oito entidades novas de Contabilidade & Fiscal cobrem o ajuste anual do lucro presumido (duas), o catálogo dos gastos tributários não reduzidos (uma), o limite de compensação de prejuízos (uma), o tíquete da API de Débitos da CBS (uma) e o Integra Contador (três: catálogo de serviços, registro das chamadas e avisos do MIT). A de Motores Transversais guarda a situação cadastral do CNPJ do participante, que mora na Fase 0 porque o cadastro do participante e a consulta cadastral externa são da Fase 0.

### 3. Entidades novas

| Entidade | Módulo | Decisão | O que guarda | Vigência | Campos |
|---|---|---|---|---|---:|
| Mov_Apuracao_Presuncao_Ajuste_Anual | Contabilidade & Fiscal | D-N126 | Ajuste anual do acréscimo da presunção feito no último trimestre: cenário (incisos I a III do § 5º), limite anual, parcelas excedentes, imposto apurado e recalculado, valor deduzido, excedente restituível e juros | não | 19 |
| Mov_Apuracao_Presuncao_Ajuste_Trimestre | Contabilidade & Fiscal | D-N126 | Cada trimestre recalculado no ajuste anual: parcela excedente, razão, imposto apurado e recalculado | não | 9 |
| Cad_Gasto_Tributario_Nao_Reduzido | Contabilidade & Fiscal | D-N128 | Catálogo dos 34 itens do Anexo Único da IN RFB 2.305 que a redução de 10% não alcança; com vigência | sim | 14 |
| Cad_Compensacao_Prejuizo_Parametro | Contabilidade & Fiscal | D-N129 | Limite de compensação de prejuízos fiscais e bases negativas da CSLL por imposto e segmento (30% nas demais; regra da resseguradora local); com vigência | sim | 13 |
| Mov_Cbs_Solicitacao | Contabilidade & Fiscal | D-N131 | Tíquete da consulta assíncrona à API de Débitos da CBS: situação, tempo estimado, erro, expiração da URL assinada, hash e arquivo bruto | não | 15 |
| Cad_Integra_Contador_Servico | Contabilidade & Fiscal | D-N134 | Catálogo de serviços do Integra Contador (sistema, serviço, versão, caminho, módulo do ERP); com vigência | sim | 15 |
| Mov_Integra_Contador_Chamada | Contabilidade & Fiscal | D-N138 | Registro genérico de cada chamada ao Integra Contador e do equivalente manual: serviço, papel do autor, canal, situação, tentativa, protocolo e documentos no GED | não | 18 |
| Mov_Mit_Aviso | Contabilidade & Fiscal | D-N139 | Avisos da DCTFWeb devolvidos pela consulta da situação do encerramento do MIT (entidade mínima) | não | 6 |
| Cad_Participante_Situacao_Cnpj | Motores Transversais | D-N132 | Situação cadastral do CNPJ do participante PJ (situação, motivo, situação especial, datas de inscrição e constituição, EFR) com vigência; sem regra de bloqueio | sim | 15 |
| | | | **Total** | | **124** |

As quatro entidades de parâmetro com vigência (Cad_Gasto_Tributario_Nao_Reduzido, Cad_Compensacao_Prejuizo_Parametro, Cad_Integra_Contador_Servico e Cad_Participante_Situacao_Cnpj) seguem o padrão da Fase 0, seção 2: tabela física com sufixo _Versao, identificador da versão, janela de vigência sempre preenchida (31/12/9999 quando em aberto) e motivo da vigência; as três primeiras trazem Situacao_Dado e ID_Instancia_Aprovacao, porque a carga é provisória. As outras cinco são movimentos, sem vigência.

### 4. Entidades existentes alteradas

| Entidade | Módulo | Decisão | O que mudou |
|---|---|---|---|
| Cad_Simples_Opcao | Contabilidade & Fiscal | D-N106 | Só texto: Regime_Apuracao diz que caixa vale para competências até 12/2026 e retificações; a validação rejeita caixa de 01/2027 em diante |
| Mov_Simples_Apuracao | Contabilidade & Fiscal | D-N106 e D-N111 | Texto de Regime_Apuracao (mesma regra); 2 campos novos: Origem_Declaracao (calculada_erp ou assistida_rfb) e Diferenca_Conferencia |
| Mov_Simples_Apuracao_Tributo | Contabilidade & Fiscal | D-N112 | 1 campo novo: Valor_Deduzido_Regime_Regular |
| Mov_Simples_Apuracao_Atividade | Contabilidade & Fiscal | D-N108 | 5 valores novos em Tipo_Segregacao: ibs_cbs_concentrada, ibs_cbs_st_ou_antecipado, ibs_cbs_sem_icms, ibs_cbs_sem_iss e ibs_cbs_imune_ou_reduzido |
| Cad_Simples_Limite | Contabilidade & Fiscal | D-N109 | 1 valor novo em Tipo_Limite: sublimite_inicio_atividade_mensal |
| Mov_Simples_Receita_Mensal | Contabilidade & Fiscal | D-N110 | 1 valor novo em Origem: informada_receita_anterior_opcao |
| Mov_Simples_Folha_Mensal | Contabilidade & Fiscal | D-N110 | 1 valor novo em Origem: informada_receita_anterior_opcao |
| Cad_Mei_Parametro | Contabilidade & Fiscal | D-N107 | 2 campos novos: Valor_Cbs e Valor_Ibs |
| Mov_Mei_Das | Contabilidade & Fiscal | D-N107 | 2 campos novos: Valor_Cbs e Valor_Ibs |
| Mov_Destda_Apuracao_Uf | Contabilidade & Fiscal | D-N113-A | Tipo: difal vira difal_entrada e entra difal_consumidor_final |
| Cad_Destda_Parametro_Uf | Contabilidade & Fiscal | D-N113-A | 1 campo novo (Escrituracao_Centralizada); Canal ganha webservice_uf e programa_ted; texto de Dispensa_Sem_Valor (padrão falso) |
| Cad_Empresa | Motores Transversais | D-N113-B | 1 campo novo: Data_Inicio_Atividade (data de inscrição no CNPJ) |
| Mov_Dimob_Operacao | Contabilidade & Fiscal | D-N114 e D-N115 | 2 campos novos: Valor_Comissao e Numero_Contrato_Declarado (6 posições) |
| Cad_Participante | Motores Transversais | D-N117 | 1 campo novo: Indicador_Matriz; texto de Propagar_Limite_Credito passa a usar o indicador, e não o sufixo 0001 |
| Mov_Apuracao_Presuncao_Limite | Contabilidade & Fiscal | D-N125 e D-N126 | Meses_Em_Atividade_No_Ano vira Trimestres_Em_Atividade; textos de Limite_Base_Periodo (R$ 1,25 milhão por trimestre) e Saldo_Limite_Periodo_Anterior (sem "provisório"); Ajuste_Periodo sai e entra ID_Apuracao_Presuncao_Ajuste |
| Cad_Presuncao_Acrescimo | Contabilidade & Fiscal | D-N125 | 1 campo novo: Limite_Receita_Trimestral |
| Cad_Reducao_Beneficio_Federal | Contabilidade & Fiscal | D-N127 e D-N133 | 1 campo novo: Data_Corte_Credito_Escriturado (31/12/2025); textos de Aliquota_Sistema_Padrao, Percentual_Acrescimo e Fundamento_Legal corrigidos (Decreto 12.808/2025 e Portaria MF 3.278/2025) |
| Mov_Credito_Fiscal | Contabilidade & Fiscal | D-N127 | 2 campos novos: ID_Reducao_Beneficio e Valor_Cancelado_Reducao |
| Cad_Beneficio_Fiscal_Pis_Cofins | Contabilidade & Fiscal | D-N128 | 1 campo novo: ID_Gasto_Tributario |
| Cad_Aliquota | Motores Transversais | D-N129 | Só texto: o segmento do contribuinte vale também para o adicional do IRPJ e para o limite de compensação |
| Cad_Empresa_Perfil_Fiscal | Contabilidade & Fiscal | D-N129 | Só texto: mesmo ajuste em ID_Segmento_Csll |
| Mov_Apuracao_Irpj_Csll_Item | Contabilidade & Fiscal | D-N129 | Só texto: o limite de compensação deixa de ser "30% fixo" e vem de Cad_Compensacao_Prejuizo_Parametro |
| Cad_Iss_Fixo_Tabela | Contabilidade & Fiscal | D-N130 | 6 campos novos (Faixa_Profissionais_Inicial e Final, Base_Calculo_Mensal, Aliquota, Eh_Valor_Unico_Por_Profissional e Uso_Restrito); textos de ID_Servico_Municipal e Valor_Por_Profissional |
| Mov_Cbs_Apuracao_Espelho_Conta | Contabilidade & Fiscal | D-N131 | 5 campos novos (ID_Cbs_Solicitacao, Data_Hora_Emissao, Data_Hora_Registro, Data_Hora_Atualizacao_Receita e NI_Consumidor); texto de ID_Origem_Debito com os 13 códigos |
| Cad_Integra_Contador_Configuracao | Contabilidade & Fiscal | D-N135 | 2 campos novos (Papel_Autor_Pedido e ID_Participante_Autor_Pedido); ID_Procuracao passa a opcional (obrigatória só quando o papel é procurador) |
| Mov_Simples_Transmissao | Contabilidade & Fiscal | D-N134 | 1 campo novo: ID_Integra_Contador_Servico |
| Mov_Mit_Apuracao | Contabilidade & Fiscal | D-N139 | 3 campos novos (Id_Apuracao_Receita, Protocolo_Encerramento e ID_Situacao_Apuracao_Receita); Status ganha encerramento_enviado; textos de Canal_Envio e Referencia_Canal |
| Mov_Dctfweb_Declaracao | Contabilidade & Fiscal | D-N139 | 2 campos novos (Canal_Transmissao e ID_Documento_Xml_Assinado); Status ganha transmitida_pelo_erp; textos de Canal_Retorno e Motivo_Canal_Manual |
| Cad_Classe_Sistema | Motores Transversais | D-N127, D-N129, D-N131 e D-N139 | 1 campo novo (Codigo_Externo_Integra_Contador); 4 domínios novos na lista de Dominio (seção 5) |

Nos documentos dos módulos cada entidade teve a tabela reescrita, com os campos novos marcados "Novo na revisão 5 (documento N, D-Nxxx)" e uma linha de resumo depois da tabela. Os 39 campos novos das alteradas incluem Trimestres_Em_Atividade, que substitui Meses_Em_Atividade_No_Ano; os 2 removidos são esse e Ajuste_Periodo.

### 5. Domínios

Quatro domínios novos entraram em Cad_Classe_Sistema.Dominio, todos referenciados por campo: **situacao_cadastral_cnpj** (aberto; valores iniciais ativa, suspensa, inapta, baixada e nula, a conferir na página da Receita), **situacao_solicitacao_cbs** (aberto; pendente, em processamento, concluída e erro, a confirmar com a página da situação da solicitação, que não foi lida), **tipo_operacao_integra_contador** (apoiar, consultar, declarar, emitir, monitorar e transmitir; o último a confirmar com o Catálogo) e **situacao_apuracao_mit** (aberto; só o valor 3, encerrada, que as páginas indicam).

Três domínios existentes mudaram: **origem_debito_cbs** passou de 8 para 13 valores, com o código numérico da Receita em Cad_Classe_Sistema.Codigo (o valor cancelamento saiu e entraram cancelamento_credito, cancelamento_rad e cancelamento_pcont, mais as três devoluções do perecimento CIF); **excecao_reducao_lc224** passou de 13 para 14 valores (suspensao_apenas_diferimento, IN RFB 2.305, art. 6º, e Decreto 12.808/2025, art. 13); **segmento_contribuinte_csll** passou de 5 para 6 valores (resseguradora_local_lc126, 9% desde 01/01/2027, Lei 15.525/2026). A lista completa está no documento 01, seção 21, e no anexo Excel.

### 6. O que mudou nos documentos dos módulos

| Documento | Revisão | Novas | Alteradas | Seção nova |
|---|---|---:|---:|---|
| 01 — Fase 0 | 54 | 1 | 4 | Seção 21 (revisão 5, com a tabela de domínios) |
| 10 — Contabilidade & Fiscal | 24 | 8 | 25 | Seção 28 |
| 08 — Contas a Pagar/Receber | 15 | 0 | 0 | Só texto: a matriz do limite de crédito passa a ser o Indicador_Matriz, e não o sufixo 0001 (D-N117) |

Os documentos de controle 14, 29, 31 e 45 foram atualizados, e os documentos 48, 49, 50 e 53 a 57 ganharam uma nota dizendo que as suas decisões foram aplicadas nesta revisão. No documento 10 também foram atualizados os parágrafos da carga da redução do art. 4º (Decreto e Portaria lidos) e do saldo de limite entre trimestres.

### 7. Ajustes feitos durante a consolidação

| Ponto | O que fiz | Por quê |
|---|---|---|
| Nome do campo booleano da SUP | `Valor_Unico_Por_Profissional` (D-N130) passou a `Eh_Valor_Unico_Por_Profissional` | A regra H2 da auditoria exige tipo numérico em campo com prefixo Valor_; o booleano segue o padrão Eh_ (como Eh_Aliquota_Referencia). O sentido aprovado é o mesmo |
| Procuração na configuração do Integra Contador | `Cad_Integra_Contador_Configuracao.ID_Procuracao` passou de obrigatório a opcional | D-N135: a procuração só é obrigatória quando o papel do autor é procurador; a regra fica na aplicação, não na estrutura |
| Corte mínimo da Contabilidade & Fiscal (documento 31) | O fecho das chaves obrigatórias passou de 54 para 57 entidades de fora do módulo: sai Cad_Procuracao (Jurídico) e entram Cad_Autoridade_Fiscal, Cad_Autoridade_Fiscal_Servico, Cad_Autoridade_Fiscal_Credencial e Cad_Dfe_Driver, todas da Fase 0 (Mov_Cbs_Solicitacao as exige) | Efeito das duas linhas acima. A lista de entidades de outros módulos do corte mínimo perde só a Cad_Procuracao; as quatro novas já estão na onda 0. O corte mínimo da Folha & RH não mudou (15 entidades) |
| Situação do dado no catálogo do Integra Contador | `Cad_Integra_Contador_Servico` ganhou Situacao_Dado e ID_Instancia_Aprovacao (13 para 15 campos), que a lista de campos da D-N134 não trazia | A D-N136 manda a carga entrar provisória e passar pela validação de dados legais, e isso só se faz com esses dois campos (Fase 0, seção 9), como nas outras entidades de parâmetro provisório |
| Tipo de Exige_Procuracao | `booleano, opcional` | A proposta dizia "sim/não, opcional"; usei o tipo booleano do dicionário |
| Ordem dos valores de Status | `transmitida_pelo_erp` entrou no início do Status da DCTFWeb, e `encerramento_enviado` entre arquivo_gerado e encerrada_no_ecac no MIT | A proposta só dizia que os valores entram; a ordem segue o ciclo da declaração |
| Descrições de campos antigos | Aliquota_Sistema_Padrao e Percentual_Acrescimo (documento 53), Canal_Envio e Canal_Retorno (documento 57) e outros textos de "hoje só manual" foram reescritos | Os textos antigos contradiziam as decisões novas |

### 8. O que não entrou e o que continua provisório ou em aberto

**Cargas de dados (não são estrutura).** O dicionário não guarda linhas de dados, então estas cargas, desenhadas nos documentos de origem, esperam a etapa de carga e entram todas como provisórias, com validação do contador: tabela do ISS fixo da SUP de São Paulo (142 linhas de 2026, mais os códigos 01546 e 01627 só com fim de vigência em 31/12/2025; documento 55); catálogo de 34 itens do Anexo Único da IN 2.305 (documento 53); carga genérica de Cad_Reducao_Beneficio_Federal a partir dos arts. 3º a 12 do Decreto 12.808/2025 (D-N133, documento 56); 14 serviços do Integra Contador (D-N136, documento 57); valores do MEI de 2027 a 2033 (D-N107); alíquotas de CSLL anteriores a 01/04/2026, o adicional zero da resseguradora local desde 01/01/2030 e o limite de compensação (documento 54); valores iniciais dos quatro domínios novos e dos 13 códigos de origem do débito da CBS; prazos de 20/12/2026 e 20/01/2027 em Mov_Obrigacao_Prazo_Empresa (D-N110).

**Sem desenho por falta de fonte.** PGMEI (sentido do indicador de benefício e resposta da dívida ativa) entra só no catálogo de serviços, sem campo (documento 57). Os pares de código de dados de teste da DCTFWeb (40 e GERAL_MENSAL, 50 e PF_MENSAL) não foram carregados em Codigo_Externo_Integra_Contador.

| Ponto | Situação | O que falta |
|---|---|---|
| Integra Contador (Serpro) | Catálogo, serviços e papéis entram como parâmetro e provisório | Catálogo de Serviços oficial, Swagger, páginas de autenticação e respostas, e as páginas dos outros 22 sistemas |
| API de Débitos da CBS | Situação da solicitação em domínio aberto | Páginas de pagamentos e da situação da solicitação (a ferramenta só abre o link que aparece na mensagem) |
| Redução do art. 4º por produto | Estrutura pronta; carga genérica só do Decreto | Demonstrativo de gastos tributários da LOA 2026 e orientação da Receita |
| Lucro presumido, CSLL de 2026 | Limite anual de R$ 3,75 milhões segue como hipótese provisória | Contador: limite anual da CSLL em 2026; MP 1.303/2025 (produziu efeitos?) e tratamento antes de 2027 |
| ISS fixo da SUP | Estrutura por faixa de profissionais pronta | Contador: se o valor da faixa multiplica a quantidade de profissionais ou é o total; significado de "uso restrito"; tabela de 2027 e série desde 2004 |
| Simples Nacional 2027 | D-N106 com validação até 12/2026; lista de segregações provisória | Art. 30 da Resolução CGSN 140, Manual do PGDAS-D e do DAS-MEI de 2027 e texto dos artigos revogados do regime de caixa |
| Situação cadastral do CNPJ | Domínio aberto | Lista oficial de valores; Anexo III antigo da IN RFB 2.119/2022 (para saber o que a IN 2.345 mudou) |
| JCP e tributação favorecida | Sem mudança nesta revisão | Valores da TJLP, IN RFB 1.700, art. 75, IN RFB 1.037 atual e saída dos Emirados Árabes Unidos |

As decisões D-N106 a D-N117 e D-N125 a D-N139 estão respondidas e aplicadas. Nenhuma decisão nova ficou aberta por causa da consolidação.

### 9. O que foi regerado

Modelo e auditoria (846 entidades, 9.018 campos, 2.389 FK, 0 achados); 77 diagramas ER por módulo; os 15 documentos do modelo entidade-relacional; DDL nos dois dialetos (um arquivo por onda mais o de comentários); o plano de implementação (documento 31, com a nova contagem de tabelas por onda e o novo corte mínimo) e a auditoria reconstruída (documento 29). Os números por onda do plano foram conferidos pela mesma fórmula da revisão 3.

Anexos desta entrega: planilha Excel com as entidades novas (com todos os campos), as alteradas e os domínios; DDL (SQL Server e PostgreSQL); diagramas; documentos do modelo entidade-relacional em Word; e os Word dos documentos de módulo alterados.

### 10. Fontes e verificação

Fontes: documentos 48 a 50 e 53 a 57, com os textos oficiais que Alberto enviou ou colou (Resolução CGSN 190/2026, Ajuste SINIEF 12/2015, manual da Dimob, perguntas e respostas do CNPJ alfanumérico, INs RFB 2.305, 2.306 e 2.345, Lei 15.525/2026, Decreto 12.808/2025, Portaria MF 3.278/2025, leiaute v1.1 da API de Débitos da CBS e páginas de cenários do Integra Contador). Conferi a consolidação por recontagem: os totais do modelo regerado batem com a soma das entidades novas e dos campos novos dos documentos de módulo (837 + 9 = 846; 8.857 + 124 + 39 − 2 = 9.018; 2.352 + 37 = 2.389), as 29 entidades alteradas conferem campo a campo com a especificação (adicionados, removidos e descrições alteradas), e a auditoria rodou sobre os Markdown regerados sem achados.

**Não verificado.** Os valores provisórios da seção 8 vêm das fontes citadas nos documentos de origem e dependem do texto oficial ainda ausente e do contador; nada do que o Serpro não publicou (Catálogo, Swagger, respostas) foi inventado.

## Revisão 17: documento 89

*Origem: documento 89 (`89-Consolidacao-Revisao-17`), título original: Consolidação da Revisão 17 do Dicionário — Documento 89.*

*Relatório da consolidação feita em 20/10/2026, depois do "Verificar inconsistencia e consolidar" de Alberto para os documentos 84 a 88 (decisões D-N259 em diante). Não altera decisões: registra o que mudou, o que ficou de fora e por quê, as inconsistências achadas, os números e os testes.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

O dicionário passou de **900 para 907 entidades**: 8 entidades novas e 1 que saiu (`Cad_Lalur_Tabela_Dinamica`, substituída pelas tabelas dinâmicas gerais da ECF). Os campos passaram de **9.672 para 9.760**, os campos de referência (FK) de **2.596 para 2.624**, os domínios de **260 para 266** e as entidades mestres de **180 para 183**. As referências genéricas seguem em **50**. Foram alteradas **25 entidades existentes**: 5 na Fase 0 (documento 01), 13 em Contabilidade & Fiscal (documento 10) e 7 em Folha & RH (documento 11). A auditoria acusou 6 achados na primeira passada (campos de referência novos sem o prefixo `ID_`, regra D2), corrigidos antes de fechar, e terminou com **0 achados**.

O DDL foi regerado: **1.090 tabelas físicas**, **2.807 chaves estrangeiras**, **2.872 índices** e **7.816 comentários**. O PostgreSQL 16 executou os oito arquivos de onda e o de comentários, em ordem, sem erro. O T-SQL (**14.586 comandos**) foi lido por um analisador sem erro; **não foi executado** num SQL Server, e a primeira execução continua para a equipe.

**Como entendi o pedido.** "Verificar inconsistência e consolidar" são duas tarefas em ordem. Primeiro conferi as decisões dos documentos 84 a 88 entre si e com o dicionário (seção 4). Depois consolidei **só o que tem resposta sua e desenho completo de campos**. Onde a decisão está tomada mas o documento só dá o nome da entidade e uma estimativa de campos (por exemplo, "cerca de 8 campos"), não inventei a lista: ela está no **documento 90, para a sua aprovação**, e entra numa revisão 18. Onde não houve resposta, nada entrou. Se a leitura estiver errada e você quiser que eu aplique o documento 90 já, basta dizer.

### 2. O que mudou no dicionário

#### 2.1 Entidades novas (8, todas em Contabilidade & Fiscal, onda 3)

| Entidade | Campos | Decisão | O que guarda |
|-----------------------------|-------|---------------|--------------------------------------------------|
| `Cad_Desif_Instituicao_Enquadramento` | 10 | D-N259 a D-N262 | Histórico do tipo e do enquadramento da instituição na DES-IF, com vigência; confirmação do contador na própria linha; aviso e não bloqueio |
| `Cad_Obrigacao_Leiaute_Registro` | 14 | D-N318 | Registros de cada versão de leiaute de uma obrigação (a ECF entra como mais uma obrigação, leiaute 12) |
| `Cad_Obrigacao_Leiaute_Campo` | 14 | D-N318 e D-N319 | Campos de cada registro: tipo, tamanho, obrigatório, valores válidos |
| `Cad_Ecf_Tabela_Dinamica` | 6 | D-N321 | Uma linha por tabela dinâmica da ECF (uma aba da planilha) |
| `Cad_Ecf_Tabela_Dinamica_Linha` | 15 | D-N321 | Linhas das tabelas dinâmicas, com vigência; recebe as linhas do M300 e do M350 |
| `Cad_Ecf_Parte_B_Relacionamento` | 8 | D-N321 | Relacionamento da tabela padrão da Parte B |
| `Mov_Ecf_Importacao_Registro` | 6 | D-N317 e D-N319 | Cada linha de cada registro importado dos blocos X, Y e W, exatamente como veio |
| `Mov_Ecf_Importacao_Registro_Campo` | 6 | D-N319 | Um campo por linha importada (`Eh_Alterado` marca o que mudou numa importação derivada) |

**Saiu:** `Cad_Lalur_Tabela_Dinamica` (9 campos, revisão 15). `Mov_Lalur_Lancamento_Parte_A.ID_Lalur_Tabela` passa a apontar para `Cad_Ecf_Tabela_Dinamica_Linha`; o valor antigo `compensacao` virou `compensacao_prejuizo` e o tipo de lançamento ganhou `lucro`. Conta: 79 campos novos, 9 que saem e 18 de saldo nas entidades existentes dão os 88 a mais.

#### 2.2 Campos novos, que saem e renomeados nas entidades existentes

| Entidade | Mudança | Decisão |
|----------------------------------------|----------------------------------------|---------------------|
| `Cad_Desif_Instituicao` | Saem `ID_Tipo_Instituicao`, `Enquadramento` e `Fundamento_Enquadramento` (vão para a entidade de histórico) | D-N259 |
| `Cad_Participante_Situacao_Cnpj` | Novos `Origem` {consulta_receita, ajuste_manual} e `ID_Usuario_Ajuste`; `ID_Consulta` fica vazio no ajuste manual | D-N272, D-N274 a D-N276 |
| `Mov_Documento_Fiscal` | Novos `Situacao_Idoneidade` {idoneo, nao_idoneo, a_reavaliar} e `Motivo_Situacao_Idoneidade` | D-N272, D-N274 a D-N276 |
| `Cad_Dfe_Parametro_Regra` | Novo `ID_Situacao_Cadastral_Impeditiva` (substitui a D-N132) | D-N272 |
| `Cad_Redutor_Base_Dere` | Novo `ID_Cod_Trib`: o redutor passa a variar por tipo de informação e por período | D-N273 |
| `Cad_Aliquota` | Novos `Eh_Suspensao` (exige percentual zero) e `ID_Natureza_Aliquota` {efetiva, teste} | D-N277, D-N279, D-N291, D-N292 |
| `Cad_Rh_Parametro_Jornada` | Novos `ID_Filial`, `ID_Modo_Composicao_Noturna`, `Duracao_Hora_Noturna_Minutos` e `Minutos_Hora_Aula`; ordem de busca: filial com categoria, categoria, filial, empresa | D-N293, D-N294, D-N297 a D-N299 |
| `Cad_Vinculo_Emprego` | Sai `Conta_Cota_Pcd`; `Regime_Previdenciario` vira `ID_Regime_Previdenciario` (domínio) | D-N300, D-N305 |
| `Cad_Vinculo_Temporario`, `Cad_Vinculo_Estatutario`, `Mov_Rh_Processo_Trabalhista_Contrato` | `Hipotese_Legal`, `Tipo_Plano_Rpps` e `Regime_Previdenciario` viram referências a domínios de `Cad_Classe_Sistema` (`ID_Hipotese_Legal`, `ID_Tipo_Plano_Rpps`, `ID_Regime_Previdenciario`) | D-N305 |
| `Cad_Participante_Vinculacao` | Novos `ID_Usuario_Confirmacao` e `Data_Hora_Confirmacao`: só o contador cria e altera | D-N312, D-N313, D-N325 |
| `Cad_Obrigacao_Leiaute_Versao` | `Codigo_Versao_Arquivo` passa de 3 para até 4 caracteres; novos `Data_Edicao_Manual`, `Situacao_Dado` e `ID_Instancia_Aprovacao`; a ECF entra como obrigação | D-N318 |
| `Mov_Ecf_Importacao_Bloco` | `Versao_Leiaute` vira `ID_Leiaute_Versao`; novos `ID_Importacao_Origem` e `Motivo_Alteracao` (importação derivada) | D-N318, D-N322 |
| `Cad_Plano_Referencial` | `Segmento` vira `ID_Segmento` (domínio de 9 segmentos) | D-N321 |
| `Cad_Plano_Referencial_Conta` | Novos `Tipo_Conta`, `Nivel` e `Orientacoes` | D-N321 |
| `Mov_Lalur_Lancamento_Parte_A` | `ID_Lalur_Tabela` aponta para a linha da tabela dinâmica geral | D-N321 |

#### 2.3 Domínios (6 novos, 2 ampliados)

Novos em `Cad_Classe_Sistema.Dominio`: `natureza_aliquota` (efetiva, teste), `modo_composicao_noturna` (composto, soma), `hipotese_legal_temporario`, `plano_rpps`, `regime_previdenciario` (todos com o código do eSocial) e `segmento_plano_referencial` (nove segmentos). Ampliados: `indicador_perfil_ecf`, de 9 para 28 valores (um por indicador de sim ou não do registro 0020 do leiaute 12), e `parametro_ecf`, com `limite_cartao_exterior_anual`. Os nomes dos 20 valores novos do perfil foram escritos por mim a partir do nome do campo do manual (cada um traz o nome do campo entre parênteses no anexo do documento 01) e valem como rótulo: o contador pode ajustá-los sem mudar a estrutura.

#### 2.4 Alterações só de texto

Regras da nota de aluguel (`Mov_Locacao_Faturamento`, `Mov_Nfse_Unidade_Imobiliaria`, `Mov_Nfse_Dps`, D-N270 e D-N271); texto de `Cad_Rh_Regra_Hora_Extra` (cálculo composto, D-N297); obrigatoriedade da cota de pessoa com deficiência derivada do cadastro (`Cad_Rh_Estabelecimento_Esocial`, D-N300); `Cad_Ecf_Parametro` (vigência desde 01/01/2026, fonte no manual, D-N310 e D-N323); `Mov_Ecf_Perfil_Indicador` e `Mov_Ecf_Importacao_Bloco` (conferência de 21 linhas, regra do Y520, D-N309, D-N311, D-N315, D-N324); lista de tipos de vinculação (D-N325); a tabela de conferência do documento 10, de 8 grupos para 21 linhas.

### 3. O que ficou de fora e por quê

#### 3.1 Decidido por Alberto, mas sem lista de campos aprovada (documento 90)

| Decisão | O que falta |
|-----------------------|-----------------------------------------------------------------------------|
| D-N269 e D-N278 | `Cad_Lista_Legal_Item` (com `ID_Aliquota`) e `Cad_Taxa_Depreciacao_Cbs`: o documento 86 dá os nomes e as regras, não os campos |
| D-N280 e D-N281 | Coeficiente do crédito presumido por ano e categoria e `Permite_Ressarcimento`: falta dizer em que entidade moram |
| D-N283 | `Mov_Agencia_Turismo_Repasse` (cerca de 8 campos) |
| D-N284 | Auto de infração e procedimento fiscal (cerca de 8 a 10 campos) |
| D-N285 a D-N290 | `Cad_Regra_Operacao_Equiparada_Cbs`, `Tipo_Onerosidade`, opção da doação com origem e confirmação, e `Regra_Fornecimento_Gratuito_Cbs` no participante (6 campos em entidades existentes) |
| D-N295 e D-N296 | Alíquota do Imposto Seletivo e do IPI pelo item da lista legal, com NBS nos serviços; depende da D-N269 |
| D-N301 a D-N303 | `Cad_Esocial_Ocorrencia`, `Mov_Esocial_Evento_Ocorrencia` (cerca de 14 campos) e o texto de `Evento_Importado` |

#### 3.2 Sem resposta de Alberto (nada entrou)

D-N249 a D-N253, D-N257, D-N258 e D-N263 (locação, DeSTDA, MEI, tabela oficial vencida e `Mov_Nfse_Dps.Versao_Leiaute`), D-N267 (desenho do módulo de Comércio Exterior, em documento próprio) e D-N268 (`Cad_Participante_Qualificacao_Cbs`, sem confirmação expressa).

#### 3.3 Adiado por Alberto

D-N282, split payment (arts. 28 a 30 do Decreto 12.955/2026): reabrir com a regulamentação definitiva ou com cliente prestador de pagamento. A informação de que a entrada foi adiada para 2028 é dele, não conferida no texto legal.

### 4. Inconsistências achadas na verificação

| Nº | Achado | Tratamento |
|------|-----------------------------------------------|-----------------------------------------------|
| 1 | O documento 88 dá `Codigo_Tabela` como "até 10", mas a aba `ParteB_Padrao` tem 13 caracteres | Apliquei "até 20" |
| 2 | O documento 88 conta 27 campos para as duas entidades do leiaute; a lista tem 28 (14 em cada) | Vale a lista; a contagem do documento 88 era a errada |
| 3 | Os campos novos de referência da primeira versão não tinham o prefixo `ID_` (6 achados da regra D2 da auditoria) | Renomeados: `ID_Natureza_Aliquota`, `ID_Modo_Composicao_Noturna`, `ID_Regime_Previdenciario` (2 entidades), `ID_Tipo_Plano_Rpps` e `ID_Hipotese_Legal` |
| 4 | A D-N301 substitui a regra de 19/10/2026 (S-2200 do vínculo importado só depois da confirmação do lote pelo RH), mas a D-N301 ficou fora | **Divergência conhecida:** `Evento_Importado` (documento 11) segue com a regra antiga até a aprovação do documento 90 |
| 5 | O texto de apoio do manual da ECF cita um X291 que não existe no PDF nem no Word | Ignorado (D-N324); nenhuma entidade nem valor usa o X291 |
| 6 | O manual da ECF, lido ao pé da letra, não deixa informar as linhas R e P do Y520 ao mesmo tempo; a decisão de Alberto (convivem) vale | Conferência só em aviso (D-N315); teste no validador da Receita fica com o contador |
| 7 | `Enquadramento_Confirmado_Em` (D-N241) e o campo `Enquadramento` na instituição ficariam duplicados com a entidade nova | D-N259 substitui a D-N241; os três campos saíram da instituição |
| 8 | Menções restantes a `Cad_Lalur_Tabela_Dinamica`, `Conta_Cota_Pcd`, `Versao_Leiaute` (do bloco da ECF) e aos nomes renomeados | Conferi: só aparecem nas notas de revisão e na descrição histórica; nenhuma referência quebrada |
| 9 | Os valores de `natureza_aliquota` na carga (CBS 0,9% e IBS 0,1% em 2026) vêm de fonte secundária | Mantidos como teste, com a marca de a conferir na descrição de `ID_Natureza_Aliquota` |
| 10 | O valor 4 (spsmfa) de `regime_previdenciario` no S-2500 não foi conferido no leiaute | Registrado na descrição do campo; a validação do evento decide |

### 5. Auditoria

Primeira passada: 6 achados (item 3 da seção 4). Depois da correção: **0 achados em aberto**. As regras de nome e de domínio seguem o padrão (os domínios novos são valores de `Cad_Classe_Sistema.Dominio`; os booleanos `Eh_Suspensao` e `Eh_Alterado` usam o prefixo permitido).

### 6. Efeito no plano de implementação

Nenhuma entidade mudou de onda e as 62 chaves estrangeiras que esperam a onda de destino são as mesmas. Onda 0: de 1.619 para 1.626 campos e de 362 para 365 chaves estrangeiras. Onda 3 (Contabilidade & Fiscal): de 391 para 398 entidades, de 87 para 90 mestres, de 4.635 para 4.713 campos e de 1.161 para 1.180 chaves estrangeiras. Onda 6 (Folha & RH): de 1.130 para 1.133 campos e de 311 para 317 chaves estrangeiras.

### 7. Números

| | Revisão 16 | Revisão 17 |
|----------------------------------------------------------|---------------------|---------------------|
| Entidades | 900 | 907 |
| Campos | 9.672 | 9.760 |
| Campos de referência (FK) | 2.596 | 2.624 |
| Referências genéricas | 50 | 50 |
| Domínios em `Cad_Classe_Sistema` | 260 | 266 |
| Entidades mestres | 180 | 183 |
| Tabelas físicas | 1.080 | 1.090 |
| Chaves estrangeiras no DDL | 2.776 | 2.807 |
| Índices no DDL | 2.840 | 2.872 |
| Comentários de coluna no DDL | 7.731 | 7.816 |
| Comandos T-SQL lidos pelo analisador | 14.428 | 14.586 |
| Achados da auditoria (final) | 0 | 0 |

Revisões dos documentos: Fase 0 de 64 para 65, Contabilidade & Fiscal de 34 para 35 e Folha & RH de 26 para 27; Compras (23), Jurídico (7) e os demais seguem como estavam.

### 8. Perguntas depois da consolidação

| Nº | Situação |
|---------------------------------------|-------------------------------------------------------------|
| Q84-5 | **Aberta**, do contador: quando o enquadramento muda dentro do semestre do Módulo 1, o arquivo usa a linha da última competência (provisório) |
| Q80-1 | **Aberta**, do contador: regra da NFTS no R-2010 (D-N242); vale o tratamento provisório da D-N240 |
| Q80-5 | **Aberta**, de Alberto e do contador: quais clientes equiparados existem e o que já foi entregue |
| Q86-6 | **Aberta**: "tipo de informação" do redutor da DeRE é o `codTrib`? (o campo `ID_Cod_Trib` muda de referência se for outra classificação) |
| Q87-13, Q87-18, Q87-21 a Q87-23, Q87-27 | **Abertas** (RH, contador e fontes externas, documento 87) |
| Q70-1, Q70-13 e Q85-1 a Q85-9 e Q85-13 | **Abertas** (perfis de cliente, textos que faltam, locação e MEI) |
| Aprovações do contador | Limites da ECF (provisório), incisos do art. 4º da Lei 14.596, teste do Y520 no validador, conferência da carga do leiaute e das tabelas dinâmicas |
| Manual do eSocial | Código de "registro já existe", serviço de consulta por trabalhador e caminho de correção da matrícula (D-N301 a D-N303) |
| Documento 90 | **Para a sua aprovação**: campos das entidades da seção 3.1 |

O PDF oficial da NT 04/2026 não foi aberto (só a notícia); nada do dicionário depende dele hoje. A primeira execução do DDL num SQL Server continua para a equipe.

### 9. O que ficou para depois e a carga da ECF

- **Carga do leiaute 12 da ECF** (D-N320) e **carga das 78 tabelas dinâmicas** (D-N321): não foram geradas na consolidação em si, mas foram geradas em seguida, no mesmo dia, como arquivos CSV provisórios (seção 9.1).
- **Modelo ER do módulo Contabilidade & Fiscal no Project:** regerado localmente, mas não regravado no Project (o Project está acima do limite).


#### 9.1 Carga provisória da ECF (gerada depois da consolidação)

Os arquivos de carga das duas decisões saíram em pacote próprio (`Revisao17-Carga-ECF.zip`, com LEIAME). **Nada entrou no dicionário nem no banco**: são CSV com chaves naturais, para a importação trocar pelos identificadores. Tudo sai `provisorio` até o contador validar.

| Carga | Arquivos | Linhas |
|------------------------------------|------------------------------------------|----------------------|
| Leiaute 12 (manual de 622 páginas) | versão, registros, campos | 1 · 188 · 1.122 |
| Tabelas dinâmicas (planilha de 24/09/2026, 27.842 linhas) | planos, contas dos planos, tabelas, linhas, relacionamento da Parte B | 18 · 12.744 · 78 · 4.475 · 904 |

O leiaute foi conferido por três testes: os 188 registros do manual foram lidos, a numeração dos campos é sequencial em todos e o campo REG confere com o código do registro (a exceção é o Y681, cujo REG diz X681 no manual). A carga não corrige o que a Receita publicou: o que é estranho vai para os arquivos de pendências (205 linhas no leiaute e 31 nas tabelas dinâmicas).

**Três pontos para Alberto:**

### 1. **Tipo NS.** O manual distingue `N` (sem sinal) de `NS` (numérico com sinal), em 34 campos; o dicionário só tem `caractere` e `numerico`. A carga grava `numerico`. Proposta (não feita): acrescentar `numerico_com_sinal` ao domínio, numa revisão 18. 2. **Plano compartilhado por segmentos diferentes.** As abas L100B, P100B e U100B são idênticas e de segmentos diferentes, e o mesmo vale para L100C e U100C. O plano compartilhado não pode ter um segmento só, e ficou sem segmento; o título da aba fica em `Cad_Ecf_Tabela_Dinamica`. Se o segmento precisar valer por aba, o desenho muda. 3. **Vigência do leiaute.** O manual fixa a validade por período da escrituração (ano-calendário 2025 e situações especiais de 2026), não por data. A carga grava início em 01/01/2025 e fim em 31/12/9999 (convenção da Fase 0); o contador confirma.

Entre as pendências do leiaute, as que mais pedem o contador: a obrigatoriedade condicional do CEBAS (0020) e do V100 (gravada como falso), os 45 registros em que a ocorrência do bloco difere da tabela de hierarquia (a carga usa o bloco) e os níveis de X451 e Y650 (bloco 3, tabela 2; a carga usa o bloco).

### 10. Documentos atualizados

- **Dicionário:** documento 01 (Fase 0, revisão 65), documento 10 (Contabilidade & Fiscal, revisão 35) e documento 11 (Folha & RH, revisão 27). Os documentos 03, 08 e 21 não mudaram.
- **Desenho:** documentos 84 a 88 (nota de consolidação no cabeçalho).
- **Relatórios:** documento 14 (seção da revisão 17), documento 29 (parágrafo), documento 31 (números das ondas e do DDL) e documento 45 (nota e perguntas).
- **Novo:** documento 89 (este) e documento 90 (campos propostos, para aprovação).
- **Modelo ER e diagramas:** regerados; o texto da revisão muda em todos os módulos, e mudam o conteúdo da Fase 0, de Contabilidade & Fiscal e de Folha & RH.

### 11. Espaço no Project

O Project continua acima do limite de 2.000.000 de unidades; nada foi apagado. Os documentos 59 a 90 (novos) **não estão no Project**. Os documentos 01, 10, 11, 14, 29, 31 e 45, que já existiam, são regravados no lugar.

## Revisão 19: documento 95

*Origem: documento 95 (`95-Consolidacao-Revisao-19`), título original: Consolidação da Revisão 19 — Documento 95.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 21/10/2026, do que ficou de fora e de como conferi. A revisão 19 aplica o documento 90 (que você aprovou nas Q90-1 a Q90-6) e as decisões do documento 91 e do documento 87 que já tinham lista de campos vista por você. Tudo o que não tinha vai para o documento 96, como proposta, e **não altera o dicionário**.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

| | Revisão 18 | Revisão 19 | Diferença |
|---|---:|---:|---:|
| Entidades | 907 | 915 | +8 |
| Campos | 9.765 | 9.878 | +113 |
| Campos de referência (FK) | 2.627 | 2.654 | +27 |
| Domínios | 268 | 272 | +4 (5 novos, 1 saiu) |
| Entidades mestres (com tabela de versão) | 183 | 184 | +1 |
| Tabelas no DDL | 1.090 | 1.099 | +9 |

Auditoria: **0 achados**. DDL: 1.099 tabelas, 2.838 chaves estrangeiras, 2.908 índices e 7.934 comentários; **PostgreSQL 16 sem erro**; T-SQL só lido pelo analisador (14.780 comandos, nenhum erro de leitura). Módulos alterados: Fase 0 (revisão 67), Contabilidade & Fiscal (37), Folha & RH (28), CRM & Vendas (18) e Compras (24).

Os 113 campos novos são 99 nas oito entidades novas e 14 em entidades que já existiam (um campo saiu e outro entrou em `Cad_Rh_Parametro_Jornada`, saldo zero).

### 2. Como li o "consolidar"

Você escreveu só "consolidar", depois de responder às perguntas abertas. Entendi: aplicar tudo o que você aprovou **e que eu já tinha desenhado em campos que você viu**. Quando a decisão não tinha lista de campos vista (porque você a tomou depois do desenho, ou porque pediu um documento à parte), não escrevi campos por conta própria: está no documento 96. Se você queria que eu entrasse com esses itens também, diga, e eu aplico na revisão 20 com a aprovação do documento 96.

### 3. O que entrou

#### 3.1 Entidades novas (8, 99 campos)

| Entidade | Módulo | Campos | Decisão |
|---|---|---:|---|
| `Cad_Credito_Presumido_Categoria` | Contabilidade & Fiscal | 10 | D-N334 (Q90-1): categoria, coeficiente por ano, ressarcimento, fundamento legal, situação do dado, instância de aprovação e vigência |
| `Cad_Lista_Legal_Item` | Contabilidade & Fiscal | 17 | D-N269 e Q90-2 (mestre): itens das listas legais por NCM e NBS |
| `Cad_Taxa_Depreciacao_Cbs` | Contabilidade & Fiscal | 11 | D-N269: Anexo I do decreto |
| `Cad_Regra_Operacao_Equiparada_Cbs` | Contabilidade & Fiscal | 13 | D-N285 e Q90-5 (condições como colunas) |
| `Mov_Agencia_Turismo_Repasse` | Contabilidade & Fiscal | 13 | D-N283 e Q90-3 (13 campos) |
| `Mov_Auto_Infracao` | Contabilidade & Fiscal | 12 | D-N284 e Q90-4 (`Tipo_Registro` e `Orgao_Autuante` mantidos) |
| `Cad_Esocial_Ocorrencia` | Folha & RH | 11 | D-N301 e D-N302: catálogo das ocorrências do retorno do eSocial, com vigência |
| `Mov_Esocial_Evento_Ocorrencia` | Folha & RH | 12 | D-N302: ocorrências recebidas por evento |

#### 3.2 Entidades que já existiam e mudaram (6 com campo, 4 só com texto)

| Entidade | Mudança | Decisão |
|---|---|---|
| `Cad_Credito_Presumido_Ibs_Cbs` | +`ID_Categoria_Credito_Presumido` (obrigatório; ver seção 5) | D-N334 |
| `Mov_Nota_Fiscal_Saida_Item` | +5 campos: `Tipo_Onerosidade`, `Opcao_Doacao_Cbs`, `Origem_Opcao_Doacao`, `ID_Usuario_Confirmacao`, `Data_Hora_Confirmacao` | D-N285 e D-N286 |
| `Cad_Participante` | +`Regra_Fornecimento_Gratuito_Cbs` | D-N290 |
| `Cad_Rh_Parametro_Jornada` | −`ID_Modo_Composicao_Noturna`; +`Aplica_Hora_Noturna_Na_Prorrogacao` (booleano) | D-N335 (Q87-27) e D-N339 (Q87-13) |
| `Mov_Apuracao_Irpj_Csll` | +4 campos: plano patrimonial, plano de resultado, usuário e data e hora da confirmação do contador | D-N336 (Q91-10) |
| `Cad_Plano_Referencial` | +`Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia`; virou tabela de janela (sem versão própria), com vigência para o plano inteiro e outra nas contas | D-N338 (Q91-5) |
| `Mov_Nota_Fiscal_Entrada`, `Mov_Esocial_Evento`, `Cad_Rh_Regra_Hora_Extra`, `Cad_Conta_Contabil_Referencial` (e o texto de `Cad_Ecf_Tabela_Dinamica` e de `Cad_Obrigacao_Leiaute_Versao`) | Só descrição: nota de entrada vale para qualquer nota de entrada (D-N280); vínculo importado (D-N301, D-N303); hora extra só composta (D-N335); código fora do plano referencial **bloqueia** (D-N337, Q91-4); segmento e versão do leiaute escolhida pelo operador (D-N333 e D-N340, Q91-6) | — |

#### 3.3 Domínios

Cinco novos: `tipo_lista_legal`, `tipo_operacao_equiparada`, `efeito_credito_operacao`, `criterio_base_operacao` e `categoria_credito_presumido` (produtor_rural, residuos, bens_usados, transportador_autonomo). Um saiu: `modo_composicao_noturna` (D-N335).

#### 3.4 Carga da ECF

Regerada e comparada com a da revisão 18: mudaram **só** a vigência do plano referencial e **9 células de segmento** (as abas M300, M350 e N630, A, B e C, da D-N333). O resto bateu linha a linha. Pacote `Revisao19-Carga-ECF`.

#### 3.5 Documentos atualizados

Dicionário: documentos 01, 03, 05, 10 e 11. Contagens e quadro de ondas: documento 31. Histórico: documento 14, com a seção "Consolidação da revisão 19" (D-N334 a D-N341). Auditoria: documento 29. Pendências: documento 45. Os documentos 90 e 91 receberam o aviso de que foram aplicados.

### 4. O que ficou de fora, e por quê

| Item | Por que não entrou | Onde está |
|---|---|---|
| Redutor da DeRE por contas (Q86-6, D-N341) | Decisão tomada depois do desenho, sem lista de campos vista; e a minha leitura inicial estava errada (um parâmetro da lei não aponta para conta da empresa) | Documento 96, seção 2 |
| Sufixo `Com_Sinal` (D-N326) | Falta decidir em quais campos entra, porque o nome do campo no leiaute não muda; minha lista de candidatos tinha erro | Documento 96, seção 3 |
| Cadeia do lucro real da ECF (documento 93, D-N332) | As Q93-1 a Q93-8 não foram respondidas | Documento 93 |
| D-N249 a D-N253, D-N257, D-N258, D-N263, D-N267, D-N268 e Duimp | Você pediu detalhar em documento específico | A escrever depois; o cruzamento com os seus perfis está no documento 94 |
| D-N282 (split payment) | Adiado por você para janeiro de 2028 | Sem mudança |
| Respostas da Q85 e da Q87 (21/10/2026) | Registradas no documento 14; não pediram campo novo | Documento 14 |

### 5. Pontos que decidi sem você, e que você pode reverter

- **Campos de `Cad_Credito_Presumido_Categoria`.** Você viu quatro itens (categoria, coeficiente, ressarcimento, vigência); os demais (a chave, o fundamento legal, a situação do dado e a instância de aprovação) são meus, pelo padrão das outras entidades de parâmetro.
- **`ID_Categoria_Credito_Presumido` ficou obrigatório** no código cCredPres. A tabela tem 13 códigos e o domínio tem quatro categorias; se algum código não couber, o campo obrigatório força uma classificação errada. Proponho torná-lo opcional (documento 96, Q96-9).
- **`Aplica_Hora_Noturna_Na_Prorrogacao`** é nome meu.
- **`Cad_Plano_Referencial` como tabela de janela, sem versão própria** (as contas dentro dele já tinham vigência). Se você preferia o padrão de mestre com versão, é troca pequena.
- **Numeração das decisões.** Usei D-N334 a D-N341 no documento 14. A D-N340 (Q91-6) estava sem número no primeiro texto e corrigi.
- **Documento 31.** A frase "69 entidades com campo de código identidade" já estava velha (o modelo dá 74 na revisão 19) e eu **não mudei**: só acrescentei a frase das cargas novas. Corrijo se você aprovar.

### 6. Como conferi

- **Auditoria** do dicionário: regras de vigência (B1, B4), nomes de referência (D2) e tipo numérico para valores (H2). 0 achados.
- **PostgreSQL 16:** o DDL completo roda sem erro. **SQL Server:** o T-SQL foi lido pelo analisador (14.780 comandos, nenhum erro), mas **ninguém executou** ainda num SQL Server: é a primeira execução que a equipe tem de fazer.
- **Contagens** conferidas contra o quadro de ondas do documento 31 (915 entidades, 184 mestres, 1.099 tabelas, 9.878 campos, 2.654 chaves). As contagens do relatório batem com a diferença que o modelo calcula entre as revisões 18 e 19.
- **Carga:** diferença com a revisão 18 só nos pontos da seção 3.4.

### 7. Perguntas abertas depois desta revisão

- Documento 96: Q96-1 a Q96-9.
- Documento 93: Q93-1 a Q93-8 (cadeia do lucro real).
- Documento 94: a fila de desenho dos seus perfis (Q94-1 a Q94-7).
- Documento específico de Comércio Exterior, qualificação do participante e demais itens que você mandou detalhar (cobertos pelo documento 94, blocos B1 e B2).
- Os oito perfis que você não marcou (documento 94, seção 2.3) e a Q70-13 (textos da LC 225, do Decreto 13.133, consolidação com o 13.075 e Anexos I a XV da LC 214).
- Do contador: limites da ECF, incisos do art. 4º, teste do Y520, Q80-1 e as funções da cadeia do documento 93.
- Da equipe: primeira execução do DDL em SQL Server.

### 8. Limites

O Project está acima do limite de espaço: os documentos 90 a 96 ficam só locais e em Word. Os documentos do dicionário e o histórico foram reescritos no Project. Nenhum dado de cliente foi usado. As contagens são do modelo gerado, e o modelo é gerado a partir dos documentos: se um campo estiver errado no documento, estará errado em tudo.

## Revisão 20: documento 97

*Origem: documento 97 (`97-Consolidacao-Revisao-20`), título original: Consolidação da Revisão 20 — Documento 97.*

*Relatório do que entrou no dicionário com o seu “consolidar” de 22/10/2026, do que ficou de fora e de como conferi. A revisão 20 aplica só o que você respondeu e que eu já tinha desenhado em campos que você viu. O que não tinha vai para o documento 96 (reescrito) e **não altera o dicionário**.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

|                           | Revisão 19 | Revisão 20 | Diferença                                                               |
|---------------------------|------------|------------|-------------------------------------------------------------------------|
| Entidades                 | 915        | 915        | 0                                                                       |
| Campos                    | 9.878      | 9.878      | 0                                                                       |
| Campos de referência (FK) | 2.654      | 2.654      | 0                                                                       |
| Domínios                  | 272        | 272        | 0 (um deles, `tipo_lancamento_contabil`, ganha a lista de três valores) |
| Entidades mestres         | 184        | 184        | 0                                                                       |
| Tabelas no DDL            | 1.099      | 1.099      | 0                                                                       |
| Comentários de coluna     | 7.934      | 7.936      | +2                                                                      |

Auditoria: **0 achados**. DDL: 1.099 tabelas, 2.838 chaves estrangeiras, 2.908 índices e 7.936 comentários; **PostgreSQL 16 sem erro**, com os dois campos renomeados conferidos no banco; T-SQL só lido pelo analisador (14.782 comandos, nenhum erro de leitura). Módulos alterados: Fase 0 (revisão 68) e Contabilidade & Fiscal (38).

A revisão é pequena de propósito: nenhuma entidade nova, nenhum campo novo, dois campos renomeados e quatro textos de campo. Os 2 comentários a mais no DDL vêm de `Mov_Lote_Lancamento.Data_Lote` e do campo renomeado `Valor_Com_Sinal`, que antes tinham descrição `---`.

### 2. Como li o “consolidar”

Você escreveu só “consolidar”, depois de responder as Q96-13 e Q96-14 e de eu apresentar a regra do sinal da Q96-6. Entendi como na revisão 19: aplicar o que você respondeu **e cujos campos você já viu**. A regra do sinal que você mandou (“se tem indicador, valor absoluto; se não tem, aceita sinal”) eu li assim, e foi com ela que decidi os dois campos abaixo.

### 3. O que entrou

#### 3.1 Tipo do lançamento contábil (D-N343; Q96-4, Q96-13 e Q96-14)

| Entidade              | Campo                   | Mudança                                                                                                                                                                                                                                                                                                                            |
|-----------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Lancamento`      | `ID_Tipo_Lancamento`    | Descrição: o domínio `tipo_lancamento_contabil` tem **três valores**: `normal`, `encerramento` (zera as contas de resultado em qualquer data, não só no fim do exercício, e fica fora da movimentação do mês e do resultado do período) e `extemporaneo`. Substitui os exemplos “Normal, Encerramento de Exercício, entre outros”. |
| `Mov_Lancamento`      | `ID_Periodo_Referencia` | Descrição: no extemporâneo o período de referência é obrigatório e indica a competência a que o lançamento se refere, para o SPED Contábil; no normal e no encerramento é o período da data do lançamento. **Nenhum campo novo.**                                                                                                  |
| `Mov_Lote_Lancamento` | `Data_Lote`             | Descrição: o lote tem um só tipo, um só período de referência e uma só data; todas as linhas do lote têm o mesmo `ID_Tipo_Lancamento`, o mesmo `ID_Periodo_Referencia` e a mesma `Data_Lancamento`, e o ERP **impede** gravar o lote com linhas diferentes. O tipo continua na linha.                                              |

#### 3.2 Sufixo `Com_Sinal` (D-N344; Q96-6 e D-N326)

| Campo antes                                | Campo depois             | Motivo                                                                                                                                                                                                            |
|--------------------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Lalur_Lancamento_Parte_A.Valor`       | `Valor_Com_Sinal`        | Corresponde ao `VALOR` do M300 e do M350, que o manual do leiaute 12 traz como NS (numérico com sinal), sem indicador de natureza.                                                                                |
| `Mov_Apuracao_Irpj_Csll_Item.Base_Calculo` | `Base_Calculo_Com_Sinal` | A base do lucro real pode ser negativa (prejuízo fiscal) e o campo não tem indicador. **Esta é a decisão que eu tirei da sua regra**, e não uma resposta literal sua: se você preferir manter o nome, é só dizer. |

**Ficaram sem sufixo**, pela mesma regra: os campos da Parte B (movimento, saldos, constituições e utilizações), que têm indicador (D/C, CR/DB, PF/BC) e levam valor absoluto, e os demais campos do item da apuração (`Aliquota`, `Valor_Bruto`, `Valor_Deducoes`, `Valor_Compensacao_Prejuizo`, `Valor_A_Pagar`). O campo `Mov_Ecf_Apuracao_Linha_Valor` do documento 93 ainda não existe no dicionário; quando entrar, nasce como `Valor_Com_Sinal`. O nome do campo no leiaute da ECF **não muda**.

A regra e a lista dos dois campos estão no anexo da Fase 0 (seção “Alterações da revisão 20”). O dicionário não guardava outras referências a esses dois nomes; o DDL, os comentários e os documentos de ER foram regerados com os nomes novos.

### 4. O que ficou de fora

| Item                                                                                    | Por que ficou                                                                                                                                              | Onde está                                          |
|-----------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| DeRE em entidade mensal única (Q96-1, Q96-2, Q96-3, Q96-10 a Q96-12)                    | Você respondeu, mas a lista de campos da entidade nova foi descrita só em texto na conversa, e eu não a escrevo no dicionário sem você ter visto os campos | Documento 96 (reescrito), seção 3; Q96-15 a Q96-17 |
| Q96-7 (texto “Tipo NS” nos 34 campos da carga)                                          | Sem resposta                                                                                                                                               | Documento 96, Q96-7                                |
| Q96-8 e Q96-9 (operação → categoria do crédito presumido; categoria opcional)           | Sem resposta                                                                                                                                               | Documento 96, seção 4                              |
| Q94-3 (qualificação do participante perante a CBS, estrutura única)                     | Você confirmou a estrutura, mas a lista de campos ainda não foi escrita                                                                                    | Documento 94, bloco B2                             |
| Q94-4 (`Tipo_Servico_Agencia`)                                                          | Você confirmou o campo; falta decidir em que entidade ele entra (repasse ou cadastro) e escrever o desenho                                                 | Documento 94, bloco B5                             |
| Documento 93 (cadeia do lucro real da ECF) e as demais perguntas dos documentos 93 e 94 | Sem resposta ou sem desenho de campos                                                                                                                      | Documentos 93, 94 e 38                             |

### 5. Como conferi

- **Dicionário:** comparei o modelo antes e depois campo a campo: só mudaram as quatro entidades acima, e a contagem de entidades, campos e referências não mudou. Auditoria sobre os Markdown regerados: 0 achados.
- **DDL:** gerado nos dois dialetos. No PostgreSQL 16 os oito arquivos de onda e o de comentários rodaram sem erro numa instância nova: 1.099 tabelas, 2.838 chaves estrangeiras e 7.936 comentários conferidos no banco; as colunas `valor_com_sinal` e `base_calculo_com_sinal` existem nas tabelas certas. O T-SQL foi lido por um analisador de sintaxe, sem erro. **Isso não equivale a executar num SQL Server**, e a primeira execução continua sendo da equipe.
- **Carga da ECF:** não mudou, porque nenhum campo do leiaute mudou de nome e a carga não cita os campos do ERP alterados.
- **Limites:** o texto que escrevi nas descrições segue as suas respostas; não conferi com o contador o uso do campo extemporâneo no SPED Contábil, que você mesmo citou.

## Revisão 21: documento 108

*Origem: documento 108 (`108-Consolidacao-Revisao-21`), título original: Consolidação da Revisão 21 — Documento 108.*

*Relatório do que entrou no dicionário com o seu “consolidar as informações até agora”, do que ficou de fora e de como conferi. A revisão 21 aplica os documentos 100 a 106 (Y520 da ECF gerado na origem, título em moeda estrangeira, mapa de sugestão da natureza, natureza na entrada do título e banco e conta no exterior), só no que as suas respostas de 22/10/2026 já pedem e em campos que você viu. O documento 107 (remessa internacional) e as perguntas ainda sem resposta **não alteram o dicionário**; a lista completa está no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

|                                         | Revisão 20 | Revisão 21 | Diferença                                              |
|-----------------------------------------|------------|------------|--------------------------------------------------------|
| Entidades                               | 915        | 920        | +5                                                     |
| Campos                                  | 9.878      | 9.973      | +95                                                    |
| Campos de referência (FK)               | 2.654      | 2.679      | +25                                                    |
| Referências genéricas                   | 50         | 50         | 0                                                      |
| Domínios de `Cad_Classe_Sistema`        | 272        | 272        | 0 (as listas de valores novas ficam dentro dos campos) |
| Entidades mestres (identidade e versão) | 184        | 185        | +1 (`Cad_Natureza_Operacao_Cambial`)                   |
| Tabelas no DDL                          | 1.099      | 1.105      | +6                                                     |
| Chaves estrangeiras no DDL              | 2.838      | 2.864      | +26                                                    |
| Índices no DDL                          | 2.908      | 2.935      | +27                                                    |
| Comentários de coluna                   | 7.936      | 8.029      | +93                                                    |
| Comandos T-SQL lidos pelo analisador    | 14.782     | 14.934     | +152                                                   |

Auditoria: **0 achados**. **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários; a carga das naturezas foi inserida no banco de teste (599 identidades, 675 versões, 139 vigentes em 31/12/2026). O T-SQL foi só lido pelo analisador (nenhum erro de leitura).

Módulos alterados: Fase 0 (revisão 69), Contas a Pagar/Receber (17), Tesouraria (9) e Contabilidade & Fiscal (39).

**Por que são 9.973 campos e não 9.971:** o documento 106 somava 9.971 com o `ID_Moeda_Conta`. O motor do dicionário acrescenta o campo `Motivo_Vigencia` a toda entidade nova com vigência (como em todas as outras); isso soma 1 em `Cad_Natureza_Operacao_Cambial` e 1 em `Cad_Natureza_Operacao_Sugestao`, que os documentos não tinham contado.

### 2. Como li o “consolidar”

Você escreveu “consolidar as informações até agora”. Apliquei a mesma regra das revisões 19 e 20: entra o que você respondeu **e cujos campos você já viu** nos documentos. Quatro consequências:

- **Documentos 100 a 106** entram, nos campos que as suas respostas pedem.
- **Documento 107 não entra**: as seis perguntas (Q107-1 a Q107-6) estão sem resposta. A Q106-5 (“incluir”) foi a decisão de desenhar a remessa internacional, não o desenho dela.
- **Perguntas sem resposta não entram como regra**. A exceção, que explico na seção 5, são cinco perguntas de confirmação (Q101-1, Q101-5, Q101-8, Q100-13 e Q100-14) cujos campos ou textos as suas respostas anteriores já exigem; elas entram com a marca “confirmar”.
- **O dicionário guarda a estrutura** (entidades, campos, tipos, referências). As regras de processo (as 14 regras do documento 100, as do 101 a 103 e do 106) continuam nos documentos, que passam a ser a especificação desta parte.

### 3. O que entrou

#### 3.1 Y520 da ECF gerado na origem (D-N345; documento 100)

| Entidade                                                    | Campos | O que é                                                                                                                                         |
|-------------------------------------------------------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Natureza_Operacao_Cambial` (nova, mestre com vigência) | 10     | Os códigos de natureza do arquivo da ECF (tabela versão 9). Carga: 599 identidades e 675 versões, do arquivo que você enviou.                   |
| `Mov_Ecf_Operacao_Exterior` (nova)                          | 24     | A classificação de cada pagamento ou recebimento com não residente: origem, tipo, país, forma, natureza, valor, situação, correção do contador. |
| `Mov_Ecf_Y520_Linha` (nova)                                 | 17     | O Y520 consolidado por empresa, ano, tipo, país, forma e natureza, com a origem de cada valor (baixas, manual e importado).                     |
| `Cad_Participante.Condicao_Residencia`                      | 1      | Residente ou não residente, no cadastro (Q100-3).                                                                                               |

#### 3.2 Título, baixa e adiantamento em moeda estrangeira (D-N346; documento 101)

| Entidade                                           | Campos novos                                                                   | Observação                                                                                                                              |
|----------------------------------------------------|--------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Titulo`                                       | `ID_Moeda_Titulo`, `Valor_Titulo_Moeda`, `Taxa_Estimada`, `Data_Taxa_Estimada` | `Valor_Titulo` continua em reais e, em título em moeda, passa a ser o valor **estimado**; o valor real é `Valor_Titulo_Moeda`.          |
| `Mov_Titulo_Baixa`                                 | `Taxa_Cambio`, `Valor_Pago_Reais`                                              | A baixa é lançada **na moeda do título**; sem contrato de câmbio vale a taxa que o operador do financeiro digita do pagamento (Q105-3). |
| `Mov_Credito`                                      | `ID_Moeda_Credito`, `Taxa_Cambio`, `Valor_Pago_Reais`                          | O adiantamento em moeda.                                                                                                                |
| `Mov_Titulo_Reavaliacao` (nova)                    | 13 campos                                                                      | A variação cambial do fim do mês, uma linha por título em moeda e por mês fechado.                                                      |
| `Mov_Titulo_Reprogramacao_Item.Valor_Reprogramado` | só descrição                                                                   | Na moeda do título de origem; o título novo nasce na mesma moeda.                                                                       |

#### 3.3 Mapa de sugestão da natureza (D-N347; documento 102)

`Cad_Natureza_Operacao_Sugestao` (nova, com vigência), **11 campos** (os 10 do documento mais `Motivo_Vigencia`, sem a faixa de US\$ 50.000). O histórico do participante vem antes do mapa (Q102-2).

#### 3.4 Natureza e forma na entrada do título (D-N348; documento 103)

Três campos opcionais em `Mov_Titulo`: `ID_Natureza_Operacao_Cambial` (obrigatória para não residente, Q103-2), `Forma_Pagamento_Exterior_Prevista` e `Referencia_Operacao`. O tipo (recebido ou pago) e o país não precisam de campo: saem do título e do cadastro do participante.

#### 3.5 Registros sem campo (D-N349 e D-N350; documentos 104 e 105)

Documento 104: a faixa de US\$ 50.000 saiu, e na baixa vale sempre o contrato de câmbio (o valor que cai na conta). Documento 105: o ERP **deduz** que a conta é do exterior pelo país da instituição; não existe indicador. Nenhum campo.

#### 3.6 Banco e conta no exterior (D-N351; documento 106)

| Entidade                           | Mudança                                                                                                                                                            |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Instituicao_Financeira`       | `ID_Pais` (obrigatório) e `Codigo_Swift` (obrigatório fora do Brasil) novos; `Codigo_Ispb` passa a opcional (obrigatório no Brasil).                               |
| `Cad_Conta_Bancaria`               | `Iban`, `Codigo_Roteamento` e `ID_Moeda_Conta` novos; `Agencia` e `Numero_Conta` passam a opcionais (obrigatórios no Brasil; no exterior vale o número ou o IBAN). |
| `Cad_Participante_Dados_Bancarios` | `Iban` e `Codigo_Roteamento` novos; a instituição pode ser estrangeira.                                                                                            |

### 4. O que ficou de fora

| Item                                                                               | Por que ficou                                                                                                                                                               | Onde está                    |
|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| Documento 107: remessa internacional e banco intermediário                         | Q107-1 a Q107-6 sem resposta                                                                                                                                                | Documento 107 e documento 38 |
| Q101-3b: crédito aplicado e encontro de contas em moeda do título                  | Sem resposta; tirei do dicionário os dois textos que eu tinha preparado (`Mov_Credito_Aplicacao.Valor_Aplicado` e `Mov_Titulo_Encontro_Contas.Valor_Encontro`)              | Documento 101, seção 4.3     |
| Q102-5: as três linhas de partida do mapa                                          | Sem resposta; a carga do mapa fica **vazia**                                                                                                                                | Documento 102                |
| Q101-9 e Q101-10: taxa de fechamento do mês e adiantamento não reavaliado          | Sem resposta, e ficam com o contador; `Mov_Titulo_Reavaliacao` guarda a taxa lida, qualquer que seja a série                                                                | Documento 101                |
| Q100-11, Q100-15 e Q100-16                                                         | Regras de cálculo e de consulta, sem campo novo. A Q100-11 (limite do cartão e da moeda) está detalhada no documento 110, que achou um efeito no indicador do registro 0020 | Documentos 100 e 110         |
| `Codigo_Referencia` em `Cad_Ecf_Tabela_Dinamica_Linha`                             | Q99-5 sem resposta                                                                                                                                                          | Documento 99                 |
| Texto de `Mov_Ecf_Perfil_Indicador.Indicador_Calculado` (documento 100 mencionava) | É só texto e ninguém pediu agora                                                                                                                                            | Documento 100, seção 5       |
| DeRE em entidade mensal, Q94-3 e Q94-4, cadeia do lucro real e do presumido        | Sem aprovação do desenho dos campos                                                                                                                                         | Documentos 93, 94, 96 e 99   |

### 5. Pontos de atenção

- **Cinco confirmações abertas dentro do que entrou.** Os quatro campos do título (Q101-1), a regra de que a moeda é informada por quem lança (Q101-5) e a leitura da baixa na moeda do título (Q101-8) estão como “ainda abertas” no documento 101; a descrição de `Mov_Ecf_Operacao_Exterior.Ano_Calendario` cita a data da baixa dentro do período da escrituração (Q100-13) e a de `Valor_Reais` diz “negativo em estorno” (Q100-14), duas perguntas do documento 100 que estavam abertas. **A Q100-14 foi respondida por Alberto em 23/10/2026 (sim, redutor do pagamento); a descrição de** `Valor_Reais` **fica correta como está.** Mas as suas respostas às Q101-2, Q101-3, Q101-4, Q101-7, Q103-1 e Q100-17 só fazem sentido com esses campos, e por isso eu os apliquei. Se a sua resposta às três for diferente, ajustamos numa revisão 22.
- `Forma_Pagamento_Exterior_Prevista`: li a sua resposta à Q103-8 (a forma é obrigatória na baixa e confirmada no pagamento) também como resposta à Q103-4; o campo é só ponto de partida.
- `Cad_Instituicao_Financeira` **perde a unicidade no banco.** Antes o `Codigo_Ispb` era a identidade e o DDL impedia duas instituições com o mesmo ISPB. Agora ele é opcional (banco estrangeiro não tem), e a identidade “ISPB no Brasil ou SWIFT no exterior” **não cabe** no gerador do DDL: o banco passa a aceitar duplicidade. Proposta na Q108-1 do documento 38.
- `ID_Pais` **é obrigatório em** `Cad_Instituicao_Financeira`**.** A carga das instituições atuais (lista do SPB) tem de preencher Brasil.
- **Quem lê valores em reais de título, baixa e crédito.** Varri as descrições do dicionário: `Mov_Titulo_Reclassificacao_Prazo` (curto e longo prazo) e `Mov_Emprestimo_Parcela` citam `Valor_Titulo`, que em título em moeda agora é o valor **estimado** (não o saldo em reais pela taxa de fechamento); como o dicionário não diz a conta de reclassificação, **não mudei esses textos** e deixo para o contador (Q101-9). Nenhuma descrição do dicionário lê `Codigo_Ispb`, `Agencia` ou `Numero_Conta`; **o código do CNAB e do PIX, que fica fora do dicionário, tem de tratar esses campos como opcionais** (a equipe, documento 38, seção 3.3).
- `Vigencia_Fim` **do mapa de sugestão** estava “opcional” no documento 102; no dicionário segue a convenção da Fase 0 (sempre preenchida, 31/12/9999 quando em aberto).
- **A carga das naturezas não passou pelo contador.** Ela reproduz o arquivo da ECF (versão 9) sem alteração; o contador deve conferir os 139 códigos vigentes em 31/12/2026.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois campo a campo. Mudaram 8 entidades existentes (+20 campos) e entraram 5 entidades novas (+75 campos); nenhuma entidade perdeu campo e nenhum campo mudou de tipo além dos 3 que você aprovou (`Codigo_Ispb`, `Agencia`, `Numero_Conta`). Auditoria sobre os Markdown regerados: 0 achados.
- **DDL:** gerado nos dois dialetos. No PostgreSQL 16 tudo rodou numa instância nova: 1.105 tabelas, 2.864 chaves estrangeiras e 8.029 comentários conferidos no banco; as colunas novas existem nas tabelas certas (nas tabelas de versão dos mestres). A carga das 675 versões entrou sem violar nenhuma restrição.
- **T-SQL:** 14.934 comandos lidos por um analisador de sintaxe (sqlglot), sem erro. **Isso não equivale a executar num SQL Server**; a primeira execução continua sendo da equipe.
- **Modelo ER em Word e diagramas:** regerados para os 14 módulos.
- **Limites:** não li a norma que trouxe a tabela de naturezas; as regras de câmbio, IBAN e SWIFT vêm de fontes que registrei nos documentos 101 e 106; nada foi validado pelo contador.

## Revisão 22: documento 113

*Origem: documento 113 (`113-Consolidacao-Revisao-22`), título original: Consolidação da Revisão 22 — Documento 113.*

*Relatório do que entrou no dicionário com o seu “consolidar” de 26/10/2026, do que ficou de fora e de como conferi. A revisão 22 aplica o **documento 111** (data da operação e ano do Y520, tipo da baixa, encontro de contas lançado como baixas amarradas), o **documento 112** (taxa de fechamento da reavaliação cambial) e a **sua decisão do documento 110** (todo pagamento com não residente vai ao Y520), só no que as suas respostas de 26/10/2026 já pedem e em campos que você viu. O documento 107 (remessa internacional) e as perguntas sem resposta **não alteram o dicionário**; a lista completa está no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

|                                         | Revisão 21 | Revisão 22 | Diferença                  |
|-----------------------------------------|------------|------------|----------------------------|
| Entidades                               | 920        | 922        | +2                         |
| Campos                                  | 9.973      | 9.998      | +25                        |
| Campos de referência (FK)               | 2.679      | 2.685      | +6                         |
| Referências genéricas                   | 50         | 50         | 0                          |
| Domínios de `Cad_Classe_Sistema`        | 272        | 273        | +1 (`bloco_destino_baixa`) |
| Entidades mestres (identidade e versão) | 185        | 186        | +1 (`Cad_Tipo_Baixa`)      |
| Tabelas no DDL                          | 1.105      | 1.108      | +3                         |
| Chaves estrangeiras no DDL              | 2.864      | 2.871      | +7                         |
| Índices no DDL                          | 2.935      | 2.943      | +8                         |
| Comentários de coluna                   | 8.029      | 8.054      | +25                        |
| Comandos T-SQL lidos pelo analisador    | 14.934     | 14.977     | +43                        |

Auditoria: **0 achados** (a primeira passada achou 1, explicado na seção 5). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários: 1.108 tabelas, 2.871 chaves estrangeiras e 8.054 comentários conferidos no banco (os 2.943 índices são os que o gerador escreve). O T-SQL foi só lido pelo analisador, sem erro de leitura.

Módulos alterados: Fase 0 (revisão 70), Contas a Pagar/Receber (18), Tesouraria (10) e Contabilidade & Fiscal (40).

**Por que são 25 campos e não 22 (“cerca de 22” do documento 111, mais 3 do documento 112):** o documento 111 estimava 8 campos em cada uma das duas entidades novas. A `Cad_Tipo_Baixa` tem 8 e a `Cad_Tipo_Baixa_Bloco` tem 7 (tabela de janela, como `Cad_Credito_Presumido_Categoria`, sem a chave de versão), e o motor acrescenta `Motivo_Vigencia` às duas. Do documento 111 entram 21 campos (15 nas duas entidades novas, 3 em `Mov_Titulo_Baixa` e 3 em `Mov_Titulo_Encontro_Contas`); do 112, 4 campos.

### 2. Como li o “consolidar”

Você escreveu “consolidar”. Apliquei a mesma regra das revisões anteriores: entra o que você respondeu **e cujos campos você já viu** nos documentos.

- **Documentos 111 e 112 entram inteiros**: todas as perguntas (Q111-1 a Q111-15 e Q112-1 a Q112-7) estão respondidas.
- **Documento 110**: entra só a sua decisão de 26/10/2026 (fim do `abaixo_do_limite`); o restante já era registro.
- **Documento 107 não entra**: Q107-1 a Q107-6 sem resposta.
- **Perguntas sem resposta não entram como regra.** As regras de processo (as do documento 100 e as dos documentos 101 a 103, 111 e 112) continuam nos documentos, que são a especificação dessa parte. O dicionário guarda a estrutura.

### 3. O que entrou

#### 3.1 Tipo da baixa (D-N352; documento 111)

| Entidade                                           | Campos          | O que é                                                                                                                                                                                                                                                                    |
|----------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Tipo_Baixa` (nova, mestre com vigência)       | 8               | O cadastro dos tipos de baixa, único para o grupo (sem empresa): código, descrição e `Movimenta_Financeiro` {sempre, nunca, variavel}. Tipos de partida (a confirmar na implantação): pagamento, recebimento, perda, desconto, encontro de contas e vinculação da DCTFWeb. |
| `Cad_Tipo_Baixa_Bloco` (nova, janela com vigência) | 7               | Uma linha por tipo e por bloco, com a `Base` {nao_entra, valor_financeiro, valor_bruto}. Hoje só o bloco `y520`; um bloco novo é uma linha nova.                                                                                                                           |
| `Mov_Titulo_Baixa`                                 | +2 e 1 alterado | `ID_Tipo_Baixa` (**obrigatório** em toda baixa) e `Valor_Financeiro` (o dinheiro movimentado). `ID_Conta_Contabil` passa a **opcional**: só é obrigatório quando há dinheiro.                                                                                              |
| `Cad_Classe_Sistema`                               | domínio         | Domínio novo `bloco_destino_baixa` (hoje o valor `y520`).                                                                                                                                                                                                                  |

#### 3.2 Encontro de contas como baixas amarradas (D-N353; documento 111)

| Entidade                                | Mudança                                                                                                                                                                                                                                                                                 |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Titulo_Baixa`                      | `ID_Encontro` (novo, opcional): a amarração das duas baixas de tipo encontro (a do título a pagar e a do título a receber).                                                                                                                                                             |
| `Mov_Titulo_Encontro_Contas`            | `Valor_Diferenca`, `Sentido_Diferenca` {pagamos, recebemos} e `ID_Conta_Contabil` (banco, caixa ou aplicação) novos; `ID_Lote` inclui a perna do banco. `Valor_Encontro` continua sendo a parte compensada, mas **deixou de reduzir o saldo por soma**: cada título cai pela sua baixa. |
| Saldo do título (documento 08, seção 2) | A fórmula **perdeu a soma de** `Valor_Encontro`: com a baixa de tipo encontro em cada título, somar o encontro de novo contaria a compensação duas vezes. O mesmo ajuste está na seção 5 do documento 08 e no `Saldo_Moeda` da reavaliação.                                             |
| `Mov_Conciliacao_Bancaria`              | Só texto: a linha do extrato da diferença é conciliada contra o encontro; as baixas de tipo encontro não tocam o banco.                                                                                                                                                                 |

**Exemplo do dicionário** (a pagar de US\$ 100 e a receber de US\$ 80, câmbio R\$ 5,00): baixa do a pagar por US\$ 100 (R\$ 500), baixa do a receber por US\$ 80 (R\$ 400) e, no banco ou caixa, a diferença de US\$ 20 (R\$ 100, paga). O Y520 recebe pago R\$ 500 e recebido R\$ 400; os R\$ 100 do banco já estão nos R\$ 500.

#### 3.3 Data, ano e base do Y520 (D-N354 e D-N356; documentos 110 e 111)

| Entidade                    | Mudança                                                                                                                                                                                                                                                                                                                                                      |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Ecf_Operacao_Exterior` | Só texto: `Data_Operacao` (a data em que o dinheiro saiu ou entrou; na baixa automática, a `Data_Ocorrencia` do retorno), `Ano_Calendario` (a ECF cujo período contém a data; estorno na data do próprio estorno; aviso sem bloqueio), `Valor_Reais` (parte da `Base` do tipo), `ID_Baixa` e `Forma_Pagamento_Exterior` (no encontro, escolhida sem padrão). |
| `Mov_Ecf_Y520_Linha`        | `Situacao` perde o valor `abaixo_do_limite`: todo pagamento ou recebimento com não residente vai ao Y520. Os campos `Total_Forma_Tipo` e `Limite_Aplicado` do documento 110 **não entram**. O limite de R\$ 120.000 fica como conferência no ERP (o parâmetro continua).                                                                                     |

#### 3.4 Taxa de fechamento da reavaliação (D-N355; documento 112)

| Entidade                 | Mudança                                                                                                                                                                                                                                                                                                                                                                                                             |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Serie_Cotacao`      | `Uso_Fechamento` (a série do fechamento; no máximo uma ativa por par de moedas) e `Referencia_Fonte` (onde pegar a cotação; obrigatório quando a fonte é “outro”).                                                                                                                                                                                                                                                  |
| `Mov_Titulo_Reavaliacao` | `ID_Serie` e `Data_Referencia_Taxa` novos; `Taxa_Fechamento` descrita como a da série marcada, na última cotação até a data do fechamento.                                                                                                                                                                                                                                                                          |
| Fechamento               | **Regra de validação, sem campo:** se falta a cotação, o ERP avisa a pendência e o fechamento do período **espera** até alimentá-la. Procurei no dicionário um lugar para a lista de pendências do fechamento e **não há** (`Cad_Periodo_Fechamento` guarda o estado do período, não pendências); a regra fica escrita em `Mov_Titulo_Reavaliacao`. Se você quiser que a lista fique guardada, é uma proposta nova. |

### 4. O que ficou de fora

| Item                                                                 | Por que ficou                                                                                 | Onde está                |
|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|--------------------------|
| Documento 107: remessa internacional e banco intermediário           | Q107-1 a Q107-6 sem resposta                                                                  | Documentos 107 e 38      |
| Q101-1, Q101-5 e Q101-8 (confirmações do título e da baixa em moeda) | Entraram na revisão 21 com a marca “confirmar”, e continuam sem resposta                      | Documentos 101 e 38      |
| Q101-3b: crédito aplicado e encontro de contas em moeda do título    | Sem resposta; o encontro entre moedas diferentes também não foi tratado                       | Documentos 101, 111 e 38 |
| Q101-9 (critério da taxa) e Q101-10                                  | Ficam com o contador; o dicionário guarda a série e o dia lidos, qualquer que seja o critério | Documento 38             |
| Carga de partida dos tipos de baixa e das linhas `y520`              | Falta fechar o de-para da Q113-1 (Q113-5 e Q113-11); **nenhuma linha entra na carga**         | Documento 38             |
| Carga automática da PTAX do Banco Central                            | Camada de aplicação, **integração não testada**; usa campos que já existem                    | Documento 112            |
| Q102-5, Q99, Q93, Q94 e Q96                                          | Sem resposta ou sem desenho aprovado                                                          | Documento 38             |

### 5. Pontos de atenção

- **Nome do campo.** No documento 111 o campo da `Cad_Tipo_Baixa_Bloco` se chamava `Bloco`. A auditoria recusa um campo de referência sem o prefixo `ID_` (achado D2), então ele se chama `ID_Bloco_Destino`. É a mesma coisa, só o nome.
- **Janela, não mestre.** `Cad_Tipo_Baixa_Bloco` segue o padrão de tabela de janela (como `Cad_Credito_Presumido_Categoria`): o banco **não** impede duas linhas do mesmo tipo e bloco com a mesma data de início. A unicidade (tipo, bloco e `Vigencia_Inicio`) fica na camada de integração, como nas outras janelas.
- **Toda baixa precisa de tipo.** `ID_Tipo_Baixa` é obrigatório: nenhuma baixa pode ser gravada antes da carga dos tipos, e o **retorno bancário** (baixa automática) precisa saber qual é o tipo de pagamento ou recebimento. Como o ERP acha esses tipos é a **Q113-1**. *(Respondida em 26/10/2026: cada forma tem o seu tipo, com de-para, e não há tipo único de pagamento; o desenho está nas Q113-5 e Q113-11 do documento 38.)*
- **Quatro leituras minhas, que o documento 111 não diz com todas as letras** (por isso viram perguntas no documento 38):
  - nas baixas de tipo encontro, o `ID_Lote` fica **vazio** e o lançamento contábil é o do encontro (senão o mesmo fato seria lançado duas vezes) (**Q113-3**);
  - nessas baixas, `Origem_Tipo` = manual e `ID_Participante_Baixa` = quem lançou o encontro (**Q113-2**);
  - em título em **reais** de não residente, o valor bruto do Y520 é o total da baixa (valor baixado menos desconto mais juros e multa), porque `Valor_Pago_Reais` só existe em moeda estrangeira (**Q113-4**);
  - a **conciliação bancária** passa a ler `Valor_Financeiro` (o dinheiro movimentado), e não mais `Valor_Pago_Reais`. Tirei essa frase do texto de `Valor_Pago_Reais`: o texto antigo dizia que ele era o valor da conciliação, o que deixaria de valer na baixa de encontro (valor bruto sem dinheiro). Não é pergunta: decorre da definição de `Valor_Financeiro` que você aprovou.
- **A dedução das retenções do Y520 (regra 2 do documento 100) continua**, partindo da base do tipo.
- `Valor_Financeiro` **é opcional**, como no documento 111, mas o ERP deve preenchê-lo em toda baixa nova: tipo com `Movimenta_Financeiro` = sempre exige valor maior que zero; nunca, vazio ou zero.
- **Quem lê saldo, valor baixado e valor encontrado.** Varri as descrições do dicionário: só o documento 08 (fórmula do saldo, seção 5 e `Saldo_Moeda`) e o 09 (conciliação) citavam o encontro; os dois foram ajustados. `Mov_Titulo_Reclassificacao_Prazo` e `Mov_Emprestimo_Parcela` seguem como na revisão 21 (citam `Valor_Titulo`; ponto do contador). O **código** de tela, relatório e aging, fora do dicionário, tem de usar o saldo novo.
- **Limite do encontro.** Encontro entre título em uma moeda e título em outra não foi tratado; a diferença é em reais.
- **Auditoria.** A primeira passada achou 1 ponto (D2, o `Bloco` acima) e fechou com 0 depois da correção.
- **Texto antigo no documento 31.** O parágrafo da seção 7 que conta “69 entidades com campo de código identidade” não foi refeito desde revisões antigas (hoje são 149 entidades com algum campo marcado “identidade”); não mudei por não ser desta revisão.

### 6. Perguntas novas (também no documento 38)

| Nº                                                                                                                                                                        | Pergunta                                                                                                                                                                                                                                         | Minha recomendação |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **Q113-1** (respondida em 26/10/2026: um tipo por forma, com de-para; ver Q113-5 e Q113-11 no documento 38)                                                               | Os tipos que o ERP preenche sozinho (pagamento e recebimento no retorno bancário, encontro de contas e vinculação da DCTFWeb) usam **códigos reservados** na carga de partida, que o usuário não apaga nem renomeia; os demais tipos são livres? | Sim                |
| **Q113-2** (respondida em 26/10/2026: guardar quem fez; entre participantes diferentes, apontar quem recebe ou deposita a diferença; ver Q113-8 e Q113-9 no documento 38) | Nas baixas de tipo encontro, `Origem_Tipo` = manual e `ID_Participante_Baixa` = quem lançou o encontro (o encontro não guarda o usuário)?                                                                                                        | Sim                |
| **Q113-3** (detalhada em 26/10/2026 no documento 114; respondida com as Q114-1 a Q114-4, ver documento 114)                                                               | A baixa de tipo encontro fica sem `ID_Lote`; o lançamento contábil é o do encontro, com a perna do banco?                                                                                                                                        | Sim                |
| **Q113-4**                                                                                                                                                                | Em título em reais de não residente, o valor bruto do Y520 é o total da baixa (valor baixado menos desconto mais juros e multa)?                                                                                                                 | Sim                |

### 7. Como conferi

- **Dicionário:** comparei o modelo antes e depois campo a campo. Mudaram 8 entidades existentes (+10 campos) e entraram 2 entidades novas (+15 campos); nenhuma entidade perdeu campo. Mudaram de tipo: `Mov_Titulo_Baixa.ID_Conta_Contabil` (de obrigatória a opcional), `Mov_Ecf_Y520_Linha.Situacao` (perde um valor) e `Cad_Classe_Sistema.Dominio` (ganha um). Auditoria sobre os Markdown regerados: 0 achados.
- **DDL:** gerado nos dois dialetos. No PostgreSQL 16 tudo rodou numa instância nova: 1.108 tabelas, 2.871 chaves estrangeiras e 8.054 comentários conferidos no banco; as colunas novas existem nas tabelas certas e `ID_Conta_Contabil` ficou opcional em `Mov_Titulo_Baixa`. Nenhuma entidade mudou de onda e as 63 chaves que esperam a onda de destino são as mesmas.
- **T-SQL:** 14.977 comandos lidos por um analisador de sintaxe (sqlglot), sem erro. **Isso não equivale a executar num SQL Server**; a primeira execução continua sendo da equipe.
- **Modelo ER em Word e diagramas:** regerados para os 14 módulos.
- **Limites:** não testei a integração da PTAX com o Banco Central; as regras de data e de base do Y520 vêm do manual da ECF (leiaute 12) e das suas respostas, e a escolha da data no câmbio (contrato, liquidação ou crédito) e da FORMA no encontro de contas é do contador; nada foi validado pelo contador.

## Revisão 23: documento 117

*Origem: documento 117 (`117-Consolidacao-Revisao-23`), título original: Consolidação da Revisão 23 — Documento 117.*

*Relatório do que entrou no dicionário com o seu “consolidar” de 26/10/2026, do que ficou de fora e de como conferi. A revisão 23 aplica só o que você respondeu **e cujos campos você viu**: o valor* `boleto` *da forma de lançamento da remessa (Q113-6) e as decisões do **documento 114** sobre o lançamento contábil do encontro de contas (Q114-1 a Q114-4). **Não entra nenhuma entidade, nenhum campo e nenhuma referência nova**: mudam 2 valores de enumeração e o texto de 6 campos. As propostas sem resposta, entre elas o desenho da qualificação (documento 116), **não alteram o dicionário**; a lista completa está no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

|                                                            | Revisão 22                    | Revisão 23                    | Diferença                             |
|------------------------------------------------------------|-------------------------------|-------------------------------|---------------------------------------|
| Entidades                                                  | 922                           | 922                           | 0                                     |
| Campos                                                     | 9.998                         | 9.998                         | 0                                     |
| Campos de referência (FK)                                  | 2.685                         | 2.685                         | 0                                     |
| Referências genéricas                                      | 50                            | 50                            | 0                                     |
| Domínios de `Cad_Classe_Sistema`                           | 273                           | 273                           | 0                                     |
| Entidades mestres (identidade e versão)                    | 186                           | 186                           | 0                                     |
| Valores de enumeração                                      |                               |                               | **+2** (`boleto` e `encontro_contas`) |
| Campos com texto alterado                                  |                               |                               | **6**, em 5 entidades                 |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.108 / 2.871 / 2.943 / 8.054 | 1.108 / 2.871 / 2.943 / 8.054 | 0                                     |
| Comandos T-SQL lidos pelo analisador                       | 14.977                        | 14.977                        | 0                                     |

Auditoria: **0 achados** na primeira passada. **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados de novo numa instância nova: 1.108 tabelas, 2.871 chaves estrangeiras e 8.054 comentários conferidos no banco. O T-SQL foi só lido pelo analisador (sqlglot), sem erro de leitura; não foi executado num SQL Server.

Módulos alterados: Fase 0 (revisão 71), Contas a Pagar/Receber (19), Tesouraria (11) e Contabilidade & Fiscal (41).

### 2. Como li o “consolidar”

Você escreveu “consolidar”. Mantive a regra do projeto: entra o que você respondeu **e cujos campos você já viu**.

- **Q113-6 entra** (valor `boleto`): você respondeu “sim”, e o valor é a única parte dessa resposta que tem lugar no dicionário sem depender de pergunta aberta.
- **Q114-1 a Q114-4 entram.** Você respondeu “sim, está correto” ao resumo do documento 114; li como **a recomendação do documento em cada pergunta** (B, sim, sim, sim), como registrei no documento 38. Se a sua intenção foi outra em alguma delas, diga e eu corrijo na revisão 24.
- **Q113-1, Q113-2, Q113-7 e Q113-10 entram só como decisão** (documento 14, D-N357): você disse o que precisa (de-para por forma, guardar quem fez, parar e pedir ao usuário, permissão e área de inconsistências), mas **os campos que realizam isso estão nas Q113-5, Q113-8, Q113-9 e Q113-11, que você ainda não aprovou**. Não inventei campo.
- **Q115-1 a Q115-3 e Q94-1** são ordem de trabalho, sem efeito no dicionário (D-N359).
- **Documento 116 não entra:** as Q116-1 a Q116-8 estão sem resposta.

### 3. O que entrou

| Onde                                         | O que mudou                                                                                                                                                                                                                                  | Decisão                 |
|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| `Mov_Remessa_Bancaria_Item.Forma_Lancamento` | Novo valor `boleto` (pagamento de boleto bancário; no tipo da baixa, compensação de boleto). O dado próprio do boleto na remessa (código de barras ou linha digitável) **não foi decidido**; `Codigo_Barras` segue valendo só para o tributo | D-N357, Q113-6          |
| `Mov_Lote_Lancamento.Origem_Tipo`            | Novo valor `encontro_contas`: o lote do encontro, que antes caía em `outro`                                                                                                                                                                  | D-N358, Q114-3          |
| `Mov_Titulo_Baixa.ID_Lote`                   | Nas baixas de tipo encontro **aponta o mesmo lote do encontro** (antes: vazio). As duas baixas e o encontro apontam um lote só; estornar uma baixa de encontro estorna o encontro inteiro                                                    | D-N358, Q114-1 (B)      |
| `Mov_Titulo_Baixa.Taxa_Cambio`               | Texto: nas duas baixas de um encontro em moeda vale a **mesma taxa**, a do encontro                                                                                                                                                          | D-N358, Q114-2          |
| `Mov_Titulo_Encontro_Contas.ID_Lote`         | Texto: `Origem_Tipo` = `encontro_contas`, lote compartilhado, variação cambial realizada em lote à parte, contra o banco; nota com o exemplo numérico do documento 114                                                                       | D-N358, Q114-1 a Q114-3 |
| `Mov_Titulo_Retencao.ID_Baixa`               | Texto: a retenção na fonte vale também na baixa de encontro; de onde sai o valor é do **contador**                                                                                                                                           | D-N358, Q114-4          |
| Documento 08, notas                          | O parágrafo que dizia “o encontro continua em `outro`” foi corrigido                                                                                                                                                                         | D-N358                  |

### 4. O que ficou de fora

| Item                                                                                                                    | Por que ficou                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Onde está                     |
|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| **Q113-5** (de-para forma e tipo da baixa, entidade `Cad_Tipo_Baixa_Forma`)                                             | Campos não aprovados                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Documento 38                  |
| **Q113-8 e Q113-9** (quem fez o encontro, quem recebe ou deposita a diferença, encontro entre participantes diferentes) | Campos não aprovados                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Documento 38                  |
| **Q113-11** (área de inconsistências, entidade `Mov_Processo_Inconsistencia`)                                           | Campos não aprovados                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Documento 38                  |
| **Q113-4** (valor bruto do Y520 em título em reais)                                                                     | Sem resposta                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Documento 38                  |
| **Documento 116** (qualificação do participante, B2)                                                                    | Q116-1 a Q116-8 sem resposta                                                                                                                                                                                                                                                                                                                                                                                                                                         | Documentos 116 e 38           |
| Q94-2 a Q94-7, Q101-1, Q101-5, Q101-8, Q101-9, Q107 e demais                                                            | Sem resposta ou com o contador                                                                                                                                                                                                                                                                                                                                                                                                                                       | Documento 38                  |
| **Q93 e Q96** (documentos 93 e 96)                                                                                      | **Correção de 26/10/2026:** estavam respondidas por você em 22/10/2026 (Q93-1, Q93-2, Q93-3, Q93-5, Q93-5b, Q93-5d, Q93-6 e Q96-1 a Q96-17) e **não foram aplicadas por erro meu de registro**, nesta revisão nem nas 21 e 22. Entram na revisão 24 se você mandar consolidar (entidades `Mov_Ecf_Apuracao_Linha_Valor`, `Mov_Ecf_Escolha_Contador_Ano` e `Mov_Dere_Linha_Mes`, o campo `Base_Estimativa` e a carga de 4.486 linhas). Abertas: Q93-3b, Q93-7 e Q93-8 | Documentos 38 (seção 0) e 118 |
| Carga de partida dos tipos de baixa e das linhas `y520`                                                                 | Depende do de-para (Q113-5)                                                                                                                                                                                                                                                                                                                                                                                                                                          | Documento 38                  |

### 5. Pontos de atenção

- **O ID_Lote da baixa mudou de significado.** Até a revisão 22, “baixa sem lote” podia ser lida como “não contabilizada”; agora a baixa de encontro tem lote, igual às outras. **Qualquer código que tenha sido escrito com a regra antiga** (por exemplo, uma consulta que procura o lançamento do encontro só pelo `Mov_Titulo_Encontro_Contas`) continua achando o lote, mas deve aceitar que ele também aparece pela baixa.
- **O lançamento da variação cambial do encontro é leitura minha.** O exemplo do documento 114 aplica o item 5 do documento 101 ao encontro; o lançamento exato da variação na baixa comum não está escrito linha a linha em nenhum documento. O contador confirma.
- **Retenção no encontro.** O dicionário permite a retenção na baixa de encontro; **de onde sai o valor retido, se não há dinheiro na baixa**, e se a compensação é fato gerador são perguntas do contador, sem resposta (documento 38, seção 2.2). Nenhum campo foi criado para isso.
- `boleto` **sem de-para.** O valor existe na remessa, mas **sem a Q113-5 o ERP ainda não sabe achar o tipo da baixa pela forma**; o retorno bancário continua dependendo do que a revisão 22 já tinha.
- **Auditoria.** 0 achados na primeira passada.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois campo a campo. Mudaram exatamente 6 campos, em 5 entidades, todos listados na seção 3: 2 de tipo (os dois valores de enumeração) e 4 só de descrição. Nenhuma entidade ganhou ou perdeu campo.
- **DDL:** gerado nos dois dialetos, com as mesmas contagens da revisão 22. No PostgreSQL 16 tudo rodou numa instância nova, sem erro.
- **T-SQL:** 14.977 comandos lidos por analisador de sintaxe, sem erro de leitura. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos, com o texto de revisão atualizado. Os diagramas não mudaram, porque nenhuma referência mudou.
- **Limites:** nada foi validado pelo contador; a regra de retenção e a variação cambial do encontro são dele.

## Revisão 24: documento 122

*Origem: documento 122 (`122-Consolidacao-Revisao-24`), título original: Consolidação da Revisão 24 — Documento 122.*

*Relatório do que entrou no dicionário com o seu "aplicar tudo que está pendente para aplicar e consolidar" de 26/10/2026, do que ficou de fora e de como conferi. A revisão 24 aplica o que você respondeu **e cujos campos você viu**: as respostas dos documentos 93 e 96 (Q93 e Q96, que estavam sem registro por erro meu), a moeda estrangeira do título e da baixa (Q101-1, Q101-8 a Q101-8g, documentos 119 a 121) e a regra do adiantamento em moeda (Q101-10, só como texto). Entram **3 entidades, 2 campos novos e 1 valor de domínio**, mais o texto de 20 campos em 11 entidades. O que não foi respondido, ou cujo campo você ainda não viu, **não altera o dicionário**; a lista está no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

| | Revisão 23 | Revisão 24 | Diferença |
|---|---:|---:|---:|
| Entidades | 922 | 925 | **+3** |
| Campos | 9.998 | 10.033 | **+35** |
| Campos de referência (FK) | 2.685 | 2.696 | **+11** |
| Referências genéricas | 50 | 50 | 0 |
| Valores de `Cad_Classe_Sistema.Dominio` | 273 | 274 | **+1** (`indicador_aliquota_csll_ecf`) |
| Entidades mestres (identidade e versão) | 186 | 186 | 0 |
| Campos com texto alterado | | | **20**, em 11 entidades |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.108 / 2.871 / 2.943 / 8.054 | 1.111 / 2.882 / 2.954 / 8.087 | +3 / +11 / +11 / +33 |
| Comandos T-SQL lidos pelo analisador | 14.977 | 15.035 | +58 |
| Linhas da carga das tabelas dinâmicas da ECF | 4.475 | 4.486 | +11 |

Dos 35 campos novos, 33 estão nas três entidades novas e 2 em entidades que já existiam (`Mov_Titulo_Baixa.Valor_Arredondamento_Com_Sinal` e `Mov_Apuracao_Irpj_Csll.Base_Estimativa`).

Auditoria: **0 achados** na primeira passada. **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.111 tabelas, 2.882 chaves estrangeiras e 8.087 comentários conferidos no banco. O T-SQL foi só lido pelo analisador (sqlglot), sem erro de leitura; não foi executado num SQL Server.

Módulos alterados: Fase 0 (revisão 72), Contas a Pagar/Receber (20) e Contabilidade & Fiscal (42). Tesouraria não mudou e fica na revisão 11.

### 2. Como li o "consolidar"

Você escreveu "aplicar tudo que está pendente para aplicar e consolidar". Mantive a regra do projeto: entra o que você respondeu **e cujos campos você já viu**. Onde a resposta pedia uma leitura minha, ela está abaixo; **se alguma estiver errada, diga e eu corrijo na revisão 25**.

- **Q93 e Q96 entram** (D-N365 e D-N366): você respondeu em 22/10/2026 e eu não tinha registrado (documento 118, seção 9). Os campos das três entidades novas já tinham sido apresentados nos documentos 93, 96 e 118.
- **"Sim para três" (Q101-8f1, 8f2 e 8f3)** foi lido como **sim às três**: o campo de arredondamento está aprovado, acima de R$ 0,04 a baixa não é confirmada e o valor do campo é lançado no lote numa conta de resultado parametrizada (D-N364).
- **"0,04 centavos"** (Q101-8b) foi lido como **R$ 0,04**, para mais ou para menos, sem percentual, e como **parâmetro** com esse valor de partida, e não como constante.
- **Q101-8d** (sem aprovação do banco, o item fica pendente e não há baixa) foi lida como cobrindo também o retorno que vem sem a taxa do contrato.
- **Q101-8e** (desconto e juros em moeda, convertidos pela taxa de câmbio) foi lida como a **taxa da baixa**, a do contrato de câmbio ou, sem contrato, a de referência; a variação cambial incide só sobre o valor baixado.
- **Q101-1 ("seguir com todas as sugestões")** foi lida como a recomendação do documento em cada pergunta; **a precisão de 8 casas** foi aplicada só à cotação da série (`Mov_Serie_Cotacao_Valor.Valor`), e não como decisão geral do mapa de precisão numérica.
- **Q101-10** (reavaliar o adiantamento em moeda todo mês, a sua escolha depois da pergunta de esclarecimento) entra **só como regra escrita** no campo de moeda do crédito. A entidade do documento 120 **não entra**, porque você não respondeu à Q101-10a a Q101-10c.
- **Q93-2:** a leitura `M350(344)` está aplicada na linha M350A 171. A M350R 345 também está com o número da tabela faltando (`M(170)`), mas **a leitura `M350(344)` não serve para ela** (a linha 344 já está na fórmula); a leitura por simetria é `M350(170)`, que é minha e você não confirmou. **Deixei a M350R 345 como publicada** e registrei na pendência da carga (seção 5; pergunta Q122-1 no documento 38).

### 3. O que entrou

| Onde | O que mudou | Decisão |
|---|---|---|
| `Mov_Ecf_Apuracao_Linha_Valor` (**nova**, 10 campos) | O valor de cada linha de tabela dinâmica da ECF por apuração (a cadeia do lucro real): o valor em `Valor_Com_Sinal`, a origem (cálculo, lançamento, manual ou importado), o valor calculado quando o contador altera, e quem alterou, quando e por quê | D-N365, Q93-3 |
| `Mov_Ecf_Escolha_Contador_Ano` (**nova**, 8 campos) | O que o contador escolhe por empresa e ano para o registro 0020 da ECF: o indicador de alíquota da CSLL (`IND_ALIQ_CSLL`, domínio `indicador_aliquota_csll_ecf`) e a quantidade de SCP (`IND_QTE_SCP`). A chave primária se chama `ID_Escolha_Contador_Ano` | D-N365, Q93-5 e Q93-5d |
| `Mov_Dere_Linha_Mes` (**nova**, 15 campos) | A DeRE numa entidade mensal única: uma linha por empresa, mês, conta contábil, tipo de informação (valor base ou dedução) e `codTrib`; o valor é informado pelo usuário e o cálculo da conferência contra a movimentação da conta fica guardado na linha | D-N366, Q96-1 a Q96-3, Q96-10 a Q96-12, Q96-15 a Q96-17 |
| `Cad_Classe_Sistema.Dominio` | Novo valor **`indicador_aliquota_csll_ecf`** (e a linha correspondente no anexo do documento 01) | D-N365, Q93-5 |
| `Mov_Apuracao_Irpj_Csll.Base_Estimativa` (**campo novo**) | Enumeração opcional: `receita_bruta` ou `balancete_reducao`. Texto de `Tipo_Apuracao` ajustado | D-N365, Q93-3 |
| `Mov_Titulo_Baixa.Valor_Arredondamento_Com_Sinal` (**campo novo**) | Número com sinal, opcional: a diferença de até R$ 0,04 entre o extrato e o valor calculado; positivo quando o extrato mostra mais; fora do Y520; a conciliação soma o campo ao `Valor_Financeiro` | D-N363 e D-N364, Q101-8f |
| `Mov_Titulo` (texto de 6 campos) | `Valor_Titulo` (valor estimado em reais), `ID_Moeda_Titulo`, `Valor_Titulo_Moeda`, `Taxa_Estimada` (sugerida da série, editável só até o primeiro movimento), `Data_Taxa_Estimada` (dia da cotação usada) e `Referencia_Operacao` (número do contrato de câmbio). O texto passa a dizer "confirmado" | D-N360 e D-N362, Q101-1 e Q101-8a |
| `Mov_Titulo_Baixa` (texto de 5 campos) | `Valor_Desconto` e `Valor_Juros_Multa` (na moeda do título, convertidos pela taxa da baixa), `Taxa_Cambio` (do contrato; de referência, obrigatória, na baixa sem dinheiro), `Valor_Pago_Reais` (tolerância de R$ 0,04; variação cambial na baixa sem dinheiro) e `Valor_Financeiro` (soma do arredondamento) | D-N361 a D-N364, Q101-8 a Q101-8g |
| `Mov_Titulo_Reprogramacao_Item.Valor_Reprogramado` | Texto: o título novo da renegociação nasce com a taxa em que o saldo antigo estava contabilizado | D-N360, Q101-1d |
| `Mov_Credito.ID_Moeda_Credito` | Texto: o adiantamento em moeda é reavaliado todo mês; a variação cambial é calculada. Sem entidade nova | D-N361, Q101-10 |
| `Mov_Serie_Cotacao_Valor.Valor` | Texto: **8 casas decimais**. No DDL o campo sai como `numeric(19,8)` (exceção no gerador; os demais campos chamados `valor` continuam `numeric(19,4)`) | D-N360, Q101-1e |
| `Cad_Ecf_Tabela_Dinamica_Linha.Formula` | Texto: fórmulas com duas versões em duas linhas por vigência; correção do `M(344)` | D-N365, Q93-1 e Q93-2 |
| `Cad_Obrigacao_Leiaute_Campo.Descricao` | Texto: nos 34 campos NS a descrição começa com "Tipo NS (numérico com sinal)" | D-N366, Q96-7 |
| `Mov_Apuracao_Tributo_Item_Complemento.Codigo_Classificacao` | Texto: a cadeia `cCredPres` não ganha campo novo | D-N366, Q96-8 |
| `Cad_Credito_Presumido_Ibs_Cbs.ID_Categoria_Credito_Presumido` | Texto: categoria opcional (o campo já era opcional desde a revisão 19) | D-N366, Q96-9 |
| Carga da ECF (pacote Carga24-ECF) | 11 fórmulas divididas, 4.475 para 4.486 linhas; M350A 171 corrigida; "Tipo NS" nos 34 campos; pendências do leiaute de 205 para 171 linhas | D-N365 e D-N366 |

### 4. O que ficou de fora

| Item | Por que ficou | Onde está |
|---|---|---|
| **Q93-6** (indicador de atividade rural no perfil) | Você decidiu o campo; **o desenho do campo ainda não foi escrito** e você não o viu | Documento 38, seção 0 |
| **Q93-3b, Q93-7 e Q93-8** (rastro do cálculo, linhas do imposto devido, escopo das linhas editáveis) | Sem resposta | Documento 38 |
| **Q118-1, Q118-2 e Q118-3** (S200 90, linha `16.001` da N630A 18, conferência das fórmulas de 2026 contra a lei) | Sem resposta | Documento 38 |
| **`Mov_Credito_Reavaliacao`** (documento 120, Q101-10a a Q101-10c) | Sem resposta; a regra entrou só como texto | Documentos 120 e 38 |
| **Q113-4, Q113-5, Q113-8, Q113-9 e Q113-11** | Sem resposta ou campos não aprovados | Documento 38 |
| **Documento 116** (qualificação do participante, B2) | Q116-1 a Q116-8 sem resposta | Documentos 116 e 38 |
| Q94-2 a Q94-7, Q99, Q107, Q98 (consulta à Receita, que é sua) e demais | Sem resposta ou com o contador | Documento 38 |

### 5. Pontos de atenção

- **A chave primária de `Mov_Ecf_Escolha_Contador_Ano` se chama `ID_Escolha_Contador_Ano`**, e não o nome que o rascunho do documento 93 usava; é o nome pelo padrão do dicionário.
- **A marca "confirmar" dos campos de moeda.** Os documentos 101 e 119 dizem que a revisão 21 pôs a marca "confirmar" nesses campos, mas no texto da revisão 23 **não achei a palavra** nos campos de `Mov_Titulo` e `Mov_Titulo_Baixa`. Nesta revisão o texto passa a dizer "confirmado" e a regra decidida (Q101-1 e Q101-8); se a marca existir em algum lugar que eu não vi, ela precisa sair.
- **A carga é provisória até o contador validar.** O dividir das 11 fórmulas segue a regra da Q93-1; a conferência das fórmulas de 2026 contra a lei (Q118-3) **não foi feita**. Linhas de outros perfis com duas versões ficam como publicadas: P200 26, P400 21 e S200 90, porque a Q93-1 tratou só das tabelas do Lucro Real (N610, N620 e N630).
- **M350R 345 (pendência nova na carga, Q122-1 no documento 38):** a fórmula publicada é `M350(343) - M350(344) + M(170)`. A leitura por simetria é `M350(170)` (a M350A 171 soma a linha 344 da M350R, e a M350R 345 soma a linha 170 da M350A, porque a numeração do M350 é única entre as abas A e R); basta corrigir a linha se você concordar. **Não corrigi porque a sua confirmação foi só do `M(344)` e esta leitura é minha**.
- **A conta de resultado do arredondamento** (Q101-8f3) é do contador; o campo e a regra existem, a conta não.
- **A tolerância de R$ 0,04** é parâmetro com vigência, como os demais valores legais e técnicos.
- **O gerador do DDL ganhou uma exceção de precisão** (`Mov_Serie_Cotacao_Valor.Valor` em `numeric(19,8)`); o mapa geral de precisão (D-5 do documento 31) não mudou.
- **Doc 31:** na seção da onda 6, o texto dizia "Folha & RH (123)" enquanto a tabela já dizia 129 entidades na onda; **corrigi para 125** (4 dos Motores Transversais e 125 da Folha). Era um defeito de texto de revisões anteriores, sem mudar a estrutura.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois campo a campo. Entraram exatamente 3 entidades (10, 8 e 15 campos), 2 campos novos, 1 valor de domínio e o texto de 20 campos em 11 entidades, todos listados na seção 3. Nenhum campo foi removido e nenhuma entidade mudou de módulo.
- **Auditoria:** 0 achados na primeira passada, sobre os Markdown regerados.
- **DDL:** gerado nos dois dialetos (1.111 tabelas, 2.882 chaves estrangeiras, 2.954 índices e 8.087 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro, e conferi no banco `mov_serie_cotacao_valor.valor` em `numeric(19,8)` e `mov_titulo_baixa.valor_arredondamento_com_sinal` em `numeric(19,4)`.
- **T-SQL:** 15.035 comandos lidos por analisador de sintaxe, sem erro de leitura. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos, com diagramas novos, porque 11 referências mudaram.
- **Carga da ECF:** regerei primeiro a carga da revisão 19 e comparei linha a linha: as 4.475 linhas antigas continuam todas lá; mudaram só as 11 divididas e a M350A 171. Os arquivos do plano referencial, das contas, das tabelas dinâmicas e da Parte B são idênticos aos da revisão 19; no leiaute só mudou a `Descricao` dos 34 campos NS.
- **Limites:** nada foi validado pelo contador; a conta do arredondamento, a variação cambial da baixa sem dinheiro e as fórmulas de 2026 são dele.

## Revisão 25: documento 123

*Origem: documento 123 (`123-Respostas-de-27-10-2026-e-o-que-Entra-na-Revisao-25`), título original: Respostas de 27/10/2026 e o que Entra na Revisão 25 — Documento 123.*

*Registro das suas respostas de 27/10/2026 às perguntas Q113-4, Q113-5, Q113-8, Q113-9, Q113-11, Q101-3b, Q101-5, Q101-6, Q101-10a a Q101-10c, Q102-5 e Q102-6, das leituras que fiz de cada uma e do que entra no dicionário **quando você mandar consolidar** (revisão 25). **Nada foi aplicado ao dicionário, ao DDL nem à carga:** o dicionário continua na revisão 24 (925 entidades, 10.033 campos). Onde a resposta foi ambígua ou contrariou a minha recomendação, está dito abaixo, com a leitura que adotei; se alguma estiver errada, diga.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Suas respostas e como as li

| Item | Sua resposta | Leitura que adotei |
|---|---|---|
| Q113-4 | "Sim correto" | Para o **título em reais de não residente**, o valor bruto do Y520 é o **total da baixa** (valor baixado menos desconto mais juros e multa), já que `Valor_Pago_Reais` só existe em moeda estrangeira. Era a pergunta que faltava; o caso do título em moeda já estava no dicionário |
| Q113-5 | "Sim" | Aprovada a entidade nova `Cad_Tipo_Baixa_Forma` com os **7 campos** do documento 38 (janela com vigência, única para o grupo), com `Forma_Origem` como referência a `Cad_Classe_Sistema` (domínio aberto `forma_origem_baixa`), como propus, e não a alternativa de um campo dentro de `Cad_Tipo_Baixa` |
| Q113-8 | "Sim" | Aprovados os **2 campos novos** em `Mov_Titulo_Encontro_Contas`: `ID_Participante_Encontro` (quem lançou) e `ID_Participante_Diferenca` (quem recebe ou deposita a diferença) |
| Q113-9 | "Sim pode" | **Leitura com ambiguidade.** A pergunta tinha duas partes (qual regra para participantes diferentes, e se o participante da diferença pode ser um terceiro). Li "sim pode" como **leitura A** (encontro entre **qualquer** par de participantes, com o participante da diferença obrigatório quando há dinheiro) **e** como sim ao terceiro (qualquer participante cadastrado). Se você queria a leitura B (só o mesmo grupo econômico), diga. O jurídico e o contador seguem confirmando a base legal (documento 38, seção 2.2) |
| Q113-11 | "Sim" | Aprovada a entidade `Mov_Processo_Inconsistencia` com os **13 campos** do documento 38 (domínio aberto `processo_automatico`) |
| Q101-3b | "Não pode ser em moedas diferentes, porém tem que colocar a cotação de equivalência entre elas" | **Ambígua.** Perguntei, e você escolheu: **moedas diferentes são aceitas, e o usuário informa a cotação de equivalência entre as duas**. Isso **contraria** a regra do documento 101 (seção 4.3: crédito e título na mesma moeda). Os campos da cotação e da moeda de paridade foram definidos na Q123-1 (seção 5) |
| Q101-5 | "Sim" | A moeda do título é informada por quem lança, em qualquer origem, sem mexer em pedido, parcela, empréstimo e nota (já no dicionário; confirmada) |
| Q101-6 | "Sim, grifado ou em outra cor indicando que é estimado" | O valor em aberto do título em moeda aparece em reais estimados nos relatórios e no fluxo de caixa, **destacado** (grifado ou em outra cor) como estimativa. É regra de tela e de relatório, **sem campo novo** |
| Q101-10a | "Sim" | Aprovada a entidade `Mov_Credito_Reavaliacao` com os **15 campos** do documento 120 (e não a generalização de `Mov_Titulo_Reavaliacao`) |
| Q101-10b | "Se está em outra moeda é sempre calculada a variação cambial e reavaliado" | **Contraria a minha recomendação** (só o adiantamento financeiro). Li como: **todo crédito em moeda estrangeira**, financeiro ou não (bonificação, cashback, crédito tributário), é reavaliado todo mês e tem variação cambial calculada. O documento 120 limitava o campo `ID_Credito` ao adiantamento financeiro; isso muda. Consequências na seção 3 (Q123-2) |
| Q101-10c | "Sim, última variação cambial" | Na aplicação contra o título, o valor efetivo do crédito é o **valor contabilizado** dele, que é o da **última reavaliação**; a diferença entre esse valor e o do título é a variação realizada na aplicação. Li "última variação cambial" como "o saldo depois da última reavaliação mensal" |
| Q102-5 | "Sim" | As 3 linhas de partida do mapa de sugestão seguem como proposta para o contador validar (é carga, não dicionário; o mapa só ganha linhas depois da validação) |
| Q102-6 | "Depende: se existem informações passadas que dão para sugerir, sugere; a sugestão tem que vir sempre da base de conhecimento que o sistema vai gerando" | **Muda a regra 5 do documento 102** ("nota com itens de naturezas diferentes não sugere nada"): a nota com itens de naturezas diferentes **pode sugerir**, item a item, quando houver histórico; sem histórico, não sugere. Toda sugestão vem da base que o sistema forma com o uso. A base é o histórico das classificações confirmadas (Q123-3, seção 5) |

### 2. O que entra na revisão 25 se você mandar consolidar

| Onde | O que entra | Resposta |
|---|---|---|
| `Cad_Tipo_Baixa_Forma` (**entidade nova**, 7 campos) | De-para entre a forma de pagamento ou recebimento e o tipo da baixa, por sentido, com vigência; domínio novo `forma_origem_baixa` em `Cad_Classe_Sistema`; carga de partida (um tipo por forma, o de-para correspondente) | Q113-5 |
| `Mov_Titulo_Encontro_Contas` (**2 campos novos**) | `ID_Participante_Encontro` e `ID_Participante_Diferenca`; texto: participantes diferentes passam a ser aceitos (leitura A) | Q113-8 e Q113-9 |
| `Mov_Processo_Inconsistencia` (**entidade nova**, 13 campos) | Área de inconsistências, transversal; domínio novo `processo_automatico` | Q113-11 |
| `Mov_Credito_Reavaliacao` (**entidade nova**, 15 campos) | Reavaliação mensal do crédito em moeda; o escopo (todo crédito em moeda) depende da Q123-2 | Q101-10a e 10b |
| `Mov_Credito_Aplicacao.Valor_Aplicado` e texto de `Mov_Credito.ID_Moeda_Credito` | Na aplicação, vale o valor contabilizado do crédito; a variação realizada é a diferença | Q101-10c |
| Texto de `Mov_Titulo_Baixa.Valor_Pago_Reais` e do bloco do Y520 | Título em reais de não residente: valor bruto do Y520 = total da baixa | Q113-4 |
| Regra 5 do documento 102 | Passa a sugerir por item quando há histórico, a partir da base de conhecimento (depende da Q123-3) | Q102-6 |
| Carga do mapa de sugestão | 3 linhas de partida como proposta, `provisorio` até o contador validar | Q102-5 |

**Contagem se tudo entrar (sobre a revisão 24, atualizada com a seção 5):** 928 entidades (+3: `Cad_Tipo_Baixa_Forma`, `Mov_Processo_Inconsistencia` e `Mov_Credito_Reavaliacao`) e 10.074 campos (+41: 7, 13, 15, 2 e os 4 da paridade). As chaves estrangeiras e os domínios eu conto na consolidação.

**O que não entra:** nada do que você respondeu fica de fora; a Q123-1 a Q123-3 foram respondidas no mesmo dia (seção 5).

### 3. Novas perguntas (respondidas em 27/10/2026: ver seção 5)

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q123-1** | **Cotação de equivalência (Q101-3b).** Como os dois itens estão em moedas diferentes, a aplicação do crédito e o encontro de contas precisam guardar a cotação que o usuário informa. Proposta: um campo `Cotacao_Equivalencia` (número, opcional, 8 casas, obrigatório quando a moeda do crédito difere da do título) em `Mov_Credito_Aplicacao`, e o mesmo em `Mov_Titulo_Encontro_Contas`, com a unidade dita no texto (quantas unidades da moeda do título por unidade da moeda do crédito). No encontro, em que moeda fica o `Valor_Encontro` (a do título a pagar, a do a receber ou reais)? Aprova os dois campos, e em que moeda fica o valor do encontro? | Os dois campos; o valor do encontro na moeda do título a pagar, a confirmar com o contador |
| **Q123-2** | **Crédito não financeiro em moeda (Q101-10b).** Pelo documento 101, só o adiantamento financeiro tem `Taxa_Cambio`, obrigatória. Se todo crédito em moeda é reavaliado, o crédito não financeiro em moeda precisa de uma taxa de partida. A `Taxa_Cambio` de `Mov_Credito` passa a ser obrigatória para **todo** crédito em moeda estrangeira? | Sim. O contador confirma o tratamento contábil: pelo que conheço do CPC 02, item não monetário em regra não é reavaliado (leitura minha, não conferida na norma) |
| **Q123-3** | **Base de conhecimento (Q102-6).** A base de conhecimento é o **histórico das classificações já confirmadas** (a natureza que o financeiro confirmou por participante, CFOP e NBS do item), lido pelo sistema para sugerir, **sem entidade nova**? Ou você pensa numa base própria, com campos (por exemplo, contagem de vezes e data da última confirmação)? | Histórico das classificações confirmadas, sem entidade nova: o que o sistema aprende é a natureza mais usada para o mesmo participante e o mesmo CFOP ou NBS |

### 4. Pontos de atenção

- **Q113-9 (leitura A).** O Código Civil, pelo que lembro, pressupõe credor e devedor um do outro para a compensação legal (artigo 368, **não conferido aqui**); entre partes diferentes costuma pedir acordo ou cessão de crédito. O ERP aceita o que você decidiu; a base legal e o tratamento fiscal e contábil são do jurídico e do contador.
- **Q101-10b (crédito não financeiro).** A minha recomendação era só o adiantamento financeiro, porque o crédito não financeiro não tem dinheiro enviado. Segui a sua decisão. A reavaliação cambial de item não monetário é ponto do contador.
- **Q101-3b contraria o documento 101.** A regra de "mesma moeda" saiu; o documento 101 (seção 4.3) e o texto de `Mov_Credito_Aplicacao.Valor_Aplicado` e de `Mov_Titulo_Encontro_Contas.Valor_Encontro` serão ajustados na revisão 25, depois da Q123-1.
- **Q102-6 e as regras do documento 100.** A sugestão continua só **sugerindo**: nunca grava sozinha e nunca bloqueia (regra 10 do documento 100); a natureza só vira classificada quando o financeiro confirma.

### 5. Respostas às Q123-1 a Q123-3 (27/10/2026)

| Item | Sua resposta | Leitura que adotei |
|---|---|---|
| Q123-1 | "Vai ter que definir uma moeda de paridade na hora de colocar o valor de equivalência entre elas; com isto vai ser na moeda selecionada base de paridade" | Na aplicação do crédito e no encontro de contas entre moedas diferentes, o usuário **escolhe a moeda de paridade e informa a cotação de equivalência**, e o valor da aplicação ou do encontro fica **na moeda de paridade**. Como a resposta não dizia se a paridade é uma das duas moedas ou qualquer moeda, perguntei, e você escolheu: **uma das duas moedas dos itens**. Com isso, entram **2 campos em cada uma das duas entidades** (`Mov_Credito_Aplicacao` e `Mov_Titulo_Encontro_Contas`): `ID_Moeda_Paridade` (referência a `Cad_Moeda`, opcional, obrigatório quando as moedas dos itens diferem, só uma das duas moedas) e `Cotacao_Equivalencia` (número, 8 casas, opcional, obrigatório nas mesmas condições). A cotação é **quantas unidades da outra moeda valem uma unidade da moeda de paridade**, e você confirmou em 27/10/2026 com o exemplo do dólar (ver abaixo); o sentido vai no texto do campo. O `Valor_Aplicado` e o `Valor_Encontro` passam a ser **na moeda de paridade**. O seu "sim" à escolha vale como aprovação dos 4 campos (você confirmou a minha leitura em 27/10/2026) |
| Q123-2 | "Sim" | A `Taxa_Cambio` de `Mov_Credito` passa a ser obrigatória para **todo** crédito em moeda estrangeira, financeiro ou não (hoje só no adiantamento financeiro). O contador confirma o tratamento de item não monetário |
| Q123-3 | "Sim" | A base de conhecimento do mapa de sugestão é o **histórico das classificações já confirmadas** (natureza por participante, CFOP e NBS do item), **sem entidade nova**; o que o sistema aprende é a natureza mais usada para o mesmo participante e o mesmo CFOP ou NBS |

**Confirmação do sentido da cotação (27/10/2026).** Você respondeu "sim" às duas leituras e deu o exemplo: com o dólar a R$ 5,00, são necessários 5 reais para comprar 1 dólar, e 0,2 dólar para comprar R$ 1,00. Isso vale para as duas escolhas de paridade, e o texto de `Cotacao_Equivalencia` dirá: **se a paridade é o dólar, a cotação é 5,00 (reais por dólar); se a paridade é o real, a cotação é 0,2 (dólares por real)**. A cotação é sempre a quantidade da outra moeda por 1 unidade da moeda de paridade, e quem a informa é o usuário.

**O que isso muda na lista da seção 2:** entram também os 4 campos da paridade (2 em `Mov_Credito_Aplicacao` e 2 em `Mov_Titulo_Encontro_Contas`), o texto de `Valor_Aplicado` e de `Valor_Encontro` (na moeda de paridade), a obrigatoriedade da `Taxa_Cambio` do crédito em moeda e a regra 5 do documento 102 reescrita sobre o histórico das classificações. **Fica para o contador:** como a variação cambial realizada de cada título se apura quando o valor do encontro está na moeda de paridade, que pode ser a de um só dos dois títulos (o documento 114 só trata do encontro em reais ou na moeda dos dois títulos).

### 6. Também entra na revisão 25: a remessa internacional (documentos 107 e 124)

Em 27/10/2026 você aprovou ("sim aprovo") as Q107-1 a Q107-6 e os sete pontos do documento 124. Se você mandar consolidar, entram **+1 entidade** (`Mov_Remessa_Bancaria_Item_Exterior`, 16 campos), **3 campos** em `Cad_Participante_Dados_Bancarios` (banco intermediário), **3 campos** em `Mov_Retorno_Bancario_Item` (contrato, taxa e valor do câmbio em reais) e o valor `transferencia_internacional` em `Forma_Lancamento`, mais os textos de `Valor_Principal_Remessa`, `Codigo_Banco_Favorecido`, `Valor_Total_Ocorrencia`, `Valor_Reais_Ocorrencia` e `Valor_Arredondamento_Com_Sinal`. **Contagem da revisão 25 com tudo o que espera: 929 entidades e 10.096 campos** (928 e 10.074 da seção 2, mais 1 e 22).

### 7. Também entra na revisão 25: o presumido (documentos 99 e 125)

Em 27/10/2026 você respondeu **sim** às Q99-2, Q99-3, Q99-4, Q99-5 e Q99-6 e **não** à Q99-1 (P130 e P230 entram agora). Se você mandar consolidar: **+1 campo** (`Codigo_Referencia` em `Cad_Ecf_Tabela_Dinamica_Linha`, Q99-5) e as regras e textos da apuração do presumido. **Contagem da revisão 25 com tudo o que espera: 929 entidades e 10.097 campos.** A entidade de mapeamento de contas às linhas (`Cad_Ecf_Linha_Mapeamento`, 10 campos) **só entra se você aprovar a Q125-1**; com ela seriam **930 entidades e 10.107 campos**.

## Revisão 25: documento 133

*Origem: documento 133 (`133-Consolidacao-Revisao-25`), título original: Consolidação da Revisão 25 — Documento 133.*

*Relatório do que entrou no dicionário com o seu “consolidar” de 27/10/2026, do que ficou de fora e de como conferi. A revisão 25 aplica o que você respondeu **e cujos campos você viu** depois da revisão 24: a área de inconsistências e o de-para entre forma e tipo da baixa (Q113), a reavaliação do crédito em moeda (Q101-10) e a paridade entre moedas (Q101-3b, Q123), a remessa ao exterior (Q107, documentos 124), o indicador do ISPB e do SWIFT (Q108-1 e Q129), o mapeamento de contas do presumido (Q99, Q125), o X280 (Q131, Q132), o Refis e o critério de caixa (Q126 a Q128) e a qualificação do participante (Q116-4 e Q116-5). Entram **7 entidades, 19 campos em entidades existentes, 3 valores de enumeração e 2 domínios**, mais o texto de regra de 16 campos. O que não foi respondido, ou cujo campo você ainda não viu, **não altera o dicionário**; a lista está no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

|                                                            | Revisão 24                    | Revisão 25                    | Diferença                                             |
|------------------------------------------------------------|-------------------------------|-------------------------------|-------------------------------------------------------|
| Entidades                                                  | 925                           | 932                           | **+7**                                                |
| Campos                                                     | 10.033                        | 10.130                        | **+97**                                               |
| Campos de referência (FK)                                  | 2.696                         | 2.724                         | **+28**                                               |
| Referências genéricas                                      | 50                            | 51                            | **+1** (`Mov_Processo_Inconsistencia.ID_Origem`)      |
| Valores de `Cad_Classe_Sistema.Dominio`                    | 274                           | 276                           | **+2** (`forma_origem_baixa` e `processo_automatico`) |
| Entidades mestres (identidade e versão)                    | 186                           | 186                           | 0                                                     |
| Campos com texto alterado (entidades existentes)           |                               |                               | **16**, em 11 entidades                               |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.111 / 2.882 / 2.954 / 8.087 | 1.118 / 2.910 / 2.985 / 8.179 | +7 / +28 / +31 / +92                                  |
| Comandos T-SQL lidos pelo analisador (sqlglot)             | 15.035                        | 15.193                        | +158                                                  |
| Linhas da carga das tabelas dinâmicas da ECF               | 4.486                         | 4.486                         | 0 (com a coluna nova `Codigo_Referencia`)             |

Dos 97 campos novos, 78 estão nas sete entidades novas e 19 em nove entidades que já existiam. Aritmética conferida: 925 + 7 = 932 entidades e 10.033 + 97 = 10.130 campos.

Auditoria: **0 achados** (a primeira passada achou 1, o campo `Forma_Origem` de `Cad_Tipo_Baixa_Forma`, que é referência e não tinha o prefixo `ID_`; passou a se chamar `ID_Forma_Origem`). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.118 tabelas, 2.910 chaves estrangeiras e 8.179 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 73), Contas a Pagar/Receber (21), Tesouraria (12) e Contabilidade & Fiscal (43).

### 2. Como li o “consolidar”

Mantive a regra do projeto: entra o que você respondeu **e cujos campos você já viu**. Onde a resposta pedia uma leitura minha, ela está abaixo; **você as confirmou em 28/10/2026 (documento 38, seção 0.1); se alguma estiver errada, diga e eu corrijo na revisão 26**.

- **Q113-9 (“sim pode”)**: leitura A. O encontro aceita qualquer par de participantes e o participante da diferença é obrigatório quando há dinheiro e os participantes diferem; o terceiro pode ser o participante da diferença. A base legal e o tratamento fiscal são do jurídico e do contador (documento 38, seção 2.2).
- **Q101-10b** (texto corrigido em 28/10/2026, D-N396): todo crédito em moeda estrangeira, financeiro ou não, é reavaliado todo mês (contra a minha recomendação), **nos dois sentidos**: o crédito dado a fornecedor (valor a receber) e o recebido de cliente (valor a pagar). O título a pagar e o a receber já eram reavaliados por `Mov_Titulo_Reavaliacao`. A correção foi só de texto (descrições de `Mov_Credito.ID_Moeda_Credito`, `Mov_Credito_Reavaliacao` e `Mov_Credito_Reavaliacao.ID_Credito`); os totais não mudaram. O contador confirma o tratamento de item não monetário.
- **Q101-10c**: na aplicação vale o valor contabilizado depois da última reavaliação; a diferença para o título é variação realizada.
- **Q101-3b e Q123-1**: moedas diferentes aceitas na aplicação do crédito e no encontro; o usuário escolhe a moeda de paridade (uma das duas) e informa a cotação de equivalência, que é a quantidade da outra moeda por uma unidade da paridade (dólar a R\$ 5,00: paridade dólar = 5,00; paridade real = 0,2). O valor fica na moeda de paridade.
- **Q99-1**: “contas mapeadas para estes registros” lido como **várias contas contábeis somando numa mesma linha** (P130, P200 e P400), com a opção de ligar um código do plano referencial (Q125-1; é leitura minha: a entidade tem `Operacao` somar ou subtrair).
- **“Sim aprovo” (documento 124)**: sim às seis perguntas do documento 107 e aos sete pontos do documento 124, inclusive `Taxa_Cambio_Contrato_Previo`.
- **Q129-2 (“deixar ainda o país na regra”; esclarecida em 28/10/2026: “sim tem o Código do banco, mas deixar sempre o país nas regras”)**: país e indicador juntos na regra de obrigatoriedade (documento 129, seção 2.1), leitura confirmada por você. Instituição fora do Brasil não tem ISPB: o `Codigo_Ispb` preenchido **bloqueia** (“bloquear” é leitura minha, a partir da sua frase da Q129-7a). Em 28/10/2026 você também confirmou todas as demais leituras minhas listadas na seção 0.1 do documento 38.
- **Q128-1**: lida como valendo a Q126-2 (a regra por datas do perfil e o trimestre de Refis se houve Refis em algum dia dele). O contador confirma.
- **Q128-5** (regime escolhido no começo do ano): lida com ressalva; o ERP avisa e orienta a trocar no ano seguinte.
- **Q132-3 (“fazer a recomendação”)**: `Tipo_Beneficio` com as 11 opções do manual e `Tipo_Projeto` com as 12, sem o “00 não preenchido”.
- **Nome do campo do NCM do X280**: o documento 132 chamava `ID_Ncm`, que apontaria para `Cad_NCM`, entidade que **não existe**; o campo é `ID_Classificacao_NCM`, referência a `Cad_Classificacao_Mercadoria`, no padrão do dicionário.
- **Q116-5**: só o valor `cnpj_pessoa_fisica` em `Tipo_Inscricao`; a data de início (1º/1/2027) é parâmetro com vigência no B0a.

### 3. O que entrou

#### 3.1 Entidades novas (7)

| Entidade (módulo)                                   | Campos | O que é                                                                                                                                                                                                                                       | Decisão                                                 |
|-----------------------------------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| `Mov_Processo_Inconsistencia` (Fase 0)              | 13     | A área de inconsistências transversal: o processo que parou, o tipo (erro ou pendência), o registro de origem, a data e quem tratou, e o que foi feito (corrigido e reprocessado ou descartado). Aberta enquanto `Data_Tratamento` está vazia | D-N367 e D-N368, Q113-11                                |
| `Cad_Tipo_Baixa_Forma` (Contas a Pagar/Receber)     | 7      | O de-para entre a forma de pagamento ou recebimento e o tipo da baixa, por sentido e vigência                                                                                                                                                 | D-N367, Q113-5                                          |
| `Mov_Credito_Reavaliacao` (Contas a Pagar/Receber)  | 15     | A reavaliação mensal do crédito em moeda: saldo, taxa de fechamento, valor em reais antes e depois, variação, lote contábil e status                                                                                                          | D-N361, D-N368 e D-N370, Q101-10, Q101-10a a c e Q123-2 |
| `Mov_Remessa_Bancaria_Item_Exterior` (Tesouraria)   | 16     | A ordem de pagamento ao exterior: moeda, natureza do câmbio, SWIFT, IBAN, roteamento, intermediário, responsável pelas tarifas e contrato de câmbio prévio com a taxa                                                                         | D-N371, Q107 e documento 124                            |
| `Cad_Ecf_Linha_Mapeamento` (Contabilidade & Fiscal) | 10     | O mapeamento de contas (ou de códigos do plano referencial) às linhas editáveis do P130, do P200 e do P400                                                                                                                                    | D-N372 e D-N385, Q99-1, Q99-2 e Q125-1                  |
| `Cad_Incentivo_Fiscal_Ir` (Contabilidade & Fiscal)  | 12     | Cada benefício fiscal, projeto e estabelecimento do X280                                                                                                                                                                                      | D-N385 e D-N387, Q131-1 e Q132-1 a Q132-4               |
| `Mov_Ecf_Incentivo_Ano` (Contabilidade & Fiscal)    | 5      | O valor de cada projeto do X280 em cada ano-calendário                                                                                                                                                                                        | D-N385 e D-N387, Q132-2                                 |

#### 3.2 Campos novos em entidades existentes (19)

| Entidade                           | Campos novos                                                                                                                    | Decisão                                         |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| `Cad_Instituicao_Financeira`       | `Tipo_Identificador` {ispb, bic_swift}                                                                                          | D-N376 a D-N381, Q108-1 e Q129                  |
| `Cad_Conta_Bancaria`               | `Tipo_Identificador_Conta` {agencia_numero, iban}                                                                               | D-N377, D-N379 a D-N381                         |
| `Cad_Participante_Dados_Bancarios` | `Tipo_Identificador_Conta` (opcional), `ID_Instituicao_Intermediaria`, `Codigo_Roteamento_Intermediario`, `Conta_Intermediaria` | D-N381 e D-N371, Q129-6 e Q107-5                |
| `Cad_Participante_Situacao_Cnpj`   | `ID_Natureza_Juridica`                                                                                                          | D-N392, Q116-4                                  |
| `Mov_Credito_Aplicacao`            | `ID_Moeda_Paridade`, `Cotacao_Equivalencia`                                                                                     | D-N369 e D-N370, Q101-3b e Q123-1               |
| `Mov_Titulo_Encontro_Contas`       | `ID_Participante_Encontro`, `ID_Participante_Diferenca`, `ID_Moeda_Paridade`, `Cotacao_Equivalencia`                            | D-N367 a D-N370, Q113-8, Q113-9, Q101-3b        |
| `Mov_Retorno_Bancario_Item`        | `Numero_Contrato_Cambio`, `Taxa_Cambio_Ocorrencia`, `Valor_Reais_Ocorrencia`                                                    | D-N371, Q107-2                                  |
| `Cad_Empresa_Perfil_Fiscal`        | `Optante_Refis`, `Criterio_Reconhecimento_Receita`                                                                              | D-N373 e D-N374, Q126-2, Q126-3, Q128-1, Q128-2 |
| `Cad_Ecf_Tabela_Dinamica_Linha`    | `Codigo_Referencia`                                                                                                             | D-N372, Q99-5                                   |

#### 3.3 Domínios e valores de enumeração

- `Cad_Classe_Sistema.Dominio`: `forma_origem_baixa` e `processo_automatico`, ambos abertos, com valores de partida no anexo do documento 01 (a confirmar na implantação).
- `Cad_Participante_Inscricao.Tipo_Inscricao`: `cnpj_pessoa_fisica` (D-N393).
- `Mov_Remessa_Bancaria_Item.Forma_Lancamento`: `transferencia_internacional` (D-N371).
- `Mov_Ecf_Apuracao_Linha_Valor.Origem`: `contas_mapeadas` (D-N372 e D-N385).

#### 3.4 Texto de regra alterado (16 campos, 11 entidades)

| Entidade                        | Campos                                                                                                                                    | Decisão                     |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| `Mov_Credito`                   | `ID_Moeda_Credito`, `Taxa_Cambio` (obrigatória em todo crédito em moeda)                                                                  | Q101-10a, Q101-10b e Q123-2 |
| `Mov_Credito_Aplicacao`         | `Data_Aplicacao` (adiantamento no caixa só entra como receita na aplicação), `Valor_Aplicado` (valor contabilizado; na moeda de paridade) | Q127-6, Q101-10c e Q123-1   |
| `Mov_Titulo_Encontro_Contas`    | `Valor_Encontro` (moeda de paridade; qualquer par de participantes)                                                                       | Q123-1 e Q113-9             |
| `Mov_Titulo_Baixa`              | `Valor_Pago_Reais` (título em reais de não residente; baixa automática de ordem ao exterior), `Valor_Arredondamento_Com_Sinal`            | Q113-4 e Q107-2a            |
| `Mov_Remessa_Bancaria_Item`     | `Forma_Lancamento`, `Valor_Principal_Remessa`, `Codigo_Banco_Favorecido`                                                                  | D-N371                      |
| `Mov_Retorno_Bancario_Item`     | `Valor_Total_Ocorrencia` (na moeda da ordem)                                                                                              | D-N371                      |
| `Mov_Apuracao_Irpj_Csll`        | `ID_Lote` (a provisão usa o valor da apuração)                                                                                            | Q126-1                      |
| `Cad_Ecf_Tabela_Dinamica_Linha` | `Formula` (funções do presumido como leitura provisória; teste de 108 de 108 linhas)                                                      | Q99-6 e documento 126       |
| `Mov_Ecf_Apuracao_Linha_Valor`  | `Origem` (valor `contas_mapeadas`)                                                                                                        | Q99-2 e Q125-1              |
| `Cad_Classe_Sistema`            | `Dominio`                                                                                                                                 | Q113-5 e Q113-11            |
| `Cad_Participante_Inscricao`    | `Tipo_Inscricao`                                                                                                                          | Q116-5                      |

### 4. O que ficou de fora

| Item                                                                | Por que ficou                                                                                                 | Onde está               |
|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|-------------------------|
| **Q93-6** (indicador de atividade rural no perfil)                  | O campo foi decidido, **o desenho ainda não foi escrito** e você não o viu                                    | Documento 38, seção 0   |
| **Q94-4** (`Tipo_Servico_Agencia` no cadastro da agência)           | O rótulo da sua resposta era Q94-2; li como Q94-4, **você ainda não confirmou**, e o cadastro exato é do B5   | Documento 38, seção 0   |
| **Entidade do B2** (qualificação do participante)                   | Q116-1 a Q116-3 e Q116-6 sem resposta; Q116-7 e Q116-8 entram com o B2                                        | Documentos 116 e 38     |
| **Caixa no presumido** (documento 127) e **atividade de presunção** | Q127-2 a Q127-5 sem resposta (as propostas dos documentos 127 e 128 levariam a 933 entidades e 10.146 campos) | Documento 38, seção 1.3 |
| **Q125-2, Q125-6, Q128-3 a Q128-7, Q132-5, Q130-1 a Q130-5**        | Sem resposta                                                                                                  | Documento 38            |
| **Q93-3b, Q93-7, Q93-8, Q118-1 a Q118-3, Q122-1**                   | Sem resposta                                                                                                  | Documento 38            |
| **Q99-4** (P300 15 e P500 13, atado à Q93-7)                        | A Q93-7 não foi respondida                                                                                    | Documento 38, seção 0   |
| Q94-2, Q94-5, Q94-6                                                 | Registradas (documentos 115 e 94, D-N388, D-N390 e D-N391), sem campo novo                                    | Documento 14            |
| Q102-5, Q103-6                                                      | São carga e regra do Motor, não dicionário                                                                    | Documento 38, seção 0   |

### 5. Pontos de atenção

- `Mov_Remessa_Bancaria_Item_Exterior` **fica na onda 3 do DDL**, e não na 1 (a das outras entidades da Tesouraria): ela exige `Cad_Natureza_Operacao_Cambial`, que é da Contabilidade & Fiscal. A ordem ao exterior só pode ser criada depois da onda 3. É a única entidade que mudou de onda; as 63 chaves estrangeiras que esperam a onda de destino são as mesmas.
- `Cotacao_Equivalencia` **sai como** `numeric(19,8)` no DDL (exceção nova no gerador, como `Mov_Serie_Cotacao_Valor.Valor` na revisão 24); `Taxa_Cambio_Ocorrencia` e `Taxa_Cambio_Contrato_Previo` saem como `numeric(15,8)` pela regra geral das taxas.
- **Nenhuma entidade mestre nova**: as entidades com vigência desta revisão são de janela (só o trio de vigência, sem `_Versao`), como `Cad_Tipo_Baixa_Bloco`.
- `Mov_Processo_Inconsistencia.Origem_Tipo` **é texto (60)**, e não enumeração fechada, porque a área é transversal a todos os módulos; `ID_Origem` conta como referência genérica (51 agora). A escolha é minha.
- **Valores de partida** de `forma_origem_baixa` (pagar e receber) e de `processo_automatico` estão no anexo do documento 01; a lista do receber é a que você aceitou na Q113-6, a do pagar e a de processos são **propostas minhas** para confirmar na implantação.
- **Texto da Q101-3b no documento 101** (a regra de mesma moeda da seção 4.3) deixa de valer na aplicação do crédito; o texto do campo `Valor_Aplicado` já diz isso. O documento 101 em si não foi alterado.
- **Q127-6**: o IRPJ e a CSLL por caixa estão no texto de `Data_Aplicacao`; o IBS e a CBS sobre o adiantamento seguem como leitura a confirmar (Q128-6).
- **Q126-2 e Q128-1**: a regra do Refis por datas foi aplicada como no documento 128; o contador confirma o ingresso no meio do trimestre.
- **A carga** (4.486 linhas das tabelas dinâmicas da ECF) ganha a coluna `Codigo_Referencia`; as 4 colisões da X480 (códigos 11, 181, 191 e 211, que coincidem com 1.1, 18.1, 19.1 e 21.1 em vigências que se sobrepõem; 8 linhas) ficam sem valor e vão para `Pendencias_Carga.csv`.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 7 entidades (13, 7, 15, 16, 10, 12 e 5 campos), 19 campos novos, 3 valores de enumeração, 2 domínios e o texto de 16 campos em 11 entidades. Nenhum campo foi removido e nenhuma entidade mudou de módulo.
- **Auditoria:** 1 achado na primeira passada (prefixo `ID_` de `Forma_Origem`), corrigido; fechou com 0 achados.
- **DDL:** gerado nos dois dialetos (1.118 tabelas, 2.910 chaves estrangeiras, 2.985 índices e 8.179 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro; conferi no banco que `mov_credito_aplicacao.cotacao_equivalencia` e `mov_titulo_encontro_contas.cotacao_equivalencia` são `numeric(19,8)`, `mov_retorno_bancario_item.taxa_cambio_ocorrencia` é `numeric(15,8)` e `mov_retorno_bancario_item.valor_reais_ocorrencia` é `numeric(19,4)`, e que as contagens de tabelas, chaves e comentários batem com o gerador.
- **T-SQL:** 15.193 comandos lidos por analisador de sintaxe (sqlglot), sem erro de leitura; o aumento de 158 comandos é exatamente 7 tabelas, 28 chaves estrangeiras, 31 índices e 92 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos, com diagramas novos.
- **Limites:** nada foi validado pelo contador; o tratamento do crédito não monetário, a variação cambial do encontro em moedas diferentes, o Refis no trimestre e as conferências do X280 são dele.

## Revisão 26: documento 145

*Origem: documento 145 (`145-Consolidacao-Revisao-26`), título original: Consolidação da Revisão 26 — Documento 145.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 28/10/2026, do que ficou de fora e de como conferi. A revisão 26 aplica o **B1 completo** que você escolheu: a Duimp no leiaute da Nota 77 (documento 142), a leitura pela API do Portal Único, o Pagamento Centralizado e o ICMS da importação, o catálogo de produtos e operadores (documento 143), as despesas da nota, o aluguel recebido e a locação de pessoa física (documento 144); mais o **B2** (documento 116, qualificação do participante perante a CBS), as regras de texto já respondidas (Q134 e Q135) e as cargas. Entram **54 entidades novas, 14 campos novos em 5 entidades existentes e o texto de 11 campos em 8 entidades**. O dicionário passa de 932 entidades e 10.130 campos para **986 entidades e 10.714 campos**.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

| | Revisão 25 | Revisão 26 | Diferença |
|---|---:|---:|---:|
| Entidades | 932 | 986 | **+54** |
| Campos | 10.130 | 10.714 | **+584** |
| Campos de referência (FK) | 2.724 | 2.832 | **+108** |
| Referências genéricas | 51 | 53 | **+2** (`Mov_Duimp_Despesa_Rateio.ID_Origem` e `Mov_Duimp_Importacao_Ocorrencia.ID_Registro_Destino`) |
| Valores de `Cad_Classe_Sistema.Dominio` | 276 | 291 | **+15** domínios novos, todos abertos |
| Entidades mestres (identidade e versão) | 186 | 192 | **+6** |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.118 / 2.910 / 2.985 / 8.179 | 1.178 / 3.024 / 3.099 / 8.762 | +60 / +114 / +114 / +583 |
| Comandos T-SQL lidos pelo analisador (sqlglot) | 15.193 | 16.064 | +871 |
| Linhas da carga das tabelas dinâmicas da ECF | 4.486 | 4.488 | +2 (P200 26 e P400 21 divididas, Q135-1) |
| Carga da lista legal (`Cad_Lista_Legal_Item`) | 0 | 708 | +708 (provisória) |

Dos 584 campos novos, 570 estão nas 54 entidades novas (550 no B1, 53 entidades, e 20 no B2) e 14 em cinco entidades que já existiam. Aritmética conferida: 932 + 54 = 986 entidades, 10.130 + 584 = 10.714 campos e 2.724 + 108 = 2.832 campos de referência (105 nas entidades novas e 3 nas existentes). As 192 entidades mestres são as 186 de antes mais seis novas: `Cad_Operador_Estrangeiro`, `Cad_Comex_Codigo`, `Cad_Duimp_Fundamento_Cclasstrib`, `Cad_Duimp_Tributo_Parametro`, `Cad_Pcce_Conta_Autorizada` e `Cad_Participante_Qualificacao_Cbs`.

Auditoria: **0 achados em aberto** (a primeira passada achou 52, explicados na seção 6). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.178 tabelas, 3.024 chaves estrangeiras e 8.762 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 74), Contas a Pagar/Receber (22) e Contabilidade & Fiscal (44). **As 54 entidades novas estão todas na Contabilidade & Fiscal** (seção 2).

### 2. Como li o "consolidar"

Você respondeu "B1 completo (Recomendado)": entram os documentos 142, 143 e 144 inteiros, a entidade do B2, as cargas e os textos de regra já respondidos. O B1 ainda tem perguntas sem resposta (Q144-1 a Q144-12), então **entra com as minhas leituras marcadas abaixo**; se alguma estiver errada, diga e eu corrijo na revisão 27.

- **Módulo.** As 54 entidades novas ficam na **Contabilidade & Fiscal** (seção 40 do documento 10, anexo), onde já moram a nota de saída de importação e a locação. `Mov_Locacao_Pagamento` fica nesse módulo, mas **vai para a onda 5 do DDL**, porque exige `Cad_Gestao_Contrato`.
- **Tipos.** Os tipos que as especificações usavam e o dicionário não tem foram convertidos: "decimal (p,s)" virou `número (p,s)` (por exemplo, `número (16,7)` na Duimp, R1 do documento 142; o gerador do DDL passou a ler essa forma e gera `numeric(16,7)`); "inteiro" virou `número`; "enumeração (12 valores)" dos quatro campos `Tipo_Tributo` virou a lista dos 12 tipos do Portal; "código (N, domínio aberto)" virou `código (N)`.
- **Obrigatoriedade (leitura minha).** Na Duimp, **o que não é chave nem referência ao pai é opcional**, porque a importação grava o que conseguir e abre aviso para o resto (R9 do documento 143); ficaram obrigatórios só os identificadores (número da Duimp, versão, item, tipo de tributo e semelhantes) e as referências ao pai (versão, item, importação). Cada entidade tem a lista exata no documento 142.
- **Identidade.** Os campos das "chaves únicas" dos documentos 142 e 143 foram marcados como `--- identidade`: `Mov_Duimp` (número), `Mov_Duimp_Versao` (Duimp e versão), `Mov_Duimp_Item` (versão e número do item), `Mov_Duimp_Tributo_Total`, `Mov_Duimp_Item_Tributo`, `Cad_Operador_Estrangeiro` (código e versão), `Cad_Comex_Codigo` (tabela e código), `Cad_Duimp_Fundamento_Cclasstrib` e `Cad_Duimp_Tributo_Parametro` (tipo de tributo; a empresa não entrou na identidade porque pode ser vazia, e a unicidade por empresa fica para o motor).
- **Vigência.** Seis entidades mestres (com `_Versao` e o trio de vigência): as cinco cadastros do B1 acima e a qualificação do B2 ("janela com identificador de versão", como no documento 116).
- **Credencial do Portal.** `Cad_Autoridade_Fiscal_Credencial.Client_Id` passou a **opcional** e `Tipo_Autenticacao` {chave_acesso, certificado} também é opcional: a plataforma da CBS segue com Client Id e segredo (tipo vazio) e o Portal Único autentica por chave ou certificado. É leitura minha; o documento 144 listava só os campos novos.
- **Nomes.** Quatro acertos de nome ou de referência que o dicionário exige: `Cad_Produto` (que não existe) virou `Cad_Produto_Servico`; `Mov_Titulo_Baixa_Titulo` virou `Mov_Titulo_Baixa`; `Mov_Duimp_Versao.Frete_Consolidado_Moeda` virou `ID_Moeda_Frete_Consolidado` (referência sem o prefixo `ID_` é achado da auditoria); `Mov_Duimp_Importacao_Ocorrencia.ID_Registro_Destino` passou a referência genérica.
- **Tipo_Tributo em maiúsculas.** Os 12 códigos (II, IPI, PIS, COFINS, CBS, IBS_ESTADUAL e os demais) ficam como o Portal os envia, e a auditoria passou a aceitá-los como siglas. As duas tabelas de código do Portal (`Cad_Comex_Codigo` e `Cad_Duimp_Fundamento_Cclasstrib`) ficam sem chave estrangeira de propósito, ligadas por texto, como as demais tabelas de código; a auditoria as aceita.
- **B2.** A entidade `Cad_Participante_Qualificacao_Cbs` entra com os **20 campos do documento 116** (Q116-1, "sim"), e o domínio `qualificacao_cbs` entra como valor do domínio aberto. Os 30 tipos (Q116-2, "sim") **ainda não viram carga**: o próprio documento 116 (seção 4) condiciona a carga à conferência do contador com o artigo de cada tipo, e as descrições em português saem nessa conferência. `Participa_Pnct` não foi criado (Q116-6 e Q140-3). As Q116-7 e Q116-8 (sim) estão no texto da entidade; Q116-4 e Q116-5 já tinham entrado na revisão 25.
- **Q143-3 e o enum de `Ambiente`.** O ambiente `treinamento` entra em `Cad_Autoridade_Fiscal_Credencial.Ambiente`; o valor `portal_unico` de `uso_certificado_digital` e a linha "Portal Único Siscomex" de `Cad_Autoridade_Fiscal` são carga.
- **Lista legal.** Os 14 anexos da LC 214 (o XIV está revogado) viram os valores `lc214_anexo_i` a `lc214_anexo_xv` do domínio aberto `tipo_lista_legal` (**nomes meus**) e o Anexo XVII entra como `imposto_seletivo` (já existente). A vigência de partida é **01/01/2027 em todas as linhas, provisória** (o documento 137 não traz a data de cada anexo).

### 3. O que entrou

#### 3.1 Entidades novas (54)

| Grupo (anexo da seção 40 do documento 10) | Entidades | Campos | Decisão |
|---|---:|---:|---|
| Duimp: cabeçalho, versões e situação | 15 | 127 | Documentos 142 e 143 (Q141, Q142-1 a Q142-12, Q143) |
| Duimp: itens, tributos, rateio e catálogo | 16 | 176 | Documentos 142 a 144 |
| Duimp: cadastros e parâmetros | 9 | 84 | Documentos 142 e 143 |
| Duimp: importação do JSON e reimportação | 3 | 35 | Documentos 143 e 144 (Q143-1 a Q143-3) |
| Pagamento Centralizado (PCCE) e ICMS da importação | 6 | 81 | Documentos 142 e 143 (Q142-6 a Q142-9) |
| Leitura pela API do Portal Único | 3 | 32 | Documento 144 (Q143-3) |
| Aluguel recebido (a empresa como locatária) | 1 | 15 | Documento 144 |
| Qualificação do participante perante a CBS | 1 | 20 | Documento 116 (D-N268, Q94-3, Q116-1 a Q116-3, Q116-6 a Q116-8) |

A lista completa, com os campos, está na seção 40 do documento 10 e nos documentos 142, 143 e 144; as contagens por grupo acima somam os campos já com o trio de vigência e a chave da versão.

#### 3.2 Campos novos em entidades existentes (14)

| Entidade | Campos novos | Decisão |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item_Importacao` | `ID_Duimp_Item` | Documento 142, seção 9 |
| `Cad_Autoridade_Fiscal_Credencial` | `Tipo_Autenticacao`, `Perfil_Portal`, `ID_Certificado`, `Data_Expiracao_Chave` | Q143-3 |
| `Cad_Locacao_Obrigacao_Emissao` | `Percentual_Antecipacao`, `ID_Serie_Cotacao_Atualizacao` | Q143-11 |
| `Mov_Locacao_Limite_Pf` | `Receita_Locacao_Fora_Erp`, `Quantidade_Imoveis_Fora_Erp`, `Limite_Receita_Aplicado`, `Percentual_Do_Limite`, `Obrigado_Emitir_Ano_Corrente`, `Data_Ultrapassou_Limite_Antecipado`, `Origem_Calculo` | Q143-11 |

#### 3.3 Domínios e valores de enumeração

- `Cad_Classe_Sistema.Dominio`: **15 domínios abertos** novos, 14 do comércio exterior (`situacao_duimp`, `situacao_analise_retificacao`, `situacao_licenciamento`, `controle_carga`, `canal_analise_risco`, `resultado_tratamento_administrativo`, `situacao_conferencia_aduaneira`, `situacao_conferencia_anuente`, `resultado_analise_risco_rfb`, `resultado_analise_risco_anuente`, `situacao_pcce_icms`, `tipo_evento_pcce_icms`, `tipo_tratamento_icms` e `tipo_despesa_importacao`) e `qualificacao_cbs`. Os valores de partida, lidos nas especificações públicas do Portal em 28/10/2026, estão no anexo do documento 10.
- `Mov_Titulo.Origem_Tipo`: **`duimp_tributo`**, **`duimp_icms`** e **`locacao_pagamento`**.
- `Cad_Autoridade_Fiscal_Credencial.Ambiente`: **`treinamento`**.
- `Cad_Gestao_Contrato_Imovel.Papel_Empresa`: **`locataria`** (aluguel recebido: "o ERP tem que permitir receber e emitir notas de aluguel").
- Em `Mov_Duimp_Importacao`, `Situacao` passa a {importado, importado_com_avisos, rejeitado}; em `Mov_Pcce_Icms_Solicitacao`, `Tipo_Tratamento` substitui `Tratamento_Duimp` e `Situacao` usa os 15 códigos da API; em `Cad_Duimp_Tributo_Parametro`, `Debito_Automatico` e `Forma_Recolhimento_Sem_Debito` substituem `Forma_Recolhimento`. São mudanças do desenho (documentos 143 e 144), feitas dentro das entidades novas.

#### 3.4 Texto de regra alterado (11 campos, 8 entidades)

| Entidade | Campos | Decisão |
|---|---|---|
| `Cad_Classe_Sistema` | `Dominio` (os 15 domínios, e as linhas de carga `portal_unico` e `qualificacao_cbs_do_adquirente` e `_do_fornecedor`) | Documentos 142 a 144 e 116 |
| `Mov_Titulo` | `Origem_Tipo` | Documentos 142 e 144 |
| `Cad_Autoridade_Fiscal_Credencial` | `Ambiente`, `Client_Id` | Q143-3 |
| `Cad_Gestao_Contrato_Imovel` | `Papel_Empresa` | Aluguel recebido |
| `Cad_Locacao_Obrigacao_Emissao` | `Receita_Anual_Minima`, `Quantidade_Imoveis_Minima` (estritamente maior) | Q143-11 |
| `Mov_Locacao_Limite_Pf` | `Receita_Locacao`, `Quantidade_Imoveis_Locados` (total: ERP mais fora do ERP) | Q143-11 |
| `Mov_Ecf_Apuracao_Linha_Valor` | `Origem` (demais atividades do P130, versão da linha, base negativa da CSLL de 2025, aspas tipográficas) | Q134-1 a Q134-6 e Q135-1 a Q135-4 |
| `Cad_Ecf_Linha_Mapeamento` | `ID_Tabela_Linha` (só a receita incentivada é mapeada; as demais atividades sobram sozinhas) | Q134-1 e Q134-2 |

### 4. O que ficou de fora

| Item | Por que ficou | Onde está |
|---|---|---|
| **Q144-1 a Q144-12** | Sem resposta (despesas da nota por valor, locação de pessoa física, aluguel recebido; quatro vão ao contador) | Documento 38, seções 1.5c e 2.3 |
| **Q93-6, Q94-4 (confirmação), Q93-3b, Q93-7, Q93-8, Q118-x, Q122-1** | Sem resposta ou sem campos vistos | Documento 38 |
| **Q127-2 a Q127-5, Q128-3 a Q128-7, Q130-x, Q132-5** | Sem resposta | Documento 38 |
| **Q138, Q139, Q140-1 a Q140-7** | Sem resposta (conferência da LC 227 e medicamentos do art. 146, documentos 138 a 140) | Documento 38 |
| **Ajustes do art. 26 no B2** (Q138-5) | Pergunta aberta (condições do FII/Fiagro e do FIDC, opção irretratável, tipo de fundo contribuinte); a entidade entrou como o documento 116 a desenhou | Documento 38, seção 1.4c |
| **Anexo XVI da LC 214** (limite inferior da alíquota própria, 49 anos) | Não há entidade no dicionário; entra com o B0a (D-N295). O CSV acompanha a carga só para conferência | `Pendencias_Carga.csv` |
| **Carga dos 30 tipos de `qualificacao_cbs`** (aprovados na Q116-2) | O documento 116 a condiciona à conferência do contador com o artigo de cada tipo; as descrições em português saem nessa conferência | Documento 116, seção 4 |

### 5. Pontos de atenção

- **`Mov_Locacao_Pagamento` fica na onda 5 do DDL**, e não na 3 (a do módulo), porque exige `Cad_Gestao_Contrato`, da onda 5. É a única entidade nova que mudou de onda. As chaves estrangeiras opcionais que esperam a onda de destino passam de 63 para 66.
- **Onda 3 pesa agora 468 entidades** (era 415) e 1.343 chaves estrangeiras; o arquivo `onda_3_Contabil_Fiscal.sql` cresce em proporção.
- **Valores da Duimp com 7 casas.** O gerador passou a ler `número (p,s)` e grava `numeric(16,7)` nos valores em reais e `numeric(13,7)` no valor unitário na moeda negociada; os percentuais saem como `numeric(15,8)` pela regra geral das taxas e percentuais.
- **Débito automático.** Partida: ligado nos 9 tipos que o Portal aceita no registro e desligado em CBS e IBS (o Portal não debita esses dois na versão 75.2.0). Com o débito desligado, quem paga é o despachante (título a pagar ao despachante, um por tributo) ou a empresa (guia).
- **Chamadas ao Portal.** O registro de cada chamada (`Mov_Portal_Chamada`) e o limite por hora (`Cad_Portal_Sincronizacao.Maximo_Chamadas_Por_Hora`) existem para o ERP respeitar o bloqueio da API (PUCX-ER1001: a 1ª ocorrência bloqueia até o fim da hora; a 2ª, mais 6 horas; da 3ª em diante, 24 horas). A regra em si é do motor, não do dicionário.
- **Segredos.** Nenhuma credencial, chave de acesso ou certificado é gravado no dicionário ou nas cargas; o segredo continua só no cofre (`Referencia_Cofre_Segredo`).
- **Domínios do Portal são de partida.** Os valores foram lidos das especificações públicas; as tabelas Comex só trazem valores pela API autenticada, então `Cad_Comex_Codigo` só tem como carga de partida o Incoterm (13 códigos) e os códigos de tributo (11), provisórios; as demais esperam a Q143-10.
- **Documento 31, seção 2.2.** O quadro das entidades criadas em onda posterior à do módulo não trazia `Mov_Remessa_Bancaria_Item_Exterior` (que a revisão 25 já tinha posto na onda 3); incluí a linha dela e a de `Mov_Locacao_Pagamento`, e o texto passou de 46 para 48 entidades.
- **A carga da ECF** passa de 4.486 para 4.488 linhas (P200 26 e P400 21 em duas versões cada; só essas duas linhas mudaram em relação à carga 25). As 4 colisões da X480 continuam sem `Codigo_Referencia` (8 linhas) e vão para `Pendencias_Carga.csv`.
- **A carga da lista legal** (708 linhas) é **provisória**: 29 linhas "conferir exceto", 11 NBS em nível curto e 9 capítulos têm marca para o contador; a vigência de partida é 01/01/2027; os nomes dos tipos de lista são meus.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 54 entidades (570 campos), 14 campos novos em 5 entidades existentes e o texto de 11 campos em 8 entidades; nenhum campo foi removido e nenhuma entidade mudou de módulo. Conferi que **todos os 540 campos** das especificações dos documentos 142, 143 e 144 (e das mudanças da seção 6 deles) estão no modelo, salvo o trio de vigência, que o motor acrescenta, e a renomeação de `Frete_Consolidado_Moeda`.
- **Auditoria:** a primeira passada achou 52 pontos: 48 valores de enumeração fora de `snake_case` (os 12 códigos de tributo em 4 campos), 1 campo `ID_` que não era referência (`ID_Registro_Destino`), 1 referência sem o prefixo `ID_` (`Frete_Consolidado_Moeda`) e 2 entidades isoladas (as duas tabelas de código do Portal). Corrigi os dois campos e aceitei de propósito os códigos em maiúsculas e as duas tabelas de código, como as demais exceções de 04/10/2026. Fechou com 0 achados.
- **DDL:** gerado nos dois dialetos (1.178 tabelas, 3.024 chaves estrangeiras, 3.099 índices e 8.762 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro; conferi no banco que `mov_duimp_item_valor.valor_frete_reais` é `numeric(16,7)` e `mov_duimp_tributo_total.valor_a_recolher` é `numeric(16,7)`, e que as contagens de tabelas, chaves e comentários batem com o gerador.
- **T-SQL:** 16.064 comandos lidos por analisador de sintaxe (sqlglot), sem erro de leitura; o aumento de 871 comandos é exatamente 60 tabelas, 114 chaves estrangeiras, 114 índices e 583 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos, com 89 diagramas (eram 85) e 1.549 chaves entre módulos.
- **Limites:** nada foi validado pelo contador; o que depende dele está nos documentos 142 a 144 e 116 (tributação da importação e do aluguel recebido, a locação de pessoa física, os 30 tipos de qualificação) e na seção 4 acima.

## Revisão 28: documento 154

*Origem: documento 154 (`154-Consolidacao-Revisao-28`), título original: Consolidação da Revisão 28 — Documento 154.*

*Relatório do que entrou no dicionário com o seu “consolidar” de 29/10/2026, do que ficou de fora e de como conferi. A revisão 28 aplica **tudo o que você aprovou** (o escopo que você escolheu): as respostas do **documento 152** (mapa da atividade de presunção,* `Mes_Competencia` *do Y681, critério de reconhecimento, natureza cambial do royalty e as regras de texto das Q127-4, Q128-4, Q128-6, Q128-7 e Q139-3) e o **adiantamento de clientes do documento 153** (IBS e CBS no recebimento). Entram **4 entidades novas (45 campos), 4 campos novos em 4 entidades existentes, 2 valores de enumeração novos e o texto de 6 campos em 6 entidades**. O dicionário passa de 991 entidades e 10.795 campos para **995 entidades e 10.844 campos**.*

Mlegate · Alberto Beyeler · Outubro de 2026

### 1. Resumo

|                                                            | Revisão 27                    | Revisão 28                    | Diferença                                                                                                              |
|------------------------------------------------------------|-------------------------------|-------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Entidades                                                  | 991                           | 995                           | **+4**                                                                                                                 |
| Campos                                                     | 10.795                        | 10.844                        | **+49**                                                                                                                |
| Campos de referência (FK)                                  | 2.849                         | 2.861                         | **+12** (10 nas entidades novas e 2 nas existentes: `ID_Atividade_Presuncao` e `ID_Natureza_Operacao_Cambial_Royalty`) |
| Referências genéricas                                      | 53                            | 54                            | **+1** (`Mov_Credito_Destino_Item.ID_Item_Destino`)                                                                    |
| Valores de `Cad_Classe_Sistema.Dominio`                    | 292                           | 292                           | 0                                                                                                                      |
| Entidades mestres (identidade e versão)                    | 195                           | 196                           | **+1** (`Cad_Adiantamento_Regra_Tributacao`)                                                                           |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.186 / 3.044 / 3.119 / 8.838 | 1.191 / 3.057 / 3.133 / 8.883 | +5 / +13 / +14 / +45                                                                                                   |
| Comandos T-SQL lidos pelo analisador (sqlglot)             | 16.188                        | 16.265                        | +77 (5 + 13 + 14 + 45, exatamente)                                                                                     |
| Carga de partida (provisória)                              | 0                             | 6 + 2 + 1 linhas              | Pacote `Carga28-Adiantamento`                                                                                          |

Dos 49 campos novos, 45 estão nas quatro entidades novas (13 + 13 + 11 + 8) e 4 em entidades que já existiam. Aritmética conferida: 991 + 4 = 995 entidades, 10.795 + 49 = 10.844 campos e 2.849 + 12 = 2.861 campos de referência. As 196 entidades mestres são as 195 de antes mais `Cad_Adiantamento_Regra_Tributacao`.

**Uma diferença de contagem que você precisa saber.** Os documentos 127 e 152 diziam que `Cad_Atividade_Presuncao_Mapa` tinha **12 campos**. A tabela do documento 127 sempre teve **13 linhas** (identificador, empresa, os três prefixos, prioridade, atividade, segregação, observação, situação e os três campos de vigência), e foi essa tabela que apliquei. Por isso o total é **10.844** e não 10.843 (que era a conta do documento 153: 995 entidades e 10.843 campos).

Auditoria: **0 achados em aberto** na primeira passada. **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.191 tabelas, 3.057 chaves estrangeiras e 8.883 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 76), CRM & Vendas (19), Contas a Pagar/Receber (24) e Contabilidade & Fiscal (46). **As quatro entidades novas estão na Contabilidade & Fiscal** (anexo da seção 42 do documento 10), todas na onda 3 do DDL.

### 2. Como li o “consolidar”

Você respondeu “Tudo o que você aprovou (Recomendado)”. Entra o que está aprovado e **sem pergunta aberta sobre o campo**; o que ainda espera resposta fica de fora, só como proposta. As perguntas ao contador (Q153-C1 a Q153-C6, entre outras) seguem abertas, então o que depende delas **entra com a minha leitura provisória**, a que o documento 153 já indicava. Se alguma estiver errada, diga e eu corrijo na revisão 29.

- **Módulo.** As quatro entidades ficam na **Contabilidade & Fiscal**, como as do TEF da SAF na revisão 27, mesmo as duas que falam de `Mov_Credito` (que mora em Contas a Pagar/Receber). Motivo: o imposto do adiantamento nasce em `Mov_Apuracao_Tributo_Item`, que é fiscal, e a regra de tributação é parâmetro fiscal. Todas ficam na onda 3: as referências delas estão nas ondas 0, 1 e 3.
- **Mestres.** Só `Cad_Adiantamento_Regra_Tributacao` é mestre (`_Versao` e o trio de vigência). `Cad_Atividade_Presuncao_Mapa` tem vigência, mas no padrão de `Cad_Natureza_Operacao_Sugestao` (linha com início, fim e motivo, sem tabela de versão), como o documento 127 desenhou.
- **Carga da regra do adiantamento.** As 6 linhas saem com `Origem_Valor` = `resposta_do_gestor` e `Situacao_Dado` provisório. **Vigência de partida (leitura minha):** 01/01/2027 em CBS e IBS (início do regime) e 01/01/2026 em PIS, Cofins, IRPJ e CSLL (o regime de caixa já existe). Em CBS e IBS a `Base_Calculo` sai `a_definir`, então o imposto do adiantamento fica **pendente** até o contador definir (Q153-C1). Não há linha de competência nem de Simples Nacional, de propósito (Q153-C4).
- `Mes_Competencia`**.** Vai para a identidade da linha do Y681 e fica vazio nas demais linhas. O DDL só gera chave única nas entidades mestres; em `Mov_Ecf_Apuracao_Linha_Valor` (que não é mestre) a identidade fica documentada na descrição, como nas outras entidades que não são mestres.
- **Confirmação da mudança de critério (Q127-4).** Até você responder a Q152-2, a confirmação do usuário fica no histórico geral de auditoria, sem entidade própria.
- **Permissão (Q144-4).** “Decidir conflito de reimportação” é só linha de carga em `Cad_Permissao`, por perfil que você indicar; deixei um modelo no pacote de carga.
- **Q139-3 e Q139-4.** Só texto de regra, no campo `Formula` de `Cad_Ecf_Tabela_Dinamica_Linha`: o motor lê `"20.99"` onde a carga traz `"20:99"` e avisa; uma versão por anocalendário. A carga das fórmulas de 2024 continua esperando a Q152-4.

### 3. O que entrou

#### 3.1 Entidades novas (4)

| Entidade                            | Vigência         | Campos | Decisão                                                   |
|-------------------------------------|------------------|--------|-----------------------------------------------------------|
| `Cad_Atividade_Presuncao_Mapa`      | sim (sem versão) | 13     | Documento 127, seção 5.3 (Q127-3); documento 152 (D-N432) |
| `Cad_Adiantamento_Regra_Tributacao` | sim (mestre)     | 13     | Documento 153, seção 4.2 (Q153-2; D-N436 e D-N438)        |
| `Mov_Credito_Destino_Item`          | não              | 11     | Documento 153, seção 4.1 (Q153-1, Q153-4)                 |
| `Mov_Credito_Aplicacao_Tributo`     | não              | 8      | Documento 153, seção 4.3 (Q153-3)                         |

Soma: 13 + 13 + 11 + 8 = **45 campos**. A lista completa, com os campos e as regras, está no anexo da seção 42 do documento 10 e nos documentos 127 e 153.

#### 3.2 Campos novos em entidades existentes (4)

| Entidade                       | Campo novo                             | Decisão                                  |
|--------------------------------|----------------------------------------|------------------------------------------|
| `Mov_Ecf_Apuracao_Linha_Valor` | `Mes_Competencia`                      | Documento 128, seção 6.5 (Q128-3)        |
| `Mov_Apuracao_Irpj_Csll`       | `Criterio_Reconhecimento_Aplicado`     | Documento 127, seção 4.1 (Q127-2)        |
| `Mov_Nota_Fiscal_Saida_Item`   | `ID_Atividade_Presuncao`               | Documento 127, seção 5.3 (Q127-3)        |
| `Mov_Pedido_Venda_Item`        | `ID_Natureza_Operacao_Cambial_Royalty` | Documento 127, seção 6 (Q127-5, opção A) |

#### 3.3 Valores de enumeração novos

- `Mov_Apuracao_Tributo_Item.Origem_Tipo`: `adiantamento_cliente` (IBS e CBS do recebimento do adiantamento; `ID_Item_Origem` aponta `Mov_Credito_Destino_Item`).
- `Cad_Motor_Regra_Resultado.Tipo_Resultado`: `id_natureza_operacao_cambial` (Q127-5).

#### 3.4 Texto de regra alterado

| Onde                                                                                                                    | O que mudou                                                                                                                                                                    | Decisão                          |
|-------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| `Mov_Ecf_Apuracao_Linha_Valor.Mes_Competencia`                                                                          | Y681 zerado aceito e gerado sem aviso; o ERP só avisa quando o importado diverge                                                                                               | Q128-4                           |
| `Mov_Apuracao_Irpj_Csll.Criterio_Reconhecimento_Aplicado` e `Cad_Empresa_Perfil_Fiscal.Criterio_Reconhecimento_Receita` | Na mudança de critério o ERP indica o que ajustar e o usuário confirma; nunca altera a receita por caixa sozinho                                                               | Q127-4                           |
| `Mov_Credito_Aplicacao.Data_Aplicacao`                                                                                  | IBS e CBS no recebimento com o local da operação; PIS e Cofins na emissão da nota; qual nota conta (a de entrega, se for de venda, ou a de faturamento; simples remessa nunca) | Q128-6, Q128-7 (D-N435 a D-N437) |
| `Mov_Titulo.ID_Natureza_Operacao_Cambial`                                                                               | No título `royalty_venda` a natureza vem herdada do item do pedido                                                                                                             | Q127-5                           |
| `Cad_Ecf_Tabela_Dinamica_Linha.Formula`                                                                                 | N670 21 lida como `"20.99"` com aviso; uma versão por anocalendário                                                                                                            | Q139-3, Q139-4                   |
| `Cad_Motor_Regra_Resultado.Tipo_Resultado`                                                                              | Descrição do valor novo                                                                                                                                                        | Q127-5                           |

#### 3.5 Cargas (pacote `Carga28-Adiantamento`)

| Carga                                          | Conteúdo                                                                                                                                          |
|------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Adiantamento_Regra_Tributacao` (6 linhas) | CBS e IBS: qualquer regime, recebimento, base `a_definir`. PIS e Cofins: caixa, emissão da nota. IRPJ e CSLL: caixa, aplicação. Todas provisórias |
| `Cad_Atividade_Presuncao_Mapa`                 | **Vazia.** As 17 linhas da sua planilha só entram depois do código NBS                                                                            |
| Catálogo de eventos contábeis (2 linhas)       | Tributo no recebimento e baixa na aplicação, **sem conta** (Q153-C3); o lote sai pendente com aviso                                               |
| `Cad_Permissao` (modelo)                       | “Decidir conflito de reimportação”; você indica o perfil                                                                                          |

### 4. O que ficou de fora

| Item                                                          | Por que ficou                                                                          | Onde está                |
|---------------------------------------------------------------|----------------------------------------------------------------------------------------|--------------------------|
| `Presumido_Somente_Por_Refis` (Q152-1)                        | Você ainda não aprovou o campo                                                         | Documento 38, seção 1.3a |
| `Mov_Apuracao_Ajuste_Criterio` (Q152-2, 11 campos)            | Você ainda não aprovou a entidade; até lá a confirmação fica no histórico de auditoria | Documento 38, seção 1.3a |
| **Fórmulas de 2024** (Q152-4, 3 linhas de carga)              | Esperam a sua resposta                                                                 | Documento 38, seção 1.3a |
| `devolucao_adiantamento` em `Mov_Titulo.Origem_Tipo` (Q153-6) | Você ainda não confirmou o título automático da devolução                              | Documento 38, seção 1.3b |
| **Indicador de atividade rural** (Q93-6)                      | O desenho do campo ainda não foi escrito                                               | Documento 38, seção 0    |
| **B0b-1** (LC 225/2026)                                       | Espera a Q140-1                                                                        | Documento 38, seção 1.5b |
| **Bares e restaurantes (B5)**                                 | É o próximo desenho, que você aprovou; ainda não foi escrito                           | Documento 150, reservado |
| **Perguntas ao contador** Q153-C1 a Q153-C6                   | Sem resposta; o desenho entrou com a leitura provisória de cada uma                    | Documento 38, seção 2.2  |
| **Q135-6 (arquivo 09 da consulta à Receita)**                 | Nada no dicionário; o envio é seu                                                      | Documento 98, seção 3.9  |

### 5. Pontos de atenção

- **Onda 3 pesa agora 477 entidades** (eram 473), 5.635 campos e 1.369 chaves estrangeiras. A onda 4 ganhou 2 campos e 2 chaves (`ID_Atividade_Presuncao` e a natureza do royalty). As chaves estrangeiras opcionais que esperam a onda de destino continuam em 66.
- **Sem base, sem imposto.** Enquanto a `Base_Calculo` do IBS e da CBS estiver `a_definir`, nenhum imposto de adiantamento é calculado: a linha nasce `pendente_decisao` e o mês não confirma. O recebimento do dinheiro nunca é bloqueado.
- **Sem local, o ERP sugere.** Sem local ou item, o recebimento é registrado e o ERP sugere o endereço do cliente; o usuário confirma.
- **TEF da SAF.** Para a empresa sujeita ao TEF, o IBS e a CBS do adiantamento entram na apuração do TEF, e este desenho só fornece o item e o local (leitura minha; Q153-C6).
- **Devolução.** O estorno do imposto na devolução (na competência do estorno) está descrito no documento 153, mas o título automático da devolução só entra se você confirmar a Q153-6.
- **Documentos 152 e 153.** Seguem só em Word (o Projeto está cheio); o documento 154 também. O que entrou no dicionário está nos documentos 01, 05, 08 e 10.
- **Numeração.** O número 150 continua reservado ao desenho do B5.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 4 entidades (45 campos) e 4 campos novos em 4 entidades existentes; o tipo ou o texto de 6 campos em 6 entidades mudou (dois valores de enumeração e quatro descrições); **nenhum campo foi removido** e nenhuma entidade mudou de módulo. Conferi as contagens por entidade (13, 13, 11 e 8 campos) contra as tabelas dos documentos 127 e 153 e a soma de 45.
- **Auditoria:** fechou com **0 achados em aberto** já na primeira passada.
- **DDL:** gerado nos dois dialetos (1.191 tabelas, 3.057 chaves estrangeiras, 3.133 índices e 8.883 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro, e as contagens do banco batem com as do gerador.
- **T-SQL:** 16.265 comandos lidos por analisador de sintaxe (sqlglot), sem erro; o aumento de 77 comandos é exatamente 5 tabelas, 13 chaves estrangeiras, 14 índices e 45 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos.
- **Limites:** nada foi validado pelo contador. As leituras de norma do adiantamento (art. 10, § 4º, da LC 214, base do recebimento, abatimento, mês do abatimento, distrato) são minhas e estão nas perguntas Q153-C1 a Q153-C6 do documento 38. A vigência de partida da carga (01/01/2027 em IBS e CBS, 01/01/2026 nos federais) também é leitura minha.

## Revisão 29: documento 166

*Origem: documento 166 (`166-Consolidacao-Revisao-29`), título original: Consolidação da Revisão 29 — Documento 166.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 03/11/2026, do que ficou de fora e de como conferi. A revisão 29 aplica **só o que você aprovou** (o escopo que você escolheu) e, porque você respondeu "Sim para todas" às Q165-1 a Q165-12 no meio do trabalho, também o **documento 165**. Entram **25 entidades novas (295 campos), 23 campos novos em 9 entidades existentes, 11 domínios novos e valores novos em outros campos de enumeração**. O dicionário passa de 995 entidades e 10.844 campos para **1.020 entidades e 11.162 campos**.*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 28 | Revisão 29 | Diferença |
|---|---|---|---|
| Entidades | 995 | 1.020 | **+25** |
| Campos | 10.844 | 11.162 | **+318** (295 nas entidades novas e 23 em nove existentes) |
| Campos de referência (FK) | 2.861 | 2.928 | **+67** |
| Referências genéricas | 54 | 55 | **+1** (`Cad_Obrigacao_Parametro_Valor.ID_Registro_Referencia`) |
| Valores de `Cad_Classe_Sistema.Dominio` | 292 | 303 | **+11** |
| Entidades mestres (identidade e versão) | 196 | 198 | **+2** (o catálogo e os valores dos parâmetros por obrigação) |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.191 / 3.057 / 3.133 / 8.883 | 1.218 / 3.126 / 3.204 / 9.162 | +27 / +69 / +71 / +279 |
| Chaves estrangeiras que esperam a onda de destino | 66 | 69 | +3 |
| Comandos T-SQL lidos pelo analisador (sqlglot) | 16.265 | 16.711 | +446 (27 + 69 + 71 + 279, exatamente) |
| Carga de partida (provisória) | 6 + 2 + 1 linhas | pacote `Carga29` | ver seção 3.5 |

Aritmética conferida: 995 + 25 = 1.020 entidades; 10.844 + 318 = 11.162 campos (295 + 23); 2.861 + 67 = 2.928 campos de referência; 196 + 2 = 198 mestres, que viram 1.020 + 198 = 1.218 tabelas físicas.

Auditoria: **0 achados em aberto** depois de uma correção (a primeira passada achou 1 ponto; seção 6). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.218 tabelas, 3.126 chaves estrangeiras e 9.162 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 77), Compras (25), CRM & Vendas (20), Contas a Pagar/Receber (25) e Contabilidade & Fiscal (47). **As 25 entidades novas estão na Contabilidade & Fiscal** (anexo da seção 43 do documento 10).

### 2. Como li o "consolidar"

Você escolheu "Só o que você aprovou". Entra o que está aprovado e **sem pergunta aberta sobre o campo**. O que ainda espera resposta fica de fora, só como proposta. As perguntas ao contador seguem abertas, então o que depende delas **entra com a minha leitura provisória**, a que o documento de origem já indicava. Se alguma estiver errada, diga e eu corrijo na revisão 30.

1. **Escopo.** Entram os documentos 155 (catálogo de parâmetros), 152 (Q152-2 e Q152-4), 153 (Q153-6 a Q153-15), 140 (B0b-1, Q140-1 a Q140-4), 138 (medicamentos, Q138-8 a Q138-10), 162, 163 e, pela sua resposta no meio do trabalho, o 165. **O documento 165 entrou depois do anúncio inicial do escopo**; eu avisei você na hora.
2. **Módulo e onda.** As 25 entidades ficam na **Contabilidade & Fiscal**. Dez delas ficam na **onda 3** do DDL; as **15 de NFGas e NF3e ficam na onda 4**, porque cada uma depende da nota de entrada (que é da onda 4) por chave estrangeira obrigatória.
3. **Mestres.** Só `Cad_Obrigacao_Parametro_Definicao` e `Cad_Obrigacao_Parametro_Valor` são mestres (`_Versao` e o trio de vigência). As outras têm vigência no padrão de linha com início, fim e motivo, ou não têm vigência.
4. **Opção B da Q155-2.** Os 11 campos de obrigação do perfil fiscal **ficam onde estão** e aparecem na tela do catálogo; a migração é obrigação por obrigação, depois. `Incidencia_Pis_Cofins`, `Forma_Apuracao_Irpj`, `ID_Segmento_Csll` e `Sujeita_Tef_Saf` ficam no perfil. Se você quis a opção A (migrar tudo agora), diga.
5. **`Data_Valor`.** O campo de data do valor do parâmetro se chama `Data_Valor` e não `Valor_Data` como no documento 155: a regra H2 da auditoria só aceita o prefixo `Valor_` em número, referência, texto e enumeração.
6. **Classificação do item de NFGas e NF3e.** O documento 165 apontava para uma entidade que não existe (`Cad_Classificacao_Item_Utilidade`). Entra como **referência a `Cad_Classe_Sistema`**, nos domínios `classificacao_item_nfgas` e `classificacao_item_nf3e`, **sem valores**, porque as tabelas de classificação (`cClass`) não chegaram.
7. **`Mov_Credito_Ajuste_Documento` com 13 campos**: os 12 do documento 153 mais `ID_Dfe_Evento` (Q153-11).
8. **Devolução.** `devolucao_nota_cancelada` e `devolucao_adiantamento` entram juntos em `Mov_Titulo.Origem_Tipo`, porque você confirmou os dois casos (Q153-7 e Q153-8). O rascunho da nota de débito 06 liga por parâmetro (Q153-14), que **substitui** a leitura da Q153-10 (só depois do contador).
9. **Vigências de partida (leitura minha).** `presumido_somente_por_refis`: 01/01/2026. `gera_rascunho_nota_debito_antecipacao` e a nova versão do adiantamento (CBS e IBS, base `valor_recebido_sem_tributo`): 01/01/2027, como a versão anterior. Bônus da CSLL (art. 41 da LC 225): **09/04/2026**, início dos arts. 40 a 47 pela minha conta.
10. **Motivos de substituição** da NFGas (01 a 06) e da NF3e (01 a 05) entram como domínios por modelo, com os **textos como placeholder** até chegar o MOC ou o texto da NT.
11. **Q152-4.** As três linhas da ECF "até 31/12/2025" (N620 18, N620 19 e N630A 18) passam a começar em 01/01/2025. **As três fórmulas de 2024 não foram carregadas**: o texto delas está na planilha do leiaute 11, que não está mais no meu ambiente (seção 4).

### 3. O que entrou

#### 3.1 Entidades novas (25)

| Entidade | Vigência | Campos | Onda | Decisão |
|---|---|---|---|---|
| `Cad_Obrigacao_Parametro_Definicao` | sim (mestre) | 20 | 3 | Documento 155; Q155-1 a Q155-5 (D-N441) |
| `Cad_Obrigacao_Parametro_Valor` | sim (mestre) | 18 | 3 | Documento 155; Q155-1 a Q155-5 |
| `Mov_Apuracao_Ajuste_Criterio` | não | 11 | 3 | Documento 152, seção 6 (Q152-2) |
| `Mov_Credito_Ajuste_Documento` | não | 13 | 3 | Documento 153 (Q153-8, Q153-9 e Q153-11; D-N443 a D-N445) |
| `Cad_Empresa_Programa_Conformidade` | sim | 18 | 3 | Documento 140, seção 5 (Q140-1; D-N447) |
| `Mov_Selo_Conformidade` | não | 11 | 3 | Documento 140, seção 5 |
| `Mov_Condicao_Devedor_Contumaz` | não | 17 | 3 | Documento 140, seção 5 (Q140-2: só registra) |
| `Cad_Parametro_Bonus_Adimplencia` | sim | 16 | 3 | Documento 140, seção 5 (Q140-3 e Q140-4) |
| `Mov_Bonus_Adimplencia_Csll` | não | 18 | 3 | Documento 140, seção 5 |
| `Mov_Dfe_Evento_Simples_Item` | não | 11 | 3 | Documento 163 (Q163-3; provisória até o schema do evento 412140) |
| `Mov_Nfgas_Entrada` | não | 8 | 4 | Documento 165 (Q165-1 e Q165-2) |
| `Mov_Nfgas_Entrada_Item` | não | 14 | 4 | Documento 165 |
| `Mov_Nfgas_Entrada_Item_Tarifa` | não | 8 | 4 | Documento 165 (Q165-4) |
| `Mov_Nfgas_Entrada_Medidor` | não | 12 | 4 | Documento 165 |
| `Mov_Nfgas_Entrada_Item_Medicao` | não | 7 | 4 | Documento 165 |
| `Mov_Nfgas_Entrada_Volume_Contratado` | não | 5 | 4 | Documento 165 |
| `Mov_Nf3e_Entrada` | não | 9 | 4 | Documento 165 |
| `Mov_Nf3e_Entrada_Item` | não | 13 | 4 | Documento 165 |
| `Mov_Nf3e_Entrada_Item_Tarifa` | não | 13 | 4 | Documento 165 (Q165-4) |
| `Mov_Nf3e_Entrada_Item_Bandeira` | não | 8 | 4 | Documento 165 (Q165-4) |
| `Mov_Nf3e_Entrada_Grandeza_Contratada` | não | 6 | 4 | Documento 165 |
| `Mov_Nf3e_Entrada_Medidor` | não | 6 | 4 | Documento 165 |
| `Mov_Nf3e_Entrada_Item_Medicao` | não | 15 | 4 | Documento 165 |
| `Mov_Nf3e_Entrada_Scee_Geradora` | não | 9 | 4 | Documento 165 (Q165-5) |
| `Mov_Nf3e_Entrada_Scee_Saldo` | não | 9 | 4 | Documento 165 (Q165-5) |

Soma: as 10 da onda 3 têm 20 + 18 + 11 + 13 + 18 + 11 + 17 + 16 + 18 + 11 = **153 campos**; NFGas, 8 + 14 + 8 + 12 + 7 + 5 = **54**; NF3e, 9 + 13 + 13 + 8 + 6 + 6 + 15 + 9 + 9 = **88**; total **295**.

#### 3.2 Campos novos em entidades existentes (23, em 9 entidades)

| Entidade | Campos novos | Decisão |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Atividade_Simples` (1) | Q163-2 |
| `Mov_Credito_Destino_Item` | `ID_Nota_Debito_Antecipacao` (1) | Q153-10 |
| `Mov_Cbs_Pedido_Ressarcimento` | `ID_Selo_Conformidade` (1) | Q140-1 |
| `Cad_Lista_Legal_Item` | `Codigo_Registro_Anvisa`, `ID_Indicacao_Registro`, `Condicao_Comprador` (3) | Q138-8 a Q138-10 |
| `Cad_Ponto_Servico_Utilidade` | tipo de acesso, subclasse, modalidade tarifária, nome da unidade, detalhe da classe e contrato (6) | Q165-3 |
| `Mov_Nota_Fiscal_Entrada_Item` | `Chave_Dfe_Pagamento_Antecipado`, `Numero_Item_Pagamento_Antecipado` (2) | Q165-7 |
| `Mov_Nfag_Entrada` | `Tipo_Pagamento_Antecipado` (1) | Q165-8 |
| `Mov_Nfag_Entrada_Item` | `Valor_Total_Documento_Agregado`, `Chave_Nota_Anterior`, `Numero_Item_Anterior` (3) | Q165-8 |
| `Mov_Nota_Fiscal_Entrada_Referenciada` | `Modelo_Papel`, `Cnpj_Emitente_Papel`, `Serie_Papel`, `Numero_Papel`, `Competencia_Apuracao_Papel` (5) | Q165-9 |

Total: 1 + 1 + 1 + 3 + 6 + 2 + 1 + 3 + 5 = **23**.

#### 3.3 Valores de enumeração novos

- **`Cad_Classe_Sistema.Dominio` (+11):** `programa_conformidade`, `classificacao_programa_conformidade`, `motivo_exclusao_programa`, `motivo_cancelamento_selo`, `tipo_documento_ajuste_ibs_cbs`, `indicacao_registro_medicamento`, `meio_pagamento_vinculo_dfe`, `classificacao_item_nfgas`, `classificacao_item_nf3e`, `motivo_substituicao_nfgas` e `motivo_substituicao_nf3e`.
- `Mov_Dfe_Evento.ID_Tipo_Evento`: `412140`, `110001` e `desfazimento_alienacao_abi`.
- `Mov_Titulo.Origem_Tipo`: `devolucao_nota_cancelada` e `devolucao_adiantamento`.
- `Status` de `Mov_Aquisicao_Imovel` e de `Mov_Operacao_Imobiliaria`: `desfeita`.
- `Mov_Nota_Fiscal_Entrada_Referenciada.Tipo_Referencia`: `faturamento_agregado` e `separada_judicialmente`.
- `Mov_Nfag_Entrada.ID_Tipo_Faturamento`: 4 e 5.

#### 3.4 Texto de regra alterado (11 campos em 8 entidades)

`Mov_Apuracao_Irpj_Csll.Criterio_Reconhecimento_Aplicado` (agora aponta o ajuste de critério, Q152-2); `Mov_Credito_Aplicacao_Tributo.Competencia_Abatimento` (competência do débito da nota: data prevista de entrega, depois a de saída, depois a de emissão; Q153-15); `Cad_Adiantamento_Regra_Tributacao.Base_Calculo` (valor recebido sem o tributo); `Cad_CFOP` (`Indicador_Exclusivo_Ibs_Cbs`, título e descrição; Q162); `Mov_Dfe_Vinculo_Pagamento.ID_Meio_Pagamento` (domínio `meio_pagamento_vinculo_dfe`; aviso, sem bloqueio; Q162); `Mov_Parcelamento_Tributario.ID_Origem_Parcelamento` (`confia_art_25` e `sintonia_art_32`); `Cad_Lista_Legal_Item` (tipo de lista `medicamento_art146` e regra "um entre NCM, NBS e registro"; Q138); `Mov_Nota_Fiscal_Entrada_Referenciada.ID_Motivo_Substituicao` (domínios por modelo). Mais o texto do anexo da seção 43 do documento 10 (lista legal e chave de negócio).

#### 3.5 Cargas (pacote `Carga29`)

| Carga | Conteúdo |
|---|---|
| `Cad_Obrigacao_Parametro_Definicao` (2 linhas) | `presumido_somente_por_refis` (ECF, booleano, por empresa, sem valor padrão) e `gera_rascunho_nota_debito_antecipacao` (apuração do IBS e da CBS) |
| `Cad_Obrigacao_Parametro_Valor` (modelo, 1 linha) | O rascunho da nota 06 **ligado**, para cada empresa que você indicar (Q153-14). `presumido_somente_por_refis` fica **sem valor** de propósito: vazio é "ninguém respondeu" |
| `Cad_Adiantamento_Regra_Tributacao` (2 versões novas) | CBS e IBS com `Base_Calculo` = `valor_recebido_sem_tributo` (Q153-13); provisórias |
| `Cad_Parametro_Bonus_Adimplencia` (1 linha) | Art. 41 da LC 225: 1% inicial, 12 meses, +1% a cada 12 meses, teto 3%, limites anuais de R$ 250.000, R$ 500.000 e R$ 1.000.000, **não vale para o Simples**; provisória |
| `Cad_Classe_Sistema` (50 valores) | Os valores dos domínios novos e os valores novos dos existentes; provisórios. **Sem valores**: `classificacao_programa_conformidade`, `classificacao_item_nfgas` e `classificacao_item_nf3e` (faltam o ato da RFB e as tabelas de classificação); placeholders nos motivos de substituição |
| `Cad_Permissao` (modelo) | "Parametrizar obrigação" (contador) e a da carga manual da lista de medicamentos do art. 146, com nome a definir |
| ECF: 3 linhas a alterar | N620 18, N620 19 e N630A 18 passam a começar em 01/01/2025 (Q152-4); **as fórmulas de 2024 estão pendentes** (`PENDENTE_Formulas_2024.csv`) |

### 4. O que ficou de fora

| Item | Por que ficou | Onde está |
|---|---|---|
| **Documento 164 (BP-e)**, Q164-1 a Q164-12 | Sem resposta sua | Documento 38, seção 1.11 |
| **Q161-1 e Q161-2** (`Cad_Cclasstrib`) | Sem resposta sua | Documento 38, seção 1.8 |
| **Indicador de atividade rural (Q93-6)** | O desenho como linha do catálogo (regra da Q152-1) ainda não foi escrito | Documento 38, seção 0 |
| **Fórmulas de 2024 da ECF (Q152-4, carga)** | A planilha do leiaute 11 não está mais no meu ambiente; **reenvie** | Documento 38, seção 0 e 3.2 |
| **Desenhos B5, arts. 5º, 57 e 12 (156), B0a, B3 e os 43 artigos da LC 227** | Ainda não escritos; faltam a LC 227 em PDF e o texto do Decreto 12.955 | Documento 38, seção 1.8 (Q161-4) |
| **Tabela `Cad_Aliquota_Combustivel` (Q140-7)** | Espera o B5 | Documento 38, seção 1.5b |
| **Guia Prático da EFD-ICMS/IPI v3.2.4** | Nada aplicado. Sua frase era uma pergunta ("o desenho cobre?"); a conferência registro a registro (documento 167) mostrou que cobre em parte e deixou as lacunas como proposta, com as perguntas Q167-1 a Q167-6 | Documentos 14 (D-N457 e D-N459), 38 (seção 1.13) e 167 |
| **Perguntas ao contador** (Q153-C1 a Q153-C9, Q155-C1, Q162-C1, Q163-C1 a Q163-C3, Q165-C1 a Q165-C5) | Sem resposta; o desenho entrou com a leitura provisória de cada uma | Documento 38, seção 2 |

### 5. Pontos de atenção

- **A onda 4 pesa agora 108 entidades** (eram 93), 1.232 campos e 389 chaves estrangeiras; a onda 3 tem 487 entidades (eram 477), 5.799 campos e 1.407 chaves. As chaves estrangeiras opcionais que esperam a onda de destino passam de 66 para 69 (as três novas apontam para `Mov_Nota_Fiscal_Saida`, na onda 4: `ID_Nota_Debito_Antecipacao`, `ID_Nota_Fiscal_Saida` do ajuste de critério e `ID_Nota_Ajuste`).
- **O catálogo central é a regra.** Quem tem a permissão "Parametrizar obrigação" altera; todo valor nasce provisório; vazio nunca vira padrão escondido. Os 11 campos de obrigação do perfil continuam onde estão (opção B).
- **NFGas e NF3e são só de entrada**, como a D-N141 manda; a emissão fica como reserva. Várias regras dependem de textos que ainda não chegaram: as NT 2026.001, .002, .004 e .005, o MOC da NF3e e da NFCom e as tabelas de classificação de item. Os parâmetros ficam em `Cad_Dfe_Parametro_Regra` **sem valor**.
- **Medicamentos do art. 146.** O Motor só **sugere** o enquadramento pelo registro da Anvisa e pela qualificação do comprador; o usuário confirma na linha. A lista do ato conjunto (a cada 120 dias) entra por carga manual.
- **Bônus da CSLL.** Só registra e calcula na linha de CSLL paga à vista; a data de início, o tratamento contábil e o mecanismo do desconto dependem do contador e da RFB (Q140-5 e Q140-6).
- **Documentos 152 a 165** seguem só em Word (o Projeto está cheio); o documento 166 também. O que entrou no dicionário está nos documentos 01, 03, 05, 08 e 10.
- **Numeração.** O número 150 continua reservado ao B5; os 156 a 160 aos desenhos da fila.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 25 entidades (295 campos) e 23 campos novos em 9 entidades existentes; o tipo ou o texto de 19 campos em 14 entidades mudou (20 entidades existentes alteradas ao todo); **nenhum campo foi removido** e nenhuma entidade mudou de módulo. Conferi as contagens por entidade contra as tabelas dos documentos 140, 152, 153, 155, 163 e 165 e as somas de 153, 54 e 88.
- **Auditoria:** a primeira passada achou **1 ponto** (D1: o documento 165 apontava para `Cad_Classificacao_Item_Utilidade`, que não existe; passou a referência a `Cad_Classe_Sistema`). Dois ajustes antes da passada: `Valor_Data` virou `Data_Valor` (regra H2) e um erro de digitação em valor de enumeração foi corrigido. Fechou com **0 achados em aberto**.
- **DDL:** gerado nos dois dialetos (1.218 tabelas, 3.126 chaves estrangeiras, 3.204 índices e 9.162 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro, e as contagens do banco batem com as do gerador.
- **T-SQL:** 16.711 comandos lidos por analisador de sintaxe (sqlglot), sem erro; o aumento de 446 comandos é exatamente 27 tabelas, 69 chaves estrangeiras, 71 índices e 279 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos.
- **Carga29:** gerada por script; as três linhas da ECF vêm da Carga26 com só a data de início alterada.
- **Limites:** nada foi validado pelo contador. A vigência de partida das cargas, os valores do bônus da CSLL e a base do adiantamento no recebimento são leituras minhas. Os códigos `tPag` 23 e 24 são provisórios até a tabela nacional.

## Revisão 30: documento 169

*Origem: documento 169 (`169-Consolidacao-Revisao-30`), título original: Consolidação da Revisão 30 — Documento 169.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 04/11/2026, do que ficou de fora e de como conferi. A revisão 30 aplica **só o que você aprovou** (o mesmo escopo da revisão 29): os documentos **156** (arts. 5º, 57 e 12 da LC 214), **164** (BP-e, modelo 63) e **168** (lacunas G1 a G14 da EFD-ICMS/IPI), a Q161-1 e a Q161-2 e a correção de texto da Q138-3. Entram **28 entidades novas (342 campos)**, **102 campos novos em 30 entidades existentes** (37 alteradas ao todo), 19 domínios novos e as cargas de partida do pacote `Carga30`. O documento 157 ficou de fora (Q157-1 a Q157-14 sem resposta).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 29 | Revisão 30 | Diferença |
|---|---|---|---|
| Entidades | 1.020 | 1.048 | **+28** |
| Campos | 11.162 | 11.606 | **+444** (342 nas entidades novas e 102 em 30 existentes) |
| Campos de referência (FK) | 2.928 | 3.032 | **+104** |
| Referências genéricas | 55 | 58 | **+3** (`Mov_Valor_Mercado_Apuracao.ID_Item_Origem`, `Mov_Apuracao_Tributo_Item_Base_Especial.ID_Origem` e `Mov_Nota_Iss_Df_Complemento.ID_Nota`) |
| Valores de `Cad_Classe_Sistema.Dominio` | 303 | 322 | **+19** |
| Entidades mestres (identidade e versão) | 198 | 200 | **+2** (`Cad_Bloco_K_Exigencia_Registro` e `Cad_Utilidade_Classificacao_Efd`) |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.218 / 3.126 / 3.204 / 9.162 | 1.248 / 3.232 / 3.313 / 9.561 | +30 / +106 / +109 / +399 |
| Chaves estrangeiras que esperam a onda de destino | 69 | 70 | +1 (`Mov_Uso_Consumo_Pessoal_Item.ID_Item_Nota_Entrada`, onda 4) |
| Comandos T-SQL lidos pelo analisador (sqlglot) | 16.711 | 17.355 | +644 (30 + 106 + 109 + 399, exatamente) |
| Carga de partida (provisória) | pacote `Carga29` | pacote `Carga30` | ver seção 3.5 |

Aritmética conferida: 1.020 + 28 = 1.048 entidades; 11.162 + 444 = 11.606 campos (342 + 102); 2.928 + 104 = 3.032 campos de referência; 198 + 2 = 200 mestres, que viram 1.048 + 200 = 1.248 tabelas físicas.

Auditoria: **0 achados em aberto** depois de duas correções (a primeira passada achou 4 pontos; seção 6). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.248 tabelas, 3.232 chaves estrangeiras, 3.313 índices e 9.561 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 78), Estoque (17), Compras (26), CRM & Vendas (21), Produção (16) e Contabilidade & Fiscal (48). **As 28 entidades novas estão na Contabilidade & Fiscal** (anexo da seção 44 do documento 10).

### 2. Como li o "consolidar"

Você já tinha escolhido "Só o que você aprovou". Entra o que está aprovado e **sem pergunta aberta sobre o campo**; o que espera resposta fica de fora. As perguntas ao contador seguem abertas, então o que depende delas **entra com a leitura provisória** que o documento de origem já indicava.

1. **Escopo.** Entram o documento 156 (Q156-1 a Q156-15 "Sim", com a sua regra da Q156-8: a variação cambial da **venda** é o valor convertido na data, e a da **baixa** vem da baixa do contas a pagar ou a receber, com a taxa do contrato de câmbio; o dicionário não ganha campo por isso), o documento 164 ("Seguir com todas as recomendações" às Q164-1 a Q164-12), o documento 168 (Q167-1 "sim", Q167-3 "controlar no estoque de terceiros", Q168-1 "finalidade própria", Q168-2 "sim", Q168-3 e Q168-4 "manter", Q168-5 "entra"), a Q161-1 e a Q161-2 e a Q138-3 (correção de texto).
2. **Módulo e onda.** As 28 entidades ficam na **Contabilidade & Fiscal**. Dezoito ficam na onda 3 e **dez na onda 4** do DDL (três do BP-e, os quatro complementos de ST, o CIAP por documento, o item da operação equiparada e a alienação do uso pessoal), porque dependem da nota de saída ou de entrada por chave estrangeira obrigatória.
3. **Mestres.** `Cad_Bloco_K_Exigencia_Registro` e `Cad_Utilidade_Classificacao_Efd` são mestres (`_Versao` e o trio de vigência), como o documento 168 desenhou. As regras do documento 156 têm vigência no padrão de linha (início, fim e motivo).
4. **Domínios.** Entram 19 domínios novos em `Cad_Classe_Sistema` e valores novos em domínios existentes (seção 3.3). Os **códigos** de componentes da base, de métodos e de hipóteses do valor de mercado são **propostas minhas**, porque o documento 156 só os descreve.
5. **BP-e (Q164-1).** Li "seguir com todas as recomendações" como **rodoviário, aquaviário e ferroviário mais o aéreo** agora (obrigatório a partir de 01/12/2026) e o **metropolitano só com cliente** (esboço, D-N68). **Esta é a leitura que você precisa confirmar.**
6. **Material de terceiros (G10).** O K200 e o H010 saem do saldo por propriedade; o custo médio ignora o que não é próprio; o material do encomendante tem movimento **sem valor** e saída física na ordem de industrialização (Q167-3, opção a). Por isso os textos das seções 8.2 do documento 06 e da nota de `Mov_Saldo_Estoque.Propriedade` (documento 04) foram corrigidos.
7. **Q161-1 e Q161-2.** `Indicador_Grupo_Biocombustivel_Diferenca` (booleano) e `Codigo_Anexo_Tecnico` (código de 5 posições, opcional) em `Cad_Cclasstrib`; `Indicador_Mono_Dif` fica marcado "excluído na IT v1.60; sem uso a partir da carga v1.60", **sem ser apagado**.
8. **Documento 157 fora.** Q157-1 a Q157-14 estão sem resposta. O campo `Valor_Acrescimos` do estorno do uso pessoal fica como estava, com a nota "a calcular pelo parâmetro do B0a (documento 157, ainda não consolidado)".

### 3. O que entrou

#### 3.1 Entidades novas (28)

| Entidade | Vigência | Campos | Onda | Decisão |
|---|---|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item_Equiparada` | não | 8 | 4 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Cad_Criterio_Uso_Preponderante` | sim | 27 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Cad_Regra_Uso_Consumo_Pessoal` | sim | 12 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Cad_Regra_Uso_Consumo_Pessoal_Codigo` | não | 5 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Uso_Consumo_Pessoal_Item` | não | 21 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Uso_Consumo_Pessoal_Alienacao` | não | 9 | 4 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Cad_Regra_Base_Calculo_Cbs` | sim | 16 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Cad_Regra_Valor_Mercado` | sim | 13 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Valor_Mercado_Apuracao` | não | 20 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Valor_Mercado_Comparavel` | não | 9 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Apuracao_Tributo_Item_Base_Especial` | não | 7 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Cad_Regra_Conversao_Cambial_Base` | sim | 13 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Energia_Ccee_Liquidacao` | não | 10 | 3 | Documento 156; D-N463 e D-N465 (Q156-1 a Q156-15) |
| `Mov_Bpe` | não | 27 | 4 | Documento 164; D-N462 (Q164-1 a Q164-12) |
| `Mov_Bpe_Viagem` | não | 20 | 4 | Documento 164; D-N462 (Q164-1 a Q164-12) |
| `Mov_Bpe_Componente` | não | 4 | 4 | Documento 164; D-N462 (Q164-1 a Q164-12) |
| `Mov_Bpe_Evento` | não | 4 | 3 | Documento 164; D-N462 (Q164-1 a Q164-12) |
| `Mov_Apuracao_Tributo_Item_Parcela_Icms` | não | 7 | 3 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Icms_St_Complemento_Entrada` | não | 13 | 4 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Icms_St_Complemento_Devolucao_Saida` | não | 14 | 4 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Icms_St_Complemento_Saida` | não | 15 | 4 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Icms_St_Complemento_Saida_Entrada` | não | 17 | 4 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Ciap_Movimentacao_Documento` | não | 12 | 4 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Cad_Bloco_K_Exigencia_Registro` | sim (mestre) | 8 | 3 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Cte_Simplificado_Prestacao` | não | 9 | 3 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Nota_Iss_Df_Complemento` | não | 6 | 3 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Mov_Iss_Df_Conta_Cosif` | não | 7 | 3 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |
| `Cad_Utilidade_Classificacao_Efd` | sim (mestre) | 9 | 3 | Documento 168; D-N460 e D-N461 (Q167-1, Q167-3, Q168-1 a Q168-5) |

(A coluna de campos conta o que está no modelo, inclusive identificador, versão e trio de vigência.)

#### 3.2 Campos novos em entidades existentes (102, em 30 das 37 entidades alteradas)

| Entidade | Campos novos | Quais | Outras mudanças |
|---|---|---|---|
| `Cad_Cclasstrib` | 2 | Indicador_Grupo_Biocombustivel_Diferenca, Codigo_Anexo_Tecnico | texto de regra |
| `Cad_Classe_Sistema` | 0 |  | valores de enumeração |
| `Cad_Empresa_Perfil_Fiscal` | 1 | Atividade_Principal_Family_Office | — |
| `Cad_Empresa_Profissional_Habilitado` | 2 | Indicador_Habilitacao, Escolaridade_Efd | tipo, texto de regra |
| `Cad_Filial_Perfil_Fiscal` | 1 | Numero_Tar | — |
| `Cad_Icms_Codigo_Ajuste` | 1 | ID_Indicador_Beneficio_Padrao | — |
| `Cad_Municipio` | 1 | Tipo_Municipio | — |
| `Cad_Obrigacao_Leiaute_Campo` | 2 | Exigencia_Entrada, Exigencia_Saida | texto de regra |
| `Cad_Participante` | 0 |  | texto de regra |
| `Cad_Participante_Qualificacao_Cbs` | 0 |  | texto de regra |
| `Cad_Regra_Operacao_Equiparada_Cbs` | 6 | Alcanca_Valor_Inferior_Mercado, Exige_Credito_Na_Aquisicao, Aplica_Excecao_Preponderancia e mais 3 | texto de regra |
| `Cad_Tipo_Movimento_Estoque` | 1 | Propriedade_Movimento | valores de enumeração |
| `Mov_Apuracao_Ajuste` | 1 | ID_Indicador_Beneficio | — |
| `Mov_Apuracao_Ajuste_Documento` | 7 | ID_Participante, ID_Modelo_Documento, Serie e mais 4 | — |
| `Mov_Apuracao_Ipi` | 4 | Data_Inicio_Periodo, Data_Fim_Periodo, Outros_Debitos, Outros_Creditos | texto de regra |
| `Mov_Apuracao_Iss_Df` | 0 |  | texto de regra |
| `Mov_Apuracao_Obrigacao_Recolher` | 3 | ID_Origem_Processo, Descricao_Processo, Texto_Complementar | tipo, texto de regra |
| `Mov_Apuracao_Tributo_Item` | 1 | Aliquota_St | valores de enumeração |
| `Mov_Ciap_Bem_Item` | 8 | Indicador_Emitente_Documento_Anterior, ID_Participante_Documento_Anterior, ID_Modelo_Documento_Anterior e mais 5 | tipo, texto de regra |
| `Mov_Cte` | 0 |  | texto de regra |
| `Mov_Cte_Componente_Valor` | 2 | Classe_Componente, ID_Cte_Simplificado_Prestacao | — |
| `Mov_Estoque_Abertura_Cbs_Item` | 0 |  | texto de regra |
| `Mov_Estoque_Movimento_Item` | 2 | Propriedade, ID_Participante_Proprietario | — |
| `Mov_Icms_St_Ressarcimento` | 12 | ID_Responsavel_Retencao, Base_Icms_Ultima_Entrada_Unitaria, Aliquota_Icms_Ultima_Entrada e mais 9 | texto de regra |
| `Mov_Icms_St_Ressarcimento_Consolidado` | 4 | Icms_St_Restituicao, Fcp_St_Restituicao, Icms_St_Complemento, Fcp_St_Complemento | texto de regra |
| `Mov_Nfse_Dps` | 3 | Taxa_Cambio_Base, Data_Cotacao_Base, ID_Serie_Cotacao_Base | — |
| `Mov_Nota_Ajuste_Documento` | 1 | ID_Indicador_Beneficio | — |
| `Mov_Nota_Fiscal_Entrada` | 1 | Escriturada_Como_Saida | valores de enumeração |
| `Mov_Nota_Fiscal_Entrada_Item` | 1 | Valor_Desconto_Condicional_Item | texto de regra |
| `Mov_Nota_Fiscal_Entrada_Referenciada` | 9 | ID_Modelo_Documento_Referenciado, Serie_Referenciada, Subserie_Referenciada e mais 6 | — |
| `Mov_Nota_Fiscal_Saida` | 6 | ID_Moeda_Operacao, Valor_Operacao_Moeda, Taxa_Cambio_Base e mais 3 | — |
| `Mov_Nota_Fiscal_Saida_Item` | 1 | Valor_Desconto_Condicional_Item | valores de enumeração, texto de regra |
| `Mov_Nota_Fiscal_Saida_Pagamento` | 7 | Numero_Documento_Pagamento, Descricao_Forma_Pagamento, Descricao_Bandeira e mais 4 | texto de regra |
| `Mov_Nota_Fiscal_Saida_Referenciada` | 9 | ID_Modelo_Documento_Referenciado, Serie_Referenciada, Subserie_Referenciada e mais 6 | valores de enumeração, texto de regra |
| `Mov_Nota_Fiscal_Utilidade` | 2 | Valor_Energia_Injetada, Valor_Outras_Deducoes | texto de regra |
| `Mov_Ordem_Producao_Item` | 1 | Data_Consumo_Terceiro | texto de regra |
| `Mov_Saldo_Estoque` | 0 |  | texto de regra |

#### 3.3 Domínios e valores novos

- **19 domínios novos** em `Cad_Classe_Sistema.Dominio`, todos abertos. Documento 156 (6): `grupo_criterio_uso_preponderante`, `hipotese_uso_consumo_pessoal`, `motivo_inelegibilidade_alienacao_uso_pessoal`, `componente_base_calculo_ibs_cbs`, `metodo_valor_mercado` e `hipotese_valor_mercado`. Documento 164 (8): `tipo_viagem_bpe_rodoviario`, `tipo_viagem_bpe_aereo`, `tipo_desconto_bpe_rodoviario`, `tipo_desconto_bpe_aereo`, `tipo_servico_bpe`, `tipo_acomodacao_bpe`, `tipo_veiculo_travessia_bpe` e `forma_pagamento_bpe`. Documento 168 (5): `indicador_beneficio_icms`, `responsavel_retencao_icms_st`, `motivo_restituicao_complemento_icms_st`, `origem_processo_icms` e `tipo_frete_redespacho`.
- **Valores novos em domínios existentes (carga, sem mudança de estrutura):** `modulo_fiscal_opcional` (`efd_c176`, `efd_c180`, `efd_c181`, `efd_c185`, `efd_c186`, `efd_1250_1255`), `situacao_documento_fiscal` (09 e 10), `modelo_documento_fiscal` (63), `tipo_operacao_equiparada` (`fornecimento_art5_i_a` e `fornecimento_art5_i_b`) e `qualificacao_cbs` (`agente_ccee`).
- **Valores de enumeração novos em campos:** `Finalidade` da nota de entrada (`credito`, `debito`), `Metodo_Valoracao` do tipo de movimento de estoque (`sem_valor`), `Tipo_Referencia` da referência da nota de saída (`bpe_substituido`, `bpe_multa_juros`, `bpe_multiplo`) e `Origem_Tipo` da apuração por item (`bpe_evento`).

#### 3.4 Textos corrigidos (sem campo)

1. **Q138-3.** Documento 10, seção 10: o split **simplificado** não dá crédito ao adquirente (LC 214, art. 33, § 7º, II); sem campo até o split voltar (D-N282).
2. **Brinde a preço de aquisição.** Está no **Decreto 12.955, art. 14, § 8º**. A nota "não foi conferida no decreto" de `Cad_Regra_Operacao_Equiparada_Cbs.ID_Criterio_Base` foi trocada; o D-N285 do documento 14 **não** é reescrito (a correção está no D-N467).
3. **Numeração dos artigos.** "Arts. 11, 13 e 57 a 64" dos documentos 94 e 115 é numeração do Decreto (LC art. 12 = Decreto arts. 13 e 14; LC art. 57 = Decreto arts. 62 a 64). A leitura do documento 138 de que o D-N290 conflita com a LC 227 foi substituída.
4. **Material de terceiros.** Documento 06, seção 8.2 (dois textos) e documento 04 (`Mov_Saldo_Estoque.Propriedade`), pelo G10.
5. **IPI.** As descrições de `Ipi_Recolher` (VL_SD_IPI) e de `Saldo_Credor_Transportar` (VL_SC_IPI), que estavam trocadas, foram corrigidas.
6. **`Valor_Credito`** do ressarcimento consolidado de ST agora descreve o VL_CREDITO_ICMS_OP_MOT do 1255; `Valor_Debito` e `Valor_Total` ficam como informativos (Q168-4: "manter").

#### 3.5 Cargas (pacote `Carga30`)

| Pasta | Conteúdo |
|---|---|
| `01-art5-art57-art12` | 21 critérios de uso preponderante, 8 linhas da regra de operação equiparada (2 novas), 12 hipóteses do art. 57 e 10 prefixos de NCM, 19 componentes da base, 8 métodos de valor de mercado e 2 regras de conversão cambial. Tudo provisório; a vigência de partida é 01/01/2026 (a confirmar pelo contador), e a linha do ICMS, ISS, PIS e Cofins vai só até 31/12/2032 |
| `02-dominios` | Valores novos de `Cad_Classe_Sistema`: os domínios novos e os valores em domínios existentes. As linhas "a carregar" marcam as tabelas que faltam |
| `03-bpe` | 8 eventos do modelo 63, 3 leiautes (BPe, BPeTA e BPeTM, v1.00, sem datas) e 7 parâmetros **sem valor** |
| `04-efd-icms-ipi` | Estado EX e os dois municípios-sentinela, os campos de 2027 do leiaute (IND_BENEFICIO e D100), 3 tipos de movimento de material de terceiros, a regra para os tipos existentes (`proprio`) e a regra do modelo 76 |
| `05-cclasstrib` | A regra de carga do cClassTrib (Q161-1 e Q161-2) |

### 4. O que ficou de fora

| Item | Por que ficou | Onde está |
|---|---|---|
| **Documento 157 (B0a)**, Q157-1 a Q157-14 | Sem resposta sua | Documento 38, seção 1.15 |
| **BP-e metropolitano** (`Mov_Bpe_Tm_*`) | Esboço sem cliente (D-N68) | Documento 164 |
| **Indicador de atividade rural (Q93-6)** | O desenho como linha do catálogo ainda não foi escrito | Documento 38, seção 0 |
| **Cargas sem tabela oficial** | `motivo_restituicao_complemento_icms_st` (5.7), `Cad_Utilidade_Classificacao_Efd` (cClass), tabelas 5.3 e 5.5 em `Cad_Icms_Codigo_Ajuste` (Q167-5), `Cad_Bloco_K_Exigencia_Registro`, tabelas e cClassTrib do BP-e (Q164-12) | Documento 38, seções 1.13 e 3.2 |
| **Fórmulas de 2024 da ECF (Q152-4)** | A planilha do leiaute 11 continua fora do meu ambiente; **reenvie** | Documento 38, seção 0 e 3.2 |
| **Q167-2, Q167-5 e Q167-6** | Sem resposta sua | Documento 38, seção 1.13 |
| **Perguntas ao contador** (Q156-C1 a Q156-C4, Q164-C1 a Q164-C6 e as demais) | Sem resposta; o desenho entrou com a leitura provisória de cada uma | Documento 38, seção 2 |
| **Desenhos 150 (B5), 158, 159 e 160** | Ainda não escritos | Fila de desenho |

### 5. Pontos de atenção

- **A onda 4 pesa agora 118 entidades** (eram 108), 1.428 campos e 441 chaves estrangeiras; a onda 3 tem 505 entidades (eram 487), 6.045 campos e 1.459 chaves.
- **Leitura da Q164-1:** o aéreo entra e o metropolitano não. Se você queria só os três modais terrestres e aquaviário, o aéreo sai (6 campos de `Mov_Bpe` e os domínios `_aereo`).
- **Motivo de substituição do BP-e** entra como valores novos, pelo nome, no mesmo domínio do `ID_Motivo_Substituicao`. Se os códigos colidirem com os da NFCom, divido o domínio por modelo (como no documento 165).
- **Referências genéricas sem campo de tipo:** `Mov_Valor_Mercado_Apuracao.ID_Item_Origem` e `Mov_Apuracao_Tributo_Item_Base_Especial.ID_Origem`, como o documento 156 desenhou.
- **Três entidades novas aparecem como isoladas na auditoria (F1)** de propósito: `Cad_Bloco_K_Exigencia_Registro` e `Cad_Utilidade_Classificacao_Efd` (catálogos lidos por código) e `Mov_Nota_Iss_Df_Complemento` (ligada à nota por referência genérica). Ficam aceitas, como `Cad_Comex_Codigo`.
- **Valores de mercado e base especial** dependem do ato conjunto do art. 14, § 7º, IV do Decreto para a forma definitiva da memória; até lá o ERP registra e avisa.
- **Documentos 156, 157, 164, 167 e 168 e este relatório** seguem só em Word (o Projeto está cheio). O que entrou no dicionário está nos documentos 01, 03, 04, 05, 06 e 10; os documentos 14, 29, 31 e 38 foram atualizados no Projeto.
- **Numeração.** O número 150 continua reservado ao B5.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 28 entidades ({newf} campos) e 102 campos novos em 30 entidades existentes; **nenhum campo foi removido** e nenhuma entidade mudou de módulo. Conferi o número de campos de cada entidade nova contra as tabelas dos documentos 156, 164 e 168 (a do BP-e tem 27, 20, 4 e 4 campos: os dois campos do metropolitano ficaram de fora).
- **Auditoria:** a primeira passada achou **4 pontos**: C1 (`Serie_Documento_Anterior` sem tamanho, que passou a código de 3 posições) e F1 (as três entidades isoladas, aceitas de propósito). Fechou com **0 achados em aberto**.
- **DDL:** gerado nos dois dialetos (1.248 tabelas, 3.232 chaves estrangeiras, 3.313 índices e 9.561 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro, e as contagens do banco batem com as do gerador.
- **T-SQL:** 17.355 comandos lidos por analisador de sintaxe (sqlglot), sem erro; o aumento de 644 comandos é exatamente 30 tabelas, 106 chaves estrangeiras, 109 índices e 399 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos.
- **Carga30:** gerada por script a partir dos anexos A a E do documento 156 e dos documentos 164 e 168.
- **Limites:** nada foi validado pelo contador. A vigência de partida das cargas, os códigos de domínio novos do documento 156 e as colunas de exigência do leiaute de 2027 são leituras minhas.

## Revisão 31: documento 174

*Origem: documento 174 (`174-Consolidacao-Revisao-31`), título original: Consolidação da Revisão 31 — Documento 174.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 04/11/2026, do que ficou de fora e de como conferi. A revisão 31 aplica **só o que você aprovou** (o mesmo escopo da revisão 30): os documentos **157** (B0a: fato gerador, ajuste da operação, acréscimos do art. 27, locação, transição de 2026, entrega do arquivo e cadastro da filial), **150** (B5: gorjeta, cooperativa, locação por temporada e agência de turismo), **170** (combustíveis: catálogo, alíquota por unidade e autorização da ANP) e **173** (programas de apoio aos combustíveis, que substitui o 171). Entram **27 entidades novas (404 campos no modelo)**, **62 campos novos em 28 entidades existentes** (33 entidades existentes alteradas em campo ou valor; 5 delas só em valores de enumeração ou texto de campo; mais 2 só em texto de descrição), **1 campo removido**, 5 domínios novos e as cargas de partida do pacote `Carga31`. O documento 172 ficou de fora (Q172-5 a Q172-10 sem resposta).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 30 | Revisão 31 | Diferença |
|---|---|---|---|
| Entidades | 1.048 | 1.075 | **+27** (8 em Motores Transversais e 19 na Contabilidade & Fiscal) |
| Campos | 11.606 | 12.071 | **+465** (404 nas entidades novas e 62 em 28 existentes, menos 1 removido) |
| Campos de referência (FK) | 3.032 | 3.142 | **+110** |
| Referências genéricas | 58 | 58 | sem mudança |
| Valores de `Cad_Classe_Sistema.Dominio` | 322 | 327 | **+5** (`modelo_intermediacao`, `hipotese_fato_gerador`, `tipo_ajuste_operacao_cbs`, `hipotese_acrescimo_cbs` e `agente_cadeia_combustiveis`) |
| Entidades mestres (identidade e versão) | 200 | 211 | **+11** (as 8 de combustíveis, `Cad_Locacao_Temporada_Regra`, `Cad_Participante_Modelo_Intermediacao` e `Cad_Participante_Autorizacao_Anp`) |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.248 / 3.232 / 3.313 / 9.561 | 1.286 / 3.353 / 3.441 / 9.965 | +38 / +121 / +128 / +404 |
| Chaves estrangeiras que esperam a onda de destino | 70 | 74 | +4 |
| Comandos T-SQL lidos pelo analisador (sqlglot) | 17.355 | 18.046 | +691 (38 + 121 + 128 + 404, exatamente) |
| Carga de partida (provisória) | pacote `Carga30` | pacote `Carga31` | ver seção 3.5 |

Aritmética conferida: 1.048 + 27 = 1.075 entidades; 11.606 + 465 = 12.071 campos (404 + 62 − 1); 3.032 + 110 = 3.142 campos de referência; 200 + 11 = 211 mestres, que viram 1.075 + 211 = 1.286 tabelas físicas.

Auditoria: **0 achados em aberto** depois de uma correção (a primeira passada achou 1 ponto; seção 6). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.286 tabelas, 3.353 chaves estrangeiras e 9.965 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 79), Compras (27), CRM & Vendas (22), Contabilidade & Fiscal (49) e Gestão de Contratos (8). **As 19 entidades da Contabilidade & Fiscal estão no anexo da seção 45 do documento 10 e as 8 de combustíveis no anexo da seção 36 do documento 01.**

### 2. Como li o "consolidar"

Você já tinha escolhido "Só o que você aprovou". Entra o que está aprovado e **sem pergunta aberta sobre o campo**; o que espera resposta fica de fora. As perguntas ao contador seguem abertas, então o que depende delas **entra com a leitura provisória** que o documento de origem já indicava.

1. **Escopo.** Entram o documento 157 (Q157-1 a Q157-14 "Sim para todas"), o 150 (Q150-1 a Q150-12 "Sim para todas"), o 170 (Q170-1 a Q170-10 "Sim para Todos") e o 173 (Q173-5 a Q173-11 "sim para todos"; as Q173-1 a Q173-4 já aplicadas no desenho). O 173 **substitui** o 171 (Q171-1 a Q171-8 "Todas sim" valem pelo que o 173 corrigiu). Fica de fora o 172.
2. **A ponta de quem recebe o apoio não entra.** Você aprovou na Q173-8 que o lado de quem recebe (adesão, item, requerimento, entrada e repasse do distribuidor, 66 campos) e o critério do Motor `adesao_programa_do_emitente` só entram **quando houver cliente** (D-N68). Li "só com cliente" como **ainda não**: as cinco entidades ficam desenhadas no documento 173, e o dicionário recebe as cinco de parâmetro. **Esta é a leitura que você precisa confirmar** (e a Q173-E2 pergunta se já existe cliente).
3. **Módulo e onda.** As 8 entidades de combustíveis (catálogo do regime, vínculo com o produto, alíquota por unidade, as quatro do programa de apoio e o imposto de exportação) ficam em **Motores Transversais** (onda 0), porque valem para qualquer empresa e para a apuração; a autorização da ANP, por ser cadastro do participante, fica na **Contabilidade & Fiscal**, como as 18 do B0a e do B5 (onda 3). Se você preferir tudo na Contabilidade & Fiscal, mudo o módulo sem alterar campo.
4. **Mestres.** As entidades com identidade e versão (`_Versao` e o trio de vigência) são as 11 listadas na seção 1. As demais com vigência têm vigência no padrão de linha (início, fim e motivo).
5. **Um campo sai.** `Mov_Estoque_Abertura_Cbs_Estorno.Valor_Acrescimos` sai e entram `Valor_Multa_Mora`, `Valor_Juros_Mora`, `ID_Acrescimo_Legal` e `ID_Cbs_Ajuste_Operacao_Efeito` (Q157-6 e D-N466). Não há dado para migrar: o dicionário ainda não tem banco em produção.
6. **Nome de campo.** O documento 173 chamou de `Valor_E_Maximo` um campo booleano de `Cad_Combustivel_Programa_Valor`. A regra H2 do dicionário não aceita booleano com o prefixo `Valor_` (precedente: `Eh_Valor_Unico_Por_Profissional`, revisão 5), então o campo entrou como **`Eh_Valor_Maximo`**. É só o nome.
7. **Início do art. 27.** A vigência inicial de `Cad_Acrescimo_Legal_Cbs` na carga é 01/01/2027 (início da cobrança); o contador confirma (Q157-C7). A de `Cad_Regra_Base_Calculo_Cbs` da gorjeta e da plataforma também é 01/01/2027 (Q150-C1).
8. **Redução de 0,1 ponto.** O código `reducao_cbs_art_585` virou `reducao_cbs_transicao` e a fórmula gravada em `Mov_Apuracao_Tributo_Item.Reducao_Transicao_Pontos` é a leitura do documento 157: alíquota efetiva = (P − t) × (1 − r); o contador confirma (Q157-C11). A exceção dos combustíveis do regime específico fica em `Cad_Cclasstrib.Aplica_Reducao_Transicao_Cbs` por ora.
9. **As quatro leituras da carga do 173.** Fim do etanol em 15/10/2026; MP 1.391, etanol e MP 1.358 sem fim no cabeçalho; imposto de exportação de 50% até 31/12/2026; média simples do desconto do distribuidor. Todas provisórias e marcadas.

### 3. O que entrou

#### 3.1 Entidades novas (27)

| Entidade | Módulo | Vigência | Campos | Onda | Decisão |
|---|---|---|---|---|---|
| `Cad_Regra_Fato_Gerador` | Contabilidade & Fiscal | sim | 16 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Cbs_Ajuste_Operacao` | Contabilidade & Fiscal | não | 17 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Cbs_Ajuste_Operacao_Efeito` | Contabilidade & Fiscal | não | 16 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Cad_Cbs_Ajuste_Efeito_Regra` | Contabilidade & Fiscal | sim | 15 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Cad_Acrescimo_Legal_Cbs` | Contabilidade & Fiscal | sim | 15 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Cad_Acrescimo_Legal_Hipotese` | Contabilidade & Fiscal | sim | 13 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Cad_Valor_Mercado_Locacao_Parametro` | Contabilidade & Fiscal | sim | 18 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Imovel_Valor_Referencia` | Contabilidade & Fiscal | não | 6 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Cbs_Transicao_2026_Periodo` | Contabilidade & Fiscal | não | 17 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Documento_Fiscal_Entrega_Xml` | Contabilidade & Fiscal | não | 15 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Filial_Evento_Cadastral` | Contabilidade & Fiscal | não | 12 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Cad_Qualificacao_Cbs_Inicio_Obrigacao` | Contabilidade & Fiscal | sim | 12 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Cad_Produtor_Rural_Parametro_Cbs` | Contabilidade & Fiscal | sim | 11 | 3 | Documento 157; D-N466 e D-N469 (Q157-1 a Q157-14) |
| `Mov_Gorjeta_Repasse_Periodo` | Contabilidade & Fiscal | não | 12 | 3 | Documento 150; D-N468 e D-N469 (Q150-1 a Q150-12) |
| `Mov_Cooperativa_Transferencia_Credito` | Contabilidade & Fiscal | não | 21 | 3 | Documento 150; D-N468 e D-N469 (Q150-1 a Q150-12) |
| `Mov_Locacao_Temporada` | Contabilidade & Fiscal | não | 15 | 3 | Documento 150; D-N468 e D-N469 (Q150-1 a Q150-12) |
| `Cad_Locacao_Temporada_Regra` | Contabilidade & Fiscal | sim (mestre) | 13 | 3 | Documento 150; D-N468 e D-N469 (Q150-1 a Q150-12) |
| `Cad_Participante_Modelo_Intermediacao` | Contabilidade & Fiscal | sim (mestre) | 10 | 3 | Documento 150; D-N468 e D-N469 (Q150-1 a Q150-12) |
| `Cad_Combustivel_Regime` | Motores Transversais | sim (mestre) | 19 | 0 | Documento 170; D-N470 e D-N471 (Q170-1 a Q170-10) |
| `Cad_Combustivel_Produto_Vinculo` | Motores Transversais | sim (mestre) | 11 | 0 | Documento 170; D-N470 e D-N471 (Q170-1 a Q170-10) |
| `Cad_Aliquota_Combustivel` | Motores Transversais | sim (mestre) | 19 | 0 | Documento 170; D-N470 e D-N471 (Q170-1 a Q170-10) |
| `Cad_Participante_Autorizacao_Anp` | Contabilidade & Fiscal | sim (mestre) | 13 | 3 | Documento 170; D-N470 e D-N471 (Q170-1 a Q170-10) |
| `Cad_Combustivel_Programa_Apoio` | Motores Transversais | sim (mestre) | 29 | 0 | Documento 173; D-N473 a D-N476 (Q173-1 a Q173-11) |
| `Cad_Combustivel_Programa_Valor` | Motores Transversais | sim (mestre) | 18 | 0 | Documento 173; D-N473 a D-N476 (Q173-1 a Q173-11) |
| `Cad_Combustivel_Programa_Periodo` | Motores Transversais | sim (mestre) | 13 | 0 | Documento 173; D-N473 a D-N476 (Q173-1 a Q173-11) |
| `Cad_Combustivel_Programa_Tributo_Equivalente` | Motores Transversais | sim (mestre) | 13 | 0 | Documento 173; D-N473 a D-N476 (Q173-1 a Q173-11) |
| `Cad_Imposto_Exportacao_Aliquota` | Motores Transversais | sim (mestre) | 15 | 0 | Documento 173; D-N473 a D-N476 (Q173-1 a Q173-11) |

(A coluna de campos conta o que está no modelo, inclusive identificador, versão e trio de vigência.)

#### 3.2 Campos novos em entidades existentes (62, em 28 das 33 entidades alteradas)

| Entidade | Módulo | Campos novos | Quais | Outras mudanças |
|---|---|---|---|---|
| `Cad_Adiantamento_Regra_Tributacao` | Contabilidade & Fiscal | 3 | Criterio_Data_Aliquota, Prazo_Maximo_Dias_Ate_Fornecimento, Periodo_Debito_Antecipacao | — |
| `Cad_Aliquota` | Motores Transversais | 2 | Fundamento_Legal, Situacao_Dado | — |
| `Cad_Calendario_Transicao` | Contabilidade & Fiscal | 0 |  | valores de enumeração |
| `Cad_Cclasstrib` | Contabilidade & Fiscal | 1 | Aplica_Reducao_Transicao_Cbs | — |
| `Cad_Classe_Sistema` | Motores Transversais | 0 |  | valores de enumeração |
| `Cad_Cooperativa_Associado` | Contabilidade & Fiscal | 1 | Sujeito_Regime_Regular_Cbs | — |
| `Cad_Modelo_Documento_Fiscal` | Motores Transversais | 4 | Exige_Entrega_Ao_Adquirente, Exige_Protocolo_Na_Entrega, Exige_Rpv_Na_Entrega, Exige_Entrega_Ao_Transportador | — |
| `Cad_Motor_Regra_Resultado` | Motores Transversais | 0 |  | valores de enumeração |
| `Cad_Participante_Endereco` | Motores Transversais | 1 | Eh_Domicilio_Principal | — |
| `Cad_Participante_Regime_Especifico` | Contabilidade & Fiscal | 1 | ID_Tipo_Cooperativa | — |
| `Cad_Produto_Servico` | Motores Transversais | 1 | Tipo_Servico_Agencia | — |
| `Cad_Regime_Geral_Imobiliario` | Contabilidade & Fiscal | 1 | Momento_Fato_Gerador_Nao_Oneroso | — |
| `Cad_Regra_Base_Calculo_Cbs` | Contabilidade & Fiscal | 5 | Percentual_Limite_Exclusao, Base_Do_Limite, Rateia_Pela_Proporcao_Do_Regime e mais 2 | — |
| `Cad_Regra_Vencimento` | Motores Transversais | 0 |  | valores de enumeração |
| `Mov_Apuracao_Tributo_Item` | Contabilidade & Fiscal | 4 | Competencia_Debito, Reducao_Transicao_Pontos, ID_Calendario_Reducao, ID_Aliquota_Combustivel | — |
| `Mov_Apuracao_Tributo_Item_Base_Especial` | Contabilidade & Fiscal | 3 | Valor_Informado, Valor_Limite, Situacao_Limite | — |
| `Mov_Apuracao_Tributo_Item_Complemento` | Contabilidade & Fiscal | 2 | Data_Incidencia_Monofasica, Valor_Limite_Credito | valores de enumeração, texto de regra |
| `Mov_Auto_Infracao` | Contabilidade & Fiscal | 4 | Regime_Suprimento_2026, Data_Intimacao_Suprimento, Data_Atendimento_Suprimento, Penalidade_Extinta | — |
| `Mov_Cbs_Apuracao_Espelho` | Contabilidade & Fiscal | 0 |  | texto de regra |
| `Mov_Cooperativa_Listagem_Envio` | Contabilidade & Fiscal | 3 | Tipo_Envio, Tipo_Opcao, Data_Inicio_Efeito | — |
| `Mov_Credito_Aplicacao_Tributo` | Contabilidade & Fiscal | 2 | Adquirente_Tomou_Credito, ID_Perdcomp | — |
| `Mov_Credito_Fiscal` | Contabilidade & Fiscal | 1 | ID_Cbs_Ajuste_Operacao_Efeito | valores de enumeração |
| `Mov_Credito_Fiscal_Aplicacao` | Contabilidade & Fiscal | 1 | ID_Transferencia_Credito | valores de enumeração |
| `Mov_Devolucao_Compra` | Compras | 1 | ID_Cbs_Ajuste_Operacao | — |
| `Mov_Devolucao_Venda` | CRM & Vendas | 1 | ID_Cbs_Ajuste_Operacao | — |
| `Mov_Estoque_Abertura_Cbs_Estorno` | Contabilidade & Fiscal | 4 | Valor_Multa_Mora, Valor_Juros_Mora, ID_Acrescimo_Legal, ID_Cbs_Ajuste_Operacao_Efeito | campo removido |
| `Mov_Gestao_Contrato_Apuracao` | Gestão de Contratos | 1 | Data_Exigibilidade | — |
| `Mov_Locacao_Faturamento` | Contabilidade & Fiscal | 4 | Valor_Foro_Taxa_Ocupacao, Comprovacao_Pagamento_Despesas, Valor_Contraprestacao_Nao_Monetaria, ID_Apuracao_Valor_Mercado | — |
| `Mov_Locacao_Limite_Pf` | Contabilidade & Fiscal | 1 | Receita_Locacao_Valor_Mercado_Relacionada | texto de regra |
| `Mov_Nota_Fiscal_Entrada_Item` | Compras | 3 | Data_Fato_Gerador, Criterio_Data_Fato_Gerador, ID_Regra_Fato_Gerador | — |
| `Mov_Nota_Fiscal_Saida` | CRM & Vendas | 1 | Indicador_Fornecimento_Sob_Contrato | — |
| `Mov_Nota_Fiscal_Saida_Item` | CRM & Vendas | 4 | Tipo_Servico_Agencia, Data_Fato_Gerador, Criterio_Data_Fato_Gerador, ID_Regra_Fato_Gerador | — |
| `Mov_Valor_Mercado_Apuracao` | Contabilidade & Fiscal | 2 | ID_Valor_Mercado_Locacao_Parametro, ID_Imovel_Valor_Referencia | — |

Além destas, **`Mov_Credito_Ajuste_Documento`** e **`Mov_Cbs_Pedido_Ressarcimento`** mudam só no texto de descrição (seção 3.4).

#### 3.3 Domínios e valores novos

- **5 domínios novos** em `Cad_Classe_Sistema.Dominio`, todos abertos: `modelo_intermediacao` (3 valores, documento 150), `hipotese_fato_gerador` (12), `tipo_ajuste_operacao_cbs` (4) e `hipotese_acrescimo_cbs` (28), do documento 157, e `agente_cadeia_combustiveis` (13 valores: os 11 do documento 170 e `agente_comercio_exterior` e `cooperativa_produtores_biocombustiveis` do 173).
- **Valores novos em domínios existentes (carga, sem mudança de estrutura):** `componente_base_calculo_ibs_cbs` (`gorjeta_bar_restaurante` e `intermediacao_plataforma_pedido`), `campo_criterio_regra` (9 critérios do documento 150 e 3 do 170) e `parametro_transicao` (`prazo_ressarcimento_transicao_2026`, `prazo_suprimento_intimacao_2026`, os quatro códigos de início da obrigação da pessoa física e do produtor rural, e o código `reducao_cbs_art_585` renomeado `reducao_cbs_transicao`).
- **Valores de enumeração novos em campos:** `Mov_Credito_Fiscal.Origem` (`ajuste_operacao`, `restabelecimento`), `.Status` (`estornado`) e `.Modalidade_Extincao_Debito` (`compensacao`, `responsavel`); `Cad_Motor_Regra_Resultado.Tipo_Resultado` (`componente_base_calculo`); `Mov_Credito_Fiscal_Aplicacao.Forma_Utilizacao` (`transferencia_cooperativa`); `Cad_Calendario_Transicao.Tipo_Valor` (`numero`); `Cad_Regra_Vencimento.Finalidade` (`comunicacao_cadastral`); e `Mov_Apuracao_Tributo_Item_Complemento.Tipo_Complemento` (`monofasia_padrao`, `monofasia_retencao`, `monofasia_retida_anteriormente`).

#### 3.4 Textos corrigidos (sem campo)

1. **Excesso da antecipação** (`Mov_Credito_Aplicacao_Tributo`, documento 10): deixa de ser "crédito do contribuinte, derivado". Depois da LC 227, o excesso segue as regras do pagamento indevido ou a maior (LC 214, art. 10, § 4º, II, c; Decreto 12.955, art. 38): a restituição só cabe se a operação não gerou crédito ao adquirente e o fornecedor prova ter assumido o encargo.
2. **Ajuste do adiantamento devolvido** (`Mov_Credito_Ajuste_Documento`): o cancelamento segue o art. 57 do Decreto (art. 11, § 6º).
3. **Espelho da Apuração Assistida** (`Mov_Cbs_Apuracao_Espelho.Periodo`): o espelho é o da Plataforma; a competência do ERP segue o fato gerador.
4. **Pedido de ressarcimento** (`Mov_Cbs_Pedido_Ressarcimento`): o período de 2026 não aceita saldo da apuração informativa (Decreto, art. 465; leitura minha, Q157-C10).
5. **Numeração da redução de 0,1 ponto:** é do **art. 347 da LC 214** e do art. 585 do **Decreto**; a LC não tem art. 585. Corrigidos o documento 10 (código `reducao_cbs_transicao`), o documento 01 (domínio `parametro_transicao`) e os documentos 94 e 115.
6. **Acréscimos do art. 27:** o Decreto tem **22 artigos** que remetem a ele, e não "mais de dez" (documento 115).
7. **Complemento monofásico** (`Mov_Apuracao_Tributo_Item_Complemento`, documento 170): `Quantidade`, `Valor_Especifico_Unidade` e `Valor` passam a cobrir também a base e a alíquota específica da CBS e do IBS monofásicos.

#### 3.5 Cargas (pacote `Carga31`)

| Pasta | Conteúdo |
|---|---|
| `01-b0a-doc157` | 12 linhas de fato gerador, 21 da matriz de efeitos do ajuste, 1 do acréscimo do art. 27 e as 28 hipóteses, 3 do início da obrigação (leitura minha), 1 do produtor rural, 6 do calendário (4 datas de início e os 2 prazos de 60 dias), o prazo de entrega do arquivo **sem valor**, 1 do vencimento cadastral, 2 métodos de valor de mercado e as regras de carga das marcas por modelo, do cClassTrib e do calendário |
| `02-b5-doc150` | As 2 linhas novas de `Cad_Regra_Base_Calculo_Cbs` (gorjeta e valor da plataforma) e a regra de `Cad_Locacao_Temporada_Regra` |
| `03-combustiveis-doc170` | 11 linhas do catálogo do regime e 8 da CBS por unidade (Portaria MF 3.074/2026, fonte secundária) |
| `04-programas-doc173` | 7 programas, 7 valores, 45 períodos, 5 equivalências a tributo, 2 do imposto de exportação e 2 linhas de `Cad_Imposto` |
| `05-dominios` | 80 valores de `Cad_Classe_Sistema` (5 domínios novos, valores novos em 3 domínios existentes) |

Ao contrário do `Carga30`, que converti coluna a coluna, o `Carga31` é uma **extração direta dos anexos** dos documentos (as colunas são as dos anexos, com o código de negócio nas referências); o script de carga da equipe faz a conversão. **Sem carga:** `Cad_Valor_Mercado_Locacao_Parametro` (aguarda o ato conjunto), `Cad_Combustivel_Produto_Vinculo` (aguarda a tabela da ANP), `Cad_Participante_Autorizacao_Anp` e `Cad_Participante_Modelo_Intermediacao` (cadastro do usuário), as colunas da regra dos cinco dias (reserva) e o valor do prazo de entrega do arquivo.

### 4. O que ficou de fora

| Item | Por que ficou | Onde está |
|---|---|---|
| **Documento 172** (tabelas do validador da EFD-ICMS/IPI) | Q172-5 a Q172-10 sem resposta | Documento 38, seção 1.19 |
| **Documento 171** | Substituído pelo 173 | Documento 14 |
| **Lado de quem recebe o apoio aos combustíveis** (5 entidades, 66 campos) e o critério do Motor `adesao_programa_do_emitente` | Só com cliente (Q173-8; D-N68) | Documento 173 |
| **Esboço da ponta do produtor de combustíveis** (retenção da CBS do etanol anidro e ressarcimento na mistura) | Esboço, não entra no "consolidar" | Documento 170, seção 13 |
| **Indicador de atividade rural (Q93-6)** | O desenho como linha do catálogo ainda não foi escrito | Documento 38, seção 0 |
| **Perguntas ao contador** (Q157-C1 a C14, Q150-C, Q170-C, Q173-C1 a C8 e a Q171-C5) | Sem resposta; o desenho entrou com a leitura provisória de cada uma | Documento 38, seções 2.11 a 2.14 |
| **Fórmulas de 2024 da ECF (Q152-4)** | A planilha do leiaute 11 continua fora do meu ambiente; **reenvie** | Documento 38, seção 0 |
| **Desenhos 158, 159 e 160** | Ainda não escritos | Fila de desenho |

### 5. Pontos de atenção

- **A onda 0 pesa 177 entidades** (eram 169), 1.804 campos e 399 chaves estrangeiras; a **onda 3 tem 524 entidades** (eram 505), 6.347 campos e 1.532 chaves. A onda 4 não mudou (118).
- **Mudança de nome de campo e de módulo** (seção 2, itens 3 e 6): `Eh_Valor_Maximo` e a posição das 8 entidades de combustíveis em Motores Transversais são escolhas minhas; diga se quer diferente.
- **Início da obrigação da pessoa física** (`Cad_Qualificacao_Cbs_Inicio_Obrigacao`): o documento 157 diz "3 linhas de carga" sem listá-las; derivei as três da seção 9.2 (pessoa física contribuinte, produtor rural pessoa física, e a pessoa jurídica sem data por depender de ato conjunto). Leitura minha, a confirmar.
- **Métodos 9 e 10 do valor de mercado** (`Cad_Regra_Valor_Mercado`): o documento 157 dá o nome e o fundamento; a ordem de aplicação e as demais colunas são leitura minha, a conferir com o Anexo E do documento 156.
- **Vigência inicial vazia** nas cargas do fato gerador, da matriz de efeitos e das hipóteses do art. 27: o documento não a fixa; o contador define.
- **Alíquotas de combustíveis:** as 8 linhas de CBS vêm da Portaria MF 3.074/2026 por **fonte secundária** (texto não lido), vigência 08/01/2027; nenhuma linha de IBS.
- **O Planalto marca "Vigência encerrada"** nas MPs 1.340, 1.349, 1.358 e 1.363 (pergunta ao contador, documento 173).
- **Documentos 150, 157, 170, 173 e este relatório** seguem só em Word (o Projeto está cheio). O que entrou no dicionário está nos documentos 01, 03, 05, 10 e 12; os documentos 14, 29, 31, 38, 94 e 115 foram atualizados no Projeto, e o modelo ER em Word foi regerado.
- **Numeração.** O número 172 continua com as Q172-5 a Q172-10 abertas.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 27 entidades ({newf} campos no modelo), 62 campos novos em 28 entidades existentes e 1 campo removido; nenhuma entidade mudou de módulo. As entidades novas são 13 do documento 157, 5 do 150, 4 do 170 e 5 do 173; os campos de cada uma vêm das tabelas dos documentos, mais identificador, versão e vigência quando é mestre ou tem vigência. As alterações em entidades existentes foram comparadas com o modelo da revisão 30 campo a campo (62 acrescentados e 1 removido, em 28 entidades).
- **Auditoria:** a primeira passada achou **1 ponto**: H2 (`Valor_E_Maximo`, booleano com prefixo `Valor_`, que passou a `Eh_Valor_Maximo`). Fechou com **0 achados em aberto**; nenhuma das 27 entidades novas ficou isolada.
- **DDL:** gerado nos dois dialetos (1.286 tabelas, 3.353 chaves estrangeiras, 3.441 índices e 9.965 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro, e as contagens do banco batem com as do gerador. O cabeçalho dos arquivos de onda, que ainda dizia "revisão 29", passou a dizer revisão 31.
- **T-SQL:** 18.046 comandos lidos por analisador de sintaxe (sqlglot), sem erro; o aumento de 691 comandos é exatamente 38 tabelas, 121 chaves estrangeiras, 128 índices e 404 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos.
- **Carga31:** gerada por script a partir dos anexos dos documentos 157, 150, 170 e 173; os totais de linhas (12, 21, 28, 11, 8, 7, 7, 45, 5 e 2) batem com os dos anexos.
- **Limites:** nada foi validado pelo contador. A vigência de partida de parte das cargas, as 3 linhas do início da obrigação, a ordem dos métodos 9 e 10 do valor de mercado e os códigos de domínio propostos nos documentos de desenho são leituras minhas.

## Revisão 32: documento 178

*Origem: documento 178 (`178-Consolidacao-Revisao-32`), título original: Consolidação da Revisão 32 — Documento 178.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 05/11/2026, do que ficou de fora e de como conferi. A revisão 32 aplica o que você aprovou, com o escopo **"Também 175 e 176 completos"**: o documento **172** (tabelas do validador da EFD-ICMS/IPI), o **175** (lacunas setoriais G15 a G19 da EFD-ICMS/IPI, sem o Bloco 1 de combustíveis) e o **176** (o FAQ da Receita da EFD-ICMS/IPI v7.8 contra o dicionário), este último com as respostas C176-1 a C176-3, C176-6, `COD_INS_SUBST` e C130. Ficam de fora o documento 158 (B3) e o 177 (transação de cartão), sem resposta.*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 31 | Revisão 32 | Diferença |
|---|---|---|---|
| Entidades | 1.075 | 1.107 | **+32** (todas na Contabilidade & Fiscal: 27 na onda 3 e 5 na onda 4) |
| Campos | 12.071 | 12.404 | **+333** (290 nas entidades novas e 43 em 22 existentes; nenhum removido) |
| Campos de referência (FK) | 3.142 | 3.241 | **+99** |
| Referências genéricas | 58 | 61 | **+3** |
| Valores de `Cad_Classe_Sistema.Dominio` | 327 | 334 | **+7** (9 domínios novos e 2 que saem) |
| Entidades mestres (identidade e versão) | 211 | 217 | **+6** (`Cad_Icms_Beneficio_Ajuste_Codigo`, `Cad_Icms_Informacao_Adicional_Codigo`, `Cad_Efd_Codigo_Estadual`, `Cad_Iss_Df_Valor_Uniprofissional`, `Cad_Efd_Giaf_Campo` e `Cad_Efd_1601_Regra_Uf`) |
| Tabelas, chaves estrangeiras, índices e comentários no DDL | 1.286 / 3.353 / 3.441 / 9.965 | 1.324 / 3.458 / 3.546 / 10.266 | +38 / +105 / +105 / +301 |
| Chaves estrangeiras que esperam a onda de destino | 74 | 75 | +1 |
| Comandos T-SQL lidos pelo analisador (sqlglot) | 18.046 | 18.595 | +549 (38 + 105 + 105 + 301, exatamente) |
| Carga de partida (provisória) | pacote `Carga31` | pacote `Carga32` | ver seção 3.5 |

Aritmética conferida: 1.075 + 32 = 1.107 entidades; 12.071 + 333 = 12.404 campos (290 + 43); 3.142 + 99 = 3.241 campos de referência; 211 + 6 = 217 mestres, que viram 1.107 + 217 = 1.324 tabelas físicas.

Auditoria: **0 achados em aberto** depois de uma correção (a primeira passada achou 1 ponto; seção 6). **PostgreSQL 16 sem erro** nos oito arquivos de onda e no de comentários, rodados numa instância nova: 1.324 tabelas, 3.458 chaves estrangeiras e 10.266 comentários conferidos no banco. O T-SQL foi lido pelo analisador (sqlglot), sem erro; **não foi executado num SQL Server**.

Módulos alterados: Fase 0 (revisão 80), Compras (28), Estoque (18), CRM & Vendas (23), Contas a Pagar/Receber (26) e Contabilidade & Fiscal (50). **As 32 entidades da Contabilidade & Fiscal estão no anexo da seção 46 do documento 10.**

### 2. Como li o "consolidar"

Você escolheu "Também 175 e 176 completos". O que entrou é o que está aprovado ou que li como aprovado; as perguntas ao contador e à equipe seguem abertas, e o que depende delas entra **com a leitura provisória** que o documento de origem indicava.

1. **Escopo.** Entram o documento 172 (Q172-1 a Q172-10, Q172-C1, C4 e C6), o 175 (Q175-1 a Q175-9) e o 176 (Q176-1 a Q176-12). Ficam de fora o 158 (Q158-1 a Q158-13) e o 177 (Q177-1 a Q177-5), sem resposta, e o indicador de atividade rural (Q93-6).
2. **"Completos" foi lido como "Sim" em todas as perguntas abertas dos documentos 175 e 176**, com a recomendação de cada uma: Q175-1 a Q175-9, Q176-11 e Q176-12. **Esta é a leitura que você precisa confirmar.** A parte da Q175-9 que pede a tabela de cClass da NFGás segue aberta: a carga ficou só com a NF3e.
3. **Linhas de teste.** Na Q172-5 você disse "não carregar": as 7 linhas de teste da fonte (RO e RS) ficam fora da carga e listadas no arquivo de registro.
4. **A natureza do código de receita não bate com a medição do documento 172.** Ele dizia 703 de 1.935 códigos com um único termo reconhecível. Não consegui reproduzir a lista de palavras (ela não sobreviveu) e usei uma lista reconstruída: **654 dos 1,935 códigos distintos** (34%) têm um único termo, 1,132 nenhum e 149 mais de um; por linha, 730 das 2.162 recebem a sugestão, e 1.432 ficam vazias. A sugestão é provisória, visível e fica para uma pessoa classificar (Q172-6).
5. **`Tabela_Origem` fica opcional** (Q172-C1, "no momento só a Guia"): o arquivo do validador não separa a tabela 5.1.1 da 5.3, e a carga deixa o campo vazio.
6. **1601 por UF.** A carga tem 7 linhas: AL, CE, PB e RN pela competência da transação; MG e SC pelo cartão na competência e o resto no caixa; PR com `Obrigatorio = falso`. Quem informa (Q176-11): AL, CE, RN e MG `quem_vendeu`, SC `quem_recebeu`; **PB e PR sem valor** (o FAQ não diz e o critério do PR não foi dado, Q176-C8). Por isso `Criterio_Reconhecimento` e `Estabelecimento_Informante` ficaram **opcionais**.
7. **C130 só na saída** (Q176-12): `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms`, 1:1 com a nota, sem pai genérico; o C171 (tanque) não entrou, vai ao Bloco 1 de combustíveis.
8. **`COD_INS_SUBST` não criado** no K235, no K255 e no K275 (D-N483). A descrição do K275 nos documentos 167 e 168 **não foi reescrita** nesses documentos: a decisão está nos documentos 14 e 38.
9. **Domínios.** `tipo_documento_iss_df` (8 valores) entrou como domínio; `tipo_conhecimento_embarque`, pedido pelo 175, **já existia** (documento 43, os mesmos 22 valores) e foi reaproveitado; saem `codigo_informacao_adicional_apuracao_icms` e `motivo_restituicao_complemento_icms_st`, trocados por entidades com UF e vigência.
10. **Avisos do Motor.** Os 18 avisos dos documentos 175 e 176 estão **registrados no anexo do documento 10**; **nenhum está programado**.
11. **Vigência das cargas.** Nas do 172 a vigência vem do arquivo (fim vazio vira 31/12/9999); nas do 175 (GIAF e NF3e) e do 176 (1601) o Guia e o FAQ não a fixam, e a coluna sai vazia para o contador definir.

### 3. O que entrou

#### 3.1 Entidades novas (32)

| Entidade | Módulo | Vigência | Campos | Onda | Decisão |
|---|---|---|---|---|---|
| `Cad_Icms_Beneficio_Ajuste_Codigo` | Contabilidade & Fiscal | sim (mestre) | 12 | 3 | Documento 172; D-N474 e D-N479 (Q172-1 a Q172-10) |
| `Cad_Icms_Informacao_Adicional_Codigo` | Contabilidade & Fiscal | sim (mestre) | 12 | 3 | Documento 172; D-N474 e D-N479 (Q172-1 a Q172-10) |
| `Cad_Efd_Codigo_Estadual` | Contabilidade & Fiscal | sim (mestre) | 12 | 3 | Documento 172; D-N474 e D-N479 (Q172-1 a Q172-10) |
| `Cad_Iss_Df_Valor_Uniprofissional` | Contabilidade & Fiscal | sim (mestre) | 10 | 3 | Documento 172; D-N474 e D-N479 (Q172-1 a Q172-10) |
| `Mov_Exportacao_Declaracao` | Contabilidade & Fiscal | não | 15 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Valor_Agregado_Municipio` | Contabilidade & Fiscal | não | 8 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Documento_Dispositivo_Utilizado` | Contabilidade & Fiscal | não | 9 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Documento_Dispositivo_Cancelado` | Contabilidade & Fiscal | não | 4 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Dcta_Apuracao` | Contabilidade & Fiscal | não | 8 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Cad_Efd_Giaf_Campo` | Contabilidade & Fiscal | sim (mestre) | 13 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Efd_Giaf_Apuracao` | Contabilidade & Fiscal | não | 5 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Efd_Giaf_Valor` | Contabilidade & Fiscal | não | 5 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Ecf_Reducao_Z_Totalizador` | Contabilidade & Fiscal | não | 7 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Ecf_Reducao_Z_Totalizador_Item` | Contabilidade & Fiscal | não | 6 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Ecf_Reducao_Z_Analitico` | Contabilidade & Fiscal | não | 12 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Convenio115_Consolidacao` | Contabilidade & Fiscal | não | 11 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Convenio115_Consolidacao_Analitico` | Contabilidade & Fiscal | não | 14 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Convenio115_Consolidacao_Uf` | Contabilidade & Fiscal | não | 7 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Sat_Resumo_Observacao` | Contabilidade & Fiscal | não | 8 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Sat_Resumo_Ajuste` | Contabilidade & Fiscal | não | 10 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Documento_Arrecadacao` | Contabilidade & Fiscal | não | 11 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Fatura_Comercial` | Contabilidade & Fiscal | não | 7 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms` | Contabilidade & Fiscal | não | 7 | 4 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Saida_Combustivel_Transporte` | Contabilidade & Fiscal | não | 6 | 4 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Entrada_Item_Lote` | Contabilidade & Fiscal | não | 4 | 4 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Saida_Item_St_Informacao` | Contabilidade & Fiscal | não | 7 | 4 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Icms_St_Uf_Recolhimento` | Contabilidade & Fiscal | não | 6 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Bilhete_Passagem_Consolidado` | Contabilidade & Fiscal | não | 23 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Bilhete_Passagem_Cancelado` | Contabilidade & Fiscal | não | 3 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Bilhete_Passagem_Municipio` | Contabilidade & Fiscal | não | 8 | 3 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Mov_Nota_Fiscal_Saida_Terminal_Faturado` | Contabilidade & Fiscal | não | 8 | 4 | Documento 175; D-N480 (Q175-1 a Q175-9) |
| `Cad_Efd_1601_Regra_Uf` | Contabilidade & Fiscal | sim (mestre) | 12 | 3 | Documento 176; D-N481 a D-N484 (Q176-1 a Q176-11) |

(A coluna de campos conta o que está no modelo, inclusive identificador, versão e trio de vigência.)

#### 3.2 Campos novos em entidades existentes (43, em 22 entidades alteradas)

| Entidade | Módulo | Campos novos | Quais | Campos com tipo ou texto alterado |
|---|---|---|---|---|
| `Cad_Classe_Sistema` | Motores Transversais | 0 | — | Dominio |
| `Cad_Instituicao_Financeira` | Motores Transversais | 1 | ID_Participante | — |
| `Cad_Produto_Servico_Conversao_Unidade` | Motores Transversais | 1 | Codigo_Barras | — |
| `Mov_Nota_Fiscal_Entrada_Item` | Compras | 2 | Medicamento_Indicador_Base_Calculo, Medicamento_Tipo_Produto | Valor_Unitario_Liquido, Valor_Total_Liquido |
| `Mov_Inventario_Item` | Estoque | 2 | Texto_Complementar, ID_Conta_Contabil | — |
| `Mov_Estoque_Reclassificacao` | Estoque | 0 | — | Motivo_Reclassificacao |
| `Mov_Nota_Fiscal_Saida` | CRM & Vendas | 6 | Numero_Contador_Cupom_Fiscal, ID_Reducao_Z, ID_Tipo_Assinante, ID_Municipio_Origem_Servico, ID_Participante_Agencia, ID_Nota_Rmd | — |
| `Mov_Nota_Fiscal_Saida_Item` | CRM & Vendas | 6 | Indicador_Receita_Energia, ID_Participante_Receita_Terceiro, Quantidade_Cancelada, Medicamento_Indicador_Base_Calculo, Medicamento_Tipo_Produto, ID_Classe_Enquadramento_Ipi | Valor_Unitario_Liquido, Valor_Total_Liquido |
| `Mov_Titulo_Baixa` | Contas a Pagar/Receber | 3 | ID_Participante_Instituicao_Pagamento, ID_Participante_Intermediador, Classe_Incidencia_1601 | ID_Conta_Contabil |
| `Mov_Credito_Fiscal` | Contabilidade & Fiscal | 1 | ID_Icms_Codigo_Ajuste | Origem, ID_Participante_Cedente |
| `Mov_Credito_Fiscal_Aplicacao` | Contabilidade & Fiscal | 3 | ID_Efd_Codigo_Estadual_Tipo_Utilizacao, Numero_Documento_Baixa, Chave_Documento_Eletronico | — |
| `Cad_Filial_Perfil_Fiscal` | Contabilidade & Fiscal | 1 | Informa_Ordem_Producao_Bloco_K | — |
| `Mov_Nota_Fiscal_Saida_Item_Exportacao` | Contabilidade & Fiscal | 3 | ID_Exportacao_Declaracao, ID_Nota_Fiscal_Entrada, Numero_Memorando_Exportacao | — |
| `Mov_Cte` | Contabilidade & Fiscal | 4 | Numero_Despacho, ID_Tipo_Transporte_Carga, ID_Municipio_Coleta, ID_Municipio_Entrega | — |
| `Mov_Cte_Documento_Transportado` | Contabilidade & Fiscal | 2 | Quantidade_Volumes, Peso_Liquido_Kg | Peso_Kg |
| `Cad_Icms_Codigo_Ajuste` | Contabilidade & Fiscal | 3 | Situacao_Dado, ID_Instancia_Aprovacao, Alerta_Carga | Tipo_Apuracao, Natureza, Tabela_Origem, Indicador_Subapuracao |
| `Cad_Icms_Obrigacao_Recolher` | Contabilidade & Fiscal | 5 | ID_Natureza_Receita, Forma_Recolhimento, Situacao_Dado, ID_Instancia_Aprovacao, Alerta_Carga | ID_Estado, ID_Obrigacao_Recolher, Codigo_Receita |
| `Mov_Apuracao_Informacao_Adicional` | Contabilidade & Fiscal | 0 | — | ID_Codigo_Informacao_Adicional |
| `Mov_Icms_St_Complemento_Devolucao_Saida` | Contabilidade & Fiscal | 0 | — | ID_Motivo_Restituicao_Complemento |
| `Mov_Icms_St_Complemento_Saida` | Contabilidade & Fiscal | 0 | — | ID_Motivo_Restituicao_Complemento |
| `Mov_Icms_St_Complemento_Saida_Entrada` | Contabilidade & Fiscal | 0 | — | ID_Motivo_Restituicao_Complemento |
| `Cad_Utilidade_Classificacao_Efd` | Contabilidade & Fiscal | 0 | — | Campo_Efd_Destino |

#### 3.3 Domínios e valores novos

- **9 domínios novos** em `Cad_Classe_Sistema.Dominio`, todos abertos (143 valores): `natureza_receita_icms_uf` (19), `classe_enquadramento_ipi` (31), `selo_controle_ipi` (50), `classificacao_contribuinte_ipi` (10) e `tipo_documento_iss_df` (8), do documento 172; `tipo_dispositivo_documento_fiscal` (6), `tipo_transporte_carga_efd` (7), `tipo_assinante_comunicacao_efd` (6) e `tipo_servico_terminal_efd` (6), do documento 175. Os de IPI entram como catálogo, sem uso até o contador dizer onde se aplicam (Q172-C7).
- **2 domínios que saem:** `codigo_informacao_adicional_apuracao_icms` e `motivo_restituicao_complemento_icms_st`.
- **Valores novos em domínios existentes (carga, sem mudança de estrutura):** `modulo_fiscal_opcional` ganha 13 habilitações por empresa (nenhuma ligada por padrão; o C165 só para distribuidora, refinaria e revendedora) e `bloco_destino_baixa` ganha `efd_1601`.
- **Valores de enumeração novos em campos:** `Mov_Credito_Fiscal.Origem` (`transferencia_icms_recebida`) e `Mov_Estoque_Reclassificacao.Motivo_Reclassificacao` (`deterioracao`, `obsolescencia_reaproveitamento`, `estoque_por_cliente` e `aglutinacao_insumo`).

#### 3.4 Textos corrigidos (sem campo)

1. **Valor líquido da NT 2026.008** (`Valor_Total_Liquido` e `Valor_Unitario_Liquido` das notas de saída e de entrada): **não entra na EFD**, que usa o bruto (FAQ 19.2 e 19.3); IBS, CBS e IS não são apurados na EFD (19.1).
2. **Identidade de `Cad_Icms_Obrigacao_Recolher`:** UF mais código de receita mais início da vigência; a obrigação nacional sai da identidade e fica opcional, porque o arquivo do validador não a traz.
3. **`Cad_Icms_Codigo_Ajuste`:** a apuração e a natureza vêm do 3º e do 4º caractere do código; a conferência da Q172-C2 está no texto de `Indicador_Subapuracao` (o 4º caractere vai de 0 a 5 e 9 nas 10.626 linhas de UF, e não "de 3 a 8").
4. **`Mov_Titulo_Baixa.ID_Conta_Contabil`:** a filial titular da conta bancária informa o 1601 (D-N484).
5. **C130 e K275:** a correção do C130 (só saída; D-N487) e o "decidido: não preencher" do K275 (D-N483) constam nos documentos 14 e 38.

#### 3.5 Cargas (pacote `Carga32`)

| Pasta | Conteúdo |
|---|---|
| `01-validador-doc172` | Do validador (197 arquivos, 42.679 linhas lidas, a versão mais nova de cada tabela): ajustes de ICMS (10,670 linhas, 13 delas de IPI), ajustes de benefício (3,376), informação adicional (6,831), códigos de receita (2,162), listas estaduais (1,247, já com a tabela 4.4.6), ISS do DF (4), o registro dos 197 arquivos (versão, linhas, hash SHA-256 e codificação), os tipos de tabela, a ligação de países por nome, o relatório de avisos e as 7 linhas de teste não carregadas |
| `02-lacunas-doc175` | 36 campos da GIAF de Pernambuco e 23 linhas do mapa de classificação da NF3e |
| `03-faq-doc176` | 7 linhas da regra do 1601 por UF e, em texto, a regra de `Cad_Tipo_Baixa_Bloco`, do perfil fiscal e dos motivos de reclassificação |
| `04-dominios` | 157 valores de `Cad_Classe_Sistema` (9 domínios novos, 13 habilitações e `efd_1601`) |

Total: 24,513 linhas (sem o registro dos arquivos, o relatório e a ligação de países). **Avisos da carga** (nunca bloqueiam; o texto vai como veio): vigência de um dia em 1,057 linhas, aspas ou tabulação no texto em 1,690, espaço sobrando em 825 e um texto truncado na fonte (sem a primeira letra). A ligação de países por nome dá 247 pares, 4 só no Bacen e 13 só no Siscomex: é conferência, não carga. **Sem carga:** as 7 linhas de teste, o vínculo entre ajuste de benefício e ajuste da apuração (só por pessoa), a classificação da NFGás e tudo o que depende do documento 177. Como o `Carga31`, é uma **extração direta**: a conversão de nomes de coluna para os campos fica para o script de carga da equipe.

### 4. O que ficou de fora

| Item | Por que ficou | Onde está |
|---|---|---|
| **Documento 158** (B3: compras governamentais e Zona Franca de Manaus) | Q158-1 a Q158-13 sem resposta | Documento 38, seção 1.20 |
| **Documento 177** (transação de cartão e as sete datas) | Q177-1 a Q177-5 sem resposta; muda a leitura do 1601 de cartão (`Data_Autorizacao` no lugar da `dPag`) | Documento 38, seção 1.23 |
| **Bloco 1 de combustíveis e usina** (1300 a 1391, com o C171) | Você pediu um bloco próprio (Q167-6) | Documento 38, seção 1.13 |
| **Tabela de cClass da NFGás** | Sem a tabela; a carga fica vazia, com aviso do Motor | Documento 38, seção 1.21 |
| **Indicador de atividade rural (Q93-6)** | O desenho como linha do catálogo ainda não foi escrito | Documento 38, seção 0 |
| **Perguntas ao contador** (Q172-C2 a C9, Q175-C1 a C8 e Q176-C8) e à equipe (seções 3.11, 3.13 e 3.14) | Sem resposta; o desenho entrou com a leitura provisória de cada uma | Documento 38, seções 2.15, 2.17, 2.18, 3.11, 3.13 e 3.14 |
| **Fórmulas de 2024 da ECF (Q152-4)** | A planilha do leiaute 11 continua fora do meu ambiente; **reenvie** | Documento 38, seção 0 |
| **Desenhos 159 e 160** | Ainda não escritos | Fila de desenho |

### 5. Pontos de atenção

- **A onda 0 tem 177 entidades** (eram 177), 1,806 campos e 400 chaves estrangeiras; a **onda 3 tem 551 entidades** (eram 524), 6,624 campos e 1,610 chaves; a **onda 4 tem 123** (eram 118), por causa de cinco entidades de nota fiscal que exigem a nota de entrada.
- **A natureza do código de receita** (seção 2, item 4) é a leitura mais fraca desta carga: a lista de palavras é reconstruída, e a contagem não bate com a do documento 172. Se você preferir carga vazia, é só descartar a coluna.
- **Tabela de cada arquivo do Guia** (`Cad_Tabela_Oficial`): a ligação de cada um dos 197 arquivos a uma tabela do Guia é leitura minha, a confirmar pelo contador (C1 a C3).
- **Avisos do Motor** (18): registrados, não programados; a equipe decide quando.
- **Documentos de desenho 167, 168 e 176** não foram reescritos para as correções de texto (K275 e C130); valem as decisões dos documentos 14 e 38.
- **Documentos 172, 175, 176 e este relatório** seguem só em Word (o Projeto está cheio). O que entrou no dicionário está nos documentos 01, 03, 04, 05, 08 e 10; os documentos 14, 29, 31 e 38 foram atualizados no Projeto, e o modelo ER em Word foi regerado.
- **Numeração.** O número 177 continua com as Q177-1 a Q177-5 abertas; o 158, com as Q158-1 a Q158-13.

### 6. Como conferi

- **Dicionário:** comparei o modelo antes e depois. Entraram exatamente 32 entidades (290 campos no modelo), 43 campos novos em 22 entidades existentes e nenhum removido; nenhuma entidade mudou de módulo. As entidades novas são 4 do documento 172, 27 do 175 e 1 do 176.
- **Auditoria:** a primeira passada achou **1 ponto**: F1 (`Mov_Nota_Fiscal_Fatura_Comercial`, filha de pai genérico que ninguém aponta; aceita na lista, como as demais). Fechou com **0 achados em aberto**; nenhuma das outras 31 entidades novas ficou isolada.
- **DDL:** gerado nos dois dialetos (1.324 tabelas, 3.458 chaves estrangeiras, 3.546 índices e 10.266 comentários). No PostgreSQL 16 tudo rodou numa instância nova, sem erro, e as contagens do banco (tabelas, chaves estrangeiras e comentários) batem com as do gerador.
- **T-SQL:** 18.595 comandos lidos por analisador de sintaxe (sqlglot), sem erro; o aumento de 549 comandos é exatamente 38 tabelas, 105 chaves estrangeiras, 105 índices e 301 comentários. **Não equivale a executar num SQL Server.**
- **Modelo ER em Word:** regerado para os 14 módulos.
- **Carga32:** gerada por script a partir dos 197 arquivos do validador (cada arquivo com versão, hash e codificação registrados) e dos anexos dos documentos 175 e 176. As quantidades batem com as do documento 172 (3.383 de benefício menos 7 de teste; 6.831 de informação adicional; 2.162 de receita; 1.226 mais 21 de listas estaduais).
- **Limites:** nada foi validado pelo contador. A natureza do código de receita, a ligação dos arquivos às tabelas do Guia, a vigência de partida de parte das cargas e as leituras de "Sim" da seção 2 são minhas.

## Revisão 33: documento 182

*Origem: documento 182 (`182-Consolidacao-Revisao-33`), título original: Consolidação da Revisão 33 — Documento 182.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 06/11/2026. Você não escolheu escopo; apliquei **só o que você aprovou e ainda não estava no dicionário**: o bônus de adimplência da CSLL na baixa do título (documentos 180 e 181; D-N491 e D-N492).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 32 | Revisão 33 | Diferença |
|---|---|---|---|
| Entidades | 1.107 | 1.107 | 0 |
| Campos | 12.404 | 12.406 | +2 |
| Campos de referência (FK) | 3.241 | 3.242 | +1 |
| Entidades mestres | 217 | 217 | 0 |
| Referências genéricas | 61 | 61 | 0 |
| Tabelas físicas (DDL) | 1.324 | 1.324 | 0 |
| Chaves estrangeiras (DDL) | 3.458 | 3.459 | +1 |
| Índices (DDL) | 3.546 | 3.547 | +1 |
| Comentários (DDL) | 10.266 | 10.268 | +2 |
| Entidades com FK que espera a onda de destino | 75 | 75 | 0 |

Sem entidade nova e sem carga nova.

### 2. O que entrou

| Onde | Mudança |
|---|---|
| `Mov_Bonus_Adimplencia_Csll` (documento 10) | **+2 campos**, ambos opcionais: `ID_Baixa` (referência a `Mov_Titulo_Baixa`: a baixa em que o desconto da CSLL foi dado) e `Valor_Desconto_Na_Baixa` (cópia do `Valor_Desconto` da baixa; é o valor que a ECF usa). A descrição de `Situacao` diz agora o que são calculado, confirmado e perdido, e a de `Pago_A_Vista_Ate_Vencimento` diz que vem da baixa ligada. |
| `Mov_Titulo_Baixa.Valor_Desconto` (documento 8) | Só texto: na baixa de título de guia de CSLL com bônus, a guia entra pelo valor total, `Valor_Baixado` é o valor total do título, este campo guarda o desconto e o dinheiro que saiu é `Valor_Financeiro`. |
| Texto da entidade no documento 10 | A Q140-5 passa a "respondida para o ERP" (cada apuração calcula o seu bônus; guia pelo valor total; desconto na baixa; estimativas abatem o valor total da guia no ajuste anual; `Vale_Estimativa_Mensal` não é criado). |

**Exemplo (documento 181):** guia de R$ 500.000,00, bônus de R$ 10.000,00. Na baixa: `Valor_Baixado` de R$ 500.000,00, `Valor_Desconto` de R$ 10.000,00 e dinheiro de R$ 490.000,00. O bônus liga à baixa, copia o desconto e fica à disposição da ECF.

**Três avisos do Motor** (sem bloqueio) ficam **registrados e ainda não programados**: baixa de título de CSLL com desconto e sem bônus previsto; bônus calculado e baixa sem desconto até o vencimento (situação `perdido`); desconto da baixa diferente do calculado.

### 3. O que ficou de fora

- **Documento 158** (B3: compras governamentais e Zona Franca de Manaus e áreas de livre comércio): Q158-1 a Q158-13 sem resposta.
- **Documento 177** (transação de cartão e as sete datas): Q177-1 a Q177-5 sem resposta.
- **Documentos 179 e 180**: não são desenho do dicionário (a consulta à Receita e o detalhe das perguntas).
- **Indicador de atividade rural** (Q93-6): o desenho da linha do catálogo de parâmetros ainda não foi feito.

### 4. Como conferi

| Conferência | Resultado |
|---|---|
| Auditoria sobre os Markdown regerados | 0 achados em aberto |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.324 tabelas e 3.459 chaves estrangeiras; as colunas `id_baixa` e `valor_desconto_na_baixa` existem em `mov_bonus_adimplencia_csll` |
| T-SQL (analisador sqlglot, oito arquivos) | Lido sem erro; o aumento é de 4 comandos (1 chave estrangeira, 1 índice e 2 comentários). **Não equivale a executar num SQL Server.** |
| Modelo entidade-relacional | Regerado (15 arquivos) |

### 5. O que continua aberto

- **Q140-6 (contador):** conta do bônus, exclusão na Parte A do e-LALUR, presumido e PIS/Cofins, momento do reconhecimento e linha da ECF. O ERP não lança o bônus até ele responder (Q180-2).
- **Receita:** Q140-5b, 5d e 5e, na pergunta 26 do documento 179 (que também precisa da sua decisão: Q179-1 a Q179-3).
- **Você:** Q180-3 (o texto do art. 41 da LC 225 ou o ato da Receita), Q158-1 a Q158-13, Q177-1 a Q177-5, a tabela de cClass da NFGás, a planilha do leiaute 11 (Q152-4) e os textos da Portaria MF 3.074/2026 e da conjunta MF/CGIBS 14/2026.
- **Fila de desenho:** documento 159 (43 artigos da LC 227 e os mal extraídos) e documento 160 (parâmetros das outras obrigações).

### 6. Limites

- O texto da LC 225 e a planilha da ECF não estão no meu ambiente; o uso do desconto na ECF depende da Q140-6 e da resposta da Receita.
- A leitura "baixar pelo valor pago = `Valor_Baixado` é o valor total do título" é a da Q181-1, que você aprovou ao seguir a recomendação.
- O Project continua acima do limite de tamanho: nele só os documentos 14, 29, 31 e 38 são substituídos; os documentos 8 e 10 do dicionário seguem na versão da revisão 32 no Project e estão atualizados nos Word desta entrega.

## Revisão 34: documento 186

*Origem: documento 186 (`186-Consolidacao-Revisao-34`), título original: Consolidação da Revisão 34 — Documento 186.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 09/11/2026. Você não escolheu escopo; apliquei **tudo o que você aprovou e ainda não estava no dicionário**: o B3 (documento 158, D-N478), a transação de cartão (documento 177, D-N485), o núcleo da ECD (documento 183, D-N495), o desenho do documento 184 (D-N496 e D-N498) e a carga de cClass da NFGás (Q184-14).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 33 | Revisão 34 | Diferença |
|---|---|---|---|
| Entidades | 1.107 | 1.135 | +28 |
| Campos | 12.406 | 12.739 | +333 |
| Campos de referência (FK) | 3.242 | 3.337 | +95 |
| Entidades mestres | 217 | 224 | +7 |
| Referências genéricas | 61 | 61 | 0 |
| Domínios de `Cad_Classe_Sistema` | 334 | 340 | +6 |
| Tabelas físicas (DDL) | 1.324 | 1.359 | +35 |
| Chaves estrangeiras (DDL) | 3.459 | 3.561 | +102 |
| Índices (DDL) | 3.547 | 3.652 | +105 |
| Comentários (DDL) | 10.268 | 10.561 | +293 |
| Comandos do T-SQL | 18.599 | 19.134 | +535 |
| Entidades com FK que espera a onda de destino | 75 | 79 | +4 |

**28 entidades novas** (312 campos) e **14 existentes alteradas** (21 campos novos), distribuídas assim:

| Documento | Entidades novas | Campos nelas | Campos novos em existentes | Entidades existentes alteradas |
|---|---|---|---|---|
| 183 (núcleo da ECD) | 2 | 25 | 3 | 4 (3 com campo novo e `Cad_Participante_Inscricao`, com 5 valores novos) |
| 184 (moeda funcional, subcontas, plano, histórico, relacionamento, bloco K) | 15 | 118 | 5 | 2 |
| 177 (transação de cartão) | 1 | 14 | 2 | 2 |
| 158 (B3: compras governamentais, ZFM e ALC) | 10 | 155 | 9 | 4 (mais o texto do calendário, só no documento 10) |
| cClass da NFGás (Q184-14) | 0 | 0 | 2 | 1 |
| Domínios e habilitações | 0 | 0 | 0 | 1 (`Cad_Classe_Sistema`) |
| **Total** | **28** | **312** | **21** | **14** |

Os 25 campos do documento 183 incluem os 4 que o documento 184 acrescenta a `Mov_Ecd_Periodo`: a entidade entrou com **20 campos**, e não com 16. Os 118 do documento 184 são só das suas 15 entidades. O DDL tem 7 tabelas a mais pelos 7 mestres novos (identidade e versão).

### 2. O que entrou, por documento

#### 2.1 Documento 183 e documento 184 (ECD, leiaute 9)

| Onde | Mudança |
|---|---|
| `Mov_Ecd_Periodo` (20 campos) | A identificação da ECD de um arquivo (forma de escrituração, número de ordem, natureza do livro, situação no início do período, encerramento do exercício, arquivamentos, grande porte, tipo da ECD, moeda funcional, descentralizada, plano referencial, motivo e termo da substituição) **mais** `ID_Plano_Empresa`, `Indicador_Mudanca_Plano_Contas`, `ID_Ecd_Periodo_Anterior` e `Indicador_Escrituracao_Consolidada`, que o documento 184 pediu. |
| `Mov_Ecd_Documento_Complementar` (5) | Os arquivos do J800. |
| `Cad_Empresa_Responsavel`, `Cad_Conta_Contabil_Referencial`, `Cad_Estrutura_Demonstrativo_Linha` | `Codigo_Cvm_Auditor`, `ID_Valor_Centro_Custo` e `Referencia_Nota_Explicativa`. |
| `Cad_Participante_Inscricao.Tipo_Inscricao` | Cinco valores: `bacen`, `susep`, `cvm`, `antt` e `tse`. |
| Moeda funcional | `Mov_Saldo_Contabil_Base` (9 campos) e três campos em `Mov_Lancamento`: `Valor_Moeda_Nacional`, `Valor_Funcional_Em_Reais` e `Taxa_Conversao_Reais`. |
| Subcontas e razão auxiliar | `Cad_Subconta_Contabil` (mestre, 9), `Mov_Agio_Composicao` (7), `Mov_Item_Subconta` (11) e `Mov_Subconta_Movimento` (12). O AVP só se registra, sem cálculo. |
| Plano de contas | `Cad_Plano_Contas_De_Para` (10, o I157) e `Finalidade` {individual, consolidado} em `Cad_Plano_de_Contas`. |
| Histórico e relacionamento | `Cad_Historico_Padrao` (mestre, 8) e `ID_Historico_Padrao` em `Mov_Lancamento` (o `Historico` passa a ser o complemento); `Cad_Participante_Relacionamento` (mestre, 8; a vigência da versão é o período do relacionamento). |
| Bloco K | `Cad_Conta_Consolidada_Mapa` (mestre, 9) e seis entidades de movimento: `Mov_Ecd_Consolidacao_Empresa` (9), `_Evento` (5), `_Evento_Participante` (5), `_Saldo` (6), `_Saldo_Parte` (4) e `_Eliminacao` (6). |
| Habilitação por empresa | Três valores novos em `modulo_fiscal_opcional`: `ecd_moeda_funcional`, `ecd_subcontas_ras` e `ecd_consolidada`. Sem lista de empresas (Q184-3, 5 e 11): a opção fica pronta para quando for preciso. |

#### 2.2 Documento 177 (cartão)

`Mov_Transacao_Cartao` (14 campos, sem vigência) e `ID_Transacao_Cartao` (opcional) em `Mov_Nota_Fiscal_Saida_Pagamento` e em `Mov_Titulo_Baixa`. A data prevista de repasse é o vencimento do título da parcela e a de crédito é a da baixa; nenhuma ganha campo. O 1601 de cartão usa `Data_Autorizacao` e `Valor_Bruto`.

#### 2.3 Documento 158 (B3)

| Onde | Mudança |
|---|---|
| Compras governamentais | `Cad_Regra_Compra_Governamental` (mestre, 22 campos); em `Mov_Nota_Fiscal_Saida_Compra_Governamental`, `ID_Regra_Compra_Governamental`, `Indicador_Aquisicao_Presencial` e `Indicador_Dispensa_Licitacao`, e o texto de `Percentual_Redutor` (art. 472, e não 473). |
| ZFM e ALC, cadastro | `Cad_Area_Incentivada` (mestre, 14), `Cad_Area_Incentivada_Municipio` (10), `Cad_Habilitacao_Suframa` (13), `Cad_Habilitacao_Suframa_Produto` (11), `Mov_Habilitacao_Suframa_Ocorrencia` (11) e `Cad_Zfm_Alc_Regra` (mestre, 27). |
| ZFM e ALC, operação | `Mov_Zfm_Alc_Internamento` (16), `Mov_Zfm_Alc_Importacao_Suspensao` (19) e `Mov_Zfm_Credito_Ibs_Periodo` (12). |
| `Mov_Credito_Presumido_Zfm` | +6 campos (`ID_Nota_Fiscal_Entrada_Item`, `Origem_Credito`, `ID_Zfm_Alc_Regra`, `ID_Habilitacao`, `ID_Credito`, `ID_Zfm_Credito_Ibs_Periodo`); `ID_Apuracao_Origem`, `Percentual_Credito_Cbs` e `ID_Calendario` passam a opcionais; texto de `Tipo_Area` e `Percentual_Credito_Ibs` corrigido. |
| `Mov_Credito_Fiscal`, `Cad_Habilitacao_Regime_Especial` | Valor `presumido_zfm_alc` em `Origem`; texto de `ID_Participante_Titular`. |
| `Cad_Calendario_Transicao` | Parâmetro `redutor_compras_governamentais` (sem linhas até a resolução do Senado) e texto do `percentual_credito_zfm`: o fator de 2029 a 2032 vale só para os créditos dos arts. 447, 449 e 465. |

#### 2.4 cClass da NFGás (Q184-14)

`Cad_Utilidade_Classificacao_Efd` ganha `Cbs_Zero_Zfm_Alc` e `Fatura_Agregadora` (booleanos, opcionais), e o domínio `classificacao_item_nfgas` recebe os 46 códigos.

### 3. Cargas de partida (todas provisórias até o contador validar)

| Carga | Linhas | Observação |
|---|---|---|
| `Cad_Regra_Compra_Governamental` | 42 | 6 tipos de ente em 7 janelas, pelo art. 372 da LC 214 |
| `Cad_Area_Incentivada` | 7 | ZFM e seis ALC; fim dos benefícios em 31/12/2073 (provisório) |
| `Cad_Area_Incentivada_Municipio` | 12 | Município por nome e UF; o `ID_Municipio` sai de `Cad_Municipio` |
| `Cad_Zfm_Alc_Regra` | 23 | 15 da ZFM e 8 das ALC |
| `Cad_Classe_Sistema` (valores novos) | 128 | Seis domínios novos (10 + 25 + 11 + 7 + 6 + 10 valores), valores novos em quatro domínios existentes (1 + 1 + 1 + 7), três habilitações e os 46 códigos de cClass da NFGás |
| `Cad_Utilidade_Classificacao_Efd` (NFGás) | 8 | Mapa do grupo para o campo do C500; inferência minha, o contador valida (Q184-C3) |

Total: **220 linhas em 8 arquivos** (pasta `Carga34`). Ficam sem carga: `redutor_compras_governamentais` (aguarda a resolução do Senado), `zfm_alc_bens_excluidos` (lista de NCM do contador) e os cadastros de habilitação da Suframa (do usuário).

### 4. Leituras minhas que aguardam a sua confirmação

1. **"Consolidar" foi lido como "tudo o que você aprovou e não estava no dicionário"**: documentos 158, 177, 183 (núcleo) e 184 e a carga de cClass. O **documento 185** (IN RFB 2.316/2026) **não entrou**: as Q185-1 a Q185-4 seguem sem resposta.
2. **`IND_MUDANC_PC` e `IND_ESC_CONS` viraram campo.** O documento 183 dizia que não viravam; o documento 184, que você aprovou inteiro, os acrescenta. Valeu o 184.
3. **`Indicador_Escrituracao_Descentralizada`** ficou como "informado pelo usuário, sem valor oculto". O texto do documento 183 dizia "falso até a Q183-8", mas a sua resposta à Q183-8 trata do bloco K, e não da descentralizada.
4. **cClass da NFGás:** a continuidade (0 a 3) e as marcas do grupo (valor deduzido, CBS zero, fatura agregadora) **vão no texto da descrição** de cada um dos 46 códigos, porque você aprovou "o indicador como atributo do código" e não há campo para ele. Os grupos 030, 060 e 073 ficam **sem linha** em `Cad_Utilidade_Classificacao_Efd` (a tabela não diz para que campo do C500 vão), então `Fatura_Agregadora` é falso em todas as 8 linhas carregadas e a marca do 060 só consta no texto do código; o Motor avisa.
5. **`Permite_Ressarcimento` = falso em todas as 23 linhas** de `Cad_Zfm_Alc_Regra`, inclusive nas que não são crédito presumido, porque o campo é obrigatório e só o crédito presumido o tem em questão (Decreto 12.955, arts. 533 e 540). Os prazos (120 e 210 dias; 48 meses e 180 dias; 60 meses) seguem o Anexo A.5 do documento 158.
6. **Início de vigência das áreas, dos municípios e das regras da ZFM e ALC fica vazio** na carga ("o contador define"): a lei não fixa um início que eu possa copiar sem inventar. As regras de compra governamental levam as datas das janelas do art. 372.
7. **Os rótulos** dos domínios `tipo_documento_ecd`, `motivo_substituicao_ecd`, `plano_referencial_ecd` e `relacionamento_ecd` vêm do manual da ECD e do documento 184; os da `natureza_subconta_ecd`, da tabela do I053, com a conta principal e o fundamento legal no texto.
8. **`ID_Plano_Empresa` é obrigatório em `Mov_Ecd_Periodo`**: toda ECD tem um plano de contas no período.
9. **Os avisos do Motor continuam registrados e não programados**: 12 do documento 183, 8 novos e os já citados do 184 (seção 9), 3 do 177 e os critérios do 158 (7 valores de `campo_criterio_regra`). O texto das regras está no anexo da seção 47 do documento 10.

### 5. Como conferi

| Conferência | Resultado |
|---|---|
| Contagem de entidades e campos contra o previsto nos documentos | 28 entidades e 312 campos novos (25 + 118 + 14 + 155) e 21 campos novos em existentes: **12.739** campos e **3.337** referências, como previsto (o documento 184 previa 12.557 e 3.295 só com 183 e 184; somando 158, 177 e a cClass, 12.739 e 3.337) |
| Auditoria sobre os Markdown regerados | 0 achados em aberto |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.359 tabelas, 3.561 chaves estrangeiras e 10.561 comentários; as colunas novas existem em `mov_lancamento` e em `mov_transacao_cartao` |
| T-SQL (analisador sqlglot, oito arquivos) | Lido sem erro; 19.134 comandos. **Não equivale a executar num SQL Server.** |
| Ondas | 27 entidades novas na onda 3 e 1 na onda 4 (`Mov_Zfm_Alc_Internamento`, que exige a nota de saída); 4 chaves opcionais novas esperam a onda de destino |
| Modelo entidade-relacional | Regerado (15 arquivos) |

### 6. O que continua aberto

- **Você:** Q185-1 a Q185-4 (documento 185), Q179-1 a Q179-3, a planilha do leiaute 11 (Q152-4), o ato do Confia e o texto do art. 41 da LC 225 (Q180-3), e os textos da Portaria MF 3.074/2026 e da conjunta MF/CGIBS 14/2026.
- **Contador:** Q184-C1 a C3 (AVP e conversão cambial, listas, mapa de grupos da NFGás), Q183-C1, Q185-C1, Q158-C* (entre elas a lista de NCM excluídos) e Q140-6.
- **Receita:** Q140-5b, 5d e 5e (pergunta 26 do documento 179).
- **Fila de desenho:** documento 159 (43 artigos da LC 227 e os mal extraídos) e documento 160 (parâmetros das outras obrigações).
- **Indicador de atividade rural** (Q93-6): o desenho da linha do catálogo de parâmetros ainda não foi feito.

### 7. Limites

- A tabela de cClass não traz a fonte (ato ou nota técnica) e o mapa dos grupos para o C500 é inferência minha.
- O texto da LC 225 e a planilha da ECF seguem fora do meu ambiente.
- O Project continua acima do limite de tamanho: nele só os documentos 14, 29, 31 e 38 são substituídos; os documentos 1, 8 e 10 do dicionário seguem na versão anterior no Project e estão atualizados nos Word desta entrega.

## Revisão 35: documento 195

*Origem: documento 195 (`195-Consolidacao-Revisao-35`), título original: Consolidação da Revisão 35 — Documento 195.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 09/11/2026. Você não escolheu escopo; apliquei **tudo o que você aprovou e ainda não estava no dicionário** depois da revisão 34: os documentos 185 e 187 (D-N500 e D-N516), os limites da ECF (D-N504 e D-N507), a origem XML da entrada (D-N506 e D-N510), os documentos 189 e 190 (D-N513), o documento 191 (D-N515) e o documento 192 (D-N519).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 34 | Revisão 35 | Diferença |
|---|---|---|---|
| Entidades | 1.135 | 1.138 | +3 |
| Campos | 12.739 | 12.769 | +30 |
| Campos de referência (FK) | 3.337 | 3.345 | +8 |
| Entidades mestres | 224 | 224 | 0 |
| Referências genéricas | 61 | 61 | 0 |
| Domínios de `Cad_Classe_Sistema` | 340 | 344 | +4 |
| Tabelas físicas (DDL) | 1.359 | 1.362 | +3 |
| Chaves estrangeiras (DDL) | 3.561 | 3.569 | +8 |
| Índices (DDL) | 3.652 | 3.660 | +8 |
| Comentários (DDL) | 10.561 | 10.587 | +26 |
| Comandos do T-SQL | 19.134 | 19.179 | +45 |
| Entidades com FK que espera a onda de destino | 79 | 79 | 0 |

**3 entidades novas** (23 campos) e **8 existentes alteradas** (7 campos novos em 4 delas; as outras 4 só mudam em valor de domínio ou em texto de descrição), distribuídas assim:

| Documento | Entidades novas | Campos nelas | Campos novos em existentes |
|---|---|---|---|
| 185 e 187 (ciência do indício de infração) | 1 (`Mov_Ciencia_Indicio_Infracao`) | 9 | 0 |
| 189 (situação cadastral e art. 51 da IN 2.119; suspensão do IPI) | 0 | 0 | 3 |
| 190 (motivos da suspensão do CNPJ) | 1 (`Cad_Participante_Situacao_Cnpj_Motivo`) | 4 | 0 |
| 191 (Confia, REIDI e liga e desliga do IPI) | 0 | 0 | 3 |
| 192 (registro 0000 da ECF) | 1 (`Mov_Ecf_Periodo`) | 10 | 0 |
| Q188-5 (origem XML da entrada) | 0 | 0 | 1 |
| Q188-3 e Q188-4 (Y520 e `IND_ATIV_EXT`) | 0 | 0 | 0 |
| **Total** | **3** | **23** | **7** |

As oito existentes alteradas são `Cad_Classe_Sistema` (4 domínios novos), `Cad_Participante_Situacao_Cnpj` (+2), `Mov_Documento_Fiscal` (+2), `Cad_Habilitacao_Regime_Especial` (+1), `Cad_Empresa_Programa_Conformidade` (+2), `Mov_Ecf_Y520_Linha` (valor `abaixo_do_limite`), `Cad_Ecf_Parametro` (texto) e `Mov_Escrituracao_Arquivo` (texto). O DDL não tem tabela a mais por mestre: nenhuma das três entidades novas tem vigência.

### 2. O que entrou, por documento

#### 2.1 Documentos 185 e 187: ciência do indício e avisos do Confia e do Sintonia

- **`Mov_Ciencia_Indicio_Infracao`** (9 campos): o selo (`ID_Empresa_Programa`, Confia ou Sintonia), `Data_Ciencia`, `Data_Limite_Regularizacao` (digitada, o ERP não conta os 60 dias), `Situacao`, `Numero_Processo`, os dois campos padrão de dado provisório e `Observacao`. Padrão de `Mov_Condicao_Devedor_Contumaz`; o ERP só registra.
- **Cinco classificações do Sintonia** (A+, A, B, C e D, com a faixa da nota no texto) na carga de `classificacao_programa_conformidade`, provisórias.
- **Avisos do Motor, sem programar** (Q185-1, Q185-3, Q187-1 e Q187-2): sem bônus em estimativa mensal, para o Confia e o Sintonia; o selo do Sintonia vale até o fim do mês do cancelamento ou da expiração; readmissão no Confia antes de 2 anos da exclusão; indicadores do Sintonia como nota estimada por mês. A regra do bônus do Confia segue a **correção da Q191-3** (acaba no período de apuração do ADE de exclusão).
- A vigência dos selos em 09/04/2026 (art. 58, I) confirma a data da carga de `Cad_Parametro_Bonus_Adimplencia`, que era "pela minha conta" (registrado em regra de texto da carga).

#### 2.2 Documentos 189, 190 e 191: CNPJ, IPI, Confia e REIDI

- **Situação cadastral (Q189-1):** as cinco do art. 9º da IN 2.119 (ativa, suspensa, inapta, baixada, nula) carregadas, e a descrição de `ID_Situacao_Cadastral` deixa de dizer "a conferir".
- **Art. 51 da IN 2.119 (Q189-2):** `Numero_Ato_Declaratorio` e `Data_Inicio_Efeito_Inidoneidade` em `Cad_Participante_Situacao_Cnpj`; `Situacao_Idoneidade_Federal` em `Mov_Documento_Fiscal` (idôneo, inidôneo pelo art. 51 e comprovado pagamento e recebimento). A regra da CBS e do IBS (`Situacao_Idoneidade`) não muda. O IRRF do § 6º fica só como aviso (C216).
- **Suspensão do IPI (Q189-3, com o ajuste da Q191-1):** 2 valores em `tipo_regime_especial_federal`, 3 em `situacao_suspensao_regime_especial`, o valor `autopecas_lei_10485` em `tipo_lista_legal` (no lugar de `ipi_suspensao_lei_10485`), duas descrições e os 4 avisos; e o **liga e desliga do IPI** pelos valores `ipi_suspensao` e `ipi_apuracao` de `modulo_fiscal_opcional`, por empresa e filial, a partir de uma data (nenhum ligado por padrão).
- **Repetro-Industrialização (Q189-4):** continua gancho; o desenho futuro está no texto do documento 01.
- **Motivos da suspensão do CNPJ (Q190-1):** `Cad_Participante_Situacao_Cnpj_Motivo` (4 campos) e os 24 motivos do Anexo I da IN 2.333 em `motivo_suspensao_cnpj`, provisórios, com vigência a partir de 10/07/2026.
- **Lista da Lei 10.485 (Q190-3):** 66 linhas (51 do Anexo I e 15 do Anexo II), vigência inicial 01/11/2002, provisórias, sem alíquota.
- **Fora do ERP (Q190-2, Q190-4 e Q190-5):** Anexo II da IN 2.333, Anexo Único da IN 2.324, carteira do Confia e retenção do art. 3º, § 3º, da Lei 10.485 (esta, com o contador, C219).
- **Confia e REIDI (documento 191):** `Data_Ato_Admissao` e `Data_Fato_Exclusao` em `Cad_Empresa_Programa_Conformidade`; `Data_Ato_Exclusao` passa a ser a publicação do ADE; 4 motivos de exclusão novos; o valor `plano_regularizacao_confia`; `Data_Conclusao_Projeto` na habilitação do REIDI; a descrição de `ID_Empresa` passa a "admitida"; avisos de 12 meses, 60 dias, devedor contumaz com Confia admitido e 30 dias do REIDI.

#### 2.3 Documento 192: registro 0000 da ECF

- **`Mov_Ecf_Periodo`** (10 campos, uma linha por arquivo, sem vigência): situação de início, situação especial e data, percentual do patrimônio remanescente na cisão, `Tipo_Ecf`, evento da SCP, mudança de forma de tributação e `Hash_Ecf_Anterior`.
- **Três domínios** (`ecf_situacao_inicio_periodo`, `ecf_situacao_especial` e `ecf_evento_scp`) com 21 valores provisórios, o número do manual como código.
- Os campos genéricos de situação especial de `Mov_Escrituracao_Arquivo` ficam **vazios na ECF** (descrição), e o prazo lê `Data_Situacao_Especial`; os 11 avisos do Motor e as regras de prazo estão no anexo do documento 10. Onde a tabela e a lista do manual divergem, o ERP segue a lista do campo 6 e avisa o contador, até a resposta da Receita (pergunta 27).

#### 2.4 Limites da ECF (D-N504 e D-N507)

- **Y520:** volta o valor `abaixo_do_limite` em `Mov_Ecf_Y520_Linha.Situacao` e o corte de R$ 120.000 do manual para cartão e moeda; **substitui a D-N356**. Câmbio, transferência internacional em reais e depósito ou recursos no exterior saem sempre. O indicador do 0020 conta só as linhas que vão ao arquivo.
- **Moeda:** `limite_moeda_exterior_anual` em `parametro_ecf`, com a mesma carga do cartão (R$ 120.000, vigência 01/01/2026, provisório).
- **`IND_ATIV_EXT`:** sim quando recebíveis de não residentes em aberto mais o saldo das contas bancárias no exterior somam R$ 100.000 ou mais, na data de encerramento, pela taxa de fechamento; o ERP calcula e o contador revisa. Só texto da descrição de `Cad_Ecf_Parametro.ID_Parametro`.

#### 2.5 Origem XML da entrada (D-N510)

`Origem_Dados_Entrada` em `Mov_Documento_Fiscal` (importado de XML ou digitado). Importado: número, série e data vêm do arquivo e não se alteram; se o XML veio errado, importa-se o arquivo certo ou descarta-se o documento. A conferência final do desenho da NFTS segue com o contador (C4 do documento 188).

### 3. Cargas de partida (todas provisórias até o contador validar)

| Carga | Linhas | Observação |
|---|---|---|
| `Cad_Classe_Sistema` (valores novos) | 69 | 24 motivos de suspensão do CNPJ, 5 situações cadastrais, 21 da ECF (9 + 10 + 2), 2 + 3 do regime especial, 1 da lista legal, 2 do módulo opcional, 4 motivos de exclusão, 1 de parcelamento, 1 de parâmetro da ECF e 5 classificações do Sintonia |
| `Cad_Lista_Legal_Item` (`autopecas_lei_10485`) | 66 | 51 do Anexo I (5 com Ex da Tipi) e 15 do Anexo II (com o texto de "próprio para"); vigência inicial 01/11/2002 |
| `Cad_Ecf_Parametro` | 1 | `limite_moeda_exterior_anual` = R$ 120.000, vigência 01/01/2026 |

Total: **136 linhas em 3 arquivos de dados e 3 de regra de texto** (pasta `Carga35`). Ficam sem carga: as habilitações `ipi_suspensao` e `ipi_apuracao` (ligadas pela empresa), as classificações do Confia e do OEA, o Anexo II da IN 2.333 e os cadastros de habilitação do REIDI e do IPI (do usuário).

### 4. Leituras minhas que aguardam a sua confirmação

1. **"Consolidar" foi lido como "tudo o que você aprovou e não estava no dicionário"**: ficaram de fora o documento 194 (Q194-1, Q194-3, Q194-4 e Q194-5 sem resposta) e o documento 193 (sem campo).
2. **`Origem_Dados_Entrada` ficou em `Mov_Documento_Fiscal`**, só no documento recebido; a regra vale também para `Mov_Nota_Fiscal_Entrada` e `Mov_Nfts` por texto, sem campo nelas. A D-N510 pedia "campo e entidades a conferir".
3. **A situação da ciência do indício** tem quatro valores meus (`aberta`, `regularizada_no_prazo`, `vencida_sem_regularizacao` e `sem_direito_ao_prazo`), porque o documento 185 listava os campos sem os valores; os 9 campos incluem `Situacao_Dado`, `ID_Instancia_Aprovacao` e `Observacao`, como em `Mov_Condicao_Devedor_Contumaz`.
4. **`ID_Participante_Situacao_Cnpj_Versao`**, em `Cad_Participante_Situacao_Cnpj_Motivo`, aponta para a versão da situação (a tabela física `_Versao`).
5. **Os códigos das cinco classificações do Sintonia** (`sintonia_a_mais`, `sintonia_a`, `sintonia_b`, `sintonia_c`, `sintonia_d`) são meus; a IN dá as letras e as faixas.
6. **Vigência dos 24 motivos** (10/07/2026) fica no texto do fundamento, porque `Cad_Classe_Sistema` não tem vigência; o inciso é o código (`XVI_a` a `XVI_d` nas alíneas).
7. **`Tipo_Ecf`** é o campo do 0000 gravado; o ERP sugere e o contador confirma.
8. **Os avisos do Motor continuam registrados e não programados**: art. 51, suspensão do IPI, liga e desliga, Confia, Sintonia, REIDI e os 11 do registro 0000.

### 5. Como conferi

| Conferência | Resultado |
|---|---|
| Contagem de entidades e campos contra o previsto nos documentos | Documentos 189 a 192 (1.137 e 12.759) mais a ciência do indício (1 entidade e 9 campos) e a origem XML (1 campo): **1.138 entidades e 12.769 campos**, como o modelo regerado; 3.345 referências (+8) |
| Auditoria sobre os Markdown regerados | 0 achados em aberto |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.362 tabelas, 3.569 chaves estrangeiras e 10.587 comentários; as colunas novas existem em `mov_documento_fiscal`, e as três tabelas novas foram criadas |
| T-SQL (analisador sqlglot, oito arquivos) | Lido sem erro; 19.179 comandos (45 a mais). **Não equivale a executar num SQL Server.** |
| Ondas | `Cad_Participante_Situacao_Cnpj_Motivo` na onda 0; `Mov_Ecf_Periodo` e `Mov_Ciencia_Indicio_Infracao` na onda 3; nenhuma chave nova espera onda de destino (79, como antes) |
| Modelo entidade-relacional | Regerado (15 arquivos) |

### 6. O que continua aberto

- **Você:** Q179-1 e a parte 2 da Q179-3 (planilha do leiaute 11, também Q152-4), Q194-1 e Q194-3 a Q194-5 (documento 194), Q93-6 (indicador de atividade rural) e o envio das perguntas 27 a 29 à Receita (os textos estão nos zips dos documentos 193 e 194).
- **Contador:** C1 a C225 do documento 188 (entre elas C216 a C225 dos documentos 189 a 194).
- **Equipe e fontes oficiais:** seção 3 do documento 38; Portaria MF 2.813.
- **Fila de desenho:** documentos 159 (43 artigos da LC 227 e os mal extraídos) e 160 (parâmetros das outras obrigações).

### 7. Limites

- Os dados das cargas (24 motivos, 66 linhas da Lei 10.485 e 21 valores da ECF) vêm dos meus documentos 190 e 192, que li dos PDFs e do manual; **não conferi no DOU** nem no Planalto de novo.
- Os códigos e os valores de enumeração marcados como leitura minha na seção 4 não vêm de norma.
- O Project continua acima do limite de tamanho: nele só os documentos 14, 29, 31 e 38 são substituídos; os documentos 1 e 10 do dicionário e o 195 seguem só nos Word desta entrega.

## Revisão 36: documento 197

*Origem: documento 197 (`197-Consolidacao-Revisao-36`), título original: Consolidação da Revisão 36 — Documento 197.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 10/11/2026. Você não escolheu escopo; apliquei **tudo o que você aprovou e ainda não estava no dicionário** depois da revisão 35: do documento 159 as Q159-1 a Q159-3 e Q159-5 a Q159-9 (D-N525), do documento 196 as Q196-1 a Q196-11 (D-N526, que fecham Q159-4, Q159-10 e Q159-11) e a D-N523 (Q194-1, Q194-3, Q194-4 e Q194-5).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 35 | Revisão 36 | Diferença |
|---|---|---|---|
| Entidades | 1.138 | 1.144 | +6 |
| Campos | 12.769 | 12.860 | +91 |
| Campos de referência (FK) | 3.345 | 3.365 | +20 |
| Entidades mestres | 224 | 228 | +4 |
| Referências genéricas | 61 | 61 | 0 |
| Domínios de `Cad_Classe_Sistema` | 344 | 353 | +9 |
| Tabelas físicas (DDL) | 1.362 | 1.372 | +10 |
| Chaves estrangeiras (DDL) | 3.569 | 3.593 | +24 |
| Índices (DDL) | 3.660 | 3.684 | +24 |
| Comentários (DDL) | 10.587 | 10.669 | +82 |
| Comandos do T-SQL | 19.179 | 19.319 | +140 |
| Entidades com FK que espera a onda de destino | 79 | 79 | 0 |

**6 entidades novas** (77 campos) e **6 existentes alteradas** (14 campos novos em 4 delas; `Cad_Classe_Sistema` e `Cad_Produto_Servico` mudam só em valor de domínio e em texto), distribuídas assim:

| Decisão | Entidades novas | Campos nelas | Campos novos em existentes |
|---|---|---|---|
| Q159-2 (ordem de aplicação do art. 7º-A) | 1 (`Cad_Instituto_Beneficio_Ordem`) | 10 | 2 (`Cad_Cclasstrib`) |
| Q159-3 (consulta e contencioso) | 3 (`Mov_Processo_Consulta_Tributaria` 16, `Mov_Processo_Uniformizacao` 11 e `Cad_Parametro_Legal_Ibs_Cbs` 12) | 39 | 0 |
| Q159-5 (PNCT) | 1 (`Cad_Programa_Conformidade_Beneficio`) | 13 | 0 |
| Multas (Q196-1 a Q196-5, opção A+) | 0 | 0 | 9 (`Mov_Auto_Infracao`) |
| Imposto Seletivo pelo NCM (Q196-8, Q196-9, Q196-11) | 1 (`Cad_Is_Hipotese_Base`) | 15 | 3 (`Cad_NCM_Imposto_Seletivo` 1 e `Mov_Apuracao_Tributo_Item` 2) |
| Q159-1, Q159-6 a Q159-9, Q196-6 e D-N523 | 0 | 0 | 0 (só texto) |
| **Total** | **6** | **77** | **14** |

Quatro das seis entidades novas têm vigência e viram duas tabelas no DDL (mestres): `Cad_Instituto_Beneficio_Ordem`, `Cad_Parametro_Legal_Ibs_Cbs`, `Cad_Programa_Conformidade_Beneficio` e `Cad_Is_Hipotese_Base`. Por isso as 6 entidades dão 10 tabelas.

### 2. O que entrou, por decisão

#### 2.1 Ordem de aplicação do art. 7º-A (Q159-2)

- **`Cad_Instituto_Beneficio_Ordem`** (10 campos): a ordem em que os cinco institutos do art. 7º-A se aplicam (redução a zero, suspensão com conversão em alíquota zero, isenção, diferimento e redução de alíquota distinta); o menor número prevalece. Carga de 5 linhas, provisória.
- **`Cad_Cclasstrib`:** `ID_Instituto_Beneficio` e `Admite_Cumulacao_Reducao`, para o cClassTrib dizer a qual instituto pertence e se admite acumular com redução.

#### 2.2 Consulta e contencioso (Q159-3)

- **`Mov_Processo_Consulta_Tributaria`** (16 campos) e **`Mov_Processo_Uniformizacao`** (11): a consulta sobre a legislação (arts. 323-A a 323-F da LC 214, ligada ao `Cad_Processo`) e o recurso especial e os incidentes de uniformização (arts. 323-G a 323-M), com o motivo de ineficácia da consulta em domínio próprio (6 valores). O ERP só registra; o lado do contribuinte, como na D-N68.
- **`Cad_Parametro_Legal_Ibs_Cbs`** (12 campos, mestre): os números da lei que mudam por vigência, com 16 linhas de carga: 4 prazos (15 dias corridos, 10 e 90 dias úteis, 30 dias corridos), 4 do automóvel de PcD e do táxi (R$ 200.000, R$ 100.000, 3 e 2 anos) e 8 reduções de multa do art. 341-H (50, 40, 30 e 20; 60, 50, 40 e 30).

#### 2.3 PNCT (Q159-5)

- **`Cad_Programa_Conformidade_Beneficio`** (13 campos, mestre): o que cada programa de conformidade pode dar a quem participa dele, uma linha por programa e tipo de benefício (arts. 471-A a 471-C da LC 214, com 7 tipos de benefício em domínio próprio). O art. 471-C deixa o resto para um ato conjunto do CGIBS e da RFB que ainda não existe, e por isso a carga fica vazia. A participação no PNCT é a linha dessa entidade e do domínio `programa_conformidade`, valor `pnct`; **não há `Participa_Pnct` no cadastro**.

#### 2.4 Multas do IBS e da CBS (opção A+, Q196-1 a Q196-5)

- **`Mov_Auto_Infracao`** ganha 9 campos: `ID_Tipo_Penalidade`, `Percentual_Multa_Aplicado` (50, 75, 100 ou 150), `Valor_Penalidade`, `Reincidencia_Especifica`, `Em_Regime_Especial_Fiscalizacao`, `ID_Hipotese_Reducao`, `Percentual_Reducao_Aplicado`, `Valor_Penalidade_Paga` e `Ente_Federativo_Lancamento` (art. 330, § 1º, VII).
- **`tipo_penalidade_ibs_cbs`** com 29 valores (24 de obrigação acessória e 5 de ofício, entre eles `oficio_50_declaracao_correta`, do art. 341-F, § 3º) e **`hipotese_reducao_multa`** com 4 (art. 341-H).
- **Nove avisos do Motor** registrados como texto, sem programar. O ERP só registra o auto de infração; não calcula a multa (D-N284).
- **Não entrou a opção B** (51 campos), como você decidiu.

#### 2.5 Imposto Seletivo pelo NCM (Q196-8, Q196-9 e Q196-11)

- **O NCM é a base** (sua regra de 10/11/2026): produto, NCM (`Cad_Classificacao_Mercadoria`), `Cad_NCM_Imposto_Seletivo` (alíquota, tipo e grupo) e `Cad_Is_Hipotese_Base` (contribuinte e base). A linha com grupo vale antes da linha sem grupo.
- **`Cad_Is_Hipotese_Base`** (15 campos, mestre): as 11 combinações de momento do art. 412, contribuinte do art. 424 e base do art. 414, com a base alternativa da importação de fumígenos (a maior entre as duas, art. 434, § 2º-A). Carga de 11 linhas, provisória.
- **`Cad_NCM_Imposto_Seletivo`:** `ID_Grupo_Produto_Is` (7 grupos do art. 409, § 1º) e a descrição de `Tipo_Aliquota`. É a **fonte única de alíquota e grupo dos bens**; a lista legal guarda só a exceção da ZFM. **Corrige a D-N295 apenas para bens**; serviços (Anexo XVII) seguem pelo NBS na lista legal.
- **`Mov_Apuracao_Tributo_Item`:** `ID_Is_Hipotese_Base` e `Valor_Referencia_Informado` (valor de referência informado no item, com aviso quando faltar).
- **`Cad_Produto_Servico.Sujeito_Imposto_Seletivo`** passa a ser derivado do NCM (ou do NBS), com aviso quando o NCM não achar linha. O aviso da embalagem primária de fumígenos e bebidas alcoólicas (art. 409, § 2º) fica como texto, sem campo.
- **MP 1.399/2026:** só por fontes secundárias; nada dela entra na carga até o texto oficial chegar (Q196-10, com você).

#### 2.6 Texto, sem campo

- **Documento consolidado da LC 214 (Q196-6):** nenhum campo; dez pontos para ler o ato e o gatilho que reabre o assunto.
- **Q159-1, Q159-6 a Q159-9:** lista refeita dos 131 artigos e Anexo B (os documentos 159 e 196 guardam o quadro), penalidades do prestador de pagamento no B7, devolução ao turista só com cliente, destino dos artigos em bloco e dos 19 sem desenho e energia elétrica como texto de regra.
- **D-N523 (combustíveis):** as 8 linhas de CBS passam a "texto oficial lido" (Portaria MF 3.074/2026, visão multivigente da RFB, lida em 09/11/2026), com a Portaria Conjunta MF/CGIBS nº 14/2026 no fundamento; início em 08/01/2027 até a C161; nenhuma linha de IBS; nenhum campo para o 90% do IBS do art. 13 da conjunta; fator e percentual como parâmetros com vigência em `Cad_Combustivel_Regime`.

### 3. Cargas de partida (todas provisórias até o contador validar)

| Carga | Linhas | Observação |
|---|---|---|
| `Cad_Classe_Sistema` (valores novos) | 80 | 9 domínios novos (5 + 6 + 7 + 29 + 4 + 8 + 5 + 7 + 7 = 78), mais `pnct` em `programa_conformidade` e `is_demais_hipoteses` em `hipotese_valor_mercado` |
| `Cad_Instituto_Beneficio_Ordem` | 5 | incisos I a V do art. 7º-A |
| `Cad_Parametro_Legal_Ibs_Cbs` | 16 | 4 prazos, 4 do automóvel e 8 reduções de multa |
| `Cad_Is_Hipotese_Base` | 11 | 9 sem grupo e 2 de fumígenos (venda e importação) |
| `Cad_Aliquota_Combustivel` (CBS) | 8 | mesmos valores da carga 31, observação nova (D-N523) |

Total: **120 linhas em 5 arquivos de dados e 5 de regra de texto** (pasta `Carga36`; a vigência de partida é 13/01/2026, e os combustíveis começam em 08/01/2027). Ficam sem carga: `Cad_Programa_Conformidade_Beneficio` (até o ato conjunto do art. 471-C), as alíquotas do Imposto Seletivo por NCM e `Cad_Is_Valor_Referencia` (esperam o texto oficial da MP 1.399/2026 e do ato do art. 414, § 2º, Q196-10) e os processos de consulta e uniformização (do usuário).

### 4. Leituras minhas que aguardam a sua confirmação

1. **"Consolidar" foi lido como "tudo o que você aprovou e não estava no dicionário"**: ficaram de fora o documento 160 (não desenhado) e o que depende do texto oficial da MP 1.399/2026.
2. **14 códigos de domínio foram abreviados** para caber nos 30 caracteres de `Cad_Classe_Sistema.Codigo`; os documentos 159 e 196 citam os nomes longos. A correspondência está na seção 6.
3. **Módulos:** as três entidades do art. 7º-A, dos parâmetros legais e do PNCT ficam em Contabilidade & Fiscal (onda 3); os dois processos, em Jurídico (onda 2); `Cad_Is_Hipotese_Base`, na Fase 0 (onda 0), ao lado de `Cad_NCM_Imposto_Seletivo`. Se você preferir outro módulo, mudo sem alterar campo.
4. **Q196-6** foi lida como "não preparar o esboço da entidade do documento consolidado": só os dez pontos e o gatilho.
5. **A vigência de partida das cargas novas é 13/01/2026** (publicação da LC 227), provisória; o contador confirma.
6. **Os avisos do Motor continuam registrados e não programados**: os nove das multas, o da embalagem primária (art. 409, § 2º) e o do valor de referência.
7. **Os 16 parâmetros de `Cad_Parametro_Legal_Ibs_Cbs`** vêm do quadro do documento 159, seção 4.2, e o rótulo de cada um é o código sem os sublinhados; o texto da tela é meu.

### 5. Como conferi

| Conferência | Resultado |
|---|---|
| Contagem de entidades e campos contra o previsto nos documentos 159 e 196 | 1.138 + 6 entidades e 12.769 + 77 + 14 campos: **1.144 entidades e 12.860 campos**, como o modelo regerado; 3.365 referências (+20) e 353 domínios |
| Auditoria sobre os Markdown regerados | 0 achados em aberto |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.372 tabelas, 3.593 chaves estrangeiras e 10.669 comentários; as seis tabelas novas e as quatro de versão foram criadas |
| T-SQL (analisador sqlglot, oito arquivos) | Lido sem erro; 19.319 comandos (140 a mais). **Não equivale a executar num SQL Server.** |
| Ondas | `Cad_Is_Hipotese_Base` na onda 0, os dois processos na onda 2 e as outras três na onda 3; nenhuma chave nova espera onda de destino (79, como antes) |
| Carga | 120 linhas; nenhum código de domínio com mais de 30 caracteres; os 14 abreviados estão na seção 6 |
| Modelo entidade-relacional | Regerado (15 arquivos) |

### 6. Códigos de domínio abreviados (limite de 30 caracteres)

| Nome nos documentos 159 e 196 | Código no dicionário |
|---|---|
| `fato_nao_descrito_exata_completamente` | `fato_nao_descrito_exato` |
| `inconstitucionalidade_ou_negativa_aplicacao` | `inconstitucionalidade_negativa` |
| `formulada_apos_procedimento_fiscal` | `consulta_apos_procedimento` |
| `prazo_ampliado_obrigacao_acessoria` | `prazo_ampliado_ob_acessoria` |
| `prioridade_pedido_ressarcimento` | `prioridade_ressarcimento` |
| `flexibilizacao_valor_mercado_partes_relacionadas` | `flex_valor_mercado_parte_rel` |
| `domicilio_principal_nao_atualizado` | `domicilio_nao_atualizado` |
| `software_fiscal_irregular_fornecimento` | `software_fiscal_irregular` |
| `documento_usado_mais_de_uma_vez` | `documento_usado_mais_de_1_vez` |
| `documento_falsificado_ou_extraviado` | `documento_falsificado_extravio` |
| `informacao_comercio_exterior_omitida` | `info_comercio_exterior_omitida` |
| `instalacao_credenciada_zfm_sem_requisito` | `instalacao_zfm_sem_requisito` |
| `fornecimento_ou_pagamento_servico` | `fornecimento_ou_pagto_servico` |
| `imposto_seletivo_demais_hipoteses` | `is_demais_hipoteses` |

### 7. O que continua aberto

- **Você:** o texto oficial da MP 1.399/2026 (Q196-10), a Q159-E1 (equipe), as Q179-1 e Q179-3 (parte 2: planilha do leiaute 11, também Q152-4) e a Q93-6 (indicador de atividade rural).
- **Contador:** C1 a C232 do documento 188 (entre elas C226 a C232, dos documentos 159 e 196).
- **Equipe e fontes oficiais:** seção 3 do documento 38; Portaria MF 2.813.
- **Fila de desenho:** documento 160 (parâmetros das outras obrigações).

### 8. Limites

- Os 16 parâmetros e as 11 linhas do Imposto Seletivo vêm dos documentos 159 e 196, que li da LC 214 e da LC 227 (cópias do Planalto de 09 e 10/11/2026); **não conferi no DOU** nem de novo no Planalto.
- A MP 1.399/2026 só foi lida em fontes secundárias; nenhum número dela está na carga.
- Os códigos abreviados e os valores marcados como leitura minha na seção 4 não vêm de norma.
- O Project continua acima do limite de tamanho: nele só os documentos 14, 29, 31 e 38 são substituídos; os documentos 1, 10 e 21 do dicionário e o 197 seguem só nos Word desta entrega.

## Revisão 37: documento 199

*Origem: documento 199 (`199-Consolidacao-Revisao-37`), título original: Consolidação da Revisão 37 — Documento 199.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 10/11/2026. Você não escolheu escopo; apliquei **tudo o que você aprovou e ainda não estava no dicionário** depois da revisão 36: o documento 198 inteiro (B4, regimes específicos de serviços financeiros, seguro e plano de saúde; Q198-1 a Q198-12, D-N530) e as Q160-1 a Q160-7 do documento 160 (parâmetros das outras obrigações; D-N531).*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 36 | Revisão 37 | Diferença |
|-----------------------------------------------------|----------------|----------------|---------------|
| Entidades | 1.144 | 1.155 | +11 |
| Campos | 12.860 | 13.017 | +157 |
| Campos de referência (FK) | 3.365 | 3.404 | +39 |
| Entidades mestres | 228 | 232 | +4 |
| Referências genéricas | 61 | 61 | 0 |
| Domínios de `Cad_Classe_Sistema` | 353 | 355 | +2 |
| Tabelas físicas (DDL) | 1.372 | 1.387 | +15 |
| Chaves estrangeiras (DDL) | 3.593 | 3.636 | +43 |
| Índices (DDL) | 3.684 | 3.727 | +43 |
| Comentários (DDL) | 10.669 | 10.816 | +147 |
| Comandos do T-SQL | 19.319 | 19.567 | +248 |
| Entidades com FK que espera a onda de destino | 79 | 79 | 0 |

**11 entidades novas** (155 campos) e **7 existentes alteradas** (2 com campo novo, 5 só com texto ou valor de enumeração), distribuídas assim:

| Decisão | Entidades novas | Campos nelas | Campos novos em existentes |
|----------------------------------|----------------------------------|--------|------------------------|
| Q198-1 a Q198-3 (escopo, aferição mensal; D-N273 mantida) | 1 (`Mov_Regime_Especifico_Afericao`) | 33 | 0 (texto em `Cad_Redutor_Base_Dere`) |
| Q198-4 (catálogo de componentes) | 1 (`Cad_Componente_Base_Regime`) | 23 | 1 (`Cad_Cod_Trib_Dere`) |
| Q198-5 (alíquota fixada em lei) | 1 (`Cad_Regime_Aliquota_Soma`) | 12 | 1 (`Cad_Aliquota`) |
| Q198-6 (base negativa e perda excedente) | 2 (`Mov_Regime_Especifico_Saldo_Dedutivel` 10 e `Mov_Regime_Especifico_Saldo_Utilizacao` 7) | 17 | 0 |
| Q198-7 (individualização e coeficientes) | 3 (`Mov_Dere_Individualizacao` 20, `Mov_Dere_Individualizacao_Dependente` 6 e `Cad_Coeficiente_Rateio_Plano_Saude` 10) | 36 | 0 |
| Q198-8 (ativo garantidor) | 1 (`Mov_Dere_Ativo_Garantidor_Mes`) | 14 | 0 |
| Q198-9 (dedução por documento) | 1 (`Mov_Dere_Deducao_Documento`) | 11 | 0 |
| Q198-10 e Q198-11 (débito sem guia própria; participante e dispensa de DeRE) | 1 (`Cad_Participante_Regime_Base`) | 9 | 0 (texto em `Cad_Participante_Regime_Especifico`) |
| Q198-12 (manual oficial da DeRE, com você) | 0 | 0 | 0 |
| Q160-1 a Q160-7 (documento 160) | 0 | 0 | 0 (só dois textos de campo) |
| **Total** | **11** | **155** | **2** |

Quatro das onze entidades novas têm vigência e viram duas tabelas no DDL (mestres): `Cad_Participante_Regime_Base`, `Cad_Componente_Base_Regime`, `Cad_Regime_Aliquota_Soma` e `Cad_Coeficiente_Rateio_Plano_Saude`. Por isso as 11 entidades dão 15 tabelas.

### 2. O que entrou, por decisão

#### 2.1 Aferição mensal do regime específico (Q198-1 a Q198-3, Q198-10)

- **`Mov_Regime_Especifico_Afericao`** (33 campos): uma linha por empresa, mês e base de cálculo, com receitas, deduções, reversão na exportação, ISS, PIS e COFINS de 2026, base, base negativa, alíquotas e o débito de CBS e IBS. O que é calculado fica gravado na própria linha (Q96-17). A fórmula é a do decreto (art. 274, § 2º, "por dentro"), com o art. 584 só em 2026.
- **D-N273 mantida:** `Cad_Redutor_Base_Dere`, `Papel_Estimativa` e a Estimativa da revisão 8 ficam como estão. O decreto só conhece "fator de redução" na importação (art. 328, § 5º); o texto de `Percentual_Redutor` diz isso, e o redutor **só entra na aferição se o contador responder à C233 que ele tem base em lei**.
- **Débito sem guia própria (Q198-10):** a aferição entrega o débito por base e mês; compensação, pagamento e split ficam no espelho e na Plataforma, e o ERP não gera guia até um ato mandar.
- **Escopo (Q198-1):** 23 bases no domínio `base_regime_especifico` (o arrendamento operacional e o financeiro têm duas bases cada), com catálogo nas 19 que a lei lista; resseguro, intermediação, FGTS e proteção mutualista ficam sem componente; prognósticos e os demais regimes do documento 94 ficam de fora.

#### 2.2 Catálogo, alíquota e coeficientes (Q198-4, Q198-5, Q198-7)

- **`Cad_Componente_Base_Regime`** (23 campos, mestre): o catálogo legal do que entra na base (receita), do que se deduz e do que não integra a base, com as marcas de cada item (caixa, documento fiscal idôneo, individualização, rateio, saldo, base agregada, adquirente fora do regime regular e fator da importação). Carga de 92 linhas, provisórias. Substitui o nome `Cad_Deducao_Regime_Especifico` do documento 70.
- **`Cad_Cod_Trib_Dere.ID_Componente_Base_Regime`** (opcional): a que componente o `codTrib` da Tabela 11 pertence; fica vazio até a carga da Tabela 11 completa.
- **`Cad_Regime_Aliquota_Soma`** (12 campos, mestre) e **`Cad_Aliquota.ID_Base_Regime`**: a soma de IBS e CBS do art. 233 (10,85% em 2027 e 2028, até 12,50% em 2033 e depois), as reduções com ISS, resseguro zero, saúde e funerário com redução de 60%, pet com 30% e as três bases de alíquota do bem. 14 linhas, vigência desde 01/01/2027.
- **`Cad_Coeficiente_Rateio_Plano_Saude`** (10 campos, mestre): os dez coeficientes por faixa etária do art. 339, § 2º, II (de 0,17 a 1,00), com vigência.

#### 2.3 Saldos, individualização, ativo garantidor e dedução por documento (Q198-6 a Q198-9)

- **Saldo (Q198-6):** `Mov_Regime_Especifico_Saldo_Dedutivel` (10) guarda a base negativa (cinco anos do último dia útil, sem atualização) e a perda excedente (sem prazo) por empresa e base, e `Mov_Regime_Especifico_Saldo_Utilizacao` (7) guarda o uso. A sugestão é do mais antigo para o mais novo, com troca manual; o prazo de cinco anos é parâmetro com vigência.
- **Individualização (Q198-7):** `Mov_Dere_Individualizacao` (20) e `Mov_Dere_Individualizacao_Dependente` (6), com o domínio `tipo_relacao_dere` (11 papéis) e o reaproveitamento de `Cad_Participante_Dependente`.
- **Ativo garantidor (Q198-8):** `Mov_Dere_Ativo_Garantidor_Mes` (14), do evento D-1106, que só conheço por fonte secundária; a conferência com o manual oficial fica para a Q198-12.
- **Dedução por documento (Q198-9):** `Mov_Dere_Deducao_Documento` (11); quando o documento não está no ERP (reembolso de plano de saúde), o usuário descreve o comprovante e o ERP só avisa.

#### 2.4 Participante, DeRE e domínios (Q198-11)

- **`Cad_Participante_Regime_Base`** (9 campos, mestre): em quais bases o participante atua, com a dispensa de DeRE (nenhuma, parcial ou total) e o fundamento.
- **Seguradora, previdência e capitalização** entram como `instituicao_financeira`, sem valor novo em `Tipo_Regime_Especifico`; quem distingue as bases é `Cad_Participante_Regime_Base` (texto do campo).
- **Domínios:** `base_regime_especifico` (23 valores) e `tipo_relacao_dere` (11) em `Cad_Classe_Sistema`, abertos: valor novo é carga.
- **Obrigação `DERE`:** uma linha nova de `Cad_Obrigacao_Acessoria`, na carga.

#### 2.5 Parâmetros das outras obrigações (documento 160, Q160-1 a Q160-7)

- **Só dois textos de campo, nenhuma entidade e nenhum campo novo:** `Cad_Obrigacao_Parametro_Definicao.Armazenamento` ganha o terceiro valor `tabela_propria` (para as 11 tabelas em leitura; as convenções da Q160-2 vão no texto do campo), e `Cad_Contribuinte_Reinf.Obrigada_Ecd` passa a dizer que o valor é copiado da linha `obrigada_ecd` do catálogo da ECD (o texto anterior dizia "vem do perfil fiscal da empresa", que não tem o campo).
- **Carga:** 59 linhas de definição do catálogo central (17 campo existente, 29 módulo, 11 tabela própria e 2 de valor central, `atividade_rural` e `obrigada_ecd`), 6 linhas novas de `Cad_Obrigacao_Acessoria` (PGDAS_D, DAS_MEI, DESTDA, DESIF, DOI e LCDPR) e a correção da obrigação da linha `gera_rascunho_nota_debito_antecipacao` para `ESCRITURACAO_IBS_CBS`.
- **Q93-6 fechada:** o indicador de atividade rural vira a linha `atividade_rural` do catálogo (ECF, booleana, empresa, valor central), e não campo do perfil.
- **Q160-8 e Q160-9** seguem sem resposta; as duas recomendações são "não" e não mudam o dicionário.

### 3. Cargas de partida (todas provisórias até o contador validar)

| Carga | Linhas | Observação |
|------------------------------------------|-------|---------------------------------------------------|
| `Cad_Classe_Sistema` (valores novos) | 34 | 23 de `base_regime_especifico` e 11 de `tipo_relacao_dere` |
| `Cad_Componente_Base_Regime` | 92 | 34 receitas, 50 deduções e 8 itens fora da base; 88 de lei e 4 só do decreto |
| `Cad_Regime_Aliquota_Soma` | 14 | vigência desde 01/01/2027 (a data da lei) |
| `Cad_Coeficiente_Rateio_Plano_Saude` | 10 | art. 339, § 2º, II |
| `Cad_Parametro_Legal_Ibs_Cbs` | 1 | `prazo_base_negativa_regime_anos` = 5 anos |
| `Cad_Obrigacao_Acessoria` | 7 | `DERE` e as 6 do documento 160; início em 01/01/2026 (uso no ERP, não a data legal) |
| `Cad_Obrigacao_Parametro_Definicao` | 59 | definições sem valor: o valor só nasce quando o contador responder na aba |
| Correção da linha `gera_rascunho_nota_debito_antecipacao` | 1 | substitui a linha de mesma chave da Carga29 |

Total: **218 linhas em 8 arquivos de dados** (pasta `Carga37`, com LEIA-ME). Ficam sem carga: o leiaute oficial da DeRE (Tabelas 11 e 12 e o evento D-1106), até você enviar o manual (Q198-12), e `Cad_Cod_Trib_Dere.ID_Componente_Base_Regime`, até a carga da Tabela 11 completa.

### 4. Leituras minhas que aguardam a sua confirmação

### 1. **"Consolidar" foi lido como "tudo o que você aprovou e não estava no dicionário"**: o documento 198 inteiro e as Q160-1 a Q160-7. O leiaute oficial da DeRE (Q198-12) e o texto da MP 1.399/2026 (Q196-10) seguem com você. 2. **As Q160-8 e Q160-9, sem resposta, foram lidas como a recomendação ("não")**, o que não muda o dicionário. 3. **Módulo:** as 11 entidades ficam em Contabilidade & Fiscal (onda 3), como o documento 198 desenhou. Se você preferir outro módulo, mudo sem alterar campo. 4. **O texto novo do redutor** ficou em `Cad_Redutor_Base_Dere.Percentual_Redutor`, porque a entidade não tem campo de descrição; a D-N273 está mantida. 5. **Vigência de partida das cargas:** 01/01/2026 (uso no ERP, como a D-N323) e 01/01/2027 para as alíquotas (data da lei), todas provisórias; o contador valida (C233 a C238, documento 188). 6. **O leiaute da DeRE continua fonte secundária** até você enviar o manual oficial (1.3.0, Anexo I e Tabelas 11 e 12) e o ato conjunto do fator de redução da importação. 7. **As 6 obrigações novas** começam em 01/01/2026, a data de uso no ERP; tratei como existentes os 8 códigos que `Cad_Obrigacao_Acessoria.Codigo` cita (entre eles `ESCRITURACAO_IBS_CBS`) e os módulos DESIF_M1 a M4, sem lista de carga para conferir: confira antes de carregar. 8. **Os avisos do Motor** do B4 (documento 198, seção 6) ficam registrados em texto e não programados.

### 5. Como conferi

| Conferência | Resultado |
|--------------------------------------------------|--------------------------------------------------|
| Contagem de entidades e campos contra o previsto no documento 198 | 1.144 + 11 entidades e 12.860 + 155 + 2 campos: **1.155 entidades e 13.017 campos**, como o modelo regerado; 3.404 referências (+39) e 355 domínios |
| Auditoria sobre os Markdown regerados | 0 achados em aberto; 61 referências genéricas, como antes |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.387 tabelas e 3.636 chaves estrangeiras; as 11 tabelas novas e as 4 de versão foram criadas; 10.816 comentários no arquivo |
| T-SQL (analisador sqlglot, oito arquivos de onda e os comentários) | Lido sem erro; 19.567 comandos (248 a mais). **Não equivale a executar num SQL Server.** |
| Ondas | As 11 entidades na onda 3; nenhuma chave nova espera onda de destino (79, como antes) |
| Carga | 218 linhas; os 23 códigos de base e os 11 de relação têm até 30 caracteres; as 92 linhas de componente apontam para uma das 23 bases; todas provisórias |
| Modelo entidade-relacional | Regerado (15 arquivos) |

### 6. O que continua aberto

- **Você:** o manual oficial da DeRE (pacote 1.3.0, Anexo I e Tabelas 11 e 12) e o ato conjunto do fator de redução da importação (Q198-12); o texto oficial da MP 1.399/2026 (Q196-10); a Q159-E1 (equipe); as Q179-1 e Q179-3 (parte 2: planilha do leiaute 11, também Q152-4); as Q160-8 e Q160-9 (sem efeito no dicionário).
- **Contador:** C1 a C238 do documento 188 (entre elas C233 a C238, do B4).
- **Equipe e fontes oficiais:** seção 3 do documento 38; Portaria MF 2.813.
- **Fila de desenho:** a fila 156 a 160 está completa; o B0b-2 (serviço financeiro do tomador), o B6 e o B7 seguem sem desenho.

### 7. Limites

- O desenho do B4 vem da LC 214 (arts. 181 a 246, com a LC 227) e do Decreto 12.955 (arts. 13, 269 a 346, 480 e 584) que você enviou; li o FGTS só em parte e não li a proteção mutualista nem os prognósticos. **Não conferi no DOU.**
- O leiaute da DeRE (registros, Tabelas 11 e 12 e o evento D-1106) vem só de fonte secundária, não oficial.
- As marcas dos 92 componentes, a fórmula da exportação, a vigência das alíquotas desde 01/01/2027 e a sugestão do saldo mais antigo primeiro são leituras minhas (seção 4), a validar com o contador.
- Os códigos e as linhas de carga marcados como leitura minha não vêm de norma.
- O Project continua acima do limite de tamanho: nele só os documentos 14, 29, 31 e 38 são substituídos; os documentos 1 e 10 do dicionário, o 198 e o 199 seguem só nos Word desta entrega.

## Revisão 38: documento 203

*Origem: documento 203 (`203-Consolidacao-Revisao-38`), título original: Consolidação da Revisão 38 — Documento 203.*

*Relatório do que entrou no dicionário com o seu "consolidar" de 10/11/2026. Você não escolheu escopo; apliquei **tudo o que você aprovou e ainda não estava no dicionário** depois da revisão 37: o documento 200 inteiro (B0b-2, crédito de quem compra o serviço financeiro, o arrendamento, a antecipação de recebíveis e o plano de saúde dos empregados; Q200-1 a Q200-11, D-N534) e o documento 201 inteiro (documentação dos parâmetros do B0b-2; Q201-1 a Q201-10, D-N536). O documento 202 (B6, regime automotivo) ficou de fora: as Q202-1 a Q202-11 não têm resposta.*

Mlegate · Alberto Beyeler · Novembro de 2026

### 1. Resumo

| | Revisão 37 | Revisão 38 | Diferença |
|------------------------------------------------------|----------------|----------------|---------------|
| Entidades | 1.155 | 1.165 | +10 |
| Campos | 13.017 | 13.204 | +187 |
| Campos de referência (FK) | 3.404 | 3.445 | +41 |
| Entidades mestres | 232 | 235 | +3 |
| Referências genéricas | 61 | 62 | +1 |
| Domínios de `Cad_Classe_Sistema` | 355 | 355 | 0 |
| Tabelas físicas (DDL) | 1.387 | 1.400 | +13 |
| Chaves estrangeiras (DDL) | 3.636 | 3.680 | +44 |
| Índices (DDL) | 3.727 | 3.771 | +44 |
| Comentários (DDL) | 10.816 | 10.993 | +177 |
| Comandos do T-SQL | 19.567 | 19.845 | +278 |
| Chaves opcionais que esperam a onda de destino | 79 | 80 | +1 |

**10 entidades novas** (182 campos) e **6 existentes alteradas** (2 com campo novo, 4 só com texto ou valor de enumeração), distribuídas assim:

| Decisão | Entidades novas | Campos nelas | Campos novos em existentes |
|------------------------|--------------------------------------|---------|------------------------------|
| Q200-2 (catálogo do crédito do tomador) | 1 (`Cad_Regra_Credito_Tomador`, mestre) | 21 | 0 |
| Q200-3 (empréstimo e Selic) | 0 | 0 | 5 (`Mov_Emprestimo` 3 e `Cad_Serie_Cotacao` 2) |
| Q200-5 (arrendamento) | 2 (`Cad_Arrendamento_Mercantil` 19 e `Mov_Arrendamento_Parcela` 8) | 27 | 0 (valor novo em `Mov_Titulo.Origem_Tipo`) |
| Q200-6 (antecipação de recebíveis) | 2 (`Mov_Antecipacao_Recebivel` 14 e `Mov_Antecipacao_Recebivel_Item` 15) | 29 | 0 |
| Q200-7 (registro do crédito) | 1 (`Mov_Credito_Servico_Regime_Especifico`) | 38 | 0 (dois valores novos em `Mov_Credito_Fiscal.Origem`) |
| Q200-8 (plano de saúde dos empregados) | 2 (`Mov_Rh_Beneficio_Acordo_Coletivo` 11 e `Mov_Rh_Beneficio_Credito_Cbs` 21) | 32 | 0 (texto em `Cad_Criterio_Uso_Preponderante`) |
| Q200-1, Q200-4, Q200-9 a Q200-11 | 0 | 0 | 0 (carga e regras de texto) |
| Q201-2 (documentação e efeito) | 2 (`Cad_Parametro_Documentacao` 21 e `Cad_Parametro_Efeito_Obrigacao` 14, mestres) | 35 | 0 (texto em `Cad_Obrigacao_Parametro_Definicao.Ajuda`) |
| Q201-1, Q201-3 a Q201-10 | 0 | 0 | 0 (regra geral e carga) |
| **Total** | **10** | **182** | **5** |

Três das dez entidades novas têm vigência e viram duas tabelas no DDL (mestres): `Cad_Regra_Credito_Tomador`, `Cad_Parametro_Documentacao` e `Cad_Parametro_Efeito_Obrigacao`. Por isso as 10 entidades dão 13 tabelas.

### 2. O que entrou, por decisão

#### 2.1 Crédito do tomador do serviço financeiro (Q200-1 a Q200-4, Q200-10)

- **`Cad_Regra_Credito_Tomador`** (21 campos, mestre): o catálogo legal do crédito de quem compra o serviço de fornecedor em regime específico, com a forma de cálculo, o regime de caixa, a proporção do art. 291 e as vedações (cooperativa, moeda estrangeira). Carga de 28 regras (26 de lei e 2 de decreto, nove vedações), com vigência desde 01/01/2027 e **aviso** para pagamento anterior (o ERP avisa, não bloqueia).
- **`Mov_Emprestimo`**: três campos novos (credor, forma de captação e marca de moeda estrangeira). **`Cad_Serie_Cotacao`**: dois campos (`Uso_Legal_Cbs` e `Data_Vencimento_Contrato`), com uma série Selic diária na carga e as séries de DI futuro cadastradas pelo usuário.
- **Domínio:** `tipo_emprestimo` ganha `debenture` e `nota_comercial` (carga; nenhum domínio novo).

#### 2.2 Arrendamento e antecipação de recebíveis (Q200-5, Q200-6)

- **`Cad_Arrendamento_Mercantil`** (19) e **`Mov_Arrendamento_Parcela`** (8): o contrato em que a empresa é arrendatária e cada parcela, com o crédito pela parcela inteira (leitura literal do art. 203 da LC 214), os encargos gravados e o aviso de excesso. `Mov_Titulo.Origem_Tipo` ganha `arrendamento_parcela`.
- **`Mov_Antecipacao_Recebivel`** (14) e **`Mov_Antecipacao_Recebivel_Item`** (15): a antecipação, o deságio e os recebíveis cedidos; a baixa usa o `ID_Tipo_Baixa` que o usuário escolhe.

#### 2.3 Registro do crédito e plano de saúde dos empregados (Q200-7 a Q200-9, Q200-11)

- **`Mov_Credito_Servico_Regime_Especifico`** (38): a memória de cálculo (o que foi pago, deduções, base, alíquotas gravadas, proporção e vedações), com `ID_Origem` genérico (a referência genérica nova). O crédito nasce em `Mov_Credito_Fiscal` com duas origens novas: `servico_financeiro_tomador` e `beneficio_empregado`.
- **`Mov_Rh_Beneficio_Acordo_Coletivo`** (11) e **`Mov_Rh_Beneficio_Credito_Cbs`** (21), em Folha & RH: o acordo com cláusula compulsória e o crédito do benefício pelo art. 337 do Decreto, com o desconto da folha do ERP como fonte. Os vales só registram o que o fornecedor informar; a declaração à RFB só registra situação, data e protocolo, até o ato conjunto.

#### 2.4 Documentação dos parâmetros (Q201-1 a Q201-10)

- **`Cad_Parametro_Documentacao`** (21, mestre) e **`Cad_Parametro_Efeito_Obrigacao`** (14, mestre): o efeito de cada valor do parâmetro em cada obrigação. Carga: 41 parâmetros (12 da regra, 20 chaves de decisão, 4 existentes que o B0b-2 lê e 5 leituras provisórias) e 58 efeitos (51 na escrituração do IBS e da CBS, 6 na DeRE e 1 no eSocial).
- **Regra geral (Q201-3):** nenhum parâmetro entra sem documentação do efeito e da obrigação. As cinco leituras provisórias viram parâmetros por empresa, com padrão visível e aviso a cada uso (Q201-4).
- **`Cad_Obrigacao_Parametro_Definicao`**: seis linhas novas no catálogo central e o texto de `Ajuda`, que passa a ser o resumo. **`Cad_Obrigacao_Acessoria`**: a linha `ESOCIAL`.
- **Depois (Q201-9):** os quatro cadastros e as regras do B4, e as 61 linhas do catálogo, em documentos seguintes.

### 3. Cargas de partida (todas provisórias até o contador validar)

| Carga | Linhas | Observação |
|----------------------------------|---------|---------------------------------------------------------|
| `Cad_Classe_Sistema` (valores novos) | 2 | `debenture` e `nota_comercial` em `tipo_emprestimo` |
| `Cad_Regra_Credito_Tomador` | 28 | 26 de lei, 2 de decreto, nove vedações; vigência desde 01/01/2027 |
| `Cad_Serie_Cotacao` | 1 | Selic diária; criar só se a série ainda não existir |
| `Cad_Obrigacao_Acessoria` | 1 | `ESOCIAL`; início em 01/01/2026 (uso no ERP, não a data legal) |
| `Cad_Obrigacao_Parametro_Definicao` | 6 | uma do catálogo das 28 regras e cinco das leituras provisórias |
| `Cad_Parametro_Documentacao` | 41 | |
| `Cad_Parametro_Efeito_Obrigacao` | 58 | ECD e ECF sem efeito documentado até a C246 |

Total: **137 linhas em 7 arquivos de dados** (pasta `Carga38`, com LEIA-ME). Ordem de carga: `Cad_Obrigacao_Acessoria` (ESOCIAL) e `Cad_Parametro_Documentacao` antes de `Cad_Parametro_Efeito_Obrigacao`.

### 4. Leituras minhas que aguardam a sua confirmação

### 1. **"Consolidar" foi lido como "tudo o que você aprovou e não estava no dicionário"**: os documentos 200 e 201 inteiros. O documento 202 ficou de fora porque as Q202-1 a Q202-11 não têm resposta. 2. **A chave opcional `Cad_Arrendamento_Mercantil.ID_Contrato`** (para `Cad_Gestao_Contrato`, da onda 5) **está no modelo e conta nas 3.445 referências.** O documento 200 dizia que ela ficava fora da contagem, o que não confere com o total aprovado. Como é opcional e aponta para onda posterior, o DDL a cria no ALTER TABLE da onda 5, e a lista do documento 31 passou de 79 para 80 chaves. 3. **Módulos:** as seis entidades do B0b-2 que não são de pessoal e as duas da documentação ficam em Contabilidade & Fiscal (onda 3); as duas do plano de saúde, em Folha & RH (onda 6). 4. **Vigência de partida das cargas:** 01/01/2027 para as 28 regras (como as alíquotas do B4) e 01/01/2026 para `ESOCIAL`, todas provisórias; o contador valida (C239 a C247, documento 188). 5. **Alertas do gerador de DDL:** o gerador acusa sete campos de texto sem tamanho em chave única (o documento 31 dizia cinco). Um é novo: `Cad_Parametro_Efeito_Obrigacao.Quando_Valor` (texto opcional na identidade). Mantive o desenho aprovado; declarar `texto (n)` é decisão sua. 6. **O documento 202 continua só proposta** e, depois da sua observação de hoje (diferença de tributação por combustível e potência do motor; D-N539), pode mudar antes da aprovação.

### 5. Como conferi

| Conferência | Resultado |
|--------------------------------------------------|--------------------------------------------------|
| Contagem de entidades e campos contra o previsto nos documentos 200 e 201 | 1.155 + 10 entidades e 13.017 + 182 + 5 campos: **1.165 entidades e 13.204 campos**, como o modelo regerado; 3.445 referências (+41) e 355 domínios |
| Auditoria sobre os Markdown regerados | 0 achados em aberto; 62 referências genéricas (+1) |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.400 tabelas, 3.680 chaves estrangeiras e 10.993 comentários conferidos no banco; as 10 tabelas novas e as 3 de versão foram criadas |
| T-SQL (analisador sqlglot, oito arquivos de onda e os comentários) | Lido sem erro; 19.845 comandos (278 a mais: 13 tabelas, 44 chaves, 44 índices e 177 comentários). **Não equivale a executar num SQL Server.** |
| Ondas | Oito entidades na onda 3 e duas na onda 6; uma chave opcional nova espera a onda de destino (80) |
| Carga | 137 linhas; as 28 regras e os 41 parâmetros foram conferidos contra os CSV dos documentos 200 e 201; todas provisórias |
| Modelo entidade-relacional | Regerado (15 arquivos) |

### 6. O que continua aberto

- **Você:** as Q202-1 a Q202-11 (e a observação sobre combustível e potência, D-N539); o manual oficial da DeRE e o ato do fator de redução (Q198-12); o texto oficial da MP 1.399/2026 (Q196-10); a Q159-E1; as Q179-1 e Q179-3 (parte 2, também Q152-4); as Q160-8 e Q160-9 (sem efeito no dicionário).
- **Contador:** C1 a C255 do documento 188 (entre elas C239 a C247 do B0b-2 e da documentação, e C248 a C255 do B6).
- **Equipe e fontes oficiais:** seção 3 do documento 38; Portaria MF 2.813.
- **Fila de desenho:** o B7 (marketplace) segue sem desenho; a documentação dos parâmetros do B4 e das 61 linhas do catálogo está para depois (Q201-9).

### 7. Limites

- O desenho do B0b-2 vem da LC 214 (artigos de crédito do tomador, nos trechos citados no documento 200) e do Decreto 12.955; **não conferi no DOU**, e o ato conjunto da RFB e do CGIBS ainda não foi publicado.
- Cinco leituras do documento 200 são minhas (Selic sobre o saldo do principal, detentor do título, base do arrendamento financeiro, curva DI e crédito em 2026); as 28 regras nascem provisórias.
- A documentação dos parâmetros (documento 201) cobre só os 41 do B0b-2; ECD e ECF ficam sem efeito até a resposta do contador.
- O Project continua acima do limite de tamanho: nele só os documentos 14, 29, 31 e 38 são substituídos; os documentos 1, 8, 10 e 11 do dicionário, o 200, o 201 e o 203 seguem só nos Word desta entrega.
