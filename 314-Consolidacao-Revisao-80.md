# Consolidação da Revisão 80 — Documento 314

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Alberto escreveu «consolidar» e, perguntado o que fazer (nada tinha sido aprovado depois da revisão 79), respondeu «Aprovar tudo e gerar 250 v54»; depois pediu «aplicar o que está aprovado e tirar do documento de perguntas» (D-N863). Este documento diz o que entrou no dicionário, o que ficou só nos textos de desenho, o que continua com os bancos e o que eu li por conta própria e você pode corrigir.*

# 1. Resumo

A **revisão 80** é pequena de propósito: dos seis documentos de leitura (308 a 313) e do manual do Bradesco em inglês (D-N862), quase tudo virou **regra do motor** (o documento 250 na **versão 54**), **pergunta ao banco** ou **mapa de ocorrências para a Carga**, e nada disso mora no dicionário. O que pedia estrutura foi **a Pagamentos em Lote do Banco do Brasil**, que o documento 250 não tinha: **nenhuma entidade nova e sete campos novos**.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 79 | Revisão 80 | Diferença |
|---|---|---|---|
| Entidades | 1.353 | **1.353** | 0 |
| Campos | 15.972 | **15.979** | +7 |
| Campos de referência (FK) | 4.063 | **4.063** | 0 |
| Entidades mestres | 292 | **292** | 0 |
| Domínios em `Cad_Classe_Sistema` | 408 | **408** | 0 |
| Tabelas físicas | 1.645 | **1.645** | 0 |
| Parâmetros em `parametro_vigente` (nomes) | 98 | **98** | 0 |

**Nenhum erro de integridade**; os avisos são os mesmos da revisão 79 (45 domínios sem campo e 8 entidades isoladas, que já existiam).

**DDL regerado e executado numa instância nova do PostgreSQL 16, sem erro:** 1.645 tabelas, 4.354 chaves estrangeiras, 4.761 índices (fora os das chaves primárias e únicas), 2.314 CHECK, 584 chaves únicas e 13.759 comentários. **Mudou em relação à revisão 79:** +7 colunas, **+1 CHECK** (a enumeração nova) e **+7 comentários**; nenhuma tabela, chave ou índice novo. O T-SQL foi gerado e **não foi executado no SQL Server**.

Módulo tocado: **Tesouraria** (arquivo 09, **revisão 19**). Os outros 13 arquivos **não foram alterados**.

# 2. O que entrou no dicionário (7 campos e 1 valor)

Tudo vem do documento 313 (leitura do manual CNAB 400 de retorno e da API **Pagamentos em Lote 1.2.1** do Banco do Brasil) e das regras R169 e R172.

| Entidade | Mudança | O que é |
|---|---|---|
| `Mov_Remessa_Bancaria_Item_Tributo` | `Tipo_Tributo` ganha o valor **`gru`** | A GRU é um dos produtos do Pagamentos em Lote |
| `Mov_Remessa_Bancaria_Item_Tributo` | `Valor_Desconto_Tributo` (opcional) | O desconto da guia (GRU) |
| `Mov_Remessa_Bancaria_Item_Tributo` | `Valor_Outras_Deducoes_Tributo` (opcional) | Outras deduções (GRU) |
| `Mov_Remessa_Bancaria_Item_Tributo` | `Valor_Outros_Acrescimos_Tributo` (opcional) | Outros acréscimos, que não são juros nem multa (GRU) |
| `Mov_Remessa_Bancaria_Item_Tributo` | `Codigo_Identificador_Tributo` (texto 2, opcional) | O código identificador do tributo de DARF e GPS; **o arquivo do banco não explica o sentido** (Q250-86 (b)) |
| `Mov_Remessa_Bancaria` | `Forma_Debito_Lote` {uma_linha_por_lote, uma_linha_por_pagamento}, opcional | Como o BB lança o débito no extrato; **não é fixo**, o `numeroDocumentoDebito` decide; fica gravada para a conciliação (R58 e R172) |
| `Mov_Remessa_Bancaria` | `Aceita_Tarifa_Float` (booleano, opcional) | O `indicadorFloat` da última liberação; o lote pode ser liberado mais de uma vez |
| `Mov_Remessa_Bancaria_Item` | `Numero_Documento_Debito` (código 15, opcional) | O `numeroDocumentoDebito` do lançamento |

O `numeroRequisicao` do BB (1 a 9.999.999, escolhido pelo cliente) **reaproveita** `Id_Lote_Banco`, que já existe. **Nada foi acrescentado além do que as regras pedem.**

# 3. O que ficou só no documento 250 (versão 54) e nos mapas

| O que | Onde |
|---|---|
| **R159 a R163** (Santander CNAB 240: movimento 09, nosso número de 13 dígitos, sem IOF em 2027, Y-01/Y-54/Y-55/Y-56 a partir de 06/02/2027, mapa em quatro tabelas) | Documento 250, seção 5; mapa no documento 310 |
| **R164 a R166** (Bradesco sem os comandos «não tratados»; desconto e abatimento somados; cheque pendente, compensado e devolvido) | Documento 250, seção 5; mapa no documento 311, seção 5 |
| **R167 e R171** (rejeição traduzida por banco, layout e versão) | Documento 250, seção 5 |
| **R168 a R170 e R173** (BB 400: chave de tradução, liquidação parcial e cheque, o que fica fora; boleto por API só com código de barras) | Documento 250, seção 5; mapa no documento 313, seção 5 |
| **R172** (Pagamentos em Lote do BB) | Documento 250, seção 5; campos da seção 2 acima |
| **R174** (Santander: Pix e TED saem na hora; só código de barras agenda), **leitura de terceiros** | Documento 250, seção 5 |
| **Q250-79 a Q250-86** | Documento 250, seção 7; as que dependem do banco, no documento 38 |
| **Q288-19** e a **versão 8 do documento 288** (cinco situações do PicPay traduzidas; expiração mínima de 10 minutos do Pix) | Documento 288, seções 4.2.1 e 6.2; a pergunta, no documento 38 |

**Os mapas de ocorrências** (Santander, Itaú, Bradesco e BB 400) são **dados da Carga**, não estrutura: entram na tabela de mapa de ocorrências que já existe, banco a banco, quando o driver de cada um for implantado.

# 4. O que continua com o banco (documento 38)

Q250-79 (Itaú, CNAB 400 com Pix), Q250-80 (BB, janela de 30 minutos), Q250-81 (Santander, convênio), Q250-82 e Q250-83 (Bradesco e Itaú, cobrança), Q250-84 (o que falta da lista de rejeição do BB), Q250-85 (BB, CNAB 400), Q250-86 (BB, contrato de Pagamentos em Lote) e Q288-19 (PicPay). Cada uma tem **o desenho de reserva** que vale sem resposta; as Q250-27 e Q250-41 encolheram para o que falta.

# 5. Leituras minhas, a rever

1. **`Forma_Debito_Lote`: padrão `uma_linha_por_pagamento` para o BB.** A aprovação foi da recomendação; a escolha do padrão é minha. Uma linha por pagamento facilita a conciliação item a item; uma por lote bate com o extrato mais curto.
2. **`Aceita_Tarifa_Float` guarda só o valor da última liberação.** O histórico de cada liberação fica na trilha da remessa.
3. **`Codigo_Identificador_Tributo` entra sem sentido conhecido.** O arquivo do BB não explica; o campo é opcional e a Q250-86 (b) pergunta.
4. **R174 vale como leitura de terceiros.** Eu não consegui abrir o portal do Santander.
5. **Desenhos de reserva das Q250-79 a Q250-86** (por exemplo, Pix do Itaú pela API e o 400 sem Pix; erro `4923876.1` do BB como «tentar de novo») são **meus**, a confirmar com cada banco.

# 6. Limites

- O DDL do SQL Server foi **só gerado**.
- A revisão 80 **não** carrega os mapas de ocorrências nem os valores novos de enumeração de retorno: isso é Carga, e só entra quando o driver do banco for implantado.
- O manual do Bradesco em inglês (D-N862) não gerou campo: os três pontos (carteira 02 garantida, QR válido por 60 dias depois do vencimento, ocorrência 06 do boleto pago por boleto) seguem como **possíveis lacunas** do documento 250, a conferir quando o Bradesco for implantado.
