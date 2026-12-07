# Auditoria reconstruída da Revisão 68 — Documento 279

*Você escreveu **«proximo passo»**. Entre as opções que eu tinha, escolhi (decisão minha) **reconstruir a auditoria do dicionário**, que se perdeu desde a revisão 66: todos os totais das revisões 66, 67 e 68 eram somas minhas, sem uma medição por trás. Escrevi um programa que **lê os arquivos de módulo e conta sozinho**, e o rodei sobre o dicionário da revisão 68. **Nada foi alterado no dicionário**; este documento só mede e relata.*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resultado em uma frase

**As contas da revisão 68 batem com a medição em quatro dos cinco totais, exatamente:** 1.297 entidades, 15.277 campos, 281 mestres e 392 domínios. **O quinto, as chaves estrangeiras (FK), dá 3.876 contra os 3.875 que declarei: diferença de 1**, que não consegui localizar (seção 4). Nenhuma verificação de integridade encontrou erro; duas deram **avisos informativos** (seção 5).

# 2. Declarado contra medido

| **Medida** | **Declarado (documento 278)** | **Medido (programa)** | **Situação** |
|---|---|---|---|
| Entidades | 1.297 | **1.297** | confere |
| Campos | 15.277 | **15.277** | confere |
| Chaves estrangeiras (FK) | 3.875 | **3.876** | **diferença de 1** |
| Cadastros mestres (com identidade + versão) | 281 | **281** | confere |
| Domínios de `Cad_Classe_Sistema` | 392 | **392** | confere |
| Tabelas físicas previstas (entidades + versões dos mestres) | 1.578 | **1.578** (1.297 + 281) | confere |

**A variação da revisão 68, medida sozinha, também confere.** Medi os arquivos antes e depois da revisão: Fase 0 (+1 entidade, +16 campos, +2 FK), Folha e RH (+3, +57, +15) e Jurídico (+4, +35, +12). **Soma: +8 entidades, +108 campos, +29 FK**, exatamente os +8 e +108 do documento 278.

# 3. Por módulo (revisão 68)

| **Módulo** | **Entidades** | **Campos** | **FK** |
|---|---|---|---|
| 01 Fase 0 (dicionário) | 195 | 2.043 | 479 |
| 02 Planejamento e orçamento | 8 | 51 | 22 |
| 03 Compras | 16 | 266 | 87 |
| 04 Estoque | 22 | 211 | 71 |
| 05 CRM e vendas | 17 | 321 | 106 |
| 06 Produção | 36 | 298 | 105 |
| 07 Expedição | 7 | 45 | 20 |
| 08 Contas a pagar e a receber | 16 | 178 | 63 |
| 09 Tesouraria | 29 | 507 | 79 |
| 10 Contabilidade e fiscal | 742 | 9.215 | 2.250 |
| 11 Folha e RH | 150 | 1.445 | 389 |
| 12 Gestão de contratos | 12 | 159 | 41 |
| 13 Portal do cliente | 1 | 8 | 2 |
| 21 Jurídico | 46 | 530 | 162 |
| **Total** | **1.297** | **15.277** | **3.876** |

# 4. A diferença de 1 nas FK

O programa conta como FK todo campo cujo tipo é «referência (Entidade…)». Resultado: **3.876**. Desses, **3.874** apontam para uma entidade que existe no dicionário e **2** são autorreferências escritas como «referência (esta mesma entidade)»: `Cad_Plano_Referencial_Conta.ID_Codigo_Pai` e `Cad_Estrutura_Demonstrativo_Linha.ID_Linha_Pai`. As outras 66 autorreferências usam o nome da própria entidade e entram na conta normalmente. **Nenhuma FK aponta para entidade inexistente.**

**Leitura minha:** o gerador antigo, que se perdeu, devia tratar algum caso de forma diferente (por exemplo, contar de outro jeito uma dessas duas autorreferências), e o 3.875 já vinha dele na revisão 65 e foi somado por mim nas revisões 66 a 68. Não tenho como confirmar. **Proposta:** daqui em diante o número oficial é o do programa (3.876), e o 3.875 do documento 278 fica corrigido para 3.876. Se você preferir manter o 3.875, é só dizer, mas aí não haveria como reproduzir a conta.

# 5. Verificações de integridade

| **Verificação** | **Resultado** |
|---|---|
| Nome de entidade repetido entre os módulos | 0 |
| Campo repetido dentro da mesma entidade | 0 |
| Primeiro campo que não seja `ID_` | 0 |
| Mestre sem `Vigencia_Inicio`, `Vigencia_Fim` e `Motivo_Vigencia` | 0 |
| `ID_X_Versao` fora do padrão (deve ser o 2º campo e casar com `ID_X`) | 0 |
| FK para entidade que não existe | 0 |
| Domínio usado num campo e ausente da lista de `Cad_Classe_Sistema.Dominio` | 0 |
| **Domínio na lista que nenhum campo usa** | **45 (informativo)** |
| **Entidade sem FK de entrada nem de saída** | **8 (informativo)** |

**Os 45 domínios sem campo.** Estão na lista de `Cad_Classe_Sistema.Dominio`, e quase todos têm carga ou texto de desenho (nenhum está sem menção alguma), mas **nenhum campo com «referência … domínio = X» aponta para eles**. Podem ser domínios criados antes do campo que vai usá-los, ou campos escritos como enumeração em vez de referência. Não afirmo que seja erro: `area_rh`, `bandeira_cartao_dfe`, `canal_analise_risco`, `classificacao_contribuinte_ipi`, `codigo_receita_icms`, `controle_carga`, `forma_pagamento_bpe`, `grupo_documento_opcao_efd`, `indicador_pagamento_documento`, `meio_pagamento_dfe`, `motivo_baixa_titulo_bancario`, `motivo_insucesso_entrega`, `motivo_substituicao_nf3e`, `motivo_substituicao_nfag`, `motivo_substituicao_nfgas`, `natureza_processo_administrativo_efd`, `origem_reembolso_saude`, `produto_usina_sucroalcooleira`, `regime_jornada_esocial`, `resultado_analise_risco_anuente`, `resultado_analise_risco_rfb`, `resultado_tratamento_administrativo`, `selo_controle_ipi`, `situacao_analise_retificacao`, `situacao_conferencia_aduaneira`, `situacao_conferencia_anuente`, `situacao_duimp`, `situacao_licenciamento`, `situacao_pcce_icms`, `tipo_antecipacao_parcelas`, `tipo_chamado_portal`, `tipo_componente_pagamento_frete`, `tipo_cte_efd`, `tipo_desconto_bpe_aereo`, `tipo_despesa_importacao`, `tipo_detalhamento_cprb`, `tipo_documento_anterior`, `tipo_documento_iss_df`, `tipo_equipamento_fiscal`, `tipo_evento_pcce_icms`, `tipo_periodo_entrega`, `tipo_tratamento_icms`, `tipo_utilizacao_credito_icms`, `tipo_vale_pedagio`, `tipo_viagem_bpe_aereo`. **Um deles é da revisão 68: `regime_jornada_esocial`** (tpRegJor, valores 1 a 4). **Aqui é por desenho, não falha:** o tpRegJor não é campo; é derivado de `Motivo_Exclusao_Jornada` pelo parâmetro `esocial_regime_jornada_por_motivo` (documento 11, anexo 35), que é quem usa o domínio. Por isso o programa não vê campo apontando para ele.

**As 8 entidades isoladas** (ninguém aponta para elas e elas não apontam para ninguém): `Cad_Bloco_K_Exigencia_Registro`, `Cad_Cobranca_Parametro`, `Cad_Comex_Codigo`, `Cad_Duimp_Fundamento_Cclasstrib`, `Cad_Rh_Limite_Renda_Dependente_Irrf`, `Cad_Utilidade_Classificacao_Efd`, `Mov_Nota_Fiscal_Fatura_Comercial` e `Mov_Nota_Iss_Df_Complemento`. Catálogos de consulta podem mesmo ser assim; as duas `Mov_` merecem uma olhada, porque um movimento sem ligação com o documento a que pertence é incomum.

# 6. Como o programa conta (para poder repetir)

- **Formato dos arquivos.** O dicionário tem **três formatos de tabela de campos**: a tabela de barras com separador (Fase 0, Contabilidade, Folha), a tabela «simples» do Word, com colunas por posição e linhas quebradas (Fase 0 antiga, Planejamento, Compras, Estoque, CRM, Contratos, Jurídico), e a tabela de barras **sem a linha separadora** nos módulos de Produção, Expedição e Tesouraria. O programa lê os três.
- **Entidade.** Cada tabela cujo cabeçalho é «Campo / Tipo lógico / Descrição» é uma entidade; o nome é a linha com identificador que a antecede.
- **Campo.** Cada linha da tabela com o nome em negrito na primeira coluna.
- **FK.** Cada ocorrência de «referência (Entidade…» no tipo do campo.
- **Mestre.** Entidade que tem o campo «identificador da versão» (`ID_X_Versao`).
- **Domínio.** Cada valor da enumeração do campo `Dominio` de `Cad_Classe_Sistema`.
- **O erro que o programa pegou nele mesmo.** Na primeira versão, o programa descartava o **primeiro campo** das tabelas sem linha separadora (Produção, Expedição e Tesouraria) e contava 15.239 campos, 38 a menos. A diferença sumiu exatamente quando corrigi isso, e foi o que mostrou que a conta de 15.277 estava certa.

O programa se chama `audit.py`, só lê (não grava no dicionário) e imprime os totais, o quadro por módulo e as verificações da seção 5. Rodei-o sobre cópias dos 14 arquivos de módulo.

# 7. O que este documento não mede

- **O DDL.** As chaves estrangeiras físicas, os índices e os comentários do script de criação **não foram recalculados**; a última medição foi na revisão 65 (4.123 FK, 4.211 índices, 12.851 comentários). Isso pede o **gerador do DDL**, que também se perdeu e é o passo seguinte natural (seção 8).
- **O conteúdo.** O programa confere **estrutura**: nome, quantidade, ligação, vigência. Não confere se uma regra está certa, nem se o campo de destino da FK existe com o nome esperado (só que a entidade existe).
- **Os documentos fora dos módulos.** Entidades descritas só em documentos numerados (como o 250, o 252 e o 259) e não copiadas para um módulo não entram na conta. Pelo resultado (1.297 = 1.297), tudo o que está no total declarado está nos arquivos de módulo.

# 8. O que fica aberto

| **Item** | **O que falta** |
|---|---|
| FK: 3.875 ou 3.876 | Você aceitar o número do programa (3.876) como oficial. Não bloqueia nada. |
| 45 domínios sem campo | Decidir, por grupo, se cada um ganha o campo que o usa, se o campo existe como enumeração, ou se o domínio sai. Peço **só a olhada nos 2 de maior risco**: `motivo_baixa_titulo_bancario` (a baixa do boleto) e `tipo_chamado_portal`. O `regime_jornada_esocial` é derivado por desenho (seção 5). |
| 2 entidades `Mov_` isoladas | Conferir a ligação de `Mov_Nota_Fiscal_Fatura_Comercial` e `Mov_Nota_Iss_Df_Complemento` com a nota. |
| Gerador do DDL | Reconstruir (próximo passo que proponho): leitura dos mesmos arquivos para produzir o script de criação, com FK, índices e comentários. |

**Próximos números: D-N763, documento 280.**
