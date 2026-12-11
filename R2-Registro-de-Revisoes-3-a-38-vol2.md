# Registro de revisões e validações (R2), volume 2 de 2: documentos 178, 182, 186, 195, 197, 199, 203

*Mlegate · ERP · 07/12/2026 · versão 2*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 2 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 2 de 2** do **R2**, com os documentos 178, 182, 186, 195, 197, 199, 203. O índice abaixo lista só os relatórios **deste** volume. Os volumes anteriores trazem o resumo e o «Como usar».*

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| B. Revisão 32 | 178 | Consolidação da Revisão 32 — Documento 178 | 20 |
| B. Revisão 33 | 182 | Consolidação da Revisão 33 — Documento 182 | 4 |
| B. Revisão 34 | 186 | Consolidação da Revisão 34 — Documento 186 | 11 |
| B. Revisão 35 | 195 | Consolidação da Revisão 35 — Documento 195 | 12 |
| B. Revisão 36 | 197 | Consolidação da Revisão 36 — Documento 197 | 12 |
| B. Revisão 37 | 199 | Consolidação da Revisão 37 — Documento 199 | 13 |
| B. Revisão 38 | 203 | Consolidação da Revisão 38 — Documento 203 | 11 |

# 3. Os relatórios (continuação)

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
