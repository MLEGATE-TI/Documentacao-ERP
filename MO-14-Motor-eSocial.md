# MO-14 Motor eSocial: destino MO-14

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este é o **destino MO-14** do plano de concentração (documento 289): o **motor eSocial** (motor nº 56 do documento 246). Reúne, **inteiros e sem alteração**, os documentos **263** (S-1010, rubricas), **265** (S-1020, lotação tributária), **267** (S-1005, estabelecimentos e CNO), **268** (S-1070, processos), **270** (S-1000, empregador), **273** (notas orientativas nº 12 e nº 13), **274** (MOS S-1.3, anexos da NT 08 e as Tabelas 12 e 22), **275** (códigos abertos do eSocial) e **277** (manuais novos, assinador, histórico, jornada e a EC 141/2026), e a **seção 2 do documento 288** (as respostas sobre o eSocial, Q270-8 a Q274-1). **A seção 2 deste documento é um resumo meu do que vale hoje**; onde ela e uma origem divergirem, vale a seção 2 (a seção 2.8 diz o que cada origem deixou de valer). **Nada foi apagado e nenhum documento antigo foi alterado.***

# O que o motor faz

É o **motor que fala com o eSocial**: monta, assina, transmite e lê o retorno dos eventos, e **importa para o cadastro do ERP** o que o eSocial já tem de **tabelas** (empregador, estabelecimentos, rubricas, lotações e processos). Os documentos reunidos aqui tratam de **quatro coisas**: **(1)** a **importação das cinco tabelas** (S-1000, S-1005, S-1010, S-1020 e S-1070) pelo **lote da folha externa**, com as mesmas regras para as cinco; **(2)** o que o **MOS, as notas orientativas e os manuais** mudam nesse desenho; **(3)** a **assinatura e a procuração** do eSocial (que moram no **assinador único**, MO-01) e a **leitura do histórico** já transmitido; **(4)** a **EC 141/2026** (jornada) e as lacunas que a leitura dos manuais achou. **Os eventos do trabalhador (S-2xxx e S-3000) não estão aqui**: pedem desenho próprio, com a regra de 04/12/2026 (D-N744), a mesma do empregador.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 56 (documento 246): **parcial, 75%** (desenho 85, regras 75, código 60); o percentual **não foi recalculado** por esta reunião |
| **No dicionário** | **Aplicado** (revisões 64 a 68 e 72): as cinco importações, o histórico, o assinador e a procuração por perfil, e as duas entidades das Tabelas 12 e 22 (seção 3) |
| **Entidades ligadas ao motor** | **30**, com **433 campos** e **121 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Parâmetros do eSocial** | **32** parâmetros `esocial_*` com **49 linhas de carga** (**37 validadas** e **12 provisórias**; medido na revisão 73) |
| **Perguntas em aberto para você** | **Nenhuma** (seção 4). Do contador resta a **C377** (PIS/Pasep a partir de 01/2027), proposta, que fica no documento 38 |
| **Decisões** | D-N723 a D-N747, D-N749, D-N750, D-N752 a D-N762, D-N777 e D-N786 (documento 14) |
| **O que não está pronto** | A **importação nunca foi testada com um arquivo real do S-1.3**; as **cargas** dos 124 e 269 pares das Tabelas 12 e 22; a **conferência da Tabela 04**; as lacunas **L1** (campos do S-1210), **L5** e **L6** (seção 3.3); o **desenho dos eventos do trabalhador** |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

## 2.1 Onde o motor se apoia

**Eventos, retornos e mensagens** já existem no dicionário (`Mov_Esocial_Evento`, `Mov_Esocial_Retorno*`, `Mov_Esocial_Mensagem`, `Cad_Esocial_Ocorrencia`; seção 3.1) e vêm do documento 11 (Folha & RH), que **não é origem deste destino**. O que as origens aqui acrescentam é o **cadastro que nasce do que o eSocial já guarda** (importação), a **conferência pelo manual**, a **assinatura**, o **histórico** e a **EC 141**. **O ERP não decide o que o eSocial decide:** a validade do conteúdo é do eSocial, e o ERP confere só o que o manual permite conferir antes do envio.

## 2.2 A importação das cinco tabelas (documentos 263, 265, 267, 268 e 270)

**Uma só porta: o lote da folha externa** (`Mov_Rh_Folha_Externa_Lote`, com `Formato_Arquivo` próprio por evento, `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado`). O hash, o arquivo guardado, o usuário, as ocorrências e o «tudo ou nada» são os do lote que já existia: **nenhuma das cinco importações criou entidade**. **Regras comuns** (RS1 a RS8 do documento 263, repetidas nos outros quatro):

1. **Inclusão cria, alteração cria nova versão (o ERP nunca sobrescreve; Fase 0, seção 2) e exclusão só avisa**, porque o cadastro pode já ter folha, lançamento e título.
2. **Lote «tudo ou nada»:** qualquer ocorrência deixa o lote em `com_ocorrencia` e **nenhum cadastro é criado ou alterado**. O pacote é **ordenado pela data e hora do `Id`** do evento e **simulado na memória** (inclusão e alterações da mesma chave no mesmo pacote se dobram numa versão só).
3. **Lê evento solto, envio de lote (`envioLoteEventos`) e pasta compactada**, e **valida só o conteúdo do evento** (não exige assinatura nem o espaço de nomes do esquema oficial).
4. **Leiaute 2.x (2017) é barrado** com mensagem clara; **um tipo de evento por lote**; **lote misto é recusado** (Q265-5).
5. **Valores de criação fixos** para o que o eSocial não traz e o cadastro exige (Q263-3), alteráveis pelo dono do cadastro.
6. **Ambiente (RM10; Q270-8, aprovada em 07/12/2026 e aplicada na revisão 72):** evento com **`tpAmb` diferente de 1** (2, 7, 8 ou 9) é **barrado** com `xml_fora_do_esquema` nas cinco tabelas; **nada da produção restrita é importado**. A Q277-6 (c) permite guardar o arquivo de teste **só como registro** de `producao_restrita`, sem aplicar ao cadastro.
7. **O CNPJ sempre aceita letras** (D-N751): o campo de inscrição do lote e do evento do eSocial, e o dígito verificador, têm de tratar o CNPJ alfanumérico (o pacote v1.6-Alfa só muda o padrão do `nrInsc`).

**Ordem de importação aprovada (Q265-6):** **S-1005, S-1070 e S-1000** (e o S-1010 e o S-1020 como já estavam). **O S-1030 (cargo) saiu do eSocial** nos esquemas S-1.3: o cargo e o CBO viajam no evento do contrato.

| Evento | O que cadastra | Onde grava | Particularidades | Aplicado |
|---|---|---|---|---|
| **S-1010** (rubricas; documento 263) | A verba, com os campos do eSocial já prontos | `Cad_Rh_Verba` | A verba nasce com `Contabilizavel` vazio: **o RH importa e o contador classifica** (R18); a pendência da folha externa passa a mostrar os campos do eSocial preenchidos; os pacotes de 14/12/2026 e 18/01/2027 têm 4 códigos de incidência (23, 24, 27, 28) que o de 01/12/2026 não tem, e a validação é pelo **cadastro de códigos com vigência** | Revisão 64 (8 valores de enumeração) |
| **S-1020** (lotação tributária; documento 265) | A lotação e os terceiros | `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros` | Terceiros **suspensos** não criam a linha (a suspensão exige o processo, que fica no arquivo) e avisam; **operador portuário barra**, proprietário da obra avisa; conferências das **Tabelas 12 e 22** (RL7) | Revisão 65 (7 valores) e revisão 72 (RL7, 2 entidades) |
| **S-1005** (estabelecimentos e CNO; documento 267) | Os dados do eSocial **da filial** | `Cad_Rh_Estabelecimento_Esocial` (lê `Cad_Filial`, não a cria) e `Cad_Cno_Obra.Observacoes` | O S-1.3 **tirou** `regPt`, `contApr` e `contPCD`: os **5 campos** (`Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz`, `Obrigatoriedade_Pcd`) viraram **opcionais**; RAT e FAP só vêm quando diferem do oficial; **CNPJ e CNO entram, CAEPF é barrado**; o **CNO não é filial**: é a obra, com endereço e local próprios, ligada à filial pelo `cnpjResp`; processos e entidades educativas ficam só no arquivo, com aviso | Revisão 66 (5 valores, 5 campos opcionais, 1 campo novo) |
| **S-1070** (processos; documento 268) | O processo e as suspensões | `Cad_Processo`, `Mov_Processo_Juizo` (na inclusão) e `Mov_Processo_Suspensao` | **Cria cadastro** (diferente do S-1005); processo que já existe é **só comparado** (`processo_divergente`, com a diferença campo a campo): **o RH importa e o Jurídico completa**; `fimValid` **não encerra o processo**, só a suspensão; `Formato_Numero` = `contestacao_fap` e área `fgts` entraram, e o indicativo de suspensão **14** | Revisão 66 (6 valores e 2 valores de domínio) |
| **S-1000** (empregador; documento 270) | Os dados do empregador | `Cad_Rh_Empregador_Esocial` e `Cad_Rh_Empregador_Esocial_Isencao` (lê `Cad_Empresa`; **não cria empresa**) | **Só pessoa jurídica** (CPF e classificações 21 e 22 barrados); **os dados vêm do participante da matriz** e a importação **confere se coincidem** (D-N742); **a alteração substitui o período** (o evento traz tudo); a natureza jurídica, lida do participante, decide as conferências; a versão importada nasce como **evento já aceito** (`Evento_Importado`), para o ERP não reenviar o mesmo S-1000 | Revisão 67 (6 valores) e revisão 72 (RM3, RM10, RM11) |

**RM3 (alterada pela Q270-9, aplicada na revisão 72):** alteração de S-1000 **sem versão do empregador no ERP** vira **primeira versão, com aviso** («inclusão não importada: envio pela Justiça do Trabalho ou histórico anterior ao ERP»). **RM11 (Q270-10):** natureza que **não pode ser empregador** (13 códigos), `classTrib` 70 só com a raiz de CNPJ 07752497, `classTrib` 85 só com natureza do grupo 1, administração pública só 80, 85 e 99 (**barram quando a natureza é conhecida**) e validade futura (**só avisa**). **RL7 (Q274-1):** no S-1020, o tipo de lotação e o FPAS têm de ser compatíveis com a classificação do S-1000 (Tabelas 12 e 22) e o tipo 08 é FPAS 680 e terceiros 0131; **aviso** para terceiros 0067, 0071 ou 0075 com vigência a partir de 05/2026. As matrizes ficam em **duas entidades de consulta com vigência**, nunca no código.

## 2.3 O que o MOS e as notas orientativas mudaram (documentos 273 e 274)

**Nada quebrou os documentos 263, 265, 267 e 270.** O MOS S-1.3 (até a NO 13/2026) **confirma** o desenho de S-1000, S-1005 e S-1010 e não traz mudança de esquema (só `indSiafi` no S-1000 e os códigos de salário-paternidade no S-1010, que o dicionário já tinha). A **numeração das notas é a sequência do ano**, não o mês. O que o **Anexo II e as Tabelas** acrescentaram foi conferência nova (RM11 e RL7 acima). O **`tpAmb` tem cinco valores** (1 produção, 2 produção restrita, 7 validação, 8 teste, 9 desenvolvimento). **A partir da apuração 01/2027 o eSocial deixa de apurar o PIS/Pasep sobre a folha** (MOS S-1010, item 21.3): **de onde passa a vir a obrigação é pergunta ao contador (C377, proposta)**. **O documento 273 foi escrito sem ler o texto dos itens das notas**; o 274 leu o MOS e fechou o que faltava.

## 2.4 Assinatura, certificado e procuração (documento 277, seção 4; MO-01)

**O algoritmo do eSocial está decidido** (Manual do Desenvolvedor v1.16): **XML Digital Signature enveloped, RSA com SHA-256, digest SHA-256, canonicalização C14N 1.0, só o certificado do assinante dentro da assinatura**, certificado ICP-Brasil **série A**, A1 ou A3. **As duas bibliotecas abertas (documento 275) discordam entre si (SHA-1 e SHA-256) e não valem como fonte.** **A assinatura tem dois atores:** o certificado de **transmissão** (TLS mútuo; e-CPF ou e-CNPJ) e o de **assinatura do evento** (do declarante ou de **procurador com perfil de procuração**, **9 perfis**; o eSocial devolve o erro 411 e a MS0154 quando o assinante não tem o perfil). **O ERP não consulta a procuração na Receita: quem informa é o usuário, e o eSocial decide.** Tudo isso **mora no assinador único** (`Cad_Assinatura_Perfil`, `Cad_Procuracao_Perfil_Esocial` e o resto; **MO-01**), com o perfil `ESOCIAL_XMLDSIG` e o de transporte `ESOCIAL_MTLS` **validados**. **O certificado de procurador** (sua informação de 07/12/2026, D-N788 e D-N789; revisão 73) **vale para a transmissão e, no eSocial, também para a assinatura**, pelo parâmetro `certificado_terceiro_aceito` (chave `esocial`: transmissão sim, assinatura sim, procuração do e-CAC). **Leitura minha, para você corrigir:** isto **responde o pedido que o documento 277 deixou aberto** («a Mlegate transmitirá com certificado próprio ou por procurador?»): **os dois caminhos existem** e a escolha é por empresa, na linha de uso do certificado (`Papel`, `ID_Procuracao`).

## 2.5 Histórico do eSocial (documento 277, seção 5; Q277-3, aplicada na revisão 68)

**O histórico já transmitido pode ser lido** por **webservice** (consulta de identificadores e download: **10 acessos por dia, 50 eventos por resposta, proibido nos dias 1 a 7**) e pela **tela web** (ZIP: **36 pedidos por dia, 185 dias, 200 mil eventos**). **Desenho aprovado:** **carga inicial pelo ZIP da tela web** e **conferência contínua pelo webservice**, com **`Mov_Esocial_Historico_Pedido` e `Mov_Esocial_Historico_Evento`**; **todos os limites são parâmetro** (`esocial_hist_ws_*` e `esocial_hist_web_*`, os da tela web **a conferir**). **O envio e a consulta aceitam o ambiente de teste (Produção Restrita) e o oficial, com o oficial como padrão** (D-N759); os endereços e as cifras também são parâmetro (`esocial_ws_endereco`, `esocial_tls_cifras`). **O Manual Web de 2023 diz que o webservice não existe e o Manual do Desenvolvedor de 08/2026 mostra que existe: vale o mais novo.**

## 2.6 EC 141/2026 e jornada (documento 277, seções 2 e 3)

**Correção do D-N755:** a troca dos tipos de jornada 3 a 6 pelos 13 a 19 **depende da data de admissão (S-2200) ou da data da alteração (S-2206)**, não do fim da vigência da jornada: **o contrato existente continua com 3 a 6** e só muda com alteração a partir de 16/12/2026. **EC 141/2026** (texto do Planalto lido): **40 horas semanais** (transição de 42 horas após 2 meses e 40 horas 1 ano depois), **2 dias de repouso**, **sem redução de salário**, e o **art. 8º** exclui da regra de duração e do controle de jornada quem tem **diploma superior e ganha 2,5 vezes o teto do RGPS ou mais** (`ec141_art8`, com aviso e não bloqueio). **Viram parâmetro com vigência** (D-N752): o divisor de horas (alguns cargos mantêm 44 horas), a perda do DSR (**quem decide é o RH; o ERP sugere**), faltas, atrasos e abono sem comprovação, e o cargo como nível do parâmetro de jornada. **A data exata do prazo de «1 ano depois» continua por confirmar** no DOU ou com o contador.

## 2.7 Lacunas achadas na leitura dos manuais (documento 277, seção 6) e o que foi feito

| Lacuna | Situação |
|---|---|
| **L1** Reembolso de despesa de saúde (`infoReembMed`, `indOrgReemb`; S-1210 e S-5012) | **Parcial:** o domínio `origem_reembolso_saude` entrou (revisão 68); **os campos do S-1210 não** |
| **L2** Mudança de CPF no desligamento (motivo 36, `novoCPF`, `indCPFDesvinc`) | Aplicada na revisão 68 |
| **L3** `tpRegJor` (regime de jornada) e a regra do horário só para `tpRegJor` = 1 | Aplicada (mapeamento por vigência) |
| **L4** `horContratual` obrigatório mesmo sem ponto (vem do cadastro, não do ponto) | Aplicada |
| **L5** CNPJ completo só para órgão público (MS0646; o `Id` usa o número de inscrição com zeros à direita até 14) | **Não entrou:** a lista de naturezas da MS0646 **difere** da do documento 270 |
| **L6** CNPJ alfanumérico no pacote v1.6-Alfa (padrão do `nrInsc`; só maiúsculas) | **Não entrou:** a regra do `nrInsc` em minúscula **não foi escrita** |
| **L7** Limites de envio (50 eventos por lote, 750 KB por mensagem SOAP, um empregador e um grupo por lote) | Aplicada como parâmetro (`esocial_lote_max_eventos` = 50, `esocial_soap_max_kb` = 750) |
| **L8** Endereços dos webservices por ambiente | Aplicada como parâmetro (`esocial_ws_endereco`) |
| **L9** `tpAmb` 2 (S-1000 com `classTrib` = 00 remove o empregador da base de testes) | Tratada pela RM10 |

**Do documento 275 (comparação com os códigos abertos):** tipo de jornada 13 a 19 e a regra de 16/12/2026 (Q275-1), a leitura do histórico pelo webservice (Q275-2, aplicada como Q277-3) e a data mínima 1890 (`esocial_data_minima_evento`). **As tabelas CSV do `esociallib` batem com o Anexo I da NT 08** (Tabelas 12 e 22, com vigência).

## 2.8 O que cada documento deixou de valer

| Documento | Vale | Deixou de valer |
|---|---|---|
| **263** | As regras RS1 a RS8 (comuns às cinco importações), o mapeamento do S-1010, os testes com os 24 arquivos de 2017 | O texto das versões 1 a 4 (substituído pela 5); a frase «+1 formato» da Q259-8 c (faltavam 2 valores) |
| **265** | O mapeamento do S-1020 e a suspensão de terceiros | A frase de que o S-1005 «mexe em `Cad_Filial`» (corrigida no 267: **só lê**) e a de que o manual não estava lido (o 274 o leu) |
| **267** | O mapeamento do S-1005, o CNO como cadastro independente e as regras RE1 a RE6 | A leitura da versão 1 de que o CNO é uma filial (corrigida na versão 4, D-N734) |
| **268** | O mapeamento do S-1070 e as regras do cadastro de processo | Nada |
| **270** | O S-1000 inteiro, com a RM3 alterada e as RM10 e RM11 | O «copia o que o evento não traz» do S-1005 **não vale no S-1000** (a alteração substitui o período) |
| **273** | O que as notas citam | A dúvida «não li o texto dos itens»: resolvida pelo 274 |
| **274** | As conferências do Anexo II e das Tabelas, a Q274-1 aplicada | O «Aplicado: nada» do rodapé (a Q274-1 entrou na revisão 72) |
| **275** | A comparação com os códigos abertos e as novidades (histórico, jornada) | A dúvida sobre o algoritmo da assinatura (decidida no 277: SHA-256) |
| **277** | O assinador, o histórico, a EC 141 e as lacunas | O «Aplicado: nada» do rodapé (entrou na revisão 68, com as exceções da seção 2.7) |

# 3. O que está no dicionário e o que não está

## 3.1 As 30 entidades (medidas na revisão 73)

| Entidade | Onde | Campos | FK | Mestre | Papel |
|---|---|---|---|---|---|
| `Mov_Esocial_Evento` | Folha & RH (documento 11) | 16 | 4 | não | Cada evento gerado ou importado |
| `Mov_Esocial_Evento_Ocorrencia` | Folha & RH | 12 | 3 | não | Críticas do evento |
| `Mov_Esocial_Mensagem` | Folha & RH | 8 | 2 | não | Mensagens do sistema |
| `Mov_Esocial_Retorno` | Folha & RH | 23 | 7 | não | Retorno do eSocial |
| `Mov_Esocial_Retorno_Trabalhador` | Folha & RH | 16 | 6 | não | Totalizador do trabalhador |
| `Mov_Esocial_Retorno_Trabalhador_Valor` | Folha & RH | 12 | 3 | não | Valores do totalizador |
| `Mov_Esocial_Retorno_Cr` | Folha & RH | 15 | 5 | não | Contribuição por código de receita |
| `Mov_Esocial_Retorno_Fgts` | Folha & RH | 24 | 7 | não | FGTS no retorno |
| `Mov_Esocial_Retorno_Fgts_Valor` | Folha & RH | 12 | 2 | não | Valores do FGTS |
| `Mov_Esocial_Retorno_Base_Pis_Pasep` | Folha & RH | 5 | 2 | não | Base do PIS/Pasep |
| `Mov_Esocial_Historico_Pedido` | Folha & RH | 18 | 4 | não | Pedido de histórico (web ou webservice) |
| `Mov_Esocial_Historico_Evento` | Folha & RH | 11 | 2 | não | Evento recebido do histórico |
| `Cad_Esocial_Ocorrencia` | Folha & RH | 11 | 1 | não | Catálogo de ocorrências |
| `Cad_Rh_Empregador_Esocial` | Folha & RH | 20 | 3 | não | Dados do empregador (S-1000) |
| `Cad_Rh_Empregador_Esocial_Isencao` | Folha & RH | 13 | 1 | não | Certificado de isenção |
| `Cad_Rh_Estabelecimento_Esocial` | Folha & RH | 18 | 8 | não | Dados do eSocial da filial (S-1005) |
| `Cad_Rh_Lotacao_Tributaria` | Folha & RH | 15 | 5 | sim | Lotação (S-1020) |
| `Cad_Rh_Lotacao_Terceiros` | Folha & RH | 8 | 3 | não | Terceiros da lotação |
| `Cad_Rh_Lotacao_Classificacao_Permitida` | Folha & RH | 6 | 2 | não | Tabela 12 (revisão 72) |
| `Cad_Rh_Fpas_Classificacao_Permitida` | Folha & RH | 6 | 2 | não | Tabela 22 (revisão 72) |
| `Cad_Rh_Verba` | Folha & RH | 31 | 9 | sim | Verba (S-1010) |
| `Mov_Rh_Folha_Externa_Lote` | Folha & RH | 17 | 4 | não | O lote por onde entram as importações |
| `Mov_Rh_Folha_Externa_Lote_Ocorrencia` | Folha & RH | 8 | 1 | não | Ocorrências do lote |
| `Cad_Cno_Obra` | Contabilidade e Fiscal (documento 10) | 39 | 10 | sim | A obra (CNO), cadastro independente |
| `Cad_Cno_Responsavel` | Contabilidade e Fiscal | 8 | 3 | não | Responsáveis pela obra |
| `Cad_Cno_Contratante` | Contabilidade e Fiscal | 6 | 3 | não | Contratantes da obra |
| `Cad_Processo` | Jurídico (documento 21) | 21 | 5 | sim | Processo (S-1070) |
| `Mov_Processo_Juizo` | Jurídico | 17 | 8 | não | A vara do processo |
| `Mov_Processo_Suspensao` | Jurídico | 14 | 4 | não | Suspensões do processo |
| `Cad_Procuracao_Perfil_Esocial` | Jurídico (assinador) | 3 | 2 | não | Perfis 1 a 9 da procuração |

**Soma: 433 campos e 121 FK** (as 30 linhas; a entidade `Cad_Procuracao_Perfil_Esocial` também está contada no MO-01, e o lote e `Cad_Cno_Obra`, `Cad_Processo` e `Cad_Rh_Verba` servem também a outros motores). **O Reinf (`Mov_Reinf_*`) e os eventos do trabalhador não estão neste destino.** Medido pelo programa de auditoria sobre os módulos da revisão 73.

## 3.2 Parâmetros do eSocial

**32 parâmetros `esocial_*`**, com **49 linhas de carga** (**37 validadas** pelo Manual do Desenvolvedor e **12 provisórias**), todos com vigência (D-N752): limites de envio (`esocial_lote_max_eventos`, `esocial_soap_max_kb`), transporte (`esocial_ws_endereco`, `esocial_tls_cifras`, `esocial_pacote_comunicacao`, sem linhas na carga: cada empresa cadastra o seu), ambiente (`esocial_tpamb_aceito`, 1 e 2), histórico (`esocial_hist_ws_*` e `esocial_hist_web_*`), datas de início de regra (`esocial_infocota_fim_admissao`, `esocial_infomesmomtv_inicio`, `esocial_s2500_cargo_inicio` e outras), campos por esquema (`esocial_campo_disponivel_desde` e `esocial_campo_proibido_desde`), jornada (`esocial_regime_jornada_por_motivo`, `esocial_tempo_parcial_limite_horas`, `esocial_s2206_transicao_jornada_prazo`) e as Tabelas 12 e 22 (`esocial_terceiros_convenio_encerrado` e `esocial_lotacao_08_fpas_terceiros`, revisão 72).

## 3.3 O que não está no dicionário ou não está pronto

| Item | Situação |
|---|---|
| **Importação testada com arquivo real do S-1.3** | **Não foi.** O desenho foi conferido contra os **esquemas XSD** (três pacotes) e contra os seus XML de **2017** (leiaute 2.2.2, que o ERP **barra**). **Material que ajuda (não bloqueia):** um S-1010 de **alteração**, de **exclusão** e de rubrica **com data de fim**, no leiaute S-1.x, de uma folha real |
| **Carga dos pares das Tabelas 12 e 22** | **Não entrou** (124 e 269 pares; dependem do Anexo I do MOS) |
| **Conferência da Tabela 04** (FPAS e terceiros) com a carga de `fpas_esocial` e `codigo_terceiros_esocial` | **Do meu lado**, não feita; idem o **motivo 43** (e as datas de vigência da Tabela 18) em `motivo_afastamento_esocial` |
| **L1 (campos do S-1210), L5 e L6** | Seção 2.7 |
| **Documento 271** (alocação temporária de colaborador e projeto numa obra, Q267-5) | **Do meu lado**, quando você pedir; não bloqueia o S-1005 |
| **Eventos do trabalhador** (S-2200, S-2205, S-2206, S-2230, S-2299, S-2300, S-2306, S-2399, S-2410, S-1200, S-1210) | **Sem desenho**: pedem documento próprio (D-N744); o MOS dos itens do S-2200, S-2205 e S-2206 **ainda não foi lido** |
| **Devolução de desconto** (MOS 15.1 a 15.4) | **Do meu lado**: a regra vai para o desenho do motor da folha própria |
| **Lista de entes federados** (5.596 linhas) | **Não carregada**: só serve a empregador órgão público, e a Mlegate é empresa privada; se um dia entrar, **completar com zeros até 14** (cerca de 1.870 CNPJs vêm sem os zeros) |
| **O teto do RGPS como tabela com vigência** | A conferir se já existe (EC 141, art. 8º) |
| **CNPJ alfanumérico nos documentos 263 a 270 e 274** (D-N751) | **Do meu lado:** conferir que o campo de inscrição do lote e do evento aceita letras e que o dígito verificador é calculado com letras (documento 275, seção 8) |

# 4. Perguntas

**Nenhuma aberta para você.** Tudo o que estava aberto nos documentos de origem **foi respondido** (Q263-1 a Q263-10, Q265-1 a Q265-6, Q267-1 a Q267-7, Q268-1 a Q268-8, Q270-1 a Q270-10, Q274-1, Q275-1, Q275-2 e Q277-1 a Q277-6) e **aplicado** (seção 2.2).

**Ao contador (documento 38, não escrita no documento 188):** a **C377**: a partir da apuração 01/2027 o eSocial deixa de apurar o PIS/Pasep sobre a folha; **em que obrigação ele passa a ser apurado e declarado, e a Mlegate é contribuinte?** O texto está no documento 274, seção 6.

**Pedidos que não bloqueiam:** a **data exata do prazo de «1 ano depois» da EC 141** (DOU ou contador); os **manuais de assinatura dos documentos fiscais, da Reinf e dos arquivos SPED** (MO-01).

**Leitura minha para você corrigir:** na seção 2.4, o pedido **«certificado próprio ou por procurador»** do documento 277 fica **respondido pela sua informação de 07/12/2026** (os dois caminhos existem, por empresa).

# 5. Fontes e limites

- **Fontes:** os documentos de origem abaixo; o Manual de Orientação do Desenvolvedor do eSocial v1.16, o MOS S-1.3 (até a NO 13/2026), a NT 07/2026 e a NT 08/2026, os esquemas XSD S-1.3 (pacotes de 01/12/2026, 14/12/2026 e 18/01/2027), os códigos abertos `sped-esocial` e `esociallib` e o texto da EC 141/2026 (Planalto), **todos lidos nos documentos de origem**; o dicionário da revisão 73 (medido por programa).
- **Limites:** **o desenho nunca rodou contra um arquivo real do S-1.3**; **os eventos do trabalhador não estão desenhados**; os números de seção citados dentro de cada origem **são os dela**, não os deste documento; **o resumo da seção 2 é meu** e vale sobre as origens.
- **Conferência:** o texto de cada origem abaixo foi **conferido linha a linha** contra o arquivo original (os títulos descem um nível).

# Origem: documento 263

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 01/12/2026.*

## Proposta: importar o S-1010 (tabela de rubricas) para cadastrar as verbas — Documento 263 (versão 5)

*Revisão 72 (07/12/2026; documento 290, D-N786): a regra **RM10** do documento 270 (Q270-8) vale também para este documento: evento com `tpAmb` diferente de 1 (2, 7, 8 ou 9) é **barrado** como `xml_fora_do_esquema`. Não se importa nada da produção restrita.*

*Na **Q259-8 (c)** você aprovou que o **S-1010** ficasse como **proposta minha, depois**, e no **«próximo passo»** pedi para começar por ela. Este documento é essa **proposta**: **foi aplicado ao dicionário na revisão 64** (01/12/2026, depois do seu «consolidar»; documento 264). Li o esquema XSD do evento S-1010 (`evtTabRubrica`, S-1.3) **nos três pacotes** e o `Cad_Rh_Verba`. **Resumo:** o S-1010 entra pelo **mesmo lote da folha externa**, **sem entidade nova e sem campo novo** (só **8 valores de enumeração**); ele **cadastra e atualiza as verbas** com os campos do eSocial **já prontos**, e **a parte contábil continua do contador** (`Contabilizavel` vazio até ele classificar). **Nenhuma pergunta aberta** (as dez foram aprovadas na versão 4).*

*Versão 5 (01/12/2026): você escreveu **«consolidar»** e a **revisão 64** aplicou ao dicionário o desenho da versão 4: **8 valores de enumeração** (`xml_s1010`, `sem_apuracao`, `cadastro_aplicado` e cinco ocorrências) e as descrições do lote e de `Cad_Rh_Verba`; **nenhuma entidade, campo ou Carga** (**1.289 entidades, 15.168 campos e 3.846 referências**, sem mudança; documento 264, D-N724). Sem pergunta nova e sem mudança de desenho.*

*Versão 4 (01/12/2026): você respondeu **«Q263-1 a Q263-10, seguir com as orientações»**. **Decidido (D-N723): as dez recomendações estão aprovadas**, **para o próximo «consolidar»**: o S-1010 entra **pelo lote da folha externa** (Q263-1); **inclusão cria, alteração cria nova versão, exclusão só avisa** (Q263-2); **`tpRubr` vira `Tipo`** e os **valores de criação são fixos, também na pendência** (Q263-3); **verba existente com conteúdo diferente barra** (Q263-4); **processo só no arquivo, com aviso** (Q263-5); **o RH importa e o contador classifica** (Q263-6); **valida-se só o conteúdo do evento** (Q263-7); **o ERP lê o envio de lote** (Q263-8); **leiaute 2.x é barrado** (Q263-9); **o alcance é só o S-1010 agora** e as outras tabelas (S-1000, S-1005, S-1020 e S-1030) ficam como **proposta minha, uma por vez, depois** (Q263-10). **Nenhuma pergunta aberta** neste documento. **Para o próximo «consolidar»:** **8 valores de enumeração**, nenhuma entidade, nenhum campo, nenhuma Carga (1.289 / 15.168 / 3.846). **Nada foi aplicado ainda.***

*Versão 3 (01/12/2026): você mandou **24 arquivos XML** (12 eventos do eSocial, cada um solto e em **envio de lote**) e o endereço da página «**todos os layouts**» (leiautes do eSocial, versão **S-1.0 consolidada até a NT 05/2022**, junho de 2022). **Li os 24 arquivos e o índice da página** (seção 3.7). **O que mudam no desenho do S-1010:** (a) os arquivos são do **leiaute 2.2.2 (2017)**, **antigo**: o S-1010 deles **não tem `ideTabRubr`** e **tem cinco campos que o S-1.3 não tem** (`codIncSIND`, `repDSR`, `rep13`, `repFerias` e `repAviso`); (b) metade dos arquivos é **envio de lote** (`envioLoteEventos`: **vários eventos, cada um assinado**), então o ERP precisa **ler o lote**. **Três perguntas novas** (Q263-8 a Q263-10): ler o envio de lote, o que fazer com o leiaute antigo e **o alcance** (só o S-1010 ou também as outras tabelas e eventos). **Sem mudança nos números.***

*Versão 2 (01/12/2026): você mandou **dois XML de exemplo do S-1010** (uma rubrica de **salário base** e uma de **desconto de INSS**), que eu tinha pedido como material. **Testei os dois** contra o esquema S-1.3 e contra o mapeamento da seção 3.2 (nova seção 3.6). **O que confirmam:** o `Id` de 36 caracteres tem mesmo a **data e hora** e o **sequencial** (a ordenação da RS2 d vale; os dois têm a mesma hora e sequenciais 1 e 2, e o desempate pelo sequencial é o que resolve), e o **mapeamento fecha campo a campo** (os dois cadastrariam sem ocorrência). **O que mudam:** os dois arquivos **não passam no esquema S-1.3 como estão**: o **espaço de nomes** é `http://esocial.gov.br` (o oficial é `http://www.esocial.gov.br/schema/evt/evtTabRubrica/v_S_01_03_00`) e **falta a assinatura digital** (`ds:Signature`, obrigatória no esquema). Com a versão 1 da RS2 (a), **o ERP barraria os dois**. **Nova pergunta Q263-7** (validar só o conteúdo do evento). **Sem mudança nos números** (8 valores de enumeração; 1.289 / 15.168 / 3.846).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

1. **O problema que o S-1010 resolve.** Na folha externa, a **verba nova** abre uma **pendência** e o **contador preenche à mão** os campos do eSocial (natureza da rubrica, cinco códigos de incidência, teto, observação; R17 e R23 do documento 259). Com 100 ou 200 rubricas isso é **trabalho repetido e sujeito a erro**, e **a folha externa já mandou essas informações ao eSocial**: elas estão no **S-1010**, que o sistema de folha **guarda**.
2. **O que proponho.** Importar o **XML do S-1010** (um por rubrica, ou uma **pasta compactada**, como o S-5003 do documento 252) e, **na confirmação**, **criar ou atualizar** a verba em `Cad_Rh_Verba` com **tudo o que o evento traz** (seção 3.2). **A verba nasce com `Contabilizavel` vazio**: o ERP não decide o que se contabiliza (R18); o contador classifica **depois**, e a pendência do documento 259 passa a **mostrar os campos do eSocial já preenchidos**.
3. **Sem entidade nova e sem campo novo.** O S-1010 usa **o lote da folha externa** (`Mov_Rh_Folha_Externa_Lote`): o hash, o arquivo guardado, o usuário, as ocorrências e o «tudo ou nada» servem como estão. **Custo:** **8 valores de enumeração** (3 no lote, 5 nas ocorrências). **Continua 1.289 entidades, 15.168 campos e 3.846 referências.** Nenhuma Carga. *(Na Q259-8 c eu disse «+1 formato»: **faltavam 2 valores**, porque o lote foi desenhado em torno de uma competência e de um título, e a tabela de rubricas **não tem competência**.)*
4. **Três operações do evento, três regras** (seção 3.3): **inclusão** cria a verba; **alteração** cria uma **nova versão** (o ERP **nunca sobrescreve**, Fase 0, seção 2); **exclusão** **não apaga nada** no ERP (só **aviso**), porque a verba pode já ter folha, lançamento e título.
5. **Ordem e «tudo ou nada».** O pacote é **ordenado pela data e hora do `Id` do evento** e **simulado na memória** (a inclusão e as alterações da mesma rubrica no mesmo pacote **se dobram numa versão só**); **qualquer ocorrência** deixa o lote em `com_ocorrencia` e **nenhuma verba é criada ou alterada**.
6. **O que o eSocial não traz** e a verba do ERP exige (fórmula, origem, os três indicadores de média e reflexo): **valores de criação fixos** (Q263-3 b), **os mesmos para a verba da pendência** — o que **fecha uma lacuna que a R17 deixou** (ela só falava da fórmula).
7. **Achado nos esquemas:** o pacote de **01/12/2026** **não tem 4 códigos de incidência previdenciária** (`23`, `24`, `27` e `28`, salário-paternidade) que os de **14/12/2026** e **18/01/2027** têm; de resto o S-1010 é **idêntico nos três**. O ERP valida pelo **cadastro de códigos** (`Cad_Rh_Codigo_Incidencia`, com vigência), não pelo esquema.
8. **Seus dois XML de exemplo (versão 2):** o mapeamento fecha, o `Id` confirma a ordenação, mas **o esquema oficial os rejeitaria** (espaço de nomes diferente e sem assinatura); proponho **validar só o conteúdo do evento** (RS2 a; Q263-7).
9. **Seus 24 arquivos e a página dos leiautes (versão 3):** são **exemplos do leiaute 2.2.2 de 2017** (produção restrita); o S-1010 deles é **diferente do S-1.3**; metade vem em **envio de lote** com vários eventos assinados; a página é o leiaute **S-1.0 consolidado até a NT 05/2022**, e **o S-1.3 que eu li nos esquemas é mais novo**. Proponho **ler o lote** (Q263-8), **barrar o leiaute 2.2.2 com mensagem clara** (Q263-9) e **manter só o S-1010 por enquanto** (Q263-10).
10. **Para você:** **nenhuma pergunta aberta** (Q263-1 a Q263-10 aprovadas pelas recomendações, D-N723). **Material que ajuda (não bloqueia):** um S-1010 de **alteração**, de **exclusão** e de rubrica **com data de fim**, no leiaute S-1.x, de uma folha real. **Para o contador:** nada novo (a **C376** do documento 188 já cobre a classificação; seção 7).

## 2. O que o dicionário já tem

- **`Cad_Rh_Verba`** (mestre com vigência, par identidade/versão): já tem **todos os campos do eSocial** do S-1010: `Codigo_Rubrica`, `Identificador_Tabela_Rubrica`, `ID_Natureza_Rubrica`, os cinco `ID_Incidencia_*` (previdenciária, IRRF, FGTS, RPPS e PIS/PASEP), `Sujeita_Teto_Remuneratorio` e `Observacao_Esocial`, mais `Nome`, `Tipo` e a vigência. **Incide_Inss, Incide_Fgts e Incide_Irrf** são **calculados e armazenados** a partir dos códigos.
- **`Cad_Rh_Codigo_Incidencia`** (Tabela 21 e as demais de incidência, com vigência e **`Restrito_Ao_Tipo_Rubrica`**) e o domínio `natureza_rubrica_esocial` (Tabela 3): **já existem**; o S-1010 só os **referencia pelo código**.
- **`Mov_Rh_Folha_Externa_Lote`** e **`_Lote_Ocorrencia`** (documentos 252 e 259): o lote com hash, arquivo, usuário e situação; as ocorrências por linha; o **tudo ou nada**; **empresa pela raiz do CNPJ** (R4 do documento 259).
- **A pendência de classificação** (R17): hoje abre quando a verba **não existe**; com o S-1010 ela passa a abrir também quando a verba **existe com `Contabilizavel` vazio** (seção 3.4; a R24 do documento 259 já dizia que **vazio = ainda não parametrizada**).

## 3. Desenho

### 3.1 O leiaute conferido (esquemas XSD S-1.3, pacotes de 01/12/2026, 14/12/2026 e 18/01/2027)

O evento é `evtTabRubrica` (S-1010). **Um evento = uma rubrica** (`infoRubrica` escolhe **uma** entre `inclusao`, `alteracao` e `exclusao`). Estrutura:

| Grupo | Campos | Observação |
|---|---|---|
| `ideEvento`, `ideEmpregador` | `tpAmb`, `procEmi`, `verProc`; `tpInsc` e `nrInsc` | O empregador: o ERP confere a **raiz do CNPJ** (8 dígitos) com a empresa do lote (R4 do documento 259) |
| `ideRubrica` (nas três operações) | `codRubr` (até 30), `ideTabRubr` (até 8), `iniValid` e `fimValid` (opcional), **AAAA-MM** | A **chave da rubrica** e o **mês de início e de fim** da validade |
| `dadosRubrica` (inclusão e alteração) | `dscRubr` (até 100), `natRubr`, `tpRubr`, `codIncCP`, `codIncIRRF`, `codIncFGTS`, `codIncCPRP` (opc.), `codIncPisPasep` (opc.), `tetoRemun` (opc., S/N), `observacao` (opc.) | O conteúdo da rubrica |
| `ideProcessoCP`, `ideProcessoIRRF`, `ideProcessoFGTS`, `ideProcessoPisPasep` (opc., até 99) | `tpProc`, `nrProc`, `extDecisao`, `codSusp` | **Processo** que suspende a incidência (códigos 9X) |
| `novaValidade` (só na alteração) | `iniValid`, `fimValid` | O **novo período** da rubrica |

**`tpRubr`:** 1 vencimento, provento ou pensão; 2 desconto; 3 informativa; 4 informativa dedutora. **O `Id` do evento** (36 caracteres) traz a **data e hora do envio**, e é por ele que o ERP **ordena** o pacote (RS2).

### 3.2 O que vira o quê (inclusão e alteração)

| Campo do S-1010 | Campo do ERP (`Cad_Rh_Verba`) | Como |
|---|---|---|
| `codRubr` | `Codigo_Rubrica` | Igual |
| `ideTabRubr` | `Identificador_Tabela_Rubrica` | Igual |
| `iniValid` | `Vigencia_Inicio` | **Primeiro dia** do mês |
| `fimValid` | `Vigencia_Fim` | **Último dia** do mês; **ausente = 31/12/9999** (convenção da Fase 0) |
| `dscRubr` | `Nome` | Igual |
| `natRubr` | `ID_Natureza_Rubrica` | Pelo **código** no domínio `natureza_rubrica_esocial`; código que o domínio não tem = ocorrência `natureza_rubrica_desconhecida` |
| `tpRubr` | `Tipo` | 1 = `provento`, 2 = `desconto`, 3 = `informativa`, 4 = `informativa_dedutora` (**Q263-3 a**) |
| `codIncCP` | `ID_Incidencia_Previdenciaria` | Pelo **código**, na tabela de incidência previdenciária **vigente em `iniValid`**; ocorrência `codigo_incidencia_invalido` se o código não existe, **não vigora naquele mês** ou **é restrito a outro tipo de rubrica** (`Restrito_Ao_Tipo_Rubrica`) |
| `codIncIRRF` | `ID_Incidencia_Irrf` | Idem |
| `codIncFGTS` | `ID_Incidencia_Fgts` | Idem |
| `codIncCPRP` | `ID_Incidencia_Rpps` | Idem; **ausente = vazio** |
| `codIncPisPasep` | `ID_Incidencia_Pis_Pasep` | Idem; **ausente = vazio** (o esquema diz «presume 00» só para quem tributa o PIS/PASEP sobre a folha; o ERP **não presume**) |
| `tetoRemun` | `Sujeita_Teto_Remuneratorio` | S = sim; **ausente = não** |
| `observacao` | `Observacao_Esocial` | Igual |
| (derivado) | `Incide_Inss`, `Incide_Fgts`, `Incide_Irrf` | **Calculados** pelo ERP a partir dos códigos, como no cadastro manual |
| `ideProcesso*` | — | **Não viram campo** (RS7; Q263-5) |

**O que o evento não traz e a verba exige** (**valores de criação**, Q263-3 b; **iguais na pendência**): `Origem` = `interna`; `Formula` = «folha externa» (R17); `Compoe_Media_Ferias`, `Compoe_Media_Decimo_Terceiro` e `Reflete_Dsr` = **falso**; `ID_Verba_Dsr_Reflexo`, `Ordem_Calculo`, `ID_Categoria_Remuneratoria` e `Fundamento_Legal` **vazios**; **`Contabilizavel` vazio**; `Motivo_Vigencia` = «Importação do S-1010, lote *n*, evento *Id*».

### 3.3 Inclusão, alteração e exclusão

- **Inclusão.** A verba **não existe** (empresa + `Codigo_Rubrica` + `Identificador_Tabela_Rubrica`): o ERP cria a **identidade** e a **primeira versão** com a vigência do evento. A verba **existe** com **o mesmo conteúdo**: **sem mudança** (não é erro: reenviar o mesmo pacote não duplica). A verba **existe com conteúdo diferente** no mesmo período: ocorrência **`rubrica_divergente`** (RS5).
- **Alteração.** O ERP procura a verba; **não achando**, ocorrência **`rubrica_nao_cadastrada`**. Achando, cria uma **nova versão** a partir do `iniValid` (ou de `novaValidade/iniValid`, se vier), **encerra a anterior no dia anterior** e **copia da versão anterior tudo o que o S-1010 não traz** (`Contabilizavel`, fórmula, indicadores de média; o Motor de Regras não muda, porque aponta para a **identidade**). Se **já existe uma versão com o mesmo início** (a Fase 0 exige início único por registro), ocorrência **`versao_mesmo_inicio`**: o usuário corrige pelo cadastro ou pede ao remetente uma alteração com início posterior.
- **Exclusão.** No eSocial, a exclusão **apaga o período da tabela**, e só se a rubrica nunca foi usada em evento. No ERP, a verba **pode ter folha, linha de verba, lançamento e título**: **o ERP não apaga e não encerra a versão**; mostra um **aviso** («o eSocial excluiu a rubrica *X* de *aaaa-mm*; a verba continua no ERP») e **segue**. Encerrar a vigência é decisão do usuário, no cadastro.

### 3.4 O passo a passo

1. **Importar.** O usuário escolhe a **empresa** e o formato **`xml_s1010`** e envia o XML (ou a pasta compactada). O ERP guarda o arquivo e o hash (o mesmo hash já importado e não cancelado **barra**, R20 a do documento 252).
2. **Conferir (tudo ou nada, RS2).** Valida o esquema, a empresa, o `Id`; **ordena** os eventos; **simula** o resultado; lista as ocorrências. **Com ocorrência:** `com_ocorrencia`, nada é gravado; o usuário **corrige a origem e reenvia** (ou cancela).
3. **Mostrar.** Sem ocorrência: lote `conferido`, com a **lista do que vai acontecer** (verbas a criar, versões a criar, sem mudança, avisos de exclusão e de processo).
4. **Confirmar.** O usuário confirma; o ERP **grava tudo numa transação** e o lote vira **`cadastro_aplicado`**. Não há título nem lançamento.
5. **Classificar (contador).** As verbas criadas têm **`Contabilizavel` vazio**. Elas aparecem na **leitura «verbas ainda não parametrizadas»** (sem tabela, seção 3.5) e, quando uma **folha externa** usa a verba, a **pendência** (R17) abre **com os campos do eSocial já preenchidos**: o contador só responde **contabiliza ou não** e **como** (R24 e R25 do documento 259).

### 3.5 O que muda nas entidades que já existem (proposto)

| Onde | O que muda | Por quê |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote`** (17 campos; **+3 valores**) | `Formato_Arquivo` ganha **`xml_s1010`**; `Indicador_Apuracao` ganha **`sem_apuracao`** (lote de cadastro, **sem competência e sem ano**: `Competencia` e `Ano_Referencia` **vazios**); `Situacao` ganha **`cadastro_aplicado`**. A descrição de `Competencia`, `Ano_Referencia` e `Quantidade_Registros` passa a dizer o que valem no lote de cadastro (eventos lidos) | O lote serve ao cadastro de rubricas |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia`** (**+5 valores**) | `Codigo_Ocorrencia` ganha **`rubrica_divergente`**, **`rubrica_nao_cadastrada`**, **`versao_mesmo_inicio`**, **`natureza_rubrica_desconhecida`** e **`codigo_incidencia_invalido`** | As conferências do S-1010 (RS3 a RS5) |
| **`Cad_Rh_Verba`** (**só descrição**) | `Motivo_Vigencia` passa a citar o S-1010 como origem possível; **nenhum campo novo** | Rastrear de que lote veio a versão |

**Leitura sem tabela:** «**verbas ainda não parametrizadas**» = `Cad_Rh_Verba` vigente com **`Contabilizavel` vazio**, por empresa, com **quantas linhas de folha externa** já a usam. Serve ao contador para **classificar antes** de a folha chegar.

**Depois do «consolidar», se aprovado:** **1.289 entidades, 15.168 campos e 3.846 referências (sem mudança)**; **8 valores de enumeração**; Carga: **nenhuma**.

### 3.6 O teste com as suas duas amostras (versão 2)

| Item | Amostra 1 (`Id` …0001) | Amostra 2 (`Id` …0002) |
|---|---|---|
| Operação, rubrica e período | **Inclusão**, `codRubr` 0001, tabela `TAB1`, válida de 2026-12 (sem fim) | **Inclusão**, `codRubr` 0201, tabela `TAB1`, válida de 2026-12 (sem fim) |
| Vigência no ERP | 01/12/2026 a 31/12/9999 | 01/12/2026 a 31/12/9999 |
| Nome | SALARIO BASE MENSAL | DESCONTO INSS SOBRE SALARIO |
| `natRubr` | 1000 | 9201 |
| `tpRubr` → `Tipo` | 1 → provento | 2 → desconto |
| Incidências (CP, IRRF, FGTS) | 11, 11, 11 (base de cálculo; o código 11 da CP é o salário de contribuição, o do FGTS é a base mensal) | 31, 41, 00 (o 31 da CP é a **contribuição descontada do segurado**; o 00 do FGTS é «não é base») |
| Não vieram | RPPS, PIS/PASEP, teto, observação, processos: **ficam vazios** (teto = não) | Idem |
| Empregador | `nrInsc` 12345678 (raiz do CNPJ), `tpInsc` 1 | Idem |
| Ordem (RS2 d) | 1º (mesma hora, sequencial 00001) | 2º (sequencial 00002) |
| Resultado esperado no ERP | Verba criada com `Contabilizavel` vazio e valores de criação (RS6) | Idem |

**Conferências que fiz:** (1) o `Id` casa com o padrão do esquema (`ID`, 1 dígito de tipo, 12 caracteres da inscrição, 21 dígitos) e se lê como `tpInsc` 1, inscrição `12345678` com zeros até 14 dígitos, data e hora `20261201094500` e sequencial `00001`; (2) os códigos usados **existem no esquema** (CP 00, 11 e 31; FGTS 00 e 11; IRRF aceita 1 a 4 dígitos, e o ERP confere o 11 e o 41 no `Cad_Rh_Codigo_Incidencia`); (3) a regra «natureza 9253 exige `tpRubr` 2» **não se aplica** (as naturezas são 1000 e 9201). **Contra o esquema S-1.3 completo** (os mesmos que li nos três pacotes), **as duas falham por dois motivos que não são do conteúdo:** (a) o **espaço de nomes** do arquivo é `http://esocial.gov.br`, e o oficial é `http://www.esocial.gov.br/schema/evt/evtTabRubrica/v_S_01_03_00`; (b) **não há `ds:Signature`**, que o esquema exige depois do `evtTabRubrica`. **Trocando só o espaço de nomes, o único erro que sobra é a assinatura ausente**: o conteúdo do evento está conforme. **Não conferi** o que a carga do ERP tem para os códigos 31 e 41 (se `Incide` é verdadeiro ou falso nesses códigos): **a derivação de `Incide_Inss` e `Incide_Irrf` da amostra 2 segue o que a carga disser**.

**Leitura minha:** o arquivo que o sistema de folha **guarda ou exporta** costuma ser o evento **sem o envelope e sem a assinatura**, e o ERP **não transmite** o S-1010 (ele só lê). Por isso a Q263-7 propõe validar **o conteúdo**, não o envelope. **Se os arquivos reais da folha da Mlegate forem assim**, a regra evita rejeitar tudo; **se forem os XML assinados do eSocial**, a validação completa também passa.

### 3.7 Os 24 arquivos e a página dos leiautes (versão 3)

**O que são.** 12 eventos, cada um em **dois arquivos**: o **evento solto** (`SXXXX.xml`) e o **envio de lote** (`SXXXX_EnvioLote.xml`, com o evento **assinado** dentro de `envioLoteEventos/eventos/evento`). Todos têm **`tpAmb` 2** (produção restrita), **`verProc` «QuartaRH eSocial 1.0»**, **espaço de nomes `.../v02_02_02`** (leiaute **2.2.2**), `Id` com data de **24 a 28/08/2017** e **dados genéricos** (empregador «NOME DO EMPREGADOR», CPF `12345678909`, empregador `12345678`). Um deles se chama «RemoverEmpregadorDaBaseDeDadosDaProducaoRestrita». **Leitura minha:** são **os exemplos do ambiente de produção restrita do eSocial da época**, **não dados da Mlegate**. As assinaturas estão **cortadas** (`[...]`): **não dá para validá-las**.

| Evento | O que é | Arquivos | Eventos no lote |
|---|---|---|---|
| S-1000 | Informações do empregador (inclusão; mais o «remover empregador») | 4 | 1 e 1 |
| S-1005 | Tabela de estabelecimentos | 2 | 1 |
| **S-1010** | **Tabela de rubricas** (**o desta proposta**) | 2 | **2** (`codRubr` 9 «HORAS EXTRAS 50%», natureza 1003, provento; `codRubr` 166 «FALTAS INJUSTIFICADAS», natureza 9209, desconto) |
| S-1020 | Tabela de lotações tributárias | 2 | 1 |
| S-1030 | Tabela de cargos | 2 | **4** (cargos 1 a 4, com CBO) |
| S-1050 | Tabela de horários e turnos | 2 | 2 |
| S-2100 | Cadastro inicial do trabalhador | 2 | 1 |
| S-2190 | Registro preliminar de trabalhador | 2 | 1 |
| S-2200 | Admissão | 2 | 1 |
| S-2205 | Alteração de dados cadastrais | 2 | 1 |
| S-2206 | Alteração de contrato de trabalho | 2 | 1 |
| S-3000 | Exclusão de evento | 2 | 1 |

**O S-1010 dos exemplos contra o S-1.3** (os três pacotes de esquemas de 2026): (1) **não tem `ideTabRubr`** (no S-1.3 é obrigatório; no 2.2.2 a tabela única vem de `multTabRubricas` = N no S-1000); (2) **tem `codIncSIND`** (incidência para a contribuição sindical) **e `repDSR`, `rep13`, `repFerias` e `repAviso`** (a rubrica reflete no DSR, no 13º, nas férias e no aviso prévio), **que o S-1.3 não tem** (conferi: nenhum dos cinco nomes aparece no `evtTabRubrica` dos três pacotes). **Leitura minha:** `repDSR`, `repFerias` e `rep13` **se parecem** com os indicadores da verba do ERP (`Reflete_Dsr`, `Compoe_Media_Ferias` e `Compoe_Media_Decimo_Terceiro`), **mas não são a mesma coisa** («reflete» ≠ «compõe a média»); **como o leiaute atual não os traz, a proposta não os lê** (Q263-9). **Os códigos de incidência 11 e a natureza 9209 existem no S-1.3**; o 11 da CP, do IRRF e do FGTS **é o mesmo** das suas duas amostras anteriores.

**O envio de lote.** Estrutura: `eSocial` (espaço de nomes `.../lote/eventos/envio/v1_1_1`) > `envioLoteEventos` > `ideEmpregador`, **`ideTransmissor`** (quem transmite: aqui um CNPJ de 14 dígitos) e `eventos` > **`evento` (com o mesmo `Id` do evento)** > `eSocial` > o evento + **`Signature`**. **Cada evento tem a sua assinatura**. No lote do S-1010, os dois `Id` têm horas diferentes (03:57:12 e 03:57:39); no do S-1030, **três eventos caem no mesmo segundo ou perto (05:04:29 e 05:04:33, este com os sequenciais 3 e 7)**: **a ordem por data e hora e, no empate, por sequencial (RS2 d) continua valendo, e o sequencial **não** é consecutivo**. **Não li o esquema do envio de lote** (não veio nos pacotes): só os exemplos.

**A página «todos os layouts».** É o manual **«eSocial versão S-1.0 – Leiautes», consolidado até a NT 05/2022 (junho de 2022)**, aprovado pela Portaria Conjunta 82/2020. Índice de **41 eventos** (tabelas S-1000, S-1005, S-1010, S-1020 e S-1070; periódicos S-1200, S-1202, S-1207, S-1210, S-1260, S-1270, S-1280, S-1298 e S-1299; não periódicos S-2190 a S-2420; exclusão S-3000; totalizadores S-5001, S-5002, S-5003, S-5011 e S-5013; baixa S-8299). **O S-1010 é uma âncora na própria página** (`#evtTabRubrica`). **Não li** a seção do S-1010 nem as regras de negócio (só o índice e o cabeçalho), e a página **não diz qual é a versão atual**. **Limite:** o leiaute que eu li nos esquemas XSD de 2026 é o **S-1.3**, **mais novo** que o da página; **onde forem diferentes, vale o esquema**.

**O que o dicionário já tem para esses eventos** (conferi só os **nomes**, não campo a campo): S-1000 → `Cad_Rh_Empregador_Esocial`; S-1005 → `Cad_Rh_Estabelecimento_Esocial`; S-1020 → `Cad_Rh_Lotacao_Tributaria`; S-1030 → `Cad_Rh_Cargo` (com `ID_Cbo`); S-1010 → `Cad_Rh_Verba`. **Importação de XML que o ERP já desenhou:** S-1200 (verbas, documento 259), S-1210 (só leitura do esquema), S-5001, S-5002, S-5011 e S-5012 (documento 259) e S-5003 (documento 252). **Sem importação desenhada:** S-1000, S-1005, S-1020, S-1030, S-1050, S-1070, S-2100, S-2190, S-2200, S-2205, S-2206 e S-3000.

## 4. Regras

- **RS1.** **O S-1010 entra pelo lote da folha externa (D-N720; Q263-1).** `Formato_Arquivo` = `xml_s1010`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; **um XML por rubrica ou pasta compactada**; o lote guarda o **arquivo**, o **hash**, o **usuário** e a **data e hora**; `Quantidade_Registros` = eventos lidos; `Valor_Total_Base`, `Valor_Total_Deposito`, `ID_Titulo` e `ID_Layout` ficam **vazios**. **O XML do eSocial não é configurável** (R21). O lote de S-1010 **não gera título, lançamento nem retorno**.
- **RS2.** **Conferência, tudo ou nada.** O ERP (a) **lê** o arquivo como **evento solto**, **envio de lote** (`envioLoteEventos`, vários eventos; Q263-8) ou **pasta compactada** com os dois, e **valida o conteúdo de cada `evtTabRubrica`** contra o **esquema S-1.3**, **sem exigir** a assinatura digital (`ds:Signature`) nem o espaço de nomes oficial (**Q263-7**; as suas duas primeiras amostras só têm esses dois desvios); **a versão do leiaute vem do espaço de nomes** (`v_S_01_xx_xx`): **sem versão** (como em `http://esocial.gov.br`) vale o **S-1.3**; **leiaute `v02_xx_xx` (2.x, de 2017) é barrado** com a mensagem «leiaute antigo não suportado» (**Q263-9**); evento **de outro tipo** no lote (por exemplo `evtTabCargo`) e erro de **estrutura, tipo, tamanho ou valor** de qualquer campo são `xml_fora_do_esquema`; **`tpAmb` 2** (produção restrita) gera **aviso**; o **`ideTransmissor`** do lote **não é conferido**; (b) confere o **empregador** (`nrInsc`, **raiz do CNPJ**, igual à da empresa do lote: `empresa_divergente`); (c) barra **hash** já importado e **`Id` repetido** no pacote (`arquivo_duplicado`, `chave_repetida`); (d) **ordena** os eventos pela **data e hora do `Id`** (e pelo sequencial, no empate) e **simula** o resultado **na memória**, evento a evento; (e) **dobra** os eventos da **mesma rubrica e do mesmo `iniValid`** do pacote numa **versão só** (a inclusão seguida de alteração vira a versão final, **sem** `versao_mesmo_inicio`, porque nada foi gravado ainda); (f) confere cada campo (3.2). **Qualquer ocorrência** deixa o lote `com_ocorrencia` e **nada é gravado**; sem ocorrência o usuário **confirma** e o lote vira `cadastro_aplicado` (R9 do documento 259 não se aplica: **não há o que estornar**).
- **RS3.** **Inclusão (D-N720; Q263-2).** Cria a identidade e a primeira versão (3.2); **verba igual = sem mudança**; **verba diferente no mesmo período = `rubrica_divergente`** (Q263-4). A verba criada tem **`Contabilizavel` vazio** (R24 do documento 259).
- **RS4.** **Alteração = nova versão, nunca sobrescrita (D-N720; Q263-2).** `rubrica_nao_cadastrada` se a verba não existe; **nova versão** a partir do `iniValid` (ou `novaValidade`); a anterior **encerra no dia anterior**; **tudo o que o S-1010 não traz é copiado** da versão anterior (inclusive `Contabilizavel` e a ligação com o Motor de Regras). **Início igual ao de uma versão existente = `versao_mesmo_inicio`.** `fimValid` ausente = 31/12/9999.
- **RS5.** **Exclusão não apaga (D-N720; Q263-2).** O ERP **não apaga e não encerra** a verba: **aviso** na tela do lote e **segue**. **Verba existente com conteúdo diferente** (RS3) **não é sobrescrita**: o usuário vê a **diferença campo a campo** na ocorrência e **corrige o cadastro** (ou o remetente corrige o XML) e reenvia (Q263-4).
- **RS6.** **Valores de criação, iguais na pendência (D-N720; Q263-3).** Os campos que o evento **não traz** e a verba **exige** (3.2) recebem **valores fixos**: `Origem` = `interna`, `Formula` = «folha externa», `Compoe_Media_Ferias`, `Compoe_Media_Decimo_Terceiro` e `Reflete_Dsr` = **falso**. **A verba criada pela pendência (R17) recebe os mesmos valores.** Isso **fecha uma lacuna da R17** (ela só dizia que a fórmula recebe «folha externa»; **os três indicadores e a origem ficavam sem regra**) e **não contraria a R23** («o ERP não inventa valor padrão»: o valor é **fixo, único e escrito na regra**, e o contador **pode mudá-lo** pelo cadastro, com nova versão). **Folha calculada no ERP:** a verba assim criada **não calcula** (não tem fórmula): o RH a **completa** antes de usá-la na folha do ERP.
- **RS7.** **Processo fica no arquivo (D-N720; Q263-5).** Os grupos `ideProcesso*` (decisão judicial ou administrativa que **suspende a incidência**; códigos de incidência 9X) **não viram campo**. Rubrica **com processo** gera **aviso** («tem processo de suspensão no S-1010; veja o XML guardado no lote») e **segue**. Quem trabalha com essas rubricas decide caso a caso (fora desta fase).
- **RS8.** **Quem faz o quê (leitura minha, D-N720).** **O RH importa e confirma** o S-1010 (é cadastro de verba, e a `Origem` `interna` segue a permissão que o dicionário já tem para verba interna); o **contador classifica** (R17 e R18) e **o Financeiro não participa**. **Cancelar:** o lote **só se cancela antes da confirmação** (`importado`, `com_ocorrencia` ou `conferido`); depois de `cadastro_aplicado` **as versões já existem** e se mudam pelo cadastro (nova versão), **como qualquer verba**. **Reenviar o mesmo pacote** é seguro (RS3: sem mudança).

## 5. O que fica fora

- **Webservice do S-1010** (consulta ou envio pelo ERP): fora; o ERP **não envia** o S-1010 (a folha é externa).
- **Enviar o S-1010 ao eSocial a partir do ERP** (folha calculada no ERP): **já é assunto do módulo de eventos de tabela**, não desta proposta; o cadastro `Cad_Rh_Verba` tem os campos para isso.
- **Os processos** (`ideProcesso*`): só no arquivo (RS7).
- **Importar de planilha** a lista de verbas: continua pelo **arquivo de verbas** da folha externa (documento 259, 3.7), que **cria a pendência**; **S-1010 e pendência convivem**.
- **Outras tabelas e eventos do eSocial** (S-1000, S-1005, S-1020, S-1030, S-1050, S-1070 e os S-2xxx e S-3000 dos seus exemplos): **fora desta proposta** (Q263-10); o mecanismo (lote de cadastro por XML, tudo ou nada) **serviria de modelo**.
- **Contabilização das verbas:** só o contador (C376).

## 6. Perguntas para você

**Respondidas em 01/12/2026 (D-N723): Q263-1 a Q263-10, «seguir com as orientações».** Efeito de cada uma:

| Nº | O que ficou decidido |
|---|---|
| Q263-1 | O S-1010 usa o **lote da folha externa** (`xml_s1010`, `sem_apuracao`, `cadastro_aplicado`); **sem entidade nova** |
| Q263-2 | **Inclusão** cria a verba; **alteração** cria **nova versão** (nada é sobrescrito); **exclusão** não apaga nem encerra (**aviso**); alteração com **o mesmo início** de versão existente é ocorrência (`versao_mesmo_inicio`) |
| Q263-3 | (a) **`tpRubr` vira `Tipo`**; (b) **valores de criação fixos** (`Origem` interna, fórmula «folha externa», `Compoe_Media_Ferias`, `Compoe_Media_Decimo_Terceiro` e `Reflete_Dsr` falsos), **os mesmos na verba criada pela pendência** (fecha a lacuna da R17 do documento 259) |
| Q263-4 | Verba existente **com conteúdo diferente barra** (`rubrica_divergente`, com a diferença campo a campo); **igual não é erro** |
| Q263-5 | **Processo** (`ideProcesso*`) **só no arquivo**, com **aviso**; sem campo novo |
| Q263-6 | **O RH importa e confirma**; **o contador classifica** (`Contabilizavel`); o Financeiro não participa |
| Q263-7 | Valida-se **só o conteúdo do evento**: **sem exigir assinatura nem o espaço de nomes oficial**; o empregador (raiz do CNPJ) e o `Id` **continuam conferidos** |
| Q263-8 | O ERP **lê o envio de lote** (`envioLoteEventos`): processa cada `evtTabRubrica` na ordem do `Id` e **ignora** a assinatura e o `ideTransmissor`; evento de **outro tipo** no lote é `xml_fora_do_esquema` |
| Q263-9 | **Leiaute 2.x (2017) é barrado** com a mensagem «leiaute antigo não suportado»; **não** se leem `codIncSIND`, `repDSR`, `rep13`, `repFerias` e `repAviso` |
| Q263-10 | **Só o S-1010 agora.** As outras tabelas (**S-1000, S-1005, S-1020 e S-1030**) **uma por vez, depois**, como **proposta minha**; os **eventos do trabalhador (S-2xxx e S-3000)** pedem **desenho próprio** |

**Nenhuma pergunta aberta.** **Material que ajuda (não bloqueia):** um S-1010 de **alteração**, de **exclusão** e de rubrica **com data de fim**, no leiaute **S-1.x**, de uma folha real. **Do meu lado:** a proposta das **outras tabelas do eSocial** (começando pelo cargo e pela lotação, de que a folha precisa depois das verbas).

## 7. Para o contador (documento 188)

**Nenhuma pergunta nova.** A **C376** continua como está (contas, lançamentos, chaves e dimensões por verba). O S-1010 só **adianta** os campos do eSocial: **o contador responde menos, não mais**.

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N720 | **Proposta de Alberto aprovada na Q259-8 (c) e iniciada no «próximo passo» (30/11/2026): importar o S-1010 para cadastrar as verbas.** **Proposta (documento 263, versão 1):** XML do S-1010 pelo **lote da folha externa** (+3 valores: `xml_s1010`, `sem_apuracao`, `cadastro_aplicado`); **inclusão cria, alteração cria nova versão, exclusão só avisa**; ordem pelo `Id` e **dobra** no pacote; verba criada com **`Contabilizavel` vazio**; **valores de criação fixos** (também na pendência); processo só no arquivo; **RH importa, contador classifica**. **Efeito se aprovado:** **8 valores de enumeração** (3 no lote, 5 nas ocorrências), **nenhuma entidade, nenhum campo, nenhuma Carga** (1.289 / 15.168 / 3.846); **6 perguntas** (Q263-1 a Q263-6); **sem pergunta nova ao contador**. **Nada aplicado** | Proposta |
| D-N721 | **Amostras do S-1010 enviadas por Alberto (01/12/2026): dois XML de inclusão (salário base e desconto de INSS), sem texto.** **Leitura minha:** são o material de exemplo que pedi na versão 1. **Resultado do teste (seção 3.6):** o mapeamento da seção 3.2 **fecha** nos dois; o `Id` confirma a ordenação (data e hora mais sequencial); os dois **não passam no esquema S-1.3** por dois motivos que não são do conteúdo (**espaço de nomes** `http://esocial.gov.br` e **ausência de `ds:Signature`**). **Proposto:** **RS2 (a)** passa a validar **só o conteúdo do evento** (**Q263-7**); `tpAmb` 2 gera aviso. **Efeito:** nenhuma mudança nos números (8 valores de enumeração; 1.289 / 15.168 / 3.846); **1 pergunta nova** (Q263-7). **Nada aplicado** | Material enviado |
| D-N722 | **24 arquivos XML do eSocial e a página «todos os layouts» (01/12/2026), sem texto.** **Leitura minha:** o material de exemplo e a referência do leiaute. **Resultado:** os arquivos são **exemplos do leiaute 2.2.2 (2017, produção restrita)** de 12 eventos (S-1000, S-1005, S-1010, S-1020, S-1030, S-1050, S-2100, S-2190, S-2200, S-2205, S-2206 e S-3000), cada um **solto** e em **envio de lote** (vários eventos, cada um assinado); o S-1010 deles **não tem `ideTabRubr`** e **tem cinco campos que o S-1.3 não tem**; a página é o leiaute **S-1.0 até a NT 05/2022** (41 eventos), **mais antigo que o S-1.3** dos esquemas. **Proposto:** ler o **envio de lote** (Q263-8), **barrar o leiaute 2.x** com mensagem clara (Q263-9) e **manter o alcance no S-1010** (Q263-10). **Efeito:** nenhuma mudança nos números (8 valores de enumeração; 1.289 / 15.168 / 3.846); **3 perguntas novas** (Q263-8 a Q263-10). **Nada aplicado** | Material enviado |
| D-N723 | **Respostas de Alberto (01/12/2026): «Q263-1 a Q263-10, seguir com as orientações».** **Decidido:** as **dez recomendações** (seção 6): S-1010 pelo **lote da folha externa**; **inclusão cria, alteração cria versão, exclusão só avisa**; **`tpRubr` vira `Tipo`** e **valores de criação fixos, também na pendência**; **divergente barra**; **processo só no arquivo**; **RH importa, contador classifica**; **só o conteúdo do evento é validado**; **lê o envio de lote**; **leiaute 2.x é barrado**; **alcance só o S-1010** (outras tabelas, uma por vez, depois). **Efeito:** **aprovado para o próximo «consolidar»**: **8 valores de enumeração**, nenhuma entidade, campo ou Carga (1.289 / 15.168 / 3.846); **nenhuma pergunta aberta**. **Nada aplicado** | Resposta |
| D-N724 | **Consolidação da revisão 64 (01/12/2026).** Pedido de Alberto (01/12/2026): **«consolidar»**. **Decidido (leitura minha):** aplicar ao dicionário **o desenho do documento 263, versão 4** (D-N720 a D-N723): o **XML do S-1010** (tabela de rubricas) entra **pelo lote da folha externa** e cadastra as verbas (`Cad_Rh_Verba`); **8 valores de enumeração** (`xml_s1010` em `Formato_Arquivo`, `sem_apuracao` em `Indicador_Apuracao`, `cadastro_aplicado` em `Situacao` e cinco ocorrências: `rubrica_divergente`, `rubrica_nao_cadastrada`, `versao_mesmo_inicio`, `natureza_rubrica_desconhecida` e `codigo_incidencia_invalido`) e as descrições do lote e de `Cad_Rh_Verba` (`Motivo_Vigencia`, `Origem`, `Formula`, `Contabilizavel`); **nenhuma entidade, nenhum campo e nenhuma Carga**. **Efeito:** **1.289 entidades, 15.168 campos e 3.846 referências** (sem mudança); 277 mestres e 376 domínios; Folha & RH na revisão 36 (Fase 0 continua na 104); DDL com 1.566 tabelas, 4.123 chaves estrangeiras, 4.211 índices e 12.851 comentários, executado em PostgreSQL 16 sem erro; T-SQL com 22.752 comandos (só lido); auditoria com 0 achados em aberto (documento 264) | Pedido |

## 9. O que foi aplicado

**Tudo, na revisão 64 (01/12/2026; documento 264).** O dicionário passou da revisão 63 para a **64** e **não mudou de tamanho** (1.289 entidades, 15.168 campos, 3.846 referências). Entraram **8 valores de enumeração** (`Formato_Arquivo` = `xml_s1010`; `Indicador_Apuracao` = `sem_apuracao`; `Situacao` = `cadastro_aplicado`; `Codigo_Ocorrencia` = `rubrica_divergente`, `rubrica_nao_cadastrada`, `versao_mesmo_inicio`, `natureza_rubrica_desconhecida` e `codigo_incidencia_invalido`) e as descrições do lote (`Competencia`, `Ano_Referencia`, `Quantidade_Registros`) e de `Cad_Rh_Verba` (`Motivo_Vigencia`, `Origem`, `Formula`, `Contabilizavel`). **Nenhuma entidade, campo ou Carga.** Folha & RH foi para a revisão 36; o DDL rodou em PostgreSQL 16 sem erro e a auditoria fechou com 0 achados.

## 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes de 24/11/2026; vigências 01/12/2026, 14/12/2026 e 18/01/2027): li `evtTabRubrica` (S-1010) **nos três**. **Os de 14/12/2026 e 18/01/2027 são idênticos entre si; o de 01/12/2026 só difere em 4 valores de `codIncCP`** (`23`, `24`, `27` e `28`, salário-paternidade, que ele não tem). Os nomes, os tamanhos e a estrutura do evento valem para os três.
- **Não li o manual de orientação do eSocial** para o S-1010 (só o esquema): as **regras de preenchimento** (por exemplo, quais códigos de incidência cabem em cada natureza de rubrica, ou a obrigatoriedade do código `31` do FGTS na natureza `9253`) **não são conferidas pelo ERP** além do que `Cad_Rh_Codigo_Incidencia` já guarda (vigência e `Restrito_Ao_Tipo_Rubrica`).
- **A ordenação pelo `Id`** (RS2 d) é **leitura minha**: o `Id` de 36 caracteres traz a data e hora do envio (padrão `AAAAMMDDHHMMSS` mais sequencial), **mas o esquema só fixa o formato do `Id`**; **confirmo no primeiro pacote real**.
- **A «dobra» da inclusão com alteração de mesmo início** (RS2 e) e a **cópia do que o S-1010 não traz** (RS4) são **leituras minhas** do que a Fase 0 permite (**início único por registro**, versões que **não se sobrepõem**, nada sobrescrito).
- **Tenho só duas amostras do S-1010 (01/12/2026)**, ambas de **inclusão** e **sem assinatura nem o espaço de nomes oficial** (seção 3.6): **não vi** alteração, exclusão, `novaValidade`, `fimValid`, rubrica com `ideProcesso*`, `codIncCPRP`, `codIncPisPasep`, `tetoRemun` nem pacote com muitos eventos. O que escrevi para esses casos vem **do esquema**, não de arquivo real. **Não sei se as amostras são de um sistema de folha real** (os dados parecem de exemplo: inscrição `12345678`); **se os arquivos reais forem assinados e no espaço de nomes oficial, a validação completa também serve** (Q263-7). **Mais amostras ajudam**: uma **alteração**, uma **exclusão** e uma rubrica **com data de fim**.
- **Versão 3 (01/12/2026):** os 24 arquivos são **todos do leiaute 2.2.2 (2017)** e **todos de inclusão ou de evento único**: **continuo sem ver um S-1010 do S-1.3 de um sistema de folha real** nem uma alteração ou exclusão de rubrica. **Li só o índice da página dos leiautes** (S-1.0, NT 05/2022), **não a seção do S-1010**; o que escrevo do S-1.3 vem **dos esquemas XSD**. **O esquema do envio de lote não veio nos pacotes**: a leitura do lote (RS2 a) é **só pelos exemplos**. A relação dos eventos com as entidades do dicionário (3.7) é **só por nome**.
- **A lacuna da R17** (RS6) é **minha** (o documento 259 não definiu `Origem` e os três indicadores da verba criada pela pendência); a proposta a fecha **para os dois caminhos**, mas **depende da sua resposta à Q263-3 (b)**.

- **Correção (01/12/2026, documento 265):** a lista «S-1000, S-1005, S-1020 e S-1030» deste documento **tinha um evento que não existe**: o **S-1030 (cargos) não está no esquema S-1.3** (só S-1000, S-1005, S-1010, S-1020 e S-1070). As outras tabelas, uma por vez, são **S-1020, S-1005, S-1070 e S-1000**; o cargo vem do evento do contrato.

Próximos números: D-N725, contador C377, RS9 e Q263-11 (deste documento; as regras RS1 a RS8 estão aprovadas e aplicadas na revisão 64, e as perguntas Q263-1 a Q263-10 respondidas), R28 e Q259-17 (do documento 259), Q252-12, R159 (do documento 250), Q250-79, Q251-9.

# Origem: documento 265

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 02/12/2026.*

## Proposta: importar o S-1020 (tabela de lotações tributárias) para cadastrar as lotações — Documento 265 (versão 3)

*Versão 4 (07/12/2026): você escreveu **«consolidar»** e a **revisão 72** aplicou a **RL7** (Q274-1: as Tabelas 12 e 22 do eSocial em duas entidades com vigência) e a **RM10** do documento 270 (`tpAmb`). Documento 290.*

*Versão 3 (02/12/2026): você escreveu **«consolidar»** e a **revisão 65** aplicou ao dicionário o desenho da versão 2: **7 valores de enumeração** (`xml_s1020` e seis ocorrências) e as descrições do lote, da ocorrência e das duas entidades de lotação; **nenhuma entidade, campo ou Carga** (**1.289 entidades, 15.168 campos e 3.846 referências**, sem mudança; documento 266, D-N730). Sem pergunta nova e sem mudança de desenho.*

*Versão 2 (02/12/2026): você respondeu **«Q265-1 a Q265-6, seguir recomendações»**. **Decidido (D-N729): as seis recomendações estão aprovadas**, **para o próximo «consolidar»**: o **S-1030 fica fora** (Q265-1); **S-1020 pelo lote da folha externa**, com as regras do documento 263 (Q265-2); **terceiros suspensos sem a linha e com aviso** (Q265-3); **operador portuário barra e proprietário da obra avisa** (Q265-4); **lote misto recusado** (Q265-5); **ordem S-1005, S-1070 e S-1000** (Q265-6). **Efeito:** **7 valores de enumeração**, nenhuma entidade, campo ou Carga (1.289 / 15.168 / 3.846); **nenhuma pergunta aberta**. **Nada aplicado.***

*No «próximo passo» fui ao que era meu na fila: a proposta das **outras tabelas do eSocial**, uma por vez (documento 263, Q263-10). **Isto foi aplicado ao dicionário na revisão 65** (02/12/2026, depois do seu «consolidar»; documento 266). **Achado que muda a lista:** o **S-1030 (tabela de cargos) não existe no esquema S-1.3**; os seus XML de cargo são do leiaute 2.2.2 (2017). Por isso comecei pelo **S-1020 (lotação tributária)**, que existe e já tem entidade no dicionário. **Resumo:** o S-1020 entra pelo **mesmo lote da folha externa** do S-1010, com **as mesmas regras** (documento 263, RS1 a RS8), **sem entidade nova e sem campo novo** (só **7 valores de enumeração**); ele **cadastra e atualiza** `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`. **Dois grupos do evento não têm lugar no dicionário** (operador portuário e proprietário da obra): decido com você nas perguntas abaixo.*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

1. **O S-1030 saiu do eSocial.** Os três pacotes de esquemas S-1.3 (vigências de 01/12/2026, 14/12/2026 e 18/01/2027) trazem só **cinco eventos de tabela**: **S-1000** (`evtInfoEmpregador`), **S-1005** (`evtTabEstab`), **S-1010** (`evtTabRubrica`), **S-1020** (`evtTabLotacao`) e **S-1070** (`evtTabProcesso`). **Não há `evtTabCargo`.** O cargo e o CBO hoje viajam **dentro do evento do contrato** (S-2200 e afins), que pede **desenho próprio** (documento 263, Q263-10). Os seus XML de cargo são de 2017 e **ficam barrados** pela regra do leiaute antigo (Q263-9).
2. **O S-1020 entra pelo lote da folha externa**, com `Formato_Arquivo` = **`xml_s1020`** (valor novo), `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado` (os dois **já existem** desde a revisão 64).
3. **As regras são as do S-1010** (documento 263): **inclusão cria, alteração cria nova versão (nunca sobrescreve), exclusão só avisa**; lote **tudo ou nada**; lê **evento solto, envio de lote e pasta compactada**; valida **só o conteúdo do evento** (sem exigir assinatura nem o espaço de nomes); **leiaute 2.x é barrado**; **o RH importa e o contador não participa** (a lotação não tem contabilização).
4. **O mapeamento fecha em quase tudo** (seção 3.2): `codLotacao`, `tpLotacao`, `fpas`, `codTercs`, `codTercsSusp`, a inscrição da lotação e a do contratante da empreitada têm campo. **Faltam dois grupos:** o **operador portuário** (`dadosOpPort`: alíquota RAT e FAP) e a **inscrição do proprietário da obra** (`tpInscProp` e `nrInscProp`).
5. **A suspensão de terceiros** (`codTercsSusp` com `infoProcJudTerceiros`) esbarra numa regra do dicionário: a linha de terceiros suspensa **exige o processo**, e o processo **fica no arquivo** (como no S-1010). **Proposta:** a linha suspensa **não é criada**, e a ocorrência diz para o RH cadastrar a suspensão (seção 3.4).
6. **Efeito no dicionário, se aprovado:** **7 valores de enumeração** (1 em `Formato_Arquivo` e 6 em `Codigo_Ocorrencia`) e descrições; **nenhuma entidade, nenhum campo, nenhuma Carga** (1.289 / 15.168 / 3.846).
7. **Perguntas novas: Q265-1 a Q265-6**, todas com recomendação. **Nenhuma pergunta nova ao contador.**

## 2. O que li

- **Esquema XSD do S-1020** (`evtTabLotacao`, S-1.3), **nos três pacotes**: o arquivo é **idêntico nos três**. Estrutura: `ideEvento`, `ideEmpregador`, `infoLotacao` com **uma** operação (`inclusao`, `alteracao` ou `exclusao`); `ideLotacao` (`codLotacao`, `iniValid`, `fimValid` opcional); `dadosLotacao` (`tpLotacao`, `tpInsc` e `nrInsc` opcionais, `fpasLotacao` com `fpas`, `codTercs`, `codTercsSusp` opcional e `infoProcJudTerceiros` opcional, `infoEmprParcial` opcional, `dadosOpPort` opcional); `novaValidade` na alteração.
- **Os seus dois exemplos de S-1020** (`S1020.xml` e `S1020_EnvioLote.xml`): **leiaute 2.2.2 (2017)**, **uma inclusão** (lotação `1`, tipo `01`, FPAS `507`, terceiros `0000`). **O formato é o mesmo do S-1.3** nesse trecho, mas o espaço de nomes é `v02_02_02`: **a regra do leiaute antigo os barra** (Q263-9). Como amostra do **mapeamento** servem; como arquivo de **teste da importação**, preciso de **um S-1020 do S-1.x** (seção 10).
- **O dicionário:** `Cad_Rh_Lotacao_Tributaria` (15 campos, com vigência) e `Cad_Rh_Lotacao_Terceiros` (8 campos, com vigência) e os domínios `tipo_lotacao_esocial` (Tabela 10), `fpas_esocial` e `codigo_terceiros_esocial` em `Cad_Classe_Sistema`.
- **Não li** o manual de orientação do eSocial para o S-1020: as **regras de preenchimento** (por exemplo, qual `tpLotacao` cabe em cada classificação tributária do S-1000, ou o `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS`) **não são conferidas pelo ERP** além do que os domínios já guardam.

## 3. Desenho

### 3.1 Como o S-1020 entra

Igual ao S-1010 (documento 263, seção 3.1): a tela de importação da folha externa recebe o arquivo, o ERP **lê, valida e mostra as ocorrências**, e, **sem ocorrência**, o usuário **confirma** e o lote vira `cadastro_aplicado`, **numa transação**. O lote guarda o arquivo, o hash, o usuário e a data e hora; `Quantidade_Registros` = eventos `evtTabLotacao` lidos. O **hash já importado** continua barrando o mesmo arquivo (R20 do documento 259).

### 3.2 Mapeamento do evento para o dicionário

| **S-1020 (S-1.3)** | **Dicionário** | **Observação** |
|---|---|---|
| `ideEmpregador` (`nrInsc`, raiz do CNPJ) | `ID_Empresa` de `Cad_Rh_Lotacao_Tributaria` | Igual ao S-1010: a raiz tem de ser a de **uma empresa do ERP** |
| `codLotacao` | `Codigo_Lotacao` | Código da empresa; é a **identidade** junto com a empresa |
| `iniValid` e `fimValid` | `Vigencia_Inicio` (1º dia do mês) e `Vigencia_Fim` (último dia do mês; ausente = 31/12/9999) | Mesma regra do S-1010 (RS3 e RS4) |
| `tpLotacao` | `ID_Tipo_Lotacao` (domínio `tipo_lotacao_esocial`, Tabela 10) | Código que o domínio não tem = `tipo_lotacao_desconhecido` |
| `tpInsc` e `nrInsc` da lotação | `Tipo_Inscricao_Lotacao` (cnpj, cpf, cno) e `Numero_Inscricao_Lotacao` | Opcionais no evento e no dicionário |
| `fpas` | `ID_Fpas` (domínio `fpas_esocial`) | FPAS que o domínio não tem = `fpas_desconhecido` |
| `codTercs` | linha de `Cad_Rh_Lotacao_Terceiros` com `Suspenso` = falso | Código de 4 posições; o que o domínio `codigo_terceiros_esocial` não tem = `codigo_terceiros_desconhecido` |
| `codTercsSusp` e `infoProcJudTerceiros` | linha com `Suspenso` = verdadeiro **exige** `ID_Processo_Suspensao` | **Esbarra na regra do dicionário** (seção 3.4; Q265-3) |
| `infoEmprParcial` (`tpInscContrat`, `nrInscContrat`) | `Tipo_Inscricao_Contratante` e `Numero_Inscricao_Contratante` | Empreitada parcial ou subempreitada (`tpLotacao` 02) |
| `infoEmprParcial` (`tpInscProp`, `nrInscProp`) | **não tem campo** | Proprietário da obra (opcional); **aviso** (Q265-4) |
| `dadosOpPort` (`aliqRat`, `fap`) | **não tem campo** | Só para `tpLotacao` 08 (operador portuário); **barra** (Q265-4) |
| (nada) | `ID_Filial` | O evento não diz o estabelecimento: fica **vazio**; o RH completa pelo cadastro, se quiser |

A versão criada traz `Motivo_Vigencia` = «Importação do S-1020, lote *n*, evento *Id*». As linhas de terceiros **nascem com a mesma vigência** da versão da lotação e, na alteração, são **refeitas a partir do evento** (o `codTercs` é obrigatório nele).

### 3.3 O que se repete do documento 263

Sem mudança: ordem pelo `Id` e dobra de eventos do mesmo início (RS2 d e e); inclusão cria e **igual = sem mudança**, **diferente no mesmo período = divergente** (RS3; aqui `lotacao_divergente`); alteração cria **nova versão** e encerra a anterior no dia anterior, `versao_mesmo_inicio` (RS4); exclusão **só avisa** (RS5); o que o evento não traz é **copiado** da versão anterior (inclusive `ID_Filial`); `tpAmb` 2 gera aviso; o lote só se cancela antes da confirmação (RS8). **Não há «valores de criação» nem pendência de classificação**: a lotação não tem contabilização e **nada nela é do contador**.

### 3.4 A suspensão de terceiros

`codTercsSusp` diz qual código de terceiros está **suspenso por decisão judicial**, e `infoProcJudTerceiros` traz o **número do processo** e o **código da suspensão** (`codSusp`). No dicionário, a linha suspensa de `Cad_Rh_Lotacao_Terceiros` **exige** `ID_Processo_Suspensao`, que aponta para `Mov_Processo_Suspensao` (e este para `Cad_Processo`). Como no S-1010 (RS7), **o processo fica no arquivo**: criar processo e suspensão por importação é **desenho à parte**. **Proposta (Q265-3):** o ERP cria a lotação **só com a linha de terceiros normal** (`codTercs`), **não cria a linha suspensa** e gera **aviso** («a lotação tem terceiros suspenso por decisão; cadastre o processo e a suspensão no ERP; veja o XML guardado no lote»). Assim **nenhuma regra do dicionário é quebrada** e **nada se perde**: o XML fica no lote.

## 4. Regras

- **RL1.** **O S-1020 entra pelo lote da folha externa (Q265-2).** `Formato_Arquivo` = `xml_s1020`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; `Quantidade_Registros` = eventos lidos. **Valem as regras RS1 a RS8 do documento 263** (inclusão, alteração, exclusão, divergência, `Id`, esquema, leiaute antigo, quem faz o quê), trocando verba por lotação e rubrica por lotação tributária.
- **RL2.** **Um tipo de evento por lote (Q265-5).** Um lote `xml_s1020` só lê `evtTabLotacao`; **evento de outro tipo** (inclusive S-1010) = `xml_fora_do_esquema`, com a mensagem «este lote é de S-1020; importe o S-1010 em outro arquivo». O mesmo vale ao contrário para o `xml_s1010`.
- **RL3.** **Tabelas do domínio (Q265-2).** `tpLotacao`, `fpas` e `codTercs` são **procurados** nos domínios `tipo_lotacao_esocial`, `fpas_esocial` e `codigo_terceiros_esocial`; código que o domínio **não tem** barra o lote (`tipo_lotacao_desconhecido`, `fpas_desconhecido` e `codigo_terceiros_desconhecido`); quem completa o domínio é a Carga, **não a importação**.
- **RL4.** **Terceiros suspensos não viram linha (Q265-3).** Ver 3.4: aviso, sem criar a linha suspensa.
- **RL5.** **Campos sem destino (Q265-4).** **Operador portuário** (`dadosOpPort`) **barra** o lote (`campo_sem_destino`: a alíquota RAT e o FAP não têm campo e a lotação ficaria **incompleta sem o usuário saber**); a **inscrição do proprietário da obra** (`tpInscProp` e `nrInscProp`) gera **aviso** e segue.
- **RL6.** **A lotação não é contábil.** Nenhuma pendência de classificação, nenhum valor de criação, nenhuma pergunta ao contador; **o contador não participa**.
- **RL7.** **Conferências das Tabelas 12 e 22 (documento 274, Q274-1; D-N777; aplicada na revisão 72).** A **classificação** vem da versão do empregador (`Cad_Rh_Empregador_Esocial`) vigente no `iniValid` da lotação. **(1)** O par tipo de lotação × classificação tem de estar em `Cad_Rh_Lotacao_Classificacao_Permitida`; **(2)** o par FPAS × classificação, em `Cad_Rh_Fpas_Classificacao_Permitida`; **(3)** na lotação tipo 08 o FPAS é 680 e os terceiros 0131 (parâmetro `esocial_lotacao_08_fpas_terceiros`). Quem falha **barra** (`xml_fora_do_esquema`). **Sem versão do empregador:** avisa e não confere. **Aviso**, sem barrar, para terceiros 0067, 0071 e 0075 com vigência de 05/2026 em diante (parâmetro `esocial_terceiros_convenio_encerrado`). **A carga das duas tabelas (124 e 269 pares) ainda não entrou.** Vale também **RM10** (`tpAmb` diferente de 1 barra; documento 270).

## 5. O que fica fora

- **S-1030 (cargo):** **não existe no S-1.3**; o cargo e o CBO vêm do evento do contrato (S-2200), **desenho próprio**.
- **S-1000, S-1005 e S-1070:** propostas minhas, **uma por vez, depois** (Q265-6): o S-1005 (estabelecimento) mexe em `Cad_Filial` e o S-1000 (empregador), em `Cad_Empresa`, que são **cadastros centrais**; o S-1070 (processo) é o que **permitiria** criar a suspensão da seção 3.4.
- **Eventos do trabalhador** (S-2xxx e S-3000): desenho próprio, como no documento 263.
- **Operador portuário e proprietário da obra:** sem campo (Q265-4).

## 6. Perguntas para você (**todas respondidas em 02/12/2026: «seguir recomendações», D-N729**)

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q265-1 | **O S-1030 não existe no S-1.3.** O cargo e o CBO ficam para o **desenho do contrato (S-2200)** e os seus XML de cargo de 2017 **não são lidos**? | **Sim**: não há o que importar como tabela; o `Cad_Rh_Cargo` continua cadastro do RH |
| Q265-2 | **S-1020 pelo mesmo lote da folha externa**, com o formato novo `xml_s1020` e **as regras do documento 263** (inclusão cria, alteração cria nova versão, exclusão só avisa, divergente barra; domínio desconhecido barra)? | **Sim** |
| Q265-3 | **Terceiros suspensos (`codTercsSusp`):** criar a lotação **sem a linha suspensa** e **avisar** (o processo fica no arquivo), em vez de criar a linha suspensa sem processo ou de criar o processo por importação? | **Sim, sem a linha suspensa e com aviso**: não quebra a regra do dicionário e o XML fica no lote; o processo por importação seria o S-1070, depois |
| Q265-4 | **Operador portuário (`dadosOpPort`):** o lote é **barrado** (`campo_sem_destino`); **proprietário da obra** (`tpInscProp`): só **aviso**. A Mlegate **tem** operador portuário ou obra de empreitada? | **Barrar o operador portuário e só avisar o proprietário**; se a Mlegate **tem** algum desses casos, peço os campos depois (**não sei**) |
| Q265-5 | **Lote misto** (S-1010 e S-1020 no mesmo envio): o ERP **recusa** com mensagem e o usuário separa o arquivo, ou lê os dois tipos no mesmo lote? | **Recusar com mensagem**: os seus exemplos são **um arquivo por tipo de evento**, e o hash do arquivo impede importá-lo duas vezes; ler os dois exigiria um formato único para todas as tabelas |
| Q265-6 | **A ordem das próximas tabelas:** S-1005 (estabelecimento), depois S-1070 (processo) e por último o S-1000 (empregador), ou outra ordem? | **S-1005, S-1070 e S-1000**, uma por vez, só quando você pedir |

## 7. O que muda para o contador

**Nenhuma pergunta nova.** A **C376** continua como está. A lotação **não tem parte contábil**.

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N728 | **«Próximo passo» (01/12/2026): proposta do S-1020 (documento 265, versão 1; nada aplicado).** **Achado:** o **S-1030 não existe no esquema S-1.3** (só S-1000, S-1005, S-1010, S-1020 e S-1070); os seus XML de cargo são do leiaute 2.2.2. **Proposto:** o **S-1020** pelo lote da folha externa (`xml_s1020`), com as regras do documento 263; **terceiros suspensos sem a linha e com aviso**; **operador portuário barra** e **proprietário da obra avisa**; **um tipo de evento por lote**. **Efeito se aprovado:** **7 valores de enumeração** (1 no lote, 6 nas ocorrências), **nenhuma entidade, campo ou Carga** (1.289 / 15.168 / 3.846); **6 perguntas** (Q265-1 a Q265-6); **sem pergunta nova ao contador**. **Nada aplicado** | Pedido |
| D-N729 | **Respostas de Alberto (02/12/2026): «Q265-1 a Q265-6, seguir recomendações».** **Decidido:** as **seis recomendações** do documento 265: (Q265-1) o **S-1030 fica fora** (não existe no S-1.3; o cargo vem do desenho do contrato) e os XML de cargo de 2017 não são lidos; (Q265-2) o **S-1020 entra pelo lote da folha externa** (`xml_s1020`) com as regras do documento 263; (Q265-3) **terceiros suspensos sem a linha suspensa e com aviso**; (Q265-4) **operador portuário barra** o lote e **proprietário da obra só avisa**; (Q265-5) **lote misto é recusado** com mensagem (um tipo de evento por lote); (Q265-6) a ordem das próximas tabelas é **S-1005, S-1070 e S-1000**, uma por vez, quando ele pedir. **Efeito:** **aprovado para o próximo «consolidar»**: **7 valores de enumeração** (`Formato_Arquivo` = `xml_s1020`; `Codigo_Ocorrencia` = `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino`) e as descrições de `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`; **nenhuma entidade, campo ou Carga** (1.289 / 15.168 / 3.846); **nenhuma pergunta aberta**. **Nada aplicado** | Resposta |
| D-N730 | **Consolidação da revisão 65 (02/12/2026).** Pedido de Alberto (02/12/2026): **«consolidar»**. **Decidido (leitura minha):** aplicar ao dicionário **o desenho do documento 265, versão 2** (D-N728 e D-N729): o **XML do S-1020** (tabela de lotações tributárias) entra **pelo lote da folha externa** (`xml_s1020`) e cadastra as lotações (`Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`), com as regras do S-1010; **7 valores de enumeração** (`xml_s1020` em `Formato_Arquivo` e seis ocorrências: `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino`) e as descrições do lote, da ocorrência e das duas entidades de lotação; **nenhuma entidade, nenhum campo e nenhuma Carga**. **Efeito:** **1.289 entidades, 15.168 campos e 3.846 referências** (sem mudança); 277 mestres e 376 domínios; Folha & RH na revisão 37 (Fase 0 continua na 104); DDL com 1.566 tabelas, 4.123 chaves estrangeiras, 4.211 índices e 12.851 comentários, executado em PostgreSQL 16 sem erro; T-SQL com 22.752 comandos (só lido); auditoria com 0 achados em aberto (documento 266) | Pedido |

## 9. O que foi aplicado

**Tudo, na revisão 65 (02/12/2026; documento 266).** O dicionário passou da revisão 64 para a **65** e **não mudou de tamanho** (1.289 entidades, 15.168 campos, 3.846 referências). Entraram **7 valores de enumeração** (`Formato_Arquivo` = `xml_s1020`; `Codigo_Ocorrencia` = `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino`) e as descrições do lote, da ocorrência e de `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`. **Nenhuma entidade, campo ou Carga.** Folha & RH foi para a revisão 37; o DDL rodou em PostgreSQL 16 sem erro e a auditoria fechou com 0 achados.

## 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes; li o `evtTabLotacao` **nos três**, idêntico); **a lista dos cinco eventos de tabela** vem da pasta dos pacotes. **Não conferi** o manual de orientação do eSocial (S-1.3) do S-1020.
- **Os seus exemplos de S-1020 e S-1030** são do **leiaute 2.2.2**: o S-1020 tem o mesmo desenho nos campos que o dicionário usa, mas **não é do S-1.3**. **Preciso de um S-1020 do S-1.x** (de preferência com **alteração**, com **terceiros suspenso** ou com **`fimValid`**), **sem bloquear** a decisão.
- **Os domínios** (`tipo_lotacao_esocial`, `fpas_esocial`, `codigo_terceiros_esocial`) **estão no dicionário**, mas **não conferi os valores da Carga** contra a Tabela 10 e a Tabela 04 do eSocial.
- **O desenho da seção 3.4** (não criar a linha suspensa) é **leitura minha** da regra do dicionário («`ID_Processo_Suspensao` obrigatório quando `Suspenso`»).
- **Não testei** a importação: não há S-1020 do S-1.x para teste.

- **Correção (02/12/2026, documento 267):** na seção 5 deste documento escrevi que o **S-1005 «mexe em `Cad_Filial`»**; ele só **lê** `Cad_Filial` (acha a filial pela inscrição) e **grava** `Cad_Rh_Estabelecimento_Esocial`. O S-1000 é que mexe em `Cad_Empresa`.

Próximos números: D-N731, contador C377, RL8 e Q265-7 (deste documento), R28 e Q259-17 (do documento 259), RS9 e Q263-11 (do documento 263).

# Origem: documento 267

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 02/12/2026.*

## Proposta: importar o S-1005 (tabela de estabelecimentos) para cadastrar os dados do eSocial da filial — Documento 267 (versão 7)

*Revisão 72 (07/12/2026; documento 290, D-N786): a regra **RM10** do documento 270 (Q270-8) vale também para este documento: evento com `tpAmb` diferente de 1 (2, 7, 8 ou 9) é **barrado** como `xml_fora_do_esquema`. Não se importa nada da produção restrita.*

*Versão 7 (04/12/2026): você escreveu **«consolidar»** e a **revisão 66** aplicou ao dicionário o desenho da versão 6 (**D-N740**, documento 269): **5 valores de enumeração** (`xml_s1005`; `estabelecimento_divergente`, `cnae_desconhecido`, `inscricao_nao_suportada` e `obra_nao_cadastrada`), **5 campos de `Cad_Rh_Estabelecimento_Esocial` opcionais**, **1 campo novo** (`Cad_Cno_Obra.Observacoes`) e as descrições; **1.289 entidades, 15.169 campos, 3.846 referências**. **Sem pergunta aberta.** O documento próprio da alocação temporária em obra (Q267-5) será o **271** (o **270** é a proposta do S-1000). **O DDL e a auditoria não foram regerados** (documento 269, seção 4).*

*Versão 6 (03/12/2026): você respondeu **«Q267-5 e Q267-7, seguir com a recomendação»**. **Decidido (D-N739):** (Q267-5) **abro um documento próprio** para a **alocação temporária de colaborador e o projeto prestado numa obra**, sobre `Cad_Cno_Obra` e `Cad_Local_Operacao`, **depois da consolidação do S-1005** e **sem bloquear** o S-1005; (Q267-7) entra **só o campo «Observações»** em `Cad_Cno_Obra` (**texto opcional**, para os outros endereços da obra; **1 campo novo**), e o **alvará de construção fica fora por ora**. **Efeito (aprovado para o próximo «consolidar»):** **5 valores de enumeração**, **5 campos opcionais** e **1 campo novo** (`Observacoes` em `Cad_Cno_Obra`): **1.289 entidades, 15.169 campos** e 3.846 referências. **Sem pergunta aberta neste documento.** **Nota:** você não disse se a Mlegate é dona ou responsável por alguma obra; **sem essa informação o alvará continua fora** (se ela for, o alvará passa a fazer sentido e eu reabro). **Nada aplicado.***

*Versão 5 (02/12/2026): você mandou **duas páginas da Receita sobre o CNO** (a página geral e «Como cadastrar minha obra»). **Li as duas, e as abas da segunda** (Inscrição, Alvará, Responsáveis, Informações e Contratantes; **a leitura automática não carregava as abas, abri no navegador do app**). **O que elas confirmam:** o CNO tem **endereço e local próprios**, preenchidos **na própria inscrição da obra**, e o responsável é um **CPF ou CNPJ com um vínculo** (construtora, consórcio, líder, proprietário, dono da obra, incorporador, nome coletivo): **o que você disse e o que o dicionário já tem** (`Cad_Cno_Obra` e `Cad_Cno_Responsavel`). **Nada muda no desenho do S-1005.** **Achados pequenos** (seção 3.6) viram a **pergunta nova Q267-7**. **Nada aplicado.***

*Versão 4 (02/12/2026): você corrigiu o meu texto: **«o CNO não é uma filial; pode ser vinculado a uma filial sem problemas, mas o CNO é independente, é só vinculado a um CNPJ (que pode ser uma filial); o endereço e o local não são necessariamente os mesmos, o endereço é independente da empresa»**. **Decidido (D-N734), leitura minha:** isto **responde a Q267-6 com «sim» e com uma ressalva**. **O CNO não é filial:** é a obra de `Cad_Cno_Obra`, com **endereço, local e situação próprios** (o ERP já os guarda na obra; `Cad_Cno_Responsavel` liga a obra aos CNPJ ou CPF responsáveis). **O vínculo com a filial é só um vínculo:** o estabelecimento do eSocial por CNO (`Cad_Rh_Estabelecimento_Esocial`) aponta para a **filial do CNPJ do `cnpjResp`** **e** para a **obra**, e **nada se copia da filial para a obra nem o contrário** (endereço, município e CIB ficam na obra). **Eu usava «estabelecimento por CNO» como o eSocial usa** (no eSocial o CNO entra na tabela de estabelecimentos); **no ERP ele não é filial**, e o texto abaixo agora diz isso. **Nenhuma pergunta nova; fica aberta só a Q267-5.** **Efeito:** nenhuma mudança nos números (**5 valores de enumeração** e **5 campos opcionais**; 1.289 / 15.168 / 3.846). **Nada aplicado.***

*Versão 3 (02/12/2026): você respondeu **«Q267-3, seguir com a orientação»** e **«Q267-4, seguir a orientação»**. **Decidido (D-N733): as duas recomendações estão aprovadas**, **para o próximo «consolidar»**: (Q267-3) os **cinco campos** `Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz` e `Obrigatoriedade_Pcd` **passam a opcionais**; a inclusão cria com eles vazios e **avisa o RH**, e a alteração **copia**; (Q267-4) **processos (RAT, FAP, aprendiz e PCD) e entidades educativas ficam só no arquivo, com aviso**; o RAT e o FAP diferentes do oficial entram, o processo não. **Efeito:** **5 valores de enumeração** e **5 campos opcionais** (nenhum campo novo), nenhuma entidade ou Carga (1.289 / 15.168 / 3.846). **Seguem abertas a Q267-5 e a Q267-6** (o documento próprio da alocação em obra e a filial do CNO). **Nada aplicado.***

*Versão 2 (02/12/2026): você respondeu **«Q267-1, sim»** e sobre a **Q267-2**: **CAEPF não se considera neste momento**; **o CNO sim**, porque uma obra recebe colaborador alocado temporariamente, projeto prestado e venda de produto, e por isso o CNO tem de ser **cadastro independente, usado em várias frentes**. **Decidido (D-N732): Q267-1 aprovada; na Q267-2, CAEPF fica fora e o CNO entra.** **Revi o meu desenho:** (a) eu tinha escrito que o evento de CNO «não diz a filial», **mas o `cnpjResp` do S-1.3 diz** (é o CNPJ responsável pela inscrição do CNO, obrigatório desde 04/2022): **a filial do estabelecimento por CNO é a desse CNPJ**; (b) o CNO **já é cadastro independente** (`Cad_Cno_Obra`, revisão 3) e **o S-1005 não o cria nem o altera** (a obra tem dezenas de campos que o evento não traz): a obra tem de **existir**, e o S-1005 só **liga** o estabelecimento a ela. **O que o dicionário já cobre das suas três frentes** e **o que não achei** estão na seção 3.5; disso sai a **Q267-5**. **Q267-3 e Q267-4 continuam abertas**, e há uma pergunta nova, a **Q267-6**. **Efeito se aprovado:** **5 valores de enumeração** (era 4: entra `obra_nao_cadastrada`), os mesmos 5 campos opcionais, nenhuma entidade, campo novo ou Carga (1.289 / 15.168 / 3.846). **Nada aplicado.***

*No «próximo passo» fui ao que era meu na fila, a **segunda tabela do eSocial** na ordem que você aprovou (Q265-6): o **S-1005**. **Nada foi aplicado ao dicionário** e **nada será aplicado** até você escrever «consolidar». Li o esquema XSD do evento (`evtTabEstab`, S-1.3) **nos três pacotes** (idêntico nos três), os seus dois exemplos de S-1005 e a entidade `Cad_Rh_Estabelecimento_Esocial`. **Resumo:** o S-1005 entra pelo **mesmo lote da folha externa** do S-1010 e do S-1020, com as **mesmas regras**; ele **cadastra e atualiza os dados do eSocial de uma filial que já existe** (não cria filial). **Achado que pede decisão sua:** no S-1.3 o evento **não traz mais** o regime de ponto, a obrigação de aprendiz e a de PCD, e o **RAT e o FAP só vêm quando diferem do valor oficial**; mas essas cinco informações são **obrigatórias** na entidade. **Quatro perguntas** (Q267-1 a Q267-4; na versão 2 as duas primeiras estão respondidas e entram a Q267-5 e a Q267-6).*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

1. **O S-1005 só cadastra os dados do eSocial da filial.** Ele **lê** `Cad_Filial` e **grava** `Cad_Rh_Estabelecimento_Esocial` (CNAE preponderante, RAT, FAP, processos, regime de ponto, aprendiz, PCD, obra). **Não cria filial**: o evento não traz nome nem matriz, e a filial é cadastro central da empresa. *(Correção minha: no documento 265 eu escrevi que o S-1005 «mexe em `Cad_Filial`»; ele só **lê**.)*
2. **Entra pelo lote da folha externa**, com `Formato_Arquivo` = **`xml_s1005`** (valor novo), `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado` (os dois já existem). **As regras são as do S-1010 e do S-1020** (documento 263, RS1 a RS8): inclusão cria, alteração cria nova versão (nunca sobrescreve), exclusão só avisa, tudo ou nada, evento solto, envio de lote ou pasta compactada, só o conteúdo do evento é validado, leiaute 2.x é barrado, um tipo de evento por lote.
3. **CNPJ e CNO entram; CAEPF fica fora (Q267-2, respondida).** O estabelecimento por **CNPJ** acha a filial pela inscrição. O estabelecimento por **CNO** (`tpInsc` 4) **liga** a filial (a do **`cnpjResp`**) a uma obra de **`Cad_Cno_Obra` que já existe**; o S-1005 **não cria a obra** (o CNO é cadastro independente, usado também por local de prestação, nota fiscal, vínculo e projeto; seção 3.5). **O CNO não é filial** (versão 4): o eSocial o trata como «estabelecimento», mas no ERP ele é a obra, com endereço e local próprios; **a filial é só o vínculo** (o CNPJ responsável). **CAEPF (`tpInsc` 3) é barrado** com mensagem.
4. **O S-1.3 mudou o S-1005.** Os campos `regPt` (ponto), `contApr` (aprendiz) e `contPCD` (PCD), **que a entidade usa desde a revisão 16, não existem no esquema S-1.3** (conferi nos três pacotes); `aliqRatAjust` também saiu. No lugar vêm só **exceções**: `infoApr` e `infoPCD` **somente** em caso de dispensa por **processo judicial** (ou aprendiz por **entidade educativa**). E o **RAT** (`aliqRat`) e o **FAP** (`fap`) **só são informados quando diferem do oficial** (do CNAE e da tabela do governo).
5. **Consequência:** um S-1005 típico de CNPJ **não traz RAT, FAP, regime de ponto nem obrigação de aprendiz e de PCD**, e a entidade tem esses **cinco campos obrigatórios**. **Proposta (Q267-3):** os cinco viram **opcionais**; a inclusão cria o estabelecimento com eles vazios e **avisa** o RH para completar; a alteração **copia** o que o evento não traz.
6. **Processos e entidades educativas ficam no arquivo** (Q267-4), como nos documentos 263 e 265: **aviso** e segue. O RAT e o FAP **diferentes do oficial entram** no campo; o **processo** que os justifica é que fica no arquivo.
7. **Efeito no dicionário, se aprovado:** **5 valores de enumeração** (1 em `Formato_Arquivo` e 4 em `Codigo_Ocorrencia`), **5 campos de `Cad_Rh_Estabelecimento_Esocial` passam a opcionais** (mudança de obrigatoriedade; **1 campo novo**: `Observacoes` em `Cad_Cno_Obra`, Q267-7 aprovada na versão 6), **nenhuma entidade, nenhuma Carga** (1.289 entidades, **15.169 campos**, 3.846 referências).
8. **Perguntas:** **todas respondidas** (Q267-1 e Q267-2 na versão 2; Q267-3, Q267-4 e Q267-6 nas versões 3 e 4; **Q267-5 e Q267-7 na versão 6**). **Nenhuma pergunta nova ao contador.**

## 2. O que li

- **Esquema XSD do S-1005** (`evtTabEstab`, S-1.3), **nos três pacotes** (vigências de 01/12/2026, 14/12/2026 e 18/01/2027): o arquivo é **idêntico nos três**. Estrutura: `ideEvento`, `ideEmpregador`, `infoEstab` com **uma** operação (`inclusao`, `alteracao` ou `exclusao`); `ideEstab` (`tpInsc` 1, 3 ou 4; `nrInsc`; `iniValid`; `fimValid` opcional); `dadosEstab`: `cnaePrep` (obrigatório), `cnpjResp` (opcional; só para CNO), `aliqGilrat` (opcional: `aliqRat` 1, 2 ou 3; `fap` de 0,5000 a 2,0000; `procAdmJudRat`; `procAdmJudFap`), `infoCaepf` (`tpCaepf` 1, 2 ou 3), `infoObra` (`indSubstPatrObra` 1 ou 2), `infoTrab` (`infoApr` com `nrProcJud` e até 99 `infoEntEduc`; `infoPCD` com `nrProcJud`); `novaValidade` na alteração; assinatura digital obrigatória no esquema.
- **O que o esquema diz sobre RAT e FAP:** o `aliqRat` só se informa **se for diferente da legislação para o CNAE** (e então exige o processo); o `fap` só se informa quando o estabelecimento **não está na tabela do FAP** ou o fator é **diferente do definido pelo governo** (e então exige o processo). **Sem esses grupos, vale o valor oficial.**
- **Os seus dois exemplos de S-1005** (`S1005.xml` e `S1005_EnvioLote.xml`): **leiaute 2.2.2 (2017)**, **uma inclusão** (estabelecimento CNPJ `12345678000195`, início 01/2017, CNAE `6203100`, RAT 1, FAP 1, RAT ajustado 1, ponto `0`, aprendiz `0`); o lote tem **um** evento. **O espaço de nomes é `v02_02_02`: a regra do leiaute antigo os barra** (Q263-9). Servem de amostra do **mapeamento** (eles **trazem** RAT, FAP, ponto e aprendiz, que o S-1.3 **não traz**); como arquivo de **teste da importação**, preciso de um **S-1005 do S-1.x** (seção 10).
- **O dicionário:** `Cad_Rh_Estabelecimento_Esocial` (revisão 16, com vigência; 18 campos) e `Cad_Filial` (identidade da filial, com `ID_Participante`).
- **Não li** o manual de orientação do eSocial para o S-1005: as **regras de preenchimento** (por exemplo, qual RAT é o oficial de cada CNAE, a tabela do FAP, ou a exigência de `infoPCD` só na matriz) **não são conferidas pelo ERP**.

## 3. Desenho

### 3.1 Como o S-1005 entra

Igual ao S-1010 (documento 263, seção 3.1): a tela de importação da folha externa recebe o arquivo, o ERP **lê, valida e mostra as ocorrências**; **sem ocorrência**, o usuário **confirma** e o lote vira `cadastro_aplicado`, **numa transação**. O lote guarda o arquivo, o hash, o usuário e a data e hora; `Quantidade_Registros` = eventos `evtTabEstab` lidos. O **hash já importado** continua barrando o mesmo arquivo (R20 do documento 259).

### 3.2 Mapeamento do evento para o dicionário

| **S-1005 (S-1.3)** | **Dicionário** | **Observação** |
|---|---|---|
| `ideEmpregador` (`nrInsc`, raiz do CNPJ) | empresa do ERP | A raiz tem de ser a de **uma empresa do ERP** |
| `ideEstab` (`tpInsc` 1 e `nrInsc`) | `ID_Filial` de `Cad_Rh_Estabelecimento_Esocial`, achada por `Cad_Filial.ID_Participante` (inscrição do participante) | **Filial que não existe** (ou de outra raiz) = `estabelecimento_nao_encontrado` (valor que já existe) |
| `ideEstab` (`tpInsc` 4 e `nrInsc` = número do CNO) | `ID_Cno_Obra` (achada por `Cad_Cno_Obra.Numero_Cno`) e `Tipo_Inscricao_Esocial` = `cno` | **Obra que o cadastro não tem** = `obra_nao_cadastrada` (valor novo): o RH cadastra a obra e reenvia. **`tpInsc` 3 (CAEPF)** = `inscricao_nao_suportada` (Q267-2) |
| `cnpjResp` (só CNO) | `ID_Filial`, achada pela inscrição desse CNPJ | CNPJ responsável pela inscrição do CNO. **É só o vínculo** (Q267-6): **o endereço e o local continuam os da obra** (`Cad_Cno_Obra`), **nada vem da filial**. **Sem filial com esse CNPJ** = `estabelecimento_nao_encontrado` |
| `iniValid` e `fimValid` | `Vigencia_Inicio` (1º dia do mês) e `Vigencia_Fim` (último dia do mês; ausente = 31/12/9999) | Mesma regra do S-1010 (RS3 e RS4) |
| `cnaePrep` | `ID_Cnae_Preponderante` (`Cad_CNAE`) | CNAE que o cadastro não tem = `cnae_desconhecido` |
| `aliqGilrat/aliqRat` | `Aliquota_Rat` (1, 2 ou 3) | Só quando o evento traz (diverge do oficial) |
| `aliqGilrat/fap` | `Fap` | Só quando o evento traz (faixa 0,5000 a 2,0000 já é do esquema) |
| `procAdmJudRat` e `procAdmJudFap` | `ID_Processo_Suspensao_Rat` e `ID_Processo_Suspensao_Fap` | **Não são criados**: o processo fica no arquivo; **aviso** (Q267-4) |
| `infoTrab/infoApr` (`nrProcJud`, `infoEntEduc`) | `Obrigatoriedade_Aprendiz` (`dispensado_por_decisao` exige `ID_Processo_Suspensao_Aprendiz`) | **Não lido**: o campo **não muda** e o ERP **avisa** (Q267-4) |
| `infoTrab/infoPCD` (`nrProcJud`) | `Obrigatoriedade_Pcd` (idem, com `ID_Processo_Suspensao_Pcd`) | **Não lido**: aviso (Q267-4) |
| `infoObra/indSubstPatrObra` | `Substituicao_Patronal_Obra` (1 = verdadeiro, 2 = falso) | Só existe para CNO |
| `infoCaepf/tpCaepf` | **sem campo** | Só existe para CAEPF, **barrado** (Q267-2) |
| (nada no S-1.3) | `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz`, `Obrigatoriedade_Pcd` | **Não vêm no evento**; **vazios** na inclusão e **copiados** na alteração (Q267-3) |
| (nada) | `Tipo_Inscricao_Esocial` e `ID_Cno_Obra` no estabelecimento por CNPJ | `cnpj` e vazio |

A versão criada traz `Motivo_Vigencia` = «Importação do S-1005, lote *n*, evento *Id*».

### 3.3 O que se repete dos documentos 263 e 265

Sem mudança: ordem pelo `Id` e dobra de eventos do mesmo início (RS2 d e e); inclusão cria e **igual = sem mudança**, **diferente no mesmo período = divergente** (aqui `estabelecimento_divergente`, com a diferença campo a campo); alteração cria **nova versão** e encerra a anterior no dia anterior, `versao_mesmo_inicio` (RS4); **alteração de estabelecimento que o ERP não tem** = `estabelecimento_nao_encontrado`; exclusão **só avisa** (RS5); o que o evento não traz é **copiado** da versão anterior; `tpAmb` 2 gera aviso; o lote só se cancela antes da confirmação (RS8). **Não há valores de criação fixos nem pendência de classificação**: nada aqui é do contador.

### 3.4 O problema dos cinco campos obrigatórios

A entidade foi desenhada na revisão 16 com o leiaute antigo, em que o S-1005 trazia **regime de ponto, aprendiz, PCD, RAT e FAP em todo evento**. O S-1.3 **os tirou** (ou os tornou exceção). Sem mudança, a importação só poderia criar um estabelecimento **se inventasse** esses valores (por exemplo, «aprendiz obrigado» ou «RAT 1»), e o ERP **não inventa valor** (R23 do documento 259). **Três saídas:** (a) **tornar os cinco opcionais** (`Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz`, `Obrigatoriedade_Pcd`), criar com eles vazios e **avisar o RH**; (b) a inclusão **não cria**: o RH cadastra o estabelecimento à mão e o S-1005 só **atualiza** (alteração); (c) valores fixos de criação (descartada: legal e fiscalmente não é neutro). **A proposta é a (a)** (Q267-3). **Ficam fora deste desenho:** o que a folha e a DCTFWeb fazem **quando RAT ou FAP estão vazios** (o fechamento tem de conferir isso; é desenho do fechamento, que não li aqui).

### 3.5 O CNO como cadastro independente: o que o dicionário já cobre das suas frentes

Você disse que o CNO serve a **três frentes**: o **colaborador alocado temporariamente** numa obra, o **projeto prestado** para uma obra e a **venda de produto enviada** a uma obra. **O que o dicionário já tem** (conferi no modelo da revisão 65): `Cad_Cno_Obra` é **cadastro próprio**, com versão e vigência, e **não depende de filial nem de estabelecimento**; é referenciado por **`Cad_Local_Operacao`** (`ID_Cno_Obra`, quando `Tipo_Local` = obra), e este local entra **nos itens de pedido de venda e de compra e nos itens das notas fiscais de saída e de entrada** (`ID_Local_Operacao`, obrigatório quando o local não é o do cliente) e na **NFS-e** (NFTS, REINF e DCTFWeb têm o próprio `ID_Cno_Obra`). Então a **venda enviada a uma obra** e a **nota de serviço da obra** **já estão cobertas**. Também referenciam o CNO o estabelecimento do eSocial e o processo trabalhista.

**O que eu não achei:** (a) **a alocação temporária do colaborador**: o vínculo só tem **um** local de trabalho (`Cad_Vinculo_Emprego.ID_Estabelecimento_Esocial_Trabalho`, o `localTrabGeral` do S-2200), **sem período e sem histórico de obras**; (b) **o projeto**: não há entidade de projeto operacional; o projeto de prestação só se liga à obra **pelo contrato** (`Cad_Cno_Obra.ID_Contrato`) ou por uma **dimensão contábil**. **Não propus nenhum campo para isso aqui**: é **desenho próprio** (Q267-5). O que a importação do S-1005 faz é só **manter o vínculo estabelecimento e obra**.

### 3.6 O que as páginas da Receita sobre o CNO confirmam e o que acrescentam

**Fonte:** páginas «Cadastro Nacional de Obras» e «Como cadastrar minha obra» (publicadas em 09/05/2021 e atualizadas em 30/05/2021). **A página geral é só uma apresentação** (inscrição em 30 dias do início das atividades; o CNO substitui o CEI; as ações são inscrever, alterar, paralisar, reativar e cancelar); **o conteúdo está nas abas** da segunda.

**Confirma (já está no dicionário):** (a) a obra tem **nome, início (não pode ser futuro), um ou mais CNAE, unidade de medida, medida e endereço próprios** (`Cad_Cno_Obra`); **o endereço é o da obra, não o do responsável**, e aceita **«SN»**, **código de localização** (plus code) e **CEP mais próximo** enquanto não há o definitivo; (b) o **responsável** é **proprietário, dono da obra, incorporador, construtora, consórcio, líder de consórcio ou nome coletivo**, com **corresponsáveis** (pessoa física só admite pessoa física; **a obra fica suspensa até todos confirmarem**): `Cad_Cno_Responsavel`, com o domínio `vinculo_responsavel_cno`; (c) o **contratante** só existe quando o responsável é construtora, consórcio ou líder (empreitada total), com **data de início** (pelo menos um coincide com o início da responsabilidade): `Cad_Cno_Contratante`; (d) o **número do contrato** só é pedido quando a unidade não é m² e o vínculo é construtora, consórcio ou líder: `Numero_Contrato`.

**O que isto diz do uso do CNO (leitura minha):** o responsável pela inscrição é **a construtora em empreitada total** ou **o dono da obra**. Se a **Mlegate presta serviço** em empreitada parcial, **quem inscreve é o contratante** e o CNO é **de outra pessoa**; ele entra no ERP **só como local e referência nas notas** (`Cad_Local_Operacao`), **sem estabelecimento do eSocial**. O estabelecimento por CNO (S-1005) **só existe quando a empresa é a responsável**. Isso **reforça** a sua correção: **o CNO é independente da filial** e **pode ser de terceiros**.

**O que acrescentam e o dicionário não tem:** (1) **«Observações»**: a página manda informar ali **os outros endereços de uma obra com mais de um endereço**; `Cad_Cno_Obra` **não tem campo de observação**; (2) **alvará de construção** (da prefeitura): o sistema permite **vincular** o alvará (os campos vêm preenchidos e **não se alteram**) ou **pré-preencher**; o dicionário **não guarda o alvará**; a página diz que o **«Habite-se» só aproveita os dados se o alvará estiver vinculado**. **A conferir, sem afirmar lacuna:** o **líder de consórcio** exige **informar também o CNPJ do consórcio**; o dicionário tem o vínculo `lider_consorcio` no responsável, mas **não conferi se o CNPJ do consórcio cabe numa segunda linha de `Cad_Cno_Responsavel`**. **Regra externa sem efeito no ERP:** o endereço só se altera **uma vez** pelo e-CAC; depois, só pelo atendimento da Receita (o ERP guarda a nova versão).

**O que as páginas não trazem:** o formato do número do CNO, as penalidades, as regras de paralisação e reativação (só os nomes das ações) e a relação com eSocial, DCTFWeb e Reinf. **Não li** as outras abas (Categoria, Destinação, Tipo e Metragem), que o documento 37 já usou, e **não li** o manual em PDF de novo.

## 4. Regras

- **RE1.** **O S-1005 entra pelo lote da folha externa (Q267-1).** `Formato_Arquivo` = `xml_s1005`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; `Quantidade_Registros` = eventos lidos. **Valem as regras RS1 a RS8 do documento 263**, trocando verba por estabelecimento. **Um tipo de evento por lote** (evento de outro tipo = `xml_fora_do_esquema`).
- **RE2.** **O S-1005 não cria filial (Q267-1).** A filial é achada pela inscrição (`tpInsc` 1, 14 dígitos, raiz igual à do `ideEmpregador`); **não achou = `estabelecimento_nao_encontrado`** e o lote não confirma; o RH cadastra a filial e reenvia.
- **RE3.** **CNPJ e CNO; CAEPF não (Q267-2).** `tpInsc` 1 e 4 são lidos; **`tpInsc` 3 (CAEPF) = `inscricao_nao_suportada`**, mensagem «estabelecimento por CAEPF não é importado neste momento». **CNO:** a obra é achada por `Cad_Cno_Obra.Numero_Cno` (`obra_nao_cadastrada` se não existe; **o S-1005 nunca cria nem altera `Cad_Cno_Obra`**) e a **filial** é a do **`cnpjResp`** (Q267-6, respondida): **só vínculo**, **sem copiar endereço nem local** da filial para a obra. **Aviso** (leitura minha, não bloqueia) se o CNPJ do `cnpjResp` **não é um dos responsáveis** da obra em `Cad_Cno_Responsavel`. O CNAE é conferido em `Cad_CNAE` (`cnae_desconhecido`).
- **RE4.** **Os cinco campos opcionais (Q267-3).** `Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz` e `Obrigatoriedade_Pcd` ficam opcionais; a **inclusão** cria com os que o evento não traz **vazios** e gera **aviso** («estabelecimento criado sem RAT, FAP, regime de ponto, aprendiz e PCD: complete no cadastro»); a **alteração copia**. **Nenhum valor é inventado.**
- **RE5.** **Processos e entidades educativas ficam no arquivo (Q267-4).** `procAdmJudRat`, `procAdmJudFap`, `infoApr` e `infoPCD` geram **aviso** e seguem; o RAT e o FAP **que o evento traz entram** (sem o processo, que fica no XML guardado no lote). `Obrigatoriedade_Aprendiz` e `Obrigatoriedade_Pcd` **não mudam** por causa de `infoApr` e `infoPCD`.
- **RE6.** **O estabelecimento não é contábil.** Nenhuma pendência de classificação, nenhuma pergunta ao contador; **o RH importa e confirma**.

## 5. O que fica fora

- **S-1070 e S-1000:** propostas minhas, **uma por vez, depois** (Q265-6). **O S-1070 (processo)** é o que **permitiria** criar as suspensões que hoje ficam no arquivo (S-1005, S-1020 e S-1010).
- **Estabelecimento por CAEPF** e o grupo `infoCaepf`: sem campo e **fora por ora** (Q267-2).
- **Colaborador alocado temporariamente e projeto numa obra:** **documento próprio**, depois da consolidação do S-1005 (Q267-5, aprovada na versão 6).
- **Alvará de construção em `Cad_Cno_Obra`:** fora por ora (Q267-7, versão 6).
- **O que a folha faz com RAT ou FAP vazios:** desenho do fechamento da folha (seção 3.4).
- **Eventos do trabalhador** (S-2xxx e S-3000): desenho próprio, como nos documentos 263 e 265.

## 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q267-1 | **S-1005 pelo mesmo lote da folha externa** (`xml_s1005`), com as regras do documento 263, **sem criar filial**. | **Respondida em 02/12/2026: «sim» (D-N732)** |
| Q267-2 | **CAEPF e CNO.** | **Respondida em 02/12/2026 (D-N732):** **CAEPF não se considera agora**; **CNO sim**, como **cadastro independente**, usado como local de prestação, na nota fiscal, no vínculo e no projeto |
| Q267-3 | **Os cinco campos que o S-1.3 não traz** (`Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz`, `Obrigatoriedade_Pcd`) **passam a opcionais**; a inclusão cria com eles vazios e avisa o RH; a alteração copia. | **Respondida em 02/12/2026: «seguir com a orientação» (D-N733)** |
| Q267-4 | **Processos (RAT, FAP, aprendiz e PCD) e entidades educativas só no arquivo, com aviso** (o RAT e o FAP diferentes do oficial entram; o processo, não). | **Respondida em 02/12/2026: «seguir a orientação» (D-N733)** |
| Q267-5 | **Colaborador alocado temporariamente numa obra e projeto prestado a uma obra** (seção 3.5): o dicionário só tem **um local de trabalho por vínculo, sem período**, e **não tem entidade de projeto**. Abro **um documento próprio** para desenhar essas duas frentes sobre `Cad_Cno_Obra` e `Cad_Local_Operacao`, depois da consolidação do S-1005? | **Respondida em 03/12/2026: «seguir com a recomendação» (D-N739):** documento próprio, depois da consolidação do S-1005, sem bloqueá-lo |
| Q267-6 | **Filial do estabelecimento por CNO = a filial do CNPJ do `cnpjResp`** (o CNPJ responsável pela inscrição do CNO, obrigatório no S-1.3 desde 04/2022). | **Respondida em 02/12/2026 (D-N734):** «o CNO pode ser vinculado a uma filial sem problemas», mas **é independente**: o vínculo é só ao CNPJ e **o endereço e o local são da obra** |
| Q267-7 | **Dois acréscimos pequenos em `Cad_Cno_Obra`, vindos das páginas da Receita** (seção 3.6): (a) campo **«Observações»** (texto opcional) para os outros endereços da obra; (b) **alvará de construção** (número e data, opcionais). Incluir os dois, só o primeiro ou nenhum? (as «Observações» são **1 campo novo**, 15.169; com o alvará, **3 campos novos**, 15.171) | **Respondida em 03/12/2026: «seguir com a recomendação» (D-N739):** só as «Observações» (1 campo novo, 15.169); alvará fora por ora |

## 7. O que muda para o contador

**Nenhuma pergunta nova.** A **C376** continua como está. O estabelecimento **não tem parte contábil**.

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N731 | **«Próximo passo» (02/12/2026): proposta do S-1005 (documento 267, versão 1; nada aplicado).** **Proposto:** o S-1005 pelo lote da folha externa (`xml_s1005`), com as regras do S-1010 e do S-1020; **não cria filial**; **só CNPJ** (CAEPF e CNO barrados); **cinco campos de `Cad_Rh_Estabelecimento_Esocial` passam a opcionais** (o S-1.3 não traz regime de ponto, aprendiz nem PCD e só traz RAT e FAP quando diferem do oficial); **processos e entidades educativas só no arquivo, com aviso**. **Efeito se aprovado:** **4 valores de enumeração** (1 no lote, 3 nas ocorrências), **5 campos opcionais** (sem campo novo), **nenhuma entidade ou Carga** (1.289 / 15.168 / 3.846); **4 perguntas** (Q267-1 a Q267-4); **sem pergunta nova ao contador**. **Nada aplicado** | Pedido |
| D-N732 | **Respostas de Alberto (02/12/2026): «Q267-1, sim»; CAEPF não agora; CNO sim, como cadastro independente** (local de prestação, nota fiscal, vínculo e projeto). **Decidido:** (Q267-1) o **S-1005 entra pelo lote da folha externa** (`xml_s1005`), **sem criar filial**; (Q267-2) **CAEPF fica fora por ora** e o **estabelecimento por CNO entra**: o S-1005 **liga** a filial (a do `cnpjResp`) a uma obra de `Cad_Cno_Obra` **que já existe** e **não cria nem altera a obra**. **Aprovado para o próximo «consolidar», junto com o que for respondido nas Q267-3 a Q267-6:** **5 valores de enumeração** (`xml_s1005`; `estabelecimento_divergente`, `cnae_desconhecido`, `inscricao_nao_suportada` e `obra_nao_cadastrada`). **Perguntas novas:** Q267-5 (alocação temporária de colaborador e projeto em obra: documento próprio) e Q267-6 (filial do CNO = a do `cnpjResp`). **Nada aplicado** | Resposta |
| D-N733 | **Respostas de Alberto (02/12/2026): «Q267-3, seguir com a orientação» e «Q267-4, seguir a orientação».** **Decidido:** as **duas recomendações** do documento 267: (Q267-3) os **cinco campos** de `Cad_Rh_Estabelecimento_Esocial` que o S-1.3 não traz (`Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz`, `Obrigatoriedade_Pcd`) **passam a opcionais**; a inclusão cria com eles vazios e **avisa o RH**; a alteração **copia**; (Q267-4) **processos e entidades educativas só no arquivo, com aviso** (RAT e FAP diferentes do oficial entram; o processo, não; aprendiz e PCD não mudam por `infoApr` e `infoPCD`). **Efeito:** **aprovado para o próximo «consolidar»**: **5 valores de enumeração** (`xml_s1005`; `estabelecimento_divergente`, `cnae_desconhecido`, `inscricao_nao_suportada` e `obra_nao_cadastrada`), **5 campos opcionais** e as descrições do lote, da ocorrência e de `Cad_Rh_Estabelecimento_Esocial` (RE1 a RE6); **nenhuma entidade, campo novo ou Carga** (1.289 / 15.168 / 3.846). **Abertas:** Q267-5 e Q267-6. **Nada aplicado** | Resposta |
| D-N734 | **Correção e resposta de Alberto (02/12/2026): «o CNO não é uma filial, pode ser vinculado a uma filial sem problemas; o CNO é independente, só vinculado a um CNPJ, e o endereço e o local não são necessariamente os mesmos».** **Decidido (leitura minha: responde a Q267-6):** o CNO **não é filial**: é a obra de `Cad_Cno_Obra`, com **endereço e local próprios**; o estabelecimento do eSocial por CNO **liga a filial do `cnpjResp` à obra**, e **nada se copia** de uma para a outra; aviso (não bloqueia) se o `cnpjResp` não é responsável da obra. **Efeito:** **nenhuma mudança nos números** (5 valores de enumeração e 5 campos opcionais, 1.289 / 15.168 / 3.846); **só a Q267-5 segue aberta**. **Nada aplicado** | Resposta |
| D-N735 | **Material de Alberto (02/12/2026): duas páginas da Receita sobre o CNO** (documento 267, versão 5; nada aplicado). **Li** a página geral e as abas Inscrição, Alvará, Responsáveis, Informações e Contratantes da página «Como cadastrar minha obra». **Confirmam** o dicionário: endereço e local **da obra** (não do responsável), responsável **CPF ou CNPJ com vínculo**, corresponsáveis, contratante só em empreitada total, número do contrato condicional. **Leitura minha:** quem inscreve é a construtora em empreitada total ou o dono da obra; **o CNO de obra de cliente fica só como local nas notas, sem estabelecimento do eSocial**. **Acréscimos que o dicionário não tem:** «Observações» (outros endereços) e **alvará**; **pergunta nova Q267-7**. **Nenhuma mudança no desenho do S-1005**; os números **não mudam** (5 valores de enumeração e 5 campos opcionais; 1.289 / 15.168 / 3.846; mais 1 ou 3 campos novos se a Q267-7 for aprovada). **Nada aplicado** | Material |
| D-N739 | **Respostas de Alberto (03/12/2026): «Q267-5 e Q267-7, seguir com a recomendação».** **Decidido:** (Q267-5) **documento próprio** para a alocação temporária de colaborador e o projeto prestado numa obra, depois da consolidação do S-1005, sem bloqueá-lo; (Q267-7) **só o campo «Observações»** em `Cad_Cno_Obra` (`Observacoes`, texto opcional; 1 campo novo), **alvará fora por ora**. **Efeito (aprovado para o próximo «consolidar»):** 5 valores de enumeração, 5 campos opcionais e **1 campo novo**: **1.289 / 15.169 / 3.846**; **sem pergunta aberta** no documento 267. **Nada aplicado** | Resposta |

## 9. O que foi aplicado

O dicionário **era** a revisão 65 (1.289 entidades, 15.168 campos e 3.846 referências) e passou a **revisão 66** (**15.169 campos**). **Aplicado na revisão 66 (04/12/2026, D-N740; documento 269):** entraram **5 valores de enumeração** (`Formato_Arquivo` = `xml_s1005`; `Codigo_Ocorrencia` = `estabelecimento_divergente`, `cnae_desconhecido`, `inscricao_nao_suportada` e `obra_nao_cadastrada`), a **obrigatoriedade** dos cinco campos muda para opcional e as descrições do lote, da ocorrência e de `Cad_Rh_Estabelecimento_Esocial` ganham as regras RE1 a RE6; **`Cad_Cno_Obra` ganha o campo `Observacoes`** (**15.169 campos**).

## 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes; li o `evtTabEstab` **nos três**, idêntico). **Não conferi** o manual de orientação do eSocial (S-1.3) do S-1005.
- **Os seus exemplos de S-1005** são do **leiaute 2.2.2** (2017): **não são do S-1.3** e **trazem** RAT, FAP, ponto e aprendiz. **Preciso de um S-1005 do S-1.x** (de preferência com **alteração**, com **`aliqGilrat` e processo**, ou com **`infoApr` e `infoPCD`**), **sem bloquear** a decisão.
- **A leitura de que o RAT e o FAP ausentes significam «vale o valor oficial»** vem das anotações do esquema (`aliqRat` e `fap`); **não conferi** a tabela do FAP nem o RAT por CNAE (o dicionário **não tem** essas tabelas).
- **A conclusão de que a entidade foi desenhada com o leiaute antigo** é leitura minha: a revisão 16 trouxe `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz` e `Obrigatoriedade_Pcd` como obrigatórios, e o S-1.3 **não tem** os campos de origem. O `ID_Regime_Ponto` **também** liga o estabelecimento ao `Mov_Rh_Ponto`, então **ele continua na entidade**; só deixa de ser obrigatório.
- **O desenho do CNO** (a obra tem de existir; a filial vem do `cnpjResp`, e isso você confirmou na versão 4; o aviso do responsável é **leitura minha**) segue o esquema e o dicionário; **não conferi** o manual do CNO nem como o eSocial valida o `cnpjResp` contra a obra. A seção 3.5 **só lista** o que o modelo da revisão 65 tem: **não procurei** o uso do CNO em documentos fora do dicionário.
- **As páginas do CNO** têm **cinco anos** (maio de 2021): a lista de vínculos e as regras do sistema **podem ter mudado**. A **leitura automática** das páginas (WebFetch) **só trouxe resumo**, sem as abas; as abas vieram do **navegador do app**.
- **Não testei** a importação: não há S-1005 do S-1.x para teste, e o dicionário não tem a tabela do FAP para conferir o valor.

Próximos números: D-N740, contador C377, RE7 e Q267-8 (deste documento), RL7 e Q265-7 (do documento 265), RS9 e Q263-11 (do documento 263).

# Origem: documento 268

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 03/12/2026.*

## Proposta: importar o S-1070 (tabela de processos administrativos e judiciais) para o cadastro único de processos do Jurídico — Documento 268 (versão 3)

*Revisão 72 (07/12/2026; documento 290, D-N786): a regra **RM10** do documento 270 (Q270-8) vale também para este documento: evento com `tpAmb` diferente de 1 (2, 7, 8 ou 9) é **barrado** como `xml_fora_do_esquema`. Não se importa nada da produção restrita.*

*Versão 3 (04/12/2026): você escreveu **«consolidar»** e a **revisão 66** aplicou ao dicionário o desenho da versão 2 (**D-N740**, documento 269): **6 valores de enumeração** (`xml_s1070`; `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido` e `municipio_desconhecido`; `contestacao_fap` em `Cad_Processo.Formato_Numero`), **2 valores de cadastro em domínios abertos** (`area_processo` = `fgts`; `codigo_suspensao_esocial` = `14`) e as descrições de `Cad_Processo`, `Mov_Processo_Juizo` e `Mov_Processo_Suspensao`; **nenhum campo novo** (o +1 da revisão é do documento 267). **Sem pergunta aberta.** **Não testei com arquivo real** e **o DDL e a auditoria não foram regerados** (documento 269, seção 4).*

*Versão 2 (03/12/2026): você respondeu **«Q268-1 a Q268-8, seguir com as recomendações»**. **Decidido (D-N737): as oito recomendações estão aprovadas**, **para o próximo «consolidar»**: o S-1070 pelo lote da folha externa (`xml_s1070`) criando processo e suspensões (Q268-1); processo existente só comparado, o RH importa e o Jurídico completa (Q268-2); `Formato_Numero` = `contestacao_fap` (Q268-3); área `fgts` (Q268-4); indicativo 14 no domínio e lista por tipo conferida só na importação (Q268-5); valores de criação fixos (Q268-6); `fimValid` fecha só a suspensão e a suspensão começa na data da decisão (Q268-7); a importação nunca move nem encerra (Q268-8). **Efeito:** **6 valores de enumeração** e **2 valores de domínio** (Carga) a aplicar; nenhum campo ou entidade (1.289 / 15.168 / 3.846). **Sem pergunta aberta.** **Nada aplicado** até o «consolidar».*

*Versão 1 (03/12/2026): no «próximo passo» fui ao que era meu na fila, a **terceira tabela do eSocial** na ordem que você aprovou (Q265-6): o **S-1070**. **Nada foi aplicado ao dicionário** e **nada será aplicado** até você escrever «consolidar». Li o esquema XSD do evento (`evtTabProcesso`, S-1.3) **nos três pacotes** (idêntico nos três) e, no Jurídico, as entidades `Cad_Processo`, `Mov_Processo_Juizo` e `Mov_Processo_Suspensao`. **Resumo:** o S-1070 entra pelo **mesmo lote da folha externa** do S-1010, do S-1020 e do S-1005, com as **mesmas regras**; ele **cria e atualiza o processo no cadastro único de processos** (o do Jurídico, que serve a todos os módulos) e as **suspensões de exigibilidade** dele. **Achados que pedem decisão sua:** (1) o eSocial tem um **tipo de processo que o Jurídico não tem** (o **processo FAP de exercício anterior a 2019**, `tpProc` 4) e uma **matéria que o Jurídico não tem** (só FGTS, `indMatProc` 7); (2) o **indicativo de suspensão 14** (contestação administrativa do FAP) **não está no domínio** e as **listas de valores por tipo de processo do eSocial diferem das da Reinf** que o documento 21 descreve; (3) **o fim da validade (`fimValid`) do S-1070 não é o fim do processo**; (4) o evento **não traz** vários campos que o processo exige. **Oito perguntas** (Q268-1 a Q268-8; na versão 2, todas respondidas).*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

1. **O S-1070 cadastra o processo e as suspensões dele.** Ele **cria e atualiza** `Cad_Processo` (identidade e versão), `Mov_Processo_Juizo` (a vara, na **inclusão**) e `Mov_Processo_Suspensao` (uma linha por `infoSusp`, até 99 por processo). **Diferente do S-1005, ele cria cadastro:** o processo não depende de outro cadastro central (só da **empresa** do lote). **Não cria** o depósito (`Mov_Processo_Deposito_Garantia`) nem as partes do processo.
2. **Entra pelo lote da folha externa**, com `Formato_Arquivo` = **`xml_s1070`** (valor novo), `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado`. **As regras são as do S-1010, do S-1020 e do S-1005** (documento 263, RS1 a RS8): inclusão cria, alteração cria nova versão (nunca sobrescreve), exclusão só avisa, tudo ou nada, evento solto, envio de lote ou pasta compactada, só o conteúdo do evento é validado, leiaute 2.x é barrado, um tipo de evento por lote, hash já importado é barrado.
3. **O processo pode já existir** (o Jurídico o cadastrou, e é o caso comum). A importação **só compara os campos que o evento traz**, **nunca sobrescreve** o resto (objeto, valor da causa, responsável, partes) e, havendo diferença, dá a ocorrência `processo_divergente` com a **diferença campo a campo** (como a `rubrica_divergente`). **O RH importa; o Jurídico completa** (Q268-2).
4. **O evento traz pouco, e o processo exige mais.** `Cad_Processo` tem campos obrigatórios que o S-1070 **não traz** (polo, situação, sigilo, objeto), e `Mov_Processo_Suspensao`, também (abrangência, situação da eficácia). **Proposta:** **valores de criação fixos, escritos numa regra e alteráveis pelo Jurídico** (Q268-6), no mesmo espírito da RS6 do documento 263.
5. **Dois itens do eSocial não têm lugar no dicionário** (Q268-3 e Q268-4): o **processo FAP anterior a 2019** (`tpProc` 4, número de 16 dígitos) e a **matéria só FGTS** (`indMatProc` 7). **Proposta:** `Formato_Numero` ganha **`contestacao_fap`** e o domínio de áreas ganha **`fgts`**.
6. **O indicativo de suspensão 14 não existe no domínio** (Q268-5): o domínio tem os 13 valores da Reinf (01 a 05, 08 a 13, 90 e 92) e o S-1070 usa também o **14** (contestação administrativa do FAP). **E as listas por tipo diferem:** no S-1070, o processo administrativo aceita **03, 14 e 92** (a Reinf: 03, 90 e 92, como diz o documento 21). **Proposta:** acrescentar o **14** ao domínio e **conferir a lista de cada destino só na importação**.
7. **A validade do evento não é a vida do processo** (Q268-7): `iniValid` abre a versão do processo; **`fimValid` não encerra o processo** (ele continua tramitando); só encerra a **suspensão**.
8. **O S-1070 nunca move nem encerra o que o Jurídico controla** (Q268-8): vara diferente de um processo que existe, suspensão que sumiu numa alteração e exclusão geram **aviso**, **sem** mudar o cadastro.
9. **Efeito no dicionário, se aprovado:** **6 valores de enumeração** (1 em `Formato_Arquivo`, 4 em `Codigo_Ocorrencia` e 1 em `Formato_Numero` de `Cad_Processo`) e **2 valores novos em domínios de `Cad_Classe_Sistema`** (Carga: `fgts` em `area_processo` e `14` em `codigo_suspensao_esocial`). **Nenhum campo novo, nenhuma entidade** (1.289 / 15.168 / 3.846, sem mudança de tamanho).
10. **Perguntas:** **oito** (Q268-1 a Q268-8), **todas respondidas na versão 2** (recomendações aprovadas). **Nenhuma pergunta nova ao contador** (seção 7).

## 2. O que li

- **Esquema XSD do S-1070** (`evtTabProcesso`, S-1.3), **nos três pacotes** (vigências de 01/12/2026, 14/12/2026 e 18/01/2027): o arquivo é **idêntico nos três**. Estrutura: `ideEvento`, `ideEmpregador`, `infoProcesso` com **uma** operação (`inclusao`, `alteracao` com `novaValidade` opcional, ou `exclusao`); `ideProcesso` (`tpProc` 1, 2 ou 4; `nrProc` de 16, 17, 20 ou 21 dígitos; `iniValid`; `fimValid` opcional); `dadosProc`: `indAutoria` (1 próprio contribuinte, 2 outra entidade, empresa ou empregado; obrigatório se judicial), `indMatProc` (1 tributária ou tributária e FGTS; 7 exclusivamente FGTS e Contribuição Social Rescisória da LC 110/2001), `observacao` (até 255), `dadosProcJud` (`ufVara`, `codMunic` do IBGE, `idVara` de até 4 dígitos; obrigatório se judicial **e** matéria 1) e `infoSusp` (de 0 a 99: `codSusp` numérico de até 14 dígitos, `indSusp`, `dtDecisao`, `indDeposito`; obrigatório se matéria 1); assinatura digital obrigatória no esquema.
- **O que a documentação do esquema diz e o esquema não impõe** (são «Validação» no texto, não restrição do XSD): o `nrProc` tem 17 ou 21 dígitos no administrativo (1), **20** no judicial (2) e **16** no FAP (4); o `indSusp` do tipo 1 é **03, 14 ou 92**, do tipo 2 é **01, 02, 04, 05, 08 a 13, 90 ou 92**, do tipo 4 é **só 14**; o `indDeposito` é **S** para 02 e 03 e **N** para 90. **O XSD aceita qualquer combinação**; quem confere é o ERP (RP3).
- **O tipo 4** é, no esquema, «processo FAP de exercício anterior a 2019».
- **O dicionário:** `Cad_Processo` (documento 21, com vigência; identidade = empresa, formato e número), `Mov_Processo_Juizo` (a vara e o histórico) e `Mov_Processo_Suspensao` (a suspensão e a eficácia), com os domínios `area_processo` e `codigo_suspensao_esocial` de `Cad_Classe_Sistema`.
- **Não tenho** exemplo de S-1070 seu (nenhum dos pacotes de amostra trouxe um): **o mapeamento vem do esquema**, sem teste com arquivo real (seção 10).
- **Não li** o manual de orientação do eSocial para o S-1070: as regras de preenchimento que **não estão na documentação do esquema** (por exemplo, o prazo do envio ou o que a Receita exige para cada indicativo) **não são conferidas pelo ERP**.

## 3. Desenho

### 3.1 Como o S-1070 entra

Igual ao S-1010 (documento 263, seção 3.1): a tela de importação da folha externa recebe o arquivo, o ERP **lê, valida e mostra as ocorrências**; **sem ocorrência**, o usuário **confirma** e o lote vira `cadastro_aplicado`, **numa transação**. O lote guarda o arquivo, o hash, o usuário e a data e hora; `Quantidade_Registros` = eventos `evtTabProcesso` lidos. O **hash já importado** continua barrando o mesmo arquivo (R20 do documento 259).

### 3.2 Mapeamento do evento para o dicionário

| **S-1070 (S-1.3)** | **Dicionário** | **Observação** |
|---|---|---|
| `ideEvento` (`tpAmb`, `procEmi`, `verProc`) | nada | `tpAmb` 2 (produção restrita) gera **aviso**, como nos outros eventos |
| `ideEmpregador` (`nrInsc`, raiz do CNPJ) | `ID_Empresa` de `Cad_Processo` (a empresa do lote) | A raiz tem de ser a da empresa do lote (`empresa_divergente`) |
| `tpProc` | `Tipo_Processo` e `Formato_Numero` | 1 = `administrativo`; 2 = `judicial`; **4 = `administrativo` com `Formato_Numero` = `contestacao_fap`** (Q268-3) |
| `nrProc` | `Numero_Processo` (só dígitos) e `Formato_Numero` | **Tipo 2, 20 dígitos:** `cnj`, com o **dígito verificador (módulo 97) conferido** (`numero_processo_invalido` se errado). **Tipo 1:** 17 dígitos = `nup`; 21 dígitos = `outro` (numeração antiga). **Tipo 4:** 16 dígitos = `contestacao_fap` |
| `iniValid` | `Vigencia_Inicio` da versão de `Cad_Processo` (1º dia do mês) | Regra do S-1010 (RS3 e RS4) |
| `fimValid` | **não encerra o processo**; encerra a `Mov_Processo_Suspensao` (último dia do mês) | **Q268-7**. Ausente = 31/12/9999 |
| `indAutoria` | `Autoria_Acao` (1 = `proprio_contribuinte`; 2 = `terceiro`) | Já existe no processo desde a revisão 2 (indAutoria do R-1070); **obrigatório no judicial** |
| `indMatProc` | `ID_Area_Processo` | 1 = `tributario`; **7 = `fgts`** (valor novo do domínio; Q268-4) |
| `observacao` | `Objeto` | Sem `observacao`, o `Objeto` da **criação** recebe o texto fixo da RP5 |
| `dadosProcJud` (`ufVara`, `codMunic`, `idVara`) | `Mov_Processo_Juizo`: `ID_Estado`, `ID_Municipio`, `Identificador_Vara` | **Só na inclusão** (Q268-8); `Instancia` = `primeiro_grau`, `Motivo_Movimentacao` = `distribuicao_inicial`, vigência = a da versão. Município que o cadastro não tem = `municipio_desconhecido` |
| `infoSusp/codSusp` | `Codigo_Suspensao` | É a **chave** da suspensão no processo (no esquema, a chave do grupo) |
| `infoSusp/indSusp` | `ID_Indicativo_Suspensao` | **Domínio ganha o 14** (Q268-5) |
| `infoSusp/dtDecisao` | `Data_Decisao` e `Vigencia_Inicio` da suspensão | A eficácia começa na data da decisão (Q268-7) |
| `infoSusp/indDeposito` | `Deposito_Integral` | **O depósito não é criado**: `ID_Deposito_Garantia` fica vazio e há **aviso** (RP6) |
| (nada) | `Polo_Empresa`, `Situacao`, `Sigiloso`, `Objeto` (sem `observacao`), `Abrangencia`, `Situacao_Eficacia` | **Valores de criação fixos** (RP5 e Q268-6) |
| (nada) | valor da causa, data de distribuição, responsável, processo principal, partes, tribunal, classe processual | **Ficam vazios** (já são opcionais) |

A versão criada traz `Motivo_Vigencia` = «Importação do S-1070, lote *n*, evento *Id*».

### 3.3 O que se repete dos documentos 263, 265 e 267

Sem mudança: ordem pelo `Id` e dobra de eventos do mesmo início (RS2 d e e); inclusão cria e **igual = sem mudança**; alteração cria **nova versão** e encerra a anterior no dia anterior; `versao_mesmo_inicio` (RS4); **alteração de processo que o ERP não tem** = `processo_nao_cadastrado`; `novaValidade` desloca o início; o que o evento não traz é **copiado** da versão anterior; o lote só se cancela antes da confirmação (RS8). **O que muda aqui:** (a) **a identidade do processo** é a **empresa + formato + número** (do `Cad_Processo`), e o evento muda a **chave** se mudar o `tpProc` ou o `nrProc` (no esquema a chave do grupo inclui os dois e o período): **processo com outro número é outro processo**; (b) o evento é **por processo e por período**, mas o **processo tem vida própria** (seção 3.4).

### 3.4 Processo que já existe, o fim da validade e o que o Jurídico controla

- **Processo que já existe** (cadastrado pelo Jurídico). **Inclusão:** o ERP **compara só o que o evento traz** (tipo, autoria, área, vara do juízo vigente e as suspensões por `codSusp`). **Tudo igual** = **sem mudança**; **diferença** = `processo_divergente`, com a **diferença campo a campo**, e **nada é sobrescrito**; o Jurídico corrige o cadastro (ou o remetente corrige o XML) e reenvia. **O objeto, o valor da causa, o responsável e as partes não são comparados.** **Suspensão do Jurídico sem `Codigo_Suspensao`** não casa com nenhum `codSusp`: o ERP a trata como **suspensão a mais** (aviso), não como divergência.
- **Alteração.** Nova versão de `Cad_Processo` **só se um campo do processo mudou** (autoria, área, objeto vindo de `observacao`); a anterior encerra no dia anterior. **Cada `codSusp` do evento** cria **nova versão da suspensão** se mudou (a anterior encerra no dia anterior); o que não mudou, não gera versão.
- **O fim da validade (`fimValid`).** Nas outras tabelas, o fim da validade encerra o cadastro (a verba, a lotação, o estabelecimento deixa de valer). **No processo, não:** um processo que a empresa deixou de informar ao eSocial **continua existindo e tramitando**. Por isso **`fimValid` fecha só a suspensão** (`Vigencia_Fim` da `Mov_Processo_Suspensao`) e **não** a versão de `Cad_Processo`, que continua até 31/12/9999 (Q268-7).
- **O que o S-1070 não faz.** Ele **não muda a vara** de processo que existe (o Jurídico registra a redistribuição, o declínio e o recurso); **não encerra** uma suspensão que **sumiu** de uma alteração (a cassação é decisão do Jurídico, em `Situacao_Eficacia`); **não apaga** nada na exclusão. Cada caso gera **aviso** (Q268-8).

### 3.5 As conferências do leiaute que o ERP faz

O esquema **não impõe** as regras abaixo, mas **sem elas o mapeamento gravaria dado errado**. Todas dão `xml_fora_do_esquema`, com o texto da regra (**exceto o dígito verificador do CNJ**, que dá `numero_processo_invalido`):

1. **`nrProc`** com o número de dígitos do tipo (17 ou 21 no tipo 1; 20 no tipo 2; 16 no tipo 4) e, no judicial, o **dígito verificador** (`numero_processo_invalido`).
2. **`indAutoria` obrigatório** se o tipo é 2.
3. **`dadosProcJud` obrigatório** se o tipo é 2 e a matéria é 1; **proibido** nos demais.
4. **`infoSusp` obrigatório** se a matéria é 1; **proibido** se é 7.
5. **`indSusp`** dentro da lista do tipo (03, 14, 92 no tipo 1; 01, 02, 04, 05, 08 a 13, 90, 92 no tipo 2; 14 no tipo 4).
6. **`indDeposito`**: **S** para 02 e 03; **N** para 90.
7. **`dtDecisao`** não pode ser posterior ao `fimValid` (a vigência da suspensão não pode terminar antes de começar).
8. **`codSusp` repetido** no mesmo processo.

**Não conferidos:** se o processo **existe de fato** no órgão, o dígito verificador do **NUP** e do número do **FAP** (o dicionário só valida o dígito do número do CNJ) e a **existência do empregador** no eSocial (`REGRA_EXISTE_INFO_EMPREGADOR`: o ERP **ainda não tem o S-1000**).

## 4. Regras

- **RP1.** **O S-1070 entra pelo lote da folha externa (Q268-1).** `Formato_Arquivo` = `xml_s1070`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; `Quantidade_Registros` = eventos lidos. **Valem as regras RS1 a RS8 do documento 263**, trocando verba por processo. **Um tipo de evento por lote** (evento de outro tipo = `xml_fora_do_esquema`). O lote de S-1070 **não gera título, lançamento nem retorno**.
- **RP2.** **O S-1070 cria o processo, e o processo que já existe só é comparado (Q268-2).** Identidade = **empresa do lote + formato + número**. Processo novo: cria a identidade, a primeira versão e, se o evento traz, o juízo e as suspensões. Processo existente com o **mesmo conteúdo nos campos do evento**: **sem mudança** (reenviar o mesmo pacote não duplica). **Conteúdo diferente: `processo_divergente`**, nada sobrescrito. **Os campos que o evento não traz nunca são comparados nem alterados.**
- **RP3.** **Conferências do leiaute (3.5).** As oito conferências da seção 3.5 dão `xml_fora_do_esquema` (o dígito do CNJ errado dá `numero_processo_invalido`); `municipio_desconhecido` para o `codMunic` que `Cad_Municipio` não tem.
- **RP4.** **Alteração e exclusão.** Alteração de processo que **não existe** = `processo_nao_cadastrado`; nova versão do processo **só se algo do processo mudou**; **nova versão da suspensão** por `codSusp` que mudou. **Exclusão não apaga e não encerra** (RS5): **aviso** («o processo continua no cadastro; veja o Jurídico»), com a lista das suspensões **vigentes** que ele tem.
- **RP5.** **Valores de criação, iguais para quem criar o processo (Q268-6).** **`Cad_Processo`:** `Polo_Empresa` = `ativo` (tipos 1 e 4 e judicial com `indAutoria` 1) ou `terceiro_interessado` (judicial com `indAutoria` 2); `Situacao` = `em_andamento`; `Sigiloso` = falso; `Objeto` = `observacao` do evento ou, sem ela, o texto fixo «Importado do S-1070 (sem descrição do evento); o Jurídico completa». **`Mov_Processo_Suspensao`:** `Abrangencia` = `fap` (tipo 4 ou `indSusp` 14) ou `outra` (os demais: o evento não diz qual tributo a decisão alcança); `Situacao_Eficacia` = `transitada_em_julgado` para o `indSusp` 90 (decisão definitiva) e `vigente` para os demais; `ID_Imposto` vazio. **Só a importação aplica estes valores**; quem cria o processo pelo cadastro do Jurídico continua preenchendo tudo.
- **RP6.** **Depósito não é criado.** `indDeposito` = S grava `Deposito_Integral` = verdadeiro, deixa `ID_Deposito_Garantia` vazio e gera **aviso** («a suspensão informa depósito integral; cadastre o depósito no Jurídico»). O S-1070 não traz valor, data nem banco do depósito.
- **RP7.** **A importação não move nem encerra o que o Jurídico controla (Q268-8).** Vara diferente da do juízo vigente, suspensão que sumiu da alteração e exclusão geram **aviso** e **seguem**; **nada é movido, encerrado nem apagado**.
- **RP8.** **Quem faz o quê (leitura minha).** **O RH importa e confirma** (o S-1070 é da folha e já vem do eSocial); **o Jurídico completa** o que o evento não traz. **Processo criado pela importação** mostra o texto fixo do `Objeto` (RP5) até o Jurídico ajustar; **o contador não participa** (seção 7). O processo criado **não é sigiloso**; o Jurídico o marca se for.

## 5. O que fica fora

- **S-1000 (empregador):** próxima proposta na fila (Q265-6). **O S-1070 não confere se o empregador existe no eSocial** (seção 3.5).
- **As ligações dos processos com o S-1005, o S-1010 e o S-1020.** Hoje o RAT, o FAP, o aprendiz, o PCD e as rubricas e lotações com suspensão **deixam o processo no arquivo, com aviso** (RE5, RS7 e RL). Com o S-1070 importado, **essas ligações poderiam ser feitas** (`ID_Processo_Suspensao_Rat` e as outras). **Não proponho agora**: é um **acréscimo depois da consolidação**, **só se você pedir**.
- **Depósito e partes do processo:** continuam do Jurídico (RP6).
- **O Reinf (R-1070):** o mesmo `Cad_Processo` o alimenta, mas **a importação do R-1070 não é desta proposta**. As **listas de valores diferem** entre os dois eventos (Q268-5).
- **Eventos do trabalhador** (S-2xxx e S-3000): desenho próprio.

## 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q268-1 | **S-1070 pelo mesmo lote da folha externa** (`xml_s1070`), com as regras RS1 a RS8 do documento 263, e **criando** o processo e as suspensões? | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-2 | **Processo que o Jurídico já cadastrou:** a importação **compara só os campos que o evento traz** (tipo, autoria, área, vara, suspensões por `codSusp`), **nunca sobrescreve** o resto e, com diferença, dá `processo_divergente` com a diferença campo a campo. **O RH importa e confirma; o Jurídico completa** o processo criado. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-3 | **Processo FAP de exercício anterior a 2019** (`tpProc` 4, 16 dígitos): é um processo **administrativo** do Jurídico com **`Formato_Numero` = `contestacao_fap`** (valor novo), para o ERP **saber devolver o tipo 4** (e não o 1) ao gerar o evento. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-4 | **Matéria só FGTS e Contribuição Social Rescisória** (`indMatProc` 7): **`ID_Area_Processo` ganha o valor `fgts`** (a matéria 1, tributária ou tributária e FGTS, vira `tributario`). | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-5 | **Indicativo de suspensão 14** (contestação administrativa do FAP): **entra no domínio `codigo_suspensao_esocial`**, e a **lista de valores por tipo de processo é conferida só na importação** (S-1070: tipo 1 = 03, 14, 92; tipo 2 = 01, 02, 04, 05, 08 a 13, 90, 92; tipo 4 = 14), **sem mudar** a regra do documento 21 (administrativo = 03, 90, 92), que é a da Reinf. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-6 | **Valores de criação fixos** (RP5): polo `ativo` (ou `terceiro_interessado` se a autoria é de terceiro), situação `em_andamento`, sem sigilo, objeto = `observacao` ou o texto fixo; suspensão com abrangência `fap` (FAP) ou `outra`, eficácia `vigente` (ou `transitada_em_julgado` no 90). **O Jurídico pode mudar** pelo cadastro, com nova versão. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-7 | **Vigência.** `iniValid` abre a versão do processo (1º dia do mês); **`fimValid` não encerra o processo** (continua até 31/12/9999) e **fecha só a suspensão**; a suspensão **começa na data da decisão** (`dtDecisao`). | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-8 | **A importação nunca move nem encerra o que o Jurídico controla:** vara diferente do juízo vigente, suspensão que sumiu numa alteração e exclusão geram **aviso**, sem mudar o cadastro (RP7). | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |

## 7. O que muda para o contador

**Nenhuma pergunta nova** (a **C377** continua reservada). Dois pontos que **o contador pode querer saber**, sem decisão agora: (a) a suspensão importada tem **`Abrangencia` = `outra`** (o evento não diz o tributo); quem a usar na **apuração** (por exemplo, no `Mov_Apuracao_Decisao_Risco`) tem de **completar** a abrangência e o imposto no Jurídico; (b) o **depósito integral** vem **sem valor** (RP6).

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N736 | **«Próximo passo» (03/12/2026): proposta do S-1070 (documento 268, versão 1; nada aplicado).** **Proposto:** o S-1070 pelo lote da folha externa (`xml_s1070`), com as regras do S-1010, do S-1020 e do S-1005; **cria o processo, o juízo (só na inclusão) e as suspensões** de `Cad_Processo`, `Mov_Processo_Juizo` e `Mov_Processo_Suspensao`; **processo existente só é comparado** (campos do evento; `processo_divergente`); **valores de criação fixos** (polo, situação, sigilo, objeto, abrangência, eficácia); **`Formato_Numero` = `contestacao_fap`** para o processo FAP anterior a 2019 e **área `fgts`** para a matéria só FGTS; **indicativo de suspensão 14 entra no domínio** e a lista por tipo é conferida só na importação; **`fimValid` não encerra o processo**, só a suspensão; **a importação nunca move nem encerra** vara, suspensão ou processo (aviso). **Efeito se aprovado:** **6 valores de enumeração** (1 no lote, 4 nas ocorrências, 1 em `Formato_Numero`) e **2 valores de domínio** em `Cad_Classe_Sistema` (Carga); nenhum campo ou entidade (1.289 / 15.168 / 3.846); **8 perguntas** (Q268-1 a Q268-8); **sem pergunta nova ao contador**. **Nada aplicado** | Pedido |
| D-N737 | **Respostas de Alberto (03/12/2026): «Q268-1 a Q268-8, seguir com as recomendações».** **Decidido:** as **oito recomendações** do documento 268 (versão 2), **aprovadas para o próximo «consolidar»**: S-1070 pelo lote da folha externa (`xml_s1070`), criando processo e suspensões; processo existente só comparado (`processo_divergente`), RH importa e Jurídico completa; `Formato_Numero` = `contestacao_fap`; área `fgts`; indicativo 14 no domínio com a lista por tipo conferida só na importação; valores de criação fixos (RP5); `fimValid` fecha só a suspensão, que começa na data da decisão; a importação nunca move nem encerra. **Efeito:** **6 valores de enumeração** (`xml_s1070`; `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido`, `municipio_desconhecido`; `contestacao_fap`) e **2 valores de domínio** (`area_processo` = `fgts`; `codigo_suspensao_esocial` = `14`); nenhum campo ou entidade (1.289 / 15.168 / 3.846); **sem pergunta aberta**. **Nada aplicado** | Resposta |

## 9. O que foi aplicado

O dicionário **era** a revisão 65 (1.289 entidades, 15.168 campos e 3.846 referências) e passou a **revisão 66** (**15.169 campos**). **Aplicado na revisão 66 (04/12/2026, D-N740; documento 269):** entraram **6 valores de enumeração** (`Formato_Arquivo` = `xml_s1070`; `Codigo_Ocorrencia` = `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido` e `municipio_desconhecido`; `Cad_Processo.Formato_Numero` = `contestacao_fap`), **2 valores de domínio** (`area_processo` = `fgts`; `codigo_suspensao_esocial` = `14`) e as descrições do lote, da ocorrência, de `Cad_Processo`, de `Mov_Processo_Juizo` e de `Mov_Processo_Suspensao` ganham as regras RP1 a RP8 (a de `Mov_Processo_Suspensao` ganha também a nota sobre a lista de valores do eSocial).

## 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes; li o `evtTabProcesso` **nos três**, idêntico, e os tipos simples `TS_codSusp`, `TS_nrProc_16_17_20_21`, `TS_codMunic` e `TS_tpProc_1_2_4` do `tipos.xsd`). **Não conferi** o manual de orientação do eSocial (S-1.3) do S-1070.
- **Não tenho S-1070 de exemplo** (nem do leiaute 2.x nem do S-1.x): o mapeamento vem **só do esquema**, **sem teste com arquivo real**. **Preciso de um S-1070 do S-1.x** (de preferência de **processo judicial com matéria 1, `dadosProcJud` e duas suspensões**, e um de **alteração**), **sem bloquear** a decisão.
- **As listas de `indSusp` por tipo, o `indDeposito` e as exigências de `indAutoria`, `dadosProcJud` e `infoSusp`** vêm da **documentação dentro do esquema** (e **não** de restrição do XSD): são **leitura do texto do esquema**, e o ERP as impõe (seção 3.5). **A diferença com as listas da Reinf** (documento 21, conferido no leiaute 2.1.2b) é **fato dos dois textos**; **não conferi** se a Reinf mudou no S-1.x.
- **A leitura de que o `fimValid` não deve encerrar o processo** é **minha** (o processo tem vida própria no Jurídico); o esquema só diz que é o fim da validade da informação.
- **Os valores de criação** (polo, abrangência, eficácia) são **leitura minha**, para o contador e o Jurídico confirmarem; **nenhum vem do evento**.
- **Não testei** a importação, e o **dígito verificador do CNJ** (módulo 97) é **o que o dicionário já diz**, não conferi o algoritmo de novo.

Próximos números: D-N738, contador C377, RP9 e Q268-9 (deste documento; sem pergunta aberta), RE7 e Q267-8 (do documento 267), RL7 e Q265-7 (do documento 265), RS9 e Q263-11 (do documento 263).

# Origem: documento 270

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026.*

## Proposta: importar o S-1000 (informações do empregador) para cadastrar os dados do empregador no eSocial — Documento 270 (versão 6)

*Versão 7 (07/12/2026): você escreveu **«consolidar»** e a **revisão 72** aplicou a **Q270-8** (RM10: barrar `tpAmb` diferente de 1, nas cinco tabelas), a **Q270-9** (RM3: alteração sem versão no ERP vira primeira versão, com aviso) e a **Q270-10** (RM11: conferências do Anexo II). **O dicionário não mudou por elas.** O documento 274 (Q274-1) trouxe as duas entidades das Tabelas 12 e 22 (documento 290).*

*Versão 6 (04/12/2026): você mandou o **MOS S-1.3 (até a NO 13/2026), os Leiautes da NT 07 e NT 08, o Anexo II (regras) e as Tabelas**. **Li os itens do S-1000** (documento 274, seção 3): o manual **confirma** o desenho (RM1 a RM9) e traz **conferências novas** do Anexo II (13 naturezas que não podem ser empregador, classificação 70 e 85, administração pública só 80, 85 e 99, validade futura): **RM11 e Q270-10**. **A Q270-8 foi ampliada:** o `tpAmb` tem **cinco valores** (1, 2, 7, 8 e 9) e a recomendação é barrar **todos menos o 1**. **Pergunta nova Q270-9:** alteração de S-1000 sem versão no ERP (Justiça do Trabalho, MOS 14.1; empresa que migra para o ERP). **Nada foi aplicado** (revisão 67).*

*Versão 5 (04/12/2026): você colou **quatro S-1000 do leiaute 2.2.2** (`S1000.xml`, `S1000_EnvioLote.xml`, `S1000_RemoverEmpregador.xml` e `S1000_RemoverEmpregador_EnvioLote.xml`), sem texto. **Li e validei contra os três pacotes S-1.3 (seção 3.9):** o namespace antigo e **8 grupos ou campos que o S-1.3 não tem** (`nmRazao`, `natJurid`, `multTabRubricas`, `indEntEd`, `indEtt`, `contato`, `softwareHouse`, `infoComplementares`) fazem o esquema recusar; **o resto do conteúdo valida**. **Achado novo: os quatro são `tpAmb` 2 (produção restrita, ambiente de teste)**, e nenhum documento trata o ambiente do evento: **pergunta nova Q270-8** (recomendação: barrar). **Nenhuma mudança no dicionário** (continua a revisão 67: 1.289 / 15.169 / 3.846); o resto do texto é o da versão 4.*

*Versão 4 (04/12/2026): você escreveu **«consolidar»**: **aplicado na revisão 67 do dicionário** (documento 272; D-N746): 6 valores de enumeração e as descrições, **1.289 / 15.169 / 3.846**. **Sem pergunta aberta.** O texto abaixo é o da versão 3.*

*Versão 3 (04/12/2026): você respondeu **«Q270-1 a 7 seguir com as recomendações»**. **Decidido (D-N745): as sete recomendações estão aprovadas**, **para o próximo «consolidar»**: (Q270-1) o S-1000 entra pelo **lote da folha externa** (`xml_s1000`), **sem criar empresa**; (Q270-2) **declarante pessoa física barrado** (`inscricao_nao_suportada`); (Q270-3) a **alteração substitui o período** (só `Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico` são copiados); (Q270-4) **natureza jurídica não cadastrada**: avisar e seguir; (Q270-5) o **S-1000 transmitido é guardado**: cada evento lido vira `Mov_Esocial_Evento` aceito e importado, **com o XML**; (Q270-6) a **isenção tem a janela da versão do empregador**; (Q270-7) **coerência com o participante da matriz**: natureza do participante (ou de `Cad_Empresa`), `cnpjEFR` diferente do ente do participante = `participante_divergente` (barra o lote). **Efeito (aprovado para o próximo «consolidar»):** **6 valores de enumeração** (`xml_s1000`; `empregador_divergente`, `empregador_nao_cadastrado`, `classificacao_desconhecida`, `ente_desconhecido`, `participante_divergente`) e as descrições das regras RM1 a RM9; **nenhum campo, entidade ou Carga**: **1.289 / 15.169 / 3.846**. **Sem pergunta aberta neste documento.** **Nada aplicado.***

*Versão 2 (04/12/2026): você perguntou se **o S-1000 é o cadastro do empregador** e disse que **os dados para gerar o bloco têm de vir do cadastro de participante**, que **na importação o ERP tem de conferir se os dados estão coerentes com o participante** e que **na alteração se cria uma nova vigência**. **Sim, o S-1000 é o cadastro do empregador.** **Decidido (D-N742), leitura minha da frase** (entendi «onde os empregados estejam associados» como **o participante da matriz da empresa empregadora**): (a) a **identificação** (CNPJ), a **natureza jurídica** e o **ente federativo responsável** do S-1000 **vêm do participante da matriz**; (b) a **importação confere** o evento com esse participante e **barra** o que não bate; (c) a **alteração cria nova vigência** (**já era assim**, RM3). **O que conferi no dicionário:** o participante **já tem** a natureza jurídica (`Cad_Participante.ID_Natureza_Juridica`, revisão 25) e o ente federativo responsável (`ID_Ente_Federativo`); **eu tinha lido a natureza só em `Cad_Empresa`**, que é a **segunda fonte**. **O que muda:** nova **seção 3.8**; a natureza passa a ser **lida do participante da matriz** (versão vigente no `iniValid`), com `Cad_Empresa` como segunda fonte; **o `cnpjEFR` do evento é conferido com o do participante** (**valor novo `participante_divergente`**); **nova Q270-7**; **Q270-4 ajustada**; **6 valores de enumeração** (era 5); **nenhum campo, entidade ou Carga** (1.289 / 15.169 / 3.846). **Em seguida você disse que «guardar o S-1000 transmitido é coerente: tem de ser guardada a última versão enviada, para manter os históricos» (D-N743):** cada evento S-1000 do arquivo **vira um `Mov_Esocial_Evento` aceito e importado, com o XML guardado** (a versão 1 dizia «sem XML»), **Q270-5 e RM7 revistas**. **Nada aplicado.***

*Versão 1 (04/12/2026): no «próximo passo» fui ao que era meu na fila, a **quarta e última tabela do eSocial** na ordem que você aprovou (Q265-6): o **S-1000**. **Nada foi aplicado ao dicionário** e **nada será aplicado** até você escrever «consolidar». Li o esquema XSD do evento (`evtInfoEmpregador`, S-1.3) **nos três pacotes** (**diferem em um campo: o `indSiafi` só existe nos pacotes de 14/12/2026 e 18/01/2027**), as duas entidades do dicionário (`Cad_Rh_Empregador_Esocial` e `Cad_Rh_Empregador_Esocial_Isencao`) e as entidades que o evento toca (`Cad_Empresa`, `Cad_Natureza_Juridica`, `Cad_Ente_Federativo_Responsavel`, `Mov_Esocial_Evento`). **Resumo:** o S-1000 entra pelo **mesmo lote da folha externa** do S-1010, S-1020, S-1005 e S-1070, com as **mesmas regras**; ele **cadastra e atualiza os dados do empregador no eSocial de uma empresa que já existe** (não cria empresa). **Achado que muda o desenho em relação ao S-1005:** a **alteração do S-1000 substitui o período inteiro** (o que o evento não traz significa «não», e não «copie a versão anterior»). **Sete perguntas** (Q270-1 a Q270-7), todas com recomendação (a Q270-7 entrou na versão 2). **Numeração:** este documento é o **270**; **o documento próprio da alocação temporária em obra (Q267-5) passa a ser o 271**.*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

1. **O S-1000 só cadastra os dados do empregador.** Ele **lê** `Cad_Empresa` (a empresa do lote, pela raiz do CNPJ do participante da matriz) e **grava** `Cad_Rh_Empregador_Esocial` (classificação tributária, cooperativa, construtora, desoneração, opção do produtor rural, porte, EFR, PIS/PASEP, IRRF, Siafi, organismo internacional) e, quando há, `Cad_Rh_Empregador_Esocial_Isencao` (certificado de entidade beneficente). **Não cria nem altera `Cad_Empresa`**: o evento não traz nome, natureza jurídica nem matriz.
2. **Entra pelo lote da folha externa**, com `Formato_Arquivo` = **`xml_s1000`** (valor novo), `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado`. **As regras são as do S-1010, S-1020, S-1005 e S-1070** (documento 263, RS1 a RS8): inclusão cria, alteração cria nova versão (nunca sobrescreve), exclusão só avisa, tudo ou nada, evento solto, envio de lote ou pasta compactada, só o conteúdo do evento é validado, leiaute 2.x é barrado, um tipo de evento por lote.
3. **Só pessoa jurídica (Q270-2).** `tpInsc` 1 (CNPJ) entra; **`tpInsc` 2 (CPF) e as classificações 21 e 22 são barrados** com `inscricao_nao_suportada`, como o CAEPF no S-1005. **Há uma incoerência de texto no dicionário que eu registro** (seção 3.6): `Cad_Empresa` **aceita pessoa física** (revisão 3, usada pelo LCDPR), mas as entidades do S-1000 e do R-1000 **foram desenhadas só para pessoa jurídica** (e o texto que explica o motivo está desatualizado).
4. **A alteração do S-1000 substitui o período (Q270-3).** O evento traz **todas** as informações do período. No S-1005 eu escrevi «o que o evento não traz é copiado da versão anterior»; **aqui isso estaria errado**: se uma alteração deixa de trazer `indPorte` ou `dtTrans11096`, o empregador **deixou de ter** aquela condição. **Só dois campos** que o evento **nunca** traz (`Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico`) são **copiados** na alteração e **ficam vazios** na inclusão, com aviso.
5. **A natureza jurídica decide quase todas as conferências** (seção 3.5) e **o evento não a traz**: ela é **lida do participante da matriz** (`Cad_Participante.ID_Natureza_Juridica`, versão vigente no `iniValid`) e, se ali estiver vazia, de `Cad_Empresa.ID_Natureza_Juridica` (**os dois são opcionais**). **Sem natureza nos dois**, as conferências que dependem dela **não rodam** e o lote **avisa** (Q270-4). **O S-1000 deriva do participante da matriz** (CNPJ, natureza e ente federativo) e **a importação confere o evento com ele** (seção 3.8, Q270-7).
6. **A versão importada nasce como evento já aceito (Q270-5).** O S-1000 é o único evento de tabela com `Origem_Tipo` próprio em `Mov_Esocial_Evento` (`cad_rh_empregador_esocial`); **sem registro de que a versão veio do eSocial**, o ERP poderia gerar e reenviar o mesmo S-1000. **Proposta (revista na versão 2, D-N743):** cada **evento S-1000 lido** cria **um `Mov_Esocial_Evento` com `Evento_Importado` verdadeiro e `Status` aceito, com o XML guardado** (`Xml_Evento`) e sem recibo: **o ERP guarda o que foi transmitido, e a última versão enviada fica identificada** (histórico).
7. **Efeito no dicionário, se aprovado:** **6 valores de enumeração** (1 em `Formato_Arquivo` e 5 em `Codigo_Ocorrencia`: `empregador_divergente`, `empregador_nao_cadastrado`, `classificacao_desconhecida`, `ente_desconhecido` e `participante_divergente`), **nenhum campo novo**, **nenhuma entidade, nenhuma Carga** (1.289 entidades, **15.169 campos**, 3.846 referências). **As entidades já tinham tudo** o que o evento traz.
8. **Perguntas:** **Q270-1 a Q270-7 respondidas** (versão 3, D-N745). **Q270-8** (`tpAmb` diferente de 1), **Q270-9** (alteração sem versão no ERP) e **Q270-10** (conferências do Anexo II) **aprovadas em 07/12/2026 (D-N777) e aplicadas na revisão 72** (RM10, RM3 alterada e RM11). **Nenhuma mudou o dicionário.** O MOS e o Anexo II (versão 6) **confirmam** as conferências da seção 3.5; as novas estão no documento 274, seção 3.

## 2. O que li

- **Esquema XSD do S-1000** (`evtInfoEmpregador`, S-1.3), **nos três pacotes** (vigências de 01/12/2026, 14/12/2026 e 18/01/2027). **Os pacotes de 14/12/2026 e 18/01/2027 são idênticos entre si; o de 01/12/2026 só difere pelo `indSiafi`** (que **não existe** nele) e por um texto de anotação. Estrutura: `ideEvento` (`tpAmb`, `procEmi`, `verProc`), `ideEmpregador` (`tpInsc` 1 ou 2 e `nrInsc`), `infoEmpregador` com **uma** operação (`inclusao`, `alteracao` ou `exclusao`), todas com `idePeriodo` (`iniValid` e `fimValid` opcional, formato AAAA-MM); **`infoCadastro`** (opcional no esquema) em inclusão e alteração: `classTrib`, `indCoop`, `indConstr`, `indDesFolha`, `indOpcCP`, `indPorte`, `indOptRegEletron`, `cnpjEFR`, `dtTrans11096`, `indTribFolhaPisPasep`, `indPertIRRF`, `indSiafi` (só a partir do pacote de 14/12/2026), `dadosIsencao` (`ideMinLei`, `nrCertif`, `dtEmisCertif`, `dtVencCertif`, `nrProtRenov`, `dtProtRenov`, `dtDou`, `pagDou`) e `infoOrgInternacional` (`indAcordoIsenMulta`); `novaValidade` na alteração; assinatura digital obrigatória no esquema.
- **O que o esquema diz do `infoCadastro`:** o grupo é **obrigatório** (condição «O») **exceto** quando o `procEmi` é 8 (**Judiciário**) (condição «N»). Para o ERP, **sem `infoCadastro` não há de onde tirar a classificação tributária** (seção 3.5, item 1).
- **O que o esquema diz das regras de negócio:** as anotações trazem a **condição de cada campo** (natureza jurídica, classificação) e **sete nomes de regra**: `REGRA_VALIDA_EMPREGADOR`, `REGRA_INFO_EMP_VALIDA_CLASSTRIB_NATJURID`, `REGRA_INFO_EMP_PERIODO_CONFLITANTE`, `REGRA_INFO_EMP_VALIDA_DTINICIAL`, `REGRA_VALIDA_DT_FUTURA`, `REGRA_ENVIO_PROC_FECHAMENTO` e `REGRA_TAB_PERMITE_EXCLUSAO`. **O texto das regras não está no esquema** (seção 10).
- **O dicionário:** `Cad_Rh_Empregador_Esocial` (revisão 17, com vigência; 20 campos) e `Cad_Rh_Empregador_Esocial_Isencao` (revisão 17, com vigência; 13 campos); `Cad_Participante` (a matriz: `ID_Natureza_Juridica` e `ID_Ente_Federativo`, **ambos opcionais**, com vigência; `Regime_Tributario`; `Data_Inscricao_Cnpj`); `Cad_Empresa` (`ID_Natureza_Juridica` **opcional**, `Tipo_Pessoa`); `Cad_Natureza_Juridica` (`Codigo` sem hífen e `Grupo` em texto); `Cad_Ente_Federativo_Responsavel` (`Cnpj_Ente`, carregada da tabela oficial); `Cad_Contribuinte_Reinf` (o R-1000, para o aviso da seção 3.7); `Mov_Esocial_Evento` (`Origem_Tipo`, `Evento_Importado`, `Status`).
- **Amostras de S-1000:** **quatro S-1000 do leiaute 2.2.2** (2017), colados em 04/12/2026 (os 24 XML de 01/12/2026, entre eles o S-1000, tinham se perdido na troca de ambiente); **li e validei contra os três pacotes S-1.3 na seção 3.9**. Os seus exemplos de S-1005 e S-1010 (reenviados em 04/12/2026) **conferem com o que o documento 267 e o 263 descrevem**. **O leiaute 2.2.2 é barrado** (Q263-9), então as amostras **não servem de teste** da importação (seção 10).

## 3. Desenho

### 3.1 Como o S-1000 entra

Igual ao S-1010 (documento 263, seção 3.1): a tela de importação da folha externa recebe o arquivo, o ERP **lê, valida e mostra as ocorrências**; **sem ocorrência**, o usuário **confirma** e o lote vira `cadastro_aplicado`, **numa transação**. O lote guarda o arquivo, o hash, o usuário e a data e hora; `Quantidade_Registros` = eventos `evtInfoEmpregador` lidos. O **hash já importado** continua barrando o mesmo arquivo (R20 do documento 259). **Um S-1000 por vez é o normal** (um empregador por empresa), mas o pacote pode trazer **vários eventos do mesmo empregador** (inclusão e alterações em sequência), e o ERP os ordena e dobra como nas outras tabelas (RS2 d e e).

### 3.2 Mapeamento do evento para o dicionário

| **S-1000 (S-1.3)** | **Dicionário** (`Cad_Rh_Empregador_Esocial`, salvo indicação) | **Observação** |
|---|---|---|
| `ideEmpregador` (`tpInsc` 1 e `nrInsc`) | `ID_Empresa`, achada pela **raiz do CNPJ** do **participante da matriz** (seção 3.8) | **Raiz diferente da empresa do lote** = `empresa_divergente` (valor que já existe). **14 posições** só para as naturezas 101-5, 104-0, 107-4, 116-3 e 134-1 (CNPJ completo). **`tpInsc` 2 (CPF)** = `inscricao_nao_suportada` (Q270-2) |
| `idePeriodo` (`iniValid` e `fimValid`) | `Vigencia_Inicio` (1º dia do mês) e `Vigencia_Fim` (último dia do mês; ausente = 31/12/9999) | Mesma regra do S-1010 (RS3 e RS4); `novaValidade` desloca o início |
| `classTrib` | `ID_Classificacao_Tributaria` (`Cad_Classe_Sistema`, domínio `classificacao_tributaria_contribuinte`) | Código fora do domínio = `classificacao_desconhecida` (valor novo). **21 e 22** = `inscricao_nao_suportada` (Q270-2) |
| `indCoop` (0 a 3) | `Indicador_Cooperativa` {`nao_e`, `de_trabalho`, `de_producao`, `outras`} | Obrigatório para pessoa jurídica (seção 3.5) |
| `indConstr` (0 ou 1) | `Indicador_Construtora` | Obrigatório para pessoa jurídica |
| `indDesFolha` (0 a 2) | `Indicador_Desoneracao_Folha` {`nao_aplicavel`, `empresa_enquadrada`, `municipio_enquadrado`} | Obrigatório no esquema |
| `indOpcCP` (1 ou 2) | `Opcao_Contribuicao_Produtor_Rural` {`comercializacao`, `folha`} | **Ausente = vazio** (o leiaute diz que vale a comercialização) |
| `indPorte` (S) | `Micro_Pequena_Empresa` | Ausente = falso |
| `indOptRegEletron` (0 ou 1) | `Opcao_Registro_Eletronico` | **Só entra** se `iniValid` for **anterior a 02/2026** (a partir daí o esquema proíbe); ausente = vazio |
| `cnpjEFR` | `ID_Ente_Federativo_Responsavel` (achado por `Cnpj_Ente`) | **Ente que a tabela oficial não tem** = `ente_desconhecido` (valor novo). **Diferente do ente do participante da matriz** = `participante_divergente` (valor novo; seção 3.8) |
| `dtTrans11096` | `Data_Transformacao_Lei_11096` | |
| `indTribFolhaPisPasep` (S) | `Tributa_Folha_Pis_Pasep` | Ausente = falso |
| `indPertIRRF` (S) | `Pertence_Irrf` | Ausente = vazio |
| `indSiafi` (S) | `Usa_Siafi` | **Só existe no esquema a partir de 14/12/2026**; ausente = vazio (seção 3.5, item 12) |
| `infoOrgInternacional/indAcordoIsenMulta` (0 ou 1) | `Acordo_Isencao_Multa` | Só para naturezas do grupo 5; ausente = vazio |
| `dadosIsencao` | `Cad_Rh_Empregador_Esocial_Isencao` (uma linha) | Seção 3.4 |
| (o evento **não traz**) | `Data_Inicio_Eventos_Nao_Periodicos` | Vazio na inclusão; **copiado** na alteração (Q270-3) |
| (o evento **não traz**) | `Forma_Envio_Orgao_Publico` | Idem (nem existe no esquema: vem do MOS, item 7.3) |

A versão criada traz `Motivo_Vigencia` = «Importação do S-1000, lote *n*, evento *Id*».

### 3.3 Inclusão, alteração e exclusão

- **Inclusão.** Cria a primeira versão (e a isenção, se vier). **Igual ao que o ERP já tem no mesmo período = sem mudança** (reenviar o pacote não duplica). **Diferente = `empregador_divergente`**, com a **diferença campo a campo** (inclusive a da isenção), e **nada é sobrescrito**: o RH corrige o cadastro (ou o remetente corrige o XML) e reenvia. **Período que se sobrepõe a versão existente de outro início** também é divergência (**leitura minha**, pelo nome da regra `REGRA_INFO_EMP_PERIODO_CONFLITANTE`, cujo texto não li): o ERP não grava versões sobrepostas.
- **Alteração.** `empregador_nao_cadastrado` se o ERP **não tem nenhuma versão** do empregador; senão, **nova versão** a partir do `iniValid` (ou `novaValidade`), com **todos** os campos do evento (Q270-3); a anterior **encerra no dia anterior**. **Início igual ao de uma versão existente** = `versao_mesmo_inicio` (valor que já existe; RS4).
- **O fim da validade (`fimValid`).** **Encerra a versão** (`Vigencia_Fim` = último dia do mês), como no S-1005. **Diferente do processo do S-1070**, o empregador **não tem vida própria** fora do que o eSocial recebe.
- **Exclusão.** **Não apaga e não encerra** (RS5): **aviso** («o empregador continua no cadastro; só o RH, por nova versão, o encerra»). O esquema cita a regra `REGRA_TAB_PERMITE_EXCLUSAO` (o texto não está nele), e o ERP **não a confere**.

### 3.4 O certificado de isenção (`dadosIsencao`)

- **Quando existe:** o esquema **exige** o grupo para a classificação **80** (entidade isenta) e **proíbe** para as demais.
- **Mapeamento:** `ideMinLei` → `Ministerio_Ou_Lei`; `nrCertif` → `Numero_Certificado`; `dtEmisCertif` → `Data_Emissao_Certificado`; `dtVencCertif` → `Data_Vencimento_Certificado`; `nrProtRenov` → `Numero_Protocolo_Renovacao`; `dtProtRenov` → `Data_Protocolo_Renovacao`; `dtDou` → `Data_Dou`; `pagDou` → `Pagina_Dou` (1 a 5 dígitos).
- **A janela da isenção é a da versão do empregador (Q270-6).** O esquema **não dá período próprio** ao `dadosIsencao`, e o dicionário diz que a vigência dele **«precisa estar contida na do S-1000»**. **Proposta:** cada versão do empregador que traz o grupo cria **uma linha de isenção com a mesma `Vigencia_Inicio` e a mesma `Vigencia_Fim`**; a alteração do empregador cria a nova linha junto com a nova versão. **O vencimento do certificado** continua gerando o alerta do mecanismo de notificações (já está na entidade).
- **Conferência:** `dtVencCertif` não pode ser anterior a `dtEmisCertif`.

### 3.5 As conferências do leiaute que o ERP faz

O esquema XSD **não impõe** as condições abaixo (estão só nas anotações), mas **sem elas o mapeamento gravaria dado incoerente**. A **natureza jurídica** é a do **participante da matriz** (`Cad_Participante.ID_Natureza_Juridica`, versão vigente no `iniValid`) ou, se ali estiver vazia, a de `Cad_Empresa.ID_Natureza_Juridica` (`Codigo` e `Grupo` de `Cad_Natureza_Juridica`; seção 3.8). **Todas** dão `xml_fora_do_esquema`, com o texto da regra, **exceto** os códigos desconhecidos (`classificacao_desconhecida` e `ente_desconhecido`):

1. **`infoCadastro`** obrigatório em inclusão e alteração (**o ERP não tem de onde tirar a classificação**; vale também para o `procEmi` 8).
2. **`indCoop`** e **`indConstr`** obrigatórios (pessoa jurídica); **`indCoop` diferente de 0 só** para a natureza **214-3**.
3. **`indDesFolha` = 1** só para `classTrib` **02, 03 ou 99**; **= 2** só para as naturezas **103-1, 106-6, 124-4 e 133-3**; nos demais casos **0**.
4. **`indOpcCP`** só para `classTrib` **07** (o 21 é barrado).
5. **`indOptRegEletron`** proibido se `iniValid` é **02/2026 ou depois**.
6. **`cnpjEFR`**: **obrigatório e exclusivo** para a natureza do **grupo Administração Pública**, com **14 posições**; deve existir em `Cad_Ente_Federativo_Responsavel` (`ente_desconhecido`).
7. **`dtTrans11096`**: **posterior a 21/11/2005** e **não futura**.
8. **`indPertIRRF`** só para as naturezas **126-0, 127-9, 129-5 e 130-9**.
9. **`dadosIsencao`**: obrigatório se `classTrib` = 80; **proibido** nos demais; `dtVencCertif` não anterior a `dtEmisCertif`.
10. **`infoOrgInternacional`**: obrigatório para as naturezas do **grupo 5** (organismos internacionais e instituições extraterritoriais); **proibido** nos demais.
11. **`nrInsc`**: raiz de 8 posições, ou CNPJ completo de 14 para as cinco naturezas da federal direta.
12. **`indSiafi`**: só para as naturezas **101-5, 104-0, 107-4, 110-4, 113-9, 116-3, 125-2, 128-7, 131-7, 134-1, 201-1 e 203-8**; **o campo só existe no esquema a partir de 14/12/2026** (um arquivo com `indSiafi` validado contra o pacote de 01/12/2026 dá `xml_fora_do_esquema`).

**Natureza não cadastrada (nem no participante da matriz nem na empresa; Q270-4):** os itens **2 (parte da natureza), 3 (parte da natureza), 6, 8, 10, 11 e 12** **não rodam**, e o lote **avisa** («natureza jurídica não cadastrada no participante da matriz nem na empresa: as conferências por natureza não foram feitas»). **O S-1000 não grava a natureza** (o evento não a traz).

**Não conferidos (as regras só têm o nome no esquema):** `REGRA_VALIDA_EMPREGADOR`, `REGRA_INFO_EMP_VALIDA_DTINICIAL`, `REGRA_VALIDA_DT_FUTURA`, `REGRA_ENVIO_PROC_FECHAMENTO` e `REGRA_TAB_PERMITE_EXCLUSAO`. **Não li o manual de orientação** (seção 10). `REGRA_INFO_EMP_PERIODO_CONFLITANTE` e `REGRA_INFO_EMP_VALIDA_CLASSTRIB_NATJURID` entram só **na parte que o esquema descreve**: a sobreposição (seção 3.3) e as condições por classificação e natureza (acima).

### 3.6 Pessoa física: o que o dicionário diz e o que a importação faz

`Cad_Empresa` tem `Tipo_Pessoa` {`juridica`, `fisica`} e `Caepf` (revisão 3, documento 37: produtor rural e outros declarantes pessoa física), e o **LCDPR** (`Cad_Rural_Exploracao`, documento 10) já usa o **declarante pessoa física**. **Mas** o documento 10 (seção do R-1000) diz que o **declarante pessoa física da Reinf e do eSocial «não é modelado, porque `Cad_Empresa` é pessoa jurídica»**, e o mesmo documento lista como **não modelado** o declarante pessoa física do **MIT e da DCTFWeb** (Geral PF e 13º salário PF). **O motivo escrito («`Cad_Empresa` é pessoa jurídica») não vale mais**, porque `Cad_Empresa` aceita pessoa física; **o que continua verdadeiro é que as entidades do S-1000 e do R-1000 não têm o desenho** para ela. **O que a importação faz (Q270-2):** barra o `tpInsc` 2 e as classificações 21 e 22 (`inscricao_nao_suportada`). **A incoerência do texto não é resolvida aqui**: é **tema de desenho próprio** (declarante pessoa física no eSocial e na Reinf: S-1000 por CPF, CAEPF no S-1005 e as classificações 21 e 22); **o produtor rural pessoa física** é o caso concreto.

## 3.7 O que o S-1000 não faz

- **Não cria o R-1000** da Reinf. O sistema **gera** o R-1000 a partir do S-1000 vigente (documento 10) e **alerta**, sem bloquear, quando a classificação tributária de um difere da do outro. **Depois da confirmação do lote**, o ERP aplica **o mesmo alerta**: se a `ID_Classificacao_Tributaria` da versão importada difere da de `Cad_Contribuinte_Reinf` vigente, **alerta, sem bloquear** (regra que já existe, **sem desenho novo**; **a quem o alerta chega** é o que o documento 10 define, e **não li esse trecho**).
- **Não cria nem altera `Cad_Empresa`** (natureza jurídica, matriz, CNPJ) **nem `Cad_Filial`**. Os **estabelecimentos** são do S-1005 (documento 267).
- **Não preenche `Data_Inicio_Eventos_Nao_Periodicos`**: quem informa é o **contador**, por empregador, na implantação (Q75-2, revisão 13). **Aviso** na inclusão: «preencha a data de início dos eventos não periódicos antes do primeiro S-2200».

### 3.8 De onde vêm os dados: o participante da matriz (D-N742)

**Regra sua (04/12/2026):** o S-1000 é o cadastro do empregador; **os dados para gerar o bloco vêm do cadastro de participante**; na **importação**, o ERP **confere** se o evento é **coerente** com o participante; na **alteração**, **nova vigência**. **Leitura minha:** o participante é **o da matriz da empresa empregadora** (`Cad_Filial.ID_Participante` da filial com `Indicador_Matriz`), como o dicionário já diz para a inscrição.

- **O que vem do participante da matriz** (na geração do S-1000 de saída e nas conferências da importação): **(a)** a **inscrição**: raiz de 8 posições do CNPJ (ou o CNPJ completo, nas cinco naturezas da federal direta); **(b)** a **natureza jurídica** (`Cad_Participante.ID_Natureza_Juridica`, **versão vigente no `iniValid`**); **(c)** o **ente federativo responsável** (`Cad_Participante.ID_Ente_Federativo`, na mesma versão). **Se o participante não tem a natureza, vale a de `Cad_Empresa`** (segunda fonte, que já existia).
- **O que fica em `Cad_Rh_Empregador_Esocial`**: **as escolhas do empregador** que **o participante não tem** (classificação tributária, cooperativa, construtora, desoneração, opção do produtor rural, porte, PIS/PASEP, IRRF, Siafi, isenção e organismo internacional). **O ente federativo fica nas duas**: o participante é a **fonte atual** e `ID_Ente_Federativo_Responsavel` da versão do empregador **guarda o valor que foi enviado** (como o R-1000 guarda a sua cópia).
- **O porte (`indPorte`) não vem do participante.** `Cad_Participante.Regime_Tributario` tem Simples Nacional e MEI, mas **ME e EPP são porte, e não regime** (uma ME pode ser lucro presumido): **não deduzo o porte do regime** (leitura minha).
- **Importação: o que é conferido com o participante.** **(1)** a **raiz do CNPJ** (`empresa_divergente`, já existe); **(2)** o **`cnpjEFR`** do evento tem de ser **o ente do participante da matriz**, na versão vigente no `iniValid`: **diferente = `participante_divergente`** e o lote **não confirma**; **participante sem ente** gera **aviso** («cadastre o ente federativo no participante da matriz»), **sem barrar**; **(3)** a **natureza** não vem no evento, mas **é a base das conferências** da seção 3.5 (**evento incompatível com a natureza do participante = `xml_fora_do_esquema`**); **natureza diferente** entre o participante e `Cad_Empresa` gera **aviso**. **A importação nunca grava no participante nem em `Cad_Empresa`**: quem está errado é **corrigido no cadastro** (nova versão do participante) e o arquivo é **reenviado**. **Só estes três pontos se sobrepõem**: o S-1000 de S-1.3 **não traz** razão social, endereço, contato nem CNAE.
- **O transmitido é guardado (D-N743):** o **S-1000 enviado pelo ERP** guarda o XML em `Mov_Esocial_Evento.Xml_Evento` (já é a regra do dicionário) e o **S-1000 importado** também (RM7): **cada transmissão é um evento**, e **a última versão enviada** é a da **versão do empregador com o evento aceito mais recente**.
- **Alteração = nova vigência** (**já era a regra**, RM3): o ERP **nunca edita** a versão do empregador; **cada mudança cria uma versão** com início próprio (a anterior encerra no dia anterior), e o **S-1000 de alteração sai** dessa versão com `iniValid` e `novaValidade` quando o período muda. **Fica fora deste desenho:** **o que o gerador faz quando o participante muda** (natureza ou ente federativo): o ideal seria **avisar o RH** para criar a nova versão do empregador; **não li o gerador** (seção 5).

### 3.9 O que os quatro exemplos de 2.2.2 mostram (04/12/2026)

**O que são:** `S1000.xml` (inclusão solta), `S1000_EnvioLote.xml` (o mesmo evento no envio de lote, com a assinatura elidida em «[...]»), `S1000_RemoverEmpregador.xml` e `S1000_RemoverEmpregador_EnvioLote.xml` (o par «remover»: o mesmo modelo, com a razão «RemoverEmpregadorDaBaseDeDadosDaProducaoRestrita», `classTrib` 00 e sem o e-mail do contato). **Todos são `inclusao` do período 2017-01**: **não há alteração, exclusão, `dadosIsencao` nem `cnpjEFR`**. Os dados são **fictícios** (raiz 12345678, `verProc` «QuartaRH eSocial 1.0», CNPJ da software house 12345678000195): parecem exemplos de fornecedor, **não da Mlegate**.

**O que a validação contra o S-1.3 deu** (`evtInfoEmpregador.xsd` dos três pacotes, com o `lxml`; o resultado é igual nos três):

| **Passo** | **Resultado** |
|---|---|
| Namespace original (`.../evtInfoEmpregador/v02_02_02`; lote `.../lote/eventos/envio/v1_1_1`) | **Recusado**: nenhuma declaração global (o S-1.3 usa `v_S_01_03_00`). É o que a Q263-9 barra |
| Trocando só o namespace | **Recusado** em `nmRazao`: «elemento não esperado» |
| Tirando os **8 grupos ou campos** que o S-1.3 **não tem** (`nmRazao`, `natJurid`, `multTabRubricas`, `indEntEd`, `indEtt`, `contato` com `nmCtt`, `cpfCtt`, `foneFixo` e `email`, `softwareHouse` com cinco campos, `infoComplementares` com `situacaoPJ` e `indSitPJ`) | **Valida** o que sobra: `ideEvento` (`tpAmb`, `procEmi`, `verProc`), `ideEmpregador`, `idePeriodo`/`iniValid`, `classTrib`, `indCoop`, `indConstr`, `indDesFolha` e `indOptRegEletron`. O **único erro que restou** foi o da assinatura vazia que **eu** pus só para o teste (o S-1.3 exige `ds:Signature`; o evento solto não a traz, o que a Q263-7 já resolve: **só o conteúdo é validado**) |

**O que isto confirma e o que traz de novo:**

1. **O mapeamento da seção 3.2 não muda.** Os campos que o ERP importa (`classTrib`, `indCoop`, `indConstr`, `indDesFolha`, `indOptRegEletron`, a inscrição e o período) **existem nos dois leiautes**; `indOptRegEletron` com `iniValid` 2017-01 **entraria** (RM5, item 5: só é proibido de 02/2026 em diante).
2. **A natureza jurídica** (`natJurid` 2240) **vinha no evento antigo e saiu do S-1.3**: por isso a RM9 busca a natureza **no participante da matriz** (e em `Cad_Empresa`), **e não no arquivo**. O mesmo vale para a razão social, o contato e a software house: **o S-1.3 não os traz, e a importação não precisa deles** (**não conferi** se o participante tem o contato; o contato do empregador e a software house **não** têm campo em `Cad_Rh_Empregador_Esocial` e **não os criei**; o que o gerador de saída faz com eles **eu não li**).
3. **O par «remover» não é exclusão:** é uma **inclusão** (o grupo `exclusao` não aparece) que, pelo texto do nome (**leitura minha**), serve para **limpar a base de teste do ambiente de produção restrita**. No S-1.3 o esquema **só confere o formato** do `classTrib` (o `00` passa); **se o cadastro de classificações não tiver o 00, o ERP daria `classificacao_desconhecida`** (**não conferi** a lista da Carga).
4. **O `Id` confere** com a regra de ordenação (RS2): `ID` + `1` (tipo da inscrição) + 14 dígitos do CNPJ + data e hora (AAAAMMDDHHMMSS) + sequencial de 5 dígitos.
5. **Ponto novo: os quatro são `tpAmb` 2 (produção restrita).** O `tpAmb` **é obrigatório no `ideEvento`** do S-1.3 (1 = produção, 2 = produção restrita), mas **nenhum dos documentos 263 a 270 diz o que a importação faz com ele**, e o dicionário **deixa o ambiente de transmissão para a camada de aplicação** (documento 11, introdução). **Risco:** um S-1000 de produção restrita é **de teste e nunca chegou ao eSocial real**; importá-lo como cadastro e, pela RM7, **registrá-lo como evento aceito e transmitido** seria **falso**. **Pergunta Q270-8.**

## 4. Regras

- **RM1.** **O S-1000 entra pelo lote da folha externa (Q270-1).** `Formato_Arquivo` = `xml_s1000`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; `Quantidade_Registros` = eventos lidos. **Valem as regras RS1 a RS8 do documento 263**, trocando verba por empregador. **Um tipo de evento por lote** (evento de outro tipo = `xml_fora_do_esquema`). O lote de S-1000 **não gera título, lançamento nem retorno**.
- **RM2.** **O S-1000 não cria empresa (Q270-1).** A empresa é **a do lote**; a **raiz do CNPJ** do `nrInsc` tem de ser a do **participante da matriz** (`empresa_divergente`), e o CNPJ completo de 14 posições só vale para as cinco naturezas da federal direta. **`tpInsc` 2 e as classificações 21 e 22 = `inscricao_nao_suportada`** (Q270-2), mensagem «declarante pessoa física não é importado neste momento».
- **RM3.** **Inclusão, alteração e exclusão (seção 3.3).** Inclusão cria; igual = sem mudança; **diferente ou sobreposto = `empregador_divergente`**; alteração = **nova versão**; **se não há nenhuma versão, é aceita como primeira versão, com aviso** (Q270-9; **revisão 72**: antes barrava com `empregador_nao_cadastrado`); `versao_mesmo_inicio`; **`fimValid` encerra a versão**; **exclusão só avisa** (RS5).
- **RM4.** **A alteração substitui o período (Q270-3).** Os campos que o evento **traz** entram; os que o evento **não traz** ficam **«não» ou vazios** (tabela 3.2: ausente = falso ou vazio). **Só `Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico` são copiados** da versão anterior; **na inclusão ficam vazios**, com o aviso da seção 3.7.
- **RM5.** **Conferências (seção 3.5).** As doze conferências dão `xml_fora_do_esquema` (`classificacao_desconhecida` e `ente_desconhecido` para os códigos que o dicionário não tem). **A natureza vem do participante da matriz, ou de `Cad_Empresa` se ali estiver vazia (Q270-4 e Q270-7)**; **sem natureza nos dois**, as que dependem dela **não rodam** e o lote **avisa**; **nenhuma natureza é inventada nem gravada**.
- **RM6.** **A isenção segue a versão do empregador (Q270-6).** Cada versão com `dadosIsencao` cria **uma linha de `Cad_Rh_Empregador_Esocial_Isencao` com a mesma vigência**; classificação 80 exige o grupo, as demais o proíbem; o vencimento do certificado usa o alerta que já existe.
- **RM7.** **O S-1000 transmitido é guardado: cada evento lido vira evento aceito e importado (Q270-5; D-N743).** **Cada evento `evtInfoEmpregador` do arquivo** (inclusão, alteração **e exclusão**; a exclusão **não é aplicada**, mas **foi transmitida**) gera **um `Mov_Esocial_Evento`** com `ID_Tipo_Evento` S-1000, `Origem_Tipo` = `cad_rh_empregador_esocial`, `ID_Origem` = a versão do empregador que o evento criou (eventos **dobrados** na mesma versão apontam para ela; a exclusão aponta para a versão que alvejou), `Status` = `aceito`, **`Evento_Importado` = verdadeiro**, **`Xml_Evento` = o XML do evento como veio no arquivo** (**diferente do S-2200 importado, que não guarda XML**: aqui a Q270-5 pede o histórico do que foi transmitido), **sem `Numero_Recibo` e sem `Data_Hora_Envio`** (o arquivo não os traz), `Versao_Leiaute` = o do espaço de nomes e `Resultado_Validacao_Esquema` = `valido`. **A última versão enviada** é a da **versão do empregador com o evento aceito mais recente**: **é a base** do S-1000 de alteração do gerador e **o histórico completo fica** (um evento por transmissão). **Efeito:** o ERP **não gera S-1000 para versão que veio do eSocial**. O XML também continua **guardado no lote**.
- **RM8.** **Quem faz o quê (leitura minha).** **O RH importa e confirma**; **o contador** informa a `Data_Inicio_Eventos_Nao_Periodicos` (Q75-2); **o Financeiro e o Jurídico não participam**. **Cancelar:** o lote só se cancela **antes da confirmação**; depois, as versões se mudam pelo cadastro (nova versão). **Reenviar o mesmo pacote** é seguro.
- **RM9.** **O S-1000 deriva do participante da matriz e a importação confere com ele (D-N742; Q270-7).** Inscrição, natureza e ente federativo **vêm do participante da matriz** (versão vigente no `iniValid`; natureza de `Cad_Empresa` como segunda fonte). **Na importação:** `cnpjEFR` **diferente do ente do participante** = `participante_divergente` (barra o lote); **participante sem ente** = aviso; **natureza diferente** entre o participante e `Cad_Empresa` = aviso; **nada é gravado no participante nem na empresa**. **A alteração cria nova vigência** (RM3).
- **RM10 (Q270-8; aprovada, aplicada na revisão 72).** **Evento com `tpAmb` diferente de 1** (2, 7, 8 ou 9) = `xml_fora_do_esquema`, nas cinco tabelas. **Barra, e vale também para os documentos 263, 265, 267 e 268.**
- **RM11 (Q270-10; aprovada, aplicada na revisão 72).** **Conferências do Anexo II:** natureza que não pode ser empregador; `classTrib` 70 e 85; administração pública só 80, 85 e 99 (barram); validade futura (aviso). **Barram, menos a validade futura, que só avisa.**

## 5. O que fica fora

- **Declarante pessoa física** (S-1000 por CPF, classificações 21 e 22, CAEPF): **desenho próprio**, ainda sem pedido (seção 3.6).
- **Os eventos do trabalhador** (S-2xxx e S-3000): desenho próprio, como nos documentos 263, 265, 267 e 268, **mas com a regra de Alberto de 04/12/2026 (D-N744): a mesma do empregador** (dados do participante do colaborador, importação conferida com ele, alteração em nova vigência e evento transmitido guardado com o XML; isto **muda** a D-N218, «importado sem XML»).
- **O gerador do S-1000 de saída** (montar o XML a partir da versão): **não li** e **não alterei**; só a RM7 e a seção 3.8 interagem com ele. **O aviso ao RH quando o participante da matriz muda** (natureza ou ente federativo) é **do gerador** e fica para quando eu o ler.
- **O S-1000 como S-1070 para `Cad_Empresa`**: o evento **não traz** a natureza jurídica, e **nenhum dado de `Cad_Empresa` muda** por importação.
- **As outras tabelas do eSocial** (S-1005, S-1010, S-1020, S-1070): **já entraram** (revisões 64 a 66). **O S-1030 (cargo) não existe no S-1.3** (o cargo vem do evento do contrato).
- **A alocação temporária em obra** (Q267-5): **documento 271**, quando você pedir.

## 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q270-1 | **S-1000 pelo mesmo lote da folha externa** (`xml_s1000`), com as regras do documento 263 (RS1 a RS8) e **sem criar empresa**: a empresa é a do lote e o CNPJ do evento tem de bater com a matriz. | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-2 | **Declarante pessoa física barrado** (`tpInsc` 2 e as classificações 21 e 22 = `inscricao_nao_suportada`), **como o CAEPF no S-1005**, apesar de `Cad_Empresa` aceitar pessoa física (seção 3.6): o desenho do declarante pessoa física no eSocial e na Reinf fica para **documento próprio**. | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-3 | **A alteração substitui o período inteiro:** o que o evento **não traz** vira «não» ou vazio; **só** `Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico` (que o evento **nunca** traz) são **copiados** na alteração e **ficam vazios, com aviso**, na inclusão. | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-4 | **Natureza jurídica não cadastrada** (nem no participante da matriz nem em `Cad_Empresa`; os dois campos são opcionais): **avisar e seguir**, **sem rodar** as conferências que dependem dela (cooperativa, desoneração por município, EFR, IRRF, Siafi, organismo internacional, CNPJ de 14 posições), **ou barrar o lote** até a natureza estar cadastrada. | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-5 | **O S-1000 transmitido é guardado (sua regra de 04/12/2026: «guardar a última versão enviada para manter os históricos»):** cada **evento S-1000 lido** cria **um `Mov_Esocial_Evento` já aceito** (`Evento_Importado` verdadeiro, **com o XML guardado**, sem recibo) ligado à versão do empregador que criou, para o ERP **não reenviar o S-1000** que já está no eSocial e **saber qual foi a última versão enviada** (RM7). Só o S-1000 tem `Origem_Tipo`; as outras quatro tabelas **não** (ver nota abaixo). | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-6 | **A janela da isenção é a da versão do empregador:** cada versão com `dadosIsencao` cria **uma linha de isenção com a mesma vigência** (o esquema não dá período próprio ao certificado). | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-7 | **Coerência com o participante da matriz (sua regra de 04/12/2026), em detalhe:** (a) **natureza jurídica lida do participante** (versão vigente no `iniValid`) e, se vazia, de `Cad_Empresa` (**natureza diferente nos dois = aviso**); (b) **`cnpjEFR` diferente do ente do participante = `participante_divergente`, que barra o lote**; **participante sem ente = aviso**; (c) **nada é gravado no participante** pela importação; (d) **o ente federativo fica nas duas entidades** (o participante é a fonte atual, e a versão do empregador guarda o valor enviado). | **Respondida em 04/12/2026: «seguir com as recomendações» (D-N745)** |
| Q270-8 | **O que a importação faz com evento de `tpAmb` diferente de 1** (**2** produção restrita, **7** validação, **8** teste e **9** desenvolvimento; o leiaute diz que 7, 8 e 9 são de uso interno do eSocial; seção 3.9, item 5)? **(a)** **barrar** com `xml_fora_do_esquema` e a mensagem «evento de ambiente de teste (tpAmb diferente de 1): não é o eSocial real», **nas cinco tabelas** (S-1000, S-1005, S-1010, S-1020 e S-1070), **sem valor novo de enumeração nem campo**; **(b)** aceitar com aviso e, no S-1000, **não** registrar o `Mov_Esocial_Evento` como aceito; **(c)** ignorar o `tpAmb`. | **(a)** barrar **todos os valores diferentes de 1**: o cadastro real não deve nascer de dado de teste, e o evento de ambiente de teste **nunca foi transmitido** (a RM7 o registraria como transmitido). **Custo:** as amostras do S-1.x que costumam existir (de produção restrita) **seriam barradas**; para testar, vale o arquivo de produção (`tpAmb` 1) ou um ambiente de testes do ERP. Se aprovada, vira a **RM10** (**ampliada na versão 6**: de «`tpAmb` 2» para «`tpAmb` diferente de 1»); **o dicionário não muda** (1.289 / 15.169 / 3.846) |
| Q270-9 | **Alteração de S-1000 quando o ERP não tem nenhuma versão do empregador** (MOS S-1000, itens 14 e 14.1: a **Justiça do Trabalho** pode ter enviado o **primeiro S-1000, incompleto**, e o empregador depois o **altera**; vale também para a **empresa que entra no ERP já com histórico no eSocial**). Hoje a RM3 barra (`empregador_nao_cadastrado`). **(a)** **aceitar** a alteração como **primeira versão**, com aviso «inclusão não importada (envio pela Justiça do Trabalho ou histórico anterior ao ERP)»; **(b)** manter o bloqueio. | **(a).** Quem migra para o ERP só tem alterações para importar; barrar obriga a achar um evento de inclusão que talvez nem exista. Custo: a versão nasce sem inclusão anterior (o evento registrado na RM7 é o da alteração). Leitura minha sobre o caso de migração. Se aprovada, **muda a RM3**; o dicionário **não** muda |
| Q270-10 | **Conferências novas do S-1000** (documento 274, seção 3), todas do Anexo II: **(1)** natureza **119-8, 212-7, 228-3, 303-4, 310-7, 323-9, 324-7, 329-8, 402-2, 408-1, 409-0, 411-1 ou 412-0** **não pode ser empregador**; **(2)** `classTrib` **70** só com `tpInsc` 1 e raiz **07752497**; **(3)** `classTrib` **85** só com natureza do grupo 1 (administração pública); **(4)** natureza do grupo 1: `classTrib` só **80, 85 ou 99**; **(5)** início ou fim de validade **posterior à data de geração do evento** (a data está no `Id`, documento 275, seção 6) ou, sem ela, **à data da importação** = **aviso** (`REGRA_VALIDA_DT_FUTURA`). (1) a (4) **barram** com `xml_fora_do_esquema`. | **Aprovar.** O eSocial recusa esses eventos; a importação só repete a regra. Sem valor novo e sem campo. Viram a **RM11**; (1), (3) e (4) **só rodam com a natureza conhecida** (Q270-4). O dicionário **não** muda |

**Nota sobre a Q270-5:** **o S-1005, o S-1010, o S-1020 e o S-1070 já entraram sem esse registro** (revisões 64 a 66), porque `Mov_Esocial_Evento.Origem_Tipo` **não tem** valor para eles e eu **não li** se o ERP **gera** o evento de tabela para eles. **Não proponho mudar isso aqui**: se você quiser, eu **verifico** o gerador das cinco tabelas **num passo próprio**.

## 7. O que muda para o contador

**Nenhuma pergunta nova.** A **C376** continua como está. O contador **informa** a `Data_Inicio_Eventos_Nao_Periodicos` (Q75-2); o alerta de classificação diferente da do R-1000 **já existe** (seção 3.7).

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N741 | **«Próximo passo» (04/12/2026): proposta do S-1000 (documento 270, versão 1; nada aplicado).** **Proposto:** o S-1000 pelo lote da folha externa (`xml_s1000`), com as regras RS1 a RS8, **sem criar empresa**; **só pessoa jurídica**; **a alteração substitui o período** (só `Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico` são copiados); **sem natureza jurídica** na empresa, as conferências por natureza **não rodam** e o lote **avisa**; **versão importada = `Mov_Esocial_Evento` aceito e importado**; **isenção com a janela da versão**. **Efeito se aprovado:** **6 valores de enumeração** (1 no lote, 5 nas ocorrências), **nenhum campo, entidade ou Carga** (1.289 / 15.169 / 3.846); **7 perguntas** (Q270-1 a Q270-7); **sem pergunta nova ao contador**. **O documento da alocação em obra passa a ser o 271.** **Nada aplicado** | Pedido |
| D-N742 | **Pergunta e regra de Alberto (04/12/2026): «o S-1000 é sobre o cadastro do empregador, correto? Os dados para geração do bloco têm de vir do cadastro de participante; na importação tem de verificar se estão coerentes com o cadastro de participantes; na alteração deverá criar uma nova vigência».** **Resposta:** sim, o S-1000 é o cadastro do empregador. **Decidido (leitura minha: «participante» é o da matriz da empresa empregadora):** inscrição, natureza jurídica e ente federativo do S-1000 **vêm do participante da matriz** (versão vigente no `iniValid`; `Cad_Empresa` como segunda fonte da natureza); a importação **confere** o `cnpjEFR` com o ente do participante (`participante_divergente`, **valor novo**, barra o lote) e a raiz do CNPJ, e **avisa** natureza diferente ou participante sem ente; **nada é gravado no participante**; a alteração **cria nova vigência** (já era a regra). **Efeito se aprovado:** **6 valores de enumeração** (era 5), **nenhum campo, entidade ou Carga** (1.289 / 15.169 / 3.846); **nova Q270-7**; Q270-4 ajustada; RM9. **Nada aplicado** | Resposta |
| D-N743 | **Regra de Alberto (04/12/2026): «guardar o S-1000 transmitido é coerente; tem de ser guardada a última versão enviada, para manter os históricos».** **Decidido:** cada evento S-1000 do arquivo vira **um `Mov_Esocial_Evento` aceito e importado, com o XML guardado** (a versão 1 do documento dizia «sem XML»); o **S-1000 enviado pelo ERP** já guarda o XML; **a última versão enviada** é a da versão do empregador com o evento aceito mais recente, e o histórico completo fica (um evento por transmissão). **Leitura minha:** a exclusão transmitida também é guardada, sem ser aplicada. **Efeito:** nenhuma mudança nos números; Q270-5 e RM7 revistas; no «consolidar», a descrição de `Evento_Importado` ganha a exceção do S-1000 (guarda XML). **Nada aplicado** | Resposta |
| D-N745 | **Resposta de Alberto (04/12/2026): «Q270-1 a 7 seguir com as recomendações».** **Decidido:** as **sete recomendações** do documento 270 (versão 2) estão **aprovadas para o próximo «consolidar»**: S-1000 pelo lote da folha externa, sem criar empresa; pessoa física barrada; alteração substitui o período; natureza não cadastrada = aviso; S-1000 transmitido guardado com o XML (evento aceito e importado); isenção com a janela da versão; coerência com o participante da matriz (`participante_divergente`). **Efeito:** **6 valores de enumeração**, nenhum campo, entidade ou Carga (**1.289 / 15.169 / 3.846**). **Sem pergunta aberta.** **Nada aplicado** | Resposta |
| D-N749 | **MOS S-1.3 (NO 13/2026), Leiautes da NT 08 e Anexos I e II (04/12/2026; documento 274).** O manual **confirma** o desenho do S-1000 (RM1 a RM9); **propostas:** RM10 ampliada (`tpAmb` diferente de 1; Q270-8), **Q270-9** (alteração como primeira versão) e **RM11/Q270-10** (conferências do Anexo II). **Nada aplicado** (revisão 67). | Alberto (material, 04/12/2026) |

## 9. O que foi aplicado

**Aplicado na revisão 67 (04/12/2026; documento 272, D-N746).** O dicionário continua com **1.289 entidades, 15.169 campos e 3.846 referências**. Entraram **6 valores de enumeração** (`Formato_Arquivo` = `xml_s1000`; `Codigo_Ocorrencia` = `empregador_divergente`, `empregador_nao_cadastrado`, `classificacao_desconhecida`, `ente_desconhecido` e `participante_divergente`) e as descrições do lote, da ocorrência, de `Cad_Rh_Empregador_Esocial`, `Cad_Rh_Empregador_Esocial_Isencao` e `Mov_Esocial_Evento` (regras RM1 a RM9). **Folha & RH passa à revisão 39.** **O DDL e a auditoria não foram regerados** (documento 272, seção 4). **Não testei** a importação (seção 10).

## 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes). **Li o `evtInfoEmpregador` e o `tipos.xsd`** (`procEmi`, `indConstr`, tipos de inscrição). **O manual de orientação (MOS S-1.3, NO 13/2026) e o Anexo II foram lidos na versão 6** (documento 274, seção 3): **confirmam** as conferências da seção 3.5 (itens 5, 6, 7, 11 e 12) e acrescentam as da RM11. **Ainda não li** os itens 7.3 e 7.4 inteiros no caso de unidades com CNPJ de outra raiz, nem a lista do item 12 do Capítulo I.
- **Os S-1000 que você mandou (01/12/2026, e os quatro colados em 04/12/2026) são do leiaute 2.2.2** e **li** os quatro (seção 3.9): **comparei só com o esquema S-1.3**, e **não testei** a importação (o leiaute 2.x é barrado). **Os quatro são só inclusão, de produção restrita e com dados fictícios**; a assinatura do lote está elidida («[...]»). **Para testar a importação** preciso de um **S-1000 do S-1.x** (de preferência **com alteração**, **com `dadosIsencao`** e **de órgão público com `cnpjEFR`**), **sem bloquear** a decisão.
- **A escolha do pacote de esquema** (01/12/2026 sem `indSiafi`; 14/12/2026 e 18/01/2027 com) **não está definida nos documentos 263 a 268** (eles tratavam os três como iguais). **Leitura minha:** o ERP valida contra o **pacote vigente na data da importação**. **Não conferi** como a validação escolhe o pacote.
- **A leitura de que a alteração do S-1000 substitui o período** vem da estrutura do esquema (a alteração traz o `infoCadastro` inteiro) e do `novaValidade`; **não conferi** o manual. **A incoerência da seção 3.6** (declarante pessoa física) vem do **texto do documento 10** (R-1000, MIT e DCTFWeb) contra os campos `Tipo_Pessoa` e `Caepf` de `Cad_Empresa`; **não procurei** outras entidades afetadas nem **conferi** a «limitação» que o documento 10 atribui à Fase 0.
- **O `Mov_Esocial_Evento` importado** (RM7) segue o que a revisão 13 já faz para o S-2200 (`Evento_Importado`); **não li** o gerador do S-1000 de saída nem o que ele faz com versão sem evento.
- **Cadastro da natureza jurídica:** a conferência por natureza usa `Codigo` e `Grupo` de `Cad_Natureza_Juridica`; **não conferi** se a carga da tabela CONCLA traz o `Grupo` para **todas** as naturezas citadas (101-5, 214-3, 126-0 etc.).

Próximos números: D-N750, contador C378 (a C377 está proposta no documento 274), RM12 e Q270-11 (deste documento; RM10, RM11, Q270-9 e Q270-10 propostas na versão 6), RE7 e Q267-8 (do documento 267), RP9 e Q268-9 (do documento 268), RL7 e Q265-7 (do documento 265), RS9 e Q263-11 (do documento 263); documento 271 (alocação em obra, a abrir), documento 272 (consolidação da revisão 67), documento 274 (MOS e Anexos; Q274-1).

*Q270-8, Q270-9 e Q270-10 aprovadas em 07/12/2026 pelas recomendações (D-N777; documento 288): RM10 (barrar `tpAmb` diferente de 1), RM3 alterada (alteração como primeira versão) e RM11 (conferências do Anexo II). **Aplicadas na revisão 72 (07/12/2026; documento 290, D-N786):** o texto das regras RM3, RM10 e RM11 acima e o da Folha & RH (seção 36.2); sem campo novo.*

# Origem: documento 273

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026.*

## Notas Orientativas S-1.3 nº 12 e nº 13 de 2026 e o dicionário — Documento 273

*Você mandou, sem texto, as **duas últimas Notas Orientativas do eSocial S-1.3**: a **nº 12/2026** (publicada em 21/10/2026) e a **nº 13/2026** (publicada em 02/12/2026). **Li as duas (duas páginas cada).** **Elas só listam os itens do Manual de Orientação (MOS) que mudaram; o texto novo de cada item não está nelas.** Por isso **não consigo dizer o que mudou**, só **onde**. **Tentei ler o MOS** no portal e **não consegui chegar aos eventos** (seção 4). **Nada foi aplicado; nenhuma mudança no dicionário** (revisão 67: 1.289 / 15.169 / 3.846). **O que preciso de você está na seção 5 (não bloqueia).***

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

- **O número das notas é a sequência do ano**, não o mês: «NO S-1.3 2026.12» é a **12ª nota de 2026** (21/10/2026) e «2026.13» é a **13ª** (02/12/2026). **As duas mudam o texto do MOS; não dizem nada sobre os esquemas XSD** (as notas só falam de «alteração do texto» e «inclusão» ou «exclusão» de itens).
- **Eventos que o ERP já importa e que aparecem nas notas:** **S-1000** (nas duas), **S-1005** (nº 12), **S-1010** (nas duas) e **S-1020** (nº 12). **O S-1070 não aparece.** **Do trabalhador** (desenho próprio, D-N744): **S-2200**, **S-2205**, **S-2206**, **S-2230**, **S-2299**, **S-2300**, **S-2306**, **S-2399** e **S-2410**, além dos retornos e da folha (**S-1200**, **S-1210**, **S-5001**, **S-8200**) e do **S-2500** (Justiça do Trabalho e Comum).
- **Como não li o texto dos itens, não sei se alguma mudança afeta o desenho dos documentos 263, 265, 267 e 270.** **Nenhum dos quatro está errado por causa das notas**; o que eu **não** posso afirmar é que continuam certos nos itens citados (seção 3).

## 2. O que as notas dizem

**Nota nº 12/2026 (publicada em 21/10/2026; MOS consolidado até a nota nº 12):**

| **Onde** | **O que mudou** |
|---|---|
| Capítulo I | item **15.2**: texto alterado |
| Capítulo II | item **1.3.5**: texto alterado |
| **S-1000** | itens **7.2, 7.6 e 12.1**: texto alterado; **item 7.8: incluído** |
| **S-1005** | item **4.3**: texto alterado |
| **S-1010** | item **7.2**: texto alterado; itens **24 e 24.1: incluídos** |
| **S-1020** | itens **2.1 e 4.2: incluídos** |
| S-1200 | itens 23.3 e 25.2: texto alterado |
| S-1210 | item 8.4: texto alterado |
| S-2200 | itens 10.6, 13.1, 23.4, 23.5 e 23.6: texto alterado |
| **S-2205** | **item 2.1: excluído; item 2.2: incluído** |
| S-2230 | itens 2.1, 3.3, 4.2, 5.2, 6.1 e 14.1: texto alterado |
| S-2299 | item 8.5 alterado; **item 21.4 incluído** |
| S-2300 | item 16.1: texto alterado |
| S-2306 | item 1.5: incluído |
| S-2399 | item 9.4: incluído |
| S-2410 | item 2.1: texto alterado |
| S-2500 (Justiça do Trabalho) | «Prazo de envio» e itens 1.6.2, 2.1, 3.4, 3.9, 5.1, 5.2, 5.3, 6.1, 6.2 e 9.2: texto alterado |
| S-2500 (Justiça Comum) | «Prazo de envio»: texto alterado |
| S-5001 | item 1.2: texto alterado |
| S-8200 | item 1.5: texto alterado |

**Nota nº 13/2026 (publicada em 02/12/2026; MOS consolidado até a nota nº 13):**

| **Onde** | **O que mudou** |
|---|---|
| Capítulo I | itens **8.6** e **12**: texto alterado |
| **S-1000** | **itens 14 e 14.1: incluídos** |
| **S-1010** | itens **15 e 15.1**: texto alterado; **itens 15.4 e 21.3: incluídos** |
| S-2200 | itens 10, 10.1, 10.4 e 10.6: texto alterado; **itens 10.10 a 10.12: incluídos** |
| S-2206 | item 1.6: incluído |
| S-2230 | item 2.1: texto alterado |
| S-2299 e S-2399 | «Pré-requisitos»: texto alterado |
| S-2500 (Justiça do Trabalho) | itens 1.10 e 7.1.8: texto alterado |
| S-2500 (Justiça Comum) | item 1.8: texto alterado |

## 3. O que isto toca no dicionário (sem ter lido o texto)

| **Documento** | **Evento nas notas** | **O que eu sei** | **O que eu não sei** |
|---|---|---|---|
| **270** (S-1000, aplicado na revisão 67) | nº 12: 7.2, 7.6, 7.8 e 12.1; nº 13: 14 e 14.1 | O dicionário **já cita o MOS, item 7.3**, como origem de `Forma_Envio_Orgao_Publico` (unificada ou não unificada, órgão público). **O item 7 do S-1000 é o que fala disso**: os itens 7.2, 7.6 e 7.8 ficam **na mesma família** (**leitura minha, só pela numeração, não conferida**) | **Se a forma de envio do órgão público, o ente federativo, a classificação ou o período mudaram**; o que dizem 12.1, 14 e 14.1 |
| **267** (S-1005, revisão 66) | nº 12: 4.3 | Só **um** item mudou | O que diz o 4.3 e se toca o CNO, o CAEPF ou os campos que o S-1.3 não traz |
| **263** (S-1010, revisão 64) | nº 12: 7.2, 24 e 24.1; nº 13: 15, 15.1, 15.4 e 21.3 | **É o evento com mais itens mexidos entre os de tabela** (seis itens, em duas notas) | Se as regras de rubrica (incidências, códigos) mudaram: **a importação do S-1010 usa os códigos `codIncCP` e outros** que já variavam entre os pacotes de esquema (achado de 01/12/2026) |
| **265** (S-1020, revisão 65) | nº 12: 2.1 e 4.2 incluídos | Dois itens **novos** | O que acrescentam (por exemplo, regra de lotação ou terceiros) |
| **Eventos do trabalhador** (D-N744, sem desenho) | S-2200 (nas duas notas, **onze itens**), S-2205 (item 2.1 **excluído** e 2.2 **incluído**), S-2206, S-2299, S-2399 e outros | O **S-2205** (alteração cadastral do trabalhador) **não está no documento 11** (D-N744); a nota nº 12 **troca um item dele** | Que regra saiu e qual entrou no S-2205; o que mudou no S-2200 (admissão), que o dicionário já modela |

**O que concluo e o que não concluo:** as notas **não obrigam** nenhuma mudança no dicionário **que eu consiga ver**, porque **não dizem o conteúdo**. **Antes de projetar os eventos do trabalhador** (D-N744), o texto do **S-2200, S-2205 e S-2206 do MOS atual** tem de ser lido: **não vou desenhar sobre uma versão do manual que as notas dizem que já mudou**.

## 4. O que tentei e não consegui

- **O MOS S-1.3 consolidado até a nota nº 12, com marcações**, existe no portal do eSocial (gov.br). **A ferramenta de leitura de páginas devolve só o começo do PDF** (cerca de 9% do manual: da capa ao meio do item 13 do Capítulo I): **os eventos (Capítulo III: S-1000 na p. 90, S-1005 na p. 96, S-1010 na p. 100, S-1020 na p. 114, S-2200 na p. 212 e S-2205 na p. 232 do sumário) ficam depois do corte.** O que li do começo (itens 8.3, 10.1 e 10.2) **só repete a ordem de transmissão** (S-1000, tabelas, não periódicos e periódicos) e **não traz nada novo**. O navegador do aplicativo abriu o PDF e **não devolveu texto**.
- **Não achei o MOS consolidado até a nota nº 13** (a última publicação que apareceu é a consolidada até a nº 12; **a nº 13 é de 02/12/2026**, pode ainda não ter consolidação).
- **Não tentei outros caminhos** para baixar o arquivo (as regras de acesso do projeto só permitem as ferramentas de leitura de páginas e o seu envio).

## 5. O que preciso de você (não bloqueia)

**Se quiser que eu leia o texto dos itens**, mande **o PDF do MOS S-1.3** (de preferência **consolidado até a nota nº 12, com marcações**, que mostra o que mudou) **ou só as páginas** do Capítulo III do **S-1000, S-1005, S-1010 e S-1020** (e depois **S-2200, S-2205 e S-2206**, quando eu abrir o desenho dos eventos do trabalhador). **Com o arquivo, comparo os itens citados com os documentos 263, 265, 267 e 270 e digo, item a item, se alguma regra do desenho muda.** **Sem pergunta de decisão** neste documento.

## 6. Decisões

- **D-N748 (04/12/2026): duas Notas Orientativas do S-1.3 (nº 12 e nº 13 de 2026).** Alberto mandou, sem texto, as duas últimas. **Leitura minha:** quer que eu veja o que mudou para o desenho. **Resultado:** só listam itens do MOS; **não foi possível ler os itens**; **nenhuma mudança no dicionário**; **material pedido: o MOS ou as páginas** (seção 5). **Nada aplicado.**

## 7. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos e 3.846 referências).

## 8. Fontes e limites

- **As duas notas** (PDF de duas páginas cada, enviados por você): são **só um índice de itens**. **Não conferi** o texto das alterações.
- **Portal do eSocial (documentação técnica):** o MOS S-1.3 consolidado e as notas estão publicados ali; **li só o começo do MOS** (seção 4).
- **A numeração dos itens** (7.2, 7.6 etc.) **é a do MOS**; **o que cada número é** (por exemplo, que o item 7 do S-1000 trata do órgão público) **é leitura minha, a partir do que o dicionário já cita** (MOS, item 7.3 do S-1000).

Próximos números: D-N749, contador C377, documento 274, RM10 e Q270-9 (documento 270), seções do doc 38 a partir de 1.57.

# Origem: documento 274

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026.*

## MOS S-1.3 (até a NO 13/2026), Leiautes da NT 08/2026 e o desenho das tabelas — Documento 274

*Você mandou o **Manual de Orientação (MOS) S-1.3** consolidado até a Nota Orientativa nº 13 (e o consolidado até a nº 12, com marcações), os **Leiautes** (NT 07/2026 revisão de 20/10/2026 e NT 08/2026), a **NT 08/2026** com o **Anexo I (Tabelas)** e o **Anexo II (Regras de validação)**, os **esquemas XSD** de 14/12/2026 e 18/01/2027 e dois pacotes de código aberto (`sped-esocial` e `esociallib`). **Li o MOS nos itens que as notas nº 12 e nº 13 citam para as quatro tabelas que o ERP importa, as regras do Anexo II e as Tabelas 08, 10, 11, 12 e 22.** **Nada foi aplicado ao dicionário** (revisão 67: 1.289 entidades, 15.169 campos, 3.846 referências). Há **três perguntas novas** (Q270-9, Q270-10 e Q274-1), a **Q270-8 foi ampliada** e uma pergunta ao contador (C377, proposta).*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resumo

1. **O que as notas nº 12 e nº 13 mudaram não quebra nenhum dos documentos 263, 265, 267 e 270.** O MOS **confirma** o desenho de S-1000 (período, alteração, exclusão, isenção), S-1005 e S-1010 e **não traz mudança de esquema** (só `indSiafi` no S-1000 e os códigos de salário-paternidade no S-1010, que o dicionário já tem, revisões 19 e 28).
2. **O Anexo II e as Tabelas trazem conferências que os documentos não tinham** (seções 3 a 5): **13 naturezas jurídicas não podem ser empregador**; **classificação 70 e 85** têm condição própria; **para administração pública só valem 80, 85 e 99**; e, no S-1020, o **tipo de lotação** e o **FPAS** têm de ser compatíveis com a classificação do S-1000 (**Tabelas 12 e 22**). O documento 265 dizia que isso não estava conferido porque eu não tinha o manual; **agora tenho**.
3. **O `tpAmb` tem cinco valores, não dois** (1 produção, 2 produção restrita, 7 validação, 8 teste, 9 desenvolvimento): a **Q270-8 passa a cobrir 2, 7, 8 e 9**.
4. **Caso novo: a Justiça do Trabalho pode ter enviado o primeiro S-1000 do empregador, incompleto** (MOS S-1000, itens 14 e 14.1). Depois o empregador **altera** esse evento. Pelo desenho atual (RM3) a alteração sem inclusão é barrada (`empregador_nao_cadastrado`): **Q270-9**.
5. **PIS/Pasep sobre a folha: a partir de 01/2027 o eSocial deixa de apurar** (MOS S-1010, item 21.3). **Não sei de onde passa a vir a obrigação**: pergunta ao contador (C377, proposta).
6. **Não li o código aberto** (seção 8): conferi só o que o manual e as tabelas dizem.

## 2. O que li

- **MOS S-1.3 consolidado até a NO 13/2026** (txt do PDF): S-1000 (itens 1 a 14.1), S-1005 (1.1 a 1.6 e 4.3), S-1010 (2.1, 7.2, 15 a 15.4, 21 a 21.3, 24 e 24.1) e S-1020 (1.6, 2.1 a 5.1). **O consolidado até a NO 12 com marcações** (dois arquivos idênticos) **serviu de conferência**: não comparei as marcações item a item.
- **Anexo II (Regras)**: `REGRA_VALIDA_EMPREGADOR`, `REGRA_VALIDA_CNPJ`, `REGRA_INFO_EMP_VALIDA_CLASSTRIB_NATJURID`, `REGRA_INFO_EMP_PERIODO_CONFLITANTE`, `REGRA_INFO_EMP_VALIDA_DTINICIAL`, `REGRA_VALIDA_DT_FUTURA`, `REGRA_TAB_PERMITE_EXCLUSAO`, `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS` e `REGRA_REMUN_CATEG_COMPATIVEL_TPLOTACAO` (texto integral).
- **Anexo I (Tabelas)**: **08** (classificação tributária), **09** (tipos de arquivo), **10** (tipos de lotação), **11** (categoria × classificação × lotação), **12** (lotação × classificação) e **22** (FPAS × classificação).
- **Leiautes**: o campo `tpLotacao` do S-1020 (validação «compatível com a classificação do S-1000, conforme Tabela 12»).
- **Esquemas XSD**: os pacotes de 14/12/2026 e 18/01/2027 são **idênticos** entre si; só `evtInfoEmpregador` (`indSiafi`) e `evtTabRubrica` (códigos de salário-paternidade) diferem do pacote de 01/12/2026, **como já constava** nos documentos 263 e 270.

## 3. S-1000: o que o MOS e o Anexo II dizem

| Item | O que diz | Efeito no documento 270 |
|---|---|---|
| 7.1 | Natureza da **administração pública federal** (101-5, 104-0, 107-4, 116-3, 134-1): `nrInsc` com **14 posições**; nos demais casos, 8 | **Já está** (conferência 11) |
| 7.2 | `cnpjEFR` obrigatório para natureza da administração pública | **Já está** (conferência 6) |
| 7.3 e 7.4 | Órgão público: **forma unificada** (um S-1000 e as unidades no S-1005, **mas cada CNPJ raiz ainda envia o seu S-1000**) ou **não unificada**. Na federal, vale também para CNPJ de mesma raiz | **Limite**: a regra «a raiz do CNPJ é a do participante da matriz» (RM2) vale para o S-1000; **o S-1005 do órgão público com unidade de outra raiz não foi conferido** (seção 7). A Mlegate é empresa privada: não bloqueia |
| 7.5 | Natureza da administração pública: `classTrib` só **80, 85 ou 99** (99 para direito privado, 80 para entidade beneficente, 85 para as demais) | **Nova conferência** (Q270-10) |
| 7.6 e 12.1 | `indOptRegEletron` só se `iniValid` for **anterior a 02/2026** | **Já está** (conferência 5) |
| 7.8 | Órgão federal com Siafi: **novo S-1000 com `iniValid` 01/01/2027** com `indSiafi` | **Já está** (conferência 12); a `REGRA_VALIDA_DT_FUTURA` explica por que só se envia a partir de 2027 |
| 11.1 | `dtTrans11096`: depois de 21/11/2005 e não futura | **Já está** (conferência 7) |
| 14 e 14.1 | A **Justiça do Trabalho** pode enviar o **primeiro S-1000 incompleto**; o empregador **altera** depois | **Q270-9** |
| `REGRA_VALIDA_EMPREGADOR` | Com CNPJ, **não pode ser empregador** quem tem natureza **119-8, 212-7, 228-3, 303-4, 310-7, 323-9, 324-7, 329-8, 402-2, 408-1, 409-0, 411-1 ou 412-0**; o CNPJ tem de existir na RFB | **Nova conferência** (a da natureza; a da RFB o ERP não faz): Q270-10 |
| `REGRA_INFO_EMP_VALIDA_CLASSTRIB_NATJURID` (a) e (b) | **70** só com `tpInsc` 1 e `nrInsc` **07752497**; **85** só com natureza do **grupo 1** (administração pública) | **Nova conferência**: Q270-10 |
| mesma regra (c) e (d) | Mudar a classificação (21 ⇄ 22, ou de pessoa jurídica) **só com as folhas abertas** no período todo | **Não é do importador** (o evento já foi aceito); **é do gerador**: se o ERP um dia gerar a alteração de classificação, tem de checar as folhas abertas. Fica anotado |
| `REGRA_INFO_EMP_PERIODO_CONFLITANTE` | Inclusão ou alteração **não pode** ter período conflitante com outro registro | **Confirma** a leitura de sobreposição = `empregador_divergente` (RM3) |
| `REGRA_TAB_PERMITE_EXCLUSAO` | A exclusão só vale se **nenhum evento anterior referir** o registro | **Confirma** «exclusão só avisa» (RM3): o ERP não sabe quais eventos referem |
| `REGRA_INFO_EMP_VALIDA_DTINICIAL` | `iniValid` não anterior ao início das atividades no CNPJ (RFB) | **Não é do ERP** (depende da base da RFB) |
| `REGRA_VALIDA_DT_FUTURA` | Evento de tabela **não pode** ter início ou fim de validade posterior à data de envio | **Nova conferência**, só aviso: Q270-10 |

**Sobre a natureza jurídica:** as conferências novas **só rodam se a natureza for conhecida** (do participante da matriz ou de `Cad_Empresa`, Q270-4/Q270-7); sem natureza, avisam e seguem, como as demais.

## 4. S-1005 e S-1010

**S-1005 (item 4.3 e gerais).** O MOS **confirma** o documento 267: RAT e FAP só com decisão (S-1070), processo de aprendiz e PCD **não** vem do S-1070, entidade educativa em `infoEntEduc`, e **o CNPJ do S-1000 tem de ser um dos estabelecimentos do S-1005** (item 1.4). **Nenhuma mudança.**

**S-1010.**

- **Item 21.3: a partir da apuração 01/2027 o eSocial deixa de apurar o PIS/Pasep sobre a folha.** O dicionário tem `Tributa_Folha_Pis_Pasep` (por versão do empregador) e `ID_Incidencia_Pis_Pasep` na rubrica (códigos 00, 11, 12, 91 e 92; documento 11, revisão 19). **O esquema não mudou** (o `codIncPisPasep` continua válido), então **a importação não muda**. **A pergunta é de negócio:** o PIS/Pasep sobre folha continua devido; **de que obrigação passa a vir** (a EFD-Contribuições, que o documento 44 desenha, ou outra)? **C377 (proposta ao contador, seção 6).**
- **Item 7.2: licença-maternidade.** Os motivos de afastamento **17, 35 e 43** (este, a prorrogação de 60 dias da Lei 15.156/2025, vigente desde **02/07/2025**, Tabela 18) têm códigos de incidência próprios. **O dicionário guarda o motivo de afastamento como domínio `motivo_afastamento_esocial` (revisão 19), mas não consegui conferir se a carga tem o valor 43 e as datas de vigência** (a carga está nos scripts, que não li neste passo). **É conferência minha** (seção 9), sem pergunta.
- **Itens 15 e 15.1 a 15.4: devolução de desconto** em rubrica **de mesma natureza e mesmo código de incidência** da rubrica do desconto (e retificação do evento original quando mexe em base de tributo). **É regra do motor da folha própria, não da importação.** Fica anotada para o desenho dos eventos do trabalhador (D-N744).
- **Itens 24 e 24.1: salário-paternidade.** O MOS diz que as orientações de incidência **só entram depois da regulamentação**. **Coincide** com o que o dicionário fez na revisão 19 (códigos 23, 24, 27 e 28 com a data mais restritiva, 14/12/2026, P-39). **Nada a mudar agora.**

## 5. S-1020: as Tabelas 12 e 22 fecham a lacuna do documento 265

**O que o documento 265 deixou aberto:** «qual `tpLotacao` cabe em cada classificação do S-1000 e o `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS` não são conferidos porque não li o manual». **Agora há o texto.**

- **O leiaute** diz do `tpLotacao`: **código válido na Tabela 10 e compatível com a classificação do S-1000, conforme a Tabela 12.** **A Tabela 12** tem **15 tipos de lotação × 18 classificações** (S ou N). Exemplos: **lotação 01 e 02** valem para todas **menos 21 e 22**; **03** (pessoa física tomadora) só para 01, 02, 03, 06, 80 e 99; **04** (pessoa jurídica tomadora) para 01, 02, 03, 06, 70, 80 e 99; **06 e 07** só para 99; **08** só para 09 (OGMO); **09** só para 10; **21 e 24** só para 21 e 22.
- **A regra `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS`:** o **FPAS** tem de ser compatível com a classificação (**Tabela 22**: 26 FPAS × 18 classificações; por exemplo, **FPAS 507 não vale para 80**; **639 só para 80**; **868 só para 21 e 22**); e **na lotação tipo 08 o FPAS é 680 e os terceiros 0131**.
- **A Tabela 11** (categoria × classificação × lotação) **não é do S-1020**: é o alerta da remuneração (`REGRA_REMUN_CATEG_COMPATIVEL_TPLOTACAO`, **só alerta**). **Fica para os eventos do trabalhador e a folha** (D-N744).
- **O MOS confirma o desenho de lotação do documento 265**: 2.1 (prestadora de cessão de mão de obra: lotação **01** da sede, **04** por tomador pessoa jurídica com o CNPJ do estabelecimento, **03** por tomador pessoa física com o CPF; mesmo FPAS e terceiros da prestadora), 4.1 (obra própria ou empreitada total: **uma lotação 01** serve para todas as obras de mesmos `codTercs`, como o documento 265 já faz), **4.2** (obra de terceiros em empreitada parcial: **uma lotação 02 por obra**, com o CNO e o `infoEmprParcial`; **a obra entra no S-1005 do contratante, não no da empreiteira**), 4.3 (proprietário da obra opcional; já com aviso, Q265-4), 1.6 (todos os declarantes informam FPAS e terceiros) e a lotação **90/91/92** (expatriado e acordo internacional: 91 com FPAS 590 e terceiros 0000).
- **Item 1.4.1 (regra nova de vigência):** **a partir da competência 05/2026**, a empresa que recolhia terceiros por **convênio** com as entidades (códigos **0067, 0071 ou 0075**) tem de criar **nova vigência** da lotação com início **2026-05**, com FPAS **507** (indústria) ou **833** (agroindústria) e terceiros **exclusivamente 0079** (a Tabela 04 dá 5,8%). **Item 1.5:** havendo vários estabelecimentos com o mesmo FPAS e terceiros, **não se cria uma lotação por estabelecimento** (o documento 265 já trabalha assim). **Consequência para a importação:** uma lotação com 0067, 0071 ou 0075 e vigência a partir de 05/2026 é o que o eSocial **deixou de aceitar**; **não sei se a regra de validação existe** (não está entre as regras do Anexo II que li), então proponho **aviso**, não barra (Q274-1).

**Proposta (Q274-1):** duas conferências novas no S-1020 (se aprovada, viram a **RL7** do documento 265): **(1)** tipo de lotação × classificação (Tabela 12) e **(2)** FPAS × classificação (Tabela 22), mais **tipo 08 = 680/0131**. A **classificação** vem da **versão do empregador** (`Cad_Rh_Empregador_Esocial`) **vigente no `iniValid` da lotação**; **sem versão do empregador, avisa e não confere** (o S-1000 se importa antes, mas pode não ter sido). **Como guardar as tabelas:** o dicionário **não tem** as matrizes (os domínios `tipo_lotacao_esocial` e `fpas_esocial` só têm os códigos): **proponho duas entidades de consulta com vigência** (uma linha por par permitido, **sem campo de texto livre**, carga das Tabelas 12 e 22) **em vez de fixar as matrizes no código**, porque o eSocial muda a Tabela 22 por nota técnica. Custo: **2 entidades e cerca de 10 campos**, e a carga: **124 pares permitidos na Tabela 12** (15 tipos) e **269 na Tabela 22** (26 FPAS), contados por script no texto do Anexo I. **A Tabela 04 (FPAS e terceiros) também tem vigência e muda por nota** (a de 05/2026, acima): **a carga atual dos domínios `fpas_esocial` e `codigo_terceiros_esocial` não foi conferida com ela** (o documento 265 já avisava); fica na seção 9.

## 6. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q270-8** (ampliada; documento 38, seção 1.56) | Evento com **`tpAmb` diferente de 1** (2 produção restrita, 7 validação, 8 teste, 9 desenvolvimento): **(a)** **barrar** nas cinco tabelas com `xml_fora_do_esquema`; **(b)** aceitar com aviso; **(c)** ignorar | **(a)**, como já recomendado; os valores **7, 8 e 9** são de uso interno do eSocial e **nunca** são o evento real |
| **Q270-9** (documento 270) | **Alteração de S-1000 quando o ERP não tem versão do empregador** (MOS S-1000, 14.1; e também a empresa que entra no ERP já com histórico no eSocial). **(a)** **aceitar** a alteração como **primeira versão**, com aviso «inclusão não importada (envio pela Justiça do Trabalho ou histórico anterior ao ERP)»; **(b)** manter a regra atual (`empregador_nao_cadastrado`, barra) | **(a).** A empresa que **migra para o ERP** só tem alterações para mandar; barrar obriga a importar um evento de inclusão que ela talvez nem tenha. Custo: a versão nasce sem evento de inclusão anterior (o `Mov_Esocial_Evento` do RM7 é o da alteração). **Leitura minha** do caso de migração |
| **Q270-10** (documento 270) | **Conferências novas do S-1000** (seção 3): **(1)** natureza **não pode ser empregador** (13 códigos); **(2)** `classTrib` **70** só com CNPJ raiz **07752497**; **(3)** `classTrib` **85** só com natureza do grupo 1; **(4)** natureza do grupo 1: `classTrib` só **80, 85 ou 99**; **(5)** validade (início ou fim) **posterior à data da importação** = **aviso**. **Barrar** (1) a (4) com `xml_fora_do_esquema` | **Aprovar.** O eSocial **recusa** esses eventos; a importação só repete a regra. Sem valor novo de enumeração e sem campo. Viram a **RM11** do documento 270 |
| **Q274-1** (documento 274, seção 5) | **Tabelas 12 e 22 no S-1020:** conferir tipo de lotação × classificação e FPAS × classificação (e tipo 08 = 680/0131), **barrando** com `xml_fora_do_esquema` (sem versão do empregador: aviso); **aviso** para terceiros 0067, 0071 ou 0075 com vigência de 05/2026 em diante (MOS 1.4.1). **Guardar as matrizes em duas entidades de consulta com vigência**, não no código | **Aprovar.** Custo e razão na seção 5. **Se aprovada, entra no próximo «consolidar»** (2 entidades, cerca de 10 campos) |

**Ao contador (C377, proposta; não escrita no documento 188):** *«O MOS do eSocial S-1.3 (item 21.3 do S-1010) diz que a partir da apuração 01/2027 o eSocial deixa de apurar o PIS/Pasep sobre a folha de pagamento. Esse PIS/Pasep (entidades sem fins lucrativos, entre outras) continua devido? Em que obrigação ele passa a ser apurado e declarado a partir de 01/2027 (EFD-Contribuições, DCTFWeb ou outra)? A Mlegate é contribuinte do PIS/Pasep sobre a folha?»*

## 7. Limites e pontos a conferir

- **S-1005 do órgão público na forma unificada** (unidades de outra raiz de CNPJ): **não conferi** como o documento 267 trata; **não bloqueia** (a Mlegate é privada).
- **MOS 12 com marcações:** usei como conferência; **não comparei as marcações** uma a uma com o consolidado da NO 13.
- **S-1000, item 7.3/7.4, 12 (dispensa de DCTFWeb):** a lista do item 12 do Capítulo I **não foi lida**.
- **S-1010, item 7.2:** li o quadro dos motivos 17, 35 e 43 só no começo; **os códigos de incidência de cada linha não foram comparados** com os do dicionário.
- **Item 1.4.1 do S-1020:** não sei se há regra de validação que recuse 0067, 0071 e 0075 a partir de 05/2026 (por isso só aviso).

## 8. Código aberto

Os dois pacotes (`sped-esocial` e `esociallib`) **estão aqui, descompactados, e eu não li o código**. **Não vou citar nada deles como regra**: a fonte de regra do ERP é o manual, o leiaute e o esquema. **Se quiser**, eu abro os construtores dos eventos S-1000 a S-1070 e **comparo** com as conferências do ERP, **em passo próprio** (serve como segunda opinião, não como fonte).

## 9. O que fica comigo (sem pergunta)

1. **Conferir o motivo 43** (e as datas de vigência da Tabela 18) na carga de `motivo_afastamento_esocial`.
2. **Conferir a carga de `fpas_esocial` e `codigo_terceiros_esocial` com a Tabela 04** (0079 e a mudança de 05/2026).
3. **Registrar a regra de devolução de desconto** (MOS 15.1 a 15.4) para o desenho do motor da folha própria.
4. **Regenerar o DDL e a auditoria** (o gerador foi perdido desde a revisão 66; continua declarado).

## 10. Decisões

- **D-N749 (04/12/2026): MOS S-1.3 (NO 13/2026), Leiautes da NT 08/2026 e Anexos I e II.** Alberto mandou o manual, os leiautes, as tabelas, as regras, os esquemas e o código aberto («segue manual e parte de códigos abertos do eSocial»). **Leitura minha:** quer o que mudou para o desenho das tabelas. **Resultado:** o MOS **confirma** os documentos 263, 265, 267 e 270; o **Anexo II e as Tabelas 12 e 22** trazem **conferências novas** (Q270-10, Q274-1); `tpAmb` tem **cinco valores** (Q270-8 ampliada); **alteração como primeira versão** (Q270-9); **PIS/Pasep sobre folha deixa de ser apurado pelo eSocial em 01/2027** (C377, proposta). **Código aberto não lido.** **Nada aplicado** (revisão 67).

## 11. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

Próximos números: D-N750, contador C378 (a C377 está proposta na seção 6), documento 275, RM12 e Q270-11 (documento 270), seções do doc 38 a partir de 1.58 (a 1.57 tem a Q270-9, a Q270-10 e a Q274-1).

*Q274-1 aprovada em 07/12/2026 (D-N777; documento 288): conferências das Tabelas 12 e 22 no S-1020 (RL7), com duas entidades de consulta com vigência (cerca de 10 campos). **Aplicada na revisão 72 (07/12/2026; documento 290, D-N786):** as duas entidades `Cad_Rh_Lotacao_Classificacao_Permitida` (Tabela 12) e `Cad_Rh_Fpas_Classificacao_Permitida` (Tabela 22), 6 campos cada, com vigência, na Folha & RH (seção 36), e dois parâmetros (`esocial_terceiros_convenio_encerrado` e `esocial_lotacao_08_fpas_terceiros`). **A carga dos 124 e 269 pares ainda não entrou.***

# Origem: documento 275

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026.*

## Códigos abertos do eSocial (`sped-esocial` e `esociallib`): novidades e pontos de atenção — Documento 275

*Você pediu para **ler os códigos abertos** e ver **se há novidade e algo a que devemos nos atentar**. **Li os dois pacotes**: o `esociallib` (Python, KMEE/erpbrasil, versão 0.1.3, MIT) e o `sped-esocial` (PHP, nfephp-org). **A conclusão curta:** as duas bibliotecas **não trazem regra nova** (são geradoras de XML, validadoras e transmissoras, **e os esquemas delas estão atrás dos oficiais que você mandou**); **mas a comparação com os esquemas oficiais mostrou lacunas reais no dicionário** (seção 3, a mais urgente: **tipos de jornada 13 a 19, com regra que passa a valer em 16/12/2026**) e **duas novidades de comunicação** (seção 4). **Nada foi aplicado ao dicionário** (revisão 67: 1.289 entidades, 15.169 campos, 3.846 referências). **Perguntas novas: Q275-1 e Q275-2.***

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 68 (04/12/2026; documento 278; D-N762): tudo o que este documento deixou como «nada aplicado» e foi aprovado (Q275-1, Q275-2 e a regra D-N752) entrou no dicionário: tipos de jornada 13 a 19 e tempo parcial como domínios com vigência, datas e listas citando parâmetro, histórico e ambiente do eSocial.*

*Versão 2 (04/12/2026): **as duas perguntas foram respondidas.** **Q275-1: aprovada, e você fixou a regra de que tudo que tem validade é parâmetro com vigência** (D-N752): **os tipos de jornada 13 a 19 entram como domínio com vigência, e as datas e limites saem do texto das regras** (documento 276, seção 5). **Q275-2: você pediu para conferir se o assinador é o mesmo e deixá-lo num lugar único** (D-N753): **o certificado já é único; o assinador passa a serviço único com perfis** (documento 276, seção 6); **a leitura do histórico fica na opção (b)**. **Nada aplicado.***

## 1. Resumo

1. **Os dois códigos são geradores, não fonte de regra.** O `esociallib` monta o XML a partir de um dicionário Python (`builders/s_XXXX.py`, 37 eventos), valida contra o XSD, e delega assinatura e transmissão a outras bibliotecas; o `sped-esocial` faz o mesmo em PHP (fábricas por evento, assinatura e envio SOAP). **Nenhum dos dois traz o texto das regras do manual.**
2. **Os esquemas deles estão defasados.** Os XSD do `sped-esocial` (pasta S-1.3) **batem com o pacote de 01/12/2026 nas tabelas** (S-1000, S-1005, S-1020 e S-1070 idênticos; S-1010 com 2 linhas de diferença) **e perdem para os pacotes de 14/12/2026 e 18/01/2027**: o `tipos.xsd` deles **tem 314 linhas de diferença**, todas de novidade que **só existe no oficial**. **Não usar os pacotes abertos como fonte de esquema ou de regra.**
3. **Lacunas reais no dicionário, achadas por essa comparação (seção 3):** **tipo de jornada** (códigos **13 a 19** e a regra de **16/12/2026**), **origem do reembolso do plano de saúde** (valor **3**), **mudança de CPF no desligamento** (`indCPFDesvinc`) e **data mínima 1890**.
4. **Novidade 1:** o eSocial tem **serviço de consulta e de download de eventos já transmitidos** (comunicação v1.5.0), por identificador e por recibo (seção 4.1). **Nenhum documento fala disso.**
5. **Novidade 2 (de atenção):** **as duas bibliotecas discordam sobre o algoritmo da assinatura** (SHA-1 e SHA-256) (seção 4.2).
6. **As tabelas CSV do `esociallib` batem com o Anexo I da NT 08** (conferi as Tabelas 12 e 22), **com a vigência incluída** (seção 5).

## 2. O que li

- **`esociallib` (Python):** `README.md`, `common_mixin.py`, `validators.py`, `transmissao.py`, `utils/id_generator.py`, o builder do S-1000 (`builders/s_1000.py`) e a lista dos demais builders, e as **tabelas oficiais em CSV** (`tabelas/`, 60 arquivos, incluindo as Tabelas 04, 08, 10, 11 e 24 da numeração antiga). **Não li** os builders dos outros 36 eventos linha a linha.
- **`sped-esocial` (PHP):** `README.md`, `EVENTOS_S_1_3.md`, `CHANGELOG.md`, `src/Tools.php` e `src/Common/Tools.php` (grupos de lote, limite de 50, assinatura), `src/Common/Factory.php` (assinatura), a pasta `schemes/v_S_01_03_00` e a pasta `schemes/comunicacao` (cinco versões do protocolo de comunicação). **Não li** os 63 arquivos de fábrica de evento.
- **Comparação:** os esquemas das duas bibliotecas contra os três pacotes oficiais S-1.3 que você mandou (01/12/2026, 14/12/2026 e 18/01/2027), arquivo a arquivo (`diff`) e, no `tipos.xsd`, tipo a tipo.

## 3. Lacunas do dicionário que a comparação mostrou

**Como achei:** o `tipos.xsd` oficial tem texto e valores que o dos pacotes abertos não tem. Conferi cada um contra o **documento 11** (Folha & RH, revisão 67).

| # | O que o esquema oficial diz | O que o dicionário tem | Prazo |
|---|---|---|---|
| 1 | **`tpJornada` com sete valores novos, 13 a 19** (por exemplo: 13 «um DSR sempre no domingo e o outro em dia fixo»; 14 «um DSR no domingo e o outro variável»; 15 «dois DSR variáveis, com coincidência periódica com o domingo»; 16 «dois DSR fixos distintos do domingo, com folga extra periódica no domingo»; 17 «dois DSR variáveis, nunca no domingo»; 18 «dois DSR fixos, nunca no domingo»; 19 «regime compensatório diferente do 5x2, previsto em convenção, acordo ou portaria, com média mínima de duas folgas semanais»). **Antes de 01/12/2026 os códigos 13 a 19 não podem ser informados. A partir de 16/12/2026 só valem 2, 7, 9 e 13 a 19** (os códigos **3, 4, 5 e 6 deixam de valer**). A data de referência no S-2200 é a **maior entre admissão, transferência (sucessão ou domínio) e mudança de CPF**; no S-2206, a **data da alteração** | `Tipo_Jornada` tem **só 2 a 7 e 9** (documento 11, entidade do horário contratual). **A regra de 23/11/2026 (tempo parcial) já está**; **esta, não**. A data de referência do documento 11 não cita a mudança de CPF | **01/12/2026 (já vale) e 16/12/2026 (12 dias)** |
| 2 | **`indOrgReemb` (S-1210 e S-5012, origem do reembolso)** com o valor **3**: «ressarcimento pelo empregador de despesas com plano de saúde do trabalhador» | **Não achei o campo no documento 11** (não procurei nos outros) | A conferir |
| 3 | **`indCPFDesvinc` (S-2299), valor 9**: «CPF novo não possui CPFs vinculados na base da RFB»; obrigatório e exclusivo nesse caso | **Não achei** no documento 11 | A conferir |
| 4 | **Data mínima 1890-01-01** para `dtAdm`, `dtExercicio`, `dtInicio`, `dtDeslig` e `dtTerm` | Não achei a regra | Baixa |
| 5 | **CPF de dependente:** não podem ser informados os números formados por um só algarismo (11111111111 etc.) nem **00000000191**; e o CPF é **validado na base da RFB**, exceto em evento extemporâneo | Não conferi | Para o desenho dos eventos do trabalhador |

**Sobre o item 1 (o que importa para a Mlegate):** o esquema **não diz a razão** da mudança (não li a norma, e **não vou supor**). **O efeito prático é:** **depois de 16/12/2026, uma admissão ou uma alteração de contrato com jornada de tipo 3, 4, 5 ou 6 é recusada**, e o RH precisa **escolher entre os códigos novos** o que corresponde a cada escala da Mlegate. **Contratos já em vigor com jornada 3 a 6** só são afetados quando houver **S-2206 novo** (o esquema fala da data da alteração). **Este último ponto é leitura minha do texto do esquema**, não conferi com o manual dos eventos do trabalhador (os itens do S-2200 e S-2206 do MOS **ainda não li**).

**Como entraria no dicionário (Q275-1):** **7 valores novos** em `Tipo_Jornada` (e na jornada do S-2206, mesma enumeração), **sem campo nem entidade novos**, e **duas regras datadas no motor de regras** (a data de cada uma é parâmetro, como já é a de 23/11/2026): **(a)** antes de 01/12/2026, 13 a 19 proibidos; **(b)** a partir de 16/12/2026, só 2, 7, 9 e 13 a 19. **Mais um ajuste de texto:** a data de referência do S-2200 passa a incluir a **mudança de CPF**.

## 4. Novidades que não estão em nenhum documento

### 4.1 Consultar e baixar do eSocial os eventos já transmitidos

A pasta `schemes/comunicacao/v1_5_0` do `sped-esocial` traz, **além do envio e da consulta de lote** (v1.1), **sete esquemas novos (e dois WSDL)**:

- **Consulta de identificadores de eventos** (três: **de empregador, de tabela e de trabalhador**): devolve **os identificadores (Id) dos eventos** já recebidos. A consulta de **tabela** aceita filtro por **tipo de evento**, **chave** (campo=valor) e **intervalo de datas**.
- **Solicitação de download** (**por Id** de evento, vários por pedido, ou **por número de recibo**): devolve **o XML do evento**, com o Id e o recibo.

**Por que importa:** hoje o desenho (documentos 263 a 270) **parte de um arquivo que o usuário traz**. **Esses serviços permitiriam ao ERP buscar sozinho o histórico de tabelas e de eventos do empregador** (por exemplo, na implantação de uma empresa que já está no eSocial), **alimentando o mesmo importador** (que já valida, mostra ocorrências e pede confirmação). **Limites:** exige **certificado digital do empregador** no ERP e **a transmissão com assinatura**, que **nenhum documento desenha**; **e eu só vi os esquemas**, **não o manual do desenvolvedor** (não sei limites de quantidade, prazo de retenção, nem se a versão 1.5.0 já está em produção). **Nada disso é urgente**; **Q275-2** pergunta se você quer o desenho.

### 4.2 As duas bibliotecas discordam sobre a assinatura

O `esociallib` diz que o eSocial **exige RSA-SHA1** (citando o Manual do Desenvolvedor v1.15). O `sped-esocial` assina com **SHA-256** (`OPENSSL_ALGO_SHA256`). **Não sei qual está certo para o S-1.3 e não vou decidir pelo código de terceiros.** **Quando o ERP for transmitir** (desenho que ainda não existe), **o manual do desenvolvedor atual decide**. **Fica como pendência, sem pergunta.**

### 4.3 Lote: 50 eventos e três grupos

As duas bibliotecas limitam o lote a **50 eventos** e exigem **um grupo por lote** (**1 eventos iniciais** = S-1000, S-1005, S-1010, S-1020 e S-1070; **2 não periódicos**; **3 periódicos**). **Consequência para a importação:** um arquivo de lote **real** de tabelas **pode misturar S-1000, S-1005, S-1010, S-1020 e S-1070**; o **documento 265 (Q265-5, D-N729) decidiu recusar lote misto** com a mensagem «importe o S-1010 em outro arquivo». **Está de acordo com o que você aprovou**; **só anoto que o arquivo real do grupo 1 costuma ser misto**, e o usuário terá de **dividir**. **Se isso atrapalhar na prática, digo como abrir a exceção, a seu pedido** (sem pergunta agora).

## 5. Tabelas de referência do `esociallib`

- O `esociallib` traz **as tabelas oficiais em CSV, com vigência** (`DtInicio`, `DtFim`), baixadas do portal do eSocial (`frontend.esocial.gov.br`). **Conferi duas contra o Anexo I da NT 08:** a **compatibilidade tipo de lotação × classificação (Tabela 12)** e a **de FPAS × classificação (Tabela 22; numeração antiga: 24)**. **Bateram em todos os pares**; **a única diferença é a classificação 08** (consórcio simplificado de produtores rurais), **que o CSV mantém com `DtFim` 31/12/2020** e o PDF **não lista**.
- **Para a Q274-1 (documento 274):** isso mostra que **existe fonte em formato de máquina, com vigência, para a Carga** das duas entidades de consulta propostas. **Não baixei nada do portal** (não fiz acesso), **e a cópia do `esociallib` é um retrato antigo**: **para a carga, vale refazer a partir da NT vigente**, não copiar a cópia.
- **A tabela de classificação tributária** do CSV traz também o **tipo de inscrição de cada classificação** (21 e 22 só CPF; as demais CNPJ): **é a conferência `tpInsc` × `classTrib` que o documento 270 já faz** (classificações 21 e 22 = pessoa física), **agora com fonte**.

## 6. Outras observações do código

1. **O builder do S-1000 do `esociallib` sempre grava `indOptRegEletron` (padrão 0).** **O esquema oficial proíbe esse campo a partir de 02/2026**: o que a biblioteca gera é **recusado** nos eventos novos. **Confirma a importância da conferência 5 do documento 270.** **O mesmo builder não cobre `dadosIsencao`, `infoOrgInternacional` nem `softwareHouse`**: é **incompleto**.
2. **O `Id` do evento carrega data e hora de geração** (`ID` + tipo de inscrição + 14 posições + `AAAAMMDDHHMMSS` + sequencial de 5; o esquema oficial aceita **letras nas 12 primeiras posições do CNPJ**). **Duas consequências:** **(a)** a conferência de **validade futura** (Q270-10, item 5; `REGRA_VALIDA_DT_FUTURA`) **pode usar a data do Id** (o dia em que o evento foi gerado) **em vez da data da importação** — **mais exata**; **(b)** **o CNPJ alfanumérico aparece em todo o esquema** (`[A-Z0-9]{12}\d{2}`, ou raiz de 8 posições `[A-Z0-9]{8}`): **a comparação «raiz do evento = raiz do participante da matriz» (RM2) e o cálculo do dígito verificador têm de aceitar letras**. **O dicionário já tratou o CNPJ alfanumérico na NF-e (NT 2026.004, documento 163)**; **não conferi que o campo de inscrição do lote e do evento do eSocial aceita letras**. **Regra fixada por você em 04/12/2026 (D-N751): o CNPJ sempre aceita letras**; a conferência do campo de inscrição do eSocial é minha (seção 8).
3. **Licença:** `esociallib` é **MIT**; `sped-esocial` é **LGPL/GPL/MIT** (três licenças). **O ERP não copia código deles** (a fonte de regra é o manual, o leiaute e o esquema): **se um dia quiser reaproveitar trecho, a licença se confere antes**.

## 7. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q275-1 — RESPONDIDA em 04/12/2026 (D-N752; documento 276, seção 5)** | **Tipo de jornada 13 a 19 e a regra de 16/12/2026** (seção 3, item 1): incluir **7 valores** em `Tipo_Jornada`, **as duas regras datadas** (proibir 13 a 19 antes de 01/12/2026; a partir de 16/12/2026, só 2, 7, 9 e 13 a 19) e a **mudança de CPF** na data de referência. **Sem campo nem entidade novos** | **Aprovar**, para o **próximo «consolidar»**: **a regra vale em 12 dias** e o motor de regras do documento 11 **não** a tem. Dicionário: **só valores de enumeração** (a contagem de entidades e campos **não muda**) |
| **Q275-2 — RESPONDIDA em 04/12/2026 (D-N753; documento 276, seção 6)** | **Desenho da leitura do histórico pelo webservice** (consulta de identificadores e download de eventos, seção 4.1), **alimentando o importador dos documentos 263 a 270**. **(a)** abrir o desenho **agora**; **(b)** **depois** do desenho da transmissão e do certificado; **(c)** não abrir | **(b).** Depende de **certificado e assinatura**, que ainda não estão desenhados, e eu **só vi os esquemas**. **Pedido que não bloqueia:** o **Manual de Orientação do Desenvolvedor (MOD)** atual |

**Pergunta ao RH respondida (04/12/2026, D-N755):** **toda jornada tem vigência de início e fim, então a troca dos tipos 3 a 6 pelos 13 a 19 é nova versão do horário contratual** (documento 276, seção 5, item 5). **Não há mais pergunta às áreas.**

## 8. O que fica comigo (sem pergunta)

1. **Conferir `indOrgReemb`, `indCPFDesvinc` e a data mínima de 1890** no documento 11 e nos outros documentos de folha, e trazer o que faltar **junto com o desenho dos eventos do trabalhador** (D-N744; **MOS dos itens do S-2200, S-2205 e S-2206 ainda não lido**).
2. **Cumprir a D-N751 (CNPJ sempre aceita letras):** conferir que o campo de inscrição do lote e do evento do eSocial aceita letras e que o dígito verificador é calculado com letras (documentos 263 a 270 e 274).
3. **Refinar a Q270-10, item 5** (validade futura pela data do `Id`): **entra no texto do documento 270 (versão 7)** só se você aprovar a Q270-10.
4. **Pendências já abertas:** motivo 43 e carga de FPAS e terceiros (documento 274, seção 9); **regenerar o DDL e a auditoria** (o gerador foi perdido desde a revisão 66; declarado).

## 9. Decisões

- **Versão 2 (04/12/2026): D-N752 e D-N753** (respostas à Q275-1 e à Q275-2): **tudo que tem validade é parâmetro com vigência** e **assinatura digital num lugar único**. **Texto completo no documento 14 e no documento 276.**
- **D-N750 (04/12/2026): leitura dos códigos abertos do eSocial (`sped-esocial` e `esociallib`; documento 275).** Alberto pediu para ler os códigos abertos e ver novidades e pontos de atenção. **Resultado:** os códigos **não trazem regra**; os esquemas deles estão **atrás dos oficiais**; **a comparação mostrou lacunas no dicionário** (**tipos de jornada 13 a 19 e a regra de 16/12/2026: Q275-1**; reembolso de plano de saúde, mudança de CPF no desligamento e data mínima: a conferir); **novidade:** consulta e download de eventos já transmitidos pelo webservice (**Q275-2**); **atenção:** as bibliotecas discordam sobre a assinatura (SHA-1 ou SHA-256; decide o manual do desenvolvedor); as tabelas CSV do `esociallib` **batem** com o Anexo I da NT 08; o `Id` do evento traz a data de geração. **Nada aplicado** (revisão 67).

## 10. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

## 11. Fontes e limites

- **Os dois pacotes** (cópias que você enviou; não verifiquei a data nem a versão no GitHub). **Li** o que a seção 2 lista; **não rodei** nenhum código.
- **A comparação de esquemas** é **mecânica** (`diff` e leitura dos tipos); **a leitura do efeito sobre a Mlegate (seção 3) é minha**.
- **Não li o Manual de Orientação do Desenvolvedor**: o que digo da transmissão (50 eventos, grupos, assinatura, serviços de consulta e download) **vem dos códigos e dos esquemas**, **não do manual**.
- **Não acessei** o portal do eSocial: **as tabelas CSV são as do pacote**.

Próximos números: D-N756, contador C378 (a C377 está proposta no documento 274), documento 277, seções do doc 38 a partir de 1.58 (sem pergunta aberta de Alberto nos documentos 275 e 276), RM12 e Q270-11 (documento 270), Q274-2 (documento 274).

# Origem: documento 277

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026.*

## Os manuais novos do eSocial e a EC 141/2026: assinador, jornada, histórico e lacunas — Documento 277

*Você enviou o **MOS consolidado** (até a NO 12 e a NO 11 retificada), o **Manual do Usuário Web Geral**, a **Nota Técnica 07/2026 revisada**, o **Manual de Orientação do Desenvolvedor v1.16**, o **Pacote de Comunicação v1.6 e v1.6-Alfa**, as **Mensagens do Sistema v2.5** e a **lista de entes federados**. **Li tudo contra o dicionário (revisão 67).** **O documento faz cinco coisas:** (1) **corrige um erro meu no D-N755** (jornada); (2) **fecha a carga dos perfis do assinador** (o manual traz o algoritmo) e **refina o serviço de assinatura** (procuração por perfil); (3) **traz o que a EC 141/2026 muda** no dicionário; (4) **desenha a leitura do histórico do eSocial** (a Q275-2, opção b); (5) **lista as lacunas do dicionário** que a leitura achou. **Nada entra no dicionário antes do seu «consolidar».**

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 68 (04/12/2026; documento 278; D-N762): as seis perguntas aprovadas (D-N761), o ambiente de envio (D-N759), a perda do DSR pelo RH (D-N760), o histórico do eSocial (D-N759), o assinador e a procuração por perfil e as lacunas L2, L3, L4, L7 e L8. **Ficaram de fora:** L1 (o domínio `origem_reembolso_saude` entrou, os campos do S-1210 não), L5 (a lista de naturezas da MS0646 difere da do documento 270) e L6 (a regra do `nrInsc` em minúscula não foi escrita). Onde este documento diz «nada aplicado», leia-se o estado anterior à revisão 68.*

*Versão 5 (04/12/2026): **você respondeu «Q277-1 a 7 seguir com recomendação»** (D-N761): **aprovadas todas as perguntas do documento, Q277-1 a Q277-6, com a recomendação de cada uma** (**não existe Q277-7**; li como o conjunto inteiro). **Nenhuma pergunta bloqueante resta no 277.** **Ficam só os três pedidos que não bloqueiam** (A1 ou A3, certificado próprio ou procurador, data exata do prazo da EC 141). **Entra no próximo «consolidar»; nada aplicado até lá.***

*Versão 4 (04/12/2026): **você respondeu a Q277-3: o envio e a consulta têm de aceitar o ambiente de teste (Produção Restrita) e o oficial, com o oficial como padrão** (D-N759; seção 5.3). **Corrigi duas citações minhas** (a entidade `Cad_Esocial_Canal` não existe; a procuração já tem entidade, `Cad_Procuracao`; seções 4.2 e 4.3). **Nova Q277-6** (Q270-8). **Você disse também que quem decide a perda do DSR é o RH** (D-N760; seção 3.5, item 7): **o ERP sugere e o RH confirma; quantos DSR se perdem vira parâmetro do RH.** **Nada aplicado.***

*Versão 3 (04/12/2026): **você disse que as quantidades de faltas e de atrasos que fazem perder o DSR também são parâmetro, porque empresas do ramo público têm regra de quantas faltas são abonadas sem comprovação** (D-N758; seção 3.5). **Nova Q277-5.** **Nada aplicado.***

*Versão 2 (04/12/2026): **você respondeu a parte (b) da Q277-2: o divisor de horas é parâmetro com vigência, e alguns cargos mantêm 44 horas** (D-N757; seção 3.4). **Nova Q277-4** (cargo como nível do parâmetro). **Nada aplicado.***

*Versão 1 (04/12/2026). **Três perguntas, todas com recomendação (Q277-1 a Q277-3), nenhuma bloqueia.***

## 1. Resumo

1. **Errei no D-N755.** **Eu disse que, com a vigência de cada jornada, o código 3 a 6 “termina em 15/12/2026” e a versão nova com 13 a 19 “começa em 16/12/2026”.** **O MOS diz outra coisa**: **o que vale é a data de admissão (S-2200) ou a data da alteração (S-2206).** **Contrato existente continua com 3 a 6**; **só muda quando houver alteração a partir de 16/12/2026.** **A única obrigação de S-2206 é para quem foi admitido de 01 a 15/12/2026 usando 3 a 6 (prazo 15/01/2027).** **O aviso de fim de vigência que propus fica errado e sai** (seção 2).
2. **O algoritmo do eSocial está decidido, e as duas bibliotecas abertas não valem como fonte:** **XML Digital Signature enveloped, RSA com SHA-256, digest SHA-256, canonicalização C14N 1.0, só o certificado do assinante dentro da assinatura (EndCertOnly), certificado ICP-Brasil série A, tipo A1 ou A3** (Manual do Desenvolvedor v1.16, seção 6.7; vigora desde a v1.2, de 2017). **A carga do perfil `esocial_evento` deixa de ser provisória** (seção 4).
3. **A assinatura tem dois atores, e o desenho precisa separar:** **o certificado de transmissão** (TLS mútuo; e-CPF ou e-CNPJ) **e o certificado de assinatura do evento** (do declarante ou de um **procurador com perfil de procuração**, 9 perfis). **O eSocial devolve o erro 411 e a mensagem MS0154 quando o assinante não tem o perfil.** **O ERP deve conferir antes de enviar** (seção 4.3).
4. **EC 141/2026 (texto oficial do Planalto lido):** **40 horas semanais** (transição: **42 horas** após 2 meses; **40 horas** 1 ano depois), **2 dias de repouso** (após 2 meses), **sem redução de salário**, e o **art. 8º** exclui da regra de duração do trabalho e do controle de jornada quem tem **diploma superior e ganha 2,5 vezes o teto do RGPS ou mais**. **O MOS manda esse empregado usar `tpRegJor` = 3** (seção 3).
5. **O histórico do eSocial pode ser lido por webservice** (consulta de identificadores + download, **10 acessos por dia, 50 eventos por resposta, proibido nos dias 1 a 7**) **e pela tela web** (ZIP, **36 pedidos por dia, 185 dias, 200 mil eventos**). **O Manual Web de 2023 diz que o webservice não existe; o Manual do Desenvolvedor de 08/2026 mostra que existe.** **Vale o mais novo** (seção 5). **Todo envio e toda consulta aceitam o ambiente de teste e o oficial; o oficial é o padrão** (seção 5.3).
6. **Lacunas do dicionário:** **reembolso de despesa de saúde** (`infoReembMed`, `indOrgReemb`), **mudança de CPF no desligamento** (motivo 36, `novoCPF`, `indCPFDesvinc`), **regime de jornada** (`tpRegJor`; só dá para derivar com o campo existente) e **a regra de jornada só para `tpRegJor` = 1** (seção 6).

## 2. Correção do D-N755: o que o MOS realmente diz da jornada

**Fonte:** MOS S-1.3 (NO 13), S-2200 itens 10.4, 10.10 a 10.12; S-2206 item 1.6.

| Situação | O que o MOS manda | Código de jornada |
|---|---|---|
| **Admissão até 30/11/2026** | Itens 10.4 e 10.6 | **2, 3, 4, 5, 6, 7 ou 9** |
| **Admissão de 01/12 a 15/12/2026** | **Opcional**: o conjunto antigo (2, 3, 4, 5, 6, 7, 9) **ou** o novo (2, 7, 9, 13 a 19) | **Os dois conjuntos valem** |
| **Admissão a partir de 16/12/2026** | Itens 10.10 e 10.11 | **2, 7, 9, 13, 14, 15, 16, 17, 18 ou 19** |
| **Alteração (S-2206) antes de 16/12/2026** | Itens 10.4 e 10.6 | **Conjunto antigo** |
| **Alteração (S-2206) a partir de 16/12/2026** | Itens 10.10 e 10.11 | **Conjunto novo** (facultativo de 01 a 15/12) |
| **Admitido de 01 a 15/12/2026 com código 3, 4, 5 ou 6** | **S-2206 para retratar a mudança para 2 DSR em 16/12/2026, prazo 15/01/2027** | — |

**O que isto corrige.**

1. **A vigência do valor do domínio é comparada com a data do ato que grava a linha** (admissão no S-2200, alteração no S-2206), **e não com a data de hoje.** **Uma linha do horário contratual que usa o código 3 a 6 e foi gravada antes de 16/12/2026 continua válida depois de 16/12/2026.** **Ela só é substituída quando houver uma alteração de jornada com data de efeito a partir de 16/12/2026** (aí a linha nova usa 13 a 19) **ou quando a regra do último item da tabela se aplica.**
2. **O “aviso de fim de vigência de valor de domínio” (`aviso_fim_vigencia_dominio_dias`) que propus no D-N755 sai.** **Ele alertaria sobre contratos que não têm obrigação nenhuma.**
3. **No lugar dele entra uma regra específica**, **que vira ocorrência (não bloqueio):** *“contrato admitido de 01/12 a 15/12/2026 com código de jornada 3 a 6 e sem S-2206 de mudança para 2 DSR até a data-limite”*. **A data-limite (15/01/2027) é parâmetro** (`esocial_s2206_transicao_jornada_prazo`, tipo data, fonte MOS S-2200 item 10.12, situação validado). **A regra tem vigência** (some depois do prazo).
4. **A parte do D-N755 que continua certa:** **o horário contratual (`Cad_Vinculo_Horario_Contratual`), a escala (`Cad_Rh_Escala`) e o turno (`Cad_Rh_Turno`) têm vigência de início e fim sem sobreposição**, e **o S-2206 abre uma linha nova do horário.** **Nenhum mapeamento manual de escala é necessário**, **e a pergunta ao RH sobre escalas continua fora.**
5. **Mudança de significado do `qtdHrsSem` (regra nova que o dicionário precisa conhecer).** **Até 15/12/2026** é a **média de horas normais trabalhadas** (item 10.9); **de 16/12/2026 em diante (admissão e alteração)** é **a quantidade de horas semanais a que o empregado é obrigado a trabalhar** (item 10.10). **O campo é o mesmo; a leitura muda por vigência.** **Entra como regra do Motor com vigência**, **sem número ou data no texto.**
6. **O `dscJorn` pode ter texto padrão a partir de 16/12/2026** (art. 18 da Portaria 2041/2026): **o ERP grava o texto padrão como parâmetro** (`esocial_dscjorn_texto_padrao_transicao`, tipo texto: «Horário de trabalho durante período de transição - EC 141/2026»), **e o horário detalhado continua no ERP** (`Cad_Vinculo_Horario_Contratual`).
7. **Tempo parcial:** **o `tmpParc` e os limites (25, 30, 26) do D-N752 ficam como estão** (NT 07/2026, vigência a partir de 23/11/2026).

*Reconheço o erro: eu li o item 10.4 e o item 10.12 do MOS só depois de registrar o D-N755. Por isso o D-N756 (seção 9) refaz o registro.*

## 3. EC 141/2026: o que muda no dicionário

**Fonte:** texto oficial no Planalto (EC 141, de 16/10/2026) e MOS (S-2200 item 10.10, citando a Portaria 2041/2026). *Esta seção é leitura técnica; **não é parecer jurídico**.*

### 3.1 O que a Emenda diz (números e datas que viram parâmetro)

| O quê | Regra | Parâmetro com vigência |
|---|---|---|
| **Duração semanal normal** | **44 horas** até a transição; **42 horas** quando decorridos **2 meses da publicação** (art. 6º, I); **40 horas** quando decorrido **1 ano depois** disso (art. 6º, II) | `jornada_semanal_maxima_horas`: **44** até 15/12/2026; **42** de 16/12/2026 a 15/12/2027; **40** a partir de 16/12/2027 |
| **Duração diária** | **8 horas** (art. 7º, XIII); **no prazo do art. 6º, II, convenção ou acordo pode ampliar a diária** para distribuir 42 horas na semana (art. 7º da Emenda) | `jornada_diaria_maxima_horas` = 8 |
| **Repouso semanal** | **2 dias, um deles preferencialmente no domingo**; vigência **2 meses após a publicação** (art. 10, I) | `repouso_semanal_dias`: **1** até 15/12/2026; **2** a partir de 16/12/2026 |
| **Regime compensatório excepcional** | Convenção ou acordo coletivo pode assegurar **na média 2 dias de repouso no mês**, com **ao menos 1 dia de gozo dentro de 1 semana de trabalho** (art. 7º, § 2º, da CF, na redação da Emenda) | `repouso_compensatorio_media_dias_mes` = 2; `repouso_compensatorio_maximo_dias_semana_sem_gozo` = 7 |
| **Salário** | **Sem redução nominal, proporcional ou de qualquer outra espécie**, inclusive piso (art. 2º) | **Regra do Motor**: nenhum evento de alteração de jornada pode reduzir o salário-base; é **ocorrência bloqueante** |
| **Cláusulas coletivas incompatíveis** | **Perdem efeito após 2 meses da publicação** (art. 3º) | Vigência da norma coletiva no cadastro de convenções |
| **Micro e pequenas empresas, MEI** | **Lei complementar** pode criar transição (art. 5º) | **Nada a fazer agora**; registrar como acompanhamento |
| **Contratos com a administração pública** | Redução só após **aditamento** em até 1 ano, **ou ao fim de 1 ano** (art. 9º) | Acompanhamento; **relevante só se a Mlegate prestar serviço a órgão público com mão de obra direta** |

**Datas derivadas:** a Emenda foi publicada em **16/10/2026**; **“2 meses” dá 16/12/2026**, **igual à data que o MOS usa**. **“1 ano depois” dá 16/12/2027** (**contagem a confirmar; o parâmetro tem fonte e situação `provisorio` para essa data até a confirmação**).

### 3.2 O art. 8º (empregado excluído da regra de duração e do controle de jornada)

**O que o texto diz:** **não se aplicam as regras de duração do trabalho e de controle de jornada ao empregado com diploma de nível superior e remuneração mensal igual ou superior a 2,5 vezes o limite máximo dos benefícios do RGPS**, **salvo liberalidade do empregador ou previsão em acordo ou convenção coletiva**; **não vale para empregado público da administração direta e indireta**; **continuam valendo o repouso do inciso XV e o § 2º**.

**O que o MOS diz:** **para esses empregados, `tpRegJor` = 3** (S-2200 item 10.10, b), **a partir de 16/12/2026**.

**O que o dicionário já tem** (documento 11): **`Sujeito_Controle_Jornada`** (booleano) e **`Motivo_Exclusao_Jornada`** (`cargo_confianca`, `atividade_externa`, `teletrabalho_tarefa`), **preenchido só quando o colaborador não está sujeito a controle**. **Mapeamento para o `tpRegJor` (que o dicionário não tem escrito):** sujeito = verdadeiro → **1**; `atividade_externa` → **2**; `cargo_confianca` → **3**; `teletrabalho_tarefa` → **4**.

**Proposta (Q277-1):**

1. **Novo valor no domínio:** **`ec141_art8`** (superior e 2,5 vezes o teto), **com vigência a partir de 16/10/2026**, **mapeado para `tpRegJor` = 3** (**a partir de 16/12/2026**, como o MOS). **O mapeamento `Motivo_Exclusao_Jornada` → `tpRegJor` fica numa tabela com vigência** (**domínio `regime_jornada_esocial`, valores 1 a 4**, e a ligação em `Cad_Parametro_Vigente`, parâmetro `esocial_regime_jornada_por_motivo`, chave = motivo).
2. **Elegibilidade conferida, não decidida:** **o ERP avisa** (ocorrência, **não bloqueia**) **quando o motivo é `ec141_art8` e o colaborador não tem grau de instrução superior no cadastro** (`Cad_Participante...`, grau de instrução) **ou a remuneração mensal é menor que 2,5 vezes o teto do RGPS.** **Quem decide continua sendo o RH**, porque **a Emenda deixa a empresa manter o controle por liberalidade ou por norma coletiva** (nesse caso o colaborador fica **sujeito a controle e `tpRegJor` = 1**).
3. **Parâmetros:** `ec141_art8_multiplo_teto_rgps` = **2,5** (decimal; fonte EC 141 art. 8º; **validado**); **o teto do RGPS vem da tabela de teto previdenciário do dicionário** (**se não existir como tabela com vigência, vira parâmetro `teto_rgps_mensal`, chave única, com vigência por ano**: **verifico no «consolidar»**).
4. **Exclusão:** **servidor e empregado público não entram** (`Cad_Vinculo` com regime estatutário ou administração pública: **o aviso não dispara**).

### 3.3 O que a Emenda pede da folha e do RH (sem decidir agora)

**Fico com a leitura; o desenho é do contador e do RH:** (a) **a regra de perda do DSR** (`Cad_Rh_Parametro_Dsr`, “perde-se um DSR por semana”, **decisão sua de 05/10/2026**) **foi escrita para 1 DSR por semana**; **com 2 DSR, quantos se perdem por falta e qual é o divisor do DSR do horista** são **questões jurídicas**; (b) **divisor de horas: respondida, seção 3.4** (parâmetro com vigência; **44 horas = 220, 42 = 210, 40 = 200**); (c) **horas extras** (a base passa a ser a jornada nova); (d) **banco de horas e compensação**. **Pergunta ao contador/RH, sem bloquear** (Q277-2).

### 3.4 Divisor de horas como parâmetro com vigência (Q277-2 b, respondida)

**Você disse:** «O divisor de horas deixar como parâmetro com vigência, pois pode mudar: antes o horista era 44 horas, mudará em 2027 para 42 e depois para 40 mais para frente, porém tem cargos que vão ser mantidos ainda com 44 horas.»

**O que o dicionário já tem** (documento 11, `Cad_Rh_Parametro_Jornada`, revisão 12, D-N208): **`Multiplicador_Semanas_Valor_Hora`** (valor inicial **5**, sua decisão de 19/10/2026), **com vigência** e **por empresa, filial e categoria sindical** (a linha mais específica vence). **Valor-hora do mensalista = salário ÷ (`Horas_Semanais` do contrato × multiplicador)**: **44 horas dá 220; 42 dá 210; 40 dá 200.** **O divisor, portanto, não é um número fixo: ele sai das horas semanais do contrato (`Cad_Vinculo_Horario_Contratual.Horas_Semanais`, que também tem vigência).** **Quem fica com 44 horas continua com 220 sem nenhuma regra especial; quem passa a 42 ou 40 muda de divisor no dia em que a linha nova do horário começa.** **Como a Emenda proíbe reduzir salário, o valor-hora sobe (o mesmo salário dividido por menos horas): é consequência certa, e o ERP calcula, não decide.**

**O que falta para atender o que você pediu** (proposta, nada aplicado):

1. **A jornada semanal que a empresa adota passa a ser parâmetro com vigência, por cargo.** **Hoje o parâmetro tem empresa, filial e categoria sindical, e não tem cargo.** **Proposta: dois campos opcionais em `Cad_Rh_Parametro_Jornada`: `ID_Cargo` (referência opcional) e `Horas_Semanais_Padrao` (número, opcional).** **Serve para (a) sugerir as horas do contrato novo, (b) listar os contratos a ajustar quando uma linha nova do parâmetro começa (por exemplo, de 44 para 42), (c) conferir o contrato contra o parâmetro.** **O divisor continua saindo do contrato; o parâmetro diz qual jornada vale para qual cargo em cada período.**
2. **O limite legal é outro parâmetro, separado do adotado** (seção 3.1, `jornada_semanal_maxima_horas`: 44, 42 e 40 por vigência). **Cargo mantido com 44 horas depois de 16/12/2026 gera um aviso (ocorrência, não bloqueio)**, **salvo as exceções que o ERP já distingue** (empregado do art. 8º, regime 12x36, intermitente, tempo parcial, regime compensatório por convenção). **Quem decide se o cargo pode manter 44 horas é o RH e o contador**; **o ERP só mostra o descompasso.** *(Não é parecer jurídico: a EC 141 manda a jornada de 42 horas a partir de 2 meses da publicação.)*
3. **Datas.** **Você escreveu “2027 para 42”; o texto da Emenda (art. 6º, I) diz 2 meses após a publicação, ou seja, 16/12/2026, e 40 horas um ano depois (cerca de 16/12/2027).** **Como é parâmetro com vigência, a data que valer é só uma linha**; **registro as duas como estão no texto e peço que você confirme a data que a Mlegate pratica** (pode ser que você pense na competência de 01/2027, em que a folha já reflete o limite novo).
4. **Horista.** **O horista recebe por hora, sem divisor de salário; o que ele tem é o DSR** (`Cad_Rh_Parametro_Dsr`, divisor em dias úteis). **O divisor de horas que muda de 220 para 210 e 200 é o do mensalista** (valor-hora para hora extra e desconto de falta em horas). **Se você quis dizer outra coisa com “horista”, me diga.**
5. **Regra de consistência (nova):** **mudar o `Multiplicador_Semanas_Valor_Hora` ou a `Horas_Semanais_Padrao` só cria linha nova com vigência**, **nunca altera a linha em vigor, e o cálculo da folha usa a linha vigente na data do fato** (regra D-N752). **A folha já fechada não é recalculada.**

### 3.5 Perda do DSR, atrasos e faltas abonadas sem comprovação como parâmetro (Q277-2 a, respondida em parte)

**Você disse:** «e com relação a quantidades de faltas e atrasos para perder o dsr, também ser parametro, pois empresas do ramo público tem regras de número de faltas que são abonadas sem comprovação.»

**O que o dicionário já tem** (documento 11):

| Peça | O que faz hoje | Falta |
|---|---|---|
| **`Cad_Rh_Parametro_Dsr.Minimo_Faltas_Semana_Perde_Dsr`** | Quantas faltas na semana (tipo que perde DSR e sem abono) fazem perder **um** DSR. **Parâmetro com vigência, por empresa e categoria sindical.** Valor inicial 2 (sua decisão de 05/10/2026). | **Só conta faltas. Atraso não entra.** **Não distingue o regime do vínculo** (celetista e estatutário no mesmo órgão público). |
| **`Cad_Rh_Tipo_Ausencia`** | Cada empresa define, **com vigência**, se um tipo de ausência desconta o dia, faz perder o DSR e exige comprovante (`Perde_Dsr`, `Desconta_Dia`, `Exige_Comprovante`). | Nada sobre atraso. |
| **`Mov_Rh_Ponto_Abono`** | O gestor abona uma falta ou um atraso; o dia abonado deixa de contar (desconto e DSR). **O comprovante hoje só é ligado por texto livre no `Motivo`.** | **Nenhum limite de quantas faltas ou atrasos o gestor pode abonar sem comprovante.** |
| **Tolerância de atraso** | **Não existe.** Só há o arredondamento do banco de horas (`Cad_Rh_Turno.Arredondamento_Minutos`). | O limite em minutos abaixo do qual o atraso nem conta. |

**Proposta (nada aplicado; vai ao «consolidar» se aprovada):**

1. **Atraso entra na regra do DSR, também como parâmetro** (em `Cad_Rh_Parametro_Dsr`, **com vigência**, três campos opcionais): **`Minimo_Atrasos_Semana_Perde_Dsr`** (quantos atrasos na semana contam como motivo para perder o DSR; **vazio = atraso nunca faz perder o DSR**), **`Minutos_Atraso_Semana_Perde_Dsr`** (total de minutos de atraso na semana que faz perder; **vazio = não conta por minutos**) e **`Tolerancia_Atraso_Minutos`** (atraso até esse limite não conta como atraso; **vazio = sem tolerância**). **Se os dois critérios de perda estiverem preenchidos, qualquer um dispara.** **A regra “perde-se um DSR por semana, nunca um por falta” continua.** *(A tolerância é lei hoje: a CLT, no art. 58, § 1º, desconsidera variações de até 5 minutos, no máximo 10 por dia. **Não gravo o 5 nem o 10 no texto da regra: entram na carga como valores do parâmetro, com fonte e vigência, regra D-N752.**)*
2. **Nível do parâmetro:** **além de empresa e categoria sindical, o regime do vínculo** (**`Regime_Trabalhista` do `Cad_Vinculo_Emprego`: `clt`, `estatutario`, `servidor_nulo`**), **opcional**, **no mesmo `Cad_Rh_Parametro_Dsr`**. **Precedência: a linha mais específica vence** (regime com categoria, categoria, regime, empresa). **Motivo: no órgão público o estatutário segue o estatuto do ente, e o celetista, a CLT e a norma coletiva.**
3. **Cota de faltas e atrasos abonados sem comprovação (a regra do ramo público): entidade nova `Cad_Rh_Parametro_Abono`** *(vigência: sim)*: **`ID_Empresa`**, **`ID_Categoria_Sindical`** (opcional), **`ID_Regime_Trabalhista`** (opcional), **`Qtd_Faltas_Abonadas_Sem_Comprovante`** (inteiro; **vazio = sem limite**), **`Qtd_Atrasos_Abonados_Sem_Comprovante`** (inteiro; **vazio = sem limite**), **`ID_Periodo_Cota`** (domínio `periodo_cota_abono` em `Cad_Classe_Sistema`, **com vigência por valor**, regra D-N752: `mes`, `ano_civil`, `ano_de_admissao`), **`ID_Acao_Excesso`** (domínio `acao_excesso_cota_abono`: `bloquear` ou `avisar_e_exigir_confirmacao`), **`Fundamento_Legal`** (texto: a lei, o estatuto ou a cláusula do ente), **vigência**. **Uma entidade própria porque o abono é mais amplo que o DSR** (a cota vale para o desconto do dia também, não só para o repouso). **Entidade nova: +1 (1.296 → 1.297 com as propostas anteriores).**
4. **Como a cota funciona** (sem guardar contador: **derivado**, como o resto do dicionário): **ao registrar um `Mov_Rh_Ponto_Abono` sem comprovante, o ERP conta os abonos sem comprovante do vínculo no período da cota** (**abonos estornados não contam**) **e compara com o limite vigente na data do dia abonado.** **Dentro da cota: o abono vale.** **Acima da cota: `bloquear` (o gestor só abona se anexar o comprovante) ou `avisar_e_exigir_confirmacao`** (mesmo padrão da rescisão com FGTS não recolhido, D-N738), **conforme o parâmetro.** **Abono com comprovante nunca consome a cota.** **A cota só vale para quem não tem tipo de ausência que já exija comprovante** (por exemplo, “Doença comprovada” não passa por aqui).
5. **Campo novo em `Mov_Rh_Ponto_Abono`: `ID_Ficha_Evento`** (referência opcional a `Mov_Rh_Ficha_Evento`, o documento no GED): **hoje o comprovante só é citado em texto livre; sem o campo, o ERP não sabe se o abono tem comprovante.** **“Sem comprovante” = campo vazio (derivado, não gravado).** **O documento médico continua com acesso restrito do RH (como já está).**
6. **Consistência:** **mudar qualquer limite só cria linha nova com vigência; a folha fechada não é recalculada** (regra já vigente para os dois parâmetros). **A tela de abono mostra “faltas abonadas sem comprovante neste período: X de Y”** (derivado do parâmetro vigente).

7. **Quem decide a perda do DSR é o RH (D-N760).** **Você disse:** «quem decide a perda do DSR é o RH». **Conferido:** **o dicionário já funciona assim**: a apuração de ponto **só sugere**, e **`Mov_Rh_Dsr_Perda_Confirmacao`** (Fase 5, seção 25.3, D-N184) **guarda a confirmação do operador, por colaborador e semana**; **recusada, o DSR não é descontado**. **Nada é descontado sozinho.** **Proposta (nada aplicado):** **(a)** **a confirmação passa a cobrir também os atrasos**: **campos novos `Atrasos_Considerados`, `Minutos_Atraso_Considerados` e `Qtd_Dsr_Perdidos`** (inteiro, mínimo 1; **a quantidade que o RH confirma**), **mais `Justificativa`** (texto opcional); **(b)** **“quantos DSR se perdem” é parâmetro, não regra fixa: campo novo `Maximo_Dsr_Perdidos_Semana` em `Cad_Rh_Parametro_Dsr`** (**com vigência**, **valor inicial 1**, que é a regra de hoje, “nunca mais de um por semana”), **que o RH altera**; **o ERP não deixa confirmar mais DSR do que o máximo vigente**; **(c)** **duas permissões próprias, dadas ao perfil do RH: `confirmar_perda_dsr` e `manter_parametro_dsr`** (os parâmetros de DSR, de abono e de jornada). **O gestor do ponto continua só abonando** (`Mov_Rh_Ponto_Abono`, nível de gestor já existente) **e o contador não confirma nem altera.** *Leitura minha: a sua frase vale para as duas coisas, para **quem confirma cada caso** e para **quem define a regra**. Se você quis dizer só uma, me corrija.*

**Fonte das regras do órgão público:** **não li nenhuma; o desenho é neutro** (o ERP guarda o número e o fundamento que o cliente informa). **Peço o que vale para o primeiro cliente do ramo público** (estatuto ou lei do ente), **sem bloquear.**

## 4. O assinador: o que o Manual do Desenvolvedor fecha e o que refina

### 4.1 Perfis que ficam validados (carga de `Cad_Assinatura_Perfil`)

**Fonte: Manual de Orientação do Desenvolvedor v1.16, seções 6.6 a 6.8 e 9.10.** **Situação: `validado`** (o manual é do próprio eSocial; **a v1.2 (14/02/2017) trocou SHA-1 por SHA-256**).

| Campo do perfil | Valor do `esocial_evento` e do `esocial_lote` (mensagens de consulta/download também) |
|---|---|
| **Formato** | **`xml_enveloped`** (XML Digital Signature, enveloped) |
| **Algoritmo de assinatura** | **RSA com SHA-256** (`http://www.w3.org/2001/04/xmldsig-more#rsa-sha256`) |
| **Digest** | **SHA-256** (`http://www.w3.org/2001/04/xmlenc#sha256`) |
| **Canonicalização** | **C14N 1.0** (`http://www.w3.org/TR/2001/REC-xml-c14n-20010315`) |
| **Transformações** | **Enveloped** (`…xmldsig#enveloped-signature`) **e C14N**, **nessa ordem**; **`Reference URI=""`** |
| **Codificação** | **Base64** |
| **Cadeia no XML** | **Só o certificado do assinante** (**`Inclui_Cadeia_Certificado` = falso**); **dentro de `KeyInfo/X509Data/X509Certificate`**, **sem outras informações do certificado** |
| **Posição** | **Dentro do elemento raiz do evento** (a tag `Signature` com o namespace da assinatura declarado nela mesma) |
| **Chave** | **Compatível com A1 e A3, 2048 bits** (a tabela-resumo aceita 1024, 2048 ou mais, conforme a ICP-Brasil) |
| **Certificado** | **ICP-Brasil, série A (não aceita série S), tipo A1 ou A3, X.509 v3, e-CPF ou e-CNPJ** |

*O PDF do manual quebra as URLs no fim da linha (por exemplo “rsasha256”); **as URLs acima são as do padrão W3C**, e **a carga confere contra o `xmldsig-core-schema.xsd` do pacote** (que só exige `anyURI`).*

**Os outros alvos continuam provisórios** (documentos fiscais, Reinf, SPED, DES-IF etc.): **só o eSocial foi fechado.** **A divergência das duas bibliotecas abertas está resolvida:** **a `esociallib` (SHA-1) está desatualizada; a `sped-esocial` (SHA-256) está certa.**

**Campo novo na entidade `Cad_Assinatura_Perfil`:** **`Transformacoes`** (lista ordenada de URIs; hoje o desenho só tinha canonicalização). **Fica na carga como `+1 campo`; entra no «consolidar» com o resto.**

### 4.2 O que o manual diz do transporte (o `mtls_webservice`)

**Perfil `mtls_webservice` do eSocial:** **TLS 1.2 com autenticação mútua** (certificado de cliente do **transmissor**), **cifras só `TLS_RSA_WITH_AES_128/256_GCM_SHA256/384` e `TLS_ECDHE_RSA_WITH_AES_128/256_GCM_SHA256/384`** (**desde 24/06/2024**), **SOAP 1.1, Document/Literal**, **cadeia de certificação do eSocial instalada como confiável** (**Raiz ICP-Brasil v2, AC da Receita Federal v3 e AC SERPRO RFB SSL**). **Isto é configuração do transmissor, não do perfil de assinatura: as cifras viram parâmetro** (`Cad_Parametro_Vigente`, parâmetro `esocial_tls_cifras`, chave = cifra, com vigência, **validado**). ***Correção (versão 4):** na versão 1 eu citei uma entidade `Cad_Esocial_Canal` como se existisse; **ela não existe** (o `Mov_Esocial_Evento` e o certificado são o que há no eSocial). **A configuração do canal (endereços por ambiente, cifras) fica como parâmetro e será desenhada no documento de transmissão.***

### 4.3 Assinante e declarante: o que o eSocial valida e o que o serviço precisa fazer

**Fonte:** MOS item 8.2.1; Manual do Desenvolvedor 7.4 e 9.7; Mensagens MS0142, MS0148 a MS0155.

1. **Dois momentos, dois certificados possíveis.** **Transmissão (TLS):** e-CPF ou e-CNPJ de quem transmite; **assinatura do evento:** **o declarante ou o procurador**. **São certificados diferentes na prática** (por exemplo, a Mlegate transmite e o contador assina). **O erro de assinatura vale para o evento (404, 405, 411); o de transmissão, para o lote.**
2. **Quem pode assinar:** **e-CNPJ com o mesmo CNPJ base do declarante** (ou procurador pessoa jurídica, como um escritório de contabilidade) **ou e-CPF do representante legal no CNPJ ou de procurador pessoa física** (MS0154). **Só vale procuração outorgada na RFB.**
3. **Perfis de procuração (por grupo de eventos).** **Cada perfil dá inclusão, alteração e exclusão** (o S-3000 confere o perfil do evento que exclui). **O MOS numera de 1 a 9:** **1 Preliminar (S-2190)**; **2 Rotinas** (tabelas S-1010/1020/1070, folha S-1200 a S-1270, admissão e alterações S-2190 a S-2306 etc.); **3 SST**; **4 Desligamento (S-2299, S-2399)**; **5 Especial** (S-1000, S-1005, S-1298, S-1299); **6 Acesso Web**; **7 Download**; **8 Processo trabalhista (S-2500, S-2501, S-2555, S-3500)**; **9 Exame toxicológico (S-2221)**. **O Manual do Desenvolvedor lista os mesmos grupos com “Grupo WEB” no 7 e sem o 6 e sem o 7 de download**: **vale o MOS (mais novo)**; **a diferença fica registrada como `provisorio`.** *(O download pela web exige o perfil Download **e** o perfil Acesso Web.)*
4. **Modelo no dicionário (provisório; corrigido na versão 4): reaproveitar `Cad_Procuracao`** (Fase 8, documento 21: outorgante, outorgado, `Forma` = `eletronica_ecac`, vigência, revogação) **e o `Cad_Certificado_Digital`**. **Falta só dizer o que a procuração cobre no eSocial: domínio `perfil_procuracao_esocial` (1 a 9, com vigência por valor) e entidade filha `Cad_Procuracao_Perfil_Esocial`** (`ID_Procuracao`, `ID_Perfil`; sem vigência própria: vale a da procuração). **Entidade nova: +1 (somando às 4 de D-N754: 1.293 → 1.294).** ***Correção:** na versão 1 eu propus uma entidade ligada ao certificado; **a procuração liga os participantes (outorgante e outorgado), não o certificado.** **A conferência fica: o titular do certificado que vai assinar é o declarante, ou é o outorgado de uma procuração vigente, `eletronica_ecac`, com o perfil do grupo do evento.** *O ERP **não consulta a procuração na RFB**: **quem informa é o usuário**; **o eSocial é quem decide (erro 411).***
5. **Pré-validação (ocorrência, não bloqueio):** **antes de enviar, o assinador confere:** (a) **certificado vigente, não revogado, série A, ICP-Brasil** (**mensagens 148 a 153**); (b) **CNPJ base do e-CNPJ igual ao do declarante**, **ou perfil de procuração que cubra o grupo do evento** (**411 / MS0154**); (c) **uso para assinatura** habilitado no certificado. **A resposta do eSocial continua mandando:** o `Resultado` do `Mov_Assinatura` guarda o código devolvido (**404, 405, 411, MS0142 etc.**).
6. **Regra de ouro (a Receita e o MOS dizem o mesmo):** **entregar o certificado (e a senha) do cliente ao terceiro é irregular** (MOS 8.2.1.1.2). **O ERP nunca guarda a chave de certificado de terceiro**: **só a do próprio declarante** (`Cad_Certificado_Digital`, cofre), **ou o certificado do procurador dentro do cofre dele.** **Quando o ERP trabalhar para uma empresa cliente (cenário de prestação de serviço), o assinante é o procurador e a empresa cliente só registra a outorga.**
7. **Acesso web e gov.br:** **o acesso aos módulos web é por conta gov.br** (**certificado para quem exige; “ouro” ou “prata” só para quem está dispensado**: doméstico, segurado especial, ME/EPP optante do Simples com até 1 empregado, MEI com até 1). **Isso é acesso humano, não do ERP; não gera entidade.**

**Pergunta que continua aberta e que não bloqueia:** **A1 ou A3** (seção 6.3 do documento 276). **O Manual do Desenvolvedor confirma que o A3 não deixa a chave sair do dispositivo.** **O A3 em ERP na nuvem exige agente local** (desenho no documento de transmissão).

## 5. Histórico do eSocial: leitura pelo webservice e pela tela (Q275-2, opção b)

### 5.1 O que existe

| | **Webservice de consulta e download** (Manual do Desenvolvedor 7.7 e 7.8) | **Download pela tela web** (Manual Web, 2023) |
|---|---|---|
| **Disponibilidade** | **Existe** (desde a v1.7, 2018; pacote v1.6 traz os WSDL e XSD) | Menu “Downloads”; **só titular ou responsável legal**, ou procurador com “eSocial - Download” |
| **Acesso** | **Certificado de cliente**; **o manual diz que não precisa de vínculo formal entre transmissor e empregador**, **mas os erros 411 e MS0155 exigem e-CNPJ do mesmo CNPJ base, representante legal ou procurador** (**o texto do manual se contradiz; vale o erro**) | Conta gov.br com certificado; procurador só com certificado |
| **Limite por dia** | **10 acessos** (soma de consulta e download) | **36 pedidos** |
| **Janela** | **Data fim até 1 hora antes de agora; intervalo máximo 31 dias** | **Data fim até hoje menos 2 dias; intervalo máximo 185 dias** |
| **Volume por resposta** | **50 identificadores por consulta** (usa `dhUltimoEvtRetornado` para a próxima página); **50 ids ou recibos por download** | **Até 200 mil eventos**; acima disso, “excedido” |
| **Bloqueio** | **Dias 1 a 7 de cada mês**; **sem paralelismo por empregador** | Não há bloqueio de dias (mas **não duplica pedido ativo do mesmo tipo**) |
| **Filtros** | **Empregador** (`tpEvt` + `perApur`); **tabela** (tipo + chave); **trabalhador** (CPF + período) | Período; trabalhador; enviados por web; **5 tabelas** |
| **Resultado** | XML do evento **com o recibo**; **só eventos processados com sucesso (incluindo os excluídos pelo S-3000 e os totalizadores)** | **ZIP**; **disponível por 7 dias** |
| **Assinatura do pedido** | **A mensagem de consulta é assinada** (mesmo padrão do evento) | Não se aplica |

*O Manual Web de 2023 diz “não há opção via webservice”. **O Manual do Desenvolvedor de 08/2026 (e o pacote v1.6, de 2025) mostram o contrário.** **Registro a divergência e trato o webservice como existente, conferindo no ambiente de Produção Restrita antes de depender dele.***

### 5.2 Proposta de desenho (Q277-3)

**O que se quer:** **ler o que o eSocial já tem do empregador** (eventos S-1000, S-1005, tabelas, trabalhadores, folha) **para a carga inicial e para conferir diferença entre o ERP e o ambiente nacional.** **A carga reaproveita o pipeline de importação do documento 270** (proposta do S-1000).

1. **Carga inicial: ZIP da tela web** (**“Download” pelo titular ou procurador**), **o usuário envia o ZIP ao ERP.** **Por quê:** **200 mil eventos, 185 dias por pedido, 36 pedidos por dia**, **e não depende de ter o webservice liberado.**
2. **Conferência contínua: webservice** (identificadores por empregador, tabela e trabalhador), **fora dos dias 1 a 7 e com o limite diário respeitado.**
3. **Entidades novas (provisórias):**
   - **`Mov_Esocial_Historico_Pedido`** *(imutável por pedido)*: `ID_Empresa`, **`ID_Canal_Historico`** (domínio `canal_historico_esocial`: `webservice`, `download_web`), **`ID_Tipo_Consulta`** (domínio `tipo_consulta_historico`: `empregador`, `tabela`, `trabalhador`, `download_por_id`, `download_por_recibo`, `zip_web`), **filtro** (`Tp_Evt`, `Per_Apur`, `CPF`, `Chave_Tabela`, `Data_Inicio`, `Data_Fim`), `Situacao` (`solicitado`, `disponivel`, `excedido`, `erro`, `baixado`), **`Codigo_Resposta`** (**201, 301, 307 a 310, 402 a 411, 417**), **`Qtd_Total_Eventos`**, **`DhUltimoEvtRetornado`**, **`Disponivel_Ate`** (7 dias), **`Hash_ZIP`**.
   - **`Mov_Esocial_Historico_Evento`**: `ID_Pedido`, **`Id_Evento`** (36 caracteres), **`Nr_Recibo`**, `Tp_Evt`, `Cpf_Trabalhador`, `Per_Apur`, `Data_Recepcao`, **`Hash_XML`**, **`Ref_Armazenamento`** (o XML vai ao armazenamento de documentos, **não ao banco**), `Situacao_Conferencia` (`igual`, `diferente`, `so_no_esocial`, `so_no_erp`).
4. **Limites, janelas e códigos viram parâmetros** (`Cad_Parametro_Vigente`, regra D-N752): `esocial_hist_ws_acessos_dia` = 10; `esocial_hist_ws_itens_por_resposta` = 50; `esocial_hist_ws_intervalo_max_dias` = 31; `esocial_hist_ws_dias_bloqueados` (lista 1 a 7); `esocial_hist_ws_atraso_minimo_horas` = 1; `esocial_hist_web_pedidos_dia` = 36; `esocial_hist_web_intervalo_max_dias` = 185; `esocial_hist_web_max_eventos` = 200000; `esocial_hist_web_atraso_minimo_dias` = 2; `esocial_hist_web_retencao_dias` = 7. **Fontes: Manual do Desenvolvedor 7.7/7.8; Manual Web 2023. Os da tela web ficam `provisorio` (manual de 2023).**
5. **Regras:** (a) **sem paralelismo por empregador** (**fila única por empresa**, **erro 404 = já existe pedido**); (b) **não consultar de 1 a 7** (**403**); (c) **ao chegar em 405, parar e reprogramar para o dia seguinte**; (d) **o XML baixado é conferido com o hash e guardado; o que não existe no ERP vira ocorrência, nunca é aplicado sozinho**; (e) **as consultas são assinadas pelo assinador** (perfil `esocial_evento`).
6. **A carga das tabelas S-1xxx no ERP** (S-1000, S-1005, S-1010, S-1020, S-1070) **reaproveita as regras das propostas dos documentos 263 a 270.**

### 5.3 Ambiente de teste (Produção Restrita) e ambiente oficial em todo envio (Q277-3, respondida)

**Você disse:** «O sistema tem que estar preparado sempre para o usuário, se quiser testar o envio, usar a parte da produção restrita e também a opção de envio oficial; o oficial sempre seria o padrão no dia a dia, porém pode querer testar algo novo ou ver o comportamento na produção restrita.» **Leio como: o desenho do histórico (seção 5.2) está aprovado, com esta exigência para todo envio e toda consulta ao eSocial.** *Se não for isso, me corrija.*

**O que o dicionário já tem:** **a Reinf** (`Mov_Reinf_Evento` e `Mov_Reinf_Lote`), **os documentos fiscais** (`Cad_Dfe_Emitente_Configuracao`) **e o Integra Contador** já têm o campo `Ambiente` (`producao` e `producao_restrita`; o do Serpro usa `homologacao`). **O eSocial (`Mov_Esocial_Evento`) não tem, e o documento 11 deixa o ambiente “para a camada de aplicação”.** **É a lacuna a fechar.**

**Proposta (nada aplicado):**

1. **Domínio `ambiente_envio`** (`Cad_Classe_Sistema`, com vigência por valor, regra D-N752): **`producao`** (`tpAmb` = 1) **e `producao_restrita`** (`tpAmb` = 2). **Os valores 7, 8 e 9 do `tpAmb` são de uso interno do governo** (MOS): **o ERP não os oferece.** **O mesmo domínio atende eSocial, Reinf, documentos fiscais e Integra Contador** (o Serpro `homologacao` entra como sinônimo de `producao_restrita`); **os campos que já existem trocam a enumeração pelo domínio na onda do módulo** (Q276-1 b).
2. **Campo novo `ID_Ambiente_Envio` em `Mov_Esocial_Evento`** (**obrigatório**; **o evento nasce com o ambiente escolhido**, e o XML leva o mesmo `tpAmb`). **Também em `Mov_Esocial_Historico_Pedido`** (a consulta e o download têm endereço próprio em cada ambiente).
3. **O oficial é sempre o padrão.** **Quem envia (RH ou fiscal) escolhe o ambiente na hora do envio**; **a tela abre em “oficial”** e, **ao trocar para “teste”, mostra uma faixa visível “AMBIENTE DE TESTE: nada disto vale perante o eSocial”**. **Sem preferência gravada por usuário nem por empresa**: **o padrão é uma regra, não um parâmetro que alguém possa deixar em “teste” por esquecimento.** **Enviar em teste exige permissão própria** (`enviar_em_producao_restrita`, no perfil de acesso).
4. **O que o teste nunca faz no ERP (isolamento):** **(a)** **não marca o fato de origem como “enviado ao eSocial”** (o vínculo, a folha e o desligamento seguem “pendentes” para o envio oficial); **(b)** **o recibo de teste não é recibo oficial: só o evento `aceito` em `producao` vale como `Numero_Recibo`** para retificar, excluir, gerar guia, FGTS e DCTFWeb; **(c)** **os totalizadores (S-5xxx) devolvidos em teste não alimentam folha, guia, FGTS nem conferência**; **(d)** **retificação e exclusão só apontam para evento do mesmo ambiente**; **(e)** **a precedência dos eventos (erro 407) vale dentro de cada ambiente**; **(f)** **o histórico lido em teste (seção 5.2) é gravado com o ambiente de teste e nunca é aplicado ao cadastro**. **Regra do Motor:** *“só evento aceito em `producao` conta para o ERP”*.
5. **O teste guarda tudo o que é útil:** **o XML enviado, o resultado da validação do esquema, o retorno (recibo, ocorrências, mensagens MS) e a data**; **o usuário compara o comportamento e pode reenviar o mesmo fato em `producao` depois**, **sem perder o registro do teste.**
6. **Pré-requisito da Produção Restrita (o manual diz):** **o empregador precisa ter o S-1000 aceito naquele ambiente.** **O ERP avisa** (ocorrência) **quando se tenta enviar em teste sem S-1000 aceito em teste**; **o S-1000 de teste é um evento como os outros, com `ambiente` = `producao_restrita`.** **O S-1000 com `classTrib` = 00 (“remover empregador da base de testes”) só é aceito em `producao_restrita`; em `producao` o ERP barra** (o manual diz que a função não existe em produção).
7. **Parâmetros, não código:** **endereços de cada serviço por ambiente** (envio, consulta de lote, consulta de identificadores e download; seção 6, L8), **cifras**, **limites** (seção 5.2). **O certificado é o mesmo nos dois ambientes** (o manual não pede outro).
8. **Efeito na Q270-8 (ainda aberta):** **a importação de arquivo (S-1000, S-1005, S-1010, S-1020, S-1070) com `tpAmb` diferente de 1** tinha como recomendação **barrar**. **Com o ambiente no dicionário, a recomendação continua barrar na importação que alimenta o cadastro**, **e passa a existir uma saída para quem quer guardar o arquivo de teste**: **registrar como evento de `producao_restrita`, sem aplicar ao cadastro** (**Q277-6**).

*O ERP já fala o que o MOS e o manual pedem: **o mesmo evento em duas bases separadas pelo `tpAmb`**. **Aqui a diferença é a regra de isolamento dentro do ERP (item 4).***

## 6. Lacunas do dicionário achadas na leitura (ficam comigo, entram no «consolidar»)

| Nº | Lacuna | O que o MOS e o leiaute dizem | O que fazer |
|---:|---|---|---|
| **L1** | **Reembolso de despesa de saúde** (`infoReembMed`, **S-1210** e totalizador **S-5012**) | **`indOrgReemb`: 1** (empregador reembolsado pela operadora), **2** (benefício do próprio empregador), **3** (ressarcimento de despesa com plano do trabalhador). **`detReembTit`** (titular): **tipo 1 ou 2**; **`infoReembDep`**: **tipo 1 ou 2**. **MS1949:** **se `vlrSaudeDep` = 0, tem de existir ao menos um `infoReembDep`.** | **Domínio `origem_reembolso_saude` (1 a 3)** e os campos no pagamento da folha (documento 11, S-1210); **regra do Motor com a MS1949** |
| **L2** | **Mudança de CPF do trabalhador** | **S-2299 com motivo 36** e **`novoCPF`**; **`indCPFDesvinc`** quando o CPF novo e o antigo **não estão vinculados na Receita** (aí **não há efeito automático no CNIS e na CTPS Digital**). **S-2200 seguinte com `tpAdmissao` = 6** e o grupo **`mudancaCPF`** (CPF e matrícula anteriores e data). **Matrícula nova obrigatória**; **tudo igual ao contrato anterior, exceto a matrícula**; **S-2200 no dia seguinte ao S-2299**. | **Motivo 36** no domínio de motivo de desligamento; **campos `Novo_Cpf` e `Cpf_Desvinculado` no desligamento**; **o grupo `mudancaCPF` já existe no `Cad_Vinculo`** (linhas ~7670–7681 do documento 11); **regras de consistência** (mesma categoria, regime e data de admissão) |
| **L3** | **`tpRegJor` (regime de jornada)** | **1 a 4** | **Mapeamento por vigência** (seção 3.2) e **a regra “horário de trabalho (`horContratual`) só para `tpRegJor` = 1”** (**MS0728**; para estatutário é opcional) |
| **L4** | **`horContratual` obrigatório mesmo sem ponto** | MOS 10.2: **o horário é enviado ainda que o empregador não adote registro de ponto**; **o horário reflete acordos de compensação** (12x36, semana espanhola) **e não a prorrogação** | **Regra do Motor**: o horário contratual não pode vir de `Mov_...Ponto`; **vem do cadastro** |
| **L5** | **CNPJ completo só para órgão público** | **MS0646:** **o CNPJ completo só pode ser usado por órgãos públicos (naturezas 1015, 1040, 1074 e 1163); os demais informam o CNPJ base (8 posições)**. **O `Id` do evento usa o número de inscrição com zeros à direita até 14.** | **Regra no S-1000 e na geração do `Id`**; **vale a D-N751: o CNPJ base de 8 posições pode ter letras e números maiúsculos** |
| **L6** | **CNPJ alfanumérico (D-N751): o pacote v1.6-Alfa** | **Só muda o padrão do `nrInsc` nos XSD do pacote:** **lote `[A-Z0-9]{8}\|\d{11}\|[A-Z0-9]{12}\d{2}`** (**CNPJ base alfanumérico, CPF, CNPJ completo com 12 caracteres e 2 dígitos**); **no retorno do evento só CPF ou CNPJ completo.** **Só letras maiúsculas** (**minúscula invalida o CNPJ e rejeita o evento**). **Quem só tem CNPJ numérico pode continuar no v1.6.** | **Parâmetro do empregador:** **`esocial_pacote_comunicacao`** (chave = empresa; valor `v1_6` ou `v1_6_alfa`; com vigência); **a Mlegate usa o v1.6-Alfa assim que tiver CNPJ com letra em algum cadastro (parceiro ou estabelecimento)**; **regra do Motor: caractere minúsculo no `nrInsc` é erro** |
| **L7** | **Limites de envio** | **Até 50 eventos por lote**, **750 KB por mensagem SOAP**, **lote com um empregador e um grupo** (rejeição 406, 611), **precedência de eventos (407)** | **Parâmetros** (`esocial_lote_max_eventos` = 50; `esocial_soap_max_kb` = 750) |
| **L8** | **Endereços dos webservices** | **Envio:** `webservices.envio.esocial.gov.br`; **consulta de lote:** `webservices.consulta.esocial.gov.br`; **download:** `webservices.download.esocial.gov.br`; **Produção Restrita:** `webservices.producaorestrita.esocial.gov.br` | **Parâmetros por ambiente**, **nunca no código** (D-N752) |
| **L9** | **`tpAmb` 2** | **Produção Restrita; S-1000 com `classTrib` = 00 remove o empregador da base de testes** | **Já tratado pela RM10 (Q270-8)**; **só registro** |

*Dos arquivos novos: **a lista de entes federados** (5.596 linhas: CNPJ, UF, nome do ente) **só serve a empregador órgão público**; **cerca de 1.870 CNPJs vêm sem os zeros à esquerda** (13 dígitos ou menos): **se um dia for importada, completa com zeros até 14**. **Não carrego agora; a Mlegate é empresa privada.** **As Mensagens do Sistema v2.5 (30/04/2026): o catálogo de códigos MS fica como referência para a tradução de erro; não entra como entidade agora.***

## 7. Perguntas (todas respondidas em 04/12/2026)

**Alberto, 04/12/2026: «Q277-1 a 7 seguir com recomendacao».** **Aprovadas, com a recomendação da coluna da direita:** Q277-1 (`ec141_art8` com aviso), Q277-2 (c) (o RH decide, o contador é consultado), Q277-3 (histórico e ambiente), Q277-4 (cargo vence tudo), Q277-5 (a a c sim; ação no excesso `bloquear`; atraso vazio) e Q277-6 (importar teste só como registro). **A Q277-7 não existe; li o pedido como as seis.**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q277-1** — *APROVADA com a recomendação (D-N761)* | **Art. 8º da EC 141: novo valor `ec141_art8` em `Motivo_Exclusao_Jornada`**, **mapeado para `tpRegJor` = 3 a partir de 16/12/2026**, **com aviso (não bloqueio)** se o colaborador **não tiver grau superior** ou **ganhar menos de 2,5 vezes o teto do RGPS** (seção 3.2)? | **Sim.** **O MOS exige o 3**; **o aviso protege do erro de classificação sem tomar a decisão do RH** (a Emenda permite manter o controle por liberalidade ou norma coletiva). |
| **Q277-2** — *(a), (b) e (c) RESPONDIDAS (D-N757, D-N758, D-N760 e D-N761)* | **(c) O tratamento das cláusulas coletivas incompatíveis com a jornada nova**: **o RH também decide?** (**o número de faltas e de atrasos é parâmetro; quantos DSR se perdem é parâmetro do RH, seção 3.5**) | **Sim, o RH, com o contador só consultado.** **Não bloqueia.** |
| **Q277-5** — *APROVADA com a recomendação (D-N761)* | **Faltas, atrasos e abono sem comprovação como parâmetro** (seção 3.5): **(a)** **atraso entra na perda do DSR** por **quantidade** e/ou **minutos** na semana, mais **tolerância em minutos**, **três campos opcionais em `Cad_Rh_Parametro_Dsr`**; **(b)** **regime do vínculo** como nível opcional do parâmetro; **(c)** **entidade nova `Cad_Rh_Parametro_Abono`** (cota de faltas e atrasos abonados sem comprovação, período da cota, ação no excesso) **e `ID_Ficha_Evento` em `Mov_Rh_Ponto_Abono`**; **(d)** **ação no excesso da cota:** **bloquear** ou **avisar e exigir confirmação** (valor por parâmetro) | **(a), (b) e (c): sim.** **(d): `bloquear` como valor inicial**, porque a cota do ramo público costuma ser limite legal; **cada cliente troca por parâmetro.** **Atraso vazio (não conta) como valor inicial para empresa privada**, **o que mantém o comportamento de hoje.** |
| **Q277-4** — *APROVADA com a recomendação (D-N761)* | **Cargo como nível do parâmetro de jornada** (seção 3.4): **dois campos opcionais em `Cad_Rh_Parametro_Jornada` (`ID_Cargo` e `Horas_Semanais_Padrao`)**; **na precedência o cargo é o nível mais específico?** **(a)** **cargo vence tudo** (cargo, filial com categoria, categoria, filial, empresa); **(b)** cargo entra **depois da categoria sindical** (a norma coletiva vence o cargo) | **(a).** **Quem mantém 44 horas por cargo é uma decisão da empresa para aquele cargo**, e **a Emenda proíbe reduzir salário mas a norma coletiva já tinha prevalência sobre a jornada.** *Se a norma coletiva da categoria exigir menos horas, o aviso da seção 3.4 (item 2) pega o descompasso.* |
| **Q277-3** — *RESPONDIDA em 04/12/2026 (D-N759)* | **Leitura do histórico do eSocial** (seção 5.2): **carga inicial pelo ZIP da tela web e conferência contínua pelo webservice**, **com `Mov_Esocial_Historico_Pedido` e `Mov_Esocial_Historico_Evento`** (**+2 entidades**) e **todos os limites como parâmetro**. **Você respondeu com a exigência do ambiente de teste e oficial em todo envio (seção 5.3); leio como aprovação do desenho.** | **Aprovada com a exigência** (seção 5.3). |
| **Q277-6** — *APROVADA com a recomendação (D-N761)* | **Importação de arquivo com `tpAmb` diferente de 1** (Q270-8): **(a)** **barrar** (como já estava); **(c)** **barrar na importação que alimenta o cadastro, e aceitar o arquivo de teste só como registro de `producao_restrita`, sem aplicar ao cadastro** | **(c).** **Mantém a segurança do cadastro e atende o seu pedido de testar e comparar.** **Se não quiser guardar arquivo de teste importado, (a).** |

**Pedidos que não bloqueiam:** **A1 ou A3** (TI; já aberto); **se a Mlegate transmitirá com certificado próprio ou por procurador (contador)** (define se o ERP precisa só do certificado do declarante ou do cadastro de procuração); **a data exata do prazo de “1 ano depois” da EC 141** (confirmar no DOU ou com o contador).

## 8. O que fica comigo (sem pergunta)

1. **No «consolidar»:** aplicar **a correção do D-N755** (regra do `qtdHrsSem`, aviso específico de 01–15/12/2026, parâmetro da data-limite), **os parâmetros da seção 3.1**, **as lacunas L1 a L8**, **o campo `Transformacoes`**, **o domínio `perfil_procuracao_esocial` e a entidade `Cad_Procuracao_Perfil_Esocial`**, **a carga validada do perfil `esocial_evento`**.
2. **Conferir no «consolidar»** se o teto do RGPS já existe como tabela com vigência.
3. **Listar as regras do documento 11 que dependem de 44 horas, 1 DSR e 220 horas** (para a Q277-2).
4. **Pendências já abertas** (documento 276): varredura dos documentos que não abri na nuvem (14 a 20, 22, 33 a 48, 49 em diante), **motivo 43**, **FPAS e terceiros**, **alocação em obra (documento 271)**, **devolução de desconto (MOS S-1010 15.x)**, **auditoria do CNPJ alfanumérico**, **regenerar o DDL e a auditoria** (gerador perdido desde a revisão 66; declarado).

## 9. Decisões

- **D-N756 (04/12/2026): correção do D-N755 e fechamento do algoritmo do eSocial (documento 277).** **Registro meu, a partir dos manuais que Alberto enviou; não é resposta dele.** **(1)** **A regra de jornada depende da data de admissão (S-2200) ou da alteração (S-2206), e não do fim da vigência do código**: **contrato existente continua com 3 a 6**; **só o admitido de 01 a 15/12/2026 com 3 a 6 envia S-2206 até 15/01/2027** (parâmetro); **o aviso `aviso_fim_vigencia_dominio_dias` sai**; **o `qtdHrsSem` muda de significado a partir de 16/12/2026.** **(2)** **O perfil `esocial_evento` fica fechado:** **XML enveloped, RSA-SHA256, digest SHA-256, C14N, EndCertOnly, ICP-Brasil série A (A1 ou A3).** **(3)** **Perfis de procuração (1 a 9) e pré-validação do assinante.** **Q277-1 a Q277-3 abertas, com recomendação.** **Nada aplicado.**

- **D-N757 (04/12/2026): divisor de horas como parâmetro com vigência; alguns cargos mantêm 44 horas (documento 277, Q277-2 b).** Alberto: «Q277-2 - O divisor de horas deixar como parametro com vigencia, pois pode mudar antes o horista era 44 horas mudara para 2027 para 42 e depois muda para 40 mais para frente, porém tem cargos que vai ser matido ainda o 44 horas». **Conferido:** o dicionário já tem o multiplicador com vigência (`Cad_Rh_Parametro_Jornada`) e o divisor sai das horas semanais do contrato (44 = 220; 42 = 210; 40 = 200). **Proposta (entra no «consolidar»):** `ID_Cargo` e `Horas_Semanais_Padrao` opcionais no parâmetro; limite legal em parâmetro separado; **aviso, não bloqueio**, para cargo com 44 horas depois do limite novo. **Data do 42:** o texto da Emenda diz 16/12/2026; Alberto escreveu 2027, **a confirmar**. **Nova Q277-4.** **Nada aplicado.**

- **D-N758 (04/12/2026): quantidades de faltas e de atrasos que fazem perder o DSR são parâmetro; o ramo público tem cota de faltas abonadas sem comprovação (documento 277, Q277-2 a).** Alberto: «e com relação a quantidades de faltas e atrasos para perder o dsr, também ser parametro, pois empresas do ramo publico tem regras de numero de faltas que sao abonadas sem comprovacao». **Conferido:** `Minimo_Faltas_Semana_Perde_Dsr` já é parâmetro com vigência; **atraso não entra na regra; não há tolerância de atraso; o abono não tem cota nem referência estruturada ao comprovante.** **Proposta (próximo «consolidar»):** 3 campos de atraso e o regime do vínculo em `Cad_Rh_Parametro_Dsr`; **`Cad_Rh_Parametro_Abono`** (nova); **`ID_Ficha_Evento` em `Mov_Rh_Ponto_Abono`**; 2 domínios com vigência (`periodo_cota_abono`, `acao_excesso_cota_abono`). **Nova Q277-5.** **Nada aplicado.**

- **D-N759 (04/12/2026): todo envio e consulta ao eSocial aceita ambiente de teste (Produção Restrita) e oficial; oficial é o padrão (documento 277, Q277-3).** Alberto: «Q277-3 - O sistema tem que estar preparado sempre para o usuário se quiser testar o envio usar a parte da producao restrita e também a opçao de envio oficial, o oficial sempre seria o padrao no dia a dia, porém pode querer testar algo novo ou algo para ver o comportamento na producao restrita». **Conferido:** Reinf, documentos fiscais e Integra Contador já têm `Ambiente`; **o eSocial não tem.** **Proposta (próximo «consolidar»):** domínio `ambiente_envio` (`producao`, `producao_restrita`); `ID_Ambiente_Envio` obrigatório em `Mov_Esocial_Evento` e em `Mov_Esocial_Historico_Pedido`; **oficial sempre o padrão, sem preferência gravada; teste com permissão própria e faixa visível; isolamento** (teste não marca o fato como enviado, recibo de teste não vale, totalizadores de teste não entram, retificação só no mesmo ambiente, **só evento aceito em `producao` conta**); S-1000 de remoção só em `producao_restrita`. **Q277-3 respondida (leio como aprovação do desenho do histórico, com esta exigência). Correções minhas: `Cad_Esocial_Canal` não existe; procuração reaproveita `Cad_Procuracao` (`Cad_Procuracao_Perfil_Esocial` no lugar de `Cad_Certificado_Digital_Perfil_Procuracao`).** **Nova Q277-6 (Q270-8).** **Nada aplicado.**

- **D-N760 (04/12/2026): quem decide a perda do DSR é o RH (documento 277, Q277-2 a).** Alberto: «quem decide a parda do DSR é o RH». **Conferido:** `Mov_Rh_Dsr_Perda_Confirmacao` (D-N184) já guarda a confirmação do operador por semana. **Proposta (próximo «consolidar»):** a confirmação cobre atrasos (`Atrasos_Considerados`, `Minutos_Atraso_Considerados`), a quantidade (`Qtd_Dsr_Perdidos`) e uma justificativa; **`Maximo_Dsr_Perdidos_Semana` em `Cad_Rh_Parametro_Dsr` (vigência, inicial 1)**; permissões `confirmar_perda_dsr` e `manter_parametro_dsr` ao RH. **Leitura minha:** vale para quem confirma e para quem define a regra. **Q277-2 (a) respondida; fica só (c).** **Nada aplicado.**

- **D-N761 (04/12/2026): aprovadas as Q277-1 a Q277-6 com a recomendação (documento 277).** Alberto: «Q277-1 a 7 seguir com recomendacao». **Não existe Q277-7; li como as seis perguntas do documento.** **Aprovado:** (Q277-1) `ec141_art8` em `Motivo_Exclusao_Jornada`, mapeado para `tpRegJor` = 3 a partir de 16/12/2026, com aviso; (Q277-2 c) o RH decide o tratamento das cláusulas coletivas incompatíveis, com o contador consultado; (Q277-3) histórico pelo ZIP e pelo webservice, com os limites em parâmetro; (Q277-4) o cargo é o nível mais específico da jornada; (Q277-5) atraso na regra do DSR com tolerância, regime como nível, `Cad_Rh_Parametro_Abono` e `ID_Ficha_Evento`, ação no excesso `bloquear` e atraso vazio como valor inicial; (Q277-6) arquivo de teste importado só como registro de `producao_restrita`. **Entra no próximo «consolidar»; nada aplicado.**

## 10. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

## 11. Fontes e limites

**Lidos:** MOS S-1.3 consolidado até a NO 13/2026 (base), NO 12 e NO 11 retificada (versões anteriores; as diferenças não afetam este documento); Leiautes S-1.3 (NT 07/2026 rev. de 20/10/2026); **Nota Técnica S-1.3 nº 07/2026 revisada (24/09/2026)**; **Manual de Orientação do Desenvolvedor v1.16 (08/2026)**; **Pacote de Comunicação v1.6 e v1.6-Alfa** (WSDL e XSD; **diferença só no padrão do `nrInsc`**); **Manual do Usuário Web Geral (21/11/2023)**; **Mensagens do Sistema v2.5 (30/04/2026)**; **lista de entes federados** (CSV); **EC 141/2026 no Planalto** (resumo fiel por agente de leitura; **o próprio site avisa que não substitui o DOU**).
**Limites:** **não conferi o MOS do S-2205, S-2299 e S-1210 por inteiro** (só os trechos de jornada, mudança de CPF e reembolso); **o manual Web é de 2023**, **os limites da tela são `provisorio`**; **o webservice de histórico não foi testado**; **não li a página do gov.br de assinatura digital e procuração** (o MOS aponta para ela); **parecer jurídico sobre a EC 141 não foi feito**; **A1 ou A3 continua sem resposta.**

*Fontes web: [EC 141/2026, Planalto](https://planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc141.htm).*

# Origem: documento 288, seção 2

*Texto inteiro e sem alteração da seção 2 do documento 288, versão 6 (os títulos descem um nível). As outras seções do 288 estão nos destinos MO-03 e MO-04. Data da origem: 07/12/2026.*

## 2. As respostas sobre o eSocial

| Pergunta | Sua resposta | O que fica decidido |
|---|---|---|
| **Q270-8** | «Seguir com a recomendação, não importar nada da produção restrita» | **(a)** **Barrar todo evento com `tpAmb` diferente de 1** (2, 7, 8 e 9) nas **cinco tabelas** (S-1000, S-1005, S-1010, S-1020 e S-1070), com `xml_fora_do_esquema` e a mensagem «evento de ambiente de teste (`tpAmb` diferente de 1): não é o eSocial real». Vira a **RM10**. **Sem valor novo de enumeração e sem campo.** As amostras de produção restrita que você tem **não importam**. |
| **Q270-9** | «Correto» | **(a)** **Aceitar a alteração de S-1000 como primeira versão** quando o ERP não tem versão do empregador, com o aviso «inclusão não importada (envio pela Justiça do Trabalho ou histórico anterior ao ERP)». **Muda a RM3.** O dicionário **não** muda. |
| **Q270-10** | «Correto» | **Aprovadas as conferências do Anexo II** no S-1000 (natureza que não pode ser empregador; `classTrib` 70 e 85; administração pública só 80, 85 e 99; validade futura como **aviso**). Viram a **RM11**; as três primeiras barram só quando a natureza é conhecida. Sem campo novo. |
| **Q274-1** | «Correto» | **Aprovadas as conferências das Tabelas 12 e 22 no S-1020** (tipo de lotação × classificação; FPAS × classificação; tipo 08 = 680/0131; **aviso** para terceiros 0067, 0071 ou 0075 com vigência a partir de 05/2026), **guardadas em duas entidades de consulta com vigência**, não no código. Viram a **RL7** do documento 265. **Entra na próxima consolidação: 2 entidades e cerca de 10 campos.** Os campos exatos eu escrevo no desenho da consolidação. |

**Efeito prático:** a revisão 72 terá estas duas entidades de consulta (Q274-1) além do que for aprovado nas seções 3 e 4. A RM3, a RM10, a RM11 e a RL7 são regras de importação, e entram nos documentos 263 a 270 na mesma consolidação.

