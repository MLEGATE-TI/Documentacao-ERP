# MO-03 Motor de Mensagens por WhatsApp: destino MO-03

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este é o **destino MO-03** do plano de concentração (documento 289): o **motor de mensagens por WhatsApp** (motor nº 62, **proposto**). O desenho e as regras estão na **seção 3**; as seções **1, 5 a 9** são comuns aos dois motores do documento 288 e continuam aqui com a **numeração original**. A seção 4 (pagamento de loja) está no destino **MO-04**; a seção 2 (respostas do eSocial) vai para o destino do eSocial (MO-14). **Nenhum texto foi alterado.***

# O que o motor faz

É um serviço **independente**: qualquer módulo (Tesouraria, Folha, Cobrança, o próprio sistema) faz um **pedido de mensagem** e o motor o entrega pelo **WhatsApp**, com aviso do sistema, **boleto**, **documento** ou comunicado. **Nenhum módulo fala com o WhatsApp diretamente.** Começa pela **API da Meta direta**, com o **provedor como plug-in** (para não ficar preso a um só); a **conta é da empresa**; só sai **modelo aprovado**; o **consentimento** usa o registro que já existe (LGPD); o cliente sai da lista com a palavra **PARAR**; o **horário de envio** é uma entidade com vigência e fuso; **holerite e valores da folha não vão por WhatsApp**, só o aviso «seu holerite está pronto para consulta na plataforma»; o **tempo de guarda do texto recebido** é do usuário.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | Motor nº 62 (documento 246), **não iniciado** até a consolidação |
| **Tamanho** | 8 entidades e 109 campos (documento 288) |
| **No dicionário** | **Não aplicado**: entra quando você disser «consolidar» |
| **Perguntas em aberto** | **Nenhuma** (Q288-1 a Q288-18 respondidas; a carga do fuso segue a recomendação) |
| **Decisões** | D-N777, D-N778, D-N779 e D-N785 (documento 14) |

# Origem: documento 288, versão 6

*Título original: Motor de mensagens (WhatsApp) e motor de pagamento de loja (PicPay e Celcoin) — Documento 288. Entram aqui as seções 1, 3 e 5 a 9; a seção 4 está no MO-04 e a seção 2 irá para o MO-14.*

## Notas de versão do documento 288

*Mlegate · ERP · Dicionário de dados · 07/12/2026*

*Versão 6 (07/12/2026): você respondeu as **três perguntas que faltavam**: **Q288-17 (b)** (a Celcoin **envia um extrato com as operações e os valores da comissão**), **Q288-17 (c)** e **Q288-18** (recomendações). **O desenho muda em um ponto:** como o extrato traz **cada operação com o seu valor**, a comissão é conferida **operação por operação**, e não só por período (**PL18**); `Mov_Comissao_Parceria` ganha `ID_Operacao_Externo` (**23 campos**). **Não há pergunta aberta neste documento** (a carga do fuso segue com a recomendação). Nada foi aplicado.*

*Versão 5 (07/12/2026): você respondeu a **Q288-17 (a)**: a comissão **pode ficar com a Mlegate ou com o cliente, e isso não pode ficar fechado**. **O desenho ganha a regra de titularidade** (`Cad_Comissao_Titularidade`, seção 4.3), configurável por cliente, tipo de operação e canal, **com vigência**; a apuração (`Mov_Comissao_Parceria`) passa a guardar **de quem é a comissão naquela data**, e a **parte do cliente** vira **título a pagar** quando o crédito cai na conta da Mlegate (PL17). **Nova pergunta Q288-18**; a Q288-17 (b) e (c) seguem abertas. Nada foi aplicado.*

*Versão 4 (07/12/2026): você respondeu **Q288-12** (sem contrato por enquanto; a comissão pode ser **percentual ou valor fixo, por tipo de operação**, e **não há data para o crédito**) e **Q288-16** (**por qualquer caminho**: a Mlegate fornece o ERP e incentiva o uso da Celcoin, e, como faz BPO contábil e financeiro, pode ganhar nas operações financeiras dos clientes). **O desenho ganha a apuração de comissão** (`Mov_Comissao_Parceria`, seção 4.3), com a receita reconhecida **só quando o crédito chega** (PL14). **Nova pergunta Q288-17.** Nada foi aplicado.*

*Versão 3 (07/12/2026): você respondeu **Q288-13** (sim), **Q288-14** (todas as APIs do PicPay) e **Q288-15** (taxas: não há padrão, cada empresa tem o seu contrato) e mandou **seis páginas da Celcoin sobre comissionamento**. **Li as seis:** a comissão da Celcoin **vem das parcerias** (indicação, integração, correspondente, assessoria de cobrança) e **os percentuais não são públicos**. **Nova pergunta Q288-16** (por qual caminho a comissão chega à Mlegate). Nada foi aplicado. Mudanças da versão 3: seções 4.3 (taxas), 4.5 (comissão) e 6.*

*Versão 2 (07/12/2026): você respondeu as **Q288-1 a Q288-11** e pediu a **Celcoin** como meio de pagamento (por causa do comissionamento). **Li a documentação oficial do PicPay** (os quatro produtos, com autenticação, aviso, estorno, sandbox, erros e Carteira), **a da Celcoin**, **as regras da Meta** sobre provedores, migração de número e consentimento, e **a API de quatro outros meios** (Asaas, Mercado Pago, Pagar.me e Stripe). **O que mudou no desenho** está na seção 7. **Nada foi aplicado ao dicionário.** Textos da versão 1 que a versão 2 trocou estão marcados com «v2».*

*Você respondeu cinco pontos: **Q270-8** (não importar nada da produção restrita), **Q270-9**, **Q270-10** e **Q274-1** («correto») e **Q250-57** (criar um **motor independente** para enviar mensagens e arquivos por WhatsApp: avisos do sistema, boletos e outros documentos). Em seguida disse que o **PicPay é importante para o comércio eletrônico** e que é preciso implantá-lo. Este documento registra as respostas e **propõe o desenho dos dois motores**. **Nada foi aplicado ao dicionário** (continua a revisão 71): entra na próxima vez que você escrever «consolidar».*

# 1. Resumo

1. **As quatro respostas sobre o eSocial estão aprovadas** pelas recomendações dos documentos 270 e 274 (seção 2). Nenhuma muda o dicionário agora; a Q274-1 acrescenta **2 entidades de consulta** na próxima consolidação.
2. **Motor de mensagens (nº 62, proposto):** um serviço **transversal e independente** que recebe um **pedido de mensagem** de qualquer módulo e o entrega pelo WhatsApp. Nenhum módulo fala com o WhatsApp diretamente. **Começa pela API da Meta direta, com o provedor como plug-in**, para não ficar preso a um só (seção 3). **8 entidades e 109 campos** (v2).
3. **Motor de pagamento de loja (nº 63, proposto):** cobra o cliente de uma loja virtual, recebe o aviso de pagamento, estorna e **baixa o título só no repasse**. **PicPay e Celcoin são os dois primeiros plug-ins**; os outros meios pesquisados seguem o mesmo molde (seção 4). **8 entidades e 126 campos** (v6). Não é o motor bancário (documento 250).
4. **Contagem se tudo for aprovado (estimativa minha, a medir pelo `audit.py`):** de 1.308 para **1.324 entidades**, **235 campos novos** (a estimativa original dizia 236; **medido na revisão 72**: 235) e **1.612 tabelas físicas** (os três mestres levam tabela de versão).
5. **O que a leitura da documentação mudou (seção 7):** a janela de envio virou **entidade com vigência e fuso**; o título fica **em aberto até o repasse**; a Celcoin entra com **taxa e comissão**; o PicPay tem **quatro APIs diferentes**, sem idempotência documentada e a Carteira **sem sandbox**.
6. **Perguntas:** **todas respondidas** (Q288-1 a Q288-18, seção 6.1). **Sem bloqueio:** os dois motores só entram no dicionário quando você disser «consolidar».

# 3. Motor de mensagens (nº 62)

## 3.1 A ideia

O seu pedido: **«um motor independente para envio de mensagens e/ou arquivos por WhatsApp; com isto o sistema pode enviar mensagens do sistema para os usuários, boletos por WhatsApp, entre outros documentos»**. Leio assim, e é o que desenho:

- **Quem pede** (o módulo): Tesouraria (boleto em PDF A4, regra R123 do documento 250, e régua de cobrança), Portal, régua de aprovação, aviso de vencimento do certificado (documento 285), Fiscal (DANFE e XML) e qualquer módulo futuro. O módulo entrega ao motor um **pedido**: modelo, destinatário, valores das variáveis, anexos e a **origem** (o título, o boleto, o documento).
- **Quem entrega:** o motor. Ele confere o **consentimento**, escolhe o **modelo aprovado**, junta o anexo, respeita o horário, chama o WhatsApp pelo **plug-in do provedor** (motor nº 13), guarda cada passo e recebe de volta os avisos de entrega e de leitura.
- **Independente** quer dizer: nenhum módulo conhece o WhatsApp, e trocar de provedor (ou acrescentar outro canal, como SMS) **não muda os módulos**.

## 3.2 O que o WhatsApp exige (e por que o desenho é assim)

Li as páginas de preço da plataforma WhatsApp Business (Meta) em 07/12/2026. O que pesa no desenho:

- **Mensagem iniciada pela empresa exige modelo aprovado.** Fora da **janela de 24 horas** (aberta quando o cliente escreve), só vale **modelo** (as categorias são marketing, utilidade e autenticação). Por isso o motor tem o **cadastro de modelos** com a situação de aprovação.
- **Só se envia a quem aceitou receber.** A página diz que o destinatário precisa ter aceitado receber mensagens da empresa; **não detalha** como colher o aceite. Por isso o envio **depende de um consentimento vigente** (o dicionário já tem `Mov_Lgpd_Consentimento`, da Fase 8).
- **Cobrança por mensagem entregue**, por categoria e país, desde 01/07/2025. Há franquia de mensagens de serviço e a mensagem de **utilidade dentro da janela** era gratuita, mas a Meta avisa que **passa a ser cobrada a partir de 01/10/2026**; **não confirmei a vigência hoje**. A taxa de utilidade e autenticação para o Brasil aparece como US$ 0,0068 por mensagem (as tabelas completas, em reais desde 01/07/2026, **não li**). **Decisão de desenho:** o ERP **não guarda a tabela de preços** (é do provedor); guarda só o **custo informado por mensagem**.

## 3.3 Entidades propostas (8, v2)

**`Cad_Msg_Canal`** (mestre, com vigência, 20 campos, v2): a conta de WhatsApp da empresa.

| Campo | Regra |
|---|---|
| `ID_Msg_Canal`, `ID_Msg_Canal_Versao` | Identidade e chave da versão (2) |
| `ID_Empresa` | A empresa dona do número |
| `Tipo_Canal` | {whatsapp}, domínio aberto para outros canais depois |
| `ID_Provedor` | Referência a `Cad_Classe_Sistema`, domínio `provedor_mensagem` ({meta_cloud_api, provedor_terceiro}); define o plug-in |
| `Ambiente` | {homologacao, producao} |
| `Numero_Remetente` | Número da empresa, no formato internacional (texto 20) |
| `Id_Conta_Provedor`, `Id_Numero_Provedor` | Identificadores da conta e do número **no provedor** (texto 60) |
| `ID_Segredo_Token` | Referência ao **cofre** (`Cad_Cofre_Segredo`): o token de acesso, nunca em texto |
| `ID_Segredo_Callback` | Referência ao cofre: o segredo que confere o aviso que o provedor manda ao ERP |
| `Url_Base_Api`, `Url_Webhook_Erp` | Endereços (opcionais). **Dado do canal, não do código** |
| `Qualidade_Numero` | {verde, amarelo, vermelho, desconhecido}, informado pelo provedor (opcional) |
| `Limite_Mensagens_Dia` | Teto do número (opcional) |
| `Titular_Conta` | **v2.** {empresa, provedor}: **de quem é a conta no WhatsApp**. A recomendação é `empresa` (MS12) |
| `Situacao` | {ativo, suspenso, encerrado} |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

**`Cad_Msg_Modelo`** (mestre, com vigência, 16 campos; **corrigido na revisão 72**: a contagem anterior dizia 17): o modelo de mensagem aprovado pelo provedor.

| Campo | Regra |
|---|---|
| `ID_Msg_Modelo`, `ID_Msg_Modelo_Versao` | Identidade e chave da versão (2) |
| `ID_Msg_Canal` | O canal em que o modelo foi aprovado |
| `Codigo` | O nome do modelo no provedor (texto 60); único por canal e idioma |
| `ID_Tipo_Notificacao` | Referência a `Cad_Classe_Sistema`, domínio **`tipo_notificacao_sistema`** (o mesmo das notificações por e-mail, `Cad_Participante_Email_Tipo_Notificacao`): liga o modelo à finalidade |
| `Categoria` | {marketing, utilidade, autenticacao} |
| `Idioma` | Código (10), por exemplo `pt_BR` |
| `Texto_Corpo` | O texto, com as variáveis numeradas |
| `Tipo_Cabecalho` | {nenhum, texto, documento, imagem}: `documento` é o caso do boleto em PDF |
| `Situacao_Aprovacao` | {rascunho, enviado_aprovacao, aprovado, rejeitado, pausado, desativado} |
| `ID_Modelo_Externo`, `Motivo_Rejeicao` | Identificador no provedor e motivo da recusa (opcionais) |
| `Contem_Dado_Sensivel` | Booleano. **Modelo marcado como sensível não envia** (regra MS4) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

**`Cad_Msg_Modelo_Variavel`** (7 campos): as variáveis do modelo, presas à **versão** do modelo (`ID_Msg_Modelo_Versao`): `Ordem`, `Nome` (texto 60), `Origem_Campo` (qual campo do pedido preenche, texto 200), `Formato` {texto, moeda, data, numero}, `Obrigatoria` (booleano) e a chave.

**`Mov_Msg_Mensagem`** (27 campos): **toda** mensagem, enviada ou recebida. É o pedido e o histórico ao mesmo tempo.

| Campo | Regra |
|---|---|
| `ID_Msg_Mensagem`, `ID_Empresa`, `ID_Msg_Canal` | Identidade, empresa e canal |
| `Direcao` | {enviada, recebida} |
| `ID_Msg_Modelo` (opcional) | O modelo usado (só na enviada) |
| `ID_Participante`, `ID_Telefone` (opcionais) | O destinatário e o telefone cadastrado (`Cad_Participante_Telefone`, tipo celular) |
| `Numero_Destino` | O número **no momento do envio**, em formato internacional (o histórico não muda se o cadastro mudar) |
| `ID_Tipo_Notificacao` (opcional) | A finalidade |
| `ID_Consentimento` (opcional) | O consentimento usado como prova (`Mov_Lgpd_Consentimento`) |
| `Origem_Tipo` + `ID_Origem` | De onde veio o pedido: {titulo_cobranca, boleto, aviso_sistema, documento, portal, aprovacao, outro}; é o que mostra o **histórico no título** (Q250-57, item b) |
| `Chave_Idempotencia` | Texto 80, **única**: o mesmo pedido repetido não envia duas vezes |
| `Valores_Variaveis`, `Texto_Enviado` (opcionais) | Valores e texto final |
| `Situacao` | {pendente, enviando, enviada, entregue, lida, falhou, barrada, expirada, cancelada} |
| `Codigo_Erro`, `Mensagem_Erro` (opcionais) | Motivo da falha ou do bloqueio |
| `ID_Mensagem_Externo` (opcional) | O identificador do provedor |
| `Tentativas` | Quantas vezes tentou |
| `Data_Solicitacao`, `Data_Agendada`, `Data_Envio`, `Data_Entrega`, `Data_Leitura` | As cinco datas (as quatro últimas opcionais) |
| `Valor_Custo` (opcional) | O custo informado pelo provedor |
| `ID_Usuario_Solicitante` (opcional) | Quem pediu, quando foi um usuário |

**`Mov_Msg_Anexo`** (9 campos): o arquivo anexado. `ID_Msg_Anexo`, `ID_Msg_Mensagem`, **`ID_Documento`** (o arquivo **já está no GED**, `Cad_Documento`; o motor não guarda arquivo próprio), `Nome_Arquivo`, `Tipo_Midia`, `Tamanho_Bytes`, `Hash_Sha256`, `Ordem` e `ID_Midia_Externo` (opcional).

**`Mov_Msg_Status_Evento`** (9 campos, **trilha `nenhum`**, imutável, como as entidades de transmissão da Q284-1): cada aviso que o provedor manda (enviada, entregue, lida, falhou), com `Situacao_Recebida`, `Data_Evento`, `Data_Recebimento`, `Codigo_Erro`, `Corpo_Bruto` e `Assinatura_Valida`, além da `Mensagem_Erro`. É a prova do que o provedor disse, e a `Situacao` da mensagem **sai daqui**.

**`Cad_Msg_Janela_Envio`** (com vigência, 14 campos, **v2**, Q288-6): **quando** cada tipo de mensagem pode sair. É a entidade que **substitui os dois parâmetros de horário** da versão 1: você disse que há mensagem que só pode sair à noite e que há destinatários em outros países com fuso diferente.

| Campo | Regra |
|---|---|
| `ID_Msg_Janela_Envio` | Identificador |
| `ID_Empresa` | A empresa |
| `ID_Tipo_Notificacao` (opcional) | A finalidade; **vazio vale para todas** |
| `ID_Pais` (opcional) | O país do destinatário (`Cad_Pais`); vazio vale para todos |
| `Referencia_Fuso` | {destinatario, empresa, fixo}: de **qual fuso** vêm as horas. `destinatario` usa o fuso do endereço do destinatário (tabela abaixo); `empresa` usa o da empresa; `fixo` usa o campo seguinte |
| `Fuso_Fixo` (opcional) | Nome do fuso (texto 60, por exemplo `America/Sao_Paulo`); só com `fixo` |
| `Hora_Inicio`, `Hora_Fim` | Código (5) no formato `HH:MM`. **Fim menor que início atravessa a meia-noite** (janela noturna) |
| `Dias_Semana` | Texto (30) com a lista dos dias permitidos |
| `Permite_Urgente` | Booleano: aviso urgente (certificado vencendo, por exemplo) **ignora** a janela |
| `Prioridade` | Inteiro: havendo duas janelas que valem, **vence a de maior prioridade** (a mais específica) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

**`Cad_Fuso_Horario_Regiao`** (com vigência, 7 campos, **v2**): o fuso de cada região, **com vigência** porque os países mudam o fuso e o horário de verão (D-N752). `ID_Fuso_Horario_Regiao`, `ID_Pais` (`Cad_Pais`), `Sigla_Uf` (código 2, opcional: o Brasil tem **mais de um fuso**), `Fuso_Iana` (texto 60) e a vigência (3). **Carga provisória** (Q288-15). O fuso do destinatário sai do **endereço** dele (`Cad_Participante_Endereco`); sem endereço, vale o da empresa.

## 3.4 Regras propostas

- **MS1 (consentimento).** **Sem consentimento vigente do destinatário para aquela finalidade, a mensagem nasce `barrada`** (`sem_consentimento`) e **não sai**. O consentimento é o `Mov_Lgpd_Consentimento` já existente (nenhuma entidade de aceite nova): o domínio `Meio_Coleta` ganha `whatsapp` e `contrato`, e a Fase 8 ganha a linha de tratamento «comunicação por WhatsApp».
- **MS2 (saída da lista).** Quando o cliente responde com a palavra de saída (parâmetro, valor inicial `PARAR`), o motor **revoga** o consentimento (`Data_Revogacao`) e confirma. Vale para todas as finalidades daquele número.
- **MS3 (modelo).** Mensagem iniciada pelo ERP **só com modelo `aprovado`** e vigente. O motor **nunca** manda texto livre por conta própria (Q288-4).
- **MS4 (o que nunca vai; v2, Q288-2).** **Nada de holerite do colaborador por WhatsApp.** Só **comunicado básico**, do tipo «seu holerite está pronto para consulta na plataforma». O modelo de **folha** é cadastrado **sem anexo** (`Tipo_Cabecalho` nenhum) e **sem variável com valor** (salário, líquido, desconto) ou dado pessoal sensível; o cadastro **recusa** o modelo que descumprir. Modelo com `Contem_Dado_Sensivel` verdadeiro **não envia**. Vale também para dado de saúde e qualquer dado marcado em `Cad_Dado_Sensivel`.
- **MS5 (anexo).** O anexo é sempre um **documento do GED**, com o hash conferido no envio. O **boleto** vai pelo PDF A4 do item de cobrança (`ID_Documento_Boleto_Pdf`, R123); o motor **não gera nem recalcula** o boleto.
- **MS6 (horário; v2, Q288-6).** A mensagem só sai **dentro de uma janela** de `Cad_Msg_Janela_Envio` (a de maior prioridade que vale para a finalidade e o país), **na hora do fuso escolhido**. Fora dela, o motor **espera** e preenche `Data_Agendada` com a próxima abertura. Aviso urgente **ignora** a janela quando a janela permitir. **Sem janela cadastrada, a mensagem não sai** (o motor não inventa horário): a carga inicial traz uma janela geral provisória das 08:00 às 20:00 no fuso da empresa.
- **MS7 (idempotência e tentativas).** Repetir o pedido com a mesma `Chave_Idempotencia` **não cria mensagem nova**. Falha de rede tenta de novo até o parâmetro (valor inicial 3, com espera crescente); falha **definitiva** (número sem WhatsApp, modelo recusado) **não repete** e vira `falhou`.
- **MS8 (aviso do provedor).** O aviso de entrega chega por **endereço fixo** do ERP; o motor **confere a assinatura** com o segredo do cofre e grava o evento **mesmo se a conferência falhar** (`Assinatura_Valida` falso, sem efeito sobre a mensagem). Como nem todo provedor reenvia o aviso, o motor também **consulta** o que ficou sem resposta.
- **MS9 (segredo).** Token e segredo do aviso ficam **no cofre cifrado** (documento 285). O uso gera o evento `usar_segredo`, sem o valor.
- **MS10 (histórico no título).** O histórico de envios do título, do boleto ou do documento (**Q250-57, item b: sim**) é a **consulta** de `Mov_Msg_Mensagem` pela origem. **Nenhum campo novo** no título.
- **MS11 (mensagem recebida; v2, Q288-3).** Só serve para a palavra de saída, para abrir a janela de 24 horas e para **registrar** a resposta. **O tempo de guarda do texto bruto é do usuário**: o parâmetro `msg_retencao_texto_recebido_dias` é editável pela empresa, **sem teto fixo no desenho** (valor inicial provisório de 30 dias, que você troca); vencido o prazo, o texto bruto é **apagado** e ficam os dados do evento.
- **MS12 (a conta é da empresa; v2, Q288-1).** A conta do WhatsApp e o portfólio da Meta ficam **no nome da Mlegate** (ou da empresa do cliente), **nunca do provedor** (`Titular_Conta` = `empresa`). É o que permite **trocar de provedor sem perder o número**: a Meta **não move o número entre parceiros** nas contas do modelo novo, só deixa **compartilhar a conta** com outro parceiro (seção 3.5). Os **modelos ficam no ERP** (`Cad_Msg_Modelo`), para recriar no destino, já que a migração da Meta **recria** os modelos, não os move.
- **MS13 (canal aberto; v2, Q288-1).** O `Tipo_Canal` é domínio aberto: SMS, e-mail ou outro canal entram depois como **plug-ins do mesmo motor**, com os mesmos modelos, consentimento, janela e histórico. **Agora só o WhatsApp.**

## 3.5 Provedores do WhatsApp: o que a pesquisa achou (v2, Q288-1)

Você pediu **começar com a Meta** e **verificar outras possibilidades** para o ERP não ficar preso. O que li:

- **Duas formas de acesso** (páginas oficiais da Meta, lidas em 07/12/2026): a **Cloud API direta**, pela própria empresa (quando o aplicativo não será usado por outras empresas, a Meta manda seguir o guia da Cloud API), ou um **provedor de soluções** (a Meta define **Solution Partner**, com linha de crédito e cobrança direta ao cliente, **Tech Provider**, sem linha de crédito, e **Tech Partner**). O processo para a empresa virar parceiro é longo; **a Mlegate não precisa disso**.
- **Verificação do negócio:** para limites maiores de mensagens, mais números e selo de conta oficial, a empresa **verifica o negócio** pela Meta. **Não li os passos**.
- **Limite de envio:** o limite é de **pessoas únicas** fora da janela de atendimento, em 24 horas, **por portfólio** (todos os números dividem). **Portfólio novo: 250**; sobe a 2.000 (com verificação ou com 2.000 mensagens entregues em 30 dias com modelos de boa qualidade) e depois, por escalonamento automático, a 10.000, 100.000 e ilimitado. **Isto pesa no começo da cobrança em massa** e justifica o campo `Limite_Mensagens_Dia`.
- **Portabilidade:** nas contas do **modelo novo**, a Meta diz que a migração de número entre parceiros **não é suportada**; o caminho é **compartilhar a conta** com o novo parceiro. Os **modelos não são movidos**: a migração os **recria** na conta de destino (só os aprovados e de qualidade verde ou desconhecida, em lotes de até 500). **Não achei regra específica para migrar para a Meta direta.** Daí a MS12.
- **Consentimento:** a Meta exige o aceite **antes** de enviar, com o nome da empresa claro e **canal de saída**; recomenda aceite **por categoria** de mensagem. Confere com a MS1 e a MS2.
- **Outros provedores:** uma página comparativa de um fornecedor cita **Twilio, 360dialog, YCloud, respond.io, Wati, Kommo e outros**, em dois grupos: **só API** (Twilio, 360dialog) e **plataformas com caixa de entrada** (YCloud, respond.io, Wati). As taxas da Meta vêm **por fora** do plano do provedor. **Limites desta fonte:** é **de fornecedor**, os preços são do **México**, o texto tem sinais de tradução automática e **não diz quais atuam no Brasil**. Duas outras páginas comparativas **não abriram**. **Não tenho fonte neutra sobre provedores no Brasil.** Por isso **o desenho não escolhe provedor**: o plug-in é a fronteira.
- **Canais além do WhatsApp:** nada achado nas páginas lidas sobre SMS ou RCS. MS13 deixa a porta aberta.

**Conclusão de desenho:** começar pela **Cloud API da Meta direta** (conta da empresa), com a interface de plug-in definida desde o início; **avaliar um provedor** só se a verificação do negócio ou o limite de envio travar.

# 5. O que muda no que já existe (se tudo for aprovado)

| Onde | Mudança |
|---|---|
| `Mov_Lgpd_Consentimento.Meio_Coleta` (Fase 8) | **+2 valores:** `whatsapp` e `contrato` |
| `Cad_Lgpd_Tratamento` (carga) | **+1 linha provisória:** «comunicação por WhatsApp» |
| `tipo_notificacao_sistema` (domínio aberto) | **+3 valores:** `notificacao_boleto`, `notificacao_aviso_sistema`, `notificacao_pagamento_loja` |
| `tipo_segredo_cofre` | **+1 valor:** `token_api` (o token do WhatsApp). O segredo do cliente e o token do aviso usam `client_secret` e `segredo_callback`, que já existem. **Celcoin:** o certificado mTLS é o do canal bancário (`certificado_pfx`) |
| `Cad_Permissao.Acao` | **+4:** `gerir_canal_mensagem`, `enviar_mensagem`, `gerir_pagamento_loja`, `estornar_pagamento_loja` |
| `Cad_Parametro_Vigente` | **+8 parâmetros provisórios (v2, v4 e v5):** `comissao_prazo_alerta_dias` (60), `comissao_titular_padrao` (`empresa`; a regra de reserva quando não há linha em `Cad_Comissao_Titularidade`), `msg_max_tentativas` (3), `msg_palavra_saida` (PARAR), `msg_retencao_texto_recebido_dias` (30, **você troca**), `pgto_loja_expiracao_minutos` (10), `pgto_loja_estorno_aprovacao_valor` (a definir) e `pgto_loja_consulta_intervalo_segundos` (60). **Os dois parâmetros de horário da versão 1 saíram:** o horário agora é a entidade `Cad_Msg_Janela_Envio` |
| Trilha | `Mov_Msg_Status_Evento` e `Mov_Pgto_Loja_Evento` em `nenhum`; os dois cofres de canal em `cabecalho` |
| Motor bancário (documento 250) | **Nada muda no motor.** O PicPay segue fora dele; a **Celcoin** continua driver de agregador **e** vira plug-in do pagamento de loja pelo mesmo canal. A R123 passa a apontar o motor de mensagens |
| Inventário (documento 246) | **+2 motores:** nº 62 (mensagens, grupo A) e nº 63 (pagamento de loja, grupo C), ambos «**não iniciados**» até a consolidação |

# 6. Perguntas

## 6.1 As respostas às Q288-1 a Q288-18 (07/12/2026)

| Id | Sua resposta | Como ficou |
|---|---|---|
| **Q288-1** | «Pode inicialmente começar com o Meta, e verifique outras possibilidades, para não ficarmos limitado a um único» | **Cloud API da Meta direta, com plug-in de provedor**; conta no nome da empresa (MS12); canal aberto (MS13); pesquisa na seção 3.5 |
| **Q288-2** | «Nada de holerit do colaborador, somente comunicados básicos de folha, como seu holerit está pronto para consulta na plataforma» | **MS4**: modelo de folha **sem anexo e sem valor** |
| **Q288-3** | «O tempo de mensagem deixa livre para o usuário configurar quanto tempo tem de retenção» | **MS11**: retenção **configurável pelo usuário**, sem teto no desenho |
| **Q288-4** | «Seguir com orientação» | Só **modelo aprovado**; atendimento por conversa fora do motor |
| **Q288-5** | «Sim» | Fase 0, **seção 45**; reaproveita o consentimento da Fase 8 |
| **Q288-6** | «Deixar como parâmetros, o intervalo de horário para envio, pois pode ser que tenha mensagem que só podem ser enviadas à noite, ou para outros países que tem influência do fuso horário» | **`Cad_Msg_Janela_Envio`** (por finalidade, país e fuso) e **`Cad_Fuso_Horario_Regiao`**; **MS6** |
| **Q288-7** | «Seguir com as orientações» | **Pix, cartão e carteira**, cartão só por lightbox ou redirecionamento (PL1). Quais **APIs** do PicPay: Q288-14 |
| **Q288-8** | «Futuramente teria uma loja virtual, pois já temos os registros dos pedidos, falta pouco para virar uma loja virtual» | **A loja virtual será do próprio ERP, no futuro**: o motor é desenhado **agora** para a cobrança; **catálogo e carrinho** ficam para um desenho próprio, **sem entidade nova agora**. A cobrança já nasce do `Mov_Pedido_Venda` (PL2), então a loja futura **só acrescenta a vitrine** |
| **Q288-9** | «Sim, ler todo o material e pesquisar o que mais tem» | **Feito**: seções 4.2, 4.5 e 4.6 |
| **Q288-10** | «Sim» | **PL10**: conferir o grupo de pagamento da NF-e nos documentos 232 e 241 antes de aplicar |
| **Q288-12** | «Não temos o contrato atualmente, mas o comissionamento pode ser % ou valor fixo por tipo de operação, e não tem data para creditar o crédito» | **Sem contrato, sem valores**: carga vazia. Taxa e comissão **por tipo de operação**, percentual, fixo ou os dois; **comissão só vira receita quando entra** (PL14) |
| **Q288-16** | «Por qualquer um, pois como a Mlegate pode fornecer o ERP, pode ter comissão por quem usar o Celcoin como meio de pagamento, a incentivamos pela utilização, e como a Mlegate faz BPO contábil e financeiro, poderia ganhar o comissionamento nas operações financeiras dos seus clientes» | **`Mov_Comissao_Parceria`** para os três caminhos (PL15); dado do cliente só com contrato (PL16) |
| **Q288-17 (a)** | «Pode ser a MLegate ou o cliente, não pode ficar fechado isto» | **`Cad_Comissao_Titularidade`** (regra com vigência por cliente, tipo e canal); **`Titular_Aplicado`** na apuração; parte do cliente vira **título a pagar** (PL17); parâmetro `comissao_titular_padrao` como reserva |
| **Q288-17 (b)** | «Envia um extrato com as operações e valores da comissão» | Conferência **operação por operação** (**PL18**); `ID_Operacao_Externo` na apuração; extrato guardado no GED; a forma de entrega fica para o contrato |
| **Q288-17 (c)** | «Seguir com as recomendações» | **Incluir a cláusula** nos contratos de BPO e de uso do ERP (a Mlegate vê, do cliente, tipo, valor e data da operação) **antes de ligar** (PL16) |
| **Q288-18** | «Seguir com as recomendações» | **Título a pagar ao cliente** pela parte dele quando o crédito cai na conta da Mlegate, **pelo Contas a pagar e com a régua de aprovação**; **a regra mais específica vence** (cliente, tipo, canal) |
| **Q288-13** | «Sim» | O canal de pagamento da Celcoin **aponta o canal do motor bancário** (`ID_Conta_Bancaria_Canal`) |
| **Q288-14** | «Todas» | **As quatro APIs do PicPay** (Pix, Checkout, Link de pagamento e Carteira) são canais do motor. **A Carteira não tem sandbox**: vale a PL13 (canal ativado com o usuário ciente, teste em produção com valor mínimo estornado) |
| **Q288-15** | «Não existe um padrão, está no contrato de cada empresa com estes meios» | **Item (a):** taxas e prazo de repasse são **do contrato de cada empresa**: **carga vazia**, cadastro pelo usuário (seção 4.3). **O item (b), a carga do fuso, ficou sem resposta**: vale a recomendação (Brasil por estado e os países que você indicar) |
| **Q288-11** | «Sim, fica no contas a receber até o repasse do dinheiro, e a taxa do PicPay, se entrar, entra no momento do recebimento como despesa» | **PL5 reescrita**: o **título fica a receber até o repasse**; a taxa é **despesa no repasse**. **Não há conta de recebimento nova** (a ideia da versão 1 caiu) |

## 6.2 Perguntas abertas

**Nenhuma.** A carga do fuso horário (Brasil por estado e os países que você indicar) segue com a recomendação, sem pergunta nova.

**Sem bloqueio:** os dois motores **não** entram no dicionário enquanto você não disser «consolidar».

# 7. O que mudou da versão 1 para a versão 2

| O que | Versão 1 | Versão 2 | Motivo |
|---|---|---|---|
| Entidades do motor de mensagens | 6 (85 a 88 campos) | **8 (109 campos)**: +`Cad_Msg_Janela_Envio`, +`Cad_Fuso_Horario_Regiao`; +`Titular_Conta` no canal | Q288-6 e Q288-1 |
| Entidades do pagamento de loja | 5 (74 campos) | **8 (126 campos, v6)**: +`Cad_Comissao_Titularidade`; +`Mov_Comissao_Parceria`; +`Cad_Pgto_Loja_Retorno`; canal com `Produto` e `ID_Conta_Bancaria_Canal`; taxa com `Natureza`; cobrança com `Valor_Estornado`, `Valor_Comissao`, `End_To_End_Id`, `Data_Repasse` e situação `repassada`; estorno com `Codigo_Retorno` | Documentação do PicPay e da Celcoin; Q288-11 |
| Horário de envio | 2 parâmetros fixos (08:00 a 20:00) | **Entidade com vigência, finalidade, país e fuso** | Q288-6 |
| Baixa do título | `paga` baixa o título; **conta de recebimento nova** | **Título a receber até o repasse**; taxa como despesa no repasse; **sem conta nova** | Q288-11 |
| Loja virtual | «O ERP não monta a loja» | **A loja será do ERP no futuro**; desenho de catálogo e carrinho fica para depois | Q288-8 |
| Provedor do WhatsApp | «API oficial ou provedor» | **Meta direta, com plug-in e conta da empresa** | Q288-1 |
| Apuração da comissão | Só `Valor_Comissao` na cobrança | **`Mov_Comissao_Parceria`** (23 campos, v6) e **`Cad_Comissao_Titularidade`** (11 campos); taxa por **tipo de operação** (troca `Meio`); receita só no crédito (PL14); **de quem é a comissão por regra** (PL17) | Q288-12 e Q288-16 (versão 4); Q288-17 (a) (versão 5); Q288-17 (b) (versão 6) |
| Totais | 11 entidades, 162 campos, 1.607 tabelas | **16 entidades, 235 campos, 1.612 tabelas** | |

# 8. Decisões

| Id | Decisão |
|---|---|
| **D-N777** | Respostas de 07/12/2026: **Q270-8** (barrar `tpAmb` diferente de 1), **Q270-9**, **Q270-10** e **Q274-1** aprovadas pelas recomendações; **Q250-57**: criar **motor independente de mensagens e arquivos por WhatsApp**; e a importância do **PicPay para o comércio eletrônico** (resposta à parte final da Q250-55). Nada aplicado. |
| **D-N778** | **Documento 288, versão 1:** proposta dos dois motores (mensagens, nº 62; pagamento de loja, nº 63) e perguntas **Q288-1 a Q288-11**. Nada aplicado. |
| **D-N779** | **Respostas às Q288-1 a Q288-11 (07/12/2026)** e **pedido da Celcoin como meio de pagamento**, com o comissionamento. **Documento 288, versão 2:** leitura da documentação do PicPay, da Celcoin, da Meta e de Asaas, Mercado Pago, Pagar.me e Stripe; **14 entidades e 202 campos** (estimativa); perguntas **Q288-12 a Q288-15**. Nada aplicado. |
| **D-N782** | **Respostas de 07/12/2026:** **Q288-12** (sem contrato; comissão percentual ou fixa por tipo de operação; sem data de crédito) e **Q288-16** (qualquer caminho: ERP, incentivo ao uso e operações de clientes de BPO). **Documento 288, versão 4:** `Mov_Comissao_Parceria`, taxa por tipo de operação, PL14 a PL16, **Q288-17**; **15 entidades e 219 campos**. Nada aplicado. |
| **D-N783** | **Resposta de 07/12/2026:** **Q288-17 (a)**: a comissão **pode ser da Mlegate ou do cliente, e não pode ficar fechada**. **Documento 288, versão 5:** `Cad_Comissao_Titularidade` (11 campos, com vigência), `Mov_Comissao_Parceria` com 5 campos novos (22), **PL17**, parâmetro `comissao_titular_padrao`, **Q288-18**; **16 entidades, 235 campos e 1.612 tabelas** (estimativa). Nada aplicado. |
| **D-N785** | **Respostas de 07/12/2026:** **Q288-17 (b)** (a Celcoin envia um extrato com as operações e os valores da comissão), **Q288-17 (c)** e **Q288-18** (recomendações). **Documento 288, versão 6:** conferência da comissão **operação por operação** (PL18), `ID_Operacao_Externo` (23 campos na apuração), extrato guardado no GED; **sem pergunta aberta**; **16 entidades, 236 campos e 1.612 tabelas físicas** (estimativa). Nada aplicado. |
| **D-N786** | **«consolidar» de Alberto (07/12/2026; documento 290, revisão 72).** O desenho deste documento **entrou no dicionário**: **16 entidades e 235 campos** (8 do motor de mensagens na Fase 0, seção 45, e 8 do pagamento de loja na Tesouraria, seção 17), 3 domínios novos, `token_api` no cofre, 4 ações de permissão e 8 parâmetros provisórios. **A contagem de 236 campos estava 1 acima:** o modelo de mensagem (`Cad_Msg_Modelo`) tem **16 campos**, não 17 (o total do motor de mensagens é **109**, não 110). Medido pelo programa de auditoria. |
| **D-N780** | **Respostas de 07/12/2026:** **Q288-13** sim; **Q288-14** todas as APIs do PicPay; **Q288-15** taxas e repasse são do contrato de cada empresa (sem padrão e sem valor inicial). **Seis páginas da Celcoin lidas** (versão 3): a comissão vem das parcerias; percentuais não públicos; **Q288-16** nova. Nada aplicado. |

**Próximos números: D-N786, documento 290** (a D-N781 e o documento 289 são o plano de concentração dos documentos).

# 9. Fontes e limites

- **WhatsApp Business (Meta):** páginas oficiais de preço e de mensagens fora de modelo, lidas em 07/12/2026 (`developers.facebook.com/documentation/business-messaging/whatsapp/pricing` e `.../pricing/non-template-messages/`). A segunda página trata das **mudanças futuras** e indica «atualizada em 28/09/2026». **Não li** as tabelas de preço por categoria em reais, as regras de qualidade e de limite por número, nem as diretrizes de categoria de modelo. A mudança de 01/10/2026 (utilidade dentro da janela passa a ser cobrada) **não confirmei como vigente**.
- **PicPay Business (v2):** as páginas oficiais de **Pix, Checkout, Link de pagamento e Carteira** (introdução, autenticação, aviso, estorno, sandbox, erros, status e cancelamento), lidas em 07/12/2026; algumas vieram de **cópia armazenada** (de 16/11 a 07/12/2026). **Não li** as subpáginas de credenciais e cenários de sandbox, a página de códigos da Carteira, nem a documentação geral de taxas.
- **Celcoin:** `developers.celcoin.com.br` (índice, cobrança com Pix, cobrança avulsa no cartão, estorno, listar taxas, idempotência e avisos), lidas em 07/12/2026; páginas truncadas ou de cópia armazenada. **Não li** os tipos de Pix, devolução, split, referência da API, nem encontrei **comissionamento** e **prazo de liquidação**. **Credenciais de teste que aparecem nas páginas não foram copiadas.**
- **Celcoin, comissionamento (v3):** seis páginas que você indicou (parceiros, «Descubra como lucrar com nossos produtos», custos do BaaS, split de pagamentos, comissionamento de assessoria e correspondentes bancários), lidas em 07/12/2026. **Os percentuais não constam em nenhuma**; as imagens dos artigos **não foram vistas** e podem ter tabelas. O artigo de custos é **texto de divulgação**, com faixas genéricas, **não** tabela da Celcoin.
- **Meta (WhatsApp):** páginas oficiais de visão geral, provedores, migração de número e de modelos, limites e consentimento. **Não li** a verificação do negócio, os níveis de qualidade nem a política comercial.
- **Provedores de WhatsApp:** **fonte de fornecedor**, preços do México, **sem dizer quais atuam no Brasil**; duas outras páginas **não abriram**.
- **Outros meios de pagamento:** documentação oficial de Asaas, Mercado Pago, Pagar.me e Stripe, **com lacunas** declaradas na seção 4.6. Os resumos de status e estorno do Mercado Pago e do Pagar.me vieram de **leitura parcial**.
- **Dicionário:** as entidades existentes (`Mov_Lgpd_Consentimento`, `Cad_Participante_Telefone`, `Cad_Documento`, `Mov_Pedido_Venda`, `Mov_Titulo`, `Cad_Cofre_Segredo`) foram conferidas pelo nome nos módulos da revisão 71.
- **Contagens e nomes** das entidades novas são **proposta**; a medida real vem do `audit.py` na consolidação.

*Mlegate · Alberto Beyeler · Dezembro de 2026*
