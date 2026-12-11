# CT-02 Perguntas à Receita e respostas recebidas (consulta da ECF, respostas de 29/10/2026 e aplicação das 21 respostas do contador): destino CT-02

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e, depois dos motores e dos oito módulos, escolheu fazer **só os controles pequenos** (CT-01, CT-02 sem o 188 e CT-04). Este é o **CT-02**. Ele reúne **cinco dos seis documentos** que o plano 289 liga a este destino, **inteiros e sem alteração**: **98** (a consulta à Receita sobre a ECF, para o Fale Conosco), **130** (a resposta recebida à pergunta 3 dessa consulta), **152** (as suas respostas de 29/10/2026 e as listas do contador), **179** (a consulta reescrita, com todas as dúvidas) e **224** (a aplicação das 21 respostas do contador). **O sexto, o 188 (as perguntas do contador), fica de fora de propósito:** é um documento vivo, que ganha item a cada rodada, e você escolheu **não dividi-lo agora**; **o 14, o 38, o 29 e o 246 também continuam como arquivos vivos** (o CT-03 fica para depois). **O 130 só existia em Word** (ERP-Revisao24); o texto abaixo é o que extraí dele, **sem a formatação do original**; **o «# Sumário» vazio do início do 130 e do 152 foi retirado** (o 152 já estava em texto). **Nada foi aplicado ao dicionário** (revisão 74) e os documentos de origem **não mudaram**.*

*Este destino tem **1 volume**, com os documentos 98, 130, 152, 179 e 224 inteiros (cerca de 169 KB).*

# 1. Resumo

Este destino guarda **a conversa com a Receita Federal e com o contador sobre a ECF e a reforma tributária**, em quatro momentos. **(1) A consulta** (98, outubro de 2026): as dúvidas que o desenho do cálculo da ECF não resolve só com o manual do leiaute 12 e a planilha das tabelas dinâmicas, cada uma com o texto pronto para colar, a evidência (registro, tabela, linha, fórmula, página) e o motivo; **o envio é seu e nada foi enviado**. **(2) Uma resposta recebida** (130, 27/10/2026): um texto que você colou, que confirma a nossa leitura da **pergunta 3** (as alíquotas 7 e 8 da CSLL), mas que **não traz protocolo, data nem fundamento**; por isso a origem virou a pergunta Q130-1. **(3) As suas respostas** (152, 29/10/2026): vinte e nove respostas a perguntas de documentos anteriores, que entraram na revisão 28. **(4) A consulta reescrita** (179, novembro de 2026): as 26 dúvidas num só lugar, em quatro blocos (a ECF, o Y520 e o Refis, a EFD-ICMS/IPI e a reforma tributária), **e a aplicação das 21 respostas do contador** (224, de 16/11/2026), que entrou na **revisão 46**.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Controle** (CT-02 do plano 289). Não é motor nem módulo |
| **Origens** | **5 documentos inteiros**: 98, 130, 152, 179 e 224 (cerca de 169 KB). O 188 fica fora (ver acima) |
| **No dicionário** | **Não cria entidade nem campo como destino.** O que o 152 e o 224 acrescentaram ao dicionário **já entrou** (revisões 28 e 46) e está **contado nos módulos**, não aqui (seção 3) |
| **Perguntas em aberto para você** | **Q130-1, Q130-2, Q130-3 e Q130-5**; **Q132-5, pontos 1 e 2**; **Q179-1** (aprovar o conjunto para envio) e **Q179-3** (a planilha do leiaute 11). Estão no **documento 38** (seções 1.3, 1.4 e 1.24); **recomendações na seção 4** |
| **Perguntas para o contador** | **Q130-4** (C12) e **Q179-2** (C215), no documento 188; **C14(f), C22(b) e C249** voltaram ao contador e há a **C360** nova (documento 224) |
| **Perguntas para a Receita** | **Nenhuma foi enviada.** Os documentos 98 e 179 têm o texto pronto; **o envio é seu** |
| **Decisões** | Documento 14: **D-N432** (as respostas de 29/10/2026), **D-N440** e **D-N441** (Q152-1, Q152-2 e Q152-4), **D-N590 a D-N592** (as 21 respostas do contador). **Não conferi** o resto das D-N do 98, do 130 e do 179 |
| **O que não está pronto** | **O envio das perguntas** (é seu); **a resposta da Receita** a todas elas; **a planilha do leiaute 11** (a Q179-3); **a origem do texto do 130** (a Q130-1) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início, das listas de perguntas, das decisões e dos limites dos cinco documentos. **Não conferi linha a linha** as tabelas de evidência do 98, as fórmulas da planilha citadas, os 28 itens de resposta do 152 nem as 21 aplicações do 224. **Vale o texto das origens** e, onde houve resposta sua depois, o documento 14.*

## 2.1 A consulta à Receita sobre a ECF (documentos 98 e 179)

O 98 reúne **sete perguntas**, mais uma **oitava** (do P130, de 28/10/2026) e uma **nona** (o teste do `SE` na P200 26 e na P400 21, de 29/10/2026), ordenadas da que mais bloqueia o cálculo para a que menos bloqueia: **cinco vêm de erros ou lacunas nas fórmulas da planilha** e **duas, de regras do manual que se contradizem**. As fontes são o **Manual de Orientação do Leiaute 12 da ECF** (atualização de julho de 2026, 622 páginas) e a **planilha das tabelas dinâmicas** (versão de 24/09/2026). **O 179 reescreve o 98** e junta tudo o que o desenho precisa que a Receita esclareça: **26 perguntas em quatro blocos** (A, perguntas 1 a 10: a ECF; B, 11 a 16: o Y520, o Refis, o lucro presumido e o regime de caixa; C, 17 a 20: a EFD-ICMS/IPI; D, 21 a 26: a reforma tributária), mais um anexo com o que **não** é da Receita. As perguntas 1 a 9 seguem como no 98, **com o texto enxugado e sem as tabelas de evidência, que ficam no 98**; a **pergunta 10** entrou **só como rascunho** (falta a planilha). **Depois do 179**, o documento 38 fala em **28 perguntas** (a 10 fechada, a 5 com quatro funções e as novas 27 e 28; os textos novos estão no pacote do documento 193, **que não está neste destino**).

## 2.2 A resposta recebida (documento 130)

Em 27/10/2026 você colou um texto que começa com «Sim — sua leitura está correta» e responde à **pergunta 3** do 98 (as fórmulas da CSLL não têm ramo para os códigos 7 e 8). Ele confirma que **cinco linhas** (N660 3, N670 2, P500 2, T181 6 e U182 2) precisam de **ramo próprio** para `IND_ALIQ_CSLL` = 7 e = 8, por período, com a **linha P500 18300** como gabarito (7: 9% em T01/2026 e 12% de T02/2026 a T04/2027; 8: 15% e 17,5%). **Conferi o que dava:** as alíquotas e as datas batem com a **IN RFB 2.315/2026**, **segundo um artigo de escritório de advocacia; não li a norma nem a LC 224/2025** no texto oficial. **Dois pontos não fecham** (o 130, seção 4): o mapeamento **código × alíquota a partir de 2028** contradiz o manual e o próprio texto, e **o texto não traz origem**. O 130 **não propõe campo novo**.

## 2.3 As respostas de 29/10/2026 (documento 152)

O 152 registra **vinte e nove respostas** suas (Q135-6, Q127-2 a Q127-5, Q128-3 a Q128-6, Q139-3 a Q139-5, Q140-2 a Q140-4, Q144-1 a Q144-12 e outras) e **a pergunta 9 da consulta**: **vinte e cinco aprovam** o que estava proposto, **duas mudam o desenho** (Q127-4: o ERP **não exclui** sozinho; Q128-5: o contador **parametriza**), uma responde com um exemplo (Q128-6: a alíquota é a do **local da operação**) e uma explica a regra pelo documento fiscal (Q128-7). **Três perguntas ficaram abertas no 152 (Q152-1, Q152-2 e Q152-4)**; o documento 14 as registra como **D-N440** (Q152-1) e **D-N441** (Q152-2 e Q152-4). As respostas entraram na **revisão 28**.

## 2.4 As 21 respostas do contador (documento 224)

O 224 desenha **o que cada uma das 21 respostas do contador, de 16/11/2026, muda** no dicionário e nas cargas, **depois do seu «aplicar as 21 respostas do contador» (Q188-6, D-N590)**. **Foi aplicado na revisão 46** (documento 225, D-N592); os três pontos que dependiam de você foram aprovados (Q224-1 a Q224-3, D-N591). Entre eles: **C32** (as chaves de acesso das notas de entrada e de saída passam a opcionais, com a obrigatoriedade numa regra do Motor) e **C8** (o «imposto devido» de cada aba vira parâmetro). **O 224 fica como histórico**; o que mudou na aplicação está no 225.

# 3. O que está no dicionário

## 3.1 Nenhuma entidade é do controle

Este destino **não tem entidade própria**. As alterações dos documentos 152 e 224 **já estão no dicionário** (revisões 28 e 46); como entidades e campos são contados **por destino**, elas aparecem nos módulos e motores a que pertencem, **não aqui**. O 152 dá, para o lote dele, **+1 entidade e +16 campos** (com a Q152-1 e a Q152-2 aprovadas, **+2 e +28**) e o valor `id_natureza_operacao_cambial` em `Tipo_Resultado` do Motor de Regras; **não conferi** em qual destino cada uma foi contada. Por isso **não há tabela de entidades** nesta seção.

## 3.2 O que não conferi

- **Se as respostas do contador de 16/11/2026 e as suas de 29/10/2026 estão todas refletidas no 38.** Conferi só os itens abertos da seção 4.
- **Se a Receita já respondeu algo** além do texto do 130: nada chegou ao Projeto.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você** (a lista e as recomendações vivas estão no **documento 38**, seções 1.3, 1.4 e 1.24):

- **Q179-1, aprovar o conjunto das perguntas para envio.** **Recomendação:** **sim**; se alguma você prefere levar ao contador, apague o texto antes de enviar. **O envio é seu**: o canal é o Fale Conosco, Empresa, SPED (ECF e EFD ICMS/IPI) e o canal da Receita para a reforma tributária (**confira o nome na página**).
- **Q179-3, a planilha do leiaute 11 (de 2025).** O 38 diz que a planilha do **leiaute 12** já chegou e conferiu (a pergunta 10 fechou); **falta só a do leiaute 11**, que traz o texto de 2024 das N620 18, N620 19 e N630A 18 (a Q152-4 liberou uma carga provisória dessas três fórmulas). **Recomendação:** reenviar a do leiaute 11 quando puder; **enquanto isso, a carga provisória vale**.
- **Q130-1 (a origem do texto) e Q130-2, Q130-3 e Q130-5.** **Recomendação do 38:** informar a origem (e, se não for da Receita, **manter a pergunta 3 na lista de envio**); o mapeamento a partir de 2028 **aguarda a Receita** (perguntas 3 e 4 do 98); **não** usar a tabela de 2026 e 2027 como parâmetro provisório antes da Q130-1; sobre a Q130-5, **sim, 15% com aviso** e manter a pergunta 3 na consulta.
- **Q132-5, pontos 1 e 2** (o P130 e a regra do X280, pergunta 8 do 98). **Recomendação do 38:** **sim** (o texto está pronto; o envio é seu).

**Com o contador (no documento 188, que não está aqui):** **Q130-4 (C12)** e **Q179-2 (C215**, o canal das perguntas de interpretação), e, do 224, **C14(f), C22(b) e C249**, que voltaram ao contador, e a **C360**, nova. **Para a Receita:** **nada foi enviado.**

# 5. Fontes e limites

**Fontes:** os cinco documentos; as **suas respostas** de 27/10/2026 (o texto colado), 29/10/2026 e 16/11/2026; o **Manual de Orientação do Leiaute 12 da ECF**, a **planilha das tabelas dinâmicas** (24/09/2026) e **a IN RFB 2.315/2026**, esta só por um artigo; os documentos **14 e 38** para as decisões e perguntas. **Limites desta reunião:** li o início, as listas e as decisões dos cinco documentos, **mas não conferi linha a linha** as fórmulas, as tabelas de evidência nem as aplicações; **o 179 aqui é a versão de 26 perguntas** e o 38 já fala em 28; **o 130 foi convertido do Word**; **nada foi enviado à Receita nem ao contador**; **as respostas do contador que não estão nestes cinco documentos ficam no 188**. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Cinco origens inteiras (98, 130, 152, 179 e 224); o 188 fica fora; sem nada enviado à Receita; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 98

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Consulta à Receita Federal sobre a ECF — Perguntas Prontas para o Fale Conosco — Documento 98

*Relatório de apoio: reúne as dúvidas que o desenho do cálculo da ECF (documento 93) não consegue resolver só com o manual e a planilha das tabelas dinâmicas. Cada pergunta traz o texto pronto para colar, a evidência exata (registro, tabela, linha, fórmula, página) e o motivo de a resposta importar. **O envio é seu**: nada foi enviado à Receita, e o documento não altera o dicionário.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- São **7 perguntas** (mais uma **8ª**, do P130, acrescentada em 28/10/2026, seção 3.8, e uma **9ª**, do teste do `SE` na P200 26 e na P400 21, acrescentada em 29/10/2026, seção 3.9), ordenadas da que mais bloqueia o cálculo para a que menos bloqueia. Cinco vêm de **erros ou lacunas das fórmulas da planilha** (perguntas 1 a 3, 5 e 7); duas vêm de **regras do manual que se contradizem** (perguntas 4 e 6). As perguntas 1 e 2 cobrem erros de digitação e de sintaxe; a pergunta 7 (percentual 0,348 em vez de 0,384) foi achada na conferência das tabelas do lucro presumido.
- As fontes são o **Manual de Orientação do Leiaute 12 da ECF** (atualização de julho/2026, Anexo ao Ato Declaratório Executivo Cofis nº 02/2026, 622 páginas) e a **planilha das tabelas dinâmicas** (versão de 24/09/2026). Os números de página abaixo são os do manual.
- A pergunta que o documento 93 previa sobre as linhas N630A 27 e 28 (dentro ou fora do imposto a pagar) **saiu da lista**: o texto das próprias orientações da planilha já responde (seção 5).
- **Correção de rótulo:** a primeira versão deste documento (entregue horas antes) chamava T181 de "lucro presumido" e U182 de "lucro arbitrado". Conferido na planilha: o bloco **T** é o **lucro arbitrado** (T120, T150, T170, T181), o bloco **U** é **imunes e isentas** (U180, U182) e o **lucro presumido** é o bloco **P** (P200, P300, P400, P500). Esta versão traz os rótulos certos e acrescenta as linhas do P500.
- Para cada pergunta há a **leitura que o ERP adotará enquanto a Receita não responder**. Nada disso muda o dicionário: são parâmetros com vigência, e a resposta só ajusta o valor.

## 2. Como enviar

- Canal: Fale Conosco da Receita, área Empresa, SPED, ECF (https://www.gov.br/receitafederal/pt-br/canais_atendimento/fale-conosco/empresa/sped/ecf).
- O formulário costuma pedir identificação do contribuinte e um assunto. As sugestões de assunto abaixo seguem a lista que a página mostra; confira o nome exato das opções na hora do envio.
- **Uma pergunta por protocolo** funciona melhor: a resposta vem mais objetiva e cada uma pode ser acompanhada separadamente. As perguntas 1, 2 e 3 também podem ir juntas (mesmo assunto, mesma planilha), se você preferir abrir menos protocolos.
- Anexe, se o formulário permitir, a linha da planilha em questão (print ou trecho). Cada pergunta já traz a fórmula transcrita, então o texto vale sozinho.
- Peça sempre a resposta **com o fundamento** (artigo da norma ou previsão de correção da planilha, com a data) para podermos registrar a vigência no ERP.

## 3. As perguntas

### 3.1 Pergunta 1 — Referência `M(344)` e `M(170)` nas linhas M350A 171 e M350R 345

**Assunto sugerido:** Leiautes (tabelas dinâmicas).

**Onde está:** planilha das tabelas dinâmicas, registro M350, vigência de 01/01/2015 sem fim.

| Linha | Descrição | Fórmula como está na planilha |
|---------------|--------------------------|--------------------------------|
| M350A 171 | Base de cálculo antes da compensação de BC negativa de períodos anteriores | `M350(169) - M350(170) + M(344)` |
| M350R 345 | Base de cálculo antes da compensação de BC negativa de períodos anteriores | `M350(343) - M350(344) + M(170)` |

**O que observamos:** todas as outras referências do M350 usam o nome da tabela com o número da linha, como `M350(169)`. Nessas duas linhas aparece `M(344)` e `M(170)`, sem o número 350. As linhas equivalentes do M300 (lucro real) trazem a referência completa: `M300A 171 = M300(169) - M300(170) + M300(344)` e `M300R 345 = M300(343) - M300(344) + M300(170)`.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as linhas 171 do M350A e 345 do M350R têm as fórmulas `M350(169) - M350(170) + M(344)` e `M350(343) - M350(344) + M(170)`. As referências `M(344)` e `M(170)` estão sem o número da tabela, diferente de todas as outras referências do M350. Nas linhas equivalentes do M300 (M300A 171 e M300R 345) a referência vem completa, `M300(344)` e `M300(170)`. Pergunto: (1) a intenção é `M350(344)` e `M350(170)`, ou seja, a compensação da base negativa do próprio período da outra atividade (rural e geral), espelhando o M300? (2) Se for, a planilha será corrigida e em qual versão? (3) Enquanto isso, o PVA da ECF calcula essas linhas com qual referência?

**Resposta pedida:** confirmar a referência correta e a data da correção da planilha.

**Por que importa:** é a base de cálculo da CSLL antes da compensação de base negativa de períodos anteriores. Com a referência incompleta, o ERP não consegue montar a fórmula sem adivinhar. **Leitura adotada enquanto isso:** `M350(344)` e `M350(170)`, espelhando o M300.

### 3.2 Pergunta 2 — Fórmulas com `FIM_SE` ou parênteses que não fecham (N660 3, N600 24 e 36, P200 25210 a 25250, P300 9)

**Assunto sugerido:** Leiautes (tabelas dinâmicas).

**Onde está:** planilha das tabelas dinâmicas, registro N660 (CSLL, estimativa), linha 3 "CSLL Apurada", vigência de 01/01/2015 sem fim.

**Fórmula como está:**

`SE (N660(2) <= 0) ENTAO 0 SENAO SE (0020.IND_ALIQ_CSLL() = "1") ENTAO N660(2) * 0,09 SENAO SE (0020.IND_ALIQ_CSLL() = "3") ENTAO N660(2) * 0,20 SENAO N660(2) * 0,15 FIM_SE FIM_SE`

**O que observamos:** a fórmula abre três blocos `SE` e fecha dois `FIM_SE`. Conferimos todas as fórmulas da planilha (4.475 linhas) e esta é a **única** com os blocos `SE` desbalanceados. A linha equivalente N670 2 tem três `SE` e três `FIM_SE`. Na mesma conferência achamos **parênteses que não fecham** em outras linhas (fora do texto entre aspas):

| Linha | Descrição | Parênteses abertos e fechados |
|---------------|--------------------------|--------------------------------|
| N600 24 | Outras despesas (Lei 6.404/1976, art. 187, IV): `DEBITO((L300(...) + ...)))` | 6 abertos e 7 fechados (um `)` a mais, no fim) |
| N600 36 | Outras receitas: `CREDITO((L300(...) + ...)))` | 6 abertos e 7 fechados (um `)` a mais, no fim) |
| P200 25210 a 25250 | Adicional da receita bruta por percentual (LC 224/2025, cinco linhas): `(P200(2)/P200("25.110"))*P200("25.200"))*0,016 *0,1` | 6 abertos e 7 fechados em cada uma (falta um `(` no início da multiplicação) |
| P300 9 | Redução por reinvestimento: `SE P230(38) <= 0 ENTAO ...` | `SE` sem parênteses na condição e 25 abertos contra 23 fechados |

Nas linhas do P200 e do P300 9, nossa leitura de qual parêntese falta é provável, não certa.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), a fórmula da linha 3 do registro N660 ("CSLL Apurada") tem três `SE` e apenas dois `FIM_SE`: `SE (N660(2) <= 0) ENTAO 0 SENAO SE (0020.IND_ALIQ_CSLL() = "1") ENTAO N660(2) * 0,09 SENAO SE (0020.IND_ALIQ_CSLL() = "3") ENTAO N660(2) * 0,20 SENAO N660(2) * 0,15 FIM_SE FIM_SE`. É a única com blocos SE/FIM_SE desbalanceados (a linha 2 do N670 tem três e três). Conferindo a planilha também achamos parênteses que não fecham: N600 24 e N600 36 (um `)` a mais no final), P200 25210 a 25250 (por exemplo `(P200(2)/P200("25.110"))*P200("25.200"))*0,016 *0,1`, com um `)` a mais) e P300 9 (a condição do `SE` está sem parênteses e a expressão tem 25 `(` e 23 `)`). Pergunto: (1) no N660 3 falta um `FIM_SE` no final, sem outra mudança de lógica? (2) Nas demais linhas, a intenção é remover o `)` a mais (N600 24 e 36), abrir o `(` que falta antes de `P200(2)/...` (P200 25210 a 25250) e fechar os parênteses do P300 9? Podem indicar a fórmula correta de cada uma? (3) A planilha será corrigida e em qual versão?

**Resposta pedida:** confirmar que no N660 3 falta só o `FIM_SE` e indicar a fórmula correta das demais linhas.

**Por que importa:** o ERP lê as fórmulas da planilha como parâmetro. Uma fórmula que não fecha não pode ser carregada sem edição manual, e a edição manual é justamente o risco que o parâmetro com vigência quer evitar. **Leitura adotada:** falta um `FIM_SE` no final do N660 3, sem outra mudança; nas outras linhas o ERP não carrega a fórmula sozinho e pede revisão do contador até a resposta.

### 3.3 Pergunta 3 — Fórmulas da CSLL que não tratam as alíquotas 7 e 8 (12% e 17,5%)

**Assunto sugerido:** Leiautes (tabelas dinâmicas) e Alíquota da CSLL.

**Onde está:** planilha das tabelas dinâmicas, cinco linhas, todas com vigência de 01/01/2015 sem fim.

| Linha | Descrição | O que a fórmula faz com `IND_ALIQ_CSLL` |
|---------------|--------------------------|--------------------------------|
| N660 3 | CSLL apurada (estimativa, lucro real) | `1` aplica 9%; `3` aplica 20%; **qualquer outro valor aplica 15%** |
| N670 2 | CSLL por atividade (estimativa) | Igual: `1` 9%; `3` 20%; **qualquer outro 15%** |
| T181 6 | CSLL apurada (**lucro arbitrado**) | Se `1`, 9%. Senão, para ECF de 2021 em diante: nos trimestres T01 e T02, `5` aplica 20% e **qualquer outro aplica 15%**; em T03 e T04, `5` aplica 25% e **qualquer outro aplica 20%** |
| U182 2 | CSLL apurada (**imunes e isentas**) | Mesma estrutura da T181 6 |
| P500 2 | CSLL apurada (**lucro presumido**) | Para ECF de 2022 em diante: `1` aplica 9%; `3` aplica 20%; **qualquer outro valor aplica 15%** |

**O que observamos:**

- As orientações dessas linhas já listam as alíquotas `7 – 9%/12%` e `8 – 15%/17,5%` (em N670 2, T181 6 e outras linhas), mas **a fórmula não tem ramo para 7 nem para 8**. Quem escolher `7` cai em 15% (N660 3, N670 2 e P500 2) ou em 15%/20% (T181 6 e U182 2), e quem escolher `8` também cai em 15% (ou 15%/20%). O 12% e o 17,5% nunca saem da fórmula.
- **Dentro da própria tabela P500 a planilha já trata o 7 e o 8**, só que na linha 18300 ("Tributo Pago a Maior no Trimestre", bloco da LC 224/2025): para o código `7` usa **9% em T01 de 2026 e 12% nos demais períodos**; para o `8` usa **15% em T01 de 2026 e 17,5% nos demais**; o `3` usa 20% e o `4` usa 15%. Ou seja, a P500 diz uma coisa na linha 2 (CSLL apurada) e outra na linha 18300 (tributo a maior), o que reforça a pergunta e dá uma pista da intenção da Receita (12% e 17,5% a partir do segundo trimestre de 2026).
- Nas linhas T181 6 e U182 2, a condição é `0000.DT_INI() >= "2021-01-01"` **sem data final**. Pela nossa leitura, uma PJ com `IND_ALIQ_CSLL = 4` (15%) e ECF de 2026 teria 15% em T01 e T02 e **20% em T03 e T04**, o que nos parece resíduo da regra transitória de 2021 (códigos 5 e 6).
- A alíquota de 12% começa, pela nossa leitura da LC 224/2025 e do art. 3º da Lei 7.689/1988 (a confirmar), em **01/04/2026**. Em 2026 o ano-calendário então mistura 9% (janeiro a março) e 12% (abril em diante). Não encontramos na planilha nem no manual como o código `7` reparte o ano entre os trimestres (T01 a T04) ou entre os meses (A01 a A12).

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as fórmulas da CSLL nas linhas N660 3, N670 2, P500 2, T181 6 e U182 2 só tratam os valores de IND_ALIQ_CSLL 1, 3 e 5. As orientações das próprias linhas (N670 2 e T181 6, por exemplo) já listam os códigos 7 (9%/12%) e 8 (15%/17,5%), criados pela LC 224/2025 conforme o manual (item de alterações do leiaute, p. 620), mas a fórmula não tem ramo para 7 nem 8: o valor 7 cai em 15% (N660 3, N670 2 e P500 2) ou em 15%/20% (T181 6 e U182 2), e o 8 também. Já a linha P500 18300 (bloco LC 224/2025) trata o 7 com 9% em T01/2026 e 12% depois, e o 8 com 15% em T01/2026 e 17,5% depois. Pergunto: (1) qual a fórmula correta dessas cinco linhas para os anos-calendário 2026 e 2027, com os códigos 7 e 8, e a regra da P500 18300 (9% ou 15% só em T01/2026) vale também para a estimativa mensal e a apuração anual? (2) Qual o período exato em que passa a valer o 12% (9% até 31/03/2026 e 12% de 01/04/2026, como entendemos) e como a ECF reparte o ano nos meses (A01 a A12) e trimestres (T01 a T04)? (3) Nas linhas T181 6 (arbitrado) e U182 2 (imunes e isentas), a condição `0000.DT_INI() >= "2021-01-01"` não tem data final; para 2022 em diante, uma PJ com código 4 (15%) deve mesmo ter 20% nos trimestres T03 e T04? Se não, a planilha será corrigida e em qual versão? (4) Para 2028 em diante, quais códigos de IND_ALIQ_CSLL valem para cada segmento da Lei 7.689, art. 3º?

**Resposta pedida:** a fórmula correta (ou a previsão de correção e a versão da planilha), mais o início exato do 12% e do 17,5% no ano.

**Por que importa:** é a linha da CSLL devida de todo cliente nos segmentos que mudaram de alíquota (pagamento, instituições financeiras da LC 105, art. 1º, § 1º, IV, VIII, XI, XII e XIII, e capitalização). Com a planilha como está, o ERP calcularia 15% a quem deveria 12% ou 17,5%. **Leitura adotada enquanto isso:** o ERP **para e avisa** nas cinco linhas quando o contador escolhe 7 ou 8, e espera a resposta do contador (decisão Q93-5b). Não calcula com 15% nem com 20%.

### 3.4 Pergunta 4 — Lista de valores válidos de `IND_ALIQ_CSLL` contra a regra de validação e o texto do campo

**Assunto sugerido:** Leiautes e Mensagens de erro do PVA.

**Onde está:** manual da ECF, registro 0020, campo 2 `IND_ALIQ_CSLL` (páginas 81 e 92) e quadro de alterações do leiaute (página 620).

| Trecho | Página | O que diz |
|---------------|--------|--------------------------------|
| Quadro do campo | 81 | Valores válidos `[1;3;4]`. O texto do campo descreve `1` 9%, `3` 20%, `4` 15%, `7` 9%-12% e `8` 15%-17,5% |
| Regra `REGRA_PREENCHIMENTO_IND_ALIQ_CSSL` | 92 | "Verifica, quando o ano da ECF for maior ou igual a 2019, se o campo 0020.IND_ALIQ_CSLL é igual a '1' (9%) ou '4' (15%)." Gera **erro** |
| Alterações do leiaute | 620 | "Campo IND_ALIQ_CSLL – criação de duas novas alíquotas transitórias – 12% e 17,5% – para os anos de 2026/27, conforme LC 224/25" |

**O que observamos:** as três partes não fecham entre si. A lista de valores válidos é `[1;3;4]`, sem o 7 e o 8, que o próprio texto e o quadro de alterações dizem ter sido criados. A regra de validação aceita só `1` ou `4` a partir de 2019, então o `3` (20%, bancos, previsto na lista) e o `7` e o `8` seriam **erro** no PVA.

**Texto para colar:**

> Prezados, no manual da ECF (leiaute 12, atualização de julho/2026), registro 0020, campo 2 (IND_ALIQ_CSLL), a coluna de valores válidos traz [1;3;4] (p. 81), mas o texto do campo descreve também 7 (9%-12%) e 8 (15%-17,5%), e o quadro de alterações do leiaute (p. 620) diz que o campo criou "duas novas alíquotas transitórias – 12% e 17,5% – para os anos de 2026/27, conforme LC 224/25". A regra REGRA_PREENCHIMENTO_IND_ALIQ_CSSL (p. 92) verifica, para ano da ECF maior ou igual a 2019, se o campo é igual a "1" ou "4", o que gera erro para 3, 7 e 8. Pergunto: (1) quais valores o PVA aceita hoje para cada ano-calendário (2025, 2026, 2027 e 2028 em diante)? (2) Uma instituição com alíquota de 20% (código 3) e uma PJ com a alíquota transitória de 12% ou 17,5% (códigos 7 e 8) devem preencher qual código? (3) A lista de valores válidos e a regra da p. 92 serão atualizadas e em qual versão do leiaute ou do PVA?

**Resposta pedida:** a tabela de valores aceitos por ano-calendário e a previsão de atualização.

**Por que importa:** o ERP oferece ao contador os códigos 1, 3, 4, 7 e 8 (decisão Q93-5, entidade `Mov_Ecf_Escolha_Contador_Ano`). Se o PVA rejeitar 3, 7 ou 8, o ERP precisa avisar antes de gerar o arquivo. **Leitura adotada enquanto isso:** o domínio `indicador_aliquota_csll_ecf` mantém 1, 3, 4, 7 e 8 e a vigência de cada valor fica como parâmetro, com a situação "a confirmar" até a resposta.

### 3.5 Pergunta 5 — Funções usadas nas fórmulas e sem definição

**Assunto sugerido:** Leiautes (tabelas dinâmicas).

**Onde está:** planilha das tabelas dinâmicas, 4.475 linhas. A busca no texto do manual (622 páginas) não encontra definição das funções `T_DRE`, `DEBITO`, `CREDITO` e `MESES_PERIODO`, nem de `PERIODO_ATUAL` (a função `PERIODO_ANTERIOR` aparece uma vez). `BAL_RED` aparece no manual só como o **campo** `0010.MES_BAL_RED` (p. 74), não como função com período no argumento.

| Função | Exemplos na planilha | Nossa leitura | O que falta confirmar |
|---------------|--------------------------|--------------------------|--------------------------|
| `T_DRE(x)` | M300A 2 `T_DRE(L300("3.01") + L300("3.02.01.01.01.01"))` (11 usos) | Converte o saldo da conta do L300 para o sinal da DRE: débito positivo, crédito negativo | Convenção de sinal e tratamento do saldo zero |
| `DEBITO(x)` | N500 1 `DEBITO(M300(175))+DEBITO(M300(349))`; N600 24 (11 usos) | `x` se positivo, senão 0 | Se o resultado é o valor absoluto do débito ou só o positivo |
| `CREDITO(x)` | N600 36 e 37 `CREDITO((L300(...) + ...))` (8 usos) | O espelho de `DEBITO`: o valor positivo do crédito, em módulo | Se devolve módulo ou o valor com sinal |
| `MESES_PERIODO()` | N610 3 e 8, N620 4 `20000 * MESES_PERIODO()` (37 usos) | Número de meses do período de apuração: 3 no trimestre, 1 na estimativa mensal, 12 no ano; é o multiplicador do limite do adicional (R$ 20.000 por mês) | Valor em apuração anual com suspensão, em início e fim de atividade, em fusão, cisão e incorporação |
| `BAL_RED(período)` | N620 1 `SE (BAL_RED(PERIODO_ATUAL()) = "B")` (5 usos) | O valor do campo `0010.MES_BAL_RED` para o mês indicado: `E` (receita bruta), `B` (balanço ou balancete) ou `0` (fora do período) | Confirmação |
| `PERIODO_ATUAL()` e `PERIODO_ANTERIOR()` | N620 20 `SOMA(N620("20.01";"A01":PERIODO_ANTERIOR()))` | O mês ou trimestre em cálculo; o último período fechado antes dele | Se `A01:PERIODO_ANTERIOR()` inclui ou exclui o atual |

**O que observamos:** o ERP reconstruiu o comportamento dessas funções comparando a planilha com **dois arquivos reais de ECF de 2025** (lucro real anual, estimativa mensal, forma de apuração `A`). A leitura bateu: em N620 20, por exemplo, a soma de janeiro até o mês anterior só acumula nos meses de balancete (`B`), e o imposto pago de janeiro e de outubro conferiu com o arquivo. Mas dois arquivos não cobrem os casos de borda.

**Texto para colar:**

> Prezados, as fórmulas da planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026) usam as funções T_DRE, DEBITO, CREDITO, MESES_PERIODO, BAL_RED, PERIODO_ATUAL e PERIODO_ANTERIOR, que não encontramos definidas no manual de orientação (atualização de julho/2026) nem em outro documento publicado. Pergunto: (1) existe um documento que descreva essas funções (parâmetros, sinal do retorno, tratamento de saldo zero)? (2) Pela nossa leitura, DEBITO(x) devolve x se x for positivo e 0 caso contrário; CREDITO(x) devolve o módulo do valor se for crédito e 0 caso contrário; T_DRE(x) devolve o saldo no sinal da DRE (débito positivo, crédito negativo); MESES_PERIODO() devolve 3 no trimestre, 1 na estimativa mensal e 12 no ano-calendário; BAL_RED(p) devolve o campo 0010.MES_BAL_RED do mês p. Está correto? (3) Como MESES_PERIODO() se comporta em apuração anual com suspensão ou redução, em início ou encerramento de atividade e em fusão, cisão e incorporação? (4) Em SOMA(N620("20.01";"A01":PERIODO_ANTERIOR())), o intervalo termina no mês anterior ao mês em cálculo, sem incluí-lo?

**Resposta pedida:** a definição de cada função, ou a confirmação das leituras acima e o tratamento dos casos de borda.

**Por que importa:** é a linguagem de todas as fórmulas. O ERP carrega as fórmulas como parâmetro e precisa saber o que cada função devolve, principalmente `MESES_PERIODO`, que decide o limite do adicional de 10%. **Leitura adotada enquanto isso:** a coluna "Nossa leitura" da tabela, com teste contra os dois arquivos reais (documento 93, seção 9).

### 3.6 Pergunta 6 — Regras de obrigatoriedade do registro Y520 que se contradizem

**Assunto sugerido:** Mensagens de erro do PVA e Leiautes.

**Onde está:** manual da ECF, registro Y520 (páginas 562 a 564), campos `0020.IND_REC_EXT` e `0020.IND_PGTO_EXT` (página 84, campo 17 para o pagamento) e quadro de relação de registros (página 57).

**Texto das regras (página 563):**

- `REGRA_Y520_OBRIGATORIO_R`: "Verifica, quando 0020.IND_REC_EXT igual a 'S', se existe Y520.TIP_EXT igual a 'R' e **não existe** Y520.TIP_EXT igual a 'P'."
- `REGRA_Y520_OBRIGATORIO_P`: "Verifica, quando 0020.IND_PGTO_EXT igual a 'S', se **não existe** Y520.TIP_EXT igual a 'R' e existe Y520.TIP_EXT igual a 'P'."

**O que observamos:** a PJ que **recebeu e pagou** valores do exterior no ano (`IND_REC_EXT = "S"` e `IND_PGTO_EXT = "S"`) precisa, ao mesmo tempo, ter Y520 do tipo `R` sem `P` (primeira regra) e Y520 do tipo `P` sem `R` (segunda regra). **Nenhum arquivo cumpre as duas.** Além disso, a regra `REGRA_TIP_EXT_PERMITIDO` (p. 564) exige que o Y520 `P` só exista com `IND_PGTO_EXT = "S"` e o `R` só com `IND_REC_EXT = "S"`, e a regra `REGRA_FORMA_PAGTO_INVALIDA` (p. 564) diz, ao pé da letra: "Verifica, quando Y520.TIP_EXT igual a 'P', se Y520.FORMA é **diferente de** '4', ou, quando Y520.TIP_EXT igual a 'R', se Y520.FORMA é **diferente de** '5'", e gera **erro**. Isso contradiz o próprio quadro do campo `FORMA` (p. 563), que diz que a forma `4` (depósito em conta do exterior) "só é válida para TIP_EXT = R" e a `5` (recursos mantidos no exterior) "só é válida para TIP_EXT = P", e contradiz o **exemplo do manual** (p. 564), `|Y520|R|1|1|10500|100000,00|`, que é um recebimento (`R`) pela forma `1` (câmbio): pela regra como está escrita, esse exemplo daria erro. Parece troca de "igual a" por "diferente de". A introdução do registro (p. 562) diz que ele "será **habilitado** somente para" quem recebeu ou pagou, e as regras o tratam como **obrigatório** (erro).

**Texto para colar:**

> Prezados, no manual da ECF (leiaute 12, atualização de julho/2026), as regras de validação do registro Y520 (p. 563) dizem: REGRA_Y520_OBRIGATORIO_R: quando 0020.IND_REC_EXT = "S", deve existir Y520.TIP_EXT = "R" e não pode existir Y520.TIP_EXT = "P"; REGRA_Y520_OBRIGATORIO_P: quando 0020.IND_PGTO_EXT = "S", não pode existir Y520.TIP_EXT = "R" e deve existir Y520.TIP_EXT = "P". Para a PJ que recebeu e também pagou valores do exterior no mesmo ano (as duas indicações "S"), as duas regras não podem ser cumpridas ao mesmo tempo. Pergunto: (1) qual o preenchimento correto do Y520 e dos campos IND_REC_EXT e IND_PGTO_EXT nesse caso? (2) A redação das regras será corrigida (por exemplo, retirando o "não existe" do outro tipo) e em qual versão do PVA? (3) A p. 562 diz que o registro é "habilitado" para quem recebeu ou pagou e as regras o tratam como obrigatório com erro: qual vale? (4) Como o PVA se comporta hoje com os dois indicadores em "S"? (5) Ainda no Y520, a regra REGRA_FORMA_PAGTO_INVALIDA (p. 564) diz que gera erro quando TIP_EXT = "P" e FORMA é diferente de "4", ou quando TIP_EXT = "R" e FORMA é diferente de "5", mas o quadro do campo FORMA (p. 563) diz que a forma 4 só vale para "R" e a 5 só para "P", e o exemplo do manual (p. 564) é um "R" com forma 1 (câmbio). O texto correto da regra é "igual a" em vez de "diferente de" (erro quando P usa a forma 4 ou R usa a forma 5)? Em qual versão será corrigida?

**Resposta pedida:** a forma correta de informar recebimento e pagamento no mesmo ano, o texto correto da regra `REGRA_FORMA_PAGTO_INVALIDA` e o comportamento atual do PVA.

**Por que importa:** o ERP gera o Y520 a partir dos pagamentos e recebimentos internacionais cadastrados (câmbio, TIR, contas de não residentes). Sem a regra certa, o ERP pode gerar um arquivo que o PVA rejeita, ou deixar de gerar o registro de uma empresa que precisa dele. **Leitura adotada enquanto isso:** o ERP gera os registros `R` e `P` que existirem nos dados, avisa o contador quando os dois indicadores estão em "S" e não toma decisão sozinho. Na forma de pagamento, o ERP segue o quadro do campo (4 só para recebimento, 5 só para pagamento) e o exemplo do manual, não a letra da regra.

### 3.7 Pergunta 7 — Percentual `0,348` em vez de `0,384` na linha P500 18200

**Assunto sugerido:** Leiautes (tabelas dinâmicas).

**Onde está:** planilha das tabelas dinâmicas, registro P500 (CSLL, lucro presumido), linha 18200 "Base de Cálculo Adicionado a Maior no Trimestre" (bloco LC 224/2025, vigência de 01/01/2026 sem fim).

**O que observamos:** a linha usa três percentuais de presunção da CSLL em três termos somados. Os dois primeiros são `0,12` e `0,32`. O terceiro termo vem escrito `((P400(5)/P400("20.110"))*P500("18.100"))*0,348 *0,1`. O percentual de presunção da faixa de 38,4% é `0,384`, como na linha P400 20230 (`*0,384*0,1`) e na P200 25250 (`*0,384 *0,1`). Parece troca de dígitos (`0,348` em vez de `0,384`).

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), a linha 18200 do registro P500 ("Base de Cálculo Adicionado a Maior no Trimestre") usa, no terceiro termo, `((P400(5)/P400("20.110"))*P500("18.100"))*0,348 *0,1`. Os outros termos usam 0,12 e 0,32, e as linhas equivalentes (P400 20230 e P200 25250) usam 0,384 para a faixa de 38,4%. Pergunto: (1) o percentual correto é 0,384 (troca de dígitos) ou 0,348 é intencional? (2) Se for erro, a planilha será corrigida e em qual versão? (3) O PVA da ECF já calcula com 0,384?

**Resposta pedida:** confirmar o percentual e a data da correção.

**Por que importa:** a linha alimenta o "tributo pago a maior" (P500 18300 e 18500) do lucro presumido na transição da LC 224/2025, para quem tem receita bruta na faixa de 38,4%. **Leitura adotada enquanto isso:** 0,384, com aviso ao contador.

### 3.8 Pergunta 8 — P130: linhas 74 a 77 (demais atividades), receita de 38,4% sem linha e orientação da linha 6 citando `P130/68`

**Assunto sugerido:** Leiautes (tabelas dinâmicas).

**Situação (28/10/2026):** o **ponto 3** foi aprovado por você (Q134-6, documento 134). Os **pontos 1 e 2** vêm do documento 132 (Q132-5), **ainda sem resposta**: se você não os aprovar, apague-os do texto antes de enviar.

**Onde está:** planilha das tabelas dinâmicas, aba P130, vigência de 01/01/2015 sem fim; manual da ECF, registro X280.

| Ponto | O que observamos |
|---|---|
| 1 | As linhas 74 a 77 são do bloco "DEMAIS ATIVIDADES" (rótulo da linha 73; a fórmula da linha 78 as trata como lucro presumido das demais atividades), mas a descrição das quatro linhas diz "beneficiado com a redução do imposto de renda", e a regra do X280 que soma receitas de reduções (`REGRA_RECEITA_REDUCOES`) soma as linhas 74 a 77 como receita de reduções |
| 2 | O P130 não tem linha de 38,4%, e o P200 linha 10 inclui `P200(9)*0,384`; a orientação diz que a soma dos lucros presumidos do P130 coincide com o P200/10 |
| 3 | A orientação da linha P130/6 cita `P130/68` na lista das linhas cuja soma deve coincidir com o P200/10; as orientações das **outras oito linhas** (15, 24, 33, 42, 51, 60, 69 e 78) citam `P130/78`. A linha 68 é a receita a 32% do bloco de reinvestimento |

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), registro P130 (Demonstração das Receitas Incentivadas do Lucro Presumido), observamos três pontos. (1) As linhas 74 a 77 pertencem ao bloco "DEMAIS ATIVIDADES" (rótulo da linha 73, e a fórmula da linha 78 as trata como lucro presumido das demais atividades), mas a descrição das quatro linhas diz "beneficiado com a redução do imposto de renda", e a regra de validação do X280 que soma as receitas de reduções (REGRA_RECEITA_REDUCOES) soma as linhas 74 a 77 como receita de reduções. As linhas 74 a 77 são a receita sem benefício (demais atividades), como entendemos, e a descrição e a regra do X280 serão corrigidas? (2) O P130 não tem linha para a receita sujeita ao percentual de 38,4%, mas o P200 linha 10 inclui P200(9)*0,384, e a orientação das linhas P130/6, 15, 24, 33, 42, 51, 60, 69 e 78 diz que a soma dos lucros presumidos deve coincidir com o P200/10. Como deve preencher o P130 a pessoa jurídica com receita a 38,4% (Empresa Simples de Crédito, LC 167/2019) que tem isenção ou redução do imposto? (3) A orientação da linha P130/6 cita "P130/68" na lista de linhas cuja soma deve coincidir com o P200/10, enquanto as orientações das outras oito linhas (15, 24, 33, 42, 51, 60, 69 e 78) citam "P130/78"; a linha 68 é a receita sujeita a 32% do bloco de reinvestimento, e não um lucro presumido. É erro de digitação, e o correto é P130/78? A planilha será corrigida e em qual versão? Pedimos, para os três pontos, a resposta com o fundamento (artigo da norma ou previsão de correção, com a data).

**Resposta pedida:** a natureza das linhas 74 a 77, como preencher o P130 com receita de 38,4% e a correção da orientação da linha 6, com a versão.

**Por que importa:** o ERP deriva as linhas 74 a 77 como receita sem benefício (documento 134) e confere a soma dos lucros contra o P200 10. **Leitura adotada enquanto isso:** as linhas 74 a 77 são receita sem benefício; a orientação da linha 6 vale com `P130/78` (sua resposta de 28/10/2026); a receita de 38,4% fica sem linha no P130, com aviso ao contador.

### 3.9 Pergunta 9 — P200 26 e P400 21 (versões de 2026): o teste do `SE` não inclui o adicional da LC 224/2025

**Assunto sugerido:** Leiautes (tabelas dinâmicas) e LC 224/2025.

**Situação (29/10/2026):** texto aprovado por você (Q135-6, documento 135, seção 8). O arquivo 09 foi gerado; o envio é seu.

**Onde está:** planilha das tabelas dinâmicas (leiaute 12, versão de 24/09/2026), P200 linha 26 e P400 linha 21, na parte "a partir de 01/01/2026".

**O que observamos.** Nas duas linhas, a versão de 2026 faz o teste do `SE` com a base **sem** o adicional da LC 224/2025 e só **depois** soma o adicional dentro do `ENTAO`:

| Linha | Fórmula de 2026 (resumida) |
|---|---|
| P200 26 | `SE (SOMA(P200(10:21)) - (deduções) > 0) ENTAO (SOMA(P200(10:21)) - (deduções) + SOMA(P200("25.210":"25.250"))) SENAO 0 FIM_SE`, com as deduções P200(22), (23), (24), (25), ("25.01") e ("25.02") |
| P400 21 | `SE (SOMA(P400(6:17)) - SOMA(P400(18:20)) > 0) ENTAO (SOMA(P400(6:17)) + SOMA(P400("20.210":"20.230")) - SOMA(P400(18:20))) SENAO 0 FIM_SE` |

Se a base sem o adicional for zero ou negativa, o resultado é 0 e o adicional, mesmo positivo, não é somado. É um caso raro (as deduções teriam de superar o lucro presumido), mas a diferença é imposto a menor ou a maior.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as versões "a partir de 01/01/2026" das linhas P200 26 (base de cálculo do imposto sobre o lucro presumido) e P400 21 (base de cálculo da CSLL) testam, no `SE`, a base sem o adicional da LC 224/2025 e somam o adicional só dentro do `ENTAO`. P200 26: `SE (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) > 0) ENTAO (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) + SOMA(P200("25.210":"25.250"))) SENAO 0 FIM_SE`. P400 21: `SE (SOMA(P400(6:17)) - SOMA(P400(18:20)) > 0) ENTAO (SOMA(P400(6:17)) + SOMA(P400("20.210":"20.230")) - SOMA(P400(18:20))) SENAO 0 FIM_SE`. Com isso, se a base sem o adicional for zero ou negativa, o resultado é 0 e o adicional positivo não é somado (por exemplo, na P200 26: soma das linhas 10 a 21 = 10.000,00, deduções = 10.500,00 e adicional = 800,00 dão 0; se o teste incluísse o adicional, a base seria 300,00). Pergunto: (1) o teste do `SE` sem o adicional é intencional, de modo que o adicional só entra quando a base sem ele é positiva? (2) Se for intencional, qual o fundamento (artigo da LC 224/2025 ou da regulamentação)? Se não for, a planilha será corrigida e em qual versão? (3) Qual dessas leituras o PVA da ECF aplica hoje na validação da P200 26 e da P400 21?

**Resposta pedida:** se o teste é intencional, o fundamento, e como o PVA valida a linha; ou a previsão de correção da planilha, com a versão.

**Por que importa:** o ERP executa o texto da versão vigente. **Leitura adotada enquanto isso:** a fórmula **como publicada** (o adicional é descartado quando a base sem ele não é positiva), com aviso ao contador quando o caso ocorrer. Nada muda no dicionário.

## 4. Quadro-resumo das perguntas

| Nº | Assunto | Registro ou linha | Tipo da dúvida | Bloqueia o cálculo? |
|----|--------------------|----------------------|------------------|----------------|
| 1 | Referência `M(344)` e `M(170)` | M350A 171, M350R 345 | Erro provável da planilha | Sim, a base da CSLL antes da compensação |
| 2 | `FIM_SE` e parênteses que não fecham | N660 3, N600 24 e 36, P200 25210 a 25250, P300 9 | Erro da planilha | Sim, a CSLL apurada da estimativa e as linhas do adicional da LC 224/2025 |
| 3 | Alíquotas 7 e 8 sem ramo na fórmula, e 20% residual nos trimestres T03 e T04 | N660 3, N670 2, P500 2, T181 6, U182 2 | Lacuna e erro da planilha | Sim, para clientes dos segmentos que mudaram de alíquota |
| 4 | Lista de valores contra a regra | 0020.IND_ALIQ_CSLL | Regras do manual que se contradizem | Parcial: o ERP avisa antes de gerar |
| 5 | Funções sem definição | Todas as fórmulas | Documentação ausente | Parcial: leitura validada em dois arquivos |
| 6 | Obrigatoriedade do Y520 | Y520 | Regras do manual que se contradizem | Não bloqueia o cálculo; afeta a geração do arquivo |
| 7 | Percentual `0,348` | P500 18200 | Erro provável da planilha | Sim, o tributo pago a maior do lucro presumido na transição da LC 224/2025 |
| 8 | Linhas 74 a 77 do P130, receita de 38,4% sem linha e `P130/68` | P130 6, 74 a 77, P200 10, X280 | Erro de digitação e lacuna do manual | Não bloqueia: o ERP avisa |
| 9 | Teste do `SE` sem o adicional da LC 224/2025 | P200 26, P400 21 (versões de 2026) | Dúvida de intenção da fórmula | Não bloqueia: o ERP segue a fórmula publicada e avisa |

## 5. O que não precisa ser perguntado

- **Linhas N630A 27 e 28 e N630B 25 dentro ou fora do imposto a pagar.** O documento 93 previa esta pergunta. A própria planilha responde: as orientações de N630A 28 e N630B 25 dizem que o valor "não deve estar contido no imposto líquido a pagar, devendo ser recolhido em separado do imposto devido" (com base nos Pareceres Normativos CST 57/1979 e 2/1996), e a orientação de N630A 27 manda recolher os juros de mora do imposto postergado em Darf distinto. A linha N630A 29 (crédito fiscal de IRPJ da Lei 14.789/2023) é direito creditório e também fica fora do "a pagar". A fórmula de N630A 26 acompanha: `SOMA(N630(3:4)) - SOMA(N630(6:25))` até 2025 e, a partir de 01/01/2026, soma de volta as linhas 6, 8, 10 a 16 e 16.10 (ajuste da LC 224/2025). **Isso fecha a Q93-7c no texto da planilha, sem consulta**, se você concordar com a leitura.
- **Limite de 30% na compensação de prejuízo fiscal e a exceção rural.** É regra de lei (Lei 9.065/1995, art. 15 e 16), já documentada, e não depende de esclarecimento da Receita.
- **Base normativa da ECF (o link que você enviou).** A página da Receita (Normas Internet) é a **IN RFB nº 2.004/2021**, que dispõe sobre a ECF. Três pontos dela sustentam o que o desenho já faz: o art. 4º diz que o Manual de Orientação do Leiaute (formato, regras de validação, tabelas) é divulgado pela **Cofis por Ato Declaratório Executivo**, o que mostra que as perguntas 1 a 7 são de competência da Cofis; o art. 2º, VI, manda a ECF registrar "os valores a excluir, adicionar ou compensar em exercícios subsequentes, inclusive prejuízo fiscal e base de cálculo negativa da CSLL" (a Parte B do e-Lalur e do e-Lacs, que alimenta a compensação do seu exemplo da Q93-7b); e o art. 7º, § 3º, diz que a ECF retificadora que altera saldos da Parte B obriga a retificar as ECF dos anos seguintes quando necessário, o que o ERP precisa tratar na retificação (não está no desenho do documento 93 e entra como lembrete na lista de pendências). A IN **não traz alíquotas, fórmulas nem regra de preenchimento do `IND_ALIQ_CSLL`**, por isso não responde nenhuma das sete perguntas.

## 6. Perguntas para você (respondidas em 27/10/2026)

- **Q98-1: sim.** Um arquivo de texto simples por pergunta, só com o bloco "Texto para colar" (mais o assunto sugerido e o canal). Gerados em 27/10/2026, em sete arquivos numerados na ordem de envio.
- **Q98-2: "ok".** Lido como confirmação da ordem de envio: perguntas **3 e 1** primeiro (bloqueiam o cálculo), depois **2, 7, 4, 5 e 6**.
- **Q98-3 (redação corrigida): "seguir recomendação".** A redação original ("retirar a pergunta 7 (N630A 27 e 28)") apontava para a pergunta errada: a dúvida do N630A 27 e 28 já havia saído da lista (seção 5) e a pergunta 7 de hoje é o percentual 0,348 da P500 18200. Lido como: **(a)** a dúvida do N630A 27 e 28 **fica fora**, fechada com a leitura da planilha (a Q93-7, das linhas do imposto devido, continua com o contador); **(b)** a pergunta 7 (0,348) **permanece** na lista.

- **Q98-4 (28/10/2026): pergunta 8.** Incluída com o ponto 3 aprovado (Q134-6: "sim tem este erro no manual, considere com o P130/78"); os pontos 1 e 2 aguardam a Q132-5. Arquivo 08 gerado.

- **Q98-5 (29/10/2026): pergunta 9.** Incluída com a aprovação da Q135-6 ("Sim"), com o texto do documento 135, seção 8, e o arquivo 09 gerado (ordem de envio: 9 de 9).

**O envio à Receita continua sendo seu; nada foi enviado.** Neste documento só resta a aprovação dos pontos 1 e 2 da pergunta 8 (Q132-5, no documento 38).

# Origem: documento 130

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Conversão do Word (o documento só existia em Word, ERP-Revisao24; o «# Sumário» vazio do início foi retirado; as tabelas ficam com o espaçamento do conversor). Data da origem (linha de autoria): Outubro de 2026.*

## Resposta recebida à pergunta 3 da consulta à Receita (alíquotas 7 e 8 da CSLL): leitura e conferência — Documento 130

> **Documento de registro (27/10/2026). Nada foi aplicado ao dicionário.** Ele continua na **revisão 24** (925 entidades e 10.033 campos); a revisão 25 prevista não muda (**929 entidades e 10.102 campos**; 930 e 10.118 com as pendentes dos documentos 127 e 128; 931 e 10.128 com a Q125-1). Este documento **não propõe campo novo**. As perguntas novas são a **Q130-1 a Q130-5**.

*Pedido por você ao colar, em 27/10/2026, um texto que responde à **pergunta 3** do documento 98 (fórmulas da CSLL sem ramo para os códigos 7 e 8; T181 6 e U182 2 com 20% residual; códigos a partir de 2028). O texto começa com “Sim — sua leitura está correta”. Ele **não traz** protocolo, data de resposta, nome do órgão nem fundamento numerado; por isso a **origem** é a primeira pergunta (Q130-1).*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **O texto confirma a nossa leitura** da pergunta 3: as cinco linhas (N660 3, N670 2, P500 2, T181 6 e U182 2) precisam de um **ramo próprio** para `IND_ALIQ_CSLL` = 7 e = 8, por período, e o **gabarito é a linha P500 18300** (7: 9% em T01/2026 e 12% de T02/2026 a T04/2027; 8: 15% em T01/2026 e 17,5% de T02/2026 a T04/2027).
- **Conferi o que dá para conferir**: as alíquotas e as datas por segmento batem com a **IN RFB 2.315/2026** (18/03/2026), segundo um artigo de escritório de advocacia (seção 3). **Não li a norma** nem a LC 224/2025 no texto oficial.
- **Há dois pontos do texto que não fecham** (seção 4): (a) o mapeamento **código × alíquota a partir de 2028** contradiz o manual da ECF e o próprio texto (15% aparece como código 3 e como código 4; 20% como código 5, que o manual não lista); (b) a **apuração anual** é descrita como “rateio temporal da base anual”, sem fórmula.
- **Não decido nada.** Enquanto você não disser de onde vem o texto e se vale como parâmetro, o ERP segue a leitura do documento 98: **para e avisa** quando o contador escolhe 7 ou 8 (decisão Q93-5b).

## 2. O que o texto diz (resumo, sem copiar)

| \#  | Ponto do texto                                                                                                                                                                                                                                                                                                                          | Relação com a consulta                       |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| 1   | Os códigos 7 e 8 devem ter ramo próprio nas cinco linhas, condicionado ao período; não podem cair em 15% ou 15%/20%                                                                                                                                                                                                                     | Responde à pergunta 3 (1)                    |
| 2   | Código 7 (instituições de pagamento e demais do inciso II-B): 9% em T01/2026, 12% de T02/2026 a T04/2027, 15% a partir de 2028. Código 8 (sociedades de crédito, financiamento e investimento; capitalização): 15%, 17,5% e 20% nos mesmos períodos                                                                                     | Responde à pergunta 3 (1)                    |
| 3   | A regra vale para a estimativa mensal e para a apuração anual; a CSLL é apurada pela alíquota de cada período; no lucro presumido o acréscimo da CSLL começa no 2º trimestre de 2026 (o do IRPJ, no 1º)                                                                                                                                 | Responde à pergunta 3 (1)                    |
| 4   | O 12% começa em **01/04/2026** (LC 224/2025, art. 14: efeitos no primeiro dia do quarto mês após a publicação em 26/12/2025). Meses: A01 a A03 com 9% (código 7) e 15% (código 8); A04 a A12 com 12% e 17,5%. Trimestres: T01 antigo; T02, T03 e T04/2026 e 2027 novos                                                                  | Responde à pergunta 3 (2)                    |
| 5   | T181 6 e U182 2: a condição `0000.DT_INI() >= "2021-01-01"` sem data final é **resíduo de 2021**; de 2022 em diante o código 4 (15%) não deveria ter 20% em T03 e T04. O texto **não afirma** que a planilha já foi corrigida: diz que o log oficial (até 25/07/2026) não registra a correção e **recomenda validar** o arquivo vigente | Responde à pergunta 3 (3), com a ressalva    |
| 6   | A partir de 2028 os códigos 7 e 8 deixam de valer; volta a 1 (9%), 3 (15%) e 5 (20%)                                                                                                                                                                                                                                                    | Responde à pergunta 3 (4), mas ver a seção 4 |

## 3. O que consegui conferir

- **Alíquotas e datas por segmento:** um artigo de escritório de advocacia sobre a **IN RFB 2.315, de 18/03/2026** diz que instituições de pagamento, bolsas e entidades de liquidação e compensação pagam **12%** de abril/2026 a dezembro/2027 e **15%** a partir de janeiro/2028; sociedades de crédito, financiamento e investimento e capitalização pagam **17,5%** até o fim de 2027 e **20%** a partir de 2028; bancos 20%; seguradoras, corretoras, distribuidoras de valores e cooperativas de crédito 15%; demais 9%. **Bate com a tabela do texto colado.** O artigo **não cita** códigos da ECF nem o campo `IND_ALIQ_CSLL`.
- **Início em 01/04/2026:** também coerente com a leitura do documento 98 (que estava marcada “a confirmar”).
- **Não conferi:** o texto da LC 224/2025 e da IN 2.315/2026 (só o artigo), o “log oficial de atualizações” citado e a afirmação sobre o lucro presumido no 2º trimestre.

## 4. O que não fecha

| \#  | Ponto                                  | Por que não fecha                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----|----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Código × alíquota a partir de 2028** | O texto põe **15% no código 3** (seção 4 dele) e, antes, diz que o **código 4 é 15%** (seção 3 dele). O manual da ECF descreve o **3 como 20%** (bancos) e o **4 como 15%**, e lista como válidos `[1;3;4]` (documento 98, pergunta 4). O texto também usa o **código 5 como 20%**, mas na planilha o 5 é o código transitório de **2021** (20% em T01/T02 e 25% em T03/T04). Ou seja, a matriz de 2028 do texto **não é a mesma** que o manual e a planilha mostram |
| 2   | **Apuração anual**                     | O texto diz que a CSLL é reconhecida por período, com T01/2026 na alíquota antiga, e que isso “equivale a um rateio temporal da base anual”. **Não diz como** (por mês? por trimestre? sobre qual base na apuração anual do lucro real?) nem dá a fórmula. A pergunta 3 (2) pedia exatamente como a ECF reparte o ano                                                                                                                                                |
| 3   | **Código 4 em 2022 a 2027**            | O texto afirma 15% em todos os trimestres, mas a **planilha** (T181 6 e U182 2) aplica 20% em T03 e T04. É o erro que a pergunta 3 (3) quer confirmar; o texto o **assume**, sem prova de que o PVA calcule assim                                                                                                                                                                                                                                                    |
| 4   | **Valores aceitos pelo PVA**           | A pergunta 4 (lista `[1;3;4]` contra a regra da p. 92, que só aceita 1 e 4) **não é respondida**. O texto não diz se o PVA aceita 3, 5, 7 e 8 em 2026 e 2027                                                                                                                                                                                                                                                                                                         |

## 5. O que muda no ERP, se você confirmar a origem

Nada muda no dicionário. A tabela abaixo seria **parâmetro com vigência** (o domínio `indicador_aliquota_csll_ecf` e a vigência por valor, que o documento 98 já previa como “a confirmar”). Os valores só seriam usados se você disser que valem (Q130-3):

| Código   | Até 31/03/2026            | De 01/04/2026 a 31/12/2027 | A partir de 01/01/2028                                       |
|----------|---------------------------|----------------------------|--------------------------------------------------------------|
| 7        | 9%                        | 12%                        | **a confirmar** (15% pelo texto; código a confirmar, Q130-2) |
| 8        | 15%                       | 17,5%                      | **a confirmar** (20% pelo texto; código a confirmar, Q130-2) |
| 1, 3 e 4 | Como hoje (9%, 20% e 15%) | Como hoje                  | **a confirmar** (Q130-2)                                     |

A trava de hoje (o ERP **para e avisa** com 7 ou 8) **continua** até a Q130-3.

## 6. Perguntas

| \#         | Pergunta                                                                                                                                                                                                                        | Recomendação                                                                                                     |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| **Q130-1** | **Qual é a origem do texto?** É a resposta da Receita (com protocolo e data), de um contador, de uma ferramenta de pesquisa ou de outra fonte? E a pergunta 3 do documento 98 foi **enviada**?                                  | Informar a origem. Se não for da Receita, manter a pergunta 3 na lista de envio                                  |
| **Q130-2** | **Mapeamento código × alíquota a partir de 2028** (seção 4, ponto 1): vale o do manual (3 = 20%, 4 = 15%) ou o do texto (3 = 15%, 5 = 20%)?                                                                                     | **Aguardar a Receita** (perguntas 3 e 4 do documento 98); até lá, marcar de 2028 em diante como “a confirmar”    |
| **Q130-3** | **Usar a tabela da seção 5 só para 2026 e 2027 (códigos 7 e 8) como parâmetro provisório “a confirmar”, calculando em vez de parar e avisar?**                                                                                  | **Não ainda.** Só depois da Q130-1 e se a origem for oficial; as datas por segmento já batem com a IN 2.315/2026 |
| **Q130-4** | **Apuração anual (lucro real) em 2026:** como a CSLL é repartida entre os períodos? Por trimestre, por mês, sobre a base anual ou pela apuração de cada trimestre?                                                              | **Perguntar ao contador** (e manter na consulta à Receita, pergunta 3 (2))                                       |
| **Q130-5** | **T181 6 e U182 2, código 4 de 2022 em diante:** enquanto a planilha não é corrigida, o ERP usa **15% em todos os trimestres** (leitura do texto), com aviso ao contador, em vez de reproduzir os 20% de T03 e T04 da planilha? | **Sim, 15% com aviso**, e manter a pergunta 3 (3) na consulta                                                    |

**Não decidi nada** nas cinco.

## 7. Limites do que li

- O texto colado **não traz fonte**; tratei como **informação recebida de origem não identificada**, não como resposta da Receita.
- A conferência da seção 3 usa **um artigo de escritório de advocacia**, não a norma. As datas e as alíquotas por segmento batem, mas o artigo **não menciona** os códigos da ECF.
- A pergunta 3 do documento 98 continua **na lista de envio**; este documento não a retira. A pergunta 4 (valores aceitos pelo PVA) também continua aberta.
- Nada foi enviado à Receita.

# Origem: documento 152

*Título original, texto inteiro e sem alteração (os títulos descem um nível). O «# Sumário» vazio do início foi retirado. Data da origem (linha de autoria): Outubro de 2026.*

## Respostas de 29/10/2026 (Q135-6, Q127-2 a Q127-5, Q128-3 a Q128-6, Q139-3 a Q139-5, Q140-2 a Q140-4 e Q144-1 a Q144-12), pergunta 9 da consulta à Receita e listas do contador — Documento 152

> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 27** (991 entidades, 10.795 campos e 2.849 chaves estrangeiras). As respostas **Q140-3, Q140-4, Q144-1 a Q144-12, Q152-3 e Q128-7** foram acrescentadas depois, em nova versão deste documento. As respostas abaixo entram na **revisão 28**, quando você mandar “consolidar”. Este documento registra o que você respondeu, como li cada resposta, o que entra e as três perguntas que continuam abertas (Q152-1, Q152-2 e Q152-4; a Q152-3 você já respondeu).

*Fontes: suas respostas de 29/10/2026; os documentos 127 (caixa no presumido, atividade de presunção e royalty), 128 (Refis por período e adiantamento de clientes), 135 (pergunta 9 da consulta), 139 (fórmulas contra a planilha do leiaute 11) e 140 (LC 225/2026); o dicionário na revisão 27. As leituras são minhas e estão marcadas.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- Das **vinte e nove respostas** (a lista completa está na seção 2), vinte e cinco aprovam o que estava proposto, duas mudam o desenho (**Q127-4**: o ERP **não exclui** sozinho; **Q128-5**: o contador **parametriza**) uma responde com um exemplo (**Q128-6**: a alíquota é a do **local da operação**, o destino do serviço) e uma explica a regra pelo documento fiscal (**Q128-7**).
- **Dicionário na revisão 28, só com este lote:** **+1 entidade e +16 campos** (a lista está na seção 4), mais o valor `id_natureza_operacao_cambial` em `Tipo_Resultado` do Motor de Regras. Se você aprovar a Q152-1 e a Q152-2, sobem para **+2 entidades e +28 campos**.
- **Gerei o arquivo 09 da consulta à Receita** (Q135-6) e a **pergunta 9** entrou no documento 98, seção 3.9. O envio é seu.
- **Gerei as três listas para o contador** (Q139-5), em um arquivo Excel: 141 fórmulas só de 2026, 5 diferenças reais e 5 grupos de fórmulas iguais mas suspeitas.
- **Q139-1 e Q139-2 continuam sem resposta** (documento 38, seção 1.4a). **Q132-5 também** (a Q128-7 você já respondeu).

## 2. As respostas e como li

| Pergunta                            | Sua resposta                                                                                                                                                                                                                                                                              | Como li                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | O que entra na revisão 28                                                                                                                                                                                                                                                                                |
|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Q135-6** (documento 135, seção 8) | “Sim”                                                                                                                                                                                                                                                                                     | Aprovado o texto da pergunta 9 (o `SE` da P200 26 e da P400 21 testa a base antes de somar o adicional da LC 224/2025)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Arquivo 09 gerado; documento 98, seção 3.9. **Dicionário: nada**; o motor executa a fórmula como publicada e avisa                                                                                                                                                                                       |
| **Q128-3**                          | “Sim”                                                                                                                                                                                                                                                                                     | `Mes_Competencia` (número de 1 a 12, opcional) em `Mov_Ecf_Apuracao_Linha_Valor`, só nas linhas do Y681 e na identidade da linha; Y680 gerado com os meses em que a empresa foi optante do Refis em algum dia. O mês da adesão e o da exclusão contam (leitura minha; o contador confirma)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | **+1 campo**                                                                                                                                                                                                                                                                                             |
| **Q128-4**                          | “Sim pode ser preenchido com Zero”                                                                                                                                                                                                                                                        | O Y681 com valor zero é aceito e correto. O ERP gera o Y681 das contas mapeadas, **inclusive zerado**, sem aviso; avisa só quando o Y681 importado diverge do gerado. Entra com `Situacao_Dado` provisório até o contador validar no PVA                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Texto de regra; sem campo                                                                                                                                                                                                                                                                                |
| **Q128-5**                          | “O Contador parametriza esta informação”                                                                                                                                                                                                                                                  | Deixa de valer a recomendação “o contador marca na hora, sem campo”. O contador **parametriza** que a empresa só podia estar no presumido por causa do Refis, e o aviso da exclusão (documento 128, seção 6.4) só dispara quando o parâmetro diz isso. **Leitura minha:** o parâmetro é um indicador no perfil fiscal, com a vigência do perfil                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Proposta: `Presumido_Somente_Por_Refis` (booleano, opcional) em `Cad_Empresa_Perfil_Fiscal`, **+1 campo**. **Q152-1**                                                                                                                                                                                    |
| **Q127-2**                          | “Sim”                                                                                                                                                                                                                                                                                     | Regras 1 a 5 do documento 127, seção 4.1 (critério por ano-calendário com aviso; coerência com o PIS e a Cofins; cópia do critério na apuração; `0010.IND_REC_RECEITA`) e receita por caixa pelas baixas dos títulos repartidas pelos itens, **sem entidade nova**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | `Criterio_Reconhecimento_Aplicado` em `Mov_Apuracao_Irpj_Csll`, **+1 campo**                                                                                                                                                                                                                             |
| **Q127-3**                          | “Sim”                                                                                                                                                                                                                                                                                     | Entidade `Cad_Atividade_Presuncao_Mapa` (12 campos, com vigência), `ID_Atividade_Presuncao` no item da nota de saída, carga **vazia**; as 17 linhas da sua planilha só entram como linhas de partida depois do código NBS                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | **+1 entidade, +12 campos e +1 campo** no item                                                                                                                                                                                                                                                           |
| **Q127-4**                          | “O ERP não pode excluir do recebimento do caixa. No caso tem que indicar o que deveria ser ajustado e o usuário confirma”                                                                                                                                                                 | **Muda o documento 127, seção 4.3.** Na mudança de critério o ERP **nunca altera** a receita por caixa sozinho: ele **mostra** os recebimentos de nota já tributada por competência (competência para caixa) ou o valor auferido e não recebido (caixa para competência), com o motivo, e o **usuário confirma** cada ajuste. Sem confirmação, nada muda                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Regra de texto. Onde guardar a confirmação: **Q152-2**                                                                                                                                                                                                                                                   |
| **Q127-5**                          | “Opção A”                                                                                                                                                                                                                                                                                 | Natureza do royalty no Motor de Regras (`Tipo_Resultado` = `id_natureza_operacao_cambial`) e no item do pedido; o título herda. O contador cria a linha na mesma regra de licenciamento                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | `ID_Natureza_Operacao_Cambial_Royalty` em `Mov_Pedido_Venda_Item`, **+1 campo**, mais o valor do Motor                                                                                                                                                                                                   |
| **Q128-6**                          | Exemplo: contratou uma empresa de Belo Horizonte para prestar serviço na empresa de São Paulo; a tarifa é a de São Paulo. Se o serviço for executado em Osasco (uma reforma), a tarifa é a de Osasco                                                                                      | Lido como: **a alíquota de IBS e CBS é a do local da operação, que para o serviço é o destino onde ele é executado**, e não a do fornecedor nem a “alíquota padrão da empresa”. Isso resolve a ambiguidade (a) do documento 128, seção 2. O critério já existe (`Cad_Indicador_Operacao.ID_Criterio_Local_Operacao`; `Cad_Local_Operacao` no item do pedido). **Segunda mensagem (PIS e Cofins):** “O Pis e cofins não são tributados no adiantamento no regime de caixa, no caso da pis e cofins se tem adiantamento, a tributação e na emissão da nota fiscal”. Lida como: o recebimento do adiantamento **não** é tributado; o PIS e a Cofins nascem na **data de emissão da nota** contra a qual o adiantamento é aplicado, sobre o valor da nota (leitura minha). Fica de acordo com o que você já decidiu no TEF da SAF para o federal (D-N430). **Terceira mensagem (Q152-3):** “a) sim o IBS e CBS é tributado no adiantamento. B) sim”. Lida como: o adiantamento de clientes é tributado por **IBS e CBS no recebimento**, com a alíquota do **local da operação**, como no TEF (D-N428 e D-N430), e o desenho do adiantamento sai em **documento próprio** (D-N436) | Sem campo neste documento; só texto de regra (PIS e Cofins na emissão da nota; IBS e CBS no recebimento). O desenho do adiantamento está no **documento 153**                                                                                                                                            |
| **Q128-7**                          | “Se a nota de entrega, for emitida como simples remessa o que vale sempre vai ser a nota fiscal de faturamento. Se for uma nota fiscal de entrega, o que vale é a nota fiscal de entrega sim seria tributado por esta, no caso de conclusão vale o faturamento pois é o documento fiscal” | Lido como: conta o **documento fiscal**, não o evento de entrega. A **simples remessa nunca conta** (vale a nota de faturamento). A **nota de entrega que é documento de venda conta**: o adiantamento é aplicado e tributado por ela (IRPJ e CSLL por caixa; PIS e Cofins na emissão dela). Na **conclusão do serviço** vale a nota de faturamento. É a resposta ao art. 223, § 2º, da IN RFB 1.700/2017 (o que ocorrer primeiro, na leitura do documento fiscal). Leitura minha                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | **Sem campo e sem evento de entrega.** O ERP identifica a nota pelo enquadramento do Motor de Regras (CFOP) e **avisa**, sem bloquear, quando se aplica adiantamento contra simples remessa ou quando uma nota de entrega de venda sai sem aplicação. Só texto de regra (documento 128, seção 4; D-N437) |
| **Q139-3**                          | “Sim correto”                                                                                                                                                                                                                                                                             | Na N670 21, o motor lê `"20.99"` onde a carga traz `"20:99"` e **avisa** o contador. A carga fica **como a Receita publicou**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Texto de regra; sem campo e sem mudança de carga                                                                                                                                                                                                                                                         |
| **Q139-4**                          | “Sim, pois até as regras pode mudar de um ano para outro”                                                                                                                                                                                                                                 | O ERP guarda **uma versão por anocalendário**, e o contador confere qual regra vale para o ano de 2024 nas N620 18 e 19 e na N630A 18 (a versão “até 31/12/2025” da planilha de 2026 difere da planilha de 2025)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Estrutura já existe. A carga das três fórmulas de 2024: **Q152-4**                                                                                                                                                                                                                                       |
| **Q139-5**                          | “Sim”                                                                                                                                                                                                                                                                                     | As três listas da seção 5 do documento 139 vão ao contador                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Arquivo Excel gerado (seção 5 deste documento)                                                                                                                                                                                                                                                           |
| **Q140-2**                          | “Só registra”                                                                                                                                                                                                                                                                             | A contumácia (LC 225/2026, arts. 11 a 17) é **só registrada**: a empresa digita notificação, prazo e situação; o ERP **não calcula** o indicador (R\$ 15 milhões, 100% do patrimônio conhecido, 4 ou 6 períodos em 12 meses) nem alerta. Mantém o padrão D-N284                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Nenhuma mudança na proposta do documento 140; **segue esperando a Q140-1**                                                                                                                                                                                                                               |
| **Q140-3**                          | “Seguir com a Recomendação”                                                                                                                                                                                                                                                               | `Participa_Pnct` e `ID_Nivel_Pnct` (propostas do documento 70) **não são criados**; o enquadramento `programa_conformidade` sai do selo Confia ou Sintonia. Se o regulamento nomear o PNCT, crio depois                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Nada no dicionário; entra com o B0b-1 (**espera a Q140-1**)                                                                                                                                                                                                                                              |
| **Q140-4**                          | “Seguir a Recomendação”                                                                                                                                                                                                                                                                   | O “ano do benefício” do teto do bônus de adimplência (R\$ 250 mil, R\$ 500 mil e R\$ 1 milhão, art. 41, § 3º) conta **períodos de 12 meses desde o primeiro direito ao bônus**; o parâmetro permite trocar para o ano-calendário                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Regra do B0b-1; sem campo além dos do documento 140                                                                                                                                                                                                                                                      |
| **Q144-1 a Q144-12**                | “Seguir com as recomendacoes”                                                                                                                                                                                                                                                             | Adotadas as doze recomendações do documento 38, seção 1.5c (resumo abaixo). As estruturas já estão no dicionário desde a revisão 26 (`Cad_Portal_Sincronizacao`, `Mov_Duimp_Reimportacao_Conflito`, `Mov_Locacao_Pagamento`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | **Só carga:** a permissão “Decidir conflito de reimportação” em `Cad_Permissao`. **Nenhum campo novo**                                                                                                                                                                                                   |

**O que as doze respostas da Q144 fixam** (documento 144; recomendações adotadas):

- **Q144-1 a Q144-5 (leitura pela API do Portal):** credencial por **chave de acesso** no cofre, por empresa importadora, e certificado só onde o Portal o exigir, começando pelo ambiente de treinamento; leitura **a cada 6 horas**, com janela de **30 dias** para trás e o botão “atualizar agora” (`Periodicidade_Horas` e `Janela_Dias` de `Cad_Portal_Sincronizacao`); o limite próprio de chamadas só depois de ver o limite real no treinamento (`Maximo_Chamadas_Por_Hora` fica sem valor até lá); só a **Duimp registrada**, sem os valores calculados de rascunho; a permissão **“Decidir conflito de reimportação”** e, sem decisão, vale o valor do usuário, com aviso, sem bloquear custo nem fechamento; Duimp, Catálogo e PCCE, **cada um com a sua linha de configuração**, que você liga ou desliga.
- **Q144-6 (despesas da nota):** a base da proporção é o **valor do item na nota, antes das despesas**, e a regra vale para **toda nota de entrada** com frete, seguro, outras despesas ou desconto no cabeçalho.
- **Q144-7 (tabelas do Portal):** carrego **todas as que a API listar**, como provisórias, e as duas do link (regimes e fundamentos legais) primeiro.
- **Q144-8 a Q144-12 (locação):** a data em que a pessoa física passou o limite fica guardada e a regra de início da antecipação de 120% é **parâmetro com vigência**; agrupamento de partes relacionadas manual, com aviso; IPCA acumulado até o mês anterior, pela série de cotação; aluguel recebido em **três casos** (locador pessoa jurídica, pessoa física com nota e pessoa física sem nota); retenção no aluguel pago calculada em **zero, com aviso**, até haver regra do contador (reaproveita `Valor_Irrf_Retido` e a tabela de retenção do Contas a Pagar); crédito de IBS e CBS **só com NFS-e de locador contribuinte**, com aviso quando não houver crédito; recibo do aluguel sem nota **anexado no GED**, com aviso quando faltar e sem bloquear o pagamento. **O contador ainda confirma as Q144-8, Q144-10, Q144-11 e Q144-12** (documento 38, seção 2.3); até lá, tudo provisório.

## 3. O que muda nos documentos anteriores

- **Documento 127, seção 4.3 (mudança de critério):** onde diz “o ERP **exclui** do caixa os recebimentos…”, vale agora “o ERP **indica** o que deveria ser ajustado e o usuário **confirma**”. A parte da transição de caixa para competência (o ERP “propõe o valor”) já estava no mesmo padrão e não muda.

- **Documento 128, seção 6.4 (exclusão do Refis):** o aviso depende do parâmetro da Q128-5 (e não do contador marcar na hora). **Seção 8:** Q128-3 a Q128-5 respondidas; Q128-6 respondida (local da operação e PIS e Cofins na emissão da nota); Q128-7 respondida (conta o documento fiscal: a simples remessa nunca conta e a nota de entrega de venda conta; na conclusão vale o faturamento; D-N437).

- **Documento 128, seção 6.5 (Y681 zerado):** o zero é aceito (Q128-4).

- **Documento 144 e documento 38, seção 1.5c:** as doze perguntas saem da lista aberta; o dicionário não muda.

- **Documento 38, seção 2.2:** do item “Regime de caixa no presumido” saem o “Y681 zerado”, a “mudança de critério” e o “PIS e Cofins do adiantamento de clientes”; fica o resto.

- **Documento 128, seção 2 (adiantamento):** a ambiguidade (c) está respondida: o PIS e a Cofins do adiantamento em caixa são tributados na emissão da nota, não no recebimento.

- **Documento 128, seção 4 (entrega antes do faturamento):** não há evento de entrega a criar; vale o documento fiscal, como na Q128-7.

- **Adiantamento de clientes:** o desenho do IBS e da CBS, do local e do abatimento está no **documento 153** (Q152-3, D-N436).

## 4. O que entra na revisão 28 com este lote

| Item                                                                                                                                                                                                                                          | Entidades | Campos  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|---------|
| `Mes_Competencia` em `Mov_Ecf_Apuracao_Linha_Valor` (Q128-3)                                                                                                                                                                                  | 0         | +1      |
| `Criterio_Reconhecimento_Aplicado` em `Mov_Apuracao_Irpj_Csll` (Q127-2)                                                                                                                                                                       | 0         | +1      |
| `Cad_Atividade_Presuncao_Mapa` (Q127-3): ID, empresa (opcional), prefixo do CNAE principal, prefixo da NBS, prefixo do CFOP, prioridade, atividade de presunção, exige segregação, observação fiscal, `Situacao_Dado` e a vigência com motivo | +1        | +12     |
| `ID_Atividade_Presuncao` em `Mov_Nota_Fiscal_Saida_Item` (Q127-3)                                                                                                                                                                             | 0         | +1      |
| `ID_Natureza_Operacao_Cambial_Royalty` em `Mov_Pedido_Venda_Item` (Q127-5) e o valor `id_natureza_operacao_cambial` em `Tipo_Resultado`                                                                                                       | 0         | +1      |
| **Subtotal aprovado**                                                                                                                                                                                                                         | **+1**    | **+16** |
| `Presumido_Somente_Por_Refis` em `Cad_Empresa_Perfil_Fiscal` (Q152-1, a aprovar)                                                                                                                                                              | 0         | +1      |
| `Mov_Apuracao_Ajuste_Criterio` (Q152-2, a aprovar; 11 campos)                                                                                                                                                                                 | +1        | +11     |
| **Total se tudo for aprovado**                                                                                                                                                                                                                | **+2**    | **+28** |

Sobre a revisão 27 (991 entidades e 10.795 campos), isso dá **992 e 10.811** com o subtotal aprovado e **993 e 10.823** com tudo. O número final depende de **todas as outras pendências** que entrarem na revisão 28 (Q93-6 e o B5, por exemplo); estas contas valem só para este lote.

## 5. O que entreguei

**Arquivo 09 da consulta à Receita** (`09-Pergunta-9-P200-26-e-P400-21-Teste-do-SE-sem-o-Adicional.txt`). Mesmo formato dos oito anteriores: assunto, canal, o texto para colar e a resposta pedida. A ordem de envio passou a “9 de 9” (o cabeçalho do arquivo 08 foi atualizado para “8 de 9”). **Nada foi enviado.**

**Listas para o contador** (`Listas-Contador-Formulas-ECF-Leiaute-12.xlsx`), com colunas amarelas para a resposta e a observação:

| Lista | Conteúdo                                                                                                                                    | Linhas              |
|-------|---------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| 1     | Fórmulas que existem só na carga de 2026 (125 de linhas criadas em 2026, 15 do bloco S e a P200 24), com o texto como a Receita publicou    | 141                 |
| 2     | As cinco diferenças reais: M350A 171, N670 21, N620 18, N620 19 e N630A 18, com a fórmula de 2025, a de 2026, a leitura do ERP e a pergunta | 5                   |
| 3     | Os cinco grupos de fórmulas iguais nas duas planilhas, mas suspeitas: N660 5 a 9, N610 3, N660 12.01, N670 12 e M350R 267                   | 5 grupos (9 linhas) |

Contagens da carga da revisão 25, como no documento 139 (a revisão 26 dividiu a P200 26 e a P400 21 em duas linhas cada). A lista 3 **vale só se a Receita disser que é erro**; enquanto isso o ERP segue a fórmula publicada e avisa (Q139-2, ainda sem resposta).

**Documento 153** (desenho do adiantamento de clientes, que você autorizou na Q152-3): Word entregue junto; você respondeu as Q153-1 a Q153-5 (D-N438) e sobra a Q153-6 (seção 1.3b do documento 38).

## 6. Perguntas

| Id         | Pergunta                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Recomendação                                                                                                      |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Q152-1** | **Parâmetro da Q128-5.** Leio “o contador parametriza” como um indicador no perfil fiscal: `Presumido_Somente_Por_Refis` (booleano, **opcional**, na vigência do perfil). Vazio quer dizer que o contador não respondeu, e o aviso da exclusão do Refis **não dispara**. Aprova o campo (+1)? Ou o parâmetro fica em outro lugar?                                                                                                                                                                                                                                                              | **Sim ao campo** no perfil, onde já está `Optante_Refis`                                                          |
| **Q152-2** | **Confirmação da mudança de critério (Q127-4).** O ERP **calcula** a lista do que deveria ser ajustado, sem guardar. O que fica guardado é a **confirmação do usuário**. Proponho `Mov_Apuracao_Ajuste_Criterio` (**+1 entidade, 11 campos**): identificador, apuração, título e documento fiscal (opcionais), tipo da mudança (competência para caixa ou caixa para competência), valor sugerido, valor confirmado (opcional), situação (proposto, confirmado ou recusado), usuário e data da confirmação e motivo. Aprova? Ou basta registrar a confirmação no histórico geral de auditoria? | **Sim, a entidade**: a confirmação altera o valor da base e precisa de rastro por título                          |
| **Q152-4** | **Fórmulas de 2024 (Q139-4).** Carrego, com `Situacao_Dado` provisório, as **três fórmulas da planilha do leiaute 11** (N620 18, N620 19 e N630A 18) como versão do anocalendário 2024, e a versão “até 31/12/2025” da planilha de 2026 passa a valer só de 01/01/2025 a 31/12/2025? O contador confere. Nenhum campo novo (3 linhas de carga)                                                                                                                                                                                                                                                 | **Sim, provisório.** O `Motivo_Vigencia` registra a origem (planilha de 2025 e a mudança de regra, leitura minha) |

Continuam abertas, sem mudança: **Q140-1** (as cinco entidades do documento 140), **Q132-5** (pontos 1 e 2 da pergunta 8), **Q139-1** (reescrever a pergunta 10 da consulta, documento 98, seção 3.10) e **Q139-2** (o motor segue a fórmula como publicada nas divergências herdadas). Se você já as respondeu em outra mensagem, me diga o número.

## 7. Limites

- Li a sua resposta da Q128-6 como a regra do local da operação para o **serviço**; para a **mercadoria** vale o mesmo critério do dicionário (destino da entrega), que não foi tema da resposta.
- A leitura “indicador no perfil” da Q128-5 e a entidade da Q152-2 são **propostas minhas**: você ainda não viu as listas de campos, e elas só entram depois da aprovação.
- A contagem da seção 4 não inclui nenhuma outra pendência da revisão 28.
- Nenhum arquivo foi enviado à Receita, e nada foi validado pelo contador.

# Origem: documento 179

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Consulta à Receita Federal — Todas as Dúvidas, Reescritas — Documento 179

*Reescreve a consulta do documento 98 e reúne, num só lugar, **tudo o que o desenho do dicionário precisa que a Receita esclareça**: as nove perguntas da ECF que já existiam, mais as que surgiram depois (Y520, Refis, lucro presumido, EFD-ICMS/IPI e reforma tributária). Cada pergunta traz o texto pronto para colar, o que se pede de resposta e a leitura que o ERP adota enquanto a Receita não responde. **O envio é seu**: nada foi enviado à Receita, e este documento não altera o dicionário.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

São **26 perguntas** em quatro blocos, mais um anexo com o que **não** é da Receita:

| Bloco | Perguntas | Assunto | Canal sugerido |
|---|---|---|---|
| A | 1 a 10 | ECF: erros e lacunas da planilha das tabelas dinâmicas e do manual (leiaute 12) | Fale Conosco, Empresa, SPED, ECF |
| B | 11 a 16 | ECF: Y520, Refis, lucro presumido e regime de caixa | Fale Conosco, Empresa, SPED, ECF (as 15 e 16 podem pedir outro canal; ver a seção 2) |
| C | 17 a 20 | EFD-ICMS/IPI: tabelas do validador, Guia Prático e registro 1601 | Fale Conosco, Empresa, SPED, EFD ICMS/IPI (confira o nome na página) |
| D | 21 a 26 | Reforma tributária: transição de 2026, cadastro, redução de 0,1 ponto e bônus de adimplência da CSLL | Canal da Receita para a reforma tributária (confira na página) |

**Mudanças em relação ao documento 98.**

1. As perguntas **1 a 9** seguem como estavam, com o texto enxugado (sem as tabelas de evidência, que ficam no documento 98).
2. A **pergunta 10** (divergências herdadas das fórmulas, da Q139-1) entra **só como rascunho**: o texto das fórmulas está na planilha do leiaute 12, que **não está no meu ambiente**. Falta a planilha para fechá-la (Q179-3).
3. As perguntas **11 a 26** são novas. Vêm das listas do documento 38: as que o contador deixou em aberto e que só a Receita responde, e as que a conferência das tabelas do validador e do FAQ deixou sem fonte.
4. Cada pergunta traz **a leitura adotada**: o que o ERP faz até a resposta chegar. Nenhuma delas muda campo do dicionário; a resposta só ajusta parâmetro com vigência ou regra do Motor.

**O que não vai para a Receita** (SEFAZ de cada UF, ENCAT, Comitê Gestor do IBS, contador) está no anexo, seção 5.

## 2. Como enviar

- **Canal da ECF:** Fale Conosco da Receita, área Empresa, SPED, ECF (https://www.gov.br/receitafederal/pt-br/canais_atendimento/fale-conosco/empresa/sped/ecf). O formulário costuma pedir identificação do contribuinte e um assunto; confira o nome exato das opções na hora do envio.
- **Uma pergunta por protocolo** funciona melhor: a resposta vem mais objetiva e cada uma pode ser acompanhada separadamente. As perguntas 1, 2 e 3 também podem ir juntas (mesma planilha).
- **Peça sempre o fundamento** (artigo da norma, ou previsão de correção da planilha com a data), para registrar a vigência no ERP.
- **Orientação, e não consulta formal.** Pelo que conheço, o Fale Conosco dá orientação e não substitui a consulta formal sobre a interpretação da legislação tributária, que tem rito próprio. As perguntas de **leiaute, validação e preenchimento** (blocos A, B1 a B3 e C) são do tipo que o Fale Conosco responde. As de **interpretação da lei** (15, 16 e o bloco D) talvez peçam consulta formal; **o contador decide o canal** (Q179-2). Não conferi o rito da consulta formal nesta sessão.
- **Anexe** a linha da planilha ou o trecho do manual, se o formulário permitir. Cada pergunta já traz a fórmula ou o trecho transcrito, então o texto vale sozinho.

**Ordem de envio recomendada** (da que mais bloqueia o cálculo à que menos bloqueia): 3, 1, 2, 7, 4, 5, 6, 8, 9; depois os blocos B, C e D, na ordem em que aparecem.

## 3. Perguntas

### Bloco A — ECF: planilha das tabelas dinâmicas e manual (leiaute 12)

*Fontes: Manual de Orientação do Leiaute 12 da ECF (atualização de julho/2026, Anexo ao Ato Declaratório Executivo Cofis nº 02/2026, 622 páginas) e planilha das tabelas dinâmicas (versão de 24/09/2026). As páginas citadas são as do manual. Competência da Cofis (IN RFB 2.004/2021, art. 4º).*

#### Pergunta 1 — Referência `M(344)` e `M(170)` nas linhas M350A 171 e M350R 345

**Assunto sugerido:** Leiautes (tabelas dinâmicas). **Bloqueia o cálculo:** sim, a base da CSLL antes da compensação de base negativa.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as linhas 171 do M350A e 345 do M350R têm as fórmulas `M350(169) - M350(170) + M(344)` e `M350(343) - M350(344) + M(170)`. As referências `M(344)` e `M(170)` estão sem o número da tabela, diferente de todas as outras referências do M350. Nas linhas equivalentes do M300 (M300A 171 e M300R 345) a referência vem completa, `M300(344)` e `M300(170)`. Pergunto: (1) a intenção é `M350(344)` e `M350(170)`, ou seja, a compensação da base negativa do próprio período da outra atividade (rural e geral), espelhando o M300? (2) Se for, a planilha será corrigida e em qual versão? (3) Enquanto isso, o PVA da ECF calcula essas linhas com qual referência?

**Resposta pedida:** confirmar a referência correta e a data da correção da planilha.

**Leitura adotada:** `M350(344)` e `M350(170)`, espelhando o M300.

#### Pergunta 2 — Fórmulas com `FIM_SE` ou parênteses que não fecham (N660 3, N600 24 e 36, P200 25210 a 25250, P300 9)

**Assunto sugerido:** Leiautes (tabelas dinâmicas). **Bloqueia o cálculo:** sim, a CSLL apurada da estimativa e as linhas do adicional da LC 224/2025.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), a fórmula da linha 3 do registro N660 ("CSLL Apurada") tem três `SE` e apenas dois `FIM_SE`: `SE (N660(2) <= 0) ENTAO 0 SENAO SE (0020.IND_ALIQ_CSLL() = "1") ENTAO N660(2) * 0,09 SENAO SE (0020.IND_ALIQ_CSLL() = "3") ENTAO N660(2) * 0,20 SENAO N660(2) * 0,15 FIM_SE FIM_SE`. É a única com blocos SE/FIM_SE desbalanceados (a linha 2 do N670 tem três e três). Conferindo a planilha também achamos parênteses que não fecham: N600 24 e N600 36 (um `)` a mais no final), P200 25210 a 25250 (por exemplo `(P200(2)/P200("25.110"))*P200("25.200"))*0,016 *0,1`, com um `)` a mais) e P300 9 (a condição do `SE` está sem parênteses e a expressão tem 25 `(` e 23 `)`). Pergunto: (1) no N660 3 falta um `FIM_SE` no final, sem outra mudança de lógica? (2) Nas demais linhas, a intenção é remover o `)` a mais (N600 24 e 36), abrir o `(` que falta antes de `P200(2)/...` (P200 25210 a 25250) e fechar os parênteses do P300 9? Podem indicar a fórmula correta de cada uma? (3) A planilha será corrigida e em qual versão?

**Resposta pedida:** confirmar que no N660 3 falta só o `FIM_SE` e indicar a fórmula correta das demais linhas.

**Leitura adotada:** falta um `FIM_SE` no final do N660 3, sem outra mudança; nas outras linhas o ERP não carrega a fórmula sozinho e pede revisão do contador.

#### Pergunta 3 — Fórmulas da CSLL que não tratam as alíquotas 7 e 8 (12% e 17,5%)

**Assunto sugerido:** Leiautes (tabelas dinâmicas) e Alíquota da CSLL. **Bloqueia o cálculo:** sim, para clientes dos segmentos que mudaram de alíquota.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as fórmulas da CSLL nas linhas N660 3, N670 2, P500 2, T181 6 e U182 2 só tratam os valores de IND_ALIQ_CSLL 1, 3 e 5. As orientações das próprias linhas (N670 2 e T181 6, por exemplo) já listam os códigos 7 (9%/12%) e 8 (15%/17,5%), criados pela LC 224/2025 conforme o manual (item de alterações do leiaute, p. 620), mas a fórmula não tem ramo para 7 nem 8: o valor 7 cai em 15% (N660 3, N670 2 e P500 2) ou em 15%/20% (T181 6 e U182 2), e o 8 também. Já a linha P500 18300 (bloco LC 224/2025) trata o 7 com 9% em T01/2026 e 12% depois, e o 8 com 15% em T01/2026 e 17,5% depois. Pergunto: (1) qual a fórmula correta dessas cinco linhas para os anos-calendário 2026 e 2027, com os códigos 7 e 8, e a regra da P500 18300 (9% ou 15% só em T01/2026) vale também para a estimativa mensal e a apuração anual? (2) Qual o período exato em que passa a valer o 12% (9% até 31/03/2026 e 12% de 01/04/2026, como entendemos) e como a ECF reparte o ano nos meses (A01 a A12) e trimestres (T01 a T04)? (3) Nas linhas T181 6 (arbitrado) e U182 2 (imunes e isentas), a condição `0000.DT_INI() >= "2021-01-01"` não tem data final; para 2022 em diante, uma PJ com código 4 (15%) deve mesmo ter 20% nos trimestres T03 e T04? Se não, a planilha será corrigida e em qual versão? (4) Para 2028 em diante, quais códigos de IND_ALIQ_CSLL valem para cada segmento da Lei 7.689, art. 3º?

**Resposta pedida:** a fórmula correta (ou a previsão de correção e a versão da planilha), mais o início exato do 12% e do 17,5% no ano.

**Leitura adotada:** o ERP **para e avisa** nas cinco linhas quando o contador escolhe 7 ou 8, e espera a resposta do contador. Não calcula com 15% nem com 20%.

#### Pergunta 4 — Lista de valores válidos de `IND_ALIQ_CSLL` contra a regra de validação e o texto do campo

**Assunto sugerido:** Leiautes e Mensagens de erro do PVA. **Bloqueia o cálculo:** parcial; o ERP avisa antes de gerar.

**Texto para colar:**

> Prezados, no manual da ECF (leiaute 12, atualização de julho/2026), registro 0020, campo 2 (IND_ALIQ_CSLL), a coluna de valores válidos traz [1;3;4] (p. 81), mas o texto do campo descreve também 7 (9%-12%) e 8 (15%-17,5%), e o quadro de alterações do leiaute (p. 620) diz que o campo criou "duas novas alíquotas transitórias – 12% e 17,5% – para os anos de 2026/27, conforme LC 224/25". A regra REGRA_PREENCHIMENTO_IND_ALIQ_CSSL (p. 92) verifica, para ano da ECF maior ou igual a 2019, se o campo é igual a "1" ou "4", o que gera erro para 3, 7 e 8. Pergunto: (1) quais valores o PVA aceita hoje para cada ano-calendário (2025, 2026, 2027 e 2028 em diante)? (2) Uma instituição com alíquota de 20% (código 3) e uma PJ com a alíquota transitória de 12% ou 17,5% (códigos 7 e 8) devem preencher qual código? (3) A lista de valores válidos e a regra da p. 92 serão atualizadas e em qual versão do leiaute ou do PVA?

**Resposta pedida:** a tabela de valores aceitos por ano-calendário e a previsão de atualização.

**Leitura adotada:** o domínio `indicador_aliquota_csll_ecf` mantém 1, 3, 4, 7 e 8, com a vigência de cada valor como parâmetro e a situação "a confirmar".

#### Pergunta 5 — Funções usadas nas fórmulas e sem definição

**Assunto sugerido:** Leiautes (tabelas dinâmicas). **Bloqueia o cálculo:** parcial; a leitura foi validada em dois arquivos reais de 2025.

**Texto para colar:**

> Prezados, as fórmulas da planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026) usam as funções T_DRE, DEBITO, CREDITO, MESES_PERIODO, BAL_RED, PERIODO_ATUAL e PERIODO_ANTERIOR, que não encontramos definidas no manual de orientação (atualização de julho/2026) nem em outro documento publicado. Pergunto: (1) existe um documento que descreva essas funções (parâmetros, sinal do retorno, tratamento de saldo zero)? (2) Pela nossa leitura, DEBITO(x) devolve x se x for positivo e 0 caso contrário; CREDITO(x) devolve o módulo do valor se for crédito e 0 caso contrário; T_DRE(x) devolve o saldo no sinal da DRE (débito positivo, crédito negativo); MESES_PERIODO() devolve 3 no trimestre, 1 na estimativa mensal e 12 no ano-calendário; BAL_RED(p) devolve o campo 0010.MES_BAL_RED do mês p. Está correto? (3) Como MESES_PERIODO() se comporta em apuração anual com suspensão ou redução, em início ou encerramento de atividade e em fusão, cisão e incorporação? (4) Em SOMA(N620("20.01";"A01":PERIODO_ANTERIOR())), o intervalo termina no mês anterior ao mês em cálculo, sem incluí-lo?

**Resposta pedida:** a definição de cada função, ou a confirmação das leituras acima e o tratamento dos casos de borda.

**Leitura adotada:** as leituras do próprio texto, testadas contra dois arquivos reais de ECF de 2025 (documento 93, seção 9).

#### Pergunta 6 — Regras de obrigatoriedade do registro Y520 que se contradizem

**Assunto sugerido:** Mensagens de erro do PVA e Leiautes. **Bloqueia o cálculo:** não; afeta a geração do arquivo.

**Texto para colar:**

> Prezados, no manual da ECF (leiaute 12, atualização de julho/2026), as regras de validação do registro Y520 (p. 563) dizem: REGRA_Y520_OBRIGATORIO_R: quando 0020.IND_REC_EXT = "S", deve existir Y520.TIP_EXT = "R" e não pode existir Y520.TIP_EXT = "P"; REGRA_Y520_OBRIGATORIO_P: quando 0020.IND_PGTO_EXT = "S", não pode existir Y520.TIP_EXT = "R" e deve existir Y520.TIP_EXT = "P". Para a PJ que recebeu e também pagou valores do exterior no mesmo ano (as duas indicações "S"), as duas regras não podem ser cumpridas ao mesmo tempo. Pergunto: (1) qual o preenchimento correto do Y520 e dos campos IND_REC_EXT e IND_PGTO_EXT nesse caso? (2) A redação das regras será corrigida (por exemplo, retirando o "não existe" do outro tipo) e em qual versão do PVA? (3) A p. 562 diz que o registro é "habilitado" para quem recebeu ou pagou e as regras o tratam como obrigatório com erro: qual vale? (4) Como o PVA se comporta hoje com os dois indicadores em "S"? (5) Ainda no Y520, a regra REGRA_FORMA_PAGTO_INVALIDA (p. 564) diz que gera erro quando TIP_EXT = "P" e FORMA é diferente de "4", ou quando TIP_EXT = "R" e FORMA é diferente de "5", mas o quadro do campo FORMA (p. 563) diz que a forma 4 só vale para "R" e a 5 só para "P", e o exemplo do manual (p. 564) é um "R" com forma 1 (câmbio). O texto correto da regra é "igual a" em vez de "diferente de" (erro quando P usa a forma 4 ou R usa a forma 5)? Em qual versão será corrigida?

**Resposta pedida:** a forma correta de informar recebimento e pagamento no mesmo ano, o texto correto da regra `REGRA_FORMA_PAGTO_INVALIDA` e o comportamento atual do PVA.

**Leitura adotada:** o ERP gera os registros `R` e `P` que existirem nos dados, avisa o contador quando os dois indicadores estão em "S" e não decide sozinho. Na forma de pagamento segue o quadro do campo (4 só para recebimento, 5 só para pagamento) e o exemplo do manual, não a letra da regra.

#### Pergunta 7 — Percentual `0,348` em vez de `0,384` na linha P500 18200

**Assunto sugerido:** Leiautes (tabelas dinâmicas). **Bloqueia o cálculo:** sim, o tributo pago a maior do lucro presumido na transição da LC 224/2025.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), a linha 18200 do registro P500 ("Base de Cálculo Adicionado a Maior no Trimestre") usa, no terceiro termo, `((P400(5)/P400("20.110"))*P500("18.100"))*0,348 *0,1`. Os outros termos usam 0,12 e 0,32, e as linhas equivalentes (P400 20230 e P200 25250) usam 0,384 para a faixa de 38,4%. Pergunto: (1) o percentual correto é 0,384 (troca de dígitos) ou 0,348 é intencional? (2) Se for erro, a planilha será corrigida e em qual versão? (3) O PVA da ECF já calcula com 0,384?

**Resposta pedida:** confirmar o percentual e a data da correção.

**Leitura adotada:** 0,384, com aviso ao contador.

#### Pergunta 8 — P130: linhas 74 a 77 (demais atividades), receita de 38,4% sem linha e orientação da linha 6 citando `P130/68`

**Assunto sugerido:** Leiautes (tabelas dinâmicas). **Situação:** o ponto 3 você aprovou (Q134-6); os pontos 1 e 2 aguardam a Q132-5 (se não os aprovar, apague-os do texto antes de enviar). **Bloqueia o cálculo:** não; o ERP avisa.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), registro P130 (Demonstração das Receitas Incentivadas do Lucro Presumido), observamos três pontos. (1) As linhas 74 a 77 pertencem ao bloco "DEMAIS ATIVIDADES" (rótulo da linha 73, e a fórmula da linha 78 as trata como lucro presumido das demais atividades), mas a descrição das quatro linhas diz "beneficiado com a redução do imposto de renda", e a regra de validação do X280 que soma as receitas de reduções (REGRA_RECEITA_REDUCOES) soma as linhas 74 a 77 como receita de reduções. As linhas 74 a 77 são a receita sem benefício (demais atividades), como entendemos, e a descrição e a regra do X280 serão corrigidas? (2) O P130 não tem linha para a receita sujeita ao percentual de 38,4%, mas o P200 linha 10 inclui P200(9)*0,384, e a orientação das linhas P130/6, 15, 24, 33, 42, 51, 60, 69 e 78 diz que a soma dos lucros presumidos deve coincidir com o P200/10. Como deve preencher o P130 a pessoa jurídica com receita a 38,4% (Empresa Simples de Crédito, LC 167/2019) que tem isenção ou redução do imposto? (3) A orientação da linha P130/6 cita "P130/68" na lista de linhas cuja soma deve coincidir com o P200/10, enquanto as orientações das outras oito linhas (15, 24, 33, 42, 51, 60, 69 e 78) citam "P130/78"; a linha 68 é a receita sujeita a 32% do bloco de reinvestimento, e não um lucro presumido. É erro de digitação, e o correto é P130/78? A planilha será corrigida e em qual versão? Pedimos, para os três pontos, a resposta com o fundamento (artigo da norma ou previsão de correção, com a data).

**Resposta pedida:** a natureza das linhas 74 a 77, como preencher o P130 com receita de 38,4% e a correção da orientação da linha 6, com a versão.

**Leitura adotada:** as linhas 74 a 77 são receita sem benefício; a orientação da linha 6 vale com `P130/78`; a receita de 38,4% fica sem linha no P130, com aviso ao contador.

#### Pergunta 9 — P200 26 e P400 21 (versões de 2026): o teste do `SE` não inclui o adicional da LC 224/2025

**Assunto sugerido:** Leiautes (tabelas dinâmicas) e LC 224/2025. **Situação:** texto aprovado por você (Q135-6). **Bloqueia o cálculo:** não; o ERP segue a fórmula publicada e avisa.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as versões "a partir de 01/01/2026" das linhas P200 26 (base de cálculo do imposto sobre o lucro presumido) e P400 21 (base de cálculo da CSLL) testam, no `SE`, a base sem o adicional da LC 224/2025 e somam o adicional só dentro do `ENTAO`. P200 26: `SE (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) > 0) ENTAO (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) + SOMA(P200("25.210":"25.250"))) SENAO 0 FIM_SE`. P400 21: `SE (SOMA(P400(6:17)) - SOMA(P400(18:20)) > 0) ENTAO (SOMA(P400(6:17)) + SOMA(P400("20.210":"20.230")) - SOMA(P400(18:20))) SENAO 0 FIM_SE`. Com isso, se a base sem o adicional for zero ou negativa, o resultado é 0 e o adicional positivo não é somado (por exemplo, na P200 26: soma das linhas 10 a 21 = 10.000,00, deduções = 10.500,00 e adicional = 800,00 dão 0; se o teste incluísse o adicional, a base seria 300,00). Pergunto: (1) o teste do `SE` sem o adicional é intencional, de modo que o adicional só entra quando a base sem ele é positiva? (2) Se for intencional, qual o fundamento (artigo da LC 224/2025 ou da regulamentação)? Se não for, a planilha será corrigida e em qual versão? (3) Qual dessas leituras o PVA da ECF aplica hoje na validação da P200 26 e da P400 21?

**Resposta pedida:** se o teste é intencional, o fundamento e como o PVA valida a linha; ou a previsão de correção da planilha, com a versão.

**Leitura adotada:** a fórmula **como publicada** (o adicional é descartado quando a base sem ele não é positiva), com aviso ao contador quando o caso ocorrer.

#### Pergunta 10 — Divergências herdadas das fórmulas entre as planilhas de 2025 e 2026 (RASCUNHO: falta a planilha)

**Assunto sugerido:** Leiautes (tabelas dinâmicas). **Situação:** **rascunho incompleto**; não enviar até a Q179-3. Esta pergunta nasce da Q139-1 (documento 139, seção 4).

**O que já sei** (documentos 136 e 139): das 372 fórmulas da planilha de 2025, 364 são iguais às da carga do ERP e 8 diferem. Das sete divergências que o documento 136 apontou, **cinco já estavam na planilha de 2025** (N660 5 a 9, N610 3, N660 12.01, N670 12 e M350R 267), a **N670 21 mudou em 2026** (o ERP a lê como `"20.99"`, com aviso) e a **N610 75.60 é linha nova**. As versões "até 31/12/2025" das N620 18 e 19 e da N630A 18 diferem entre as planilhas de 2025 e 2026 (leitura minha: mudança de regra entre 2024 e 2025).

**O que falta:** a fórmula exata de cada linha, nos dois anos, e **o que a leitura do ERP considera errado** em cada uma. Esse texto vem da planilha, que não está no meu ambiente. Com ela, escrevo a pergunta no formato das anteriores (fórmula transcrita, o que observamos, o que perguntamos).

**Texto para colar:**

> *(a completar com as fórmulas da planilha)* Prezados, comparando as planilhas das tabelas dinâmicas da ECF dos leiautes de 2025 e de 2026 (versão de 24/09/2026), as linhas N660 5 a 9, N610 3, N660 12.01, N670 12 e M350R 267 trazem a mesma fórmula nos dois anos, que nos parece inconsistente com [a descrição da linha / o manual]; a N670 21 mudou em 2026; a N610 75.60 é nova; e as versões anteriores a 31/12/2025 das N620 18 e 19 e da N630A 18 diferem entre as duas planilhas. Pergunto, para cada linha: [fórmula correta / intenção / versão da correção].

**Leitura adotada:** o motor segue a fórmula como publicada e avisa o contador (Q139-2).

### Bloco B — ECF: Y520, Refis, lucro presumido e regime de caixa

*Perguntas novas. Vêm do documento 38 (seção 2.2), onde o contador as tinha como pendência, mas a resposta depende de como a Receita e o PVA tratam o caso. As perguntas 11 a 14 são de preenchimento e validação.*

#### Pergunta 11 — Y520: estorno ou devolução em ano diferente do pagamento (`VL_PERIODO` negativo)

**Assunto sugerido:** Leiautes e Mensagens de erro do PVA. **Origem:** Q100-14.

**Texto para colar:**

> Prezados, no registro Y520 da ECF (leiaute 12, manual de julho/2026), quando há estorno ou devolução de um pagamento ou recebimento do exterior em ano-calendário diferente do original, o valor líquido da chave do Y520 do ano do estorno pode ficar negativo. O manual não diz se o campo VL_PERIODO aceita valor negativo. Pergunto: (1) o campo aceita valor negativo, e o PVA valida? (2) Se não aceita, como informar o estorno ocorrido em ano posterior: reduzindo o valor do ano do pagamento original (por ECF retificadora), informando zero, ou de outra forma? (3) Há fundamento (artigo ou orientação) para registrar?

**Resposta pedida:** a forma de informar o estorno em ano diferente e se o campo aceita valor negativo.

**Leitura adotada:** o estorno reduz o pagamento; o ERP avisa quando a soma da chave ficar negativa, sem bloquear.

#### Pergunta 12 — Y520: informar mais do que o manual exige

**Assunto sugerido:** Leiautes (Y520). **Origem:** Q110-11.

**Texto para colar:**

> Prezados, no registro Y520 da ECF (leiaute 12, manual de julho/2026), o manual condiciona a informação do cartão e da moeda, e a marcação do indicador do registro 0020 (IND_REC_EXT e IND_PGTO_EXT), ao valor de R$ 120.000,00. Nosso sistema informa todas as operações com o exterior, de qualquer valor, e marca o indicador "S" sempre que há linha no Y520. O PVA aceita o arquivo. Pergunto: (1) informar operações abaixo do corte, com cartão e moeda, é aceito e não traz consequência (malha, intimação, inconsistência)? (2) A marcação do indicador "S" com todas as operações, e não só as acima do corte, está correta? (3) O corte de R$ 120.000,00 é por operação, por chave do Y520 ou por total do ano?

**Resposta pedida:** confirmar que informar a mais é aceito e como o corte se aplica.

**Leitura adotada:** o ERP informa tudo (decisão sua de 26/10/2026); o corte volta como parâmetro se o contador não concordar.

#### Pergunta 13 — Y520: encontro de contas com não residente

**Assunto sugerido:** Leiautes (Y520). **Origem:** Q111-10.

**Texto para colar:**

> Prezados, no registro Y520 da ECF (leiaute 12, manual de julho/2026), quando uma obrigação com pessoa não residente é extinta por compensação (encontro de contas entre um título a pagar e outro a receber do mesmo não residente), sem transferência de recursos, pergunto: (1) a operação entra no Y520 pelo valor integral de cada operação (o pagamento e o recebimento compensados)? (2) Qual FORMA (1 a 6) deve ser informada, já que a tabela do campo FORMA não prevê compensação? (3) A compensação entre títulos de moedas diferentes (moeda de paridade) altera a resposta?

**Resposta pedida:** o tratamento no Y520 do encontro de contas e a FORMA a usar.

**Leitura adotada:** valor integral de cada operação; a FORMA é escolhida pelo usuário na baixa, sem padrão.

#### Pergunta 14 — Refis: trimestre de ingresso, ano da exclusão e Y680

**Assunto sugerido:** Leiautes (Refis, 0010 e Y680). **Origem:** Q128-5 e documentos 128 e 132.

**Texto para colar:**

> Prezados, na ECF (leiaute 12, manual de julho/2026), para a pessoa jurídica optante do Refis (0010.OPT_REFIS) no lucro presumido, o manual não esclarece três pontos. (1) Ingresso no meio do trimestre: o trimestre é tratado como de Refis quando a empresa foi optante em algum dia dele, ou só quando foi optante no trimestre inteiro? (2) Ano da exclusão: a ECF do ano em que a empresa é excluída do Refis pode ficar toda no lucro presumido, ou a exclusão, com apuração pelo lucro real no trimestre seguinte, exige a forma de tributação 3 do manual? Como fica o preenchimento de 0010.OPT_REFIS nesse ano? (3) Como o Y680 trata o mês da adesão e o mês da exclusão (esses meses entram na demonstração)?

**Resposta pedida:** a regra de cada ponto, com o fundamento.

**Leitura adotada:** o trimestre é de Refis quando a empresa foi optante em algum dia dele (documento 128); no ano da exclusão a ECF fica toda no presumido, com aviso e orientação para o ano seguinte (regra sua: o regime não muda no meio do ano).

#### Pergunta 15 — Lucro presumido: P130, P230, P300 9 e X280

**Assunto sugerido:** Leiautes (tabelas dinâmicas) e Imposto de Renda da Pessoa Jurídica. **Origem:** documentos 125 (seção 6) e 132. **Não repete** a pergunta 8: aqui é a condição de uso e a regra de redução.

**Texto para colar:**

> Prezados, sobre o lucro presumido na ECF (leiaute 12, manual de julho/2026, planilha de 24/09/2026), perguntamos: (1) P130 e P230: a condição para preencher esses registros é a pessoa jurídica ser optante do Refis (`IND_RED_ISEN`/isenção ou redução), ou há outra hipótese de uso? (2) Como informar no P130 os percentuais majorados do lucro presumido pela LC 224/2025 e o percentual de 38,4%? (3) A redução por reinvestimento do P300 linha 9 ainda se aplica? A orientação da linha fala em períodos até 2013. (4) A pessoa jurídica no lucro presumido tem direito à redução de 75% do IRPJ da Sudam e da Sudene? Encontramos orientação de consultoria dizendo que o presumido está excluído do benefício, mas a planilha traz P130 e P230. (5) X280: como a Receita confere as reduções do presumido no X280? O manual só traz a conferência da isenção com a P230 linha 6; as demais reduções (as que o P130 e o P300 informam) têm regra de conferência?

**Resposta pedida:** a regra de cada ponto, com o fundamento (artigo da norma ou orientação do manual).

**Leitura adotada:** o desenho segue o P130 como publicado; o ERP não inventa conferência no X280.

#### Pergunta 16 — Regime de caixa no lucro presumido (IN RFB 1.700/2017)

**Assunto sugerido:** Imposto de Renda da Pessoa Jurídica (interpretação). **Origem:** documentos 127 e 128 (seção 4). **Pode exigir consulta formal** (seção 2).

**Texto para colar:**

> Prezados, no lucro presumido com opção pelo regime de caixa (IN RFB 1.700/2017, arts. 214, 215, 223 e 224 e 152 a 155), perguntamos: (1) Qual é a data do recebimento que reconhece a receita: a do pagamento pelo cliente ou a do crédito na conta da empresa? (2) Quais tipos de baixa contam como recebimento: o encontro de contas (compensação) e o recebimento por cartão contam, e em qual data? (3) Retenções na fonte, juros e multa recebidos, e valores em moeda estrangeira: como entram no caixa? (4) Na entrega do bem ou do serviço antes do faturamento (art. 223, § 2º, "o que primeiro ocorrer"), a receita é reconhecida na entrega mesmo sem recebimento ou nota? (5) A versão consolidada da IN (com o art. 223-A e as alterações posteriores) mudou algum desses pontos? (6) Qual é a regra de janeiro e da DCTF para a variação cambial no lucro presumido?

**Resposta pedida:** a resposta de cada ponto, com o artigo.

**Leitura adotada:** o ERP segue o desenho do documento 127 como proposta; na mudança de critério ele só indica o que deveria ser ajustado e o usuário confirma (Q127-4).

### Bloco C — EFD-ICMS/IPI

*Perguntas novas, da conferência das 197 tabelas do validador (documento 172), do Guia Prático v3.2.4 (documentos 167 e 175) e do FAQ v7.8 (documento 176). Só entraram aqui as que a Receita (SPED) responde; as que dependem da SEFAZ de cada UF estão no anexo.*

#### Pergunta 17 — Tabelas do validador: ajustes, benefícios, tabela 5.7 e IPI

**Assunto sugerido:** Leiautes e Tabelas externas (EFD ICMS/IPI). **Origem:** Q172-C2, C3, C5 e C7.

**Texto para colar:**

> Prezados, conferindo as tabelas do validador da EFD ICMS/IPI (arquivos SPEDFISCAL de todas as UFs, baixados em novembro de 2026) com o Guia Prático v3.2.4, perguntamos: (1) Nos 10.626 códigos de ajuste de UF da tabela 5.1.1, o 3º caractere vai de 0 a 3 (apuração própria, ST, DIFAL e FCP) e o 4º de 0 a 5 e 9 (tipo do ajuste). Em qual registro e campo da EFD se informa a subapuração, e o 4º caractere tem relação com ela? Encontramos uma indicação de que ele iria "de 3 a 8", que não bate com as tabelas. (2) O validador traz o catálogo AJ_BENEF_INCENTIVO (3.383 códigos, UF mais 8 dígitos), que o Guia não numera. Em qual registro e campo ele é informado, e qual a relação com a tabela 5.1.1? (3) O campo COD_MOT_REST_COMPET do registro 1255 usa a mesma tabela 5.7 de COD_MOT_REST_COMPL_ST? Só sete UFs (MG, MS, PA, RJ, RO, RS e SE) publicam essa tabela no validador: nas demais, como o contribuinte preenche o motivo? (4) As tabelas de IPI do validador (CL_ENQ_IPI, SELO_CONT_IPI, CLASS_CONTRIB_IPI e ENQ_LEGAL_IPI, esta última sem linhas) são usadas em quais registros e campos? Em particular, o CL_ENQ do C178 e o COD_ENQ do C170 usam quais delas?

**Resposta pedida:** o registro e o campo de cada tabela, e o tratamento das UFs sem tabela.

**Leitura adotada:** `Indicador_Subapuracao` sem mudança; o AJ_BENEF_INCENTIVO fica como catálogo, sem ligação ao ajuste da apuração (só por pessoa); a 5.7 só para as 7 UFs que a publicam, com aviso nas demais; os domínios de IPI ficam como catálogo, sem uso; o COD_ENQ do C170 sai sempre vazio.

#### Pergunta 18 — Como as tabelas do validador chegam e como o PVA as trata

**Assunto sugerido:** Tabelas externas e Validador (PVA) da EFD ICMS/IPI. **Origem:** Q172-E5, Q172-4 e Q172-2.

**Texto para colar:**

> Prezados, para manter atualizadas as tabelas por UF da EFD ICMS/IPI no nosso sistema, perguntamos: (1) Como as tabelas estaduais chegam ao contribuinte e ao PVA (atualização do próprio PVA, pacote no portal do SPED, outro meio)? Existe um endereço oficial para baixar cada arquivo (nome SPEDFISCAL, UF e tabela) com o número da versão? (2) O validador não traz tabelas de Roraima. Isso significa que RR não publica as tabelas, ou que elas estão em outro pacote? Como o contribuinte de RR preenche os códigos? (3) Cerca de 1.065 linhas das versões mais novas têm vigência de um dia (início igual ao fim). O PVA valida essas linhas normalmente, ou trata como erro de cadastro da UF? (4) Quando a versão nova de uma tabela traz o mesmo código com outro texto, a versão antiga continua válida para períodos já escriturados?

**Resposta pedida:** o canal oficial de atualização e o comportamento do PVA nos casos acima.

**Leitura adotada:** a carga é manual por arquivo (a versão mais nova substitui a anterior e só fecha datas ou acrescenta códigos); UF sem tabela: o ERP avisa e pede o código; vigência de um dia carrega como veio, com aviso.

#### Pergunta 19 — Guia Prático: observações, DCTA, C105, 1200 e 4.4.6

**Assunto sugerido:** Leiautes (EFD ICMS/IPI) e Guia Prático. **Origem:** Q175-C2, C3, C4, C5, C6 e C8.

**Texto para colar:**

> Prezados, sobre o Guia Prático da EFD ICMS/IPI v3.2.4 (30/07/2026), perguntamos: (1) COD_OBS nos registros analíticos (C190, C320, C390, C590, C790, C850, C890, D190 e os de bilhete e de Redução Z): informa-se uma observação por combinação de CST, CFOP e alíquota, ou uma por documento? (2) DCTA (registro 1800): a diferença apurada (VL_DIF) é o valor do estorno de crédito (E111) da apuração? (3) C130: os valores de IRRF e de contribuição previdenciária são os destacados no documento, sem recálculo pelo declarante? (4) C105: a UF do recolhimento do ICMS-ST é a UF de consumo do item ou a do local de retirada, e só no leasing ela é informada pelo declarante? (5) Registro 1200: o código da tabela 5.1.1 é obrigatório em todo crédito controlado fora da apuração, e o tipo "CRED_RECEB" corresponde à transferência de crédito recebida? (6) Tabela 4.4.6 (totalizadores parciais da Redução Z): o PVA valida o código do C420 contra o padrão da tabela e a alíquota do C490?

**Resposta pedida:** a resposta de cada ponto, com a página do Guia ou o artigo do Ato COTEPE.

**Leitura adotada:** uma observação por combinação de CST, CFOP e alíquota; a diferença do DCTA vira o estorno de crédito; C130 e C112 "tal como emitido"; o Motor copia a UF do C105 do recolhimento do ICMS-ST; o código da 5.1.1 é obrigatório, com aviso; o aviso do código da 4.4.6 é só aviso.

#### Pergunta 20 — Registro 1601: UFs sem resposta, cartão parcelado, estabelecimento que informa e PR

**Assunto sugerido:** Leiautes (EFD ICMS/IPI, registro 1601) e FAQ. **Origem:** Q177-C1, Q176-11 e Q176-C8.

**Texto para colar:**

> Prezados, o FAQ da EFD ICMS/IPI (v7.8, item 17.6.1) responde sobre o registro 1601 (instrumentos de pagamento) para AL, CE, PB, RN, MG e SC, e diz que o PR dispensa algumas empresas. Perguntamos: (1) Para as demais UFs que exigem o 1601, o cartão de crédito parcelado é informado pelo valor total na data da autorização, sem as parcelas (como respondem AL, CE, PB e RN), ou parcela a parcela pela data do crédito? (2) Existe lista oficial das UFs que exigem o 1601 e da regra de reconhecimento de cada uma? (3) Quando o documento é emitido por uma filial e o dinheiro cai na conta bancária de outra filial, qual estabelecimento informa o 1601: o que vendeu (como respondem AL, CE, RN e MG) ou o titular da conta onde o recebimento ocorreu? Na PB e no PR, o FAQ não diz. (4) No PR, qual é o critério que separa as empresas dispensadas das que entregam o 1601 (regime, porte, faturamento, atividade)?

**Resposta pedida:** a regra de cada UF, ou a indicação de onde consultar.

**Leitura adotada:** cartão de crédito pela competência (autorização, valor total), com aviso nas UFs sem resposta; o estabelecimento é o que vendeu em AL, CE, RN e MG e vazio na PB; o PR não gera o 1601, com aviso, até haver o critério.

### Bloco D — Reforma tributária (CBS, IBS, LC 214 e LC 225)

*Perguntas novas, de interpretação do Decreto 12.955/2026 e das LC 214 e 225. **Provavelmente exigem consulta formal** (seção 2). Vêm das perguntas Q157-C10 a C14 e Q140-5 do documento 38.*

#### Pergunta 21 — Transição de 2026: quem é "desobrigado" e o ressarcimento

**Assunto sugerido:** Reforma tributária, CBS (obrigações acessórias). **Origem:** Q157-C10.

**Texto para colar:**

> Prezados, sobre a transição de 2026 no Decreto 12.955/2026, perguntamos: (1) Quem é "desobrigado" das obrigações acessórias no art. 464, II (Simples Nacional, MEI, ou ato conjunto)? A dispensa vale também para o IBS? (2) O art. 583, II, b (ressarcir em 60 dias o que foi recolhido) e o art. 465 (o saldo da apuração informativa não é ressarcível) tratam de situações diferentes, ou a primeira exclui o saldo da segunda?

**Resposta pedida:** a resposta com o fundamento.

**Leitura adotada:** como lido no documento 157.

#### Pergunta 22 — Redução de 0,1 ponto da CBS em 2026

**Assunto sugerido:** Reforma tributária, CBS (alíquotas). **Origem:** Q157-C11.

**Texto para colar:**

> Prezados, sobre a redução de 0,1 ponto percentual da CBS na transição (LC 214, art. 347; Decreto 12.955, art. 585), perguntamos: (1) A alíquota efetiva é (alíquota padrão menos 0,1 ponto) vezes (1 menos o redutor r)? Em regime específico com alíquota própria ou específica por unidade, a redução é de ponto sobre a alíquota ou sobre a base? (2) Quais operações são "combustíveis do regime específico" (LC 214, arts. 172 a 180) e ficam fora da redução? A marca vale por cClassTrib, por produto da ANP ou por regime da empresa? (3) A alíquota da CBS de 2027 já foi fixada (resolução do Senado até 31/10/2026) ou vale a do TCU? Qual o valor?

**Resposta pedida:** a fórmula, o critério da exceção e a alíquota de 2027.

**Leitura adotada:** (1) leitura minha; (2) por cClassTrib; (3) sem linha de alíquota.

#### Pergunta 23 — Entrega do arquivo do documento fiscal (Decreto, art. 134, I)

**Assunto sugerido:** Reforma tributária, documentos fiscais. **Origem:** Q157-C12.

**Texto para colar:**

> Prezados, sobre a entrega do arquivo do documento fiscal (Decreto 12.955/2026, art. 134, I), perguntamos: (1) Qual prazo vale para "imediatamente"? (2) Em contingência, sem protocolo de autorização, a entrega ocorre depois da transmissão posterior? (3) No consumidor sem identificação, a disponibilização por QR Code ou por consulta cumpre a obrigação? (4) A multa de 20 UPF é por período de apuração (e não por documento)?

**Resposta pedida:** a resposta de cada ponto, com o artigo.

**Leitura adotada:** sem prazo fixo; aviso por mês.

#### Pergunta 24 — Cadastro: comunicação das alterações (Decreto, art. 108)

**Assunto sugerido:** Reforma tributária, cadastro. **Origem:** Q157-C13.

**Texto para colar:**

> Prezados, sobre a comunicação cadastral do Decreto 12.955/2026, perguntamos: (1) O prazo do art. 108 ("último dia útil do mês seguinte") usa o calendário do município da matriz? (2) Na venda ou transferência do estabelecimento, quem comunica? O encerramento da filial com o CNPJ raiz mantido é evento do art. 108, II ou só baixa? (3) Para a pessoa física que passa a emitir documento fiscal em 2027, a chave de acesso usa o CNPJ ou o CPF (o art. 124, § 1º, I, aceita os dois)?

**Resposta pedida:** a resposta de cada ponto, com o artigo.

**Leitura adotada:** calendário da matriz; ambos os campos aceitos.

#### Pergunta 25 — Pessoa física, produtor rural e receita de referência

**Assunto sugerido:** Reforma tributária, contribuintes. **Origem:** Q157-C14.

**Texto para colar:**

> Prezados, sobre a obrigatoriedade para pessoa física e produtor rural (LC 214 e Decreto 12.955/2026), perguntamos: (1) Quem é a "pessoa física responsável tributário" (arts. 115, § 3º, I e 105, § 4º-A, I)? Qual o prazo de inscrição de quem já atua em 01/01/2027? (2) Qual a data de início do produtor rural pessoa jurídica, do nanoempreendedor, do transportador autônomo e do condomínio? (3) O art. 243 fixa a receita de 2024 para o "contribuinte desde 01/01/2026"; a LC 214, art. 165, § 3º, fala em "ano anterior ao da entrada em vigor". Os dois textos conferem? (4) O limite do art. 239, § 3º, de 2027 já foi divulgado?

**Resposta pedida:** a resposta de cada ponto, com o artigo ou o ato.

**Leitura adotada:** sem data para os casos dependentes de ato conjunto.

#### Pergunta 26 — Bônus de adimplência da CSLL (LC 225, art. 41)

**Assunto sugerido:** CSLL (LC 225/2026). **Origem:** Q140-5 e Q140-6e (documento 180).

**Texto para colar:**

> Prezados, sobre o bônus de adimplência da CSLL (LC 225/2026, art. 41), que a lei descreve como "desconto no pagamento à vista", perguntamos: (1) O desconto vale para cada recolhimento de CSLL (estimativa mensal, trimestre e ajuste anual) ou só para o da apuração final? (2) O que é "à vista": só a cota única, ou também a primeira quota quando o trimestre é pago em quotas? O pagamento depois do vencimento perde o bônus inteiro? (3) Como o desconto chega ao pagamento: DARF com valor menor, crédito posterior, ou outro meio? (4) Quando a estimativa mensal é paga com o bônus, o ajuste anual abate o valor que extinguiu o débito (o integral) ou o valor efetivamente pago? (5) Os 12 meses de selo e o percentual (1%, 2% e 3%) contam até o vencimento ou até a data do pagamento? Com vários recolhimentos no mesmo ano do benefício, qual a ordem em que eles consomem o limite anual? (6) O leiaute 12 da ECF tem linha própria para o bônus, ou ele não é informado? (7) Há norma da Receita regulamentando o procedimento, e qual?

**Resposta pedida:** a resposta de cada ponto, com o ato ou o artigo.

**Leitura adotada:** o ERP calcula o bônus em toda linha de CSLL paga à vista e mantém a situação provisória até a regra da Receita. O tratamento contábil (Q140-6a a Q140-6d) é do contador e não vai para a Receita; a linha da ECF (Q140-6e) está no ponto (6). O detalhe das opções está no documento 180.

## 4. Quadro-resumo

| Nº | Assunto | Registro, tabela ou norma | Bloqueia? | Decisão que aguarda |
|----|---|---|---|---|
| 1 | `M(344)` e `M(170)` | M350A 171, M350R 345 | Sim | Q93 (cálculo da CSLL) |
| 2 | `FIM_SE` e parênteses | N660 3, N600 24 e 36, P200 25210 a 25250, P300 9 | Sim | Carga da fórmula |
| 3 | Alíquotas 7 e 8 | N660 3, N670 2, P500 2, T181 6, U182 2 | Sim | Q93-5b e Q130-2 |
| 4 | Valores de `IND_ALIQ_CSLL` | 0020 | Parcial | Domínio e vigência |
| 5 | Funções sem definição | Todas as fórmulas | Parcial | Casos de borda |
| 6 | Y520 R e P | Y520 | Não | Geração do arquivo |
| 7 | `0,348` | P500 18200 | Sim | Tributo a maior |
| 8 | P130 | P130 6, 74 a 77, X280 | Não | Q132-5 |
| 9 | Teste do `SE` sem o adicional | P200 26, P400 21 | Não | Fórmula de 2026 |
| 10 | Divergências herdadas | N660, N610, N670, M350R, N620, N630A | Não | Rascunho; falta a planilha |
| 11 | `VL_PERIODO` negativo | Y520 | Não | Q100-14 |
| 12 | Y520 acima do corte | Y520, 0020 | Não | Q110-11 |
| 13 | Encontro de contas com não residente | Y520 FORMA | Não | Q111-10 |
| 14 | Refis | 0010.OPT_REFIS, Y680 | Não | Q128-5 |
| 15 | Presumido: P130, P230, P300 9, X280 | P130, P230, P300, X280 | Não | Documentos 125 e 132 |
| 16 | Caixa no presumido | IN RFB 1.700/2017 | Não | Documento 127 |
| 17 | Tabelas do validador | 5.1.1, AJ_BENEF, 5.7, IPI | Não | Q172-C2, C3, C5, C7 |
| 18 | Chegada das tabelas, RR, vigência de um dia | Validador | Não | Q172-E5 |
| 19 | Guia Prático | COD_OBS, 1800, C130, C105, 1200, 4.4.6 | Não | Q175-C2 a C8 |
| 20 | Registro 1601 | FAQ 17.6.1 | Não | Q177-C1, Q176-11, Q176-C8 |
| 21 a 25 | Reforma tributária | Decreto 12.955/2026 | Não | Q157-C10 a C14 |
| 26 | Bônus da CSLL | LC 225, art. 41 | Não | Q140-5 |

## 5. Anexo: dúvidas que **não** são da Receita

Estas dúvidas aparecem nas listas do documento 38, mas a resposta é de outro órgão. Perguntar à Receita desperdiça um protocolo.

| Dúvida | Quem responde | Onde está |
|---|---|---|
| Registro 1400: de que CFOP e produto vem o valor e se o município é o da origem ou o do destino (Q175-C1) | SEFAZ de cada UF | Documento 38, 2.17 |
| GIAF de Pernambuco: regra de preenchimento dos modelos 1, 3 e 4 (Q175-C7) | SEFAZ-PE | Documento 38, 2.17 |
| Remissões entre códigos do ES (por exemplo ES013000 e ES023000) e os 2.304 códigos de parcela do Prodesin em AL (Q172-C8 e C9) | SEFAZ-ES e SEFAZ-AL | Documento 38, 2.15 |
| Códigos do cBenef a comparar com a informação adicional de ES e DF (Q172-E1) e tabela de cClass da NFGás | ENCAT ou SEFAZ | Documento 38, 3.11 e 1.21 |
| Datas e total do documento na NT 2026.004 (P40-04, P40-05, Q-5 e Q-6 do documento 42) e datas da NT 2026.005 (Q163-E1) | ENCAT | Documento 38, 3.1 e 3.x |
| Crédito de IBS da produção, redutor do IBS em 2027 e 2028 e regulamento do IBS (Q158-9, Q158-C3 e C6) | Comitê Gestor do IBS | Documento 38, 1.20 e 2.16 |
| Convalidação da habilitação anterior à LC (Q158-C11) | Ato conjunto da RFB, da Suframa e do CGIBS (a Suframa responde a parte dela) | Documento 38, 2.16 |
| Guia da SAF: código de receita, vencimento e forma de recolhimento | Ato conjunto da Receita e do Comitê Gestor (aguardar o ato) | Documento 38, 2.5 |
| Tratamento contábil do bônus de adimplência da CSLL (Q140-6), contas e eventos contábeis, CPC 02 e taxas de câmbio | Contador | Documento 38, 2.2 |
| Textos que você ainda precisa enviar: Portaria MF 3.074/2026, Portaria conjunta MF/CGIBS 14/2026, Portaria MF 2.813 e a prorrogação de 26/10/2026, ato do Ministro da MP 1.358, atos da ANP | Você (fontes oficiais) | Documento 38, 3.2 |

## 6. Perguntas para você

**Q179-1.** Aprova o conjunto das **26 perguntas** (a 10 só como rascunho) para envio, na ordem da seção 2? Recomendo **sim**; se alguma você prefere levar ao contador, apague o texto antes de enviar.

**Q179-2.** As perguntas **15, 16 e 21 a 26** são de interpretação da lei. Usar o Fale Conosco (orientação) ou pedir ao contador uma consulta formal? Recomendo que **o contador decida o canal**; os textos servem nos dois.

**Q179-3.** Reenvie a **planilha das tabelas dinâmicas do leiaute 12** (versão de 24/09/2026) e, se tiver, a do leiaute 11. Com ela completo a **pergunta 10** e reconfiro as fórmulas das perguntas 1 a 9, que vieram do documento 98 e **não foram reconferidas agora**.

## 7. Limites

- As perguntas 1 a 9 repetem o documento 98 (versão do Projeto de 22/10/2026 com as seções 3.8 e 3.9). Não reconferi as fórmulas contra a planilha, porque ela não está no meu ambiente.
- As perguntas 11 a 26 são escritas a partir do que está registrado nos documentos 38, 125, 127, 128, 132, 172, 175 e 176. As referências a artigos (IN RFB 1.700/2017, Decreto 12.955/2026, LC 214 e LC 225) são as que os documentos de origem citam; **não reli os textos oficiais** para este documento.
- O caminho do Fale Conosco da EFD ICMS/IPI e o da reforma tributária não foram conferidos; confirme na página.
- Nada foi enviado à Receita.

# Origem: documento 224

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Aplicação das 21 Respostas do Contador (Q188-6) — Documento 224

*Desenho do que cada uma das 21 respostas do contador, de 16/11/2026, muda no dicionário e nas cargas. Você aprovou aplicá-las (Q188-6, "aplicar as 21 respostas do contador", D-N590). **Situação em 16/11/2026: aplicado na revisão 46** (documento 225, D-N592), depois do seu "consolidar"; os três pontos que dependiam de uma decisão sua foram **aprovados** (Q224-1 a Q224-3, seção 5; D-N591). O texto abaixo é o desenho como foi aprovado e fica como histórico: o que mudou na aplicação está no documento 225. Leitura minha de uma resposta do contador está marcada como minha; o que o contador não respondeu continua aberto no documento 188.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

Ao procurar onde cada resposta mora, o plano mudou em três pontos em relação ao que o documento 38 dizia ("nenhuma cria entidade ou campo"):

1. **C32 mexe num campo que já existe.** `Mov_Nota_Fiscal_Entrada.Chave_Acesso` e `Mov_Nota_Fiscal_Saida.Chave_Acesso` são **obrigatórios** no dicionário; o contador confirmou que existem notas válidas sem chave e que o ERP tem de aceitá-las. O texto do documento 188 dizia que a chave já era "condicional ao modelo", e não é: só `Mov_Documento_Fiscal.Chave_Acesso` é opcional. A mudança é tornar os dois campos opcionais (nenhum campo novo) e passar a obrigatoriedade para uma regra do Motor (Q224-1).
2. **C8 não tem onde morar.** O "imposto devido" de cada aba (N630A linha 26 e N670 linha 21) precisa ser "parâmetro, e não programa" (documento 93, seção 6, Q93-7), mas `Cad_Ecf_Tabela_Dinamica_Linha` não tem campo que marque a linha, e os catálogos de parâmetro (`Cad_Obrigacao_Parametro_Definicao` e `Cad_Ecf_Parametro`) não comportam um valor global do tipo "aba e linha". Proponho **um campo booleano novo** na própria linha, que tem vigência (Q224-2).
3. **Três conjuntos de linhas de carga não estão nos arquivos que tenho nesta sessão.** Os quatro parâmetros `is_veiculo_*` do documento 204, seção 5.8 ("as 4 linhas entram no catálogo central"), não estão na `Carga204` nem na `Carga40`; as linhas de valor de `Cad_Regra_Vencimento` só aparecem como tabela de texto na Fase 0 (as cargas anteriores à 29 não estão nesta sessão; se já existirem, o que segue vira alteração de linha). A aplicação de C14, C256 e C258 depende de gerar essas linhas (Q224-3).

O resto (15 das 21) é texto de campo, padrão ou situação do dado, como o documento 38 dizia. Duas respostas não entram: **C14(f)** e a parte de **C249**, que voltam ao contador (seção 4). Contagem se tudo for aprovado: **1.239 entidades** (sem mudança), **14.365 campos** (um campo novo, o de C8), **3.682 referências** (sem mudança), **dois campos passam de obrigatório a opcional** (C32).

## 2. As 21 respostas, uma a uma

| Id | Onde mexe | Hoje | Passa a ser | Tipo |
|---|---|---|---|---|
| C6 | `Mov_Ecf_Perfil_Indicador.ID_Indicador` (valor do indicador de pagamento ao exterior) e regra de geração do Y520 | O Y520 é importado quando existe, mas o ERP não o exige | Com `IND_PGTO_EXT` (ou `IND_REC_EXT`) em "S" e sem Y520, o Motor **avisa e não bloqueia**; o indicador fica "S" e o usuário completa no ERP ou no PVA da Receita. Segue aberto se o Y520 é obrigatório (pergunta 6 do documento 98, à Receita) | Texto |
| C7 | `Cad_Ecf_Tabela_Dinamica_Linha.Formula` (nota); `Motivo_Vigencia` das 22 linhas divididas e da M350R 345 | O cálculo para nas linhas em dúvida (funções só testadas com as versões de 2025) | Leitura das funções (`T_DRE`, `DEBITO`, `CREDITO`, `MESES_PERIODO`, `BAL_RED`) confirmada e fórmulas de 2026 seguem a mesma leitura do teste de 2025: o Motor **calcula** essas linhas | Texto e carga |
| C8 | `Cad_Ecf_Tabela_Dinamica_Linha` | Sem marca de "imposto devido" | **N630A linha 26** (IRPJ) e **N670 linha 21** (CSLL), por um campo booleano novo `Eh_Imposto_Devido` (Q224-2); N620 26, N660 18, N630B 23 e N630C 23 ficam vazias e o Motor avisa | Campo novo (se Q224-2) e carga |
| C10 | `Formula` (nota) e `Motivo_Vigencia` das 11 linhas de 2026 (N610 10, 15 e 50; N620 18, 19 e 26; N630A 17, 18 e 26; N630B 23; N630C 23) | Carregadas como a planilha publica, em dúvida | "Todas de acordo com a lei", inclusive a soma de volta das deduções e o fator 0,90: `Motivo_Vigencia` ganha "conferida com a lei pelo contador em 16/11/2026 (C10)" | Texto e carga |
| C11 | Carga: linha M350R 345 (`Formula`, `Motivo_Vigencia`) | `M350(343) - M350(344) + M(170)`, como publicada | `M350(343) - M350(344) + M350(170)`, como foi feito na M350A 171 (documento 93, Q93-2); `Motivo_Vigencia`: "a Receita publicou M(170); leitura confirmada pelo contador em 16/11/2026 (C11)" | Carga |
| C14 (a) | `Cad_Regra_Vencimento.Situacao_Dado` e a tabela de valores iniciais da Fase 0 | Provisório | **validado** para contribuição previdenciária (dia 20), PIS e Cofins (dia 25), IPI (dia 25), IRPJ e CSLL (último dia útil), FGTS Digital (dia 7) e DAS (dia 20); o contador avisa que as datas "podem variar": ficam como parâmetro com vigência, o que a tabela já é. O ajuste anual (março) e as entregas não estavam na pergunta e ficam provisórios | Situação e carga (Q224-3) |
| C14 (b) | Tabela da Fase 0 e carga de `Cad_Regra_Vencimento` | IRRF e IOF "sem valor inicial" | **IRRF: dia 20 do mês seguinte ao pagamento** (nova linha). **IOF e CIDE**: descontados direto na conta bancária no resgate, **sem guia própria nesse caso**: o texto diz isso e nenhuma linha é criada. Seguem em "a definir": IRRF diário, decendial, quinzenal e semanal, e IOF de crédito, câmbio e seguro | Texto e carga |
| C14 (c) | Tabela da Fase 0 e carga | PIS e Cofins de financeiras: "dia 20, a confirmar" | **Dia 20 do mês seguinte ao fato gerador, confirmado** (linha própria para instituição financeira). Exceções do IPI seguem em "a confirmar" | Texto e carga |
| C14 (d) | Texto de `Cad_Regra_Vencimento` e dos cadastros de alíquota do empregador | Sem texto | Percentuais de retenção, alíquotas de contribuição previdenciária, RAT, Senar e CPRB "variam de empresa para empresa": **a carga não leva valor fixo desses itens** (alíquota do empregador, RAT, Senar, CPRB). **Leitura minha:** a resposta não vale para a tabela do Mafon (`Cad_Retencao_Federal_Parametro`), que é legal e igual para todas as empresas; essa tabela não muda e a dúvida vai ao contador (C360). Prazos da Reinf seguem abertos | Texto |
| C14 (e) | `Cad_Natureza_Rendimento_Codigo_Receita.Aplica_Classificacao_85` | "Coluna Classificação Tributária 85: sim para declarante_classificacao_85" | Acrescenta o nome oficial: a classificação 85 do declarante é "Ente Federativo, Órgãos da União, Autarquias e Fundações Públicas" | Texto |
| C14 (f) | — | — | **Não aplicado** (seção 4) | — |
| C20 | `Mov_Credito_Fiscal.Competencia_Apuracao` | "Competência da operação ... para PIS e Cofins o crédito nasce nela" | Na **aquisição** (nota de produto ou serviço) a competência é a **data de entrada da nota**, e não a de emissão; no PIS e na Cofins **retidos na fonte** o crédito nasce na **liquidação financeira** e entra no bloco F600. Segue aberto conferir na consolidação se a entrada é mesmo a data usada | Texto |
| C21 | `Cad_Presuncao_Acrescimo.Limite_Receita_Anual`; carga: linha da CSLL de 01/04/2026 a 31/12/2026 | "R$ 3.750.000 ... só fonte secundária, provisório" | **validado para 2026** (Situacao_Dado = validado); o contador diz que pode mudar em 2027, por isso a linha de 2027 (R$ 5.000.000) **continua provisória**. A resposta não cita a MP 1.303/2025: leitura minha, **não conferida na fonte**, de que não mexe no limite. O limite trimestral de R$ 1.250.000 na CSLL **continua provisório** (a resposta cobre só o anual) | Texto e carga |
| C22 (a) | `Mov_Iss_Fixo_Apuracao.Valor_Devido` | "Quantidade de profissionais vezes o valor por profissional" | Mesmo cálculo; o texto passa a citar a confirmação do contador de que o valor da faixa é **por profissional habilitado**. A exceção do texto colado (município com faixa de receita presumida) **não entra**: é pesquisa sem ato | Texto |
| C22 (b) | — | — | **Não aplicado** (seção 4) | — |
| C25 | `Cad_Obrigacao_Acessoria.Vigencia_Fim` (texto) | "SPED_FISCAL e SPED_CONTRIBUICOES: fim esperado por volta de 2033" | A "por volta de 2033" fica só para o SPED_FISCAL. Para a EFD-Contribuições o contador diz que, **a princípio, deixa de existir com o fim do PIS e da Cofins em 2026 e a CBS em janeiro de 2027, podendo ser prorrogada**; **nenhuma data fixa na carga** (D-N80). **No regime de caixa**, competência de 2026 recebida a partir de 2027 obriga a EFD-Contribuições **até a última parcela recebida**: o Motor mantém a obrigação gerável enquanto houver parcela de 2026 a receber. Segue aberto se há ato oficial | Texto |
| C28 | `Cad_Feriado.Feriado_Bancario` e `Cad_Feriado.Abrangencia` | "Só os feriados bancários tornam o dia não útil para pagamento de tributo" | Acrescenta: para obrigação e tributo **federal** só conta **feriado nacional**; feriado estadual ou municipal não muda a data (exemplo do contador: 25 de janeiro em São Paulo). Seguem abertos Carnaval e Corpus Christi na regra dos dez dias úteis e a carga de 2014 a 2026 | Texto |
| C32 | `Mov_Nota_Fiscal_Entrada.Chave_Acesso` e `Mov_Nota_Fiscal_Saida.Chave_Acesso` | Obrigatórios | **Opcionais** (Q224-1). O Motor exige a chave quando `Cad_Modelo_Documento_Fiscal.Eletronico` é verdadeiro e aceita a nota sem chave nos modelos que não a têm (01, 1B, 04, 02, 2D, 2E, 06, 28 e 29). Os casos de cada modelo seguem abertos | Campo existente |
| C207 | `Cad_Conta_Contabil_Referencial.ID_Valor_Centro_Custo` | "Conta e centro de custo mapeiam para um só código referencial. Vazio: vale em qualquer centro de custo" | O I051 só leva centro de custo quando **parte** da conta é referenciada a uma linha do plano referencial e **outra parte** a outra; conta 100% numa linha não informa. Não é automático por obra no RET. O campo segue opcional | Texto |
| C226 | `Mov_Auto_Infracao.Percentual_Reducao_Aplicado` | "O ERP compara com ... 60, 50, 40 e 30 com PNCT ou bons antecedentes" | Acrescenta: **hoje não há critério prático** para "bons antecedentes fiscais"; o ERP só registra o percentual aplicado e avisa se difere do parâmetro (documento 159, Q159-4, opção A); a tela avisa que a hipótese pode valer enquanto não houver regulamento. **Leitura minha:** o "Sim" do contador em (a) escolhe o aviso | Texto |
| C227 | `Cad_Acrescimo_Legal_Cbs.Multa_Mora_Afastada_Com_Multa_Punitiva` e `Juros_Incidem_Sobre_Multa_Punitiva` | "Verdadeiro até a notificação" e "Verdadeiro desde a LC 227" | Confirmados pelo contador: **depois da notificação a multa de mora volta a correr** junto com a multa punitiva, e os juros do art. 29, § 2º, incidem também sobre a multa punitiva. A data inicial dos juros segue aberta. `Situacao_Dado` da linha **continua provisória**: ela carrega outros parâmetros que o contador não respondeu | Texto |
| C232 | `Cad_Is_Hipotese_Base.ID_Contribuinte_Tipo` | "Quem é o contribuinte nesta hipótese (art. 424)" | Acrescenta: na **industrialização por encomenda** o executor cobra serviço e **sobre o serviço não incide IS**; o IS recai **na venda do encomendante**. **Leitura minha:** o contribuinte é o encomendante, no primeiro fornecimento. Seguem abertos o valor de referência dos fumígenos e o IS misto em duas linhas | Texto |
| C256 | `Mov_Is_Veiculo_Apuracao.Aliquota_Final_Aplicada`; parâmetro `is_veiculo_arredondamento_casas` | "Com o arredondamento do parâmetro da empresa (C256)"; padrão "sem arredondar" | Padrão **4 casas**, na unidade da alíquota guardada (percentual; leitura minha). O fator 1,21 multiplica a alíquota inicial **exata**; na importação o fator 1,17 entra **antes** do arredondamento; as duas contas ficam em `Memoria_Calculo`. Parâmetro com `Situacao_Dado` = validado (Q224-3) | Texto e carga |
| C258 | `Cad_Veiculo_Versao.Potencia_Kw`; parâmetro `is_veiculo_kw_derivado_do_cv` | "Com dois combustíveis vale a mais alta (ISO 1585:2020)"; padrão "não deriva" | Acrescenta: quem afere a potência é o **Inmetro**; **não se deriva** kW de cv (a engenharia define o valor, também no sistema de motores múltiplos); o kW fica na ficha. O padrão "não deriva" passa a **validado**. A comparação com o cv da nota continua só como aviso. "A nota fiscal deverá trazer kW" é expectativa do contador; **não li** nota técnica que a confirme | Texto e carga |
| C261 | `Mov_Beneficio_Veiculo_Utilizacao.Atende_Motorizacao_Taxi` | "Elétrico, ou cilindrada até 2.000 cm³ e combustível renovável, sistema reversível ou híbrido" | **Elétrico; etanol; flex-fuel; GNV adaptado; híbrido flex ou a etanol; cilindrada de até 2.000 cm³ do motor a combustão.** Biodiesel não entra; híbrido leve a gasolina ou diesel não vale. O **adendo** do contador (só veículo produzido no País, regulamentação do DTP ou da SMT, picape e utilitário sem isenção) vira **aviso, sem regra**, até haver norma | Texto |
| C262 | `Cad_Veiculo_Versao.ID_Tecnologia_Propulsao`, `Potencia_Kw` e a documentação do parâmetro | Sem texto sobre nota e ECD/ECF | A potência e a propulsão fazem parte **da nota fiscal e do cadastro do produto**. O IS é registrado na contabilidade, entra na **ECD** e, por ela, na **ECF**, pela escrituração contábil, **sem registro próprio**. A obrigação acessória em que o IS é declarado segue aberta (contador não entendeu a pergunta; reformulada, C360) | Texto |
| C279 | `Cad_Autopecas_Perfil.ID_Documento_Declaracao` e `Data_Validade`; `Mov_Nota_Fiscal_Saida_Item.ID_Documento_Declaracao` | "A declaração do comprador ... O ERP guarda e não valida"; "Até quando a declaração vale" | A **declaração do comprador basta** como prova para o vendedor; **quem fez a venda** recolhe a diferença quando a peça é revendida (o aviso do Motor passa a citar o **vendedor**); a declaração permanente tem **prazo de validade obrigatório** (o campo `Data_Validade` passa a ser exigido pelo Motor quando a declaração é permanente); **destinação mista no mesmo pedido** pode, registrada **por item**, como `Mov_Pedido_Venda_Item` e a nota já fazem | Texto |

## 3. O que muda em cada arquivo

**Dicionário (módulos 01, 05, 10 e os que tiverem as entidades acima).** **23 campos** e a tabela de valores iniciais da Fase 0 recebem texto novo ("Revisão 46 (documento 224; D-N590; Cn): ..."), nenhum perde texto, dois campos mudam de obrigatório para opcional (C32) e, se você aprovar a Q224-2, um campo novo entra. As entidades tocadas são `Mov_Ecf_Perfil_Indicador`, `Cad_Ecf_Tabela_Dinamica_Linha`, `Cad_Regra_Vencimento` (e a tabela de valores iniciais da Fase 0), `Cad_Natureza_Rendimento_Codigo_Receita`, `Mov_Credito_Fiscal`, `Cad_Presuncao_Acrescimo`, `Mov_Iss_Fixo_Apuracao`, `Cad_Obrigacao_Acessoria`, `Cad_Feriado`, `Mov_Nota_Fiscal_Entrada`, `Mov_Nota_Fiscal_Saida`, `Cad_Conta_Contabil_Referencial`, `Mov_Auto_Infracao`, `Cad_Acrescimo_Legal_Cbs`, `Cad_Is_Hipotese_Base`, `Mov_Is_Veiculo_Apuracao`, `Cad_Veiculo_Versao`, `Mov_Beneficio_Veiculo_Utilizacao`, `Cad_Autopecas_Perfil` e `Mov_Nota_Fiscal_Saida_Item`.

**Cargas (pasta `Carga46`, só linhas a alterar ou a incluir, com a chave de negócio e as colunas que mudam).** Todas as linhas levam `Motivo_Vigencia` com o número da pergunta.

| Arquivo | Linhas | O que traz |
|---|---|---|
| `Cad_Ecf_Tabela_Dinamica_Linha` | 1 de alteração (M350R 345) e 22 de nota (11 linhas de 2026 e as 11 de até 2025: só `Motivo_Vigencia`); mais 2 com `Eh_Imposto_Devido` = verdadeiro (N630A 26 e N670 21), se Q224-2 | Fórmula corrigida e notas de conferência |
| `Cad_Presuncao_Acrescimo` | 1 | CSLL 2026: `Situacao_Dado` = validado |
| `Cad_Regra_Vencimento` | 10 (Q224-3) | As seis famílias validadas (C14(a): contribuição previdenciária, PIS e Cofins, IPI, IRPJ e CSLL em duas linhas, FGTS Digital e DAS), PIS e Cofins de financeiras (dia 20) e IRRF (dia 20); o ajuste anual de março entra provisório |
| `Cad_Obrigacao_Parametro_Definicao`, `Cad_Parametro_Documentacao` e `Cad_Parametro_Efeito_Obrigacao` | 4 + 4 + cerca de 6 (Q224-3) | Os quatro parâmetros `is_veiculo_*` do documento 204, seção 5.8: `arredondamento_casas` (padrão 4, validado) e `kw_derivado_do_cv` (padrão "não deriva", validado); `item_sem_cat` (C260) e `tabela_fora_da_lista` (C259) entram **provisórios**, pois o contador não respondeu |

**Não mudam:** DDL (a menos de dois campos que perdem o `NOT NULL` e do campo da Q224-2), diagramas (idem), as cargas da NCM, NBS e Portal, e os documentos 93, 98, 100, 118 e 204 do Projeto (propostas anteriores; este documento e o 14 registram a aplicação).

## 4. O que não se aplica e volta ao contador

| Item | Por quê |
|---|---|
| **C14(f)**: "postergado para o primeiro dia útil" | Contradiz a coluna "dia não útil" do dicionário, que **antecipa** a contribuição previdenciária, PIS e Cofins, IPI e FGTS Digital e **prorroga** só o DAS. Esclarecimento ao contador: por tributo, antecipa ou prorroga? (a lista da tabela da Fase 0) |
| **C22(b)**: "uso restrito" | O texto colado é pesquisa, sem ato, e os números não batem com a tabela de 2026 do documento 55 (faixa de 51 a 100 profissionais: R$ 46.408,19 contra base mensal de R$ 48.387,19; as duas linhas "uso restrito" do documento 55 trazem valor único por profissional, o oposto). `Cad_Iss_Fixo_Tabela.Uso_Restrito` não muda |
| **C249** | A resposta se contradiz ((a) "fica" e (c) "do IPI não entram"); fica para o contador |
| Partes abertas das respostas aplicadas | C6 (obrigatoriedade do Y520), C8 (as outras quatro linhas), C14 (IRRF por período, IOF por operação, exceções do IPI, prazos da Reinf), C25 (ato oficial), C28 (Carnaval e Corpus Christi, carga de feriados), C32 (casos por modelo), C227 (data inicial dos juros), C232 (fumígenos e IS misto), C261 (base legal do adendo), C262 (obrigação acessória do IS): permanecem no documento 188, em "Ainda aberto" |

Duas perguntas novas ao contador nascem aqui, no documento 188: **C360** (a resposta C14(d) vale para a tabela de retenção do Mafon, que é legal, ou só para as alíquotas do empregador?) e a reformulação da C262(a), que já está no bloco.

## 5. Perguntas para você (as três foram aprovadas com a recomendação, em 16/11/2026, D-N591)

| Id | Pergunta | Recomendação |
|---|---|---|
| Q224-1 | Tornar `Chave_Acesso` **opcional** em `Mov_Nota_Fiscal_Entrada` e `Mov_Nota_Fiscal_Saida` (hoje obrigatório), com a exigência passando para o Motor quando o modelo é eletrônico (`Cad_Modelo_Documento_Fiscal.Eletronico`)? É a única mudança de estrutura do pacote | **Sim**: sem isso o ERP não registra a nota válida sem chave que o contador mandou aceitar |
| Q224-2 | Criar o campo `Eh_Imposto_Devido` (booleano, padrão falso) em `Cad_Ecf_Tabela_Dinamica_Linha` para marcar N630A 26 e N670 21? A alternativa é um parâmetro de texto por empresa, que repete o valor em cada empresa | **Sim**: o campo acompanha a vigência da linha e o leiaute 13 pode mudar a numeração |
| Q224-3 | Gerar as linhas de carga que faltam (os quatro parâmetros `is_veiculo_*`, com documentação de efeito, e as 10 linhas de `Cad_Regra_Vencimento`), com a situação de cada uma como na seção 3? | **Sim**: C14, C256 e C258 só têm efeito com essas linhas; as sem resposta entram provisórias |

## 6. Como será aplicado e conferido

Quando você escrever "consolidar" (revisão 46): aplico os textos e a mudança de obrigatoriedade pelo mesmo mecanismo das revisões anteriores, regero a extração, a normalização, a auditoria, o DDL (PostgreSQL 16 e T-SQL) e os diagramas, gero a `Carga46` e **confiro** (1) que nenhum campo perdeu texto, (2) que as contagens são as da seção 1, (3) que o DDL roda sem erro, (4) que cada linha de carga tem chave existente e `Motivo_Vigencia`, e atualizo os documentos 01, 05, 10, 14, 29, 31, 38 e 188 e o relatório de consolidação (documento 225). Se você disser não à Q224-1, à Q224-2 ou à Q224-3, o item correspondente sai e o resto segue.

## 7. Leituras minhas e limites

As leituras marcadas "minha" na seção 2 (unidade da alíquota na C256, contribuinte na C232, aviso na C226, alcance da C14(d)) são minhas; o contador não as disse. Das 21 respostas, **nenhuma cita norma**, e C21, C258(d) e C25 pedem fonte oficial que ainda não li. Não encontrei nesta sessão os arquivos de carga anteriores à 29, por isso a situação atual de `Cad_Presuncao_Acrescimo` e `Cad_Regra_Vencimento` vem do texto do dicionário, e a `Carga46` vai trazer essas linhas como alteração por chave, a conferir contra a carga já entregue. Nada foi validado com um SQL Server.

