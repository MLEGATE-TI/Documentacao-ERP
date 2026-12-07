# Consolidação da Revisão 72 — Documento 290

*Mlegate · ERP · Dicionário de dados · 07/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as Q270-8, Q270-9, Q270-10, Q274-1, Q287-1 e as perguntas do documento 288 (D-N776, D-N777, D-N779 a D-N785). Este documento diz o que entrou no dicionário e o que mudou em relação ao que eu tinha proposto.*

# 1. Resumo

A **revisão 72** põe no dicionário **18 entidades novas**: as **16 do documento 288** (8 do **motor de mensagens por WhatsApp**, na Fase 0, e 8 do **motor de pagamento de loja** com PicPay e Celcoin, na Tesouraria) e as **2 das Tabelas 12 e 22 do eSocial** (Folha & RH). Os **13 textos em chave única** passam a `texto (200)` (Q287-1). As regras de importação **RM3, RM10, RM11 e RL7** foram aplicadas ao texto dos documentos 263, 265, 267, 268, 270 e 274, **sem campo novo**.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 71 | Revisão 72 | Diferença |
|---|---|---|---|
| Entidades | 1.308 | **1.326** | +18 |
| Campos | 15.442 | **15.689** | +247 (109 de mensagens, 126 de pagamento de loja, 12 das Tabelas 12 e 22) |
| Campos de referência (FK) | 3.926 | **3.981** (3.979 para entidade; 2 autorreferências) | +55 |
| Entidades mestres | 285 | **288** | +3 (`Cad_Msg_Canal`, `Cad_Msg_Modelo`, `Cad_Pgto_Loja_Canal`) |
| Domínios em `Cad_Classe_Sistema` | 398 | **401** | +3 |
| Tabelas físicas esperadas | 1.593 | **1.614** | +21 (18 entidades e 3 versões de mestre) |

**Nenhum erro de integridade** (nome repetido, campo duplicado, versão fora do padrão, domínio fora da lista, FK para entidade inexistente); avisos iguais (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0 (revisão 109)**, **Tesouraria (revisão 17)**, **Folha & RH (revisão 41)**, **Contabilidade e Fiscal (revisão 77)** e **Jurídico (revisão 12)**; o texto dos documentos 250, 263, 265, 267, 268, 270 e 274 ganhou notas. Os outros módulos não foram alterados.

**Correção da minha estimativa.** O documento 288 dizia **236 campos novos**; o que entrou foram **235**. O modelo de mensagem (`Cad_Msg_Modelo`) tem **16 campos**, não 17 (o motor de mensagens tem **109**, não 110). O erro vinha da contagem da versão 5 do documento 288 e só apareceu na medição.

**O DDL foi regerado e executado no PostgreSQL 16 sem erro:** **1.614 tabelas, 4.268 chaves estrangeiras, 4.670 índices, 2.277 CHECK, 575 chaves únicas e 13.505 comentários**. O T-SQL foi gerado, e **não foi executado no SQL Server**. Pacote: `DDL-Revisao72.zip`.

# 2. O que entrou

| Módulo | Entidade | Campos | Mestre | Origem |
|---|---|---|---|---|
| Fase 0 (seção 45) | `Cad_Msg_Canal` | 20 | sim | Documento 288 (MS12, MS13) |
| Fase 0 (seção 45) | `Cad_Msg_Modelo` | 16 | sim | Documento 288 (MS3, MS4) |
| Fase 0 (seção 45) | `Cad_Msg_Modelo_Variavel` | 7 | não | Documento 288 |
| Fase 0 (seção 45) | `Mov_Msg_Mensagem` | 27 | não | Documento 288 (MS1, MS7, MS10) |
| Fase 0 (seção 45) | `Mov_Msg_Anexo` | 9 | não | Documento 288 (MS5) |
| Fase 0 (seção 45) | `Mov_Msg_Status_Evento` | 9 | não | Documento 288 (MS8; trilha `nenhum`) |
| Fase 0 (seção 45) | `Cad_Msg_Janela_Envio` | 14 | não (com vigência) | Documento 288 (MS6; Q288-6) |
| Fase 0 (seção 45) | `Cad_Fuso_Horario_Regiao` | 7 | não (com vigência) | Documento 288 (Q288-6) |
| Tesouraria (seção 17) | `Cad_Pgto_Loja_Canal` | 21 | sim | Documento 288 (PL9, PL13; Q288-13) |
| Tesouraria (seção 17) | `Cad_Pgto_Loja_Taxa` | 12 | não (com vigência) | Documento 288 (Q288-12, Q288-15) |
| Tesouraria (seção 17) | `Cad_Comissao_Titularidade` | 11 | não (com vigência) | Documento 288 (PL17; Q288-17) |
| Tesouraria (seção 17) | `Mov_Comissao_Parceria` | 23 | não | Documento 288 (PL14, PL18; Q288-17 (b)) |
| Tesouraria (seção 17) | `Mov_Pgto_Loja_Cobranca` | 28 | não | Documento 288 (PL1 a PL8) |
| Tesouraria (seção 17) | `Mov_Pgto_Loja_Evento` | 9 | não | Documento 288 (PL4; trilha `nenhum`) |
| Tesouraria (seção 17) | `Mov_Pgto_Loja_Estorno` | 12 | não | Documento 288 (PL7) |
| Tesouraria (seção 17) | `Cad_Pgto_Loja_Retorno` | 10 | não (com vigência) | Documento 288 (PL12) |
| Folha & RH (seção 36) | `Cad_Rh_Lotacao_Classificacao_Permitida` | 6 | não (com vigência) | Documento 274 (Tabela 12; Q274-1) |
| Folha & RH (seção 36) | `Cad_Rh_Fpas_Classificacao_Permitida` | 6 | não (com vigência) | Documento 274 (Tabela 22; Q274-1) |

**Regras** do documento 288 (**MS1 a MS13** e **PL1 a PL18**) entraram **por inteiro** nas seções 45.1 da Fase 0 e 17.1 da Tesouraria. **Domínios novos (3, abertos e provisórios):** `provedor_mensagem`, `provedor_pagamento_loja` e `tipo_operacao_provedor`. **Valores novos:** `tipo_notificacao_sistema` (+3), `tipo_segredo_cofre` (+`token_api`, que vai de 8 para 9 valores) e `Mov_Lgpd_Consentimento.Meio_Coleta` (+`whatsapp` e `contrato`). **Ações novas** em `Cad_Permissao.Acao` (4): `gerir_canal_mensagem`, `enviar_mensagem`, `gerir_pagamento_loja` e `estornar_pagamento_loja`.

**Parâmetros novos (10, provisórios, com vigência):** `msg_max_tentativas` (3), `msg_palavra_saida` (PARAR), `msg_retencao_texto_recebido_dias` (30, você troca), `pgto_loja_expiracao_minutos` (10), `pgto_loja_estorno_aprovacao_valor` (0), `pgto_loja_consulta_intervalo_segundos` (60), `comissao_prazo_alerta_dias` (60), `comissao_titular_padrao` (`empresa`), `esocial_terceiros_convenio_encerrado` (0067, 0071, 0075; vigência de 01/05/2026) e `esocial_lotacao_08_fpas_terceiros` (680 / 0131).

**Q287-1 (13 textos em chave única, `texto (200)`):** `Cad_Imposto.Sigla`, `Cad_Dado_Sensivel.Entidade` e `.Campo`, `Cad_Parametro_Efeito_Obrigacao.Quando_Valor`, `Cad_Lmc_Bomba.Numero_Serie`, `Cad_Lgpd_Tratamento.Nome`, `Cad_Politica_Uso_Equipamento.Nome`, `Cad_Conta_Consolidada_Mapa.Codigo_Conta_Empresa`, `Cad_Rastreio_Relacao` (3 campos), `Cad_Transmissao_Familia.Nome` e `Cad_Transmissao_Resultado_Mapa.Valor_Local`. Nenhuma coluna do banco mudou.

**Regras de importação aplicadas (sem campo novo):** **RM10** (evento com `tpAmb` diferente de 1 barra, nas cinco tabelas do eSocial), **RM3 alterada** (alteração de S-1000 sem versão do empregador no ERP vira primeira versão, com aviso), **RM11** (conferências do Anexo II no S-1000) e **RL7** (Tabelas 12 e 22 no S-1020, que usam as duas entidades novas).

# 3. O que não entrou

- **As cargas:** os **124 e 269 pares** das Tabelas 12 e 22 do eSocial (dependem do Anexo I do MOS); as **janelas e os fusos** iniciais de envio (Q288-6); os **códigos de retorno** do provedor de loja; a linha «comunicação por WhatsApp» de `Cad_Lgpd_Tratamento`. A taxa e a comissão **não têm carga**: são do contrato de cada empresa (Q288-15).
- **A conferência da Tabela 04** (FPAS e terceiros) com a carga atual de `fpas_esocial` e `codigo_terceiros_esocial`.
- **O T-SQL executado numa instância do SQL Server.**
- **A prova com o provedor:** nada foi testado com o WhatsApp, o PicPay ou a Celcoin; a Mlegate ainda **não tem contrato** com a Celcoin.

# 4. Leituras minhas, para você corrigir

- **`Cad_Msg_Modelo_Variavel` aponta o modelo, não a versão dele** (o documento 288 dizia «presas à versão»). Motivo: o modelo aprovado no provedor não se edita; mudar o texto ou as variáveis é **cadastrar outro modelo**, e a versão do mestre guarda só a vigência e a situação.
- **`pgto_loja_estorno_aprovacao_valor` começa em 0**, ou seja, **todo estorno passa pela régua de aprovação** até você fixar o valor (o documento 288 dizia «a definir»).
- **Dois parâmetros do eSocial que não estavam na Q274-1:** `esocial_terceiros_convenio_encerrado` (o aviso dos terceiros 0067, 0071 e 0075 com vigência de 05/2026 em diante) e `esocial_lotacao_08_fpas_terceiros` (680 e 0131 na lotação tipo 08). Pela regra D-N752 (tudo que tem validade é parâmetro), não os deixei no código.
- **Identidade das entidades:** marquei como identidade (chave única) o que o documento 288 chama de «único»: empresa e número do remetente no canal de mensagem; canal, código e idioma no modelo; empresa, provedor, produto e ambiente no canal de loja; e a `Chave_Idempotencia` na mensagem, na cobrança e no estorno. As entidades com vigência que não são mestres ficaram sem chave única por identidade, para não impedir uma segunda vigência.
- **Motores nº 62 e nº 63 no inventário (documento 246):** entraram como **parciais, 70%** cada (D 85, R 75, C 30 e 20). **São notas minhas.**

# 5. Perguntas para você

Nenhuma nova. **Seguem abertas, sem bloquear:** A1 ou A3 (o A3 exige agente local ou HSM para assinar), certificado próprio ou procurador e as 37 perguntas por banco do documento 250. O destino MO-01 (auditoria, cofre e assinador) e o MO-14 (eSocial) da concentração da documentação (documento 289) são os próximos.

**Próximos números: D-N787, documento 291.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
