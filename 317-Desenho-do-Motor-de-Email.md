# Desenho do Motor de E-mail — Documento 317

*Mlegate · ERP · Dicionário de dados · 11/12/2026 · versão 1*

*Versão 7 (11/12/2026): você respondeu **«sim, faça esta revisão»** e **«Q317-6 - Seguir com as orientações»** (D-N879). **Q317-6 respondida:** a revisão do motor de WhatsApp está no **documento 318** (proposta, nada alterado). **Neste documento:** a **FE1** (folha) passa a valer para **todos os canais** (e-mail e WhatsApp) e ganha a **FE5** e a **FE6** do 318 na seção 5.2. **Não há pergunta aberta no 317** (Q317-1 a Q317-6 respondidas). Contagem igual: 7 entidades e 111 campos.*

*Versão 6 (11/12/2026): você escreveu **«no módulo de Folha não permitirmos colocar o holerite ou dados sensíveis como anexo no e-mail, não no motor de e-mail; a regra de dados sensíveis neste caso tem que ser na origem, não no módulo de envio (Mensageiro); as regras sempre têm que estar no emissor, e nunca no mensageiro»** (D-N878). **Isto é um princípio, e eu o aplico a todo o documento** (seção 3.1): o motor **só confere o que é técnico do canal** (conta, anexo existe e confere, tamanho do fornecedor, endereço bem formado) e **registra** o que o emissor declara; **toda regra de negócio ou legal fica no módulo que pede**. **Mudanças:** (1) **ME14** passa a ser uma **regra da folha**, no módulo da folha: não permite holerite nem dado sensível como anexo de e-mail (cartão de Natal e documento para assinatura continuam permitidos); (2) **ME4 deixa de barrar**: o motor **registra** a base do envio e o consentimento, **não julga**; (3) **retirada** a lista de extensões bloqueadas (parâmetro `email_extensoes_bloqueadas`) do motor; (4) **seção 5.2 nova**: as regras que ficam em cada emissor; (5) **Q317-6 nova**: o mesmo princípio **atinge o motor de WhatsApp do documento 288** (MS1, MS3, MS4, MS6), que **já está no dicionário**. Contagem igual: 7 entidades, 111 campos. Nada aplicado.*

*Versão 5 (11/12/2026): você respondeu **«Q317-5 - Seguir com a recomendação»** (D-N877). **Q317-5 aprovada:** na dúvida se a conta aceitou o envio, o motor **passa à reserva** e o destinatário **pode receber a mensagem duas vezes** (ME17): **entre perder e duplicar, duplica**. **Não há mais pergunta aberta neste documento** (Q317-1 a Q317-5 respondidas). Contagem igual: 7 entidades, 111 campos. Falta só o «consolidar». Nada aplicado.*

*Versão 4 (11/12/2026): você respondeu **«Q317-4 - Não pode bloquear anexo da folha, pois pode mandar tipo um cartão de natal, algum documento para assinatura eletrônica»** (D-N876). **Q317-4 respondida contra a minha recomendação, e eu ajusto:** o motor **não barra** o pedido da folha que traga anexo. A **ME14** deixa de ser um bloqueio: o conteúdo e os anexos da folha são **do módulo da folha**, como em qualquer outro caso (ME1). Retirei o código de bloqueio `dado_sensivel_folha` e a linha «sem anexo» do caso do holerite (seção 5.1). **Contagem igual** (7 entidades, 111 campos). **Resta só a Q317-5.** Nada aplicado.*

*Versão 3 (11/12/2026): você respondeu **«Q317-2 - Isto tem que ter toda a configuração, cada hora pode ser um, e em alguns casos podemos ter mais de uma via de envio, uma redundância de fornecedor de correio eletrônico»** e **«Q317-3 - Seguir com a recomendação»** (D-N875). **Q317-3 aprovada:** o motor atende **só o envio transacional**; a comunicação comercial por e-mail fica fora. **Q317-2 respondida, e o desenho cresce:** (1) a **conta emissora ganha a configuração completa** (autenticação por senha, chave de API ou **OAuth**, tempo limite, endereço de retorno de erro, cópia oculta fixa, rodapé, limites por hora e por dia, regra de pausa); (2) **cada caso pode usar um fornecedor diferente** e **mais de uma via** com **redundância**: duas entidades novas, **`Cad_Email_Rota`** (quais contas atendem cada caso, em ordem) e **`Mov_Email_Tentativa`** (cada tentativa, por conta); (3) regras **ME15 a ME17** (rota e reserva, pausa da conta, duplicar em vez de perder). **Agora são 7 entidades e 111 campos.** **Q317-5 nova** (duplicar em vez de perder). Continuam abertas **Q317-4** e **Q317-5**. Nada aplicado.*

*Versão 2 (11/12/2026): você respondeu **«Q317-1 - Texto vem do módulo que está gerando o e-mail, pois para cada caso pode ser uma regra; por exemplo, pode sair um e-mail da folha de pagamento para o colaborador informando que seu holerite já está disponível para visualização; outro caso vai sair do faturamento, enviando o XML da nota para o cliente; entre outras possibilidades de cada módulo»** (D-N874). **Q317-1 respondida:** o texto é **do módulo que gera o e-mail**, como eu recomendava: **não há modelo de texto cadastrado no motor** (a regra de cada caso mora no módulo). Mudanças: ME1 ganha os **dois exemplos seus** (seção 5.1); **ME14 nova** (o aviso da folha só avisa, leitura minha); `Origem_Tipo` ganha `folha_pagamento` (valor, não campo); **Q317-4 nova**. Contagem de campos **igual** (76). Nada aplicado.*

*Você respondeu «Q316-5 a 7: seguir com a recomendação. **Terá que ter um motor próprio para envio dos e-mails, considerando que vai ter que receber o texto do e-mail e anexo para cada caso e o cadastro do emissor do e-mail**» (D-N870). Este documento **propõe o desenho desse motor**. É **proposta**: **nada foi aplicado ao dicionário** (continua a revisão 80). Tudo que digo sobre o que o dicionário tem é **leitura minha**; **«não achei» não quer dizer que não existe**. Os nomes e os campos são meus, para você corrigir.*

# 1. Resumo

O motor de e-mail é **independente**, como o motor de mensagens do WhatsApp (documento 288), e **não decide o conteúdo**: quem pede (NFC-e, NF-e, cobrança, aviso do sistema, o usuário na tela) **entrega o texto e os anexos de cada caso**, e o motor **escolhe o emissor, confere, enfileira, envia, tenta de novo e registra o que aconteceu**. O **cadastro do emissor** (a conta de e-mail que assina a mensagem) é uma entidade própria, com a senha **no cofre cifrado**.

Proposta: **7 entidades novas** (`Cad_Email_Conta`, `Cad_Email_Rota`, `Mov_Email_Mensagem`, `Mov_Email_Tentativa`, `Mov_Email_Destinatario`, `Mov_Email_Anexo`, `Mov_Email_Evento`), **111 campos**, **17 regras** (ME1 a ME17), **6 perguntas respondidas** (Q317-1 a Q317-6) e **nenhuma aberta**. Ela **substitui a entidade E2** (`Mov_Dfe_Envio_Email`, 16 campos) do documento 316, que deixa de existir: o envio do documento fiscal passa a ser **um pedido a este motor**, com o XML e o DANFE como anexos.

O motor leva o **número 65** no inventário (**número provisório meu**; confirmo ao entrar no documento 246, o que só acontece no próximo «consolidar»).

# 2. O que li e o que reaproveito

| O que | Onde | Como entra |
|---|---|---|
| Motor de mensagens (WhatsApp): canal, mensagem, anexo, aviso do provedor | Documento 288, seção 3 | **Mesmo molde**: conta com vigência e segredo no cofre, mensagem como fila e histórico, anexo sempre do GED com hash, evento imutável do provedor, idempotência (MS5, MS7, MS8, MS9, MS10) |
| MS13 («e-mail entra depois como canal do mesmo motor») | Documento 288, seção 3.4 | **Você decidiu diferente** (D-N870: motor próprio). As regras do WhatsApp (consentimento prévio MS1, modelo aprovado MS3, janela MS6) **não valem** para o e-mail pedido pelo titular |
| Cofre de segredos | Documento 285; `Cad_Cofre_Segredo` | A senha do e-mail e a chave da API ficam lá; o domínio `tipo_segredo_cofre` (8 valores) ganha **1 valor** |
| Cadastro de e-mails e finalidades do participante | `Cad_Participante_Email`, `Cad_Participante_Email_Tipo_Notificacao` | O destinatário **cadastrado** vem daqui; o motor **não altera** esse cadastro |
| Consentimento | `Mov_Lgpd_Consentimento` | Prova, quando a base do envio é o consentimento |
| Arquivos | GED (`Cad_Documento`) | XML autorizado, DANFE, boleto: **o arquivo já está lá**; o motor só aponta |
| Consumidor sem cadastro | Documento 316, entidade E1 `Mov_Nota_Fiscal_Saida_Consumidor` | Continua; o e-mail dele vira destinatário com origem `informado_na_venda` |

# 3. Como o motor trabalha

1. **Quem pede** chama o motor com: a **empresa**, a **origem** (de que documento ou tela vem o pedido), o **destinatário**, o **assunto**, o **texto**, a **lista de anexos** (documentos do GED) e, se quiser, a **conta emissora**.
2. O motor **escolhe a conta** pela **rota** do caso (a lista de contas em ordem; a conta pedida vai na frente; sem rota vale a padrão da empresa), **confere** o que pode dar errado de antemão (conta ativa, anexo existe e confere o hash, tamanho dentro do limite do fornecedor, endereço bem formado: só o que é **técnico do canal**) e grava a **mensagem como `pendente`** (ou `barrada`, com o motivo).
3. O **envio** usa o **plug-in do provedor** da conta (SMTP ou API), lê a senha **no cofre**, e muda a mensagem para `enviada` quando o provedor **aceita**.
4. **Falha passageira** tenta de novo na mesma conta (espera crescente); **falha da conta** (senha recusada, limite estourado, servidor fora do ar) **passa para a próxima conta da rota** (a **redundância**); **falha definitiva do destinatário** (endereço que não existe) não repete em conta nenhuma. O aviso do provedor (entregue, devolvido, reclamação), quando houver, vira **evento imutável** e atualiza a situação.
5. O **histórico** de cada origem (por exemplo, todos os envios daquela NFC-e) é uma **consulta** da mensagem pela origem, sem campo novo no documento fiscal.

## 3.1 Princípio: a regra fica no emissor, nunca no mensageiro (v6, D-N878)

**O motor de e-mail é só o mensageiro.** Quem **emite** o pedido (folha, faturamento, cobrança, tela do usuário) é quem **sabe e decide** se pode mandar aquele conteúdo, para aquele destinatário, com aquele anexo, naquela hora. O mensageiro **entrega** e **registra**.

| O mensageiro **confere** (técnico do canal) | O mensageiro **não decide** (regra do emissor) |
|---|---|
| Existe conta emissora ativa e vigente, e rota | Se o **conteúdo** pode ir por e-mail (dado sensível, holerite) |
| O anexo **existe no GED** e o **hash confere** | Se o **anexo** é permitido para aquele caso (tipo, extensão) |
| A soma dos anexos cabe no **limite do fornecedor** | Se há **base legal ou consentimento** para o destinatário |
| O endereço tem **forma válida**; limites de envio do fornecedor | **Quando** pode sair (janela de horário) e **para quem** |
| Idempotência, tentativas, reserva e pausa da conta | Se a comunicação é **comercial** ou devida |

Na dúvida, o critério é: **se a regra existisse sem o e-mail** (por exemplo, «a folha não manda holerite por canal nenhum»), ela é do emissor; só é do mensageiro o que **o canal físico não aguenta** (tamanho, conexão, autenticação).

# 4. Entidades propostas (7)

## 4.1 `Cad_Email_Conta` (mestre, com vigência, 36 campos, v3): o cadastro do emissor

A conta que **assina** a mensagem. Uma empresa pode ter várias (fiscal, cobrança, avisos do sistema).

| Campo | Regra |
|---|---|
| `ID_Email_Conta`, `ID_Email_Conta_Versao` | Identidade e chave da versão (2) |
| `ID_Empresa` | A empresa dona da conta |
| `Codigo` | Nome curto (texto 40), único por empresa; é o que a tela mostra («fiscal», «cobranca») |
| `Nome_Remetente` | O nome que aparece ao destinatário (texto 120) |
| `Endereco_Remetente` | O e-mail de **origem** (texto 254): o que vai no campo «De» |
| `Endereco_Resposta` | Para onde vai a resposta do destinatário (texto 254, opcional); vazio responde ao remetente |
| `ID_Provedor` | Referência a `Cad_Classe_Sistema`, domínio **novo** `provedor_email` ({smtp, api_provedor}); define o plug-in |
| `Ambiente` | {homologacao, producao} |
| `Servidor_Smtp`, `Porta_Smtp` | Endereço e porta do servidor (opcionais; só com o plug-in SMTP) |
| `Seguranca_Conexao` | {nenhuma, starttls, tls_implicito} (opcional; só SMTP) |
| `Tipo_Autenticacao` | **v3.** {senha, chave_api, oauth2, nenhuma}: como a conta se identifica no servidor ou na API |
| `Usuario_Autenticacao` | O usuário de acesso ao servidor ou à API (texto 254, opcional) |
| `ID_Segredo_Credencial` | Referência ao **cofre** (`Cad_Cofre_Segredo`): a senha do servidor, a chave da API ou o segredo do cliente OAuth, **nunca em texto** |
| `ID_Segredo_Token_Atualizacao` | **v3.** Cofre: o token de atualização do OAuth (opcional); o motor renova o token de acesso e **grava o novo no cofre** |
| `Id_Cliente_Oauth`, `Url_Token_Oauth`, `Escopo_Oauth` | **v3.** Dados do OAuth (opcionais; só com `oauth2`): identificador do cliente (texto 200), endereço de emissão do token e escopos |
| `Timeout_Segundos` | **v3.** Tempo limite da conexão e do envio (inteiro; valor inicial provisório 30) |
| `Endereco_Retorno_Erro` | **v3.** Para onde o servidor devolve o erro de entrega (texto 254, opcional; o «Return-Path») |
| `Copia_Oculta_Fixa` | **v3.** E-mail que recebe cópia oculta de tudo que sai da conta (texto 254, opcional; guarda interna) |
| `Rodape_Texto`, `Rodape_Html` | **v3.** Rodapé fixo da conta (opcionais; por exemplo, aviso de confidencialidade), acrescentado pelo motor |
| `Url_Base_Api` | Endereço da API do provedor (opcional). **Dado da conta, não do código** |
| `Limite_Envios_Hora`, `Limite_Envios_Dia` | Tetos de envios por hora e por dia impostos pelo provedor (inteiros, opcionais; `Limite_Envios_Dia` é **v3**). Passou do teto, a conta **não envia** e a mensagem segue para a próxima da rota |
| `Falhas_Para_Pausar`, `Minutos_Pausa` | **v3.** Depois de tantas falhas **da conta** seguidas (inteiro; valor inicial provisório 5), o motor **pausa a conta** por tantos minutos (inteiro; valor inicial 15) e usa a reserva (ME16) |
| `Tamanho_Maximo_Mensagem_Mb` | Teto do tamanho da mensagem com os anexos (inteiro); **valor inicial provisório 20** (leitura minha: o limite varia por provedor e quem sabe é o contrato) |
| `Dominio_Autenticado` | Booleano: o responsável confirmou que o domínio do remetente tem **SPF, DKIM e DMARC** configurados no provedor (**o ERP não assina o e-mail**; o provedor assina) |
| `Padrao_Empresa` | Booleano: é a conta usada quando o pedido **não indica** uma |
| `Situacao` | {ativo, suspenso, encerrado} |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

Só **uma** conta `Padrao_Empresa` ativa por empresa e ambiente. **A conta é o que muda de fornecedor para fornecedor** (servidor, autenticação, limites); **um mesmo fornecedor pode ter várias contas** e **cada caso pode usar a sua** (seção 4.7).

## 4.2 `Mov_Email_Mensagem` (26 campos, v3): o pedido, a fila e o histórico

| Campo | Regra |
|---|---|
| `ID_Email_Mensagem`, `ID_Empresa` | Identidade e empresa |
| `ID_Email_Conta` | A conta emissora **usada**: a que **aceitou** o envio (ou, enquanto não saiu, a última tentada); o caminho todo está em `Mov_Email_Tentativa` |
| `Permite_Reserva` | **v3.** Booleano (valor inicial verdadeiro): se o módulo **proíbe** trocar de conta, o motor **não usa a reserva** (por exemplo, quando só o domínio de uma conta pode assinar a mensagem) |
| `Endereco_Remetente` | O remetente **no momento do envio** (o histórico não muda se a conta mudar) |
| `Origem_Tipo` + `ID_Origem` | De onde veio o pedido: {documento_fiscal, titulo_cobranca, boleto, folha_pagamento, aviso_sistema, documento, portal, aprovacao, tela_usuario, outro}; é o que dá o **histórico por origem** |
| `ID_Tipo_Notificacao` (opcional) | O **caso**, no domínio `tipo_notificacao_sistema` já existente (o mesmo do WhatsApp e do cadastro de e-mails do participante) |
| `Base_Envio` | {pedido_do_titular, obrigacao_legal, execucao_contrato, consentimento}: **por que** o envio é permitido, **como o emissor declarou**; o motor **registra e não julga** (ME4) |
| `ID_Consentimento` (opcional) | O consentimento que o **emissor** usou como prova (`Mov_Lgpd_Consentimento`); o motor **só guarda**, quem confere é o emissor |
| `Origem_Texto` | {informado_pelo_usuario, montado_pelo_modulo}: quem escreveu o texto |
| `Assunto` | Texto 200 |
| `Texto_Corpo` (opcional) | O texto puro enviado; **apagado depois do prazo de guarda** (ME10) |
| `Texto_Corpo_Html` (opcional) | A versão em HTML, quando houver; mesmo prazo |
| `ID_Email_Mensagem_Original` (opcional) | Em **reenvio**, a mensagem que está sendo repetida |
| `Chave_Idempotencia` | Texto 80, **única**: o mesmo pedido repetido não envia duas vezes |
| `Situacao` | {pendente, enviando, enviada, entregue, devolvida, falhou, barrada, cancelada} |
| `Codigo_Erro`, `Mensagem_Erro` (opcionais) | Motivo da falha ou do bloqueio |
| `ID_Mensagem_Externo` (opcional) | O identificador da mensagem no provedor |
| `Tentativas` | Quantas vezes tentou |
| `Data_Solicitacao`, `Data_Agendada`, `Data_Envio`, `Data_Entrega` | As quatro datas (as três últimas opcionais) |
| `ID_Usuario_Solicitante` (opcional) | Quem pediu, quando foi um usuário |

A situação da mensagem **resume** a dos destinatários: `entregue` quando **todos** foram entregues; `devolvida` quando **todos** foram devolvidos; mistura fica `enviada` e a diferença se vê em `Mov_Email_Destinatario`.

## 4.3 `Mov_Email_Destinatario` (10 campos)

Um destinatário por linha, porque **entrega e devolução acontecem por destinatário**.

| Campo | Regra |
|---|---|
| `ID_Email_Destinatario`, `ID_Email_Mensagem` | Identidade e mensagem |
| `Papel` | {para, copia, copia_oculta} |
| `Endereco_Email` | O e-mail **no momento do envio** (texto 254) |
| `ID_Participante` (opcional) | O participante, quando cadastrado |
| `ID_Participante_Email` (opcional) | O e-mail cadastrado (`Cad_Participante_Email`) |
| `Origem_Endereco` | {cadastro_participante, informado_na_venda, informado_pelo_solicitante}; `informado_na_venda` é o e-mail do consumidor da NFC-e (entidade E1) |
| `Situacao` | {pendente, aceito, entregue, devolvido, recusado, reclamacao} |
| `Codigo_Erro` (opcional) | Motivo da devolução ou recusa |
| `Ordem` | Posição na lista |

## 4.4 `Mov_Email_Anexo` (8 campos)

Igual ao `Mov_Msg_Anexo` do WhatsApp: `ID_Email_Anexo`, `ID_Email_Mensagem`, **`ID_Documento`** (o arquivo **já está no GED**; o motor **não guarda arquivo próprio**), `Nome_Arquivo`, `Tipo_Midia`, `Tamanho_Bytes`, `Hash_Sha256` e `Ordem`.

## 4.5 `Mov_Email_Evento` (10 campos, **trilha `nenhum`**, imutável)

Cada aviso que o provedor manda, como o `Mov_Msg_Status_Evento`: `ID_Email_Evento`, `ID_Email_Mensagem`, `ID_Email_Destinatario` (opcional), `Tipo_Evento` {aceito, entregue, adiado, devolvido, reclamacao, outro}, `Data_Evento`, `Data_Recebimento`, `Codigo_Erro` e `Mensagem_Erro` (opcionais), `Corpo_Bruto` e `Assinatura_Valida`. É a prova do que o provedor disse; a situação do destinatário **sai daqui**. **Provedor SMTP simples não manda aviso**: nesse caso só há o evento `aceito` (o servidor aceitou) e uma eventual devolução que volta como e-mail de erro **não é lida pelo motor** (limite da seção 8).

## 4.6 `Cad_Email_Rota` (com vigência, 10 campos, **v3**): quais contas atendem cada caso

Uma linha por **conta numa rota**. A rota do caso é o conjunto das linhas que valem para ele, **em ordem**: a de `Ordem` 1 é a **principal**; as seguintes são a **reserva** (a redundância de fornecedor).

| Campo | Regra |
|---|---|
| `ID_Email_Rota` | Identificador |
| `ID_Empresa` | A empresa |
| `ID_Tipo_Notificacao` (opcional) | O **caso** (domínio `tipo_notificacao_sistema`); **vazio vale para todos** |
| `Origem_Tipo` (opcional) | A origem do pedido (a lista da seção 4.2); **vazio vale para todas** |
| `ID_Email_Conta` | A conta desta linha |
| `Ordem` | Inteiro: 1 é a principal, 2 em diante são reserva. **Duas contas com a mesma ordem não valem** na mesma rota |
| `Situacao` | {ativa, suspensa} |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | Vigência padrão (3) |

**Qual rota vale:** a mais **específica** (caso e origem juntos, depois só o caso, depois só a origem, depois a geral da empresa); **sem rota**, vale a conta `Padrao_Empresa`. Assim **cada caso pode ter o seu fornecedor**: a folha por um, o faturamento por outro, e o faturamento com um terceiro de reserva. O cadastro da rota **avisa** (não bloqueia) quando uma conta da rota tem `Dominio_Autenticado` falso.

## 4.7 `Mov_Email_Tentativa` (11 campos, **v3**): cada tentativa de envio

Uma linha por tentativa **em cada conta**; é o que permite ver **por onde a mensagem passou**.

| Campo | Regra |
|---|---|
| `ID_Email_Tentativa`, `ID_Email_Mensagem` | Identidade e mensagem |
| `ID_Email_Conta` | A conta usada nesta tentativa |
| `Numero_Tentativa` | Inteiro: a posição na sequência da mensagem |
| `Endereco_Remetente` | O «De» **desta** tentativa (a reserva pode ter outro remetente) |
| `Situacao` | {em_andamento, aceita, falha_conta, falha_destinatario, falha_temporaria} |
| `Codigo_Erro`, `Mensagem_Erro` (opcionais) | O que o provedor respondeu |
| `ID_Mensagem_Externo` (opcional) | O identificador da mensagem no provedor, quando aceita |
| `Data_Inicio`, `Data_Fim` | Quando começou e terminou (`Data_Fim` opcional) |

## 4.8 Dados novos em estruturas que já existem

| Onde | O que entra |
|---|---|
| `Cad_Classe_Sistema.Dominio` | **1 domínio novo**: `provedor_email` ({smtp, api_provedor}), aberto e provisório (nome e valores meus) |
| `tipo_segredo_cofre` (8 valores) | **1 valor novo**: `credencial_email` (a senha do servidor de e-mail, a chave da API, o segredo do cliente OAuth ou o token de atualização) |
| `tipo_notificacao_sistema` | **Valores novos como dado, não estrutura**: por exemplo `envio_documento_fiscal` (o caso do XML e do DANFE ao cliente ou consumidor); a lista exata sai da carga |
| `Cad_Permissao.Acao` | **3 ações novas**: `gerir_conta_email` (cadastrar e trocar a conta emissora), `gerir_rota_email` (v3: montar a rota e a reserva) e `reenviar_email` |
| `Mov_Lgpd_Consentimento.Meio_Coleta` | Se o domínio **não tiver** `email`, ganha (confiro na carga) |

# 5. Regras propostas

| Id | Regra |
|---|---|
| **ME1 (o conteúdo é de quem pede)** | O motor **recebe** assunto, texto e anexos **de cada caso** e **não gera** XML, DANFE nem boleto, nem escolhe o texto. O módulo que pede (ou o usuário na tela) é o dono do conteúdo **e da regra do caso** (Q317-1, D-N874; exemplos na seção 5.1) |
| **ME2 (emissor; v3)** | A conta sai da **rota do caso** (seção 4.6); a conta que o módulo indicar **vai na frente** da rota. **Sem rota, vale a `Padrao_Empresa`** do ambiente. **Sem conta `ativa` vigente a mensagem nasce `barrada`** (`sem_conta_emissora`). O «De» é **sempre o da conta usada**, nunca o e-mail do usuário; a resposta vai para `Endereco_Resposta` |
| **ME3 (anexo; v6)** | O anexo é sempre um **documento do GED**, com o **hash conferido no envio** (como a MS5). **Soma dos anexos acima de `Tamanho_Maximo_Mensagem_Mb`** (limite do fornecedor) barra a mensagem (`anexo_excede_limite`): o motor **nunca corta nem retira um anexo em silêncio**. **Quais tipos de arquivo** o caso aceita é **regra do emissor** (a lista de extensões bloqueadas **saiu do motor**) |
| **ME4 (base do envio; v6)** | Toda mensagem traz a `Base_Envio` que o **emissor** declara (`pedido_do_titular`, `obrigacao_legal`, `execucao_contrato` ou `consentimento`) e, quando for consentimento, o `ID_Consentimento`. **O motor registra; não confere nem barra.** Conferir o consentimento, o pedido do titular e o limite entre «pedido do titular» e «aviso comercial» é **regra do emissor**; a base legal de cada caso **vai ao jurídico (Fase 8)** |
| **ME5 (só envio transacional)** | O motor é para **mensagem pedida ou devida**: documento fiscal, boleto, aviso do sistema, resposta ao usuário. **Comunicação comercial** (régua, promoção, link de saída) **não é desenhada** neste motor (Q317-3); o motor **não julga** se o pedido é comercial, apenas **não tem** esses recursos |
| **ME6 (destinatário)** | O e-mail **cadastrado** vem de `Cad_Participante_Email` conforme a finalidade (`Cad_Participante_Email_Tipo_Notificacao`); o informado no balcão vem da E1. O motor **valida a forma** do endereço e **não altera** o cadastro do participante |
| **ME7 (idempotência e tentativas; v3)** | A mesma `Chave_Idempotencia` **não cria mensagem nova**. **Falha passageira** (rede, servidor ocupado) tenta de novo **na mesma conta** até o parâmetro `email_tentativas_conta_max` (valor inicial 3, espera crescente); esgotado, **passa à próxima conta da rota** (ME15). **Falha definitiva do destinatário** (endereço inexistente, caixa recusa) **não repete em conta nenhuma** e vira `devolvida`/`falhou` |
| **ME8 (segredo)** | Senha e chave ficam **no cofre cifrado** (documento 285); cada uso gera o evento `usar_segredo`, sem o valor. A tela **nunca mostra** a senha |
| **ME9 (histórico por origem)** | O histórico de envios de um documento, título ou boleto é a **consulta** de `Mov_Email_Mensagem` pela origem. **Nenhum campo novo** no documento fiscal nem no título |
| **ME10 (guarda do texto)** | O **texto enviado** é guardado pelo prazo do parâmetro `email_retencao_texto_dias` (**editável pela empresa, sem teto no desenho**, como a MS11; valor inicial **provisório de 90 dias**, que você troca). Vencido o prazo, o texto é **apagado** e ficam os dados, os destinatários, os anexos (referências) e os eventos. Os arquivos **não se apagam por aqui**: seguem a regra de guarda do GED |
| **ME11 (documento fiscal; regra FE2 do emissor)** | O módulo fiscal **só pede o envio do XML depois da autorização**. Em **contingência** da NFC-e, o pedido com XML **nasce depois da autorização** e o DANFE «pendente de autorização» pode ir antes, se o consumidor pedir (**a NC12 do documento 316 passa a ser isto**). Falha de envio **nunca altera a nota** (NC15): a mensagem fica `falhou`, com nova tentativa até o teto, e o DANFE impresso continua valendo |
| **ME12 (reenvio)** | Reenviar cria **mensagem nova** com `ID_Email_Mensagem_Original`, nova chave de idempotência e a ação `reenviar_email`; a original **não muda** |
| **ME13 (provedor por plug-in)** | O envio é feito por **plug-in do provedor** da conta (`provedor_email`). **Primeiro o SMTP genérico**, que serve a qualquer servidor; as APIs de provedores entram depois como outros plug-ins, **sem mudar as entidades** (Q317-2, respondida: o motor aceita **vários fornecedores ao mesmo tempo**) |
| **ME14 (a regra é da folha; v6, D-N878)** | O motor **não bloqueia** anexo nem texto de módulo nenhum. **Quem proíbe é o módulo da folha**: ele **não permite** anexar **holerite** nem **dado sensível** em e-mail (regra **FE1**, seção 5.2). Continuam permitidos o aviso de holerite disponível no portal, o cartão de Natal e o documento para assinatura eletrônica. O destinatário é o e-mail cadastrado do colaborador (`Cad_Participante`, classe funcionário; `Base_Envio = execucao_contrato`, leitura minha) |
| **ME15 (rota e reserva; v3, Q317-2)** | A mensagem tenta a conta de `Ordem` 1; **falha da conta** (autenticação recusada, limite estourado, servidor fora do ar, conta pausada) **passa à `Ordem` seguinte**, e assim até esgotar a rota; esgotada, a mensagem fica `falhou`. **Falha do destinatário não troca de conta** (o problema não é do fornecedor). Cada passagem gera uma linha em `Mov_Email_Tentativa`. Se `Permite_Reserva` é falso, **só a primeira conta** é usada. A troca de conta **muda o «De»**: a reserva deve ter `Dominio_Autenticado` verdadeiro para a mensagem não cair em spam |
| **ME16 (pausa da conta; v3)** | Depois de `Falhas_Para_Pausar` falhas **da conta** seguidas, o motor **pausa a conta** por `Minutos_Pausa` e **não tenta** nela nesse tempo (vai direto à reserva); passada a pausa, uma tentativa de teste decide se volta. A pausa é **estado de execução** lido das tentativas, **sem campo novo**; a tela de contas mostra «pausada até…» |
| **ME17 (duplicar em vez de perder; v3, aprovada na Q317-5)** | Quando a conta responde **sem certeza** (a conexão cai depois do envio, sem confirmação), o motor **passa à reserva** e o destinatário **pode receber a mensagem duas vezes**. **Leitura minha:** para documento fiscal e aviso, **receber duas vezes é melhor que não receber** |

## 5.1 Os casos que você citou (v2)

| Caso | Quem gera o texto | Anexos | Destinatário | `Base_Envio` (leitura minha) |
|---|---|---|---|---|
| **Folha ao colaborador** (aviso de holerite disponível no portal, cartão de Natal, documento para assinatura eletrônica) | O módulo de **folha**, com a regra dele | **O que a regra da folha mandar**, do GED (o aviso de holerite não precisa de anexo; o documento para assinatura tem) | O colaborador | `execucao_contrato` |
| **XML da nota ao cliente** | O módulo de **faturamento** | XML autorizado (e o DANFE, se a regra pedir), do GED | O cliente cadastrado; na NFC-e, o consumidor que pediu (`informado_na_venda`) | `pedido_do_titular` ou `execucao_contrato` |
| **Outros** (cobrança, aviso do sistema, aprovação) | O módulo de **origem** | O que a regra do módulo mandar, sempre do GED | Conforme a origem | Declarada pelo módulo (ME4) |

O motor **não conhece a regra de nenhum caso**: ele recebe o pedido pronto, confere o que é comum a todos (conta, base do envio, anexo e tamanho, idempotência) e envia.

## 5.2 As regras que ficam nos emissores (v6)

Cada linha é uma regra **do módulo que pede**, **não do motor**. Elas entram no desenho de cada módulo quando você aprovar; **nenhuma está escrita nos documentos desses módulos hoje** (não achei).

| Id | Emissor | Regra (leitura minha) |
|---|---|---|
| **FE1** | Folha de pagamento | **Não permite** anexar **holerite** nem **dado sensível** (salário, líquido, desconto, dado de saúde) em **e-mail nem em WhatsApp** (**canal nenhum**); o texto também não leva valor. Permite aviso de disponibilidade, comunicados e documento para assinatura eletrônica. O holerite continua **autoacesso** no portal do colaborador (documento 11, seção 18) |
| **FE2** | Faturamento (fiscal) | O XML **só é pedido depois da autorização**; em contingência, o DANFE «pendente de autorização» pode ir antes se o consumidor pedir (ME11, NC12) |
| **FE3** | Qualquer emissor | Quando a base do envio é **consentimento**, **confere** o `Mov_Lgpd_Consentimento` vigente **antes** de pedir o envio, e passa o `ID_Consentimento` |
| **FE4** | Qualquer emissor | Escolhe **quais tipos de arquivo** o caso aceita e **a hora** em que o envio pode sair, se houver restrição (o motor tem só `Data_Agendada`) |
| **FE5** | Qualquer emissor | **Escolhe o horário** do envio consultando as janelas (`Cad_Msg_Janela_Envio`) e passa a hora marcada; o motor só envia na hora (documento 318, MS6) |
| **FE6** | Módulo de privacidade (Fase 8) | **Reconhece a palavra de saída** nas mensagens recebidas, revoga o consentimento e pede a confirmação ao motor (documento 318, MS2) |

# 6. Como o documento 316 muda

A **E2** (`Mov_Dfe_Envio_Email`, 16 campos) **deixa de existir**: o que ela guardava passa a ser **este motor**.

| Na E2 | No motor |
|---|---|
| `ID_Documento_Fiscal` | `Origem_Tipo = documento_fiscal` e `ID_Origem` |
| `Endereco_Email_Destino`, `Origem_Endereco` | `Mov_Email_Destinatario` |
| `Motivo_Envio` (pedido do consumidor, padrão do cliente, reenvio) | `Base_Envio` (`pedido_do_titular` prova o pedido) e `ID_Email_Mensagem_Original` (reenvio) |
| `Anexa_Xml`, `Anexa_Danfe` | Linhas em `Mov_Email_Anexo` (os dois arquivos já estão no GED) |
| `Situacao`, erros, tentativas, idempotência, datas, solicitante | `Mov_Email_Mensagem` |

A **E1** (`Mov_Nota_Fiscal_Saida_Consumidor`, 11 campos) **continua**: o endereço estruturado é do XML, e o e-mail dela serve de destino.

# 7. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q317-1** | *Respondida em 11/12/2026 (D-N874):* o texto vem **do módulo que gera o e-mail**, e a regra de cada caso é do módulo (folha, faturamento e outros) | *Aprovada.* O modelo cadastrado **não entra**; só se reabre se você pedir |
| **Q317-2** | *Respondida em 11/12/2026 (D-N875):* a configuração tem de ser **completa**, **cada caso pode usar um fornecedor diferente** e **alguns casos têm mais de uma via de envio, com redundância de fornecedor** | *Aprovada.* Desenho na v3: conta completa (4.1), rota (4.6), tentativa (4.7), ME15 a ME17. **Não pesquisei nenhum fornecedor**: o OAuth e os limites de cada um **não foram conferidos** (seção 9) |
| **Q317-3** | *Respondida em 11/12/2026 (D-N875): «Seguir com a recomendação».* O motor atende **só o envio pedido ou devido**; a comunicação comercial por e-mail fica para um desenho próprio | *Aprovada* |
| **Q317-4** | *Respondida em 11/12/2026 (D-N876), **contra a recomendação**:* o motor **não bloqueia** anexo da folha (cartão de Natal, documento para assinatura eletrônica) | *Aprovada como você disse.* ME14 reescrita; o cuidado com dado sensível em anexo vai ao jurídico, fora do motor |
| **Q317-5** | *Respondida em 11/12/2026 (D-N877): «Seguir com a recomendação».* Na dúvida se a conta aceitou o envio, o motor passa à reserva e o destinatário pode receber duas vezes (ME17) | *Aprovada* |
| **Q317-6** | *Respondida em 11/12/2026 (D-N879): «sim, faça esta revisão» e «Seguir com as orientações».* O princípio vale também para o motor de WhatsApp do documento 288 | *Aprovada.* A revisão regra a regra é o **documento 318** (proposta, com 4 perguntas próprias) |

**Para o contador (documento 188):** nenhuma. **Para o jurídico (Fase 8):** a base legal do ME4 (já anotada na NC14 do documento 316) e, **de cada emissor**, a regra de conteúdo sensível (FE1 da folha). **Documento 11 (folha):** a FE1 entra no desenho da folha no «consolidar». **Documento 38:** nada entra (perguntas de proposta ainda não aprovada).

**Como aprovar:** as seis perguntas estão respondidas; falta só **«consolidar»** aplica o documento ao dicionário na revisão 81 (junto com os documentos 315 e 316).

# 8. Efeito se você aprovar

**Dicionário (próximo «consolidar», revisão 81):** **7 entidades** (`Cad_Email_Conta`, `Cad_Email_Rota`, `Mov_Email_Mensagem`, `Mov_Email_Tentativa`, `Mov_Email_Destinatario`, `Mov_Email_Anexo`, `Mov_Email_Evento`), **111 campos**, **1 domínio novo** (`provedor_email`), **1 valor** em `tipo_segredo_cofre`, **3 ações** de permissão, **1 valor** em `Origem_Tipo` (`folha_pagamento`) e **valores novos** em `tipo_notificacao_sistema`. Com o documento 316 (3 campos, 2 valores, 1 texto, mais a E1 com 11 campos, **sem a E2**) e o 315 (até 4 campos, 2 parâmetros), a revisão 81 teria **8 entidades** e até **129 campos**. **Inventário (documento 246):** motor nº 65 entra no «consolidar». **Parâmetros novos (provisórios):** `email_tentativas_conta_max` (3), `email_retencao_texto_dias` (90); e, **nos campos da conta**, `Tamanho_Maximo_Mensagem_Mb` (20), `Timeout_Segundos` (30), `Falhas_Para_Pausar` (5) e `Minutos_Pausa` (15). **Documento 38:** nada entra (não há pergunta aberta no 317). **Documento 188:** nenhuma pergunta ao contador.

# 9. Limites

- **Só envio.** **Receber** e-mail, ler caixa de entrada e **ler a devolução que volta como e-mail** ficam fora; sem aviso do provedor, a devolução **não é conhecida** pelo motor.
- **Não pesquisei nenhum fornecedor nem a regra de cada um** (limite de envio, tamanho, exigência de OAuth, endereço de emissão do token). Os campos do OAuth seguem o desenho geral do protocolo, **não um fornecedor conferido**. Os valores iniciais (20 MB, 30 segundos, 3 tentativas, 5 falhas, 15 minutos, 90 dias) são **meus**.
- **Redundância é reserva, não distribuição de carga**: não há rodízio entre contas da mesma ordem (você pediu redundância). Se um dia quiser dividir o volume entre fornecedores, é regra nova.
- A **pausa da conta** é lida das tentativas: o desempenho dessa consulta **não foi pensado** (volume de envio da Mlegate não conhecido).
- **Não verifiquei** o que um provedor exige de SPF, DKIM e DMARC para a mensagem **chegar**; o campo `Dominio_Autenticado` é **declaração do responsável**, não conferência do ERP.
- **Abertura e clique** (rastreamento) **não entram**: não vejo necessidade fiscal e criam questão de privacidade.
- A **base legal** de cada caso é **leitura minha** e vai ao **jurídico**; quem **confere** é o emissor (FE3).
- O **motor de WhatsApp do documento 288** tem regras no mensageiro (MS1, MS3, MS4, MS6) que **contrariam o princípio** da seção 3.1; **não as mudei**: a revisão está no **documento 318**, ainda proposta.
- Os **dois documentos do GED** (XML e DANFE) **precisam existir** antes do pedido: o motor **não os gera**.
- Os nomes e as contagens são **propostas**; **«não achei» não quer dizer que não existe**.
