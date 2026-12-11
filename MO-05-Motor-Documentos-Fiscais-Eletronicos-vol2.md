# MO-05 Motor de Documentos Fiscais Eletrônicos, volume 2: documentos 161, 162, 163, 164, 165, 232, 234, 241, 243, 292

*Mlegate · ERP · 07/12/2026 · versão 3*

*Volume 2 de 2 do **destino MO-05** (motores nº 17 e 18). O volume 1 traz o resumo do desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e os limites. Aqui estão, **inteiros e sem alteração**, os documentos 161, 162, 163, 164, 165, 232, 234, 241, 243 e 292 (este último, a **proposta da NF-e Ouro e da DAO**, acrescentado na versão 3).*

# Origem: documento 161

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): 3 de novembro de 2026.*

## Alterações nas notas fiscais: Ato Técnico Conjunto nº 10/2026 e IT 2025.002 v1.71 — Documento 161

> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 28** (995 entidades, 10.844 campos). Este documento compara o que o **Ato Técnico Conjunto RFB/SUFIS/CGIBS/Diretoria-Executiva nº 10, de 28/10/2026** (DOU de 29/10/2026) e o **Informe Técnico 2025.002 v1.71** (outubro de 2026) trazem com o que o dicionário já guarda. Só entra na revisão 29 depois das suas respostas e do "consolidar".

*Fontes lidas por inteiro: o Ato nº 10 (2 páginas) e o IT 2025.002 v1.71 (13 páginas), enviados por você. Fonte secundária, só para o resumo das notas técnicas (as notas em si **não foram enviadas**): o artigo do portal reformatributaria.com sobre as cinco notas técnicas e a publicação da Inventti sobre a NT 2025.002 v1.53. Dicionário conferido pelo DDL e pelos comentários da revisão 28 e pelo documento 34 (Project).*

Mlegate · Alberto Beyeler · 3 de novembro de 2026

## 1. Resumo

- **O Ato nº 10 aprova dez conjuntos de documentação (incisos I a X).** Entra em vigor e produz efeitos na publicação no DOU (29/10/2026, edição 205-C) e no sítio do CGIBS. Para a **NF-e e a NFC-e**: NT 2025.002 **v1.53** (a do documento 34 era a v1.52), NT 2026.005 **v1.00** (Simples Nacional, **nova** para o projeto), NT 2026.006 **v1.01** (vinculação ao pagamento), NT 2026.007 **v1.11** (contribuinte exclusivo do IBS/CBS) e NT 2026.008 **v1.01** (valor líquido). Para **CT-e, CT-e OS, NFCom, BP-e, NF3e, NFAg e NFGas**: NT 2026.004 **v1.01** e, para CT-e, CT-e OS, NFCom e BP-e, também a NT 2026.005 (Simples). Para a **NF-e ABI** (modelo 77): NT 2026.001 v1.00, IT 2026.003 v1.00 e Tabela de Códigos v1.01. E o **IT 2025.002 v1.71** com a tabela cClassTrib v1.71.
- **O IT 2025.002 v1.71 mexe pouco**: atualização de textos e **ativação do indicador de uso na DIR** (Declaração de Importação de Remessas) para os cClassTrib 410003 e 410999. A versão anterior (v1.70) trouxe os códigos novos 000006, 200055, 200056, 400003, 400004 e 550026 a 550029, mais as colunas novas da tabela de crédito presumido.
- **O dicionário já cobre a maior parte da estrutura**: as colunas da tabela de crédito presumido (`indDecPag`, `indNFe`, `indNFCe`, `indCTe`, `indNFSe`, `pRedTransicaoIBS`), os indicadores do cClassTrib, o vínculo com o pagamento (grupo `gPgtoVinc` e evento 110300), o valor líquido do item e a nota do contribuinte exclusivo do IBS/CBS. O que a NT 2025.002 v1.53 muda (referência de devolução no cabeçalho ou no item) **cabe nas duas entidades de referência que já existem**.
- **Achei 4 pontos de ajuste do dicionário** (seção 3) e **3 conjuntos de notas técnicas que eu preciso ler** para dizer se há campo novo (seção 4). **Contagem proposta: +2 campos (N2 e N4) e 2 correções de texto (N1 e N3); o resto é carga de tabela oficial e conferência.**

## 2. O que cada documento do Ato traz (e o que li)

| Documento | Versão | O que sei | Fonte |
|---|---|---|---|
| NT 2025.002 (NF-e e NFC-e, RTC) | **1.53** | A finalidade de **devolução** volta a aceitar a referência à nota original **no cabeçalho ou no item**; o cabeçalho fica limitado a **uma** ocorrência (regra de validação **B25-40**) | Artigo secundário; a NT **não foi lida** |
| NT 2026.005 (Simples Nacional) | 1.00 (**nova**) | Viabiliza a apuração assistida do Simples na reforma: campos de **regime**, **atividade por item** e **valores de IBS e CBS**; cria um **evento fiscal automático de conformidade** (número não informado no artigo) | Artigo secundário; a NT **não foi lida** |
| NT 2026.006 (vinculação à transação de pagamento) | 1.01 | Grupo `gPgtoVinc` para pagamentos gerados antes da nota; **evento 110300** para vínculo depois da autorização | Artigo secundário; o dicionário usou a v1.00 |
| NT 2026.007 (contribuinte exclusivo do IBS/CBS) | 1.11 | NF-e 55 sem inscrição estadual, autorizada na SVRS; **validação cadastral na LCC-RFB** (lista centralizada de contribuintes) passa a ser obrigatória | Artigo secundário; o dicionário usou a v1.10 |
| NT 2026.008 (valor líquido) | 1.01 | Valor líquido unitário e total do item; grupo do **ICMS previsto em pagamento antecipado** | Artigo secundário; o dicionário usou a v1.00 |
| NT 2026.004 (RTC) | 1.01 | CT-e, CT-e OS, NFCom, **BP-e, NF3e, NFAg e NFGas** | Só o Ato (título e versão); o dicionário usou a v1.00 para CT-e e NFCom |
| NF-e ABI | NT 2026.001 v1.00; IT 2026.003 v1.00; Tabela de Códigos v1.01 | Documento 62 partiu da visão geral (MOC v1.00a) | Só o Ato |
| IT 2025.002 | **1.71** | Seção 7.10 e as seções 2 a 5 (lidas) | Lido por inteiro |

## 3. Pontos de ajuste do dicionário (do que li por inteiro)

| Nº | O que o IT diz | O que o dicionário tem | Proposta |
|---|---|---|---|
| **N1** | **v1.60:** o indicador `ind_gMonoDif` foi **excluído** da tabela cClassTrib | `Cad_Cclasstrib.Indicador_Mono_Dif` (revisão 7, D-N146 e D-N147) | **Não apagar** (histórico). Marcar a descrição "excluído na IT v1.60; sem uso a partir da carga v1.60" e a carga não preenche. **Sem campo novo**, só texto |
| **N2** | **v1.60:** criado o indicador **`ind_gpBioDiferenca`** (grupo da diferença do biocombustível) | Procurei no DDL e nos comentários da revisão 28: **não há campo** | **+1 campo** em `Cad_Cclasstrib`: `Indicador_Grupo_Biocombustivel_Diferenca` (booleano). A regra de preenchimento do grupo na NF-e depende da NT 2025.002 (que não li); fica como marca da classificação, como as demais |
| **N3** | **v1.60 e v1.70:** criados os indicadores de **modelo** `indDIR` e `indDERE` (e `indDUIMP`, já existente), com ativações e desativações por código (v1.70: ativa DIR em 410037; v1.71: ativa DIR em 410003 e 410999; desativa DIR em 200012 e 200033; desativa DERE em 410034; desativa DUIMP em 550021) | `Cad_Cclasstrib_Modelo` guarda **um par (cClassTrib, modelo de documento) com `Permitido`**, o que comporta os três indicadores **se** os modelos `dir`, `dere` e `duimp` existirem no domínio de modelos. O DDL não mostra os valores do domínio | **Conferir** na carga se o domínio de modelo tem `dir` e `dere`; se não tem, **só valor de carga novo** (sem campo). As ativações da v1.71 entram na carga da tabela, com vigência |
| **N4** | A coluna **ANEXO** da tabela cClassTrib passou a usar o **"anexo técnico"** `ZXXXY`: `XXX` é o número do artigo, `Y` o sequencial; **Z = 9** é artigo da LC 214 e **Z = 8** é artigo do regulamento do IBS ou da CBS; a v1.70 incluiu anexo para 200002, 550008 a 550013, 550015 e 550018 | `Cad_Cclasstrib` não tem o campo; `Cad_Lista_Legal_Item` (listas por NCM e NBS) guarda `Fundamento_Legal` em texto, sem o código | **+1 campo** em `Cad_Cclasstrib` (versão): `Codigo_Anexo_Tecnico` (texto de 5 posições, opcional), ; a lista legal correspondente (`Cad_Lista_Legal_Item`) seria achada por esse código na **carga**, sem chave nova. **Recomendação: sim**, porque é o elo oficial entre a classificação e a lista de NCM/NBS que o Motor de Regras usa |

*Contagem desta seção: **+2 campos** (N2 e N4), 2 correções de texto (N1 e N3) e a carga. Se você preferir deixar o anexo técnico só na carga, sem campo, o total cai para +1 (Q161-2).*

**Já cobertos (conferido no DDL e nos comentários da revisão 28; nenhuma mudança):**

- `Cad_Credito_Presumido_Ibs_Cbs`: `Indicador_Declaracao_Pagamento` (`indDecPag`), `Indicador_Uso_Nfe`, `_Nfce`, `_Cte` e `_Nfse`, `Percentual_Reducao_Transicao_Ibs`, `ID_Cclasstrib_Nota_Referenciada` e as datas de vigência da CBS e do IBS. A desativação de "Apropria via NF?" para os códigos 01 e 03 (v1.70) é **carga**.
- `Cad_Cclasstrib`: `Tipo_Receita_Bruta_Sn` (`tpRBSN`), `Tipo_Doacao` (`tpDoacao`, destacado na v1.70), `Indicador_Duimp` e `Indicador_Estorno_Credito`.
- Vínculo com o pagamento: `Mov_Dfe_Vinculo_Pagamento` (`gPgtoVinc`, evento 110300).
- Valor líquido do item: P-14 do documento 34. Contribuinte exclusivo do IBS/CBS: P-17 do documento 34.
- **Alíquotas padrão** (IT, seção 5): **2026** IBS-UF 0,1%, IBS-município 0% e CBS 0,9%; **2027 e 2028** IBS-UF 0,05% e IBS-município 0,05%, **CBS "aguardar legislação"**; **2029 em diante** tudo "aguardar legislação". É a carga de `Cad_Aliquota` com vigência. **Não conferi** a carga atual contra essa tabela.

## 4. O que eu preciso ler para fechar (não foi enviado)

| Item | Por que importa | O que muda se houver campo novo |
|---|---|---|
| **NT 2026.005 v1.00 (Simples Nacional)** | É a única **nova**. O dicionário tem o regime híbrido/unificado do Simples (documentos 33, 36 e 41), os campos `tpRBSN`/`gTribSN` e `ibs_cbs_simples_nacional` (`Mov_Apuracao_Tributo_Item_Complemento`), mas isso veio da NFS-e Nacional. Os campos de **regime**, **atividade por item** e **valores de IBS/CBS** na **NF-e**, e o **evento automático de conformidade**, não aparecem no dicionário | Possível evento novo em `Mov_Dfe_Evento` e campos no item da nota. O Simples entra a partir de **01/01/2027** (cronograma, documento 14) |
| **NT 2026.004 v1.01 (CT-e, NFCom, BP-e, NF3e, NFAg, NFGas)** | O documento 60 deixou **BP-e, NF3e e NFGas** para quando essa NT chegasse; a NFAg e a NFCom ficaram só na **entrada** (D-N141); o BP-e aéreo tem marco em 01/12/2026 | Desenho de entrada do BP-e e da NF3e (que você ainda não pediu) |
| **NT 2025.002 v1.53 (NF-e)** | Só sei o que o artigo resume. A **estrutura de referência cabe** em `Mov_Nota_Fiscal_Saida_Referenciada` (cabeçalho) e `Mov_Nota_Fiscal_Saida_Item_Referencia` (item), então a mudança é **regra de validação** (no máximo uma referência no cabeçalho, B25-40) | Texto de regra; sem campo |
| **NT 2026.006 v1.01, 2026.007 v1.11 e 2026.008 v1.01** | Versões novas das três que o documento 34 já usa (v1.00, v1.10 e v1.00). Pode haver regra ou campo | Conferência contra o P-13, P-14 e P-17 |
| **NF-e ABI: NT 2026.001 v1.00, IT 2026.003 e Tabela de Códigos v1.01** | O documento 62 partiu da visão geral (MOC v1.00a) e a decisão D-N51 foi "só o framework" | Conteúdo da nota fica para depois, como você já decidiu |

## 5. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Revisão 28 (real) | 995 | 10.844 |
| N2 (`Indicador_Grupo_Biocombustivel_Diferenca`) | 0 | +1 |
| N4 (`Codigo_Anexo_Tecnico`), se aprovado | 0 | +1 |
| N1 e N3 | 0 | 0 (texto e carga) |
| **Total deste documento** | **0** | **+2** |

*A revisão 29 prevista no documento 38 (1.004 entidades e 10.988 campos) **não inclui** estes 2 campos; some na consolidação.*

## 6. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q161-1** | Cria o campo `Indicador_Grupo_Biocombustivel_Diferenca` em `Cad_Cclasstrib` (N2) e marca o `Indicador_Mono_Dif` como excluído pela IT v1.60, sem apagar (N1)? | **Sim** |
| **Q161-2** | Cria `Codigo_Anexo_Tecnico` em `Cad_Cclasstrib` (N4), para ligar a classificação à lista de NCM/NBS do anexo? | **Sim** |
| **Q161-3** | Você envia a **NT 2026.005 v1.00** (Simples Nacional) e a **NT 2026.004 v1.01** (CT-e, NFCom, BP-e, NF3e, NFAg e NFGas) para eu desenhar o que faltar? As demais notas (2025.002 v1.53, 2026.006 v1.01, 2026.007 v1.11, 2026.008 v1.01) eu só conferiria contra o que já está desenhado | **Sim**, começando pela 2026.005 |
| **Q161-4** | Você reenvia as fontes que perdi quando o ambiente de trabalho foi reiniciado (a LC 214 sumarizada, o texto do Decreto 12.955 e o PDF da LC 227/2026), para eu refazer os desenhos dos documentos 150 (B5) e 156 (arts. 5º, 57 e 12) e fazer os 157 (B0a), 158 (B3), 159 (43 artigos da LC 227 sem desenho) e 160 (parâmetros das outras obrigações)? | **Sim**; sem as fontes eu não refaço de memória |

## 7. Para o contador

| Id | Pergunta | Tratamento provisório |
|---|---|---|
| **Q161-C1** | Validar a carga de `Cad_Aliquota` contra a tabela de alíquotas padrão da IT v1.71 (2026: 0,1% e 0,9%; 2027 e 2028: IBS 0,05% mais 0,05%, CBS a definir) | Carga provisória; a CBS de 2027 e 2028 entra **vazia** até a legislação |

## 8. Limites

- **Não li nenhuma das notas técnicas**, só o Ato e o IT v1.71. O que escrevi sobre elas vem de dois textos de terceiros (artigo do portal reformatributaria.com e publicação da Inventti), que **não trazem** números de campo, de regra (salvo B25-40) nem de evento (salvo 110300), e nem as datas de vigência.
- A comparação com o dicionário usa o DDL e os comentários da **revisão 28**; não reabri o modelo completo (o ambiente de trabalho foi reiniciado e perdi o arquivo do modelo; recuperei o DDL da sua pasta).
- Os **valores de domínio** (por exemplo, se `dir` e `dere` existem entre os modelos de documento) não aparecem no DDL: ficam como conferência (N3).
- O prazo de homologação e produção da v1.71 (até 30/10/2026) é o da tabela de controle de versões do IT. O **03/11/2026** (schema PL_010f obrigatório em produção) vem do documento 34 e é só lembrete.
- Nada disto foi validado pelo contador.

# Origem: documento 162

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): 3 de novembro de 2026.*

## Informes Técnicos de 03/11/2026: meios de pagamento, CFOP, NCM e NF-e ABI — Documento 162

> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 28** (995 entidades, 10.844 campos). Este documento compara com o dicionário os informes técnicos que você enviou em 03/11/2026 com o texto "notas tecnicas". **Atenção:** são **Informes Técnicos (IT)**, e não as Notas Técnicas que faltam (NT 2026.005, 2026.004 v1.01 e as demais do Ato nº 10; veja a Q161-3 do documento 161).

*Lidos por inteiro: IT 2026.001 v1.01 (3 páginas), IT 2024.001 v2.40 (6 páginas), IT 2023.002 v2.10 (5 páginas) e IT 2026.003 v1.00 da NF-e ABI (3 páginas). O IT 2025.002 v1.71 que veio junto é o mesmo já analisado no documento 161. Os ITs descrevem as tabelas, mas **não trazem as tabelas em si** (a planilha de CFOP, a lista de NCM e a Tabela de Códigos da NF-e ABI ficam nos portais). Dicionário conferido pelo DDL e pelos comentários da revisão 28 e pelos documentos 10 e 62 do Projeto.*

Mlegate · Alberto Beyeler · 3 de novembro de 2026

## 1. Resumo

| IT | O que traz | Efeito no dicionário |
|---|---|---|
| **2026.001 v1.01** (meios de pagamento da vinculação) | Seis códigos válidos para `tpMeioPgto`; qualquer outro é rejeitado (1003) | `Mov_Dfe_Vinculo_Pagamento.ID_Meio_Pagamento` dizia "IT ainda não recebida": agora recebida. **Carga de 6 valores e correção de texto**; sem campo |
| **2023.002 v2.10** (CFOP) | Colunas novas `indExcIBSCBS`, `Título` e `Descrição` | **Os campos já existem** (revisão 40). **Corrigir um texto**: o do `Indicador_Exclusivo_Ibs_Cbs` diz outra coisa |
| **2024.001 v2.40** (NCM) | Uma inclusão a partir de 01/10/2026 (85181020) e o histórico desde 2024 | **Só carga** de `Cad_Classificacao_Mercadoria_Versao` |
| **2026.003 v1.00** (NF-e ABI) | Tabela de Códigos v1.01 revoga a v1.00a: nome da modalidade 2, opções do tipo de instrumento e **códigos do tipo de desfazimento** (`evDesfazimAlienac`) | **Lacuna real:** o dicionário não tem o **evento de desfazimento da alienação** nem o estado "desfeita". Proposta: 2 valores de domínio, 1 valor em cada `Status`, sem campo novo |

**Contagem:** este documento **não cria campo nem entidade**; cria valores de domínio e correções de texto (seção 6). A revisão 29 prevista continua em 1.004 entidades e 10.988 campos (10.990 se você aprovar as Q161-1 e Q161-2).

## 2. IT 2026.001 v1.01: tabela de meios de pagamento da vinculação

**O que o IT diz.** As NT 2026.001 (CT-e, BP-e, NF3e, NFCom, NFAg e NFGas) e 2026.006 (NF-e e NFC-e) criaram o grupo de vinculação da transação de pagamento (para o *split payment*). A tag do meio de pagamento só aceita estes códigos, tirados da tabela nacional de meios de pagamento da NF-e:

| Código | Descrição |
|---|---|
| 15 | Boleto |
| 17 | Pix QRCode |
| 18 | TED |
| 20 | PIX chave ou QRCode estático |
| 23 | Pix automático (*) |
| 24 | TEF / booktransfer (*) |

(*) "Novos códigos que serão atualizados na tabela nacional." **Outro código causa a rejeição 1003 (Tipo de Pagamento inválido).** Inclusão de códigos só por nova versão do IT. A v1.00 (abril de 2026 em homologação e maio em produção) trouxe os códigos; a v1.01 só estende o IT a **todos os modelos** (sem nova implantação).

**O que o dicionário tem.** `Mov_Dfe_Vinculo_Pagamento.ID_Meio_Pagamento` (`gPgtoVinc/tpMeioPgto`): "meio de pagamento da Tabela Nacional de Meios de Pagamento (IT 2026.001, **ainda não recebida**: domínio aberto)". Separado dele, `Mov_Nota_Fiscal_Saida_Pagamento.ID_Forma_Pagamento` usa a tabela `tPag` completa da NF-e (a do pagamento da própria nota).

**Leitura minha.** O vínculo aceita **um subconjunto** da tabela `tPag`: os seis códigos acima. Como o IT diz que os códigos novos "serão atualizados na tabela nacional", os códigos 23 e 24 podem ainda não existir no domínio `tPag` do dicionário.

**Proposta (Q162-1), sem campo novo:**

- `ID_Meio_Pagamento` passa a apontar para um domínio próprio, `meio_pagamento_vinculo_dfe`, com os 6 valores e o código oficial em `Codigo`; os códigos 23 e 24 entram **provisórios** até a tabela nacional trazê-los.
- O ERP **avisa** (não bloqueia) quando o usuário escolhe um meio fora da lista, dizendo que a autoridade rejeita com a 1003. É a regra de avisos do dicionário.
- A lista vai para a **carga com vigência**: um novo código só entra quando você enviar a versão nova do IT.

## 3. IT 2023.002 v2.10: tabela de CFOP

| Coluna do IT | Situação do IT | No dicionário (`Cad_CFOP_Versao`) |
|---|---|---|
| `indNFe`, `indComunica`, `indTransp`, `indDevol`, `indRetor`, `indAnula`, `indRemes`, `indComb` | Inalteradas | `Indicador_NFe`, `_Comunicacao`, `_Transporte`, `_Devolucao`, `_Retorno`, `_Anulacao`, `_Remessa`, `_Combustivel`: **cobertas** |
| `indExcIBSCBS` | **Nova na v2.00** (homologação 01/09/2026; **produção 03/11/2026**) | `Indicador_Exclusivo_Ibs_Cbs`: **existe, mas o texto está errado** |
| `Título` e `Descrição` | **Novas na v2.10** (só informativas, sem rejeição) | `Titulo` e `Descricao`: **existem** (revisão 40) |

**Ponto de ajuste (Q162-2), só texto.** A descrição atual de `Indicador_Exclusivo_Ibs_Cbs` diz "verdadeiro quando este CFOP é **de uso exclusivo por contribuintes** do IBS/CBS". O IT diz outra coisa: o indicador marca os CFOP **autorizados na NF-e (modelo 55) emitida por contribuinte exclusivo do IBS/CBS** (NT 2026.007). Um CFOP pode ser de uso geral e, mesmo assim, ter o indicador marcado. Texto novo: "verdadeiro quando o CFOP é permitido na NF-e modelo 55 emitida por contribuinte exclusivo do IBS/CBS (IT 2023.002 v2.00 e NT 2026.007)". Sem mudança de campo.

**Texto de `Titulo` e `Descricao`.** O IT diz que os dois campos são **reprodução literal** do Anexo II do Convênio SINIEF s/nº de 15/12/1970, sem ajuste de redação, e que **só um Ajuste SINIEF muda o texto**; em divergência prevalece o Convênio. Isso reforça a regra do dicionário (carga como publicada). A descrição de `Titulo` na revisão 40 fala em "denominação curta", o que continua certo; acrescento a origem.

**Não resolve:** `Indicador_Cte` cita "conferir com a NT de CFOP de 2026, Q-11". A tabela do IT **não tem coluna de CT-e**; a Q-11 do documento 42 continua aberta.

**Fica faltando a tabela em si** (a planilha de CFOP v2.10 com os valores dos indicadores): sem ela não confiro a carga.

## 4. IT 2024.001 v2.40: tabela de NCM

O IT só registra as alterações da tabela de NCM usada pela NF-e; a v2.40 (setembro de 2026) acrescenta uma linha: a **Resolução Gecex nº 926, de 24/06/2026, inclui o NCM 85181020 a partir de 01/10/2026** (homologação 15/09/2026, produção 01/10/2026). Histórico completo, para conferir a carga:

| Versão | Ato | Vigência | Inclusões | Extinções |
|---|---|---|---|---|
| 1.00 e 1.01 (2024) | Gecex 563 e 561 (19/02/2024) | 01/04, 01/07 e 01/08/2024 | 43 códigos em 01/04/2024 (a v1.01 corrige um erro de digitação na lista); 3 em 01/07/2024 (48119020, 85045010, 85045090); 14 com início em 01/08/2024 (02071411 a 02071439, ajuste de vigência) | 16 códigos em 31/03/2024; 85045000 em 30/06/2024; 02071400 em 31/07/2024 (lista completa no IT) |
| 2.00 | Gecex 607 (13/06/2024) | 01/10/2024 | 15 códigos (32071020, 32071030, 39069051 a 39069069, 73151110, 73151190) | 11 códigos (32071010, 39069041 a 39069049, 73151100) |
| 2.10 | Gecex 641 (19/09/2024) | 02/01/2025 | 07129020 | 07129010 |
| 2.20 | Gecex 771 (25/07/2025) | 01/10/2025 | 23099070, 76129020, 90189097 | nenhuma |
| 2.30 | Gecex 812 (28/10/2025) | 01/02/2026 | 13 códigos (26011220, 29159070, 39072992, 59039010, 59039090, 65061010, 65061090, 73063010, 73063090, 74061010, 74061020, 74061090, 85177120) | 5 códigos (59039000, 65061000, 73063000, 74061000, 84129020) |
| **2.40** | **Gecex 926 (24/06/2026)** | **01/10/2026** | **85181020** | nenhuma |

**Como o dicionário recebe isto.** É **carga**, sem campo: cada código novo é uma linha de `Cad_Classificacao_Mercadoria` com versão a partir da data de início, e cada extinção fecha a `Vigencia_Fim` da versão (o `Tipo_Ato_Inicio` guarda a Resolução Gecex). Regras de tolerância do IT, que ficam como **aviso** (não bloqueio): NF-e que não é de exportação aceita NCM extinto por um prazo (04/11/2024 na v2.00; até 01/02/2026 na v2.30), e **NF-e de exportação não deve usar NCM extinto** depois da data de extinção, por causa da DU-E.

**Leitura minha da sucessão.** Na v2.30, a extinção de 59039000, 65061000, 73063000 e 74061000 parece ter sucessão 1 para vários (cada um ganha um código final 10 e um 90, e o 74061000 também um 20); **conferir pela Resolução**. Esses casos usam `Cad_Classificacao_Sucessao` (tipo "novo_codigo" é 1 para 1; 1 para vários precisa de outro tipo, se o domínio atual não tiver).

**Não confirmei** se a carga atual do dicionário já traz estas alterações: não há carga de NCM no que recuperei. Fica para a equipe conferir (seção 7).

## 5. IT 2026.003 v1.00: NF-e ABI, Tabela de Códigos v1.01

**O que o IT diz** (outubro de 2026). A **Tabela de Códigos da NF-e ABI v1.01** substitui a v1.00a (25/08/2026), que fica **revogada**. Mudanças:

1. **Modalidade 2 (`ide/modOper`):** a descrição passa de "Arrematação, Adjudicação ou Remição" para "**Arrematação Judicial**, Adjudicação ou Remição". A arrematação em **leilão extrajudicial** fica na modalidade 1 ("Alienação em geral"), com IBS e CBS **devidos pelo vendedor ou transmitente**.
2. **Tipo de instrumento (`infOper/tpInstrumento`):** opções alteradas para cobrir mais formas de ato de alienação; saem "Carta de arrematação" e "Carta de adjudicação" (para não confundir com "Auto de arrematação" e "Auto de adjudicação").
3. **Tipo de desfazimento (`evDesfazimAlienac/tpDesfaz`):** códigos **novos**, para o emitente informar se a alienação está sendo desfeita por distrato, decisão judicial, reversão da consolidação da propriedade e outros.

**O que o dicionário tem** (documentos 10 e 62; D-N148 a D-N153):

- `Mov_Nfeabi.ID_Modalidade_Operacao` e `ID_Tipo_Instrumento` apontam para domínios abertos (`modalidade_operacao_abi`, `tipo_instrumento_abi`), "valores do Anexo I, a carregar": **os itens 1 e 2 são só carga**, quando você enviar a tabela v1.01. A regra do leilão extrajudicial (modalidade 1, imposto do vendedor) **não muda o desenho**: o dicionário já guarda quem deve o imposto por `Mov_Operacao_Imobiliaria` e `Alienante_Regime_Regular`.
- Eventos da ABI: só **apropriação de créditos individuais** (`evApropCredIndNFeABI`, `Mov_Dfe_Evento_Adquirente`) e **pagamento de parcela**. **Não existe o evento de desfazimento** (procurei no DDL e nos comentários da revisão 28: nenhum campo nem valor com `desfaz` na ABI).
- `Mov_Aquisicao_Imovel.Status` aceita `recebida`, `conferida`, `lancada` e `cancelada`; `Mov_Operacao_Imobiliaria.Status` aceita só `calculada` e `confirmada`. **Nenhum tem "desfeita".** Hoje o dicionário só sabe **cancelar** a ABI (a aquisição "cancelada" reverte o lançamento e o crédito), o que não é o mesmo que desfazer uma alienação já autorizada.

**Proposta (Q162-3), sem campo novo:**

- **+1 valor** no domínio `tipo_evento_dfe`: `desfazimento_alienacao_abi` (código oficial do evento a carregar com o leiaute; **não está no IT**).
- Os códigos de `tpDesfaz` entram como **motivos** em `Cad_Dfe_Evento_Motivo`, e o `Mov_Dfe_Evento.Codigo_Motivo` já guarda o escolhido (como no cancelamento e na substituição).
- **+1 valor `desfeita`** em `Mov_Aquisicao_Imovel.Status` (reverte o lançamento e o crédito, como a `cancelada`, mas a nota continua válida) e **+1 em `Mov_Operacao_Imobiliaria.Status`** (marca a alienação desfeita, sem apagar a operação).
- O efeito **tributário** do desfazimento (devolução do IBS e da CBS, restabelecimento do redutor de ajuste do imóvel e do crédito do adquirente) **não está no IT**: fica para o contador (Q162-C1). Até lá, o ERP **registra o evento, marca `desfeita` e avisa**, sem recalcular nada sozinho.

**Não tenho:** a Tabela de Códigos v1.01 (os códigos), o schema do evento `evDesfazimAlienac` (campos além de `tpDesfaz`, por exemplo a data e o protocolo da ABI desfeita) nem a NT 2026.001 da ABI ("Ajustes no Leiaute e nas Regras de Validação", citada no Ato nº 10). Sem elas **não desenho campos**, e a Q162-4 pede os três.

## 6. Contagem

| Item | Entidades | Campos | Valores de domínio |
|---|---|---|---|
| Revisão 28 (real) | 995 | 10.844 | |
| Q162-1: domínio `meio_pagamento_vinculo_dfe` | 0 | 0 | +1 domínio com 6 valores |
| Q162-2: textos de `Indicador_Exclusivo_Ibs_Cbs`, `Titulo` e `Descricao` | 0 | 0 | |
| Q162-3: desfazimento da ABI | 0 | 0 | +1 tipo de evento e +2 de `Status` (mais os motivos, em carga) |
| **Total deste documento** | **0** | **0** | |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q162-1** | `ID_Meio_Pagamento` do vínculo de pagamento passa a usar o domínio próprio `meio_pagamento_vinculo_dfe` com os seis códigos do IT 2026.001 (23 e 24 provisórios), e o ERP **avisa** (sem bloquear) quando o meio estiver fora da lista? | **Sim** |
| **Q162-2** | Corrijo o texto de `Indicador_Exclusivo_Ibs_Cbs` (CFOP permitido na NF-e de contribuinte exclusivo, e não "CFOP de uso exclusivo") e acrescento a origem (Anexo II do Convênio SINIEF) em `Titulo` e `Descricao`? | **Sim** |
| **Q162-3** | Aprova o desenho mínimo do desfazimento da alienação na NF-e ABI: valor `desfazimento_alienacao_abi` em `tipo_evento_dfe`, os códigos de `tpDesfaz` como motivos e o valor `desfeita` em `Mov_Aquisicao_Imovel.Status` e `Mov_Operacao_Imobiliaria.Status`, sem campo novo? | **Sim**; os campos do evento esperam o schema |
| **Q162-4** | Você envia: a **Tabela de Códigos da NF-e ABI v1.01**, a **planilha de CFOP v2.10**, a **tabela de NCM** em uso, a **NT 2026.001 da NF-e ABI** e as notas técnicas ainda não recebidas (NT 2026.005 e 2026.004 v1.01, Q161-3)? | **Sim**, começando pela NT 2026.001 da ABI e pela NT 2026.005 |

## 8. Para o contador e para a equipe

| Id | Pendência | Tratamento provisório |
|---|---|---|
| **Q162-C1** | Efeito do desfazimento da alienação (distrato, decisão judicial, reversão da consolidação da propriedade): devolução do IBS e da CBS, redutor de ajuste do imóvel, crédito do adquirente, reflexo contábil | O ERP registra o evento, marca `desfeita` e avisa; não estorna sozinho |
| **Q162-E1** (equipe) | Conferir a carga de NCM do dicionário contra o histórico do IT 2024.001 (seção 4), principalmente o NCM 85181020 a partir de 01/10/2026 e as sucessões 1 para vários da v2.30 | Carga como publicada na tabela do portal |
| **Q162-E2** (equipe) | Conferir se o domínio `tPag` do dicionário já tem os códigos 23 (Pix automático) e 24 (TEF / booktransfer) | Entram como provisórios no domínio do vínculo |

## 9. Limites

- **O que li** são ITs de tabelas; eles dizem **o que mudou**, mas as tabelas (CFOP, NCM, Tabela de Códigos da ABI) **não vieram**: não confiro valores de indicador, só a estrutura e os textos.
- A **data de produção de 03/11/2026** do `indExcIBSCBS` é a do controle de versões do IT 2023.002.
- O **código do evento de desfazimento** e os valores de `tpDesfaz` não estão no IT.
- A leitura da sucessão de NCM da v2.30 é minha, pelo prefixo dos códigos; a Resolução Gecex 812 é que vale.
- Nada foi validado pelo contador.

# Origem: documento 163

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): 3 de novembro de 2026.*

## NT 2026.005 (Simples Nacional na NF-e e NFC-e) e NT 2026.004 v1.00 (CNPJ alfanumérico) — Documento 163

> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 28** (995 entidades, 10.844 campos). Este documento compara com o dicionário as duas notas técnicas que você enviou em 03/11/2026: a **NT 2026.005 v1.00** (outubro de 2026, "Reforma Tributária do Consumo – Simples Nacional", versão da NF-e e da NFC-e) e a **NT 2026.004 v1.00** (abril de 2026, "NFe/NFCE – CNPJ Alfanumérico"). Ele também **corrige o documento 161**, que só conhecia a NT 2026.005 por fonte secundária.

*Lidas por inteiro: NT 2026.005 v1.00 (12 páginas) e NT 2026.004 v1.00 da NF-e (14 páginas). Dicionário conferido pelo DDL e pelos comentários da revisão 28 e pelos documentos 34, 41, 42 e 50 do Projeto.*

Mlegate · Alberto Beyeler · 3 de novembro de 2026

## 1. Resumo

- **Há duas notas com o número 2026.004.** A que você enviou é a da **NF-e e da NFC-e** (CNPJ alfanumérico; a v1.00 é de abril de 2026 e, em 03/11/2026, você enviou também a **v1.01, de junho de 2026**: muda só a data de homologação e inclui o leiaute do serviço de inutilização, ver seção 4). A do Ato nº 10 é outra: a **NT 2026.004 v1.01 do RTC** (CT-e, CT-e OS, NFCom, BP-e, NF3e, NFAg e NFGas), que **continua sem chegar**.
- **NT 2026.004 v1.00 (CNPJ alfanumérico):** só muda o tipo dos campos de CNPJ e de chave de acesso nos schemas (de numérico para texto). **Nada muda no modelo de dados**, o que já constava no documento 34. Só confiro as datas (seção 6).
- **NT 2026.005 v1.00 (Simples Nacional):** cria dois campos novos (`tpRegimeIBSCBS` e `cAtivSN`), o grupo `gTribSN` no item e no total, quatro rejeições (1275, 1276, 1277 e 1284) e o **evento 412140** do fisco. **Produção em 16/11/2026** (testes até 26/10/2026); o evento fica para "implementação futura", sem data.
- **O dicionário cobre quase tudo.** O regime e a opção pendente do Simples já existem (`Cad_Simples_Opcao`, `Cad_Participante_Regime_Ibs_Cbs`, `excesso_sublimite` da filial); a atividade do Simples já está no produto e na NFS-e; o `gTribSN` do item cabe no complemento da apuração (`ibs_cbs_simples_nacional`, documento 41); `tpRBSN` já está no `Cad_Cclasstrib`.
- **Faltam duas coisas, as duas pequenas:** (1) o **item da NF-e de saída não guarda a atividade do Simples** (`cAtivSN`), **+1 campo**; (2) o **evento 412140**, que traz um detalhe por item, **+1 entidade de 11 campos**.
- **Contagem proposta: +1 entidade e +12 campos** (seção 7). A revisão 29 prevista passa a **1.005 entidades e 11.000 campos** (11.002 se você aprovar também as Q161-1 e Q161-2).

## 2. NT 2026.005 v1.00: o que ela traz

**Objetivo (seção 1).** Capturar, **por item** da nota, o que o Simples precisa para a receita bruta do Simples (RBSN), a receita acumulada de 12 meses (RBT12) e o IBS e a CBS do regime. Dos contribuintes ela exige informar: regime, atividade por item, classificação tributária e os valores de IBS e CBS do Simples.

| Item da NT | Tag | O que é |
|---|---|---|
| Regime de apuração do IBS/CBS do emitente | `tpRegimeIBSCBS` (C21a, grupo do emitente) | Valores 1 a 4. **Só** para o optante do Simples que escolheu o regime regular (1) e para o contribuinte do Regime Normal (CRT 3) com **opção pelo Simples indeferida e em discussão** (2, 3 e 4). Não se informa nos demais casos |
| Atividade do Simples por item | `cAtivSN` (I17d, 2 posições, item) | 01 e 02 (Anexo I), 03 e 04 (Anexo II, ZFM) e 90 (operação não tributável). Só para optante ou com opção pendente |
| Composição do IBS e da CBS do Simples, por item | `gTribSN` (UB115a): `gIBSSN` (`pIBSSN`, `vIBSSN`) e `gCBSSN` (`pCBSSN`, `vCBSSN`) | Alíquota efetiva e valor |
| Totais | `gTribSN` (W59h): `vIBSSN` e `vCBSSN` | Soma dos itens |
| Rejeições | 1275 e 1276 (grupo de totais ausente ou indevido), 1277 (total do IBS difere da soma), 1284 (total da CBS difere da soma) | |
| **Evento 412140** "Tributação do Simples Nacional" | `e412140_v1.00.xsd` | **Gerado pelo fisco** (autor 5 = Fisco), com a receita bruta, o tipo de receita, as alíquotas, os valores e os valores pendentes ou suspensos de **cada item** (até 990) e os totais. Cancela-se pelo evento genérico **110001** |
| Preenchimento por regime (seção 2.3) | tabela | Qual grupo informar (`gIBSCBS`, `gTribSN`) conforme o CRT e o regime regular |
| Devolução e retorno por recusa (seção 2.4) | regra | O grupo IBS/CBS do item é **espelho** do item da nota de fornecimento referenciada |

**Cronograma:** campos, **teste até 26/10/2026 e produção em 16/11/2026**; evento, "implementação futura" nos dois ambientes.

**Correção do documento 161.** Lá eu escrevi que a NT 2026.005 criava o "evento automático de conformidade (número não informado)" e que o Simples da NF-e entrava com o cronograma de 01/01/2027. Agora li a nota: o evento é o **412140**, e os campos entram em produção em **16/11/2026**. A frase "possível evento novo em `Mov_Dfe_Evento`" da seção 4 do documento 161 vira a Q163-3 abaixo.

## 3. O que o dicionário já cobre

| Pedido da NT | No dicionário | Situação |
|---|---|---|
| `tpRegimeIBSCBS` | **Derivável.** Situação do Simples e opção pendente em `Cad_Simples_Opcao_Versao.Situacao` (o valor `pendente` já atende `opSimpNac` = 4 da NFS-e); sublimite em `Cad_Filial_Perfil_Fiscal.Excesso_Sublimite` (define o CRT, junto com o regime do participante); regime regular em `Cad_Participante_Regime_Ibs_Cbs.Regime` (`hibrido`, `hibrido_somente_cbs`), com vigência | **Sem campo** (derivar, não guardar). Q163-1 |
| `cAtivSN` | A atividade do Simples está no produto (`Cad_Produto_Servico_Simples_Versao.ID_Atividade_Simples`) e na NFS-e (`Mov_Nfse_Dps.ID_Atividade_Simples`, códigos 07 a 14 e 90). **O item da NF-e de saída não tem o campo.** Os códigos **01 a 04** da NF-e não aparecem nos comentários | **Lacuna: +1 campo** (Q163-2) |
| `gTribSN` do item (`pIBSSN`, `vIBSSN`, `pCBSSN`, `vCBSSN`) | `Mov_Apuracao_Tributo_Item_Complemento`, tipo `ibs_cbs_simples_nacional` (`Percentual` e `Valor`, uma linha por tributo), do documento 41 | **Coberto** |
| `gTribSN` do total (`vIBSSN`, `vCBSSN`) | É a **soma dos itens** (rejeições 1277 e 1284) | **Derivado**, sem campo; as quatro rejeições entram como regra de validação do ERP (aviso antes da transmissão) |
| `tpRBSN` | `Cad_Cclasstrib_Versao.Tipo_Receita_Bruta_Sn`, que decide a receita bruta e o `gTribSN` | **Coberto.** Conferir os valores (o evento usa 0 a 5 e 9) |
| Evento 412140 | `Mov_Dfe_Evento` é genérica e aceita evento do fisco (`Papel_Autor` = `fisco`), mas **não há valor 412140 nem estrutura para o detalhe por item** | **Lacuna: +1 entidade** (Q163-3) |
| Cancelamento do evento pelo 110001 | `Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado` já é a autorreferência dos cancelamentos de evento (110181, 110191, 110301 e 610111); o 110001 **não está na lista** | Acrescentar o 110001 ao texto e ao tipo de evento |
| Preenchimento por regime e espelho na devolução (seções 2.3 e 2.4) | O Motor decide o CST e o cClassTrib do item; **não há regra de espelho** na devolução | **Regra do Motor**, só texto (Q163-4) |

## 4. Lacunas e propostas

### 4.1 `cAtivSN` no item da NF-e de saída (Q163-2)

`Mov_Nota_Fiscal_Saida_Item` ganha **`ID_Atividade_Simples`** (referência ao domínio da atividade do Simples, **opcional**): sugerido pelo `Cad_Produto_Servico_Simples_Versao` do produto, confirmável pelo usuário, preenchido **só quando o emitente é optante do Simples ou tem a opção pendente** e vazio nos demais. Segue o padrão do `ID_Atividade_Presuncao` do item da nota (revisão 28). Os códigos **01 a 04 e 90** da NF-e entram como valores do domínio (carga); conferir se o domínio atual os tem.

### 4.2 Evento 412140 do fisco (Q163-3)

O evento chega pela distribuição de DF-e (o ERP **só registra**). O detalhe por item não cabe em `Mov_Dfe_Evento`; entra uma entidade filha, **`Mov_Dfe_Evento_Simples_Item`**, como `Mov_Dfe_Evento_Adquirente` já faz na NF-e ABI:

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Dfe_Evento_Simples_Item** | identificador | --- |
| **ID_Dfe_Evento** | referência (`Mov_Dfe_Evento`) | O evento 412140 a que a linha pertence |
| **Numero_Item** | número | `nItem`, 1 a 990 |
| **Valor_Receita_Bruta_Sn** | número | `vRBSNitem`: receita bruta do Simples atribuída ao item |
| **Tipo_Receita_Bruta_Sn** | código (1) | `tpRBSN`: 0 não é receita bruta; 1 interna; 2 interna sem cálculo de IBS e CBS; 3 exportação direta; 4 exportação indireta; 5 mercado interno e exportação; 9 fornecimento incompatível com o Simples. Mesmo domínio do `Cad_Cclasstrib_Versao` |
| **Percentual_Ibs_Sn** | número, opcional | `pIBSSN` |
| **Valor_Ibs_Sn** | número, opcional | `vIBSSN`: IBS devido pelo Simples |
| **Percentual_Cbs_Sn** | número, opcional | `pCBSSN` |
| **Valor_Cbs_Sn** | número, opcional | `vCBSSN`: CBS devida pelo Simples |
| **Valor_Ibs_Pendente_Suspenso** | número, opcional | `vIBSPendSusp` |
| **Valor_Cbs_Pendente_Suspenso** | número, opcional | `vCBSPendSusp` |

**11 campos.** Os totais do evento (`vRBSNtot`, `vIBSSNtot`, `vCBSSNtot` e os pendentes ou suspensos) **são somas dos itens** e não se guardam. O evento é **registrado e comparado**: o ERP compara os valores do fisco com os do item da nota (complemento `ibs_cbs_simples_nacional`) e **avisa** a diferença, sem recalcular e sem bloquear. Em `tipo_evento_dfe` entram os valores `412140` (Tributação do Simples Nacional) e `110001` (Cancelamento de Evento), se ainda não existirem. **Desenho provisório:** a nota diz "implementação futura", e o schema `e412140_v1.00.xsd` **não foi enviado**; confiro os nomes e tamanhos dos campos quando ele chegar.

### 4.3 Regras que ficam como texto (Q163-1 e Q163-4)

- **`tpRegimeIBSCBS` derivado** (Q163-1): 1 quando o emitente é optante (CRT 1 ou 2) **com** regime regular; 2, 3 e 4 só no contribuinte do Regime Normal (CRT 3) com opção pendente, pela combinação do CRT pendente (1 ou 2) com ter ou não o regime regular. **Leitura minha:** o CRT pendente (1 ou 2) sai do `Excesso_Sublimite` da filial.
- **Quais grupos informar** (seção 2.3 da NT, tabela por regime): o Motor passa a seguir a tabela. Optante **sem** regime regular informa `gIBSSN` e `gCBSSN` e **não** informa `gIBSCBS`; com regime regular informa `gIBSUF`, `gIBSMun` e `gCBS` e **não** informa `gTribSN`; o optante com excesso de sublimite sem regime regular informa os dois (com a CBS regular de alíquota zerada) e o `gCBSSN`. **CST 620** (monofásica de combustíveis): preenche `gIBSCBSMono` e **não** informa `gTribSN`. **MEI (CRT 4) não informa o grupo IBSCBS.** Compra governamental em 2027 e 2028: com ente "1 = União", `pIBSSN` é zero e `pCBSSN` é a soma das alíquotas efetivas; com os demais entes, cada um a sua.
- **Espelho** (seção 2.4): a nota de devolução (`finNFe` 4), a de crédito de retorno por recusa total ou parcial (`finNFe` 5, `tpNFCredito` 03 ou 06) e a de débito de retorno por recusa parcial (`finNFe` 6, `tpNFDebito` 09) levam, em cada item, o grupo IBS/CBS **igual ao do item referenciado**. O Motor **copia** (não decide) a partir de `Mov_Nota_Fiscal_Saida_Item_Referencia`, e o ERP **avisa** se o usuário alterar.
- **Nota recebida:** o `tpRegimeIBSCBS` e o `cAtivSN` do fornecedor, quando vierem no XML, são comparados com `Cad_Participante_Regime_Ibs_Cbs`; diferença gera **aviso**, nunca bloqueio.

## 5. NT 2026.004 v1.00 (NF-e e NFC-e, CNPJ alfanumérico)

**O que traz.** Complementa a NT conjunta DFe 2025.001. Só muda o schema: os campos do tipo CNPJ e as chaves de acesso passam de numéricos para texto (alfanuméricos). Lista: CNPJ do emitente de NF referenciada e de NF de produtor (`BA06`, `BA13`), do emitente (`C02`), do destinatário (`E02`), de retirada e entrega (`F02`, `G02`), do autorizado a obter o XML (`GA02`), do fabricante (`I05e`), do adquirente da importação (`I23d`), do produtor (`O03`), do transportador (`X04`), do pagamento (`YA03c`), do intermediador (`YB02`) e do responsável técnico (`ZD02`); chaves `refNFe`, `refNFeSig`, `refCTe`, `chNFe` da exportação indireta e `chaveAcesso` do DF-e referenciado; e os serviços de retorno de autorização, evento, consulta de protocolo, de cadastro, distribuição e resumo.

**No dicionário.** O tipo lógico CNPJ já tem 14 posições com letras (documento 50) e vários campos já dizem "aceita CNPJ alfanumérico" (por exemplo `cnpj_recebedor` do vínculo de pagamento e `cnpj_empresa_imobiliaria` da ABI). A chave de acesso é texto de 44 posições (50 na NFS-e Nacional). O documento 34 já registrava: **"nada muda no modelo de dados"**; a regra do dígito verificador (módulo 11, ASCII menos 48) e a lista de letras aceitas ficam como parâmetro. **Esta NT não muda isso.** Quem implementa a emissão precisa dos schemas; o dicionário já comporta.

**Datas.** A v1.00 desta NT dava **testes em 01/06/2026**; a **v1.01 (junho/2026) troca para "até 15/06/2026"**, e a **produção segue em 01/07/2026**. O documento 34 registra homologação em 06/04/2026 e produção em 06/07/2026 para o conjunto da NT 2026.004 e da NT conjunta; **os dois pares de datas diferem**. Podem vir de documentos distintos (a NT conjunta e esta NT), mas **não conferi**: Q163-E1.

## 6. O que ainda falta chegar

Das notas do Ato nº 10, **a NT 2026.005 desta versão (NF-e e NFC-e) chegou**; o Ato aprova a mesma NT 2026.005 **também para CT-e, CT-e OS, NFCom e BP-e**, e essas versões **não vieram**. Também faltam: **NT 2026.004 v1.01 do RTC** (CT-e, NFCom, BP-e, NF3e, NFAg e NFGas), **NT 2025.002 v1.53**, **NT 2026.006 v1.01**, **NT 2026.007 v1.11**, **NT 2026.008 v1.01**, **NT 2026.001 da NF-e ABI**, a Tabela de Códigos da ABI v1.01, a planilha de CFOP v2.10 e a tabela de NCM (documentos 161 e 162). Resumo na Q163-5.

## 7. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Revisão 28 (real) | 995 | 10.844 |
| Q163-2: `Mov_Nota_Fiscal_Saida_Item.ID_Atividade_Simples` | 0 | +1 |
| Q163-3: `Mov_Dfe_Evento_Simples_Item` | +1 | +11 |
| Q163-1 e Q163-4: regras de texto; Q163-3: 2 valores de `tipo_evento_dfe` | 0 | 0 |
| **Total deste documento** | **+1** | **+12** |

**Revisão 29 prevista:** 1.005 entidades e 11.000 campos (os 10.988 do documento 38 mais 12). Com as Q161-1 e Q161-2 aprovadas, 11.002 campos.

## 8. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q163-1** | O `tpRegimeIBSCBS` do emitente **não vira campo**: é derivado da opção do Simples (`Cad_Simples_Opcao`), do sublimite da filial e do regime regular (`Cad_Participante_Regime_Ibs_Cbs`), pela tabela da NT (seção 4.3)? | **Sim** |
| **Q163-2** | Cria `ID_Atividade_Simples` (opcional) no item da NF-e de saída, para o `cAtivSN` (códigos 01 a 04 e 90), sugerido pelo produto e preenchido só para optante ou opção pendente? | **Sim** |
| **Q163-3** | Aprova o registro do evento 412140 do fisco com a entidade `Mov_Dfe_Evento_Simples_Item` (11 campos), desenho provisório até o schema chegar, com comparação por aviso e sem recalcular? | **Sim** |
| **Q163-4** | O Motor passa a seguir as regras da NT (grupos por regime, CST 620, MEI sem grupo IBSCBS, compra governamental) e a **copiar** o grupo IBS/CBS do item referenciado nas devoluções e retornos por recusa, com aviso se o usuário mudar? | **Sim** |
| **Q163-5** | Você envia as notas que faltam (seção 6), começando pela **NT 2026.004 v1.01 do RTC** e pela **NT 2026.001 da NF-e ABI**? (Substitui a Q161-3 no que a NT 2026.005 da NF-e já resolveu.) | **Sim** |

## 9. Para o contador e para a equipe

| Id | Pendência | Tratamento provisório |
|---|---|---|
| **Q163-C1** | Contribuinte do Regime Normal com opção pelo Simples **indeferida e em discussão**: a NT diz que ele é "regime regular para todos os fins (transferência de crédito, devolução e apuração)", mas emite com o `gTribSN`. Qual é a apuração própria dele e o que acontece se a opção for deferida depois? | O ERP apura como regime regular (como diz a NT), emite como a tabela manda e avisa; sem retificação automática |
| **Q163-C2** | O regime `hibrido_somente_cbs` (CBS regular, IBS pelo Simples; `regApIBSCBSSN` = 2 na NFS-e) **não tem linha na tabela da seção 2.3 da NT**. Como preencher `tpRegimeIBSCBS` e os grupos nesse caso? | O ERP não escolhe: avisa e pede o preenchimento ao usuário |
| **Q163-C3** | Compra governamental em 2027 e 2028 (`pIBSSN` zero para a União e `pCBSSN` somada): confirmar a leitura e o `tpEnteGov` | Regra do Motor como a NT diz, provisória |
| **Q163-E1** (equipe) | Datas da NT 2026.004 da NF-e: até 15/06/2026 (teste, v1.01; era 01/06/2026 na v1.00) e 01/07/2026 (produção), contra 06/04 e 06/07/2026 do documento 34 | Vale a data desta NT; o parâmetro tem vigência |
| **Q163-E2** (equipe) | Conferir os valores do domínio de `tipo_receita_bruta_sn` (0 a 5 e 9, como no evento 412140) e do domínio de atividade do Simples (se tem 01 a 04) | Carga como publicada |

## 10. Limites

- Li as duas NTs por inteiro; **não tenho os schemas** (`e412140_v1.00.xsd` e os XSD da NF-e). Os nomes e tamanhos do evento seguem a tabela da NT.
- A **NT 2026.005 das demais modelos** (CT-e, CT-e OS, NFCom e BP-e) pode trazer campos próprios; esta análise vale só para a NF-e e a NFC-e.
- A leitura do CRT pendente pelo `Excesso_Sublimite` da filial é minha.
- Nada foi validado pelo contador.

### Acréscimo de 03/11/2026: NT 2026.004 v1.01 da NF-e e da NFC-e (junho/2026)

Você reenviou a NT 2026.005 v1.00 (arquivo idêntico ao anterior; nada muda neste documento) e enviou a **NT 2026.004 v1.01 da NF-e e da NFC-e**. Comparei com a v1.00 que eu já tinha. **O que mudou:** (1) a data de homologação passou de 01/06/2026 para **até 15/06/2026**; a produção segue em **01/07/2026**; (2) entrou o **leiaute do serviço de inutilização** (`inutNFe` e `retInutNFe`, campo CNPJ do emitente com 14 posições, tipo alfanumérico). O resto é igual: campos de CNPJ e chaves de acesso de numérico para alfanumérico nos grupos BA, C, E, F, G, GA, I, I01, I03, O, X, YA, YB, VC e ZD, e nos serviços de autorização, evento, consulta, cadastro, distribuição, resumos, cancelamento, EPEC e ator interessado.

**Efeito no dicionário: nenhum campo novo.** O CNPJ já é alfanumérico em todo o dicionário e `Mov_Dfe_Inutilizacao` (série, faixa, justificativa, protocolo) não guarda o CNPJ, que vem da filial. Fica só a data de vigência no parâmetro da NT.

**Esta não é a NT 2026.004 do RTC** (CT-e, CT-e OS, NFCom, BP-e, NF3e, NFAg e NFGas): aquela é outra nota com o mesmo número e **continua sem o texto**. Para o BP-e há só o pacote de schemas (documento 164).

# Origem: documento 164

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): 3 de novembro de 2026.*

## Desenho do BP-e (modelo 63) a partir dos schemas das NT 2026.001, 2026.002, 2026.004 e 2026.005 — Documento 164

> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 28** (995 entidades, 10.844 campos). Este documento lê os quatro pacotes de schemas do BP-e que você enviou em 03/11/2026, compara com o dicionário e propõe o desenho do **Bilhete de Passagem Eletrônico, modelo 63**. As decisões de modelagem seguem as do CT-e (documento 42, D-N66 a D-N72) e as da NFCom.

*Lidos por inteiro: os quatro pacotes de schemas (NT 2026.001 vínculo de pagamento v1.01b corrigida; NT 2026.002 RTC 1.01; NT 2026.004 RTC 1.01; NT 2026.005 RTC Simples Nacional 1.00), 29 XSD cada um. Também usei o texto do Decreto 12.955/2026 que você colou em 03/11/2026. **Não li** o texto de nenhuma NT do BP-e, o MOC, o DABPE nem a tabela de meios de pagamento (seção 12).*

Mlegate · Alberto Beyeler · 3 de novembro de 2026

## 1. Resumo

- **O BP-e tem três leiautes de dados, não um.** O pacote traz o `BPe` (rodoviário, aquaviário e ferroviário, 233 linhas folha), o `BPeTA` (**aéreo**, 194) e o `BPeTM` (**transporte metropolitano**, 173), todos com `mod` 63, mais oito eventos, a consulta de situação e a consulta de status do serviço. O aéreo e o metropolitano **não são variações do rodoviário**: o aéreo troca viagem por voo e aeroporto, e o metropolitano não tem passageiro, tem **contadores de catraca por viagem** (`nContInicio`, `nContFim`, `qPass`).
- **O dicionário não tem nenhuma entidade de BP-e.** O que existe cobre bem o resto: nota de saída, participante, pagamento, compra governamental, referência de documento, contingência, vínculo de pagamento (110300), evento genérico e a tributação por item. **Faltam** os dados próprios da passagem (viagem, passageiro, componentes do valor, poltrona, bagagem) e a viagem do metropolitano.
- **Proposta, igual à do CT-e (D-N67):** o BP-e emitido é uma **nota de saída modelo 63 com um item de serviço** (no metropolitano, um item por trecho `det`) mais a entidade própria **`Mov_Bpe`**. O comprador é o cliente da nota; o passageiro é dado do bilhete.
- **Achado importante: os códigos colidem entre modais e entre modelos.** O mesmo código significa coisas diferentes: `tpComp` 06 é "serviço de venda integrada" no rodoviário e "bagagem" no aéreo; `tpDesconto` 10 a 13 mudam inteiros; `tpViagem` 01 é "extra" no rodoviário e "regular internacional" no aéreo; e a forma de pagamento do BP-e tem **tabela própria** (PIX é 06, contra 17 da NF-e). Também os eventos 110115, 110116 e 110117 são **outros eventos** no BP-e (não embarque, alteração de poltrona, excesso de bagagem) e no MDF-e (inclusão de DF-e, pagamento da operação, confirmação do serviço). Os domínios do desenho são **por modal e por modelo** (seção 7).
- **Contagem proposta: +7 entidades e +86 campos** se você aprovar os três leiautes (seção 11). Só o rodoviário, aquaviário e ferroviário com os eventos: **+4 entidades e +57 campos**.
- **A NT 2026.005 do BP-e traz o evento do Simples e o cancelamento dele com código diferente do da NF-e:** no BP-e o cancelamento é **412141**; na NF-e, a NT 2026.005 diz 110001 (documento 163). Pergunta Q164-8.

## 2. Fontes lidas

| Fonte | O que contém | Uso |
|---|---|---|
| NT 2026.001, vínculo de pagamento, v1.01b corrigida (pacote de schemas) | Base: BPe, BPeTA, BPeTM, 6 eventos (cancelamento, não embarque, alteração de poltrona, excesso de bagagem, vínculo e cancelamento do vínculo), consultas | Linha de base da comparação |
| NT 2026.002, RTC 1.01 | Acrescenta suframa (`ISUFEmit`), ALC/ZFM (`gALCZFMCBS`), `refDFeAnt` da compra governamental e `pDevTrib` | Comparado com a anterior |
| NT 2026.004, RTC 1.01 | Acrescenta `gMultaJuros`, `vBPLiq` (valor líquido sem tributos) em todos os leiautes e `indFornecimento` no metropolitano | Comparado com a anterior |
| NT 2026.005, RTC Simples Nacional 1.00 | Acrescenta `tpRegimeIBSCBS` no emitente, `gTribSN` no item e no total, e os eventos `evTributacaoSN` (412140) e `evCancTribSN` (412141) | Leiaute vigente (base da classificação) |
| Decreto 12.955/2026 (texto colado em 03/11/2026) | Arts. 12, 13, 113, 114, 124, 131, 135, 140 a 145, 233, 414 a 416, 439 e outros | Regras de negócio (seção 9) |

**Comparação entre pacotes.** Medi por caminho de elemento, não por texto de arquivo (os arquivos diferem por quebra de linha). Entre a NT 2026.001 e a 2026.002 entram 50 caminhos novos; entre a 2026.002 e a 2026.004, 11 novos e 1 removido (do imposto seletivo, que não é do BP-e); entre a 2026.004 e a 2026.005, 25 novos e dois arquivos de evento.

## 3. O leiaute: três raízes e oito eventos

| Raiz | Modal | Linhas folha | O que tem de próprio |
|---|---|---|---|
| `BPe` | 1 rodoviário, 3 aquaviário, 4 ferroviário | 233 | Localidade de origem e destino, passageiro, viagens (percurso, serviço, acomodação, poltrona, plataforma), travessia aquaviária (tipo e situação do veículo), componentes do valor, ICMS completo, partilha do ICMS, IBS/CBS, pagamento, vínculo de pagamento, TAR, `boardPassBPe` |
| `BPeTA` | 2 aéreo | 194 | Tipo de compra (normal, múltiplo/fretamento, vinculado ao múltiplo), número do bilhete IATA, voo, companhia, aeroportos, retenção previdenciária (`vINSSRet`, só no múltiplo), substituição com 8 tipos; **sem ICMS** |
| `BPeTM` | metropolitano (tpBPe 4) | 173 | Competência, CFOP, `indFornecimento`, viagens por equipamento contador, trechos com contadores, quantidade de passagens, componentes por categoria de passageiro, totais |

**Em todos:** identificação, emitente, comprador opcional, agência opcional, compra governamental, multa e juros, pagamento (`pag`, 1 a 10), vínculo de pagamento (`pgtoVinc`, até 99), autorizados a baixar o XML (até 10), informações adicionais, responsável técnico, QR Code e assinatura.

**Eventos do schema:**

| Código | Evento | Dados próprios |
|---|---|---|
| 110111 | Cancelamento | `nProt`, `xJust` (15 a 255) |
| 110115 | Não embarque | `nProt`, `xJust` |
| 110116 | Alteração de poltrona | `nProt`, `poltrona` |
| 110117 | Excesso de bagagem | `nProt`, `qBagagem`, `vTotBag` e o grupo **IBS/CBS completo** do serviço de bagagem, com `vTotDFe` |
| 110300 | Vinculação do pagamento | `nProt`, `pgto` (já coberto, `Mov_Dfe_Vinculo_Pagamento`) |
| 110301 | Cancelamento da vinculação | `nProt`, `nProtVincPgto` (já coberto) |
| 412140 | Tributação do Simples Nacional (fisco) | Por item (1 a 990) e totais; **mesma estrutura do evento da NF-e** do documento 163 |
| 412141 | Cancelamento da tributação do Simples | `nProt`, `nProtEvTribSN` |

O evento 110116 não diz **qual viagem** muda de poltrona (não há `nViagem`). O `indFornecimento` do metropolitano diz que o indicador "dispensa o evento de confirmação de embarque", mas **o pacote não tem esse evento** (Q164-E3).

## 4. Cobertura por área

Classifiquei **por área**, não linha a linha em planilha como no documento 42 (seção 12).

| Área | Linhas (BPe / BPeTA / BPeTM) | Situação | Destino |
|---|---|---|---|
| Identificação (`ide`) | 24 / 26 / 22 | Coberta em grande parte; 4 a 6 campos novos | `Mov_Documento_Fiscal`, `Mov_Nota_Fiscal_Saida`, `Mov_Bpe`, `Mov_Dfe_Contingencia` |
| Emitente | 21 / 17 / 21 | **Coberta** (`Cad_Filial`, endereço, inscrições); TAR é +1 campo; `tpRegimeIBSCBS` derivado (Q163-1) | `Cad_Filial_Perfil_Fiscal` |
| Comprador | 17 / 17 / não tem | **Coberta** pelo participante | `Mov_Nota_Fiscal_Saida.ID_Participante_Cliente` |
| Agência | 14 / 14 / não tem | **Coberta** pelo participante; +1 campo de ligação | `Mov_Bpe.ID_Participante_Agencia` |
| Substituição | 2 / 2 / não tem | **Coberta** pela referência do documento, com valores novos | `Mov_Nota_Fiscal_Saida_Referenciada` |
| Passagem e passageiro | 14 / 10 / não tem | Lacuna: campos novos | `Mov_Bpe` |
| Viagem | 13 / ver abaixo / não tem | Lacuna: entidade nova | `Mov_Bpe_Viagem` |
| Valores (`infValorBPe`) | 10 / ver abaixo / não tem | Valor e desconto no item da nota; componentes em entidade nova | `Mov_Nota_Fiscal_Saida_Item`, `Mov_Bpe_Componente` |
| ICMS e partilha | 31 / não tem / por trecho | **Coberta** pela apuração por item | `Mov_Apuracao_Tributo_Item`, `Mov_Apuracao_Tributo_Item_Complemento` |
| IBS e CBS | 51 / incluído / por trecho | **Coberta** (documento 41, D-N72) | Idem |
| Pagamento (`pag`) | 13 / incluído / não tem | Coberta em parte: **+7 campos** | `Mov_Nota_Fiscal_Saida_Pagamento` |
| Vínculo de pagamento | 5 / incluído / 5 | **Coberta** | `Mov_Dfe_Vinculo_Pagamento` |
| Viagens do metropolitano | não tem / não tem / 86 + 21 de totais | Lacuna: 3 entidades; totais derivados | `Mov_Bpe_Tm_*` |
| Autorizados, informações adicionais, responsável técnico, QR Code, assinatura | 12 / 12 / 10 | Coberta ou só no XML | `Mov_Nota_Fiscal_Saida_Autorizado_Xml`, `Mov_Documento_Fiscal` |

No aéreo, viagem, valores, impostos e pagamento somam **94 linhas** em um só bloco do schema (o grupo de valores é uma escolha dentro do `infBPe`); no desenho o aéreo usa as mesmas entidades do rodoviário.

## 5. Como o BP-e se liga ao dicionário

| Fato | Onde fica | Por quê |
|---|---|---|
| Documento (chave, protocolo, status, XML, QR Code) | `Mov_Documento_Fiscal` com modelo 63 em `Cad_Classe_Sistema` (`modelo_documento_fiscal`) | D-N1. Chave de 44 posições com CNPJ alfanumérico (Decreto, art. 124) |
| Bilhete | `Mov_Nota_Fiscal_Saida` (cliente = comprador, `Valor_Total` = `vBP` como emitido, `Indicador_Presenca` = `indPres`) e **um item de serviço** em `Mov_Nota_Fiscal_Saida_Item` (`Valor_Desconto_Item` = `vDesconto`, `Valor_Total_Liquido` = `vBPLiq`) | Como o CT-e (D-N67): reaproveita tributação, título a receber e escrituração |
| Dados do bilhete | **`Mov_Bpe`**, 1:1 com a nota de saída (como `Mov_Nfcom`) | Seção 6.1 |
| Metropolitano | Um **item da nota por trecho** (`det`), como o CT-e Simplificado (documento 42, seção 6.9), com `Mov_Bpe_Tm_Viagem` e `Mov_Bpe_Tm_Trecho` | O ICMS e o IBS/CBS são por `det`, não por documento |
| ICMS, partilha, crédito outorgado, IBS/CBS, Simples | `Mov_Apuracao_Tributo_Item` e `Mov_Apuracao_Tributo_Item_Complemento` | Sem entidade nova (D-N72) |
| Forma de pagamento, cartão, troco | `Mov_Nota_Fiscal_Saida_Pagamento` | `valor_troco` já existe |
| Pagamento vinculado (grupo `pgtoVinc` e eventos 110300 e 110301) | `Mov_Dfe_Vinculo_Pagamento` | Já coberto |
| Compra governamental | `Mov_Nota_Fiscal_Saida_Compra_Governamental` | Já tem `Percentual_Redutor`; o aéreo e o metropolitano não trazem esse campo (fica vazio) |
| Substituição e multa e juros | `Mov_Nota_Fiscal_Saida_Referenciada` | Seção 6.3 |
| Contingência offline (`tpEmis` 2, `dhCont`, `xJust`) | `Mov_Dfe_Contingencia` e `Mov_Documento_Fiscal.Tipo_Emissao` | Só existem `tpEmis` 1 e 2 no BP-e |
| Eventos | `Mov_Dfe_Evento` (com `Cad_Dfe_Evento_Tipo` por modelo 63) e `Mov_Bpe_Evento` | Seção 8 |
| CFOP do metropolitano | `Mov_Nota_Fiscal_Saida_Item.ID_CFOP_Saida` | O leiaute do metropolitano é o único com CFOP |
| `vTotTrib`, `vPgto`, `vTotDFe`, totais do metropolitano, `cUF`, `cDV`, `verProc`, `UFIni`, `UFFim`, `nProt` dos eventos | **Derivados** ou do documento | Derivar, não guardar |

## 6. Entidades e campos propostos

### 6.1 `Mov_Bpe` (29 campos)

Dados do bilhete que não cabem na nota. Uma linha por BP-e, nos três leiautes. *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Bpe** | identificador | --- |
| **ID_Nota_Fiscal_Saida** | referência (`Mov_Nota_Fiscal_Saida`), única | A nota de saída a que o bilhete pertence (relação 1:1) |
| **Modal** | enumeração {rodoviario, aereo, aquaviario, ferroviario} | `ide/modal` (1, 2, 3 e 4). No metropolitano, o modal do leiaute TM (1, 3 ou 4) |
| **Tipo_Bpe** | enumeração {normal, substituicao, transporte_metropolitano} | `ide/tpBPe` (0, 3 e 4) |
| **Tipo_Compra_Aereo** | enumeração, opcional {normal, multiplo_fretamento, vinculado_a_multiplo} | `ide/tpCompra`: só no aéreo. Com `vinculado_a_multiplo`, a chave do BP-e múltiplo vai na referência de documento |
| **ID_Municipio_Inicio_Viagem** | referência (`Cad_Municipio`) | `ide/cMunIni`; a UF de início (`UFIni`) é derivada. **É o local da operação do IBS** (Decreto, art. 12, VI; Q164-10) |
| **ID_Municipio_Fim_Viagem** | referência (`Cad_Municipio`), opcional | `ide/cMunFim`; vazio quando o destino é o exterior |
| **Indicador_Destino_Exterior** | booleano | `ide/UFFim` = "EX": viagem com destino no exterior. Faz o Motor aplicar a regra da base de cálculo internacional (Q164-C2) |
| **Codigo_Localidade_Origem** | código (até 7), opcional | `infPassagem/cLocOrig` (rodoviário, aquaviário e ferroviário) |
| **Descricao_Localidade_Origem** | texto (60), opcional | `infPassagem/xLocOrig` |
| **Codigo_Localidade_Destino** | código (até 7), opcional | `infPassagem/cLocDest` |
| **Descricao_Localidade_Destino** | texto (60), opcional | `infPassagem/xLocDest` |
| **Data_Hora_Embarque** | data e hora, opcional | `infPassagem/dhEmb` (não existe no metropolitano) |
| **Data_Hora_Validade** | data e hora, opcional | `infPassagem/dhValidade` |
| **Numero_Bilhete_Iata** | código (até 20), opcional | `ide/nroBPIATA`: número do bilhete conforme a IATA (aéreo) |
| **Data_Competencia** | data, opcional | `ide/dCompet` (só metropolitano): competência do transporte |
| **Indicador_Fornecimento** | booleano | `ide/indFornecimento` (só metropolitano): BP-e de fornecimento (transporte de colaboradores, tripulação de outra empresa, embarque em até 5 dias da emissão) |
| **ID_Participante_Agencia** | referência (`Cad_Participante`), opcional | Grupo `agencia`: agência, preposto ou terceiro que vendeu o bilhete (nome, CNPJ e endereço vêm do participante) |
| **Nome_Passageiro** | texto (60), opcional | `infPassageiro/xNome` |
| **Cpf_Passageiro** | código (11), opcional | `infPassageiro/CPF` |
| **Tipo_Documento_Passageiro** | enumeração {rg, titulo_eleitor, passaporte, cnh, outros}, opcional | `infPassageiro/tpDoc` (1 a 5) |
| **Numero_Documento_Passageiro** | código (até 20), opcional | `infPassageiro/nDoc` |
| **Descricao_Documento_Passageiro** | texto (100), opcional | `infPassageiro/xDoc`: só quando o tipo é `outros` |
| **Data_Nascimento_Passageiro** | data, opcional | `infPassageiro/dNasc` |
| **Telefone_Passageiro** | código (7 a 12), opcional | `infPassageiro/fone` |
| **Email_Passageiro** | texto (60), opcional | `infPassageiro/email` |
| **ID_Tipo_Desconto** | referência (`Cad_Classe_Sistema`, domínio por modal), opcional | `infValorBPe/tpDesconto`. **O código muda de significado entre o rodoviário e o aéreo** (seção 7) |
| **Descricao_Desconto** | texto (100), opcional | `infValorBPe/xDesconto` |
| **Codigo_Desconto** | código (2 a 20), opcional | `infValorBPe/cDesconto`: código do desconto quando o tipo é "outros" |

O passageiro fica **no bilhete** (snapshot), e não em `Cad_Participante` (Q164-3): é pessoa que quase nunca tem cadastro, o dado muda de bilhete para bilhete e o leiaute permite estrangeiro por passaporte. O comprador, quando informado (`comp`, 0 a 1), é participante cadastrado (cliente da nota), com endereço, como em qualquer nota.

### 6.2 `Mov_Bpe_Viagem` (20 campos)

Uma linha por viagem do bilhete (`infViagem`, 1 a n no rodoviário e no aéreo). *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Bpe_Viagem** | identificador | --- |
| **ID_Bpe** | referência (`Mov_Bpe`) | O bilhete |
| **Sequencia** | número | Ordem da viagem no bilhete |
| **ID_Tipo_Viagem** | referência (`Cad_Classe_Sistema`, por modal) | `tpViagem`. Rodoviário: 00 regular, 01 extra. **Aéreo: 00 regular doméstico, 01 regular internacional, 02 não regular doméstico, 03 não regular internacional** |
| **ID_Tipo_Servico** | referência (`Cad_Classe_Sistema`) | `tpServ`. Rodoviário: 1 a 11 (convencional com e sem sanitário, semileito, leito com e sem ar, executivo, semiurbano, longitudinal, travessia, cama, micro-ônibus). Aéreo: 12 comercial e 13 executivo. Sem colisão |
| **ID_Tipo_Acomodacao** | referência (`Cad_Classe_Sistema`) | `tpAcomodacao`. Rodoviário: 1 a 5. Aéreo: 6 comum e 7 conforto. Sem colisão |
| **Tipo_Trecho** | enumeração {normal, trecho_inicial, conexao} | `tpTrecho` (1, 2 e 3) |
| **Data_Hora_Viagem** | data e hora | `dhViagem`: referência da viagem |
| **Data_Hora_Conexao** | data e hora, opcional | `dhConexao`: só quando o trecho é conexão |
| **Codigo_Percurso** | código (até 20), opcional | `cPercurso` (rodoviário) |
| **Descricao_Percurso** | texto (100), opcional | `xPercurso` |
| **Prefixo_Linha** | código (até 20), opcional | `prefixo` |
| **Numero_Poltrona** | código (até 3), opcional | `poltrona`: poltrona, assento ou cabine. O evento 110116 muda este valor |
| **Plataforma** | texto (10), opcional | `plataforma`: plataforma, carro ou barco de embarque |
| **ID_Tipo_Veiculo_Travessia** | referência (`Cad_Classe_Sistema`), opcional | `infTravessia/tpVeiculo` (29 tipos, de motocicleta a "passageiro", e 99 outros); só na travessia aquaviária |
| **Situacao_Veiculo_Travessia** | enumeração, opcional {vazio, carregado, nao_se_aplica} | `infTravessia/sitVeiculo` |
| **Numero_Voo** | código (até 20), opcional | `nroVoo` (aéreo) |
| **Sigla_Companhia_Aerea** | código (até 3), opcional | `SiglaCiaOperVoo`: sigla IATA da companhia que opera o voo |
| **Codigo_Aeroporto_Origem** | código (3 a 4), opcional | `cAeroOrig`: código IATA |
| **Codigo_Aeroporto_Destino** | código (3 a 4), opcional | `cAeroDest` |

### 6.3 `Mov_Bpe_Componente` (4 campos)

Componentes do valor do bilhete (`Comp`, 1 a n). *Vigência: não.* Segue o `Mov_Cte_Componente_Valor`.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Bpe_Componente** | identificador | --- |
| **ID_Bpe** | referência (`Mov_Bpe`) | O bilhete |
| **Tipo_Componente** | enumeração {tarifa, pedagio, taxa_embarque, seguro, taxa_manutencao_rodovia, servico_venda_integrada, bagagem, reserva_assento, transporte_animais, outros} | `tpComp`, **guardado pelo nome, não pelo código**: no rodoviário 06 é "serviço de venda integrada" e no aéreo 06 é "bagagem". O ERP converte para o código do leiaute na emissão |
| **Valor_Componente** | número | `vComp`. A soma dos componentes confere com `vBP` (aviso) |

### 6.4 `Mov_Bpe_Evento` (4 campos)

Dados próprios dos eventos 110116 e 110117, 1:1 com `Mov_Dfe_Evento` (mesmo padrão de `Mov_Cte_Entrega`). *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Dfe_Evento** | referência (`Mov_Dfe_Evento`), identidade | O evento |
| **Numero_Poltrona** | código (até 3), opcional | 110116: a nova poltrona. Atualiza `Mov_Bpe_Viagem.Numero_Poltrona` |
| **Quantidade_Volumes_Bagagem** | número, opcional | 110117, `qBagagem`: volumes carregados |
| **Valor_Servico_Bagagem** | número, opcional | 110117, `vTotBag`: valor do serviço de bagagem (pode ser zero em BP-e de complemento de ICMS). A tributação do serviço (grupo IBS/CBS do evento) vai para `Mov_Apuracao_Tributo_Item` com `Origem_Tipo` = `bpe_evento` |

### 6.5 Metropolitano: `Mov_Bpe_Tm_Viagem` (8 campos), `Mov_Bpe_Tm_Trecho` (9) e `Mov_Bpe_Tm_Componente` (4)

O BP-e metropolitano não vende bilhete a passageiro: **resume a bilhetagem de cada viagem de um coletivo**, com os contadores da catraca. *Vigência: não.*

**`Mov_Bpe_Tm_Viagem`** (`detBPeTM`, 1 a 99: um equipamento contador por linha):

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Bpe_Tm_Viagem** | identificador | --- |
| **ID_Bpe** | referência (`Mov_Bpe`) | O BP-e metropolitano |
| **Identificador_Equipamento_Contador** | número (1 a 999) | Atributo `idEqpCont` |
| **ID_Estado_Inicio_Viagem** | referência (`Cad_Estado`) | `UFIniViagem` |
| **ID_Estado_Fim_Viagem** | referência (`Cad_Estado`), opcional | `UFFimViagem` |
| **ID_Veiculo_Transporte** | referência (`Cad_Veiculo_Transporte`), opcional | O coletivo, quando cadastrado |
| **Placa** | código (7), opcional | `placa` do coletivo (antiga ou Mercosul) |
| **Prefixo_Linha** | código (até 20), opcional | `prefixo` |

**`Mov_Bpe_Tm_Trecho`** (`det`, 1 a 990 por viagem):

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Bpe_Tm_Trecho** | identificador | --- |
| **ID_Bpe_Tm_Viagem** | referência (`Mov_Bpe_Tm_Viagem`) | A viagem |
| **ID_Nota_Fiscal_Saida_Item** | referência (`Mov_Nota_Fiscal_Saida_Item`) | O item da nota que carrega `vBP`, `vBPLiq`, o ICMS e o IBS/CBS do trecho (como o `det` do CT-e Simplificado) |
| **Numero_Viagem** | número (1 a 999) | Atributo `nViagem` |
| **ID_Municipio_Inicio** | referência (`Cad_Municipio`) | `cMunIni` |
| **ID_Municipio_Fim** | referência (`Cad_Municipio`), opcional | `cMunFim` |
| **Contador_Inicio** | código (até 20) | `nContInicio`: leitura da catraca no início |
| **Contador_Fim** | código (até 20) | `nContFim` |
| **Quantidade_Passagens** | número | `qPass`: passagens do trecho. O total do documento é a soma |

**`Mov_Bpe_Tm_Componente`** (`Comp`, 1 a n por trecho: categorias de passageiro):

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Bpe_Tm_Componente** | identificador | --- |
| **ID_Bpe_Tm_Trecho** | referência (`Mov_Bpe_Tm_Trecho`) | O trecho |
| **Nome_Componente** | texto (15) | `xNome`: categoria, por exemplo ISENTOS, VT, CARTAO PRE-PAGO, IDOSOS |
| **Quantidade_Componente** | número (até 5 dígitos) | `qComp` |

Os totais do metropolitano (`qPass`, `vBP`, `vBPLiq`, `ICMSTot` e `IBSCBSTot`) são **somas dos trechos** e não se guardam.

## 7. Alterações em entidades existentes

| Entidade | Mudança | Campos | Por quê |
|---|---|---|---|
| `Mov_Nota_Fiscal_Saida_Pagamento` | Campos novos: `Numero_Documento_Pagamento` (`nDocPag`), `Descricao_Forma_Pagamento` (`xPag`), `Descricao_Bandeira` (`xBand`), `Numero_Nsu_Transacao` (`nsuTrans`), `Numero_Nsu_Host` (`nsuHost`), `Numero_Parcelas` (`nParcelas`) e `Informacoes_Adicionais_Cartao` (`infAdCard`) | **+7** | O grupo de pagamento do BP-e traz esses sete, que a NF-e e a NFC-e não usam no dicionário. Conferir se `xPag` já existe (Q164-E2) |
| `Cad_Filial_Perfil_Fiscal` | Campo novo `Numero_Tar` (TAR, Termo de Autorização de Serviço Regular, registro do emitente na ANTT ou na agência estadual, `emit/TAR`), com a vigência do perfil | **+1** | Dado do emitente, com vigência; o bilhete só o copia no XML |
| `Mov_Nota_Fiscal_Saida_Referenciada` | `Tipo_Referencia` ganha `bpe_substituido` (`infBPeSub/chBPe`), `bpe_multa_juros` (`gMultaJuros/chBPeRef`) e `bpe_multiplo` (`infBPeVinculado/chBPeMultiplo`, aéreo) | 0 | A referência de documento já existe |
| `Mov_Nota_Fiscal_Saida_Referenciada.ID_Motivo_Substituicao` | Valores novos para o BP-e: remarcação, transferência, transferência e remarcação, erro de tarifa, erro de tributação, decisão judicial, erro cadastral e outros (`tpSub` 1 a 7 e 9; o rodoviário só usa 1 a 3) | 0 | O campo já guarda o motivo da substituição (NFCom) |
| `Mov_Apuracao_Tributo_Item` | `Origem_Tipo` ganha `bpe_evento` (tributação do excesso de bagagem) | 0 | O evento 110117 tributa um serviço que não é item da nota |
| `Cad_Classe_Sistema` | Valor 63 em `modelo_documento_fiscal`; domínios novos: `tipo_viagem_bpe_rodoviario`, `tipo_viagem_bpe_aereo`, `tipo_desconto_bpe_rodoviario`, `tipo_desconto_bpe_aereo`, `tipo_servico_bpe`, `tipo_acomodacao_bpe`, `tipo_veiculo_travessia_bpe` e `forma_pagamento_bpe` (01 dinheiro, 02 cheque, 03 crédito, 04 débito, 05 vale-transporte, 06 PIX, 99 outros) | 0 | Vocabulário pequeno e fechado pelo schema. **A forma de pagamento do BP-e não é a da NF-e** (PIX é 06, contra 17) |
| `Cad_Dfe_Evento_Tipo` | Linhas do modelo 63: 110111, 110115, 110116, 110117, 110300, 110301, 412140 e 412141 | 0 | O tipo é chaveado por modelo e código; os mesmos códigos já existem no MDF-e com outro sentido |
| `Cad_Dfe_Leiaute` | Linhas do modelo 63: `BPe`, `BPeTA` e `BPeTM`, versão 1.00, com a data de cada NT como vigência | 0 | As datas esperam o texto das NT (Q164-E1) |
| `Cad_Cclasstrib_Documento` | Linhas para o modelo 63 | 0 | Carga; a tabela de cClassTrib do BP-e não veio |
| `Cad_Dfe_Parametro_Regra` | Parâmetros do modelo 63 (seção 9), **sem valor** até chegar o MOC | 0 | Regra legal é parâmetro com vigência |

## 8. Eventos

| Código | Evento | Quem registra | Proposta |
|---|---|---|---|
| 110111 | Cancelamento | Emitente | `Mov_Dfe_Evento` (`Justificativa`); `Mov_Documento_Fiscal.Status` passa a cancelado. O `nProt` do schema é o protocolo da própria autorização e é derivado. Vedar com aviso se houver substituição, vínculo de pagamento ativo ou evento de não embarque (conferir no MOC, Q164-E1) |
| 110115 | Não embarque | Emitente | `Mov_Dfe_Evento` (`Justificativa`) |
| 110116 | Alteração de poltrona | Emitente | `Mov_Bpe_Evento.Numero_Poltrona` |
| 110117 | Excesso de bagagem | Emitente | `Mov_Bpe_Evento` e tributação em `Mov_Apuracao_Tributo_Item` (`bpe_evento`) |
| 110300 e 110301 | Vínculo de pagamento e cancelamento | Emitente | `Mov_Dfe_Vinculo_Pagamento` e `Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado` (já aprovados) |
| 412140 | Tributação do Simples Nacional | **Fisco** | `Mov_Dfe_Evento` com `Papel_Autor` = `fisco` e `Mov_Dfe_Evento_Simples_Item` (documento 163, mesma estrutura; desenho provisório). Aqui o evento vale para o bilhete, e o `nItem` tem de ser 1 (ou o trecho, no metropolitano) |
| 412141 | Cancelamento da tributação do Simples | Fisco | `Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado` aponta para o 412140 (Q164-8) |

O evento do excesso de bagagem **gera receita e imposto novos** depois da emissão: o ERP registra o serviço, a tributação (IBS/CBS; o evento não tem grupo de ICMS) e avisa o contador sobre a escrituração (Q164-C3).

## 9. Regras de negócio e o Decreto 12.955/2026

Leitura do texto colado em 03/11/2026. As regras abaixo ficam no Motor de Regras ou em `Cad_Dfe_Parametro_Regra`, nunca em código fixo.

| Artigo | O que diz | O que muda no ERP |
|---|---|---|
| Art. 113, VI | Institui o BP-e, modelo 63, como documento fiscal eletrônico | Modelo 63 em `Cad_Classe_Sistema` |
| Art. 114 | Institui a NFAg 75, a DeRE e a NF-e ABI 77 | Fora deste desenho |
| Art. 124 | A chave de acesso tem CNPJ ou CPF, tipo do documento, ano e mês e número | A chave de 44 posições com CNPJ alfanumérico já está no `Mov_Documento_Fiscal` |
| Art. 131, III | A autorização de uso é o protocolo | `Protocolo_Autorizacao` do documento |
| Arts. 140 a 145 | Eventos fiscais | `Mov_Dfe_Evento`; prazos e vedações são parâmetro, sem valor até o MOC |
| Art. 135, § 1º, VI | Lista o DABPE entre os documentos auxiliares | A representação impressa é o `Mov_Documento_Fiscal.ID_Documento_Impresso`; o `boardPassBPe` (PDF417) fica só no XML |
| Art. 12, VI e § 13 | O local da operação no transporte de passageiros é o **início do transporte**; inclui a bagagem; trechos parciais e modais não importam | `Mov_Nota_Fiscal_Saida_Item.ID_Municipio_Incidencia_Ibs` = `Mov_Bpe.ID_Municipio_Inicio_Viagem`, derivado, com aviso se o usuário mudar (Q164-10). A bagagem do evento 110117 segue o mesmo local |
| Art. 13, § 7º | Na passagem internacional vendida de ida e volta em conjunto, a base de cálculo é **metade** do valor da venda de ida e volta | Regra do Motor com `Indicador_Destino_Exterior`; como dividir em um BP-e com mais de uma viagem é a Q164-C2 |
| Art. 233 | Isenta o transporte público coletivo urbano, semiurbano e metropolitano rodoviário e metroviário | Relevante para o BP-e metropolitano; o cClassTrib vem do catálogo, e o Motor sugere (Q164-C6) |
| Arts. 414 a 416 | Regime específico do transporte coletivo de passageiros: rodoviário, ferroviário e aquaviário intermunicipal e interestadual e aéreo regional com redução de 40%; ferroviário e aquaviário urbano com 100%; regras de crédito | O cClassTrib e a redução vêm do catálogo; o crédito é do lado do adquirente. Q164-C1 |
| Art. 439 | Compras governamentais | `gCompraGov` já está em `Mov_Nota_Fiscal_Saida_Compra_Governamental` |
| Art. 57 | Devolução e cancelamento | Cancelamento (110111) e substituição por BP-e `tpBPe` 3 |
| Art. 619 e Decreto 13.075/2026 | Vigência | As datas do BP-e dependem do texto das NT (Q164-E1) |

**Parâmetros previstos (sem valor):** `BPE-CANCELAMENTO-PRAZO`, `BPE-NAO-EMBARQUE-PRAZO`, `BPE-EMISSAO-ATRASO`, `BPE-CONTINGENCIA-PRAZO`, `BPE-VTOTDFE-FORMULA` (o mesmo conflito do CT-e: o `vTotDFe` é `vBP + IBS + CBS`, mas o `vBPLiq` é "sem tributos"), `BPE-NT-DATAS` (homologação e produção de cada NT) e `BPE-FORNECIMENTO-DIAS` (o texto do `indFornecimento` cita 5 dias entre a emissão e o embarque).

## 10. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Revisão 28 (real) | 995 | 10.844 |
| Revisão 29 prevista antes desta rodada (documentos 161 e 163, sem as Q161-1 e Q161-2) | 1.005 | 11.000 |
| **Q138-8 a Q138-10 (aprovadas hoje)**: 3 campos em `Cad_Lista_Legal_Item` | 0 | +3 |
| Revisão 29 prevista com as Q138 | 1.005 | 11.003 |
| **BP-e rodoviário, aquaviário e ferroviário, com os eventos:** `Mov_Bpe` (25 campos, sem os 2 do aéreo e os 2 do metropolitano), `Mov_Bpe_Viagem` (16 sem os 4 do aéreo), `Mov_Bpe_Componente` (4), `Mov_Bpe_Evento` (4), pagamento (+7), TAR (+1) | +4 | +57 |
| **Aéreo:** `Tipo_Compra_Aereo`, `Numero_Bilhete_Iata` e os 4 campos de voo | 0 | +6 |
| **Metropolitano:** `Data_Competencia`, `Indicador_Fornecimento` e as três entidades `Mov_Bpe_Tm_*` (8, 9 e 4) | +3 | +23 |
| **Total deste documento** | **+7** | **+86** |

| Cenário da revisão 29 | Entidades | Campos |
|---|---|---|
| Sem o BP-e | 1.005 | 11.003 |
| Só rodoviário, aquaviário e ferroviário | 1.009 | 11.060 |
| Mais o aéreo | 1.009 | 11.066 |
| Mais o metropolitano (tudo) | **1.012** | **11.089** |

Com as Q161-1 e Q161-2 aprovadas, somam-se mais 2 campos em todos os cenários.

## 11. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q164-1** | Quais leiautes entram **agora**: rodoviário, aquaviário e ferroviário (4 entidades, 57 campos); **aéreo** (+6 campos); **metropolitano** (+3 entidades, +23 campos)? Pela regra do documento 42 (D-N68), o que não tem cliente fica como esboço | Rodoviário, aquaviário e ferroviário e aéreo agora (63 campos); metropolitano só com cliente |
| **Q164-2** | O BP-e emitido é **nota de saída modelo 63 com um item de serviço** (um item por trecho no metropolitano) mais `Mov_Bpe`, como o CT-e (D-N67)? | **Sim** |
| **Q164-3** | O **passageiro** fica como campos do bilhete (8 campos em `Mov_Bpe`), e não como participante; o **comprador**, quando informado, é participante cadastrado? | **Sim** |
| **Q164-4** | O grupo de pagamento ganha **+7 campos** em `Mov_Nota_Fiscal_Saida_Pagamento` e a forma de pagamento do BP-e usa **domínio próprio** (`forma_pagamento_bpe`: PIX é 06, não 17)? | **Sim** |
| **Q164-5** | A substituição e a multa e juros usam a **referência de documento** (3 valores novos) e o motivo de substituição existente (valores novos), sem campo novo? | **Sim** |
| **Q164-6** | Os domínios que colidem entre modais (`tpComp`, `tpDesconto`, `tpViagem`) são **por modal**, e o componente é guardado **pelo nome**, não pelo código? | **Sim** |
| **Q164-7** | Os eventos do modelo 63 entram em `Cad_Dfe_Evento_Tipo`; `Mov_Bpe_Evento` (4 campos) guarda a poltrona e a bagagem; a tributação da bagagem vai para a apuração com `Origem_Tipo` = `bpe_evento`; o evento do Simples reaproveita `Mov_Dfe_Evento_Simples_Item` (documento 163)? | **Sim** |
| **Q164-8** | O cancelamento da tributação do Simples é **412141** no BP-e (schema) e **110001** na NF-e (NT do documento 163): o ERP registra **cada um no seu modelo**, sem tentar unificar? | **Sim** |
| **Q164-9** | O **TAR** fica no perfil fiscal da filial, com vigência (`Cad_Filial_Perfil_Fiscal.Numero_Tar`, +1 campo)? | **Sim** |
| **Q164-10** | O município de incidência do IBS do item é **derivado do início da viagem** (Decreto, art. 12, VI), com aviso se o usuário mudar? | **Sim** |
| **Q164-11** | Os parâmetros do BP-e (prazos, fórmula do total, datas das NT) entram em `Cad_Dfe_Parametro_Regra` **sem valor** até chegarem o MOC e as NT? | **Sim** |
| **Q164-12** | Você envia o **MOC do BP-e**, o **DABPE**, o texto da **NT 2026.004 v1.01** e das **NT 2026.005 (BP-e)**, e a tabela de **cClassTrib aplicável ao BP-e**? (Soma-se à Q163-5) | **Sim** |

## 12. Para o contador e para a equipe

| Id | Pendência | Tratamento provisório |
|---|---|---|
| **Q164-C1** | **Regime específico do transporte coletivo de passageiros** (Decreto, arts. 414 a 416): quais cClassTrib e que redução (40% ou 100%) o BP-e carrega em cada modal e trecho, e como fica o crédito do comprador? | O Motor sugere pelo catálogo e o usuário confirma; sem cálculo próprio |
| **Q164-C2** | **Base de cálculo internacional** (art. 13, § 7º): metade do valor quando ida e volta são vendidas juntas. Em um BP-e com duas viagens, qual é a base de cada uma e em qual viagem fica o "início do transporte"? | Aviso e preenchimento manual da base |
| **Q164-C3** | **Excesso de bagagem** (110117): a receita e o imposto nascem depois da emissão. Como escriturar (o evento não tem ICMS)? E o `vTotBag` zero em "BP-e de complemento de ICMS"? | Registrar o serviço e a tributação com `Situacao_Dado` provisório |
| **Q164-C4** | **`vTotDFe`**: o schema diz `vBP + IBS + CBS`, mas o `vBPLiq` é "sem tributos". Em 2026 e a partir de 2027, o IBS e a CBS estão dentro do `vBP`? (mesmo conflito do CT-e, Q-6 do documento 42) | Fórmula por ano em parâmetro; o total é derivado |
| **Q164-C5** | **`vINSSRet`** (aéreo múltiplo): onde registrar a retenção previdenciária do BP-e múltiplo (fretamento)? | Retenção na apuração do item, com aviso |
| **Q164-C6** | **Metropolitano e o art. 233** (isenção do transporte coletivo urbano, semiurbano e metropolitano rodoviário e metroviário): o BP-e TM sempre tem CST de isenção? O leiaute ainda traz ICMS e `CFOP` | O Motor sugere; sem regra fixa |
| **Q164-E1** | **Datas das NT do BP-e** e a marca de 01/12/2026 do BP-e aéreo (documentos 14 e 161): **não achei data nos schemas**; os textos das NT não vieram | `BPE-NT-DATAS` sem valor; a marca de 01/12/2026 fica como leitura anterior, não confirmada |
| **Q164-E2** | Conferir no DDL se `xPag` e `xBand` já existem em `Mov_Nota_Fiscal_Saida_Pagamento` (os comentários mostram 10 colunas, sem eles) | Contar como novos até a conferência |
| **Q164-E3** | O `indFornecimento` diz que "dispensa o evento de confirmação de embarque", mas **não há esse evento nos schemas**. Existe, ou é do MOC? | Sem desenho |

## 13. Limites

- **Fonte única: os schemas.** Não li texto de NT, MOC, DABPE nem a tabela de meios de pagamento. Prazos, vedações de cancelamento, regras de rejeição e as datas de cada NT ficam sem valor (Q164-E1).
- **Classifiquei por área,** não linha a linha. As 600 linhas folha (233, 194 e 173) estão contadas por grupo; o aéreo soma viagem, valores, impostos e pagamento em um bloco só (94).
- **Os eventos** foram lidos nos 8 XSD, mas sem o texto do MOC não sei **quem pode registrar** cada um nem em que prazo.
- **O Decreto 12.955** foi lido no texto colado; cito artigos que li, e o contador confere os arts. 414 a 416 e 233 antes de ativar o catálogo.
- **O metropolitano** é o desenho menos seguro: um BP-e resume a bilhetagem da frota, e não sei se algum cliente da Mlegate o emite (Q164-1).
- Nada foi validado pelo contador.

# Origem: documento 165

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): 3 de novembro de 2026.*

## Entrada de NFGas (76) e NF3e (66), conferência de NFAg (75) e NFCom (62) e NT 2026.005 SN do CT-e — Documento 165

> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 28** (995 entidades, 10.844 campos). Este documento lê os pacotes de schemas e os MOCs que você enviou em 03/11/2026 e propõe: (1) o desenho da **entrada** da NFGas e da NF3e; (2) a conferência da NFAg e da NFCom contra as NT 2026.001, 2026.002, 2026.004 e 2026.005; (3) o efeito da **NT 2026.005 do CT-e (Simples Nacional)**. Pelo D-N141, as quatro notas de utilidade e comunicação são **só de entrada**; o desenho de emissão fica como reserva.

*Lidos por inteiro: os pacotes de schemas da NFGas (versões 1.00d a 1.01a corrigida, NT 2026.002 e NT 2026.004), da NF3e (NT 2026.002 e NT 2026.004), da NFAg (1.00j, NT 2026.001, NT 2026.002 e NT 2026.004) e da NFCom (NT 2026.002, NT 2026.004 e NT 2026.005 SN); os MOCs da NFGas (visão geral 1.00g, anexo I e DANFGas) e da NFAg (visão geral 1.00l, anexo I e DANFAG); o PDF da NT 2026.005 do CT-e. **Não li** o texto de nenhuma NT de NFAg, NFGas, NF3e e NFCom (só vieram schemas e MOCs), o MOC da NF3e nem o da NFCom (seção 12).*

Mlegate · Alberto Beyeler · 3 de novembro de 2026

## 1. Resumo

- **A entrada de NFGas e NF3e cabe no padrão que já existe.** O dicionário já tem, para a entrada de utilidades, o ponto de serviço (`Cad_Ponto_Servico_Utilidade`), a nota de utilidade (`Mov_Nota_Fiscal_Utilidade`), a fatura (`Mov_Nota_Fiscal_Entrada_Fatura`) e a referência de documento (`Mov_Nota_Fiscal_Entrada_Referenciada`). O que falta são os dados próprios de cada modelo: **tarifa, bandeira, medição e contrato** (e, na energia, o **sistema de compensação, o SCEE**).
- **Proposta, igual à da NFCom e da NFAg (D-N67 e D-N141):** a nota recebida é uma **nota de entrada com itens**, mais uma **extensão 1:1** por modelo (`Mov_Nfgas_Entrada` e `Mov_Nf3e_Entrada`) e entidades-filha para os grupos que se repetem.
- **Total proposto: 15 entidades novas e 159 campos** (142 em entidades novas e 17 em entidades existentes). A NFGas tem 6 entidades e 54 campos; a NF3e, 9 entidades e 88 campos.
- **NFAg:** o dicionário foi desenhado sobre as versões 1.00b a 1.00d. As NT 2026.001, 2026.002 e 2026.004 trazem **faturamento agregado e agregador** (`tpFat` 4 e 5), pagamento antecipado, ISUF, e o item líquido. **Faltam 4 campos** em entidades existentes e valores novos em domínios; o vínculo de pagamento (110300) já está coberto pelo genérico.
- **NFCom:** só a **NT 2026.005 SN** é novidade; ela não cria campo. Falta apenas o `gPagAntecipado` no item, coberto pelos 2 campos comuns da seção 7.
- **CT-e, NT 2026.005 SN:** **nenhum campo novo.** O regime do Simples é derivado, a tributação `gTribSN` vai para o complemento do item e o evento 412140 reaproveita `Mov_Dfe_Evento_Simples_Item` (documento 163). Há datas e uma regra nova (seção 9).
- **Achados importantes:** (a) a finalidade 3 da NF3e (**"normal com ajuste"**) está **descontinuada** no schema, mas o schema ainda traz o grupo de ajuste; (b) o **MOC da NFAg 1.00l está atrás do schema** (não cita `tpFat` 4 e 5) e o **MOC da NFGas** tem uma inconsistência sobre o `tpFat` (seção 12); (c) os motivos de substituição **mudam por modelo**: NFGas 01 a 06, NF3e 01 a 05, NFAg 01 a 09.

## 2. Fontes lidas

| Fonte | O que li | O que não li |
|---|---|---|
| NFGas (76) | Schemas 1.00d a 1.01a corrigida, NT 2026.002 RTC 1.01 e NT 2026.004 RTC 1.01; MOC visão geral 1.00g, anexo I e DANFGas 1.00a | Texto das NT 2026.001, .002 e .004; tabela de classificação de item do gás |
| NF3e (66) | Schemas 1.00a das NT 2026.002 e 2026.004 | MOC, anexos, DANF3e e texto das NT; tabela de classificação de item da energia |
| NFAg (75) | Schemas 1.00j, NT 2026.001 (vínculo de pagamento 1.01 corrigida), 2026.002 e 2026.004; MOC visão geral 1.00l, anexo I e DANFAG | Texto das NT |
| NFCom (62) | Schemas NT 2026.002, 2026.004 e 2026.005 SN | MOC e texto das NT |
| CT-e | NT 2026.005 SN v1.00 (PDF) | Schemas desta NT |

Onde o MOC e o schema divergem, **valeu o schema** e a divergência foi para a seção 12.

## 3. O leiaute, em uma tabela

| | NFGas (76) | NF3e (66) |
|---|---|---|
| Faturamento | `tpFat`: 1 normal, 2 agregado, 3 agregador | Normal e substituição (`finNF3e` 1 e 2); **3 = ajuste, descontinuada** |
| Cliente | `instalacao` (id da instalação, cliente, tipo, classe, contrato, GPS, roteiro) | `acessante` (id de acesso, cliente, **tipo de acesso 0 a 8**, classe, **subclasse**, fase, **grupo de tensão 01 a 14**, **modalidade tarifária 01 a 10**, GPS, roteiro) |
| Contratado | `gVolContrat` (até 20) em m³ | `gGrContrat` (até 20) em kW ou kWh, com posto tarifário |
| Medição | `gMed` (até 99): medidor ou conversor, leituras, tipo de medidor | `gMed` (até 20): medidor, datas; os valores lidos ficam **no item** |
| Item | `gNormal` (item, tarifa, fatores de correção, taxa) ou `gAgregadora` | `NFdet` (1 a 13) com `det`: item, **tarifa TE/TUSD, bandeira**, medição por grandeza, ajuste |
| Energia | — | `gSCEE`: geradoras e saldos de crédito por posto |
| Substituição | `gSub`: chave ou **NF em papel** (CNPJ, série, número, competências, hash do convênio 115) | `gSub`: chave ou **NF modelo 06**; `gJudic` para nota separada judicialmente |
| Fatura | `gFat` (obrigatória no normal e no agregador; vedada no agregado) | `gFat` (obrigatória) |
| Outros | `gAgencia`, `gHistCons`, `infAdic` | `gANEEL` (`gHistFat`), `infAdic` |

Os eventos (cancelamento, vínculo de pagamento 110300 e 110301, Simples 412140 e 412141) já são genéricos em `Mov_Dfe_Evento` e `Cad_Dfe_Evento_Tipo` (chaveados por modelo e código); entram só como **linhas de carga** (seção 8).

## 4. Como a entrada se liga ao dicionário

| Dado da nota recebida | Onde fica | Estado |
|---|---|---|
| Emitente, destinatário, chave, datas, totais, tributos (ICMS, PIS, COFINS, IBS, CBS) | `Mov_Documento_Fiscal`, `Mov_Nota_Fiscal_Entrada` e `Mov_Apuracao_Tributo_Item` | Existe |
| Item (produto, quantidade, valor, valor líquido) | `Mov_Nota_Fiscal_Entrada_Item` (já tem valor unitário e total líquidos) | Existe |
| Fatura e código de barras | `Mov_Nota_Fiscal_Entrada_Fatura` | Existe |
| Referência a nota substituída, papel e judicial | `Mov_Nota_Fiscal_Entrada_Referenciada` | **+5 campos e 2 valores** |
| Vínculo de pagamento (110300) | `Mov_Dfe_Vinculo_Pagamento` | Existe |
| Compra governamental | `Mov_Nota_Fiscal_Entrada_Compra_Governamental` | Existe |
| Unidade consumidora ou instalação | `Cad_Ponto_Servico_Utilidade` e `Cad_Ponto_Servico_Identificador` | **+6 campos** |
| Classe, fase, tensão, faixa de consumo | `Mov_Nota_Fiscal_Utilidade` (já tem `Tipo_Ligacao`, `Grupo_Tensao`, `ID_Faixa_Consumo`) | Mapear às tabelas SPED 4.4.x (Q165-E4) |
| Dados próprios do modelo | **Entidades novas desta proposta** | **Novo** |

## 5. NFGas (modelo 76): entidades e campos propostos

### 5.1 `Mov_Nfgas_Entrada` (8 campos)

Extensão 1:1 da nota de entrada modelo 76. *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nfgas_Entrada** | identificador | --- |
| **ID_Nota_Fiscal_Entrada** | referência (`Mov_Nota_Fiscal_Entrada`), única | A nota a que a extensão pertence |
| **ID_Ponto_Servico_Utilidade** | referência (`Cad_Ponto_Servico_Utilidade`), opcional | A instalação (`instalacao`). **Opcional**, porque é opcional na nota agregadora (`tpFat` 3). Casada pelo `idInstalacao` |
| **Codigo_Cliente** | texto (até 20), opcional | `idCodCliente`: o código do cliente na distribuidora |
| **Identificador_Instalacao** | texto (até 15), opcional | `idInstalacao` como veio, para casar com o ponto quando ele ainda não existe |
| **ID_Tipo_Faturamento** | enumeração {normal, agregado, agregador} | `ide/tpFat`. Domínio `tipo_faturamento_nfgas` |
| **ID_Municipio_Fato_Gerador** | referência (`Cad_Municipio`), opcional | Município do fato gerador do documento (`ide/cMunFG`, quando o schema o traz) |
| **Tipo_Pagamento_Antecipado** | enumeração, opcional {nao_continuado, continuado, abatimento} | `ide/tpPagAnt` (1, 2 e 3). Com `abatimento`, os itens citam a nota antecipada (seção 7) |

### 5.2 `Mov_Nfgas_Entrada_Item` (14 campos)

Dados do item que não cabem no item comum. Uma linha por item. *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nfgas_Entrada_Item** | identificador | --- |
| **ID_Item** | referência (`Mov_Nota_Fiscal_Entrada_Item`), única | O item comum |
| **ID_Classificacao_Item** | referência (`Cad_Classificacao_Item_Utilidade`), opcional | `cClass`: 7 dígitos, da tabela de classificação de item do gás (validada por regra de validação). A tabela não veio (Q165-12) |
| **ID_Origem_Quantidade** | enumeração (domínio `origem_quantidade_nfgas`, 1 a 8) | `indOrigemQtd`: média, medido, contratada, residual estimado, residual medido e os demais do schema |
| **Fator_Poder_Calorifico** | decimal, opcional | `fatorPCS`. Se informado, multiplica o valor unitário; deve ser maior que zero |
| **Fator_Correcao_Ptz** | decimal, opcional | `fatorPTZ` |
| **Fator_Correcao_Pressao** | decimal, opcional | `fatorP` |
| **Fator_Correcao_Temperatura** | decimal, opcional | `fatorT` |
| **Indicador_Devolucao** | booleano | `indDevolucao` = 1: devolução do valor do item |
| **Percentual_Taxa_Regulatoria** | percentual, opcional | `pTaxa`, do grupo de taxa da agência reguladora |
| **Valor_Taxa_Regulatoria** | valor, opcional | `vTaxa` |
| **Valor_Total_Documento_Agregado** | valor, opcional | Só na nota agregadora (`tpFat` 3): `gAgregadora/vTotDFe` da nota agregada que o item cita. A soma é **conferida** contra o total da nota |
| **Chave_Nota_Anterior** | chave (44), opcional | `det/@chNFGasAnt`: a nota agregada de onde o item vem (agregadora) |
| **Numero_Item_Anterior** | inteiro, opcional | `det/@nItemAnt` |

### 5.3 `Mov_Nfgas_Entrada_Item_Tarifa` (8 campos)

Tarifa aplicada por período (`gTarif`, até 20 por item). *Vigência: não* (é dado do documento).

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nfgas_Entrada_Item_Tarifa** | identificador | --- |
| **ID_Nfgas_Entrada_Item** | referência (`Mov_Nfgas_Entrada_Item`) | O item |
| **Data_Inicio_Tarifa** | data | `dIniTarif` |
| **Data_Fim_Tarifa** | data, opcional | `dFimTarif` |
| **Numero_Ato** | texto (4) | `nAto`: o ato da agência que aprovou a tarifa |
| **Ano_Ato** | inteiro (4) | `anoAto` |
| **ID_Faixa_Prevista_Consumo** | enumeração {fixa, media} | `tpFaixaCons` |
| **Valor_Tarifa_Aplicada** | decimal (9,8) | `vTarifAplic` |

### 5.4 `Mov_Nfgas_Entrada_Medidor` (12 campos)

Equipamentos de medição da nota (`gMed`, até 99). *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nfgas_Entrada_Medidor** | identificador | --- |
| **ID_Nfgas_Entrada** | referência (`Mov_Nfgas_Entrada`) | A nota |
| **Numero_Medidor** | inteiro (01 a 99) | `@nMed`: o número que os itens usam para citar a medição |
| **Identificacao_Equipamento** | texto (até 20) | `idEqp` |
| **Data_Leitura_Anterior** | data | `dMedAnt`. Na primeira leitura, a data de instalação do hidrômetro ou medidor |
| **Valor_Leitura_Anterior** | decimal (13,4) | `vMedAnt` |
| **Data_Leitura_Atual** | data | `dMedAtu` |
| **Valor_Leitura_Atual** | decimal (13,4) | `vMedAtu` |
| **Data_Proxima_Leitura** | data, opcional | `dMedProx` |
| **Tipo_Equipamento** | enumeração {medidor, conversor} | `tpEqp` |
| **Tipo_Medidor** | enumeração, opcional {turbina, rotativo, diafragma, ultrassonico} | `tpMedidor`. **Só** quando o equipamento é medidor |
| **Descricao_Ponto_Consumo** | texto (até 60), opcional | `descPontoCons` |

### 5.5 `Mov_Nfgas_Entrada_Item_Medicao` (7 campos)

Liga o item à medição e ao volume contratado (`prod/gMedicao`). Só nos itens de origem "medido" (2) e "residual medido" (5). *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nfgas_Entrada_Item_Medicao** | identificador | --- |
| **ID_Nfgas_Entrada_Item** | referência (`Mov_Nfgas_Entrada_Item`), única | O item |
| **ID_Nfgas_Entrada_Medidor** | referência (`Mov_Nfgas_Entrada_Medidor`) | `gMedicao/nMed` |
| **ID_Nfgas_Entrada_Volume_Contratado** | referência (`Mov_Nfgas_Entrada_Volume_Contratado`), opcional | `gMedicao/nContrat` |
| **Valor_Medido** | decimal (13,4), opcional | `gMedida/vMed` = (leitura atual − anterior) × constante. Em m³. **Conferido**, com aviso |
| **ID_Motivo_Nao_Leitura** | enumeração, opcional {consumidor, distribuidora, independente} | `tpMotNaoLeitura`. Só quando **não houve medida** |
| **Descricao_Motivo_Nao_Leitura** | texto (até 200), opcional | `xMotNaoLeitura` |

### 5.6 `Mov_Nfgas_Entrada_Volume_Contratado` (5 campos)

Volumes contratados (`gVolContrat`, até 20). *Vigência: não.*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nfgas_Entrada_Volume_Contratado** | identificador | --- |
| **ID_Nfgas_Entrada** | referência (`Mov_Nfgas_Entrada`) | A nota |
| **Numero_Volume_Contratado** | inteiro (01 a 20) | `@nContrat` |
| **ID_Tipo_Volume_Contratado** | enumeração (domínio `tipo_volume_contratado_nfgas`) | `tpVolContrat`: 1 demanda mínima, 2 montante de uso do sistema de distribuição, 3 encargo de capacidade, 4 volume contratado |
| **Quantidade_Contratada_M3** | decimal (13,6) | `qUnidContrat`, em m³ |

## 6. NF3e (modelo 66): entidades e campos propostos

### 6.1 `Mov_Nf3e_Entrada` (9 campos)

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada** | identificador | --- |
| **ID_Nota_Fiscal_Entrada** | referência (`Mov_Nota_Fiscal_Entrada`), única | A nota |
| **ID_Ponto_Servico_Utilidade** | referência (`Cad_Ponto_Servico_Utilidade`) | A unidade consumidora (`acessante/idAcesso`) |
| **Codigo_Cliente** | texto (até 20), opcional | `idCodCliente` |
| **Identificador_Acesso** | texto (até 15) | `idAcesso` como veio |
| **ID_Municipio_Fato_Gerador** | referência (`Cad_Municipio`) | `ide/cMunFG` |
| **Tipo_Pagamento_Antecipado** | enumeração, opcional | `ide/tpPagAnt` (1, 2 e 3) |
| **ID_Tipo_Participacao_Scee** | enumeração, opcional | `gSCEE/tpPartComp` (1 a 5): minigeração ou microgeração (uma UC), autoconsumo remoto, geração compartilhada, etc. Vazio quando a nota não participa do SCEE |
| **Chave_Nf3e_Origem_Judicial** | chave (44), opcional | `gJudic/chNF3e`: a NF3e original que foi separada judicialmente. Também vai para a referência de documento (`separada_judicialmente`); aqui fica só a chave para consulta direta |

> A chave de origem judicial **duplica** a referência. Se você preferir só a referência, o campo sai (−1 campo); a Q165-9 pergunta.

### 6.2 `Mov_Nf3e_Entrada_Item` (13 campos)

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Item** | identificador | --- |
| **ID_Item** | referência (`Mov_Nota_Fiscal_Entrada_Item`), única | O item comum |
| **ID_Classificacao_Item** | referência, opcional | `cClass`: tabela de classificação de item da NF3e de energia (não veio) |
| **ID_Origem_Quantidade** | enumeração (domínio `origem_quantidade_nf3e`, 1 a 6) | `indOrigemQtd`: média, medida, contratada, calculada, custo de disponibilidade e o último do schema |
| **Indicador_Preco_Acl** | booleano | `indPrecoACL`: valor declarado na DEVEC (convênio ICMS 77/11). Exige ICMS10 e proíbe o grupo de tarifa |
| **Indicador_Devolucao** | booleano | `indDevolucao` |
| **Valor_Pis_Efetivo** | valor, opcional | `vPISEfet`. O PIS "efetivo" é o que o fornecedor realmente recolheu (Q165-C2) |
| **Valor_Cofins_Efetivo** | valor, opcional | `vCOFINSEfet` |
| **ID_Tipo_Ajuste** | enumeração, opcional | `gAjusteNF3eAnt/tpAjuste` (1 a 4). **Descontinuado** com a finalidade 3; mantido só para notas já recebidas |
| **ID_Motivo_Ajuste** | enumeração, opcional | `motAjuste` (1 a 5) |
| **Chave_Nota_Anterior** | chave (44), opcional | `NFdet/@chNF3eAnt` |
| **Numero_Item_Anterior** | inteiro, opcional | `det/@nItemAnt` |
| **Hash_Nota_Mod6_Anterior** | texto (32), opcional | `NFdet/@mod6HashAnt`: hash do registro da nota modelo 06 anterior |

Os **valores do item anterior** (`detItemAnt`: vItem, qFaturada, vProd, tributos e retenções do item ajustado) **ficam só no XML**: são dado de uma nota que já existe no ERP pela chave.

### 6.3 `Mov_Nf3e_Entrada_Item_Tarifa` (13 campos)

Tarifa homologada e aplicada por período (`gTarif`, até 6 por item).

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Item_Tarifa** | identificador | --- |
| **ID_Nf3e_Entrada_Item** | referência (`Mov_Nf3e_Entrada_Item`) | O item |
| **Data_Inicio_Tarifa** | data | `dIniTarif` |
| **Data_Fim_Tarifa** | data | `dFimTarif` |
| **ID_Tipo_Ato** | enumeração {reh, despacho, ren} | `tpAto` (1 a 3): resolução homologatória, despacho, resolução normativa |
| **Numero_Ato** | texto (4) | `nAto` |
| **Ano_Ato** | inteiro (4) | `anoAto` |
| **ID_Tipo_Tarifa** | enumeração {te, tusd} | `tpTarif` |
| **ID_Posto_Tarifario** | enumeração (domínio `posto_tarifario`, 0 a 7) | `cPosTarif`: único, ponta, fora ponta, intermediário e os demais |
| **ID_Unidade_Medida** | enumeração {kw, kwh} | `uMed` (kW só na TUSD) |
| **Valor_Tarifa_Homologada** | decimal (9,8) | `vTarifHom` |
| **Valor_Tarifa_Aplicada** | decimal (9,8) | `vTarifAplic` |
| **ID_Motivo_Diferenca_Tarifa** | enumeração (01 a 04) | `motDifTarif`: decisão judicial, decisão da distribuidora e os demais. **Aviso** quando a aplicada difere da homologada e o motivo falta |

### 6.4 `Mov_Nf3e_Entrada_Item_Bandeira` (8 campos)

Adicional de bandeira tarifária (`gAdBand`, até 3 por item).

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Item_Bandeira** | identificador | --- |
| **ID_Nf3e_Entrada_Item** | referência (`Mov_Nf3e_Entrada_Item`) | O item |
| **Data_Inicio_Adicional** | data | `dIniAdBand` |
| **Data_Fim_Adicional** | data | `dFimAdBand` |
| **ID_Tipo_Bandeira** | enumeração (domínio `bandeira_tarifaria`, 1 a 5) | `tpBand`: verde, amarela, vermelha patamar 1, vermelha patamar 2, escassez |
| **Valor_Adicional** | decimal (13,10) | `vAdBand`: o adicional pelo consumo faturado |
| **Valor_Adicional_Aplicado** | decimal (13,10) | `vAdBandAplic` |
| **ID_Motivo_Diferenca_Adicional** | enumeração (01 a 04) | `motDifBand` |

### 6.5 `Mov_Nf3e_Entrada_Grandeza_Contratada` (6 campos) e `Mov_Nf3e_Entrada_Medidor` (6 campos)

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Grandeza_Contratada** | identificador | --- |
| **ID_Nf3e_Entrada** | referência (`Mov_Nf3e_Entrada`) | A nota |
| **Numero_Contrato** | inteiro (01 a 20) | `@nContrat` |
| **ID_Tipo_Grandeza_Contratada** | enumeração (1 a 4) | `tpGrContrat`: demanda, montante de uso do sistema de distribuição e os demais |
| **ID_Posto_Tarifario** | enumeração (0 a 3) | `tpPosTar` |
| **Quantidade_Contratada** | decimal (13,6) | `qUnidContrat`, em kW ou kWh |

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Medidor** | identificador | --- |
| **ID_Nf3e_Entrada** | referência (`Mov_Nf3e_Entrada`) | A nota |
| **Numero_Medidor** | inteiro (01 a 20) | `@nMed` |
| **Identificacao_Medidor** | texto (até 20) | `idMedidor` |
| **Data_Leitura_Anterior** | data | `dMedAnt` |
| **Data_Leitura_Atual** | data | `dMedAtu` |

### 6.6 `Mov_Nf3e_Entrada_Item_Medicao` (15 campos)

A medição **da NF3e fica no item** (na NFGas fica no medidor). Uma linha por item medido.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Item_Medicao** | identificador | --- |
| **ID_Nf3e_Entrada_Item** | referência (`Mov_Nf3e_Entrada_Item`), única | O item |
| **ID_Nf3e_Entrada_Medidor** | referência (`Mov_Nf3e_Entrada_Medidor`) | `gMedicao/nMed` |
| **ID_Nf3e_Entrada_Grandeza_Contratada** | referência, opcional | `gMedicao/nContrat` |
| **ID_Tipo_Grandeza_Medida** | enumeração (domínio `tipo_grandeza_medida`, 00 a 05) | `tpGrMed`: demanda, demanda reativa, energia ativa, energia ativa injetada e os demais |
| **ID_Posto_Tarifario** | enumeração (0 a 7) | `cPosTarif` |
| **ID_Unidade_Medida** | enumeração {kw, kwh, kvar, kvarh} | `uMed` |
| **Valor_Leitura_Anterior** | decimal (13,4) | `vMedAnt` |
| **Valor_Leitura_Atual** | decimal (13,4) | `vMedAtu` |
| **Fator_Multiplicacao** | decimal (13,6) | `vConst` |
| **Valor_Medido** | decimal (13,4) | `vMed` = (atual − anterior) × constante. **Conferido**, com aviso |
| **Percentual_Perda_Transformacao** | percentual | `pPerdaTran` |
| **Valor_Medido_Apos_Perda_Transformacao** | decimal (13,4) | `vMedPerdaTran` = `vMed` × (1 + perda/100). **Conferido** |
| **Valor_Medido_Apos_Perda_Tecnica** | decimal (13,4), opcional | `vMedPerdaTec` |
| **ID_Motivo_Nao_Leitura** | enumeração, opcional {consumidor, distribuidora, independente} | `tpMotNaoLeitura`. Exclusivo com a medida |

### 6.7 SCEE: `Mov_Nf3e_Entrada_Scee_Geradora` (9 campos) e `Mov_Nf3e_Entrada_Scee_Saldo` (9 campos)

Sistema de compensação de energia (`gSCEE`). A geradora aloca energia a esta unidade; o saldo guarda os créditos por posto.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Scee_Geradora** | identificador | --- |
| **ID_Nf3e_Entrada** | referência (`Mov_Nf3e_Entrada`) | A nota |
| **Identificador_Unidade_Geradora** | texto (até 20) | `idAcessGer` |
| **Potencia_Instalada_Kw** | decimal (5,3) | `vPotInst` |
| **ID_Fonte_Energia** | enumeração (1 a 5) | `tpFonteEnergia`: hidráulica, solar, eólica, térmica, híbrida |
| **Energia_Alocada_Kwh** | decimal (8,3) | `enerAloc` |
| **ID_Posto_Tarifario_Alocada** | enumeração (0 a 3) | `tpPosTar` |
| **Energia_Injetada_Kwh** | decimal (8,3) | `enerInjet` |
| **ID_Posto_Tarifario_Injetada** | enumeração (0 a 3) | `tpPosTarInjet` |

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Nf3e_Entrada_Scee_Saldo** | identificador | --- |
| **ID_Nf3e_Entrada** | referência (`Mov_Nf3e_Entrada`) | A nota |
| **Numero_Tipo_Saldo** | inteiro (1 a 10), opcional | `@nTipoSaldo`: agrupador de saldos múltiplos por posto; vazio no saldo simples |
| **ID_Posto_Tarifario** | enumeração (0 a 3) | `tpPosTar` |
| **Saldo_Anterior_Kwh** | decimal (11,4) | `vSaldAnt` |
| **Creditos_Expirados_Kwh** | decimal (11,4) | `vCredExpirado` |
| **Saldo_Atual_Kwh** | decimal (11,4) | `vSaldAtual` |
| **Creditos_A_Expirar_Kwh** | decimal (11,4) | `vCredExpirar`: a próxima parcela a expirar |
| **Competencia_Expiracao** | competência (AAAAMM) | `CompetExpirar` |

> Os créditos de energia **têm valor econômico**. O ERP só registra; o que o contador faz com o saldo é a Q165-C5.

### 6.8 O que fica só no XML

| Grupo | Por quê |
|---|---|
| `gProcRef` e `gProc` (processo judicial ou administrativo que altera valores) | Dado de processo; a nota recebida já traz os valores finais. Sem uso fiscal no ERP |
| `gHistCons` (NFGas), `gANEEL/gHistFat` (NF3e) | Histórico de consumo para o consumidor ler; não gera lançamento |
| `gAgencia` (NFGas) e `gContab` | Dados da agência reguladora e de contabilidade do emitente |
| `detItemAnt` da NF3e | Já existe na nota anterior |
| `infAdic`, `autXML`, `gRespTec`, `qrCod`, `ISUFEmit` do emitente | Cabeçalho comum do DF-e |

## 7. Alterações em entidades existentes

| Entidade | Mudança | Campos | Por quê |
|---|---|---|---|
| `Cad_Ponto_Servico_Utilidade` | Campos novos: `ID_Tipo_Acesso` (`tpAcesso` 0 a 8 da NF3e; na NFGas, `tpInstalacao` 1 a 3), `ID_Subclasse_Consumo` (`tpSubClasse`), `ID_Modalidade_Tarifaria` (`tpModTar` 01 a 10), `Nome_Unidade_Consumidora` (`xNomeUC`), `Detalhe_Classe_Consumo` (`xClasse`, classe "outros") e `Numero_Contrato_Fornecimento` (`nContrato`) | **+6** | Dado **da instalação**, que se repete a cada nota; o ponto já guarda tipo de ligação, contrato, GPS e roteiro. Classe, fase e tensão vão para o existente `Mov_Nota_Fiscal_Utilidade` |
| `Mov_Nota_Fiscal_Entrada_Item` | Campos novos `Chave_Dfe_Pagamento_Antecipado` (`gPagAntecipado/chDFePagAnt`) e `Numero_Item_Pagamento_Antecipado` (`nItemPagAnt`) | **+2** | Vale para NFGas, NF3e, NFAg e NFCom (todas têm o `gPagAntecipado`). **Conferir se já existe** (Q165-E1) |
| `Mov_Nfag_Entrada` | Campo novo `Tipo_Pagamento_Antecipado` (`tpPagAnt`) | **+1** | Falta no desenho da NFAg |
| `Mov_Nfag_Entrada_Item` | Campos novos `Valor_Total_Documento_Agregado` (`gAgregadora/vTotDFe`), `Chave_Nota_Anterior` (`@chNFAgAnt`) e `Numero_Item_Anterior` (`@nItemAnt`) | **+3** | Faturamento agregador (`tpFat` 5), igual ao da NFGas |
| `Mov_Nota_Fiscal_Entrada_Referenciada` | Campos novos para a nota **em papel** referenciada: `Modelo_Papel`, `Cnpj_Emitente_Papel`, `Serie_Papel`, `Numero_Papel` e `Competencia_Apuracao_Papel` | **+5** | NFGas e NF3e referenciam nota em papel (`gSub/gNF`), com competências e hash do convênio 115. O campo `Hash_Convenio_115` e a competência de emissão já existem. **Conferir o DDL** (Q165-E1): se já houver esses campos, o total cai |
| `Mov_Nota_Fiscal_Entrada_Referenciada.Tipo_Referencia` | Valores novos `faturamento_agregado` e `separada_judicialmente` | 0 | A NFGas e a NFAg têm nota agregada; a NF3e tem a nota separada judicialmente |
| `Mov_Nota_Fiscal_Entrada_Referenciada.ID_Motivo_Substituicao` | Domínios por modelo: NFGas 01 a 06, NF3e 01 a 05, NFAg 01 a 09 | 0 | O motivo **muda por modelo** (domínio por modelo, como no CT-e e no BP-e) |
| `Mov_Nfag_Entrada.ID_Tipo_Faturamento` (`tipo_faturamento_nfag`) | Valores 4 (agregado) e 5 (agregador) | 0 | O schema da NT 2026.004 os traz; o MOC 1.00l ainda não (Q165-E3) |
| `Cad_Classe_Sistema` | Valores 66 e 76 em `modelo_documento_fiscal` (se ainda não); domínios novos listados nas seções 5 e 6, com os de tarifa e SCEE | 0 | Vocabulário pequeno e fechado pelo schema |
| `Cad_Dfe_Evento_Tipo` | Linhas dos modelos 66 e 76 (110111, 110300, 110301, 412140, 412141) e conferir os do 75 e do 62 | 0 | Tipo chaveado por modelo e código |
| `Cad_Dfe_Leiaute` | Linhas `NFGas`, `NF3e`, `NFAg` e `NFCom` por versão e NT, com as datas como vigência | 0 | As datas esperam o texto das NT (Q165-E5) |
| `Cad_Cclasstrib_Modelo` | Conferir as marcas `indNF3e`, `indNFAg` e `indNFGas` | 0 | Já existem |

## 8. Eventos

| Código | Evento | Quem registra | Proposta |
|---|---|---|---|
| 110111 | Cancelamento | Emitente | `Mov_Dfe_Evento`; vedar com aviso se houver substituição ou vínculo de pagamento ativo |
| 110300 e 110301 | Vínculo de pagamento e cancelamento | Emitente | `Mov_Dfe_Vinculo_Pagamento` e `Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado` (já aprovados) |
| 412140 | Tributação do Simples Nacional | **Fisco** | `Mov_Dfe_Evento_Simples_Item` (documento 163; desenho provisório) |
| 412141 | Cancelamento da tributação do Simples | Fisco | `Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado` aponta para o 412140 |

As NFGas, NF3e e NFAg só tinham, nos schemas, os eventos acima; **os MOCs listam outros eventos** (por exemplo, no faturamento agregador) que ainda precisam de leitura: ficam como pendência (Q165-E2).

## 9. CT-e: NT 2026.005 (Simples Nacional)

A NT 2026.005 do CT-e repete a do NF-e (documento 163) e a do BP-e (documento 164): **não cria campo**.

| Ponto da NT | Tratamento |
|---|---|
| `tpRegimeIBSCBS` | **Derivado** do regime da filial na emissão; sem campo |
| `gTribSN` (no lugar do `gIBSCBS` do emitente Simples) | `Mov_Apuracao_Tributo_Item_Complemento` com o tipo `ibs_cbs_simples_nacional` |
| Evento 412140 (tributação do Simples, pelo Fisco) | `Mov_Dfe_Evento_Simples_Item`: **1 item** para CT-e e CT-e OS; **1 por viagem** no CT-e Simplificado |
| Evento 412141 (cancelamento) | Evento genérico; no NF-e continua 110001 (cada modelo no seu código) |
| Sem `cAtivSN` no CT-e | Nenhum campo de atividade do Simples no CT-e |
| Datas | **26/10/2026** (homologação) e **16/11/2026** (produção) da NT; regras de validação a partir de **16/11/2026** (homologação) e **14/12/2026** (produção) |
| Regra 909 | CT-e complementar com mais de uma chave do mesmo ano e mês: **aviso**, não bloqueio |
| `tpEnteGov` | Regras a partir de 2027 e 2028, em `Cad_Dfe_Parametro_Regra` |
| MEI (CRT 4) | Não tem `IBSCBS` |

**Parâmetros previstos:** `CTE-SN-DATAS`, `CTE-SN-REGRA-909-AVISO` e `CTE-SN-TPENTEGOV-VIGENCIA`, com vigência e **sem valor** até a confirmação das datas (a NT está no PDF, mas os schemas desta NT não vieram).

## 10. Conferência da NFAg e da NFCom

### 10.1 NFAg (75): schema das NT 2026.001, .002 e .004 contra o dicionário

| Ponto do schema | Já coberto? | Ação |
|---|---|---|
| `tpFat` 4 e 5 (agregado e agregador), `gAgregadora` | Não | Valores novos no domínio; +3 campos no item (seção 7) |
| `tpPagAnt` e `gPagAntecipado` | Não | +1 campo na extensão e +2 comuns no item |
| `pgtoVinc` (NT 2026.001, 110300 e 110301) | **Sim**, pelo vínculo genérico | Nenhuma |
| `ISUFEmit` (Suframa) e ALC/ZFM | Sim, por ser do emitente e do item comum | Conferir as marcas |
| `vItemLiq` e `vProdLiq` | **Sim** (o item comum tem valor unitário e total líquidos) | Nenhuma |
| Motivo de substituição 01 a 09 | Parcial | Domínio por modelo |
| Tributação IBS e CBS (NT 2026.002 e .004) | Sim | Nenhuma |

**Divergência:** o MOC da NFAg (1.00l) **não cita** `tpFat` 4 e 5, mas o schema os tem. Valeu o schema (Q165-E3).

### 10.2 NFCom (62): schema das NT 2026.002, .004 e .005 contra o dicionário

Só a NT 2026.005 SN é novidade, e ela **não cria campo** (mesmo tratamento da seção 9 e do documento 163). O `gPagAntecipado` falta no item (`Mov_Nfcom_Entrada_Item`) e é coberto pelos 2 campos comuns. As referências `@chNFComAnt` e `indNFComAntPapelFatCentral` (fatura centralizada em papel) **já têm** `Tipo_Referencia` = `faturamento_centralizado` e `Indicador_Nota_Anterior_Papel`.

## 11. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Revisão 28 (real) | 995 | 10.844 |
| Revisão 29 prevista (documentos 161 e 163, e Q138-8 a Q138-10), sem a Q161-1 e a Q161-2 | 1.005 | 11.003 |
| **NFGas (entrada):** `Mov_Nfgas_Entrada` (8), `_Item` (14), `_Item_Tarifa` (8), `_Medidor` (12), `_Item_Medicao` (7) e `_Volume_Contratado` (5) | +6 | +54 |
| **NF3e (entrada):** `Mov_Nf3e_Entrada` (9), `_Item` (13), `_Item_Tarifa` (13), `_Item_Bandeira` (8), `_Grandeza_Contratada` (6), `_Medidor` (6), `_Item_Medicao` (15), `_Scee_Geradora` (9) e `_Scee_Saldo` (9) | +9 | +88 |
| **Entidades existentes:** ponto de serviço (+6), item de entrada (+2), NFAg extensão (+1), NFAg item (+3), referência de documento (+5) | 0 | +17 |
| **Total deste documento** | **+15** | **+159** |

| Cenário | Entidades | Campos |
|---|---|---|
| Revisão 29 prevista **sem o BP-e** (documento 164) | 1.005 | 11.003 |
| Mais este documento | **1.020** | **11.162** |
| Revisão 29 com o BP-e completo (documento 164, cenário máximo: 1.012 e 11.089) e este documento | **1.027** | **11.248** |

Com a Q161-1 e a Q161-2 aprovadas, somam-se mais 2 campos em todos os cenários. Se a Q165-9 tirar `Chave_Nf3e_Origem_Judicial` e a Q165-E1 mostrar campos já existentes, o total cai.

## 12. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q165-1** | NFGas e NF3e entram **só como entrada** (D-N141), com o desenho de emissão como reserva, e as 15 entidades (142 campos) acima? | **Sim** |
| **Q165-2** | O padrão é **nota de entrada + item + extensão 1:1 por modelo** (D-N67), igual à NFCom e à NFAg? | **Sim** |
| **Q165-3** | O ponto de serviço ganha **+6 campos** (tipo de acesso, subclasse, modalidade tarifária, nome da UC, detalhe da classe e contrato), e classe, fase e tensão ficam na nota de utilidade existente? | **Sim** |
| **Q165-4** | **Tarifa, bandeira e medição** são entidades-filha (e não só XML), porque o contador e a conferência de custo precisam delas? | **Sim** |
| **Q165-5** | O **SCEE** vira duas entidades (geradora e saldo), com os créditos como dado econômico? | **Sim** |
| **Q165-6** | Os grupos da seção 6.8 (`gProcRef`, histórico de consumo, agência, `detItemAnt`) **ficam só no XML**? | **Sim** |
| **Q165-7** | O pagamento antecipado (`gPagAntecipado`) vira **+2 campos comuns** em `Mov_Nota_Fiscal_Entrada_Item`, valendo para os quatro modelos? | **Sim** |
| **Q165-8** | A NFAg ganha os **+4 campos** e os valores 4 e 5 em `tipo_faturamento_nfag`? | **Sim** |
| **Q165-9** | A referência de documento ganha os **+5 campos de nota em papel** e os valores `faturamento_agregado` e `separada_judicialmente`; a chave de origem judicial fica **nos dois lugares** (referência e `Chave_Nf3e_Origem_Judicial`, para consulta direta)? | **Sim** (a contagem já inclui o campo; sem ele, −1 campo) |
| **Q165-10** | Os motivos de substituição ficam em **domínio por modelo**, e a finalidade 3 (ajuste) da NF3e é **aceita na entrada com aviso** (descontinuada)? | **Sim** |
| **Q165-11** | O CT-e da NT 2026.005 SN recebe o **mesmo tratamento** do NF-e e do BP-e (sem campo; `gTribSN` no complemento; evento 412140 no `Mov_Dfe_Evento_Simples_Item`)? | **Sim** |
| **Q165-12** | Os parâmetros (datas das NT, regra 909, vigência do `tpEnteGov`) entram em `Cad_Dfe_Parametro_Regra` **sem valor**, e você envia o **texto das NT** de NFAg, NFGas, NF3e, NFCom e CT-e, os **MOCs da NF3e e da NFCom** e as **tabelas de classificação de item** do gás e da energia? (Soma-se à Q164-12) | **Sim** |

## 13. Para o contador e para a equipe

| Id | Pendência | Tratamento provisório |
|---|---|---|
| **Q165-C1** | **Crédito de IBS e CBS quando o emitente é do Simples Nacional sem regime regular:** o XML traz `gTribSN` no lugar do `gIBSCBS`. Qual crédito o adquirente apura nas contas de luz, gás, água e telecomunicação recebidas de um emitente do Simples? | Registrar o `gTribSN` e **não** calcular o crédito; aviso ao usuário |
| **Q165-C2** | **PIS e Cofins "efetivos" da NF3e** (`vPISEfet`, `vCOFINSEfet`): o crédito é sobre o valor destacado ou sobre o efetivo? | Guardar os dois; o Motor usa o destacado até a resposta |
| **Q165-C3** | **Nota em papel referenciada** (modelo 06 ou outro): como escriturar a substituição de uma nota que o ERP nunca recebeu? | Guardar a referência; sem lançamento |
| **Q165-C4** | **Faturamento agregado e agregador** (NFGas e NFAg): quem toma o crédito, a nota agregada ou a agregadora, e o que a soma `vTotDFe` significa na escrituração? | Registrar as duas; o crédito fica em cada item, com aviso de duplicidade |
| **Q165-C5** | **Créditos do SCEE** (saldo, expirados, a expirar): há tratamento contábil ou fiscal do saldo em kWh? | Registrar sem valorar |
| **Q165-E1** | **Conferir o DDL:** se já existem em `Mov_Nota_Fiscal_Entrada_Item` os campos de nota antecipada, e em `Mov_Nota_Fiscal_Entrada_Referenciada` os campos de nota em papel | Contar como novos até a conferência |
| **Q165-E2** | **Eventos dos MOCs** da NFGas e da NFAg (além do cancelamento, vínculo e Simples): ler e desenhar | Sem desenho |
| **Q165-E3** | **MOC da NFAg 1.00l** não cita `tpFat` 4 e 5 e o **MOC da NFGas** tem uma **inconsistência sobre o `tpFat`** (G47 e G60 se contradizem sobre quando a `gFat` é obrigatória): confirmar com o autorizador | Valeu o schema |
| **Q165-E4** | **Mapear classe, fase e tensão** às tabelas SPED 4.4.5, 4.4.2 e 4.4.3 (já usadas em `Mov_Nota_Fiscal_Utilidade`) | Domínios por modelo até o mapa |
| **Q165-E5** | **Datas das NT** de NFAg, NFGas, NF3e e NFCom: **não achei data nos schemas**; os textos não vieram | Sem valor em `Cad_Dfe_Leiaute` e nos parâmetros |

## 14. Limites

- **Só li schemas e MOCs.** O texto das NT de NFAg, NFGas, NF3e e NFCom não veio; as regras de validação, as datas e os prazos ficam sem valor.
- **Não li o MOC da NF3e nem o da NFCom,** nem as tabelas de classificação de item (gás e energia). A lista de valores de alguns domínios (por exemplo, posto tarifário 4 a 7, classes e subclasses) vem do `enum` do schema e **não tem a descrição completa**.
- **A lista de campos das entidades existentes** vem dos comentários do DDL, que só listam as colunas comentadas: a conferência real é a Q165-E1.
- **O desenho de emissão** de NFGas, NF3e, NFAg e NFCom **não foi feito** (D-N141).
- **Nada foi aplicado.** O dicionário segue na revisão 28; a revisão 29 só muda quando você disser "consolidar".

# Origem: documento 232

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Comparação das Notas Técnicas da NF-e e da NFC-e (e dos manuais e esquemas enviados) com o Dicionário — Documento 232 (revisão 2)

*Você enviou, entre 17/11/2026 e a mensagem "Todas as notas técnicas enviadas", as notas técnicas da NF-e e da NFC-e, a LC 227/2026, os manuais e os pacotes de esquemas XML, e escolheu "Comparar tudo com o dicionário" e "Comparar todas as versões" da NT 2025.002. Li o que dá para ler por inteiro, montei a linha do tempo da NT 2025.002 (v1.00 a v1.53) e a cadeia dos esquemas (PL_010b a PL_010h), conferi cada ponto contra o dicionário na revisão 48 (mais o que o D-N600 já aprovou) e separei o que é carga, o que é campo novo e o que já estava coberto. **Situação em 17/11/2026: aplicado na revisão 49** (documento 233, D-N603), com as Q232-1 a Q232-11 lidas como Sim. O texto abaixo é a proposta como foi escrita; a nota seguinte traz o que mudou na consolidação.*

Mlegate · Alberto Beyeler · Novembro de 2026

**Revisão 2 (17/11/2026), depois da sua mensagem sobre o MOC.** Você disse que o MOC que existe é o 7.0 (novembro de 2020) e que ele foi reformado por notas técnicas. Aceitei: **o Anexo I do MOC 7.0 mais as NT recebidas é a base**, e não peço mais o "Anexo I do MOC atual" nem a NT 2020.006. Reconstruí o texto em vigor da W16-10, da GAP03a-3 e da I08-90 (seção 4.1) e quatro coisas mudaram em relação à primeira versão: (1) a fórmula do total da NF-e (W16-10) leva o ICMS monofásico sujeito a retenção (`vICMSMonoReten`) desde 30/03/2023 e a exceção 3 foi trocada pela exceção 4 desde 01/07/2024, e as linhas do documento 230 estavam sem isso; (2) o IBS, a CBS e o IS **não entram no `vNF`**: entram no total do item (`vItem`) e num campo à parte, `vNFTot`, e as duas linhas `NFE-VNF-FORMULA-IBSCBS` da carga 48, que vieram de resumos de terceiros, saem e entram 9 linhas com o texto oficial; (3) a GAP03a-3 (rejeição 452) vale também para a NF-e (modelo 55) desde 13/10/2025; (4) a I08-90 está no MOC 7.0 e não está na carga. Perguntas novas: **Q232-10 e Q232-11**. A Q232-9 ficou só com os eventos 420110 a 420170 e a Q231-3 está encerrada.

**Revisão 3 (17/11/2026): consolidação.** Ao aplicar o documento na revisão 49 corrigi cinco contagens e um fato: (1) o cBenef são **66 linhas** (e não 69), porque a regra N12-97 é do modelo 55 só e as células "55/65" de GO, PR e RJ viram uma linha; (2) as linhas novas de regra são **103** (e não 107): a exceção 7 (CST 51 interna) estava contada na Q232-1 e nas 17 de CFOP, e o cBenef perdeu 3; a `Cad_Dfe_Parametro_Regra` fica com **137** linhas (e não 141); (3) os códigos de retorno novos são **37** (e não 31), contados por modelo e código (a Carga48 tinha 28 e a Carga49 tem 65); (4) as linhas novas de tipo de evento são **48** (e não 47), porque o 110300 vale também para o modelo 65 (NT 2026.006 v1.01); (5) o evento **112110 está definido** na NT 2025.002 v1.53 (a seção 7 dizia que não); só os eventos 420110 a 420170 seguem sem definição (Q232-9). A Q231-1 foi encerrada pela Q232-10 (d). Detalhes no documento 233.

## 1. Resumo

A comparação achou **três grupos de coisa**: o que fecha pontos que ficaram provisórios nos documentos 230 e 231, o que falta como carga (regras e códigos) e o que falta como estrutura (poucos campos e uma entidade). O resto já estava coberto.

| Destino | O que é | Tamanho |
|---|---|---|
| Fecha ponto provisório | A exceção 7 da N12-70 (agora com o texto completo, que inclui os CFOP 5.906 e 5.907 em operação interna) e a data do IBS/CBS no total do item (a NT 2025.002 v1.53 diz que só soma a partir de 2027) | 1 linha nova e 1 ajustada (Q232-1); a data do IBS/CBS foi revista na seção 4.1 |
| Carga de `Cad_Dfe_Parametro_Regra` | Regras de CFOP da NFC-e e da devolução, com as exceções por UF (RS, ES, SP, AM e CE) | 17 linhas novas (Q232-2) |
| Carga de `Cad_Dfe_Parametro_Regra` | Regras de código de benefício fiscal (cBenef) por UF, com as datas da NT 2019.001 v1.70 | 69 linhas (Q232-3) |
| Carga + 1 campo | Manifestação do destinatário: prazo de 90 dias (Ajuste SINIEF 14/26) e até 2 ocorrências de cada evento conclusivo | 3 linhas de prazo, 5 combinações, 8 códigos de retorno e 1 campo em `Cad_Dfe_Evento_Tipo` (Q232-4) |
| Campos novos | Grupo de pagamento da NF-e e da NFC-e: CNPJ transacional, UF, CNPJ do beneficiário e terminal (NT 2023.004 v1.20) | 4 campos em `Mov_Nota_Fiscal_Saida_Pagamento` (Q232-5) |
| Entidade nova | Detalhe de pagamento do evento ECONF (110750), que não tem onde ficar | 1 entidade, 14 campos (Q232-6) |
| Campo novo | `indDeduzDeson`: o ICMS desonerado deduz do valor do item | 1 campo em `Mov_Apuracao_Tributo_Item` (Q232-7) |
| Carga de `Cad_Dfe_Evento_Tipo` | Catálogo de eventos da NF-e e da NFC-e, que só tem 6 linhas | 47 linhas (43 códigos), provisórias (Q232-8) |
| Carga corrigida pelo MOC 7.0 e pelas NT (revisão 2) | Fórmula do total da NF-e com o ICMS monofásico retido e a exceção 4 (W16-10), total do item e total com IBS/CBS/IS (VB01 e W60), GAP03a-3 também para a NF-e e a I08-90 | 17 linhas novas, 2 que saem da carga 48, 5 encerradas por data e 10 linhas de código de retorno (Q232-10 e Q232-11) |
| Material que falta | NT ou esquema que define os eventos 420110 a 420170 | Q232-9 | Enviar a NT (ou o esquema) que define os eventos **420110 a 420170**? | **Sim**, quando puder |
| Q232-10 | Corrigir o total da NF-e e o total do item (seção 4.1): (a) fórmula W16-10 com o `vICMSMonoReten` desde 30/03/2023 (3 linhas encerradas e 3 novas); (b) exceção 3 encerrada em 30/06/2024 e exceção 4 desde 01/07/2024 (2 + 2 linhas, depende da Q232-7); (c) tirar as 2 linhas `NFE-VNF-FORMULA-IBSCBS` e carregar as 9 linhas de `vItem` e `vNFTot` desde 01/01/2027; (d) **não** estender `Compoe_Total_Documento` ao IBS e à CBS (Q231-1): o campo continua sendo só do `vNF`, e o IBS, a CBS e o IS entram no `vItem` e no `vNFTot` pela regra, não por marca na linha; (e) 8 códigos de retorno novos (1105, 1137, 1004 e 1094, nos modelos 55 e 65)? | **Sim**, provisório. Sem (a) o Motor rejeitaria uma NF-e de combustível com ICMS monofásico retido; sem (c) e (d) o `vNF` de 2027 sairia errado |
| Q232-11 | Acrescentar a linha da GAP03a-3 do modelo 55 desde 13/10/2025 (com o código 452 para o 55) e as 2 linhas da I08-90 (com o código 523)? | **Sim**, provisório. Com 1 nota no lote a NF-e também sai em modo síncrono, e a I08-90 é a pré-validação do CFOP interestadual |

A mudança estrutural total é **1 entidade e 20 campos** (14 da entidade nova e 6 em entidades que já existem). O resto é carga, sem mudar o desenho. O `vItem` e o `vNFTot` não viram campo: são derivados das linhas de tributo, como o total líquido (`vProdLiqTot`).

## 2. O que você enviou

| Grupo | O que chegou | Observação |
|---|---|---|
| Notas técnicas da NF-e e da NFC-e | 45 PDFs, 34 notas distintas (as de 2014 a 2026) | Três PDFs vieram repetidos (v1.52 e v1.34 da NT 2025.002 e o DANFE Tipo 2 da NT 2026.003); a NT 2023.002 e a NT 2025.001 vieram em duas versões cada |
| NT 2025.002 | v1.00, v1.10, v1.34, v1.51, v1.52 e v1.53 | A v1.53 (outubro de 2026) é a mais recente e traz o texto oficial das regras de devolução (VC02) e da soma do item (VB01) |
| Lei | LC 227/2026 | Já estudada no documento 138; não revi |
| Manuais | Manual de Contingência, Manual do Emissor, Manual de Usuários da SVRS, Manual do SVAN, Boas Práticas da NFC-e, Contingência Off-line v2.0, DANFE NFC-e e QR Code, Anexos I a IV e o MOC 7.0 (Anexo I e Visão Geral) | **O MOC 7.0 (novembro de 2020) é o MOC em vigor, reformado por NT** (sua mensagem de 17/11/2026). É a base das regras de validação, com as NT por cima (seção 4.1) |
| Esquemas XML | Cerca de 40 pacotes: PL_009q e PL_010b a PL_010h (NF-e e NFC-e), eventos (cancelamento, CC-e, EPEC, manifestação, ECONF, insucesso, entrega, ator interessado, averbação, prorrogação, Suframa, RTC), consulta de situação, GTIN, distribuição de DF-e e CNPJ alfanumérico | Comparei todas as versões entre si por programa |
| Tabelas | 18 planilhas | **São cópias das que você enviou em 16/11/2026**; não mudou nada |
| Portal da SVRS | 2 páginas em PDF | Só índice de serviços |

**Como li.** Li por inteiro e conferi regra por regra: NT 2023.003 v1.40, NT 2026.009, NT 2019.001 v1.70, NT 2020.001 v1.60, NT 2024.002 (ECONF), NT 2023.004 v1.20, NT 2026.005 e o histórico, os grupos e as regras de devolução e de soma do item da NT 2025.002 v1.53. As demais li pelo controle de versões, pelo resumo e por conferência de palavras-chave contra o dicionário: não é leitura regra por regra, e a seção 11 diz o que isso deixa em aberto.

## 3. NT 2025.002 (IBS, CBS e IS): linha do tempo e esquemas

### 3.1. Versões da NT

| Versão | Publicação | O que mudou | Produção |
|---|---|---|---|
| 1.00 e 1.01 | 03/2025 e 04/2025 | Campos de controle e eventos para a apuração | 01/10/2025 (1.01) |
| 1.10 | 06/2025 | Esquema com os campos do IBS, CBS e IS (opcionais); regras; eventos da apuração | 06/10/2025 |
| 1.20 | 07/2025 | Detalhamento do cronograma e novas regras | 06/10/2025 |
| 1.30 a 1.34 | 10/2025 a 12/2025 | Esquema completo, regras, correções; gRed só com alíquota maior que zero (1.33); UB12-10 (início da obrigatoriedade) adiada | 10/11/2025 (1.30), regras de 02/02/2026 |
| 1.35 e 1.36 | 03/2026 e 04/2026 | Ajustes SINIEF 49/25 e 8/26; nota de crédito 06 (retorno por recusa parcial); I08-140, I08-141 e I08-144 | 03/08/2026 |
| 1.40 | 05/2026 | **cIndOp (B25d), refDFeAnt (BB05), ISUFEmit (C22), gALCZFMCBS (UB66a), gDevTrib (cashback), tpEnteGov 5 e 6, tpOperGov 3 e 4**; evento 211110 com novo leiaute; **evento 211120 eliminado**; grupo DFeReferenciado na devolução (VC02-14) | 03/08/2026; VC02-14 em 03/11/2026 |
| 1.50 | 06/2026 | **Reformulação da monofasia dos combustíveis** (sai o diferimento monofásico, entram gMonoPadrao, gMonoReten, gMonoRet e gpBioDiferenca) | 03/11/2026; regras em 16/11/2026 |
| 1.51 | 07/2026 | Alteração de regras (UB13, UB18, UB22, UB26, UB37, UB40, UB45, UB56, UB59, UB64, I08-140, I08-144, VC02-14, VC02-30 e outras) | 05/10/2026 |
| 1.52 | 09/2026 | Correção da VC02-50; VC02-14 passa de 05/10/2026 para 03/11/2026 | 03/11/2026 |
| 1.53 | 10/2026 | Na devolução a chave pode vir no cabeçalho ou no item, com `nItem` opcional; **no cabeçalho a devolução passa a ter uma única ocorrência** (B25-40); alteradas UB12-10, VC02-14, VC02-20, VC02-30, VC02-40, VC02-50, VC03-20 e 3BA02 | 16/11/2026 |

### 3.2. Cadeia dos esquemas (diferenças entre pacotes consecutivos)

| Pacote | NT | O que traz (campos e tipos) |
|---|---|---|
| PL_010b v1.00, v1.20 e v1.30 | 2025.002 | Base do IBS, CBS e IS |
| PL_010d v1.03 | 2026.001 | `infPAA` (CNPJPAA e assinatura do PAA), `procEmi` = 4, `pDif`, `vICMSOp` e `vICMSDif` passam a obrigatórios no diferimento |
| PL_010e v1.02 | 2025.002 v1.40 | `cIndOp`, `ISUFEmit`, `gALCZFMCBS`, `refDFeAnt` (até 99), `refDFe` no grupo de pagamento de antecipação, `TChDFeRTC` e CNPJ alfanumérico (`TCnpjRTC`), `tpEnteGov` 5 e 6, `tpOperGov` 3 e 4, nota de crédito 06, `TRBSN` |
| PL_010f v1.04 | 2025.002 v1.50 | Monofasia reformulada (31 elementos novos, 14 retirados), `vNFTot` deixa de ser opcional no tipo |
| PL_010g v1.03 | NT 2026.006 e 2026.008 | `gPgtoVinc` (vinculação do pagamento), `CNPJBasePSP`, `ICMSPrevistoPagtoAntecip` e `vICMSPrevisto`, `vProdLiq`, `vProdLiqTot` e `vUnComLiq`; evento 110300; eventos 412140 e **420110 a 420170** na lista de eventos canceláveis |
| PL_010h v1.03 | NT 2026.005 | `tpRegimeIBSCBS`, `cAtivSN` e o grupo `gTribSN` (IBS e CBS do Simples Nacional) |

Todos os campos e grupos desta cadeia já estão no dicionário, **exceto os que a seção 6 lista** (pagamento e `indDeduzDeson`) e a lista de eventos canceláveis (seção 7).

## 4. O que fecha as linhas provisórias dos documentos 230 e 231

| Ponto | O que o texto oficial diz | Efeito |
|---|---|---|
| N12-70, exceção 7 (documento 230, seção 8) | NT 2023.003 v1.40: "A regra não se aplica, para o CST 51 (diferimento), nas operações com CFOP 5.123, 5.922, 6.123 e 6.922, **nem nas operações internas (idDest = 1) de retorno de mercadoria depositada em depósito fechado ou armazém geral (CFOP 5.906 ou 5.907)**" | A linha `NFE-CST-NAO-CONTRIBUINTE-EXC-CST51-CFOP` estava certa nos quatro CFOP; falta a segunda parte (Q232-1) |
| Quando o IBS, a CBS e o IS entram no total (Q231-1) (revista na seção 4.1) | NT 2025.002 v1.53, VB01-10 e VB01-20, exceção 1: "Em 2025 e 2026 não somar vIBS, vCBS, vIS, vTotIBSMonoItem e vTotCBSMonoItem" (implementação futura) | O texto do item (VB01) e do total (W60) existe e **não altera o `vNF`**: as duas linhas `NFE-VNF-FORMULA-IBSCBS` estavam erradas e saem (seção 4.1, Q232-10) |
| VC02-14 e a devolução (Q231-2 c) | NT 2025.002 v1.53 traz o texto: devolução exige a chave no cabeçalho (`refNFe`) ou no item (`DFeReferenciado`), nunca nos dois; a v1.53 limitou a uma ocorrência no cabeçalho; CFOP 5.921 e 6.921 ficam fora; produção em 03/11/2026 | O que a Systax dizia está confirmado; o desenho (Q231-2 c) pode partir deste texto |
| Q231-3 (enviar a NT mais recente e o Anexo I atual) | A NT 2025.002 v1.53 chegou; sobre o Anexo I, você disse que o MOC 7.0 é o que existe e foi reformado por NT | Q231-3 **encerrada**: o MOC 7.0 com as NT recebidas é a base (seção 4.1) |

### 4.1. O texto em vigor da W16-10, da GAP03a-3 e da I08-90 (revisão 2)

Base: Anexo I do MOC 7.0 (novembro de 2020), com as NT recebidas por cima. Onde duas NT mexem na mesma regra, vale a mais nova.

| Regra | Texto em vigor | Fontes | Efeito na carga |
|---|---|---|---|
| W16-10 (55 e 65, facultativa, rejeição 610) | `vNF` difere de: vProd − vDesc − vICMSDeson + vST + vFCPST + **vICMSMonoReten** + vFrete + vSeg + vOutro + vII + vIPI + vIPIDevol + vServ + vPIS do PIS-ST (se indSomaPISST = 1) + vCOFINS da COFINS-ST (se indSomaCOFINSST = 1). **Exceção 1** (tpOp = 2, faturamento direto de veículo novo): a mesma soma sem vST, vFCPST e vIPIDevol e **com** vICMSMonoReten. **Exceção 2:** importação (CFOP iniciado por 3). **Exceção 4:** não rejeita quando o vICMSDeson do item não foi subtraído do total e o item tem `indDeduzDeson` = 0 ou vazio | MOC 7.0 (14 componentes); NT 2020.005 v1.20 (PIS-ST e COFINS-ST); NT 2023.001 v1.60 (vICMSMonoReten; produção em 30/03/2023); NT 2023.004 v1.20 (exceção 3 trocada pela 4; correção das exceções 1 e 4 na v1.11; regra em produção em 01/07/2024) | As 3 linhas de fórmula do documento 230 ficam **encerradas em 29/03/2023** e entram 3 iguais, com o vICMSMonoReten, **desde 30/03/2023**. As 2 linhas `NFE-VNF-TOLERA-SEM-DESONERACAO` (exceção 3) ficam encerradas em 30/06/2024 e entram 2 linhas da exceção 4, desde 01/07/2024 (Q232-10) |
| VB01-05, VB01-10, VB01-20, W60-05 e W60-10 (NT 2025.002 v1.53; "implementação futura", sem data) | O `vNF` **não muda**: a W16-10 não aparece na v1.53. O IBS, a CBS e o IS entram em `vItem` (VB01-10, 55 e 65, rejeição 1105: a soma do item é vProd − vDesc − vICMSDeson se indDeduzDeson = 1 + vICMSST + vICMSMonoReten + vFCPST + vFrete + vSeg + vOutro + vII + vIPI + vIPIDevol + vServ + vPIS do PIS-ST + vCOFINS da COFINS-ST + vIBS + vCBS + vIS + vTotIBSMonoItem + vTotCBSMonoItem) e no campo novo `vNFTot` (W60-10, rejeição 1094: soma dos `vItem`). VB01-20 (só 55): a soma do item no faturamento direto de veículo, sem vICMSST, vICMSMonoReten, vFCPST e vIPIDevol e sem os dois totais monofásicos. VB01-05 (1137) e W60-05 (1004): `vItem` e `vNFTot` obrigatórios quando existe o grupo de IBS/CBS ou o de totais. **Exceção 1 do VB01-10 e do VB01-20:** em 2025 e 2026 não somar vIBS, vCBS, vIS, vTotIBSMonoItem e vTotCBSMonoItem | NT 2025.002 v1.53 (seção de regras, grupos VB e W) | Saem as 2 linhas `NFE-VNF-FORMULA-IBSCBS` (diziam "vNF = fórmula + vIBS + vCBS", leitura de resumos de terceiros) e entram **9 linhas**: `NFE-VITEM-OBRIGATORIO` (55, 65), `NFE-VITEM-FORMULA` (55, 65), `NFE-VITEM-FORMULA-FAT-DIRETO-VEICULO` (55), `NFE-VNFTOT-OBRIGATORIO` (55, 65) e `NFE-VNFTOT-FORMULA` (55, 65). Início **01/01/2027** (a NT só diz "implementação futura" e que 2025 e 2026 ficam de fora; a data é leitura minha, agora apoiada no texto) |
| GAP03a-3 (rejeição 452, obrigatória) | "Solicitação de resposta assíncrona (indSinc = 0) para lote com somente 1 (uma) NF-e", rejeição "Solicitada resposta assíncrona para Lote com somente 1 (uma) NF-e"; produção em 13/10/2025. A regra **não limita o modelo**: vale para a NF-e e para a NFC-e | NT 2025.001 v1.02 (adiou de 08/09 para 13/10/2025) e v1.03; a regra não está no MOC 7.0. O documento 230 a leu só como regra da NFC-e (NT 2020.005) | A linha do modelo 65 fica (até 04/04/2027, pelo fim da autorização assíncrona da NFC-e). Entra **1 linha do modelo 55 desde 13/10/2025**, sem data final, e o 452 passa a existir também para o 55 (Q232-11) |
| I08-90 (55, facultativa, rejeição 523) | CFOP de operação interestadual (iniciado por 2 ou 6) com a UF do emitente igual à do destinatário e CNPJ ou CPF do emitente diferente do destinatário. **Exceção:** se a UFCons (LA06) foi informada com UF diferente da do emitente, o CFOP iniciado por 2 ou 6 vale | MOC 7.0, item 4.1.3 (NT 2010/004 e NT 2010/010); nenhuma NT recebida a altera | Entram **2 linhas** (regra e exceção) e o código 523 para o 55. Início 01/11/2020, a data do MOC 7.0: a regra é anterior e não achei a data de produção (Q232-11) |
| N12-70, exceção 7 | O MOC 7.0 traz a frase quebrada ("(idDest=1).de retorno de Mercadoria depositada em depósito fechado ou armazém geral (CFOP 5.906 ou 5.907)"); a NT 2023.003 v1.40 a conserta | MOC 7.0 e NT 2023.003 v1.40 | Já tratada na Q232-1 |

**Duas observações.** A tabela da W16-10 na NT 2023.004 v1.20 ainda imprime o texto da exceção 3 ao lado da 4; a própria NT descreve a mudança como "substituir a Exceção 3 pela Exceção 4", e li assim (o PDF só traz texto, sem mostrar o que está riscado). E a NT 2020.005 v1.20, que o documento 230 leu, não está mais comigo nesta sessão: a conferência da GAP03a-3 de 2021 vem do documento 230.

## 5. Regras que não estão na carga

### 5.1. CFOP da NFC-e e da devolução (Q232-2)

A carga da revisão 48 tem as regras N12-70 e N12-80, mas não as de CFOP. Texto lido nas NT 2023.003 v1.40, 2024.001 v1.10 e 2026.009:

| Linha proposta (`Codigo_Regra`) | Modelo, UF | Valor | Rejeição | Fonte |
|---|---|---|---|---|
| `NFCE-CFOP-PERMITIDOS` | 65, nacional | 5101; 5102; 5103; 5104; 5115; 5405; 5656; 5667; 5910; 5933 | 725 | I08-150; o 5910 entrou na NT 2024.001 v1.10 |
| `NFCE-CFOP-CST-PERMITIDOS` | 65, nacional | 5101; 5102; 5103; 5104; 5115 (CST 00, 20, 40, 41 e 90) | 382 | N12-40 |
| `NFCE-CFOP-CSOSN-PERMITIDOS` | 65, nacional | 5101; 5102; 5103; 5104; 5115 (CSOSN 102, 103, 300, 400 e 900) | 386 | N12a-40 |
| `NFCE-CFOP-EXC-UF` (duas linhas por UF: CFOP e CST) | 65, RS e ES | CFOP 5949 com CST 90 ou CSOSN 900 (RS: integração de meios de pagamento; ES: gorjeta) | 725, 382, 386 | NT 2023.003; ES desde 03/08/2026 |
| idem | 65, SP e AM | CFOP 5949 com CST 40 ou CSOSN 900 (gorjeta); SP desde 21/10/2024, AM desde 05/10/2026 | 725, 382, 386 | NT 2023.003 v1.20 e v1.40 |
| idem | 65, CE | CFOP 5403 e 5405 com CST 90 (Recurso Extraordinário 574.706/PR do STF) | 382, 386 | NT 2023.003 |
| `NFE-CST-NAO-CONTRIBUINTE-EXC-CST90-CE` | 55, CE | CFOP 5403 e 5405 com CST 90 | 508 | N12-70, observação |
| `NFE-DEVOLUCAO-CFOP-EXC-949` | 55, nacional | 1949; 2949, em devolução de venda (finNFe 4) | 327 | I08-140, exceção 1; NT 2026.009, desde 17/09/2026 |
| `NFE-DEVOLUCAO-CFOP-EXC-GAS-NATURAL` | 55, nacional | 5949; 6949, devolução simbólica de gás natural (NCM 27112100, Ajuste SINIEF 22/21) | 327 | I08-140, exceção 2 |
| `NFE-CST-NAO-CONTRIBUINTE-EXC-CST51-INTERNA` | 55, nacional | 5906; 5907, só em operação interna (idDest 1) | 508 | N12-70, exceção 7 (Q232-1) |

**Conta:** 3 + 10 (cinco UF, duas linhas cada) + 1 + 2 + 1 = **17 linhas novas**, todas provisórias, com `Aplicacao` = facultativa_por_uf nas de UF. Quatro códigos novos em `Cad_Dfe_Codigo_Retorno` (725, 382, 386 e 327).

**Duas leituras minhas.** (a) A NT 2023.003 não diz em que versão RS e CE entraram (as versões 1.00 e 1.10 são de julho e setembro de 2023); usei 03/07/2023 para as duas. (b) O resumo da v1.20 dá a produção de SP em 07/10/2024 e o quadro de cronograma em 21/10/2024; usei a data do quadro.

### 5.2. Código de benefício fiscal por UF (Q232-3)

A NT 2019.001 v1.70 define as regras N12-85, N12-86, N12-90, N12-94, N12-97, N12-98, N14a-10, N14a-20 e I05h-10, **facultativas por UF**, e dá numa matriz as UF que as aplicam, as datas e as exceções. O dicionário tem o dado (`Cad_Beneficio_Fiscal_Icms` por UF, com os CST) mas nenhuma linha de regra. O que a matriz diz:

| UF | Regras aplicadas | Linhas (regra × modelo) | Datas (produção) |
|---|---|---|---|
| DF | N12-85, N12-86, N12-94 e N12-98 | 8 | 01/02/2021 (N12-98); as demais em 04/09/2023 (NF-e) e 02/09/2024 (NFC-e) |
| ES | nenhuma | 0 | a matriz diz "não será aplicada" |
| GO | N12-85, 86, 90, 94, 97 e 98 | 12 | 01/07/2023 |
| PR | N12-85, 86, 94, 97 e 98 | 10 | 02/09/2019 (85, 86 e 97), 01/10/2019 (94), 10/08/2020 (98) |
| RJ | N12-85, 86, 90, 94, 97 e 98 | 12 | 01/10/2019 (as cinco primeiras), 10/08/2020 (98) |
| RS | N12-85, 86 e 98 | 6 | 01/10/2019 (85 e 86), 10/08/2020 (98) |
| SC | N12-85, 86, 94, 98, N14a-10 e 20, I05h-10 | 12 | 01/09/2025 (85), 03/11/2025 (86, 94, 98 e I05h), 06/04/2026 (N14a) |
| SP | N12-85, 86, 94, 97 (só NF-e) e 98 | 9 | 06/04/2026 |
| Demais UF | nenhuma | 0 | |

**Total: 69 linhas**, com a rejeição de referência (928, 929, 930, 931, 934, 946, 664, 665 e 666: nove códigos novos) e as exceções facultativas (E2, E3 e E4: devolução, nota de ajuste e entrada) em `Valor_Texto`.

**Quatro limites.** (a) O PDF mostra datas riscadas e novas na mesma célula; usei a última de cada célula (leitura minha). (b) O alinhamento das exceções E2 a E4 às colunas é leitura minha, porque o texto da tabela quebra de linha. (c) O código 931 vale para duas regras com mensagens diferentes (N12-88 e N12-94); a identidade do código tem uma descrição só, e usei a da N12-94. (d) A literal "SEM CBENEF", que algumas UF exigem para CST sem benefício, depende da tabela de cada UF (os portais das Fazendas) e não entra.

### 5.3. Manifestação do destinatário (Q232-4)

NT 2020.001 v1.50 e v1.60 (Ajuste SINIEF 43/23 e 14/26):

- **Prazo de 90 dias** da autorização para a manifestação conclusiva (antes eram 180), produção em 01/06/2026; a ciência da emissão tem 10 dias. Hoje o dicionário não tem linha de prazo para o modelo 55 (`Cad_Dfe_Evento_Tipo.Aplica_Prazo_Municipal` só atende a NFS-e).
- **Até 2 ocorrências de cada evento conclusivo** (confirmação, desconhecimento e operação não realizada), vale a última (nSeqEvento de 1 a 2; rejeição 594). Os campos `Sequencia_Evento` e `Numero_Ocorrencia` de `Mov_Dfe_Evento` já aceitam, mas `Cad_Dfe_Evento_Tipo` só diz "evento único" (sim ou não) e o documento 34 descreve a manifestação como "uma por autor". **Falta o limite de ocorrências.**
- A ciência não cabe depois de uma manifestação conclusiva (655); ciência e desconhecimento não cabem em nota cancelada ou denegada (650 e 651); fora do prazo é a rejeição 596; justificativa é obrigatória na operação não realizada (595); a UF do destinatário tem de bater com a do serviço (658); o `tpEmis` da chave tem de ser válido (496).

**Proposta:** (1) **3 linhas de parâmetro** (modelo 55): `NFE-MANIFESTACAO-PRAZO-CONCLUSIVA` com 90 dias desde 01/06/2026, a mesma com 180 dias de 02/05/2022 a 31/05/2026 (data de início é leitura minha, a partir do cronograma da v1.10 e v1.20) e `NFE-MANIFESTACAO-PRAZO-CIENCIA` com 10 dias; (2) **1 campo** `Cad_Dfe_Evento_Tipo.Maximo_Ocorrencias` (número, opcional; vazio vale 1; 2 para 210200, 210220 e 210240); (3) **5 combinações** em `Cad_Dfe_Evento_Combinacao`: ciência (210210) rejeitada se já existe qualquer conclusiva (655), três linhas; ciência e desconhecimento rejeitados com o cancelamento 110111 existente (650 e 651); (4) **8 códigos de retorno** (594, 595, 596, 650, 651, 655, 658 e 496).

## 6. Campos que faltam

### 6.1. Grupo de pagamento da nota (Q232-5)

NT 2023.004 v1.20 (produção imediata): o grupo YA ganhou quatro campos. `Mov_Nota_Fiscal_Saida_Pagamento` tem a forma, o valor, a data, a credenciadora, a bandeira, a autorização e a transação do cartão, **mas não estes**:

| Campo da NT | Tag | Regra | Campo proposto (`Mov_Nota_Fiscal_Saida_Pagamento`) |
|---|---|---|---|
| CNPJ transacional do pagamento | YA03c (`CNPJPag`) | Estabelecimento onde o pagamento foi processado, quando a nota sai de estabelecimento distinto; rejeição 961 se zeros ou dígito inválido | `Cnpj_Transacional`, código (14), opcional |
| UF desse CNPJ | YA03d (`UFPag`) | Obrigatória com o CNPJ transacional | `ID_Estado_Transacional`, referência a `Cad_Estado`, opcional |
| CNPJ do beneficiário do pagamento | YA07a (`CNPJReceb`) | Estabelecimento beneficiário, dentro do grupo de cartões, PIX e boletos; rejeição 796 | `Cnpj_Recebedor`, código (14), opcional |
| Identificador do terminal | YA07b (`idTermPag`) | Terminal em que se fez o pagamento (até 40) | `Identificador_Terminal_Pagamento`, código (40), opcional |

Conferi `Mov_Transacao_Cartao` (documento 177): ela guarda a filial que vendeu, mas não o recebedor nem o terminal. A nota de entrada guarda só o que recebe, e não propus nada nela.

### 6.2. Detalhe de pagamento do evento ECONF (Q232-6)

O evento 110750 (NT 2024.002), enviado por quem recebe o dinheiro (adquirente, instituição de pagamento) e que o ERP só **recebe** (`Somente_Recepcao` = sim, D-N16), traz **de 1 a 100 grupos `detPag`**: indicador de prazo, meio de pagamento, descrição, valor, data, CNPJ e UF do pagamento, CNPJ da instituição, bandeira, autorização e CNPJ e UF do beneficiário. `Mov_Dfe_Evento_Item` e os 12 campos de `Mov_Dfe_Evento` não têm onde guardar isso, e é exatamente o dado que concilia o que o cliente pagou com a nota.

**Proposta:** entidade nova `Mov_Dfe_Evento_Pagamento` (módulo 01, sem vigência), 14 campos: `ID_Dfe_Evento_Pagamento`, `ID_Dfe_Evento` (FK), `Indicador_Prazo`, `ID_Forma_Pagamento` (domínio `forma_pagamento_dfe`, o mesmo da nota), `Descricao_Forma_Pagamento`, `Valor_Pagamento`, `Data_Pagamento`, `Cnpj_Transacional`, `ID_Estado_Transacional` (FK), `Cnpj_Instituicao`, `Bandeira`, `Numero_Autorizacao`, `Cnpj_Recebedor` e `ID_Estado_Recebedor` (FK). O cancelamento (110751) só referencia o protocolo do ECONF, e `ID_Evento_Referenciado` já cobre.

### 6.3. `indDeduzDeson` (Q232-7)

Nos grupos do ICMS com desoneração, o campo `indDeduzDeson` diz se o valor do ICMS desonerado (`vICMSDeson`) **deduz** do valor do item (`vProd`). A NT 2025.002 v1.53 usa o indicador na soma do `vItem` (VB01-10 e VB01-20: "(−) vICMSDeson, se indDeduzDeson = 1"). O dicionário tem `Valor_Desonerado` e o motivo, mas não o indicador; sem ele a fórmula do total do item não fecha.

**Proposta:** `Mov_Apuracao_Tributo_Item.Indicador_Deduz_Desoneracao` (booleano, opcional; só nas linhas de ICMS).

## 7. Catálogo de eventos da NF-e e da NFC-e (Q232-8)

`Cad_Dfe_Evento_Tipo` e o domínio `tipo_evento_dfe` foram desenhados no documento 34 (59 tipos), mas **a carga só tem 6 linhas do modelo 55** (as dos eventos financeiros e da averbação, documento 230). Faltam as linhas do catálogo, que a pré-validação do Motor usa (autor permitido, ambiente receptor, efeito, evento único). Com os esquemas e as NT recebidas consigo confirmar **43 códigos** além dos 6 já na carga (47 linhas, porque `Cad_Dfe_Evento_Tipo` tem uma linha por modelo):

| Grupo | Códigos | Modelos | Fonte |
|---|---|---|---|
| Cancelamento, correção e substituição | 110110 (carta de correção), 110111 (cancelamento), 110112 (cancelamento por substituição) | 55; 55 e 65; 65 | Esquemas Evento_CCe, Canc e CancSubst |
| Entrega | 110130, 110131 (comprovante e cancelamento), 110192, 110193 (insucesso e cancelamento) | 55 | NT 2023.005 e esquemas |
| Contingência | 110140 (EPEC) | 55 e 65 | NT 2014.001 v1.41 |
| Ator interessado | 110150 | 55 | NT 2020.007 v1.40 |
| Manifestação | 210200, 210210, 210220, 210240 | 55 | NT 2020.001 v1.60 |
| Prorrogação de ICMS (remessa para industrialização) | 111500 a 111503 (pedido e cancelamento, 1º e 2º prazo) | 55 | Esquema Prorrog_Indust |
| Resposta do Fisco à prorrogação | 411500 a 411503 | 55 | Esquema Prorrog_Indust |
| Suframa | 990900 (vistoria) e 990910 (internalização) | 55 | Esquemas Suframa |
| Conciliação financeira | 110750, 110751 | 55 e 65 | NT 2024.002 |
| Vinculação do pagamento | 110300 | 55 | NT 2026.006 |
| IBS e CBS (RTC) | 112110, 112120, 112130, 112140, 112150, 211110, 211124, 211128, 211130, 211140, 211150, 212110, 212120, 412120, 412130 e o cancelamento genérico 110001 | 55 | NT 2025.002 v1.53 (o 211120 foi eliminado) |
| Simples Nacional (Fisco) | 412140 | 55 | NT 2026.005 |

São 3 + 4 + 1 + 1 + 4 + 4 + 4 + 2 + 2 + 1 + 16 + 1 = **43 códigos** e **47 linhas** (110111, 110140, 110750 e 110751 valem para o 55 e o 65). Para cada uma proponho `Categoria`, `Autor_Permitido`, `Ambiente_Receptor` (SVRS para o ECONF e para os da RTC, que o texto da NT diz; ambiente nacional para a manifestação, que a H07 da NT 2020.001 indica; **o resto fica provisório em `sefaz_uf`, leitura minha**), `Exige_Assinatura` = sim e `Evento_Unico` conforme o texto. Os códigos 112110 e 420110 a 420170 **não aparecem em nenhum documento que tenho**; o domínio `tipo_evento_dfe` tem 81 códigos fora da lista visível e **não consegui conferir se eles estão lá** (incluir se faltarem).

**Achado:** o esquema do cancelamento de evento (`e110001`, PL_010g e PL_010h) aceita **sete códigos que nenhuma NT recebida define: 420110, 420120, 420130, 420140, 420150, 420160 e 420170**. O prefixo 42 é de eventos do Fisco ou de ambiente nacional no padrão da NT 2025.002 (como o 412140), mas isso é palpite; não há texto. Q232-9.

## 8. O que conferi e já está coberto

| Ponto | Onde está no dicionário |
|---|---|
| `tpRegimeIBSCBS` (C21a) e `cAtivSN` (I17d), NT 2026.005 | `Cad_Simples_Opcao.Situacao` (inclui `pendente` e `nao_optante_com_processo`) e `Cad_Participante_Regime_Ibs_Cbs`; derivado, sem campo (documento 163) |
| `ISUFEmit` (C22), NT 2025.002 v1.40 | `Cad_Participante_Inscricao` com `Tipo_Inscricao` = suframa, ligada a `Cad_Habilitacao_Suframa` |
| `refDFeAnt` (BB05) | `Mov_Nota_Fiscal_Saida_Referenciada` (os tipos 2 e 3 exigem a chave do documento anterior) |
| `cIndOp` (B25d), `cAtivSN`, `tpRBSN`, `vProdLiq`, `vICMSPrevisto`, `gPgtoVinc`, PAA, `procEmi` = 4, GTIN grupo V | Revisões 44 a 48 |
| `tpEmis` 9 e `tpImp` 6, autorização com alerta (NT 2026.002) | `Mov_Documento_Fiscal` e `Mov_Dfe_Transmissao_Documento` |
| EPEC v1.41 (NT 2014.001), NFF (NT 2021.002), DANFE simplificado Tipo 2, QR Code v3 (NT 2025.001) | `Mov_Dfe_Contingencia`, `Tipo_Emissao` 3, `Mov_Documento_Fiscal` e `Cad_Dfe_Leiaute` |
| NT 2026.010 (DANFE da reforma, 01/12/2026) | Só leiaute de impressão; os dados já existem |
| Guia de trânsito e receituário (NT 2024.003 v1.10, vários agrotóxicos) | `Mov_Nota_Fiscal_Saida_Agropecuario` |
| Crédito presumido do ICMS do produto (`cCredPresumido`) | `Mov_Apuracao_Tributo_Item_Complemento` |

## 9. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| Q232-1 | Acrescentar a linha `NFE-CST-NAO-CONTRIBUINTE-EXC-CST51-INTERNA` (CFOP 5.906 e 5.907, só em operação interna) e corrigir a descrição da linha existente, que passa a citar só os quatro CFOP? (A data do IBS e CBS no total saiu desta pergunta e foi para a Q232-10.) | **Sim.** Fecha a exceção 7 |
| Q232-2 | Carregar as **17 linhas** de CFOP da seção 5.1 (NFC-e, exceções por UF e devolução) em `Cad_Dfe_Parametro_Regra`, com os quatro códigos de retorno novos? | **Sim**, provisório. Sem elas o Motor rejeitaria uma NFC-e de gorjeta em SP, ES e AM ou a de meio de pagamento no RS |
| Q232-3 | Carregar as **69 linhas** do cBenef por UF da seção 5.2, com os nove códigos de retorno? | **Sim**, provisório. Sem elas o Motor deixa passar um cBenef que a SEFAZ rejeita |
| Q232-4 | Manifestação: 3 linhas de prazo, 1 campo `Cad_Dfe_Evento_Tipo.Maximo_Ocorrencias`, 5 combinações e 8 códigos de retorno (seção 5.3)? | **Sim.** É o prazo que vale desde 01/06/2026 e a segunda ocorrência |
| Q232-5 | Acrescentar os 4 campos do grupo de pagamento (seção 6.1) a `Mov_Nota_Fiscal_Saida_Pagamento`? | **Sim.** Produção imediata desde out/2024 |
| Q232-6 | Criar `Mov_Dfe_Evento_Pagamento` (14 campos) para o detalhe de pagamento do ECONF (seção 6.2)? | **Sim.** Sem ela o ERP descarta o dado da conciliação |
| Q232-7 | Acrescentar `Indicador_Deduz_Desoneracao` a `Mov_Apuracao_Tributo_Item` (seção 6.3)? | **Sim** |
| Q232-8 | Carregar as **47 linhas** (43 códigos) da seção 7 em `Cad_Dfe_Evento_Tipo`, com os códigos que faltarem em `tipo_evento_dfe`? | **Sim**, provisório; o que o texto não diz fica em `sefaz_uf` |
| Q232-9 | Enviar a NT (ou o esquema) que define os eventos **420110 a 420170**, o **Anexo I do MOC atual** (W16-10, GAP03a-3) e a **NT 2020.006** (regra I08-90)? | **Sim**, quando puder |

Para o contador **não entra pergunta nova**: nada nesta comparação depende de interpretação tributária.

## 10. Contagens e como será aplicado

**Contagens se tudo for aprovado** (somar ao que o D-N600 deixou previsto para a revisão 49: 1.241 entidades, 14.411 campos, 3.696 referências, 374 domínios e 1.507 tabelas): **1.242 entidades** (+1), **14.431 campos** (+20: 4 + 14 + 1 + 1), **3.701 referências** (+5: 1 da Q232-5 e 4 da Q232-6), **374 domínios** (sem mudança) e **1.508 tabelas no DDL** (+1). Carga (com a revisão 2): 1 + 17 + 69 + 3 + 14 + 3 = **107 linhas novas de regra** (Q232-1, 2, 3, 4, 10 e 11), 2 linhas que saem da carga 48, 6 linhas existentes ajustadas (5 encerradas por data na W16-10 e a descrição da exceção 7), 5 combinações, **31 linhas novas de código de retorno** (21 + 10: 1105, 1137, 1004 e 1094 em 55 e 65, mais 523 e 452 no 55) e 47 linhas de tipo de evento. A `Cad_Dfe_Parametro_Regra` da carga 49 teria 36 + 107 − 2 = **141 linhas**.

**Como aplicar.** Só depois do seu "consolidar": a revisão 49 aplica o documento 226 (D-N600), a Q229-1 e este documento. A carga 49 junta as linhas da carga 48 com as novas (CSV com a mesma convenção), e o DDL é testado de novo no PostgreSQL 16.

## 11. Limites

- **Leitura por amostragem em parte das NT:** 2014.002, 2015.001, 2016.003, 2018.005, 2020.004, 2020.007, 2021.002, 2021.003, 2022.002, 2022.005, 2023.001, 2023.002, 2023.005, 2024.001, 2025.001, 2026.001 a 2026.004 e 2026.007 a 2026.008 li pelo controle de versões, pelo resumo e por conferência de palavras-chave; **não é leitura regra por regra**. Se uma delas trouxer regra que o desenho não prevê, pode ter passado.
- **Não li as regras de devolução 3BA02 nem a NA01-20** da NT 2025.002 v1.53 (Q231-2 b) nem os manuais; os esquemas dos eventos eu comparei só nos códigos, não nos campos de cada evento.
- **O texto em vigor da W16-10, da GAP03a-3 e da I08-90 é uma reconstrução** (MOC 7.0 mais NT 2020.005, 2023.001, 2023.004, 2025.001 e 2025.002 v1.53). Se existir outra NT que mexa nelas e que você não enviou, não está aqui. A regra W16-10 vem em conjunto com a exceção 3, que li como substituída (seção 4.1).
- **As datas da matriz da NT 2019.001** vêm de um PDF com datas riscadas; usei a última de cada célula.
- **Nada validado por contador** e **nada carregado em banco**.
- O Project continua perto do limite de tamanho; a gravação dos documentos maiores pode ser recusada, e a documentação completa é mantida na pasta `Documentacao-ERP-completa`.

# Origem: documento 234

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho e Consolidação da Revisão 50 — Documento 234

*Você escreveu "Q231-2 - Consolidar este item". A Q231-2 pedia um desenho (documento) do que as notas técnicas novas exigem e o documento 230 não cobriu; como a recomendação era "Sim" e o desenho cabe em poucos campos, **escrevi o desenho e o apliquei na mesma etapa**, como na revisão 45. Entrou só a Q231-2, nas quatro partes: (a) emitente contribuinte exclusivo do IBS/CBS, sem IE; (b) NA01-20 e 3BA02; (c) DFeReferenciado na devolução; (d) fim da denegação por irregularidade do emitente. Nada além.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| **Medida** | **Revisão 49** | **Revisão 50** | **Diferença** |
|---|---|---|---|
| Entidades | 1.242 | **1.242** | 0 (nenhuma entidade nova) |
| Campos | 14.431 | **14.434** | +3 |
| Campos de referência (FK) | 3.701 | **3.701** | 0 |
| Entidades mestres | 266 | 266 | 0 |
| Domínios de `Cad_Classe_Sistema` | 374 | 374 | 0 |
| Tabelas físicas (DDL) | 1.508 | **1.508** | 0 |
| Chaves estrangeiras (DDL) | 3.967 | **3.967** | 0 |
| Índices (DDL) | 4.058 | **4.058** | 0 |
| Comentários (DDL) | 12.169 | **12.175** | +6 (3 campos novos e 3 campos que só tinham "---" e ganharam texto) |
| Comandos do T-SQL | 21.703 | **21.709** | +6 |
| Chaves opcionais que esperam a onda de destino | 86 | 86 | 0 |
| Alertas do gerador de DDL | 8 | 8 | 0 |
| Referências genéricas | 63 | 63 | 0 |
| Revisão dos módulos | Fase 0 95, Compras 32, CRM & Vendas 27, Contabilidade & Fiscal 67 | Fase 0 **96**, Compras **33**, CRM & Vendas **28**, Contabilidade & Fiscal **68** |  |

O desenho é pequeno de propósito: as quatro partes são, quase todas, **regras de validação da SEFAZ** (que vão para a `Cad_Dfe_Parametro_Regra` e para o `Cad_Dfe_Codigo_Retorno` pela carga) e **textos** dos campos que o Motor lê. A estrutura nova são **3 campos**.

## 2. O desenho

### 2.1. (a) Emitente contribuinte exclusivo do IBS/CBS, sem IE (NT 2026.007 v1.11, produção desde 16/11/2026)

**O que a NT pede.** Contribuinte exclusivo do IBS/CBS é o emitente que, ao mesmo tempo, não informa a `emit/IE`, tem CNPJ com situação cadastral Ativa na Receita e não tem inscrição estadual habilitada para o ICMS na UF (conferência no Cadastro Centralizado de Contribuintes, CCC). A NF-e dele é autorizada **só na SVRS**, os eventos de autoria dele vão à SVRS, não pode emitir NFC-e até 2032, o CNPJ é obrigatório (não vale CPF), a IEST é proibida, o grupo ICMS e o ICMSUFDest são proibidos, o grupo IBS/CBS é obrigatório em todo item e só valem os CFOP com a coluna `indExcIBSCBS`. Mais a validação dos CNPJ (emitente, destinatário, locais de retirada e de entrega e autor do evento) na Lista Centralizada de Contribuintes da Receita (LCC-RFB) e a conferência da IE dos locais de retirada e de entrega no CCC.

**O que o dicionário já tinha.** `Cad_CFOP.Indicador_Exclusivo_Ibs_Cbs` (revisão 40); `Cad_Participante_Situacao_Cnpj` (situação do CNPJ, revisão 17); `Cad_Participante_Inscricao` (a IE por UF); `Mov_Consulta_Cadastro_Externo` (fonte `contribuinte_icms`); `Mov_Nota_Fiscal_Saida_Local` (retirada e entrega); `Cad_Autoridade_Fiscal` com a SVRS.

**O que entrou.**

| **Entidade e campo** | **Tipo** | **O que guarda** |
|---|---|---|
| `Cad_Filial_Perfil_Fiscal.Contribuinte_Exclusivo_Ibs_Cbs` | booleano, opcional | O estabelecimento emite NF-e sem IE. Exige `Contribuinte_Icms` falso, CNPJ ativo e nenhuma IE habilitada. Com verdadeiro o Motor não preenche `emit/IE`, autoriza na SVRS, manda os eventos à SVRS, bloqueia NFC-e, exige CNPJ, proíbe IEST, proíbe ICMS e exige IBS/CBS no item e só usa CFOP com o indicador. Se uma consulta mostrar IE habilitada, o Motor impede a marcação e avisa o contador (rejeição 163). Tem vigência (a entidade é versionada) |
| `Cad_Participante_Inscricao.Situacao_Habilitacao_Icms` | enumeração {habilitado, nao_habilitado, desconhecido}, opcional | cSitIE do CCC, só na inscrição estadual. Alimenta a decisão acima e as conferências 5AF15-12 e 5BG15-12 (IE do local de retirada e de entrega não ativa) |
| `Mov_Nota_Fiscal_Saida.Indicador_Emitente_Exclusivo_Ibs_Cbs` | booleano, opcional | Cópia, na emissão, do campo do perfil: a nota guarda o que valeu (como `ID_Destinacao_Autopeca`). Decide rota, eventos e as regras N01-10, UB12-11 e I08-191 |

**Textos alterados:** `Cad_CFOP.Indicador_Exclusivo_Ibs_Cbs` (as duas exceções da I08-191: devolução e nota de crédito tipo 03); `Cad_Dfe_Evento_Tipo.Ambiente_Receptor` (o evento do emitente sem IE vai à SVRS, 1P10-40); `Mov_Consulta_Cadastro_Externo.Fonte` (o CCC e a LCC-RFB são bases das SEFAZ, sem serviço para o emitente: o ERP as **antecipa** pela consulta de contribuinte e pela situação do CNPJ e **não as copia**; a rejeição final é da SEFAZ).

**Decisões de desenho.** (1) **Sem campo para a rota:** o Motor deriva a SVRS do perfil e `Mov_Dfe_Transmissao.ID_Autoridade` já registra a autoridade que recebeu. (2) **Sem tabela de CCC ou de LCC:** são cadastros das SEFAZ; copiar seria guardar um dado que muda e que o emitente não consegue ler. (3) **`Indicador_Emitente_Exclusivo_Ibs_Cbs` na nota** em vez de derivar do perfil na data da emissão: o perfil tem vigência e aceita ajuste retroativo, e a nota precisa ficar fixa. (4) **Regras na carga, não em colunas:** a `Cad_Dfe_Parametro_Regra` recebe 43 linhas (seção 3).

### 2.2. (b) NA01-20 e as cinco regras 3BA02 (NT 2022.005 v1.11, produção em 03/04/2023)

**NA01-20 (rejeição 694).** O grupo ICMSUFDest é obrigatório quando a operação é interestadual (idDest = 2), com consumidor final (indFinal = 1), não contribuinte (indIEDest = 9) e sem ISSQN. Exceções: grupo de partilha informado; emissão anterior a 01/07/2016; devolução de nota com chave anterior a 2016; CFOP de retorno; nota de entrada. A UF de destino é a da **entrada física** (Ajuste SINIEF 18/2022, § 30). **No dicionário:** o ICMSUFDest já é a parcela `difal_destino` de `Mov_Apuracao_Tributo_Item_Parcela_Icms`; entrou o texto da regra nesse campo e uma linha na carga (`NFE-ICMS-UF-DESTINO-OBRIGATORIO`, rejeição 694). `Cad_CFOP.Indicador_Retorno` já cobre a exceção 4.

**3BA02-50, 54, 58, 64 e 68 (rejeições 545, 546, 566, 567 e 581).** O total da devolução (vNF, vICMS, vFCP, vICMSUFDest, vFCPUFDest) não pode superar o das NF-e referenciadas, com tolerância de R$ 1,00; só vale se todas as referenciadas estão na base da SEFAZ; a SEFAZ pode limitar a 5 notas e a 3 meses; no vNF não vale no comércio exterior. Desde a v1.53 (produção em 16/11/2026) só vale com a chave **no cabeçalho**. **No dicionário:** cinco linhas na carga (`NFE-DEVOLUCAO-VALOR-MAXIMO-*`, tolerância de R$ 1,00, `facultativa_por_uf`) e o texto de `Mov_Devolucao_Venda_Item.ID_Nota_Item`: o Motor compara a devolução com a nota original **antes** de transmitir, por item (`Mov_Devolucao_Venda_Item` já guarda quantidade e valor devolvidos).

### 2.3. (c) DFeReferenciado na devolução (NT 2025.002 v1.53)

**O que a NT diz.** Em 03/11/2026 (v1.52) a devolução passou a referenciar a nota **só** no item (`DFeReferenciado`, rejeição 321). Em 16/11/2026 a v1.53 voltou a **permitir o cabeçalho**, mas com **uma só ocorrência** (B25-40, rejeição 255), e "nunca os dois". O `nItem` é opcional. O emitente (CNPJ base ou CPF) é o mesmo em todos os itens (VC02-40, rejeição 1193) e, na devolução de saída, é o destinatário da nota (VC02-50, rejeição 1194). Exceção da VC02-14: CFOP 5.921 e 6.921.

**No dicionário.** As duas formas já existem: `Mov_Nota_Fiscal_Saida_Referenciada` (cabeçalho) e `Mov_Nota_Fiscal_Saida_Item_Referencia` (item, com chave e `nItem` opcional). **Nenhum campo novo:** o modo não é gravado, porque se lê dos filhos (uma linha de cabeçalho ou linhas de item) e a regra "nunca os dois" é conferência. Entraram textos nos três campos de referência e em `Mov_Devolucao_Compra_Item` e `Mov_Devolucao_Venda_Item`, e cinco linhas de carga (VC02-14 em duas versões, VC02-40, VC02-50 e B25-40). **Regra do Motor:** devolução de **uma** nota original pode ir pelo cabeçalho ou pelo item; de **mais de uma**, só por item (o cabeçalho aceita uma ocorrência).

### 2.4. (d) Fim da denegação por irregularidade do emitente (NT 2023.002 v1.02, seção 7)

A regra 1C17-40 (Uso Denegado 301) deixa de existir em 04/09/2023 (produção da NT 2023.002 v1.00; Ajuste SINIEF 10/2023): o emitente em situação irregular recebe a **rejeição 781** (1C17-38, "Emissor não habilitado para emissão da NF-e/NFC-e") e a nota não fica denegada. **No dicionário:** nenhum campo; `Cad_Dfe_Codigo_Retorno.Natureza` ganhou o texto, a carga traz o 781 (modelos 55 e 65) e o ajuste que encerra o 301 em 03/09/2023. A denegação por irregularidade do **destinatário** não muda, e `denegado` continua em `situacao_documento_fiscal`.

## 3. A carga (`Carga50-20261117`)

A Carga50 é **completa para regras e códigos de retorno**: junta as linhas da Carga49 com as novas e **substitui** os dois arquivos da Carga49 (eventos, domínios e os ajustes da Carga49 continuam valendo). CSV com BOM, separador ";", chaves de negócio. Tudo provisório.

| **Arquivo** | **Linhas** | **Observação** |
|---|---|---|
| `Cad_Dfe_Parametro_Regra_NFe` | 193 | 137 da Carga49 + **56 novas** |
| `Cad_Dfe_Codigo_Retorno_NFe` | 122 | 65 da Carga49 + **57 novas**, contadas por modelo e código (46 códigos distintos) |
| Ajustes em linhas já carregadas | 2 | encerra a rejeição 301 (denegado) em 03/09/2023, nos modelos 55 e 65, se a linha existir |

### 3.1. As 56 linhas novas de regra

| **Parte** | **Linhas** | **Rejeições** | **Início** |
|---|---|---|---|
| (a) emitente sem IE: definição, autorização e eventos na SVRS, NFC-e proibida, CNPJ, IEST, CFOP, ICMS, grupo IBS/CBS | 9 | 156 a 159, 161, 162, 166 e 188 | 16/11/2026 (NFC-e: fim em 31/12/2032) |
| (a) exceções da SVRS (B02-10, C12-10, P12-40, B25-90) | 4 | 226, 247, 249 e 1002 | 16/11/2026 |
| (a) conferência da IE no CCC: emitente (1C17-02 e 1C17-04) | 2 | 163 e 164 | 16/11/2026 |
| (a) IE e CNPJ dos locais de retirada e de entrega no CCC (5AF e 5BG) | 10 | 165, 167 a 169, 171, 173, 175 a 177 e 942 | 16/11/2026 |
| (a) CNPJ na LCC-RFB: emitente (3 regras), destinatário (2), retirada (2), entrega (2) e autor do evento (2), por modelo | 18 | 170 e 178 a 187 | 16/11/2026 |
| (b) NA01-20 e as cinco 3BA02 | 6 | 694, 545, 546, 566, 567 e 581 | 03/04/2023 |
| (c) VC02-14 (duas versões), VC02-40, VC02-50 e B25-40 | 5 | 321, 1193, 1194 e 255 | 03/11/2026 e 16/11/2026 |
| (d) 1C17-38 (modelos 55 e 65) | 2 | 781 | 04/09/2023 |

Soma: 9 + 4 + 2 + 10 + 18 + 6 + 5 + 2 = **56**. As 57 linhas novas de código de retorno cobrem 46 códigos: os 31 do emitente sem IE (156 a 188, menos 160, 172 e 174, mais 942), as quatro rejeições antigas citadas pelas exceções (226, 247, 249 e 1002), o 694, as cinco da 3BA02, o 321, o 1193, o 1194, o 255 e o 781. A mensagem de cada código é a da NT.

**Não entraram na carga:** a VC02-20 (1072) e a VC03-20 (1048), que a NT chama de "implementação futura" e não dá data; a VC02-05 (1010) e a VC02-30 (1130), cuja data eu não li; e a C17-10 (229) e a 5E17-70 (246), que a NT 2026.007 **exclui**.

## 4. Leituras minhas e o que perguntei

1. **Devolução, cabeçalho e item (Q234-1).** O histórico da v1.53 diz "é permitido referenciar a Chave de Acesso no cabeçalho ou no item" e a nota da UB12-10 repete; a **observação 1 da VC02-14 ainda diz "fica proibido"** o refNFe. Li a observação como resto de texto antigo. A linha de 03/11 a 15/11 (cabeçalho proibido) existe para as notas desse intervalo.
2. **Denegação (Q234-2).** A tabela da NT traz as regras 1C17-40 e 1C17-38 para os modelos 55 e 65, e o texto da seção fala só da NFC-e. Apliquei aos dois modelos, pela tabela.
3. **Estabelecimento sem IE na Mlegate (Q234-3).** Não sei se algum estabelecimento da Mlegate emite NF-e sem IE. Se nenhum, o campo fica falso e a revisão não muda nada na emissão.
4. **Datas:** início em 16/11/2026 para a NT 2026.007 (produção da v1.11; a homologação foi até 26/10/2026), 03/04/2023 para a NT 2022.005 (produção da v1.10), 04/09/2023 para o fim da denegação (a NT diz "até 04/09/2023"), 03/11/2026 para a primeira versão da VC02-14 e 16/11/2026 para a v1.53; VC02-40 e VC02-50 entraram na v1.40, e a carga traz o texto da v1.53 desde 16/11/2026. O fim da regra da NFC-e em 31/12/2032 (a NT diz "a partir de 2033") e o início de 01/11/2020 dos quatro códigos antigos (a data do MOC 7.0) também são leituras minhas; cada linha diz isso em `Motivo_Vigencia`.
5. **Acesso ao CCC e à LCC-RFB:** a NT não diz que o emitente pode consultá-los. Li que são bases das SEFAZ e que o ERP só antecipa pela consulta pública de contribuinte e pela situação do CNPJ.
6. **Natureza e ação padrão** dos 57 códigos: leitura minha (o 166 e o 188 são "reenviar", porque o documento vai à SVRS; os outros, "corrigir").

## 5. O que ficou de fora

- **Eventos 420110 a 420170** (Q232-9) e **Q229-2** (em espera): sem mudança.
- **A conferência da NA01-20 na DIFAL do ERP** (cálculo, não rejeição): já está no documento 230.
- **VC02-20 e VC03-20**, quando a NT der data: viram linhas da carga sem mudar a estrutura.

## 6. Como conferi

| **Conferência** | **Resultado** |
|---|---|
| Contagens | 1.242 entidades, 14.434 campos (+3: um em cada uma das três entidades), 3.701 referências, 374 domínios, 266 mestres, 1.508 tabelas |
| Auditoria sobre os Markdown regerados | 0 achados em aberto |
| DDL no PostgreSQL 16 (instância nova, oito ondas e comentários, em ordem) | Sem erro: 1.508 tabelas, 3.967 chaves estrangeiras, 4.058 índices e 12.175 comentários; os três campos novos existem (boolean, character varying e boolean) |
| T-SQL (analisador sqlglot) | 21.709 comandos, 0 erros. **Não foi executado num SQL Server** (o ambiente não tem uma instância) |
| Carga50 | 193 linhas de regra, 122 códigos de retorno e 2 ajustes; toda regra com rejeição aponta para um código do mesmo modelo; nenhuma sobreposição de vigência na mesma chave; mensagens copiadas das NT; nada carregado em banco |
| Fontes lidas de novo | NT 2026.007 v1.11 (inteira), NT 2022.005 v1.11, NT 2025.002 v1.53 (VC02, VC03, B25-40, 3BA02, UB12-10 e o histórico) e NT 2023.002 v1.02 (seção 7) |
| Modelo entidade-relacional e diagramas | Regerados (110 diagramas) |

## 7. O que continua aberto

- **Você:** **Q234-1 a Q234-3** (documento 38, seção 1.48); Q232-9; Q229-2 (espera); Q228-1 e Q228-2; a definição de **DIR** (Q221-5); a Q218-8; a Q215-5; a Q206-10; a Q209-9 (parte 2); a Q198-12; a Q159-E1; as Q179-1 e Q179-3; as Q160-8 e Q160-9; as Q132-5, Q130-1 a Q130-3, Q130-5, Q93-3b, Q93-8, Q118-1, Q139-1 e Q139-2, Q140-5b, 5d e 5e e Q180-3; enviar a pergunta da Q226-3 à Receita; o anexo da NT 13/2026 e o texto da LC 224; o Manual v1.02 e o Anexo IV da NFS-e Via.
- **Contador:** C1 a C363 do documento 188 (nenhuma pergunta nova nesta revisão).
- **Equipe e fontes oficiais:** Q218-E1 a Q218-E9 e a seção 3 do documento 38.

## 8. Limites

- **As 193 linhas de regra e os 122 códigos são provisórios.** O texto vem das NT recebidas; a NT 2026.007 foi lida inteira, mas as demais foram lidas nos trechos das regras citadas.
- **Nada foi validado num SQL Server nem carregado em banco;** o T-SQL foi só lido por um analisador.
- **O Motor não consulta o CCC nem a LCC-RFB** (leitura minha, item 5 da seção 4): a rejeição final é sempre da SEFAZ.
- O Project continua acima do limite de tamanho (a gravação dos documentos maiores pode ser recusada), e a documentação completa é mantida na pasta `Documentacao-ERP-completa`.

# Origem: documento 241

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Comparação dos esquemas ativos da NF-e com o dicionário — Documento 241

*Você enviou os esquemas ativos da NF-e (28 arquivos zip) e 12 PDFs, e disse que são todos os ativos da Receita. Li os 251 arquivos XSD, montei o inventário, comparei as cinco versões do leiaute (PL_010d a PL_010h), os eventos, os serviços de consulta e a variante de CNPJ alfanumérico com o dicionário na revisão 52 e com as revisões 48 a 52, e olhei os PDFs. **Resultado: o dicionário já cobre quase tudo.** Achei **8 pontos** (lacunas, divergências de texto e material que falta), que viraram as perguntas Q241-1 a Q241-8. **Nada foi aplicado ao dicionário** (revisão 52 mantida); só aplico quando você escrever "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| **Assunto** | **Resultado** |
|---|---|
| O que chegou | 28 zips (2 repetidos: o CNPJ alfanumérico e a prorrogação para industrialização), **26 pacotes distintos**, **251 arquivos XSD**; 12 PDFs, dos quais **7 distintos** (5 são cópias idênticas) |
| Leiaute da NF-e (PL_010d a PL_010h) | De 1.055 para 1.130 caminhos (grupos e campos): **+99 e −24** entre a 010d e a 010h. Dos 99 novos, **87 já estão cobertos**; os 12 restantes são o grupo da diferença do biocombustível (Q241-6). A forma ad valorem do monofásico cabe na estrutura atual, com um detalhe aberto (Q241-7), e há três acertos de texto (Q241-8) |
| Eventos | 44 esquemas de evento (43 códigos do documento 232 mais a averbação 790700 já na carga). **Nenhum código novo.** Faltam campos em 4 eventos (Q241-3, Q241-4 e Q241-5) |
| Serviços de consulta | Distribuição de DF-e (v1.01): coberta, com um modo de consulta a acrescentar (Q241-5). Consulta de situação (v4.00 na PL_010d): coberta; a v2.01 do pacote ConSitNFe é antiga. **Consulta de GTIN no CCG: não existe no dicionário** (Q241-2). Consulta de cadastro (CCC) v2.00: coberta |
| CNPJ alfanumérico (NT 2026.004) | Coberto desde a revisão 41; a única diferença nova é o endereço do destinatário (campos de exterior e limites de tamanho) |
| Material que falta | **Pacote de esquemas da NFC-e (modelo 65):** a partir da PL_010g o campo `mod` só aceita 55 (Q241-1). Os esquemas dos eventos 420110 a 420170 continuam sem aparecer (Q232-9 segue aberta) |
| PDFs | Todos são **versões antigas**, já superadas pelas que o dicionário usa (NT 2020.001 v1.60, NT 2023.004 v1.20, NT 2023.005 v1.02, MOC 7.0). Servem só como histórico; nenhum fato novo |
| Contagem se tudo for aprovado | **1.242 entidades** (0), **14.448 campos** (+9), 3.703 referências (0), 374 domínios (0); o DDL ganha 9 comentários |

## 2. O que chegou

### 2.1 Esquemas (XSD)

| **Família** | **Pacote** | **Arquivos XSD** | **Conteúdo** |
|---|---|---|---|
| Leiaute da NF-e | PL_010d v1.03 | 22 | Base: nfe, leiauteNFe v4.00, consulta de situação v4.00, inutilização, retorno de recibo, tipos básicos |
| | PL_010e v1.02 | 5 | Acrescenta indicador do local da operação, grupo de IBS/CBS ajustado e Suframa do emitente |
| | PL_010f v1.04 | 5 | Reorganiza o monofásico em quatro grupos |
| | PL_010g v1.03 | 8 | Vínculo de pagamento, valor líquido, ICMS previsto do pagamento antecipado; **só `mod` = 55** |
| | PL_010h v1.03 | 9 | Simples Nacional no IBS e na CBS, atividade do Simples, evento 412140 |
| CNPJ alfanumérico (NT 2026.004 v1.01) | PL_010d_NT2026.004, PL_Evento, CadConsultaCadastro | 11 + 7 + 4 | Variante da 010d, do envelope de eventos e da consulta de cadastro com o CNPJ alfanumérico |
| Serviços | PL_NFeDistDFe_104 | 5 | Distribuição de DF-e v1.01 (`distDFeInt`, `retDistDFeInt`, `resNFe`, `resEvento`) |
| | ConSitNFe v2.01 | 5 | Consulta de situação antiga (a ativa é a v4.00 da 010d) |
| | PL_ConsultaGTIN v1.00 | 4 | **Consulta de GTIN no CCG (novo serviço)** |
| Eventos | Eventos_RTC | 17 | 112110 a 112150, 211110 a 211150, 212110, 212120, 412120, 412130 e o cancelamento de evento 110001 |
| | Cancelamento (duas versões), substituição, carta de correção, EPEC (55 e NFC-e), ator interessado, entrega, insucesso, manifestação, genérico | 8, 8, 8, 8, 8, 4, 8, 14, 15, 11, 6 | Eventos 110111, 110112, 110110, 110140, 110150, 110130 e 110131, 110192 e 110193, 2102xx e o envelope genérico |
| | Econf, averbação, prorrogação (industrialização), Suframa (vistoria e internalização) | 14, 8, 15, 7 + 7 | 110750 e 110751, 790700, 111500 a 111503 e 411500 a 411503, 990900 e 990910 |

### 2.2 PDFs

| **Arquivo** | **Versão** | **Já tenho versão mais nova?** |
|---|---|---|
| Manual de Orientação do Contribuinte (MOC) | 6.0, setembro de 2015 | Sim: o MOC 7.0 (novembro de 2020), que é a base desde o documento 232 |
| NT 2020.001, manifestação do destinatário (2 cópias iguais) | v1.00, janeiro de 2020 | Sim: v1.60 |
| NT 2020.001 | v1.20, março de 2022 | Sim: v1.60 (prazo de 90 dias, documento 232) |
| NT 2023.004, ECONF (2 cópias iguais) | v1.00, dezembro de 2023 | Sim: v1.20 |
| NT 2023.005, insucesso na entrega (3 cópias iguais) | v1.00, dezembro de 2023 | Sim: v1.02 |
| NT 2021.001, comprovante de entrega (2 cópias iguais) | v1.01, julho de 2022 | **Não tenho outra:** é a versão que o dicionário usa (campos conferidos na seção 5) |
| NT 2010.008, carta de correção | v1.00, setembro de 2010 | Histórica; o esquema do evento 110110 v1.00 é o atual |

Li a capa, o controle de versões e o sumário de cada um, e o histórico de alterações das NT 2020.001. **Não comparei cada regra de validação dessas versões antigas**: as regras em vigor vêm das versões mais novas que já analisei nos documentos 232 e 233.

## 3. Como comparei, e o que isto não prova

Montei um leitor de XSD que resolve tipos, grupos e elementos nomeados e achata cada pacote em caminhos, com cardinalidade, tipo-base, enumeração, padrão, tamanhos, dígitos e valor fixo. Com isso fiz três comparações. **Versões entre si:** diferença de caminhos, enumerações, tamanhos e padrões entre a 010d, 010e, 010f, 010g, 010h e a variante de CNPJ alfanumérico. **Contra o dicionário:** procurei cada tag nova no texto dos campos e nas notas das entidades (`model_r52`) e conferi a decisão registrada (documentos 34, 163, 170, 232 e 234). **Tamanhos:** nos **210 campos** do dicionário que citam o caminho do leiaute, o tamanho declarado bate com o `maxLength` do esquema: **0 divergências**.

**O que a comparação não prova.** (a) Cobertura aqui significa que existe campo ou regra com o mesmo sentido; não revisei a regra de cálculo de cada campo. (b) A cardinalidade (obrigatório ou opcional) foi conferida só nos grupos novos e nos eventos; nos 1.130 caminhos não fiz a conferência campo a campo, porque o dicionário guarda o que a autoridade devolve e a obrigatoriedade condicional fica no Motor. (c) Os esquemas dão a forma, não o significado: o texto de cada NT é que diz quando o campo vale. (d) Não tenho o pacote da NFC-e (Q241-1).

## 4. Leiaute da NF-e: de PL_010d a PL_010h

### 4.1 O que mudou em cada versão

| **Passo** | **Novos** | **Removidos** | **Alterações** |
|---|---|---|---|
| 010d → 010e | 16 | 1 (`IS/pISEspec`) | Enumerações: `tpImp` 0 a 6, `tpNFCredito` 01 a 06, `tpEnteGov` 1 a 6, `tpOperGov` 1 a 4 |
| 010e → 010f | 59 | 23 (monofásico antigo) | O monofásico sai de um grupo único para **quatro grupos**: `gIBSMonoAdRem`, `gIBSMonoAdValorem`, `gCBSMonoAdRem` e `gCBSMonoAdValorem`, cada um com padrão, retenção, retido anteriormente e diferença do biocombustível; `emit/IE` passa a opcional |
| 010f → 010g | 12 | 0 | `vUnComLiq`, `vProdLiq`, `vProdLiqTot`, `ICMSPrevistoPagtoAntecip`, `gPgtoVinc`; `ide/mod` só 55; tamanhos de CNPJ, CPF, IE e chaves liberados (CNPJ alfanumérico) |
| 010g → 010h | 12 | 0 | `emit/tpRegimeIBSCBS`, `det/prod/cAtivSN`, `gTribSN` no item e no total |
| 010d → 010d_CNPJ | 4 | 0 | `enderDest/UF`, `cPais`, `xPais`, `fone`; `CEP` só 8 dígitos; `xLgr`, `xBairro` e `xMun` do destinatário de 1 a 255 para **2 a 60**; padrão do QR Code aceita CNPJ alfanumérico |

### 4.2 Cobertura das tags novas (010d → 010h)

| **Tag(s) novas** | **Onde o dicionário guarda** | **Situação** |
|---|---|---|
| `ide/cIndOp` | `Id_Indicador_Operacao` na nota (6 dígitos, `Cad_Indicador_Operacao`) | Coberto |
| `gCompraGov/refDFeAnt` (0 a 99 chaves) | `Mov_Nota_Fiscal_Saida_Referenciada` (documento 232) | Coberto |
| `emit/ISUFEmit` | `Cad_Habilitacao_Suframa.ID_Participante_Inscricao` (inscrição Suframa do emitente) | Coberto |
| `enderDest/UF`, `cPais`, `xPais`, `fone` | `Cad_Participante_Endereco` (país por `ID_Pais`) | Coberto; só limites de tamanho (seção 4.4) |
| `IS/adRemIS` (e a saída do `pISEspec`) | `Mov_Apuracao_Tributo_Item.Forma_Tributacao` = `especifica_por_unidade` com `Valor_Especifico_Unidade` | Coberto: é só a troca de nome |
| `gDevTrib/pDevTrib` (IBS UF, IBS município e CBS) | Complemento `devolucao_tributo` (`Percentual`) | Coberto |
| `gALCZFMCBS` (5 tags) | Complemento `aliquota_zero_cbs_zfm` (`Codigo_Classificacao`, `Numero_Processo`, `Percentual`, `Valor`) | Coberto; o texto de `Valor` cita `vTribReg` e não `vTribRegCBS` (Q241-8) |
| `gIBSMonoAdRem` e `gCBSMonoAdRem`: padrão, retenção, retido anteriormente (`qBCMono`, `adRem…`, `v…Mono…`) | Complementos `monofasia_padrao`, `monofasia_retencao`, `monofasia_retida_anteriormente` (`Quantidade`, `Valor_Especifico_Unidade`, `Valor`); alíquota em `Cad_Aliquota_Combustivel` | Coberto. A divisão em IBS e CBS separados cai bem em "uma linha por item e tributo" |
| `gMonoDif` removido na 010f | `Cad_Cclasstrib.Indicador_Mono_Dif` já está marcado como excluído desde a IT v1.60 (D-N465) | Coberto |
| `gIBSMonoAdValorem` e `gCBSMonoAdValorem`: padrão, retenção, retido (`vBCMono`, `pAliqMonoUF`, `pAliqMonoMun`, `pAliqMonoCBS`, `vIBSMonoUF`, `vIBSMonoMun`, `vCBSMono`…) | A forma ad valorem cabe em `Forma_Tributacao` = `ad_valorem` com `Base_Calculo`, `Percentual` e `Valor`, **mas o IBS no monofásico ad valorem traz alíquota e valor de UF e de município, e o complemento tem um só `Percentual` e um só `Valor`** | **Lacuna** (Q241-7) |
| `gpBioDiferenca` (`qBCBioComb`, `vIBSDiferenca`, `vCBSDiferenca`; 4 grupos) | Só a marca `Cad_Cclasstrib.Indicador_Grupo_Biocombustivel_Diferenca`; o documento 161 deixou a regra para quando a NT fosse lida | **Lacuna** (Q241-6) |
| `det/prod/vUnComLiq`, `vProdLiq`, `total/vProdLiqTot` | `Valor_Unitario_Liquido`, `Valor_Total_Liquido` (total derivado) | Coberto |
| `ICMSPrevistoPagtoAntecip/vICMSPrevisto` | Complemento `icms_previsto_pagamento_antecipado` | Coberto |
| `gPgtoVinc` (`nPag`, `idTransacao`, `tpMeioPgto`, `CNPJReceb`, `CNPJBasePSP`) | `Mov_Dfe_Vinculo_Pagamento` | Coberto; dois pontos de texto e de obrigatoriedade (Q241-8) |
| `emit/tpRegimeIBSCBS` | Derivado de `Cad_Simples_Opcao`, `Excesso_Sublimite` da filial e `Cad_Participante_Regime_Ibs_Cbs` (Q163-1) | Coberto, sem campo |
| `det/prod/cAtivSN` | `Mov_Nota_Fiscal_Saida_Item.ID_Atividade_Simples` (Q163-2) | Coberto |
| `gTribSN` no item e no total | Complemento `ibs_cbs_simples_nacional`; o total é derivado | Coberto |

**Os 99 novos:** 87 cobertos e 12 sem estrutura (os 12 caminhos de `gpBioDiferenca`: 4 grupos de 3). A forma ad valorem do monofásico (Q241-7) está entre os 59 da 010e → 010f; seus campos cabem no complemento, com a ressalva da divisão UF e município, e por isso a contei como coberta em estrutura e aberta em detalhe.

### 4.3 Enumerações e tamanhos

As cinco enumerações que mudaram entre a 010d e a 010h já estão no dicionário: `tpImp` = 6 (DANFE Simplificado Tipo 2, NT 2026.002), `tpNFCredito` com 6 tipos, `tpEnteGov` de 1 a 6, `tpOperGov` de 1 a 4 e `mod` = 55. Os 37 tamanhos que mudaram são, na maior parte, a retirada do limite de 14 e 44 posições de CNPJ, CPF, IE e chaves (CNPJ alfanumérico), sem efeito no modelo (revisão 41).

### 4.4 Endereço do destinatário (CNPJ alfanumérico)

No esquema de CNPJ alfanumérico, `enderDest/xLgr`, `xBairro` e `xMun` ficam de **2 a 60** caracteres (antes 1 a 255) e o CEP só com 8 dígitos. O dicionário guarda `Logradouro`, `Bairro` e a cidade como texto sem tamanho. **Sem campo novo:** a validação de tamanho é do Motor, antes da assinatura. Registro aqui só para que a regra não passe batida.

## 5. Eventos

### 5.1 Códigos

O conjunto de esquemas traz **44 esquemas de evento**: os 43 códigos do documento 232 (47 linhas do catálogo, Q232-8, aplicada na revisão 49) mais o 790700 (averbação), que já estava na carga. **Nenhum código novo e nenhum código do catálogo sem esquema**, com duas observações:

- O **211120** aparece na lista do cancelamento de evento (`e110001`), mas não tem esquema próprio; o documento 232 já o tinha como eliminado.
- Os códigos **420110 a 420170** só aparecem na lista do `e110001` das PL_010g e PL_010h. Nenhum esquema os define, apesar de você ter dito que o conjunto é o ativo inteiro. **A Q232-9 continua aberta.** Leitura minha: os esquemas ainda não foram publicados.

### 5.2 Campos do detalhe do evento (`detEvento`)

Conferi os campos de cada evento. Os campos genéricos (`cOrgaoAutor`, `tpAutor`, `verAplic`) são do cabeçalho do evento e saem de `Papel_Autor`, da UF da autoridade e da versão da aplicação. Os de domínio próprio estão em `Mov_Dfe_Evento`, `Mov_Dfe_Evento_Item`, `Mov_Dfe_Evento_Pagamento`, `Mov_Dfe_Evento_Adquirente` e `Mov_Dfe_Evento_Simples_Item`. Ficaram **quatro pontos sem lugar**:

| **Evento** | **Campos no esquema** | **No dicionário** | **Pergunta** |
|---|---|---|---|
| 990900 e 990910 (vistoria e internalização na Suframa) | `PINe` (1 a 9 dígitos), `dVistoria`, `locVistoria` (5 a 60), `postoVistoria` (5 a 60), `xHistorico` (1 a 1.024) | `dVistoria` cabe em `Data_Hora_Fato` e `xHistorico` em `Justificativa`; **`PINe`, `locVistoria` e `postoVistoria` não têm campo** | Q241-3 |
| 411500 a 411503 (resposta do Fisco à prorrogação) | `statPrazo` (0 ou 1), `respPedido`, `statPedido`, `justStatus` (1 a 8, ou 1 a 5 no cancelamento), `justStaOutra` (até 1.000), `statCancPedido` | `statPedido` em `Situacao_Pedido_Item`; `idPedido` em `ID_Evento_Referenciado`; **`statPrazo` não existe**; `Justificativa_Status` mistura o código e o texto livre | Q241-4 |
| 110130 e 110192 (entrega e insucesso) | `dhHashComprovante` e `dhHashTentativaEntrega` (opcionais): data e hora da geração do hash | `Hash_Comprovante` existe; **a data e hora do hash não** | Q241-5 |
| 110750 (ECONF) e 110300 (vínculo) | `detPag` completo; `gPgto` com `CNPJReceb` e `CNPJBasePSP` | Cobertos (`Mov_Dfe_Evento_Pagamento` e `Mov_Dfe_Vinculo_Pagamento`); ver Q241-8 | Q241-8 |

Os demais eventos (cancelamento, substituição, carta de correção, EPEC 55 e NFC-e, ator interessado, manifestação, comprovante de entrega, averbação e os da RTC, inclusive o 412140) estão cobertos. O EPEC da NFC-e traz só `vICMS` (sem `vST`). Os dados do EPEC (destinatário, valor da nota, ICMS) não ficam no evento: saem da própria nota (leitura minha).

## 6. Serviços de consulta

| **Serviço** | **Esquema** | **Dicionário** | **Situação** |
|---|---|---|---|
| Distribuição de DF-e | `distDFeInt` v1.01: `tpAmb`, `cUFAutor`, CNPJ ou CPF, e três modos: `distNSU/ultNSU`, `consNSU/NSU`, `consChNFe/chNFe`; retorno com `ultNSU`, `maxNSU`, `docZip` (NSU e schema), `resNFe` e `resEvento` | `Mov_Dfe_Distribuicao` e `_Nsu` guardam `Ultimo_Nsu`, `Maior_Nsu`, o NSU de cada documento e o retorno; `Modo_Consulta` tem só `por_nsu` e `por_periodo_pagina` | Coberto, **faltam os modos de consulta por NSU único e por chave** (Q241-5) |
| Consulta de situação | v4.00 (PL_010d): `consSitNFe`, `retConsSitNFe` com protocolo, eventos | Coberto (documentos 34 e 232) | A v2.01 do pacote ConSitNFe é antiga e não muda nada |
| Inutilização | `inutNFe` v4.00: ano, CNPJ, modelo, série, número inicial e final, `xJust` | `Mov_Dfe_Inutilizacao` (série, faixa, justificativa, protocolo); o ano sai da data do pedido | Coberto |
| Consulta de cadastro (CCC) | `consCad` v2.00 com CNPJ alfanumérico | `Mov_Consulta_Cadastro_Externo`, `Fonte` = `contribuinte_icms` (revisão 50) | Coberto |
| **Consulta de GTIN no CCG** | `consGTIN` (GTIN de 6 a 14 dígitos) e `retConsGTIN`: `tpGTIN` (8, 12, 13 ou 14), `xProd` (2 a 500), `NCM`, `CEST` (até 3) | **Nada.** O dicionário tem o GTIN no produto e o prefixo GS1, mas não a consulta ao cadastro | **Lacuna** (Q241-2) |

## 7. Lacunas e divergências

| **#** | **Achado** | **Tipo** | **Pergunta** |
|---|---|---|---|
| 1 | Pacote de esquemas da NFC-e (modelo 65) | Material que falta | Q241-1 |
| 2 | Consulta de GTIN no CCG | Lacuna (serviço novo) | Q241-2 |
| 3 | Campos dos eventos Suframa (`PINe`, local e posto da vistoria) | Lacuna | Q241-3 |
| 4 | Resposta do Fisco à prorrogação (`statPrazo`; código da justificativa) | Lacuna | Q241-4 |
| 5 | Data e hora do hash nos eventos de entrega e insucesso; distribuição por NSU único e por chave | Lacuna | Q241-5 |
| 6 | Diferença do biocombustível no monofásico | Lacuna (a regra dependia da NT) | Q241-6 |
| 7 | Monofásico ad valorem: IBS com UF e município | Lacuna de detalhe | Q241-7 |
| 8 | `Numero_Pagamento` diz 1 a 99 e o esquema aceita até 990; `CNPJReceb` e `CNPJBasePSP` obrigatórios no esquema, opcionais na tabela; texto de `vTribRegCBS` | Divergência de texto | Q241-8 |

Fora essas, **0 divergências de tamanho** (210 campos conferidos) e as 5 enumerações que mudaram entre a 010d e a 010h já estão no dicionário.

## 8. Perguntas para você

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q241-1 | Enviar o **pacote de esquemas ativo da NFC-e** (modelo 65)? A PL_010g e a PL_010h só aceitam `mod` = 55; a NFC-e deve ter pacote próprio ou continuar na PL_010f. Sem ele não consigo conferir QR Code v3, `gPgtoVinc` e os campos de IBS e CBS da NFC-e | **Sim**, quando puder (e informar se a NFC-e segue na PL_010f) |
| Q241-2 | Guardar a **consulta de GTIN no CCG**? Proposta: novo valor `ccg_gtin` em `Mov_Consulta_Cadastro_Externo.Fonte`, o GTIN em `Chave_Consultada` (cabe: até 14) e o retorno (`tpGTIN`, `xProd`, `NCM`, `CEST`) em `Mov_Consulta_Cadastro_Externo_Campo`. **0 campos novos** | **Sim** |
| Q241-3 | Eventos **Suframa 990900 e 990910**: +3 campos em `Mov_Dfe_Evento` (`Numero_Pin_E`, código até 9; `Local_Fato`, texto; `Posto_Fato`, texto); `dVistoria` vai em `Data_Hora_Fato` e `xHistorico` em `Justificativa`. O `PINe` (protocolo de internalização) tem o mesmo formato do PIN que o CT-e já guarda em `Pin_Suframa`; mantenho separado porque o PIN-e é do evento (leitura minha) | **Sim** |
| Q241-4 | **Resposta do Fisco à prorrogação (411500 a 411503):** +1 campo em `Mov_Dfe_Evento` (`Prazo_Cumprido`, booleano, para `statPrazo`) e +1 em `Mov_Dfe_Evento_Item` (`Codigo_Justificativa_Status`, código até 1, para o `justStatus`); `Justificativa_Status` passa a guardar só o `justStaOutra`. Na resposta ao cancelamento do pedido, `statCancPedido` vai em `Indicador_Aceite` (deferido = verdadeiro, leitura minha) e o `justStatus` em `Codigo_Motivo` | **Sim** |
| Q241-5 | **(a)** +1 campo em `Mov_Dfe_Evento` (`Data_Hora_Hash`, data e hora, opcional) para `dhHashComprovante` e `dhHashTentativaEntrega`; **(b)** em `Mov_Dfe_Distribuicao`, +2 valores em `Modo_Consulta` (`por_nsu_unico` e `por_chave`) e +1 campo `Chave_Consultada` (código 44, opcional) para o `consChNFe`. O `cUFAutor` sai da UF da filial, sem campo. **+2 campos** | **Sim** |
| Q241-6 | **Diferença do biocombustível (`gpBioDiferenca`):** +1 valor em `Mov_Apuracao_Tributo_Item_Complemento.Tipo_Complemento` (`monofasia_diferenca_biocombustivel`), com `Quantidade` = `qBCBioComb` e `Valor` = `vIBSDiferenca` ou `vCBSDiferenca`; o percentual obrigatório de comparação vem de `Cad_Combustivel_Mistura_Obrigatoria`. **0 campos novos.** A regra de quando o grupo é exigido segue na marca do classificador; o texto da NT 2025.002 sobre o cálculo ainda não foi lido | **Sim** |
| Q241-7 | **Monofásico ad valorem (010f):** no IBS o esquema traz alíquota e valor da UF e do município. Proposta: +2 campos no complemento (`Percentual_Municipio` e `Valor_Municipio`), com `Percentual` e `Valor` ficando para a UF, e a CBS usando só os campos atuais. Hoje `Cad_Aliquota_Combustivel` só tem alíquota por unidade, então **o dicionário só guarda o que vem no XML** (nota recebida e conferência), sem regra de cálculo ad valorem | **Sim**, só para guardar o que chega; o cálculo fica para quando houver fonte legal |
| Q241-8 | **Três acertos de texto, sem campo:** (a) `Mov_Dfe_Vinculo_Pagamento.Numero_Pagamento`: o `nPag` aceita **1 a 990** (o grupo repete de 1 a 99 vezes); (b) `Cnpj_Recebedor` e `Cnpj_Base_Psp` são **obrigatórios** no esquema da nota e do evento 110300; manter **opcionais na tabela** (guarda o que chega) e obrigatórios na regra do Motor na emissão; (c) o texto de `Valor` do complemento passa a citar `vTribRegCBS` ao lado de `vTribReg` | **Sim** |

### Contagem se tudo for aprovado

| **Medida** | **Revisão 52** | **Com a Q241** |
|---|---|---|
| Entidades | 1.242 | **1.242** (0) |
| Campos | 14.439 | **14.448** (+9: Q241-3 +3, Q241-4 +2, Q241-5 +2, Q241-7 +2) |
| Referências | 3.703 | 3.703 (0) |
| Domínios | 374 | 374 (0; os valores novos são de enumerações dentro das entidades) |
| DDL (comentários e comandos do T-SQL) | 12.180 e 21.718 | +9 e +9 (esperado; confirmo ao consolidar) |

**Para o contador:** nada novo.

## 9. Limites

- **Não recebi texto novo de NT neste envio:** os 12 PDFs são versões antigas. As NT de 2026 e a 2025.002 v1.53 foram lidas nos documentos 163, 170 e 232; os esquemas mostram a forma, não o momento em que cada regra vale.
- Os esquemas dos eventos 420110 a 420170 e o texto do monofásico ad valorem continuam sem fonte.
- A lista de esquemas ativos veio de você; não consegui conferir a página da Receita (o `robots.txt` bloqueia a leitura automática, e respeitei).
- As contagens da seção 4 vêm do leitor de XSD: contam grupos e campos, não folhas, e por isso não se comparam com os 923 campos do documento 34 (que contou a PL_010f de outro modo).

## 10. Em aberto

**Com você:** Q241-1 a Q241-8 (esta lista), Q232-9, Q234-3, Q228-1, Q228-2, Q239-4 e as demais já listadas no documento 38. **Do contador:** nada novo. **Da equipe:** nada novo.

# Origem: documento 243

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência do DANFE NFC-e v4.1, do MOC 6.0, do EPEC da NFC-e e do PL_008i2 — Documento 243

*Você escreveu "Q232-9 sim correto" e enviou quatro arquivos; depois lembrou que **os esquemas da NFC-e já estavam nos pacotes que você mandou**. Você tem razão, e eu errei no documento 241 (seção 2). Propostas de ajuste, **nada foi aplicado ao dicionário** (revisão 53); ele só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

1. **Q232-9: registrada como "sim"** (D-N623). Vale o esquema, não a planilha de 50 códigos: o catálogo continua com os 44 tipos de evento dos esquemas, e os códigos 420110 a 420170 ficam fora da lista de emissão até existir uma Nota Técnica para eles. A pergunta sai do documento 38.
2. **A Q241-1 caiu.** Pedi o "pacote da NFC-e" por engano: a NFC-e usa o mesmo esquema da NF-e (`leiauteNFe_v4.00.xsd`), e ele estava nos cinco pacotes que você enviou (PL_010d a PL_010h). A Q241-1 sai do documento 38.
3. **Dos quatro arquivos novos, três não mudam nada** e um traz **uma pergunta nova** (Q243-1, valor aproximado dos tributos, Lei 12.741). O DANFE NFC-e v4.1 (dez/2016), o MOC 6.0 (set/2015) e o PL_008i2 (NF-e 3.10, 2015) são versões históricas, superadas pelo que o dicionário já usa; o pacote EPEC da NFC-e é **byte a byte igual** ao que você já tinha enviado (conferi o hash).
4. **Estrutura proposta: 1 campo** (se você disser "sim" à Q243-1). Nenhuma entidade nova.

## 2. Correção do documento 241: a NFC-e estava nos pacotes

No documento 241 escrevi que "a PL_010g e a PL_010h só aceitam `mod` = 55" e concluí que o pacote da NFC-e não tinha vindo. Reli os esquemas:

| Onde | `TMod` (modelo do documento) |
|---|---|
| `NFe/tiposBasico_v4.00.xsd`, nas cinco versões (PL_010d v1.03, 010e v1.02, 010f v1.04, 010g v1.03 e 010h v1.03) | **55 e 65** |
| `Evento/tiposBasico_v1.03.xsd` (010d, 010g e 010h) | só 55 |

O arquivo de 1.03 é o dos **eventos** (cancelamento 110001, 110300 etc., que na PL_010g e na PL_010h importam esse tipo), e foi ele que li. A documentação do `ide/mod` no `leiauteNFe_v4.00.xsd` diz "55 = NF-e; 65 = NFC-e" nas cinco versões. Portanto:

- o leiaute da NFC-e (QR Code, `gPgtoVinc`, IBS e CBS) **foi conferido no documento 34** (923 campos de NF-e **e NFC-e**, pacote PL_010f) e a decisão D-N23 já o trata como a mesma estrutura de nota, com a diferença no motor de emissão;
- a Q241-1 estava errada e **não vale mais**; o texto do documento 241 que a cita fica como histórico, e o documento 38 deixa de mostrá-la.

O pacote do seu link (PL_010e v1.02, com as NT 2025.002, 2026.002 e 2026.003) é um dos cinco que li.

## 3. O que chegou

| Arquivo | O que é | Resultado |
|---|---|---|
| Manual de Especificações Técnicas do DANFE NFC-e e QR Code, **versão 4.1 (dez/2016)** | Divisões I a IX do DANFE NFC-e, QR Code de **versão 1 (`nVersao` = 100)**, consulta pública e códigos de retorno | Histórico. O dicionário já parte do QR Code 2.00 e 3 (documento 34, P-16) e do DANFE Tipo 2 (NT 2026.003). Seção 4 |
| Manual de Orientação do Contribuinte (MOC) **v6.0, set/2015** (299 páginas) | MOC da NF-e 3.10 | Superado pelo MOC 7.0 (nov/2020), que é a base das regras (documento 232). Sem efeito |
| `Evento_EPEC_NFCe_PL1.00` | Esquema do EPEC da NFC-e (110140) | **Idêntico** ao já recebido (mesmo hash). Seção 5 |
| `PL_008i2_CFOP_EXTERNO` | Pacote da NF-e **3.10** (NT 2015.002 e 2015.003) em que a lista de CFOP deixa de ser enumeração no esquema | Histórico. Seção 6 |

## 4. DANFE NFC-e v4.1 contra o dicionário

O manual descreve o que se imprime. Quase tudo sai de campos que o dicionário já guarda, ou é regra de impressão (do emissor de DANFE, não do cadastro):

| Item do manual | Onde está no dicionário | Situação |
|---|---|---|
| Chave, número, série, data de emissão, protocolo e data de autorização | `Mov_Documento_Fiscal` e `Mov_Nota_Fiscal_Saida` | Coberto |
| Itens, quantidade, valor unitário e valor total | `Mov_Nota_Fiscal_Saida_Item` | Coberto |
| Valor total, desconto e acréscimos, valor a pagar | Derivados dos itens | Derivado |
| Forma de pagamento, valor pago e **troco** | `Mov_Nota_Fiscal_Saida_Pagamento` (`Valor_Troco` já existe) | Coberto |
| Identificação do consumidor (CPF, CNPJ, estrangeiro, nome, endereço de entrega) | `Mov_Nota_Fiscal_Saida.Documento_Consumidor` e `Nome_Consumidor`; endereço de entrega em `Mov_Nota_Fiscal_Saida_Local` | Coberto |
| "CONSUMIDOR NÃO IDENTIFICADO", limite de R$ 10.000 sem identificação (hoje por UF) | Texto fixo do DANFE; limite como parâmetro com vigência (documento 34, P-16) | Coberto |
| "EMITIDA EM CONTINGÊNCIA — Pendente de autorização", "EMITIDA EM AMBIENTE DE HOMOLOGAÇÃO — SEM VALOR FISCAL", "Via do Estabelecimento" | Regra de impressão por `Tipo_Emissao` e `Ambiente` | Derivado |
| Segunda via do DANFE em contingência ou guarda eletrônica do XML por termo no livro de ocorrências | A guarda do XML está em `Mov_Documento_Fiscal`; a opção é regra de UF | Sem campo novo |
| Consulta pela chave e QR Code | `Cad_Autoridade_Fiscal_Servico` (endereços) e `Mov_Documento_Fiscal.Url_Qrcode` (calculada) | Coberto |
| QR Code **versão 1** (`nVersao` 100; CSC de 16 a 36 posições, `cIdToken` de 6, hash SHA-1) | `Cad_Dfe_Leiaute.Versao_Qrcode` (texto cita 2.00 e 3), `Identificador_Csc` e `Referencia_Cofre_Csc` | Histórico; ver abaixo |
| Códigos de retorno da consulta pública e do QR Code (100 a 104, 220 a 232, 247…) | `Cad_Dfe_Codigo_Retorno`; **são os da consulta do consumidor, que a SEFAZ responde** | Sem efeito (o ERP não presta esse serviço) |
| **Valor aproximado dos tributos (Lei 12.741)**, por item e no total | O documento 34 e o 42 (Q-16) o trataram como **derivado**; a NFS-e guarda (`Mov_Nfse_Rps.Valor_Carga_Tributaria`) | **Pergunta Q243-1** |

**QR Code versão 1.** O dicionário não precisa dela: o ERP só emite NFC-e com a versão vigente (3). Se algum dia importarmos histórico, o texto de `Versao_Qrcode` ganharia a menção "100 (versão 1, até 2018)". **Recomendo não mexer agora.**

### Q243-1: guardar o valor aproximado dos tributos (Lei 12.741)?

O esquema da NF-e e da NFC-e tem `vTotTrib` **no item** (`det/imposto/vTotTrib`) e **nos totais** (`ICMSTot/vTotTrib`), opcionais. O manual diz que esses campos têm "natureza declaratória pela empresa" e que **a SEFAZ não valida** a soma contra os tributos destacados: a lei pede a carga tributária total da cadeia (tabela tipo IBPT), não só os tributos da última etapa. Isso contraria a premissa de "derivado" dos documentos 34 e 42: **o valor não sai das linhas de tributo que o ERP já guarda**, vem de uma tabela externa que muda com o tempo. Para a NFS-e o dicionário já guarda o valor (`Valor_Carga_Tributaria`, `Percentual_Carga_Tributaria` e `Fonte_Carga_Tributaria`).

| Proposta | Detalhe |
|---|---|
| **+1 campo** em `Mov_Nota_Fiscal_Saida_Item` | `Valor_Tributos_Aproximados` (número, opcional): o `vTotTrib` do item, como foi declarado na emissão |
| Total | **Derivado** (soma dos itens), como já está |
| Fonte | O nome da fonte (por exemplo, IBPT) vai no texto de `Informacoes_Complementares`, que já existe; é onde a lei manda dizer |
| Tabela de alíquotas aproximadas por NCM e NBS | **Não criar agora.** Entra quando você disser de onde a Mlegate tira o número (tabela própria, contratada ou nenhuma) |

Efeito: **1 campo, 0 entidades**. Sem isso, a Mlegate imprime o valor (se quiser) mas o ERP não guarda o que declarou, e a reconstituição do XML autorizado (que já fica guardado) seria a única prova.

| Id | Pergunta | Recomendação |
|---|---|---|
| Q243-1 | Guardar o valor aproximado dos tributos do item (`vTotTrib`) em `Mov_Nota_Fiscal_Saida_Item` (1 campo), com o total derivado, e deixar a tabela de alíquotas aproximadas para quando você escolher a fonte? | **Sim.** É o único valor da NF-e/NFC-e que o ERP declara sem ter como recalcular |

## 5. EPEC da NFC-e

O esquema (`eventoEPEC_v0.01`, `tiposBasico_v3.10`) traz `cOrgaoAutor`, `tpAutor`, `verAplic`, `dhEmi`, `tpNF`, `IE` e o grupo `dest` com **UF, CNPJ ou CPF ou `idEstrangeiro`, `vNF` e `vICMS`** (sem `vST` e com o destinatário opcional, porque a NFC-e pode não identificar o consumidor). O evento **110140 já está em `tipo_evento_dfe`**, o `tpEmis` 4 já está em `Tipo_Emissao` e todos os campos do grupo saem da própria nota (destinatário, valor, ICMS) ou da filial (`cOrgaoAutor`). **Nada a mudar.**

## 6. MOC 6.0 e PL_008i2

O **MOC 6.0** (2015) descreve a NF-e 3.10 e as regras daquela época. As regras de validação que o dicionário usa vêm do MOC 7.0 e das NT posteriores (documentos 230 a 232). **Sem efeito.**

O **PL_008i2 "CFOP externo"** é o pacote em que o CFOP passa de enumeração a **padrão** (`[1,2,3,5,6,7]{1}[0-9]{3}`) e a lista de CFOP válidos fica numa tabela externa. É o mesmo desenho que o dicionário já adotou: a lista é carga com vigência (`Cad_CFOP`, com `Indicador_NFe` e `Indicador_Cte`), e a validade de cada CFOP por modelo vem da tabela oficial, não do esquema. **Sem efeito.**

## 7. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N623 | (a) **Q232-9: sim.** O esquema prevalece sobre a planilha de 50 códigos; o catálogo fica com os 44 tipos de evento; 420110 a 420170 fora da lista de emissão até existir NT. (b) **Q241-1 retirada**: a NFC-e já estava nos pacotes da NF-e (PL_010d a PL_010h). | "Q232-9 sim correto" e "nos esquemas que mandei tinha o da NFC-e", 18/11/2026 |

## 8. O que muda se você disser "sim" à Q243-1

| Medida | Revisão 53 | Depois |
|---|---|---|
| Entidades | 1.242 | 1.242 |
| Campos | 14.448 | **14.449** |
| Comentários do DDL | 12.189 | 12.190 |

Nada disso entra antes do seu "consolidar".

# Origem: documento 292

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Dezembro de 2026.*

## Desenho: NF-e Ouro e Declaração de Aquisição de Ouro (DAO), a partir do pacote de esquemas XSD v1.00.01 — Documento 292 (versão 2)

*Versão 2 (07/12/2026): você respondeu à **Q292-1: «seguir com a recomendação»** (D-N802). **Li como:** nenhum cliente ou operação da Mlegate emite ou recebe DAO ou NF-e Ouro por ora, então o documento fica **guardado como proposta, sem consolidar**; a **Q292-2 deixa de valer** e as Q292-3 e Q292-4 **ficam guardadas junto, sem ação**. **Se a leitura estiver errada** (há cliente ou operação com ouro), diga e a proposta da seção 3 volta à fila do próximo «consolidar». **Nada foi aplicado ao dicionário.***

*Versão 1 (07/12/2026): você anexou o pacote **«pacote-de-esquemas-xsd_nfeouro-snnfeouro_v1-00-01.zip»** e, perguntado, escolheu o **documento de desenho**. **Nada foi aplicado ao dicionário** (revisão 73, 1.326 entidades) e **nada será aplicado** até você escrever «consolidar». Li os cinco arquivos do pacote inteiros; **não li nenhuma norma, manual (MOC), tabela de códigos nem serviço web**, porque não vieram. Por isso este documento é uma **proposta de estrutura**, com as regras por conferir.*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

O pacote traz **dois documentos fiscais novos**, ambos do domínio `http://www.sped.fazenda.gov.br/nfeouro`: a **NF-e Ouro** e a **DAO**, Declaração de Aquisição de Ouro. **O que está definido é só a DAO.** O esquema da NF-e Ouro (`NFeOuro_v1.00.xsd`) tem o elemento raiz, a **assinatura digital obrigatória** e a versão `1.00`, mas o grupo de informações da nota (`TCInfNFeOuro`) **está vazio**: **o leiaute da NF-e Ouro ainda não foi publicado neste pacote**. A DAO tem leiaute completo: **identificação, emitente, vendedor, comprador, transportadores, um grupo de operação (uma entre cinco), notas referenciadas e o ouro (até 100 linhas)**.

O dicionário **não tem nada sobre ouro**, salvo `Mov_Mit_Debito.Codigo_Municipio_Ouro` (o município de origem do ouro, obrigatório no código 402802 do IOF no MIT). Proponho **sete entidades novas** e **dez domínios novos** (seção 3), no mesmo molde que o **documento 62** usou para a NF-e ABI. **Recomendo não consolidar enquanto não houver cliente ou operação da Mlegate que emita esses documentos** (Q292-1) e **enquanto o manual e as tabelas não vierem** (seção 6).

## 2. O que li

O pacote tem **cinco arquivos**: `DAO_v1.00.xsd` (raiz `DAO`, tipo `TCDAO`), `NFeOuro_v1.00.xsd` (raiz `NFeOuro`, tipo `TCNFeOuro`), `tiposComplexos_v1.00.xsd` (28 tipos complexos), `tiposSimples_v1.00.xsd` (59 tipos simples) e `xmldsig-core-schema_v1.00.xsd` (a assinatura padrão do W3C).

**Identificação.** A DAO é identificada pelo atributo `Id` de 33 posições: **«DAO» + código do município (7) + CNPJ do emitente (14) + série (3) + número (6)**. **Não tem chave de acesso de 44 posições.** A NF-e Ouro, que a DAO cita, tem **chave de 40 dígitos** (`TSChaveNFeOuro`), diferente da NF-e (44) e da NFS-e Nacional (50). O `Id` da DAO e a chave de 40 dígitos **não cabem** na descrição atual de `Mov_Documento_Fiscal.Chave_Acesso` («44 posições na NF-e e demais DF-e, 50 na NFS-e Nacional»).

**Estrutura da DAO (`infDAO`), em ordem:**

| Grupo | Conteúdo | Ocorrência |
|---|---|---|
| Identificação | ambiente (1 produção, 2 homologação), data e hora em UTC, versão do aplicativo (até 20), série (até 3), número (6 dígitos), **tipo de operação** (6 valores), **papel do emitente** (5 valores), data de competência, **código do município do emitente** | obrigatória |
| `subst` | chave da NF-e Ouro substituída (40), código do motivo (só o valor 99, «outros») e descrição (15 a 255) | opcional |
| `emit` | CNPJ, **inscrição municipal (obrigatória)**, nome, endereço (município, CEP, logradouro, número, complemento, bairro), telefone, e-mail | obrigatória |
| `vendedor` | tipo (6 valores); **uma identificação entre**: CNPJ com CPF do representante, CPF com número e órgão expedidor da identidade, ou NIF (número de identificação fiscal no exterior); nome, número de registro comercial, **endereço nacional ou no exterior**, telefone, e-mail | opcional |
| `comprador` | tipo (4 valores); identificação entre CNPJ, CPF com identidade ou NIF; nome; endereço nacional ou no exterior; telefone; e-mail | opcional |
| `transp` | de **1 a 5** transportadores (CNPJ ou CPF, nome, município de origem e de destino) | opcional |
| `infOp` | **um só entre cinco grupos:** `aquis`, `regmin`, `remes`, `negoc`, `comex` (abaixo) | obrigatória |
| `notasRef` | de **1 a 100** chaves de NF-e Ouro referenciadas | opcional |
| `ouro` | **valor unitário por grama de ouro puro** e de **1 a 100** linhas com tipologia, teor, método de análise da pureza, quantidade de ouro bruto em gramas e NCM (8 dígitos) | obrigatória |
| `xInfComp` | texto livre (até 255) | opcional |

**Os cinco grupos de operação (`infOp`):**

1. **`aquis`: primeira aquisição do ouro produzido sob permissão de lavra garimpeira (PLG).** Todos os campos são obrigatórios, exceto a guia: número do título de lavra (20 dígitos), titular da PLG (CNPJ ou CPF), número do processo da PLG (15 dígitos), **município da extração**, descrição da área de lavra, fase do processo (0 requerimento, 1 outorgada), situação da PLG (0 ativa, 1 inativa), data de vencimento da PLG, número e órgão da **licença ambiental**, **guia de transporte e custódia do ouro** (número de 20 dígitos, data de emissão e data de fim do trânsito, opcionais), **local da aquisição** (CPF do funcionário, número do Unicad, nome, endereço, telefone, e-mail) e, opcionalmente, o **pagamento** (banco com 3 dígitos, agência e conta).
2. **`regmin`: primeira venda do ouro produzido sob outros regimes de aproveitamento mineral.** Um só campo: texto de até 255 posições descrito pelo emitente.
3. **`remes`: remessa de ouro.** Natureza (7 valores, por exemplo «ouro para custódia» e «retirada da custódia para o domicílio do proprietário»), destinatário (CNPJ ou CPF), nome, endereço, telefone e e-mail.
4. **`negoc`: negociação com ouro.** Natureza (7 valores, por exemplo compra e venda entre instituições financeiras e transferência de titularidade da custódia) e CNPJ do custodiante (opcional).
5. **`comex`: exportação ou importação de ouro ativo financeiro ou instrumento cambial.** Número do **E-Dmov** (10 dígitos) e município de ingresso do ouro no país (opcional).

**Tipos de operação da DAO (`opDAO`, 6):** 1 primeira aquisição sob PLG; 2 primeira venda sob outros regimes; 3 nota de remessa; 4 nota de negociação; 5 exportação de ouro ativo financeiro ou instrumento cambial; 6 importação dele. **Papel do emitente (`tpOp`, 5):** compra, venda, remessa, intermediação, transferência da titularidade da custódia. **Tipologia do ouro (10):** barra, lingote, ouro esponja, amálgama, pepita, minério de ouro, minério de tapete, cavaco, joia, semijoia e bijuteria, ouro refinado.

**Observações sobre o esquema** (leitura minha; podem ser descuido do arquivo, e só o manual esclarece):

- **Não há valor total nem tributos na DAO.** Há o valor unitário por grama de ouro puro e, por linha, teor e quantidade bruta; **o valor da operação não vem pronto no esquema**.
- **A DAO tem a assinatura digital opcional** (`minOccurs="0"`) e a **NF-e Ouro a tem obrigatória**.
- **O texto de ajuda de vários campos vem copiado de outros esquemas**: o `cMunEmi` fala em «Sistema Nacional NFS-e», `dCompet` em «prestação do serviço ou aquisição do ouro», o endereço do exterior em «prestador do serviço», e o CPF do vendedor em «representante da PJ». Pode indicar que a DAO nasce **sobre a base da NFS-e Nacional** (emitente com inscrição municipal e código do município). **É só um indício; não confirmo.**
- **A fase do processo e a situação da PLG têm o mesmo texto de ajuda** («Fase do processo de permissão»); a situação é ativa ou inativa.
- O `nDI` (número da identidade, 6 a 9 caracteres) e o `orgExp` do comprador e do vendedor repetem a mesma definição, sem distinguir quem é quem.

## 3. Desenho proposto

*Tudo abaixo é **proposta**. Contagem de campos **estimada por mim**, sem o programa de auditoria.*

### 3.1 Como a DAO entra

A DAO é **um documento fiscal**, então entra como **uma linha de `Mov_Documento_Fiscal`** (modelo novo em `Cad_Modelo_Documento_Fiscal`) com **uma extensão 1:1**, o mesmo molde da NF-e ABI (`Mov_Nfeabi` e filhas, documento 62, D-N148 a D-N153). **Status, ambiente, versão do leiaute, XML assinado e autorizado, hash e protocolo já existem** em `Mov_Documento_Fiscal`. A **NF-e Ouro** entra só como **modelo e chave de 40 dígitos** (ela é citada na substituição e nas notas referenciadas), **sem extensão**, até o leiaute dela ser publicado. **Vendedor, comprador e transportador** apontam o `Cad_Participante` quando já existe, e guardam o **documento e o nome como informados** (o molde de `Mov_Nfeabi_Parte`).

### 3.2 Entidades novas

| Entidade | O que guarda | Campos (estimativa) |
|---|---|---|
| `Mov_Dao` | A extensão 1:1 da DAO: identificador de 33 posições, série, número, tipo de operação, papel do emitente, data de competência, município e inscrição municipal do emitente, valor unitário por grama de ouro puro, informações complementares e a **substituição** (chave da NF-e Ouro substituída, motivo e descrição) | cerca de 16 |
| `Mov_Dao_Parte` | **Vendedor ou comprador** (campo de papel): tipo da parte, participante, documento informado e seu tipo (CNPJ, CPF ou NIF), CPF do representante, identidade e órgão expedidor, nome, registro comercial (só vendedor), endereço nacional ou no exterior, telefone e e-mail | cerca de 24 |
| `Mov_Dao_Transportador` | De 1 a 5 por DAO: ordem, documento e tipo, nome, município de origem e de destino, participante | cerca de 8 |
| `Mov_Dao_Aquisicao_Garimpo` | O grupo `aquis`: título de lavra, titular da PLG, processo, município da extração, área, fase e situação da PLG, vencimento, licença ambiental e órgão, a **guia de transporte e custódia** (número e datas), o **local da aquisição** (CPF do funcionário, Unicad, nome, endereço, contato) e o **pagamento** (banco, agência, conta) | cerca de 28 |
| `Mov_Dao_Operacao` | Os grupos `regmin`, `remes`, `negoc` e `comex` (só o do tipo da DAO fica preenchido): descrição da primeira venda; natureza, destinatário e endereço da remessa; natureza da negociação e CNPJ do custodiante; E-Dmov e município de ingresso | cerca de 22 |
| `Mov_Dao_Nota_Referenciada` | De 1 a 100 chaves de NF-e Ouro referenciadas, com a ordem | 3 |
| `Mov_Dao_Ouro_Item` | De 1 a 100 linhas do ouro: ordem, tipologia, teor, método de análise da pureza, quantidade de ouro bruto em gramas e NCM | cerca de 7 |

**Total estimado: 7 entidades e cerca de 108 campos.** Ligações: todas as filhas apontam `Mov_Dao` ou `Mov_Documento_Fiscal`; a NCM aponta `Cad_Classificacao_Mercadoria`; o país aponta `Cad_Pais` (a DAO usa o **código ISO de 2 letras**, e o dicionário já guarda o código ISO); o município aponta `Cad_Municipio`.

### 3.3 Domínios novos em `Cad_Classe_Sistema`

Dez domínios abertos, **50 valores** no total: `tipo_operacao_dao` (6), `papel_emitente_dao` (5), `tipo_vendedor_ouro` (6), `tipo_comprador_ouro` (4), `natureza_remessa_ouro` (7), `natureza_negociacao_ouro` (7), `tipologia_ouro` (10), `fase_processo_plg` (2), `situacao_plg` (2) e `motivo_substituicao_nfe_ouro` (1, o valor 99). **Os valores vêm do esquema**; os **códigos do manual** (que o esquema não traz) **ficam em aberto**, como foi feito com as tabelas da NF-e ABI (D-N149).

### 3.4 Alterações nas entidades que existem

1. **`Cad_Modelo_Documento_Fiscal`:** duas linhas novas, **NF-e Ouro** e **DAO**. O **código do modelo não consta do esquema** (Q292-4).
2. **`Mov_Documento_Fiscal`:** **campo próprio `Identificador_Dao`** (33 posições), no molde do `Identificador_Dps` da NFS-e Nacional; e a descrição de `Chave_Acesso` passa a dizer **40 posições na NF-e Ouro** (Q292-3).
3. **`Cad_Dfe_Leiaute`:** a versão `1.00`, para os dois documentos.
4. **`Mov_Mit_Debito.Codigo_Municipio_Ouro`:** **sem mudança de estrutura.** **Leitura minha:** o município da extração (`aquis/cMun`) é a fonte natural desse campo no código 402802 do IOF; **não li a regra que liga os dois**.

## 4. Regras

*Só as que o próprio esquema impõe. As de negócio dependem do manual.*

1. **A DAO tem exatamente um grupo de operação**, e o grupo é o do tipo de operação (a combinação é regra do manual; o esquema só impõe a escolha de um).
2. **Vendedor e comprador identificam-se por uma única forma**: CNPJ com CPF do representante, CPF com identidade e órgão expedidor, ou NIF; o endereço é **nacional ou no exterior**, nunca os dois.
3. **O emitente tem inscrição municipal obrigatória** e o município de emissão (7 dígitos do IBGE) entra no identificador.
4. **O identificador tem 33 posições** e é recalculado e conferido contra série, número, CNPJ e município; **a chave da NF-e Ouro tem 40 dígitos numéricos**.
5. **Transportadores: no máximo 5; notas referenciadas: no máximo 100; linhas de ouro: no máximo 100.**
6. **O teor tem até 2 dígitos inteiros e 2 decimais; as quantidades e o valor unitário, até 15 inteiros e 2 decimais.**
7. **Ambiente de homologação não vira documento fiscal válido** (o mesmo tratamento do `tpAmb` dos demais documentos).

## 5. O que fica fora

- **O leiaute da NF-e Ouro** (grupo `infNFeOuro` vazio no pacote): **espera a próxima versão do pacote**.
- **As regras de validação, o serviço web, os eventos (cancelamento e outros), o cálculo do valor da operação, a tributação, o DANFE ou impresso, a distribuição para o adquirente e as tabelas de código**: **não vieram**.
- **A norma que cria a DAO e a NF-e Ouro**, quem está obrigado e desde quando: **não li**.
- **A emissão pelo ERP** (assinatura, transmissão): só depois de o manual e o serviço existirem; o ERP **guarda e confere**, como na NF-e ABI.

## 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q292-1** | Algum **cliente ou operação da Mlegate emite ou recebe DAO ou NF-e Ouro** (posto de compra de ouro, instituição financeira, mineradora, cooperativa de garimpeiros)? | **Respondida (versão 2, D-N802): «seguir com a recomendação».** Lida como **não**: o documento fica **como proposta guardada, sem consolidar** |
| **Q292-2** | Aprovar o desenho da seção 3 (7 entidades, 10 domínios e as alterações) **para o próximo «consolidar»**? | **Não vale mais** (a Q292-1 foi respondida como não); volta só se aparecer cliente ou operação com ouro |
| **Q292-3** (guardada, sem ação) | O identificador de 33 posições da DAO fica em **campo próprio** (`Identificador_Dao`) ou o `Chave_Acesso` vira um campo genérico de identificador? | Campo próprio, como o `Identificador_Dps` |
| **Q292-4** (guardada, sem ação) | O **código do modelo** da NF-e Ouro e da DAO nas tabelas do ERP: você tem a numeração oficial? | Esperar o manual; até lá, **código interno** do ERP (`Codigo_Interno`) |

**Material que preciso (sem bloqueio):** o **manual (MOC) e os anexos** da NF-e Ouro e da DAO, as **tabelas de código**, a **norma** que cria os documentos, o **serviço web** e os **eventos**, e a **próxima versão do pacote** com o leiaute da NF-e Ouro.

## 7. O que muda para o contador

**C379 (proposta; não escrita no documento 188, que fica para você autorizar):** qual é a **norma que obriga a DAO e a NF-e Ouro**, **quem está obrigado e desde quando**, e **como a DAO se liga ao IOF do código 402802 e ao município de origem do ouro** que o MIT já pede (`Codigo_Municipio_Ouro`)? **A leitura que fiz do esquema não responde a nenhuma das três.**

## 8. Decisões para registrar

**D-N801:** você escolheu o **formato** (documento de desenho). **D-N802:** você respondeu à **Q292-1** «seguir com a recomendação»; o documento fica **guardado como proposta, sem consolidar**, e as Q292-2 a Q292-4 não pedem ação. **Nada foi aplicado.**

## 9. O que foi aplicado

**Nada.** O dicionário segue na **revisão 73** (1.326 entidades, 15.692 campos, 3.983 chaves estrangeiras). A estimativa da seção 3 (**7 entidades e cerca de 108 campos**) **não foi medida** por programa.

## 10. Fontes e limites

**Fonte única:** o pacote `pacote-de-esquemas-xsd_nfeouro-snnfeouro_v1-00-01.zip` (cinco arquivos XSD, lidos inteiros). **Cruzei** com o dicionário (`Mov_Documento_Fiscal`, `Cad_Modelo_Documento_Fiscal`, `Mov_Nfeabi` e `Mov_Nfeabi_Parte`, `Mov_Mit_Debito`) e com a busca no projeto, que **não achou nada** sobre NF-e Ouro ou DAO.

**Limites:** **(1)** não li norma, manual, tabela, serviço web nem evento; **(2)** a NF-e Ouro não tem leiaute no pacote; **(3)** os «indícios» da seção 2 (base da NFS-e Nacional, ligação com o IOF) **são leitura minha**; **(4)** as descrições dos valores dos domínios são as do próprio esquema, **sem os códigos do manual**; **(5)** a contagem de campos é **estimada**, não auditada; **(6)** não consultei se já existe um **ambiente de homologação ou um site oficial** com o manual.
