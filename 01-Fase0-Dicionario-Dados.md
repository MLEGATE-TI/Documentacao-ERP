**ERP --- ESPECIFICAÇÃO TÉCNICA · FASE 0**

**Dicionário de Dados dos Motores Transversais**

*Cadastro único, vigência, motor de regras, régua de aprovação,
dimensões contábeis, GED e usuários/permissões*

*Revisão 109 --- consolidação da revisão 72 do dicionário (documentos 287, 288, 270 e 274 e D-N776, D-N777, D-N783 a D-N785): **8 entidades novas** do motor de mensagens (anexo, seção 45: canal, modelo, variável, mensagem, anexo, aviso do provedor, janela de envio e fuso); `texto (200)` nos 13 campos de texto em chave única (Q287-1); 3 domínios novos, 4 ações novas em `Cad_Permissao` e `token_api` em `tipo_segredo_cofre`; 10 parâmetros novos. As outras 8 entidades do documento 288 (pagamento de loja) estão na Tesouraria (seção 17) e as 2 das Tabelas 12 e 22 do eSocial, na Folha & RH (seção 36).*

*Revisão 108 --- consolidação da revisão 71 do dicionário (documento 285 e D-N773: Q285-1 e Q285-2): nenhuma entidade nova; os 5 campos de texto `Referencia_Cofre*` que tinham ficado nos módulos Tesouraria e Contabilidade e Fiscal viram referência ao cofre `Cad_Cofre_Segredo` (+5 chaves estrangeiras, nenhum campo a mais); o domínio `tipo_segredo_cofre` passa de 5 para 8 valores; a chave mestra do cofre fica num serviço de chaves gerenciado (requisito de infraestrutura, seção 44.1).*

*Revisão 107 --- consolidação da revisão 70 do dicionário (documento 284 e D-N771: Q284-1 e Q284-2): 1 entidade nova (anexo, seção 44: `Cad_Cofre_Segredo`, o **cofre de segredos cifrado**: certificado A1, senha, Client Secret, CSC e CSRT); 3 campos de texto `Referencia_Cofre*` deste documento passam a referência ao cofre (`ID_Segredo_Csrt`, `ID_Segredo_Csc`, `ID_Segredo_Client`); `Cad_Certificado_Digital` (documento 21) ganha 4 campos e perde 2; `Cad_Permissao.Acao` +`gerir_segredo`; 1 domínio novo (`tipo_segredo_cofre`) e 2 ações novas em `tipo_acao_auditoria`; 2 parâmetros novos e 7 linhas de carga; a trilha das três entidades imutáveis da transmissão passa a `nenhum`.*

*Revisão 106 --- consolidação da revisão 69 do dicionário (documentos 281, 282 e 283 (D-N764 a D-N769: auditoria universal, versão 2): 5 entidades novas (anexo, seção 43: `Mov_Auditoria_Evento`, `Mov_Auditoria_Alteracao`, `Mov_Auditoria_Consulta`, `Cad_Rastreio_Relacao` e `Mov_Rastreio_Vinculo`; as outras 5, de transmissão, estão no documento 10, anexo da seção 63); 3 entidades existentes alteradas (`Cad_Usuario` com o agente automático, `Cad_Perfil` com `Acesso_Total`, `Cad_Permissao.Acao` com 5 valores novos); 5 domínios novos em `Cad_Classe_Sistema`; 6 parâmetros novos em `parametro_vigente` (20 linhas de carga). **Nenhuma coluna de autoria nas tabelas** (a convenção das quatro colunas do documento 280 foi retirada): quem criou e quem alterou, quando e quantas vezes, é leitura da trilha, que é independente da origem e guarda o histórico completo, inclusive o do registro apagado e a sua restauração.*

*Revisão 105 --- consolidação da revisão 68 do dicionário (documentos 275, 276 e 277 (D-N752 a D-N761): tudo que tem validade vira parâmetro com vigência; serviço de assinatura único; EC 141/2026 e NT 07/2026; histórico e ambiente do eSocial): 1 entidade nova (anexo, seção 42: `Cad_Parametro_Vigente`, com a carga inicial de 104 linhas e 48 parâmetros); 1 entidade existente alterada (`Cad_Motor_Regra_Criterio` ganha o campo opcional `ID_Parametro`, que traz o valor de comparação do parâmetro vigente); 16 domínios novos em `Cad_Classe_Sistema` (`parametro_vigente` aqui; os outros 15 estão nos anexos dos documentos 11 e 21). O valor, a data e o limite deixam de ficar escritos na regra ou na enumeração: ficam em linha de parâmetro com vigência, comparada com a data de referência do fato (documento 276).*

*Revisão 104 --- consolidação da revisão 63 do dicionário (documento 259, versão 10 (D-N717 e D-N718: verba com n lançamentos, chave por perna, dimensões por conta e lote contábil por filial; Q259-15 e Q259-16 respondidas)): 1 entidades novas (anexo, seção 41); 3 entidades existentes alteradas; a verba da folha gera 1 ou n lançamentos (Numero_Lancamento e percentual_lancamento em Cad_Motor_Regra_Resultado), a conta de cada perna é achada pela sua chave (ID_Dimensao e o critério dimensao_contabil em Cad_Motor_Regra_Criterio) e a entidade nova Cad_Conta_Contabil_Dimensao diz quais dimensões cada conta recebe (documento 259).*

*Revisão 103 --- consolidação da revisão 62 do dicionário (documento 259, versão 6 (D-N712, D-N713 e D-N714: verbas, layout configurável e de-para da folha externa; Q259-8 b e c, Q259-11 b, c e d, Q259-13 e Q259-14 seguem abertas)): 1 entidades existentes alteradas; o valor folha_externa em Mov_Lote_Lancamento.Origem_Tipo: o lote contábil de entrada da folha processada fora do ERP (documento 259).*

*Revisão 102 --- consolidação da revisão 57 do dicionário (documento 251, versão 5 (D-N640, D-N661 e D-N662: estoque proativo, com a fila de produção, aprovado por Alberto)): 5 valores novos em `tipo_notificacao_sistema` (dados, não estrutura): estoque_abaixo_minimo, estoque_abaixo_seguranca, material_fase_nao_separado, lote_proximo_validade e sugestao_reposicao_pendente (documento 251).*

*Revisão 101 --- consolidação da revisão 56 do dicionário (documento 250, versão 16 (D-N639 a D-N658: motor de envio bancário para qualquer banco, pelas recomendações; sem o estoque proativo do documento 251)): 1 entidades existentes alteradas; 2 domínios novos em Cad_Classe_Sistema: tipo_movimento_remessa_bancaria e motivo_baixa_titulo_bancario (documento 250).*

*Revisão 100 --- consolidação da revisão 55 do dicionário (documentos 247 e 248 (D-N631 a D-N637: depreciação do ativo e vidas úteis fiscais)): 5 entidades novas (anexo, seção 40); 3 entidades existentes alteradas; Cad_Tipo_Depreciacao, Cad_Ativo_Imobilizado_Classe_Depreciacao, Cad_Ativo_Imobilizado_Depreciacao_Parametro, Mov_Ativo_Ajuste_Valor e Mov_Ativo_Depreciacao_Pausa; Cad_Ativo_Imobilizado com 3 campos e Mov_Ativo_Depreciacao com ID_Tipo_Depreciacao (documento 247).*

*Revisão 99 --- consolidação da revisão 53 do dicionário (documento 241 (D-N621: Q241-2 a Q241-8)): 5 entidades existentes alteradas; Mov_Consulta_Cadastro_Externo.Fonte com ccg_gtin (Q241-2); Mov_Dfe_Evento com Numero_Pin_E, Local_Fato, Posto_Fato, Prazo_Cumprido e Data_Hora_Hash (Q241-3 a Q241-5); Mov_Dfe_Evento_Item com Codigo_Justificativa_Status (Q241-4); Mov_Dfe_Distribuicao com os modos por_nsu_unico e por_chave e Chave_Consultada (Q241-5); textos de Mov_Dfe_Vinculo_Pagamento (Q241-8).*

*Revisão 98 --- consolidação da revisão 52 do dicionário (documento 239 (D-N618 e D-N619: Q238-1 e Q239-1 a Q239-3)): novo texto do domínio tipo_lista_legal (lista da Res. 553 na versão da Res. 822; listas do Decreto 12.955; Q239-1).*

*Revisão 97 --- consolidação da revisão 51 do dicionário (documentos 235 e 236 (D-N608 a D-N613: Q235-1 a Q235-7, Q236-1, Q236-3 e Q236-4) e documento 237 (D-N614)): 1 entidades existentes alteradas; ligação do produto ao Ex-tarifário de autopeça não produzida (Q235-7) e novos valores do domínio tipo_lista_legal (Q235-1 e Q236-3).*

*Revisão 96 --- consolidação da revisão 50 do dicionário (documento 234 (D-N604: Q231-2, o desenho do emitente sem IE, da NA01-20 e 3BA02, do DFeReferenciado na devolução e do fim da denegação do emitente)): 5 entidades existentes alteradas; inscrição estadual com situação de habilitação (Q231-2 a), indicador de CFOP exclusivo, evento recebido pela SVRS, natureza do código 301 (Q231-2 d).*

*Revisão 95 --- consolidação da revisão 49 do dicionário (documentos 226 e 229 (D-N600: Q226-1 a Q226-5 e Q229-1) e documento 232 revisão 2 (Q232-1 a Q232-11 lidas como Sim; D-N602 e D-N603)): 1 entidades novas (anexo, seção 39); 3 entidades existentes alteradas; o detalhe de pagamento do ECONF (Q232-6), o limite de ocorrências por tipo de evento (Q232-4), o domínio descricao_estoque_abertura_cbs (Q226-1) e o código de barras do cadastro de produto (Q229-1).*

*Revisão 94 --- consolidação da revisão 48 do dicionário (documento 230 (regras de validação da NT 2020.005 v1.20) com os ajustes do documento 231 (NT 2023.002 v1.02, NT 2022.005 v1.11, NT 2026.007 v1.11 e NT 2025.002); Q230-1 a Q230-5 lidas como Sim, D-N599): 2 entidades existentes alteradas; identidade de Cad_Dfe_Parametro_Regra com o modelo e a UF (Q230-2); valor rejeitado_se_nao_cancelado em Cad_Dfe_Evento_Combinacao.Resultado (Q230-3).*

*Revisão 93 --- consolidação da revisão 47 do dicionário (documento 227 (conferência do pacote da NFS-e Nacional, da NFS-e Via, do ADN v1.1 e da NT 2020.005; Q227-1 a Q227-5, D-N595)): 3 entidades existentes alteradas; consulta do ADN por procuração em Mov_Dfe_Distribuicao (Q227-2); nome do autor da manifestação em Mov_Dfe_Evento (Q227-3); 3 domínios novos da NFS-e Via (Q227-1).*

*Revisão 92 --- consolidação da revisão 46 do dicionário (documento 224 (aplicação das 21 respostas do contador de 16/11/2026, Q188-6, D-N590, e Q224-1 a Q224-3, D-N591)): 2 entidades existentes alteradas; tabela de valores iniciais de vencimento (C14) e feriados (C28).*

*Revisão 91 --- consolidação da revisão 45 do dicionário (documento 222 (desenho em campos de tudo o que Alberto aprovou e ainda não estava no dicionário), com as respostas de 16/11/2026 (Q188-7 e Q188-8, D-N584; Q220-1, Q220-5 e Q221-1 a Q221-13, D-N588)): 5 entidades existentes alteradas; Cad_NBS com hierarquia (Q220-1); Cad_CFOP com Tipo_Combustivel (Q221-6); Cad_Unidade_Medida com Origem_Tabela (Q221-9); domínio novo bandeira_cartao_dfe (Q221-11).*

*Revisão 90 --- consolidação da revisão 44 do dicionário (documento 218 (Bloco 1 de combustíveis e usina, versão 2.2), com as respostas de Alberto de 12/11/2026 (Q218-1 a Q218-17)): 2 valores novos em modulo_fiscal_opcional (efd_combustivel_lmc_1300 e efd_usina_1390; documento 218).*

*Revisão 89 --- consolidação da revisão 43 do dicionário (documentos 215 (ST de autopeças e variações por UF, versão 2.1) e 216 (Imposto Seletivo de bebidas, fumígenos, minerais e prognósticos), com as respostas de Alberto de 12/11/2026): 2 entidades existentes alteradas; 7 campos novos em Cad_NCM_Imposto_Seletivo (documento 216) e 9 domínios novos em Cad_Classe_Sistema (documentos 215 e 216).*

*Revisão 88 --- consolidação da revisão 41 do dicionário (documento 212 (B7, marketplace e plataformas digitais), com as respostas de Alberto de 11/11/2026): 2 entidades existentes alteradas; 2 valores novos em Cad_Participante_Classe.Classe (plataforma_digital e importador) e a descrição de ID_Participante_Emitente em Mov_Documento_Fiscal (documento 212).*

*Revisão 87 --- consolidação da revisão 40 do dicionário (documentos 204, 206 e 209 e B1 do documento 205, com as respostas de Alberto de 11/11/2026): 3 entidades existentes alteradas; 6 campos novos em Cad_NCM_Imposto_Seletivo (documento 204) e 5 domínios novos em Cad_Classe_Sistema (documentos 204, 206 e 209).*

*Revisão 86 --- consolidação da revisão 39 do dicionário (documento 202 e ajuste A1 do documento 205, com as respostas de Alberto de 10/11/2026): 1 entidades existentes alteradas.*

*Revisão 85 --- consolidação da revisão 38 do dicionário (documentos 200 e 201, com as respostas de Alberto de 10/11/2026): 1 entidades existentes alteradas; 2 campos novos em Cad_Serie_Cotacao (documento 200).*

*Revisão 84 --- consolidação da revisão 37 do dicionário (documentos 198 e 160, com as respostas de Alberto de 10/11/2026): 2 entidades existentes alteradas; 2 domínios novos para o B4 (base_regime_especifico e tipo_relacao_dere; documento 198).*

*Revisão 83 --- consolidação da revisão 36 do dicionário (documentos 159 e 196, com as respostas de Alberto de 10/11/2026, e a D-N523): 1 entidades novas (anexo, seção 38); 3 entidades existentes alteradas; Cad_Is_Hipotese_Base (Imposto Seletivo pelo NCM), grupo do produto em Cad_NCM_Imposto_Seletivo, Sujeito_Imposto_Seletivo derivado do NCM e 9 domínios novos (documentos 159 e 196).*

*Revisão 82 --- consolidação da revisão 35 do dicionário (documentos 185, 187 e 189 a 192, com as respostas de Alberto de 09/11/2026): 1 entidades novas (anexo, seção 37); 4 entidades existentes alteradas; 4 domínios novos em Cad_Classe_Sistema; inidoneidade federal do art. 51 da IN 2.119 (Cad_Participante_Situacao_Cnpj e Mov_Documento_Fiscal); motivo estruturado da suspensão do CNPJ; origem XML da entrada; datas do Confia e do REIDI (documentos 189 a 191).*

*Revisão 81 --- consolidação da revisão 34 do dicionário (documentos 158, 177, 183 e 184, com as respostas de Alberto de 09/11/2026): 6 entidades existentes alteradas; 6 domínios novos em Cad_Classe_Sistema; moeda funcional, histórico padrão e plano consolidado em Mov_Lancamento e Cad_Plano_de_Contas; Codigo_Cvm_Auditor e 5 valores de Tipo_Inscricao para a ECD (documentos 183 e 184).*

*Revisão 80 --- consolidação da revisão 32 do dicionário (documentos 172, 175 e 176, com as respostas de Alberto de 05/11/2026): 3 entidades existentes alteradas; 9 domínios novos em Cad_Classe_Sistema e 2 que saem; o participante da instituição financeira (documento 176) e a UF opcional e a identidade dos códigos de receita de ICMS (documento 172).*

*Revisão 79 --- consolidação da revisão 31 do dicionário (documentos 150, 157, 170 e 173, com as respostas de Alberto de 04/11/2026): 8 entidades novas (anexo, seção 36); 7 entidades existentes alteradas; 5 domínios novos em Cad_Classe_Sistema e 14 valores novos em campo_criterio_regra e componente_base_calculo_ibs_cbs (documentos 150, 157 e 170); o catálogo de combustíveis do regime específico, a alíquota específica por unidade e os programas de apoio (8 entidades novas, documentos 170 e 173); os campos do documento fiscal e do endereço (documento 157, seção 8) e da alíquota (Fundamento_Legal e Situacao_Dado); o código reducao_cbs_transicao no domínio parametro_transicao.*

*Revisão 78 --- consolidação da revisão 30 do dicionário (documentos 156, 161, 164 e 168 e a Q138-3, com as respostas de Alberto de 03/11/2026): 3 entidades existentes alteradas; 19 domínios novos em Cad_Classe_Sistema (documentos 156, 164 e 168), o tipo Tipo_Municipio, os dois municípios-sentinela e o estado EX em Cad_Municipio (documento 168, G3) e os campos de Cad_Participante do documento 156.*

*Revisão 77 --- consolidação da revisão 29 do dicionário (documentos 138, 140, 152, 153, 155, 162, 163 e 165, com as respostas de Alberto de 29/10/2026 e de 03/11/2026): 4 entidades existentes alteradas; 7 domínios novos em Cad_Classe_Sistema mais 4 do documento 165 (documentos 138, 140, 153, 162 e 165), os tipos de evento 412140, 110001 e desfazimento_alienacao_abi, o domínio próprio do meio de pagamento do vínculo de pagamento (Q162-1) e a correção do texto de Indicador_Exclusivo_Ibs_Cbs no CFOP (Q162-2).*

*Revisão 76 --- consolidação da revisão 28 do dicionário (documentos 127, 152 e 153, com as respostas de Alberto de 29/10/2026): 1 entidades existentes alteradas; o valor id_natureza_operacao_cambial no resultado do Motor de Regras (documento 127, Q127-5).*

*Revisão 75 --- consolidação da revisão 27 do dicionário (documentos 146, 147, 148 e 149, com as respostas de Alberto de 29/10/2026): 2 entidades existentes alteradas; domínio categoria_receita_tef (17 categorias do art. 423), linha tef_saf em bloco_destino_baixa, e no Motor de Regras os resultados incidencia_tributo e id_aliquota com o campo ID_Imposto (documentos 147, 148 e 149).*

*Revisão 74 --- consolidação da revisão 26 do dicionário (documentos 116, 134, 135, 142, 143 e 144, com as respostas de Alberto de 28/10/2026): 2 entidades existentes alteradas; 15 domínios novos e a credencial do Portal Único em Cad_Autoridade_Fiscal_Credencial (documentos 142 a 144 e 116).*

*Revisão 73 --- consolidação da revisão 25 do dicionário (documentos 94, 99, 107, 116, 120, 123 a 129 e 132, com as respostas de Alberto de 26 e 27/10/2026): 1 entidades novas (anexo, seção 35); 5 entidades existentes alteradas; um indicador do identificador da instituição financeira (ISPB ou BIC/SWIFT) e da conta (documento 129), os dados do banco intermediário do fornecedor (documento 124), a natureza jurídica na situação cadastral, o CNPJ da pessoa física (documento 116), dois domínios novos em Cad_Classe_Sistema e a área de inconsistências.*

*Revisão 72 --- consolidação da revisão 24 do dicionário (documentos 93, 96, 118, 119, 120 e 121, com as respostas de Alberto de 22/10/2026 e de 26/10/2026): 2 entidades existentes alteradas; um domínio novo (indicador_aliquota_csll_ecf) em Cad_Classe_Sistema e 8 casas decimais na cotação da série (documentos 93 e 119).*

*Revisão 71 --- consolidação da revisão 23 do dicionário (documentos 113 e 114, com as respostas de Alberto de 26/10/2026 (Q113-6 e Q114-1 a Q114-4)): 1 entidades existentes alteradas; um valor novo no domínio Origem_Tipo do lote contábil (encontro_contas) (documento 114).*

*Revisão 70 --- consolidação da revisão 22 do dicionário (documentos 110, 111 e 112, com as respostas de Alberto de 26/10/2026): 2 entidades existentes alteradas; um domínio novo (bloco_destino_baixa) em Cad_Classe_Sistema e dois campos na série de cotação: marca da série do fechamento e onde pegar a cotação (documentos 111 e 112).*

*Revisão 69 --- consolidação da revisão 21 do dicionário (documentos 100 a 106, com as respostas de Alberto de 22/10/2026): 3 entidades existentes alteradas; condição de residência do participante e banco e conta no exterior (documentos 100 e 106).*

*Revisão 68 --- consolidação da revisão 20 do dicionário (respostas de Alberto de 22/10/2026 ao documento 96 (Q96-6, Q96-13 e Q96-14)): 2 entidades existentes alteradas; tipo do lançamento contábil em três valores e regra do lote (D-N343, Q96-13 e Q96-14).*

*Revisão 67 --- consolidação da revisão 19 do dicionário (documento 90 aprovado por Alberto em 21/10/2026 e decisões do documento 91 respondidas): 2 entidades existentes alteradas; cinco domínios novos em Cad_Classe_Sistema e um que sai (modo_composicao_noturna); regra de fornecimento gratuito no participante (documento 90).*

*Revisão 66 --- consolidação da revisão 18 do dicionário (documento 91, decisões D-N327 a D-N331, aprovadas por Alberto em 20/10/2026): 1 entidades existentes alteradas; dois domínios novos em Cad_Classe_Sistema (forma_tributacao_ecf e tipo_entidade_imune_ecf; anexo).*

*Revisão 65 --- consolidação da revisão 17 do dicionário (documentos 84 a 88, decisões D-N259 a D-N262, D-N264 a D-N266, D-N270 a D-N277, D-N279, D-N291 a D-N294, D-N297 a D-N300, D-N304 a D-N315 e D-N317 a D-N325, aprovadas por Alberto em 20/10/2026): 5 entidades existentes alteradas; seis domínios novos em Cad_Classe_Sistema, ampliação de indicador_perfil_ecf (9 para 28 valores) e de parametro_ecf, e a regra de idoneidade na situação cadastral do participante (anexo).*

*Revisão 64 --- consolidação da revisão 16 do dicionário (documentos 80 e 82, decisões D-N236 a D-N240 e D-N243 a D-N248, aprovadas por Alberto em 19/10/2026): 1 entidades existentes alteradas; tipo de documento do R-2010 conferido no leiaute 2.1.2b: não existe, sem linha do Reinf (documentos 80 e 82, D-N239).*

*Revisão 63 --- consolidação da revisão 14 do dicionário (documento 76, decisões D-N225 a D-N230, aprovadas por Alberto em 19/10/2026): 1 entidades existentes alteradas; dois domínios novos em Cad_Classe_Sistema (anexo).*

*Revisão 62 --- consolidação da revisão 13 do dicionário (documento 75, decisões D-N215 a D-N224, aprovadas por Alberto em 19/10/2026): 4 entidades existentes alteradas; três domínios novos em Cad_Classe_Sistema (anexo), campos de pessoa física, dependente e estrangeiro exigidos pelo S-2200.*

*Revisão 61 --- consolidação da revisão 12 do dicionário (documento 74, decisões D-N202 a D-N214, aprovadas por Alberto em 19/10/2026): textos de Cad_Aliquota (Q72-4 respondida), do domínio parametro_transicao (27 valores) e do domínio tipo_hora_ponto (7 valores).*

*Revisão 60 --- consolidação da revisão 11 do dicionário (documento 72, decisões D-N191 a D-N201, aprovadas por Alberto em 19/10/2026): 4 entidades existentes alteradas; dois domínios novos em Cad_Classe_Sistema (anexo, seção 26). O dicionário passa de 890 para 888 entidades.*

*Revisão 59 --- consolidação da revisão 10 do dicionário (documento 69, decisões D-N178 a D-N190, aprovadas por Alberto em 18/10/2026): 4 entidades existentes alteradas; um domínio novo em Cad_Classe_Sistema. O dicionário passa de 883 para 890 entidades.*

*Revisão 58 --- consolidação da revisão 9 do dicionário (documento 67, decisões D-N169 a D-N177, aprovadas por Alberto em 13/10/2026): 1 entidades existentes alteradas; cinco domínios novos em Cad_Classe_Sistema e dois ampliados. O dicionário passa de 874 para 883 entidades.*

*Revisão 57 --- consolidação da revisão 8 do dicionário (documento 65, D-N161 a D-N168, aprovadas por Alberto em 13/10/2026): dois domínios do documento 61 têm valores corrigidos pelo texto oficial da LC 214 (motivo_estoque_sem_credito_anterior e motivo_inelegibilidade_estoque_cbs).*

*Revisão 56 --- consolidação da revisão 7 do dicionário (documentos 59, 60 e 61; decisões D-N140 a D-N147 e D-N154 a D-N160, aprovadas por Alberto em 13/10/2026): 1 entidades existentes alteradas; treze domínios novos em Cad_Classe_Sistema. O dicionário passa de 857 para 874 entidades.*

*Revisão 55 --- consolidação da revisão 6 do dicionário (documento 62, NF-e ABI; decisões D-N148 a D-N153, aprovadas por Alberto em 13/10/2026): 2 entidades existentes alteradas; onze domínios novos em Cad_Classe_Sistema e o domínio tipo_evento_dfe ampliado. O dicionário passa de 846 para 857 entidades.*

*Revisão 54 --- consolidação da revisão 5 do dicionário (documentos 48 a 50 e 53 a 57; decisões D-N106 a D-N117 e D-N125 a D-N139, aprovadas por Alberto em 13/10/2026): 1 entidades novas (anexo, seção 21); 4 entidades existentes alteradas; quatro domínios novos e três ampliados em Cad_Classe_Sistema. O dicionário passa de 837 para 846 entidades.*

*Revisão 53 --- consolidação da revisão 4 do dicionário (documento 51: LC 224/2025, Mafon 2024 e 2025; decisões D-N118 a D-N124, aprovadas por Alberto em 12/10/2026): 3 entidades existentes alteradas; dois domínios novos em Cad_Classe_Sistema. O dicionário passa de 829 para 837 entidades.*

*Revisão 52 --- consolidação da revisão 3 do dicionário (documentos 33 a 46, aprovada por Alberto em 12/10/2026): 37 entidades novas (anexo, seção 19); 19 entidades existentes alteradas; novos domínios em Cad_Classe_Sistema. O dicionário passa de 543 para 829 entidades, construída junto com a Fase 0 e os demais módulos alterados.*

*Revisão 51 --- Descanso semanal remunerado e feriado ponte (P-42), por comando "consolidar" de Alberto em 05/10/2026, construída junto com Folha & RH 21: Cad_Feriado ganha Natureza e Vale_Descanso_Trabalhista (a carga bancária do Banco Central inclui dias que não são feriado trabalhista, como o Carnaval). Nenhuma entidade nova na Fase 0.*

*Revisão 50 --- Achados R-1 a R-7 da revisão final cruzada (documento 30,
04/10/2026), construída junto com Contabilidade & Fiscal 21, Compras 20,
CRM & Vendas 16 e Produção 14: removidos de Cad_Classe_Sistema.Dominio os
valores outro (sem uso) e natureza_conta (a Natureza de
Cad_Conta_Contabil é enumeração); exceção da seção 2.2 para as onze
entidades de janela de vigência referenciadas por outras. Nenhuma
entidade nova.*

*Revisão 49 --- Correções de nomenclatura da auditoria de 04/10/2026
(documento 29), construída junto com Folha & RH 20, Contabilidade &
Fiscal 20, CRM & Vendas 15 e Portal do Cliente 3:
Cad_Participante_Historico_Hierarquia_Comercial.Cargo_Comercial passa a
ID_Cargo_Comercial e Mov_Portal_Chamado.Tipo_Chamado passa a
ID_Tipo_Chamado (todo campo de referência a Cad_Classe_Sistema leva o
prefixo ID_, seção 2); valores de enumeração sem acento: em_qualificacao
(Cad_Pre_Cadastro.Status) e contem (Cad_Motor_Regra_Criterio.Operador).
Nenhuma entidade nova.*

*Revisão 48 --- Ajustes da Folha trazidos pela NT 07/2026 do eSocial
(documento 28), construída junto com Folha & RH 19: Cad_Participante_Historico_Salario ganha Unidade_Pagamento e Descricao_Salario_Variavel
(undSalFixo e dscSalVar do S-2200 e do S-2206, mensalista e horista);
domínio novo motivo_afastamento_esocial em Cad_Classe_Sistema (Tabela
18 do eSocial); entrada esocial_tabela_18 em Cad_Tabela_Oficial e carga
das naturezas de rubrica 4052, 4053, 9928 e 9929. Nenhuma entidade
nova.*

*Revisão 47 --- Bloco 5 da validação geral (MIT, DCTFWeb e recolhimento
dos tributos federais), construída junto com Contabilidade & Fiscal 19,
Folha & RH 18 e Contas a Pagar/Receber 13: novas Cad_Feriado,
Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e Cad_Regra_Vencimento (com
vigência); três domínios novos em Cad_Classe_Sistema (categoria_dctfweb,
qualificacao_pj_mit e motivo_suspensao) e valores novos em
tipo_evento_esocial, meio_recolhimento_tributo e campo_criterio_regra;
Mov_Lote_Lancamento ganha dois valores de Origem_Tipo e
ID_Lote_Estornado; três entradas em Cad_Tabela_Oficial.*

*Revisão 46 --- Bloco 4 da validação geral (EFD-Reinf e cadastro do
empregador do eSocial), construída junto com Contabilidade & Fiscal 18,
Folha & RH 17, Fase 8 --- Jurídico 2, Compras e CRM & Vendas: nova
Cad_Ente_Federativo_Responsavel (cadastro oficial com identidade +
versão, comum ao S-1000 e ao R-1000); seis domínios novos em
Cad_Classe_Sistema (classificacao_tributaria_contribuinte,
tipo_evento_reinf, forma_tributacao_exterior,
relacao_fonte_pagadora_exterior, grupo_natureza_rendimento e
codigo_ajuste_cprb) e a troca dos valores de tipo_retencao_pagamento;
blocos de fechamento reinf_previdenciario e reinf_retencoes; catálogo de
tabelas oficiais da Reinf, dos entes federativos e dos códigos de
receita; Cad_Produto_Servico ganha ID_Cprb_Atividade. Desvio do que
Alberto escolheu: o EFR fica na Fase 0, e não em Folha & RH, porque dois
módulos o consomem.*

*Revisão 45 --- Bloco 3 da validação geral do dicionário (folha e
eSocial, jurídico), construída junto com as demais revisões do bloco:
Cad_Usuario_Escopo, escopo genérico de acesso por usuário, que aposenta
Cad_Regua_Aprovador_Escopo (e, nos módulos, Cad_Estoque_Escopo_Usuario e
Cad_Rh_Escopo_Usuario); Cad_Dado_Sensivel e Mov_Acesso_Dado_Sensivel,
com a nova ação ver_dado_sensivel em Cad_Permissao;
Cad_Participante_Dados_Pessoa_Fisica, Cad_Participante_Deficiencia (uma
linha por deficiência, cada uma com a sua data de início) e
Cad_Participante_Estrangeiro, com Sexo e Cor_Raca saindo de
Cad_Participante; Cad_Participante_Documento_Fiscal com emissão, estado
emissor e validade e Cad_Participante_Endereco com o tipo residencial;
ID_Ato_Societario em Cad_Empresa_Socio e em Cad_Empresa_Responsavel
(esta também com ID_Procuracao, o papel encarregado_dados e sem
Registro_Crc); Cad_Pre_Cadastro com Dados_Basicos desmembrado e o
consentimento calculado a partir da Fase 8; Cad_Documento_Classe com
marco inicial da guarda, fundamento legal e categoria sensível, e
Cad_Documento_Retencao com ID_Processo no lugar de
Sob_Processo_Judicial; oito novos valores de Origem_Tipo em
Mov_Lote_Lancamento, o bloco de fechamento juridico e três novos
gatilhos de aprovação; mecanismo de validação de dados legais
provisórios pela régua de aprovação (área validacao_dado_legal); 33
domínios novos em Cad_Classe_Sistema (30 do Bloco 3, mais area_rh,
tipo_servico_lote_cnab e tipo_deducao_dere, que já eram usados por
campos e faltavam na lista), com rubrica_esocial e
tipo_afastamento_esocial aposentados, e quatro tipos novos de
notificação.*

*Revisão 44 --- ajustes dos pontos em aberto do Bloco 2, a partir das
respostas de Alberto, construídos junto com a revisão 16 de
Contabilidade & Fiscal: dois domínios novos em Cad_Classe_Sistema
(forma_opcao_regime_imobiliario e meio_recolhimento_tributo) para os
parâmetros da opção pelo regime especial de imóveis e para o meio de
recolhimento da apuração imobiliária; código da obra e CIB de
Cad_Local_Operacao com 30 caracteres como tamanho definitivo.*

*Revisão 43 --- Bloco 2 (fiscal) da validação geral do dicionário pedida
por Alberto, construído junto com as revisões correspondentes de Compras
(17), CRM & Vendas (12) e Contabilidade & Fiscal (15): produto e serviço
(atributos fiscais do produto, conversão de unidade, CEST, Código de
Tributação Nacional da NFS-e), local da operação para o IBS e a CBS
(Cad_Local_Operacao), habilitação em regimes especiais federais por
linha do pedido (Cad_Habilitacao_Regime_Especial: REIDI e REPES),
alíquotas por estado e município e o indicador de alíquota de
referência, ECD e ECF (natureza da conta, signatários, quadro
societário), o rastro das decisões do Motor de Regras com sugestão de
tratamento e aprendizado com aprovação (Mov_Decisao_Motor, \_Contexto,
\_Precedente, Mov_Motor_Regra_Sugestao e \_Criterio,
Cad_Motor_Aprendizado_Parametro), e cargas das tabelas oficiais
generalizadas (Cad_Tabela_Oficial, Mov_Carga_Tabela_Oficial, em lugar de
Mov_Classificacao_Mercadoria_Carga); 39 domínios novos em
Cad_Classe_Sistema.*

*Revisão 42 --- construída junto com a revisão 42 da Fase 0: tipo lógico
\"código (n)\" (seção 2.6) aplicado a todos os campos de identificação
--- os zeros à esquerda fazem parte do código, pedido de Alberto;
Cad_NCM substituído por um cadastro genérico de classificação de
mercadorias, com a estrutura completa do Portal Único (pai e filho,
sintético e analítico), seções do SH e harmonização com CN, TARIC, HTSUS
e China pelo SH6 (Cad_Nomenclatura_Mercadoria,
Cad_Nomenclatura_Mercadoria_Pais, Cad_SH_Secao,
Cad_Classificacao_Mercadoria, Cad_Classificacao_Mercadoria_Sucessao,
Mov_Classificacao_Mercadoria_Carga,
Cad_Produto_Servico_Classificacao_Exterior); o NCM como base do Imposto
Seletivo (Cad_NCM_Imposto_Seletivo) e os Ex da TIPI (Cad_NCM_Ex_Tipi);
facilitadores de preenchimento por CEP e CNPJ (Receita Federal, Junta
Comercial) com o registro da consulta (Mov_Consulta_Cadastro_Externo e
\_Campo); e-mail com tamanho e validação.*

*Revisão 41 --- Bloco 1 (fundação) da validação geral do dicionário
pedida por Alberto (\"validação geral, analisando duplicidade, verificar
as tabelas com as bases de referência da Receita Federal, IBGE,
SPEDs\"), com as decisões D-1 a D-4 e os pontos confirmados por ele: (1)
vigência explícita em toda tabela (Vigencia_Inicio, Vigencia_Fim,
Motivo_Vigencia), fim inclusivo e sempre preenchido --- 31/12/9999
quando indefinido, para as consultas não tratarem nulo ---, e par
identidade + versão nos cadastros mestres referenciados (seção 2); (2)
cadastros oficiais: nome muda em nova versão, código novo é sempre
registro novo, com tabela de sucessão própria de cada cadastro; Cad_Pais
pelos códigos BACEN, Siscomex e ISO; Cad_Estado e Cad_Municipio só
brasileiros, município amarrado à UF e com código SIAFI; distinção entre
país renomeado, país extinto e mudança real de país; (3) a matriz e as
filiais passam a ser participantes --- CNPJ, endereço (agora com CEP) e
inscrições uma única vez; nova Cad_Participante_Inscricao; quatro
entidades de endereço e inscrição da empresa e da filial aposentadas;
(4) Cad_Imposto como único catálogo de tributos (domínio tipo_tributo
aposentado); nova Cad_Instituicao_Financeira (COMPE e ISPB); tipo do
item do SPED no produto; (5) campos compostos desmembrados e regra
permanente de um campo, uma informação; chaves primárias declaradas;
tipos lógicos competência e CNPJ alfanumérico; (6) saldos contábeis
guardados por período fechado (Mov_Saldo_Contabil/\_Dimensao), sequência
de fechamento por filial e entre blocos, reabertura em cascata e
histórico de fechamento (Mov_Periodo_Fechamento_Evento).*

*Revisão 40 --- detalhamento de campos de quatro cadastros oficiais,
pedido por Alberto ao notar que Cad_NCM/Cad_CFOP estavam com \"a
estrutura somente o id\" nos documentos do modelo entidade-relacional
(na verdade um problema de exibição daqueles documentos, não do
dicionário --- ver a nota correspondente; mas a pergunta expôs uma
lacuna real de campos): pesquisada a estrutura oficial publicada por
cada órgão responsável e alinhados os quatro cadastros a ela --- (1)
Cad_CFOP (seção 2) ganha Titulo (denominação curta, que a própria tabela
oficial passou a publicar separada da Descrição na versão 2.10 da Nota
Técnica 2023.002) e nove indicadores booleanos (NFe, Comunicação,
Transporte, Devolução, Retorno, Anulação, Remessa, Combustível,
Exclusivo IBS/CBS), todos publicados pela tabela oficial de CFOP --- os
indicadores de Devolução/Retorno/Remessa em particular permitem ao Motor
de Regras e aos módulos de Compras/CRM & Vendas consultar o cadastro
diretamente em vez de manter lista solta de códigos na regra de negócio;
(2) Cad_NCM (seção 2) ganha Aliquota_Ipi (a alíquota nacional da TIPI,
intrínseca à classificação, diferente do Cad_Aliquota genérico que cobre
tributos variáveis por UF/regime) e Unidade_Estatistica (unidade oficial
do Siscomex, confirmada como necessária --- a Mlegate opera comércio
exterior); (3) Cad_CNAE (seção 5) ganha Secao (nível de agrupamento mais
alto da hierarquia oficial do IBGE/CONCLA, mesmo padrão do campo Grupo
já usado em Cad_Natureza_Juridica, confirmado por Alberto); (4)
Cad_Moeda (seção 2) ganha Casas_Decimais e Codigo_Numerico_ISO --- gap
identificado por mim ao pesquisar a estrutura ISO 4217 (não pedido por
Alberto): o dicionário não guardava, até esta revisão, a quantidade de
casas decimais de cada moeda, necessária para arredondar corretamente um
lançamento multi-moeda*

*Revisão 39 --- rodada de correção e fechamento decorrente da revisão
geral de módulos pedida por Alberto (\"revisão geral em relação a
relacionamentos dos módulos, eventuais redundâncias\... a parte de
contabilizações passando por todos os módulos\"): (1) Cad_Classe_Sistema
(seção 3) ganha, de fato, os onze domínios eSocial/RH que já eram
citados na tabela da seção 16 mas nunca tinham sido incluídos no enum
(cbo, categoria_trabalhador_esocial, motivo_desligamento_esocial,
tipo_evento_esocial, rubrica_esocial, tipo_afastamento_esocial,
tipo_estabilidade_provisoria, codigo_suspensao_esocial,
categoria_remuneratoria_verba, tipo_dependente_esocial) e mais um órfão
até então nem citado (tipo_beneficio_rh); (2)
Mov_Aprovacao_Instancia.Origem_Tipo (seção 9) ganha
contrato_aquisicao/contrato_venda, já usados por Gestão de Contratos mas
nunca incluídos aqui; (3) Mov_Lote_Lancamento.Origem_Tipo (seção 10)
ganha oito novos valores --- dois para o fechamento do Ativo Imobilizado
(depreciacao_ativo_imobilizado, manutencao_ativo_capitalizada: a base de
cálculo já existia, faltava o rótulo consultável), cinco para o novo
custeio de Produção em tempo real (producao_consumo_material,
producao_custo_indireto, producao_custo_mao_obra_direta,
producao_custo_terceiro, producao_entrada_produto_acabado --- ver módulo
de Produção) e um para a nova reclassificação periódica de curto/longo
prazo de Contas a Pagar/Receber (reclassificacao_prazo_titulo); (4)
Cad_Empresa (seção 2) ganha Meses_Limite_Curto_Prazo, parâmetro por
empresa (não fixo em código) que decide quando um título de longo prazo
passa a ser de curto prazo; (5) corrigida a citação desatualizada da
seção 18 (\"Folha & RH revisão 10\" → revisão 13, atual)*

*Revisão 38 --- pequeno patch pedido pela especificação do novo módulo
Fase 7 Portal do Cliente: Cad_Classe_Sistema (seção 3) ganha o domínio
tipo_chamado_portal, cobrindo o motivo de abertura de um chamado do
cliente pelo portal --- aberto desde o início, a pedido de Alberto
(\"não os chamados não tem que ficar restrito a devolução, pois temos
garantia de produtos que pode ser a solicitação de um reparo\"), para
não travar numa lista fechada quem sabe qual outro motivo o cliente vai
precisar abrir no futuro. Nenhuma outra mudança estrutural nesta revisão
--- o restante do Portal do Cliente reaproveita, sem alteração, os
motores já existentes (Usuários e Permissões, seção 13; GED, seção 11) e
as entidades de negócio já especificadas em outros módulos (CRM &
Vendas, Expedição, Contas a Pagar/Receber, Produção); ver seção 16 e o
documento próprio daquele módulo*

*Revisão 37 --- generalização do período de fechamento (seção 10),
pedida por Alberto a partir de um ponto levantado em Gestão de Contratos
(\"o período de fechamento dos contratos tem que ser independente do
contábil\") e estendida por ele para \"todos os módulos\", cada um com
período próprio e independente, mas visível num painel único:
Cad_Periodo_Contabil/Cad_Periodo_Contabil_Filial generalizam para
Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial, ganhando ID_Bloco
(novo Cad_Bloco_Fechamento, o catálogo dos \"blocos\" que Alberto pediu
para diferenciar cada módulo) --- mesma mecânica de cascata
Empresa→Filial e mesmo fail-closed já usados para Contabilidade; unifica
as TRÊS implementações independentes que o dicionário já tinha
reinventado (período contábil aqui, Cad_Rh_Periodo_Folha em Folha & RH,
Cad_Estoque_Periodo_Custo_Medio em Estoque) e estende a mais oito blocos
(Compras, Vendas, Produção, Expedição, Tesouraria, Planejamento &
Orçamento, Ativo Imobilizado, Gestão de Contratos), cada um com o
comportamento específico de fechamento detalhado no próprio documento do
módulo; painel único é consulta, sem entidade nova*

*Revisão 36 --- Cad_Obra (seção 14) encolhido para só a classificação
PAIC (Natureza, Tipo_Obra, Modalidade, Area_Construida_M2), amarrado por
ID_Contrato a Cad_Gestao_Contrato (Fase 6) em vez de ter cabeçalho
próprio; Mov_Obra_Medicao/Mov_Obra_Medicao_Item aposentados ---
duplicavam o mecanismo de medição que passou a ser único e transversal
às duas posições (Contratante/Contratado) em
Mov_Gestao_Contrato_Medicao, construído junto com a revisão 4 daquele
módulo, por decisão explícita de Alberto de não manter dois mecanismos
fazendo a mesma coisa*

*Revisão 35 --- novo transversal Índices e Taxas de Câmbio (seção 15),
pedido por Alberto para reajuste de contrato por índice e para fechar a
lacuna de histórico de câmbio hoje ad hoc na Variação Cambial:
Cad_Serie_Cotacao (índice financeiro ou taxa de câmbio, mesma
estrutura) + Mov_Serie_Cotacao_Valor (histórico por data, origem manual
ou automática, antecipando busca nos órgãos emissores --- IBGE, Banco
Central, Receita Federal); construído junto com o patch em Contabilidade
& Fiscal (Variação Cambial, revisão 11) e Produção (revisão 8) e o novo
documento Fase 6 --- Gestão de Contratos*

*Revisão 34 --- dois ajustes pedidos por Alberto: nova
Cad_Natureza_Juridica (catálogo oficial CONCLA/IBGE de natureza
jurídica, com vigência própria) e Cad_Empresa ganha
ID_Natureza_Juridica; Cad_Participante.Regime_Tributario ganha o valor
\"mei\", fechando uma lacuna já referenciada em prosa na Fase 2 (Split
Payment e DeRE mencionam MEI, mas não havia como marcar estruturalmente
um participante como MEI)*

*Revisão 33 --- patch pedido pela consolidação do módulo Fase 5 Folha &
RH (Portal do Colaborador, dependentes, tabela salarial):
Cad_Participante_Dependente ampliada --- Data_Nascimento, CPF,
Incapaz_Permanente, Cursando_Ensino_Superior_Tecnico,
Renda_Anual_Declarada, ID_Tipo_Dependente (domínio eSocial aberto,
substitui Grau_Parentesco) e Elegivel_Salario_Familia (elegibilidade
agora calculada automaticamente); Cad_Participante_Historico_Salario
ganha ID_Step_Tabela_Salarial e Justificativa_Fora_Tabela;
Cad_Classe_Sistema ganha o domínio tipo_dependente_esocial*

*Revisão 32 --- patch pedido pela consolidação do módulo Fase 5 Folha &
RH (transferência de colaborador entre filiais, empréstimo entre
áreas/filiais, substituição de função, dissídio coletivo e piso de
salário mínimo): nova Cad_Participante_Historico_Filial (filial atual de
um vínculo passa a ser derivada, nunca mais campo fixo);
Cad_Participante_Historico_Departamento/Filial ganham Tipo_Alocacao
{definitiva, emprestimo} + Data_Fim_Prevista;
Cad_Participante_Historico_Cargo ganha Tipo_Alocacao {definitiva,
substituicao} + Data_Fim_Prevista + Valor_Diferencial;
Cad_Participante_Historico_Salario ganha Origem_Alteracao {individual,
reajuste_coletivo, ajuste_salario_minimo}; Cad_Filial ganha
ID_Categoria_Sindical_Padrao*

*Revisão 31 --- patch pedido pela especificação do processo de
Recrutamento e Seleção (Fase 5 --- Folha & RH, nova seção 2):
Cad_Participante_Historico_Cargo perde os campos soltos
Cargo(texto)/ID_Cbo/Nivel_Lideranca, ganha ID_Cargo (referência ao novo
cadastro de cargo da empresa, Cad_Rh_Cargo); Cad_Pre_Cadastro ganha os
campos de consentimento/descarte de dados de candidato exigidos pela
LGPD (Consentimento_Banco_Talentos, Data_Consentimento,
Data_Descarte_Previsto); Mov_Pre_Cadastro_Conversao ganha
ID_Vaga_Candidato; Mov_Aprovacao_Instancia.Origem_Tipo ganha
abertura_vaga*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Introdução

Este documento é a continuação técnica do \"Documento Analítico e Ordem
de Desenvolvimento\": ali ficou definido que a Fase 0 --- cadastro
único, vigência, motor de regras, régua de aprovação, dimensões
contábeis e GED --- é a base que todo módulo de negócio das fases
seguintes reaproveita, e que por isso deve ser modelada antes de
qualquer módulo funcional. Este documento cumpre essa etapa: descreve as
entidades de dados desses seis motores, seus campos e o relacionamento
entre eles.

O nível aqui é lógico, não físico --- não define tipo de banco de dados,
tipo de coluna nativo, nem índice. O objetivo é fixar a estrutura e o
vocabulário antes de qualquer decisão de tecnologia, para que a
especificação de cada módulo de negócio, a partir da Fase 1, possa
simplesmente referenciar estas entidades por chave estrangeira em vez de
redescrevê-las --- exatamente a estratégia de \"simultâneo por módulo,
dentro da ordem de fase\" combinada para este trabalho.

Convenção adotada em todo o documento: toda entidade tem um
identificador único como chave primária (o tipo físico --- sequencial,
UUID, ou outro --- fica para a especificação de banco) e carrega, de
forma implícita e não repetida tabela a tabela, os quatro campos de
auditoria já estabelecidos como princípio transversal do sistema:
criado_por, criado_em, atualizado_por, atualizado_em.

Duas convenções de nomenclatura, aplicadas em todo o dicionário: (1)
toda tabela de cadastro --- dado mestre, relativamente estável ---
recebe o prefixo \"Cad\_\"; toda tabela de movimentação --- o registro
de um evento ou transação --- recebe o prefixo \"Mov\_\"; (2) todo campo
identificador é escrito com o prefixo \"ID\_\" antes do nome (ex.:
ID_Participante), em vez de sufixo \"\_id\" ao final.

Nota sobre escopo: a movimentação de Estoque continua fora do Fase 0 e
será modelada quando o módulo de Estoque (Fase 1) for especificado; o
que segue aqui é só o cadastro-base de Produto/Serviço, não o movimento
de estoque em si --- decisão combinada com Alberto na revisão anterior.

2\. Padrão de vigência (convenção geral)

Revisado por inteiro na revisão 41, a partir da validação geral do
dicionário pedida por Alberto. Vigência não é uma entidade --- é um
padrão estrutural aplicado a qualquer entidade cujo valor muda ao longo
do tempo sem que a identidade do registro mude. Até a revisão 40, os
campos de vigência eram implícitos e não apareciam nas tabelas; a partir
desta revisão, toda entidade com \"Vigência: sim\" lista os campos na
própria tabela, com o mesmo nome em todo o dicionário.

2.1. Os três campos de vigência

Vigencia_Inicio (data, obrigatória): primeiro dia em que a versão vale.
Vigencia_Fim (data, obrigatória): último dia em que a versão vale --- o
fim é inclusivo (\"válido até 18/04/2018\" vale também no dia 18; a
versão seguinte começa no dia 19). Motivo_Vigencia (texto, opcional):
por que a versão foi criada.

-   Fim sempre preenchido, definido por Alberto: quando o fim é
    indefinido, Vigencia_Fim = 31/12/9999 --- uma data válida --- em vez
    de vazio, para que as consultas não precisem tratar valor nulo. A
    data 31/12/9999 é reservada: nenhuma vigência real termina nela, e a
    tela mostra \"indefinido\".

-   Leitura da versão válida numa data: data do fato BETWEEN
    Vigencia_Inicio AND Vigencia_Fim --- uma única comparação, sem \"OR
    Vigencia_Fim IS NULL\" nem função sobre a coluna, que impedem o uso
    do índice. Uma obrigação ou cálculo nunca lê o registro mais
    recente; lê a versão cuja janela contém a data do fato gerador.

-   Encerrar uma versão é trocar o 31/12/9999 pela data real; a versão
    seguinte nasce com Vigencia_Inicio no dia seguinte e Vigencia_Fim =
    31/12/9999. Para o mesmo registro, as janelas não se sobrepõem;
    lacuna só existe quando o registro deixa de existir (ex.: país
    extinto).

-   Índice padrão em toda tabela com vigência: (chave do registro,
    Vigencia_Inicio, Vigencia_Fim); único em (chave do registro,
    Vigencia_Inicio).

-   Vale só para o trio de vigência. Datas de negócio que ainda podem
    não ter acontecido (ex.: Data_Desligamento de um vínculo,
    Data_Conclusao de uma ordem) continuam vazias até o fato ocorrer ---
    ali vazio significa \"ainda não ocorreu\", não \"indefinido\".

2.2. Identidade e versão

Dois tipos de entidade com vigência, pelo critério de serem ou não
referenciadas por outras entidades. (1) Cadastro mestre referenciado ---
fisicamente um par: a identidade (Cad_X), com o ID único que as outras
tabelas referenciam e, nos cadastros oficiais, o código oficial (chave
natural, marcada \"identidade\" no tipo); e a versão (Cad_X_Versao), com
o ID da versão, o trio de vigência e todos os demais campos. As FKs
apontam sempre para o ID da identidade e são resolvidas pela data do
fato. Nas tabelas deste dicionário o par aparece como uma única tabela
lógica, com o ID da versão logo abaixo do ID. (2) Histórico ou
associação com vigência (ex.: Cad_Participante_Historico_Cargo,
Cad_Usuario_Perfil, Cad_Grupo_Economico_Membro): cada linha já é um
período; não há identidade separada; a chave primária é o ID da própria
linha e a combinação chave de negócio + Vigencia_Inicio é única.

Exceção registrada na revisão 50 (achado R-5 do documento 30): dez
entidades desse segundo tipo são referenciadas por outras e continuam
sem identidade separada --- Cad_Empresa_Responsavel, Cad_Empresa_Socio,
Cad_Presuncao_Acrescimo, Cad_Regra_Imobiliaria,
Cad_Regra_Imobiliaria_Composicao,
Cad_Rh_Pensao_Alimenticia, Mov_Rh_Processo_Trabalhista,
Mov_Processo_Juizo, Mov_Processo_Prognostico e Mov_Processo_Suspensao.
A referência aponta para o ID da própria linha: nas Mov_ cada linha é um
evento, e a linha referenciada é a que o fato escolheu; em
Cad_Regra_Imobiliaria e em Cad_Regra_Imobiliaria_Composicao a
composição herda a vigência da regra e é resolvida pelo período da
própria filha; nas demais, quem referencia escolhe a linha do período
que vale na data do fato. Quem precisar de uma referência estável ao
longo dos períodos deve promover a entidade a cadastro mestre
(identidade + versão), como nos demais casos.

*Cadastros mestres com identidade + versão: Cad_Pais, Cad_Estado,
Cad_Municipio, Cad_Nomenclatura_Mercadoria, Cad_SH_Secao,
Cad_Classificacao_Mercadoria, Cad_NCM_Ex_Tipi, Cad_CFOP, Cad_Moeda,
Cad_NBS, Cad_Natureza_Juridica, Cad_CNAE, Cad_Classe_Sistema,
Cad_Participante, Cad_Participante_Endereco, Cad_Participante_Email,
Cad_Participante_Dependente, Cad_Produto_Servico,
Cad_Produto_Servico_Dimensao_Valor, Cad_Destinacao, Cad_Empresa,
Cad_Filial, Cad_Instituicao_Financeira, Cad_Imposto, Cad_Aliquota,
Cad_Motor_Regra, Cad_Regua_Aprovacao, Cad_Regua_Faixa,
Cad_Regua_Aprovador, Cad_Dimensao_Contabil_Valor, Cad_Plano_de_Contas,
Cad_Conta_Contabil e Cad_Ativo_Imobilizado_Classe e Cad_Dado_Sensivel, Cad_Ente_Federativo_Responsavel,
Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e Cad_Regra_Vencimento (nesta
Fase 0); e, nos módulos, Cad_Orcamento (Planejamento),
Cad_Estrutura_Producao, Cad_Estrutura_Producao_Fase e Cad_Equipamento
(Produção), Cad_Conta_Bancaria, Cad_Regua_Cobranca e
Cad_Regua_Cobranca_Faixa (Tesouraria), Cad_Cst, Cad_Cclasstrib,
Cad_Calendario_Transicao,
Cad_Cod_Trib_Dere, Cad_Plano_Referencial_Conta,
Cad_Estrutura_Demonstrativo, Cad_Participacao_Societaria,
Cad_Natureza_Rendimento, Cad_Cprb_Atividade e Cad_Entidade_Ligada_Reinf
(Contabilidade & Fiscal), Cad_Rh_Cargo, Cad_Rh_Verba, Cad_Rh_Beneficio,
Cad_Rh_Categoria_Sindical, Cad_Rh_Tabela_Salarial e demais cadastros de
Folha & RH referenciados, Cad_Gestao_Contrato_Item,
Mov_Gestao_Contrato_Medicao e Mov_Gestao_Contrato_Entregavel (Gestão de
Contratos), Cad_Rh_Codigo_Incidencia e Cad_Rh_Lotacao_Tributaria (Folha
& RH, revisão 45) e Cad_Processo, Cad_Lgpd_Tratamento,
Cad_Politica_Uso_Equipamento e Cad_Procuracao (Fase 8 --- Jurídico).*

2.3. Cadastros oficiais: nome muda, código não

Confirmado por Alberto: troca de código oficial é sempre um registro
novo, para manter o histórico. Só o nome ou a descrição mudou → nova
versão do mesmo registro, mesmo código. O código mudou (novo,
desdobrado, fundido ou substituído) → registro novo, com o antigo
encerrado por Vigencia_Fim e nunca apagado, ligado ao novo por uma
tabela de sucessão própria de cada cadastro (Cad_Pais_Sucessao,
Cad_Municipio_Sucessao, Cad_Classificacao_Mercadoria_Sucessao,
Cad_CFOP_Sucessao, Cad_Moeda_Sucessao, Cad_NBS_Sucessao,
Cad_Natureza_Juridica_Sucessao, Cad_CNAE_Sucessao; Cad_Cst_Sucessao e
Cad_Cclasstrib_Sucessao em Contabilidade & Fiscal). Uma tabela por
cadastro, e não uma genérica, para que o banco garanta as duas
referências.

Migração assistida: quando um código é encerrado, o sistema lista os
registros que ainda o usam (endereços com o país ou o município,
produtos com o NCM ou outra classificação de mercadoria, filiais com o
CNAE). Na sucessão 1 para 1, propõe a troca e o usuário confirma; no
desdobramento, o usuário escolhe o sucessor de cada um. Cada troca é uma
nova versão do registro afetado --- o histórico permanece, e documentos
antigos continuam com o código da época.

País --- três situações, definidas por Alberto, que não podem ser
tratadas igual: (1) o país só mudou de nome (Suazilândia → Essuatíni):
nova versão em Cad_Pais, nada muda no participante; (2) o país deixou de
existir e a empresa continua no mesmo lugar (Belgrado: Sérvia e
Montenegro → Sérvia): o endereço do participante ganha nova versão com o
novo país, Tipo_Alteracao = sucessao_pais; (3) a empresa mudou de país
de verdade: nova versão do endereço com Tipo_Alteracao =
mudanca_endereco, sem tocar em Cad_Pais. Uma versão de endereço só pode
apontar para um país vigente durante toda a sua janela.

2.4. Saldos guardados de período fechado

Exceção explícita, definida por Alberto, ao princípio \"nunca guardar o
que pode ser derivado\": o saldo contábil e o saldo de estoque de um
período fechado são guardados, porque o período fechado não muda --- sem
dados o recálculo não pesa, mas com anos de uso passa a pesar
diretamente na performance. O saldo do período aberto continua calculado
(último saldo fechado + movimentos do período aberto até a data). O
saldo nasce no fechamento do bloco da filial (seção 10) e só é regravado
se o período for reaberto. Saldo de título (Contas a Pagar/Receber)
continua derivado --- confirmado por Alberto. Entidades:
Mov_Saldo_Contabil e Mov_Saldo_Contabil_Dimensao (seção 10);
Mov_Saldo_Estoque e Mov_Saldo_Estoque_Valor (Fase 1 --- Estoque).

2.5. Outras convenções da revisão 41

-   Um campo, uma informação --- regra permanente definida por Alberto:
    nenhum campo guarda dois valores (\"Sigla / Nome\", \"Numero /
    Serie\") nem uma lista em texto; a lista vira tabela associativa. Os
    campos compostos que existiam foram desmembrados nesta revisão e nas
    revisões correspondentes dos módulos.

-   Tipo lógico \"competência\": mês e ano de referência, guardado como
    o primeiro dia do mês --- substitui os antigos \"Ano / Mes\" e
    \"Ano/Mês\" em todo o dicionário.

-   Tipo lógico \"CNPJ\": texto de 14 posições, sem máscara, com letras
    (A a Z) e números nas 12 primeiras posições e 2 dígitos
    verificadores numéricos (IN RFB 2.229/2024, atualizada pela IN RFB
    2.333/2026 --- novos CNPJs alfanuméricos desde 31/07/2026; os
    existentes não mudam). O dígito verificador usa o valor de cada
    caractere igual ao código ASCII menos 48, o que dá o mesmo resultado
    do cálculo antigo para CNPJs numéricos. A raiz são os 8 primeiros
    caracteres. A chave de acesso de documento fiscal eletrônico passa a
    ser texto de 44 caracteres, porque incorpora o CNPJ do emitente.

-   Otimização das consultas no banco é critério permanente do desenho,
    definido por Alberto --- é dele que vêm a data 31/12/9999, os
    índices padrão de vigência e os saldos guardados de período fechado.

-   Chave primária sempre declarada: associação sem vigência usa chave
    composta pelas FKs (marcada \"chave primária (composta)\" no tipo);
    histórico ou associação com vigência tem ID próprio; extensão 1:1
    compartilha a chave da entidade-pai.

2.6. Tipo lógico código e tipo número (revisão 42)

Regra de Alberto: todo campo que identifica alguém ou algo --- inscrição
estadual e municipal, CPF, CNPJ, CEP, agência, conta, número e série de
nota, chave de acesso, matrícula, número de processo e todo código
oficial ou do sistema --- tem o tipo lógico \"código (n)\", e nunca
número. Os zeros à esquerda fazem parte do código, e o padrão oficial
pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o
CNPJ alfanumérico --- trocar INT por texto depois exigiria migrar a base
inteira.

-   \"código (n)\": caractere --- CHAR(n) quando o tamanho é fixo,
    VARCHAR(n) quando é \"até n\". Nunca INT, BIGINT ou NUMERIC.

-   Guardado sem máscara de exibição (sem ponto, traço ou barra) ---
    CEP, CPF, CNPJ, NCM e agência só com os caracteres do código.
    Exceção: quando o próprio leiaute oficial publica o código com
    separadores que fazem parte dele (ex.: conta referencial do SPED),
    guarda como publicado. A máscara é só de tela.

-   \"Só dígitos\", quando existir, é regra de validação por tipo de
    código, e não do tipo do campo --- uma mudança do órgão (mais
    dígitos, letras) muda a validação, sem mudar a estrutura do banco.

-   \"número\" fica reservado para o que entra em conta: quantidade,
    valor, percentual, alíquota, prazo e contador (número da parcela, da
    contagem, da versão, sequencial do arquivo CNAB). Os zeros à
    esquerda de um contador só aparecem na hora de gerar um arquivo que
    os exige.

3\. Cadastro de sistema (domínios, classes e códigos oficiais)

Duas famílias de cadastro transversal, usadas por praticamente todas as
demais entidades do dicionário, para não espalhar enumerações fixas em
cada tabela: (a) um cadastro único e genérico para os domínios de
classificação da própria empresa --- que crescem, mudam de nome, ou
ganham um novo valor sem exigir alteração de estrutura --- e (b)
cadastros de código oficial externo (País, Estado, Município, Moeda,
NCM, NBS), padronizados pelo IBGE/ISO/Receita conforme o caso, porque as
obrigações fiscais finais já exigem esses mesmos códigos, e usar o mesmo
código evita retrabalho de conversão.

Cad_Classe_Sistema

Cadastro genérico e reaproveitável para qualquer domínio de
classificação configurável da empresa --- em vez de uma tabela pequena
por domínio (tipo de documento fiscal, área de negócio de uma regra,
tipo de conta contábil, tipo de movimento/saldo de CTA, tipo de
lançamento contábil, CST do IBS/CBS, entre outros), um único cadastro
com um campo Domínio que os distingue. Segue o mesmo princípio de reuso
já aplicado ao motor de regras e à régua de aprovação: um domínio novo é
uma linha nova, nunca uma tabela nova.

*Vigência: sim --- um valor de domínio pode ser descontinuado (ex.: um
tipo de conta que deixa de ser usado) sem apagar o histórico de quem o
referenciou.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Classe_Sistema** | *identificador* | --- |
| **ID_Classe_Sistema_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Classe_Sistema_Versao). ID_Classe_Sistema é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Dominio** | *enumeração {tipo_documento_fiscal, area_negocio_regra, tipo_conta, tipo_movimento_cta, tipo_saldo_cta, tipo_lancamento_contabil, motivo_devolucao, cargo_comercial, tipo_investimento_financeiro, tipo_credito_adiantamento, tipo_evento_conta_financeira, tipo_emprestimo, tipo_indexador_financeiro, tipo_ocorrencia_retorno_bancario, tipo_classificacao_extrato, tipo_documento_cobranca, tipo_finalidade_pagamento, tipo_notificacao_sistema, tipo_provedor_integracao_bancaria, tipo_retencao_pagamento, tipo_bloco_obrigacao, tipo_chamado_portal, cbo, categoria_trabalhador_esocial, motivo_desligamento_esocial, tipo_evento_esocial, tipo_estabilidade_provisoria, codigo_suspensao_esocial, categoria_remuneratoria_verba, tipo_dependente_esocial, tipo_beneficio_rh, tipo_item_sped, tipo_logradouro, origem_mercadoria, segmento_cest, situacao_documento_fiscal, indicador_presenca, modalidade_frete, criterio_local_operacao, indicador_atividade_sped, perfil_efd, regime_apuracao_icms, tipo_regime_icms, tipo_regime_especial_federal, setor_infraestrutura_reidi, situacao_suspensao_regime_especial, enquadramento_ipi, motivo_desoneracao_icms, modalidade_base_icms, modalidade_base_icms_st, contribuicao_social_pis_cofins, tipo_credito_pis_cofins, base_credito_pis_cofins, grupo_natureza_receita, atividade_presuncao, periodicidade_limite_presuncao, tipo_regime_imobiliario, tipo_imovel, tipo_valor_inicial_redutor, tipo_componente_redutor, tipo_redutor_social, tipo_operacao_imobiliaria, criterio_redutor_permuta, qualificacao_assinante, qualificacao_socio, tipo_servico_reinf, tipo_transacao_motor, tipo_tratamento_motor, motivo_correcao_decisao, campo_criterio_regra, forma_opcao_regime_imobiliario, meio_recolhimento_tributo, natureza_rubrica_esocial, tipo_lotacao_esocial, fpas_esocial, codigo_terceiros_esocial, regime_ponto_esocial, estado_civil_esocial, grau_instrucao_esocial, classe_condicao_estrangeiro, tipo_contrato_processo_esocial, tipo_tabela_progressiva, tipo_deficiencia, area_processo, papel_processual, orgao_judicial_cnj, classe_processual_cnj, tipo_andamento_processo, abrangencia_risco_fiscal, tipo_pericia, fase_pericia, conselho_profissional, tipo_restricao_escopo, categoria_dado_sensivel, base_legal_lgpd, tipo_ato_societario, categoria_titular_lgpd, direito_titular_lgpd, tipo_equipamento_corporativo, tipo_regra_uso_equipamento, uso_certificado_digital, poder_procuracao, gatilho_penalidade_contrato, tipo_deducao_dere, area_rh, tipo_servico_lote_cnab, classificacao_tributaria_contribuinte, tipo_evento_reinf, forma_tributacao_exterior, relacao_fonte_pagadora_exterior, grupo_natureza_rendimento, codigo_ajuste_cprb, categoria_dctfweb, qualificacao_pj_mit, motivo_suspensao, motivo_afastamento_esocial, tipo_evento_dfe, forma_pagamento_dfe, motivo_inventario, motivo_ressarcimento_icms_st, tipo_evento_especial_escrituracao, tipo_nota_debito, tipo_nota_credito, formato_impressao_dfe, modo_prestacao_nfse, vinculo_prestacao_nfse, mecanismo_apoio_comex_prestador, mecanismo_apoio_comex_tomador, movimentacao_temporaria_bens, meio_pagamento_dfe, tributacao_nfts, tributacao_nfse_sp, opcao_simples_nfse_sp, retencao_pis_cofins_csll_nfse, natureza_operacao_nfse_sp, local_incidencia_nfse_sp, motivo_rejeicao_nfse, situacao_aceite_nfse, tipo_documento_nfts, conta_apuracao_cbs, origem_debito_cbs, estado_apropriacao_credito_cbs, estado_utilizacao_credito_cbs, tipo_recolhimento_cbs, classe_estabelecimento_industrial_efd, modulo_fiscal_opcional, motivo_exigibilidade_suspensa_simples, tipo_parametro_simples, categoria_obra_cno, destinacao_obra_cno, tipo_obra_cno, vinculo_responsavel_cno, tipo_ato_doi, natureza_titulo_doi, forma_pagamento_doi, regime_bens_doi, tipo_imovel_doi, tipo_operacao_imobiliaria_doi, origem_darf_avulso, origem_parcelamento_tributario, tipo_dependencia_desif, tipo_consolidacao_desif, motivo_nao_exigibilidade_desif, tipo_faturamento_nfcom, tipo_assinante_nfcom, tipo_servico_utilizado_nfcom, unidade_medida_nfcom, motivo_substituicao_nfcom, tipo_ressarcimento_nfcom, tipo_parcela_ajuste_bc_locacao, tipo_unidade_transporte, tipo_unidade_carga, tipo_carga_antt, tipo_rodado, tipo_carroceria, categoria_combinacao_veicular, tipo_componente_pagamento_frete, tipo_vale_pedagio, tipo_documento_anterior, tipo_periodo_entrega, motivo_insucesso_entrega, tipo_antecipacao_parcelas, origem_ajuste_pis_cofins, tipo_detalhamento_cprb, motivo_dispensa_entrega_efd, natureza_acao_judicial_efd, natureza_processo_administrativo_efd, tipo_conhecimento_embarque, tipo_cte_efd, classificacao_item_utilidade, origem_deducao_diversa_efd, indicador_atividade_receita_deducao, obrigacao_icms_recolher, tipo_utilizacao_credito_icms, codigo_receita_icms, produto_usina_sucroalcooleira, regime_iss, tipo_modelo_documento, perfil_prazo, natureza_pj_efd_contribuicoes, indicador_atividade_efd_contribuicoes, origem_processo_efd, indicador_pagamento_documento, grupo_documento_opcao_efd, tipo_equipamento_fiscal, natureza_frete_efd, tipo_receita_comunicacao_efd, natureza_operacao_fiscal_diversa, genero_bem_ativo_efd, utilizacao_bem_ativo_efd, parcelamento_credito_ativo_efd, natureza_retencao_pis_cofins, indicador_composicao_receita_recebida, tipo_sociedade_cooperativa, natureza_credito_diferido, orgao_processo_administrativo, excecao_reducao_lc224, segmento_contribuinte_csll, situacao_cadastral_cnpj, situacao_solicitacao_cbs, tipo_operacao_integra_contador, situacao_apuracao_mit, modalidade_operacao_abi, natureza_operacao_abi, detalhe_operacao_abi, finalidade_nfeabi, tipo_emitente_abi, tipo_imovel_nota_abi, especie_imovel_abi, enquadramento_imovel_abi, tipo_instrumento_abi, forma_pagamento_abi, evento_pagamento_parcela_abi, tipo_faturamento_nfag, tipo_ligacao_nfag, categoria_ligacao_nfag, origem_quantidade_nfag, faixa_tarifa_nfag, grandeza_medida_nfag, motivo_nao_leitura_nfag, motivo_substituicao_nfag, classificacao_item_nfag, natureza_saldo_transicao_cbs, via_pedido_utilizacao_credito, motivo_estoque_sem_credito_anterior, motivo_inelegibilidade_estoque_cbs, forma_tributacao_periodo_credito, tipo_periodo_credito_puc, detentor_credito_puc, tipo_item_estoque_abertura_cbs, motivo_inelegibilidade_bem_usado_cbs, tipo_hora_ponto, parametro_transicao, fase_transicao_tributaria, tipo_admissao_esocial, tipo_provimento_esocial, treinamento_capacitacao_esocial, indicador_perfil_ecf, parametro_ecf, natureza_aliquota, hipotese_legal_temporario, plano_rpps, regime_previdenciario, segmento_plano_referencial, forma_tributacao_ecf, tipo_entidade_imune_ecf, tipo_lista_legal, tipo_operacao_equiparada, efeito_credito_operacao, criterio_base_operacao, categoria_credito_presumido, bloco_destino_baixa, indicador_aliquota_csll_ecf, forma_origem_baixa, processo_automatico, situacao_duimp, situacao_analise_retificacao, situacao_licenciamento, controle_carga, canal_analise_risco, resultado_tratamento_administrativo, situacao_conferencia_aduaneira, situacao_conferencia_anuente, resultado_analise_risco_rfb, resultado_analise_risco_anuente, situacao_pcce_icms, tipo_evento_pcce_icms, tipo_tratamento_icms, tipo_despesa_importacao, qualificacao_cbs, categoria_receita_tef, programa_conformidade, classificacao_programa_conformidade, motivo_exclusao_programa, motivo_cancelamento_selo, tipo_documento_ajuste_ibs_cbs, indicacao_registro_medicamento, meio_pagamento_vinculo_dfe, classificacao_item_nf3e, classificacao_item_nfgas, motivo_substituicao_nfgas, motivo_substituicao_nf3e, grupo_criterio_uso_preponderante, hipotese_uso_consumo_pessoal, motivo_inelegibilidade_alienacao_uso_pessoal, componente_base_calculo_ibs_cbs, metodo_valor_mercado, hipotese_valor_mercado, tipo_viagem_bpe_rodoviario, tipo_viagem_bpe_aereo, tipo_desconto_bpe_rodoviario, tipo_desconto_bpe_aereo, tipo_servico_bpe, tipo_acomodacao_bpe, tipo_veiculo_travessia_bpe, forma_pagamento_bpe, indicador_beneficio_icms, responsavel_retencao_icms_st, origem_processo_icms, tipo_frete_redespacho, modelo_intermediacao, hipotese_fato_gerador, tipo_ajuste_operacao_cbs, hipotese_acrescimo_cbs, agente_cadeia_combustiveis, natureza_receita_icms_uf, classe_enquadramento_ipi, selo_controle_ipi, classificacao_contribuinte_ipi, tipo_documento_iss_df, tipo_dispositivo_documento_fiscal, tipo_transporte_carga_efd, tipo_assinante_comunicacao_efd, tipo_servico_terminal_efd, beneficio_zfm_alc, natureza_subconta_ecd, relacionamento_ecd, tipo_documento_ecd, motivo_substituicao_ecd, plano_referencial_ecd, motivo_suspensao_cnpj, ecf_situacao_inicio_periodo, ecf_situacao_especial, ecf_evento_scp, instituto_beneficio_ibs_cbs, motivo_ineficacia_consulta, tipo_beneficio_programa_conformidade, tipo_penalidade_ibs_cbs, hipotese_reducao_multa, hipotese_fato_gerador_is, tipo_contribuinte_is, tipo_base_calculo_is, grupo_produto_is, base_regime_especifico, tipo_relacao_dere, tecnologia_propulsao_veiculo, categoria_veiculo_eficiencia, tipo_atividade_pd_mover, destinacao_autopeca_venda, tipo_perfil_autopecas, acordo_st_icms, metodo_calculo_st_uf, perfil_remetente_st, hipotese_nao_aplicacao_st, condicao_produto_is, metodologia_valor_referencia_is, tipo_pequeno_produtor_is, destinacao_gas_natural_is, modalidade_prognostico_is, bandeira_cartao_dfe, categoria_veiculo_via, modalidade_passagem_via, modalidade_pagamento_via, descricao_estoque_abertura_cbs, tipo_movimento_remessa_bancaria, motivo_baixa_titulo_bancario, parametro_vigente, tipo_jornada_esocial, tempo_parcial_esocial, regime_jornada_esocial, formato_assinatura, algoritmo_digest_assinatura, algoritmo_assinatura, canonicalizacao_assinatura, alvo_assinatura, perfil_procuracao_esocial, ambiente_envio, periodo_cota_abono, acao_excesso_cota_abono, canal_historico_esocial, tipo_consulta_historico, origem_reembolso_saude, tipo_acao_auditoria, canal_acao_auditoria, tipo_relacao_rastreio, tipo_transmissao, motivo_retificacao_transmissao, tipo_segredo_cofre, provedor_mensagem, provedor_pagamento_loja, tipo_operacao_provedor} --- identidade* | Extensível --- um novo domínio de classificação não exige nova tabela, só um novo valor aqui. Corrigido nesta revisão (39): os onze domínios abaixo já eram usados por Folha & RH (Fase 5) e citados na tabela da seção 16 desde as revisões 27, 31 e 33, mas nunca tinham sido de fato incluídos neste enum --- bug de consolidação encontrado na revisão geral de módulos pedida por Alberto. cbo classifica a Classificação Brasileira de Ocupações (Cad_Rh_Cargo.ID_Cbo e Mov_Rh_Cargo_Condicao_Risco.ID_Cbo). categoria_trabalhador_esocial classifica a categoria do trabalhador exigida pelo evento de admissão do eSocial (S-2200). motivo_desligamento_esocial classifica o motivo de desligamento exigido pelo evento S-2299. tipo_evento_esocial classifica o código/nome do próprio evento eSocial (ex.: S-2200, S-2299). rubrica_esocial classifica o código de rubrica da Tabela de Rubricas do eSocial (evento S-1010). tipo_afastamento_esocial classifica o tipo de afastamento/evento estruturado do eSocial (ex.: exame, acidente de trabalho). tipo_estabilidade_provisoria classifica o motivo de estabilidade de um vínculo (gestante, CIPA, acidentado, entre outros). codigo_suspensao_esocial classifica o indicativo de suspensão de exigibilidade da tabela oficial do eSocial. categoria_remuneratoria_verba classifica a verba de folha para o relatório de transparência salarial (Lei 14.611/2023). tipo_dependente_esocial classifica o grau de parentesco de um dependente pela tabela oficial do eSocial. tipo_beneficio_rh --- órfão até esta revisão, nem sequer citado na seção 16 --- classifica o tipo de benefício concedido ao colaborador (plano de saúde, odontológico, vale-transporte, vale-refeição, vale-alimentação, previdência privada, seguro de vida, entre outros), usado por Folha & RH (Fase 5, seção 17). tipo_chamado_portal foi adicionado na revisão 38, pedido pela especificação do novo módulo Fase 7 Portal do Cliente: classifica o motivo de abertura de um chamado do cliente pelo portal (Mov_Portal_Chamado.ID_Tipo_Chamado, Fase 7, seção 7) --- deliberadamente um domínio aberto, e não uma enumeração fechada dentro da própria tabela, porque Alberto foi explícito que o motivo não pode ficar restrito a devolução (\"pois temos garantia de produtos que pode ser a solicitação de um reparo\"); os dois valores já em uso nascem cadastrados como linhas deste domínio --- devolucao e reparo_garantia ---, e um terceiro motivo futuro (ex.: uma dúvida geral, uma reclamação sem devolução física) é só uma linha nova aqui, nunca uma mudança de estrutura naquele módulo. motivo_devolucao (Fase 1 --- Compras/CRM & Vendas) e cargo_comercial (Fase 1 --- CRM & Vendas) foram acrescentados à lista por completude --- já estavam em uso, faltava só o registro aqui. tipo_investimento_financeiro foi adicionado na revisão 17, pedido pela especificação do módulo Fase 2 Contas a Pagar/Receber: classifica o tipo de aplicação financeira (CDB, fundo de renda fixa, LCI/LCA, poupança\...), usado para decidir o tratamento de PIS/COFINS do rendimento. tipo_credito_adiantamento, tipo_evento_conta_financeira e tipo_emprestimo foram adicionados na revisão 18, pedidos pela consolidação do mesmo módulo: tipo_credito_adiantamento classifica a origem de um crédito comercial não-financeiro (bonificação, crédito tributário, entre outros); tipo_evento_conta_financeira classifica um evento lançado direto numa conta de banco/aplicação (rendimento, perda, tarifa, taxa de administração, entre outros) --- SUBSTITUI o valor tipo_taxa_bancaria criado na revisão 17, que cobria só tarifa e não tinha espaço para \"perda\"; tipo_emprestimo classifica um empréstimo bancário (hot money, capital de giro, financiamento de longo prazo, entre outros). tipo_indexador_financeiro foi adicionado na revisão 19, pedido pela mesma consolidação: classifica o indexador de um empréstimo pós-fixado (CDI, IPCA, SELIC, entre outros) --- preenchido em Mov_Emprestimo.ID_Indexador só quando a taxa contratada é um spread sobre um indexador, vazio quando é prefixada. tipo_ocorrencia_retorno_bancario (criado na revisão 20 como tipo_ocorrencia_cnab, renomeado na revisão 22 para nome canal-neutro, ver Notas) classifica o código de ocorrência que cada banco define no retorno bancário (liquidado, rejeitado, baixado, entrada confirmada, entre outros), usado em Mov_Retorno_Bancario_Item.ID_Codigo_Ocorrencia (Fase 2 --- Tesouraria). tipo_classificacao_extrato, adicionado na revisão 21, classifica a categoria de triagem de uma linha de extrato bancário quando o histórico do banco não é suficiente (ex.: pagamento de fornecedor, recebimento de cliente, tarifa, rendimento). tipo_documento_cobranca e tipo_finalidade_pagamento (renomeados na revisão 22 de tipo_documento_cnab e tipo_finalidade_pagamento_cnab, mesmo critério canal-neutro) classificam, respectivamente, a espécie do título numa remessa de cobrança (duplicata mercantil, nota promissória, entre outros, conforme a tabela do FEBRABAN) e a finalidade de um pagamento a fornecedor (DOC, TED, entre outros). tipo_notificacao_sistema e tipo_provedor_integracao_bancaria, adicionados na revisão 22, pedidos pela consolidação (Revisão 3) do módulo Fase 2 Tesouraria: o primeiro classifica o tipo de notificação que um e-mail cadastrado em Cad_Participante_Email pode receber (ex.: notificacao_regua_vendas, notificacao_regua_gestor_vendas, notificacao_regua_financeiro); o segundo classifica o provedor técnico que processou um envio/retorno bancário quando não é o próprio banco diretamente (ex.: celcoin, banco_direto, outro). tipo_tributo, tipo_retencao_pagamento e tipo_bloco_obrigacao foram adicionados nesta revisão (23), pedidos pela consolidação da Fase 2 Contabilidade & Fiscal: tipo_tributo classifica qual tributo uma linha de apuração ou de crédito fiscal representa (icms, ipi, pis, cofins, iss, cbs, ibs, imposto_seletivo, outro); tipo_retencao_pagamento classifica o tipo de retenção na fonte, nos dois sentidos --- a que a Mlegate faz ao pagar um fornecedor e a que o cliente faz ao pagar a Mlegate (irrf, inss, iss_retido, pis_cofins_csll_retido, ibs_retido, cbs_retido, outro); tipo_bloco_obrigacao classifica o bloco de obrigação acessória (SPED Fiscal, SPED Contribuições, ECD, ECF, Reinf, DCTFWeb, Escrituração IBS/CBS, entre outros) que uma conta contábil alimenta. O antigo valor cst_ibs_cbs foi APOSENTADO nesta revisão (23): a Fase 2 Contabilidade & Fiscal construiu um pré-cadastro próprio e mais completo (Cad_Cst, cobrindo todos os tributos, não só IBS/CBS) --- ver Notas. Revisão 41: tipo_tributo APOSENTADO --- os tributos passam a ter um único cadastro, Cad_Imposto (seção 8), e as FKs que apontavam para este domínio (Cad_Cst, Mov_Apuracao_Tributo_Item, Mov_Credito_Fiscal, em Contabilidade & Fiscal) passam a apontar para lá; novos domínios tipo_item_sped (o tipo do item do registro 0200 da EFD ICMS/IPI: 00 mercadoria para revenda, 01 matéria-prima, 02 embalagem, 03 produto em processo, 04 produto acabado, 05 subproduto, 06 produto intermediário, 07 material de uso e consumo, 08 ativo imobilizado, 09 serviços, 10 outros insumos, 99 outras) e tipo_logradouro (Tabela 20 do eSocial). Revisão 43 (Bloco 2, fiscal): novos domínios --- origem_mercadoria classifica a origem da mercadoria da Tabela A do ICMS, de 0 a 8, no produto e no item da nota; segmento_cest classifica os segmentos de 01 a 28 do Convênio ICMS 142/2018, de Cad_Cest; indicador_operacao_nfse classifica o cIndOp da NFS-e nacional, na correlação do serviço; modelo_documento_fiscal classifica o modelo do documento fiscal (Tabela 4.1.1 da EFD ICMS/IPI: 55, 57, 65, NFS-e e demais), no cabeçalho das notas; situacao_documento_fiscal classifica a situação fiscal do documento (Tabela 4.1.2: regular, cancelado, denegado, inutilizado, complementar, extemporâneo e demais); indicador_presenca classifica o indPres da NF-e; modalidade_frete classifica o modFrete da NF-e: emitente, destinatário, terceiros, sem frete; criterio_local_operacao classifica a regra do local da operação aplicada (art. 11 da LC 214: entrega do bem, domicílio do adquirente, local do imóvel, local da prestação e demais); indicador_atividade_sped classifica o indicador de atividade do registro 0000 da EFD ICMS/IPI (industrial ou equiparado, outros); perfil_efd classifica o perfil de apresentação da EFD ICMS/IPI (A, B ou C); regime_apuracao_icms classifica o regime de apuração do ICMS do estabelecimento (periódico, estimativa e os que a UF prevê); tipo_regime_icms classifica o tipo de regime especial de ICMS concedido ao estabelecimento (diferimento, crédito presumido, redução de base, ST com MVA ajustada, crédito acumulado, TARE e outros); tipo_regime_especial_federal classifica o regime especial federal da habilitação (REIDI, REPES e os que vierem); setor_infraestrutura_reidi classifica o setor de infraestrutura do projeto do REIDI (transportes, energia, saneamento básico, irrigação e demais da lei e do decreto); situacao_suspensao_regime_especial classifica a situação da suspensão de tributo no regime especial (suspensa, convertida em alíquota zero, revertida); enquadramento_ipi classifica o cEnq da NF-e (3 dígitos); motivo_desoneracao_icms classifica o motivo da desoneração do ICMS; modalidade_base_icms classifica o modBC da NF-e; modalidade_base_icms_st classifica o modBCST da NF-e; contribuicao_social_pis_cofins classifica a tabela 4.3.5 da EFD-Contribuições; tipo_credito_pis_cofins classifica a tabela 4.3.6 da EFD-Contribuições; base_credito_pis_cofins classifica a tabela 4.3.7 da EFD-Contribuições; grupo_natureza_receita classifica o grupo das tabelas 4.3.10 a 4.3.17 (monofásico, alíquota zero, suspensão e demais); atividade_presuncao classifica a atividade do percentual de presunção do Lucro Presumido; periodicidade_limite_presuncao classifica a periodicidade da apuração (mensal 1 mês, bimestral 2, trimestral 3, semestral 6, anual 12), com o número de meses na definição do domínio; tipo_regime_imobiliario classifica o regime especial de imóveis (ret_geral, ret_interesse_social, ret_construtora_art29, parcelamento_art486, locacao_art487); tipo_imovel classifica o tipo de imóvel (terreno, lote, unidade_autonoma, predio_isolado, imovel_rural, outro); tipo_valor_inicial_redutor classifica a origem do valor inicial do redutor de ajuste; tipo_componente_redutor classifica o tipo de componente que entra no redutor de ajuste depois do valor inicial (ITBI, laudêmio e contrapartidas); tipo_redutor_social classifica o tipo de redutor social (venda de imóvel residencial novo, venda de lote residencial, locação residencial); tipo_operacao_imobiliaria classifica o tipo de operação com imóvel no regime geral (alienação, cessão de direitos reais, locação, administração e intermediação, construção civil e outras); criterio_redutor_permuta classifica o critério do redutor de ajuste na permuta de imóveis; qualificacao_assinante classifica a qualificação do assinante do registro J930 da ECD (203 diretor, 205 administrador, 309 procurador, 900 contador, 920 auditor independente e demais); qualificacao_socio classifica a qualificação do sócio no quadro societário da Receita, no registro Y600 da ECF; tipo_servico_reinf classifica o tipo de serviço da Tabela 06 da EFD-Reinf; tipo_transacao_motor classifica o tipo de transação de uma decisão do Motor de Regras (item de nota de entrada, item de nota de saída, lançamento, retenção e demais); tipo_tratamento_motor classifica o que o Motor decidiu (cfop, cst_icms, cst_ipi, cst_pis_cofins, cst_ibs_cbs, cclasstrib, natureza_receita, cbenef, tipo_credito, natureza_rendimento, conta_contabil, destinacao e demais); motivo_correcao_decisao classifica o motivo de uma correção do usuário (erro_anterior, mudanca_politica, mudanca_legislacao, excecao_operacao, outro); só o que não é erro alimenta o aprendizado; campo_criterio_regra classifica o campo de um critério do Motor de Regras, com os valores que eram a enumeração fixa de Cad_Motor_Regra_Criterio e os novos campos fiscais. Revisão 44: novos domínios --- forma_opcao_regime_imobiliario classifica a forma da opção pelo regime especial de imóveis (ato declaratório executivo, requerimento, declaração, outra), definida como parâmetro em Cad_Regra_Imobiliaria; meio_recolhimento_tributo classifica o meio pelo qual o tributo apurado é recolhido (DARF, guia do IBS e da CBS gerada no site do governo e os que vierem). Revisão 45 (Bloco 3): novos domínios --- natureza_rubrica_esocial classifica a natureza da rubrica (Tabela 03 do eSocial, natRubr, 4 dígitos), em Cad_Rh_Verba; tipo_lotacao_esocial classifica o tipo de lotação tributária (Tabela 10 do eSocial), em Cad_Rh_Lotacao_Tributaria; fpas_esocial classifica o código do FPAS (3 dígitos) da lotação tributária; codigo_terceiros_esocial classifica o código de terceiros (Sistema S, salário-educação, INCRA; codTercs, 4 posições) de cada lotação; regime_ponto_esocial classifica o regime de registro de ponto do S-1005 (não utiliza, manual, mecânico, eletrônico ou outros); estado_civil_esocial classifica o estado civil da tabela do eSocial (códigos de 1 a 5), em Cad_Participante_Dados_Pessoa_Fisica; grau_instrucao_esocial classifica o grau de instrução da tabela do eSocial (códigos de 01 a 12); classe_condicao_estrangeiro classifica a condição de ingresso e permanência do trabalhador estrangeiro (Cad_Participante_Estrangeiro); tipo_contrato_processo_esocial classifica o tipo de contrato do S-2500 (tpContr, nove valores): formalizado sem alteração de datas, com alteração da admissão, com alteração do desligamento, com alteração das duas datas, reconhecimento de vínculo, trabalhador sem vínculo sem reconhecimento, vínculo anterior ao eSocial, responsabilidade indireta e unicidade contratual; tipo_tabela_progressiva classifica o tipo de tabela progressiva de Folha & RH (valores iniciais inss_empregado e irrf_mensal; outro tributo progressivo é um valor novo); tipo_deficiencia classifica o tipo de deficiência do S-2200 (física, visual, auditiva, mental, intelectual); a pessoa pode ter mais de uma, cada uma numa linha de Cad_Participante_Deficiencia; area_processo classifica a área do processo (trabalhista, tributário, cível, consumidor, ambiental, previdenciário, família, societário, regulatório, outro), em Cad_Processo; família cobre a pensão alimentícia; papel_processual classifica o papel de uma parte no processo (autor, réu, litisconsorte, terceiro interessado, assistente, perito, testemunha); orgao_judicial_cnj classifica o órgão do Judiciário (segmento e tribunal do número CNJ) ou o órgão administrativo em que o processo tramita, com a carga da tabela do CNJ; classe_processual_cnj classifica a classe processual da Tabela Processual Unificada do CNJ, que muda quando o processo sobe em recurso; tipo_andamento_processo classifica o tipo de movimento de um processo, a partir dos movimentos mais usados da Tabela Processual Unificada do CNJ; abrangencia_risco_fiscal classifica a matéria fiscal contestada sobre a qual a empresa decide o risco (acrescimo_lc_224 na carga inicial; outras matérias entram como valor novo); tipo_pericia classifica o tipo de perícia (contábil, médica, engenharia, insalubridade e periculosidade, grafotécnica, informática forense, avaliação de bens, outra); fase_pericia classifica a fase da perícia, do requerimento e da nomeação até o laudo, os esclarecimentos e a homologação; conselho_profissional classifica o conselho profissional do perito ou do assistente técnico (CRC, CREA, CRM, CORECON, CAU e outros); tipo_restricao_escopo classifica o tipo de restrição de Cad_Usuario_Escopo (filial, departamento, area_rh, local_estoque, produto, classificacao_produto, valor_dimensao_contabil); categoria_dado_sensivel classifica a categoria de dado sensível do art. 11 da LGPD (origem racial ou étnica, convicção religiosa, opinião política, filiação sindical, saúde, vida sexual, genético, biométrico); base_legal_lgpd classifica a base legal da LGPD (arts. 7 e 11) que autoriza um tratamento: consentimento, obrigação legal, execução de contrato, exercício regular de direitos, tutela da saúde e as demais; tipo_ato_societario classifica o tipo de ato societário (contrato social, alteração contratual, distrato, ata de assembleia, ata de reunião de sócios, ata de conselho, ata de diretoria, protocolo de incorporação, cisão ou fusão); categoria_titular_lgpd classifica a categoria de titular de dados (colaborador, candidato, cliente, fornecedor, sócio, visitante, dependente); direito_titular_lgpd classifica o direito do titular do art. 18 da LGPD (confirmação do tratamento, acesso, correção, anonimização, bloqueio ou eliminação, portabilidade, eliminação de dados tratados com consentimento, informação sobre compartilhamento, informação sobre a consequência de não consentir, revogação do consentimento, revisão de decisão automatizada); tipo_equipamento_corporativo classifica o tipo de equipamento corporativo (celular, notebook, desktop, tablet, monitor, impressora, chip de linha, token ou cartão de acesso, outro); tipo_regra_uso_equipamento classifica o tipo de regra de uma política de uso de equipamento (uso pessoal, instalação de software, e-mail pessoal, redes sociais, nuvem pessoal, uso de equipamento do colaborador, monitoramento, geolocalização, bloqueio remoto, criptografia obrigatória, senha mínima, bloqueio de tela, backup, uso fora do expediente e as demais); uso_certificado_digital classifica para que um certificado digital serve (nfe, nfse, sped, esocial, reinf, dctfweb, ecac, integracao_bancaria, assinatura_contrato, outro); poder_procuracao classifica o poder conferido por uma procuração (representar perante a Receita, transmitir obrigações, assinar contratos, representar em juízo, receber citação, movimentar conta bancária, substabelecer, outro); gatilho_penalidade_contrato classifica o fato que dispara uma penalidade contratual (atraso na entrega, atraso no pagamento, rescisão antecipada, descumprimento de nível de serviço, quebra de confidencialidade, outro); tipo_deducao_dere classifica a categoria de dedução da apuração por estimativa da DeRE (repasse de sinistro, premiação paga, provisão financeira e as demais que a Receita cobrir), em Cad_Conta_Contabil_Cod_Trib_Dere --- corrigido na revisão 45: já era usado por campo e faltava na lista; area_rh classifica a área de RH (recrutamento e seleção, folha, treinamento, benefícios e as demais) usada por Cad_Usuario_Escopo e pelas verbas --- corrigido na revisão 45: já era usado por campos e faltava na lista; tipo_servico_lote_cnab classifica o tipo de serviço do lote CNAB (Tesouraria) --- corrigido na revisão 45: já era usado por campos e faltava na lista. Aposentados na revisão 45: rubrica_esocial (a rubrica é do próprio empregador, é a verba de Cad_Rh_Verba com Codigo_Rubrica; não há lista oficial) e tipo_afastamento_esocial (não era usado por nenhum campo). Quatro tipos novos em tipo_notificacao_sistema: notificacao_vencimento_certificado, notificacao_vencimento_procuracao, notificacao_prazo_processual e notificacao_prazo_lgpd. A quantidade de códigos de cada tabela oficial do eSocial ainda não foi conferida; a carga inicial vem do manual oficial e passa pela validação de dados legais provisórios (seção 9). Revisão 46 (Bloco 4): classificacao_tributaria_contribuinte classifica a classificação tributária do contribuinte pela Tabela 08 (19 códigos: 01, 02, 03, 04, 06, 07, 08, 09, 10, 11, 13, 14, 21, 22, 60, 70, 80, 85 e 99; a mesma tabela no eSocial e na Reinf, usada pelo S-1000 e pelo R-1000; 21 e 22 exigem inscrição por CPF); tipo_evento_reinf classifica os 23 eventos da Reinf, de R-1000 a R-9015 (Tabela 10); forma_tributacao_exterior classifica a forma de tributação do beneficiário domiciliado no exterior (Tabela 02, 11 códigos: 10, 11, 12, 13 e 30 com retenção; 40, 41, 42, 43, 44 e 50 sem retenção); relacao_fonte_pagadora_exterior classifica a relação da fonte pagadora com o beneficiário no exterior (Tabela 03, 9 códigos, só R-4020); grupo_natureza_rendimento classifica os 11 grupos da Tabela 01 (10 a 20); codigo_ajuste_cprb classifica os 11 códigos de ajuste da CPRB do R-2060. Também na revisão 46, tipo_retencao_pagamento troca pis_cofins_csll_retido por csll, cofins, pis_pasep e agregado_csll_cofins_pis, porque o R-4020 informa base e valor de cada tributo ou do conjunto agregado. Revisão 47 (Bloco 5): categoria_dctfweb classifica as categorias da DCTFWeb (códigos 40, 41, 44, 45, 46, 50 e 51 do esquema de saída; o manual lista sete categorias --- Geral, Geral PF, 13º salário, 13º salário PF, Espetáculo Desportivo, Aferição e Reclamatória Trabalhista --- mas não diz qual código é qual, e a correspondência fica a confirmar com o primeiro XML real); qualificacao_pj_mit classifica as 12 qualificações da pessoa jurídica do MIT; motivo_suspensao classifica os 13 motivos de suspensão que o XML da DCTFWeb aceita (1, 2, 3, 4, 5, 8 a 15), dos quais o MIT usa 10 (1, 2, 4, 5, 8, 9, 10, 11, 12 e 13). Os domínios tipo_evento_esocial e meio_recolhimento_tributo ganham os eventos S-5011, S-5012 e S-5501 e o DARF da DCTFWeb, e campo_criterio_regra ganha natureza_titulo_folha. Revisão 48 (ajustes da Folha, NT 07/2026): motivo_afastamento_esocial classifica os motivos de afastamento da Tabela 18 do eSocial (codMotAfast), em Mov_Rh_Ficha_Evento. Os motivos 01 (acidente ou doença do trabalho) e 03 (acidente ou doença não relacionada ao trabalho) acionam o infoMesmoMtv do S-2230. A carga completa vem de Cad_Tabela_Oficial (esocial_tabela_18). Revisão 5: quatro domínios novos (situacao_cadastral_cnpj, situacao_solicitacao_cbs, tipo_operacao_integra_contador e situacao_apuracao_mit); os valores de origem_debito_cbs (8 para 13), excecao_reducao_lc224 (13 para 14) e segmento_contribuinte_csll (5 para 6) mudam na tabela de domínios da Fase 0, seção 16. Revisão 6: onze domínios novos da NF-e ABI (documento 62); os valores vêm do Anexo I do MOC, que ainda não chegou, e entram com vigência quando chegar. O domínio tipo_evento_dfe ganha as linhas de apropriação de créditos individuais e de pagamento de parcela da NF-e ABI (código a carregar). Revisão 7: nove domínios da NFAg (documento 60, só código e descrição do schema 1.00d) e quatro da transição de PIS/Cofins para a CBS (documento 61); abertos, com vigência. Revisão 9: cinco domínios novos (documento 67; PUC, estoque de abertura e bens usados); abertos, com vigência. Revisão 10: um domínio novo (documento 69, D-N183): tipo_hora_ponto, aberto, com vigência. Revisão 11: dois domínios novos (documento 72, D-N192): parametro_transicao (20 valores iniciais) e fase_transicao_tributaria, abertos, com vigência. Revisão 13: três domínios novos (documento 75, D-N221): tipo_admissao_esocial, tipo_provimento_esocial e treinamento_capacitacao_esocial, abertos, com vigência. Revisão 14: dois domínios novos (documento 76, D-N226 e D-N227): indicador_perfil_ecf e parametro_ecf, abertos, com vigência. Revisão 17: seis domínios novos (documentos 86 a 88): natureza_aliquota (D-N291), modo_composicao_noturna (D-N297), hipotese_legal_temporario, plano_rpps e regime_previdenciario (D-N305) e segmento_plano_referencial (D-N321); mais ampliação de indicador_perfil_ecf (D-N307) e parametro_ecf (D-N310). Revisão 18: dois domínios novos (documento 91): forma_tributacao_ecf (D-N329) e tipo_entidade_imune_ecf (D-N331). Revisão 19: cinco domínios novos (documento 90): tipo_lista_legal (D-N269), tipo_operacao_equiparada e efeito_credito_operacao e criterio_base_operacao (D-N285 a D-N290) e categoria_credito_presumido (D-N334); o domínio modo_composicao_noturna sai (D-N335, Q87-27). Revisão 22: um domínio novo, bloco_destino_baixa (D-N352, documento 111, Q111-14): o bloco para o qual a baixa de um tipo leva valor. Hoje só existe y520; um bloco novo é uma linha nova do domínio, sem tabela nova. Revisão 24: um domínio novo, indicador_aliquota_csll_ecf (D-N365, documento 93, Q93-5, respondida por Alberto em 22/10/2026): os valores do campo IND_ALIQ_CSLL do registro 0020 da ECF que o contador escolhe por ano (Mov_Ecf_Escolha_Contador_Ano). Domínio fechado com os cinco valores do leiaute 12: 1 (9%), 3 (20%), 4 (15%), 7 (9% e 12%) e 8 (15% e 17,5%), com a alíquota na descrição de cada valor. Os valores 5 e 6 (de 2021) não entram. Código novo da Receita é linha nova do domínio. Revisão 25: dois domínios novos. forma_origem_baixa (D-N367 a D-N370 e documento 123, Q113-5, respondida por Alberto em 27/10/2026): as formas de pagamento e de recebimento que vêm do banco ou da remessa e que Cad_Tipo_Baixa_Forma liga ao tipo da baixa; domínio aberto, com valores de partida na seção do anexo. processo_automatico (documento 123, Q113-11): os processos que rodam sozinhos e podem parar com erro ou pendência, usados por Mov_Processo_Inconsistencia; domínio aberto. Revisão 26: 15 domínios novos, todos abertos (o Portal pode ampliar os valores): os 14 do comércio exterior (documentos 142, 143 e 144: situacao_duimp, situacao_analise_retificacao, situacao_licenciamento, controle_carga, canal_analise_risco, resultado_tratamento_administrativo, situacao_conferencia_aduaneira, situacao_conferencia_anuente, resultado_analise_risco_rfb, resultado_analise_risco_anuente, situacao_pcce_icms, tipo_evento_pcce_icms, tipo_tratamento_icms e tipo_despesa_importacao) e qualificacao_cbs (documento 116, B2). Os valores de partida do comércio exterior, lidos nas especificações públicas do Portal em 28/10/2026, estão no anexo desta revisão; os 30 tipos de qualificacao_cbs (aprovados na Q116-2) só entram na carga depois da conferência do contador com cada artigo. O domínio uso_certificado_digital ganha o valor portal_unico (documento 144, Q143-3) e campo_criterio_regra ganha qualificacao_cbs_do_adquirente e qualificacao_cbs_do_fornecedor (documento 116, seção 5); são linhas de carga, sem campo novo. Revisão 27: um domínio novo, categoria_receita_tef (documento 147, Q147-2, aprovada): as 17 categorias de receita do art. 423 do Decreto 12.955 para a apuração do TEF da SAF; domínio aberto (D-N305), porque o regulamento pode ampliar a lista. Os 17 valores de partida estão no anexo desta revisão. Também na revisão 27: bloco_destino_baixa ganha a linha tef_saf (documento 149, Q149-3), o bloco do TEF; é linha de carga, sem campo novo. Revisão 29: 11 domínios novos, todos abertos. Os 4 do B0b-1 (documento 140, seção 5.6; D-N447): programa_conformidade (confia, sintonia, oea; LC 225, art. 18), classificacao_programa_conformidade (sem carga: o ato da RFB que regulamenta os programas não foi lido), motivo_exclusao_programa (7 valores) e motivo_cancelamento_selo (7 valores). Mais: tipo_documento_ajuste_ibs_cbs (documento 153, Q153-9 e Q153-11; valor de partida evento_nao_ocorrencia_fornecimento_pagamento_antecipado, item 4.4 da cartilha do CG-IBS), indicacao_registro_medicamento (documento 138, Q138-8 a Q138-10; doencas_raras, doencas_negligenciadas, oncologia, diabetes, hiv_aids_ist, cardiovasculares, farmacia_popular) meio_pagamento_vinculo_dfe (documento 162, Q162-1; códigos 15, 17, 18, 20, 23 e 24 do IT 2026.001) e, do documento 165, classificacao_item_nfgas e classificacao_item_nf3e (a tabela de classificação não chegou: entra só o código), motivo_substituicao_nfgas (01 a 06) e motivo_substituicao_nf3e (01 a 05). O domínio tipo_lista_legal ganha o valor medicamento_art146 e origem_parcelamento_tributario ganha confia_art_25 e sintonia_art_32. Os valores de partida estão no anexo do módulo 10 (seção 43). Revisão 30: 19 domínios novos, todos abertos. Do documento 156 (D-N463 e D-N465): grupo_criterio_uso_preponderante, hipotese_uso_consumo_pessoal, motivo_inelegibilidade_alienacao_uso_pessoal, componente_base_calculo_ibs_cbs, metodo_valor_mercado e hipotese_valor_mercado. Do documento 164 (D-N462, BP-e): tipo_viagem_bpe_rodoviario, tipo_viagem_bpe_aereo, tipo_desconto_bpe_rodoviario, tipo_desconto_bpe_aereo, tipo_servico_bpe, tipo_acomodacao_bpe, tipo_veiculo_travessia_bpe e forma_pagamento_bpe. Do documento 168 (D-N460 e D-N461): indicador_beneficio_icms, responsavel_retencao_icms_st, motivo_restituicao_complemento_icms_st, origem_processo_icms e tipo_frete_redespacho. Valores novos em domínios existentes (carga, sem mudança de estrutura): modulo_fiscal_opcional ganha efd_c176, efd_c180, efd_c181, efd_c185, efd_c186 e efd_1250_1255; situacao_documento_fiscal ganha 09 e 10; modelo_documento_fiscal ganha 63; tipo_operacao_equiparada ganha fornecimento_art5_i_a e fornecimento_art5_i_b; qualificacao_cbs ganha agente_ccee. Revisão 31: 5 domínios novos, todos abertos: modelo_intermediacao (documento 150: comissao, repasse_revenda, taxa_servico_propria), hipotese_fato_gerador (12 valores), tipo_ajuste_operacao_cbs (4) e hipotese_acrescimo_cbs (28) (documento 157) e agente_cadeia_combustiveis (documentos 170 e 173: 13 valores). Valores novos em domínios existentes (carga, sem mudança de estrutura): componente_base_calculo_ibs_cbs ganha gorjeta_bar_restaurante e intermediacao_plataforma_pedido (documento 150); campo_criterio_regra ganha 9 critérios do documento 150 e 3 do documento 170 (combustivel_do_item, agente_cadeia_do_emitente e agente_cadeia_do_destinatario); parametro_transicao ganha prazo_ressarcimento_transicao_2026 e prazo_suprimento_intimacao_2026, e o código reducao_cbs_art_585 passa a reducao_cbs_transicao (documento 157). Revisão 32 (documentos 172 e 175): saem da lista codigo_informacao_adicional_apuracao_icms (COD_INF_ADIC passa a ser a entidade Cad_Icms_Informacao_Adicional_Codigo, com UF e vigência; documento 172, seção 5.3) e motivo_restituicao_complemento_icms_st (a tabela 5.7 passa a ser Cad_Efd_Codigo_Estadual, tabela cod_mot_rest_compl_st; documento 172, seção 7): nenhum campo os usa mais. Revisão 32: 9 domínios novos, todos abertos: natureza_receita_icms_uf (19 valores), classe_enquadramento_ipi (31), selo_controle_ipi (50), classificacao_contribuinte_ipi (10) e tipo_documento_iss_df (8, o TAB_DOC_ISS do DF), do documento 172; tipo_dispositivo_documento_fiscal (6), tipo_transporte_carga_efd (7), tipo_assinante_comunicacao_efd (6) e tipo_servico_terminal_efd (6), do documento 175 (o tipo_conhecimento_embarque do documento 175 já existia desde o documento 43, com os mesmos 22 valores, e é reaproveitado). Valores novos em domínios existentes (carga, sem mudança de estrutura): bloco_destino_baixa ganha efd_1601 (documento 176) e modulo_fiscal_opcional ganha 13 valores de habilitação por empresa (documento 175). Revisão 34: 6 domínios novos, todos abertos: beneficio_zfm_alc (documento 158: 10 benefícios da Zona Franca de Manaus e das áreas de livre comércio); natureza_subconta_ecd (documento 184: 25 naturezas da subconta, com o número do manual como código); relacionamento_ecd (documento 184: 11 códigos do 0180); tipo_documento_ecd, motivo_substituicao_ecd e plano_referencial_ecd (documento 183: J800, J801 e COD_PLAN_REF do 0000). Valores novos em domínios existentes (carga, sem mudança de estrutura): tipo_regime_especial_federal ganha suframa_zfm_alc, tipo_lista_legal ganha zfm_alc_bens_excluidos, parametro_transicao ganha redutor_compras_governamentais e campo_criterio_regra ganha 7 critérios (documento 158); modulo_fiscal_opcional ganha ecd_moeda_funcional, ecd_subcontas_ras e ecd_consolidada (documento 184); classificacao_item_nfgas recebe os 46 códigos do cClass da NFGás (Q184-14). Revisão 35: 4 domínios novos, todos abertos: motivo_suspensao_cnpj (documento 190, Q190-1: 24 motivos do Anexo I da IN RFB 2.333/2026, Anexo VI da IN 2.119); ecf_situacao_inicio_periodo, ecf_situacao_especial e ecf_evento_scp (documento 192, Q192-2: 21 valores do registro 0000 da ECF, com o número do manual como código). Valores novos em domínios existentes (carga, sem mudança de estrutura): situacao_cadastral_cnpj (5), tipo_regime_especial_federal (+2), situacao_suspensao_regime_especial (+3), tipo_lista_legal (+autopecas_lei_10485), modulo_fiscal_opcional (+ipi_suspensao e ipi_apuracao), motivo_exclusao_programa (+4), origem_parcelamento_tributario (+plano_regularizacao_confia), parametro_ecf (+limite_moeda_exterior_anual) e classificacao_programa_conformidade (5 do Sintonia). Revisão 36: 9 domínios novos, todos abertos: instituto_beneficio_ibs_cbs (5), motivo_ineficacia_consulta (6), tipo_beneficio_programa_conformidade (7), tipo_penalidade_ibs_cbs (29) e hipotese_reducao_multa (4) (documento 159; D-N524, D-N525 e D-N526, Q196-2); hipotese_fato_gerador_is (8), tipo_contribuinte_is (5), tipo_base_calculo_is (7) e grupo_produto_is (7) (documento 196, Q196-7). Valores novos em domínios existentes (carga, sem mudança de estrutura): programa_conformidade (+pnct) e hipotese_valor_mercado (+imposto_seletivo_demais_hipoteses, art. 414, VI). Revisão 37: 2 domínios novos, abertos: base_regime_especifico (23 valores: as bases de cálculo da lei para os regimes específicos de serviços financeiros, seguro e plano de saúde) e tipo_relacao_dere (11 valores: os papéis da pessoa identificada na DeRE) (documento 198; D-N529 e D-N530, Q198-1 e Q198-7). Valor novo é carga, sem mudança de estrutura. Revisão 40: 5 domínios novos, todos abertos: tecnologia_propulsao_veiculo (14) e categoria_veiculo_eficiencia (8) (documento 204; D-N548, Q204-1); tipo_atividade_pd_mover (6) (documento 206; D-N548); destinacao_autopeca_venda (7) e tipo_perfil_autopecas (8) (documento 209; D-N548, Q209-1). Revisão 43: 9 domínios novos, todos abertos: acordo_st_icms (4), metodo_calculo_st_uf (5), perfil_remetente_st (4) e hipotese_nao_aplicacao_st (9) (documento 215; D-N571, Q215-2); condicao_produto_is (5), metodologia_valor_referencia_is (5), tipo_pequeno_produtor_is (5), destinacao_gas_natural_is (3) e modalidade_prognostico_is (6) (documento 216; D-N575, Q216-2). Revisão 45: 1 domínio novo, aberto: bandeira_cartao_dfe (28 valores, a tabela de bandeiras do Portal da NF-e; D-N588, Q221-11). Revisão 47: 3 domínios novos, abertos: categoria_veiculo_via (14), modalidade_passagem_via (5) e modalidade_pagamento_via (6) (NFS-e Via, schema v1.01 e NT 010; documento 227; D-N595, Q227-1). Revisão 49: 1 domínio novo, aberto: descricao_estoque_abertura_cbs (10 códigos provisórios da tabela da NT 13/2026; documento 226, D-N600: Q226-1). Revisão 56: 2 domínios novos, abertos: tipo_movimento_remessa_bancaria (13 comandos de cobrança da remessa, que cada driver traduz para o código do banco) e motivo_baixa_titulo_bancario (9 motivos da baixa do título, que separam o que paga do que só encerra a cobrança) (documento 250; D-N639 a D-N658: R107). Revisão 69: 5 domínios novos, abertos e provisórios (nomes meus): tipo_acao_auditoria (18), canal_acao_auditoria (7), tipo_relacao_rastreio (11), tipo_transmissao (23) e motivo_retificacao_transmissao (6) (documentos 282 e 283; D-N766 a D-N769). |
| **Codigo** | *código (até 30) --- identidade* | --- |
| **Codigo_Externo_Integra_Contador** | *código (até 40), opcional* | Novo na revisão 5 (documento 57, D-N139). O valor que a API do Integra Contador usa para aquele valor do domínio (por exemplo, o nome da categoria da DCTFWeb). Carga vazia em categoria_dctfweb até um XML real confirmar a correspondência; as dicas de dados de teste (40 e GERAL_MENSAL, 50 e PF_MENSAL) não foram carregadas. |
| **Descricao** | *texto* | --- |
| **ID_Tabela_Oficial** | *referência (Cad_Tabela_Oficial, opcional)* | Novo na revisão 3 (documento 43). A tabela oficial de que a linha veio; vazio nas linhas criadas pelo usuário. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 7 --- valores de enumeração novos: Dominio (+tipo_faturamento_nfag, tipo_ligacao_nfag, categoria_ligacao_nfag, origem_quantidade_nfag, faixa_tarifa_nfag, grandeza_medida_nfag, motivo_nao_leitura_nfag, motivo_substituicao_nfag, classificacao_item_nfag, natureza_saldo_transicao_cbs, via_pedido_utilizacao_credito, motivo_estoque_sem_credito_anterior, motivo_inelegibilidade_estoque_cbs).*

*Revisão 6 --- valores de enumeração novos: Dominio (+modalidade_operacao_abi, natureza_operacao_abi, detalhe_operacao_abi, finalidade_nfeabi, tipo_emitente_abi, tipo_imovel_nota_abi, especie_imovel_abi, enquadramento_imovel_abi, tipo_instrumento_abi, forma_pagamento_abi, evento_pagamento_parcela_abi).*

*Revisão 5 --- campos novos: Codigo_Externo_Integra_Contador; valores de enumeração novos: Dominio (+situacao_cadastral_cnpj, situacao_solicitacao_cbs, tipo_operacao_integra_contador, situacao_apuracao_mit).*

*Revisão 4 --- campos alterados (documento 51): Dominio.*

*Revisão 3 --- campos novos (documento 43): ID_Tabela_Oficial.*

*Revisão 9 --- valores de enumeração novos: Dominio (+forma_tributacao_periodo_credito, tipo_periodo_credito_puc, detentor_credito_puc, tipo_item_estoque_abertura_cbs, motivo_inelegibilidade_bem_usado_cbs).*

*Revisão 10 --- valores de enumeração novos: Dominio (+tipo_hora_ponto).*

*Revisão 11 --- valores de enumeração novos: Dominio (+parametro_transicao, fase_transicao_tributaria).*

*Revisão 13 --- valores de enumeração novos: Dominio (+tipo_admissao_esocial, tipo_provimento_esocial, treinamento_capacitacao_esocial).*

*Revisão 14 --- valores de enumeração novos: Dominio (+indicador_perfil_ecf, parametro_ecf).*

*Revisão 17 --- valores de enumeração novos: Dominio (+natureza_aliquota, modo_composicao_noturna, hipotese_legal_temporario, plano_rpps, regime_previdenciario, segmento_plano_referencial).*

*Revisão 18 --- valores de enumeração novos: Dominio (+forma_tributacao_ecf, tipo_entidade_imune_ecf).*

*Revisão 19 --- campos alterados: Dominio.*

*Revisão 22 --- campos alterados: Dominio.*

*Revisão 24 --- campos alterados: Dominio.*

*Revisão 25 --- campos alterados: Dominio.*

*Revisão 26 --- campos alterados: Dominio.*

*Revisão 27 --- campos alterados: Dominio.*

*Revisão 29 --- valores de enumeração novos: Dominio (+programa_conformidade, classificacao_programa_conformidade, motivo_exclusao_programa, motivo_cancelamento_selo, tipo_documento_ajuste_ibs_cbs, indicacao_registro_medicamento, meio_pagamento_vinculo_dfe, classificacao_item_nf3e, classificacao_item_nfgas, motivo_substituicao_nfgas, motivo_substituicao_nf3e).*

*Revisão 30 --- valores de enumeração novos: Dominio (+grupo_criterio_uso_preponderante, hipotese_uso_consumo_pessoal, motivo_inelegibilidade_alienacao_uso_pessoal, componente_base_calculo_ibs_cbs, metodo_valor_mercado, hipotese_valor_mercado, tipo_viagem_bpe_rodoviario, tipo_viagem_bpe_aereo, tipo_desconto_bpe_rodoviario, tipo_desconto_bpe_aereo, tipo_servico_bpe, tipo_acomodacao_bpe, tipo_veiculo_travessia_bpe, forma_pagamento_bpe, indicador_beneficio_icms, responsavel_retencao_icms_st, motivo_restituicao_complemento_icms_st, origem_processo_icms, tipo_frete_redespacho).*

*Revisão 31 --- valores de enumeração novos: Dominio (+modelo_intermediacao, hipotese_fato_gerador, tipo_ajuste_operacao_cbs, hipotese_acrescimo_cbs, agente_cadeia_combustiveis).*

*Revisão 32 --- campos alterados: Dominio; valores de enumeração novos: Dominio (+natureza_receita_icms_uf, classe_enquadramento_ipi, selo_controle_ipi, classificacao_contribuinte_ipi, tipo_documento_iss_df, tipo_dispositivo_documento_fiscal, tipo_transporte_carga_efd, tipo_assinante_comunicacao_efd, tipo_servico_terminal_efd).*

*Revisão 34 --- valores de enumeração novos: Dominio (+beneficio_zfm_alc, natureza_subconta_ecd, relacionamento_ecd, tipo_documento_ecd, motivo_substituicao_ecd, plano_referencial_ecd).*

*Revisão 35 --- valores de enumeração novos: Dominio (+motivo_suspensao_cnpj, ecf_situacao_inicio_periodo, ecf_situacao_especial, ecf_evento_scp).*

*Revisão 36 --- valores de enumeração novos: Dominio (+instituto_beneficio_ibs_cbs, motivo_ineficacia_consulta, tipo_beneficio_programa_conformidade, tipo_penalidade_ibs_cbs, hipotese_reducao_multa, hipotese_fato_gerador_is, tipo_contribuinte_is, tipo_base_calculo_is, grupo_produto_is).*

*Revisão 37 --- valores de enumeração novos: Dominio (+base_regime_especifico, tipo_relacao_dere).*

*Revisão 40 --- valores de enumeração novos: Dominio (+tecnologia_propulsao_veiculo, categoria_veiculo_eficiencia, tipo_atividade_pd_mover, destinacao_autopeca_venda, tipo_perfil_autopecas).*

*Revisão 43 --- valores de enumeração novos: Dominio (+acordo_st_icms, metodo_calculo_st_uf, perfil_remetente_st, hipotese_nao_aplicacao_st, condicao_produto_is, metodologia_valor_referencia_is, tipo_pequeno_produtor_is, destinacao_gas_natural_is, modalidade_prognostico_is).*

*Revisão 45 --- valores de enumeração novos: Dominio (+bandeira_cartao_dfe).*

*Revisão 47 --- valores de enumeração novos: Dominio (+categoria_veiculo_via, modalidade_passagem_via, modalidade_pagamento_via).*

*Revisão 49 --- valores de enumeração novos: Dominio (+descricao_estoque_abertura_cbs).*

*Revisão 56 --- valores de enumeração novos: Dominio (+tipo_movimento_remessa_bancaria, motivo_baixa_titulo_bancario).*

*Revisão 105 (revisão 68 do dicionário) --- valores de enumeração novos: Dominio (+parametro_vigente, tipo_jornada_esocial, tempo_parcial_esocial, regime_jornada_esocial, formato_assinatura, algoritmo_digest_assinatura, algoritmo_assinatura, canonicalizacao_assinatura, alvo_assinatura, perfil_procuracao_esocial, ambiente_envio, periodo_cota_abono, acao_excesso_cota_abono, canal_historico_esocial, tipo_consulta_historico, origem_reembolso_saude).*

*Revisão 106 (revisão 69 do dicionário) --- valores de enumeração novos: Dominio (+tipo_acao_auditoria, canal_acao_auditoria, tipo_relacao_rastreio, tipo_transmissao, motivo_retificacao_transmissao).*

*Revisão 107 (revisão 70 do dicionário) --- valores de enumeração novos: Dominio (+tipo_segredo_cofre); Cad_Permissao.Acao (+gerir_segredo).*

*Revisão 108 (revisão 71 do dicionário) --- valores de enumeração novos: Cad_Classe_Sistema, domínio tipo_segredo_cofre (+chave_aplicacao, segredo_callback, credencial_pfe).*

*Revisão 109 (revisão 72 do dicionário) --- valores de enumeração novos: Dominio (+provedor_mensagem, provedor_pagamento_loja, tipo_operacao_provedor); Cad_Permissao.Acao (+gerir_canal_mensagem, enviar_mensagem, gerir_pagamento_loja, estornar_pagamento_loja); Cad_Classe_Sistema, domínio tipo_segredo_cofre (+token_api).*

Cad_Pais

Cadastro de países pelos códigos oficiais de cada sistema. Revisado na
revisão 41: o antigo Codigo_IBGE era ambíguo --- a tabela de 4 dígitos
usada na NF-e/CT-e e no SPED é a do BACEN --- e cada sistema oficial usa
um código diferente. Os códigos são a identidade: código diferente é
país diferente (seção 2.3). A própria Tabela 6 do eSocial traz os casos
que Alberto citou: extintos --- 025 Alemanha Oriental e 840 URSS, 047
Antilhas Holandesas; sucessão --- 388 Sérvia e Montenegro → 737 Sérvia e
498 Montenegro; renomeados com o mesmo código --- 754 Essuatíni (antiga
Suazilândia), 449 Macedônia do Norte.

*Vigência: sim --- Vigencia_Inicio é a data de criação na tabela oficial
ou da mudança de nome; Vigencia_Fim, o dia anterior à mudança de nome ou
a data de extinção. Um país extinto nunca é apagado: sua última versão é
encerrada e ele é ligado aos sucessores em Cad_Pais_Sucessao.*

  ------------------------- ----------------- ----------------------------------------
  **Campo**                 **Tipo lógico**   **Descrição / regra**

  **ID_Pais**               *identificador*   Chave de negócio estável.

  **ID_Pais_Versao**        *identificador da Chave primária da versão (tabela física
                            versão*           Cad_Pais_Versao). ID_Pais é a
                                              identidade, única e referenciada pelas
                                              outras tabelas; cada versão guarda a sua
                                              janela de vigência --- Fase 0, seção 2.

  **Codigo_Bacen**          *código (4) ---   Tabela de Países do BACEN, usada na
                            identidade*       NF-e/CT-e (cPais) e no SPED (registro
                                              0150). Brasil = 1058.

  **Codigo_Siscomex**       *código (3) ---   Tabela 6 do eSocial e Siscomex. Brasil =
                            identidade*       105.

  **Codigo_Iso_Alfa2**      *código (2) ---   ISO 3166 (BR) --- bancos, SWIFT,
                            identidade*       integrações.

  **Codigo_Iso_Alfa3**      *código (3) ---   ISO 3166 (BRA).
                            identidade*       

  **Codigo_Iso_Numerico**   *código (3) ---   ISO 3166 (076).
                            identidade*       

  **Nome**                  *texto*           Nome oficial na versão --- uma mudança
                                              de nome é uma nova versão, com o mesmo
                                              ID e os mesmos códigos.

  **Vigencia_Inicio**       *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*            Último dia em que esta versão vale
                                              (inclusive). Sempre preenchida:
                                              31/12/9999 quando o fim é indefinido
                                              (versão vigente) --- convenção da Fase
                                              0, seção 2.

  **Motivo_Vigencia**       *texto, opcional* Por que esta versão foi criada.
  ------------------------- ----------------- ----------------------------------------

Cad_Pais_Sucessao

Nova na revisão 41. Liga um país extinto aos sucessores --- um para
vários no desmembramento (Sérvia e Montenegro → Sérvia e Montenegro).
Serve à migração assistida dos endereços e do país de origem dos
participantes (seção 2.3).

*Vigência: não --- registra um evento.*

  ---------------------- ------------------ ----------------------------------------
  **Campo**              **Tipo lógico**    **Descrição / regra**

  **ID_Pais_Sucessao**   *identificador*    ---

  **ID_Pais_Origem**     *referência        O país extinto.
                         (Cad_Pais)*        

  **ID_Pais_Sucessor**   *referência        Um dos países que o sucederam.
                         (Cad_Pais)*        

  **Data_Sucessao**      *data*             Primeiro dia do sucessor.

  **Tipo**               *enumeração        novo_codigo: o mesmo país passou a ter
                         {desmembramento,   outro código na tabela oficial ---
                         fusao,             sucessão 1 para 1.
                         incorporacao,      
                         novo_codigo}*      

  **Observacao**         *texto, opcional*  Ato ou tabela oficial de origem.
  ---------------------- ------------------ ----------------------------------------

Cad_Estado

Unidade federativa, pelo código do IBGE. Revisado na revisão 41,
confirmado por Alberto: só UFs brasileiras (tabela do IBGE) --- endereço
no exterior usa campos de texto (Cad_Participante_Endereco), como a NF-e
exige; a antiga ideia de cadastrar divisões administrativas de outros
países saiu, sem uso em nenhum documento fiscal brasileiro.

*Vigência: sim --- nova versão quando muda o nome; mudança de código é
UF nova, ligada por sucessão.*

  ---------------------- ----------------- ----------------------------------------
  **Campo**              **Tipo lógico**   **Descrição / regra**

  **ID_Estado**          *identificador*   ---

  **ID_Estado_Versao**   *identificador da Chave primária da versão (tabela física
                         versão*           Cad_Estado_Versao). ID_Estado é a
                                           identidade, única e referenciada pelas
                                           outras tabelas; cada versão guarda a sua
                                           janela de vigência --- Fase 0, seção 2.

  **Codigo_IBGE**        *código (2) ---   Código da UF (ex.: 35 = SP). O primeiro
                         identidade*       dígito é a região (1 N, 2 NE, 3 SE, 4 S,
                                           5 CO) --- derivável, sem campo próprio.

  **Sigla**              *texto (2)*       Desmembrado do antigo \"Sigla / Nome\"
                                           (revisão 41). NF-e e SPED usam a sigla.

  **Nome**               *texto*           ---

  **Vigencia_Inicio**    *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**       *data*            Último dia em que esta versão vale
                                           (inclusive). Sempre preenchida:
                                           31/12/9999 quando o fim é indefinido
                                           (versão vigente) --- convenção da Fase
                                           0, seção 2.

  **Motivo_Vigencia**    *texto, opcional* Por que esta versão foi criada.
  ---------------------- ----------------- ----------------------------------------

Cad_Municipio

Município, pelo código do IBGE --- amarrado ao estado (revisão 41). Só
municípios brasileiros.

*Vigência: sim --- município criado, instalado ou com nome corrigido;
município desmembrado gera registro novo, ligado por
Cad_Municipio_Sucessao.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Municipio** | *identificador* | --- |
| **ID_Municipio_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Municipio_Versao). ID_Municipio é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo_IBGE** | *código (7) --- identidade* | Alterado na revisão 3 (documento 43). 2 dígitos da UF + 4 do município + 1 dígito verificador (ex.: 3550308 = São Paulo). Regra de integridade: os 2 primeiros dígitos têm de ser iguais a Cad_Estado.Codigo_IBGE do ID_Estado; o dígito verificador deve ser válido, mas a regra apenas avisa (não rejeita) para os 9 códigos oficiais do IBGE que não a cumprem: 2201919, 2201988, 2202251, 2611533, 3117836, 3152131, 4305871, 5203939 e 5203962. |
| **Codigo_Siafi** | *código (4), opcional* | Adicionado na revisão 41: código TOM/SIAFI, usado pela Receita no cadastro do CNPJ --- necessário para converter o município devolvido pelo auto-cadastro (Cad_Participante.Origem_Cadastro = auto_receita) para o código IBGE. |
| **Nome** | *texto* | Nome oficial --- muda por lei ou correção de grafia do IBGE, em nova versão. |
| **ID_Estado** | *referência (Cad_Estado) --- identidade* | --- |
| **Tipo_Municipio** | *enumeração {municipio, exterior, origem_nao_informada}, opcional* | Revisão 30 (documento 168, seção 3.3, G3; D-N460 e D-N461): exterior: a sentinela 9999999. origem_nao_informada: a sentinela 9999998, usada só no COD_MUN_ORIG do CT-e simplificado. Vazio nos municípios reais. A regra de integridade do código ignora as sentinelas. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos alterados (documento 43): Codigo_IBGE.*

*Revisão 30 --- campos novos: Tipo_Municipio.*

Cad_Municipio_Sucessao

Liga um município encerrado ao(s) que o sucederam --- registro novo
sempre que o código muda (seção 2.3). Usada na migração assistida dos
endereços.

*Vigência: não --- registra um evento.*

  --------------------------- ------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**    **Descrição / regra**

  **ID_Municipio_Sucessao**   *identificador*    ---

  **ID_Municipio_Origem**     *referência        O município encerrado.
                              (Cad_Municipio)*   

  **ID_Municipio_Sucessor**   *referência        Um dos municípios que o sucederam.
                              (Cad_Municipio)*   

  **Data_Sucessao**           *data*             Primeiro dia do sucessor.

  **Tipo**                    *enumeração        novo_codigo: o mesmo item passou a ter
                              {desmembramento,   outro código na tabela oficial ---
                              fusao,             sucessão 1 para 1, migração proposta
                              incorporacao,      automaticamente.
                              novo_codigo}*      

  **Observacao**              *texto, opcional*  Ato ou tabela oficial de origem.
  --------------------------- ------------------ ----------------------------------------

Classificação de mercadorias --- SH, NCM e nomenclaturas de outros
países (revisão 42)

Pedido de Alberto: o cadastro de NCM precisa respeitar toda a estrutura
publicada no Portal Único Siscomex (CLASSIF) --- hierarquia pai e filho,
com itens sintéticos e analíticos --- e ficar harmonizado com as
nomenclaturas de outros países (CN e TARIC da União Europeia, HTSUS dos
Estados Unidos, tarifa aduaneira da China e outras), para que o produto
já atenda às regras ao ser vendido ou comprado em outro país. O ponto de
encontro de todas é o Sistema Harmonizado (SH/HS) da Organização Mundial
das Aduanas: os 6 primeiros dígitos são iguais no mundo todo; cada país
ou bloco acrescenta os seus depois --- NCM (Mercosul) 8 dígitos, CN (UE)
8, TARIC (UE) 10, HTSUS (EUA) 10, China 10.

Por isso o antigo Cad_NCM deu lugar a um cadastro genérico, no mesmo
princípio de cadastro único do resto do dicionário:
Cad_Nomenclatura_Mercadoria (qual nomenclatura),
Cad_Classificacao_Mercadoria (a árvore de códigos de cada uma, ancorada
no SH6) e as tabelas que só existem no Brasil (Ex da TIPI, Imposto
Seletivo) presas aos códigos da nomenclatura NCM. Não há conversão
automática entre nomenclaturas além dos 6 dígitos: a classificação no
país de destino é responsabilidade do importador ou despachante de lá
--- o sistema sugere os códigos com o mesmo SH6 e o usuário confirma
(Cad_Produto_Servico_Classificacao_Exterior, seção 5). O SH muda de
edição a cada cerca de cinco anos (a próxima, SH 2028, vigora a partir
de 1º/01/2028) e cada país adota a nova edição na sua data --- por isso
a edição tem vigência e as tabelas de correlação da OMA entram como
sucessão. Tarifas, atributos (DUIMP/DU-E) e medidas de outros países
ficam para o módulo de Comércio Exterior; aqui entra só a classificação.

Estrutura oficial da NCM no Portal Único, reproduzida em
Cad_Classificacao_Mercadoria: capítulo (2 dígitos, ex.: 01), posição (4
--- 01.01), subposição de 1º nível (5 --- 0101.2), subposição de 2º
nível (6 --- 0101.21), item (7 --- 0101.21.1) e subitem (8 ---
0101.21.00). Só o subitem é analítico --- o único que vai para produto e
nota fiscal; os demais níveis são sintéticos e existem para dar sentido
à descrição (muitos subitens se chamam só \"\-- Outros\") e para regras
que valem para um ramo inteiro, como o Imposto Seletivo. A tabela
oficial traz, por código, a descrição, a data de início e de fim (as
vigentes com 31/12/9999, igual à convenção da seção 2.1) e o ato legal
de origem (tipo, número e ano).

O ente federativo responsável (EFR) é a União, o Estado, o Distrito
Federal ou o Município a que a administração pública está subordinada. O
S-1000 do eSocial informa cnpjEFR (obrigatório para natureza jurídica do
grupo 1, administração pública) e o R-1000 da Reinf informa ideEFR e,
quando o órgão é uma unidade autônoma, cnpjEFR; por isso o cadastro fica
na Fase 0, comum a Folha & RH e a Contabilidade & Fiscal. A carga
inicial vem do arquivo oficial de entes federativos responsáveis (CNPJ,
UF e Ente Federativo; 5.596 linhas): a carga completa com zeros à
esquerda os CNPJs que perderam os zeros (1.870 linhas com 9 a 13
dígitos) e rejeita o que continuar diferente de 14 posições; o tipo do
ente é deduzido (UF "BR" é a União, o nome que começa por "Governo" é
estado ou Distrito Federal, o resto é município); o município é casado
por nome e UF, e o que não casar vira pendência da carga, porque o
sistema nunca escolhe sozinho.

Cad_Ente_Federativo_Responsavel

Nova na revisão 46 (Bloco 4). Tabela oficial dos entes federativos que
podem ser responsáveis por órgãos públicos no eSocial e na Reinf.
Cadastro mestre, carregado pelo mecanismo do Bloco 2 (Cad_Tabela_Oficial
e Mov_Carga_Tabela_Oficial).

*Vigência: sim --- o ente pode mudar de nome ou de CNPJ; o registro
antigo continua valendo para os períodos em que foi usado.*

  ------------------------------ ------------------- -----------------------------------------
  **Campo**                      **Tipo lógico**     **Descrição / regra**

  **ID_Ente_Federativo**         *identificador*     ---

  **ID_Ente_Federativo_Versao**  *identificador da   Chave primária da versão (tabela física
                                 versão*             Cad_Ente_Federativo_Responsavel_Versao).
                                                     ID_Ente_Federativo é a identidade, única
                                                     e referenciada pelas outras tabelas; cada
                                                     versão guarda a sua janela de vigência
                                                     --- Fase 0, seção 2.

  **Cnpj_Ente**                  *código (14) ---    Texto com zeros à esquerda preservados e
                                 identidade*         aceitando caracteres alfanuméricos (CNPJ
                                                     alfanumérico, Manual do Desenvolvedor
                                                     2.8).

  **Nome_Ente**                  *texto*             Coluna \"Ente Federativo\" do arquivo de
                                                     carga.

  **Tipo_Ente**                  *enumeração {uniao, Deduzido na carga, conforme o texto
                                 estado,             acima.
                                 distrito_federal,
                                 municipio}*

  **ID_Estado**                  *referência         A União não tem UF.
                                 (Cad_Estado,
                                 opcional)*

  **ID_Municipio**               *referência         Preenchido só quando Tipo_Ente =
                                 (Cad_Municipio,     municipio. Casado por nome e UF; o que
                                 opcional)*          não casar fica como pendência.

  **Vigencia_Inicio**            *data*              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*              Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**            *texto, opcional*   Por que esta versão foi criada.
  ------------------------------ ------------------- -----------------------------------------


Revisão 47 (Bloco 5): o calendário de feriados, os códigos de receita de
DARF e as regras de vencimento nascem na Fase 0 porque mais de um módulo
os consome --- o Fiscal (MIT, DCTFWeb e retenções), a Folha (vencimento
de INSS, IRRF e FGTS) e a Tesouraria. Mesmo critério do ente federativo
responsável (revisão 46).


Quatro cadastros nascem na Fase 0, pelo mesmo motivo que levou o ente
federativo responsável para lá no Bloco 4: mais de um módulo os consome.
O calendário de feriados e as regras de vencimento servem ao Fiscal, à
Folha (vencimento de INSS, FGTS e IRRF) e à Tesouraria; os códigos de
receita servem a todos os módulos que geram guia. Esta posição foi
confirmada em 01/10/2026 (registrado na conversa; o Alberto a confirma
na aprovação do bloco).


O dicionário não tinha calendário. Qualquer regra de "antecipa" ou
"prorroga" precisa dele. A fonte oficial dos feriados bancários é o
calendário do Banco Central; o dia não útil para fins de pagamento é
sábado, domingo ou feriado bancário. Estado e município entram para os
módulos que dependem do calendário local (Folha e Tesouraria); para
tributo federal vale o calendário nacional (premissa, seção __).

Cad_Feriado

Nova na revisão 47 (Bloco 5). Um dia que não é útil para o calendário indicado. Carga anual pelo
mecanismo de Cad_Tabela_Oficial (feriados_bancarios_bcb); feriados
estaduais e municipais são cadastrados à mão. A unicidade é por data,
abrangência, estado e município.

*Vigência: não --- cada linha é um dia; um feriado revogado é excluído da lista.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Feriado** | *identificador* | --- |
| **Data** | *data* | O dia do feriado. |
| **Descricao** | *texto (100)* | Nome do feriado. |
| **Abrangencia** | *enumeração {nacional, estadual, municipal}* | Nacional vale para todo o país. Revisão 46 (documento 224; D-N590: C28): no cálculo de prazo de obrigação e tributo federal só vale `nacional`. |
| **ID_Estado** | *referência (Cad_Estado, opcional)* | Obrigatório quando Abrangencia = estadual. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional)* | Obrigatório quando Abrangencia = municipal. |
| **Feriado_Bancario** | *booleano* | Verdadeiro quando não há expediente bancário no dia. Só os feriados bancários tornam o dia não útil para pagamento de tributo. Revisão 46 (documento 224; D-N590: C28): para obrigação e tributo federal conta **só feriado nacional**; feriado estadual ou municipal não muda a data (exemplo do contador: 25 de janeiro em São Paulo). Seguem abertos Carnaval e Corpus Christi na regra dos dez dias úteis e a carga de 2014 a 2026. |
| **Natureza** | *enumeração {civil, religioso}, opcional* | Adicionado na revisão 51. Obrigatório quando Vale_Descanso_Trabalhista é verdadeiro. Civil: lei federal, data magna do estado ou centenário do município (Lei 9.093/1995, art. 1º). Religioso: dia de guarda declarado em lei municipal, até quatro por município, incluída a Sexta-Feira da Paixão (art. 2º); passar de quatro gera aviso, sem bloqueio. |
| **Vale_Descanso_Trabalhista** | ** | Adicionado na revisão 51. Verdadeiro quando o dia é feriado para o descanso semanal remunerado e para a folha (Lei 605/1949). Não é o mesmo que Feriado_Bancario: o Carnaval, por exemplo, é dia sem expediente bancário e não é feriado trabalhista. Para a Folha, o feriado municipal só conta para o vínculo cujo município de trabalho é o do feriado (Folha & RH, seção 6). |
| **Fonte** | *texto, opcional* | Calendário do Banco Central, ato legal ou lançamento manual. |

*Revisão 46 --- campos alterados: Feriado_Bancario, Abrangencia.*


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

Nova na revisão 47 (Bloco 5). A raiz de 4 dígitos de um código de receita de DARF. Carga da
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

Nova na revisão 47 (Bloco 5). O código de receita completo, de 6 dígitos, como o MIT, a DCTFWeb,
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


A DCTFWeb tem duas datas que não se confundem: o prazo de entrega da
declaração (último dia útil do mês seguinte, na categoria Geral) e o
vencimento do DARF (dia 20 do mês seguinte, para a contribuição
previdenciária, e outros dias para os demais tributos). O ERP calcula as
duas como previsão, a partir desta tabela e do calendário. O vencimento
oficial vem no XML de saída (dtVenc do grupo PerfilDarf) e prevalece
sobre a previsão; a diferença vira pendência (Contabilidade & Fiscal, seção 22.6).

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

  **PIS/Pasep e Cofins**                 Dia 25 do mês seguinte (financeiras: dia 20,         *Antecipa.*
                                         confirmado pelo contador, C14(c))

  **IPI**                                Dia 25 do mês seguinte (exceções por produto, a      *Antecipa.*
                                         confirmar)

  **FGTS Digital**                       Dia 20 do mês seguinte (parâmetro; C374)             *Antecipa.*

  **DAS (Simples Nacional)**             Dia 20 do mês seguinte                               *Prorroga.*

  **Entrega: DCTFWeb Geral e             Último dia útil do mês seguinte                      *Já é dia útil.*
  Reclamatória**

  **Entrega: DCTFWeb 13º salário**       Dia 20 de dezembro                                   *Conforme a regra.*

  **Entrega: Espetáculo Desportivo e     Segundo dia útil após o evento; último dia útil do   *Já é dia útil.*
  Aferição**                             mês da aferição

  **IRRF (geral, mensal)**               Dia 20 do mês seguinte ao pagamento (C14(b))         *A confirmar.*

  **IOF (resgate) e CIDE**               Descontados direto na conta bancária no resgate,     *Não se aplica.*
                                         sem guia própria nesse caso (C14(b))

  **IRRF diário, decendial, quinzenal    *Sem valor inicial: a tabela completa depende do     *A definir.*
  e semanal; IOF de crédito, câmbio e    contador.*
  seguro; demais**
  -------------------------------------- ---------------------------------------------------- ----------------------

Revisão 46 (documento 224; D-N590: C14, resposta do contador de 16/11/2026): os valores de contribuição previdenciária, PIS e Cofins, IPI, IRPJ e CSLL, FGTS Digital e DAS foram **validados**, mas o contador avisa que as datas podem variar e não ficam eternas: seguem como parâmetros com vigência. O ajuste anual (março) e as entregas não estavam na pergunta e ficam provisórios. O vencimento do IRRF é o dia 20 do mês seguinte ao pagamento; o do PIS e da Cofins de instituição financeira, o dia 20 do mês seguinte ao fato gerador (confirmado). IOF e CIDE são descontados direto na conta bancária no resgate, sem guia própria nesse caso. Os percentuais do empregador (alíquota de contribuição previdenciária, RAT, Senar e CPRB) variam de empresa para empresa e **não têm valor fixo na carga**; a tabela de retenção do Mafon (`Cad_Retencao_Federal_Parametro`) é legal e não muda (dúvida ao contador: C360). A regra do dia não útil por tributo (C14 f) **não foi aplicada** e voltou ao contador; até lá o dia não útil do IRRF fica "a confirmar". Seguem em "a definir": IRRF diário, decendial, quinzenal e semanal, IOF de crédito, câmbio e seguro, exceções do IPI e prazos da Reinf.

Cad_Regra_Vencimento

Nova na revisão 47 (Bloco 5). Uma regra de prazo para pagamento de tributo ou entrega de
declaração, por vigência. A data vem da regra, e nunca de uma exceção
escrita no código.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Regra_Vencimento** | *identificador* | --- |
| **ID_Regra_Vencimento_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Regra_Vencimento_Versao). ID_Regra_Vencimento é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Finalidade** | *enumeração {pagamento, entrega_declaracao, opcao, cancelamento_opcao, comunicacao_cadastral}* | Alterado na revisão 3 (documento 43). O vencimento do DARF ou da guia, o prazo de entrega da declaração, ou o prazo de opção ou de cancelamento da opção (doc 46). Revisão 31 (documento 157, seção 8.2, Q157-13): comunicacao_cadastral é o prazo do art. 108 do Decreto 12.955 (último dia útil do mês seguinte ao ato), comparado com Mov_Filial_Evento_Cadastral.Data_Comunicacao; atraso gera aviso. |
| **Origem_Declaracao** | *enumeração {esocial, reinf_cp, reinf_ret, mit, sero, fgts_digital, das, outra, iss_fixo_sociedade_profissionais, regime_ibs_cbs_simples, cooperativa_regime_especifico, subvencao_investimento}, opcional* | Alterado na revisão 3 (documento 43). A que fonte a regra se aplica. Vazio vale para qualquer origem. Os quatro valores finais são do doc 46: ISS fixo da SUP, regime regular de IBS/CBS no Simples, regime específico da cooperativa e subvenção para investimento. |
| **Periodicidade** | *enumeração {diaria, semanal, decendial, quinzenal, mensal, trimestral, anual}, opcional* | Periodicidade do débito. Vazio vale para qualquer uma. |
| **ID_Codigo_Receita_Raiz** | *referência (Cad_Codigo_Receita_Raiz, opcional)* | Regra específica de uma raiz de código de receita; vence as de origem e periodicidade. |
| **ID_Obrigacao** | *referência (Cad_Obrigacao_Acessoria, opcional)* | Novo na revisão 3 (documento 43). A obrigação a que a regra se aplica (por exemplo SPED_CONTRIBUICOES, ISS_FIXO_SUP); vazio vale para qualquer. |
| **Referencia_Fim** | *enumeração {fim_do_mes, fim_do_trimestre, fim_do_decendio, fim_da_quinzena, fim_da_semana, dia_do_fato, ano_calendario}* | O ponto a partir do qual o prazo conta. |
| **Meses_Deslocamento** | *número* | Quantos meses depois do ponto de referência (por exemplo 1 para o mês seguinte). |
| **Tipo_Dia** | *enumeração {dia_fixo, ultimo_dia_util, dias_uteis_apos}* | Como o dia é escolhido dentro do mês. |
| **Dia_Fixo** | *número, opcional* | O dia do mês quando Tipo_Dia = dia_fixo. |
| **Mes_Fixo** | *número, opcional* | O mês do ano quando o prazo cai em mês fixo (março no ajuste anual, dezembro no 13º). |
| **Dias_Uteis_Apos** | *número, opcional* | Quando Tipo_Dia = dias_uteis_apos (por exemplo 2 no espetáculo desportivo). |
| **Dia_Nao_Util** | *enumeração {antecipa, prorroga}* | Para onde vai a data quando cai em sábado, domingo ou feriado bancário. |
| **Dias_Antecedencia_Alerta** | *número, opcional* | Novo na revisão 3 (documento 43). Quantos dias antes do vencimento o aplicativo avisa; parâmetro, nunca valor fixo no código. |
| **Fundamento_Legal** | *texto, opcional* | A norma que fixa o prazo. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga inicial sai provisória até o contador validar (mecanismo do Bloco 3). |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia, opcional)* | A validação do contador, pela área de aprovação validacao_dado_legal. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 43): ID_Obrigacao, Dias_Antecedencia_Alerta; campos alterados (documento 43): Finalidade, Origem_Declaracao.*

*Revisão 31 --- valores de enumeração novos: Finalidade (+comunicacao_cadastral).*


Cad_Nomenclatura_Mercadoria

Nova na revisão 42. O catálogo das nomenclaturas de classificação de
mercadorias. Carga inicial definida por Alberto: SH (OMA), NCM
(Mercosul), CN e TARIC (União Europeia), HTSUS (Estados Unidos) e a
tarifa aduaneira da China. Outras entram por cadastro, sem mudar a
estrutura.

*Vigência: sim --- a edição do SH adotada e o nome mudam em nova
versão.*

  ---------------------------- ------------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**                 **Descrição / regra**

  **ID_Nomenclatura**          *identificador*                 ---

  **ID_Nomenclatura_Versao**   *identificador da versão*       Chave primária da versão (tabela física
                                                               Cad_Nomenclatura_Mercadoria_Versao).
                                                               ID_Nomenclatura é a identidade, única e
                                                               referenciada pelas outras tabelas; cada
                                                               versão guarda a sua janela de vigência
                                                               --- Fase 0, seção 2.

  **Codigo**                   *código (até 20) ---            Ex.: SH, NCM, CN, TARIC, HTSUS,
                               identidade*                     CN_CHINA.

  **Nome**                     *texto*                         Ex.: Nomenclatura Comum do Mercosul.

  **Orgao_Responsavel**        *texto*                         Ex.: OMA, Comissão de Comércio do
                                                               Mercosul / Receita Federal, Comissão
                                                               Europeia, USITC, GACC.

  **ID_Nomenclatura_Base**     *referência                     A nomenclatura que esta estende: NCM,
                               (Cad_Nomenclatura_Mercadoria,   CN, HTSUS e China estendem o SH; TARIC
                               opcional)*                      estende a CN. Vazio só no SH.

  **Digitos_Analitico**        *número*                        Quantos dígitos tem o código do nível
                                                               analítico (SH 6, NCM 8, CN 8, TARIC 10,
                                                               HTSUS 10, China 10).

  **Edicao_SH**                *código (4)*                    A edição do Sistema Harmonizado adotada
                                                               nesta versão (ex.: 2022, 2028) --- cada
                                                               país adota a nova edição na sua data.

  **Fonte_Oficial**            *texto, opcional*               Onde a tabela oficial é publicada (ex.:
                                                               Portal Único Siscomex --- CLASSIF, para
                                                               a NCM).

  **Vigencia_Inicio**          *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                          Último dia em que esta versão vale
                                                               (inclusive). Sempre preenchida:
                                                               31/12/9999 quando o fim é indefinido
                                                               (versão vigente) --- convenção da Fase
                                                               0, seção 2.

  **Motivo_Vigencia**          *texto, opcional*               Por que esta versão foi criada.
  ---------------------------- ------------------------------- ----------------------------------------

Cad_Nomenclatura_Mercadoria_Pais

Nova na revisão 42. Em quais países cada nomenclatura vale --- NCM:
Brasil, Argentina, Paraguai e Uruguai; CN e TARIC: os países da União
Europeia. É o que responde \"para operar com este país, qual
nomenclatura se aplica\".

*Vigência: sim --- um país entra ou sai de um bloco com data (ex.:
adesão à União Europeia).*

  -------------------------- -------------------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**                  **Descrição / regra**

  **ID_Nomenclatura_Pais**   *identificador*                  Único por (ID_Nomenclatura, ID_Pais,
                                                              Vigencia_Inicio).

  **ID_Nomenclatura**        *referência                      ---
                             (Cad_Nomenclatura_Mercadoria)*   

  **ID_Pais**                *referência (Cad_Pais)*          ---

  **Vigencia_Inicio**        *data*                           Primeiro dia em que esta versão vale.

  **Vigencia_Fim**           *data*                           Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente) --- convenção da Fase
                                                              0, seção 2.

  **Motivo_Vigencia**        *texto, opcional*                Por que esta versão foi criada.
  -------------------------- -------------------------------- ----------------------------------------

Cad_SH_Secao

Nova na revisão 42, pedida por Alberto. As 21 seções do Sistema
Harmonizado (I a XXI), que agrupam os capítulos --- valem para todas as
nomenclaturas, por isso pertencem ao SH. Usadas em relatórios e BI.

*Vigência: sim --- descrição muda em nova versão; código novo é sempre
registro novo, ligado por sucessão (seção 2.3).*

  ------------------------ ----------------- ----------------------------------------
  **Campo**                **Tipo lógico**   **Descrição / regra**

  **ID_SH_Secao**          *identificador*   ---

  **ID_SH_Secao_Versao**   *identificador da Chave primária da versão (tabela física
                           versão*           Cad_SH_Secao_Versao). ID_SH_Secao é a
                                             identidade, única e referenciada pelas
                                             outras tabelas; cada versão guarda a sua
                                             janela de vigência --- Fase 0, seção 2.

  **Numero_Secao**         *código (até 5)   Em algarismos romanos, como publicado (I
                           --- identidade*   a XXI).

  **Descricao**            *texto*           Ex.: Animais vivos e produtos do reino
                                             animal.

  **Vigencia_Inicio**      *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*            Último dia em que esta versão vale
                                             (inclusive). Sempre preenchida:
                                             31/12/9999 quando o fim é indefinido
                                             (versão vigente) --- convenção da Fase
                                             0, seção 2.

  **Motivo_Vigencia**      *texto, opcional* Por que esta versão foi criada.
  ------------------------ ----------------- ----------------------------------------

Cad_Classificacao_Mercadoria

Nova na revisão 42 --- substitui o antigo Cad_NCM. A árvore de códigos
de cada nomenclatura, nível a nível, como publicada pelo órgão
responsável: pai e filho, sintético e analítico. Para a NCM, reproduz a
tabela do Portal Único Siscomex (CLASSIF).

*Vigência: sim --- descrição e alíquota mudam em nova versão;
Vigencia_Inicio e Vigencia_Fim vêm da data de início e de fim da tabela
oficial. Código novo é sempre registro novo, ligado por sucessão (seção
2.3).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Classificacao** | *identificador* | --- |
| **ID_Classificacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Classificacao_Mercadoria_Versao). ID_Classificacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Nomenclatura** | *referência (Cad_Nomenclatura_Mercadoria) --- identidade* | --- |
| **Codigo** | *código (até 10) --- identidade* | Sem pontos (ex.: 01012100). Único por nomenclatura --- em cada uma, o tamanho do código já distingue o nível. |
| **ID_Classificacao_Pai** | *referência (Cad_Classificacao_Mercadoria, opcional)* | O nível imediatamente acima, na mesma nomenclatura. Vazio só no capítulo. |
| **ID_Classificacao_SH** | *referência (Cad_Classificacao_Mercadoria, opcional)* | A âncora da harmonização: o código de 6 dígitos da nomenclatura SH ao qual este código pertence. Preenchido do nível de subposição de 2º nível para baixo; nos códigos da própria nomenclatura SH aponta para si mesmo. |
| **ID_SH_Secao** | *referência (Cad_SH_Secao, opcional)* | Só no capítulo --- os demais níveis herdam a seção pela hierarquia. |
| **Nivel** | *enumeração {capitulo, posicao, subposicao_1, subposicao_2, item, subitem, subdivisao_nacional}* | Tem de bater com o tamanho do código na nomenclatura. subdivisao_nacional cobre os dígitos 9 e 10 das nomenclaturas de 10 dígitos (TARIC, HTSUS, China). |
| **Analitico** | *booleano* | Verdadeiro só no último nível da nomenclatura (Cad_Nomenclatura_Mercadoria.Digitos_Analitico). Só código analítico pode ser vinculado a produto e a nota fiscal. Guardado, e não calculado, porque é o filtro de quase toda consulta --- com índice. |
| **Descricao** | *texto* | Exatamente como publicada no nível (ex.: \"\-- Outros\"). A descrição completa é a concatenação dos níveis acima, derivada pela hierarquia --- não é gravada. |
| **Tipo_Ato_Inicio** | *texto, opcional* | O ato legal que criou o código (ex.: Resolução Gecex), como vem na tabela oficial. |
| **Numero_Ato_Inicio** | *código (até 10), opcional* | --- |
| **Ano_Ato_Inicio** | *número, opcional* | --- |
| **Aliquota_Ipi** | *número, opcional* | Só em código analítico da NCM: a alíquota de IPI da TIPI (revisão 40). Os \"Ex\" da TIPI, com alíquota própria, ficam em Cad_NCM_Ex_Tipi (abaixo). |
| **Unidade_Estatistica** | *código (até 6), opcional* | Só em código analítico: a unidade estatística oficial (ex.: UN, KG, LT; revisão 45, D-N588: Q221-8: carregada da coluna uTrib da tabela NCM x uTrib de 01/10/2026, como unidade provisória; a sigla do litro é LT) --- revisão 40. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 45 --- campos alterados: Unidade_Estatistica.*

Cad_Classificacao_Mercadoria_Sucessao

Substitui Cad_NCM_Sucessao (revisão 42), agora para todas as
nomenclaturas. Liga um código encerrado ao(s) que o sucederam --- tanto
a troca de código dentro de uma nomenclatura (atualização da NCM) quanto
as tabelas de correlação da OMA entre edições do SH (ex.: SH 2022 → SH
2028). Usada na migração assistida dos produtos.

*Vigência: não --- registra um evento.*

  ------------------------------- --------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                   **Descrição / regra**

  **ID_Sucessao**                 *identificador*                   ---

  **ID_Classificacao_Origem**     *referência                       O código encerrado.
                                  (Cad_Classificacao_Mercadoria)*   

  **ID_Classificacao_Sucessor**   *referência                       Um dos códigos que o sucederam, na mesma
                                  (Cad_Classificacao_Mercadoria)*   nomenclatura.

  **Data_Sucessao**               *data*                            Primeiro dia do sucessor.

  **Tipo**                        *enumeração {desmembramento,      novo_codigo: sucessão 1 para 1, migração
                                  fusao, incorporacao, novo_codigo, proposta automaticamente.
                                  correlacao_edicao_sh}*            correlacao_edicao_sh: vem da tabela de
                                                                    correlação da OMA.

  **ID_Carga**                    *referência                       A carga da tabela oficial que registrou
                                  (Mov_Carga_Tabela_Oficial,        a sucessão. Passa a apontar para
                                  opcional)*                        Mov_Carga_Tabela_Oficial na revisão 43
                                                                    (antes
                                                                    Mov_Classificacao_Mercadoria_Carga).

  **Observacao**                  *texto, opcional*                 Ato ou tabela oficial de origem.
  ------------------------------- --------------------------------- ----------------------------------------

*Mov_Classificacao_Mercadoria_Carga --- SUBSTITUÍDA na revisão 43 (Bloco
2) por Mov_Carga_Tabela_Oficial (abaixo): o mesmo mecanismo de carga
serve a todas as tabelas oficiais (NCM, CEST, natureza da receita,
cBenef, cTribNac, natureza do rendimento, CST, cClassTrib, CFOP, tabela
dinâmica do LALUR e as demais), e não só à classificação de mercadorias.
Retirada da lista de entidades para não aparecer no modelo
entidade-relacional como entidade viva.*

Cargas e manutenção das tabelas oficiais (revisão 43)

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

Nova na revisão 43 (Bloco 2). O catálogo das tabelas oficiais mantidas
por carga, com a forma de atualização de cada uma.

*Vigência: não --- configuração.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tabela_Oficial** | *identificador* | --- |
| **Codigo** | *código (até 40) --- identidade* | Ex.: ncm, cest, natureza_receita_pis_cofins, cbenef_icms, ctribnac, natureza_rendimento_reinf, cst, cclasstrib, cfop, lalur_tabela_dinamica, entes_federativos_responsaveis, reinf_natureza_rendimento, reinf_tabelas_dominio, reinf_cprb_atividade, codigo_receita_darf. Revisão 46 (Bloco 4): entes_federativos_responsaveis (arquivo CSV, carga manual); reinf_natureza_rendimento (Tabela 01 e planilhas do Anexo I de R-4010, R-4020, R-4040 e R-4080, de 15/01/2026); reinf_tabelas_dominio (Tabelas 02, 03, 06, 07, 08 e 10); reinf_cprb_atividade (Tabela 09, cerca de 276 códigos e 1.106 linhas de vigência); codigo_receita_darf (consulta pública SIEF Receitas da Receita, raízes de 4 dígitos com criação e extinção). Revisão 47 (Bloco 5): feriados_bancarios_bcb (calendário de feriados bancários do Banco Central, carga anual), codigo_receita_mit (tabela do Manual do MIT, 240 códigos, mais as extensões de 2025 do Perguntas e Respostas) e codigo_receita_dctfweb (Anexos I e II do Manual da DCTFWeb). Revisão 48: esocial_tabela_18 (motivos de afastamento, Tabela 18 do eSocial, com início e fim de vigência por motivo; os motivos 18 e 20 têm fim em 31/12/2026, segundo o Anexo I). A mesma carga inclui, no domínio natureza_rubrica_esocial (Tabela 03), as naturezas 4052 e 4053 (salário-paternidade) e 9928 e 9929 (informativas do salário- paternidade pago pela Previdência), todas com início em 01/12/2026. |
| **Nome** | *texto* | --- |
| **Orgao_Responsavel** | *texto* | Ex.: Receita Federal, Confaz, Comitê Gestor, Sefaz da UF. |
| **Forma_Atualizacao** | *enumeração {automatica, manual, ambas}* | --- |
| **Periodicidade** | *enumeração {diaria, semanal, mensal, anual, por_ato, trimestral, semestral}* | Com que frequência a busca automática consulta a fonte; na tabela de atualização manual, é o prazo de revalidação da tabela (documento 69, D-N190). Revisão 10: entram trimestral e semestral. |
| **Fonte_Oficial** | *texto, opcional* | Onde a tabela é publicada. |
| **Familia_Fonte** | *texto* | Novo na revisão 3 (documento 43). Família da fonte da tabela: efd_contribuicoes ou efd_icms_ipi. |
| **Ativa** | *booleano* | --- |
| **Codigo_Tabela_Fonte** | *texto* | Novo na revisão 3 (documento 43). Código da tabela na fonte (por exemplo 144 ou tb15236). |
| **Colunas_Esperadas** | *texto* | Novo na revisão 3 (documento 43). Assinatura de colunas que a carga confere; coluna a mais ou a menos rejeita a carga. |
| **Numero_Tabela_Guia** | *texto* | Novo na revisão 3 (documento 43). Número da tabela no Guia Prático (por exemplo 4.3.13 ou 7.1.3 grupo 100) ou "sem número" (ANP, BENEFICIOS_FISCAIS, CFOP_DEVOLUCAO, CFOP_DEVOLUCAO_VENDA, CFOP_RECEITA, CONSUMO_TELECOM, DATA_LIMITE_ENTREGA, IND_DED_DIV, MENSAGENS_USUARIO, PRAZO_DECADENCIA, TIPO_CT). |
| **Versao_Guia** | *texto, opcional* | Novo na revisão 3 (documento 43). Versão da tabela (por exemplo 1.36), que não é a versão do Guia (1.35). |
| **Data_Publicacao_Guia** | *data, opcional* | Novo na revisão 3 (documento 43). Data de publicação da tabela no Portal do SPED. |
| **Data_Proxima_Revalidacao** | *data, opcional* | Novo na revisão 10 (documento 69, D-N190). Calculada ao gravar cada carga (data da carga mais Periodicidade) e editável. Vencida, o sistema avisa o responsável; só avisa, não bloqueia o uso, até a decisão da Q69-13. |
| **ID_Responsavel_Revalidacao** | *referência (Cad_Usuario, opcional)* | Novo na revisão 10 (documento 69, D-N190). Quem recebe o aviso de tabela vencida. |

*Revisão 3 --- campos novos (documento 43): Familia_Fonte, Codigo_Tabela_Fonte, Colunas_Esperadas, Numero_Tabela_Guia, Versao_Guia, Data_Publicacao_Guia.*

*Revisão 10 --- campos novos: Data_Proxima_Revalidacao, ID_Responsavel_Revalidacao; campos alterados: Periodicidade (valores novos: trimestral, semestral).*

Mov_Carga_Tabela_Oficial

Nova na revisão 43 (Bloco 2). Cada carga de uma tabela oficial,
automática ou manual.

*Vigência: não --- registra um evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Carga** | *identificador* | --- |
| **ID_Tabela_Oficial** | *referência (Cad_Tabela_Oficial)* | --- |
| **ID_Nomenclatura** | *referência (Cad_Nomenclatura_Mercadoria, opcional)* | Só nas cargas da classificação de mercadorias. |
| **Origem_Carga** | *enumeração {automatica, arquivo_manual, edicao_manual}* | --- |
| **Data_Hora_Carga** | *data/hora* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Na carga automática, o usuário de serviço do plugin. |
| **Ato_Legal** | *texto, opcional* | O ato do cabeçalho da tabela oficial. |
| **Data_Atualizacao_Oficial** | *data, opcional* | A data da última atualização informada pela fonte. |
| **ID_Documento** | *referência (Cad_Documento, opcional)* | O arquivo baixado, guardado no GED. |
| **Quantidade_Incluidos** | *número* | --- |
| **Quantidade_Alterados** | *número* | --- |
| **Quantidade_Encerrados** | *número* | --- |
| **Status** | *enumeração {processada, com_pendencia, rejeitada}* | com_pendencia: há desmembramento ou divergência de edição do usuário à espera de decisão. |
| **Versao_Publicada** | *texto* | Novo na revisão 3 (documento 43). Versão do cabeçalho do arquivo ("versão=N") ou da tabela do Portal. |
| **Hash_Arquivo** | *código (64)* | Novo na revisão 3 (documento 43). Hash SHA-256 do arquivo carregado. |
| **Codificacao_Origem** | *enumeração {utf8, windows_1252}* | Novo na revisão 3 (documento 43). Codificação detectada na leitura (UTF-8 e, se falhar, Windows-1252). |
| **Linhas_Lidas** | *número* | Novo na revisão 3 (documento 43). Quantidade de linhas lidas do arquivo. |
| **Linhas_Vigentes** | *número* | Novo na revisão 3 (documento 43). Quantidade de linhas vigentes na data da carga. |
| **Linhas_Ausentes** | *número* | Novo na revisão 3 (documento 43). Linhas que existiam e sumiram do arquivo novo; viram pendência, nunca são apagadas. |
| **Origem_Material** | *enumeração {arquivo_sped, documento_portal, planilha_portal}* | Novo na revisão 3 (documento 43). Tipo do material carregado: arquivo do SPED, tabela em .doc do Portal ou planilha .xls do Portal. |

*Revisão 3 --- campos novos (documento 43): Versao_Publicada, Hash_Arquivo, Codificacao_Origem, Linhas_Lidas, Linhas_Vigentes, Linhas_Ausentes, Origem_Material.*

*Revisão 46 (Bloco 4): a NT 04/2026 da Reinf acrescenta a natureza 11009
(R-4010 e R-4020, códigos de receita 047305, 188904 e 189502) e a
natureza 20011 (R-4080, vigente a partir de 01/10/2026), que não estão
na planilha de janeiro; a carga registra o ato legal e as trata como
inclusões. A planilha do Anexo I perdeu os zeros à esquerda de 92
códigos de receita; a carga trata o código como texto de 6 posições.*

Cad_NCM_Ex_Tipi

Nova na revisão 42. As exceções (\"Ex\") da TIPI --- um recorte de um
código NCM, definido pela descrição, com alíquota de IPI própria. Só
existe no Brasil, por isso fica preso a um código analítico da
nomenclatura NCM.

*Vigência: sim --- descrição e alíquota mudam em nova versão.*

  ----------------------- -------------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**                  **Descrição / regra**

  **ID_Ex_Tipi**          *identificador*                  ---

  **ID_Ex_Tipi_Versao**   *identificador da versão*        Chave primária da versão (tabela física
                                                           Cad_NCM_Ex_Tipi_Versao). ID_Ex_Tipi é a
                                                           identidade, única e referenciada pelas
                                                           outras tabelas; cada versão guarda a sua
                                                           janela de vigência --- Fase 0, seção 2.

  **ID_Classificacao**    *referência                      Código analítico da nomenclatura NCM.
                          (Cad_Classificacao_Mercadoria)   
                          --- identidade*                  

  **Numero_Ex**           *código (3) --- identidade*      Como publicado (ex.: 01).

  **Descricao**           *texto*                          O recorte de mercadoria que o Ex
                                                           alcança.

  **Aliquota_Ipi**        *número*                         ---

  **Vigencia_Inicio**     *data*                           Primeiro dia em que esta versão vale.

  **Vigencia_Fim**        *data*                           Último dia em que esta versão vale
                                                           (inclusive). Sempre preenchida:
                                                           31/12/9999 quando o fim é indefinido
                                                           (versão vigente) --- convenção da Fase
                                                           0, seção 2.

  **Motivo_Vigencia**     *texto, opcional*                Por que esta versão foi criada.
  ----------------------- -------------------------------- ----------------------------------------

Cad_NCM_Imposto_Seletivo

Nova na revisão 42 --- o NCM como base do Imposto Seletivo, lembrado por
Alberto. A LC 214/2025 (Anexo XVII) identifica os bens sujeitos ao IS
pelo código NCM/SH, muitas vezes no nível da posição (4 dígitos), que
alcança todos os descendentes. Por isso a regra pode ficar em um código
sintético.

*Vigência: sim --- a alíquota e o alcance mudam por lei, com data.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_NCM_Imposto_Seletivo** | *identificador* | Único por (ID_Classificacao, Ex_Descricao, Vigencia_Inicio). |
| **ID_Classificacao** | *referência (Cad_Classificacao_Mercadoria)* | Código da nomenclatura NCM, de qualquer nível --- vale para ele e para todos os descendentes. |
| **Ex_Descricao** | *texto, opcional* | Quando a lei alcança só parte do código (ex.: só determinados veículos de uma posição). |
| **Tipo_Aliquota** | *enumeração {ad_valorem, especifica, mista}* | Alíquota ad valorem, específica ou mista. Revisão 36 (documento 196, Q196-8; D-N526): para bens (NCM), esta tabela é a única fonte da alíquota e do grupo do Imposto Seletivo (o NCM é a base da segregação dos tributos, e o art. 409, § 1º, alcança os bens classificados nos códigos da NCM/SH); a lista legal do tipo imposto_seletivo guarda só a exceção da ZFM, sem ID_Aliquota para bens; para serviços (NBS, Anexo XVII), a lista legal com ID_Aliquota e Cad_Aliquota. Corrige a D-N295 só para bens. |
| **Aliquota_Ad_Valorem** | *número, opcional* | Percentual sobre a base. |
| **Valor_Especifico** | *número, opcional* | Valor por unidade (ex.: por maço, por litro). |
| **ID_Unidade_Medida_Especifica** | *referência (Cad_Unidade_Medida, opcional)* | A unidade do valor específico. |
| **Fundamento_Legal** | *texto* | Lei ou ato que fixa a alíquota. |
| **ID_Grupo_Produto_Is** | *referência (Cad_Classe_Sistema, domínio = grupo_produto_is)* | Revisão 36 (documento 196, seção 5.4; D-N526: Q196-7 e Q196-11): Qual dos sete grupos do art. 409, § 1º, este NCM (e o `Ex_Descricao`) alcança. É o que liga o NCM à hipótese e à base de `Cad_Is_Hipotese_Base`. Carga provisória: o grupo de cada linha existente. |
| **Modo_Aliquota** | *enumeração {fixa, composta_por_versao}* | Revisão 40 (documento 204, seção 5.3; D-N548: Q204-1 a Q204-10): `fixa`: vale `Aliquota_Ad_Valorem` (aeronaves, embarcações). `composta_por_versao`: o Motor monta a alíquota pelos ajustes da ficha do veículo. |
| **Aliquota_Inicial** | *número, opcional* | Revisão 40 (documento 204, seção 5.3; D-N548: Q204-1 a Q204-10): Alíquota-base do Anexo I (veículos) ou inicial do Anexo V (aeronaves e embarcações). |
| **Fator_Conversao** | *número, opcional* | Revisão 40 (documento 204, seção 5.3; D-N548: Q204-1 a Q204-10): Fator do Anexo V (1,21; 1,04; 1,20). |
| **Fator_Ajuste_Importacao** | *número, opcional* | Revisão 40 (documento 204, seção 5.3; D-N548: Q204-1 a Q204-10): Fator do art. 8º (1,17 para veículos, aeronaves e embarcações), cumulativo. |
| **Tabela_Ajuste** | *enumeração {tabela_87_03, tabela_8704}, opcional* | Revisão 40 (documento 204, seção 5.3; D-N548: Q204-1 a Q204-10): Qual tabela de ajustes vale (só nos veículos). |
| **Aliquota_Minima** | *número, opcional* | Revisão 40 (documento 204, seção 5.3; D-N548: Q204-1 a Q204-10): Piso depois dos ajustes (zero). |
| **Exige_Ficha_Produto** | *booleano* | Revisão 43 (documento 216, seção 6.3; D-N575): Verdadeiro quando a linha só calcula com os dados de `Cad_Is_Produto_Ficha` (teor alcoólico, vintena, preço tabelado). Qualquer NCM que ganhe linha no futuro diz aqui se precisa de ficha; falso = a NCM e o valor da operação bastam. |
| **Teor_Alcoolico_Minimo_Percentual** | *número, opcional* | Revisão 43 (documento 216, seção 6.3; D-N575): Teor alcoólico mínimo (exclusivo) da linha: 14 na bebida do código 2206.00.90 com teor acima de 14% (MP 1.399, Anexo IV). |
| **Teor_Alcoolico_Maximo_Percentual** | *número, opcional* | Revisão 43 (documento 216, seção 6.3; D-N575): Teor alcoólico máximo (exclusivo) da linha: 8 na bebida refrescante do código 2208.90.00 (Anexo IV). |
| **ID_Condicao_Produto_Is** | *referência (Cad_Classe_Sistema, domínio = condicao_produto_is), opcional* | Revisão 43 (documento 216, seção 6.3; D-N575): A condição do produto que esta linha trata (vinho da madeira, aguardente de melaço, cigarro feito à mão). O Ex da Tipi escolhe a linha; a condição e o teor da ficha são conferência. |
| **Aliquota_Maxima_Percentual** | *número, opcional* | Revisão 43 (documento 216, seção 6.3; D-N575): O teto que a lei impõe à linha: 0,25% nos bens minerais extraídos (LC 214, art. 422, § 2º). |
| **Atualiza_Pelo_Ipca** | *booleano* | Revisão 43 (documento 216, seção 6.3; D-N575): Verdadeiro nas linhas com valor específico, que a lei manda atualizar pelo IPCA uma vez por ano (LC 214, art. 436). |
| **ID_Serie_Cotacao_Atualizacao** | *referência (Cad_Serie_Cotacao), opcional* | Revisão 43 (documento 216, seção 6.3; D-N575): A série do IPCA usada na atualização do valor específico. A data-base vem da lei ordinária (C327). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 36 --- campos novos: ID_Grupo_Produto_Is; campos alterados: Tipo_Aliquota.*

*Revisão 40 --- campos novos: Modo_Aliquota, Aliquota_Inicial, Fator_Conversao, Fator_Ajuste_Importacao, Tabela_Ajuste, Aliquota_Minima.*

*Revisão 43 --- campos novos: Exige_Ficha_Produto, Teor_Alcoolico_Minimo_Percentual, Teor_Alcoolico_Maximo_Percentual, ID_Condicao_Produto_Is, Aliquota_Maxima_Percentual, Atualiza_Pelo_Ipca, ID_Serie_Cotacao_Atualizacao.*

Resolução do Imposto Seletivo de um produto: parte do código NCM
analítico do produto e sobe a hierarquia (ID_Classificacao_Pai) até
encontrar uma linha vigente em Cad_NCM_Imposto_Seletivo; vence a mais
específica (o nível mais baixo), o mesmo critério
específico-vence-genérico do Motor de Regras (seção 8).
Cad_Produto_Servico.Sujeito_Imposto_Seletivo deixa de ser digitado:
vazio = herda do NCM; preenchido = sobreposição consciente no produto.

Cad_CFOP

Cadastro de CFOP (Código Fiscal de Operações e Prestações), padronizado
pela tabela oficial --- identifica a natureza da operação (compra para
revenda, para uso/consumo, industrialização, etc.). Usado tanto para o
código que vem na nota do fornecedor quanto para o código efetivamente
usado na entrada da empresa (ver Mov_Nota_Fiscal_Entrada_Item, módulo de
Compras) --- os dois podem ser diferentes, já que existe uma
correspondência entre o CFOP de saída do remetente e o CFOP de entrada
do destinatário, que também depende de contexto (revenda, consumo,
ativo).

*Vigência: sim --- nome ou descrição mudam em nova versão; código novo é
sempre registro novo, ligado por sucessão (seção 2.3).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_CFOP** | *identificador* | --- |
| **ID_CFOP_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_CFOP_Versao). ID_CFOP é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo_CFOP** | *código (4) --- identidade* | --- |
| **Titulo** | *texto* | Adicionado na revisão 40, pedido por Alberto: a denominação curta do código (ex.: \"Venda de produção do estabelecimento\"), distinta da Descrição completa abaixo --- mesma separação que a própria tabela oficial de CFOP passou a publicar (Nota Técnica 2023.002, versão 2.10). Revisão 29 (documento 162, Q162-2): o IT 2023.002 v2.10 diz que Titulo e Descricao reproduzem literalmente o Anexo II do Convênio SINIEF s/nº de 15/12/1970, sem ajuste de redação; só um Ajuste SINIEF muda o texto, e em divergência prevalece o Convênio. |
| **Descricao** | *texto* | A nota explicativa completa do código, conforme a tabela oficial. Revisão 29 (documento 162, Q162-2): reprodução literal do Anexo II do Convênio SINIEF s/nº de 15/12/1970 (IT 2023.002 v2.10); carga como publicada. |
| **Indicador_NFe** | *booleano* | Adicionado na revisão 40: verdadeiro quando este CFOP é permitido em NF-e/NFC-e, conforme a tabela oficial. |
| **Indicador_Comunicacao** | *booleano* | Adicionado na revisão 40: verdadeiro quando este CFOP é específico de operação de serviço de comunicação. |
| **Indicador_Nfcom** | *booleano* | Novo na revisão 3 (documento 41). Verdadeiro quando o CFOP está entre os 18 aceitos na NFCom (G84, rejeição 433; Visão Geral do MOC, item 7.6/7.7), entre eles 1.205, 5.301 a 5.307, 5.933, 6.301 a 6.307 e 7.301. A lista é carga com vigência. |
| **Indicador_Transporte** | *booleano* | Adicionado na revisão 40: verdadeiro quando este CFOP é específico de operação de serviço de transporte. |
| **Indicador_Cte** | *booleano* | Novo na revisão 3 (documento 42). Verdadeiro quando o CFOP é aceito no CT-e (lista do capítulo 12 do MOC do CT-e, carga com vigência; conferir com a NT de CFOP de 2026, Q-11). |
| **Indicador_Devolucao** | *booleano* | Adicionado na revisão 40, pedido por Alberto: verdadeiro quando este CFOP representa uma operação de devolução --- permite ao Motor de Regras e aos módulos de Compras/CRM & Vendas perguntar diretamente ao cadastro (\"este CFOP é devolução?\"), em vez de manter uma lista solta de códigos na regra de negócio. |
| **Indicador_Retorno** | *booleano* | Adicionado na revisão 40: verdadeiro quando este CFOP representa uma operação de retorno (ex.: retorno de remessa para conserto, retorno de exposição). |
| **Indicador_Anulacao** | *booleano* | Adicionado na revisão 40: verdadeiro quando este CFOP anula o valor de uma operação anterior. |
| **Indicador_Remessa** | *booleano* | Adicionado na revisão 40: verdadeiro quando este CFOP representa uma remessa sem transferência de propriedade (ex.: remessa para conserto, para demonstração, para industrialização). |
| **Tipo_Combustivel** | *código (1)* | indComb da tabela de CFOP (IT 2023.002 v2.10; D-N588: Q221-6): 0 não é de combustível; 1 e 2 são permitidos em operação com combustível ou lubrificante. O IT define o campo como sim ou não, mas a tabela usa 0, 1 e 2 (556, 16 e 47 CFOP) e não explica a diferença: o 1 reúne armazenagem, retorno e venda a consumidor final e compras do exterior; o 2, compra, transferência e venda dentro do país. Guardado como publicado até a resposta da C359. Provisório. |
| **Indicador_Exclusivo_Ibs_Cbs** | *booleano* | Adicionado na revisão 40: verdadeiro quando o CFOP é permitido na NF-e modelo 55 emitida por contribuinte exclusivo do IBS/CBS (IT 2023.002 v2.00 e NT 2026.007; indExcIBSCBS). Revisão 29 (documento 162, Q162-2): corrige a descrição anterior ("CFOP de uso exclusivo"); um CFOP de uso geral também pode ter o indicador marcado. Revisão 50 (documento 234; D-N604: Q231-2 (a)): a regra I08-191 (rejeição 159, só na SVRS) consulta este indicador quando a nota sai sem emit/IE; **não consulta** na devolução (finNFe = 4) nem na nota de crédito de retorno por recusa total ou por não localização do destinatário (tpNFCredito = 03). A linha `NFE-EXCLUSIVO-IBSCBS-CFOP-PERMITIDOS` da Carga50 traz as duas exceções. |
| **Indicador_Sem_Movimentacao_Fisica** | *booleano* | Novo na revisão 3 (documento 44). CFOP de operação sem movimentação física de mercadoria (C170.IND_MOV = 1). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 41): Indicador_Nfcom; campos novos (documento 42): Indicador_Cte; campos novos (documento 44): Indicador_Sem_Movimentacao_Fisica.*

*Revisão 29 --- campos alterados: Indicador_Exclusivo_Ibs_Cbs, Titulo, Descricao.*

*Revisão 45 --- campos renomeados: Indicador_Combustivel para Tipo_Combustivel.*

*Revisão 50 --- campos alterados: Indicador_Exclusivo_Ibs_Cbs.*

Cad_CFOP_Sucessao

Liga um CFOP encerrado ao(s) que o sucederam --- registro novo sempre
que o código muda (seção 2.3). Usada para atualizar as regras e
sugestões do Motor de Regras.

*Vigência: não --- registra um evento.*

  ---------------------- ------------------ ----------------------------------------
  **Campo**              **Tipo lógico**    **Descrição / regra**

  **ID_CFOP_Sucessao**   *identificador*    ---

  **ID_CFOP_Origem**     *referência        O CFOP encerrado.
                         (Cad_CFOP)*        

  **ID_CFOP_Sucessor**   *referência        Um dos CFOPs que o sucederam.
                         (Cad_CFOP)*        

  **Data_Sucessao**      *data*             Primeiro dia do sucessor.

  **Tipo**               *enumeração        novo_codigo: o mesmo item passou a ter
                         {desmembramento,   outro código na tabela oficial ---
                         fusao,             sucessão 1 para 1, migração proposta
                         incorporacao,      automaticamente.
                         novo_codigo}*      

  **Observacao**         *texto, opcional*  Ato ou tabela oficial de origem.
  ---------------------- ------------------ ----------------------------------------

Cad_Moeda

Cadastro de moedas --- padronizado por código ISO 4217 (ex.: BRL, USD,
EUR) --- base para a moeda funcional de cada empresa e para o valor de
origem de cada lançamento contábil.

*Vigência: sim --- nome ou descrição mudam em nova versão; código novo é
sempre registro novo, ligado por sucessão (seção 2.3).*

  ------------------------- ----------------- ----------------------------------------
  **Campo**                 **Tipo lógico**   **Descrição / regra**

  **ID_Moeda**              *identificador*   ---

  **ID_Moeda_Versao**       *identificador da Chave primária da versão (tabela física
                            versão*           Cad_Moeda_Versao). ID_Moeda é a
                                              identidade, única e referenciada pelas
                                              outras tabelas; cada versão guarda a sua
                                              janela de vigência --- Fase 0, seção 2.

  **Codigo_ISO**            *código (3) ---   Ex.: BRL, USD, EUR.
                            identidade*       

  **Nome**                  *texto*           ---

  **Casas_Decimais**        *número*          Adicionado na revisão 40: a quantidade
                                              de casas decimais da moeda conforme o
                                              padrão ISO 4217 --- a maioria usa 2, mas
                                              JPY usa 0 e algumas usam 3 (ex.: BHD,
                                              KWD). Gap identificado ao pesquisar a
                                              estrutura oficial: necessário para
                                              arredondar corretamente um lançamento
                                              multi-moeda (seção 10), e até esta
                                              revisão o dicionário não guardava essa
                                              informação em lugar nenhum.

  **Codigo_Numerico_ISO**   *código (3),      Adicionado na revisão 40: o código
                            opcional*         numérico ISO 4217 (ex.: 986 para BRL,
                                              840 para USD), exigido por alguns
                                              formatos de integração bancária/SWIFT.

  **Vigencia_Inicio**       *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*            Último dia em que esta versão vale
                                              (inclusive). Sempre preenchida:
                                              31/12/9999 quando o fim é indefinido
                                              (versão vigente) --- convenção da Fase
                                              0, seção 2.

  **Motivo_Vigencia**       *texto, opcional* Por que esta versão foi criada.
  ------------------------- ----------------- ----------------------------------------

Cad_Moeda_Sucessao

Liga um moeda encerrado ao(s) que o sucederam --- registro novo sempre
que o código muda (seção 2.3). Cobre a troca de moeda, como nas reformas
monetárias.

*Vigência: não --- registra um evento.*

  ----------------------- ------------------ ----------------------------------------
  **Campo**               **Tipo lógico**    **Descrição / regra**

  **ID_Moeda_Sucessao**   *identificador*    ---

  **ID_Moeda_Origem**     *referência        O moeda encerrado.
                          (Cad_Moeda)*       

  **ID_Moeda_Sucessor**   *referência        Um dos moedas que o sucederam.
                          (Cad_Moeda)*       

  **Data_Sucessao**       *data*             Primeiro dia do sucessor.

  **Tipo**                *enumeração        novo_codigo: o mesmo item passou a ter
                          {desmembramento,   outro código na tabela oficial ---
                          fusao,             sucessão 1 para 1, migração proposta
                          incorporacao,      automaticamente.
                          novo_codigo}*      

  **Observacao**          *texto, opcional*  Ato ou tabela oficial de origem.
  ----------------------- ------------------ ----------------------------------------

Cad_NBS

Nomenclatura Brasileira de Serviços --- com a reforma tributária (Lei
Complementar 214/2025), passa a ser a base única de classificação de
serviço na NFS-e nacional a partir de 2026, com tabela de correlação
para o antigo código de serviço municipal (LC 116/2003). Usado pelo
cadastro de Serviço e pelo motor de regras fiscal.

*Vigência: sim --- nome ou descrição mudam em nova versão; código novo é
sempre registro novo, ligado por sucessão (seção 2.3).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_NBS** | *identificador* | --- |
| **ID_NBS_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_NBS_Versao). ID_NBS é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo_NBS** | *código (até 9) --- identidade* | Alterado na revisão 45 (documento 222; D-N588: Q220-1): o código do nó, de 3 a 9 posições, sem pontos (capítulo 1.01 vira 101). Os 920 códigos de 9 posições seguem como estavam; entram os níveis acima deles. |
| **ID_NBS_Pai** | *referência (Cad_NBS), opcional* | Revisão 45 (documento 222; D-N588): O nível imediatamente acima. Vazio só no capítulo (a seção da NBS se deriva do capítulo e não entra). |
| **Nivel** | *enumeração {capitulo, posicao, subposicao_1, subposicao_2, item, subitem}* | Revisão 45 (documento 222; D-N588): Tem de bater com o tamanho do código sem pontos: 3 (capítulo), 5 (posição), 6 (subposição de 1 nível), 7 (subposição de 2 níveis), 8 (item) e 9 posições (subitem). |
| **Analitico** | *booleano* | Revisão 45 (documento 222; D-N588): Verdadeiro só no subitem de 9 posições. Só o código analítico pode ser vinculado ao produto e ao item da nota (leitura minha, igual à da NCM; a Q220-1 pediu "como na NCM"). |
| **Descricao** | *texto* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 45 --- campos novos: ID_NBS_Pai, Nivel, Analitico; campos alterados: Codigo_NBS.*

Cad_NBS_Sucessao

Liga um NBS encerrado ao(s) que o sucederam --- registro novo sempre que
o código muda (seção 2.3). Usada na migração assistida dos serviços.

*Vigência: não --- registra um evento.*

  --------------------- ------------------ ----------------------------------------
  **Campo**             **Tipo lógico**    **Descrição / regra**

  **ID_NBS_Sucessao**   *identificador*    ---

  **ID_NBS_Origem**     *referência        O NBS encerrado.
                        (Cad_NBS)*         

  **ID_NBS_Sucessor**   *referência        Um dos NBSs que o sucederam.
                        (Cad_NBS)*         

  **Data_Sucessao**     *data*             Primeiro dia do sucessor.

  **Tipo**              *enumeração        novo_codigo: o mesmo item passou a ter
                        {desmembramento,   outro código na tabela oficial ---
                        fusao,             sucessão 1 para 1, migração proposta
                        incorporacao,      automaticamente.
                        novo_codigo}*      

  **Observacao**        *texto, opcional*  Ato ou tabela oficial de origem.
  --------------------- ------------------ ----------------------------------------

Cad_Natureza_Juridica

Adicionado nesta revisão (34), pedido por Alberto: cadastro de natureza
jurídica, padronizado pela tabela oficial CONCLA/IBGE (ex.: 213-5
Empresário Individual, 206-2 Sociedade Limitada) --- usado por
Cad_Empresa e, quando aplicável, por Cad_Participante pessoa jurídica.

*Vigência: sim --- nome ou descrição mudam em nova versão; código novo é
sempre registro novo, ligado por sucessão (seção 2.3).*

  --------------------------------- ----------------- ----------------------------------------
  **Campo**                         **Tipo lógico**   **Descrição / regra**

  **ID_Natureza_Juridica**          *identificador*   ---

  **ID_Natureza_Juridica_Versao**   *identificador da Chave primária da versão (tabela física
                                    versão*           Cad_Natureza_Juridica_Versao).
                                                      ID_Natureza_Juridica é a identidade,
                                                      única e referenciada pelas outras
                                                      tabelas; cada versão guarda a sua janela
                                                      de vigência --- Fase 0, seção 2.

  **Codigo**                        *código (4) ---   Código oficial da tabela CONCLA/IBGE
                                    identidade*       (ex.: 213-5, 206-2). Guardado sem o
                                                      hífen do dígito verificador (\"206-2\" →
                                                      \"2062\"), revisão 42.

  **Descricao**                     *texto*           ---

  **Grupo**                         *texto*           Agrupamento da tabela CONCLA (ex.:
                                                      Administração Pública, Entidades
                                                      Empresariais, Entidades sem Fins
                                                      Lucrativos, Pessoas Físicas).

  **Vigencia_Inicio**               *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*            Último dia em que esta versão vale
                                                      (inclusive). Sempre preenchida:
                                                      31/12/9999 quando o fim é indefinido
                                                      (versão vigente) --- convenção da Fase
                                                      0, seção 2.

  **Motivo_Vigencia**               *texto, opcional* Por que esta versão foi criada.
  --------------------------------- ----------------- ----------------------------------------

Cad_Natureza_Juridica_Sucessao

Liga um código de natureza jurídica encerrado ao(s) que o sucederam ---
registro novo sempre que o código muda (seção 2.3).

*Vigência: não --- registra um evento.*

  ----------------------------------- -------------------------- ----------------------------------------
  **Campo**                           **Tipo lógico**            **Descrição / regra**

  **ID_Natureza_Juridica_Sucessao**   *identificador*            ---

  **ID_Natureza_Juridica_Origem**     *referência                O código de natureza jurídica encerrado.
                                      (Cad_Natureza_Juridica)*   

  **ID_Natureza_Juridica_Sucessor**   *referência                Um dos código de natureza jurídicas que
                                      (Cad_Natureza_Juridica)*   o sucederam.

  **Data_Sucessao**                   *data*                     Primeiro dia do sucessor.

  **Tipo**                            *enumeração                novo_codigo: o mesmo item passou a ter
                                      {desmembramento, fusao,    outro código na tabela oficial ---
                                      incorporacao,              sucessão 1 para 1, migração proposta
                                      novo_codigo}*              automaticamente.

  **Observacao**                      *texto, opcional*          Ato ou tabela oficial de origem.
  ----------------------------------- -------------------------- ----------------------------------------

*Cad_ClassTrib --- APOSENTADA nesta revisão (23). Esta entidade era um
primeiro esboço do cClassTrib do IBS/CBS, feito antes de a Fase 2
Contabilidade & Fiscal existir como documento próprio. Quando esse
módulo foi especificado, ficou claro que a estrutura oficial é mais rica
do que um único código+descrição+fundamento legal: cada tributo (não só
IBS/CBS) tem sua própria tabela de CST, e o IBS/CBS especificamente tem
uma segunda camada granular (cClassTrib, \~142 classificações, com
percentual de redução separado por IBS e por CBS) --- ver Cad_Cst e
Cad_Cclasstrib, Fase 2 Contabilidade & Fiscal, seção 6. As referências
que apontavam para cá foram redirecionadas para lá, logo abaixo.*

4\. Cadastro único --- Participante

Um único cadastro para cliente, fornecedor, colaborador, transportadora,
licenciante e qualquer outro papel --- a distinção é feita por classe,
nunca por tabela separada. Uma mesma pessoa ou empresa pode acumular
mais de uma classe simultaneamente.

Cad_Participante

Registro central de qualquer pessoa física ou jurídica que se relaciona
com a empresa, em qualquer papel.

*Vigência: sim --- razão social, documento e dados cadastrais podem ser
corrigidos ou atualizados ao longo do tempo mantendo o mesmo
ID_Participante.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Participante** | *identificador* | Chave de negócio estável --- nunca muda, mesmo quando dados cadastrais mudam. |
| **ID_Participante_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Participante_Versao). ID_Participante é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Tipo_Pessoa** | *enumeração {PF, PJ}* | Determina quais campos e validações se aplicam adiante. |
| **Nome_Razao_Social** | *texto* | Nome civil ou razão social. |
| **Nome_Fantasia** | *texto, opcional* | Adicionado na revisão 41 --- já vem do cartão CNPJ no auto-cadastro. |
| **Documento_Principal** | *código (14) --- CNPJ alfanumérico quando PJ* | CPF ou CNPJ, conforme Tipo_Pessoa; para participante internacional, o equivalente do país de origem. Revisão 41: quando PJ, segue o tipo lógico CNPJ (seção 2.5) --- letras e números nas 12 primeiras posições, 2 dígitos verificadores numéricos, sem máscara, com o novo cálculo do dígito verificador. |
| **ID_Pais_Origem** | *referência (Cad_Pais)* | Necessário para mercado nacional e internacional, inclusive tratamento fiscal diferenciado. |
| **Condicao_Residencia** | *enumeração {residente, nao_residente}, opcional* | Revisão 21 (D-N345): Resposta à Q100-3: a condição **está no cadastro**. Quando vazio, o ERP **presume** não residente se o endereço principal é de outro país e o participante não tem documento brasileiro, e lista os presumidos para o contador confirmar. Não residente exige ID_Pais_Origem preenchido e diferente do Brasil; sem isso a classificação não se conclui (regra 3). O participante tem vigência, então o país vale pela data da operação. |
| **ID_Grupo_Economico** | *referência (Cad_Grupo_Economico, opcional)* | Se o participante faz parte de um Grupo Econômico, e qual --- usado para consolidar exposição de crédito entre participantes do mesmo grupo. |
| **Limite_Credito** | *número, opcional* | Adicionado nesta revisão (16), pedido pela especificação do módulo Fase 2 Contas a Pagar/Receber: o teto de exposição a receber deste participante, quando cliente --- usado quando ele NÃO pertence a um Grupo Econômico, ou quando pertence a um grupo cujo próprio Limite_Credito (Cad_Grupo_Economico, abaixo) está vazio. A exposição em si (saldo a receber em aberto + novo pedido) nunca é armazenada aqui --- é sempre derivada, no módulo de Contas a Pagar/Receber, a partir de Mov_Titulo. |
| **ID_Participante_Vendedor_Principal** | *referência (Cad_Participante, opcional)* | Adicionado nesta revisão (15), pedido pela especificação do módulo Fase 1 CRM & Vendas: aplicável quando este participante é cliente --- o vendedor de conta responsável por ele. Quando preenchido, uma nova cotação deste cliente já nasce atribuída a ele, em vez de cair na fila de cotações sem vendedor. Campo simples, sem vigência própria --- Alberto foi explícito que não há uma máquina de estados de titular/disponibilidade aqui (ver Vendedor_Suplente, abaixo). |
| **ID_Participante_Vendedor_Suplente** | *referência (Cad_Participante, opcional)* | Adicionado nesta revisão (15): o vendedor substituto deste cliente, para cobertura em caso de falta/férias do principal. Não depende de nenhum evento formal de indisponibilidade registrado no sistema --- Alberto foi explícito: \"o suplente pode entrar a qualquer momento, uma demora do principal o suplente já pode atuar\". Na prática, principal e suplente têm visibilidade/permissão simultânea sobre o cliente, sem estado de titularidade exclusiva. |
| **Origem_Cadastro** | *enumeração {manual, auto_receita, auto_jucesp, auto_jucerj, \...}* | Registra se o dado veio de busca automática em órgão oficial ou digitação manual. |
| **CNPJ_Raiz** | *código (8), opcional, calculado* | Adicionado nesta revisão (17), pedido pela especificação do módulo Fase 2 Contas a Pagar/Receber: os 8 primeiros caracteres de Documento_Principal (\"caracteres\", e não \"dígitos\", desde a revisão 41 --- CNPJ alfanumérico) quando Tipo_Pessoa=PJ --- preenchido/recalculado automaticamente pelo sistema, nunca digitado nem exibido ao usuário; vazio para PF. Denormalizado especificamente para facilitar consulta/junção (mesmo padrão já usado em Mov_Lancamento.ID_Filial) --- identifica participantes que são matriz/filiais da mesma empresa, usado para consolidar crédito não-financeiro e limite de crédito entre CNPJs de uma mesma raiz quando não há Grupo Econômico cadastrado (Fase 2). |
| **Indicador_Matriz** | *booleano, opcional* | Novo na revisão 5 (documento 50, D-N117). Só para pessoa jurídica: indica o estabelecimento principal (matriz) da raiz do CNPJ. Nasce marcado quando a ordem do CNPJ é 0001; o usuário (ou a consulta cadastral, quando houver) corrige se a matriz mudou, porque a Receita diz que o 0001 só indica a matriz na geração e que uma filial pode virar matriz. Propagar_Limite_Credito e qualquer regra de matriz usam este indicador, e não o sufixo 0001. Não se infere UF, natureza jurídica nem matriz das letras ou do sufixo. |
| **Propagar_Limite_Credito** | *booleano, opcional* | Adicionado na revisão 24, pedido pela consolidação do módulo Fase 2 Contas a Pagar/Receber: preenchido só na matriz (o participante com Indicador_Matriz verdadeiro; revisão 5, D-N117: antes era o que tinha a ordem "0001" no Documento_Principal), decide se o Limite_Credito dela é propagado ou somado às filiais de mesmo CNPJ_Raiz sem Grupo Econômico cadastrado. Antes da revisão 24 a propagação por CNPJ_Raiz era assumida automática; Alberto esclareceu que não é, e que o campo explícito decide. |
| **Regime_Tributario** | *enumeração {lucro_real, lucro_presumido, simples_nacional, mei}, opcional* | Adicionado na revisão 23, pedido pela consolidação da Fase 2 Contabilidade & Fiscal (seção 7): aplicável quando este participante é a própria Mlegate ou um cliente/fornecedor cujo regime precisa ser conhecido para decidir a apuração de tributos. Confirmado por Alberto que Simples Nacional é necessidade real, não hipótese. Valor mei acrescentado nesta revisão (34), fechando uma lacuna já referenciada em prosa na Fase 2 Contabilidade & Fiscal (Split Payment e DeRE mencionam MEI, mas não havia como marcar estruturalmente um participante como MEI). Revisão 43 (Bloco 2): o regime continua sendo guardado só aqui, com vigência, e vale para a matriz e as filiais; o CRT da NF-e (1, 2, 3 ou 4) deixa de ser um dado e é derivado do regime mais o excesso de sublimite (Cad_Filial_Perfil_Fiscal, Contabilidade & Fiscal). |
| **Regra_Fornecimento_Gratuito_Cbs** | *enumeração {tributar, anular_creditos, equiparado_art5}, opcional* | Revisão 19 (D-N286 e D-N290): Tratamento do que se fornece ao participante sem contraprestação, para qualquer tipo de operação (D-N286 e D-N290). tributar (valor de mercado) e anular_creditos valem só onde a lei dá a opção (art. 6º, § 2º); equiparado_art5 (sócio, administrador, empregado ou parente do art. 5º, I) tributa pelo valor de mercado, sem opção (art. 6º, § 3º) e sem perguntar. Vazio: não há regra, e o ERP pergunta. Classificar exige a ação aprovar, com o fundamento em Motivo_Vigencia. Sem consulta ao quadro societário nem à Folha. Revisão 30 (documento 156, seção 3.4; D-N463): equiparado_art5 cobre as alíneas a e b do inciso I do art. 5º (a LC 227 inclui cônjuges, companheiros e parentes até o 3º grau); a categoria do beneficiário fica no Fundamento em texto (D-N290, mantida: a leitura do documento 138 de que ela conflita com a LC 227 foi substituída); a exceção do § 8º é decidida no item (Mov_Nota_Fiscal_Saida_Item_Equiparada) e a tributação é pelo valor de mercado (§ 9º), sem opção e sem perguntar. |
| **Tipo_Alteracao** | *enumeração {cadastro_inicial, alteracao, sucessao_pais, correcao_cadastral}* | Adicionado na revisão 41: por que esta versão nasceu. sucessao_pais: ID_Pais_Origem trocado porque o país de origem deixou de existir (seção 2.3). correcao_cadastral corrige um erro sem parecer uma mudança real. |
| **ID_Pais_Sucessao** | *referência (Cad_Pais_Sucessao, opcional)* | Adicionado na revisão 41: preenchido só quando Tipo_Alteracao = sucessao_pais. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 5 --- campos novos: Indicador_Matriz; campos alterados: Propagar_Limite_Credito.*

*Revisão 19 --- campos novos: Regra_Fornecimento_Gratuito_Cbs.*

*Revisão 21 --- campos novos: Condicao_Residencia.*

*Revisão 30 --- campos alterados: Regra_Fornecimento_Gratuito_Cbs.*

Cad_Participante_Endereco

Endereço do participante, com vigência própria --- agora também o
endereço da matriz e das filiais, que passam a ser participantes
(revisão 41). Padronizado na revisão 41: CEP, número, complemento e
bairro em campos próprios, estado derivado do município, campos de texto
para endereço no exterior e o motivo de cada versão --- que distingue a
mudança real de endereço da troca de país por extinção (seção 2.3).

*Vigência: sim --- é o próprio exemplo canônico de vigência: uma mudança
de endereço é uma nova versão, e a versão antiga continua valendo para
os documentos da sua época. Uma versão só pode apontar para um país
vigente durante toda a sua janela.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Endereco** | *identificador* | Chave própria do registro de endereço. |
| **ID_Endereco_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Participante_Endereco_Versao). ID_Endereco é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Participante** | *referência (Cad_Participante) --- identidade* | Dono do endereço. |
| **Tipo_Endereco** | *enumeração {fiscal, cobranca, entrega, residencial, outro} --- identidade* | Um mesmo participante pode ter um endereço por tipo, vigente simultaneamente. \"cobrança\" passa a \"cobranca\" (revisão 41). Revisão 45: \"residencial\" acrescentado --- o endereço do trabalhador exigido pelo S-2200. |
| **Cep** | *código (8)* | Adicionado na revisão 41: obrigatório para endereço no Brasil --- NF-e, CT-e, NFS-e, eSocial e boleto registrado. Só dígitos, sem máscara. |
| **ID_Tipo_Logradouro** | *referência (Cad_Classe_Sistema, domínio = tipo_logradouro, opcional)* | Rua, avenida, rodovia etc. --- Tabela 20 do eSocial. |
| **Logradouro** | *texto* | Só o nome do logradouro --- número, complemento e bairro têm campo próprio. |
| **Numero** | *texto* | Texto, porque aceita \"S/N\" e numeração com letra. |
| **Complemento** | *texto, opcional* | --- |
| **Bairro** | *texto, opcional* | Obrigatório para endereço no Brasil. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional)* | Obrigatório para endereço no Brasil. O estado sai do município --- não há mais ID_Estado no endereço (revisão 41). |
| **ID_Pais** | *referência (Cad_Pais)* | --- |
| **Cidade_Exterior** | *texto, opcional* | Só para endereço fora do Brasil --- segue a regra da NF-e (município 9999999, \"EXTERIOR\", UF \"EX\"), sem cadastrar municípios estrangeiros. |
| **Regiao_Exterior** | *texto, opcional* | Estado, província ou região no exterior. |
| **Codigo_Postal_Exterior** | *código (até 12), opcional* | Código postal no exterior. |
| **Tipo_Alteracao** | *enumeração {cadastro_inicial, mudanca_endereco, sucessao_pais, correcao_cadastral}* | Adicionado na revisão 41: mudanca_endereco --- o participante mudou de endereço (inclusive de país, de verdade); sucessao_pais --- mesmo lugar físico, novo país porque o anterior deixou de existir; correcao_cadastral --- erro corrigido, sem mudança real. |
| **ID_Pais_Sucessao** | *referência (Cad_Pais_Sucessao, opcional)* | Adicionado na revisão 41: preenchido só quando Tipo_Alteracao = sucessao_pais. |
| **Eh_Domicilio_Principal** | *booleano, opcional* | Revisão 31 (documento 157, seção 8.2, Q157-13; D-N466 e D-N469): A pessoa física com mais de uma habitação escolhe o domicílio principal (Decreto, art. 107, II); a pessoa jurídica usa o endereço fiscal de cada estabelecimento (derivável). Sem valor padrão escondido. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 31 --- campos novos: Eh_Domicilio_Principal.*

Local da operação --- onde o serviço é prestado ou o material é entregue
(revisão 43)

Alberto pediu que o sistema pergunte, no pedido, onde o serviço vai ser
prestado ou o material entregue. O exemplo dele: uma empresa de Sorocaba
contrata uma empresa de Suzano para fazer uma obra em Andradas. A nota
tem de indicar o comprador (Sorocaba) e o local da prestação (Andradas).
Por isso, no pedido, a primeira pergunta é se o local é o do
contratante; se não for, o usuário informa o local de destino.

Por que isso pesa: na LC 214/2025 (art. 11; incisos I, II, III, V e X,
este com a redação da LC 227/2026, conforme o site do Planalto) o IBS e
a CBS seguem o local da operação, e esse local muda conforme o caso.
Para bem móvel material, é o local da entrega ao destinatário. Para
serviço em geral, é o domicílio do adquirente. Para bem imóvel, direito
relacionado a imóvel e serviço prestado fisicamente sobre imóvel, o que
inclui a obra de construção civil, é o local onde o imóvel está situado
(inciso II). Para serviço prestado fisicamente sobre a pessoa, é o local
da prestação (inciso III); o mesmo vale para serviço sobre bem móvel
material e para serviços portuários (inciso V). Um resumo de terceiros
diz que, se o imóvel estiver em mais de um município, vale onde fica a
maior parte da área, e isso não foi confirmado no texto da lei. Quais
dados do local o documento fiscal deve trazer não está na lei
complementar: fica para a regulamentação e para os leiautes da NF-e e da
NFS-e. Na NFS-e nacional o município de incidência do ISS (cLocIncid) é
devolvido pelo ambiente nacional, a partir do cTribNac e do local da
prestação (cLocPrestacao). Como o ISS e o IBS convivem na transição e
têm regras de local diferentes, o item da nota guarda os dois
municípios.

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
    a sugerir a habilitação REIDI/REPES, mas isso continua como evolução
    futura, como Alberto decidiu.

Cad_Local_Operacao

Nova na revisão 43 (Bloco 2). Um local de prestação de serviço ou de
entrega de material que não é o endereço do contratante --- a obra, o
canteiro, o depósito. Usa os mesmos campos e as mesmas regras de
validação do endereço de Cad_Participante_Endereco (CEP, município do
IBGE, endereço no exterior em texto).

*Vigência: não --- um local é um fato: se o endereço muda, cria-se outro
local. Depois de usado num documento autorizado, o registro não é
alterado.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Local_Operacao** | *identificador* | --- |
| **Descricao** | *texto* | Nome que o usuário reconhece, ex.: \"Obra Andradas --- Rodovia X\". |
| **Tipo_Local** | *enumeração {obra, entrega, prestacao_servico, outro, imovel}* | Alterado na revisão 3 (documento 34). Tipo do local. Novo: imovel (gUnidImob e imóvel da DPS). |
| **ID_Participante** | *referência (Cad_Participante, opcional)* | O cliente ou fornecedor a quem o local está associado, só para o usuário reencontrá-lo. |
| **ID_Obra** | *referência (Cad_Obra, opcional)* | Quando o local é uma obra de construção civil. |
| **Codigo_Obra** | *código (até 30), opcional* | Alterado na revisão 3 (documento 37). Número de obra para a NFS-e quando o local de obra não tem cadastro em Cad_Cno_Obra; com ID_Cno_Obra preenchido, o número é o do CNO. Obrigatório quando Tipo_Local = obra: ID_Cno_Obra ou este campo (regra de Alberto). |
| **Matricula_Obra_Municipal** | *código (até 12), opcional* | Novo na revisão 3 (documento 35). Número de inscrição da obra no cadastro de obras da Prefeitura (MatriculaObra); não informar se o serviço é tributado fora de SP (erro 378). |
| **Codigo_Cib** | *código (até 30), opcional* | Obrigatório quando Tipo_Local = obra (regra de Alberto). Cadastro Imobiliário Brasileiro; tamanho definitivo: 30 caracteres (decisão de Alberto na revisão 44). |
| **Cep** | *código (8)* | Obrigatório para local no Brasil. |
| **ID_Tipo_Logradouro** | *referência (Cad_Classe_Sistema, domínio = tipo_logradouro, opcional)* | --- |
| **Logradouro** | *texto* | --- |
| **Numero** | *texto* | Aceita \"S/N\". |
| **Complemento** | *texto, opcional* | --- |
| **Bairro** | *texto, opcional* | Obrigatório para local no Brasil. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional)* | Obrigatório para local no Brasil. O estado sai do município. |
| **ID_Pais** | *referência (Cad_Pais)* | --- |
| **Cidade_Exterior** | *texto, opcional* | Só fora do Brasil. |
| **Regiao_Exterior** | *texto, opcional* | --- |
| **Codigo_Postal_Exterior** | *código (até 12), opcional* | --- |
| **Inscricao_Imobiliaria_Fiscal** | *código (até 30), opcional* | Novo na revisão 3 (documento 34). serv/obra/inscImobFisc: inscrição imobiliária fiscal fornecida pela Prefeitura. |
| **Codigo_Cei** | *código (até 12), opcional* | Novo na revisão 3 (documento 35). CEI do INSS da obra (legado, substituído pelo CNO); ainda aceito no RPS de São Paulo (erros 296, 1229 e 1234). |
| **ID_Cno_Obra** | *referência (Cad_Cno_Obra, opcional)* | Novo na revisão 3 (documento 37). Obra do CNO quando Tipo_Local = obra; no lugar do código solto. |

*Revisão 3 --- campos novos (documento 35): Matricula_Obra_Municipal, Codigo_Cei; campos novos (documento 34): Inscricao_Imobiliaria_Fiscal; campos novos (documento 37): ID_Cno_Obra; campos alterados (documento 34): Tipo_Local; campos alterados (documento 37): Codigo_Obra.*

Cad_Participante_Inscricao

Nova na revisão 41. Todas as inscrições do participante numa tabela
tipada --- substitui Cad_Empresa_Inscricao e Cad_Filial_Inscricao
(aposentadas, seção 6), já que a matriz e as filiais passam a ser
participantes, e recebe as inscrições fiscais de clientes e
fornecedores.

*Vigência: sim --- a inscrição muda com a mudança de endereço ou de
situação cadastral, sem trocar o participante.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inscricao** | *identificador* | --- |
| **ID_Participante** | *referência (Cad_Participante) --- identidade* | --- |
| **Tipo_Inscricao** | *enumeração {estadual, estadual_substituto, municipal, suframa, nire, caepf, cnpj_pessoa_fisica, bacen, susep, cvm, antt, tse}* | Alterado na revisão 3 (documento 37). Tipo da inscrição; caepf é o cadastro de atividade econômica da pessoa física (produtor rural, LCDPR). O CNO não entra aqui: fica em Cad_Cno_Obra. Revisão 25 (D-N393, documento 116, Q116-5, respondida por Alberto em 27/10/2026): cnpj_pessoa_fisica guarda o CNPJ próprio que a pessoa física contribuinte terá a partir de 1º/1/2027 (art. 105, § 4º-A); o número cabe em Numero_Inscricao, com vigência, e o ERP guarda o CPF e o CNPJ da pessoa física. A data de início é parâmetro com vigência (B0a), e o formato do número ainda não foi publicado. Revisão 34 (documento 183, seção 4.1; D-N495): bacen, susep, cvm, antt e tse, para o registro 0007 da ECD (outras inscrições do participante). |
| **ID_Estado** | *referência (Cad_Estado, opcional) --- identidade* | UF da inscrição --- estadual, estadual_substituto e nire. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional) --- identidade* | Município da inscrição municipal. |
| **Numero_Inscricao** | *código (até 15), opcional* | Vazio quando o participante é isento ou não contribuinte. |
| **Indicador_IE** | *enumeração {contribuinte, isento, nao_contribuinte}, opcional* | Só em Tipo_Inscricao = estadual --- é o indicador da IE do destinatário na NF-e. |
| **Situacao_Habilitacao_Icms** | *enumeração {habilitado, nao_habilitado, desconhecido}, opcional* | Revisão 50 (documento 234; D-N604): Q231-2 (a), NT 2026.007 v1.11: situação da inscrição estadual como contribuinte do ICMS na UF (cSitIE do Cadastro Centralizado de Contribuintes, CCC). Só em `Tipo_Inscricao` = estadual. Alimenta a decisão do contribuinte exclusivo do IBS/CBS (`Cad_Filial_Perfil_Fiscal.Contribuinte_Exclusivo_Ibs_Cbs`) e as conferências do local de retirada e do de entrega (5AF15-12 e 5BG15-12, rejeições 167 e 175: IE não ativa na UF). Vazio vale desconhecido. O CCC é base das SEFAZ e não tem serviço para o emitente: o valor vem da consulta de contribuinte (`Mov_Consulta_Cadastro_Externo`, fonte contribuinte_icms) ou de ajuste manual (leitura minha). |
| **ID_Junta_Comercial** | *referência (Cad_Junta_Comercial, opcional)* | Só em Tipo_Inscricao = nire --- o NIRE, atribuído pela Junta Comercial, também alimenta o bloco de identificação da ECD. |
| **Indicador_Registro_Cnc** | *enumeração {sim, nao, desconhecido}, opcional* | Novo na revisão 3 (documento 34). Contribuinte registrado no Cadastro Nacional de Contribuintes (CNC) da NFS-e (E0116, E0119, E0120, E0124). |
| **Data_Inscricao_Municipal** | *data, opcional* | Novo na revisão 3 (documento 34). dIM: data da inscrição municipal (regras E0023 e E0025). |
| **Data_Autorizacao_Emissor_Nacional** | *data, opcional* | Novo na revisão 3 (documento 34). dAutEmiss: data de autorização do contribuinte no emissor nacional. |
| **Situacao_Habilitacao_Emissao_Nfse** | *enumeração {habilitado, nao_habilitado, desconhecido}, opcional* | Novo na revisão 3 (documento 34). Habilitação do contribuinte para emitir NFS-e no emissor nacional (valores propostos: o doc 34 não os fixa). |
| **Natureza_Cadastro_Municipal** | *enumeração {pessoa_juridica, autonomo}, opcional* | Novo na revisão 3 (documento 35). Natureza do cadastro no município (CCM): pessoa jurídica ou autônomo; só em Tipo_Inscricao = municipal. |
| **Indicador_Sup** | *booleano, opcional* | Novo na revisão 3 (documento 35). Verdadeiro quando o prestador é sociedade uniprofissional no município; a NFS-e dele não tem ISS calculado nem retenção. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 34): Indicador_Registro_Cnc, Data_Inscricao_Municipal, Data_Autorizacao_Emissor_Nacional, Situacao_Habilitacao_Emissao_Nfse; campos novos (documento 35): Natureza_Cadastro_Municipal, Indicador_Sup; campos alterados (documento 37): Tipo_Inscricao.*

*Revisão 25 --- valores de enumeração novos: Tipo_Inscricao (+cnpj_pessoa_fisica).*

*Revisão 34 --- valores de enumeração novos: Tipo_Inscricao (+bacen, susep, cvm, antt, tse).*

*Revisão 50 --- campos novos: Situacao_Habilitacao_Icms.*

Facilitadores de preenchimento e consulta a cadastros externos (revisão
42)

Requisito de Alberto: o sistema tem de facilitar o preenchimento, sempre
como pré-preenchimento para conferência e correção do usuário --- nunca
gravação automática sem conferência. (1) Endereço: ao digitar o CEP, o
sistema completa tipo de logradouro, logradouro, bairro e município
(código IBGE), e o usuário confere, corrige e completa número e
complemento. (2) Empresa: ao informar o CNPJ, busca o cadastro na
Receita Federal (razão social, nome fantasia, natureza jurídica, CNAE
principal e secundários, endereço, situação cadastral, data de abertura)
e/ou na Junta Comercial do estado (NIRE, sócios e administradores) e
pré-preenche Cad_Participante, Cad_Participante_Endereco,
Cad_Participante_Inscricao e o quadro societário; o usuário confere e
corrige. (3) Inscrição estadual: pelo CNPJ, na consulta de contribuintes
do ICMS (Cadastro Centralizado de Contribuintes, o mesmo serviço usado
pela NF-e). As mesmas consultas valem para o pré-cadastro (seção 7). A
integração com cada fonte segue a arquitetura de plugin do sistema; a
fonte pode mudar sem mudar a estrutura abaixo.

Mov_Consulta_Cadastro_Externo

Nova na revisão 42. Cada consulta a uma fonte externa feita para
pré-preencher um cadastro --- prova de onde veio o dado e do que o
usuário fez com ele.

*Vigência: não --- registra um evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consulta** | *identificador* | --- |
| **Fonte** | *enumeração {receita_federal_cnpj, junta_comercial, cep, contribuinte_icms, outra, ccg_gtin}* | Revisão 50 (documento 234; D-N604: Q231-2 (a)): `contribuinte_icms` é a consulta pública de contribuinte da SEFAZ. O CCC e a LCC-RFB (Lista Centralizada de Contribuintes da Receita) da NT 2026.007 são bases das SEFAZ, sem serviço para o emitente: o ERP as antecipa por esta consulta e pela situação do CNPJ (`Cad_Participante_Situacao_Cnpj`) e **não as copia**. A rejeição final é da SEFAZ (163, 164 e 178 a 188). Leitura minha. Revisão 53 (documento 241; D-N621: Q241-2): `ccg_gtin` é a consulta de GTIN ao Cadastro Centralizado de GTIN (CCG), serviço `consGTIN` da Receita: o GTIN (6 a 14 dígitos) vai em `Chave_Consultada` (cabe: até 14) e o retorno (`tpGTIN` 8, 12, 13 ou 14; `xProd`, de 2 a 500 caracteres; `NCM`; `CEST`, até 3) vai campo a campo em `Mov_Consulta_Cadastro_Externo_Campo`. Nenhum campo novo; o ERP só guarda a consulta e o retorno, e quem decide gravar o NCM e o CEST no produto é o usuário. |
| **ID_Junta_Comercial** | *referência (Cad_Junta_Comercial, opcional)* | Só quando Fonte = junta_comercial. |
| **Chave_Consultada** | *código (até 14)* | O CNPJ ou o CEP consultado. Revisão 53 (documento 241; D-N621: Q241-2): com Fonte = ccg_gtin, o GTIN consultado (6 a 14 dígitos). |
| **ID_Participante** | *referência (Cad_Participante, opcional)* | Preenchido quando o cadastro é gravado. |
| **ID_Pre_Cadastro** | *referência (Cad_Pre_Cadastro, opcional)* | Quando a consulta foi feita num pré-cadastro. |
| **Data_Hora_Consulta** | *data/hora* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | --- |
| **Situacao_Retorno** | *enumeração {sucesso, nao_encontrado, erro_fonte}* | --- |
| **ID_Documento** | *referência (Cad_Documento, opcional)* | O retorno completo da fonte, guardado no GED (seção 11). |

*Revisão 50 --- campos alterados: Fonte.*

*Revisão 53 --- campos alterados: Chave_Consultada; valores de enumeração novos: Fonte (+ccg_gtin).*

Mov_Consulta_Cadastro_Externo_Campo

Nova na revisão 42. Campo a campo, o que a fonte trouxe e o que foi
gravado --- mostra se o usuário aceitou ou corrigiu.

*Vigência: não --- registra um evento.*

  ----------------------- ---------------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**                    **Descrição / regra**

  **ID_Consulta_Campo**   *identificador*                    ---

  **ID_Consulta**         *referência                        ---
                          (Mov_Consulta_Cadastro_Externo)*   

  **Campo**               *texto*                            O campo do cadastro (ex.:
                                                             Cad_Participante_Endereco.Logradouro).

  **Valor_Retornado**     *texto, opcional*                  Como veio da fonte.

  **Valor_Gravado**       *texto, opcional*                  Como o usuário gravou.

  **Resultado**           *enumeração {aceito, corrigido,    ---
                          ignorado}*                         
  ----------------------- ---------------------------------- ----------------------------------------

Adicionado nesta revisão (22), pedido pela consolidação (Revisão 3) do
módulo Fase 2 Tesouraria: um participante deve ter um CONJUNTO de
e-mails, não um único, e para cada e-mail informar quais tipos de
notificação são enviados para ele --- mesmo padrão de vigência própria
já usado para Cad_Participante_Endereco, acima. Um participante pode ter
um único e-mail recebendo todas as notificações, vários e-mails todos
recebendo tudo, ou e-mails específicos por tipo (ex.: um e-mail do time
comercial recebendo comunicações do CRM, outro do time financeiro
recebendo notificações de cobrança) --- um e-mail sem nenhuma tag de
tipo recebe tudo por padrão (comportamento \"sem filtro\"); um e-mail
com uma ou mais tags fica restrito só àqueles tipos. Todo e-mail de
notificação, inclusive o do financeiro, fica sempre ligado a um
Cad_Participante real --- nunca um e-mail avulso configurado direto numa
régua --- para rastreamento da informação.

Cad_Participante_Email

Um e-mail cadastrado para um participante --- um participante pode ter
mais de um, cada um com sua própria vigência.

*Vigência: sim --- mesmo padrão de Cad_Participante_Endereco: um e-mail
antigo não é apagado quando um novo é cadastrado, só encerra sua
vigência.*

  --------------------- --------------------- ----------------------------------------
  **Campo**             **Tipo lógico**       **Descrição / regra**

  **ID_Email**          *identificador*       ---

  **ID_Email_Versao**   *identificador da     Chave primária da versão (tabela física
                        versão*               Cad_Participante_Email_Versao). ID_Email
                                              é a identidade, única e referenciada
                                              pelas outras tabelas; cada versão guarda
                                              a sua janela de vigência --- Fase 0,
                                              seção 2.

  **ID_Participante**   *referência           ---
                        (Cad_Participante)*   

  **Email**             *texto (até 254)*     Tamanho máximo de um endereço de e-mail
                                              (RFC 5321); validação de formato na
                                              digitação (revisão 42).

  **Vigencia_Inicio**   *data*                Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*                Último dia em que esta versão vale
                                              (inclusive). Sempre preenchida:
                                              31/12/9999 quando o fim é indefinido
                                              (versão vigente) --- convenção da Fase
                                              0, seção 2.

  **Motivo_Vigencia**   *texto, opcional*     Por que esta versão foi criada.
  --------------------- --------------------- ----------------------------------------

Cad_Participante_Email_Tipo_Notificacao

Associação N:N entre um e-mail do participante e o tipo de notificação
que ele recebe --- um mesmo e-mail pode receber mais de um tipo, um
mesmo tipo pode ir para mais de um e-mail.

*Vigência: não --- a presença ou ausência de uma linha, num dado
momento, já é a vigência do filtro; a vigência do e-mail em si vive em
Cad_Participante_Email.*

  ------------------------- --------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**             **Descrição / regra**

  **ID_Email**              *referência                 ---
                            (Cad_Participante_Email)    
                            --- chave primária          
                            (composta)*                 

  **ID_Tipo_Notificacao**   *referência                 Domínio aberto, de propósito: valores
                            (Cad_Classe_Sistema,        iniciais pedidos pela régua de cobrança
                            domínio =                   de Tesouraria (notificacao_regua_vendas,
                            tipo_notificacao_sistema)   notificacao_regua_gestor_vendas,
                            --- chave primária          notificacao_regua_financeiro), mas
                            (composta)*                 outros módulos futuros (ex.:
                                                        Contabilidade & Fiscal) podem
                                                        acrescentar seus próprios tipos sem
                                                        mudança de estrutura.
  ------------------------- --------------------------- ----------------------------------------

Adicionado nesta revisão (22), pedido pela consolidação (Revisão 3) do
módulo Fase 2 Tesouraria: para pagamento via depósito bancário, TED ou
Pix, os dados bancários do favorecido precisam estar vinculados ao
participante, para preenchimento automático numa remessa de pagamento
(Fase 2 --- Tesouraria, seção 5) --- mesmo padrão de vigência própria já
usado para Cad_Participante_Endereco e Cad_Participante_Email, acima.

Cad_Instituicao_Financeira

Nova na revisão 41. Cadastro de instituições do BACEN --- substitui o
código do banco em texto livre em Cad_Participante_Dados_Bancarios e em
Cad_Conta_Bancaria (Tesouraria).

*Vigência: sim --- nome muda em nova versão; ISPB novo é instituição
nova.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Instituicao_Financeira** | *identificador* | --- |
| **ID_Instituicao_Financeira_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Instituicao_Financeira_Versao). ID_Instituicao_Financeira é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo_Ispb** | *código (8), opcional* | Exigido em PIX e TED. Toda instituição participante do SPB tem. Revisão 21 (D-N351, documento 106): deixa de ser obrigatório e de ser a identidade única; é obrigatório quando ID_Pais é o Brasil. A identidade da instituição passa a ser o ISPB (Brasil) ou o SWIFT (exterior). Banco estrangeiro não tem ISPB (Q106-2). |
| **Codigo_Compe** | *código (3), opcional* | Código de compensação (ex.: 341, 001, 237). Algumas instituições de pagamento não têm. |
| **ID_Pais** | *referência (Cad_Pais)* | Revisão 21 (D-N351): O país onde a instituição (ou a sua agência) opera. **Obrigatório.** Na carga das instituições atuais, Brasil. É o que o ERP usa para saber que a conta é do exterior. |
| **Codigo_Swift** | *código (11), opcional* | Revisão 21 (D-N351): O SWIFT ou BIC, de 8 ou 11 posições, guardado como informado. **Obrigatório quando o país não é o Brasil**; opcional para banco brasileiro (útil para câmbio). Aviso quando as posições 5 e 6 não batem com o Codigo_Iso_Alfa2 do país (a Kosovo é exceção, pois o SWIFT usa "XK", sem código ISO). |
| **Tipo_Identificador** | *enumeração {ispb, bic_swift}* | Revisão 25 (D-N376 a D-N381, documento 129, Q108-1 e Q129-1 a Q129-8, respondidas por Alberto em 27/10/2026): qual código é o **principal** da instituição: o ISPB ou o BIC/SWIFT. Obrigatório. Na carga das instituições atuais, ispb. Regra por país e indicador: no Brasil com ispb, Codigo_Ispb é obrigatório e Codigo_Swift é opcional; no Brasil com bic_swift (instituição sem ISPB), Codigo_Swift é obrigatório e a falta do ISPB só avisa; fora do Brasil só vale bic_swift e Codigo_Ispb preenchido **bloqueia** (instituição fora do Brasil não tem ISPB). Os dois códigos são campos diferentes e podem ficar ambos preenchidos (Q129-5); o indicador diz qual identifica a instituição nas telas e na obrigatoriedade. PIX e TED olham o Codigo_Ispb **preenchido**, e não o indicador (Q129-7c). A unicidade (mesmo ISPB ou mesmo SWIFT na mesma vigência) é conferida pela camada de integração em cada código preenchido, sem índice no banco. |
| **Nome** | *texto* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | Revisão 32 (documento 176, seção 5.3, Q176-2; D-N482 e D-N484): O participante (0150) que representa a instituição: o COD_PART_IP do 1601 é um código do 0150. Sem ele o Motor não tem como preencher o COD_PART_IP a partir da conta bancária. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 21 --- campos novos: ID_Pais, Codigo_Swift; campos alterados: Codigo_Ispb.*

*Revisão 25 --- campos novos: Tipo_Identificador.*

*Revisão 32 --- campos novos: ID_Participante.*

Cad_Participante_Dados_Bancarios

Os dados bancários de um participante, para pagamento por depósito, TED
ou Pix --- um participante pode ter mais de um cadastro, cada um com sua
própria vigência.

*Vigência: sim --- mesmo padrão de vigência própria: se o fornecedor
trocar de conta, o cadastro anterior não é apagado, só encerra sua
vigência, preservando a rastreabilidade de remessas já geradas com os
dados antigos.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dados_Bancarios** | *identificador* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Instituicao_Financeira** | *referência (Cad_Instituicao_Financeira, opcional)* | Substitui o antigo Codigo_Banco em texto livre (revisão 41). Regra de negócio (não estrutural): pelo menos um dos dois conjuntos de dados --- bancário tradicional (ID_Instituicao_Financeira/Agencia/Conta) ou Chave_Pix, abaixo --- precisa estar preenchido; um fornecedor que só recebe por Pix por chave pode não ter conta bancária tradicional cadastrada. Revisão 21 (D-N351, documento 106): aceita também a instituição estrangeira (cadastrada com país e SWIFT, sem ISPB). |
| **Agencia** | *código (até 5), opcional* | --- |
| **Digito_Agencia** | *código (1), opcional* | Adicionado na revisão 41 --- já existia em Cad_Conta_Bancaria (Tesouraria). |
| **Conta** | *código (até 20), opcional* | --- |
| **Digito_Conta** | *código (até 2), opcional* | Adicionado na revisão 41. |
| **Iban** | *código (34), opcional* | Revisão 21 (D-N351): O IBAN da conta do participante no exterior. |
| **Codigo_Roteamento** | *código (20), opcional* | Revisão 21 (D-N351): Como em Cad_Conta_Bancaria. |
| **Tipo_Identificador_Conta** | *enumeração {agencia_numero, iban}, opcional* | Revisão 25 (D-N377 e D-N381, documento 129, Q129-4 e Q129-6): como a conta do participante é identificada: por agência e conta ou pelo IBAN. Obrigatório quando há dado bancário (instituição, agência e conta, ou IBAN); vazio quando só há Chave_Pix. No Brasil, agência e conta identificam sempre e o IBAN, opcional, representa a mesma conta; iban como principal em instituição brasileira bloqueia. Sem instituição informada, vale o Iban quando o tipo é iban. Conferência de aviso do IBAN contra o ISPB, a agência e o número (IBAN brasileiro de 29 posições, guia do Banco Central). Sem unicidade neste cadastro (o participante pode ter mais de uma conta, cada uma com a sua vigência). |
| **ID_Instituicao_Intermediaria** | *referência (Cad_Instituicao_Financeira), opcional* | Revisão 25 (D-N371, documentos 107 e 124, Q107-5): o banco intermediário (correspondente) que o fornecedor do exterior informa para receber: instituição de fora do Brasil, com SWIFT. Um só intermediário por dado bancário; o histórico de mudança fica nas versões. |
| **Codigo_Roteamento_Intermediario** | *código (20), opcional* | Revisão 25 (D-N371, documentos 107 e 124, Q107-5): o código local do intermediário, quando o país usa (por exemplo, ABA nos EUA). |
| **Conta_Intermediaria** | *código (34), opcional* | Revisão 25 (D-N371, documentos 107 e 124, Q107-5): a conta do favorecido (ou do banco dele) no intermediário. |
| **Tipo_Conta** | *enumeração {corrente, poupanca, conta_salario}, opcional* | conta_salario, adicionado nesta revisão (30), pedido pela consolidação do módulo Fase 5 Folha & RH: a conta-salário (Resolução CMN 3.402/2006) é isenta de tarifa para o titular (manutenção, até 5 saques por depósito, portabilidade, cartão magnético) --- regime de tarifação diferente de uma conta corrente comum, que a Tesouraria precisa conhecer para gerar a remessa bancária corretamente (Mov_Remessa_Bancaria_Item.Tipo_Conta_Favorecido, Fase 2 --- Tesouraria). |
| **Chave_Pix** | *código (até 77), opcional* | --- |
| **Tipo_Chave_Pix** | *enumeração {telefone, email, cpf_cnpj, aleatoria}, opcional* | Preenchido junto de Chave_Pix, quando aplicável. |
| **Principal** | *booleano, opcional* | Qual cadastro usar por padrão quando o participante tem mais de uma conta --- o operador pode escolher outra na hora de gerar a remessa. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 21 --- campos novos: Iban, Codigo_Roteamento; campos alterados: ID_Instituicao_Financeira.*

*Revisão 25 --- campos novos: Tipo_Identificador_Conta, ID_Instituicao_Intermediaria, Codigo_Roteamento_Intermediario, Conta_Intermediaria.*

Cad_Participante_Classe

Associação N:N entre participante e o papel que ele exerce --- o mesmo
participante pode ser cliente e fornecedor ao mesmo tempo.

*Vigência: sim --- uma classe pode ser encerrada (ex.: deixou de ser
fornecedor) sem apagar o histórico de que já foi.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Participante_Classe** | *identificador* | Adicionado na revisão 41 (chave primária declarada). Único por (ID_Participante, Classe, Vigencia_Inicio). |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Classe** | *enumeração {cliente, fornecedor, funcionario, transportadora, licenciante, representante, estabelecimento_proprio, outro, plataforma_digital, importador}* | Extensível --- nova classe não exige nova tabela. Revisão 41: novo valor estabelecimento_proprio --- a matriz e as filiais da própria empresa, que passam a ser participantes (Cad_Filial.ID_Participante, seção 6); \"funcionário\" passa a \"funcionario\", sem acento, como os demais valores de enumeração. Revisão 41 (documento 212, seção 5.3, Q212-4; D-N553): plataforma_digital é a plataforma da LC 214, art. 22, § 1º; importador é o valor do B1 que a Q116-3 deixou de fora. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 41 --- valores de enumeração novos: Classe (+plataforma_digital, importador).*

Cad_Participante_Documento_Fiscal

Documentos do participante que variam por tipo de pessoa e por país ---
RG, PIS/NIS, CTPS, identificação fiscal estrangeira (tax ID) e
equivalentes. Inscrição estadual, municipal, SUFRAMA e NIRE ficam em
Cad_Participante_Inscricao (revisão 41), para não haver dois lugares
para o mesmo dado (esclarecido na revisão 42). O tipo de documento é,
ele mesmo, um cadastro (não um valor fixo no código) --- usa o cadastro
genérico de classes de sistema.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Documento_Fiscal** | *identificador* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **ID_Tipo_Documento** | *referência (Cad_Classe_Sistema, domínio = tipo_documento_fiscal)* | Ex.: inscrição estadual, inscrição municipal, ou um equivalente próprio de outro país --- cresce conforme o país de operação exigir, sem alterar esta tabela. Revisão 45: ganha valores para os documentos pessoais do S-2200 (RG, CTPS, CNH, RIC, registro de classe, RNE ou CRNM). O nome do domínio continua; um documento pessoal também é documento de identificação para fins fiscais. |
| **Valor** | *código (até 40)* | Alterado na revisão 3 (documento 34). Número do documento. Passa de 20 para 40 posições por causa do NIF (número de identificação fiscal estrangeiro, até 40 posições na NFS-e v1.01). |
| **Orgao_Emissor** | *texto* | --- |
| **Data_Emissao** | *data, opcional* | Novo. |
| **ID_Estado_Emissor** | *referência (Cad_Estado, opcional)* | Novo. |
| **Data_Validade** | *data, opcional* | Novo. Usado na CNH e no registro de classe. |
| **Motivo_Nao_Nif** | *enumeração {nao_informado, dispensado, nao_exigido}, opcional* | Novo na revisão 3 (documento 34). cNaoNIF: motivo de não informar o NIF (0 não informado na nota de origem, 1 dispensado, 2 não exigido); só quando o tipo de documento é nif. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 34): Motivo_Nao_Nif; campos alterados (documento 34): Valor.*

Dados pessoais da pessoa física, deficiência e trabalhador estrangeiro
(revisão 45)

O S-2200 exige do trabalhador dados que não são de todo participante:
nome social, estado civil, grau de instrução, país e município de
nascimento, deficiência e, para o estrangeiro, a condição de
permanência. Em vez de inflar Cad_Participante (que também serve a
empresas, clientes e fornecedores), eles ficam numa extensão 1:1 só para
pessoa física, com vigência, porque estado civil, grau de instrução e
nome social mudam ao longo da vida do trabalhador. Sexo e Cor_Raca saem
de Cad_Participante e passam para cá (decisão de Alberto).

A deficiência é uma linha por deficiência, e cada uma tem a sua própria
data de início: algumas a pessoa tem desde o nascimento, outras aparecem
ao longo da vida (requisito de Alberto). Dados de saúde e de origem
racial são dados sensíveis do art. 11 da LGPD e entram na carga inicial
de Cad_Dado_Sensivel (seção 13). Os documentos pessoais do S-2200 (RG,
CTPS, CNH, RIC, registro de classe, RNE ou CRNM) usam
Cad_Participante_Documento_Fiscal, acima, com data de emissão, estado
emissor e validade; o endereço residencial usa Cad_Participante_Endereco
com Tipo_Endereco = residencial.

Cad_Participante_Dados_Pessoa_Fisica

Nova na revisão 45 (Bloco 3 da validação geral). Extensão 1:1 de
Cad_Participante, só para pessoa física. Recebe Sexo e Cor_Raca, que
saem de Cad_Participante.

*Vigência: sim --- estado civil, grau de instrução e nome social mudam
ao longo da vida.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Participante** | *referência (Cad_Participante) --- chave primária compartilhada* | Extensão 1:1. |
| **Nome_Social** | *texto, opcional* | nmSoc do S-2200. |
| **Sexo** | *enumeração {M, F}, opcional* | Movido de Cad_Participante. Alimenta a Lei 14.611/2023. Revisão 13 (documento 75, D-N222): obrigatório por validação quando a pessoa tem vínculo (S-2200); continua opcional para as demais pessoas. |
| **Cor_Raca** | *enumeração {branca, preta, parda, amarela, indigena, nao_informada}, opcional* | Movido de Cad_Participante. Dado sensível (LGPD art. 11). Revisão 13 (documento 75, D-N222): obrigatório por validação quando a pessoa tem vínculo (S-2200); continua opcional para as demais pessoas. |
| **ID_Estado_Civil** | *referência (Cad_Classe_Sistema, domínio = estado_civil_esocial, opcional)* | Códigos de 1 a 5. |
| **ID_Grau_Instrucao** | *referência (Cad_Classe_Sistema, domínio = grau_instrucao_esocial, opcional)* | Códigos de 01 a 12. Revisão 13 (documento 75, D-N222): obrigatório por validação quando a pessoa tem vínculo (S-2200); continua opcional para as demais pessoas. |
| **Data_Nascimento** | *data, opcional* | --- Revisão 13 (documento 75, D-N222): obrigatório por validação quando a pessoa tem vínculo (S-2200); continua opcional para as demais pessoas. |
| **ID_Pais_Nascimento** | *referência (Cad_Pais, opcional)* | Tabela 06 do eSocial; respeita a sucessão de países do Bloco 1. Revisão 13 (documento 75, D-N222): obrigatório por validação quando a pessoa tem vínculo (S-2200); continua opcional para as demais pessoas. |
| **ID_Pais_Nacionalidade** | *referência (Cad_Pais, opcional)* | --- Revisão 13 (documento 75, D-N222): obrigatório por validação quando a pessoa tem vínculo (S-2200); continua opcional para as demais pessoas. |
| **ID_Municipio_Nascimento** | *referência (Cad_Municipio, opcional)* | Só quando nasceu no Brasil. |
| **Reabilitado_Inss** | *booleano* | reabReadap do S-2200: beneficiário reabilitado ou readaptado do INSS. Dado sensível (saúde). Fica aqui porque é do trabalhador, e não de uma deficiência específica. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 13 --- campos alterados: Sexo, Cor_Raca, ID_Grau_Instrucao, Data_Nascimento, ID_Pais_Nascimento, ID_Pais_Nacionalidade.*

Cad_Participante_Deficiencia

Nova na revisão 45 (Bloco 3 da validação geral). Uma linha por
deficiência do trabalhador (infoDeficiencia do S-2200), cada uma com a
sua data de início: algumas a pessoa tem desde o nascimento, outras
aparecem ao longo da vida. Substitui os cinco indicadores em uma linha
só, que não guardavam data. Dado sensível: base legal de cumprimento de
obrigação legal (LGPD art. 11, II, a), acesso só com a permissão "ver
dado sensível".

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
                                                       (versão vigente) --- convenção da Fase
                                                       0, seção 2.

  **Motivo_Vigencia**           *texto, opcional*      Por que esta versão foi criada.
  ----------------------------- ---------------------- ----------------------------------------

Cad_Participante_Estrangeiro

Nova na revisão 45 (Bloco 3 da validação geral). Dados do trabalhador
estrangeiro (trabEstrangeiro do S-2200).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Participante** | *referência (Cad_Participante) --- chave primária compartilhada* | Extensão 1:1. |
| **Data_Chegada_Brasil** | *data, opcional* | --- Revisão 13 (documento 75, D-N222): obrigatória nas condições do S-2200 quando a pessoa é estrangeira com vínculo. |
| **ID_Classe_Condicao** | *referência (Cad_Classe_Sistema, domínio = classe_condicao_estrangeiro)* | Condição de ingresso e permanência. |
| **Tempo_Residencia** | *enumeração {indeterminado, determinado}, opcional* | Revisão 13 (D-N219): tmpResid do S-2200: 1 prazo indeterminado, 2 prazo determinado. Obrigatório para admissão a partir de 19/07/2021; com prazo indeterminado a condição de ingresso não pode ser 2 nem 5, e com prazo determinado não pode ser 1. |
| **Casado_Com_Brasileiro** | *booleano* | --- |
| **Possui_Filhos_Brasileiros** | *booleano* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 13 --- campos novos: Tempo_Residencia; campos alterados: Data_Chegada_Brasil.*

O indicador de reabilitado do INSS (reabReadap) é do trabalhador, e não
de cada deficiência, e por isso fica em
Cad_Participante_Dados_Pessoa_Fisica (campo Reabilitado_Inss, abaixo),
também como dado sensível. Os cinco indicadores do S-2200 (defFisica,
defVisual, defAuditiva, defMental, defIntelectual) passam a ser
derivados: verdadeiros quando há linha vigente daquele tipo na data do
evento.

Endereço residencial: Cad_Participante_Endereco.Tipo_Endereco ganha o
valor residencial, que o S-2200 exige e que hoje não existe (fiscal,
cobranca, entrega, outro). O endereço no exterior já está coberto pelos
campos do Bloco 1. Dependentes: o CPF do dependente passa a ser validado
contra a base da Receita a partir de 23/11/2026 (NT 07/2026); a regra
fica como validação de aplicação, sem campo novo, e vale para o CPF de
Cad_Participante_Dependente.

Cad_Participante_Historico_Cargo

Histórico de cargo do participante, quando ele é colaborador (classe
funcionário) --- parte dos \"dados de folha\" do cadastro único. Linha
do tempo própria, independente de salário ou departamento: uma mudança
de cargo não precisa coincidir com uma mudança salarial.

*Vigência: sim --- vigência própria, independente das demais tabelas de
histórico do colaborador.*

  ------------------------ ----------------------- ----------------------------------------
  **Campo**                **Tipo lógico**         **Descrição / regra**

  **ID_Historico_Cargo**   *identificador*         ---

  **ID_Participante**      *referência             ---
                           (Cad_Participante)*     

  **ID_Vinculo**           *referência             Adicionado na revisão 27, pedido pela
                           (Cad_Vinculo_Emprego,   especificação do módulo Fase 5 Folha &
                           Fase 5 --- Folha & RH)* RH: escopa o histórico de cargo à
                                                   matrícula específica, não só à pessoa
                                                   --- uma recontratação (novo
                                                   Cad_Vinculo_Emprego) começa um histórico
                                                   de cargo próprio, sem herdar nem
                                                   misturar com o de um vínculo anterior
                                                   encerrado.

  **ID_Cargo**             *referência             Adicionado nesta revisão (31): substitui
                           (Cad_Rh_Cargo, Fase 5   os antigos campos \"Cargo\" (texto
                           --- Folha & RH)*        livre), \"ID_Cbo\" e
                                                   \"Nivel_Lideranca\", que existiam soltos
                                                   aqui. Alberto foi explícito, ao desenhar
                                                   o processo de Recrutamento e Seleção,
                                                   que \"o cargo tem que estar cadastrado
                                                   na folha\" --- cargo deixa de ser texto
                                                   livre e passa a ser um cadastro próprio
                                                   da empresa (Cad_Rh_Cargo), que por sua
                                                   vez carrega o CBO e o indicador de
                                                   liderança; este campo aqui só referencia
                                                   qual versão vigente daquele cadastro se
                                                   aplicava nesta janela de tempo. Quando
                                                   uma vaga (Cad_Rh_Vaga) se converte em
                                                   contratação, o primeiro registro deste
                                                   histórico herda o mesmo ID_Cargo da vaga
                                                   --- comportamento de aplicação, sem
                                                   campo estrutural extra.

  **Tipo_Alocacao**        *enumeração             Adicionado nesta revisão (32), pedido
                           {definitiva,            por Alberto: cobre o caso de \"um
                           substituicao}*          colaborador assumir uma outra função por
                                                   um determinado tempo\... retornando de
                                                   volta aos seus proventos originais\".
                                                   definitiva é o valor padrão --- mudança
                                                   de cargo comum, sem previsão de retorno;
                                                   substituicao abre uma janela temporária,
                                                   sempre com Data_Fim_Prevista preenchida
                                                   --- ao vencer, nasce uma nova linha
                                                   devolvendo ao cargo original, mesmo
                                                   mecanismo de histórico append-only já
                                                   usado em toda esta entidade.

  **Data_Fim_Prevista**    *data, opcional*        Preenchida só quando
                                                   Tipo_Alocacao=substituicao --- a data
                                                   prevista de retorno ao cargo original.
                                                   Vazia para Tipo_Alocacao=definitiva.

  **Valor_Diferencial**    *número, opcional*      Adicionado nesta revisão (32):
                                                   preenchido só quando
                                                   Tipo_Alocacao=substituicao --- o
                                                   diferencial salarial pago durante a
                                                   substituição (cobre a lógica de
                                                   substituição não eventual, Súmula 159
                                                   TST), aplicado por uma verba própria
                                                   (Cad_Rh_Verba \"Diferencial de
                                                   Substituição\", Fase 5 --- seção 5)
                                                   enquanto esta linha estiver vigente.
                                                   Alberto foi explícito: \"Melhor campo
                                                   explicito até para eventual defesa
                                                   juridica no futuro\" --- valor
                                                   informado/fixado no momento da
                                                   substituição, nunca recalculado
                                                   automaticamente se o salário do cargo de
                                                   destino mudar depois; ao vencer (nova
                                                   linha devolvendo ao cargo original), a
                                                   verba correspondente simplesmente para
                                                   de ser gerada, sem campo de reversão.

  **Vigencia_Inicio**      *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                  Último dia em que esta versão vale
                                                   (inclusive). Sempre preenchida:
                                                   31/12/9999 quando o fim é indefinido
                                                   (versão vigente) --- convenção da Fase
                                                   0, seção 2.

  **Motivo_Vigencia**      *texto, opcional*       Por que esta versão foi criada.
  ------------------------ ----------------------- ----------------------------------------

Cad_Participante_Historico_Departamento

Histórico de departamento/lotação do participante colaborador --- linha
do tempo própria, independente de cargo ou salário.

*Vigência: sim --- vigência própria, independente das demais tabelas de
histórico do colaborador.*

  ------------------------------- ------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                 **Descrição / regra**

  **ID_Historico_Departamento**   *identificador*                 ---

  **ID_Participante**             *referência (Cad_Participante)* ---

  **ID_Vinculo**                  *referência                     Adicionado na revisão 27 --- mesmo
                                  (Cad_Vinculo_Emprego, Fase 5    racional e mesmo padrão de ID_Vinculo em
                                  --- Folha & RH)*                Cad_Participante_Historico_Cargo, acima.

  **ID_Departamento**             *referência                     Resolvido na revisão 27, pela
                                  (Cad_Dimensao_Contabil_Valor,   especificação do módulo Fase 5 Folha &
                                  dimensão = Departamento)*       RH: reaproveita a mesma dimensão
                                                                  contábil já usada por Produção para sua
                                                                  área (Cad_Area_Producao, Fase 1) --- não
                                                                  um cadastro de departamento próprio do
                                                                  RH ---, mesmo princípio de cadastro
                                                                  único aplicado a centro de
                                                                  custo/departamento em todo o dicionário.
                                                                  Deixava de estar definido desde a
                                                                  revisão original desta entidade; fechado
                                                                  agora.

  **Tipo_Alocacao**               *enumeração {definitiva,        Adicionado nesta revisão (32), pedido
                                  emprestimo}*                    por Alberto: cobre o \"empréstimo de
                                                                  pessoas de uma área para outra por um
                                                                  determinado tempo\", distinto de uma
                                                                  transferência definitiva. definitiva é o
                                                                  valor padrão; emprestimo abre uma janela
                                                                  temporária, sempre com Data_Fim_Prevista
                                                                  preenchida --- ao vencer/retornar, nasce
                                                                  uma nova linha devolvendo ao
                                                                  departamento original, mesmo mecanismo
                                                                  de histórico append-only já usado em
                                                                  toda esta entidade. O custo do
                                                                  colaborador emprestado cai
                                                                  automaticamente no departamento que
                                                                  RECEBEU o recurso (confirmado por
                                                                  Alberto: \"o custo dele vai para esta
                                                                  área que recebeu o recurso\") --- sem
                                                                  estrutura nova para isso, porque o Motor
                                                                  de Regras (seção 8) já resolve conta
                                                                  contábil por verba+departamento a partir
                                                                  do departamento ATUAL do vínculo (a
                                                                  linha mais recente aqui), qualquer que
                                                                  seja Tipo_Alocacao.

  **Data_Fim_Prevista**           *data, opcional*                Preenchida só quando
                                                                  Tipo_Alocacao=emprestimo --- a data
                                                                  prevista de retorno ao departamento
                                                                  original. Vazia para
                                                                  Tipo_Alocacao=definitiva.

  **Vigencia_Inicio**             *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                          Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente) --- convenção da Fase
                                                                  0, seção 2.

  **Motivo_Vigencia**             *texto, opcional*               Por que esta versão foi criada.
  ------------------------------- ------------------------------- ----------------------------------------

Cad_Participante_Historico_Filial

Adicionado nesta revisão (32), pedido por Alberto (\"não sei se está a
transferência de colaboradores de áreas e filiais\"): histórico de
filial do participante colaborador --- linha do tempo própria,
independente de cargo, departamento ou salário. Fechava uma lacuna real:
ao contrário de departamento e cargo, a filial de um vínculo era campo
fixo (Cad_Vinculo_Emprego.ID_Filial), sem histórico --- uma
transferência de filial não tinha onde nascer.

*Vigência: sim --- vigência própria, independente das demais tabelas de
histórico do colaborador.*

  ------------------------- ----------------------- ------------------------------------------------
  **Campo**                 **Tipo lógico**         **Descrição / regra**

  **ID_Historico_Filial**   *identificador*         ---

  **ID_Participante**       *referência             ---
                            (Cad_Participante)*     

  **ID_Vinculo**            *referência             Mesmo racional e mesmo padrão de ID_Vinculo em
                            (Cad_Vinculo_Emprego,   Cad_Participante_Historico_Cargo/Departamento,
                            Fase 5 --- Folha & RH)* acima.

  **ID_Filial**             *referência             A filial vigente do vínculo nesta janela de
                            (Cad_Filial)*           tempo. Cad_Vinculo_Emprego.ID_Filial (Fase 5)
                                                    passa a representar só a filial de ADMISSÃO
                                                    (fixa, para o evento eSocial S-2200) --- a
                                                    filial ATUAL de um vínculo ativo é sempre
                                                    DERIVADA da linha mais recente aqui, mesmo
                                                    princípio \"nunca armazenar o que pode ser
                                                    derivado\" já usado para
                                                    cargo/departamento/salário. Cobre a
                                                    transferência intra-empresa entre filiais (mesmo
                                                    CNPJ raiz), tratada pelo eSocial como simples
                                                    alteração contratual (evento S-2206), sem
                                                    desligamento nem nova matrícula --- só uma nova
                                                    linha aqui. A transferência para OUTRA empresa
                                                    do mesmo grupo econômico (CNPJ raiz diferente) é
                                                    um caso distinto, que gera um novo
                                                    Cad_Vinculo_Emprego com continuidade preservada
                                                    (Fase 5 --- seção 3,
                                                    ID_Vinculo_Origem_Transferencia).

  **Tipo_Alocacao**         *enumeração             Confirmado por Alberto que o empréstimo entre
                            {definitiva,            áreas também vale entre filiais (\"o emprestimo
                            emprestimo}*            pode ser entre filiais\") --- mesmo padrão de
                                                    Tipo_Alocacao/Data_Fim_Prevista já usado em
                                                    Cad_Participante_Historico_Departamento, acima:
                                                    definitiva é a transferência comum; emprestimo
                                                    abre uma janela temporária, com retorno
                                                    automático ao vencer (nova linha devolvendo à
                                                    filial original).

  **Data_Fim_Prevista**     *data, opcional*        Preenchida só quando Tipo_Alocacao=emprestimo.
                                                    Vazia para Tipo_Alocacao=definitiva.

  **Vigencia_Inicio**       *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                  Último dia em que esta versão vale (inclusive).
                                                    Sempre preenchida: 31/12/9999 quando o fim é
                                                    indefinido (versão vigente) --- convenção da
                                                    Fase 0, seção 2.

  **Motivo_Vigencia**       *texto, opcional*       Por que esta versão foi criada.
  ------------------------- ----------------------- ------------------------------------------------

Cad_Participante_Historico_Hierarquia_Comercial

Adicionado nesta revisão, pedido pela especificação do módulo Fase 1 CRM
& Vendas: o cargo comercial do participante colaborador e seu superior
imediato, para sustentar a escada de comissão em cascata --- vendedor,
superintendente, gerente ou quantos níveis a Mlegate precisar (domínio
aberto, ver Cad_Classe_Sistema, abaixo). Vigência própria, independente
das demais tabelas de histórico do colaborador: a escada de uma venda
antiga precisa continuar refletindo o cargo/superior vigente na DATA
daquela venda, não o cadastro atual --- se alguém é promovido ou muda de
superior, comissões já apuradas não podem ser reescritas
retroativamente.

*Vigência: sim --- vigência própria, independente das demais tabelas de
histórico do colaborador; ver descrição acima sobre por que isso importa
especificamente para comissão.*

  ------------------------------ ---------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**        **Descrição / regra**

  **ID_Historico_Hierarquia**    *identificador*        ---

  **ID_Participante**            *referência            ---
                                 (Cad_Participante)*    

  **ID_Cargo_Comercial**         *referência            O cargo deste participante na hierarquia
                                 (Cad_Classe_Sistema,   de comissionamento nesta janela de
                                 domínio =              vigência --- domínio aberto: a Mlegate
                                 cargo_comercial)*      cadastra quantos níveis precisar
                                                        (vendedor, superintendente, gerente,
                                                        diretor\...), sem exigir revisão deste
                                                        dicionário a cada mudança de estrutura.

  **ID_Participante_Superior**   *referência            O superior imediato deste participante
                                 (Cad_Participante,     na hierarquia comercial, nesta janela de
                                 opcional)*             vigência --- vazio para quem está no
                                                        topo da hierarquia. Autorreferência
                                                        simples: a cadeia de comissão (Fase 1
                                                        --- CRM & Vendas) sobe subindo este
                                                        campo repetidamente até não haver mais
                                                        superior, sem limite de profundidade.

  **Vigencia_Inicio**            *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*                 Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente) --- convenção da Fase
                                                        0, seção 2.

  **Motivo_Vigencia**            *texto, opcional*      Por que esta versão foi criada.
  ------------------------------ ---------------------- ----------------------------------------

Cad_Participante_Historico_Salario

Histórico salarial do participante colaborador --- linha do tempo
própria, independente de cargo ou departamento.

*Vigência: sim --- vigência própria, independente das demais tabelas de
histórico do colaborador.*

  ------------------------------- ------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                 **Descrição / regra**

  **ID_Historico_Salario**        *identificador*                 ---

  **ID_Participante**             *referência (Cad_Participante)* ---

  **ID_Vinculo**                  *referência                     Adicionado na revisão 27 --- mesmo
                                  (Cad_Vinculo_Emprego, Fase 5    racional e mesmo padrão de ID_Vinculo em
                                  --- Folha & RH)*                Cad_Participante_Historico_Cargo, acima;
                                                                  crítico aqui especialmente, porque o
                                                                  salário-base de uma matrícula encerrada
                                                                  não pode ser confundido com o de uma
                                                                  recontratação posterior.

  **Valor_Salario**               *número*                        ---

  **Unidade_Pagamento**           *enumeração {hora, dia,         Adicionado na revisão 48 (ajustes da Folha, NT
                                  semana, quinzena, mes,          07/2026). undSalFixo do S-2200 e do S-2206,
                                  tarefa, nao_aplicavel}*         valores 1 a 7 nesta ordem (por hora, por dia,
                                                                  por semana, por quinzena, por mês, por tarefa,
                                                                  não aplicável --- salário exclusivamente
                                                                  variável). Obrigatório. Muda com a mesma
                                                                  vigência do Valor_Salario. Quando é
                                                                  nao_aplicavel, o Valor_Salario é zero (regra do
                                                                  leiaute para o vrSalFx). Define por que o
                                                                  Valor_Salario é multiplicado na folha: o
                                                                  mensalista (mes) entra como valor fixo da
                                                                  competência, e o horista (hora) é Valor_Salario
                                                                  vezes as horas pagas, que vêm na Quantidade de
                                                                  Mov_Rh_Folha_Item (Fase 5, seção 5). Migração:
                                                                  todo Valor_Salario existente assume mes, e o RH
                                                                  confirma, vínculo a vínculo, quais são
                                                                  horistas antes do primeiro S-2200 ou S-2206
                                                                  depois da consolidação.

  **Descricao_Salario_Variavel**  *texto (999), opcional*         Adicionado na revisão 48. dscSalVar: a descrição
                                                                  do salário por tarefa ou variável e de como é
                                                                  calculado (por exemplo, comissão de 10% sobre as
                                                                  vendas). Obrigatório quando Unidade_Pagamento é
                                                                  tarefa ou nao_aplicavel.

  **Origem_Alteracao**            *enumeração {individual,        Adicionado nesta revisão (32), pedido
                                  reajuste_coletivo,              pela especificação do módulo Fase 5
                                  ajuste_salario_minimo}*         Folha & RH (dissídio coletivo e piso de
                                                                  salário mínimo, seção 16 daquele
                                                                  módulo): distingue uma mudança salarial
                                                                  individual (promoção/mérito, decidida
                                                                  caso a caso) de uma aplicação em massa
                                                                  --- reajuste_coletivo quando a linha
                                                                  nasceu da aplicação de um
                                                                  Cad_Rh_Reajuste_Coletivo sobre todos os
                                                                  vínculos de uma categoria sindical;
                                                                  ajuste_salario_minimo quando nasceu do
                                                                  mecanismo automático e independente de
                                                                  piso (Cad_Rh_Salario_Minimo) --- ambos
                                                                  definidos naquele módulo. Generaliza a
                                                                  ideia inicial de marcar só dissídio: um
                                                                  aumento de piso, nacional ou estadual,
                                                                  dispara o mesmo tipo de ajuste em massa,
                                                                  sem relação com a data-base do
                                                                  sindicato.

  **ID_Step_Tabela_Salarial**     *referência                     Adicionado nesta revisão (33), pedido
                                  (Cad_Rh_Tabela_Salarial_Step,   por Alberto (\"podemos ter uma tabela
                                  Fase 5 --- Folha & RH,          salario, que tem os cargos, e steps
                                  opcional)*                      salariais\"): o step da tabela salarial
                                                                  em que o colaborador está enquadrado
                                                                  nesta janela de vigência, quando a
                                                                  empresa usa tabela salarial para o cargo
                                                                  dele (Fase 5, seção 19) --- vazio quando
                                                                  a empresa não usa tabela, ou quando o
                                                                  cargo específico não está classificado
                                                                  em nenhum grupo de tabela.

  **Justificativa_Fora_Tabela**   *texto, opcional*               Adicionado nesta revisão (33):
                                                                  OBRIGATÓRIO por validação de aplicação
                                                                  quando Valor_Salario diverge do
                                                                  Valor_Step vigente de
                                                                  ID_Step_Tabela_Salarial, ou quando o
                                                                  cargo do colaborador está classificado
                                                                  em algum grupo de tabela salarial
                                                                  vigente mas nenhum step foi indicado ---
                                                                  cobre o pedido de Alberto (\"se algum
                                                                  cargo estiver fora da tabela precisa ter
                                                                  a justificativa para isto\"). Vazio nos
                                                                  demais casos.

  **Vigencia_Inicio**             *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                          Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente) --- convenção da Fase
                                                                  0, seção 2.

  **Motivo_Vigencia**             *texto, opcional*               Por que esta versão foi criada.
  ------------------------------- ------------------------------- ----------------------------------------

Cad_Participante_Dependente

Dependentes do participante colaborador, para fins de folha e benefícios
--- cada dependente entra e sai da condição de dependente em datas
próprias, também com vigência independente das demais tabelas de
histórico. Mantido no nível do PARTICIPANTE, não do vínculo: o mesmo
filho/cônjuge continua sendo dependente da pessoa mesmo que ela troque
de matrícula (desligamento e recontratação). Ampliada nesta revisão
(33), pedido por Alberto (\"Pesquisar todas as possibilidades de
depentes e os criterios legais de permanencia e saida\"): antes só tinha
Nome/Grau_Parentesco/Elegivel_Irrf, insuficiente para as regras reais de
permanência/desqualificação.

*Vigência: sim --- vigência própria; um dependente pode deixar de ser
elegível (ex.: maioridade) sem apagar o histórico de que já foi.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dependente** | *identificador* | --- |
| **ID_Dependente_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Participante_Dependente_Versao). ID_Dependente é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Participante** | *referência (Cad_Participante)* | Colaborador do qual esta pessoa é dependente. |
| **Nome** | *texto* | --- |
| **Data_Nascimento** | *data* | Adicionado nesta revisão (33), obrigatório: base para a desqualificação automática por idade (ver Elegivel_Irrf/Elegivel_Salario_Familia, abaixo) --- comportamento de aplicação, cruzando esta data com ID_Tipo_Dependente e Incapaz_Permanente; nenhuma data-limite é armazenada, sempre recalculada, mesmo princípio de \"nunca guardar o que pode ser derivado\" já usado em todo o dicionário. |
| **CPF** | *código (11), opcional* | Adicionado nesta revisão (33) --- nem todo dependente tem (ex.: recém-nascido ainda sem documento). Revisão 13 (documento 75, D-N222): obrigatório quando o dependente é dependente do IRRF (cpfDep do S-2200); continua opcional nos demais casos. |
| **Sexo** | *enumeração {M, F}, opcional* | Revisão 13 (D-N219): sexoDep do S-2200. Obrigatório quando o regime previdenciário do vínculo é RPPS e a admissão não é cadastramento inicial; não se informa nos outros casos. |
| **ID_Tipo_Dependente** | *referência (Cad_Classe_Sistema, domínio = tipo_dependente_esocial)* | Substitui, nesta revisão (33), o antigo Grau_Parentesco (enumeração fixa {filho, cônjuge, outro}) --- domínio aberto, mesmo padrão dos outros seis domínios eSocial já usados neste dicionário (seção 3), alinhado à Tabela 7 oficial do eSocial (que já mudou uma vez, em 2023, quando os códigos de filho/irmão universitário foram descontinuados e viraram atributo à parte --- confirma que categoria+atributos, não um código por faixa etária, é o desenho certo). Valores iniciais: conjuge, companheiro_uniao_estavel, filho_enteado, irmao_neto_bisneto_sob_guarda, pai_mae_avo_bisavo, menor_tutelado, pessoa_incapaz_sob_curatela, ex_conjuge (pesquisa: existe especificamente para dedução de pensão alimentícia judicial no IRRF, nunca para salário-família ou plano de saúde), agregado_outros. |
| **Descricao_Dependente** | *texto (100), opcional* | Revisão 13 (D-N219): descrDep do S-2200. Obrigatório e exclusivo quando o tipo de dependente é "outros" (99). |
| **Incapaz_Permanente** | *booleano* | Adicionado nesta revisão (33), pedido por Alberto (\"tem os casos de filhos que São incapazes e/ou deficientes que ficam como dependentes independente da idade\"): quando verdadeiro, remove o limite de idade da elegibilidade (IRRF e salário-família) --- comprovação médica/judicial anexada via GED (Cad_Documento_Vinculo, seção 11), mesmo mecanismo de anexo já usado no resto do dicionário, sem campo de anexo dedicado aqui. |
| **Cursando_Ensino_Superior_Tecnico** | *booleano, opcional* | Adicionado nesta revisão (33): relevante só para ID_Tipo_Dependente=filho_enteado/irmao_neto_bisneto_sob_guarda/menor_tutelado --- sustenta a extensão de 21 para 24 anos da elegibilidade de IRRF (Lei 9.250/1995 art. 35), reconfirmado periodicamente pela RH (sem histórico de vigência próprio nesta revisão --- simplificação deliberada). |
| **Renda_Anual_Declarada** | *número, opcional* | Adicionado nesta revisão (33): relevante só para ID_Tipo_Dependente=pai_mae_avo_bisavo --- a renda anual do PRÓPRIO ascendente, declarada no momento da solicitação, comparada contra Cad_Rh_Limite_Renda_Dependente_Irrf (Fase 5, seção 16-A) vigente para decidir Elegivel_Irrf automaticamente, mesmo mecanismo dos demais tipos de dependente. Pedido explícito de Alberto: \"Não deixa pelo RH\" --- a elegibilidade deste tipo de dependente também não fica mais a critério de julgamento manual. |
| **Elegivel_Irrf** | *booleano* | Adicionado na revisão 27: se este dependente conta para fins de dedução de IRRF na folha, distinto de constar apenas para fins de salário-família/plano de saúde --- nem todo dependente cadastrado é elegível para os dois efeitos ao mesmo tempo. Comportamento de aplicação, formalizado nesta revisão (33): calculado automaticamente cruzando Data_Nascimento + ID_Tipo_Dependente (limite de 21, ou 24 quando Cursando_Ensino_Superior_Tecnico=verdadeiro) --- ou Renda_Anual_Declarada contra o teto vigente, para pai_mae_avo_bisavo --- EXCETO quando Incapaz_Permanente=verdadeiro, que mantém elegibilidade indefinidamente. O campo continua armazenado (com vigência), só o GATILHO da mudança é automático. |
| **Elegivel_Salario_Familia** | *booleano* | Adicionado nesta revisão (33), pedido por Alberto (\"Além do INSS, Imposto de renda, tem outros tipos de dependentes perante a lei\"): paralela a Elegivel_Irrf, mesmo mecanismo automático (Data_Nascimento + Incapaz_Permanente), mas com corte de 14 anos (Lei 8.213/91 art. 65), não 21/24 --- relevante para ID_Tipo_Dependente=filho_enteado/menor_tutelado. A manutenção do pagamento (distinta do direito) depende também da comprovação anual de vacinação/frequência escolar --- ver Mov_Rh_Dependente_Comprovacao_Salario_Familia, Fase 5, seção 16-A. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 13 --- campos novos: Sexo, Descricao_Dependente; campos alterados: CPF.*

5\. Cadastro único --- Produto/Serviço e Destinação

Matéria-prima, intermediário, produto acabado E serviço são o mesmo
cadastro --- qualquer item pode, em princípio, ser vendido. A distinção
de uso vem das dimensões configuráveis (classe, família, desmembramento,
marca, e outras que a empresa nomear) e de um atributo de tipo (produto
ou serviço), não de tabelas separadas por natureza. Produto e Serviço
têm necessidades assimétricas --- NCM e unidade de medida física só
fazem sentido para produto, por exemplo --- por isso cada um ganha uma
tabela de extensão própria, no mesmo padrão já usado para estender
Participante.

Cad_Produto_Servico

Registro central de qualquer item comercializável --- matéria-prima,
intermediário, produto acabado ou serviço. Os campos específicos de cada
tipo ficam nas tabelas de extensão abaixo, não aqui.

*Vigência: sim --- descrição pode mudar sem trocar o
ID_Produto_Servico.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Produto_Servico** | *identificador* | Chave de negócio estável. |
| **ID_Produto_Servico_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Produto_Servico_Versao). ID_Produto_Servico é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Tipo_Item** | *enumeração {produto, servico}* | Determina qual tabela de extensão (Cad_Produto_Servico_Dados_Produto ou Cad_Produto_Servico_Dados_Servico) se aplica. |
| **ID_Tipo_Item_Sped** | *referência (Cad_Classe_Sistema, domínio = tipo_item_sped, opcional)* | Adicionado na revisão 41: o tipo do item exigido pelo registro 0200 da EFD ICMS/IPI e pelos Blocos H e K. Tem vigência junto com o produto --- a mudança de destinação muda o tipo. Substitui Classificacao_Producao (Fase 1 --- Produção, aposentada): matéria-prima, intermediário (semi-acabado fabricado por outra ordem --- 03 produto em processo, e não o 06 do SPED, que é o item consumido no processo sem integrar o produto) e acabado passam a ser lidos daqui. |
| **Descricao** | *texto* | --- |
| **Vendavel** | *booleano* | Confirma o princípio de que qualquer item --- mesmo um lote de produto rejeitado --- pode, em tese, ser vendido para outra finalidade. |
| **Requer_Inspecao** | *booleano, opcional* | Indica se este produto/serviço específico exige inspeção de qualidade na entrada (módulo de Compras). Vazio herda o valor definido em Cad_Produto_Servico_Dimensao_Valor (ex.: pela família); preenchido aqui sobrescreve explicitamente o herdado. |
| **Requer_Inspecao_Saida** | *booleano, opcional* | Adicionado nesta revisão (25), pedido pela especificação do módulo Fase 1 Expedição: o mesmo mecanismo de Requer_Inspecao acima, espelhado para o momento OPOSTO --- antes do embarque, não na entrada. Os dois campos são independentes (um produto pode exigir inspeção só na entrada, só na saída, nas duas, ou em nenhuma); vazio herda o padrão de Cad_Produto_Servico_Dimensao_Valor.Requer_Inspecao_Saida (abaixo), preenchido aqui sobrescreve o herdado. |
| **Produto_Controlado** | *booleano, opcional* | Adicionado nesta revisão, pedido pela especificação do módulo Fase 1 Estoque: quando verdadeiro, inverte o padrão de acesso para este produto específico --- fica fechado por padrão, só visível/operável por usuários com escopo explícito (Cad_Usuario_Escopo, seção 13). Cobre o caso de insumo de uso controlado (ex.: nitrocelulose), distinto de uma restrição por categoria/família inteira. |
| **Sujeito_Imposto_Seletivo** | *booleano, opcional* | Adicionado nesta revisão (23), pedido pela consolidação da Fase 2 Contabilidade & Fiscal (seção 5): indica se este produto/serviço está sujeito ao Imposto Seletivo (o \"imposto do pecado\" --- cigarros, bebidas alcoólicas, veículos a combustão, entre outros). Cadastro aberto em vez de lista fixa no código, já que a lei complementar pode ampliar/detalhar o rol de produtos alcançados ao longo do tempo. Desde a revisão 42, derivado do NCM (Cad_NCM_Imposto_Seletivo, seção 3): vazio = herda do NCM; preenchido = sobreposição no produto. Revisão 36 (documento 196, Q196-11; D-N526): passa a ser derivado do NCM (bens, pela tabela Cad_NCM_Imposto_Seletivo) ou da NBS (serviços do Anexo XVII, pela lista legal do tipo imposto_seletivo), e não digitado; o ERP avisa quando o NCM do produto não acha linha. Para fumígenos e bebidas alcoólicas, que só são tributados em embalagem primária (art. 409, § 2º), o Motor avisa para conferir a embalagem, sem campo. |
| **ID_Cprb_Atividade** | *referência (Cad_Cprb_Atividade, Contabilidade & Fiscal, opcional)* | Adicionado na revisão 46 (Bloco 4). A atividade da Tabela 09 da Reinf em que a receita do produto ou serviço entra na contribuição previdenciária sobre a receita bruta (R-2060). |
| **Tipo_Servico_Agencia** | *enumeração {intermediacao, fornecimento_direto}, opcional* | Revisão 31 (documento 150, seção 6.4, Q150-11; D-N468 e D-N469): Só nos serviços de agência de turismo. Resposta à Q94-4 (D-N389): o campo entra no cadastro, não no repasse. |
| **Codigo_Item** | *código (até 60)* | Novo na revisão 3 (documento 44). Código do item na escrituração (0200.COD_ITEM): único por empresa e não reutilizável; fecha a lacuna 1 do doc 37. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 44): Codigo_Item.*

*Revisão 31 --- campos novos: Tipo_Servico_Agencia.*

*Revisão 36 --- campos alterados: Sujeito_Imposto_Seletivo.*

Cad_Produto_Servico_Dados_Produto

Extensão só para Tipo_Item = produto --- campos que um serviço não tem,
por não ser um bem físico.

*Vigência: sim --- NCM e unidade podem mudar sem trocar o
ID_Produto_Servico.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dados_Produto** | *identificador* | Adicionado na revisão 41 (chave primária declarada). Único por (ID_Produto_Servico, Vigencia_Inicio). |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | --- |
| **ID_Classificacao_NCM** | *referência (Cad_Classificacao_Mercadoria)* | Renomeado na revisão 42 (antes ID_NCM, para o extinto Cad_NCM). Só aceita código analítico da nomenclatura NCM. Necessário para o motor de regras fiscal e para Comércio Exterior --- padronizado pela tabela oficial da Receita, com sua própria vigência. |
| **ID_Ex_Tipi** | *referência (Cad_NCM_Ex_Tipi, opcional)* | Novo na revisão 42: quando o produto se enquadra num Ex da TIPI do seu NCM. |
| **ID_Lista_Legal_Item_Ex** | *referência (Cad_Lista_Legal_Item), opcional* | Revisão 51 (documento 235; D-N612): Q235-7: o Ex-tarifário de autopeça não produzida em que o produto se enquadra (item de `Cad_Lista_Legal_Item` do tipo `autopecas_nao_produzidas`), como `ID_Ex_Tipi` faz com a Tipi. Preenchido só nos produtos a que isso interessa (D-N608: o produto é um só, em `Cad_Produto_Servico`; para casos específicos como autopeças só entram atributos, nunca uma lista paralela de produtos). O NCM do produto (`ID_Classificacao_NCM`) tem que ser o do item da lista; senão o Motor avisa. Vazio: o Motor lista os Ex vigentes do NCM e o usuário escolhe na importação. Aponta para a identidade do item, que vale em toda versão; o Motor confere a vigência na data do fato. |
| **ID_Origem_Mercadoria** | *referência (Cad_Classe_Sistema, domínio = origem_mercadoria)* | Adicionado na revisão 43 (Bloco 2). Tabela A do ICMS, de 0 a 8. Obrigatória em todo item; hoje está embutida no texto do CST --- passa a ser atributo do produto e do item da nota. |
| **Gtin** | *código (até 14), opcional* | Adicionado na revisão 43 (Bloco 2). GTIN-8, 12, 13 ou 14. Vazio = a nota sai com \"SEM GTIN\". |
| **Gtin_Tributavel** | *código (até 14), opcional* | Adicionado na revisão 43 (Bloco 2). GTIN da unidade tributável, quando diferente da comercial. |
| **Codigo_Barras_Comercial** | *código (até 30), opcional* | Revisão 49 (documento 229; D-N600): Q229-1: cBarra (NT 2020.005 v1.20): código de barras da unidade comercial que **não é GTIN**, de 3 a 30 caracteres, sem validação de dígito. `Gtin` guarda só o GTIN. Segue o campo de mesmo nome de `Mov_Nota_Fiscal_Saida_Item` (revisão 47). |
| **Codigo_Barras_Tributavel** | *código (até 30), opcional* | Revisão 49 (documento 229; D-N600): Q229-1: cBarraTrib (NT 2020.005 v1.20): código de barras da unidade tributável que não é GTIN, de 3 a 30 caracteres, sem validação de dígito. `Gtin_Tributavel` guarda só o GTIN. |
| **ID_Cest** | *referência (Cad_Cest, opcional)* | Adicionado na revisão 43 (Bloco 2). Obrigatório em item sujeito a substituição tributária. Sugerido pelo NCM (Cad_Cest_Classificacao). |
| **ID_Produto_Anp** | *referência (Cad_Produto_Anp, opcional)* | Novo na revisão 3 (documento 43). Produto da ANP (combustíveis, lubrificantes, petróleo); casa com o Indicador_Combustivel do CFOP. |
| **Peso_Liquido** | *número, opcional* | Adicionado na revisão 43 (Bloco 2). Em quilos --- volumes da NF-e e Expedição. |
| **Peso_Bruto** | *número, opcional* | Adicionado na revisão 43 (Bloco 2). Em quilos. |
| **ID_Unidade_Tributavel** | *referência (Cad_Unidade_Medida, opcional)* | Adicionado na revisão 43 (Bloco 2). Vazio = a própria unidade comercial. Diferente = usar Cad_Produto_Servico_Conversao_Unidade. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 43): ID_Produto_Anp; campos retirados: Codigo_Anp.*

*Revisão 49 --- campos novos: Codigo_Barras_Comercial, Codigo_Barras_Tributavel.*

*Revisão 51 --- campos novos: ID_Lista_Legal_Item_Ex.*

Cad_Produto_Servico_Classificacao_Exterior

Nova na revisão 42. A classificação do produto em nomenclaturas de
outros países (CN, TARIC, HTSUS, China e outras), para vender ou comprar
lá já com o código certo. Regra: o SH6 do código estrangeiro
(Cad_Classificacao_Mercadoria.ID_Classificacao_SH) tem de ser igual ao
do NCM do produto; se for diferente, o sistema alerta --- pode ser
edição do SH diferente entre os países ou classificação divergente.

*Vigência: sim --- a classificação muda com a edição do SH ou por
reclassificação no país.*

  ------------------------------- --------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                   **Descrição / regra**

  **ID_Classificacao_Exterior**   *identificador*                   Único por (ID_Produto_Servico,
                                                                    ID_Nomenclatura, Vigencia_Inicio).

  **ID_Produto_Servico**          *referência                       ---
                                  (Cad_Produto_Servico)*            

  **ID_Nomenclatura**             *referência                       Nunca NCM --- o NCM fica em
                                  (Cad_Nomenclatura_Mercadoria)*    Cad_Produto_Servico_Dados_Produto.

  **ID_Classificacao**            *referência                       Código analítico da nomenclatura
                                  (Cad_Classificacao_Mercadoria)*   informada.

  **Origem**                      *enumeração {manual,              sugestao_sh6: o sistema listou os
                                  sugestao_sh6, despachante}*       códigos com o mesmo SH6 e o usuário
                                                                    escolheu; despachante: informado pelo
                                                                    importador ou despachante do país.

  **Observacao**                  *texto, opcional*                 ---

  **Vigencia_Inicio**             *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                            Último dia em que esta versão vale
                                                                    (inclusive). Sempre preenchida:
                                                                    31/12/9999 quando o fim é indefinido
                                                                    (versão vigente) --- convenção da Fase
                                                                    0, seção 2.

  **Motivo_Vigencia**             *texto, opcional*                 Por que esta versão foi criada.
  ------------------------------- --------------------------------- ----------------------------------------

Cad_Produto_Servico_Dados_Servico

Extensão só para Tipo_Item = servico --- campos que um produto físico
não tem. Com a reforma tributária, ganhou o NBS (classificação nacional
única); o Código de Serviço Municipal SAIU desta tabela --- varia por
município da filial faturante, então virou tabela própria
(Cad_Produto_Servico_Codigo_Municipal, abaixo). APOSENTADOS nesta
revisão (24): ID_Cst_Sugerido e ID_Cclasstrib_Sugerido --- ver Notas e
seção 8 (Motor de regras) para a decisão que os substitui.

*Vigência: sim --- NBS pode mudar sem trocar o ID_Produto_Servico.*

  --------------------------- ----------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                     **Descrição / regra**

  **ID_Dados_Servico**        *identificador*                     Adicionado na revisão 41 (chave primária
                                                                  declarada). Único por
                                                                  (ID_Produto_Servico, Vigencia_Inicio).

  **ID_Produto_Servico**      *referência (Cad_Produto_Servico)*  ---

  **ID_NBS**                  *referência (Cad_NBS)*              Classificação nacional única de serviço,
                                                                  base da NFS-e nacional a partir de 2026.

  **ID_Servico_Tributacao**   *referência                         Adicionado na revisão 43 (Bloco 2). O
                              (Cad_Servico_Tributacao_Nacional,   enquadramento na lista da LC 116/2003
                              opcional)*                          exigido pela NFS-e nacional, obrigatória
                                                                  desde janeiro de 2026; opcional até a
                                                                  implantação. O item da nota de serviço
                                                                  copia esse código, junto com o NBS e o
                                                                  código municipal.

  **Vigencia_Inicio**         *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                              Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente) --- convenção da Fase
                                                                  0, seção 2.

  **Motivo_Vigencia**         *texto, opcional*                   Por que esta versão foi criada.
  --------------------------- ----------------------------------- ----------------------------------------

Cad_Produto_Servico_Codigo_Municipal

O Código de Serviço Municipal (LC 116/2003) varia conforme o município
da filial que está faturando --- não é um atributo único do serviço, é
uma combinação serviço × município. Continua existindo ao lado do NBS
porque, na transição da reforma, ambos coexistem (tabela de correlação
municipal ↔ NBS).

*Vigência: sim --- o código pode mudar por atualização da lista de
serviços daquele município, independente do NBS.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Codigo_Municipal** | *identificador* | Adicionado na revisão 41 (chave primária declarada). Único por (ID_Produto_Servico, ID_Municipio, Vigencia_Inicio). |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Municipio** | *referência (Cad_Municipio)* | Município da filial faturante ao qual este código se aplica. |
| **Codigo_Servico_Municipal** | *código (até 20)* | --- |
| **ID_Servico_Municipal** | *referência (Cad_Servico_Municipal, opcional)* | Novo na revisão 3 (documento 35). Mestre do código de serviço do município, com as regras de retenção, alíquota e obra. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 35): ID_Servico_Municipal.*

Atributos fiscais do produto, CEST e Código de Tributação Nacional
(revisão 43)

O produto ganha os atributos que a NF-e e a EFD ICMS/IPI exigem por
item, e o serviço ganha o Código de Tributação Nacional da NFS-e
nacional, obrigatória desde janeiro de 2026.

Cad_Produto_Servico_Conversao_Unidade

Nova na revisão 43 (Bloco 2). Conversão entre a unidade comercial e a
tributável de um produto --- registro 0220 da EFD ICMS/IPI.

*Vigência: sim --- o fator pode mudar por embalagem ou fornecedor.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conversao** | *identificador* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Unidade_Origem** | *referência (Cad_Unidade_Medida)* | --- |
| **ID_Unidade_Destino** | *referência (Cad_Unidade_Medida)* | --- |
| **Fator** | *número* | Quantidade na unidade de destino por unidade de origem. |
| **Codigo_Barras** | *código (até 14), opcional* | Revisão 32 (documento 175, seção 8.1; D-N480; Q175-1 a Q175-9 pela recomendação): COD_BARRA do 0220: o código de barras da unidade convertida (a conversão não tinha GTIN próprio). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 32 --- campos novos: Codigo_Barras.*

Cad_Cest

Nova na revisão 43 (Bloco 2). Código Especificador da Substituição
Tributária (Convênio ICMS 142/2018 e atualizações).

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
                                                (versão vigente). Sempre preenchida:
                                                31/12/9999 quando o fim é indefinido
                                                (versão vigente) --- convenção da Fase
                                                0, seção 2.

  **Motivo_Vigencia**    *texto, opcional*      Por que esta versão foi criada.
  ---------------------- ---------------------- ----------------------------------------

Cad_Cest_Classificacao

Nova na revisão 43 (Bloco 2). Quais NCMs cada CEST cobre. O vínculo pode
ser feito em qualquer nível da árvore do NCM e vale para todos os
descendentes (mesmo critério do Imposto Seletivo, revisão 42).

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
                                                                (versão vigente). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente) --- convenção da Fase
                                                                0, seção 2.

  **Motivo_Vigencia**         *texto, opcional*                 Por que esta versão foi criada.
  --------------------------- --------------------------------- ----------------------------------------

Cad_Servico_Tributacao_Nacional

Nova na revisão 43 (Bloco 2). O enquadramento do serviço na lista da LC
116/2003, como a NFS-e nacional exige. É hierárquico: item, subitem e
desdobro. Não há correspondência automática com o CNAE --- um CNAE pode
levar a mais de um enquadramento.

*Vigência: sim --- descrição muda em nova versão; código novo é registro
novo.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Servico_Tributacao** | *identificador* | --- |
| **ID_Servico_Tributacao_Versao** | *identificador da versão* | Chave primária da versão --- mestre referenciado. |
| **Codigo** | *código (12) --- identidade* | Sem pontos. Hoje o código tem 6 posições (item, subitem e desdobro, 2 cada); o campo prevê 12 caracteres, por decisão de Alberto, para o caso de a estrutura ser ampliada sem exigir reescrita. O nível é dado pelo tamanho do código usado. |
| **ID_Servico_Tributacao_Pai** | *referência (Cad_Servico_Tributacao_Nacional, opcional)* | O nível acima. Vazio no item. |
| **Nivel** | *enumeração {item, subitem, desdobro}* | --- |
| **Analitico** | *booleano* | Verdadeiro só no nível que a nota aceita. |
| **Descricao** | *texto* | --- |
| **Regra_Local_Incidencia** | *enumeração {estabelecimento_prestador, local_prestacao, estabelecimento_tomador, domicilio_emitente}, opcional* | Novo na revisão 3 (documento 34). Regra do local de incidência do serviço (aba MUN.INCID_INFO.SERV. do Anexo B). |
| **Exige_Grupo_Obra** | *booleano* | Novo na revisão 3 (documento 34). O serviço exige o grupo de obra na DPS. |
| **Exige_Grupo_Evento** | *booleano* | Novo na revisão 3 (documento 34). O serviço exige o grupo de atividade de evento na DPS (item 12 da lista: diversões, espetáculos; subitens 12.13 e 17.10). |
| **Exige_Grupo_Locacao** | *booleano* | Novo na revisão 3 (documento 41). O código (99.03) exige o grupo de locação de imóveis (gLocacao, gUnidImob). |
| **Exige_Grupo_Bens_Moveis** | *booleano* | Novo na revisão 3 (documento 41). O código (99.04.01) exige o grupo de bens móveis locados. |
| **Somente_Sefin_Nacional** | *booleano* | Novo na revisão 3 (documento 41). O código (99.03.xx e 99.04.01) só pode ser emitido pela Sefin Nacional; atende a E0309 e o roteamento da D-N33 (rejeição só no ADN). |
| **Permite_Ajuste_Bc_Simples** | *booleano* | Novo na revisão 3 (documento 41). O código está entre os 51 subitens em que ME/EPP do Simples Nacional pode usar o ajuste de base (E0451 e E0452). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 34): Regra_Local_Incidencia, Exige_Grupo_Obra, Exige_Grupo_Evento; campos novos (documento 41): Exige_Grupo_Locacao, Exige_Grupo_Bens_Moveis, Somente_Sefin_Nacional, Permite_Ajuste_Bc_Simples.*

Cad_Unidade_Medida

Cadastro de unidades de medida --- ao contrário de País/Município/NCM,
não vem de um órgão oficial único: o próprio usuário pode incluir novos
itens conforme a necessidade da empresa.

*Vigência: não --- assumido estável; pode ser descontinuada sem
histórico de vigência formal, diferente dos cadastros oficiais
externos.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Unidade_Medida** | *identificador* | --- |
| **Sigla** | *texto* | Desmembrado do antigo \"Sigla / Nome\" (revisão 41). Ex.: \"UN\", \"KG\", \"MT\", ou uma unidade própria que o usuário venha a cadastrar. |
| **Nome** | *texto* | --- |
| **Origem_Tabela** | *enumeração {comercial, utrib_comercio_exterior, ambas, propria}* | Revisão 45 (documento 222; D-N588): De qual tabela oficial a sigla vem (D-N588: Q221-9): a tabela de unidades comerciais da NF-e (61 siglas), a uTrib de comércio exterior (13), as duas (6 siglas coincidem: DUZIA, KG, M2, M3, PARES e TON) ou uma unidade própria cadastrada pelo usuário. As duas tabelas não são fundidas: UNID e UN, LITRO e LT, METRO e M, GRAMAS e G, K e QUILAT, MWH e MWHORA são a mesma coisa com siglas diferentes, e a equivalência é decisão do usuário. |

*Revisão 45 --- campos novos: Origem_Tabela.*

Cad_Produto_Servico_Dimensao_Nivel

Define, por empresa, quais níveis de classificação existem (Classe,
Família, Desmembramento, Marca, ou outros nomeados pelo próprio cliente)
e sua hierarquia.

*Vigência: não --- a estrutura de níveis é configuração, não histórico
de valor.*

  ------------------ -------------------------------------- ----------------------------------------
  **Campo**          **Tipo lógico**                        **Descrição / regra**

  **ID_Nivel**       *identificador*                        ---

  **ID_Empresa**     *referência (Cad_Empresa)*             Cada empresa nomeia seus próprios níveis
                                                            --- não é uma lista fixa do sistema.

  **Nome_Nivel**     *texto*                                Ex.: \"Classe\", \"Família\",
                                                            \"Licenciamento\", \"Marca\".

  **ID_Nivel_Pai**   *referência                            Define a ordem hierárquica entre os
                     (Cad_Produto_Servico_Dimensao_Nivel,   níveis.
                     opcional)*                             
  ------------------ -------------------------------------- ----------------------------------------

Cad_Produto_Servico_Dimensao_Valor

O valor de um produto/serviço em cada nível de classificação --- é o que
alimenta tabela de preço, tabela de comissão e royalty com a mesma base.

*Vigência: sim --- um produto/serviço pode trocar de família ou marca ao
longo do tempo.*

  --------------------------- --------------------------------------- ---------------------------------------------
  **Campo**                   **Tipo lógico**                         **Descrição / regra**

  **ID_Valor**                *identificador*                         ---

  **ID_Valor_Versao**         *identificador da versão*               Chave primária da versão (tabela física
                                                                      Cad_Produto_Servico_Dimensao_Valor_Versao).
                                                                      ID_Valor é a identidade, única e referenciada
                                                                      pelas outras tabelas; cada versão guarda a
                                                                      sua janela de vigência --- Fase 0, seção 2.

  **ID_Produto_Servico**      *referência (Cad_Produto_Servico)*      ---

  **ID_Nivel**                *referência                             ---
                              (Cad_Produto_Servico_Dimensao_Nivel)*   

  **Valor**                   *texto*                                 Ex.: \"Executivos\" no nível Família.

  **Requer_Inspecao**         *booleano, opcional*                    O padrão herdado pelos produtos/serviços
                                                                      associados a este valor (ex.: uma família
                                                                      inteira que exige inspeção de qualidade na
                                                                      entrada) --- sobrescrito quando o produto
                                                                      específico tiver seu próprio Requer_Inspecao
                                                                      definido em Cad_Produto_Servico.

  **Requer_Inspecao_Saida**   *booleano, opcional*                    Adicionado nesta revisão (25), pedido pela
                                                                      especificação do módulo Fase 1 Expedição:
                                                                      mesmo padrão de herança de Requer_Inspecao
                                                                      acima, para o padrão de inspeção ANTES DO
                                                                      EMBARQUE --- sobrescrito quando o produto
                                                                      específico tiver seu próprio
                                                                      Requer_Inspecao_Saida definido em
                                                                      Cad_Produto_Servico.

  **Vigencia_Inicio**         *data*                                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                                  Último dia em que esta versão vale
                                                                      (inclusive). Sempre preenchida: 31/12/9999
                                                                      quando o fim é indefinido (versão vigente)
                                                                      --- convenção da Fase 0, seção 2.

  **Motivo_Vigencia**         *texto, opcional*                       Por que esta versão foi criada.
  --------------------------- --------------------------------------- ---------------------------------------------

Cad_Destinacao

Cadastro pré-registrado e parametrizável --- nunca dinâmico --- que
carrega, junto, o tratamento operacional (rota contábil/física) e o
tratamento fiscal (elegibilidade de crédito) de uma aquisição ou de um
entregável de projeto. Reaproveitado por Compras, Importação e Gestão de
Projetos.

*Vigência: sim --- é o mecanismo que resolve a mudança de finalidade
pós-fato (ex.: importação que muda de exportação futura para uso
doméstico): a mudança de Destinação de um item já registrado abre um
novo período de vigência, e essa própria transição é o gatilho para o
cálculo do custo de imposto e para os ajustes em Fiscal, Estoque e
Imobilizado.*

  -------------------------- ---------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**        **Descrição / regra**

  **ID_Destinacao**          *identificador*        ---

  **ID_Destinacao_Versao**   *identificador da      Chave primária da versão (tabela física
                             versão*                Cad_Destinacao_Versao). ID_Destinacao é
                                                    a identidade, única e referenciada pelas
                                                    outras tabelas; cada versão guarda a sua
                                                    janela de vigência --- Fase 0, seção 2.

  **Nome**                   *texto*                Ex.: \"Estoque --- revenda\",
                                                    \"Imobilizado --- obra em andamento\",
                                                    \"Despesa --- deslocamento\".

  **Rota_Operacional**       *enumeração {estoque,  Determina o roteamento contábil/físico.
                             producao, imobilizado, 
                             despesa}*              

  **ID_Conta_Contabil**      *referência            Conta padrão associada a esta
                             (Cad_Conta_Contabil,   Destinação.
                             opcional)*             

  **Regra_Credito_Fiscal**   *texto / referência    Elegibilidade de crédito por imposto
                             (Cad_Motor_Regra)*     (ICMS/PIS/COFINS/IPI); pode apontar para
                                                    uma regra do motor de regras em vez de
                                                    um valor fixo.

  **Vigencia_Inicio**        *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**           *data*                 Último dia em que esta versão vale
                                                    (inclusive). Sempre preenchida:
                                                    31/12/9999 quando o fim é indefinido
                                                    (versão vigente) --- convenção da Fase
                                                    0, seção 2.

  **Motivo_Vigencia**        *texto, opcional*      Por que esta versão foi criada.
  -------------------------- ---------------------- ----------------------------------------

REIDI, REPES e a destinação dos produtos e serviços (revisão 43)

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
    de destinação.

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
    fiscal da empresa não guarda mais REIDI e REPES; guarda só os
    regimes que são da empresa como um todo.

-   Nas vendas, o raciocínio é o mesmo, na linha: o cliente informa em
    que vai aplicar o item e qual habilitação vale. Alberto confirmou
    que Mov_Pedido_Venda_Item e Mov_Nota_Fiscal_Saida_Item ganham
    ID_Habilitacao (opcional), com o titular igual ao destinatário, para
    a nota poder citar a habilitação e suspender a contribuição.

Cad_Habilitacao_Regime_Especial

Nova na revisão 43 (Bloco 2). Ato de habilitação num regime especial
federal --- REIDI, REPES e os que vierem (Reporto, Recof, Padis, entre
outros), por domínio aberto. O REIDI é por projeto: cada projeto
aprovado é uma linha. O REPES é por pessoa jurídica. O participante é
apenas o titular do ato.

*Vigência: sim --- a habilitação tem início e fim. Para o REIDI, o
início é a data da habilitação e o fim vem dos 5 anos do art. 5º,
acrescidos do tempo entre a aprovação do projeto e a habilitação. Como a
reforma tributária extingue PIS/COFINS em 2027, o fim de cada
habilitação decide até quando o motor sugere a suspensão.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Habilitacao** | *identificador* | --- |
| **ID_Habilitacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Habilitacao_Regime_Especial_Versao). ID_Habilitacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Participante_Titular** | *referência (Cad_Participante)* | Pessoa jurídica titular do ato: a empresa própria, quando compra, ou o cliente, quando vende. Revisão 34 (documento 158, seção 5.5; D-N478): na habilitação de tipo `suframa_zfm_alc`, o titular é o contribuinte inscrito na Suframa, seja vendedor ou comprador. |
| **ID_Tipo_Regime_Especial** | *referência (Cad_Classe_Sistema, domínio = tipo_regime_especial_federal)* | REIDI, REPES e demais. |
| **Numero_Habilitacao** | *código (até 30)* | O número do ato da Receita Federal que concedeu a habilitação ou a co-habilitação. A nota cita esse número. Revisão 35 (documento 189, Q189-3; D-N513): na suspensão do IPI da IN RFB 2.324/2026, o número do ADE da pessoa jurídica preponderantemente exportadora (arts. 10 a 17), emitido para o CNPJ do estabelecimento matriz e válido para todos os estabelecimentos; na informação do fabricante preponderante (arts. 6º, 7º, 9º e 19), o número do recibo de entrega da informação à DRF ou Derat. Revisão 39 (documento 202, seção 5.3, Q202-9; D-N541): no regime automotivo (tipo regime_automotivo), o número é o do ato concessório, que vem do MDIC e não da Receita Federal. Revisão 40 (documento 206, seção 5.6; D-N548): nos tipos mover e autopecas_nao_produzidas, o número é o do ato do MDIC (ato do Secretário; habilitação no Siscomex). |
| **Tipo_Habilitacao** | *enumeração {habilitacao, co_habilitacao}* | Habilitação é do titular do projeto; co-habilitação é da empresa que executa a obra por empreitada contratada pelo titular (Decreto 6.144/2007, art. 5º, § 2º). |
| **ID_Habilitacao_Principal** | *referência (Cad_Habilitacao_Regime_Especial, opcional)* | Na co-habilitação, a habilitação do titular do projeto. Obrigatória quando Tipo_Habilitacao = co_habilitacao. |
| **ID_Contrato** | *referência (Cad_Gestao_Contrato, Fase 6, opcional)* | Na co-habilitação, o contrato de empreitada entre o titular e a executora. |
| **ID_Setor_Infraestrutura** | *referência (Cad_Classe_Sistema, domínio = setor_infraestrutura_reidi, opcional)* | O setor da obra, conforme a lei e o decreto. Domínio aberto, porque a lista muda por lei. Só para o REIDI. |
| **Situacao_Habilitacao** | *enumeração {ativa, suspensa, cancelada}* | Ativa é a única que aceita novas aquisições. Suspensa: os benefícios ficam suspensos para novas aquisições até a regularização. Cancelada: encerrada (a pedido ou de ofício). A mudança de situação abre nova linha de vigência. |
| **Percentual_Minimo_Exportacao** | *número, opcional* | Só para o REPES: o percentual mínimo de exportação da receita bruta anual. 50 na Lei 11.196/2005 e na Lei 15.504/2026; o Decreto 5.712/2006 ainda cita 80 e 60, de redações antigas. Revisão 35 (documento 189, Q189-3; D-N513): passa a valer também para a pessoa jurídica preponderantemente exportadora da IN RFB 2.324/2026 (exportação superior a 50% da receita bruta total do ano anterior, art. 12); os 60% de preponderância do art. 21 ficam como regra de texto. O valor continua parâmetro com vigência. |
| **Numero_Ato_Aprovacao** | *código (até 30), opcional* | Número da portaria do ministério que aprovou o projeto (REIDI), publicada no Diário Oficial. A nota cita esse número. |
| **Data_Aprovacao_Projeto** | *data, opcional* | Entra no cálculo do prazo: o período entre a aprovação do projeto e a habilitação é acrescido aos 5 anos (art. 5º). |
| **Data_Conclusao_Projeto** | *data, opcional* | Revisão 35 (documento 191, seção 5; D-N515: Q191-7): A conclusão do projeto: a prevista no ato de habilitação, atualizada pela real. O Motor avisa o prazo de 30 dias para pedir o cancelamento da habilitação ao REIDI depois do adimplemento (art. 3º do ADE de habilitação). O ERP não pede o cancelamento. |
| **Texto_Nota_Fiscal_Bens** | *texto, opcional* | A frase que o decreto manda constar na venda de bens. Fica no cadastro, e não no código, para acompanhar o regime. |
| **Texto_Nota_Fiscal_Servicos** | *texto, opcional* | A frase para a venda de serviços. |
| **Descricao_Projeto** | *texto, opcional* | Nome do projeto habilitado, o \"onde será aplicado\". |
| **Fundamento_Legal** | *texto, opcional* | Ex.: Lei 11.488/2007 e Decreto 6.144/2007, para o REIDI. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 34 --- campos alterados: ID_Participante_Titular.*

*Revisão 35 --- campos novos: Data_Conclusao_Projeto; campos alterados: Numero_Habilitacao, Percentual_Minimo_Exportacao.*

*Revisão 39 --- campos alterados: Numero_Habilitacao.*

*Revisão 40 --- campos alterados: Numero_Habilitacao.*

*A Destinação é de fato decidida por linha de pedido de compra (ou de
importação), nunca no cadastro do produto (que só carrega uma sugestão,
quando existir) nem no pedido como um todo --- mas essa entidade de
vínculo (Mov_Pedido_Item_Destinacao) pertence ao módulo de negócio que
define o pedido, não a este dicionário: foi especificada no módulo de
Compras (Fase 1), que é quem define Mov_Pedido_Item e sabe se o rateio
entre destinações é por quantidade, percentual ou valor.*

Cad_Produto_Servico_Transportadora

Adicionado nesta revisão, pedido pela especificação do módulo Fase 1 CRM
& Vendas: lista as transportadoras aptas/autorizadas a transportar um
produto específico (ex.: produto controlado que exige transportadora
credenciada) --- associação N:N, sem cadastro próprio para
\"transportadora\", que é só mais um papel de Cad_Participante.

*Vigência: sim --- um produto pode ganhar ou perder transportadoras
aptas ao longo do tempo.*

  ------------------------------------ ------------------------ ----------------------------------------
  **Campo**                            **Tipo lógico**          **Descrição / regra**

  **ID_Produto_Transportadora**        *identificador*          Adicionado na revisão 41 (chave primária
                                                                declarada). Único por
                                                                (ID_Produto_Servico,
                                                                ID_Participante_Transportadora,
                                                                Vigencia_Inicio).

  **ID_Produto_Servico**               *referência              ---
                                       (Cad_Produto_Servico)*   

  **ID_Participante_Transportadora**   *referência              A transportadora --- mesmo cadastro
                                       (Cad_Participante)*      único do Fase 0.

  **Vigencia_Inicio**                  *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                   Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente) --- convenção da Fase
                                                                0, seção 2.

  **Motivo_Vigencia**                  *texto, opcional*        Por que esta versão foi criada.
  ------------------------------------ ------------------------ ----------------------------------------

Cad_Condicao_Pagamento

Adicionado nesta revisão, pedido pela especificação dos módulos Fase 1
Compras e CRM & Vendas: um TEMPLATE de sugestão de parcelamento (ex.:
\"30/60/90\", \"à vista\", \"5 vezes\") --- nunca a fonte do valor real
de uma parcela numa transação específica, que sempre é um campo
explícito no pedido/cotação daquele módulo (fidelidade ao valor real,
mesmo princípio já usado em Valor_Total).

*Vigência: não --- é um cadastro de configuração, sem histórico de
vigência.*

  ----------------- ----------------- ----------------------------------------
  **Campo**         **Tipo lógico**   **Descrição / regra**

  **ID_Condicao**   *identificador*   ---

  **Descricao**     *texto*           Ex.: \"30/60/90\", \"à vista\",
                                      \"entrada + 2x\".
  ----------------- ----------------- ----------------------------------------

Cad_Condicao_Pagamento_Parcela

O detalhe do template --- quantas parcelas, em que proporção sugerida e
prazo. Percentual e Prazo_Dias são só o PONTO DE PARTIDA para
pré-popular as parcelas reais de uma transação --- nunca a fonte do
valor definitivo.

*Vigência: não --- vigência própria não se aplica; alterar o template
não afeta parcelamentos já negociados em transações anteriores, que já
congelaram seus próprios valores.*

  ------------------------- --------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**             **Descrição / regra**

  **ID_Parcela_Template**   *identificador*             ---

  **ID_Condicao**           *referência                 ---
                            (Cad_Condicao_Pagamento)*   

  **Numero_Parcela**        *número*                    ---

  **Percentual**            *número*                    Referência/sugestão --- a soma das
                                                        parcelas de uma condição fecha em 100%,
                                                        mas o valor real de cada parcela, numa
                                                        transação específica, é sempre um campo
                                                        explícito, não derivado deste
                                                        percentual.

  **Prazo_Dias**            *número*                    Dias a partir da data base (ex.: emissão
                                                        da nota) até o vencimento sugerido desta
                                                        parcela.
  ------------------------- --------------------------- ----------------------------------------

6\. Empresa, Grupo Econômico e Grupo Societário

Empresa é o tenant operacional --- a matriz, com seu próprio CNPJ,
Inscrição Estadual, Inscrição Municipal e endereço, tratada ela mesma
como um estabelecimento. Uma empresa pode ter N Filiais, cada uma com
sua própria CNPJ (compartilhando a raiz da matriz, com numeração de
ordem própria), Inscrição Estadual/Municipal e endereço --- é a Filial,
não a Empresa como um todo, que aparece nas tabelas de movimentação
(lote de lançamento, lançamento), porque é ela quem emite o documento
fiscal e possui as inscrições daquele endereço. Grupo Econômico reúne
participantes (para exposição de crédito); Grupo Societário reúne
empresas do próprio tenant (para consolidação e compartilhamento de
cadastro).

Cad_Junta_Comercial

Adicionado nesta revisão (29), pedido por Alberto (verificação de
NIRE/Junta Comercial): cadastro de referência das Juntas Comerciais
estaduais --- uma por UF (JUCESP, JUCERJ, entre outras) --- mesmo padrão
de código oficial não-texto-livre já usado para Cad_Estado.

*Vigência: não --- é um cadastro de referência estável; a Junta de uma
UF não muda, só o registro de qual estabelecimento está registrado em
qual Junta (Cad_Participante_Inscricao, Tipo_Inscricao = nire, seção 4
--- revisão 41).*

  ------------------------ ----------------- ----------------------------------------
  **Campo**                **Tipo lógico**   **Descrição / regra**

  **ID_Junta_Comercial**   *identificador*   ---

  **Sigla**                *texto*           Ex.: JUCESP, JUCERJ.

  **Nome**                 *texto*           ---

  **ID_Estado**            *referência       ---
                           (Cad_Estado)*     
  ------------------------ ----------------- ----------------------------------------

Cad_Empresa

A pessoa jurídica do grupo. Revisado na revisão 41 (decisão D-2 da
validação geral): a matriz e cada filial passam a ser, cada uma, um
Cad_Participante (Cad_Filial.ID_Participante), e CNPJ, razão social,
endereço e inscrições ficam uma única vez no participante --- o mesmo
usado quando a filial compra ou vende para outra empresa do grupo. Os
dados cadastrais oficiais da empresa são os do participante da filial
marcada como matriz (Cad_Filial.Indicador_Matriz). Aqui ficam só a
estrutura do grupo e os parâmetros do sistema.

*Vigência: sim --- a moeda funcional pode mudar em cenários excepcionais
(hiperinflação/redenominação); os parâmetros mudam por decisão da
empresa, valendo daqui para frente. Removido na revisão 41: CNPJ (passa
a ser o do participante da matriz).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Empresa** | *identificador* | Chave de negócio estável. |
| **ID_Empresa_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Empresa_Versao). ID_Empresa é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Nome_Empresa** | *texto* | Nome interno de exibição. A razão social oficial é a do participante da matriz. |
| **ID_Natureza_Juridica** | *referência (Cad_Natureza_Juridica, opcional)* | Adicionado nesta revisão (34), pedido por Alberto: natureza jurídica oficial da empresa, conforme a tabela CONCLA/IBGE --- opcional para não travar o cadastro de empresas já existentes sem essa informação preenchida. Campo simples, sem vigência própria: uma mudança de natureza jurídica (ex.: transformação societária) é tratada como atualização do cadastro, mesmo critério já usado para os demais campos simples de Cad_Empresa. |
| **ID_Moeda_Funcional** | *referência (Cad_Moeda)* | Moeda funcional da empresa --- usada para converter o valor de cada lançamento (Mov_Lancamento), de qualquer filial, da moeda de origem para a moeda funcional. |
| **Modo_Custo_Medio** | *enumeração {diario, mensal}* | Política de recálculo do custo médio de estoque --- decidida a nível de empresa (não de filial), pedida pela especificação do módulo Fase 1 Estoque. \"diario\": cada movimento recalcula o médio no momento, na sequência de data/hora. \"mensal\": o médio do período fica provisório até o fechamento, que apura o valor final e ajusta retroativamente as saídas do próprio período (ver módulo de Estoque, seção Custo Médio). |
| **Controla_Custo_Medio_Por_Lote** | *booleano* | Adicionado nesta revisão, pedido pela especificação do módulo Fase 1 Estoque: decide, a nível de empresa, se a apuração do custo médio desce também à granularidade de lote (Cad_Lote_Produto, Fase 1 --- Estoque) para produtos controlados, ou se permanece só por produto+filial mesmo quando o produto tem lote. Quando falso, Mov_Estoque_Custo_Medio.ID_Lote (Estoque, seção 7) fica sempre vazio, independente de o produto ter ou não controle de lote. |
| **Meses_Limite_Curto_Prazo** | *número* | Adicionado nesta revisão (39), pedido pela especificação do módulo Fase 2 Contas a Pagar/Receber (\"o numero de meses para passar do longo prazo para curto teria que ser um parametro por empresa\"): quantos meses até o vencimento um título de Contas a Pagar/Receber ainda é considerado Longo Prazo --- acima deste limite é Longo Prazo, dentro dele é Curto Prazo (ver módulo de Contas a Pagar/Receber, seção 8, ponto 9 da revisão geral). Decidido a nível de empresa, não de filial, mesmo critério já usado por Modo_Custo_Medio, acima. Valor sugerido na implantação: 12. |
| **Tipo_Pessoa** | *enumeração {juridica, fisica}* | Novo na revisão 3 (documento 37). Pessoa jurídica ou física; a empresa passa a aceitar produtor rural e outros declarantes pessoa física (Alberto, 05/10/2026). O CPF ou CNPJ continua no participante da matriz. |
| **Caepf** | *código (14), opcional* | Novo na revisão 3 (documento 37). CAEPF da pessoa física, para o LCDPR e a DCTFWeb de PF. |
| **Data_Obito** | *data, opcional* | Novo na revisão 3 (documento 37). Data do óbito do titular, que abre a situação especial de falecimento ou espólio. |
| **Data_Inicio_Atividade** | *data, opcional* | Novo na revisão 5 (documento 48, D-N113-B). Data de inscrição no CNPJ, que a nova redação do art. 2º da Resolução CGSN nº 190 define como data de início de atividade. Dela dependem a RBT12 proporcional, o sublimite do início de atividade, o fator "r" de 0,28 e o efeito da opção pelo regime regular de empresa nova (art. 40-D, §§ 3º e 4º). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 5 --- campos novos: Data_Inicio_Atividade.*

*Revisão 3 --- campos novos (documento 37): Tipo_Pessoa, Caepf, Data_Obito.*

*Cad_Empresa_Inscricao --- APOSENTADA na revisão 41 (decisão D-2 da
validação geral): a matriz e as filiais passam a ser participantes, e as
inscrições estadual e municipal e o NIRE vivem agora em
Cad_Participante_Inscricao, do participante da matriz (seção 4). Mantido
aqui só o registro histórico.*

*Cad_Empresa_Endereco --- APOSENTADA na revisão 41 (decisão D-2 da
validação geral): a matriz e as filiais passam a ser participantes, e o
endereço vive agora em Cad_Participante_Endereco, do participante da
matriz (seção 4). Mantido aqui só o registro histórico.*

Cad_Filial

O estabelecimento --- matriz ou filial. É a filial, não a empresa, que
as tabelas de movimentação referenciam: quem emite documento fiscal e
lança contabilmente é sempre um estabelecimento específico. Revisado na
revisão 41: CNPJ, razão social, endereço e inscrições vêm do
participante do estabelecimento (ID_Participante); Cad_Filial_Endereco e
Cad_Filial_Inscricao foram aposentadas.

*Vigência: sim --- um estabelecimento pode ser encerrado sem apagar o
histórico de lançamentos que ele originou. Removido na revisão 41: CNPJ
(passa a ser o do participante).*

  ---------------------------------- ----------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**               **Descrição / regra**

  **ID_Filial**                      *identificador*               Chave de negócio estável.

  **ID_Filial_Versao**               *identificador da versão*     Chave primária da versão (tabela física
                                                                   Cad_Filial_Versao). ID_Filial é a
                                                                   identidade, única e referenciada pelas
                                                                   outras tabelas; cada versão guarda a sua
                                                                   janela de vigência --- Fase 0, seção 2.

  **ID_Empresa**                     *referência (Cad_Empresa) --- Empresa à qual este estabelecimento
                                     identidade*                   pertence.

  **ID_Participante**                *referência                   Adicionado na revisão 41: o próprio
                                     (Cad_Participante) ---        estabelecimento como participante
                                     identidade*                   (Cad_Participante_Classe =
                                                                   estabelecimento_proprio). CNPJ
                                                                   (Documento_Principal), razão social,
                                                                   endereço (Cad_Participante_Endereco) e
                                                                   inscrições (Cad_Participante_Inscricao)
                                                                   vêm daqui.

  **Indicador_Matriz**               *booleano*                    Adicionado na revisão 41: exatamente um
                                                                   estabelecimento por empresa com
                                                                   verdadeiro.

  **Nome_Filial**                    *texto*                       Nome interno de exibição.

  **ID_Categoria_Sindical_Padrao**   *referência                   Adicionado nesta revisão (32), pedido
                                     (Cad_Rh_Categoria_Sindical,   pela especificação do módulo Fase 5
                                     Fase 5 --- Folha & RH,        Folha & RH (dissídio coletivo, seção 16
                                     opcional)*                    daquele módulo): o enquadramento
                                                                   sindical padrão dos vínculos desta
                                                                   filial --- explica por que uma filial em
                                                                   São Paulo e outra no Rio de Janeiro
                                                                   podem ter dissídios diferentes
                                                                   (sindicato de base territorial
                                                                   distinta), confirmado por Alberto. Pode
                                                                   ser sobrescrito por cargo
                                                                   (Cad_Rh_Cargo.ID_Categoria_Sindical,
                                                                   Fase 5 --- seção 2), mesmo princípio
                                                                   \"mais específico vence o mais
                                                                   genérico\" já usado no Motor de Regras
                                                                   (seção 8).

  **Vigencia_Inicio**                *data*                        Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                        Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente) --- convenção da Fase
                                                                   0, seção 2.

  **Motivo_Vigencia**                *texto, opcional*             Por que esta versão foi criada.
  ---------------------------------- ----------------------------- ----------------------------------------

*Cad_Filial_Inscricao --- APOSENTADA na revisão 41 (decisão D-2 da
validação geral): a matriz e as filiais passam a ser participantes, e as
inscrições estadual e municipal e o NIRE vivem agora em
Cad_Participante_Inscricao, do participante do estabelecimento (seção
4). Mantido aqui só o registro histórico.*

*Cad_Filial_Endereco --- APOSENTADA na revisão 41 (decisão D-2 da
validação geral): a matriz e as filiais passam a ser participantes, e o
endereço vive agora em Cad_Participante_Endereco, do participante do
estabelecimento (seção 4). Mantido aqui só o registro histórico.*

Cad_CNAE

Adicionado na revisão 29, pedido por Alberto (verificação da pesquisa
anual do IBGE --- PAS/PAC/PIA/PAIC): cadastro oficial da Classificação
Nacional de Atividades Econômicas, mesmo padrão de código oficial com
vigência já usado para Cad_NCM.

*Vigência: sim --- nome ou descrição mudam em nova versão; código novo é
sempre registro novo, ligado por sucessão (seção 2.3).*

  --------------------- ----------------- ----------------------------------------
  **Campo**             **Tipo lógico**   **Descrição / regra**

  **ID_CNAE**           *identificador*   ---

  **ID_CNAE_Versao**    *identificador da Chave primária da versão (tabela física
                        versão*           Cad_CNAE_Versao). ID_CNAE é a
                                          identidade, única e referenciada pelas
                                          outras tabelas; cada versão guarda a sua
                                          janela de vigência --- Fase 0, seção 2.

  **Codigo_CNAE**       *código (7) ---   O código de 7 dígitos da Subclasse
                        identidade*       (CNAE-Fiscal), nível de maior detalhe da
                                          estrutura oficial do IBGE/CONCLA.

  **Descricao**         *texto*           ---

  **Secao**             *texto*           Adicionado na revisão 40, pedido por
                                          Alberto: a Seção da estrutura oficial do
                                          IBGE/CONCLA (letra + nome, ex.: \"C ---
                                          Indústrias de Transformação\") --- nível
                                          de agrupamento mais alto da hierarquia
                                          (Seção \> Divisão \> Grupo \> Classe \>
                                          Subclasse), mesmo padrão do campo Grupo
                                          já usado em Cad_Natureza_Juridica. Usado
                                          em relatórios setoriais
                                          (PIA/PAS/PAC/PAIC).

  **Vigencia_Inicio**   *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*            Último dia em que esta versão vale
                                          (inclusive). Sempre preenchida:
                                          31/12/9999 quando o fim é indefinido
                                          (versão vigente) --- convenção da Fase
                                          0, seção 2.

  **Motivo_Vigencia**   *texto, opcional* Por que esta versão foi criada.
  --------------------- ----------------- ----------------------------------------

Cad_CNAE_Sucessao

Liga um CNAE encerrado ao(s) que o sucederam --- registro novo sempre
que o código muda (seção 2.3). Usada na migração assistida das
atividades da filial.

*Vigência: não --- registra um evento.*

  ---------------------- ------------------ ----------------------------------------
  **Campo**              **Tipo lógico**    **Descrição / regra**

  **ID_CNAE_Sucessao**   *identificador*    ---

  **ID_CNAE_Origem**     *referência        O CNAE encerrado.
                         (Cad_CNAE)*        

  **ID_CNAE_Sucessor**   *referência        Um dos CNAEs que o sucederam.
                         (Cad_CNAE)*        

  **Data_Sucessao**      *data*             Primeiro dia do sucessor.

  **Tipo**               *enumeração        novo_codigo: o mesmo item passou a ter
                         {desmembramento,   outro código na tabela oficial ---
                         fusao,             sucessão 1 para 1, migração proposta
                         incorporacao,      automaticamente.
                         novo_codigo}*      

  **Observacao**         *texto, opcional*  Ato ou tabela oficial de origem.
  ---------------------- ------------------ ----------------------------------------

Cad_Filial_Atividade

Adicionado nesta revisão (29): a atividade econômica (CNAE) de uma
filial --- a PIA (Pesquisa Industrial Anual do IBGE) exige essa
classificação no nível da unidade local, não só da empresa como um todo.
Uma filial tem um CNAE principal e pode ter vários secundários ---
confirmado por Alberto.

*Vigência: sim --- a atividade principal/secundária de uma filial pode
mudar ao longo do tempo, sem apagar o histórico do que já foi
declarado.*

  ------------------------- ----------------- ----------------------------------------
  **Campo**                 **Tipo lógico**   **Descrição / regra**

  **ID_Filial_Atividade**   *identificador*   ---

  **ID_Filial**             *referência       ---
                            (Cad_Filial)*     

  **ID_CNAE**               *referência       ---
                            (Cad_CNAE)*       

  **Principal**             *booleano*        Verdadeiro para no máximo uma linha por
                                              filial --- as demais são atividades
                                              secundárias.

  **Vigencia_Inicio**       *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*            Último dia em que esta versão vale
                                              (inclusive). Sempre preenchida:
                                              31/12/9999 quando o fim é indefinido
                                              (versão vigente) --- convenção da Fase
                                              0, seção 2.

  **Motivo_Vigencia**       *texto, opcional* Por que esta versão foi criada.
  ------------------------- ----------------- ----------------------------------------

Cad_Empresa_Responsavel

Adicionado nesta revisão (29), pedido por Alberto: quem pode assinar
pela empresa (responsável legal/procurador) e quem assina a escrituração
contábil/fiscal perante o CRC (contador) --- unificados nesta entidade,
já que a forma é a mesma (pessoa vinculada à empresa, com vigência),
mudando só um campo específico do contador.

*Vigência: sim --- confirmado por Alberto: \"na vida da empresa não são
estáticos\". Procuração/termo de responsabilidade anexados via GED
(Cad_Documento_Vinculo, seção 11).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Responsavel** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Filial** | *referência (Cad_Filial, opcional)* | Mesmo princípio \"específico vence o genérico\" já usado no Motor de Regras (seção 8): vazio, vale para a empresa toda (matriz e demais filiais sem override); preenchido, é específico daquela filial e prevalece --- cobre o caso de escrituração descentralizada, sem forçar duplicação quando é tudo centralizado na matriz (caso mais comum, segundo Alberto). |
| **ID_Participante** | *referência (Cad_Participante)* | A pessoa (ou escritório de contabilidade, quando PJ) que exerce este papel. |
| **Tipo_Papel** | *enumeração {responsavel_legal, procurador, contador, auditor_independente, encarregado_dados}* | --- Revisão 43 (Bloco 2): auditor_independente acrescentado --- obrigatório na ECD de sociedade de grande porte (registro J930). Revisão 45: encarregado_dados acrescentado --- o encarregado pelo tratamento de dados pessoais (LGPD art. 41; Resolução CD/ANPD 18/2024); a identidade e o contato dele saem do participante. |
| **ID_Participante_Escritorio** | *referência (Cad_Participante, opcional)* | Novo na revisão 3 (documento 44). Escritório de contabilidade (pessoa jurídica) responsável, para o 0100. |
| **Vigencia_Inicio** | *data* | Início do papel. Renomeado na revisão 41 (antes Data_Inicio). |
| **Vigencia_Fim** | *data* | Renomeado na revisão 41 (antes Data_Fim); 31/12/9999 enquanto vigente. Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **ID_Qualificacao_Assinante** | *referência (Cad_Classe_Sistema, domínio = qualificacao_assinante, opcional)* | Adicionado na revisão 43 (Bloco 2). Ex.: 203 diretor, 205 administrador, 309 procurador, 900 contador, 920 auditor independente. |
| **ID_Estado_Crc** | *referência (Cad_Estado, opcional)* | Adicionado na revisão 43 (Bloco 2). UF do CRC --- só para contador. |
| **Numero_Sequencial_Crc** | *código (até 12), opcional* | Adicionado na revisão 43 (Bloco 2). Número sequencial da certidão de regularidade profissional. |
| **Data_Validade_Crc** | *data, opcional* | Adicionado na revisão 43 (Bloco 2). Validade da certidão. |
| **Indicador_Responsavel_Legal** | *booleano* | Adicionado na revisão 43 (Bloco 2). |
| **ID_Ato_Societario** | *referência (Mov_Ato_Societario, opcional)* | Adicionado na revisão 45 (Bloco 3). O ato que nomeou o administrador ou o procurador (Fase 8 --- Jurídico, seção 7). |
| **ID_Procuracao** | *referência (Cad_Procuracao, opcional)* | Adicionado na revisão 45 (Bloco 3). A procuração que dá os poderes, quando Tipo_Papel = procurador (Fase 8 --- Jurídico, seção 13). |
| **Codigo_Cvm_Auditor** | *código (até 20), opcional* | Revisão 34 (documento 183, seção 4.1; D-N495): Revisão 34 (documento 183, seção 4.1): J935. Só com `Tipo_Papel` = auditor_independente. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 44): ID_Participante_Escritorio.*

*Revisão 34 --- campos novos: Codigo_Cvm_Auditor.*

Cad_Empresa_Socio

Adicionado nesta revisão (29): o quadro societário --- atributos
próprios (percentual de participação, se é administrador) que não cabem
em Cad_Empresa_Responsavel, por isso entidade separada. Sem ID_Filial
--- participação societária é sempre da empresa como um todo, nunca por
filial.

*Vigência: sim --- composição societária muda ao longo do tempo
(contrato social se altera, sócio entra/sai); contrato social em si já é
coberto pelo GED em Cad_Participante (revisão 28) --- aqui é a estrutura
tabular de quem é sócio e com que percentual, não o documento.*

  ----------------------------------------- ---------------------- ----------------------------------------
  **Campo**                                 **Tipo lógico**        **Descrição / regra**

  **ID_Socio**                              *identificador*        ---

  **ID_Empresa**                            *referência            ---
                                            (Cad_Empresa)*         

  **ID_Participante**                       *referência            ---
                                            (Cad_Participante)*    

  **Percentual_Participacao**               *número*               ---

  **Tipo_Socio**                            *enumeração            ---
                                            {administrador,        
                                            nao_administrador}*    

  **Vigencia_Inicio**                       *data*                 Início do papel. Renomeado na revisão 41
                                                                   (antes Data_Entrada).

  **Vigencia_Fim**                          *data*                 Renomeado na revisão 41 (antes
                                                                   Data_Saida); 31/12/9999 enquanto
                                                                   vigente. Sempre preenchida: 31/12/9999
                                                                   quando o fim é indefinido (versão
                                                                   vigente) --- convenção da Fase 0, seção
                                                                   2.

  **ID_Qualificacao_Socio**                 *referência            Adicionado na revisão 43 (Bloco 2).
                                            (Cad_Classe_Sistema,   Tabela de qualificação do QSA da
                                            domínio =              Receita.
                                            qualificacao_socio,    
                                            opcional)*             

  **Percentual_Capital_Votante**            *número, opcional*     Adicionado na revisão 43 (Bloco 2).
                                                                   Separado do percentual do capital total
                                                                   (Percentual_Participacao, que já
                                                                   existe).

  **ID_Participante_Representante_Legal**   *referência            Adicionado na revisão 43 (Bloco 2).
                                            (Cad_Participante,     Sócio estrangeiro ou menor.
                                            opcional)*             

  **ID_Qualificacao_Representante**         *referência            Adicionado na revisão 43 (Bloco 2).
                                            (Cad_Classe_Sistema,   Qualificação do representante.
                                            domínio =              
                                            qualificacao_socio,    
                                            opcional)*             

  **ID_Ato_Societario**                     *referência            Adicionado na revisão 45 (Bloco 3). O
                                            (Mov_Ato_Societario,   ato societário que admitiu o sócio ou
                                            opcional)*             alterou a participação (Fase 8 ---
                                                                   Jurídico, seção 7).

  **Motivo_Vigencia**                       *texto, opcional*      Por que esta versão foi criada.
  ----------------------------------------- ---------------------- ----------------------------------------

Os valores pagos a cada sócio no ano (pró-labore, lucros e dividendos,
juros sobre capital próprio e IR retido) não são gravados: são derivados
da folha, da distribuição de lucros (Bloco 3) e de Mov_Titulo_Retencao.

Cad_Grupo_Economico

Conjunto de participantes (clientes/fornecedores) tratados como um único
bloco de exposição de crédito.

*Vigência: não.*

  ------------------------ ----------------- ----------------------------------------
  **Campo**                **Tipo lógico**   **Descrição / regra**

  **ID_Grupo_Economico**   *identificador*   ---

  **Nome**                 *texto*           ---

  **Limite_Credito**       *número,          Adicionado nesta revisão (16), pedido
                           opcional*         pela especificação do módulo Fase 2
                                             Contas a Pagar/Receber: quando
                                             preenchido, substitui a soma dos limites
                                             individuais
                                             (Cad_Participante.Limite_Credito) dos
                                             membros do grupo --- o teto passa a ser
                                             consolidado no grupo, não por CNPJ. O
                                             bloqueio por inadimplência que essa
                                             exposição dispara aplica-se ao grupo
                                             inteiro (todos os membros), não apenas
                                             ao CNPJ em atraso --- decisão interna de
                                             gestão de risco da Mlegate, que não
                                             exige consentimento prévio do cliente.
  ------------------------ ----------------- ----------------------------------------

Cad_Grupo_Economico_Membro

Associação entre um participante e o Grupo Econômico ao qual pertence.

*Vigência: sim --- um participante pode entrar ou sair de um grupo
econômico ao longo do tempo.*

  ------------------------------- ------------------------ ----------------------------------------
  **Campo**                       **Tipo lógico**          **Descrição / regra**

  **ID_Grupo_Economico_Membro**   *identificador*          Adicionado na revisão 41 (chave primária
                                                           declarada). Único por
                                                           (ID_Grupo_Economico, ID_Participante,
                                                           Vigencia_Inicio).

  **ID_Grupo_Economico**          *referência              ---
                                  (Cad_Grupo_Economico)*   

  **ID_Participante**             *referência              Um participante com N CNPJs entra uma
                                  (Cad_Participante)*      vez por CNPJ/participante.

  **Vigencia_Inicio**             *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                   Último dia em que esta versão vale
                                                           (inclusive). Sempre preenchida:
                                                           31/12/9999 quando o fim é indefinido
                                                           (versão vigente) --- convenção da Fase
                                                           0, seção 2.

  **Motivo_Vigencia**             *texto, opcional*        Por que esta versão foi criada.
  ------------------------------- ------------------------ ----------------------------------------

Cad_Grupo_Societario

Conjunto de empresas (CNPJs do próprio tenant) que usam o sistema e
podem consolidar ou compartilhar dados entre si.

*Vigência: não.*

  ------------------------- ----------------- ----------------------------------------
  **Campo**                 **Tipo lógico**   **Descrição / regra**

  **ID_Grupo_Societario**   *identificador*   ---

  **Nome**                  *texto*           ---
  ------------------------- ----------------- ----------------------------------------

Cad_Grupo_Societario_Membro

Associação entre uma empresa do tenant e o Grupo Societário ao qual
pertence.

*Vigência: sim.*

  -------------------------------- ------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**           **Descrição / regra**

  **ID_Grupo_Societario_Membro**   *identificador*           Adicionado na revisão 41 (chave primária
                                                             declarada). Único por
                                                             (ID_Grupo_Societario, ID_Empresa,
                                                             Vigencia_Inicio).

  **ID_Grupo_Societario**          *referência               ---
                                   (Cad_Grupo_Societario)*   

  **ID_Empresa**                   *referência               ---
                                   (Cad_Empresa)*            

  **Vigencia_Inicio**              *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                    Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente) --- convenção da Fase
                                                             0, seção 2.

  **Motivo_Vigencia**              *texto, opcional*         Por que esta versão foi criada.
  -------------------------------- ------------------------- ----------------------------------------

Cad_Grupo_Societario_Cadastro_Compartilhado

Registra, por Grupo Societário, qual POLÍTICA de compartilhamento vale
para cada tipo de cadastro --- no todo ou em parte --- em vez de assumir
um cadastro por empresa. Exemplo direto: plano de contas único para todo
o grupo. Esta tabela é a política declarada; quem concretiza essa
política --- por exemplo, qual empresa efetivamente usa qual plano de
contas ou qual dimensão contábil --- são as tabelas de associação de
cada cadastro (Cad_Plano_de_Contas_Empresa,
Cad_Dimensao_Contabil_Empresa, seção 10).

*Vigência: sim --- uma empresa pode passar a compartilhar um cadastro
que antes mantinha próprio, ou o contrário.*

  ------------------------- ------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**           **Descrição / regra**

  **ID_Compartilhamento**   *identificador*           ---

  **ID_Grupo_Societario**   *referência               ---
                            (Cad_Grupo_Societario)*   

  **Tipo_Cadastro**         *enumeração               Extensível --- qualquer cadastro pode,
                            {plano_de_contas,         em tese, ser compartilhado.
                            dimensao_contabil,        
                            tabela_de_preco,          
                            motor_regra, outro}*      

  **Modo**                  *enumeração               Confirma que o compartilhamento não é
                            {compartilhado_total,     tudo-ou-nada.
                            compartilhado_parcial,    
                            proprio_por_empresa}*     

  **Escopo_Parcial**        *texto (opcional)*        Quando Modo = compartilhado_parcial,
                                                      descreve o recorte compartilhado (ex.:
                                                      só contas de nível sintético).

  **Vigencia_Inicio**       *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                    Último dia em que esta versão vale
                                                      (inclusive). Sempre preenchida:
                                                      31/12/9999 quando o fim é indefinido
                                                      (versão vigente) --- convenção da Fase
                                                      0, seção 2.

  **Motivo_Vigencia**       *texto, opcional*         Por que esta versão foi criada.
  ------------------------- ------------------------- ----------------------------------------

7\. Pré-cadastro

Padrão reaproveitado por CRM (lead comercial) e Recrutamento
(candidato): um relacionamento ainda especulativo fica fora do cadastro
único, e só é promovido a Participante quando o negócio fecha ou a
contratação se efetiva --- para não contaminar a base definitiva com
relações que nunca se concretizam.

Cad_Pre_Cadastro

Registro especulativo --- lead comercial ou candidato a emprego ---
antes de virar Participante. Para o candidato (Origem=rh_candidato),
ganhou nesta revisão (31) os campos de retenção de dados pessoais
exigidos pela LGPD (Lei 13.709/2018), pedidos pela especificação do
processo de Recrutamento e Seleção (Fase 5 --- Folha & RH, seção 2).

*Vigência: não --- é um registro de estágio; vigência relevante nasce só
depois de convertido em Participante.*

  ---------------------------------- ------------------- ------------------------------------------------------
  **Campo**                          **Tipo lógico**     **Descrição / regra**

  **ID_Pre_Cadastro**                *identificador*     ---

  **Origem**                         *enumeração         ---
                                     {crm_lead,          
                                     rh_candidato}*      

  **Nome**                           *texto*             Revisão 45 (Bloco 3): o antigo Dados_Basicos, campo
                                                         composto (\"texto / estrutura\"), foi desmembrado. O
                                                         nome --- o mínimo para qualificar, sem a robustez do
                                                         cadastro único.

  **Documento_Principal**            *código (até 20),   Revisão 45: o documento, se houver (CPF ou CNPJ). Dado
                                     opcional*           pessoal; entra no catálogo de tratamentos da LGPD
                                                         (Fase 8 --- Jurídico, seção 10).

  **Email_Contato**                  *texto, opcional*   Revisão 45: e-mail para contato.

  **Telefone_Contato**               *texto, opcional*   Revisão 45: telefone para contato.

  **Status**                         *enumeração         ---
                                     {em_qualificacao,   
                                     convertido,         
                                     descartado}*        

  **Consentimento_Banco_Talentos**   *booleano ---       Revisão 45: passa a ser calculado a partir de
                                     calculado e         Mov_Lgpd_Consentimento (consentimento vigente, não
                                     armazenado*         revogado) --- a fonte é a Fase 8 --- Jurídico, seção
                                                         10, e o valor é armazenado aqui só para consulta
                                                         rápida. Adicionado na revisão 31, só relevante para
                                                         Origem=rh_candidato. Alberto foi explícito: o
                                                         currículo/dados do candidato só podem ser mantidos
                                                         além do processo seletivo específico COM o
                                                         consentimento explícito do candidato --- sem
                                                         consentimento, o dado é eliminado. Não existe mais uma
                                                         segunda base legal alternativa para reter sem
                                                         consentir (ex.: \"execução de procedimentos
                                                         preliminares\"): essa base legal continua cobrindo o
                                                         processamento ENQUANTO o processo seletivo está em
                                                         andamento (Mov_Rh_Vaga_Candidato ainda aberto), mas
                                                         não sustenta, sozinha, a permanência no banco de
                                                         talentos depois de encerrado.

  **Data_Consentimento**             *data, opcional --- Revisão 45: calculada a partir de
                                     calculada e         Mov_Lgpd_Consentimento (Fase 8 --- Jurídico, seção
                                     armazenada*         10). Adicionado na revisão 31. Preenchida somente
                                                         quando Consentimento_Banco_Talentos=verdadeiro --- a
                                                         partir dela se calcula Data_Descarte_Previsto, abaixo.

  **Data_Descarte_Previsto**         *data, opcional --- Adicionado nesta revisão (31), mesmo padrão
                                     calculada e         \"calculado uma vez, armazenado\" já usado em
                                     armazenada*         Mov_Rh_Banco_Horas_Movimento.Data_Limite_Compensacao
                                                         (Fase 5 --- Folha & RH): quando há consentimento,
                                                         Data_Consentimento +
                                                         Cad_Rh_Politica_Retencao_Candidato.Meses_Retencao
                                                         (parâmetro da empresa vigente na data do
                                                         consentimento). Quando NÃO há consentimento (ou ele
                                                         nunca foi obtido), este campo fica vazio --- o
                                                         descarte/anonimização, nesse caso, é disparado pelo
                                                         EVENTO de encerramento de todo processo seletivo em
                                                         aberto para o candidato (reprovação na etapa final, ou
                                                         vaga preenchida por outro), não por uma data agendada,
                                                         já que sem consentimento não há retenção prospectiva
                                                         de banco de talentos a projetar.
  ---------------------------------- ------------------- ------------------------------------------------------

Mov_Pre_Cadastro_Conversao

Registra o EVENTO de promoção de um pré-cadastro a Participante,
preservando o histórico da qualificação (para RH, inclui o histórico de
entrevistas e avaliações tipificadas, que passam a compor a Ficha do
Colaborador). É movimentação --- um evento pontual --- não cadastro.

*Vigência: não.*

  ----------------------- ------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**           **Descrição / regra**

  **ID_Pre_Cadastro**     *referência               ---
                          (Cad_Pre_Cadastro) ---    
                          chave primária (um        
                          pré-cadastro converte uma 
                          única vez)*               

  **ID_Participante**     *referência               ---
                          (Cad_Participante, nulo   
                          até a conversão)*         

  **Data_Conversao**      *data*                    ---

  **ID_Vaga_Candidato**   *referência               Adicionado nesta revisão (31), pedido
                          (Mov_Rh_Vaga_Candidato,   pela especificação do processo de
                          Fase 5 --- Folha & RH,    Recrutamento e Seleção: rastreia, quando
                          opcional)*                aplicável, qual candidatura a uma vaga
                                                    originou esta conversão --- vazio para
                                                    contratação direta (sem processo
                                                    seletivo formal), preenchido quando a
                                                    admissão veio de um processo (qualquer
                                                    Tipo_Vinculo, inclusive pro_labore, já
                                                    que vaga/seleção é sempre opcional e
                                                    independente do tipo de vínculo).
  ----------------------- ------------------------- ----------------------------------------

8\. Motor de regras

Uma única estrutura de dados reaproveitada por esquema de nota fiscal,
tabela de preço, tabela de comissão, royalty de licenciamento e, agora,
também pela decisão fiscal do IBS/CBS por transação --- critérios
armazenados como linhas, não como colunas fixas, para que uma nova área
de negócio nunca exija alterar o schema. O mesmo
específico-vence-o-genérico e o mesmo \"motivo sempre exibido\" valem em
qualquer área de negócio.

Cad_Motor_Regra

Uma regra de classificação ou de cálculo, em qualquer área de negócio. O
antigo campo \"contexto\" foi renomeado para \"Área de Negócio\" (nome
confirmado por Alberto), e passou a usar o cadastro genérico de classes
de sistema em vez de uma enumeração fixa.

*Vigência: sim --- histórico de regra auditável, incluindo mudança de
prioridade ou de critério ao longo do tempo.*

  --------------------- ---------------------- ----------------------------------------
  **Campo**             **Tipo lógico**        **Descrição / regra**

  **ID_Regra**          *identificador*        ---

  **ID_Regra_Versao**   *identificador da      Chave primária da versão (tabela física
                        versão*                Cad_Motor_Regra_Versao). ID_Regra é a
                                               identidade, única e referenciada pelas
                                               outras tabelas; cada versão guarda a sua
                                               janela de vigência --- Fase 0, seção 2.

  **ID_Area_Negocio**   *referência            Ex.: nota fiscal, tabela de preço,
                        (Cad_Classe_Sistema,   tabela de comissão, royalty, tributação
                        domínio =              de serviço (IBS/CBS) --- extensível sem
                        area_negocio_regra)*   alterar estrutura, uma nova área de
                                               negócio é só uma linha nova no domínio.

  **Prioridade**        *número*               Regra mais específica vence a mais
                                               genérica --- prioridade explícita, não
                                               implícita pela ordem de cadastro.

  **Descricao**         *texto*                ---

  **Motivo**            *texto*                Por que esta regra existe --- exibido
                                               sempre que ela é aplicada.

  **Vigencia_Inicio**   *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*                 Último dia em que esta versão vale
                                               (inclusive). Sempre preenchida:
                                               31/12/9999 quando o fim é indefinido
                                               (versão vigente) --- convenção da Fase
                                               0, seção 2.

  **Motivo_Vigencia**   *texto, opcional*      Por que esta versão foi criada.
  --------------------- ---------------------- ----------------------------------------

Cad_Motor_Regra_Criterio

Um critério de correspondência de uma regra --- uma regra pode ter N
critérios combinados. Os critérios \"cliente\" e \"grupo_cliente\" já
cobrem, sem mudança estrutural, o caso de CST/cClassTrib do serviço
variar conforme o tomador. Também ganhou a capacidade de cruzar
diretamente com um cadastro de alíquotas, para regras cujo critério de
fato é uma alíquota de imposto.

*Vigência: não --- critério herda a vigência da regra à qual pertence.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Criterio** | *identificador* | --- |
| **ID_Regra** | *referência (Cad_Motor_Regra)* | --- |
| **ID_Campo_Criterio** | *referência (Cad_Classe_Sistema, domínio = campo_criterio_regra)* | Substitui o antigo Campo (enumeração fixa) na revisão 43 (Bloco 2): domínio aberto, com os valores que eram da enumeração (fornecedor, produto_servico, cfop, ncm, nbs, camada_tributaria, cliente, grupo_cliente, classe_produto, familia_produto, licenciamento_produto, marca, papel_comissionado, canal_origem, aliquota, verba_rh, departamento, natureza_titulo_folha, outro) e os novos campos fiscais --- UF de origem e de destino (a de destino é a do local da operação, e não a do cadastro do comprador), município do local da operação e regra do local aplicada, regime do emitente e do destinatário, tipo de operação, consumidor final, origem da mercadoria, CEST, incidência de PIS/COFINS, excesso de sublimite, regime de apuração do ICMS, UF do estabelecimento, destinação e habilitação em regime especial (REIDI, REPES). Histórico do campo anterior: \"licenciamento_produto\" foi adicionado na revisão 12, pedido pela especificação do módulo Fase 1 CRM & Vendas: junto com classe_produto/familia_produto/marca, fecha as quatro dimensões de produto citadas no Documento Analítico para tabela de preço, tabela de comissão e royalty --- todas já cruzáveis com Cad_Produto_Servico_Dimensao_Valor (seção 7), sem exigir campo fixo novo por dimensão. \"papel_comissionado\" foi adicionado na revisão 13, também pedido por CRM & Vendas: resolve o percentual de comissão de cada papel de uma escada por regras separadas, em vez de um único percentual. O valor comparado (Valor, abaixo) é sempre um dos cargos cadastrados no domínio cargo_comercial (Cad_Classe_Sistema) --- nesta revisão (14), esse domínio deixou de assumir implicitamente só três papéis fixos (vendedor/supervisor/gerente): a hierarquia é aberta, com quantos níveis a Mlegate cadastrar (ver Cad_Participante_Historico_Hierarquia_Comercial, seção 4), e cada nível pode ter sua própria regra de percentual aqui. \"canal_origem\" foi adicionado na revisão 15, também pedido por CRM & Vendas: permite uma regra de comissão (ou de preço) diferente conforme a cotação tenha nascido de atendimento por vendedor ou de autoatendimento pelo Portal do Cliente --- mesma estrutura genérica, sem tabela nova, o canal é só mais uma dimensão possível de critério. \"verba_rh\" e \"departamento\" foram adicionados nesta revisão (28), pedidos pela especificação do módulo Fase 5 Folha & RH: resolvem a conta contábil de destino de cada verba de folha --- o mesmo específico-vence-o-genérico já usado em CRM & Vendas decide, por Prioridade, entre uma regra genérica por verba e uma regra mais específica por verba+departamento, sem exigir uma chave composta fixa (verba_rh isolado, ou verba_rh + departamento combinados por N critérios na mesma Cad_Motor_Regra, cobrem os dois casos que Alberto descreveu). Revisão 63 (documento 259; Q259-16 c, D-N718): valor novo `dimensao_contabil` (Carga63), com `ID_Dimensao`: a dimensão contábil como chave da regra. |
| **Operador** | *enumeração {igual, diferente, contem, em_lista, faixa}* | --- |
| **Valor** | *texto* | Usado quando o critério não depende de alíquota --- mantido para os demais campos. |
| **ID_Aliquota** | *referência (Cad_Aliquota, opcional)* | Preenchido quando Campo = aliquota: aponta para a alíquota específica usada neste critério, em vez de um percentual solto digitado aqui. |
| **Descricao_Cruzamento** | *texto (opcional)* | Explica qual é essa alíquota e por que ela se aplica neste critério --- ex.: \"alíquota de ICMS interestadual vigente para o par UF origem/UF destino da operação\". |
| **ID_Dimensao** | *referência (Cad_Dimensao_Contabil), opcional* | Revisão 63 (documento 259; Q259-16 c, D-N718): Preenchido quando o critério é `dimensao_contabil` (valor novo do domínio `campo_criterio_regra`, na Carga63): qual dimensão (centro de custo, unidade de negócio, projeto ou outra) é a chave; o `Valor` guarda o `Codigo` do valor da dimensão (`Cad_Dimensao_Contabil_Valor`) e o `Operador` o compara. Vazio nos demais critérios. Permite à **conta de resultado** depender de **verba + centro de custo** (ou unidade de negócio) sem a conta de ativo ou passivo do mesmo lançamento depender dela (R25 do documento 259). |
| **ID_Parametro** | *referência (Cad_Classe_Sistema, domínio = parametro_vigente), opcional* | Revisão 68 (documento 276, seção 3.1; D-N752 e D-N754): **alternativo ao `Valor` em texto**. Quando preenchido, o valor de comparação **vem do parâmetro vigente** em `Cad_Parametro_Vigente` (e a lista, das linhas do mesmo parâmetro, uma por `Chave`), lido **na data de referência do fato, nunca na de hoje**. Assim a regra fica **sem número e sem data escritos no texto**, e quem muda o valor não mexe na regra. Preenchido junto com `Valor`: a regra é recusada. Sem linha de parâmetro vigente na data: ocorrência “parâmetro sem valor na data”, nunca padrão escondido. Vazio nos demais critérios. |

*Revisão 63 --- campos novos: ID_Dimensao; campos alterados: ID_Campo_Criterio.*

*Revisão 68 --- campos novos: ID_Parametro.*

Adicionado nesta revisão (24), pedido por Alberto: a sugestão de
CST/cClassTrib do IBS/CBS deixou de ser um campo estático no cadastro
(ID_Cst_Sugerido/ID_Cclasstrib_Sugerido, que existiam só em
Cad_Produto_Servico_Dados_Servico --- seção 5, agora aposentados) e
passou a ser sempre uma decisão do Motor de Regras, tanto para produto
quanto para serviço --- mesmo campos já existentes, sem alteração
estrutural. Alberto foi explícito sobre o racional: \"mesmo que varie
pouco, melhor deixar mais genérico que deixar no cadastro travado\" ---
travar no cadastro só quando o valor é estruturalmente fixo, nunca por
conveniência de \"na prática quase não muda\". Duas regras concretas:
(1) classificação de ENTRADA (Compras --- Mov_Nota_Fiscal_Entrada_Item),
critérios fornecedor + produto_servico + cfop; (2) classificação de
SAÍDA de serviço (emissão de NFS-e), critérios cliente (ou fornecedor,
quando o tomador é quem recolhe) + produto_servico + nbs, SEM cfop --- a
NFS-e não carrega esse campo, exclusivo de nota de produto. Em ambos os
casos o resultado é id_cst_ibs_cbs/id_classtrib
(Cad_Motor_Regra_Resultado, abaixo), sobrescrevendo por transação o que
antes seria uma sugestão estática.

Cad_Motor_Regra_Resultado

O efeito de uma regra quando seus critérios batem --- classificação,
percentual, ou referência a outra entidade (ex.: Destinação, ou o
CST/cClassTrib efetivo do IBS/CBS para esta transação, sobrescrevendo a
sugestão do cadastro do serviço).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Resultado** | *identificador* | --- |
| **ID_Regra** | *referência (Cad_Motor_Regra)* | --- |
| **Tipo_Resultado** | *enumeração {classificacao_tesouraria, classificacao_estoque, classificacao_contabil, percentual_desconto_max, percentual_comissao, valor_preco_unitario, percentual_royalty, id_destinacao, id_cst_ibs_cbs, id_classtrib, conta_contabil_debito, conta_contabil_credito, outro, classe_receita_efd, compoe_receita_bruta, incidencia_tributo, id_aliquota, id_natureza_operacao_cambial, componente_base_calculo, percentual_lancamento}* | \"valor_preco_unitario\" e \"percentual_royalty\" foram adicionados numa revisão anterior, pedidos pela especificação do módulo Fase 1 CRM & Vendas: a mesma árvore de critérios (classe/família/licenciamento/marca do produto) que já resolvia percentual_comissao passa a também resolver o preço de tabela e o royalty de licenciamento --- três resultados, um único motor, prioridade de regra decidindo qual bate primeiro quando mais de uma se aplica. \"conta_contabil_debito\" e \"conta_contabil_credito\" foram adicionados nesta revisão (28), pedidos pela especificação do módulo Fase 5 Folha & RH: Alberto descreveu um fluxo em duas etapas --- o contador primeiro classifica se a verba contabiliza (Cad_Rh_Verba.Contabilizavel, ver Fase 5) e, se sim, aponta as pernas contábeis; o Valor (abaixo) guarda o ID_Conta de destino, uma para cada perna, resolvido pelos critérios verba_rh e, quando necessário, departamento. Alterado na revisão 3: tipo atualizado. Revisão 27 (documento 148, Q148-10 e Q148-14): incidencia_tributo é o resultado "o tributo informado em ID_Imposto incide ou não" (Valor = sim ou nao), para que ISS e ICMS na transição, e regras futuras, sejam parâmetro e não código; id_aliquota é a linha de Cad_Aliquota escolhida pela regra (Valor = o ID_Aliquota). O percentual continua em Cad_Aliquota, com vigência. Revisão 28 (documento 127, Q127-5, aprovada): id_natureza_operacao_cambial é a natureza da operação cambial resolvida pela regra (Valor = o ID_Natureza_Operacao_Cambial); o contador a cria na mesma regra de licenciamento, por tipo de royalty (marca, patente, programa, direito autoral), resumida ou detalhada conforme o contrato. Revisão 31 (documento 150, seção 3.6, Q150-2): componente_base_calculo: o item é um componente da base e o Valor do resultado é o código do componente (domínio componente_base_calculo_ibs_cbs); o ERP gera a linha filha de Mov_Apuracao_Tributo_Item_Base_Especial. Existe porque a gorjeta e o valor da plataforma não escolhem código de tributação, escolhem o componente da base. Revisão 63 (documento 259; Q259-16 a, D-N718): `percentual_lancamento` é o percentual do valor da linha de verba que o lançamento leva (`Valor` = o percentual; vazio vale 100). Vale por `Numero_Lancamento`; o percentual **não precisa somar 100%** entre os lançamentos da mesma regra (um lançamento pode ser complemento do outro). |
| **Valor** | *texto* | --- |
| **ID_Imposto** | *referência (Cad_Imposto), opcional* | Revisão 27 (documento 148, Q148-14): o tributo a que o resultado se refere; obrigatório quando Tipo_Resultado é incidencia_tributo ou id_aliquota, vazio nos demais tipos. |
| **Numero_Lancamento** | *número, opcional* | Revisão 63 (documento 259; Q259-16 a, D-N717 e D-N718): Agrupa os resultados que formam **um lançamento**: o `conta_contabil_debito`, o `conta_contabil_credito` e, se houver, o `percentual_lancamento` com o **mesmo número** são **um lançamento** (um par débito/crédito). Vazio vale **1**: a regra que só tem um par continua válida como está. Uma regra pode ter **quantos lançamentos precisar** (1, 2, 3…), **sem teto**: a verba da folha pode gerar mais de um lançamento (R24 do documento 259). Cada perna de cada lançamento **acha a sua regra pela sua chave** (R25): a mais específica, entre as regras da área que têm aquele resultado, vence pela `Prioridade`. Só a Área de Negócio `folha_pagamento` usa mais de um número nesta revisão. |

*Revisão 3 --- campos alterados (documento ?): Tipo_Resultado.*

*Revisão 27 --- campos novos: ID_Imposto; valores de enumeração novos: Tipo_Resultado (+incidencia_tributo, id_aliquota).*

*Revisão 28 --- valores de enumeração novos: Tipo_Resultado (+id_natureza_operacao_cambial).*

*Revisão 31 --- valores de enumeração novos: Tipo_Resultado (+componente_base_calculo).*

*Revisão 63 --- campos novos: Numero_Lancamento; valores de enumeração novos: Tipo_Resultado (+percentual_lancamento).*

Mov_Motor_Regra_Aplicacao_Log

Registro de auditoria de cada vez que uma regra foi aplicada a uma
transação real --- é o que garante o motivo sempre exibido, mesmo para
uma classificação antiga. É movimentação --- o log de um evento --- não
cadastro.

*Vigência: não --- é, ele próprio, um registro histórico imutável.*

  ------------------------ ------------------------ ----------------------------------------
  **Campo**                **Tipo lógico**          **Descrição / regra**

  **ID_Log**               *identificador*          ---

  **ID_Regra**             *referência              ---
                           (Cad_Motor_Regra)*       

  **ID_Tipo_Transacao**    *referência              Substitui Transacao_Tipo (texto livre)
                           (Cad_Classe_Sistema,     na revisão 43 (Bloco 2). Ex.:
                           domínio =                nota_fiscal_entrada, pedido_venda.
                           tipo_transacao_motor)*   

  **ID_Decisao**           *referência              Adicionado na revisão 43 (Bloco 2): a
                           (Mov_Decisao_Motor,      decisão da trilha a que esta aplicação
                           opcional)*               de regra pertence.

  **ID_Transacao**         *referência genérica*    ---

  **Resultado_Aplicado**   *texto*                  Snapshot do resultado no momento da
                                                    aplicação --- não recalculado
                                                    retroativamente se a regra mudar depois.

  **Aplicado_Em**          *data/hora*              ---
  ------------------------ ------------------------ ----------------------------------------

Rastro das decisões e sugestão de tratamento (revisão 43)

O Motor de Regras (Fase 0) tem regras, critérios, resultados e
Mov_Motor_Regra_Aplicacao_Log, que registra qual regra foi aplicada e o
resultado. O \"aprender com o tempo\" --- no CFOP de entrada de Compras
e no de saída de CRM & Vendas --- está descrito só como comportamento
(\"não é um campo novo de dados\"): não há onde gravar o rastro. O log
registra apenas quando uma regra bateu; não guarda o que foi sugerido, o
que o usuário fez, o contexto da operação nem o perfil da empresa
naquele dia.

-   Ordem: (1) a regra vigente, com a mais específica vencendo; (2) o
    precedente da própria filial, com o mesmo contexto e o mesmo
    perfil; (3) o padrão do cadastro do produto; (4) sem sugestão.

-   Sempre mostra a origem e o motivo, e nunca grava sozinho: o usuário
    aceita ou corrige.

-   O perfil da empresa entra na decisão como contexto: regime,
    incidência de PIS/COFINS, excesso de sublimite, regimes de ICMS. A
    habilitação em regime especial (REIDI, REPES) não vem do perfil: vem
    da linha de destinação da operação, como parte do contexto. Assim, o
    precedente de uma operação sob um perfil não vale para outro perfil.
    Não há chave estrangeira do Motor (Fase 0) para as tabelas de perfil
    (Contabilidade & Fiscal), o que inverteria a dependência entre os
    documentos.

Mov_Decisao_Motor

Nova na revisão 43 (Bloco 2). Uma linha por tratamento decidido ---
CFOP, CST, cClassTrib, natureza da receita, cBenef, tipo de crédito,
natureza do rendimento, conta contábil e os demais. Imutável: corrigir
depois de gravado gera uma nova decisão ligada à anterior.

*Vigência: não --- registro histórico imutável. Índice principal:
(ID_Filial, ID_Tipo_Tratamento, Data_Fato).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Decisao** | *identificador* | --- |
| **ID_Decisao_Anterior** | *referência (Mov_Decisao_Motor, opcional)* | A decisão que esta corrige. |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **ID_Tipo_Transacao** | *referência (Cad_Classe_Sistema, domínio = tipo_transacao_motor)* | Ex.: item de nota de entrada, item de nota de saída, lançamento, retenção. |
| **ID_Transacao** | *referência genérica* | --- |
| **Data_Fato** | *data* | A data do fato --- decide o perfil e a regra vigentes. |
| **ID_Area_Negocio** | *referência (Cad_Classe_Sistema, domínio = area_negocio_regra)* | Mesmo domínio de Cad_Motor_Regra. |
| **ID_Tipo_Tratamento** | *referência (Cad_Classe_Sistema, domínio = tipo_tratamento_motor)* | O que foi decidido: cfop, cst_icms, cst_ipi, cst_pis_cofins, cst_ibs_cbs, cclasstrib, natureza_receita, cbenef, tipo_credito, natureza_rendimento, conta_contabil, destinacao e demais. |
| **Codigo_Sugerido** | *código (até 30), opcional* | Vazio quando não havia sugestão. |
| **Origem_Sugestao** | *enumeração {regra, precedente, cadastro_produto, nenhuma}* | --- |
| **ID_Regra** | *referência (Cad_Motor_Regra, opcional)* | Quando Origem_Sugestao = regra. |
| **ID_Reducao_Beneficio** | *referência (Cad_Reducao_Beneficio_Federal, opcional)* | Novo na revisão 4 (documento 51). A linha de redução do art. 4º da LC 224 que sustentou a decisão, para rastrear o benefício reduzido. |
| **Quantidade_Precedentes** | *número, opcional* | Quantos precedentes sustentaram a sugestão, quando Origem_Sugestao = precedente. |
| **Codigo_Decidido** | *código (até 30)* | --- |
| **Acao_Usuario** | *enumeração {aceitou, corrigiu, sem_sugestao}* | --- |
| **ID_Motivo_Correcao** | *referência (Cad_Classe_Sistema, domínio = motivo_correcao_decisao, opcional)* | Só quando Acao_Usuario = corrigiu. Valores iniciais: erro_anterior (o passado estava errado), mudanca_politica (a política mudou daqui pra frente), mudanca_legislacao, excecao_operacao, outro. Só o que não é erro alimenta o aprendizado. |
| **Justificativa** | *texto, opcional* | Obrigatória ou não, por parâmetro do tratamento. |
| **ID_Usuario** | *referência (Cad_Usuario)* | --- |
| **Data_Hora_Decisao** | *data/hora* | --- |

*Revisão 4 --- campos novos (documento 51): ID_Reducao_Beneficio.*

Mov_Decisao_Motor_Contexto

Nova na revisão 43 (Bloco 2). Uma linha por característica da operação
no momento da decisão: UF de origem e de destino (a de destino é a do
local da operação), município do local, NCM, CFOP, indicador da IE do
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

Nova na revisão 43 (Bloco 2). O agregado guardado, para a sugestão não
varrer a trilha: quantas vezes cada tratamento foi decidido em cada
contexto. Atualizado a cada decisão e recalculável a partir da trilha,
pelo critério de otimização das consultas.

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

Quando o mesmo tratamento se repete no mesmo contexto, o sistema propõe
uma regra. A proposta nunca vira regra sozinha: uma pessoa com a
permissão de aprovar sugestões de regra a aprova ou rejeita, e a
aprovação gera a regra no Motor. O mínimo de decisões e o percentual de
concordância são parâmetros, por área e por tipo de tratamento.

Mov_Motor_Regra_Sugestao

Nova na revisão 43 (Bloco 2). Uma regra proposta a partir da trilha.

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

Nova na revisão 43 (Bloco 2). Os critérios da regra proposta.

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

Nova na revisão 43 (Bloco 2). Quando o sistema deve propor uma regra.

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
                                                                (versão vigente). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente) --- convenção da Fase
                                                                0, seção 2.

  **Motivo_Vigencia**                  *texto, opcional*        Por que esta versão foi criada.
  ------------------------------------ ------------------------ ----------------------------------------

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

Cad_Imposto

Cadastro único de tributos --- ICMS, IPI, PIS, COFINS, ISS, CBS, IBS,
Imposto Seletivo, IRPJ, CSLL, IRRF, INSS e demais ---, base de
Cad_Aliquota, abaixo --- e, desde a revisão 43 (Bloco 2), também o DIFAL
e o Fundo de Combate à Pobreza, que entram como tributos (ICMS da UF de
destino, FCP, FCP da substituição tributária e FCP da UF de destino),
cada um com a sua base e a sua alíquota ---, e, desde a revisão 41,
também de Cad_Cst, Mov_Apuracao_Tributo_Item e Mov_Credito_Fiscal
(Contabilidade & Fiscal), que antes apontavam para o domínio
tipo_tributo de Cad_Classe_Sistema, aposentado --- eram dois catálogos
do mesmo dado.

*Vigência: sim (desde a revisão 41) --- a reforma tributária extingue
PIS/COFINS e zera o IPI em 2027 (exceto Zona Franca de Manaus) e reduz
ICMS/ISS de 2029 a 2032 até a extinção; um tributo extinto nunca é
apagado, só tem a vigência encerrada.*

  ----------------------- ----------------- ----------------------------------------
  **Campo**               **Tipo lógico**   **Descrição / regra**

  **ID_Imposto**          *identificador*   ---

  **ID_Imposto_Versao**   *identificador da Chave primária da versão (tabela física
                          versão*           Cad_Imposto_Versao). ID_Imposto é a
                                            identidade, única e referenciada pelas
                                            outras tabelas; cada versão guarda a sua
                                            janela de vigência --- Fase 0, seção 2.

  **Sigla**               *texto (200) ---  Desmembrado do antigo \"Sigla / Nome\"
                          identidade*       (revisão 41). Ex.: ICMS, IPI, PIS,
                                            COFINS, ISS, CBS, IBS, IS, IRPJ, CSLL,
                                            IRRF, INSS.

  **Nome**                *texto*           ---

  **Esfera**              *enumeração       Adicionado na revisão 41. compartilhada:
                          {federal,         IBS (estados e municípios, via Comitê
                          estadual,         Gestor).
                          municipal,        
                          compartilhada}*   

  **Natureza**            *enumeração       Adicionado na revisão 41.
                          {consumo, renda,  
                          folha,            
                          patrimonio,       
                          outro}*           

  **Vigencia_Inicio**     *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**        *data*            Último dia em que esta versão vale
                                            (inclusive). Sempre preenchida:
                                            31/12/9999 quando o fim é indefinido
                                            (versão vigente) --- convenção da Fase
                                            0, seção 2.

  **Motivo_Vigencia**     *texto, opcional* Por que esta versão foi criada.
  ----------------------- ----------------- ----------------------------------------

Cad_Aliquota

Uma alíquota concreta de um imposto --- pode variar por UF, por operação
(interna/interestadual), por regime, entre outros --- sempre com
explicação de qual alíquota é essa, para não depender de decorar o
percentual.

*Vigência: sim --- alíquota muda por legislação; nova alíquota é nova
vigência, a antiga permanece disponível para reprocessamento/apuração de
período fechado.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Aliquota** | *identificador* | --- |
| **ID_Aliquota_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Aliquota_Versao). ID_Aliquota é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Imposto** | *referência (Cad_Imposto)* | --- |
| **Ente_Competente** | *enumeração {uniao, estado, municipio}* | Revisão 11 (documento 72, D-N199): O ente que fixa a alíquota da linha. Nos tributos de esfera única vem de Cad_Imposto.Esfera; no IBS há linhas dos dois entes (parte estadual e parte municipal). Entra com o valor uniao nas linhas federais já existentes. Nas linhas de ISS é sempre municipio. |
| **Percentual** | *número* | --- |
| **Descricao** | *texto* | Ex.: \"ICMS interno SP 18%\", \"ICMS interestadual Sul/Sudeste para Norte/Nordeste 7%\", \"PIS regime não-cumulativo\". |
| **ID_Estado** | *referência (Cad_Estado, opcional)* | Adicionado na revisão 43 (Bloco 2). A UF a que a alíquota se aplica; no IBS, a UF do local da operação. Vazio para alíquota federal. Revisão 11 (documento 72, D-N199): Vazio na linha geral do ente estado e na federal; nas linhas de município vem preenchido com a UF do município (o ERP confere), para a busca por UF continuar direta. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional)* | Adicionado na revisão 43 (Bloco 2). O município a que a alíquota se aplica, para o IBS e para o ISS. Vazio quando a alíquota vale para o estado inteiro. Revisão 11 (documento 72, D-N199): Vazio só na linha geral do ente município (a alíquota usada quando o município não tem a própria) e sempre vazio com Ente_Competente = estado; preenchido na alíquota específica do município. Obrigatório nas linhas de ISS: o ISS é municipal e não tem alíquota geral sem município, e o ERP rejeita a gravação de linha de ISS sem município (D-N200). |
| **ID_Servico_Municipal** | *referência (Cad_Servico_Municipal, opcional)* | Revisão 11 (documento 72, D-N200): O código de serviço do município a que a alíquota de ISS se refere (a lista do município, usada pelo canal municipal). Só se preenche nas linhas de ISS por serviço. |
| **ID_Servico_Tributacao** | *referência (Cad_Servico_Tributacao_Nacional, opcional)* | Revisão 11 (documento 72, D-N200): O serviço da lista nacional (LC 116/2003) a que a alíquota de ISS se refere, para a NFS-e Nacional. Só se preenche nas linhas de ISS por serviço. |
| **Codigo_Tributacao_Municipal** | *código (até 3), opcional* | Revisão 11 (documento 72, D-N200): O código de tributação municipal (cTribMun, 3 posições); 000 quando o município não detalha. Só se preenche nas linhas de ISS por serviço. |
| **ID_Segmento_Contribuinte** | *referência (Cad_Classe_Sistema, domínio = segmento_contribuinte_csll, opcional)* | Segmento do contribuinte a que a alíquota se aplica (LC 224, art. 7º; Lei 7.689, art. 3º; Lei 15.525/2026). O domínio segmento_contribuinte_csll vale também para o adicional do IRPJ (por exemplo, o adicional zero da resseguradora local desde 01/01/2030) e para o limite de compensação de prejuízos. Vazio vale para as demais pessoas jurídicas e para os outros impostos. Revisão 5, D-N129 (documento 54). |
| **Eh_Aliquota_Referencia** | *booleano* | Adicionado na revisão 43 (Bloco 2). Se a linha é a alíquota de referência do tributo e do ente, e não a alíquota própria que o estado ou o município fixou. A repartição dos regimes especiais de imóveis (arts. 485, § 8º, 486, § 13, e 487, § 12, da LC 214) usa a alíquota de referência (art. 344, parágrafo único, IV). Revisão 11 (documento 72, D-N199): No IBS, a linha geral de cada ente (estado e município) é a alíquota de referência. |
| **Eh_Suspensao** | *booleano* | Revisão 17 (D-N277): verdadeiro quando a linha é a alíquota de uma suspensão (por exemplo, a CBS sem habilitação, art. 196 do Decreto 12.955/2026): no período da suspensão a alíquota é zero e o marcador diz que é suspensão. Padrão falso. Ligado, exige Percentual zero (D-N279: a suspensão é sempre alíquota zero, não existe suspensão parcial; redução de base é o redutor, Cad_Redutor_Base_Dere); o ERP rejeita a gravação. Desligado, o zero é alíquota zero comum (isenção, alíquota zero legal). Entra na unicidade da linha: pode haver, no mesmo tributo, ente, local e vigência, uma linha de alíquota zero comum e uma de suspensão. Vale para qualquer imposto. |
| **ID_Natureza_Aliquota** | *referência (Cad_Classe_Sistema, domínio = natureza_aliquota)* | Revisão 17 (D-N291): se a alíquota da linha é efetiva ou de teste (padrão efetiva). As linhas de 2026 da CBS (0,9%) e do IBS (0,1%) são teste (fonte secundária, a conferir). A linha de teste é operacional: o Motor calcula e destaca CBS e IBS com ela (D-N292), sem gerar cobrança em 2026 (cobranca_efetiva falso no calendário). A cobrança efetiva começa na Vigencia_Inicio da primeira linha efetiva do tributo; sem linha efetiva, a tela diz que a data não está definida, em vez de supor 01/01/2027. Conferência: ano com cobranca_efetiva verdadeiro precisa de alíquota efetiva vigente, e ano com cobranca_efetiva falso só pode ter teste. |
| **Fundamento_Legal** | *texto, opcional* | Revisão 31 (documento 157, seção 7.6, Q157-11; D-N466 e D-N469): O artigo ou ato que fixa a alíquota. |
| **Situacao_Dado** | *enumeração {provisorio, validado}, opcional* | Revisão 31 (documento 157, seção 7.6, Q157-11; D-N466 e D-N469): A CBS pode vigorar provisoriamente pelo cálculo do TCU e depois mudar (LC 214, art. 349, § 2º); como nos parâmetros do calendário. |
| **ID_Base_Regime** | *referência (Cad_Classe_Sistema, domínio = base_regime_especifico), opcional* | Revisão 37 (documento 198, seção 5.3; D-N529 e D-N530: Q198-5): A base do regime a que a alíquota se aplica (CBS e IBS publicados para serviço financeiro ou plano de saúde). Vazio nas demais linhas. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 5 --- campos alterados: ID_Segmento_Contribuinte.*

*Revisão 4 --- campos novos (documento 51): ID_Segmento_Contribuinte.*

*Revisão 11 --- campos novos: Ente_Competente, ID_Servico_Municipal, ID_Servico_Tributacao, Codigo_Tributacao_Municipal; campos alterados: ID_Estado, ID_Municipio, Eh_Aliquota_Referencia.*

*Revisão 17 --- campos novos: Eh_Suspensao, ID_Natureza_Aliquota.*

*Revisão 31 --- campos novos: Fundamento_Legal, Situacao_Dado.*

*Revisão 37 --- campos novos: ID_Base_Regime.*

Regra de busca da alíquota (revisão 11, documento 72, D-N199). Para um tributo, um ente e a data da operação: passo 1, alíquota específica, a linha do ente com a chave do local da operação (o município, se o ente é municipio; a UF, se é estado), vigente na data; passo 2, alíquota geral, a linha do mesmo tributo e ente com a chave de local vazia, se o passo 1 não achar linha. Ente uniao: sempre a linha sem local. Em cada passo valem as demais chaves (tributo, segmento do contribuinte e vigência na data da operação). Sem linha nos dois passos o ERP não calcula e devolve pendência de alíquota, em vez de assumir zero. No IBS a regra roda duas vezes (ente estado e ente municipio) e o resultado é a soma das duas partes.

Unicidade: no máximo uma linha vigente por tributo, ente, UF, município, serviço do município, serviço nacional, código de tributação municipal, segmento e Eh_Aliquota_Referencia.

Variação por município a partir de 2027: em 2026 só há linhas gerais (as alíquotas de teste). A alíquota própria de um município nasce com vigência a partir de 01/01/2027 e cada ano seguinte pode trazer uma versão nova para o mesmo município; o município sem linha própria em determinado ano usa a geral desse ano. A carga inicial não traz município algum: as alíquotas próprias entram quando o Comitê Gestor e os municípios as publicarem. O percentual de transição de cada ano fica no calendário (Cad_Calendario_Transicao).

Alíquotas de teste de 2026: linhas de carga com vigência de 01/01/2026 a 31/12/2026, CBS a 0,9% (ente uniao) e IBS a 0,1% em duas linhas gerais, uma do ente estado e outra do ente municipio, parâmetros: o estado não definiu a divisão dos 0,1% de IBS e ela é ajustada sempre que necessário, por versão nova da linha; entram provisórias na carga (Q72-4 respondida em 19/10/2026). A fase teste do calendário diz se há cobrança efetiva. A linha de Mov_Apuracao_Tributo_Item do IBS guarda uma alíquota só; guardar as duas partes é outro desenho.

Busca do ISS por serviço (revisão 11, documento 72, D-N200 e D-N201), na data da operação, para o município de incidência e o serviço da nota. O primeiro nível que achar linha vigente decide:

- Nível 0, regime especial do contribuinte (Cad_Nfse_Aliquota_Servico_Regime_Especial), quando houver alíquota preenchida: ela prevalece sobre o cadastro único.
- Nível 1, município e serviço detalhado: a linha com o município e ID_Servico_Municipal, no canal municipal; ou com o município, ID_Servico_Tributacao e o cTribMun da nota, na NFS-e Nacional.
- Nível 2, município e serviço sem detalhe municipal (só NFS-e Nacional): a linha com o município, ID_Servico_Tributacao e Codigo_Tributacao_Municipal igual a 000.
- Nível 3, geral do município: a linha do município sem serviço, a alíquota padrão que o município publica para os serviços que não listou.

Não há nível "geral do tributo" para o ISS: o ISS é municipal, e uma alíquota sem município não faria sentido (Q72-11). Sem linha em nenhum dos quatro níveis, o ERP não calcula e devolve pendência de alíquota. Ente_Competente é municipio em todas as linhas de ISS; ID_Servico_Municipal e ID_Servico_Tributacao ficam vazios só na linha geral do município. A faixa de Cad_Servico_Municipal (Aliquota_Iss_Minima e Aliquota_Iss_Maxima) continua conferida na emissão contra a alíquota achada (erro 225 da Prefeitura de São Paulo). Carga: a lista de São Paulo entra com o município e ID_Servico_Municipal; as consultas da API da NFS-e Nacional entram com o município e a chave nacional; nenhuma linha geral entra na carga inicial.

9\. Régua de aprovação

Uma única árvore de aprovação --- faixas de valor, papéis de aprovador e
suplentes --- reaproveitada por qualquer gatilho de desvio (orçamento,
crédito, ou uma camada extra de caixa acima do limite do gestor), por
decisão deliberada de não multiplicar configuração por tipo de gatilho.
Nesta revisão, ganhou uma segunda dimensão: escopo por centro de
custo/departamento, além da faixa de valor.

Cad_Regua_Aprovacao

Uma árvore de aprovação --- na prática, o sistema opera com uma única
instância ativa por empresa, reaproveitada por todos os gatilhos, mas a
estrutura permite mais de uma se essa decisão de configuração mudar.

*Vigência: sim --- a régua pode ser reconfigurada ao longo do tempo sem
perder o histórico de aprovações já decididas sob a versão anterior.*

  --------------------- ----------------- ----------------------------------------
  **Campo**             **Tipo lógico**   **Descrição / regra**

  **ID_Regua**          *identificador*   ---

  **ID_Regua_Versao**   *identificador da Chave primária da versão (tabela física
                        versão*           Cad_Regua_Aprovacao_Versao). ID_Regua é
                                          a identidade, única e referenciada pelas
                                          outras tabelas; cada versão guarda a sua
                                          janela de vigência --- Fase 0, seção 2.

  **ID_Empresa**        *referência       ---
                        (Cad_Empresa)*    

  **Descricao**         *texto*           ---

  **Vigencia_Inicio**   *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*            Último dia em que esta versão vale
                                          (inclusive). Sempre preenchida:
                                          31/12/9999 quando o fim é indefinido
                                          (versão vigente) --- convenção da Fase
                                          0, seção 2.

  **Motivo_Vigencia**   *texto, opcional* Por que esta versão foi criada.
  --------------------- ----------------- ----------------------------------------

Cad_Regua_Faixa

Uma faixa de valor dentro da régua --- o desvio é classificado pela
faixa em que o valor se enquadra.

*Vigência: sim.*

  --------------------- ------------------------ ----------------------------------------
  **Campo**             **Tipo lógico**          **Descrição / regra**

  **ID_Faixa**          *identificador*          ---

  **ID_Faixa_Versao**   *identificador da        Chave primária da versão (tabela física
                        versão*                  Cad_Regua_Faixa_Versao). ID_Faixa é a
                                                 identidade, única e referenciada pelas
                                                 outras tabelas; cada versão guarda a sua
                                                 janela de vigência --- Fase 0, seção 2.

  **ID_Regua**          *referência              ---
                        (Cad_Regua_Aprovacao)*   

  **Valor_Minimo**      *número*                 Desmembrado do antigo \"Valor_Min /
                                                 Valor_Max\" (revisão 41).

  **Valor_Maximo**      *número*                 ---

  **Ordem**             *número*                 ---

  **Vigencia_Inicio**   *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*                   Último dia em que esta versão vale
                                                 (inclusive). Sempre preenchida:
                                                 31/12/9999 quando o fim é indefinido
                                                 (versão vigente) --- convenção da Fase
                                                 0, seção 2.

  **Motivo_Vigencia**   *texto, opcional*        Por que esta versão foi criada.
  --------------------- ------------------------ ----------------------------------------

Cad_Regua_Aprovador

Um aprovador dentro de uma faixa --- uma faixa pode ter um ou mais
aprovadores, cada um com seu papel.

*Vigência: sim.*

  ------------------------------ --------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**       **Descrição / regra**

  **ID_Aprovador**               *identificador*       ---

  **ID_Aprovador_Versao**        *identificador da     Chave primária da versão (tabela física
                                 versão*               Cad_Regua_Aprovador_Versao).
                                                       ID_Aprovador é a identidade, única e
                                                       referenciada pelas outras tabelas; cada
                                                       versão guarda a sua janela de vigência
                                                       --- Fase 0, seção 2.

  **ID_Faixa**                   *referência           ---
                                 (Cad_Regua_Faixa)*    

  **ID_Participante**            *referência           O aprovador é, ele mesmo, um
                                 (Cad_Participante)*   participante (classe funcionário).

  **Papel**                      *enumeração           Dois aprovadores com papel obrigatório
                                 {obrigatorio,         no mesmo escopo precisam decidir os
                                 principal,            dois; um marcado como suplente do outro
                                 secundario, outro}*   (campo abaixo) basta um decidir.

  **ID_Participante_Suplente**   *referência           Assume quando o aprovador titular está
                                 (Cad_Participante,    ausente --- e também é o que resolve
                                 opcional)*            quando dois aprovadores têm escopo
                                                       sobreposto: um sendo suplente do outro,
                                                       só uma aprovação é exigida.

  **Vigencia_Inicio**            *data*                Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*                Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente) --- convenção da Fase
                                                       0, seção 2.

  **Motivo_Vigencia**            *texto, opcional*     Por que esta versão foi criada.
  ------------------------------ --------------------- ----------------------------------------

*Cad_Regua_Aprovador_Escopo --- APOSENTADA na revisão 45. Restringia
QUAIS centros de custo e departamentos um aprovador podia decidir. Foi
substituída por Cad_Usuario_Escopo (seção 13), com Modulo = aprovacao,
ID_Aprovador preenchido e ID_Tipo_Restricao = valor_dimensao_contabil; a
migração de campos está descrita na seção 13. O histórico de escopo de
aprovador anterior a esta revisão é preservado pela vigência das linhas
migradas.*

Mov_Aprovacao_Lote

Adicionado nesta revisão (24), pedido pela consolidação do módulo Fase 2
Contas a Pagar/Receber: um cabeçalho opcional que agrupa várias
Mov_Aprovacao_Instancia numa única decisão --- a camada de aprovação de
caixa precisa suportar tanto o desvio individual (uma instância avulsa,
sem lote) quanto o desvio agregado (várias instâncias aprovadas de uma
vez, num lote só). É movimentação --- o lote é um evento, não um
cadastro.

*Vigência: não --- é um contêiner de evento, mesmo padrão de
Mov_Lote_Lancamento (seção 10).*

  ----------------------- ----------------- ----------------------------------------
  **Campo**               **Tipo lógico**   **Descrição / regra**

  **ID_Lote_Aprovacao**   *identificador*   ---

  **Origem_Tipo**         *enumeração       Mesmo espírito de
                          {camada_caixa,    Mov_Aprovacao_Instancia.Origem_Tipo, mas
                          outro}*           no nível do agrupamento --- hoje só a
                                            camada de caixa agrega instâncias em
                                            lote; extensível sem mudança estrutural.

  **Data_Lote**           *data*            ---

  **Status**              *enumeração       Reflete o resultado agregado das
                          {pendente,        instâncias do lote --- a regra de
                          aprovado,         negócio de como decisões individuais
                          rejeitado}*       convergem para o status do lote (todas
                                            precisam aprovar, ou basta uma decisão
                                            sobre o lote inteiro) fica para a camada
                                            de aplicação.
  ----------------------- ----------------- ----------------------------------------

Mov_Aprovacao_Instancia

Uma solicitação concreta de aprovação, disparada por qualquer gatilho de
desvio. Passou a carregar também a dimensão/centro de custo de origem da
transação, para o sistema casar a instância só com os aprovadores cujo
escopo (Cad_Usuario_Escopo, Modulo = aprovacao) cobre aquele centro de
custo. É movimentação --- a ocorrência de uma transação real --- não
cadastro.

*Vigência: não --- é uma ocorrência pontual.*

  ------------------------------ ------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                 **Descrição / regra**

  **ID_Instancia**               *identificador*                 ---

  **Origem_Tipo**                *enumeração {desvio_orcamento,  O tipo de gatilho não muda a régua usada
                                 aprovacao_orcamento,            --- todos passam pela mesma.
                                 pedido_compra, cotacao_venda,   \"contrato_aquisicao\" e
                                 desvio_credito, camada_caixa,   \"contrato_venda\" --- corrigido nesta
                                 bloqueio_regua_cobranca,        revisão (39): já usados por Gestão de
                                 abertura_vaga,                  Contratos (Fase 6) desde a consolidação
                                 contrato_aquisicao,             daquele módulo, citados lá como \"dois
                                 contrato_venda,                 novos valores de domínio\", mas nunca de
                                 reabertura_periodo,             fato incluídos neste enum, bug de
                                 validacao_dado_legal,           consolidação encontrado na revisão geral
                                 decisao_risco_fiscal,           de módulos pedida por Alberto ---
                                 prognostico_processo, outro}*   aprovam, respectivamente, um contrato em
                                                                 que a Mlegate é contratante e um
                                                                 contrato em que a Mlegate é contratada,
                                                                 quando o valor ultrapassa a alçada da
                                                                 régua. \"aprovacao_orcamento\" (Fase 1
                                                                 --- Planejamento & Orçamento) é distinto
                                                                 de \"desvio_orcamento\": aprova o
                                                                 orçamento em si (elaboração/revisão),
                                                                 antes de qualquer execução, não um
                                                                 estouro durante a execução.
                                                                 \"pedido_compra\" (Fase 1 --- Compras)
                                                                 aprova o próprio pedido de compra ---
                                                                 inclusive um Cad_Contrato_Fornecimento,
                                                                 no caso de fornecimento contínuo.
                                                                 \"cotacao_venda\" foi adicionado pela
                                                                 especificação do módulo Fase 1 CRM &
                                                                 Vendas: diferente de Compras, aqui a
                                                                 aprovação (quando o desconto pedido
                                                                 ultrapassa o alçada do vendedor)
                                                                 acontece na COTAÇÃO, antes de virar
                                                                 pedido --- o pedido de venda nasce
                                                                 sempre já confirmado, nunca é ele mesmo
                                                                 o gatilho de aprovação.
                                                                 \"bloqueio_regua_cobranca\" foi
                                                                 adicionado na revisão 22, pedido pela
                                                                 consolidação (Revisão 3) do módulo Fase
                                                                 2 Tesouraria: paralelo a
                                                                 \"desvio_credito\", dispara quando um
                                                                 título a receber cruza o degrau final da
                                                                 régua de cobrança (Tesouraria, seção 10)
                                                                 --- os dois gatilhos de bloqueio, junto
                                                                 com \"cotacao_venda\" (desconto),
                                                                 convergem para o mesmo
                                                                 Status=em_aprovacao de Mov_Cotacao_Venda
                                                                 (CRM & Vendas, seção 4), cada um com seu
                                                                 próprio Origem_Tipo. \"abertura_vaga\"
                                                                 foi adicionado nesta revisão (31),
                                                                 pedido pela especificação do processo de
                                                                 Recrutamento e Seleção (Fase 5 --- Folha
                                                                 & RH, seção 2): aprova a ABERTURA de uma
                                                                 vaga (Cad_Rh_Vaga), quando a régua é
                                                                 exigida --- Alberto confirmou que,
                                                                 diferente dos demais gatilhos, aqui a
                                                                 régua é sempre OPCIONAL, nem toda vaga
                                                                 precisa passar por aprovação.
                                                                 \"reabertura_periodo\" --- revisão 41: a
                                                                 reabertura de um período fechado de uma
                                                                 filial (Mov_Periodo_Fechamento_Evento,
                                                                 seção 10), quando a empresa decide
                                                                 passá-la pela régua. Revisão 45:
                                                                 validacao_dado_legal (validação pelo RH
                                                                 e pelo contador de um valor legal
                                                                 provisório, seção 9),
                                                                 decisao_risco_fiscal (decisão da empresa
                                                                 de recolher ou assumir o risco de um
                                                                 tributo contestado, Contabilidade &
                                                                 Fiscal) e prognostico_processo (mudança
                                                                 de prognóstico acima do limite da régua,
                                                                 Fase 8 --- Jurídico) acrescentados.

  **ID_Origem**                  *referência genérica*           A transação de origem (ex.: pedido de
                                                                 compra, revisão de limite de crédito).

  **Valor**                      *número*                        Usado para localizar a Cad_Regua_Faixa
                                                                 aplicável.

  **ID_Valor_Dimensao_Origem**   *referência                     O centro de custo/departamento de onde a
                                 (Cad_Dimensao_Contabil_Valor,   transação se origina --- usado para
                                 opcional)*                      restringir os aprovadores elegíveis a
                                                                 quem tem esse centro de custo no escopo.

  **ID_Lote_Aprovacao**          *referência                     Adicionado nesta revisão (24):
                                 (Mov_Aprovacao_Lote, opcional)* preenchido quando esta instância faz
                                                                 parte de uma aprovação em lote (camada
                                                                 de caixa agregada); vazio quando a
                                                                 instância é decidida individualmente,
                                                                 como antes.

  **Status**                     *enumeração {pendente,          ---
                                 aprovado, rejeitado}*           
  ------------------------------ ------------------------------- ----------------------------------------

Mov_Aprovacao_Decisao

O voto de cada aprovador dentro de uma instância --- permite saber quem
decidiu o quê, quando, mesmo com múltiplos aprovadores na mesma
faixa/escopo. É movimentação.

*Vigência: não.*

  ------------------------------- ---------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**              **Descrição / regra**

  **ID_Decisao**                  *identificador*              ---

  **ID_Instancia**                *referência                  ---
                                  (Mov_Aprovacao_Instancia)*   

  **ID_Participante_Aprovador**   *referência                  ---
                                  (Cad_Participante)*          

  **Decisao**                     *enumeração {aprovado,       ---
                                  rejeitado}*                  

  **Justificativa**               *texto*                      ---

  **Decidido_Em**                 *data/hora*                  ---
  ------------------------------- ---------------------------- ----------------------------------------

Validação de dados legais provisórios (revisão 45)

Requisito de Alberto: os valores legais que entram na carga inicial
(faixas do INSS e do IRRF, parâmetros do IRRF e da Lei 15.270/2025,
parâmetros de distribuição de lucros e de LGPD) entram como provisórios,
com uma tela de validação pelo RH e pelo contador, e só depois disso são
efetivados. O mecanismo reaproveita esta régua de aprovação, em vez de
criar uma estrutura nova: uma área de aprovação chamada
validacao_dado_legal (Origem_Tipo de Mov_Aprovacao_Instancia), com dois
aprovadores obrigatórios --- o de RH e o de contabilidade ---, e a tela
de validação é a caixa de aprovação filtrada nessa área.

Nas entidades de parâmetro legal --- Cad_Rh_Tabela_Progressiva_Faixa,
Cad_Rh_Parametro_Irrf, Cad_Distribuicao_Lucro_Parametro e
Cad_Lgpd_Parametro ---, o campo Situacao_Dado tem os valores provisorio
e validado. A carga inicial sempre entra provisorio.
ID_Instancia_Aprovacao aponta a instância em que RH e contador
validaram: Situacao_Dado passa a validado quando as duas aprovações
obrigatórias existem, e a rejeição devolve o registro para edição. Toda
nova versão de valor legal (nova faixa, novo ano, nova alíquota) nasce
provisória e passa pelo mesmo caminho, o que atende também às mudanças
de lei.

Uso do dado provisório: o dado provisório calcula normalmente em
simulação e em folha aberta, com aviso na tela; fechar a folha real,
gerar guia ou pagar distribuição de lucros com dado provisório exige que
ele esteja validado, e sem a validação o fechamento fica com pendência.
Premissa proposta a Alberto, salvo objeção, e mantida no desenho
aprovado. O mesmo campo se estende às linhas de
Cad_Regra_Imobiliaria_Composicao em Contabilidade & Fiscal (a divisão do
1,92% e do 0,47% entre IRPJ e CSLL e a primeira competência do RET, que
o Bloco 2 deixou como carga provisória).

10\. Dimensões contábeis, Plano de Contas, Lançamento e Fechamento de
Período

Dimensões configuráveis por empresa --- Filial, Grupo Societário, Centro
de Custo, Gerência, Unidade de Negócio, e quantas mais forem necessárias
--- honradas em todo o sistema a partir do momento em que são
registradas. O plano de contas é a dimensão mais central, e é também a
que pode ser compartilhada entre empresas do mesmo Grupo Societário ---
e é justamente por poder ser compartilhada que nem Dimensão Contábil nem
Plano de Contas podem carregar um campo fixo de empresa: quem liga uma
dimensão ou um plano a uma ou mais empresas é sempre uma tabela de
associação à parte.

Cad_Dimensao_Contabil

Define quais dimensões existem --- uma empresa pode ter 5, outra 10. Não
carrega ID_Empresa: como uma mesma dimensão pode ser compartilhada por
mais de uma empresa do Grupo Societário, quem faz esse vínculo é
Cad_Dimensao_Contabil_Empresa, logo abaixo.

*Vigência: não --- a existência da dimensão é configuração; o que tem
vigência é o valor dela (Cad_Dimensao_Contabil_Valor) e o vínculo com a
empresa (abaixo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dimensao** | *identificador* | --- |
| **Nome** | *texto* | Ex.: \"Centro de Custo\", \"Unidade de Negócio\", ou um nome próprio da empresa. |
| **Obrigatoria** | *booleano* | Se todo lançamento contábil precisa preencher esta dimensão. |
| **Eh_Centro_Custo** | *booleano* | Novo na revisão 3 (documento 44). Marca a dimensão contábil que é exportada como centro de custo (registro 0600). |

*Revisão 3 --- campos novos (documento 44): Eh_Centro_Custo.*

Cad_Dimensao_Contabil_Empresa

Associa uma Dimensão Contábil às empresas que a utilizam --- uma
dimensão com N empresas associadas está, na prática, compartilhada entre
elas; uma dimensão com uma única empresa associada é própria dela. Mesmo
mecanismo de cabeçalho + associação usado em Cad_Plano_de_Contas,
abaixo.

*Vigência: sim --- uma empresa pode passar a usar uma dimensão
compartilhada do grupo, ou deixar de usar, ao longo do tempo.*

  ------------------------- -------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**            **Descrição / regra**

  **ID_Dimensao_Empresa**   *identificador*            Adicionado na revisão 41 (chave primária
                                                       declarada). Único por (ID_Dimensao,
                                                       ID_Empresa, Vigencia_Inicio).

  **ID_Dimensao**           *referência                ---
                            (Cad_Dimensao_Contabil)*   

  **ID_Empresa**            *referência (Cad_Empresa)* ---

  **Vigencia_Inicio**       *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                     Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente) --- convenção da Fase
                                                       0, seção 2.

  **Motivo_Vigencia**       *texto, opcional*          Por que esta versão foi criada.
  ------------------------- -------------------------- ----------------------------------------

Cad_Dimensao_Contabil_Valor

Um valor possível dentro de uma dimensão --- ex.: o centro de custo
\"Produção --- Planta 2\", ou o departamento \"Departamento Pessoal\"
dentro da dimensão \"Centro de Custo\". É também o que
Cad_Usuario_Escopo (Modulo = aprovacao, tipo valor_dimensao_contabil)
referencia para restringir a autoridade de um aprovador.

*Vigência: sim --- um valor pode ser descontinuado sem apagar o
histórico de lançamentos que o usaram.*

  --------------------- ------------------------------- ----------------------------------------
  **Campo**             **Tipo lógico**                 **Descrição / regra**

  **ID_Valor**          *identificador*                 ---

  **ID_Valor_Versao**   *identificador da versão*       Chave primária da versão (tabela física
                                                        Cad_Dimensao_Contabil_Valor_Versao).
                                                        ID_Valor é a identidade, única e
                                                        referenciada pelas outras tabelas; cada
                                                        versão guarda a sua janela de vigência
                                                        --- Fase 0, seção 2.

  **ID_Dimensao**       *referência                     ---
                        (Cad_Dimensao_Contabil)*        

  **Codigo**            *código (até 30)*               Desmembrado do antigo \"Codigo /
                                                        Descricao\" (revisão 41).

  **Descricao**         *texto*                         ---

  **ID_Valor_Pai**      *referência                     Permite hierarquia dentro da dimensão,
                        (Cad_Dimensao_Contabil_Valor,   quando fizer sentido.
                        opcional)*                      

  **Vigencia_Inicio**   *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*                          Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente) --- convenção da Fase
                                                        0, seção 2.

  **Motivo_Vigencia**   *texto, opcional*               Por que esta versão foi criada.
  --------------------- ------------------------------- ----------------------------------------

Revisão 37 --- generalização pedida por Alberto: o que era
Cad_Periodo_Contabil/Cad_Periodo_Contabil_Filial, exclusivo da
Contabilidade, vira
Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial, reaproveitado por
QUALQUER módulo do dicionário via um novo diferenciador, ID_Bloco. O
gatilho foi Gestão de Contratos (\"o período de fechamento dos contratos
tem que ser independente do contábil, pois precisa ser fechados todos os
contratos para a contabilização sem interferência de eventual alteração
no contrato\"), mas Alberto estendeu a decisão a todos os módulos: \"sim
todos os módulos tem que ter período de aberturas e ser possível
verificar em um painel único do que está em aberto, porém com períodos
independentes\... pode migrar para um mecanismo generalizado porém
indicando os blocos e teria que ter para todos os módulos\". Mesma
mecânica de sempre (cascata Empresa→Filial, fail-closed), só ganhando o
bloco como eixo --- cada módulo fecha e reabre seu próprio período, sem
qualquer relação de causa/efeito com o período de outro bloco.

Cad_Bloco_Fechamento

O catálogo dos \"blocos\" --- cada módulo do dicionário que tem controle
de período próprio. Novo nesta revisão (37): é o diferenciador que
permite a Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial (abaixo)
serem uma estrutura só, reaproveitada por todos, em vez de um cadastro
de período reinventado por módulo --- o que já tinha acontecido três
vezes de forma independente (aqui, em Cad_Rh_Periodo_Folha de Folha &
RH, e em Cad_Estoque_Periodo_Custo_Medio de Estoque, ambos aposentados
nesta revisão em favor deste catálogo, ver as notas específicas de cada
módulo).

*Vigência: não --- catálogo estrutural; um bloco descontinuado é
inativado, nunca apagado (preserva o histórico de períodos já fechados
sob ele).*

  ----------------- ----------------- ----------------------------------------
  **Campo**         **Tipo lógico**   **Descrição / regra**

  **ID_Bloco**      *identificador*   ---

  **Codigo**        *código (até 30)* Valor estável usado por referência a
                                      partir de outros módulos --- ex.:
                                      \"contabilidade\", \"folha_pagamento\",
                                      \"estoque\", \"producao\",
                                      \"expedicao\", \"compras\", \"vendas\",
                                      \"tesouraria\",
                                      \"planejamento_orcamento\",
                                      \"ativo_imobilizado\",
                                      \"gestao_contratos\", \"juridico\",
                                      \"reinf_previdenciario\",
                                      \"reinf_retencoes\". O bloco juridico
                                      (revisão 45) trava a criação e a
                                      alteração de prognóstico, de movimento
                                      de depósito judicial e de deliberação de
                                      distribuição de lucros em competência
                                      fechada. Cadastro aberto --- um bloco
                                      novo é uma linha nova, nunca uma mudança
                                      de estrutura. Os blocos
                                      reinf_previdenciario (série R-2000 da
                                      Reinf) e reinf_retencoes (série R-4000),
                                      da revisão 46, travam a criação e a
                                      alteração dos fatos de contribuição
                                      previdenciária e de retenção na fonte da
                                      competência fechada pelo R-2099 e pelo
                                      R-4099; o R-3010, que não tem indicador
                                      no R-2099, é travado pela data do
                                      espetáculo dentro do bloco
                                      reinf_previdenciario.

  **Nome**          *texto*           Nome de exibição --- ex.:
                                      \"Contabilidade\", \"Folha de
                                      Pagamento\", \"Gestão de Contratos\".

  **Ativo**         *booleano*        ---
  ----------------- ----------------- ----------------------------------------

Cad_Bloco_Fechamento_Dependencia

Nova na revisão 41, confirmada por Alberto: a sequência de fechamento
entre blocos da mesma filial e competência --- ex.: o bloco
contabilidade só fecha depois que os blocos que geram lançamento
contábil (estoque, folha, ativo imobilizado, contas a pagar/receber,
entre outros) estiverem fechados. Configurável, sem ordem fixa no
código.

*Vigência: não --- configuração.*

  ---------------------------- ------------------------ ----------------------------------------
  **Campo**                    **Tipo lógico**          **Descrição / regra**

  **ID_Bloco**                 *referência              O bloco que depende.
                               (Cad_Bloco_Fechamento)   
                               --- chave primária       
                               (composta)*              

  **ID_Bloco_Pre_Requisito**   *referência              O bloco que tem de estar fechado antes,
                               (Cad_Bloco_Fechamento)   na mesma filial e competência.
                               --- chave primária       
                               (composta)*              
  ---------------------------- ------------------------ ----------------------------------------

Cad_Periodo_Fechamento

Período de fechamento de UM bloco (ex.: um mês de competência da
Contabilidade, ou de Compras, ou de Gestão de Contratos) --- generaliza
o que até a revisão 36 só existia para a Contabilidade
(Cad_Periodo_Contabil). Continua no nível Empresa, identificando a
competência (Ano/Mes) compartilhada por todas as filiais dela para
aquele bloco especificamente; o status analítico de aberto/fechado por
filial passou para a nova Cad_Periodo_Fechamento_Filial, logo abaixo.

*Vigência: não --- o status muda por evento de fechamento, não por
vigência formal; um período reaberto é tratado como novo evento de
mudança de status.*

  --------------------------- ------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**           **Descrição / regra**

  **ID_Periodo_Fechamento**   *identificador*           ---

  **ID_Bloco**                *referência               NOVO nesta revisão (37) --- o mesmo
                              (Cad_Bloco_Fechamento)*   período de competência (Ano/Mes) de duas
                                                        empresas pode estar aberto para
                                                        \"compras\" e fechado para
                                                        \"gestão_contratos\" ao mesmo tempo; são
                                                        linhas independentes, uma por bloco.

  **ID_Empresa**              *referência               ---
                              (Cad_Empresa)*            

  **Competencia**             *competência*             Substitui o antigo \"Ano / Mes\"
                                                        (revisão 41).

  **Status**                  *enumeração {aberto,      Fechar aqui é o evento de fechamento EM
                              fechado}*                 CASCATA: gera/atualiza um
                                                        Cad_Periodo_Fechamento_Filial com
                                                        Status=fechado para cada filial da
                                                        empresa. Reabrir aqui também reabre em
                                                        cascata todas as filiais --- para
                                                        reabrir só uma, sem afetar as demais, a
                                                        reabertura é feita direto em
                                                        Cad_Periodo_Fechamento_Filial (abaixo),
                                                        não aqui.
  --------------------------- ------------------------- ----------------------------------------

Cad_Periodo_Fechamento_Filial

O status analítico de um período de fechamento, por filial ---
generaliza Cad_Periodo_Contabil_Filial (revisão 24) para qualquer bloco.
Permite reabrir pontualmente uma única filial (ex.: para lançar um
ajuste com data do próprio período fechado --- reabre, ajusta e fecha de
novo; o lançamento extemporâneo nunca exige reabertura --- revisão 41)
sem afetar o status das demais filiais da mesma empresa nem do
período-mãe. Nasce com Status=fechado para cada filial no momento em que
o fechamento em cascata é disparado em Cad_Periodo_Fechamento (acima); a
partir daí, cada linha evolui de forma independente. É esta tabela ---
filtrada por Bloco (via o período-mãe) + Filial + Competência --- que
cada módulo do dicionário consulta antes de aceitar uma entrada ou
alteração datada naquela competência; fail-closed por instrução
explícita de Alberto (mesmo princípio já usado em Cad_Rh_Periodo_Folha):
nenhuma linha para uma combinação Bloco+Filial+Competência é tratada
como aberta por omissão --- o que não está aberto está fechado. O painel
único de \"o que está em aberto\", pedido por Alberto, é uma CONSULTA
sobre esta tabela (cruzando com Cad_Bloco_Fechamento, Cad_Empresa e
Cad_Filial), nunca uma entidade nova --- mesmo princípio de nunca
guardar o que pode ser derivado já usado em todo o dicionário.

*Vigência: não --- mesmo padrão do período-mãe: o status muda por evento
de fechamento/reabertura, não por vigência formal.*

  --------------------------- --------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**             **Descrição / regra**

  **ID_Periodo_Filial**       *identificador*             ---

  **ID_Periodo_Fechamento**   *referência                 O período-mãe, no nível Empresa --- dá o
                              (Cad_Periodo_Fechamento)*   bloco (por herança) e a competência
                                                          (Ano/Mes).

  **ID_Filial**               *referência (Cad_Filial)*   ---

  **Status**                  *enumeração {aberto,        É este status --- não o de
                              fechado}*                   Cad_Periodo_Fechamento --- que cada
                                                          módulo consulta (pelo trio Bloco +
                                                          Período de Referência + Filial) para
                                                          validar se uma entrada/alteração pode
                                                          ser aceita naquela competência, naquela
                                                          filial especificamente. O que
                                                          especificamente cada bloco trava ao
                                                          fechar (só a apuração? o módulo inteiro?
                                                          com que exceções?) é detalhado no
                                                          documento do próprio módulo, não aqui
                                                          --- esta tabela só guarda o status.
  --------------------------- --------------------------- ----------------------------------------

Sequência de fechamento --- revisão 41, definida por Alberto: o
fechamento é por filial para haver uma sequência. (1) Ordem cronológica,
por filial e bloco: a competência só fecha se a anterior da mesma filial
e do mesmo bloco estiver fechada. (2) Ordem entre blocos: um bloco só
fecha depois dos seus pré-requisitos na mesma filial e competência
(Cad_Bloco_Fechamento_Dependencia). (3) Reabertura em cascata para
frente: reabrir uma competência reabre também as competências
posteriores já fechadas da mesma filial e bloco --- o saldo inicial de
cada uma depende da anterior e, no estoque, o custo médio muda o valor
das saídas das seguintes; o refechamento volta a ser cronológico e cada
fechamento regrava o seu saldo guardado. (4) A reabertura exige motivo e
pode passar pela régua (Mov_Aprovacao_Instancia.Origem_Tipo =
reabertura_periodo); se a competência já teve obrigação acessória
entregue (ECD, SPED, EFD-Reinf), o sistema avisa, e a retificação é
decisão do usuário.

Mov_Periodo_Fechamento_Evento

Nova na revisão 41. O histórico de cada fechamento e reabertura de uma
filial num bloco e competência. O Status de
Cad_Periodo_Fechamento_Filial continua sendo o estado atual; aqui fica o
caminho até ele.

*Vigência: não --- registra um evento.*

  ---------------------------- ---------------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**                    **Descrição / regra**

  **ID_Evento**                *identificador*                    ---

  **ID_Periodo_Filial**        *referência                        Índice por (ID_Periodo_Filial,
                               (Cad_Periodo_Fechamento_Filial)*   Data_Hora).

  **Tipo_Evento**              *enumeração {fechamento,           ---
                               reabertura}*                       

  **Origem_Evento**            *enumeração {manual, cascata}*     cascata: reaberta automaticamente porque
                                                                  uma competência anterior foi reaberta.

  **ID_Evento_Origem**         *referência                        Na reabertura em cascata, o evento de
                               (Mov_Periodo_Fechamento_Evento,    reabertura que a provocou.
                               opcional)*                         

  **Data_Hora**                *data/hora*                        ---

  **ID_Usuario**               *referência (Cad_Usuario)*         Quem fechou ou reabriu.

  **Motivo**                   *texto, opcional*                  Obrigatório na reabertura manual.

  **ID_Instancia_Aprovacao**   *referência                        Quando a reabertura passou pela régua de
                               (Mov_Aprovacao_Instancia,          aprovação.
                               opcional)*                         
  ---------------------------- ---------------------------------- ----------------------------------------

Cad_Plano_de_Contas

Tabela-cabeçalho que dá nome a um plano de contas --- ex.: \"Plano de
Contas Grupo Mlegate\" ou \"Plano de Contas Empresa X\" --- antes de
qualquer conta existir dentro dele. É este cabeçalho que se associa às
empresas (Cad_Plano_de_Contas_Empresa), permitindo compartilhar o plano
INTEIRO de uma vez; sem este cabeçalho, o compartilhamento teria que ser
feito conta a conta.

*Vigência: sim --- um plano pode ser reestruturado (nova versão de
nome/escopo) ao longo do tempo.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Plano_de_Contas** | *identificador* | --- |
| **ID_Plano_de_Contas_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Plano_de_Contas_Versao). ID_Plano_de_Contas é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Nome_Plano** | *texto* | Ex.: \"Plano de Contas Grupo Mlegate\", \"Plano de Contas Empresa X\". |
| **Finalidade** | *enumeração {individual, consolidado}* | Revisão 34 (documento 184, seção 7.2; D-N496 e D-N498): Revisão 34 (documento 184, seção 7.2; Q183-8): o plano consolidado do bloco K (K200) reaproveita plano e conta; a hierarquia, a natureza e o nível já existem. `individual` é o plano comum de cada empresa. Sem valor oculto: o plano diz qual é. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 34 --- campos novos: Finalidade.*

Cad_Plano_de_Contas_Empresa

Associa um Plano de Contas (cabeçalho) às empresas que o utilizam. Uma
empresa aponta para um único plano por vez; várias empresas podem
apontar para o mesmo plano (compartilhamento total do plano) ou cada uma
para o seu próprio cabeçalho (não compartilhado).

*Vigência: sim --- uma empresa pode migrar de um plano próprio para o
plano único do grupo, ou o contrário, ao longo do tempo.*

  ------------------------ ------------------------ ----------------------------------------
  **Campo**                **Tipo lógico**          **Descrição / regra**

  **ID_Plano_Empresa**     *identificador*          Adicionado na revisão 41 (chave primária
                                                    declarada). Único por
                                                    (ID_Plano_de_Contas, ID_Empresa,
                                                    Vigencia_Inicio).

  **ID_Plano_de_Contas**   *referência              ---
                           (Cad_Plano_de_Contas)*   

  **ID_Empresa**           *referência              ---
                           (Cad_Empresa)*           

  **Vigencia_Inicio**      *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                   Último dia em que esta versão vale
                                                    (inclusive). Sempre preenchida:
                                                    31/12/9999 quando o fim é indefinido
                                                    (versão vigente) --- convenção da Fase
                                                    0, seção 2.

  **Motivo_Vigencia**      *texto, opcional*        Por que esta versão foi criada.
  ------------------------ ------------------------ ----------------------------------------

Cad_Conta_Contabil

Uma conta do plano de contas --- sempre dentro de um Plano de Contas
(cabeçalho), nunca associada diretamente a uma empresa. Carrega os
parâmetros de CTA (Movimento: Diário/Médio; Saldo: Final/Histórico)
usados no cálculo multi-moeda, e um Tipo de Conta que outras telas do
sistema (ex.: baixa financeira, cadastro de conta bancária, cadastro de
item de imobilizado) usam para restringir quais contas podem ser
escolhidas em cada operação.

*Vigência: sim --- mudança de parâmetro de CTA, de tipo de conta, ou de
classificação segue o mesmo padrão de vigência das demais entidades.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta** | *identificador* | --- |
| **ID_Conta_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Conta_Contabil_Versao). ID_Conta é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Plano_de_Contas** | *referência (Cad_Plano_de_Contas)* | A conta pertence a um plano, não a uma empresa diretamente. |
| **Codigo** | *código (até 60)* | Campo próprio, separado da descrição. Guardado como o plano define, com ou sem separadores (revisão 42). |
| **Descricao** | *texto* | Campo próprio, separado do código. |
| **Natureza** | *enumeração {ativo, passivo, patrimonio_liquido, receita, despesa, custo, compensacao, outras}* | Classificação contábil fixa e universal --- não configurável, por isso mantida como enumeração simples em vez de Cad_Classe_Sistema. Revisão 43 (Bloco 2): compensacao e outras acrescentadas para fechar o mapeamento com o COD_NAT do registro I050 da ECD --- ativo = 01, passivo = 02, patrimonio_liquido = 03, receita, despesa e custo = 04 (contas de resultado), compensacao = 05 e outras = 09. |
| **ID_Tipo_Conta** | *referência (Cad_Classe_Sistema, domínio = tipo_conta)* | Ex.: Banco, Resultado, Imobilizado, Ativo Circulante --- usado para restringir a escolha de conta em telas específicas (ex.: só contas Banco numa baixa financeira; só contas Imobilizado num lançamento de ativo). |
| **ID_Tipo_Investimento** | *referência (Cad_Classe_Sistema, domínio = tipo_investimento_financeiro, opcional)* | Adicionado nesta revisão (17), pedido pela especificação do módulo Fase 2 Contas a Pagar/Receber: aplicável só quando ID_Tipo_Conta=Aplicação --- o tipo de investimento (CDB, fundo de renda fixa, LCI/LCA, poupança\...) que decide o tratamento de PIS/COFINS do rendimento apurado nessa conta (SPED Contribuições --- gancho para a futura Contabilidade & Fiscal, ainda não especificada). |
| **ID_Tipo_Movimento_CTA** | *referência (Cad_Classe_Sistema, domínio = tipo_movimento_cta)* | Diário ou Médio --- taxa usada na conversão de cada movimento da conta, quando aplicável a multi-moeda. |
| **ID_Tipo_Saldo_CTA** | *referência (Cad_Classe_Sistema, domínio = tipo_saldo_cta)* | Final ou Histórico --- contas de Imobilizado usam Histórico, nunca revalorizadas pela taxa corrente. |
| **Hierarquia** | *enumeração {sintetica, analitica}* | Só contas analíticas recebem lançamento; contas sintéticas apenas agrupam/totalizam contas abaixo delas. |
| **ID_Conta_Pai** | *referência (Cad_Conta_Contabil, opcional)* | Define a árvore sintética/analítica --- uma conta analítica aponta para sua sintética superior. |
| **ID_Bloco_Obrigacao** | *referência (Cad_Classe_Sistema, domínio = tipo_bloco_obrigacao, opcional)* | Adicionado nesta revisão (23), pedido pela consolidação da Fase 2 Contabilidade & Fiscal (seção 15): mapeia esta conta ao bloco da obrigação acessória que ela alimenta (SPED Fiscal, SPED Contribuições, ECD, ECF, Reinf, DCTFWeb, Escrituração IBS/CBS, entre outros), permitindo gerar os arquivos diretamente do plano de contas e do lançamento já existentes, sem redigitação. |
| **ID_Dimensao_Abertura_Obrigatoria** | *referência (Cad_Dimensao_Contabil, opcional)* | Adicionado nesta revisão (28), pedido pela consolidação da Fase 5 Folha & RH: quando preenchido, todo lançamento nesta conta exige um valor da dimensão indicada em Mov_Lancamento_Dimensao (seção 10) --- Alberto foi explícito de que a abertura por centro de custo/departamento é propriedade de contas específicas, não de toda a folha; contas sem esta exigência seguem lançadas só no nível de conta, como hoje. |
| **ID_Filial_Especifica** | *referência (Cad_Filial, opcional)* | Novo na revisão 3 (documento 44). Estabelecimento a que a conta é específica (0500.CNPJ_EST), quando não for da empresa toda. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 44): ID_Filial_Especifica.*

Mov_Lote_Lancamento

Um lote de lançamentos --- agrupa vários lançamentos contábeis
relacionados entre si (ex.: todos os lançamentos de uma mesma apuração,
de um mesmo documento fiscal, ou de um mesmo fechamento). É
movimentação: o lote é um evento, não um cadastro.

*Vigência: não --- é um contêiner de evento; o que muda depois de
fechado é feito por estorno, não por edição do lote.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lote** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | A filial que originou o lote --- documento fiscal, apuração, ou fechamento contábil daquele estabelecimento; dá a empresa dona (Cad_Filial.ID_Empresa) por herança. |
| **Data_Lote** | *data* | Revisão 20 (D-N343, Q96-14, Alberto, 22/10/2026): o lote vale para um só tipo, um só período de referência e uma só data. Todas as linhas de Mov_Lancamento do lote têm o mesmo ID_Tipo_Lancamento, o mesmo ID_Periodo_Referencia e a mesma Data_Lancamento, e o ERP impede gravar o lote com linhas diferentes (a validação bloqueia, não só avisa). O tipo continua na linha, sem campo novo no lote. |
| **Descricao** | *texto* | --- |
| **Status** | *enumeração {aberto, fechado}* | --- |
| **Origem_Tipo** | *enumeração {documento_fiscal, apuracao, fechamento_contabil, fechamento_estoque, provisao_comissao_venda, baixa_titulo, reversao_provisao_comissao_venda, reprogramacao_titulo, rendimento_financeiro, taxa_bancaria, emprestimo, provisao_devedor_duvidoso, reversao_devedor_duvidoso, variacao_cambial, compensacao_credito_fiscal, retencao_fonte_pagamento, retencao_fonte_recebimento, perda_credito_vencido, folha_pagamento, provisao_ferias_decimo_terceiro, depreciacao_ativo_imobilizado, manutencao_ativo_capitalizada, producao_consumo_material, producao_custo_indireto, producao_custo_mao_obra_direta, producao_custo_terceiro, producao_entrada_produto_acabado, reclassificacao_prazo_titulo, provisao_contingencia, reversao_provisao_contingencia, atualizacao_provisao_contingencia, deposito_judicial, atualizacao_deposito_judicial, levantamento_deposito_judicial, distribuicao_lucro, juros_capital_proprio, outro, reversao_provisao_encargos_folha, estorno_reversao_provisao_encargos_folha, encontro_contas, folha_externa}, opcional* | Formaliza, de forma consultável, o que a Descrição já dizia em texto livre --- mesmo padrão de referência genérica já usado em Mov_Aprovacao_Instancia.Origem_Tipo/ID_Origem. Sete valores novos nesta revisão (39), corrigindo bugs de consolidação encontrados na revisão geral de módulos pedida por Alberto: \"depreciacao_ativo_imobilizado\" e \"manutencao_ativo_capitalizada\" rotulam o lote de Mov_Ativo_Depreciacao e de Mov_Ativo_Manutencao (Classificacao_Contabil=capitalizavel) --- o cálculo e o ID_Lancamento já existiam desde a revisão 26, só faltava o mesmo rótulo consultável usado por todo o resto do dicionário (ver seção 12). \"producao_consumo_material\", \"producao_custo_indireto\", \"producao_custo_mao_obra_direta\" e \"producao_custo_terceiro\" são as quatro categorias de entrada em Estoque em Elaboração especificadas na revisão 11 do módulo de Produção (Fase 1): consumo de matéria-prima direta pela saída de estoque, transferência mensal do rateio de custo indireto, transferência da mão de obra direta apurada na área, e transferência do custo de serviço/industrialização de terceiro casada com o lançamento da própria nota fiscal --- cada uma com sua própria conta (categoria), nunca misturadas num lançamento único. \"producao_entrada_produto_acabado\" é o quinto e último elo dessa mesma cadeia, também da revisão 11 de Produção: na conclusão da ordem, a baixa do saldo acumulado nas quatro contas de Estoque em Elaboração contra a entrada em Estoque de Produto Acabado --- \"quando sai tem que baixar o elaboração e entrar no estoque de produtos acabados\", nas palavras de Alberto. \"reclassificacao_prazo_titulo\" é o lançamento de transferência entre a conta de Curto Prazo e a de Longo Prazo do mesmo título, quando sua classificação muda --- seja pela passagem do tempo (checada a cada fechamento periódico do bloco \"tesouraria\") seja por reprogramação imediata --- ver módulo de Contas a Pagar/Receber, seção 8 (ponto 9 da revisão geral). \"fechamento_estoque\" foi adicionado pedido pela especificação do módulo Fase 1 Estoque: o fechamento do período de custo médio gera um lote com esta origem. \"provisao_comissao_venda\" foi adicionado pedido pela especificação do módulo Fase 1 CRM & Vendas: o nascimento do pedido de venda (cotação aceita) gera um lote de provisão contábil pelo valor estimado de comissão/royalty. \"baixa_titulo\" e \"reversao_provisao_comissao_venda\" foram adicionados pedidos pela especificação do módulo Fase 2 Contas a Pagar/Receber: \"baixa_titulo\" é o lançamento da liquidação financeira em si (débito/crédito entre a conta de banco/caixa/aplicação e o título); \"reversao_provisao_comissao_venda\" é o lançamento que reverte a provisão registrada em \"provisao_comissao_venda\" e reconhece a obrigação efetiva a pagar, disparado pelo recebimento do cliente. \"reprogramacao_titulo\", \"rendimento_financeiro\" e \"taxa_bancaria\" foram adicionados na revisão 17, pedidos pela consolidação do mesmo módulo Fase 2 Contas a Pagar/Receber: \"reprogramacao_titulo\" é o lançamento (quando existir) do nascimento de um novo título a partir do saldo reprogramado de um título antigo; \"rendimento_financeiro\" e \"taxa_bancaria\" são, respectivamente, o crédito e o débito acessórios lançados direto numa conta de banco/aplicação, fora do fluxo normal de baixa de título. \"emprestimo\" foi adicionado na revisão 18, pedido pela mesma consolidação: o lançamento do valor recebido na contratação de um empréstimo bancário --- crédito na conta banco, contrapartida como obrigação (passivo). \"provisao_devedor_duvidoso\" e \"reversao_devedor_duvidoso\", \"variacao_cambial\", \"compensacao_credito_fiscal\", \"retencao_fonte_pagamento\" e \"retencao_fonte_recebimento\" foram adicionados nesta revisão (23), pedidos pela consolidação da Fase 2 Contabilidade & Fiscal: os dois primeiros lançam e revertem a provisão de PECLD, disparados por Mov_Titulo_Classificacao_Duvidoso (Fase 2 --- Tesouraria); \"variacao_cambial\" lança o ganho/perda cambial na liquidação de um título em moeda estrangeira; \"compensacao_credito_fiscal\" lança a aplicação de um crédito fiscal (Mov_Credito_Fiscal_Aplicacao) contra o tributo devido de um período; \"retencao_fonte_pagamento\" e \"retencao_fonte_recebimento\" lançam, respectivamente, a obrigação de recolher uma retenção que a Mlegate fez sobre um fornecedor e o crédito a compensar de uma retenção que um cliente fez sobre a Mlegate (Mov_Titulo_Retencao, Fase 2 --- Contabilidade & Fiscal, seção 11). \"perda_credito_vencido\" foi adicionado como addendum a esta mesma revisão (24), pedido pela consolidação da Fase 2 Contas a Pagar/Receber: quando Mov_Credito.Contabiliza_Na_Inclusao=true, o saldo não aplicado de um crédito é baixado automaticamente como perda contábil no momento em que sua Data_Validade vence --- mesmo padrão genérico já usado para os demais tipos de lote. \"folha_pagamento\" e \"provisao_ferias_decimo_terceiro\" foram adicionados nesta revisão (28), pedidos pela especificação do módulo Fase 5 Folha & RH: \"folha_pagamento\" é o lote gerado pela apuração de folha já contabilizada (Mov_Rh_Folha_Apuracao --- Fase 5, seção 5), com um Mov_Lancamento por perna de conta_contabil_debito/conta_contabil_credito resolvida pelo Motor de Regras (Cad_Motor_Regra_Resultado, acima); \"provisao_ferias_decimo_terceiro\" é o lote da provisão mensal desses encargos, mesmo padrão genérico já usado para \"provisao_comissao_venda\". Revisão 45 (Bloco 3): oito valores novos do Jurídico --- provisao_contingencia, reversao_provisao_contingencia e atualizacao_provisao_contingencia (provisão pelo CPC 25), deposito_judicial, atualizacao_deposito_judicial e levantamento_deposito_judicial (depósitos e garantias), distribuicao_lucro e juros_capital_proprio (deliberação de distribuição). Revisão 47 (Bloco 5): reversao_provisao_encargos_folha é a reversão da provisão de INSS e de IRRF retido da folha contra o contas a pagar, na chegada do S-5011 e do S-5012; estorno_reversao_provisao_encargos_folha é o estorno dessa reversão quando o totalizador é retificado, sempre com a descrição "Reversão de dados contabilizados". Em ambos, ID_Origem é o ID_Retorno_Cr de Mov_Esocial_Retorno_Cr (Folha & RH, revisão 18). Revisão 23 (D-N358, documento 114, Q114-3, respondida por Alberto em 26/10/2026): encontro_contas é o lote do encontro de contas entre um título a pagar e um a receber (Mov_Titulo_Encontro_Contas.ID_Lote), que até a revisão 22 usava outro; o contador acha os lançamentos de encontro e os relatórios os separam. O lote é compartilhado pelo encontro e pelas suas duas baixas (Mov_Titulo_Baixa.ID_Lote). A variação cambial realizada de um encontro em moeda continua em lote à parte, com variacao_cambial (Q114-2). Revisão 62 (documento 259; Q259-7 d, D-N712): novo valor `folha_externa`, o lote contábil de entrada da folha processada fora do ERP, gravado na confirmação do lote importado (R14); `ID_Origem` aponta `Mov_Rh_Folha_Externa_Lote`. |
| **ID_Origem** | *identificador do registro de origem, opcional* | Conforme Origem_Tipo --- ex.: o ID_Fechamento de Mov_Estoque_Fechamento_Custo_Medio (Fase 1 --- Estoque) quando Origem_Tipo=fechamento_estoque; o ID_Item de Mov_Pedido_Venda_Item (Fase 1 --- CRM & Vendas) quando Origem_Tipo=provisao_comissao_venda; o ID_Baixa de Mov_Titulo_Baixa (Fase 2 --- Contas a Pagar/Receber) quando Origem_Tipo=baixa_titulo; o ID_Item_Comissao de Mov_Pedido_Venda_Item_Comissao (ou o ID_Item, para royalty) quando Origem_Tipo=reversao_provisao_comissao_venda. Revisão 62 (documento 259): ID_Lote_Folha_Externa de Mov_Rh_Folha_Externa_Lote quando folha_externa. Revisão 63 (documento 259; R27): o lote contábil da folha externa é **um por filial** (o lote de lançamentos tem uma só filial); vários `Mov_Lote_Lancamento` apontam para o mesmo `Mov_Rh_Folha_Externa_Lote`, e o cancelamento do lote estorna todos. |
| **ID_Lote_Estornado** | *referência (Mov_Lote_Lancamento, autorreferência, opcional)* | Adicionado na revisão 47 (Bloco 5). O lote que este estorna, quando Origem_Tipo = estorno_reversao_provisao_encargos_folha. |

*Revisão 20 --- campos alterados: Data_Lote.*

*Revisão 23 --- valores de enumeração novos: Origem_Tipo (+encontro_contas).*

*Revisão 62 --- campos alterados: ID_Origem; valores de enumeração novos: Origem_Tipo (+folha_externa).*

*Revisão 63 --- campos alterados: ID_Origem.*

Mov_Lancamento

Um lançamento contábil individual --- sempre dentro de um lote, sempre
vinculado obrigatoriamente a uma conta e a uma filial. Carrega o valor
na moeda de origem (a moeda principal da transação, imutável) e o valor
já convertido na moeda funcional da empresa dona da filial. Tipo de
Lançamento separa Encerramento de Exercício do resultado apurado,
inclusive para o SPED Contábil; Período de Referência cobre lançamentos
extemporâneos, que se referem a um período diferente daquele em que
foram de fato lançados. Ganhou nesta revisão o ID_Filial, denormalizado
do lote para consulta e para o motor de regras fiscal sem depender de
join.

*Vigência: não --- o lançamento em si é imutável; corrigi-lo é lançar um
estorno, não reescrever o lançamento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Lancamento** | *identificador* | --- |
| **ID_Lote** | *referência (Mov_Lote_Lancamento)* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Denormalizado de Mov_Lote_Lancamento.ID_Filial --- a filial não muda dentro de um mesmo lote, mas é repetida aqui porque relatórios e o motor de regras fiscal costumam filtrar por lançamento, não por lote. |
| **ID_Conta** | *referência (Cad_Conta_Contabil)* | Vínculo obrigatório --- todo lançamento pertence a uma conta. |
| **ID_Tipo_Lancamento** | *referência (Cad_Classe_Sistema, domínio = tipo_lancamento_contabil)* | Revisão 20 (D-N343, Q96-13, Alberto, 22/10/2026): o domínio tipo_lancamento_contabil tem três valores --- normal; encerramento (zera as contas de resultado, em qualquer data e não só no fim do exercício; fica de fora da movimentação do mês e do resultado do período); extemporaneo (lançado no período aberto e referente a um período passado, que ID_Periodo_Referencia indica). Antes: exemplos Normal, Encerramento de Exercício, entre outros --- necessário para excluir o encerramento na apuração do resultado do período e para a separação exigida no SPED Contábil. |
| **Data_Lancamento** | *data* | Data em que o lançamento foi de fato lançado no sistema. |
| **ID_Periodo_Referencia** | *referência (Cad_Periodo_Fechamento, ID_Bloco=\"contabilidade\")* | Competência a que este lançamento se refere --- pode ser um período FECHADO anterior ao da Data_Lancamento, no caso de um ajuste extemporâneo lançado no exercício corrente sobre período já encerrado. Renomeado nesta revisão (37) de Cad_Periodo_Contabil para o mecanismo generalizado --- sem mudança de comportamento aqui, sempre bloco=\"contabilidade\". Revisão 41, definição de Alberto: o lançamento extemporâneo não altera o passado --- é feito no período aberto e só se refere ao período passado, para o SPED saber a que competência diz respeito; compõe o saldo do período aberto em que foi lançado, e o saldo guardado do período de referência (Mov_Saldo_Contabil) não é tocado. Um lançamento com data num período fechado é outro caso: exige reabrir o período, lançar e fechar de novo. Revisão 20 (D-N343, Q96-13): no tipo extemporaneo o período de referência é obrigatório e indica a competência a que o lançamento se refere, para o SPED Contábil (Alberto, 22/10/2026: "isto também vai ser usado no SPED Contábil"); nos tipos normal e encerramento é o período da Data_Lancamento. Não entra campo novo: o tipo e o período já existem na linha. |
| **Operador_DC** | *enumeração {D, C}* | Débito ou crédito --- mantido como enumeração fixa de dois valores (não um domínio de Cad_Classe_Sistema), por ser um primitivo contábil universal que não varia por empresa nem cresce com o tempo. |
| **ID_Moeda_Origem** | *referência (Cad_Moeda)* | A moeda principal da transação --- imutável depois de lançado. |
| **Valor_Moeda_Origem** | *número* | Valor na moeda de origem, imutável. |
| **Valor_Moeda_Funcional** | *número* | Valor convertido para a moeda funcional da empresa dona da filial (Cad_Filial.ID_Empresa → Cad_Empresa.ID_Moeda_Funcional) no momento do lançamento --- guardado como um snapshot, para não depender de recalcular se a moeda funcional da empresa mudar depois. |
| **Historico** | *texto* | Texto do lançamento --- descreve o fato que originou o lançamento. Revisão 34 (documento 184, seção 5; Q183-6): quando o lançamento escolhe um histórico padrão (`ID_Historico_Padrao`), este campo é o complemento (`TXT_COMPL_HIST` do I250). |
| **Valor_Moeda_Nacional** | *número, opcional* | Revisão 34 (documento 184, seção 2.3; D-N496 e D-N498): Valor da partida **reconhecido e mensurado em reais** (IN RFB 1.700, arts. 286 e 287). Vai para `VL_DC` do I250. Pode ser zero onde só a contabilidade funcional tem o fato. Só em empresa com moeda funcional diferente do real (habilitação `ecd_moeda_funcional`). O ERP sugere o valor pela série de cotação e o contador confirma (Q184-1). |
| **Valor_Funcional_Em_Reais** | *número, opcional* | Revisão 34 (documento 184, seção 2.3; D-N496 e D-N498): `Valor_Moeda_Funcional` convertido para reais pela regra societária. Vai para `VL_DC_MF` do I250. O ERP sugere pela série de cotação e o contador confirma. |
| **Taxa_Conversao_Reais** | *número, opcional* | Revisão 34 (documento 184, seção 2.3; D-N496 e D-N498): A taxa usada na conversão para reais, para a auditoria do valor. Origem: `Cad_Serie_Cotacao` e `Mov_Serie_Cotacao_Valor`. Regra do Motor (aviso, nunca bloqueio): em cada lote, débitos e créditos fecham em cada base (moeda funcional, valor nacional e valor funcional em reais); `VL_LCTO_MF` do I200 é derivado da soma dos débitos da base funcional em reais. |
| **ID_Historico_Padrao** | *referência (Cad_Historico_Padrao), opcional* | Revisão 34 (documento 184, seção 2.3; D-N496 e D-N498): `COD_HIST_PAD` do I250 (documento 184, seção 5; Q183-6). `Historico` passa a ser o complemento (`TXT_COMPL_HIST`). |

*Revisão 20 --- campos alterados: ID_Tipo_Lancamento, ID_Periodo_Referencia.*

*Revisão 34 --- campos novos: Valor_Moeda_Nacional, Valor_Funcional_Em_Reais, Taxa_Conversao_Reais, ID_Historico_Padrao; campos alterados: Historico.*

Mov_Lancamento_Dimensao

O vínculo, em cada lançamento contábil, entre o lançamento e os valores
de dimensão que ele carrega --- o \"bloco de dimensões\" citado desde o
início da contextualização. Fica puramente como associação N:N: qual
dimensão (ex.: Centro de Custo) e qual item dentro dela (ex.:
Departamento Pessoal) --- os campos de débito/crédito e histórico
pertencem ao lançamento (Mov_Lancamento), não a este vínculo.

*Vigência: não --- o lançamento em si é imutável; corrigi-lo é lançar um
estorno, não reescrever a dimensão.*

  ------------------- -------------------------------- ----------------------------------------
  **Campo**           **Tipo lógico**                  **Descrição / regra**

  **ID_Lancamento**   *referência (Mov_Lancamento) --- ---
                      chave primária (composta)*       

  **ID_Dimensao**     *referência                      ---
                      (Cad_Dimensao_Contabil) ---      
                      chave primária (composta)*       

  **ID_Valor**        *referência                      ---
                      (Cad_Dimensao_Contabil_Valor)*   
  ------------------- -------------------------------- ----------------------------------------

Mov_Lancamento_CTA

Os lançamentos gerados especificamente pelo cálculo de CTA (Ajuste
Acumulado de Conversão) --- a mecânica de Movimento (Diário/Médio) e
Saldo (Final/Histórico) já detalhada para o multi-moeda. Cada apuração
de CTA gera um Mov_Lancamento normal (o lançamento contábil em si, na
conta destinada ao CTA), e este registro guarda o detalhe do cálculo que
originou aquele lançamento --- qual conta original, qual moeda de CTA, e
se o ajuste é de movimento ou de saldo.

*Vigência: não --- é o registro de um cálculo de apuração; uma correção
é um novo cálculo/lançamento, não uma reescrita deste.*

  --------------------------- ------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                **Descrição / regra**

  **ID_Lancamento_CTA**       *identificador*                ---

  **ID_Lancamento**           *referência (Mov_Lancamento)*  O lançamento contábil gerado por este
                                                             ajuste de CTA.

  **ID_Conta_Origem**         *referência                    A conta cujo movimento/saldo está sendo
                              (Cad_Conta_Contabil)*          ajustado --- não a conta destinada ao
                                                             CTA em si, que já está em
                                                             ID_Lancamento.ID_Conta.

  **ID_Moeda_CTA**            *referência (Cad_Moeda)*       A moeda de conversão para a qual este
                                                             ajuste está sendo calculado.

  **Tipo_Ajuste**             *enumeração {movimento,        Segue a mesma distinção já parametrizada
                              saldo}*                        em Cad_Conta_Contabil
                                                             (Tipo_Movimento_CTA / Tipo_Saldo_CTA).

  **ID_Periodo_Referencia**   *referência                    O período de apuração do CTA ---
                              (Cad_Periodo_Fechamento,       renomeado nesta revisão (37), mesma
                              ID_Bloco=\"contabilidade\")*   observação do campo equivalente em
                                                             Mov_Lancamento, acima.

  **Valor_Ajuste**            *número*                       ---
  --------------------------- ------------------------------ ----------------------------------------

Mov_Saldo_Contabil

Nova na revisão 41 (seção 2.4). O saldo de cada conta analítica, por
filial e competência, gravado no fechamento do bloco contabilidade.
Valores na moeda funcional, com sinal: positivo = devedor, negativo =
credor. Alimenta balancete, balanço, DRE, ECD (registros I155 e I355) e
ECF. Nunca digitado nem editado; só regravado se o período for reaberto.

*Vigência: não --- é o retrato de um período fechado; só é regravado se
o período for reaberto.*

  ------------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**                    **Descrição / regra**

  **ID_Saldo_Contabil**                *identificador*                    ---

  **ID_Filial**                        *referência (Cad_Filial)*          ---

  **ID_Conta**                         *referência (Cad_Conta_Contabil)*  Só conta analítica --- a sintética soma
                                                                          as analíticas abaixo dela.

  **Competencia**                      *competência*                      Único por (ID_Filial, ID_Conta,
                                                                          Competencia), que também é o índice
                                                                          principal.

  **ID_Periodo_Filial**                *referência                        O fechamento que gerou este saldo.
                                       (Cad_Periodo_Fechamento_Filial)*   

  **Saldo_Inicial**                    *número*                           Igual ao Saldo_Final da competência
                                                                          anterior --- guardado para não precisar
                                                                          ler a linha anterior.

  **Total_Debitos**                    *número*                           ---

  **Total_Creditos**                   *número*                           ---

  **Saldo_Final**                      *número*                           Saldo_Inicial + Total_Debitos −
                                                                          Total_Creditos.

  **Saldo_Final_Antes_Encerramento**   *número*                           O saldo sem os lançamentos de
                                                                          encerramento do exercício
                                                                          (ID_Tipo_Lancamento = encerramento) ---
                                                                          o que a DRE e o registro I355 da ECD
                                                                          precisam.

  **Data_Hora_Geracao**                *data/hora*                        Quando foi gravado, ou regravado depois
                                                                          de uma reabertura do período.
  ------------------------------------ ---------------------------------- ----------------------------------------

Mov_Saldo_Contabil_Dimensao

Nova na revisão 41. O mesmo saldo, aberto por valor de dimensão (centro
de custo, departamento etc.) --- os relatórios gerenciais por centro de
custo são os mais pesados de recalcular.

*Vigência: não.*

  ------------------------------------ -------------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**                  **Descrição / regra**

  **ID_Saldo_Contabil_Dimensao**       *identificador*                  ---

  **ID_Saldo_Contabil**                *referência                      A linha de conta, filial e competência
                                       (Mov_Saldo_Contabil)*            que esta abre.

  **ID_Dimensao**                      *referência                      ---
                                       (Cad_Dimensao_Contabil)*         

  **ID_Valor**                         *referência                      Único por (ID_Saldo_Contabil,
                                       (Cad_Dimensao_Contabil_Valor)*   ID_Dimensao, ID_Valor).

  **Saldo_Inicial**                    *número*                         Mesmo significado de Mov_Saldo_Contabil.

  **Total_Debitos**                    *número*                         Mesmo significado de Mov_Saldo_Contabil.

  **Total_Creditos**                   *número*                         Mesmo significado de Mov_Saldo_Contabil.

  **Saldo_Final**                      *número*                         Mesmo significado de Mov_Saldo_Contabil.

  **Saldo_Final_Antes_Encerramento**   *número*                         Mesmo significado de Mov_Saldo_Contabil.
  ------------------------------------ -------------------------------- ----------------------------------------

11\. GED

Comportamento variável por classe de documento --- versionamento, ciclo
de vida, retenção --- modelado como atributo da classe, não como tabela
separada por tipo de documento.

Cad_Documento_Classe

Define o comportamento de uma classe de documento --- se tem
versionamento, se tem ciclo de vida, e o prazo de retenção padrão.

*Vigência: não --- é configuração da classe; a vigência relevante é a do
documento e da versão, abaixo.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Documento_Classe**      *identificador*              ---

  **Nome**                     *texto*                      Ex.: \"XML fiscal\", \"Contrato\",
                                                            \"Desenho técnico\", \"Registro
                                                            Fotográfico de Inspeção\" (adicionado
                                                            nesta revisão --- 26 --- como exemplo,
                                                            pedido pela especificação dos módulos
                                                            Fase 1 Expedição e Compras, seção 14),
                                                            \"Relatório\" (este último, por
                                                            definição, não vira documento de GED).

  **Retencao_Padrao_Anos**     *número*                     Ex.: 5 anos para XML.

  **Tem_Versionamento**        *booleano*                   Verdadeiro para contrato e desenho
                                                            técnico; falso para XML (que usa
                                                            complemento, não versão).

  **Tem_Ciclo_Vida**           *booleano*                   Verdadeiro quando faz sentido um status
                                                            como rascunho/vigente/cancelado.

  **Marco_Inicial_Retencao**   *enumeração {data_documento, De onde o prazo em anos passa a contar.
                               inicio_exercicio_seguinte,   
                               desligamento,                
                               encerramento_contrato,       
                               encerramento_processo,       
                               encerramento_vigencia,       
                               quitacao}*                   

  **Fundamento_Legal**         *texto, opcional*            Norma que fixa o prazo.

  **ID_Categoria_Sensivel**    *referência                  Classe de documento sensível (Fase 0,
                               (Cad_Classe_Sistema, domínio seção 13).
                               = categoria_dado_sensivel,   
                               opcional)*                   
  ---------------------------- ---------------------------- ----------------------------------------

Cad_Documento

Um documento armazenado, de qualquer classe.

*Vigência: não diretamente --- o versionamento, quando existe, vive em
Cad_Documento_Versao.*

  --------------------------- ------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**           **Descrição / regra**

  **ID_Documento**            *identificador*           ---

  **ID_Documento_Classe**     *referência               ---
                              (Cad_Documento_Classe)*   

  **Status**                  *enumeração {rascunho,    ---
                              vigente, cancelado} (só   
                              quando a classe tem ciclo 
                              de vida)*                 

  **Data_Upload**             *data/hora*               ---

  **Caminho_Armazenamento**   *texto*                   ---
  --------------------------- ------------------------- ----------------------------------------

Cad_Documento_Versao

Só para classes com versionamento (contrato, desenho técnico) --- cada
versão tem sua própria janela de vigência, para que o sistema saiba qual
versão valia em cada período.

*Vigência: sim --- é o exemplo direto de versionamento com vigência
declarada, distinto de \"qual é a versão mais recente\".*

  ------------------------- -------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**      **Descrição / regra**

  **ID_Documento_Versao**   *identificador*      ---

  **ID_Documento**          *referência          ---
                            (Cad_Documento)*     

  **Data_Versao**           *data/hora*          Quando esta versão foi criada/trocada.

  **ID_Usuario**            *referência          Quem fez a mudança de versão.
                            (Cad_Participante,   
                            classe funcionário)* 

  **Vigencia_Inicio**       *data*               Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*               Último dia em que esta versão vale
                                                 (inclusive). Sempre preenchida:
                                                 31/12/9999 quando o fim é indefinido
                                                 (versão vigente) --- convenção da Fase
                                                 0, seção 2.

  **Motivo_Vigencia**       *texto, opcional*    Por que esta versão foi criada.
  ------------------------- -------------------- ----------------------------------------

Cad_Documento_Complemento

Para classes sem versionamento, como XML --- um complemento coexiste com
o original em vez de substituí-lo (ex.: XML de cancelamento, evento
adicional).

*Vigência: não.*

  ------------------------------ ------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**     **Descrição / regra**

  **ID_Documento_Complemento**   *identificador*     ---

  **ID_Documento**               *referência         ---
                                 (Cad_Documento)*    

  **Tipo**                       *enumeração         ---
                                 {cancelamento,      
                                 evento_adicional,   
                                 outro}*             
  ------------------------------ ------------------- ----------------------------------------

Cad_Documento_Vinculo

Um documento pode alimentar mais de um módulo a partir da mesma origem
única --- múltiplos vínculos, nunca múltiplas cópias do documento.

*Vigência: não.*

  ------------------------------- ------------------ ----------------------------------------
  **Campo**                       **Tipo lógico**    **Descrição / regra**

  **ID_Documento_Vinculo**        *identificador*    ---

  **ID_Documento**                *referência        ---
                                  (Cad_Documento)*   

  **Modulo_Destino**              *texto*            Ex.: \"estoque\", \"fiscal\",
                                                     \"contábil\", \"tesouraria\".

  **Entidade_Relacionada_Tipo**   *texto*            Desmembrado na revisão 41: qual entidade
                                                     o documento alimenta.

  **ID_Entidade_Relacionada**     *referência        A entidade daquele módulo alimentada por
                                  genérica*          este documento.
  ------------------------------- ------------------ ----------------------------------------

Reaproveitado nesta revisão (28) pela especificação do módulo Fase 5
Folha & RH, mesmo mecanismo já usado pela Fase 1 Expedição para foto de
inspeção --- sem campo novo, só novos valores de
Modulo_Destino/Entidade_Relacionada_Tipo: documento de
curso/treinamento/exame médico anexado a Mov_Rh_Ficha_Evento; RG/CTPS
anexados a Cad_Vinculo_Emprego; e, também nesta revisão, contrato social
e demais documentos societários anexados diretamente a Cad_Participante
--- este último não é exclusivo de colaborador, vale para qualquer
participante (fornecedor, cliente, colaborador) que precise reter
documento societário.

Cad_Documento_Retencao

Controla quando um documento pode ser descartado --- sempre sujeito a
aprovação prévia, e a retenção pode ser estendida por processo judicial.

*Vigência: não.*

  ------------------------------- ------------------ -----------------------------------------------
  **Campo**                       **Tipo lógico**    **Descrição / regra**

  **ID_Documento_Retencao**       *identificador*    ---

  **ID_Documento**                *referência        ---
                                  (Cad_Documento)*   

  **Data_Vencimento_Retencao**    *data, opcional    Calculada a partir de
                                  --- calculada e    Cad_Documento_Classe.Retencao_Padrao_Anos.
                                  armazenada*        Revisão 45: opcional. Fica vazia enquanto o
                                                     marco
                                                     (Cad_Documento_Classe.Marco_Inicial_Retencao)
                                                     não aconteceu --- o desligamento, o
                                                     encerramento do contrato ou do processo ---;
                                                     quando o evento acontece, o sistema a calcula e
                                                     a armazena, lendo a data no registro apontado
                                                     por Cad_Documento_Vinculo.

  **ID_Processo**                 *referência        Revisão 45 (Bloco 3): substitui o antigo
                                  (Cad_Processo,     booleano Sob_Processo_Judicial. O processo,
                                  opcional)*         judicial ou administrativo, que mantém o
                                                     documento sob guarda: o sistema calcula a
                                                     guarda suspensa enquanto o processo estiver em
                                                     andamento ou suspenso (Fase 8 --- Jurídico,
                                                     seção 2). Suspende o vencimento até o
                                                     encerramento do processo.

  **Status_Aprovacao_Descarte**   *enumeração        Descarte nunca é automático, mesmo vencido.
                                  {nao_solicitado,   
                                  pendente,          
                                  aprovado,          
                                  rejeitado}*        
  ------------------------------- ------------------ -----------------------------------------------

Marco inicial da guarda (revisão 45)

Retencao_Padrao_Anos já existia, mas não dizia de quando o prazo conta,
e cada norma conta de um marco diferente. Cad_Documento_Classe passa a
ter Marco_Inicial_Retencao (data do documento, início do exercício
seguinte, desligamento, encerramento do contrato, encerramento do
processo, encerramento da vigência ou quitação), Fundamento_Legal e
ID_Categoria_Sensivel. Prazos sugeridos para carga inicial, todos a
confirmar pelo jurídico (só o prazo do CTN e o da NR-7 vêm de norma
conferida): documento fiscal e contábil, 5 anos a partir do início do
exercício seguinte; prontuário ocupacional (PCMSO, ASO, laudos), 20 anos
a partir do desligamento; PPP e laudos ambientais, conforme a norma
previdenciária, a partir do desligamento; contrato, 10 anos a partir do
encerramento do contrato; peças e decisões de processo, conforme a área,
a partir do encerramento do processo.

12\. Ativo Imobilizado e Manutenção

Novo transversal nesta revisão (26), pedido pela consolidação de dois
módulos ao mesmo tempo: Expedição, onde Alberto corrigiu a Nota da
Revisão 1 sobre frota própria --- \"precisa ter o controle de frota
própria que é um item de imobilizado, e tem que ter controle de
manutenção, que não difere de uma manutenção de máquina de produção\"
---; e Produção, que já apurava custo de \"Máquinas Próprias\" (seção 9
daquele documento) sem nunca ter modelado a máquina em si como ativo
controlado. O Documento Analítico (visão geral) já esboçava, em nível
conceitual, um módulo futuro de Imobilizado --- ativo alimentado por
nota de compra ou por imobilizado em andamento, classificado por
tipo/classe com regra de depreciação padrão sobreponível por ativo
individual, múltiplas depreciações simultâneas (fiscal, acelerada,
gerencial) replicadas em todas as moedas de CTA sempre à taxa histórica
de aquisição --- mas nunca chegou a ser detalhado com campos e
comportamento; esta seção constrói essa base, aqui na Fase 0 e não como
módulo de negócio à parte, para que Produção e Expedição (e qualquer
módulo futuro) referenciem o MESMO cadastro em vez de cada um inventar o
seu --- mesmo princípio de cadastro único já usado para Participante,
Produto/Serviço e Documento (seção 11).

Cad_Ativo_Imobilizado_Classe

Define o comportamento padrão de uma classe de ativo --- vida útil e,
quando aplicável, o tipo de contador de uso que baliza o ciclo de
manutenção preventiva.

*Vigência: sim --- mudar o padrão da classe não reescreve
Vida_Util_Meses já fixada individualmente num ativo cadastrado sob ela,
só passa a valer para ativos novos.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ativo_Classe** | *identificador* | --- |
| **ID_Ativo_Classe_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Ativo_Imobilizado_Classe_Versao). ID_Ativo_Classe é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Nome** | *texto* | Ex.: \"Veículo\", \"Máquina de Produção\", \"Equipamento de Informática\", \"Imóvel\". |
| **Vida_Util_Padrao_Meses** | *número* | Herdada pelos ativos desta classe, sobreponível individualmente em Cad_Ativo_Imobilizado (abaixo). Revisão 55 (documento 247; D-N634): é só a **vida padrão** (última opção na ordem: parâmetro do ativo, linha do grupo, vida padrão). A vida útil e o residual **por tipo de depreciação** ficam em `Cad_Ativo_Imobilizado_Classe_Depreciacao`, uma linha por grupo de bem e tipo; o grupo é quem decide quais tipos valem e qual é o principal fiscal e o gerencial (C368, C373). |
| **Tipo_Contador** | *enumeração {nenhum, km, horas}, opcional* | Se esta classe usa um contador de uso como base do ciclo de manutenção preventiva --- km para veículo, horas para máquina de produção, nenhum para um ativo sem uso mensurável dessa forma (ex.: imóvel). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 55 --- campos alterados: Vida_Util_Padrao_Meses.*

Cad_Ativo_Imobilizado

Um ativo individual controlado --- a unidade que Produção (máquina
própria) e Expedição (veículo de frota) referenciam, cada um a partir do
seu próprio módulo.

*Vigência: não --- o ativo nasce uma vez; correções de cadastro editam a
própria linha.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ativo** | *identificador* | --- |
| **ID_Ativo_Classe** | *referência (Cad_Ativo_Imobilizado_Classe)* | --- |
| **ID_Filial** | *referência (Cad_Filial, opcional)* | --- |
| **Descricao** | *texto* | Identificação livre --- placa do veículo, tag/número de patrimônio do equipamento. |
| **ID_Conta_Contabil** | *referência (Cad_Conta_Contabil, ID_Tipo_Conta = Imobilizado)* | Mesma trava já existente em Cad_Conta_Contabil (seção 10): só uma conta do tipo Imobilizado pode ser escolhida aqui. |
| **Data_Aquisicao** | *data* | --- |
| **Valor_Aquisicao** | *número* | A base original de depreciação --- nunca reescrita; um valor capitalizado depois (Mov_Ativo_Manutencao, abaixo) é uma base SEPARADA, não um ajuste deste campo. |
| **Vida_Util_Meses** | *número, opcional* | Sobrescreve Cad_Ativo_Imobilizado_Classe.Vida_Util_Padrao_Meses quando preenchido. |
| **Data_Baixa** | *data, opcional* | Quando o ativo é alienado/descartado. |
| **Codigo_Individual_Bem** | *código (até 60), opcional* | Novo na revisão 3 (documento 37). COD_IND_BEM do registro 0300: código individualizado do bem ou componente, único; vazio usa o identificador do ativo. |
| **Identificacao_Bem** | *enumeração {bem, componente}, opcional* | Novo na revisão 3 (documento 37). IDENT_MERC do 0300: bem ou componente de um bem. |
| **ID_Ativo_Principal** | *referência (Cad_Ativo_Imobilizado, autorreferência, opcional)* | Novo na revisão 3 (documento 37). COD_PRNC do 0300: bem principal, quando o ativo é componente. |
| **ID_Dimensao_Contabil_Valor_Centro_Custo** | *referência (Cad_Dimensao_Contabil_Valor, opcional)* | Novo na revisão 3 (documento 37). COD_CCUS do 0305: centro de custo em que o bem é utilizado. |
| **Funcao_Bem** | *texto, opcional* | Novo na revisão 3 (documento 37). FUNC do 0305: função do bem. |
| **ID_Item_Nota_Entrada_Origem** | *referência (Mov_Nota_Fiscal_Entrada_Item, opcional)* | Novo na revisão 3 (documento 44). Item da nota de aquisição do bem; dele vêm origem, fornecedor, NCM e CST do crédito (F120 e F130). |
| **Data_Inicio_Depreciacao** | *data, opcional* | Revisão 55 (documento 247; D-N631 a D-N635): C365 e C368 (d): o parâmetro "depreciar a partir de": o mês em que o bem entra em uso (IN RFB 1.700/2017, art. 121, § 2º: instalado, posto em serviço ou em condições de produzir). O bem pode ser comprado e usado meses depois; **vazio usa `Data_Aquisicao`**. É o primeiro mês de quota (**cota cheia no mês**, sem proporção por dia; art. 123, § 2º) e a data pela qual vale a linha do grupo de bem (`Cad_Ativo_Imobilizado_Classe_Depreciacao`, vigente nesta data). Para o bem **componente** com bem principal (nota (3) do Anexo III, documento 248, C373 c): vazio significa que a parte avulsa ainda **não foi incorporada** e não deprecia; a data da incorporação o faz depreciar, pelo restante da vida do bem principal. |
| **Coeficiente_Turnos** | *número, opcional* | Revisão 55 (documento 247; D-N631 a D-N635): C367: 1,5 (dois turnos) ou 2,0 (três turnos); vazio é um turno. Só os tipos de depreciação com cálculo "linear com turnos" o leem (por exemplo, a acelerada por turnos); o Motor avisa se o valor for outro. |
| **ID_Taxa_Depreciacao_Cbs** | *referência (Cad_Taxa_Depreciacao_Cbs), opcional* | Revisão 55 (documento 247; D-N631 a D-N635): Q247-7: a linha do Anexo I do Decreto 12.955/2026 (art. 48, § 1º) que o ativo aponta, usada só no crédito de CBS do ativo da cooperativa (`Mov_Cooperativa_Transferencia_Credito.Valor_Creditos_Depreciacao_Ativo`): taxa anual dividida por 12 (regra provisória, C157, parte c). **Não é tipo de depreciação.** O Motor sugere pela NCM da nota de aquisição e o usuário confirma na linha (como na habilitação do REIDI, D-N269). |

*Revisão 3 --- campos novos (documento 37): Codigo_Individual_Bem, Identificacao_Bem, ID_Ativo_Principal, ID_Dimensao_Contabil_Valor_Centro_Custo, Funcao_Bem; campos novos (documento 44): ID_Item_Nota_Entrada_Origem.*

*Revisão 55 --- campos novos: Data_Inicio_Depreciacao, Coeficiente_Turnos, ID_Taxa_Depreciacao_Cbs.*

Mov_Ativo_Contador

Uma leitura do contador de uso de um ativo --- odômetro de um veículo,
horímetro de uma máquina.

*Vigência: não --- evento; a leitura mais recente prevalece.*

  --------------------- -------------------------- ----------------------------------------
  **Campo**             **Tipo lógico**            **Descrição / regra**

  **ID_Contador**       *identificador*            ---

  **ID_Ativo**          *referência                ---
                        (Cad_Ativo_Imobilizado)*   

  **Data_Hora**         *data/hora*                ---

  **Valor_Acumulado**   *número*                   Leitura acumulada --- a mais recente é a
                                                   válida para efeito do ciclo de
                                                   manutenção preventiva (abaixo); este
                                                   documento não modela retrocesso/correção
                                                   de leitura.
  --------------------- -------------------------- ----------------------------------------

Cad_Ativo_Imobilizado_Plano_Manutencao

O ciclo de manutenção preventiva de um ativo --- km, horas, ou dias.

*Vigência: sim --- um plano pode mudar de intervalo ao longo do tempo
(ex.: fabricante revisa a recomendação), histórico preservado.*

  --------------------- -------------------------- --------------------------------------------
  **Campo**             **Tipo lógico**            **Descrição / regra**

  **ID_Plano**          *identificador*            ---

  **ID_Ativo**          *referência                ---
                        (Cad_Ativo_Imobilizado)*   

  **Tipo_Ciclo**        *enumeração {km, horas,    km e horas exigem
                        dias}*                     Cad_Ativo_Imobilizado_Classe.Tipo_Contador
                                                   compatível e leituras em Mov_Ativo_Contador;
                                                   dias não depende de contador, só de
                                                   calendário.

  **Intervalo**         *número*                   A cada quantos km/horas/dias.

  **Descricao**         *texto, opcional*          Ex.: \"troca de óleo\", \"revisão geral\".

  **Vigencia_Inicio**   *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*                     Último dia em que esta versão vale
                                                   (inclusive). Sempre preenchida: 31/12/9999
                                                   quando o fim é indefinido (versão vigente)
                                                   --- convenção da Fase 0, seção 2.

  **Motivo_Vigencia**   *texto, opcional*          Por que esta versão foi criada.
  --------------------- -------------------------- --------------------------------------------

Mov_Ativo_Manutencao

Um evento de manutenção sobre um ativo --- preventiva (dentro do ciclo
planejado) ou corretiva (por um problema que aconteceu).

*Vigência: não --- evento; uma correção de valor/classificação é um novo
registro, não uma reescrita.*

  ---------------------------- -------------------------- -------------------------------------------
  **Campo**                    **Tipo lógico**            **Descrição / regra**

  **ID_Manutencao**            *identificador*            ---

  **ID_Ativo**                 *referência                ---
                               (Cad_Ativo_Imobilizado)*   

  **Tipo**                     *enumeração {preventiva,   ---
                               corretiva}*                

  **Data**                     *data*                     ---

  **Descricao**                *texto*                    O serviço realizado (preventiva) ou o
                                                          problema relatado (corretiva).

  **Valor_Total**              *número*                   Informado diretamente nesta revisão --- não
                                                          linkado item a item a
                                                          Mov_Nota_Fiscal_Entrada_Item (Compras); ver
                                                          Notas.

  **Classificacao_Contabil**   *enumeração                Adicionado nesta revisão, pedido
                               {capitalizavel, despesa}*  explicitamente por Alberto: capitalizavel
                                                          quando o valor deve aumentar a base
                                                          depreciável do ativo (abaixo); despesa
                                                          quando é um custo/despesa do próprio
                                                          período, sem afetar o valor contábil do
                                                          ativo.

  **ID_Lancamento**            *referência                O lançamento contábil gerado --- despesa
                               (Mov_Lancamento,           direta quando
                               opcional)*                 Classificacao_Contabil=despesa;
                                                          contrapartida de capitalização quando
                                                          =capitalizavel. Corrigido nesta revisão
                                                          (39): o Mov_Lote_Lancamento que contém este
                                                          lançamento carrega
                                                          Origem_Tipo=manutencao_ativo_capitalizada
                                                          --- antes deste rótulo existir, o lote
                                                          nascia sem nenhuma origem consultável,
                                                          mesmo bug encontrado na revisão geral de
                                                          módulos pedida por Alberto (seção 10).
  ---------------------------- -------------------------- -------------------------------------------

Mov_Ativo_Depreciacao

Um lançamento de depreciação de um ativo, por tipo e por período --- a
base pode ser a aquisição original do ativo ou uma manutenção
capitalizada.

*Vigência: não --- evento por período; uma correção é um lançamento de
ajuste, não uma reescrita.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Depreciacao** | *identificador* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | --- |
| **ID_Manutencao_Origem** | *referência (Mov_Ativo_Manutencao, opcional)* | Preenchido quando esta depreciação é de uma base originada por manutenção capitalizada (Classificacao_Contabil=capitalizavel, acima) em vez da aquisição original do ativo --- permite as duas bases (aquisição e manutenção) depreciarem em paralelo, cada uma com seu próprio saldo. |
| **ID_Tipo_Depreciacao** | *referência (Cad_Tipo_Depreciacao)* | Revisão 55 (documento 247; D-N631 a D-N635): **substitui o antigo `Tipo_Depreciacao`** (lista fixa {fiscal, acelerada, gerencial}) por uma referência ao catálogo `Cad_Tipo_Depreciacao`: a empresa cadastra quantos tipos quiser (fiscal, gerencial, acelerada, incentivada, de gestão), todos **correndo em paralelo e de forma independente** (vida útil, residual e saldo próprios), e cada tipo decide se lança na contabilidade (`Cad_Tipo_Depreciacao.Gera_Lancamento`; só o gerencial lança na carga inicial, os demais ficam sem `ID_Lancamento`). O registro continua único por ativo, base (aquisição ou manutenção), tipo e período. A quota do mês é o saldo depreciável dividido pelos meses que faltam, em cota cheia; mês fechado não muda (correção é lançamento de ajuste). As três depreciações simultâneas do Documento Analítico viram três linhas do catálogo. |
| **Periodo** | *competência* | --- |
| **Valor_Depreciado** | *número* | --- |
| **ID_Lancamento** | *referência (Mov_Lancamento, opcional)* | O lançamento contábil gerado numa conta de Imobilizado (Tipo_Saldo_CTA=Histórico, seção 10) --- a réplica em cada moeda de CTA é automática, mesmo mecanismo (Mov_Lancamento_CTA) já usado para toda conta desse tipo, sem estrutura nova aqui. Corrigido nesta revisão (39): o Mov_Lote_Lancamento que contém este lançamento carrega Origem_Tipo=depreciacao_ativo_imobilizado --- mesmo bug de rótulo ausente encontrado na revisão geral de módulos pedida por Alberto (seção 10). |

*Revisão 55 --- campos renomeados: Tipo_Depreciacao para ID_Tipo_Depreciacao.*

*Comportamento de aplicação --- fechamento de período (revisão 37):
Ativo Imobilizado ganha seu próprio bloco
(Cad_Bloco_Fechamento.Codigo=\"ativo_imobilizado\", seção 10). Com o
período fechado para uma Filial+Competência, nenhum novo
Mov_Ativo_Depreciacao pode ser gerado ou alterado com Periodo dentro
dela --- mesmo princípio universal que Alberto confirmou para os demais
blocos (o fechado protege o passado, sem checagem de pendência antes de
fechar, já que a depreciação é um cálculo mensal pontual, sem processo
de conferência que fique em aberto).*

*Comportamento de aplicação --- ciclo de manutenção: para Tipo_Ciclo=km
ou horas, o sistema compara o Valor_Acumulado mais recente em
Mov_Ativo_Contador com o valor registrado na última
Mov_Ativo_Manutencao(Tipo=preventiva) mais o Intervalo do plano; para
Tipo_Ciclo=dias, compara a Data de hoje com a Data da última manutenção
preventiva mais o Intervalo em dias. \"Manutenção vencida/próxima do
vencimento\" é sempre uma CONSULTA sobre esses dados, nunca um campo
armazenado --- mesmo princípio de nunca guardar o que pode ser derivado
já usado em todo o dicionário.*

*Comportamento de aplicação --- capitalização e depreciação pelo
restante da vida útil: quando
Mov_Ativo_Manutencao.Classificacao_Contabil=capitalizavel, o Valor_Total
NÃO se soma a Cad_Ativo_Imobilizado.Valor_Aquisicao --- ele nasce como
uma base de depreciação PRÓPRIA e separada
(Mov_Ativo_Depreciacao.ID_Manutencao_Origem apontando para esta
manutenção), mas compartilhando o MESMO fim de vida útil do ativo:
Cad_Ativo_Imobilizado.Data_Aquisicao + Vida_Util_Meses (ou o herdado da
classe). Ou seja, uma manutenção capitalizada nunca reinicia a vida útil
inteira --- ela deprecia seu próprio valor só pelo tempo que FALTA até
esse mesmo fim, exatamente como Alberto pediu (\"depreciadas pelo
restante da vida útil do equipamento/veículo\"). Quando
Classificacao_Contabil=despesa, nada disso se aplica --- o Valor_Total
vira lançamento de custo/despesa do período corrente, sem qualquer
efeito sobre a base ou o prazo de depreciação do ativo.*

13\. Usuários do Sistema e Permissões

Um sétimo motor transversal, ao lado dos seis já especificados: quem
efetivamente acessa o sistema, e o que cada um pode fazer. É distinto de
Cad_Participante --- que é o cadastro de negócio (cliente, fornecedor,
funcionário) --- porque nem todo Participante é um usuário do sistema (a
maior parte de clientes e fornecedores nunca loga) e um Usuário
normalmente aponta para um Participante do tipo funcionário, sem ser a
mesma coisa. Esqueleto genérico apenas: o detalhamento fino de permissão
tela a tela de cada módulo (ex.: quais campos de Cad_Orcamento um
Comprador pode editar) fica para quando cada módulo da Fase 1+ for
especificado --- aqui entra só o nível módulo + ação, no mesmo espírito
em que o Motor de Regras nasceu genérico no Fase 0 e foi sendo consumido
por cada módulo depois.

Cad_Usuario

O usuário que efetivamente acessa o sistema --- login, senha e demais
mecanismos de autenticação ficam na camada de aplicação, fora deste
dicionário.

*Vigência: não --- Status já cobre ativo/inativo; o histórico de qual
perfil o usuário teve, e quando, fica em Cad_Usuario_Perfil, que tem
vigência própria.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Usuario** | *identificador* | --- |
| **ID_Participante** | *referência (Cad_Participante), opcional* | Vincula o usuário ao cadastro de negócio --- normalmente um funcionário, mas a referência em si não impõe isso. **Revisão 69 (documento 282): passa a opcional**: só a pessoa e o usuário do portal têm participante; o agente automático não tem. |
| **Login** | *texto* | E-mail ou nome de usuário --- identificador de acesso. |
| **Status** | *enumeração {ativo, inativo}* | Controla se o usuário pode logar, sem precisar excluir o cadastro nem seu histórico de perfis. |
| **Tipo_Agente** | *enumeração {pessoa, rotina_interna, integracao_externa, motor_de_regras, importacao, portal_externo}* | **Revisão 69 (documento 282, Q282-9).** Quem é o autor: uma pessoa ou um **agente automático**. Todo campo `ID_Usuario…` do dicionário passa a aceitar um agente, porque o agente é uma linha de `Cad_Usuario`. |
| **Nome_Agente** | *texto, opcional* | **Revisão 69.** Nome legível do agente que não é pessoa («Retorno bancário», «Distribuição de DF-e», «Apuração automática»). |
| **ID_Usuario_Responsavel** | *referência (Cad_Usuario), opcional* | **Revisão 69.** A pessoa responsável pelo agente automático (quem responde por ele). **Obrigatório** nos agentes que não são pessoa. |

*Revisão 69 --- campos novos: Tipo_Agente, Nome_Agente, ID_Usuario_Responsavel; campos alterados: ID_Participante (passa a opcional). A autoria não vira coluna da tabela: ver a seção 43 (documentos 282 e 283).*

Cad_Perfil

O papel/perfil de acesso --- o agrupamento de permissões que se atribui
a um usuário (ex.: Financeiro, Comprador, Administrador), em vez de
conceder permissão usuário a usuário.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Perfil** | *identificador* | --- |
| **Nome_Perfil** | *texto* | Ex.: "Financeiro", "Comprador", "Administrador". |
| **Descricao** | *texto* | --- |
| **Acesso_Total** | *booleano* | **Revisão 69 (documento 282, Q282-10).** Perfil com `Acesso_Total` vê **todos os nós** da rastreabilidade, em ambos os sentidos, todo o histórico e o dado sensível, sem depender das ações de rastreio. **Toda consulta dele fica registrada** em `Mov_Auditoria_Consulta` (`Como_Administrador`) e o dado sensível em `Mov_Acesso_Dado_Sensivel`: acesso total não é acesso invisível. |

*Revisão 69 --- campos novos: Acesso_Total.*

Cad_Usuario_Perfil

A associação entre um usuário e um perfil.

*Vigência: sim --- um usuário pode ter mais de um perfil ao mesmo tempo
(associação N:N), e os perfis de um usuário mudam ao longo do tempo
(ex.: promoção); a vigência preserva quem teve qual perfil e quando,
mesmo padrão já usado no restante do dicionário.*

  ----------------------- ----------------- ----------------------------------------
  **Campo**               **Tipo lógico**   **Descrição / regra**

  **ID_Usuario_Perfil**   *identificador*   Adicionado na revisão 41 (chave primária
                                            declarada). Único por (ID_Usuario,
                                            ID_Perfil, Vigencia_Inicio).

  **ID_Usuario**          *referência       ---
                          (Cad_Usuario)*    

  **ID_Perfil**           *referência       ---
                          (Cad_Perfil)*     

  **Vigencia_Inicio**     *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**        *data*            Último dia em que esta versão vale
                                            (inclusive). Sempre preenchida:
                                            31/12/9999 quando o fim é indefinido
                                            (versão vigente) --- convenção da Fase
                                            0, seção 2.

  **Motivo_Vigencia**     *texto, opcional* Por que esta versão foi criada.
  ----------------------- ----------------- ----------------------------------------

Cad_Permissao

O que cada perfil pode fazer.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Permissao** | *identificador* | --- |
| **ID_Perfil** | *referência (Cad_Perfil)* | --- |
| **Modulo** | *texto* | Ex.: "Planejamento & Orçamento", "Compras" --- texto livre, não enumeração fechada, porque novos módulos entram a cada fase. |
| **Acao** | *enumeração {visualizar, criar, editar, aprovar, excluir, ver_dado_sensivel, rastrear_origem, rastrear_consequencia, ver_historico_alteracao, restaurar_registro, reverter_alteracao, gerir_segredo, gerir_canal_mensagem, enviar_mensagem, gerir_pagamento_loja, estornar_pagamento_loja}* | O nível de ação permitido àquele perfil, naquele módulo. Revisão 45: ver_dado_sensivel acrescentado. Sem essa permissão, o valor de um campo do catálogo Cad_Dado_Sensivel aparece mascarado e o acesso vira uma linha de log; com ela, aparece e vira linha de log de qualquer forma. **Revisão 69 (documentos 282 e 283):** rastrear_origem e rastrear_consequencia (os dois sentidos da consulta do grafo), ver_historico_alteracao (a trilha do registro; o valor cifrado só com ver_dado_sensivel), restaurar_registro e reverter_alteracao (restauração do que foi apagado ou alterado, por módulo, com motivo). **Revisão 72 (documento 288):** gerir_canal_mensagem (cadastrar e trocar o canal e os modelos de mensagem), enviar_mensagem (pedir envio), gerir_pagamento_loja (cadastrar canal, taxa e regra de comissão) e estornar_pagamento_loja (pedir estorno de cobrança de loja). |

*Revisão 69 --- campos alterados: Acao (+rastrear_origem, rastrear_consequencia, ver_historico_alteracao, restaurar_registro, reverter_alteracao).*

*Revisão 70 --- campos alterados: Acao (+gerir_segredo: trocar, rotacionar ou revogar um segredo do cofre; documento 284, Q284-2).*

Escopo do usuário e dado sensível (revisão 45)

Cad_Permissao diz o que cada perfil pode FAZER; Cad_Usuario_Escopo diz
sobre QUAIS registros. Antes desta revisão cada módulo tinha inventado a
sua restrição: Estoque por local, produto e classificação
(Cad_Estoque_Escopo_Usuario), Folha & RH por filial, departamento e área
de RH (Cad_Rh_Escopo_Usuario, sem vigência) e a régua de aprovação por
valor de dimensão contábil (Cad_Usuario_Escopo, Modulo = aprovacao). Por
decisão de Alberto, as três são aposentadas e viram parágrafos
históricos nos seus lugares de origem; Cad_Usuario_Escopo as substitui.
Regra de combinação, aprovada por Alberto: linhas do mesmo tipo somam (o
usuário vê a filial 1 ou a filial 2); linhas de tipos diferentes se
cruzam (a filial 1 e o departamento X); e o usuário sem nenhuma linha de
um tipo no módulo não tem restrição desse tipo.

Migração: em Estoque, Tipo_Escopo vira ID_Tipo_Restricao (local_estoque,
produto, classificacao_produto), ID_Escopo vira ID_Valor_Restricao e
Modulo = estoque. Em Folha & RH, ID_Filial, ID_Departamento e ID_Area_Rh
viram uma linha por valor preenchido (filial, departamento, area_rh),
com Modulo = folha_rh --- o que também corrige a falta de vigência da
entidade antiga. Na régua, ID_Aprovador continua ID_Aprovador,
ID_Valor_Dimensao vira ID_Valor_Restricao (valor_dimensao_contabil) e
Modulo = aprovacao. O escopo da régua não é do usuário, é do aprovador
de uma faixa (o mesmo usuário pode aprovar dimensões diferentes em
faixas diferentes); por isso o escopo genérico ganha ID_Aprovador
opcional, decisão aprovada por Alberto.

Cad_Usuario_Escopo

Nova na revisão 45 (Bloco 3 da validação geral). Restrição de dados por
usuário: em cada módulo, o usuário só enxerga ou só age sobre os
registros dos tipos indicados.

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
                                                     mesma técnica que o escopo de Estoque já
                                                     usava, com um identificador genérico).

  **ID_Aprovador**         *referência               Só nas restrições de aprovação: a
                           (Cad_Regua_Aprovador,     restrição vale para o aprovador daquela
                           opcional)*                faixa, e não para toda aprovação do
                                                     usuário. Sem este campo a migração de
                                                     Cad_Regua_Aprovador_Escopo (aposentada)
                                                     perderia a ligação com a faixa da régua.

  **Vigencia_Inicio**      *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                    Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente) --- convenção da Fase
                                                     0, seção 2.

  **Motivo_Vigencia**      *texto, opcional*         Por que esta versão foi criada.
  ------------------------ ------------------------- ----------------------------------------

Dado sensível é o do art. 11 da LGPD: origem racial ou étnica, convicção
religiosa, opinião política, filiação sindical, saúde, vida sexual, dado
genético e biométrico. Cad_Dado_Sensivel é o catálogo dos campos do
dicionário que carregam esse tipo de dado, com a base legal e a regra de
exibição; Mov_Acesso_Dado_Sensivel registra quem viu, quando e o quê (a
negativa por falta de permissão também fica registrada). Para
documentos, a classe de documento
(Cad_Documento_Classe.ID_Categoria_Sensivel, seção 11) torna sensíveis
todos os seus documentos: ASO, atestado, laudo de PCD e prontuário
ocupacional, por exemplo.

Carga inicial proposta, achada por varredura do dicionário (a lista
final é a que for validada pelo jurídico):
Cad_Participante_Dados_Pessoa_Fisica.Cor_Raca (origem racial);
Cad_Participante_Deficiencia inteira e
Cad_Participante_Dados_Pessoa_Fisica.Reabilitado_Inss (saúde);
Mov_Rh_Ficha_Evento.Detalhe e Mov_Rh_Estabilidade_Provisoria
(afastamento, acidente, gestação: saúde); Mov_Processo_Pericia, quando o
tipo é médica ou de insalubridade; Cad_Pre_Cadastro (Nome,
Documento_Principal, Email_Contato e Telefone_Contato, dado pessoal do
candidato); e as classes de documento de saúde ocupacional. A biometria
do ponto não é modelada: o modelo guarda a marcação, e o gabarito
biométrico fica no relógio ou no aplicativo. Filiação sindical: o
dicionário guarda o enquadramento da categoria
(Cad_Rh_Categoria_Sindical), que é do cargo e não do trabalhador; o
desconto da contribuição sindical do vínculo ainda não existe e, quando
existir, entra no catálogo.

Cad_Dado_Sensivel

Nova na revisão 45 (Bloco 3 da validação geral). Catálogo dos campos
sensíveis do dicionário.

*Vigência: sim --- um campo passa a ser tratado como sensível a partir
de uma data.*

  ----------------------------- --------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**             **Descrição / regra**

  **ID_Dado_Sensivel**          *identificador*             ---

  **ID_Dado_Sensivel_Versao**   *identificador da versão*   Chave primária da versão (tabela física
                                                            Cad_Dado_Sensivel_Versao).
                                                            ID_Dado_Sensivel é a identidade, única e
                                                            referenciada pelas outras tabelas; cada
                                                            versão guarda a sua janela de vigência
                                                            --- Fase 0, seção 2.

  **Entidade**                  *texto (200) ---            Nome da entidade, como no dicionário.
                                identidade*

  **Campo**                     *texto (200) ---            Nome do campo. "\*" quando a entidade
                                identidade*                 inteira é sensível (ex.:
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
                                                            (versão vigente) --- convenção da Fase
                                                            0, seção 2.

  **Motivo_Vigencia**           *texto, opcional*           Por que esta versão foi criada.
  ----------------------------- --------------------------- ----------------------------------------

Mov_Acesso_Dado_Sensivel

Nova na revisão 45 (Bloco 3 da validação geral). Registro de acesso:
quem viu, quando, o quê. A negativa por falta de permissão também fica
registrada.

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

14\. Obra --- Classificação PAIC

Adicionado na revisão 29, pedido por Alberto: verificação da pesquisa
anual do IBGE mostrou que o PAIC (Pesquisa Anual da Indústria da
Construção) exige conceitos que os módulos de negócio (Compras, Estoque,
Produção) não cobrem --- valor de obra por natureza pública/privada,
tipo de edificação, incorporação imobiliária como atividade distinta de
prestação de serviço, e área construída. Alberto confirmou ter cliente
de construção civil na carteira, inclusive contratos com medição
periódica (empresas como a Vale, em projetos específicos).

Cad_Obra

A classificação regulatória de uma obra de construção civil, exigida
pelo PAIC --- contratante, filial executora e datas agora vêm do
contrato (Fase 6 --- Gestão de Contratos); esta entidade encolheu nesta
revisão (36) para só o que é dado próprio da obra, não do contrato.

*Vigência: não --- dados descritivos do projeto; uma correção é uma
atualização do próprio registro, sem histórico dedicado (a obra em si
não é reaberta/refeita).*

  ------------------------ ----------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**               **Descrição / regra**

  **ID_Obra**              *identificador*               ---

  **ID_Contrato**          *referência                   O contrato ao qual esta obra pertence
                           (Cad_Gestao_Contrato, Fase 6  --- substitui os campos de
                           --- Gestão de Contratos)*     participante/filial/datas que existiam
                                                         aqui antes desta revisão (36), todos
                                                         migrados para Cad_Gestao_Contrato, já
                                                         que a obra é, estruturalmente, mais um
                                                         contrato (posição Contratado quando a
                                                         Mlegate constrói para um cliente; a
                                                         classificação PAIC normalmente só se
                                                         aplica nesse sentido, já que é a empresa
                                                         executora quem responde à pesquisa do
                                                         IBGE).

  **Natureza**             *enumeração {publica,         ---
                           privada}*                     

  **Tipo_Obra**            *enumeração                   A classificação exigida pelo PAIC.
                           {edificacao_residencial,      
                           edificacao_nao_residencial,   
                           obra_infraestrutura}*         

  **Modalidade**           *enumeração {empreitada,      Incorporação é o caso que o PAIC trata
                           administracao,                como atividade distinta de prestação de
                           incorporacao_imobiliaria}*    serviço de construção.

  **Area_Construida_M2**   *número, opcional*            ---
  ------------------------ ----------------------------- ----------------------------------------

*Mov_Obra_Medicao e Mov_Obra_Medicao_Item, que existiam aqui, foram
APOSENTADOS nesta revisão (36) --- a medição em si (avanço físico, valor
medido, item por item, conferência contra nota fiscal) passou a ser um
mecanismo único e transversal, usável tanto quando a Mlegate é
contratada (medida por um cliente) quanto quando é contratante (medindo
um fornecedor) --- ver Mov_Gestao_Contrato_Medicao /
Mov_Gestao_Contrato_Medicao_Item (Fase 6 --- Gestão de Contratos,
revisão 4), amarrada a Cad_Gestao_Contrato, não mais a Cad_Obra
diretamente. Cad_Obra (acima) continua existindo só para a classificação
PAIC, quando o contrato em questão é uma obra de construção civil.*

*Obra como dimensão de custeio: uma obra também funciona como um nível
de dimensão para alocar custo de mão de obra e material ---
reaproveitando o mesmo mecanismo genérico de dimensão contábil já usado
para centro de custo/departamento (seção 10), em vez de espalhar uma
referência a Cad_Obra em cada tabela de Produção/Estoque. Esse hook fica
registrado aqui como decisão de modelagem; a integração de
faturamento/medição em si, agora, vive inteiramente na Fase 6 --- Gestão
de Contratos, amarrada a Cad_Gestao_Contrato, não é mais um patch
pendente neste ponto específico.*

15\. Índices e Taxas de Câmbio

Novo transversal nesta revisão (35), pedido por Alberto para dois usos
que, à primeira vista, parecem diferentes mas são estruturalmente a
mesma coisa: o reajuste de contrato por índice financeiro (IGPM, IPCA,
entre outros), que o novo módulo Fase 6 --- Gestão de Contratos vai
precisar, e a taxa de câmbio usada pela Contabilidade & Fiscal na
Variação Cambial e no Ajuste Acumulado de Conversão (CTA, seção 15
daquele documento) --- hoje lida \"na mão\", sem nenhum histórico de
câmbio neste dicionário; existe só o catálogo de moeda (Cad_Moeda, ISO
4217), nunca o VALOR da taxa numa data específica. Um índice financeiro
e uma taxa de câmbio são, os dois, uma série nomeada com um valor que
muda por data --- por isso um único mecanismo, construído aqui na Fase 0
e não dentro do módulo de Gestão de Contratos, para que qualquer módulo
futuro referencie o MESMO cadastro em vez de inventar o seu --- mesmo
princípio de cadastro único já usado em todo o restante deste documento
(Participante, Produto/Serviço, Documento --- seção 11, Ativo
Imobilizado --- seção 12).

Cad_Serie_Cotacao

O catálogo de séries --- cada linha é UM índice financeiro (ex.: IGPM,
IPCA) ou UMA taxa de câmbio (ex.: Dólar Comercial), nunca os dois ao
mesmo tempo; o histórico de valor por data vive à parte, em
Mov_Serie_Cotacao_Valor, abaixo.

*Vigência: não --- cadastro simples, sem vigência própria; o histórico
de VALOR por data vive em Mov_Serie_Cotacao_Valor, abaixo, nunca aqui.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Serie** | *identificador* | --- |
| **Nome** | *texto* | Ex.: \"IGPM\", \"IPCA\", \"Dólar Comercial\". |
| **Tipo** | *enumeração {indice_financeiro, taxa_cambio}* | Decide o preenchimento de ID_Moeda_Origem/ID_Moeda_Destino, abaixo. |
| **ID_Moeda_Origem** | *referência (Cad_Moeda, opcional)* | Preenchido só quando Tipo=taxa_cambio --- a moeda estrangeira do par. |
| **ID_Moeda_Destino** | *referência (Cad_Moeda, opcional)* | Preenchido só quando Tipo=taxa_cambio --- tipicamente a moeda funcional da empresa (Cad_Empresa.ID_Moeda_Funcional), mas a estrutura não impõe isso; qualquer par de moedas é um par válido. |
| **Fonte** | *enumeração {ibge, banco_central, receita_federal, outro}* | O órgão emissor de referência desta série --- base para a futura busca/atualização automática (ver Comportamento de aplicação, abaixo). |
| **Referencia_Fonte** | *texto, opcional* | Revisão 22 (D-N355): onde se pega a cotação quando a moeda não é divulgada pelo Banco Central (nome do órgão ou endereço da página). Obrigatório quando Fonte = outro (Q112-5 e Q112-7, respondidas por Alberto em 26/10/2026). Serve de guia a quem digita a cotação e, no futuro, de base para outra busca automática. |
| **Ativo** | *booleano* | Permite desativar uma série sem apagar seu histórico de valores já lançados. |
| **Uso_Fechamento** | *booleano* | Revisão 22 (D-N355): marca a série usada na reavaliação mensal dos títulos em moeda estrangeira (Q112-3). No máximo uma série ativa marcada por par de moedas. Só vale para Tipo = taxa_cambio. A série marcada é, em regra, a PTAX de venda do Banco Central (Q112-1; o contador confirma o critério). |
| **Uso_Legal_Cbs** | *enumeração {selic_diaria, di_futuro}, opcional* | Revisão 38 (documento 200, seção 5.3; D-N533 e D-N534: Q200-3 e Q200-6): Marca a série usada pela lei: a Selic média das compromissadas de um dia (LC 214, art. 194, II) ou um contrato de DI futuro (arts. 196 e 219, § 5º). Vazio nas demais. |
| **Data_Vencimento_Contrato** | *data, opcional* | Revisão 38 (documento 200, seção 5.3; D-N533 e D-N534: Q200-3 e Q200-6): O vencimento do contrato de DI futuro; só quando Uso_Legal_Cbs = di_futuro. O Motor escolhe a série de vencimento mais próximo do recebível. |

*Revisão 22 --- campos novos: Referencia_Fonte, Uso_Fechamento.*

*Revisão 38 --- campos novos: Uso_Legal_Cbs, Data_Vencimento_Contrato.*

Mov_Serie_Cotacao_Valor

O histórico de valor de uma série, por data --- mesma estrutura serve
tanto ao índice financeiro (tipicamente um valor por mês) quanto à taxa
de câmbio (tipicamente um valor por dia).

*Vigência: não --- evento; cada Data_Referencia é uma linha própria,
nunca sobrescrita --- mesmo princípio de nunca perder o valor histórico
já usado no restante do dicionário.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Valor** | *identificador* | --- |
| **ID_Serie** | *referência (Cad_Serie_Cotacao)* | --- |
| **Data_Referencia** | *data* | Para taxa de câmbio, tipicamente diária; para índice financeiro, tipicamente o primeiro dia do período mensal a que o índice se refere --- mesmo campo, granularidade diferente por natureza da série, não por estrutura. |
| **Valor** | *número* | Revisão 24 (D-N360, documento 119, Q101-1e, respondida por Alberto em 26/10/2026): o valor da cotação tem **8 casas decimais** (numeric(19,8) no DDL, por exceção no gerador, que dá 4 casas aos demais campos chamados Valor). Vale também para as séries de índice, que usam o mesmo campo. Não é decisão sobre o mapa de precisão numérica inteiro (D-5, documento 31), que segue sem resposta. |
| **Origem** | *enumeração {manual, automatico}* | Se este valor foi digitado por um usuário ou trazido pela busca automática no órgão emissor (ver Comportamento de aplicação, abaixo). |

*Revisão 24 --- campos alterados: Valor.*

*Comportamento de aplicação --- busca e atualização automática: a
leitura/atualização automática do valor direto dos órgãos emissores
(IBGE para índices como o IPCA, Banco Central para PTAX e demais taxas
de câmbio, Receita Federal para índices e taxas de sua competência) fica
como camada de aplicação/extensão futura --- mesma filosofia já usada
para a integração bancária via CNAB/API (Tesouraria) e para a
transmissão de eventos ao eSocial (Fase 5): este dicionário modela a
ESTRUTURA que guarda o valor, sua origem
(Mov_Serie_Cotacao_Valor.Origem) e sua fonte (Cad_Serie_Cotacao.Fonte),
não o protocolo técnico de cada integração específica.*

16\. Como os módulos de negócio vão se conectar aqui

Referência rápida para quando a especificação avançar para a Fase 1:
cada módulo de negócio deve REFERENCIAR estas entidades por chave
estrangeira, nunca redescrevê-las dentro da própria especificação do
módulo.

  -------------------- -------------------------------------------------------------- --------------------------------------------------------------------------
  **Módulo (Fase 1+)** **Entidades da Fase 0 que referencia**                         **Como referencia**

  **Planejamento &     Cad_Regua_Aprovacao (limite do gestor), Cad_Dimensao_Contabil  *Dispara Mov_Aprovacao_Instancia ao estourar orçamento*
  Orçamento**                                                                         

  **Compras**          Cad_Participante (fornecedor), Cad_Motor_Regra (esquema de     *Todo pedido referencia ID_Participante e ID_Destinacao por linha
                       nota), Cad_Destinacao, Cad_Regua_Aprovacao,                    (Mov_Pedido_Item_Destinacao)*
                       Cad_Condicao_Pagamento (sugestão de parcelamento),             
                       Cad_Classe_Sistema (domínio motivo_devolucao)                  

  **Estoque**          Cad_Produto_Servico (Produto_Controlado, e revisão 39 ---      *A movimentação de estoque propriamente dita é modelada no módulo de
                       Dimensao_Valor para categorizar o fechamento), Cad_Destinacao, Estoque (Fase 1); o fechamento do período de custo médio, de lá, gera
                       Cad_Empresa (Modo_Custo_Medio, e o grupo societário de um tipo lançamento contábil aqui --- revisão 39: um Mov_Lancamento por
                       de movimento), Cad_Usuario (escopo de acesso),                 Classe/Família (Cad_Produto_Servico_Dimensao_Valor), não mais um valor
                       Mov_Lote_Lancamento (Origem_Tipo=fechamento_estoque)           único, e a categoria de produção/elaboração sai deste agregado por já ser
                                                                                      contabilizada em tempo real*

  **Produção**         Cad_Produto_Servico, Cad_Dimensao_Contabil (custeio),          *BOM referencia ID_Produto_Servico do item e dos insumos; revisão 39 ---
                       Cad_Ativo_Imobilizado (máquina própria --- cadastro, contador, custeio deixa de ser um evento único na conclusão da ordem e passa a
                       manutenção e depreciação, seção 12), Mov_Lote_Lancamento       lançar em tempo real, por categoria, em Estoque em Elaboração*
                       (revisão 39 --- Origem_Tipo=producao_consumo_material,         
                       producao_custo_indireto, producao_custo_mao_obra_direta,       
                       producao_custo_terceiro, producao_entrada_produto_acabado)     

  **CRM & Vendas**     Cad_Participante (cliente --- inclusive vendedor               *Cotação referencia ID_Participante OU ID_Pre_Cadastro (Tipo_Solicitante);
                       principal/suplente do cliente ---, vendedor, transportadora de vendedor herda de Cad_Participante.ID_Participante_Vendedor_Principal do
                       referência), Cad_Pre_Cadastro (prospect),                      cliente quando existir, senão cai na fila única de cotações sem vendedor;
                       Cad_Participante_Historico_Hierarquia_Comercial (cargo e       a escada de comissão sobe
                       superior, para a escada de comissão), Cad_Classe_Sistema       Cad_Participante_Historico_Hierarquia_Comercial.ID_Participante_Superior
                       (domínios cargo_comercial e motivo_devolucao), Cad_Motor_Regra até não haver mais superior; nota fiscal de saída referencia o
                       (preço/comissão em escada/royalty, canal de origem,            CST/cClassTrib decidido pelo Motor de Regras, mesmo padrão já usado na
                       CST/cClassTrib da saída), Cad_Grupo_Economico (crédito         nota fiscal de entrada de Compras*
                       consolidado), Cad_Regua_Aprovacao (aprovação na cotação),      
                       Cad_CFOP, Cad_Condicao_Pagamento (sugestão de parcelamento),   
                       Cad_Produto_Servico_Transportadora (aptidão por produto ---    
                       insumo para estimar custo na venda e para a futura Expedição   
                       decidir de fato), Cad_Participante_Endereco                    
                       (Tipo_Endereco=entrega), Mov_Lote_Lancamento (provisão de      
                       comissão/royalty)                                              

  **Contas a           Cad_Participante (Limite_Credito, CNPJ_Raiz,                   *Limite de crédito: 1) Grupo Econômico quando preenchido; 2) senão, soma
  Pagar/Receber**      Propagar_Limite_Credito), Cad_Grupo_Economico                  por CNPJ_Raiz só quando Propagar_Limite_Credito=true na matriz; 3) senão,
                       (Limite_Credito), Cad_Conta_Contabil (ID_Tipo_Conta =          individual. Baixa financeira só pode escolher conta do tipo
                       Banco/Caixa/Aplicação; ID_Tipo_Investimento), Cad_Empresa      Banco/Caixa/Aplicação. Revisão 39 --- a cada fechamento do bloco
                       (revisão 39 --- Meses_Limite_Curto_Prazo),                     \"tesouraria\", todo título aberto é reclassificado entre Curto e Longo
                       Cad_Periodo_Fechamento_Filial (ID_Bloco=\"tesouraria\" ---     Prazo por comparação de data, usando Meses_Limite_Curto_Prazo*
                       dispara a checagem periódica de prazo), Cad_Classe_Sistema     
                       (domínios tipo_credito_adiantamento,                           
                       tipo_evento_conta_financeira, tipo_emprestimo,                 
                       tipo_indexador_financeiro), Cad_Regua_Aprovacao (inclusive     
                       Mov_Aprovacao_Lote), Mov_Lote_Lancamento                       
                       (Origem_Tipo=baixa_titulo, reversao_provisao_comissao_venda,   
                       reprogramacao_titulo, rendimento_financeiro, taxa_bancaria,    
                       emprestimo, e revisão 39 --- reclassificacao_prazo_titulo)     

  **Contabilidade &    Cad_Dimensao_Contabil, Cad_Plano_de_Contas, Cad_Conta_Contabil *Todo lançamento referencia Mov_Lancamento_Dimensao e uma Cad_Filial
  Fiscal**             (ID_Bloco_Obrigacao),                                          específica; SPED Contábil separa por ID_Tipo_Lancamento e agora referencia
                       Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial           NIRE/Registro_Crc no bloco de identificação (revisão 29);
                       (ID_Bloco=\"contabilidade\", revisão 37 --- renomeado de       Cad_Cst/Cad_Cclasstrib (seção 6 daquele módulo) substituem o antigo
                       Cad_Periodo_Contabil/\_Filial), Cad_Empresa, Cad_Filial,       domínio cst_ibs_cbs/Cad_ClassTrib, aposentados na revisão 23, e agora
                       Cad_Participante_Inscricao (NIRE, Tipo_Inscricao = nire ---    também as sugestões estáticas de Cad_Produto_Servico_Dados_Servico,
                       revisão 41; antes Cad_Empresa_Inscricao/Cad_Filial_Inscricao,  aposentadas nesta revisão (24) em favor do Motor de Regras; revisão 35 ---
                       revisão 29), Cad_Empresa_Responsavel (Registro_Crc do          a taxa de câmbio da Variação Cambial/CTA (emissão e liquidação) passa a
                       contador, revisão 29), Cad_Motor_Regra (inclusive a regra de   ser lida de Mov_Serie_Cotacao_Valor, resolvida via Cad_Serie_Cotacao, em
                       CST/cClassTrib de entrada e de serviço, seção 8),              vez de valor ad hoc digitado*
                       Cad_Aliquota, Cad_Grupo_Societario_Cadastro_Compartilhado,
                       Cad_Participante (Regime_Tributario), Cad_Produto_Servico
                       (Sujeito_Imposto_Seletivo), Cad_Imposto (catálogo único de
                       tributos, revisão 41), Cad_Classe_Sistema (domínios
                       tipo_retencao_pagamento, tipo_bloco_obrigacao),
                       Cad_Serie_Cotacao/Mov_Serie_Cotacao_Valor (Tipo=taxa_cambio,
                       seção 15, revisão 35), Mov_Lote_Lancamento
                       (Origem_Tipo=provisao_devedor_duvidoso,
                       reversao_devedor_duvidoso, variacao_cambial,
                       compensacao_credito_fiscal, retencao_fonte_pagamento,
                       retencao_fonte_recebimento), Mov_Lancamento,
                       Mov_Lancamento_CTA Revisão 46: Cad_Ente_Federativo_Responsavel
                       e Cad_Natureza_Juridica (R-1000 da Reinf),
                       Cad_Bloco_Fechamento (blocos reinf_previdenciario e
                       reinf_retencoes) e Cad_Produto_Servico (ID_Cprb_Atividade,
                       R-2060). Revisão 47: Cad_Feriado, Cad_Codigo_Receita_Raiz,
                       Cad_Codigo_Receita e Cad_Regra_Vencimento (MIT, DCTFWeb,
                       retenções e vencimentos), e o estorno de lote
                       (ID_Lote_Estornado).

  **Tesouraria**       Cad_Conta_Contabil (ID_Tipo_Conta = Banco/Aplicação),          *Cad_Conta_Bancaria estende cada conta bancária com até duas contas
                       Cad_Classe_Sistema (domínios tipo_ocorrencia_cnab,             contábeis (corrente e aplicação); a régua de cobrança soma-se ao limite de
                       tipo_classificacao_extrato, tipo_documento_cnab,               crédito como segundo gatilho de bloqueio, independente do desvio de
                       tipo_finalidade_pagamento_cnab, e --- revisão 30 ---           crédito; o painel de gestão consolida efetivo, empenhado e orçado; revisão
                       tipo_servico_lote_cnab), Cad_Participante_Dados_Bancarios      30 --- a remessa bancária de pagamento (Mov_Remessa_Bancaria_Item) passa a
                       (Tipo_Conta ganha conta_salario, revisão 30),                  cobrir também o pagamento de salário/tributo, além de fornecedor,
                       Mov_Titulo/Mov_Titulo_Baixa/Mov_Titulo_Encontro_Contas,        construído junto com a consolidação de Folha & RH e Contas a
                       Mov_Compromisso_Orcamentario/Cad_Orcamento_Item_Desembolso     Pagar/Receber*
                       (Planejamento & Orçamento) e Limite de Crédito (Contas a       
                       Pagar/Receber)                                                 

  **Expedição**        Cad_Filial, Cad_Participante (classe transportadora),          *Embarque referencia ID_Participante_Transportadora_Real por chave
                       Cad_Produto_Servico_Transportadora, Requer_Inspecao_Saida      estrangeira; quando Tipo_Execucao_Transporte=veiculo_proprio, referencia
                       (Cad_Produto_Servico), Cad_Documento/Cad_Documento_Vinculo     Cad_Ativo_Imobilizado em vez de texto livre*
                       (GED, seção 11 --- registro fotográfico de inspeção),          
                       Cad_Ativo_Imobilizado (veículo de frota própria --- cadastro,  
                       contador, manutenção e depreciação, seção 12)                  

  **Folha & RH**       Cad_Participante (classe funcionário; Sexo, Cor_Raca),         *Ficha do colaborador estende Cad_Participante e seus históricos, não
                       Cad_Participante_Historico_Cargo/Departamento/Salario/Filial   substitui; Cad_Vinculo_Emprego (matrícula) nasce no próprio módulo de
                       (agora escopados por ID_Vinculo; Nivel_Lideranca; revisão 32   Folha & RH, referenciado de volta pelos quatro históricos; a
                       --- Tipo_Alocacao/Data_Fim_Prevista/Valor_Diferencial para     contabilização da folha reaproveita o Motor de Regras, mesmo mecanismo já
                       empréstimo e substituição; Origem_Alteracao para reajuste      usado por CRM & Vendas e pela tributação de IBS/CBS; Sexo/Cor_Raca e
                       coletivo/piso; Cad_Participante_Historico_Filial é entidade    Nivel_Lideranca (revisão 29) alimentam o relatório de transparência
                       nova; revisão 33 --- Historico_Salario ganha                   salarial (Lei 14.611/2023) especificado naquele módulo; revisão 32 ---
                       ID_Step_Tabela_Salarial/Justificativa_Fora_Tabela),            filial atual de um vínculo passa a ser derivada de
                       Cad_Participante_Dependente (revisão 33 --- Data_Nascimento,   Cad_Participante_Historico_Filial (nova), e a categoria sindical de um
                       CPF, Incapaz_Permanente, Cursando_Ensino_Superior_Tecnico,     vínculo (Cad_Filial.ID_Categoria_Sindical_Padrao, com override por cargo)
                       Renda_Anual_Declarada, ID_Tipo_Dependente substitui            resolve o dissídio/reajuste coletivo especificado naquele módulo (seção
                       Grau_Parentesco, Elegivel_Salario_Familia novo), Cad_Filial    16); revisão 33 --- elegibilidade de dependente (IRRF e salário-família)
                       (ID_Categoria_Sindical_Padrao, revisão 32),                    passa a ser calculada automaticamente por idade/incapacidade/renda,
                       Mov_Pre_Cadastro_Conversao, Cad_Regua_Aprovacao,               alinhada à Tabela 7 oficial do eSocial; tabela salarial (Fase 5, seção
                       Cad_Dimensao_Contabil_Valor (departamento), Cad_Classe_Sistema 16-B) resolve o step de Historico_Salario.ID_Step_Tabela_Salarial*
                       (domínios cbo, categoria_trabalhador_esocial,
                       motivo_desligamento_esocial, tipo_evento_esocial,
                       rubrica_esocial, tipo_afastamento_esocial,
                       tipo_estabilidade_provisoria, codigo_suspensao_esocial,
                       categoria_remuneratoria_verba, revisão 33 ---
                       tipo_dependente_esocial, e tipo_beneficio_rh --- todos de fato
                       incluídos no enum só na revisão 39, ver seção 3),
                       Cad_Motor_Regra (critérios verba_rh/departamento, resultado
                       conta_contabil_debito/credito, seção 8), Cad_Conta_Contabil
                       (ID_Dimensao_Abertura_Obrigatoria), Mov_Lote_Lancamento
                       (Origem_Tipo=folha_pagamento,
                       provisao_ferias_decimo_terceiro),
                       Cad_Documento/Cad_Documento_Vinculo (GED, seção 11 ---
                       curso/treinamento/exame, RG/CTPS, contrato social, comprovação
                       de dependente e de pensão alimentícia, revisão 33) Revisão 46:
                       Cad_Ente_Federativo_Responsavel e Cad_Natureza_Juridica
                       (S-1000, Cad_Rh_Empregador_Esocial). Revisão 47: Cad_Feriado e
                       Cad_Regra_Vencimento (vencimento do FGTS), e o critério
                       natureza_titulo_folha do Motor de Regras (provisão de INSS e
                       IRRF).

  **Gestão de          Cad_Participante, Cad_Regua_Aprovacao, Cad_Destinacao (por     *Timesheet referencia ID_Participante do colaborador; reajuste de contrato
  Contratos /          entregável), Cad_Serie_Cotacao/Mov_Serie_Cotacao_Valor         por índice (IGPM, IPCA) referencia a série e seu histórico de valor, mesmo
  Projetos**           (Tipo=indice_financeiro, seção 15, revisão 35),                cadastro reaproveitado pela taxa de câmbio de Contabilidade & Fiscal;
                       Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial           apuração/consumo/medição travados na competência fechada do próprio bloco*
                       (ID_Bloco=\"gestao_contratos\", revisão 37)                    

  **Fechamento de      Cad_Bloco_Fechamento, Cad_Periodo_Fechamento,                  *Cada módulo listado acima tem seu próprio Código de bloco e seu próprio
  Período --- todos os Cad_Periodo_Fechamento_Filial (seção 10)                       calendário de abertura/fechamento, sem relação de causa/efeito entre eles;
  módulos (revisão                                                                    painel único é consulta sobre Cad_Periodo_Fechamento_Filial, por
  37)**                                                                               Bloco+Filial+Competência; o que cada bloco especificamente trava ao fechar
                                                                                      é descrito no documento do próprio módulo (Compras, Vendas, Estoque,
                                                                                      Produção, Expedição, Tesouraria/Contas a Pagar-Receber, Planejamento &
                                                                                      Orçamento, Ativo Imobilizado --- seção 12 acima ---, Gestão de Contratos,
                                                                                      além de Contabilidade e Folha & RH, já migrados nesta revisão)*

  **Portal do Cliente  Cad_Usuario/Cad_Perfil/Cad_Usuario_Perfil/Cad_Permissao (seção *Módulo quase inteiramente por referência --- autenticação reaproveita o
  (revisão 38)**       13 --- novo Cad_Perfil \"Cliente --- Portal\"),                motor de usuários/perfis já existente, sem campo novo; a única entidade
                       Cad_Classe_Sistema (domínio tipo_chamado_portal, novo nesta    genuinamente nova do módulo (Mov_Portal_Chamado) vive no próprio documento
                       revisão), Cad_Documento_Vinculo (seção 11)                     da Fase 7, não aqui*
  -------------------- -------------------------------------------------------------- --------------------------------------------------------------------------

17\. Notas para a sua revisão

Estas são as decisões técnicas que assumi por conta própria, para poder
fechar uma estrutura concreta em vez de deixar tudo em aberto ---
nenhuma delas está travada, e valem sua correção antes de seguir para a
Fase 1.

-   Tipo físico de chave primária (sequencial, UUID, ou outro) não foi
    definido --- este dicionário assume só \"identificador único\",
    proposital para não prender a decisão de banco de dados a esta
    etapa.

-   Motor_Regra continua modelado como uma única tabela genérica para
    todas as áreas de negócio, com critérios em linhas
    (Cad_Motor_Regra_Criterio) em vez de colunas fixas --- agora
    reaproveitado também para a decisão de CST/cClassTrib do IBS/CBS por
    transação.

-   Cad_Classe_Sistema continua como UM cadastro genérico com um campo
    Domínio --- agora também hospedando tipo_lancamento_contabil,
    tipo_tributo, tipo_retencao_pagamento e tipo_bloco_obrigacao, além
    dos domínios já existentes.

-   APOSENTADO nesta revisão (23): o domínio cst_ibs_cbs e a entidade
    Cad_ClassTrib, ambos criados antes de a Fase 2 Contabilidade &
    Fiscal existir como documento próprio, como um primeiro esboço do
    CST/cClassTrib do IBS/CBS. Quando esse módulo foi especificado a
    fundo, ficou claro que a estrutura oficial é mais rica --- CADA
    tributo (não só IBS/CBS) tem sua própria tabela de CST, publicada
    por um órgão diferente (CONFAZ para ICMS, Receita Federal para
    IPI/PIS/COFINS, Portal Nacional da NF-e para IBS/CBS), e o IBS/CBS
    especificamente ganha uma segunda camada granular (cClassTrib) com
    percentual de redução separado por IBS e por CBS. Cad_Cst e
    Cad_Cclasstrib (Fase 2 Contabilidade & Fiscal, seção 6) substituem
    os dois;
    Cad_Produto_Servico_Dados_Servico.ID_Cst_Sugerido/ID_Cclasstrib_Sugerido
    (seção 4, abaixo) foram redirecionados para lá.

-   Cad_Regua_Aprovador_Escopo foi modelado como associação N:N simples
    (aprovador × valor de dimensão) --- permite escopos sobrepostos, mas
    não impede uma configuração contraditória (dois aprovadores
    obrigatórios com escopos parcialmente sobrepostos e nenhum marcado
    como suplente do outro); a validação desse tipo de conflito fica
    para a camada de aplicação, não para a estrutura de dados.

-   Cad_Periodo_Contabil foi adicionado nesta revisão como cadastro
    MÍNIMO (ID_Periodo, Ano/Mes, Status) --- o suficiente para sustentar
    ID_Periodo_Referencia em Mov_Lancamento e Mov_Lancamento_CTA. Regras
    de fechamento/reabertura de período (quem pode reabrir, aprovação
    necessária) ficam para quando o módulo de Contabilidade for
    detalhado.

-   Mov_Lancamento_CTA foi modelado como um registro de detalhe do
    cálculo, sempre associado 1:1 a um Mov_Lancamento gerado por ele ---
    ou seja, o CTA não cria um tipo de lançamento contábil paralelo, ele
    gera um lançamento normal e guarda, à parte, o motivo/cálculo que o
    originou. Alternativa seria tratar CTA só via ID_Tipo_Lancamento em
    Mov_Lancamento sem tabela própria; optei por manter os dois porque o
    cálculo de CTA carrega campos (conta original, moeda de CTA,
    movimento vs. saldo) que não fazem sentido em um lançamento comum.

-   Cad_Produto_Servico_Dados_Servico ganhou ID_NBS e sugestões de
    CST/cClassTrib (renomeadas/redirecionadas na revisão 23 para
    Cad_Cst/Cad_Cclasstrib, ver acima); Codigo_Servico_Municipal saiu de
    lá e virou Cad_Produto_Servico_Codigo_Municipal (varia por município
    da filial faturante) --- mantive os dois cadastros (NBS e município)
    coexistindo, já que a transição da reforma prevê tabela de
    correlação entre eles, não substituição imediata.

-   Regua_Aprovacao permite, na estrutura, mais de uma régua por empresa
    --- mesmo você tendo decidido manter uma única régua ativa por
    desenho de produto.

-   Documento_Classe carrega versionamento e ciclo de vida como
    sinalizadores (booleanos), em vez de uma tabela de classes diferente
    por comportamento.

-   Grupo_Societario_Cadastro_Compartilhado ficou genérico
    (Tipo_Cadastro como enumeração aberta) e já inclui
    \"dimensao_contabil\" ao lado de \"plano_de_contas\" --- mas
    \"tabela_de_preco\" e \"motor_regra\" ainda não têm sua própria
    tabela de associação concreta; isso fica para quando os módulos
    correspondentes forem especificados.

-   Cad_Empresa ganhou CNPJ e endereço --- a matriz é tratada como um
    estabelecimento em si (dados fiscais direto no cadastro da empresa),
    e Cad_Filial repete a mesma estrutura (CNPJ, endereço) para cada
    filial adicional; isso gera alguma redundância de campos entre
    Cad_Empresa e Cad_Filial. Uma alternativa seria tratar a matriz como
    só mais uma linha de Cad_Filial (com um Tipo_Filial = matriz), sem
    duplicar campos em Cad_Empresa --- optei pela duplicação por ser
    mais direta e por ser o que foi pedido; fica como ponto de atenção
    para sua confirmação. Regime tributário completo e demais detalhes
    fiscais além de CNPJ/IE/IM/endereço continuam Fase 1+.

-   Cad_Empresa_Endereco e Cad_Filial_Endereco seguem o mesmo padrão de
    Cad_Participante_Endereco (vigência própria, separada do resto do
    cadastro), mas sem Tipo_Endereco --- assumido um único endereço por
    empresa/filial nesta etapa; se precisar de endereço de
    cobrança/correspondência separado do fiscal, o mesmo padrão de
    Participante pode ser reaplicado aqui.

-   Cad_Empresa_Inscricao e Cad_Filial_Inscricao foram desmembrados de
    Cad_Empresa/Cad_Filial nesta revisão --- Inscrição
    Estadual/Municipal mudam quando a empresa/filial muda de endereço,
    mas o CNPJ e a própria empresa/filial continuam os mesmos, então
    essa vigência não pode ser a mesma do registro principal. Mantive
    Inscrição Estadual e Municipal juntas numa única tabela/vigência
    (mudam pelo mesmo evento --- mudança de endereço); se um dia
    precisarem de linhas do tempo independentes entre si, o mesmo padrão
    de desmembramento usado nos históricos de Participante
    (Cargo/Departamento/Salario) pode ser reaplicado aqui.

-   Mov_Lote_Lancamento e Mov_Lancamento passaram a referenciar
    Cad_Filial em vez de Cad_Empresa diretamente --- é a filial, não a
    empresa como um todo, que emite documento fiscal e lança
    contabilmente. Cad_Periodo_Contabil permanece no nível de Empresa
    (competência compartilhada); o ponto de atenção que esta nota
    levantava --- escrituração descentralizada por filial --- foi
    resolvido na revisão 24 com a nova Cad_Periodo_Contabil_Filial
    (seção 10), que traz o status analítico de aberto/fechado para o
    nível de filial, com fechamento em cascata a partir do período-mãe e
    reabertura pontual só da filial afetada.

-   Movimentação de Estoque (entrada, saída, transferência) permanece
    DELIBERADAMENTE fora do Fase 0, por decisão de Alberto --- não é uma
    lacuna esquecida, é um adiamento combinado, a ser retomado quando o
    módulo de Estoque for especificado na Fase 1.

-   Mov_Aprovacao_Instancia.Origem_Tipo ganhou aprovacao_orcamento nesta
    revisão --- pequena extensão pedida pela especificação do módulo
    Fase 1 Planejamento & Orçamento, que referencia esta instância
    (Cad_Orcamento.ID_Instancia_Aprovacao) para aprovar o orçamento em
    si, distinto do desvio orçamentário durante a execução (que já usava
    desvio_orcamento desde a revisão 4).

-   Cad_Usuario/Cad_Perfil/Cad_Usuario_Perfil/Cad_Permissao entraram
    nesta revisão como esqueleto genérico --- cobrem quem loga e o nível
    módulo+ação, mas não a granularidade fina de permissão por
    tela/campo dentro de cada módulo, que fica para quando cada módulo
    da Fase 1+ for detalhado. Um usuário pode ter mais de um perfil ao
    mesmo tempo (N:N com vigência); autenticação em si (senha, MFA, SSO)
    fica na camada de aplicação, fora do escopo deste dicionário.

-   Cad_CFOP entrou nesta revisão --- pequena extensão pedida pela
    especificação do módulo Fase 1 Compras, que guarda tanto o CFOP de
    origem (o que veio na nota do fornecedor) quanto o CFOP de entrada
    (o efetivamente usado), com a conversão sugerida entre os dois
    reaproveitando o Motor de Regras.

-   Cad_Produto_Servico e Cad_Produto_Servico_Dimensao_Valor ganharam
    Requer_Inspecao (booleano opcional) --- pedido pelo módulo de
    Compras, para decidir se um item exige inspeção de qualidade na
    entrada. Pode ser definido no produto específico ou herdado da
    família/classe (Cad_Produto_Servico_Dimensao_Valor); o produto
    sobrescreve a família quando os dois estiverem preenchidos.

-   Mov_Aprovacao_Instancia.Origem_Tipo ganhou pedido_compra nesta
    revisão --- mesmo padrão de aprovacao_orcamento, pedido pela
    especificação do módulo Fase 1 Compras, para aprovar o pedido de
    compra (ou o contrato de fornecimento contínuo) em si.

-   A entidade Mov_Pedido_Item_Destinacao, que aparecia como um registro
    completo nesta revisão anterior (antes de Compras ser especificado),
    foi retirada --- a definição real e definitiva agora vive no módulo
    de Compras (Fase 1), que decidiu o rateio por Percentual em vez de
    Quantidade. Esta revisão só mantém a menção conceitual (seção 5),
    sem redefinir a estrutura.

-   Cad_Empresa ganhou Modo_Custo_Medio (diário/mensal) nesta revisão
    --- pedido pela especificação do módulo Fase 1 Estoque. O período de
    apuração do custo médio em si (o que está aberto, o histórico de
    fechamentos) não vive aqui nem no período contábil
    (Cad_Periodo_Contabil) --- é um controle próprio do módulo de
    Estoque, deliberadamente independente do fechamento contábil.

-   Mov_Lote_Lancamento ganhou Origem_Tipo/ID_Origem nesta revisão ---
    mesmo padrão de referência genérica já usado em
    Mov_Aprovacao_Instancia, formalizando de modo consultável o que
    antes só constava em Descricao (texto livre). Motivado pelo módulo
    de Estoque, que precisa gerar um lote de lançamentos rastreável a
    partir do fechamento do período de custo médio
    (Origem_Tipo=fechamento_estoque).

-   Cad_Produto_Servico ganhou Produto_Controlado (booleano opcional)
    nesta revisão --- pedido pelo módulo Fase 1 Estoque, para inverter o
    padrão de acesso em produtos de uso restrito (ex.: nitrocelulose):
    fechado por padrão, só quem tem escopo explícito no Estoque acessa.

-   Cad_Motor_Regra_Resultado.Tipo_Resultado ganhou valor_preco_unitario
    e percentual_royalty nesta revisão --- pedidos pela especificação do
    módulo Fase 1 CRM & Vendas, que decidiu por Alberto ser especificado
    agora, fora da ordem original (Fase 4, no Documento Analítico) ---
    ver a nota correspondente no próprio dicionário de CRM & Vendas.

-   Mov_Aprovacao_Instancia.Origem_Tipo ganhou cotacao_venda nesta
    revisão --- mesmo padrão de pedido_compra/aprovacao_orcamento, mas
    aplicado num ponto diferente do fluxo: a aprovação de CRM & Vendas
    acontece na cotação, não no pedido (que já nasce confirmado).

-   Cad_Motor_Regra_Criterio.Campo ganhou licenciamento_produto nesta
    revisão --- pedido pela especificação do módulo Fase 1 CRM & Vendas,
    para completar as quatro dimensões de produto
    (classe/família/licenciamento/marca) citadas no Documento Analítico
    para tabela de preço, comissão e royalty.

-   Cad_Empresa ganhou Controla_Custo_Medio_Por_Lote (booleano) nesta
    revisão (13) --- comentário de Alberto sobre o módulo Fase 1
    Estoque, pendente desde antes de CRM & Vendas ser especificado:
    decide se a apuração de custo médio desce a nível de lote para
    produtos controlados, ou permanece só por produto+filial.

-   Cad_Motor_Regra_Criterio.Campo ganhou papel_comissionado na revisão
    13 --- pedido pela especificação do módulo Fase 1 CRM & Vendas, para
    resolver o percentual de comissão de cada papel de uma escada por
    regras separadas; na revisão 14, o valor comparado deixou de assumir
    implicitamente três papéis fixos e passou a referenciar o novo
    domínio aberto cargo_comercial (ver abaixo).

-   Mov_Lote_Lancamento.Origem_Tipo ganhou provisao_comissao_venda nesta
    revisão --- pedido pela especificação do módulo Fase 1 CRM & Vendas:
    o nascimento do pedido de venda gera uma provisão contábil da
    comissão/royalty estimados; a reversão e o lançamento da obrigação
    efetiva dependem de Contas a Receber (Fase 2, ainda não
    especificado).

-   Cad_Produto_Servico_Transportadora, Cad_Condicao_Pagamento e
    Cad_Condicao_Pagamento_Parcela entraram na revisão 13 --- os dois
    primeiros pedidos pela especificação do módulo Fase 1 CRM & Vendas;
    Cad_Condicao_Pagamento também passou a ser referenciado por Compras,
    por simetria pedida por Alberto. Na revisão 14, Alberto corrigiu o
    papel de Cad_Produto_Servico_Transportadora: não é o vendedor quem
    define a transportadora real --- isso pertence à área de
    Compras/Expedição, que ainda não foi especificada. Este cadastro
    passa a servir só como insumo de aptidão (qual transportadora atende
    qual produto) e como referência de custo para a estimativa feita na
    venda; a decisão operacional de fato é um gancho para a futura
    Expedição.

-   Cad_Classe_Sistema ganhou o domínio motivo_devolucao na revisão 13
    --- pedido pela especificação do módulo Fase 1 CRM & Vendas (e, por
    simetria, também usado por Compras), para normatizar o motivo de uma
    devolução em vez de texto livre, mantendo um campo de complemento
    digitável à parte. Na revisão 14, ao revisar esta lista, notei que o
    valor motivo_devolucao nunca tinha sido de fato incluído na
    enumeração de Cad_Classe_Sistema.Dominio (só descrito aqui em texto)
    --- corrigido junto com a inclusão de cargo_comercial (abaixo).

-   Cad_Classe_Sistema.Dominio ganhou cargo_comercial nesta revisão (14)
    --- pedido pela especificação da comissão em cascata do módulo CRM &
    Vendas: Alberto pediu uma hierarquia comercial (vendedor,
    superintendente, gerente) para calcular comissão em cascata, mas
    esclareceu que a profundidade não é fixa em três níveis (\"pode ter
    1 nível, quantos forem necessários\"). Por isso optei por um domínio
    aberto de cargo comercial, em vez de uma enumeração fixa de três
    valores --- o mesmo padrão já usado para motivo_devolucao e demais
    domínios: um novo cargo na hierarquia é uma linha nova em
    Cad_Classe_Sistema, nunca uma mudança de estrutura.

-   Cad_Participante_Historico_Hierarquia_Comercial é uma entidade nova
    nesta revisão (14), pedida pela especificação da comissão em cascata
    do módulo CRM & Vendas. Alberto descreveu a princípio campos simples
    (cargo comercial e superior direto em Cad_Participante); optei por
    elevar isso a uma tabela de histórico com vigência própria, seguindo
    o mesmo padrão já usado para Cargo/Departamento/Salario do
    colaborador --- porque a comissão de uma venda antiga precisa
    refletir o cargo/superior vigente na DATA daquela venda, não o
    cadastro atual (o mesmo princípio de fidelidade histórica usado em
    todo o dicionário desde a revisão 1). Fica como ponto de atenção
    para sua confirmação: se preferir os campos simples originalmente
    descritos, sem histórico de vigência, é uma simplificação possível,
    mas perde a garantia de que comissões já apuradas não sejam afetadas
    por uma promoção ou troca de superior posterior.

-   Cad_Participante ganhou ID_Participante_Vendedor_Principal e
    ID_Participante_Vendedor_Suplente nesta revisão (15) --- pedido pela
    especificação da fila de cotação do módulo Fase 1 CRM & Vendas: todo
    cliente deve ter um vendedor principal e um suplente, para que
    sempre exista alguém acompanhando (cobertura de falta/férias).
    Diferente de Cad_Participante_Historico_Hierarquia_Comercial
    (acima), aqui optei por campos SIMPLES, sem vigência própria ---
    Alberto foi explícito que não há máquina de estados de titularidade
    (\"o suplente pode entrar a qualquer momento\"), então não há o
    mesmo requisito de fidelidade histórica que justificou a tabela de
    histórico da hierarquia de comissão.

-   Cad_Motor_Regra_Criterio.Campo ganhou canal_origem nesta
    revisão (15) --- pedido pela especificação da fila de
    cotação/autoatendimento do módulo Fase 1 CRM & Vendas: permite regra
    de comissão (ou preço) distinta entre atendimento por vendedor e
    autoatendimento pelo Portal do Cliente, mesmo padrão genérico já
    usado para os demais critérios do motor.

-   Cad_Participante e Cad_Grupo_Economico ganharam Limite_Credito nesta
    revisão (16) --- pedido pela especificação do módulo Fase 2 Contas a
    Pagar/Receber: o Documento Analítico descreve a exposição de crédito
    consolidada por Grupo Econômico (\"saldo a receber em aberto mais o
    novo pedido\"); optei por um limite em cada um dos dois cadastros,
    não só no grupo, porque nem todo cliente pertence a um grupo
    econômico --- quando Cad_Grupo_Economico.Limite_Credito está
    preenchido, ele substitui a soma dos limites individuais dos
    membros; senão, cada participante responde pelo próprio limite. A
    exposição em si continua sempre derivada (nunca armazenada),
    calculada a partir de Mov_Titulo no módulo de Contas a
    Pagar/Receber.

-   Mov_Lote_Lancamento.Origem_Tipo ganhou baixa_titulo e
    reversao_provisao_comissao_venda nesta revisão (16) --- pedidos pela
    especificação do módulo Fase 2 Contas a Pagar/Receber, fechando o
    gancho deixado em aberto desde a revisão 13
    (provisao_comissao_venda): a liquidação financeira de um título e a
    reversão da provisão de comissão/royalty em obrigação efetiva a
    pagar agora têm origem própria e consultável, mesmo padrão genérico
    já usado para os demais tipos de lote.

-   Cad_Conta_Contabil (seção 10) já previa, desde antes da revisão 16,
    que ID_Tipo_Conta restringiria a escolha de conta \"numa baixa
    financeira\" --- o módulo de Contas a Pagar/Receber (Fase 2)
    reaproveita essa estrutura tal como está: assumo que o domínio
    tipo_conta (Cad_Classe_Sistema) passa a incluir Caixa e Aplicação
    como valores cadastrados, ao lado de Banco --- cadastro aberto, sem
    mudança estrutural.

-   Cad_Participante ganhou CNPJ_Raiz nesta revisão (17) --- pedido pela
    consolidação do módulo Fase 2 Contas a Pagar/Receber: um campo
    calculado automaticamente pelo sistema (os 8 primeiros dígitos de
    Documento_Principal, só PJ), nunca digitado nem exibido ao usuário
    --- Alberto foi explícito: \"para facilitar em quesitos de banco\...
    preenchido automaticamente pelo sistema\". Identifica participantes
    que são matriz/filiais da mesma empresa, usado para consolidar
    crédito não-financeiro e limite de crédito quando não há Grupo
    Econômico cadastrado.

-   Cad_Classe_Sistema.Dominio ganhou tipo_investimento_financeiro na
    revisão 17, e Cad_Conta_Contabil ganhou ID_Tipo_Investimento ---
    pedidos pela especificação do módulo Fase 2 Contas a Pagar/Receber:
    o tipo de investimento de uma conta de Aplicação decide o tratamento
    de PIS/COFINS do rendimento (gancho para a futura Contabilidade &
    Fiscal).

-   Mov_Lote_Lancamento.Origem_Tipo ganhou reprogramacao_titulo,
    rendimento_financeiro e taxa_bancaria na revisão 17 --- pedidos pela
    consolidação do módulo Fase 2 Contas a Pagar/Receber, mesmo padrão
    genérico já usado para os demais tipos de lote.

-   Cad_Classe_Sistema.Dominio ganhou tipo_credito_adiantamento,
    tipo_evento_conta_financeira e tipo_emprestimo nesta revisão (18)
    --- pedidos pela consolidação do módulo Fase 2 Contas a
    Pagar/Receber: o primeiro classifica a origem de um crédito
    comercial não-financeiro (bonificação, crédito tributário, entre
    outros --- generalização do que a revisão 17 registrava só como
    \"bonificação\"); o segundo classifica um evento lançado direto numa
    conta de banco/aplicação (rendimento, perda, tarifa, taxa de
    administração, entre outros) e SUBSTITUI o valor tipo_taxa_bancaria
    criado na revisão 17 (que cobria só tarifa, sem espaço para
    \"perda\" --- correção de um gap identificado por Alberto); o
    terceiro classifica um empréstimo bancário (hot money, capital de
    giro, financiamento de longo prazo, entre outros).

-   Mov_Lote_Lancamento.Origem_Tipo ganhou emprestimo na revisão 18 ---
    pedido pela consolidação do módulo Fase 2 Contas a Pagar/Receber,
    mesmo padrão genérico já usado para os demais tipos de lote.

-   Cad_Classe_Sistema.Dominio ganhou tipo_indexador_financeiro na
    revisão 19 --- pedido pela consolidação do módulo Fase 2 Contas a
    Pagar/Receber: classifica o indexador de um empréstimo pós-fixado
    (CDI, IPCA, SELIC, entre outros), usado em
    Mov_Emprestimo.ID_Indexador só quando a taxa contratada não é
    prefixada.

-   Cad_Classe_Sistema.Dominio ganhou tipo_ocorrencia_cnab na revisão 20
    e tipo_classificacao_extrato, tipo_documento_cnab e
    tipo_finalidade_pagamento_cnab na revisão 21 --- pedidos pela
    especificação e depois pela consolidação (Revisão 2) do módulo Fase
    2 Tesouraria. Nesta revisão (22), os quatro foram revisados para
    nome canal-neutro --- tipo_ocorrencia_retorno_bancario,
    tipo_documento_cobranca e tipo_finalidade_pagamento
    (tipo_classificacao_extrato já não carregava \"cnab\" no nome,
    mantido como estava) ---, a pedido de Alberto, já que o módulo que
    os motivou passou a cobrir também API e Open Finance, não só arquivo
    CNAB. tipo_ocorrencia_retorno_bancario é o único domínio deste
    dicionário em que um nome já publicado (revisão 20) foi alterado, e
    não só estendido; Alberto confirmou explicitamente que está tudo bem
    alterar nome já publicado nesta fase de especificação (ainda não é
    sistema rodando).

-   Cad_Classe_Sistema.Dominio ganhou tipo_notificacao_sistema e
    tipo_provedor_integracao_bancaria nesta revisão (22) --- pedidos
    pela consolidação (Revisão 3) do módulo Fase 2 Tesouraria: o
    primeiro classifica o tipo de notificação que um e-mail do
    participante pode receber (Cad_Participante_Email_Tipo_Notificacao,
    seção 4); o segundo classifica o provedor técnico de integração
    bancária (ex.: Celcoin), quando não é o próprio banco diretamente.

-   Cad_Participante_Email, Cad_Participante_Email_Tipo_Notificacao e
    Cad_Participante_Dados_Bancarios são entidades novas nesta revisão
    (22), seção 4 --- pedidas pela consolidação (Revisão 3) do módulo
    Fase 2 Tesouraria: a primeira dupla resolve o destinatário de cada
    notificação da régua de cobrança; a terceira pré-preenche os dados
    do favorecido numa remessa de pagamento.

-   Mov_Aprovacao_Instancia.Origem_Tipo ganhou bloqueio_regua_cobranca
    na revisão 22 --- pedido pela consolidação (Revisão 3) do módulo
    Fase 2 Tesouraria e pelo patch correspondente em CRM & Vendas:
    paralelo a desvio_credito, mesmo motor de régua de aprovação, agora
    cobrindo também o gatilho de bloqueio por atraso de cobrança dentro
    de Mov_Cotacao_Venda.

-   APOSENTADO nesta revisão (24):
    Cad_Participante.Opcao_Regime_Regular_Ibs_Cbs (seção 4), criado na
    revisão 23 como primeiro esboço de como o Simples Nacional decide
    entre recolhimento unificado e regime regular de IBS/CBS. Quando a
    Fase 2 Contabilidade & Fiscal detalhou o tema a fundo (Revisão 4,
    seção 7), ficou claro que a opção é SEMESTRAL por CNPJ, com janelas
    específicas (set/2026→1º sem/2027 e mar/2027→2º sem/2027) e trava de
    retorno de dois anos se o participante tomar crédito de bem de
    capital no regime híbrido --- muito mais rico que um booleano solto.
    Cad_Participante_Regime_Ibs_Cbs (Fase 2 --- Contabilidade & Fiscal)
    substitui este campo.

-   APOSENTADOS nesta revisão (24):
    Cad_Produto_Servico_Dados_Servico.ID_Cst_Sugerido e
    ID_Cclasstrib_Sugerido (seção 5). Alberto redirecionou a sugestão de
    CST/cClassTrib --- tanto de produto (entrada) quanto de serviço ---
    para ser sempre uma decisão do Motor de Regras (seção 8), nunca um
    campo estático no cadastro, mesmo quando a variação na prática é
    pequena (\"mesmo que varie pouco, melhor deixar mais genérico que
    deixar no cadastro travado\"). Cad_Produto_Servico_Dados_Produto não
    chegou a ganhar campos equivalentes por esse mesmo motivo --- nunca
    existiu estática, foi direto para o motor.

-   Cad_Periodo_Contabil ganhou o nível de filial nesta revisão (24),
    via a nova Cad_Periodo_Contabil_Filial (seção 10) --- ver a nota
    específica logo acima sobre Mov_Lote_Lancamento/Mov_Lancamento para
    o racional completo.

-   Cad_Participante ganhou Propagar_Limite_Credito nesta revisão (24)
    --- pedido pela consolidação do módulo Fase 2 Contas a Pagar/Receber
    (seção 4): a propagação de Limite_Credito por CNPJ_Raiz (revisão 17)
    foi corrigida de automática para condicional a este booleano,
    preenchido na matriz.

-   Mov_Aprovacao_Lote é uma entidade nova nesta revisão (24), seção 9
    --- pedida pela consolidação do módulo Fase 2 Contas a
    Pagar/Receber: a camada de aprovação de caixa precisa suportar
    desvio individual (instância avulsa, como já existia) e desvio
    agregado (várias instâncias sob uma única decisão de lote);
    Mov_Aprovacao_Instancia ganhou ID_Lote_Aprovacao opcional para o
    vínculo.

-   Addendum a esta mesma revisão (24): Mov_Lote_Lancamento.Origem_Tipo
    (seção 10) ganhou perda_credito_vencido --- gap identificado só
    depois, ao consolidar a Fase 2 Contas a Pagar/Receber (Revisão 7):
    Mov_Credito.Contabiliza_Na_Inclusao=true precisa de uma origem de
    lote própria para baixar como perda contábil o saldo de crédito não
    aplicado até a Data_Validade.

-   Cad_Produto_Servico e Cad_Produto_Servico_Dimensao_Valor ganharam
    Requer_Inspecao_Saida nesta revisão (25) --- pedido pela
    especificação do módulo Fase 1 Expedição (seção 2 daquele
    documento): o mesmo mecanismo de herança-com-sobreposição de
    Requer_Inspecao (revisão 9, acima), espelhado para o aval de
    qualidade ANTES DO EMBARQUE em vez de na entrada. Os dois campos são
    deliberadamente independentes --- nenhuma validação cruzada entre
    eles --- porque a mesma família de produto pode, na prática, exigir
    inspeção só num dos dois sentidos, nos dois, ou em nenhum.

-   Ativo Imobilizado e Manutenção (seção 12) é uma seção inteiramente
    nova nesta revisão (26) --- ver o racional completo lá. Vale
    registrar aqui a mudança na tabela da seção 16 (\"Como os módulos de
    negócio vão se conectar aqui\"): a linha \"Imobilizado\", que desde
    revisões anteriores era só um placeholder para um módulo de negócio
    futuro ainda não especificado, foi REMOVIDA --- o cadastro do ativo
    em si (Cad_Ativo_Imobilizado) passou a viver diretamente na Fase 0,
    como transversal reaproveitado por Produção e Expedição, em vez de
    nascer como módulo à parte; Cad_Conta_Contabil
    (ID_Tipo_Conta=Imobilizado) e Cad_Destinacao continuam existindo
    exatamente como antes, só a linha da tabela que mudou.

-   Mov_Ativo_Manutencao.Valor_Total (seção 12) é informado diretamente
    nesta revisão --- não linkado item a item a
    Mov_Nota_Fiscal_Entrada_Item (Compras), diferente do padrão que
    Expedição usa para frete (Mov_Expedicao_Saida_Custo_Frete); se a
    Mlegate quiser rastrear exatamente qual nota de peça/serviço compôs
    cada manutenção, é uma extensão futura da mesma entidade, mesmo
    padrão de vínculo leve já usado alhures.

-   Cad_Ativo_Imobilizado (seção 12) não implementa o caso de \"ativo
    concedido\" (ex.: rodovia com concessão até uma data fixa,
    depreciação calculada de trás para frente a partir dela) que o
    Documento Analítico chegou a mencionar em nível conceitual --- só o
    caso padrão, vida útil fixa contada para frente a partir de
    Data_Aquisicao; fica registrado para quando (e se) a Mlegate tiver
    um ativo desse tipo.

-   Cad_Ativo_Imobilizado (seção 12) é deliberadamente DISTINTO de
    Cad_Equipamento (Fase 1 --- Produção, seção 9): Cad_Equipamento
    rastreia uma máquina DEPOIS de vendida a um cliente, para
    assistência técnica faturável; Cad_Ativo_Imobilizado rastreia um
    ativo que a própria Mlegate possui e usa (frota, máquina de produção
    interna), para depreciação e manutenção. Não há hoje nenhum vínculo
    entre os dois --- uma máquina que a Mlegate fabrica para si mesma
    (em vez de vender) nasceria em Cad_Ativo_Imobilizado, nunca em
    Cad_Equipamento.

-   Revisão 27 --- patch pedido pela especificação do módulo Fase 5
    Folha & RH (seção 4, abaixo): Cad_Participante_Historico_Cargo,
    Cad_Participante_Historico_Departamento e
    Cad_Participante_Historico_Salario ganharam ID_Vinculo (referência a
    Cad_Vinculo_Emprego, entidade nova que nasce no próprio módulo de
    Folha & RH) --- os três históricos existiam desde antes de \"vínculo
    de emprego\" ser formalizado como conceito próprio, escopados só por
    ID_Participante; isso misturaria o histórico de
    cargo/departamento/salário de matrículas diferentes da mesma pessoa
    numa recontratação. Cad_Participante_Historico_Cargo ganhou também
    ID_Cbo (Classificação Brasileira de Ocupações, exigida pelo evento
    de admissão do eSocial); Cad_Participante_Historico_Departamento
    teve ID_Departamento resolvido definitivamente para
    Cad_Dimensao_Contabil_Valor (ficava em aberto desde a revisão
    original desta entidade); Cad_Participante_Dependente ganhou
    Elegivel_Irrf, mas permaneceu no nível do PARTICIPANTE, não do
    vínculo --- o dependente é da pessoa, não da matrícula.

-   Cad_Classe_Sistema (seção 3) ganha, na especificação do módulo Fase
    5 Folha & RH, sete novos domínios: cbo,
    categoria_trabalhador_esocial, motivo_desligamento_esocial,
    tipo_evento_esocial, rubrica_esocial, tipo_afastamento_esocial e,
    nesta revisão (33), tipo_dependente_esocial (substitui o
    Grau_Parentesco fixo de Cad_Participante_Dependente, seção 4,
    alinhado à Tabela 7 oficial do eSocial) --- todos cadastros abertos,
    mesmo padrão genérico já usado no resto do dicionário; nenhuma
    mudança estrutural em Cad_Classe_Sistema em si, só novos valores de
    Domínio.

-   Revisão 28 --- segundo patch pedido pela consolidação do módulo Fase
    5 Folha & RH, desta vez sobre o Motor de Regras e a contabilização
    (seções 8 e 10): Alberto descreveu um fluxo de duas etapas para cada
    verba nova --- o contador classifica se ela contabiliza
    (Cad_Rh_Verba.Contabilizavel, no documento de Folha & RH) e, se sim,
    aponta as pernas contábeis, muitas vezes por uma chave mais complexa
    que o código da verba sozinho (verba+centro de custo,
    verba+departamento). Em vez de uma entidade nova
    (Cad_Rh_Verba_Regra_Contabil, chegou a ser cogitada), optei por
    reaproveitar o Motor de Regras já existente, mesmo padrão
    \"específico vence o genérico\" já usado por CRM & Vendas e pela
    tributação de IBS/CBS: Cad_Motor_Regra_Criterio.Campo ganhou
    verba_rh e departamento; Cad_Motor_Regra_Resultado.Tipo_Resultado
    ganhou conta_contabil_debito e conta_contabil_credito. Separei a
    exigência de abertura por centro de custo/departamento --- que
    Alberto descreveu como propriedade de CONTAS específicas, não da
    regra da verba --- num campo próprio em Cad_Conta_Contabil
    (ID_Dimensao_Abertura_Obrigatoria), reaproveitando
    Mov_Lancamento_Dimensao (já existente) como mecanismo.
    Mov_Lote_Lancamento.Origem_Tipo ganhou folha_pagamento e
    provisao_ferias_decimo_terceiro, mesmo padrão genérico já usado para
    os demais tipos de lote.

-   Revisão 28, segundo tema: o GED (seção 11) foi reaproveitado pela
    Fase 5 Folha & RH para três anexos distintos, sem nenhum campo novo
    --- mesmo mecanismo já usado por Expedição (foto de inspeção):
    documento de curso/treinamento/exame médico em Mov_Rh_Ficha_Evento;
    RG/CTPS em Cad_Vinculo_Emprego; e contrato social em
    Cad_Participante --- este último não exclusivo de colaborador,
    disponível para qualquer participante que precise reter documento
    societário.

-   Revisão 29 --- patch pedido pela rodada de verificação de compliance
    de Alberto (legislação trabalhista, Manual de Orientação do eSocial,
    Lei 14.611/2023, pesquisa anual do IBGE, NIRE/Junta Comercial,
    PAIC): Cad_Participante ganhou Sexo (administrativo, distinto de
    identidade de gênero) e Cor_Raca (autodeclarada, lista oficial do
    IBGE/eSocial); Cad_Participante_Historico_Cargo ganhou
    Nivel_Lideranca --- os três, junto da taxonomia de categoria
    remuneratória em Cad_Rh_Verba (Fase 5), sustentam o relatório de
    transparência salarial da Lei 14.611/2023, especificado naquele
    módulo (seção 13).

-   Revisão 29, segundo tema (pesquisa anual do IBGE ---
    PAS/PAC/PIA/PAIC): a esmagadora maioria das categorias exigidas já
    era coberta pelo desenho existente (extração/relatório, não
    modelagem nova); o único gap estrutural genuíno era CNAE, ausente em
    todo o dicionário --- Cad_CNAE (cadastro oficial com vigência,
    padrão igual a Cad_NCM) e Cad_Filial_Atividade (ID_Filial, ID_CNAE,
    Principal booleano) resolvem isso no nível de unidade local que a
    PIA exige, com uma atividade principal e N secundárias por filial,
    confirmado por Alberto.

-   Revisão 29, terceiro tema (NIRE): Cad_Junta_Comercial (uma por UF) e
    os campos NIRE/ID_Junta_Comercial em
    Cad_Empresa_Inscricao/Cad_Filial_Inscricao resolvem o gap --- não
    havia, antes desta revisão, nenhum campo de registro na Junta
    Comercial, só o enum Cad_Participante.Origem_Cadastro
    (auto_jucesp/auto_jucerj), que registra a origem da busca
    automática, não o NIRE em si. Por pedido de Alberto, o NIRE também
    passa a alimentar o bloco de identificação do SPED Contábil (Fase 2
    Contabilidade & Fiscal) --- ver aquele documento.

-   Revisão 29, quarto tema (responsáveis/contador/sócios):
    Cad_Empresa_Responsavel unifica responsável legal/procurador e
    contador (mesma forma --- pessoa vinculada à empresa, com vigência
    ---, diferindo só no campo Registro_Crc do contador) e ganhou
    ID_Filial opcional para o caso de escrituração descentralizada,
    seguindo o mesmo princípio \"específico vence o genérico\" do Motor
    de Regras; Cad_Empresa_Socio ficou separado por ter atributos
    próprios (percentual, se é administrador) e nunca varia por filial.

-   Revisão 29, quinto tema (PAIC/construção civil): nova seção 14 (Obra
    e Medição) --- Cad_Obra, Mov_Obra_Medicao e Mov_Obra_Medicao_Item,
    confirmados por Alberto (cliente de construção civil na carteira,
    com medições periódicas para clientes como a Vale). A integração de
    Cad_Obra como dimensão de custeio em Produção/Estoque, e de
    Mov_Obra_Medicao com um Origem_Tipo de faturamento em Contas a
    Pagar/Receber, fica como patch pendente para quando esses módulos
    forem revisados novamente --- ver seção 14.

-   Revisão 30 --- patch pontual pedido pela consolidação do módulo Fase
    5 Folha & RH: Cad_Participante_Dados_Bancarios.Tipo_Conta ganha
    conta_salario, ao lado de corrente/poupanca --- a folha passa a
    gerar título a pagar de verdade (Fase 2 --- Contas a Pagar/Receber)
    e arquivo bancário de fato (Fase 2 --- Tesouraria) para pagar
    colaboradores, e a conta-salário tem regime de tarifação próprio
    (Resolução CMN 3.402/2006, isenta de tarifa ao titular) que a
    remessa bancária precisa diferenciar de uma conta corrente comum.

-   Revisão 31 --- patch pedido pela especificação do processo de
    Recrutamento e Seleção, nova seção 2 do módulo Fase 5 Folha & RH
    (revisão 6): Cad_Participante_Historico_Cargo corrige uma lacuna que
    já existia desde a revisão 27 --- \"Cargo\" era texto livre, sem
    cadastro próprio; Alberto foi explícito de que \"o cargo tem que
    estar cadastrado na folha\" --- os três campos soltos (Cargo texto,
    ID_Cbo, Nivel_Lideranca) saem daqui e passam a viver, versionados
    por vigência, no novo Cad_Rh_Cargo (Fase 5), referenciado por um
    único ID_Cargo. Cad_Pre_Cadastro ganha os três campos de
    consentimento/descarte de candidato exigidos pela LGPD (Lei
    13.709/2018) --- retenção do currículo além do processo seletivo
    específico só com consentimento explícito do candidato; sem
    consentimento, o dado é eliminado no encerramento do processo, nunca
    retido por uma base legal alternativa. Mov_Pre_Cadastro_Conversao
    ganha ID_Vaga_Candidato (rastreabilidade opcional de qual
    candidatura originou a contratação).
    Mov_Aprovacao_Instancia.Origem_Tipo ganha abertura_vaga, com régua
    sempre opcional para este gatilho.

-   Revisão 32 --- quinto patch pedido pela consolidação do módulo Fase
    5 Folha & RH, desta vez cobrindo cinco pontos levantados por Alberto
    numa única rodada: (1) transferência de colaborador entre filiais
    --- nova Cad_Participante_Historico_Filial, mesmo padrão de
    Cad_Participante_Historico_Departamento/Cargo;
    Cad_Vinculo_Emprego.ID_Filial (Fase 5) deixa de ser a filial atual e
    passa a ser só a filial de ADMISSÃO; (2) transferência para outra
    empresa do mesmo grupo econômico, com continuidade de tempo de
    serviço --- resolvida inteiramente no módulo de Folha & RH
    (Cad_Vinculo_Emprego.ID_Vinculo_Origem_Transferencia), sem campo
    novo aqui; (3) empréstimo temporário de colaborador entre
    departamentos/filiais --- Tipo_Alocacao {definitiva, emprestimo} +
    Data_Fim_Prevista em Cad_Participante_Historico_Departamento e no
    novo Cad_Participante_Historico_Filial; (4) substituição de função
    com diferencial salarial --- Tipo_Alocacao {definitiva,
    substituicao} + Data_Fim_Prevista + Valor_Diferencial em
    Cad_Participante_Historico_Cargo, aplicado por uma verba própria no
    motor de folha (Fase 5); (5) dissídio coletivo e piso de salário
    mínimo --- Cad_Filial ganha ID_Categoria_Sindical_Padrao (com
    override por cargo, Fase 5) e Cad_Participante_Historico_Salario
    ganha Origem_Alteracao, distinguindo mudança individual de reajuste
    coletivo/ajuste automático de piso; as entidades novas de categoria
    sindical, reajuste coletivo e salário mínimo, e de benefícios (plano
    de saúde, odontológico, vale-transporte, vale-refeição, previdência
    privada), vivem inteiramente no módulo de Folha & RH (novas seções
    16 e 17 daquele documento) --- ver aquele documento (revisão 9) para
    o desenho completo.

-   Revisão 33 --- sexto patch pedido pela consolidação do módulo Fase 5
    Folha & RH, cobrindo a rodada de Portal do Colaborador, dependentes
    e tabela salarial: (1) Cad_Participante_Dependente ampliada ---
    Data_Nascimento (obrigatório), CPF, Incapaz_Permanente,
    Cursando_Ensino_Superior_Tecnico, Renda_Anual_Declarada,
    ID_Tipo_Dependente (domínio eSocial aberto, substitui o antigo
    Grau_Parentesco fixo) e novo Elegivel_Salario_Familia ---
    elegibilidade de IRRF e salário-família passam a ser calculadas
    automaticamente por idade/incapacidade/renda, em vez de campo
    solto; (2) Cad_Participante_Historico_Salario ganha
    ID_Step_Tabela_Salarial e Justificativa_Fora_Tabela, resolvidos pela
    nova tabela salarial opcional por empresa (cargo × grupo × step,
    Fase 5 --- seção 16-B); (3) Cad_Classe_Sistema ganha o sétimo
    domínio eSocial deste dicionário, tipo_dependente_esocial. O
    restante das entidades novas desta rodada (fluxo de pedido de férias
    em duas etapas, política de antecedência, solicitação de dependente
    pelo portal, limite de renda de ascendente, regra de dependente por
    benefício, comprovação anual de salário-família, pensão alimentícia
    com múltiplos pensionistas, tabela salarial cargo/grupo/step) vive
    inteiramente no módulo de Folha & RH --- ver aquele documento
    (revisão 10) para o desenho completo.

-   Revisão 35 --- nova seção 15, Índices e Taxas de Câmbio, transversal
    inteiramente novo pedido por Alberto: Cad_Serie_Cotacao unifica
    índice financeiro (IGPM, IPCA) e taxa de câmbio na MESMA entidade,
    por serem estruturalmente idênticos --- um nome e um histórico de
    valor por data (Mov_Serie_Cotacao_Valor) ---, evitando que o novo
    módulo Fase 6 Gestão de Contratos (reajuste por índice) e a Variação
    Cambial de Contabilidade & Fiscal (câmbio) cada um cadastrasse o
    seu; a busca/atualização automática do valor nos órgãos emissores
    (IBGE, Banco Central, Receita Federal) fica deliberadamente fora
    deste dicionário, como camada de aplicação futura --- mesmo
    tratamento já dado a CNAB/API bancária (Tesouraria) e à transmissão
    de eventos do eSocial (Fase 5). A tabela da seção 16 (\"Como os
    módulos de negócio vão se conectar aqui\") ganhou a referência a
    Cad_Serie_Cotacao em duas linhas: Contabilidade & Fiscal e Gestão de
    Contratos / Projetos.

-   Revisão 36: Mov_Obra_Medicao/Mov_Obra_Medicao_Item (seção 14) foram
    aposentados --- duplicavam o mecanismo de medição, agora unificado e
    transversal às duas posições (Contratante/Contratado) em
    Mov_Gestao_Contrato_Medicao (Fase 6 --- Gestão de Contratos, revisão
    4). Cad_Obra encolheu para só a classificação PAIC, amarrada a
    Cad_Gestao_Contrato (ID_Contrato) em vez de ter cabeçalho próprio de
    participante/filial/datas.

-   Revisão 37 --- generalização do período de fechamento (seção 10):
    Cad_Periodo_Contabil/Cad_Periodo_Contabil_Filial viram
    Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial, ganhando
    ID_Bloco. Isso torna DESATUALIZADAS três notas anteriores, mantidas
    acima como registro histórico da decisão de cada época, mas
    superadas por esta revisão: a nota da revisão original
    (\"Cad_Periodo_Contabil foi adicionado\... Regras de
    fechamento/reabertura de período\... ficam para quando o módulo de
    Contabilidade for detalhado\") --- agora generalizado para todo
    bloco, com o comportamento específico de cada um descrito no próprio
    módulo; a nota sobre Mov_Lote_Lancamento/Mov_Lancamento
    (\"Cad_Periodo_Contabil permanece no nível de Empresa\... resolvido
    na revisão 24 com a nova Cad_Periodo_Contabil_Filial\") --- mesma
    mecânica, agora por trás do bloco \"contabilidade\"; e a nota de
    Modo_Custo_Medio (\"o período de apuração do custo médio\... é um
    controle próprio do módulo de Estoque, deliberadamente independente
    do fechamento contábil\") --- o controle continua independente
    (bloco \"estoque\" próprio, sem relação de causa/efeito com
    \"contabilidade\"), mas a estrutura de status deixou de ser um
    ponteiro único exclusivo do Estoque e passou a ser a mesma tabela
    genérica usada por todos os blocos; ver Estoque (revisão 10) para o
    desenho completo daquela migração. Cad_Rh_Periodo_Folha (Folha & RH)
    segue o mesmo caminho --- ver aquele documento (revisão 13).

-   Revisão 38 --- Cad_Classe_Sistema (seção 3) ganha o domínio
    tipo_chamado_portal, único ponto de patch nesta Fase 0 pedido pela
    especificação do novo módulo Fase 7 Portal do Cliente; o restante
    daquele módulo é inteiramente por referência (Usuários e Permissões,
    seção 13; GED, seção 11) e não exigiu nenhuma outra mudança
    estrutural aqui.

-   Revisão 39 --- rodada de correção decorrente da revisão geral de
    módulos pedida por Alberto, depois que todos os módulos do escopo
    original já estavam entregues: uma auditoria cruzada encontrou seis
    bugs de consolidação, quatro deles corrigidos aqui (dois vivem
    inteiramente no documento do próprio módulo, ver aquele documento)
    --- (1) onze domínios eSocial/RH citados na seção 16 desde as
    revisões 27-33 mas nunca incluídos no enum de
    Cad_Classe_Sistema.Dominio (seção 3), mais um órfão
    (tipo_beneficio_rh) nem sequer citado; (2)
    contrato_aquisicao/contrato_venda citados por Gestão de Contratos
    mas nunca incluídos em Mov_Aprovacao_Instancia.Origem_Tipo (seção
    9); (3) a citação desatualizada de Folha & RH (revisão 10 → 13,
    seção 18); (4) Mov_Ativo_Depreciacao e Mov_Ativo_Manutencao
    (seção 12) lançavam direto em Mov_Lancamento sem nenhum Origem_Tipo
    consultável em Mov_Lote_Lancamento --- corrigido com
    depreciacao_ativo_imobilizado e manutencao_ativo_capitalizada. Esta
    mesma auditoria também desenhou, por pedido de Alberto, o custeio de
    Produção em tempo real por categoria (cinco novos Origem_Tipo,
    seção 10) e a reclassificação periódica de Curto/Longo Prazo em
    Contas a Pagar/Receber (Meses_Limite_Curto_Prazo em Cad_Empresa,
    seção 2, e o Origem_Tipo reclassificacao_prazo_titulo) --- o desenho
    completo de cada um vive no documento do módulo correspondente
    (Produção e Contas a Pagar/Receber), não aqui. Os outros dois bugs
    da mesma auditoria --- bloco de fechamento \"contabilidade\" nunca
    implementado de fato em Contabilidade & Fiscal, e seis referências
    stale a Cad_Periodo_Contabil em Planejamento & Orçamento --- vivem
    inteiramente nos documentos daqueles módulos.

-   Revisão 40 --- Alberto observou, ao abrir os documentos do modelo
    entidade-relacional recém-entregues, que Cad_NCM e Cad_CFOP
    apareciam \"com a estrutura somente o id\". Pesquisa confirmou que o
    dicionário técnico já tinha 3 campos em cada (identificador, código,
    descrição) --- a tabela PK/FK daqueles documentos é que só lista
    chave primária e chaves estrangeiras, e nenhum dos dois cadastros
    tem FK nenhuma, daí a leitura de \"só o id\" (corrigido também nos
    documentos do modelo ER, que passam a listar os campos soltos de
    qualquer entidade sem nenhuma FK). Mas a pergunta de Alberto foi
    além do problema de exibição --- pediu para detalhar os campos com
    base na estrutura oficial de cada órgão responsável (\"como código
    de município do IBGE\"), e a pesquisa confirmou lacunas reais:
    Cad_CFOP ganhou Titulo e nove indicadores booleanos publicados pela
    própria tabela oficial (Nota Técnica 2023.002, v2.10); Cad_NCM
    ganhou Aliquota_Ipi e Unidade_Estatistica; Cad_CNAE ganhou Secao; e,
    gap que eu mesmo encontrei ao validar a estrutura ISO 4217 (não
    pedido por Alberto), Cad_Moeda ganhou Casas_Decimais e
    Codigo_Numerico_ISO. Cad_Pais/Cad_Estado/Cad_Municipio já usavam
    Codigo_IBGE desde a revisão original; Cad_Natureza_Juridica já tinha
    Código+Descrição+Grupo alinhados à CONCLA; Cad_NBS permanece só
    Código+Descrição --- não encontrei evidência de campo adicional
    publicado pela Receita para a NBS.

-   Revisão 41 --- Bloco 1 da validação geral (Relatório de Validação
    Geral, achados V-01 a V-17, V-04a e J-01). Decisões de Alberto
    registradas nesta revisão: vigência sempre com início e fim,
    31/12/9999 para fim indefinido (\"é uma data válida e gera
    velocidade em consultas de banco\"); troca de código oficial sempre
    como registro novo, para manter o histórico; país renomeado, país
    extinto e mudança real de país tratados como situações diferentes;
    Cad_Estado e Cad_Municipio só brasileiros; evitar campos compostos e
    desmembrar sempre que houver; saldos contábeis e de estoque
    guardados por período fechado (\"com anos de uso vai influenciar
    diretamente na performance\"), e saldo de Contas a Pagar/Receber sem
    sentido guardar; lançamento extemporâneo não altera o passado;
    lançamento com data num período fechado exige reabrir, ajustar e
    fechar de novo; fechamento por filial, em sequência, inclusive entre
    blocos. Ficaram para o Bloco 3 o cadastro de processos (novo módulo
    Jurídico) e o escopo de acesso genérico; para o Bloco 2, as demais
    inscrições e atributos fiscais (CRT, regime, NF-e, SPED, Reinf,
    IRPJ/CSLL).

-   Revisão 42 --- tipo lógico \"código (n)\" (seção 2.6) aplicado a
    todos os campos de identificação --- os zeros à esquerda fazem parte
    do código, pedido de Alberto; Cad_NCM substituído por um cadastro
    genérico de classificação de mercadorias, com a estrutura completa
    do Portal Único (pai e filho, sintético e analítico), seções do SH e
    harmonização com CN, TARIC, HTSUS e China pelo SH6
    (Cad_Nomenclatura_Mercadoria, Cad_Nomenclatura_Mercadoria_Pais,
    Cad_SH_Secao, Cad_Classificacao_Mercadoria,
    Cad_Classificacao_Mercadoria_Sucessao,
    Mov_Classificacao_Mercadoria_Carga,
    Cad_Produto_Servico_Classificacao_Exterior); o NCM como base do
    Imposto Seletivo (Cad_NCM_Imposto_Seletivo) e os Ex da TIPI
    (Cad_NCM_Ex_Tipi); facilitadores de preenchimento por CEP e CNPJ
    (Receita Federal, Junta Comercial) com o registro da consulta
    (Mov_Consulta_Cadastro_Externo e \_Campo); e-mail com tamanho e
    validação. Convenção completa na Fase 0, seção 2.6 (revisão 42).

-   Revisão 43 --- Bloco 2 (fiscal): produto e serviço (atributos
    fiscais do produto, conversão de unidade, CEST, Código de Tributação
    Nacional da NFS-e), local da operação para o IBS e a CBS
    (Cad_Local_Operacao), habilitação em regimes especiais federais por
    linha do pedido (Cad_Habilitacao_Regime_Especial: REIDI e REPES),
    alíquotas por estado e município e o indicador de alíquota de
    referência, ECD e ECF (natureza da conta, signatários, quadro
    societário), o rastro das decisões do Motor de Regras com sugestão
    de tratamento e aprendizado com aprovação (Mov_Decisao_Motor,
    \_Contexto, \_Precedente, Mov_Motor_Regra_Sugestao e \_Criterio,
    Cad_Motor_Aprendizado_Parametro), e cargas das tabelas oficiais
    generalizadas (Cad_Tabela_Oficial, Mov_Carga_Tabela_Oficial, em
    lugar de Mov_Classificacao_Mercadoria_Carga); 39 domínios novos em
    Cad_Classe_Sistema. Desenho completo e decisões de Alberto no
    documento Validação do Bloco 2 (documentos/18).

-   Revisão 44 --- dois domínios novos em Cad_Classe_Sistema
    (forma_opcao_regime_imobiliario e meio_recolhimento_tributo) para os
    parâmetros da opção pelo regime especial de imóveis e para o meio de
    recolhimento da apuração imobiliária; código da obra e CIB de
    Cad_Local_Operacao com 30 caracteres como tamanho definitivo.
    Detalhe na revisão 16 de Contabilidade & Fiscal e no histórico do
    Bloco 2 (documentos/19).

-   Revisão 45 --- Cad_Usuario_Escopo, escopo genérico de acesso por
    usuário, que aposenta Cad_Regua_Aprovador_Escopo (e, nos módulos,
    Cad_Estoque_Escopo_Usuario e Cad_Rh_Escopo_Usuario);
    Cad_Dado_Sensivel e Mov_Acesso_Dado_Sensivel, com a nova ação
    ver_dado_sensivel em Cad_Permissao;
    Cad_Participante_Dados_Pessoa_Fisica, Cad_Participante_Deficiencia
    (uma linha por deficiência, cada uma com a sua data de início) e
    Cad_Participante_Estrangeiro, com Sexo e Cor_Raca saindo de
    Cad_Participante; Cad_Participante_Documento_Fiscal com emissão,
    estado emissor e validade e Cad_Participante_Endereco com o tipo
    residencial; ID_Ato_Societario em Cad_Empresa_Socio e em
    Cad_Empresa_Responsavel (esta também com ID_Procuracao, o papel
    encarregado_dados e sem Registro_Crc); Cad_Pre_Cadastro com
    Dados_Basicos desmembrado e o consentimento calculado a partir da
    Fase 8; Cad_Documento_Classe com marco inicial da guarda, fundamento
    legal e categoria sensível, e Cad_Documento_Retencao com ID_Processo
    no lugar de Sob_Processo_Judicial; oito novos valores de Origem_Tipo
    em Mov_Lote_Lancamento, o bloco de fechamento juridico e três novos
    gatilhos de aprovação; mecanismo de validação de dados legais
    provisórios pela régua de aprovação (área validacao_dado_legal); 33
    domínios novos em Cad_Classe_Sistema (30 do Bloco 3, mais area_rh,
    tipo_servico_lote_cnab e tipo_deducao_dere, que já eram usados por
    campos e faltavam na lista), com rubrica_esocial e
    tipo_afastamento_esocial aposentados, e quatro tipos novos de
    notificação. Desenho aprovado e histórico do bloco nos documentos 20
    e 22 do Projeto.

18\. Próximo passo

Com a Fase 1 completa (Planejamento/Orçamento, Compras, Estoque, CRM &
Vendas, Produção, Expedição), a Fase 2 completa (Contas a Pagar/Receber,
Tesouraria, Contabilidade & Fiscal) e o novo transversal de Ativo
Imobilizado e Manutenção (seção 12, revisão 26), as revisões 27 a 33 são
sete patches sucessivos, todos pedidos pela consolidação do módulo Fase
5 Folha & RH, pela rodada de verificação de compliance que a seguiu, ou
pela especificação do processo de Recrutamento e Seleção/Portal do
Colaborador mais recente: a revisão 27 escopou os três históricos do
colaborador por vínculo de emprego; a revisão 28 estendeu o Motor de
Regras (verba_rh/departamento → conta contábil de débito/crédito) e
reaproveitou o GED para três anexos documentais; a revisão 29 --- a
única com seção nova (14, Obra e Medição) --- acrescentou
Sexo/Cor_Raca/Nivel_Lideranca (Lei 14.611/2023), CNAE e NIRE/Junta
Comercial (pesquisa anual do IBGE),
Cad_Empresa_Responsavel/Cad_Empresa_Socio (responsáveis legais,
contador, quadro societário) e Cad_Obra/Mov_Obra_Medicao (PAIC,
construção civil); a revisão 30 fez a folha gerar título a pagar e
arquivo bancário de verdade; a revisão 31 fechou o cadastro de cargo
(deixa de ser texto livre) e acrescentou os campos de retenção LGPD de
candidato; a revisão 32 fechou uma rodada inteira de
transferência/empréstimo/substituição de colaborador e preparou o
terreno para dissídio/salário mínimo/benefícios; esta revisão 33 amplia
dependente (elegibilidade automática de IRRF/salário-família) e prepara
o terreno (Cad_Participante_Historico_Salario) para a tabela salarial
especificada no próprio módulo de Folha & RH. Ver o documento próprio de
Folha & RH (revisão 13) para o desenho completo do processo; a decisão
de qual módulo vem depois continua sendo de Alberto --- inclusive se e
quando abrir a rodada de servidor estatutário/RJU, levantada mas ainda
não desenhada (ver Notas daquele documento).

Revisão 37 --- construída junto com o patch correspondente em nove
outros documentos (Compras, CRM & Vendas, Estoque, Produção, Expedição,
Contas a Pagar/Receber, Tesouraria, Planejamento & Orçamento, Folha & RH
e Gestão de Contratos), todos migrando ou ganhando controle de período
pelo mesmo mecanismo genérico desta seção 10:
Cad_Bloco_Fechamento/Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial.
O painel único (consulta cruzando estas três entidades) fica registrado
aqui como comportamento a construir na camada de aplicação, sem tela
própria neste dicionário --- mesmo tratamento já dado a outras consultas
transversais deste documento (ex.: manutenção vencida, seção 12).

*Revisão 38 --- construída junto com o novo documento Fase 7 --- Portal
do Cliente, o último módulo do escopo original do dicionário: cadastro
de usuário/perfil de acesso (seção 13) e GED (seção 11) reaproveitados
sem alteração; único patch aqui é o novo domínio tipo_chamado_portal
(Cad_Classe_Sistema, seção 3), usado por Mov_Portal_Chamado, a única
entidade genuinamente nova daquele módulo. Com isso, todos os módulos do
escopo original (Documento Analítico) estão entregues.*

*Revisão 39 --- construída junto com a revisão geral de relacionamentos
entre módulos pedida por Alberto (\"revisão geral em relação a
relacionamentos dos módulos, eventuais redundâncias\... a parte de
contabilizações passando por todos os módulos\"), a primeira rodada de
auditoria cruzada depois que o escopo original inteiro foi entregue:
seis bugs de consolidação encontrados e corrigidos (quatro aqui, dois
nos documentos de Contabilidade & Fiscal e Planejamento & Orçamento),
mais o desenho do custeio de Produção em tempo real por categoria e da
reclassificação periódica de Curto/Longo Prazo, ambos com patch nesta
Fase 0 (novos Origem_Tipo e Meses_Limite_Curto_Prazo) e o desenho
completo no documento do módulo correspondente. A decisão de continuar
--- uma nova rodada de comentários sobre qualquer documento já entregue,
ou um módulo fora do escopo original --- fica, como sempre, a critério
de Alberto.*

*Revisão 40 --- construída junto com a atualização dos 13 documentos do
modelo entidade-relacional (entregues nesta mesma rodada): quatro
cadastros oficiais (Cad_CFOP, Cad_NCM, Cad_CNAE, Cad_Moeda) detalhados
com os campos publicados pelo respectivo órgão responsável, motivado por
uma observação de Alberto sobre os documentos do modelo ER que, ao ser
pesquisada, revelou lacunas reais além do problema de exibição que a
motivou (ver a nota correspondente, seção 17). Nenhuma outra estrutura
deste dicionário foi tocada nesta revisão. A decisão de continuar ---
revisar outro cadastro oficial, abrir uma nova rodada de comentários, ou
considerar o dicionário estável --- fica, como sempre, a critério de
Alberto.*

*Revisão 41 --- construída junto com as revisões correspondentes de
Estoque, Compras, CRM & Vendas, Produção, Expedição, Planejamento &
Orçamento, Tesouraria, Contabilidade & Fiscal, Contas a Pagar/Receber,
Folha & RH e Gestão de Contratos, e com o modelo entidade-relacional
regerado. Próximos passos combinados com Alberto: Bloco 2 (fiscal ---
produto e documento fiscal, CST/CSOSN, DIFAL/FCP, SPED, EFD-Reinf,
IRPJ/CSLL) e Bloco 3 (folha e jurídico --- eSocial, tabelas
progressivas, processos, LGPD, societário, contratos), cada um com
desenho próprio para aprovação antes de consolidar.*

*Revisão 42 --- tipo \"código\", classificação de mercadorias
harmonizada, Imposto Seletivo por NCM e facilitadores de preenchimento.
Atributos de NCM do Portal Único (DUIMP/DU-E) e tarifas de outros países
ficam para o módulo de Comércio Exterior, como decidido por Alberto.
Próximos passos: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico).*

*Revisão 43 --- Bloco 2 (fiscal) da validação geral consolidado junto
com Compras 17, CRM & Vendas 12 e Contabilidade & Fiscal 15. Próximo
passo combinado com Alberto: Bloco 3 (folha e jurídico), com desenho
próprio para aprovação antes de consolidar.*

*Revisão 44 --- pontos em aberto do Bloco 2 respondidos por Alberto e
consolidados junto com Contabilidade & Fiscal 16. Próximo passo
combinado com Alberto: Bloco 3 (folha e jurídico), com desenho próprio
para aprovação antes de consolidar.*

*Revisão 45 --- Bloco 3 (folha e jurídico) consolidado junto com Folha &
RH 16, Estoque 14, Gestão de Contratos 7, Contabilidade & Fiscal 17,
Contas a Pagar/Receber 12 e o documento novo Fase 8 --- Jurídico
(revisão 1). Pontos que seguem em aberto: conferência da quantidade de
códigos das tabelas oficiais do eSocial contra o material oficial (os
leiautes do S-2500 e do S-2501 já foram conferidos com o XSD oficial),
parâmetros provisórios de INSS, IRRF, distribuição de lucros e LGPD até
a validação de RH e contador, e o regime geral de bens imóveis, que
aguarda o regulamento.*

*Revisão 46 --- Bloco 4 (EFD-Reinf e S-1000) consolidado junto com
Contabilidade & Fiscal 18, Folha & RH 17, Fase 8 --- Jurídico 2, Compras
e CRM & Vendas (só o texto da série das notas e o tipo de
comercialização rural do item), conferido contra o XSD oficial da Reinf
de 23/09/2026 e o Manual de Orientação do Usuário 2.1.2.1. Próximo
bloco: MIT e DCTFWeb, com o calendário de feriados e os vencimentos por
periodicidade. Seguem em aberto os parâmetros provisórios até a
validação de RH e contador e o regime geral de bens imóveis, que aguarda
o regulamento.*

*Revisão 47 --- Bloco 5 (MIT, DCTFWeb e recolhimento) consolidado junto
com Contabilidade & Fiscal (revisão 19), Folha & RH (revisão 18) e
Contas a Pagar/Receber (revisão 13). Seguem em aberto, no registro de
pendências (documento 26), os vencimentos a validar pelo contador, as
contas da provisão, os pontos que dependem do primeiro XML real da
DCTFWeb, o Integra Contador e os diagramas.*

*Revisão 48 --- ajustes da Folha da NT 07/2026 do eSocial (documento 28)
consolidados junto com Folha & RH (revisão 19), por comando "consolidar"
de Alberto, com as premissas do documento: contagem dos 60 dias do
infoMesmoMtv do término do afastamento anterior ao início do novo
(P-38), códigos 23, 24, 27 e 28 a partir de 14/12/2026 (P-39) e todo
salário existente migrado como mês (P-41). Aplicada nos arquivos
Markdown do Projeto; os documentos Word e o modelo entidade-relacional
dependem dos scripts de geração, que não estavam disponíveis.*


*Revisão 49 --- correções de nomenclatura da auditoria de 04/10/2026 (documento 29), aplicadas nos arquivos Markdown e nos Word e no modelo ER regerados a partir deles.*


*Revisão 51 --- Cad_Feriado ganha Natureza e Vale_Descanso_Trabalhista (descanso semanal remunerado e feriado ponte, Folha & RH revisão 21), consolidada por comando "consolidar" de Alberto em 05/10/2026. Aplicada no arquivo Markdown do Projeto.*



19\. Anexo --- Entidades e domínios da revisão 3 (documentos 33 a 46)

Revisão 3 do dicionário: este anexo reúne 37 entidades novas de Motores Transversais, vindas dos documentos de desenho 33 a 46, que Alberto aprovou e mandou consolidar em 12/10/2026. As alterações em entidades que já existiam aparecem nas próprias tabelas (campos marcados "Novo na revisão 3" ou "Alterado na revisão 3"). As regras legais citadas (alíquotas, prazos, versões de leiaute, códigos oficiais) são parâmetros com vigência, nunca valores fixos no código.

19.1. Framework de comunicação, documento, NFS-e e conteúdo da NF-e (documento 33, blocos A.1 a A.4)

Cad_Dfe_Driver

Registro do plugin que fala com uma autoridade fiscal (SEFAZ por SOAP, Ambiente Nacional por REST, prefeitura de São Paulo por webservice). É onde o princípio framework/plugin ganha tabela: entrar numa autoridade nova é uma linha nova, não código novo.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Driver** | *identificador* | --- |
| **ID_Dfe_Driver_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Dfe_Driver_Versao). ID_Dfe_Driver é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (até 30) --- identidade* | Código do plugin (ex.: SEFAZ_SOAP, ADN_REST, PREFEITURA_SP), único. |
| **Nome** | *texto* | Nome do plugin para tela e log. |
| **Tipo_Canal** | *enumeração {soap, rest, arquivo}* | Como o plugin se comunica: webservice SOAP (SEFAZ, prefeitura), API REST (Ambiente Nacional da NFS-e) ou arquivo (canal sem webservice). |
| **Versao_Driver** | *código (até 20)* | Versão do plugin; a troca de versão é uma nova versão do registro. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Autoridade_Fiscal

Quem recebe o documento: SEFAZ de uma UF, SEFAZ Virtual (SVRS, SVAN), Ambiente Nacional da NF-e, Sefin Nacional e ADN da NFS-e Nacional (hosts distintos) ou a Prefeitura de São Paulo.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Autoridade_Fiscal** | *identificador* | --- |
| **ID_Autoridade_Fiscal_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Autoridade_Fiscal_Versao). ID_Autoridade_Fiscal é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (até 30) --- identidade* | Código da autoridade (ex.: SEFAZ_SP, SVRS, AN_NFE, SEFIN_NFSE, ADN_NFSE, PREF_SP), único. |
| **Nome** | *texto* | Nome da autoridade para tela e log. |
| **Tipo** | *enumeração {sefaz_uf, sefaz_virtual, ambiente_nacional, sefin_nfse, adn_nfse, prefeitura, plataforma_cbs, componente_local}* | Natureza da autoridade. A NFS-e Nacional separa a Sefin Nacional (emissão, DPS, eventos, parâmetros) do ADN (distribuição, DANFSe), porque são hosts distintos --- correção do doc 34. |
| **ID_Estado** | *referência (Cad_Estado, opcional)* | UF atendida, quando a autoridade é de uma UF (sefaz_uf); vazio nas autoridades nacionais. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional)* | Município da autoridade, quando é municipal (prefeitura); vazio nas demais. |
| **ID_Driver** | *referência (Cad_Dfe_Driver)* | O plugin que fala com esta autoridade. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Autoridade_Fiscal_Atendimento

Quem atende cada UF ou município, para cada modelo, tipo de emissão e perfil de contribuinte. Permite atender todas as UFs por cadastro (uma UF que passa a usar a SVRS é uma linha nova) e rotear São Paulo: optantes do Simples, MEI e autônomos pelo Emissor Nacional, os demais pelo sistema paulistano.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Autoridade_Fiscal_Atendimento** | *identificador* | --- |
| **ID_Estado** | *referência (Cad_Estado, opcional) --- identidade* | UF atendida; vazio quando o atendimento é municipal. Exatamente um entre ID_Estado e ID_Municipio é preenchido. |
| **ID_Municipio** | *referência (Cad_Municipio, opcional) --- identidade* | Município atendido (NFS-e); vazio quando o atendimento é por UF. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo do documento fiscal atendido (55, 65, NFS-e etc.). |
| **Tipo_Emissao** | *enumeração {normal, contingencia} --- identidade* | Autoridade da emissão normal ou da contingência (ex.: SVC no lugar da SEFAZ de origem). |
| **Perfil_Contribuinte** | *enumeração {todos, simples_nacional, mei, profissional_liberal_autonomo, demais, sociedade_uniprofissional, simples_damsp, entidade_imune, exclusivo_ibs_cbs}* | Perfil do contribuinte que decide a autoridade de atendimento. O perfil sociedade_uniprofissional é derivado de Cad_Empresa_Regime_Iss (regime fixo_sociedade_profissionais vigente na data), não digitado de novo. Valores simples_damsp e entidade_imune: doc 35. |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal)* | A autoridade que atende esta combinação. |
| **Motivo_Rota** | *enumeração {optante, opcao_pendente, discussao_administrativa, impedimento}, opcional* | Motivo pelo qual o contribuinte do Simples emite pelo Emissor Nacional (Resolução CGSN 189, §§ 1º e 1º-A): optante, opção pendente, discussão administrativa que possa gerar inclusão retroativa ou sob efeito de impedimento (art. 12). |
| **Veda_Documento_Somente_Icms** | *booleano, opcional* | Verdadeiro quando é vedado à ME e à EPP emitir NFS-e em operação sujeita apenas ao ICMS (§ 1º-B): regra de validação na emissão. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Autoridade_Fiscal_Servico

Endereços e operações de cada autoridade, por modelo e ambiente: autorização, consulta de recibo e de protocolo, status do serviço, evento, inutilização, distribuição DF-e e consulta de DPS.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Autoridade_Fiscal_Servico** | *identificador* | --- |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal) --- identidade* | Autoridade dona do serviço. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo do documento a que o serviço se aplica. |
| **Tipo_Servico** | *enumeração {autorizacao, consulta_recibo, consulta_protocolo, status_servico, evento, inutilizacao, distribuicao_dfe, consulta_dps, emissao_dps, emissao_decisao, consulta_nfse, verificacao_dps, registro_evento, consulta_eventos, distribuicao_nsu, consulta_dfe_nsu, danfse, parametros_municipais, envio_nfts, envio_lote_nfts, teste_lote_nfts, consulta_nfts, consulta_lote, consulta_info_lote, cancelamento_nfts, consulta_emissao, envio_rps, envio_lote_rps, teste_envio_lote_rps, consulta_nfse_recebidas, consulta_nfse_emitidas, consulta_informacoes_lote, cancelamento_nfse, consulta_cnpj, envio_lote_async, consulta_situacao_lote, emissao_guia_async, consulta_situacao_guia, consulta_guia, obter_token, apuracao_cbs_debitos, apuracao_cbs_creditos, apuracao_cbs_pagamentos, apuracao_cbs_recolhimentos, apuracao_cbs_situacao, calculadora_tributos_local} --- identidade* | Tipo de serviço da autoridade (autorização, consulta, evento, inutilização, distribuição, NFTS, canal paulistano, APIs da Plataforma da CBS e Calculadora de Tributos local). |
| **Ambiente** | *enumeração {producao, homologacao} --- identidade* | Ambiente do serviço (produção ou homologação). |
| **Versao_Servico** | *código (até 10)* | Versão do serviço publicada pela autoridade (ex.: 4.00). |
| **Url** | *texto* | Endereço do serviço (WSDL ou rota da API), cadastrado e nunca fixo no código. |
| **Operacao** | *texto* | Nome da operação SOAP ou rota REST a chamar. |
| **Timeout_Segundos** | *número* | Tempo máximo de espera pela resposta, em segundos. |
| **Exige_Certificado** | *booleano* | Se o serviço exige certificado digital do contribuinte (TLS mútuo e/ou assinatura). |
| **Metodo_Http** | *enumeração {get, post, head}, opcional* | Método HTTP do serviço de API (NFS-e Nacional). |
| **Modelo_Caminho** | *texto, opcional* | Modelo do caminho da rota, com parâmetros (ex.: /nfse/{chave}/eventos). |
| **Tipo_Autenticacao** | *enumeração {mtls_icp_brasil, outro}, opcional* | Autenticação do serviço: mTLS com certificado ICP-Brasil A1 ou A3 (sem token no caminho do contribuinte). |
| **Formato_Mensagem** | *enumeração {soap_xml, json_xml_gzip_base64}, opcional* | Formato da mensagem: SOAP/XML (NF-e) ou JSON com XML em GZip e Base64 (NFS-e Nacional). |
| **Limite_Itens_Resposta** | *número, opcional* | Máximo de documentos por chamada (ADN: 50 DF-e). |
| **Intervalo_Minimo_Consulta_Minutos** | *número, opcional* | Intervalo mínimo entre consultas (status do serviço: 3 minutos; distribuição com ultNSU = maxNSU: 60). |
| **Limite_Diario_Aberturas** | *número, opcional* | Limite de aberturas (solicitações) por dia da API; 4 por dia na API de apuração da CBS v2; excedê-lo gera erro 429. |
| **Janela_Maxima_Dias** | *número, opcional* | Janela máxima em dias que cada retorno cobre (8 dias na API da CBS v2); regra de agendamento das consultas. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Dfe_Leiaute

Versão do leiaute de cada modelo de documento fiscal e a nota técnica que a tornou obrigatória. A troca de versão (como as NTs 2026.002 a 2026.010) é uma linha nova. Guarda só versão e datas; alíquotas e calendário de transição ficam em Cad_Aliquota e Cad_Calendario_Transicao (D-N95; revisão 11).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Leiaute** | *identificador* | --- |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo a que a versão do leiaute se aplica. |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal, opcional) --- identidade* | Autoridade a que esta versão do leiaute se aplica. Vazio quando a versão vale para todas as autoridades do modelo (NF-e, NFC-e, CT-e, MDF-e); preenchido na NFS-e, onde o Ambiente Nacional e a Prefeitura de São Paulo têm versões próprias (a paulistana tem duas linhas: versão 1, ISS, e versão 2, IBS/CBS). Suspeita S-3 do documento 45, confirmada na consolidação. |
| **Versao_Leiaute** | *código (até 10) --- identidade* | Versão do leiaute (ex.: 4.00 da NF-e). |
| **Nota_Tecnica** | *texto, opcional* | Nota técnica (ou ato) que tornou a versão obrigatória, ex.: NT 2026.004. |
| **ID_Pacote_Schema** | *referência (Cad_Documento, opcional)* | Pacote de schemas (XSD) da versão, guardado no GED. |
| **Data_Inicio_Facultativo** | *data, opcional* | Primeiro dia em que o leiaute pode ser usado de forma facultativa, antes da obrigatoriedade (que é o Vigencia_Inicio desta versão). |
| **Versao_Qrcode** | *código (até 5), opcional* | Versão do QR Code do documento auxiliar (NFC-e: 2.00 usa CSC e SHA-1; 3 não usa CSC e só assina na contingência, NT 2025.001). |
| **Versao_Xml** | *código (até 10), opcional* | Valor do atributo versao do XML (a DPS e a NFS-e só aceitam 1.00 e 1.01). |
| **Versao_Xsd** | *texto, opcional* | Pacote de esquemas (XSD) em uso, com a data de publicação (ex.: pacote de 27/07/2026), usado para validar o XML. |
| **Versao_Anexo_Leiaute** | *texto, opcional* | Versão do anexo de leiaute que guia o desenho (ex.: Anexo VI v1.04.01 e Anexo VII v1.03.00 da NFS-e). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Dfe_Codigo_Retorno

Catálogo dos códigos de retorno das autoridades (cStat e equivalentes) com a ação padrão: reenviar, consultar o recibo, corrigir ou entrar em contingência. Evita decidir o que fazer com a rejeição dentro do código.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Codigo_Retorno** | *identificador* | --- |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo a que o código pertence. |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal) --- identidade* | Autoridade que emite o código; passa a fazer parte da identidade junto com o modelo, o código e a natureza. |
| **Codigo** | *código (até 10) --- identidade* | Código de retorno publicado pela autoridade (cStat, código de erro). |
| **Descricao** | *texto* | Descrição oficial do código (xMotivo). |
| **Natureza** | *enumeração {autorizado, rejeitado, denegado, em_processamento, erro_transitorio, alerta} --- identidade* | Natureza do código; 'alerta' não rejeita o documento e entra na identidade porque o mesmo código pode existir como erro e como alerta. Revisão 50 (documento 234; D-N604: Q231-2 (d)): a rejeição 301 (Uso Denegado: irregularidade fiscal do emitente, regra 1C17-40) deixa de existir em 04/09/2023 (NT 2023.002 v1.00 e Ajuste SINIEF 10/2023): o emitente em situação irregular passa a receber a **rejeição 781** (regra 1C17-38, "Emissor não habilitado para emissão da NF-e/NFC-e") e a nota não fica denegada. A tabela da NT diz modelos 55 e 65, e o texto fala só da NFC-e (Q234-2). A denegação por irregularidade do destinatário não muda. |
| **Acao_Padrao** | *enumeração {nenhuma, reenviar, consultar_recibo, corrigir, contingencia}* | O que o framework faz por padrão com este retorno (nenhuma quando o documento foi autorizado). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 50 --- campos alterados: Natureza.*

Cad_Dfe_Emitente_Configuracao

Como cada filial emite cada modelo em cada ambiente: certificado, responsável técnico (software house), CSC da NFC-e e envio síncrono ou em lote. Segredos ficam no cofre; aqui só a referência.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Emitente_Configuracao** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial) --- identidade* | Filial emitente. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo emitido pela filial. |
| **Ambiente** | *enumeração {producao, homologacao} --- identidade* | Ambiente de emissão. |
| **ID_Certificado** | *referência (Cad_Certificado_Digital)* | Certificado digital usado na assinatura e na transmissão deste modelo. |
| **ID_Participante_Responsavel_Tecnico** | *referência (Cad_Participante, opcional)* | Pessoa jurídica responsável técnica pelo sistema emissor (grupo infRespTec da NF-e). |
| **Identificador_Csrt** | *código (até 2), opcional* | Identificador do CSRT (idCSRT) informado à SEFAZ; vazio quando o modelo não usa. |
| **ID_Segredo_Csrt** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 70 (documento 284, Q284-2; D-N771): o CSRT guardado **cifrado** no cofre (tipo `csrt`); o segredo nunca volta em consulta. **Substitui** `Referencia_Cofre_Csrt` (texto). |
| **Identificador_Csc** | *código (até 6), opcional* | Identificador do CSC da NFC-e (idToken) cadastrado na SEFAZ; vazio nos demais modelos e quando o QR Code v3 dispensa o CSC. |
| **ID_Segredo_Csc** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 70 (documento 284, Q284-2; D-N771): o CSC da NFC-e guardado **cifrado** no cofre (tipo `csc`). **Substitui** `Referencia_Cofre_Csc` (texto). |
| **Envio_Sincrono** | *booleano* | Sim = autorização síncrona (indSinc); não = envio em lote com consulta de recibo. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Serie_Documento_Fiscal

Séries por filial, modelo e ambiente. Cobre a série da NF-e, a série da DPS e a série do RPS paulistano.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Serie** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial) --- identidade* | Filial dona da série. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo a que a série se aplica. |
| **Ambiente** | *enumeração {producao, homologacao} --- identidade* | Ambiente da série; produção e homologação numeram separadas. |
| **Serie** | *código (até 5) --- identidade* | Série do documento (serie da NF-e, da DPS ou do RPS). |
| **Numero_Inicial** | *número* | Primeiro número a ser reservado na série (contador). |
| **Tipo_Numeracao** | *enumeração {documento, dps, nfse_decisao}* | Tipo da numeração da série: a DPS emitida pelo ERP fica na faixa 00001 a 49999 (E0010); a numeração da NFS-e por decisão judicial é controlada pelo contribuinte. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Serie_Documento_Controle

Último número usado de cada série (uma linha por série). A reserva do próximo número usa controle de concorrência otimista da camada de integração com o banco (D-1), para dois processos nunca pegarem o mesmo número.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Serie** | *referência (Cad_Serie_Documento_Fiscal) --- chave primária compartilhada* | Série controlada; uma linha por série. |
| **Ultimo_Numero** | *número* | Último número já reservado na série; o próximo é este mais um. |
| **Data_Hora_Ultima_Reserva** | *data/hora* | Momento da última reserva de número. |

Mov_Documento_Fiscal

O documento fiscal em si, de qualquer modelo (NF-e, NFC-e, NFS-e, CT-e, MDF-e, NFCom...), emitido ou recebido, eletrônico ou não. É a fonte de chave, protocolo, status e arquivos. A nota de negócio aponta para ele e guarda cópia (snapshot) da chave, do protocolo e da autorização, gravada no momento da autorização (D-N1).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Documento_Fiscal** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Filial emitente (Papel = emitido) ou destinatária (Papel = recebido). |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo do documento (55, 65, NFS-e, 57, 58, 62 etc.). |
| **Papel** | *enumeração {emitido, recebido}* | Se a empresa emitiu o documento ou o recebeu. |
| **Ambiente** | *enumeração {producao, homologacao}* | Ambiente em que o documento foi autorizado. |
| **ID_Serie** | *referência (Cad_Serie_Documento_Fiscal, opcional)* | Série controlada pelo ERP; vazia no documento recebido de terceiro. |
| **Numero** | *código (até 15), opcional* | Número do documento; vazio no rascunho, antes da reserva do número definitivo. |
| **Chave_Acesso** | *código (até 50), opcional* | Chave de acesso: 44 posições na NF-e e demais DF-e, 50 na NFS-e Nacional. Vazia no rascunho e no documento não eletrônico. |
| **Identificador_Dps** | *código (até 45), opcional* | Id da DPS (DPS + 42 posições) da NFS-e Nacional; vazio nos demais modelos. |
| **Tipo_Emissao** | *enumeração {normal, fs, nota_fiscal_facil, epec, fs_da, svc_an, svc_rs, offline, nao_eletronico}* | Forma de emissão (tpEmis): normal (1); fs (2); nota_fiscal_facil (3, regime especial NFF: quem assina e transmite é a SVRS); epec (4); fs_da (5); svc_an (6); svc_rs (7); offline (9: NFC-e e NF-e 55 com DANFE Simplificado Tipo 2); nao_eletronico. Distingue cada forma de contingência (revisão 3, docs 33, 34 e 42). O EPEC não vale para NF-e de PR e PB (NT 2014.001 v1.40) nem para o CT-e. |
| **Processo_Emissao** | *enumeração {aplicativo_contribuinte, aplicativo_sebrae, aplicativo_fisco, paa}, opcional* | procEmi: 0 aplicativo do contribuinte, 3 aplicativo do SEBRAE (no CT-e OS o 3 é aplicativo do Fisco, Q-9), 4 provedor de assinatura e autorização (PAA, NT 2025.001). Não existe na GTV-e. |
| **ID_Leiaute** | *referência (Cad_Dfe_Leiaute, opcional)* | Versão do leiaute usada na emissão, escolhida pela data de emissão e pelo ambiente; vazia no documento não eletrônico. |
| **Status** | *enumeração {rascunho, assinado, em_transmissao, autorizado, rejeitado, denegado, cancelado, inutilizado, substituido}* | Estado do documento no ciclo de emissão. |
| **Origem_Tipo** | *enumeração {nota_fiscal_saida, nota_fiscal_entrada, expedicao, outro, operacao_imobiliaria, aquisicao_imovel}, opcional* | Tipo da entidade de negócio que originou o documento. Revisão 6 (documento 62, D-N151 e D-N152): operacao_imobiliaria é a NF-e ABI emitida (ID_Origem aponta Mov_Operacao_Imobiliaria) e aquisicao_imovel é a NF-e ABI recebida (ID_Origem aponta Mov_Aquisicao_Imovel). |
| **ID_Origem** | *referência genérica, opcional* | Registro de origem conforme Origem_Tipo (ID_Nota da nota de saída ou de entrada, ID_Expedicao do MDF-e; Mov_Operacao_Imobiliaria na NF-e ABI emitida e Mov_Aquisicao_Imovel na NF-e ABI recebida --- revisão 6). |
| **Data_Hora_Emissao** | *data/hora, opcional* | Data e hora de emissão; vazia no rascunho. |
| **Data_Hora_Autorizacao** | *data/hora, opcional* | Data e hora da autorização (dhRecbto); vazia até autorizar. |
| **Protocolo_Autorizacao** | *código (até 16), opcional* | Protocolo de autorização. A NFCom tem 16 posições (tipo do autorizador, UF, ano, site e sequencial de 10); a NF-e e a NF-e ABI têm 15. |
| **ID_Documento_Xml_Assinado** | *referência (Cad_Documento, opcional)* | XML assinado, antes do envio. |
| **ID_Documento_Xml_Autorizado** | *referência (Cad_Documento, opcional)* | XML autorizado (com protocolo), guardado no GED. |
| **ID_Documento_Impresso** | *referência (Cad_Documento, opcional)* | Representação impressa (DANFE, DANFSe), quando guardada. |
| **Hash_Xml** | *código (até 64), opcional* | Hash do XML autorizado, para conferência de integridade. |
| **Url_Qrcode** | *texto, opcional* | URL do QR Code (NFC-e, NFCom e demais), calculada e guardada. |
| **Nsu** | *código (até 15), opcional* | NSU do documento na distribuição DF-e (só recebidos). |
| **ID_Distribuicao** | *referência (Mov_Dfe_Distribuicao, opcional)* | Consulta de distribuição que trouxe o documento (só recebidos). |
| **ID_Documento_Fiscal_Substituido** | *referência (Mov_Documento_Fiscal, autorreferência, opcional)* | No documento substituto, aponta o documento que ele substituiu (NFS-e substituída). |
| **Tipo_Conteudo** | *enumeração {resumo, completo}, opcional* | DistDFe: resNFe (resumo, chega antes do XML) ou procNFe (completo, depois da ciência da operação). |
| **Situacao_Informada_Autoridade** | *enumeração {autorizada, denegada, cancelada}, opcional* | resNFe/cSitNFe: situação do documento informada pela autoridade no resumo. |
| **Valor_Total_Informado** | *número, opcional* | resNFe/vNF: valor total da nota informado no resumo. |
| **Documento_Emitente_Informado** | *código (até 14), opcional* | resNFe/CNPJ ou CPF: documento do emitente informado no resumo (CNPJ alfanumérico aceito). |
| **Nome_Emitente_Informado** | *texto, opcional* | resNFe/xNome: nome do emitente informado no resumo. |
| **Inscricao_Estadual_Emitente_Informada** | *código (até 14), opcional* | resNFe/IE: inscrição estadual do emitente informada no resumo. |
| **ID_Participante_Emitente** | *referência (Cad_Participante, opcional)* | Emitente cadastrado; vazio para fornecedor ainda não cadastrado (só a identificação informada). Revisão 41 (documento 212, seção 5.3, Q212-7; D-N553): no documento emitido pela plataforma em nome do fornecedor (Papel = emitido e ID_Filial = filial da plataforma, que transmite), este campo aponta o fornecedor em cujo nome o documento sai; vale até o ato e o leiaute saírem (C292). |
| **Situacao_Idoneidade** | *enumeração {idoneo, nao_idoneo, a_reavaliar}, opcional* | Revisão 17 (D-N272): só no documento recebido (Papel = recebido): se o emitente estava em situação cadastral impeditiva na data de emissão do documento (art. 121 do Decreto 12.955/2026); a situação impeditiva é a do parâmetro de Cad_Dfe_Parametro_Regra. Marca o documento sem apagar nada. Recalculada quando a situação do participante muda, com a trilha de auditoria do valor anterior: quando uma versão regular passa a valer de forma retroativa sobre a data de emissão de documentos nao_idoneo, o documento vai para a_reavaliar e o crédito não reabre sozinho. O usuário com a ação aprovar pode corrigir (D-N274 e D-N276), marcando idoneo ou mantendo nao_idoneo, com motivo e fundamento, sem esperar o ato conjunto do art. 122, parágrafo único. |
| **Motivo_Situacao_Idoneidade** | *texto, opcional* | Revisão 17 (D-N272): o motivo da marca e, na correção manual, o fundamento (a decisão ou o ato que regularizou). Obrigatório quando a situação é corrigida pelo usuário. |
| **Situacao_Idoneidade_Federal** | *enumeração {idoneo, inidoneo_art_51, comprovado_pagamento_recebimento}, opcional* | Revisão 35 (documento 189, seção 3.3; D-N513: Q189-2): Só no documento recebido. inidoneo_art_51 quando o emitente era inapto ou baixado e o documento é de data igual ou posterior a Data_Inicio_Efeito_Inidoneidade (art. 51 da IN RFB 2.119/2022); comprovado_pagamento_recebimento quando o usuário com a ação aprovar registra a comprovação do § 5º (pagamento do preço e recebimento dos bens ou utilização dos serviços). O motivo e o fundamento usam o Motivo_Situacao_Idoneidade. O Motor avisa na apuração do IRPJ e da CSLL (despesa), do IPI, do PIS e da Cofins (crédito); não retira o crédito sozinho. A regra da CBS e do IBS (Situacao_Idoneidade, art. 121 do Decreto 12.955) não muda. |
| **Origem_Dados_Entrada** | *enumeração {importado_de_xml, digitado}, opcional* | Revisão 35 (documento 188, C4; D-N506 e D-N510: Q188-5): Só no documento recebido: se o número, a série e a data vieram de arquivo XML importado ou foram digitados porque não há XML. Importado de XML: os três campos vêm do arquivo e não podem ser alterados; se o XML veio errado, a correção é importar o arquivo certo ou descartar o documento, nunca editar os campos. A regra vale para toda nota que entra por XML (também Mov_Nota_Fiscal_Entrada e Mov_Nfts). Digitado: o usuário informa os três campos. Leitura minha: o campo fica no documento fiscal; o contador confere o desenho no C4 do documento 188. |
| **ID_Formato_Impressao** | *referência (Cad_Classe_Sistema, domínio = formato_impressao_dfe), opcional* | ide/tpImp: formato de impressão do DANFE; 6 (DANFE Simplificado Tipo 2) dispara cerca de 60 regras e é pré-requisito de tpEmis = 9 na NF-e 55 (NT 2026.002). |
| **Site_Autorizador** | *código (1), opcional* | ide/nSiteAutoriz: número do site do autorizador que recebeu a nota (0 autorizador com um só site; 1 a 9 o site). Posição da chave da NFCom e da NF-e ABI; vazio nos modelos sem a posição. |
| **Cnpj_Provedor_Paa** | *código (14), opcional* | infPAA/CNPJPAA: CNPJ do provedor de assinatura e autorização quando Processo_Emissao é paa. O ERP guarda o dado e não implementa a assinatura do PAA. |

*Revisão 6 --- campos alterados: ID_Origem; valores de enumeração novos: Origem_Tipo (+operacao_imobiliaria, aquisicao_imovel).*

*Revisão 17 --- campos novos: Situacao_Idoneidade, Motivo_Situacao_Idoneidade.*

*Revisão 35 --- campos novos: Situacao_Idoneidade_Federal, Origem_Dados_Entrada.*

*Revisão 41 --- campos alterados: ID_Participante_Emitente.*

Mov_Dfe_Transmissao

Cada tentativa de comunicação com uma autoridade (lote, consulta, evento). Mesmo padrão de Mov_Reinf_Lote: ambiente, recibo, retorno e XML de envio e de retorno guardados. A NFS-e Nacional é síncrona, sem lote nem recibo; o modo assíncrono e o recibo valem para o canal paulistano e a NF-e.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Transmissao** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Filial que transmitiu. |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal)* | Autoridade que recebeu a comunicação. |
| **Tipo_Servico** | *enumeração {autorizacao, consulta_recibo, consulta_protocolo, status_servico, evento, inutilizacao, distribuicao_dfe, consulta_dps}* | Operação chamada na autoridade. |
| **Ambiente** | *enumeração {producao, homologacao}* | Ambiente da chamada. |
| **Modo** | *enumeração {sincrono, assincrono}* | Síncrono devolve o resultado na própria resposta; assíncrono devolve recibo ou protocolo a consultar depois. |
| **Numero_Recibo** | *código (até 40), opcional* | Recibo (nRec) ou protocolo do lote assíncrono (GUID no canal paulistano); vazio no modo síncrono. |
| **Situacao** | *enumeração {montada, enviada, em_processamento, processada, rejeitada, erro_comunicacao, expirada}* | Estado da tentativa. |
| **Codigo_Retorno** | *código (até 10), opcional* | Código de retorno da autoridade (cStat), conforme Cad_Dfe_Codigo_Retorno. |
| **Descricao_Retorno** | *texto, opcional* | Descrição do retorno (xMotivo). |
| **Data_Hora_Envio** | *data/hora, opcional* | Momento do envio; vazio enquanto a tentativa está só montada. |
| **Data_Hora_Ultima_Consulta** | *data/hora, opcional* | Momento da última consulta de retorno do lote. |
| **Tentativa** | *número* | Contador de tentativas de envio desta comunicação. |
| **ID_Documento_Xml_Envio** | *referência (Cad_Documento, opcional)* | XML enviado. |
| **ID_Documento_Xml_Retorno** | *referência (Cad_Documento, opcional)* | XML de retorno da autoridade. |
| **ID_Certificado** | *referência (Cad_Certificado_Digital, opcional)* | Certificado usado na comunicação (TLS mútuo e assinatura); o remetente deve coincidir com o CNPJ do certificado. |
| **ID_Transmissao_Anterior** | *referência (Mov_Dfe_Transmissao, autorreferência, opcional)* | Tentativa anterior que esta reenvia ou consulta. |
| **Transacao_Atomica** | *booleano, opcional* | Opção transacao do cabeçalho do lote e do cancelamento: verdadeiro = nenhum RPS vira NFS-e se houver erro (padrão); falso = aceita parcial; vazio nas autoridades sem esse conceito. |
| **Periodo_Inicio** | *data, opcional* | Início do período de emissão dos RPS do lote ou da consulta (dtInicio); cada DataEmissao deve estar dentro (erro 207). |
| **Periodo_Fim** | *data, opcional* | Fim do período do lote ou da consulta (dtFim); no máximo 31 dias nas consultas (erro 1403). |

Mov_Dfe_Transmissao_Documento

Associação entre um lote de transmissão e os documentos que foram nele, com o retorno de cada um.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Transmissao_Documento** | *identificador* | --- |
| **ID_Transmissao** | *referência (Mov_Dfe_Transmissao)* | Lote ou tentativa de transmissão. |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal)* | Documento enviado no lote. |
| **Codigo_Retorno** | *código (até 10), opcional* | Código de retorno do documento dentro do lote; vazio enquanto não processado. |
| **Descricao_Retorno** | *texto, opcional* | Descrição do retorno do documento. |
| **Protocolo** | *código (até 20), opcional* | Protocolo de autorização do documento, quando autorizado. |
| **Autorizado_Com_Alerta** | *booleano, opcional* | Resultado 'autorizado com alerta' (cStat 120, NT 2026.002; inicialmente só NFC-e). |
| **Codigos_Alerta** | *texto, opcional* | Até 5 códigos de alerta do grupo PR13 do protocolo, separados por ponto e vírgula; promover a entidade filha se for preciso consultar por código (D-N23). |

Mov_Dfe_Evento

Um registro por evento do documento: cancelamento, carta de correção, manifestação do destinatário, ator interessado, substituição de NFS-e e os eventos do IBS/CBS. A lista de tipos é um domínio aberto.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Evento** | *identificador* | --- |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal)* | Documento a que o evento se refere. |
| **ID_Tipo_Evento** | *referência (Cad_Classe_Sistema, domínio = tipo_evento_dfe)* | Tipo do evento, com o código oficial (ex.: 110111 cancelamento). Revisão 29 (documentos 162 e 163): entram em tipo_evento_dfe o código 412140 (Tributação do Simples Nacional, evento do fisco: chega pela distribuição de DF-e, o ERP só registra), o 110001 (cancelamento de evento), se ainda não existirem, e desfazimento_alienacao_abi (desfazimento da alienação na NF-e ABI; código oficial a carregar com o leiaute, que não está no IT 2026.003). Os códigos de tpDesfaz entram como motivos em Cad_Dfe_Evento_Motivo. Revisão 47 (documento 227; D-N595: Q227-3): entram em `tipo_evento_dfe` os códigos 203202 (manifestação de informação do adquirente da NFS-e Via, com aceite) e 203204 (com rejeição); 101101 e 105102 valem também para a NFS-e Via (conferir na carga se já existem no domínio). |
| **Sequencia_Evento** | *número* | Sequência do evento do mesmo tipo no documento (nSeqEvento). |
| **Papel_Autor** | *enumeração {emitente, destinatario, tomador, intermediario, terceiro, fisco, rfb, sucessora, sistema, suframa, prestador, municipio_emissor, municipio_incidencia, apuracao_nacional, responsavel_tributario}* | Quem registra o evento. Novos valores (doc 34 §6 item 3): fisco, rfb, sucessora (empresa sucessora), sistema, suframa, prestador, município emissor, município de incidência, apuração nacional (MAN) e responsável tributário. 'prestador' coexiste com 'emitente' (na NFS-e o emitente é o prestador): decidir se unifica. |
| **ID_Participante_Autor** | *referência (Cad_Participante, opcional)* | Participante autor do evento, quando identificado. |
| **Data_Hora_Evento** | *data/hora* | Data e hora do evento (dhEvento). |
| **Justificativa** | *texto, opcional* | Justificativa (xJust), exigida em cancelamento e em manifestações negativas. Revisão 53 (documento 241; D-N621: Q241-3): também o `xHistorico` dos eventos Suframa 990900 e 990910 (histórico, de 1 a 1.024 caracteres). |
| **Texto_Correcao** | *texto, opcional* | Texto da carta de correção (xCorrecao). |
| **Protocolo_Evento** | *código (até 20), opcional* | Protocolo de registro do evento; vazio até registrar. |
| **Status** | *enumeração {pendente, enviado, registrado, rejeitado}* | Estado do evento. |
| **Codigo_Retorno** | *código (até 10), opcional* | Código de retorno da autoridade para o evento. |
| **ID_Transmissao** | *referência (Mov_Dfe_Transmissao, opcional)* | Transmissão que levou o evento. |
| **ID_Documento_Xml** | *referência (Cad_Documento, opcional)* | XML do evento registrado. |
| **Codigo_Motivo** | *código (até 2), opcional* | cMotivo do evento (cancelamento 1, 2 ou 9; rejeição 1 a 5 ou 9; substituição 01 a 05 ou 99; insucesso de entrega etc.); os motivos válidos ficam em Cad_Dfe_Evento_Motivo. Revisão 47 (documento 227; D-N595: Q227-3): NFS-e Via: cancelamento 2 (serviço não prestado); substituição 1 (erro na emissão); rejeição pelo adquirente 1 a 8 e 99 (duplicidade, não ocorrência da passagem, data da passagem, categoria do veículo, placa, valor do serviço, modo de pagamento, valor das deduções, outros). Revisão 53 (documento 241; D-N621: Q241-4): também o `justStatus` da resposta do Fisco ao cancelamento do pedido de prorrogação (1 a 5). Na resposta ao pedido em si o `justStatus` (1 a 8) fica por item, em `Mov_Dfe_Evento_Item.Codigo_Justificativa_Status`. |
| **Indicador_Aceite** | *booleano, opcional* | indQuitacao, indAceitacao ou indDeferimento: aceite, quitação ou deferimento informado no evento. Revisão 53 (documento 241; D-N621: Q241-4): também o `statCancPedido` da resposta do Fisco ao cancelamento do pedido de prorrogação: deferido = verdadeiro (leitura minha). |
| **Prazo_Cumprido** | *booleano, opcional* | Revisão 53 (documento 241; D-N621): Q241-4: `statPrazo` da resposta do Fisco ao pedido de prorrogação (eventos 411500 a 411503): verdadeiro quando o pedido foi feito dentro do prazo (valor 1 do esquema; 0 = fora do prazo; leitura minha). |
| **Numero_Processo_Administrativo** | *código (até 30), opcional* | nProcAdm: número do processo administrativo (análise fiscal, cancelamento por ofício). |
| **Cpf_Agente_Tributario** | *código (11), opcional* | CPFAgTrib: CPF do agente tributário que registrou o evento (eventos do município). |
| **ID_Evento_Referenciado** | *referência (Mov_Dfe_Evento, opcional)* | Evento a que este se refere: idEvManifRej, idBloqOfic, idPedidoCancelado, nProtEvento (cancelamento de evento). |
| **Protocolo_Evento_Referenciado** | *código (até 20), opcional* | nProtEvento: protocolo do evento cancelado ou referenciado. |
| **Chave_Documento_Referenciado** | *código (até 50), opcional* | chNFeRef ou chSubstituta: chave do documento substituto ou referenciado. |
| **Data_Hora_Fato** | *data/hora, opcional* | dhEntrega, dhTentativaEntrega ou dPrevEntrega: data e hora do fato que o evento comprova. Revisão 53 (documento 241; D-N621: Q241-3): também o `dVistoria` dos eventos Suframa 990900 e 990910 (data da vistoria). |
| **Numero_Pin_E** | *código (até 9), opcional* | Revisão 53 (documento 241; D-N621): Q241-3: `PINe` dos eventos Suframa 990900 e 990910 (vistoria e internalização): protocolo de internalização, de 1 a 9 dígitos. Tem o mesmo formato do PIN que o CT-e guarda em `Pin_Suframa`; fica separado porque o PIN-e é do evento (leitura minha). |
| **Local_Fato** | *texto, opcional* | Revisão 53 (documento 241; D-N621): Q241-3: `locVistoria` dos eventos 990900 e 990910: local da vistoria (5 a 60 caracteres). |
| **Posto_Fato** | *texto, opcional* | Revisão 53 (documento 241; D-N621): Q241-3: `postoVistoria` dos eventos 990900 e 990910: posto de vistoria (5 a 60 caracteres). |
| **Latitude** | *número, opcional* | latGPS: latitude do local da entrega ou da tentativa. |
| **Longitude** | *número, opcional* | longGPS: longitude do local da entrega ou da tentativa. |
| **Hash_Comprovante** | *texto, opcional* | hashComprovante ou hashTentativaEntrega: hash do comprovante de entrega ou da tentativa. |
| **Data_Hora_Hash** | *data/hora, opcional* | Revisão 53 (documento 241; D-N621): Q241-5 (a): `dhHashComprovante` (evento 110130) ou `dhHashTentativaEntrega` (110192): data e hora em que o hash do comprovante ou da tentativa foi gerado. |
| **Numero_Tentativa** | *número, opcional* | nTentativa: número da tentativa de entrega (insucesso, evento 110192). |
| **Ambiente_Geracao** | *enumeração {sistema_municipio, sefin_nacional, adn}, opcional* | ambGer da NFS-e v1.01: ambiente que gerou o evento; o evento deve ir ao ambiente que gerou a nota (E0831). |
| **Identificador_Evento_Dfe** | *código (até 62), opcional* | Id do evento da NFS-e (EVT + chave + tipo + sequência). Não se chama Identificador_Evento porque o nome já existe em Mov_Reinf_Evento. |
| **Identificador_Pedido_Registro** | *código (59), opcional* | Id do pedido de registro de evento da NFS-e (PRE + chave + código). |
| **Documento_Autor** | *código (até 14), opcional* | CPF ou CNPJ do autor do evento; o autor pode ser um município. |
| **Nome_Autor_Informado** | *texto, opcional* | Revisão 47 (documento 227; D-N595): Q227-3: xRazaoSocial dos eventos 203202 e 203204 da NFS-e Via (manifestação do adquirente): nome ou razão social de quem manifestou, de 2 a 60 caracteres e sem os caracteres < > & " '. O tipo de identificação do leiaute (tpNi, 1 CPF e 2 CNPJ) se deduz do tamanho de `Documento_Autor` (11 ou 14). |
| **ID_Tipo_Evento_Bloqueado** | *referência (Cad_Classe_Sistema, domínio = tipo_evento_dfe), opcional* | codEvento do bloqueio por ofício (305102): único tipo de evento bloqueado; só dos cinco eventos de cancelamento. |
| **Numero_Ocorrencia** | *número, opcional* | Ocorrência do evento conclusivo de manifestação (cada um pode ocorrer duas vezes). |
| **Documento_Recebedor** | *código (até 14), opcional* | Comprovante de entrega (110130): documento de quem recebeu. |
| **Nome_Recebedor** | *texto, opcional* | Comprovante de entrega (110130): nome de quem recebeu. |
| **Indicador_Autoriza_Subcontratados** | *booleano, opcional* | Ator interessado (110150): autoriza subcontratados do transportador a acessar o documento. |
| **Texto_Declaracao** | *texto, opcional* | xDecPag do evento 211110: declaração de pagamento ao TAC ou MEI, em um de dois literais (com e sem acento) conforme o indicador do código de crédito presumido. |
| **ID_Dfe_Evento_Cancelado** | *referência (Mov_Dfe_Evento, opcional)* | Autorreferência dos eventos de cancelamento de evento (110181, 110191, 110301 e 610111): aponta para o evento cancelado, e não para o documento. |

*Revisão 29 --- campos alterados: ID_Tipo_Evento.*

*Revisão 47 --- campos novos: Nome_Autor_Informado; campos alterados: ID_Tipo_Evento, Codigo_Motivo.*

*Revisão 53 --- campos novos: Numero_Pin_E, Local_Fato, Posto_Fato, Data_Hora_Hash, Prazo_Cumprido; campos alterados: Data_Hora_Fato, Justificativa, Indicador_Aceite, Codigo_Motivo.*

**Revisão 53 (documento 241; D-N621): campos dos eventos Suframa, da prorrogação e do hash.** (Q241-3) os eventos 990900 e 990910 passam a ter `Numero_Pin_E`, `Local_Fato` e `Posto_Fato`; a data da vistoria vai em `Data_Hora_Fato` e o histórico em `Justificativa`. (Q241-4) `Prazo_Cumprido` guarda o `statPrazo` da resposta do Fisco aos eventos 411500 a 411503; `Indicador_Aceite` e `Codigo_Motivo` guardam o `statCancPedido` e o `justStatus` da resposta ao cancelamento do pedido. (Q241-5) `Data_Hora_Hash` guarda a data e hora do hash dos eventos 110130 e 110192. Todos opcionais, sem regra de cálculo.

Mov_Dfe_Inutilizacao

Inutilização de faixa de numeração (NF-e e NFC-e), com a justificativa e o protocolo.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Inutilizacao** | *identificador* | --- |
| **ID_Serie** | *referência (Cad_Serie_Documento_Fiscal)* | Série cuja faixa foi inutilizada. |
| **Numero_Inicial** | *código (até 15)* | Primeiro número da faixa inutilizada. |
| **Numero_Final** | *código (até 15)* | Último número da faixa inutilizada. |
| **Justificativa** | *texto* | Justificativa da inutilização (xJust). |
| **Protocolo** | *código (até 20), opcional* | Protocolo de registro da inutilização; vazio até registrar. |
| **Status** | *enumeração {pendente, enviado, registrado, rejeitado}* | Estado da inutilização. |
| **Data_Hora_Registro** | *data/hora, opcional* | Momento do registro pela autoridade. |
| **ID_Transmissao** | *referência (Mov_Dfe_Transmissao, opcional)* | Transmissão que levou o pedido. |

Mov_Dfe_Contingencia

Período em que uma filial emitiu em contingência, com o motivo. Quando acaba, os documentos emitidos nele precisam ser regularizados.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Contingencia** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Filial em contingência. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo emitido em contingência. |
| **Tipo_Emissao** | *enumeração {contingencia_svc, contingencia_offline, epec, fs, fs_da, svc_an, svc_rs, offline}* | Forma de contingência em vigor (tpEmis 2, 4, 5, 6, 7 e 9). Não se aplica à NFS-e Nacional (a Sefin Nacional não serve de contingência: indisponibilidade é fila e reenvio). |
| **Motivo** | *enumeração {indisponibilidade_autoridade, falha_comunicacao, outro}* | Por que a filial entrou em contingência. |
| **Data_Hora_Inicio** | *data/hora* | Início da contingência. |
| **Data_Hora_Fim** | *data/hora, opcional* | Fim da contingência; vazio enquanto ela dura. |
| **Justificativa** | *texto* | Justificativa da entrada em contingência (xJust). |

Mov_Dfe_Distribuicao

Consulta de documentos recebidos por NSU (NF-e e CT-e destinados à empresa), com o controle do último NSU e da próxima consulta permitida.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Distribuicao** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Filial interessada nos documentos. |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal)* | Autoridade consultada (Ambiente Nacional, ADN). |
| **Ambiente** | *enumeração {producao, homologacao}* | Ambiente da consulta: homologação e produção têm NSU independentes (ADN e Ambiente Nacional). |
| **Ultimo_Nsu** | *código (até 15), opcional* | Último NSU recebido (ultNSU); a próxima consulta parte dele. Revisão 47 (documento 227; D-N595: Q227-2): com a consulta por procuração o NSU é o da inscrição consultada (`Documento_Consulta`): a próxima consulta parte do último NSU da mesma inscrição, da mesma filial, autoridade e ambiente. |
| **Maior_Nsu** | *código (até 15), opcional* | Maior NSU disponível na autoridade (maxNSU). |
| **Data_Hora_Consulta** | *data/hora* | Momento da consulta. |
| **Codigo_Retorno** | *código (até 10), opcional* | Código de retorno da consulta (cStat). |
| **Situacao** | *enumeração {processada, sem_documentos, rejeitada, erro_comunicacao}* | Resultado da consulta. |
| **Proxima_Consulta_Permitida** | *data/hora, opcional* | Não consultar antes deste momento (ex.: uma hora após ultNSU igual a maxNSU). |
| **Modo_Consulta** | *enumeração {por_nsu, por_periodo_pagina, por_nsu_unico, por_chave}* | Forma da consulta: por último NSU (SEFAZ e Ambiente Nacional) ou por período e página (sistema paulistano). Revisão 53 (documento 241; D-N621: Q241-5): `por_nsu_unico` é o `consNSU/NSU` do `distDFeInt` v1.01 (um NSU específico) e `por_chave` o `consChNFe/chNFe` (uma chave de acesso, guardada em `Chave_Consultada`); `por_nsu` segue sendo o `distNSU/ultNSU`. O `cUFAutor` sai da UF da filial, sem campo. |
| **Periodo_Inicio** | *data, opcional* | Início do período consultado (dtInicio), só no modo por_periodo_pagina. |
| **Periodo_Fim** | *data, opcional* | Fim do período consultado (dtFim), no máximo 31 dias. |
| **Numero_Pagina** | *número, opcional* | Página consultada (NumeroPagina, de 1 a N, 50 notas por página). |
| **Chave_Consultada** | *código (44), opcional* | Revisão 53 (documento 241; D-N621): Q241-5 (b): chave de acesso do `consChNFe/chNFe`, só quando Modo_Consulta = por_chave. |
| **Documento_Consulta** | *código (até 14), opcional* | Revisão 47 (documento 227; D-N595): Q227-2: cnpjConsulta ou cpfConsulta do `GET /DFe/{NSU}` do ADN v1.1 (manual de 03/11/2026): CNPJ (14 posições) ou CPF (11) da inscrição consultada. Vazio = o próprio titular do certificado. Os dois não vão juntos (erro E2244). Com este campo o NSU de duas inscrições não se mistura: `Ultimo_Nsu` e `Maior_Nsu` valem por inscrição consultada. |
| **Tipo_Consulta** | *enumeração {inscricao_certificado, cnpj_base, procuracao}, opcional* | Revisão 47 (documento 227; D-N595): Q227-2: `TipoConsulta` devolvido pelo ADN, que diz como a consulta foi autorizada: inscricao_certificado (documentos do próprio titular do certificado), cnpj_base (CNPJ consultado com os 8 primeiros dígitos iguais aos do certificado, sem procuração) ou procuracao (outra inscrição, mediante procuração). Nas respostas de rejeição o ADN devolve inscricao_certificado como padrão. Vazio nas consultas que não são ao ADN. |
| **ID_Procuracao** | *referência (Cad_Procuracao), opcional* | Revisão 47 (documento 227; D-N595): Q227-2: só quando `Tipo_Consulta` = procuracao: a procuração pela qual a inscrição consultada outorga ao titular do certificado o acesso, cadastrada pelo outorgante no Portal de Serviços da Receita Federal (sem ela o ADN responde E2245). É o mesmo cadastro que o Integra Contador usa. |

*Revisão 47 --- campos novos: Documento_Consulta, Tipo_Consulta, ID_Procuracao; campos alterados: Ultimo_Nsu.*

*Revisão 53 --- campos novos: Chave_Consultada; valores de enumeração novos: Modo_Consulta (+por_nsu_unico, por_chave).*

Mov_Dfe_Tarefa

Fila de trabalho do framework: transmitir, consultar retorno, enviar evento, consultar distribuição, consultar status. Dá reenvio com espera crescente e impede enviar duas vezes o mesmo documento (chave de idempotência).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Tarefa** | *identificador* | --- |
| **Tipo_Tarefa** | *enumeração {transmitir, consultar_retorno, enviar_evento, consultar_distribuicao, consultar_status}* | O que a tarefa faz. |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal, opcional)* | Documento da tarefa; vazio nas tarefas de distribuição e de status. |
| **Chave_Idempotencia** | *código (até 100)* | Chave única que impede criar ou executar duas vezes a mesma tarefa para o mesmo documento. |
| **Prioridade** | *número* | Prioridade de execução (menor número, mais urgente). |
| **Tentativas** | *número* | Quantas vezes a tarefa já foi executada. |
| **Proxima_Execucao** | *data/hora* | Quando a tarefa pode ser executada de novo, com espera crescente entre tentativas. |
| **Status** | *enumeração {pendente, executando, concluida, falha, cancelada, represada}* | Estado da tarefa. 'represada': na SVC não há inutilização nem carta de correção, e as ações sobre notas de outra origem ficam represadas até a SEFAZ de origem voltar. |
| **Ultimo_Erro** | *texto, opcional* | Mensagem do último erro de execução. |

Mov_Dfe_Status_Servico

Histórico de disponibilidade de cada autoridade. Alimenta a decisão de entrar em contingência e o painel de monitoramento.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Status_Servico** | *identificador* | --- |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal)* | Autoridade consultada. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal)* | Modelo cujo serviço foi consultado. |
| **Ambiente** | *enumeração {producao, homologacao}* | Ambiente consultado. |
| **Data_Hora_Consulta** | *data/hora* | Momento da consulta de status. |
| **Situacao** | *enumeração {operacao, instavel, paralisado}* | Disponibilidade do serviço na consulta. |
| **Codigo_Retorno** | *código (até 10), opcional* | Código de retorno do status (cStat 107 em operação, 108 e 109 paralisado). |
| **Tempo_Resposta_Ms** | *número, opcional* | Tempo de resposta da autoridade, em milissegundos. |

19.2. Conteúdo da NF-e e da NFS-e e API da NFS-e Nacional (documento 34)

Mov_Dfe_Evento_Item

Itens listados por evento (até 990 por evento): perecimento, imobilização, crédito presumido, crédito de combustível, importação em ZFM, fornecimento não realizado, prorrogação de ICMS, averbação de exportação e outros. Os eventos da NFS-e não listam itens. Os campos da carta de correção, da entrega e do crédito presumido vêm de alterações do doc 42.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Evento_Item** | *identificador* | --- |
| **ID_Dfe_Evento** | *referência (Mov_Dfe_Evento)* | Evento a que o item pertence. |
| **Numero_Item** | *número* | nItem: número do item do documento fiscal a que o evento se refere. |
| **ID_Item_Origem** | *referência genérica, opcional* | Item da nota no ERP (Mov_Nota_Fiscal_Saida_Item ou Mov_Nota_Fiscal_Entrada_Item), quando o documento está no ERP. |
| **Quantidade_Item** | *número, opcional* | qItem, qtdeItem ou quantidade do item no evento. |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida, opcional)* | Unidade da quantidade informada no evento (unidade do gPerecimento, gImobilizacao, gConsumo e equivalentes). |
| **Valor_Ibs** | *número, opcional* | vIBS do item no evento (perecimento, importação em ZFM, fornecimento não realizado, imobilização, consumo de combustível). |
| **Valor_Cbs** | *número, opcional* | vCBS do item no evento. |
| **Valor_Credito_Ibs** | *número, opcional* | gCredito/vCredIBS: crédito de IBS apropriado ou estornado pelo item (eventos 211150 e de perecimento). |
| **Valor_Credito_Cbs** | *número, opcional* | gCredito/vCredCBS: crédito de CBS apropriado ou estornado pelo item. |
| **Numero_Due** | *código (até 14), opcional* | itensAverbados/nDue (evento 790700): número da DU-E averbada. |
| **Numero_Item_Due** | *número, opcional* | itensAverbados/nItemDue: número do item da DU-E. |
| **Data_Hora_Embarque** | *data/hora, opcional* | itensAverbados/dhEmbarque: data e hora do embarque. |
| **Data_Hora_Averbacao** | *data/hora, opcional* | itensAverbados/dhAverbacao: data e hora da averbação. |
| **Motivo_Alteracao** | *código (até 2), opcional* | itensAverbados/motAlteracao: motivo da alteração da averbação. |
| **Enquadramento** | *código (até 5), opcional* | itensAverbados/enquad: enquadramento da operação de exportação. |
| **Situacao_Pedido_Item** | *código (até 2), opcional* | itemPedido/statPedido (eventos 411500 a 411503): resposta do Fisco ao item do pedido de prorrogação do ICMS. |
| **Codigo_Justificativa_Status** | *código (até 1), opcional* | Revisão 53 (documento 241; D-N621): Q241-4: `itemPedido/justStatus` (1 a 8): código da justificativa do Fisco ao item do pedido de prorrogação; os motivos válidos ficam em `Cad_Dfe_Evento_Motivo`. |
| **Justificativa_Status** | *texto, opcional* | `itemPedido/justStaOutra` (até 1.000 caracteres): texto livre da justificativa do Fisco ao item do pedido de prorrogação, quando o código da justificativa é "outra". **Revisão 53 (documento 241; D-N621: Q241-4):** o campo passa a guardar só o texto livre; o código (`justStatus`) vai em `Codigo_Justificativa_Status`. |
| **Grupo_Alterado** | *texto, opcional* | infCorrecao/grupoAlterado (evento 110110): grupo do leiaute alterado pela carta de correção. |
| **Campo_Alterado** | *texto, opcional* | infCorrecao/campoAlterado: campo alterado pela carta de correção. |
| **Valor_Alterado** | *texto, opcional* | infCorrecao/valorAlterado: novo valor do campo. |
| **Numero_Item_Alterado** | *número, opcional* | infCorrecao/nroItemAlterado: número do item alterado, quando houver. |
| **Chave_Documento** | *código (44), opcional* | infEntrega/chNFe (eventos 110180 e 110190): chave da NF-e entregue. |
| **ID_Credito_Presumido_Ibs_Cbs** | *referência (Cad_Credito_Presumido_Ibs_Cbs, opcional)* | cCredPres do evento 211110: código do crédito presumido apropriado. |
| **Base_Credito_Presumido** | *número, opcional* | vBCCredPres: valor da base de cálculo da operação do crédito presumido. |
| **Percentual_Credito_Presumido_Ibs** | *número, opcional* | gIBSCredPres/pCredPres: percentual do crédito presumido de IBS. |
| **Valor_Credito_Presumido_Ibs** | *número, opcional* | gIBSCredPres/vCredPres: valor do crédito presumido de IBS (base vezes percentual, tolerância R$ 0,01). |
| **Percentual_Credito_Presumido_Cbs** | *número, opcional* | gCBSCredPres/pCredPres: percentual do crédito presumido de CBS. |
| **Valor_Credito_Presumido_Cbs** | *número, opcional* | gCBSCredPres/vCredPres: valor do crédito presumido de CBS (base vezes percentual, tolerância R$ 0,01). |

*Revisão 53 --- campos novos: Codigo_Justificativa_Status; campos alterados: Justificativa_Status.*

Mov_Dfe_Vinculo_Pagamento

Vinculação do documento fiscal à transação de pagamento para o split payment (NT 2026.006: grupo pag/gPgtoVinc da NF-e, NFCom, CT-e e NFS-e, e evento 110300): número do pagamento, identificador da transação, meio de pagamento, recebedor e PSP. Não substitui o detPag nem o intermediador.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Vinculo_Pagamento** | *identificador* | --- |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal)* | Documento fiscal ao qual o pagamento se vincula. |
| **ID_Dfe_Evento** | *referência (Mov_Dfe_Evento, opcional)* | Evento 110300 (ou 110301) que enviou o vínculo, quando não foi enviado na própria nota. |
| **Numero_Pagamento** | *número, opcional* | gPgtoVinc/nPag: número do pagamento previsto (1 a 990 no `nPag` do esquema; o grupo repete de 1 a 99 vezes). Revisão 53 (documento 241; D-N621: Q241-8 (a)): o `nPag` aceita até 990 no esquema; cada nota ou evento traz de 1 a 99 repetições do grupo. |
| **Identificador_Transacao** | *código (até 35)* | gPgtoVinc/idTransacao: identificador único da transação de pagamento (2 a 35 caracteres). |
| **ID_Meio_Pagamento** | *referência (Cad_Classe_Sistema, domínio = meio_pagamento_vinculo_dfe)* | gPgtoVinc/tpMeioPgto: meio de pagamento da Tabela Nacional de Meios de Pagamento (IT 2026.001, ainda não recebida: domínio aberto). Revisão 29 (documento 162, Q162-1): o domínio passa a ser o próprio do vínculo, meio_pagamento_vinculo_dfe, com os 6 códigos que o IT 2026.001 v1.01 aceita (15 Boleto, 17 Pix QRCode, 18 TED, 20 PIX chave ou QRCode estático, 23 Pix automático, 24 TEF/booktransfer); 23 e 24 entram provisórios até a tabela nacional trazê-los. O ERP avisa, sem bloquear, quando o meio estiver fora da lista (a autoridade rejeita com a 1003). Código novo só com versão nova do IT. A tabela tPag completa segue em Mov_Nota_Fiscal_Saida_Pagamento. |
| **Cnpj_Recebedor** | *código (14), opcional* | gPgtoVinc/CNPJReceb: CNPJ do recebedor, que pode diferir do fornecedor (aceita CNPJ alfanumérico). Revisão 53 (documento 241; D-N621: Q241-8 (b)): obrigatório no esquema da nota e do evento 110300; **opcional na tabela**, que guarda o que chega, e obrigatório na regra do Motor na emissão. |
| **Cnpj_Base_Psp** | *código (8), opcional* | gPgtoVinc/CNPJBasePSP: CNPJ base do prestador de serviço de pagamento. Revisão 53 (documento 241; D-N621: Q241-8 (b)): obrigatório no esquema da nota e do evento 110300; **opcional na tabela**, que guarda o que chega, e obrigatório na regra do Motor na emissão. |

*Revisão 29 --- campos alterados: ID_Meio_Pagamento.*

*Revisão 53 --- campos alterados: Numero_Pagamento, Numero_Pagamento, Cnpj_Recebedor, Cnpj_Base_Psp.*

Cad_Dfe_Evento_Tipo

Catálogo dos tipos de evento por modelo de documento com as regras que o ERP pré-valida antes de enviar: categoria, autor permitido, quem recebe, assinatura, evento único, efeito sobre o documento e se o prazo é do município. Se a pré-validação divergir da autoridade, vale a autoridade.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Evento_Tipo** | *identificador* | --- |
| **ID_Dfe_Evento_Tipo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Dfe_Evento_Tipo_Versao). ID_Dfe_Evento_Tipo é a identidade; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal) --- identidade* | Modelo de documento em que o tipo de evento existe. |
| **ID_Tipo_Evento** | *referência (Cad_Classe_Sistema, domínio = tipo_evento_dfe) --- identidade* | Tipo do evento (código oficial, ex.: 101101, 110111). |
| **Descricao** | *texto* | Descrição oficial do evento. |
| **Categoria** | *enumeração {cancelamento, substituicao, correcao, manifestacao, analise_fiscal, oficio, bloqueio, entrega, ator_interessado, contingencia, pagamento, credito_ibs_cbs, apuracao_nacional, outro}* | Categoria do evento, que decide as regras de combinação. |
| **Autor_Permitido** | *enumeração {emitente, destinatario, tomador, intermediario, terceiro, fisco, rfb, sucessora, sistema, suframa, prestador, municipio_emissor, municipio_incidencia, apuracao_nacional, responsavel_tributario}* | Quem pode registrar o evento (mesmo domínio de Mov_Dfe_Evento.Papel_Autor). |
| **Ambiente_Receptor** | *enumeração {sefaz_uf, ambiente_nacional, sefin_nacional, adn, prefeitura, svrs}* | Ambiente que recebe o evento (na NFS-e, o evento vai ao ambiente que gerou a nota: E0831). Revisão 50 (documento 234; D-N604: Q231-2 (a)): o evento de autoria do emitente de uma NF-e sem emit/IE (`Mov_Nota_Fiscal_Saida.Indicador_Emitente_Exclusivo_Ibs_Cbs` verdadeiro) vai à SVRS, qualquer que seja o valor deste campo (1P10-40, rejeição 188; não vale para as séries 890 a 919 da nota avulsa). |
| **Exige_Assinatura** | *booleano* | O pedido de registro exige assinatura XML. |
| **Evento_Unico** | *booleano* | Um evento por documento (exceto bloqueio e desbloqueio, que admitem vários). |
| **Maximo_Ocorrencias** | *número, opcional* | Revisão 49 (documento 232; D-N603): Q232-4: quantas vezes o evento pode ser registrado no mesmo documento. Vazio vale 1. Na manifestação do destinatário o evento conclusivo (confirmação 210200, desconhecimento 210220 e operação não realizada 210240) admite 2 ocorrências e vale a última (`nSeqEvento` de 1 a 2; rejeição 594; NT 2020.001 v1.60, Ajuste SINIEF 14/26). Não vale quando `Evento_Unico` é verdadeiro. |
| **Efeito** | *enumeração {nenhum, cancela, bloqueia, desbloqueia}* | Efeito sobre o documento ou sobre outros eventos. |
| **Aplica_Prazo_Municipal** | *booleano* | O prazo do evento é parâmetro do município (cancelamento e substituição da NFS-e), e não do evento. |
| **Somente_Recepcao** | *booleano* | O evento só chega ao ERP (ECONF, averbação, resposta do Fisco, Suframa, ofício da NFS-e) e não é emitido por ele (D-N16). |
| **Condicao_Uso** | *texto, opcional* | Texto fixo de condição de uso do evento (ex.: carta de correção). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 49 --- campos novos: Maximo_Ocorrencias.*

*Revisão 50 --- campos alterados: Ambiente_Receptor.*

Cad_Dfe_Evento_Motivo

Motivos válidos de cada tipo de evento (cMotivo): código, descrição e se exige texto livre quando o código é 'outros'.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Evento_Motivo** | *identificador* | --- |
| **ID_Dfe_Evento_Motivo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Dfe_Evento_Motivo_Versao). ID_Dfe_Evento_Motivo é a identidade; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Dfe_Evento_Tipo** | *referência (Cad_Dfe_Evento_Tipo) --- identidade* | Tipo de evento a que o motivo pertence. |
| **Codigo_Motivo** | *código (até 2) --- identidade* | Código do motivo (cMotivo). |
| **Descricao** | *texto* | Descrição oficial do motivo. |
| **Exige_Descricao** | *booleano* | Exige a descrição livre (xMotivo) quando o código é 9 ou 99 (outros). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Dfe_Evento_Combinacao

Regras de combinação entre eventos (aba RN EVENTOSxEVENTOS do Anexo II da NFS-e): dado o evento já existente e o evento pedido, se é permitido, rejeitado ou rejeitado quando do mesmo autor, e qual código de retorno a autoridade devolve.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Evento_Combinacao** | *identificador* | --- |
| **ID_Dfe_Evento_Combinacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Dfe_Evento_Combinacao_Versao). ID_Dfe_Evento_Combinacao é a identidade; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Dfe_Evento_Tipo_Existente** | *referência (Cad_Dfe_Evento_Tipo) --- identidade* | Tipo do evento já registrado no documento. |
| **ID_Dfe_Evento_Tipo_Pedido** | *referência (Cad_Dfe_Evento_Tipo) --- identidade* | Tipo do evento que se quer registrar. |
| **Resultado** | *enumeração {permitido, rejeitado, rejeitado_se_mesmo_autor, rejeitado_se_nao_cancelado}* | Resultado da combinação (manifestação é uma por autor). Revisão 48 (documento 230 e 231; D-N599: Q230-3): `rejeitado_se_nao_cancelado` rejeita o pedido enquanto existir ao menos um evento do tipo existente sem o evento de cancelamento dele (exceção da regra 4P15-34 da NF-e: cancelar a nota com eventos financeiros se cada um tiver o seu cancelamento); a ligação já existe em `Mov_Dfe_Evento.ID_Evento_Referenciado` e "evento cancelado" é estado derivado, não se grava. |
| **ID_Dfe_Codigo_Retorno** | *referência (Cad_Dfe_Codigo_Retorno, opcional)* | Código de retorno devolvido pela autoridade quando a combinação é rejeitada. |
| **Descricao_Condicao** | *texto, opcional* | Condição que dá o resultado (ex.: com solicitação de análise fiscal pendente). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 48 --- valores de enumeração novos: Resultado (+rejeitado_se_nao_cancelado).*

Mov_Dfe_Distribuicao_Nsu

Controle da sequência de NSU recuperada na distribuição: o ADN avisa quando há NSU gerado sem documento, e a sequência recuperada não pode ter lacunas. Uma linha por NSU.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Distribuicao_Nsu** | *identificador* | --- |
| **ID_Dfe_Distribuicao** | *referência (Mov_Dfe_Distribuicao)* | Consulta de distribuição em que o NSU foi recebido. |
| **Nsu** | *código (até 15)* | Número sequencial único. |
| **Situacao** | *enumeração {com_documento, sem_documento, pendente}* | NSU com documento, NSU gerado sem documento (aviso do ADN) ou ainda a recuperar. |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal, opcional)* | Documento recebido nesse NSU. |
| **Data_Hora_Recuperacao** | *data/hora, opcional* | Quando o NSU foi recuperado. |

19.3. NFS-e de São Paulo, NFTS e Plataforma da CBS (documentos 35 e 36)

Cad_Servico_Municipal

Mestre do código de serviço de cada município com as regras que dependem do código (alíquota, retenção, tributação fora do município, intermediário, obra, encapsulamento, imunidade objetiva, evento e regime de recolhimento). O dicionário só guardava o código como texto em Cad_Produto_Servico_Codigo_Municipal; sem o mestre, o RPS e a NFTS não conseguem validar as regras dos erros 209, 222, 306, 310, 327, 335, 361, 367, 383, 389, 508, 516, 1234, 1236 e 1259 da Prefeitura de São Paulo. A lista municipal com alíquotas não vem dos manuais: é carga por município, com vigência.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Servico_Municipal** | *identificador* | --- |
| **ID_Servico_Municipal_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Servico_Municipal_Versao). ID_Servico_Municipal é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Municipio** | *referência (Cad_Municipio) --- identidade* | Município que publica o código de serviço; a lista de São Paulo é a primeira carga. |
| **Codigo** | *código (até 20) --- identidade* | Código de serviço do município (4 ou 5 dígitos em São Paulo; é o CodigoServico do RPS e da NFTS), o mesmo valor que Cad_Produto_Servico_Codigo_Municipal.Codigo_Servico_Municipal guarda como texto. |
| **Descricao** | *texto* | Descrição do código de serviço conforme a legislação do município. |
| **ID_Servico_Tributacao** | *referência (Cad_Servico_Tributacao_Nacional, opcional)* | Código da lista nacional (LC 116/2003) correspondente, para a NFS-e Nacional e para a conversão entre os dois canais. Revisão 10 (documento 69, D-N185): opcional na estrutura por causa da carga inicial do município, mas todo código municipal ativo deve ter equivalente nacional; sem equivalente é inconsistência de cadastro, acusada na carga, e bloqueia a emissão pelo canal nacional. Vários códigos municipais podem apontar para o mesmo código nacional (o campo fica do lado municipal). |
| **Aliquota_Iss_Minima** | *número, opcional* | Alíquota mínima aceita para o código (a Prefeitura rejeita alíquota fora da faixa, erro 225); parâmetro do município. Revisão 11 (documento 72, D-N201): Limite que a Prefeitura aceita, e não a alíquota aplicada: a alíquota aplicada vem de Cad_Aliquota (município e ID_Servico_Municipal) e é conferida na emissão contra esta faixa (D-N201). |
| **Aliquota_Iss_Maxima** | *número, opcional* | Alíquota máxima aceita para o código; parâmetro do município. Revisão 11 (documento 72, D-N201): Idem: limite conferido contra a alíquota achada pela busca em Cad_Aliquota (D-N201). |
| **Retencao** | *enumeração {nao, sim, so_fora_sp}* | Se o código admite ISS retido pelo tomador: não, sim, ou só quando o serviço é tributado fora de São Paulo (tabela de retenção do anexo do manual PJ, pp. 232 a 233). |
| **Permite_Tributacao_Fora** | *booleano* | Verdadeiro quando o código admite tributação fora do município; a nota exige então o município de incidência e a alíquota digitada. |
| **Permite_Intermediario** | *booleano* | Falso quando o código não admite retenção pelo intermediário (erro 327 da NFTS e erros 508 a 519 do RPS). |
| **Natureza_Pessoa** | *enumeração {fisica, juridica}, opcional* | Restringe o código a prestador pessoa física ou jurídica (por exemplo, os códigos 3877 e 3878 do cartório); vazio quando não há restrição. |
| **Caracteriza_Sup** | *booleano* | Verdadeiro quando o código caracteriza sociedade uniprofissional (ISS fixo trimestral, sem retenção e sem crédito). |
| **Exige_Cno** | *booleano* | Verdadeiro quando a nota exige a obra (CNO ou matrícula de obra): códigos 01015, 01023, 01031, 01058, 01090 e 01112 em São Paulo. |
| **Permite_Encapsulamento** | *booleano* | Verdadeiro quando o código admite o número de encapsulamento de deduções de obra (subempreitadas e materiais). |
| **Permite_Cei** | *booleano* | Verdadeiro quando o código admite informar o CEI legado da obra. |
| **Permite_Imunidade_Objetiva** | *booleano* | Verdadeiro quando o código admite a natureza de imunidade objetiva na nota. |
| **Aceita_Atividade_Evento** | *booleano* | Verdadeiro quando o código admite o grupo de atividade de evento (item 12 da LC 116/2003, tag atvEvento). |
| **Regime_Recolhimento** | *enumeração {guia_nfse, sdpe, dif, plano_saude}* | Como o ISS do código é recolhido: guia emitida pelo sistema da NFS-e, declaração de diversões públicas (SDPE), DIF ou plano de saúde. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 10 --- campos alterados: ID_Servico_Tributacao.*

*Revisão 11 --- campos que saem: Aliquota_Iss; campos alterados: Aliquota_Iss_Minima, Aliquota_Iss_Maxima.*

A alíquota de cada código do município passou para Cad_Aliquota (município e ID_Servico_Municipal), que é o dono único das alíquotas; esta entidade guarda o código e as regras do serviço, e a faixa mínima e máxima aceita pela Prefeitura (revisão 11, documento 72, D-N201).

Cad_Autoridade_Fiscal_Credencial

Credencial de acesso de uma empresa a uma API de autoridade fiscal que usa OAuth2 com credenciais do cliente (Plataforma da CBS: Client Id e Client Secret, token Bearer de 1 hora). Guarda o Client Id e a referência do segredo no cofre, nunca o segredo, e a URL de retorno do webhook das consultas assíncronas.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Autoridade_Fiscal_Credencial** | *identificador* | --- |
| **ID_Autoridade_Fiscal_Credencial_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Autoridade_Fiscal_Credencial_Versao). ID_Autoridade_Fiscal_Credencial é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | Empresa dona do acesso; o CNPJ base de 8 dígitos vai no caminho das chamadas. |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal) --- identidade* | Autoridade cuja API a credencial acessa (plataforma da CBS, por exemplo). |
| **Ambiente** | *enumeração {producao, homologacao, treinamento} --- identidade* | Ambiente da credencial; o ambiente restrito (apuracao-cbs-prr) é homologacao. Revisão 26 (documento 144, Q143-3): treinamento é o ambiente de treinamento do Portal Único. |
| **Tipo_Autenticacao** | *enumeração {chave_acesso, certificado}, opcional* | Revisão 26 (documento 144, Q143-3 e API de Autenticação): como a credencial autentica: por chave de acesso ou por certificado digital (Portal Único). Vazio quando a autoridade usa Client Id e segredo (a plataforma da CBS). |
| **Perfil_Portal** | *código (20), opcional* | Revisão 26 (documento 144, Q143-3): o perfil informado no cabeçalho das chamadas do Portal, por exemplo o de importador e exportador. |
| **ID_Certificado** | *referência (Cad_Certificado_Digital), opcional* | Revisão 26 (documento 144, Q143-3): o certificado digital da autenticação, quando Tipo_Autenticacao = certificado (uso portal_unico em Cad_Certificado_Digital). |
| **Data_Expiracao_Chave** | *data, opcional* | Revisão 26 (documento 144, Q143-3): a validade da chave de acesso, para avisar antes de vencer. |
| **Client_Id** | *código (até 100), opcional* | Identificador do cliente (Client Id) emitido pela autoridade. Revisão 26 (documento 144, Q143-3): opcional, porque a autenticação do Portal Único é por chave de acesso ou por certificado (Tipo_Autenticacao) e não tem Client Id. Leitura minha: obrigatório quando Tipo_Autenticacao está vazio (a plataforma da CBS). |
| **ID_Segredo_Client** | *referência (Cad_Cofre_Segredo)* | Revisão 70 (documento 284, Q284-2; D-N771): o Client Secret guardado **cifrado** no cofre (tipo `client_secret`); o segredo nunca volta em consulta. **Substitui** `Referencia_Cofre_Segredo` (texto). |
| **Url_Retorno_Webhook** | *texto, opcional* | URL HTTPS de retorno do webhook (validada pela autoridade por HEAD) para as consultas assíncronas da API v2. |
| **ID_Procuracao** | *referência (Cad_Procuracao, opcional)* | Autorização de acesso ou procuração digital que dá poder de consultar em nome da empresa. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 26 --- campos novos: Tipo_Autenticacao, Perfil_Portal, ID_Certificado, Data_Expiracao_Chave; campos alterados: Client_Id; valores de enumeração novos: Ambiente (+treinamento).*

19.4. Manuais oficiais: EFD-ICMS/IPI, PGDAS-D, DOI, CNO, LCDPR, DEAP e Mafon (documento 37)

Cad_Produto_Servico_Codigo_Anterior

Código ou descrição anterior de um item (registro 0205): o código de negócio antigo e o período em que valeu, para que a EFD relacione o item atual ao anterior. A descrição anterior também sai das versões, mas o código anterior não existia.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Produto_Servico_Codigo_Anterior** | *identificador* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | Item cujo código ou descrição mudou. |
| **Codigo_Item_Anterior** | *código (até 60), opcional* | COD_ANT_ITEM: código anterior do item; excludente com a descrição anterior no arquivo. |
| **Descricao_Anterior** | *texto, opcional* | DESCR_ANT_ITEM: descrição anterior do item. |
| **Data_Inicio_Uso** | *data, opcional* | DT_INI do 0205: início do uso do código ou da descrição anterior. |
| **Data_Fim_Uso** | *data* | DT_FIM do 0205: último dia do uso do código ou da descrição anterior. |

Cad_Produto_Servico_Atomico

Correlação entre itens comercializados e seus itens atômicos (registro 0221): quantidade do item atômico contida em cada unidade do item comercializado. Só para itens do tipo mercadoria para revenda; a obrigatoriedade a partir de 2024 depende da UF.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Produto_Servico_Atomico** | *identificador* | --- |
| **ID_Produto_Servico_Atomico_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Produto_Servico_Atomico_Versao). ID_Produto_Servico_Atomico é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico) --- identidade* | Item comercializado (TIPO_ITEM 00). |
| **ID_Produto_Servico_Contido** | *referência (Cad_Produto_Servico) --- identidade* | COD_ITEM_ATOMICO: item atômico contido no comercializado. |
| **Quantidade_Contida** | *número* | QTD_CONTIDA: quantidade do item atômico em uma unidade do item comercializado, com 6 decimais. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

19.5. CT-e e MDF-e, modelos 57 e 58 (documento 42)

Mov_Dfe_Observacao

Observações em pares campo e texto do contribuinte e do Fisco (ObsCont e ObsFisco, até 10 de cada). Serve ao CT-e e também à NF-e, que tem a mesma estrutura; o par nomeado não cabe num texto único sem perder a estrutura que a autoridade devolve.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Observacao** | *identificador* | --- |
| **ID_Documento_Fiscal** | *referência (Mov_Documento_Fiscal)* | O documento fiscal a que a observação pertence. |
| **Tipo_Observacao** | *enumeração {contribuinte, fisco}* | ObsCont (campo do contribuinte) ou ObsFisco (campo do Fisco). |
| **Sequencia** | *número* | Ordem da observação no documento (até 10 de cada tipo). |
| **Nome_Campo** | *texto* | xCampo (até 20 caracteres): identificação do campo da observação. |
| **Texto** | *texto* | xTexto: conteúdo da observação, até 160 caracteres para o contribuinte e até 60 para o Fisco. |

Mov_Dfe_Unidade_Transporte

Unidades de transporte (veículo, balsa, vagão e outros) e unidades de carga (contêiner, ULD, pallet) de um documento transportado pelo CT-e ou pelo MDF-e, com o rateio. Dois níveis na mesma tabela (a carga dentro do transporte, por autorreferência); a estrutura se repete em sete lugares do leiaute e uma tabela só evita sete cópias.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Unidade_Transporte** | *identificador* | --- |
| **Origem_Tipo** | *enumeração {cte_documento, mdfe_documento}* | De onde a unidade vem: documento transportado do CT-e (Mov_Cte_Documento_Transportado) ou do MDF-e (Mov_Mdfe_Documento). |
| **ID_Origem** | *referência genérica* | O registro de Origem_Tipo a que a unidade pertence (Mov_Cte_Documento_Transportado ou Mov_Mdfe_Documento). |
| **ID_Dfe_Unidade_Transporte_Pai** | *referência (Mov_Dfe_Unidade_Transporte, opcional)* | Autorreferência: preenchida quando a unidade é de carga (nível carga) e está dentro de uma unidade de transporte. |
| **Nivel** | *enumeração {transporte, carga}* | infUnidTransp (unidade de transporte) ou infUnidCarga (unidade de carga). |
| **ID_Tipo_Unidade_Transporte** | *referência (Cad_Classe_Sistema, domínio = tipo_unidade_transporte, opcional)* | tpUnidTransp 1 a 7: preenchido quando Nivel é transporte. |
| **ID_Tipo_Unidade_Carga** | *referência (Cad_Classe_Sistema, domínio = tipo_unidade_carga, opcional)* | tpUnidCarga 1 a 4: preenchido quando Nivel é carga. |
| **Identificacao** | *código (até 20)* | idUnidTransp ou idUnidCarga: identificação conforme o tipo (placa para rodoviário, número do contêiner etc.). |
| **Quantidade_Rateada** | *número, opcional* | qtdRat: quantidade rateada (peso ou volume) da unidade entre os documentos. |

Mov_Dfe_Lacre

Lacres de uma unidade, do veículo rodoviário ou do documento. O lacre aparece em 20 caminhos do leiaute do CT-e e do MDF-e, por isso é uma tabela só, com a origem declarada.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Lacre** | *identificador* | --- |
| **Origem_Tipo** | *enumeração {unidade, documento, rodoviario}* | A quem o lacre pertence: unidade de transporte ou de carga, lacres do próprio manifesto (documento) ou veículo rodoviário do MDF-e (lacRodo). |
| **ID_Dfe_Unidade_Transporte** | *referência (Mov_Dfe_Unidade_Transporte, opcional)* | Preenchido quando Origem_Tipo é unidade: a unidade de transporte ou de carga lacrada (lacUnidTransp e lacUnidCarga, do CT-e e do MDF-e). |
| **ID_Mdfe** | *referência (Mov_Mdfe, opcional)* | Preenchido quando Origem_Tipo é documento (lacres/nLacre do manifesto) ou rodoviario (rodo/lacRodo): o MDF-e a que o lacre pertence. |
| **Numero_Lacre** | *código (até 60)* | nLacre: número do lacre (até 20 posições nas unidades e até 60 nos lacres do manifesto). |

Mov_Dfe_Produto_Perigoso

Produtos perigosos de um documento transportado pelo MDF-e (número ONU, nome apropriado, classe de risco, grupo de embalagem e quantidades). Repetição por documento, com obrigatoriedade legal no transporte de carga perigosa; Origem_Tipo permite reaproveitar para o CT-e aéreo e aquaviário quando a onda 2 entrar.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Produto_Perigoso** | *identificador* | --- |
| **Origem_Tipo** | *enumeração {mdfe_documento}* | Hoje só o documento transportado pelo MDF-e; valores novos entram com a onda 2 do CT-e. |
| **ID_Mdfe_Documento** | *referência (Mov_Mdfe_Documento)* | O documento transportado pelo MDF-e (descarregamento) a que o produto perigoso pertence (peri sob infCTe, infNFe e infMDFeTransp). |
| **Numero_Onu** | *código (4)* | peri/nONU: número ONU/UN do produto. |
| **Nome_Apropriado_Embarque** | *texto, opcional* | peri/xNomeAE (até 150 caracteres): nome apropriado para embarque do produto. |
| **Classe_Risco** | *texto, opcional* | peri/xClaRisco (até 40 caracteres): classe e subclasse de risco, conforme a legislação do modal. |
| **Grupo_Embalagem** | *texto, opcional* | peri/grEmb (até 6 caracteres): grupo de embalagem (I, II ou III). |
| **Quantidade_Total_Produto** | *texto* | peri/qTotProd (até 20 caracteres): quantidade total por produto, no formato da legislação do modal. |
| **Quantidade_Tipo_Volume** | *texto, opcional* | peri/qVolTipo (até 60 caracteres): quantidade e tipo de volumes. |

Cad_Dfe_Parametro_Regra

Catálogo das regras de negócio dos DF-e que dependem de prazo, limite, data, tolerância ou lista (35 parâmetros do CT-e e do MDF-e), cada uma com vigência. Uma regra que muda por ano ou um prazo que muda sem mudar o leiaute não cabe em campo de Cad_Dfe_Leiaute; esta tabela atende sem alterar estrutura quando a lei mudar. Alíquotas e calendário de transição ficam em Cad_Aliquota e Cad_Calendario_Transicao, e a regra apenas aponta para eles (D-N95; revisão 11).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Parametro_Regra** | *identificador* | --- |
| **ID_Dfe_Parametro_Regra_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Dfe_Parametro_Regra_Versao). ID_Dfe_Parametro_Regra é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal) --- identidade* | Modelo a que a regra se aplica; uma regra que vale para vários modelos vira várias linhas. Revisão 48 (documento 230 e 231; D-N599: Q230-2): passa a fazer parte da identidade: a mesma regra pode valer para o modelo 55 e para o 65 em linhas próprias, sem inventar um código por modelo. |
| **Codigo_Regra** | *código (até 60) --- identidade* | Identificador estável da regra (por exemplo CTE-CANCELAMENTO-PRAZO, MDFE-NAO-ENCERRADO-EMITENTE). Revisão 48 (documento 230 e 231; D-N599: Q230-2): a identidade da regra é (`ID_Modelo_Documento`, `Codigo_Regra`, `Ambiente`, `ID_Estado` opcional). Os códigos da carga 48 da NF-e e da NFC-e levam o prefixo `NFE-` ou `NFCE-` conforme o assunto; um mesmo código existe nos dois modelos quando a regra é a mesma. |
| **Descricao** | *texto* | Texto da regra. |
| **Valor_Numerico** | *número, opcional* | Valor quando a regra é limite, prazo ou tolerância. Vazio quando a regra aponta para Cad_Aliquota ou Cad_Calendario_Transicao. |
| **Valor_Texto** | *texto, opcional* | Valor quando a regra é expressão regular, fórmula ou lista (por exemplo a lista de CFOP aceitos ou os municípios da ZFM). Datas legais não ficam aqui: ficam em Cad_Calendario_Transicao e a regra aponta para a linha (revisão 11, documento 72, D-N198). |
| **Unidade** | *texto, opcional* | Unidade do valor: horas, dias, minutos, meses, ocorrências, percentual, R$ ou expressão regular. |
| **Ambiente** | *enumeração {producao, homologacao, ambos} --- identidade* | Ambiente em que a regra vale; a regra 316 do IBS, por exemplo, difere entre produção e homologação. |
| **ID_Aliquota** | *referência (Cad_Aliquota, opcional)* | Alíquota a que a regra se refere, para as regras de IBS e CBS (D-N95: o valor mora em Cad_Aliquota). |
| **ID_Calendario** | *referência (Cad_Calendario_Transicao, opcional)* | Revisão 11 (documento 72, D-N193): Linha do calendário de transição de que a regra de validação depende, parâmetro anual ou data (D-N95; D-N193). |
| **ID_Situacao_Cadastral_Impeditiva** | *referência (Cad_Classe_Sistema, domínio = situacao_cadastral_cnpj, opcional)* | Revisão 17 (D-N272): a situação cadastral do CNPJ que impede a emissão (art. 121 do Decreto 12.955/2026) e marca o documento recebido como nao_idoneo. Hoje são inapta, suspensa, nula e baixada; como o domínio é aberto e o campo guarda um valor, cada situação impeditiva é uma linha da regra, com o seu Codigo_Regra. Revisão 17 (D-N272): substitui a D-N132 (sem bloqueio). |
| **ID_Codigo_Retorno_Referencia** | *referência (Cad_Dfe_Codigo_Retorno, opcional)* | Rejeição que a autoridade devolve quando a regra é violada (por exemplo 220, 228, 636). |
| **Fonte** | *texto* | Documento e regra de origem (MOC, regra G103, NT 2026.004 regra 316 etc.). |
| **ID_Estado** | *referência (Cad_Estado, opcional) --- identidade* | UF a que o parâmetro se aplica (limites e datas por UF: G56, G110 e G138). Vazio quando a regra é nacional. Revisão 48 (documento 230 e 231; D-N599: Q230-2): passa a fazer parte da identidade, como `ID_Autoridade` em `Cad_Dfe_Leiaute`: vazio é a linha nacional e preenchido é a linha da UF (inutilização desativada em AC, BA e SP; G56, G110 e G138 da NFCom), sem inventar um código por UF. |
| **Aplicacao** | *enumeração {obrigatoria, facultativa_por_uf}* | Se a regra do MOC é obrigatória ou se cada UF decide aplicá-la (11 regras facultativas por UF da NFCom). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 11 --- campos que mudam de nome e de tipo: ID_Cronograma → ID_Calendario; campos alterados: Valor_Numerico, Valor_Texto.*

*Revisão 17 --- campos novos: ID_Situacao_Cadastral_Impeditiva.*

*Revisão 48 --- campos alterados: ID_Modelo_Documento, ID_Estado, Codigo_Regra.*

19.6. Tabelas externas do SPED e documento 46: contabilidade como origem de PIS e Cofins, SUP, modelos de documento, prazos, recibo e subvenções (documentos 43 e 46)

Cad_Produto_Anp

Produto da ANP (combustíveis, lubrificantes, petróleo) usado no código ANP do produto, com vigência. Substitui o código solto em Cad_Produto_Servico_Dados_Produto.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Produto_Anp** | *identificador* | --- |
| **ID_Produto_Anp_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Produto_Anp_Versao). ID_Produto_Anp é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (9) --- identidade* | COD_COMB: código do produto na ANP. |
| **Descricao** | *texto* | DESC_AJUR (o nome da coluna no arquivo vem de outra tabela). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Cad_Modelo_Documento_Fiscal

Cadastro dos modelos de documento fiscal (55, 65, 57, 58, 62, NFS-e e demais), com tipo e vigência, no lugar do domínio modelo_documento_fiscal. O código de cada obrigação deixa de ser o código do modelo: é parâmetro em Cad_Modelo_Documento_Fiscal_Codigo.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Modelo_Documento** | *identificador* | --- |
| **ID_Modelo_Documento_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Modelo_Documento_Fiscal_Versao). ID_Modelo_Documento é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo_Interno** | *código (até 20) --- identidade* | Estável no ERP; não depende de nenhuma obrigação. |
| **Descricao** | *texto* | Nome do modelo. |
| **ID_Tipo_Modelo** | *referência (Cad_Classe_Sistema, domínio = tipo_modelo_documento)* | Tipo do modelo (domínio aberto): nota de mercadoria, nota de serviço, transporte, comunicação, energia/água/gás, cupom fiscal, passagem, outro. |
| **Eletronico** | *booleano* | Verdadeiro nos modelos eletrônicos. |
| **Possui_Motor_Emissao** | *booleano* | Verdadeiro nos modelos que o ERP emite (55, 65, 57, 58, 62 e a NFS-e); a diferença entre NF-e e NFC-e continua no motor de emissão (D-N23). |
| **Exige_Entrega_Ao_Adquirente** | *booleano* | Revisão 31 (documento 157, seção 8.1, Q157-12; D-N466 e D-N469): Decreto, art. 134, I: o arquivo do documento é entregue ao adquirente (falso na DeRE, art. 134, § 1º). Preenchido na carga. |
| **Exige_Protocolo_Na_Entrega** | *booleano* | Revisão 31 (documento 157, seção 8.1, Q157-12; D-N466 e D-N469): Art. 134, § 2º: o protocolo acompanha o arquivo. |
| **Exige_Rpv_Na_Entrega** | *booleano* | Revisão 31 (documento 157, seção 8.1, Q157-12; D-N466 e D-N469): Art. 134, § 3º: o RPV acompanha o arquivo. |
| **Exige_Entrega_Ao_Transportador** | *booleano* | Revisão 31 (documento 157, seção 8.1, Q157-12; D-N466 e D-N469): Art. 134, II: entrega ao transportador, nos modelos de bens móveis. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 31 --- campos novos: Exige_Entrega_Ao_Adquirente, Exige_Protocolo_Na_Entrega, Exige_Rpv_Na_Entrega, Exige_Entrega_Ao_Transportador.*

Cad_Modelo_Documento_Fiscal_Codigo

O código que cada obrigação usa para um modelo (ou para todo um tipo de modelo), como parâmetro com vigência: COD_MOD da EFD, tipo de documento do Reinf (R-2010) e outros. O modelo vence o tipo. "O 03 da nota de serviço" é uma linha; se a Receita trocar o código ou criar outro, é linha nova com vigência.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Modelo_Codigo** | *identificador* | --- |
| **ID_Modelo_Codigo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Modelo_Documento_Fiscal_Codigo_Versao). ID_Modelo_Codigo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Modelo_Documento** | *referência (Cad_Modelo_Documento_Fiscal, opcional)* | Código específico de um modelo. Um entre este campo e ID_Tipo_Modelo é obrigatório. |
| **ID_Tipo_Modelo** | *referência (Cad_Classe_Sistema, domínio = tipo_modelo_documento, opcional)* | Código padrão de todo o tipo de modelo. Um entre este campo e ID_Modelo_Documento é obrigatório (o modelo vence o tipo, regra do Motor). |
| **ID_Obrigacao** | *referência (Cad_Obrigacao_Acessoria)* | EFD-Contribuições, EFD ICMS/IPI, Reinf, DIMOB e outras. |
| **Campo_Destino** | *código (até 40)* | Campo do arquivo que recebe o código: COD_MOD na EFD. O R-2010 da EFD-Reinf não tem campo de tipo de documento (identifica a nota por série, número e data e usa o código de tipo de serviço, Tabela 06): a menção anterior ao Reinf sai daqui (revisão 10, documento 69, D-N187). Conferido no leiaute 2.1.2b e no XSD de 23/09/2026 (revisão 16, documentos 80 e 82, D-N239): o R-2010 não tem campo de tipo de documento (o grupo nfs tem serie, numDocto, dtEmissaoNF, vlrBruto e obs), e não existe linha do Reinf neste cadastro. |
| **Registros_Aplicaveis** | *texto, opcional* | Registros a que a linha se aplica (F500, F550 e 1900, por exemplo). |
| **Codigo** | *código (até 10)* | O valor do arquivo. |
| **Fonte** | *texto* | Tabela e versão, ou "informado por Alberto em 12/10/2026". |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | O 03 da nota de serviço entra provisório (P46-01); o R-2010 não tem tipo de documento e não há linha do Reinf (P46-02 encerrada, revisão 16, D-N239). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 10 --- campos alterados: Campo_Destino.*

*Revisão 16 --- campos alterados: Campo_Destino, Situacao_Dado.*

19.7. EFD-Contribuições, Guia Prático 1.35 (documento 44)

Cad_Participante_Telefone

Telefones do participante (fixo, celular, fax), com vigência, no mesmo molde de Cad_Participante_Email. O dicionário não guardava telefone de participante; serve ao registro 0100 da EFD-Contribuições e a qualquer leiaute fiscal que o peça.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Telefone** | *identificador* | --- |
| **ID_Telefone_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Participante_Telefone_Versao). ID_Telefone é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Participante** | *referência (Cad_Participante)* | Participante dono do telefone. |
| **Tipo_Telefone** | *enumeração {fixo, celular, fax, outro}* | Natureza da linha: fixo, celular, fax ou outro. |
| **Codigo_Pais** | *código (3), opcional* | Código do país; padrão 55 (Brasil). |
| **Ddd** | *código (3), opcional* | Código de área (DDD) do telefone. |
| **Numero** | *código (12)* | Número do telefone, só dígitos (0100.FONE). |
| **Ramal** | *código (6), opcional* | Ramal, quando houver. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

19.8. Domínios novos, ampliados e removidos em Cad_Classe_Sistema (revisão 3)

O domínio é um valor de Cad_Classe_Sistema.Dominio: um domínio novo não exige tabela nova. A revisão 3 acrescenta 101 domínios, amplia os existentes indicados e remove dois: modelo_documento_fiscal (vira a entidade Cad_Modelo_Documento_Fiscal, documento 46) e indicador_operacao_nfse (vira a entidade Cad_Indicador_Operacao, documento 41). Os valores oficiais são carga de dados com vigência; a tabela mostra os principais.

| **Domínio** | **Ação** | **Valores (código: descrição)** | **Documento** |
|--------------------|------------|----------------------------------------|----------|
| tipo_evento_dfe | novo | 110110: NF-e: carta de correção; 110111: NF-e: cancelamento; 110112: NF-e: cancelamento por substituição (NFC-e); 110130: NF-e: comprovante de entrega; 110131: NF-e: cancelamento do comprovante de entrega; 110140: NF-e: EPEC; 110150: NF-e: ator interessado (transportador); 110192: NF-e: insucesso na entrega; 110193: NF-e: cancelamento do insucesso na entrega; 110750: NF-e: ECONF (conciliação financeira); e mais 81 (lista completa no documento de origem) | 33, 41, 42 |
| forma_pagamento_dfe | novo | 01: Dinheiro; 02: Cheque; 03: Cartão de crédito; 04: Cartão de débito; 05: Crédito loja; 10: Vale alimentação; 11: Vale refeição; 12: Vale presente; 13: Vale combustível; 14: Duplicata mercantil; e mais 10 (lista completa no documento de origem) | 33 |
| uso_certificado_digital | valores acrescentados | assinatura_dfe: Assinatura digital de documento fiscal eletrônico pelo framework DF-e; transmissao_dfe: Transmissão (TLS mútuo) de documento fiscal eletrônico pelo framework DF-e | 33 |
| motivo_inventario | novo | 01: No final do período; 02: Na mudança de forma de tributação da mercadoria (ICMS); 03: Na solicitação da baixa cadastral, paralisação temporária e outras situações; 04: Na alteração de regime de pagamento - condição do contribuinte; 05: Por determinação dos fiscos; 06: Para controle da mercadoria sujeita ao regime de substituição tributária (exige o registro H030) | 33 |
| motivo_ressarcimento_icms_st | novo | 1: Saída para outra Unidade da Federação; 2: Saída amparada por isenção ou não incidência; 3: Perda ou deterioração; 4: Furto ou roubo; 5: Exportação; 6: Venda interna para Simples Nacional; 9: Outros | 33 |
| tipo_evento_especial_escrituracao | novo | extincao: Extinção; fusao: Fusão; incorporacao: Incorporação (da empresa incorporada); cisao_total: Cisão total | 33 |
| tipo_nota_debito | novo | 01: Tipo 01 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 02: Tipo 02 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 03: Tipo 03 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 04: Tipo 04 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 05: Tipo 05 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 06: Tipo 06 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 07: Tipo 07 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 08: Tipo 08 da nota de débito (ide/tpNFDebito, NT 2025.002); descrição oficial a carregar do schema da PL_010f | 34 |
| tipo_nota_credito | novo | 01: Tipo 01 da nota de crédito (ide/tpNFCredito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 02: Tipo 02 da nota de crédito (ide/tpNFCredito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 03: Tipo 03 da nota de crédito (ide/tpNFCredito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 04: Tipo 04 da nota de crédito (ide/tpNFCredito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 05: Tipo 05 da nota de crédito (ide/tpNFCredito, NT 2025.002); descrição oficial a carregar do schema da PL_010f; 06: Tipo 06 da nota de crédito (ide/tpNFCredito, NT 2025.002); descrição oficial a carregar do schema da PL_010f | 34 |
| formato_impressao_dfe | novo | 0: Sem DANFE; 1: DANFE Retrato; 2: DANFE Paisagem; 3: DANFE Simplificado; 4: DANFE NFC-e; 5: DANFE NFC-e em mensagem eletrônica; 6: DANFE Simplificado Tipo 2 (Ajuste SINIEF 13/26; pré-requisito de tpEmis = 9 na NF-e 55) | 34 |
| modo_prestacao_nfse | novo | 0: Desconhecido (tipo não informado na nota de origem); 1: Transfronteiriço; 2: Consumo no Brasil; 3: Movimento temporário de pessoas físicas; 4: Consumo no exterior; 5: Consumo concomitante no país e no exterior (doc 41, D-N60: exige NFS-e regular para a parcela consumida no país) | 34 |
| vinculo_prestacao_nfse | novo | 0: Sem vínculo com o tomador/prestador; 1: Controlada; 2: Controladora; 3: Coligada; 4: Matriz; 5: Filial ou sucursal; 6: Outro vínculo; 9: Desconhecido (tipo não informado na nota de origem) | 34 |
| mecanismo_apoio_comex_prestador | novo | 00: Desconhecido (tipo não informado na nota de origem); 01: Nenhum; 02: ACC - Adiantamento sobre Contrato de Câmbio (redução a zero do IR e do IOF); 03: ACE - Adiantamento sobre Cambiais Entregues (redução a zero do IR e do IOF); 04: BNDES-Exim Pós-Embarque - Serviços; 05: BNDES-Exim Pré-Embarque - Serviços; 06: FGE - Fundo de Garantia à Exportação; 07: PROEX - Equalização; 08: PROEX - Financiamento | 34 |
| mecanismo_apoio_comex_tomador | novo | 00: Desconhecido (tipo não informado na nota de origem); 01: Nenhum; 02: Administração pública e representação internacional; 03: Aluguéis e arrendamento mercantil de máquinas, equipamentos, embarcações e aeronaves; 04: Arrendamento mercantil de aeronave para empresa de transporte aéreo público; 05: Comissão a agentes externos na exportação; 06: Despesas de armazenagem, movimentação e transporte de carga no exterior; 07: Eventos FIFA (subsidiária); 08: Eventos FIFA; 09: Fretes, arrendamentos de embarcações ou aeronaves e outros; e mais 17 (lista completa no documento de origem) | 34 |
| movimentacao_temporaria_bens | novo | 0: Desconhecido (tipo não informado na nota de origem); 1: Não; 2: Vinculada - Declaração de Importação; 3: Vinculada - Declaração de Exportação | 34 |
| meio_pagamento_dfe | novo | valores a carregar da tabela oficial | 34 |
| tipo_documento_fiscal | valores acrescentados | nif: Número de identificação fiscal estrangeiro (NIF), até 40 posições; vale para tomador, prestador e intermediário da NFS-e Nacional v1.01; rg: RG ou outro documento de identificação (idOutros do assinante da NFCom, 2 a 20 posições; sem IE); rntrc: Registro Nacional de Transportadores Rodoviários de Carga (RNTRC) | 34, 41, 42 |
| tributacao_nfts | novo | T: Tributado em SP (até 31/12/2025: operação normal); I: Imune (somente NFTS emitidas até 31/12/2025); J: ISS suspenso por decisão judicial (somente NFTS emitidas até 31/12/2025); F: Tributado fora de SP; E: Tributado em SP com indicação de isenção subjetiva; O: Tributado fora de SP com indicação de isenção subjetiva; G: Tributado em SP com isenção subjetiva parcial; H: Tributado fora de SP com isenção subjetiva parcial; K: Tributado em SP com isenção objetiva; L: Tributado fora de SP com isenção objetiva; e mais 9 (lista completa no documento de origem) | 35 |
| tributacao_nfse_sp | novo | T: Tributado em São Paulo; F: Tributado fora de São Paulo; A: Tributado em São Paulo, porém isento; B: Tributado fora de São Paulo, porém isento; D: Tributado em São Paulo com isenção parcial; M: Tributado em São Paulo com imunidade subjetiva; N: Tributado fora de São Paulo com imunidade subjetiva; R: Tributado em São Paulo com imunidade objetiva; S: Tributado fora de São Paulo com imunidade objetiva; X: Tributado em São Paulo com exigibilidade suspensa; e mais 4 (lista completa no documento de origem) | 35 |
| opcao_simples_nfse_sp | novo | 0: Normal ou Simples Nacional pelo DAMSP; 1: Optante pelo Simples Federal (alíquota de 1,0%); 2: Optante pelo Simples Federal (alíquota de 0,5%); 3: Optante pelo Simples Municipal; 4: Optante pelo Simples Nacional (DAS) | 35 |
| retencao_pis_cofins_csll_nfse | novo | 0: PIS, COFINS e CSLL não retidos; 3: PIS, COFINS e CSLL retidos; 4: PIS e COFINS retidos, CSLL não retida; 5: PIS retido, COFINS e CSLL não retidos; 6: COFINS retido, PIS e CSLL não retidos; 7: PIS não retido, COFINS e CSLL retidos; 8: PIS e COFINS não retidos, CSLL retida; 9: COFINS não retido, PIS e CSLL retidos | 35 |
| natureza_operacao_nfse_sp | novo | normal: Operação normal, tributada; imune_subjetiva: Imunidade subjetiva; imune_objetiva: Imunidade objetiva; isento: Isenção (exige GBF prévia); isento_parcial: Isenção parcial (alíquota efetiva mínima); suspenso: Exigibilidade suspensa (número do processo na discriminação) | 35 |
| local_incidencia_nfse_sp | novo | sp: Serviço tributado em São Paulo; fora_sp: Serviço tributado fora de São Paulo (só nos códigos permitidos); exportacao: Exportação de serviço | 35 |
| motivo_rejeicao_nfse | novo | duplicidade: NFS-e emitida em duplicidade para o mesmo fato gerador; nfts_mesmo_fato_gerador: NFTS emitida para o mesmo fato gerador; nao_ocorrencia_fato_gerador: Não ocorrência do fato gerador; erro_responsabilidade_tributaria: Erro quanto à responsabilidade tributária; erro_informacoes_nfse: Erro quanto às informações da NFS-e (data, valor, código de serviço ou deduções) | 35 |
| situacao_aceite_nfse | novo | pendente: Aguardando manifestação do responsável; expresso: Aceite expresso; tacito: Aceite tácito por decurso do prazo; expresso_parcelamento: Aceite expresso ao formalizar parcelamento; rejeitada: Rejeitada pelo responsável | 35 |
| tipo_documento_nfts | novo | dispensado: Prestador dispensado de emissão de documento fiscal; com_documento_autorizado: Prestador com emissão de documento fiscal autorizado pelo município; sem_documento_obrigado: Prestador sem emissão de documento fiscal embora obrigado (alerta 418: o ISS deverá ser retido) | 35 |
|  conta_apuracao_cbs | novo | debitos: Débitos; redutores_debitos: Redutores de débitos; creditos_apropriados: Créditos apropriados; redutores_creditos_apropriados: Redutores de créditos apropriados; pagamentos_utilizados: Pagamentos utilizados; saldo_atualizado: Saldo atualizado; pedido_ressarcimento: Pedido de ressarcimento; saldo_credor_periodo_seguinte: Saldo credor para o período seguinte; transferencia_excesso_pagamento: Transferência automática do excesso de pagamento (chave PIX, até 3 dias úteis); creditos_pis_cofins_encaminhados: Créditos de PIS/COFINS encaminhados pelo PUC (aba Outras Informações); creditos_pis_cofins_utilizados: Créditos de PIS/COFINS utilizados (aba Resultado) | 35  |
| origem_debito_cbs | novo | normal: Apuração normal (0); devolucao_pcont: Devolução por PCONT (20); devolucao_rad: Devolução por RAD (21); devolucao_credito: Devolução por crédito (22); cancelamento_credito: Cancelamento de crédito (30); cancelamento_rad: Cancelamento de RAD (31); cancelamento_pcont: Cancelamento de PCONT (32); perecimento_transporte_fob: Perecimento no transporte FOB (50); perecimento_transporte_cif: Perecimento no transporte CIF (51); devolucao_perecimento_cif_pcont: Devolução do perecimento CIF por PCONT (52); devolucao_perecimento_cif_rad: Devolução do perecimento CIF por RAD (53); devolucao_perecimento_cif_credito: Devolução do perecimento CIF por crédito (54); nota_credito_multa_juros: Nota de crédito de multa e juros (55). O código numérico da Receita vai em Cad_Classe_Sistema.Codigo; cancelamento saiu | 35; revisão 5: D-N131 (documento 55; leiaute v1.1 da API de Débitos) |
| estado_apropriacao_credito_cbs | novo | inapropriavel: Inapropriável; suspenso: Suspenso; prescrito: Prescrito; a_apropriar: A apropriar (débito do fornecedor ainda não extinto); apropriado: Apropriado | 35 |
| estado_utilizacao_credito_cbs | novo | inutilizavel: Inutilizável; utilizado: Utilizado; restabelecido: Restabelecido; nao_utilizado: Não utilizado (com saldo credor e pedido de ressarcimento) | 35 |
| tipo_recolhimento_cbs | novo | contribuinte: Pagamento do contribuinte (PCONT); adquirente: Recolhimento pelo adquirente (RAD); split_payment: Split Payment (separação na liquidação financeira) | 35 |
| classe_estabelecimento_industrial_efd | novo | valores a carregar da tabela oficial | 37 |
| codigo_informacao_adicional_apuracao_icms | removido na revisão 32 | COD_INF_ADIC passou a ser a entidade Cad_Icms_Informacao_Adicional_Codigo (documento 172, seção 5.3) | 37 |
| modulo_fiscal_opcional | novo | doi: DOI: Declaração sobre Operações Imobiliárias (cartório).; lcdpr: LCDPR: Livro Caixa Digital do Produtor Rural (declarante pessoa física).; darf_avulso: Darf avulso, quotas e demais usos de Mov_Darf_Avulso (DEAP, parcelamento, auto de infração).; bloco_k_efd: Bloco K da EFD ICMS/IPI (produção e estoque).; subapuracao_icms_efd: Sub-apuração do ICMS (registros 1900 a 1926), só nas UF que exigem.; bloco_b_df_efd: Bloco B da EFD ICMS/IPI (ISS), exclusivo do Distrito Federal.; aquisicao_utilidades_efd: Aquisição de energia, água e gás com crédito de ICMS (C500, C510, C590 e D500).; equipamento_fiscal_efd: ECF, SAT-CF-e e MFE na EFD (C400, C800 e correlatos). | 37 |
| motivo_exigibilidade_suspensa_simples | novo | liminar_mandado_seguranca: Liminar em mandado de segurança.; deposito_judicial: Depósito judicial.; antecipacao_tutela: Antecipação de tutela.; liminar_medida_cautelar: Liminar em medida cautelar. | 37 |
| tipo_parametro_simples | novo | valor_minimo_das: Valor mínimo para gerar o DAS; abaixo dele o valor é diferido (R$ 10 no manual de 2025).; teto_aliquota_iss_efetiva: Teto da alíquota efetiva de ISS, com redistribuição aos tributos federais (5% no manual).; piso_aliquota_iss_reducao: Alíquota efetiva mínima de ISS quando há isenção ou redução (2% no manual).; fator_r_folha_zero: Resultado do Fator r quando a folha de 12 meses é zero (0,01 no manual).; fator_r_receita_zero: Resultado do Fator r quando a folha é positiva e o RBT12 é zero (0,28 no manual).; maed_percentual_mensal: Percentual mensal da multa por atraso na entrega (2% ao mês no manual).; maed_percentual_teto: Teto da multa por atraso (20% no manual).; maed_valor_minimo: Valor mínimo da multa por atraso (R$ 50 no manual).; maed_valor_por_informacoes_incorretas: Valor da multa por grupo de informações incorretas (R$ 20 no manual).; maed_quantidade_informacoes_incorretas: Quantidade de informações incorretas por grupo da multa (10 no manual).; e mais 3 (lista completa no documento de origem) | 37 |
| categoria_obra_cno | novo | obra_nova: Obra nova.; acrescimo: Acréscimo: aumento das medidas sobre construção existente.; reforma: Reforma, sem alterar as medidas.; demolicao: Demolição.; existente: Construção existente sobre a qual se faz acréscimo, reforma ou demolição (a página da Receita lista; precisa de conferência). | 37 |
| destinacao_obra_cno | novo | residencial_unifamiliar: Residencial unifamiliar.; residencial_multifamiliar: Residencial multifamiliar.; comercial: Comercial.; edificio_garagens: Edifício de garagens.; galpao_industrial: Galpão industrial.; casa_popular: Casa popular.; conjunto_habitacional_popular: Conjunto habitacional popular. | 37 |
| tipo_obra_cno | novo | alvenaria: Alvenaria.; madeira: Madeira.; mista: Mista. | 37 |
| vinculo_responsavel_cno | novo | construtora: Construtora.; consorcio: Consórcio.; lider_consorcio: Líder de consórcio.; proprietario_imovel: Proprietário do imóvel (inclui o condomínio edilício).; dono_obra: Dono da obra.; incorporador_construcao_civil: Incorporador de construção civil.; construcao_nome_coletivo: Construção em nome coletivo. | 37 |
| tipo_ato_doi | novo | 1: Escritura.; 2: Procuração.; 3: Averbação.; 4: Registro.; 5: Registros para fins de publicidade.; 6: Registro para fins de conservação. | 37 |
| natureza_titulo_doi | novo | 1: Instrumento particular com força de escritura pública.; 2: Escritura pública.; 3: Título judicial.; 4: Contratos ou termos administrativos.; 5: Atos autênticos de países estrangeiros. | 37 |
| forma_pagamento_doi | novo | 5: Quitado à vista.; 10: Quitado a prazo.; 11: Quitado sem informação da forma de pagamento.; 7: A prazo.; 9: Não se aplica. | 37 |
| regime_bens_doi | novo | 1: Separação de bens.; 2: Comunhão parcial de bens.; 3: Comunhão universal de bens.; 4: Participação final nos aquestos. | 37 |
| tipo_imovel_doi | novo | 15: Loja.; 31: Galpão.; 65: Apartamento.; 67: Casa.; 69: Fazenda, sítio ou chácara.; 71: Terreno ou fração.; 89: Outros.; 90: Sala.; 91: Conjunto de salas.; 92: Sobreloja.; e mais 4 (lista completa no documento de origem) | 37 |
| tipo_operacao_imobiliaria_doi | novo | 11: Compra e venda.; 13: Permuta.; 15: Adjudicação.; 19: Dação em pagamento.; 21: Distrato de negócio.; 31: Procuração em causa própria.; 33: Promessa de compra e venda.; 35: Promessa de cessão de direitos.; 37: Cessão de direitos.; 39: Outras operações imobiliárias.; e mais 23 (lista completa no documento de origem) | 37 |
| origem_darf_avulso | novo | deap_rearp: Quota do Rearp Atualização (DEAP).; parcelamento: Parcela de parcelamento.; auto_infracao: Auto de infração.; outro: Outra origem. | 37 |
| origem_parcelamento_tributario | novo | pgfn: Parcelamento na PGFN.; rfb: Parcelamento na Receita Federal.; mei: Parcelamento do MEI.; rearp_deap: Quotas do Rearp Atualização (DEAP).; outro: Outra origem. | 37 |
| poder_procuracao | valores acrescentados | acessar_processos_digitais: Acessar processos digitais no e-Processo, com ou sem restrição a processos específicos. | 37 |
| tipo_dependencia_desif | novo | 1: Agência (Matriz); 2: Agência (Filial); 3: Unidade Administrativa Desmembrada - UAD; 4: Posto de Atendimento Bancário - PAB; 5: Posto de Atendimento Eletrônico - PAE; 6: Posto de Atendimento de Cooperativa de Crédito - PAC; 7: Outros tipos de Postos | 39 |
| tipo_consolidacao_desif | novo | 1: Instituição e alíquota; 2: Instituição, alíquota e código de tributação DES-IF; 3: Dependência e alíquota; 4: Dependência, alíquota e código de tributação DES-IF | 39 |
| motivo_nao_exigibilidade_desif | novo | 1: Exigibilidade suspensa por decisão judicial; 2: Exigibilidade suspensa por procedimento administrativo | 39 |
| tipo_faturamento_nfcom | novo | 0: Faturamento normal; 1: Faturamento centralizado; 2: Cofaturamento | 41 |
| tipo_assinante_nfcom | novo | 1: Comercial; 2: Industrial; 3: Residencial / Pessoa Física; 4: Produtor Rural; 5: Órgão da administração pública estadual direta e suas fundações e autarquias (Convênio ICMS 107/95); 6: Prestador de serviço de telecomunicação responsável pelo recolhimento do imposto sobre a cessão dos meios de rede ao usuário final (Convênio ICMS 17/13); 7: Missões diplomáticas, repartições consulares e organismos internacionais (Convênio ICMS 158/94); 8: Igrejas e templos de qualquer natureza; 99: Outros não especificados | 41 |
| tipo_servico_utilizado_nfcom | novo | 1: Telefonia; 2: Comunicação de dados; 3: TV por assinatura; 4: Provimento de acesso à Internet; 5: Multimídia; 6: Outros; 7: Vários | 41 |
| unidade_medida_nfcom | novo | 1: Minuto; 2: MB; 3: GB; 4: UN | 41 |
| motivo_substituicao_nfcom | novo | 01: Erro de preço; 02: Erro cadastral; 03: Decisão judicial; 04: Erro de tributação; 05: Descontinuidade do serviço; 06: Sem significado no MOC (criado pela NT 2026.002) | 41 |
| tipo_ressarcimento_nfcom | novo | 1: Cobrança indevida; 2: Interrupção; 99: Outros | 41 |
| criterio_local_operacao | valores acrescentados | estabelecimento_fornecedor: Estabelecimento do prestador ou fornecedor; local_prestacao: Local da prestação; domicilio_destinatario: Endereço do destinatário; domicilio_adquirente: Endereço do tomador ou adquirente; local_imovel: Localidade do imóvel; local_evento: Local do evento; local_prestacao_inicio_transporte: Local da prestação (início do transporte); local_prestacao_retirada: Local da prestação (local da retirada); trecho_via: Localização do trecho (NFS-e Via, fora do escopo) | 41 |
| tipo_parcela_ajuste_bc_locacao | novo | 01: Tributos (IPTU); 02: Emolumento; 03: Condomínio; 04: Redutor social; 99: Outras | 41 |
| tipo_unidade_transporte | novo | 1: Rodoviário tração; 2: Rodoviário reboque; 3: Navio; 4: Balsa; 5: Aeronave; 6: Vagão; 7: Outros | 42 |
| tipo_unidade_carga | novo | 1: Contêiner; 2: ULD; 3: Pallet; 4: Outros | 42 |
| tipo_carga_antt | novo | 01: Granel sólido; 02: Granel líquido; 03: Frigorificada; 04: Conteinerizada; 05: Carga geral; 06: Neogranel; 07: Perigosa (granel sólido); 08: Perigosa (granel líquido); 09: Perigosa (carga frigorificada); 10: Perigosa (conteinerizada); e mais 2 (lista completa no documento de origem) | 42 |
| tipo_rodado | novo | 01: Truck; 02: Toco; 03: Cavalo mecânico; 04: Van; 05: Utilitário; 06: Outros | 42 |
| tipo_carroceria | novo | 00: Não aplicável; 01: Aberta; 02: Fechada ou baú; 03: Graneleira; 04: Porta contêiner; 05: Sider | 42 |
| categoria_combinacao_veicular | novo | 02: Veículo comercial de 2 eixos; 04: Veículo comercial de 3 eixos; 06: Veículo comercial de 4 eixos; 07: Veículo comercial de 5 eixos; 08: Veículo comercial de 6 eixos; 10: Veículo comercial de 7 eixos; 11: Veículo comercial de 8 eixos; 12: Veículo comercial de 9 eixos; 13: Veículo comercial de 10 eixos; 14: Veículo comercial de mais de 10 eixos | 42 |
| tipo_componente_pagamento_frete | novo | 01: Vale-pedágio; 02: Impostos, taxas e contribuições; 03: Despesas (bancárias, meios de pagamento, outras); 04: Frete; 99: Outros | 42 |
| tipo_vale_pedagio | novo | 01: TAG; 04: Leitura de placa | 42 |
| tipo_documento_anterior | novo | cte_eletronico: CT-e eletrônico; 07: ATRE; 08: DTA; 09: Conhecimento aéreo internacional; 10: Carta de porte internacional; 11: Conhecimento avulso; 12: TIF; 13: BL | 42 |
| tipo_periodo_entrega | novo | 0: Sem data (período) / sem hora (hora); 1: Na data / no horário; 2: Até a data / até o horário; 3: A partir da data / a partir do horário; 4: No período / no intervalo de tempo | 42 |
| motivo_insucesso_entrega | novo | 1: Recebedor não encontrado; 2: Recusa do recebedor; 3: Endereço inexistente; 4: Outros (exige justificativa) | 42 |
| tipo_antecipacao_parcelas | novo | 0: Não permite antecipar; 1: Permite antecipar; 2: Permite antecipar mediante confirmação | 42 |
| origem_ajuste_pis_cofins | novo | 01: Ajuste Oriundo de Ação Judicial; 02: Ajuste Oriundo de Processo Administrativo; 03: Ajuste Oriundo da Legislação Tributária; 04: Ajuste Oriundo Especificamente do RTT; 05: Ajuste Oriundo de Outras Situações; 06: Estorno; 07: Ajuste Oriundo da Legislação Tributária – Adoção do Regime de Caixa – CPRB (Lei nº 12.546/2011, art. 9º, § 12); 08: Ajuste Oriundo da Legislação Tributária – Diferimento de Valores a Recolher no Período – CPRB (Lei nº 12.546/2011, art. 9º, § 12); 09: Ajuste Oriundo da Legislação Tributária – Adição de Valores Diferidos em Período(s) Anterior(es) – CPRB (Lei nº 12.546/2011, art. 9º, § 12); 10: Ajuste referente à redução linear dos incentivos e benefícios de natureza tributária, financeira ou creditícia - isenção (LCP nº 224/2025 e art. 8º da IN RFB nº 2.305/2025); e mais 3 (lista completa no documento de origem) | 43 |
| tipo_detalhamento_cprb | novo | 00000001: Detalhamento por documento fiscal; 00000002: Detalhamento por item/produto/serviço; 00000003: Detalhamento por NCM; 00000004: Detalhamento por Cliente; 00000005: Detalhamento por outros critérios | 43 |
| motivo_dispensa_entrega_efd | novo | 01: Pessoa jurídica imune ou isenta do IRPJ; 02: Órgãos públicos, autarquias e fundações públicas; 03: Pessoa jurídica inativa; 04: Pessoa jurídica em geral, que não realizou operações geradoras de receitas (tributáveis ou não) ou de créditos; 05: Sociedade em Conta de Participação - SCP, que não realizou operações geradoras de receitas (tributáveis ou não) ou de créditos; 06: Sociedade Cooperativa, que não realizou operações geradoras de receitas (tributáveis ou não) ou de créditos; 07: Escrituração decorrente de incorporação, fusão ou cisão, sem operações geradoras de receitas (tributáveis ou não) ou de créditos; 99: Demais hipóteses de dispensa de escrituração, relacionadas no art. 5º, da IN RFB nº 1.252, de 2012; 101: PERSE - Transmissão por inconsistência cadastral na base da RFB; 102: PERSE - Transmissão por decisão judicial; e mais 1 (lista completa no documento de origem) | 43 |
| natureza_acao_judicial_efd | novo | 01: Decisão Judicial Transitada em Julgado, a favor da Pessoa Jurídica; 02: Decisão Judicial Não Transitada em Julgado, a favor da Pessoa Jurídica; 03: Decisão Judicial oriunda de Liminar em Mandado de Segurança; 04: Decisão Judicial oriunda de Liminar em Medida Cautelar; 05: Decisão Judicial oriunda de Antecipação de Tutela; 06: Decisão Judicial Vinculada a Depósito Administrativo ou Judicial em Montante Integral; 07: Medida Judicial em que a Pessoa Jurídica não é o autor; 08: Sumula Vinculante aprovada pelo STF ou STJ; 09: Decisão Judicial oriunda de Liminar em Mandado de Segurança coletivo; 12: Decisão judicial não transitada em julgado, a favor da pessoa jurídica - Exigibilidade suspensa de contribuição; e mais 7 (lista completa no documento de origem) | 43 |
| natureza_processo_administrativo_efd | novo | 01: Processo Administrativo de Consulta; 02: Despacho Decisório; 03: Ato Declaratório Executivo; 04: Ato Declaratório Interpretativo; 05: Decisão Administrativa de DRJ ou do CARF; 06: Auto de Infração; 99: Outros | 43 |
| tipo_conhecimento_embarque | novo | 01: AWB; 02: MAWB; 03: HAWB; 04: COMAT; 06: R. EXPRESSAS; 07: ETIQ. REXPRESSAS; 08: HR. EXPRESSAS; 09: AV7; 10: BL; 11: MBL; e mais 12 (lista completa no documento de origem) | 43 |
| tipo_cte_efd | novo | 0: CT-e ou BP-e Normal; 1: CT-e de Complemento de Valores; 2: CT-e emitido em hipótese de anulação de débito; 3: CT-e substituição ou BP-e substituição; 4: BP-e TM (Transporte Metropolitano); 5: CT-e simplificado; 6: Substituição CT-e simplificado | 43 |
| classificacao_item_utilidade | novo | 0101: Assinatura de serviços de telefonia; 0102: Assinatura de serviços de comunicação de dados; 0103: Assinatura de serviços de TV por Assinatura; 0104: Assinatura de serviços de provimento à internet; 0105: Assinatura de outros serviços de multimídia; 0199: Assinatura de outros serviços; 0201: Habilitação de serviços de telefonia; 0202: Habilitação de serviços de comunicação de dados; 0203: Habilitação de TV por Assinatura; 0204: Habilitação de serviços de provimento à internet; e mais 77 (lista completa no documento de origem) | 43 |
| origem_deducao_diversa_efd | novo | 01: Créditos Presumidos - Medicamentos; 02: Créditos Admitidos no Regime Cumulativo - Bebidas Frias; 03: Contribuição Paga pelo Substituto Tributário - ZFM; 04: Substituição Tributária - Não Ocorrência do Fato Gerador Presumido; 05: Crédito presumido transporte coletivo de passageiros _ art. 2º-A da Lei N° 14.592/23; 06: Ressarcimento de selo de controle e de controle de produção; 99: Outras Deduções | 43 |
| indicador_atividade_receita_deducao | novo | 01: Instituições financeiras e assemelhadas; 02: Seguradoras; 03: Previdência complementar; 04: Capitalização; 05: Planos de assistência à saúde; 06: Mais de uma das atividades anteriores | 43 |
| obrigacao_icms_recolher | novo | 000: ICMS a recolher; 001: ICMS da substituição tributária pelas entradas; 002: ICMS da substituição tributária pelas saídas para o Estado; 003: Antecipação do diferencial de alíquotas do ICMS; 004: Antecipação do ICMS da importação; 005: Antecipação tributária; 006: ICMS resultante da alíquota adicional dos itens incluídos no Fundo de Combate à Pobreza; 090: Outras obrigações do ICMS; 999: ICMS da substituição tributária pelas saídas para outro Estado | 43 |
| tipo_utilizacao_credito_icms | novo | 01: Dedução; 21: Compensação; 41: Transferência; 61: Restituição; 81: Estorno; 99: Outros | 43 |
| codigo_receita_icms | novo | 100013: ICMS Comunicação; 100021: ICMS Energia Elétrica; 100030: ICMS Transporte; 100048: ICMS Substituição Tributária por Apuração; 100056: ICMS Importação; 100064: ICMS Autuação Fiscal; 100072: ICMS Parcelamento; 100080: ICMS Recolhimentos Especiais; 100099: ICMS Subst. Tributária por Operação; 100102: ICMS Consumidor Final não contribuinte outra UF por Operação; e mais 6 (lista completa no documento de origem) | 43 |
| produto_usina_sucroalcooleira | novo | 01: Álcool Etílico Hidratado Carburante; 02: Álcool Etílico Anidro Carburante; 03: Açúcar; 04: Álcool Etílico Hidratado Outros Fins; 05: Álcool Etílico Anidro Outros Fins | 43 |
| base_credito_pis_cofins | valores acrescentados | 01: Aquisição de bens para revenda; 02: Aquisição de bens utilizados como insumo; 03: Aquisição de serviços utilizados como insumo; 04: Energia elétrica e térmica, inclusive sob a forma de vapor; 05: Aluguéis de prédios; 06: Aluguéis de máquinas e equipamentos; 07: Armazenagem de mercadoria e frete na operação de venda; 08: Contraprestações de arrendamento mercantil; 09: Máquinas, equipamentos e outros bens incorporados ao ativo imobilizado (crédito sobre encargos de depreciação); 10: Máquinas, equipamentos e outros bens incorporados ao ativo imobilizado (crédito com base no valor de aquisição); e mais 8 (lista completa no documento de origem) | 43 |
| tipo_credito_pis_cofins | valores acrescentados | 101: Crédito vinculado à receita tributada no mercado interno - Alíquota Básica; 102: Crédito vinculado à receita tributada no mercado interno - Alíquotas Diferenciadas; 103: Crédito vinculado à receita tributada no mercado interno - Alíquota por Unidade de Produto; 104: Crédito vinculado à receita tributada no mercado interno - Estoque de Abertura; 105: Crédito vinculado à receita tributada no mercado interno - Aquisição Embalagens para revenda; 106: Crédito vinculado à receita tributada no mercado interno - Presumido - Agroindústria e combustíveis; 107: Crédito vinculado à receita tributada no mercado interno - Demais Créditos Presumidos; 108: Crédito vinculado à receita tributada no mercado interno - Importação; 109: Crédito vinculado à receita tributada no mercado interno - Atividade Imobiliária; 199: Crédito vinculado à receita tributada no mercado interno - Outros; e mais 18 (lista completa no documento de origem) | 43 |
| contribuicao_social_pis_cofins | valores acrescentados | 01: Contribuição não-cumulativa apurada a alíquota básica; 02: Contribuição não-cumulativa apurada a alíquotas diferenciadas; 03: Contribuição não-cumulativa apurada a alíquota por unidade de medida de produto; 04: Contribuição não-cumulativa apurada a alíquota básica - Atividade Imobiliária; 31: Contribuição apurada por substituição tributária; 32: Contribuição apurada por substituição tributária - Vendas à Zona Franca de Manaus; 51: Contribuição cumulativa apurada a alíquota básica; 52: Contribuição cumulativa apurada a alíquotas diferenciadas; 53: Contribuição cumulativa apurada a alíquota por unidade de medida de produto; 54: Contribuição cumulativa apurada a alíquota básica - Atividade Imobiliária; e mais 4 (lista completa no documento de origem) | 43 |
| origem_mercadoria | valores acrescentados | 0: Nacional, exceto as indicadas nos códigos 3, 4, 5 e 8; 1: Estrangeira - importação direta, exceto a indicada no código 6; 2: Estrangeira - adquirida no mercado interno, exceto a indicada no código 7; 3: Nacional, mercadoria ou bem com Conteúdo de Importação superior a 40% e inferior ou igual a 70%; 4: Nacional, cuja produção tenha sido feita em conformidade com os processos produtivos básicos; 5: Nacional, mercadoria ou bem com Conteúdo de Importação inferior ou igual a 40%; 6: Estrangeira - importação direta, sem similar nacional, constante em lista de Resolução CAMEX; 7: Estrangeira - adquirida no mercado interno, sem similar nacional, constante em lista de Resolução CAMEX; 8: Nacional, mercadoria ou bem com Conteúdo de Importação superior a 70% | 43 |
| grupo_natureza_receita | valores acrescentados | monofasico_aliquota_diferenciada: Monofásico, alíquotas diferenciadas (4.3.10, PROD_MONO_ALIQ_DIFER); monofasico_por_unidade: Monofásico, alíquota por unidade de medida (4.3.11, PROD_MONO_ALIQ_UNID); substituicao_tributaria: Substituição tributária (4.3.12, PROD_ST; os códigos 401 a 409 são só remissão à 4.3.10 e 4.3.11); aliquota_zero: Alíquota zero (4.3.13, PROD_ALIQ_ZERO); isencao: Operações com isenção (4.3.14, OPER_COM_ISENCAO); sem_incidencia: Operações sem incidência (4.3.15, OPER_SEM_INCIDENCIA); suspensao: Operações com suspensão (4.3.16, OPER_COM_SUSPENSAO); outras_aliquotas_diferenciadas: Outras operações, alíquotas diferenciadas (4.3.17, OUTROS_ALIQ_DIFER); credito_presumido_agro_frigo: Crédito presumido da agroindústria e dos frigoríficos (4.3.9, ALIQ_AGRO_FRIGO) | 43 |
| regime_iss | novo | normal: Regime normal de ISS (alíquota sobre a base, por nota); fixo_sociedade_profissionais: ISS fixo da sociedade uniprofissional (SUP): valor por profissional, recolhimento trimestral em São Paulo; estimativa: ISS por estimativa; simples_nacional: Optante do Simples Nacional (ISS no DAS); mei: Microempreendedor individual; isento_ou_imune: Isento ou imune; outro: Outro regime | 43 |
| conselho_profissional | valores acrescentados | oab: Ordem dos Advogados do Brasil; crm: Conselho Regional de Medicina; crea: Conselho Regional de Engenharia e Agronomia; crc: Conselho Regional de Contabilidade | 43 |
| tipo_modelo_documento | novo | nota_mercadoria: Nota de mercadoria; nota_servico: Nota de serviço; transporte: Transporte; comunicacao: Comunicação; energia_agua_gas: Energia, água e gás; cupom_fiscal: Cupom fiscal; passagem: Passagem; outro: Outro | 43 |
| perfil_prazo | novo | simples_nacional: Optante do Simples Nacional (opção pelo regime regular de IBS e CBS); cooperativa: Sociedade cooperativa (regime específico de IBS e CBS); sociedade_uniprofissional: Sociedade uniprofissional (ISS fixo e D-SUP) | 43 |
| natureza_pj_efd_contribuicoes | novo | 00: Pessoa jurídica em geral; 01: Sociedade cooperativa; 02: Entidade sujeita ao PIS/Pasep exclusivamente sobre a folha de salários | 44 |
| indicador_atividade_efd_contribuicoes | novo | 0: Industrial ou equiparado; 1: Prestador de serviços; 2: Atividade de comércio; 3: PJ dos §§ 6º, 8º e 9º do art. 3º da Lei 9.718/1998 (financeiras e similares); 4: Atividade imobiliária; 9: Outros | 44 |
| origem_processo_efd | novo | 1: Justiça Federal; 3: Secretaria da Receita Federal do Brasil; 9: Outros | 44 |
| indicador_pagamento_documento | novo | 0: À vista; 1: A prazo; 2: Outros | 44 |
| grupo_documento_opcao_efd | novo | nfe_vendas: NF-e de vendas; nfce_vendas: NFC-e de vendas; nfe_aquisicoes: NF-e de aquisições; nota_consumidor_02: Nota fiscal de venda a consumidor (modelo 02); ecf: Cupom fiscal de ECF; cfe_sat: CF-e-SAT | 44 |
| tipo_equipamento_fiscal | novo | ecf: Emissor de cupom fiscal (ECF); sat_cfe: SAT-CF-e; mfe: Módulo fiscal eletrônico (MFE); terminal_nfce: Terminal de NFC-e | 44 |
| natureza_frete_efd | novo | 0: Venda, com ônus do vendedor; 1: Venda, com ônus do adquirente; 2: Compra, gerador de crédito; 3: Compra, não gerador de crédito; 4: Transferência de produto acabado entre estabelecimentos da pessoa jurídica; 5: Transferência de produto em elaboração entre estabelecimentos da pessoa jurídica; 9: Outras | 44 |
| tipo_receita_comunicacao_efd | novo | 0: Receita própria, serviços prestados; 1: Receita própria, cobrança de débitos; 2: Receita própria, venda de mercadorias; 3: Receita própria, venda de serviço pré-pago, faturamento de períodos anteriores; 4: Outras receitas próprias; 5: Receitas de terceiros, co-faturamento; 6: Receitas de terceiros, outras; 7: Outras receitas de terceiros; 8: Outras receitas, não próprias; 9: Outras receitas | 44 |
| natureza_operacao_fiscal_diversa | novo | receita_financeira: Receita financeira e rendimento de aplicação; juros_capital_proprio: Juros sobre capital próprio recebidos; aluguel_receita: Receita de aluguel de bens móveis e imóveis; receita_nao_operacional: Receita não operacional; venda_ativo_nao_circulante: Venda de bem do ativo não circulante; consorcio: Receita de consórcio; obra_empreitada: Obra por administração, empreitada ou subempreitada; faturamento_cooperada: Faturamento atribuído a associada ou cooperada; contrato_longo_prazo: Receita por contrato; aluguel_despesa: Aluguel de prédios, máquinas e equipamentos; e mais 7 (lista completa no documento de origem) | 44 |
| genero_bem_ativo_efd | novo | 01: Edificações e benfeitorias em imóveis próprios; 02: Edificações e benfeitorias em imóveis de terceiros; 03: Instalações; 04: Máquinas; 05: Equipamentos; 06: Veículos; 99: Outros | 44 |
| utilizacao_bem_ativo_efd | novo | 1: Produção de bens destinados à venda; 2: Prestação de serviços; 3: Locação a terceiros; 9: Outros | 44 |
| parcelamento_credito_ativo_efd | novo | 1: Integral (mês de aquisição); 2: 12 meses; 3: 24 meses; 4: 48 meses; 5: 6 meses (embalagens de bebidas frias); 9: Outra periodicidade definida em lei | 44 |
| natureza_retencao_pis_cofins | novo | 01: Retenção por órgãos, autarquias e fundações federais; 02: Retenção por outras entidades da administração pública federal; 03: Retenção por pessoas jurídicas de direito privado; 04: Recolhimento por sociedade cooperativa; 05: Retenção por fabricante de máquinas e veículos; 99: Outras retenções (regra geral); 51: Órgãos, autarquias e fundações federais (cumulativo, lucro real); 52: Outras entidades públicas federais (cumulativo, lucro real); 53: Pessoas jurídicas de direito privado (cumulativo, lucro real); 54: Cooperativa (cumulativo, lucro real); e mais 2 (lista completa no documento de origem) | 44 |
| indicador_composicao_receita_recebida | novo | 01: Clientes; 02: Administradora de cartão de débito/crédito; 03: Título de crédito; 04: Documento fiscal; 05: Item vendido; 99: Outros | 44 |
| tipo_sociedade_cooperativa | novo | 01: Cooperativa de produção agropecuária; 02: Cooperativa de consumo; 03: Cooperativa de crédito; 04: Cooperativa de eletrificação rural; 05: Cooperativa de transporte rodoviário de cargas; 06: Cooperativa de médicos; 99: Outras | 44 |
| natureza_credito_diferido | novo | 01: Crédito a alíquota básica; 02: Crédito a alíquota diferenciada; 03: Crédito a alíquota por unidade de produto; 04: Crédito presumido da agroindústria | 44 |
| orgao_processo_administrativo | novo | rfb: Receita Federal do Brasil (unidade local); drj: Delegacia de Julgamento da RFB; carf: Conselho Administrativo de Recursos Fiscais; outro: Outro órgão | 44 |
| area_negocio_regra | valores acrescentados | classificacao_receita_efd_contribuicoes: Classificação da receita para o 0111 e o 0900 | 44 |
| campo_criterio_regra | valores acrescentados | cst_pis_cofins: CST de PIS/Cofins do item; conta_contabil: Conta contábil de receita; contribuicao_social: Código da contribuição apurada (CS_APUR) | 44 |
| indicador_operacao_nfse | removido | substituído por entidade | 41/46 |
| modelo_documento_fiscal | removido | substituído por entidade | 41/46 |



20\. Anexo --- Entidades e domínios da revisão 4 (documento 51)

Revisão 4 do dicionário: este documento não ganha entidades novas; as alterações aparecem nas próprias tabelas. Dois domínios novos entram em Cad_Classe_Sistema.Dominio:

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| excecao_reducao_lc224 | novo | imunidade; zona_franca_e_livre_comercio; cesta_basica_e_anexo_xv_lc214; condicao_onerosa_cumprida; entidade_sem_fins_lucrativos; simples_art_146; teto_global_com_habilitacao; minha_casa_minha_vida; prouni; aliquota_ad_rem; horario_gratuito_eleitoral; cprb; tecnologia_informacao_e_semicondutores | D-N120 (art. 4º, § 8º, da LC 224; texto do inciso V na redação da LC 235/2026) |
| segmento_contribuinte_csll | novo | seguros_e_lc105_ii_iii_v_vi_vii_ix_x (15%); bancos_lc105_i (20%); pagamento_e_lc105_viii_xi_xii_xiii (12% até 31/12/2027, 15% depois); lc105_iv_e_capitalizacao (17,5% até 31/12/2027, 20% depois); vazio = demais pessoas jurídicas | D-N122 (art. 7º da LC 224; a descrição dos incisos do § 1º do art. 1º da LC 105 precisa de conferência) |



21\. Anexo --- Entidades e domínios da revisão 5 (documentos 48 a 50 e 53 a 57)

Revisão 5 do dicionário: este anexo reúne 1 entidades novas, vindas das decisões D-N125 a D-N139 dos documentos 53 a 57 (IN RFB 2.305, 2.306 e 2.345, Decreto 12.808/2025, Lei 15.525/2026, Tabela do ISS fixo de São Paulo, API de Débitos da CBS, Anexo da IN 2.345 e Integra Contador), que Alberto aprovou e mandou consolidar em 13/10/2026. As alterações em entidades que já existiam aparecem nas próprias tabelas (campos marcados "Novo na revisão 5"). As regras legais citadas (alíquotas, limites, prazos, listas oficiais e serviços da API) são parâmetros com vigência, nunca valores fixos no código; a carga inicial é provisória até o texto oficial.

21.1. Situação cadastral do CNPJ (documento 56, D-N132)

Cad_Participante_Situacao_Cnpj

Situação cadastral do CNPJ do participante pessoa jurídica, guardada como dado consultável com vigência (documento 56, D-N132; Anexo da IN RFB 2.345). O cadastro automático já grava o retorno completo da Receita em Mov_Consulta_Cadastro_Externo; esta entidade guarda a situação e desde quando ela vale, para o ERP avisar quando um fornecedor ou cliente fica suspenso, inapto ou baixado. Revisão 17 (D-N272, D-N274 a D-N276, que revisam a D-N132): o ERP bloqueia a emissão quando o emitente está em situação cadastral impeditiva (art. 121 do Decreto 12.955/2026; parâmetro em Cad_Dfe_Parametro_Regra) e, no documento recebido, marca a situação de idoneidade com motivo (Mov_Documento_Fiscal.Situacao_Idoneidade), sem apagar nada. A situação não é estática: cada período é uma versão, o ajuste manual tem Origem e usuário, e a regra lê a situação na data do fato. O usuário com a ação aprovar pode corrigir a situação do participante e a idoneidade do documento, com motivo e fundamento, na trilha de auditoria; o crédito só reabre por evento. A situação da própria empresa emitente fica nesta mesma entidade (D-N275).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Participante_Situacao_Cnpj** | *identificador* | --- |
| **ID_Participante_Situacao_Cnpj_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Participante_Situacao_Cnpj_Versao). ID_Participante_Situacao_Cnpj é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Participante** | *referência (Cad_Participante) --- identidade* | Só participante pessoa jurídica. |
| **ID_Situacao_Cadastral** | *referência (Cad_Classe_Sistema, domínio = situacao_cadastral_cnpj)* | Domínio aberto. O anexo da IN 2.345 não lista os valores; os valores são os cinco do art. 9º da IN RFB 2.119/2022 (ativa, suspensa, inapta, baixada e nula), conferidos na revisão 35 (documento 189, Q189-1) e carregados como provisórios. |
| **Data_Situacao_Cadastral** | *data, opcional* | Data da situação cadastral. |
| **Motivo_Situacao_Cadastral** | *texto, opcional* | Como veio da Receita. Revisão 35 (documento 190, Q190-1): o motivo estruturado da suspensão (art. 37, II, da IN 2.119; Anexo I da IN 2.333) fica na entidade filha Cad_Participante_Situacao_Cnpj_Motivo; este campo continua como o texto de origem da situação. |
| **Numero_Ato_Declaratorio** | *código (até 40), opcional* | Revisão 35 (documento 189, seção 3.3; D-N513: Q189-2): Número do ADE que declarou a suspensão, a inaptidão ou a baixa, como veio da Receita ou digitado pelo contador. |
| **Data_Inicio_Efeito_Inidoneidade** | *data, opcional* | Revisão 35 (documento 189, seção 3.3; D-N513: Q189-2): A partir de quando os documentos do participante são inidôneos para os tributos do art. 51 da IN RFB 2.119/2022 (§ 2º). Só para inapta e baixada; digitada pelo contador a partir do ADE (o ERP não calcula, padrão D-N284). |
| **Situacao_Especial** | *texto, opcional* | Situação especial, como veio da Receita. |
| **Data_Situacao_Especial** | *data, opcional* | Data da situação especial. |
| **Data_Inscricao_Cnpj** | *data, opcional* | Data de inscrição no CNPJ. |
| **Data_Constituicao** | *data, opcional* | Data de constituição. |
| **ID_Ente_Federativo** | *referência (Cad_Ente_Federativo_Responsavel, opcional)* | O ente federativo responsável (EFR). |
| **ID_Natureza_Juridica** | *referência (Cad_Natureza_Juridica), opcional* | Revisão 25 (D-N392, documento 116, Q116-4, respondida por Alberto em 27/10/2026): a natureza jurídica do participante, porque a compra governamental e outros regimes da CBS dependem dela (hoje só a empresa própria, Cad_Empresa, a tem). O tipo do ente federativo continua em ID_Ente_Federativo (Cad_Ente_Federativo_Responsavel.Tipo_Ente) e não ganha campo novo. |
| **ID_Consulta** | *referência (Mov_Consulta_Cadastro_Externo, opcional)* | A consulta cadastral que originou a versão. Revisão 17 (D-N272): vazio no ajuste manual. |
| **Origem** | *enumeração {consulta_receita, ajuste_manual}* | Revisão 17 (D-N272): como a versão nasceu: da consulta à Receita (ID_Consulta preenchido) ou de ajuste feito por pessoa (ID_Usuario_Ajuste preenchido). A situação não é estática: o participante pode ficar irregular por um período e voltar a ser regular a partir de uma data, e cada período é uma versão com a sua janela. A regra lê a situação na data do fato (a de emissão do documento), qualquer que seja o papel do participante, emitente ou destinatário, inclusive a própria empresa (D-N275). |
| **ID_Usuario_Ajuste** | *referência (Cad_Usuario, opcional)* | Revisão 17 (D-N272): quem fez o ajuste manual; obrigatório quando Origem é ajuste_manual, e então Motivo_Vigencia também é obrigatório. O ajuste pode ter Vigencia_Inicio no passado (convenção da Fase 0); ao gravar, o ERP reavalia os documentos do período afetado. Criar ou alterar ajuste manual exige a ação aprovar (D-N276). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 17 --- campos novos: Origem, ID_Usuario_Ajuste; campos alterados: ID_Consulta.*

*Revisão 25 --- campos novos: ID_Natureza_Juridica.*

*Revisão 35 --- campos novos: Numero_Ato_Declaratorio, Data_Inicio_Efeito_Inidoneidade; campos alterados: ID_Situacao_Cadastral, Motivo_Situacao_Cadastral.*

Revisão 5 do dicionário: além da entidade nova acima, as alterações em entidades existentes aparecem nas próprias tabelas. Quatro domínios novos entram em Cad_Classe_Sistema.Dominio e três domínios existentes mudam de valores:

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| situacao_cadastral_cnpj | novo | ativa; suspensa; inapta; baixada; nula (domínio aberto; valores iniciais a conferir na página da Receita) | D-N132 (documento 56; Anexo da IN RFB 2.345) |
| situacao_solicitacao_cbs | novo | pendente; em_processamento; concluida; erro (domínio aberto; a confirmar com a página da situação da solicitação, ainda não lida) | D-N131 (documento 55) |
| tipo_operacao_integra_contador | novo | apoiar; consultar; declarar; emitir; monitorar; transmitir (este a confirmar com o Catálogo de Serviços) | D-N137 (documento 57) |
| situacao_apuracao_mit | novo | encerrada (código 3, o único que as páginas indicam; domínio aberto) | D-N139 (documento 57) |
| origem_debito_cbs | alterado (8 para 13 valores) | normal: Apuração normal (0); devolucao_pcont: Devolução por PCONT (20); devolucao_rad: Devolução por RAD (21); devolucao_credito: Devolução por crédito (22); cancelamento_credito: Cancelamento de crédito (30); cancelamento_rad: Cancelamento de RAD (31); cancelamento_pcont: Cancelamento de PCONT (32); perecimento_transporte_fob: Perecimento no transporte FOB (50); perecimento_transporte_cif: Perecimento no transporte CIF (51); devolucao_perecimento_cif_pcont: Devolução do perecimento CIF por PCONT (52); devolucao_perecimento_cif_rad: Devolução do perecimento CIF por RAD (53); devolucao_perecimento_cif_credito: Devolução do perecimento CIF por crédito (54); nota_credito_multa_juros: Nota de crédito de multa e juros (55). O código numérico da Receita vai em Cad_Classe_Sistema.Codigo; cancelamento saiu | D-N131 (documento 55; leiaute v1.1 da API de Débitos) |
| excecao_reducao_lc224 | alterado (13 para 14 valores) | os 13 valores da revisão 4; novo: suspensao_apenas_diferimento (suspensão só com diferimento temporal fica fora da redução; IN RFB 2.305, art. 6º; Decreto 12.808/2025, art. 13). A condição onerosa do inciso IV é, exclusivamente, o investimento em projeto aprovado pelo Executivo federal até 31/12/2025 | D-N127 (documento 53) |
| segmento_contribuinte_csll | alterado (5 para 6 valores) | os 5 valores da revisão 4; novo: resseguradora_local_lc126 (9% desde 01/01/2027; Lei 15.525/2026, art. 2º, que acrescenta o inciso V ao art. 3º da Lei 7.689). O domínio vale também para o adicional do IRPJ e para o limite de compensação de prejuízos | D-N129 (documento 54) |



22\. Anexo --- Entidades e domínios da revisão 6 (documento 62)

Revisão 6 do dicionário: onze domínios novos entram em Cad_Classe_Sistema.Dominio e um domínio existente muda de valores:

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| modalidade_operacao_abi | novo | modOper da NF-e ABI, 2 posições (domínio aberto; valores do Anexo I do MOC, a carregar) | D-N149 (documento 62) |
| natureza_operacao_abi | novo | natOper, 2 posições (domínio aberto; Anexo I) | D-N149 (documento 62) |
| detalhe_operacao_abi | novo | detOper, 2 posições (domínio aberto; Anexo I) | D-N149 (documento 62) |
| finalidade_nfeabi | novo | finNFe, valores 1 e 2 (significado no Anexo I; domínio aberto) | D-N149 (documento 62) |
| tipo_emitente_abi | novo | tpEmit: 01 a 10 e 99 (significado no Anexo I; domínio aberto) | D-N149 (documento 62) |
| tipo_imovel_nota_abi | novo | tipo do imóvel na nota, valores 1 e 2 (significado no Anexo I; domínio aberto) | D-N149 (documento 62) |
| especie_imovel_abi | novo | espImovel, 2 posições (domínio aberto; Anexo I) | D-N149 (documento 62) |
| enquadramento_imovel_abi | novo | enquadramento, 2 posições (domínio aberto; Anexo I) | D-N149 (documento 62) |
| tipo_instrumento_abi | novo | tpInstrumento, 2 posições (domínio aberto; Anexo I) | D-N149 (documento 62) |
| forma_pagamento_abi | novo | tPag da NF-e ABI, 2 posições (domínio aberto; se o Anexo I adotar a tabela da NF-e, reaproveita forma_pagamento_dfe e este domínio sai) | D-N149 (documento 62) |
| evento_pagamento_parcela_abi | novo | cdEventoPag: 01 e 02 (significado no Anexo I; domínio aberto) | D-N150 (documento 62) |
| tipo_evento_dfe | alterado (+2 valores) | os valores existentes; novos: apropriação de créditos individuais da NF-e ABI e pagamento de parcela da NF-e ABI (códigos a carregar com o Anexo I) | D-N150 (documento 62) |



23\. Anexo --- Entidades e domínios da revisão 7 (documentos 59, 60 e 61)

Revisão 7 do dicionário: treze domínios novos entram em Cad_Classe_Sistema.Dominio (nove da NFAg, documento 60, e quatro da transição de PIS/Cofins, documento 61):

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| tipo_faturamento_nfag | novo | 1 normal, 2 por terceiro, 3 conjunto (schema 1.00d da NFAg) | D-N144 (documento 60) |
| tipo_ligacao_nfag | novo | 1 água, 2 esgoto, 3 água e esgoto | D-N144 (documento 60) |
| categoria_ligacao_nfag | novo | tpCategoria: comercial, consumo próprio, industrial, residencial, rural, serviço público, social, mista e as demais do schema | D-N144 (documento 60) |
| origem_quantidade_nfag | novo | indOrigemQtd: média, medido, contratada, calculada ou estimada, residual calculado, sem quantidade, por faixa | D-N144 (documento 60) |
| faixa_tarifa_nfag | novo | mínimo, médio ou máximo | D-N144 (documento 60) |
| grandeza_medida_nfag | novo | tpGrMed: água tratada, esgoto tratado, esgoto coletado, resíduos sólidos, água de reúso, esgoto estático, captação de água e as demais do schema | D-N144 (documento 60) |
| motivo_nao_leitura_nfag | novo | motivo da não leitura: consumidor, distribuidora ou independente | D-N144 (documento 60) |
| motivo_substituicao_nfag | novo | motivo da substituição da NFAg (códigos do schema 1.00d) | D-N144 (documento 60) |
| classificacao_item_nfag | novo | cClass de 7 dígitos (tabela da NF-3e de Energia Elétrica; a tabela não chegou, entra só o código, como na D-N57) | D-N144 (documento 60) |
| natureza_saldo_transicao_cbs | novo | saldo_acumulado, devolucao_cbs, imobilizado_cota, estoque_abertura_cbs (domínio aberto) | D-N157 (documento 61) |
| via_pedido_utilizacao_credito | novo | portal_cbs, perdcomp_web, processo_digital, outra_via_definida_pela_rfb (a RFB ainda não definiu o procedimento) | D-N155 (documento 61) |
| motivo_estoque_sem_credito_anterior | novo | regime_cumulativo, substituicao_tributaria, monofasico, vedacao_parcial_creditamento | D-N158 (documento 61) |
| motivo_inelegibilidade_estoque_cbs | novo | aliquota_zero, isencao, suspensao, nao_tributado, uso_consumo_pessoal, ativo_imobilizado, imovel, bem_usado, fornecedor_sem_pessoa_juridica_domiciliada, ativo_contrato_concessionaria, sem_documento_fiscal_idoneo, bem_de_terceiros | D-N158 (documento 61) |

Revisão 8 do dicionário (documento 65, D-N166): em motivo_estoque_sem_credito_anterior, regime_misto passa a se chamar vedacao_parcial_creditamento (art. 381, III, da LC 214, que trata só da parcela do valor com vedação parcial); em motivo_inelegibilidade_estoque_cbs entra ativo_contrato_concessionaria (art. 381, § 5º). Os domínios continuam abertos, com vigência.



24\. Anexo --- Entidades e domínios da revisão 9 (documento 67)

Revisão 9 do dicionário: cinco domínios novos entram em Cad_Classe_Sistema.Dominio (documento 67), e dois domínios existentes ganham valores (motivo_inelegibilidade_estoque_cbs: sem_documento_fiscal_idoneo e bem_de_terceiros; conta_apuracao_cbs: creditos_pis_cofins_encaminhados e creditos_pis_cofins_utilizados):

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| forma_tributacao_periodo_credito | novo | lucro_real (só o valor do protótipo do PER/DCOMP Web; domínio aberto, a confirmar no ato da RFB) | D-N169 (documento 67) |
| tipo_periodo_credito_puc | novo | trimestral (só o valor do protótipo do PER/DCOMP Web; domínio aberto, a confirmar no ato da RFB) | D-N169 (documento 67) |
| detentor_credito_puc | novo | credito_apurado_pelo_proprio_contribuinte (só o valor do protótipo; o crédito recebido por sucessão deve ser outro valor, Q67-3) | D-N169 (documento 67) |
| tipo_item_estoque_abertura_cbs | novo | mercadoria, produto_acabado, produto_em_processo, materia_prima, material_embalagem (art. 606, § 1º, do Regulamento da CBS) | D-N172 (documento 67) |
| motivo_inelegibilidade_bem_usado_cbs | novo | aquisicao_depois_2026_sem_beneficio, sem_pis_cofins_aliquota_positiva, menos_12_meses_imobilizado, adquirido_de_pessoa_fisica, vendedor_fora_regime_regular, sem_documento_idoneo (arts. 614 e 615 do Regulamento da CBS) | D-N174 (documento 67) |



25\. Anexo --- Entidades e domínios da revisão 10 (documento 69)

Revisão 10 do dicionário: um domínio novo entra em Cad_Classe_Sistema.Dominio (documento 69), e o domínio periodicidade de Cad_Tabela_Oficial ganha os valores trimestral e semestral:

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| tipo_hora_ponto | novo; sete valores na revisão 12 | dia_util, descanso_semanal, feriado, noturna, dia_util_noturna, descanso_semanal_noturna, feriado_noturna (noturna é a hora noturna normal; os três últimos são a hora extra em horário noturno, com o percentual total informado) | D-N183 (documento 69); D-N213 (documento 74) |



26\. Anexo --- Alterações da revisão 11 (documento 72)

Revisão 11 do dicionário: calendário único da transição tributária e alíquotas por município e por serviço (documento 72, D-N191 a D-N201, aprovados por Alberto em 19/10/2026). A entidade nova Cad_Calendario_Transicao está na Fase 2 (Contabilidade & Fiscal, seção 2); aqui entram os dois domínios novos de Cad_Classe_Sistema.Dominio e as alterações de Cad_Aliquota, Cad_Servico_Municipal e Cad_Dfe_Parametro_Regra, que aparecem nas próprias entidades com a nota "Revisão 11".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|--------------------|
| fase_transicao_tributaria | novo | teste, transicao_federal, transicao_estadual_municipal, pleno | D-N192 (documento 72) |
| parametro_transicao | novo | fase_transicao, cobranca_efetiva, percentual_icms_iss_vigente, percentual_credito_zfm, fator_deducao_imobiliaria, reducao_cbs_transicao (revisão 31: antes reducao_cbs_art_585), percentual_cbs_vigente, percentual_ibs_vigente, extincao_pis_cofins, corte_regra_contribuicoes, inventario_estoque_cbs, base_estoque_cbs, limite_apropriacao_estoque_cbs, corte_lucro_transicao, limite_deliberacao_lucro_transicao, limite_pagamento_lucro_transicao, inicio_utilizacao_deducao_imobiliaria, limite_opcao_regime_imobiliario, limite_locacao_residencial, limite_registro_locacao_nao_residencial, inicio_cbs, inicio_ibs, inicio_is, extincao_icms, extincao_iss, extincao_ipi, limite_assinatura_contrato_locacao (sete valores da revisão 12, documento 74: entrada e extinção de cada tributo e o limite do art. 463), prazo_ressarcimento_transicao_2026 e prazo_suprimento_intimacao_2026 (revisão 31, documento 157, Q157-10) e redutor_compras_governamentais (revisão 34, documento 158: percentual do redutor da compra governamental, de 2027 a 2033, tipo percentual, carga vazia até a resolução do Senado, Q158-2) | D-N192 (documento 72); D-N202 e D-N210 (documento 74) |



27\. Anexo --- Alterações da revisão 13 (documento 75)

Revisão 13 do dicionário: três domínios novos entram em Cad_Classe_Sistema.Dominio (documento 75, D-N221, aprovados por Alberto em 19/10/2026); os valores são os do leiaute e do Anexo I oficiais do eSocial, conferidos na NT 07/2026. As alterações de pessoa física, dependente e estrangeiro aparecem nas próprias entidades, com a nota "Revisão 13".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| tipo_admissao_esocial | novo | 1 admissão; 2 transferência de empresa do mesmo grupo econômico ou entre órgãos do mesmo ente federativo; 3 transferência de empresa consorciada ou de consórcio; 4 transferência por sucessão, incorporação, cisão ou fusão; 5 transferência do doméstico para outro representante da mesma unidade familiar (só categoria 104); 6 mudança de CPF (só cadastramento que não é inicial); 7 transferência quando a empresa sucedida é inapta por inexistência de fato | D-N221 (documento 75); tpAdmissao do S-2200 |
| tipo_provimento_esocial | novo | 1 nomeação em cargo efetivo; 2 nomeação exclusivamente em cargo em comissão; 3 incorporação ou matrícula (militar); 5 redistribuição ou reforma administrativa; 6 diplomação; 7 contratação por tempo determinado; 8 remoção (alteração do órgão declarante); 9 designação; 10 mudança de CPF; 11 estabilizados (art. 19 do ADCT); 99 outros (os valores 3, 5, 6, 8 e 9 só valem para administração pública; a categoria 302 exige 2, 5, 8 ou 10; o código 4 não existe) | D-N221 (documento 75); tpProv do S-2200 |
| treinamento_capacitacao_esocial | novo | 1006 autorização para trabalhar em instalações elétricas; 1207 operação e realização de intervenções em máquinas (Tabela 28 do eSocial; a lista cresce por carga) | D-N221 (documento 75); codTreiCap do S-2200 |



28\. Anexo --- Alterações da revisão 14 (documento 76)

Revisão 14 do dicionário: dois domínios novos entram em Cad_Classe_Sistema.Dominio (documento 76, D-N226 e D-N227, aprovados por Alberto em 19/10/2026). A importação dos blocos X, Y e W aparece na própria entidade Mov_Ecf_Importacao_Bloco, com a nota "Revisão 14".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| indicador_perfil_ecf | novo | operacao_exterior, operacao_parte_relacionada, participacao_exterior, royalties_recebidos, royalties_pagos, rendimento_servico_exterior, pagamento_recebimento_exterior, ativo_exterior_acima_limite, grupo_multinacional (cada valor corresponde a um indicador do registro 0020 da ECF; os nomes exatos dos campos são conferidos no Manual, Q76-1) | D-N226 (documento 76) |
| parametro_ecf | novo | limite_ativo_exterior, limiar_receita_grupo_pais_a_pais | D-N227 (documento 76) |



29\. Anexo --- Alterações da revisão 17 (documentos 86 a 88)

Revisão 17 do dicionário: seis domínios novos entram em Cad_Classe_Sistema.Dominio e dois domínios existentes são ampliados (documentos 86 a 88, aprovados por Alberto em 20/10/2026). As demais alterações aparecem nas próprias entidades, com a nota "Revisão 17".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| natureza_aliquota | novo | efetiva; teste | D-N291 e D-N292 (documento 87) |
| modo_composicao_noturna | novo; removido na revisão 19 | composto; soma (domínio retirado: a hora extra noturna é só o cálculo composto, D-N335, Q87-27) | D-N297 (documento 87) |
| hipotese_legal_temporario | novo | substituicao_transitoria (1); demanda_complementar (2) (hipLeg do S-2200; a lista cresce por nota técnica) | D-N305 (documento 87) |
| plano_rpps | novo | sem_segregacao (0); fundo_capitalizacao (1); fundo_reparticao (2); mantido_tesouro (3) (tpPlanRP do S-2200; a lista cresce por nota técnica) | D-N305 (documento 87) |
| regime_previdenciario | novo | rgps (1); rpps (2); exterior (3); spsmfa (4) (tpRegPrev do S-2200 e do S-2500; o valor 4 no S-2500 está a conferir) | D-N305 e complemento (documento 87) |
| segmento_plano_referencial | novo | PJ em geral; financeiras; seguradoras e previdência aberta; TEF e SAF; imunes e isentas em geral; associação de poupança e empréstimo; previdência aberta sem fins lucrativos; previdência fechada; partidos políticos (nove segmentos da planilha de tabelas dinâmicas da ECF) | D-N321 (documento 88) |
| indicador_perfil_ecf | ampliado, de 9 para 28 valores | administra_fundos_clubes (IND_ADM_FUN_CLU); participa_consorcio (IND_PART_CONS); operacao_exterior (IND_OP_EXT); operacao_vinculada_ou_favorecida (IND_OP_VINC); pj_enquadrada_in_rfb_1312 (IND_PJ_ENQUAD); participacao_exterior (IND_PART_EXT); atividade_rural (IND_ATIV_RURAL); lucro_exploracao (IND_LUC_EXP); isencao_reducao (IND_RED_ISEN); finor_finam (IND_FIN); equivalencia_patrimonial (IND_PART_COLIG); recebimento_exterior (IND_REC_EXT); ativo_exterior_acima_limite (IND_ATIV_EXT); pagamento_exterior (IND_PGTO_EXT); comercio_eletronico_ti (IND_E-COM_TI); royalties_recebidos (IND_ROY_REC); royalties_pagos (IND_ROY_PAG); rendimento_servico_exterior (IND_REND_SERV); pagamento_remessa_exterior (IND_PGTO_REM); inovacao_tecnologica (IND_INOV_TEC); capacitacao_informatica (IND_CAP_INF); habilitacao_beneficio_fiscal (IND_PJ_HAB); polo_industrial_manaus (IND_POLO_AM); zpe (IND_ZON_EXP); area_livre_comercio (IND_AREA_COM); grupo_multinacional (IND_PAIS_A_PAIS); derex (IND_DEREX); possui_cebas (POSSUI_CEBAS) (um por indicador de sim ou não do registro 0020 do leiaute 12; saem pagamento_recebimento_exterior e operacao_parte_relacionada, que passa a operacao_vinculada_ou_favorecida; os nomes dos 20 valores novos seguem o nome do campo do manual, entre parênteses) | D-N307 e D-N308 (documento 88) |
| parametro_ecf | ampliado | limite_ativo_exterior; limiar_receita_grupo_pais_a_pais; limite_cartao_exterior_anual (novo) | D-N310 (documento 88) |



30\. Anexo --- Alterações da revisão 18 (documento 91)

Revisão 18 do dicionário: dois domínios novos entram em Cad_Classe_Sistema.Dominio (documento 91, D-N329 e D-N331, aprovados por Alberto em 20/10/2026). As demais alterações aparecem nas próprias entidades, com a nota "Revisão 18".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| forma_tributacao_ecf | novo | lucro_real (1); lucro_real_arbitrado (2); presumido_real (3); presumido_real_arbitrado (4); lucro_presumido (5); lucro_arbitrado (6); presumido_arbitrado (7); imune_irpj (8); isenta_irpj (9); tef (10) (FORMA_TRIB do registro 0010 do leiaute 12; a lista cresce por leiaute, como o TEF) | D-N329 (documento 91) |
| tipo_entidade_imune_ecf | novo | assistencia_social (01); educacional (02); sindicato_trabalhadores (03); associacao_civil (04); cultural (05); previdencia_fechada (06); filantropica (07); sindicato (08); recreativa (09); cientifica (10); associacao_poupanca_emprestimo (11); previdencia_aberta_sem_fins (12); fifa_e_relacionadas (13); cio_e_relacionadas (14); partido_politico (15); outras (99) (TIP_ENT do registro 0010; a lista cresce por leiaute) | D-N331 (documento 91) |



31\. Anexo --- Alterações da revisão 19 (documento 90)

Revisão 19 do dicionário: cinco domínios novos entram em Cad_Classe_Sistema.Dominio e um sai (documento 90, aprovado por Alberto em 21/10/2026). As demais alterações aparecem nas próprias entidades, com a nota "Revisão 19".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| tipo_lista_legal | novo | repetro; gnl; reporto; bem_capital_art196; bem_capital_art197; imposto_seletivo; ipi (domínio aberto); zfm_alc_bens_excluidos (revisão 34, documento 158; lista de NCM do contador, Q158-C9) | D-N269 e D-N295 (documento 90) |
| beneficio_zfm_alc | novo (revisão 34) | aliquota_zero_venda_para_area; aliquota_zero_intermediario_entre_industrias; aliquota_zero_venda_dentro_da_area; suspensao_importacao_industria; credito_presumido_importacao_revenda; incidencia_ibs_entrada_area; credito_presumido_aquisicao_origem_nacional; credito_presumido_intermediario_local; credito_presumido_producao_ibs; credito_presumido_producao_cbs | documento 158, D-N478 |
| natureza_subconta_ecd | novo (revisão 34) | 25 naturezas da tabela do I053: 2, 3, 10, 11, 12, 60, 65, 70, 71, 72, 73, 75, 76, 77, 78, 80, 81, 82, 84, 85, 86, 90, 91, 92, 93 (domínio aberto) | documento 184, D-N496 e D-N498 |
| relacionamento_ecd | novo (revisão 34) | 11 códigos do 0180: 01 matriz no exterior; 02 filial no exterior; 03 coligada; 04 controladora; 05 controlada; 06 subsidiária integral; 07 controlada em conjunto; 08 entidade de propósito específico; 09 participante do conglomerado; 10 vinculada (art. 23 da lei 9.430); 11 localizada em país de tributação favorecida (art. 24 da lei 9.430) (domínio aberto) | documento 184, D-N496 e D-N498 |
| tipo_documento_ecd | novo (revisão 34) | 001 demonstração do resultado abrangente; 002 demonstração dos fluxos de caixa; 003 demonstração do valor adicionado; 010 notas explicativas; 011 relatório da administração; 012 parecer dos auditores; 099 outros (J800; domínio aberto) | documento 183, D-N495 |
| motivo_substituicao_ecd | novo (revisão 34) | 001 mudanças de saldos das contas que não podem ser realizadas por meio de lançamentos extemporâneos; 002 alteração de assinatura; 003 alteração de demonstrações contábeis; 004 alteração da forma de escrituração contábil; 005 alteração do número do livro; 099 outros (J801; domínio aberto) | documento 183, D-N495 |
| plano_referencial_ecd | novo (revisão 34) | 1 pj em geral - lucro real; 2 pj em geral - lucro presumido; 3 financeiras - lucro real; 4 seguradoras - lucro real; 5 imunes e isentas em geral; 6 imunes e isentas - financeiras; 7 imunes e isentas - seguradoras; 8 entidades fechadas de previdência complementar; 9 partidos políticos; 10 financeiras - lucro presumido (COD_PLAN_REF do 0000; domínio aberto) | documento 183, D-N495 |
| motivo_suspensao_cnpj | novo (revisão 35) | 24 motivos do Anexo I da IN RFB 2.333/2026: I omissão da identificação do representante (art. 6º da IN 2.119); II cPF do representante inexistente ou cancelado, titular falecido, nulo ou suspenso; III omissão do Quadro de Sócios e Administradores (QSA); IV divergência entre o QSA e o quadro do órgão de registro (entidades do Anexo V); V cPF de integrante do QSA (pessoa física) inexistente, cancelado, nulo ou suspenso; VI cNPJ de integrante do QSA (pessoa jurídica) suspenso, inapto, baixado ou nulo; VII omissão do ente federativo responsável (administração pública); VIII omissão da atividade econômica; IX divergência entre a atividade econômica informada e a constatada; X atividade sem autorização do órgão competente; XI omissão, total ou parcial, de endereço; XII omissão do capital social ou erro na somatória (entidades obrigadas a informar); XIII suspensão do registro ou de ato alterador no órgão de registro; XIV cPF do titular da empresa individual como titular falecido, sem a situação especial de inventário; XV informações cadastrais inválidas, para burlar ou dificultar a localização ou o contato; XVI, a termo no nome empresarial ou nome fantasia em desacordo com as normas do DREI; XVI, b termo que reproduz ou imita nome ou sigla de tributo, órgão ou entidade pública, ou marca notoriamente conhecida; XVI, c termo com caracteres inespecíficos, fragmentação ou substituições alfanuméricas que impedem a identificação; XVI, d termo que indica incompatibilidade manifesta e relevante com o tipo societário; XVII e-mail que remete ao nome empresarial ou fantasia de outra entidade; XVIII incompatibilidade manifesta e relevante entre o CNAE e a natureza jurídica, finalidade, nome ou título do estabelecimento; XIX uso, sem autorização, de endereço ou telefone de terceiro; XX incompatibilidade entre a capacidade econômica de integrante do QSA e sua participação no capital; XXI informação cadastral manifestamente falsa, inconsistente ou contraditória com os documentos constitutivos (domínio aberto; vigência a partir de 10/07/2026) | documento 190, D-N513 |
| ecf_situacao_inicio_periodo | novo (revisão 35) | 0 regular (início no primeiro dia do ano); 1 abertura (início de atividades no ano-calendário); 2 resultante de fusão ou cisão total; 3 resultante de mudança de qualificação da pessoa jurídica; 4 início de obrigatoriedade no curso do ano-calendário (exclusão do Simples); 5 resultante de desenquadramento como imune ou isenta do IRPJ; 6 realizou incorporação ou remanescente de cisão parcial; 7 retorno às atividades de empresas inativas; 8 alteração do sócio ostensivo (0000, campo 6; domínio aberto) | documento 192, D-N519 |
| ecf_situacao_especial | novo (revisão 35) | 0 normal; 1 extinção; 2 fusão; 3 incorporação (incorporada); 4 incorporação (incorporadora); 5 cisão total; 6 cisão parcial; 7 mudança de qualificação da pessoa jurídica; 8 desenquadramento de imune ou isenta; 9 inclusão no Simples Nacional (0000, campo 7; domínio aberto) | documento 192, D-N519 |
| ecf_evento_scp | novo (revisão 35) | 0 normal; 1 alteração do sócio ostensivo (0000, campo 16; domínio aberto) | documento 192, D-N519 |
| situacao_cadastral_cnpj | carga (revisão 35) | ativa; suspensa; inapta; baixada; nula (art. 9º da IN RFB 2.119/2022; provisória) | documento 189, D-N513 |
| tipo_regime_especial_federal | ampliado (revisão 35) | ipi_pj_preponderantemente_exportadora; ipi_informacao_preponderante | documento 189, D-N513 |
| situacao_suspensao_regime_especial | ampliado (revisão 35) | extinta_exportacao; extinta_venda_mercado_interno; extinta_sinistro (IN RFB 2.324/2026, art. 18) | documento 189, D-N513 |
| tipo_lista_legal | ampliado (revisão 35) | autopecas_lei_10485 (Anexos I e II da Lei 10.485/2002: 51 + 15 linhas provisórias, vigência inicial 01/11/2002; IPI e PIS/Cofins) | documento 190, D-N513 |
| modulo_fiscal_opcional | ampliado (revisão 35) | ipi_suspensao; ipi_apuracao (liga e desliga a partir de uma data) | documento 191, D-N515 |
| motivo_exclusao_programa | ampliado (revisão 35) | plano_trabalho_nao_cumprido; inconformidade_tributaria_nao_corrigida; falha_governanca_nao_corrigida; uso_indevido_selo | documento 191, D-N515 |
| origem_parcelamento_tributario | ampliado (revisão 35) | plano_regularizacao_confia | documento 191, D-N515 |
| parametro_ecf | ampliado (revisão 35) | limite_moeda_exterior_anual (R$ 120.000 por ano; mesma carga de partida do cartão, provisória) | D-N507 |
| classificacao_programa_conformidade | carga (revisão 35) | sintonia_a_mais; sintonia_a; sintonia_b; sintonia_c; sintonia_d (art. 8º da IN RFB 2.316/2026; Confia e OEA seguem sem carga) | documento 187, D-N500 |
| instituto_beneficio_ibs_cbs | novo (revisão 36) | reducao_a_zero; suspensao_com_conversao; isencao; diferimento; reducao_de_aliquota_distinta (ordem do art. 7º-A, I a V; domínio aberto) | documento 159, D-N525 |
| motivo_ineficacia_consulta | novo (revisão 36) | dados_inexatos; fato_nao_descrito_exato; protelatoria; exigencia_formal_nao_suprida; inconstitucionalidade_negativa; consulta_apos_procedimento (art. 323-D, parágrafo único, I a VI; domínio aberto) | documento 159, D-N525 |
| tipo_beneficio_programa_conformidade | novo (revisão 36) | prazo_ampliado_ob_acessoria; prioridade_ressarcimento; reducao_penalidade; analise_prioritaria_consulta; menos_exigencia_documental; flex_valor_mercado_parte_rel; outro_por_regulamento (art. 471-C; domínio aberto) | documento 159, D-N525 |
| tipo_penalidade_ibs_cbs | novo (revisão 36) | 29 penalidades: oficio_75_tributo_nao_pago; oficio_75_credito_indevido; oficio_50_declaracao_correta; oficio_100_sonegacao_fraude; oficio_150_reincidente; inscricao_cadastro_nao_feita; domicilio_nao_atualizado; estabelecimento_nao_comunicado; arquivo_atraso_sem_intimacao; arquivo_atraso_com_intimacao; software_fiscal_irregular_uso; software_fiscal_irregular; medicao_volume_irregular; inutilizacao_nao_comunicada; confirmacao_operacao_omitida; embaraco_fiscalizacao; bem_sem_documento_fiscal; documento_usado_mais_de_1_vez; documento_nao_idoneo; documento_falsificado_extravio; credito_indevido_nao_estornado; documento_entrada_nao_emitido; cancelamento_apos_fato_gerador; cancelamento_apos_prazo; dpec_valor_divergente; info_comercio_exterior_omitida; dispositivo_seguranca_violado; controle_zfm_alc_descumprido; instalacao_zfm_sem_requisito (arts. 341-F e 341-G; domínio aberto) | documentos 159 e 196, D-N525 e D-N526 |
| hipotese_reducao_multa | novo (revisão 36) | pagamento_ate_impugnacao; parcelamento_ate_impugnacao; pagamento_apos_impugnacao; parcelamento_apos_impugnacao (art. 341-H, I a IV; domínio aberto) | documento 159, D-N525 |
| hipotese_fato_gerador_is | novo (revisão 36) | primeiro_fornecimento; arrematacao_leilao; transferencia_nao_onerosa; incorporacao_ativo_imobilizado; extracao_bem_mineral; consumo_pelo_fabricante; fornecimento_ou_pagto_servico; importacao (art. 412, I a VIII; domínio aberto) | documento 196, D-N526 |
| tipo_contribuinte_is | novo (revisão 36) | fabricante; importador; arrematante; produtor_extrativista; fornecedor_servico (art. 424; domínio aberto) | documento 196, D-N526 |
| tipo_base_calculo_is | novo (revisão 36) | valor_venda; valor_arremate; valor_referencia; valor_contabil_incorporacao; receita_propria_entidade; valor_mercado; valor_aduaneiro_mais_ii (arts. 414 e 434, § 2º; domínio aberto) | documento 196, D-N526 |
| grupo_produto_is | novo (revisão 36) | veiculo; embarcacao_aeronave; fumigeno; bebida_alcoolica; bebida_acucarada; bem_mineral; concurso_prognostico_fantasy (art. 409, § 1º, I a VII; vem do NCM, ou da NBS nos serviços; domínio aberto) | documento 196, D-N526 |
| programa_conformidade | ampliado (revisão 36) | pnct (Programa Nacional de Conformidade Tributária, LC 214, art. 471-A, incluído pela LC 227) | documento 159, D-N525 |
| hipotese_valor_mercado | ampliado (revisão 36) | is_demais_hipoteses (art. 414, VI, da LC 214, incluído pela LC 227) | documento 196, D-N526 |
| base_regime_especifico | novo (revisão 37) | credito_cambio_tvm; securitizacao_faturizacao; arrend_oper_locacao; arrend_oper_alienacao; arrend_fin_parcelas; arrend_fin_residual; consorcio; gestao_recursos; arranjo_pagamento; antecipacao_recebivel_arranjo; programa_fidelizacao; mercado_organizado; seguro; resseguro; previdencia_complementar; capitalizacao; intermediacao_financeira; ativo_virtual; fgts; protecao_mutualista; plano_saude; plano_funerario; plano_pet (23 bases de cálculo da LC 214, arts. 182 e seguintes, e do Decreto 12.955; o arrendamento operacional e o financeiro têm duas bases cada; domínio aberto) | documento 198, D-N530 |
| tipo_relacao_dere | novo (revisão 37) | segurado; estipulante; participante_previdencia; titular_capitalizacao; subscritor_capitalizacao; distribuidor_capitalizacao; titular_plano_saude; consorciado; cotista_fundo; adquirente_servico_mercado; tomador_servico_financeiro (papéis da pessoa individualizada na DeRE; domínio aberto) | documento 198, D-N530 |
| tecnologia_propulsao_veiculo | novo (revisão 40) | eletrico; hibrido_recarregavel_flex_etanol; hibrido_completo_flex_etanol; hibrido_leve_flex_etanol; etanol; flex_fuel; hibrido_recarregavel_gasolina; hibrido_completo_gasolina; hibrido_leve_gasolina; hibrido_recarregavel_diesel; hibrido_completo_diesel; hibrido_leve_diesel; gasolina; diesel (14 valores, com a definição da ABNT NBR 16567; Decreto 12.549, Anexo II; domínio aberto) | documento 204, D-N548 |
| categoria_veiculo_eficiencia | novo (revisão 40) | veiculo_leve_passageiros; leve_comercial_cat_1; leve_comercial_cat_2; tracao_4x4_fora_de_estrada; utilitario_esportivo_compacto; utilitario_esportivo_grande; alta_performance; pesado (Anexo III do Decreto 12.549, item 1; domínio aberto) | documento 204, D-N548 |
| tipo_atividade_pd_mover | novo (revisão 40) | pesquisa_basica_dirigida; pesquisa_aplicada; desenvolvimento_experimental; projeto_estruturante; engenharia_automotiva; ativo_fixo_producao (domínio aberto) | documento 206, D-N548 |
| destinacao_autopeca_venda | novo (revisão 40) | fabricacao_veiculo_maquina; fabricacao_autopecas; reposicao_atacado_varejo; reposicao_filial_controlada; consumidor_final; exportacao; outra (Lei 10.485, art. 3º; Lei 9.826, art. 5º, § 6º; domínio aberto) | documento 209, D-N548 |
| tipo_perfil_autopecas | novo (revisão 40) | fabricante_veiculo_maquina; fabricante_autopecas; importador; atacadista; varejista; consumidor_final; filial_controlada_reposicao; fabricante_pneus_camaras (domínio aberto) | documento 209, D-N548 |
| acordo_st_icms | novo (revisão 43) | protocolo_icms_41_08; protocolo_icms_97_10; convenio_icms_142_18; legislacao_propria_uf (domínio aberto) | documento 215, D-N571 |
| metodo_calculo_st_uf | novo (revisão 43) | mva_do_protocolo; mva_da_legislacao_uf; iva_st_divulgado_pela_uf; aliquota_fixa_sobre_documento_entrada; percentual_na_antecipacao_entrada (domínio aberto) | documento 215, D-N571 |
| perfil_remetente_st | novo (revisão 43) | fabricante_indice_fidelidade; distribuicao_exclusiva_contrato; atacadista_controlado; demais (domínio aberto) | documento 215, D-N571 |
| hipotese_nao_aplicacao_st | novo (revisão 43) | destinatario_industrial; mesmo_titular_nao_varejista; destino_fabricante_veiculo_ou_autopecas; remessa_industrial_insumo; retorno_encomendante; destinatario_regime_especial_substituto; item_com_isencao_interna; escala_industrial_nao_relevante; uso_nao_automotivo (domínio aberto) | documento 215, D-N571 |
| condicao_produto_is | novo (revisão 43) | vinho_madeira_porto_xerez; aguardente_cana_nao_melaco; aguardente_melaco; bebida_refrescante_menos_8; cigarro_feito_a_mao (domínio aberto) | documento 216, D-N575 |
| metodologia_valor_referencia_is | novo (revisão 43) | percentual_preco_varejo; valor_liquido_primeira_operacao; cotacao_bolsa_ou_agencia; valor_mercado; valor_informado (domínio aberto) | documento 216, D-N575 |
| tipo_pequeno_produtor_is | novo (revisão 43) | cervejaria; vinicola; produtor_licores; destilaria; associacao_ou_cooperativa (domínio aberto) | documento 216, D-N575 |
| destinacao_gas_natural_is | novo (revisão 43) | insumo_processo_industrial; combustivel_transporte; outra (domínio aberto) | documento 216, D-N575 |
| modalidade_prognostico_is | novo (revisão 43) | modalidade_loterica; aposta_quota_fixa; sweepstake; aposta_turfe; demais_apostas; fantasy_sport (domínio aberto) | documento 216, D-N575 |
| modulo_fiscal_opcional | ampliado (revisão 44) | efd_combustivel_lmc_1300 (Bloco 1 do posto revendedor: 1300, 1310, 1320, 1350, 1360, 1370 e C171; liga no 0000.IND_COMB); efd_usina_1390 (usina de açúcar e álcool: 1390 e 1391; liga no 0000.IND_USINA); nenhum ligado por padrão | documento 218, D-N581 |
| bandeira_cartao_dfe | novo (revisão 45) | 01: Visa; 02: Mastercard; 03: American Express; 04: Sorocred; 05: Diners Club; 06: Elo; e mais 22 (lista completa na carga) (domínio aberto: o tPag da nota guarda só o código de 2 posições, e este domínio valida o campo) | documento 222, D-N588 |
| categoria_veiculo_via | novo (revisão 47) | 00: Categoria de veículos (tipo não informado na nota de origem); 01: Automóvel, caminhonete e furgão (2 eixos); 02: Caminhão leve, ônibus, caminhão-trator e furgão (2 eixos); 03: Automóvel e caminhonete com semirreboque (3 eixos); 04: Caminhão, caminhão-trator, caminhão-trator com semirreboque e ônibus (3 eixos); 05: Automóvel e caminhonete com reboque (4 eixos); 06: Caminhão com reboque e caminhão-trator com semirreboque (4 eixos); 07: Caminhão com reboque e caminhão-trator com semirreboque (5 eixos); 08: Caminhão com reboque e caminhão-trator com semirreboque (6 eixos); 09: Caminhão com reboque e caminhão-trator com semirreboque (7 eixos); 10: Caminhão com reboque e caminhão-trator com semirreboque (8 eixos); 11: Motocicletas, motonetas e bicicletas motorizadas; 12: Veículo com gratuidade; 99: Cobrança especial (domínio aberto: categVeic da NFS-e Via) | documento 227, D-N595 |
| modalidade_passagem_via | novo (revisão 47) | 1: Fluxo livre; 2: Manual; 3: Automático; 4: Semiautomático; 5: Outros (domínio aberto: modPassagem) | documento 227, D-N595 |
| modalidade_pagamento_via | novo (revisão 47) | 1: Débito (ou Pix, texto da NT 010); 2: Crédito; 3: Dinheiro; 4: Eletrônico; 5: Pagamento posterior; 6: Sem cobrança (domínio aberto: modPagamento; o valor 6 veio com a NT 010) | documento 227, D-N595 |
| descricao_estoque_abertura_cbs | novo (revisão 49) | 1: Descrição 1 da tabela da NT 13/2026 (texto a conferir no anexo da NT); 2: Descrição 2 da tabela da NT 13/2026 (texto a conferir); 21: Descrição 21 da tabela da NT 13/2026 (texto a conferir); 3: Descrição 3 da tabela da NT 13/2026 (texto a conferir); 4: Descrição 4 da tabela da NT 13/2026 (texto a conferir); 41: Descrição 41 da tabela da NT 13/2026 (texto a conferir); 5: Descrição 5 da tabela da NT 13/2026 (texto a conferir); 6: Descrição 6 da tabela da NT 13/2026 (texto a conferir); 7: Motocicletas (art. 43 da MP 2.158-35, no anexo da NT; o texto do F150 diz "máquinas e implementos agrícolas": C361 ao contador); 8: Descrição 8 da tabela da NT 13/2026 (texto a conferir) (domínio aberto, provisório: tabela de descrição do estoque da NT 13/2026, campo 13 do F150; as descrições dos códigos estão por conferir no anexo da NT, e o código 7 diverge do texto do F150: C361) | documento 226, D-N600 |
| tipo_movimento_remessa_bancaria | novo (revisão 56) | entrada_titulo; pedido_baixa; concessao_abatimento; cancelamento_abatimento; alteracao_vencimento; concessao_desconto; cancelamento_desconto; protestar; sustar_protesto_manter_carteira; transferencia_carteira; alteracao_seu_numero; cancelar_protesto; nao_protestar (domínio aberto: os comandos de cobrança da remessa, pelo campo de comando do CNAB do Santander V2.7; cada driver traduz o comando padrão para o código do banco, e o comando próprio de um banco entra como valor novo) | documento 250, D-N639 a D-N658 |
| motivo_baixa_titulo_bancario | novo (revisão 56) | pagamento; pagamento_em_cartorio; cancelamento_pelo_beneficiario; cancelamento_pelo_pagador; decurso_de_prazo; baixa_pelo_banco; baixa_por_protesto; transferencia_para_desconto; outro (domínio aberto: só `pagamento` e `pagamento_em_cartorio` baixam o título; os outros encerram a cobrança e mantêm o título em aberto para tratamento: R107) | documento 250, D-N639 a D-N658 |
| tipo_lista_legal | ampliado (revisão 51) | autopecas_nao_produzidas (Ex-tarifários da lista oficial do MDIC: 11.456 linhas provisórias, Anexo I e II, vigência pela entrada em vigor da resolução); sem_similar_nacional_senado13 (7.188 linhas do Anexo Único da Res. Gecex 553/2024 na versão da Res. Gecex 822/2025, vigor 01/02/2026, e o 7502.10.10 do art. 3º; provisória; revisão 52) (domínio aberto) | documentos 235 e 236, D-N608 e D-N611 |
| tipo_operacao_equiparada | novo | brinde; bonificacao; doacao; amostra_gratis; retirada_socio; parte_relacionada | D-N285 a D-N290 (documento 90) |
| efeito_credito_operacao | novo | nenhum; estorno; anulacao_opcional | D-N285 a D-N290 (documento 90) |
| criterio_base_operacao | novo | valor_mercado; preco_aquisicao | D-N285 a D-N290 (documento 90) |
| categoria_credito_presumido | novo | produtor_rural; residuos; bens_usados; transportador_autonomo (domínio aberto) | D-N334 (Q90-1) |
| modo_composicao_noturna | removido | composto; soma (retirado: só vale o cálculo composto) | D-N335 (Q87-27) |



32\. Anexo --- Alterações da revisão 20 (documento 96)

Revisão 20 do dicionário: respostas de Alberto de 22/10/2026 ao documento 96 que tinham lista de campos vista por ele. As alterações aparecem nas próprias entidades, com a nota "Revisão 20".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| tipo_lancamento_contabil | alterado (três valores) | normal; encerramento; extemporaneo | D-N343 (Q96-13 e Q96-14) |

Regra do sufixo Com_Sinal (D-N326 e D-N344): o campo do ERP na ECF que admite valor positivo e negativo leva o sufixo Com_Sinal; o campo que tem indicador de natureza (D/C, CR/DB, PF/BC) leva valor absoluto e não leva sufixo. O nome do campo no leiaute da ECF fica como o manual traz. Campos que ganharam o sufixo na revisão 20: Mov_Lalur_Lancamento_Parte_A.Valor_Com_Sinal e Mov_Apuracao_Irpj_Csll_Item.Base_Calculo_Com_Sinal.



33\. Anexo --- Alterações da revisão 22 (documentos 111 e 112)

Revisão 22 do dicionário: um domínio novo entra em Cad_Classe_Sistema.Dominio (documento 111, aprovado por Alberto em 26/10/2026) e a série de cotação ganha dois campos (documento 112). As demais alterações aparecem nas próprias entidades, com a nota "Revisão 22".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| bloco_destino_baixa | novo | y520 (domínio aberto: um bloco novo é uma linha nova) | D-N352 (documento 111, Q111-14) |



34\. Anexo --- Alterações da revisão 24 (documentos 93 e 119)

Revisão 24 do dicionário: um domínio novo entra em Cad_Classe_Sistema.Dominio (documento 93, aprovado por Alberto em 22/10/2026) e a cotação da série passa a ter 8 casas decimais (documento 119). As demais alterações aparecem nas próprias entidades, com a nota "Revisão 24".

| **Domínio** | **Ação** | **Valores** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| indicador_aliquota_csll_ecf | novo | 1 (9%), 3 (20%), 4 (15%), 7 (9% e 12%), 8 (15% e 17,5%); domínio fechado, código novo da Receita é linha nova | D-N365 (documento 93, Q93-5) |



35\. Anexo --- Entidades novas e domínios da revisão 25 (documentos 123 e 129)

Revisão 25 do dicionário: a área de inconsistências e os dois domínios novos de Cad_Classe_Sistema (forma_origem_baixa e processo_automatico), com as respostas de Alberto de 27/10/2026.

35.1. Área de inconsistências (documento 123)

Mov_Processo_Inconsistencia

A área de inconsistências, transversal (D-N367 e D-N368; documento 123, Q113-11, respondida por Alberto em 27/10/2026, sobre a Q113-10 de 26/10/2026): todo processo que roda sozinho precisa de uma área em que o usuário veja o que deu errado ou ficou pendente, corrija e dê andamento ao processo. Antes só existia a tela de consistência do retorno bancário, que é uma consulta sobre o item, sem entidade; a carga da cotação, a geração do Y520 ou uma importação que falhava não deixavam registro. A tela de consistência do retorno **continua como está** e a área mostra as duas. Exemplos de entrada: a forma sem de-para (Q113-7), a cotação que falta no fechamento (Q112-6) e o retorno de ordem ao exterior sem a taxa (Q107). Sem vigência (é um fato). A inconsistência está **aberta** enquanto Data_Tratamento estiver vazia (status derivado, como no resto do dicionário). Sem unicidade: o mesmo processo pode parar mais de uma vez no mesmo registro.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Inconsistencia** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa do processo. |
| **ID_Filial** | *referência (Cad_Filial), opcional* | A filial, quando o processo é por filial. |
| **ID_Processo** | *referência (Cad_Classe_Sistema, domínio = processo_automatico)* | Qual processo parou. Domínio aberto: novo processo é linha nova. |
| **Tipo_Registro** | *enumeração {erro, pendencia}* | erro: o processo falhou; pendencia: ficou esperando uma informação ou decisão (por exemplo, a taxa que falta). |
| **Descricao** | *texto* | O que aconteceu, em linguagem do usuário. |
| **Origem_Tipo** | *código (60), opcional* | O nome da entidade do registro que parou (por exemplo, Mov_Titulo_Baixa), como texto, no mesmo sentido da referência genérica das outras entidades do dicionário. Texto, e não enumeração fechada, porque a área é transversal a todos os módulos. |
| **ID_Origem** | *identificador do registro de origem, opcional* | O identificador do registro que parou, conforme Origem_Tipo. |
| **Data_Hora_Ocorrencia** | *data/hora* | Quando o processo parou. |
| **Data_Tratamento** | *data, opcional* | Quando o usuário tratou. Vazia = aberta. |
| **ID_Participante_Tratamento** | *referência (Cad_Participante), opcional* | Quem tratou, no mesmo padrão de Mov_Retorno_Bancario_Item. |
| **Tipo_Tratamento** | *enumeração {corrigido_e_reprocessado, descartado}, opcional* | O que foi feito: corrigido e reprocessado, ou descartado. |
| **Observacao_Tratamento** | *texto, opcional* | Motivo ou observação do tratamento. |

**Domínios novos de `Cad_Classe_Sistema.Dominio`**

| **Domínio** | **Ação** | **Valores de partida (a confirmar na implantação)** | **Origem** |
|--------------------|------------|----------------------------------------|----------|
| forma_origem_baixa | novo, aberto | pagar: credito_em_conta, doc, ted, pix, cartao_salario, boleto, tributo_codigo_barras, transferencia_internacional; receber: boleto, pix, ted, doc, cartao, dinheiro, cheque | Documento 123, Q113-5 |
| processo_automatico | novo, aberto | carga_cotacao, geracao_y520, importacao_arquivo, fechamento_mensal (proposta minha; cada processo que rode sozinho e possa parar entra como linha nova) | Documento 123, Q113-11 |



36\. Anexo --- Entidades novas da revisão 31 (combustíveis: regime específico, alíquota por unidade e programas de apoio) e cargas de partida

Revisão 31 do dicionário (consolidação de 04/11/2026, só com o que Alberto aprovou): 8 entidades novas neste módulo (113 campos declarados nas tabelas; o dicionário acrescenta as colunas de vigência e de versão nas entidades com vigência). As entidades são de Motores Transversais porque o catálogo do regime, a alíquota e os programas valem para qualquer empresa e para a apuração; as da ponta de quem recebe o apoio (66 campos) ficam desenhadas e fora do dicionário, pela regra de que só entra a entidade de quem recebe o benefício quando há cliente (D-N68; Q173-8). Em todo o dicionário a revisão traz 27 entidades novas (350 campos declarados) e 62 campos novos em 28 entidades existentes (33 entidades existentes alteradas ao todo, contando as de só mudança de tipo, de descrição ou de valores de enumeração). Fica de fora o documento 172 (tabelas do validador da EFD-ICMS/IPI, Q172-5 a Q172-10 sem resposta).

36.1. Combustíveis: regime específico, alíquota por unidade, autorização da ANP e programas de apoio (documentos 170 e 173)

Cad_Combustivel_Regime

Revisão 31 (documento 170, Q170-1, "Sim para Todos" de Alberto em 04/11/2026; D-N470 e D-N471): o catálogo dos combustíveis do regime específico (LC 214, art. 172; Decreto 12.955, art. 259): onze linhas de carga provisória (incisos I a XI), o XII por cadastro, e o início de 01/01/2033 nos incisos IX a XI com Origem_Regra = decreto (Decreto, art. 259, § 4º). Decide também se a faixa de 40% a 90% dos biocombustíveis se aplica (Origem_Combustivel).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Combustivel_Regime** | *identificador* | --- |
| **ID_Combustivel_Regime_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Combustivel_Regime_Versao). ID_Combustivel_Regime é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (até 30) --- identidade* | Por exemplo GASOLINA, OLEO_DIESEL, EAC, EHC, B100, GLP, QAV, OLEO_COMBUSTIVEL, GAS_NATURAL_PROCESSADO, BIOMETANO, GNV. |
| **Descricao** | *texto* | O nome do combustível como o art. 259 o escreve. |
| **Inciso_Art_259** | *código (até 4)* | O inciso do art. 259 do Decreto (I a XII); o mesmo do art. 172 da LC. |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | A unidade da base de cálculo: litro, quilograma ou metro cúbico (Decreto, art. 260, § 3º). O documento fiscal sai com ela (art. 261, § 2º). |
| **Origem_Combustivel** | *enumeração {fossil, biocombustivel}* | Decide se a faixa de 40% a 90% se aplica. |
| **ID_Combustivel_Fossil_Comparado** | *referência (Cad_Combustivel_Regime), opcional* | Só no biocombustível: o fóssil com que se compara (EAC com a gasolina, EHC com a gasolina e B100 com o diesel; Decreto, art. 472, parágrafo único, I). |
| **Percentual_Minimo_Sobre_Fossil** | *número, opcional* | 40 nos biocombustíveis (LC, art. 175, § 1º; Decreto, art. 476). |
| **Percentual_Maximo_Sobre_Fossil** | *número, opcional* | 90 nos biocombustíveis. |
| **Fator_Equivalencia_Energetica** | *número, opcional* | O fator de equivalência energética contra o fóssil comparado (LC, art. 175, § 2º, I). Vazio até o ato dizer qual; sem ele o ERP não confere a faixa (Q170-C2). |
| **Inicio_Regime** | *data* | Quando o regime específico passa a valer para o combustível: 01/01/2027 nos oito primeiros e 01/01/2033 no gás natural processado, no biometano e no GNV (Decreto, art. 259, § 4º). |
| **Origem_Regra** | *enumeração {lei, decreto, ato_conjunto}* | decreto no início de 2033 (a LC, art. 172, § 3º, só permite adiar por ato conjunto do CGIBS e do Poder Executivo). |
| **Fundamento_Legal** | *texto* | LC, art. 172 e Decreto, art. 259. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Combustivel_Produto_Vinculo

Revisão 31 (documento 170, Q170-2, "Sim para Todos" de Alberto em 04/11/2026; D-N470 e D-N471): o vínculo do combustível do regime com o produto da ANP (Cad_Produto_Anp) e a NCM, com vigência. Carga vazia até a tabela da ANP e o contador (Q170-C4).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Combustivel_Produto_Vinculo** | *identificador* | --- |
| **ID_Combustivel_Produto_Vinculo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Combustivel_Produto_Vinculo_Versao). ID_Combustivel_Produto_Vinculo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Combustivel_Regime** | *referência (Cad_Combustivel_Regime) --- identidade* | O combustível do regime. |
| **ID_Produto_Anp** | *referência (Cad_Produto_Anp), opcional --- identidade* | O produto da ANP (COD_COMB). Pelo menos um entre este e a NCM. |
| **ID_Classificacao_Mercadoria** | *referência (Cad_Classificacao_Mercadoria), opcional --- identidade* | A NCM, de qualquer nível (vale para os descendentes). |
| **Observacao** | *texto, opcional* | --- |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Aliquota_Combustivel

Revisão 31 (documento 170, Q170-3, "Sim para Todos" de Alberto em 04/11/2026; D-N470 e D-N471): a alíquota específica por unidade (reais por litro, quilograma ou metro cúbico) por combustível, tributo e ente, com vigência, os avisos de noventena, de janela sem linha e da faixa dos biocombustíveis. Carga provisória de 8 linhas de CBS da Portaria MF 3.074/2026 (vigência 08/01/2027, fonte secundária), sem linha de IBS (Q170-4). Revisão 31 (documento 173): ganha Carater_Vigencia e ID_Combustivel_Programa_Apoio, para a tributação temporária por programa.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Aliquota_Combustivel** | *identificador* | --- |
| **ID_Aliquota_Combustivel_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Aliquota_Combustivel_Versao). ID_Aliquota_Combustivel é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Combustivel_Regime** | *referência (Cad_Combustivel_Regime) --- identidade* | O combustível. |
| **ID_Imposto** | *referência (Cad_Imposto) --- identidade* | CBS ou IBS. |
| **Ente_Competente** | *enumeração {uniao, estado, municipio} --- identidade* | uniao na CBS; no IBS, as partes estadual e municipal, distribuídas pelas alíquotas de referência (LC, art. 174, § 10). |
| **Valor_Aliquota_Por_Unidade** | *número* | Reais por unidade de medida do combustível, com quatro casas (a mesma precisão do adRem do leiaute). |
| **ID_Natureza_Aliquota** | *referência (Cad_Classe_Sistema, domínio = natureza_aliquota)* | Efetiva ou de teste, como em Cad_Aliquota. |
| **Ressalva_Aplicacao** | *enumeração {nenhuma, exceto_glp_uso_domestico_ate_13kg, exceto_biodiesel_agricultura_familiar}* | O que a portaria deixa de fora da alíquota da linha. O que fica de fora não tem alíquota aqui: o Motor decide pelo cClassTrib (Q170-C3). |
| **Ato_Divulgacao** | *texto* | O ato que divulga a alíquota, por exemplo "Portaria MF nº 3.074, de 09/10/2026". |
| **Data_Publicacao** | *data* | A publicação do ato. A majoração só vale depois da anterioridade nonagesimal (LC, art. 174, II): se Vigencia_Inicio fica antes do 91º dia da publicação, o ERP avisa; não bloqueia. |
| **Origem_Valor** | *enumeração {ato_ministro, ato_cgibs, calculo_provisorio}* | Quem fixou o valor. calculo_provisorio é para a linha que o usuário preenche antes do ato. |
| **Fundamento_Legal** | *texto* | LC, arts. 174 e 175; Decreto, arts. 471 a 478. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Carater_Vigencia** | *enumeração {permanente, temporario}* | temporario quando a linha vale por um período curto fixado por ato (alíquota zerada ou reduzida por prazo). Serve ao aviso de "vence em N dias" e à leitura do período no relatório; o efeito na conta é só o valor e a vigência da linha. |
| **ID_Combustivel_Programa_Apoio** | *referência (Cad_Combustivel_Programa_Apoio), opcional* | O programa que motivou a linha temporária (por exemplo, a redução do tipo reducao_temporaria_de_tributo). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Combustivel_Programa_Apoio

Revisão 31 (documento 173, Q173-5, "sim" de Alberto em 04/11/2026; D-N473 a D-N476): o cabeçalho do programa de apoio aos combustíveis (subvenção por valor fixo, por preço de referência, equivalente a tributo, ou redução temporária de tributo), com o ato, o órgão pagador, os prazos de aviso, de declaração e de pagamento, o teto, o texto do destaque na NF-e e a regra de alteração do valor. O ERP só registra: não conhece o acumulado da União nem calcula a conta gráfica da ANP. Carga provisória de 7 programas, só de texto oficial.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Combustivel_Programa_Apoio** | *identificador* | --- |
| **ID_Combustivel_Programa_Apoio_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Combustivel_Programa_Apoio_Versao). ID_Combustivel_Programa_Apoio é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (até 30) --- identidade* | O programa pelo ato que o criou, por exemplo SUBVENCAO-DIESEL-MP-1363. |
| **Descricao** | *texto* | O nome do programa. |
| **Tipo_Apoio** | *enumeração {subvencao_valor_fixo_por_unidade, subvencao_por_preco_de_referencia, subvencao_equivalente_a_tributo, reducao_temporaria_de_tributo}* | subvencao_valor_fixo_por_unidade: o ERP multiplica a quantidade vendida pelo valor por unidade (MP 1.363, MP 1.391 e o etanol do Decreto 13.119). subvencao_por_preco_de_referencia: mecânica de preço de referência (PR), preço de comercialização (PC) e conta gráfica da ANP (MP 1.340, MP 1.349 e GLP): o ERP NÃO calcula a subvenção do item, registra o que a ANP apura e Valor_Por_Unidade é o limite diário de crédito. subvencao_equivalente_a_tributo: a MP 1.358, subvenção equivalente ao PIS, Cofins e Cide deduzidos do preço (Cad_Combustivel_Programa_Tributo_Equivalente). reducao_temporaria_de_tributo: zera ou reduz a alíquota por prazo; não gera pagamento e vive em Cad_Aliquota_Combustivel. |
| **Ato_Instituidor** | *texto* | A medida provisória, o decreto ou a portaria que criou o programa. |
| **Orgao_Pagador** | *texto, opcional* | Quem paga ao beneficiário (a ANP, nos programas lidos). |
| **Exige_Adesao** | *booleano* | Verdadeiro quando o beneficiário precisa aderir por termo (MP 1.363, art. 3º: adesão e desistência voluntárias). |
| **Exige_Desconto_No_Preco** | *booleano* | Verdadeiro quando o beneficiário precisa repassar o valor exato da subvenção como desconto no preço de venda (MP 1.363, art. 2º). |
| **Exige_Destaque_Na_Nota** | *booleano* | Verdadeiro quando o desconto deve aparecer destacado na NF-e (MP 1.363, art. 2º; Decreto 12.995, art. 5º, II). Onde o destaque vai, e com que frase, estão em Campo_Nota_Destaque e Texto_Modelo_Destaque. |
| **Veda_Cumulacao_Com_Outros_Programas** | *booleano* | Verdadeiro quando quem participa de outro programa precisa sair dele para aderir (MP 1.363, art. 5º). O ERP só registra; o aviso lê as adesões ativas. |
| **Prazo_Pagamento_Dias** | *número, opcional* | Prazo do pagamento da ANP, lido com Unidade_Prazo_Pagamento: 30 dias corridos nas MPs 1.358 e 1.363 e no etanol. Parâmetro: o ERP calcula a data prevista e avisa o atraso; não guarda a data. Vazio quando o pagamento é no último dia útil do mês seguinte (MP 1.340 e MP 1.349). |
| **Aviso_Previo_Alteracao_Dias** | *número, opcional* | Dias de aviso prévio exigidos para o Ministro mudar o valor: 15 (MP 1.363), 10 (MP 1.391, sem aviso no primeiro período) ou 5 (etanol, comunicação aos habilitados). Vazio nos programas cujo texto não fixa aviso. Quando o valor novo começa antes disso, o ERP avisa; não bloqueia. |
| **Limite_Total_Valor** | *número, opcional* | O teto de pagamentos acumulados do programa: R$ 10.000.000.000,00 na MP 1.340 (art. 2º), R$ 4.000.000.000,00 na MP 1.349 (art. 5º) e R$ 660.000.000,00 no GLP (Decreto 12.930, art. 19, § 1º, III, redação do 12.992). Atingido o teto, o programa acaba (MP 1.340, art. 2º, § 1º). O ERP só registra: não conhece o acumulado da União, que a ANP divulga. Mudar o teto é versão nova (o GLP foi de 330 para 660 milhões). |
| **Prazo_Declaracao_Dias_Uteis** | *número, opcional* | Dias úteis depois do fim do período em que o beneficiário entrega a declaração com preços e volumes das NF-e: 5 (Decreto 12.878, art. 9º, e Decreto 12.995, art. 7º). O ERP calcula a data com Cad_Feriado e avisa o vencimento; não guarda a data. |
| **Unidade_Prazo_Pagamento** | *enumeração {dias_corridos, dias_uteis, ultimo_dia_util_do_mes_seguinte}, opcional* | Como ler Prazo_Pagamento_Dias. ultimo_dia_util_do_mes_seguinte é o pagamento da MP 1.340 e da MP 1.349 (Decreto 12.878, art. 9º, § 2º, redação do 12.930): a ANP paga até o último dia útil do mês seguinte ao do período, desde que a declaração tenha vindo no prazo; nele Prazo_Pagamento_Dias fica vazio. |
| **Atualiza_Atraso_Pela_Selic** | *booleano, opcional* | Verdadeiro quando o atraso do pagamento é atualizado pela Selic (Decreto 12.995, art. 7º, § 5º; a restituição de valor pago a maior também, art. 9º, parágrafo único). Vazio onde o texto lido não diz. |
| **Dia_Util_Limite_Efeito_Desde_Inicio** | *número, opcional* | O dia útil do período até o qual a adesão entregue vale desde o primeiro dia dele: 5 (MP 1.340, art. 5º, § 3º; MP 1.363, art. 3º, § 3º) e 10 (MP 1.391, art. 3º, § 3º). Passado esse dia, vale a partir do dia seguinte ao da entrega. O efeito é calculado, não guardado. |
| **Campo_Nota_Destaque** | *enumeração {informacoes_complementares, nao_definido_no_ato}, opcional* | Onde a NF-e leva o destaque do desconto. informacoes_complementares na MP 1.363 (Decreto 12.995, art. 5º, II); nao_definido_no_ato onde o texto manda identificar ou indicar o valor sem dizer o campo (MP 1.340, 1.349, 1.358, 1.391 e etanol). Responde à Q171-E1 só para a MP 1.363. |
| **Texto_Modelo_Destaque** | *texto, opcional* | A frase exigida na nota, com o espaço do valor. Na MP 1.363: "Essa operação teve um desconto correspondente ao valor da subvenção de R$ [0,00]/litro de óleo diesel de uso rodoviário, nos termos do disposto na Medida Provisória nº 1.363, de 30 de maio de 2026, e no Decreto nº 12.995, de 8 de junho de 2026". O ERP compara o texto da nota com o modelo e avisa; não escreve a nota. |
| **Regra_Alteracao_Valor** | *texto, opcional* | Quando e como o Ministro muda o valor ou interrompe: "ao fim de cada período de dois meses, contado de 01/06/2026" (MP 1.363, art. 3º, § 4º); "ao fim de cada período de vigência" e "sem aviso no primeiro período" (MP 1.391, art. 2º, § 1º, II, e § 7º); "depois de 15 dias da publicação" (etanol, art. 2º, § 3º). Texto, porque a regra é prosa; o aviso em dias fica em Aviso_Previo_Alteracao_Dias. |
| **Dias_Carencia_Alteracao** | *número, opcional* | Dias depois da publicação antes dos quais o Ministro não pode mudar o valor: 15 no etanol (art. 2º, § 3º). Vazio nos demais. |
| **Exige_Repasse_Distribuidor** | *booleano* | Verdadeiro quando o texto exige que o produtor ou importador comprove à ANP o repasse do desconto ao distribuidor e que o distribuidor o repasse adiante (Decreto 12.930, art. 11, redação do 12.974; MP 1.349, art. 10, § 3º). É o que liga o programa às entidades da seção 8. |
| **Fundamento_Legal** | *texto* | O artigo do ato. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Combustivel_Programa_Valor

Revisão 31 (documento 173, Q173-5, "sim" de Alberto em 04/11/2026; D-N473 a D-N476): o valor do programa por combustível e por beneficiário, por período de vigência, com a unidade em que o ato fixa o valor (o GLP é por tonelada), se o valor é um limite ("até R$ 850") e quem recebe (produtor, importador ou qualquer, com a dupla habilitação possível). Carga provisória de 7 valores, só de texto oficial.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Combustivel_Programa_Valor** | *identificador* | --- |
| **ID_Combustivel_Programa_Valor_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Combustivel_Programa_Valor_Versao). ID_Combustivel_Programa_Valor é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Combustivel_Programa_Apoio** | *referência (Cad_Combustivel_Programa_Apoio) --- identidade* | O programa. |
| **ID_Combustivel_Regime** | *referência (Cad_Combustivel_Regime) --- identidade* | O combustível. O programa pode atingir só um deles (o diesel), e o mesmo combustível pode ter valores diferentes em períodos diferentes. |
| **ID_Tipo_Agente** | *referência (Cad_Classe_Sistema, domínio = agente_cadeia_combustiveis), opcional --- identidade* | Refina o papel por tipo de agente (produtor de biocombustíveis, refinaria, importador, cooperativa). Vazio quando o valor vale para todos. |
| **Papel_Beneficiario** | *enumeração {produtor, importador, qualquer} --- identidade* | Quem recebe este valor. produtor no acréscimo de R$ 0,80 (MP 1.340, art. 1º-A, parágrafo único); importador nos R$ 1,20 (MP 1.349, art. 4º); qualquer nos demais. Um mesmo agente pode ter dois papéis (dupla habilitação, Decreto 12.930, art. 5º, § 6º). O refinamento por tipo de agente continua em ID_Tipo_Agente. |
| **Valor_Por_Unidade** | *número* | Reais por unidade, com quatro casas, na unidade de Unidade_Do_Valor. Em subvencao_valor_fixo_por_unidade é o valor que multiplica a quantidade. Em subvencao_por_preco_de_referencia é o limite diário de crédito por unidade e NÃO o valor pago (o valor pago é o saldo da conta gráfica que a ANP apura). Em subvencao_equivalente_a_tributo o ato do Ministro fixa o valor e a tabela fica sem linha até recebê-lo. |
| **Unidade_Do_Valor** | *enumeração {litro, quilograma, tonelada, metro_cubico}* | A unidade em que o ato fixa o valor. O GLP é "por tonelada" (MP 1.349, art. 19, § 1º). A conversão para a unidade do catálogo (quilograma no GLP) é feita na conta do item. |
| **Eh_Valor_Maximo** | *booleano, opcional* | Verdadeiro quando o valor é um limite: o GLP é "de até" R$ 850,00 por tonelada; o crédito diário da conta gráfica é limitado a R$ 0,32/l (Decreto 12.878, art. 8º, § 6º) e a R$ 1,20/l (Decreto 12.930, art. 8º, parágrafo único). Vazio onde o texto lido não diz (o acréscimo de R$ 0,80). |
| **Condicao_Aplicacao** | *texto, opcional* | O que restringe o valor, por exemplo "diesel destinado a estado que aderiu à cooperação (MP 1.349, art. 4º)" ou "diesel A de uso rodoviário" (Portaria MF 2.946). Texto, até o contador dizer como o ERP identifica o produto da nota (Q173-C3). |
| **Ato_Divulgacao** | *texto* | O ato que fixou ou mudou o valor. |
| **Data_Publicacao** | *data* | A publicação do ato. Se o valor novo começa antes de Aviso_Previo_Alteracao_Dias depois dela, o ERP avisa; não bloqueia. |
| **Origem_Valor** | *enumeração {medida_provisoria, decreto, portaria, calculo_provisorio}* | Quem fixou o valor. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Combustivel_Programa_Periodo

Revisão 31 (documento 173, Q173-6, "sim" de Alberto em 04/11/2026; D-N473 a D-N476): o período de apuração que o decreto define para a declaração, o requerimento e o pagamento (20 períodos do diesel no Decreto 12.878 com o 12.930, 7 do GLP e 14 da MP 1.363). A vigência da tabela é a da definição, não a do período. Carga provisória de 45 períodos de texto vigente; os períodos antigos que o Decreto 12.930 redefiniu não entram.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Combustivel_Programa_Periodo** | *identificador* | --- |
| **ID_Combustivel_Programa_Periodo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Combustivel_Programa_Periodo_Versao). ID_Combustivel_Programa_Periodo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Combustivel_Programa_Apoio** | *referência (Cad_Combustivel_Programa_Apoio) --- identidade* | O programa a que o período se aplica. |
| **Numero_Periodo** | *número --- identidade* | O número do inciso no decreto (I a XX no 12.878; I a XIV no 12.995). |
| **Data_Inicio_Periodo** | *data* | Primeiro dia do período de apuração. |
| **Data_Fim_Periodo** | *data* | Último dia do período de apuração (inclusive). |
| **Ato_Definicao** | *texto* | O decreto e o inciso que definem o período, por exemplo "Decreto 12.878, art. 2º, II, redação do Decreto 12.930". |
| **Fundamento_Legal** | *texto* | O artigo da MP que autoriza dividir em períodos (MP 1.340, art. 3º; MP 1.349, art. 6º). |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Combustivel_Programa_Tributo_Equivalente

Revisão 31 (documento 173, Q173-9, "sim" de Alberto em 04/11/2026; D-N473 a D-N476): a equivalência da MP 1.358: o tributo (PIS, Cofins ou Cide-Combustíveis) cuja parcela deduzida do preço de cada combustível a subvenção iguala, com a marca de que o pagamento não pode superar o ônus. O valor e o período vêm de ato do Ministro (não recebido); a tabela só diz o que equivale a quê. Carga provisória de 5 linhas.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Combustivel_Programa_Tributo_Equivalente** | *identificador* | --- |
| **ID_Combustivel_Programa_Tributo_Equivalente_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Combustivel_Programa_Tributo_Equivalente_Versao). ID_Combustivel_Programa_Tributo_Equivalente é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Combustivel_Programa_Apoio** | *referência (Cad_Combustivel_Programa_Apoio) --- identidade* | O programa. |
| **ID_Combustivel_Regime** | *referência (Cad_Combustivel_Regime) --- identidade* | O combustível (gasolina ou diesel). |
| **ID_Imposto** | *referência (Cad_Imposto) --- identidade* | O tributo cuja parcela deduzida a subvenção equivale: PIS, Cofins ou Cide-Combustíveis. |
| **Limita_Pagamento_Ao_Onus** | *booleano* | Verdadeiro quando o pagamento não pode superar o ônus deste tributo no combustível (MP 1.358, art. 1º, § 3º). O ERP não conhece o ônus de quem recebe; só registra e avisa quando o requerimento pede mais do que o tributo declarado. |
| **Fundamento_Legal** | *texto* | O artigo do ato. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Observacao** | *texto, opcional* | Por exemplo, "gasolina e suas correntes". |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Imposto_Exportacao_Aliquota

Revisão 31 (documento 173, Q173-10, "sim" de Alberto em 04/11/2026; D-N473 a D-N476): a alíquota do imposto de exportação sobre óleos brutos de petróleo (NCM 2709, 12%) e sobre o diesel de uso rodoviário (NCM 2710.19.21, 50%), enquanto durar a subvenção da MP 1.340 (arts. 10 a 12), com a condição do ato e o órgão que pode reduzi-la. Só a alíquota na tabela; sem campo novo no item de exportação até o contador responder a Q173-C4. Carga provisória de 2 linhas.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Imposto_Exportacao_Aliquota** | *identificador* | --- |
| **ID_Imposto_Exportacao_Aliquota_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Imposto_Exportacao_Aliquota_Versao). ID_Imposto_Exportacao_Aliquota é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Classificacao_Mercadoria** | *referência (Cad_Classificacao_Mercadoria) --- identidade* | A NCM, de qualquer nível (vale para os descendentes): 2709 e 2710.19.21. |
| **Descricao_Produto** | *texto* | O produto como o ato descreve. |
| **Aliquota_Percentual** | *número* | A alíquota sobre o valor da exportação (12 e 50). |
| **ID_Combustivel_Programa_Apoio** | *referência (Cad_Combustivel_Programa_Apoio), opcional* | O programa cuja duração limita a alíquota (a subvenção da MP 1.340 no diesel). |
| **Condicao_Vigencia** | *texto, opcional* | A condição escrita no ato, por exemplo "enquanto perdurar a subvenção econômica de que trata o art. 1º". |
| **Pode_Ser_Reduzida_Por_Ato** | *booleano* | Verdadeiro quando o ato permite que um órgão reduza a alíquota (12%: sim; 50%: o texto lido não prevê). |
| **Orgao_Que_Reduz** | *texto, opcional* | O órgão, quando há: "Comitê-Executivo de Gestão da Câmara de Comércio Exterior" (art. 11). |
| **Fundamento_Legal** | *texto* | O artigo do ato. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**Cargas de partida da revisão 31 em Motores Transversais (linhas de tabela, não campos)**

| **Carga** | **Conteúdo** |
|---|---|
| Cad_Combustivel_Regime (11 linhas) | Anexo A do documento 170: os incisos I a XI do regime específico (LC 214, arts. 172 a 180 e 263 a 268; Decreto, arts. 259 a 268); IX a XI com início em 01/01/2033 e Origem_Regra = decreto; provisória |
| Cad_Aliquota_Combustivel (8 linhas) | CBS da Portaria MF 3.074/2026, vigência 08/01/2027, fonte secundária (texto não lido); nenhuma linha de IBS; provisória |
| Cad_Combustivel_Programa_Apoio (7), Cad_Combustivel_Programa_Valor (7), Cad_Combustivel_Programa_Periodo (45), Cad_Combustivel_Programa_Tributo_Equivalente (5) e Cad_Imposto_Exportacao_Aliquota (2) | Anexo A do documento 173, só o que sai de texto oficial (MP 1.340, 1.349, 1.358, 1.363 e 1.391 e os Decretos 12.878, 12.930, 12.995 e 13.119), todos provisórios; nenhum valor de notícia; as tabelas de quem recebe saem vazias |
| Cad_Imposto (2 linhas) | CIDE-COMBUSTIVEIS e IE (imposto de exportação) |
| Cad_Classe_Sistema, domínios novos | agente_cadeia_combustiveis (13 valores) e modelo_intermediacao (3 valores); campo_criterio_regra ganha os 3 critérios do documento 170 e os 9 do documento 150; componente_base_calculo_ibs_cbs ganha gorjeta_bar_restaurante e intermediacao_plataforma_pedido |
| Cad_Combustivel_Produto_Vinculo | Carga vazia (depende da tabela de produtos da ANP e do contador) |

**Regras de texto da revisão 31 (sem campo)**

| **Regra** | **Conteúdo** |
|---|---|
| Só com cliente (D-N68; Q173-8) | As cinco entidades de quem recebe o apoio (66 campos) e o critério do Motor adesao_programa_do_emitente não entram no dicionário; ficam desenhadas no documento 173 |
| Dedução do IBS dos combustíveis na CBS (LC 214, art. 347, § 2º) | Decidida no desenho do regime de combustíveis; a exceção do regime específico à redução de 0,1 ponto fica em Cad_Cclasstrib.Aplica_Reducao_Transicao_Cbs por ora (Q157-C11) |



37\. Anexo --- Entidade nova da revisão 35 (motivo estruturado da suspensão do CNPJ) e cargas de partida

Revisão 35 do dicionário (consolidação de 09/11/2026): 1 entidade nova neste módulo (4 campos declarados nas tabelas). Documentos 189 e 190 (D-N513: Q189-1 a Q189-5 e Q190-1 a Q190-5) e documento 191 (D-N515: Q191-1 a Q191-8). Nos outros módulos ficam as entidades do período da ECF e da ciência do indício.

37.1. Motivo da suspensão do CNPJ (Q190-1; documento 190, seção 3)

Cad_Participante_Situacao_Cnpj_Motivo

Revisão 35 (documento 190, seção 3; D-N513: Q190-1): o motivo estruturado da suspensão da inscrição no CNPJ por inconsistência cadastral (art. 37, II, da IN RFB 2.119/2022; Anexo I da IN RFB 2.333/2026, que passa a ser o Anexo VI da IN 2.119). Uma situação suspensa pode ter mais de um motivo, e o texto livre não permite filtrar. O ERP não decide o motivo: quem liga o texto da Receita a um inciso é o contador ou a carga da consulta; o ERP avisa, sem bloquear, quando a situação é suspensa e não há motivo ligado. Só se usa na situação suspensa.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Participante_Situacao_Cnpj_Motivo** | *identificador* | --- |
| **ID_Participante_Situacao_Cnpj_Versao** | *referência (Cad_Participante_Situacao_Cnpj)* | A versão da situação cadastral que tem o motivo (tabela física Cad_Participante_Situacao_Cnpj_Versao). |
| **ID_Motivo_Suspensao** | *referência (Cad_Classe_Sistema, domínio = motivo_suspensao_cnpj)* | O motivo (inciso do Anexo I da IN RFB 2.333/2026). Domínio aberto, 24 valores provisórios, vigência a partir de 10/07/2026; o que a Receita informou antes disso fica no texto livre da situação. |
| **Texto_Origem** | *texto, opcional* | Como a consulta trouxe o motivo. |

**Cargas de partida da revisão 35 na Fase 0 (linhas de tabela, não campos)**

| **Carga** | **Conteúdo** |
|---|---|
| Cad_Classe_Sistema, domínio novo motivo_suspensao_cnpj (24 linhas) | Os 24 motivos do Anexo I da IN RFB 2.333/2026 (Anexo VI da IN 2.119), com o inciso como código; vigência a partir de 10/07/2026; provisória |
| Cad_Classe_Sistema, situacao_cadastral_cnpj (5 linhas) | ativa, suspensa, inapta, baixada e nula (art. 9º da IN RFB 2.119/2022); provisória |
| Cad_Classe_Sistema, valores novos em domínios existentes | tipo_regime_especial_federal (2), situacao_suspensao_regime_especial (3), tipo_lista_legal (autopecas_lei_10485) e modulo_fiscal_opcional (ipi_suspensao e ipi_apuracao; nenhum ligado por padrão) |
| Cad_Lista_Legal_Item (66 linhas) | A lista autopecas_lei_10485: 51 linhas do Anexo I (5 com Ex da Tipi) e 15 do Anexo II (com o texto de "próprio para"), vigência inicial 01/11/2002, Eh_Excecao falso, sem alíquota; provisória. No lugar do valor ipi_suspensao_lei_10485 da Q189-3 |

**Regras de texto da revisão 35 (sem campo)**

| **Regra** | **Conteúdo** |
|---|---|
| Inidoneidade federal (art. 51 da IN 2.119) | Só inapta e baixada; data do ADE (Data_Inicio_Efeito_Inidoneidade); exceção do § 5º registrada por usuário com a ação aprovar; IRRF do § 6º só como aviso, sem cálculo (C216). A regra da CBS e do IBS não muda |
| Suspensão do IPI (IN 2.324) | Avisos do Motor: a saída com suspensão exige a frase "Saída com suspensão do IPI" e o dispositivo legal, sem destaque (art. 24); adquirente optante do Simples Nacional ou equiparado a industrial (art. 25); registro cancelado de ofício há menos de 2 anos com novo pedido (art. 16, § 7º); a venda exige o número do ADE e a declaração do adquirente (art. 17), guardados na habilitação do cliente (ID_Habilitacao da linha da nota). Preponderância (50% e 60%) e enquadramento legal do IPI ficam com o contador (C217 e C218) |
| Liga e desliga do IPI | Pelo módulo ipi_suspensao e ipi_apuracao em Cad_Empresa_Modulo_Opcional, a partir da data do fato; ligar ou desligar com data retroativa avisa que há notas emitidas no período; a prorrogação legal é versão nova do dado com o fim novo, e o ERP avisa quando o fim legal passou e o módulo segue ligado |
| Repetro-Industrialização (IN 2.308) | Continua gancho (Q94-5); o desenho futuro usa um valor novo em tipo_regime_especial_federal, a condição como texto em Fundamento_Legal e as referências ID_Contrato e ID_Habilitacao_Principal |
| Origem da entrada (D-N510) | Nota importada de XML: número, série e data vêm do arquivo e não se alteram; sem XML o usuário digita; correção: importar o arquivo certo ou descartar o documento |
| Fora do ERP (Q190-2, Q190-4, Q190-5) | Anexo II da IN 2.333 (documentos por natureza jurídica), Anexo Único da IN 2.324 e carteira setorial do Confia (Portaria RFB 703/2026) sem campo; retenção do art. 3º, § 3º, da Lei 10.485 fica para depois, com o contador (C219) |


38\. Anexo --- Entidade nova da revisão 36 (Imposto Seletivo pelo NCM) e cargas de partida

Revisão 36 do dicionário (consolidação de 10/11/2026): 1 entidade nova neste módulo, Cad_Is_Hipotese_Base (documento 196, D-N526: Q196-7 e Q196-8), mais o grupo do produto em Cad_NCM_Imposto_Seletivo.

38.1. Imposto Seletivo: hipótese, contribuinte e base pelo NCM (Q196-7; documento 196, seção 5.4)

Cad_Is_Hipotese_Base

Revisão 36 (documento 196, seção 5.4; D-N526: Q196-7 e Q196-8): para cada fato gerador do Imposto Seletivo (art. 412) e grupo de produto (art. 409, § 1º), quem é o contribuinte (art. 424) e qual é a base de cálculo (arts. 414, 416 e 434). **O NCM é a chave** (regra de Alberto de 10/11/2026): o NCM do produto acha a linha de Cad_NCM_Imposto_Seletivo (alíquota, tipo e grupo), e o grupo e o momento do fato gerador acham a linha desta tabela; a linha com grupo vale sobre a linha sem grupo (por exemplo, fumígenos). Não calcula a alíquota, não calcula o valor de referência e não decide quem é fabricante na industrialização por encomenda (C232). O ERP avisa quando falta a hipótese ou o valor de referência. 11 linhas de carga provisória.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Is_Hipotese_Base** | *identificador* | Identidade da linha. |
| **ID_Is_Hipotese_Base_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Is_Hipotese_Base_Versao). ID_Is_Hipotese_Base é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Hipotese_Fato_Gerador_Is** | *referência (Cad_Classe_Sistema, domínio = hipotese_fato_gerador_is) --- identidade* | Qual momento do art. 412: primeiro fornecimento, arrematação, transferência não onerosa, incorporação ao ativo imobilizado, extração de bem mineral, consumo pelo fabricante, fornecimento ou pagamento do serviço, importação. Domínio novo, 8 valores. |
| **ID_Grupo_Produto_Is** | *referência (Cad_Classe_Sistema, domínio = grupo_produto_is), opcional --- identidade* | O grupo do art. 409, § 1º, que vem do **NCM** do produto (`Cad_NCM_Imposto_Seletivo.ID_Grupo_Produto_Is`). Vazio = linha padrão, que vale para todos os grupos; a linha com grupo vale sobre a linha sem grupo (por exemplo, fumígenos: art. 414, III, c, e art. 434, § 2º-A). |
| **ID_Contribuinte_Tipo** | *referência (Cad_Classe_Sistema, domínio = tipo_contribuinte_is)* | Quem é o contribuinte nesta hipótese (art. 424): fabricante, importador, arrematante, produtor-extrativista, fornecedor do serviço. Domínio novo, 5 valores. Revisão 46 (documento 224; D-N590: C232): na **industrialização por encomenda** o executor cobra serviço e **sobre o serviço não incide IS**; o IS recai na **venda do encomendante** (contador, 16/11/2026). Leitura minha: o contribuinte é o encomendante, no primeiro fornecimento. Seguem abertos o valor de referência dos fumígenos e o IS misto em duas linhas. |
| **ID_Base_Calculo_Tipo** | *referência (Cad_Classe_Sistema, domínio = tipo_base_calculo_is)* | A base do art. 414: valor de venda, valor de arremate, valor de referência, valor contábil de incorporação ao ativo, receita própria da entidade, valor de mercado; e, na importação, valor aduaneiro mais o Imposto de Importação (art. 434, § 2º). Domínio novo, 7 valores. |
| **ID_Base_Calculo_Tipo_Alternativa** | *referência (Cad_Classe_Sistema, domínio = tipo_base_calculo_is), opcional* | Só na importação de fumígenos com alíquota ad valorem: a base é a **maior** entre esta e a principal (art. 434, § 2º-A). |
| **Base_Minima_Valor_Mercado_Parte_Relacionada** | *booleano* | Verdadeiro quando a comercialização entre partes relacionadas, com alíquota ad valorem e sem valor de referência, não pode ter base inferior ao valor de mercado (art. 416). O valor de mercado usa `Mov_Valor_Mercado_Apuracao`. |
| **Descricao_Momento** | *texto* | O texto do art. 412 para a tela (por exemplo, "o que ocorrer primeiro: fornecimento ou pagamento do serviço"). |
| **Fundamento_Legal** | *texto* | Arts. 412, 414, 416, 424 e 434 da LC 214, com a LC 227. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 46 --- campos alterados: ID_Contribuinte_Tipo.*

**Cargas de partida da revisão 36 na Fase 0 (linhas de tabela, não campos)**

| **Carga** | **Conteúdo** |
|---|---|
| Cad_Classe_Sistema, 4 domínios novos do Imposto Seletivo (27 linhas) | hipotese_fato_gerador_is (8), tipo_contribuinte_is (5), tipo_base_calculo_is (7) e grupo_produto_is (7: os incisos do art. 409, § 1º); provisória |
| Cad_Classe_Sistema, valores novos | programa_conformidade (+pnct) e hipotese_valor_mercado (+is_demais_hipoteses) |
| Cad_Is_Hipotese_Base (11 linhas) | Uma linha por hipótese do art. 412 e grupo: primeiro fornecimento (padrão e fumígenos), arrematação, transferência não onerosa, incorporação ao ativo, extração, consumo, serviço, importação (padrão e fumígenos, a maior entre o valor de referência e o valor aduaneiro mais II) e demais hipóteses (valor de mercado); vigência inicial 13/01/2026 (LC 227), provisória |
| Cad_NCM_Imposto_Seletivo.ID_Grupo_Produto_Is | Carga do grupo em cada linha de NCM existente; a tabela segue vazia de alíquotas até o texto oficial da MP 1.399/2026 (Q196-10) |

**Regras de texto da revisão 36 (sem campo)**

| **Regra** | **Conteúdo** |
|---|---|
| O NCM é a base (regra de Alberto, 10/11/2026) | Produto → NCM (Cad_Classificacao_Mercadoria) → Cad_NCM_Imposto_Seletivo (alíquota, tipo, grupo) → Cad_Is_Hipotese_Base (contribuinte e base); a linha com grupo vale sobre a linha sem grupo; serviços do Anexo XVII pela NBS na lista legal |
| Valor de referência (Q196-9) | Informado no item (Valor_Referencia_Informado), com aviso quando vazio, até o ato do chefe do Poder Executivo (art. 414, § 2º); Cad_Is_Valor_Referencia só com o texto oficial da MP 1.399/2026 |
| Embalagem primária (Q196-11) | Fumígenos e bebidas alcoólicas só são tributados em embalagem primária (art. 409, § 2º): aviso do Motor, sem campo |
| MP 1.399/2026 | Lida só por fontes secundárias; nenhum número entra em carga até o texto oficial (Q196-10) |


39\. Anexo --- Documento 232: detalhe de pagamento do ECONF (entidade nova da revisão 49)

Revisão 49 do dicionário (consolidação de 17/11/2026): 1 entidade nova neste módulo, do documento 232 (Q232-6). As demais mudanças da revisão estão nas entidades alteradas e na nota de revisão de cada módulo.

39.1. Evento ECONF: o detalhe de pagamento (documento 232, Q232-6)

Mov_Dfe_Evento_Pagamento

Revisão 49 (documento 232; D-N603: Q232-6): o detalhe de pagamento do evento ECONF (110750, NT 2024.002), enviado por quem recebe o dinheiro (adquirente, instituição de pagamento) e que o ERP só **recebe** (`Somente_Recepcao` = sim, D-N16): de 1 a 100 grupos `detPag` por evento. É o dado que concilia o que o cliente pagou com a nota. O cancelamento (110751) só referencia o protocolo do ECONF e `Mov_Dfe_Evento.ID_Evento_Referenciado` já cobre.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dfe_Evento_Pagamento** | *identificador* | --- |
| **ID_Dfe_Evento** | *referência (Mov_Dfe_Evento)* | Evento (110750, ECONF) a que o grupo detPag pertence; de 1 a 100 linhas por evento. |
| **Indicador_Prazo** | *enumeração {a_vista, a_prazo}, opcional* | indPag: pagamento à vista ou a prazo. |
| **ID_Forma_Pagamento** | *referência (Cad_Classe_Sistema, domínio = forma_pagamento_dfe)* | tPag: meio de pagamento, o mesmo domínio da nota. |
| **Descricao_Forma_Pagamento** | *texto (100), opcional* | xPag: descrição do meio de pagamento, quando a forma é "outros". |
| **Valor_Pagamento** | *número* | vPag: valor do pagamento. |
| **Data_Pagamento** | *data* | dPag: data do pagamento. |
| **Cnpj_Transacional** | *código (14), opcional* | CNPJPag: CNPJ do estabelecimento onde o pagamento foi processado. |
| **ID_Estado_Transacional** | *referência (Cad_Estado), opcional* | UFPag: UF do CNPJ transacional. |
| **Cnpj_Instituicao** | *código (14), opcional* | CNPJIF: CNPJ da instituição financeira, de pagamento ou adquirente. |
| **Bandeira** | *código (2), opcional* | tBand: bandeira da operadora de cartão, código da tabela da NF-e. |
| **Numero_Autorizacao** | *código (até 128), opcional* | cAut: número de autorização da operação. |
| **Cnpj_Recebedor** | *código (14), opcional* | CNPJReceb: CNPJ do estabelecimento beneficiário do pagamento. |
| **ID_Estado_Recebedor** | *referência (Cad_Estado), opcional* | UFReceb: UF do beneficiário. |



40\. Anexo --- Documento 247: depreciação do ativo (entidades novas da revisão 55)

Revisão 55 do dicionário (consolidação de 18/11/2026): 5 entidades novas neste módulo, do documento 247 (D-N631 a D-N635): o catálogo de tipos de depreciação, os parâmetros por grupo de bem e por ativo, o ajuste de valor (redução ao valor recuperável e reavaliação) e as pausas. As demais mudanças estão nas entidades alteradas (`Cad_Ativo_Imobilizado`, `Mov_Ativo_Depreciacao`) e na nota de revisão do módulo.

40.1. Depreciação do ativo: tipos, parâmetros por grupo e por ativo, ajuste de valor e pausas (documento 247)

Cad_Tipo_Depreciacao

Revisão 55 (documento 247; D-N632 e D-N633): **catálogo dos tipos de depreciação** da empresa, com a contabilização parametrizada por tipo (Alberto: "prever n tipos de depreciação... e ter a parametrização de contabilização por tipo"). Carga inicial de 4 linhas, editáveis: GERENCIAL (lança; CPC 27, com valor residual e ajuste de valor), FISCAL, ACELERADA (turnos; base FISCAL) e INCENTIVADA_RURAL (integral no ano; IN RFB 1.700/2017, art. 260). **Qual tipo é o principal não é decidido aqui:** é decidido no grupo de bem (`Cad_Ativo_Imobilizado_Classe_Depreciacao.Principal`). Outras acelerações incentivadas entram como linhas novas, sem mudar estrutura, e nenhuma é carregada (C371).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Tipo_Depreciacao** | *identificador* | --- |
| **ID_Tipo_Depreciacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Tipo_Depreciacao_Versao). ID_Tipo_Depreciacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (até 30) --- identidade* | Ex.: GERENCIAL, FISCAL, ACELERADA, INCENTIVADA_RURAL. |
| **Nome** | *texto* | O nome que o usuário vê. |
| **Finalidade** | *enumeração {fiscal, gerencial, outra}* | A quem o tipo serve. Pode haver vários tipos com a mesma finalidade; o principal é o do grupo de bem. O e-Lalur compara cada tipo de finalidade fiscal com o gerencial principal. |
| **Tipo_Calculo** | *enumeração {linear, linear_com_turnos, integral_no_ano, linear_com_multiplicador}* | **Linear:** saldo depreciável dividido pelos meses que faltam. **Com turnos:** quota do tipo-base vezes o `Coeficiente_Turnos` do ativo. **Integral no ano:** toda a base no mês de início (incentivada rural). **Com multiplicador:** quota do tipo-base vezes `Multiplicador` (outras acelerações). Domínio aberto: o cálculo por unidades produzidas entra depois como valor novo. |
| **ID_Tipo_Depreciacao_Base** | *referência (Cad_Tipo_Depreciacao), opcional* | Obrigatório nos cálculos com turnos e com multiplicador: o tipo que dá a quota normal. Tipo-base e tipo acelerado somados nunca passam do custo. |
| **Multiplicador** | *número, opcional* | Só no cálculo com multiplicador. |
| **Usa_Valor_Residual** | *booleano* | Verdadeiro na gerencial (CPC 27); falso na fiscal. |
| **Considera_Ajuste_Valor** | *booleano* | Verdadeiro na gerencial: a redução ao valor recuperável e a reavaliação (`Mov_Ativo_Ajuste_Valor`) mudam o saldo depreciável. Falso na fiscal, que segue o custo de aquisição (IN 1.700, art. 123). |
| **Gera_Lancamento** | *booleano* | Se verdadeiro, cada quota gera lançamento, e as contas saem do Motor de Regras (área `depreciacao_ativo`; critérios `tipo_depreciacao`, `classe_ativo` e `centro_custo_ativo`; resultado `conta_contabil_debito` e `conta_contabil_credito`). Sem regra para a combinação, a quota sai **sem lançamento e pendente**, com aviso ao contador, e o fechamento do bloco `ativo_imobilizado` não conclui (Q247-9). |
| **Fundamento_Legal** | *texto, opcional* | A norma do tipo (por exemplo, "IN RFB 1.700/2017, art. 260"), para as acelerações incentivadas. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Ativo_Imobilizado_Classe_Depreciacao

Revisão 55 (documento 247; C368 e C373): **parâmetros por grupo de bem**: uma linha por grupo (`Cad_Ativo_Imobilizado_Classe`) e tipo de depreciação, com vigência. **Quem decide é o grupo**, e o ativo herda: a linha diz que o tipo vale para o grupo, a vida útil e o residual daquele tipo, e **qual é o tipo principal** (nada disso fica no item, que dificulta alterações: C373). **Sem linha, sem depreciação naquele tipo**: é assim que o terreno não deprecia (IN 1.700, art. 122, parágrafo único). A linha vale pela **data de início da depreciação do ativo** (`Data_Inicio_Depreciacao`): o bem adquirido na vigência de uma incentivada continua com ela depois que a norma acabar. Chave de negócio: grupo de bem, tipo e `Vigencia_Inicio`.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ativo_Imobilizado_Classe_Depreciacao** | *identificador* | --- |
| **ID_Ativo_Imobilizado_Classe_Depreciacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Ativo_Imobilizado_Classe_Depreciacao_Versao). ID_Ativo_Imobilizado_Classe_Depreciacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Ativo_Classe** | *referência (Cad_Ativo_Imobilizado_Classe)* | O grupo de bem. |
| **ID_Tipo_Depreciacao** | *referência (Cad_Tipo_Depreciacao)* | O tipo que vale para o grupo. |
| **Vida_Util_Meses** | *número, opcional* | A vida útil do grupo para o tipo; vazio usa a vida padrão da classe. Na indústria química, o grupo das máquinas industriais leva a vida fiscal de **60 meses** (nota (2) do Anexo III; linha da nota em `Cad_Taxa_Depreciacao_Fiscal`). |
| **Percentual_Valor_Residual** | *número, opcional* | O residual do grupo para o tipo, em percentual da base; vazio é zero. Só os tipos com `Usa_Valor_Residual` o leem. |
| **Principal** | *booleano* | Marca, entre os tipos de **finalidade fiscal** do grupo, o **fiscal principal**, e entre os de finalidade gerencial, o **gerencial principal** (C366, C368 c). O F120 e o F130 da EFD-Contribuições leem o fiscal principal, qualquer que seja. O Motor avisa se o grupo tiver tipo fiscal sem principal ou mais de um. |
| **ID_Taxa_Depreciacao_Fiscal** | *referência (Cad_Taxa_Depreciacao_Fiscal), opcional* | Revisão 55 (documento 248; Q248-2): a linha do Anexo III da IN 1.700 que fundamenta a vida útil do grupo neste tipo; dá a **sugestão e a rastreabilidade** (o Motor busca pelo NCM, do mais específico ao mais geral). A vida em `Vida_Util_Meses` continua sendo a do grupo. |
| **Justificativa_Vida_Util** | *texto, opcional* | Revisão 55 (documento 248; Q248-2): laudo ou prova de taxa diferente (IN 1.700, art. 124, § 1º). Exigida quando, no tipo marcado como fiscal, a vida do grupo é **menor** que a do anexo (taxa maior): o Motor **avisa**, não bloqueia. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Ativo_Imobilizado_Depreciacao_Parametro

Revisão 55 (documento 247; D-N634 e C373): **exceção por ativo e tipo**: sobrepõe o grupo de bem para um ativo e um tipo (bem usado, prova de taxa diferente pelo art. 124, § 1º, ou bem fora da atividade incentivada, com `Aplica` falso: art. 260, § 6º). **A regra fica no grupo** (C373); esta linha é só para a exceção. Revisão de vida útil ou de residual vale daí para frente. Chave de negócio: ativo e tipo.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ativo_Imobilizado_Depreciacao_Parametro** | *identificador* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | O ativo. |
| **ID_Tipo_Depreciacao** | *referência (Cad_Tipo_Depreciacao)* | O tipo. |
| **Aplica** | *booleano* | Padrão verdadeiro; falso exclui o tipo para este ativo (por exemplo, bem fora da atividade rural). |
| **Vida_Util_Meses** | *número, opcional* | Sobrepõe a vida do grupo para este ativo e tipo (bem usado: o maior prazo entre metade da vida útil e o restante, informado pelo contador). |
| **Valor_Residual** | *número, opcional* | Sobrepõe o residual do grupo, em valor. |

Mov_Ativo_Ajuste_Valor

Revisão 55 (documento 247; Q247-11 e Q247-12): **ajuste do valor contábil do ativo**: redução ao valor recuperável (CPC 01) e reavaliação (valor justo). O ERP **só registra** o valor recuperável ou o valor justo informado (teste ou laudo), sem calculá-lo, como já é no teste do ágio (`Mov_Agio_Teste_Impairment`). Nos tipos com `Considera_Ajuste_Valor` (a gerencial), a soma dos ajustes entra no saldo depreciável e a nova quota **vale daí para frente**; os tipos fiscais seguem o custo. Fiscalmente (IN 1.700): a perda por redução ao valor recuperável só é reconhecida na alienação ou baixa, adicionada na Parte A e registrada na Parte B, e a reversão não é computada (arts. 129 e 130); o ganho de valor justo não é tributado se ficar em subconta vinculada ao ativo, e é tributado à medida que o ativo se realiza (arts. 97, 98, 102 e 103). O ERP mostra o saldo da Parte B; o contador lança (C370).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ajuste_Valor** | *identificador* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | O ativo. |
| **Tipo_Ajuste** | *enumeração {reducao_valor_recuperavel, reversao_reducao_valor_recuperavel, reavaliacao_aumento, reavaliacao_reducao}* | A reversão não pode passar da perda acumulada ainda não revertida (aviso do Motor). |
| **Data_Ajuste** | *data* | Data do teste, do laudo ou da reavaliação. |
| **Valor_Contabil_Antes** | *número* | O valor contábil na data (cálculo do Motor, que o usuário confere). |
| **Valor_Referencia** | *número, opcional* | Valor recuperável (teste) ou valor justo (laudo), **como informado**. |
| **Valor_Ajuste** | *número* | Valor do ajuste, com sinal. |
| **ID_Lancamento** | *referência (Mov_Lancamento), opcional* | O lançamento, quando o tipo de ajuste lança. |
| **ID_Item_Subconta** | *referência (Mov_Item_Subconta), opcional* | A subconta que evidencia o ajuste (reavaliação, art. 97); a parte da quota que realiza a subconta é mostrada em consulta. |
| **Codigo_Unidade_Geradora_Caixa** | *código (até 30), opcional* | A unidade geradora de caixa do teste (art. 129, § 1º); o rateio proporcional ao valor contábil é do contador. |
| **Motivo** | *texto* | Indício da perda, laudo ou motivo da reavaliação. |

Mov_Ativo_Depreciacao_Pausa

Revisão 55 (documento 247; Q247-13 e C369): **pausa da depreciação** (C368 d: "a depreciação de um bem pode ser pausada por um período"). Nos meses de uma pausa **não há quota** nos tipos afetados, a vida útil **não corre** (o fim da vida é adiado) e o valor não pago **não é recuperado** depois (IN 1.700, art. 121, § 6º). A pausa vale **também para a depreciação fiscal** (C369: "sim, fica parada"), e sem quota fiscal não há crédito de PIS e Cofins do bem no mês (leitura minha, o contador confirma). Mês fechado não muda: a pausa que começa em mês já fechado só vale dali em diante.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pausa** | *identificador* | --- |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado)* | O ativo. |
| **ID_Tipo_Depreciacao** | *referência (Cad_Tipo_Depreciacao), opcional* | O tipo afetado; **vazio é todos os tipos, inclusive o fiscal**. O campo só serve para pausar um tipo isolado, se um dia for preciso. |
| **Data_Inicio_Pausa** | *data* | O primeiro mês sem quota. |
| **Data_Fim_Pausa** | *data, opcional* | O último mês sem quota; vazio é pausa em curso. |
| **Motivo** | *texto, opcional* | Bem parado, em reforma, sem uso. |



41\. Anexo --- Documento 259: dimensões da conta contábil, lançamentos e chaves do Motor de Regras da folha (revisão 63)

Revisão 63 do dicionário (consolidação de 30/11/2026, «consolidar» de Alberto): do documento 259 (versão 10; D-N717 e D-N718): a **verba da folha gera 1 ou n lançamentos** (`Cad_Motor_Regra_Resultado.Numero_Lancamento` e o resultado `percentual_lancamento`), **cada perna acha a sua conta com a sua chave** (`Cad_Motor_Regra_Criterio.ID_Dimensao` e o critério `dimensao_contabil`: a conta de resultado pode depender de verba e centro de custo, a de ativo ou passivo só da verba) e **cada linha de lançamento recebe só as dimensões que a conta dela tem** (a entidade nova abaixo). O lote contábil da folha externa é **um por filial**. Vale também para a folha do ERP (mesma Área de Negócio `folha_pagamento`); a regra de hoje, com um par, continua válida.

41.1. Abertura por dimensão da conta contábil (documento 259)

Cad_Conta_Contabil_Dimensao

Revisão 63 (documento 259; Q259-15 e Q259-16; D-N717 e D-N718): **As dimensões que a conta contábil recebe.** A abertura por dimensão é **propriedade da conta**, e a conta de **resultado** (despesa, custo) costuma abrir por centro de custo e unidade de negócio enquanto a de **ativo ou passivo** abre, em geral, só pela filial. Até a revisão 62 a conta tinha **um só campo** (`Cad_Conta_Contabil.ID_Dimensao_Abertura_Obrigatoria`: uma dimensão, sempre obrigatória). Esta entidade diz **quais dimensões a conta recebe e quais exige**: cada linha de lançamento (`Mov_Lancamento_Dimensao`) fica só com as dimensões da conta dela (R26 do documento 259); dimensão do arquivo que a conta não recebe é descartada nessa linha, e dimensão que a conta exige e o arquivo não traz barra o lote. **Regra:** vale a **união** de `ID_Dimensao_Abertura_Obrigatoria` (que continua obrigatória e **não sai**, a folha do ERP usa) e das linhas desta entidade. Sem vigência: a mudança vale para os lançamentos novos e cada lançamento guarda as suas dimensões.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta** | *referência (Cad_Conta_Contabil) --- chave primária (composta)* | A conta (a identidade da conta, vale para todas as versões). |
| **ID_Dimensao** | *referência (Cad_Dimensao_Contabil) --- chave primária (composta)* | Uma dimensão que a conta recebe (centro de custo, unidade de negócio, projeto ou outra). |
| **Obrigatoria** | *booleano* | Verdadeiro: o lançamento nessa conta **exige** a dimensão. Falso: a conta **só aceita** a dimensão (se o arquivo traz, entra; se não traz, a linha segue sem ela). |


42\. Anexo --- Documentos 275, 276 e 277: parâmetros com vigência (entidade nova da revisão 68)

Revisão 68 do dicionário (consolidação de 04/12/2026, «consolidar» de Alberto): dos documentos 275, 276 e 277 (D-N752 a D-N761). **Regra permanente (D-N752): tudo que tem validade é parâmetro com vigência; nada fica travado no código, no texto da regra ou em enumeração fixa.** Esta revisão cria a entidade abaixo e carrega o que já está confirmado; os parâmetros que só valem para a Folha e RH ou para o eSocial são **lidos** pelos módulos dos documentos 11 e 21. A conversão das demais enumerações de código oficial é feita **em ondas** (Q276-1 b); `Tipo_Jornada` e `Tempo_Parcial` foram a primeira.

42.1. Parâmetros com vigência (documento 276)

Cad_Parametro_Vigente

Revisão 68 (documento 276, seção 3.1; D-N752 e D-N754): **uma entidade genérica para valores, datas, limites e prazos que mudam com o tempo**, ao lado de `Cad_Calendario_Transicao` (que continua, porque tem chaves estrangeiras de movimentos fiscais; a unificação é possível depois, sem perda). **Lista de códigos** não entra aqui: fica em domínio de `Cad_Classe_Sistema` com vigência por valor. **Condição** não entra aqui: fica no Motor de Regras. Uma lista de itens (por exemplo as naturezas jurídicas do S-1000) é **várias linhas do mesmo parâmetro, cada uma com a sua `Chave`**, nunca uma lista dentro de um campo. **A vigência é comparada com a data de referência do fato (admissão, alteração, competência, emissão), nunca com a de hoje.** Sem linha vigente na data de referência, a validação falha com ocorrência clara, e o sistema **nunca assume um valor padrão escondido**. CNPJ alfanumérico (D-N751): nenhum campo desta entidade guarda CNPJ.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Parametro_Vigente** | *identificador* | --- |
| **ID_Parametro_Vigente_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Parametro_Vigente_Versao). ID_Parametro_Vigente é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Parametro** | *referência (Cad_Classe_Sistema, domínio = parametro_vigente) --- identidade* | **O nome do parâmetro** (por exemplo `esocial_tempo_parcial_limite_horas`). Domínio **aberto**: parâmetro novo é **linha nova** no domínio, sem mudar estrutura. O dono do parâmetro (RH, fiscal, contábil ou TI), quem o atualiza, está na descrição do valor do domínio. |
| **Chave** | *código (até 60), opcional --- identidade* | Qualifica o parâmetro: o código ao qual o valor se aplica (tempo parcial `1`, `2`, `3`), o item de uma lista (a natureza `119-8`) ou o ambiente e serviço (`producao.envio`). Vazio quando o parâmetro tem **um valor só**. |
| **Tipo_Valor** | *enumeração {inteiro, decimal, data, texto, booleano}* | O mesmo tipo em **todas** as linhas do mesmo parâmetro. **Só o campo de valor desse tipo pode estar preenchido.** (Enumeração de comportamento interno do sistema: não é validade nem código oficial.) |
| **Valor_Inteiro** | *inteiro, opcional* | O valor, quando `Tipo_Valor` = inteiro. |
| **Valor_Decimal** | *decimal, opcional* | O valor, quando `Tipo_Valor` = decimal. |
| **Valor_Data** | *data, opcional* | O valor, quando `Tipo_Valor` = data. |
| **Valor_Texto** | *texto, opcional* | O valor, quando `Tipo_Valor` = texto. |
| **Valor_Booleano** | *booleano, opcional* | O valor, quando `Tipo_Valor` = booleano. Nas listas, **a presença da linha vigente é o que vale**: a chave está na lista se existe linha vigente com verdadeiro; para tirar um item da lista, fecha-se a vigência da linha. |
| **Fonte_Norma** | *texto* | **Norma, artigo, nota técnica, esquema ou decisão** que sustenta o valor. Obrigatório; sem fonte o valor não entra como `validado`. |
| **Situacao_Dado** | *enumeração {validado, provisorio}* | Como no resto do dicionário: `provisorio` é o que ainda precisa ser conferido na fonte. |
| **Vigencia_Inicio** | *data* | Início da vigência do valor (a data da norma ou do esquema, não a do cadastro). |
| **Vigencia_Fim** | *data* | Fim da vigência; `31/12/9999` quando aberta. |
| **Motivo_Vigencia** | *texto* | Padrão da Fase 0: por que esta versão nasceu. |

**Regras.** (1) **Identidade = parâmetro + chave + vigência, sem sobreposição.** (2) O motor lê o valor vigente **na data de referência do fato**. (3) **Sem linha vigente na data: ocorrência “parâmetro sem valor na data”**, nunca padrão escondido no código. (4) **Mudança = linha nova**, com a vigência da norma; a linha antiga fecha. (5) **Exatamente um** dos cinco campos `Valor_*` preenchido, o do `Tipo_Valor`. (6) Cada parâmetro tem **dono** na descrição do domínio `parametro_vigente`. (7) Parâmetro `provisorio` **não bloqueia o fechamento** de uma folha ou de um envio, mas **gera aviso** com a fonte a conferir.

*Revisão 68 --- entidade nova: Cad_Parametro_Vigente.*

Vínculos: `Cad_Motor_Regra_Criterio.ID_Parametro` (o valor de comparação vem do parâmetro) e a leitura direta pelos módulos de Folha e RH (documento 11, anexo 35) e de eSocial e assinatura (documentos 11 e 21).

42.2. Domínio `parametro_vigente` (valores do `Cad_Classe_Sistema`, Carga68)

Revisão 68 (documento 276): **49 nomes de parâmetro**, cada um com o seu dono. 48 têm linhas na carga inicial (seção 42.3); `esocial_pacote_comunicacao` é cadastrado por empresa e **não tem linha na carga** (a chave é a empresa). Domínio **aberto**: parâmetro novo é linha nova.

| **Codigo** | **Dono** | **Descrição** |
|---|---|---|
| `jornada_semanal_maxima_horas` | RH | Limite da jornada semanal em horas (CF art. 7º, XIII; EC 141/2026). Valor por vigência. |
| `jornada_diaria_maxima_horas` | RH | Limite da jornada diária em horas. |
| `repouso_semanal_dias` | RH | Dias de repouso semanal remunerado por semana (1 até 15/12/2026; 2 a partir de 16/12/2026). |
| `repouso_compensatorio_media_dias_mes` | RH | Média mensal de dias de repouso compensatório (EC 141/2026). |
| `repouso_compensatorio_maximo_dias_semana_sem_gozo` | RH | Máximo de dias seguidos sem gozo de repouso compensatório (EC 141/2026). |
| `ec141_art8_multiplo_teto_rgps` | RH | Múltiplo do teto do RGPS do art. 8º da EC 141/2026 (exclusão da jornada máxima por remuneração). |
| `esocial_regime_jornada_por_motivo` | RH | Chave = motivo de exclusão da jornada; valor = tpRegJor do eSocial. |
| `esocial_s2206_transicao_jornada_prazo` | RH | Prazo para enviar o S-2206 dos admitidos na janela de transição de jornada. |
| `esocial_dscjorn_texto_padrao_transicao` | RH | Texto padrão de dscJorn durante a transição (Portaria 2041/2026, art. 18). |
| `esocial_tempo_parcial_limite_horas` | RH | Chave = código tmpParc (1, 2, 3); valor = limite de horas semanais. |
| `clt_tolerancia_atraso_minutos` | RH | Tolerância por marcação, em minutos, que não conta como atraso (CLT art. 58, § 1º). |
| `clt_tolerancia_atraso_maxima_dia_minutos` | RH | Máximo de minutos de tolerância por dia (CLT art. 58, § 1º). |
| `esocial_rubrica_dedutora_obs_inicio` | RH | Data a partir da qual a observação da rubrica informativa dedutora é obrigatória. |
| `esocial_infocota_fim_admissao` | RH | Data em que o grupo infoCota deixa de ser enviado na admissão. |
| `esocial_infomesmomtv_inicio` | RH | Data de início do grupo infoMesmoMtv do S-2230. |
| `esocial_s2500_cargo_inicio` | RH | Data de início do cargo e CBO no S-2500. |
| `esocial_vinculo_regra_2024_inicio` | RH | Data de início da regra de vínculo escrita no documento 11 (aprendiz e demais). |
| `esocial_estrangeiro_tmpresid_inicio` | RH | Data de início da regra do tempo de residência do estrangeiro. |
| `esocial_campo_disponivel_desde` | RH | Chave = evento.campo; valor = data a partir da qual o campo existe no esquema. |
| `esocial_campo_proibido_desde` | RH | Chave = evento.campo; valor = data a partir da qual o campo é proibido no esquema. |
| `tst_tema9_inicio` | RH | Data de início do Tema 9 do TST (documento 11, descanso e jornada). |
| `fgts_historico_competencia_corte` | RH | Competência de corte do histórico de remunerações do FGTS Digital. |
| `s1000_natureza_nao_empregador` | RH | Lista (chave = código da natureza jurídica): naturezas que não podem ser empregador no S-1000. |
| `s1000_natureza_indsiafi` | RH | Lista (chave = natureza): naturezas em que o indSiafi se aplica. |
| `s1000_natureza_inscricao_completa` | RH | Lista (chave = natureza): naturezas da federal direta, inscrição de 14 posições. |
| `s1000_natureza_inddesfolha_2` | RH | Lista (chave = natureza): naturezas em que indDesFolha = 2. |
| `s1000_natureza_indcoop` | RH | Lista (chave = natureza): natureza em que indCoop pode ser diferente de 0. |
| `s1000_natureza_indpertirrf` | RH | Lista (chave = natureza): naturezas em que indPertIRRF se aplica. |
| `s1000_classtrib_inddesfolha_1` | RH | Lista (chave = classificação tributária): classificações em que indDesFolha = 1. |
| `s1000_classtrib_indopccp` | RH | Lista (chave = classificação tributária): classificação em que indOpcCP se aplica. |
| `s1000_classtrib_dados_isencao` | RH | Lista (chave = classificação tributária): classificação em que dadosIsencao é obrigatório. |
| `esocial_dttrans11096_minima` | RH | Data mínima (exclusiva) de dtTrans11096. |
| `esocial_data_minima_evento` | TI | Menor data aceita nos campos de data do eSocial (TS_dt1890). |
| `esocial_lote_max_eventos` | TI | Máximo de eventos por lote do eSocial. |
| `esocial_soap_max_kb` | TI | Tamanho máximo da mensagem SOAP do eSocial, em KB. |
| `esocial_tls_cifras` | TI | Lista (chave = cifra TLS): cifras aceitas nos serviços do eSocial. |
| `esocial_ws_endereco` | TI | Chave = ambiente.serviço; valor = servidor do serviço web (o caminho vem do pacote de comunicação). |
| `esocial_hist_ws_acessos_dia` | TI | Histórico por serviço web: acessos por dia. |
| `esocial_hist_ws_itens_por_resposta` | TI | Histórico por serviço web: itens por resposta. |
| `esocial_hist_ws_intervalo_max_dias` | TI | Histórico por serviço web: intervalo máximo da consulta, em dias. |
| `esocial_hist_ws_dias_bloqueados` | TI | Lista (chave = dia): dias de atraso em que a consulta está bloqueada. |
| `esocial_hist_ws_atraso_minimo_horas` | TI | Histórico por serviço web: atraso mínimo do evento para constar, em horas. |
| `esocial_hist_web_pedidos_dia` | TI | Histórico pelo portal web: pedidos por dia (a conferir). |
| `esocial_hist_web_intervalo_max_dias` | TI | Histórico pelo portal web: intervalo máximo, em dias (a conferir). |
| `esocial_hist_web_max_eventos` | TI | Histórico pelo portal web: máximo de eventos por pedido (a conferir). |
| `esocial_hist_web_atraso_minimo_dias` | TI | Histórico pelo portal web: atraso mínimo, em dias (a conferir). |
| `esocial_hist_web_retencao_dias` | TI | Histórico pelo portal web: dias em que o arquivo fica disponível (a conferir). |
| `esocial_tpamb_aceito` | TI | Lista (chave = tpAmb): ambientes que o sistema aceita enviar (1 e 2). |
| `esocial_pacote_comunicacao` | TI | Pacote de comunicação (caminhos dos serviços) por empresa; chave = empresa. Sem linhas na carga inicial: cada empresa cadastra o seu. |

42.3. Carga inicial dos parâmetros (Carga68)

Revisão 68 (documentos 276 e 277): **104 linhas, 48 parâmetros**. Datas de início iguais à da norma ou do esquema. As linhas com situação `provisorio` **entram, mas com o aviso**: a fonte tem de ser conferida (a regra “não assume padrão escondido” vale mesmo para elas). **Valores que o desenho ainda não confirmou não entraram**: nada foi inventado para preencher a tabela.

| **Parâmetro** | **Chave** | **Tipo** | **Valor** | **Início** | **Fim** | **Fonte da norma** | **Situação** |
|---|---|---|---|---|---|---|---|
| `jornada_semanal_maxima_horas` | --- | inteiro | 44 | 05/10/1988 | 15/12/2026 | CF art. 7º, XIII (redação original) | validado |
| `jornada_semanal_maxima_horas` | --- | inteiro | 42 | 16/12/2026 | 15/12/2027 | EC 141/2026, art. 6º, I (2 meses após a publicação; mesma data do MOS) | validado |
| `jornada_semanal_maxima_horas` | --- | inteiro | 40 | 16/12/2027 | 31/12/9999 | EC 141/2026, art. 6º, II (1 ano depois; a contagem exata está por confirmar) | provisorio |
| `jornada_diaria_maxima_horas` | --- | inteiro | 8 | 05/10/1988 | 31/12/9999 | CF art. 7º, XIII | validado |
| `repouso_semanal_dias` | --- | inteiro | 1 | 05/10/1988 | 15/12/2026 | CF art. 7º, XV; Lei 605/1949 | validado |
| `repouso_semanal_dias` | --- | inteiro | 2 | 16/12/2026 | 31/12/9999 | EC 141/2026, art. 10, I | validado |
| `repouso_compensatorio_media_dias_mes` | --- | inteiro | 2 | 16/12/2026 | 31/12/9999 | EC 141/2026, art. 7º, § 2º da CF na redação da Emenda (início por confirmar) | provisorio |
| `repouso_compensatorio_maximo_dias_semana_sem_gozo` | --- | inteiro | 7 | 16/12/2026 | 31/12/9999 | EC 141/2026, art. 7º, § 2º da CF na redação da Emenda (início por confirmar) | provisorio |
| `ec141_art8_multiplo_teto_rgps` | --- | decimal | 2,5 | 16/10/2026 | 31/12/9999 | EC 141/2026, art. 8º | validado |
| `esocial_regime_jornada_por_motivo` | atividade_externa | inteiro | 2 | 16/12/2026 | 31/12/9999 | MOS S-2200 item 10.10 (tpRegJor); nomes do mapeamento são meus | provisorio |
| `esocial_regime_jornada_por_motivo` | cargo_confianca | inteiro | 3 | 16/12/2026 | 31/12/9999 | MOS S-2200 item 10.10 (tpRegJor); mapeamento meu | provisorio |
| `esocial_regime_jornada_por_motivo` | teletrabalho_tarefa | inteiro | 4 | 16/12/2026 | 31/12/9999 | MOS S-2200 item 10.10 (tpRegJor); mapeamento meu | provisorio |
| `esocial_regime_jornada_por_motivo` | ec141_art8 | inteiro | 3 | 16/12/2026 | 31/12/9999 | MOS S-2200 item 10.10, b (art. 8º da EC 141: tpRegJor 3) | validado |
| `esocial_s2206_transicao_jornada_prazo` | --- | data | 15/01/2027 | 01/12/2026 | 31/12/9999 | MOS S-2200 item 10.12 | validado |
| `esocial_dscjorn_texto_padrao_transicao` | --- | texto | Horário de trabalho durante período de transição - EC 141/2026 | 16/12/2026 | 31/12/9999 | Portaria 2041/2026, art. 18 | validado |
| `esocial_tempo_parcial_limite_horas` | 1 | inteiro | 25 | 23/11/2026 | 31/12/9999 | NT 07/2026 (tmpParc 1) | validado |
| `esocial_tempo_parcial_limite_horas` | 2 | inteiro | 30 | 23/11/2026 | 31/12/9999 | NT 07/2026 (tmpParc 2) | validado |
| `esocial_tempo_parcial_limite_horas` | 3 | inteiro | 26 | 23/11/2026 | 31/12/9999 | NT 07/2026 (tmpParc 3) | validado |
| `clt_tolerancia_atraso_minutos` | --- | inteiro | 5 | 20/06/2001 | 31/12/9999 | CLT art. 58, § 1º (Lei 10.243/2001): variações de até 5 minutos não contam | validado |
| `clt_tolerancia_atraso_maxima_dia_minutos` | --- | inteiro | 10 | 20/06/2001 | 31/12/9999 | CLT art. 58, § 1º (Lei 10.243/2001): no máximo 10 minutos por dia | validado |
| `esocial_rubrica_dedutora_obs_inicio` | --- | data | 23/11/2026 | 23/11/2026 | 31/12/9999 | NT 07/2026 (observação obrigatória da rubrica informativa dedutora) | validado |
| `esocial_infocota_fim_admissao` | --- | data | 26/10/2026 | 26/10/2026 | 31/12/9999 | NT 07/2026 (fim do infoCota) | validado |
| `esocial_infomesmomtv_inicio` | --- | data | 26/10/2026 | 26/10/2026 | 31/12/9999 | NT 07/2026 (infoMesmoMtv do S-2230) | validado |
| `esocial_s2500_cargo_inicio` | --- | data | 26/10/2026 | 26/10/2026 | 31/12/9999 | NT 07/2026 (cargo e CBO no S-2500) | validado |
| `esocial_vinculo_regra_2024_inicio` | --- | data | 22/04/2024 | 22/04/2024 | 31/12/9999 | Data escrita no dicionário (documento 11); a norma não foi relida nesta revisão | provisorio |
| `esocial_estrangeiro_tmpresid_inicio` | --- | data | 19/07/2021 | 19/07/2021 | 31/12/9999 | Data escrita no dicionário (documentos 01 e 11); a norma não foi relida nesta revisão | provisorio |
| `esocial_campo_disponivel_desde` | S-1000.indSiafi | data | 14/12/2026 | 14/12/2026 | 31/12/9999 | Pacote XSD S-1.3 de 14/12/2026 (o de 01/12/2026 não tem o campo) | validado |
| `esocial_campo_proibido_desde` | S-1000.indOptRegEletron | data | 01/02/2026 | 01/02/2026 | 31/12/9999 | Esquema S-1.3 (proibido com iniValid de 02/2026 em diante) | validado |
| `tst_tema9_inicio` | --- | data | 20/03/2023 | 20/03/2023 | 31/12/9999 | TST, Tema 9 (OJ 394 da SBDI-1); data escrita no dicionário | provisorio |
| `fgts_historico_competencia_corte` | --- | data | 01/03/2024 | 01/03/2024 | 31/12/9999 | FGTS Digital (documento 252): histórico de remunerações para admitidos antes de 03/2024; data escrita no dicionário | provisorio |
| `s1000_natureza_nao_empregador` | 119-8 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 212-7 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 228-3 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 303-4 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 310-7 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 323-9 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 324-7 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 329-8 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 402-2 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 408-1 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 409-0 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 411-1 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_nao_empregador` | 412-0 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | MOS S-1.3 (documento 274): natureza que não pode ser empregador | validado |
| `s1000_natureza_indsiafi` | 101-5 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 104-0 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 107-4 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 110-4 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 113-9 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 116-3 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 125-2 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 128-7 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 131-7 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 134-1 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 201-1 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_indsiafi` | 203-8 | booleano | verdadeiro | 14/12/2026 | 31/12/9999 | Esquema S-1.3 (anotação do indSiafi; documento 270, seção 3.5, item 12) | validado |
| `s1000_natureza_inscricao_completa` | 101-5 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 e MOS (documento 270, item 11): naturezas da federal direta, CNPJ de 14 posições | validado |
| `s1000_natureza_inscricao_completa` | 104-0 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 e MOS (documento 270, item 11): naturezas da federal direta, CNPJ de 14 posições | validado |
| `s1000_natureza_inscricao_completa` | 107-4 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 e MOS (documento 270, item 11): naturezas da federal direta, CNPJ de 14 posições | validado |
| `s1000_natureza_inscricao_completa` | 116-3 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 e MOS (documento 270, item 11): naturezas da federal direta, CNPJ de 14 posições | validado |
| `s1000_natureza_inscricao_completa` | 134-1 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 e MOS (documento 270, item 11): naturezas da federal direta, CNPJ de 14 posições | validado |
| `s1000_natureza_inddesfolha_2` | 103-1 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3) | validado |
| `s1000_natureza_inddesfolha_2` | 106-6 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3) | validado |
| `s1000_natureza_inddesfolha_2` | 124-4 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3) | validado |
| `s1000_natureza_inddesfolha_2` | 133-3 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3) | validado |
| `s1000_natureza_indcoop` | 214-3 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 2): indCoop diferente de 0 só nesta natureza | validado |
| `s1000_natureza_indpertirrf` | 126-0 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 8) | validado |
| `s1000_natureza_indpertirrf` | 127-9 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 8) | validado |
| `s1000_natureza_indpertirrf` | 129-5 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 8) | validado |
| `s1000_natureza_indpertirrf` | 130-9 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 8) | validado |
| `s1000_classtrib_inddesfolha_1` | 02 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3): indDesFolha = 1 só com estas classificações | validado |
| `s1000_classtrib_inddesfolha_1` | 03 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3): indDesFolha = 1 só com estas classificações | validado |
| `s1000_classtrib_inddesfolha_1` | 99 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 3): indDesFolha = 1 só com estas classificações | validado |
| `s1000_classtrib_indopccp` | 07 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 4) | validado |
| `s1000_classtrib_dados_isencao` | 80 | booleano | verdadeiro | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 9): dadosIsencao obrigatório só nesta classificação | validado |
| `esocial_dttrans11096_minima` | --- | data | 21/11/2005 | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (documento 270, item 7): dtTrans11096 posterior a esta data | validado |
| `esocial_data_minima_evento` | --- | data | 01/01/1890 | 01/12/2026 | 31/12/9999 | Esquema S-1.3 (TS_dt1890) | validado |
| `esocial_lote_max_eventos` | --- | inteiro | 50 | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 (lote de até 50 eventos; documento 277) | validado |
| `esocial_soap_max_kb` | --- | inteiro | 750 | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 (mensagem SOAP de até 750 KB; documento 277) | validado |
| `esocial_tls_cifras` | TLS_RSA_WITH_AES_128_GCM_SHA256 | booleano | verdadeiro | 24/06/2024 | 31/12/9999 | Manual do Desenvolvedor v1.16 (cifras aceitas desde 24/06/2024) | validado |
| `esocial_tls_cifras` | TLS_RSA_WITH_AES_256_GCM_SHA384 | booleano | verdadeiro | 24/06/2024 | 31/12/9999 | Manual do Desenvolvedor v1.16 (cifras aceitas desde 24/06/2024) | validado |
| `esocial_tls_cifras` | TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256 | booleano | verdadeiro | 24/06/2024 | 31/12/9999 | Manual do Desenvolvedor v1.16 (cifras aceitas desde 24/06/2024) | validado |
| `esocial_tls_cifras` | TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384 | booleano | verdadeiro | 24/06/2024 | 31/12/9999 | Manual do Desenvolvedor v1.16 (cifras aceitas desde 24/06/2024) | validado |
| `esocial_ws_endereco` | producao.envio | texto | webservices.envio.esocial.gov.br | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 (só o servidor; o caminho de cada serviço vem do pacote de comunicação) | validado |
| `esocial_ws_endereco` | producao.consulta | texto | webservices.consulta.esocial.gov.br | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 | validado |
| `esocial_ws_endereco` | producao.download | texto | webservices.download.esocial.gov.br | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 | validado |
| `esocial_ws_endereco` | producao_restrita | texto | webservices.producaorestrita.esocial.gov.br | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 (o servidor da Produção Restrita) | validado |
| `esocial_hist_ws_acessos_dia` | --- | inteiro | 10 | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_itens_por_resposta` | --- | inteiro | 50 | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_intervalo_max_dias` | --- | inteiro | 31 | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 1 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 2 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 3 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 4 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 5 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 6 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_dias_bloqueados` | 7 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_ws_atraso_minimo_horas` | --- | inteiro | 1 | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16, seções 7.7 e 7.8 (documento 277) | validado |
| `esocial_hist_web_pedidos_dia` | --- | inteiro | 36 | 01/08/2026 | 31/12/9999 | Manual do usuário web de 2023 (documento 277); a conferir no manual mais novo | provisorio |
| `esocial_hist_web_intervalo_max_dias` | --- | inteiro | 185 | 01/08/2026 | 31/12/9999 | Manual do usuário web de 2023 (documento 277); a conferir no manual mais novo | provisorio |
| `esocial_hist_web_max_eventos` | --- | inteiro | 200000 | 01/08/2026 | 31/12/9999 | Manual do usuário web de 2023 (documento 277); a conferir no manual mais novo | provisorio |
| `esocial_hist_web_atraso_minimo_dias` | --- | inteiro | 2 | 01/08/2026 | 31/12/9999 | Manual do usuário web de 2023 (documento 277); a conferir no manual mais novo | provisorio |
| `esocial_hist_web_retencao_dias` | --- | inteiro | 7 | 01/08/2026 | 31/12/9999 | Manual do usuário web de 2023 (documento 277); a conferir no manual mais novo | provisorio |
| `esocial_tpamb_aceito` | 1 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 (tpAmb 1 = produção); D-N759 | validado |
| `esocial_tpamb_aceito` | 2 | booleano | verdadeiro | 01/08/2026 | 31/12/9999 | Manual do Desenvolvedor v1.16 (tpAmb 2 = produção restrita); D-N759 (7, 8 e 9 não são oferecidos) | validado |

*Revisão 68 --- carga: domínio parametro_vigente (49 valores) e Cad_Parametro_Vigente (104 linhas).*


43\. Anexo --- Documentos 281, 282 e 283: auditoria universal (entidades novas da revisão 69)

Revisão 69 do dicionário (consolidação de 04/12/2026, «consolidar» de Alberto): dos documentos 281, 282 e 283 (D-N764 a D-N769; as **Q282-1 a Q282-12**, as **Q283-1 a Q283-4** e as **Q281-2 a Q281-5**, todas aprovadas pela recomendação). **A auditoria tem três partes, todas independentes das tabelas de origem: a trilha de alteração (quem, quando, o quê, com histórico completo), a rastreabilidade como grafo (de onde veio e para onde foi) e a transmissão (o que saiu, o que a autoridade respondeu).** Esta seção traz as duas primeiras e a restauração; a transmissão está no documento 10, seção 63.

43.1. Regras gerais (documento 282, seções 2 e 3)

**Não há coluna de autoria nas tabelas.** A convenção das quatro colunas (`Criado_Em`, `ID_Agente_Criacao`, `Alterado_Em`, `ID_Agente_Alteracao`) do documento 280 **foi retirada** (Q282-1): coluna guarda um estado, não uma história, e vai embora com o registro apagado. «Criado por», «criado em», «alterado por último», «alterado em» e «número de alterações» são **leituras da trilha** (o primeiro e o último evento do registro). Se o desempenho pedir, cria-se **um índice derivado e reconstruível** a partir da trilha, **nunca** uma fonte da verdade. Os campos de autoria **de negócio** (`ID_Usuario_Confirmacao`, `ID_Usuario_Decisao`, `ID_Gestor_Registro`…) **ficam**: dizem quem decidiu, não quem gravou.

| **Regra** | **Efeito** |
|---|---|
| **Independência da origem** | O registro auditado é referenciado por **entidade (texto) e identificador (texto), nunca por chave estrangeira**. Apagar ou alterar a origem **não toca** a trilha, o grafo nem a transmissão. |
| **Histórico completo** | Todo evento fica; o registro que muda 100 vezes tem 100 eventos, numerados em `Sequencia_Registro`. **Criação** = uma linha por campo com o valor novo; **alteração** = só os campos que mudaram; **exclusão** = uma linha por campo com o valor anterior (a imagem completa). Repetir a trilha em ordem de `Sequencia_Registro` reconstrói o registro **em qualquer data**, inclusive o que já não existe. |
| **Exclusão também é evento** | Apagar um registro grava o evento e a imagem completa **antes de apagar**, na mesma transação. Sem a gravação, a exclusão é recusada. |
| **Só a regra de guarda apaga** | Nenhuma tela, rotina ou cascata apaga linha de auditoria. Só o descarte pelo prazo de guarda, com registro próprio (quem, quando, o quê, pelo quê). Fiscalização em curso suspende o descarte. |
| **Mesma transação** | A trilha é gravada pela camada de persistência **na mesma transação** do dado: se o dado gravou, a trilha gravou; se a trilha falhou, o dado não grava. |
| **Alteração por fora do sistema** | **Gatilhos no banco como segunda rede**, e acesso direto ao banco de produção só por conta registrada (Q282-2). |
| **Inviolabilidade** | Cada evento leva o hash do anterior, **por empresa**, com conferência periódica que recalcula e acusa (Q282-11). |
| **Dado sensível** | O valor de campo de `Cad_Dado_Sensivel` com `Mascarar_Por_Padrao` é **guardado cifrado**, aparece só a quem tem `ver_dado_sensivel` e **volta cifrado** na restauração. O catálogo vira a **lista única** do que é mascarado também na trilha. |
| **Nível da trilha** | Valor anterior e novo de **todo campo de toda entidade alterável** (Q282-8, responde a Q246-3), com exceção por parâmetro (`auditoria_nivel_trilha`: `campo`, `cabecalho` ou `nenhum`; `nenhum` só nas tabelas técnicas, que **já são o próprio registro**). |
| **Agente automático** | Todo `ID_Usuario…` do dicionário aceita um agente, que é uma linha de `Cad_Usuario` (`Tipo_Agente`, `Nome_Agente`, `ID_Usuario_Responsavel` obrigatório). Quando uma pessoa dispara algo que o sistema executa sozinho, o autor das linhas é o agente e o evento guarda também `ID_Usuario_Em_Nome_De` (Q282-9). |
| **Dado migrado** | O que for migrado de outro sistema entra **sem histórico anterior**: a trilha começa na migração, com o evento de importação como origem. Registro apagado antes da trilha não tem imagem e não se restaura. |

43.2. A trilha de alteração (documentos 280, seção 3.3, e 282, seção 2.2)

Mov_Auditoria_Evento

Seção 43.2 (documentos 280, 282 e 283). Um evento é **uma ação de um autor num momento**: criar, alterar, estornar, aprovar, importar, transmitir, excluir, restaurar. Uma tela que mexe em 40 linhas gera **um evento por registro**, todos com o mesmo `ID_Evento_Correlacao`; uma ação automática que nasce de outra aponta para ela em `ID_Evento_Causa`. **É daqui que sai a cadeia «este lançamento automático nasceu daquela importação, que fulano disparou».** Guarda quem, quando, o quê e por quê; os valores ficam em `Mov_Auditoria_Alteracao`. **Imutável.**

*Vigência: não --- evento imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Evento** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | A empresa do registro afetado, quando houver. |
| **ID_Filial** | *referência (Cad_Filial), opcional* | A filial do registro afetado, quando houver. Serve ao escopo de quem pode ver o evento. |
| **Data_Hora** | *data/hora* | Quando aconteceu, do servidor (UTC). Nunca vem da tela. |
| **ID_Usuario** | *referência (Cad_Usuario)* | **Quem executou**: pessoa ou agente automático (`Cad_Usuario.Tipo_Agente`). |
| **Nome_Usuario_Registrado** | *texto* | **O nome e o login do autor na hora do ato**. Fica legível mesmo que o usuário seja inativado ou alterado depois (documento 282, seção 2.2). |
| **ID_Usuario_Em_Nome_De** | *referência (Cad_Usuario), opcional* | A pessoa que desencadeou a ação automática. Vazio quando o autor já é a pessoa ou quando foi agendamento (nesse caso responde o `ID_Usuario_Responsavel` do agente). |
| **ID_Tipo_Acao** | *referência (Cad_Classe_Sistema, domínio = tipo_acao_auditoria)* | O que foi feito. |
| **ID_Canal** | *referência (Cad_Classe_Sistema, domínio = canal_acao_auditoria)* | Por onde: tela, API, importação, lote agendado, portal, Motor de Regras, integração externa. |
| **Modulo** | *texto* | O módulo, com o mesmo nome de `Cad_Permissao.Modulo`. Serve à permissão da consulta. |
| **Entidade** | *texto* | A entidade do registro afetado, **por texto**. **Sem chave estrangeira para a origem**: apagar ou alterar a origem não toca a trilha. |
| **ID_Registro** | *referência genérica* | O identificador do registro afetado, **por texto**, sem FK. Junto com `Entidade` e `Sequencia_Registro` é a chave de negócio do evento. |
| **Rotulo_Registro** | *texto* | **Como o registro se chamava na hora** («NF-e 1234, série 1, fornecedor X»). Legível mesmo que o registro seja apagado ou renomeado. |
| **Sequencia_Registro** | *inteiro* | **O número da alteração daquele registro**: 1 na criação, 2 na primeira alteração, 100 na centésima. Único por entidade e registro. Permite reconstruir o registro em qualquer ponto e achar buracos. |
| **ID_Evento_Correlacao** | *referência (Mov_Auditoria_Evento), opcional* | O primeiro evento da mesma operação do usuário (uma tela, um lote). Vazio no primeiro. É por ele que se acha tudo o que uma operação fez (restauração, operação inteira). |
| **ID_Evento_Causa** | *referência (Mov_Auditoria_Evento), opcional* | O evento que **provocou** este (cadeia automática: «este lançamento nasceu daquela importação»). |
| **ID_Evento_Revertido** | *referência (Mov_Auditoria_Evento), opcional* | **Revisão 69 (documento 283).** O evento que esta restauração ou reversão desfez. Restaurar é sempre um **ato novo**: o evento de exclusão fica, e o novo aponta para ele. É permitido reverter a reversão. |
| **Versao_Dicionario** | *texto* | **Revisão 69 (documento 283, R8).** A versão do dicionário em que o evento foi gravado. Na restauração, o campo que mudou de nome ou saiu é mapeado por essa versão; o que não tem mais destino aparece na simulação como «campo sem destino». |
| **Motivo** | *texto, opcional* | O **porquê**. Obrigatório nas ações marcadas no parâmetro `auditoria_exige_motivo` (estorno, cancelamento, reabertura, substituição de vigência, exclusão, restauração e reversão). |
| **ID_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A aprovação da Régua que autorizou a exceção, o override ou a restauração (parâmetro `auditoria_restauracao_exige_aprovacao`), quando houve. |
| **Referencia_Execucao** | *texto, opcional* | A execução que fez a ação (número do lote, do agendamento, **versão do programa**). |
| **Identificador_Sessao** | *texto, opcional* | A sessão do usuário. |
| **Origem_Rede** | *texto, opcional* | O endereço de rede. Dado pessoal: só aparece com a permissão `ver_dado_sensivel`. |
| **Hash_Anterior** | *código (64), opcional* | O `Hash_Evento` do evento anterior da mesma sequência **da empresa**. Vazio no primeiro. |
| **Hash_Evento** | *código (64)* | O resumo (SHA-256) dos campos deste evento mais o `Hash_Anterior`. Adulterar ou apagar um evento quebra a sequência dali em diante; uma rotina periódica recalcula e acusa. |

*Revisão 69 --- entidade nova: Mov_Auditoria_Evento (25 campos: os 20 do documento 280, mais Sequencia_Registro, Rotulo_Registro e Nome_Usuario_Registrado do 282 e ID_Evento_Revertido e Versao_Dicionario do 283).*

Mov_Auditoria_Alteracao

Seção 43.2. **Uma linha por campo que mudou** num evento, com o valor anterior e o novo. Vale para a criação (anterior vazio), a alteração e a exclusão (novo vazio; a imagem completa do registro apagado). **Imutável.**

*Vigência: não --- imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Alteracao** | *identificador* | --- |
| **ID_Evento** | *referência (Mov_Auditoria_Evento)* | O evento a que a mudança pertence. |
| **Campo** | *texto* | O nome do campo, como no dicionário (na versão registrada no evento). |
| **Valor_Anterior** | *texto, opcional* | O valor antes. Vazio na criação. **Na exclusão, uma linha por campo com o valor anterior: a imagem completa do registro apagado.** |
| **Valor_Novo** | *texto, opcional* | O valor depois. Vazio quando o campo foi esvaziado e na exclusão. |
| **Valor_Cifrado** | *booleano* | Verdadeiro quando os dois valores estão cifrados por serem dado sensível (campo de `Cad_Dado_Sensivel` com `Mascarar_Por_Padrao`). O valor cifrado **volta cifrado** na restauração. |

*Revisão 69 --- entidade nova: Mov_Auditoria_Alteracao.*

43.3. A rastreabilidade como grafo (documento 282, seção 3)

**Nó** = um registro (entidade e identificador). **Aresta** = «este nó veio daquele», com a natureza da relação e, quando fizer sentido, a parte do valor que veio. Um nó pode ter **vários pais e vários filhos**; **não há «nível» fixo**: o mesmo nó é alcançado por caminhos de tamanhos diferentes (a nota vai do fiscal direto ao contábil, ou do fiscal ao estoque e do estoque ao contábil). **`Mov_Rastreio_Vinculo` é a única fonte do grafo:** cada aresta é **gravada na hora** em que a ligação nasce, na mesma transação do dado, com a entidade, o identificador, o rótulo e o módulo das duas pontas, independente das duas tabelas (Q282-3). **Quem grava é o motor, não o módulo**: o catálogo `Cad_Rastreio_Relacao` diz ao motor quais campos e tabelas geram arestas; onde o dado é **calculado** o módulo informa as arestas e o `Valor_Contribuido`. **Módulo novo só é aceito com as relações no catálogo.** **Desfazer é gravar**: se o campo de referência muda ou o registro é apagado, grava-se uma aresta `desfazer` que aponta para a original; a original nunca é apagada nem editada, e o grafo na data X pode ser reconstituído. Uma restauração **grava de novo** as arestas do registro (R10).

| **Regra da consulta** | **Efeito** |
|---|---|
| **Resultado em grafo** | A consulta devolve **nós e arestas**; a tela mostra cada nó **uma vez**, com todas as suas arestas de entrada e saída. |
| **Dois sentidos** | **Precedentes** (para trás), **dependentes** (para frente) ou **ambos**, a partir de qualquer nó. |
| **Caminhos** | A tela lista **todos os caminhos** entre dois nós e destaca o de maior valor contribuído. |
| **Ciclo** | Se a consulta volta a um nó já visitado, **marca o ciclo** e não repete (por exemplo, o estorno que refaz o lançamento). |
| **Limite** | `rastreio_profundidade_maxima` (10, provisório) vale **por caminho**; o que passa do limite aparece como «há mais». |
| **Filtro** | Por módulo, por natureza da relação e por período. |
| **Nó sem permissão** | Aparece como «registro de outro módulo, sem permissão», **sem dado**, e **só o caminho que passa por ele para ali**: os outros caminhos continuam (Q282-4). |
| **Permissão** | O usuário vê um nó se tem `visualizar` no módulo do nó, está no escopo (`Cad_Usuario_Escopo`) e tem a ação de rastreio do sentido pedido (`rastrear_origem`, `rastrear_consequencia`). O histórico de alteração exige `ver_historico_alteracao`. |
| **Administrador** | `Cad_Perfil.Acesso_Total` vê todos os nós e todo o histórico, **mas toda consulta fica registrada** em `Mov_Auditoria_Consulta` (Q282-10). |
| **Volume** | Gravar cada aresta cria muitas linhas; contenção por partição por empresa e ano, descarte pela guarda e **nenhuma aresta para tabelas técnicas**. |

Cad_Rastreio_Relacao

Seção 43.3. **Uma linha por relação entre duas entidades**: «`Mov_Titulo` nasce de `Mov_Nota_Fiscal_Entrada`, pelo campo tal». Diz **ao motor** onde descobrir as arestas. A carga inicial **sai do próprio dicionário por script** (cada campo de referência é uma relação candidata; os genéricos e as tabelas de origem são classificados à mão); **não faz parte desta revisão** (ver o documento 284). Módulo novo só é aceito quando registra as suas relações.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Rastreio_Relacao** | *identificador* | --- |
| **ID_Rastreio_Relacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Rastreio_Relacao_Versao). ID_Rastreio_Relacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Entidade_Origem** | *texto (200) --- identidade* | A entidade de onde o dado vem (a **precedente**). |
| **Entidade_Derivada** | *texto (200) --- identidade* | A entidade que nasce, é calculada ou muda por causa dela (a **dependente**). |
| **Campo_Ligacao** | *texto (200), opcional --- identidade* | O campo da derivada que aponta para a origem. Vazio quando a ligação é por tabela de origem ou informada pelo módulo. |
| **Modulo_Origem** | *texto* | O módulo da origem, para a permissão. |
| **Modulo_Derivada** | *texto* | O módulo da derivada, para a permissão. |
| **ID_Tipo_Relacao** | *referência (Cad_Classe_Sistema, domínio = tipo_relacao_rastreio)* | A natureza da relação. |
| **Forma_Ligacao** | *enumeração {campo_de_referencia, tabela_de_origem, informada_pelo_modulo}* | **Como o motor descobre a aresta** (não onde a consulta a lê): pelo campo `Campo_Ligacao`; por uma tabela de origem que já existe (por exemplo `Mov_Reinf_Evento_Origem`); ou informada pelo módulo quando o dado é calculado (apuração que soma 300 notas, rateio). |
| **Entidade_Ligacao** | *texto, opcional* | A tabela de origem usada, quando `Forma_Ligacao` = `tabela_de_origem`. |
| **Rotulo** | *texto* | Como a relação aparece na tela de rastreio («Título a pagar gerado pela nota de entrada»). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 69 --- entidade nova: Cad_Rastreio_Relacao.*

Mov_Rastreio_Vinculo

Seção 43.3. **Uma aresta do grafo**: «este destino veio daquela origem», com a parte do valor que veio. Gravada pelo motor na mesma transação do dado. **Imutável**: desfazer é gravar outra aresta com `Operacao` = `desfazer`.

*Vigência: não --- imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Vinculo** | *identificador* | --- |
| **Operacao** | *enumeração {criar, desfazer}* | `criar`: a aresta nasceu. `desfazer`: a ligação deixou de existir (o campo de referência mudou ou o registro foi apagado). **A aresta original não é apagada nem editada**; a de desfazer aponta para ela. |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | A empresa da aresta, quando houver (a partição e a guarda são por empresa e ano). |
| **Entidade_Origem** | *texto* | A entidade da origem, por texto, **sem FK**. |
| **ID_Origem** | *referência genérica* | O registro de origem, por texto, sem FK. |
| **Rotulo_Origem** | *texto* | Como a origem se chamava na hora. Legível mesmo se a origem for apagada. |
| **Modulo_Origem** | *texto* | O módulo da origem, para a permissão por nó. |
| **Entidade_Destino** | *texto* | A entidade do destino (o dado derivado), por texto, sem FK. |
| **ID_Destino** | *referência genérica* | O registro derivado, por texto, sem FK. |
| **Rotulo_Destino** | *texto* | Como o destino se chamava na hora. |
| **Modulo_Destino** | *texto* | O módulo do destino, para a permissão por nó. |
| **ID_Tipo_Relacao** | *referência (Cad_Classe_Sistema, domínio = tipo_relacao_rastreio)* | A natureza da relação. |
| **Campo_Destino** | *texto, opcional* | O campo do destino que recebeu o valor, quando a relação é de um valor e não do registro inteiro. |
| **Valor_Contribuido** | *número, opcional* | A parte do valor da origem que entrou no destino. |
| **ID_Vinculo_Desfeito** | *referência (Mov_Rastreio_Vinculo), opcional* | A aresta que esta desfaz (substitui o `ID_Vinculo_Estornado` do documento 280). **Vigente** é a aresta de `criar` que nenhuma de `desfazer` aponta. |
| **ID_Evento** | *referência (Mov_Auditoria_Evento)* | O evento da trilha que criou a aresta (autor, momento, causa). |

*Revisão 69 --- entidade nova: Mov_Rastreio_Vinculo (16 campos e 4 FK).*

Mov_Auditoria_Consulta

Seção 43.3. Quem consultou a rastreabilidade ou o histórico de um registro, quando e quanto viu, **inclusive o administrador**. Serve a auditar quem audita. O acesso a dado sensível continua em `Mov_Acesso_Dado_Sensivel`. **Imutável.**

*Vigência: não --- imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consulta** | *identificador* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem consultou. |
| **Data_Hora** | *data/hora* | Quando. |
| **Tipo_Consulta** | *enumeração {precedentes, dependentes, historico_alteracao, simulacao_restauracao}* | O que foi pedido. `simulacao_restauracao` (revisão 69, documento 283, R4): toda restauração tem simulação, e a simulação também fica registrada. |
| **Entidade** | *texto* | A entidade do registro de partida. |
| **ID_Registro** | *referência genérica* | O registro de partida. |
| **Profundidade_Maxima** | *inteiro, opcional* | A profundidade pedida. |
| **Como_Administrador** | *booleano* | Verdadeiro quando o acesso veio do `Acesso_Total` e não das ações comuns. |
| **Quantidade_Nos** | *inteiro* | Quantos nós foram mostrados. |
| **Quantidade_Nos_Ocultos** | *inteiro* | Quantos nós ficaram ocultos por falta de permissão. |

*Revisão 69 --- entidade nova: Mov_Auditoria_Consulta.*

43.4. A restauração do que foi apagado (documento 283, seção 2)

**Guardar sem poder devolver não é rollback.** A imagem da exclusão (43.1) é devolvida por **três operações**, todas com a mesma regra: **restaurar é um ato novo, nunca um apagamento da história** (Q283-1). O evento de exclusão fica; a restauração é **outro evento**, com `ID_Evento_Revertido` apontando para o desfeito. A trilha mostra: criou (1), alterou (2 a 5), apagou (6), restaurou (7). É permitido reverter a reversão.

| **Operação (ação em `tipo_acao_auditoria`)** | **O que faz** |
|---|---|
| `restaurar_registro` | Recria o registro a partir da imagem da exclusão, **com o mesmo identificador**. |
| `reverter_alteracao` | Devolve o registro ao estado de uma `Sequencia_Registro` anterior (só os campos que mudaram desde então). |
| `reverter_operacao` | Desfaz tudo o que uma operação fez, achada pelo `ID_Evento_Correlacao`; com os efeitos que ela provocou, se o usuário quiser, pela cadeia `ID_Evento_Causa` (Q283-4). |

| **Regra** | **Efeito** |
|---|---|
| **R1. Mesmo identificador, nunca reaproveitado** | Um identificador apagado **nunca é dado a outro registro**. |
| **R2. Mesmas regras da criação** | A restauração **valida como registro novo** (obrigatórios, referências, período fechado, regras do módulo e do Motor de Regras). Se uma regra recusa, não acontece. Ninguém restaura para escapar de um bloqueio. |
| **R3. Pai antes do filho** | O que foi apagado na **mesma operação** é recriado na ordem das dependências; o pai apagado em **outra operação** tem de ser restaurado primeiro (a tela avisa). |
| **R4. Simulação antes** | Toda restauração tem simulação: o que será recriado, revertido, os conflitos e o que depende do registro (pelo grafo e pela cadeia de causa). Só executa depois da confirmação. A simulação fica em `Mov_Auditoria_Consulta` (`simulacao_restauracao`). |
| **R5. O que saiu do ERP não volta** | Um envio a uma autoridade, um pagamento no banco, um e-mail **não são desfeitos**: a tela **avisa** que cabe nova transmissão (retificação) e **não a faz sozinha**. A restauração lista os efeitos que a exclusão provocou e oferece **reverter com os efeitos** (Q283-4). |
| **R6. Permissão, motivo e aprovação** | Ações `restaurar_registro` e `reverter_alteracao` em `Cad_Permissao`, **por módulo**; **motivo obrigatório**; aprovação da Régua conforme o parâmetro `auditoria_restauracao_exige_aprovacao` (valor inicial: exigida em Contabilidade e Fiscal e em Folha e RH; Q283-3). `Acesso_Total` pode, com a consulta e o ato registrados. |
| **R7. Dado sensível** | O valor cifrado **volta cifrado**; só quem tem `ver_dado_sensivel` o vê na simulação. |
| **R8. Dicionário que mudou** | `Versao_Dicionario` no evento: o campo que mudou de nome ou saiu é mapeado pela versão do evento; o que não tem destino aparece como «campo sem destino» e o usuário decide. |
| **R9. Prazo** | Só se restaura **enquanto a imagem existir**: parâmetro `auditoria_restauracao_prazo_dias`, valor inicial igual ao prazo de guarda (Q283-2). Para o registro transmitido a imagem acompanha a guarda do arquivo. |
| **R10. Grafo** | Restaurar um registro grava de novo as arestas dele; a aresta `desfazer` da exclusão **fica** na história. |
| **R11. Não é o caminho normal** | O caminho normal de correção continua sendo **estorno e nova versão**; a restauração é a rede de segurança para o que foi apagado. |

43.5. Domínios novos (valores do `Cad_Classe_Sistema`, Carga69)

Revisão 69 (documentos 280, 282 e 283): **5 domínios, todos abertos e provisórios** (os nomes e os valores são meus). Acrescentei três ações que os documentos usam e a lista do 280 não trazia: `excluiu` (exclusão física, com a imagem completa; o 280 só tinha `excluiu_logicamente`), `tratar_ocorrencia` (o tratamento da recusa é evento da trilha, documento 282, seção 4.2) e `receber_retorno` (o evento do retorno da autoridade, documento 283, seção 3).

| **Domínio** | **Valores** |
|---|---|
| `tipo_acao_auditoria` (20) | `criou`, `alterou`, `estornou`, `cancelou`, `aprovou`, `reprovou`, `importou`, `gerou_automaticamente`, `transmitiu`, `reabriu`, `excluiu_logicamente`, `substituiu_vigencia`, `excluiu`, `tratar_ocorrencia`, `receber_retorno`, `restaurar_registro`, `reverter_alteracao`, `reverter_operacao`, `gerir_segredo`, `usar_segredo` |
| `canal_acao_auditoria` (7) | `tela`, `api`, `importacao`, `lote_agendado`, `portal_externo`, `motor_de_regras`, `integracao_externa` |
| `tipo_relacao_rastreio` (11) | `origem_do_dado`, `gera`, `calcula`, `estorna`, `substitui`, `retifica`, `agrupa`, `rateia`, `comprova`, `transmite`, `decide` |
| `tipo_transmissao` (23) | `nfe`, `nfce`, `cte`, `mdfe`, `nfse_nacional`, `nfse_municipal`, `nfcom`, `evento_dfe`, `esocial`, `reinf`, `dctfweb`, `desif`, `dere`, `efd_contribuicoes`, `efd_icms_ipi`, `ecd`, `ecf`, `simples_nacional`, `integra_contador`, `plataforma_cbs_ibs`, `remessa_bancaria`, `mit`, `fgts_digital` |
| `motivo_retificacao_transmissao` (6) | `erro_de_dado`, `mudanca_de_calculo`, `mudanca_de_base_legal`, `solicitacao_da_autoridade`, `decisao_administrativa_ou_judicial`, `outro` |

43.6. Parâmetros novos (`parametro_vigente`, Carga69)

Revisão 69 (documentos 282 e 283; D-N752): **6 parâmetros novos** no domínio `parametro_vigente` (que passa de 49 para **55 nomes**) e **20 linhas** em `Cad_Parametro_Vigente` (que passa de 104 para **124 linhas**). Tudo `provisorio`, com a fonte a conferir, e **nada escondido no código**: o valor padrão `*` é uma linha carregada e visível.

| **Parâmetro** | **Dono** | **Descrição** |
|---|---|---|
| `auditoria_nivel_trilha` | TI | Chave = a entidade, ou `*` para todas; valor = `campo`, `cabecalho` ou `nenhum`. |
| `auditoria_exige_motivo` | TI | Lista (chave = ação de `tipo_acao_auditoria`): ações em que o motivo é obrigatório. |
| `auditoria_prazo_guarda_meses` | TI | Prazo de guarda da trilha e do grafo, em meses; chave = a entidade, ou `*`. O registro transmitido segue `Cad_Obrigacao_Guarda_Arquivo`. |
| `rastreio_profundidade_maxima` | TI | Profundidade máxima da consulta de rastreio, **por caminho**. |
| `auditoria_restauracao_prazo_dias` | TI | Prazo para restaurar, em dias (inicial igual ao prazo de guarda). |
| `auditoria_restauracao_exige_aprovacao` | TI | Lista (chave = módulo, com o nome de `Cad_Permissao.Modulo`): módulos em que a restauração exige aprovação da Régua. |

| **Parâmetro** | **Chave** | **Tipo** | **Valor** | **Início** | **Fim** | **Fonte da norma** | **Situação** |
|---|---|---|---|---|---|---|---|
| `auditoria_nivel_trilha` | * | texto | campo | 04/12/2026 | 31/12/9999 | Documento 282, seção 3.5 do 280 (D-N766 e D-N769): valor inicial meu (todo campo de toda entidade alterável) | provisorio |
| `auditoria_nivel_trilha` | Mov_Auditoria_Evento | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 280, seção 3.5: tabela técnica que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Mov_Auditoria_Alteracao | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 280, seção 3.5: tabela técnica que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Mov_Rastreio_Vinculo | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 280, seção 3.5: tabela técnica que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Mov_Auditoria_Consulta | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 280, seção 3.5: tabela técnica que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Mov_Motor_Regra_Aplicacao_Log | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 280, seção 3.5: tabela técnica que já é o próprio registro | provisorio |
| `auditoria_exige_motivo` | estornou | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | cancelou | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | reabriu | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | substituiu_vigencia | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | excluiu_logicamente | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | excluiu | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | restaurar_registro | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | reverter_alteracao | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_exige_motivo` | reverter_operacao | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documentos 280 (seção 3.5) e 283 (R6, R11): motivo obrigatório | provisorio |
| `auditoria_prazo_guarda_meses` | * | inteiro | 60 | 04/12/2026 | 31/12/9999 | Documento 282, seção 5: 5 anos, o mesmo do Motor de Regras; prazos por tipo dependem do contador | provisorio |
| `rastreio_profundidade_maxima` | --- | inteiro | 10 | 04/12/2026 | 31/12/9999 | Documento 282, seção 3.2: valor inicial meu | provisorio |
| `auditoria_restauracao_prazo_dias` | * | inteiro | 1825 | 04/12/2026 | 31/12/9999 | Documento 283 (Q283-2): igual ao prazo de guarda (60 meses); mudar um exige mudar o outro | provisorio |
| `auditoria_restauracao_exige_aprovacao` | Contabilidade & Fiscal | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documento 283 (Q283-3): exigida nos módulos fiscal, contábil e folha | provisorio |
| `auditoria_restauracao_exige_aprovacao` | Folha & RH | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documento 283 (Q283-3): exigida nos módulos fiscal, contábil e folha | provisorio |

*Revisão 69 --- carga: 5 domínios novos em `Cad_Classe_Sistema`, 6 valores novos em `parametro_vigente` e 20 linhas de `Cad_Parametro_Vigente`.*


44\. Anexo --- Documento 284: cofre de segredos cifrado (entidade nova da revisão 70)

Revisão 70 do dicionário (consolidação de 04/12/2026, «consolidar» de Alberto, depois da D-N771): **Q284-2** (cofre, senha cifrada e vencimento ativo) e **Q284-1** (trilha das entidades de transmissão), aprovadas pela recomendação. Responde à pergunta de Alberto: o assinador universal precisa guardar o certificado de cada empresa e a senha, a senha **cifrada**, e todo certificado tem vigência.

44.1. Regras (documento 284, seção 5)

| **Regra** | **Efeito** |
|---|---|
| **O cofre é uma entidade** | `Cad_Cofre_Segredo` guarda cada segredo **cifrado** (AES-256-GCM, vetor e versão da chave). Os campos de texto `Referencia_Cofre*` que só apontavam para «um cofre» fora do dicionário passam a apontar para esta entidade (certificado, CSC, CSRT e Client Secret). **Na revisão 71 (D-N773) migraram também os 5 campos da Tesouraria (canal bancário: `ID_Segredo_Client`, `ID_Segredo_Chave_Aplicacao` e `ID_Segredo_Callback`) e da Contabilidade e Fiscal (credencial do PFE e do Integra Contador: `ID_Segredo_Credenciais`, em duas entidades)**: não sobra campo de «onde está o segredo» em texto. |
| **A chave mestra fica fora do banco** | **Num serviço de chaves gerenciado (KMS, com HSM do provedor)**, decisão da Q285-2 (D-N773); só em desenvolvimento pode ser um arquivo protegido do servidor. É **requisito de infraestrutura** do plano de implementação (documento 31). Cada empresa tem **uma chave de dados**, cifrada pela mestra; `Versao_Chave_Dados` diz qual cifrou o segredo. Quem tem acesso ao banco **não** consegue decifrar. |
| **O segredo nunca volta** | Nenhuma consulta, relatório, log, evento da trilha ou resposta de API devolve `Conteudo_Cifrado` decifrado, **nem para o administrador**. O assinador (ou o módulo dono do segredo) o decifra **só em memória**, na hora de assinar ou autenticar, e o descarta. |
| **Cada uso gera evento** | Cada decifragem grava um evento de auditoria (ação `usar_segredo`) **sem o valor**: quem pediu, para que alvo (`Mov_Assinatura`), quando. Troca, rotação e revogação são a ação `gerir_segredo` (com **motivo obrigatório**). |
| **Trilha do cofre sem valores** | `auditoria_nivel_trilha` da entidade = `cabecalho`: a trilha registra **que** o segredo mudou, **nunca** o conteúdo (anterior ou novo). |
| **Quem mexe** | Só o perfil com a ação `gerir_segredo` (`Cad_Permissao.Acao`) cria, troca, rotaciona ou revoga um segredo. O `Acesso_Total` **não** dá acesso ao conteúdo do segredo. |
| **Certificado** | `Cad_Certificado_Digital` guarda o arquivo A1 (`ID_Segredo_Arquivo`, tipo `certificado_pfx`) e a senha (`ID_Segredo_Senha`, tipo `senha_certificado`) como dois segredos. **A3** (token ou cartão): não há arquivo; a senha (PIN) é opcional. `Impressao_Digital` e `Cnpj_Titular` (alfanumérico, D-N751) são lidos do certificado **ao carregar** e conferidos: o CNPJ do titular tem de ser o da empresa (ou haver procuração vigente). |
| **Vencimento ativo** | Parâmetros com vigência (D-N752): `certificado_aviso_dias` (inicial: 60, 30, 15 e 7 dias antes) e `certificado_bloquear_vencido` (inicial: sim). **O campo `Dias_Aviso_Vencimento` do certificado foi retirado**: o aviso é parâmetro, não coluna. Uma **rotina diária** marca `Situacao = vencido` quando `Data_Validade` passa e avisa o responsável de guarda e o contador nos dias do parâmetro. **O assinador recusa certificado vencido em todo uso** (não só no eSocial), com ocorrência clara. |
| **Renovação** | O certificado novo é um registro novo (`ID_Certificado_Substituto` no antigo); o segredo antigo vira `substituido`. Os usos (`Cad_Certificado_Digital_Uso`) são movidos por vigência. |
| **Migração** | Os segredos hoje guardados fora do dicionário entram no cofre pela migração; não se inventa segredo (`Situacao_Dado` provisória). |

44.2. Entidade (documento 284, seção 5)

Cad_Cofre_Segredo

Seção 44.2. **O cofre de segredos cifrado**: o certificado A1 (arquivo), as senhas, o Client Secret, o CSC e o CSRT de cada empresa, **cifrados**, com a versão da chave de dados que os cifrou. Vigência: o segredo tem janela de uso; a troca é versão nova. O conteúdo decifrado **nunca** é devolvido por consulta.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Segredo** | *identificador* | --- |
| **ID_Segredo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Cofre_Segredo_Versao). ID_Segredo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | Empresa dona do segredo. A chave de dados é **uma por empresa**. |
| **ID_Tipo_Segredo** | *referência (Cad_Classe_Sistema, domínio = tipo_segredo_cofre) --- identidade* | O que é o segredo: `certificado_pfx` (o arquivo do certificado A1), `senha_certificado` (a senha do arquivo ou o PIN do A3), `client_secret` (também a senha de acesso do canal bancário), `csc`, `csrt`, `chave_aplicacao` (a chave da aplicação que o banco exige em toda chamada), `segredo_callback` (o segredo que o ERP dá ao banco no retorno por webhook), `credencial_pfe` (o login do PFE e a credencial do Integra Contador) ou `token_api` (o token de acesso de uma API, como o do WhatsApp). Revisão 71: três valores novos; **revisão 72: +`token_api`**. |
| **Descricao** | *texto* | Nome para quem administra («e-CNPJ A1 da matriz», «CSC da NFC-e da filial 2»). **Nunca** o valor nem pedaço dele. |
| **Conteudo_Cifrado** | *texto longo* | O segredo **cifrado**, em base64. Nenhuma consulta, relatório, log, evento da trilha ou resposta de API o devolve; só o assinador (ou o módulo dono do segredo) o decifra, **em memória**, na hora de usar. |
| **Algoritmo_Cifra** | *enumeração {aes_256_gcm}* | Algoritmo de cifra. Valor inicial único; outro algoritmo é valor novo da enumeração. |
| **Vetor_Inicializacao** | *código (64)* | O vetor de inicialização desta cifra (nunca reaproveitado entre dois segredos). |
| **Versao_Chave_Dados** | *código (20)* | Qual versão da chave de dados da empresa cifrou o segredo. A **chave mestra fica fora do banco**, num serviço de chaves ou HSM; a chave de dados da empresa fica cifrada pela mestra. |
| **Data_Rotacao** | *data, opcional* | Última vez em que o segredo foi cifrado de novo (troca da chave de dados) ou substituído. |
| **ID_Participante_Responsavel** | *referência (Cad_Participante), opcional* | Quem responde pela guarda (o responsável que recebe o aviso de vencimento). |
| **ID_Segredo_Substituido** | *referência (Cad_Cofre_Segredo, autorreferência), opcional* | O segredo que este substitui (renovação do certificado, troca de senha). O antigo continua guardado, cifrado, enquanto a guarda exigir. |
| **Situacao** | *enumeração {ativo, substituido, revogado}* | `ativo` = pode ser usado. `substituido` e `revogado` **não podem mais assinar**. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 70 --- entidade nova: Cad_Cofre_Segredo.*

44.3. Domínio novo, parâmetros e carga (Carga70)

Revisão 70 (D-N771): **1 domínio novo, aberto e provisório** (nome e valores meus): `tipo_segredo_cofre` (9; 5 na revisão 70, **+3 na revisão 71** e **+1 na revisão 72**, `token_api`): `certificado_pfx`, `senha_certificado`, `client_secret`, `csc`, `csrt`, `chave_aplicacao`, `segredo_callback`, `credencial_pfe`. **2 ações novas** em `tipo_acao_auditoria` (que passa de 18 para 20): `gerir_segredo` e `usar_segredo`. **2 parâmetros novos** no domínio `parametro_vigente` (de 55 para **57 nomes**) e **7 linhas** em `Cad_Parametro_Vigente` (de 124 para **131 linhas**), tudo `provisorio`.

| **Parâmetro** | **Dono** | **Descrição** |
|---|---|---|
| `certificado_aviso_dias` | TI | Quantos dias antes do vencimento do certificado avisar o responsável e o contador (lista). |
| `certificado_bloquear_vencido` | TI | Se o assinador recusa o certificado vencido em todo uso (sim ou não). |

| **Parâmetro** | **Chave** | **Tipo** | **Valor** | **Início** | **Fim** | **Fonte da norma** | **Situação** |
|---|---|---|---|---|---|---|---|
| `certificado_aviso_dias` | * | texto | 60, 30, 15, 7 | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-2; D-N771): valores iniciais meus | provisorio |
| `certificado_bloquear_vencido` | * | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-2; D-N771): em todo uso | provisorio |
| `auditoria_nivel_trilha` | Mov_Transmissao_Registro | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-1; D-N771): entidade imutável que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Mov_Transmissao_Retorno | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-1; D-N771): entidade imutável que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Mov_Transmissao_Ocorrencia | texto | nenhum | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-1; D-N771): entidade imutável que já é o próprio registro | provisorio |
| `auditoria_nivel_trilha` | Cad_Cofre_Segredo | texto | cabecalho | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-2; D-N771): a trilha diz que mudou, nunca o conteúdo | provisorio |
| `auditoria_exige_motivo` | gerir_segredo | booleano | verdadeiro | 04/12/2026 | 31/12/9999 | Documento 284 (Q284-2; D-N771): motivo obrigatório na troca, rotação e revogação | provisorio |

*Revisão 70 --- carga: 1 domínio novo em `Cad_Classe_Sistema`, 2 valores novos em `parametro_vigente` e 7 linhas de `Cad_Parametro_Vigente`.*

44.4. Revisão 71: os 5 campos restantes migram para o cofre (D-N773)

Revisão 71 do dicionário (consolidação de 04/12/2026, «consolidar» de Alberto): a **Q285-1** (migrar os 5 campos `Referencia_Cofre*` que tinham ficado como texto) e a **Q285-2** (a chave mestra fica num serviço de chaves gerenciado), aprovadas pela recomendação. **Nenhuma entidade nova e nenhum campo a mais**: cada campo de texto é **trocado** por uma referência a `Cad_Cofre_Segredo`.

| **Módulo** | **Entidade** | **Campo que saiu (texto)** | **Campo que entrou (referência ao cofre)** | **Tipo do segredo** |
|---|---|---|---|---|
| Tesouraria | `Cad_Conta_Bancaria_Canal` | `Referencia_Cofre_Segredo` | `ID_Segredo_Client` (opcional) | `client_secret` |
| Tesouraria | `Cad_Conta_Bancaria_Canal` | `Referencia_Cofre_Chave_Aplicacao` | `ID_Segredo_Chave_Aplicacao` (opcional) | `chave_aplicacao` |
| Tesouraria | `Cad_Conta_Bancaria_Canal_Webhook` | `Referencia_Cofre_Callback` | `ID_Segredo_Callback` (opcional) | `segredo_callback` |
| Contabilidade e Fiscal | `Cad_Integra_Contador_Configuracao` | `Referencia_Cofre_Credenciais` | `ID_Segredo_Credenciais` | `credencial_pfe` |
| Contabilidade e Fiscal | `Cad_Destda_Parametro_Uf` | `Referencia_Cofre_Credenciais` | `ID_Segredo_Credenciais` (opcional) | `credencial_pfe` |

**Valores novos de `tipo_segredo_cofre` (de 5 para 8):** `chave_aplicacao`, `segredo_callback` e `credencial_pfe`. O segredo do canal bancário reaproveita `client_secret`. **O `Dias_Aviso_Vencimento` do canal bancário (Tesouraria) fica**: é o aviso de vencimento da credencial do banco, não do certificado. **Chave mestra (Q285-2):** serviço de chaves gerenciado (KMS, com HSM do provedor); arquivo protegido do servidor só em desenvolvimento.

*Revisão 71 --- sem entidade nova: 5 campos trocados por referência ao cofre e 3 valores novos em tipo_segredo_cofre.*

45\. Anexo --- Documento 288: motor de mensagens (nº 62), entidades novas da revisão 72

Revisão 72 do dicionário (consolidação de 07/12/2026, «consolidar» de Alberto, depois da D-N785): o **motor de mensagens** (WhatsApp) do documento 288, versão 6, hoje no destino MO-03. **8 entidades e 109 campos**; **2 são mestres com versão** (`Cad_Msg_Canal` e `Cad_Msg_Modelo`). O WhatsApp começa pela Meta direta, com a conta **no nome da empresa** (MS12); o motor nunca manda texto livre e **sem consentimento não envia** (MS1 e MS3). Os números de seção citados nas regras abaixo são os do documento 288.

45.1. Regras (documento 288, seção 3.4)

| **Regra** | **Efeito** |
|---|---|
| **MS1 (consentimento)** | **Sem consentimento vigente do destinatário para aquela finalidade, a mensagem nasce `barrada`** (`sem_consentimento`) e **não sai**. O consentimento é o `Mov_Lgpd_Consentimento` já existente (nenhuma entidade de aceite nova): o domínio `Meio_Coleta` ganha `whatsapp` e `contrato`, e a Fase 8 ganha a linha de tratamento «comunicação por WhatsApp». |
| **MS2 (saída da lista)** | Quando o cliente responde com a palavra de saída (parâmetro, valor inicial `PARAR`), o motor **revoga** o consentimento (`Data_Revogacao`) e confirma. Vale para todas as finalidades daquele número. |
| **MS3 (modelo)** | Mensagem iniciada pelo ERP **só com modelo `aprovado`** e vigente. O motor **nunca** manda texto livre por conta própria (Q288-4). |
| **MS4 (o que nunca vai; v2, Q288-2)** | **Nada de holerite do colaborador por WhatsApp.** Só **comunicado básico**, do tipo «seu holerite está pronto para consulta na plataforma». O modelo de **folha** é cadastrado **sem anexo** (`Tipo_Cabecalho` nenhum) e **sem variável com valor** (salário, líquido, desconto) ou dado pessoal sensível; o cadastro **recusa** o modelo que descumprir. Modelo com `Contem_Dado_Sensivel` verdadeiro **não envia**. Vale também para dado de saúde e qualquer dado marcado em `Cad_Dado_Sensivel`. |
| **MS5 (anexo)** | O anexo é sempre um **documento do GED**, com o hash conferido no envio. O **boleto** vai pelo PDF A4 do item de cobrança (`ID_Documento_Boleto_Pdf`, R123); o motor **não gera nem recalcula** o boleto. |
| **MS6 (horário; v2, Q288-6)** | A mensagem só sai **dentro de uma janela** de `Cad_Msg_Janela_Envio` (a de maior prioridade que vale para a finalidade e o país), **na hora do fuso escolhido**. Fora dela, o motor **espera** e preenche `Data_Agendada` com a próxima abertura. Aviso urgente **ignora** a janela quando a janela permitir. **Sem janela cadastrada, a mensagem não sai** (o motor não inventa horário): a carga inicial traz uma janela geral provisória das 08:00 às 20:00 no fuso da empresa. |
| **MS7 (idempotência e tentativas)** | Repetir o pedido com a mesma `Chave_Idempotencia` **não cria mensagem nova**. Falha de rede tenta de novo até o parâmetro (valor inicial 3, com espera crescente); falha **definitiva** (número sem WhatsApp, modelo recusado) **não repete** e vira `falhou`. |
| **MS8 (aviso do provedor)** | O aviso de entrega chega por **endereço fixo** do ERP; o motor **confere a assinatura** com o segredo do cofre e grava o evento **mesmo se a conferência falhar** (`Assinatura_Valida` falso, sem efeito sobre a mensagem). Como nem todo provedor reenvia o aviso, o motor também **consulta** o que ficou sem resposta. |
| **MS9 (segredo)** | Token e segredo do aviso ficam **no cofre cifrado** (documento 285). O uso gera o evento `usar_segredo`, sem o valor. |
| **MS10 (histórico no título)** | O histórico de envios do título, do boleto ou do documento (**Q250-57, item b: sim**) é a **consulta** de `Mov_Msg_Mensagem` pela origem. **Nenhum campo novo** no título. |
| **MS11 (mensagem recebida; v2, Q288-3)** | Só serve para a palavra de saída, para abrir a janela de 24 horas e para **registrar** a resposta. **O tempo de guarda do texto bruto é do usuário**: o parâmetro `msg_retencao_texto_recebido_dias` é editável pela empresa, **sem teto fixo no desenho** (valor inicial provisório de 30 dias, que você troca); vencido o prazo, o texto bruto é **apagado** e ficam os dados do evento. |
| **MS12 (a conta é da empresa; v2, Q288-1)** | A conta do WhatsApp e o portfólio da Meta ficam **no nome da Mlegate** (ou da empresa do cliente), **nunca do provedor** (`Titular_Conta` = `empresa`). É o que permite **trocar de provedor sem perder o número**: a Meta **não move o número entre parceiros** nas contas do modelo novo, só deixa **compartilhar a conta** com outro parceiro (seção 3.5). Os **modelos ficam no ERP** (`Cad_Msg_Modelo`), para recriar no destino, já que a migração da Meta **recria** os modelos, não os move. |
| **MS13 (canal aberto; v2, Q288-1)** | O `Tipo_Canal` é domínio aberto: SMS, e-mail ou outro canal entram depois como **plug-ins do mesmo motor**, com os mesmos modelos, consentimento, janela e histórico. **Agora só o WhatsApp.** |

45.2. Entidades (documento 288, seção 3.3)

Cad_Msg_Canal

Seção 45.2. **O canal de mensagens**: a conta de WhatsApp de uma empresa, no provedor escolhido (a Meta direta no começo; o desenho aceita outro provedor sem mudar o motor). O token e o segredo do aviso ficam **no cofre cifrado** (`Cad_Cofre_Segredo`). **A conta é da empresa, nunca do provedor** (regra MS12): é o que permite trocar de provedor sem perder o número.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Canal** | *identificador* | --- |
| **ID_Msg_Canal_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Msg_Canal_Versao). ID_Msg_Canal é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | A empresa dona do número. |
| **Tipo_Canal** | *enumeração {whatsapp}* | Valor inicial único. SMS, e-mail ou outro canal entram depois como **valor novo** da enumeração, plug-in do mesmo motor, com os mesmos modelos, consentimento, janela e histórico (MS13). |
| **ID_Provedor** | *referência (Cad_Classe_Sistema, domínio = provedor_mensagem)* | Define o plug-in: `meta_cloud_api` (a Meta direta, valor inicial) ou `provedor_terceiro`. Domínio aberto e provisório. |
| **Ambiente** | *enumeração {homologacao, producao}* | O ambiente do canal. |
| **Numero_Remetente** | *texto (20) --- identidade* | O número da empresa, no formato internacional. |
| **Id_Conta_Provedor** | *texto (60)* | Identificador da conta **no provedor**. |
| **Id_Numero_Provedor** | *texto (60)* | Identificador do número **no provedor**. |
| **ID_Segredo_Token** | *referência (Cad_Cofre_Segredo)* | O token de acesso, **cifrado** no cofre (tipo `token_api`); nunca em texto (MS9). |
| **ID_Segredo_Callback** | *referência (Cad_Cofre_Segredo)* | O segredo que confere o aviso que o provedor manda ao ERP, **cifrado** no cofre (tipo `segredo_callback`). |
| **Url_Base_Api** | *texto, opcional* | Endereço base da API. **Dado do canal, não do código.** |
| **Url_Webhook_Erp** | *texto, opcional* | O endereço fixo do ERP que recebe o aviso do provedor. |
| **Qualidade_Numero** | *enumeração {verde, amarelo, vermelho, desconhecido}, opcional* | A qualidade do número, informada pelo provedor. |
| **Limite_Mensagens_Dia** | *inteiro, opcional* | O teto de mensagens por dia do número. |
| **Titular_Conta** | *enumeração {empresa, provedor}* | De quem é a conta no WhatsApp. A recomendação é `empresa` (MS12). |
| **Situacao** | *enumeração {ativo, suspenso, encerrado}* | Situação do canal. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Msg_Canal.*

Cad_Msg_Modelo

Seção 45.2. **O modelo de mensagem** aprovado pelo provedor. O motor **só envia modelo `aprovado` e vigente** (MS3) e **nunca manda texto livre por conta própria**. **Leitura minha:** o modelo aprovado no provedor não se edita; **mudar o texto ou as variáveis é cadastrar outro modelo** (outro `Codigo`), e a versão do mestre guarda só a vigência e a situação.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Modelo** | *identificador* | --- |
| **ID_Msg_Modelo_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Msg_Modelo_Versao). ID_Msg_Modelo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Msg_Canal** | *referência (Cad_Msg_Canal) --- identidade* | O canal em que o modelo foi aprovado. |
| **Codigo** | *texto (60) --- identidade* | O nome do modelo no provedor; único por canal e idioma. |
| **Idioma** | *código (10) --- identidade* | O idioma do modelo, por exemplo `pt_BR`. |
| **ID_Tipo_Notificacao** | *referência (Cad_Classe_Sistema, domínio = tipo_notificacao_sistema)* | A finalidade; é o mesmo domínio das notificações por e-mail (`Cad_Participante_Email_Tipo_Notificacao`). |
| **Categoria** | *enumeração {marketing, utilidade, autenticacao}* | A categoria do modelo no provedor. |
| **Texto_Corpo** | *texto longo* | O texto, com as variáveis numeradas. |
| **Tipo_Cabecalho** | *enumeração {nenhum, texto, documento, imagem}* | `documento` é o caso do boleto em PDF. |
| **Situacao_Aprovacao** | *enumeração {rascunho, enviado_aprovacao, aprovado, rejeitado, pausado, desativado}* | A situação do modelo no provedor. Só `aprovado` envia. |
| **ID_Modelo_Externo** | *texto (100), opcional* | O identificador do modelo no provedor. |
| **Motivo_Rejeicao** | *texto, opcional* | O motivo da recusa, quando o provedor recusou. |
| **Contem_Dado_Sensivel** | *booleano* | Verdadeiro: o modelo leva dado sensível; **modelo marcado como sensível não envia** (MS4). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Msg_Modelo.*

Cad_Msg_Modelo_Variavel

Seção 45.2. **As variáveis do modelo** (`{{1}}`, `{{2}}`…): a ordem, o nome, de onde vem o valor e o formato. O modelo de **folha** é cadastrado **sem variável com valor** de salário, líquido ou desconto, e o cadastro recusa o que descumprir (MS4).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Modelo_Variavel** | *identificador* | --- |
| **ID_Msg_Modelo** | *referência (Cad_Msg_Modelo)* | O modelo a que a variável pertence. |
| **Ordem** | *inteiro* | A posição da variável no texto. |
| **Nome** | *texto (60)* | O nome da variável. |
| **Origem_Campo** | *texto (200)* | Qual campo do pedido preenche a variável. |
| **Formato** | *enumeração {texto, moeda, data, numero}* | Como o valor é escrito na mensagem. |
| **Obrigatoria** | *booleano* | Verdadeiro: sem o valor a mensagem não sai. |

*Revisão 72 --- entidade nova: Cad_Msg_Modelo_Variavel.*

Mov_Msg_Mensagem

Seção 45.2. **Toda mensagem, enviada ou recebida**: é o pedido e o histórico ao mesmo tempo. O **histórico de envios de um título, boleto ou documento** é a consulta desta entidade pela origem, sem campo novo no título (MS10). Sem consentimento vigente a mensagem nasce `barrada` (MS1); repetir o pedido com a mesma `Chave_Idempotencia` não cria mensagem nova (MS7).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Mensagem** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa que envia ou recebe. |
| **ID_Msg_Canal** | *referência (Cad_Msg_Canal)* | O canal usado. |
| **Direcao** | *enumeração {enviada, recebida}* | A direção da mensagem. |
| **ID_Msg_Modelo** | *referência (Cad_Msg_Modelo), opcional* | O modelo usado (só na mensagem enviada). |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O destinatário. |
| **ID_Telefone** | *referência (Cad_Participante_Telefone), opcional* | O telefone cadastrado (tipo celular). |
| **Numero_Destino** | *texto (20)* | O número **no momento do envio**, em formato internacional: o histórico não muda se o cadastro mudar. |
| **ID_Tipo_Notificacao** | *referência (Cad_Classe_Sistema, domínio = tipo_notificacao_sistema), opcional* | A finalidade da mensagem. |
| **ID_Consentimento** | *referência (Mov_Lgpd_Consentimento), opcional* | O consentimento usado como prova (nenhuma entidade de aceite nova, MS1). |
| **Origem_Tipo** | *enumeração {titulo_cobranca, boleto, aviso_sistema, documento, portal, aprovacao, outro}* | De onde veio o pedido; é o que mostra o histórico no título (Q250-57, item b). |
| **ID_Origem** | *referência genérica, opcional* | O registro de origem, conforme `Origem_Tipo`. |
| **Chave_Idempotencia** | *texto (80) --- identidade* | **Única**: o mesmo pedido repetido não envia duas vezes (MS7). |
| **Valores_Variaveis** | *texto longo, opcional* | Os valores das variáveis usados no envio. |
| **Texto_Enviado** | *texto longo, opcional* | O texto final enviado. |
| **Situacao** | *enumeração {pendente, enviando, enviada, entregue, lida, falhou, barrada, expirada, cancelada}* | A situação **vem dos avisos do provedor** (`Mov_Msg_Status_Evento`). |
| **Codigo_Erro** | *texto (60), opcional* | O código do motivo da falha ou do bloqueio (por exemplo `sem_consentimento`). |
| **Mensagem_Erro** | *texto, opcional* | O texto do motivo da falha ou do bloqueio. |
| **ID_Mensagem_Externo** | *texto (100), opcional* | O identificador da mensagem no provedor. |
| **Tentativas** | *inteiro* | Quantas vezes o motor tentou (o teto é o parâmetro `msg_max_tentativas`). |
| **Data_Solicitacao** | *data/hora* | Quando o pedido foi feito. |
| **Data_Agendada** | *data/hora, opcional* | A próxima abertura da janela de envio, quando a mensagem espera (MS6). |
| **Data_Envio** | *data/hora, opcional* | Quando saiu. |
| **Data_Entrega** | *data/hora, opcional* | Quando o provedor avisou a entrega. |
| **Data_Leitura** | *data/hora, opcional* | Quando o provedor avisou a leitura. |
| **Valor_Custo** | *número (19,4), opcional* | O custo informado pelo provedor. |
| **ID_Usuario_Solicitante** | *referência (Cad_Usuario), opcional* | Quem pediu, quando foi um usuário. |

*Revisão 72 --- entidade nova: Mov_Msg_Mensagem.*

Mov_Msg_Anexo

Seção 45.2. **O arquivo anexado** à mensagem. O arquivo **já está no GED** (`Cad_Documento`): o motor **não guarda arquivo próprio**, e o hash é conferido no envio (MS5). O boleto vai pelo PDF A4 do item de cobrança.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Anexo** | *identificador* | --- |
| **ID_Msg_Mensagem** | *referência (Mov_Msg_Mensagem)* | A mensagem. |
| **ID_Documento** | *referência (Cad_Documento)* | O documento do GED que vai como anexo. |
| **Nome_Arquivo** | *texto (200)* | O nome do arquivo como o destinatário o recebe. |
| **Tipo_Midia** | *texto (100)* | O tipo de mídia (`application/pdf`, por exemplo). |
| **Tamanho_Bytes** | *número (19,0)* | O tamanho do arquivo. |
| **Hash_Sha256** | *código (64)* | O hash conferido no envio. |
| **Ordem** | *inteiro* | A posição do anexo na mensagem. |
| **ID_Midia_Externo** | *texto (100), opcional* | O identificador da mídia no provedor. |

*Revisão 72 --- entidade nova: Mov_Msg_Anexo.*

Mov_Msg_Status_Evento

Seção 45.2. **Cada aviso que o provedor manda** (enviada, entregue, lida, falhou). **Imutável, com trilha `nenhum`** (como as entidades de transmissão da Q284-1). É a prova do que o provedor disse, e a `Situacao` da mensagem **sai daqui**. O ERP grava o evento **mesmo se a conferência da assinatura falhar** (`Assinatura_Valida` falso, sem efeito sobre a mensagem, MS8).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Status_Evento** | *identificador* | --- |
| **ID_Msg_Mensagem** | *referência (Mov_Msg_Mensagem)* | A mensagem a que o aviso se refere. |
| **Situacao_Recebida** | *texto (60)* | A situação como o provedor a escreveu. |
| **Data_Evento** | *data/hora* | Quando o provedor diz que aconteceu. |
| **Data_Recebimento** | *data/hora* | Quando o ERP recebeu o aviso. |
| **Codigo_Erro** | *texto (60), opcional* | O código de erro do provedor. |
| **Corpo_Bruto** | *texto longo* | O corpo do aviso, como chegou. |
| **Assinatura_Valida** | *booleano* | Se a assinatura conferiu com o segredo do cofre. |
| **Mensagem_Erro** | *texto, opcional* | O texto de erro do provedor. |

*Revisão 72 --- entidade nova: Mov_Msg_Status_Evento.*

Cad_Msg_Janela_Envio

Seção 45.2. **Quando cada tipo de mensagem pode sair** (Q288-6): há mensagem que só pode sair à noite e há destinatários em outros países com outro fuso. **Substitui os dois parâmetros de horário** da primeira versão. **Sem janela cadastrada a mensagem não sai** (MS6); havendo duas janelas que valem, vence a de maior `Prioridade`.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Msg_Janela_Envio** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa. |
| **ID_Tipo_Notificacao** | *referência (Cad_Classe_Sistema, domínio = tipo_notificacao_sistema), opcional* | A finalidade; **vazio vale para todas**. |
| **ID_Pais** | *referência (Cad_Pais), opcional* | O país do destinatário; vazio vale para todos. |
| **Referencia_Fuso** | *enumeração {destinatario, empresa, fixo}* | De **qual fuso** vêm as horas: o do endereço do destinatário (`Cad_Fuso_Horario_Regiao`), o da empresa ou o campo `Fuso_Fixo`. |
| **Fuso_Fixo** | *texto (60), opcional* | O nome do fuso (por exemplo `America/Sao_Paulo`); só com `fixo`. |
| **Hora_Inicio** | *código (5)* | No formato `HH:MM`. |
| **Hora_Fim** | *código (5)* | No formato `HH:MM`. **Fim menor que início atravessa a meia-noite** (janela noturna). |
| **Dias_Semana** | *texto (30)* | A lista dos dias permitidos. |
| **Permite_Urgente** | *booleano* | Verdadeiro: aviso urgente (certificado vencendo, por exemplo) **ignora** a janela. |
| **Prioridade** | *inteiro* | Havendo duas janelas que valem, vence a de maior prioridade (a mais específica). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Msg_Janela_Envio.*

Cad_Fuso_Horario_Regiao

Seção 45.2. **O fuso de cada região**, **com vigência** porque os países mudam o fuso e o horário de verão (D-N752). O Brasil tem **mais de um fuso**, por isso a sigla da UF.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Fuso_Horario_Regiao** | *identificador* | --- |
| **ID_Pais** | *referência (Cad_Pais)* | O país. |
| **Sigla_Uf** | *código (2), opcional* | A UF, quando o país tem mais de um fuso. |
| **Fuso_Iana** | *texto (60)* | O nome do fuso no padrão IANA. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Fuso_Horario_Regiao.*


45.3. Domínios novos, valores novos, parâmetros e carga (Carga72)

Revisão 72 (D-N785): **3 domínios novos, abertos e provisórios** (nomes e valores meus) em `Cad_Classe_Sistema`: `provedor_mensagem` (`meta_cloud_api`, `provedor_terceiro`), `provedor_pagamento_loja` (`picpay`, `celcoin`) e `tipo_operacao_provedor` (`pix_cobranca`, `boleto_pix`, `cartao_credito`, `cartao_debito`, `carteira`, `pagamento_conta`, `recarga`). **Valores novos** em domínios que já existiam: `tipo_notificacao_sistema` (+`notificacao_boleto`, `notificacao_aviso_sistema`, `notificacao_pagamento_loja`), `tipo_segredo_cofre` (+`token_api`; o segredo do cliente e o do aviso usam `client_secret` e `segredo_callback`; o certificado mTLS da Celcoin é o do canal bancário, `certificado_pfx`) e `Mov_Lgpd_Consentimento.Meio_Coleta` (+`whatsapp` e `contrato`, Fase 8). **1 linha provisória a carregar** em `Cad_Lgpd_Tratamento`: «comunicação por WhatsApp» (a finalidade e a base legal ficam para o jurídico confirmar). **4 ações novas** em `Cad_Permissao.Acao`. **Trilha:** `Mov_Msg_Status_Evento` e `Mov_Pgto_Loja_Evento` em `nenhum`; `Cad_Msg_Canal` e `Cad_Pgto_Loja_Canal` em `cabecalho` (a trilha diz que mudou, nunca o segredo).

| **Parâmetro** | **Dono** | **Descrição** |
|---|---|---|
| `msg_max_tentativas` | TI | Quantas vezes o motor tenta de novo uma mensagem com falha de rede. |
| `msg_palavra_saida` | Jurídico | A palavra com que o destinatário sai da lista. |
| `msg_retencao_texto_recebido_dias` | Jurídico | Por quantos dias o texto bruto recebido é guardado (editável pela empresa). |
| `pgto_loja_expiracao_minutos` | Financeiro | A validade inicial da cobrança de loja. |
| `pgto_loja_estorno_aprovacao_valor` | Financeiro | O valor acima do qual o estorno passa pela régua de aprovação. |
| `pgto_loja_consulta_intervalo_segundos` | TI | O intervalo da consulta da cobrança aguardando pagamento. |
| `comissao_prazo_alerta_dias` | Financeiro | O prazo, em dias, para a comissão prevista sem crédito virar `sem_credito`. |
| `comissao_titular_padrao` | Financeiro | De quem é a comissão quando nenhuma regra de titularidade vale (regra de reserva). |
| `esocial_terceiros_convenio_encerrado` | Folha & RH | Os códigos de terceiros por convênio que o eSocial deixou de aceitar (aviso na importação do S-1020). |
| `esocial_lotacao_08_fpas_terceiros` | Folha & RH | O FPAS e os terceiros da lotação tipo 08 (barra se for outro). |

| **Parâmetro** | **Chave** | **Tipo** | **Valor** | **Início** | **Fim** | **Fonte da norma** | **Situação** |
|---|---|---|---|---|---|---|---|
| `msg_max_tentativas` | * | inteiro | 3 | 07/12/2026 | 31/12/9999 | Documento 288 (MS7; D-N779): valor inicial meu; a espera entre tentativas cresce | provisorio |
| `msg_palavra_saida` | * | texto | PARAR | 07/12/2026 | 31/12/9999 | Documento 288 (MS2; D-N779): a palavra que revoga o consentimento | provisorio |
| `msg_retencao_texto_recebido_dias` | * | inteiro | 30 | 07/12/2026 | 31/12/9999 | Documento 288 (MS11; Q288-3): o usuário troca; sem teto fixo no desenho | provisorio |
| `pgto_loja_expiracao_minutos` | * | inteiro | 10 | 07/12/2026 | 31/12/9999 | Documento 288 (Cad_Pgto_Loja_Canal): validade inicial da cobrança | provisorio |
| `pgto_loja_estorno_aprovacao_valor` | * | número | 0 | 07/12/2026 | 31/12/9999 | Documento 288 (PL7): «a definir»; **leitura minha: 0 = todo estorno passa pela régua de aprovação** até você fixar o valor | provisorio |
| `pgto_loja_consulta_intervalo_segundos` | * | inteiro | 60 | 07/12/2026 | 31/12/9999 | Documento 288 (PL4): de quanto em quanto tempo consultar a cobrança aguardando pagamento | provisorio |
| `comissao_prazo_alerta_dias` | * | inteiro | 60 | 07/12/2026 | 31/12/9999 | Documento 288 (PL14, PL18; Q288-12): sem crédito até este prazo, a comissão vira `sem_credito` com alerta | provisorio |
| `comissao_titular_padrao` | * | texto | empresa | 07/12/2026 | 31/12/9999 | Documento 288 (PL17; Q288-17): regra de reserva quando não há linha em `Cad_Comissao_Titularidade` | provisorio |
| `esocial_terceiros_convenio_encerrado` | * | texto | 0067, 0071, 0075 | 01/05/2026 | 31/12/9999 | Documento 274 (seção 5; Q274-1): terceiros por convênio que o eSocial deixou de aceitar; **aviso** na lotação com vigência de 05/2026 em diante | provisorio |
| `esocial_lotacao_08_fpas_terceiros` | 08 | texto | 680 / 0131 | 07/12/2026 | 31/12/9999 | Documento 274 (seção 5; Q274-1): na lotação tipo 08 o FPAS é 680 e os terceiros 0131 (barra) | provisorio |

*Revisão 72 --- carga: 3 domínios novos em `Cad_Classe_Sistema`, 10 valores novos em `parametro_vigente` e 10 linhas de `Cad_Parametro_Vigente`.* **Não entraram nesta revisão (ficam para a carga):** a linha «comunicação por WhatsApp» de `Cad_Lgpd_Tratamento`, os 124 e 269 pares das Tabelas 12 e 22 do eSocial (dependem do Anexo I do MOS, e a carga de `fpas_esocial` e `codigo_terceiros_esocial` ainda não foi conferida com a Tabela 04), as janelas e os fusos iniciais (Q288-6) e os códigos de retorno do provedor (`Cad_Pgto_Loja_Retorno`).

45.4. Texto em chave única (Q287-1)

Revisão 72 (D-N776): **13 campos de texto** que estão em chave única passam a `texto (200)`, para o dicionário e o DDL dizerem a mesma coisa (não muda nenhuma coluna do banco): `Cad_Imposto.Sigla`, `Cad_Dado_Sensivel.Entidade` e `.Campo`, `Cad_Parametro_Efeito_Obrigacao.Quando_Valor`, `Cad_Lmc_Bomba.Numero_Serie`, `Cad_Lgpd_Tratamento.Nome`, `Cad_Politica_Uso_Equipamento.Nome`, `Cad_Conta_Consolidada_Mapa.Codigo_Conta_Empresa`, `Cad_Rastreio_Relacao` (3 campos), `Cad_Transmissao_Familia.Nome` e `Cad_Transmissao_Resultado_Mapa.Valor_Local`.
