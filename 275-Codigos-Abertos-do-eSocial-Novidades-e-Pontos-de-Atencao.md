# Códigos abertos do eSocial (`sped-esocial` e `esociallib`): novidades e pontos de atenção — Documento 275

*Você pediu para **ler os códigos abertos** e ver **se há novidade e algo a que devemos nos atentar**. **Li os dois pacotes**: o `esociallib` (Python, KMEE/erpbrasil, versão 0.1.3, MIT) e o `sped-esocial` (PHP, nfephp-org). **A conclusão curta:** as duas bibliotecas **não trazem regra nova** (são geradoras de XML, validadoras e transmissoras, **e os esquemas delas estão atrás dos oficiais que você mandou**); **mas a comparação com os esquemas oficiais mostrou lacunas reais no dicionário** (seção 3, a mais urgente: **tipos de jornada 13 a 19, com regra que passa a valer em 16/12/2026**) e **duas novidades de comunicação** (seção 4). **Nada foi aplicado ao dicionário** (revisão 67: 1.289 entidades, 15.169 campos, 3.846 referências). **Perguntas novas: Q275-1 e Q275-2.***

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 68 (04/12/2026; documento 278; D-N762): tudo o que este documento deixou como «nada aplicado» e foi aprovado (Q275-1, Q275-2 e a regra D-N752) entrou no dicionário: tipos de jornada 13 a 19 e tempo parcial como domínios com vigência, datas e listas citando parâmetro, histórico e ambiente do eSocial.*

*Versão 2 (04/12/2026): **as duas perguntas foram respondidas.** **Q275-1: aprovada, e você fixou a regra de que tudo que tem validade é parâmetro com vigência** (D-N752): **os tipos de jornada 13 a 19 entram como domínio com vigência, e as datas e limites saem do texto das regras** (documento 276, seção 5). **Q275-2: você pediu para conferir se o assinador é o mesmo e deixá-lo num lugar único** (D-N753): **o certificado já é único; o assinador passa a serviço único com perfis** (documento 276, seção 6); **a leitura do histórico fica na opção (b)**. **Nada aplicado.***

# 1. Resumo

1. **Os dois códigos são geradores, não fonte de regra.** O `esociallib` monta o XML a partir de um dicionário Python (`builders/s_XXXX.py`, 37 eventos), valida contra o XSD, e delega assinatura e transmissão a outras bibliotecas; o `sped-esocial` faz o mesmo em PHP (fábricas por evento, assinatura e envio SOAP). **Nenhum dos dois traz o texto das regras do manual.**
2. **Os esquemas deles estão defasados.** Os XSD do `sped-esocial` (pasta S-1.3) **batem com o pacote de 01/12/2026 nas tabelas** (S-1000, S-1005, S-1020 e S-1070 idênticos; S-1010 com 2 linhas de diferença) **e perdem para os pacotes de 14/12/2026 e 18/01/2027**: o `tipos.xsd` deles **tem 314 linhas de diferença**, todas de novidade que **só existe no oficial**. **Não usar os pacotes abertos como fonte de esquema ou de regra.**
3. **Lacunas reais no dicionário, achadas por essa comparação (seção 3):** **tipo de jornada** (códigos **13 a 19** e a regra de **16/12/2026**), **origem do reembolso do plano de saúde** (valor **3**), **mudança de CPF no desligamento** (`indCPFDesvinc`) e **data mínima 1890**.
4. **Novidade 1:** o eSocial tem **serviço de consulta e de download de eventos já transmitidos** (comunicação v1.5.0), por identificador e por recibo (seção 4.1). **Nenhum documento fala disso.**
5. **Novidade 2 (de atenção):** **as duas bibliotecas discordam sobre o algoritmo da assinatura** (SHA-1 e SHA-256) (seção 4.2).
6. **As tabelas CSV do `esociallib` batem com o Anexo I da NT 08** (conferi as Tabelas 12 e 22), **com a vigência incluída** (seção 5).

# 2. O que li

- **`esociallib` (Python):** `README.md`, `common_mixin.py`, `validators.py`, `transmissao.py`, `utils/id_generator.py`, o builder do S-1000 (`builders/s_1000.py`) e a lista dos demais builders, e as **tabelas oficiais em CSV** (`tabelas/`, 60 arquivos, incluindo as Tabelas 04, 08, 10, 11 e 24 da numeração antiga). **Não li** os builders dos outros 36 eventos linha a linha.
- **`sped-esocial` (PHP):** `README.md`, `EVENTOS_S_1_3.md`, `CHANGELOG.md`, `src/Tools.php` e `src/Common/Tools.php` (grupos de lote, limite de 50, assinatura), `src/Common/Factory.php` (assinatura), a pasta `schemes/v_S_01_03_00` e a pasta `schemes/comunicacao` (cinco versões do protocolo de comunicação). **Não li** os 63 arquivos de fábrica de evento.
- **Comparação:** os esquemas das duas bibliotecas contra os três pacotes oficiais S-1.3 que você mandou (01/12/2026, 14/12/2026 e 18/01/2027), arquivo a arquivo (`diff`) e, no `tipos.xsd`, tipo a tipo.

# 3. Lacunas do dicionário que a comparação mostrou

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

# 4. Novidades que não estão em nenhum documento

## 4.1 Consultar e baixar do eSocial os eventos já transmitidos

A pasta `schemes/comunicacao/v1_5_0` do `sped-esocial` traz, **além do envio e da consulta de lote** (v1.1), **sete esquemas novos (e dois WSDL)**:

- **Consulta de identificadores de eventos** (três: **de empregador, de tabela e de trabalhador**): devolve **os identificadores (Id) dos eventos** já recebidos. A consulta de **tabela** aceita filtro por **tipo de evento**, **chave** (campo=valor) e **intervalo de datas**.
- **Solicitação de download** (**por Id** de evento, vários por pedido, ou **por número de recibo**): devolve **o XML do evento**, com o Id e o recibo.

**Por que importa:** hoje o desenho (documentos 263 a 270) **parte de um arquivo que o usuário traz**. **Esses serviços permitiriam ao ERP buscar sozinho o histórico de tabelas e de eventos do empregador** (por exemplo, na implantação de uma empresa que já está no eSocial), **alimentando o mesmo importador** (que já valida, mostra ocorrências e pede confirmação). **Limites:** exige **certificado digital do empregador** no ERP e **a transmissão com assinatura**, que **nenhum documento desenha**; **e eu só vi os esquemas**, **não o manual do desenvolvedor** (não sei limites de quantidade, prazo de retenção, nem se a versão 1.5.0 já está em produção). **Nada disso é urgente**; **Q275-2** pergunta se você quer o desenho.

## 4.2 As duas bibliotecas discordam sobre a assinatura

O `esociallib` diz que o eSocial **exige RSA-SHA1** (citando o Manual do Desenvolvedor v1.15). O `sped-esocial` assina com **SHA-256** (`OPENSSL_ALGO_SHA256`). **Não sei qual está certo para o S-1.3 e não vou decidir pelo código de terceiros.** **Quando o ERP for transmitir** (desenho que ainda não existe), **o manual do desenvolvedor atual decide**. **Fica como pendência, sem pergunta.**

## 4.3 Lote: 50 eventos e três grupos

As duas bibliotecas limitam o lote a **50 eventos** e exigem **um grupo por lote** (**1 eventos iniciais** = S-1000, S-1005, S-1010, S-1020 e S-1070; **2 não periódicos**; **3 periódicos**). **Consequência para a importação:** um arquivo de lote **real** de tabelas **pode misturar S-1000, S-1005, S-1010, S-1020 e S-1070**; o **documento 265 (Q265-5, D-N729) decidiu recusar lote misto** com a mensagem «importe o S-1010 em outro arquivo». **Está de acordo com o que você aprovou**; **só anoto que o arquivo real do grupo 1 costuma ser misto**, e o usuário terá de **dividir**. **Se isso atrapalhar na prática, digo como abrir a exceção, a seu pedido** (sem pergunta agora).

# 5. Tabelas de referência do `esociallib`

- O `esociallib` traz **as tabelas oficiais em CSV, com vigência** (`DtInicio`, `DtFim`), baixadas do portal do eSocial (`frontend.esocial.gov.br`). **Conferi duas contra o Anexo I da NT 08:** a **compatibilidade tipo de lotação × classificação (Tabela 12)** e a **de FPAS × classificação (Tabela 22; numeração antiga: 24)**. **Bateram em todos os pares**; **a única diferença é a classificação 08** (consórcio simplificado de produtores rurais), **que o CSV mantém com `DtFim` 31/12/2020** e o PDF **não lista**.
- **Para a Q274-1 (documento 274):** isso mostra que **existe fonte em formato de máquina, com vigência, para a Carga** das duas entidades de consulta propostas. **Não baixei nada do portal** (não fiz acesso), **e a cópia do `esociallib` é um retrato antigo**: **para a carga, vale refazer a partir da NT vigente**, não copiar a cópia.
- **A tabela de classificação tributária** do CSV traz também o **tipo de inscrição de cada classificação** (21 e 22 só CPF; as demais CNPJ): **é a conferência `tpInsc` × `classTrib` que o documento 270 já faz** (classificações 21 e 22 = pessoa física), **agora com fonte**.

# 6. Outras observações do código

1. **O builder do S-1000 do `esociallib` sempre grava `indOptRegEletron` (padrão 0).** **O esquema oficial proíbe esse campo a partir de 02/2026**: o que a biblioteca gera é **recusado** nos eventos novos. **Confirma a importância da conferência 5 do documento 270.** **O mesmo builder não cobre `dadosIsencao`, `infoOrgInternacional` nem `softwareHouse`**: é **incompleto**.
2. **O `Id` do evento carrega data e hora de geração** (`ID` + tipo de inscrição + 14 posições + `AAAAMMDDHHMMSS` + sequencial de 5; o esquema oficial aceita **letras nas 12 primeiras posições do CNPJ**). **Duas consequências:** **(a)** a conferência de **validade futura** (Q270-10, item 5; `REGRA_VALIDA_DT_FUTURA`) **pode usar a data do Id** (o dia em que o evento foi gerado) **em vez da data da importação** — **mais exata**; **(b)** **o CNPJ alfanumérico aparece em todo o esquema** (`[A-Z0-9]{12}\d{2}`, ou raiz de 8 posições `[A-Z0-9]{8}`): **a comparação «raiz do evento = raiz do participante da matriz» (RM2) e o cálculo do dígito verificador têm de aceitar letras**. **O dicionário já tratou o CNPJ alfanumérico na NF-e (NT 2026.004, documento 163)**; **não conferi que o campo de inscrição do lote e do evento do eSocial aceita letras**. **Regra fixada por você em 04/12/2026 (D-N751): o CNPJ sempre aceita letras**; a conferência do campo de inscrição do eSocial é minha (seção 8).
3. **Licença:** `esociallib` é **MIT**; `sped-esocial` é **LGPL/GPL/MIT** (três licenças). **O ERP não copia código deles** (a fonte de regra é o manual, o leiaute e o esquema): **se um dia quiser reaproveitar trecho, a licença se confere antes**.

# 7. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q275-1 — RESPONDIDA em 04/12/2026 (D-N752; documento 276, seção 5)** | **Tipo de jornada 13 a 19 e a regra de 16/12/2026** (seção 3, item 1): incluir **7 valores** em `Tipo_Jornada`, **as duas regras datadas** (proibir 13 a 19 antes de 01/12/2026; a partir de 16/12/2026, só 2, 7, 9 e 13 a 19) e a **mudança de CPF** na data de referência. **Sem campo nem entidade novos** | **Aprovar**, para o **próximo «consolidar»**: **a regra vale em 12 dias** e o motor de regras do documento 11 **não** a tem. Dicionário: **só valores de enumeração** (a contagem de entidades e campos **não muda**) |
| **Q275-2 — RESPONDIDA em 04/12/2026 (D-N753; documento 276, seção 6)** | **Desenho da leitura do histórico pelo webservice** (consulta de identificadores e download de eventos, seção 4.1), **alimentando o importador dos documentos 263 a 270**. **(a)** abrir o desenho **agora**; **(b)** **depois** do desenho da transmissão e do certificado; **(c)** não abrir | **(b).** Depende de **certificado e assinatura**, que ainda não estão desenhados, e eu **só vi os esquemas**. **Pedido que não bloqueia:** o **Manual de Orientação do Desenvolvedor (MOD)** atual |

**Pergunta ao RH respondida (04/12/2026, D-N755):** **toda jornada tem vigência de início e fim, então a troca dos tipos 3 a 6 pelos 13 a 19 é nova versão do horário contratual** (documento 276, seção 5, item 5). **Não há mais pergunta às áreas.**

# 8. O que fica comigo (sem pergunta)

1. **Conferir `indOrgReemb`, `indCPFDesvinc` e a data mínima de 1890** no documento 11 e nos outros documentos de folha, e trazer o que faltar **junto com o desenho dos eventos do trabalhador** (D-N744; **MOS dos itens do S-2200, S-2205 e S-2206 ainda não lido**).
2. **Cumprir a D-N751 (CNPJ sempre aceita letras):** conferir que o campo de inscrição do lote e do evento do eSocial aceita letras e que o dígito verificador é calculado com letras (documentos 263 a 270 e 274).
3. **Refinar a Q270-10, item 5** (validade futura pela data do `Id`): **entra no texto do documento 270 (versão 7)** só se você aprovar a Q270-10.
4. **Pendências já abertas:** motivo 43 e carga de FPAS e terceiros (documento 274, seção 9); **regenerar o DDL e a auditoria** (o gerador foi perdido desde a revisão 66; declarado).

# 9. Decisões

- **Versão 2 (04/12/2026): D-N752 e D-N753** (respostas à Q275-1 e à Q275-2): **tudo que tem validade é parâmetro com vigência** e **assinatura digital num lugar único**. **Texto completo no documento 14 e no documento 276.**
- **D-N750 (04/12/2026): leitura dos códigos abertos do eSocial (`sped-esocial` e `esociallib`; documento 275).** Alberto pediu para ler os códigos abertos e ver novidades e pontos de atenção. **Resultado:** os códigos **não trazem regra**; os esquemas deles estão **atrás dos oficiais**; **a comparação mostrou lacunas no dicionário** (**tipos de jornada 13 a 19 e a regra de 16/12/2026: Q275-1**; reembolso de plano de saúde, mudança de CPF no desligamento e data mínima: a conferir); **novidade:** consulta e download de eventos já transmitidos pelo webservice (**Q275-2**); **atenção:** as bibliotecas discordam sobre a assinatura (SHA-1 ou SHA-256; decide o manual do desenvolvedor); as tabelas CSV do `esociallib` **batem** com o Anexo I da NT 08; o `Id` do evento traz a data de geração. **Nada aplicado** (revisão 67).

# 10. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

# 11. Fontes e limites

- **Os dois pacotes** (cópias que você enviou; não verifiquei a data nem a versão no GitHub). **Li** o que a seção 2 lista; **não rodei** nenhum código.
- **A comparação de esquemas** é **mecânica** (`diff` e leitura dos tipos); **a leitura do efeito sobre a Mlegate (seção 3) é minha**.
- **Não li o Manual de Orientação do Desenvolvedor**: o que digo da transmissão (50 eventos, grupos, assinatura, serviços de consulta e download) **vem dos códigos e dos esquemas**, **não do manual**.
- **Não acessei** o portal do eSocial: **as tabelas CSV são as do pacote**.

Próximos números: D-N756, contador C378 (a C377 está proposta no documento 274), documento 277, seções do doc 38 a partir de 1.58 (sem pergunta aberta de Alberto nos documentos 275 e 276), RM12 e Q270-11 (documento 270), Q274-2 (documento 274).
