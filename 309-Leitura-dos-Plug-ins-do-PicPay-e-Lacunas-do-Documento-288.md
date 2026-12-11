# Leitura dos Plug-ins do PicPay e Cobertura das Lacunas do Documento 288 — Documento 309

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Aprovado em 10/12/2026 («consolidar» de Alberto, D-N863; documento 314, revisão 80; documento 250, versão 54). Onde este documento diz «nada aplicado» ou «a escrever na versão 54», leia-se: as regras e as perguntas propostas aqui entraram no documento 250; o dicionário recebeu só os 7 campos descritos no documento 314 (e só o documento 313 os originou).*

*Alberto mandou oito pacotes («segue alguns do PicPay, verifica se cobre as lacunas»). Este documento diz o que cada um é e se fecha as lacunas do PicPay que o documento 288 (seção 4.2, «Ainda não sei») deixou. **Nada foi alterado no dicionário nem no documento 288.** São leituras minhas de código de terceiros (ou, no caso do módulo novo, de um repositório que parece do próprio PicPay: o `CODEOWNERS` aponta equipes do PicPay), para você corrigir.*

# 1. Resumo

**Fecha em parte, e só duas das lacunas.** Dois dos oito pacotes são plug-ins de loja do PicPay para Magento e trazem o que a loja envia e recebe de verdade: o **módulo novo** (`ecommerce-integration-magento2`, «PicPay Arranjo Aberto», com Pix, cartão e carteira) e o **antigo** (`magento2-master`, só a carteira PicPay). Eles dão situações de pagamento a mais, o conteúdo da criação da cobrança, o modo de autenticar o aviso e a expiração mínima do Pix. **Não trazem taxas, prazo de repasse, limites do PicPay, retentativa do aviso nem a lista oficial de situações.**

**Um achado pede decisão:** o módulo novo usa **outra família de endereços** (`checkout-api.picpay.com`, caminhos `api/v1/charge/...`) e o antigo usa `appws.picpay.com/ecommerce/public`. O documento 288 leu `ecommerce-api.svcp…` (Pix e Checkout) e `api.picpay.com/ecommerce/v2` (Carteira). Pode ser a mesma plataforma em momentos diferentes, ou produtos diferentes; **eu não sei qual vale para a Mlegate** (seção 4).

**Os outros seis pacotes não servem** (seção 2).

# 2. O que é cada pacote

| Pacote | O que é | Serve? |
|---|---|---|
| `ecommerce-integration-magento2-main` | Módulo «PicPay Arranjo Aberto» para Magento/Adobe Commerce 2.3.6+: cartão de crédito, Pix e Wallet por `checkout-api.picpay.com` | **Sim** |
| `magento2-master` e `magento2-master_1` | Plug-in antigo de pagamento PicPay para Magento 2.1+ (carteira PicPay, `appws.picpay.com`); os dois pacotes são **idênticos** | **Sim, em parte** |
| `brbank-main_1` | **Idêntico** ao `brbank-main` já lido no documento 308 (sem nenhuma diferença de arquivo) | Já lido |
| `ecommerce-integration-wake-main` | Um único arquivo, `CODEOWNERS` (aponta `@PicPay/appsec` e `@PicPay/ecommerce-arranjo-aberto`); a integração com a plataforma Wake não veio | Não |
| `picpay-desafio-backend-main` | Enunciado do desafio de entrevista de back-end (transferência entre usuários) | Não |
| `picpay-loan-sre-interview-challenge-main` | Desafio de entrevista de SRE (Go, Java, MySQL) | Não |
| `bx-rollout-ui-master` | Painel Ruby para feature flags (gem `rollout`) | Não |

Os dois plug-ins úteis têm licença MIT (o antigo, em nome do PicPay); li o conteúdo **só como documentação**, sem copiar nem executar código.

# 3. As lacunas do documento 288, uma a uma

| Lacuna (doc 288, seção 4.2) | O que os plug-ins mostram | Efeito |
|---|---|---|
| **Lista completa de situações do Pix e do Checkout** | O módulo novo trata `PAID`, `PRE_AUTHORIZED`, `PARTIAL`, `ERROR`, `DENIED`, `CANCELED`, `CHARGEBACK` e `REFUNDED`. Só mudam o pedido: `PAID` (fatura), `CANCELED` e `DENIED` (cancela), `CHARGEBACK` e `REFUNDED` (estorna); `PRE_AUTHORIZED` é cobrança criada e não paga; `PARTIAL` e `ERROR` o módulo não trata. O antigo (carteira) usa `created`, `expired`, `analysis`, `paid`, `completed`, `refunded` e `chargeback` (`created` e `analysis` não mudam o pedido; `completed` é tratado como `paid`) | **Fecha em parte**: entram `DENIED`, `ERROR` e `PARTIAL` (Pix e cartão) e `completed` e `analysis` (carteira). A lista **oficial** segue desconhecida |
| **Campos obrigatórios da criação** | O módulo novo envia: `paymentSource` = `GATEWAY`; `customer` (nome, e-mail, `documentType` CPF, CNPJ ou PASSPORT, documento, telefone, nascimento se houver); `transactions[]` com `paymentType` (`PIX`, `WALLET` ou `CREDIT`), `amount` **em centavos**, `softDescriptor` e `transactionId` (o número do pedido); `deviceInformation` (IP, agente do usuário, sessão); `sourceId` (nome da loja); `lateCapture` (só no cartão). No Pix, `pix.expiration` em segundos. No cartão: dados do cartão, `installmentNumber`, `installmentType` (`MERCHANT` ou `NONE`) e endereço de cobrança. O antigo envia `referenceId`, `callbackUrl`, `returnUrl`, `value` (reais), `buyer`, `expiresAt` | **Fecha em parte**: é o que um módulo em uso envia, **não** a lista de «obrigatórios» da documentação |
| **Retentativa do aviso e assinatura** | **Sem assinatura nos dois.** Módulo novo: o PicPay manda o token no cabeçalho `Authorization: Bearer`, que a loja compara com o token guardado (gerado ao criar a URL de notificação); o corpo vem como `data` ou na raiz, com `status`, `merchantChargeId`, `amount` e `refundedAmount` (centavos); o módulo responde 200 quando atualiza e **500** quando falha ou não acha o pedido. Antigo: cabeçalho `x-seller-token`; responde 401 (auth inválida), 404 (pedido não achado), 422 (sem `referenceId`) e 403 (avisos desligados); o aviso traz só `referenceId` e `authorizationId`, e a loja **consulta o status** antes de atualizar. Nenhum dos dois cita reenvio | **Confirma** a autenticação por token e a ausência de assinatura (PL do 288); **retentativa não fecha** |
| **Limites de valor** | Nenhum limite do PicPay. O módulo tem valor mínimo e máximo de pedido **por método, configuráveis pela loja**. O campo de expiração do Pix diz «igual ou maior que **600 segundos**» (padrão 600) | **Não fecha**; ganha-se a **expiração mínima do Pix: 10 minutos** |
| **Taxas e prazo de repasse** | Nenhum dado. A tabela de juros do parcelamento (1,99% e faixas de 4,5% a 14%) é **padrão de configuração do módulo para o cliente final**, não taxa do PicPay | **Não fecha** (continua o Q288-15: depende do contrato) |
| **Credenciais e sandbox** | `client_credentials` (`client_id` e `client_secret`) em `oauth2/token`; produção `checkout-api.picpay.com`, **sandbox `checkout-api-sandbox.picpay.com`**; o módulo pede o token **a cada chamada**. A carteira antiga usa `x-picpay-token` e o `x-seller-token` | **Fecha em parte**: endereços e fluxo de token; as páginas de credenciais de teste seguem sem leitura |

# 4. O que os plug-ins acrescentam ao desenho (leitura minha)

1. **Duas famílias de endereço.** Módulo novo: `POST api/v1/charge/pix`, `charge/wallet` e `charge/authorization` (cartão); `charge/{id}/capture`; `GET charge/{id}`; `charge/{id}/refund` (estorno e cancelamento no **mesmo** caminho, com `amount` em centavos); `cards/verification` (valida o cartão antes). O documento 288 lê outros endereços para Pix, Checkout e Carteira. **Pergunta nova (proposta, Q288-19): a Mlegate vai contratar o PicPay pelo «Arranjo Aberto» (`checkout-api`) ou pelo PicPay Business (`ecommerce-api`), ou os dois são a mesma coisa vista em datas diferentes?** O gerente ou o portal respondem; o motor tem um plug-in por provedor, e o endereço entra em `Url_Base_Api`, então **não muda o desenho**.
2. **Cartão pede dados do dispositivo** (IP, agente do usuário e sessão) e `softDescriptor`; tem **captura tardia** (`lateCapture`) e parcelamento **por conta do lojista** (`MERCHANT`). O documento 288 diz «cartão só por lightbox ou redirecionamento» (PL1); este módulo recebe os dados do cartão na própria loja. **Escolha sua:** manter PL1 não muda.
3. **Idempotência confirmada como do lojista:** o módulo grava o `merchantChargeId` no pedido e manda o número do pedido como `transactionId`; nenhuma chave de idempotência. Combina com PL3.
4. **Estorno de cobrança não paga cancela** (mesmo caminho do estorno), como o documento 288 já leu.

# 5. O que isso muda

Nada no dicionário e nada decidido. Se você concordar, a **versão 8 do documento 288** pode: (a) acrescentar `DENIED`, `ERROR`, `PARTIAL`, `completed` e `analysis` ao domínio de situações traduzidas (o ERP já guarda o texto do provedor); (b) registrar a expiração mínima de 600 s do Pix; (c) trocar «Ainda não sei» da seção 4.2 pelo que ficou fechado em parte; (d) abrir a Q288-19.

**O que continua sem resposta** (fica com o PicPay): lista oficial de situações, retentativa do aviso, limites, taxas, prazo de repasse e credenciais de sandbox. A documentação pública do PicPay que o módulo novo cita (`picpay.github.io/picpay-docs-ms-ecommerce-checkout`, página do webhook) **eu não abri**: é um endereço que veio dentro do pacote, e só o leio se você mandar.

**Limites.** (a) O módulo novo parece oficial, mas o README não diz; o antigo usa o endereço `appws.picpay.com/ecommerce/public` e eu não sei se ainda vale. (b) Li os arquivos de API, pedido, aviso e configuração; não li o front-end nem os testes.
