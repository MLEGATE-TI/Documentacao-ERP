# MO-11 Motor de Apuração de PIS e Cofins e EFD-Contribuições (Bloco M, créditos, escrituração, contabilidade como origem, ISS fixo da SUP, subvenção para investimento e NT 13/2026): destino MO-11

*Mlegate · ERP · 07/12/2026 · versão 2*

*Versão 2 (07/12/2026): você respondeu à **Q-N11-1** com **«seguir com a orientação»** (D-N804). **Feito como recomendei:** a **P46-01** (qual tabela ou registro usa o COD_MOD 03 e se o 98 vale para F500, F550 e 1900) e a **P46-09** (blocos X, Y e W da ECF) **foram ao documento 188** (do contador) como **C380 e C381**, com contexto, pergunta e o que o ERP faz enquanto isso; a **P46-05** (páginas do catálogo do Integra Contador) e a **P46-06** (tabela de valores do ISS fixo da SUP) **entraram na seção 0 do documento 38** como material seu. **Resta com você só a Q-N11-2** (enviar à Receita a pergunta da Q226-3). **Nada foi aplicado ao dicionário.***

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e entreguei o **MO-11**, o próximo destino pelo tamanho do plano (documento 289). Ele reúne os **três documentos** do plano para este assunto, **inteiros e sem alteração**: **44** (a EFD-Contribuições a partir do Guia Prático v1.35), **46** (a contabilidade como origem de PIS e Cofins, o ISS fixo da SUP, o cadastro de modelos, os prazos, o recibo e a subvenção para investimento) e **226** (a conferência das fontes oficiais e a NT 13/2026). **As decisões dos três já estão no dicionário** (seção 3.2); o que resta com você é pouco (seção 4). **Nada foi aplicado ao dicionário** (revisão 73) e os documentos de origem **não mudaram**.*

*Este destino tem **1 volume**: as seções 1 a 5 e o texto inteiro dos **3 documentos** (cerca de 127 KB das origens, abaixo do limite de 300 KB por volume, Q289-9).*

# 1. Resumo

É o **motor que apura PIS e Cofins e escritura a EFD-Contribuições**: do item da nota e do lançamento contábil ao resultado do período (Bloco M), aos créditos e saldos (Blocos F e 1) e ao arquivo assinado, com versão, recibo e retificação. Dos três documentos: **(1)** o **Guia Prático v1.35** lido **registro por registro** (203 registros e 1.712 campos), com **35 entidades novas** em duas ondas, 62 campos novos em entidades existentes e 19 domínios (44); **(2)** a **contabilidade como origem** das receitas financeiras, outras receitas, créditos sem nota e ajustes de base, mais o **ISS fixo trimestral da sociedade uniprofissional**, o **cadastro de modelos de documento**, o **calendário de prazos**, o **recibo e o hash** das escriturações, a contingência do Integra Contador e a **subvenção para investimento** da Lei 14.789/2023 (46); e **(3)** a **conferência das fontes oficiais** (limite da CSLL no presumido, fim da EFD-Contribuições, kW na nota) e a **NT 13/2026**, que mantém a EFD-Contribuições em 2027 para cinco finalidades (226). **Os três documentos são de outubro e novembro de 2026.**

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 20 (apuração de PIS e Cofins): **parcial, 80%** (desenho 90, regras 80, código 70), e **motor** nº 27 (EFD-Contribuições): **parcial, 75%** (desenho 85, regras 75, código 60), segundo o documento 246. As pendências que o 246 traz são a **linha de retenção do documento 209** (espera o código de receita, C278) para o nº 20 e a **Q226-3** e o **anexo da NT 13/2026** para o nº 27. Os percentuais **não foram recalculados** por esta reunião |
| **Origens** | **3 documentos inteiros**: 44, 46 e 226 (cerca de 127 KB). **O documento 43** (as 86 tabelas do SPED) **não é daqui**: está no MO-07 |
| **No dicionário** | **Aplicado.** O 44 e o 46 entraram na **revisão 3** e em revisões seguintes (seção 3.2); o 226 entrou na **revisão 49** (D-N603). A seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao motor** | **40**, com **508 campos** e **163 chaves estrangeiras** (medido na revisão 73; seção 3.1). Mais **o que fica de fora** da contagem, de outros destinos (3.1) |
| **Perguntas em aberto para você** | A **Q-N11-2** (a pergunta da Q226-3 à Receita: você envia?), seção 4. A **Q-N11-1** (as dúvidas do documento 46 que não estavam no 38 nem no 188) foi **respondida** em 07/12/2026 (D-N804). As decisões dos três documentos foram **todas respondidas** (D-N83 a D-N105 pelas recomendações; D-N600 para o 226) |
| **Perguntas à equipe** | As dúvidas Q-C-1, Q-C-2, Q-F-2 e outras do documento 44, seção 12, que são **do contador** e estão no 188 (seção 4) |
| **Perguntas para o contador** | Só no documento 188: as **C380 e C381** (P46-01 e P46-09, novas, D-N804), as **Q-0A9-1 a 3**, **Q-F-2 a 5**, **Q-M-2 e Q-M-3**, **Q-1-2 e Q-1-7**, **Q-C-1 e Q-C-2**, **Q-DIP-3, 13 e 18** (documento 44), **P46-03, 04, 07, 08, 10 e 11** (documento 46) e a **C361** (documento 226: o código 7 da tabela de descrição do estoque) |
| **Decisões** | Documento 14: **D-N83 a D-N94** (44), **D-N96 a D-N105** (46), **D-N593 e D-N600** (226; aplicadas em **D-N603**) e **D-N140** (o dono único da escrituração) |
| **O que não está pronto** | O **Guia Prático atualizado para 2027** (o lido é de 06/2021); o **anexo da NT 13/2026** (a tabela de descrição do estoque, com 10 códigos provisórios); as **seis entidades de onda 2** (Bloco I, comunicação sem nota, cooperativa no F600, crédito imobiliário por unidade, sucessão), **que não existem**; a **tabela de valores do ISS fixo da SUP**; as **cargas** (tabelas e linhas de prazo e de gatilho); e **toda a geração do arquivo** (o dicionário tem a estrutura) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo, das regras, das decisões e das perguntas (li os três documentos **inteiros**, mas **sem conferir linha a linha** as tabelas de campos e de domínios). **Vale o texto das origens** (volume) e, onde houve resposta sua depois, o documento 14.*

## 2.1 O princípio: o arquivo é gerado, não digitado

Nada é digitado para a EFD-Contribuições. Os cadastros têm vigência e são lidos na data final do período; **todo valor de PIS e Cofins sai de `Mov_Apuracao_Tributo_Item`** (uma linha por tributo, e o arquivo junta PIS e Cofins pelo mesmo item); as consolidações (C180, C190, C400, C490, C860 e parecidas) são **agrupamentos**; e **só o que decide algo no período** (rateio, opção de uso do crédito, ajuste, saldo) é gravado e **congelado no fechamento**. O Guia tem **203 registros e 1.712 campos**: **344** já cobertos pelo dicionário, **577** derivados do que o ERP já grava, **244** que existem só no arquivo (REG, contadores, totais), **27** que já tinham lugar numa proposta, **125** que pediam campo novo em entidade existente e **395** que pediam entidade nova (44, seções 1 e 4).

## 2.2 Período, arquivo e retificação (documentos 44 e 46)

**`Mov_Efd_Contribuicoes_Periodo`** guarda o **retrato mensal** (receita por classe do 0111, receita para a CPRB do 0145, mês sem dados do 0120) e o **estado da geração contábil**; **`Mov_Escrituracao_Arquivo`** é o **dono único de versão, status e fechamento** de toda escrituração, e **um período pode ter vários arquivos** (D-N83, D-N94 e a D-N140, que fixou o arquivo como dono). Fechado, **nada muda**: nem o 0111, o 0145 e o 0900, nem as linhas do Bloco M; **retificar cria a versão seguinte** e marca a anterior como substituída, o que reproduz o valor original dentro dos 5 anos de decadência. O **recibo e o hash** ganham 5 campos para a retificação funcionar (a retificadora nasce com o recibo e o hash do arquivo aceito mais recente; **arquivo transmitido sem recibo não pode ser substituído**), e a **DES-IF segue só por arquivo** (46, seção 8). **Os registros extemporâneos** (1101, 1102, 1200, 1210, 1220, 1501, 1502, 1600, 1610 e 1620) **não são gerados**: o PVA os recusa desde 08/2013, e o esquecido se corrige por retificação (D-N87).

## 2.3 O critério de escrituração e a classe da receita (documento 44)

O roteiro do lucro presumido mostra que a opção **por caixa gera F500 e F525**, a **competência consolidada gera F550**, e só a opção **detalhada** gera os Blocos A, C, D e F por documento. Por isso o **critério de escrituração** (`Criterio_Escrituracao_Cumulativo`) e o **método de apropriação do crédito** ficam no **perfil fiscal, com vigência**, e o gerador os consulta. A **classe da receita** (tributada, não tributada, exportação, cumulativa; receita bruta ou não) **sai do Motor de Regras**, é gravada no item na apuração e fica imutável após o fechamento (D-N88); o Guia dá conceitos e **não uma tabela**, e a carga inicial é provisória até o contador validar (Q-0A9-1).

## 2.4 O Bloco M, numa estrutura só para PIS e Cofins (documento 44)

M100/M500, M200/M600, M210/M610 e os demais pares são idênticos; **um campo `ID_Imposto`** evita duplicar nove tabelas e repetir as regras de fechamento (D-N84). São **9 entidades** `Mov_Apuracao_Pis_Cofins*`: o resultado por tributo (M200 e M600), a contribuição por código, o crédito do período e sua base, o ajuste (de crédito, de base e de contribuição, num só lugar, **com o 1050 como agrupamento** e a parcela por CST em filha), o detalhe do ajuste, o débito (ligado ao MIT, à DCTFWeb e ao DARF) e o diferimento. **Regras de fechamento, não de digitação:** a soma dos ajustes é igual ao total do registro pai; a soma de M105 é igual à base de M100; a soma dos débitos é igual ao total a recolher; o saldo transportado é igual aos créditos menos as aplicações. O **processo referenciado** é **uma entidade genérica** (`Mov_Apuracao_Processo_Referenciado`, contada no MO-10) mais `Mov_Processo_Efeito_Tributario` para o 1010, 1011, 1020 e 1809, **sem `ID_Processo` nos itens** (D-N85).

## 2.5 Créditos, saldos e retenções (documento 44)

`Mov_Credito_Fiscal` ganha **8 campos e 3 valores de origem** (competência da operação, tipo de crédito, origem do crédito, cedente e ato societário da sucessão, titular do crédito manual). **O crédito de PIS e Cofins nasce na competência da operação**, e não na liquidação; a regra da liquidação **continua para CBS e IBS** (D-N86; **o contador confirma**: Q-F-3 e Q-1-2). Os **saldos são fórmula sobre todos os períodos** (regra do documento 10: saldo nunca é armazenado). A retenção na fonte é consumida em `Mov_Titulo_Retencao_Aplicacao` (1300 e 1700); a retenção agregada do código 5952 (CSLL, Cofins e PIS) precisa abrir **PIS e Cofins separados** (Q-F-5 e Q-1-7). A **exclusão do ICMS da base** não é ajuste: é a `Base_Calculo_Efetiva` de cada item, regra do Motor com vigência ligada ao processo.

## 2.6 A contabilidade como origem de base de PIS e Cofins (documento 46)

Registros da EFD nascem da contabilidade (F100, M110/M510, Bloco I). **O tributo não é calculado fora do Motor de Regras**: o **mapa de conta para papel na EFD** (`Cad_Conta_Contabil_Papel_Efd`: receita financeira, outra receita, crédito sem nota, ajuste de base e de crédito) diz só **o que a conta é** e **como o valor é lido do lançamento**; CST, alíquota, base do crédito e natureza da receita vêm do Motor, pelo critério conta contábil combinado com o regime. **Quatro entidades**: o mapa, a **execução da geração** (com o maior saldo contábil lido, que denuncia a reabertura), a **ponte do registro fiscal aos lançamentos** e a **conciliação por conta** gravada no fechamento. **Regeração** cria a execução seguinte e **preserva os ajustes manuais** pela chave; **contabilidade reaberta marca a geração como `desatualizada` e bloqueia o congelamento** do período até regerar ou justificar. **O regime não é fixo**: a premissa do documento 10 (receita financeira sempre cumulativa e sem crédito) sai do código e vira parâmetro por regime e vigência; **o rendimento de aplicação deixa de usar `evento_conta_financeira` e passa a `operacao_fiscal_diversa`**, para não contar duas vezes (D-N99 a D-N102).

## 2.7 ISS fixo da SUP, modelos, prazos e contingência (documento 46)

**ISS fixo da sociedade uniprofissional (São Paulo).** Trimestral (10/04, 10/07, 10/10 e 10/01); o valor depende do **código do serviço, da faixa de receita e da quantidade de profissionais habilitados**; guia no DUC; declaração **D-SUP** de 27/07 a 30/12/2026. O regime de ISS é **da empresa num município**, com vigência (**5 entidades**: regime, profissional habilitado, tabela de valores, apuração trimestral e linhas por profissional; **quatro delas estão contadas no MO-06**). O ISS fixo **não entra** na apuração por nota. **Cadastro de modelos:** `Cad_Modelo_Documento_Fiscal` (MO-07) e **`Cad_Modelo_Documento_Fiscal_Codigo`**, o código de cada obrigação como parâmetro por modelo ou por tipo de modelo, com vigência; **o 03 da nota de serviço entrou provisório, «informado por Alberto»** (a tabela 4.1.1 do projeto não o traz). **Prazos:** reaproveitam `Cad_Regra_Vencimento` e `Cad_Obrigacao_Prazo_Entrega` e criam só **`Mov_Obrigacao_Prazo_Empresa`** (situação por empresa); **o cálculo lê a decisão, não o prazo**. **Integra Contador:** relatório de conferência antes do envio e de digitação na falha, com `aguardando_manual` após o limite de tentativas.

## 2.8 Subvenção para investimento, Lei 14.789/2023 (documento 46)

Aplica-se à Mlegate (resposta sua de 12/10/2026). **Duas entidades**: o **ato concessivo e a habilitação** (`Cad_Subvencao_Investimento`) e a **apuração do crédito por período** (`Mov_Subvencao_Investimento_Periodo`), mais a origem `subvencao_investimento` em `Mov_Credito_Fiscal` e linhas no LALUR. **Regras:** só **lucro real** com habilitação deferida; **receita reconhecida antes do protocolo não entra na base**; a compensação segue por `Mov_Credito_Fiscal_Aplicacao` e `Mov_Perdcomp`. **Fonte secundária** (Econet): IN RFB 2.170 e alíquota de 25%, **a conferir pelo contador** (P46-10 e P46-11).

## 2.9 A conferência das fontes oficiais e a NT 13/2026 (documento 226)

**C21:** a MP 1.303/2025 perdeu a eficácia em 08/10/2025; o **limite de R$ 5 milhões** do presumido vem da **LC 224/2025, art. 4º, § 5º** (R$ 1,25 milhão por trimestre e **R$ 3,75 milhões para a CSLL em 2026**); as linhas de `Cad_Presuncao_Acrescimo` (MO-09) passaram a `validado`. **C25:** a EFD-Contribuições **não deixa de existir**: a **NT 011/2026** e a **NT 13/2026** não fixam data de fim, e a EFD **continua em 2027 para cinco finalidades** (regime de caixa, saldos credores de 31/12/2026, créditos presumidos do imobilizado F120 e F130, estoque de abertura F150 e a consolidação no 1980). **C258:** o grupo de veículo da NF-e só tem a potência **em CV**; o kW continua vindo da ficha (nenhuma mudança). **NT 13/2026:** o **F150 de 2027 é o estoque de abertura da CBS** (`Mov_Estoque_Abertura_Cbs`, contado no MO-08) com CST de 50 a 56 e descrição pela tabela nova; **F159** (processo do F150); **1950 e 1959** (validação cruzada com as EFD anteriores: `Mov_Escrituracao_Arquivo_Validacao` e cálculo sobre `Mov_Credito_Fiscal`); **1980** é geração. O contador disse que a EFD «a princípio deixa de existir»: **a Receita diz que não**, e a resposta dele fica registrada ao lado.

## 2.10 Regras que valem para o motor inteiro

1. **Fechado, nada muda; retificar cria versão** (2.2). Isso vale **mesmo depois que PIS e Cofins forem substituídos** por CBS e IBS, até o fim da decadência de cada competência.
2. **Parâmetro com vigência, sem valor fixo no código**; o que o contador não validou entra **provisório** (`Situacao_Dado`).
3. **Tributo só no Motor de Regras**: o mapa de conta e o gerador **não calculam** (2.6).
4. **A geração do arquivo fica atrás de `Cad_Obrigacao_Acessoria` (vigência)** e a retificação atrás da decadência; **nada é desligado por data fixa** (Q-M-1).
5. **O Guia lido é de 2021.** O que mudou depois (NFCom 62 nos D500 e D600, motivos 101 a 103 do 0120, CNPJ alfanumérico, leiaute 006, códigos 10 a 12 de ajuste, 1950, 1959, F159, 1980) está marcado «depende da versão atual do Guia» e **não foi tratado como regra**.

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades **que os três documentos criam ou alteram e que não foram contadas em outro destino**. **Fora da contagem:** as entidades que os documentos citam **e que já foram contadas em outro destino**: no **MO-06**, as quatro do ISS fixo da SUP (`Cad_Empresa_Regime_Iss`, `Cad_Iss_Fixo_Tabela`, `Mov_Iss_Fixo_Apuracao` e `Mov_Iss_Fixo_Apuracao_Profissional`); no **MO-08**, o estoque de abertura da CBS (`Mov_Estoque_Abertura_Cbs` e `Mov_Estoque_Abertura_Cbs_Item`, onde moram os campos da NT 13/2026; a `Mov_Estoque_Abertura_Cbs_Estorno` também consta lá); no **MO-10**, `Mov_Apuracao_Processo_Referenciado`, `Cad_Informacao_Complementar_Fiscal`, `Mov_Nota_Fiscal_Utilidade`, `Cad_Equipamento_Fiscal`, `Mov_Ecf_Reducao_Z` e `Mov_Ecf_Reducao_Z_Tributo`; no **MO-07**, as tabelas de PIS e Cofins (`Cad_Natureza_Receita_Pis_Cofins*`, `Cad_Ajuste_Base_Pis_Cofins`, `Cad_Receita_Deducao_Pis_Cofins*`, `Cad_CFOP_Uso_Efd_Contribuicoes`, `Cad_Cprb_Atividade`), o cadastro de modelos (`Cad_Modelo_Documento_Fiscal`), `Cad_Obrigacao_Prazo_Entrega`, `Cad_Regra_Vencimento` e `Cad_Obrigacao_Acessoria`; no **MO-09**, `Mov_Apuracao_Irpj_Csll`, `Cad_Presuncao_Acrescimo`, `Mov_Perdcomp` e o LALUR (`Cad_Lalur_Conta_Parte_B`, `Mov_Lalur_Lancamento_Parte_A` e `Mov_Lalur_Parte_B_Movimento`); e as de uso comum (`Cad_Empresa`, `Cad_Empresa_Perfil_Fiscal`, `Cad_Filial_Perfil_Fiscal`, `Cad_Participante`, `Cad_Conta_Contabil`, `Cad_Documento`, `Cad_Processo`, `Cad_Aliquota`, `Cad_Ativo_Imobilizado`, as notas fiscais e seus itens, `Mov_Apuracao_Tributo_Item`, `Mov_Titulo_Retencao`, `Mov_Lancamento` e `Mov_Saldo_Contabil`). Os campos que os documentos acrescentam a elas **não estão no total**

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Período, arquivo, opção e prazo da escrituração | 8 | 104 | 26 |
| B. Apuração do período (Bloco M) e processos, retenções e deduções (Bloco 1 e F) | 14 | 172 | 55 |
| C. Créditos e estoque de abertura | 6 | 93 | 40 |
| D. Origem na contabilidade, operações sem nota e CPRB | 8 | 82 | 24 |
| E. Código do modelo na obrigação e subvenção para investimento | 4 | 57 | 18 |
| **Total** | **40** | **508** | **163** |

**Entidades por grupo.** **A.** `Mov_Efd_Contribuicoes_Periodo`, `Mov_Efd_Contribuicoes_Periodo_Bloco`, `Mov_Escrituracao_Arquivo`, `Mov_Escrituracao_Arquivo_Validacao`, `Cad_Efd_Contribuicoes_Opcao_Escrituracao`, `Mov_Obrigacao_Prazo_Empresa`, `Cad_Obrigacao_Guarda_Arquivo`, `Cad_Participante_Telefone`. **B.** `Mov_Apuracao_Pis_Cofins`, `Mov_Apuracao_Pis_Cofins_Item`, `Mov_Apuracao_Pis_Cofins_Credito`, `Mov_Apuracao_Pis_Cofins_Credito_Base`, `Mov_Apuracao_Pis_Cofins_Ajuste`, `Mov_Apuracao_Pis_Cofins_Ajuste_Cst`, `Mov_Apuracao_Pis_Cofins_Ajuste_Detalhe`, `Mov_Apuracao_Pis_Cofins_Debito`, `Mov_Apuracao_Pis_Cofins_Diferimento`, `Mov_Processo_Efeito_Tributario`, `Mov_Apuracao_Tributo_Item_Decisao`, `Mov_Titulo_Retencao_Aplicacao`, `Mov_Deducao_Contribuicao_Diversa`, `Mov_Cprb_Estabelecimento_Periodo`. **C.** `Mov_Credito_Fiscal`, `Mov_Credito_Fiscal_Aplicacao`, `Mov_Credito_Fiscal_Parcela`, `Mov_Credito_Estoque_Abertura`, `Cad_Tipo_Credito_Pis_Cofins_Utilizacao`, `Cad_Ativo_Direito_Credito_Pis_Cofins`. **D.** `Cad_Conta_Contabil_Papel_Efd`, `Mov_Efd_Geracao_Contabil`, `Mov_Efd_Origem_Contabil`, `Mov_Efd_Conciliacao_Contabil`, `Mov_Operacao_Fiscal_Diversa`, `Mov_Nota_Fiscal_Informacao_Complementar`, `Mov_Reinf_Cprb_Apuracao`, `Mov_Reinf_Cprb_Ajuste`. **E.** `Cad_Empresa_Profissional_Habilitado`, `Cad_Modelo_Documento_Fiscal_Codigo`, `Cad_Subvencao_Investimento`, `Mov_Subvencao_Investimento_Periodo`.

**Entidades compartilhadas, contadas por inteiro:** `Mov_Credito_Fiscal`, `Mov_Credito_Fiscal_Aplicacao` e `Mov_Credito_Fiscal_Parcela` (o crédito de PIS e Cofins daqui e o de CBS e IBS do MO-08), `Mov_Escrituracao_Arquivo` (o arquivo de **todas** as escriturações SPED: EFD ICMS/IPI, ECD, ECF, DIMOB, DeSTDA e DES-IF; **este motor responde pelo uso dele na EFD-Contribuições, pelo recibo e pelo hash**) e `Cad_Obrigacao_Guarda_Arquivo`.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| Os 3 documentos 44 a 46: **35 entidades do Guia** (29 na revisão 3 e 6 na onda 2), 62 campos novos, 19 domínios; a ECF, o SAT-CF-e e o MFE subiram à onda 1 (44) | **3** (12/10/2026; **543 para 829 entidades**) | D-N83 a D-N92 (como recomendado), D-N93 (ECF, SAT e MFE) e D-N94 (período e arquivo) |
| Contabilidade como origem, SUP e ISS fixo, cadastro de modelos, prazos, recibo e hash, subvenção (46) | **3** e seguintes (**14 entidades** do documento 46) | D-N96 a D-N105 |
| Dono único da escrituração: `Mov_Escrituracao_Arquivo` (e `Mov_Efd_Contribuicoes_Periodo` só como retrato) | **posterior à 3** | D-N140 |
| NT 13/2026: domínio `descricao_estoque_abertura_cbs` (10 códigos provisórios), `ID_Descricao_Estoque`, `ID_Cst_Pis` e `ID_Cst_Cofins` no item do estoque, `estoque_abertura_cbs` em `Origem_Tipo`, **`Mov_Escrituracao_Arquivo_Validacao`**, EFD sem data de fim e linhas de gatilho, fundamento legal da CSLL (226) | **49** (documentos 226, 229, 232 e 233) | D-N593, D-N600, D-N603 |

*Leitura minha:* a coluna das revisões vem do registro das consolidações no documento 14; **conferi no dicionário** que existem hoje as entidades dos três documentos (as **40** da tabela acima e as outras citadas) **e os três campos do item do estoque** (`ID_Descricao_Estoque`, `ID_Cst_Pis`, `ID_Cst_Cofins`) **e as seis colunas de `Mov_Escrituracao_Arquivo_Validacao`**. **Não conferi campo a campo** os 62 campos novos nem os 19 domínios do documento 44, nem a revisão exata em que cada uma das entidades do 46 entrou.

## 3.3 O que não está no dicionário

- **As seis entidades de onda 2** do documento 44 (nicho, só com cliente): `Mov_Receita_Comunicacao_Complementar`, `Cad_Conta_Contabil_Receita_Deducao_Efd`, `Mov_Receita_Deducao_Setorial` (Bloco I), `Mov_Evento_Sucessao_Empresarial`, `Mov_Credito_Imobiliario_Unidade` e `Mov_Contribuicao_Cooperativa_Recolhida`. **Não achei nenhuma pelo nome**; ficam desenhadas e **esperam o primeiro cliente** (D-N89). A Q-E (cooperativas) está no MO-08.
- **`Mov_Ajuste_Base_Pis_Cofins`** e a filha do Bloco 1: **caíram** na D-N84 (o 1050 é agrupamento de `Mov_Apuracao_Pis_Cofins_Ajuste`). **`Cad_Lalur_Tabela_Dinamica`**, que o documento 46 cita como existente, **não achei com esse nome**: o dicionário tem `Cad_Lalur_Conta_Parte_B`, `Mov_Lalur_Lancamento_Parte_A` e `Mov_Lalur_Parte_B_Movimento` (MO-09).
- **O Guia Prático atualizado para 2027** e **o anexo da NT 13/2026** (a tabela de descrição do estoque): **não vieram**. Os **10 códigos** do domínio são **provisórios** e **só o 7 tem texto** (e a nota se contradiz: motocicletas ou máquinas agrícolas; **C361**, no 188).
- **A tabela de valores do ISS fixo da SUP** (São Paulo, desde 2004, reajustada por IPCA, P46-06): **sem carga**. **A subvenção:** parâmetros de prazo, de compensação e as linhas do LALUR **vazios** até o contador responder (P46-10 e P46-11); **não há subvenção cadastrada** (P46-12).
- **Os dados em si:** as cargas das tabelas, do domínio da NT 13/2026 e das linhas de prazo e de gatilho **são arquivos**; **a carga não foi executada num banco**.
- **A geração do arquivo, o Motor de Regras para a classe da receita e a conciliação:** **o dicionário guarda a estrutura**; o **código não existe** (o 246 dá 60% de código para o motor nº 27).
- **Blocos X, Y e W da ECF** (documento 46, P46-09): sem resposta, **fora da revisão 3**; o assunto é do **MO-09**.
- **O tipo de documento do Reinf (R-2010) da NFTS e da NFS-e** (P46-02): **encerrada** na D-N239 (o R-2010 **não tem tipo de documento**, leiaute 2.1.2b e XSD de 23/09/2026; não existe linha do Reinf em `Cad_Modelo_Documento_Fiscal_Codigo`).

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você:**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q-N11-1** (respondida: «seguir com a orientação», 07/12/2026, D-N804) | As dúvidas do documento 46 que não estavam no 38 nem no 188: **P46-01** (COD_MOD 03 e 98), **P46-05** (páginas do catálogo do Integra Contador), **P46-06** (tabela do ISS fixo da SUP) e **P46-09** (blocos X, Y e W da ECF) | **Feito:** a P46-01 e a P46-09 estão no 188 como **C380 e C381**; a P46-05 e a P46-06 estão na seção 0 do 38 como material seu |
| **Q-N11-2** (a Q226-3 já está no 38) | **Você envia a pergunta à Receita** (Fale Conosco)? «Na EFD-Contribuições de 2027, os registros 1950 e 1959 são preenchidos pelo PGE; um arquivo gerado por sistema fora do PGE deve gravá-los, ou o PGE os insere na importação?» | **Sim, sem pressa**: só decide se a geração bloqueia (hoje o ERP guarda o dado e **não bloqueia**) |

**Da carga e dos materiais (sem bloqueio):**

| Nº | Pergunta ou material | Recomendação |
|---|---|---|
| **P46-12** (já no 38) | **A Mlegate tem subvenção para investimento concedida hoje?** Qual ente, ato e empreendimento? | Sem cadastro inicial até você responder |
| **NT 13/2026** (já no 38) | O **anexo** com a tabela de descrição do estoque | Só completa as descrições dos 10 códigos |
| **Guia 2027** | O **Guia Prático da EFD-Contribuições atualizado** (com as notas posteriores a 2021) | Fecha as dúvidas «depende da versão atual do Guia» (44, seção 12); **nada trava** |
| **Linha de retenção do 209** | O **código de receita** (C278) | Espera o contador |

**Com a equipe e o contador (sem bloqueio; só no 188):** as dúvidas da seção 12 do documento 44 e as da seção 11 do 46 que são do contador: **Q-0A9-1 a 3** (classificação da receita, AVP no 0145, critério de escrituração), **Q-C-1 e Q-C-2** (chave nas notas sem chave; escrituração individualizada ou consolidada), **Q-F-2 a 5** (rateio da baixa no caixa, competência do crédito, imobiliário, retenção agregada), **Q-M-2 e Q-M-3** (rateio por tipo de crédito, débito do M205), **Q-1-2 e Q-1-7**, **Q-DIP-3, 13 e 18**, **P46-03, 04, 07, 08, 10 e 11** e a **C361**.

# 5. Fontes e limites

**Fontes:** os três documentos (44, 46 e 226), que por sua vez se apoiam no **Guia Prático v1.35** (06/2021), no roteiro do lucro presumido (2013), nas tabelas do Portal do SPED, na **NT 011/2026** e na **NT 13/2026** da EFD-Contribuições, nas perguntas e respostas da Receita, no Ato Declaratório nº 67/2025 e numa página da Prefeitura de São Paulo sobre o ISS das SUP. **Limites que os próprios documentos declaram:** o Guia é de 2021; **as notas técnicas foram lidas em texto extraído por programa, com colunas de tamanho truncadas** (conferir tamanho e decimais no PDF antes de gerar o leiaute); as **datas das duas notas técnicas vêm de sites de notícias**; a **fonte da subvenção é secundária**; o texto da LC 214 não foi lido nesse documento; **as propostas não foram validadas pelo contador**. **Limites desta reunião:** (1) o resumo da seção 2 é meu e **não substitui as origens**; (2) a lista de entidades parte dos nomes citados e **pode estar incompleta**; (3) **não conferi o 188 linha a linha** (só procurei os números das dúvidas) nem o 14 para cada pendência do documento 46; (4) os percentuais do 246 **não foram recalculados**; (5) **os três documentos foram copiados sem alteração**: o 44 e o 46 vieram da cópia do repositório (`Documentacao-ERP\documentos`) e o 226 da pasta de documentos, com final de linha do Windows (normalizado). **Achado:** o 44 e o 46 trazem no topo e em várias tabelas o texto da **época** (por exemplo «543 entidades», «onda 2: 9 entidades» e «Posso consolidar?»); **valem as decisões e as respostas posteriores no documento 14**.

# Origem: documento 44

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## EFD-Contribuições a partir do Guia Prático v1.35 — Documento 44

*Leitura do Guia Prático da EFD-Contribuições (versão 1.35, de 18/06/2021), do roteiro do lucro presumido e de 36 tabelas do Portal do SPED contra o dicionário e os documentos 10, 14, 32, 33, 34, 36, 37, 38, 39, 40, 41, 42 e 43. Registro por registro e campo por campo. Propostas de desenho; nada foi alterado no dicionário.*

Mlegate · Alberto Beyeler · Outubro de 2026

*Revisão de 18/10/2026: ECF, SAT-CF-e e MFE (`Cad_Equipamento_Fiscal`, `Mov_Ecf_Reducao_Z` e `Mov_Ecf_Reducao_Z_Tributo`) passam da onda 2 para a onda 1, como a D-N93 aplicou na revisão 3 do dicionário. Ficam 29 entidades na revisão 3 e 6 na onda 2. Nenhum conteúdo do dicionário muda: o texto deste documento é que estava atrasado.*

## 1. Resumo

O Guia tem **203 registros e 1.712 campos**. distribuídos em seis grupos de blocos (0. A e 9; C; D. I e P; F; M; 1). Classifiquei cada campo em seis classes: 344 já estão cobertos pelo dicionário. 577 são derivados do que o ERP já grava (nota. item. título. ativo. apuração). 244 existem só no arquivo (REG. contadores. totais). 27 já têm lugar numa proposta dos documentos 33 a 43. 125 pedem campo novo em entidade existente e 395 pedem entidade nova.

A conclusão é a que o desenho já previa: **o arquivo é gerado, não digitado**. A maior parte dos Blocos A, C e D sai de `Mov_Nota_Fiscal_Saida`, `Mov_Nota_Fiscal_Entrada` e seus itens, e todo valor de PIS e Cofins sai de `Mov_Apuracao_Tributo_Item`; as consolidações (C180, C190, C400, C490, C860 e parecidas) são agrupamentos. O que falta é pouco e concentrado: o **resultado do período** (Bloco M), o **controle de créditos, retenções e processos** que atravessa períodos (Bloco 1 e partes do F) e os dados que não existem em nenhum outro lugar do ERP (operações diversas do F100, ativo do F120, estoque de abertura, equipamentos fiscais, Bloco I).

Cada bloco foi analisado separadamente e as propostas se sobrepunham. Consolidei tudo antes de escrever: das 36 entidades que as seis análises propuseram restaram **35** (duas do Bloco 1 foram absorvidas pelo Bloco M e uma filha por CST foi acrescentada), das quais **29 entram na revisão 3 e 6 ficam na onda 2** (nicho, só com cliente; as três do varejo legado, ECF, SAT-CF-e e MFE, subiram para a revisão 3 pela D-N93). Há ainda **62 linhas de campo novo** em entidades existentes (57 na onda 1), **19 domínios novos** e 5 ampliações de domínio.

Seis achados pesam mais que o resto:

1. **O Bloco M precisa de uma estrutura só para PIS e Cofins.** M100/M500, M200/M600, M210/M610 e os demais pares são idênticos; um campo `ID_Imposto` evita duplicar nove tabelas e repetir as regras de fechamento. Em 2027, a mesma estrutura serve para retificar períodos antigos.
2. **Versão, status e fechamento têm um dono só:** `Mov_Efd_Contribuicoes_Periodo`. Antes, três análises propunham o seu próprio controle de versão (período, Bloco M e CPRB). Fechada a escrituração, nada muda; retificar cria a versão seguinte e marca a anterior como substituída. É o que permite reproduzir o valor original dentro dos 5 anos de decadência.
3. **O critério de escrituração decide quais registros nascem.** O roteiro do lucro presumido de 2013 mostra que a opção por caixa gera F500 e F525, a competência consolidada gera F550, e só a opção "detalhada" (valor 9 do Guia de 2021) gera os Blocos A, C, D e F por documento. Por isso `Criterio_Escrituracao_Cumulativo` fica no perfil fiscal, com vigência, e o gerador o consulta.
4. **Os registros extemporâneos (1101, 1102, 1200, 1210, 1220, 1501, 1502, 1600, 1610 e 1620) não devem ser gerados.** O próprio Guia diz que o PVA os recusa para períodos a partir de 08/2013, porque desde a IN RFB 1.387/2013 se retifica a escrituração do período. A proposta é gerar só a retificadora; o mapeamento fica para importar histórico.
5. **O Guia é de 2021.** Conferi o que a tabela oficial mais nova já mostra ser posterior a ele: NFCom (modelo 62) nos D500 e D600, motivos 101 a 103 do 0120 (Perse), CNPJ alfanumérico, leiaute 006 do arquivo, códigos 10 a 12 de ajuste (2026) e três tabelas de 09/2026. **Falta a versão atual do Guia** (seção 12).
6. **As tabelas do Portal corrigem o documento 43 em 20 pontos.** O mais importante: `COD_DETALHAM` é o detalhamento da CPRB (Tabela 5.1.2), não do ajuste de base; as colunas P e R de `OUTROS_ALIQ_DIFER` são contribuição e crédito, não cumulativo e não cumulativo; e três tabelas do Portal (4.3.11, 4.3.13 e 4.3.16) estão à frente dos arquivos que o documento 43 tomou como fonte vigente.

Proponho 10 decisões, **D-N83 a D-N92**, na seção 13. As revisões dos documentos 40 (NFCom), 41 (NFS-e) e 43 (tabelas) seguem nos próprios documentos.

## 2. Fontes lidas

| Fonte | O que é | Uso |
|---|---|---|
| Guia Prático da EFD-Contribuições, versão 1.35 | 18/06/2021, 433 páginas. Leiaute dos 203 registros, regras de preenchimento e as tabelas externas 4.x, 5.x e 7.x | Base do documento: lido registro por registro, com os campos, os tamanhos, a obrigatoriedade e as observações |
| Roteiro de escrituração do lucro presumido (`contr.pdf`) | PVA 2.04, 2013. Passo a passo da escrituração de PJ no regime cumulativo | Mostra o que cada opção do 0110 gera; resolve a leitura do critério de escrituração (seção 3) |
| Tabelas 4.3.3 a 4.3.18, 5.1.1 e 7.1.1 a 7.1.4 | 19 documentos .doc e 17 planilhas do Portal do SPED | Conferência contra os 86 arquivos do documento 43 (seção 10) |
| CFOP × operações geradoras de créditos | Planilha "Tabela I": 89 CFOP em 5 grupos | Confirma `CFOP_CREDITO` (idêntico) e esclarece `CFOP_DEVOLUCAO_VENDA` |
| Correlação DACON × EFD-Contribuições | Linhas das fichas do DACON e os registros da EFD que as substituem | Só serve à migração de histórico do DACON; não cria entidade (seção 10) |
| Dicionário (543 entidades) e documentos 10, 14, 32 a 43 | Modelo atual e propostas pendentes | Conferência de cada nome de entidade e de campo citado |

**Limite da leitura.** O Guia é de 06/2021. O que mudou depois dele aparece como "depende da versão atual do Guia" (seção 12) e não foi tratado como regra. As tabelas do Portal de 09/2026 sustentam parte dessas mudanças, mas só as tabelas, não o texto dos registros.

## 3. O que o Guia pede e como o ERP responde

A regra de leitura é a mesma do dicionário: nada é digitado para o arquivo. Cadastros têm vigência e são lidos na data final do período; valores de tributo vêm de `Mov_Apuracao_Tributo_Item`, uma linha por tributo, e o arquivo junta PIS e Cofins pelo mesmo item; consolidações são agrupamentos; e só o que decide algo no período (rateio, opção de uso do crédito, ajuste, saldo) é gravado e congelado no fechamento. Por bloco:

**Blocos 0, A e 9** (33 registros, 207 campos). O Bloco 0 é quase todo cadastro já existente, gerado só para o que o arquivo cita (empresa, estabelecimentos, participantes, itens, unidades, plano de contas, centros de custo). O Bloco A nasce da NFS-e, que o ERP emite e recebe (docs 33, 35 e 41); a NFS-e emitida pelo próprio tomador conta como serviço contratado. O Bloco 9 é contagem. O que não existe: o retrato mensal (receita por classe do 0111, receita da CPRB do 0145, parcela que não é receita bruta do 0900), o telefone do participante e a atividade preponderante do 0000.

**Bloco C** (48 registros, 447 campos). C100 e C170 saem da nota e do item. Os processos referenciados (C111, C188, C198, C489, C499, C509, C609, C830, C890) saem de uma estrutura só (seção 5). A opção entre escrituração individualizada e consolidada é por filial e grupo de documento (C010). A única parte sem dado de origem no ERP é o varejo legado: Redução Z (C405) e os totais por item (C481 e C485), que entram na revisão 3 junto com o equipamento fiscal (ECF, SAT-CF-e, MFE), por haver cliente que os usa (Q-C-9, D-N93).

**Blocos D, I e P** (40 registros, 287 campos). O Bloco D sai de notas de transporte e comunicação: D100 e D200 de `Mov_Cte` (doc 42), D500 e D600 das notas de comunicação (modelos 21 e 22 e, a conferir, NFCom 62 do doc 40). O Bloco I (receita e dedução por conta contábil de instituições financeiras, seguradoras e assemelhadas) não tem nada no ERP e vira duas entidades de onda 2. O Bloco P (CPRB) está quase todo em `Mov_Reinf_Cprb_Apuracao`, `Mov_Reinf_Cprb_Ajuste` e `Cad_Cprb_Atividade`; falta a receita bruta total do estabelecimento.

**Bloco F** (26 registros, 256 campos). F500 a F569 são agrupamentos de `Mov_Apuracao_Tributo_Item` (no caixa, rateando a baixa do título); F600 vem de `Mov_Titulo_Retencao`; F120 e F130 de `Cad_Ativo_Imobilizado` e da depreciação. O peso das entidades novas está em F100, F120/F130, F150, F700 e, no nicho, F205/F210 (imobiliário) e F800 (sucessão).

**Bloco M** (33 registros, 272 campos). É a consolidação do período, na visão da empresa (A, C, D e F são por estabelecimento). O ERP já calcula tudo por item e guarda o crédito em `Mov_Credito_Fiscal`; falta gravar o resultado: totais, uso parcial do crédito, retenção deduzida, ajustes, diferimento, saldo transportado e o vínculo ao MIT, à DCTFWeb e ao DARF. M400/M410 e M800/M810 não ganham entidade: são agrupamento por CST, natureza da receita e conta.

**Bloco 1** (23 registros, 243 campos). Guarda estados que atravessam períodos: saldo de crédito (1100, 1500), saldo de retenção (1300, 1700), processos (1010, 1011, 1020, 1809) e ajustes de base (1050). Os saldos são fórmula sobre todos os períodos (regra do documento 10: saldo nunca é armazenado), e o Jurídico já tem processo, juízo e suspensão (`Cad_Processo`, `Mov_Processo_Juizo`, `Mov_Processo_Suspensao`).

## 4. Panorama por bloco

| Bloco | Registros | Campos | Coberto | Derivado | Só no arquivo | Já proposto (docs 33 a 43) | Campo novo | Entidade nova |
|---|---|---|---|---|---|---|---|---|
| Blocos 0, A e 9 | 33 | 207 | 65 | 48 | 50 | 9 | 12 | 23 |
| Bloco C | 48 | 447 | 83 | 214 | 49 | 8 | 54 | 39 |
| Blocos D, I e P | 40 | 287 | 51 | 101 | 49 | 8 | 37 | 41 |
| Bloco F | 26 | 256 | 82 | 84 | 35 | 0 | 9 | 46 |
| Bloco M | 33 | 272 | 2 | 19 | 34 | 0 | 0 | 217 |
| Bloco 1 | 23 | 243 | 61 | 111 | 27 | 2 | 13 | 29 |
| Total | 203 | 1712 | 344 | 577 | 244 | 27 | 125 | 395 |

"Entidade nova" conta o campo do Guia cuja origem é uma das entidades propostas na seção 6; no Bloco M são 217 de 272 porque o resultado do período é todo gravado no fechamento (cada campo é calculado do que existe e congelado). A lista campo a campo, com o destino de cada um, está nas abas "Registros" e "Campos" do anexo.

## 5. Sobreposições entre blocos e a estrutura única adotada

Seis análises independentes propuseram estruturas parecidas para o mesmo problema. A tabela mostra o que cada uma propunha e o que fica.

| Tema | Propostas dos blocos | Estrutura adotada |
|---|---|---|
| Versão, status e fechamento | Período (Bloco 0), cabeçalho do Bloco M e período da CPRB (Bloco P) tinham cada um o seu `Numero_Versao`, `Status` e `Hash_Fechamento` | `Mov_Efd_Contribuicoes_Periodo` é o único dono. `Mov_Apuracao_Pis_Cofins` (por tributo), `Mov_Cprb_Estabelecimento_Periodo` e as entidades de onda 2 do D e do I guardam só `ID_Periodo`. Identidade da empresa e da SCP também fica no período. |
| Ajuste de base de cálculo (M215, M615, 1050) | Bloco M: `Mov_Apuracao_Pis_Cofins_Ajuste` com `Alvo_Ajuste`; Bloco 1: `Mov_Ajuste_Base_Pis_Cofins` e filha por CST; doc 43: catálogo `Cad_Ajuste_Base_Pis_Cofins` | Um só movimento: `Mov_Apuracao_Pis_Cofins_Ajuste` (Alvo_Ajuste = base_calculo). O 1050 é o agrupamento de M215 e M615 por data de referência, código e filial; a parcela por CST vira a filha `Mov_Apuracao_Pis_Cofins_Ajuste_Cst`. As duas entidades do Bloco 1 caem. O catálogo do doc 43 fica como está. |
| Processo referenciado (todos os x111, x139, x509 e semelhantes) | Bloco A: `ID_Processo_Fundamento` no item; Bloco C: `ID_Processo` no item e nas Reduções Z; Bloco F: `Mov_Apuracao_Processo_Referenciado`; Bloco I: `ID_Processo` no lançamento | `Mov_Apuracao_Processo_Referenciado` (genérica, com `Origem_Tipo`, `ID_Origem`, `ID_Processo` e `ID_Efeito_Tributario`). Os campos `ID_Processo` e `ID_Processo_Fundamento` dos itens saem: um item pode ter mais de um processo, e o registro do Guia se repete. O ajuste do Bloco M mantém `ID_Processo` próprio, porque o M215 tem um só documento. |
| Critério de escrituração (0110.IND_REG_CUM) | `Criterio_Escrituracao_Cumulativo` (Bloco 0) e `Criterio_Escrituracao_Pis_Cofins` (Bloco F) | `Criterio_Escrituracao_Cumulativo` em `Cad_Empresa_Perfil_Fiscal`, com vigência. |
| Método de apropriação do crédito (0110.IND_APRO_CRED) | `Metodo_Apropriacao_Credito_Comum` (Bloco 0) e `Metodo_Apropriacao_Credito` (Bloco M) | `Metodo_Apropriacao_Credito_Comum` no mesmo lugar. |
| Campos novos de `Mov_Credito_Fiscal` | Bloco 1: 7 campos; Bloco F: 4; Bloco M: 3, com nomes diferentes para o mesmo conteúdo (`Competencia_Origem`, `Competencia_Credito`, `Competencia_Apuracao`) | Oito campos e uma ampliação do enum `Origem` (seção 7), com um nome para cada conteúdo. |
| Natureza da retenção | `natureza_retencao_pis_cofins` (Bloco 1) e `natureza_retencao_pis_cofins_fonte` (Bloco F) | Um domínio: `natureza_retencao_pis_cofins`. |
| Opção por individualizada ou consolidada (C010) e parâmetros do 0110 | O Bloco C sugeriu fundir `Cad_Efd_Contribuicoes_Opcao_Escrituracao` com os parâmetros do 0110 | Não fundir. O 0110 é por empresa e anual; a opção do C010 é por filial e por grupo de documento, com vigência própria. |
| Catálogo de informações complementares (0450) | Bloco 0 e Bloco C | Uma entidade: `Cad_Informacao_Complementar_Fiscal`. |
| Complemento de nota de utilidade | Bloco C (energia, água e gás) e Bloco D (comunicação) | Uma entidade: `Mov_Nota_Fiscal_Utilidade`, com o escopo estendido às notas de comunicação. |

## 6. Entidades novas

São **35**, todas conferidas contra o `model.json` e contra os documentos 33 a 43 (nenhum nome colide). "Vig." indica entidade de cadastro com vigência; as demais são movimento e não têm. Os campos de cada uma estão na aba "Entidades propostas" do anexo.

| Nº | Entidade | Registros | Vig. | Onda | O que guarda |
|---|---|---|---|---|---|
| 1 | `Mov_Efd_Contribuicoes_Periodo` | 0111, 0120, 0145, 9900, M001, M990 | não | 1 | Retrato mensal da empresa (ou da SCP) e dono único de versão, status e fechamento de toda a escrituração; guarda a receita por classe (0111), a receita para a CPRB (0145) e o mês sem dados (0120). Um período tem vários arquivos em `Mov_Escrituracao_Arquivo` (D-N94). |
| 2 | `Mov_Efd_Contribuicoes_Periodo_Bloco` | 0900 | não | 1 | Receita total e parcela que não é receita bruta, por bloco (A, C, D, F, I e 1), congeladas para o 0900. |
| 3 | `Cad_Participante_Telefone` | 0100 | sim | 1 | Telefones do participante, com vigência (0100); serve também a outros leiautes. |
| 4 | `Cad_Efd_Contribuicoes_Opcao_Escrituracao` | C010, C100, C170, C175, C180, C190, C380, C400… | sim | 1 | Opção por filial e grupo de documento: individualizada ou consolidada (C010.IND_ESCRI); decide entre C100/C170 e C180/C190, C400 e C490, C800 e C860. |
| 5 | `Cad_Informacao_Complementar_Fiscal` | C110, C500 | não | 1 | Catálogo de informações complementares (0450). |
| 6 | `Mov_Nota_Fiscal_Informacao_Complementar` | C110, C500 | não | 1 | Informações complementares por nota (C110 e COD_INF do C500). |
| 7 | `Cad_Equipamento_Fiscal` | C400, C800, C860 | sim | 1 | ECF, SAT-CF-e, MFE e terminal de NFC-e, com vigência (C400, C800, C860). |
| 8 | `Mov_Ecf_Reducao_Z` | C405, C481, C485, C490 | não | 1 | Redução Z do equipamento (C405). |
| 9 | `Mov_Ecf_Reducao_Z_Tributo` | C481, C485, C489, C490, C491, C495, C499 | não | 1 | PIS e Cofins por item e CST da Redução Z (C481, C485 e base do C490). |
| 10 | `Mov_Nota_Fiscal_Utilidade` | C500, C600 | não | 1 | Complemento 1:1 da nota de energia, água, gás e comunicação (C500, C600, D500, D600). |
| 11 | `Mov_Receita_Comunicacao_Complementar` | D600, D601, D605 | não | 2 | Receita de comunicação sem nota no período: a faturar, pré-paga, de terceiros e exclusões (D600, D601, D605). |
| 12 | `Cad_Conta_Contabil_Receita_Deducao_Efd` | I100, I200, I300 | sim | 2 | Mapeia conta contábil para código de receita ou dedução, CST e regra de leitura do saldo, com vigência (I100 a I300). |
| 13 | `Mov_Receita_Deducao_Setorial` | I100, I199, I200, I299, I300, I399 | não | 2 | Linha de receita ou dedução por filial, período, código, CST e conta (Bloco I: instituições financeiras, seguradoras e assemelhadas). |
| 14 | `Mov_Cprb_Estabelecimento_Periodo` | P100, P200 | não | 1 | Receita bruta total do estabelecimento no período, base do P100 e do P200. |
| 15 | `Mov_Operacao_Fiscal_Diversa` | F100, F111 | não | 1 | Receita ou custo com crédito sem nota nos Blocos A, C e D: JCP, aluguel sem nota, arrendamento, consórcio, importação por DI (F100). |
| 16 | `Cad_Ativo_Direito_Credito_Pis_Cofins` | F120, F129, F130, F139 | sim | 1 | Direito de crédito do bem do ativo: base, gênero, utilização, origem, parcela excluída e parcelamento, com vigência (F120, F130). |
| 17 | `Mov_Credito_Estoque_Abertura` | F150 | não | 1 | Estoque na data do ingresso no regime não cumulativo; crédito em parcelas via Mov_Credito_Fiscal (F150). |
| 18 | `Mov_Evento_Sucessao_Empresarial` | F800 | não | 2 | Incorporação, fusão e cisão; os créditos transferidos viram Mov_Credito_Fiscal (F800). |
| 19 | `Mov_Credito_Imobiliario_Unidade` | F205, F210, F211 | não | 2 | Controle mensal do crédito por unidade vendida, tributo e tipo de custo, incorrido ou orçado (F205, F210, F211). |
| 20 | `Mov_Apuracao_Processo_Referenciado` | A111, C111, C188, C198, C489, C499, C509, C609… | não | 1 | Estrutura única de processo referenciado: liga qualquer linha de apuração, nota ou operação a Cad_Processo (todos os x111, x139, x509 e semelhantes). |
| 21 | `Mov_Deducao_Contribuicao_Diversa` | F700 | não | 1 | Deduções que não são crédito do regime não cumulativo (F700). |
| 22 | `Mov_Contribuicao_Cooperativa_Recolhida` | F600 | não | 2 | Contribuição recolhida por cooperativa ou a ela retida, só se houver cooperativa entre os clientes (F600, D-N39 do documento 36). |
| 23 | `Mov_Apuracao_Pis_Cofins` | M001, M200, M600, M990 | não | 1 | Resultado consolidado do período por tributo (M200 e M600): totais não cumulativo e cumulativo, créditos descontados, retenções, deduções e total a recolher; versão e fechamento vêm do período. |
| 24 | `Mov_Apuracao_Pis_Cofins_Item` | M210, M610, M211, M611, M350 | não | 1 | Contribuição apurada por código (M210, M610, M211, M611 e M350, Pasep sobre a folha). |
| 25 | `Mov_Apuracao_Pis_Cofins_Credito` | M100, M500 | não | 1 | Crédito do período por tipo (M100 e M500): origem, disponível, opção de uso, descontado e saldo transportado. |
| 26 | `Mov_Apuracao_Pis_Cofins_Credito_Base` | M105, M505 | não | 1 | Composição do crédito por natureza da base e CST (M105 e M505), com o rateio gravado. |
| 27 | `Mov_Apuracao_Pis_Cofins_Ajuste` | 1050, M110, M215, M220, M510, M615, M620 | não | 1 | Ajuste de crédito, de base ou de contribuição num só lugar (M110, M510, M215, M615, M220, M620); também é a fonte do 1050. |
| 28 | `Mov_Apuracao_Pis_Cofins_Ajuste_Detalhe` | M115, M515, M225, M625 | não | 1 | Detalhamento dos ajustes (M115, M515, M225, M625), com ligação opcional ao item de apuração de origem. |
| 29 | `Mov_Apuracao_Pis_Cofins_Debito` | M205, M605 | não | 1 | Débito por regime e código de receita (M205 e M605), ligado ao MIT, à DCTFWeb e ao DARF. |
| 30 | `Mov_Apuracao_Pis_Cofins_Diferimento` | M230, M630, M300, M700 | não | 1 | Diferimento e recebimento de receita diferida (M230, M630, M300, M700). |
| 31 | `Mov_Processo_Efeito_Tributario` | 1010, 1011, 1020, 1809, 1050 | não | 1 | Decisão ou ato do processo que muda CST, base, alíquota, crédito ou exigibilidade; elo entre o Jurídico e o cálculo (1010, 1011, 1020, 1809). |
| 32 | `Mov_Apuracao_Tributo_Item_Decisao` | 1011 | não | 1 | CST, base, alíquota e valor conforme a decisão, por item (1011). |
| 33 | `Mov_Titulo_Retencao_Aplicacao` | 1300, 1700 | não | 1 | Consumo da retenção na fonte: dedução, restituição ou compensação (1300, 1700). |
| 34 | `Cad_Tipo_Credito_Pis_Cofins_Utilizacao` | 1100, 1500 | sim | 1 | Quais formas de utilização cada tipo de crédito admite, com vigência (1100, 1500). |
| 35 | `Mov_Apuracao_Pis_Cofins_Ajuste_Cst` | 1050 | não | 1 | Parcela do ajuste de base por CST (VL_AJ_CST01 a 99 do 1050); a soma das parcelas é o valor do ajuste. |

**Onda 2 (6 entidades).** Ficam desenhadas aqui e fora da revisão 3, como os condomínios (D-N61) e o CT-e (D-N68): `Mov_Receita_Comunicacao_Complementar`, `Cad_Conta_Contabil_Receita_Deducao_Efd`, `Mov_Receita_Deducao_Setorial`, `Mov_Evento_Sucessao_Empresarial`, `Mov_Credito_Imobiliario_Unidade`, `Mov_Contribuicao_Cooperativa_Recolhida`. São o Bloco I, a receita de comunicação sem nota, a contribuição de cooperativa, o crédito imobiliário por unidade e a sucessão empresarial. As três entidades do varejo legado (`Cad_Equipamento_Fiscal`, `Mov_Ecf_Reducao_Z` e `Mov_Ecf_Reducao_Z_Tributo`) eram da onda 2 nesta redação; subiram para a onda 1 e já constam do dicionário na revisão 3 (D-N93, Contabilidade & Fiscal). O ERP não limita o tipo de cliente; por isso o desenho existe e a criação espera o primeiro cliente que precise. Um ponto de atenção: `Mov_Operacao_Imobiliaria` exige o regime de IBS/CBS (Q-F-4) e não serve à venda anterior a 2027.

**Relação com a decadência.** Todas as entidades de movimento do período (as do Bloco M e as de onda 1 do D, F e P) guardam `ID_Periodo`; a retificação cria um período novo, copia o que não mudou e marca o anterior como substituído. Isso vale até o fim da decadência de cada competência, mesmo depois que o PIS e a Cofins forem substituídos pela CBS e pelo IBS.

## 7. Campos novos em entidades existentes

São **62 linhas** (57 de onda 1 e 5 de onda 2), já sem as duplicidades da seção 5. Itens que o Bloco C e o Bloco A propunham em `Mov_Apuracao_Tributo_Item` (`ID_Processo` e `ID_Processo_Fundamento`) saíram.

| Entidade | Campo | Registros | Onda | Observação |
|---|---|---|---|---|
| `Cad_Empresa_Perfil_Fiscal` | `Metodo_Apropriacao_Credito_Comum` | 0110 | 1 | IND_APRO_CRED; vale o ano-calendário; com rateio o 0111 é obrigatório. |
| `Cad_Empresa_Perfil_Fiscal` | `Criterio_Escrituracao_Cumulativo` | 0110 | 1 | IND_REG_CUM; só no cumulativo exclusivo; decide entre F500/F525, F550 e A, C, D e F detalhados. |
| `Cad_Empresa_Perfil_Fiscal` | `ID_Natureza_Pj_Efd` | 0000 | 1 | Geral, cooperativa ou entidade do Pasep sobre a folha. |
| `Cad_Empresa_Perfil_Fiscal` | `ID_Atividade_Preponderante_Efd` | 0000 | 1 | Seis valores; não é o 0/1 da EFD ICMS/IPI. |
| Mov_Escrituracao_Arquivo (doc 33) | `Situacao_Especial` | 0000 | 1 | IND_SIT_ESP. |
| Mov_Escrituracao_Arquivo (doc 33) | `ID_Entidade_Ligada` | 0000, 0035 | 1 | Cada SCP gera uma EFD separada. |
| Mov_Escrituracao_Arquivo (doc 33) | `Criterio_Detalhe_Receita_Recebida` | F525 | 1 | Critério usado para abrir a receita recebida na geração. |
| `Cad_Entidade_Ligada_Reinf` | `Descricao_Objeto` | 0035 | 1 | Objeto da SCP. |
| `Cad_Empresa_Responsavel` | `ID_Participante_Escritorio` | 0100 | 1 | Escritório de contabilidade (PJ). |
| `Cad_Dimensao_Contabil` | `Eh_Centro_Custo` | 0600 | 1 | Marca a dimensão exportada como centro de custo. |
| `Cad_Conta_Contabil` | `ID_Filial_Especifica` | 0500 | 1 | CNPJ_EST do 0500. |
| `Mov_Apuracao_Tributo_Item` | `Classe_Receita_Efd` | 0111 | 1 | Gravada na apuração pelo Motor de Regras e imutável após o fechamento. |
| `Mov_Apuracao_Tributo_Item` | `Compoe_Receita_Bruta` | 0111, 0145, 0900 | 1 | Falso alimenta a parcela "não receita bruta" do 0900. |
| `Mov_Apuracao_Tributo_Item` | `ID_Titulo_Recolhimento` | A120 | 1 | Data de pagamento do PIS/Cofins-Importação. |
| `Mov_Apuracao_Tributo_Item` | `ID_Entidade_Ligada` | 0035 | 1 | SCP a que a operação pertence. |
| `Mov_Apuracao_Tributo_Item` | Origem_Tipo (6 valores novos) | F100, F120, F130, F500, I200, D600 | 1 | Hoje {nota_fiscal_entrada, nota_fiscal_saida, evento_conta_financeira, pagamento_imobiliario}. Os dois últimos valores pertencem à onda 2. |
| `Mov_Nota_Fiscal_Saida` | `ID_Entidade_Ligada` | A100, 0035 | 1 | SCP, mesmo com nota emitida pelo CNPJ da sócia ostensiva. |
| `Mov_Nota_Fiscal_Saida` | `Valor_Abatimento_Nao_Tributado` | C100 | 1 | VL_ABAT_NT. |
| `Mov_Nota_Fiscal_Saida` | `Subserie` | C600 | 1 | Modelos legados. |
| `Mov_Nota_Fiscal_Saida` | `ID_Equipamento_Fiscal` | C800, C860 | 1 | Equipamento SAT, MFE ou ECF emissor. |
| `Mov_Nota_Fiscal_Entrada` | `ID_Entidade_Ligada` | A100, 0035 | 1 | SCP. |
| `Mov_Nota_Fiscal_Entrada` | `Indicador_Pagamento` | C100 | 1 | IND_PGTO na entrada; na saída o equivalente é `Indicador_Prazo` de `Mov_Nota_Fiscal_Saida_Pagamento` (doc 33). |
| `Mov_Nota_Fiscal_Entrada` | `Valor_Abatimento_Nao_Tributado` | C100 | 1 | VL_ABAT_NT. |
| `Mov_Nota_Fiscal_Entrada` | `Subserie` | C395, C500 | 1 | Modelos legados. |
| `Mov_Nota_Fiscal_Entrada_Item` | `ID_Natureza_Operacao` | C170 | 1 | COD_NAT; catálogo 0400. |
| `Mov_Nota_Fiscal_Entrada_Item` | `ID_Conta_Contabil` | C170, C191, C195 | 1 | COD_CTA, obrigatório desde 11/2017. |
| `Mov_Nota_Fiscal_Entrada_Item` | `ID_Natureza_Frete_Efd` | D101, D105 | 1 | IND_NAT_FRT. |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Natureza_Operacao` | C170 | 1 | COD_NAT. |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Conta_Contabil` | C170, C175, C181, C185, C601 | 1 | Conta de receita (COD_CTA). |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Tipo_Receita_Comunicacao` | D600 | 1 | IND_REC; sugestão automática pelos campos da NFCom. |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Classificacao_Item_Utilidade` | D601, D605 | 1 | COD_CLASS (Tabela 4.4.1). |
| `Mov_Nota_Fiscal_Saida_Item_Importacao` | Tipo_Declaracao (valor dsi) | C120 | 1 | COD_DOC_IMP = 1. |
| `Cad_Produto_Servico` | `Codigo_Item` | 0200 e outros | 1 | COD_ITEM; lacuna 1 do doc 37. |
| `Cad_CFOP` | `Indicador_Sem_Movimentacao_Fisica` | C170 | 1 | IND_MOV. |
| `Cad_Processo` | `ID_Origem_Processo_Efd` | x111 e 1010 | 1 | IND_PROC. |
| `Mov_Processo_Juizo` | `ID_Orgao_Administrativo` | 1020, 1809 | 1 | Distingue RFB, DRJ, CARF e outro. |
| `Cad_Filial_Perfil_Fiscal` | `ID_Atividade_Setorial_Bloco_I` | I010 | 2 | IND_ATIV, de 01 a 06; só o Bloco I. |
| `Mov_Reinf_Cprb_Ajuste` | `ID_Origem_Ajuste_Efd` | P210 | 1 | Códigos 07, 08 e 09 da Tabela 4.3.8; o código do Reinf é outro. |
| `Mov_Reinf_Cprb_Ajuste` | `Numero_Documento_Ajuste` | P210 | 1 | O R-2060 não tem. |
| `Cad_Motor_Regra_Resultado` | Tipo_Resultado (2 valores novos) | 0111, 0900 | 1 | A classe da receita sai do Motor de Regras, sem tabela nova. |
| `Cad_Ativo_Imobilizado` | `ID_Item_Nota_Entrada_Origem` | F120, F130 | 1 | Origem, fornecedor, NCM e CST do crédito vêm da nota. |
| `Cad_Empreendimento_Imobiliario` | Estrutura_Juridica (valores novos) | F200 | 2 | Hoje {direta, scp}. |
| `Mov_Operacao_Imobiliaria` | `Situacao_Unidade_Na_Venda` | F200 | 2 | Forma IND_OPER com à vista ou a prazo. |
| `Mov_Operacao_Imobiliaria` | `Numero_Contrato_Venda` | F200 | 2 | Contrato ou documento da venda. |
| `Mov_Apuracao_Imobiliaria` | `Valor_Receita_Financeira_Variacao` | 1800 | 2 | REC_FIN_RET. |
| `Mov_Credito_Fiscal` | `ID_Empresa` | 1100, 1500 | 1 | O crédito manual não tem nota; sem isto não há titular. |
| `Mov_Credito_Fiscal` | `Competencia_Apuracao` | 1100, 1500, M100, F800 | 1 | PER_APU_CRED: competência da operação que gerou o crédito, não a da liquidação (Q-F-3 e Q-1-2). |
| `Mov_Credito_Fiscal` | `ID_Tipo_Credito` | 1100, 1500, M100 | 1 | Tabela 4.3.6; obrigatório quando o imposto é PIS ou Cofins. |
| `Mov_Credito_Fiscal` | Origem (3 valores novos) | F150, F800, F205 | 1 | Hoje {apuracao_automatica, cadastro_manual}; o último valor pertence à onda 2. |
| `Mov_Credito_Fiscal` | `Origem_Credito_Efd` | 1100, 1500, M100 | 1 | IND_CRED_ORI. |
| `Mov_Credito_Fiscal` | `ID_Origem_Evento` | F150, F800, F205 | 1 | Aponta o estoque de abertura, o evento de sucessão ou o crédito por unidade. |
| `Mov_Credito_Fiscal` | `ID_Participante_Cedente` | 1100, 1500 | 1 | CNPJ_SUC; só com Origem_Credito_Efd = sucessao. |
| `Mov_Credito_Fiscal` | `ID_Ato_Societario_Sucessao` | 1100, 1500 | 1 | Cisão, fusão ou incorporação que transferiu o crédito. |
| `Mov_Credito_Fiscal` | `Competencia_Escrituracao` | 1101, 1501 | 1 | Só para importar histórico de crédito extemporâneo (D-N87). |
| `Mov_Credito_Fiscal_Aplicacao` | `ID_Credito_Apurado` | M100, M500 | 1 | Liga o consumo à linha que decidiu o desconto. |
| `Mov_Credito_Fiscal_Aplicacao` | `Forma_Utilizacao` | 1100, 1500 | 1 | Hoje só se distingue a compensação (ID_Perdcomp). |
| `Mov_Credito_Fiscal_Aplicacao` | `ID_Participante_Sucessora` | 1100, 1500 | 1 | Só com transferencia_sucessao. |
| `Mov_Titulo_Retencao` | `ID_Natureza_Retencao_Efd` | F600, 1300, 1700 | 1 | IND_NAT_RET. |
| `Mov_Titulo_Retencao` | `Valor_Retido_Pis_Pasep` | F600 | 1 | Quando a retenção é agregada (código 5952). |
| `Mov_Titulo_Retencao` | `Valor_Retido_Cofins` | F600 | 1 | Idem. |
| Cad_Retencao_Federal_Parametro (doc 37) | `ID_Natureza_Retencao_Efd` | F600 | 1 | Entidade só proposta no doc 37. |
| `Mov_Mit_Debito` | Origem_Tipo (valor apuracao_pis_cofins) | M205, M605 | 1 | O débito nasce da apuração consolidada. |

## 8. Domínios novos e ampliados

**19 domínios novos** em `Cad_Classe_Sistema` (sem tabela nova, no padrão do D-N74):

| Domínio | Valores | Registros | Onda |
|---|---|---|---|
| `natureza_pj_efd_contribuicoes` | 00 geral; 01 cooperativa; 02 entidade do Pasep só sobre a folha | 0000 | 1 |
| `indicador_atividade_efd_contribuicoes` | 0 industrial ou equiparado; 1 prestador de serviços; 2 comércio; 3 PJ dos §§ 6º, 8º e 9º do art. 3º da Lei 9.718/1998; 4 imobiliária; 9 outros | 0000 | 1 |
| `origem_processo_efd` | 1 Justiça Federal; 3 Receita Federal; 9 outros | x111 | 1 |
| `indicador_pagamento_documento` | 0 à vista; 1 a prazo; 2 outros | C100 | 1 |
| `grupo_documento_opcao_efd` | nfe_vendas; nfce_vendas; nfe_aquisicoes; nota_consumidor_02; ecf; cfe_sat | C010 | 1 |
| `tipo_equipamento_fiscal` | ecf; sat_cfe; mfe; terminal_nfce | C400, C800 | 1 |
| `natureza_frete_efd` | 0 a 5 e 9, conforme a Tabela do D101 | D101, D105 | 1 |
| `tipo_receita_comunicacao_efd` | 0 a 9 do D600 | D600 | 1 |
| `regra_valor_conta_receita_deducao_efd` | creditos_menos_debitos; debitos_menos_creditos; soma_creditos; soma_debitos | I100 a I300 | 2 |
| `natureza_operacao_fiscal_diversa` | receita_financeira, JCP, aluguel, receita não operacional e outras | F100 | 1 |
| `genero_bem_ativo_efd` | 01 a 06 e 99 | F120 | 1 |
| `utilizacao_bem_ativo_efd` | 1 produção; 2 serviços; 3 locação; 9 outros | F120 | 1 |
| `parcelamento_credito_ativo_efd` | 1 integral; 2 12 meses; 3 24 meses; 4 48 meses; 5 6 meses; 9 outra | F120 | 1 |
| `natureza_retencao_pis_cofins` | 01 a 05, 99 e 51 a 55, 59 do 1300 e do F600 | F600, 1300 | 1 |
| `indicador_composicao_receita_recebida` | 01 clientes; 02 administradora de cartão; 03 título; 04 documento fiscal; 05 item; 99 outros | F525 | 1 |
| `tipo_unidade_imobiliaria_efd` | 01 a 05 e 99 | F205 | 2 |
| `tipo_sociedade_cooperativa` | 01 a 07 | M211 | 1 |
| `natureza_credito_diferido` | 01 alíquota básica; 02 diferenciada; 03 por unidade; 04 crédito presumido da agroindústria | M230 | 1 |
| `orgao_processo_administrativo` | rfb; drj; carf; outro | 1020, 1809 | 1 |

**Ampliações de domínio existente ou proposto:**

| Domínio | Acréscimo |
|---|---|
| `tipo_declaracao_importacao` | + dsi (doc 33 tem di e duimp) |
| `modelo_documento_fiscal` | + 98 (NFS-e municipal) e 99 (outros documentos), só para F500, F550 e 1900 |
| `area_negocio_regra` | + classificacao_receita_efd_contribuicoes |
| `campo_criterio_regra` | + cst_pis_cofins, conta_contabil, contribuicao_social |
| `Cad_Motor_Regra_Resultado.Tipo_Resultado` | + classe_receita_efd, compoe_receita_bruta |

Os domínios `natureza_acao_judicial_efd`, `natureza_processo_administrativo_efd`, `motivo_dispensa_entrega_efd`, `indicador_atividade_receita_deducao` e `tipo_detalhamento_cprb` (antes `tipo_detalhamento_ajuste_pis_cofins`) já constam do documento 43 e só ganham as descrições e as correções da seção 10.

## 9. Regras de geração, fechamento e retificação

**Ciclo de vida.** O período nasce `calculado`, passa a `congelado` quando o arquivo é gerado e assinado, e vira `substituido` quando uma retificadora o substitui. Fechado, nada muda: nem o 0111, o 0145 e o 0900, nem as linhas do Bloco M. A retificadora de período fechado reproduz o valor original e só altera o que a retificação mudou.

**Integridade do Bloco M** (regras de fechamento, não de digitação): a soma dos ajustes é igual ao total do registro pai; a soma de M105 é igual ao campo de base de M100; a soma dos débitos é igual ao total a recolher; o saldo transportado é igual aos créditos menos as aplicações. A mesma estrutura de PIS e Cofins permite escrever cada regra uma vez.

**Crédito.** O crédito de PIS e Cofins segue a competência da aquisição (campo `Competencia_Apuracao`), e não a data da liquidação que dispara `Mov_Credito_Fiscal` hoje. Para PIS e Cofins o crédito deve nascer na competência da operação; a regra de nascimento na liquidação continua valendo para CBS e IBS. Isto precisa da confirmação do contador (Q-F-3, Q-1-2).

**Classificação da receita.** A classe usada no 0111 e no 0900 (tributada, não tributada, exportação, cumulativa; receita bruta ou não) sai do Motor de Regras (`Cad_Motor_Regra_Resultado`), é gravada no item na apuração e fica imutável após o fechamento. Não há tabela nova. O Guia dá os conceitos e não uma tabela; exportação indireta e serviço com ingresso de divisas dependem de CFOP e de dado de comércio exterior (Q-0A9-1).

**Contribuições e créditos extemporâneos.** Não são gerados (D-N87). Quem precisar do histórico importa pelo mapeamento: `Competencia_Escrituracao` marca o crédito extemporâneo e o DARF (multa, juros e data) já está em `Mov_Dctfweb_Darf`.

**Exclusão do ICMS da base.** Não é ajuste: é a `Base_Calculo_Efetiva` de cada item, regra do Motor com vigência, condicionada por empresa ao processo e ligada a `Mov_Processo_Efeito_Tributario` (Q-1-11). O Bloco 1 só registra o efeito.

**SCP.** Cada SCP gera uma escrituração separada, assinada com o certificado da sócia ostensiva; por isso `ID_Entidade_Ligada` está nas notas, na apuração e no arquivo, e a identidade do período inclui a SCP.

**Fim da EFD-Contribuições.** As fontes divergem (documento 10: extinção em 2027; documento 32, com fonte secundária: a EFD vale até 31/12/2026 e depois só para retificação e controle de créditos; dicionário: fim esperado por volta de 2033). Não inventei data. O desenho serve aos dois cenários, porque a estrutura sobrevive para retificar períodos dentro dos 5 anos (Q-M-1, P43-11). O registro 0208 (bebidas frias, extinto em 05/2015) não é gerado.

## 10. As tabelas do Portal contra o documento 43

O mapeamento arquivo para tabela do Guia, que o documento 43 deduzia pelo conteúdo, está **fechado para os 75 arquivos que têm número** (P43-01); restam sem número 11 (ANP, BENEFICIOS_FISCAIS, CFOP_DEVOLUCAO, CFOP_DEVOLUCAO_VENDA, CFOP_RECEITA, CONSUMO_TELECOM, DATA_LIMITE_ENTREGA, IND_DED_DIV, MENSAGENS_USUARIO, PRAZO_DECADENCIA e TIPO_CT). Das 21 tabelas do Portal comparadas com os arquivos, 5 são iguais, 5 equivalentes, 7 equivalentes com diferenças, 1 é subconjunto mais antigo e **3 estão à frente dos arquivos**:

| Tabela | Versão do Portal | O que traz a mais |
|---|---|---|
| 4.3.11 (produtos por unidade de medida, CST 03 e 04) | 1.34, 16/09/2026 | Gasolina, querosene, biodiesel e etanol de 2026 (janelas de alíquota reduzida) |
| 4.3.13 (alíquota zero, CST 06) | 1.36, 16/09/2026 | Código 226 (etanol combustível, 10/09 a 09/10/2026) e prorrogação do biodiesel 220/229 até 31/07/2026 |
| 4.3.16 (suspensão, CST 09) | 1.19, 17/09/2026 | Código 322 (REDATA, desde 15/09/2026, art. 11-C da Lei 11.196/2005 pela Lei 15.504/2026) |

As 20 correções ao documento 43, com as linhas afetadas, estão na revisão 2 dele. As que mudam entidade proposta: `Cad_Natureza_Receita_Pis_Cofins_Aliquota` (`Perfil_Aliquota` passa a {unico, contribuicao, credito}, mais `Tabela_Guia` e `Nota_Aplicacao`; PROD_ST 401 a 409 são só remissão), `Cad_Natureza_Receita_Pis_Cofins` (bebidas frias: código de 3 dígitos mais grupo de 3 dígitos, `Grupo_Pauta`), `Cad_CFOP_Uso_Efd_Contribuicoes` (o efeito da devolução de venda depende do regime), `Cad_Ajuste_Base_Pis_Cofins` (`COD_DETALHAM` sai; `OBRIGA_DET` sem definição), `Cad_Receita_Deducao_Pis_Cofins` (`IND_AJUSTE`, `TIPO_DEDUC`, `Codigo_Atual` do grupo 700 para o 100), `Cad_Tabela_Oficial` e `Mov_Carga_Tabela_Oficial` (número e versão do Guia, `Origem_Material`), `Cad_Obrigacao_Leiaute_Versao` (o 101 não é versão do leiaute: o Guia traz 1.00, 1.01, 2.00, 2.01A, 3.0.0, 3.1.0 e 3.2.0), `Cad_Cprb_Atividade` (318 códigos de 4 dígitos completados com zeros).

**Resolvido e ainda aberto.** P43-02 fica reduzido a `OBRIGA_DET`, à expansão literal das letras P/R, P/N e S/N (só por inferência) e à confirmação do contador. P43-05 e P43-14 não mudam (o material novo não os trata). P43-08 muda: o óleo diesel por unidade (4.3.11, código 102) também acaba em 31/05/2026 na tabela oficial de 16/09/2026; a lacuna é da fonte, não do arquivo.

**Correlação DACON × EFD.** As linhas 01 a 13 dos créditos do DACON têm a mesma numeração e os mesmos nomes de `NAT_BC_CRE`; a migração de histórico pode usar o número da linha como natureza (conferindo pelo nome). Linha 14 é M105, 15 é M100 e 22 e 23 são M110/M510. Nas receitas, o vínculo com as tabelas 4.3.10 a 4.3.17 não está escrito na planilha (é inferência). Como o DACON foi extinto, não há entidade nova.

## 11. Os outros materiais enviados

Chegaram junto o MOC da NFCom (Anexo I e Visão Geral, v1.00a), o Anexo I do MDF-e v3.00b (duplicado de um que já estava aqui; removi a cópia) e os schemas da NFS-e nacional (pacote de 27/07/2026). Eles revisam os documentos 40 e 41 e foram registrados nas revisões 2 deles:

- **NFCom (documento 40).** O MOC é de 01/2023, anterior a todas as NTs: serve ao leiaute-base (99 das 326 linhas são posteriores a ele). Resolve em parte P40-01, P40-02 e P40-06; não resolve P40-03, P40-04 e P40-05. Traz 152 regras de validação (141 obrigatórias e 11 facultativas por UF), 10 eventos (não três) e um conjunto de 35 parâmetros com vigência. Muda o destino do `cClass`, que vira catálogo próprio (a oitava entidade).
- **NFS-e (documento 41).** O pacote de 27/07/2026 **não traz o leiaute 1.04 da NT 009**: é o 1.01 (Anexo I de 09/02/2026) com CNPJ alfanumérico e correções de padrão. Nenhuma das 15 dúvidas (Q-1 a Q-15) se resolve por ele; as 9 entidades do desenho não caem. Há 7 itens (10 campos) do XSD vigente sem lugar no desenho 1.04 e 6 correções ao texto do documento 41.

## 12. Dúvidas e dependências

Os seis blocos levantaram **83 dúvidas** e a revisão das tabelas, mais 17; todas estão na aba "Dúvidas" do anexo, com o tratamento provisório adotado. As que decidem desenho:

| Nº | Dúvida | Tratamento provisório |
|---|---|---|
| Q-0A9-1 | Como classificar cada linha de receita em tributada, não tributada, exportação ou cumulativa, e quais receitas não são receita bruta? O Guia dá os conceitos, mas não uma tabela. Exportação indireta (venda a comercial exportadora) e serviço com ingresso de divisas dependem de CFOP e do dado de comércio exterior. | Regras no Motor de Regras (CST, CFOP, conta, contribuição apurada), com vigência, gravadas em Classe_Receita_Efd e Compoe_Receita_Bruta; carga inicial provisória até o contador validar (mecanismo de validação do Bloco 3). |
| Q-0A9-2 | O 0145 diz que a receita bruta é 'sem o ajuste a valor presente' (campos 3 a 5) e a observação final manda 'considerar os valores destacados a título de AVP'. O 0111 manda incluir o AVP. Qual vale no 0145? | Guardar os dois valores no retrato mensal; gerar o 0145 sem AVP e o 0111 com AVP, e registrar a escolha para o contador confirmar. |
| Q-0A9-3 | IND_REG_CUM: no lucro presumido, a opção por caixa ou competência vale o ano todo? Qual a relação com o regime do IRPJ? O roteiro de 2013 só traz as opções 1 (F500) e 2 (F550); o valor 9 (detalhada, Blocos A, C, D e F) é do Guia de 2021. | Campo no perfil fiscal com vigência, sem bloqueio automático de troca; derivar o padrão da opção de caixa do IRPJ presumido quando existir; o contador confirma. |
| Q-C-1 | Chave_Acesso é obrigatória nas notas, mas os modelos 01, 1B, 04, 02, 2D, 2E, 06, 28 e 29 não têm chave. Entrada e saída aceitam esses modelos? | Tornar Chave_Acesso condicional ao modelo (parâmetro por modelo em Cad_Classe_Sistema) e exportar 44 posições. |
| Q-C-2 | A Mlegate ou seus clientes escrituram NF-e/NFC-e e ECF de forma consolidada (C180, C190, C490) ou individualizada? A opção muda por filial e por período? | Parâmetro com vigência por filial e grupo de documento; padrão individualizada; consolidados gerados por agrupamento. |
| Q-C-9 | Algum cliente do ERP usa ECF, SAT-CF-e ou MFE? ECF foi descontinuado e o SAT está em retirada em várias UFs. | Modelar as três entidades (Cad_Equipamento_Fiscal, Mov_Ecf_Reducao_Z, Mov_Ecf_Reducao_Z_Tributo) sem tela nem geração, no mesmo padrão da decisão D-N79 do doc 43; serve à retificação de períodos antigos. **Resposta de 11/10/2026: sim, há cliente.** Aplicado pela D-N93: as três entidades estão no dicionário (revisão 3), na onda 1. |
| Q-DIP-3 | A NFCom (modelo 62) substitui os modelos 21 e 22 e não consta do Guia 1.35 nos D500 e D600. O Guia atual aceita 62 nesses registros e com que regras? | Gerar o 62 como o 21/22 (tabela 4.1.1 do doc 43, versão 7). A conferir com versão atual do Guia. |
| Q-DIP-13 | O desenho do R-2060 (Mov_Reinf_Cprb_Apuracao) não guarda a receita bruta total do estabelecimento (vlrRecBrutaTotal), que o P100 também pede. Aceita a entidade nova Mov_Cprb_Estabelecimento_Periodo? | Entidade nova; corrigir o doc 10 quando o Reinf for revisado. |
| Q-DIP-18 | Correspondência entre os 11 códigos de ajuste do Reinf e os códigos da Tabela 4.3.8 (07, 08, 09 e outros) para o P210. | Sugerir 07, 08 e 09 onde há equivalente e 05 (outras situações) nos demais; contador confirma. |
| Q-F-2 | Regime de caixa (F500/F525): como ratear a baixa entre itens e tributos da nota quando o título tem juros, multa, desconto, adiantamento (Mov_Credito) anterior à nota ou devolução depois do recebimento? Juros recebidos são receita financeira (F100) ou parte da base? | Ratear Valor_Baixado (sem juros e multa) na proporção do valor dos itens; juros e multa vão para F100 como receita financeira; adiantamento reconhecido no recebimento, sem repetir na nota. |
| Q-F-3 | Mov_Credito_Fiscal nasce na liquidação financeira (doc. 10, rev. 3) e vale também para PIS/Cofins. A EFD-Contribuições apropria o crédito na competência da aquisição (nota, depreciação, 1/12 do estoque), não no pagamento. Os dois modelos coexistem? | Competencia_Credito (campo novo) guarda a competência do fato gerador do crédito; a liquidação continua controlando saldo e aplicação. |
| Q-F-4 | Mov_Operacao_Imobiliaria exige ID_Regime_Geral_Imobiliario (IBS/CBS) e o custo está por empreendimento, não por unidade. Como registrar vendas anteriores a 2027 (PIS/Cofins, inclusive para retificação) e qual o critério de rateio do custo à unidade (área, valor, fração ideal)? | Tornar o regime opcional para fato gerador anterior ao início de IBS/CBS; ratear por Cad_Imovel.Area_M2 até o contador definir. |
| Q-F-5 | A retenção agregada (código 5952, CSLL+Cofins+PIS) é guardada num só Valor_Retido. O F600 pede PIS e Cofins separados: dividir pelos percentuais do código ou exigir a separação na baixa? | Campos novos Valor_Retido_Pis_Pasep e Valor_Retido_Cofins; preencher pela proporção 0,65/3,00 quando agregado, com revisão manual. |
| Q-M-1 | Futuro do Bloco M. Os documentos 10, 32 e 43 divergem sobre o fim da EFD-Contribuições como escrituração de apuração (31/12/2026, 2027 ou 2033) e nenhuma data é oficial (P43-11). A apuração por contribuição precisa continuar viva para retificar períodos na decadência. | As entidades são de movimento e valem para qualquer período fechado; a geração do arquivo fica atrás de Cad_Obrigacao_Acessoria (vigência) e a retificação atrás de Cad_Obrigacao_Decadencia. Nada é desligado por data fixa. |
| Q-M-2 | Rateio e tipo de crédito do item. Mov_Apuracao_Tributo_Item tem um só ID_Tipo_Credito, mas os CST 53 a 56 e 63 a 66 geram até três M100 (grupos 100, 200 e 300) a partir do mesmo item. A apropriação direta exige dados de custeio por tipo de receita. | O item guarda o tipo do grupo do CST; a divisão por tipo fica em Mov_Apuracao_Pis_Cofins_Credito_Base (Percentual_Rateio e Origem_Rateio). Na apropriação direta o contador informa a parcela. Contador valida; |
| Q-M-3 | Débito do M205/M605 e DCTF. O Guia fala do código da Ficha Débitos da DCTF; o dicionário tem MIT e DCTFWeb, mas não tem a DCTF antiga. Períodos até 12/2024 (a conferir) não têm Mov_Mit_Debito. O Pasep sobre a folha segue por eSocial/DCTFWeb e o M350 não tem registro de a recolher. | Debito.ID_Debito_Mit e ID_Debito_Dctfweb são opcionais; em período anterior ao MIT guarda-se só código e valor. Folha: Regime_Incidencia = folha_salarios, ligado ao débito do eSocial. |
| Q-1-2 | Mov_Credito_Fiscal nasce na liquidação financeira e só é usado com Status=confirmado (doc 10, regra do IBS/CBS). Para PIS/Cofins não cumulativo o crédito segue a competência da operação (Leis 10.637/10.833) e não há plataforma que confirme. A regra vale também para PIS/Cofins? | Para PIS/Cofins, criar o crédito na competência da operação (Competencia_Apuracao) e tratá-lo como confirmado por parâmetro com vigência; o gatilho do IBS/CBS fica só para IBS/CBS. |
| Q-1-4 | Registros extemporâneos (1101, 1102, 1200, 1210, 1220, 1501, 1502, 1600, 1610, 1620) são recusados pelo PVA para PA a partir de 08/2013. Gerar algum deles? | Não gerar; tratar o esquecido por retificação do período (até 5 anos, Cad_Obrigacao_Decadencia, doc 43) e manter só o mapeamento para importar histórico. A conferir com versão atual. |
| Q-1-7 | A retenção agregada (código 5952: PIS, Cofins e CSLL) está em Mov_Titulo_Retencao como uma linha (agregado_csll_cofins_pis). O 1300 e o 1700 precisam de PIS e Cofins separados. | Abrir a linha agregada por tributo pelas alíquotas vigentes (parâmetro) ao gerar o EFD; ou gravar três linhas. Decidir com Alberto. |

**Depende da versão atual do Guia** (o Guia lido é de 06/2021). Pontos que as análises marcaram:

- **Leiaute do arquivo.** O Guia cita o código 002; a tabela oficial lida no documento 43 traz 006, desde 2020. O texto dos registros 1011, 1050 e M210/M215 (leiaute de 2019 em diante) deve ser conferido.
- **Documentos novos.** NFCom 62 nos D500 e D600 (o Guia só cita os modelos 21 e 22) e o cClass de 7 posições contra o COD_CLASS de 4; DUIMP e NF3e (modelo 66); BP-e 63 e CT-e OS 67; fim da ECF e do SAT-CF-e em várias UFs.
- **Cadastro.** CNPJ alfanumérico (julho de 2026) nos campos numéricos de 14 posições; lista de serviços da LC 116 com as LC 157/2016 e 175/2020 no 0200; dispensa de ECD para o lucro presumido no COD_CTA (IN RFB 1.774/2017).
- **Regras fiscais.** Motivos 101 a 103 do 0120 (Perse, desde 05/2024); reoneração gradual da CPRB (Leis 14.784/2023 e 14.973/2024), que muda o sentido prático de COD_INC_TRIB no 0145; códigos de receita 2985 e 2991 (DCTFWeb e MIT); origens 05 e 06 do F700 (o Guia tem cinco); tipos de crédito 199, 299 e 399, encerrados em 03/2023; códigos 10 a 12 de ajuste (2026); lista de IND_NAT_ACAO (o texto do 1010 diz 01 a 09 e 99, a tabela traz 12 a 19).
- **Reforma Tributária.** PIS e Cofins cessam em 2027 e as regras de IBS e CBS no valor do documento (C100.VL_DOC) não estão no Guia; o Bloco M cita a Ficha Débitos da DCTF, hoje substituída pelo MIT e pela DCTFWeb (Q-M-3).

**Material que falta:** a versão atual do Guia Prático da EFD-Contribuições (com as notas e os ADE de leiaute posteriores a 2021) e o Guia da EFD ICMS/IPI para fechar P43-05. Sem eles, nada acima trava a revisão 3: cada ponto está marcado como parâmetro com vigência.

## 13. Decisões para Alberto

A numeração segue a D-N82 e usa D-N83 a D-N92. Nada é consolidado antes da sua resposta; a revisão 3 reúne as decisões D-N52 a D-N93 (a D-N93 trouxe ECF, SAT-CF-e e MFE para a onda 1), DSR e feriado ponte (Folha, revisão 21) e o que já estava aguardando.

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N83 | Período único: `Mov_Efd_Contribuicoes_Periodo` é o único dono de versão, status e fechamento (empresa, SCP, competência, versão); o cabeçalho do Bloco M, o P100 e o resto da escrituração guardam só `ID_Periodo`? | **Sim.** Evita três controles de versão e garante que a retificadora, dentro dos 5 anos, reproduza o original. |
| D-N84 | Bloco M com uma estrutura só para PIS e Cofins (`ID_Imposto`), em 9 entidades, com o 1050 como agrupamento dos ajustes de base e a parcela por CST em `Mov_Apuracao_Pis_Cofins_Ajuste_Cst`? As duas entidades de ajuste do Bloco 1 caem. | **Sim.** Metade das tabelas, regras de fechamento escritas uma vez, e a mesma estrutura serve para retificar períodos antigos depois de 2027. |
| D-N85 | Processo referenciado numa entidade genérica (`Mov_Apuracao_Processo_Referenciado`) mais `Mov_Processo_Efeito_Tributario` para 1010, 1011, 1020 e 1809, sem `ID_Processo` nos itens? | **Sim.** O registro do Guia se repete por documento e o item pode ter mais de um processo; o Jurídico já tem processo, juízo e suspensão. |
| D-N86 | `Mov_Credito_Fiscal` ganha 8 campos e três valores de origem (seção 7), e o crédito de PIS e Cofins nasce na competência da operação, não na liquidação (a regra da liquidação segue para CBS e IBS)? | **Sim**, com confirmação do contador antes da carga (Q-F-3, Q-1-2). Sem isso, o PER_APU_CRED do 1100 e o M100 não fecham. |
| D-N87 | Não gerar os registros extemporâneos (1101, 1102, 1200, 1210, 1220, 1501, 1502, 1600, 1610 e 1620); corrigir período anterior por retificação, e usar o mapeamento só para importar histórico? | **Sim.** O PVA os recusa a partir de 08/2013 (IN RFB 1.387/2013). Menos código e menos risco de dupla contagem. |
| D-N88 | A classe da receita (0111 e 0900) vem do Motor de Regras e é gravada na apuração; o critério de escrituração e o método de apropriação do crédito ficam no perfil fiscal, com vigência? | **Sim.** O Guia não dá tabela; o Motor já decide por CST, conta e contribuição, e a gravação congela o valor no fechamento. |
| D-N89 | Onda 2: as 9 entidades de nicho (esta redação; as três do varejo legado subiram para a onda 1 pela D-N93, restando 6) (ECF e SAT-CF-e, Bloco I, comunicação sem nota, cooperativa no F600, crédito imobiliário por unidade e sucessão) ficam desenhadas no documento 44 e fora da revisão 3, até haver cliente? | **Sim**, como no D-N61 (condomínios) e no D-N68 (CT-e). **Atualização de 11/10/2026:** a Q-C-9 foi respondida "sim, há cliente" que usa ECF, SAT ou MFE; as três entidades de varejo legado entraram na revisão 3 pela D-N93 (aplicada; onda 1) e as outras seis seguem fora, na onda 2. Q-F-4 (imobiliário depende do IBS/CBS) reforça. |
| D-N90 | Tabelas do Portal: aceitar as 20 correções do documento 43 e carregar manualmente as três tabelas à frente dos arquivos (4.3.11 v1.34, 4.3.13 v1.36, 4.3.16 v1.19), com `Origem_Material` e a versão do Guia? | **Sim.** São correções de significado (P/R, COD_DETALHAM, remissão da 4.3.12) e dados novos de 09/2026; a rotina D-N80 passa a comparar também a versão do título do .doc ou .xls. |
| D-N91 | NFCom (documento 40): `cClass` vira catálogo próprio (oitava entidade), o D-N70 ganha UF e marca de regra facultativa, e, onde o MOC v1.00a divergir do schema, vale o schema? | **Sim.** O MOC é de 01/2023, anterior às NTs; 99 das 326 linhas não existem nele. Sem UF e marca facultativa, as regras G56, G110 e G138 não cabem. |
| D-N92 | NFS-e (documento 41): tratar o pacote de 27/07/2026 como leiaute 1.01 com CNPJ alfanumérico; validar XML pelo XSD 1.01 (D-N65); marcar os campos do 1.04 como "sem XSD publicado"; `Cad_Dfe_Leiaute` separa versão do XML, do XSD e do Anexo VI (D-N64)? | **Sim.** O ZIP não traz o 1.04 e nenhuma das 15 dúvidas do documento 41 se resolve por ele; manter os campos do 1.04 no desenho evita retrabalho quando o XSD sair. |
| D-N94 | Escrituração em dois níveis: `Mov_Efd_Contribuicoes_Periodo` guarda o retrato e o fechamento do período e `Mov_Escrituracao_Arquivo` (documento 33) guarda o arquivo gerado, o recibo e a versão do arquivo, ligado ao período (um período, vários arquivos); completa a D-N83? | **Sim** (Alberto, 11/10/2026). |

**Posso consolidar?**

## 14. Conferência

Um script conferiu que (a) a soma das classes de campo por bloco fecha com o total de campos de cada bloco (203 registros e 1.712 campos); (b) nenhum nome de entidade nova existe no `model.json` e nenhum repete nome de outra proposta; (c) toda entidade citada nos campos novos consta do `model.json` ou de uma proposta dos documentos 33 a 43; (d) as contagens do resumo (35 entidades, 26 na onda 1 e 9 na onda 2; 62 linhas de campo novo; 19 domínios) vêm das listas, não de digitação. O Guia e as tabelas foram lidos pelo texto extraído; as 36 tabelas do Portal foram abertas uma a uma e comparadas por linha do tempo (código, início, fim e alíquota) com os arquivos do documento 43.

# Origem: documento 46

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Contabilidade como origem de PIS/Cofins, ISS fixo da SUP, cadastro de modelos, prazos, recibo e hash das escriturações e subvenções — Documento 46

*Desenho das respostas de Alberto de 12/10/2026 aos documentos 35, 36, 38 e 44: registros da EFD-Contribuições que nascem da contabilidade, recolhimento do ISS fixo trimestral das sociedades uniprofissionais, cadastro de modelos de documento fiscal, calendário de prazos de opção, Integra Contador com contingência manual, recibo e hash das escriturações SPED e subvenções para investimento. Nada altera o dicionário.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

Oito respostas suas entram aqui (sete pedem desenho e uma confirma o desenho que já existia). Este documento reúne as oito, porque várias se apoiam no mesmo mecanismo: parâmetro com vigência, sem valor fixo no código.

(1) **Contabilidade como origem de base de PIS/Cofins.** Você observou que registros da EFD-Contribuições nascem da contabilidade (aplicações financeiras e outros). O Guia Prático v1.35 confirma: o F100 é o registro das demais receitas e dos créditos sem nota fiscal, e traz `COD_CTA`; o M110 e o M510 ajustam crédito; o Bloco I trabalha por conta contábil. O dicionário já guarda o lançamento, o saldo e o rendimento da aplicação, mas **não liga a conta contábil ao registro fiscal**. O desenho propõe um mapa de conta para papel na EFD, a geração automática com ajuste manual (sua escolha), a rastreabilidade até o lançamento e uma conciliação do período. São 4 entidades novas (seção 3).

(2) **SUP e ISS fixo trimestral (Q-6 do documento 35).** Você respondeu que sim, por tipo de empresa, com a sociedade uniprofissional entrando como tipo. Proponho o **regime de ISS por empresa e município**, com vigência, a tabela de valores por profissional e a apuração trimestral. São 5 entidades novas (seção 4).

(3) **Cadastro de modelos (Q-1 do documento 35).** O COD_MOD da nota de serviço na EFD é 03, mas outros podem surgir. O cadastro de modelos substitui o domínio `modelo_documento_fiscal` e guarda o código de cada obrigação como parâmetro com vigência. São 2 entidades novas (seção 5). **A tabela 4.1.1 que o projeto carregou (versão 7, 39 modelos) não traz o 03 nem um código de NFS-e**; é o caso que o cadastro resolve, mas a fonte do 03 precisa ser conferida.

(4) **Prazos de opção e cancelamento (D-N40).** Você respondeu sim, porque cada decisão influencia o cálculo do imposto e dos créditos. **`Cad_Obrigacao_Acessoria` hoje só tem código, descrição e vigência; não guarda data de prazo.** O dicionário já tem `Cad_Regra_Vencimento` e o documento 43 propõe `Cad_Obrigacao_Prazo_Entrega`; o desenho reaproveita os dois, com 4 alterações, e cria só a situação do prazo por empresa (seção 6). É 1 entidade nova.

(5) **Integra Contador (P-18).** Considerar a contratação, mas o ERP gera relatório de conferência e preenchimento manual quando o serviço estiver fora do ar. Nenhuma entidade nova: 2 campos e uma regra (seção 7).

(6) **Recibo e hash das escriturações SPED (G-11).** Guardar o recibo de envio e o hash para a retificação. `Mov_Escrituracao_Arquivo` (documento 33) já tem hash e recibo; faltam 5 campos para a retificação funcionar com a ECD e a ECF, e nenhuma entidade nova (seção 8). Os blocos X, Y e W da ECF **não** foram respondidos.

(7) **Subvenções para investimento, Lei 14.789/2023 (G-12).** Você respondeu que se aplica à Mlegate. Proponho 2 entidades novas (o ato e a habilitação; a apuração do crédito por período) e o aproveitamento de `Mov_Credito_Fiscal` e do LALUR já existentes (seção 9).

(8) **DES-IF sem API (P-DESIF-3).** Você respondeu que o pacote da Prefeitura não traz API e que o envio é por arquivo. Isso confirma o desenho do documento 39 (gerar, assinar e registrar o protocolo; envio manual no portal) e fecha a pergunta. Nenhuma entidade nova (seção 8.4).

São **14 entidades novas** e 19 alterações em entidades existentes ou propostas, a entrar no recount único da revisão 3. Há **10 decisões, D-N96 a D-N105** (seção 12); sete delas já têm direção sua e pedem só a confirmação do detalhe.

## 2. O que você respondeu

| Data | Pergunta ou tema | Sua resposta | Onde entra |
|---|---|---|---|
| 12/10/2026 | EFD-Contribuições: registros com origem na contabilidade | Aplicações financeiras e outros são base de PIS e Cofins e nascem da contabilidade. Geração automática com ajuste manual. Entram: receitas financeiras, outras receitas e ganhos, créditos sem nota fiscal e ajustes de base | Seção 3 |
| 12/10/2026 | Q-6 (doc 35): SUP e ISS fixo trimestral | Sim, desenhar por tipo de empresa; a SUP entra como tipo. Escolha: regime de ISS por empresa e município | Seção 4 |
| 12/10/2026 | Q-1 (doc 35): COD_MOD da NFTS | O COD_MOD de nota de serviço é 03, mas podem aparecer outros; tem de ser cadastro de modelos, parametrizado pelo tipo de modelo. Escolha: substitui o domínio atual. **O tipo de documento do Reinf (R-2010) ficou sem resposta** | Seção 5 |
| 12/10/2026 | D-N40 (doc 36): prazos em `Cad_Obrigacao_Acessoria` | Sim, guardar, porque cada decisão influencia o cálculo do imposto e dos créditos | Seção 6 |
| 12/10/2026 | P-18 (doc 38): Integra Contador | Considerar a contratação, com relatórios de conferência e preenchimento manual se o serviço estiver fora do ar | Seção 7 |
| 12/10/2026 | G-11 (doc 38): arquivo, recibo e retificação das escriturações SPED; blocos X, Y e W da ECF | Guardar o recibo de envio e salvar o hash para eventual retificação. **Os blocos X, Y e W não foram respondidos** | Seção 8 |
| 12/10/2026 | P-DESIF-3 (doc 38): há webservice ou API da DES-IF? | O pacote da Prefeitura não traz, não existe API; o envio é por arquivo | Seção 8.4 |
| 12/10/2026 | G-12 (doc 38, item 12): subvenções para investimento (Lei 14.789/2023), efeito no LALUR e na ECF | Aplica-se à Mlegate: sim | Seção 9 |

## 3. Contabilidade como origem de base de PIS/Cofins

### 3.1 O que o Guia diz

O Guia (versão 1.35, de 18/06/2021) descreve no F100 as operações que não cabem nos registros próprios dos Blocos A, C, D e F: receitas financeiras, JCP recebido, aluguéis, outras receitas operacionais ou não operacionais sem documento fiscal, despesas de aluguel e de arrendamento mercantil, armazenagem, consórcio, importação por DI e crédito presumido do transporte de carga. No F100, receita com tributação leva `IND_OPER` 1, receita sem incidência ou alíquota zero leva 2, e custo ou despesa com crédito leva 0; só as operações com crédito precisam constar. O `COD_PART` é opcional na receita (o Guia cita as receitas financeiras de várias instituições, que o contribuinte pode consolidar com a descrição no campo 19) e obrigatório no crédito. O `COD_CTA` é obrigatório desde 11/2017, salvo a pessoa jurídica dispensada de escrituração contábil (lucro presumido com livro caixa). O M400/M410 e o M800/M810 consolidam as receitas sem contribuição por natureza da receita **e conta contábil** (a chave do M410 é `NAT_REC` + `COD_CTA` + `DESC_COMPL`). O M110 e o M510 ajustam o crédito (códigos da tabela 4.3.8), e o I200/I300 detalham receita e dedução por conta no Bloco I.

### 3.2 O que o dicionário tem e o que falta

| Peça | Situação | Lacuna |
|---|---|---|
| `Mov_Lancamento`, `Mov_Lote_Lancamento`, `Mov_Saldo_Contabil` | Existem. O lançamento tem conta, débito ou crédito, valor, competência (`ID_Periodo_Referencia`) e tipo (o encerramento é distinguido). O saldo é gravado de novo na reabertura (`Data_Hora_Geracao`) | Nenhuma entidade lê o lançamento para gerar valor fiscal |
| `Mov_Conta_Contabil_Evento` (rendimento de aplicação) e o doc 10, seção 12 | O rendimento vira item de apuração com `Origem_Tipo` = `evento_conta_financeira`, **sempre em regime cumulativo e sem crédito** | A premissa é fixa; o regime da empresa e a vigência não participam |
| `Cad_Conta_Bancaria.ID_Conta_Contabil_Aplicacao` e `ID_Instituicao_Financeira` | Ligam a conta de aplicação à instituição | Servem de base para consolidar por instituição |
| `Mov_Operacao_Fiscal_Diversa` (doc 44, entidade 15) | Proposta como "receita ou custo com crédito **sem nota**", com `Origem_Tipo` e `ID_Lote` | Descreve a operação, mas não diz como ela nasce da contabilidade |
| Motor de Regras com critério `conta_contabil` (doc 44, seção 8) | Proposto | Resolve CST, alíquota, base do crédito e natureza da receita por conta, com vigência e regime |
| `Mov_Apuracao_Pis_Cofins_Ajuste` (doc 44, entidade 27) | Proposta: ajuste de crédito, de base e de contribuição | Sem origem contábil |
| `Mov_Receita_Deducao_Setorial` e `Cad_Conta_Contabil_Receita_Deducao_Efd` (Bloco I) | Onda 2 (D-N89) | Usarão o mesmo mapa de papéis |

### 3.3 Desenho

A regra do dicionário continua: **o tributo não é calculado fora do Motor de Regras.** O mapa de conta diz só *o que a conta é para a EFD* e *como o valor é lido do lançamento*. A tributação (CST, alíquota, base de crédito, natureza da receita) sai do Motor, pelo critério `conta_contabil` combinado com o regime do perfil fiscal, e fica gravada no item de apuração.

#### Cad_Conta_Contabil_Papel_Efd (nova, com vigência)

O papel que cada conta contábil analítica tem na EFD-Contribuições.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Conta_Papel_Efd` e `ID_Conta_Papel_Efd_Versao` | identificadores | Convenção da Fase 0 |
| `ID_Conta` | referência (`Cad_Conta_Contabil`), identidade | Conta analítica (a sintética agrupa; o Guia aceita a sintética no `COD_CTA`, mas o valor nasce da analítica) |
| `Papel_Efd` | enumeração {receita_financeira, outra_receita, credito_sem_nota, ajuste_base, ajuste_credito, receita_deducao_setorial}, identidade | As quatro origens que você escolheu mais o Bloco I (onda 2). Uma conta pode ter mais de um papel |
| `ID_Natureza_Operacao_Diversa` | referência (`Cad_Classe_Sistema`, domínio `natureza_operacao_fiscal_diversa`), opcional | Receita financeira, JCP, aluguel, receita não operacional e outras (domínio do doc 44) |
| `Modo_Valor` | enumeração {credito_menos_debito, debito_menos_credito, somente_credito, somente_debito} | Como o valor sai de `Operador_DC` dos lançamentos. Receita costuma ser crédito menos débito; despesa com crédito, o contrário |
| `Agrupar_Por` | enumeração {conta, conta_instituicao_financeira, conta_participante, lancamento} | Granularidade do registro gerado. Aplicação financeira: conta e instituição |
| `ID_Codigo_Ajuste` | referência ao catálogo de códigos de ajuste do documento 43 (tabela 4.3.8 e a de ajuste de base), opcional | Só nos papéis de ajuste |
| `Exige_Participante` | booleano | Verdadeiro em `credito_sem_nota`: o `COD_PART` é obrigatório no F100 de crédito |
| `Permite_Ajuste_Manual` | booleano | Padrão verdadeiro (sua escolha) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | Vigência |

#### Mov_Efd_Geracao_Contabil (nova)

Cada execução da geração para um período, para saber *de que estado da contabilidade* o fiscal nasceu.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Geracao` | identificador | |
| `ID_Periodo_Efd` | referência (`Mov_Efd_Contribuicoes_Periodo`) | Período do doc 44 (D-N83 e D-N94) |
| `Numero_Execucao` | número | Sequência dentro do período |
| `Data_Hora_Geracao` | data/hora | |
| `ID_Usuario` | referência, opcional | Vazio quando automática |
| `Data_Hora_Ultimo_Saldo_Lido` | data/hora | O maior `Data_Hora_Geracao` de `Mov_Saldo_Contabil` que a execução viu; é o que denuncia a reabertura da contabilidade |
| `Quantidade_Operacoes` | número | Registros gerados |
| `Situacao` | enumeração {vigente, substituida, desatualizada, com_erro} | |
| `Observacao` | texto, opcional | |

#### Mov_Efd_Origem_Contabil (nova)

A ponte entre o registro fiscal e os lançamentos que o formaram. É o que permite abrir o F100 de aplicação financeira e ver cada lançamento.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Origem_Contabil` | identificador | |
| `ID_Geracao` | referência (`Mov_Efd_Geracao_Contabil`) | |
| `Destino_Tipo` | enumeração {operacao_fiscal_diversa, apuracao_ajuste, receita_deducao_setorial} | |
| `ID_Destino` | referência genérica | O registro fiscal gerado |
| `ID_Lancamento` | referência (`Mov_Lancamento`) | |
| `Valor_Considerado` | número | O valor do lançamento que entrou, com o sinal do papel |

#### Mov_Efd_Conciliacao_Contabil (nova)

A conferência de cada conta de receita ou de crédito entre o que a contabilidade registrou e o que a EFD escriturou, gravada no fechamento do período (imutável depois dele, como os outros dados do período fechado, doc 44 seção 9).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Conciliacao` | identificador | |
| `ID_Periodo_Efd` | referência (`Mov_Efd_Contribuicoes_Periodo`) | |
| `ID_Conta` | referência (`Cad_Conta_Contabil`) | |
| `Valor_Contabil` | número | Movimento da conta na competência (lançamentos, sem o encerramento) |
| `Valor_Escriturado_Notas` | número | Itens de nota com essa conta em `ID_Conta_Contabil` (campo do doc 44, seção 7) |
| `Valor_Escriturado_Diversas` | número | Operações diversas e ajustes da conta |
| `Valor_Excluido` | número | Parcela justificada fora da base (exemplo: receita não ligada à atividade, IPI, ICMS-ST) |
| `Valor_Diferenca` | número | Gravado no fechamento, nunca recalculado |
| `Situacao` | enumeração {conciliada, diferenca_justificada, com_diferenca} | |
| `Justificativa` | texto, opcional | Obrigatória em `diferenca_justificada` |
| `ID_Usuario` | referência | |

### 3.4 Fluxo de geração

(1) **Seleção.** Para o período (empresa, SCP, competência), o ERP lê os lançamentos das contas com papel vigente em `Cad_Conta_Contabil_Papel_Efd`, pela competência do lançamento (`ID_Periodo_Referencia`) e **sem** os de encerramento (`ID_Tipo_Lancamento`). O estorno entra pelo próprio débito e crédito.

(2) **Agrupamento.** Segundo `Agrupar_Por`: aplicação financeira sai uma por conta e instituição, descoberta pela `ID_Conta_Contabil_Aplicacao` de `Cad_Conta_Bancaria`; JCP e crédito de fornecedor saem por participante; o que não tem agrupamento sai por lançamento. A instituição vira o `COD_PART` do F100 (o 0150 já existe no dicionário para qualquer participante).

(3) **Tributação.** O Motor de Regras resolve, por conta, regime do perfil fiscal e data: CST de PIS e de Cofins, alíquota (de `Cad_Aliquota`, pela D-N95), base do crédito, natureza da receita e `NAT_BC_CRED`. Nada disso fica no mapa.

(4) **Gravação.** O ERP cria ou atualiza `Mov_Operacao_Fiscal_Diversa` (receita e crédito) e `Mov_Apuracao_Pis_Cofins_Ajuste` (ajustes), e um item de `Mov_Apuracao_Tributo_Item` com `Origem_Tipo` = `operacao_fiscal_diversa`. Cada registro guarda `Valor_Gerado` (o que veio do razão) e, se o contador alterou, o `Valor` final com justificativa e usuário. As linhas de `Mov_Efd_Origem_Contabil` ligam tudo aos lançamentos.

(5) **Regeração.** Rodar de novo no mesmo período cria a execução seguinte, marca a anterior como `substituida` e **preserva os ajustes manuais** pela chave conta + instituição ou participante + CST + natureza. Ajuste cuja chave desapareceu fica pendente de decisão do contador.

(6) **Consolidações.** As receitas com CST 04 a 09 do F100 alimentam o M400/M410 e o M800/M810, que já são agrupamentos (doc 44, seção 5); o `COD_CTA` do M410 e do M810 vem da conta do item.

(7) **Fechamento.** O período congela com a conciliação gravada. Contabilidade reaberta depois **não muda o período congelado**; só a retificadora, pela regra do doc 44.

### 3.5 As quatro origens que você escolheu

| Origem | Papel | Registro | Como nasce |
|---|---|---|---|
| Receitas financeiras | `receita_financeira` | F100 (`IND_OPER` 1 ou 2); M400/M410 e M800/M810 quando sem incidência | Rendimento de aplicação por instituição; juros recebidos; JCP recebido; variação monetária e cambial conforme o critério do perfil (`Criterio_Variacao_Monetaria`, que já existe) |
| Outras receitas e ganhos | `outra_receita` | F100 | Aluguel sem nota, ganho na alienação de ativo, receita não operacional |
| Créditos sem nota fiscal | `credito_sem_nota` | F100 (`IND_OPER` 0) | Despesa ou encargo com direito a crédito que só existe no razão. O fornecedor sai do lote de origem quando há (título a pagar); se não houver, o contador completa no ajuste manual, e o fechamento fica bloqueado enquanto o `COD_PART` estiver vazio |
| Ajustes de base | `ajuste_base` e `ajuste_credito` | M215/M615 e M110/M510 (e o 1050 como agrupamento) | Conta de exclusão ou de estorno com código de ajuste; vai para `Mov_Apuracao_Pis_Cofins_Ajuste` com `Origem_Ajuste` = `contabil` |

O F120 e o F130 (depreciação e amortização) continuam saindo de `Cad_Ativo_Direito_Credito_Pis_Cofins`, porque a base do crédito de bem do ativo está no cadastro do bem, e não numa conta de resultado. O mapa não os substitui; a conciliação da conta de depreciação é que os confere.

### 3.6 O regime não é fixo

O documento 10 (seção 12) parte de que a receita financeira segue **cumulativa e sem crédito** enquanto PIS e Cofins existirem. Isso vale para parte das empresas. Para a que está no regime não cumulativo, a receita financeira tem tratamento próprio, com alíquotas reduzidas fixadas por decreto (Decreto 8.426/2015, a confirmar pelo contador), e o crédito sobre despesa financeira de certos encargos tem regra própria. Pelo critério que você fixou (regra legal é parâmetro, não código), o desenho **tira a premissa do código**: o Motor escolhe o tratamento pelo regime (`Incidencia_Pis_Cofins` do perfil fiscal), pela conta e pela vigência. Os valores entram com `Situacao_Dado` = provisório, até o contador validar (mecanismo do documento 43).

**Consequência para o documento 10:** a seção 12 passa a descrever só o caso do regime e da vigência que ela cita; o rendimento deixa de usar `Origem_Tipo` = `evento_conta_financeira` para PIS e Cofins e passa a `operacao_fiscal_diversa`. O evento continua existindo no Contas a Pagar e Receber e chega ao fiscal pelo lançamento que ele gera (`Mov_Conta_Contabil_Evento.ID_Lote`). Isso evita contar o rendimento duas vezes (uma por evento e outra pela conta). A alteração do texto do documento 10 só entra depois do seu "consolidar" (D-N100).

### 3.7 Reabertura da contabilidade

Se a contabilidade é reaberta depois da geração, `Mov_Saldo_Contabil.Data_Hora_Geracao` fica maior que `Data_Hora_Ultimo_Saldo_Lido` da execução vigente. O ERP então marca a execução como `desatualizada`, avisa o contador e **bloqueia o congelamento do período** até ele regerar ou aceitar a diferença com justificativa. O campo `Situacao_Geracao_Contabil` de `Mov_Efd_Contribuicoes_Periodo` (seção 8) mostra isso na tela do período.

## 4. ISS fixo trimestral da sociedade uniprofissional (SUP)

### 4.1 Fonte

A página da Prefeitura de São Paulo sobre o ISS das SUP (lida em 12/10/2026) diz: a SUP é a sociedade de profissionais da mesma atividade que prestam o serviço pessoalmente e assumem a responsabilidade profissional; o ISS é **trimestral**, com vencimentos em 10/04 (janeiro a março), 10/07, 10/10 e 10/01; o valor depende do **código do serviço, da faixa de receita fixada em lei e da quantidade de profissionais habilitados**, e é reajustado por IPCA (a página remete a uma tabela de valores desde 2004, que não está no projeto); a guia sai no Demonstrativo Unificado do Contribuinte (DUC), sem remessa pelo correio; a quantidade de profissionais se confere e se recalcula no próprio DUC; a declaração **D-SUP** deve ser entregue de 27/07 a 30/12/2026; quem foge do conceito de SUP paga a alíquota do art. 16 sobre a base do art. 14 da Lei 13.701/2003; podem somar-se a TFE e a TRSS. A página não trata de retenção nem de perda do benefício, e o documento 35 (seção da guia de ISS) já registra "sem retenção e sem crédito"; mantenho isso como parâmetro por município, a confirmar com o contador.

### 4.2 Desenho

O tipo de empresa **não é um valor fixo de `Cad_Empresa`**: o regime de ISS pertence a uma empresa *num município*, muda por ato (enquadramento, desenquadramento, exclusão) e tem vigência. Por isso a SUP entra como valor do regime de ISS, e qualquer município usa o mesmo mecanismo por parâmetro, com São Paulo como o primeiro carregado.

#### Cad_Empresa_Regime_Iss (nova, com vigência)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Empresa_Regime_Iss` e `_Versao` | identificadores | |
| `ID_Empresa` | referência (`Cad_Empresa`), identidade | |
| `ID_Municipio` | referência (`Cad_Municipio`), identidade | Onde o ISS é devido |
| `ID_Regime_Iss` | referência (`Cad_Classe_Sistema`, domínio aberto `regime_iss`) | Valores iniciais: normal, fixo_sociedade_profissionais (SUP), estimativa, simples_nacional, mei, isento_ou_imune, outro |
| `ID_Servico_Municipal` | referência (`Cad_Servico_Municipal`, documento 35), opcional | O código que define o valor no regime fixo |
| `Periodicidade_Recolhimento` | enumeração {mensal, trimestral, anual} | Trimestral na SUP de São Paulo |
| `Admite_Retencao_Na_Fonte` | booleano | Falso na SUP de São Paulo, a confirmar |
| `Admite_Credito_Iss` | booleano | Falso na SUP de São Paulo, a confirmar |
| `Ato_Enquadramento` | texto, opcional | Ato ou processo do enquadramento ou desenquadramento |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | |

Essa entidade é a fonte do **perfil do contribuinte** que o documento 35 já previa em `Cad_Autoridade_Fiscal_Atendimento` (valor `sociedade_uniprofissional`): o perfil de atendimento é derivado dela, e não digitado de novo. É também de onde a emissão da NFS-e tira o regime especial ou o tipo de tributação de cada leiaute, sem digitação.

#### Cad_Empresa_Profissional_Habilitado (nova, com vigência)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Profissional_Habilitado` e `_Versao` | identificadores | |
| `ID_Empresa` | referência (`Cad_Empresa`), identidade | |
| `ID_Participante` | referência (`Cad_Participante`), identidade | O profissional (pessoa física) |
| `ID_Empresa_Socio` | referência (`Cad_Empresa_Socio`), opcional | Quando o profissional é sócio |
| `ID_Conselho` | referência (`Cad_Classe_Sistema`, domínio aberto `conselho_profissional`) | OAB, CRM, CREA, CRC e outros |
| `Registro_Conselho` | código (até 30) | |
| `Presta_Servico_Pessoalmente` | booleano | Requisito do conceito de SUP |
| `ID_Municipio` | referência (`Cad_Municipio`), opcional | Quando a contagem é por município |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | A contagem por trimestre sai das vigências |

#### Cad_Iss_Fixo_Tabela (nova, com vigência)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Iss_Fixo_Tabela` e `_Versao` | identificadores | |
| `ID_Municipio` | referência (`Cad_Municipio`), identidade | |
| `ID_Servico_Municipal` | referência (`Cad_Servico_Municipal`), opcional | Quando o valor depende do código |
| `Faixa_Receita_Inicial`, `Faixa_Receita_Final` | número, opcionais | A faixa fixada em lei |
| `Valor_Por_Profissional` | número | Por período de recolhimento |
| `Periodicidade` | enumeração {mensal, trimestral, anual} | |
| `Indice_Reajuste` | texto, opcional | IPCA, na tabela de São Paulo |
| `Ato_Legal` | texto | Lei 13.701/2003 e o ato do reajuste |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga entra provisória até o contador validar |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | |

#### Mov_Iss_Fixo_Apuracao (nova)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Iss_Fixo_Apuracao` | identificador | |
| `ID_Empresa`, `ID_Municipio` | referências | |
| `Periodo_Inicio`, `Periodo_Fim` | datas | O trimestre |
| `ID_Iss_Fixo_Tabela` | referência (`Cad_Iss_Fixo_Tabela`) | A linha da tabela usada: rastreabilidade |
| `Quantidade_Profissionais` | número | Contagem do trimestre |
| `Valor_Por_Profissional` | número | Gravado, nunca recalculado |
| `Valor_Devido` | número | |
| `Data_Vencimento` | data | Vem do calendário de prazos (seção 6) |
| `Situacao` | enumeração {calculada, guia_emitida, paga, retificada, cancelada} | |
| `Numero_Guia` | código, opcional | O DUC |
| `ID_Titulo` | referência ao título a pagar, opcional | Liga ao Contas a Pagar |
| `Observacao` | texto, opcional | |

#### Mov_Iss_Fixo_Apuracao_Profissional (nova)

Os profissionais que entraram na contagem de cada trimestre: `ID_Iss_Fixo_Apuracao`, `ID_Profissional_Habilitado` e `Valor`. Serve à conferência no DUC (o "Detalhar").

### 4.3 Regras

O ISS fixo **não entra** na apuração por nota: a SUP emite a NFS-e sem ISS calculado, e a obrigação nasce do trimestre. Por isso a NFS-e consulta `Cad_Empresa_Regime_Iss` na data da prestação e escolhe o tratamento. O **vencimento** e a janela da **D-SUP** vêm de `Cad_Obrigacao_Prazo_Entrega` (seção 6). A **perda do enquadramento** é uma nova linha de vigência em `Cad_Empresa_Regime_Iss` (regime normal) e dispara alerta, porque passa a valer a alíquota do art. 16 sobre a base do art. 14 da Lei 13.701/2003, parâmetros que entram como o resto dos tributos municipais (D-N19). A TFE e a TRSS ficam fora deste desenho (pendência P46-04).

## 5. Cadastro de modelos de documento fiscal

### 5.1 Situação hoje

O modelo do documento é o domínio `modelo_documento_fiscal` de `Cad_Classe_Sistema`. Dois campos do dicionário apontam para ele (`Mov_Nota_Fiscal_Entrada.ID_Modelo_Documento` e `Mov_Nota_Fiscal_Saida.ID_Modelo_Documento`) e as propostas dos documentos 33 e 42 repetem o apontamento em nove e três linhas (séries, atendimento, leiaute, regra, documento fiscal e outras). O documento 43 carrega o domínio com a tabela 4.1.1, e o documento 44 acrescenta o 98 e o 99 só para F500, F550 e 1900.

### 5.2 Desenho

Seguindo a sua resposta, o modelo passa a ser **entidade própria**, e o código de cada obrigação deixa de ser o código do modelo: é **parâmetro** do modelo ou do *tipo* de modelo, com vigência.

#### Cad_Modelo_Documento_Fiscal (nova, com vigência)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Modelo_Documento` e `_Versao` | identificadores | |
| `Codigo_Interno` | código (até 20), identidade | Estável no ERP; não depende de nenhuma obrigação |
| `Descricao` | texto | |
| `ID_Tipo_Modelo` | referência (`Cad_Classe_Sistema`, domínio aberto `tipo_modelo_documento`) | nota de mercadoria, nota de serviço, transporte, comunicação, energia, água e gás, cupom fiscal, passagem, outro |
| `Eletronico` | booleano | |
| `Possui_Motor_Emissao` | booleano | Verdadeiro nos modelos que o ERP emite (55, 65, 57, 58 e a NFS-e); o 75 (NFAg) é **falso** e o 62 (NFCom) **permanece verdadeiro por reserva**, porque a NFCom e a NFAg são só de entrada (D-N141, documento 60); a diferença entre NF-e e NFC-e continua no motor de emissão (D-N23) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | |

#### Cad_Modelo_Documento_Fiscal_Codigo (nova, com vigência)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Modelo_Codigo` e `_Versao` | identificadores | |
| `ID_Modelo_Documento` | referência (`Cad_Modelo_Documento_Fiscal`), opcional | Código específico de um modelo |
| `ID_Tipo_Modelo` | referência (`Cad_Classe_Sistema`, domínio `tipo_modelo_documento`), opcional | Código padrão de todo o tipo. **Um dos dois é obrigatório** (a regra é a do Motor: o modelo vence o tipo) |
| `ID_Obrigacao` | referência (`Cad_Obrigacao_Acessoria`) | EFD-Contribuições, EFD ICMS/IPI, Reinf, DIMOB e outras |
| `Campo_Destino` | código (até 40) | `COD_MOD` na EFD; o tipo de documento no Reinf (R-2010) |
| `Registros_Aplicaveis` | texto, opcional | F500, F550 e 1900, por exemplo |
| `Codigo` | código (até 10) | O valor do arquivo |
| `Fonte` | texto | Tabela e versão, ou "informado por Alberto em 12/10/2026" |
| `Situacao_Dado` | enumeração {provisorio, validado} | |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | |

Assim, "o 03 da nota de serviço" é **uma linha**: `Campo_Destino` = COD_MOD, `ID_Tipo_Modelo` = nota de serviço, `Codigo` = 03, `Fonte` = sua resposta, `Situacao_Dado` = provisório. Se a RFB trocar o código ou criar outro, é linha nova com vigência. O tipo de documento do Reinf (R-2010) é outra linha, **ainda sem valor** (Q-1, segunda metade, sem resposta): o campo fica vazio e o evento não é gerado sem ele.

### 5.3 O que muda nas outras propostas

Todos os `ID_Modelo_Documento` que apontavam para `Cad_Classe_Sistema` (domínio `modelo_documento_fiscal`) passam a apontar para `Cad_Modelo_Documento_Fiscal`: os dois campos já existentes no dicionário, os nove dos documentos 33, os três do documento 42 e os que os documentos 40, 41, 43 e 44 repetem por nome. O domínio `modelo_documento_fiscal` deixa de existir (o total de domínios do documento 33 cai de 121 para 120, a recontar). A carga do documento 43 passa a ser: 39 modelos para `Cad_Modelo_Documento_Fiscal` e uma linha de `COD_MOD` por modelo em `Cad_Modelo_Documento_Fiscal_Codigo`.

### 5.4 O 03 e a fonte

A tabela 4.1.1 do projeto (`GLOBAL_MODELOS`, versão 7) tem 39 modelos e **não tem 03 nem NFS-e**. O documento 44 cita 98 (NFS-e municipal) e 99 (outros documentos) para F500, F550 e 1900. Registro o 03 como **informado por você**, provisório, e abro a pendência P46-01: qual tabela ou registro usa o 03, e se o 98 do documento 44 vale para os registros que o 03 não cobre.

## 6. Calendário de prazos (D-N40)

### 6.1 O que já existe e o que falta

Conferi o dicionário e o documento 43 antes de desenhar, e o desenho **reaproveita** o que já há:

| Peça | Situação | Serve para |
|---|---|---|
| `Cad_Obrigacao_Acessoria` | No dicionário: só `Codigo`, `Descricao` e vigência. **Não tem data** | A obrigação em si. Cada opção, cancelamento e recolhimento vira uma linha (por exemplo ISS_FIXO_SUP, D_SUP, OPCAO_REGIME_REGULAR_IBS_CBS, CANCELAMENTO_REGIME_REGULAR, OPCAO_COOPERATIVA, HABILITACAO_SUBVENCAO), com vigência. É onde você pediu para guardar |
| `Cad_Regra_Vencimento` | No dicionário: regra de data com `Finalidade` {pagamento, entrega_declaracao}, referência (fim do mês, do trimestre, do decêndio...), meses de deslocamento, dia fixo, mês fixo, dia útil e tratamento de dia não útil | Prazos que seguem uma regra: o ISS fixo da SUP (dia 10 depois do fim do trimestre) é uma linha desta |
| `Cad_Obrigacao_Prazo_Entrega` | Proposta do documento 43 (D-N77, respondida "como recomendado"): data limite publicada por obrigação e competência, que vale mais que a regra | Prazos de data fixa: a janela de opção de 01/09 a 30/09/2026 e o fim de 31/10/2026 das cooperativas |
| `Mov_Obrigacao_Prazo_Empresa` | **Não existe** | A situação do prazo para cada empresa, que acende e apaga o alerta e liga o prazo à decisão tomada |

A recomendação do documento 36 ("sem entidade nova") não funcionava pelo motivo acima, e uma entidade nova só para prazos **repetiria** `Cad_Regra_Vencimento` e `Cad_Obrigacao_Prazo_Entrega`. Por isso a proposta tem **uma entidade nova** e quatro alterações.

### 6.2 Alterações

| Entidade | Alteração | Motivo |
|---|---|---|
| `Cad_Regra_Vencimento` | `Finalidade` ganha `opcao` e `cancelamento_opcao`; `Origem_Declaracao` ganha `iss_fixo_sociedade_profissionais`, `regime_ibs_cbs_simples`, `cooperativa_regime_especifico` e `subvencao_investimento`; campo novo `Dias_Antecedencia_Alerta` (número, opcional) | Prazo de opção e de recolhimento da SUP por regra, com aviso |
| `Cad_Obrigacao_Prazo_Entrega` (doc 43) | `Tipo_Prazo` {entrega, opcao, cancelamento_opcao, habilitacao, outro}, entrando na identidade; `Data_Inicio_Janela` (data, opcional); `Pode_Ser_Prorrogado` (booleano); `Dias_Antecedencia_Alerta` (número, opcional) | Janela de opção (início e fim) e prazo que o órgão pode adiar (cancelamento em 30/11) |
| `Cad_Obrigacao_Acessoria` | Sem campo novo; linhas novas de carga (lista acima) | Guardar as obrigações |
| Domínio `perfil_prazo` | Novo, em `Cad_Classe_Sistema` | Regime, tipo de empresa ou UF a que o prazo se aplica |

#### Mov_Obrigacao_Prazo_Empresa (nova)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Prazo_Empresa` | identificador | |
| `ID_Obrigacao` | referência (`Cad_Obrigacao_Acessoria`) | |
| `Origem_Prazo_Tipo` e `ID_Origem_Prazo` | enumeração {regra_vencimento, prazo_entrega} e referência genérica | De onde vem a data: `Cad_Regra_Vencimento` ou `Cad_Obrigacao_Prazo_Entrega` |
| `ID_Empresa` | referência (`Cad_Empresa`) | |
| `ID_Perfil_Aplicavel` | referência (`Cad_Classe_Sistema`, domínio aberto `perfil_prazo`), opcional | Regime, tipo de empresa ou UF; decide a quem o prazo vale |
| `Competencia` | competência, opcional | |
| `Data_Limite` | data | Calculada na criação e gravada |
| `Situacao` | enumeração {pendente, cumprido, perdido, dispensado, nao_aplicavel} | |
| `Decisao` | enumeração {optou, nao_optou, cancelou, manteve, nao_se_aplica}, opcional | Para prazos de opção |
| `Origem_Decisao_Tipo` e `ID_Origem_Decisao` | enumeração e referência genérica, opcionais | O registro que guarda a decisão com vigência: `Cad_Participante_Regime_Ibs_Cbs`, `Cad_Empresa_Regime_Iss`, a opção da cooperativa |
| `ID_Comprovante` | referência (`Cad_Documento`), opcional | Recibo ou comprovante |
| `Data_Cumprimento` | data, opcional | |
| `ID_Usuario` | referência, opcional | |

**O cálculo lê a decisão, não o prazo.** O imposto e o crédito consultam o registro com vigência que a decisão criou (por exemplo, `Cad_Participante_Regime_Ibs_Cbs` para o regime regular de IBS e CBS no Simples). O prazo só garante que a decisão seja tomada; a janela que fecha sem decisão vira `perdido`, e o cálculo segue o regime padrão, com a perda registrada. O alerta é gerado pelo aplicativo a partir de `Mov_Obrigacao_Prazo_Empresa` (não há motor de alertas no dicionário; os tipos de notificação existentes são de e-mail do participante).

### 6.3 Carga inicial

| Obrigação | Prazo | Onde fica | Situação em 12/10/2026 |
|---|---|---|---|
| Opção pelo Simples e pelo regime regular de IBS e CBS (1º semestre de 2027) | 01/09 a 30/09/2026 | `Cad_Obrigacao_Prazo_Entrega`, tipo opcao | **Fechada** |
| Cancelamento do regime regular de IBS e CBS no Simples (1º semestre de 2027) | 02/11 a 30/11/2026; pode ser prorrogado | `Cad_Obrigacao_Prazo_Entrega`, tipo cancelamento_opcao | Abre no início de novembro |
| Opção pelo regime regular de IBS e CBS (2º semestre de 2027) | 01/03 a 31/03/2027, cancelável até 31/05 | `Cad_Obrigacao_Prazo_Entrega`, dois prazos | Futura |
| Opção das cooperativas (regime específico de IBS e CBS) | 01/09 a 31/10 do ano anterior; para 2027, **31/10/2026** | `Cad_Obrigacao_Prazo_Entrega`, tipo opcao | **Aberta**: 19 dias |
| ISS fixo da SUP, São Paulo | 10/04, 10/07, 10/10 e 10/01 | `Cad_Regra_Vencimento`: fim do trimestre, 1 mês, dia fixo 10 | Próximo: 10/01/2027 (o de 10/10 já passou) |
| D-SUP, São Paulo | 27/07 a 30/12/2026 | `Cad_Obrigacao_Prazo_Entrega`, tipo entrega | **Aberta** |

As datas vêm das fontes oficiais lidas (documentos 35 e 36 e a página da SUP). As do 2º semestre dependem de publicação da CGSN e entram com `Pode_Ser_Prorrogado` verdadeiro. Os prazos são provisórios até o contador validar (`Situacao_Dado`, como o resto do documento 43).

## 7. Integra Contador (P-18)

A configuração por empresa já existe no documento 33 (`Cad_Integra_Contador_Configuracao`), e a empresa sem ela usa o portal. Você decidiu **considerar a contratação e manter sempre a saída manual**. O desenho:

(1) **Contratação.** Continua prevista, por empresa, pela configuração do documento 33. O que falta para o desenho técnico do canal são as páginas do catálogo do Serpro (encerrar apuração do MIT, transmitir declaração, consultar XML); o manual do PGDAS-D não o menciona. Pendência P46-05, com o material faltante.

(2) **Relatório de conferência e de preenchimento.** Para todo serviço que o Integra Contador cobre (PGDAS-D, DAS, DEFIS, DASN-SIMEI, MIT e DCTFWeb), o ERP gera **antes do envio** um relatório com os valores a conferir e, **na falha do canal**, um relatório na ordem dos campos do portal, para digitação. O arquivo é gravado em `Cad_Documento` e ligado à tentativa por `ID_Documento_Envio`, que já existe em `Mov_Simples_Transmissao`.

(3) **Contingência.** Após o limite de tentativas (parâmetro) com `erro_comunicacao`, a tentativa passa a `aguardando_manual`; o usuário digita no portal e registra o recibo (situação `registrada_manual`, que já existe). Dois campos entram: `Motivo_Canal_Manual` {sem_contrato, fora_do_ar, servico_indisponivel_para_a_empresa} em `Mov_Simples_Transmissao` e a situação nova `aguardando_manual`. O MIT e o DCTFWeb já têm entidades próprias de transmissão (documento 15); o mesmo par de campos vale para elas.

(4) **Prazo.** Quando o canal cai perto do vencimento, o alerta de `Mov_Obrigacao_Prazo_Empresa` mostra o prazo e a contingência.

## 8. Recibo e hash das escriturações SPED (G-11)

### 8.1 O que o documento 33 já tem

`Mov_Escrituracao_Arquivo` guarda, para EFD ICMS/IPI, EFD-Contribuições, ECD, ECF, DIMOB e DeSTDA: período, finalidade (original ou substituta), versão do leiaute, arquivo (`ID_Documento_Arquivo`), `Hash`, resultado do validador, `Numero_Recibo`, data e hora da transmissão, `ID_Arquivo_Substituido`, certificado e status. Ou seja, **o recibo e o hash já têm lugar**. Sua resposta confirma que ficam guardados e que o hash serve à retificação.

### 8.2 O que falta para a retificação funcionar

Na retificação da ECD e da ECF, o programa validador pede o recibo (e, no arquivo, o hash) da escrituração anterior. O ERP deve preencher isso sozinho, sem o usuário procurar o recibo antigo. Cinco campos entram em `Mov_Escrituracao_Arquivo`:

| Campo | Tipo | Descrição |
|---|---|---|
| `Hash_Escrituracao` | código (até 64), opcional | O hash que consta do recibo da Receita para a escrituração aceita, distinto do `Hash` do arquivo gerado (cópia do conteúdo no ERP, para detectar alteração). A retificadora usa este |
| `ID_Documento_Recibo` | referência (`Cad_Documento`), opcional | O recibo de entrega em PDF ou XML, como veio da Receita |
| `Data_Hora_Recibo` | data/hora, opcional | Quando a Receita aceitou |
| `Numero_Recibo_Anterior` | código, opcional | Cópia do recibo do arquivo substituído, gravada na criação da retificadora (evita ler o arquivo anterior toda vez) |
| `Hash_Escrituracao_Anterior` | código (até 64), opcional | Idem para o hash |

**Regras.** (a) Um arquivo `transmitido` sem recibo fica `pendente_recibo` e **não pode ser substituído**. (b) A retificadora nasce com `ID_Arquivo_Substituido`, `Numero_Recibo_Anterior` e `Hash_Escrituracao_Anterior` copiados do arquivo aceito mais recente da mesma obrigação, empresa e período. (c) Hash e recibo, depois de gravados, são imutáveis (como o resto do período fechado). (d) Para a DIMOB, o motivo "cancelamento" já previsto no documento 33 continua valendo.

### 8.3 Blocos X, Y e W da ECF

Sem resposta. O documento 32 anotou: Y600 existe no dicionário; os blocos X (informações econômicas e participações no exterior), Y (outras informações) e W (país a país) dependem do perfil da empresa e do leiaute da ECF, e a conferência do perfil de ECF continua em aberto (G-11, segunda metade). Fica como pendência P46-09 e **não entra na revisão 3** sem a sua decisão.

### 8.4 DES-IF: envio só por arquivo (P-DESIF-3)

O canal da DES-IF é **o arquivo**: o ERP gera o arquivo no modelo nacional, assina (p7s), o usuário o envia no portal da Prefeitura e o ERP registra o protocolo e o recibo em `Mov_Escrituracao_Arquivo`. É o que o documento 39 já previa como padrão; agora é decisão sua. Consequências: (a) não há `Cad_Autoridade_Fiscal_Servico` de webservice para a DES-IF, só o endereço do portal como informação; (b) as tentativas de envio não existem, só o registro manual do protocolo (`Status` do arquivo, mais os campos da seção 8.2); (c) se a Prefeitura publicar uma API depois, ela entra como linha de `Cad_Autoridade_Fiscal_Servico`, sem entidade nova. Os campos de recibo e de hash da seção 8.2 valem também para a DES-IF e para a DeSTDA.

## 9. Subvenções para investimento (Lei 14.789/2023) — G-12

### 9.1 O que a fonte diz

Uma fonte secundária lida em 12/10/2026 (Econet Editora, sobre a habilitação) diz: a Lei 14.789/2023 deixou de excluir as subvenções para investimento da incidência de IRPJ, CSLL, PIS e Cofins a partir de 2024, e criou o **crédito fiscal** para compensar em parte; só usa o crédito a pessoa jurídica do **lucro real**, **habilitada** pela Receita Federal (IN RFB nº 2.170, de 02/01/2024, **a conferir; a fonte hesita entre 2023 e 2024**); a alíquota é de 25%; a base são as receitas de subvenção ligadas à implantação ou à expansão do empreendimento, **reconhecidas depois do protocolo do pedido de habilitação**, e só entram as relativas a depreciação, amortização, exaustão ou locação e arrendamento de bens de capital do projeto já computadas na base do IRPJ e da CSLL; os requisitos são subvenção concedida por ente federativo, ato concessivo anterior à implantação ou à expansão e ato com condições e contrapartidas expressas; a habilitação é feita no e-CAC, com cópia do ato e adesão ao Domicílio Tributário Econômico, e exige regularidade fiscal federal; **o crédito deve aparecer na ECF**. O texto não trata de prazos, compensação, ressarcimento, reserva de incentivos nem LALUR. Essas lacunas viram parâmetro e pendência (P46-10 e P46-11), e não valor fixo.

### 9.2 O que o dicionário já tem

O LALUR (`Cad_Lalur_Tabela_Dinamica`, `Mov_Lalur_Lancamento_Parte_A`, `Cad_Lalur_Conta_Parte_B` e `Mov_Lalur_Parte_B_Movimento`) já recebe adição, exclusão e conta da parte B por tabela parametrizada. `Mov_Credito_Fiscal` e `Mov_Credito_Fiscal_Aplicacao` já guardam crédito, status (escriturado, confirmado, glosado) e o uso por compensação (`ID_Perdcomp`). O que falta é **o ato concessivo e a habilitação** e a **apuração do crédito por período**.

### 9.3 Desenho

#### Cad_Subvencao_Investimento (nova, com vigência)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Subvencao` e `ID_Subvencao_Versao` | identificadores | |
| `ID_Empresa` | referência (`Cad_Empresa`), identidade | |
| `ID_Participante_Concedente` | referência (`Cad_Participante`) | O ente federativo |
| `Numero_Ato_Concessivo` | código (até 60) | |
| `Data_Ato_Concessivo` | data | Deve ser anterior à implantação ou à expansão |
| `ID_Documento_Ato` | referência (`Cad_Documento`) | Cópia do ato |
| `Descricao_Empreendimento` | texto | |
| `ID_Dimensao_Valor_Projeto` | referência (`Cad_Dimensao_Contabil_Valor`), opcional | Liga ao projeto ou centro de custo que recebe a subvenção (dimensão contábil) |
| `Contrapartidas` | texto | Condições do ato |
| `Data_Protocolo_Habilitacao` | data, opcional | A base só conta receita reconhecida depois dela |
| `Numero_Habilitacao` | código, opcional | |
| `Situacao_Habilitacao` | enumeração {em_preparo, protocolada, deferida, indeferida, cancelada} | |
| `Percentual_Credito` | referência (`Cad_Aliquota`), opcional | A alíquota do crédito como parâmetro com vigência (25% pela fonte) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | |

#### Mov_Subvencao_Investimento_Periodo (nova)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Subvencao_Periodo` | identificador | |
| `ID_Subvencao` | referência (`Cad_Subvencao_Investimento`) | |
| `ID_Apuracao_Irpj` | referência (`Mov_Apuracao_Irpj_Csll`) | O período do lucro real |
| `Receita_Subvencao_Reconhecida` | número | Total reconhecido no período |
| `Receita_Subvencao_Elegivel` | número | Parte ligada a depreciação, amortização, exaustão ou locação do bem do projeto e já computada na base |
| `Base_Credito` | número | Gravado, nunca recalculado |
| `Percentual_Aplicado` | número | |
| `Valor_Credito` | número | |
| `ID_Credito` | referência (`Mov_Credito_Fiscal`), opcional | O crédito gerado; a compensação segue por `Mov_Credito_Fiscal_Aplicacao` |
| `ID_Lalur_Lancamento` | referência (`Mov_Lalur_Lancamento_Parte_A`), opcional | A exclusão ou adição correspondente |
| `ID_Lancamento` | referência (`Mov_Lancamento`), opcional | O lançamento contábil da receita |
| `Situacao` | enumeração {calculada, confirmada, glosada} | |
| `Observacao` | texto, opcional | |

### 9.4 Regras

(1) **Só lucro real.** A subvenção só gera crédito se `Regime_Aplicado` da apuração for `lucro_real` e a habilitação estiver `deferida`; sem isso o ERP calcula o valor mas não o confirma.

(2) **Antes do protocolo, nada.** Receita reconhecida **antes** de `Data_Protocolo_Habilitacao` não entra na base.

(3) **Crédito pelo que já existe.** O crédito vira linha de `Mov_Credito_Fiscal` (com `Origem` nova `subvencao_investimento`, `ID_Imposto` = IRPJ) e a utilização por compensação usa `Mov_Credito_Fiscal_Aplicacao` e `Mov_Perdcomp`, já existentes. As regras de prazo, de ressarcimento e de correção ficam como parâmetro com vigência, até o contador confirmar.

(4) **LALUR.** As linhas da parte A que a subvenção exige (exclusão ou adição, e a reserva) entram como linhas de `Cad_Lalur_Tabela_Dinamica`, carregadas pelo contador; o ERP não fixa o código do registro da ECF.

(5) **ECF.** O crédito sai na ECF a partir de `Mov_Subvencao_Investimento_Periodo`; o registro e o bloco entram pela conferência do perfil de ECF (P46-09), sem desenho de arquivo agora.

(6) **Prazo e alerta.** O prazo do pedido de habilitação, se houver, entra em `Cad_Obrigacao_Prazo_Entrega` (seção 6), como o resto dos prazos de opção.

## 10. Alterações em entidades existentes e em propostas

| Entidade | Alteração | Motivo | Seção |
|---|---|---|---|
| `Mov_Operacao_Fiscal_Diversa` (doc 44) | `Origem_Operacao` {manual, contabil_automatica, contabil_ajustada, importacao}; `ID_Conta_Contabil`; `ID_Instituicao_Financeira` (opcional); `Valor_Gerado`; `Justificativa_Ajuste`; `ID_Usuario_Ajuste` | Geração pelo razão com ajuste manual | 3.3 |
| `Mov_Apuracao_Tributo_Item` | `Origem_Tipo` ganha `operacao_fiscal_diversa` (se ainda não estiver nos seis valores do doc 44); `evento_conta_financeira` deixa de ser usado para PIS e Cofins | Evitar contar duas vezes (D-N100) | 3.6 |
| `Mov_Apuracao_Pis_Cofins_Ajuste` (doc 44) | `Origem_Ajuste` {manual, contabil} | Ajuste nascido de conta | 3.5 |
| `Mov_Efd_Contribuicoes_Periodo` (doc 44) | `Situacao_Geracao_Contabil` {atualizada, desatualizada, nao_aplicavel} | Reabertura da contabilidade | 3.7 |
| `Mov_Nota_Fiscal_Entrada` e `Mov_Nota_Fiscal_Saida` | `ID_Modelo_Documento` passa a apontar para `Cad_Modelo_Documento_Fiscal` | Cadastro de modelos | 5.3 |
| Entidades dos documentos 33, 40, 41, 42, 43 e 44 | Mesmo apontamento, onde citam o modelo | Cadastro de modelos | 5.3 |
| `Cad_Autoridade_Fiscal_Atendimento` (doc 35) | Perfil `sociedade_uniprofissional` passa a ser derivado de `Cad_Empresa_Regime_Iss` | Fonte única | 4.2 |
| `Mov_Simples_Transmissao` (doc 33) | `Motivo_Canal_Manual`; situação `aguardando_manual` | Contingência manual | 7 |
| MIT e DCTFWeb (transmissão, doc 15) | Mesmos dois campos | Contingência manual | 7 |
| Domínio `modelo_documento_fiscal` | Sai de `Cad_Classe_Sistema` | Cadastro de modelos | 5.3 |
| Domínios novos | `regime_iss`, `conselho_profissional`, `tipo_modelo_documento`, `perfil_prazo` | | 4, 5, 6 |
| `Mov_Escrituracao_Arquivo` (doc 33) | `Hash_Escrituracao`, `ID_Documento_Recibo`, `Data_Hora_Recibo`, `Numero_Recibo_Anterior`, `Hash_Escrituracao_Anterior`; situação `pendente_recibo` | Retificação com recibo e hash | 8.2 |
| `Mov_Credito_Fiscal` | `Origem` ganha `subvencao_investimento` (hoje {apuracao_automatica, cadastro_manual}) | Crédito da Lei 14.789 | 9.4 |
| `Cad_Lalur_Tabela_Dinamica` | Linhas novas de carga (subvenção), sem campo novo | LALUR da subvenção | 9.4 |
| `Mov_Perdcomp` | Sem alteração; recebe a compensação do novo crédito | | 9.4 |
| `Cad_Regra_Vencimento` | `Finalidade` {opcao, cancelamento_opcao}, `Origem_Declaracao` com 4 valores novos e `Dias_Antecedencia_Alerta` | Prazos de opção e ISS fixo da SUP | 6.2 |
| `Cad_Obrigacao_Prazo_Entrega` (doc 43) | `Tipo_Prazo` (na identidade), `Data_Inicio_Janela`, `Pode_Ser_Prorrogado`, `Dias_Antecedencia_Alerta`; também recebe o prazo de habilitação da subvenção, se houver | Janelas de opção | 6.2 e 9.4 |
| `Cad_Obrigacao_Acessoria` | Sem campo novo; linhas novas de carga | Guardar as obrigações (D-N40) | 6.2 |
| DES-IF (doc 39) | Sem alteração: a pergunta P-DESIF-3 fecha com "não há API" | Seção 8.4 | 8.4 |
| Documento 10, seção 12 | Reescrever depois do "consolidar" (regime e vigência no lugar da premissa fixa) | Seção 3.6 | 3.6 |

## 11. Dúvidas e dependências

| Nº | Dúvida | Quem confirma | Se não responder |
|---|---|---|---|
| P46-01 | Qual tabela ou registro usa o COD_MOD 03 para nota de serviço? O 98 (NFS-e municipal) do documento 44 continua valendo para F500, F550 e 1900? | Alberto ou contador | O 03 entra provisório, como informado; o 98 fica como está |
| P46-02 | Tipo de documento do Reinf (R-2010) da NFTS e da NFS-e | Alberto ou contador | Linha de parâmetro vazia; o evento não é gerado |
| P46-03 | Tratamento de PIS e Cofins da receita financeira por regime (cumulativo e não cumulativo) e crédito sobre despesa financeira | Contador | Parâmetros provisórios; nada é fechado antes da validação |
| P46-04 | TFE e TRSS da SUP entram no recolhimento? | Contador ou Prefeitura | Fora do desenho |
| P46-05 | Páginas do catálogo do Integra Contador (MIT, transmitir declaração, consultar XML) | Alberto | Só o relatório de conferência e a saída manual |
| P46-06 | Tabela de valores do ISS fixo da SUP (São Paulo, desde 2004, reajustada por IPCA) | Alberto | Sem carga; entra quando houver a tabela |
| P46-07 | O crédito sem nota precisa do fornecedor: de onde vem quando o lote não tem título? | Contador | Preenchimento manual obrigatório no ajuste |
| P46-08 | Retenção e crédito de ISS na SUP em outros municípios | Contador | Parâmetro falso por padrão, por município |
| P46-09 | Blocos X, Y e W da ECF: quais o perfil da Mlegate e dos clientes exige (leiaute 12.1.0 a conferir)? | Alberto e contador | Fora da revisão 3 |
| P46-10 | Subvenção: prazo de habilitação, de utilização, regras de compensação e de ressarcimento, e a IN RFB que vale (2.170/2023 ou 2024) | Contador | Parâmetros vazios; o crédito é calculado e não confirmado |
| P46-11 | Subvenção: quais linhas do LALUR e qual registro da ECF recebem a exclusão, a reserva e o crédito | Contador | Sem carga; o contador cadastra as linhas |
| P46-12 | A Mlegate tem subvenção concedida hoje? Qual ente, qual ato, qual empreendimento? | Alberto | Sem cadastro inicial |

## 12. Decisões para Alberto

A numeração segue a D-N95. Nada é consolidado antes da sua resposta.

| Nº | Decisão | Recomendação | Situação |
|---|---|---|---|
| D-N96 | Cadastro de modelos com duas entidades (`Cad_Modelo_Documento_Fiscal` e `Cad_Modelo_Documento_Fiscal_Codigo`, código por modelo ou por tipo de modelo, com vigência) substituindo o domínio `modelo_documento_fiscal`? | **Sim** | Direção sua; falta a confirmação do desenho |
| D-N97 | Prazos de opção e cancelamento: reaproveitar `Cad_Regra_Vencimento` e `Cad_Obrigacao_Prazo_Entrega` (4 alterações) e criar só `Mov_Obrigacao_Prazo_Empresa`, com as obrigações como linhas de `Cad_Obrigacao_Acessoria`? Alternativa: campos de data dentro de `Cad_Obrigacao_Acessoria` (um prazo por linha, sem regra nem janela) | **Reaproveitar e criar uma entidade** | Direção sua ("guardar"); falta a forma |
| D-N98 | SUP e ISS fixo: 5 entidades (regime de ISS por empresa e município, profissionais habilitados, tabela de valores, apuração trimestral e linhas por profissional)? | **Sim** | Direção sua; falta a confirmação do desenho |
| D-N99 | Mapa de conta para papel na EFD (`Cad_Conta_Contabil_Papel_Efd`) e geração com ajuste manual, com a tributação resolvida pelo Motor de Regras e não pelo mapa? | **Sim** | Direção sua; falta a confirmação do desenho |
| D-N100 | O rendimento de aplicação deixa de usar `evento_conta_financeira` para PIS e Cofins e passa a `operacao_fiscal_diversa`, e o documento 10 (seção 12) é reescrito depois do "consolidar"? | **Sim**, para não contar o rendimento duas vezes e deixar o regime como parâmetro | Aberta |
| D-N101 | Conciliação por conta (`Mov_Efd_Conciliacao_Contabil`) gravada no fechamento, com fechamento bloqueado se houver diferença sem justificativa? | **Sim, com bloqueio** (o contador pode justificar) | Aberta |
| D-N102 | Reabertura da contabilidade marca a geração como `desatualizada` e bloqueia o congelamento do período até regerar ou justificar? | **Sim** | Aberta |
| D-N103 | Integra Contador: relatório de conferência antes do envio e relatório de digitação na falha, com `aguardando_manual` após o limite de tentativas (parâmetro)? | **Sim** | Direção sua; falta a confirmação do detalhe |
| D-N104 | `Mov_Escrituracao_Arquivo` ganha 5 campos de recibo e hash e a regra "sem recibo, não retifica" (seção 8)? | **Sim** | Direção sua ("guardar o recibo e salvar o hash"); falta a confirmação dos campos |
| D-N105 | Subvenções: 2 entidades novas (`Cad_Subvencao_Investimento`, `Mov_Subvencao_Investimento_Periodo`) mais `Origem` nova em `Mov_Credito_Fiscal` e linhas no LALUR (seção 9)? | **Sim**, com o contador validando percentual, prazos e linhas | Direção sua ("sim, aplica-se"); falta o detalhe |

**Posso consolidar?**

## 13. Conferência

(a) Nenhum nome de entidade nova existe no `model.json` nem repete nome de outra proposta dos documentos 33 a 45; (b) toda entidade citada existe no `model.json` ou numa proposta dos documentos 33 a 45; (c) as 14 entidades novas são 4 (contabilidade), 5 (SUP), 2 (modelos), 1 (prazos) e 2 (subvenção); o recibo e o hash não criam entidade; (d) as datas da seção 6.2 vêm das fontes lidas e as de novembro e de março estão como prazo de órgão, não como certeza; (e) o documento **não altera** o dicionário; a seção 3.6 deixa registrado o que muda no documento 10 só após a sua resposta. O que não está confirmado e depende de contador ou de fonte está na seção 9.

# Origem: documento 226

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência das Fontes Oficiais Pendentes e a NT 13/2026 da EFD-Contribuições — Documento 226

*Você escolheu conferir nas fontes oficiais os três pontos que ficaram como leitura minha na revisão 46 (C21, C25 e C258). A conferência fechou os três e achou uma coisa que você não tinha pedido: a **Nota Técnica EFD-Contribuições nº 13/2026**, de novembro de 2026, que muda o leiaute da EFD-Contribuições para 2027 e contradiz em parte a resposta do contador à C25. **Nada foi aplicado ao dicionário, às cargas ou ao DDL**: as propostas esperam as suas respostas (seção 6) e o seu "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| Ponto | O que a fonte diz | Efeito no dicionário |
|---|---|---|
| **C21** (limite da CSLL no presumido; MP 1.303/2025) | A **MP 1.303/2025 perdeu a eficácia em 08/10/2025** (Ato Declaratório do Presidente da Mesa do Congresso nº 67, de 14/10/2025). O limite de R$ 5 milhões vem da **LC 224/2025, art. 4º, § 5º**; a Receita confirma R$ 1,25 milhão por trimestre e **R$ 3,75 milhões para a CSLL em 2026** (perguntas e respostas da Receita, itens 11 a 13) | Posso trocar a leitura minha por fonte oficial e validar as linhas da CSLL (Q226-5) |
| **C25** (fim da EFD-Contribuições) | O ato é a **Nota Técnica EFD-Contribuições 011/2026** (orientativa, da Receita) e, depois, a **NT 13/2026**. Nenhuma das duas fixa data de fim: a EFD **continua em 2027** para o regime de caixa, os saldos credores e os créditos presumidos da CBS. **Não é uma IN** | O contador disse "a princípio deixa de existir": a Receita diz que **não deixa**. Proposta de texto e de gatilhos (Q226-4) |
| **C258** (potência em kW na nota) | O grupo de veículo novo da NF-e (`veicProd`) tem **só a potência em CV** (`pot`); não achei campo em kW | O kW continua vindo da ficha (Inmetro); o cv da nota continua só como aviso. **Nenhuma mudança** |
| **NT 13/2026** (novo) | Registros novos 1950, 1959, F159 e 1980; F150 redefinido para o estoque de abertura da CBS; tabela nova de descrição do estoque | 4 mudanças em campos e 1 entidade nova propostas (seção 5) |

## 2. C21: o limite da CSLL e a MP 1.303/2025

**A MP caducou.** O Ato Declaratório do Presidente da Mesa do Congresso Nacional nº 67, de 14/10/2025 (DOU de 15/10/2025, seção 1, página 3), declara que a MP 1.303, de 11/06/2025 ("tributação de aplicações financeiras e ativos virtuais"), teve a vigência encerrada em 08/10/2025; a Câmara tinha retirado a MP de pauta por 251 votos a 193. As fontes que li não dizem que a MP tratasse do lucro presumido; **a regra do acréscimo de 10% e do limite está na LC 224/2025**, que o dicionário já cita (documento 51). A leitura minha de que "a MP não mexe no limite" fica então sem efeito: a MP não existe mais e o limite não vem dela.

**O que a Receita publicou** (perguntas e respostas "Redução dos Incentivos e Benefícios Tributários", versão 2, itens 11 a 14; li cerca de três quartos do texto):

| Dado | Valor | Item |
|---|---|---|
| Limite anual de receita bruta | R$ 5.000.000, com base no art. 4º, § 5º, da LC 224/2025 | 11 e 11.1 |
| Limite por trimestre | R$ 1.250.000 (para o IRPJ e para a CSLL) | 11 |
| IRPJ | acréscimo desde o 1º trimestre de 2026 | 12 |
| CSLL | acréscimo desde o 2º trimestre de 2026; **limite de 2026 de R$ 3.750.000** (três quartos do anual) | 12 e 13 |
| Receitas que contam | só as sujeitas ao percentual de presunção; receitas financeiras e ganhos de capital ficam de fora | 11.1 |

**Contra o dicionário** (`Cad_Presuncao_Acrescimo`): IRPJ R$ 5.000.000 desde 01/01/2026 (confere); CSLL R$ 3.750.000 de 01/04/2026 a 31/12/2026 (confere, e agora tem fonte oficial, além da resposta do contador); CSLL R$ 5.000.000 desde 01/01/2027 (é a regra permanente do art. 4º, § 5º; a Receita não fala de 2027 nos itens que li); limite trimestral de R$ 1.250.000 na CSLL (o item 11 vale para os dois impostos). **Proposta (Q226-5):** passar a `validado` a linha da CSLL de 2027 e o limite trimestral da CSLL, e preencher `Fundamento_Legal` das linhas com a LC 224/2025, art. 4º, § 5º, a IN RFB 2.305/2025, art. 15 (redação da IN 2.306/2026) e os itens 11 a 13 das perguntas e respostas. **Limite:** não li o texto da LC 224 nesta sessão (o documento 51 trouxe o art. 4º, § 5º) nem os itens 14 em diante do PDF da Receita.

## 3. C25: o fim da EFD-Contribuições

**O que a NT 011/2026 diz** (nota orientativa da Receita; o PDF que li não traz a data, e sites de notícias a dão como publicada em 04/02/2026): a EFD-Contribuições **não é descontinuada de imediato**; deixa de apurar novos fatos geradores de PIS e Cofins a partir de janeiro de 2027; a manutenção, a consulta e a retificação da escrituração persistem pelo **prazo mínimo de cinco anos** da legislação tributária (sem artigo citado); os saldos credores de 31/12/2026 devem estar corretos para compensar com a CBS (LC 214/2025); **o leiaute não muda** para escriturar CBS, IBS e IS nos documentos de 2026. A nota não cita nenhuma IN e não trata de regime de caixa.

**O que a NT 13/2026 diz** (li o PDF; o texto extraído não traz a data de publicação, e sites de notícias a dão como de 05/11/2026): a apuração regular de PIS e Cofins termina em 31/12/2026, e a EFD-Contribuições **continua existindo em 2027 para cinco finalidades**: (a) regime de caixa, "à medida do efetivo recebimento" (LC 214, art. 408, § 3º); (b) controle e uso dos saldos credores de 31/12/2026 (art. 378); (c) créditos presumidos da CBS do imobilizado, F120 e F130 (art. 380); (d) crédito presumido do **estoque de abertura de 01/01/2027**, F150 (art. 381); (e) a consolidação dos créditos de CBS no registro 1980. **Não informa data de fim nem prazo de guarda.**

**Contra a resposta do contador e o dicionário:**

| Ponto | Contador (16/11/2026) | Fonte oficial | Efeito |
|---|---|---|---|
| Existe depois de 2026? | "A princípio deixa de existir, podendo ser prorrogada" | **Continua** para as cinco finalidades acima; sem data de fim | O texto aplicado na revisão 46 em `Cad_Obrigacao_Acessoria.Vigencia_Fim` ("a princípio deixa de existir") precisa mudar (Q226-4) |
| Regime de caixa, competência de 2026 recebida em 2027 | "Até a última parcela recebida" | "À medida do efetivo recebimento" (NT 13/2026); a NT não diz "última parcela" | **Consistente**; a base legal passa a ser o art. 408, § 3º, da LC 214 |
| Ato oficial | Não citou | NT 011/2026 e NT 13/2026 (notas técnicas, não IN) | Fecha a pergunta "há ato oficial" da C25 |
| Guarda | — | Mínimo de cinco anos, sem artigo | Coincide com `Cad_Obrigacao_Guarda_Arquivo` (5 anos, sem fundamento legal, Q188-7) |

## 4. C258: a potência em kW na nota fiscal

O contador disse que "a nota fiscal deverá trazer kW". O grupo `veicProd` da NF-e (24 campos, em fonte de terceiro, o Buscador NCM, e **não** no manual da Receita) tem `pot`, "potência máxima do motor em CV", de 1 a 4 posições, obrigatório quando o grupo existe, e `cilin` (cilindradas); **não há campo em kW**. Dois resumos da NT 2025.002 v1.40 (Systax e Makrosystem) não falam de potência; as duas páginas da CNT não abriram. **Conclusão:** a expectativa do contador não está confirmada, e o dicionário **não muda**: `Cad_Veiculo_Versao.Potencia_Kw` vem da ficha técnica (Inmetro), a nota traz o cv, e a comparação continua só como aviso. **Limite:** não li o manual de orientação nem o XSD oficial da NF-e, nem uma nota técnica específica de veículos do Imposto Seletivo; se ela existir, o campo pode estar lá.

## 5. NT 13/2026: o que muda no dicionário

O dicionário já tem a base do estoque de abertura (`Mov_Estoque_Abertura_Cbs` e seus itens, com os três motivos do art. 381, 9,25%, importação, prazo de 30/06/2027 e 12 parcelas), os saldos credores (`Mov_Credito_Fiscal`, registros 1100 e 1500), o processo referenciado (`Mov_Apuracao_Processo_Referenciado`) e o hash da escrituração (`Mov_Escrituracao_Arquivo`). Faltam as peças abaixo. Li o texto da nota extraído por programa, com colunas de tamanho truncadas: **conferir tamanho e decimais no PDF antes de gerar o leiaute**.

| N | Registro da NT | O que a NT pede | Dicionário hoje | Proposta |
|---|---|---|---|---|
| 1 | **F150** (estoque de abertura da CBS) | NAT_BC_CRED = 18; CST do PIS e da Cofins de 50 a 56; descrição do estoque pela **tabela nova** (campo 13); alíquota de 1,65% e 7,6% no nacional e a da importação; vale também para o regime cumulativo, o misto e a ST ou monofasia | `Mov_Estoque_Abertura_Cbs_Item` guarda motivo, origem e valor; **não guarda o CST nem a descrição da tabela**. `Mov_Estoque_Abertura_Cbs` diz que é "distinta do F150" (`Mov_Credito_Estoque_Abertura`), o que a NT desmente: o F150 de 2027 é este estoque | **Q226-1:** domínio novo `descricao_estoque_abertura_cbs` (10 códigos: 1, 2, 21, 3, 4, 41, 5, 6, 7 e 8; provisório, porque a nota diz "inicialmente prevista"); 3 campos novos no item: `ID_Descricao_Estoque`, `ID_Cst_Pis` e `ID_Cst_Cofins` (50 a 56), obrigatórios quando `Elegivel` é verdadeiro; o F150 sai do agrupamento dos itens (nada armazenado); o texto da entidade passa a dizer que alimenta o F150 de 2027 |
| 2 | **F159** (processo do F150) | Número do processo e origem (1 Justiça Federal, 3 SRFB, 9 outros); só decisão transitada em julgado; desliga a validação padrão de alíquota; exige o 1010 ou 1020 | `Mov_Apuracao_Processo_Referenciado.Origem_Tipo` tem 3 valores, nenhum para o estoque | **Q226-2:** valor novo `estoque_abertura_cbs` em `Origem_Tipo`, apontando para o item do estoque |
| 3 | **1950 e 1959** (créditos de 2026, validação cruzada com EFD anteriores) | 1950: hash e datas da EFD anterior usada; 1959: por período, origem, tipo de crédito e contribuição, o apurado e o usado por desconto, ressarcimento, DCOMP e outras formas. "Preenchidos pelo PGE" | O hash do arquivo existe (`Hash_Escrituracao`); **não há ligação entre um arquivo e os anteriores que o validam**. O 1959 é cálculo sobre `Mov_Credito_Fiscal` | **Q226-3:** 1 entidade nova, `Mov_Escrituracao_Arquivo_Validacao` (arquivo, arquivo anterior opcional, hash de 40 posições, datas inicial e final: o 1950); o 1959 sai do cálculo sobre `Mov_Credito_Fiscal`, sem armazenar |
| 4 | **1980** e o quadro do recibo | Consolidação do crédito de CBS do período; no estoque, o total é a parcela vezes 12 | Parcelas em `Mov_Credito_Fiscal_Parcela` | Sem campo: **geração** a partir das linhas com CST de 50 a 56 |
| 5 | **F120 e F130** em 2027 | Estrutura mantida; a EFD de um mês com F120 ou F130 pode ser transmitida **a partir do último dia do período**, sem esperar o mês seguinte; o F150 vale de janeiro a junho de 2027, em qualquer dia | Prazo de transmissão por obrigação | **Q226-4:** regra de prazo em texto na obrigação; a entidade que guarda o prazo se localiza na aplicação |
| 6 | Obrigação em 2027 | Só existe para as cinco finalidades | `Cad_Obrigacao_Acessoria.Vigencia_Fim` com "por volta de 2033" e a nota da revisão 46 | **Q226-4:** sem data de fim (31/12/9999) e **gatilhos** para o Motor gerar a obrigação a partir de 2027: parcela de caixa de 2026 a receber, saldo credor de 31/12/2026, F120 ou F130 de crédito presumido, F150 |

**Da NT 011/2026, sem proposta:** os novos documentos (BP-e modelo 63, NFAg 75, NFGas 76, NF-e ABI 77, NFS-e Via e DeRE) devem ser escriturados nos registros atuais com `COD_MOD` = 55 enquanto a EFD não é adaptada (D100/D200 para o 63; C500/C600 para o 75 e o 76; F200 para o 77; A100 ou F100 para a NFS-e Via; Bloco I para a DeRE). **Não conferi se os documentos 164 e 165 já trazem essa regra de mapeamento**; se não trazem, é texto de regra, sem campo.

**Contagem se tudo for aprovado:** **1.240 entidades** (+1), **14.374 campos** (+3 no item do estoque e +6 na entidade nova do 1950: o identificador, `ID_Escrituracao_Arquivo`, `ID_Escrituracao_Arquivo_Anterior`, `Hash_Efdc_Anterior`, `Data_Inicial_Efdc_Anterior` e `Data_Final_Efdc_Anterior`), **3.687 referências** (+5: 3 no item e 2 na entidade nova), 1 valor novo de enumeração, 1 domínio novo em `Cad_Classe_Sistema` (371) e 1 tabela de DDL a mais (1.506); as entidades mestres e as referências genéricas não mudam.

## 6. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| Q226-1 | Criar o domínio `descricao_estoque_abertura_cbs` (10 códigos da tabela da NT 13/2026) e os campos `ID_Descricao_Estoque`, `ID_Cst_Pis` e `ID_Cst_Cofins` em `Mov_Estoque_Abertura_Cbs_Item`, e dizer que o F150 de 2027 sai deste estoque? | **Sim.** Sem eles o ERP não preenche os campos 7, 10 e 13 do F150. Os códigos entram provisórios |
| Q226-2 | Acrescentar `estoque_abertura_cbs` aos valores de `Origem_Tipo` em `Mov_Apuracao_Processo_Referenciado` (o F159)? | **Sim.** Reaproveita a estrutura única de processo (D-N85) |
| Q226-3 | Criar `Mov_Escrituracao_Arquivo_Validacao` para o registro 1950 e gerar o 1959 por cálculo? A NT diz que o PGE preenche os dois; não sei se um arquivo gerado pelo ERP deve gravá-los ou se o PGE os insere na importação | **Sim**, e **mandar a pergunta à Receita** (Fale Conosco, como no documento 98) antes de gerar. Enquanto isso o ERP guarda o dado e **não bloqueia** |
| Q226-4 | Tirar a "data de fim" da EFD-Contribuições (31/12/9999), registrar os gatilhos de 2027 (caixa de 2026, saldo credor, F120 e F130, F150) e as regras de transmissão antecipada, citando a NT 011/2026, a NT 13/2026 e os arts. 378, 380, 381 e 408, § 3º, da LC 214? | **Sim.** A resposta do contador à C25 fica registrada, mas a Receita diz que a EFD continua |
| Q226-5 | Passar a **validado** a linha da CSLL de 2027 e o limite trimestral da CSLL de `Cad_Presuncao_Acrescimo`, e preencher o fundamento legal das três linhas (LC 224, art. 4º, § 5º; IN RFB 2.305, art. 15; itens 11 a 13 das perguntas e respostas)? | **Sim**, com a ressalva de que não li o texto da LC 224 nesta sessão nem o PDF da Receita inteiro |

Para o contador entra uma pergunta nova no documento 188, a **C361**: o código 7 da tabela de descrição do estoque (`Motocicletas`, art. 43 da MP 2.158-35, no anexo da NT) aparece como "máquinas e implementos agrícolas" no texto do F150 da mesma nota; qual é o certo, e qual alínea do art. 381, II, da LC 214 ele cobre?

## 7. Pontos da NT 13/2026 que parecem erro da própria nota

1. No campo 12 do F150 a instrução manda somar o valor devolvido ao "campo 08", mas o campo 09 diz que a soma é com o 12; pelo contexto parece ser o campo 04.
2. O campo 05 do registro 1980 diz "soma dos campos 04 e 05", que se refere a ele mesmo; pelo contexto seria 03 e 04.
3. O código 7 do anexo (item 6 acima, C361).
4. A obrigatoriedade do F159 aparece ambígua ("OC N S") no texto extraído.

A aplicação, se você aprovar, usa o PDF e o Guia atualizado, e não esta leitura.

## 8. Como será aplicado e conferido

Quando você escrever "consolidar" (revisão 47): aplico o que você aprovar pelo mesmo mecanismo das revisões anteriores, regero a extração, a normalização, a auditoria, o DDL (PostgreSQL 16 e T-SQL) e os diagramas, gero a `Carga47` (códigos do domínio novo, ajuste das linhas da CSLL e as linhas de prazo e gatilho) e **confiro** (1) que as contagens são as da seção 5, (2) que o DDL roda sem erro, (3) que nenhum campo perdeu texto. Se você disser não a uma pergunta, o item sai e o resto segue. As Q226-1 a Q226-3 mudam a estrutura; as Q226-4 e Q226-5 só mudam texto e situação do dado.

## 9. Limites

- **As fontes oficiais que li são resumos por programa:** a NT 13/2026 (PDF, com colunas truncadas), a NT 011/2026 (PDF sem data), as perguntas e respostas da Receita (cerca de três quartos do texto) e o Ato Declaratório 67/2025. As datas de publicação das duas notas técnicas vêm de sites de notícias, não do PDF.
- **Não li** o texto da LC 224/2025 nem da LC 214/2025 nesta sessão, nem o manual de orientação ou o XSD da NF-e; o campo `pot` e a lista do `veicProd` vêm de um site de terceiros.
- **Sem validação do contador:** as cinco propostas são leituras minhas das fontes.
- Esta conferência **não substitui** a leitura do Guia Prático da EFD-Contribuições atualizado para 2027, que não encontrei.

Fontes: [Ato Declaratório do Presidente da Mesa do Congresso nº 67/2025](https://legis.senado.leg.br/norma/41564758); [Agência Senado, 08/10/2025](https://www12.senado.leg.br/noticias/materias/2025/10/08/camara-retira-mp-do-iof-de-pauta-e-texto-perdera-validade); [Receita Federal, perguntas e respostas sobre a redução de benefícios, v2](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/beneficios-fiscais/perguntas-e-respostas-reducao-de-beneficios-v2.pdf); [NT EFD-Contribuições 011/2026](https://www.reformatributaria.com/wp-content/uploads/2026/02/Descontinuidade_da_EFD_Contribui_es_1770165768.pdf); [NT EFD-Contribuições 13/2026](https://www.reformatributaria.com/wp-content/uploads/2026/11/Nota-Tecnica-013_2026-Alteracoes-EFD-Contribuicoes-para-RTC-2027.pdf); [Buscador NCM, campo pot](https://buscadorncm.com.br/nfe/tags-xml/pot); [Buscador NCM, grupo veicProd](https://buscadorncm.com.br/nfe/tags-xml/veicprod); [Systax, NT 2025.002 v1.40](https://www.systax.com.br/?p=42952).

