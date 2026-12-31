**ERP — ESPECIFICAÇÃO TÉCNICA · FASE 2 · MÓDULO 6**

**Tesouraria**

*Conta bancária, extrato, conciliação, remessa/retorno bancário (CNAB, API, Open Finance), painel de gestão de caixa, aging, devedores duvidosos e régua de cobrança*

*Revisão 27 --- consolidação da revisão 117 do dicionário (documentos 420 e 421; D-N1055 a D-N1057): sem entidade nova. Únicos declarados onde faltavam.*

*Revisão 26 --- consolidação da revisão 91 do dicionário (documento 339, Q339-5): no óbito, um item de pagamento para cada recebedor. Só texto.*

*Revisão 25 --- consolidação da revisão 89 do dicionário (documento 334; D-N909 a D-N911): **4 entidades com vigência ganham chave e trava de período**. A lista está no anexo, seção 23.*

*Revisão 24 --- consolidação da revisão 88 do dicionário (documento 332; D-N903 a D-N907): **correção das definições** (identidades, obrigatoriedade, tamanhos e unicidades). Nenhuma entidade nem campo novo. A lista completa está no anexo, seção 22.*

*Revisão 23 --- consolidação da revisão 87 do dicionário (documento 330; D-N899 a D-N901): **nenhuma entidade nova** e **1 campo novo** (`Mov_Pgto_Loja_Estorno.Valor_Taxa_Devolvida`); **1 valor de enumeração** (`contestada` em `Mov_Pgto_Loja_Cobranca.Situacao`). Entram **PE5, PE9** e a parte da Tesouraria de PE8 e PE10 (anexo, seção 21).*

*Revisão 22 --- consolidação da revisão 84 do dicionário (documento 324; D-N888 a D-N890): **nenhuma entidade nem campo novo**. Texto novo em `Mov_Remessa_Bancaria_Item.Status_Autorizacao_Api`: o consentimento fica como veio do banco, e **o que acontece com o título é regra do Contas a Pagar e da Cobrança** (OF1, arquivo 08, anexo 21).*

*Revisão 21 --- consolidação da revisão 83 do dicionário (documento 322; D-N885 a D-N887): **nenhuma entidade nem campo novo**. Entra a **regra PE4** da Tesouraria e do Contas a Pagar (anexo, seção 20): conferir o repasse, reconhecer a comissão só no crédito, titularidade por vigência e título a pagar ao cliente. As **PE1 a PE3** estão nos arquivos 05 e 08. A **seção 17** (motor de pagamento de loja) fica só com o que é do canal; cada regra PL tem a nota do lado do emissor.*

*Revisão 20 --- consolidação da revisão 82 do dicionário (documento 320; D-N882 e D-N883): **nenhuma entidade nem campo novo**. Entram as **regras BE3, BE4 e BE6** da **Cobrança** (anexo, seção 19): cobrar Pix Automático só com a autorização aprovada, boleto de proposta com consentimento, protesto só por decisão da régua, e o **envio do boleto por pedido** aos motores de e-mail e de WhatsApp. O **motor de envio bancário** fica só com o que o banco exige (janelas do Banco Central, formatos, tradução de código).*

*Revisão 19 --- consolidação da revisão 80 do dicionário (documento 314; D-N863, «consolidar» de 10/12/2026, com a leitura do manual CNAB 400 de retorno e da API Pagamentos em Lote do Banco do Brasil, documento 313; **nenhuma entidade nova e 7 campos novos**): `Mov_Remessa_Bancaria_Item_Tributo` (+4 campos, `Valor_Desconto_Tributo`, `Valor_Outras_Deducoes_Tributo`, `Valor_Outros_Acrescimos_Tributo` e `Codigo_Identificador_Tributo`, e o valor `gru` em `Tipo_Tributo`), `Mov_Remessa_Bancaria` (+2, `Forma_Debito_Lote` e `Aceita_Tarifa_Float`) e `Mov_Remessa_Bancaria_Item` (+1, `Numero_Documento_Debito`). Os mapas de ocorrências do Santander, do Itaú, do Bradesco e do Banco do Brasil (400) vão na **Carga**, não no dicionário.*

*Revisão 18 --- consolidação da revisão 79 do dicionário (documento 302 e D-N844 e D-N847: gestão de caixa, motor nº 37, aprovado em 09/12/2026): **4 entidades novas** (anexo, seção 18: `Cad_Conta_Aplicacao_Condicao`, `Mov_Caixa_Movimento_Proprio`, `Cad_Caixa_Previsao_Avulsa` e `Mov_Caixa_Projecao_Retrato`, 54 campos), **1 campo novo** em `Cad_Conta_Bancaria` (`Eh_Saldo_Restrito`) e **1 valor de enumeração** em `Mov_Conciliacao_Bancaria.Origem_Tipo` (`mov_caixa_movimento_proprio`). A projeção do caixa é **consulta, nunca dado guardado**; só o retrato diário é gravado, para medir a precisão (CX1 a CX13). **Três valores de enumeração do lote contábil e 17 parâmetros** estão no arquivo 01, anexo 51.*

*Revisão 17 --- consolidação da revisão 72 do dicionário (documento 288 e D-N777, D-N783 a D-N785): **8 entidades novas** do motor de pagamento de loja (anexo, seção 17: canal, taxa, regra de titularidade da comissão, apuração da comissão, cobrança, aviso, estorno e códigos de retorno). Nenhuma entidade existente muda; a Celcoin segue como canal do motor bancário e o canal de loja aponta o mesmo (Fase 0, seção 45).*

*Revisão 16 --- consolidação da revisão 71 do dicionário (documento 285 e D-N773: Q285-1): 3 campos de texto trocados por referência ao cofre de segredos cifrado (`Cad_Conta_Bancaria_Canal`: `ID_Segredo_Client` e `ID_Segredo_Chave_Aplicacao`; `Cad_Conta_Bancaria_Canal_Webhook`: `ID_Segredo_Callback`); nenhuma entidade nova (Fase 0, seção 44.4).*

*Revisão 15 --- consolidação da revisão 59 do dicionário (documento 250, versão 44 (D-N680, D-N688 e D-N689: meio de transmissão no canal, layout por carteira e convênio de folha em parâmetro, aprovados por Alberto)): 2 entidades existentes alteradas; o campo Meio_Transmissao no canal da conta (portal_manual, host_a_host, api, van) e o campo Layout_Cnab na carteira, que troca o layout padrão da conta (documento 250, Q250-67 e Q250-63).*

*Revisão 14 --- consolidação da revisão 58 do dicionário (documento 250, versão 34 (D-N666 e D-N675: boleto com ou sem Pix em parâmetro global e débito veicular do Bradesco)): 1 entidade nova (anexo, seção 16); 2 entidades existentes alteradas; o parâmetro global do boleto com ou sem Pix (`Cad_Cobranca_Parametro`, com vigência) e o valor `debito_veicular` em `Produto` da matriz de capacidades e do canal da conta (documento 250, D-N666 e D-N675).*

*Revisão 13 --- consolidação da revisão 56 do dicionário (documento 250, versão 16 (D-N639 a D-N658: motor de envio bancário para qualquer banco, pelas recomendações; sem o estoque proativo do documento 251)): 15 entidades novas (anexo, seção 15); 5 entidades existentes alteradas; o motor de envio bancário para qualquer banco: 15 entidades novas (driver, capacidades, canal, webhook, mensagem, histórico, mapa de ocorrências, DDA, Pix Automático, dados de tributo e de cobrança do item e certificados dos bancos) e 53 campos novos na remessa, no item de remessa, no retorno, no item de retorno e no extrato (documento 250).*

*Revisão 12 --- consolidação da revisão 25 do dicionário (documentos 94, 99, 107, 116, 120, 123 a 129 e 132, com as respostas de Alberto de 26 e 27/10/2026): 1 entidades novas (anexo, seção 14); 3 entidades existentes alteradas; a ordem de pagamento ao exterior, o retorno com contrato, taxa e valor do câmbio e o indicador da conta bancária (documentos 124 e 129).*

*Revisão 11 --- consolidação da revisão 23 do dicionário (documentos 113 e 114, com as respostas de Alberto de 26/10/2026 (Q113-6 e Q114-1 a Q114-4)): 1 entidades existentes alteradas; valor boleto na forma de lançamento da remessa bancária (documento 113).*

*Revisão 10 --- consolidação da revisão 22 do dicionário (documentos 110, 111 e 112, com as respostas de Alberto de 26/10/2026): 1 entidades existentes alteradas; texto da conciliação bancária para a diferença em dinheiro do encontro de contas (documento 111).*

*Revisão 9 --- consolidação da revisão 21 do dicionário (documentos 100 a 106, com as respostas de Alberto de 22/10/2026): 1 entidades existentes alteradas; IBAN, código de roteamento e moeda da conta bancária; agência e número da conta opcionais fora do Brasil (documento 106).*

*Revisão 8 — construída junto com a revisão 42 da Fase 0: tipo lógico "código (n)" definido por Alberto — todo campo que identifica algo (inscrição, documento, agência, conta, número e série de nota, matrícula, código oficial) é caractere, nunca numérico: os zeros à esquerda fazem parte do código, e o padrão pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos revistos: Agencia, Agencia_Favorecido, Carteira_Cobranca, Chave_Pix, Chave_Pix_Favorecido, Codigo_Banco_Favorecido, Codigo_Barras, Conta_Favorecido, Convenio_Cobranca, Digito_Agencia, Digito_Conta, Documento_Banco, Nosso_Numero, Numero_Conta.*

*Revisão 7 — Bloco 1 (fundação) da validação geral do dicionário pedida por Alberto, construído junto com a revisão 41 da Fase 0 — vigência explícita em todas as tabelas com o trio Vigencia_Inicio/Vigencia_Fim/Motivo_Vigencia (fim inclusivo e sempre preenchido, 31/12/9999 quando indefinido) e ID da versão nos cadastros mestres referenciados; Cad_Conta_Bancaria passa a referenciar Cad_Instituicao_Financeira (Fase 0) em vez do código do banco em texto livre.*

*Revisão 6 — mecanismo transversal de fechamento de período (Fase 0, seção 10, revisão 37): a execução do pagamento (remessa, seção 5, e a baixa automática gerada pelo retorno bancário, seção 6) passa a respeitar o bloco de fechamento "tesouraria" — o MESMO bloco, não um bloco coordenado, que trava Mov_Titulo e Mov_Titulo_Baixa no documento Fase 2 Contas a Pagar/Receber (revisão 9 daquele documento, mesma consolidação), ainda que essas duas entidades estejam fisicamente cadastradas lá: nenhum pagamento pode ser executado com data dentro de uma competência já fechada, para a mesma Filial, naquele bloco*

*Revisão 5 — ciclo "consolidar": remessa de pagamento passa a cobrir a folha de verdade, pedido por Alberto — Mov_Remessa_Bancaria ganha ID_Tipo_Servico_Lote (fornecedor/salário/tributo, códigos CNAB 20/30/22); Mov_Remessa_Bancaria_Item ganha Forma_Lancamento=cartao_salario/codigo_barras, Codigo_Barras (Segmento O, tributo) e Tipo_Conta_Favorecido (conta-salário x corrente/poupança, Fase 0 revisão 30) — construído junto com a consolidação de Folha & RH (revisão 5) e Contas a Pagar/Receber (revisão 8)*

*Revisão 4 — ciclo "consolidar": confirmação, sem mudança estrutural, de que ID_Autorizacao_Api/Status_Autorizacao_Api já cobre de forma genérica o fluxo Pay by Bank; Revisão 3 — canais de transmissão CNAB/API/Open Finance, conta bancária com poupança, tela de consistência do retorno, notificação da régua, bandas de aging configuráveis, sugestão de devedor duvidoso e integração do bloqueio de crédito em CRM & Vendas, a pedido de Alberto*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o sumário e pressione F9 (ou clique com o botão direito e escolha "Atualizar campo").*

1\. Introdução

Este documento especifica o módulo de Tesouraria, no mesmo formato usado nos cinco módulos já entregues (Planejamento & Orçamento, Compras, Estoque, CRM & Vendas, Contas a Pagar/Receber): função e dados juntos, entidade por entidade, sempre referenciando os motores transversais da Fase 0 (Cad_Participante, Cad_Grupo_Economico, Cad_Conta_Contabil, Cad_Classe_Sistema, Cad_Empresa, Cad_Usuario) e o módulo que este documento estende diretamente — Contas a Pagar/Receber (Mov_Titulo, Mov_Titulo_Baixa, Limite de Crédito) — em vez de redefini-los.

"Vamos para o próximo passo", a instrução que abriu esta especificação, foi respondida escolhendo Tesouraria entre as duas opções que o próprio documento de Contas a Pagar/Receber deixava em aberto (seção 1 daquele documento: "Fica, portanto, como gancho explícito para quando esses dois módulos forem detalhados" — referindo-se a Tesouraria e Contabilidade & Fiscal) — Alberto confirmou Tesouraria. Segue exatamente a ordem do Documento Analítico original (Fase 2, junto de Contas a Pagar/Receber e Contabilidade & Fiscal).

O Documento Analítico descreve o módulo assim: "Funciona como painel de gestão, não como tela puramente operacional: tem visão prospectiva (o que vence nos próximos dias) e retrospectiva (o que ficou pendente de dias anteriores) — nunca apenas o dia corrente. Sugere aplicação financeira para sobra de caixa, sem impor, e não há parâmetro fixo de caixa mínimo — fica a critério do gestor com base na informação em tela. A régua de cobrança escala deliberadamente do gentil ao definitivo: um aviso discreto próximo do vencimento, uma notificação de pendência pouco depois do atraso, e só além de um número configurável de dias o bloqueio de novas vendas e a zeragem do limite de crédito — sempre com alerta cruzado para Vendas, Gestor de Vendas e Financeiro, porque cobrança nunca é assunto isolado da Tesouraria." Dependências declaradas: "Depende de: Contas a Pagar/Receber, bancos (API/CNAB) \| Alimenta: Contabilidade, painel de gestão executivo."

Este documento reaproveita, sem redefinir, o que os módulos anteriores já prepararam especificamente para este momento: Cad_Conta_Contabil.ID_Tipo_Conta=Banco (Fase 0, ver mapTable daquele documento) — cada conta bancária de fato (seção 2, abaixo) associa-se a uma ou mais dessas contas contábeis; Mov_Titulo e Mov_Titulo_Baixa (Contas a Pagar/Receber, seções 2 e 3) — o painel de gestão (seção 7) é uma consulta sobre eles, não uma tabela nova, e a conciliação bancária (seção 4) e a baixa automática por remessa/retorno bancário (seção 6) geram/casam registros neles sem mudar sua estrutura; e Limite de Crédito por Grupo Econômico/CNPJ Raiz/individual (Contas a Pagar/Receber, seção 6) — a régua de cobrança (seções 9 e 10) soma-se a ele como um segundo gatilho de bloqueio, independente, sem alterar aquela fórmula, agora integrado de fato em CRM & Vendas (seção 10).

*Assunção de escopo desta revisão, explícita para sua confirmação: este documento cobre a movimentação bancária de fato que Contas a Pagar/Receber deliberadamente deixou de fora (extrato, conciliação, remessa/retorno bancário, cadastro físico de conta bancária) e a régua de cobrança que o Documento Analítico atribui a este módulo. NÃO cobre: a integração de execução automática (rotina agendada que efetivamente dispara o aviso/notificação/bloqueio) — fica, como de costume neste dicionário, a critério da camada de aplicação; nem o cálculo de rendimento/perda de aplicação financeira em si (Mov_Conta_Contabil_Evento, já especificado em Contas a Pagar/Receber, seção 9).*

A Revisão 3 incorpora uma extensa sequência de comentários de Alberto sobre a Revisão 2, ao longo de várias rodadas — resumidos abaixo por tema, com o detalhe de cada um nas seções correspondentes:

- Canal de transmissão: Mov_Cnab_Remessa/Retorno e seus itens passam a se chamar Mov_Remessa_Bancaria/Mov_Retorno_Bancario (nome canal-neutro), com um novo campo Canal_Transmissao {arquivo_cnab, api, open_finance} e rastreio do provedor técnico de integração (ex.: Celcoin) via ID_Provedor_Integracao — seções 5 e 6.

- Conta bancária: a mesma chave banco+agência+conta passa a poder representar até três contas contábeis simultâneas — corrente, poupança e aplicação — seção 2.

- Extrato: refinamento da origem de importação para incluir a API de Dados Cadastrais e Transacionais do Open Finance, e critério explícito de sugestão automática de classificação — seção 3.

- Retorno bancário: mesmo detalhamento de valores (principal, desconto, abatimento, multa, juros, IOF) já usado na remessa, e uma tela de consistência estruturada para tratar ocorrências sem remessa correspondente — seção 6.

- Painel de gestão: bandas de aging configuráveis por empresa, com personalização individual por usuário — seção 7.

- Devedores duvidosos: sugestão automática a partir do aging, com efetivação sempre manual — seção 8.

- Régua de cobrança: canal de notificação explícito (CRM + e-mail, via o novo cadastro de e-mails do participante em Fase 0) e integração de fato do gatilho de bloqueio dentro de Mov_Cotacao_Venda (CRM & Vendas), sempre no nível de grupo econômico — seções 9 e 10.

*Dois patches em módulos já entregues acompanham esta revisão, fechando ganchos que vinham desde a Revisão 2 deste documento: Contas a Pagar/Receber (Mov_Titulo_Baixa ganha origem CNAB/manual) e CRM & Vendas (integração do bloqueio de crédito/cobrança dentro da cotação de venda) — ambos detalhados nas seções 6, 10 e 11.*

2\. Conta Bancária

Fase 0 já previa, desde antes de qualquer módulo financeiro existir, que Cad_Conta_Contabil.ID_Tipo_Conta=Banco restringiria "a escolha de conta numa baixa financeira" — mas aquela entidade é o registro CONTÁBIL da conta (plano de contas, CTA, saldo). Falta o registro BANCÁRIO de fato: agência, número, banco, dados de cobrança. Esta seção fecha essa lacuna com uma extensão da identidade bancária física — cada conta bancária real do dia a dia É uma Cad_Conta_Bancaria (agência, número, banco) mais os dados operacionais abaixo.

Comentário de Alberto sobre a Revisão 2: a mesma chave banco+agência+conta pode representar, ao mesmo tempo, conta corrente, poupança E aplicação — não apenas corrente+aplicação, como a Revisão 2 assumia. A separação contábil em si já era garantida pela estrutura existente desde antes deste documento — Mov_Lancamento sempre referencia UMA Cad_Conta_Contabil específica, e o saldo de cada uma já é apurado de forma independente por Cad_Conta_Contabil.ID_Tipo_Conta. O que faltava era só a Cad_Conta_Bancaria conseguir apontar para as TRÊS pontas contábeis que podem compartilhar a mesma identidade bancária, não só duas — por isso o vínculo, nesta revisão, passa a três, todos opcionais (a estrutura não impõe qual deles é obrigatório, já que uma conta pode existir só para aplicação vinculada a outra agência/conta, por exemplo). O campo Tipo_Conta_Bancaria {corrente, poupanca}, que a Revisão 2 mantinha como modalidade bancária da conta, fica redundante com essa mudança — assumia um único tipo por linha de Cad_Conta_Bancaria, o que deixou de ser verdade; é removido nesta revisão, e o tipo de cada ponta passa a ser inferido diretamente por qual(is) vínculo(s) estão preenchidos.

Cad_Conta_Bancaria

Os dados bancários operacionais de uma conta — agência, número, banco, e os parâmetros necessários para cobrança (convênio/carteira) e para arquivos CNAB. Pode amarrar até três contas do plano de contas (Cad_Conta_Contabil): corrente, poupança e aplicação, cada uma independente, todas opcionais estruturalmente.

*Vigência: sim — mesmo tratamento de vigência de Cad_Conta_Contabil, do qual esta entidade é uma extensão direta.*

|                                 |                                                                        |                                                                                                                                                                                                                                                                                                                         |
|---------------------------------|------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Bancaria** | *identificador* | — |
| **ID_Conta_Bancaria_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Conta_Bancaria_Versao). ID_Conta_Bancaria é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2. |
| **ID_Conta_Contabil_Corrente** | *referência (Cad_Conta_Contabil, ID_Tipo_Conta = Banco, opcional)* | O vínculo contábil do lado conta corrente. Deixou de ser obrigatório nesta revisão (3): uma Cad_Conta_Bancaria que representa só uma poupança ou só uma aplicação vinculada a outra conta, por exemplo, pode não ter lado corrente — regra de negócio (pelo menos um dos três vínculos preenchido), não estrutural. |
| **ID_Conta_Contabil_Poupanca** | *referência (Cad_Conta_Contabil, ID_Tipo_Conta = Banco, opcional)* | Adicionado nesta revisão (3), a pedido de Alberto: a mesma chave banco+agência+conta pode ter, além da corrente, um saldo de poupança sob sua própria conta contábil. |
| **ID_Conta_Contabil_Aplicacao** | *referência (Cad_Conta_Contabil, ID_Tipo_Conta = Aplicação, opcional)* | Preenchido quando esta mesma agência/conta também movimenta uma aplicação financeira vinculada — o saldo em aplicação fica, contabilmente, numa Cad_Conta_Contabil própria (Aplicação), separada da corrente e da poupança, mas identificada pela mesma Cad_Conta_Bancaria física. |
| **ID_Filial** | *referência (Cad_Filial)* | A filial titular da conta, perante o banco. |
| **ID_Instituicao_Financeira** | *referência (Cad_Instituicao_Financeira, Fase 0)* | Substitui o antigo Codigo_Banco em texto livre (revisão 7): o banco pelo cadastro do BACEN — código COMPE e ISPB. |
| **Agencia** | *código (até 5), opcional* | Revisão 21 (D-N351, documento 106): opcional; obrigatória quando a instituição é brasileira. |
| **Digito_Agencia** | *código (1), opcional* | — |
| **Numero_Conta** | *código (até 20), opcional* | Revisão 21 (D-N351, documento 106): opcional; obrigatório quando a instituição é brasileira. No exterior vale o número ou o IBAN (um dos dois). |
| **Digito_Conta** | *código (até 2), opcional* | — |
| **Iban** | *código (34), opcional* | Revisão 21 (D-N351): O IBAN da conta, quando o país usa. |
| **Tipo_Identificador_Conta** | *enumeração {agencia_numero, iban}* | Revisão 25 (D-N377 e D-N379 a D-N381, documento 129, Q129-1, Q129-3 e Q129-8, respondidas por Alberto em 27/10/2026): como a conta é identificada: por agência e número ou pelo IBAN. Obrigatório. Na carga das contas atuais, agencia_numero. No Brasil, agência e número são obrigatórios e identificam sempre; o IBAN, opcional, representa a mesma conta, e iban como principal em instituição brasileira **bloqueia**. Fora do Brasil o campo diz qual é o principal: com agencia_numero, Numero_Conta é obrigatório; com iban, o Iban é obrigatório. Conferência de aviso do IBAN brasileiro (29 posições: BR, 2 dígitos de controle, ISPB de 8, agência de 5 sem dígito, conta de 10 com dígito, tipo de conta e titular) contra o ISPB da instituição, a agência e o número. A unicidade (mesmo IBAN, ou mesma instituição, agência e número, na mesma vigência) é conferida pela camada de integração em cada identificador preenchido. |
| **Codigo_Roteamento** | *código (20), opcional* | Revisão 21 (D-N351): O identificador local do banco ou agência, quando o país usa: ABA nos EUA, BSB na Austrália, sort code no Reino Unido, entre outros. Um campo só, porque cada país usa um só tipo. |
| **ID_Moeda_Conta** | *referência (Cad_Moeda), opcional* | Revisão 21 (D-N351): A moeda da conta. Vazio vale a moeda funcional da empresa. Serve para avisar quando o título está em outra moeda (Q106-4). |
| **Convenio_Cobranca** | *código (até 20), opcional* | Código do convênio de cobrança junto ao banco — exigido para gerar remessa de cobrança (seção 5) nesta conta. |
| **Carteira_Cobranca** | *código (até 20), opcional* | Código da carteira de cobrança associada ao convênio. |
| **Layout_Cnab** | *enumeração {240, 400}, opcional* | O layout usado nos arquivos de remessa/retorno desta conta quando Canal_Transmissao=arquivo_cnab (seção 5) — vazio quando a conta só opera por API/Open Finance. |
| **Chave_Pix** | *código (até 77), opcional* | — |
| **Data_Encerramento** | *data, opcional* | Quando preenchida, a conta está encerrada para novas baixas/remessas, mas seu histórico (extrato, conciliação, remessas/retornos já processados) permanece consultável — nenhum Status separado, mesma filosofia de "nunca armazenar o que é derivável": conta ativa é, simplesmente, Data_Encerramento nula ou futura. |
| **Eh_Saldo_Restrito** | *booleano, opcional* | Revisão 79 (documento 302; Q302-8): conta **vinculada, bloqueada ou de terceiros**. Fica **fora do caixa livre** e da sobra sugerida (CX6). Vazio vale falso. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 21 --- campos novos: Iban, Codigo_Roteamento, ID_Moeda_Conta; campos alterados: Agencia, Numero_Conta.*

*Revisão 25 --- campos novos: Tipo_Identificador_Conta.*

3\. Extrato Bancário

O registro literal do que o banco informa ter movimentado em uma conta — via arquivo de retorno CNAB, API bancária, API de Open Finance, ou lançado manualmente quando nenhuma automação está disponível. Fidelidade ao valor real, mesma filosofia de todo o dicionário: esta linha nunca é editada para "corrigir" o que o banco informou — uma divergência é tratada na conciliação (seção 4), nunca reescrevendo o extrato.

Mov_Extrato_Bancario

Uma linha de movimento bancário, como informado pelo próprio banco.

*Vigência: não — é o registro de um evento externo (o que o banco informou), nunca editado depois de importado; a classificação é preenchida à parte, sem alterar os demais campos.*

|                                   |                                                                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-----------------------------------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Linha_Extrato** | *identificador* | — |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | — |
| **Data_Movimento** | *data* | A data em que o banco processou o movimento — não necessariamente a data de importação deste registro no sistema. |
| **Tipo** | *enumeração {credito, debito}* | Mesma lógica já usada em Mov_Conta_Contabil_Evento e Mov_Titulo (Contas a Pagar/Receber): puramente estrutural, decide o sinal do Valor. |
| **Valor** | *número* | Sempre positivo — o sinal vem de Tipo, nunca do próprio valor. |
| **Historico_Banco** | *texto* | A descrição literal enviada pelo banco — texto livre, nunca reinterpretado ou editado por este sistema. |
| **Documento_Banco** | *código (até 30), opcional* | O identificador que o próprio banco atribui ao movimento (nosso número, código de transação, id de PIX), quando informado. |
| **Origem_Importacao** | *enumeração {cnab_retorno, api_banco, api_open_finance, manual}* | Como esta linha chegou ao sistema. api_open_finance, adicionado nesta revisão (3): a linha veio da API de Dados Cadastrais e Transacionais do Open Finance (extrato/saldo em near-real-time, defasagem regulatória de até 5 minutos), diferente de api_banco (API proprietária do próprio banco onde a Mlegate já tem conta) e de cnab_retorno (arquivo em lote). |
| **ID_Retorno_Item** | *referência (Mov_Retorno_Bancario_Item, opcional)* | Preenchido quando Origem_Importacao=cnab_retorno — de qual item do arquivo de retorno (seção 6) esta linha de extrato nasceu. |
| **Data_Importacao** | *data/hora* | Quando este registro entrou no sistema — pode ser bem depois de Data_Movimento, em importação em lote; em near-real-time quando Origem_Importacao=api_open_finance ou api_banco. |
| **ID_Classificacao** | *referência (Cad_Classe_Sistema, domínio = tipo_classificacao_extrato, opcional)* | Muitas vezes só o Historico_Banco (texto livre do banco) não permite identificar do que se trata a linha — este campo dá uma categoria de triagem (ex.: tarifa, pix_recebido, pix_enviado, ted, boleto_pago, rendimento, emprestimo, transferencia_entre_contas, outro), independente/anterior à conciliação (seção 4, o vínculo estrutural com o registro interno específico). Domínio aberto, mesmo padrão de Cad_Classe_Sistema já usado no resto do dicionário. |
| **Tipo_Classificacao** | *enumeração {automatica, manual}, opcional* | Automática quando o sistema sugere a classificação reaproveitando o Motor de Regras (Fase 0) — ver critério abaixo —, manual quando um usuário classifica diretamente. |
| **ID_Participante_Classificacao** | *referência (Cad_Participante, opcional)* | Quem confirmou a classificação — preenchido mesmo quando Tipo_Classificacao=automatica, porque Alberto foi explícito que a classificação automática precisa de validação do operador, não é aplicada sem revisão humana. |
| **Data_Classificacao** | *data, opcional* | — |
| **Codigo_Lancamento_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O código do lançamento como o banco manda (o `codigoLancamento` do Bradesco tem 5 posições; a FAQ de tributos cita 907 tributos, 978 gás, 982 água, 983 luz e 984 telefone). O mapa de ocorrências (R10) o traduz em tipo de lançamento; sem mapa, alerta |
| **Saldo_Apos_Lancamento** | *número, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O saldo da conta logo depois do lançamento, como o banco devolve; serve para conferir o extrato importado, linha a linha, contra o saldo do banco |
| **Situacao_Lancamento** | *enumeração {definitivo, do_dia, futuro, em_processamento}, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Valor `em_processamento` na 7: {definitivo, do_dia, futuro, em_processamento}: o extrato do Bradesco traz D-1 e o histórico (definitivos) e também o **D0** e os **lançamentos futuros** (provisórios); vazio = definitivo (R49). `em_processamento` é o tipo 3 do extrato do BB (R57) |
| **Categoria_Febraban_Lancamento** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, extrato em CNAB 240 v5, campo E012: a categoria padrão FEBRABAN do lançamento, de 3 dígitos: débitos 101 a 122 e créditos 201 a 223 (por exemplo 120 e 209, transferência interbancária; 223, crédito de Pix por QR Code). Serve à conciliação entre bancos sem depender do texto do histórico (R103) |
| **Documento_Contrapartida** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O CPF ou CNPJ da outra parte do lançamento, quando o banco informa (BB: até 15 posições, com o indicador de pessoa física ou jurídica); serve à conciliação por pagador |
| **Codigo_Banco_Contrapartida** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O banco da outra parte (BB: o código de compensação, e também o ISPB) |
| **Agencia_Contrapartida** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): A agência da outra parte |
| **Conta_Contrapartida** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): A conta da outra parte, com o dígito (BB: até 20 posições mais o dígito); o ERP guarda como veio, sem validar |
| **Identificador_Unico_Transacao** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O identificador único da transação (BB: até 64 posições; no Pix, o `E2eid`, de 32). `Documento_Banco` tem 30 posições e **não comporta** o `E2eid`; este campo evita cortá-lo e casa a linha do extrato com o Pix do retorno |

*Revisão 56 --- campos novos: Codigo_Lancamento_Banco, Saldo_Apos_Lancamento, Situacao_Lancamento, Categoria_Febraban_Lancamento, Documento_Contrapartida, Codigo_Banco_Contrapartida, Agencia_Contrapartida, Conta_Contrapartida, Identificador_Unico_Transacao.*

*Critério da sugestão automática de classificação, precisado por Alberto nesta revisão: como o extrato traz pouca informação estruturada, a sugestão do Motor de Regras precisa cruzar banco (Cad_Conta_Bancaria.ID_Instituicao_Financeira, via ID_Conta_Bancaria), Historico_Banco (o texto livre) e Tipo (crédito/débito) — o mesmo texto de histórico pode significar coisas diferentes conforme o banco que o emite e conforme o valor for entrada ou saída. Os três campos já existem na estrutura acima; nenhum campo novo foi necessário — é uma regra de configuração do Motor de Regras, não uma mudança de dados.*

4\. Conciliação Bancária

Casar cada linha de extrato (seção 3) com o evento interno correspondente — uma baixa de título, um encontro de contas, um evento de conta financeira (rendimento, perda, tarifa) ou um lançamento manual. Mesmo padrão de referência genérica (Origem_Tipo/ID_Origem) já usado em Mov_Aprovacao_Instancia e Mov_Lote_Lancamento (Fase 0). Uma linha de extrato pode ser casada com mais de um evento interno (ex.: um PIX recebido que liquida três títulos de uma vez) e um mesmo evento interno também pode ser coberto por mais de uma linha de extrato (ex.: mais de um depósito para o mesmo documento) — as duas direções são igualmente reais, não uma mais rara que a outra.

Mov_Conciliacao_Bancaria

O casamento entre uma linha de extrato e um evento interno, total ou parcial.

*Vigência: não — é o registro de um evento; uma conciliação feita errada é desfeita por uma nova linha negativa (ou removendo o vínculo), nunca editando o valor original.*

|                      |                                                                                                        |                                                                                                                                                                                                                                                                                                                                                                                  |
|----------------------|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conciliacao** | *identificador* | — |
| **ID_Extrato** | *referência (Mov_Extrato_Bancario)* | — |
| **Origem_Tipo** | *enumeração {mov_titulo_baixa, mov_titulo_encontro_contas, mov_conta_contabil_evento, mov_lancamento, mov_caixa_movimento_proprio}* | A que tipo de evento interno esta conciliação está ligando o extrato. mov_titulo_encontro_contas cobre o caso de um recebimento único que na prática liquidou parte por baixa e parte por encontro de contas do mesmo participante — a conciliação passa a poder referenciar também o evento de encontro de contas envolvido, não só a baixa residual que de fato tocou o banco. Revisão 22 (D-N353, documento 111): na diferença em dinheiro de um encontro de contas, a linha do extrato é conciliada contra o encontro (Mov_Titulo_Encontro_Contas, que guarda Valor_Diferenca e a conta de banco ou caixa); as baixas de tipo encontro não tocam o banco (Valor_Financeiro zero). Revisão 79 (documento 302; Q302-7): valor novo `mov_caixa_movimento_proprio`, a aplicação, o resgate ou a transferência entre contas próprias (`Mov_Caixa_Movimento_Proprio`); a conciliação casa **as duas linhas** do extrato (saída e entrada) com o mesmo movimento (CX9). |
| **ID_Origem** | *referência genérica* | Conforme Origem_Tipo: ID_Baixa de Mov_Titulo_Baixa (Contas a Pagar/Receber, seção 3); ID_Encontro de Mov_Titulo_Encontro_Contas (Contas a Pagar/Receber, seção 5); ID_Evento de Mov_Conta_Contabil_Evento (Contas a Pagar/Receber, seção 9); ou ID_Lancamento de Mov_Lancamento (Fase 0), para um lançamento manual sem evento financeiro estruturado por trás. |
| **Valor_Conciliado** | *número* | A parte do valor da linha de extrato coberta por este casamento especificamente — permite ratear uma única linha de extrato entre vários eventos internos, ou o inverso. |
| **Data_Conciliacao** | *data* | — |
| **Tipo_Match** | *enumeração {automatico, manual}* | Automático quando o próprio sistema casa por valor e data (ou pela referência que vem do retorno bancário, seção 6); manual quando um usuário faz o casamento à mão. |
| **ID_Participante** | *referência (Cad_Participante, opcional)* | O colaborador que fez a conciliação manual — vazio quando Tipo_Match=automatico. |

*Revisão 22 --- campos alterados: Origem_Tipo.*

*Status de conciliação de uma linha de extrato — fórmula, sem campo próprio, mesma filosofia de "saldo/status nunca armazenado" de todo o dicionário: uma linha está PENDENTE quando a soma de Mov_Conciliacao_Bancaria.Valor_Conciliado contra ela é zero; PARCIALMENTE CONCILIADA quando essa soma é maior que zero e menor que Mov_Extrato_Bancario.Valor; e CONCILIADA quando a soma iguala o valor da linha. Nenhum destes três estados é armazenado — todos calculados no momento da consulta.*

5\. Remessa Bancária (Cobrança e Pagamento)

O envio ao banco — registrando um título a receber para cobrança (boleto/Pix cobrança) ou uma ordem de pagamento a um fornecedor (título a pagar). Cabeçalho e item, mesmo padrão já usado em outras entidades deste dicionário (cotação e seus itens, em CRM & Vendas; empréstimo e suas parcelas, em Contas a Pagar/Receber). Renomeado nesta revisão (3) de Mov_Cnab_Remessa/Item para Mov_Remessa_Bancaria/Item: Alberto confirmou que quer ter todas as informações prontas tanto para atender o arquivo CNAB quanto uma API (Pix API ou Open Finance) a partir da mesma estrutura — quando o motor de envio for construído, ele já deve ter os dados necessários para transmitir por qualquer um dos canais — e pediu um nome genérico que funcione para os dois. **Revisão 56 (documento 250):** o motor de envio foi desenhado e consolidado: cada envio passa pelo **driver** do banco e do canal da conta (`Cad_Banco_Driver` e `Cad_Conta_Bancaria_Canal`), com o histórico em `Mov_Banco_Mensagem` e `Mov_Remessa_Bancaria_Evento`, e a remessa ganha o canal, o estado de processamento, o lote e a chave de idempotência; os dados que só alguns produtos usam ficam em `Mov_Remessa_Bancaria_Item_Cobranca` e `Mov_Remessa_Bancaria_Item_Tributo` (seção 15). Primeiro entram cobrança, recebimento, folha e pagamentos; DDA e Pix Automático estão desenhados e ficam desligados até a fase 2 (R115).

Mov_Remessa_Bancaria

O cabeçalho de um envio ao banco — um arquivo CNAB (lote) ou um agrupador lógico de envios individuais por API/Open Finance.

*Vigência: não — é o registro de um evento (a geração do arquivo ou a abertura do lote de envios por API).*

|                               |                                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------------------------------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Remessa** | *identificador* | — |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | — |
| **Tipo** | *enumeração {cobranca, pagamento}* | Cobrança: títulos a receber (Mov_Titulo, Tipo=receber) registrados para o banco cobrar do cliente. Pagamento: títulos a pagar (Mov_Titulo, Tipo=pagar) ordenados ao banco para pagamento a fornecedor. |
| **Canal_Transmissao** | *enumeração {arquivo_cnab, api, open_finance}* | Adicionado nesta revisão (3): decide se Numero_Sequencial_Arquivo/Nome_Arquivo se aplicam (só quando arquivo_cnab) ou se cada item é enviado individualmente em tempo real (quando api ou open_finance, esses dois campos ficam vazios — esta entidade passa a ser só um agrupador lógico por Data_Geracao). Os três valores fazem sentido tanto para Tipo=cobranca quanto para Tipo=pagamento: open_finance cobre tanto a iniciação de pagamento a fornecedor quanto o fluxo "Pay by Bank" de recebimento, em que o próprio cliente autoriza o pagamento à Mlegate no banco dele. |
| **ID_Provedor_Integracao** | *referência (Cad_Classe_Sistema, domínio = tipo_provedor_integracao_bancaria, opcional)* | Adicionado nesta revisão (3), a pedido de Alberto: qual provedor técnico processou este envio, quando não é o banco diretamente — ex.: um agregador/BaaS como a Celcoin, que pode operar como conta digital própria ou como camada de intermediação sobre a conta em banco tradicional. Domínio aberto (celcoin, banco_direto, outro); vazio quando Canal_Transmissao=arquivo_cnab, já que aí o "provedor" é sempre o próprio banco. |
| **Data_Geracao** | *data* | — |
| **Numero_Sequencial_Arquivo** | *número, opcional* | O sequencial exigido pelo layout CNAB do banco — controlado por conta bancária. Só quando Canal_Transmissao=arquivo_cnab. |
| **Nome_Arquivo** | *texto, opcional* | Só quando Canal_Transmissao=arquivo_cnab. |
| **ID_Tipo_Servico_Lote** | *referência (Cad_Classe_Sistema, domínio = tipo_servico_lote_cnab, opcional)* | Adicionado nesta revisão (5), pesquisado a pedido de Alberto ("tem layoutes no CNAB e nas APIs bancárias específicas para pagamento de colaboradores, verificar estas regras"): só quando Tipo=pagamento — o tipo de serviço do lote exigido pelo header de lote do CNAB 240 (campo distinto do tipo de serviço do arquivo), que classifica a NATUREZA do pagamento — fornecedor (código 20), salários (código 30, com suporte específico a crédito em conta e a cartão-salário), diversos (código 98) ou, quando o pagamento é de um tributo com código de barras (INSS, FGTS via GRF/GRRF), tributos (código 22, Segmento O do CNAB, layout distinto do Segmento A/B usado para fornecedor/salário). Domínio aberto, mesmo padrão já usado para os demais códigos oficiais deste dicionário. Um mesmo Mov_Remessa_Bancaria (um lote) reúne itens do mesmo tipo de serviço — a folha gera lotes separados por Mov_Titulo.Natureza_Titulo_Folha (Contas a Pagar/Receber, Fase 5) quando a natureza exige um tipo de serviço de lote diferente (ex.: líquido do colaborador em código 30, INSS/FGTS em código 22), decisão de agrupamento de aplicação, não estrutura nova aqui. |
| **ID_Conta_Bancaria_Canal** | *referência (Cad_Conta_Bancaria_Canal), opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O canal usado (opcional, porque a remessa já existente não o tem) |
| **Status** | *enumeração {gerada, aguardando_envio, enviada, recebida_pelo_banco, aguardando_aprovacao_no_banco, aguardando_liberacao, parcialmente_processada, processada, rejeitada, cancelada}* | Revisão 56 (documento 250; D-N639 a D-N658): `aguardando_liberacao` (versão 7 do documento 250) é a espera pela **liberação que o próprio ERP dá por API** (PagBB do BB, R58), diferente de `aguardando_aprovacao_no_banco` |
| **Quantidade_Itens** | *número* | Revisão 56 (documento 250; D-N639 a D-N658): Total de itens |
| **Valor_Total_Remessa** | *número* | Revisão 56 (documento 250; D-N639 a D-N658): Soma dos valores (conferida com o trailer do arquivo) |
| **Data_Hora_Envio** | *data/hora, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Quando saiu |
| **Hash_Arquivo** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Impressão do arquivo, para detectar reenvio |
| **ID_Documento_Arquivo** | *referência (Cad_Documento), opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O arquivo gerado (`Cad_Documento`) |
| **Id_Lote_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): BB, PagBB: o identificador do lote como o **cliente** o escolhe e o banco usa em toda consulta e no cancelamento (`idLote`, inteiro). O banco debita **o valor total do lote** de uma vez, por isso é a chave para conciliar essa linha do extrato (R58) |
| **Forma_Debito_Lote** | *enumeração {uma_linha_por_lote, uma_linha_por_pagamento}, opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote: como o banco lança o **débito no extrato**. No BB isso **não é fixo**: o `numeroDocumentoDebito` decide (sem número, ou o mesmo em todos os lançamentos, o extrato mostra **uma linha só** com o total dos válidos; com um número por lançamento, mostra **cada débito**). Fica **gravada na remessa** para a conciliação do extrato saber qual foi usada (R58 e R172). O padrão recomendado para o BB é `uma_linha_por_pagamento` (leitura minha, aprovada como recomendação na Q250-86 (d)); vazio nos bancos em que o débito é do lote inteiro. |
| **Aceita_Tarifa_Float** | *booleano, opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote: o `indicadorFloat` da liberação (`S` ou `N`), a concordância em pagar a **tarifa de antecipação de float**, cobrada só se a liberação for depois da data de cobrança de float do contrato. O mesmo lote pode ser liberado mais de uma vez (R172), então este campo guarda o **valor da última liberação**; o histórico de cada liberação fica na trilha da remessa. Vazio fora do BB. |

*Revisão 56 --- campos novos: ID_Conta_Bancaria_Canal, Status, Quantidade_Itens, Valor_Total_Remessa, Data_Hora_Envio, Hash_Arquivo, ID_Documento_Arquivo, Id_Lote_Banco.*

*Revisão 80 --- campos novos: Forma_Debito_Lote, Aceita_Tarifa_Float.*

Mov_Remessa_Bancaria_Item

Cada título incluído no envio — de cobrança ou de pagamento, conforme Mov_Remessa_Bancaria.Tipo. Campos pesquisados nos manuais oficiais CNAB 240 (Segmentos P/R para cobrança, A/B/C para pagamento) e, para API, na documentação do Bacen (Pix API) e do Open Finance Brasil — os mesmos conceitos de negócio valem para os dois canais, sem duplicação de campo.

*Vigência: não — é o registro de um evento.*

|                                |                                                                                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------------------------------|--------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item_Remessa** | *identificador* | — |
| **ID_Remessa** | *referência (Mov_Remessa_Bancaria)* | — |
| **ID_Titulo** | *referência (Mov_Titulo)* | O título a receber (cobrança) ou a pagar (pagamento) incluído. |
| **Nosso_Numero** | *código (até 20), opcional* | O identificador que o banco associa a este título assim que o processa — preenchido quando Tipo=cobranca; usado depois para casar automaticamente o item de retorno correspondente (seção 6). Quando Canal_Transmissao=api, o mesmo campo serve como txid (identificador de correlação gerado pelo recebedor, terminologia da API Pix) — mesmo conceito, sem precisar de campo duplicado. |
| **Valor_Principal_Remessa** | *número* | O valor do título/principal enviado ao banco, copiado do saldo em aberto de Mov_Titulo (Contas a Pagar/Receber, seção 2) no momento da geração; fidelidade ao valor real, não recalculado depois. Revisão 25 (D-N371, documento 124, Q107-1 e Q107-1b): quando o item tem ordem ao exterior (Mov_Remessa_Bancaria_Item_Exterior), o valor está na **moeda da ordem**, e não em reais. Uma remessa de pagamento tem só itens ao exterior ou só itens nacionais, e a conta de origem da remessa ao exterior fica em banco brasileiro. |
| **ID_Tipo_Documento_Cobranca** | *referência (Cad_Classe_Sistema, domínio = tipo_documento_cobranca, opcional)* | Só quando Tipo=cobranca: a espécie do título exigida pelo Segmento P do CNAB (ex.: DM/Duplicata Mercantil, NP/Nota Promissória, NS, ME, RC, CT, CS, DS, LC, ND, DD, EC, CPS, BP, outro). Domínio aberto, mesmo padrão já usado no resto do dicionário. Renomeado nesta revisão (3) de tipo_documento_cnab, para nome canal-neutro. |
| **Valor_Desconto_Remessa** | *número, opcional* | Só quando Tipo=cobranca — o desconto concedido se pago até Data_Limite_Desconto, conforme Segmento P. |
| **Data_Limite_Desconto** | *data, opcional* | Só quando Tipo=cobranca. |
| **Valor_Abatimento_Remessa** | *número, opcional* | Só quando Tipo=cobranca — Segmento P. |
| **Codigo_Multa** | *enumeração {nao_registra, valor_fixo, percentual}, opcional* | Só quando Tipo=cobranca — Segmento R do CNAB. |
| **Valor_Percentual_Multa** | *número, opcional* | Só quando Tipo=cobranca e Codigo_Multa≠nao_registra — o valor (em reais) ou o percentual da multa, conforme Codigo_Multa. |
| **Data_Multa** | *data, opcional* | Só quando Tipo=cobranca. |
| **Valor_Juros_Mora_Dia** | *número, opcional* | Só quando Tipo=cobranca — o valor de juros de mora por dia de atraso, conforme Segmento P. |
| **Data_Base_Mora** | *data, opcional* | Só quando Tipo=cobranca — a partir de quando a mora passa a contar, normalmente Data_Vencimento+1. |
| **Valor_IOF_Remessa** | *número, opcional* | Adicionado nesta revisão (3) — só quando Tipo=cobranca: o IOF eventualmente cobrado na operação, conforme Segmento P; já era citado no texto desde a revisão anterior, mas nunca tinha virado campo estrutural. |
| **Codigo_Banco_Favorecido** | *código (3), opcional* | Só quando Tipo=pagamento — Segmento A: o banco do fornecedor/beneficiário do pagamento. Pré-preenchido a partir de Cad_Participante_Dados_Bancarios (Fase 0) — a conta marcada Principal, ou escolhida pelo operador quando há mais de uma — mas continua sendo um campo próprio da remessa (cópia, não referência): o que foi de fato transmitido ao banco fica registrado aqui, mesmo que o cadastro do participante mude depois. Revisão 25 (D-N371, documento 124, Q107-1): no item da ordem ao exterior este campo fica **vazio**, porque banco estrangeiro não tem código de compensação brasileiro; Agencia_Favorecido e Conta_Favorecido recebem a cópia do dado bancário quando existirem, e o IBAN fica na ordem. |
| **Agencia_Favorecido** | *código (até 5), opcional* | Só quando Tipo=pagamento — mesma lógica de pré-preenchimento de Codigo_Banco_Favorecido. |
| **Conta_Favorecido** | *código (até 20), opcional* | Só quando Tipo=pagamento — mesma lógica de pré-preenchimento. |
| **Nome_Favorecido** | *texto, opcional* | Só quando Tipo=pagamento — o nome literal transmitido ao banco no Segmento A, mesmo quando derivável de Mov_Titulo.ID_Participante; fidelidade ao que foi de fato enviado. |
| **ID_Finalidade_Pagamento** | *referência (Cad_Classe_Sistema, domínio = tipo_finalidade_pagamento, opcional)* | Só quando Tipo=pagamento — o código de finalidade DOC/TED exigido pelo Segmento A. Domínio aberto. Renomeado nesta revisão (3) de tipo_finalidade_pagamento_cnab, para nome canal-neutro. |
| **Data_Pagamento** | *data, opcional* | Só quando Tipo=pagamento — a data solicitada ao banco para efetivar o crédito ao favorecido, distinta de Mov_Remessa_Bancaria.Data_Geracao (quando o envio foi gerado/aberto). |
| **Aviso_Favorecido** | *texto, opcional* | Só quando Tipo=pagamento — mensagem/aviso a ser enviado ao favorecido junto do pagamento, Segmento B. |
| **Forma_Lancamento** | *enumeração {credito_conta, doc, ted, pix, cartao_salario, codigo_barras, boleto, transferencia_internacional}, opcional* | Adicionado nesta revisão (3) — só quando Tipo=pagamento: a forma de lançamento do crédito ao favorecido, exigida no cabeçalho do lote (Segmento A) do CNAB 240 de pagamentos. Estrutura fixa do próprio mecanismo, mesmo critério de Codigo_Multa. cartao_salario e codigo_barras, adicionados nesta revisão (5), pesquisados a pedido de Alberto: cartao_salario cobre o crédito em cartão-salário, suportado pelo tipo de serviço de lote 30 (ID_Tipo_Servico_Lote, cabeçalho da remessa, acima) para colaboradores sem conta bancária cadastrada; codigo_barras cobre o pagamento de um tributo por código de barras (INSS via GPS, FGTS via GRF/GRRF), Segmento O do CNAB 240, layout estruturalmente diferente do Segmento A/B usado para fornecedor/salário em conta — ver Codigo_Barras, abaixo. Revisão 23 (D-N357, documento 113, Q113-6, respondida por Alberto em 26/10/2026): boleto é a forma de pagamento de boleto bancário, que no tipo da baixa corresponde à compensação de boleto (Q113-1). Só o valor entra agora. O dado próprio do boleto na remessa (o código de barras ou a linha digitável do título) não foi decidido: Codigo_Barras segue valendo só para o tributo (codigo_barras), e o de-para entre a forma e o tipo da baixa espera a Q113-5. Revisão 25 (D-N371, documentos 107 e 124, Q107-3, respondida por Alberto em 27/10/2026): transferencia_internacional é a ordem ao exterior; exige a linha de Mov_Remessa_Bancaria_Item_Exterior. A forma sugerida segue a precedência do documento 124: conta da empresa no exterior (formas 4 e 5 do Y520, que não passam por remessa), forma prevista no cadastro e, na ordem em moeda estrangeira, a forma 1 do Y520; o operador confirma ao gerar. A ordem só existe quando o banco do favorecido está no exterior (Q107-3a). |
| **Chave_Pix_Favorecido** | *código (até 77), opcional* | Adicionado nesta revisão (3) — só quando Forma_Lancamento=pix: a chave Pix do favorecido (Segmento B), até 99 caracteres conforme manual bancário. |
| **Tipo_Chave_Pix** | *enumeração {telefone, email, cpf_cnpj, aleatoria}, opcional* | Adicionado nesta revisão (3) — só quando Forma_Lancamento=pix: o tipo da chave informada em Chave_Pix_Favorecido, conforme indicador do Segmento B. |
| **Codigo_Barras** | *código (44), opcional* | Adicionado nesta revisão (5), pesquisado a pedido de Alberto — só quando Forma_Lancamento=codigo_barras: a linha digitável/código de barras do tributo a recolher (Segmento O do CNAB 240), substituindo dados de agência/conta do favorecido para este tipo de lançamento — o "favorecido" de um tributo é o próprio código de barras, não uma conta bancária. |
| **Tipo_Conta_Favorecido** | *enumeração {corrente, poupanca, conta_salario}, opcional* | Adicionado nesta revisão (5), pedido por Alberto ("existem tipos de contas específicas para salários que têm taxas diferentes") — só quando Tipo=pagamento e Forma_Lancamento é credito_conta/doc/ted/pix (vazio para codigo_barras, que não tem conta de favorecido): cópia de Cad_Participante_Dados_Bancarios.Tipo_Conta (Fase 0, revisão 30) no momento da geração — mesma lógica de pré-preenchimento/cópia já usada para Codigo_Banco_Favorecido/Agencia_Favorecido/Conta_Favorecido, acima: o que foi de fato transmitido ao banco fica registrado aqui, mesmo que o cadastro do participante mude depois. Distingue conta-salário (isenta de tarifa ao titular, Resolução CMN 3.402/2006) de conta corrente/poupança comum — informação que o próprio arquivo/API de pagamento por vezes exige informar explicitamente (o banco trata o crédito de forma diferente conforme o tipo de conta de destino). |
| **Valor_IR_Retido** | *número, opcional* | Adicionado nesta revisão (3) — só quando Tipo=pagamento: retenção de Imposto de Renda na fonte, conforme Segmento C (retenções e acréscimos), relevante para pagamento a fornecedor de serviço. |
| **Valor_ISS_Retido** | *número, opcional* | Adicionado nesta revisão (3) — só quando Tipo=pagamento — Segmento C. |
| **Valor_INSS_Retido** | *número, opcional* | Adicionado nesta revisão (3) — só quando Tipo=pagamento — Segmento C. |
| **Valor_IOF_Pagamento** | *número, opcional* | Adicionado nesta revisão (3) — só quando Tipo=pagamento — Segmento C. O lançamento contábil da retenção em si fica como gancho para a futura Contabilidade & Fiscal, mesmo padrão já usado para PECLD/devedores duvidosos (seção 8). |
| **ID_Autorizacao_Api** | *texto, opcional* | Adicionado nesta revisão (3) — só quando Canal_Transmissao=open_finance: o identificador de consentimento devolvido pela API, tanto para Tipo=pagamento (a Mlegate autoriza, no próprio banco, uma iniciação de pagamento ao fornecedor) quanto para Tipo=cobranca (o cliente autoriza, no banco dele, um pagamento direto à Mlegate — fluxo "Pay by Bank") — o campo Tipo já indica de qual dos dois fluxos se trata, não precisa de um campo de fluxo separado. |
| **Status_Autorizacao_Api** | *enumeração {aguardando_autorizacao, autorizado, recusado}, opcional* | Adicionado nesta revisão (3) — só quando Canal_Transmissao=open_finance: o estado do consentimento, do lado do banco/pagador — armazenado como veio, porque é um estado externo, não derivado de eventos internos (diferente da filosofia geral de "status nunca armazenado" deste dicionário). **Revisão 84 (documento 324; D-N889: Q324-3):** `aguardando_autorizacao`, `recusado` ou consentimento vencido **não contam como pago**: o título **continua aberto** e abre tratamento decidido por pessoa (**OF1**, arquivo 08, anexo 21); o canal só guarda o estado. |
| **Status_Item** | *enumeração {incluido, enviado, confirmado, rejeitado, pago, devolvido, cancelado}* | Revisão 56 (documento 250; D-N639 a D-N658): {incluido, enviado, confirmado, rejeitado, pago, devolvido, cancelado} |
| **ID_Codigo_Movimento_Remessa** | *referência (Cad_Classe_Sistema, domínio = tipo_movimento_remessa_bancaria), opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O comando de cobrança (`Cad_Classe_Sistema`, domínio novo `tipo_movimento_remessa_bancaria`: entrada, baixa, alteração de vencimento, protesto etc.) |
| **Seu_Numero** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Número do documento no sistema do cliente (texto até 25). O banco corta no limite dele: o Itaú aceita **10** e exige o campo quando há protesto; outras fontes falam em 15 a 20. O casamento do retorno usa o nosso número e o `txid`, não este campo (R26) |
| **Txid_Pix** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): `txid` do Pix ligado ao boleto ou ao pagamento |
| **Id_Externo_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O identificador que o banco dá ao título ao registrá-lo e que as instruções seguintes exigem (no Itaú, o `id_boleto`, um UUID de 36 posições; R33) |
| **Id_Location_Pix** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, boleto híbrido: o `idLoc` da **location reservada** antes do registro, para emitir o boleto sem internet na hora (só QR dinâmico com vencimento; R50) |
| **Codigo_Finalidade_Ted** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, TED por API: o código de finalidade da transferência (até 5 posições; a tabela do banco vai de 1 = tributos a 13 = tarifas de convênio e continua, e muda com o tipo de transferência). Leitura minha: o segmento A do CNAB 240 tem o mesmo conceito; conferir no manual |
| **Motivo_Baixa_Pedida** | *enumeração {cancelamento_do_titulo, recebido_por_fora, renegociacao, substituicao_do_boleto, outro}, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Quando o item é um **pedido de baixa**, por que o ERP pede: {cancelamento_do_titulo, recebido_por_fora, renegociacao, substituicao_do_boleto, outro}. O banco só conhece «baixa» (Itaú: movimento 02, pedido de baixa; Celcoin: baixa pedida pelo cedente ou pela destinatária); o motivo fica no ERP, para a contabilidade e para conferir o retorno (R107) |
| **Numero_Lista_Debito** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, Multipag, segmento 5: o número (9 dígitos, só numérico) da **lista de débito**, o grupo de pagamentos que o cliente **autoriza no canal do banco** antes do débito. Uma lista tem **uma modalidade e uma data**, e o número não se repete (R98) |
| **Horario_Debito** | *hora, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Segmento 5: o horário em que o cliente quer o débito do pagamento (6 posições, HHMMSS) |
| **Codigo_Lancamento_Especifico_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Segmento 5: o código (5 dígitos) que o banco usa para **contabilizar** o pagamento; define a mensagem da primeira linha do extrato (R103) |
| **Codigo_Mensagem_Segunda_Linha_Extrato** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Segmento 5: o código (5 dígitos) do histórico complementar da segunda linha do extrato |
| **Codigo_Camara_Ted** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Multipag: a câmara centralizadora da TED e do DOC (018, 700 ou 888, como o banco manda); vem de regra do driver, não de digitação |
| **Valor_Atualizado_Banco** | *número, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O valor total que o banco **calculou na consulta antes de pagar**, já com juros, multa e descontos até a data (Santander: `totalValue`; é o `paymentValue` que a confirmação manda de volta). Fica separado do valor do título: a diferença entre os dois é o que o ERP trata antes de confirmar (R87 e R11) **Revisão 82 (documento 320):** a consulta é do driver; **comparar com o título, aplicar a tolerância (`pagamento_tolerancia_diferenca_valor`) e decidir** é do **Contas a Pagar** (BE2, arquivo 08, seção 19). |
| **Tipo_Destino_Ted** | *enumeração {entre_clientes, para_instituicao_financeira}, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Santander, TED por API: {entre_clientes, para_instituicao_financeira}: os dois destinos do banco, `STR0008` (entre contas de clientes) e `STR0006` (para conta de instituição financeira; a mesma escolha que o CNAB faz pela finalidade). O banco exige o campo (R90) |
| **Numero_Documento_Debito** | *código (15), opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote: o `numeroDocumentoDebito` do lançamento, que decide como o débito aparece no extrato (`Forma_Debito_Lote` na remessa). Mesmo número em todos os itens ou nenhum: uma linha por lote; um número por item: uma linha por pagamento. |

*Revisão 23 --- valores de enumeração novos: Forma_Lancamento (+boleto).*

*Revisão 25 --- campos alterados: Valor_Principal_Remessa, Codigo_Banco_Favorecido; valores de enumeração novos: Forma_Lancamento (+transferencia_internacional).*

*Revisão 56 --- campos novos: Status_Item, ID_Codigo_Movimento_Remessa, Seu_Numero, Txid_Pix, Id_Externo_Banco, Id_Location_Pix, Codigo_Finalidade_Ted, Motivo_Baixa_Pedida, Numero_Lista_Debito, Horario_Debito, Codigo_Lancamento_Especifico_Banco, Codigo_Mensagem_Segunda_Linha_Extrato, Codigo_Camara_Ted, Valor_Atualizado_Banco, Tipo_Destino_Ted.*

*Revisão 80 --- campos novos: Numero_Documento_Debito.*

6\. Retorno Bancário e Baixa Automática

O que o banco informa de volta sobre cada envio (ou sobre movimentos que nem passaram por remessa, como um Pix avulso) — liquidação, rejeição, entrada confirmada, entre outros, conforme o código de ocorrência que o próprio banco define, ou um evento de webhook individual quando o canal é API/Open Finance. Renomeado nesta revisão (3) de Mov_Cnab_Retorno/Item para Mov_Retorno_Bancario/Item, mesmo critério da remessa (seção 5). **Revisão 56 (documento 250):** o retorno guarda o código **como o banco mandou** e a ocorrência que o ERP entendeu pelo mapa (`Cad_Banco_Ocorrencia_Mapa`, seção 15), inclusive o **motivo da baixa**: só o pagamento baixa o título, e a baixa sem pagamento (caducidade, cancelamento, protesto) encerra a cobrança e mantém o título em aberto (R107 e R108).

Mov_Retorno_Bancario

O cabeçalho de um retorno recebido do banco — um arquivo CNAB (lote) ou o agrupador lógico de um evento de webhook individual (API/Open Finance).

*Vigência: não — é o registro de um evento (o recebimento do arquivo ou do evento de webhook).*

|                            |                                                                                          |                                                                                                                                                                                                                                           |
|----------------------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Retorno** | *identificador* | — |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | — |
| **Canal_Transmissao** | *enumeração {arquivo_cnab, api, open_finance}* | Adicionado nesta revisão (3), mesmo critério do cabeçalho de remessa (seção 5): quando api ou open_finance, cada "retorno" corresponde a um evento de webhook individual em tempo real, não um arquivo em lote processado periodicamente. |
| **ID_Provedor_Integracao** | *referência (Cad_Classe_Sistema, domínio = tipo_provedor_integracao_bancaria, opcional)* | Mesmo campo e mesmo critério do cabeçalho de remessa (seção 5) — qual provedor técnico processou este retorno. |
| **Data_Recebimento** | *data* | — |
| **Nome_Arquivo** | *texto, opcional* | Só quando Canal_Transmissao=arquivo_cnab. |
| **ID_Conta_Bancaria_Canal** | *referência (Cad_Conta_Bancaria_Canal), opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O canal |
| **ID_Banco_Mensagem** | *referência (Mov_Banco_Mensagem), opcional* | Revisão 56 (documento 250; D-N639 a D-N658): A mensagem que trouxe o retorno |
| **Hash_Arquivo** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Impressão do arquivo, para recusar o mesmo retorno duas vezes |
| **ID_Documento_Arquivo** | *referência (Cad_Documento), opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O arquivo recebido (`Cad_Documento`) |

*Revisão 56 --- campos novos: ID_Conta_Bancaria_Canal, ID_Banco_Mensagem, Hash_Arquivo, ID_Documento_Arquivo.*

Mov_Retorno_Bancario_Item

Cada ocorrência informada pelo banco.

*Vigência: não — é o registro de um evento.*

|                                 |                                                                               |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|---------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item_Retorno** | *identificador* | — |
| **ID_Retorno** | *referência (Mov_Retorno_Bancario)* | — |
| **ID_Item_Remessa** | *referência (Mov_Remessa_Bancaria_Item, opcional)* | Casado pelo Nosso_Numero/txid, quando o banco o devolve; nulo quando a ocorrência não é casável automaticamente (ex.: um crédito avulso sem remessa correspondente) — ver tela de consistência, abaixo. |
| **Tipo_Ocorrencia** | *enumeração {aceito, rejeitado, informativo}* | Puramente estrutural, decide como o sistema trata a ocorrência (ex.: se entra na fila de reenvio) independente do código específico — mesmo padrão "um único motor, direção diferente" já usado em Mov_Titulo.Tipo, Mov_Conta_Contabil_Evento.Tipo e Mov_Extrato_Bancario.Tipo. |
| **ID_Codigo_Ocorrencia** | *referência (Cad_Classe_Sistema, domínio = tipo_ocorrencia_retorno_bancario)* | O código de ocorrência do banco (liquidado, rejeitado, baixado, entrada confirmada, entre outros) — domínio aberto, um novo código bancário é um novo valor cadastrado, nunca uma mudança de estrutura. A classificação detalhada/textual; Tipo_Ocorrencia (acima) é a estrutural. Renomeado nesta revisão (3) de tipo_ocorrencia_cnab — o domínio já existia desde a revisão 20 do Fase 0, renomeado agora para nome canal-neutro, coerente com o resto desta revisão; ver Notas (seção 12). |
| **Motivo_Rejeicao** | *texto, opcional* | Preenchido quando Tipo_Ocorrencia=rejeitado: a descrição literal do motivo que o banco informou (fidelidade ao valor real, texto livre do banco), para apoiar a decisão de reenvio. |
| **Data_Ocorrencia** | *data* | A data em que o banco registra o evento (ex.: data do pagamento pelo sacado), distinta de Mov_Retorno_Bancario.Data_Recebimento (quando o retorno chegou à Mlegate). |
| **Valor_Total_Ocorrencia** | *número* | Renomeado nesta revisão (3) de Valor_Ocorrencia — o valor total informado pelo banco para esta ocorrência; pode diferir de Mov_Remessa_Bancaria_Item.Valor_Principal_Remessa (ex.: pagamento com desconto ou com juros/multa de atraso). Revisão 25 (D-N371, documento 124, Q107-2): quando o item tem ordem ao exterior, o valor fica **na moeda da ordem**; a moeda vem da ordem, porque o item de retorno não tem campo de moeda. |
| **Valor_Principal_Ocorrencia** | *número, opcional* | Adicionado nesta revisão (3), a pedido de Alberto — mesmo detalhamento já usado na remessa (seção 5), agora também no retorno: o componente principal do valor efetivamente liquidado, quando o banco discrimina. |
| **Valor_Desconto_Ocorrencia** | *número, opcional* | Adicionado nesta revisão (3) — o desconto efetivamente aplicado, quando informado pelo banco. |
| **Valor_Abatimento_Ocorrencia** | *número, opcional* | Adicionado nesta revisão (3) — o abatimento efetivamente aplicado, quando informado. |
| **Valor_Multa_Ocorrencia** | *número, opcional* | Adicionado nesta revisão (3) — a multa efetivamente cobrada, quando informada. |
| **Valor_Juros_Mora_Ocorrencia** | *número, opcional* | Adicionado nesta revisão (3) — os juros de mora efetivamente cobrados, quando informados. |
| **Valor_IOF_Ocorrencia** | *número, opcional* | Adicionado nesta revisão (3) — o IOF efetivamente cobrado, quando informado. |
| **Numero_Contrato_Cambio** | *código (40), opcional* | Revisão 25 (D-N371, documento 124, Q107-2, respondida por Alberto em 27/10/2026): só quando o retorno é de uma ordem ao exterior: o contrato de câmbio que o banco informa. Vai para Referencia_Operacao da classificação do Y520 (Q101-8a). |
| **Taxa_Cambio_Ocorrencia** | *número (19,8), opcional* | Revisão 25 (D-N371, documento 124, Q107-2): a taxa efetivamente cobrada, a **do contrato**. A baixa automática a copia para Mov_Titulo_Baixa.Taxa_Cambio; o operador pode corrigi-la, com motivo. Sem a taxa (o banco não devolve), vale a Taxa_Cambio_Contrato_Previo da ordem, se houver; senão o item fica pendente na área de inconsistências até o operador digitar. Revisão 88 (documento 332; D-N907; F4): o tamanho passa a ser escrito no tipo (19 dígitos, 8 decimais). |
| **Valor_Reais_Ocorrencia** | *número, opcional* | Revisão 25 (D-N371, documento 124, Q107-2, Q107-2a e Q107-2b): o valor **do câmbio** debitado em reais (moeda × taxa), **sem IOF e sem tarifas**. Só **confere** com o extrato: diferença de até R$ 0,04, para mais ou para menos, vai para Mov_Titulo_Baixa.Valor_Arredondamento_Com_Sinal; acima, a baixa não é confirmada. Não vira Valor_Pago_Reais, que é calculado. Se o banco devolver só o total debitado, o operador separa o câmbio na área de inconsistências. |
| **E2eid** | *texto, opcional* | Adicionado nesta revisão (3) — só quando Canal_Transmissao=api ou open_finance: o identificador técnico da transação no SPI (Sistema de Pagamentos Instantâneos), devolvido pela API quando a cobrança é paga. |
| **ID_Baixa_Gerada** | *referência (Mov_Titulo_Baixa, opcional)* | Preenchido quando Tipo_Ocorrencia=aceito e o código de ocorrência representa liquidação efetiva: o sistema gera automaticamente uma Mov_Titulo_Baixa (Contas a Pagar/Receber, seção 3) para o título casado, com Origem_Tipo=automatica_cnab (ver Contas a Pagar/Receber, seção 3, patch desta revisão). Vazio para rejeições e para ocorrências informativas que não liquidam nada. |
| **ID_Participante_Tratamento** | *referência (Cad_Participante, opcional)* | Adicionado nesta revisão (3): preenchido quando um operador resolve manualmente, pela tela de consistência (abaixo), um item que não casou automaticamente. |
| **Data_Tratamento** | *data, opcional* | Adicionado nesta revisão (3) — junto de ID_Participante_Tratamento. |
| **Tipo_Tratamento** | *enumeração {baixa_manual, reclassificado, descartado}, opcional* | Adicionado nesta revisão (3): o que foi feito para tratar o item — baixa_manual quando o operador gerou uma Mov_Titulo_Baixa manual (Origem_Tipo=manual) para ele; reclassificado quando o valor era, na verdade, outra coisa (ex.: rendimento/tarifa, via Mov_Conta_Contabil_Evento); descartado quando o item não correspondia a nada e foi simplesmente arquivado. Estrutura fixa do próprio mecanismo, mesmo critério de Codigo_Multa/Tipo_Ocorrencia — não domínio aberto. |
| **Codigo_Bruto_Banco** | *código (até 30)* | Revisão 56 (documento 250; D-N639 a D-N658): O código como o banco mandou, antes de traduzir (texto até 30; o webhook do Itaú manda palavras como `BAIXA_OPERACIONAL`, de 17 posições) |
| **Id_Externo_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O identificador do título ou do pagamento no banco (API) |
| **Codigo_Canal_Pagamento** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Por onde o pagador pagou, como o banco manda (código de até 3 posições). No webhook do Bradesco são os valores de 1 a 9, entre eles 4 = Pix e 8 = DDA; os significados dos demais não constam nos arquivos e ficam no mapa de ocorrências (R10) |
| **Codigo_Banco_Recebedor** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O banco que recebeu o pagamento (código de 3 posições; no Bradesco, 237 também quando o pagamento foi por Pix) |
| **Hora_Ocorrencia** | *hora, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): A hora da ocorrência, que o webhook traz (o Bradesco manda data e hora do pagamento; o Pix manda o horário). Serve para ordenar eventos do mesmo dia e conferir com o extrato |
| **Numero_Autenticacao_Bancaria** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O número que o banco dá ao pagamento efetivado (o Bradesco, no tributo e na conta de consumo: 9 posições, "usado nos comprovantes"); é o que prova o pagamento junto ao órgão e entra no comprovante |
| **Motivo_Baixa** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O motivo da baixa, **copiado do mapa** no momento do retorno (mesmo domínio de `Cad_Banco_Ocorrencia_Mapa`). Fica no item para que uma troca futura do mapa não reescreva o que o banco disse (R107) |
| **Codigo_Complementar_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): O código complementar como o banco mandou (Itaú: agência cobradora 7744, 7788, 7777 ou 9999, R109) |
| **Motivos_Bruto_Banco** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, cobrança 400: até **5 motivos** de 2 posições que acompanham a ocorrência, guardados como vieram. Na ocorrência 28 (débito de tarifas) o motivo diz **qual** tarifa (R104) |
| **Valor_Tarifa_Banco** | *número, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): A tarifa cobrada na ocorrência. Na cobrança 400 do Bradesco o registro traz **só a primeira** tarifa; o total se confere com o extrato (R104) |
| **Credito_Disponivel** | *booleano, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, cobrança 400: {sim, nao}: se o crédito do pagamento já está **disponível** ou ainda **indisponível** para a empresa (motivos 00 e 15 do retorno). Alimenta o fluxo de caixa, junto com `Data_Credito` |
| **Codigo_Liquidacao_Pix** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): Bradesco, Pix recebimentos em CNAB 750: o código de liquidação do Pix (2 posições, de 01 a 05), como o banco manda; o mapa de ocorrências traduz (R102) |
| **Revisao_Cobranca_Pix** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): CNAB 750: a **revisão** da cobrança Pix (4 dígitos), que muda quando a cobrança é alterada e deve casar com a que o ERP enviou |
| **Codigo_Forma_Pagamento** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): BB: **como** o pagador pagou, separado do canal: 1 espécie, 2 débito em conta, 3 cartão de crédito e 4 cheque, como o banco manda (o webhook do BB traz `formaPagamento` e `canalLiquidacao`, e os dois juntos dizem como o boleto foi liquidado). Código bruto de até 3 posições; a tradução vai ao mapa (R10) |
| **Data_Credito** | *data, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): A data em que o banco **credita** o valor ao beneficiário (`dataCredito` no webhook do BB; no CNAB, a data de crédito do segmento U). É a data que o fluxo de caixa e a conciliação com o extrato usam, diferente de `Data_Ocorrencia` (quando o pagamento aconteceu) |
| **Documento_Portador** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): BB: o CPF ou CNPJ de **quem pagou** o boleto (`identidadePortador`), que pode não ser o cliente do título (um terceiro, a matriz); serve à conciliação e à auditoria |
| **Nome_Portador** | *texto, opcional* | Revisão 56 (documento 250; D-N639 a D-N658): BB: o nome de quem pagou (`nomePortador`) |

*Revisão 25 --- campos novos: Numero_Contrato_Cambio, Taxa_Cambio_Ocorrencia, Valor_Reais_Ocorrencia; campos alterados: Valor_Total_Ocorrencia.*

*Revisão 56 --- campos novos: Codigo_Bruto_Banco, Id_Externo_Banco, Codigo_Canal_Pagamento, Codigo_Banco_Recebedor, Hora_Ocorrencia, Numero_Autenticacao_Bancaria, Motivo_Baixa, Codigo_Complementar_Banco, Motivos_Bruto_Banco, Valor_Tarifa_Banco, Credito_Disponivel, Codigo_Liquidacao_Pix, Revisao_Cobranca_Pix, Codigo_Forma_Pagamento, Data_Credito, Documento_Portador, Nome_Portador.*

*Tela de consistência, a pedido de Alberto: todo item de retorno que não tem referência em Contas a Pagar/Receber deve cair numa tela para tratamento manual do operador. Mesmo padrão "nenhuma entidade nova para a tela em si" já usado no painel de gestão e no aging (seção 7): a tela é uma CONSULTA sobre Mov_Retorno_Bancario_Item filtrando ID_Item_Remessa nulo e/ou ID_Baixa_Gerada nulo. Um item está pendente na tela enquanto Data_Tratamento for nula — mesma filosofia "status nunca armazenado, sempre derivado" do resto do dicionário —, e o que foi decidido fica registrado em Tipo_Tratamento, para que casos parecidos no futuro já possam ser tratados de forma consistente. Reaproveitar o Motor de Regras para sugerir automaticamente o tratamento (por analogia ao critério já definido para o extrato, seção 3 — banco e o código de ocorrência que o banco informou) é um caminho natural, mas não foi confirmado por Alberto nestes termos; fica como observação técnica, não como estrutura decidida.*

*Reenvio: um item rejeitado não gera nenhum vínculo estrutural novo — o reenvio é só um NOVO Mov_Remessa_Bancaria_Item (numa remessa posterior, inclusive por outra Cad_Conta_Bancaria/banco) para o mesmo Mov_Titulo; o histórico de tentativas já fica rastreável naturalmente por múltiplas linhas de remessa ao longo do tempo para o mesmo título, sem precisar amarrar explicitamente a nova tentativa à rejeitada. Histórico de transmissões multi-banco, a pedido de Alberto (ex.: enviado ao Itaú, rejeitado, reenviado ao Bradesco, processado, baixado): já 100% suportado sem entidade nova, porque tanto Mov_Remessa_Bancaria quanto Mov_Retorno_Bancario carregam seu próprio ID_Conta_Bancaria — o banco de cada tentativa de envio e o banco de cada retorno são sempre conhecidos independentemente. O histórico completo é uma consulta: todas as linhas de Mov_Remessa_Bancaria_Item e Mov_Retorno_Bancario_Item associadas ao mesmo Mov_Titulo, ordenadas por data, cada uma com seu próprio banco/canal — sem precisar de uma tabela de histórico dedicada.*

*A baixa automática nasce como qualquer outra Mov_Titulo_Baixa — mesma tabela, mesmas regras (Contas a Pagar/Receber, seção 3) —, com ID_Conta_Contabil apontando para a conta bancária da remessa/retorno e Valor_Baixado igual a Valor_Total_Ocorrencia. Contas a Pagar/Receber recebe, junto com esta revisão, o patch pendente desde a Revisão 2: Mov_Titulo_Baixa ganha Origem_Tipo {automatica_cnab, manual} e passa a registrar, quando automática, a data de recebimento do retorno separada da data de fato da baixa (que podem divergir), e, quando manual, o usuário responsável — ver Contas a Pagar/Receber, seção 3.*

*Comportamento de aplicação (não é um campo novo de dados), adicionado nesta revisão (6): antes de gerar a Mov_Titulo_Baixa automática a partir de um Mov_Retorno_Bancario_Item aceito (acima), e antes de efetivar qualquer baixa manual (Origem_Tipo=manual) disparada a partir desta Tesouraria, o sistema consulta Cad_Periodo_Fechamento_Filial (mecanismo transversal da Fase 0, seção 10, revisão 37) pela combinação Bloco="tesouraria" + Filial do título associado + competência derivada da data da baixa — regime fail-closed, mesmo critério de Compras e dos demais blocos deste dicionário: nenhuma combinação é tratada como aberta por omissão. É a MESMA trava usada pelo nascimento/alteração de Mov_Titulo e pela própria Mov_Titulo_Baixa no documento Fase 2 Contas a Pagar/Receber (seções 2 e 3 daquele documento, revisão 9) — um único bloco "tesouraria", não dois blocos coordenados, ainda que as duas entidades estejam fisicamente cadastradas naquele documento e a execução do pagamento aconteça fisicamente aqui. Sem checagem de pendência no fechamento (exclusiva do bloco "compras") — um título em aberto aguardando pagamento é o estado normal, não impede fechar a competência de entrada daquele mesmo bloco.*

7\. Painel de Gestão — Fluxo de Caixa, Aging e Empenhos/Orçado

O Documento Analítico é explícito: Tesouraria "funciona como painel de gestão, não como tela puramente operacional" — visão prospectiva (o que vence nos próximos dias) e retrospectiva (o que ficou pendente de dias anteriores), nunca apenas o dia corrente. Esta seção não define tabela nova nenhuma para o fluxo de caixa em si: é inteiramente uma CONSULTA sobre dados que já existem em outros módulos já especificados — Mov_Titulo (Contas a Pagar/Receber), Mov_Compromisso_Orcamentario e Cad_Orcamento_Item_Desembolso (Planejamento & Orçamento), e o saldo corrente de cada Cad_Conta_Contabil do tipo Banco/Caixa/Aplicação (soma de Mov_Lancamento, Fase 0), complementado pelo saldo já conciliado do extrato (seções 3 e 4). A identidade de cada saldo mostrado é sempre resolvida através do vínculo de Cad_Conta_Bancaria com Cad_Conta_Contabil (seção 2), nunca por um cálculo paralelo.

- Grupo A — Efetivo: todo Mov_Titulo (Tipo=receber ou pagar) com saldo em aberto positivo (Contas a Pagar/Receber, seção 2) — já nasceu de nota fiscal ou evento equivalente, com Data_Vencimento exata.

- Grupo B — Empenhado: todo Mov_Compromisso_Orcamentario (Planejamento & Orçamento, seção 4) com Status=aberto — um pedido de compra aprovado consome orçamento e existe aqui ANTES de virar título (Status só muda para baixado quando a nota fiscal chega). A data é aproximada, pelo ID_Periodo_Referencia do compromisso ou, quando disponível via Origem_Tipo/ID_Origem, pela Data_Entrega_Prevista do item de pedido de origem (Compras).

- Grupo C — Orçado: todo Cad_Orcamento_Item_Desembolso (Planejamento & Orçamento, seção 3) dentro da janela de datas consultada — o cronograma de desembolso projetado já descrito desde a especificação original daquele módulo. Cobre qualquer conta orçada, não só compras — inclusive contas de folha de pagamento (ex.: um item orçado de 13º salário com seu próprio cronograma), mesmo antes de Folha & RH (Fase 5) ser especificado.

Nenhum dos três grupos introduz uma entidade nova — Grupo B e C só passam a ser EXIBIDOS no painel de Tesouraria, reaproveitando 100% o que Planejamento & Orçamento já tinha desde a especificação original.

Visão prospectiva (Grupo A): todo título com Data_Vencimento igual ou posterior à data de referência, agrupado por dia/semana à frente — o mesmo agrupamento vale para os Grupos B e C, cada um na sua própria faixa do painel. Visão retrospectiva: o mesmo filtro do Grupo A, mas com Data_Vencimento anterior à data de referência e saldo em aberto ainda positivo — exatamente a definição de "vencido" já formalizada em Contas a Pagar/Receber (seção 2); Grupos B e C, por natureza, não têm visão retrospectiva.

Aging de Contas a Pagar e Receber: o painel agrupa o saldo em aberto do Grupo A (a pagar e a receber) por faixa de dias de atraso, não só por vencido/a vencer — mesmo cálculo de "vencido" já formalizado, só agrupado em faixas em vez de um único bloco. Comentário de Alberto sobre a Revisão 2: as bandas não deveriam ser fixas — variam por empresa que está usando o sistema, e um usuário pode querer personalizar as suas próprias.

Cad_Banda_Aging

Um degrau de faixa de dias de atraso/antecedência em relação a Data_Vencimento — configurável por empresa, com personalização individual opcional por usuário.

*Vigência: sim — mudanças na configuração de bandas ao longo do tempo seguem o mesmo padrão de vigência já usado no resto do dicionário.*

*Único: (ID_Empresa, ID_Usuario, Ordem, Vigencia_Inicio); (ID_Empresa, ID_Usuario, Dias_Inicio, Vigencia_Inicio).*

|                             |                                      |                                                                                                                                                                                                                                                                  |
|-----------------------------|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                   | **Tipo lógico**                      | **Descrição / regra**                                                                                                                                                                                                                                            |
| **ID_Banda**                | *identificador*                      | —                                                                                                                                                                                                                                                                |
| **ID_Empresa**              | *referência (Cad_Empresa)*           | As bandas padrão são configuradas por empresa, não fixas no sistema — cada empresa que usa o sistema define as suas.                                                                                                                                             |
| **ID_Usuario**              | *referência (Cad_Usuario, opcional)* | Vazio: esta é uma banda padrão da empresa, usada por todo mundo. Preenchido: esta é uma personalização daquele usuário específico — quando um usuário tem qualquer banda própria cadastrada, sua visão do aging usa o conjunto dele em vez do padrão da empresa. |
| **Nome**                    | *texto*                              | Rótulo da faixa (ex.: "a vencer", "1-30 dias", "acima de 90").                                                                                                                                                                                                   |
| **Dias_Inicio**             | *número*                             | —                                                                                                                                                                                                                                                                |
| **Dias_Fim**                | *número, opcional*                   | Vazio na última banda de cada conjunto, representando "sem limite superior" (ex.: acima de 90 dias).                                                                                                                                                             |
| **Ordem**                   | *número*                             | A ordem de exibição das bandas no painel, da mais recente/a vencer para a mais atrasada.                                                                                                                                                                         |
| **Sugere_Devedor_Duvidoso** | *booleano, opcional*                 | Adicionado nesta revisão (3), a pedido de Alberto — ver seção 8: marca a(s) banda(s) que disparam uma sugestão (não uma efetivação automática) de classificar o título como devedor duvidoso.                                                                    |
| **Vigencia_Inicio**         | *data*                               | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                            |
| **Vigencia_Fim**            | *data*                               | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                                                                         |
| **Motivo_Vigencia**         | *texto, opcional*                    | Por que esta versão foi criada.                                                                                                                                                                                                                                  |

*Sugestão de aplicação financeira: o Documento Analítico é igualmente explícito em NÃO impor um parâmetro fixo de caixa mínimo — a sugestão ("há R\$X de sobra projetada para os próximos N dias, considerando o que já está previsto para vencer") é uma comparação entre o saldo consolidado das contas Banco/Caixa e o fluxo prospectivo do Grupo A, apresentada em tela para o gestor decidir; a decisão em si — quanto aplicar, em qual conta de Aplicação (Cad_Conta_Contabil, ID_Tipo_Conta=Aplicação, e agora também referenciável por Cad_Conta_Bancaria.ID_Conta_Contabil_Aplicacao quando for a mesma agência/conta) — continua manual, registrada como uma baixa comum contra a conta de origem e, quando aplicável, um novo saldo na conta de aplicação. Nenhuma estrutura de dados nova para a sugestão em si: é cálculo de apresentação, não persistência.*

8\. Devedores Duvidosos

Um local onde o gestor da Tesouraria possa classificar o que está na carteira a receber como devedor duvidoso.

Mov_Titulo_Classificacao_Duvidoso

O evento de marcar (ou reverter a marcação de) um título a receber como devedor duvidoso — critério e responsabilidade do gestor da Tesouraria, registrado como evento imutável, nunca como edição do título original.

*Vigência: não — é o registro de um evento; o estado atual é sempre derivado, nunca armazenado.*

|                                 |                                            |                                                                                                                                                                                                          |
|---------------------------------|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                       | **Tipo lógico**                            | **Descrição / regra**                                                                                                                                                                                    |
| **ID_Classificacao**            | *identificador*                            | —                                                                                                                                                                                                        |
| **ID_Titulo**                   | *referência (Mov_Titulo, Tipo=receber)*    | —                                                                                                                                                                                                        |
| **Data_Classificacao**          | *data*                                     | —                                                                                                                                                                                                        |
| **Tipo_Classificacao**          | *enumeração {marcado_duvidoso, revertido}* | Uma reversão é um NOVO registro, nunca uma edição do registro que marcou — mesmo padrão de evento imutável já usado em todo o dicionário (ex.: estorno de baixa).                                        |
| **Motivo**                      | *texto, opcional*                          | —                                                                                                                                                                                                        |
| **ID_Participante_Responsavel** | *referência (Cad_Participante)*            | O gestor da Tesouraria que fez a classificação — inclusive quando a classificação nasceu do aceite de uma sugestão automática (abaixo), o responsável pela decisão final continua sendo registrado aqui. |

Se um título está duvidoso HOJE — fórmula, sem campo próprio: olha o evento mais recente (por Data_Classificacao) para aquele título; se for marcado_duvidoso, está duvidoso; se for revertido, não está. Distinção importante: classificar como duvidoso é diferente da régua de cobrança (seções 9 e 10) — uma é rótulo de risco de crédito/contábil (a base para uma futura provisão para créditos de liquidação duvidosa, PECLD/PDD), a outra é escalada comercial de cobrança; os dois mecanismos podem coexistir sem depender um do outro.

*Sugestão automática, a pedido de Alberto: pode haver sugestão automática de classificar um título como duvidoso a partir do aging, mas nunca efetivação automática — sempre com aceite explícito do usuário que está operando. Mecanismo: quando um título entra numa banda de Cad_Banda_Aging (seção 7) com Sugere_Devedor_Duvidoso=verdadeiro, a tela apresenta um alerta de sugestão — cálculo em tela, não persistido, mesma filosofia de "status nunca armazenado" já usada em todo o dicionário. A classificação em si continua sendo sempre o registro manual de Mov_Titulo_Classificacao_Duvidoso acima, só que agora pode nascer do aceite dessa sugestão em vez de ser iniciada do zero pelo gestor — nenhuma estrutura nova para a classificação em si.*

*O lançamento contábil da provisão para devedores duvidosos em si (PECLD/PDD) fica, como outros pontos fiscais/contábeis deste dicionário, como gancho explícito para a futura Contabilidade & Fiscal — este módulo só registra o evento de classificação (quem, quando, por quê), pronto para aquele módulo futuro consumir e gerar o lançamento correspondente.*

9\. Régua de Cobrança

A escalada descrita no Documento Analítico — "do gentil ao definitivo: um aviso discreto próximo do vencimento, uma notificação de pendência pouco depois do atraso, e só além de um número configurável de dias o bloqueio de novas vendas e a zeragem do limite de crédito" — é, deliberadamente, uma estrutura DIFERENTE de Cad_Regua_Aprovacao/Cad_Regua_Faixa (Fase 0): aquela régua classifica por FAIXA DE VALOR e precisa de um aprovador humano decidir sim/não; esta régua classifica por FAIXA DE TEMPO (dias antes/depois do vencimento) e dispara ações automáticas, sem aprovação humana nenhuma — mais próxima de uma régua de comunicação/escalonamento do que de uma régua de aprovação. Por isso ganha cadastro próprio, em vez de reaproveitar aquele já existente.

Cad_Regua_Cobranca

O cabeçalho da régua de cobrança — na prática, como Cad_Regua_Aprovacao (Fase 0), o sistema opera com uma única régua ativa por empresa, reaproveitada para todo cliente, mas a estrutura permite mais de uma se essa decisão de configuração mudar.

*Vigência: sim — mudanças na régua ao longo do tempo (ex.: prazo mais rígido a partir de certa data) seguem o mesmo padrão de vigência já usado em Cad_Regua_Aprovacao.*

|                              |                            |                                                                                                                                                                                                                 |
|------------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                    | **Tipo lógico**            | **Descrição / regra**                                                                                                                                                                                           |
| **ID_Regua_Cobranca**        | *identificador*            | —                                                                                                                                                                                                               |
| **ID_Regua_Cobranca_Versao** | *identificador da versão*  | Chave primária da versão (tabela física Cad_Regua_Cobranca_Versao). ID_Regua_Cobranca é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2. |
| **ID_Empresa**               | *referência (Cad_Empresa)* | —                                                                                                                                                                                                               |
| **Nome**                     | *texto*                    | —                                                                                                                                                                                                               |
| **Vigencia_Inicio**          | *data*                     | Primeiro dia em que esta versão vale.                                                                                                                                                                           |
| **Vigencia_Fim**             | *data*                     | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                        |
| **Motivo_Vigencia**          | *texto, opcional*          | Por que esta versão foi criada.                                                                                                                                                                                 |

Cad_Regua_Cobranca_Faixa

Um degrau da escalada — o número de dias em relação ao vencimento e a ação disparada quando um título cruza esse degrau.

*Vigência: sim — mesmo padrão de Cad_Regua_Faixa (Fase 0).*

|                            |                                                                          |                                                                                                                                                                                                                                                                                         |
|----------------------------|--------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                  | **Tipo lógico**                                                          | **Descrição / regra**                                                                                                                                                                                                                                                                   |
| **ID_Faixa**               | *identificador*                                                          | —                                                                                                                                                                                                                                                                                       |
| **ID_Faixa_Versao**        | *identificador da versão*                                                | Chave primária da versão (tabela física Cad_Regua_Cobranca_Faixa_Versao). ID_Faixa é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2.                                                                            |
| **ID_Regua_Cobranca**      | *referência (Cad_Regua_Cobranca)*                                        | —                                                                                                                                                                                                                                                                                       |
| **Dias_Referencia**        | *número*                                                                 | Negativo = dias ANTES do vencimento (o aviso discreto); positivo = dias DEPOIS do vencimento (notificação de pendência; bloqueio, no degrau configurado por Alberto como "o número configurável de dias" citado no Documento Analítico).                                                |
| **Acao**                   | *enumeração {aviso_vencimento, notificacao_pendencia, bloqueio_zeragem}* | As três ações descritas no Documento Analítico, na ordem em que escalam — estrutural e fechada: são sempre estas três, o que muda é o Dias_Referencia de cada uma.                                                                                                                      |
| **Notifica_Vendas**        | *booleano*                                                               | —                                                                                                                                                                                                                                                                                       |
| **Notifica_Gestor_Vendas** | *booleano*                                                               | —                                                                                                                                                                                                                                                                                       |
| **Notifica_Financeiro**    | *booleano*                                                               | O Documento Analítico é explícito: "cobrança nunca é assunto isolado da Tesouraria" — por isso os três alertas são independentes entre si e tipicamente todos ligados, mas a estrutura permite desligar um deles por degrau, se a Mlegate preferir menos ruído nos avisos mais brandos. |
| **Vigencia_Inicio**        | *data*                                                                   | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                                                   |
| **Vigencia_Fim**           | *data*                                                                   | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                                                                                                |
| **Motivo_Vigencia**        | *texto, opcional*                                                        | Por que esta versão foi criada.                                                                                                                                                                                                                                                         |

*Canal de notificação, precisado por Alberto nesta revisão: cada alerta acionado (Notifica_Vendas/Notifica_Gestor_Vendas/Notifica_Financeiro) dispara dois canais simultâneos — um indicador visível no CRM & Vendas, no cadastro/tela do cliente, para quem já trabalha dentro do CRM, e o envio de um e-mail, que cobre também o Financeiro, que não necessariamente vive no CRM. O destinatário de cada e-mail é resolvido pelo novo cadastro de e-mails do participante (Cad_Participante_Email/Cad_Participante_Email_Tipo_Notificacao, Fase 0): todo Cad_Participante_Email vinculado ao vendedor/gestor/financeiro do cliente e tagueado com o tipo de notificação correspondente (domínio tipo_notificacao_sistema) recebe o e-mail; um e-mail sem nenhuma tag recebe todas as notificações por padrão. Vendas e Gestor de Vendas resolvem pela cadeia já existente (vendedor principal do cliente e seu superior via Cad_Participante_Historico_Hierarquia_Comercial, CRM & Vendas); Financeiro resolve por um conjunto de e-mails internos da Mlegate tagueados com notificacao_regua_financeiro, sem precisar de um vínculo cliente→participante financeiro específico.*

10\. Execução da Régua de Cobrança e Bloqueio

Mov_Regua_Cobranca_Execucao

O registro de que um título cruzou um degrau da régua e a ação correspondente foi disparada — garante que cada degrau dispara no máximo uma vez por título (idempotência), mesmo que a rotina que verifica a régua rode mais de uma vez ao dia.

*Vigência: não — é o registro de um evento.*

*Único: (ID_Titulo, ID_Faixa).*

|                   |                                         |                                                                                                                     |
|-------------------|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| **Campo**         | **Tipo lógico**                         | **Descrição / regra**                                                                                               |
| **ID_Execucao**   | *identificador*                         | —                                                                                                                   |
| **ID_Titulo**     | *referência (Mov_Titulo, Tipo=receber)* | A régua de cobrança, pela própria natureza (cobrança de cliente), só se aplica a títulos a receber — nunca a pagar. |
| **ID_Faixa**      | *referência (Cad_Regua_Cobranca_Faixa)* | Qual degrau disparou.                                                                                               |
| **Data_Execucao** | *data*                                  | —                                                                                                                   |

A verificação de qual título cruzou qual degrau é sempre feita comparando Data_Vencimento (mais Dias_Referencia) contra a data corrente e o saldo em aberto do título (Contas a Pagar/Receber, seção 2) — nunca armazenada como um novo Status em Mov_Titulo, mesma filosofia do dicionário inteiro. Um título que é liquidado (baixa, crédito ou encontro de contas) para de escalar naturalmente, porque seu saldo em aberto chega a zero — a régua não precisa de um mecanismo próprio de "parar".

O degrau final (bloqueio_zeragem) e sua relação com o Limite de Crédito já especificado (Contas a Pagar/Receber, seção 6): este documento mantém que a régua de cobrança NÃO sobrescreve o valor configurado de Cad_Participante.Limite_Credito nem de Cad_Grupo_Economico.Limite_Credito — fazer isso destruiria um valor de configuração real e exigiria restaurar manualmente o limite depois que a pendência fosse resolvida. Em vez disso, a régua de cobrança é um SEGUNDO gatilho de bloqueio, independente da fórmula de Exposição_Total × Teto já definida: quando qualquer título a receber de um participante atinge o degrau bloqueio_zeragem, dispara Mov_Aprovacao_Instancia (Fase 0) com Origem_Tipo=bloqueio_regua_cobranca — novo valor deste domínio, adicionado nesta revisão, ao lado de desvio_credito já existente, mesmo motor de régua de aprovação (Cad_Regua_Aprovacao/Mov_Aprovacao_Instancia) usado no resto do dicionário.

*Integração de fato dentro de Mov_Cotacao_Venda (CRM & Vendas), a pedido de Alberto — resolvida nesta revisão, com patch no documento de CRM & Vendas: o bloqueio (por desvio_credito ou por bloqueio_regua_cobranca) é sempre avaliado e aplicado no nível de grupo econômico, não cascateando para CNPJ Raiz/individual como a configuração de limite em si permite. O tratamento em tela depende do canal de origem da cotação (Mov_Cotacao_Venda.Canal_Origem, já existente desde a revisão 4 daquele documento): quando atendimento_vendedor, a pendência é mostrada ao vendedor que está atendendo, para ele decidir; quando autoatendimento, a cotação entra em análise (Status=em_aprovacao) sem atendimento automático — nem aprovação nem recusa sozinha —, cai na fila de cotações sem vendedor atribuído já existente naquele módulo, e um vendedor/gestor assume e decide depois, sem que o motivo do bloqueio seja exposto ao próprio cliente. Ver CRM & Vendas, seção 4, para o detalhe da mudança.*

11\. Conexões com a Fase 0 e Outros Módulos

|                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                        |                                                                                                   |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| **Entidade referenciada**                                                                                                                                                                                       | **Como este módulo usa**                                                                                                                                                                                                                                                                                                                                               | **Observação**                                                                                    |
| **Cad_Conta_Contabil (ID_Tipo_Conta = Banco/Aplicação)**                                                                                                                                                        | Cad_Conta_Bancaria (seção 2) estende cada conta bancária física com até três contas do plano de contas — corrente, poupança e aplicação, cada uma opcional, mesma agência/conta.                                                                                                                                                                                       | *Fase 0, sem mudança estrutural*                                                                  |
| **Cad_Classe_Sistema (domínios tipo_ocorrencia_retorno_bancario, tipo_classificacao_extrato, tipo_documento_cobranca, tipo_finalidade_pagamento, tipo_notificacao_sistema, tipo_provedor_integracao_bancaria)** | Classifica código de ocorrência de retorno (seção 6), categoria de linha de extrato (seção 3), espécie do título e finalidade de pagamento (seção 5), tipo de notificação (seção 9) e provedor técnico de integração (seções 5 e 6).                                                                                                                                   | *Fase 0, revisão 22 (proposta) — três domínios renomeados de forma canal-neutra, dois novos*      |
| **Mov_Titulo / Mov_Titulo_Baixa / Mov_Titulo_Encontro_Contas (Contas a Pagar/Receber)**                                                                                                                         | O painel de gestão e o aging (seção 7) consultam Mov_Titulo; a conciliação (seção 4) referencia baixa e encontro de contas; o retorno bancário (seção 6) gera Mov_Titulo_Baixa, agora com Origem_Tipo automatica_cnab/manual.                                                                                                                                          | *Contas a Pagar/Receber, seções 2, 3 e 5 — patch nesta revisão*                                   |
| **Mov_Compromisso_Orcamentario / Cad_Orcamento_Item_Desembolso (Planejamento & Orçamento)**                                                                                                                     | O painel de gestão (seção 7, Grupos B e C) passa a exibir o empenho de pedido de compra e o desembolso orçado, reaproveitando as duas entidades tal como já existiam.                                                                                                                                                                                                  | *Planejamento & Orçamento, seções 3 e 4*                                                          |
| **Limite de Crédito (Cad_Participante/Cad_Grupo_Economico/CNPJ Raiz) + Mov_Cotacao_Venda (CRM & Vendas)**                                                                                                       | A régua de cobrança (seções 9 e 10) soma-se como segundo gatilho de bloqueio (Origem_Tipo=bloqueio_regua_cobranca), sempre no nível de grupo econômico, integrado dentro do ciclo de aprovação da cotação de venda.                                                                                                                                                    | *Contas a Pagar/Receber, seção 6; CRM & Vendas, seção 4 — patch nesta revisão*                    |
| **Cad_Participante_Email / Cad_Participante_Email_Tipo_Notificacao / Cad_Participante_Dados_Bancarios**                                                                                                         | Resolve o destinatário de cada notificação da régua (seção 9) e pré-preenche os dados do favorecido numa remessa de pagamento (seção 5).                                                                                                                                                                                                                               | *Fase 0, revisão 22 (proposta) — entidades novas*                                                 |
| **Cad_Empresa / Cad_Usuario**                                                                                                                                                                                   | As bandas de aging (seção 7) são configuráveis por empresa, com personalização individual por usuário.                                                                                                                                                                                                                                                                 | *Fase 0, sem mudança estrutural*                                                                  |
| **Mov_Conta_Contabil_Evento (rendimento, perda, tarifa)**                                                                                                                                                       | Alvo possível de conciliação bancária (seção 4) quando a linha de extrato é um rendimento/tarifa, não uma baixa de título; também alvo de reclassificação na tela de consistência (seção 6).                                                                                                                                                                           | *Contas a Pagar/Receber, seção 9*                                                                 |
| **Mov_Lancamento / Mov_Lote_Lancamento**                                                                                                                                                                        | Saldo corrente de conta (seção 7) e conciliação de lançamento manual sem evento estruturado (seção 4).                                                                                                                                                                                                                                                                 | *Fase 0*                                                                                          |
| **Mov_Titulo (Origem_Tipo=folha_pagamento, Natureza_Titulo_Folha) (Contas a Pagar/Receber)**                                                                                                                    | Adicionado nesta revisão (5): a remessa de pagamento (seção 5) passa a cobrir também a baixa de título gerado pela folha — líquido do colaborador, INSS, FGTS, IRRF retido, entre outros —, cada natureza podendo exigir um tipo de serviço de lote (ID_Tipo_Servico_Lote, seção 5) e uma forma de lançamento (cartao_salario, codigo_barras) diferentes.              | *Contas a Pagar/Receber, revisão 8 — construído nesta consolidação*                               |
| **Cad_Participante_Dados_Bancarios.Tipo_Conta (conta_salario) / Cad_Vinculo_Emprego / Cad_Rh_Motivo_Desligamento (Fase 0 / Fase 5 — Folha & RH)**                                                               | Tipo_Conta_Favorecido (seção 5) diferencia conta-salário de conta corrente/poupança no item de remessa; em rescisão por óbito, há um item de pagamento para cada recebedor (Mov_Rh_Desligamento_Recebedor), não para o colaborador falecido (revisão 91).                                                                                          | *Fase 0, revisão 30; Fase 5, revisão 5 — construídos nesta consolidação*                          |
| **Cad_Bloco_Fechamento / Cad_Periodo_Fechamento / Cad_Periodo_Fechamento_Filial (Bloco="tesouraria")**                                                                                                          | Adicionado nesta revisão (6): trava a baixa automática (retorno bancário, seção 6) e a baixa manual disparada a partir desta Tesouraria por Filial+competência — o mesmo bloco que trava Mov_Titulo/Mov_Titulo_Baixa em Contas a Pagar/Receber (revisão 9 daquele documento, mesma consolidação), um único bloco de fechamento estendendo-se sobre os dois documentos. | *Fase 0, seção 10, revisão 37; Contas a Pagar/Receber, revisão 9 — construído nesta consolidação* |

12\. Notas e Observações Técnicas

- Este documento se apoia em seis domínios de Cad_Classe_Sistema (Fase 0): tipo_ocorrencia_retorno_bancario, tipo_classificacao_extrato, tipo_documento_cobranca e tipo_finalidade_pagamento (já existentes, renomeados nesta revisão de nomes com "cnab" para nomes canal-neutros — tipo_ocorrencia_retorno_bancario, especificamente, foi criado na revisão 20 do Fase 0 e é o único caso deste dicionário em que um nome de domínio já publicado foi alterado, não só estendido; Alberto confirmou explicitamente que está tudo bem alterar nome já publicado nesta fase de especificação), e dois domínios novos — tipo_notificacao_sistema (seção 9) e tipo_provedor_integracao_bancaria (seções 5 e 6). Todos cadastros abertos, um novo valor nunca exige mudança de estrutura.

- Layout_Cnab {240, 400} (seção 2) e Codigo_Multa {nao_registra, valor_fixo, percentual} (seção 5) ficaram como enumerações fechadas, dentro da própria entidade, em vez de um domínio Cad_Classe_Sistema — mesmo critério já usado em Periodicidade_Taxa (Mov_Emprestimo, Contas a Pagar/Receber): conjuntos pequenos e estáveis, que não crescem com o tempo como os domínios abertos acima. Tipo_Conta_Bancaria {corrente, poupanca}, que seguia o mesmo critério na Revisão 2, foi removido nesta revisão: ficou redundante quando Cad_Conta_Bancaria passou a suportar três vínculos contábeis simultâneos (seção 2) — o tipo de cada ponta passa a ser inferido por qual vínculo está preenchido, não mais um campo próprio.

- Acao {aviso_vencimento, notificacao_pendencia, bloqueio_zeragem} (Cad_Regua_Cobranca_Faixa, seção 9), Tipo_Ocorrencia {aceito, rejeitado, informativo} e Tipo_Tratamento {baixa_manual, reclassificado, descartado} (Mov_Retorno_Bancario_Item, seção 6) também ficaram como enumerações fechadas, e não domínio aberto: são estruturas fixas do próprio mecanismo — diferente de tipo_evento_conta_financeira ou tipo_credito_adiantamento, que são listas de classificação abertas por natureza.

- Origem_Importacao (Mov_Extrato_Bancario, seção 3) ganhou o valor api_open_finance nesta revisão, em vez de um campo novo dedicado a essa origem — revisão do desenho original mostrou que o campo já existente (que decide como uma linha de extrato chegou ao sistema) já cobria exatamente essa pergunta, só faltava o valor específico para a API de Dados Cadastrais e Transacionais do Open Finance.

- Mov_Remessa_Bancaria_Item.Valor_Principal_Remessa (seção 5) é copiado do saldo em aberto no momento da geração — se o título mudar de saldo depois disso, este documento assume que cabe à camada de aplicação decidir se cancela/reemite a remessa; a estrutura de dados não impede um Mov_Retorno_Bancario_Item chegando com Valor_Total_Ocorrencia diferente do Valor_Principal_Remessa original — a baixa gerada (ID_Baixa_Gerada) sempre usa o valor real do retorno, fidelidade ao valor real, nunca o da remessa.

- Mov_Conciliacao_Bancaria (seção 4) não valida estruturalmente que a soma de Valor_Conciliado por linha de extrato não ultrapasse Mov_Extrato_Bancario.Valor, nem que a soma por evento interno não ultrapasse o valor daquele evento — mesma filosofia de todo o dicionário: a estrutura registra o evento, a camada de aplicação garante a consistência.

- O critério de sugestão automática da tela de consistência (seção 6) — banco e código de ocorrência, por analogia ao critério confirmado para o extrato (seção 3) — é uma extensão minha, não uma confirmação literal de Alberto sobre esse ponto específico; fica sinalizado como observação técnica, não como estrutura decidida com a mesma certeza do resto.

- ID_Autorizacao_Api/Status_Autorizacao_Api (Mov_Remessa_Bancaria_Item, seção 5) aplicam-se sempre que Canal_Transmissao=open_finance, em qualquer Tipo — não há um campo separado para indicar se a autorização é de um fluxo de pagamento ou de recebimento porque o próprio campo Tipo (cobranca/pagamento) do cabeçalho já dá essa indicação.

- Nesta revisão (4), Alberto confirmou, na rodada de checagem de pendências do ciclo "consolidar", que o nome ID_Autorizacao_Api/Status_Autorizacao_Api (seção 5) é suficientemente genérico para cobrir também o fluxo de recebimento via Pay by Bank (o cliente autoriza, no banco dele, um pagamento direto à Mlegate) — deixa de ser suposição (ver Revisão 3, seção 13) e passa a ser estrutura confirmada; nenhuma mudança de campo ou de nome foi necessária.

- Revisão 5 — ID_Tipo_Servico_Lote (Mov_Remessa_Bancaria, seção 5) assume que a folha entrega, no nível de aplicação, os títulos já separados por natureza de forma que cada lote de remessa contenha só um tipo de serviço (ex.: um lote código 30 só com líquido de colaboradores, um lote código 22 só com tributos por código de barras) — a estrutura não impede misturar naturezas num mesmo Mov_Remessa_Bancaria, mas o CNAB 240 exige homogeneidade de tipo de serviço por lote; fica como responsabilidade de quem monta a remessa, não como restrição garantida por esta modelagem.

- Revisão 5 — Codigo_Barras (Mov_Remessa_Bancaria_Item, seção 5) ficou como texto livre, sem decompor os campos da linha digitável (banco, moeda, dígito verificador, valor, fator de vencimento) — mesmo critério de fidelidade ao valor real já usado em outros campos deste documento; se a Mlegate precisar validar/decompor a linha digitável antes do envio, é responsabilidade da camada de aplicação.

- Revisão 5 — Tipo_Conta_Favorecido (Mov_Remessa_Bancaria_Item, seção 5) é uma CÓPIA de Cad_Participante_Dados_Bancarios.Tipo_Conta no momento da geração, mesmo critério de fidelidade já usado para Codigo_Banco_Favorecido/Agencia_Favorecido/Conta_Favorecido — se o colaborador trocar de conta-salário para conta corrente depois de uma remessa já enviada, o item já enviado preserva o tipo transmitido naquele momento.

- Revisão 6 — a execução do pagamento (seção 6) passa a respeitar o bloco de fechamento "tesouraria" (Fase 0, seção 10, revisão 37), a mesma trava que Contas a Pagar/Receber aplica a Mov_Titulo/Mov_Titulo_Baixa (revisão 9 daquele documento) — nenhum campo novo, só o comportamento de aplicação descrito na seção 6. Sem checagem de pendência no fechamento, mesmo critério dos demais blocos do dicionário, exceto Compras.

- Revisão 6 — a competência usada no gate da baixa (seção 6) é derivada da data da própria baixa (Data_Baixa/Data_Recebimento_Cnab, Contas a Pagar/Receber seção 3), não da Data_Emissao do título original — um título nascido num mês pode ser baixado num mês seguinte já fechado para "tesouraria", sem que isso reabra ou afete o fechamento do mês de nascimento (bloco/competência avaliados independentemente a cada evento); suposição razoável, não confirmada literalmente por Alberto neste nível de detalhe.

- Revisão 7 — Bloco 1 da validação geral (Relatório de Validação Geral e Desenho do Bloco 1): Cad_Conta_Bancaria passa a referenciar Cad_Instituicao_Financeira (Fase 0) em vez do código do banco em texto livre. A convenção completa (vigência, identidade + versão, sucessão de códigos oficiais, competência, CNPJ alfanumérico, um campo por informação, saldos guardados de período fechado, sequência de fechamento) vive na Fase 0, seções 2 e 10 (revisão 41).

- Revisão 8 — tipo lógico "código (n)" definido por Alberto — todo campo que identifica algo (inscrição, documento, agência, conta, número e série de nota, matrícula, código oficial) é caractere, nunca numérico: os zeros à esquerda fazem parte do código, e o padrão pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos revistos: Agencia, Agencia_Favorecido, Carteira_Cobranca, Chave_Pix, Chave_Pix_Favorecido, Codigo_Banco_Favorecido, Codigo_Barras, Conta_Favorecido, Convenio_Cobranca, Digito_Agencia, Digito_Conta, Documento_Banco, Nosso_Numero, Numero_Conta. Convenção completa na Fase 0, seção 2.6 (revisão 42).

13\. Próximo Passo

*A Revisão 3 fechou todos os ganchos que a Revisão 2 havia deixado explícitos: canal de notificação da régua, tela de consistência para retorno sem remessa correspondente, campo de origem em Mov_Titulo_Baixa (patch em Contas a Pagar/Receber), cadastro de dados bancários do fornecedor (Fase 0), bandas de aging configuráveis, gatilho automático (por sugestão) de devedor duvidoso, e a integração de fato dos gatilhos de bloqueio dentro de Mov_Cotacao_Venda (patch em CRM & Vendas) — além de estender o desenho para cobrir API e Open Finance, ao lado do arquivo CNAB, e o rastreio de provedores técnicos de integração como a Celcoin. A Revisão 4 (ciclo "consolidar") foi só texto: confirmou, sem mudança estrutural, que ID_Autorizacao_Api/Status_Autorizacao_Api (seção 5, seção 12) já serve genericamente ao fluxo Pay by Bank.*

*Esta Revisão 5 (mesmo ciclo "consolidar") conecta a remessa de pagamento à folha (Fase 5 — Folha & RH, via Contas a Pagar/Receber, revisão 8), pedido por Alberto para que o pagamento de colaboradores use de fato os mesmos layouts CNAB/API já existentes, em vez de um mecanismo à parte: Mov_Remessa_Bancaria ganha ID_Tipo_Servico_Lote (seção 5), distinguindo lote de fornecedor (código 20), salário (código 30, com suporte a crédito em conta e a cartão-salário) e tributo por código de barras (código 22, Segmento O); Mov_Remessa_Bancaria_Item ganha as formas de lançamento cartao_salario/codigo_barras, o campo Codigo_Barras correspondente, e Tipo_Conta_Favorecido, que diferencia conta-salário de conta corrente/poupança — cópia de Cad_Participante_Dados_Bancarios.Tipo_Conta (Fase 0, revisão 30, também construída nesta consolidação). Em rescisão por óbito, o favorecido do pagamento já chega resolvido para o beneficiário certo, sem tratamento especial nesta Tesouraria — resolvido inteiramente do lado de Folha & RH/Contas a Pagar/Receber.*

*Ponto que fica como observação, não como gancho bloqueante: o critério de sugestão automática da tela de consistência (seção 6) é uma extensão minha por analogia, não uma confirmação literal — vale revisitar se Alberto notar comportamento diferente do esperado.*

*Esta Revisão 6 conecta este documento ao mecanismo transversal de fechamento de período generalizado na Fase 0 (seção 10, revisão 37): a execução do pagamento — a baixa automática gerada pelo retorno bancário e a baixa manual disparada a partir desta Tesouraria (seção 6) — passa a travar por Filial+competência sob o bloco "tesouraria", o MESMO bloco, não um bloco coordenado, que Contas a Pagar/Receber usa para travar o nascimento/alteração de Mov_Titulo e de Mov_Titulo_Baixa (revisão 9 daquele documento, mesma consolidação): apesar de as duas entidades estarem fisicamente cadastradas naquele documento, a trava é uma só, cobrindo os dois lados do fluxo — entrada de título e execução de pagamento. Sem checagem de pendência no fechamento, por decisão de Alberto — diferente de Compras, o único bloco do dicionário com essa validação — porque um título em aberto aguardando pagamento é o estado normal deste bloco.*

*Seguindo a ordem original do Documento Analítico, o módulo natural seguinte continua sendo Contabilidade & Fiscal (apuração de impostos, SPED, inclusive o tratamento de PIS/COFINS sobre rendimento financeiro, as retenções de IR/ISS/INSS/IOF em pagamento a fornecedor — seção 5 — e o lançamento da provisão para devedores duvidosos — seção 8 —, todos deixados como gancho) — mas, como sempre neste projeto, a decisão de por onde continuar é sua.*

*Revisão 7 — Bloco 1 da validação geral consolidado junto com a Fase 0 (revisão 41). Próximos passos combinados com Alberto: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação antes de consolidar.*

*Revisão 8 — tipo lógico "código" aplicado junto com a revisão 42 da Fase 0. Próximos passos combinados com Alberto: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação antes de consolidar.*



14\. Anexo --- Entidades novas da revisão 25 (documentos 107 e 124)

Revisão 25 do dicionário: a ordem de pagamento ao exterior, aprovada por Alberto em 27/10/2026.

14.1. Remessa internacional (documentos 107 e 124)

Mov_Remessa_Bancaria_Item_Exterior

A ordem de pagamento ao exterior (D-N371; documentos 107 e 124, Q107-1 a Q107-6 e Q107-1a, 1b, 2a, 2b, 3a, 4a e 6a, aprovadas por Alberto em 27/10/2026 com "sim aprovo"). Uma linha por item de remessa de pagamento que vai ao exterior (Forma_Lancamento = transferencia_internacional); o item de remessa, com 33 campos quase todos "só quando cobrança" ou "só quando pagamento", não ganha mais campos opcionais. Sem vigência (é um fato). **Cópia do que foi transmitido**, no mesmo critério dos campos do favorecido do item: o que foi enviado fica registrado mesmo que o cadastro mude depois. Regras: (1) a ordem só existe quando o banco do favorecido está no exterior, e o item ao exterior exige a linha; (2) validações da geração, que bloqueiam a remessa: SWIFT do favorecido, IBAN ou número da conta, natureza copiada do título, Responsavel_Tarifas escolhido e moeda da ordem igual à do título; avisos sem bloquear: país do SWIFT diferente do país do banco e roteamento ausente em país que costuma exigir; (3) a natureza do câmbio é sempre a do título e **não pode ser trocada** no título enquanto houver ordem gerada e não rejeitada (Q107-6 e 6a); (4) o ERP **sugere** o responsável pelas tarifas pela última ordem do participante e o operador confirma sempre (Q107-4a); (5) a forma do Y520 é deduzida (ordem em moeda estrangeira: forma 1; em reais: forma 2, que o contador confirma) e confirmada na tela ao gerar; (6) a baixa automática nasce do retorno aceito com a taxa do contrato (a do retorno vale sobre a Taxa_Cambio_Contrato_Previo) e a classificação do Y520 nasce classificada, com a forma e a natureza da ordem e a referência = Numero_Contrato_Cambio do retorno; sem taxa, o item fica pendente na área de inconsistências; (7) uma remessa de pagamento tem só itens ao exterior ou só itens nacionais, e a conta de origem da remessa ao exterior fica em banco brasileiro; as formas 4 e 5 do Y520 não passam por remessa; (8) tarifas e IOF do câmbio chegam pelo retorno nos campos que já existem, e o tratamento contábil é do contador; (9) um só banco intermediário por ordem.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item_Exterior** | *identificador* | --- |
| **ID_Item_Remessa** | *referência (Mov_Remessa_Bancaria_Item), única* | O item a que a ordem pertence. Um item, no máximo uma linha. |
| **ID_Moeda** | *referência (Cad_Moeda)* | A moeda da ordem: a do título. Quando existe esta linha, Valor_Principal_Remessa do item está nesta moeda. |
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial)* | Copiada do título (documento 103). A mesma natureza vai ao Y520. |
| **Codigo_Swift_Favorecido** | *código (11)* | O SWIFT do banco do favorecido, copiado de Cad_Instituicao_Financeira. Obrigatório. |
| **Iban_Favorecido** | *código (34), opcional* | Copiado do dado bancário do participante. |
| **Codigo_Roteamento_Favorecido** | *código (20), opcional* | Copiado do dado bancário do participante. |
| **Nome_Banco_Favorecido** | *texto* | O nome do banco, como foi transmitido. |
| **ID_Pais_Banco_Favorecido** | *referência (Cad_Pais)* | O país do banco, copiado da instituição. |
| **Endereco_Favorecido** | *texto, opcional* | O endereço do favorecido, como foi transmitido (texto único, copiado do endereço do participante). |
| **Responsavel_Tarifas** | *enumeração {remetente, dividido, favorecido}* | Quem paga as tarifas dos bancos: OUR (remetente), SHA (dividido) ou BEN (favorecido), o campo "details of charges" da mensagem SWIFT. Escolhido por quem paga, **sem valor padrão do ERP**; o ERP sugere pela última ordem do participante e o operador confirma sempre. |
| **Codigo_Swift_Intermediario** | *código (11), opcional* | O banco intermediário, copiado do dado bancário do participante. |
| **Codigo_Roteamento_Intermediario** | *código (20), opcional* | Idem. |
| **Conta_Intermediaria** | *código (34), opcional* | A conta do favorecido (ou do banco dele) no intermediário. |
| **Numero_Contrato_Cambio_Previo** | *código (40), opcional* | O contrato de câmbio **já fechado antes** da ordem, quando houver. Vazio quando o banco abre o contrato ao executar. |
| **Taxa_Cambio_Contrato_Previo** | *número (19,8), opcional* | A taxa do contrato fechado antes (Q107-1a), obrigatória quando Numero_Contrato_Cambio_Previo está preenchido. Serve de **taxa sugerida** na baixa quando o retorno não a traz; quando o retorno traz a taxa, **vale a do retorno**. Revisão 88 (documento 332; D-N907; F4): o tamanho passa a ser escrito no tipo (19 dígitos, 8 decimais). |



15\. Anexo --- Documento 250: motor de envio bancário (entidades novas da revisão 56)

Revisão 56 do dicionário (consolidação de 23/11/2026, pelas recomendações): 15 entidades novas neste módulo, do documento 250 (versão 16; D-N639 a D-N658): o motor de envio bancário (motor nº 35), que serve a qualquer banco por **drivers** (um plugin por banco e canal, como o `Cad_Dfe_Driver` dos documentos fiscais), com a **matriz de capacidades** que mostra ou esconde cada operação, o canal da conta (ambiente e referência ao cofre, nunca o segredo), as carteiras de cobrança cadastradas em cada banco (D-N655), a mensagem e o histórico de cada envio, o mapa de ocorrências (o código do banco vira a ação do ERP, inclusive o **motivo da baixa**), o webhook, o DDA, o Pix Automático, os dados de tributo e de cobrança do item e os certificados de confiança dos bancos. **A carga de drivers e de mapas só vem quando houver o manual de cada banco**; DDA e Pix Automático estão desenhados e ficam desligados na matriz até a fase 2 do produto (R115). Os 53 campos novos de 5 entidades existentes (remessa, item de remessa, retorno, item de retorno e extrato) estão nas próprias entidades, e os 2 domínios novos, na Fase 0.

15.1. Núcleo do motor de envio bancário: driver, matriz de capacidades, canal da conta, webhook, mensagem, histórico e mapa de ocorrências (documento 250)

Cad_Banco_Driver

Revisão 56 (documento 250; D-N639 a D-N658): **O driver: um canal de um banco (ou de um agregador).** Espelha o `Cad_Dfe_Driver` (o registro de plugins dos documentos fiscais): cada combinação de **banco e canal** é um plugin com versão e vigência. Trocar a versão do layout ou da API é uma nova versão do registro, não uma alteração de código dos módulos.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Banco_Driver** | *identificador* | --- |
| **ID_Banco_Driver_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Banco_Driver_Versao). ID_Banco_Driver é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Codigo** | *código (até 40) --- identidade* | Código único do plugin (ex.: CNAB240_COBRANCA_033, API_COBRANCA_001, AGREGADOR_X); campo de identidade |
| **Nome** | *texto* | Nome para tela e log |
| **ID_Instituicao_Financeira** | *referência (Cad_Instituicao_Financeira), opcional* | O banco a que o plugin pertence; vazio no agregador, que atende vários bancos |
| **Tipo_Canal** | *enumeração {cnab_150, cnab_240, cnab_400, cnab_500, cnab_750, api_rest, api_soap, open_finance, agregador}* | `api_soap` (versão 8 do documento 250) é o webservice SOAP/XML da cobrança da Caixa, com envelope XML no lugar do JSON (R62); `cnab_500` (versão 11 do documento 250) é o **PAGFOR** do Bradesco, de 500 posições, que leva o Pix no cabeçalho (R101); `cnab_150` (versão 12 do documento 250) é o CNAB de **150 posições** do Pix Automático da Caixa, trocado por VAN (R110) |
| **Versao_Layout** | *texto, opcional* | A versão do manual ou da API que o plugin implementa (ex.: "Febraban 10.11", "API 2.10.0"); texto livre, porque cada banco numera de um jeito |
| **Versao_Driver** | *texto* | Versão do plugin |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Banco_Driver_Capacidade

Revisão 56 (documento 250; D-N639 a D-N658): **A matriz de capacidades: o que cada driver faz.** Cada banco oferece um conjunto diferente de produtos e de formas de retorno (seção 3.8 do documento 250). Em vez de código com "se for o banco X", o ERP lê esta matriz e **mostra ou esconde** a operação (por exemplo, "baixar título" só aparece se o driver da conta tem o produto cobrança).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Banco_Driver_Capacidade** | *identificador* | --- |
| **ID_Banco_Driver** | *referência (Cad_Banco_Driver)* | O driver |
| **Produto** | *enumeração {cobranca_boleto, boleto_com_pix, cobranca_pix, pagamento, tributo, pix_pagamento, extrato, posicao_cobranca, dda, pix_automatico, validacao_conta, fgts_saldo_rescisorio, debito_veicular}* | {cobranca_boleto, boleto_com_pix, cobranca_pix, pagamento, tributo, pix_pagamento, extrato, posicao_cobranca, dda, pix_automatico, validacao_conta, fgts_saldo_rescisorio, debito_veicular} Revisão 58 (documento 250; D-N675 e R137): novo valor `debito_veicular`, o débito veicular que a Mlegate paga (Bradesco, por API, PR e MG; outro estado por guia com código de barras, pelo produto `tributo`). Um driver à parte; sem canal, o produto fica desligado. Os valores do SISDEB (débito automático) só entram com contrato, na fase 2. |
| **Retorno_Por** | *enumeração {arquivo, webhook, consulta, webhook_e_consulta}* | Como o resultado volta |
| **Ambiente_Teste** | *enumeração {sim, nao, parcial}* | O Itaú tem sandbox no portal (sem certificado, com token de 5 minutos) e a emissão do boleto tem uma etapa `simulacao` que só valida; o Santander tem fontes que divergem (seção 3.5 do documento 250) |
| **Limite_Itens_Por_Mensagem** | *número, opcional* | Teto de itens por chamada ou lote (a Senior cita 100 pagamentos por chamada de Pix; o extrato do Bradesco devolve no máximo 5.000 transações por consulta; o PagBB do BB aceita 500 lançamentos por lote, o retorno do BB por API 10.000 boletos por chamada e o extrato do BB 120 registros por página, no mínimo 30) |
| **Janela_Maxima_Consulta_Dias** | *número, opcional* | O maior período que o banco aceita **numa só consulta** (o extrato do BB: 31 dias; o do Bradesco: 1 ano). O driver divide períodos maiores. É diferente de `Dias_Retroativos_Consulta`, que diz até onde dá para voltar |
| **Liberacao_Do_Lote** | *enumeração {pelo_erp_por_api, pelo_erp_por_arquivo, no_portal_do_banco, nao_exige}, opcional* | {pelo_erp_por_api, pelo_erp_por_arquivo, no_portal_do_banco, nao_exige}: quem dá a **liberação** que o banco pede depois de receber o lote. No PagBB do BB é o próprio cliente, por API, e a liberação não se desfaz (R58); no Itaú e no Bradesco a aprovação pós-autorizada é feita no portal do banco (`aguardando_aprovacao_no_banco`) |
| **Horario_Abertura** | *hora, opcional* | Hora em que o banco começa a aceitar o produto no dia (a TED do Bradesco abre às 06h30 e fecha às 17h, só em dia útil, R47) |
| **Horario_Corte** | *hora, opcional* | Hora limite do dia para o banco processar no mesmo dia |
| **Operacoes_Da_Linha** | *enumeração {todas, registro, alteracao_baixa_consulta}, opcional* | {todas, registro, alteracao_baixa_consulta}: quais operações do produto esta linha cobre, quando o banco dá **janelas diferentes por operação**. Na cobrança por webservice da Caixa o registro vale 24 horas e a alteração, a baixa e a consulta têm horário comercial; o driver cadastra **duas linhas** do mesmo produto. Vazio = todas (R64) |
| **Horario_Corte_Fim_De_Semana** | *hora, opcional* | A hora de fechamento aos sábados, domingos e feriados, quando difere da dos dias úteis (Caixa: 20h, contra 22h nos dias úteis; a abertura é às 8h nos dois casos) (R64) |
| **Periodicidade_Retorno_Minutos** | *número, opcional* | De quanto em quanto tempo o banco publica o retorno **em lote** quando há retorno "online": o do CNAB da Caixa sai a cada 15 minutos, além do consolidado do dia. Define a frequência da consulta do ERP e o que o painel chama de atraso do retorno (R24 e R67) |
| **Intervalo_Minimo_Entre_Chamadas_Segundos** | *número, opcional* | O intervalo mínimo que o driver deixa entre duas chamadas ao banco. O manual do Pix Automático da Caixa **proíbe rajada** de chamadas e a listagem da base sem consentimento do cliente, **sem dar o limite em número**; o valor é do canal e fica configurável, e o driver nunca dispara os itens de uma remessa em paralelo sem espaçamento (R72) |
| **Indisponivel_De** | *hora, opcional* | Início da janela diária em que a API **sai do ar** (a cobrança e o boleto híbrido do Bradesco: 00h00) |
| **Indisponivel_Ate** | *hora, opcional* | Fim dessa janela (03h00 no Bradesco). Dentro dela o driver não envia nem consulta e a fila do ERP espera (R40) |
| **Dias_Maximos_Agendamento** | *número, opcional* | Até quantos dias à frente o banco aceita agendar (a MUFG cita 30 dias corridos; no Pix Automático, 10 dias corridos antes da data, versão 9 do documento 250) |
| **Dias_Minimos_Antecedencia_Agendamento** | *número, opcional* | O mínimo de dias corridos **antes** da data em que o banco aceita receber a instrução de cobrança (Pix Automático: 2; o máximo, 10, fica em `Dias_Maximos_Agendamento`). Fora da faixa o banco rejeita (R79) |
| **Horario_Limite_Cancelamento_Recebedor** | *hora, opcional* | A hora limite, no **dia anterior** à liquidação, para o recebedor cancelar uma cobrança agendada (Pix Automático da Caixa: 22h; o pagador cancela pelo app dele até 23h59 e o ERP só recebe o aviso) (R81) |
| **Confirmacao_Apos_Consulta** | *booleano, opcional* | {sim, nao}: se o produto de pagamento tem **duas etapas**, uma que **consulta e valida** (e devolve os valores atualizados) e outra que **confirma** o pagamento. É assim no Santander (todos os produtos de pagamento) e no tributo e na conta de consumo do Bradesco (`tipoRegistro` 0 e 1). `sim` faz o ERP guardar o valor da consulta, conferir com o título e só então confirmar (R86 e R87). Vazio = uma etapa só |
| **Janela_Sequencia_Arquivo** | *número, opcional* | Bradesco, cobrança em CNAB 400: quantos números **acima** do último o banco aceita no número sequencial da remessa (**10**). Número **menor** que o último **rejeita o arquivo inteiro**; até 10 acima o banco aceita, e os números pulados podem ser usados no mesmo dia. O ERP numera em sequência por canal e nunca reaproveita número (R96) |
| **Cancelamento_Pagamento_Por** | *enumeração {arquivo, api, portal, nao_ha}, opcional* | {arquivo, api, portal, nao_ha}: por onde o ERP **cancela ou altera** um pagamento já enviado. No Multipag do Bradesco é por **arquivo** (exclusão, alteração de valor e de data, bloqueio e liberação, `pelo_erp_por_arquivo` em `Liberacao_Do_Lote`); no Santander a API não traz cancelamento (R97) |
| **Dias_Retroativos_Consulta** | *número, opcional* | Até quantos dias para trás o banco deixa consultar (o Itaú: 2 anos nas consultas de Pix); define até onde dá para recuperar um webhook ou um arquivo perdido (R24). Bradesco: liquidados 60 dias a partir do pagamento; extrato até 10 anos (1 ano por consulta, por desempenho); pagamento de tributo 5 anos. BB: extrato até 5 anos; consulta de baixa operacional até 5 dias depois do pagamento (R56) |
| **Nosso_Numero_Gerado_Por** | *enumeração {banco, empresa}, opcional* | Só nos produtos de cobrança. Onde a empresa numera o título (o Itaú, na carteira 109), o ERP gera o nosso número em sequência por conta e carteira (R25). No BB também é a empresa que numera (20 posições, sequência por convênio; R54) |
| **Validade_Token_Minutos** | *número, opcional* | Quanto tempo vale o token que o banco emite (o Bradesco: 60 minutos; o sandbox do Itaú: 5). O ERP guarda o token e o reutiliza até perto do fim; pedir token a cada chamada pode bloquear a credencial no Bradesco (R39) |
| **Observacao** | *texto, opcional* | Particularidade do banco que não cabe em campo |

*Revisão 58 --- campos alterados: Produto; valores de enumeração novos: Produto (+debito_veicular).*

Cad_Conta_Bancaria_Canal

Revisão 56 (documento 250; D-N639 a D-N658): **O canal da conta: credencial, ambiente e retorno.** Uma conta pode usar canais diferentes por produto (cobrança por API e pagamento por CNAB, por exemplo) e ambientes diferentes (homologação e produção). Segue o padrão do `Cad_Autoridade_Fiscal_Credencial`: **o ERP guarda só a referência ao cofre**, nunca o segredo.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Bancaria_Canal** | *identificador* | --- |
| **ID_Conta_Bancaria_Canal_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Conta_Bancaria_Canal_Versao). ID_Conta_Bancaria_Canal é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | A conta (`Cad_Conta_Bancaria`) |
| **ID_Banco_Driver** | *referência (Cad_Banco_Driver)* | O plugin usado |
| **Produto** | *enumeração {cobranca_boleto, boleto_com_pix, cobranca_pix, pagamento, tributo, pix_pagamento, extrato, posicao_cobranca, dda, pix_automatico, validacao_conta, fgts_saldo_rescisorio, debito_veicular}* | {cobranca_boleto, boleto_com_pix, cobranca_pix, pagamento, tributo, pix_pagamento, extrato, posicao_cobranca, dda, pix_automatico, validacao_conta, fgts_saldo_rescisorio, debito_veicular} Revisão 58 (documento 250; D-N675 e R137): novo valor `debito_veicular`, o débito veicular que a Mlegate paga (Bradesco, por API, PR e MG; outro estado por guia com código de barras, pelo produto `tributo`). Um driver à parte; sem canal, o produto fica desligado. Os valores do SISDEB (débito automático) só entram com contrato, na fase 2. |
| **Ambiente** | *enumeração {homologacao, sandbox, producao}* | `sandbox` (versão 10 do documento 250) existe porque o Santander lista **três** ambientes na API de pagamentos (sandbox, homologação e produção); o Itaú também tem sandbox (R6) |
| **Tipo_Autenticacao** | *enumeração {nenhuma, oauth_client_credentials, oauth_mtls, jwt_bearer, oauth_senha_internet_banking, consentimento_open_finance, hash_na_mensagem}* | Os sete modos vistos nas fontes (seção 3.5 do documento 250); `nenhuma` é o CNAB por arquivo; `hash_na_mensagem` (versão 8 do documento 250) é o da cobrança da Caixa, em que o ERP calcula um hash SHA-256 que vai dentro do XML e **não há segredo nem token** (R63) |
| **ID_Certificado** | *referência (Cad_Certificado_Digital), opcional* | Certificado (`Cad_Certificado_Digital`) quando o banco exige mTLS. O Itaú pede, no portal oficial, um **certificado dinâmico** ativo para todas as APIs e um certificado mTLS no webhook de Pix (uma fonte secundária diz que o de NF-e não serve); o Santander aceita o A1 da NF-e; o Inter gera o certificado junto com a credencial |
| **Client_Id** | *texto, opcional* | Identificador público da aplicação no banco |
| **ID_Segredo_Client** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 71 (documento 285, Q285-1; D-N773): o segredo (client secret, senha) **cifrado** no cofre (tipo `client_secret`); o ERP não o grava em claro e ele nunca volta em consulta. **Substitui** `Referencia_Cofre_Segredo` (texto). |
| **Escopos** | *texto, opcional* | Escopos pedidos ao banco (o BB recusa o token se o escopo tiver API não habilitada) |
| **Url_Base_Api** | *texto, opcional* | Endereço base da API no ambiente do canal. O Itaú usa endereços diferentes para boleto, Pix e Pix Automático e já avisou que os do Pix mudam; por isso o endereço é dado do canal, não do código |
| **Url_Token_Autenticacao** | *texto, opcional* | Endereço de quem emite o token do banco (o Itaú usa um endereço por produto, por exemplo emissão de boleto e SISPAG, e outro, do portal, no sandbox). O webhook que o banco chama no ERP fica na entidade da seção 4.16 do documento 250 |
| **Codigo_Convenio** | *texto, opcional* | Convênio do canal; vazio = vale o `Convenio_Cobranca` da conta **D-N655:** com carteiras cadastradas (`Cad_Conta_Bancaria_Carteira`), vale a da carteira do título; este campo serve só à conta que não cadastrou carteira. |
| **Data_Expiracao_Credencial** | *data, opcional* | Vencimento da credencial ou do certificado (o do Inter vale 1 ano); alimenta o aviso |
| **Dias_Aviso_Vencimento** | *número, opcional* | Quantos dias antes avisar (mesmo padrão de `Cad_Certificado_Digital`) |
| **ID_Segredo_Chave_Aplicacao** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 71 (documento 285, Q285-1; D-N773; **substitui** `Referencia_Cofre_Chave_Aplicacao`, texto): a **chave da aplicação** que o BB exige em toda chamada (`gw-dev-app-key`, **na URL**; R53). Não é o segredo do token, mas identifica a aplicação e **não pode aparecer em log**; a chave fica **cifrada** no cofre (tipo `chave_aplicacao`) e o ERP só guarda a referência a ele. Versão 8 do documento 250: na Caixa é o `apikey` do Pix Automático, que vai em **cabeçalho** de toda chamada, ao lado do token (R71) |
| **Codigo_Variacao_Carteira** | *texto, opcional* | A variação da carteira de cobrança (BB: obrigatória no registro, na consulta e no retorno por API; vazio = vale a da conta, que **não tem** esse campo). Convênio e carteira já existem (`Codigo_Convenio` e `Carteira_Cobranca`) **D-N655:** com carteiras cadastradas (`Cad_Conta_Bancaria_Carteira`), vale a da carteira do título; este campo serve só à conta que não cadastrou carteira. |
| **Modalidade_Cobranca** | *enumeração {simples_com_registro, simples_sem_registro, vinculada, descontada, financiada_vendor}, opcional* | A modalidade do convênio no BB: {simples_com_registro, simples_sem_registro, vinculada, descontada, financiada_vendor} (códigos 1, 2, 4, 6 e 8 do BB; o registro pela API só aceita simples e vinculada). Define quais comandos o banco aceita no convênio **D-N655:** com carteiras cadastradas (`Cad_Conta_Bancaria_Carteira`), vale a da carteira do título; este campo serve só à conta que não cadastrou carteira. |
| **Identificacao_Cliente_Http** | *texto, opcional* | O texto que o ERP envia no cabeçalho `User-Agent`. O manual do Pix Automático da Caixa avisa que um `User-Agent` genérico pode ser tratado como robô e bloqueado; o ERP envia um nome próprio e fixo, por canal (R72) |
| **Data_Validacao_Boleto_Impresso** | *data, opcional* | A data em que o banco validou as amostras do boleto que o **ERP imprime** neste convênio (Caixa: de 10 a 20 amostras entregues à agência centralizadora, R74). **Vazio = o ERP não gera o PDF do boleto desse banco para o convênio.** Não vale para o boleto que o próprio banco emite |
| **Padrao_Nome_Arquivo** | *texto, opcional* | O padrão do nome do arquivo que o banco exige (Bradesco: cobrança `CBDDMM??.REM`, PAGFOR `PGDDMMX.REM`; no teste a extensão é `TST` e o retorno vem como `RST`). No mesmo dia **não** se envia dois arquivos com o mesmo nome (R95) |
| **Id_Workspace_Banco** | *texto, opcional* | Santander: o identificador (UUID) do **workspace** no banco, que vai na **URL de toda chamada** de pagamento e de DDA. O workspace reúne a conta de débito principal, as adicionais e as chaves de cada produto (boleto, conta de consumo e tributo, Pix, TED, tributo por campo, DDA); é dado do canal, não da conta (R84) |
| **Meio_Transmissao** | *enumeração {portal_manual, host_a_host, api, van}, opcional* | Revisão 59 (documento 250; Q250-67, D-N680 e R139): Revisão 59 (documento 250; Q250-67, D-N680): **por onde o arquivo ou a chamada vai ao banco**, para o ERP saber se envia sozinho ou se gera o arquivo para o usuário enviar. `portal_manual`: o ERP **gera o arquivo** e o usuário o sobe no portal do banco (Net Empresa/WebTA do Bradesco, Itaú Empresas e o aplicativo web do Itaú para o CNAB 400), e o ERP espera o retorno; `host_a_host`: o ERP **envia e busca sozinho** pelo canal dedicado; `api`: chamada de API do banco; `van`: rede de valor agregado (por exemplo, a Caixa). Vazio = não informado. Cada combinação de layout e meio é **um canal** da conta (R138 e R139). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 58 --- campos alterados: Produto; valores de enumeração novos: Produto (+debito_veicular).*

*Revisão 59 --- campos novos: Meio_Transmissao.*

Mov_Banco_Mensagem

Revisão 56 (documento 250; D-N639 a D-N658): **A mensagem: o registro de tudo que vai e volta do banco.** É a trilha de integração, no padrão de `Mov_Dfe_Transmissao` e `Mov_Dfe_Tarefa`: toda chamada de API, todo arquivo enviado ou recebido e todo webhook viram uma linha. É ela que dá **idempotência** (não enviar duas vezes), **nova tentativa** e **prova** do que o banco respondeu.

*Vigência: não.*

*Único: (ID_Conta_Bancaria_Canal, Chave_Idempotencia) quando Status diferente de duplicada.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Banco_Mensagem** | *identificador* | --- |
| **ID_Conta_Bancaria_Canal** | *referência (Cad_Conta_Bancaria_Canal)* | O canal usado |
| **Direcao** | *enumeração {envio, retorno}* | {envio, retorno} |
| **Tipo_Mensagem** | *enumeração {remessa, retorno_arquivo, registro_titulo, simulacao_titulo, instrucao_titulo, consulta, webhook, pagamento, extrato, dda}* | {remessa, retorno_arquivo, registro_titulo, simulacao_titulo, instrucao_titulo, consulta, webhook, pagamento, extrato, dda} |
| **Chave_Idempotencia** | *texto (200)* | Código único por intenção (ex.: remessa + item + comando); o mesmo envio repetido não gera segunda linha efetiva. Onde o banco tem cabeçalho de idempotência (o `idempotency-key` do SISPAG do Itaú), é este valor Revisão 88 (documento 332; F6): o banco recusa a chave repetida no mesmo canal; o aviso repetido do banco é gravado com Status = duplicada. |
| **Id_Correlacao_Banco** | *texto, opcional* | O identificador que o banco devolve ou exige. O Itaú exige o `x-itau-correlationID` em toda chamada e quem o gera é o ERP; o Pix usa `txid` e `E2eid` |
| **ID_Remessa** | *referência (Mov_Remessa_Bancaria), opcional* | A remessa de origem, quando houver |
| **ID_Retorno** | *referência (Mov_Retorno_Bancario), opcional* | O retorno gerado, quando houver |
| **Status** | *enumeração {pendente, enviada, aceita, rejeitada, erro_transiente, erro_definitivo, duplicada}* | {pendente, enviada, aceita, rejeitada, erro_transiente, erro_definitivo, duplicada} |
| **Tentativa** | *número* | Número da tentativa |
| **Proxima_Tentativa** | *data/hora, opcional* | Quando tentar de novo (só `erro_transiente`) |
| **Codigo_Retorno** | *texto, opcional* | Código HTTP ou do banco e o texto (2 campos) |
| **Descricao_Retorno** | *texto, opcional* | Código HTTP ou do banco e o texto (2 campos) |
| **Data_Hora_Envio** | *data/hora* | Quando saiu (ou quando chegou, no retorno) |
| **Data_Hora_Resposta** | *data/hora, opcional* | Quando o banco respondeu |
| **ID_Documento_Corpo_Envio** | *referência (Cad_Documento), opcional* | O corpo enviado e o recebido, guardados como documento (`Cad_Documento`, o mesmo destino que `Mov_Dfe_Transmissao` usa para o XML), para auditoria (2 campos) |
| **ID_Documento_Corpo_Retorno** | *referência (Cad_Documento), opcional* | O corpo enviado e o recebido, guardados como documento (`Cad_Documento`, o mesmo destino que `Mov_Dfe_Transmissao` usa para o XML), para auditoria (2 campos) |

Mov_Remessa_Bancaria_Evento

Revisão 56 (documento 250; D-N639 a D-N658): **O histórico de situação da remessa.** A remessa hoje não tem situação. Cada mudança vira uma linha, e o campo `Status` da remessa (seção 4.12 do documento 250) guarda só o valor atual.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Remessa_Evento** | *identificador* | --- |
| **ID_Remessa** | *referência (Mov_Remessa_Bancaria)* | A remessa |
| **Status** | *enumeração {gerada, aguardando_envio, enviada, recebida_pelo_banco, aguardando_aprovacao_no_banco, aguardando_liberacao, parcialmente_processada, processada, rejeitada, cancelada}* | `aguardando_liberacao` (versão 7 do documento 250) é a espera pela **liberação que o próprio ERP dá por API** (PagBB do BB, R58), diferente de `aguardando_aprovacao_no_banco` |
| **Data_Hora_Evento** | *data/hora* | Quando mudou |
| **ID_Participante_Responsavel** | *referência (Cad_Participante), opcional* | Quem causou a mudança (vazio quando foi o retorno do banco) |
| **ID_Banco_Mensagem** | *referência (Mov_Banco_Mensagem), opcional* | A mensagem que causou a mudança |
| **Observacao** | *texto, opcional* | Texto livre |

Cad_Banco_Ocorrencia_Mapa

Revisão 56 (documento 250; D-N639 a D-N658): **O mapa de ocorrências: o código do banco vira ação do ERP.** O mesmo código tem significado diferente por banco e por versão (o código `BD` é «inclusão efetuada com sucesso» no Bradesco e na Caixa e «pagamento agendado» no SISPAG do Itaú; nos três, o pagamento foi **aceito e ainda não foi pago**, e o ERP não o baixa). O mapa traduz o código que o banco mandou para a **ocorrência padrão** do ERP (`tipo_ocorrencia_retorno_bancario`) e diz o que o ERP faz.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Banco_Ocorrencia_Mapa** | *identificador* | --- |
| **ID_Banco_Ocorrencia_Mapa_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Banco_Ocorrencia_Mapa_Versao). ID_Banco_Ocorrencia_Mapa é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Banco_Driver** | *referência (Cad_Banco_Driver)* | O driver cujo código está sendo traduzido |
| **Tipo_Mensagem** | *enumeração {retorno_cobranca, retorno_pagamento, webhook}* | {retorno_cobranca, retorno_pagamento, webhook} |
| **Codigo_Banco** | *código (até 30)* | O código como o banco manda (texto até 30; pode ser alfanumérico, como `BD`, `ZI`, `5A`, ou uma palavra, como `BAIXA_EFETIVA` e `BAIXA_OPERACIONAL` no webhook do Itaú) |
| **Descricao_Banco** | *texto* | O texto do manual do banco |
| **ID_Codigo_Ocorrencia** | *referência (Cad_Classe_Sistema, domínio = tipo_ocorrencia_retorno_bancario)* | A ocorrência padrão do ERP (`Cad_Classe_Sistema`, domínio `tipo_ocorrencia_retorno_bancario`) |
| **Acao_Erp** | *enumeração {baixar_titulo, confirmar_registro, rejeitar, informativo, lancar_tarifa, reapresentar, alertar, estornar_baixa, encerrar_sem_pagamento}* | `estornar_baixa` (versão 7 do documento 250) desfaz uma baixa já feita, como o código 10 do webhook do BB, o cancelamento da baixa operacional (R56); `encerrar_sem_pagamento` (versão 12 do documento 250) encerra a cobrança **sem pagar** o título: cancelamento, decurso de prazo, baixa pelo banco, protesto ou transferência para desconto. O título continua em aberto e abre tratamento (R107) |
| **Motivo_Baixa** | *enumeração {pagamento, pagamento_em_cartorio, cancelamento_pelo_beneficiario, cancelamento_pelo_pagador, decurso_de_prazo, baixa_pelo_banco, baixa_por_protesto, transferencia_para_desconto, outro}, opcional* | O **motivo** da baixa, quando a ocorrência é de baixa: {pagamento, pagamento_em_cartorio, cancelamento_pelo_beneficiario, cancelamento_pelo_pagador, decurso_de_prazo, baixa_pelo_banco, baixa_por_protesto, transferencia_para_desconto, outro} (domínio `motivo_baixa_titulo_bancario`). Só `pagamento` e `pagamento_em_cartorio` permitem `baixar_titulo`; os demais usam `encerrar_sem_pagamento` (R107) |
| **Codigo_Complementar_Banco** | *texto, opcional* | O código que **complementa** a ocorrência e muda o seu significado, como o banco manda (texto até 30). No Itaú é a **agência cobradora** do retorno de cobrança: 7744 (pedido de baixa do beneficiário), 7788 (baixa automática) e 7777 (baixa pelo banco). A linha do mapa passa a ser a **dupla** código e complemento (R109) |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Conta_Bancaria_Canal_Webhook

Revisão 56 (documento 250; D-N639 a D-N658): **O webhook do canal: onde e como o banco avisa o ERP.** Acréscimo da versão 3 do documento 250, a partir da API de boletos do Itaú: o banco cadastra, **por conta e por tipo de aviso**, o endereço do ERP, a forma como o banco se autentica ao chamá-lo e o valor mínimo para avisar. Substitui o campo `Url_Retorno_Webhook` que a versão 2 do documento 250 colocava no canal. Segue o padrão do `Cad_Autoridade_Fiscal_Credencial`: o segredo só no cofre.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Canal_Webhook** | *identificador* | --- |
| **ID_Conta_Bancaria_Canal** | *referência (Cad_Conta_Bancaria_Canal)* | O canal a que o aviso pertence |
| **Tipo_Notificacao** | *enumeração {baixa_efetiva, baixa_operacional, pix_recebido, pix_devolucao, pix_automatico_recorrencia, pix_automatico_solicitacao, pix_automatico_cobranca, outro}* | O Itaú cadastra a baixa efetiva e a operacional em separado; o aviso de devolução de Pix só por pedido ao contato comercial; o Pix Automático tem um webhook para a recorrência e outro para a cobrança |
| **Url_Callback** | *texto* | Endereço HTTPS do ERP que o banco chama; no Itaú não pode ser um endereço IP, e no aviso de Pix o banco acrescenta o sufixo `/pix` ao endereço cadastrado |
| **Tipo_Autenticacao_Callback** | *enumeração {nenhuma, oauth_client_credentials, mtls}* | Como o banco se identifica ao chamar o ERP. No Itaú, o aviso de boleto usa OAuth (o ERP expõe um endereço de token) e o de Pix e os de Pix Automático usam certificado mTLS (o ERP confia na autoridade certificadora do próprio Itaú) |
| **Url_Autenticacao_Callback** | *texto, opcional* | Endereço do ERP onde o banco pega o token antes de chamar (só HTTPS) |
| **Escopo_Callback** | *texto, opcional* | Escopo que o banco pede ao pegar o token |
| **Client_Id_Callback** | *texto, opcional* | O identificador que o ERP deu ao banco para pegar o token |
| **ID_Segredo_Callback** | *referência (Cad_Cofre_Segredo), opcional* | Revisão 71 (documento 285, Q285-1; D-N773): o segredo que o ERP deu ao banco, **cifrado** no cofre (tipo `segredo_callback`). **Substitui** `Referencia_Cofre_Callback` (texto). |
| **Valor_Minimo_Notificacao** | *número, opcional* | Valor abaixo do qual o banco não avisa (no Itaú, o padrão é R$ 0,10; liquidação de valor menor não gera aviso, e a consulta continua sendo a rede de segurança, R24) |
| **Chave_Pix** | *texto, opcional* | A chave Pix a que o webhook de Pix pertence (até 77 posições): no Itaú o cadastro é **por chave**, e só o Pix recebido por chave é avisado |
| **Id_Registro_Banco** | *texto, opcional* | O identificador do cadastro no banco (no Itaú: agência, conta, DAC e o código do tipo de aviso) |
| **Situacao** | *enumeração {pendente_cadastro, aguardando_banco, ativo, inativo, com_erro}* | `aguardando_banco` é a espera depois do envio do certificado público por e-mail, onde o banco cadastra o aviso à mão (o Bradesco leva até 5 dias úteis; R40) |
| **Data_Hora_Cadastro** | *data/hora, opcional* | Quando o banco confirmou o cadastro |

Cad_Conta_Bancaria_Carteira

Revisão 56 (documento 250; D-N639 a D-N658): **As carteiras de cobrança registradas em cada banco.** Pedido de Alberto (23/11/2026): "em todos os bancos tem que abrir para criar o número da carteira; deixar cadastrado para cada banco as carteiras registradas neles". Uma linha por **conta bancária e carteira**, com a variação, o convênio e a modalidade, **criada pelo usuário em qualquer banco**: nada é fixo no ERP nem no driver. O item de cobrança aponta para a carteira (`ID_Carteira_Cobranca`); sem escolha, vale a carteira marcada como padrão da conta. Os campos `Codigo_Convenio`, `Codigo_Variacao_Carteira` e `Modalidade_Cobranca` do canal passam a valer só para a conta que não cadastrou carteira. **Leitura minha:** o convênio mora na carteira (o mesmo banco pode ter vários convênios, um por carteira). Chave de negócio: conta bancária, número da carteira, variação e `Vigencia_Inicio`. **A Caixa (versão 16 do documento 250):** o campo de carteira do CNAB 240 tem 1 posição e o retorno traz o `1` para cobrança simples; o convênio tem 7 posições e **não há campo de variação**; o nosso número leva 2 posições de modalidade mais 15 de identificação.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Bancaria_Carteira** | *identificador* | --- |
| **ID_Conta_Bancaria_Carteira_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Conta_Bancaria_Carteira_Versao). ID_Conta_Bancaria_Carteira é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria) --- identidade* | A conta no banco a que a carteira pertence (o banco vem da conta) Revisão 88 (documento 332; D-N907; F1): passa a fazer parte da identidade. |
| **Numero_Carteira** | *código (até 10) --- identidade* | O número da carteira como o banco o identifica, escrito pelo usuário; cada banco usa um código e o ERP não os fixa; campo de identidade |
| **Codigo_Variacao_Carteira** | *código (até 10), opcional* | A variação da carteira, quando o banco a exige (o BB) |
| **Codigo_Convenio** | *código (até 20), opcional* | O convênio de cobrança desta carteira, quando o banco trabalha por convênio (BB, Caixa, Bradesco e outros); vazio usa o `Convenio_Cobranca` da conta |
| **Modalidade_Cobranca** | *enumeração {simples_com_registro, simples_sem_registro, vinculada, descontada, caucionada, cessao, financiada_vendor}, opcional* | A modalidade da carteira no banco |
| **Descricao** | *texto, opcional* | Nome para a tela (por exemplo, "Cobrança simples registrada") |
| **Padrao** | *booleano* | Verdadeiro na carteira que vale quando o título não escolhe uma; uma só por conta (aviso do Motor se houver mais de uma) |
| **Situacao_Carteira** | *enumeração {ativa, suspensa, encerrada}* | A situação da carteira no banco; só a ativa recebe título novo |
| **Data_Habilitacao_Banco** | *data, opcional* | Quando o banco habilitou a carteira (conferência com o contrato) |
| **Layout_Cnab** | *enumeração {240, 400}, opcional* | Revisão 59 (documento 250; Q250-63, D-N688 e R150): Revisão 59 (documento 250; Q250-63, D-N688, R150): o layout do CNAB **desta carteira**, quando for **diferente** do padrão da conta. **Vazio = usa o `Layout_Cnab` da conta** (`Cad_Conta_Bancaria`), que é o padrão dos registros novos. Vale só para registros **novos**; o título guarda o layout em que foi registrado (R132). A carteira com layout próprio exige canal ativo daquele layout na conta (`Cad_Conta_Bancaria_Canal`); senão o ERP recusa o registro. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 59 --- campos novos: Layout_Cnab.*

15.2. DDA: boletos que o banco entrega ao pagador (documento 250; desenhado agora, implementado na fase 2 do produto)

Mov_Dda_Titulo

Revisão 56 (documento 250; D-N639 a D-N658): **DDA: o boleto emitido contra a empresa.** O Débito Direto Autorizado entrega ao ERP, antes do vencimento, os boletos emitidos contra o CNPJ da empresa. Serve para o contas a pagar **achar** o título e para **não pagar duas vezes**.

*Vigência: não.*

*Único: (ID_Conta_Bancaria, Chave_Titulo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Dda_Titulo** | *identificador* | --- |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | A conta cujo DDA entregou o boleto |
| **ID_Banco_Mensagem** | *referência (Mov_Banco_Mensagem), opcional* | A mensagem de origem |
| **Chave_Titulo** | *texto (28)* | Banco mais o campo livre do código de barras (posições 20 a 44), como na fonte do layout DDA |
| **Codigo_Barras** | *texto, opcional* | Código de barras |
| **ID_Participante_Beneficiario** | *referência (Cad_Participante), opcional* | O fornecedor, quando o CNPJ já está cadastrado |
| **Documento_Beneficiario** | *texto* | CPF ou CNPJ do beneficiário |
| **Nome_Beneficiario** | *texto* | Nome do beneficiário |
| **Data_Vencimento** | *data* | Vencimento |
| **Valor_Nominal** | *número* | Valor |
| **Numero_Documento** | *texto, opcional* | Número do documento do beneficiário |
| **Status** | *enumeração {recebido, vinculado, pago, baixado_pelo_beneficiario, alterado, ignorado}* | {recebido, vinculado, pago, baixado_pelo_beneficiario, alterado, ignorado} |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | O título a pagar vinculado (`Mov_Titulo`) |
| **Data_Hora_Recebimento** | *data/hora* | Quando o ERP recebeu |
| **Data_Hora_Vinculo** | *data/hora, opcional* | Quando foi vinculado a um título |
| **Identificador_Dda_Banco** | *texto, opcional* | Santander: o identificador do boleto no DDA (`authorizedDirectDebitId`, 17 posições no exemplo) que a consulta de detalhe pede, junto com o código e o CPF ou CNPJ do pagador |
| **Documento_Pagador** | *texto, opcional* | O CPF ou CNPJ de **quem** o boleto foi emitido contra, quando o DDA devolve (o do Santander cobre também os CNPJ agregados, como as filiais). Liga o boleto à filial certa (R15) |
| **Data_Limite_Pagamento** | *data, opcional* | A data limite para pagar, diferente do vencimento (`paymentLimitDate`). Depois dela o banco não aceita o pagamento do boleto |
| **Valor_Minimo** | *número, opcional* | O menor valor aceito, quando o boleto permite pagamento parcial (`minimumValue`) |
| **Codigo_Situacao_Banco** | *texto, opcional* | A situação **como o banco manda** (Santander: aberto a vencer, aberto vencido, agendado, pago, emitido e oculto, mais o código e a descrição do detalhe); o ERP guarda o bruto e o `Status` é a tradução (R10) |

15.3. Pix Automático: recorrência, cobrança e tentativa (documento 250; desenhado agora, implementado na fase 2 do produto)

Mov_Pix_Recorrencia

Revisão 56 (documento 250; D-N639 a D-N658): **Pix Automático: a recorrência autorizada.** Para cobrar mensalidades e parcelas de contrato por débito autorizado pelo cliente. A recorrência nasce "pendente de confirmação" e só aceita cobrança depois de confirmada pelo pagador.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pix_Recorrencia** | *identificador* | --- |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria)* | A conta recebedora |
| **ID_Participante_Pagador** | *referência (Cad_Participante)* | O cliente |
| **ID_Gestao_Contrato** | *referência (Cad_Gestao_Contrato), opcional* | O contrato que gera as cobranças (`Cad_Gestao_Contrato`) |
| **Id_Recorrencia** | *texto* | O identificador de 29 posições do arranjo (padrão "RR", "RN", "CR" ou "CN" + 8 do agente + data + sequencial de 11); o segundo caractere diz se permite nova tentativa |
| **Id_Solicitacao** | *texto, opcional* | Identificador da solicitação de confirmação (29 posições), necessário para cancelar a solicitação enviada ao app do cliente |
| **Jornada** | *enumeração {sem_qr_notificacao_app, qr_so_recorrencia, qr_com_cobranca_imediata, qr_com_pagamento_ou_agendamento, aguardando_definicao}* | As quatro jornadas do guia do BCB, na ordem em que o Itaú as numera (`JORNADA_1` a `JORNADA_4`, mais `AGUARDANDO_DEFINICAO`; a correspondência é leitura minha) |
| **Status** | *enumeração {pendente_confirmacao, aprovada, rejeitada, cancelada, expirada}* | (no Itaú: CRIADA, APROVADA, REJEITADA, CANCELADA e EXPIRADA) |
| **Status_Solicitacao** | *enumeração {criada, enviada, recebida, rejeitada, aceita, expirada, cancelada}, opcional* | A solicitação de confirmação enviada ao app do cliente (jornada sem QR) tem ciclo próprio no Itaú; a recorrência fica `pendente_confirmacao` até a solicitação ser `aceita` |
| **Periodicidade** | *enumeração {anual, semestral, trimestral, mensal, semanal}* | (os mesmos cinco valores da API do Itaú) |
| **Politica_Retentativa** | *enumeração {nao_permite, permite_ate_3_em_7_dias}* | (no Itaú: `NAO_PERMITE` e `PERMITE_3R_7D`) |
| **Valor_Fixo** | *número, opcional* | Quando a parcela é fixa (`valorRec` no Itaú) |
| **Valor_Maximo** | *número, opcional* | Teto autorizado pelo cliente, quando o valor varia |
| **Valor_Minimo_Recebedor** | *número, opcional* | Valor mínimo que o recebedor define quando o valor varia; **a API do Itaú não aceita ao mesmo tempo o valor fixo e o mínimo** (R30) |
| **Chave_Pix_Recebedor** | *texto* | A chave Pix (DICT) da conta que recebe, copiada no envio (até 77 posições): a conta pode ter mais de uma chave e a API pede a usada |
| **Contrato_Vinculo** | *texto* | Número do contrato que a recorrência paga, como foi transmitido (até 35 posições); obrigatório na API do Itaú |
| **Objeto_Vinculo** | *texto* | Descrição do contrato, como foi transmitida (até 35 posições); obrigatória na API do Itaú |
| **Id_Location_Recorrencia** | *texto, opcional* | Identificador numérico da location da recorrência no banco; a API do Itaú pede na criação da cobrança |
| **Data_Inicio** | *data, opcional* | Vigência da recorrência (2 campos) |
| **Data_Fim** | *data, opcional* | Vigência da recorrência (2 campos) |
| **Location** | *texto, opcional* | URL do payload (até 77 posições) |
| **Data_Hora_Criacao** | *data/hora* | Quando o ERP criou |
| **Data_Hora_Confirmacao** | *data/hora, opcional* | Quando o cliente confirmou |
| **Solicitante_Encerramento** | *enumeração {psp_pagador, usuario_pagador, psp_recebedor, usuario_recebedor}, opcional* | Quem cancelou a recorrência (os quatro solicitantes da API do Itaú) |
| **Codigo_Encerramento** | *texto, opcional* | O código bruto do cancelamento ou da rejeição, como o banco mandou (até 4 posições; por exemplo `AP13` a `AP15` na rejeição e `ACCL`, `CPCL`, `DCSD`, `FRUD`, `SLCR` e `SLDB` no cancelamento; o arquivo marca `ERSL` e `PCFD` como obsoletos); a tradução vai ao mapa de ocorrências (R35) |
| **Ispb_Psp_Pagador** | *texto, opcional* | ISPB do banco do cliente (8 posições), que o Itaú entrega na consulta dos dados do pagador; a agência e a conta, do escopo complementar, ficam só no corpo da mensagem (R21) |
| **Motivo_Cancelamento** | *texto, opcional* | Texto livre quando cancelada ou rejeitada |
| **ID_Pix_Recorrencia_Anterior** | *referência (Mov_Pix_Recorrencia), opcional* | A recorrência cancelada que esta substitui. Pela regra geral do convênio da Caixa, **alterar** uma recorrência confirmada (valor, periodicidade, vigência) é **cancelar e criar outra**, que o cliente precisa confirmar de novo; o vínculo guarda a cadeia e impede cobrar nas duas (R82) |

Mov_Pix_Recorrencia_Agendamento

Revisão 56 (documento 250; D-N639 a D-N658): **Pix Automático: cada cobrança da recorrência.** Cada parcela é uma **cobrança** da recorrência, enviada ao banco do cliente entre 2 e 10 dias antes da data. O `txid` identifica a cobrança até a conciliação. **A versão 4 do documento 250 passou o estado para o do Itaú** (criada, ativa, concluída, expirada, rejeitada, cancelada) e tirou daqui a tentativa e o `E2eid`, que agora vivem em `Mov_Pix_Recorrencia_Tentativa` (seção 4.18 do documento 250): a mesma cobrança pode ter até 4 tentativas.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pix_Agendamento** | *identificador* | --- |
| **ID_Pix_Recorrencia** | *referência (Mov_Pix_Recorrencia)* | A recorrência |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | O título a receber que esta cobrança quita |
| **Txid** | *texto* | Identificador da cobrança (até 35 posições), usado para cancelar, pedir nova tentativa e conciliar |
| **Data_Prevista_Liquidacao** | *data* | A data da cobrança |
| **Ajuste_Dia_Util** | *booleano, opcional* | {sim, nao}: se a cobrança marcada para um dia que não é útil passa ao dia útil seguinte. No convênio da Caixa o padrão é **sim** e o recebedor pode desligar em cada agendamento (`ajusteDiaUtil` da API do arranjo). Vazio = o padrão do convênio |
| **Valor** | *número* | Valor |
| **Status** | *enumeração {criada, ativa, concluida, expirada, rejeitada, cancelada}* | (os seis estados da cobrança no Itaú) |
| **Solicitante_Encerramento** | *texto, opcional* | Quem cancelou a cobrança, quando cancelada (a lista de solicitantes da cobrança é a mesma da recorrência) |
| **Codigo_Encerramento** | *texto, opcional* | O código bruto do cancelamento ou da rejeição, como o banco mandou (até 4 posições; por exemplo `ACCT`, `BLCK`, `CCLD`, `FAIL`, `OTHR`, `SLBD` e `SLCR` no cancelamento, e 19 códigos na rejeição); a tradução vai ao mapa (R35) |
| **Data_Hora_Status** | *data/hora* | Quando o status mudou pela última vez |

Mov_Pix_Recorrencia_Tentativa

Revisão 56 (documento 250; D-N639 a D-N658): **Pix Automático: cada tentativa de cobrança.** Acréscimo da versão 4 do documento 250, a partir da API completa do Pix Automático do Itaú: a cobrança traz uma **lista de tentativas**, cada uma com tipo, estado, data de liquidação e `endToEndId`. A primeira é a instrução original; a nova tentativa (até 3, em até 7 dias corridos, só com a política `PERMITE_3R_7D`) é um pedido novo sobre a mesma cobrança.

*Vigência: não.*

*Único: (ID_Pix_Agendamento, Numero_Tentativa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pix_Tentativa** | *identificador* | --- |
| **ID_Pix_Agendamento** | *referência (Mov_Pix_Recorrencia_Agendamento)* | A cobrança |
| **Numero_Tentativa** | *número* | 1 na instrução original; 2 a 4 nas novas tentativas |
| **Tipo_Tentativa** | *texto* | O código bruto do banco (no Itaú: `AGND`, `NTAG` e `RIFL`; o arquivo não explica os três, Q250-16) |
| **Data_Liquidacao_Prevista** | *data* | A data prevista para esta tentativa |
| **Status** | *enumeração {solicitada, agendada, paga, cancelada, rejeitada, expirada}* | (os seis estados da tentativa no Itaú) |
| **E2eid** | *texto, opcional* | Identificador fim a fim do Pix, quando paga |
| **Codigo_Rejeicao** | *texto, opcional* | O código bruto quando a tentativa é rejeitada; a tradução vai ao mapa (R35) |
| **Data_Hora_Status** | *data/hora* | Quando o status mudou pela última vez |

15.4. Dados do item de remessa que só alguns bancos e produtos usam: tributo e cobrança (documento 250)

Mov_Remessa_Bancaria_Item_Tributo

Revisão 56 (documento 250; D-N639 a D-N658): **Item de pagamento de tributo (guia sem título comum).** Os segmentos de tributo do CNAB 240 (N e O) e os pagamentos de tributo por API pedem dados que o item de remessa não tem. **A estrutura é mínima e provisória:** as posições de cada tributo só foram vistas em parte (seção 3.3 do documento 250) e fecham quando você trouxer o manual do banco.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item_Remessa_Tributo** | *identificador* | --- |
| **ID_Item_Remessa** | *referência (Mov_Remessa_Bancaria_Item)* | O item de remessa a que pertence |
| **Tipo_Tributo** | *enumeração {gps, darf, darf_simples, gare, fgts, dae, outro_com_codigo_de_barras, gru}* | {gps, darf, darf_simples, gare, fgts, dae, outro_com_codigo_de_barras, gru} |
| **Codigo_Receita** | *texto, opcional* | Código da receita |
| **Tipo_Identificacao_Contribuinte** | *enumeração {cnpj, cpf, pis, cei, numero_beneficio, titulo, debcad, referencia}, opcional* | A lista de identificações vista no layout |
| **Identificacao_Contribuinte** | *texto, opcional* | O número do contribuinte |
| **Periodo_Apuracao** | *texto, opcional* | Competência ou período |
| **Numero_Referencia** | *texto, opcional* | Número de referência da guia |
| **Data_Vencimento_Tributo** | *data, opcional* | Vencimento da guia |
| **Valor_Principal_Tributo** | *número* | Principal |
| **Valor_Multa_Tributo** | *número, opcional* | Acréscimos (2 campos) |
| **Valor_Juros_Tributo** | *número, opcional* | Acréscimos (2 campos) |
| **Subtipo_Gare** | *enumeração {icms, itcmd}, opcional* | Santander: {icms, itcmd}: a GARE tem **dois leiautes** na API do Santander, com campos diferentes (a do ICMS pede inscrição estadual e auto de infração; a do ITCMD, o número da declaração, em `Numero_Referencia`). Só vale com `Tipo_Tributo` = `gare` (R91) |
| **Numero_Divida_Ativa_Ou_Etiqueta** | *texto, opcional* | Santander, GARE: o número da inscrição em dívida ativa ou da etiqueta da guia |
| **Numero_Auto_Infracao_Ou_Parcela** | *texto, opcional* | Santander, GARE do ICMS: o número do AIIM, do DEICMEME ou da parcela (o banco aceita um só, até 9 dígitos) |
| **Valor_Acrescimo_Financeiro_Tributo** | *número, opcional* | Santander, GARE: o acréscimo financeiro, que não é juros nem multa |
| **Valor_Honorarios_Advocaticios_Tributo** | *número, opcional* | Santander, GARE: os honorários advocatícios da guia |
| **Receita_Bruta_Acumulada_Tributo** | *número, opcional* | Bradesco, Multipag, DARF Simples, segmento N3: a receita bruta acumulada que o DARF do Simples pede |
| **Percentual_Receita_Bruta_Tributo** | *número, opcional* | DARF Simples, N3: o percentual sobre a receita bruta |
| **Valor_Atualizacao_Monetaria_Tributo** | *número, opcional* | GPS, segmento N1: a atualização monetária, separada de juros e multa |
| **Observacao_Tributo** | *texto, opcional* | Santander: o texto livre da guia (até 30 posições na GARE) |
| **Valor_Outras_Entidades** | *número, opcional* | Valor de outras entidades (GPS) |
| **Identificador_Fgts** | *texto, opcional* | Identificador do recolhimento do FGTS |
| **Valor_Desconto_Tributo** | *número, opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote, GRU: o **desconto** da guia. |
| **Valor_Outras_Deducoes_Tributo** | *número, opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote, GRU: **outras deduções**. |
| **Valor_Outros_Acrescimos_Tributo** | *número, opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote, GRU: **outros acréscimos** (não é juros nem multa). |
| **Codigo_Identificador_Tributo** | *texto (2), opcional* | Revisão 80 (documento 313; D-N863): BB, Pagamentos em Lote, DARF e GPS: o **código identificador do tributo**, de 2 posições. **O arquivo do banco não explica o sentido**; o campo guarda o que o banco pede e o sentido fica na Q250-86 (b). |

*Revisão 80 --- campos novos: Valor_Desconto_Tributo, Valor_Outras_Deducoes_Tributo, Valor_Outros_Acrescimos_Tributo, Codigo_Identificador_Tributo; valores de enumeração novos: Tipo_Tributo (+gru).*

Mov_Remessa_Bancaria_Item_Cobranca

Revisão 56 (documento 250; D-N639 a D-N658): **Dados de cobrança do item: protesto, negativação, descontos, juros, bonificação, validade e pagamento divergente.** Acréscimo da versão 3 do documento 250, ampliado na versão 5 do documento 250 com o que o Bradesco pede (15 campos: negativação, prazo em dias úteis, juros em percentual, descontos 2 e 3, bonificação, pagamento parcial e decurso de prazo) na versão 6 do documento 250 com a validade do Pix no boleto híbrido (1 campo) na versão 7 do documento 250 com o que o BB pede (4 campos: tipo de Pix no boleto, location da recorrência, órgão negativador e pagamento depois do vencimento) e na versão 8 do documento 250 com o que a Caixa pede (3 campos) e com os dados do boleto que o banco devolve (5 campos). O item de cobrança do dicionário tem multa, juros, desconto e abatimento, mas **não tem** os dados que o registro do boleto pede além disso: protesto, negativação, data-limite de pagamento, aceitação de valor divergente e mensagens. A API de boleto do Itaú pede todos; o segmento Y-53 do Banrisul (seção 3.2 do documento 250) traz o pagamento divergente. Uma linha por item de cobrança, no padrão de `Mov_Remessa_Bancaria_Item_Exterior` (o item já tem campos demais para receber mais opcionais). **As instruções de cobrança do Itaú** (uma lista de até **4** códigos na emissão; a consulta de detalhe mostra 3) **saem destes campos**: o driver monta a lista e o banco descarta o excedente.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item_Cobranca** | *identificador* | --- |
| **ID_Item_Remessa** | *referência (Mov_Remessa_Bancaria_Item)* | O item de cobrança a que pertence (um item, no máximo uma linha) |
| **Protestar** | *booleano, opcional* | Se o banco deve protestar o título depois do vencimento; no Itaú, o bloco de protesto só vai quando for sim |
| **Dias_Protesto** | *número, opcional* | Dias depois do vencimento para protestar (no Itaú, de 1 a 99); só quando `Protestar` for sim |
| **Negativar** | *booleano, opcional* | Se o banco deve negativar o pagador; fontes secundárias dizem que o Itaú aceita só um entre protesto e negativação (regra do driver) |
| **Data_Limite_Pagamento** | *data, opcional* | Data depois da qual o boleto não pode mais ser pago (no Itaú, no máximo 10 anos; sem data, vale 10 anos) |
| **Tipo_Recebimento_Divergente** | *enumeração {qualquer_valor, faixa_de_valores, nao_aceita, a_partir_do_minimo}, opcional* | O boleto aceita pagamento de valor diferente do calculado? São os quatro códigos do Itaú |
| **Valor_Minimo_Recebimento** | *número, opcional* | Menor valor aceito, quando o tipo pede |
| **Valor_Maximo_Recebimento** | *número, opcional* | Maior valor aceito, quando o tipo pede |
| **Mensagens_Boleto** | *texto, opcional* | Texto impresso no boleto (segmentos R e S do CNAB; no Itaú, uma lista de mensagens) |
| **Texto_Uso_Beneficiario** | *texto, opcional* | Texto livre do beneficiário, devolvido no retorno (25 posições no Itaú; o `controleParticipante` do Bradesco também tem 25 e o banco não o confere) |
| **Dias_Negativacao** | *número, opcional* | Bradesco: dias para negativar, quando `Negativar` for sim. O Bradesco aceita **um** comando de protesto ou de negativação por título, com prazo mínimo de 3 dias corridos ou 1 dia útil na negativação e de 5 corridos ou 3 úteis no protesto, conforme o contrato |
| **Tipo_Dia_Prazo** | *enumeração {corridos, uteis}, opcional* | Bradesco: {corridos, uteis}, a unidade de `Dias_Protesto` e de `Dias_Negativacao` e, na versão 8 do documento 250 (Caixa), dos dias do desconto por antecipação |
| **Tipo_Juros_Mora** | *enumeração {valor_dia, percentual_mes, isento}, opcional* | Bradesco: {valor_dia, percentual_mes, isento}. O item só tinha o valor por dia (`Valor_Juros_Mora_Dia`). Leitura minha: o segmento P do CNAB 240 também traz o código de juros; conferir no manual de cada banco. Valor ou percentual, **nunca os dois** |
| **Percentual_Juros_Mora_Mes** | *número, opcional* | O percentual ao mês, quando `Tipo_Juros_Mora` for `percentual_mes`. O Bradesco calcula o juro diário como valor do título × percentual mensal ÷ 30 |
| **Tipo_Desconto** | *enumeração {valor, percentual, por_dia_antecipacao}, opcional* | {valor, percentual, por_dia_antecipacao}, vale para os três descontos; `por_dia_antecipacao` é o tipo 3 do BB (versão 7 do documento 250) e, na Caixa (versão 8 do documento 250), vem com `Base_Desconto_Antecipacao`. Valor e percentual nunca vão juntos (regra do Bradesco) |
| **Valor_Desconto_2_Remessa** | *número, opcional* | Bradesco, CNAB 240: segmento R: o segundo desconto. O Bradesco aceita até 3, com datas em sequência e a soma menor que o valor do título |
| **Data_Limite_Desconto_2** | *data, opcional* | Até quando vale o segundo desconto; depois da data do primeiro |
| **Valor_Desconto_3_Remessa** | *número, opcional* | O terceiro desconto |
| **Data_Limite_Desconto_3** | *data, opcional* | Até quando vale o terceiro desconto; depois da data do segundo |
| **Valor_Bonificacao_Dia** | *número, opcional* | Bradesco: a redução **por dia** no valor do título até o vencimento, o inverso dos juros (R$ 1,00 por dia num título emitido 20 dias antes dá R$ 20,00 se pago no primeiro dia). Só uma bonificação por título |
| **Percentual_Bonificacao_Dia** | *número, opcional* | A mesma bonificação em percentual ao dia. Valor e percentual nunca vão juntos |
| **Data_Limite_Bonificacao** | *data, opcional* | Até quando vale a bonificação |
| **Permite_Pagamento_Parcial** | *booleano, opcional* | Bradesco: se o boleto aceita pagamento em partes (sim ou não). Para o Itaú, ver `Tipo_Recebimento_Divergente`; o de-para entre os dois é regra do driver |
| **Quantidade_Pagamentos_Parciais** | *número, opcional* | Quantos pagamentos parciais o banco aceita (até 3 posições), só quando `Permite_Pagamento_Parcial` for sim |
| **Dias_Decurso_Prazo** | *número, opcional* | Bradesco, decurso de prazo: dias depois do vencimento em que o título ainda pode ser pago. É a alternativa **em dias** de `Data_Limite_Pagamento`; só vale se o contrato de cobrança estiver com o indicador correspondente zerado. Versão 12 do documento 250: serve também de **prazo de baixa automática** quando `Instrucao_Baixa_Automatica` for `baixar_apos_dias` (Itaú e Santander); é o dia em que a cobrança **caduca** (R108) |
| **Dias_Validade_Pix_Apos_Vencimento** | *número, opcional* | Bradesco, boleto híbrido com QR Code: quantos dias **depois do vencimento** o QR Code do Pix ainda vale (`validadeAposVencimento`, até 4 posições). É regra do **Pix**, separada de `Data_Limite_Pagamento` e de `Dias_Decurso_Prazo`, que valem para o boleto |
| **Tipo_Pix_Boleto** | *enumeração {sem_pix, qr_dinamico, qr_dinamico_recorrencia_numerado_pelo_banco, qr_dinamico_recorrencia_numerado_pelo_cliente, qr_location_recorrencia}, opcional* | BB: o Pix que o boleto leva: {sem_pix, qr_dinamico, qr_dinamico_recorrencia_numerado_pelo_banco, qr_dinamico_recorrencia_numerado_pelo_cliente, qr_location_recorrencia} (os códigos N, S, A, B e C do `indicadorPix`; um caractere inválido vira N **no banco**, por isso o driver só envia estes cinco). No Itaú e no Bradesco o Pix é **outro produto** (R32 e R50); no BB é um campo do registro e também pode ser gerado ou cancelado depois (R54) |
| **Id_Location_Recorrencia_Pix** | *texto, opcional* | BB: o `idLocationRecorrencia`, a location da recorrência (cobrança com vencimento do Pix), só quando o tipo for `qr_location_recorrencia`; fica ao lado de `Id_Location_Pix` do item de remessa |
| **Orgao_Negativador** | *enumeração {serasa, quod}, opcional* | BB: {serasa, quod}, o órgão da negativação (códigos 10 e 11; o registro lista só o 10, a alteração lista os dois). Só quando `Negativar` for sim |
| **Aceita_Pagamento_Apos_Vencimento** | *enumeração {sim, nao, conforme_convenio}, opcional* | BB: {sim, nao, conforme_convenio}: se o boleto pode ser pago depois do vencimento (`indicadorAceiteTituloVencido`). `nao` = só até o vencimento ou o próximo dia útil; `sim` com `Dias_Decurso_Prazo` define os dias corridos (`numeroDiasLimiteRecebimento`); `conforme_convenio` deixa valer o limite do convênio |
| **Tipo_Carteira_Titulo** | *enumeração {simples, caucionada, cessao, descontada}, opcional* | Caixa: {simples, caucionada, cessao, descontada}: a carteira do **título** no registro por webservice (padrão simples). `cessao` exige convênio com garantia de crédito e `descontada`, o produto contratado. Não é a carteira da conta (`Carteira_Cobranca`), que é o código numérico do CNAB |
| **Base_Desconto_Antecipacao** | *enumeração {valor, percentual}, opcional* | Caixa: {valor, percentual}: com `Tipo_Desconto` = `por_dia_antecipacao`, se o desconto por dia é em reais ou em percentual; os dias, corridos ou úteis, ficam em `Tipo_Dia_Prazo`. A Caixa aceita **um** desconto por dia de antecipação por título, ou até três de data fixa |
| **ID_Participante_Sacador_Avalista** | *referência (Cad_Participante), opcional* | Caixa: referência a `Cad_Participante`. O sacador avalista, no boleto de **terceiro habilitado** e no depósito e aporte (grupo próprio do XML da Caixa); no depósito e aporte os dados são os do pagador e **não mudam depois do registro**. A Caixa exige que o CPF ou CNPJ do pagador seja **diferente** do beneficiário (erro 0090); o ERP confere antes de enviar |
| **Linha_Digitavel_Banco** | *texto, opcional* | A linha digitável **como o banco devolveu** no registro e na alteração (Caixa: só vem quando o título está EM ABERTO). O desenho das versões 3 a 7 **não tinha onde guardar** os dados do boleto que o banco devolve, e o boleto impresso, o e-mail e o portal do cliente precisam deles; leitura minha, a conferir nos arquivos dos outros bancos. O ERP guarda como veio e **não recalcula** |
| **Codigo_Barras_Banco** | *texto, opcional* | O código de barras do boleto, como o banco devolveu (44 posições). Não é o `Codigo_Barras` do item de tributo, que é o do documento a pagar |
| **Url_Boleto_Banco** | *texto, opcional* | O endereço do boleto no banco (Caixa: devolvido no registro). Pode expirar; o ERP não o trata como documento, só como atalho |
| **Pix_Copia_E_Cola_Banco** | *texto, opcional* | O texto do Pix "copia e cola" do boleto híbrido (Caixa: `QRCODE`). Guardado como veio, sem interpretar |
| **Url_Qr_Code_Pix_Banco** | *texto, opcional* | O endereço da imagem do QR Code do Pix (Caixa: `URL_QRCODE`) |
| **Condicao_Emissao_Boleto** | *enumeração {banco, cliente}, opcional* | Bradesco, CNAB 400 e 240: {banco, cliente}: quem emite e imprime o boleto. Emitido pelo banco, ele imprime no processo autoenvelopável e entrega pelos Correios, sem comprovante de recebimento; emitido pelo cliente, o arquivo só registra o título (R105) |
| **ID_Carteira_Cobranca** | *referência (Cad_Conta_Bancaria_Carteira), opcional* | D-N655: a carteira registrada no banco em que o título é cobrado (`Cad_Conta_Bancaria_Carteira`, seção 4.20 do documento 250); vazio usa a carteira padrão da conta. Quem cadastrou carteiras escolhe a carteira por aqui; o `Tipo_Carteira_Titulo` segue como o campo que a Caixa pede no registro |
| **ID_Documento_Boleto_Pdf** | *referência (Cad_Documento), opcional* | D-N655: o **PDF do boleto em A4**, no padrão do banco, guardado como documento (`Cad_Documento`). A Mlegate emite o boleto **sempre em PDF A4**, para todos os bancos, e o envia ao cliente por **e-mail ou WhatsApp**; o PDF é o que o ERP gera no padrão do banco ou o que o banco devolve (Caixa: `Url_Boleto_Banco`), e é o mesmo arquivo que o portal do cliente mostra (R123) **Revisão 82 (documento 320; D-N883: Q320-1):** o motor bancário **só gera e guarda** o PDF; **quem pede o envio ao cliente é a Cobrança** (BE6), ao motor de e-mail (arquivo 01, anexo 52) ou ao de WhatsApp (seção 45). Isso responde a Q250-57. |
| **Instrucao_Baixa_Automatica** | *enumeração {sem_instrucao, baixar_apos_dias, baixar_apos_365_dias, padrao_do_banco}, opcional* | {sem_instrucao, baixar_apos_dias, baixar_apos_365_dias, padrao_do_banco}: o que o banco faz com o título vencido e não pago. `baixar_apos_dias` usa `Dias_Decurso_Prazo` (Itaú: código de baixa 1 e prazo de 2 posições; Santander: `writeOffQuantityDays`); `baixar_apos_365_dias` é o código 2 do Itaú; `padrao_do_banco` é o que vale sem instrução (Itaú: **120 dias** depois do vencimento) (R108) |

15.5. Certificados de confiança dos bancos (documento 250)

Cad_Banco_Certificado_Confianca

Revisão 56 (documento 250; D-N639 a D-N658): **Os certificados públicos do banco em que o ERP confia.** Versão 6 do documento 250. O Bradesco publica, no portal, os certificados dos seus servidores (e dos que chamam o ERP no webhook), **renova-os periodicamente** e pede que o cliente adicione o novo como confiável **antes** da troca. Esta tabela guarda **só o que é público** (o certificado do banco, nunca o do ERP, que continua em `Cad_Certificado_Digital`, nem chave privada) e alimenta o aviso de vencimento e a lista de confiança do cliente HTTP do driver. Os sete arquivos recebidos na versão 6 do documento 250 têm validades de 16/01/2027 a 07/10/2027 (seção 3.12.2 do documento 250); os 16 do BB, na versão 7 do documento 250, de 27/12/2026 a 19/10/2027 (seção 3.13.2 do documento 250), e acrescentaram dois campos.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Banco_Certificado_Confianca** | *identificador* | --- |
| **ID_Banco_Driver** | *referência (Cad_Banco_Driver)* | O driver (banco e canal) a que o certificado pertence |
| **Ambiente** | *enumeração {homologacao, sandbox, producao}* | {homologacao, sandbox, producao} |
| **Finalidade** | *enumeração {servidor_api, servidor_token, origem_webhook}* | `servidor_api` é o servidor que o ERP chama; `origem_webhook` é o servidor do banco que chama o ERP (leitura minha, a confirmar na Q250-24: o ERP valida quem chama) |
| **Nome_Servidor** | *texto* | O nome do servidor no certificado (ex.: `openapi.bradesco.com.br`, `boletosliquidados.bradesco.com.br`) |
| **Papel_Na_Cadeia** | *enumeração {servidor, intermediario, raiz}* | O banco entrega servidor, autoridade intermediária e raiz, e a cadeia do webhook de cobrança (ICP-Brasil) difere da das demais (GlobalSign e DigiCert) |
| **Emissor** | *texto* | Quem emitiu o certificado (texto) |
| **Impressao_Digital_Sha256** | *texto* | Impressão do certificado, para o ERP saber que é exatamente o que o banco publicou |
| **Valido_Ate** | *data* | Vencimento do certificado; alimenta o aviso |
| **Dias_Aviso_Antes** | *número, opcional* | Quantos dias antes avisar (padrão sugerido: 60; o primeiro vencimento recebido é 16/01/2027). Mesmo padrão de `Dias_Aviso_Vencimento` do canal |
| **Situacao** | *enumeração {ativo, aguardando_troca, substituido, vencido}* | `aguardando_troca` é o certificado novo já publicado, **confiado antes** da data de troca do banco |
| **ID_Documento_Certificado** | *referência (Cad_Documento), opcional* | O arquivo público do certificado (`Cad_Documento`) |
| **Data_Inicio_Uso_Banco** | *data, opcional* | A data em que o **banco** passa a apresentar este certificado, que **não é** a do início da validade dele: os arquivos do BB vêm em pastas "válido a partir de 26/10" e "até 25/10", e o certificado novo já tinha sido emitido em setembro. É esta data que diz quando o antigo deixa de valer na prática; o ERP confia nos dois até lá (R61) |
| **Origem_Da_Cadeia** | *enumeração {autoridade_publica, pki_do_banco}, opcional* | {autoridade_publica, pki_do_banco}: o BB trocou o certificado do webhook de produção, em 04/11/2026, de uma autoridade pública (GeoTrust e DigiCert) para a **autoridade do próprio banco** (AC Banco do Brasil v3), que não consta das listas de confiança dos sistemas; a de homologação já era assim. A raiz do banco entra **só** na lista de quem chama o webhook, nunca na lista geral (R61) |



16\. Anexo --- Documento 250: boleto com ou sem Pix em parâmetro (entidade nova da revisão 58)

Revisão 58 do dicionário (consolidação de 24/11/2026, «consolidar» de Alberto): 1 entidade nova neste módulo, do documento 250 (versão 33; D-N666): o **parâmetro global** que diz se o boleto novo sai com Pix ou sem Pix (R129). O produto `debito_veicular` entrou também nos campos `Produto` da matriz de capacidades e do canal da conta (D-N675, R137).

16.1. Parâmetro global da cobrança: boleto com ou sem Pix (documento 250)

Cad_Cobranca_Parametro

Revisão 58 (documento 250; D-N666 e D-N675): **O parâmetro global do boleto com ou sem Pix.** Resposta de Alberto à Q250-16 (a): a opção de o boleto aceitar Pix ou não é **do usuário e vale para todos os boletos**; não é escolhida boleto a boleto. Um parâmetro global **com vigência** (a mudança fica registrada), sem empresa nem conta (se um dia a Mlegate quiser por empresa ou por conta, entra um campo opcional, como no parâmetro do vencimento do FGTS). Ligado, todo boleto **novo** sai com Pix (produto `boleto_com_pix` do banco); desligado, sai **sem Pix**; os boletos já registrados não mudam (R129). Se a conta ou o banco não tem o canal do boleto com Pix, o boleto sai sem Pix e o ERP avisa, sem nunca deixar de emitir. Os campos técnicos do item de cobrança (`Tipo_Pix_Boleto`, `Pix_Copia_E_Cola_Banco` e `Url_Qr_Code_Pix_Banco`) são preenchidos pelo motor a partir deste parâmetro e da resposta do banco. Chave de negócio: `Vigencia_Inicio`.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Cobranca_Parametro** | *identificador* | --- |
| **ID_Cobranca_Parametro_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Cobranca_Parametro_Versao). ID_Cobranca_Parametro é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Boleto_Com_Pix** | *booleano* | Verdadeiro: todo boleto **novo** sai com Pix (o produto `boleto_com_pix` do banco). Falso: sai **sem Pix** (R129). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

17\. Anexo --- Documento 288: motor de pagamento de loja (nº 63), entidades novas da revisão 72

Revisão 72 do dicionário (consolidação de 07/12/2026, «consolidar» de Alberto): o **motor de pagamento de loja** do documento 288, versão 6, hoje no destino MO-04: **PicPay** (4 APIs) e **Celcoin** (mesmo canal do motor bancário), com taxa e **comissão por contrato** e **apuração da comissão** conferida **operação por operação** pelo extrato da Celcoin (PL18). **8 entidades e 126 campos.** Só `Cad_Pgto_Loja_Canal` é mestre com versão. Os números de seção citados nas regras são os do documento 288.

17.1. Regras (documento 288, seção 4.4)

| **Regra** | **Efeito** |
|---|---|
| **PL1 (cartão nunca entra no ERP)** | O ERP **nunca recebe nem grava** número de cartão, validade ou código de segurança. Cartão só pelo **lightbox ou redirecionamento** do provedor (o checkout transparente colocaria a loja no escopo de segurança dos dados de cartão; Q288-7). |
| **PL2 (a cobrança nasce do pedido)** | A cobrança só nasce de um **pedido de venda confirmado** (ou de um título). **Valor, pagador e origem** vêm do pedido; a loja não escolhe. |
| **PL3 (idempotência)** | Pedir de novo a mesma cobrança devolve a existente (`Chave_Idempotencia` única). O ERP **cria a chave**, já que o PicPay não mostra idempotência (R118). |
| **PL4 (aviso mais consulta)** | O pagamento vale por **aviso** (com o token do cofre conferido) **ou por consulta**. Cobrança `aguardando_pagamento` é **consultada** até a expiração; **nunca se baixa título só pelo que a loja diz**. |
| **PL5 (o título fica em aberto até o repasse; v2, Q288-11)** | **Cobrança `paga` não baixa o título**: o provedor **confirmou**, mas o dinheiro **ainda não chegou**. O título **continua a receber** até o **repasse**. Quando o repasse chega (aviso do provedor, como o `charge-in` da Celcoin, ou lançamento no extrato conferido pelo `End_To_End_Id`), a cobrança vira `repassada` e **baixa o título** (`Mov_Titulo_Baixa`). **A taxa entra como despesa nesse momento** e, se houver, **a comissão como receita** (Q288-12). Pagamento **diferente do cobrado** (maior ou menor) **não baixa sozinho**: vai para análise. *Como a despesa é lançada na baixa (a baixa tem `Valor_Baixado`, desconto, juros e `Valor_Financeiro`, mas nenhum campo de tarifa) eu confiro na consolidação, sem campo novo se for possível.* |
| **PL6 (expiração)** | Cobrança **expirada** não recebe pagamento; pagamento tardio que chegar vira **análise** (devolver ou nova cobrança). |
| **PL7 (estorno)** | Estorno **total ou parcial** só **depois de paga**, passa pela **régua de aprovação** (motor nº 6) acima de um valor (parâmetro). **Antes do repasse** (v2) o estorno só cancela a cobrança, **sem baixa a reverter**; **depois do repasse** ele **reverte a baixa** do título. A soma dos estornos **não passa** do valor pago. |
| **PL8 (repasse; v2)** | O repasse esperado é calculado pela taxa vigente (`Data_Repasse_Prevista`) e **conferido contra o extrato** da conta que recebe: no Pix, pelo **`End_To_End_Id`**. O PicPay **não tem extrato pela API** (R118): a conferência é **pelo banco que recebe** ou manual. **Cobrança `paga` há mais tempo que o prazo da taxa e sem repasse** entra na **lista de pendências** da Tesouraria. |
| **PL9 (credencial)** | A credencial gira **sem parar a loja**: a nova entra em vigência e a antiga vale até o fim da vigência (o PicPay revoga a antiga 7 dias depois da nova). Segredo **só no cofre**. |
| **PL11 (molde comum dos provedores; v2, Q288-9)** | Os cinco provedores lidos (PicPay, Celcoin, Asaas, Mercado Pago, Pagar.me, mais a Stripe) **concordam em quatro pontos**, e o desenho os usa: **(a)** **nenhum documenta idempotência de forma geral**, então a chave é **nossa** (PL3); **(b)** o **aviso pode chegar duplicado ou não chegar**, então **toda cobrança tem consulta de status** depois do aviso (PL4) e o aviso é processado **uma vez por identificador de evento**; **(c)** a **validação do aviso varia** (token, lista de IPs, nada documentado), então ela é **do plug-in**, não do motor; **(d)** o **estorno** existe, mas as regras variam (parcial, prazo, saldo), então o motor **pergunta ao plug-in** o que o provedor aceita. |
| **PL12 (nova tentativa de cartão; v2)** | Cartão **recusado** só tenta de novo se a **`Cad_Pgto_Loja_Retorno`** do provedor, para aquele meio, código e mensagem, tiver `Permite_Nova_Tentativa` verdadeiro. |
| **PL13 (sem sandbox; v2)** | A **Carteira do PicPay não tem ambiente de teste**: o teste é em produção. O canal da Carteira só é ativado **com o usuário ciente** (o cadastro mostra o aviso) e o teste usa **valor mínimo**, estornado em seguida. Os outros produtos testam em `sandbox`. |
| **PL14 (comissão só vale quando entra; v4, Q288-12)** | A comissão **prevista** (`Valor_Comissao_Prevista`) é **controle**, **não lançamento**. A **receita** da comissão (a **parte da Mlegate**, PL17) só é **reconhecida quando o crédito chega** (`creditada`), como você fez com a taxa (que entra no recebimento): como **não há data para o crédito**, o regime é de **caixa**. O crédito é identificado no **extrato de comissão** do provedor, **linha a linha** (PL18); **valor diferente do previsto** vira `divergente`; previsão **sem crédito** há mais que o prazo do parâmetro `comissao_prazo_alerta_dias` (valor inicial 60, provisório) vira **alerta** para a Tesouraria, **sem lançamento**. |
| **PL15 (qualquer caminho; v4, Q288-16)** | A apuração **não depende do caminho**: loja do cliente do ERP que escolheu a Celcoin, pagamento de contas e recarga, ou operação financeira de cliente de BPO. **Todas gravam** `Mov_Comissao_Parceria`; o **tipo de parceria** (indicação, integrador, solution partner) **é do contrato**, que a Mlegate **ainda não tem**, por isso **não há campo para ele** (se o contrato pedir, entra depois). **Incentivar o uso da Celcoin** é decisão comercial: o ERP **só registra**. |
| **PL16 (dado do cliente; v4)** | A operação de **cliente de BPO** ou de **cliente do ERP** só chega à apuração **se o contrato com o cliente permitir** (a Mlegate vê, daquele cliente, o tipo, o valor e a data da operação, para conferir a comissão). Q288-17 (c). |
| **PL17 (de quem é a comissão; v5, Q288-17)** | **A titularidade é regra, não código.** A comissão pode ser **da Mlegate, do cliente ou dividida**, por cliente, tipo de operação e canal, **com vigência** (`Cad_Comissao_Titularidade`); a regra vigente na data da operação é **copiada** para `Mov_Comissao_Parceria` (`Titular_Aplicado` e as duas colunas seguintes). Como cada caso é tratado quando o crédito chega: **(1) `empresa`**: o valor todo é **receita da Mlegate** (PL14); **(2) `cliente`, crédito na conta do cliente**: o dinheiro **não passa pela Mlegate**, e a apuração **só registra**, para conferência, **sem receita e sem título**; **(3) `cliente`, crédito na conta da Mlegate**: o valor **não é receita** da Mlegate, é **valor a repassar**, e o ERP gera um **título a pagar** ao cliente (`Mov_Titulo`, pelo Contas a pagar) por `Valor_Parte_Cliente`, gravado em `ID_Titulo_Repasse_Cliente`; **(4) `dividida`**: o crédito cai na Mlegate, **só a parte da Mlegate é receita** e a parte do cliente segue o caso (3). **Mudar a regra** vale **daí para a frente** (nova vigência) e **não reescreve** a apuração já feita. A regra usa a permissão `gerir_pagamento_loja`, sem permissão nova. A **contabilidade do cliente** (a receita dele, se ele também usa o ERP) **não é do motor**: segue o fluxo financeiro dele. |
| **PL18 (extrato de comissão; v6, Q288-17 (b))** | A Celcoin **envia um extrato com as operações e os valores da comissão**. **Cada linha do extrato** é ligada à operação da apuração pelo `ID_Operacao_Externo` ou, **na falta dele**, pelo **tipo, data e valor da operação**. **Resultado de cada linha:** valor igual ao previsto → `creditada`; **valor diferente** → `divergente` (o valor do extrato vai para `Valor_Comissao_Creditada` e a diferença fica à vista); **valor menor que o previsto sem outra explicação** → `creditada_parcial`; **linha sem operação correspondente** → **nova linha** de apuração com `Origem_Tipo` = `relatorio_provedor` e `Origem_Valor` = `informado_pelo_provedor` (é o caso de operação de cliente de fora do ERP); **operação prevista sem linha no extrato** segue como `prevista` até o prazo do parâmetro `comissao_prazo_alerta_dias` e depois vira `sem_credito` com alerta (PL14). **Como o extrato chega** (arquivo por e-mail, portal ou API) **fica para quando houver contrato**: o desenho só exige que cada linha traga **operação, tipo e valor**. O extrato recebido é **guardado inteiro no GED** (motor nº 9) como prova da conferência. |
| **PL10 (fiscal)** | O meio de pagamento da **nota fiscal** (grupo de pagamento da NF-e) sai da cobrança **paga**. **Leitura minha, a conferir** nos documentos 232 e 241 antes de aplicar (Q288-10). |

**Nota da revisão 83 (documento 322; D-N886 e D-N887):** as regras acima **PL2, PL5, PL8, PL10, PL14, PL15, PL16 e PL17** são **do emissor**, e a parte de decisão da **PL4, PL6, PL7 e PL18** também: viraram **PE1** (Venda, arquivo 05, anexo 17), **PE2 e PE3** (Contas a Receber, arquivo 08, anexo 20) e **PE4** (anexo 20 deste arquivo). O motor **continua com PL1, PL3, PL9, PL11, PL12 e PL13** e com a parte de canal da PL4, PL6, PL7 e PL18. O texto acima descreve o que o motor **faz com a decisão do emissor**.

**Nota da revisão 87 (documento 330; D-N901):** os plug-ins obrigam regras que são **do dono**: **PE5 a PE10** (anexo, seção 21, e nos arquivos 05 e 08). A PE5 abre a **exceção da cobrança de teste** da PL13; a PE7 completa a PL12; a PE6 completa a PL6.

17.2. Entidades (documento 288, seção 4.3)

Cad_Pgto_Loja_Canal

Seção 17.2. **O canal de pagamento de loja** da empresa; segue o molde de `Cad_Conta_Bancaria_Canal`. **Cada API do provedor é um canal** (o PicPay tem quatro; a Celcoin tem cobrança com boleto e Pix e cobrança no cartão). A Celcoin já é canal do motor bancário: `ID_Conta_Bancaria_Canal` **aponta o mesmo canal**, para **não duplicar segredo** (Q288-13).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pgto_Loja_Canal** | *identificador* | --- |
| **ID_Pgto_Loja_Canal_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Pgto_Loja_Canal_Versao). ID_Pgto_Loja_Canal é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Empresa** | *referência (Cad_Empresa) --- identidade* | A empresa que recebe. |
| **ID_Provedor** | *referência (Cad_Classe_Sistema, domínio = provedor_pagamento_loja) --- identidade* | Define o plug-in: `picpay` ou `celcoin`. Domínio aberto e provisório. |
| **Produto** | *enumeração {pix, checkout, link_pagamento, carteira, boleto_pix, cartao_avulso} --- identidade* | A API do provedor que este canal usa. |
| **ID_Conta_Bancaria_Canal** | *referência (Cad_Conta_Bancaria_Canal), opcional* | O canal do motor bancário que serve de credencial (a Celcoin). |
| **Ambiente** | *enumeração {homologacao, sandbox, producao} --- identidade* | O ambiente. **A Carteira do PicPay não tem sandbox**: o teste é em produção, com o usuário ciente e valor mínimo estornado em seguida (PL13). |
| **Client_Id** | *texto (100)* | Identificador público da aplicação. |
| **ID_Segredo_Client** | *referência (Cad_Cofre_Segredo)* | O segredo do cliente (OAuth), **cifrado** no cofre (tipo `client_secret`). |
| **ID_Segredo_Callback** | *referência (Cad_Cofre_Segredo)* | O token do aviso de pagamento (exibido uma vez), **cifrado** no cofre (tipo `segredo_callback`). |
| **ID_Segredo_Vendedor** | *referência (Cad_Cofre_Segredo), opcional* | O `x-seller-token` da Carteira, **cifrado** no cofre. |
| **Url_Base_Api** | *texto, opcional* | Endereço base da API. |
| **Url_Token_Autenticacao** | *texto, opcional* | Endereço de quem emite o token. |
| **Url_Webhook_Erp** | *texto, opcional* | O endereço do aviso, **sem parâmetros** (regra do PicPay). |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria), opcional* | A conta onde o repasse cai. |
| **Expiracao_Minutos** | *inteiro* | A validade da cobrança; o padrão é o parâmetro `pgto_loja_expiracao_minutos` (10). **Revisão 87 (documento 330; D-N901; PE6):** é o **padrão**, definido por **Vendas** e **usado sempre na venda online**; cada produto (canal) tem o seu (o boleto precisa de padrão próprio, não os 10 minutos do Pix). Na venda com vendedor ele pode informar outra validade; o plug-in recusa o que passar do limite do provedor. |
| **Situacao** | *enumeração {ativo, suspenso, encerrado}* | Situação do canal. |
| **Data_Expiracao_Credencial** | *data, opcional* | Alimenta o aviso de vencimento (parâmetro do documento 285). A credencial gira sem parar a loja (PL9). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Pgto_Loja_Canal.*

Cad_Pgto_Loja_Taxa

Seção 17.2. **Taxa e comissão por tipo de operação**, com prazo de repasse, **parâmetro e não código** (D-N752). **Os valores são do contrato de cada empresa com cada provedor** (Q288-15: não existe padrão): **o ERP não traz valor inicial**, a carga é vazia e o usuário cadastra o contrato dele, com `Situacao_Valor` `provisorio` até conferir. Na Celcoin a comissão fica numa linha de `Natureza` = `comissao_recebida`, uma por tipo de operação.

*Vigência: sim.*

*Único: (ID_Pgto_Loja_Canal, ID_Tipo_Operacao, Natureza, Parcelas_Maximas, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pgto_Loja_Taxa** | *identificador* | --- |
| **ID_Pgto_Loja_Canal** | *referência (Cad_Pgto_Loja_Canal)* | O canal. |
| **ID_Tipo_Operacao** | *referência (Cad_Classe_Sistema, domínio = tipo_operacao_provedor)* | O tipo de operação. Domínio aberto; valores iniciais `pix_cobranca`, `boleto_pix`, `cartao_credito`, `cartao_debito`, `carteira`, `pagamento_conta` e `recarga`. |
| **Natureza** | *enumeração {taxa_cobrada, comissao_recebida}* | Se a linha é taxa que o provedor cobra ou comissão que ele paga. |
| **Percentual_Taxa** | *número (15,8), opcional* | O percentual. **Percentual, valor fixo ou os dois** (Q288-12); vale para as duas naturezas. |
| **Valor_Fixo_Taxa** | *número (19,4), opcional* | O valor fixo por operação. |
| **Prazo_Repasse_Dias** | *inteiro* | O prazo do repasse, em dias; é o que calcula `Data_Repasse_Prevista`. |
| **Parcelas_Maximas** | *inteiro, opcional* | O máximo de parcelas, no cartão. |
| **Situacao_Valor** | *enumeração {provisorio, confirmado}* | `provisorio` até o usuário conferir o contrato. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Pgto_Loja_Taxa.*

Cad_Comissao_Titularidade

Seção 17.2. **De quem é a comissão**, por **regra**, **nunca fixo no código** (D-N752; Q288-17). A comissão pode ficar com a Mlegate **ou** com o cliente, e a regra diz, **para cada cliente, tipo de operação e canal**, quem fica com ela. **Precedência:** vence a regra **mais específica**: o cliente pesa mais, depois o tipo de operação, depois o canal; duas regras com a mesma combinação **não podem ter vigências que se cruzam**. **Sem nenhuma regra** vale o parâmetro `comissao_titular_padrao` (valor inicial `empresa`, provisório), que é a **regra de reserva**, não uma trava.

*Vigência: sim.*

*Único: (ID_Empresa, ID_Empresa_Origem, ID_Pgto_Loja_Canal, ID_Tipo_Operacao, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Comissao_Titularidade** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa que apura (a Mlegate, em regra). |
| **ID_Empresa_Origem** | *referência (Cad_Empresa), opcional* | O **cliente** a que a regra se aplica; **vazio = vale para todos**. |
| **ID_Pgto_Loja_Canal** | *referência (Cad_Pgto_Loja_Canal), opcional* | O canal; vazio = todos os canais. |
| **ID_Tipo_Operacao** | *referência (Cad_Classe_Sistema, domínio = tipo_operacao_provedor), opcional* | O tipo de operação (o mesmo domínio da taxa); vazio = todos. |
| **Titular** | *enumeração {empresa, cliente, dividida}* | **Quem fica com a comissão.** |
| **Percentual_Parte_Cliente** | *número (5,2), opcional* | De 0 a 100; **obrigatório quando `dividida`**; vale 100 quando `cliente` e 0 quando `empresa`. |
| **Credito_Cai_Em** | *enumeração {empresa, cliente}, opcional* | **Em que conta o provedor credita**; só vale com `Titular` = `cliente` (nos outros casos o crédito cai na Mlegate). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Comissao_Titularidade.*

Mov_Comissao_Parceria

Seção 17.2. **A apuração da comissão**, uma linha por operação que gera comissão. Serve aos três caminhos de Alberto: a **loja** do cliente do ERP, o **pagamento de contas e a recarga** feitos pela Celcoin e as **operações financeiras dos clientes de BPO** (PL15). A comissão **prevista é controle, não lançamento**: a **receita** (a parte da Mlegate) só é reconhecida **quando o crédito chega** (PL14). **Cada linha do extrato de comissão** da Celcoin é conferida com a operação (PL18). `Valor_Comissao` da cobrança passa a ser **calculado** a partir desta entidade.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Comissao_Parceria** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa que **apura** a comissão (a Mlegate, em regra); **de quem é** a comissão diz o `Titular_Aplicado`. |
| **ID_Empresa_Origem** | *referência (Cad_Empresa), opcional* | A empresa **cliente** que gerou a operação; vazio quando a operação veio de cliente de fora, por importação do relatório do provedor. |
| **ID_Pgto_Loja_Canal** | *referência (Cad_Pgto_Loja_Canal)* | O canal (provedor e conta). |
| **Origem_Tipo** | *enumeração {cobranca_loja, mensagem_banco, pagamento_conta, recarga, relatorio_provedor, outro}* | De onde veio a operação: a cobrança (`Mov_Pgto_Loja_Cobranca`), a mensagem do banco (`Mov_Banco_Mensagem`, do motor bancário) ou o item importado do extrato. |
| **ID_Origem** | *referência genérica, opcional* | O registro de origem, conforme `Origem_Tipo`. |
| **ID_Tipo_Operacao** | *referência (Cad_Classe_Sistema, domínio = tipo_operacao_provedor)* | O tipo de operação (o mesmo domínio da taxa). |
| **Competencia** | *competência* | O mês de apuração. |
| **Data_Operacao** | *data* | Quando a operação aconteceu. |
| **Valor_Base** | *número (19,4)* | O valor da operação. |
| **Percentual_Aplicado** | *número (15,8), opcional* | O que valia na data da operação, **copiado da taxa vigente**: o histórico não muda se a tabela mudar. |
| **Valor_Fixo_Aplicado** | *número (19,4), opcional* | O valor fixo que valia na data da operação, copiado da taxa vigente. |
| **Valor_Comissao_Prevista** | *número (19,4)* | **Calculado**: base vezes o percentual, mais o valor fixo. |
| **Situacao** | *enumeração {prevista, creditada, creditada_parcial, divergente, sem_credito, cancelada}* | A situação da comissão. Sem crédito até o parâmetro `comissao_prazo_alerta_dias` (60) vira `sem_credito`, com alerta. **Revisão 83 (documento 322):** classificar a linha do extrato e lançar a comissão é da **Tesouraria** (PE4); o motor só lê o extrato do provedor. |
| **Valor_Comissao_Creditada** | *número (19,4), opcional* | O que **entrou de fato**. |
| **Data_Credito** | *data, opcional* | Quando entrou; **a data não tem prazo conhecido** (Q288-12). |
| **Origem_Valor** | *enumeração {tabela_do_contrato, informado_pelo_provedor}* | Se a previsão veio da tabela cadastrada ou do próprio extrato da Celcoin. |
| **ID_Operacao_Externo** | *texto (80), opcional* | O identificador da operação **no extrato do provedor**: é o que liga a linha do extrato à operação (PL18). |
| **Titular_Aplicado** | *enumeração {empresa, cliente, dividida}* | **Copiado de `Cad_Comissao_Titularidade` na data da operação** (PL17); o histórico não muda se a regra mudar. |
| **Credito_Cai_Em_Aplicado** | *enumeração {empresa, cliente}* | A conta em que o crédito cai (copiada da regra). |
| **Percentual_Parte_Cliente_Aplicado** | *número (5,2), opcional* | A parte do cliente na data da operação (copiada da regra). |
| **Valor_Parte_Cliente** | *número (19,4), opcional* | **Calculado:** a parte do cliente, sobre o valor creditado quando houver e sobre o previsto antes disso. **A parte da Mlegate é a diferença** e não é guardada. |
| **ID_Titulo_Repasse_Cliente** | *referência (Mov_Titulo), opcional* | O **título a pagar** gerado para o cliente quando o crédito cai na conta da Mlegate (PL17); segue a régua de aprovação do Contas a pagar. Revisão 83: gerar o título é do **Contas a Pagar** (PE4). |

*Revisão 72 --- entidade nova: Mov_Comissao_Parceria.*

Mov_Pgto_Loja_Cobranca

Seção 17.2. **A cobrança de loja.** Nasce de um **pedido de venda confirmado** (ou de um título) e o pedido dá **valor, pagador e origem** (PL2). **Cartão nunca entra no ERP** (PL1). **`paga` = o provedor confirmou; `repassada` = o dinheiro chegou** (PL5): o título só baixa no repasse, e a taxa entra como despesa nesse momento. Pedir de novo a mesma cobrança devolve a existente (PL3).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pgto_Loja_Cobranca** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa que recebe. |
| **ID_Pgto_Loja_Canal** | *referência (Cad_Pgto_Loja_Canal)* | O canal. |
| **Origem_Tipo** | *enumeração {pedido_venda, titulo, outro}* | De onde nasceu a cobrança. **Revisão 87 (documento 330; D-N901; PE5):** `outro` é a **cobrança de teste de ativação** do canal, por ato da Tesouraria, sem pedido e sem título. |
| **ID_Origem** | *referência genérica, opcional* | O registro de origem, conforme `Origem_Tipo`. |
| **ID_Pedido_Venda** | *referência (Mov_Pedido_Venda), opcional* | O pedido de venda. |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | O título. |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O pagador. |
| **Meio** | *enumeração {pix, cartao_credito, cartao_debito, carteira, boleto_pix}* | O meio de pagamento. |
| **Valor_Cobranca** | *número (19,4)* | O valor cobrado. |
| **Chave_Idempotencia** | *texto (80) --- identidade* | **Única. É o identificador do lojista** que vai ao provedor (PicPay `merchantChargeId` ou `referenceId`, Celcoin `ClientCode`); o ERP cria a chave, já que o PicPay não documenta idempotência (PL3). |
| **ID_Cobranca_Externo** | *texto (100), opcional* | O identificador da cobrança no provedor. |
| **Situacao** | *enumeração {criada, aguardando_pagamento, paga, repassada, expirada, cancelada, estornada_parcial, estornada, falhou, contestada}* | `paga` = o provedor confirmou; `repassada` = o dinheiro chegou e baixa o título (PL5). Cobrança expirada não recebe pagamento; o tardio vira análise (PL6). **Revisão 83 (documento 322):** que `paga` **não baixa** o título e que o **repasse** baixa é regra do **Contas a Receber** (PE2, arquivo 08, anexo 20); o motor só guarda a situação. **Revisão 87 (documento 330; D-N901; PE10):** `contestada` é a **contestação do cliente** (chargeback): **não reverte a baixa sozinha**; abre análise de uma pessoa no Contas a Receber e entra nas pendências da Tesouraria. **PE5:** cobrança de canal `sandbox` ou `homologacao` nunca baixa título nem lança. |
| **Situacao_Provedor** | *texto (60), opcional* | O texto que o provedor devolveu. |
| **Data_Criacao** | *data/hora* | Quando a cobrança foi criada. |
| **Data_Expiracao** | *data/hora* | Quando a cobrança expira. **Revisão 87 (documento 330; D-N901; PE6):** informada pela Venda (venda com vendedor) ou calculada pelo **padrão** do canal (venda online, sempre). |
| **Data_Pagamento** | *data/hora, opcional* | Quando o provedor confirmou o pagamento. |
| **Valor_Pago** | *número (19,4), opcional* | O que o provedor informou como pago. |
| **Valor_Taxa** | *número (19,4), opcional* | A taxa informada pelo provedor. **Revisão 87 (documento 330; D-N901; PE9):** é a taxa **que o provedor reteve**, e é a lançada; a Tesouraria compara com a da `Cad_Pgto_Loja_Taxa` vigente e a diferença vira pendência, sem bloquear a baixa. |
| **Valor_Liquido** | *número (19,4), opcional* | O líquido informado pelo provedor. |
| **Valor_Estornado** | *número (19,4), opcional* | O acumulado estornado (o aviso do PicPay traz `refundedAmount`); a soma dos estornos não passa do valor pago (PL7). Revisão 83: o limite e a régua do estorno são do **Contas a Receber** (PE3); o que o provedor aceita (parcial, prazo, saldo) fica no plug-in. |
| **Valor_Comissao** | *número (19,4), opcional* | A comissão recebida (Celcoin; Q288-12): **campo calculado** a partir de `Mov_Comissao_Parceria`. |
| **End_To_End_Id** | *texto (60), opcional* | O código do Pix (`endToEndId`): é a **chave para conferir o repasse** no extrato do banco (PL8). |
| **Pix_Copia_Cola** | *texto longo, opcional* | **Devolvido pelo provedor, nunca recalculado.** |
| **Url_Pagamento** | *texto, opcional* | **Devolvida pelo provedor, nunca recalculada.** |
| **ID_Titulo_Baixa** | *referência (Mov_Titulo_Baixa), opcional* | A baixa feita no título, **no repasse** (PL5). Revisão 83: quem baixa é o **Contas a Receber** (PE2). |
| **Data_Repasse_Prevista** | *data, opcional* | A prevista, pela taxa vigente (PL8); a cobrança `paga` há mais tempo que o prazo e sem repasse entra na lista de pendências da Tesouraria. |
| **Data_Repasse** | *data, opcional* | A real. |

*Revisão 72 --- entidade nova: Mov_Pgto_Loja_Cobranca.*

Mov_Pgto_Loja_Evento

Seção 17.2. **Cada aviso e cada consulta** ligado à cobrança. **Imutável, com trilha `nenhum`.** O pagamento vale por **aviso (com o token do cofre conferido) ou por consulta**; nunca se baixa título só pelo que a loja diz (PL4), e o aviso é processado **uma vez por identificador de evento** (PL11).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pgto_Loja_Evento** | *identificador* | --- |
| **ID_Pgto_Loja_Cobranca** | *referência (Mov_Pgto_Loja_Cobranca)* | A cobrança. |
| **Tipo_Evento** | *enumeração {aviso, consulta}* | Se o evento é um aviso do provedor ou uma consulta do ERP. |
| **Situacao_Recebida** | *texto (60)* | A situação como o provedor a escreveu. |
| **Data_Evento** | *data/hora* | Quando o provedor diz que aconteceu. |
| **Data_Recebimento** | *data/hora* | Quando o ERP recebeu. |
| **Corpo_Bruto** | *texto longo* | O corpo, como chegou. |
| **Token_Valido** | *booleano* | Se o token do aviso conferiu com o do cofre. |
| **Processado** | *booleano* | Se o evento já produziu efeito na cobrança. |

*Revisão 72 --- entidade nova: Mov_Pgto_Loja_Evento.*

Mov_Pgto_Loja_Estorno

Seção 17.2. **O estorno**, total ou parcial, **só depois de paga** (PL7). Passa pela **régua de aprovação** acima de um valor (parâmetro `pgto_loja_estorno_aprovacao_valor`). **Antes do repasse** só cancela a cobrança, sem baixa a reverter; **depois do repasse** reverte a baixa do título.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pgto_Loja_Estorno** | *identificador* | --- |
| **ID_Pgto_Loja_Cobranca** | *referência (Mov_Pgto_Loja_Cobranca)* | A cobrança estornada. |
| **Valor_Estorno** | *número (19,4)* | O valor estornado. |
| **Motivo** | *texto* | O motivo do estorno. |
| **Situacao** | *enumeração {solicitado, concluido, recusado}* | A situação do estorno. |
| **ID_Estorno_Externo** | *texto (100), opcional* | O identificador do estorno no provedor. |
| **Chave_Idempotencia** | *texto (80) --- identidade* | **Única**: o estorno repetido não duplica. |
| **Data_Solicitacao** | *data/hora* | Quando foi pedido. |
| **Data_Conclusao** | *data/hora, opcional* | Quando o provedor concluiu. |
| **ID_Usuario_Solicitante** | *referência (Cad_Usuario)* | Quem pediu. |
| **Codigo_Retorno** | *texto (20), opcional* | O motivo de recusa do provedor, como prazo vencido ou limite. |
| **ID_Titulo_Baixa_Estorno** | *referência (Mov_Titulo_Baixa), opcional* | A reversão da baixa do título, quando o estorno veio depois do repasse. |
| **Valor_Taxa_Devolvida** | *número (19,4), opcional* | **Revisão 87 (documento 330; D-N901: Q330-4; PE8):** o que o provedor **devolveu de taxa** no estorno, informado pelo plug-in; **vazio = não devolveu ou não informa** (a Tesouraria confirma pelo extrato). O Contas a Receber reverte a despesa de taxa **só neste valor**. |

*Revisão 72 --- entidade nova: Mov_Pgto_Loja_Estorno.* *Revisão 87 --- campos novos: Valor_Taxa_Devolvida.*

Cad_Pgto_Loja_Retorno

Seção 17.2. **A tabela de códigos de retorno** que o provedor devolve (cartão por bandeira, Pix, devolução). **A chave é provedor, meio, código e mensagem**, porque o mesmo código repete com outra regra. **Carga provisória a partir das tabelas do provedor**, não valores digitados no código (D-N752). Cartão recusado só tenta de novo se `Permite_Nova_Tentativa` for verdadeiro (PL12).

*Vigência: sim.*

*Único: (ID_Provedor, Meio, Codigo, Mensagem, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pgto_Loja_Retorno** | *identificador* | --- |
| **ID_Provedor** | *referência (Cad_Classe_Sistema, domínio = provedor_pagamento_loja)* | O provedor. |
| **Meio** | *enumeração {pix, cartao_credito, cartao_debito, carteira, boleto_pix}* | O meio de pagamento. |
| **Codigo** | *texto (20)* | O código que o provedor devolve. |
| **Mensagem** | *texto (200)* | A mensagem que o provedor devolve. |
| **Tipo** | *enumeração {aprovado, recusado, erro, devolucao}* | O que o código quer dizer. |
| **Permite_Nova_Tentativa** | *booleano, opcional* | Se o cartão recusado com este código pode tentar de novo. **Revisão 87 (documento 330; D-N901; PE7):** diz só se o provedor **permite**; **quem decide tentar de novo e quantas vezes é a Venda** (parâmetro `pgto_loja_cartao_tentativas_max`). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 72 --- entidade nova: Cad_Pgto_Loja_Retorno.*

18\. Anexo --- Documento 302: gestão de caixa (motor nº 37), entidades novas da revisão 79

Revisão 79 do dicionário (consolidação de 09/12/2026, «consolidar» de Alberto, depois das D-N844 e D-N847: as treze perguntas do documento 302 aprovadas). O painel de caixa continua sendo **consulta** sobre dados que já existem (seção 7); a projeção tem **duas camadas** (firme e provável), **o orçado fica fora do cálculo** (Q302-1: «orçamento não entra») e **nunca se gravam** as entradas e saídas projetadas: só o **retrato diário**. A sobra sugerida é cálculo de tela, sem caixa mínimo e com decisão manual, como já estava decidido. **Não entraram:** limite de crédito e linhas de crédito bancário, desconto e antecipação de recebíveis, contrato recorrente (faturamento previsto do arquivo 12, não lido), cenários, alerta por e-mail ou mensagem e o cálculo do imposto de renda do resgate. **Respostas do contador:** a **C386** (datas da folha, do 13º, das férias e da rescisão) e a **C387** (retenção, split payment e apuração prévia) estão no documento 188; mudam datas e critérios, sem campo novo. Os **17 parâmetros** e os **três valores de enumeração** do lote contábil estão no arquivo 01, anexo 51.

18.1. Regras (CX1 a CX13)

| **Nº** | **Regra** |
|---|---|
| CX1 | **Duas camadas da projeção, orçado fora (derivadas, nunca gravadas; Q302-1 aprovada).** **Camada 1, firme:** título em aberto (grupo A) e **parcela de pedido ainda sem título** (venda e compra). **Camada 2, provável:** compromisso orçamentário aberto (grupo B) que **não** tenha parcela de pedido contada na camada 1 e, se a Q302-11 e a Q302-12 forem aprovadas, as estimativas de folha e de tributos (CX11 e CX12). **O orçado (grupo C) não entra** na projeção diária, na sobra, no aviso de saldo (CX10) nem no prazo de contratação (CX13). A faixa C do painel do arquivo 09 é decisão anterior sua e **eu não a alterei**: continua como informação ao lado, sem somar a nada. Cada camada aparece na sua faixa; **a sobra usa por padrão as camadas 1 e 2** (parâmetro `caixa_camadas_sobra`, valores `1` ou `1+2`). O orçamento só tem desembolso: **não existe previsão de venda**, então a entrada projetada é sempre **só o que já está firme** (e as previsões avulsas de entrada, CX4), o que deixa a sobra **conservadora** pelo lado das entradas. |
| CX2 | **Parcela de pedido sem título.** Entra a parcela de pedido **não cancelado** cujo `ID_Parcela_Origem` ainda **não** aparece em nenhum título. Quando o título nasce, a parcela sai (nunca as duas). Mesma regra para a parcela do pedido de compra e o compromisso: **conta-se a parcela e não o compromisso**. |
| CX3 | **Entradas sem título.** O Pix Automático agendado (`Data_Liquidacao_Prevista`) e o repasse de loja ainda não repassado (`Data_Repasse_Prevista`) entram como entrada firme **na data prevista**. A cobrança de loja paga há mais tempo que o prazo e sem repasse **fica de fora** e já aparece na lista de pendências (regra PL8 do arquivo 09). |
| CX4 | **Previsão avulsa e recorrente.** Quem projeta a folha do mês que vem, o aluguel ou um recebimento combinado registra uma **previsão avulsa** (entidade nova, seção 5). Ela expira sozinha e **não vira título**; quando o título real nasce, o usuário a encerra (a tela sugere o casamento por valor e data, nunca automático). |
| CX5 | **Data de caixa (derivada).** **A pagar:** o vencimento; se cai em dia não útil bancário, o **dia útil anterior** (conservador; o parâmetro `caixa_pagar_dia_nao_util` permite o posterior). **A receber:** o vencimento mais o prazo de compensação (`caixa_prazo_compensacao_boleto_dias_uteis`, valor inicial 1), e se cai em dia não útil, o **dia útil seguinte**. **Receber vencido:** o título vencido há **até** `caixa_receber_vencido_max_dias` (valor inicial 30) entra **na data de hoje mais a compensação**; o vencido há mais tempo **sai** da projeção; o **devedor duvidoso** sai sempre. **Ajuste pelo atraso histórico do cliente:** fica **desligado** (`caixa_ajuste_atraso_historico` = não) e, se ligado, desloca a data pelo atraso médio ponderado pelo valor dos últimos 12 meses de baixas do participante. Título de tributo já nasce com a data do motor fiscal; **não recalculo**. |
| CX6 | **Saldo inicial e divergência.** O saldo inicial de cada conta é o **saldo contábil** (soma de `Mov_Lancamento`). Se a última linha do extrato importado difere dele além dos lançamentos ainda não conciliados, a tela mostra a **divergência** e não esconde. **Conta com `Data_Encerramento` e conta marcada como saldo restrito ficam fora** do caixa livre (Q302-8). |
| CX7 | **Saldo projetado diário, menor saldo e necessidade.** Por empresa e por moeda, dia a dia até o horizonte (o que o **usuário escolhe na tela**, CX13; padrão `caixa_horizonte_dias`, valor inicial 30): saldo(d) = saldo(d−1) + entradas(d) − saídas(d). O painel mostra o **menor saldo projetado** e o **dia em que ocorre**; se for negativo, é a **necessidade de caixa** daquele dia. **Nunca** se somam empresas diferentes (o caixa de uma não está disponível para outra; mútuo entre empresas tem efeito contábil e tributário) **nem** moedas diferentes. A visão do grupo econômico é **informativa**, com cada empresa e cada moeda em linha própria. |
| CX8 | **Sobra sugerida (cálculo de tela).** Para cada aplicação cadastrada com condição vigente e `Entra_Na_Sugestao` verdadeiro: **sobra = o menor saldo projetado entre hoje e o dia da liquidez** (`Liquidez_Dias_Uteis` da aplicação, no mínimo `caixa_sobra_horizonte_minimo_dias`, valor inicial 0), descontados o valor mínimo de aplicação e a carência. **Exemplo, só para mostrar a conta (números inventados):** saldo hoje 500; saídas de 400 no dia 3 e de 250 no dia 8; entradas de 200 no dia 5 e de 300 no dia 12; saldos projetados 500, 100 (dia 3), 300 (dia 5), 50 (dia 8) e 350 (dia 12). Para uma aplicação de **liquidez diária** a sobra é **500**; com liquidez de **3 dias úteis**, **100**; com **12 dias**, **50**. O jeito ingênuo («saldo menos as saídas») daria −150 e esconderia que há 50 livres por 12 dias. **A sugestão não grava nada.** Quem decide registra o movimento (CX9); o efeito sobre o caixa aparece pelo próprio saldo. |
| CX9 | **Movimento entre contas próprias.** Aplicação, resgate e transferência passam a ter **registro próprio** (entidade nova, seção 5), que gera **um lançamento contábil** (valor de origem e valor de destino, com a diferença indo a IOF, imposto retido ou tarifa pelo evento de conta que já existe). O movimento **programado** (data futura, sem lançamento) aparece na projeção como saída da conta de origem e entrada na de destino, **sem mudar o caixa total**. A conciliação do extrato casa as **duas linhas** do extrato (saída e entrada) com o mesmo movimento. O **líquido do resgate** (imposto de renda regressivo) **não é calculado aqui**: a retenção reaproveita o evento de conta e a retenção do título, como o documento 14 registra para a Tesouraria (revisão 3); **não reli** esse tratamento nos arquivos, **a conferir** na aplicação. |
| CX10 | **Aviso de saldo insuficiente (nunca bloqueia).** Ao programar ou efetivar um pagamento que levaria a conta para saldo negativo, a tela avisa **quanto falta** e **qual aplicação resgatar**: primeiro a de menor liquidez em dias que cobre a falta no dia, depois a de menor valor mínimo de resgate. É o «sinalizar necessidade de resgate» do documento analítico, no mesmo espírito das outras travas suaves do dicionário. |
| CX11 | **Folha de pagamento, 13º, férias e rescisão (nova na versão 2).** **O que o dicionário tem:** a apuração de folha (`Mov_Rh_Folha_Apuracao`) já separa o **tipo** (mensal, 13º primeira e segunda parcela, férias, rescisão, PLR, autônomo, inativos) e o **status** (aberta, calculada, fechada, paga); o título da folha (origem `folha_pagamento`) nasce **da apuração**; o gozo de férias tem data de início e status; o 13º pode ser adiantado junto com as férias; as guias de encargo seguem a tabela de vencimentos (FGTS Digital no dia 20, DCTFWeb do 13º no dia 20 de dezembro). **O que não tem:** nenhuma data **prevista** de pagamento da folha, do 13º, da PLR ou das férias; o prazo da rescisão (10 dias, art. 477 da CLT) está só como regra de aplicação. **Consequência:** a saída de pessoal e dos encargos fica **invisível** para a projeção até o título existir (**não confirmei em que status da apuração ele nasce**), e o **13º** (30/11 e 20/12) aparece como um buraco de caixa **de surpresa**. A provisão contábil mensal de férias e 13º é **competência, não caixa**: **não entra** na projeção. **Proposta, sem entidade nova:** (a) **apuração já calculada e ainda sem título** entra na camada 1 com o valor líquido calculado, na data de pagamento da regra abaixo; (b) **para o que ainda não foi apurado**, a projeção estima na camada 2 (`caixa_folha_estimativa`, valor inicial `ultimo_fechado`): a **mensal** pelo líquido da última mensal fechada da filial; os **encargos** pelo valor da última competência fechada, na data da tabela de vencimentos; o **13º**, **50% do bruto de salário fixo** da última mensal fechada em cada parcela, **sem descontos** (a segunda parcela real é menor: a estimativa **superestima a saída**, o lado conservador); (c) **as datas** vêm de parâmetros: mensal no **quinto dia útil do mês seguinte** (`caixa_folha_dia_util_pagamento`, a empresa pode pagar antes), 13º primeira parcela em **30/11** e segunda em **20/12** (`caixa_folha_13_primeira_data`, `caixa_folha_13_segunda_data`, antecipando para o dia útil anterior), **férias confirmadas** dois dias antes do início do gozo (`caixa_folha_ferias_dias_antes`) e **rescisão** dez dias corridos depois da data de desligamento já registrada; (d) a **previsão avulsa** (CX4) continua para o que a regra não sabe (admissões e desligamentos futuros, PLR, bônus). **As datas legais acima escrevi de memória** (CLT arts. 145, 459 e 477, Lei 4.749/1965); **devem ser confirmadas com o contador** antes de valerem, e são parâmetros, não texto fixo. |
| CX12 | **Impostos incidentes sobre vendas (nova na versão 3).** **(a) Saída do tributo da venda.** O imposto da venda do mês vence no mês seguinte (ICMS pela obrigação da UF, ISS no dia 10 pela regra de vencimento, DAS e FGTS no dia 20, IPI e federais pela tabela de vencimentos) e **só aparece como título depois da apuração**. A projeção passa a ler, **por tributo e por filial**: **(1)** obrigação a recolher, guia de ISS, DAS ou parcela de parcelamento **já apurados** (com valor e vencimento, mesmo sem título): **camada 1**; **(2)** apuração do ICMS e dos demais em status `calculada`: **camada 1**, no vencimento da obrigação; **(3)** **o que ainda não foi apurado:** **camada 2**, por **apuração prévia** (`caixa_tributo_estimativa` = `apuracao_previa`): o mesmo cálculo da apuração, rodado sobre os documentos fiscais já emitidos e recebidos da competência aberta, **líquido de créditos** (nos regimes não cumulativos o imposto a pagar é débitos menos créditos, e **não** o imposto das vendas); se o cálculo não estiver disponível, `ultimo_fechado` (o valor do mesmo tributo no último mês fechado). No Simples, a estimativa parte da receita mensal já registrada. As datas seguem a tabela de vencimentos, que já antecipa ou prorroga; **não recalculo**. **O motor de transição (calendário e fase) decide quais tributos existem em cada data**; eu não fixo PIS, Cofins, CBS, IBS nem Imposto Seletivo no desenho. **(b) Entrada líquida.** O título a receber é **bruto**; a baixa mostra que o valor liquidado é o valor baixado mais o tributo segregado no split mais as retenções (arquivo 08, `Valor_Tributo_Split`). Para a projeção, a entrada esperada de uma venda é: **título menos o IBS e a CBS da nota, na proporção da parcela, quando a liquidação for por Pix, boleto, TED ou TEF e o split estiver em vigor pelo calendário** (`caixa_split_estimar`; cartão e voucher ficam de fora, como no Ato Conjunto citado no arquivo 08); e **menos a retenção que o cliente fará**, estimada pela tabela de percentuais de retenção federal **só para cliente que retém** (órgão público e os casos que a tabela conhece; `caixa_retencao_cliente_estimar`). **(c) Sem dupla contagem.** O IBS e a CBS **segregados no split não saem de novo** pela apuração prévia: o que o operador recolhe **não passa pelo caixa**, então a apuração prévia desconta o valor estimado do split; a retenção do cliente é **crédito** compensável (`Considerada_Antecipacao`), que reduz o imposto a pagar adiante e **também** é abatida da apuração prévia. **(d) Devoluções e cancelamentos** reduzem o imposto na própria apuração prévia (o cálculo usa os documentos vigentes). **(e)** O **parcelamento tributário** já tem parcelas futuras com vencimento e valor: entram **todas** na camada 1, sem esperar o título. |
| CX13 | **Horizonte escolhido pelo usuário, saldo dia a dia e prazo de contratação de crédito (nova na versão 4; sua exigência).** **(a) O horizonte é do usuário.** A tela de caixa tem o campo «**dias à frente**» (X): o usuário digita quantos dias quer analisar; o padrão é `caixa_horizonte_dias` (valor inicial 30) e o teto é `caixa_horizonte_max_dias` (valor inicial 180, meu), porque quanto mais longe, mais a projeção só enxerga saída (CX1: não há previsão de venda) e mais conservadora ela fica. Mudou o X, a tela recalcula; **nada é gravado**. A **sobra** (CX8) continua usando o horizonte da liquidez da aplicação, **independentemente do X**. **(b) Dia a dia.** Para cada dia de hoje até hoje mais X, por empresa e por moeda (CX7): saldo inicial, entradas firmes, entradas prováveis, saídas firmes, saídas prováveis e saldo final; o dia de menor saldo e os dias de saldo negativo ficam destacados. Dia sem movimento **aparece** (saldo repetido), inclusive fim de semana e feriado bancário (as datas já foram deslocadas pela CX5). A consulta sabe a origem de cada linha (título, parcela, previsão avulsa), então o detalhe do dia é possível; o desenho da tela é construção. **(c) Folga para contratar crédito.** A projeção acha o **primeiro dia em que o saldo projetado fica negativo** (D) e dele subtrai o **prazo de contratação** (`caixa_prazo_contratacao_credito_dias_uteis`, valor inicial **10 dias úteis bancários**, meu e provisório; um valor por empresa): o **dia limite para decidir** é D menos o prazo, contado em dias úteis. Há **dois avisos separados**, um **só com o firme** (camada 1) e outro com **firme mais provável** (camadas 1 e 2), porque os dias podem diferir. O texto: «saldo fica negativo em D (necessidade de V); prazo para contratar crédito até L, faltam N dias úteis»; se L **já passou**: «**prazo estourado** há N dias úteis»; a tela sugere então resgatar aplicação de liquidez curta ou renegociar a saída (decisão sempre manual, como em CX8 e CX10). **(d) O mesmo raciocínio vale para o resgate:** o dia limite de cada aplicação é D menos a sua `Liquidez_Dias_Uteis`; a tela lista as aplicações com o dia limite de cada uma, da maior folga para a menor. **(e) Horizonte curto demais.** Se o X for **menor ou igual** ao prazo de contratação, a tela **avisa** que, com esse horizonte, um saldo negativo só apareceria quando já não houvesse folga para contratar; o mesmo vale se o X for menor que a maior liquidez em dias úteis das aplicações. **(f) O crédito previsto entra na projeção** como **previsão avulsa** (CX4): uma entrada na data esperada de liberação e as parcelas como saídas; quando o contrato for registrado, as parcelas passam a ser título (a origem empréstimo existe em `Mov_Titulo.Origem_Tipo`). A tela mostra o saldo **antes e depois** do crédito. O **limite de crédito pré-aprovado** continua fora (seção 4). **(g) O retrato (Q302-9)** guarda sempre o horizonte **padrão**, não o que o usuário escolheu na tela, para os retratos serem comparáveis entre os dias. **(h) A escolha do X** é de tela; lembrar o último valor do usuário é preferência de usuário e **não verifiquei** onde o dicionário a guarda; não crio entidade para isso. **Alerta por e-mail ou por mensagem** não está desenhado (construção). **Nenhuma entidade nova e nenhum campo novo:** é consulta sobre o que já existe, mais dois parâmetros. |

18.2. Entidades novas

Cad_Conta_Aplicacao_Condicao

Seção 18.2. **A condição de uma conta de aplicação**: o que o sistema precisa saber para sugerir a sobra e para sinalizar o resgate. Hoje só existe a conta contábil do tipo Aplicação e o rendimento lançado por evento de conta; faltava a **liquidez**, o vencimento e a carência (CX8, CX10 e CX13). A sugestão é **cálculo de tela**, sem caixa mínimo e com decisão sempre manual.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Conta_Aplicacao_Condicao** | *identificador* | --- |
| **ID_Conta_Aplicacao_Condicao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Conta_Aplicacao_Condicao_Versao). ID_Conta_Aplicacao_Condicao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Conta_Contabil** | *referência (Cad_Conta_Contabil) --- identidade* | A conta contábil do tipo Aplicação. |
| **Liquidez_Dias_Uteis** | *inteiro* | Em quantos dias úteis o dinheiro volta ao caixa; 0 é liquidez diária. |
| **Data_Vencimento_Titulo** | *data, opcional* | O vencimento do título, quando existe. |
| **Data_Fim_Carencia** | *data, opcional* | Até quando o resgate não é permitido. |
| **Indexador** | *enumeração {cdi, selic, ipca, prefixado, outro}* | O indexador da aplicação. |
| **Percentual_Indexador** | *número, opcional* | Por exemplo 100 (% do CDI). |
| **Taxa_Prefixada_Ano** | *número, opcional* | A taxa ao ano, quando prefixada. |
| **Valor_Minimo_Aplicacao** | *número (19,4), opcional* | O menor valor aceito para aplicar. |
| **Valor_Minimo_Resgate** | *número (19,4), opcional* | O menor valor aceito para resgatar. |
| **Hora_Corte_Resgate** | *código (5), opcional* | No formato `HH:MM`. A hora de corte do pedido de resgate no dia. |
| **Entra_Na_Sugestao** | *booleano* | Se a aplicação entra na sobra sugerida e no aviso de resgate. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 79 --- entidade nova: Cad_Conta_Aplicacao_Condicao.*

Mov_Caixa_Movimento_Proprio

Seção 18.2. **Aplicação, resgate ou transferência entre contas da mesma empresa.** Gera **um lançamento contábil** (valor de origem e valor de destino; a diferença é tarifa, IOF ou imposto e vai pelo evento de conta que já existe, CX9). O movimento **programado** (data futura, sem lançamento) aparece na projeção como saída da conta de origem e entrada na de destino, **sem mudar o caixa total**. Não troca o lançamento manual que a conciliação já aceita: dá a ele um registro próprio.

*Vigência: não --- registra um evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Movimento_Proprio** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa. Origem e destino são **da mesma empresa** (CX7: o caixa de uma empresa não é de outra). |
| **Tipo** | *enumeração {aplicacao, resgate, transferencia}* | O tipo do movimento. |
| **ID_Conta_Origem** | *referência (Cad_Conta_Bancaria)* | A conta de onde sai. |
| **ID_Conta_Destino** | *referência (Cad_Conta_Bancaria)* | A conta para onde vai. |
| **Data_Movimento** | *data* | A data do movimento; futura quando programado. |
| **Valor_Origem** | *número (19,4)* | O valor que sai da origem. |
| **Valor_Destino** | *número (19,4)* | O valor que entra no destino; a diferença é tarifa, IOF ou imposto e precisa de evento de conta. |
| **ID_Lote_Lancamento** | *referência (Mov_Lote_Lancamento), opcional* | O lançamento gerado; vazio até efetivar. Origem do lote: `caixa_aplicacao`, `caixa_resgate` ou `caixa_transferencia`. |
| **Situacao** | *enumeração {ativo, cancelado}* | O cancelamento é evento, não apagamento. |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem registrou. |
| **Data_Hora_Registro** | *data/hora* | Quando foi registrado. |
| **Observacao** | *texto, opcional* | --- |

*Revisão 79 --- entidade nova: Mov_Caixa_Movimento_Proprio.*

Cad_Caixa_Previsao_Avulsa

Seção 18.2. **Entrada ou saída prevista sem documento**: a folha estimada de um mês que ainda não foi apurado, o aluguel, um recebimento combinado, um empréstimo previsto (CX13). Expira sozinha e **não vira título**; quando o título real nasce, o usuário a encerra (a tela sugere o casamento por valor e data, nunca automático, CX4).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Previsao_Avulsa** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa. |
| **Sentido** | *enumeração {entrada, saida}* | Entrada ou saída de caixa. |
| **Descricao** | *texto* | O que é. |
| **Valor** | *número (19,4)* | O valor previsto. |
| **ID_Moeda** | *referência (Cad_Moeda)* | A moeda. |
| **ID_Conta_Bancaria** | *referência (Cad_Conta_Bancaria), opcional* | A conta, quando se sabe. |
| **ID_Participante** | *referência (Cad_Participante), opcional* | O participante, quando se sabe. |
| **Data_Prevista** | *data* | A data prevista; na recorrência, a primeira. |
| **Recorrencia** | *enumeração {semanal, quinzenal, mensal, anual}, opcional* | Vazio = data única. |
| **Data_Final_Recorrencia** | *data, opcional* | O fim da recorrência. |
| **Data_Encerramento** | *data, opcional* | Quando foi encerrada (o título real nasceu ou a previsão caiu). |
| **Motivo_Encerramento** | *texto, opcional* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem criou. |

*Revisão 79 --- entidade nova: Cad_Caixa_Previsao_Avulsa.*

Mov_Caixa_Projecao_Retrato

Seção 18.2. **O retrato diário da projeção** (camadas 1 e 2), para medir depois se a projeção acertou e quanto dinheiro ficou parado. Como a projeção é derivada, sem o retrato não dá para reconstruir o que se projetou no passado (o vencimento do título muda). Uma linha por empresa, moeda, dia do retrato e dia projetado, **sempre no horizonte padrão** (`caixa_horizonte_dias`), e não no que o usuário escolheu na tela (CX13). **Única por empresa, moeda, data do retrato e data projetada.**

*Vigência: não --- registra um evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Retrato** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa. |
| **ID_Moeda** | *referência (Cad_Moeda)* | A moeda. Nunca se somam moedas diferentes (CX7). |
| **Data_Retrato** | *data* | O dia em que o retrato foi tirado. |
| **Data_Projetada** | *data* | O dia projetado. |
| **Entradas_Firmes** | *número (19,4)* | Entradas da camada 1 naquele dia. |
| **Saidas_Firmes** | *número (19,4)* | Saídas da camada 1 naquele dia. |
| **Entradas_Provaveis** | *número (19,4)* | Entradas da camada 2 naquele dia. |
| **Saidas_Provaveis** | *número (19,4)* | Saídas da camada 2 naquele dia. |
| **Saldo_Projetado** | *número (19,4)* | O saldo projetado no fim do dia. |
| **Menor_Saldo_Horizonte** | *número (19,4), opcional* | O menor saldo do horizonte; **só na linha do dia 0**. |

*Revisão 79 --- entidade nova: Mov_Caixa_Projecao_Retrato.*

18.3. Campo novo e valor de enumeração em entidades que existem

| **Entidade** | **Mudança** | **O que é** |
|---|---|---|
| `Cad_Conta_Bancaria` | campo `Eh_Saldo_Restrito` | Booleano, opcional; conta vinculada, bloqueada ou de terceiros fica fora do caixa livre |
| `Mov_Conciliacao_Bancaria.Origem_Tipo` | valor `mov_caixa_movimento_proprio` | A conciliação casa as duas linhas do extrato com o mesmo movimento |

*Revisão 79 --- campo novo: `Cad_Conta_Bancaria` (+Eh_Saldo_Restrito); valores de enumeração novos: `Mov_Conciliacao_Bancaria.Origem_Tipo` (+mov_caixa_movimento_proprio).*

19\. Anexo --- Documento 320: as regras da Cobrança que estavam no motor bancário (revisão 82)

Revisão 82 do dicionário (consolidação de 18/12/2026, depois das D-N882 e D-N883). **Nenhuma entidade e nenhum campo novo.** O motor de envio bancário (documento 250, motor nº 35) **continua com 152 das 174 regras** (leiaute, campo, autenticação, webhook, certificado, horário e prazo **do banco**, tradução de código); as **22** que tinham decisão de negócio ou legal passam aos emissores: **BE1, BE2 e BE5** no arquivo 08 (seção 19), **BE3, BE4 e BE6** aqui e **BE7** no arquivo 11 (seção 38).

19.1. Regras da Cobrança (BE3, BE4 e BE6)

| **Nº** | **Emissor** | **Regra** | **Vem de** |
|---|---|---|---|
| **BE3** | Contas a Receber e Cobrança | **Só cobrar** Pix Automático com a autorização **aprovada**; **escolhe** a política de nova tentativa; **não insiste** por 30 dias depois de rejeição | R17, R30, R34, R79 a R82, R130 |
| **BE4** | Cobrança | **Boleto de proposta só com consentimento** do pagador; protesto e negativação **só por decisão da régua** (o prazo de 3 dias úteis é do banco e fica no driver) | R77, R42 |
| **BE6** | Cobrança | O boleto vai ao cliente por **pedido ao motor de e-mail ou de WhatsApp**, com a **base do envio** da Cobrança (`pedido_do_titular` ou execução do contrato; **leitura minha, base legal ao jurídico**, Fase 8). O motor bancário **só gera e guarda o PDF** | R123 |

**Ficam no driver (leitura minha, a confirmar):** as janelas do Banco Central do Pix Automático (2 a 10 dias, 00h às 08h, 22h do dia anterior), o prazo de 3 dias úteis do protesto, o texto «BOLETO DE PROPOSTA» do leiaute da Caixa, o nosso número (R25) e os códigos de cheque de cada banco. **A base legal do envio do boleto (BE6) vai ao jurídico** (arquivo 21, junto com a dos e-mails do documento 317). **Risco que o desenho assume:** o motor **não barra mais** cobrança sem autorização aprovada; **se a Cobrança esquecer a regra, a cobrança sai**.

*Revisão 82 --- regras novas BE3, BE4 e BE6 (sem entidade e sem campo); campos alterados (só texto): ID_Documento_Boleto_Pdf e Valor_Atualizado_Banco.*

20\. Anexo --- Documento 322: as regras da Tesouraria e do Contas a Pagar para o pagamento de loja (revisão 83)

Revisão 83 do dicionário (consolidação de 18/12/2026, depois das D-N885 e D-N886). **Nenhuma entidade e nenhum campo novo.** As regras PE1 a PE4 saem do desenho do motor de pagamento de loja (nº 63, documento 288, seção 4.4, regras PL1 a PL18). **Ficam no motor** PL1, PL3, PL9, PL11, PL12 e PL13 e a parte de canal da PL4, PL6, PL7 e PL18 (aviso, consulta, expiração, o que o provedor aceita no estorno, leitura do extrato).

20.1. Regra (PE4)

| **Nº** | **Emissor** | **Regra** | **Vem de** |
|---|---|---|---|
| **PE4** | Tesouraria e Contas a Pagar | **Conferir o repasse** contra o extrato e listar a cobrança paga sem repasse; **comissão** reconhecida só no crédito (caixa), titularidade por vigência, título a pagar ao cliente quando a parte é dele, extrato lido linha a linha; **incentivar o uso é decisão comercial** | PL8, PL14 a PL18 |

**Não achei** esta regra escrita neste módulo antes da revisão: estava nas PL8 e PL14 a PL18 do documento 288. **Risco que o desenho assume:** o motor **não barra mais** o reconhecimento da comissão nem confere o repasse sozinho; **se a Tesouraria esquecer a regra, a comissão é lançada antes do crédito**.

*Revisão 83 --- regra nova PE4 (sem entidade e sem campo); campos alterados (só texto): Situacao e ID_Titulo_Baixa e Valor_Estornado (Mov_Pgto_Loja_Cobranca), Situacao (Mov_Comissao_Parceria) e ID_Titulo_Repasse_Cliente.*

21\. Anexo --- Documento 330: as regras do pagamento de loja que os plug-ins pediam ao dono (revisão 87)

Revisão 87 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N899 a D-N901; documento 330). **Nenhuma entidade nova; 1 campo novo; 1 valor de enumeração novo; 1 parâmetro novo** (`pgto_loja_cartao_tentativas_max`, arquivo 01, anexo 59). O que os plug-ins fazem com o provedor **continua no canal**; o que passa a ser regra do dono:

21.1. Regras (PE5 a PE10)

| **Nº** | **Emissor** | **Regra** | **Vem de** |
|---|---|---|---|
| **PE5** | Venda, Contas a Receber e Tesouraria | **Cobrança de teste de ativação** do canal (a Carteira do PicPay, que não tem sandbox): nasce **por ato da Tesouraria** (`Origem_Tipo = outro`), com **valor mínimo**, **sem pedido e sem título**, como **exceção escrita à PE1**; o estorno dela não tem baixa a reverter, e a taxa que o provedor cobrar é despesa avulsa da Tesouraria. **Cobrança de canal em `sandbox` ou `homologacao` nunca baixa título, nunca lança taxa nem comissão e nunca alimenta o meio de pagamento da nota** | PL13, PE1 |
| **PE6** | Venda | **Vendas define a validade da cobrança.** Na venda **com vendedor**, ele pode informar a validade ou o vencimento (`Data_Expiracao`); sem informar, vale o padrão. Na venda **online** vale **sempre o padrão** do canal (`Expiracao_Minutos`), sem intervenção. **Cada produto é um canal e tem o seu padrão** (o boleto não usa os 10 minutos do Pix). O plug-in **recusa** o que passar do limite do provedor | PL6; D-N900 |
| **PE7** | Venda | **A Venda decide a nova tentativa de cartão**: até o teto do parâmetro `pgto_loja_cartao_tentativas_max` por cobrança, e só se o provedor permitir (PL12); esgotado o teto, ou sem permissão, **oferece outro meio** (nova cobrança). Na venda online o ERP aplica a regra sozinho | PL12 |
| **PE8** | Contas a Receber | **Taxa no estorno:** o plug-in informa o que o provedor devolveu (`Mov_Pgto_Loja_Estorno.Valor_Taxa_Devolvida`); o Contas a Receber **reverte a despesa só nesse valor** e o resto **fica como despesa**. Quando o provedor não informa, a **Tesouraria confirma pelo extrato** | PL5, PL7 (PE2, PE3) |
| **PE9** | Tesouraria | **Lança-se a taxa que o provedor reteve.** A Tesouraria **compara** com a taxa da `Cad_Pgto_Loja_Taxa` vigente e a **diferença vira pendência**, **sem bloquear a baixa** | PL5, PL14 (PE2, PE4) |
| **PE10** | Contas a Receber | **A contestação (`contestada`) não reverte a baixa sozinha:** abre **análise de uma pessoa** (reabrir o título, aceitar a perda ou defender), pela régua de aprovação quando houver reversão, e entra nas **pendências da Tesouraria** | Textos do PicPay e do Asaas |

A **PE6** e a **PE7** estão também no arquivo 05 (anexo 19); a **PE5**, a **PE8** e a **PE10**, no arquivo 08 (anexo 22). **Risco que o desenho assume:** o motor **não barra** o que o dono deve barrar; **se o módulo esquecer a regra, a cobrança ou o lançamento sai**.

*Revisão 87 --- regras novas PE5 a PE10; campo novo: Valor_Taxa_Devolvida (Mov_Pgto_Loja_Estorno); valor de enumeração novo: Mov_Pgto_Loja_Cobranca.Situacao (+contestada); campos alterados (só texto): Expiracao_Minutos, Origem_Tipo, Data_Expiracao, Valor_Taxa e Permite_Nova_Tentativa.*


22\. Anexo --- Documento 332: as definições corrigidas (revisão 88)

Revisão 88 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N903 a D-N907; documento 332).

22.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Cad_Conta_Bancaria_Carteira.ID_Conta_Bancaria` | entra na **identidade** (F1) |
| `Mov_Retorno_Bancario_Item.Taxa_Cambio_Ocorrencia` | tamanho **19,8** (F4) |
| `Mov_Remessa_Bancaria_Item_Exterior.Taxa_Cambio_Contrato_Previo` | tamanho **19,8** (F4) |
| `Mov_Banco_Mensagem` | único: (ID_Conta_Bancaria_Canal, Chave_Idempotencia) quando Status diferente de duplicada |
| `Mov_Banco_Mensagem.Chave_Idempotencia` | tamanho 200 |

As regras de troca de vigência (VG1 a VG7), a convenção da linha «Único» e a do tamanho do número estão no arquivo 01 (seção 2 e anexo 60).


23\. Anexo --- Documento 334: chave das entidades com vigência (revisão 89)

Revisão 89 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N909 a D-N911; documento 334).

23.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Cad_Banda_Aging` | único: (ID_Empresa, ID_Usuario, Ordem, Vigencia_Inicio); (ID_Empresa, ID_Usuario, Dias_Inicio, Vigencia_Inicio) |
| `Cad_Pgto_Loja_Taxa` | único: (ID_Pgto_Loja_Canal, ID_Tipo_Operacao, Natureza, Parcelas_Maximas, Vigencia_Inicio) |
| `Cad_Comissao_Titularidade` | único: (ID_Empresa, ID_Empresa_Origem, ID_Pgto_Loja_Canal, ID_Tipo_Operacao, Vigencia_Inicio) |
| `Cad_Pgto_Loja_Retorno` | único: (ID_Provedor, Meio, Codigo, Mensagem, Vigencia_Inicio) |

A convenção da linha «Único» com período está no arquivo 01, seção 2.2; as regras EB1 a EB6, no anexo 61 dele.
