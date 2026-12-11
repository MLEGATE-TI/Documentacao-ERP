# Leitura do Manual Oficial CNAB 240 de Cobrança do Santander (H7817, versão 2.23) — Documento 310

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Aprovado em 10/12/2026 («consolidar» de Alberto, D-N863; documento 314, revisão 80; documento 250, versão 54). Onde este documento diz «nada aplicado» ou «a escrever na versão 54», leia-se: as regras e as perguntas propostas aqui entraram no documento 250; o dicionário recebeu só os 7 campos descritos no documento 314 (e só o documento 313 os originou).*

*Alberto mandou o PDF `H7817_Layout_CNAB_240_Febraban_Puro_Out_2026_V_2_23_Portugues.pdf` («codigos da santander»). Este documento diz o que o manual traz, compara com o que o documento 250 já tinha (só a versão 2.7, de 14/09/2017) e aponta o que continua aberto com o banco. **Nada foi alterado no dicionário nem no documento 250.** São leituras minhas de um manual oficial do banco: onde digo «leitura minha», corrija-me. Só vale o que está escrito no manual; contrato, convênio e canal da Mlegate continuam dependendo do Santander.*

# 1. Resumo

**É a primeira fonte oficial do Santander para a cobrança em CNAB 240** (70 páginas, versão 2.23 de outubro de 2026). Substitui, para o Santander, o manual de 2017 que o documento 250 usava. Três coisas mudam o que o 250 sabia:

1. **Os códigos ficaram completos.** O 250 tinha 13 comandos de remessa, 10 ocorrências de retorno e os motivos de rejeição só de 01 a 50. O manual traz **22 comandos de remessa** (21 em uso e o 12 descontinuado), **54 movimentos de retorno**, **os motivos de rejeição inteiros** (01 a 97 e os de duas posições com letra, como `P1` a `P9`, `Z1` a `Z9`), **20 tarifas**, **os códigos de liquidação e de baixa** (incluindo o Pix) e **os de escrituração de duplicata**. Isso é exatamente o que a Q250-41 (g) pedia («a tabela de códigos de rejeição») **para o canal CNAB**; para a API de cobrança a pergunta continua aberta, porque a tabela de rejeição de API não veio.
2. **Há datas que obrigam o ERP:** o Santander **deixa de recolher IOF em 01/01/2027** (registros com IOF aceitos até março de 2027, rejeitados depois), e o **segmento Y-01 (beneficiário final) vira obrigatório em 06/02/2027** para boletos com beneficiário final; os segmentos de **duplicata escritural** (Y-54, Y-55 e retorno Y-56) só podem ser enviados **a partir de 06/02/2027**.
3. **O Pix no boleto está descrito por inteiro:** como se registra (segmento Y-03, ocorrência 01), o que volta (URL do QR Code, TXID) e **como o pagamento por Pix aparece no retorno** (três combinações possíveis, conforme a parametrização do convênio).

**O que o manual não diz** (e fica com o Santander): quais produtos e carteiras a Mlegate contratou, o canal de transmissão (a Q250-41 (a) e (b) são da API), horários de corte, o formato do **arquivo de conciliação do Pix de 750 posições** (citado, mas não descrito) e as taxas.

# 2. O que é o manual

- **Escopo:** cobrança (boletos) por CNAB 240 «Febraban puro», layout de arquivo `030`, lote `030`. Remessa com os segmentos **P e Q** (obrigatórios) e R, S, Y-01, Y-03, Y-53, Y-54 e Y-55 (opcionais ou condicionais); retorno com **T e U** (obrigatórios) e Y-03 e Y-56 (opcionais).
- **Canais citados pelo próprio manual:** Internet Banking PJ, App Empresas, CNAB (arquivo) e API de Cobrança. No Internet Banking PJ existe a função **«Teste de Arquivos»** (Cobrança e Recebimentos > Teste de Arquivos), que valida uma remessa e lista os códigos de erro **sem registrar nada**. Leitura minha: serve como ambiente de teste do CNAB, o que fecha em parte o `Ambiente_Teste = parcial` do Santander no 250.
- **Histórico de versões do manual:** 2.14 (ago/2021, crítica de beneficiário final inapto), 2.15 (nov/2021, segmento Y-03 do QR Code Pix), 2.16 (abril, obrigatoriedade do beneficiário final, composição do percentual de IOF), 2.17 (jul/2022, Boleto SX), 2.18 (jan/2024, regra do desconto e abatimento no segmento U), 2.19 (fev/2024, códigos 06, 93 e 94), 2.20 (jun/2024, rejeições Z8 e Z9), 2.21 (abril/2025, rejeição B6, instrução recusada por conta escrow), 2.22 (fev/2026, CNPJ alfanumérico), 2.23 (out/2026, boleto dinâmico, terceiro habilitado, fim do IOF e fim do FIDC). O manual traz o ano de 2021 na linha da 2.16 «Abril/21», o que parece erro de digitação (leitura minha); não afeta o desenho.

# 3. O que o documento 250 tinha e o que o manual acrescenta

| Ponto | Documento 250 (V2.7, 2017) | Manual v2.23 (2026) |
|---|---|---|
| Comandos de remessa (C004) | 01, 02, 04, 05, 06, 07, 08, 09, 11, 12, 31, 41, 47 | Mesmos, mais **15** (transferência Simples → Cessão), **16** (baixa de cessão por descaracterização), **17** (baixa de cessão por pagamento), **48 e 49** (alterar valor mínimo e máximo), **65** (escriturar/vincular duplicata), **66** (baixa de boleto e duplicata), **67** (incluir documento fiscal na duplicata), **90** (alterar valor nominal). O **12** (transferência para FIDC) foi **descontinuado** |
| Movimentos de retorno (C044) | 10 (02, 03, 06, 09, 17, 25, 26, 28, 29, 30) | 54, entre eles 04 e 05 (transferência de carteira), 07 e 08 (desconto), 12, 13 e 14 (abatimento e vencimento), 15, 19, 20, 23, 24, 27, 33 a 37, 40, 57, 58, 61, 68 a 78, 80 a 84, 90 a 94 e 98 |
| Motivos de rejeição (C047-A) | 01 a 95; os de 51 a 95 «não estavam no trecho lido» | 01 a 97 completos e os de duas posições (`A4`, `B2` a `B6`, `D1` a `D4`, `E1` a `E9`, `F1` a `F7`, `P1` a `P9`, `W1` a `W3`, `Y1` a `Y9`, `Z1` a `Z9`) |
| Tarifas e custas (C047-B) | Não constava | 20 códigos (01 extrato de posição a 20 emissão de boleto pré-emitido pelo banco), todos ligados ao movimento 28 |
| Liquidação e baixa (C047-C) | Não constava | Liquidação 01 a 09, 30, 31, 61 (Pix) e 62; baixa 09 a 17 e 92 (Pix); pagamento recebido 93 e cancelamento 94 |
| Carteira (C006) | 1 simples, 3 caucionada | 1 simples, 3 caucionada, **6 cessão** |
| Espécie (C015) | Não constava | 02 DM, 04 DS, 07 LC, 12 NP, 13 NPR, 17 RC, 18 FAT, 20 AP, 25 CPR, 31 BCC, 32 BDP, 33 BDA |
| Nosso número | «20 posições alfanuméricas» | Campo de 20 posições, **mas o cliente preenche 13 dígitos** (ver 4.3) |
| Segmentos | P, Q, R, S, Y-01, Y-50, Y-53 | Na lista do manual aparecem P, Q, R, S, Y-01, **Y-03**, Y-53, **Y-54, Y-55** e **Y-56**; o **Y-50 (rateio)** não aparece como segmento (o rateio vem descrito nos movimentos 33 e 34 e nos motivos C066). Leitura minha, a confirmar |

# 4. O que o manual diz e muda o desenho do motor (leitura minha)

## 4.1 O pagamento tem três jeitos de aparecer no retorno

Para um boleto **com Pix vinculado**, o banco devolve, conforme a **parametrização do convênio** (por isso é pergunta ao Santander, não decisão do ERP):

- **padrão:** movimento **09** (baixa) com motivo **09** (baixa comandada pelo banco);
- **parametrizado A:** movimento **09** com motivo **92** (baixa por pagamento Pix);
- **parametrizado B:** movimento **06** (liquidação) com motivo **61** (liquidação por pagamento Pix).

Dos três, só o último se parece com liquidação. O manual diz que 92 e 61 são **informativos** e que a conciliação do Pix também pode vir pelo **arquivo de conciliação do Pix em layout de 750 posições**. Consequência para o motor, que já tem a regra de baixar o título a receber só na baixa **efetiva** (R29): **o ERP não pode tratar o movimento 09 como cancelamento sem olhar o motivo**, porque no padrão ele pode ser o pagamento por Pix. Isso é ainda mais importante porque o 250 mapeava `cancelamento_pelo_beneficiario` e `pagamento` separadamente.

## 4.2 «Pagamento recebido» não é liquidação

Os movimentos **93** (pagamento do boleto recebido) e **94** (cancelamento do pagamento recebido) saem nos retornos **intraday** e **noturno** quando o boleto está em liquidação, e trazem **só o valor pago**, sem desconto, abatimento, juros, multa e IOF. O manual manda tratar a liquidação **no arquivo noturno**. Leitura minha: 93 e 94 viram **aviso** (evento informativo, sem baixa financeira); a baixa vem do 06 ou do 17 do arquivo noturno. Se o motor baixasse no 93, ficaria sem os juros e descontos e teria de estornar no 94.

## 4.3 Nosso número

O campo tem 20 posições, mas, quando o cliente preenche, o banco exige **13 dígitos**: completa com zeros à esquerda se vier menos, **ignora letras e brancos** procurando o próximo algarismo e, se vier mais de 13, fica com os **13 primeiros**. Com zeros no movimento 01, **o banco numera**. No retorno (segmento T) o campo é numérico. Consequência: o ERP deve gerar o nosso número **já com 13 dígitos numéricos** e guardar o que o banco devolver, porque o truncamento silencioso pode gerar **dois títulos com o mesmo nosso número** (rejeição 09, «nosso número duplicado»).

## 4.4 Desconto, abatimento e valores no retorno

- Até **três descontos** por boleto (P traz o 1º, R traz o 2º e o 3º); os valores têm de crescer na ordem inversa das datas, e **a alteração de uma data exige cancelar os descontos e conceder de novo** (movimento 07 depois do cancelamento 08). Alterar o 2º ou o 3º exige reenviar P e R com todos os descontos anteriores.
- No retorno de um boleto liquidado com desconto e abatimento, o segmento U **soma os dois no campo de abatimento** (posições 48 a 62). O motor não pode ler o desconto separado nesse caso: o desconto aparece dentro do abatimento (leitura minha, conforme a observação do manual desde a versão 2.18).
- Juros, multa e encargos voltam **somados** (U, posições 18 a 32); o desconto concedido tem campo próprio; o IOF recolhido tem campo próprio, mas **a partir de 01/01/2027 qualquer indicação de IOF é desconsiderada**.

## 4.5 Protesto e baixa

O código de protesto tem três valores (`1` dias corridos, `2` dias úteis, `3` perfil do beneficiário) e o de baixa tem três (`1` baixar, `2` não baixar, `3` perfil do beneficiário). **Diferença para o Bradesco**, que no 250 aceita o protesto só depois de 3 dias úteis do vencimento: no Santander o manual não fixa esse mínimo; só diz que a instrução vale. O motor deve manter o **prazo de protesto por canal**, não global.

## 4.6 Pix no boleto (Boleto SX com QR Code)

Exige chave Pix cadastrada no DICT **pelo Santander**, cobrança simples e rápida com registro, carteira 5, segmentos P, Q e Y-03 e movimento 01. O **TXID** tem de ter **26 a 35 caracteres** alfanuméricos únicos por boleto; sem ele, ou com TXID repetido, o boleto é registrado **sem QR Code** (motivo `P2`) ou rejeitado (`P6`). No retorno, o Y-03 traz a **URL do QR Code dinâmico**; **a imagem do QR Code é por conta do beneficiário** (do ERP), pelo padrão do Banco Central. Tipo de chave: 1 CPF, 2 CNPJ, 3 celular, 4 e-mail, 5 chave aleatória. Boleto com IOF, desconto bancário, cessão, garantia, penhor ou FIDC **não pode** ter QR Code.

## 4.7 Documento do pagador, beneficiário final e CNPJ alfanumérico

- O documento do pagador **não pode ser igual** ao do beneficiário original nem ao do beneficiário final (nem a raiz do CNPJ); nesse caso só passa a espécie **33 (BDA, boleto de depósito e aporte)**. Rejeições `E1`, `E3` a `E9`.
- Em boleto com beneficiário final, o endereço completo vai no **Y-01**. Obrigatório **a partir de 06/02/2027**; antes dessa data o manual manda **não enviar** o Y-01.
- **CNPJ alfanumérico** (a Receita atribui a novas inscrições a partir de julho de 2026): todos os documentos vão **alinhados à direita, completados com zeros à esquerda**, e o campo de inscrição é alfanumérico (`Alfa`) no layout. Leitura minha: o campo do dicionário que guarda o documento do pagador e do beneficiário precisa aceitar letras e não pode ser numérico. O dicionário já prevê o CNPJ alfanumérico (Fase 0, documento 01); vale conferir numa varredura que os campos de documento usados pelo motor bancário seguem o mesmo tipo.

## 4.8 Pontos menores

- **Valor zerado** só é aceito nas espécies BCC (boleto de cartão de crédito) e BDP (boleto de proposta). A alteração do valor nominal (movimento 90) é só para essas duas.
- **Vencimento** `11111111` e `99999999` são rejeitados; vencimento com mais de 10 anos também (resumo da leitura anterior).
- **Baixa automática:** no trecho do **BDP** o manual diz que, sem baixa automática no convênio e sem instrução de baixar, o boleto é baixado em **D+1 do vencimento**; no BDA, sem prazo de baixa, são assumidos **30 dias**. Não sei se isso vale para as outras espécies; vira pergunta.
- **Prorrogação de vencimento** de boleto em garantia (motivo `Z8`): só uma por boleto, e o novo vencimento não pode passar de 45 dias do vencimento da operação.

# 5. O que isto fecha e o que continua aberto

| Pergunta | Efeito |
|---|---|
| **Q250-41 (g)** «a tabela de códigos de rejeição» | **Fechada para o CNAB** (tabelas completas, seção 3). **Continua aberta para a API de cobrança** (códigos de rejeição da API não vieram). |
| Q250-41 (a), (b), (c), (d), (e), (f), (h) | **Não mudam**: são da API de pagamentos; o manual é de cobrança em arquivo. |
| Q250-40 (e) «o Santander é usado também para cobrança de clientes» | **Continua aberta, e agora é a que decide** se este manual entra no escopo. |
| Q250-51 (d) «workspace de cobrança e convênio» | Para o CNAB, o equivalente é o **código do convênio** (campo G007, 20 posições, no cabeçalho de arquivo e de lote). Não muda a pergunta. |
| Ambiente de teste do CNAB | **Fechado em parte**: existe o «Teste de Arquivos» no Internet Banking PJ. Falta saber se a Mlegate tem acesso. |

# 6. Proposta para você decidir (nada foi aplicado)

**Q250-81 (nova, Santander, cobrança em CNAB 240).** Se o Santander é usado para cobrança (Q250-40 (e)): (a) a Mlegate tem convênio de cobrança em **CNAB 240** e qual **código de convênio**? (b) o convênio está **parametrizado para o retorno do Pix** (movimento 06 com motivo 61, ou 09 com motivo 92) ou fica no padrão (09 com motivo 09)? (c) há **baixa automática** cadastrada no convênio e com quantos dias? (d) o retorno vem **intraday e noturno** ou só noturno? (e) a Mlegate emite boleto **para terceiros** (beneficiário final) e, por isso, precisa do **Y-01 a partir de 06/02/2027**? (f) quer o **arquivo de conciliação do Pix (750 posições)** e qual é o layout? (g) quer **duplicata escritural** (Y-54, Y-55 e Y-56, a partir de 06/02/2027)?

**Regras para o motor, a escrever no 250 quando você aprovar (versão 54 do 250, que não escrevi):**
- **R159.** Santander CNAB 240: o movimento 09 do retorno **não é cancelamento** sem olhar o motivo; 92 e 61 são **pagamento por Pix** (informativo); 93 e 94 são **avisos** e a baixa vem do 06 ou do 17 do arquivo noturno.
- **R160.** Santander: o nosso número sai **com 13 dígitos numéricos**; o ERP não manda letras nem mais de 13 dígitos.
- **R161.** Santander: **sem IOF** a partir de 01/01/2027 (aceito até março de 2027, depois rejeitado); campo de IOF fica a zero.
- **R162.** Santander: **Y-01, Y-54, Y-55 e Y-56 só a partir de 06/02/2027** (antes, não enviar); no canal do Santander o gerador respeita a data.
- **R163.** O mapa de ocorrências do Santander passa a ter as tabelas A, B, C e D do manual (rejeição, tarifa, liquidação e baixa, escrituração de duplicata), uma tabela por tipo de motivo.

**Efeito no dicionário:** nenhuma entidade nem campo novo; o 250 já tem o mapa de ocorrências por banco e o motivo da baixa (versão 12). A decisão é carregar as **tabelas do Santander** como dados de domínio quando o módulo for implantado, e só se o Santander for usado para cobrança.

# 7. Limites desta leitura

- Li o manual **inteiro por extração de texto** (PDF de 70 páginas, texto íntegro). Não vi figuras: o manual cita um exemplo de CNPJ alfanumérico em imagem, que não foi lido.
- Os quadros do segmento **Y-53** (tipo de pagamento, valor máximo e mínimo) e **Y-56** foram lidos pelos campos; não conferi um a um com o exemplo de arquivo.
- O manual é do **canal CNAB**. A API de cobrança (documento 250, seção 3.18.4) tem outros códigos (`BAIXAR`, `PROTESTAR`, `CANCELAR_PROTESTO`); **não cruzei os dois** porque a tabela de rejeição da API não veio.
