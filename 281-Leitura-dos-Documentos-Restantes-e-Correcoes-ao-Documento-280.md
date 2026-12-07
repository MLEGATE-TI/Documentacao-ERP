# Leitura dos documentos restantes e correções ao documento 280 — Documento 281

*Você escreveu **«ler todos os documento que não foram lidos»**. Li os documentos numerados que eu ainda não tinha lido nesta sessão (115, 138 a 270, mais 94 e o LEIA-ME), **comparando com o desenho da auditoria universal do documento 280**. O resultado mais importante é uma **correção**: o documento 280 descreveu as transmissões de forma incompleta e ignorou um prazo de guarda que já existe. **Nada foi alterado no dicionário**; este documento relata e propõe.*

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 69 (04/12/2026; documento 284; D-N770): as Q281-2 a Q281-5 aprovadas entraram pelo desenho do documento 282 (guarda do transmitido pelo `Cad_Obrigacao_Guarda_Arquivo`, régua comum de resultado, DeRE pelo envio e retorno). A Q281-1 foi detalhada no documento 283.*

# 1. Resultado em uma frase

**O documento 280 só olhou 8 das pelo menos 16 famílias de transmissão que o dicionário já modela, e por isso concluiu que «só 2 das 8 guardam o hash do que foi enviado».** Com as famílias que faltavam, **pelo menos 7 já guardam hash**, várias já têm retificação encadeada, recibo e retorno, e o registro único de transmissão que propus **duplicaria** campos que existem. Proponho trocar o registro único por **um catálogo que aponta para o que já existe** e completar só o que falta (seção 5).

# 2. O que li, e como (limites honestos)

A pasta tem **143 arquivos** (inclusive os que eu já tinha lido), na casa de 15 MB (o 250 sozinho tem 612 KB). **Não li todos linha a linha.** O que fiz:

| **Como** | **Documentos** |
|---|---|
| **Índice e contagem automática** (título, tamanho, ocorrências de hash, autoria, recibo, retorno, retificação) | todos os arquivos `.md` da pasta |
| **Leitura completa dos trechos que afetam o 280** | 250 (seções 4.1 a 4.7, 4.12 e 4.13: o motor bancário, a mensagem, o histórico da remessa, os campos de retorno), 252 (3.2 e 3.3: retorno do FGTS e guia), 259 (3.1 e 3.2: retorno por trabalhador e importação por lote), 222 (3.9 e 3.10: prazo de guarda), 94 (início: perfis) |
| **Busca dirigida (hash, autoria, guarda, rastreio) com leitura do contexto** | 167, 183, 192, 226, 227, 230, 241, 243, 246, 263, 265, 267, 268, 270 |
| **Só índice e contagem** (os assuntos não tocam o 280: regimes setoriais, combustíveis, automotivo, IPI, LC 214/225/227, bônus da CSLL, depreciação, estoque proativo e as consolidações de revisão 28 a 66) | demais |

**Não li inteiros:** o 250 fora das seções acima (as fontes dos bancos, as regras R1 a R109 e as perguntas), o 252 (resto), o 259 (resto), o 188 (440 KB, perguntas ao contador) e o 167 (150 KB, cobertura da EFD). **Posso ler esses a seguir**, se você quiser; o que li não indica nada nesses trechos que mude a conclusão, mas não afirmo que não haja.

# 3. O que achei

## 3.1. As transmissões que o 280 não listou

Medi o dicionário (revisão 68) procurando entidades com recibo, protocolo, hash, data de envio ou código de retorno: **64 entidades** têm algum desses campos. As famílias que o 280 omitiu:

| **Família** | **Entidades** | **O que já guarda** |
|---|---|---|
| **SPED: EFD ICMS/IPI, EFD-Contribuições, ECD, ECF** | `Mov_Escrituracao_Arquivo` (+ `Mov_Escrituracao_Arquivo_Validacao`, `Mov_Ecf_Periodo`) | Hash do arquivo gerado (`Hash`), **hash do recibo** (`Hash_Escrituracao`), arquivo assinado, certificado, **recibo**, **recibo anterior**, **hash do arquivo substituído**, `ID_Arquivo_Substituido`, número da versão, `Status`, resultado do validador, quem fechou e quando. **É a trilha mais completa do dicionário**, e o 280 não a viu. |
| **MIT / DCTFWeb (apuração)** | `Mov_Mit_Apuracao` | `Hash_Arquivo`, `Numero_Retificacao`, `ID_Apuracao_Anterior`, canal de envio, resultado da validação, protocolo de encerramento, `Status`. |
| **Bancos (CNAB e API)** | `Mov_Banco_Mensagem`, `Mov_Remessa_Bancaria` (+ `_Evento`), `Mov_Retorno_Bancario` (+ `_Item`) | **Idempotência** (`Chave_Idempotencia`), direção, tentativa, próxima tentativa, `Status` de 7 valores, código e descrição do retorno, corpo enviado e recebido como documentos, **`Hash_Arquivo`** na remessa e no retorno (recusa o mesmo retorno duas vezes), **histórico de situação da remessa** com o responsável e a mensagem que causou a mudança, e o **código bruto do banco** guardado no item (para que trocar o mapa de ocorrências não reescreva o que o banco disse). |
| **FGTS** | `Mov_Fgts_Guia` (+ `_Debito`), `Mov_Esocial_Retorno_Fgts` | Guia refeita (`ID_Fgts_Guia_Substituida`, situação `substituida`), origem da importação, retorno que **substitui o anterior** (`Situacao_Vigencia`, `ID_Retorno_Anterior`), XML do retorno inteiro, recibo de origem. Não há hash (a guia vem de relatório, sem API). |
| **Retornos do eSocial com dado** (S-5001, 5002, 5003, 5011, 5012, 5013) | `Mov_Esocial_Retorno_Trabalhador`, `Mov_Esocial_Retorno_Fgts`, `Mov_Esocial_Retorno` | O mesmo padrão: retorno novo da mesma chave vira `vigente` e o antigo `substituido`; liga ao evento enviado pelo recibo (`Numero_Recibo_Base`, `ID_Evento_Esocial`). |
| **Importação de arquivo (entrada)** | `Mov_Rh_Folha_Externa_Lote` (S-1000, 1005, 1010, 1020, 1070 e folha externa), `Mov_Carga_Tabela_Oficial`, `Mov_Duimp_Importacao`, `Mov_Ecf_Importacao_Bloco`, `Mov_Esocial_Historico_Pedido` | **Hash do arquivo** (o mesmo hash já importado barra), arquivo guardado, **usuário e data e hora**, situação, «tudo ou nada». O lote é o **autor lógico** de tudo que a importação criou. |
| **Outras** | `Mov_Cbs_Solicitacao` (hash do arquivo baixado), `Mov_Cooperativa_Listagem_Envio` (hash, recibo), `Mov_Simples_Declaracao_Anual` e `Mov_Mei_Declaracao_Anual` (recibo), `Mov_Doi_Declaracao` (recibo), `Mov_Documento_Fiscal_Entrega_Xml`, `Mov_Filial_Evento_Cadastral` (protocolo), `Mov_Dfe_Evento` (`Hash_Comprovante`, `Data_Hora_Hash`), `Mov_Documento_Fiscal` (`Hash_Xml` do XML autorizado) | Cada uma com um pedaço da trilha. |

**Correção da frase do 280.** Com estas, **guardam hash do que foi gerado ou enviado: SPED, Reinf, DCTFWeb, MIT, CBS, cooperativas e bancos (7)**; **não guardam: NF-e (transmissão), NFS-e, eSocial (evento), Simples e Integra Contador, DES-IF, FGTS**. A pergunta «qual o hash do que foi enviado?» tem resposta em **7 das 16 famílias**, só que **em campos de nomes diferentes** (`Hash`, `Hash_Arquivo`, `Hash_Evento`, `Hash_Xml`, `Hash_Escrituracao`).

**O ponto sobre os «sete jeitos».** O 280 dizia que o assunto estava modelado «de sete jeitos». São **mais de dez**, e **o jeito mais completo (SPED) e o mais disciplinado (bancos, com idempotência) ficaram fora da conta**. A conclusão de que falta uniformidade continua certa; a de que falta hash na maioria **não**.

## 3.2. O prazo de guarda já existe (e o 280 propôs outro)

O 280 propôs o parâmetro `auditoria_prazo_guarda_meses` (60, provisório). **Já existe, desde a revisão 45 (Q188-7, D-N584):** `Cad_Obrigacao_Guarda_Arquivo` (5 anos **da última transmissão aceita**, **reiniciado a cada retificação**, em todas as versões do período), `Mov_Escrituracao_Retencao_Fiscalizacao` (retenção sem prazo enquanto houver fiscalização) e, em `Mov_Escrituracao_Arquivo`, `Data_Descarte_Prevista` e `Retido_Por_Fiscalizacao`. Há ainda `Cad_Obrigacao_Decadencia` (a decadência do tributo, outro prazo). O fundamento legal segue aberto com o contador (C27).

**Consequência:** a trilha de auditoria **de um registro transmitido** deve seguir **o mesmo prazo e a mesma suspensão por fiscalização** do arquivo. Para o resto (alterações comuns), o parâmetro do 280 continua útil, mas **não deve ser uma segunda regra para o mesmo assunto**.

## 3.3. A autoria de negócio também usa `Participante`

No 250, o histórico da remessa (`Mov_Remessa_Bancaria_Evento`) usa `ID_Participante_Responsavel`, e no `Mov_Mit_Apuracao` também. O 280 só contou os campos `ID_Usuario…` (74 campos, 71 entidades). **Há autoria escrita com `ID_Participante_…` que a contagem não pegou.** Não muda o desenho (são fatos de negócio e ficam), mas o número «74» é **parcial**; refaço a contagem se você aprovar o 280.

## 3.4. O que confirmou o 280

| **Ponto do 280** | **O que achei** |
|---|---|
| Autoria automática (agente) | O lote de importação (`Mov_Rh_Folha_Externa_Lote`) já guarda **usuário, data e hora, hash e situação**; o tipo de agente `importacao` e o `ID_Evento_Correlacao` apontando para o lote **encaixam** sem mudança. |
| «Guardar o que o outro lado disse como veio» | O 250 já aplica: `Codigo_Bruto_Banco` e `Motivo_Baixa` copiado do mapa. O `Valor_Cifrado`/valor anterior do 280 segue a mesma ideia. |
| Retorno novo substitui o anterior sem apagar | Padrão do eSocial e do FGTS (`vigente`/`substituido`). O 280 (recusa tratada por **novo envio** que aponta para o anterior) é **compatível**. |
| Lacuna de auditoria geral (nº 12 do 246, 35%) | Confirmada: só existem `Mov_Acesso_Dado_Sensivel` e `Mov_Motor_Regra_Aplicacao_Log`, mais históricos por assunto. |
| DeRE sem entidade de declaração | Continua (Q198-12); o 94 só repete que o perfil é «previsto». |

# 4. Os resultados de cada família não são iguais

O 280 propunha 6 resultados comuns (aceita, aceita com ocorrência, recusada, falha de comunicação, expirada, aguardando retorno). As listas **que já existem**: `Mov_Banco_Mensagem.Status` (pendente, enviada, aceita, rejeitada, erro transiente, erro definitivo, **duplicada**), `Mov_Dfe_Transmissao.Situacao` (7), `Mov_Esocial_Evento.Status` (6), `Mov_Reinf_Evento.Status` (8), `Mov_Dctfweb_Declaracao.Status` (7), SPED `Status`. **Valores que o 280 não tinha e que existem:** `duplicada` e `erro_transiente` com **próxima tentativa** (bancos), **recibo recebido e arquivo substituído** (SPED). Uma régua comum é possível **por tradução** (cada valor local aponta para um resultado comum), **não substituindo** o valor local, igual ao mapa de ocorrências do 250.

# 5. O que proponho mudar no 280 (nada aplicado)

| **Opção** | **O que é** | **Efeito** |
|---|---|---|
| **A. Manter o 280 como está** | Tabela única `Mov_Transmissao_Registro` (33 campos) e `Mov_Transmissao_Ocorrencia`, uma linha por envio. | **Duplica** hash, recibo, anterior e retorno de pelo menos 7 famílias; dois lugares para a mesma verdade, e o risco de divergirem. |
| **B. Catálogo + completar o que falta** (**recomendo**) | Em vez da tabela única: (1) **um catálogo versionado** `Cad_Transmissao_Familia` que diz, **por família**, qual entidade guarda o envio e **qual campo é** o hash, o recibo, o envio anterior, o resultado, o conteúdo e a origem, e **como o valor local se traduz** num resultado comum; (2) **painel único** de transmissões lendo o catálogo (a pergunta «qual o hash, de onde veio, o que respondeu, o que retifiquei» responde em qualquer família); (3) **completar só o que falta**: hash do enviado no eSocial, na NFS-e, no Simples/Integra Contador, no DES-IF e no FGTS; ligação `ID_Assinatura` para `Mov_Assinatura` onde a transmissão é assinada. | **Uma entidade nova** (o catálogo) e poucos campos, em vez de duas entidades grandes; **mantém** a verdade onde ela já está. Segue o seu padrão (D-N720: «sem entidade nova»; o 252 e o 259 repetem o padrão do retorno do eSocial). |
| **C. Misto** | Opção B e, **só para o que não tem entidade própria** (DeRE, depois do manual oficial), a tabela única. | Cobre a lacuna do DeRE sem duplicar o resto. |

**Os campos de autoria e a rastreabilidade (partes A e B do 280) não mudam.** `Mov_Rastreio_Vinculo` e `Cad_Rastreio_Relacao`, do 280, continuam, e o catálogo das famílias de transmissão é **um tipo de relação** dentro dele (o retorno aponta para o envio, o envio para a origem). **O parâmetro de guarda** passa a **obedecer** `Cad_Obrigacao_Guarda_Arquivo` para registro transmitido (seção 3.2).

**Não calculei as novas contagens** (entidades, campos, FK) da opção B; só o faço quando você escolher, porque dependem de quais famílias entram.

# 6. Perguntas para você

**Recomendação marcada em todas.**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q281-1 | **Registro único (opção A) ou catálogo (opção B/C)?** Isto **substitui a Q280-8**. | **B** agora; **C** para o DeRE quando o manual oficial vier. |
| Q281-2 | **O prazo de guarda da trilha de um registro transmitido** segue `Cad_Obrigacao_Guarda_Arquivo` (5 anos da última transmissão, reinício na retificação, suspensão em fiscalização), e o parâmetro de 60 meses fica **só para alteração comum**? **Ajusta a Q280-10.** | **Sim.** |
| Q281-3 | **Régua comum de resultado por tradução** (cada valor local aponta para um resultado comum, sem trocar o valor local)? | **Sim.** |
| Q281-4 | **Completar o hash do enviado** no eSocial, na NFS-e, no Simples/Integra Contador, no DES-IF e no FGTS, e ligar cada envio assinado a `Mov_Assinatura`? | **Sim**, no hash do conteúdo exato após a assinatura, como o 280 definiu. |
| Q281-5 | **Ler o resto** (250 fora do desenho, 252, 259, 188 e 167 inteiros) antes de você escolher? | **Não é necessário**; faço se você pedir. |

Se você disser **«seguir com as recomendações»**, o 280 passa à **versão 2** com a opção B (catálogo e campos que faltam), o prazo de guarda alinhado e as contagens recalculadas, **ainda sem aplicar** ao dicionário. As Q280-1 a Q280-7, Q280-9 e Q280-11 **não mudam**.

# 7. O que fica aberto

- **Respostas à Q281-1 a Q281-5** e às Q280-1 a Q280-7, Q280-9 e Q280-11 (documento 38, seções 1.58 e 1.59).
- Pendências anteriores: aceitar o 3.876 como contagem oficial das FK; os 45 domínios sem campo (prioridade: `motivo_baixa_titulo_bancario` e `tipo_chamado_portal`); as duas entidades `Mov_` isoladas; e as perguntas ao contador do 188.

**Próximos números: D-N765, documento 282.**
