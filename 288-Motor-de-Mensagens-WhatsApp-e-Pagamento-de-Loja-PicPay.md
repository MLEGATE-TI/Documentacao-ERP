# Motor de mensagens (WhatsApp) e motor de pagamento de loja (PicPay e Celcoin) — Documento 288

*Mlegate · ERP · Dicionário de dados · 07/12/2026*

*Versão 8 (10/12/2026): você escreveu **«consolidar»** e respondeu «Aprovar tudo e gerar 250 v54» (D-N863), e com isso a leitura dos plug-ins do PicPay (documento 309) entra aqui: (a) as situações **`DENIED`, `ERROR` e `PARTIAL`** (Pix e cartão) e **`completed` e `analysis`** (carteira) passam a ser traduzidas (seção 4.2.1); (b) a **expiração mínima do Pix é de 10 minutos** (600 segundos); (c) o «Ainda não sei» da seção 4.2 encolheu; (d) **Q288-19** aberta (seção 6.2): qual rota do PicPay a Mlegate contrata. **Nenhuma entidade e nenhum campo novo**: a tradução usa a enumeração `Situacao` que já existe e o texto do provedor já fica em `Situacao_Provedor`.*

*Versão 7 (07/12/2026): você escreveu **«consolidar»** e a **revisão 72** aplicou este desenho ao dicionário (documento 290, D-N786): **16 entidades e 235 campos** (a estimativa de 236 tinha 1 a mais: o modelo de mensagem tem 16 campos, não 17), 3 domínios novos, 4 ações de permissão, `token_api` no cofre e 8 parâmetros provisórios. As 8 entidades de mensagens estão na Fase 0 (seção 45) e as 8 do pagamento de loja na Tesouraria (seção 17). **Leitura minha:** `Cad_Msg_Modelo_Variavel` aponta o **modelo** (`ID_Msg_Modelo`), não a versão dele, porque o modelo aprovado no provedor não se edita: mudar texto ou variável é **cadastrar outro modelo**. Nada mais mudou.*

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
6. **Perguntas:** Q288-1 a Q288-18 **respondidas** (seção 6.1); **Q288-19** aberta, é do PicPay e não bloqueia (seção 6.2). **Sem bloqueio:** os dois motores só entram no dicionário quando você disser «consolidar».

# 2. As respostas sobre o eSocial

| Pergunta | Sua resposta | O que fica decidido |
|---|---|---|
| **Q270-8** | «Seguir com a recomendação, não importar nada da produção restrita» | **(a)** **Barrar todo evento com `tpAmb` diferente de 1** (2, 7, 8 e 9) nas **cinco tabelas** (S-1000, S-1005, S-1010, S-1020 e S-1070), com `xml_fora_do_esquema` e a mensagem «evento de ambiente de teste (`tpAmb` diferente de 1): não é o eSocial real». Vira a **RM10**. **Sem valor novo de enumeração e sem campo.** As amostras de produção restrita que você tem **não importam**. |
| **Q270-9** | «Correto» | **(a)** **Aceitar a alteração de S-1000 como primeira versão** quando o ERP não tem versão do empregador, com o aviso «inclusão não importada (envio pela Justiça do Trabalho ou histórico anterior ao ERP)». **Muda a RM3.** O dicionário **não** muda. |
| **Q270-10** | «Correto» | **Aprovadas as conferências do Anexo II** no S-1000 (natureza que não pode ser empregador; `classTrib` 70 e 85; administração pública só 80, 85 e 99; validade futura como **aviso**). Viram a **RM11**; as três primeiras barram só quando a natureza é conhecida. Sem campo novo. |
| **Q274-1** | «Correto» | **Aprovadas as conferências das Tabelas 12 e 22 no S-1020** (tipo de lotação × classificação; FPAS × classificação; tipo 08 = 680/0131; **aviso** para terceiros 0067, 0071 ou 0075 com vigência a partir de 05/2026), **guardadas em duas entidades de consulta com vigência**, não no código. Viram a **RL7** do documento 265. **Entra na próxima consolidação: 2 entidades e cerca de 10 campos.** Os campos exatos eu escrevo no desenho da consolidação. |

**Efeito prático:** a revisão 72 terá estas duas entidades de consulta (Q274-1) além do que for aprovado nas seções 3 e 4. A RM3, a RM10, a RM11 e a RL7 são regras de importação, e entram nos documentos 263 a 270 na mesma consolidação.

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

# 4. Motor de pagamento de loja (nº 63): PicPay, Celcoin e os outros meios

## 4.1 A ideia

Você explicou que, **para o comércio eletrônico, o PicPay é uma ferramenta importante** e que facilita implantar a loja. A leitura que fiz do **PicPay Business** em 23/11/2026 (R118, documento 250) vale aqui: ele é **cobrança de loja virtual**, não conta bancária. Por isso ele **não é plug-in do motor bancário**; ele é o **primeiro plug-in de um motor próprio de pagamento de loja**, que:

1. **cria a cobrança** de um pedido (Pix com QR Code e copia e cola, cartão e carteira PicPay);
2. **recebe o aviso de pagamento** (webhook) e **consulta** o que ficou sem aviso, porque o PicPay **não mostra reenvio nem assinatura** do aviso (R118);
3. **espera o repasse** e então **baixa o título** a receber do pedido, lançando a taxa como despesa (e a comissão, se houver);
4. **estorna** (total ou parcial);
5. **serve a outros meios** (a Celcoin já entra, e NuPay, Asaas, Mercado Pago e os demais depois) pela mesma estrutura, sem mudar os módulos.

## 4.2 O que a documentação do PicPay diz (v2, Q288-9)

Li em 07/12/2026 as páginas oficiais do **PicPay Business** (`developers-business.picpay.com`): **Pix, Checkout (gateway), Link de pagamento e Carteira**, com autenticação, webhook, estorno, sandbox e códigos de erro. **O que importa para o desenho:**

| Ponto | O que a documentação diz |
|---|---|
| **São quatro APIs** | Pix e Checkout usam o endereço `ecommerce-api.svcp…`; o Link de pagamento usa `…svc…` (**sem o p**); a **Carteira** é outra API (`api.picpay.com/ecommerce/v2`). Credenciais são geradas **por integração** no painel (Checkout, Link de pagamento). **Cada produto é um canal** (campo `Produto`) |
| **Autenticação** | OAuth2 `client_credentials`; token de **5 minutos**; o segredo aparece **uma vez**; ao gerar novo, o anterior é revogado em **7 dias**. A Carteira usa o `x-seller-token` |
| **Situações (por produto, sem lista completa)** | **Pix:** `PRE_AUTHORIZED` (não paga), `PAID`, `CANCELED`. **Checkout:** `AUTHORIZED`, `CAPTURED`, `PAID`. **Link:** `PAYED` (grafia da página), `REFUNDED`, `PARTREFUNDED`. **Carteira:** `created`, `expired`, `authorized`, `paid`, `refunded`, `chargeback` e a análise antifraude; a página também usa `pending` na criação. **Cada produto fala de um jeito**: o ERP guarda **o texto do provedor** e **a situação traduzida** |
| **Idempotência** | **Não consta em nenhum produto.** O que existe é o **identificador do lojista** (`merchantChargeId` no Pix e Checkout, `referenceId` na Carteira). **O ERP usa a sua `Chave_Idempotencia` como esse identificador** (PL3) |
| **Aviso (webhook)** | Endereço HTTPS fixo, sem parâmetros e sem IPv4; token no cabeçalho `Authorization` (exibido uma vez). Corpo do Pix: `data.status`, `data.amount`, `data.refundedAmount`, `data.merchantChargeId` e, por transação, **`pix.endToEndId`** (o código do Pix, que serve de **chave de conciliação**). **Retentativa e assinatura não constam.** **Carteira:** o aviso traz **só** `referenceId` e `authorizationId`; **o ERP consulta o status** depois e responde 200 |
| **Estorno** | **Pix pago:** total ou parcial. **Pix não pago:** o estorno **cancela a cobrança** e expira o QR (status `CANCELED`); se falhar, tentar de novo **depois de 3 minutos**. **Carteira:** total ou parcial (`authorizationId`, `amount` até o pago; vários parciais), **exige saldo** na conta do lojista e **desconta o cashback**; saldo de carteira volta quase na hora, **cartão de crédito leva dias** na fatura. **Códigos de devolução do Pix** incluem prazo vencido, valor acima do limite e limite diário do usuário |
| **Valor** | **Pix em centavos; Carteira em reais com decimal.** O adaptador converte; o ERP guarda em reais (19,4) |
| **Expiração** | **10 minutos** por padrão no Pix; na Carteira vai em `expiresAt` |
| **Cartão: retorno** | A documentação traz **tabelas de códigos de retorno por bandeira** (Abecs, Normativo 021, atualizado em 24/06/2025) e do PicPay, **com a coluna «permite nova tentativa»**. **O mesmo código aparece com mensagens e regras de repetição diferentes**: o código sozinho não decide (PL12) |
| **Sandbox** | Pix, Checkout e Link têm **ambiente de teste** (staging `ecommerce-api.svcp.ppay.me`; as páginas de credenciais de teste **não li**). **A Carteira não tem sandbox**: o teste é **em produção, sem custo**, e o pagamento pode ser estornado na hora |
| **Taxas e repasse** | **Não constam em nenhuma página oficial lida.** Páginas de terceiros trazem números, **que não uso** (podem estar desatualizados e dependem de contrato). **Q288-15** |

**Ainda não sei (versão 8, depois do documento 309):** a lista **oficial** e completa de situações do Pix e do Checkout, a **lista oficial** dos campos obrigatórios (os plug-ins mostram o que um módulo em uso envia, não a lista da documentação), a **retentativa** do aviso, os **limites** de valor do PicPay, **taxas** e **prazo de repasse**, e as páginas de credenciais de sandbox.

### 4.2.1 O que os plug-ins do PicPay fecharam em parte (documento 309; versão 8)

Leitura de módulos de terceiros em uso (um novo, no endereço `checkout-api`, e um antigo, da carteira); **não é a documentação oficial**. **Sem campo novo.**

| Situação do provedor | Efeito na `Situacao` do ERP | Observação |
|---|---|---|
| `PAID`, `completed` (carteira) | `paga` | `completed` é tratado como `paid` pelo módulo antigo |
| `PRE_AUTHORIZED`, `created`, `analysis` (carteira) | `aguardando_pagamento` | Cobrança criada e não paga; `created` e `analysis` não mudam o pedido |
| `CANCELED`, `DENIED`, `expired` | `cancelada` (ou `expirada` no `expired`) | Cobrança expirada não recebe pagamento (PL6) |
| `ERROR` | `falhou` | O módulo novo não trata; o ERP registra e deixa a nova tentativa para a regra do meio (PL12 no cartão) |
| `PARTIAL` | **`alertar`**, sem mudar a situação | O módulo novo não trata; a tradução fica em aberto até o PicPay dizer o que ele significa (leitura minha) |
| `REFUNDED` | `estornada` ou `estornada_parcial`, conforme `refundedAmount` | Mesmo caminho do estorno e do cancelamento |
| `CHARGEBACK` | `estornada` com alerta | Estorna o pedido |

**Expiração do Pix:** o campo diz «igual ou maior que **600 segundos**», padrão 600. O parâmetro `pgto_loja_expiracao_minutos` (10) **não pode ficar abaixo de 10** num canal Pix do PicPay (leitura minha; o driver rejeita o cadastro). **Autenticação do aviso:** o módulo novo confirma o **token** no cabeçalho e a **ausência de assinatura** (PL do documento): quem autentica é o token e a **reconsulta** do status. A **retentativa** do aviso **não fecha**.


## 4.3 Entidades propostas (8, v5)

**`Cad_Pgto_Loja_Canal`** (mestre, com vigência, 21 campos, v2): o canal de pagamento da empresa (segue o molde de `Cad_Conta_Bancaria_Canal`).

| Campo | Regra |
|---|---|
| `ID_Pgto_Loja_Canal`, `ID_Pgto_Loja_Canal_Versao` | Identidade e chave da versão (2) |
| `ID_Empresa` | A empresa que recebe |
| `ID_Provedor` | `Cad_Classe_Sistema`, domínio `provedor_pagamento_loja` ({picpay, celcoin}, aberto); define o plug-in |
| `Produto` | **v2.** {pix, checkout, link_pagamento, carteira, boleto_pix, cartao_avulso}: **cada API do provedor é um canal** (o PicPay tem quatro; a Celcoin tem cobrança com boleto e Pix e cobrança no cartão) |
| `ID_Conta_Bancaria_Canal` (opcional) | **v2.** A Celcoin já é canal do **motor bancário** (documento 250, seção 3.18.5): este campo **aponta o mesmo canal** (credencial e certificado mTLS), para **não duplicar segredo** (Q288-13) |
| `Ambiente` | {homologacao, sandbox, producao} |
| `Client_Id` | Identificador público da aplicação (texto 100) |
| `ID_Segredo_Client` | Cofre: o segredo do cliente (OAuth) |
| `ID_Segredo_Callback` | Cofre: o token do aviso de pagamento (exibido uma vez) |
| `ID_Segredo_Vendedor` (opcional) | Cofre: o `x-seller-token` da carteira |
| `Url_Base_Api`, `Url_Token_Autenticacao`, `Url_Webhook_Erp` | Endereços (a URL do aviso **sem parâmetros**, regra do PicPay) |
| `ID_Conta_Bancaria` (opcional) | A conta onde o repasse cai (`Cad_Conta_Bancaria`) |
| `Expiracao_Minutos` | Validade da cobrança; padrão 10 (o parâmetro `pgto_loja_expiracao_minutos` é o valor inicial) |
| `Situacao` | {ativo, suspenso, encerrado} |
| `Data_Expiracao_Credencial` (opcional) | Alimenta o aviso de vencimento (parâmetro do documento 285) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

**`Cad_Pgto_Loja_Taxa`** (com vigência, 12 campos, v2): taxa **e comissão** por **tipo de operação**, com prazo de repasse, **parâmetro e não código** (D-N752). `ID_Pgto_Loja_Taxa`, `ID_Pgto_Loja_Canal`, `ID_Tipo_Operacao` (**v4**: referência a `Cad_Classe_Sistema`, domínio aberto `tipo_operacao_provedor`, valores iniciais pix_cobranca, boleto_pix, cartao_credito, cartao_debito, carteira, pagamento_conta, recarga; **troca o campo `Meio` da versão 2**), `Natureza` (**v2**: {taxa_cobrada, comissao_recebida}), `Percentual_Taxa`, `Valor_Fixo_Taxa` (**percentual, valor fixo ou os dois**, como você disse na Q288-12), `Prazo_Repasse_Dias`, `Parcelas_Maximas` (opcional), `Situacao_Valor` {provisorio, confirmado} e a vigência (3). **Os valores são do contrato de cada empresa com cada provedor** (Q288-15: não existe padrão): o canal é **por empresa**, então a tabela de taxas também, e **o ERP não traz valor inicial**: a carga é **vazia** e o usuário cadastra o contrato dele, com `Situacao_Valor` `provisorio` até conferir. Na Celcoin, a **comissão** fica numa linha de `Natureza` = `comissao_recebida`, **uma por tipo de operação** (Q288-12). O `Percentual_Taxa` e o `Valor_Fixo_Taxa` valem para as duas naturezas.

**`Cad_Comissao_Titularidade`** (com vigência, 11 campos, **v5**, Q288-17): **de quem é a comissão**, por **regra**, **nunca fixo no código** (D-N752). Você disse que a comissão pode ficar com a Mlegate **ou** com o cliente, e que isso não pode ficar fechado: a regra diz, **para cada cliente, tipo de operação e canal**, quem fica com ela.

| Campo | Regra |
|---|---|
| `ID_Comissao_Titularidade` | Identificador |
| `ID_Empresa` | A empresa que apura (a Mlegate, em regra) |
| `ID_Empresa_Origem` (opcional) | O **cliente** a que a regra se aplica; **vazio = vale para todos** |
| `ID_Pgto_Loja_Canal` (opcional) | O canal; vazio = todos os canais |
| `ID_Tipo_Operacao` (opcional) | O tipo de operação (o mesmo domínio da taxa); vazio = todos |
| `Titular` | {empresa, cliente, dividida}: **quem fica com a comissão** |
| `Percentual_Parte_Cliente` (opcional) | De 0 a 100; **obrigatório quando `dividida`**; vale 100 quando `cliente` e 0 quando `empresa` |
| `Credito_Cai_Em` (opcional) | {empresa, cliente}: **em que conta o provedor credita**; só vale com `Titular` = `cliente` (nos outros casos o crédito cai na Mlegate) |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

**Qual regra vale (precedência).** Vence a regra **mais específica**: o **cliente** pesa mais, depois o **tipo de operação**, depois o **canal**. Duas regras com a mesma combinação **não podem ter vigências que se cruzam**. **Sem nenhuma regra**, vale o parâmetro `comissao_titular_padrao` (valor inicial `empresa`, **provisório**), que é **a regra de reserva**, não uma trava.

**`Mov_Comissao_Parceria`** (23 campos, **v6**, Q288-12, Q288-16, Q288-17 e Q288-17 (b)): **a apuração da comissão**, uma linha por operação que gera comissão. Serve aos três caminhos que você citou: a **loja** do cliente do ERP, o **pagamento de contas e a recarga** feitos pela Celcoin e as **operações financeiras dos clientes de BPO**.

| Campo | Regra |
|---|---|
| `ID_Comissao_Parceria` | Identificador |
| `ID_Empresa` | A empresa que **apura** a comissão (a Mlegate, em regra); **de quem é** a comissão diz o `Titular_Aplicado` |
| `ID_Empresa_Origem` (opcional) | A empresa **cliente** que gerou a operação (o cliente de BPO que está no ERP); vazio quando a operação veio de **cliente de fora**, por importação do relatório do provedor |
| `ID_Pgto_Loja_Canal` | O canal (provedor e conta) |
| `Origem_Tipo` + `ID_Origem` (opcional) | {cobranca_loja, mensagem_banco, pagamento_conta, recarga, relatorio_provedor, outro}: a cobrança (`Mov_Pgto_Loja_Cobranca`), a mensagem do banco (`Mov_Banco_Mensagem`, do motor bancário) ou o item importado |
| `ID_Tipo_Operacao` | O tipo (o mesmo domínio da taxa) |
| `Competencia` | Mês de apuração (data com dia 1) |
| `Data_Operacao` | Quando a operação aconteceu |
| `Valor_Base` | O valor da operação (19,4) |
| `Percentual_Aplicado`, `Valor_Fixo_Aplicado` (opcionais) | O que valia na data da operação, **copiado da taxa vigente**; o histórico não muda se a tabela mudar |
| `Valor_Comissao_Prevista` | **Calculado**: base vezes o percentual, mais o valor fixo |
| `Situacao` | {prevista, creditada, creditada_parcial, divergente, sem_credito, cancelada} |
| `Valor_Comissao_Creditada`, `Data_Credito` (opcionais) | O que **entrou de fato** e quando; **a data não tem prazo conhecido** (Q288-12) |
| `Origem_Valor` | {tabela_do_contrato, informado_pelo_provedor}: se a previsão veio da tabela cadastrada ou do próprio extrato da Celcoin |
| `ID_Operacao_Externo` (opcional) | **v6.** O identificador da operação **no extrato do provedor** (texto 80); é o que liga a linha do extrato à operação (PL18) |
| `Titular_Aplicado` | **v5.** {empresa, cliente, dividida}: **copiado de `Cad_Comissao_Titularidade` na data da operação**; o histórico não muda se a regra mudar |
| `Credito_Cai_Em_Aplicado` | **v5.** {empresa, cliente}: a conta em que o crédito cai (copiado da regra) |
| `Percentual_Parte_Cliente_Aplicado` (opcional) | **v5.** A parte do cliente na data da operação (copiada da regra) |
| `Valor_Parte_Cliente` (opcional) | **v5. Calculado:** a parte do cliente, sobre o **valor creditado** quando houver, e sobre o previsto antes disso. **A parte da Mlegate é a diferença** e não é guardada |
| `ID_Titulo_Repasse_Cliente` (opcional) | **v5.** O **título a pagar** (`Mov_Titulo`) gerado para o cliente quando o crédito cai na conta da Mlegate (PL17) |

`Valor_Comissao` na cobrança passa a ser um **campo calculado** a partir desta entidade.

**`Mov_Pgto_Loja_Cobranca`** (28 campos, v2): a cobrança.

| Campo | Regra |
|---|---|
| `ID_Pgto_Loja_Cobranca`, `ID_Empresa`, `ID_Pgto_Loja_Canal` | Identidade, empresa e canal |
| `Origem_Tipo` + `ID_Origem` | {pedido_venda, titulo, outro} |
| `ID_Pedido_Venda`, `ID_Titulo` (opcionais) | O pedido (`Mov_Pedido_Venda`) e o título (`Mov_Titulo`) |
| `ID_Participante` (opcional) | O pagador |
| `Meio` | {pix, cartao_credito, cartao_debito, carteira, boleto_pix} |
| `Valor_Cobranca` | Valor cobrado (19,4) |
| `Chave_Idempotencia` | Texto 80, **única**. **É o identificador do lojista** que vai ao provedor (PicPay `merchantChargeId` ou `referenceId`, Celcoin `ClientCode`) |
| `ID_Cobranca_Externo` | O identificador no provedor |
| `Situacao` | **v2:** {criada, aguardando_pagamento, paga, repassada, expirada, cancelada, estornada_parcial, estornada, falhou}. **`paga` = o provedor confirmou; `repassada` = o dinheiro chegou** (PL5) |
| `Situacao_Provedor` | O texto que o provedor devolveu (60) |
| `Data_Criacao`, `Data_Expiracao`, `Data_Pagamento` | As três datas (a última opcional) |
| `Valor_Pago`, `Valor_Taxa`, `Valor_Liquido` (opcionais) | O que o provedor informou |
| `Valor_Estornado`, `Valor_Comissao` (opcionais) | **v2.** O acumulado estornado (o aviso do PicPay traz `refundedAmount`) e a **comissão recebida** (Celcoin; Q288-12) |
| `End_To_End_Id` (opcional) | **v2.** O código do Pix (`endToEndId`): é a **chave para conferir o repasse** no extrato do banco |
| `Pix_Copia_Cola`, `Url_Pagamento` (opcionais) | **Devolvidos pelo provedor, nunca recalculados** (como a linha digitável do boleto, R75) |
| `ID_Titulo_Baixa` (opcional) | A baixa feita no título, **no repasse** (PL5) |
| `Data_Repasse_Prevista`, `Data_Repasse` (opcionais) | A prevista (pela taxa vigente) e a **real** (v2) |

**`Mov_Pgto_Loja_Evento`** (9 campos, **trilha `nenhum`**): cada aviso e cada consulta, ligado à cobrança (`ID_Pgto_Loja_Cobranca`), com `Tipo_Evento` {aviso, consulta}, `Situacao_Recebida` (texto 60), `Data_Evento`, `Data_Recebimento`, `Corpo_Bruto`, `Token_Valido` e `Processado`.

**`Mov_Pgto_Loja_Estorno`** (12 campos, v2): `ID_Pgto_Loja_Estorno`, `ID_Pgto_Loja_Cobranca`, `Valor_Estorno`, `Motivo`, `Situacao` {solicitado, concluido, recusado}, `ID_Estorno_Externo`, `Chave_Idempotencia`, `Data_Solicitacao`, `Data_Conclusao` (opcional), `ID_Usuario_Solicitante`, `Codigo_Retorno` (opcional, **v2**: o motivo de recusa do provedor, como prazo vencido ou limite) e `ID_Titulo_Baixa_Estorno` (opcional, a reversão da baixa).

**`Cad_Pgto_Loja_Retorno`** (com vigência, 10 campos, **v2**): a **tabela de códigos de retorno** que o provedor devolve (cartão por bandeira, Pix, devolução). `ID_Pgto_Loja_Retorno`, `ID_Provedor`, `Meio`, `Codigo` (texto 20), `Mensagem` (texto 200), `Tipo` {aprovado, recusado, erro, devolucao}, `Permite_Nova_Tentativa` (booleano, opcional) e a vigência (3). **A chave é provedor, meio, código e mensagem**, porque o mesmo código repete com outra regra (seção 4.2). **Carga provisória a partir das tabelas do provedor**, não valores digitados no código (D-N752).

## 4.4 Regras propostas

- **PL1 (cartão nunca entra no ERP).** O ERP **nunca recebe nem grava** número de cartão, validade ou código de segurança. Cartão só pelo **lightbox ou redirecionamento** do provedor (o checkout transparente colocaria a loja no escopo de segurança dos dados de cartão; Q288-7).
- **PL2 (a cobrança nasce do pedido).** A cobrança só nasce de um **pedido de venda confirmado** (ou de um título). **Valor, pagador e origem** vêm do pedido; a loja não escolhe.
- **PL3 (idempotência).** Pedir de novo a mesma cobrança devolve a existente (`Chave_Idempotencia` única). O ERP **cria a chave**, já que o PicPay não mostra idempotência (R118).
- **PL4 (aviso mais consulta).** O pagamento vale por **aviso** (com o token do cofre conferido) **ou por consulta**. Cobrança `aguardando_pagamento` é **consultada** até a expiração; **nunca se baixa título só pelo que a loja diz**.
- **PL5 (o título fica em aberto até o repasse; v2, Q288-11).** **Cobrança `paga` não baixa o título**: o provedor **confirmou**, mas o dinheiro **ainda não chegou**. O título **continua a receber** até o **repasse**. Quando o repasse chega (aviso do provedor, como o `charge-in` da Celcoin, ou lançamento no extrato conferido pelo `End_To_End_Id`), a cobrança vira `repassada` e **baixa o título** (`Mov_Titulo_Baixa`). **A taxa entra como despesa nesse momento** e, se houver, **a comissão como receita** (Q288-12). Pagamento **diferente do cobrado** (maior ou menor) **não baixa sozinho**: vai para análise. *Como a despesa é lançada na baixa (a baixa tem `Valor_Baixado`, desconto, juros e `Valor_Financeiro`, mas nenhum campo de tarifa) eu confiro na consolidação, sem campo novo se for possível.*
- **PL6 (expiração).** Cobrança **expirada** não recebe pagamento; pagamento tardio que chegar vira **análise** (devolver ou nova cobrança).
- **PL7 (estorno).** Estorno **total ou parcial** só **depois de paga**, passa pela **régua de aprovação** (motor nº 6) acima de um valor (parâmetro). **Antes do repasse** (v2) o estorno só cancela a cobrança, **sem baixa a reverter**; **depois do repasse** ele **reverte a baixa** do título. A soma dos estornos **não passa** do valor pago.
- **PL8 (repasse; v2).** O repasse esperado é calculado pela taxa vigente (`Data_Repasse_Prevista`) e **conferido contra o extrato** da conta que recebe: no Pix, pelo **`End_To_End_Id`**. O PicPay **não tem extrato pela API** (R118): a conferência é **pelo banco que recebe** ou manual. **Cobrança `paga` há mais tempo que o prazo da taxa e sem repasse** entra na **lista de pendências** da Tesouraria.
- **PL9 (credencial).** A credencial gira **sem parar a loja**: a nova entra em vigência e a antiga vale até o fim da vigência (o PicPay revoga a antiga 7 dias depois da nova). Segredo **só no cofre**.
- **PL11 (molde comum dos provedores; v2, Q288-9).** Os cinco provedores lidos (PicPay, Celcoin, Asaas, Mercado Pago, Pagar.me, mais a Stripe) **concordam em quatro pontos**, e o desenho os usa: **(a)** **nenhum documenta idempotência de forma geral**, então a chave é **nossa** (PL3); **(b)** o **aviso pode chegar duplicado ou não chegar**, então **toda cobrança tem consulta de status** depois do aviso (PL4) e o aviso é processado **uma vez por identificador de evento**; **(c)** a **validação do aviso varia** (token, lista de IPs, nada documentado), então ela é **do plug-in**, não do motor; **(d)** o **estorno** existe, mas as regras variam (parcial, prazo, saldo), então o motor **pergunta ao plug-in** o que o provedor aceita.
- **PL12 (nova tentativa de cartão; v2).** Cartão **recusado** só tenta de novo se a **`Cad_Pgto_Loja_Retorno`** do provedor, para aquele meio, código e mensagem, tiver `Permite_Nova_Tentativa` verdadeiro.
- **PL13 (sem sandbox; v2).** A **Carteira do PicPay não tem ambiente de teste**: o teste é em produção. O canal da Carteira só é ativado **com o usuário ciente** (o cadastro mostra o aviso) e o teste usa **valor mínimo**, estornado em seguida. Os outros produtos testam em `sandbox`.
- **PL14 (comissão só vale quando entra; v4, Q288-12).** A comissão **prevista** (`Valor_Comissao_Prevista`) é **controle**, **não lançamento**. A **receita** da comissão (a **parte da Mlegate**, PL17) só é **reconhecida quando o crédito chega** (`creditada`), como você fez com a taxa (que entra no recebimento): como **não há data para o crédito**, o regime é de **caixa**. O crédito é identificado no **extrato de comissão** do provedor, **linha a linha** (PL18); **valor diferente do previsto** vira `divergente`; previsão **sem crédito** há mais que o prazo do parâmetro `comissao_prazo_alerta_dias` (valor inicial 60, provisório) vira **alerta** para a Tesouraria, **sem lançamento**.
- **PL15 (qualquer caminho; v4, Q288-16).** A apuração **não depende do caminho**: loja do cliente do ERP que escolheu a Celcoin, pagamento de contas e recarga, ou operação financeira de cliente de BPO. **Todas gravam** `Mov_Comissao_Parceria`; o **tipo de parceria** (indicação, integrador, solution partner) **é do contrato**, que a Mlegate **ainda não tem**, por isso **não há campo para ele** (se o contrato pedir, entra depois). **Incentivar o uso da Celcoin** é decisão comercial: o ERP **só registra**.
- **PL16 (dado do cliente; v4).** A operação de **cliente de BPO** ou de **cliente do ERP** só chega à apuração **se o contrato com o cliente permitir** (a Mlegate vê, daquele cliente, o tipo, o valor e a data da operação, para conferir a comissão). Q288-17 (c).
- **PL17 (de quem é a comissão; v5, Q288-17).** **A titularidade é regra, não código.** A comissão pode ser **da Mlegate, do cliente ou dividida**, por cliente, tipo de operação e canal, **com vigência** (`Cad_Comissao_Titularidade`); a regra vigente na data da operação é **copiada** para `Mov_Comissao_Parceria` (`Titular_Aplicado` e as duas colunas seguintes). Como cada caso é tratado quando o crédito chega: **(1) `empresa`**: o valor todo é **receita da Mlegate** (PL14); **(2) `cliente`, crédito na conta do cliente**: o dinheiro **não passa pela Mlegate**, e a apuração **só registra**, para conferência, **sem receita e sem título**; **(3) `cliente`, crédito na conta da Mlegate**: o valor **não é receita** da Mlegate, é **valor a repassar**, e o ERP gera um **título a pagar** ao cliente (`Mov_Titulo`, pelo Contas a pagar) por `Valor_Parte_Cliente`, gravado em `ID_Titulo_Repasse_Cliente`; **(4) `dividida`**: o crédito cai na Mlegate, **só a parte da Mlegate é receita** e a parte do cliente segue o caso (3). **Mudar a regra** vale **daí para a frente** (nova vigência) e **não reescreve** a apuração já feita. A regra usa a permissão `gerir_pagamento_loja`, sem permissão nova. A **contabilidade do cliente** (a receita dele, se ele também usa o ERP) **não é do motor**: segue o fluxo financeiro dele.
- **PL18 (extrato de comissão; v6, Q288-17 (b)).** A Celcoin **envia um extrato com as operações e os valores da comissão**. **Cada linha do extrato** é ligada à operação da apuração pelo `ID_Operacao_Externo` ou, **na falta dele**, pelo **tipo, data e valor da operação**. **Resultado de cada linha:** valor igual ao previsto → `creditada`; **valor diferente** → `divergente` (o valor do extrato vai para `Valor_Comissao_Creditada` e a diferença fica à vista); **valor menor que o previsto sem outra explicação** → `creditada_parcial`; **linha sem operação correspondente** → **nova linha** de apuração com `Origem_Tipo` = `relatorio_provedor` e `Origem_Valor` = `informado_pelo_provedor` (é o caso de operação de cliente de fora do ERP); **operação prevista sem linha no extrato** segue como `prevista` até o prazo do parâmetro `comissao_prazo_alerta_dias` e depois vira `sem_credito` com alerta (PL14). **Como o extrato chega** (arquivo por e-mail, portal ou API) **fica para quando houver contrato**: o desenho só exige que cada linha traga **operação, tipo e valor**. O extrato recebido é **guardado inteiro no GED** (motor nº 9) como prova da conferência.
- **PL10 (fiscal).** O meio de pagamento da **nota fiscal** (grupo de pagamento da NF-e) sai da cobrança **paga**. **Leitura minha, a conferir** nos documentos 232 e 241 antes de aplicar (Q288-10).

## 4.5 A Celcoin como meio de pagamento (v2)

Você pediu a Celcoin **como meio de pagamento, porque ela tem comissionamento para quem usa**. **A Celcoin já está no documento 250 (seção 3.18.5) como driver de agregador do motor bancário** (conta BaaS, cobrança, pagamento de contas, Pix e TED). **Aqui ela entra pelo lado de receber de clientes.** O que li (páginas oficiais, `developers.celcoin.com.br`, 07/12/2026; parte veio de cópia armazenada de 10 a 30/11/2026):

| Ponto | O que a documentação diz |
|---|---|
| **Meios** | **Pix cobrança** (QR dinâmico imediato, QR dinâmico com vencimento e QR estático; exige **chave Pix** na conta BaaS, e CNPJ, e-mail e telefone **não** servem como chave), **boleto com Pix** (BolePix: `pix.transactionId` e `pix.emv`), **cobrança avulsa no cartão** (criar, listar, editar, retentar, estornar, cancelar, capturar) |
| **Situações do boleto/cobrança** | `ERROR`, `PENDING`, `PROCESSING`, `CONFIRMED` (**o dinheiro foi creditado**) e `CANCELED` |
| **Eventos** | `charge-create`, `charge-paid` (baixa operacional), **`charge-in` (o repasse creditado na conta)**, `charge-canceled`, `charge-expired`, `charge-occurrence` (valor divergente). Na rota nova de aviso: `baaspay-transaction-updateStatus` e outros |
| **Idempotência** | **Não há cabeçalho geral**; o nome do campo **varia por API** (`ClientCode` no BaaS e no Pix; `externalNSU` no pagamento de contas). Em erro 500, repetir com o **mesmo código** ou consultar o status |
| **Estorno** | Cartão: total ou parcial (`valueToReverse` opcional; sem ele, estorna tudo). Pix: **devolução** existe (página não lida). Boleto: **cancelamento**, sem estorno |
| **Autenticação e teste** | OAuth2 (`/v5/token`) **e mTLS obrigatório**; sandbox próprio; **há credenciais de teste nas páginas, que não foram copiadas** |
| **Aviso (webhook)** | O corpo traz `confirmHash` (**como validar não está descrito**); a Celcoin manda de **IPs fixos** (que ela diz poder mudar); a resposta tem de vir em **5 segundos**; em falha, **5 novas tentativas em cerca de 48 horas** |
| **Split** | Existe (boleto/cobrança e Pix cash-in); **não li** |
| **Liquidação** | **Não achei o prazo.** O evento `charge-in` marca o **crédito na conta** |
| **Comissionamento (v3, seis páginas que você mandou)** | **Vem das parcerias, não da API.** *Business Partner*: comissão e benefícios por **indicar clientes** (percentual não consta). *Solution Partner*: **não recebe comissão**; define o preço ao cliente final com **spread próprio** sobre a Celcoin. *Integradores*: remuneração **«por cada operação»** em pagamento de contas e tributos, recarga de celular e créditos de plataformas; a **tabela é enviada pelo comercial**. *Assessoria de cobrança*: percentual sobre o **valor recebido** das parcelas em cobrança, por faixa de atraso e regra (módulo de crédito, configurado no painel). *Correspondente bancário*: pago **pela instituição contratante**, não pela Celcoin, e **não pode ser cobrado do cliente**. **Não constam:** percentuais, quando e como a comissão é creditada, nem API de comissão. A página «Listar taxas» (grade contratada) segue sendo o que a API mostra |

**Efeito no desenho (v4):** **(1)** a Celcoin é um plug-in do motor de pagamento de loja, **com o mesmo canal** do motor bancário (Q288-13, sim); **(2)** a **taxa e a comissão** são linhas de `Cad_Pgto_Loja_Taxa` **por tipo de operação**, percentual, valor fixo ou os dois (Q288-12); **(3)** a **comissão** é apurada em `Mov_Comissao_Parceria`, **por qualquer caminho** (Q288-16) e só vira receita **quando o crédito chega** (PL14), **da parte de quem for o titular** (PL17, v5); **(4)** o aviso `charge-in` continua sendo o **repasse** que baixa o título (PL5); **(5)** o **spread de Solution Partner** é **preço** da Mlegate, e a **comissão de assessoria de cobrança** (carteira de crédito) **fica fora**. **Sem o contrato**, nenhum valor de comissão vem pronto: **carga vazia**.

## 4.6 Os outros meios pesquisados (v2, Q288-9)

Você pediu «pesquisar o que mais tem». Li a documentação oficial de **Asaas, Mercado Pago, Pagar.me e Stripe**, **só para dar forma à camada de plug-in** (PL11); **nenhum entra agora**. Resumo do que consegui ler (o que não achei está marcado):

| Provedor | Autenticação | Situações | Estorno | Teste |
|---|---|---|---|---|
| **Asaas** | Chave no cabeçalho `access_token` | `PENDING`, `RECEIVED`, `CONFIRMED`, `OVERDUE`, `REFUNDED` e mais dez (chargeback, análise de risco, cobrança judicial) | Total ou parcial; **cartão até 10 dias úteis**; **taxas não devolvidas** | `api-sandbox.asaas.com`, com ações que simulam pagamento e chargeback |
| **Mercado Pago** | Access Token (servidor) e Public Key (tela) | `status` mais `status_detail` (`processed`, `action_required`, `refunded` e outros) | Total (corpo vazio) ou parcial; **prazo de 180 dias**; exige saldo | Credenciais de teste |
| **Pagar.me** | Chave secreta (Basic) | Eventos `charge.paid`, `charge.refunded` e outros; **lista completa não achada** | **Não li** | Chaves de teste |
| **Stripe** | Chave secreta (Basic) | Não li a lista | **Pix:** total ou parcial, em **90 dias** | Modo de teste |

**Pontos de atenção:** o **Asaas** diz que o aviso é **«pelo menos uma vez»** (pode duplicar) e manda usar o `id` do evento como idempotência; o **Pagar.me** tem reenvio configurável do aviso; **taxas públicas só da Stripe** (Pix 1,19%; cartão nacional 3,99% mais R$ 0,39; Pix liquida em até dois dias úteis, e o Pix da Stripe passa por parceiro). **Não li:** a página de aviso do Mercado Pago (o servidor deles respondeu com erro), os avisos e a idempotência da Stripe, o estorno do Pagar.me, as tarifas do Asaas.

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

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q288-19** | **Qual rota do PicPay a Mlegate contrata:** o «Arranjo Aberto» (`checkout-api`) ou o PicPay Business (`ecommerce-api`)? Ou são o mesmo produto visto em datas diferentes? (Documento 309.) | **Aprovada como pergunta em 10/12/2026 (D-N863).** É pergunta ao **PicPay** (gerente ou portal). **Não muda o desenho:** o motor tem um plug-in por provedor e o endereço entra em `Url_Base_Api`; enquanto não houver resposta vale o desenho do documento (Pix, Checkout e Carteira, cada produto um canal) |

A carga do fuso horário (Brasil por estado e os países que você indicar) segue com a recomendação, sem pergunta nova.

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
| **D-N785** | **Respostas de 07/12/2026:** **Q288-17 (b)** (a Celcoin envia um extrato com as operações e os valores da comissão), **Q288-17 (c)** e **Q288-18** (recomendações). **Documento 288, versão 6:** conferência da comissão **operação por operação** (PL18), `ID_Operacao_Externo` (23 campos na apuração), extrato guardado no GED; **sem pergunta aberta**; **16 entidades, 236 campos e 1.612 tabelas físicas** (estimativa). No documento 289, as **Q289-9 a Q289-12** também foram aprovadas pelas recomendações. Nada aplicado. |
| **D-N786** | **«consolidar» de Alberto (07/12/2026; documento 290, revisão 72).** O desenho deste documento **entrou no dicionário**: **16 entidades e 235 campos** (8 do motor de mensagens na Fase 0, seção 45, e 8 do pagamento de loja na Tesouraria, seção 17), 3 domínios novos, `token_api` no cofre, 4 ações de permissão e 8 parâmetros provisórios. **A contagem de 236 campos estava 1 acima:** o modelo de mensagem (`Cad_Msg_Modelo`) tem **16 campos**, não 17 (o total do motor de mensagens é **109**, não 110). Medido pelo programa de auditoria. |
| **D-N863** | **«Consolidar» de Alberto (10/12/2026), «Aprovar tudo e gerar 250 v54».** A **versão 8** deste documento grava a leitura dos plug-ins do PicPay (documento 309): cinco situações novas traduzidas, a expiração mínima de 10 minutos do Pix e a **Q288-19**. **Nenhuma entidade e nenhum campo novo** (revisão 80, documento 314). |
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
