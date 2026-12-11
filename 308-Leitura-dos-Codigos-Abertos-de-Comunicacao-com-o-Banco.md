# Leitura dos Códigos Abertos de Comunicação com o Banco — Documento 308

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Aprovado em 10/12/2026 («consolidar» de Alberto, D-N863; documento 314, revisão 80; documento 250, versão 54). Onde este documento diz «nada aplicado» ou «a escrever na versão 54», leia-se: as regras e as perguntas propostas aqui entraram no documento 250; o dicionário recebeu só os 7 campos descritos no documento 314 (e só o documento 313 os originou).*

*Alberto mandou 13 pacotes de código aberto de comunicação com bancos e pediu para ler e verificar se eles fecham os pontos em aberto com o banco (seção 1.54 do documento 38, documento 250 e resumo no documento 254). Este documento traz o resultado. **Nada foi alterado no dicionário e nenhuma pergunta saiu do documento 38**: o que está aqui é leitura minha de fonte de terceiros, para você corrigir. Código aberto não confirma o contrato nem o canal da Mlegate com cada banco; só o gerente, o contrato ou o manual do banco fecham.*

# 1. Resumo

**Nenhum dos pacotes fecha uma pergunta por inteiro.** Quase todas as perguntas em aberto são de contrato, canal e produto da Mlegate (o que ela tem, qual conta, qual convênio, qual meio de transmissão), e isso não está em código de terceiros. Mas **um pacote ajuda de verdade: o `brbank`** (Python, licença MIT, da KMEE, 2026). Ele traz, na pasta `docs`, um arquivo de dúvidas por banco, escrito sobre os guias oficiais públicos lidos entre 30/10 e 02/12/2026, com testes na homologação do Banco do Brasil e respostas reais do suporte do Bradesco (16/11/2026). Daí saem **respostas em parte** para a Q250-41 (Santander), a Q250-27 (c) (Banco do Brasil) e a Q250-24 (Bradesco), mais **cinco pistas novas** (seção 4) que o documento 250 não tem, pelo que busquei.

**Três pacotes não servem:** `azure-cnab-quickstarts` e `signy` (o `signy-main` e o `signy-main_1` são **idênticos**) usam «CNAB» no sentido de *Cloud Native Application Bundle* (Docker e Azure), não de Centro Nacional de Automação Bancária. O `Atari` é a API antiga de registro do Itaú (2017, `gerador-boletos.itau.com.br`), substituída pelas APIs atuais que o documento 250 já lê.

**Nubank e XP não aparecem em nenhum dos pacotes.** A Q250-12 e a Q250-75 seguem como estão.

**Os pacotes de CNAB** (`laravel-boleto`, `OpenCnabPHP`, `retorno-boletophp`, `boletosimples`, o wrapper do BRCobranca) **confirmam o que o documento 250 já leu nos manuais** (Caixa e Itaú com CNAB 240 e 400, cada um com os seus comandos; mapa de ocorrências da Caixa; Itaú 7744, 7788, 7777), e **dão um achado a conferir no Itaú** (CNAB 400 com Pix, seção 4). Não respondem ao código 10 do Itaú.

# 2. O que é cada pacote

| Pacote | O que é | Banco da Mlegate? | Serve? |
|---|---|---|---|
| `brbank-main` | Biblioteca Python de boleto e Pix por API; adaptadores de Itaú, Bradesco, BB, Caixa, Santander e outros; `docs/<banco>-duvidas.md` com fontes e dúvidas por banco | Itaú, Bradesco, BB, Caixa e Santander (não tem Nubank nem XP) | **Sim, o principal.** O README diz que só o Sicoob foi validado em sandbox, mas os documentos do BB dizem que a homologação do BB foi exercitada em 28/10/2026 (cobrança, Pix e pagamento em lote); o README parece desatualizado (leitura minha) |
| `laravel-boleto-master` | PHP; remessa e retorno CNAB 240 e 400 por banco (inclui os cinco), boleto e API só de Inter e Unicred | Cinco | **Em parte**: ocorrências e posições do CNAB |
| `OpenCnabPHP-master` | PHP; leiautes por banco em pastas B001 (BB), B033 (Santander), B104 (Caixa), B237 (Bradesco), B341 (Itaú) e outros | Cinco | Em parte, como conferência de posição |
| `retorno-boletophp-master` | PHP; só leitura de retorno (Sicoob 240, Bradesco 400, BB convênio 7, 400 genérico) | Bradesco e BB | Pouco |
| `boleto_cnab_api-master` | Wrapper REST do BRCobranca (Ruby); o código do BRCobranca em si não veio | Cinco, por trás | Pouco (só lista de bancos) |
| `boletosimples-docs-master` e `boletosimples-ruby-master` | Documentação e cliente do Boleto Simples (serviço de boletos); tabelas de ocorrência por banco e carteira | Cinco | Em parte: confirma CNAB 240 e 400 na Caixa e no Itaú |
| `banco-inter-api-skill-main` | Skill não oficial para a API do Banco Inter | **Não** (o Inter não está nos sete do D-N641) | Não |
| `Atari-master` | API antiga do Itaú (2017) | Itaú | Não (obsoleta) |
| `gocnab-master` | Biblioteca Go genérica de leitura e escrita de CNAB por marcação de posição; sem leiaute de banco | — | Não |
| `azure-cnab-quickstarts-main`, `signy-main`, `signy-main_1` | CNAB = Cloud Native Application Bundle | — | **Não** (outro assunto) |

Todos os pacotes úteis têm licença MIT. O `Atari` e o `boletosimples-docs` vieram sem arquivo de licença. Li o conteúdo **só como documentação**; nenhum código foi copiado nem executado.

# 3. Pergunta por pergunta

Legenda: **fecha em parte** = a fonte traz uma resposta, que **ainda precisa do banco** para valer para a conta da Mlegate; **confirma** = bate com o que o documento 250 já tinha; **não fecha** = nada nos pacotes.

## 3.1 Santander (Q250-41; fonte: `brbank/docs/santander-duvidas.md` e `santander-pagamento-duvidas.md`, guias oficiais lidos em 30 e 31/10/2026)

| Item | O que a fonte diz | Efeito |
|---|---|---|
| (a) endereço do token e mTLS | `POST /auth/oauth/v2/token`, no host `trust-open.api.santander.com.br` (produção) e `trust-sandbox` (teste); formulário com `client_id`, `client_secret` e `grant_type`, sem `scope`; cabeçalho `X-Application-Key` com o `client_id` nas demais chamadas; **mTLS sim**: o token dura **15 minutos** e fica amarrado ao certificado; certificado A1 ICP-Brasil, 2048 bits, validade de ao menos 30 dias, não autoassinado, com uso de autenticação de cliente TLS, um por ambiente (recomendação do banco) | **Fecha em parte** (leitura minha) |
| (b) horários, limites, chamadas | Boleto até 23:50 (o texto cita também 23:59 para o Santander; leitura incerta), arrecadação até 23:00, TED em dia útil das 6:30 às 16:55; tributo federal não paga em feriado nem fim de semana. Existe o erro 429, **sem número publicado**; o guia avisa que muitos `POST` de Pix sem o `PATCH` podem ser lidos como varredura e bloqueados | **Fecha em parte**: horários sim; limite de chamadas e limites por produto **não** |
| (c) data de pagamento | Agendamento **só em código de barras** (boleto, guia e concessionária); Pix e TED não levam data e **saem na hora** | **Fecha** (leitura minha) |
| (d) validade da consulta e cancelamento | O guia diz que se pode cancelar o pagamento `SCHEDULED`, mas o OpenAPI **não tem a rota**; TED paga pode voltar como `REJECTED` em até 3 dias úteis e boleto como `REFUNDED`. Quanto tempo a consulta vale: não diz | **Não fecha** |
| (e) `id` repetido | O `id` do cliente é opcional (UUID v4); **repetir dá erro**, não resposta idempotente: `30082` (boleto e guia), `40053` (Pix), `20002` (TED); um novo `POST` de boleto com os mesmos dados descarta o anterior. Por quanto tempo o `id` fica ocupado: não diz | **Fecha em parte**: o ERP deve **consultar** quando o `POST` repetir, em vez de reenviar |
| (f) webhook do DDA | Os guias trazem só o fluxo; sem formato de notificação nem assinatura (na cobrança, o webhook `WBHKPAGEST` **não tem assinatura**, mTLS opcional, e pode repetir: tratar pelo `notification-uuid`) | **Não fecha** (DDA) |
| (g) tabela de códigos de rejeição | Os guias públicos do portal têm tabelas de erro (`_errorCode`, `_errors[]`), mas **não vieram nos pacotes**, só alguns códigos soltos (30053, 30149, 30076 e os de `id` repetido) | **Não fecha**; dá para ler no portal do Santander, que é uma página que o navegador comum bloqueia (relato do `brbank`) |
| (h) `debitAccount` | Sem `debitAccount` o banco debita a **conta principal**; com ele, a conta de débito é a informada (agência de 4 dígitos, conta com DV até 12 posições). Se o Santander aceita **qualquer conta adicional** do workspace: não diz | **Fecha em parte**; segue com a Q250-40 (a) |

Do Santander saem também, para a **Q250-51 (d)** (workspace de cobrança, convênio, certificado): o convênio de cobrança precisa do parâmetro **«Entrada Online»** ligado (falar com o gerente), e em produção o acesso ao portal é com o usuário master da conta PJ e duplo fator. Continua sendo contrato da Mlegate.

## 3.2 Banco do Brasil (Q250-26 a Q250-29; fonte: `brbank/docs/bb-duvidas.md` e `bb-homologacao.md`, teste na homologação em 28/10, 21/11 e 02/12/2026)

| Item | O que a fonte diz | Efeito |
|---|---|---|
| Q250-27 (c) token, chave e mTLS | OAuth `client_credentials` com **`scope` obrigatório** (sem ele, `invalid_scope`); credencial em Basic ou no corpo (a homologação aceitou as duas); a chave da aplicação `gw-dev-app-key` vai como **parâmetro de consulta** em toda chamada de negócio, **junto** com o token; mTLS só nos endereços `mtls` (extratos, pagamentos em lote e Pix em produção, BB Pay), e **não** na cobrança. **A validade do token não aparece** | **Fecha em parte**: falta a validade |
| Q250-29 (a) certificado do webhook | Diz o mesmo que o documento 250 já leu: a partir de 04/11/2026 o certificado cliente do webhook de produção vem da PKI do BB e quem recebe deve incluir a cadeia nova; **em homologação o BB não dispara webhook** (só o portal simula o conteúdo) | **Confirma**; segue para alguém do BB |
| Q250-29 (b) `api-ip`, `api-extratos`, `api-bbpay` | Os endereços que o `brbank` usa são `extratos.mtls.api.bb.com.br`, `checkout.mtls.api.bb.com.br` e `api-pix.bb.com.br`; os três nomes da sua pergunta não aparecem | **Não fecha** |
| Q250-27 (b) baixa 1 e 2, código 10 | O `brbank` deixa de fora os estados 10, 11, 12, 14 a 19 e 21 da consulta (não sabe o que são) e só aponta 11, 12 e 16 como candidatos a liquidado | **Não fecha** |
| Q250-26 (e) PagBB | A API de **pagamentos em lote** do BB funcionou na homologação (boleto, guia, Pix e transferência entre contas BB, com aceite por linha e liberação depois). O contrato PagBB continua sendo da Mlegate | **Confirma** que a API existe; o contrato segue aberto |
| Q250-26 (c) e (d) retorno por API e extrato | O extrato v2 exige certificado de cliente até na homologação, e o `brbank` **não** o testou; a v1 estava marcada para sair do ar em 20/11/2026 | **Não fecha** |
| Q250-28 DDA | O BB **não tem API de DDA no portal** (leitura do `brbank`, 28/10/2026) | Informativo |

## 3.3 Bradesco (Q250-18, Q250-20, Q250-24; fonte: `brbank/docs/bradesco-duvidas.md` e `bradesco-pagamento-duvidas.md`, com respostas do suporte do banco em 16/11/2026)

| Item | O que a fonte diz | Efeito |
|---|---|---|
| Q250-24 (a) como o banco se autentica no webhook | O `brbank` relata que **o suporte do Bradesco não respondeu** como o banco se autentica ao chamar a URL. O que se sabe: o cliente manda um certificado SSL EV ou OV para `governancaapis@bradesco.com.br`, confia na cadeia do Bradesco e usa TLS 1.2 ou mais | **Confirma que segue aberto**; o procedimento do certificado já estava no documento 250 (seção 3.11.5) |
| Q250-18 produção | Em produção **cada cliente cria a sua organização, aplicação e credencial, com o próprio certificado**; o portal recusa a assinatura se o CNPJ do cadastro não tem relacionamento com o Bradesco. A API pode ficar fora do ar das 00:00 às 03:00; o token dura 1 hora | **Confirma**; contrato segue com a Mlegate |
| Q250-20 DDA e Pix Automático do Bradesco | Nenhum dos dois aparece no `brbank` | **Não fecha** |
| Status do título (consulta da cobrança) | O suporte respondeu em 16/11/2026: o `codStatus` **51** é pago por QR Code; o **65** é transferido para desconto (carteira 28); o **73** só tem o rótulo «dev. fundos receb./cobrança»; os **56**, **66 a 72** seguem sem resposta (pago ou baixado?). Não achei essa tabela no documento 250 (a busca por `codStatus` não deu resultado) | **Pista nova** (seção 4) |

## 3.4 Itaú (Q250-16, Q250-49, Q250-61, Q250-68; fonte: `brbank/docs/itau-*.md`, `laravel-boleto`, `OpenCnabPHP`)

| Item | O que a fonte diz | Efeito |
|---|---|---|
| Q250-49 (d) código 10, «baixa por ter sido liquidado» | O `laravel-boleto` apenas repete o texto e **conta o 10 como liquidação, junto com 06, 07, 08 e 59**; não distingue quando o 10 vem depois do 06. No pagamento por API, o ACBr (lido pelo `brbank`) trata o motivo «Baixa por ter sido liquidado» também como liquidado, em fonte única | **Não fecha**; a R109 (10 só é informativo se já houve 06 ou 08) segue como leitura sua do manual, e a biblioteca **contaria em dobro** |
| Q250-49 (d) 7744, 7788, 7777, 9999 | Nenhum pacote os trata | **Não fecha** (já respondido por você, R131) |
| Q250-16 (b) `AGND`, `NTAG`, `RIFL` | Não aparecem em nenhum pacote; o `brbank` não implementa o Pix Automático | **Não fecha** |
| Q250-16 (c) dados complementares do pagador | Nada | **Não fecha** |
| Q250-68 meio do CNAB 240 | Nada (as bibliotecas só geram o arquivo) | **Não fecha** |
| Itaú, API de pagamento | O `brbank` relata que a API do SISPAG hoje só inclui **Pix** (três fontes, **sem ter visto a especificação atual**), e que boleto, guia e TED ficam no CNAB; o documento 250 já trata o SISPAG assim | **Confirma** |
| Itaú, webhook de boleto | O cadastro e a autenticação estão descritos (`notificacoes_boletos`, `BAIXA_OPERACIONAL` e `BAIXA_EFETIVA`), mas **o corpo da notificação não** tem duas fontes concordantes | **Não fecha** |

## 3.5 Caixa (Q250-31 a Q250-38, Q250-56, Q250-76 a Q250-78; fonte: `brbank/docs/caixa-duvidas.md`, `laravel-boleto`, `OpenCnabPHP`, `boletosimples`)

| Item | O que a fonte diz | Efeito |
|---|---|---|
| Q250-76 (a) CNAB 240, 400 ou os dois | A tabela do Boleto Simples tem a Caixa com **remessa e retorno em 400 ou 240**, cada formato com **comandos diferentes** (a lista do 240 tem sustar protesto, 1018 e 1019; a do 400 **não tem nenhum comando de sustar protesto** e traz alteração de dias de protesto e de prazo de devolução, que o 240 não tem). Isso confirma a R154 e a «lacuna conhecida: o 400 não tem sustação» | **Confirma** (o que a Mlegate registra é dela) |
| Q250-76 (c) convênio de 6 ou 7 dígitos | O `laravel-boleto` usa **dois critérios na mesma biblioteca**: no CNAB 400, convênio **maior que 1.100.000** vai com 7 dígitos e layout 007, os demais com 6; no CNAB 240, o critério é só o tamanho (7 posições). Na linha do cabeçalho do 400 ele escreve **sempre «007»**, o que combina com a R155 (o driver envia sempre 007). Sem comentário nem fonte | **Não fecha**; é leve indício de que a faixa de 1.000.000 a 1.099.999 não tem uso, mas nada confirma (Q250-77 e) |
| Q250-76 (d) mapa de ocorrências do retorno 240 | A lista do `laravel-boleto` (37 códigos, de 01 a 62) **bate com a C044 que o documento 250 leu** (seção 3.20.2, 38 códigos); a única diferença é que a biblioteca não traz o **63** e traz os canais de liquidação só até o 14, sem os **61 e 62 do Pix** | **Confirma** a base da carga; não aprova a tradução, que é sua |
| Q250-77 (a) retorno do híbrido pago por Pix, (c) NSA depois do limite | Nenhuma regra: o NSA do 400 tem 5 posições (390 a 394) e a biblioteca não trata a virada | **Não fecha** |
| Q250-31 (a) erro 0089 | O `brbank` cita o mesmo erro «(89) OPERACAO NAO PERMITIDA - CEDENTE INFORMADO NAO POSSUI AUTORIZACAO PARA UTILIZAR SERVICO WEBSERVICE», e diz que a Caixa **não tem sandbox público**; o hash da autenticação é SHA-256 em base64, sem fonte oficial (duas implementações concordam) | **Confirma** |
| Q250-78, Q250-38, Q250-32, Q250-56 | O Pix Automático em CNAB 150 e os manuais que faltam não estão em nenhum pacote | **Não fecha** |

## 3.6 Nubank e XP (Q250-12, Q250-54, Q250-55, Q250-70, Q250-75)

Nenhum dos 13 pacotes menciona Nubank ou XP. **Não fecha.** (Os bancos do `boletosimples` são ABC, Ailos, Arbi, BRB, BB, BNB, Banese, Banestes, Banrisul, BIB, BNP, Bradesco, Caixa, Citibank, Credisis, Cresol, Daycoval, Inter, Itaú, Mercantil, Santander, Sicoob, Sicredi, Sofisa, Unicred e Uniprime; do `boleto_cnab_api`, 16 bancos, sem esses dois.)

# 4. Pistas novas (não estão no documento 250, pelo que busquei; leitura minha, a conferir no manual do banco)

1. **Itaú, CNAB 400 com Pix.** No `laravel-boleto`, o boleto com Pix sobe com o **movimento 71** (em vez de 01) e um **registro tipo 3** logo depois do tipo 1, com a **chave Pix em 77 posições** (posições 2 a 78). No retorno, o registro tipo 3 traz o **QR Code** (posições 2 a 391) e um **código de erro do Pix nas posições 392 a 394**: 001 valor maior que o máximo, 002 não compatível com o CNPJ, 003 chave inválida, 004 chave sem cadastro no DICT, 005 chave fora do CNPJ da conta, 006 emissão de QR Code não permitida, 007 data de desconto maior que o vencimento, 008 idLocation já usado, 009 location criada para cobrança com vencimento, 010 boleto com Pix não permitido com pagamento parcial, 011 não permitido para a carteira, 999 Pix não emitido por problema da plataforma. O documento 250 lê o CNAB 400 do Itaú de 2017, **anterior ao Pix**. Se a Mlegate quiser Boleto com Pix **por arquivo** no Itaú (R129 deixa o Pix como opção do usuário), esse é o ponto a pedir ao gerente: o manual do CNAB 400 com Pix.
2. **BB, instrução logo depois do registro.** O BB **recusa prorrogação, abatimento e baixa** em boleto registrado há **menos de 30 minutos**, com o erro `4923876.1` («boleto em processamento»); na homologação a janela passou de uma hora (registro às 12:50, recusa às 13:23, aceite às 14:30). A baixa e o abatimento são processados **de forma assíncrona** (minutos), e a consulta logo depois ainda mostra o estado antigo. Efeito possível no motor: tratar esse erro como **tentar de novo mais tarde**, não como rejeição. Busquei «30 minutos» e `4923876` no documento 250 e não achei.
3. **BB, protesto no registro.** O BB conta os dias de protesto em **dias úteis** (5 dias em 01/01/2027 deram 08/01/2027) e o convênio precisa ter protesto habilitado (homologação de 02/12/2026).
4. **Bradesco, tabela de status.** Os códigos **51** (pago por QR Code) e **65** (transferido para desconto, carteira 28) foram respondidos pelo suporte em 16/11/2026; os **56** e **66 a 73** seguem sem resposta. No Bradesco híbrido, o Pix aparece como «pago no dia» (13) em até 20 minutos e o título só é baixado no processamento da noite (depois vem o 51).
5. **Santander, Pix pago em boleto.** O boleto pago por Pix vira **«Baixado» na hora**, com a causa só no complemento; o texto exato que indica Pix **não está confirmado** (o `brbank` procura «pagamento via Pix» por fonte de terceiros, e avisa que se o texto real for outro, o título ficaria baixado sem liquidar). Quem paga por linha digitável no dia fica «Ativo» com complemento «Baixa Operacional» e só vira «Liquidado» em **D+1**.

# 5. O que isso muda

Nada no desenho e nada no dicionário: o documento 250 já cobre a arquitetura e **mantém** o canal por banco, o mapa de ocorrências por driver e a regra de reconsultar antes de liquidar (webhooks de Santander e do Pix BACEN **não têm assinatura**; quem autentica é o mTLS e a reconsulta). O efeito é de **perguntas**: onde a fonte responde em parte (Q250-41 a, b, c, e, h; Q250-27 c), a pergunta ao gerente **encolhe** para o que falta; e as cinco pistas viram, se você concordar, **perguntas novas ao banco** (Itaú CNAB 400 com Pix; BB e a janela de 30 minutos).

**O que eu proponho, para você decidir** (nada foi feito):

1. Manter todas as perguntas por banco abertas no documento 38, com uma nota curta nas linhas Q250-41, Q250-27 e Q250-24 apontando para este documento (**feito só a nota**, sem tirar a pergunta).
2. Aprovar as cinco pistas como perguntas novas (a Q250-79 ao Itaú, sobre o CNAB 400 com Pix; a Q250-80 ao BB, sobre a janela de 30 minutos), ou dispensá-las.
3. Dizer se a leitura «Santander: Pix e TED saem na hora, só código de barras agenda» pode entrar como regra do driver (leitura do guia oficial por terceiros; eu não consegui abrir o portal do Santander).

**Limites desta leitura.** (a) Os documentos do `brbank` descrevem guias oficiais **lidos por outra pessoa** em out/2026; não os abri no portal. (b) As datas dos guias (Santander «atualizado em 26 e 27/10/2026») batem com as do documento 250, mas o portal do Santander é uma página que bloqueia o navegador comum, e eu não tentei contornar. (c) As bibliotecas de CNAB avisam elas mesmas que cada banco exige **homologação** e que as versões do leiaute variam; o `retorno-boletophp` diz isso no README. (d) Li o conteúdo de 13 pacotes por amostragem dirigida (os arquivos dos bancos da Mlegate), não linha a linha.
