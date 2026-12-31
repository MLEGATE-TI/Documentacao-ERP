# Pendências por Responsável — Documento 306

*Mlegate · ERP · Dicionário de dados · 09/12/2026*

**ARQUIVADO em 30/12/2026 (Q421-8, D-N1057). Não usar.** Este quadro parou em 09/12/2026. As pendências em dia estão no **documento 38** (Alberto e equipe) e no **documento 188** (contador).

*Alberto pediu: «revise todas as perguntas pendentes e deixe elas separadas por responsável». Este documento é o **quadro por responsável**: cada item traz o número da pergunta, uma linha do que é e **onde está o texto completo**. O texto e a recomendação continuam **só** nos documentos 38 (de Alberto e da equipe) e 188 (do contador), como manda a regra de arquivo único; aqui não há pergunta nova nem resposta copiada. Nada foi aplicado ao dicionário.*

# 1. Resumo

**Atualização de 09/12/2026 (documento 307):** a varredura dos módulos e as conferências no dicionário foram feitas. Das 15 pendências da equipe do tipo «conferir no DDL», **sete estavam resolvidas, duas em parte e seis seguem abertas**; não achei motor novo. Nas seções 2 e 8 já está refletido.

Conferi o documento 38 inteiro e o índice do 188 em 09/12/2026. **Quem tem de agir, em ordem de peso:**

| Responsável | O que é | Quantos |
|---|---|---|
| **Alberto: decidir ou responder** | Perguntas com recomendação minha, esperando um sim, um não ou outra escolha | 55 itens (seção 2) |
| **Alberto: enviar** | Perguntas prontas para a Receita e o Comitê Gestor, e materiais oficiais que só ele consegue mandar | 5 envios e 10 grupos de material (seção 3) |
| **Alberto: informar fatos da Mlegate** | «A Mlegate ou algum cliente tem isto?»: define o que se desenha ou se carrega | 29 itens (seção 4) |
| **Contador** | Documento 188: **385 perguntas**, das quais **338 abertas** | seção 5 |
| **Gerente de cada banco, XP, Nubank e Celcoin** (por Alberto) | Contrato, produto, canal, limites e manual: o motor de envio bancário (nº 35) | 33 itens, em 8 bancos e provedores (seção 6; algumas perguntas se repetem em mais de um banco) |
| **Equipe (desenvolvimento, RH e implantação)** | Conferências em fonte oficial e no sistema, e a primeira execução do T-SQL | 7 blocos (seção 7) |
| **Claude (meu lado)** | O que eu faço sem depender de ninguém, ou assim que Alberto liberar | 10 itens (seção 8) |

**Nenhuma pendência bloqueia o sistema:** cada uma tem tratamento provisório escrito no 38 ou no 188.

**O que a revisão achou de desatualizado no documento 38, já corrigido nele:** a **Q246-5** e a **Q246-6** já estavam respondidas (gestão de projetos desenhada e aplicada na revisão 78; BI e multi-tenant desenhados e aplicados nas revisões 75 e 76), e a **Q246-7** passou a valer só para o **nº 40** (o nº 37, gestão de caixa, entrou na revisão 79); **ficam abertas só a Q246-7 (nº 40) e a Q246-8 (D-12)**. Quatro linhas dos prazos (16/11, 23/11, 30/11 e 01/12/2026) **já passaram** e foram marcadas para você confirmar se foram atendidas.

# 2. Alberto: decidir ou responder

Todas têm **recomendação minha** no documento 38; a resposta pode ser «seguir a recomendação».

| Bloco | Itens | Onde | O que se decide |
|---|---|---|---|
| ECF, lucro real | Q130-1, Q130-2, Q130-3, Q130-5 | 38, 1.4 | Origem do texto das alíquotas 7 e 8 da CSLL; mapeamento código × alíquota de 2028; tabela de 2026 e 2027 como parâmetro provisório; T181 6 e U182 2 com 15% e aviso |
| ECF, lucro real | Q93-3b, Q93-8, Q118-1 | 38, 1.4 | Composição ou rastro do cálculo; só somar lançamentos ou também sugerir; linha 90 da S200 (TEF e SAF) dividida em duas |
| ECF, leiaute 11 | Q139-2 | 38, 1.4a | Divergências herdadas: fórmula como publicada, com aviso ao contador |
| Selo Sintonia | Q140-5b, 5d e 5e | 38, 1.5b | Aprovar as respostas provisórias (cota única; valor total da guia; vencimento e pagamento); vão à Receita pela pergunta 26 do documento 179 |
| Outras obrigações | Q160-8, Q160-9 | 38, 1.28 | Ambas com recomendação «não»; sem efeito no dicionário |
| Itens avulsos | D-N250, D-N251 | 38, 1.6 | DeSTDA da Paraíba e desenquadramento do MEI: propostas do documento 85 que nunca tiveram decisão |
| Listas antigas | D-2, D-3, D-4, D-5, D-7, D-8, D-9, D-11 | 38, 1.7 (documento 31) | Decisões técnicas do banco de dados (identificador, competência, precisão, partição, migração, tamanho de chave); o DDL já segue a recomendação em D-3, D-4, D-9 e D-11 |
| Listas antigas | P-15 a P-17, P-33 a P-37, G-10, P-19, D-N8 | 38, 1.7 | Confirmar as decisões de 01/10/2026 (valem como decididas); diagramas ER em Mermaid ou PNG; conectivo «e» ou «ou» nos limites da pessoa física (NFS-e do aluguel) |
| Motores | Q246-7 | 38, 1.52 | Manter o **nº 40 (TEF e SAF)** como adiado; o nº 37 já foi desenhado |
| Motores | **Q246-8 (D-12)** | 38, 1.52 | **Escolher o framework de acesso ao banco de dados (C#, EF Core)**; recomendo **antes do primeiro código**, porque tudo o mais assume essa camada |
| Envio bancário | Q250-75, Q250-57, Q250-61, Q250-34 | 38, 1.54 | Conta sem canal na tela (grupo «sem integração» ou escondida); boleto por WhatsApp (API oficial ou manual); Itaú: só Cash Management ou também a posição de caixa, e se a falta de automação vale para todos os bancos; confirmar o nível de uso do manual da Caixa |
| NF-e e documentos (MO-05) | Q-N5-3, Q-N5-4, Q-N5-5, Q-N5-7 (respondida: o desenho está no documento 315, a aprovar) | 38, 1.65 | Registrar os 14 códigos de evento novos; ler o texto dos 14 eventos; conferência campo a campo da NT 2025.002 v1.60 (15 a 20 campos prováveis); preço de gôndola precisa de campo |
| Reforma (MO-08) | Q-N8-3, Q-N8-4, Q-N8-5, Q-N8-6, Q-N8-7, Q159-E1 | 38, 1.65 | Quem manda (cálculo 198 ou D-9199); Tabela 11 com vigência; credencial do Receita Integra; split payment em 2027 ou 2028; conferir a Resolução CGIBS 6; ampliar `Mov_Processo_Suspensao` |
| Destinos | Q-N12-1, Q-N12-2, Q-N7-1 | 38, 1.65 | Conferir seis decisões do documento 14 sem resposta; levar ao 188 a Q84-5, a P-R4-02 e a dúvida da DIMOB; levar ao 188 as 16 dúvidas do documento 43 que não estão lá |
| Folha e orçamento | **Q307-1** | 307, 5 | A efetivação da contratação cria o compromisso orçamentário dos meses seguintes pela folha prevista (`Origem_Tipo` = `admissao`, sem campo novo); recomendo registrar a regra numa rodada de desenho própria |
| Contador | C377 | 38, 1.57 | **PIS/Pasep sobre a folha** a partir de 01/2027: escrever a pergunta no 188 (hoje só proposta) |

# 3. Alberto: enviar

**3.1 Perguntas prontas para colar (o envio e o canal são seus).**

| Para quem | Itens | Onde |
|---|---|---|
| Receita (Fale Conosco), documento 98 | Q132-5 (pontos 1 e 2 da pergunta 8: P130 linhas 74 a 77 e linha de 38,4%), Q139-1 (pergunta 10 reescrita), Q130-1 (confirmar se a pergunta 3 foi enviada), perguntas 3 e 4 sobre as alíquotas 7 e 8 | 38, 1.3, 1.4, 1.4a |
| Receita (Fale Conosco), documento 179 | **Q179-1**: o conjunto das **28 perguntas**; leva junto a pergunta 26 (Q140-5b, 5d e 5e) | 38, 1.24 e 1.5b |
| Receita (Fale Conosco) | Q226-3 e Q-N11-2: registros 1950 e 1959 da EFD-Contribuições gerados fora do PGE | 38, 0 e 1.65 |
| Comitê Gestor da NFS-e Nacional | **Q228-1**: o texto final do documento 245 (quatro dúvidas); falta confirmar o canal, o CNPJ e o contato | 38, 1.44 |
| Receita ou ENCAT | P40-04, P40-05, Q-5 e Q-6 do documento 42: conflito de datas e do total do documento na NT 2026.004 | 38, 3.1 |

**3.2 Materiais oficiais que só você consegue mandar.** Nenhum bloqueia; sem eles o ERP segue o tratamento provisório.

| Assunto | Material que falta | Onde |
|---|---|---|
| Integra Contador e ISS fixo | Catálogo de serviços do Serpro (P46-05); tabela de valores do ISS fixo por profissional, Lei 13.701/2003 (P46-06) | 38, 0 |
| Assinatura e eSocial | Manuais de assinatura dos documentos fiscais, da Reinf, do SPED e da DES-IF; valor do **teto do RGPS** em vigor; qual lista de naturezas com CNPJ completo vale (4 da MS0646 ou 5 do documento 270); lei ou estatuto do primeiro cliente do ramo público; contagem do prazo da EC 141/2026 | 38, 0 |
| Bancos | Os manuais que o site bloqueou (Q250-9) e o Tradutor CNAB do Pix Automático da Caixa (Q250-56) | 38, 0 e 1.54 |
| ICMS por UF | Anexo X do RICMS-MT e Portaria 195/2019, Anexo 1 do RICMS-BA, lista e regulamento de ST do RICMS-PR (Q209-9, Q215-5) | 38, 0 e 1.39 |
| Combustíveis | Ajuste SINIEF 14/2025 e 01/92 (Q218-8); atos da ANP, Portaria MF 2.813, MP 1.358, LC 235, Decretos 13.116, 12.883, 12.942, 12.974 e 12.992 (Q170-9, Q173-E3) | 38, 0 e 3.2 |
| ECF | Planilha do **leiaute 11** (Q152-4, Q179-3): traz as três fórmulas de 2024 | 38, 0 e 1.24 |
| Documentos fiscais | Manual da NFS-e Via v1.02, Anexo IV e guias de API; MOC do BP-e, DABPE e NT 2026.004 v1.01 e 2026.005 (Q164-12); NT 2025.002 v1.53 (Q-N5-2); anexo da NT 13/2026 (Q226-1); arquivo de cBenef e forma de chegada do validador (Q172-E1, Q172-E5) | 38, 0, 1.65 e 3.2 |
| Importação e Gecex | Lista consolidada do art. 2º da Res. 553 (Gecex); ato do **Confia** (Q187-3 e Q180-3) | 38, 0 e 1.5b |
| Reforma | Ato conjunto do **fator de redução da importação** (Q198-12, Q-N8-2); ato do **valor de referência do Imposto Seletivo** (Q196-10) | 38, 3.2 e 1.65 |
| Outros | Ato COTEPE 47/15 e manual do SEDIF-SN; Manual do PGDAS-D e do DAS-MEI de 2027 e art. 30 da Resolução CGSN 140; demonstrativo de gastos tributários da LOA 2026; Anexo III antigo da IN RFB 2.119/2022 e lista da situação cadastral do CNPJ; TJLP trimestral, IN RFB 1.700 (art. 75) e IN RFB 1.037 atual; texto da LC 235/2026 | 38, 3.2 |

# 4. Alberto: informar fatos da Mlegate

São perguntas de **sim ou não, ou de quais clientes**. Sem a resposta, o desenho que depende dela fica **pronto e desligado** (D-N68: o que é de um regime só entra quando há cliente).

| Assunto | Itens | Onde |
|---|---|---|
| Cooperativas | **Q-E**: quais clientes são cooperativas, quantos associados, se optaram pelo regime específico (prazo de 31/10/2026, **vencido**) | 38, 1.7 |
| DES-IF | **Q80-5**: quais clientes equiparados existem e o que já foi entregue (o módulo de outubro venceu em 10/11/2026) | 38, 1.6 |
| Subvenção | P46-12: a Mlegate tem subvenção para investimento hoje? | 38, 1.7 |
| Estabelecimento sem IE | Q234-3: **qual** estabelecimento e **desde quando** emite sem inscrição estadual | 38, 1.48 |
| DIR, DeRE | Q-N7-2 (algum cliente é courier ou comércio eletrônico que apresenta a DIR?), Q-N8-1 (declarante da DeRE?) | 38, 1.65 |
| Combustíveis | Q218-E1 a Q218-E9 (posto revendedor, usina, distribuidor, como chegam as leituras e as medições, modelos de cupom), Q173-E2 (produtor, refinaria, importador ou distribuidor que adere aos programas), Q170-E6 (refinaria, formulador, importador com mistura de EAC) | 38, 3.17, 3.10 e 3.9 |
| ZFM e UFs | Q158-E4 (cliente na Zona Franca ou nas áreas de livre comércio?), Q172-E4 (em que UFs há clientes) | 38, 3.12 e 3.11 |
| Gorjeta e reservas | Q150-E1 a Q150-E4: rubrica de gorjeta na folha, PDV de bar e restaurante, sistema de reservas, cClassTrib das notas à cooperativa | 38, 3.8 |
| Contratos bancários | Q250-54 (c): vai cobrar mensalidade por Pix Automático? Q250-55: vende pela internet com NuPay? Q250-23: paga IPVA ou licenciamento de frota no PR ou em MG? Q250-19 e Q250-44: usa rateio de crédito, débito automático da cobrança, depósito identificado, cartão ou abertura de contas pelo Bradesco? | 38, 1.54 |

# 5. Contador (documento 188)

**Todas as perguntas do contador ficam só no documento 188** (regra de 09/11/2026, D-N501). Estado medido hoje: **385 perguntas, em 39 partes**. **338 estão abertas**, 16 respondidas em parte, 13 respondidas, 10 respondidas por Alberto (a confirmar com o contador), 3 com resposta recebida e 5 com situação própria (procedimento confirmado, decidida e aprovada por Alberto e outras).

**As mais recentes, que dependem de o contador responder para os valores deixarem de ser provisórios:**

| Item | Assunto | Parte |
|---|---|---|
| C382 | Quais dos 32 eventos da NT 2026.011 (IBS e CBS) a Mlegate e os clientes têm de registrar | 34 |
| C383 | «Receita líquida» e tributos sobre a venda no BI de ganho ou perda | 35 |
| C384 | Migração do sistema anterior no meio do ano: razão, ECD, ECF e saldos fiscais de abertura | 36 |
| C385 | Custo de projeto por entregável: imobilizado em andamento, custo diferido, serviço em elaboração, CIAP | 37 |
| C386 | Gestão de caixa: datas da folha, do 13º, das férias e da rescisão; se o sábado conta no quinto dia útil | 38 |
| C387 | Gestão de caixa: retenção de cliente privado, split payment e apuração prévia dos tributos sobre vendas | 38 |
| C388 | Preço de gôndola da NF-e e da NFC-e: a fórmula que a Receita espera (ordem das bases, ICMS por dentro, o que é «líquido»), arredondamento e conferência do pagamento com o `vNFTot` (ampliada em 11/12/2026) | 39 |
| C389 | NFC-e em contingência: guarda eletrônica do XML no lugar da segunda via (termo no livro modelo 6) | 39 |

**Do documento 38 que apontam para o 188:** Q93-7 (C8), Q118-2 (C9), Q122-1 (C11), Q130-4 (C12), Q140-6a a 6e (C212) e Q179-2 (C215). **Ainda não escritas no 188**, à espera de você: a **C377** (PIS/Pasep sobre a folha), a dúvida da DIMOB e as dúvidas do documento 43 (seção 2, Q-N12-2 e Q-N7-1). **A C375, a C378 e a C379 estão reservadas** a propostas de documentos.

# 6. Gerentes dos bancos, XP, Nubank e Celcoin (por intermédio de Alberto)

Só o gerente, o contrato ou o suporte do banco respondem. **Em todas as fases o ERP já tem tratamento provisório** (por exemplo, `portal_manual` até a confirmação do meio do CNAB). Os textos estão no documento 38, seção 1.54, com o resumo no documento 254.

| Banco | Itens | O que falta saber |
|---|---|---|
| **Itaú (341)** | Q250-61, Q250-68; Q250-49 (código 10) | Contrato do Cash Management; se o CNAB 240 sobe no aplicativo web ou por outro meio; o significado do código 10 de retorno |
| **Bradesco (237)** | Q250-18, Q250-19, Q250-20, Q250-24, Q250-69, Q250-44, Q250-51 | Produtos, conta e carteira de cobrança, certificado A1; manuais do DDA e do Pix Automático (não há API por enquanto); validação dos certificados de webhook; Pix em lote por Multipag, Pag-For ou API; contrato da API de pagamento de boleto |
| **Banco do Brasil (001)** | Q250-26, Q250-27, Q250-28, Q250-29, Q250-51 | Convênios, webhook de baixa, extrato, PagBB; guia do webhook, significado das baixas operacionais 1 e 2, token e validade; produtos fora do desenho; certificados da PKI do banco; produção liberada para webhook |
| **Caixa (104)** | Q250-31, Q250-32, Q250-33, Q250-37, Q250-38, Q250-49, Q250-51, Q250-56, Q250-77, Q250-78 | Contrato e habilitação do webservice; manuais do CNAB de retorno, extrato, DDA e Pix comum; webhook, token e limites do Pix Automático; boleto impresso e fator de vencimento; convênio do Pix Automático; meio de transmissão; NSA; posições do SOLICREC e do REC |
| **Santander (033)** | Q250-40, Q250-41, Q250-51 | Workspace, contas e produtos; endereço do token e certificado; horários, cortes e limites; validade da consulta |
| **Nubank** | Q250-12 | A conta PJ tem arquivo de extrato ou DDA? Não há API (confirmado por Alberto em 24/11/2026) |
| **XP** | Q250-12, Q250-54, Q250-70 | API, CNAB, DDA ou extrato; se a conta é PJ; contrato e meio do CNAB 240 |
| **Celcoin** | Q250-52 | Lista de tarifas, eventos `charge-*`, mTLS e lista de IPs (opção do driver `agregador`, depende da proposta comercial, Q250-3) |

**Fora desta lista, já respondidas:** Q250-16 (Itaú), Q250-43 (Bradesco), Q250-76 (Caixa), Q250-47 (FGTS, parte b), Q250-55 (PicPay) e Q250-54 (a), todas total ou parcialmente; confira o 38 para o que sobrou em cada uma.

# 7. Equipe (desenvolvimento, RH e implantação)

Itens do documento 38, seção 3, que a equipe confere **no sistema ou em fonte oficial**. Todos têm tratamento provisório.

| Bloco | Itens | O que conferir |
|---|---|---|
| Banco de dados | **T-SQL numa instância do SQL Server** | O T-SQL foi lido pelo analisador e **nunca executado**; o DDL do PostgreSQL 16 roda sem erro |
| Banco de dados | Itens da seção 3.3 | Índice único que ignora vazio, unicidade das janelas e do tipo de baixa, área de inconsistências, validação de IBAN e SWIFT, código do CNAB e do PIX, carga das 1.061 instituições financeiras |
| NF-e e NT | Q163-E1, Q163-E2, Q162-E1, Q162-E2, Q164-E1, Q165-E5 | Datas da NT 2026.004 e das NT do BP-e, NFAg, NFGas, NF3e, NFCom e CT-e; valores dos domínios `tipo_receita_bruta_sn` e `tPag`; sucessões da NCM |
| NFS-e, MOC e eventos | Q165-E2, Q165-E3, Q165-E4, Q164-E3, Q156-E1, Q157-E1, Q157-E2, Q157-E4 | Eventos dos MOCs, `tpFat`, tabelas SPED 4.4.x, evento de embarque, desconto condicional, competência da DPS, pagamento antecipado, série da Selic |
| Outros documentos | Q173-E1, Q173-E4, Q173-E5, Q173-E6, Q172-E2, Q172-E3, Q158-E1, Q158-E2, Q175-E1, Q175-E3, Q177-E1, Q150-E1 a Q150-E4 | Campo do desconto na NF-e de combustível, método do desconto médio, relatório à ANP, tipo de título da subvenção, valor do DF e do ISS fixo, códigos de internamento, partes da ZFM, modelo 02 consolidado, sete datas do cartão |
| Seção 3.1 | P40-04, P40-05, Q-3 a Q-15 (documentos 41, 42 e 43), Q-N1 a Q-N11 (documento 40), P-22, P-01 a P-09, P-24, P-25 a P-27, P-40, Q61-x, Q62-x, Q67-x | Datas e inconsistências de NT, NFS-e Nacional, NFCom e CT-e; alíquotas de CBS e IBS; fontes (Convênio 142/18, Bacen, IBGE); primeiro XML real da DCTFWeb; limitações assumidas |
| eSocial e ECF | Código de retorno «registro já existe» (D-N301 a D-N303) e `dtBase` (D-N304); carga do leiaute 12 da ECF (D-N320) e a versão 12 ou 13 (D-N340) | Conferir no MOS e com o contador |
| Implantação | Endereço público do webhook, certificado, chave mestra do cofre | Junto com o D-12 |

# 8. Claude (meu lado)

| Item | O que é | Depende de |
|---|---|---|
| **Q304-8** | Conferir `Mov_Estoque_Sugestao` para ligar a reposição de estoque à data programada da fase | Nada: posso fazer agora |
| **Seis conferências abertas (documento 307)** | Q157-E3 e Q158-E3 (propostas de campo) e Q170-E4, Q175-E2, Q176-E4 e Q176-E5 (ler a fonte ou o módulo antes de dizer se falta algo) | Sua aprovação para a rodada |
| **Regra da admissão como origem do compromisso orçamentário** | A única função fora do inventário sem decisão (Q307-1, seção 2) | Sua resposta |
| **Q-N5-4, Q-N5-5, Q-N8-7** | As três rodadas de leitura e conferência (14 eventos da NT 2026.011, NT 2025.002 v1.60, Resolução CGIBS 6) | Sua aprovação na seção 2 |
| **Cargas das revisões 72 e 73** | Tabelas 12 e 22 do eSocial (124 e 269 pares), janelas e fusos de envio, códigos de retorno do provedor de loja, linha de WhatsApp da LGPD, conferência da Tabela 04 | O Anexo I do MOS e dados que faltam |
| **Cargas do documento 284** | Catálogo de relações do grafo e famílias de transmissão e mapa de resultados | Quando você pedir; sem bloqueio |
| **Documento 271** | Alocação temporária de colaborador e projeto em obra (Q267-5) | Quando você pedir |
| **Respostas do contador** | Atualizar o 188 e o dicionário a cada resposta | O contador, nas C385 a C389 em especial |
| **Gestão de caixa e PCP** | As leituras minhas das revisões 78 e 79 (documento 305, seção 4) | Sua correção |
| **A construção** | Cálculos, telas e relatórios de todos os motores | Fim do roteiro e a D-12 |

# 9. Prazos de calendário

As datas do documento 38, seção 4, vêm de um texto de 11/10/2026 e **não foram reconferidas nas fontes oficiais**. **Já passaram em 09/12/2026** (marquei no 38 para você confirmar se foram atendidas): 16/11, 23/11, 30/11 (opção pelo regime regular de IBS e CBS no Simples) e 01/12 (NFAg, NFGás, NFS-e de plataformas e NFS-e do aluguel). **A vencer:** 14/12/2026 (CT-e Simplificado, só se houver cliente; códigos de incidência do salário-paternidade), 20/12/2026 (receita e folha de 12/2025 a 11/2026 de quem ingressa no Simples em 01/01/2027), 01/01/2027 e 20/01/2027.

*Mlegate · Alberto Beyeler · Dezembro de 2026*
