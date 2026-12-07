# MO-02 Motor de Envio e Retorno Bancário, volume 1: desenho e fontes

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este é o **destino MO-02** do plano de concentração (documento 289): o **motor de envio e retorno bancário** (motor nº 35 do inventário, documento 246), com o **texto inteiro** do documento 250 (versão 53) e do documento 254. **Nenhum texto foi alterado**; a **numeração das seções do documento 250 foi mantida**, para que «documento 250, seção 3.18» continue valendo. Como o conjunto passa de 600 KB, ele é dividido em **dois volumes** (regra do plano: acima de cerca de 300 KB, divide-se por tema).*

# O que o motor faz

O ERP já sabe **o que** enviar ao banco (a remessa e o retorno, com os campos de cobrança e de pagamento). Este motor sabe **como**: quem fala com cada banco, com que credencial, por qual canal, o que fazer quando a resposta volta e como **não enviar duas vezes**. O módulo de Tesouraria **não conhece banco**: pede «registrar título», «instruir», «pagar» e «receber retorno», e um **driver** por banco e canal (CNAB 240, API, Pix, Pix Automático, DDA, Open Finance, agregador) faz o trabalho. A credencial fica no **cofre cifrado** e a tradução dos códigos do banco fica numa **tabela com vigência**, não no código. **Nada é pago ou enviado sem a régua de aprovação do ERP.**

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | Motor nº 35 (documento 246), parcial 65% no inventário |
| **Bancos** | Bradesco, Itaú, Caixa, Banco do Brasil, Santander, Nubank e XP (Q250-1); a Celcoin entra como agregador |
| **No dicionário** | Aplicado na revisão 56 e seguintes (documentos 253, 255 a 258, 260 a 262, 285 e 286); o que ainda é proposta está marcado no texto |
| **Perguntas em aberto** | **37**, por banco, na seção 7 do volume 2 (Q250-12 a Q250-78) e agrupadas por banco na seção 12 (documento 254) |

| Volume | Conteúdo | Seções do documento 250 |
|---|---|---|
| **Volume 1** | Notas de versão, resumo, fontes lidas e o desenho (entidades e fluxos) | Notas de versão, 1, 2, 3 e 4 |
| **Volume 2** | Regras, o que fica fora, perguntas, decisões, o que mudou no «consolidar», fontes e limites, e as dúvidas por banco (documento 254) | 5 a 11 e a seção 12 (documento 254) |

# Origem: documento 250 (versão 53), notas de versão

*Título original: Desenho do Motor de Envio Bancário (motor nº 35) — Documento 250 (versão 53).*

*Você pediu o levantamento das documentações dos bancos (APIs, CNAB e Febraban) e, com base nelas, o início do desenho do motor de envio bancário. Este documento é o desenho **aplicado na revisão 56 do dicionário** (versão 16, «consolidar» de 23/11/2026: documento 253; a revisão 55 tinha 1.249 entidades e 14.529 campos, e a 56 tem **1.265 entidades e 14.871 campos**) e **completado na revisão 58** (versão 34, «consolidar» de 24/11/2026: documento 256; **mais 1 entidade e 6 campos**, `Cad_Cobranca_Parametro`, e o valor `debito_veicular`: **1.269 entidades e 14.934 campos**). O que é interpretação minha está marcado como "leitura minha". **O levantamento tem limites importantes** (seção 11): a maior parte dos portais oficiais dos bancos não pôde ser aberta, e o que li são manuais de alguns bancos, páginas de fornecedores de software e documentos do Banco Central.*

Mlegate · Alberto Beyeler · Novembro de 2026

*Versão 2 (18/11/2026): você respondeu a Q250-1 (os bancos da Mlegate são **Bradesco, Itaú, Caixa Econômica, Banco do Brasil, Santander, Nubank e XP**; D-N641). Acrescentei o levantamento de **Nubank e XP** (seção 3.5), o quadro dos sete bancos (seção 3.9) e a ordem proposta dos drivers (seção 4.15). Nenhuma entidade mudou.*

*Versão 3 (18/11/2026): você enviou cinco arquivos do **Itaú for Developers** (a API de boletos v3 e a coleção do Postman, a API de Pix recebimentos v2, a API de Pix Automático e uma página do portal em PDF) e perguntou se ajudam. **Ajudam para cobrança e Pix; não trazem pagamento, tributo, DDA nem CNAB.** É a primeira documentação oficial de banco do levantamento (seção 3.10). Corrigi o que as fontes secundárias diziam do Itaú (há webhook de baixa e há sandbox) e o desenho ganhou o que o Itaú mostrou que faltava: **o webhook do canal** (seção 4.16), **os dados de cobrança do item** (protesto, negativação, validade e pagamento divergente; seção 4.17), o endereço da API e do token no canal, **cinco campos** na recorrência do Pix Automático e o código bruto de 30 posições. **Tudo é proposta; nada foi aplicado.***

*Versão 4 (19/11/2026): você enviou **21 arquivos** do Itaú for Developers (emissão e instrução de boleto, Boleto com Pix, consulta de detalhe, extrato da carteira, Pix regulatório v2, **Pix Automático completo**, SISPAG, Saque e Troco, mais as coleções do Postman). Agora o Itaú tem **três coisas que a versão 3 dizia faltar**: a API vigente de Pix, o ciclo inteiro do Pix Automático e o pagamento de Pix. **Continuam faltando** pagamento de boleto, tributo, TED e folha, o DDA, o extrato da conta e o CNAB 240 (seção 3.10). O desenho mudou pouco: **1 entidade nova** (`Mov_Pix_Recorrencia_Tentativa`, 9 campos, seção 4.18), o estado da cobrança do Pix Automático passou para o do Itaú, a recorrência ganhou 4 campos, o webhook do canal ganhou 1 campo e 2 tipos, e o item de remessa ganhou o identificador do banco. **+14 campos** no total sobre a versão 3; seis regras novas (R32 a R37) e duas perguntas novas (**Q250-16 e Q250-17**). **Tudo é proposta; nada foi aplicado.***

*Versão 5 (19/11/2026): você enviou a documentação do **Bradesco** (dez arquivos do portal Bradesco Developers, quatro repetidos): **cobrança v1.6.4**, **Pix recebimento / QR Code v1.1.1**, **Pix transferências v1.0.3** (pagamento de Pix) e os manuais de **autenticação mTLS**. É a segunda documentação oficial do levantamento (seção 3.11). Você indicou que todos os manuais estão na página de produtos do portal, **mas a minha ferramenta foi recusada por ela**; peço os PDFs que faltam (Q250-20). **Continuam sem documentação:** pagamento de boleto, tributo, TED e folha (Multipag e CNAB 240), DDA, extrato, saldo e Pix Automático. O desenho mudou pouco: **nenhuma entidade nova** e **+19 campos** (15 nos dados de cobrança do item, 3 no item de retorno e 1 na matriz de capacidades), mais um estado do webhook do canal (`aguardando_banco`). Regras novas: **R38 a R46**; perguntas novas: **Q250-18 a Q250-21**; decisão proposta: **D-N644**.*

*Versão 6 (19/11/2026): você enviou **mais oito manuais do Bradesco** (TED, tributos e contas de consumo por código de barras, saldo e extrato, cobrança com QR Code, débito automático de arrecadação, débito veicular do PR e de MG e o guia do portal sobre a cobrança), o guia **"Primeiros passos"** e **sete arquivos de certificados públicos** do banco (seção 3.12). O Bradesco passa a ter documentação de **TED, tributo, extrato e saldo e boleto híbrido**; continuam sem documentação o **pagamento de boleto de cobrança, o Multipag e o CNAB 240, o DDA e o Pix Automático** (Q250-20). O desenho ganhou **1 entidade** (os certificados do banco, que vencem a partir de **16/01/2027**) e **22 campos**: 12 na entidade nova, 3 na matriz, 1 nos dados de cobrança, 2 no item de remessa, 1 no item de retorno e 3 no extrato. Regras novas: **R47 a R52**; perguntas novas: **Q250-22 a Q250-25**; decisão proposta: **D-N645**.*

*Versão 7 (19/11/2026): você enviou **17 arquivos do portal Developers do Banco do Brasil** (formato OpenAPI: cobrança, Pix com Pix Automático, extrato, PagBB, BB Pay, validação de contas, fundos, quatro APIs de arrecadação e débito e cinco seguros) e **16 compactados de certificados públicos** do banco (seção 3.13). É a **terceira documentação oficial** do levantamento. O BB passa a ter documentação de **cobrança com Pix no boleto e webhook de baixa, Pix e Pix Automático, extrato e pagamento de Pix em lote com liberação**; continuam sem documentação o **pagamento de boleto, tributo, TED e folha, o DDA e o CNAB** (Q250-27). A fonte secundária errava em três pontos (o BB tem Pix isolado, tem homologação e sandbox e a API oficial altera o valor do boleto). O desenho **não ganhou entidade** e ganhou **21 campos**: 3 no canal, 2 na matriz, 4 nos dados de cobrança, 2 nos certificados, 1 na remessa, 4 no item de retorno e 5 no extrato, mais valores novos em seis enumerações. Os certificados mostram que os de produção das pastas "até" **já venceram** (29/10 a 01/11/2026) e que o webhook passou, em 04/11/2026, para a **autoridade do próprio banco**; os próximos vencimentos são **27/12/2026, 01 e 02/01/2027 e 22/01/2027**. Regras novas: **R53 a R61**; perguntas novas: **Q250-26 a Q250-30**; decisão proposta: **D-N646**.*

*Versão 8 (19/11/2026): você enviou **quatro PDFs da Caixa**, sem texto, e um deles veio **repetido**: o manual de **cobrança por webservice SOAP/XML** (MO 38.239, janeiro de 2023), o manual técnico da **API do Pix Automático** (v3.0, duas cópias idênticas) e o **manual do FGTS/eSocial de 2018**, que **não é de cobrança nem de pagamento** e leio como histórico (seção 3.14). É a **quarta documentação oficial** do levantamento. A Caixa passa a ter documentação de **cobrança** (registro, alteração, baixa e consulta por SOAP, boleto simples e híbrido, **autenticação por hash na própria mensagem, sem segredo**, horários diferentes por operação) e de **Pix Automático** (OAuth mais `apikey`, sem rajada, testes obrigatórios). **A cobrança da Caixa não tem webhook nem retorno de liquidação pelo webservice: o manual manda implementar também o CNAB** (retorno consolidado do dia e outro a cada 15 minutos), e **o manual do CNAB não veio** (Q250-32). Continuam sem documentação o CNAB de cobrança, o CNAB 750, o pagamento (boleto, tributo, TED e folha), o extrato, o DDA e a API Pix comum. O desenho **não ganhou entidade** e ganhou **13 campos**: 1 no canal, 4 na matriz e 8 nos dados de cobrança (3 do que a Caixa pede e **5 dos dados do boleto que o banco devolve**, que o desenho das versões 3 a 7 não tinha onde guardar), mais valores novos em duas enumerações. Regras novas: **R62 a R73**; perguntas novas: **Q250-31 a Q250-36**; decisão proposta: **D-N647**.*

*Versão 9 (19/11/2026): você enviou **mais dois PDFs da Caixa**, também sem texto: a **especificação de emissão de boleto com código de barras e QR Code** (MO 67.119, versão 014, outubro de 2022) e o **documento técnico do Convênio Pix Automático** (MO 38503, versão 002, vigência de 04/07/2025), que traz o lado do contrato e das regras que o manual da API (versão 8) não tinha (seção 3.15). Do **boleto** vêm a **validação das amostras** antes de imprimir, os tipos de boleto, o nosso número, o código de barras, a linha digitável e o **fator de vencimento, que voltou a 1000 em 22/02/2025** (vale para todos os bancos). Do **Pix Automático** vêm a contratação, o ciclo da recorrência, a antecedência de 2 a 10 dias, as janelas de liquidação, a retentativa, os prazos de cancelamento, os estados e o **risco de suspensão do convênio por ação em massa**. **Continuam sem vir** o CNAB de cobrança e de retorno, o CNAB 750 (o convênio manda buscar o leiaute no Banco Central) e o pagamento. O desenho **não ganhou entidade** e ganhou **5 campos** (1 no canal, 2 na matriz, 1 na recorrência e 1 na cobrança agendada). Regras novas: **R74 a R83**; perguntas novas: **Q250-37 a Q250-39**; decisão proposta: **D-N648**.*

*Versão 10 (19/11/2026): você enviou **um arquivo do Santander**, `document.yaml`: a especificação OpenAPI da **API de pagamentos, o "Payment Hub"** (versão 1.1.7, 25 caminhos e 42 operações), com **boleto, conta de consumo e tributo por código de barras, Pix, TED, tributo por campo (GARE, DARF e GPS), IPVA de SP e MG, DDA e Pix por Open Finance** (seção 3.16). É a **primeira documentação oficial do Santander** e a **quinta** do levantamento. O modelo é o de um **"workspace"** (a conta de débito principal, as adicionais e as chaves de cada produto) e **todo pagamento tem duas etapas: uma consulta que valida e devolve os valores atualizados, e uma confirmação**; **não há webhook de pagamento** (só o DDA tem), **não há cancelamento** e o arquivo **não traz horários, limites, códigos de erro, o endereço do token nem o certificado**. **Cobrança e Pix de recebimento do Santander não estão neste arquivo.** O desenho **não ganhou entidade** e ganhou **15 campos** (1 no canal, 1 na matriz, 2 no item de pagamento, 6 no tributo e 5 no DDA; a versão 10 entregue dizia 16 e 7, por um campo repetido que a versão 11 tirou, seção 3.17.1), mais o valor `sandbox` em `Ambiente`. Regras novas: **R84 a R94**; perguntas novas: **Q250-40 a Q250-42**; decisão proposta: **D-N649**.*

*Versão 11 (19/11/2026): você enviou **33 manuais de CNAB do Bradesco** (em três remessas; o último pedido foi "todos de cnab do bradesco"): cobrança em **CNAB 400** (março de 2023) e em **240** (dezembro de 2024), as tabelas de ocorrências, o **Multipag 240** (pagamentos, Pix e tributos, versão 8 de julho de 2025), o **PAGFOR 500** com Pix, os **recebimentos Pix em CNAB 750**, o **extrato e a conciliação** (240 v5 e v3, 200 posições, MT940, TED e DOC, códigos de lançamento), a folha em 240 e layouts menores (cartão, depósito identificado, abertura de contas). **Você também pediu o FGTS:** o pagamento, o envio ao eSocial e o cálculo se sobrepõem, e o ERP precisa do **saldo do FGTS de cada colaborador** para calcular a rescisão; em 23/11/2026 você enviou o **manual do FGTS Digital 1.70** (12/06/2026) e a cartilha do empregador, que fecham a seção 3.17.4. **Os manuais de CNAB do Itaú e um manual de CNAB 240 de outro banco, enviados na mesma data, ficam para a versão 12.** O desenho **não ganhou entidade** e ganhou **17 campos líquidos** (18 novos e **1 tirado**: o campo `Valor_Outras_Entidades_Tributo` da versão 10 repetia o `Valor_Outras_Entidades` que já existe). Regras novas: **R95 a R106**; perguntas novas: **Q250-43 a Q250-48**; decisão proposta: **D-N650**.*

*Versão 12 (23/11/2026): você perguntou se o motor considera a **baixa do boleto** por caducidade, pagamento, cancelamento e outros motivos. **A versão 11 não considerava**: ela separava só o pagamento e o estorno. A versão 12 acrescenta o **motivo da baixa** e a regra de que **só o pagamento baixa o título** (seção 3.18.1, R107 e R108). Você mandou também os **sete manuais de CNAB do Itaú** (cobrança em 240 e em 400, cobrança com mensagem, **SISPAG 085**, **SISDEB** e Vendor), o manual de **CNAB 240 da Caixa** de pagamento de salários, fornecedores, autopagamento e débito automático (versão 036; é da Caixa, não do Itaú), o **pacote "Documentação de bancos"** e pediu a leitura da **Celcoin**. **Do pacote, o que a versão 12 aproveita e é novo:** a **API de pagamento de boleto de cobrança do Bradesco** (versão 1.0.0, 03/07/2026), a **cobrança, o Pix e o Pix Automático do Santander** e o Payment Hub 1.2.0, os **guias do Banco do Brasil** (webhook e token), o **Tradutor CNAB 150/750 do Pix Automático da Caixa** e a especificação **2.11.0-rc1 da API Pix**; o resto já tinha sido lido nas versões 5 a 11. **Correção:** a versão 11 dizia que o código `BD` é «inclusão efetuada» e não «pagamento agendado»; o Itaú (SISPAG) o chama de **pagamento agendado**, o Bradesco e a Caixa, de **inclusão efetuada**, e nos três o pagamento **ainda não foi feito** (seção 3.18.7). O desenho **não ganhou entidade** e ganhou **6 campos** (2 no mapa de ocorrências, 2 no item de retorno, 1 no item de remessa e 1 nos dados de cobrança). Regras novas: **R107 a R114**; perguntas novas: **Q250-49 a Q250-53**; decisão proposta: **D-N651**.*

*Versão 13 (23/11/2026): você **respondeu** às perguntas Q250-2 a Q250-11 (D-N652): **seguir a recomendação** nas Q250-2 a Q250-6 e Q250-8 a Q250-10; na Q250-7, **desenhar o DDA e o Pix Automático** («até o Pix Automático», que entendi como incluir o Pix Automático); na Q250-11, a **ordem dos produtos** é **primeiro cobrança, recebimento, folha e pagamentos, e na segunda fase o DDA e o Pix Automático** (R115, seção 4.15). Você mandou também o endereço do portal da **XP** (`dev.xpinc.com/open-finance`) e o do consentimento do Open Finance (`matls-banking-openfinance.xpi.com.br`, consentimentos v3): o **portal abriu e a XP aparece só com Open Finance** (consentimento e iniciação de Pix; sem cobrança, boleto, DDA nem CNAB); o **endereço mTLS não abriu** na leitura (é um host para máquinas com certificado de participante). Efeito: **nenhuma entidade nova e nenhum campo novo** sobre a versão 12 (313 campos em 14 entidades); regras novas **R115 e R116**; pergunta nova **Q250-54**; decisão **D-N652**. **Nada foi aplicado.***

*Versão 14 (23/11/2026): você mandou **cinco endereços**: a documentação da **NuPay for Business** (`docs.nupaybusiness.com.br`), um **pedido de API oficial** na comunidade do Nubank e três páginas do **PicPay Business** (`developers-business.picpay.com`). Li todos. Mandou depois a documentação do portal da **XP** (`developer.xpinc.com/documentacao`): sem lista de produtos e **sem API de conta PJ**, só Open Finance (R116). A **NuPay é a API de checkout**: o comerciante **recebe de clientes** que pagam pelo app do Nubank; **não opera a conta PJ** (sem extrato, pagamento de boleto, Pix de conta, DDA nem CNAB). O post é de um cliente que pede API oficial, **sem resposta oficial visível**. O **PicPay Business** também é **para receber de clientes de loja virtual** (gateway, carteira, Pix 1.5.0 com cobrança, consulta, estorno e webhook, e link de pagamento); **não aparecem** extrato, saldo, envio de Pix, pagamento de boleto, TED, DDA, CNAB nem Pix Automático. Portanto **o Nubank continua sem canal técnico** para a conta PJ (lançamento manual ou agregador, Q250-12) e a NuPay e o PicPay **não são driver do motor bancário** (R117 e R118). Efeito: **nenhuma entidade nem campo novo** (313 campos em 14 entidades); regras novas **R117 e R118**; pergunta nova **Q250-55**; decisão **D-N653**. **Nada foi aplicado.***

*Versão 15 (23/11/2026): você **respondeu** à Q250-13 e à Q250-14 (**seguir a recomendação**) e à Q250-17 (**sim**) (D-N654): ficam aprovados, para o «consolidar», o **webhook do canal** (`Cad_Conta_Bancaria_Canal_Webhook`, 14 campos, com `Url_Base_Api` e `Url_Token_Autenticacao` no canal), os **dados de cobrança do item** (`Mov_Remessa_Bancaria_Item_Cobranca`, 41 campos hoje) e a **tentativa do Pix Automático** (`Mov_Pix_Recorrencia_Tentativa`, 9 campos, com o estado da cobrança do Itaú). Sobre a **Q250-20** você perguntou se os manuais enviados hoje já a respondiam: **respondem quase tudo**. Do Bradesco vieram o **pagamento de boleto de cobrança** (API 1.0.0, versão 12), o **Multipag e o PAGFOR** em CNAB, a **cobrança em CNAB**, TED, tributo, extrato e saldo (versões 6 e 11); **faltam só o DDA e o Pix Automático do Bradesco**, e a Q250-20 foi **reescrita** só para eles. Você mandou depois o **catálogo de APIs do portal do Bradesco** (`api.bradesco`): são **10 produtos** e **nenhum é DDA nem Pix Automático** (seção 3.12.5). Efeito: **nenhuma entidade nem campo novo** (313 campos em 14 entidades); decisão **D-N654**. **Nada foi aplicado.***

*Versão 16 (23/11/2026): você escreveu **«consolidar»** e escolheu aplicar o **documento 250 completo, pelas recomendações** (sem o estoque proativo, documento 251): a **revisão 56** do dicionário aplicou **16 entidades novas e 53 campos em 5 entidades existentes** (D-N657, documento 253). No mesmo dia você respondeu **Q250-21, Q250-25 e Q250-30 (seguir a recomendação)**, que **o débito veicular é só para pagamento** (Q250-23), que o **manual do FGTS da Caixa não foi engano** (o módulo de banco **paga o FGTS e consulta o saldo do FGTS para a rescisão**; Q250-35) e que **em todos os bancos o usuário deve poder criar o número da carteira e deixar cadastradas as carteiras de cada banco** (D-N655): nasceu a entidade **`Cad_Conta_Bancaria_Carteira`** (seção 4.20), o campo `ID_Carteira_Cobranca` no item de cobrança e o produto `fgts_saldo_rescisorio` na matriz. Você mandou **seis manuais da Caixa**: li o **CNAB 240 de cobrança**, o **extrato CNAB 240** (v005) e o **manual de transmissão IBC** (seção 3.19, D-N656); o site **bloqueou a leitura** do CNAB 400, da contribuição sindical (GRCSU) e do Tradutor CNAB do Pix Automático (Q250-56). Você disse ainda que a Mlegate **emite o boleto sempre em PDF A4, no padrão do banco, e o envia ao cliente por e-mail ou WhatsApp, em todos os bancos** (D-N655, R123, Q250-57).*

*Versão 17 (23/11/2026): você respondeu à **Q250-15 (b)**: **o sandbox «aceita tudo sem salvar no banco»**; são **áreas de teste dos bancos**. Isso vale como regra para **todos** os bancos (R125): o sandbox prova autenticação, certificado e formato, **não** prova regra de negócio e **nunca** gera retorno, webhook, pagamento nem título real. **Nenhuma entidade nem campo novo** (continuam 1.265 entidades e 14.871 campos); regra **R125** e pergunta **Q250-59**; **«consolidar»** não é necessário para o dicionário.*

*Versão 18 (23/11/2026): você respondeu **«para todos os bancos»**: **todos têm carteira de cobrança, que tem de ser cadastrada e ser parâmetro do envio, com n carteiras por banco** (R126), e **todos os bancos têm de ter disponibilidade para pagamento, recebimento, envio de boleto e pagamento de colaboradores** (R127). **Nenhuma entidade nem campo novo** (a carteira e a matriz de capacidades já existem: continuam 1.265 entidades e 14.871 campos). **Nubank e XP**: não achei canal técnico para esses quatro produtos (R116 e R117), então o requisito **volta para você** nesses dois (agregador ou outro banco). Regras **R126 e R127**, pergunta **Q250-60**.*

*Versão 19 (24/11/2026): você mandou a **resposta do Itaú** sobre a **baixa** (Q250-15 a): há **três** baixas. **Por pagamento:** o boleto foi pago e o banco confirma a liquidação, e o título é encerrado como pago. **Operacional:** o emissor pede o cancelamento do boleto **sem pagamento**, e o título sai da cobrança. **Automática:** o banco encerra o título depois do prazo ou da instrução prevista, sem ação manual, conforme as regras do contrato. **Efeito:** a regra **R29** foi refeita (a baixa operacional deixa de ser «informativo»: vira cancelamento pelo beneficiário e **encerra a cobrança sem pagar**, R107; a automática é o decurso de prazo, R108). **Nenhuma entidade nem campo novo** (continuam 1.268 entidades e 14.928 campos da revisão 57: `Cad_Banco_Ocorrencia_Mapa` e o domínio `motivo_baixa_titulo_bancario` já comportam); decisão **D-N664**; a Q250-15 (a) está respondida (ficam abertos os itens c e d).*

*Versão 20 (24/11/2026): você respondeu os itens **(c) e (d) da Q250-15**, do Itaú. **(c) A Mlegate não tem o contrato Cash Management, mas o ERP tem de prever o gerenciamento do caixa pelo banco.** **(d) Ainda não existe automação com o banco.** **Efeito:** a nova regra **R128** diz que o motor **desenha** os produtos do Cash Management do Itaú (boleto sem Pix v2, SISPAG por API) e os deixa **sem canal**, isto é, desligados na conta, até o contrato existir; enquanto isso a conta opera por **CNAB com entrega manual**, que o motor já desenha. Como **não há integração hoje**, a troca de cadeia de certificados do Itaú de 15/09/2026 **não pede ação** (a primeira integração já nasce com a cadeia nova; R23). **Nenhuma entidade nem campo novo** (continuam 1.268 entidades e 14.928 campos): a conta só tem um produto quando tem o canal cadastrado. **A Q250-15 está toda respondida.** Decisão **D-N665**, regra **R128**, pergunta nova **Q250-61** (o que você quer dizer com «gerenciamento do caixa pelo banco» e se a falta de automação vale para todos os bancos).*

*Versão 53 (01/12/2026): você respondeu à **Q250-47 (c)**: **sim**, a multa de 40% é sobre **o que a empresa depositou para cada colaborador** (não o saldo, que o trabalhador pode ter sacado, por exemplo para um imóvel); o **não recolhido** (erro ou inadimplência) **entra** e a empresa **regulariza antes de demitir** (D-N727). A **regra R21 e a Q252-12** estão no documento 252. **Nada aplicado**; a Q250-47 fica só com os três detalhes do (b) (qual sistema, amostra, guardar ou importar) e o dia 20 do (a), no contador.*

*Versão 52 (01/12/2026): você respondeu à **Q250-47 (b)**: **«para consultar o saldo da conta do FGTS é só entrar no sistema da Caixa Federal que ele gera o saldo em conta de cada colaborador, e todos os pagamentos por CNPJ da fonte pagadora, independente do tempo»** (D-N726). **Leitura minha:** quem obtém o saldo e a base rescisória (Método 2) é o **próprio RH**, na tela da Caixa, **sem API e sem driver bancário** (R122 e Q250-56 c não mudam); o sistema também dá **todos os pagamentos por CNPJ**, útil para **conferir** o histórico migrado e a base do Método 2. **Não li esse sistema** (não sei se é o Conectividade Social, nem se sai arquivo). **Nada aplicado**; ficam três detalhes na Q250-47 (qual sistema, amostra, guardar ou importar). Sem pergunta nova.*

*Versão 51 (25/11/2026): duas entradas suas. **(1) Você respondeu: «MLegate não é entidade sindical».** É a **Q250-76 (b)**: a **GRCSU** (contribuição sindical urbana, CNAB 240 do beneficiário entidade sindical) **fica fora do motor de vez** (**R157**); se a Caixa cobrar a guia da Mlegate como **contribuinte**, ela entra como **boleto a pagar** em Contas a Pagar. **(2) Você mandou o `Manual-Tradutor-CNAB.pdf`** (16 páginas, PDF de 28/09/2026), o **Manual Tradutor 150/750 do Pix Automático**. **É o mesmo arquivo** do pacote de 19/11/2026 (soma de verificação idêntica), **lido na versão 12** (seção 3.18.3). **Eu errei duas vezes:** nas versões 16 e 50 escrevi que o Tradutor «continuava faltando» (o site bloqueou a página, mas o arquivo já estava comigo); a **Q250-56 (a)** está **encerrada**. **Reli o manual inteiro** (seção 3.21) e ele mostra **três coisas que a versão 12 não registrou:** **(a)** o cabeçalho só aceita o ambiente **«P» (produção)** e diz que **não existe arquivo de teste** (a versão 12 escreveu o contrário; **corrigido**); **(b)** o leiaute posicional **não traz** os campos da recorrência (periodicidade, prazo, datas, tipo de valor, valor mínimo, retentativa) que o texto descreve, e o **TXID** não tem posição na remessa; **(c)** a lista de **códigos do retorno** é a do **débito automático**, sem códigos próprios do Pix Automático. **Por isso** o canal **`cnab_150`** da Caixa fica **bloqueado na matriz de capacidades** até a Caixa mandar o leiaute completo, e o Pix Automático da Caixa segue pela **API** (**R158**, leitura minha, a confirmar). O **CNAB 750** do Pix Automático **continua sem leiaute** (o «150/750» do título é só o nome do manual; Q250-32). **Pergunta nova:** **Q250-78** (à Caixa); a **Q250-76** continua aberta em (a), (c) e (d). **Nenhuma entidade nem campo novo.** Decisão **D-N709**.*

*Versão 50 (25/11/2026): você mandou **quatro PDFs da Caixa**, sem texto: o **CNAB 400 de cobrança** (67.126 v029, maio de 2024), o **CNAB 240 de cobrança** (67.118 v031), o leiaute CNAB 240 da **contribuição sindical urbana (GRCSU)** e o **webservice XML de cobrança**. Eram o que a **Q250-56 (a)** pedia, **menos o Tradutor CNAB do Pix Automático, que eu dei como faltando por engano: ele já estava lido desde a versão 12 (corrigido na versão 51)**. **O webservice é o mesmo arquivo de 19/11/2026** (soma de verificação idêntica), já lido na versão 8 (seção 3.14): **não traz nada novo** (uma frase minha de hoje, dizendo que eu «ainda não tinha» esse manual, estava errada). **O CNAB 240 é o mesmo manual v031** que li no site na versão 16, mas agora li, **nas imagens das páginas**, os **números dos códigos** das notas C004 (comando da remessa), C044 (ocorrência do retorno), juros e desconto, que a extração de texto não trazia. **O que a leitura mostrou (seção 3.20):** **(a)** o CNAB 400 **não é uma versão menor do 240**: os **números** dos comandos, do protesto, dos juros e dos canais de liquidação são **outros** (o 04 é «concessão de abatimento» no 240 e «cancelamento de abatimento» no 400), o 400 aceita **um** desconto (o 240, três) e devolução de até **99** dias (o 240, 999); a Caixa precisa de **dois canais e dois mapas**, como o Itaú (**R154**); **(b)** o convênio de **7 dígitos** usa a **versão de layout 007** no cabeçalho do 400 (em branco só até 999999) e o manual **não cita a faixa de 1.000.000 a 1.099.999**; o driver envia **sempre 007** (**R155**); **(c)** o retorno traz o **canal de liquidação com Pix** (61 Pix Caixa e 62 Pix de outros bancos), a forma de liquidação, até cinco ocorrências, o float e o estorno de liquidação, e **quase tudo já tem campo** em `Mov_Retorno_Bancario_Item` (**R156**); **(d)** a **GRCSU é do beneficiário entidade sindical**: a Mlegate seria só pagadora, então **não entra no motor** (Q250-76 b). **Nenhuma entidade nem campo novo** (continuam 1.270 entidades e 14.944 campos). **O mapa de ocorrências da Caixa não foi carregado**: a seção 3.20.4 traz a **proposta de tradução** para você aprovar. **Perguntas novas:** Q250-76 (a você) e Q250-77 (à Caixa). Decisão **D-N708**.*

*Versão 49 (24/11/2026): você respondeu **«sim»** à **Q250-74** (Nubank só como conta, recomendação **(a)**) e acrescentou: **«teria que ter uma lista do que é possível fazer por cada banco, com isto disponibilizar para o usuário os bancos que atendem naquele momento, lembrando que o XP ou Nubank pode passar a ter a qualquer momento»**. **Efeito (R153):** a **lista de capacidades por banco** é uma **leitura** da matriz (`Cad_Banco_Driver_Capacidade`) com os **canais ativos** da conta (`Cad_Conta_Bancaria_Canal`, na vigência e com a credencial válida): cada tela de operação **oferece só as contas que atendem aquele produto naquele momento**. **Nubank e XP** entram **sem mudar programa**: quando passarem a ter canal, cadastra-se o driver, a matriz e o canal da conta, e eles **aparecem sozinhos** nas listas. **Nenhum campo novo**: a estrutura já cobre (a matriz «mostra ou esconde» a operação, seção 3.8). **Pergunta nova:** Q250-75 (a conta sem canal fica num grupo à parte ou escondida?). **Nenhuma mudança no dicionário** (1.270 entidades e 14.944 campos). Decisão **D-N695**.*

*Versão 48 (24/11/2026): você respondeu sobre o **Nubank**: **«não tem integração com API para pagamentos e cobranças»** (resposta parcial à **Q250-12**). **Efeito (R152):** o Nubank fica **sem canal técnico** para pagamento, Pix, tributo, boleto e cobrança: **não nasce driver** para ele e a conta continua **como hoje** (R20): o pagamento é feito no aplicativo e o título é **baixado à mão**, conciliado depois pelo extrato. Pela R127, isso significa que o ERP **não cumpre sozinho** os quatro produtos da fase 1 no Nubank; a decisão de como atendê-los é a **Q250-74** (nova). **Continua aberto na Q250-12 (Nubank):** se a conta PJ tem **arquivo de extrato** ou **DDA**. **Nenhuma mudança no dicionário** (1.270 entidades e 14.944 campos). Decisão **D-N694**.*

*Versão 47 (24/11/2026): você respondeu **«sim, concordo»** à **Q250-46**: no FGTS cada etapa tem **um dono só** (folha calcula e estima; camada eSocial envia e recebe; FGTS Digital emite a guia e calcula a multa; motor bancário só paga o Pix da guia; conciliação confere) e o **título do FGTS nasce do valor oficial**, com a folha lançando só a provisão (R100). **Efeito:** abri o **documento 252** (desenho do FGTS), que propõe **6 entidades novas e 74 campos** (retorno do eSocial S-5003 e S-5013, guia e débito da guia, histórico de remunerações, arquivo do Anexo I e rescisão) e **6 perguntas** (Q252-1 a Q252-6). **Nada foi aplicado ao dicionário** (continua a revisão 59: 1.270 entidades e 14.944 campos). Decisão **D-N692**.*

*Versão 46 (24/11/2026): você respondeu **«seguir com a recomendação»** à **Q250-51** e à **Q250-27**. **Q250-51:** a recomendação é **responder por banco, na ordem da Q250-1** (Bradesco, Itaú, Caixa, Banco do Brasil, Santander, Nubank e XP). **Correção minha:** o documento 254 dizia, nas linhas da Q250-51, «na ordem da Q250-11», o que **estava errado**: a Q250-11 só fixa a ordem dos **produtos** (fase 1: cobrança, recebimento, folha e pagamentos; fase 2: DDA e Pix Automático; R115), e não a ordem entre bancos. O texto foi corrigido no documento 254. **Q250-27 (Banco do Brasil):** a recomendação é **«sim»**: você **pede ao BB** (portal ou gerente) os itens (a) a (i); cada item muda uma regra (R53 a R59) e os manuais de CNAB e de pagamento fecham a fase A do BB. Leitura minha: a pergunta **continua aberta, esperando a resposta do banco**. **Nenhuma mudança no dicionário** (1.270 entidades e 14.944 campos). Decisão **D-N691**.*

*Versão 45 (24/11/2026): você escreveu **«consolidar»**. Apliquei ao dicionário, na **revisão 59** (documento 257), **o que você já tinha aprovado**: **(a)** a entidade **`Cad_Rh_Parametro_Pagamento_Folha`** (Q250-73, seção 4.23: convênio de folha em parâmetro, com vigência, **8 campos**, módulo de Folha & RH); **(b)** o campo **`Meio_Transmissao`** em `Cad_Conta_Bancaria_Canal` (Q250-67); **(c)** o campo **`Layout_Cnab`** em `Cad_Conta_Bancaria_Carteira` (Q250-63, R150). **Resultado:** **1.270 entidades e 14.944 campos** (eram 1.269 e 14.934). **Nada ficou de fora:** não havia mais nenhum item aprovado esperando aplicação. Decisão **D-N690**.*

*Versão 44 (24/11/2026): você respondeu as três últimas perguntas da folha. **Q250-73: «sim»**: a entidade `Cad_Rh_Parametro_Pagamento_Folha` (seção 4.23, 8 campos) está **aprovada** e entra no próximo «consolidar». **Q250-71 (a): «deixa o usuário selecionar qual deles vai usar»**: o Bradesco fica com **os dois canais ativos** (Multipag e Folha) e **o usuário escolhe, a cada folha, por qual transmitir**; o canal marcado como padrão no parâmetro vem pré-selecionado. **Q250-72: «pode ser pago por qualquer um»**: **qualquer banco** da Mlegate pode pagar a folha; não há lista fixa de bancos. **Efeito (R151):** a **escolha do canal é do usuário** na hora de transmitir (Financeiro, R149), entre os canais de folha ativos na vigência. **Leituras minhas:** (a) a escolha vale para **todos os bancos**, não só o Bradesco; (b) **banco sem canal de folha ativo** (XP, Nubank, ou banco ainda sem convênio) paga por **Pix ou TED comuns** (R146) em vez de ser bloqueado; (c) a escolha fica **gravada na remessa** (canal, conta e usuário). **Efeito no dicionário:** nada agora; o próximo «consolidar» leva **1 entidade nova e 10 campos**: `Cad_Rh_Parametro_Pagamento_Folha` (8), `Meio_Transmissao` (1) e `Layout_Cnab` na carteira (1), indo para **1.270 entidades e 14.944 campos**. Decisão **D-N689**.*

*Versão 43 (24/11/2026): você respondeu **«seguir a recomendação»** à **Q250-63** (qual layout do Itaú para cada cobrança) e perguntou o que ainda está pendente na **Q250-11**. **Q250-63 (R150):** o `Layout_Cnab` da **conta** é o **padrão dos registros novos**; a **carteira pode trocá-lo** (exceção por carteira); o título guarda o layout em que foi registrado. Para a carteira poder trocar, entra **1 campo opcional novo**, `Layout_Cnab`, em `Cad_Conta_Bancaria_Carteira` (**proposto, não aplicado**; vazio = usa o da conta); não entra campo no tipo de título. **Q250-11:** a **ordem dos produtos** foi respondida em 23/11/2026 (R115), o «para quê» **por banco** (item a da Q250-54) foi respondido por D-N660 (todos os bancos fazem os quatro produtos da fase 1) e o quadro por banco por R144; **a Q250-11 em si está respondida**, e o que sobra é só a **Q250-54 (b)** (a XP: conta PJ, pagar ou só extrato) e **(c)** (Pix Automático, fase 2). **Efeito no dicionário:** nada agora; no próximo «consolidar» entram **+1 campo** (`Layout_Cnab` na carteira), além do `Meio_Transmissao` (Q250-67) e, se você aprovar a Q250-73, da tabela de parâmetros da folha. Decisão **D-N688**.*

*Versão 42 (24/11/2026): você respondeu o último item **(b)** da Q250-71: **«quem transmite o arquivo para o banco é o Financeiro, que tem o controle das contas da empresa»**. **Efeito (R149):** a folha tem **três papéis separados**: o **RH processa** (R147), o **RH aprova** (R147) e o **Financeiro transmite** ao banco. **Leituras minhas:** (a) o **perfil do Financeiro** (Tesouraria) é o único que **envia** a remessa de folha e vê a conta e o canal do banco; o **RH não transmite** e **não vê** as contas bancárias; (b) o Financeiro **não altera** o que o RH aprovou (a remessa é imutável, R8): se algo estiver errado, **devolve ao RH**; (c) o RH **acompanha o estado** da remessa (aprovada, enviada, paga ou com erro) sem ver o contas a pagar. **Continua aberto na Q250-71:** só o item **(a)**, **qual convênio** o Bradesco liga (Multipag ou Folha). **Nenhuma mudança no dicionário agora** (1.269 entidades e 14.934 campos). Decisão **D-N687**.*

*Versão 41 (24/11/2026): você respondeu à Q250-71: **«sim, a empresa tem convênio com os bancos para envio da folha, e isto tem que ser parâmetro e pode trocar de banco a qualquer momento»**. **Efeito (R148):** o **convênio de folha** (o banco, a conta e o convênio por onde a folha sai) **não pode estar escrito em programa**: é **cadastro com vigência**, e a **troca de banco vale para as folhas novas**, a qualquer momento, **sem mudar programa** e **sem mexer** nas remessas já enviadas. **Proposta de desenho (não aplicada):** a entidade **`Cad_Rh_Parametro_Pagamento_Folha`** (seção 4.23, com vigência, 8 campos, no módulo de Folha & RH), que aponta o **canal** (banco, conta e convênio) que a folha usa por padrão; o usuário ainda pode escolher outra conta ao processar (R124). **Nova pergunta Q250-73** (aprovar o desenho). **Leitura minha:** «convênio com os bancos» no plural: a Mlegate tem convênio de folha em **mais de um banco**; **quais** ficam na Q250-72. **Nenhuma mudança no dicionário agora** (continuam 1.269 entidades e 14.934 campos; **1.270 e 14.942 se a proposta for aprovada**, 14.943 com o `Meio_Transmissao`). Decisão **D-N686**.*

*Versão 40 (24/11/2026): você respondeu a **Q250-71** (Multipag × Folha do Bradesco): **«o arquivo CNAB vai para o banco para processamento de folha»**; **«o RH processa e eles que aprovam a folha»**; **«o funcionário pode ter conta em qualquer banco, não é mais obrigatório banco único: no arquivo de remessa da folha informa o banco, agência e conta»**; **«pró-labore também sai da folha, quando é registrado e processado pela folha de pagamento»**. **Efeito (R147):** a folha sai em **um arquivo CNAB só**, com **todos os funcionários**, cada um com **banco, agência e conta no item**, de **qualquer banco**; o **RH processa** a folha no ERP e **aprova** (perfil de folha, sem ver o contas a pagar); o **pró-labore processado pela folha** sai **dentro da mesma remessa**. **Leituras minhas:** (a) como o arquivo leva funcionário de qualquer banco, o canal é o **Multipag 240** (o convênio de Folha do Bradesco é voltado a conta no próprio banco); (b) «eles» são o **RH** (o RH processa e aprova); (c) pró-labore que **não** passa pela folha segue o contas a pagar. **Continua aberto na Q250-71:** **qual convênio** o Bradesco liga (Multipag ou Folha) e **quem transmite** o arquivo. **Nenhuma mudança no dicionário agora** (1.269 entidades e 14.934 campos). Decisão **D-N685**.*

*Versão 39 (24/11/2026): você respondeu **«correto»** às **Q250-68** (Itaú), **Q250-69** (Bradesco) e **Q250-70** (débito automático e CNAB da XP), e pediu para **detalhar a Q250-71**. **Aprovadas as recomendações:** **Q250-68**: o CNAB 240 do Itaú também sobe no aplicativo web, o retorno é baixado lá e carregado no ERP, e o SISDEB fica na fase 2 (confirma o gerente do Itaú; até lá `portal_manual`); **Q250-69**: Débito Automático do Bradesco previsto e desligado na fase 2, Multipag 240 como padrão e Pag-For 500 só se o contrato exigir (o Pix em lote fica com o gerente do Bradesco); **Q250-70**: débito automático previsto nos cinco bancos e desligado na fase 2, com **desenho único à parte** depois da fase 1, e CNAB 240 da XP pelo `portal_manual` (o contrato e o meio ficam com a XP). **Q250-71 detalhada:** reescrevi a pergunta com o contexto, quatro itens, um exemplo com números e o que muda no ERP em cada resposta (seção 7, linha Q250-71). **Nenhuma mudança no dicionário agora** (1.269 entidades e 14.934 campos). Decisão **D-N684**.*

*Versão 38 (24/11/2026): você mandou o quadro **pagamentos gerais × folha de pagamento, por banco**. **Itaú:** unificado no **SISPAG** (CNAB 240); a folha é o mesmo layout e convênio, com **Tipo de Pagamento = 30 (salários)** no lote. **Bradesco:** híbrido (R145): **Multipag** (240) ou **Folha** (240 ou 200 posições). **Santander:** **separado**: Pagamentos a Fornecedores e **Folha de Pagamento** (CNAB 240, segmentos A e B), cada um com **manual e transmissão próprios**. **BB:** unificado no **layout** (CNAB 240, segmentos A e B), mas **exige convênio específico** para folha ou portabilidade. **Caixa:** unificado **por código**: o mesmo CNAB 240, com **Tipo de Compromisso** diferente no header (**01** fornecedores; **02 ou 06** salários). **XP:** **não tem conta-salário**; paga funcionários em lote por **Pix ou TED** (CNAB 240 padrão Febraban). **Efeito (R146):** o driver de cada banco traduz o pagamento de **folha** para o código do banco (Itaú, tipo 30; Caixa, tipo de compromisso 02 ou 06) **ou** para um **convênio e canal próprios** (Bradesco Folha, Santander, BB); **sem estrutura nova**. **Limite:** o quadro é seu e **não foi conferido** com os manuais. **Nova pergunta Q250-72.** **Nenhuma mudança no dicionário agora** (1.269 entidades e 14.934 campos). Decisão **D-N683**.*

*Versão 37 (24/11/2026): você mandou o quadro das **diferenças práticas entre o Multipag e a Folha de Pagamento do Bradesco**. **Multipag:** centralizador (fornecedores, tributos, boletos, Pix e salários no mesmo convênio); só **CNAB 240** (segmentos A, B, J, O, N e outros); paga funcionários de **qualquer banco** (TED ou Pix no mesmo arquivo); operado pelo **Financeiro**, que mistura lotes. **Folha:** exclusiva (salários, pró-labore e benefícios); **CNAB 240** ou o legado de **200 posições** (e 100 ou 250 para o holerite); foca o **crédito em conta-corrente ou conta-salário no Bradesco**; usada quando o **RH transmite e aprova a folha isolada**, sem ver o contas a pagar. **Efeito (R145):** o Bradesco tem **dois canais de pagamento distintos**, o do **Multipag** (padrão, já previsto) e o da **Folha**, que é **outro canal da conta, com convênio e aprovação próprios**; o **legado de 200 posições e o holerite 100/250 ficam fora** (leitura minha). **Nova pergunta Q250-71.** **Nenhuma mudança no dicionário agora** (1.269 entidades e 14.934 campos). Decisão **D-N682**.*

*Versão 36 (24/11/2026): você mandou o **quadro geral dos produtos por banco** (pagamentos, cobrança e débito automático). **Pagamentos:** Itaú, SISPAG (CNAB 240); Bradesco, Multipag (240) e Pag-For (500); Santander, Pagamentos a Fornecedores e Multipag (240); BB, Pagamento Automatizado e BB Pag (240); Caixa, Pagamento a Fornecedores e Salários (240); XP, Pagamentos em Lote (240 ou API). **Cobrança:** Itaú, Bradesco, Santander, BB (CBR641) e Caixa (SIGCB) em **CNAB 400 e 240**; XP, Cobrança Digital em **CNAB 240**. **Débito automático (receber):** Itaú, SISDEB (240 e FEBRABAN 150); Bradesco, Santander e BB (DBT627), **FEBRABAN 150**; Caixa, **CNAB 240 e FEBRABAN 150**; **XP: não oferece**. **Efeito (R144):** o ERP **prevê** os produtos e layouts do quadro em cada banco (os tipos de canal `cnab_150`, `cnab_240`, `cnab_400` e `cnab_500` já existem: **sem estrutura nova**); o **débito automático** passa a ser produto previsto e **desligado na fase 2** em **cinco bancos** (Itaú, Bradesco, Santander, BB e Caixa); a **XP**, que eu tinha como «sem canal técnico», passa a ter **CNAB 240** de pagamentos e de cobrança (pelo `portal_manual`, até a Q250-70); o **BB** passa a ter CNAB além das APIs que li. **Limite:** o quadro é seu; **não conferi** os manuais dos links (alguns eu não consegui ler), então a conferência fica para a implantação de cada driver. **Nova pergunta Q250-70.** **Nenhuma mudança no dicionário agora** (1.269 entidades e 14.934 campos). Decisão **D-N681**.*

*Versão 35 (24/11/2026): você respondeu quatro pontos. **Q250-67:** **«sim»**: o campo **`Meio_Transmissao`** no canal da conta fica **aprovado** e entra **no próximo «consolidar»** (14.935 campos). **Q250-62:** **«mesmo prazo do boleto»**: o Pix do boleto vale **enquanto o boleto vale** (`Data_Limite_Pagamento`), com o teto de cada banco; **não entra o 7º campo** em `Cad_Cobranca_Parametro` (**R141**). **Itaú, SISPAG e SISDEB:** **«o SISPAG usa o CNAB 240»**, **«o SISDEB manda o CNAB 240»** e o SISDEB é **«um serviço de recebimento»**: a empresa cobra seus clientes por **débito automático direto na conta corrente do Itaú**; **«o CNAB 400 você sobe no aplicativo web do Itaú»**; e mandou o **quadro-resumo dos produtos do Itaú**: **SISPAG** (pagar fornecedores, salários, impostos e boletos; CNAB 240), **Cobrança** (receber por boleto emitido e registrado; CNAB 400 e CNAB 240) e **SISDEB** (receber por débito automático em conta Itaú; **CNAB 240 e FEBRABAN 150**). **Efeito (R142):** o SISDEB é **recebimento** (não pagamento), em **CNAB 240 ou FEBRABAN 150** (o `cnab_150` já existe em `Tipo_Canal`, sem estrutura nova); o **CNAB 400** da cobrança do Itaú é **`portal_manual`** (o usuário sobe o arquivo no aplicativo web). **Leituras minhas:** o retorno do 400 também é baixado no aplicativo e carregado no ERP; o SISDEB segue **desligado, na fase 2**, até o contrato. **Bradesco:** você mandou o **quadro de equivalência**: **Multipag/Pag-For** (equivalente ao SISPAG: pagar fornecedores, salários, tributos, boletos e Pix; **CNAB 240** no Multipag e na Folha e **500 posições** no Pag-For, legado e Pix), **Cobrança** (CNAB 400 e 240) e **Débito Automático** (equivalente ao SISDEB: receber por débito automático em conta Bradesco; **FEBRABAN 150**, e a opção pela cobrança em CNAB 240 ou 400). **Efeito (R143):** o Débito Automático do Bradesco entra como o **SISDEB**: produto de **recebimento**, **previsto e desligado na fase 2**, até o contrato (leitura minha); o Pag-For 500 fica como alternativa ao Multipag 240. **Novas perguntas Q250-68** (Itaú: o meio do CNAB 240, o retorno e a fase do SISDEB) **e Q250-69** (Bradesco: Débito Automático e Pag-For). **Nenhuma mudança no dicionário agora** (continuam 1.269 entidades e 14.934 campos). Decisão **D-N680**.*

*Versão 34 (24/11/2026): você escreveu **«consolidar»**. Apliquei ao dicionário, na **revisão 58** (documento 256), **só o que você já tinha aprovado**: **(a)** a entidade **`Cad_Cobranca_Parametro`** (D-N666: o boleto com ou sem Pix é **parâmetro global do usuário**, com vigência, **6 campos**) e **(b)** o valor **`debito_veicular`** em `Produto`, na matriz de capacidades e no canal da conta (D-N675). **Resultado:** **1.269 entidades e 14.934 campos** (eram 1.268 e 14.928). **Não entraram, por estarem abertas:** o campo `Meio_Transmissao` no canal (**Q250-67**), o possível 7º campo de dias do Pix do boleto (**Q250-62**) e os valores do SISDEB (`debito_automatico` e `retorno_debito_automatico`), que só entram com contrato (fase 2). A auditoria fechou com 0 achados; `Cad_Cobranca_Parametro` entrou na lista de entidades isoladas aceitas de propósito, porque é um parâmetro global lido pelo motor, sem chave estrangeira. Decisão **D-N679**.*

*Versão 33 (24/11/2026): você respondeu **«seguir a recomendação»** às **Q250-29, Q250-47, Q250-58, Q250-59 e Q250-60**. **Q250-58, Q250-59 e Q250-60:** ficam **confirmadas** as regras que li (**R124**: a soma dos itens das remessas de uma folha bate com o líquido a pagar e o mesmo colaborador só aparece em uma remessa por competência; **R125**: teste controlado em produção ao ligar cada banco, por ação e aprovação do usuário; **R126**: carteira padrão da conta, carteira suspensa sem envio novo, conta sem carteira ativa não registra, carteira desconhecida no retorno abre tratamento). **Q250-29 (certificados do BB):** o ERP **valida** o certificado do webhook (R61), o aviso de troca sai pelo ERP com um responsável na Mlegate (R51 e R61) e a dúvida dos três endereços (`api-ip`, `api-extratos` e `api-bbpay`) **vai ao gerente do BB** (**resposta dele pendente**). **Q250-47 (FGTS):** a pergunta ao contador **foi aberta como C374** no documento 188 (vencimento do dia 20, com a exceção, e a multa de 40% sobre os depósitos devidos da rescisão); o ERP gera o arquivo do Anexo I pelo histórico da folha (**Método 1**) sempre que houver histórico, e só os demais vão ao **Método 2**. **Continua aberta** a parte de fato do item (b): **quem pede à Caixa a base** dos admitidos antes de 03/2024 sem histórico completo. **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N678**.*

*Versão 32 (24/11/2026): você respondeu à **Q250-45**, sobre o extrato do Bradesco: **«sim, ler o extrato por API»**. **Efeito:** a nova regra **R140** faz da **API de saldo e extrato** (versão 2.2.2, seção 3.12) o **caminho principal** do extrato do Bradesco. **Leitura minha:** como você respondeu só a parte da API, valem para o resto as recomendações da pergunta: o **CNAB 240 v5** fica como alternativa por arquivo (traz a categoria FEBRABAN), o **MT940 só se o contador ou o banco exigirem** e o **CNAB 200 não entra**. **Pergunta nova:** nenhuma. **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos; o extrato usa `Mov_Extrato_Bancario`, que já aceita API). Decisão **D-N677**.*

*Versão 31 (24/11/2026): você respondeu à **Q250-43**, sobre o Bradesco em CNAB: **«fazer os dois CNABs e também possibilitar os dois caminhos de envio»**. **Leitura minha:** os **dois CNABs** são o **400 e o 240 da cobrança** (como no Itaú, R132), e os **dois caminhos de envio** são o **Net Empresa/WebTA** e o **Host a Host** (R95). **Efeito:** a nova regra **R139** deixa o Bradesco com **os dois layouts de cobrança ativos** e **os dois caminhos de transmissão previstos**, cada combinação (layout e caminho) como um canal da conta. Como o dicionário **não tem campo para o caminho** (a pergunta Q250-64 já tinha notado isso para o Itaú), a **pergunta nova Q250-67** propõe **um campo no canal**, `Meio_Transmissao`, valendo para os dois bancos. **Continuam abertos** na Q250-43: as **contas e os convênios**, se a Mlegate usa **Multipag 240, PAGFOR 500 e Pix em 750** (sem resposta, vale a recomendação de começar pelo Multipag 240) e a **conta-salário** da folha. **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N676**.*

*Versão 30 (24/11/2026): você respondeu à **Q250-66**: **«usar a recomendação»**. **Efeito:** fica **aprovado** que o valor **`debito_veicular`** em `Produto` da matriz entra **no próximo «consolidar»** (a Mlegate paga os débitos de veículos, R138), e que os valores do **SISDEB** (`debito_automatico` em `Produto` e `retorno_debito_automatico` em `Tipo_Mensagem`) **não são aplicados** antes de haver **contrato** (fase 2, R134). Como o «consolidar» é seu, **nada foi aplicado agora** (continuam 1.268 entidades e 14.928 campos; o `debito_veicular` é um valor de enumeração e não muda a contagem). Decisão **D-N675**.*

*Versão 29 (24/11/2026): você respondeu à **Q250-23**, no Bradesco: **«a Mlegate paga estes débitos com veículos»**, e à **Q250-24**: **«seguir a recomendação»**. **Q250-23:** a Mlegate **paga** o débito veicular (IPVA, licenciamento e taxas), então a **R138** tira o **débito veicular do Bradesco** de «fora do desenho» e o deixa **previsto** como **driver à parte**, com produto próprio na matriz; leio «estes débitos» como os **do Paraná e de Minas Gerais**, que são os únicos que o Bradesco atende por API (outro estado fica por guia com código de barras). O **débito automático** (o lado do órgão arrecadador) continua **fora**, como você já disse. **Q250-24:** ficam aprovadas as três recomendações: **(a)** o ERP **valida** os certificados de webhook (R51 já diz isso); **(b)** obter os certificados da **Open API de homologação** e do **webhook de cobrança em homologação** (**falta você baixá-los e mandar**); **(c)** o aviso de troca de certificado sai pelo ERP (R51), e a Mlegate define um responsável. **Pergunta nova:** Q250-66 (o valor `debito_veicular` em `Produto`, junto com as duas propostas do SISDEB, entra no próximo «consolidar»?). **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N674**.*

*Versão 28 (24/11/2026): você respondeu à **Q250-22**, sobre os produtos do Bradesco: **«considerar todos»**, e mandou **três PDFs do portal**: o **Manual API de TED 1.0.0** (03/07/2026), o **Manual do Desenvolvedor mTLS 1.0.0** (06/07/2026) e o **guia «Como gerar sua credencial»** (29 páginas). **Efeito:** a nova regra **R136** deixa **todos os produtos** da lista da Q250-22 **previstos** no Bradesco: o TED por API, o **tributo e a conta de consumo por código de barras**, o **saldo e o extrato por API** e o **boleto híbrido**; leio «todos» também para o item (e), **todas as contas do Bradesco** da Mlegate (a escolha é no cadastro do canal; a confirmar). O **débito veicular** e o **débito automático** do catálogo **não entram** nesta resposta: continuam na Q250-23. **Os PDFs:** o **TED 1.0.0** e o **mTLS 1.0.0** são os mesmos que eu já tinha usado (a «1.1.6» do portal é a versão do **produto**, não do manual: leitura minha), então a **Q250-65 está respondida** e o desenho do TED (R47 e R135) fica como está; do manual saem a **tabela completa de finalidades** e os **mais de 300 códigos de retorno** da efetivação (seção 3.12.6). O **guia da credencial** traz a regra nova **R137** (uma credencial vale para quase todas as APIs, menos o Pix; o segredo aparece só por 3 dias). **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N673**.*

*Versão 27 (24/11/2026): você respondeu ao item **(a) da Q250-22**, no Bradesco: **«prever também o TED por API»**, e mandou a página do produto no portal. **Li a página** (navegador do aplicativo, com a sua permissão, em 24/11/2026): **TED, versão 1.1.6, ativo, publicada em 27/08/2026**; transfere entre contas de **instituições diferentes**, em **dias úteis, das 06h30 às 17h**; **pré-requisito para a produção: ser cliente pessoa jurídica do Bradesco**; a página traz três guias («Como gerar sua credencial», «Manual API TED» e «Manual API token»), que **não consegui abrir**. **Efeito:** a nova regra **R135** deixa o **TED por API** do Bradesco **previsto** (produto `pagamento`, canal `api_rest`), com a janela e as regras da seção 3.12 (R47). **Atenção:** o manual que eu li na versão 6 é o **TED 1.0.0**; o portal mostra a **1.1.6**, então **pode haver mudança** que não vi: **Q250-65** pede o manual atual. **Continuam abertos** na Q250-22 os itens (b) a (e). **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N672**.*

*Versão 26 (24/11/2026): você respondeu ao resto do item **(a) da Q250-51**, no Itaú: **«prever as duas opções de transmissão, SISPAG e SISDEB»**. **Leitura minha (a confirmar na Q250-64):** o Itaú deve ter **os dois produtos previstos**, o **SISPAG** (pagamentos, CNAB 240 de pagamentos) e o **SISDEB** (débito automático de clientes em conta no Itaú). **Efeito:** a nova regra **R134** faz do **SISDEB** um produto **previsto** (até agora estava «fora do desenho», Q250-50, aprovada em 23/11/2026) e mantém o **SISPAG** como o canal de pagamentos em arquivo do Itaú (R109): como a Mlegate **não tem o Cash Management** (R128), o SISPAG por API fica fora e a transmissão do pagamento é **por arquivo**. O SISDEB entra **desligado**, como produto da **fase 2** (R115), até o contrato e o desenho completo: o valor `debito_automatico` em `Produto` e o valor `retorno_debito_automatico` em `Tipo_Mensagem` são **propostas, não aplicadas**. **Continua aberto:** o **meio de transmissão** (a Q250-64 pergunta se «as duas opções» são mesmo SISPAG e SISDEB, ou arquivo e API, e por qual meio cada arquivo vai). **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N671**.*

*Versão 25 (24/11/2026): você respondeu à **Q250-20**, sobre o Bradesco: **«o Bradesco não tem API específica por enquanto do DDA e do Pix Automático»**. **Efeito:** a nova regra **R133** deixa o driver do Bradesco **sem os produtos `dda` e `pix_automatico`** na matriz de capacidades (sem linha na matriz e sem canal, o produto fica desligado e a tela não o mostra), o que **confere** com o catálogo público lido na versão 15 (seção 3.12.5). O **«por enquanto»** vira **revisão**: quando o Bradesco publicar a API, entra a linha da matriz e o canal, sem mudar o dicionário. **Leitura minha:** o **DDA da Mlegate** vem do banco que o oferece por API ou arquivo (a Caixa tem varredura de DDA, seção 3.15; o Itaú, a confirmar), e **não** do Bradesco. **Continua aberta** uma parte da Q250-20: se o Bradesco oferece o DDA ou o Pix Automático **por arquivo** (você falou só de API). **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N670**.*

*Versão 24 (24/11/2026): você respondeu ao item **(a) da Q250-51**, na parte da cobrança do Itaú: **«tem os dois, CNAB 240 e 400»**. **Efeito:** a nova regra **R132** deixa o driver do Itaú com **os dois layouts de cobrança ativos** (`cnab_240` e `cnab_400` no `Tipo_Canal`), cada um com a sua remessa, o seu retorno e o seu mapa de ocorrências (R109), sem escolher um e descartar o outro. **Pergunta nova:** Q250-63 (qual layout é o padrão de cada conta ou carteira, já que `Layout_Cnab` da conta guarda um valor só). **Continuam abertos** no item (a): **SISPAG**, **SISDEB** e o **meio de transmissão**. **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N669**.*

*Versão 23 (24/11/2026): você respondeu ao item **(d) da Q250-49**, na parte do **7777**: **«a agência 7777 não é uma agência em si, é uma «agência de cobrança» que é controlada para o gerenciamento do CNAB»**, e mandou a tabela dos códigos de agência cobradora do retorno do Itaú: **7744** baixa solicitada pelo beneficiário; **7788** baixa automática (instrução da conta ou padrão do Itaú, normalmente 120 dias depois do vencimento); **7777** baixa solicitada via Bankline («30 Horas») ou pela agência; **9999** o Itaú não tem agência para o CEP informado. **Efeito:** a nova regra **R131** trata esses quatro números como **códigos do Itaú no campo «agência cobradora», e não como agência cadastrada** (nunca viram linha de agência nem passam por validação de agência; vão para `Codigo_Complementar_Banco`). A tabela **confere** com a que o documento já usava (seção 3.18); muda a **leitura do 7777**: é a baixa pedida **por canal do banco** (Bankline ou agência), e não necessariamente iniciativa do banco; o tratamento continua `encerrar_sem_pagamento` e `alertar` (alguém agiu fora do ERP). O **9999** não é baixa: é aviso de endereço do pagador sem agência (leitura minha: `alertar` para corrigir o CEP). A fonte que você citou é o manual **CNAB 400 do Itaú BBA** (`cobranca_400_itaubba.pdf`); eu não o abri nesta versão, e o documento segue o CNAB 400 de 2017: confirmo com o gerente se vale igual para a conta da Mlegate. **Nenhuma mudança no dicionário** (1.268 entidades e 14.928 campos). Decisão **D-N668**. Da Q250-49 continuam abertos o **código 10** do Itaú e o item (e) da Caixa.*

*Versão 22 (24/11/2026): você respondeu à **Q250-16 (b)**, sobre os tipos de tentativa do Pix Automático: **«tem que deixar as opções todas ativar referente a AGND, NTAG e RIFL, pois pode ser operações que gerou o pix e, como pode passar o prazo, teria que reenviar, e no caso do pix estar no boleto teria que permitir pagar em atraso»**. **Efeito:** a nova regra **R130** deixa **os três tipos de tentativa ativos** (o motor não bloqueia nenhum; `Tipo_Tentativa` continua o código bruto do banco), prevê o **reenvio** quando o prazo da nova tentativa passa e manda o **Pix do boleto aceitar pagamento depois do vencimento**. **Leitura minha, a confirmar com o Itaú:** as fontes do Banco Central falam em política de retentativa que **não permite** ou **permite 3 tentativas em 7 dias** depois do vencimento; passada essa janela, um terceiro (Asaas) diz que o banco **recusa** a nova tentativa, então o «reenviar» seria **uma cobrança nova** e não uma nova tentativa da mesma. Os arquivos do Itaú e as fontes que li **não definem** `AGND`, `NTAG` e `RIFL`. **Pergunta nova:** Q250-62 (quantos dias depois do vencimento o Pix do boleto deve valer). **Nenhuma mudança no dicionário** (continuam 1.268 entidades e 14.928 campos; a entidade proposta `Cad_Cobranca_Parametro` segue com 6 campos). Decisão **D-N667**. Da Q250-16 continuam abertos os outros produtos do item (a) e os itens (c) e (d).*

*Versão 21 (24/11/2026): você respondeu a **Q250-16 (a)**, na parte do boleto: **«deixar a opção para o usuário se o boleto possibilita pagar com Pix ou não; essa configuração não precisa abrir para todo boleto, seria um parâmetro global»**. **Efeito:** a nova regra **R129** faz do **boleto com Pix ou sem Pix** uma **opção global do usuário**, e não do boleto: ligada, todo boleto novo sai com Pix (o produto `boleto_com_pix` de cada banco); desligada, sai sem Pix. O item **não pergunta nada** ao usuário. **Proposta de estrutura (não aplicada):** uma entidade nova, `Cad_Cobranca_Parametro` (com vigência, **6 campos**, seção 4.22), que entra **só no próximo «consolidar»** (1.269 entidades e 14.934 campos, se aprovada). Decisão **D-N666**. Da Q250-16 continuam abertos os outros produtos do item (a), e os itens (b), (c) e (d).*

# 1. Resumo

1. **O problema:** o ERP já sabe **o que** enviar ao banco (a remessa e o retorno, com os campos de cobrança e de pagamento, documento 09) mas não sabe **como**. Falta o motor: quem fala com cada banco, com que credencial, por qual canal, o que fazer quando a resposta volta e como não enviar duas vezes. O documento 246 deu a este motor "parcial 65%, motor de envio não desenhado; dados prontos".
2. **O que o levantamento mostrou:** não existe um jeito único. O **CNAB 240** da Febraban é o idioma comum (registros de 240 posições, os mesmos tipos de registro em todas as fontes), mas cada banco o adapta; as **APIs** são por banco, com autenticação, escopos, ambientes de teste e prazos diferentes; o **Pix** não está no padrão CNAB 240 de referência que li; e o **Pix Automático** tem arquivo próprio (CNAB 750) e API. Os bancos mudam as regras sem aviso comum (o BB mudou o payload do webhook em 12/11/2024 e o escopo em 15/09/2026; a Omie migrou a integração do Bradesco para as APIs oficiais em 15/10/2026).
3. **A resposta de desenho:** o módulo de Tesouraria **não conhece banco**. Ele pede "registrar título", "instruir", "pagar" e "receber retorno"; quem sabe como fazer é um **driver** por banco e canal (espelho do `Cad_Dfe_Driver` dos documentos fiscais), escolhido pela **conta**, com a credencial no cofre e a tradução dos códigos do banco numa tabela que muda por vigência, e não no código.
4. **16 entidades novas (289 campos):** o driver, a matriz de capacidades, o canal da conta e o **webhook do canal**, a mensagem (trilha de tudo que vai e volta), o histórico da remessa, o mapa de ocorrências, o DDA, a recorrência do Pix Automático (3 tabelas: recorrência, cobrança e tentativa), o item de tributo, os **dados de cobrança do item** e os **certificados públicos do banco**. **53 campos novos** em 5 entidades existentes (remessa, item de remessa, retorno, item de retorno e extrato).
5. **O que não vira tabela:** a escolha do canal por operação, a fila de nova tentativa e os painéis são leituras e regras; a extração do extrato usa a tabela que já existe (`Mov_Extrato_Bancario`, cuja origem já aceita CNAB, API e Open Finance, com três campos novos na versão 6).
6. **Nada é pago ou enviado sem a régua do ERP:** o pagamento só entra na remessa com o título aprovado; a aprovação que o banco ainda pede (pós-autorizada) é uma **situação** da remessa, não uma decisão do ERP.
7. **Total proposto:** **+16 entidades (1.265) e +342 campos (14.871)**. Com o estoque proativo (documento 251): 1.267 entidades e 14.918 campos. **Sem pergunta nova ao contador** (seção 8).
8. **Como o D-12 entra:** o D-12 (documento 31, seção 5) é a camada de integração com o **banco de dados** (SQL Server e PostgreSQL), não com os bancos financeiros. Os documentos 246 e 38 usaram a palavra "banco" nas duas coisas, e a Q246-2 ("junto com o D-12") parte dessa confusão. **As duas decisões são independentes**; a seção 7 (Q250-10) pede a sua confirmação.
9. **Os seus sete bancos (Q250-1, respondida):** Bradesco, Itaú, Caixa, Banco do Brasil e Santander têm CNAB 240 e API nas fontes (as de API, só secundárias). **Nubank e XP não aparecem nas listas de CNAB e, nas páginas lidas, não têm API oficial para empresa** (a XP só tem API de Open Finance no portal de desenvolvedores; o Nubank, segundo um concorrente e o contrato da conta PJ, não oferece API pública). Para esses dois o desenho prevê agregador, Open Finance ou lançamento manual, e a Q250-12 pede que você confirme com o banco o que a conta tem.
10. **O que o Itaú trouxe (versões 3 e 4, seção 3.10):** (a) **ajuda** em cobrança (boleto sem Pix e com Pix, instrução campo a campo, consulta, extrato da carteira e webhook de baixa), em Pix (API regulatória v2, devolução assíncrona e webhook por chave), em **Pix Automático completo** (recorrência, solicitação, cobrança, nova tentativa, dados do pagador e dois webhooks) e em **pagamento de Pix** (SISPAG, só inclusão de Pix); (b) **não ajuda** em pagamento de boleto, tributo, TED e folha, DDA, extrato da conta nem CNAB 240; (c) o Itaú tem **dois produtos de boleto** (Cash Management v2 e Boleto com Pix) e a API antiga de Pix está **em desativação**: o driver de Pix nasce na v2; (d) o Itaú pede **certificado dinâmico**, resposta do webhook em até 5 segundos, **mTLS** nos webhooks de Pix e de Pix Automático, e o prazo de troca da cadeia de certificados **venceu em 15/09/2026**; (e) o desenho ganhou **3 entidades e 34 campos** por lacunas que o Itaú expôs (webhook do canal, dados de cobrança do item e tentativa do Pix Automático), mais campos em entidades existentes. Perguntas novas: **Q250-13 a Q250-17**.
11. **O que o Bradesco trouxe (versão 5, seção 3.11):** (a) **ajuda** em cobrança (registro com consulta à CIP, alteração em uma chamada, baixa, protesto e negativação, listas de liquidados, pendentes e baixados, rateio de crédito e webhook de pagamento), em **Pix de recebimento** (a mesma API regulatória do BCB que o Itaú usa, com devolução e webhook por chave) e em **pagamento de Pix** (API própria, com estado `EM_PROCESSAMENTO`); (b) **não ajuda** em pagamento de boleto, tributo, TED e folha, DDA, extrato, saldo nem Pix Automático; (c) a autenticação é **mTLS com dois endereços de token**, e a credencial só vale com o certificado com que foi gerada; (d) o webhook exige **certificado OV ou EV enviado por e-mail** (até 5 dias úteis) e a API de cobrança **fica fora do ar das 00h às 03h**; (e) o desenho ganhou **19 campos** (descontos 2 e 3, bonificação, juros em percentual, prazo em dias úteis, pagamento parcial, decurso de prazo, canal e banco recebedor do pagamento, hora da ocorrência, validade do token), **sem entidade nova**. Perguntas novas: **Q250-18 a Q250-21**.
12. **O que o Bradesco trouxe de novo (versão 6, seção 3.12):** (a) **ajuda** em **TED** (só em dia útil, das 06h30 às 17h, sem agendar nem cancelar; consulta pela chave única), em **tributo e conta de consumo por código de barras** (duas etapas, sem estorno e sem checagem de duplicidade pela API), em **saldo e extrato** (D-1, D0 e futuros, até 5.000 transações por consulta) e em **boleto híbrido** (alteração com o `txid`, reserva de location, validade do Pix depois do vencimento); (b) **não ajuda** em pagamento de boleto de cobrança, Multipag, CNAB 240, DDA nem Pix Automático; (c) os **certificados públicos** do banco vencem a partir de **16/01/2027**, o do webhook de cobrança usa outra cadeia (ICP-Brasil), e o banco só avisa as trocas pelo portal, por isso a entidade nova `Cad_Banco_Certificado_Confianca` (seção 4.19). Débito automático e débito veicular (PR e MG) ficam **fora do desenho** (Q250-23). Regras novas: **R47 a R52**. Perguntas novas: **Q250-22 a Q250-25**.
13. **O que o Banco do Brasil trouxe (versão 7, seção 3.13):** (a) **ajuda** em **cobrança** (nosso número de 20 posições numerado pela empresa, alteração por indicadores S/N, Pix no boleto como dado, webhook de baixa operacional, consulta de 5 dias e retorno do convênio por API), **Pix e Pix Automático**, **extrato** (31 dias por consulta, lançamentos em processamento e contrapartida) e **pagamento de Pix em lote com liberação** (PagBB); (b) **não ajuda** em pagamento de boleto, tributo, TED e folha, DDA nem CNAB; (c) a API oficial **corrige a fonte secundária** em três pontos (há Pix isolado, há homologação e sandbox e o valor do boleto pode ser alterado); (d) os **16 certificados** mostram que os anteriores de produção **já venceram** (29/10 a 01/11/2026), que o webhook passou para a **PKI do próprio banco** em 04/11/2026 e que os próximos vencimentos são **27/12/2026, 01 e 02/01/2027 e 22/01/2027**. O desenho não ganhou entidade e ganhou **21 campos** (seção 10). BB Pay, fundos, arrecadação, débito e seguros ficam fora (R60).
14. **O que a Caixa trouxe (versão 8, seção 3.14):** (a) **ajuda** em **cobrança por webservice SOAP/XML** (registro, alteração com só os campos que mudam, baixa e consulta de um título por chamada, boleto simples e híbrido, nosso número de 17 posições, autenticação por **hash SHA-256 na mensagem, sem segredo**, registro 24 horas e demais operações só em horário comercial) e em **Pix Automático** por API (OAuth e `apikey`, sem rajada, testes obrigatórios, credencial pela GESAT); (b) **não ajuda** em CNAB (de cobrança, de retorno e 750), pagamento, extrato, DDA nem Pix comum; (c) **a cobrança não tem webhook nem liquidação pelo webservice**: o banco exige o retorno por CNAB, cujo manual não veio; (d) o manual do FGTS/eSocial de 2018 é **legado** (o projeto já usa o FGTS Digital); (e) o manual é de **uso restrito a beneficiários com contrato** e exige **validar com a Caixa as amostras do boleto impresso pelo ERP**. O desenho não ganhou entidade e ganhou **13 campos** (seção 10), entre eles os cinco dos dados do boleto que o banco devolve, uma lacuna que valia para todos os bancos.
15. **O que a Caixa trouxe de novo (versão 9, seção 3.15):** (a) **ajuda** no **boleto impresso** (validação de 10 a 20 amostras antes de imprimir, tipos de boleto, QR Code do híbrido só no recibo do pagador, nosso número, código de barras e linha digitável) e no **convênio do Pix Automático** (contratação, ciclo, antecedência de 2 a 10 dias, janelas de liquidação, retentativa, cancelamento, suspensão por ação em massa); (b) **não ajuda** no CNAB de cobrança e de retorno, no CNAB 750 (o leiaute é do Banco Central), no pagamento, no extrato e no DDA; (c) o **fator de vencimento voltou a 1000 em 22/02/2025**, o que vale para **todos os bancos**, na geração e na leitura de boletos de terceiros; (d) o manual do boleto também é de **uso restrito a quem tem o contrato**. O desenho ganhou **5 campos** (seção 10) e nenhuma entidade.
16. **O que o Santander trouxe (versão 10, seção 3.16):** (a) **ajuda** na **API de pagamentos** (boleto, conta de consumo e tributo por código de barras, Pix, TED, tributo por campo, DDA), com o **workspace** como unidade de contrato e **duas etapas em todo pagamento** (consulta e confirmação, uma operação por vez); (b) **não ajuda** na cobrança, no Pix de recebimento, no extrato, no Pix Automático nem no CNAB; (c) o arquivo **não traz** horários, limites de chamada, códigos de erro, o endereço do token nem o certificado; (d) **sem webhook de pagamento** e **sem cancelamento**: o resultado vem por consulta (R24 e R28); (e) **IPVA de SP e MG, o Pix por Open Finance (Transferência Inteligente) e os tipos de workspace de corban, escrow e BaaS ficam fora do desenho**. O desenho ganhou **15 campos** (seção 10) e nenhuma entidade (a versão 10 entregue dizia 16, seção 3.17.1).
17. **O que o Bradesco trouxe em CNAB (versão 11, seção 3.17):** (a) **ajuda** em **cobrança por arquivo** (CNAB 400 e 240: sequência da remessa com janela de 10, nosso número de 11 posições, emissão pelo banco ou pelo cliente, pagamento parcial, Pix no boleto), em **pagamento por arquivo** (Multipag 240: inclusão liberada ou bloqueada, **alteração, bloqueio, liberação e exclusão por arquivo**, **lista de débito** autorizada no portal, tributos GPS, DARF, DARF Simples, GARE e FGTS), no **PAGFOR 500** com Pix, nos **recebimentos Pix em CNAB 750** (a cada 15 minutos, com revisão da cobrança) e no **extrato** (240 v5 com as categorias FEBRABAN e MT940); (b) **não muda**: a ideia de driver, matriz e canal; o CNAB entra como mais um canal do mesmo driver, e as ocorrências viram dados do mapa (R104); (c) **fica fora ou pendente**: rateio de crédito e débito automático da cobrança, cartão, depósito identificado e abertura massiva de contas (Q250-44); (d) **FGTS (pedido seu, com o manual 1.70):** um dono por etapa; o FGTS Digital **só arrecada por Pix**, **calcula a multa** e vence no **dia 20**; o ERP **gera o arquivo de histórico do Anexo I** e guarda a base pedida à Caixa (R100, Q250-46 e Q250-47); (e) **correção:** um campo da versão 10 repetia outro e saiu. O desenho ganhou **17 campos líquidos** (seção 10) e nenhuma entidade.
18. **O que a versão 12 trouxe (seção 3.18):** (a) **sua pergunta sobre a baixa:** o motor **não distinguia** os motivos; agora o mapa de ocorrências guarda o **motivo** (pagamento, cancelamento, decurso de prazo ou caducidade, baixa pelo banco, protesto, transferência para desconto) e **só o pagamento baixa o título**; os outros motivos **encerram a cobrança e deixam o título aberto com tratamento** (R107 e R108); (b) **ajuda** no **CNAB do Itaú** (cobrança 240 e 400, SISPAG 085 com exclusão e alteração por arquivo, SISDEB e Vendor), no **CNAB 240 de pagamentos da Caixa** (convênio de 12 posições, três etapas de retorno, cancelamento por arquivo, **varredura de DDA** e horários de corte) e no **Pix Automático em CNAB 150 da Caixa**; (c) do **pacote de bancos**: a **API de pagamento de boleto de cobrança do Bradesco**, a **cobrança, o Pix e o Pix Automático do Santander** e os guias do BB; (d) a **Celcoin**, que entra como **agregador** (driver `agregador`, R114); (e) **não muda**: a ideia de driver, matriz e canal; (f) **fica fora ou pendente**: SISDEB e débito automático, Vendor, mensagem de cobrança e o FGTS no SISPAG (Q250-50). O desenho ganhou **6 campos** (seção 10) e nenhuma entidade.
19. **O que a versão 13 trouxe (seção 4.15):** (a) **suas respostas:** Q250-2 a Q250-6 e Q250-8 a Q250-10 aprovadas como recomendadas (CNAB primeiro e API como segundo driver do mesmo banco; agregador como tipo de driver sem decidir a contratação; a régua do ERP decide e a aprovação do banco é só situação; segredo só como referência do cofre; webhook próprio com consulta sempre ligada; item de tributo provisório; manuais oficiais por sua conta; D-12 independente deste motor); (b) **o DDA e o Pix Automático entram no desenho** (as 4 entidades, 1 do DDA e 3 `Mov_Pix_*`); (c) **ordem dos produtos** (R115): **fase 1** cobrança, recebimento, folha e pagamentos; **fase 2** DDA e Pix Automático; (d) **XP** (R116): o portal só traz Open Finance. Efeito: **nenhuma entidade nem campo novo**; regras **R115 e R116**; pergunta **Q250-54**, porque você não disse **qual banco faz o quê**.
20. **O que a versão 14 trouxe (R117):** (a) a **NuPay for Business** (API 1.4) é de **checkout**, para **receber de clientes**; não serve para extrato, pagamento, Pix de conta, DDA nem CNAB da conta PJ; (b) o **pedido de API oficial** na comunidade do Nubank (20/02/2025) não mostra resposta oficial; (c) **o Nubank segue sem canal técnico** para a conta PJ e a NuPay fica **fora do motor bancário** (seria um meio de pagamento de loja, Q250-55). (d) o **PicPay Business** (gateway, carteira, Pix 1.5.0 e link de pagamento) também é de **recebimento de loja virtual**, sem extrato, saldo, envio de Pix, boleto, TED, DDA, CNAB nem Pix Automático (R118). Efeito: **nenhuma entidade nem campo novo**; regras **R117 e R118**; pergunta **Q250-55**.
21. **O que a versão 15 trouxe:** (a) **aprovadas** a Q250-13 (webhook do canal e os endereços da API e do token), a Q250-14 (dados de cobrança do item) e a Q250-17 (tentativa do Pix Automático); (b) a **Q250-20** foi **respondida em quase tudo** pelos manuais que você mandou (pagamento de boleto por API, Multipag e PAGFOR, cobrança em CNAB, TED, tributo, extrato e saldo): **faltam só o DDA e o Pix Automático do Bradesco**. Efeito: **nenhuma entidade nem campo novo**.
22. **O que a versão 16 trouxe (D-N655 a D-N658):** (a) a **revisão 56** aplicou este documento (16 entidades e 53 campos em 5 existentes); (b) o **cadastro de carteiras e convênios por conta**, criado pelo usuário em qualquer banco (`Cad_Conta_Bancaria_Carteira`); (c) o **produto `fgts_saldo_rescisorio`**: o módulo paga o FGTS e consulta o saldo para a rescisão; (d) o **CNAB 240 de cobrança da Caixa**: convênio de 7 posições, **sem variação**, carteira de 1 posição, **sem negativação e sem Pix Automático**; (e) o **extrato CNAB 240 da Caixa não traz o `E2eid` nem a contraparte**; (f) a **transmissão pelo Internet Banking da Caixa é por upload manual** (R120); (g) três PDFs da Caixa que o site bloqueou (Q250-56); (h) o **boleto é sempre PDF A4 no padrão do banco, por e-mail ou WhatsApp** (campo `ID_Documento_Boleto_Pdf`, R123).
23. **O que a versão 17 trouxe (D-N659):** (a) **resposta à Q250-15 (b):** o sandbox aceita tudo sem gravar no banco; (b) regra **R125** sobre o que o ambiente de teste prova e o que não prova; (c) **Q250-59**: teste controlado em produção antes de ligar cada banco; (d) nenhuma entidade nem campo novo.
24. **O que a versão 18 trouxe (D-N660):** (a) **resposta «para todos os bancos»:** carteira de cobrança cadastrada, n por banco, como parâmetro do envio (R126); (b) os **quatro produtos da fase 1** (pagamento, recebimento, envio de boleto e pagamento de colaboradores) em **todos** os bancos (R127); (c) as perguntas de produtos e de carteira dos bancos (Q250-12, 16, 18, 26, 31, 40 e 54) foram atualizadas; (d) **Q250-60**; (e) nenhuma entidade nem campo novo.
25. **O que a versão 19 trouxe (D-N664):** (a) **resposta do Itaú à Q250-15 (a):** as três baixas (pagamento, operacional e automática); (b) a **R29** refeita: só a baixa por pagamento baixa o título pago, a operacional é cancelamento pelo beneficiário e a automática é decurso de prazo, as duas **encerrando a cobrança sem pagar** (R107 e R108); (c) a leitura «baixa operacional é informativo» **sai**; (d) nenhuma entidade nem campo novo.
26. **O que a versão 20 trouxe (D-N665):** (a) **resposta à Q250-15 (c) e (d):** sem contrato Cash Management (mas o caixa pelo banco tem de ser previsto) e sem automação hoje com o banco; (b) **R128:** o motor desenha os produtos do Cash Management e os deixa sem canal até o contrato; até lá, CNAB com entrega manual; (c) a **R23** diz que a troca de cadeia de 15/09/2026 não pede ação, porque não há integração; (d) **Q250-61**; (e) nenhuma entidade nem campo novo.
27. **O que a versão 21 trouxe (D-N666):** (a) **resposta à Q250-16 (a), no boleto:** o boleto com Pix ou sem Pix é **opção do usuário e parâmetro global**, não de cada boleto; (b) **R129**; (c) a entidade **proposta** `Cad_Cobranca_Parametro` (6 campos, seção 4.22), **não aplicada** até o próximo «consolidar»; (d) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
28. **O que a versão 22 trouxe (D-N667):** (a) **resposta à Q250-16 (b):** os três tipos de tentativa do Pix Automático (`AGND`, `NTAG`, `RIFL`) ficam **todos ativos**, com **reenvio** quando o prazo passa; (b) o **Pix do boleto aceita pagamento depois do vencimento**; (c) **R130**; (d) pergunta nova **Q250-62** (quantos dias); (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
29. **O que a versão 23 trouxe (D-N668):** (a) **resposta à Q250-49 (d), no 7777:** é um código de «agência de cobrança» do Itaú para o gerenciamento do CNAB, não uma agência; (b) tabela 7744, 7788, 7777 e 9999 conferida; (c) **R131**; (d) continuam abertos o código 10 do Itaú e o item (e) da Caixa; (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
30. **O que a versão 24 trouxe (D-N669):** (a) **resposta à Q250-51 (a), na cobrança do Itaú:** a Mlegate tem **CNAB 240 e 400**; (b) **R132**; (c) pergunta nova **Q250-63** (layout padrão por conta ou carteira); (d) continuam abertos SISPAG, SISDEB e o meio de transmissão; (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
31. **O que a versão 25 trouxe (D-N670):** (a) **resposta à Q250-20, no Bradesco:** sem API de DDA nem de Pix Automático «por enquanto»; (b) **R133**; (c) continua aberto só se há DDA ou Pix Automático por **arquivo**; (d) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
32. **O que a versão 26 trouxe (D-N671):** (a) **resposta à Q250-51 (a), no Itaú:** prever **SISPAG e SISDEB**; (b) **R134** (o SISDEB sai de «fora do desenho» e entra como produto previsto e desligado, fase 2); (c) pergunta nova **Q250-64**; (d) continua aberto o meio de transmissão; (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
33. **O que a versão 27 trouxe (D-N672):** (a) **resposta à Q250-22 (a), no Bradesco:** prever o **TED por API**; (b) **página do portal lida:** TED 1.1.6 (27/08/2026), dias úteis das 06h30 às 17h, cliente pessoa jurídica; (c) **R135**; (d) pergunta nova **Q250-65** (manual atual 1.1.6); (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
34. **O que a versão 28 trouxe (D-N673):** (a) **resposta à Q250-22:** considerar todos os produtos do Bradesco (TED, tributo, extrato e saldo, boleto híbrido; todas as contas, leitura minha); (b) **três PDFs lidos** (TED 1.0.0, mTLS 1.0.0 e guia da credencial), **Q250-65 respondida**; (c) **R136** e **R137**; (d) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
35. **O que a versão 29 trouxe (D-N674):** (a) **resposta à Q250-23:** a Mlegate paga o débito veicular, que passa a **previsto** (R138); (b) **Q250-24 aprovada** (validar webhook, obter certificados de homologação, aviso pelo ERP); (c) pergunta nova **Q250-66**; (d) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
36. **O que a versão 30 trouxe (D-N675):** (a) **Q250-66 aprovada pela recomendação:** `debito_veicular` entra no próximo «consolidar»; os valores do SISDEB só com contrato; (b) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
37. **O que a versão 31 trouxe (D-N676):** (a) **resposta à Q250-43, no Bradesco:** os dois CNABs (cobrança 400 e 240) e os dois caminhos de envio (Net Empresa/WebTA e Host a Host); (b) **R139**; (c) pergunta nova **Q250-67** (campo `Meio_Transmissao` no canal, para os dois bancos); (d) continuam abertos contas e convênios, Multipag, PAGFOR, Pix 750 e conta-salário; (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
38. **O que a versão 32 trouxe (D-N677):** (a) **resposta à Q250-45, no Bradesco:** o extrato é lido **por API**; (b) **R140**; (c) nenhuma pergunta nova; (d) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
39. **O que a versão 33 trouxe (D-N678):** (a) **«seguir a recomendação»** nas Q250-29, 47, 58, 59 e 60; (b) **Q250-58, 59 e 60 confirmadas** (R124, R125 e R126); (c) **Q250-29**: validar o webhook do BB, aviso pelo ERP e a pergunta dos três endereços ao gerente; (d) **C374 aberta** no documento 188 (FGTS: dia 20 e multa de 40%); (e) nenhuma mudança no dicionário agora (continuam 1.268 entidades e 14.928 campos).
40. **O que a versão 34 trouxe (D-N679):** (a) **«consolidar»**: revisão 58 do dicionário, só com o que estava aprovado; (b) **`Cad_Cobranca_Parametro`** aplicada (1 entidade, 6 campos, com vigência); (c) **`debito_veicular`** aplicado em `Produto` (matriz e canal); (d) **ficaram de fora** `Meio_Transmissao` (Q250-67), o 7º campo de dias do Pix (Q250-62) e os valores do SISDEB; (e) **1.269 entidades e 14.934 campos**.
41. **O que a versão 35 trouxe (D-N680):** (a) **Q250-67 aprovada** (`Meio_Transmissao`, no próximo «consolidar»); (b) **Q250-62:** o Pix do boleto vale pelo prazo do boleto, sem 7º campo (**R141**); (c) **SISPAG em CNAB 240**, **SISDEB** como **recebimento** em **CNAB 240 ou FEBRABAN 150**, e o **CNAB 400** do Itaú pelo aplicativo web (`portal_manual`) (**R142**); (d) **Bradesco**: Débito Automático = equivalente ao SISDEB, em FEBRABAN 150 (**R143**), e Multipag/Folha em 240 e Pag-For em 500; (e) perguntas novas **Q250-68** e **Q250-69**; (f) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
42. **O que a versão 36 trouxe (D-N681):** (a) **quadro geral dos produtos por banco** (pagamentos, cobrança e débito automático) enviado por você; (b) **R144**: produtos e layouts de todos os bancos **previstos**, sem estrutura nova; (c) **débito automático** previsto e desligado na fase 2 em cinco bancos; (d) a **XP** ganha CNAB 240 (pagamentos e cobrança) e o **BB** ganha CNAB; (e) pergunta nova **Q250-70**; (f) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
43. **O que a versão 37 trouxe (D-N682):** (a) **quadro Multipag × Folha do Bradesco**; (b) **R145**: dois canais de pagamento no Bradesco, **Multipag** (padrão) e **Folha** (convênio e aprovação do RH isolados); (c) o **legado de 200 posições e o holerite 100/250 ficam fora**; (d) pergunta nova **Q250-71**; (e) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
44. **O que a versão 38 trouxe (D-N683):** (a) **quadro pagamentos gerais × folha, por banco**; (b) **R146**: a folha vai pelo **código do banco** (Itaú, Caixa) ou por **convênio e canal próprios** (Bradesco Folha, Santander, BB); a XP **não tem conta-salário**; (c) pergunta nova **Q250-72**; (d) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
45. **O que a versão 39 trouxe (D-N684):** (a) **«correto»** às Q250-68, 69 e 70 (recomendações aprovadas; ficam só as confirmações do gerente do Itaú e do Bradesco e da XP); (b) **Q250-71 detalhada** (contexto, quatro itens, exemplo e efeito de cada resposta); (c) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
46. **O que a versão 40 trouxe (D-N685):** (a) **respostas à Q250-71**: arquivo CNAB da folha, RH processa e aprova, funcionário de **qualquer banco** com banco, agência e conta no item, e pró-labore processado pela folha dentro da remessa; (b) **R147**; (c) leitura minha: canal **Multipag 240**; (d) ficam abertos **qual convênio** e **quem transmite**; (e) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
47. **O que a versão 41 trouxe (D-N686):** (a) **convênio de folha em parâmetro com vigência**, troca de banco a qualquer momento (**R148**); (b) **proposta** da entidade `Cad_Rh_Parametro_Pagamento_Folha` (seção 4.23, 8 campos, **não aplicada**); (c) pergunta nova **Q250-73**; (d) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
48. **O que a versão 42 trouxe (D-N687):** (a) **quem transmite**: o **Financeiro**, que controla as contas da empresa (**R149**); (b) a folha tem **três papéis**: o RH processa e aprova, o Financeiro transmite; (c) na Q250-71 fica só **qual convênio** o Bradesco liga; (d) nenhuma mudança no dicionário agora (1.269 entidades e 14.934 campos).
49. **O que a versão 43 trouxe (D-N688):** (a) **Q250-63 respondida** (seguir a recomendação): layout padrão na conta, exceção por carteira (**R150**), com **1 campo opcional proposto** (`Layout_Cnab` em `Cad_Conta_Bancaria_Carteira`); (b) **Q250-11 respondida**: o que sobra é só a Q250-54 (b) e (c); (c) nenhuma mudança no dicionário agora.
50. **O que a versão 44 trouxe (D-N689):** (a) **Q250-73 aprovada**: a entidade do parâmetro de folha entra no próximo «consolidar»; (b) **Q250-71 (a)**: o usuário escolhe o canal (Multipag ou Folha) a cada folha; (c) **Q250-72**: qualquer banco pode pagar a folha (**R151**); (d) nenhuma mudança no dicionário agora; o próximo «consolidar» leva **1.270 entidades e 14.944 campos**.
51. **O que a versão 45 trouxe (D-N690):** (a) **«consolidar»**: revisão 59 do dicionário; (b) **`Cad_Rh_Parametro_Pagamento_Folha`** aplicada (1 entidade, 8 campos, com vigência); (c) **`Meio_Transmissao`** aplicado no canal da conta; (d) **`Layout_Cnab`** aplicado na carteira; (e) **1.270 entidades e 14.944 campos**.
52. **O que a versão 46 trouxe (D-N691):** (a) **Q250-51**: seguir a recomendação, responder por banco na ordem da Q250-1; (b) **correção** do documento 254, que citava a Q250-11 por engano; (c) **Q250-27** (BB): «sim», você pede ao BB os itens (a) a (i), a pergunta espera a resposta do banco; (d) nenhuma mudança no dicionário (1.270 entidades e 14.944 campos).
53. **O que a versão 47 trouxe (D-N692):** (a) **Q250-46 aprovada** («sim, concordo»): um dono por etapa no FGTS e título nascido do valor oficial (R100); (b) **documento 252** aberto: 6 entidades propostas e 74 campos, 6 perguntas; (c) nenhuma mudança no dicionário agora (1.270 entidades e 14.944 campos).
54. **O que a versão 48 trouxe (D-N694):** (a) **Nubank sem API** para pagamentos e cobranças (resposta parcial à Q250-12; **R152**): sem driver, conta como hoje (R20); (b) pergunta nova **Q250-74** (como atender os quatro produtos no Nubank); (c) nenhuma mudança no dicionário agora (1.270 entidades e 14.944 campos).
55. **O que a versão 49 trouxe (D-N695):** (a) **Q250-74 aprovada** («sim», Nubank só como conta); (b) **lista do que cada banco faz** e **bancos que atendem naquele momento** (**R153**), sem campo novo, com Nubank e XP entrando a qualquer momento; (c) pergunta nova **Q250-75**; (d) nenhuma mudança no dicionário (1.270 entidades e 14.944 campos).
56. **O que a versão 50 trouxe (D-N708):** (a) **CNAB 400 e GRCSU lidos** e **números dos códigos do CNAB 240 lidos** (seção 3.20); o webservice repetido é o mesmo da versão 8; o Tradutor CNAB do Pix Automático **não faltava** (já lido na versão 12; corrigido na versão 51); (b) **Caixa com dois canais e dois mapas, 240 e 400** (**R154**); (c) **convênio de 7 dígitos e versão de layout 007** (**R155**); (d) **retorno da Caixa com Pix e forma de liquidação**, quase tudo com campo (**R156**); (e) **GRCSU fora do motor**; (f) perguntas novas **Q250-76 e Q250-77**; (g) nenhuma mudança no dicionário (1.270 entidades e 14.944 campos).
57. **O que a versão 51 trouxe (D-N709):** (a) **resposta à Q250-76 (b):** a Mlegate **não é entidade sindical**, então a **GRCSU fica fora do motor** (**R157**); (b) o **Tradutor CNAB do Pix Automático** que você mandou é **o mesmo arquivo da versão 12**: eu tinha dado como faltando por engano (**Q250-56 a encerrada**); (c) **releitura** (seção 3.21): **só produção, sem arquivo de teste** (corrige a versão 12), leiaute **sem as posições** da recorrência e do TXID, códigos de retorno **do débito automático**; (d) **`cnab_150` da Caixa bloqueado** até o leiaute completo e Pix Automático da Caixa pela API (**R158**); (e) pergunta nova **Q250-78**; (f) nenhuma mudança no dicionário (1.270 entidades e 14.944 campos).


# 2. O que o dicionário já tem

O documento 09 (Tesouraria, seções 5 e 6) já traz o conteúdo das mensagens; o que falta é o transporte.

| Entidade | Campos | O que guarda |
|---|---|---|
| `Cad_Instituicao_Financeira` | 12 | Banco com ISPB, COMPE, SWIFT e vigência |
| `Cad_Conta_Bancaria` | 23 | Conta com vigência, `Convenio_Cobranca`, `Carteira_Cobranca`, `Layout_Cnab` {240, 400}, `Chave_Pix` |
| `Mov_Remessa_Bancaria` | 9 | A remessa: tipo {cobranca, pagamento}, `Canal_Transmissao` {arquivo_cnab, api, open_finance}, `ID_Provedor_Integracao` (domínio `tipo_provedor_integracao_bancaria`), sequencial e nome do arquivo, tipo de serviço do lote |
| `Mov_Remessa_Bancaria_Item` | 33 | Cobrança (segmentos P, Q e R: nosso número, desconto, multa, mora, IOF), pagamento (A, B e C: favorecido, `Forma_Lancamento`, `Chave_Pix_Favorecido`, `Codigo_Barras`, retenções) e `Status_Autorizacao_Api` |
| `Mov_Remessa_Bancaria_Item_Exterior` | 16 | Pagamento ao exterior |
| `Mov_Retorno_Bancario` e `_Item` | 6 e 22 | O retorno e cada ocorrência: tipo {aceito, rejeitado, informativo}, código padrão, valores, `E2eid`, `ID_Baixa_Gerada`, tratamento |
| `Mov_Extrato_Bancario` | 14 | Linha de extrato; `Origem_Importacao` {cnab_retorno, api_banco, api_open_finance, manual} |
| `Mov_Conciliacao_Bancaria` | 8 | Conciliação |
| `Cad_Regua_Cobranca` (e faixa e execução) | 7, 11 e 4 | A régua de cobrança de clientes |
| `Cad_Dfe_Driver`, `Mov_Dfe_Transmissao`, `Mov_Dfe_Tarefa` | 9, 20 e 9 | **Os padrões a copiar** para os documentos fiscais: plugin com vigência, trilha de envio e fila com chave de idempotência |
| `Cad_Autoridade_Fiscal_Credencial`, `Cad_Certificado_Digital` | 16 e 14 | **O padrão de credencial:** referência ao cofre, URL de webhook, vencimento com aviso |

**O que falta** (e é o objeto deste documento): o registro dos drivers de banco; a credencial por conta, produto e ambiente; a trilha das mensagens com idempotência e nova tentativa; a situação e o histórico da remessa; a tradução dos códigos de cada banco; o DDA; as recorrências do Pix Automático; os dados dos tributos; os comandos de instrução da cobrança e os dados de protesto, validade e pagamento divergente do boleto.

# 3. O que as fontes dizem

**Aviso sobre a qualidade.** Esta seção resume o que li. Está dividida pelo que foi **lido literalmente** e pelo que veio de **resumo automático** do trecho que a ferramenta de leitura não devolveu (marcado "resumo"). Os portais oficiais dos bancos (BB, Itaú, Santander, Sicoob, Bradesco, Caixa e BTG), o portal da Febraban e a especificação oficial da API Pix do Banco Central **não puderam ser abertos** (a ferramenta recusou os endereços). **Exceção:** o Itaú, cuja documentação oficial você enviou em arquivos (seção 3.10). A seção 11 lista tudo.

## 3.1 O CNAB 240 da Febraban

- **Estrutura** (lida em três manuais de banco: Santander V2.7 de 14/09/2017, Banrisul V10.3 de 10/03/2021 e TOTVS/Santander V11.1 de 09/2019): arquivo de texto com registros de **240 posições**, em cinco tipos: 0 (cabeçalho de arquivo), 1 (cabeçalho de lote), 3 (detalhe), 5 (fechamento de lote) e 9 (fechamento de arquivo). Um lote tem **um só tipo de serviço**. O Banrisul acrescenta fim de linha CR+LF e o byte 1A no fim do arquivo.
- **Versões:** nenhuma fonte lida traz o histórico oficial da Febraban. Vi a V10.1 (15/07/2016, manual de pagamentos), a V10.3 (Banrisul, 2021) e o V2.7 do Santander (cobrança, 2017). **Uma fonte de software house** (TecnoSpeed, 08/04/2025) afirma que a versão **10.11**, em vigor em 01/07/2024, trouxe o segmento **J-53** (obrigatório quando o pagador original tem vínculo DDA com o titular da conta) e "campos específicos para Pix", **sem detalhar nenhum**. Os manuais de banco que li falam em **J-52**, e nenhum menciona J-53: **conflito não resolvido**.
- **Cada banco foge do padrão** (Santander e Banrisul lidos lado a lado): o sacador/avalista vai no segmento Q no Santander e no Y-01 no Banrisul (que rejeita o título se vier no Q); a mensagem do segmento S tem 100 posições num e 140 no outro; os códigos de movimento e de motivo de retorno são numéricos num e alfanuméricos no outro; o nosso número tem 20 posições alfanuméricas no Santander. **Conclusão para o desenho:** o layout é **por banco e versão**, nunca "o CNAB".

## 3.2 CNAB de cobrança

- **Remessa:** segmentos P (título, obrigatório), Q (pagador, obrigatório), R (desconto 2 e 3, multa, mensagem, débito automático), S (mensagens impressas), Y-01 (sacador/avalista), Y-50 (rateio de crédito, até quatro beneficiários) e Y-53 (tipo de pagamento, valor máximo e mínimo, no Banrisul). **Retorno:** T (confirmações, rejeições, liquidação e tarifas) e U (valores pagos e creditados).
- **Comandos de remessa** (campo C004 do Santander V2.7, lido): 01 entrada de título; 02 pedido de baixa; 04 e 05 concessão e cancelamento de abatimento; 06 alteração de vencimento; 07 e 08 concessão e cancelamento de desconto; 09 protestar; 11 sustar protesto e manter em carteira; 12 transferência de carteira; 31 alteração do seu número; 41 cancelar protesto; 47 não protestar.
- **Ocorrências de retorno** (C044): 02 entrada confirmada; 03 entrada rejeitada; 06 liquidação; 09 baixa; 17 liquidação após baixa; 25 protestado e baixado; 26 instrução rejeitada; 28 débito de tarifas; 29 ocorrências do pagador; 30 alteração rejeitada. Os motivos de rejeição vão de 01 a 95 (os de 51 a 95 não estavam no trecho lido).
- **Carteira:** 1 simples e 3 caucionada (Santander); o Banrisul fala em carteiras 2, 3 e 4 (desconto) por resumo.

## 3.3 CNAB de pagamento

- **Segmentos** (manual de pagamentos do Santander, TOTVS, Sicredi e MUFG): **A** (crédito em conta, DOC, TED, poupança e ordem de pagamento), **B** (complemento: tipo e CPF/CNPJ do favorecido, endereço, vencimento, valores, ISPB), **C** (complemento de tributos e conta de pagamento), **J** (boleto, com código de barras de 44 posições), **J-52** (pagador, beneficiário e sacador por CPF/CNPJ), **N** (tributos sem código de barras), **O** (contas e tributos com código de barras), **W** (complemento de FGTS) e **Z** (autenticação do pagamento, no retorno).
- **J-52:** um manual o descreve como **obrigatório para todos os boletos** (Sicredi) e outro como **opcional, obrigatório a partir de R$ 250.000** (Mercantil e Caixa). No manual da Sicredi, as inscrições de pagador e beneficiário são validadas junto à CIP. É mais um sinal de que a regra é **por banco**.
- **Tipo de serviço do lote** (G025): 20 fornecedor; 22 tributos e contas; 30 salários; 03 boleto eletrônico (retorno vem como 01); alguns bancos usam 98 (Mercantil). **Forma de lançamento** (G029): 01 crédito em conta; 03 DOC; 10 ordem de pagamento; 41 TED; **45 Pix transferência** (só no manual da Sicredi); 11 contas com código de barras; 16 DARF; 17 GPS; 18 DARF Simples; 30 e 31 títulos. A MUFG não usa 03 nem 45.
- **Ocorrências de retorno** (G059, até cinco códigos por campo): 00 pagamento efetuado; 01 insuficiência de fundos; 02 cancelado pelo pagador; BD inclusão efetuada; BE alteração efetuada; BF exclusão efetuada; 5A agendado; NA cancelado por falta de aprovação; SS cancelado por saldo insuficiente; ZK boleto já liquidado; RR pagamento duplicado; ZI e AT erros de CNPJ no J-52. **Os códigos mudam de banco para banco**; a tabela completa de nenhum banco foi lida inteira.
- **Agendamento e aprovação:** na MUFG, o arquivo pode agendar até **30 dias** e a alteração e o cancelamento valem até D-1 útil; no Mercantil, após o envio, os pagamentos **precisam da aprovação dos procuradores** até o horário limite do sistema; a Caixa processa de hora em hora, das 6h às 15h, com pré-crítica em até 30 minutos. Na MUFG, os feriados adiam transferências e boletos e antecipam tributos.
- **Tributos:** as fontes citam GPS, DARF, DARF Simples, DARJ, GARE, FGTS, DAE, IPVA, DPVAT e licenciamento. **As posições do segmento N não foram lidas** (uma fonte só tem o início), e a lista de códigos de identificação do tributo (1 CNPJ, 2 CPF, 3 PIS, 4 CEI, 6 número de benefício, 7 título, 8 DEBCAD, 9 referência) vem da MUFG. Da fonte de fornecedor (Omie): o tributo exige CNPJ cadastrado, "guia vencida geralmente não é processada" e, com mais de dois códigos de pagamento, usa-se o de maior valor.
- **Z (autenticação):** só o manual do Mercantil o descreve literalmente (um Z para cada pagamento efetivado, com a autenticação nas posições 15 a 78).

## 3.4 Pix, CNAB 750 e Pix Automático

- **Pix no CNAB 240:** **só o manual da Sicredi** o descreve (forma 45; câmara 009; segmentos A e B com a chave Pix no B; os tipos de chave 1 a 5, incluindo "dados bancários"). O padrão de referência que li (V10.1) não traz Pix, e **não existe segmento J-52 de Pix** nas fontes lidas. Resultado: **o Pix por arquivo é recurso de cada banco, não do padrão**.
- **API Pix do Banco Central:** o Manual de Padrões para Iniciação do Pix (MPI) lido é a **versão 2.10.0** (com a 2.11.0-rc1 já anunciada); a Agência Gov (08/09/2026) informa que as versões 2.10.0 do MPI e da API Pix foram publicadas pela Instrução Normativa BCB 769, com melhorias na gestão das recorrências do Pix Automático. **A especificação oficial da API (repositório do BCB) não foi lida**: os caminhos abaixo vêm do guia técnico da Sicredi (janeiro de 2026, que cita a especificação 2.6.3): `POST /v3/cob` (cobrança imediata), `POST /v2/cobv` (com vencimento; trecho em resumo), `PUT /webhook/{chave}` e `POST /oauth/token`; escopos `cob.read`, `cob.write`, `cobv.read`, `cobv.write`, `webhook.read` e `webhook.write`. O QR Code é montado com o campo `pixCopiaECola`; o `txid` da cobrança imediata tem 26 a 35 caracteres.
- **QR Code (MPI, lido):** estático (chave obrigatória), dinâmico (a URL do recebedor é obrigatória; valor e `txid` não vão no QR) e composto (inclui a URL da recorrência). A URL tem no máximo 77 caracteres, sem protocolo e só HTTPS.
- **Pix Automático (guia do BCB v1.0 de 14/11/2024, lido em parte; Banrisul/CNAB 750 v1.0 de fev/2025, lido):** a recorrência é criada pelo recebedor como "pendente de confirmação" e só aceita cobrança depois de confirmada pelo pagador (a solicitação pendente expira em até 30 dias); são **quatro jornadas** de autorização; o identificador da recorrência tem **29 posições**; a instrução de cobrança (mensagem pain.013) segue entre **2 e 10 dias antes** da liquidação (resumo); a retentativa vai até **3 datas em 7 dias corridos**, com o mesmo valor (resumo). O **CNAB 750** é a alternativa em arquivo: registros 0, A (recorrência), B (solicitação), C (agendamento), D (complemento), 4 (EMV, só no retorno) e 9; status de retorno 11, 12, 18, 21, 24, 27, 29, 30, 33 e 34. Segundo o guia da Sicredi, ela só atende o Pix Automático recebedor **por API**.
- **Prazos novos:** o Pix Automático em contas-salário vale a partir de julho de 2027 e a cobrança híbrida (boleto com QR Pix) teria nova regulamentação a partir de fevereiro de 2027 (notícia de 21/09/2026; as datas são da notícia e **não conferi na norma**).

## 3.5 APIs dos bancos

Todas as informações abaixo vêm de fontes **secundárias** (páginas de ajuda da Omie, do CIGAM e da Alterdata, fórum do ACBr e manuais de integração) e, onde indicado, do portal da Sicredi e do Inter. **O Itaú agora tem documentação oficial (arquivos que você enviou; seção 3.10), e a linha dele abaixo foi corrigida por ela.** Nenhuma documentação oficial do BB, do Santander, do Sicoob ou do BTG foi lida. **O Bradesco também tem agora documentação oficial (seção 3.11), e a linha dele foi corrigida por ela.**

| Banco | O que a API cobre (fontes) | Autenticação | Teste | Como volta a baixa | Pegadinhas citadas |
|---|---|---|---|---|---|
| **BB (001)** *(oficial, arquivos enviados; seção 3.13)* | Cobrança (boleto com ou sem Pix, Pix e Pix Automático no boleto, alteração, baixa, retorno por API e baixa operacional), **Pix v2 com Pix Automático**, **extrato**, **PagBB (Pix em lote com liberação)**, BB Pay, validação de contas e fundos; **sem pagamento de boleto, tributo, TED e folha, DDA nem CNAB** nos arquivos | Token OAuth (credenciais do cliente) + **chave da aplicação na URL**; mTLS nos endereços `mtls` (leitura minha); **escopo por produto** | **Sandbox, homologação e produção** na cobrança; homologação e produção nos demais | **Webhook de baixa operacional (mTLS)**, consulta de baixa operacional (5 dias, convênio habilitado), listagem de boletos e **retorno do convênio por API** | Nosso número de 20 posições numerado pela empresa; alteração por indicadores S/N; **a API oficial altera o valor** (a fonte secundária dizia que não); cancelar ou prorrogar só 30 min após o registro (fonte secundária, não confirmado nos arquivos) |
| **Itaú (341)** *(oficial, arquivos enviados; seções 3.10 e 3.18)* | Boleto sem Pix (Cash Management v2: emissão, simulação e 14 instruções) e com Pix (`/boletos-pix`), consulta de detalhe, extrato da carteira de cobrança, Pix regulatório v2 (cobrança imediata, com vencimento e em lote, Pix recebidos, devolução), Pix Automático completo e SISPAG (inclusão só de Pix); **sem pagamento de boleto, tributo, TED e folha por API, DDA nem extrato da conta nos arquivos**; **CNAB (versão 12, seção 3.18.2):** cobrança em 240 e 400, SISPAG 085, SISDEB e Vendor | OAuth2 com credencial do portal e **certificado dinâmico** ativo; um endereço de token por produto; webhooks de Pix e de Pix Automático com **mTLS** (o ERP confia na autoridade do Itaú); webhook de boleto com OAuth do lado do ERP | **Sandbox** no portal, sem certificado e com token de 5 minutos; a simulação do boleto só valida | **Webhook** (baixa efetiva e operacional; Pix por chave; recorrência e cobrança do Pix Automático) **e** consulta (extrato da carteira, detalhe do boleto, Pix) | Nosso número de 8 posições, obrigatório na carteira 109 e sem repetir por 45 dias; seu número com 10 posições; até 4 instruções na emissão (a consulta mostra 3); consulta de Pix até 2 anos; devolução de Pix assíncrona; cadeia de certificados trocada até 15/09/2026; **API antiga de Pix em desativação**. De fonte secundária, **não confirmado**: cancelar só 24 h após o registro; só um entre protesto e negativação |
| **Bradesco (237)** *(oficial, arquivos enviados; seções 3.11, 3.12 e 3.17)* | Cobrança (registro, alteração, baixa, consulta, listas de liquidados, pendentes e baixados, protesto e negativação, rateio de crédito e webhook), Pix de recebimento (cobrança imediata, com vencimento e estática, locations, devolução, webhook por chave) e **pagamento de Pix** (API de transferência), **boleto híbrido com QR Code**, **TED**, **tributo e conta de consumo por código de barras**, **saldo e extrato**, débito automático de arrecadação e débito veicular (PR e MG); **pagamento de boleto de cobrança por API (versão 12, seção 3.18.4)**; **sem DDA nem Pix Automático nos arquivos nem no catálogo público do portal (versão 15)** (o Multipag e o CNAB vieram na versão 11, seção 3.17) | **mTLS** com certificado A1 de autoridade certificadora (autoassinado na homologação) e credenciais `client_credentials`; **dois endereços de token** (cobrança e Pix); token de 1 hora; a credencial só vale com o certificado que a gerou | **Sandbox** (plano na hora, certificado autoassinado); produção em até 48 horas | **Webhook** (pagamento do boleto, Pix por chave), cadastrado por API **e por e-mail com o certificado**, e consulta (liquidados, pendentes, baixados, Pix) | Nosso número de até 11 posições sem dígito; datas `DD.MM.AAAA`; valor com ponto; texto sem acento; até 3 descontos e bonificação; protesto aceito só 3 dias úteis depois do vencimento; consulta de liquidados até 60 dias do pagamento e com dados até D-1; API de cobrança **fora do ar das 00h às 03h**; contrato "175 – Registro via Webservice" e Net Empresa |
| **Santander (033)** *(pagamentos: oficial, seção 3.16; cobrança, Pix e Pix Automático: oficial, versão 12, seção 3.18.4)* | **Pagamentos por API (Payment Hub 1.1.7)**: boleto, conta de consumo e tributo por código de barras, Pix, TED, tributo por campo (GARE, DARF e GPS), IPVA de SP e MG, DDA e Pix por Open Finance; **cobrança** (workspace, registro, instruções de baixa e protesto, consulta de liquidados), **Pix imediato e com vencimento** e **Pix Automático**, agora também pelos arquivos oficiais (versão 12) | Pagamentos: **token OAuth (JWT)** e o cabeçalho `X-Application-Key` (o endereço do token e o certificado não constam no arquivo, Q250-41); cobrança, nas fontes secundárias: Client ID e secret e **certificado A1 próprio** (o da NF-e serve); "workspace" criado na configuração | Pagamentos: **três ambientes** (sandbox, homologação e produção); cobrança: fontes **divergem** (uma diz que não há teste, outra cita um sandbox "com bugs") | Pagamentos: **só consulta** (por identificador ou lista), sem webhook de pagamento; DDA: webhook cadastrado no workspace, sem detalhes no arquivo; cobrança: **webhook** com regras rígidas: HTTPS, responder 200 na hora, tratar duplicidade, aceitar GET e POST; consulta por data de liquidação | Convênio informado por e-mail; baixa 1 min após o registro; certificado vencido bloqueia o registro |
| **Sicoob (756)** | Cobrança bancária v3 (produção e sandbox listados) | Client ID e secret do banco | **Sandbox** (resposta fixa) | Automática (mecanismo não descrito) | Cancelar ou prorrogar só 30 min após o registro; a v2 não tem data de fim |
| **Sicredi (748)** *(portal lido)* | Cobrança (híbrida, comandos, webhooks de liquidação e estorno), Pix, **Multipag** (boleto, tributo e Pix, com DDA), conta salário, extrato e saldo | Pix, Multipag, extrato e saldo: **mTLS + OAuth2**; cobrança: OAuth2 com senha do internet banking, **sem** mTLS; certificado por CSR | Alguns, conforme o guia | **Webhook** (Pix, cobrança, Multipag) e consulta | Token de cerca de 1 hora; certificado às vezes em DER (converter) |
| **Inter (077)** *(portal lido)* | Cobrança com Pix, pagamentos (código de barras, DARF, lote), Pix, extrato, saldo, Pix Automático | mTLS e OAuth, credencial e certificado gerados **juntos** (validade de 1 ano) | **Sandbox** no portal | Via API quando liquida | Só conta PJ; uma aplicação por conta; manuais de CNAB e validador no portal |
| **BTG (208)** | Boleto com Pix | Fluxo de **consentimento** no site do banco | Não citado | Não citado | Sem remessa de arquivo |
| **Nubank** *(contrato da conta PJ e uma fonte de concorrente)* | Boleto de cobrança emitido pelo próprio Nubank, Pix (chave e QR), TED, pagamento de boletos e débito automático, quatro perfis de acesso; **uso pelo app**. **Sem API pública** segundo a OpenPix (fornecedor concorrente); a **NuPay for Business** (versão 14) é API de **checkout** para receber de clientes, não de conta PJ (R117) | Sem menção a token, chave ou OAuth | Não citado | Não citado | Não achei CNAB, DDA nem integração com ERP; a página do Tecnoblog sobre cobrança por Pix não abriu |
| **XP (XP Empresas)** *(páginas da XP, lidas)* | Conta digital com Pix, TED, pagamentos em lote, DDA e boletos de cobrança, citados em texto de marketing; o portal de desenvolvedores lido só traz **Open Finance** (consentimento e pagamentos Pix para participantes) | Cadastro de chaves no portal (Open Finance) | Não citado | Não citado | Não achei API de cobrança, extrato ou pagamento para empresa, nem CNAB; as páginas de boletos e de pagamentos e a documentação do portal não foram lidas |
| **Caixa (104)** *(oficial, arquivos enviados; seção 3.14)* | **Cobrança por webservice SOAP/XML** (registro, alteração, baixa e consulta de um título por chamada; boleto simples e híbrido com Pix) e **Pix Automático** por API REST; **CNAB 240 de pagamentos (manual v036, versão 12, seção 3.18.3)** e **Pix Automático em CNAB 150** | Cobrança: **hash SHA-256 dentro da mensagem**, sem segredo; Pix Automático: OAuth e `apikey` | Pix Automático: sandbox e **testes obrigatórios** antes da produção; cobrança: não citado | **Só por CNAB**: o webservice não tem webhook nem liquidação; retorno consolidado do dia e outro a cada 15 minutos | Horários por operação; amostra do boleto próprio validada pelo banco; manual de uso restrito a beneficiários com contrato |

**Nubank e XP:** a ausência de API e de CNAB vale **para as páginas que li**; não significa que o banco não ofereça o serviço sob contrato (a XP diz que a conta tem DDA e pagamentos em lote). **Leitura minha do conjunto:** (a) **a credencial vence** (certificado, escopo, assinatura de produto), e vence sem aviso comum; o ERP precisa vigiar. (b) **O teste real é irregular**: o Itaú tem sandbox no portal (documentação oficial), o Santander tem fontes que divergem, e em vários bancos só há uma "etapa de validação" que registra. (c) **A baixa por webhook exige que o ERP tenha um endereço público**, com HTTPS e resposta imediata; onde o banco não oferece webhook, é consulta. (d) **Prazos mínimos de cancelamento** (30 min no BB e no Sicoob; 24 h no Itaú; 1 min no Santander para baixar) são regras do banco, que o driver precisa conhecer.

## 3.6 DDA (Débito Direto Autorizado)

Lido o layout do Banrisul (padrão Febraban de 240 posições) e o manual do Santander: o banco entrega ao ERP, em arquivo de **retorno**, os boletos emitidos contra o CNPJ da empresa (e dos CNPJ agregados, como filiais). Cada título vem em **três segmentos, sempre na ordem G, H e Y-03** (G: dados do beneficiário e do título; H: beneficiário original, sacador, descontos, multa e mensagens; Y-03: dados do pagador). O código de movimento do G é 01 (entrada), 02 (baixa pelo beneficiário) ou 31 (alteração). A **chave do título** é o código do banco mais as posições 20 a 44 do código de barras (o campo livre). Tributos e concessionárias não entram no DDA. Pelo manual do Santander, o DDA **não é débito automático**: o pagamento só ocorre com a ordem do pagador. A Caixa chama a captura de "Varredura DDA" (G, H e Y-03) e a Sicredi oferece DDA dentro da API Multipag.

## 3.7 Open Finance e agregadores

- **Open Finance:** as Resoluções BCB 406/24 e 407/24 criam a **jornada sem redirecionamento** para a iniciação de pagamento (prazos de 14/11/2024 e 02/01/2026). A instituição de pagamento que atua como **iniciadora** precisa de capital e patrimônio adicionais de R$ 2 milhões (Machado Meyer). Em 22/06/2026 a Forbes noticiou que o consentimento passa a poder cobrir saldo e limite na vinculação ao Pix por aproximação. **Leitura minha:** a Mlegate não será iniciadora; usará o Open Finance, se quiser, **por meio de um banco ou de um agregador**.
- **Agregadores:** TecnoSpeed PlugBank ("mais de 40 bancos" na página, "mais de 35" no carrossel; DDA, pagamentos e extrato por arquivo ou API), Transfeera, eSales (que a Senior usa para o Pix, em fase piloto, com Itaú, Santander, Sicredi, BTG e Bradesco; BB e Caixa só boleto). A TecnoSpeed estima **30 a 80 horas por banco** na integração direta no texto principal e **240 a 280 horas** no FAQ do mesmo artigo (as duas cifras estão na mesma página; são alegação do fornecedor, que vende o hub).

## 3.8 O que isso exige do desenho

| O que as fontes mostram | O que o desenho faz |
|---|---|
| Layout por banco e versão | Driver com versão e vigência; mapa de ocorrências por driver |
| Banco com várias APIs e credenciais diferentes por produto | Canal por conta **e produto** e **ambiente** |
| Credencial que vence (certificado, escopo, produto) | Vencimento e aviso no canal; segredo só no cofre |
| Webhook com regras rígidas e mudança de payload | Mensagem registra o corpo bruto; o processamento é separado da recepção |
| Sem ambiente de teste em alguns bancos | Matriz de capacidades diz `Ambiente_Teste`; homologação nunca baixa título |
| Prazos mínimos, horários de corte, agendamento de 30 dias | Matriz com corte e limite de agendamento; regras de prazo no driver |
| Pagamento exige aprovação no banco | Situação `aguardando_aprovacao_no_banco` na remessa |
| Código de retorno alfanumérico que muda por banco | Mapa com vigência e código bruto guardado |
| DDA e Pix Automático como serviços à parte | Quatro blocos (você pediu o desenho do DDA e do Pix Automático na Q250-7; a implantação deles é a fase 2, R115): DDA (seção 4.8), Pix Automático (4.9, 4.10 e 4.18), item de tributo (4.11) e dados de cobrança do item (4.17) |
| Endereços de API e de token que mudam por ambiente e por versão (Itaú) | `Url_Base_Api` e `Url_Token_Autenticacao` no canal, e não no código |
| Webhook em que o ERP também se autentica (OAuth do ERP no boleto, mTLS no Pix) | Entidade do webhook do canal (seção 4.16) |
| Banco que pede protesto, negativação, validade e pagamento divergente no registro do boleto | Dados de cobrança do item (seção 4.17) |
| Certificados do banco que **vencem e são trocados** (Bradesco: de 16/01/2027 a 07/10/2027, com cadeias diferentes) | Entidade dos certificados de confiança do banco (seção 4.19) |
| Janela diária em que a API do banco sai do ar e horário de abertura (TED às 06h30) | `Indisponivel_De`, `Indisponivel_Ate` e `Horario_Abertura` na matriz de capacidades |
| Lote de Pix que o banco só paga depois de **liberado pelo cliente, por API** (PagBB do BB) | Situação `aguardando_liberacao` da remessa, `Liberacao_Do_Lote` na matriz e `Id_Lote_Banco` na remessa (R58) |
| Certificado que o banco **troca numa data combinada**, com cadeia própria (BB) | `Data_Inicio_Uso_Banco` e `Origem_Da_Cadeia` na tabela de certificados (seção 4.19, R61) |
| Extrato que mistura lançamento e **linhas de saldo**, com contrapartida e identificador de 64 posições (BB) | `Situacao_Lancamento` = `em_processamento`, quatro campos de contrapartida e `Identificador_Unico_Transacao` no extrato (R57) |

## 3.9 Os sete bancos da Mlegate (Q250-1)

Você respondeu que os principais bancos são **Bradesco, Itaú, Caixa Econômica, Banco do Brasil, Santander, Nubank e XP**, sem dizer para quê cada um é usado. O quadro mostra, por banco, o que as fontes confirmam e o que falta.

| Banco | CNAB 240 nas fontes | API nas fontes | O que falta |
|---|---|---|---|
| **Bradesco** | Pagamento (lista da Omie) e tributos em 240 e 500; cobrança por arquivo manual | **Oficial (arquivos enviados; CNAB na versão 11, seção 3.17):** cobrança completa (com split e webhook), boleto híbrido, Pix de recebimento, **pagamento de Pix**, **TED**, **tributo e conta de consumo (código de barras)** e **saldo e extrato** | **DDA e Pix Automático** (não vieram; o pagamento de boleto de cobrança por API veio na versão 12, seção 3.18.4, e o Multipag e o CNAB na versão 11); o contrato (175 Registro via Webservice, Net Empresa, Pix) |
| **Itaú** | Pagamento (lista da Omie); remessa manual de cobrança | **Oficial (arquivos enviados; CNAB na versão 12, seção 3.18.2):** boleto sem Pix e com Pix (emissão e instrução), extrato da carteira, webhook de baixa, Pix regulatório v2, Pix Automático completo e SISPAG (inclusão só de Pix; consulta de todos os pagamentos); **CNAB de cobrança, SISPAG 085 e SISDEB** | **Pagamento de boleto, tributo, TED e folha por API, DDA e extrato da conta** (nada disso veio); o contrato (Cash Management, SISPAG, Pix Automático) e o meio de transmissão do CNAB |
| **Caixa** | Pagamento (manual de 2018) e cobrança (Omie); **o CNAB 240 de pagamentos (v036) e o Pix Automático em CNAB 150 vieram na versão 12; faltam os manuais do CNAB de cobrança e do CNAB 750** | **Oficial (versões 8 e 9, seções 3.14 e 3.15):** cobrança por webservice SOAP/XML, **boleto impresso** e Pix Automático (API e convênio) | **CNAB 240 e 400 de cobrança e de retorno (a Caixa o exige), CNAB 750, pagamento (boleto, tributo, TED e folha), extrato, DDA e a API Pix comum** |
| **Banco do Brasil** | Pagamento (lista da Omie) e cobrança | **Oficial (versão 7, seção 3.13):** cobrança com webhook de baixa, Pix e Pix Automático, extrato e pagamento de Pix em lote (PagBB) | **Pagamento de boleto, tributo, TED e folha, DDA, CNAB**; o guia do webhook veio na versão 12 (seção 3.18.4) |
| **Santander** | Pagamento e cobrança V2.7 (manuais lidos) e DDA (manual lido) | **Oficial (versão 10, seção 3.16):** pagamentos por API (boleto, conta de consumo, tributo, Pix, TED, tributo por campo e DDA); cobrança, Pix e Pix Automático também oficiais (versão 12, seção 3.18.4) | **extrato do Santander**; o endereço do token e o certificado (os arquivos da versão 12 trazem a cobrança, o Pix e o Pix Automático, mas não o token de produção, Q250-51) |
| **Nubank** | Não consta | Sem API pública de conta PJ nas páginas lidas (a NuPay é de checkout, R117) | O que a conta PJ da Mlegate oferece, por contrato |
| **XP** | Não consta | Só Open Finance no portal lido | O que a conta XP Empresas oferece, por contrato |



## 3.10 A documentação oficial do Itaú (versões 3 e 4)

O Itaú é o primeiro banco com **documentação oficial** no levantamento. Na versão 3 você enviou cinco arquivos do **Itaú for Developers**; na versão 4 (19/11/2026), mais **21 arquivos** (APIs em OpenAPI e coleções do Postman). O conjunto cobre **cobrança** (emissão, instrução, consulta, extrato da carteira e webhook), **Pix** (recebimento na API regulatória v2 e Pix Automático completo) e **pagamento de Pix** (SISPAG). **Continuam sem documentação:** pagamento de boleto, de tributo, de TED e de folha; DDA; extrato da conta corrente; manual CNAB 240. O que as fontes secundárias diziam do Itaú (seção 3.5) fica corrigido por esses arquivos.

### 3.10.1 Os arquivos

| API (arquivo) | O que é | O que traz de útil | Limite |
|---|---|---|---|
| **Boletos, Emissão e Instrução** (Cash Management v2, OpenAPI 2.75.150) e coleção | Emissão e simulação do boleto **sem Pix** (registrado na CIP), consulta em lista e **14 instruções**, uma chamada para cada: abatimento, baixa, data de vencimento, juros, multa, valor nominal, data limite, seu número, protesto, negativação, desconto, pagador, sacador avalista e recebimento divergente | O contrato do registro e de cada instrução; todas pelo `id_boleto` (UUID); nosso número de 8 posições; até 4 instruções de cobrança | Endereço de token próprio; coleção lida só na estrutura |
| **Boleto com Pix** (OpenAPI 1.0.7) e coleção | `POST /boletos-pix`: o mesmo corpo do boleto, mais o bloco `dados_qrcode` (chave Pix, location e tipo de cobrança); etapas simulação e efetivação | **Substitui** o `/boletos_pix` que estava na API de Pix antiga | Só vi a emissão; não vi instrução própria do boleto com Pix |
| **Consulta de detalhe do boleto** (boletoscash v2, 1.3.0) e coleção | `GET /boletos`: o boleto com todos os dados | Confere o que foi registrado; seu número de 11 posições; texto do beneficiário de 48 | Mostra até **3** instruções (a emissão aceita 4) |
| **Boletos v3** (1.34.1, duas cópias) e coleção | Cadastro do webhook de baixa (efetiva e operacional) | Já lido na versão 3 | Não emite boleto |
| **Extrato de cobrança** (1.13.7) | As "francesas": posição da carteira de cobrança, movimentações e resumo | Conferência da carteira (R24) | É extrato da **carteira**, não da conta corrente |
| **Recebimentos Pix, regulatória v2** (OpenAPI 2.27.2) e coleção | Cobrança imediata (`cob`), com vencimento (`cobv`) e em lote (`lotecobv`), locations, Pix recebidos, **devolução** (criar e consultar) e **webhook por chave Pix** | É a API **vigente** de Pix; devolução assíncrona | O webhook só avisa recebimento por chave (a transferência com agência e conta digitadas não é avisada) |
| **Pix Recebimentos e Conciliações v2** (2.148.7) e **Regulatórias** (2.69.56), quatro cópias, "em desativação" | A API antiga de Pix | Só comparação com a nova | Não usar para driver novo (R31) |
| **Pix Automático** (OpenAPI 1.45.10) e coleção | **Completa:** location, recorrência (criar, consultar, listar e revisar, que só cancela), solicitação de confirmação, cobrança (criar, consultar, listar e revisar, que só cancela), retentativa, dados do pagador e dois webhooks (recorrência e cobrança) | Ciclo de vida inteiro, com estados e códigos de encerramento | Os três tipos de tentativa (`AGND`, `NTAG`, `RIFL`) não são explicados |
| **QR Code Pix Automático** (1.28.10, duas cópias) | A emissão da cobrança com QR, que a versão 3 já tinha lido | Já incorporado | Parte da API completa acima |
| **SISPAG** (arquivo "API Cash Management" 1.14.33) e coleção | `POST /transferencias` e consulta de pagamentos | **Inclui só Pix** (por chave, por dados bancários e por QR Code); cabeçalho `idempotency-key`; consulta de **todos** os tipos de pagamento | Boleto, tributo, TED e folha **não** entram por API |
| **Saque e Troco Pix** (1.0.7) e coleção | Serviço para quem **é agente de saque** | Nada para a Mlegate | Fora do desenho |
| **Página do portal** "APIs Regulatórias Pix Recebimentos" (PDF) | Regras de uso | Certificado dinâmico, mTLS, 5 segundos, consulta de 2 anos, devolução de 90 dias, troca da cadeia | Texto do portal, não contrato técnico |

### 3.10.2 O que mudou desde a versão 3

| Ponto | O que a versão 3 dizia | O que os arquivos novos dizem | Efeito |
|---|---|---|---|
| Emissão do boleto | Dentro da API de Pix (`/boletos_pix`, em desativação) | **Duas APIs:** Cash Management v2 (boleto sem Pix, com as instruções) e Boleto com Pix (1.0.7) | Dois produtos do mesmo banco, cada um com seu driver e seu canal (R32) |
| API de Pix vigente | "Regulatória v2 não veio" | **Recebida** (2.27.2) | O driver de Pix nasce nela (R31); devolução assíncrona (R36) |
| Pix Automático | "Só cria e cancela cobrança; sem consulta" | **API completa**, com solicitação, cobrança, retentativa, dados do pagador e dois webhooks | Entidade de tentativa (4.18), campos novos (4.9 e 4.10) e tipos de webhook (4.16) |
| Pagamento | "O Itaú não traz" | **SISPAG inclui só Pix** e consulta todos os tipos | R37; o resto do pagamento segue na fase A, por CNAB |
| Instruções de cobrança | "Até 3 ou até 4" | A **emissão** aceita 4 e descarta o excedente; a **consulta** mostra 3 | O driver monta até 4 e confere pela consulta (Q250-16) |
| Nosso número | "45 dias (a conferir)" | A emissão v2 confirma 8 posições e os 45 dias | R25 deixa de ser só do Itaú-v3 e passa a **confirmada** |
| Alteração do título | Não descrita | Uma chamada por campo, sobre o `id_boleto` | `Id_Externo_Banco` no item; R33 |
| Sandbox | "A confirmar se cobre a emissão" | Sandbox **sem certificado**, token de 5 minutos | Segue sem confirmar se cobre o boleto com Pix (Q250-15) |
| Extrato | "Extrato da conta não vem" | O arquivo é o extrato da **carteira**; o da conta continua faltando | Q250-9 |

### 3.10.3 O que o Itaú traz × o que o desenho tinha

| O que o Itaú exige ou oferece | O desenho da versão 3 | Resultado |
|---|---|---|
| `id_boleto` (UUID de 36 posições) em toda instrução | O item de remessa não tinha identificador do banco | Campo `Id_Externo_Banco` no item de remessa |
| Solicitação de confirmação com ciclo próprio (7 estados) | Só o status da recorrência | `Status_Solicitacao` na recorrência |
| Encerramento com **quem pediu** e **código** (recorrência e cobrança) | Texto livre `Motivo_Cancelamento` | `Solicitante_Encerramento` e `Codigo_Encerramento` na recorrência e na cobrança; o código bruto vai ao mapa (R35) |
| Cobrança com ciclo próprio (6 estados) e **até 4 tentativas**, cada uma com tipo, estado, data e `endToEndId` | Uma linha por cobrança, com os estados do guia do BCB | **Entidade nova** `Mov_Pix_Recorrencia_Tentativa` (seção 4.18); a cobrança fica com o estado do Itaú |
| Jornadas 1 a 4 e "aguardando definição" | Quatro jornadas | Valor novo em `Jornada` |
| Webhook de **recorrência** e de **cobrança** em separado (mTLS, com a autoridade certificadora do próprio Itaú); webhook de Pix **por chave**, com o sufixo `/pix` | Webhook sem Pix Automático e sem chave | Dois tipos novos e o campo `Chave_Pix` (seção 4.16) |
| ISPB do banco do pagador em consulta própria; no escopo complementar, agência e conta | Sem campo | `Ispb_Psp_Pagador` na recorrência; agência e conta ficam no corpo da mensagem (R21) |
| Devolução assíncrona, com estado e webhook | Sem regra | R36 |
| Cabeçalho `idempotency-key` no SISPAG | `Chave_Idempotencia` | Já cobre (R3) |

### 3.10.4 O que o Itaú ainda não traz

- **Pagamento de boleto, de tributo, de TED e de folha**, por API (o SISPAG só inclui Pix) e por CNAB 240.
- **DDA** e **extrato da conta corrente**.
- **Manual CNAB 240 e 400** (cobrança e pagamento) e os códigos de retorno.
- **Definições:** os três tipos de tentativa do Pix Automático e o "certificado dinâmico" (a **baixa operacional** o Itaú já explicou: versão 19, R29; o contrato Cash Management a Mlegate **não tem**: versão 20, R128).
- O **contrato** (Cash Management, SISPAG, Pix Automático) e o que a conta da Mlegate tem ativo.

### 3.10.5 Avisos do portal e das APIs que mudam o plano

1. **A API antiga de Pix está "em desativação".** O driver do Itaú para Pix nasce na API regulatória v2 (recebida). A devolução é assíncrona e a consulta só funciona no endereço novo.
2. **O prazo de troca da cadeia de certificados foi 15/09/2026 e já passou.** Se a Mlegate tem integração de Pix com o Itaú, ela precisa ter trocado a cadeia; se não trocou, a chamada falha (Q250-15 e R23).
3. **O Itaú pede "certificado dinâmico"** ativo. O webhook de Pix e os de Pix Automático chamam o ERP por **mTLS**: o servidor do ERP precisa **confiar na autoridade certificadora do Itaú** (que o Itaú publica no portal).
4. **O webhook precisa responder em até 5 segundos**; a consulta de Pix vai até 2 anos e a devolução vale por 90 dias. A consulta continua como rede de segurança (R12 e R24).
5. **A autenticação muda por produto:** emissão de boleto, SISPAG e sandbox têm cada um o seu endereço de token; as chamadas levam `x-itau-apikey` e `x-itau-correlationID` (e, opcionalmente, `x-itau-flowID`). Por isso o canal é **por conta e produto** (seção 4.4).
6. O **"webhook exclusivo"**, que entrega nome, documento e ISPB do pagador, é contratado à parte. Sem ele, esses dados **não têm campo próprio** e ficam no corpo da mensagem (seção 11.3).

## 3.11 A documentação oficial do Bradesco (versão 5)

O Bradesco é o segundo banco com **documentação oficial** no levantamento. Na versão 5 (19/11/2026) você enviou **dez arquivos** do portal Bradesco Developers (quatro deles repetidos): a API de **cobrança** (v1.6.4), a de **Pix recebimento / QR Code** (v1.1.1), a de **Pix transferências** (v1.0.3, pagamento de Pix), os manuais de **autenticação mTLS** (v1.0.0 para cobrança e v2.0.0 para Pix) e dois guias do portal. Você também disse que "todos os manuais do Bradesco estão" na página de produtos do portal; **a minha ferramenta de leitura foi recusada por essa página** (o portal bloqueia leitores automáticos), e por isso o que não veio em arquivo **não foi lido** (seção 11.2). **Continuam sem documentação:** pagamento de boleto, de tributo, de TED e de folha (Multipag e CNAB 240), DDA, extrato e saldo da conta, Pix Automático e o manual CNAB.

### 3.11.1 Os arquivos

| API (arquivo) | O que é | O que traz de útil | Limite |
|---|---|---|---|
| **Cobrança v1.6.4** | Registro, alteração, baixa, consulta de título e 2ª via, listas de **liquidados, pendentes e baixados**, protesto e negativação, **rateio de crédito (split)** e webhook de pagamento | Contrato campo a campo do registro (até 3 descontos, bonificação, juros e multa, pagamento parcial, decurso de prazo, débito automático, sacador avalista, mensagens); códigos de situação do título (01 a 35 e 51 a 59) e de erro (`CBTT` e `CBCA`) | Li o registro, a alteração, a baixa, o protesto, os liquidados, o split, o webhook e as perguntas frequentes; **não conferi campo a campo** o retorno das consultas de título e de 2ª via nem as listas de pendentes e de baixados |
| **Pix recebimento / QR Code v1.1.1** (97 páginas) | Cobrança imediata (`cob`), com vencimento (`cobv` e `cobv-emv`), QR Code estático (`cobe`), locations, Pix recebidos, **devolução** e **webhook por chave Pix** | A mesma família da API regulatória do BCB (o Itaú também usa); `txid` de 26 a 35 posições (25 no QR estático); webhook por chave com o payload do Pix e das devoluções | Li o objetivo, os endereços, o webhook, a devolução e os códigos de erro; **os campos de juros, multa e desconto da cobrança com vencimento não foram conferidos um a um** |
| **Pix transferências v1.0.3** | `POST /v1/spi/solicitar-transferencia` e consulta: **pagamento de Pix** por chave ou por agência e conta | `idtransacao` de até 35 posições, que não se repete; estados `CONCLUIDO`, `EM_PROCESSAMENTO` e `REJEITADO`; tarifa informada no retorno; consulta por `E2E` ou por `idtransacao` | Não vi pagamento de boleto, de tributo nem TED nessa API |
| **mTLS v1.0.0 (cobrança) e v2.0.0 (Pix)** | Como pegar o token: certificado de cliente e credenciais (`client_credentials`) | **Dois endereços de token** (um por família de produto), token de 1 hora, regras do certificado | Só o fluxo de autenticação |
| **Guias do portal** (dois arquivos) | Cadastro, assinatura do produto, plano sandbox (na hora) ou produção (até 48 horas), cadastro da aplicação | Exemplos de cobrança e de Pix transferência | Texto do portal, não contrato técnico |

### 3.11.2 O que o Bradesco traz × o que o desenho tinha

| O que o Bradesco exige ou oferece | O desenho da versão 4 | Resultado |
|---|---|---|
| **Até 3 descontos** (cada um com data) e **bonificação** (redução diária até o vencimento, em valor ou percentual) | O item de cobrança do dicionário tem **um** desconto e nenhuma bonificação | Campos novos em `Mov_Remessa_Bancaria_Item_Cobranca` (seção 4.17) |
| **Juros por percentual ao mês** ou por valor; multa **sempre em percentual** | O item só tem o valor de juros por dia | `Tipo_Juros_Mora` e `Percentual_Juros_Mora_Mes` (leitura minha: o segmento P do CNAB 240 também traz o código de juros; conferir no manual) |
| **Protesto ou negativação** em um só comando, com prazo em **dias corridos ou úteis** | Só `Dias_Protesto` | `Dias_Negativacao` e `Tipo_Dia_Prazo` |
| **Pagamento parcial** (permite sim ou não e quantidade) e **decurso de prazo** (dias em que o título ainda pode ser pago) | Só a data-limite e o recebimento divergente do Itaú | `Permite_Pagamento_Parcial`, `Quantidade_Pagamentos_Parciais` e `Dias_Decurso_Prazo` |
| Token de **1 hora**, e pedir token em excesso **pode bloquear** a credencial | Sem regra | `Validade_Token_Minutos` na matriz e a R39 |
| Webhook cadastrado **por API e por e-mail** (certificado público enviado ao banco, até 5 dias úteis) | A situação do webhook não tinha o estado de espera do banco | Valor novo `aguardando_banco` em `Situacao` (seção 4.16) e a R40 |
| O aviso de pagamento traz o **canal** (1 a 9; 4 = Pix, 8 = DDA), o **banco recebedor** e a **hora** | O item de retorno só tinha a data da ocorrência | `Codigo_Canal_Pagamento`, `Codigo_Banco_Recebedor` e `Hora_Ocorrencia` no item de retorno |
| Alteração de título em **uma chamada só**, com todos os dados | A R33 descreve o Itaú (uma chamada por campo) | A R41: o driver traduz o item de comando (R8) em cada modelo |
| **Rateio de crédito (split)** e **débito automático** | Sem desenho | Fora, até a Q250-19 |
| Pagamento de Pix por API própria (`EM_PROCESSAMENTO` e consulta em 1 minuto) | `pix_pagamento` na matriz, sem regra do Bradesco | R44 |

### 3.11.3 Comparação com o Itaú (mesma tarefa, dois jeitos)

| Ponto | Itaú | Bradesco |
|---|---|---|
| Autenticação | Certificado dinâmico e OAuth; um endereço de token por produto | **mTLS** com certificado A1 de autoridade certificadora (na produção) e **dois endereços de token** (cobrança e Pix); a credencial se gera **com o mesmo certificado** das chamadas |
| Sandbox | Sem certificado, token de 5 minutos | Plano sandbox na hora; certificado A1 **autoassinado**; produção em até 48 horas |
| Registro do boleto | `POST /boletos` (dois produtos: com e sem Pix) | `POST` de registro com CIP em cerca de 1 segundo, que devolve o código de barras e a linha digitável |
| Alteração | Uma chamada por campo, pelo `id_boleto` | **Uma chamada** com todos os dados (campos-chave não mudam) |
| Nosso número | 8 posições, 45 dias sem repetir | `nuTitulo` de até 11 posições, **sem dígito**; o prazo de repetição **não consta** |
| Baixa | Instrução própria | Código **57** ("conforme seu pedido"), com `status` e `statusAnterior`; estorno possível |
| Protesto e negativação | Instruções separadas | Uma função de comando com quatro opções (protesto, sustação, negativação e exclusão da negativação), processada à noite em dia útil; aceita só **3 dias úteis** depois do vencimento |
| Webhook de baixa | Baixa efetiva e operacional; OAuth do lado do ERP | Evento `P` (pagamento); **certificado público por e-mail**; o ERP confia na cadeia do Bradesco |
| Consulta | Extrato da carteira | Lista de **liquidados** (60 dias do pagamento, dados até D-1, páginas de 50), de pendentes e de baixados |
| Pix de recebimento | API regulatória v2, webhook por chave | **A mesma API regulatória**, webhook por chave, `POST` com TLS 1.2 ou superior |

### 3.11.4 O que o Bradesco ainda não traz

- **Pagamento de boleto, de tributo, de TED e de folha** (Multipag, por API ou por CNAB 240) e o **manual CNAB** de cobrança.
- **DDA, extrato e saldo da conta** e o **Pix Automático**. **Atualização da versão 15:** os itens acima já vieram (extrato e saldo na versão 6; Multipag, PAGFOR e cobrança em CNAB na versão 11; pagamento de boleto por API na versão 12); **faltam só o DDA e o Pix Automático** (Q250-20).
- O **contrato**: a cobrança exige contrato ativo, o serviço "175 – Registro via Webservice" e o Net Empresa; o Pix exige conta de pessoa jurídica e contrato de Pix.
- **Definições:** o prazo de repetição do nosso número, os limites de requisições por segundo (o manual cita só o código 429) e o significado de alguns códigos de canal.

### 3.11.5 Avisos do portal e das APIs que mudam o plano

1. **A credencial nasce do certificado.** Se o certificado for trocado ou vencer, a credencial gerada com ele deixa de valer (erro 401 "SSL with client authentication is required" ou "client credentials were not valid"). O certificado de produção vale de 2 meses a 3 anos e leva a razão social e o CNPJ no `CN`.
2. **O token vale 1 hora.** O ERP guarda e reutiliza; pedir token a cada chamada pode bloquear a credencial.
3. **O webhook de cobrança e o de Pix pedem um certificado SSL de validação organizacional (OV) ou estendida (EV)**, com o `CN` igual à URL e validade mínima de 1 ano; certificado só de domínio (DV) é recusado. O certificado público, em arquivo compactado, vai **por e-mail** a `governancaapis@bradesco.com.br`, e o banco leva **até 5 dias úteis**. Sem isso não há aviso.
4. **A API de cobrança fica fora do ar das 00h às 03h.** Nesse intervalo o ERP não registra nem consulta; a contingência da cobrança é o Net Empresa (arquivo).
5. **Não há aviso do que não foi pago.** O webhook só diz que pagou; o vencido e o não pago vêm pela consulta de pendentes.
6. **Boleto híbrido** (com QR Code Pix): o aviso chega em até 20 minutos; o boleto convencional, em linha.
7. **Dois endereços de API:** `openapi.bradesco.com.br` (cobrança) e `qrpix.bradesco.com.br` (Pix); no sandbox, `openapisandbox.prebanco.com.br`. Por isso o canal é **por conta e produto** (seção 4.4).

## 3.12 A segunda remessa de documentação do Bradesco (versão 6)

Na versão 6 (19/11/2026) você enviou **mais oito manuais** do portal Bradesco Developers, o guia **"Primeiros passos"** e **sete arquivos compactados com certificados públicos** do banco. Com isso o Bradesco passa a ter documentação de **TED**, de **tributos e contas de consumo por código de barras**, de **saldo e extrato** e de **boleto híbrido (com QR Code Pix)**. Continuam sem documentação o **pagamento de boleto de cobrança** (o guia do portal usa esse produto como exemplo, mas o manual dele não veio), o **Multipag e o CNAB 240**, o **DDA** e o **Pix Automático**. Os oito manuais têm datas de 2026 (versões 1.0.0 a 2.2.2), as mais recentes de setembro e outubro de 2026.

### 3.12.1 Os arquivos

| Arquivo | O que é | O que traz de útil | Limite |
|---|---|---|---|
| **TED v1.0.0** | `POST /transferencia/ted/v1/efetiva` e consulta | TED entre bancos por API: remetente, favorecido, **finalidade** (tabela de códigos de 1 a 13 e mais, por tipo de transferência), tipo de documento (mesma ou diferente titularidade), valor e data; consulta pela chave única da TED; lista de **mais de 400 códigos de erro** | Sem agendamento, sem cancelamento e sem limite intradiário; só em dia útil, das 06h30 às 17h |
| **Tributos e contas de consumo v1.0.1** | `POST /pagamento/arrecadacao-via-codbarras/v1/pagamentoContaConsumo` e consulta | Guia de arrecadação e conta de concessionária **pelo código de barras de 44 posições**; duas etapas (validar e pagar); retorno com a **autenticação bancária**, o tipo de comprovante e dezenas de campos do documento pago | Não paga boleto de cobrança nem conta de instituição financeira (razão 11-02); sem estorno |
| **Saldo e extrato v2.2.2** | `GET` de saldo e `GET` de extrato | Saldo disponível, bloqueado, limite e aplicações; extrato com **D-1, D0, lançamentos futuros e histórico (D-2 em diante)**, com código do lançamento, saldo depois do lançamento e número do documento | Só conta corrente e poupança; até **5.000 transações por consulta**; histórico de até 10 anos (1 ano por vez, por desempenho) |
| **Cobrança com QR Code v1.0.6** | Boleto híbrido: registro, alteração, consulta e 2ª via, baixa, **reserva de location**, liquidados e webhook | A cobrança de boleto com Pix no mesmo documento; QR Code (EMV, `location`, `txid`) na resposta; alteração nas duas bases (cobrança e Pix); aviso de pagamento em até 20 minutos | Pede chave Pix cadastrada, contrato de cobrança, o serviço "175 – Registro via Webservice" e o Net Empresa; não registra moeda indexada; fora do ar das 00h às 03h |
| **Débito automático de arrecadação v1.0.3** | Cadastro, exclusão e alteração de adesão, bloqueio e consulta de débitos | Pensado para **órgão arrecadador e concessionária** (quem cobra, não quem paga); exige contrato de correspondente bancário eletrônico quando for parceiro | **Fora do uso provável** da Mlegate (Q250-23) |
| **Débito veicular PR v1.0.0 e MG v1.0.1** | Consulta e pagamento de IPVA (no PR, cota única, parcelas, anos anteriores, DA e TAP; em MG, IPVA e licenciamento) | Consulta por RENAVAM, depois a guia, depois a liquidação; comprovante resumido e detalhado | Só dois estados; sem multas, licenciamento no PR e taxas do Detran (Q250-23) |
| **Guia "Primeiros passos"** | Cadastro no portal, geração da credencial e **lista dos certificados do banco** com a data de vencimento de cada um | Aviso de que os certificados do banco **são renovados periodicamente** e de que o cliente deve adicionar o novo como confiável **antes** da data de troca; os certificados do portal **não servem para gerar credencial** | Texto do portal |
| **Sete certificados (zips)** | Certificados públicos do banco: Open API (homologação, sandbox e produção), APIs Pix (homologação e produção), webhook de Pix (homologação e produção) e webhook de cobrança (produção) | Servidor, autoridade intermediária e raiz de cada ambiente; nomes dos servidores e **validades** | Só certificado público (conferi: nenhum arquivo traz chave privada); falta o certificado do webhook de cobrança em homologação |

### 3.12.2 Os certificados do banco (o que li neles)

Li as datas e os nomes com o programa `openssl`; **nada foi instalado nem executado** a partir dos arquivos. São certificados **públicos**, para o cliente confiar no Bradesco. O guia do portal diz o mesmo e avisa que eles **não servem para gerar credenciais**.

| Ambiente (arquivo) | Servidor | Cadeia | Vence em |
|---|---|---|---|
| Pix, homologação | `qrpix-h.bradesco.com.br` e `apipix-h.bradesco.com.br` | GlobalSign (validação estendida, EV) | **16/01/2027** |
| Pix, produção | `qrpix.bradesco.com.br` e `apipix.bradesco.com.br` | GlobalSign (EV) | **16/01/2027** |
| Webhook de Pix, homologação | `bspi.webhook.prebanco.com.br` | GlobalSign (OV) | **16/01/2027** |
| Webhook de Pix, produção | `qrpix.webhook.bradesco.com.br` | GlobalSign (OV) | **16/01/2027** |
| Open API, homologação (`proxy.api.prebanco.com.br`) | só consta no guia, **sem arquivo** | — | 15/03/2027 (pelo guia) |
| Open API, produção | `openapi.bradesco.com.br` | GlobalSign (OV) | **04/04/2027** |
| Open API, sandbox | `openapisandbox.prebanco.com.br` | DigiCert | **29/04/2027** |
| Webhook de cobrança, produção | `boletosliquidados.bradesco.com.br` | **ICP-Brasil** (AC Soluti, validação estendida) | **07/10/2027** |

O que isso muda no desenho:

1. **Os primeiros vencimentos são em 16/01/2027**, daqui a cerca de 58 dias, e atingem os quatro endereços de Pix. O ERP ainda não está em produção, mas a cadeia precisa estar **atualizada antes da primeira chamada real**.
2. **A cadeia do webhook de cobrança é outra** (ICP-Brasil, não GlobalSign): quem monta a lista de confiança do ERP não pode copiar a do Pix.
3. **Leitura minha, a confirmar com o banco (Q250-24):** os certificados de **webhook** têm nomes de servidor do Bradesco (`boletosliquidados...`, `qrpix.webhook...`, `bspi.webhook...`) e parecem ser os que o **banco** apresenta quando chama o endereço do ERP; se for assim, o ERP deve **validar o certificado de quem chama** e não só responder. Os manuais anteriores descrevem o certificado **do ERP** enviado por e-mail (R40), não esse.
4. A renovação é periódica e **o banco só avisa pela página do portal**: por isso o ERP guarda os certificados do banco numa tabela e **avisa antes do vencimento** (seção 4.19, R51).

### 3.12.3 O que o Bradesco traz × o que o desenho tinha

| O que o Bradesco exige ou oferece | O desenho da versão 5 | Resultado |
|---|---|---|
| **TED por API**, só em dia útil das **06h30 às 17h**, sem agendar nem cancelar | Matriz com `Horario_Corte` e `Dias_Maximos_Agendamento`, mas **sem horário de abertura** | `Horario_Abertura` na matriz e a R47 |
| **Janela fora do ar** (00h às 03h na cobrança e no híbrido) | Só no texto (R38 e a observação do driver) | `Indisponivel_De` e `Indisponivel_Ate` na matriz |
| **Finalidade da TED** (código de 1 a 13 e mais, por tipo de transferência) | O item de remessa não tem finalidade | `Codigo_Finalidade_Ted` no item de remessa (leitura minha: o segmento A do CNAB 240 também tem a finalidade da TED; conferir) |
| Pagamento de tributo e de conta de consumo **só por código de barras**, em **duas etapas** (0 = validar, 1 = pagar), `idTransacao` de **até 9 posições**, sem estorno e **sem checagem de duplicidade pela API** | O item de tributo é provisório e a `Chave_Idempotencia` não tem limite de tamanho | R48; o `Tipo_Tributo` `outro_com_codigo_de_barras` já cobre; sem campo novo no item de tributo |
| O pagamento volta com a **autenticação bancária** (9 dígitos, "usada nos comprovantes") | O item de retorno não guarda | `Numero_Autenticacao_Bancaria` no item de retorno |
| **Extrato** com D-1, **D0** (dia, ainda provisório), **futuros** e histórico; `codigoLancamento` de 5 posições; saldo depois do lançamento | `Mov_Extrato_Bancario` (14 campos, origem API) sem código do banco, sem saldo e sem situação | 3 campos novos na entidade existente e a R49 |
| **Boleto híbrido**: QR Code (EMV, `location`, `txid`), **validade do Pix depois do vencimento** (`validadeAposVencimento`, 4 posições) e **reserva de location** (`idLoc`, só QR dinâmico com vencimento) | O Itaú tem boleto com Pix; o Bradesco híbrido é produto à parte | Valor `boleto_com_pix` na matriz e no canal (seções 4.3 e 4.4), `Id_Location_Pix` no item de remessa, `Dias_Validade_Pix_Apos_Vencimento` nos dados de cobrança e a R50 |
| **Certificados do banco** com vencimento e cadeia por ambiente | Só o certificado **do ERP** (`ID_Certificado`) | Entidade nova `Cad_Banco_Certificado_Confianca` (seção 4.19) e a R51 |
| **Débito automático** | Sem desenho | **Fora** (a Mlegate não cobra, D-N658) |
| **Débito veicular PR e MG** | Sem desenho | **Previsto, para pagamento** (versão 29, R138) |

### 3.12.4 O que continua faltando no Bradesco

- **Pagamento de boleto de cobrança** (o guia o cita como exemplo), **Multipag e CNAB 240**, o **manual CNAB** de cobrança, o **DDA** e o **Pix Automático** (Q250-20). **Atualização da versão 15:** já vieram (versões 11 e 12), menos o **DDA** e o **Pix Automático**, que seguem faltando.
- **Definições que os manuais novos não dão:** o limite de requisições por segundo; se o saldo e o extrato têm horário de fechamento; o significado dos **códigos de lançamento do extrato** (o manual lista a **tabela de produtos de saldo**, não a de lançamentos; só vi exemplos, como 978 gás, 982 água, 983 luz, 984 telefone e 907 tributos, que a FAQ de tributos cita); o certificado do webhook de cobrança em homologação; e como o banco avisa a troca do certificado.

### 3.12.5 O catálogo público de APIs do Bradesco (versão 15)

Você mandou a página **«Biblioteca de APIs»** do portal (`api.bradesco`), que só carrega a lista por script; li no **navegador do aplicativo**, com a sua permissão, em 23/11/2026. São **10 produtos** (um card, o de pagamento de boleto de cobrança, aparece repetido). O quadro compara cada um com o que já recebi:

| Produto do catálogo | Grupo | O que eu já tenho | No desenho? |
|---|---|---|---|
| Pix, geração de QR Code | Recebimentos | API Pix recebimento / QR Code v1.1.1 | Sim (seção 3.11) |
| Cobrança com QR Code Pix (vencimento, juros e multa) | Recebimentos | Cobrança com QR Code v1.0.6 (versão 6) | Sim (boleto híbrido) |
| Cobrança (boletos) | Recebimentos | API de cobrança v1.6.4 | Sim |
| Pagamento de contas de consumo e tributos municipais | Pagamentos | Tributos e contas de consumo por código de barras v1.0.1 | Sim (item de tributo, provisório) |
| Pagamento de boletos de cobrança | Pagamentos | API 1.0.0 (versão 12) | Sim |
| Débito de veículos (IPVA, multas e taxas) | Pagamentos | Débito veicular PR e MG (versão 6) | Fora, até a Q250-23 |
| TED | Pagamentos | TED v1.0.0 | Sim |
| Pix: transferência | Pagamentos | Pix transferências v1.0.3 | Sim (pagamento de Pix) |
| Débito automático | Recorrência | Débito automático de arrecadação v1.0.3 | Fora, até a Q250-23 |
| Saldo e extrato | Conciliação | Saldo e extrato v2.2.2 | Sim |

**Conclusão:** de tudo o que o catálogo lista, **eu já tenho o manual**. **Não estão no catálogo:** o **DDA**, o **Pix Automático**, o **Multipag** e o **PAGFOR** (que vêm por arquivo, versão 11). Leitura minha: DDA e Pix Automático **não são API aberta** do portal; se o Bradesco os oferece à Mlegate, é sob contrato e se confirma com o **gerente de cash management** (Q250-20). A página mostra só o que o portal expõe a qualquer visitante; não li as páginas de cada produto.

### 3.12.6 Os três PDFs do portal do Bradesco (versão 28)

Você mandou, em 24/11/2026, o **Manual API de TED 1.0.0** (37 páginas, 03/07/2026), o **Manual do Desenvolvedor mTLS 1.0.0** (9 páginas, 06/07/2026) e o guia **«Como gerar sua credencial»** (29 páginas, em imagens). O portal mostra o **TED 1.1.6** (27/08/2026), mas os dois manuais dizem **1.0.0**: leio a 1.1.6 como versão do **produto**, e o manual como o mais atual do portal (a confirmar com o Bradesco se a 1.1.6 mudou algo).

| Assunto | O que os PDFs dizem | Efeito no desenho |
|---|---|---|
| **TED, regras** | Só em dia útil, das 06h30 às 17h; saldo disponível; sem agendamento, cancelamento nem limite intradiário; cliente pessoa jurídica | Confere com a R47 |
| **TED, endereços** | `POST /transferencia/ted/v1/efetiva` e `/consulta`, em `openapi.bradesco.com.br` (produção) e `openapisandbox.prebanco.com.br` (sandbox) | `Url_Base_Api` do canal |
| **TED, consulta** | Por `numeroDocumento` (os **7 primeiros caracteres** da `chaveUnicaTed`) e `dataOperacao` (DD.MM.AAAA); a devolução pode levar **até 60 minutos** para aparecer, ou o dia útil seguinte se a TED saiu perto das 17h; sem registro, o código de erro da consulta é **004** | R47 |
| **TED, finalidades** | A tabela completa vai do **1** (tributos) ao **520** (portabilidade previdenciária), com **duas tabelas** (tipo 1, «mesmo ou diferente titularidade», e tipo 4, «cliente para instituição financeira») | `Codigo_Finalidade_Ted` (até 5 posições) guarda o código; a descrição é do banco |
| **TED, códigos de retorno** | **Mais de 300 códigos** da efetivação (23 = sucesso; 29 e 459 = grade indisponível ou não aberta; 82 = saldo insuficiente; 445 = transferência duplicada; 54, 88 e 492 = **pendente de autorização**; 115 e 316 = valor acima do limite) | Entram no mapa de ocorrências do driver (`Cad_Banco_Ocorrencia_Mapa`), por cadastro, sem mudar o dicionário |
| **Mismatch do manual** | O campo `identificadorDoTipoDeTransferencia` aceita **1** (mesmo ou diferente titularidade) e **3** («IF para cliente»), mas a tabela de finalidades fala do tipo **4**; a consulta é listada como `POST` e exemplificada como `GET` | **Risco:** o driver só usa o tipo 1, e a consulta se confirma no sandbox |
| **mTLS** | Certificado **A1** de autoridade certificadora (produção) ou **autoassinado** (homologação), de **2 meses a 3 anos**, com razão social e CNPJ no `CN`; token de **1 hora**; erros 401 «SSL with client authentication is required» e «The given client credentials were not valid» | Já na R39 e na seção 3.12 |
| **Credencial (guia)** | Cadastro no portal (usuário, organização, CNPJ, telefone), **uma assinatura por API** (sandbox na hora, produção em até **48 horas**), aplicação, credencial **mTLS** com CNPJ, razão social e certificado público (só o corpo, sem cabeçalho); credencial pronta em **até 10 minutos**; o **segredo aparece só por 3 dias**; existe a operação **«Renovação»** do certificado | **R137** |

## 3.13 A documentação oficial do Banco do Brasil (versão 7)

Na versão 7 (19/11/2026) você enviou **17 arquivos do portal Developers do Banco do Brasil**, no formato OpenAPI (JSON), e, enquanto eu trabalhava, **16 arquivos compactados com certificados públicos** do banco. É a **terceira documentação oficial** do levantamento (depois do Itaú e do Bradesco). Com ela o BB passa a ter documentação de **cobrança (boleto com ou sem Pix, com webhook de baixa)**, de **Pix e Pix Automático**, de **extrato** e de **pagamento de Pix em lote, com liberação**. Continuam sem documentação o **pagamento de boleto, de tributo, de TED e de folha**, o **DDA** e o **CNAB** de cobrança e de pagamento (Q250-27). Os arquivos de cobrança, Pix, extrato e PagBB têm versões de 2024 a 2026; li esses quatro por programa, campo a campo, e os demais pelo que as descrições dizem.

### 3.13.1 Os arquivos

| Arquivo | O que é | O que traz de útil | Limite |
|---|---|---|---|
| **Cobranças v2** (API 3.2.2) | Registro, detalhe, listagem, **alteração**, baixa, Pix do boleto (gerar, cancelar, consultar), **retorno do convênio**, **baixa operacional** e o **webhook** de baixa | Boleto com `indicadorPix` (S, N, A, B, C), três descontos, juros, multa, protesto e negativação (Serasa), nosso número de 20 posições, alteração por indicadores S/N, retorno em estilo CNAB por API (até 10.000 boletos por chamada), consulta de baixa operacional e webhook com mTLS | O retorno por API só por contrato (gerente de Cash); a consulta de baixa operacional só até **5 dias** depois do pagamento e só com o convênio habilitado; a listagem pagina de 300 em 300; o guia do webhook está **fora** dos arquivos |
| **Pix v2** (API 2.10.7) | API Pix do Banco Central, **Pix Automático completo** e consultas `pix-bb` | Cobrança imediata e com vencimento, lote de cobranças, locations, Pix recebidos, devolução, webhook **por chave**; recorrência, solicitação de confirmação, cobrança recorrente, nova tentativa e **três webhooks**; consulta de Pix recebidos com **devolução** e com **contestação** | 27 escopos; não li campo a campo as cobranças imediata e com vencimento (são o padrão do BCB) |
| **Extratos v2** (API 2.0.1) | Um só `GET` de extrato da conta corrente | Lançamentos **contabilizados, futuros e em processamento**, com contrapartida, histórico, subhistórico e identificador único da transação | Janela de **31 dias**, até **5 anos** para trás, páginas de 30 a 120; as linhas de saldo e de limite vêm **misturadas** aos lançamentos |
| **PagBB v1** (API 1.2.1) | Pagamento de **Pix em lote** | Inclusão do lote (até **500** lançamentos), consulta do lote e de cada lançamento, **liberação**, cancelamento do lote ou de um lançamento, devoluções | Só Pix (não paga boleto, tributo nem TED); pede contrato PagBB; o débito é **do lote inteiro** |
| **BB Pay v2** (API 2.2.8) | Solução de recebimento com **split**, pagamento por Open Finance e repasses | Solicitação de pagamento, participantes, repasses, devoluções e autorização por Open Finance (o "Pay by Bank") | Lado de **quem recebe do cliente final**; fora do núcleo (Q250-28) |
| **Validação de Contas v1** (API 1.0.4) | Um `GET` de situação da conta | Dois indicadores, S ou N: **conta ativa** e **CPF/CNPJ é o titular** | O arquivo não diz se vale para conta de outro banco |
| **Fundos de Investimento v1** (API 1.0.4) | Saldo, aplicação, resgate e resgate total em fundo exclusivo | Valor bruto e líquido para resgate por fundo; solicitação de aplicação e de resgate com identificador de solicitação | A Tesouraria só **sugere** aplicação (documento 09, seção 7); fora do desenho (Q250-28) |
| **Serviços de Arrecadação v2**, **BB Pay Arrecadação v1**, **Arrecadação Integrada ao Pix v1**, **Autorização de Débito Automático v3** e **Débitos Veiculares v1** | APIs para **parceiros arrecadadores**: quem recebe guias, taxas e débitos de terceiros | Validar e liquidar guia, QR Code de guia, autorizar débito, consultar e pagar débito veicular | Lado de **quem arrecada**, não de quem paga; fora do desenho (R60) |
| **Cinco seguros** (residencial, empresarial, itens pessoais, crédito protegido e proteção pessoal) | Contratação de seguros do BB | — | Só registrei; fora do escopo do ERP |
| **16 compactados de certificados** | Certificados públicos do banco (seção 3.13.2) | Servidor, intermediária e raiz de cada ambiente, nas datas de troca | Só certificado público (conferi: nenhum arquivo traz chave privada) |

### 3.13.2 Os certificados do banco (o que li neles)

Li nomes, emissores e datas com o programa `openssl`; **nada foi instalado nem executado** a partir dos arquivos. O banco os entrega em pastas de **"válido até"** e **"a partir de"** uma data de troca.

| Servidor | Para quê (leitura minha) | Cadeia | Vence em | Troca |
|---|---|---|---|---|
| `oauth.bb.com.br` e `oauth.hm.bb.com.br` | Emissão do token (produção e homologação) | GeoTrust EV (DigiCert) | **22/01/2027** | o de 2026 já venceu (25/02/2026) |
| `api.bb.com.br` | Cobranças e demais APIs de produção | GeoTrust EV | **03/04/2027** | novo a partir de **26/10/2026**; o anterior venceu em 30/10/2026 |
| `api.hm.bb.com.br` | Homologação | GeoTrust EV | **27/12/2026** | sem substituto nos arquivos |
| `api-pix.bb.com.br` | Pix, produção | GeoTrust EV | **02/01/2027** | sem substituto |
| `api-pix.hm.bb.com.br` | Pix, homologação | GeoTrust EV | **01/01/2027** | sem substituto |
| `api-extratos.bb.com.br` | Extratos, produção | GeoTrust EV | **03/04/2027** | novo a partir de **27/10/2026**; o anterior venceu em 01/11/2026 |
| `api-extratos.hm.bb.com.br` | Extratos, homologação | **PKI do próprio BB** (homologação) | **29/01/2027** | o de 2026 venceu em 16/04/2026 |
| `*.mtls.api.bb.com.br` | Endereços `mtls` (extrato, PagBB, BB Pay, Fundos, Pix) | GeoTrust TLS (validação de domínio) | **14/04/2027** | novo a partir de **21/10/2026**; o anterior venceu em 29/10/2026 |
| `*.mtls.api.hm.bb.com.br` | Idem, homologação | GeoTrust TLS | **10/04/2027** | novo a partir de **07/10/2026** |
| `api-bbpay.bb.com.br` e `api-bbpay.hm.bb.com.br` | BB Pay | GeoTrust EV (produção) e PKI do BB (homologação) | **02/01/2027** e **15/06/2027** | sem substituto |
| `api-ip.bb.com.br` e `homologa-api-ip.bb.com.br` | Não consta nas especificações (Q250-29) | GeoTrust EV e PKI do BB | **03/04/2027** e **03/09/2027** | novos a partir de **26/10/2026** e **06/10/2026** |
| `api.webhook.bb.com.br` | **Webhook: o servidor do banco que chama o ERP** | **PKI do próprio BB (AC Banco do Brasil v3)**, a partir de 04/11/2026 | **19/10/2027** | antes, GeoTrust (vencia em **15/12/2026**); troca em **04/11/2026** |
| `api.webhook.hm.bb.com.br` | Webhook, homologação | **PKI do BB (homologação)**, a partir de 15/08/2026 | **07/07/2027** | antes, GeoTrust (vencia em 16/12/2026); troca em **15/08/2026** |

O que isso muda no desenho:

1. **A data de troca é do banco, não do certificado.** O certificado novo de produção de `api.bb.com.br` foi emitido em 17/09/2026, mas o BB só o passou a usar em 26/10/2026. Por isso a tabela dos certificados ganha um campo com a **data de início de uso pelo banco** (seção 4.19).
2. **Os anteriores já venceram.** Em 19/11/2026, os certificados de `api.bb.com.br`, `api-ip`, `api-extratos` e `*.mtls` das pastas "até" já passaram da validade (29/10 a 01/11/2026). O ERP novo deve nascer só com os certificados "a partir de".
3. **Os próximos vencimentos são curtos:** `api.hm` em **27/12/2026** (daqui a 38 dias), os dois de Pix e o BB Pay em **01 e 02/01/2027**, o token em **22/01/2027** e o extrato de homologação em **29/01/2027**.
4. **O webhook do BB passou para a autoridade do próprio banco** (AC Banco do Brasil v3, que não consta das listas de confiança dos sistemas). Quem monta a lista de confiança do ERP precisa **importar essa cadeia só para validar quem chama o webhook**, e não para as demais conexões (R61). O Bradesco tinha trocado o webhook de cobrança para ICP-Brasil (versão 6); o BB faz algo parecido com a PKI privada.
5. **Leitura minha, a confirmar (Q250-29):** como no Bradesco, o webhook de cobrança do BB declara autenticação **mTLS**, e o `401` da especificação ("o certificado de mTLS não foi reconhecido pelo BB") parece ser a resposta do **ERP** que **não** reconhece o certificado do banco; se for assim, o ERP deve validar quem chama.

### 3.13.3 O que o BB traz × o que o desenho tinha

| O que o BB traz | O desenho tinha | Efeito |
|---|---|---|
| Nosso número de **20 posições**, numerado pela empresa (`000` + convênio de 7 + sequência de 10) | R25 (sequência por conta e carteira) | R54: a sequência passa a ser **por convênio** |
| **Convênio, carteira, variação e modalidade** em toda chamada | `Convenio_Cobranca` e `Carteira_Cobranca` na conta | 2 campos novos no canal (variação e modalidade) e a R54 |
| **Alteração por `PATCH` com indicadores S/N**, vários pedidos de uma vez, resposta só de confirmação | R33 (Itaú, um campo por chamada) e R41 (Bradesco, uma chamada com todos os dados) | **Terceiro modelo**; R55 |
| **Pix no boleto** por `indicadorPix` (S, N, A, B, C), gerado ou cancelado **depois** do registro | R32 (Itaú) e R50 (Bradesco): Pix como **produto à parte** | `Tipo_Pix_Boleto` e `Id_Location_Recorrencia_Pix` (4.17); R54 |
| **Webhook de baixa operacional** (códigos 1, 2 e **10 = cancelamento**) com canal, forma, portador e data de crédito | Webhook do canal e retorno com 5 campos de pagamento | `Codigo_Forma_Pagamento`, `Data_Credito`, `Documento_Portador` e `Nome_Portador`; ação `estornar_baixa`; R56 |
| **Consulta de baixa operacional** (5 dias, convênio habilitado) e **retorno do convênio por API** | R24 (consulta como rede de segurança) | Janela de 5 dias na matriz; R56 |
| **Extrato** com lançamento contabilizado, futuro e em processamento, contrapartida e linhas de saldo misturadas | R49 (Bradesco: D-1, D0 e futuros) | Valor `em_processamento` e 5 campos no extrato; `Janela_Maxima_Consulta_Dias`; R57 |
| **PagBB**: lote Pix que só é pago depois da **liberação** feita pelo próprio cliente, por API | Estado `aguardando_aprovacao_no_banco` (aprovação no portal do banco) | `aguardando_liberacao`, `Liberacao_Do_Lote` e `Id_Lote_Banco`; R58 |
| **Pix v2** do BB, com Pix Automático, três webhooks e consultas de devolução e de **contestação** | Entidades do Pix Automático da versão 4 | Nenhuma entidade nova; R59 |
| **Token, chave da aplicação na URL e mTLS** | R38 (Bradesco: mTLS) | `Referencia_Cofre_Chave_Aplicacao` no canal; R53 |
| **Certificados** com data de troca e PKI própria | Entidade de certificados da versão 6 | 2 campos novos; R61 |

### 3.13.4 Comparação dos três bancos (mesma tarefa, três jeitos)

| Ponto | Itaú | Bradesco | Banco do Brasil |
|---|---|---|---|
| Autenticação | Certificado dinâmico e OAuth; um endereço de token por produto | mTLS com certificado A1 e dois endereços de token | **Token OAuth + chave da aplicação na URL**; mTLS nos endereços `mtls` (leitura minha) |
| Nosso número | 8 posições, 45 dias sem repetir | `nuTitulo` de até 11 posições, sem dígito | **20 posições**, numerado pela empresa, por convênio |
| Alteração | Uma chamada por campo | Uma chamada com todos os dados | **Uma chamada com indicadores S/N**, sem resultado por pedido |
| Alterar o valor do título | Cancelar e emitir de novo | Não muda o valor | **A API oficial altera o valor** (limites não constam) |
| Pix no boleto | Produto à parte (boleto com Pix) | Produto à parte (boleto híbrido) | **Campo do registro**, e também gerado ou cancelado depois |
| Baixa | Instrução própria | Código 57 | `POST /boletos/{id}/baixar` |
| Webhook de baixa | OAuth do lado do ERP | mTLS, certificado do ERP por e-mail | **mTLS**; o servidor do BB usa a PKI do banco (desde 04/11/2026) |
| Retorno por arquivo ou consulta | Extrato da carteira | Lista de liquidados (60 dias) | **Retorno por API** (por contrato) e **baixa operacional** (5 dias) |
| Extrato da conta | Não veio | D-1, D0, futuros; até 5.000 por consulta | 31 dias por consulta, 5 anos, **linhas de saldo misturadas** |
| Pagamento de Pix | SISPAG | Uma transferência por chamada | **Lote com liberação** (até 500) |

### 3.13.5 O que o BB ainda não traz

- **Pagamento de boleto, de tributo, de TED e de folha** (o PagBB só tem Pix) e o **DDA**.
- O **CNAB** de cobrança e de pagamento do BB, e o guia do **webhook** (a central de apoio citada nos arquivos).
- **Saldo da conta** como consulta própria (o extrato traz as linhas de saldo e de limite misturadas aos lançamentos) e a lista de **códigos de erro** de cada API.
- O **contrato**: o PagBB pede contrato PagBB; o retorno por API, contato com o gerente de Cash; a cobrança, convênio ativo; o Pix, chave cadastrada.
- **Definições:** o que significam as baixas operacionais 1 e 2 (o dinheiro já está na conta?), o limite de requisições por segundo, a validade do token e o que o banco responde a um nosso número repetido (Q250-27).

### 3.13.6 Avisos dos arquivos que mudam o plano

1. **A fonte secundária estava errada em três pontos** (seção 3.5, corrigida): o BB tem **Pix isolado** (API Pix v2), tem **homologação e sandbox** (e não só produção) e a API oficial **altera o valor** do boleto.
2. **Cada produto usa um formato de data:** `dd.mm.aaaa` na cobrança, `DDMMAAAA` inteiro no extrato, `dd-mm-aaaa` no PagBB e ISO nos Pix. Valores com ponto decimal e sem separador de milhar. O driver converte, o ERP não.
3. **A chave da aplicação vai na URL** (`gw-dev-app-key`): o ERP não pode guardar a URL completa em log nem na trilha de mensagens (R53).
4. **O extrato de 31 dias** obriga a dividir períodos longos, e o tamanho de página deve ser o **mesmo** em todas as páginas da mesma consulta (R57).
5. **O PagBB debita o lote inteiro de uma vez:** a linha do extrato é **uma por lote**, não uma por pagamento (R58).



## 3.14 A documentação oficial da Caixa (versão 8)

Na versão 8 (19/11/2026) você enviou **quatro PDFs da Caixa**, que chegaram **sem texto** (li o conteúdo dos próprios arquivos). Dois são idênticos (o manual do Pix Automático veio duas vezes, com a mesma soma de verificação), então são **três documentos**. É a **quarta documentação oficial** do levantamento (depois do Itaú, do Bradesco e do Banco do Brasil). Dois são o que o levantamento procurava (cobrança e Pix Automático) e **um não é de banco de cobrança nem de pagamento**: o manual do FGTS/eSocial de 2018 (seção 3.14.6).

### 3.14.1 Os arquivos

| Arquivo | O que é | O que traz de útil | Limite |
|---|---|---|---|
| **WEBSERVICE-XML-COBRANCA-BANCARIA** | Manual de cobrança bancária e cobrança híbrida (Pix) por **webservice SOAP/XML**, código MO 38.239, versão 010, janeiro de 2023 | Registro, alteração, baixa e consulta do título, boleto simples e híbrido, autenticação, horários, tabela de erros e as regras de cada campo | **Uso restrito a beneficiários com contrato**; **sem webhook** e sem liquidação; o XSD e o WSDL vêm do banco, não do manual |
| **api-pix-automatico-manual-tecnico** (e a cópia `_1`) | Manual técnico v3.0 (documento 38503, versão 002) | API REST do Pix Automático: autenticação, as **quatro jornadas** de autorização, recorrência, solicitação, cobrança recorrente e nova tentativa | Não traz o **cadastro do webhook** (que a produção exige), o CNAB 750 nem a API Pix comum |
| **manual_do_desenvolvedor_caixa_v4_0** | Manual do Módulo Desenvolvedor v4.0, outubro de 2018, 140 páginas | Web services da **guia do FGTS** (GRFGTS): solicitar, emitir, consultar protocolo, remunerações, saldo e guia rescisória | **Não é cobrança nem pagamento bancário**; é legado (seção 3.14.6) |

### 3.14.2 A cobrança por webservice (o que li)

| Ponto | O que o manual diz | Efeito no desenho |
|---|---|---|
| **Transporte** | SOAP/XML por HTTPS (POST) em **dois endereços** do barramento da Caixa: um para registro, alteração e baixa e outro para consulta. O XSD e o WSDL são fornecidos pelo banco | Novo valor `api_soap` em `Tipo_Canal`; o envelope é do driver (R62) |
| **Cabeçalho** | Usuário de serviço e sistema de origem com valores fixos; unidade = agência de relacionamento com 4 posições e sem dígito; IP do pagador (desejável); versão do serviço (3.0 convencional, 3.2 híbrido, 5.2 consulta; o manual cita uma 4.0 "para uso de token" que não descreve) | Versão em `Versao_Layout`; a agência vem da conta (leitura minha); R62 |
| **Autenticação** | **Não é OAuth e não usa segredo.** O ERP calcula um hash SHA-256, em Base64, sobre o código do beneficiário, o nosso número, o vencimento, o valor e o CPF ou CNPJ, e o coloca na mensagem. Na consulta e na baixa, vencimento e valor entram zerados | Novo valor `hash_na_mensagem` em `Tipo_Autenticacao`; nada vai ao cofre (R63) |
| **Operações e horários** | Registro **24 horas**; alteração, baixa e consulta, das **8h às 22h** em dia útil e das **8h às 20h** aos sábados, domingos e feriados (a tabela saiu embaralhada na extração e eu a conferi na imagem da página). Baixa só de título EM ABERTO; consulta de **um título por chamada**, pelo nosso número | Duas linhas da matriz por produto, com 3 campos novos (R64) |
| **Nosso número** | 17 posições. Quando a empresa numera, começa com **14**; zero pede que o banco gere e devolva; se a empresa informa, a resposta devolve zero. Convênio de 7 dígitos | R65; segue a R25 e a R54 (sequência por convênio) |
| **Retorno do webservice** | Código 000 (sucesso), 001 (erro de negócio, com código de 4 dígitos) e **002 (sistema indisponível, códigos 99xx)**. O erro 0038 diz que o nosso número **já está cadastrado** | 002 é **resultado incerto**: consulta antes de reenviar (R28); 0038 mostra que o duplicado é recusado (R65) |
| **Alteração** | Uma chamada com **só os campos que mudam**; para tirar uma instrução, envia-se o valor neutro (isento e zero). Valor e vencimento podem mudar | **Quarto modelo** de alteração (R66) |
| **Consulta** | A situação do título: EM ABERTO, LIQUIDADO, BAIXA POR DEVOLUÇÃO, BAIXA POR ESTORNO, BAIXA POR PROTESTO, ENVIADO AO CARTÓRIO, LIQUIDADO NO CARTÓRIO, SOMENTE PARA PROTESTO, SUSTADO CARTÓRIO e TÍTULO JÁ PAGO NO DIA. Linha digitável, código de barras e endereço só vêm se EM ABERTO | Mapa de ocorrências (R10); `Retorno_Por` = consulta |
| **Liquidação** | **O webservice não tem webhook nem retorno de liquidação.** O manual manda implementar **também o CNAB 240 ou 400**: retorno consolidado do dia e retorno "online" a cada 15 minutos | Dois canais de cobrança na mesma conta (R67); `Periodicidade_Retorno_Minutos` |
| **Boleto híbrido** | `TIPO` = híbrido, **sem** o grupo de pagamento (sempre sem valor divergente, quantidade 1) e com **um** desconto. A resposta traz endereço, QR Code (copia e cola), endereço do QR, código de barras, linha digitável e nosso número. O Pix é uma **cobrança com vencimento** criada pela Caixa | R68; 2 dos 5 campos dos dados devolvidos |
| **Dados do título** | Juros por valor ao dia, taxa mensal ou isento; multa com data; até **3 descontos** de data fixa ou **um** por dia de antecipação (corridos ou úteis); protesto de 2 a 90 dias (exige o endereço do pagador) ou devolução de 0 a 999; quatro tipos de aceitação de valor; espécies 01 a 25, 31, 32, 33 e 99 (31, 32 e 33 só com parametrização da Caixa); carteira simples, caucionada, cessão ou descontada; sacador avalista | 3 campos novos nos dados de cobrança; R69 |
| **Texto** | Nomes e logradouro 40 posições, bairro e cidade 15, mensagens 40 (a ficha leva 2 e o recibo 4), identificação da empresa 25, número do documento 11. O banco normaliza caixa e acentos e troca caractere inválido por espaço; em alguns campos recusa (erros 0061 a 0067) | O driver corta e valida **antes** de enviar (R69) |
| **O que o banco devolve** | Linha digitável, código de barras, endereço do boleto e, no híbrido, o QR Code | **Lacuna do desenho** das versões 3 a 7: 5 campos novos nos dados de cobrança |
| **Boleto impresso pelo ERP** | Quem imprime o próprio boleto deve **enviar amostras à Caixa para validação antes de emitir** | Condição de implantação (R70) |

### 3.14.3 O Pix Automático da Caixa (o que li)

| Ponto | O que o manual diz | Efeito no desenho |
|---|---|---|
| **Base** | A API do Banco Central (recorrência, solicitação, cobrança recorrente, cobrança imediata e com vencimento, location), em dois ambientes de endereço próprio | Os mesmos objetos do Itaú; **nenhuma entidade nova** (R71) |
| **Autenticação** | OAuth com credenciais do cliente (um endereço de token por ambiente; **o token de um ambiente não vale no outro**) **e** o cabeçalho `apikey` em toda chamada | `Referencia_Cofre_Chave_Aplicacao`, que já existe (versão 7) |
| **Validade** | O token de acesso vale **15 minutos**, o de renovação 30 e a sessão no máximo 24 horas; outro trecho diz "geralmente 1 hora" | O ERP usa a validade que o banco **devolve** (`Validade_Token_Minutos`, versão 5), não a do manual (Q250-33) |
| **Credenciais** | Pelo gerente: a agência pede o identificador do cliente à GESAT com o CNPJ e o número do convênio; a lista vai **toda semana** à TI e o identificador chega por e-mail ao contratante | Prazo de implantação, não campo (R72) |
| **Proibido** | **Rajada** de chamadas e listagem da base sem o consentimento do usuário final; um `User-Agent` genérico pode acionar o bloqueio contra robô | `Intervalo_Minimo_Entre_Chamadas_Segundos` e `Identificacao_Cliente_Http` (R72) |
| **Testes** | Obrigatórios antes da produção (credenciais de sandbox, testes funcionais e de segurança). A produção exige **webhook**, mas o manual **não traz como cadastrá-lo** | Q250-33 |
| **Jornadas** | 1) pedido ao app do cliente por agência, conta e CPF ou CNPJ; 2) QR Code de autorização; 3) pagamento imediato junto com a autorização; 4) cobrança com vencimento mais oferta | As quatro já cabem em `Mov_Pix_Recorrencia` (versão 4) |
| **Cobrança recorrente** | Criada por `POST` (identificador do banco) ou por `PUT` com identificador do cliente, que é **idempotente**; nova tentativa com política que não permite ou que permite 3 tentativas em 7 dias; **não se cancela** a partir da data da primeira tentativa | O ERP usa o `PUT` (R28 e R71) |
| **Outros modos** | CNAB 750 por VAN e o Gerenciador Caixa; o retorno chega "por webhook ou por arquivo" | O manual do CNAB 750 **não veio** (Q250-32) |

### 3.14.4 Comparação dos quatro bancos (mesma tarefa, quatro jeitos)

| Ponto | Itaú | Bradesco | Banco do Brasil | Caixa |
|---|---|---|---|---|
| Formato | JSON (REST) | JSON (REST) | JSON (REST) | **XML (SOAP)** |
| Autenticação | Certificado dinâmico e OAuth | mTLS | Token OAuth e chave da aplicação na URL | **Hash dentro da mensagem, sem segredo** |
| Nosso número | 8 posições | Até 11 posições | 20 posições, da empresa | **17 posições**, começa com 14 quando é da empresa |
| Alteração | Um campo por chamada | Todos os dados numa chamada | Indicadores S ou N | **Só os campos que mudam** |
| Baixa | Instrução própria | Código 57 | `POST` de baixar | Operação `BAIXA_BOLETO` (só EM ABERTO) |
| Como volta a liquidação | Webhook e extrato da carteira | Webhook e lista de liquidados | Webhook e retorno por API | **Só CNAB** (consolidado e a cada 15 minutos) |
| Pix no boleto | Produto à parte | Produto à parte (híbrido) | Campo do registro | **Tipo híbrido no registro** |
| Janela | Não consta | Fora do ar das 00h às 03h | Não consta | **Registro 24 h; o resto 8h–22h (8h–20h fora de dia útil)** |

### 3.14.5 O que a Caixa ainda não traz

- O **CNAB 240 e 400 de cobrança e de retorno** (os manuais são citados pelas notas C047-A e C047-C para o 240 e NE032, NE033 e NE035 para o 400) e o **CNAB 750** do Pix Automático.
- **Pagamento** (boleto, tributo, TED e folha) em versão atual (só há o manual de 2018), **extrato**, **DDA** e a **API Pix comum** (cobrança imediata, webhook e devolução fora do Pix Automático).
- O **cadastro do webhook** do Pix Automático, o **limite de chamadas** e o que é a versão 4.0 do serviço "para uso de token".
- O **contrato**: a cobrança por webservice exige convênio e habilitação (sem ela o banco responde com o erro 0089) e o Pix Automático exige o identificador do cliente.

### 3.14.6 Avisos

1. **O manual do FGTS/eSocial (v4.0, 2018) é legado.** Trata dos web services da guia do FGTS (certificado ICP-Brasil e procuração no Conectividade Social; ambientes de teste e de produção da Caixa), baseados no eSocial 2.4.02. Os documentos 10 e 11 já adotam o **FGTS Digital**, que substituiu essa guia; **nada muda no desenho**. Registrei como histórico e pergunto se foi anexado por engano (Q250-35).
2. **O manual da cobrança é de uso restrito.** A capa o destina a beneficiários sob contrato e proíbe a reprodução a terceiros. Este documento guarda **só o nível de desenho**: não copia o XSD, a lista de campos do XML nem a tabela de erros (Q250-34).
3. **O manual se contradiz em dois pontos:** a validade do token (15 minutos e "geralmente 1 hora") e o endereço de sandbox do Pix Automático (dois endereços diferentes no texto). O endereço é dado do canal (`Url_Base_Api`), não do código.
4. **Sem a liquidação pelo CNAB, a Caixa não baixa sozinha.** A consulta mostra a situação de **um título por vez**, em horário comercial; é rede de segurança (R24), não substituto do retorno (R67).
5. **A tabela de horários do PDF saiu embaralhada** na extração de texto; os horários acima foram conferidos na imagem da página.


## 3.15 A Caixa, segunda rodada: o boleto impresso e o convênio do Pix Automático (versão 9)

Na versão 9 (19/11/2026) você enviou **mais dois PDFs da Caixa**, também **sem texto** (li o conteúdo dos arquivos). Os dois são complementares aos da versão 8.

### 3.15.1 Os arquivos

| Arquivo | O que é | O que traz de útil | Limite |
|---|---|---|---|
| **ESP_COD_BARRAS_SIGCB_COBRANCA_CAIXA** | Especificações técnicas para emissão de boletos, **MO 67.119, versão 014, outubro de 2022**, 43 páginas, gestor GESAT | Os dois formatos do boleto (ficha de compensação e recibo do pagador), o boleto híbrido com QR Code, o nosso número, o código de barras, a linha digitável, o fator de vencimento e a **validação das amostras** | O PDF é **destinado a quem tem o contrato** (a capa proíbe a reprodução a terceiros). Cada página traz o cabeçalho "Leiaute de arquivo eletrônico padrão CNAB 240", mas o conteúdo é de **impressão**, não do CNAB (é resto do modelo de página; **não há leiaute de CNAB aqui**) |
| **DOCUMENTO_TECNICO_CONVENIO_PIX_AUTOMATICO** | Documento técnico do **Convênio Pix Automático**, **MO 38503, versão 002, vigência de 04/07/2025**, 49 páginas | Papéis, contratação, as quatro jornadas, agendamento e ciclo, janelas de liquidação, retentativa, prazos de cancelamento, estados, **meios de transmissão**, endereços de sandbox e de produção | Os dois PDFs de Pix Automático levam "38503 v002" no rodapé; o da versão 8 é a **API** (autenticação, endpoints e erros) e este é o **convênio** (regras). O leiaute do **CNAB 750** é remetido ao Banco Central e **não vem** |

### 3.15.2 O boleto impresso (o que li)

| Ponto | O que o manual diz | Efeito no desenho |
|---|---|---|
| **Validação das amostras** | Quem emite o próprio boleto (aplicativo próprio ou gráfica) entrega de **10 a 20 amostras** na agência centralizadora, que as leva à unidade de convênios; elas têm de cobrir **todos os valores do dígito verificador geral (1 a 9)** e **todos os do dígito do campo livre (0 a 9)**. Sem isso o beneficiário **assume toda a responsabilidade** | Trava por convênio: `Data_Validacao_Boleto_Impresso` (R74) |
| **Aplicativo da Caixa** | Quem usa o "Cobrança CAIXA" confere antes, com a agência, o campo "Agência/Código do Beneficiário" (4 posições da agência centralizadora, barra, 7 do beneficiário e um dígito que **não** se verifica) | Conferência de cadastro, sem campo novo |
| **Tipos de boleto** | **Cobrança**; **proposta** (exige consentimento prévio do pagador, o texto "BOLETO DE PROPOSTA" e **não tem juros nem multa**); **híbrido** (código de barras e QR Code do Pix); **depósito e aporte** (espécie 33, com os dados do beneficiário final iguais aos do pagador); **terceiro habilitado** (os do beneficiário final diferem dos do pagador) | R77; o ERP hoje emite **cobrança** e, conforme a decisão, o híbrido (Q250-37) |
| **Duas partes** | Ficha de compensação e **recibo do pagador**, em A4 ou carta. O recibo traz beneficiário (nome, endereço e CNPJ, pela Lei 12.039), agência e código, **valor até R$ 9.999.999,99**, vencimento, nosso número, seu número, o pagador com **CPF ou CNPJ obrigatório** na cobrança registrada e, se houver logotipo da Caixa, os textos de SAC e Ouvidoria. **O endereço do pagador deixou de ser obrigatório** nesta versão | R77 |
| **O QR Code do híbrido** | Gerado pela Caixa; vai **só no recibo do pagador**, **nunca na ficha de compensação**, com pelo menos 1 por 1 cm; o "copia e cola" é opcional. O Pix liquida **no mesmo dia** e o boleto em dias (a "flutuação" é diferente) | R77; conciliação de dois meios (versão 4 e R68) |
| **Instruções impressas** | Multa, juros, desconto e abatimento impressos têm de ser **iguais aos registrados**; **na liquidação vale o registro**. O local de pagamento tem texto fixo | O PDF sai **do que foi registrado**, nunca de um recálculo (R77) |
| **Nosso número (SIGCB)** | 17 posições: **carteira** (1 = registrada), **emissão** (4 = pelo beneficiário) e **15 livres**, mais um dígito módulo 11 que **aceita 0**. É por isso que a numeração da empresa começa com **14** | Refina a R65 (R78) |
| **Código de barras** | 44 posições: banco 104, moeda 9, **dígito geral na posição 5** (módulo 11, pesos 2 a 9, **nunca 0**), fator de vencimento (4), valor (10) e o **campo livre de 25 posições** com o código do beneficiário, o nosso número em três partes e um dígito próprio (módulo 11, aceita 0) | Função pura do núcleo, com o campo livre do driver (R75) |
| **Código do beneficiário** | Até **999.999**: 6 posições e um dígito (módulo 11 sobre as 6, aceita 0). A partir de **1.100.000**: 7 posições e **sem dígito**, e o CNAB exige parametrizar a versão do cabeçalho e o código (notas G019, G030 e C007) | R75; Q250-31 pergunta o convênio da Mlegate |
| **Fator de vencimento** | Dias desde **07/10/1997**; **voltou a 1000 em 22/02/2025** (1667 vale 21/12/2026 e 9999 vale 13/10/2049) | **Vale para todos os bancos** (R76) |
| **Linha digitável** | Cinco campos; os três primeiros têm dígito módulo 10 (pesos 2 e 1); o quinto traz fator e valor em 14 posições | R75 |

### 3.15.3 O convênio do Pix Automático (o que li)

| Ponto | O que o manual diz | Efeito no desenho |
|---|---|---|
| **Papéis** | A Caixa é o **PSP do recebedor**; a Mlegate é o **contratante recebedor**. Um contrato debita contas de **qualquer banco**; o crédito é no **mesmo dia**, em qualquer dia | Nenhum |
| **Contratação** | Digital, pelo Gerenciador CAIXA, ou na agência. Simulação de tarifa com exceções (conta da tarifa diferente da conta do repasse, inibir retentativa, minuta fora do padrão, edital) e estimativas (agendamentos por mês e ticket médio). O convênio cadastrado traz número, "troca de informações" (Gerenciador, API ou VAN) e apelido; **mudar o meio não pede termo aditivo** | `Codigo_Convenio` do canal; Q250-38 (o que contratar) |
| **Jornadas** | Quatro (1 push, 2 QR de autorização, 3 pagamento imediato com autorização, 4 cobrança com vencimento e oferta). Podem ser **combinadas**, ligadas pelo **"ID do Contrato"** único | `Contrato_Vinculo` já existe; R82 |
| **Autorização** | A solicitação vale até **30 dias** (prazo menor opcional). **Se o pagador rejeita, a Mlegate não pode pedir de novo por 30 dias.** O cliente pode limitar o valor, o prazo e o uso do cheque especial. **Ação em massa pode levar à suspensão do convênio** | R82 |
| **Agendamento** | Só com autorização `aprovada`. Periodicidade semanal, mensal, trimestral, semestral ou anual; a instrução vai de **2 a 10 dias corridos antes** da liquidação, **senão é rejeitada**; **uma cobrança por ciclo** (do início até o dia anterior ao do próximo ciclo); ciclo perdido **não se compensa**. O ajuste para dia útil vem ligado | R79; `Ajuste_Dia_Util` |
| **Liquidação** | Janela prioritária das **00h às 08h**; se faltar saldo, no mínimo uma nova tentativa no mesmo dia, das **18h às 21h**. Qualquer dia da semana | R80 |
| **Retentativa** | É um **parâmetro da autorização e tem custo extra**. Até **3 dias diferentes** dentro de **7 dias** depois da data original (**5** na periodicidade semanal), sempre **dentro do mesmo ciclo** | R80; `Politica_Retentativa` já existe |
| **Cancelamento** | Pelo recebedor, até **22h do dia anterior**; pelo pagador, até **23h59 do dia anterior**. O PSP do pagador tem até **2 horas** para agendar | R81; `Horario_Limite_Cancelamento_Recebedor` |
| **Alteração** | Regra geral: **cancelar e criar outra** (o cliente confirma de novo). Antes da confirmação dá para mudar só a data inicial, os dados do devedor e o `txid` | R82; `ID_Pix_Recorrencia_Anterior` |
| **Rejeições do PSP do recebedor** | Valor acima do máximo, valor diferente do fixo, periodicidade incompatível, recebedor diferente do da autorização, fora da faixa de 2 a 10 dias e autorização que não está vigente | O ERP confere as seis **antes** de enviar (R79) |
| **Estados** | Recorrência: criada, aprovada, rejeitada, expirada e cancelada. Solicitação: criada, enviada, recebida, rejeitada, aceita, expirada e cancelada. Cobrança: criada, ativa, concluída, expirada, rejeitada e cancelada | **Os mesmos** da versão 4: nenhuma mudança |
| **Quando cancelar (estados)** | Recorrência: só `criada` ou `aprovada`. Solicitação: `criada`, `enviada` ou `recebida`. Cobrança: `criada` ou `ativa` | R81 |
| **Meios de transmissão** | API do arranjo, **arquivo CNAB 750 por VAN** (lotes grandes) e **Gerenciador CAIXA** (portal para quem não tem sistema). No piloto o arquivo não estava disponível | R83; Q250-38 |
| **Endereços** | Sandbox e produção têm cada um o seu, no barramento da Caixa (porta 8443), com `sandbox` no caminho do primeiro. O manual da API (versão 8) citava outro endereço de sandbox, que lá aparece como **exemplo** | Resolve em parte a Q250-33; continua dado do canal (`Url_Base_Api`) |
| **CNAB 750** | O documento só lista **nomes de campos** (cabeçalho, recorrência, solicitação, cobrança, complementos e rodapé) e manda buscar o leiaute de remessa e de retorno no **Banco Central** | Q250-32 (já pede o CNAB 750) |

### 3.15.4 Avisos

1. **O leiaute do CNAB 750 é público, do Banco Central**, mas este documento não o traz; o desenho só o prevê (`cnab_750` em `Tipo_Canal`, versão 3).
2. **O manual do boleto também é de uso restrito.** Como na versão 8, este documento guarda **só o nível de desenho** (regras e campos do ERP): não reproduz o desenho das páginas, o leiaute das posições do campo livre nem as notas do CNAB (Q250-34 vale para os dois).
3. **O manual se contradiz em dois pontos:** o exemplo 2 da retentativa fala em periodicidade mensal mas conta como semanal (dias 16 a 22), e o texto sobre cancelamento diz que cancelar a **recorrência** pelo recebedor **não** cancela as cobranças de D+1 em diante, enquanto outro trecho diz que cancelar a **autorização** cancela todos os agendamentos futuros (menos os do mesmo dia). O ERP **cancela cada cobrança pendente por conta própria** (R81) e pergunta (Q250-38).
4. **O manual não traz o valor da tarifa nem o custo da retentativa**: é contrato (Q250-38).
5. **O fator de vencimento é uma mudança de norma que o desenho não tratava.** As versões 3 a 8 não descreviam a geração nem a leitura do código de barras; a partir desta versão o núcleo ganha a função e a regra (R75 e R76).


## 3.16 A documentação oficial do Santander: a API de pagamentos (versão 10)

Na versão 10 (19/11/2026) você enviou **um arquivo do Santander**, `document.yaml`, em formato OpenAPI 3.0.3 (texto, sem problema de leitura). É a **primeira documentação oficial do banco** e trata **só de pagamentos**.

### 3.16.1 O arquivo

| Ponto | O que o arquivo diz |
|---|---|
| **Nome e versão** | "Payment Hub", versão **1.1.7**, descrito como a API para gerir contas a pagar: pagar boletos, contas de consumo e tributos por código de barras ou por campo, Pix, TED, débitos de veículo e consultar o **DDA** |
| **Tamanho** | 25 caminhos e 42 operações |
| **Ambientes** | **Três** endereços: sandbox, homologação e produção |
| **Autenticação** | **Token JWT (OAuth 2.0)** e o cabeçalho **`X-Application-Key`**, que o arquivo descreve como o identificador do cliente. **O endereço do token e o uso de certificado não constam** (remete ao guia do portal) |
| **Idioma** | Inglês, com trechos em português (o DDA novo) |

### 3.16.2 O que li

| Produto | Chamadas | O que faz | Efeito no desenho |
|---|---|---|---|
| **Workspace** | Criar, listar, ler, alterar e **cancelar permanentemente** | A unidade de contrato: conta de débito principal (agência até 4, conta até 12), contas adicionais, descrição, até 5 etiquetas, endereço do webhook do DDA e **uma chave por produto** (boleto, conta de consumo e tributo, Pix, TED, tributo por campo, IPVA, DDA, webhook do DDA e Pix por Open Finance). Tipos: pagamentos, **corban digital**, **escrow** (só um CNPJ, o da Toro) e **BaaS** (só CNPJ previamente cadastrado). Situação: ativo, inativo ou suspenso | `Id_Workspace_Banco` no canal (R84); o ERP **nunca cancela** workspace |
| **Boleto** | Criar (consulta), listar, **confirmar** e ler | Entrada: código de barras (44) ou linha digitável (47), data de pagamento opcional e etiquetas. A consulta devolve espécie, vencimento, valores (nominal, deduzido, adicionado e total), pagador, beneficiário e beneficiário final, **pagamento parcial (mínimo, máximo e já pago)** e a situação. A confirmação leva o valor, o **pagador final** e o estado `AUTHORIZED` | R86, R87 |
| **Conta de consumo e tributo por código de barras** | Criar, listar, confirmar, ler e **listar convênios** | Mesmo fluxo, com código de 48 posições. A lista de convênios traz código, UF, nome, categoria, segmento, tipo de recebimento, situação (ativo ou inativo) e data de referência | R88 |
| **Pix** | Criar, listar, confirmar e ler | Três entradas: **chave** (CPF, CNPJ, celular, e-mail ou aleatória, até 77), **QR Code** (texto EMV, com o `txid`, o vencimento e os valores calculados quando é cobrança com vencimento) ou **dados bancários**. Mensagem até 138 posições; devolve o **`endToEnd` de 32** | R89 |
| **TED** | Criar, listar, confirmar e ler | Origem (agência até 4, conta até 20), destino (banco, ISPB, agência, conta, tipo corrente, poupança ou pagamento, CPF ou CNPJ e nome), valor, finalidade e **tipo de destino**. Estados incluem **devolvida** | R90 |
| **Tributo por campo** | Criar, listar, confirmar e ler | **GARE** (ICMS e ITCMD), **DARF** e **GPS**, cada um com os seus campos numerados | R91 |
| **IPVA e débitos de veículo** | Consultar renavam e pagar, em **SP** e em **MG** | Débitos de IPVA, multa e licenciamento | **Fora do desenho** (R93) |
| **DDA** | Listar, detalhar (e uma versão antiga, **em desuso**) | Boletos emitidos contra o CNPJ, com filtros e páginas de até 200 | R92 |
| **Pix por Open Finance** ("Transferência Inteligente") | Contas com consentimento, endereço do consentimento, criar, listar, ler e confirmar | Pix **iniciado a partir de conta de outro banco**, com consentimento do cliente e **sinais de risco** do dispositivo; estados de recebido a concluído, agendado e cancelado | **Fora do desenho** (R93) |

### 3.16.3 Os quatro bancos no pagamento

| Ponto | Itaú (SISPAG) | Bradesco | Banco do Brasil (PagBB) | Santander (Payment Hub) |
|---|---|---|---|---|
| Produtos | Só Pix | Pix, TED, tributo e conta de consumo | Pix em lote | **Boleto, conta de consumo e tributo, Pix, TED, tributo por campo e DDA** |
| Unidade da chamada | Um pagamento | Um pagamento | **Lote de até 500** | **Um pagamento** |
| Etapas | Uma | Tributo: duas; TED e Pix: uma | Quatro (inclui **liberação pelo ERP**) | **Duas em todos: consulta e confirmação** |
| Resultado | Webhook e consulta | Webhook (Pix) e consulta | Consulta | **Só consulta** (sem webhook de pagamento) |
| Cancelamento | Não consta | Não há (tributo) | Antes da liberação | **Não consta** |
| Horário | Não consta | TED 06h30 às 17h | Não consta | **Não consta** |

### 3.16.4 O que o Santander ainda não traz

- A **cobrança** (registro, instrução, baixa e retorno), o **Pix de recebimento**, o **Pix Automático**, o **extrato** e o **CNAB 240** atual: o arquivo é só de pagamentos. As fontes secundárias da seção 3.5 dizem que há API de cobrança e de Pix com webhook.
- **O endereço do token, o uso de certificado, os horários, os limites de chamada, os códigos de erro e rejeição, a validade da consulta, a idempotência do `POST` e o conteúdo e a autenticação do webhook do DDA** (Q250-41).

### 3.16.5 Avisos

1. **A consulta não é o pagamento.** O `POST` devolve `READY_TO_PAY` com os valores atualizados; só o `PATCH` com `AUTHORIZED` paga. O arquivo não diz por quanto tempo a consulta vale nem se ela pode ser abandonada sem custo (Q250-41).
2. **Não há operação de cancelamento** de pagamento no arquivo, exceto o `DELETE` do workspace (que cancela o workspace inteiro) e o cancelamento do Pix por Open Finance. Ausência de operação **não prova** que o banco não cancela por outro canal.
3. **O arquivo mistura estados** `READY_TO_PAY`, `AUTHORIZED`, `PENDING_CONFIRMATION`, `PAYED`, `REJECTED` e, na TED e no boleto, `REFUNDED`; o Pix por Open Finance usa os códigos do arranjo (recebido, aceito, pendente, agendado, cancelado, rejeitado e concluído). O ERP mapeia pelo mapa de ocorrências (R10).
4. **A leitura é do arquivo de especificação, não de uma chamada real:** os exemplos mostram valores, mas o comportamento (por exemplo o `id` escolhido pelo cliente) só se confirma em homologação.


## 3.17 A documentação oficial do Bradesco em CNAB (versão 11)

Na versão 11 (19/11/2026) você enviou **33 PDFs do Bradesco** em três remessas (a primeira com "tem mais manual, esperar" e a última com "todos de cnab do bradesco"). Todos tinham texto e foram lidos; os manuais principais, por seção, e os menores, para classificar. É a **primeira documentação oficial em arquivo** do Bradesco; as versões 5 e 6 eram só das APIs.

### 3.17.1 Correção da versão 10

Ao ler o segmento N1 (GPS) do Multipag vi que o campo `Valor_Outras_Entidades_Tributo`, que **a versão 10 propôs**, repete o `Valor_Outras_Entidades` que **já existe** em `Mov_Remessa_Bancaria_Item_Tributo`. A versão 11 **tira o campo repetido**: o tributo da versão 10 passa de 7 para 6 campos novos, e o total da versão 10, de 16 para **15**. Se você já tinha lido a v10 com 16, a diferença é só essa. As perguntas Q250-42 e a regra R91 foram corrigidas.

### 3.17.2 Os 33 arquivos, por assunto

| Assunto | Arquivos | O que é | Efeito no desenho |
|---|---|---|---|
| **Cobrança em CNAB 400** | 4 | Manual de procedimentos (março de 2023), a versão em inglês (**antiga**, de 2019), a tabela de ocorrências com Pix (214 páginas, com o procedimento de cada motivo) e o manual de cobrança com rateio | R95, R96, R104 e R105 |
| **Cobrança em CNAB 240** | 1 | Manual de procedimentos (versão 04, dezembro de 2024): segmentos P, Q, R, S, T, U, Y-01, Y-04 (Pix) e Y-50 (rateio) | R105 |
| **Multipag 240** (pagamentos) | 3 | Manual da **versão 8** (julho de 2025), a versão antiga de **junho de 2019** (a versão 6 do Pix; **substituída**) e a tabela de ocorrências de retorno (cerca de 115 códigos de 2 posições) | R97, R98, R99 e R104 |
| **PAGFOR 500** | 1 | Pagamento a fornecedores com Pix no cabeçalho | R101 |
| **Recebimentos Pix em CNAB 750** | 2 | Layout versão 2.4 (padrão Febraban 2.1) e uma versão antiga (v01) | R102 |
| **Extrato e conciliação** | vários | CNAB 240 v5 (duas cópias idênticas), v3, 200 posições, MT940 (português e inglês), retorno de TED e DOC (400), códigos de lançamento (125 páginas) | R103 |
| **Folha em 240** | 1 | É o **padrão Febraban 8.0** (2004), segmentos A, B e C | Mesmo núcleo do CNAB 240 (R106) |
| **Cartão** | 4 | Remessa de emissão (sequencial e informado), retorno de transações e de crítica | **Fora do desenho** (Q250-44) |
| **Depósito identificado (DP05 e DP06)** | 5 | Depósito com identificação numérica, detalhamento de cheques e retorno de inclusão de depositante | **Fora do desenho** (Q250-44) |
| **Abertura massiva de contas (CTAM)** | 1 | Abertura de contas em lote | **Fora do desenho** (Q250-44) |

### 3.17.3 O que cada manual acrescenta

| Ponto | O que o manual diz | Regra |
|---|---|---|
| **Transmissão** | **Net Empresa/WebTA** (todos os dias, inclusive fim de semana e feriado; o banco confirma e aponta erros no mesmo dia, das 7h às 21h) ou **Host a Host** (RVS, Pelican, Connect:Direct, STM400, GXF). Arquivo **zonado, nunca compactado**. Teste: extensão `TST`, no máximo 10 títulos a vencer, processa às 10h30, 12h30 e 18h00 e devolve no dia seguinte | R95 |
| **Nome do arquivo** | Cobrança `CBDDMM??.REM`; PAGFOR `PGDDMMX.REM`; dois arquivos com o mesmo nome no mesmo dia não podem ser enviados | R95 |
| **Retorno** | Um **único** retorno por código de empresa, mesmo sem remessa; sai por volta das 6h (Net Empresa) ou a partir das 5h30 (Host), e a cobrança 400 cita também a cada hora | R95 |
| **Sequência da remessa** | Número **menor** que o último rejeita o arquivo **inteiro**; até 10 acima o banco aceita | R96 |
| **Ciclo do pagamento** | Movimento 0, 1, 3, 5, 7 e 9 e instruções: 00 (inclusão liberada), 09 (inclusão bloqueada), 10 (bloqueio), 11 (liberação), 05 e 06 (alteração), 17 (valor), 19 (data) e 99 (**exclusão**) | R97 |
| **Lista de débito** | Pagamentos agrupados sob um número que o cliente **autoriza no canal do banco**; uma modalidade e uma data por lista; número único; lista vencida e não autorizada é rejeitada (ocorrências 5A a 5M) | R98 |
| **Formas de lançamento** | 01, 03, 11, 30, 31, 41, 43, 45 (Pix transferência), 47 (Pix QR Code) e 99 (**cadastro de favorecidos**); câmaras 018, 700 e 888; finalidade da TED com 5 dígitos | R97 e R99 |
| **Tributos** | O (código de barras), N1 (GPS, com atualização monetária e outras entidades), N2 (DARF), N3 (**DARF Simples**: receita bruta acumulada e percentual), N4 (**GARE-SP**: inscrição estadual, município, declaração, dívida ativa ou etiqueta, parcela ou notificação) e W1 (FGTS da **guia antiga**: identificador de 16, lacre de 9 e dígito de 2; o **FGTS Digital** só aceita Pix) | R99 e R100 |
| **Autenticação** | Segmento Z, com a autenticação do banco (64 e 25 posições) | `Numero_Autenticacao_Bancaria` já existente |
| **Pix no CNAB** | Pix no Multipag: chave (até 79), `txid` e J-52 com chave ou URL; no PAGFOR 500, a palavra "Pix" nas posições 492 a 494 do cabeçalho; no CNAB 750, QR Code (EMV de 500 mais a URL da location de 77) | R101 e R102 |
| **Extrato** | CNAB 240 v5: header, lote, segmento E, trailer, com saldo inicial e final, posição do saldo (parcial, final ou intradia) e as **categorias FEBRABAN** (101 a 122 e 201 a 223) | R103 |

### 3.17.4 O FGTS: um dono por etapa (pedido de 19/11/2026)

Você escreveu que, no FGTS, há **pagamento**, e que o FGTS **também é do eSocial**, com **sobreposição de função** entre o **cálculo**, o **envio** e o **pagamento**. Depois acrescentou que é preciso saber o **saldo do FGTS de cada colaborador**, porque ele entra no **cálculo da rescisão**. Em 23/11/2026 você enviou o **Manual de Orientação do FGTS Digital, versão 1.70, de 12/06/2026** (316 páginas) e a **Cartilha do Empregador** (V9). Li no manual os capítulos de guia, de Pix, de rescisão e de consultas, o Anexo I e o histórico de versões; a cartilha só foi extraída. Isso **substitui** a leitura parcial da versão 1.30, que eu tinha feito antes.

**O que o dicionário já diz:** a liquidação da folha **gera o título do FGTS Digital** (diferente do INSS e do IRRF retido, que desde 01/10/2026 só têm provisão na folha e geram o título **na chegada do S-5011 e do S-5012**); o FGTS Digital **não passa pela DCTFWeb**; o vencimento vem de `Cad_Regra_Vencimento` e hoje é **dia 7 do mês seguinte, antecipando** (documento 01, validado pelo contador). O retorno do eSocial que o dicionário modela, `Mov_Esocial_Retorno`, cobre **S-5011, S-5012 e S-5501**; o retorno do FGTS do processo trabalhista (S-5503) chega só na caixa de mensagens. **Não há** hoje o retorno do FGTS por trabalhador e consolidado (S-5003 e S-5013), o histórico de remunerações para a multa nem o saldo.

**O que o manual oficial diz (versão 1.70):**

- **Vencimento: dia 20 do mês seguinte**, ou o dia útil imediatamente anterior; é o mesmo prazo do consignado. **Desligamento com direito a saque entre os dias 1 e 9** faz o débito do mês anterior seguir o prazo rescisório (**dez dias**, art. 18 da Lei 8.036/1990): o sistema antecipa o vencimento e, se a guia já saiu, é preciso **emitir outra**. **O dia 7 do documento 01 não bate com o manual**; leva à Q250-47.
- **Pagamento: só por Pix**, na modalidade **Pix Cobrança**: a guia traz QR Code, **Pix copia e cola** e o endereço do payload, o emitente é a **Caixa**, o pagamento vale **até 21h59min59s** do vencimento (o manual recomenda **agendar** o Pix) e não há limite de valor por transação. **Não há boleto nem código de barras do FGTS Digital**; por isso o segmento **W1** do Multipag (a guia antiga da Conectividade Social) **não serve** ao FGTS Digital, e o ERP paga a guia como **Pix por QR Code ou copia e cola** (R89, R100).
- **Guias:** **Guia Rápida** (mensal, rescisória, consignado e mista) e **Guia Parametrizada** (o usuário escolhe os débitos). A guia **tem de refletir o valor integral do agrupamento** (não há pagamento parcial do que a guia agrupa); o sistema avisa quando o débito já consta de **outra guia aguardando pagamento**, para evitar pagamento em duplicidade. Os relatórios de guia saem em **PDF e CSV** (arquivo compactado com seis arquivos: categorias, estabelecimentos, tipos de valor, tomadores e outros).
- **Origem do débito:** os eventos do eSocial e os **totalizadores de FGTS** (S-5003, S-5013 e S-5503). **Não precisa fechar a folha** para gerar guia, e a divergência entre o que o ERP calculou e o que o FGTS Digital apurou se resolve no ERP, não no portal.
- **A multa (indenização compensatória) é calculada pelo FGTS Digital**, e não pelo empregador: vai para a **Gestão de Guias** como débito. **Admitidos a partir de 01/03/2024**: calculada **automaticamente**, a partir do que o eSocial entregou. **Admitidos antes**: o empregador escolhe entre o **Método 1** (informar **todas as remunerações**, recomendável, no **histórico de remunerações** do vínculo) e o **Método 2** (informar **só o valor da base para fins rescisórios**, que o empregador **pede à Caixa** e digita; deve ser a base **integral**, nunca só a diferença, e não pode ser menor que o total do FGTS devido atualizado desde 01/03/2024). Débitos de indenização compensatória aparecem marcados como **completo**, **incompleto** ou **saldo rescisório**, conforme o método.
- **Importação do histórico em lote (Anexo I, versão 1.2, de 03/10/2025):** arquivo **TXT ou CSV com ponto e vírgula**, até **5.000 linhas ou 130 KB**, com linha tipo **1** (identificação do trabalhador) e linhas tipo **2** (remuneração por competência). Só aceita competências **anteriores a março de 2024**; o trabalhador precisa ter **evento de desligamento já no eSocial**; um erro em qualquer trabalhador **rejeita o arquivo inteiro**; a competência que já existe na ficha é **substituída**; no grupo econômico, o empregador **atual** informa o contrato todo. Moeda: a vigente na competência (URV de março a junho de 1994).
- **Não encontrei** no manual API ou webservice do FGTS Digital para emitir guia, consultar débito ou obter **saldo** (o único webservice citado é o do eSocial); o **saldo da conta vinculada** de cada trabalhador não é uma consulta do empregador no FGTS Digital: o **valor da base para fins rescisórios** é **pedido à Caixa**. O módulo de consultas do empregador traz **extrato de pendências**, não de saldo.

| Etapa | Dono (proposto) | O que faz | Observação |
|---|---|---|---|
| **1. Cálculo** | **Folha** (documento 11) | Base e valor do FGTS por colaborador e competência; **estimativa da multa** (`Percentual_Multa_Fgts`, `Percentual_Saque_Fgts`) para a rescisão | É a **estimativa e a provisão**; o valor que vale para pagar é o da guia |
| **2. Envio ao eSocial** | **Camada eSocial** (`Mov_Esocial_Evento`) | Envia remuneração e desligamento e recebe os retornos | **Falta** o retorno S-5003 e S-5013 (extensão de `Mov_Esocial_Retorno`) |
| **3. Histórico de remunerações** | **Folha**, gera o arquivo | Para admitidos **antes de 03/2024** com desligamento: gera o **arquivo do Anexo I** (Método 1) a partir do histórico da folha | **Não existe hoje**; vira função da Folha no documento 252 |
| **4. Multa e saldo rescisório** | **FGTS Digital** calcula; **Folha** estima e confere | O ERP mostra a estimativa na rescisão e **confere** com o débito de indenização compensatória do FGTS Digital; no Método 2, guarda a **base pedida à Caixa**, com data e arquivo | Sem API de saldo |
| **5. Guia** | **FGTS Digital** (portal) | Emite a guia a partir do que o eSocial entregou; o ERP **importa** valor, número, vencimento e QR Code (relatório CSV ou digitação) | Sem API encontrada |
| **6. Pagamento** | **Tesouraria e motor bancário** | Paga o **Pix da guia** (QR Code ou copia e cola; item de Pix, R89) até as 21h59min59s do vencimento e guarda o E2E (R16) | **Não calcula** nem monta guia |
| **7. Conferência** | **Conciliação** | Compara folha, totalizador do eSocial, guia e pago; diferença vai para tratamento (R11) | Mesmo padrão do INSS e do IRRF (documento 10, seção 22.6) |

**O saldo do FGTS para a rescisão**, em quatro situações: (1) **admitido a partir de 03/2024**: o FGTS Digital calcula a multa sozinho, e o ERP **só estima e confere**, sem precisar do saldo; (2) **admitido antes, com histórico completo na folha**: o ERP **gera o arquivo do Anexo I** (Método 1) e o FGTS Digital calcula a multa, também sem saldo da Caixa; (3) **admitido antes, sem histórico completo**: o RH **consulta o sistema da Caixa** (saldo por colaborador e pagamentos por CNPJ; resposta de 01/12/2026, D-N726) e leva a base para fins rescisórios (Método 2) e o ERP guarda o valor, a data e o arquivo; (4) **estimativa do ERP**, somando os depósitos apurados mais a atualização, **marcada como estimativa**, só para a provisão e a pré-visualização da rescisão. A multa também incide sobre os **depósitos devidos da própria rescisão** (o mês e o aviso indenizado), que ainda não estão na conta vinculada: leitura minha da lei, a confirmar com o contador.

**Proposta:** esta seção fixa os **donos** e o **pagamento** (R100); o desenho do **histórico de remunerações e do arquivo do Anexo I**, do **retorno S-5003 e S-5013**, da **guia importada** e do **saldo rescisório** é assunto da **Folha e do eSocial** e merece **documento próprio** (o próximo número livre, 252), a abrir se você aprovar a Q250-46.

### 3.17.5 O que ficou fora e o que falta

- **Fora do desenho, até você decidir** (Q250-44): **rateio de crédito** da cobrança (até 30 registros e 90 beneficiários, flutuante até 30 dias; as APIs já têm "split"), **débito automático** da cobrança (com autorização do pagador pelos canais do banco), **cartão** (remessa e retorno de transações), **depósito identificado** (DP05 e DP06) e **abertura massiva de contas**.
- **Fora, por serem legado:** o extrato em **200 posições** (documento de 2012) e a versão em inglês da cobrança 400 (de 2019).
- **Não foi dito pelos manuais:** valores de limite por arquivo, horário de corte do Multipag e do PAGFOR além do que a seção 3.17.3 cita, o endereço do ambiente de teste do Multipag e o formato de resposta do "bloqueto eletrônico" do pagador (o **DDA do pagador** no Bradesco continua **sem manual**; o bloqueto eletrônico do Multipag é, por leitura minha, o lado do **beneficiário**).
- **A ler com mais calma, se você aprovar:** as tabelas de ocorrências completas (cobrança com Pix, 214 páginas, e Multipag, cerca de 115 códigos), que vão para a **carga do mapa de ocorrências** (R104) e não para campo novo.

### 3.17.6 Avisos

1. **A versão 8 do Multipag substitui a de 2019**: o ERP implementa a de 2025. O Bradesco publica o **validador digital** (`banco.bradesco/validadordigital`) para conferir o arquivo antes do envio; **não o usei** e a regra R95 o cita como etapa de homologação.
2. **O CNAB 400 e o CNAB 240 de cobrança convivem**: o contrato do cliente decide. O ERP escolhe pelo canal da conta (`Tipo_Canal`), não por banco.
3. **Pagamento por arquivo tem ciclo próprio** (R97): a exclusão, a alteração e o bloqueio são **novos movimentos do arquivo**, não chamadas. A matriz diz quem cancela por onde (`Cancelamento_Pagamento_Por`).
4. **A lista de débito depende de ação humana no canal do banco** (R98): sem autorização até a data, o pagamento é rejeitado.


## 3.18 A pergunta da baixa, o CNAB do Itaú e da Caixa, o pacote de bancos e a Celcoin (versão 12)

Na versão 12 (23/11/2026) você fez **uma pergunta** (o motor considera a baixa do boleto por caducidade, pagamento, cancelamento e outros motivos?), mandou **sete manuais de CNAB do Itaú** e **um manual de CNAB 240 da Caixa**, mandou o **pacote "Documentação de bancos"** (64 arquivos, quase todos já lidos nas versões 5 a 11) e pediu a leitura da **Celcoin**. Os PDFs foram lidos como texto e por trechos, a documentação da Celcoin pelo navegador do aplicativo (páginas em Markdown) e as especificações do Santander por programa. **Nada foi executado.**

### 3.18.1 A baixa do título: o que a versão 11 não fazia

**Resposta direta: não fazia.** A versão 11 separava só o **pagamento** (`baixar_titulo`) e o **estorno** (`estornar_baixa`, R56). Um boleto que o banco **baixa sem receber** (decurso de prazo, cancelamento, protesto) caía em `informativo` ou em `alertar` (R10): o título ficava aberto por acaso, não por regra. A versão 12 **dá nome ao motivo** e separa o que **paga** do que só **encerra a cobrança**.

| Motivo (`Motivo_Baixa`) | O que é | O que as fontes lidas mandam | O que o ERP faz |
|---|---|---|---|
| `pagamento` | O pagador pagou (boleto ou Pix no boleto) | Itaú: ocorrência **06** (liquidação normal); Santander: situação `LIQUIDADO` e `LIQUIDADO PARCIALMENTE`; Celcoin: evento `charge-paid` | `baixar_titulo`, só na baixa **efetiva** (R29) |
| `pagamento_em_cartorio` | Pago no cartório, depois do protesto | Itaú: **08** (liquidação em cartório) | `baixar_titulo`; custas e tarifas pelo mapa (R104) |
| `cancelamento_pelo_beneficiario` | O **ERP** pediu a baixa | Itaú: movimento **02** (pedido de baixa) e retorno **09** (baixa simples) com agência cobradora **7744**, e o webhook `BAIXA_OPERACIONAL` (**baixa operacional**: o emissor pede o cancelamento sem pagamento, resposta do Itaú, versão 19); Santander: operação `BAIXAR`; Celcoin: `charge-canceled` e baixa pedida pelo cedente | `encerrar_sem_pagamento`; o retorno **confirma** o pedido (R107) |
| `cancelamento_pelo_pagador` | O pagador revogou a autorização (Pix Automático) | Caixa, Pix Automático em CNAB 150: código **99**, «cancelado conforme solicitação da empresa ou do cliente» (o código **não separa** os dois) | `encerrar_sem_pagamento`; Q250-49 |
| `decurso_de_prazo` (**caducidade**) | O prazo para pagar passou e o banco baixou | Itaú: agência cobradora **7788** (**baixa automática**: o banco encerra o título depois do prazo ou da instrução, sem ação manual; instrução da conta, comandada na entrada ou o padrão de **120 dias** depois do vencimento); Bradesco: dias de decurso; Santander: `writeOffQuantityDays`; Celcoin: `charge-expired` (leitura minha) | `encerrar_sem_pagamento` e **tratamento** (R108) |
| `baixa_pelo_banco` | O banco ou o gerente baixou, fora do ERP | Itaú: agência cobradora **7777** (**baixa solicitada via Bankline («30 Horas») ou pela agência**; confirmado por Alberto na versão 23: o 7777 é uma «agência de cobrança», não uma agência, R131) | `encerrar_sem_pagamento` e `alertar` o responsável (alguém agiu fora do ERP) |
| `baixa_por_protesto` | O título foi protestado | Itaú: **32** | `encerrar_sem_pagamento`; segue para a cobrança jurídica (documento 21) |
| `transferencia_para_desconto` | O título saiu da cobrança simples e foi para **desconto** de recebíveis | Itaú: **47** | `encerrar_sem_pagamento`; **não é perda**: muda de carteira (Tesouraria) |
| `outro` | Baixa que o mapa não explica | Itaú: **09** sem agência cobradora conhecida | `encerrar_sem_pagamento` e `alertar` (R10) |

**O código 10 do Itaú** («baixa por ter sido liquidado») acompanha uma liquidação: o ERP o trata como `informativo` se já houve a **06** ou a **08** do mesmo título, e como `alertar` se não houve (leitura minha, Q250-49).

**Como o ERP usa o motivo (R107):**

1. **Só `pagamento` e `pagamento_em_cartorio` baixam o título.** Todos os outros **encerram a cobrança** (o boleto deixa de poder ser pago no banco), **mantêm o título em aberto** no contas a receber e abrem tratamento com uma proposta (reemitir, renegociar, cancelar o título ou baixar como perda; a decisão é humana). Assim a caducidade e o cancelamento **não viram receita recebida por engano**.
2. **Pedido contra retorno:** quando o ERP pediu a baixa, o item de remessa leva `Motivo_Baixa_Pedida`; o retorno traz `Motivo_Baixa`. Se o motivo pedido e o motivo que voltou divergirem, abre tratamento (R11).
3. **Pagamento depois da baixa:** pode acontecer (pagamento já em curso, cartório). O ERP **registra o pagamento** e abre tratamento de prioridade alta para decidir entre devolver, aceitar ou conciliar.
4. **O motivo vem do mapa**, pela dupla `Codigo_Banco` e `Codigo_Complementar_Banco` (no Itaú, o 09 só vira cancelamento, caducidade ou baixa pelo banco **com** a agência cobradora). Código sem linha no mapa continua `alertar` (R10).

**E no pagamento (contas a pagar)?** O mesmo princípio: o título a pagar só **baixa** quando o banco **pagou**; o resto o devolve a aberto ou desfaz a baixa.

| Fonte | O que o banco diz | Ação no ERP |
|---|---|---|
| **Itaú SISPAG 085** | `00` pagamento efetuado; **`BD` pagamento agendado**; `BE` agendado com forma alterada para ordem de pagamento; `CE` pagamento cancelado; `LC` lote cancelado; `NA` cancelado por **falta de autorização**; `SS` cancelado por **insuficiência de saldo ou limite diário**; `NI` tributo já pago ou vencido; `DV` DOC ou TED **devolvido** pelo banco do favorecido; `EX` devolução de ordem de pagamento não sacada | `00` baixa; `BD` e `BE` `confirmar_registro`; `CE`, `LC`, `NA`, `SS` e `NI` `rejeitar` (o título volta a aberto, com tratamento); `DV` e `EX` `estornar_baixa` (o dinheiro voltou) |
| **Bradesco, API de pagamento de boleto (v1.0.0)** | Situação `1` efetuado, `2` anulado, `3` estornado, `7` agendado, `8` agendamento anulado, `9` agendamento estornado, `11` agendamento quitado, `12` agendamento não quitado; motivo de não efetivação com código de 2 dígitos (por exemplo `10`, valor cobrado inválido) | `1` e `11` baixam; `7` confirma; `2`, `8` e `12` rejeitam; `3` e `9` estornam (R111) |
| **Caixa, CNAB 240 de pagamentos (v036)** | Pré-crítica, crítica D+0 e retorno financeiro; `BD` é o acatamento, depois vem o resultado da efetivação; `EA` excedeu o horário da remessa, `WD` passou do horário do Pix, `ZJ` limite de pagamentos parciais, `99` cancelado | Mesmo mapa (R110) |
| **Celcoin, devolução de pagamento de conta** | O dinheiro volta à conta BaaS em até **2 dias úteis**; motivos como falha na Núclea, conta já paga, convênio descadastrado, conta vencida, valor divergente, fraude, boleto protestado | `estornar_baixa` com tratamento (R114) |

### 3.18.2 O CNAB do Itaú: sete manuais

| Manual | Data | O que é | Efeito no desenho |
|---|---|---|---|
| **Cobrança FEBRABAN 240** | janeiro de 2017 | Remessa e retorno da cobrança em 240 posições | R109 |
| **Cobrança CNAB 400** | janeiro de 2017 | O mesmo, em 400 posições | R109 |
| **Cobrança CNAB 400, outra versão** | setembro de 2015 | Versão mais antiga (a baixa 7777 aparece como «via 30 Horas») | **Legado**: o ERP segue a de 2017 |
| **Cobrança com mensagem (CNAB 400)** | janeiro de 2017 | Mensagem de **128 posições** na frente (obrigatória) e no verso (opcional) do boleto | **Fora do desenho** (Q250-50) |
| **SISPAG 085** | outubro de 2020 | **Pagamentos em CNAB 240**: crédito em conta, salário, DOC e TED, boleto (segmentos J e J-52), concessionárias e tributos por código de barras (O) e tributos sem código de barras, **inclusive FGTS** (N, B e W) | R109 e R100 |
| **SISDEB** | junho de 2004 | **Débito automático em conta** de devedor correntista do Itaú (layout Febraban versão 04) | **Previsto, desligado** até o contrato e o desenho (versão 26, R134; antes era «fora do desenho», Q250-50) |
| **Vendor** | julho de 2005 | **Financiamento de vendas**: o vendedor recebe à vista e o comprador paga a prazo ao Itaú | **Fora do desenho** (Q250-50) |

| Ponto | O que o manual diz | Regra |
|---|---|---|
| **Remessa da cobrança** | Podem ser enviados **vários arquivos por dia**, todos tratados; o Itaú não exige cadastro prévio para a multa própria | R109 |
| **Retorno da cobrança** | Gerado **sempre que algum evento** mexer no título; **se nenhum evento ocorrer, o retorno não é gerado**. Informa também a execução de comandos agendados, como a baixa aos 120 dias | **Retorno ausente não é erro** na cobrança do Itaú (R109); no Bradesco continua sendo (R95) |
| **Agência cobradora** | Na remessa, **zeros**; no retorno, 7744 (baixa pedida pelo beneficiário), 7788 (baixa automática), 7777 (baixa pedida por Bankline ou agência), 9999 (o Itaú não tem agência para o CEP do pagador) ou o número da agência que cobrou ou baixou; os quatro números **não são agências** (R131) | `Codigo_Complementar_Banco` (R107 e R109) |
| **Instrução de baixa** | Movimento **02** (pedido de baixa); retorno **09** (baixa simples), **10** (baixa por ter sido liquidado), **32** (baixa por protesto) e **47** (baixa com transferência para desconto); **15** é baixa rejeitada, com tabela de motivos (já baixado ou liquidado, não registrado, prazo curto, em floating) | R107 |
| **Baixa automática** | Código de baixa **0** (sem instrução), **1** (baixar em N dias, a partir do vencimento) e **2** (baixar após 365 dias); sem instrução vale o padrão do Itaú, **120 dias** | `Instrucao_Baixa_Automatica` (R108) |
| **Retorno do SISPAG** | Informa agendados, rejeitados (com motivo), efetuados e **não efetuados** (com motivo, como o cancelamento por falta de autorização); o banco guarda os retornos dos **últimos 90 dias**; **ausência de arquivo deve ser comunicada de imediato ao banco** | R109 |
| **Ciclo do pagamento no SISPAG** | Movimento **000** (inclusão), **517** (alteração de valor), **519** (alteração de data) e **999** (exclusão); o **Nosso Número** é **atribuído pelo Itaú no retorno** e **tem de ser informado** para cancelar ou alterar a data; o trailer **não soma** os movimentos 519 e 999 | R109 |
| **FGTS no SISPAG** | O segmento N cobre tributos sem código de barras **e FGTS**; o manual é de **2020**, anterior ao FGTS Digital, que só paga por Pix | **Prevalece R100**: o ERP não usa o N para FGTS |
| **SISDEB** | O cliente envia agência, conta, valor e data do devedor com **2 dias úteis** de antecedência; o cancelamento vale até **1 dia útil** antes; o retorno traz os lançamentos agendados (se contratado), os rejeitados e os debitados ou não (com motivo) | **Fora** até a Q250-50 |

### 3.18.3 A Caixa: CNAB 240 de pagamentos e Pix Automático em CNAB 150

**O manual de CNAB 240 (v036)** é o «Manual operacional: pagamento de salários, pagamento ou crédito a fornecedor, autopagamento e débito automático» (código 37.270). Ele **substitui** o de 2018 (v021) que a versão 8 tinha como única fonte de pagamento da Caixa.

| Ponto | O que o manual diz | Regra |
|---|---|---|
| **Convênio** | O convênio de pagamento tem **12 posições**: código do convênio (6), tipo do compromisso (2) e número do compromisso (4). O compromisso permite **históricos e parâmetros diferentes** sem novo convênio e ajuda a conciliação contábil | R110 |
| **Três etapas** | **Pré-crítica** (leiaute e cadastro; protocolo «Remessa aceita para processamento» ou rejeição, até **30 minutos**); **crítica D+0** (registro a registro, até 30 minutos depois do processamento; retorno só de rejeitados ou de rejeitados e acatados); **retorno financeiro** (por **data de movimento**, por **NSA** ou por **período**: diário, semanal, quinzenal ou mensal) | R110 |
| **Acatamento `BD`** | Quem recebe a crítica de todos os registros recebe **primeiro o acatamento `BD`** (tabela G059) e **depois** o resultado da efetivação; sistema que trata só uma ocorrência deve pedir só os rejeitados | Corrige a v11 (seção 3.18.7); R110 |
| **Float** | O débito segue o **float contratado**; arquivo enviado com prazo menor é processado, mas a **tarifa é majorada** | R110 |
| **Cancelamento** | Por **arquivo de cancelamento**, a qualquer momento **antes do débito** na conta do convênio: NSA **novo e sequencial** (nunca o da remessa de inclusão) e tipo de movimento de exclusão por registro. A chave é convênio e compromisso, data, valor e o **número do documento da empresa** (campo A.16, **numérico e único por data de pagamento**; se vier não numérico, o sistema usa `000000` e pode cancelar **o registro errado**) | R110 |
| **DDA** | Quem aderiu ao DDA pode contratar a **varredura de DDA**: a Caixa devolve em CNAB 240 os boletos emitidos contra o CNPJ (segmentos **G, H e Y-03**; tipo de serviço **03**, só no retorno) | R110 (`Mov_Dda_Titulo`) |
| **Horários** | Processamento de hora em hora das 6h às 15h, e às 15h50, 17h45, 19h30 e 21h; **TED e boleto de outro banco acima de R$ 250.000,00 na mesma data**: até 15h49; ordem de pagamento, DOC, depósito judicial e boleto: até **19h14**; crédito em conta: até **20h44**; **Pix**: remessa exclusiva, das **7h às 21h** | R110 |

**O Pix Automático em CNAB 150 (Manual Tradutor 150/750):** cobre só a **Jornada 1** (a notificação vai ao app do banco do pagador). A troca é por **VAN**, com a opção de API. O fluxo é fixo: (1) **SOLICREC** (solicitação de autorização), (2) retorno com o **ID da recorrência**, (3) autorização ativa do pagador, (4) **COBR** (agendamento das cobranças) e (5) retorno. **Cobrança só pode ser enviada com ID de recorrência ativo.** A política de retentativa é `NAO_PERMITE` ou `PERMITE_3R_7D`. O retorno tem códigos como **95** (vencimento com menos de 3 dias úteis), **AB** (prazo da autorização expirado), **DP** (débito parcial) e **99** (cancelado). Na versão 51 reli o manual: o cabeçalho só aceita o ambiente **«P» (produção)** e diz que **não existe arquivo de teste** (corrige a versão 12; seção 3.21).

### 3.18.4 O pacote "Documentação de bancos": o que é novo

O pacote tem **64 arquivos** e uma pasta do Itaú **vazia**: o portal do Itaú exige login. A maior parte já tinha sido lida (Bradesco, BB e o Payment Hub 1.1.7 do Santander). **Novo e lido nesta versão:**

| Banco | O que veio | O que acrescenta | Regra |
|---|---|---|---|
| **Bradesco** | **API de pagamento de boleto de cobrança v1.0.0** (03/07/2026; 48 páginas) | Fluxo em etapas: **parâmetros e limites** da conta, **validação do título na Núclea**, **pré-efetivação** (traz valor, beneficiário e pagador), **efetivação ou agendamento**, consulta específica, consulta de agendados e pagos, consulta de **devolvidos e estornados**, **alteração** e **exclusão** de agendamento. Horário: boleto do Bradesco **0h às 23h59**; de outros bancos **0h às 23h**. Só paga boleto **registrado** e na base da Núclea. Boleto a vencer pago em dia não útil é **agendado** para o próximo dia útil. O **`transactionId`** (até 9 dígitos, do cliente) ou o número de protocolo identifica o pagamento; o **comprovante** exige os dados mínimos da Febraban; o limite de valor vem da consulta de parâmetros | R111 |
| **Bradesco** | Versões antigas (Multipag v2 de 2020, Pix 750 v2.3 de 2021, API Pix 2.0.0 de 2020, Layout Recebimentos Pix v01); a **API Pix 2.0.0** (versão 03, outubro de 2020) foi **relida na origem** em 23/11/2026 (`assets.bradesco`): só cobrança imediata (sem cobrança com vencimento), expiração padrão de 24 horas e hosts `qrpix-h` e `qrpix`; nada muda no desenho | **Legado**: o ERP segue o Multipag 8, o Pix 750 versão 2.4 e a API Pix 1.1.1 | Nenhuma |
| **Santander** | **Cobrança 1.0.0** (12 operações) | **Workspace do tipo `BILLING`** com convênios, **registro** por linha digitável, código de barras e QR Code Pix, **atualização com até 10 instruções por chamada** (`BAIXAR`, `PROTESTAR`, `CANCELAR_PROTESTO`), consulta paginada **só de liquidados** (por ora), sonda do registro em **D+2** e **PDF** do boleto. Status `ATIVO`, `BAIXADO`, `LIQUIDADO` e `LIQUIDADO PARCIALMENTE`; pagamento com valor, juros, multa, abatimento, desconto, IOF, banco, **canal**, espécie e `txId`; **`writeOffQuantityDays`** é o prazo de baixa (2 dígitos); `nsuCode` de 20 posições, **único por dia**; o webhook tem **dois indicadores** (boleto pago por linha digitável ou código de barras e boleto pago por Pix); dois ambientes (`PRODUCAO` e `TESTE`) | R112 |
| **Santander** | **Pix 2.0** (cobrança imediata, com vencimento, Pix recebidos, devolução e webhook por chave) e **Pix Automático 1.0.0** (locations, recorrência, solicitação, cobrança recorrente, **retentativa** e dois webhooks) | Seguem o padrão do Banco Central; o OAuth é `client_credentials` com os escopos do padrão; produção `trust-pix.santander.com.br`. O arquivo do Pix Automático traz também um **endereço interno de desenvolvimento do Santander** (esquema `InternalToken`), **ignorado** | R112 |
| **Santander** | **Payment Hub 1.2.0** (contas e tributos) ao lado do **1.1.7** (transferências) | A única diferença de caminhos é que a 1.2.0 **não tem** a consulta de **convênios** (`GET .../barcode_payments/covenants`); o ERP usa a **1.2.0** e deixa a lista de convênios para o contrato | R112 |
| **Banco do Brasil** | **29 guias** em Markdown e as três especificações da versão 7 (mesmas versões, 3.2.2, 2.0.1 e 2.10.7) | **Webhook**: mTLS só em produção; o servidor do ERP usa **certificado de servidor** com o nome igual ao do endereço e a cadeia completa; **não validar por faixa de IP**; o banco **repete até 3 vezes, com 10 segundos**, se não receber 200 ou 201; portas permitidas: 443, 3001, 4431, 8111, 8443, 8483, 9093, 44300, 50900 e 59360; o certificado do BB vale **1 ano** e muda entre teste e produção (manter os dois durante a troca); no sandbox o disparo é **manual** e sem mTLS. **Token**: `expires_in` de **600 segundos**; no teste, **10 chamadas a cada 10 minutos**. Webhook existe em BB Pay, cobrança, Pix, arrecadação com Pix, pagamentos em lote e PagBB | R113 |
| **Caixa** | **Tradutor CNAB 150/750** do Pix Automático | Seção 3.18.3 | R110 |
| **Banco Central** | **`openapi.yaml` da API Pix 2.11.0-rc1** (candidata) e o manual 2.10.0 | Confirma a versão da especificação; trata cobrança com e sem recorrência, em lote ou não. **Li só o cabeçalho e a descrição**, não o conteúdo | Nenhuma |
| **Itaú** | Pasta vazia e `LEIA-ME` | O catálogo do portal abre sem login, mas a documentação de cada API exige cadastro e, sem contrato, o comercial do Itaú | Q250-51 **Reconfirmada em 24/11/2026 (D-N691): seguir a recomendação, por banco, na ordem da Q250-1 (Bradesco, Itaú, Caixa, Banco do Brasil, Santander, Nubank e XP).** As respostas de contrato e canal continuam abertas, uma lista por banco no documento 254 |

### 3.18.5 A Celcoin: o agregador

A **Celcoin** (`developers.celcoin.com.br`) é uma plataforma **BaaS**: a Mlegate teria uma **conta Celcoin** (conta de pagamento) e usaria as APIs dela para **cobrança, pagamento de contas, Pix e TED**, em vez de integrar banco a banco. Entra no desenho como **driver de agregador** (`Tipo_Canal` = `agregador`, seção 3.7). Li as páginas pelo navegador do aplicativo, em Markdown.

| Tema | O que a documentação diz | Regra |
|---|---|---|
| **Autenticação** | OAuth2, `POST /v5/token`, token de **2.400 segundos**; em **produção**, **mTLS obrigatório** com a autoridade raiz da Celcoin e **lista de IPs** liberados; há homologação | R114 |
| **Idempotência** | Cada API tem **um nome diferente** para a chave (`ClientCode`, `ClientRequestId`, `externalNSU` com `externalTerminal`, `requestId`); o driver guarda qual é qual | R114 |
| **Boleto de cobrança** | `POST /billissuance/v1/bill`: beneficiário original e final, pagador, valor, vencimento, espécie, tipo de pagamento `TOTAL`, `DIVERGENTE` ou `PARCIAL` (com valor mínimo, máximo e número de parciais), desconto, juros e multa; **carteira (wallet)** opcional; a conta BaaS recebe o valor | R114 |
| **Status e cancelamento** | `ERROR`, `PENDING`, `PROCESSING`, `CONFIRMED` e `CANCELED`; **só cobrança `PENDING` pode ser cancelada** | R107 e R114 |
| **Baixa** | `POST /billissuance/v1/settlement`, com tipo `SOLICITACAO_CEDENTE` ou `SOLICITACAO_DESTINATARIA` | R107 |
| **Webhooks de cobrança** | `charge-create`, **`charge-paid`**, `charge-in`, **`charge-canceled`**, **`charge-expired`**, **`charge-occurrence`** e `charge-report`; o cadastro é por API; **reenvio** de eventos por até **7 dias** | R107 e R114 |
| **Pagamento de contas** | Mais de **5.900 convênios**; consulta, **reserva de saldo**, confirmação, **cancelamento da reserva**, reversão e consulta; boleto emitido pela Celcoin começa por **509**; **devolução** em até 2 dias úteis, por arquivo de recusa (SFTP), API de ocorrências, e-mail ou painel | R114 |
| **CNAB** | A Celcoin tem módulo de arquivo CNAB 240 e 400 (`POST /baas/v2/cnab-file`); isso vem de **resumo automático**, não li a página | Q250-52 |

**O que não li na Celcoin:** o conteúdo (campos) dos eventos `charge-*`, a tabela de erros da emissão, a de pagamento de contas, o extrato e o saldo e as tarifas. A documentação trazia **credenciais de teste no texto**; **não foram copiadas** para nenhum arquivo.

### 3.18.6 O que ficou fora e o que falta

- **Fora do desenho, até você decidir** (Q250-50): o **débito automático** da cobrança e do pagamento (o manual da Caixa de autopagamento e débito automático também; o **SISDEB do Itaú saiu desta lista na versão 26**, R134), **Vendor**, a **mensagem de cobrança** do Itaú e o **FGTS no SISPAG** (R100 prevalece).
- **Legado:** a versão de 2015 do CNAB 400 do Itaú e os PDFs antigos do Bradesco do pacote.
- **Não foi dito pelos arquivos:** os **horários de corte** e os **limites** do SISPAG; o meio de transmissão do Itaú (os manuais citam teleprocessamento e o software do banco); o endereço de token e o certificado do Santander; o conteúdo dos webhooks da Celcoin; o endereço de produção do Pix Automático do Santander (o arquivo só tem o caminho `/api`).

### 3.18.7 Correção da versão 11: o código `BD`

A versão 11 escreveu que, nas fontes lidas, `BD` é «inclusão efetuada com sucesso» e **não** «pagamento agendado». **Não está certo por inteiro:** no **SISPAG do Itaú** o `BD` **é** «pagamento agendado»; no Bradesco e na Caixa é «inclusão efetuada com sucesso» (a Caixa explica: é o **acatamento**, e o resultado da efetivação vem depois). **O que vale nos três é o mesmo:** o pagamento foi **aceito e ainda não foi pago**. O texto do mapa de ocorrências foi corrigido e o `BD` continua `confirmar_registro`, nunca baixa.


### 3.19 A Caixa: CNAB 240 de cobrança, extrato CNAB 240 e transmissão pelo Internet Banking (versão 16)

Você mandou seis endereços do site da Caixa em 23/11/2026. **Lidos:** o manual do **CNAB 240 de cobrança**, o do **extrato CNAB 240 para conciliação** (v005, maio de 2022) e o de **transmissão de arquivos pelo Internet Banking** (IBC, 11/01/2016). **Não lidos, porque o site bloqueou a leitura automática (`robots.txt`), e não contornei:** o **CNAB 400 de cobrança**, o leiaute CNAB 240 da **contribuição sindical urbana (GRCSU) v1.8** e o **Manual do Tradutor CNAB do Pix Automático** (Q250-56). Este documento guarda só o **nível de desenho**, como na Q250-34. A extração do texto do CNAB 240 tem falhas: vários **números** dos códigos das notas C004 (comando da remessa) e C044 (ocorrência do retorno) não saíram, e o manual não traz data nem número formal de versão (só o marcador «v031»). **Atualização da versão 50 (25/11/2026):** os PDFs que o site bloqueou (CNAB 400 e GRCSU) vieram por você, e os números dos códigos C004 e C044 foram lidos nas imagens das páginas: veja a seção 3.20.

| Assunto | O que os manuais dizem | O que muda no ERP |
|---|---|---|
| **CNAB 240 de cobrança: registros** | Remessa e retorno; cabeçalho de arquivo e de lote, segmentos **P, Q, R, S, T, U e Y** (Y-50, rateio), totalização e fecho. **Só 240**: o 400 não está neste manual | O driver `CNAB240_COBRANCA_104` usa o mesmo desenho do Itaú e do Bradesco |
| **Quem é o beneficiário** | Convênio de **7 posições** (há uma alternativa de 6, em nota que não saiu); agência de 5 posições com dígito; **carteira de 1 posição** (no retorno, `1` é cobrança simples); modalidade de 1 ou 2 posições; **não há campo de variação**; o **nosso número** tem 2 posições de modalidade e 15 de identificação (17; 18 em algumas faixas de convênio) | `Cad_Conta_Bancaria_Carteira` (D-N655, seção 4.20): `Codigo_Variacao_Carteira` fica vazio na Caixa; o convênio e a carteira são cadastrados pelo usuário |
| **Carteiras** | Simples, **caucionada** e **descontada** (a nota chama de «cessão de direitos creditórios»); a caucionada tem totalização própria | `Modalidade_Cobranca` da carteira aceita os valores `caucionada` e `cessao` |
| **Protesto e baixa** | Protesto de **2 a 90 dias** (de 2 a 5 em dias úteis, acima de 5 em dias corridos); sem praça de protesto no CEP do pagador, o título vai à devolução; baixa ou devolução de **000 a 999 dias**, em branco vale **D+5** | `Tipo_Dia_Prazo` e `Dias_Protesto` já cobrem |
| **Juros, multa e descontos** | Juros em três modos (dias corridos, mensal em dias corridos sobre mês de 30 dias, isento), com data de início (inválida ou ausente: vencimento mais 1 dia); **multa com campos próprios** (segmento R); **três descontos** (o 1 é o de maior valor e data mais distante; desconto igual ou maior que o título é **desconsiderado**); abatimento; IOF só em título prêmio de seguro | Os campos da versão 5 (Bradesco) cobrem; a regra do desconto desconsiderado é do driver |
| **Pagamento parcial, sacador/avalista e rateio** | Autorização de pagamento parcial ou divergente em campo próprio, mais uma variante do segmento Y com tipo, quantidade, valor ou percentual mínimo e máximo; **sacador/avalista obrigatório** em operações de crédito, boleto de depósito e aporte e **boleto de terceiro habilitado**; rateio no Y-50 | `ID_Participante_Sacador_Avalista` (versão 8) se confirma; o rateio **não entra** (Q250-19) |
| **Negativação, débito automático e Pix Automático** | **Não aparecem** neste manual | `Negativar` não vale para a Caixa em CNAB 240 (a matriz esconde); o Pix Automático da Caixa em arquivo é o Tradutor CNAB (Q250-56) |
| **Pix no registro** | Existem faixas de erro sobre **chave DICT, TXID do QR Code e payload** (PA a PC) e sobre registro **com ou sem QR Code Pix** (P1 a P3); o manual não descreve campos de boleto híbrido | Boleto híbrido por CNAB 240 na Caixa **existe pelas rejeições**, mas **os campos não foram lidos**; fica no webservice (versão 8) |
| **Retorno** | **Até cinco ocorrências** por título; ocorrências de entrada, liquidação, baixa, protesto, tarifas, alteração e **DDA** (reconhecido, não reconhecido e recusado pela CIP; código 53); motivos de rejeição em faixas (`AA` a `AO`, `A4` pagador DDA, `B2`, `CA` a `CL` pagamento parcial, `PA` a `PC` e `P1` a `P3` Pix) | O mapa de ocorrências (R107) recebe a carga da Caixa quando o PDF com os números for lido; **a carga não é feita agora** |
| **Controle de arquivo** | NSA de 6 posições no cabeçalho e **8 no fecho do lote** (o manual se contradiz); campo de erro do segmento Y com 3 posições e códigos de 2 | Conferir com a Caixa (Q250-56) |
| **Extrato CNAB 240 (v005, vigência 30/05/2022)** | Um lote por conta, com **saldo inicial** no cabeçalho do lote e **saldo final**, saldos bloqueados e limite no fecho; lançamento no segmento E com natureza (`DPV`, `SCR`, `SSR`, `CDS`), categoria FEBRABAN de 3 dígitos (débitos **101 a 127**, créditos **201 a 222**, parte só na versão 089), histórico de 4 caracteres **sem tabela publicada**, documento de 7 caracteres e complemento; três versões de leiaute (089, 040, 030) | `Categoria_Febraban_Lancamento` (versão 11, Bradesco) serve também à Caixa; o **saldo vem no lote**, não por lançamento |
| **O que o extrato da Caixa não traz** | **Nenhum campo de Pix ou `E2eid`; nenhum dado da contraparte** (CPF ou CNPJ, banco, agência, conta); só data contábil e data do lançamento; **sem lançamentos futuros** (a natureza `SCR` marca saldo pendente de liberação) | **R121:** na Caixa, o extrato por CNAB **não concilia Pix pelo `E2eid`**; `Identificador_Unico_Transacao` e os campos da contraparte ficam vazios; a conciliação usa valor, data e o documento |
| **Periodicidade e canal do extrato** | Gerado quando há movimento, pela periodicidade cadastrada (diária, semanal, quinzenal ou mensal); **VAN ou conexão direta**; redisponível por até **180 dias** | O canal do extrato da Caixa **não é** o Internet Banking: precisa de VAN ou conexão direta (Q250-56) |
| **Transmissão pelo Internet Banking (IBC, 2016)** | **Upload e download manuais** no Internet Banking Caixa (EDI web, caixa postal por apelido); exige contrato SIGCB e cadastro para troca de arquivos; **sem VAN, SFTP, API ou certificado** no texto; remessa `.rem` ou `.txt` em CNAB 240 ou 400; envio das **7h30 às 17h59**, dias úteis (até as 18h conta no mesmo dia); **pré-crítica** em 5 a 30 minutos (outro trecho diz 15); **retorno no dia útil seguinte**; prazo de captura de **9 dias úteis ou 15 corridos** (o manual se contradiz) e redisponibilização por até **90 dias**, com tarifa; **NSA crescente** (menor que o último é rejeitado); nomes `CADASTRO`, `CRITICA`, `RETONL` e `RETORNO` mais o código do beneficiário (6 dígitos) e o NSA (6 dígitos); testes com `REMESSA-TESTE` e **passagem para produção irreversível** (`REMESSA-PRODUCAO`); cancelar remessa **só pelo suporte, no mesmo dia** | **R120:** o canal de arquivo da Caixa pode ser **manual** (o ERP gera o arquivo e guarda o retorno que o usuário baixa); `Padrao_Nome_Arquivo` e `Janela_Sequencia_Arquivo` cobrem o nome e o NSA; o horário vai na matriz |
| **O que os três manuais não trazem** | Versão e data formais do CNAB 240; CNAB 750 e DDA no IBC; tarifas; tabela de códigos do histórico; horário do suporte | Perguntas ao gerente (Q250-56) |

**Fonte de FGTS (Q250-35, resposta de Alberto):** o `manual_do_desenvolvedor_caixa_v4_0` (2018) **não foi engano**. O módulo de banco **paga o FGTS** (pelo Pix da guia, R100) **e consulta o saldo do FGTS para a rescisão** dos colaboradores; por isso a matriz ganhou o produto `fgts_saldo_rescisorio` (R122). **O que a Caixa oferece hoje para a consulta de saldo não foi lido**: o manual de 2018 é da guia que o FGTS Digital substituiu (Q250-56 c).


### 3.20 A Caixa, quarta rodada: CNAB 400, números do CNAB 240 e GRCSU (versão 50)

**Os quatro arquivos de 25/11/2026.** (1) **CNAB 400 de cobrança**, 67.126 v029, 53 páginas, PDF de 28/05/2024: **novo**. (2) **CNAB 240 de cobrança**, 67.118 v031, 77 páginas, PDF de 28/05/2024: **o mesmo manual** da versão 16; **novo é só o que li nas imagens** (números dos códigos). (3) **Contribuição sindical urbana, CNAB 240 (SITCS)**, código 38.363 v002, junho de 2022 (o nome do arquivo diz «v 1.8»): **novo**. (4) **Webservice XML**, 38.239 v010, janeiro de 2023: **idêntico** ao da versão 8 (mesma soma de verificação; seção 3.14), **nada novo**. O **Tradutor CNAB do Pix Automático** não é um dos quatro: já estava lido desde a versão 12 (corrigido na versão 51; seção 3.21). Como na Q250-34, este documento guarda **só o nível de desenho**: **não copia** as tabelas dos manuais.

#### 3.20.1 O CNAB 400 da Caixa

| Assunto | O que o manual diz | O que muda no ERP |
|---|---|---|
| **Registros** | **0** cabeçalho; **1** dados do título; **2** mensagens (até **6 linhas de 40 posições**, só com emissão pela Caixa e com a instrução 3 igual a 1 no registro 1); **3** e-mail e celular do pagador (aviso por e-mail e por SMS, três tipos de mensagem); **4** tipo de pagamento (parcial ou divergente) e **rateio de crédito**; **9** fecho. O retorno repete 0, 1, 4 e 9 | `CNAB400_COBRANCA_104` é o segundo driver da Caixa (R154). Mensagens livres cabem nos dados de cobrança; **e-mail e SMS do banco ficam desligados** (o aviso ao pagador é do ERP); o **rateio não entra** (Q250-19) |
| **Pré-crítica** | A Caixa devolve um arquivo de **pré-crítica** com o literal **CONFIRMACAO** (acatada), **REJ. PARCIAL** ou **REMES REJEITADA**, e uma mensagem com o número de registros ou o registro e o código do erro | A pré-crítica é um **retorno de arquivo** (R120): o ERP guarda o arquivo e marca a remessa como `acatada`, `acatada_parcialmente` ou `rejeitada` |
| **Teste e produção** | Remessa de teste com o literal **REM.TST** ou **TESTE**; o retorno de teste vem com **R.TESTE**; em produção, outro valor na remessa e **RETORNO** | Confere com a passagem irreversível do teste para a produção (R120): o literal é do driver |
| **Controle do arquivo** | NSA do arquivo com **5 posições** (a partir de 00001) mais o sequencial do registro com 6; **no 240 o NSA do cabeçalho tem 6** (versão 16) | `Janela_Sequencia_Arquivo` é **por layout**; o manual **não diz o que acontece depois de 99999** (Q250-77 c) |
| **Código do beneficiário e versão do layout** | Convênio de **7 posições**; de **000001 a 999999**, a versão do layout (posições 101 a 103 do cabeçalho) fica **em branco** (o código ocupa 6 posições, com zero na 37) ou vale **007** (o código lido em 7 posições, com zero na 31); **a partir de 1.100.000**, só **007**. **A faixa de 1.000.000 a 1.099.999 não é citada** | O driver envia **sempre 007**, com o convênio em 7 posições e zeros à esquerda (R155); Q250-76 c e Q250-77 e |
| **Nosso número e emissão** | **17 posições**: 2 de modalidade e 15 livres, **11** se a Caixa emite e **14** se o beneficiário emite; o número livre **não pode repetir**, qualquer que seja a modalidade; se a Caixa numera, vai **zero**. **Emissão** (1 Caixa, 2 cliente) e **entrega** (0 beneficiário, 1 pagador pelo correio, 2 beneficiário por agência, 3 pagador por e-mail). Emissão e entrega pela Caixa exigem **endereço do pagador** e **10 ou 12 dias úteis** entre a inclusão e o vencimento (**o manual se contradiz**) | Igual ao 240 e ao webservice (R65 e R69): o ERP **emite o próprio boleto** (nosso número iniciado em 14, Q250-37); a emissão pela Caixa fica como opção do convênio, com o prazo mínimo como dado do canal (Q250-77 d) |
| **Carteira** | 2 posições: **01** registrada, **03** caucionada, **04** descontada, **06** cessão de direitos creditórios. (No 240, 1 posição: **1** simples, **3**, **4** e **6**) | `Cad_Conta_Bancaria_Carteira` guarda o código **como o layout manda**; o driver traduz |
| **Comandos da remessa** | **14 códigos**: 01 entrada; 02 baixa; 03 e 04 abatimento; 05 vencimento; 06 uso da empresa; 07 prazo de protesto; 08 prazo de devolução; 09 outros dados; 10 outros dados **com reemissão do boleto**; 11 e 12 troca entre protesto e devolução; 13 valor nominal; 14 carteira. **Do 03 ao 09 o boleto não muda**; para mudar o boleto emitido pela Caixa, usa-se o **10**. **Campo em branco = não altera** | O mapa é **por layout** (R154). **Cuidado do driver:** no 400 a alteração deixa em **branco** o que não muda (no 240, zeros nos numéricos); o 400 **não tem sustação de protesto**: a troca de protesto para devolução (11) a substitui (leitura minha) |
| **Protesto e devolução** | Instrução 1: **01** protestar em dias corridos, **02** devolver, qualquer outro valor também devolve. Protesto de **2 a 90** dias (2 a 5 em úteis, acima de 5 em corridos); devolução de **00 a 99** corridos (00 vira 01; em branco, 5). Protesto exige o **endereço do pagador**; sem praça de protesto no CEP, o título vira devolução. (No 240: **1** protestar, **3** não protestar, **9** cancelar protesto automático; devolução de **000 a 999**) | `Dias_Protesto` e o prazo de baixa ou devolução (`Dias_Decurso_Prazo`) com **limite por layout** (99 no 400, 999 no 240 e no webservice); a validação acontece **antes** de enviar (R69) |
| **Juros** | Código dos juros: **1** valor por dia corrido, **3** percentual ao mês em dias corridos, **5** isento, **6** valor por dia útil, **8** percentual ao mês em dias úteis; com data de início (inválida ou ausente: vencimento mais 1 dia). **No 240 são três: 1 valor, 2 taxa mensal, 3 isento** (só dias corridos) | Os **números mudam por layout** e o **dia útil só existe no 400**: o driver 240 e o webservice **recusam** juros por dia útil e a tela avisa |
| **Multa** | O registro 1 traz **data** e **valor** da multa (sem código de tipo); data anterior ao vencimento vale vencimento mais 1 dia. (No 240, campos próprios no segmento R) | Multa em percentual: o driver **converte em valor** antes de enviar (leitura minha) |
| **Descontos** | **Um** desconto no 400 (o 240 tem **três**). Os códigos são os mesmos nos dois: **0** sem desconto, **1** valor fixo até a data, **2** percentual até a data, **3** e **4** valor por antecipação (dia corrido ou útil), **5** e **6** percentual por antecipação. Desconto igual ou maior que o título é desconsiderado | `Base_Desconto_Antecipacao` (versão 8) cobre os códigos 3 a 6; o driver 400 envia **só o primeiro** desconto e **a tela avisa** se o ERP tem mais (R154) |
| **Pagamento parcial ou divergente** | O campo «uso livre» do registro 1 (**1 ou em branco** não autoriza, **2** autoriza) **liga o registro 4**: tipo (**01** parcial, **02** divergente, **03** conforme o registro), quantidade de **1 a 99** e valor ou percentual **máximo e mínimo**, no **mesmo tipo** nos dois. (No 240, segmento Y-53) | Os dados de cobrança do item (seção 4.17) já têm o pagamento divergente; o driver monta o registro 4 |
| **Espécies 31, 32 (e 33 no 240)** | Cartão de crédito, boleto proposta e depósito e aporte: aceitam **valor zero** e **proíbem** desconto, abatimento, juros e multa | **Fora do ERP**: nenhum caso da Mlegate; o domínio de espécie do ERP **não** as oferece |
| **Pix no 400** | O controle de alterações do manual lista como **inclusões recentes** os códigos de Pix (PA, PB, PC, P1 a P3, canais 61 e 62 e baixa 15) e os de carteira (03, 04, 06, 14 e 99). Há o motivo **98**: «movimento inválido para título boleto Pix ou híbrido». **Não há campo de Pix na remessa** | O boleto híbrido da Caixa **nasce no webservice** (R68); o arquivo só **devolve** a liquidação (R156); Q250-77 b |
| **Conta do beneficiário e rateio** | Dígitos verificadores de agência e conta por módulo 11; só valem para o **rateio de crédito** | **Fora** (Q250-19) |

#### 3.20.2 Os números do CNAB 240 que faltavam (versão 16)

| Nota | O que li | O que muda no ERP |
|---|---|---|
| **C004, comando da remessa** | **19 códigos**: 01 entrada; 02 baixa; 04 e 05 abatimento (conceder e cancelar); 06 vencimento; 07 e 08 desconto (conceder e cancelar); 09 protestar; 10 sustar protesto e baixar; 11 sustar protesto e manter em carteira; 31 outros dados; 33 rateio de crédito; 36, 37 e 38 banco de pagadores (incluir, alterar, excluir); 40 serviços; 47 valor nominal; 48 valor ou percentual mínimo e máximo; 49 carteira. **O 31 exige** o campo de emissão com 4 ou 5 (Caixa reemite ou não reemite); **o 33 exige** o segmento Y-50; **4 e 5 só valem** com 31, 47 ou 48 | Mapa do driver `cnab_240`. **Só o 240 tem** sustação de protesto, desconto próprio e banco de pagadores (**banco de pagadores fica fora**, é produto da Caixa para emitir boletos) |
| **C044, ocorrência do retorno** | **38 códigos**: 01 impressão solicitada; 02 entrada confirmada; 03 entrada rejeitada; 04 e 05 transferência de carteira; **06 liquidação**; 07 e 08 desconto; **09 baixa**; 12 a 14 abatimento e vencimento; 19 e 20 protesto e sustação; 23 remessa a cartório; 24 retirada de cartório; **25 protestado e baixado**; 26 instrução rejeitada; 27 pedido de alteração de outros dados confirmado; **28 débito de tarifas e custas**; 30 alteração rejeitada; 35 a 41 banco de pagadores; **44 estorno de baixa ou liquidação**; 45 alteração de dados (feita pelo usuário no sistema on-line da Caixa); **46 liquidação on-line**; **47 estorno de liquidação on-line**; **51, 52 e 53 DDA**; 61 a 63 alteração de valor nominal, de mínimo e máximo e de carteira | Mapa do driver `cnab_240` (seção 3.20.4). O **45** é alteração feita **fora do ERP** (informativo, com alerta) |
| **Liquidação e baixa (C047-C)** | Canais de liquidação **02** lotérica, **03** agências, **04** compensação eletrônica, **05** compensação convencional, **06** Internet Banking, **07** correspondente, **08** cartório, **61 Pix Caixa**, **62 Pix de outros bancos**; baixas **09** comandada pelo banco, **10** pelo cliente por arquivo, **11** pelo cliente on-line, **12** decurso de prazo (cliente), **13** decurso de prazo (banco), **14** protestado, **15** comandada pelo banco por **pagamento por QR Code**. Forma de liquidação (quando o canal é 02, 03 ou 08): dinheiro, cheque, débito em conta, cartão de crédito. **No 400**, os canais são os mesmos **sem o 05** e as baixas **sem 12, 13 e 14** | `Codigo_Canal_Pagamento` e `Codigo_Forma_Pagamento` (versão 56) guardam o código bruto; o significado vai no mapa (R156) |
| **Tarifas e custas (C047-B)** | **24 códigos** (01 a 21, 31, 42 e 45): extrato de posição, título vencido, sustação, protesto, outras instruções e ocorrências, envio de duplicata, custas de protesto, de sustação, de cartório distribuidor e de edital, **redisponibilização de arquivo**, registro cobrado na baixa, reapresentação, banco de pagadores, fax, aviso por e-mail, emissão de boleto (pré-impresso matricial, A4, padrão Caixa e carnê), aviso de vencido, alteração cadastral sem aviso e 2ª via | Cada um é uma linha do mapa com `lancar_tarifa`; o total se confere no extrato (R104) |
| **Juros e desconto** | Juros: **1** valor, **2** taxa mensal, **3** isento. Desconto: os mesmos **0 a 6** do 400, **até três** | Ver 3.20.1 |
| **Emissão e carteira** | Emissão: **1** Caixa emite, **2** beneficiário emite, **4** Caixa reemite, **5** Caixa não reemite. Carteira: **1** simples, **3** caucionada, **4** descontada, **6** cessão. Tipo de documento fixo **2** (escritural) | O ERP usa **2** (beneficiário emite) por padrão |

#### 3.20.3 O retorno da Caixa e os campos que já existem

O retorno de cada título traz **até cinco ocorrências**, a **data da ocorrência**, os **valores** (principal, juros, multa, desconto, abatimento e IOF), a **data do crédito**, o **canal** e a **forma** de liquidação, a **agência cobradora** e, no 400, o **float negociado** (de 1 a 99 dias, contado da liquidação) e a **data do débito da tarifa**. **Quase tudo já tem campo** em `Mov_Retorno_Bancario_Item` (R156). Dois pontos **não têm**: o **float negociado** e a **data do débito da tarifa** (leitura minha: **não precisam de campo**, porque a data do crédito já vem pronta e a tarifa se confere no extrato, R104; Q250-77 f).

#### 3.20.4 Proposta de tradução do mapa de ocorrências da Caixa (para você aprovar; a carga não foi feita)

| Ocorrência do banco | 240 | 400 | Ação do ERP (`Acao_Erp`) | Motivo da baixa (`Motivo_Baixa`) |
|---|---|---|---|---|
| Entrada confirmada | 02 | 01 | `confirmar_registro` | |
| Entrada ou instrução rejeitada | 03, 26, 30 | 99 (motivo nas posições 80 a 82) | `rejeitar` (o texto do motivo vai para `Motivo_Rejeicao`) | |
| Confirmação de alteração (abatimento, vencimento, desconto, protesto, outros dados, valor nominal, carteira) | 07, 08, 12, 13, 14, 19, 20, 27, 61, 62, 63 | 03 a 12, 14 | `confirmar_registro` | |
| **Liquidação** (inclusive on-line) | 06, 46 | 21, 35 | `baixar_titulo` | `pagamento` |
| Liquidação em cartório | 06 com canal 08 | 22 | `baixar_titulo` | `pagamento_em_cartorio` |
| Baixa pedida pelo ERP | 09 com baixa 10 ou 11 | 02 | `encerrar_sem_pagamento` | `cancelamento_pelo_beneficiario` |
| Baixa pelo banco | 09 com baixa 09 | 02 ou 23 com baixa 009 | `encerrar_sem_pagamento` | `baixa_pelo_banco` |
| Baixa por decurso de prazo (devolução) | 09 com baixa 12 ou 13 | 23 | `encerrar_sem_pagamento` | `decurso_de_prazo` |
| Protestado e baixado | 25 (e 09 com baixa 14) | 25 | `encerrar_sem_pagamento` | `baixa_por_protesto` |
| **Baixa por pagamento por QR Code** | 09 com baixa 15 | baixa 15 (com 02, 21, 22, 23 ou 25) | **`alertar`** até a Caixa responder (Q250-77 a) | **não baixa** |
| Remessa e retirada de cartório, sustação | 23, 24 | 26, 27, 28, 29 | `informativo` (muda a situação da cobrança) | |
| Débito de tarifas e custas | 28 | 31, 32, 34 | `lancar_tarifa` | |
| Estorno de baixa ou de liquidação | 44, 47 | 33, 36 | `estornar_baixa` | |
| DDA (reconhecido, não reconhecido, recusado, pagador DDA) | 51, 52, 53 (e A4 nos motivos) | 51, 52, 53, A4 | `informativo` | |
| Pix (registrado com QR Code, sem QR Code, com QR Code e código de barras; payload alterado) | P1, P2, P3, PC (motivos) | P1, P2, P3, PC | `informativo` (**PC: `alertar`**) | |
| Transferência de carteira | 04, 05 | 37, 38 | `informativo` | |
| Alteração feita no sistema on-line da Caixa | 45 | 30 | `informativo` com alerta | |
| Banco de pagadores | 35 a 41 | | `informativo` (**fora do ERP**) | |
| Qualquer **código sem linha** | | | `alertar` (R10) | |

O ERP **só baixa por pagamento** (R107). Por isso a **baixa 15** (baixa pelo banco por pagamento por QR Code) **não baixa o título** até a Caixa dizer se, no boleto híbrido pago por Pix, ela vem **com** uma liquidação (canal 61 ou 62) ou **no lugar** dela (Q250-77 a).

#### 3.20.5 A contribuição sindical urbana (GRCSU)

O leiaute é do **beneficiário Entidade Sindical**: ela registra as **guias** da contribuição sindical urbana na Caixa e recebe as liquidações pelo retorno. O fluxo é um arquivo CNAB 240 (**um lote por título**), transmitido até as **18h** (depois, processa no dia seguinte), ou o **Portal da Entidade**: envio com **pré-crítica em até 15 minutos**, retorno do banco de guias em **D+1**, mais um **banco de contribuintes** (envio e baixa de lista) e um **log** com os códigos de erro. A **remessa de número menor que a última processada é rejeitada**, e o retorno fica **15 dias úteis** para captura (a redisponibilização tem tarifa). O webservice **recusa** título de beneficiário da contribuição sindical com protesto (erro 0081). **Para a Mlegate:** se ela é **contribuinte**, a guia é um **boleto a pagar** (Contas a Pagar, motor de pagamento de boleto) e o leiaute **não se aplica**; só se aplicaria se ela fosse a **entidade sindical**. **Fora do motor.** Em 25/11/2026 você respondeu que a **Mlegate não é entidade sindical** (D-N709, **R157**): a Q250-76 (b) está **respondida**.


### 3.21 O Tradutor CNAB 150/750 do Pix Automático da Caixa, relido (versão 51)

Você mandou o `Manual-Tradutor-CNAB.pdf` (16 páginas, PDF de 28/09/2026). **A soma de verificação é a mesma** do arquivo do pacote de 19/11/2026 (pasta `Documentacao-Bancos/caixa/pix-automatico-cnab`), **lido na versão 12** (seção 3.18.3): **não é arquivo novo**, e as frases das versões 16 e 50 que o davam como faltando **estavam erradas**. **Reli o manual inteiro.** O «150/750» do título é só o nome: **o manual traz só o CNAB 150**; o leiaute do CNAB 750 **não está nele** (Q250-32). Como na Q250-34, este documento guarda **só o nível de desenho**: **não copia** as tabelas do manual.

#### 3.21.1 O que o manual diz

| Ponto | O que o manual diz | Efeito no desenho |
|---|---|---|
| **Escopo** | Só a **Jornada 1** (a notificação vai ao app do banco do pagador; é preciso ter banco, agência e conta do pagador). Registros **A** (cabeçalho), **E** (SOLICREC, REC e COBR), **F** (retorno) e **Z** (rodapé), de **150 posições** | As jornadas 2 a 4 só existem pela **API** (seção 3.14) |
| **Troca de arquivos** | Por **VAN**; o manual lembra que há também a **API**. Não cita Internet Banking nem conexão direta | Meio do canal `cnab_150`: VAN (Q250-56 b e Q250-78 f) |
| **Fluxo** | Fixo: (1) SOLICREC, (2) retorno com o **ID da recorrência**, (3) autorização ativa do pagador, (4) COBR, (5) retorno. **Cobrança só com ID ativo** | Já em R110 |
| **Cabeçalho** | Convênio de **20 posições** (atribuído pela Caixa); **NSA de 6 posições**, com **uma sequência do recebedor e outra da Caixa**, e remessa com NSA já processado é **rejeitada**; versão do layout **«04»** e serviço «PIX AUTOMATICO»; **conta compromisso** em dois modelos (**SIDEC**, antigo, e **NSGD**, novo) | `Janela_Sequencia_Arquivo`; a conta segue o modelo da conta do convênio |
| **Ambiente** | Os dois campos de ambiente aceitam **só «P» (produção)**, e o manual diz que **não existe a possibilidade de enviar arquivo de teste** | **Corrige a versão 12**, que escreveu que o manual citava arquivo de teste (R158 c) |
| **Registro E** | Identificação do cliente (25 posições), agência e conta do pagador (dois modelos de conta), vencimento, valor (15 posições, 2 decimais), moeda «03», CPF ou CNPJ, **número do agendamento do cliente** (6 posições, nunca zero, crescente; no cancelamento repete o da inclusão) e **código do movimento** (0 emissão, 1 cancelamento) | O número vem do contador do motor para o canal (como o número do documento da empresa, R110) |
| **Recorrência (texto)** | Periodicidade (anual, mensal, trimestral, semestral, semanal), prazo determinado ou indeterminado, datas inicial e final, valor fixo ou variável, valor mínimo do recebedor (sim ou não), **política de retentativa** (`NAO_PERMITE` ou `PERMITE_3R_7D`), expiração da solicitação até **30 dias** (padrão 30, regra do BC) e ID da recorrência para cancelar ou alterar | Os campos já existem em `Mov_Pix_Recorrencia` e `Mov_Pix_Recorrencia_Agendamento` (`Periodicidade`, `Politica_Retentativa`, `Data_Inicio`, `Data_Fim`, `Valor_Fixo`, `Valor_Minimo_Recebedor`, `Id_Solicitacao`); **sem campo novo** |
| **COBR** | O **ID REC** vai nas posições 101 a 129; as posições 70 a 100 ficam **em branco** na remessa; o **TXID** só aparece **no retorno** (posições 70 a 100) | `Txid` guardado do retorno |
| **Retorno** | Código de **2 posições** de uma lista de cerca de **110 códigos herdada do débito automático** (00 efetuado, 05 insuficiência de fundos, 54 agendamento já efetivado, 86 agendamento não encontrado, **95 vencimento com menos de 3 dias úteis**, 99 cancelado, AA, AB, BD, DP, F2, F3, F4, FP, entre outros) | Seção 3.21.3 (proposta de tradução) |

#### 3.21.2 O que o manual não fecha

1. **As posições da recorrência.** A tabela do leiaute «SOLICREC e REC» (3.3) só traz **campos do débito automático** (agência, conta, vencimento, valor, moeda, CPF ou CNPJ, número do agendamento, código do movimento 0, 1 ou 5). **Periodicidade, prazo, datas, tipo de valor, valor mínimo, retentativa, expiração e ID da solicitação**, descritos no texto (seção 2.2.4), **não têm posição**; e a mesma tabela serve ao SOLICREC e ao REC, sem dizer como o arquivo os distingue. **Sem isso o driver não monta a remessa.**
2. **O TXID e a nova tentativa.** O texto fala em ocorrência **01 emissão, 02 cancelamento e 03 nova tentativa**, com TXID; o leiaute só tem o **código do movimento 0 ou 1** e **deixa em branco** o lugar do TXID na remessa. **Não há como pedir nova tentativa**, e o cancelamento parece ser pelo **número do agendamento**.
3. **Os códigos do retorno.** A lista é do **débito automático**: **não há** código próprio para recorrência recusada pelo pagador, recorrência cancelada pelo pagador, valor acima do limite ou retentativa esgotada (só **AA**, **AB** e **78** cobrem parte). O **99** não separa quem cancelou (Q250-49 e).
4. **Sinais de rascunho.** O número do CPF ou CNPJ ocupa as posições **71 a 129** com formato **X(14)**; há **deslocamentos que não batem** (de 43 até 42); a numeração das notas pula (4, 11, 12, 15, 20 e 21) e a nota 3 fala de data apontando o campo do NSA. **Vale pedir a versão oficial e atual.**
5. **Prazo.** O código **95** exige vencimento a **3 dias úteis ou mais**; a regra do arranjo para a cobrança do Pix Automático é de **2 a 10 dias** antes (seção 3.4). O driver respeita o **maior** (R158 f).

#### 3.21.3 Proposta de tradução dos códigos do retorno do COBR (não carregada)

**Proposta, não carga:** a carga do mapa de ocorrências da Caixa só entra depois da sua aprovação (Q250-76 d) e de um «consolidar».

| Código no retorno do COBR | O que o manual diz | Acao_Erp proposta | Observação |
|---|---|---|---|
| **00** | Débito efetuado | `baixar_titulo` | Motivo da baixa: **pagamento** (R107) |
| **DP** | Débito de valor parcial | `alertar` | Não baixa; o usuário decide |
| **05, C1** | Insuficiência de fundos | `reapresentar` se a política permite retentativa; senão `alertar` | A retentativa segue a política da recorrência |
| **95, F2, F3, FP, F4** | Vencimento fora do prazo (remessa, cadastro ou validade da autorização) | `rejeitar` | Corrigir a data e reenviar |
| **54** | Agendamento já efetivado | `informativo` | Evita baixa em duplicidade |
| **86** | Agendamento não encontrado | `alertar` | Cancelamento de agendamento que o banco não achou |
| **78, AA, AB, L1** | Autorização inexistente, rejeitada, bloqueada, cancelada, pendente ou com prazo expirado | `rejeitar` e `alertar` | Recorrência não ativa: o ID REC não serve |
| **99** | Cancelado conforme solicitação da empresa ou do cliente | `encerrar_sem_pagamento` | **Não separa** quem pediu (Q250-49 e) |
| **BD** | Inclusão efetuada com sucesso | `confirmar_registro` | Só acatamento |
| **01 a 04, 06 a 49 e demais** | Erro de leiaute, de cadastro ou de valor | `rejeitar` | O código vai para `Motivo_Rejeicao` |


# 4. O desenho

## 4.1 As camadas

| Camada | O que faz | Onde fica |
|---|---|---|
| **Tesouraria** (módulo) | Gera remessa, itens e aprova; não conhece banco | Entidades que já existem (documento 09) |
| **Canal da conta** | Diz, por conta, produto e ambiente, **qual driver** usar e com qual credencial | `Cad_Conta_Bancaria_Canal` |
| **Driver** | Monta o arquivo ou a chamada no formato do banco, lê o retorno e aplica as regras de prazo | `Cad_Banco_Driver` e `Cad_Banco_Driver_Capacidade` (o código do plugin é programa, não dado) |
| **Mensagem** | Registra, com idempotência, tudo que sai e volta | `Mov_Banco_Mensagem` |
| **Tradução** | Converte o código do banco em ocorrência padrão e em ação | `Cad_Banco_Ocorrencia_Mapa` |
| **Retorno** | Cria o retorno, os itens, a baixa e o tratamento | `Mov_Retorno_Bancario` e `_Item` (já existem) |


## 4.2 `Cad_Banco_Driver` (com vigência, 11 campos): O driver: um canal de um banco (ou de um agregador)

Espelha o `Cad_Dfe_Driver` (o registro de plugins dos documentos fiscais): cada combinação de **banco e canal** é um plugin com versão e vigência. Trocar a versão do layout ou da API é uma nova versão do registro, não uma alteração de código dos módulos.

| Campo | Regra |
|---|---|
| `ID_Banco_Driver` e `ID_Banco_Driver_Versao` | Identidade e chave da versão (2 campos) |
| `Codigo` | Código único do plugin (ex.: CNAB240_COBRANCA_033, API_COBRANCA_001, AGREGADOR_X); campo de identidade |
| `Nome` | Nome para tela e log |
| `ID_Instituicao_Financeira` (opcional) | O banco a que o plugin pertence; vazio no agregador, que atende vários bancos |
| `Tipo_Canal` | {cnab_150, cnab_240, cnab_400, cnab_500, cnab_750, api_rest, api_soap, open_finance, agregador}: `api_soap` (versão 8) é o webservice SOAP/XML da cobrança da Caixa, com envelope XML no lugar do JSON (R62); `cnab_500` (versão 11) é o **PAGFOR** do Bradesco, de 500 posições, que leva o Pix no cabeçalho (R101); `cnab_150` (versão 12) é o CNAB de **150 posições** do Pix Automático da Caixa, trocado por VAN (R110) |
| `Versao_Layout` (opcional) | A versão do manual ou da API que o plugin implementa (ex.: "Febraban 10.11", "API 2.10.0"); texto livre, porque cada banco numera de um jeito |
| `Versao_Driver` | Versão do plugin |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |


## 4.3 `Cad_Banco_Driver_Capacidade` (26 campos): A matriz de capacidades: o que cada driver faz

Cada banco oferece um conjunto diferente de produtos e de formas de retorno (seção 3.8). Em vez de código com "se for o banco X", o ERP lê esta matriz e **mostra ou esconde** a operação (por exemplo, "baixar título" só aparece se o driver da conta tem o produto cobrança).

| Campo | Regra |
|---|---|
| `ID_Banco_Driver_Capacidade` | Identificador |
| `ID_Banco_Driver` | O driver |
| `Produto` | {cobranca_boleto, boleto_com_pix, cobranca_pix, pagamento, tributo, pix_pagamento, extrato, posicao_cobranca, dda, pix_automatico, validacao_conta, fgts_saldo_rescisorio} |
| `Retorno_Por` | {arquivo, webhook, consulta, webhook_e_consulta}: como o resultado volta |
| `Ambiente_Teste` | {sim, nao, parcial}: o Itaú tem sandbox no portal (sem certificado, com token de 5 minutos) e a emissão do boleto tem uma etapa `simulacao` que só valida; o Santander tem fontes que divergem (seção 3.5) |
| `Limite_Itens_Por_Mensagem` (opcional) | Teto de itens por chamada ou lote (a Senior cita 100 pagamentos por chamada de Pix; o extrato do Bradesco devolve no máximo 5.000 transações por consulta; o PagBB do BB aceita 500 lançamentos por lote, o retorno do BB por API 10.000 boletos por chamada e o extrato do BB 120 registros por página, no mínimo 30) |
| `Janela_Maxima_Consulta_Dias` (opcional) | Versão 7: o maior período que o banco aceita **numa só consulta** (o extrato do BB: 31 dias; o do Bradesco: 1 ano). O driver divide períodos maiores. É diferente de `Dias_Retroativos_Consulta`, que diz até onde dá para voltar |
| `Liberacao_Do_Lote` (opcional) | Versão 7: {pelo_erp_por_api, pelo_erp_por_arquivo, no_portal_do_banco, nao_exige}: quem dá a **liberação** que o banco pede depois de receber o lote. No PagBB do BB é o próprio cliente, por API, e a liberação não se desfaz (R58); no Itaú e no Bradesco a aprovação pós-autorizada é feita no portal do banco (`aguardando_aprovacao_no_banco`) |
| `Horario_Abertura` (opcional) | Versão 6: hora em que o banco começa a aceitar o produto no dia (a TED do Bradesco abre às 06h30 e fecha às 17h, só em dia útil, R47) |
| `Horario_Corte` (opcional) | Hora limite do dia para o banco processar no mesmo dia |
| `Operacoes_Da_Linha` (opcional) | Versão 8: {todas, registro, alteracao_baixa_consulta}: quais operações do produto esta linha cobre, quando o banco dá **janelas diferentes por operação**. Na cobrança por webservice da Caixa o registro vale 24 horas e a alteração, a baixa e a consulta têm horário comercial; o driver cadastra **duas linhas** do mesmo produto. Vazio = todas (R64) |
| `Horario_Corte_Fim_De_Semana` (opcional) | Versão 8: a hora de fechamento aos sábados, domingos e feriados, quando difere da dos dias úteis (Caixa: 20h, contra 22h nos dias úteis; a abertura é às 8h nos dois casos) (R64) |
| `Periodicidade_Retorno_Minutos` (opcional) | Versão 8: de quanto em quanto tempo o banco publica o retorno **em lote** quando há retorno "online": o do CNAB da Caixa sai a cada 15 minutos, além do consolidado do dia. Define a frequência da consulta do ERP e o que o painel chama de atraso do retorno (R24 e R67) |
| `Intervalo_Minimo_Entre_Chamadas_Segundos` (opcional) | Versão 8: o intervalo mínimo que o driver deixa entre duas chamadas ao banco. O manual do Pix Automático da Caixa **proíbe rajada** de chamadas e a listagem da base sem consentimento do cliente, **sem dar o limite em número**; o valor é do canal e fica configurável, e o driver nunca dispara os itens de uma remessa em paralelo sem espaçamento (R72) |
| `Indisponivel_De` (opcional) | Versão 6: início da janela diária em que a API **sai do ar** (a cobrança e o boleto híbrido do Bradesco: 00h00) |
| `Indisponivel_Ate` (opcional) | Versão 6: fim dessa janela (03h00 no Bradesco). Dentro dela o driver não envia nem consulta e a fila do ERP espera (R40) |
| `Dias_Maximos_Agendamento` (opcional) | Até quantos dias à frente o banco aceita agendar (a MUFG cita 30 dias corridos; no Pix Automático, 10 dias corridos antes da data, versão 9) |
| `Dias_Minimos_Antecedencia_Agendamento` (opcional) | Versão 9: o mínimo de dias corridos **antes** da data em que o banco aceita receber a instrução de cobrança (Pix Automático: 2; o máximo, 10, fica em `Dias_Maximos_Agendamento`). Fora da faixa o banco rejeita (R79) |
| `Horario_Limite_Cancelamento_Recebedor` (opcional) | Versão 9: a hora limite, no **dia anterior** à liquidação, para o recebedor cancelar uma cobrança agendada (Pix Automático da Caixa: 22h; o pagador cancela pelo app dele até 23h59 e o ERP só recebe o aviso) (R81) |
| `Confirmacao_Apos_Consulta` (opcional) | Versão 10: {sim, nao}: se o produto de pagamento tem **duas etapas**, uma que **consulta e valida** (e devolve os valores atualizados) e outra que **confirma** o pagamento. É assim no Santander (todos os produtos de pagamento) e no tributo e na conta de consumo do Bradesco (`tipoRegistro` 0 e 1). `sim` faz o ERP guardar o valor da consulta, conferir com o título e só então confirmar (R86 e R87). Vazio = uma etapa só |
| `Janela_Sequencia_Arquivo` (opcional) | Versão 11 (Bradesco, cobrança em CNAB 400): quantos números **acima** do último o banco aceita no número sequencial da remessa (**10**). Número **menor** que o último **rejeita o arquivo inteiro**; até 10 acima o banco aceita, e os números pulados podem ser usados no mesmo dia. O ERP numera em sequência por canal e nunca reaproveita número (R96) |
| `Cancelamento_Pagamento_Por` (opcional) | Versão 11: {arquivo, api, portal, nao_ha}: por onde o ERP **cancela ou altera** um pagamento já enviado. No Multipag do Bradesco é por **arquivo** (exclusão, alteração de valor e de data, bloqueio e liberação, `pelo_erp_por_arquivo` em `Liberacao_Do_Lote`); no Santander a API não traz cancelamento (R97) |
| `Dias_Retroativos_Consulta` (opcional) | Até quantos dias para trás o banco deixa consultar (o Itaú: 2 anos nas consultas de Pix); define até onde dá para recuperar um webhook ou um arquivo perdido (R24). Bradesco: liquidados 60 dias a partir do pagamento; extrato até 10 anos (1 ano por consulta, por desempenho); pagamento de tributo 5 anos. BB: extrato até 5 anos; consulta de baixa operacional até 5 dias depois do pagamento (R56) |
| `Nosso_Numero_Gerado_Por` (opcional) | {banco, empresa}: só nos produtos de cobrança. Onde a empresa numera o título (o Itaú, na carteira 109), o ERP gera o nosso número em sequência por conta e carteira (R25). No BB também é a empresa que numera (20 posições, sequência por convênio; R54) |
| `Validade_Token_Minutos` (opcional) | Quanto tempo vale o token que o banco emite (o Bradesco: 60 minutos; o sandbox do Itaú: 5). O ERP guarda o token e o reutiliza até perto do fim; pedir token a cada chamada pode bloquear a credencial no Bradesco (R39) |
| `Observacao` (opcional) | Particularidade do banco que não cabe em campo |


## 4.4 `Cad_Conta_Bancaria_Canal` (com vigência, 26 campos): O canal da conta: credencial, ambiente e retorno

Uma conta pode usar canais diferentes por produto (cobrança por API e pagamento por CNAB, por exemplo) e ambientes diferentes (homologação e produção). Segue o padrão do `Cad_Autoridade_Fiscal_Credencial`: **o ERP guarda só a referência ao cofre**, nunca o segredo.

| Campo | Regra |
|---|---|
| `ID_Conta_Bancaria_Canal` e `ID_Conta_Bancaria_Canal_Versao` | Identidade e chave da versão (2 campos) |
| `ID_Conta_Bancaria` | A conta (`Cad_Conta_Bancaria`) |
| `ID_Banco_Driver` | O plugin usado |
| `Produto` | {cobranca_boleto, boleto_com_pix, cobranca_pix, pagamento, tributo, pix_pagamento, extrato, posicao_cobranca, dda, pix_automatico, validacao_conta, fgts_saldo_rescisorio} |
| `Ambiente` | {homologacao, sandbox, producao}: `sandbox` (versão 10) existe porque o Santander lista **três** ambientes na API de pagamentos (sandbox, homologação e produção); o Itaú também tem sandbox (R6) |
| `Tipo_Autenticacao` | {nenhuma, oauth_client_credentials, oauth_mtls, jwt_bearer, oauth_senha_internet_banking, consentimento_open_finance, hash_na_mensagem}: os sete modos vistos nas fontes (seção 3.5); `nenhuma` é o CNAB por arquivo; `hash_na_mensagem` (versão 8) é o da cobrança da Caixa, em que o ERP calcula um hash SHA-256 que vai dentro do XML e **não há segredo nem token** (R63) |
| `ID_Certificado` (opcional) | Certificado (`Cad_Certificado_Digital`) quando o banco exige mTLS. O Itaú pede, no portal oficial, um **certificado dinâmico** ativo para todas as APIs e um certificado mTLS no webhook de Pix (uma fonte secundária diz que o de NF-e não serve); o Santander aceita o A1 da NF-e; o Inter gera o certificado junto com a credencial |
| `Client_Id` (opcional) | Identificador público da aplicação no banco |
| `Referencia_Cofre_Segredo` (opcional) | Onde está o segredo (client secret, senha); o ERP não o grava |
| `Escopos` (opcional) | Escopos pedidos ao banco (o BB recusa o token se o escopo tiver API não habilitada) |
| `Url_Base_Api` (opcional) | Endereço base da API no ambiente do canal. O Itaú usa endereços diferentes para boleto, Pix e Pix Automático e já avisou que os do Pix mudam; por isso o endereço é dado do canal, não do código |
| `Url_Token_Autenticacao` (opcional) | Endereço de quem emite o token do banco (o Itaú usa um endereço por produto, por exemplo emissão de boleto e SISPAG, e outro, do portal, no sandbox). O webhook que o banco chama no ERP fica na entidade da seção 4.16 |
| `Codigo_Convenio` (opcional) | Convênio do canal; vazio = vale o `Convenio_Cobranca` da conta **D-N655:** com carteiras cadastradas (`Cad_Conta_Bancaria_Carteira`), vale a da carteira do título; este campo serve só à conta que não cadastrou carteira. |
| `Data_Expiracao_Credencial` (opcional) | Vencimento da credencial ou do certificado (o do Inter vale 1 ano); alimenta o aviso |
| `Dias_Aviso_Vencimento` (opcional) | Quantos dias antes avisar (mesmo padrão de `Cad_Certificado_Digital`) |
| `Referencia_Cofre_Chave_Aplicacao` (opcional) | Versão 7: onde está a **chave da aplicação** que o BB exige em toda chamada (`gw-dev-app-key`, **na URL**; R53). Não é o segredo do token, mas identifica a aplicação e **não pode aparecer em log**; o ERP só guarda a referência ao cofre. Versão 8: na Caixa é o `apikey` do Pix Automático, que vai em **cabeçalho** de toda chamada, ao lado do token (R71) |
| `Codigo_Variacao_Carteira` (opcional) | Versão 7: a variação da carteira de cobrança (BB: obrigatória no registro, na consulta e no retorno por API; vazio = vale a da conta, que **não tem** esse campo). Convênio e carteira já existem (`Codigo_Convenio` e `Carteira_Cobranca`) **D-N655:** com carteiras cadastradas (`Cad_Conta_Bancaria_Carteira`), vale a da carteira do título; este campo serve só à conta que não cadastrou carteira. |
| `Modalidade_Cobranca` (opcional) | Versão 7: a modalidade do convênio no BB: {simples_com_registro, simples_sem_registro, vinculada, descontada, financiada_vendor} (códigos 1, 2, 4, 6 e 8 do BB; o registro pela API só aceita simples e vinculada). Define quais comandos o banco aceita no convênio **D-N655:** com carteiras cadastradas (`Cad_Conta_Bancaria_Carteira`), vale a da carteira do título; este campo serve só à conta que não cadastrou carteira. |
| `Identificacao_Cliente_Http` (opcional) | Versão 8: o texto que o ERP envia no cabeçalho `User-Agent`. O manual do Pix Automático da Caixa avisa que um `User-Agent` genérico pode ser tratado como robô e bloqueado; o ERP envia um nome próprio e fixo, por canal (R72) |
| `Data_Validacao_Boleto_Impresso` (opcional) | Versão 9: a data em que o banco validou as amostras do boleto que o **ERP imprime** neste convênio (Caixa: de 10 a 20 amostras entregues à agência centralizadora, R74). **Vazio = o ERP não gera o PDF do boleto desse banco para o convênio.** Não vale para o boleto que o próprio banco emite |
| `Padrao_Nome_Arquivo` (opcional) | Versão 11: o padrão do nome do arquivo que o banco exige (Bradesco: cobrança `CBDDMM??.REM`, PAGFOR `PGDDMMX.REM`; no teste a extensão é `TST` e o retorno vem como `RST`). No mesmo dia **não** se envia dois arquivos com o mesmo nome (R95) |
| `Id_Workspace_Banco` (opcional) | Versão 10 (Santander): o identificador (UUID) do **workspace** no banco, que vai na **URL de toda chamada** de pagamento e de DDA. O workspace reúne a conta de débito principal, as adicionais e as chaves de cada produto (boleto, conta de consumo e tributo, Pix, TED, tributo por campo, DDA); é dado do canal, não da conta (R84) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |


## 4.5 `Mov_Banco_Mensagem` (17 campos): A mensagem: o registro de tudo que vai e volta do banco

É a trilha de integração, no padrão de `Mov_Dfe_Transmissao` e `Mov_Dfe_Tarefa`: toda chamada de API, todo arquivo enviado ou recebido e todo webhook viram uma linha. É ela que dá **idempotência** (não enviar duas vezes), **nova tentativa** e **prova** do que o banco respondeu.

| Campo | Regra |
|---|---|
| `ID_Banco_Mensagem` | Identificador |
| `ID_Conta_Bancaria_Canal` | O canal usado |
| `Direcao` | {envio, retorno} |
| `Tipo_Mensagem` | {remessa, retorno_arquivo, registro_titulo, simulacao_titulo, instrucao_titulo, consulta, webhook, pagamento, extrato, dda} |
| `Chave_Idempotencia` | Código único por intenção (ex.: remessa + item + comando); o mesmo envio repetido não gera segunda linha efetiva. Onde o banco tem cabeçalho de idempotência (o `idempotency-key` do SISPAG do Itaú), é este valor |
| `Id_Correlacao_Banco` (opcional) | O identificador que o banco devolve ou exige. O Itaú exige o `x-itau-correlationID` em toda chamada e quem o gera é o ERP; o Pix usa `txid` e `E2eid` |
| `ID_Remessa` (opcional) | A remessa de origem, quando houver |
| `ID_Retorno` (opcional) | O retorno gerado, quando houver |
| `Status` | {pendente, enviada, aceita, rejeitada, erro_transiente, erro_definitivo, duplicada} |
| `Tentativa` | Número da tentativa |
| `Proxima_Tentativa` (opcional) | Quando tentar de novo (só `erro_transiente`) |
| `Codigo_Retorno` e `Descricao_Retorno` (opcionais) | Código HTTP ou do banco e o texto (2 campos) |
| `Data_Hora_Envio` | Quando saiu (ou quando chegou, no retorno) |
| `Data_Hora_Resposta` (opcional) | Quando o banco respondeu |
| `ID_Documento_Corpo_Envio` e `ID_Documento_Corpo_Retorno` (opcionais) | O corpo enviado e o recebido, guardados como documento (`Cad_Documento`, o mesmo destino que `Mov_Dfe_Transmissao` usa para o XML), para auditoria (2 campos) |


## 4.6 `Mov_Remessa_Bancaria_Evento` (7 campos): O histórico de situação da remessa

A remessa hoje não tem situação. Cada mudança vira uma linha, e o campo `Status` da remessa (seção 4.12) guarda só o valor atual.

| Campo | Regra |
|---|---|
| `ID_Remessa_Evento` | Identificador |
| `ID_Remessa` | A remessa |
| `Status` | {gerada, aguardando_envio, enviada, recebida_pelo_banco, aguardando_aprovacao_no_banco, aguardando_liberacao, parcialmente_processada, processada, rejeitada, cancelada}: `aguardando_liberacao` (versão 7) é a espera pela **liberação que o próprio ERP dá por API** (PagBB do BB, R58), diferente de `aguardando_aprovacao_no_banco` |
| `Data_Hora_Evento` | Quando mudou |
| `ID_Participante_Responsavel` (opcional) | Quem causou a mudança (vazio quando foi o retorno do banco) |
| `ID_Banco_Mensagem` (opcional) | A mensagem que causou a mudança |
| `Observacao` (opcional) | Texto livre |


## 4.7 `Cad_Banco_Ocorrencia_Mapa` (com vigência, 13 campos): O mapa de ocorrências: o código do banco vira ação do ERP

O mesmo código tem significado diferente por banco e por versão (o código `BD` é «inclusão efetuada com sucesso» no Bradesco e na Caixa e «pagamento agendado» no SISPAG do Itaú; nos três, o pagamento foi **aceito e ainda não foi pago**, e o ERP não o baixa). O mapa traduz o código que o banco mandou para a **ocorrência padrão** do ERP (`tipo_ocorrencia_retorno_bancario`) e diz o que o ERP faz.

| Campo | Regra |
|---|---|
| `ID_Banco_Ocorrencia_Mapa` e `ID_Banco_Ocorrencia_Mapa_Versao` | Identidade e chave da versão (2 campos) |
| `ID_Banco_Driver` | O driver cujo código está sendo traduzido |
| `Tipo_Mensagem` | {retorno_cobranca, retorno_pagamento, webhook} |
| `Codigo_Banco` | O código como o banco manda (texto até 30; pode ser alfanumérico, como `BD`, `ZI`, `5A`, ou uma palavra, como `BAIXA_EFETIVA` e `BAIXA_OPERACIONAL` no webhook do Itaú) |
| `Descricao_Banco` | O texto do manual do banco |
| `ID_Codigo_Ocorrencia` | A ocorrência padrão do ERP (`Cad_Classe_Sistema`, domínio `tipo_ocorrencia_retorno_bancario`) |
| `Acao_Erp` | {baixar_titulo, confirmar_registro, rejeitar, informativo, lancar_tarifa, reapresentar, alertar, estornar_baixa, encerrar_sem_pagamento}: `estornar_baixa` (versão 7) desfaz uma baixa já feita, como o código 10 do webhook do BB, o cancelamento da baixa operacional (R56); `encerrar_sem_pagamento` (versão 12) encerra a cobrança **sem pagar** o título: cancelamento, decurso de prazo, baixa pelo banco, protesto ou transferência para desconto. O título continua em aberto e abre tratamento (R107) |
| `Motivo_Baixa` (opcional) | Versão 12: o **motivo** da baixa, quando a ocorrência é de baixa: {pagamento, pagamento_em_cartorio, cancelamento_pelo_beneficiario, cancelamento_pelo_pagador, decurso_de_prazo, baixa_pelo_banco, baixa_por_protesto, transferencia_para_desconto, outro} (domínio `motivo_baixa_titulo_bancario`). Só `pagamento` e `pagamento_em_cartorio` permitem `baixar_titulo`; os demais usam `encerrar_sem_pagamento` (R107) |
| `Codigo_Complementar_Banco` (opcional) | Versão 12: o código que **complementa** a ocorrência e muda o seu significado, como o banco manda (texto até 30). No Itaú é a **agência cobradora** do retorno de cobrança: 7744 (pedido de baixa do beneficiário), 7788 (baixa automática) e 7777 (baixa pelo banco). A linha do mapa passa a ser a **dupla** código e complemento (R109) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |


## 4.8 `Mov_Dda_Titulo` (20 campos): DDA: o boleto emitido contra a empresa

O Débito Direto Autorizado entrega ao ERP, antes do vencimento, os boletos emitidos contra o CNPJ da empresa. Serve para o contas a pagar **achar** o título e para **não pagar duas vezes**.

| Campo | Regra |
|---|---|
| `ID_Dda_Titulo` | Identificador |
| `ID_Conta_Bancaria` | A conta cujo DDA entregou o boleto |
| `ID_Banco_Mensagem` (opcional) | A mensagem de origem |
| `Chave_Titulo` | Banco mais o campo livre do código de barras (posições 20 a 44), como na fonte do layout DDA |
| `Codigo_Barras` (opcional) | Código de barras |
| `ID_Participante_Beneficiario` (opcional) | O fornecedor, quando o CNPJ já está cadastrado |
| `Documento_Beneficiario` | CPF ou CNPJ do beneficiário |
| `Nome_Beneficiario` | Nome do beneficiário |
| `Data_Vencimento` | Vencimento |
| `Valor_Nominal` | Valor |
| `Numero_Documento` (opcional) | Número do documento do beneficiário |
| `Status` | {recebido, vinculado, pago, baixado_pelo_beneficiario, alterado, ignorado} |
| `ID_Titulo` (opcional) | O título a pagar vinculado (`Mov_Titulo`) |
| `Data_Hora_Recebimento` | Quando o ERP recebeu |
| `Data_Hora_Vinculo` (opcional) | Quando foi vinculado a um título |
| `Identificador_Dda_Banco` (opcional) | Versão 10 (Santander): o identificador do boleto no DDA (`authorizedDirectDebitId`, 17 posições no exemplo) que a consulta de detalhe pede, junto com o código e o CPF ou CNPJ do pagador |
| `Documento_Pagador` (opcional) | Versão 10: o CPF ou CNPJ de **quem** o boleto foi emitido contra, quando o DDA devolve (o do Santander cobre também os CNPJ agregados, como as filiais). Liga o boleto à filial certa (R15) |
| `Data_Limite_Pagamento` (opcional) | Versão 10: a data limite para pagar, diferente do vencimento (`paymentLimitDate`). Depois dela o banco não aceita o pagamento do boleto |
| `Valor_Minimo` (opcional) | Versão 10: o menor valor aceito, quando o boleto permite pagamento parcial (`minimumValue`) |
| `Codigo_Situacao_Banco` (opcional) | Versão 10: a situação **como o banco manda** (Santander: aberto a vencer, aberto vencido, agendado, pago, emitido e oculto, mais o código e a descrição do detalhe); o ERP guarda o bruto e o `Status` é a tradução (R10) |


## 4.9 `Mov_Pix_Recorrencia` (28 campos): Pix Automático: a recorrência autorizada

Para cobrar mensalidades e parcelas de contrato por débito autorizado pelo cliente. A recorrência nasce "pendente de confirmação" e só aceita cobrança depois de confirmada pelo pagador.

| Campo | Regra |
|---|---|
| `ID_Pix_Recorrencia` | Identificador |
| `ID_Conta_Bancaria` | A conta recebedora |
| `ID_Participante_Pagador` | O cliente |
| `ID_Gestao_Contrato` (opcional) | O contrato que gera as cobranças (`Cad_Gestao_Contrato`) |
| `Id_Recorrencia` | O identificador de 29 posições do arranjo (padrão "RR", "RN", "CR" ou "CN" + 8 do agente + data + sequencial de 11); o segundo caractere diz se permite nova tentativa |
| `Id_Solicitacao` (opcional) | Identificador da solicitação de confirmação (29 posições), necessário para cancelar a solicitação enviada ao app do cliente |
| `Jornada` | {sem_qr_notificacao_app, qr_so_recorrencia, qr_com_cobranca_imediata, qr_com_pagamento_ou_agendamento, aguardando_definicao}: as quatro jornadas do guia do BCB, na ordem em que o Itaú as numera (`JORNADA_1` a `JORNADA_4`, mais `AGUARDANDO_DEFINICAO`; a correspondência é leitura minha) |
| `Status` | {pendente_confirmacao, aprovada, rejeitada, cancelada, expirada} (no Itaú: CRIADA, APROVADA, REJEITADA, CANCELADA e EXPIRADA) |
| `Status_Solicitacao` (opcional) | {criada, enviada, recebida, rejeitada, aceita, expirada, cancelada}: a solicitação de confirmação enviada ao app do cliente (jornada sem QR) tem ciclo próprio no Itaú; a recorrência fica `pendente_confirmacao` até a solicitação ser `aceita` |
| `Periodicidade` | {anual, semestral, trimestral, mensal, semanal} (os mesmos cinco valores da API do Itaú) |
| `Politica_Retentativa` | {nao_permite, permite_ate_3_em_7_dias} (no Itaú: `NAO_PERMITE` e `PERMITE_3R_7D`) |
| `Valor_Fixo` (opcional) | Quando a parcela é fixa (`valorRec` no Itaú) |
| `Valor_Maximo` (opcional) | Teto autorizado pelo cliente, quando o valor varia |
| `Valor_Minimo_Recebedor` (opcional) | Valor mínimo que o recebedor define quando o valor varia; **a API do Itaú não aceita ao mesmo tempo o valor fixo e o mínimo** (R30) |
| `Chave_Pix_Recebedor` | A chave Pix (DICT) da conta que recebe, copiada no envio (até 77 posições): a conta pode ter mais de uma chave e a API pede a usada |
| `Contrato_Vinculo` | Número do contrato que a recorrência paga, como foi transmitido (até 35 posições); obrigatório na API do Itaú |
| `Objeto_Vinculo` | Descrição do contrato, como foi transmitida (até 35 posições); obrigatória na API do Itaú |
| `Id_Location_Recorrencia` (opcional) | Identificador numérico da location da recorrência no banco; a API do Itaú pede na criação da cobrança |
| `Data_Inicio` e `Data_Fim` (opcional) | Vigência da recorrência (2 campos) |
| `Location` (opcional) | URL do payload (até 77 posições) |
| `Data_Hora_Criacao` | Quando o ERP criou |
| `Data_Hora_Confirmacao` (opcional) | Quando o cliente confirmou |
| `Solicitante_Encerramento` (opcional) | {psp_pagador, usuario_pagador, psp_recebedor, usuario_recebedor}: quem cancelou a recorrência (os quatro solicitantes da API do Itaú) |
| `Codigo_Encerramento` (opcional) | O código bruto do cancelamento ou da rejeição, como o banco mandou (até 4 posições; por exemplo `AP13` a `AP15` na rejeição e `ACCL`, `CPCL`, `DCSD`, `FRUD`, `SLCR` e `SLDB` no cancelamento; o arquivo marca `ERSL` e `PCFD` como obsoletos); a tradução vai ao mapa de ocorrências (R35) |
| `Ispb_Psp_Pagador` (opcional) | ISPB do banco do cliente (8 posições), que o Itaú entrega na consulta dos dados do pagador; a agência e a conta, do escopo complementar, ficam só no corpo da mensagem (R21) |
| `Motivo_Cancelamento` (opcional) | Texto livre quando cancelada ou rejeitada |
| `ID_Pix_Recorrencia_Anterior` (opcional) | Versão 9: a recorrência cancelada que esta substitui. Pela regra geral do convênio da Caixa, **alterar** uma recorrência confirmada (valor, periodicidade, vigência) é **cancelar e criar outra**, que o cliente precisa confirmar de novo; o vínculo guarda a cadeia e impede cobrar nas duas (R82) |


## 4.10 `Mov_Pix_Recorrencia_Agendamento` (11 campos): Pix Automático: cada cobrança da recorrência

Cada parcela é uma **cobrança** da recorrência, enviada ao banco do cliente entre 2 e 10 dias antes da data. O `txid` identifica a cobrança até a conciliação. **A versão 4 passou o estado para o do Itaú** (criada, ativa, concluída, expirada, rejeitada, cancelada) e tirou daqui a tentativa e o `E2eid`, que agora vivem em `Mov_Pix_Recorrencia_Tentativa` (seção 4.18): a mesma cobrança pode ter até 4 tentativas.

| Campo | Regra |
|---|---|
| `ID_Pix_Agendamento` | Identificador |
| `ID_Pix_Recorrencia` | A recorrência |
| `ID_Titulo` (opcional) | O título a receber que esta cobrança quita |
| `Txid` | Identificador da cobrança (até 35 posições), usado para cancelar, pedir nova tentativa e conciliar |
| `Data_Prevista_Liquidacao` | A data da cobrança |
| `Ajuste_Dia_Util` (opcional) | Versão 9: {sim, nao}: se a cobrança marcada para um dia que não é útil passa ao dia útil seguinte. No convênio da Caixa o padrão é **sim** e o recebedor pode desligar em cada agendamento (`ajusteDiaUtil` da API do arranjo). Vazio = o padrão do convênio |
| `Valor` | Valor |
| `Status` | {criada, ativa, concluida, expirada, rejeitada, cancelada} (os seis estados da cobrança no Itaú) |
| `Solicitante_Encerramento` (opcional) | Quem cancelou a cobrança, quando cancelada (a lista de solicitantes da cobrança é a mesma da recorrência) |
| `Codigo_Encerramento` (opcional) | O código bruto do cancelamento ou da rejeição, como o banco mandou (até 4 posições; por exemplo `ACCT`, `BLCK`, `CCLD`, `FAIL`, `OTHR`, `SLBD` e `SLCR` no cancelamento, e 19 códigos na rejeição); a tradução vai ao mapa (R35) |
| `Data_Hora_Status` | Quando o status mudou pela última vez |


## 4.11 `Mov_Remessa_Bancaria_Item_Tributo` (23 campos): Item de pagamento de tributo (guia sem título comum)

Os segmentos de tributo do CNAB 240 (N e O) e os pagamentos de tributo por API pedem dados que o item de remessa não tem. **A estrutura é mínima e provisória:** as posições de cada tributo só foram vistas em parte (seção 3.3) e fecham quando você trouxer o manual do banco.

| Campo | Regra |
|---|---|
| `ID_Item_Remessa_Tributo` | Identificador |
| `ID_Item_Remessa` | O item de remessa a que pertence |
| `Tipo_Tributo` | {gps, darf, darf_simples, gare, fgts, dae, outro_com_codigo_de_barras} |
| `Codigo_Receita` (opcional) | Código da receita |
| `Tipo_Identificacao_Contribuinte` (opcional) | {cnpj, cpf, pis, cei, numero_beneficio, titulo, debcad, referencia}: a lista de identificações vista no layout |
| `Identificacao_Contribuinte` (opcional) | O número do contribuinte |
| `Periodo_Apuracao` (opcional) | Competência ou período |
| `Numero_Referencia` (opcional) | Número de referência da guia |
| `Data_Vencimento_Tributo` (opcional) | Vencimento da guia |
| `Valor_Principal_Tributo` | Principal |
| `Valor_Multa_Tributo` e `Valor_Juros_Tributo` (opcionais) | Acréscimos (2 campos) |
| `Subtipo_Gare` (opcional) | Versão 10 (Santander): {icms, itcmd}: a GARE tem **dois leiautes** na API do Santander, com campos diferentes (a do ICMS pede inscrição estadual e auto de infração; a do ITCMD, o número da declaração, em `Numero_Referencia`). Só vale com `Tipo_Tributo` = `gare` (R91) |
| `Numero_Divida_Ativa_Ou_Etiqueta` (opcional) | Versão 10 (Santander, GARE): o número da inscrição em dívida ativa ou da etiqueta da guia |
| `Numero_Auto_Infracao_Ou_Parcela` (opcional) | Versão 10 (Santander, GARE do ICMS): o número do AIIM, do DEICMEME ou da parcela (o banco aceita um só, até 9 dígitos) |
| `Valor_Acrescimo_Financeiro_Tributo` (opcional) | Versão 10 (Santander, GARE): o acréscimo financeiro, que não é juros nem multa |
| `Valor_Honorarios_Advocaticios_Tributo` (opcional) | Versão 10 (Santander, GARE): os honorários advocatícios da guia |
| `Receita_Bruta_Acumulada_Tributo` (opcional) | Versão 11 (Bradesco, Multipag, DARF Simples, segmento N3): a receita bruta acumulada que o DARF do Simples pede |
| `Percentual_Receita_Bruta_Tributo` (opcional) | Versão 11 (DARF Simples, N3): o percentual sobre a receita bruta |
| `Valor_Atualizacao_Monetaria_Tributo` (opcional) | Versão 11 (GPS, segmento N1): a atualização monetária, separada de juros e multa |
| `Observacao_Tributo` (opcional) | Versão 10 (Santander): o texto livre da guia (até 30 posições na GARE) |
| `Valor_Outras_Entidades` (opcional) | Valor de outras entidades (GPS) |
| `Identificador_Fgts` (opcional) | Identificador do recolhimento do FGTS |


## 4.12 Campos novos em entidades existentes

São **53 campos** em 5 entidades. Nenhuma coluna existente muda de tipo ou de nome.

**`Mov_Remessa_Bancaria`** (+8):

| Campo | Regra |
|---|---|
| `ID_Conta_Bancaria_Canal` (opcional) | O canal usado (opcional, porque a remessa já existente não o tem) |
| `Status` | {gerada, aguardando_envio, enviada, recebida_pelo_banco, aguardando_aprovacao_no_banco, aguardando_liberacao, parcialmente_processada, processada, rejeitada, cancelada}: `aguardando_liberacao` (versão 7) é a espera pela **liberação que o próprio ERP dá por API** (PagBB do BB, R58), diferente de `aguardando_aprovacao_no_banco` |
| `Quantidade_Itens` | Total de itens |
| `Valor_Total_Remessa` | Soma dos valores (conferida com o trailer do arquivo) |
| `Data_Hora_Envio` (opcional) | Quando saiu |
| `Hash_Arquivo` (opcional) | Impressão do arquivo, para detectar reenvio |
| `ID_Documento_Arquivo` (opcional) | O arquivo gerado (`Cad_Documento`) |
| `Id_Lote_Banco` (opcional) | Versão 7 (BB, PagBB): o identificador do lote como o **cliente** o escolhe e o banco usa em toda consulta e no cancelamento (`idLote`, inteiro). O banco debita **o valor total do lote** de uma vez, por isso é a chave para conciliar essa linha do extrato (R58) |


**`Mov_Remessa_Bancaria_Item`** (+15):

| Campo | Regra |
|---|---|
| `Status_Item` | {incluido, enviado, confirmado, rejeitado, pago, devolvido, cancelado} |
| `ID_Codigo_Movimento_Remessa` (opcional) | O comando de cobrança (`Cad_Classe_Sistema`, domínio novo `tipo_movimento_remessa_bancaria`: entrada, baixa, alteração de vencimento, protesto etc.) |
| `Seu_Numero` (opcional) | Número do documento no sistema do cliente (texto até 25). O banco corta no limite dele: o Itaú aceita **10** e exige o campo quando há protesto; outras fontes falam em 15 a 20. O casamento do retorno usa o nosso número e o `txid`, não este campo (R26) |
| `Txid_Pix` (opcional) | `txid` do Pix ligado ao boleto ou ao pagamento |
| `Id_Externo_Banco` (opcional) | O identificador que o banco dá ao título ao registrá-lo e que as instruções seguintes exigem (no Itaú, o `id_boleto`, um UUID de 36 posições; R33) |
| `Id_Location_Pix` (opcional) | Versão 6 (Bradesco, boleto híbrido): o `idLoc` da **location reservada** antes do registro, para emitir o boleto sem internet na hora (só QR dinâmico com vencimento; R50) |
| `Codigo_Finalidade_Ted` (opcional) | Versão 6 (Bradesco, TED por API): o código de finalidade da transferência (até 5 posições; a tabela do banco vai de 1 = tributos a 13 = tarifas de convênio e continua, e muda com o tipo de transferência). Leitura minha: o segmento A do CNAB 240 tem o mesmo conceito; conferir no manual |
| `Motivo_Baixa_Pedida` (opcional) | Versão 12: quando o item é um **pedido de baixa**, por que o ERP pede: {cancelamento_do_titulo, recebido_por_fora, renegociacao, substituicao_do_boleto, outro}. O banco só conhece «baixa» (Itaú: movimento 02, pedido de baixa; Celcoin: baixa pedida pelo cedente ou pela destinatária); o motivo fica no ERP, para a contabilidade e para conferir o retorno (R107) |
| `Numero_Lista_Debito` (opcional) | Versão 11 (Bradesco, Multipag, segmento 5): o número (9 dígitos, só numérico) da **lista de débito**, o grupo de pagamentos que o cliente **autoriza no canal do banco** antes do débito. Uma lista tem **uma modalidade e uma data**, e o número não se repete (R98) |
| `Horario_Debito` (opcional) | Versão 11 (segmento 5): o horário em que o cliente quer o débito do pagamento (6 posições, HHMMSS) |
| `Codigo_Lancamento_Especifico_Banco` (opcional) | Versão 11 (segmento 5): o código (5 dígitos) que o banco usa para **contabilizar** o pagamento; define a mensagem da primeira linha do extrato (R103) |
| `Codigo_Mensagem_Segunda_Linha_Extrato` (opcional) | Versão 11 (segmento 5): o código (5 dígitos) do histórico complementar da segunda linha do extrato |
| `Codigo_Camara_Ted` (opcional) | Versão 11 (Multipag): a câmara centralizadora da TED e do DOC (018, 700 ou 888, como o banco manda); vem de regra do driver, não de digitação |
| `Valor_Atualizado_Banco` (opcional) | Versão 10: o valor total que o banco **calculou na consulta antes de pagar**, já com juros, multa e descontos até a data (Santander: `totalValue`; é o `paymentValue` que a confirmação manda de volta). Fica separado do valor do título: a diferença entre os dois é o que o ERP trata antes de confirmar (R87 e R11) |
| `Tipo_Destino_Ted` (opcional) | Versão 10 (Santander, TED por API): {entre_clientes, para_instituicao_financeira}: os dois destinos do banco, `STR0008` (entre contas de clientes) e `STR0006` (para conta de instituição financeira; a mesma escolha que o CNAB faz pela finalidade). O banco exige o campo (R90) |


**`Mov_Retorno_Bancario`** (+4):

| Campo | Regra |
|---|---|
| `ID_Conta_Bancaria_Canal` (opcional) | O canal |
| `ID_Banco_Mensagem` (opcional) | A mensagem que trouxe o retorno |
| `Hash_Arquivo` (opcional) | Impressão do arquivo, para recusar o mesmo retorno duas vezes |
| `ID_Documento_Arquivo` (opcional) | O arquivo recebido (`Cad_Documento`) |


**`Mov_Retorno_Bancario_Item`** (+17):

| Campo | Regra |
|---|---|
| `Codigo_Bruto_Banco` | O código como o banco mandou, antes de traduzir (texto até 30; o webhook do Itaú manda palavras como `BAIXA_OPERACIONAL`, de 17 posições) |
| `Id_Externo_Banco` (opcional) | O identificador do título ou do pagamento no banco (API) |
| `Codigo_Canal_Pagamento` (opcional) | Versão 5: por onde o pagador pagou, como o banco manda (código de até 3 posições). No webhook do Bradesco são os valores de 1 a 9, entre eles 4 = Pix e 8 = DDA; os significados dos demais não constam nos arquivos e ficam no mapa de ocorrências (R10) |
| `Codigo_Banco_Recebedor` (opcional) | Versão 5: o banco que recebeu o pagamento (código de 3 posições; no Bradesco, 237 também quando o pagamento foi por Pix) |
| `Hora_Ocorrencia` (opcional) | Versão 5: a hora da ocorrência, que o webhook traz (o Bradesco manda data e hora do pagamento; o Pix manda o horário). Serve para ordenar eventos do mesmo dia e conferir com o extrato |
| `Numero_Autenticacao_Bancaria` (opcional) | Versão 6: o número que o banco dá ao pagamento efetivado (o Bradesco, no tributo e na conta de consumo: 9 posições, "usado nos comprovantes"); é o que prova o pagamento junto ao órgão e entra no comprovante |
| `Motivo_Baixa` (opcional) | Versão 12: o motivo da baixa, **copiado do mapa** no momento do retorno (mesmo domínio de `Cad_Banco_Ocorrencia_Mapa`). Fica no item para que uma troca futura do mapa não reescreva o que o banco disse (R107) |
| `Codigo_Complementar_Banco` (opcional) | Versão 12: o código complementar como o banco mandou (Itaú: agência cobradora 7744, 7788, 7777 ou 9999, R109) |
| `Motivos_Bruto_Banco` (opcional) | Versão 11 (Bradesco, cobrança 400): até **5 motivos** de 2 posições que acompanham a ocorrência, guardados como vieram. Na ocorrência 28 (débito de tarifas) o motivo diz **qual** tarifa (R104) |
| `Valor_Tarifa_Banco` (opcional) | Versão 11: a tarifa cobrada na ocorrência. Na cobrança 400 do Bradesco o registro traz **só a primeira** tarifa; o total se confere com o extrato (R104) |
| `Credito_Disponivel` (opcional) | Versão 11 (Bradesco, cobrança 400): {sim, nao}: se o crédito do pagamento já está **disponível** ou ainda **indisponível** para a empresa (motivos 00 e 15 do retorno). Alimenta o fluxo de caixa, junto com `Data_Credito` |
| `Codigo_Liquidacao_Pix` (opcional) | Versão 11 (Bradesco, Pix recebimentos em CNAB 750): o código de liquidação do Pix (2 posições, de 01 a 05), como o banco manda; o mapa de ocorrências traduz (R102) |
| `Revisao_Cobranca_Pix` (opcional) | Versão 11 (CNAB 750): a **revisão** da cobrança Pix (4 dígitos), que muda quando a cobrança é alterada e deve casar com a que o ERP enviou |
| `Codigo_Forma_Pagamento` (opcional) | Versão 7 (BB): **como** o pagador pagou, separado do canal: 1 espécie, 2 débito em conta, 3 cartão de crédito e 4 cheque, como o banco manda (o webhook do BB traz `formaPagamento` e `canalLiquidacao`, e os dois juntos dizem como o boleto foi liquidado). Código bruto de até 3 posições; a tradução vai ao mapa (R10) |
| `Data_Credito` (opcional) | Versão 7: a data em que o banco **credita** o valor ao beneficiário (`dataCredito` no webhook do BB; no CNAB, a data de crédito do segmento U). É a data que o fluxo de caixa e a conciliação com o extrato usam, diferente de `Data_Ocorrencia` (quando o pagamento aconteceu) |
| `Documento_Portador` (opcional) | Versão 7 (BB): o CPF ou CNPJ de **quem pagou** o boleto (`identidadePortador`), que pode não ser o cliente do título (um terceiro, a matriz); serve à conciliação e à auditoria |
| `Nome_Portador` (opcional) | Versão 7 (BB): o nome de quem pagou (`nomePortador`) |


**`Mov_Extrato_Bancario`** (+9):

| Campo | Regra |
|---|---|
| `Codigo_Lancamento_Banco` (opcional) | Versão 6: o código do lançamento como o banco manda (o `codigoLancamento` do Bradesco tem 5 posições; a FAQ de tributos cita 907 tributos, 978 gás, 982 água, 983 luz e 984 telefone). O mapa de ocorrências (R10) o traduz em tipo de lançamento; sem mapa, alerta |
| `Saldo_Apos_Lancamento` (opcional) | Versão 6: o saldo da conta logo depois do lançamento, como o banco devolve; serve para conferir o extrato importado, linha a linha, contra o saldo do banco |
| `Situacao_Lancamento` (opcional) | Versão 6 (valor `em_processamento` na 7): {definitivo, do_dia, futuro, em_processamento}: o extrato do Bradesco traz D-1 e o histórico (definitivos) e também o **D0** e os **lançamentos futuros** (provisórios); vazio = definitivo (R49). `em_processamento` é o tipo 3 do extrato do BB (R57) |
| `Categoria_Febraban_Lancamento` (opcional) | Versão 11 (Bradesco, extrato em CNAB 240 v5, campo E012): a categoria padrão FEBRABAN do lançamento, de 3 dígitos: débitos 101 a 122 e créditos 201 a 223 (por exemplo 120 e 209, transferência interbancária; 223, crédito de Pix por QR Code). Serve à conciliação entre bancos sem depender do texto do histórico (R103) |
| `Documento_Contrapartida` (opcional) | Versão 7: o CPF ou CNPJ da outra parte do lançamento, quando o banco informa (BB: até 15 posições, com o indicador de pessoa física ou jurídica); serve à conciliação por pagador |
| `Codigo_Banco_Contrapartida` (opcional) | Versão 7: o banco da outra parte (BB: o código de compensação, e também o ISPB) |
| `Agencia_Contrapartida` (opcional) | Versão 7: a agência da outra parte |
| `Conta_Contrapartida` (opcional) | Versão 7: a conta da outra parte, com o dígito (BB: até 20 posições mais o dígito); o ERP guarda como veio, sem validar |
| `Identificador_Unico_Transacao` (opcional) | Versão 7: o identificador único da transação (BB: até 64 posições; no Pix, o `E2eid`, de 32). `Documento_Banco` tem 30 posições e **não comporta** o `E2eid`; este campo evita cortá-lo e casa a linha do extrato com o Pix do retorno |


## 4.13 Os fluxos

**Cobrança de cliente.** O título a receber gera o item de remessa com o comando "entrada" (`ID_Codigo_Movimento_Remessa`). O driver da conta decide o canal: em **CNAB**, gera o arquivo e a remessa fica `aguardando_envio` (o usuário ou o robô o entrega ao banco); em **API**, simula (onde o banco tem a etapa), registra o título e a mensagem guarda cada resposta. A baixa volta por **retorno de arquivo**, por **webhook** ou por **consulta**; em qualquer dos três, o ERP cria `Mov_Retorno_Bancario_Item`, traduz o código no mapa e, se a ação for `baixar_titulo`, cria a baixa (`ID_Baixa_Gerada`). Alteração de vencimento, baixa, protesto e abatimento são **novos itens com outro comando**, nunca edição do item enviado. No Itaú (Cash Management v2), cada comando é uma chamada própria sobre o `id_boleto` guardado no item (R33); o boleto com Pix nasce em outra API (R32).

**Pix Automático (versão 4).** A recorrência nasce por QR Code (jornadas 2 a 4) ou por **solicitação de confirmação** enviada ao app do cliente (jornada 1), e fica `pendente_confirmacao` até a aprovação. Com a recorrência `aprovada`, o ERP cria a cobrança de cada parcela com data entre 2 e 10 dias antes; cada cobrança tem suas tentativas (a original e até 3 novas, se a política permitir). Os dois webhooks (recorrência e cobrança) e a consulta alimentam os estados; a baixa do título nasce da tentativa **paga**, com o `E2eid` (R34 e R35).

**Pagamento a fornecedor, tributo e folha.** O título a pagar aprovado na régua entra em um item da remessa de pagamento (com o item de tributo, quando for guia). O banco pode exigir **aprovação no internet banking** depois do envio: a remessa passa a `aguardando_aprovacao_no_banco` e só vira `processada` quando o retorno confirma. O retorno traz a ocorrência de cada pagamento e a **autenticação** (segmento Z); o ERP baixa o título só quando o código é de pagamento efetuado. A folha de pagamento entra como pagamento comum (os títulos `liquido_colaborador` já existem em `Mov_Titulo`).

**Pagamento de Pix pelo Itaú (versão 4).** O SISPAG aceita **só Pix** (por chave, por dados bancários e por QR Code), com o `idempotency-key`; os demais pagamentos do Itaú seguem por CNAB (R37).

**Extrato.** O extrato por arquivo (CNAB 240 de extrato, citado pela Sicredi) ou por API alimenta `Mov_Extrato_Bancario` pela origem que já existe; não há entidade nova.

## 4.14 Painéis e leituras (sem campo)

| Leitura | O que mostra |
|---|---|
| Bancos e produtos que atendem agora | A matriz por banco e produto, cruzada com os canais ativos das contas (vigência e credencial válida): para cada produto, **quais contas atendem naquele momento** e por qual canal (R153) |
| Credenciais a vencer | Canais com `Data_Expiracao_Credencial` nos próximos `Dias_Aviso_Vencimento` |
| Remessas paradas | Remessas em `enviada` ou `aguardando_aprovacao_no_banco` há mais que o horário de corte da matriz |
| Mensagens com erro | `erro_transiente` com tentativa vencida e `erro_definitivo` sem tratamento |
| Retornos sem mapa | Códigos do banco sem linha no mapa (viram alerta, nunca baixa) |
| DDA sem título | Boletos `recebido` há mais de N dias, para o contas a pagar vincular |
| Fila do dia | O que sai hoje, por banco, antes do horário de corte |
| Carteira contra o banco | Diferença de quantidade ou de valor entre a posição que o banco informa (a "francesa" do Itaú) e os títulos do ERP (R24) |

## 4.15 Ordem de implantação: os produtos (decidida) e os drivers (proposta; Q250-2, Q250-11, Q250-12 e Q250-54)

**Ordem dos produtos (você decidiu em 23/11/2026, Q250-11; D-N652 e R115):**

| Fase do produto | Produtos | O que o desenho já cobre | Leitura |
|---|---|---|---|
| 1 | **Cobrança**, **recebimento**, **folha** e **pagamentos** | Remessa e retorno de cobrança (registro, instrução, baixa e motivo da baixa, seções 3.18 e 4.17), retorno e baixa do que o cliente pagou, pagamento de salário e pagamentos (fornecedor, boleto, Pix, TED e tributo) | «Recebimento» é, na leitura minha, o que o cliente pagou e chega por retorno, webhook, extrato ou consulta (baixa e conciliação) |
| 2 | **DDA** e **Pix Automático** | `Mov_Dda_Titulo` (seção 4.8) e as três entidades `Mov_Pix_*` (seções 4.9, 4.10 e 4.18) | **Desenhados agora**, implantados depois; o driver deixa esses produtos desligados na matriz de capacidades até a fase 2 |

As **letras** A, B e C da tabela seguinte são os **canais** (arquivo, API e sem canal); os **números** 1 e 2 acima são os **produtos**. Você **não disse qual banco faz o quê**: isso é a Q250-54.

**Ordem dos canais por banco (proposta):**

| Fase | Bancos | Canal | Por quê |
|---|---|---|---|
| A | Bradesco, Itaú, Caixa, Banco do Brasil e Santander | **CNAB 240**: pagamento e cobrança | É o único canal que as fontes confirmam nos cinco; o driver é o mesmo, com o layout e o mapa de cada banco |
| B | **Itaú** (cobrança, Pix, Pix Automático e **pagamento de Pix**), **Bradesco** (cobrança, boleto híbrido, Pix de recebimento, **pagamento de Pix**, **TED**, **tributo por código de barras** e **extrato**) e **Banco do Brasil** (cobrança com Pix no boleto, Pix, Pix Automático, **extrato** e **pagamento de Pix em lote**), os três com a documentação oficial já em mãos; a **Caixa** (cobrança por webservice e Pix Automático) entra **junto com o retorno por CNAB**, que o banco exige e cujo manual não veio (R67); o **Santander** entra pelos **pagamentos** (boleto, conta de consumo, tributo, Pix, TED e DDA, um por vez, R86), com a documentação oficial recebida na versão 10, e pela cobrança só quando houver a documentação dela | **API** de cobrança (registro, instrução e baixa por webhook ou consulta), Pix e, no Itaú, SISPAG para Pix | São os que têm baixa online e webhook nas fontes. O Itaú, o Bradesco e o Banco do Brasil vão primeiro porque são os únicos com documentação oficial recebida, **mas só nestes produtos**: o pagamento de boleto, tributo, TED e folha de cada um segue na fase A, por CNAB (no Bradesco, a **TED e o tributo por código de barras já têm API**, mas o **pagamento de boleto de cobrança, a folha e o CNAB** seguem sem manual e, portanto, por arquivo). Cada API é um segundo driver do mesmo banco (no Itaú, **quatro**: boleto sem Pix, boleto com Pix, Pix e SISPAG, mais o Pix Automático; no Bradesco, **sete**: cobrança, boleto híbrido, Pix de recebimento, Pix de pagamento, TED, tributo e extrato; no BB, **cinco**: cobrança, Pix de recebimento, Pix Automático, extrato e PagBB; no Santander, **um** de pagamentos, por workspace) |
| C | Nubank e XP | Sem canal técnico confirmado: **agregador, Open Finance ou lançamento manual** (extrato importado e pagamento feito no aplicativo do banco) | O desenho já prevê os três (`Tipo_Canal`); a escolha depende do que as contas oferecem (Q250-12) |

A ordem entre os bancos da fase A depende de **para quê** você usa cada um (Q250-54). O Nubank e a XP **nunca bloqueiam** os demais: sem canal cadastrado, a conta continua no comportamento de hoje (R20).


## 4.16 `Cad_Conta_Bancaria_Canal_Webhook` (14 campos): O webhook do canal: onde e como o banco avisa o ERP

Acréscimo da versão 3, a partir da API de boletos do Itaú: o banco cadastra, **por conta e por tipo de aviso**, o endereço do ERP, a forma como o banco se autentica ao chamá-lo e o valor mínimo para avisar. Substitui o campo `Url_Retorno_Webhook` que a versão 2 colocava no canal. Segue o padrão do `Cad_Autoridade_Fiscal_Credencial`: o segredo só no cofre.

| Campo | Regra |
|---|---|
| `ID_Canal_Webhook` | Identificador |
| `ID_Conta_Bancaria_Canal` | O canal a que o aviso pertence |
| `Tipo_Notificacao` | {baixa_efetiva, baixa_operacional, pix_recebido, pix_devolucao, pix_automatico_recorrencia, pix_automatico_solicitacao, pix_automatico_cobranca, outro}: o Itaú cadastra a baixa efetiva e a operacional em separado; o aviso de devolução de Pix só por pedido ao contato comercial; o Pix Automático tem um webhook para a recorrência e outro para a cobrança |
| `Url_Callback` | Endereço HTTPS do ERP que o banco chama; no Itaú não pode ser um endereço IP, e no aviso de Pix o banco acrescenta o sufixo `/pix` ao endereço cadastrado |
| `Tipo_Autenticacao_Callback` | {nenhuma, oauth_client_credentials, mtls}: como o banco se identifica ao chamar o ERP. No Itaú, o aviso de boleto usa OAuth (o ERP expõe um endereço de token) e o de Pix e os de Pix Automático usam certificado mTLS (o ERP confia na autoridade certificadora do próprio Itaú) |
| `Url_Autenticacao_Callback` (opcional) | Endereço do ERP onde o banco pega o token antes de chamar (só HTTPS) |
| `Escopo_Callback` (opcional) | Escopo que o banco pede ao pegar o token |
| `Client_Id_Callback` (opcional) | O identificador que o ERP deu ao banco para pegar o token |
| `Referencia_Cofre_Callback` (opcional) | Onde está o segredo que o ERP deu ao banco; o ERP não o grava |
| `Valor_Minimo_Notificacao` (opcional) | Valor abaixo do qual o banco não avisa (no Itaú, o padrão é R$ 0,10; liquidação de valor menor não gera aviso, e a consulta continua sendo a rede de segurança, R24) |
| `Chave_Pix` (opcional) | A chave Pix a que o webhook de Pix pertence (até 77 posições): no Itaú o cadastro é **por chave**, e só o Pix recebido por chave é avisado |
| `Id_Registro_Banco` (opcional) | O identificador do cadastro no banco (no Itaú: agência, conta, DAC e o código do tipo de aviso) |
| `Situacao` | {pendente_cadastro, aguardando_banco, ativo, inativo, com_erro}: `aguardando_banco` é a espera depois do envio do certificado público por e-mail, onde o banco cadastra o aviso à mão (o Bradesco leva até 5 dias úteis; R40) |
| `Data_Hora_Cadastro` (opcional) | Quando o banco confirmou o cadastro |


## 4.17 `Mov_Remessa_Bancaria_Item_Cobranca` (43 campos): Dados de cobrança do item: protesto, negativação, descontos, juros, bonificação, validade e pagamento divergente

Acréscimo da versão 3, ampliado na versão 5 com o que o Bradesco pede (15 campos: negativação, prazo em dias úteis, juros em percentual, descontos 2 e 3, bonificação, pagamento parcial e decurso de prazo) na versão 6 com a validade do Pix no boleto híbrido (1 campo) na versão 7 com o que o BB pede (4 campos: tipo de Pix no boleto, location da recorrência, órgão negativador e pagamento depois do vencimento) e na versão 8 com o que a Caixa pede (3 campos) e com os dados do boleto que o banco devolve (5 campos). O item de cobrança do dicionário tem multa, juros, desconto e abatimento, mas **não tem** os dados que o registro do boleto pede além disso: protesto, negativação, data-limite de pagamento, aceitação de valor divergente e mensagens. A API de boleto do Itaú pede todos; o segmento Y-53 do Banrisul (seção 3.2) traz o pagamento divergente. Uma linha por item de cobrança, no padrão de `Mov_Remessa_Bancaria_Item_Exterior` (o item já tem campos demais para receber mais opcionais). **As instruções de cobrança do Itaú** (uma lista de até **4** códigos na emissão; a consulta de detalhe mostra 3) **saem destes campos**: o driver monta a lista e o banco descarta o excedente.

| Campo | Regra |
|---|---|
| `ID_Item_Cobranca` | Identificador |
| `ID_Item_Remessa` | O item de cobrança a que pertence (um item, no máximo uma linha) |
| `Protestar` (opcional) | Se o banco deve protestar o título depois do vencimento; no Itaú, o bloco de protesto só vai quando for sim |
| `Dias_Protesto` (opcional) | Dias depois do vencimento para protestar (no Itaú, de 1 a 99); só quando `Protestar` for sim |
| `Negativar` (opcional) | Se o banco deve negativar o pagador; fontes secundárias dizem que o Itaú aceita só um entre protesto e negativação (regra do driver) |
| `Data_Limite_Pagamento` (opcional) | Data depois da qual o boleto não pode mais ser pago (no Itaú, no máximo 10 anos; sem data, vale 10 anos) |
| `Tipo_Recebimento_Divergente` (opcional) | {qualquer_valor, faixa_de_valores, nao_aceita, a_partir_do_minimo}: o boleto aceita pagamento de valor diferente do calculado? São os quatro códigos do Itaú |
| `Valor_Minimo_Recebimento` (opcional) | Menor valor aceito, quando o tipo pede |
| `Valor_Maximo_Recebimento` (opcional) | Maior valor aceito, quando o tipo pede |
| `Mensagens_Boleto` (opcional) | Texto impresso no boleto (segmentos R e S do CNAB; no Itaú, uma lista de mensagens) |
| `Texto_Uso_Beneficiario` (opcional) | Texto livre do beneficiário, devolvido no retorno (25 posições no Itaú; o `controleParticipante` do Bradesco também tem 25 e o banco não o confere) |
| `Dias_Negativacao` (opcional) | Versão 5 (Bradesco): dias para negativar, quando `Negativar` for sim. O Bradesco aceita **um** comando de protesto ou de negativação por título, com prazo mínimo de 3 dias corridos ou 1 dia útil na negativação e de 5 corridos ou 3 úteis no protesto, conforme o contrato |
| `Tipo_Dia_Prazo` (opcional) | Versão 5 (Bradesco): {corridos, uteis}, a unidade de `Dias_Protesto` e de `Dias_Negativacao` e, na versão 8 (Caixa), dos dias do desconto por antecipação |
| `Tipo_Juros_Mora` (opcional) | Versão 5 (Bradesco): {valor_dia, percentual_mes, isento}. O item só tinha o valor por dia (`Valor_Juros_Mora_Dia`). Leitura minha: o segmento P do CNAB 240 também traz o código de juros; conferir no manual de cada banco. Valor ou percentual, **nunca os dois** |
| `Percentual_Juros_Mora_Mes` (opcional) | Versão 5: o percentual ao mês, quando `Tipo_Juros_Mora` for `percentual_mes`. O Bradesco calcula o juro diário como valor do título × percentual mensal ÷ 30 |
| `Tipo_Desconto` (opcional) | Versão 5: {valor, percentual, por_dia_antecipacao}, vale para os três descontos; `por_dia_antecipacao` é o tipo 3 do BB (versão 7) e, na Caixa (versão 8), vem com `Base_Desconto_Antecipacao`. Valor e percentual nunca vão juntos (regra do Bradesco) |
| `Valor_Desconto_2_Remessa` (opcional) | Versão 5 (Bradesco, CNAB 240: segmento R): o segundo desconto. O Bradesco aceita até 3, com datas em sequência e a soma menor que o valor do título |
| `Data_Limite_Desconto_2` (opcional) | Versão 5: até quando vale o segundo desconto; depois da data do primeiro |
| `Valor_Desconto_3_Remessa` (opcional) | Versão 5: o terceiro desconto |
| `Data_Limite_Desconto_3` (opcional) | Versão 5: até quando vale o terceiro desconto; depois da data do segundo |
| `Valor_Bonificacao_Dia` (opcional) | Versão 5 (Bradesco): a redução **por dia** no valor do título até o vencimento, o inverso dos juros (R$ 1,00 por dia num título emitido 20 dias antes dá R$ 20,00 se pago no primeiro dia). Só uma bonificação por título |
| `Percentual_Bonificacao_Dia` (opcional) | Versão 5: a mesma bonificação em percentual ao dia. Valor e percentual nunca vão juntos |
| `Data_Limite_Bonificacao` (opcional) | Versão 5: até quando vale a bonificação |
| `Permite_Pagamento_Parcial` (opcional) | Versão 5 (Bradesco): se o boleto aceita pagamento em partes (sim ou não). Para o Itaú, ver `Tipo_Recebimento_Divergente`; o de-para entre os dois é regra do driver |
| `Quantidade_Pagamentos_Parciais` (opcional) | Versão 5: quantos pagamentos parciais o banco aceita (até 3 posições), só quando `Permite_Pagamento_Parcial` for sim |
| `Dias_Decurso_Prazo` (opcional) | Versão 5 (Bradesco, decurso de prazo): dias depois do vencimento em que o título ainda pode ser pago. É a alternativa **em dias** de `Data_Limite_Pagamento`; só vale se o contrato de cobrança estiver com o indicador correspondente zerado. Versão 12: serve também de **prazo de baixa automática** quando `Instrucao_Baixa_Automatica` for `baixar_apos_dias` (Itaú e Santander); é o dia em que a cobrança **caduca** (R108) |
| `Dias_Validade_Pix_Apos_Vencimento` (opcional) | Versão 6 (Bradesco, boleto híbrido com QR Code): quantos dias **depois do vencimento** o QR Code do Pix ainda vale (`validadeAposVencimento`, até 4 posições). É regra do **Pix**, separada de `Data_Limite_Pagamento` e de `Dias_Decurso_Prazo`, que valem para o boleto |
| `Tipo_Pix_Boleto` (opcional) | Versão 7 (BB): o Pix que o boleto leva: {sem_pix, qr_dinamico, qr_dinamico_recorrencia_numerado_pelo_banco, qr_dinamico_recorrencia_numerado_pelo_cliente, qr_location_recorrencia} (os códigos N, S, A, B e C do `indicadorPix`; um caractere inválido vira N **no banco**, por isso o driver só envia estes cinco). No Itaú e no Bradesco o Pix é **outro produto** (R32 e R50); no BB é um campo do registro e também pode ser gerado ou cancelado depois (R54) |
| `Id_Location_Recorrencia_Pix` (opcional) | Versão 7 (BB): o `idLocationRecorrencia`, a location da recorrência (cobrança com vencimento do Pix), só quando o tipo for `qr_location_recorrencia`; fica ao lado de `Id_Location_Pix` do item de remessa |
| `Orgao_Negativador` (opcional) | Versão 7 (BB): {serasa, quod}, o órgão da negativação (códigos 10 e 11; o registro lista só o 10, a alteração lista os dois). Só quando `Negativar` for sim |
| `Aceita_Pagamento_Apos_Vencimento` (opcional) | Versão 7 (BB): {sim, nao, conforme_convenio}: se o boleto pode ser pago depois do vencimento (`indicadorAceiteTituloVencido`). `nao` = só até o vencimento ou o próximo dia útil; `sim` com `Dias_Decurso_Prazo` define os dias corridos (`numeroDiasLimiteRecebimento`); `conforme_convenio` deixa valer o limite do convênio |
| `Tipo_Carteira_Titulo` (opcional) | Versão 8 (Caixa): {simples, caucionada, cessao, descontada}: a carteira do **título** no registro por webservice (padrão simples). `cessao` exige convênio com garantia de crédito e `descontada`, o produto contratado. Não é a carteira da conta (`Carteira_Cobranca`), que é o código numérico do CNAB |
| `Base_Desconto_Antecipacao` (opcional) | Versão 8 (Caixa): {valor, percentual}: com `Tipo_Desconto` = `por_dia_antecipacao`, se o desconto por dia é em reais ou em percentual; os dias, corridos ou úteis, ficam em `Tipo_Dia_Prazo`. A Caixa aceita **um** desconto por dia de antecipação por título, ou até três de data fixa |
| `ID_Participante_Sacador_Avalista` (opcional) | Versão 8 (Caixa): referência a `Cad_Participante`. O sacador avalista, no boleto de **terceiro habilitado** e no depósito e aporte (grupo próprio do XML da Caixa); no depósito e aporte os dados são os do pagador e **não mudam depois do registro**. A Caixa exige que o CPF ou CNPJ do pagador seja **diferente** do beneficiário (erro 0090); o ERP confere antes de enviar |
| `Linha_Digitavel_Banco` (opcional) | Versão 8: a linha digitável **como o banco devolveu** no registro e na alteração (Caixa: só vem quando o título está EM ABERTO). O desenho das versões 3 a 7 **não tinha onde guardar** os dados do boleto que o banco devolve, e o boleto impresso, o e-mail e o portal do cliente precisam deles; leitura minha, a conferir nos arquivos dos outros bancos. O ERP guarda como veio e **não recalcula** |
| `Codigo_Barras_Banco` (opcional) | Versão 8: o código de barras do boleto, como o banco devolveu (44 posições). Não é o `Codigo_Barras` do item de tributo, que é o do documento a pagar |
| `Url_Boleto_Banco` (opcional) | Versão 8: o endereço do boleto no banco (Caixa: devolvido no registro). Pode expirar; o ERP não o trata como documento, só como atalho |
| `Pix_Copia_E_Cola_Banco` (opcional) | Versão 8: o texto do Pix "copia e cola" do boleto híbrido (Caixa: `QRCODE`). Guardado como veio, sem interpretar |
| `Url_Qr_Code_Pix_Banco` (opcional) | Versão 8: o endereço da imagem do QR Code do Pix (Caixa: `URL_QRCODE`) |
| `Condicao_Emissao_Boleto` (opcional) | Versão 11 (Bradesco, CNAB 400 e 240): {banco, cliente}: quem emite e imprime o boleto. Emitido pelo banco, ele imprime no processo autoenvelopável e entrega pelos Correios, sem comprovante de recebimento; emitido pelo cliente, o arquivo só registra o título (R105) |
| `ID_Carteira_Cobranca` (opcional) | D-N655: a carteira registrada no banco em que o título é cobrado (`Cad_Conta_Bancaria_Carteira`, seção 4.20); vazio usa a carteira padrão da conta. Quem cadastrou carteiras escolhe a carteira por aqui; o `Tipo_Carteira_Titulo` segue como o campo que a Caixa pede no registro |
| `ID_Documento_Boleto_Pdf` (opcional) | D-N655: o **PDF do boleto em A4**, no padrão do banco, guardado como documento (`Cad_Documento`). A Mlegate emite o boleto **sempre em PDF A4**, para todos os bancos, e o envia ao cliente por **e-mail ou WhatsApp**; o PDF é o que o ERP gera no padrão do banco ou o que o banco devolve (Caixa: `Url_Boleto_Banco`), e é o mesmo arquivo que o portal do cliente mostra (R123) |
| `Instrucao_Baixa_Automatica` (opcional) | Versão 12: {sem_instrucao, baixar_apos_dias, baixar_apos_365_dias, padrao_do_banco}: o que o banco faz com o título vencido e não pago. `baixar_apos_dias` usa `Dias_Decurso_Prazo` (Itaú: código de baixa 1 e prazo de 2 posições; Santander: `writeOffQuantityDays`); `baixar_apos_365_dias` é o código 2 do Itaú; `padrao_do_banco` é o que vale sem instrução (Itaú: **120 dias** depois do vencimento) (R108) |


## 4.18 `Mov_Pix_Recorrencia_Tentativa` (9 campos): Pix Automático: cada tentativa de cobrança

Acréscimo da versão 4, a partir da API completa do Pix Automático do Itaú: a cobrança traz uma **lista de tentativas**, cada uma com tipo, estado, data de liquidação e `endToEndId`. A primeira é a instrução original; a nova tentativa (até 3, em até 7 dias corridos, só com a política `PERMITE_3R_7D`) é um pedido novo sobre a mesma cobrança.

| Campo | Regra |
|---|---|
| `ID_Pix_Tentativa` | Identificador |
| `ID_Pix_Agendamento` | A cobrança |
| `Numero_Tentativa` | 1 na instrução original; 2 a 4 nas novas tentativas |
| `Tipo_Tentativa` | O código bruto do banco (no Itaú: `AGND`, `NTAG` e `RIFL`; o arquivo não explica os três, Q250-16) |
| `Data_Liquidacao_Prevista` | A data prevista para esta tentativa |
| `Status` | {solicitada, agendada, paga, cancelada, rejeitada, expirada} (os seis estados da tentativa no Itaú) |
| `E2eid` (opcional) | Identificador fim a fim do Pix, quando paga |
| `Codigo_Rejeicao` (opcional) | O código bruto quando a tentativa é rejeitada; a tradução vai ao mapa (R35) |
| `Data_Hora_Status` | Quando o status mudou pela última vez |


## 4.19 `Cad_Banco_Certificado_Confianca` (14 campos): Os certificados públicos do banco em que o ERP confia

Versão 6. O Bradesco publica, no portal, os certificados dos seus servidores (e dos que chamam o ERP no webhook), **renova-os periodicamente** e pede que o cliente adicione o novo como confiável **antes** da troca. Esta tabela guarda **só o que é público** (o certificado do banco, nunca o do ERP, que continua em `Cad_Certificado_Digital`, nem chave privada) e alimenta o aviso de vencimento e a lista de confiança do cliente HTTP do driver. Os sete arquivos recebidos na versão 6 têm validades de 16/01/2027 a 07/10/2027 (seção 3.12.2); os 16 do BB, na versão 7, de 27/12/2026 a 19/10/2027 (seção 3.13.2), e acrescentaram dois campos.

| Campo | Regra |
|---|---|
| `ID_Banco_Certificado_Confianca` | Identificador |
| `ID_Banco_Driver` | O driver (banco e canal) a que o certificado pertence |
| `Ambiente` | {homologacao, sandbox, producao} |
| `Finalidade` | {servidor_api, servidor_token, origem_webhook}: `servidor_api` é o servidor que o ERP chama; `origem_webhook` é o servidor do banco que chama o ERP (leitura minha, a confirmar na Q250-24: o ERP valida quem chama) |
| `Nome_Servidor` | O nome do servidor no certificado (ex.: `openapi.bradesco.com.br`, `boletosliquidados.bradesco.com.br`) |
| `Papel_Na_Cadeia` | {servidor, intermediario, raiz}: o banco entrega servidor, autoridade intermediária e raiz, e a cadeia do webhook de cobrança (ICP-Brasil) difere da das demais (GlobalSign e DigiCert) |
| `Emissor` | Quem emitiu o certificado (texto) |
| `Impressao_Digital_Sha256` | Impressão do certificado, para o ERP saber que é exatamente o que o banco publicou |
| `Valido_Ate` | Vencimento do certificado; alimenta o aviso |
| `Dias_Aviso_Antes` (opcional) | Quantos dias antes avisar (padrão sugerido: 60; o primeiro vencimento recebido é 16/01/2027). Mesmo padrão de `Dias_Aviso_Vencimento` do canal |
| `Situacao` | {ativo, aguardando_troca, substituido, vencido}: `aguardando_troca` é o certificado novo já publicado, **confiado antes** da data de troca do banco |
| `ID_Documento_Certificado` (opcional) | O arquivo público do certificado (`Cad_Documento`) |
| `Data_Inicio_Uso_Banco` (opcional) | Versão 7: a data em que o **banco** passa a apresentar este certificado, que **não é** a do início da validade dele: os arquivos do BB vêm em pastas "válido a partir de 26/10" e "até 25/10", e o certificado novo já tinha sido emitido em setembro. É esta data que diz quando o antigo deixa de valer na prática; o ERP confia nos dois até lá (R61) |
| `Origem_Da_Cadeia` (opcional) | Versão 7: {autoridade_publica, pki_do_banco}: o BB trocou o certificado do webhook de produção, em 04/11/2026, de uma autoridade pública (GeoTrust e DigiCert) para a **autoridade do próprio banco** (AC Banco do Brasil v3), que não consta das listas de confiança dos sistemas; a de homologação já era assim. A raiz do banco entra **só** na lista de quem chama o webhook, nunca na lista geral (R61) |


## 4.20 `Cad_Conta_Bancaria_Carteira` (com vigência, 14 campos): As carteiras de cobrança registradas em cada banco

Pedido de Alberto (23/11/2026): "em todos os bancos tem que abrir para criar o número da carteira; deixar cadastrado para cada banco as carteiras registradas neles". Uma linha por **conta bancária e carteira**, com a variação, o convênio e a modalidade, **criada pelo usuário em qualquer banco**: nada é fixo no ERP nem no driver. O item de cobrança aponta para a carteira (`ID_Carteira_Cobranca`); sem escolha, vale a carteira marcada como padrão da conta. Os campos `Codigo_Convenio`, `Codigo_Variacao_Carteira` e `Modalidade_Cobranca` do canal passam a valer só para a conta que não cadastrou carteira. **Leitura minha:** o convênio mora na carteira (o mesmo banco pode ter vários convênios, um por carteira). Chave de negócio: conta bancária, número da carteira, variação e `Vigencia_Inicio`. **A Caixa (versão 16):** o campo de carteira do CNAB 240 tem 1 posição e o retorno traz o `1` para cobrança simples; o convênio tem 7 posições e **não há campo de variação**; o nosso número leva 2 posições de modalidade mais 15 de identificação.

| Campo | Regra |
|---|---|
| `ID_Conta_Bancaria_Carteira` e `ID_Conta_Bancaria_Carteira_Versao` | Identidade e chave da versão (2 campos) |
| `ID_Conta_Bancaria` | A conta no banco a que a carteira pertence (o banco vem da conta) |
| `Numero_Carteira` | O número da carteira como o banco o identifica, escrito pelo usuário; cada banco usa um código e o ERP não os fixa; campo de identidade |
| `Codigo_Variacao_Carteira` (opcional) | A variação da carteira, quando o banco a exige (o BB) |
| `Codigo_Convenio` (opcional) | O convênio de cobrança desta carteira, quando o banco trabalha por convênio (BB, Caixa, Bradesco e outros); vazio usa o `Convenio_Cobranca` da conta |
| `Modalidade_Cobranca` (opcional) | {simples_com_registro, simples_sem_registro, vinculada, descontada, caucionada, cessao, financiada_vendor}: a modalidade da carteira no banco |
| `Descricao` (opcional) | Nome para a tela (por exemplo, "Cobrança simples registrada") |
| `Padrao` | Verdadeiro na carteira que vale quando o título não escolhe uma; uma só por conta (aviso do Motor se houver mais de uma) |
| `Situacao_Carteira` | {ativa, suspensa, encerrada}: a situação da carteira no banco; só a ativa recebe título novo |
| `Data_Habilitacao_Banco` (opcional) | Quando o banco habilitou a carteira (conferência com o contrato) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |


## 4.21 `Cad_Rh_Parametro_Vencimento_Encargo` (com vigência, 13 campos): O vencimento do FGTS (e de outros encargos) como parâmetro

Pedido de Alberto (23/11/2026): «deixar a data de vencimento do FGTS em parâmetro, pois hoje é uma data mas pode mudar a qualquer momento». O vencimento deixa de ser texto do documento da Folha e passa a ser uma **linha com vigência**: quando a regra mudar, entra uma versão nova, sem mudar programa. O título do FGTS (e a data que o motor bancário paga) lê **este parâmetro** (Q250-46). **Carga provisória de uma linha, do FGTS:** o manual do FGTS Digital (versão 1.70, 12/06/2026) diz **dia 20 do mês seguinte, antecipando se não for dia útil**, e o documento 11 diz dia 7: **a carga leva o dia 20, provisório, até o contador confirmar (C374)**. Chave de negócio: empresa (ou todas), tipo de encargo e `Vigencia_Inicio`.

| Campo | Regra |
|---|---|
| `ID_Parametro_Vencimento_Encargo` e `ID_Parametro_Vencimento_Encargo_Versao` | Identidade e chave da versão (2 campos) |
| `ID_Empresa` (opcional) | A empresa a que a regra vale; vazio vale para todas |
| `Tipo_Encargo` | {fgts, inss, irrf, outro}: o encargo; a carga inicial só tem o `fgts`, e os outros entram quando o documento da Folha os ligar a este parâmetro |
| `Regra_Vencimento` | {dia_fixo_mes_seguinte, dia_util_n_mes_seguinte}: o dia fixo do mês seguinte à competência, ou o enésimo dia útil do mês seguinte |
| `Dia_Vencimento` | O dia (de 1 a 31) ou o número do dia útil, conforme a regra |
| `Ajuste_Dia_Nao_Util` | {antecipa, posterga}: o que fazer quando a data cai em dia sem expediente bancário (no FGTS Digital, antecipa) |
| `Ato_Legal` (opcional) | A norma ou o manual que fundamenta a regra (por exemplo, "Manual do FGTS Digital 1.70, 12/06/2026") |
| `Situacao_Dado` | {provisorio, validado}: a carga sai provisória até o contador validar |
| `ID_Instancia_Aprovacao` (opcional) | A validação do contador (área validacao_dado_legal) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |


## 4.22 `Cad_Cobranca_Parametro` (com vigência, 6 campos, **desenhada na versão 21 e aplicada na revisão 58**): O parâmetro global do boleto com Pix

Resposta de Alberto à Q250-16 (a), no boleto (D-N666): **a opção de o boleto aceitar Pix ou não é do usuário e vale para todos os boletos**, não é escolhida boleto a boleto. Leitura minha: um **parâmetro global**, com a **vigência** do dicionário (a mudança fica registrada), sem empresa nem conta (se um dia a Mlegate quiser por empresa ou por conta, entra campo opcional, como no parâmetro do vencimento do FGTS, seção 4.21). **Esta entidade foi aplicada ao dicionário na revisão 58 (documento 256, «consolidar» de 24/11/2026).**

| Campo | Regra |
|---|---|
| `ID_Cobranca_Parametro` e `ID_Cobranca_Parametro_Versao` | Identidade e chave da versão (2 campos) |
| `Boleto_Com_Pix` | Booleano: verdadeiro = todo boleto **novo** sai com Pix (o produto `boleto_com_pix` do banco); falso = sai **sem Pix** (R129) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |

**Efeito na revisão 58:** 1.269 entidades (+1), 14.934 campos (+6), 276 entidades mestres (+1), 1.545 tabelas físicas (+2: a entidade e a tabela de versão). Os campos do item de cobrança (`Tipo_Pix_Boleto`, `Pix_Copia_E_Cola_Banco` e `Url_Qr_Code_Pix_Banco`) continuam como estão: passam a ser **preenchidos pelo motor** a partir do parâmetro e da resposta do banco, e não escolhidos pelo usuário.

## 4.23 `Cad_Rh_Parametro_Pagamento_Folha` (com vigência, 8 campos, **aplicada na revisão 59 (D-N690)**): O convênio de folha como parâmetro

Resposta de Alberto à Q250-71 (D-N686): **a empresa tem convênio com os bancos para o envio da folha, isso tem de ser parâmetro e pode trocar de banco a qualquer momento.** Leitura minha: uma entidade **com vigência** que diz **qual canal** (banco, conta e convênio, em `Cad_Conta_Bancaria_Canal`) a folha usa **por padrão**; quando a Mlegate trocar de banco, entra uma **versão nova** com outro canal e a data de início, e **as folhas novas** passam a sair por ele. **As remessas já enviadas não mudam** (R8) e a folha de uma competência antiga **continua apontando o canal em que foi paga**. O usuário ainda pode **escolher outra conta ao processar** ou **dividir entre contas** (R124); o parâmetro só dá o **padrão**. **Esta entidade é proposta: entra no dicionário só se você aprovar (Q250-73) e escrever «consolidar».**

| Campo | Regra |
|---|---|
| `ID_Parametro_Pagamento_Folha` e `ID_Parametro_Pagamento_Folha_Versao` | Identidade e chave da versão (2 campos) |
| `ID_Empresa` (opcional) | A empresa a que a regra vale; vazio vale para todas |
| `ID_Conta_Bancaria_Canal` | O **canal** (banco, conta, convênio e produto `pagamento`) que a folha usa; é ele que diz qual driver, qual convênio e qual layout |
| `Padrao` | Booleano: verdadeiro = o canal que o ERP **sugere** ao processar a folha; podem existir **vários** canais vigentes (para dividir a folha entre bancos) e **um** é o padrão |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Vigência padrão do dicionário (3 campos) |

**Se aprovada no «consolidar»:** 1.270 entidades (+1), 14.942 campos (+8), 277 entidades mestres (+1), 1.547 tabelas físicas (+2), 1 chave estrangeira nova para `Cad_Empresa` e 1 para `Cad_Conta_Bancaria_Canal` (14.943 campos se o `Meio_Transmissao` também entrar). **Alternativa sem entidade nova:** o usuário escolhe a conta a cada folha (R124) e o canal guarda o convênio; funciona, mas **não há padrão** nem histórico da troca de banco.
