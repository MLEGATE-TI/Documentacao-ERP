# CT-01 Plano de implementação e conformidade (ondas e DDL, análise de conformidade com a legislação, perfis previstos e fila de desenho, reconstrução do DDL): destino CT-01

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e, depois dos motores e dos oito módulos, escolheu fazer **só os controles pequenos** (CT-01, CT-02 sem o 188 e CT-04). Este é o **CT-01**. Ele reúne **quatro dos cinco documentos** que o plano 289 liga a este destino, **inteiros e sem alteração**: **31** (o plano de implementação por ondas e o DDL, na revisão 73), **32** (a análise de conformidade com a legislação brasileira, de 04/10/2026), **94** (os perfis de cliente previstos e a fila de desenho) e **287** (a reconstrução do DDL). **O quinto, o 289 (o plano de concentração), fica de fora de propósito**: é o plano vivo, muda a cada entrega e não faz sentido copiá-lo para dentro de um destino que ele mesmo descreve. **Os textos são os mais recentes que achei:** o 31 e o 287 de hoje; o 32 e o 94 como foram escritos (04/10/2026 e 27/10/2026, com correções até 04/11/2026), porque ninguém os reescreveu depois. **Nada foi aplicado ao dicionário** (revisão 74) e os documentos de origem **não mudaram**.*

*Este destino tem **1 volume**, com os documentos 31, 32, 94 e 287 inteiros (cerca de 142 KB).*

# 1. Resumo

É o **controle técnico e de conformidade** do ERP, em quatro papéis. **(1) O plano de ondas e o DDL** (31 e 287): o dicionário vira **1.614 tabelas físicas** (1.326 entidades; as 288 entidades mestres viram duas tabelas cada, identidade e versão), em **oito ondas** (0 a 7) montadas pela regra de que nenhuma chave estrangeira obrigatória aponta para uma onda posterior; o DDL sai **por dialeto**, T-SQL para o SQL Server (o banco inicial, decisão de 04/10/2026) e PostgreSQL 16, e o 287 descreve o **gerador reconstruído** que o produz. **(2) A análise de conformidade** (32): o confronto do dicionário com as obrigações fiscais, contábeis, previdenciárias e trabalhistas, em 04/10/2026, com a matriz por obrigação e as **lacunas G-01 a G-16** (o ciclo de emissão dos documentos fiscais, a apuração periódica do ICMS e do IPI, o Simples Nacional como regime da própria empresa e outras). **(3) A fila de desenho** (94): os 14 perfis de cliente que você marcou como «previsto», os **oito blocos** (B0 a B7) em que as lacunas do Decreto 12.955 foram agrupadas e a ordem sugerida.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Controle** (CT-01 do plano 289). O 31 é o documento vivo que acompanha cada revisão; os outros três são relatórios de uma data |
| **Origens** | **4 documentos inteiros**: 31, 32, 94 e 287 (cerca de 142 KB). O 289 fica fora (ver acima) |
| **No dicionário** | **Não cria entidade nem campo.** O 31 e o 287 **descrevem** o dicionário e o DDL; o 32 e o 94 são relatórios e propostas. O que decorreu deles está nos módulos e motores (seção 3) |
| **Perguntas em aberto para você** | **Nenhuma de desenho que eu tenha achado**; **uma conferência minha** (seção 4): as decisões D-2 a D-12 do 31 |
| **Perguntas para o contador** | Nenhuma própria. As pendências do documento 26 que o 31 cita (P-01 a P-42) **não estão aqui**: o 26 é do CT-03 |
| **Decisões** | Documento 14: **D-N775** (o gerador do 287), **D-N776** (a Q287-1), **D-N786** e **D-N790** (as consolidações que o 31 registra) e as D-N267 a D-N282 e D-N284 (os perfis do 94) |
| **O que não está pronto** | **O T-SQL nunca foi executado no SQL Server** (só gerado e lido pelo analisador); **as cargas** (relações do grafo de rastreio, famílias de transmissão e mapa de resultados); **o teste de carga e de desempenho**; **a conferência de que cada lacuna G do 32 foi atendida** (seção 3.3) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início, das tabelas-resumo, das decisões, das perguntas e dos limites dos quatro documentos. **Não conferi linha a linha** as tabelas por onda, as chaves estrangeiras que esperam a onda de destino (seção 3.1 do 31), o mapa de precisão numérica, a matriz do 32 nem a lista de nomes por bloco do 94. **Vale o texto das origens** e, onde houve resposta sua depois, o documento 14.*

## 2.1 O plano de ondas e o DDL (documentos 31 e 287)

**A divisão em ondas** obedece uma regra só: nenhuma chave estrangeira obrigatória aponta para uma onda posterior (a onda 0 é a Fase 0, a fundação; a 1, o financeiro base; a 2, o Jurídico; a 3, a Contabilidade e Fiscal; a 4, suprimentos e comercial; a 5, produção, expedição e contratos; a 6, a Folha e RH; a 7, o Portal do Cliente). As chaves que esperam a onda de destino ficam listadas na seção 3.1 do 31. **As decisões já tomadas:** o banco inicial é o **SQL Server** com uma **camada de integração** que isole o banco (D-1, 04/10/2026); o back-end em **C#** e o front-end em **React** (D-10); o DDL é gerado **por dialeto**, e o PostgreSQL 16 serve de prova de que a estrutura não depende de um único banco. **O que o DDL da revisão 73 mostra:** o PostgreSQL 16 executou os oito arquivos de onda e o de comentários numa instância nova **sem erro**, com 1.614 tabelas, 4.270 chaves estrangeiras, 4.672 índices, 2.278 CHECK, 575 chaves únicas e 13.508 comentários. **O 287** descreve o gerador reconstruído (o `gen.py`, o `model.py`, o `extract.py` e a auditoria `audit.py`, no pacote DDL) e as **diferenças** em relação ao 31 da revisão 65; o alerta do gerador (13 textos sem tamanho em chave única, limitados a 200) virou a **Q287-1**, que você aprovou (D-N776) e que entrou na revisão 72. **A ordem técnica** (o que pode existir antes do quê) e **a ordem de negócio** (o que a Mlegate precisa primeiro) ficam lado a lado na seção 6 do 31; a escolha entre elas é a D-2.

## 2.2 A análise de conformidade (documento 32)

Em 04/10/2026, contra o dicionário daquela data (o texto dá **539 entidades e 4.963 campos** no método; **está defasado**: hoje são 1.326 e 15.692), o 32 classificou cada obrigação em **Coberto**, **Parcial**, **Lacuna**, **Fora de escopo** ou **Plugin**. **Forte:** o Reinf, o eSocial, a DCTFWeb e a MIT, a extinção da DIRF, o IRPJ e a CSLL com LALUR, a presunção e o arbitramento, o PIS e a Cofins, a ECD, a ECF (núcleo) e a camada de IBS e CBS. **A lacuna mais sensível:** o ciclo de emissão e recepção dos documentos fiscais eletrônicos (série e numeração, eventos, lote, XML, a DPS da NFS-e), que o dicionário não tinha. **As três perguntas de escopo** da seção 8 você respondeu em 04/10/2026 (o Simples Nacional entra no escopo; a emissão será do próprio ERP, em módulo independente; clientes com ICMS, IPI, ICMS-ST e imóveis), e o desenho resultante foi para o documento 33. **O 32 é um retrato de uma data:** os prazos do seu calendário (outubro de 2026 a março de 2027) vêm em parte de fontes secundárias, como o próprio documento declara.

## 2.3 Os perfis previstos e a fila de desenho (documento 94)

O 94 cruzou os 14 perfis marcados «previsto» (Q70-1) com as lacunas do Decreto 12.955 e agrupou **67 nomes de entidade** em **oito blocos**: **B0** (o que vale para qualquer cliente), **B1** (comércio exterior), **B2** (a qualificação do participante perante a CBS), **B3** (compras governamentais e Zona Franca), **B4** (financeiro, seguro e saúde), **B5** (regimes setoriais), **B6** (o regime automotivo) e **B7** (marketplace e PSP), mais 11 nomes superados e **33 ganchos** sem perfil marcado. **As respostas:** os oito perfis sem resposta **ficam como gancho** (Q94-5); o **split payment segue adiado para janeiro de 2028** e só o marketplace avança (Q94-6); a ordem (Q94-1) foi **o B2 primeiro, sozinho, e depois o B0a**. **O 94 não altera o dicionário**: cada bloco só virou desenho em documento próprio depois.

# 3. O que está no dicionário

## 3.1 Nenhuma entidade é do controle

Este destino **não tem entidade própria**: o 31 e o 287 **medem** o dicionário e o DDL; o 32 e o 94 **propõem**. Por isso **não há tabela de entidades** nesta seção.

## 3.2 O que cada documento registra

| Documento | O que registra | Medido na |
|---|---|---|
| **31** | As ondas, a divisão das entidades, as convenções do DDL, a camada de integração com o banco, as decisões D-1 a D-12 e a verificação de cada revisão | **Revisão 73** (1.326 entidades, 15.692 campos, 3.983 chaves, 288 mestres, 1.614 tabelas) |
| **287** | O gerador do DDL, as leituras minhas, o alerta do gerador e os arquivos do pacote | **Revisão 71** (o 31 traz depois a regeração das revisões 72 e 73) |
| **32** | A matriz de conformidade, o calendário regulatório e as lacunas G-01 a G-16 | **04/10/2026** (revisão 50 da Fase 0) |
| **94** | Os perfis, os blocos B0 a B7 e a ordem | **27/10/2026**, com correções até 04/11/2026 |

## 3.3 O que não conferi

- **Se cada lacuna G do 32 foi atendida.** Pelos títulos dos documentos do Projeto, vários assuntos foram desenhados depois (os documentos fiscais eletrônicos, o ICMS e o IPI, o Simples Nacional e as outras declarações, a CBS e o IBS, o comércio exterior); **não fiz o cruzamento G por G**.
- **Se cada bloco do 94 entrou no dicionário e em qual revisão.** Pelos títulos dos documentos do Projeto, o **B1** (comércio exterior) virou o MD-04 e o **B2**, o **B3**, o **B4**, o **B6** e o **B7** têm documentos de desenho próprios (116, 158, 198, 202 e 212); o **B0a**, o **B0b** e o **B5** também têm (157, 200, 201 e 150). **Não conferi em que revisão cada bloco entrou nem bloco a bloco** se tudo o que o 94 listou foi desenhado.
- **O texto de campo e o tamanho dos textos** do mapa de precisão do 31: o 31 trata o mapa como **heurístico** (D-5).

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você:** **nenhuma pergunta de desenho achei nos quatro documentos.** A **Q94-7** (quais textos mandar primeiro: LC 225, Decreto 13.133, consolidação com o Decreto 13.075 e Anexos I a XV da LC 214) **está fechada no documento 14 (D-N408)**: você respondeu que os anexos já tinham sido enviados.

**Conferência minha, que não fecho sem você:** o 31 traz **as decisões D-2 a D-12** com recomendação (a ordem de implementação, o tipo do identificador, o tipo da competência, o mapa de precisão, a partição das tabelas grandes, a ferramenta de migração, o texto em chave única, o nvarchar e o framework de integração). **Não achei no 14 registro de resposta** a elas (procurei pelos termos principais); a D-9 foi tratada pela Q287-1. **Recomendação:** confirmar as recomendações do 31 (bigint, date com CHECK, nvarchar para texto, scripts por onda com DbUp ou Flyway, biblioteca própria sobre o Entity Framework Core) **antes de gerar o primeiro código**. **Enquanto isso, o DDL usa as recomendações.**

# 5. Fontes e limites

**Fontes:** os quatro documentos, que se apoiam no **dicionário** (revisão 73 no 31 e no 287), no **programa de auditoria** e no **gerador do DDL**, nos **documentos 10, 14, 26, 28, 30, 33 e 70** e nas **suas respostas** de 04/10/2026, 27/10/2026 e 07/12/2026. **Limites que os próprios documentos declaram:** o **T-SQL não foi executado** no SQL Server (só gerado e verificado na sintaxe); a classificação do 94 é do documento 70, por leituras independentes, **só reconferida em seis achados**; o 32 **não leu os XSD e os manuais oficiais campo a campo** e parte dos prazos vem de **fonte secundária**. **Limites desta reunião:** li o início, as tabelas-resumo, as decisões, as perguntas e os limites dos quatro documentos, **mas não conferi linha a linha** as tabelas por onda, a matriz do 32 nem a lista de nomes por bloco do 94; **as revisões e as decisões** vêm do documento 14. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Quatro origens inteiras (31, 32, 94 e 287); o 289 fica fora; sem pergunta de desenho aberta com você; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 31

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Plano de Implementação por Ondas e DDL — Documento 31

*Ordem técnica de construção do banco a partir do dicionário (revisão 73 do dicionário, de 07/12/2026: Fase 0 revisão 110, Folha & RH 41, Contabilidade & Fiscal 77, CRM & Vendas 30, Compras 33, Estoque 19, Produção 17, Contas a Pagar/Receber 33, Tesouraria 17, Jurídico 13, Gestão de Contratos 9), com o DDL gerado e testado até a revisão 65; **na revisão 72 (documento 290: o motor de mensagens e o de pagamento de loja do documento 288 e as Tabelas 12 e 22 do eSocial entram no dicionário; D-N786) entraram 18 entidades (1.308 para 1.326), 3 mestres (285 para 288), 247 campos (15.442 para 15.689) e 55 chaves estrangeiras de campo (3.926 para 3.981), medidos pelo programa de auditoria e confirmados pelo DDL regerado: Fase 0 (onda 0) +8 entidades, Tesouraria (onda 1) +8 e Folha & RH (onda 6) +2; o DDL gerado tem 1.614 tabelas**; **na revisão 71 (documento 286: os 5 campos de segredo restantes viram referência ao cofre e a chave mestra fica num serviço de chaves gerenciado; D-N774) 3.921 para 3.926 chaves estrangeiras de campo, medidas pelo programa de auditoria, sem entidade nova e sem campo a mais; **requisito de infraestrutura da onda 0: o serviço de chaves gerenciado (KMS, com HSM do provedor) precisa existir antes de o cofre guardar o primeiro segredo**; **na revisão 70 (documento 285: o cofre de segredos cifrado e o vencimento ativo do certificado; D-N772) entrou 1 entidade mestre (`Cad_Cofre_Segredo`, na Fase 0, onda 0): 1.307 para 1.308 entidades, 284 para 285 mestres, 15.424 para 15.442 campos e 3.912 para 3.921 chaves estrangeiras de campo, medidos pelo programa de auditoria; `Cad_Certificado_Digital` (Jurídico, onda 2) troca 2 campos por 4; o esperado é 1.593 tabelas físicas e o DDL não foi regerado**; **na revisão 69 (documento 284: auditoria universal, versão 2: trilha de alteração independente, grafo de rastreio, restauração e transmissão independente; D-N770) entraram 10 entidades (1.297 para 1.307), 3 mestres (281 para 284), 147 campos (15.277 para 15.424) e 36 chaves estrangeiras de campo (3.876 para 3.912), todas medidas pelo programa de auditoria**: Fase 0 (onda 0) +5 entidades e Contabilidade & Fiscal (onda 3) +5; **sem coluna de autoria nas tabelas** (a convenção do documento 280 foi retirada); o esperado é **1.591 tabelas físicas**, e o DDL e o T-SQL **não foram regenerados** (a carga dos catálogos de relações e de famílias de transmissão fica para depois); **na revisão 68 (documento 278: parâmetros com vigência, assinador único, EC 141/2026, histórico e ambiente do eSocial; D-N762) entraram 8 entidades (1.289 para 1.297), 4 mestres (277 para 281), 108 campos (15.169 para 15.277) e 29 chaves estrangeiras de campo (3.846 para 3.875)**: Fase 0 (onda 0) +1 entidade, Jurídico (onda 2) +4 e Folha & RH (onda 6) +3; as contagens da tabela abaixo foram refeitas somando os anexos, **sem gerador**; o DDL e o T-SQL **não foram regenerados nem executados** (o esperado é 1.578 tabelas físicas; chaves estrangeiras do DDL, índices e comentários não recalculados); **na revisão 67 (documento 272: importação do S-1000, o cadastro do empregador no eSocial; D-N746) entraram só 6 valores de enumeração e descrições, **sem campo, entidade, Carga ou valor de domínio novo** (continuam 15.169 campos); o DDL e o T-SQL **não foram regenerados nem executados** nesta revisão; **na revisão 66 (documento 269: importação do S-1005 e do S-1070; D-N740) entrou 1 campo novo, `Cad_Cno_Obra.Observacoes` (de 15.168 para 15.169 campos, na onda 3), 11 valores de enumeração e 2 valores de cadastro em domínios abertos; entidades, tabelas, chaves estrangeiras e índices não mudam por construção, mas o DDL e o T-SQL não foram regenerados nem executados nesta revisão** (a ferramenta de geração se perdeu numa troca de ambiente; o comentário da coluna nova é +1 e as contagens de tabelas físicas, chaves e índices abaixo são as da revisão 65); os números abaixo **não mudaram** na revisão 65 (documento 266: importação do S-1020; só 7 valores de enumeração e descrições, sem entidade, campo, tabela, chave estrangeira, índice ou comentário novo; D-N728 a D-N730) nem na revisão 64 (documento 264: importação do S-1010; só 8 valores de enumeração e descrições, sem entidade, campo, tabela, chave estrangeira, índice ou comentário novo; D-N720 a D-N724) e foram refeitos depois da consolidação da revisão 63 (documento 262: o desenho do documento 259, versão 10, com a entidade nova `Cad_Conta_Contabil_Dimensao` (3 campos), `Numero_Lancamento` em `Cad_Motor_Regra_Resultado`, `ID_Dimensao` em `Cad_Motor_Regra_Criterio` e a saída de `ID_Lote_Contabil` do lote da folha externa; D-N717 a D-N719; de 1288 para 1289 entidades, de 15164 para 15168 campos, de 1565 para 1566 tabelas, de 4121 para 4123 chaves estrangeiras, 4211 índices e de 12847 para 12851 comentários; as entidades mestres continuam 277) e, antes dela, depois da consolidação da revisão 62 (documento 261: o desenho da folha externa do documento 259, versão 6, em 6 entidades novas de Folha & RH e 61 campos, mais 3 campos novos em entidades que já existiam e o valor `folha_externa` em `Mov_Lote_Lancamento.Origem_Tipo`; D-N712 a D-N715; de 1282 para 1288 entidades, de 15100 para 15164 campos, de 1559 para 1565 tabelas, de 4100 para 4121 chaves estrangeiras, de 4192 para 4211 índices e de 12791 para 12847 comentários; as entidades mestres continuam 277) e, antes dela, depois da consolidação da revisão 61 (documento 260: o desenho da folha externa do documento 259, em 3 entidades novas de Folha & RH e 41 campos, mais 4 campos novos em entidades que já existiam; D-N707, D-N710 e D-N711; de 1279 para 1282 entidades, de 15055 para 15100 campos, de 1556 para 1559 tabelas, de 4086 para 4100 chaves estrangeiras, de 4178 para 4192 índices e de 12750 para 12791 comentários; as entidades mestres continuam 277 e as chaves que esperam a onda de destino não mudam) e, antes dela, depois da consolidação da revisão 60 (documento 258: o desenho do FGTS do documento 252, em 9 entidades novas de Folha & RH e 111 campos, mais o valor `folha_externa` em `Mov_Titulo.Origem_Tipo`; D-N697, D-N702, D-N705 e D-N706; de 1270 para 1279 entidades, de 14944 para 15055 campos, de 1547 para 1556 tabelas, de 4059 para 4086 chaves estrangeiras, de 4151 para 4178 índices e de 12657 para 12750 comentários; as entidades mestres continuam 277 e as chaves que esperam a onda de destino não mudam) e, antes dela, depois da consolidação da revisão 59 (documento 257: o parâmetro do convênio de folha, `Cad_Rh_Parametro_Pagamento_Folha`, e os campos `Meio_Transmissao` e `Layout_Cnab`, do documento 250, D-N680, D-N688 e D-N689; 1 entidade nova e 10 campos; de 1269 para 1270 entidades, de 14934 para 14944 campos, de 1545 para 1547 tabelas, de 4056 para 4059 chaves estrangeiras, de 4148 para 4151 índices e de 12648 para 12657 comentários; as entidades mestres passam de 276 a 277; as chaves que esperam a onda de destino continuam 93) e, antes dela, depois da consolidação da revisão 58 (documento 256: o parâmetro global do boleto com ou sem Pix, `Cad_Cobranca_Parametro`, e o valor `debito_veicular`, do documento 250, D-N666 e D-N675; 1 entidade nova e 6 campos; de 1268 para 1269 entidades, de 14928 para 14934 campos, de 1543 para 1545 tabelas, de 4055 para 4056 chaves estrangeiras, de 4147 para 4148 índices e de 12643 para 12648 comentários; as entidades mestres passam de 275 a 276; as chaves que esperam a onda de destino continuam 93) e, antes dela, depois da consolidação da revisão 57 (documento 255: o estoque proativo, documento 251, D-N640, D-N661 e D-N662; 3 entidades novas, a política de reposição e a sugestão de reposição no Estoque e a fila de produção na Produção; 5 campos novos em Mov_Estoque_Reserva e 2 em Mov_Ordem_Producao_Item; de 1265 para 1268 entidades, de 14871 para 14928 campos, de 3764 para 3780 campos de referência, de 1539 para 1543 tabelas, de 4038 para 4055 chaves estrangeiras, de 4130 para 4147 índices e de 12589 para 12643 comentários; as entidades mestres passam de 274 a 275; as chaves que esperam a onda de destino vão de 92 a 93) e, antes dela, depois da consolidação da revisão 56 (documento 253: o documento 250, motor de envio bancário, pelas recomendações, D-N639 a D-N658; 16 entidades novas, 15 na Tesouraria (driver, matriz de capacidades, canal da conta, carteiras, webhook do canal, mensagem, histórico, mapa de ocorrências, DDA, três do Pix Automático, dados de tributo e de cobrança do item e certificados dos bancos) e 1 na Folha & RH (Cad_Rh_Parametro_Vencimento_Encargo, o vencimento do FGTS em parâmetro); 53 campos novos em 5 entidades existentes; de 1249 para 1265 entidades, de 14529 para 14871 campos, de 3721 para 3764 campos de referência, de 1518 para 1539 tabelas, de 3990 para 4038 chaves estrangeiras, de 4082 para 4130 índices e de 12263 para 12589 comentários; os domínios passam de 374 para 376 e as entidades mestres de 269 a 274; as chaves que esperam a onda de destino vão de 90 a 92) e, antes dela, depois da consolidação da revisão 55 (documento 249: os documentos 247 e 248 como aprovados, D-N631 a D-N637; 6 entidades novas, Cad_Tipo_Depreciacao, Cad_Ativo_Imobilizado_Classe_Depreciacao, Cad_Ativo_Imobilizado_Depreciacao_Parametro, Mov_Ativo_Ajuste_Valor e Mov_Ativo_Depreciacao_Pausa (Motores Transversais, onda 0) e Cad_Taxa_Depreciacao_Fiscal (Contabilidade & Fiscal, onda 3); 3 campos novos em Cad_Ativo_Imobilizado e Mov_Ativo_Depreciacao.ID_Tipo_Depreciacao no lugar da lista fixa; de 1243 para 1249 entidades, de 14460 para 14529 campos, de 3706 para 3721 campos de referência, de 1509 para 1518 tabelas, de 3972 para 3990 chaves estrangeiras, de 4064 para 4082 índices e de 12200 para 12263 comentários; os 374 domínios ficam como estavam e as entidades mestres passam de 266 a 269 (as 3 entidades novas com tabela de versão); as chaves que esperam a onda de destino vão de 87 a 90) e, antes dela, depois da consolidação da revisão 54 (documento 244: o documento 243 como aprovado, Q243-1 a Q243-3, D-N624 a D-N626; 1 entidade nova, Cad_Percentual_Tributos_Aproximados (parâmetro com vigência, 10 campos: o percentual aproximado dos tributos por NCM ou NBS e por filial); 2 campos novos, opcionais, em Mov_Nota_Fiscal_Saida_Item (Valor_Tributos_Aproximados e Percentual_Tributos_Aproximados); de 1242 para 1243 entidades, de 14448 para 14460 campos, de 3703 para 3706 campos de referência, de 1508 para 1509 tabelas, de 3969 para 3972 chaves estrangeiras, de 4060 para 4064 índices e de 12189 para 12200 comentários; os 374 domínios, as 266 entidades mestres e as 87 chaves que esperam a onda de destino ficam como estavam) e, antes dela, depois da consolidação da revisão 53 (documento 242: o documento 241 como aprovado, Q241-2 a Q241-8, D-N621; nenhuma entidade nova; 9 campos novos, 5 em Mov_Dfe_Evento (Numero_Pin_E, Local_Fato, Posto_Fato, Prazo_Cumprido e Data_Hora_Hash), 1 em Mov_Dfe_Evento_Item (Codigo_Justificativa_Status), 1 em Mov_Dfe_Distribuicao (Chave_Consultada) e 2 em Mov_Apuracao_Tributo_Item_Complemento (Percentual_Municipio e Valor_Municipio), todos opcionais; 4 valores novos de enumeração em campos (ccg_gtin, por_nsu_unico, por_chave e monofasia_diferenca_biocombustivel); de 14439 para 14448 campos e de 12180 para 12189 comentários; as 1242 entidades, as 1508 tabelas, as 3703 referências, as 3969 chaves estrangeiras, os 4060 índices, os 374 domínios e as 87 chaves que esperam a onda de destino ficam como estavam) e, antes dela, depois da consolidação da revisão 52 (documento 240: o documento 239 como aprovado, Q238-1 e Q239-1 a Q239-3, D-N618 e D-N619; nenhuma entidade nova; 1 campo novo, Numero_Item_Anexo em Cad_Taxa_Depreciacao_Cbs, na identidade, e ID_Classificacao_Mercadoria dessa entidade passou a opcional; de 14438 para 14439 campos e de 12179 para 12180 comentários; as 1242 entidades, as 1508 tabelas, as 3703 referências, as 3969 chaves estrangeiras, os 4060 índices e as 87 chaves que esperam a onda de destino ficam como estavam) e, antes dela, depois da consolidação da revisão 51 (documento 237: as Q235-1 a Q235-7 e as Q236-1, Q236-3 e Q236-4, a lista de autopeças não produzidas e a lista "sem similar nacional", D-N608 a D-N614; nenhuma entidade nova; 4 campos novos, 2 em Cad_Lista_Legal_Item (Numero_Ex e Descricao_Item), 1 em Cad_Produto_Servico_Dados_Produto (ID_Lista_Legal_Item_Ex) e 1 em Mov_Autopecas_Importacao_Item (ID_Lista_Legal_Item), os dois últimos referências opcionais; 2 valores novos no domínio aberto tipo_lista_legal; a identidade de Cad_Lista_Legal_Item passou a incluir NCM, NBS, registro na Anvisa e Numero_Ex (correção minha, Q237-1); de 14434 para 14438 campos, de 3701 para 3703 referências, de 3967 para 3969 chaves estrangeiras, de 4058 para 4060 índices e de 12175 para 12179 comentários; as 1242 entidades e as 1508 tabelas ficam como estavam, e as chaves estrangeiras que esperam a onda de destino passam de 86 para 87: a nova é Cad_Produto_Servico_Dados_Produto.ID_Lista_Legal_Item_Ex, opcional, da onda 0, que espera Cad_Lista_Legal_Item, da onda 3) e, antes dela, depois da consolidação da revisão 50 (documento 234: a Q231-2, o desenho do emitente contribuinte exclusivo do IBS/CBS sem IE, da NA01-20 e das regras 3BA02, do DFeReferenciado na devolução e do fim da denegação do emitente, D-N604; nenhuma entidade nova; 3 campos novos, um em Cad_Filial_Perfil_Fiscal (Contribuinte_Exclusivo_Ibs_Cbs), um em Cad_Participante_Inscricao (Situacao_Habilitacao_Icms) e um em Mov_Nota_Fiscal_Saida (Indicador_Emitente_Exclusivo_Ibs_Cbs), nenhum de referência; de 14431 para 14434 campos e de 12169 para 12175 comentários; as 1242 entidades, as 1508 tabelas, as 3701 referências, as 3967 chaves estrangeiras, os 4058 índices e as 86 chaves estrangeiras que esperam a onda de destino ficam como estavam) e, antes dela, depois da consolidação da revisão 49 (documento 233: a D-N600, com as Q226-1 a Q226-5 do documento 226 e a Q229-1, mais o documento 232 revisão 2 com as Q232-1 a Q232-11 lidas como Sim, D-N603; 2 entidades novas, Mov_Escrituracao_Arquivo_Validacao (registro 1950 da EFD-Contribuições; Contabilidade & Fiscal, onda 3) e Mov_Dfe_Evento_Pagamento (detalhe de pagamento do ECONF; Fase 0, onda 0), ambas sem vigência; 1 domínio novo em Cad_Classe_Sistema (descricao_estoque_abertura_cbs); 33 campos novos, 20 nas entidades novas e 13 em 6 existentes (3 em Mov_Estoque_Abertura_Cbs_Item, 4 em Mov_Nota_Fiscal_Saida_Pagamento, 2 em Mov_Nota_Fiscal_Entrada_Item, 2 em Cad_Produto_Servico_Dados_Produto, 1 em Cad_Dfe_Evento_Tipo e 1 em Mov_Apuracao_Tributo_Item); 10 referências novas; de 1240 para 1242 entidades, de 14398 para 14431 campos, de 3691 para 3701 referências, de 1506 para 1508 tabelas, de 3957 para 3967 chaves estrangeiras, de 4048 para 4058 índices e de 12137 para 12169 comentários; as chaves estrangeiras que esperam a onda de destino seguem em 86) e, antes dela, depois da consolidação da revisão 48 (documento 231: o documento 230, regras de validação da NT 2020.005, com as Q230-1 a Q230-5 lidas como Sim e os ajustes das normas novas, D-N599; sem entidade, campo, referência nem tabela nova: 6 campos em 4 entidades mudaram, a identidade de Cad_Dfe_Parametro_Regra passou a ser (ID_Modelo_Documento, Codigo_Regra, Ambiente, ID_Estado opcional) e as colunas do modelo e da UF subiram da tabela de versão para a do mestre, Cad_Dfe_Evento_Combinacao.Resultado ganhou rejeitado_se_nao_cancelado, Tipo_Declaracao ganhou dire e Numero_Adicao ficou opcional; as contagens seguem 1240 entidades, 14398 campos, 3691 referências, 1506 tabelas, 3957 chaves estrangeiras, 4048 índices e 12137 comentários) e, antes dela, depois da consolidação da revisão 47 (documento 229: o desenho do documento 227 como Alberto o aprovou em 16/11/2026, Q227-1 a Q227-5; 1 entidade nova, Mov_Nfse_Via_Passagem (a passagem em praça de pedágio da NFS-e Via, do lado do adquirente; sem vigência, movimento), em Contabilidade & Fiscal e na onda 3; 3 domínios novos em Cad_Classe_Sistema (categoria_veiculo_via, modalidade_passagem_via e modalidade_pagamento_via); 33 campos novos, 21 na entidade nova e 12 em 4 entidades existentes (3 em Mov_Dfe_Distribuicao, 1 em Mov_Dfe_Evento, 2 em Mov_Nota_Fiscal_Saida_Item e 6 em Mov_Apuracao_Tributo_Item); 9 referências novas (7 na entidade nova, ID_Procuracao em Mov_Dfe_Distribuicao e ID_Motivo_Desoneracao_St em Mov_Apuracao_Tributo_Item); de 1239 para 1240 entidades, de 14365 para 14398 campos, de 3682 para 3691 referências, de 1505 para 1506 tabelas, de 3948 para 3957 chaves estrangeiras, de 4039 para 4048 índices e de 12105 para 12137 comentários; as chaves estrangeiras que esperam a onda de destino passam de 85 para 86: a nova é Mov_Dfe_Distribuicao.ID_Procuracao, opcional, da onda 0, que espera Cad_Procuracao, da onda 2) e, antes dela, depois da consolidação da revisão 46 (documento 225: a aplicação das 21 respostas do contador, Q188-6, desenhada no documento 224, e das Q224-1 a Q224-3; nenhuma entidade nova e nenhuma referência nova; 1 campo novo, Eh_Imposto_Devido em Cad_Ecf_Tabela_Dinamica_Linha, que é de Contabilidade & Fiscal e fica na onda 3; 2 campos que passam de obrigatório a opcional, Chave_Acesso em Mov_Nota_Fiscal_Entrada e em Mov_Nota_Fiscal_Saida; 22 outros campos com texto novo; de 14364 para 14365 campos e de 12104 para 12105 comentários; tabelas, chaves estrangeiras e índices ficam em 1505, 3948 e 4039, e as chaves estrangeiras que esperam a onda de destino seguem em 85) e, antes dela, depois da consolidação da revisão 45 (documento 223: o desenho em campos do documento 222, de tudo o que Alberto aprovou em 16/11/2026 e ainda não tinha campos, isto é, as Q188-7 e Q188-8 e as Q220-1, Q220-5 e Q221-1 a Q221-13; 10 entidades novas: 8 em Contabilidade & Fiscal, na onda 3 (7 mestres, com vigência: Cad_Icms_Monofasico_Aliquota, Cad_Combustivel_Mistura_Obrigatoria, Cad_Fcp_Aliquota_Uf, Cad_Gtin_Prefixo_Gs1, Cad_Veiculo_Tipo_Especie, Cad_Regime_Especial_Padrao_Numero_Processo e Cad_Obrigacao_Guarda_Arquivo; e 1 sem vigência, Mov_Escrituracao_Retencao_Fiscalizacao) e 2 tabelas filhas do item da nota, de origem do combustível, na onda 4 (Mov_Nota_Fiscal_Saida_Item_Origem_Combustivel, em CRM & Vendas, e Mov_Nota_Fiscal_Entrada_Item_Origem_Combustivel, em Compras); 13 entidades existentes alteradas (9 em campos e 4 só em texto ou em domínio), com saldo zero de campos; 1 domínio novo em Cad_Classe_Sistema, bandeira_cartao_dfe; 103 campos e 19 referências novos (20 nas entidades novas e 1 em Cad_NBS.ID_NBS_Pai, menos 2 que saíram dos itens da nota); de 1488 para 1505 tabelas (as 10 entidades e as versões das 7 mestres novas), de 3922 para 3948 chaves estrangeiras, de 4013 para 4039 índices e de 12011 para 12104 comentários; as chaves estrangeiras que esperam a onda de destino ficam em 85, sem mudança) e, antes dela, depois da consolidação da revisão 44 (documento 219: o documento 218, o Bloco 1 de combustíveis e usina, isto é, o livro de movimentação de combustíveis do posto (registros 1300 a 1370) e o C171 por tanque, e a produção diária da usina (1390 e 1391), com 9 entidades novas, todas em Contabilidade & Fiscal: 8 na onda 3 (3 mestres, com vigência: Cad_Lmc_Tanque, Cad_Lmc_Bomba e Cad_Lmc_Bico; e 5 sem vigência: Cad_Lmc_Bomba_Lacre, Mov_Lmc_Tanque_Dia, Mov_Lmc_Bomba_Intervencao, Mov_Lmc_Bico_Leitura e Mov_Usina_Producao_Dia) e 1 na onda 4 (Mov_Nota_Fiscal_Entrada_Item_Tanque, o C171, que depende do item da nota de entrada); nenhuma entidade existente alterada e 2 valores novos em modulo_fiscal_opcional; 107 campos e 18 referências novos; de 1476 para 1488 tabelas (as 9 entidades e as versões das 3 mestres novas), de 3901 para 3922 chaves estrangeiras, de 3992 para 4013 índices e de 11913 para 12011 comentários; as chaves estrangeiras que esperam a onda de destino passam de 84 para 85: a nova é Cad_Lmc_Tanque.ID_Local_Estoque, opcional, que espera Cad_Local_Estoque, da onda 4) e, antes dela, depois da consolidação da revisão 43 (documento 217: os documentos 215 e 216; o 215, a substituição tributária de autopeças e as variações por UF (Protocolo ICMS 41/2008), com 7 entidades novas (6 mestres, com vigência, na onda 3: Cad_Icms_St_Acordo_Regra, Cad_Icms_St_Uf_Mva, Cad_Icms_St_Uf_Base_Criterio, Cad_Icms_St_Uf_Recolhimento, Cad_Icms_St_Uf_Nao_Aplicacao e Cad_Icms_St_Lista_Item; e um movimento, Mov_Icms_St_Base_Calculo_Item, na onda 4), 6 campos novos (3 em Cad_Autopecas_Perfil e 3 em Cad_Filial_Regime_Icms), 4 domínios novos e 6 valores novos em tipo_regime_icms; o 216, o Imposto Seletivo de bebidas, fumígenos, minerais e prognósticos, com 7 entidades novas, todas em Contabilidade & Fiscal e na onda 3 (3 mestres, com vigência: Cad_Is_Produto_Ficha, Cad_Is_Valor_Referencia_Regra e Cad_Is_Pequeno_Produtor_Faixa; e 4 movimentos: Mov_Is_Pequeno_Produtor_Volume, Mov_Is_Produto_Apuracao, Mov_Is_Gas_Natural_Declaracao e Mov_Prognostico_Receita_Periodo), 7 campos novos em Cad_NCM_Imposto_Seletivo (onda 0) e 5 domínios novos; 259 campos e 59 referências novos; de 1453 para 1476 tabelas (as 14 entidades e as versões das 9 mestres novas), de 3833 para 3901 chaves estrangeiras, de 3924 para 3992 índices e de 11668 para 11913 comentários; nenhuma chave estrangeira nova espera a onda de destino, e continuam 84) e, antes dela, depois da consolidação da revisão 42 (documento 214: os documentos 210 e 207; o 210, a dedução de material, equipamento e gênero alimentício na base das retenções (IN RFB 2.110 e 1.234), com 4 entidades novas (Cad_Gestao_Contrato_Material, com vigência, em Gestão de Contratos e na onda 5, e, em Contabilidade & Fiscal e na onda 3, Mov_Nota_Material_Discriminado e Mov_Retencao_Inss_Base_Apuracao, movimentos, e Cad_Inss_Base_Piso_Percentual, com vigência), 3 campos novos (2 em Cad_Gestao_Contrato e 1 em Mov_Titulo_Retencao) e uma descrição mudada; o 207, a alíquota de IPI de 31/12/2025 das posições 8702 a 8704 por ficha de veículo, com 1 entidade nova (Mov_Aliquota_Ipi_Veiculo, movimento, na onda 3), 1 valor novo de enumeração e uma descrição mudada em Mov_Credito_Automotivo_Apuracao_Ncm; 94 campos e 18 referências novos; de 1446 para 1453 tabelas (as 5 entidades e as versões das duas mestres novas), de 3813 para 3833 chaves estrangeiras, de 3904 para 3924 índices e de 11579 para 11668 comentários; as chaves estrangeiras que esperam a onda de destino passam de 81 para 84: as novas são Mov_Nota_Material_Discriminado.ID_Nota_Fiscal_Entrada e ID_Nota_Fiscal_Saida (esperam as notas fiscais, da onda 4) e Mov_Nota_Material_Discriminado.ID_Contrato_Material (espera Cad_Gestao_Contrato_Material, da onda 5)) e, antes dela, depois da consolidação da revisão 41 (documento 213: o documento 212, o desenho do B7, marketplace e plataformas digitais, com a responsabilidade da plataforma pelo IBS e pela CBS e o vínculo plataforma-fornecedor; 3 entidades novas, todas em Contabilidade & Fiscal e na onda 3 (a única com vigência é mestre: Cad_Participante_Plataforma_Fornecedor; as duas sem vigência são movimentos: Mov_Plataforma_Operacao e Mov_Plataforma_Operacao_Tributo); 6 campos novos em Cad_Empresa_Perfil_Fiscal; 2 valores novos em Cad_Participante_Classe.Classe e uma descrição mudada em Mov_Documento_Fiscal, sem campo; 63 campos e 14 referências novas; de 1442 para 1446 tabelas, de 3798 para 3813 chaves estrangeiras, de 3889 para 3904 índices e de 11519 para 11579 comentários; nenhuma chave estrangeira nova espera a onda de destino, e continuam 81) e, antes dela, depois da consolidação da revisão 40 (documento 211: os documentos 204, tributação do veículo por combustível, potência e art. 149, com o B1 do 205; 206, Programa Mover e Rota 2030; e 209, autopeças por destinação; 25 entidades novas, todas em Contabilidade & Fiscal e na onda 3 (as sete com vigência são mestres: Cad_Veiculo_Versao, Cad_Veiculo_Versao_Sustentavel, Cad_Is_Veiculo_Ajuste, Cad_Mover_Ato_Registro, Cad_Mover_Habilitacao, Cad_Mover_Parametro e Cad_Autopecas_Perfil; as dezoito sem vigência são movimentos); 15 campos novos em 5 entidades existentes (Cad_NCM_Imposto_Seletivo 6, Mov_Nota_Fiscal_Entrada_Item 1, Mov_Nota_Fiscal_Saida_Item 4, Mov_Pedido_Venda_Item 3 e Mov_Nota_Fiscal_Saida_Item_St_Informacao 1; os dois campos do B1 e o ID_Mover_Ato_Registro já nasceram dentro das entidades novas) e 91 referências novas; de 1410 para 1442 tabelas, de 3700 para 3798 chaves estrangeiras, de 3791 para 3889 índices e de 11120 para 11519 comentários; as chaves estrangeiras que esperam a onda de destino passam de 80 para 81: a nova é Mov_Beneficio_Veiculo_Utilizacao.ID_Nota_Fiscal_Saida_Item, da onda 3 para a 4) e, antes dela, depois da consolidação da revisão 39 (documento 208: o documento 202, o desenho do B6, regime automotivo, com o ajuste A1 do documento 205; 8 entidades novas, todas em Contabilidade & Fiscal e na onda 3 (as duas com vigência são mestres: Cad_Habilitacao_Automotiva e Cad_Credito_Automotivo_Parametro; as seis sem vigência são movimentos: Cad_Habilitacao_Automotiva_Produto, Mov_Credito_Automotivo_Apuracao, Mov_Credito_Automotivo_Apuracao_Ncm, Mov_Credito_Automotivo_Debitos_Proprios, Mov_Habilitacao_Automotiva_Compromisso e Mov_Credito_Automotivo_Devolucao); 1 campo novo em 1 entidade existente (Mov_Credito_Fiscal_Aplicacao) e 18 referências novas; de 1400 para 1410 tabelas, de 3680 para 3700 chaves estrangeiras, de 3771 para 3791 índices e de 10993 para 11120 comentários; as chaves estrangeiras que esperam a onda de destino seguem em 80, sem nenhuma nova) e, antes dela, depois da consolidação da revisão 38 (documento 203: os documentos 200, o desenho do B0b-2, e 201, a documentação dos parâmetros; 10 entidades novas: oito em Contabilidade & Fiscal e na onda 3 (as três com vigência são mestres: Cad_Regra_Credito_Tomador, Cad_Parametro_Documentacao e Cad_Parametro_Efeito_Obrigacao; as cinco sem vigência são movimentos: Cad_Arrendamento_Mercantil, Mov_Arrendamento_Parcela, Mov_Antecipacao_Recebivel, Mov_Antecipacao_Recebivel_Item e Mov_Credito_Servico_Regime_Especifico) e duas em Folha & RH e na onda 6 (Mov_Rh_Beneficio_Acordo_Coletivo e Mov_Rh_Beneficio_Credito_Cbs, sem vigência); 5 campos novos em 2 entidades existentes (Mov_Emprestimo e Cad_Serie_Cotacao) e 41 referências novas; de 1387 para 1400 tabelas, de 3636 para 3680 chaves estrangeiras, de 3727 para 3771 índices e de 10816 para 10993 comentários; as chaves estrangeiras que esperam a onda de destino passam de 79 para 80: a nova é Cad_Arrendamento_Mercantil.ID_Contrato, opcional, para Cad_Gestao_Contrato, da onda 5) e, antes dela, depois da consolidação da revisão 37 (documento 199: o documento 198, o desenho do B4, e o documento 160; 11 entidades novas, todas em Contabilidade & Fiscal e na onda 3 (as quatro com vigência são mestres: Cad_Participante_Regime_Base, Cad_Componente_Base_Regime, Cad_Regime_Aliquota_Soma e Cad_Coeficiente_Rateio_Plano_Saude; as sete sem vigência são movimentos: Mov_Regime_Especifico_Afericao, Mov_Regime_Especifico_Saldo_Dedutivel, Mov_Regime_Especifico_Saldo_Utilizacao, Mov_Dere_Individualizacao, Mov_Dere_Individualizacao_Dependente, Mov_Dere_Ativo_Garantidor_Mes e Mov_Dere_Deducao_Documento); 2 campos novos em 2 entidades existentes e 39 referências novas; de 1372 para 1387 tabelas, de 3593 para 3636 chaves estrangeiras, de 3684 para 3727 índices e de 10669 para 10816 comentários; as chaves estrangeiras que esperam a onda de destino seguem em 79) e, antes dela, depois da consolidação da revisão 36 (documento 197: o documento 159 aprovado, o documento 196 e a D-N523; 6 entidades novas, a primeira na Fase 0 e na onda 0 (Cad_Is_Hipotese_Base, as hipóteses do Imposto Seletivo por NCM), duas em Jurídico e na onda 2 (Mov_Processo_Consulta_Tributaria e Mov_Processo_Uniformizacao, sem vigência) e três em Contabilidade & Fiscal e na onda 3 (Cad_Instituto_Beneficio_Ordem, Cad_Parametro_Legal_Ibs_Cbs e Cad_Programa_Conformidade_Beneficio); as quatro com vigência são mestres; 14 campos novos em 4 entidades existentes e 20 referências novas; de 1362 para 1372 tabelas, de 3569 para 3593 chaves estrangeiras, de 3660 para 3684 índices e de 10587 para 10669 comentários; as chaves estrangeiras que esperam a onda de destino seguem em 79) e, antes dela, depois da consolidação da revisão 35 (documento 195: os documentos 185 e 187, 189 a 192, as respostas às Q188-3 a Q188-5 e as datas do Confia e do REIDI; 3 entidades novas, 1 na Fase 0 e na onda 0 (Cad_Participante_Situacao_Cnpj_Motivo, o motivo estruturado da suspensão do CNPJ, que não é mestre) e 2 em Contabilidade & Fiscal e na onda 3 (Mov_Ecf_Periodo, o registro 0000 da ECF, e Mov_Ciencia_Indicio_Infracao, a ciência do indício de infração), nenhuma mestre; 7 campos novos em 4 entidades existentes e 8 referências novas; de 1359 para 1362 tabelas, de 3561 para 3569 chaves estrangeiras, de 3652 para 3660 índices e de 10561 para 10587 comentários; as chaves estrangeiras que esperam a onda de destino seguem em 79) e, antes dela, depois da consolidação da revisão 34 (documento 186: o B3, compras governamentais e Zona Franca de Manaus e áreas de livre comércio, documento 158; a transação de cartão, documento 177; o núcleo da ECD, documento 183; a moeda funcional, as subcontas e o razão auxiliar, a mudança do plano, o histórico padrão, o relacionamento e o bloco K, documento 184; e a carga de cClass da NFGás; 28 entidades novas, todas em Contabilidade & Fiscal, 27 na onda 3 e **1 na onda 4** (Mov_Zfm_Alc_Internamento, que exige a nota de saída), 7 delas mestres na onda 3 (Cad_Regra_Compra_Governamental, Cad_Area_Incentivada, Cad_Zfm_Alc_Regra, Cad_Subconta_Contabil, Cad_Historico_Padrao, Cad_Participante_Relacionamento e Cad_Conta_Consolidada_Mapa) e 21 de movimento; 21 campos novos em 14 entidades existentes alteradas e 95 referências novas; de 1324 para 1359 tabelas, de 3459 para 3561 chaves estrangeiras, de 3547 para 3652 índices e de 10268 para 10561 comentários; as chaves estrangeiras que esperam a onda de destino passam de 75 para 79, com Mov_Lancamento.ID_Historico_Padrao e Mov_Titulo_Baixa.ID_Transacao_Cartao esperando a onda 3 e os dois campos de item de nota de entrada de Mov_Credito_Presumido_Zfm e Mov_Zfm_Alc_Importacao_Suspensao esperando a onda 4) e, antes dela, da revisão 33 e da revisão 32 (documento 178: as tabelas do validador da EFD-ICMS/IPI, documento 172; as lacunas G15 a G19 da EFD-ICMS/IPI, documento 175; e o confronto com o FAQ da Receita, documento 176; 32 entidades novas, todas em Contabilidade & Fiscal, 6 delas mestres na onda 3 (Cad_Icms_Beneficio_Ajuste_Codigo, Cad_Icms_Informacao_Adicional_Codigo, Cad_Efd_Codigo_Estadual, Cad_Iss_Df_Valor_Uniprofissional, Cad_Efd_Giaf_Campo e Cad_Efd_1601_Regra_Uf) e 26 de movimento; 43 campos novos em 22 entidades existentes alteradas e 99 referências novas; de 1286 para 1324 tabelas, de 3353 para 3458 chaves estrangeiras, de 3441 para 3546 índices e de 9965 para 10266 comentários; as chaves estrangeiras que esperam a onda de destino passam de 74 para 75). A revisão 33 (documento 182: o bônus de adimplência da CSLL ligado à baixa do título e ao desconto para a ECF, documentos 180 e 181; nenhuma entidade nova; 2 campos novos em `Mov_Bonus_Adimplencia_Csll`, que passam a 12.406 campos no total, e 1 chave estrangeira nova para `Mov_Titulo_Baixa`: de 3458 para 3459 chaves estrangeiras, de 3546 para 3547 índices e de 10266 para 10268 comentários; a mesma onda e a mesma contagem de entidades) mudou só os totais das tabelas abaixo. A revisão 31 (documento 174: o B0a, documento 157: fato gerador, ajuste da operação, acréscimos do art. 27, locação, transição de 2026, entrega do arquivo e cadastro da filial; o B5, documento 150: gorjeta, cooperativa, locação por temporada e agência de turismo; os combustíveis, documento 170, e os programas de apoio, documento 173; 27 entidades novas, 8 em Motores Transversais e na onda 0 (o catálogo e a alíquota dos combustíveis e os programas de apoio, todas mestres) e 19 na Contabilidade & Fiscal e na onda 3 (3 delas mestres: Cad_Locacao_Temporada_Regra, Cad_Participante_Modelo_Intermediacao e Cad_Participante_Autorizacao_Anp); 62 campos novos em 28 entidades existentes (33 alteradas em campo, valor ou texto de campo, mais 2 só em texto de descrição) e 110 referências novas; um campo removido (Mov_Estoque_Abertura_Cbs_Estorno.Valor_Acrescimos); de 1248 para 1286 tabelas, de 3232 para 3353 chaves estrangeiras, de 3313 para 3441 índices e de 9561 para 9965 comentários; as chaves estrangeiras que esperam a onda de destino passam de 70 para 74). A revisão 30 (documento 169: os arts. 5º, 57 e 12 da LC 214, documento 156; o BP-e modelo 63, documento 164; as lacunas G1 a G14 da EFD-ICMS/IPI, documento 168; e dois campos em Cad_Cclasstrib, documento 161; 28 entidades novas, todas em Contabilidade & Fiscal, 18 na onda 3 e **10 na onda 4** (BP-e, complementos de ST, CIAP por documento, item da operação equiparada e alienação do uso pessoal, que exigem a nota de saída ou de entrada), 2 delas mestres (Cad_Bloco_K_Exigencia_Registro e Cad_Utilidade_Classificacao_Efd); 102 campos novos em 30 entidades existentes (37 alteradas ao todo) e 106 referências novas; de 1218 para 1248 tabelas, de 3126 para 3232 chaves estrangeiras, de 3204 para 3313 índices e de 9162 para 9561 comentários; as chaves estrangeiras que esperam a onda de destino passam de 69 para 70). A revisão 29 (documento 166: o catálogo central de parâmetros por obrigação, documento 155; o selo de conformidade, os programas, o devedor contumaz e o bônus de adimplência da CSLL, documento 140; o ajuste de critério da ECF, o ajuste do IBS e da CBS na devolução do adiantamento e o evento do Simples na NF-e, documentos 152, 153 e 163; e a entrada de NFGas e NF3e, documento 165; 25 entidades novas, todas em Contabilidade & Fiscal, 10 na onda 3 e **15 na onda 4** (NFGas e NF3e, que exigem a nota de entrada), 2 delas mestres (Cad_Obrigacao_Parametro_Definicao e Cad_Obrigacao_Parametro_Valor); 23 campos novos em 9 entidades existentes e 67 referências novas; de 1191 para 1218 tabelas, de 3057 para 3126 chaves estrangeiras, de 3133 para 3204 índices e de 8883 para 9162 comentários; as chaves estrangeiras que esperam a onda de destino passam de 66 para 69). A revisão 28 (documento 154: o mapa da atividade de presunção, documentos 127 e 152, e o adiantamento de clientes, documento 153; 4 entidades novas, todas em Contabilidade & Fiscal e na onda 3, 1 delas mestre (Cad_Adiantamento_Regra_Tributacao); 4 campos novos em 4 entidades existentes e 12 referências novas; de 1186 para 1191 tabelas, de 3044 para 3057 chaves estrangeiras, de 3119 para 3133 índices e de 8838 para 8883 comentários; as chaves estrangeiras que esperam a onda de destino seguiam em 66). A revisão 27 (documento 151: o TEF da SAF, documentos 146, 147 e 149, e a hotelaria e o Motor de Regras, documento 148; 5 entidades novas, todas em Contabilidade & Fiscal e na onda 3, 3 delas mestres; 4 campos novos em 4 entidades existentes e 17 referências novas; de 1178 para 1186 tabelas, de 3024 para 3044 chaves estrangeiras, de 3099 para 3119 índices e de 8762 para 8838 comentários; as chaves estrangeiras que esperam a onda de destino seguem em 66). A revisão 26 (documento 145: B1 completo, documentos 142 a 144, e B2, documento 116; 54 entidades novas, todas em Contabilidade & Fiscal, 53 na onda 3 e **Mov_Locacao_Pagamento na onda 5**, porque exige Cad_Gestao_Contrato; 14 campos novos em 5 entidades existentes, 108 referências novas, 15 domínios novos e 6 entidades mestres novas; de 1118 para 1178 tabelas, de 2910 para 3024 chaves estrangeiras, de 2985 para 3099 índices e de 8179 para 8762 comentários; as chaves estrangeiras que esperam a onda de destino passam de 63 para 66). A revisão 25 (documento 133) tinha levado o dicionário de 925 para 932 entidades e de 1111 para 1118 tabelas, com Mov_Remessa_Bancaria_Item_Exterior na onda 3 e não na 1), antes dela a revisão 23 (documento 117), que **não mudou nenhum número** (2 valores de enumeração e textos de 6 campos, sem entidade, campo ou referência nova), antes dela a revisão 22 (documento 113: 2 entidades novas, as duas em Contas a Pagar/Receber (onda 1: Cad_Tipo_Baixa, mestre com vigência, e Cad_Tipo_Baixa_Bloco), 8 entidades existentes alteradas, 25 campos novos, 6 referências novas e 1 domínio novo; de 1105 para 1108 tabelas, de 2864 para 2871 chaves estrangeiras, de 2935 para 2943 índices e de 8029 para 8054 comentários; nenhuma entidade mudou de onda e as 63 chaves estrangeiras que esperam a onda de destino são as mesmas), antes dela da revisão 21 (documento 108: 5 entidades novas, 4 em Contabilidade & Fiscal (onda 3: naturezas da operação cambial, classificação do Y520 por pagamento, Y520 consolidado e mapa de sugestão da natureza) e 1 em Contas a Pagar/Receber (onda 1: reavaliação cambial do título), 8 entidades existentes alteradas, 95 campos novos; de 1099 para 1105 tabelas, de 2838 para 2864 chaves estrangeiras, de 2908 para 2935 índices e de 7936 para 8029 comentários), antes dela da revisão 20 (documento 97: nenhuma entidade nova nem campo novo; tipo do lançamento contábil em três valores e regra do lote em Mov_Lancamento e Mov_Lote_Lancamento, e o sufixo Com_Sinal em dois campos da ECF; só mudam 2 comentários de coluna, de 7934 para 7936), antes dela da revisão 19 (documentos 90 e 95: 8 entidades novas, 6 em Contabilidade & Fiscal (onda 3: lista legal por NCM e NBS, depreciação da CBS, crédito presumido por categoria, repasse da agência de turismo, auto de infração e regra de operação equiparada) e 2 em Folha & RH (onda 6: ocorrências do retorno do eSocial), 13 entidades existentes alteradas, 5 domínios novos e 1 que saiu, e 1 entidade mestre a mais: 184 agora; nenhuma entidade mudou de onda e as 62 chaves estrangeiras que esperam a onda de destino são as mesmas), antes dela da revisão 18 (documentos 91 e 92: plano referencial da ECF por segmento, forma de tributação e finalidade; nenhuma entidade nova, 3 campos novos em Cad_Ecf_Tabela_Dinamica, 1 que saiu de Cad_Plano_Referencial e 3 novos em Cad_Empresa_Perfil_Fiscal, todos na onda 3, mais 2 domínios novos; nenhuma entidade mudou de onda e as 62 chaves estrangeiras que esperam a onda de destino são as mesmas), antes dela da revisão 17 (documentos 84 a 88 e 89: 8 entidades novas, todas em Contabilidade & Fiscal e na onda 3 (DES-IF, leiaute e tabelas dinâmicas da ECF, importação da ECF por linha e por campo), 1 que saiu (Cad_Lalur_Tabela_Dinamica), 25 existentes alteradas, 6 domínios novos e 3 entidades mestres a mais: 183 agora; nenhuma entidade mudou de onda e as 62 chaves estrangeiras que esperam a onda de destino são as mesmas), antes dela da revisão 16 (documentos 80 e 82: 5 campos novos na DES-IF, em Cad_Desif_Instituicao e Mov_Desif_Declaracao, na onda 3, sem chave estrangeira, entidade nem domínio novos), antes dela da revisão 15 (documento 78: 1 campo e 1 chave estrangeira novos em Cad_Rh_Funcao, na onda 6, sem entidade nova nem mudança de onda) e, antes dela, das revisões 12, 13 e 14 (documentos 74, 75 e 76: 12 entidades novas, 9 na Folha & RH (onda 6: 2 da revisão 12 e 7 da 13) e 3 em Contabilidade & Fiscal (onda 3, revisão 14), 5 domínios novos e 2 entidades mestres novas, uma em cada uma dessas duas ondas: 180 mestres agora) e, antes delas, da revisão 11 (documento 72: calendário único da transição tributária, com 1 entidade nova no lugar de 3, 15 entidades existentes alteradas e 2 domínios novos; as seções 2.2 e 3 e a tabela 3.1 foram regeradas do modelo, porque estavam sem as entidades e chaves das revisões 9 e 10) e, antes dela, da revisão 10 (documento 69: respostas do pacote de importação de 14/10/2026, com 7 entidades novas, 6 campos novos em entidades existentes e 1 domínio novo) e antes dela depois da revisão 9 (documento 67: Regulamento da CBS e PUC, com 9 entidades novas, 15 campos novos em entidades existentes e 5 domínios novos) e da revisão 8 (documento 65: correção do controle de uso dos créditos de PIS/Cofins pelo texto oficial da LC 214, sem entidade nova, com 4 campos e 1 chave estrangeira novos); a revisão 7 levou o dicionário de 857 para 874 entidades (documentos 59, 60 e 61: dono único da escrituração, entrada de NFCom e NFAg e uso dos créditos de PIS/Cofins contra a CBS; a revisão 6, de 846 para 857, trouxe a NF-e ABI, documento 62; a revisão 5, de 837 para 846, tinha aplicado os documentos 48 a 50 e 53 a 57). Não altera o dicionário. Documento de controle da equipe.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

O dicionário vira 1614 tabelas físicas (1326 entidades; as 288 entidades mestres viram duas tabelas cada, identidade e versão; contagem da revisão 73, medida pelo programa de auditoria e confirmada pelo DDL gerado), e, pelo DDL gerado da **revisão 73** (gerador do documento 287; D-N775, D-N786 e D-N790), 4270 chaves estrangeiras, 4672 índices e 13508 comentários de coluna. O banco inicial é o **SQL Server** (decisão de Alberto, 04/10/2026), e o sistema terá uma camada de integração com o banco, para que uma troca de SGBD fique restrita a ela; por isso o DDL é gerado por **dialeto**: T-SQL para SQL Server (o primeiro, pasta sqlserver) e PostgreSQL 16 (pasta postgresql, que serve de prova de que a estrutura não depende de um único banco). O DDL foi dividido em oito ondas. A divisão obedece uma regra só: nenhuma chave estrangeira obrigatória aponta para uma onda posterior. A ordem é a **técnica** (o que pode existir antes do quê). A ordem de **negócio** (o que a Mlegate precisa primeiro) e os prazos legais são decisão sua; a seção 6 mostra os dois lado a lado. A seção 5 trata da camada de integração com o banco.

## 2. Ondas

| Onda | Conteúdo | Entidades | Mestres | Tabelas físicas | Campos | Chaves estrangeiras na onda |
|---|---|---|---|---|---|---|
| 0 | Fundação (Fase 0) | 201 | 70 | 271 | 2.161 | 479 |
| 1 | Financeiro base (Contas a Pagar/Receber e Tesouraria) | 52 | 10 | 62 | 795 | 166 |
| 2 | Jurídico | 46 | 7 | 53 | 529 | 166 |
| 3 | Contabilidade & Fiscal | 680 | 165 | 845 | 8.532 | 2033 |
| 4 | Suprimentos e Comercial (Planejamento, Compras, Estoque, CRM & Vendas) | 130 | 2 | 132 | 1.608 | 510 |
| 5 | Produção, Expedição e Gestão de Contratos | 60 | 7 | 67 | 559 | 212 |
| 6 | Folha & RH | 156 | 27 | 183 | 1.497 | 412 |
| 7 | Portal do Cliente | 1 | 0 | 1 | 8 | 2 |
| | **Total** | **1326** | **288** | **1614** | **15.689** | **3981** |

"Chaves estrangeiras na onda" conta as que ficam criadas quando a onda termina, incluindo as que apontam para ondas anteriores.

### 2.1. Dependências entre módulos

Além dos Motores Transversais (que todos usam), as dependências obrigatórias entre módulos, contadas pelas chaves estrangeiras obrigatórias, são: Tesouraria, de Contabilidade & Fiscal e Contas a Pagar/Receber; Contabilidade & Fiscal, de CRM & Vendas, Compras, Contas a Pagar/Receber, Estoque, Gestão de Contratos, Jurídico e Tesouraria; Folha & RH, de Jurídico; Jurídico, de Contabilidade & Fiscal e Contas a Pagar/Receber; Compras, de Contabilidade & Fiscal; CRM & Vendas, de Contabilidade & Fiscal e Estoque; Produção, de CRM & Vendas; Expedição, de CRM & Vendas e Compras; Gestão de Contratos, de Produção. Os Motores Transversais, por sua vez, têm campos obrigatórios que apontam para Folha & RH (5), Gestão de Contratos (1), Contabilidade & Fiscal (2) e outros módulos, e é isso que obriga a mover entidades da Fase 0 para onda posterior (seção 2.2).

### 2.2. Entidades que ficam em onda posterior à do seu módulo

81 entidades têm referência obrigatória a um módulo de onda posterior e por isso são criadas junto com ele: 8 da Fase 0 (Motores Transversais), 71 de Contabilidade & Fiscal (notas fiscais, CIAP, inventário, locação e, desde a revisão 29, a entrada de NFGas e NF3e, que dependem da nota de entrada, de Compras, Estoque, CRM & Vendas e Gestão de Contratos; desde a revisão 30, o BP-e, os complementos de ST e o CIAP por documento, que dependem da nota de saída ou de entrada; e, desde a revisão 34, o controle do internamento da Zona Franca de Manaus e das áreas de livre comércio, Mov_Zfm_Alc_Internamento, que depende da nota de saída; e, desde a revisão 43, a memória de cálculo da ST de autopeças por item, Mov_Icms_St_Base_Calculo_Item, que depende do item da nota de saída; e, desde a revisão 44, o armazenamento do combustível recebido por tanque, Mov_Nota_Fiscal_Entrada_Item_Tanque (registro C171), que depende do item da nota de entrada) e 2 de outros módulos (Tesouraria e Jurídico). A revisão 26 corrigiu o quadro: Mov_Remessa_Bancaria_Item_Exterior, que a revisão 25 já tinha posto na onda 3, não constava dele. As 27 entidades da revisão 31 não entram neste quadro: as 8 de combustíveis ficam na onda 0 e as 19 da Contabilidade & Fiscal ficam na onda 3, junto com o seu módulo. As 10 da revisão 45 também não entram neste quadro: as 8 de Contabilidade & Fiscal ficam na onda 3, junto com o módulo, e as duas tabelas filhas do item da nota (origem do combustível), em CRM & Vendas e em Compras, ficam na onda 4, junto com o item; nenhuma tem referência obrigatória a um módulo posterior. As 9 da revisão 44 também não entram neste quadro, salvo a Mov_Nota_Fiscal_Entrada_Item_Tanque, que entra e fica na onda 4: as outras 8 (o livro de movimentação do posto e a produção da usina, documento 218) ficam na onda 3, em Contabilidade & Fiscal; as chaves delas apontam para entidades de ondas anteriores ou da própria onda 3, com uma exceção opcional, Cad_Lmc_Tanque.ID_Local_Estoque (Cad_Local_Estoque, da onda 4), que espera a onda de destino e entra na seção 3.1. As 14 da revisão 43 também não entram neste quadro, salvo a Mov_Icms_St_Base_Calculo_Item, que entra e fica na onda 4: as 6 mestres da ST de autopeças (documento 215) e as 7 do Imposto Seletivo (documento 216) ficam na onda 3, em Contabilidade & Fiscal; as chaves delas apontam para entidades de ondas anteriores ou da própria onda 3, e nenhuma chave nova espera a onda de destino (as opcionais da Mov_Icms_St_Base_Calculo_Item para a onda 3 já estão na onda 4). As 5 da revisão 42 também não entram neste quadro: as 4 do documento 210 (3 em Contabilidade & Fiscal, na onda 3, e Cad_Gestao_Contrato_Material, em Gestão de Contratos, na onda 5) e a 1 do documento 207 (onda 3); as chaves delas apontam para entidades de ondas anteriores ou da própria onda, com 3 exceções opcionais, que esperam a onda de destino e estão na seção 3.1 (as notas fiscais de entrada e de saída, da onda 4, e Cad_Gestao_Contrato_Material, da onda 5, em Mov_Nota_Material_Discriminado). As 3 da revisão 41 também não entram neste quadro: todas ficam na onda 3, em Contabilidade & Fiscal, e as chaves delas apontam para entidades de ondas anteriores ou da própria onda 3 (nenhuma chave nova espera a onda de destino). As 25 da revisão 40 também não entram neste quadro: todas ficam na onda 3, em Contabilidade & Fiscal, e as chaves delas apontam para entidades de ondas anteriores ou da própria onda 3 (a exceção é a chave opcional Mov_Beneficio_Veiculo_Utilizacao.ID_Nota_Fiscal_Saida_Item, para a onda 4, que entra na tabela da seção 3.1). As 8 da revisão 39 também não entram neste quadro: todas ficam na onda 3, em Contabilidade & Fiscal, e as chaves delas apontam para entidades de ondas anteriores ou da própria onda 3. As 10 da revisão 38 também não entram neste quadro: oito ficam na onda 3, em Contabilidade & Fiscal, e duas na onda 6, em Folha & RH, cada uma com o seu módulo; as chaves delas apontam para entidades de ondas anteriores ou da própria onda (a exceção é a chave opcional Cad_Arrendamento_Mercantil.ID_Contrato, para Cad_Gestao_Contrato, da onda 5, criada com o ALTER TABLE da onda 5; ver a seção 3.1). As 11 da revisão 37 também não entram neste quadro: todas ficam na onda 3, em Contabilidade & Fiscal, e as chaves delas apontam para entidades de ondas anteriores ou da própria onda 3. As 6 da revisão 36 também não entram neste quadro: Cad_Is_Hipotese_Base fica na onda 0, Mov_Processo_Consulta_Tributaria e Mov_Processo_Uniformizacao, na onda 2, e Cad_Instituto_Beneficio_Ordem, Cad_Parametro_Legal_Ibs_Cbs e Cad_Programa_Conformidade_Beneficio, na onda 3, cada uma com o seu módulo. As 3 da revisão 35 também não entram neste quadro: Cad_Participante_Situacao_Cnpj_Motivo fica na onda 0, e Mov_Ecf_Periodo e Mov_Ciencia_Indicio_Infracao, na onda 3, junto com o seu módulo. Das 28 da revisão 34, 27 ficam na onda 3, junto com o seu módulo, e a que aparece abaixo vai para a onda 4:

| Entidade | Onda física | Motivo |
|---|---|---|
| Cad_Dfe_Emitente_Configuracao | 2 | obrigatória para Cad_Certificado_Digital |
| Cad_Distribuicao_Lucro_Parametro | 3 | obrigatória para Cad_Calendario_Transicao |
| Cad_Gestao_Contrato_Imovel | 5 | obrigatória para Cad_Gestao_Contrato |
| Cad_Modelo_Documento_Fiscal_Codigo | 3 | obrigatória para Cad_Obrigacao_Acessoria |
| Cad_Obra | 5 | obrigatória para Cad_Gestao_Contrato |
| Cad_Participante_Historico_Cargo | 6 | obrigatória para Cad_Rh_Cargo, Cad_Vinculo_Emprego |
| Cad_Participante_Historico_Departamento | 6 | obrigatória para Cad_Vinculo_Emprego |
| Cad_Participante_Historico_Filial | 6 | obrigatória para Cad_Vinculo_Emprego |
| Cad_Participante_Historico_Salario | 6 | obrigatória para Cad_Vinculo_Emprego |
| Mov_Bem_Usado_Aquisicao | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Bem_Usado_Venda | 4 | obrigatória para Mov_Bem_Usado_Aquisicao, Mov_Nota_Fiscal_Saida_Item |
| Mov_Bpe | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Bpe_Componente | 4 | obrigatória para Mov_Bpe |
| Mov_Bpe_Viagem | 4 | obrigatória para Mov_Bpe |
| Mov_Ciap_Apropriacao | 4 | obrigatória para Mov_Ciap_Bem |
| Mov_Ciap_Apropriacao_Outro_Periodo | 4 | obrigatória para Mov_Ciap_Apropriacao |
| Mov_Ciap_Bem | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Ciap_Bem_Item | 4 | obrigatória para Mov_Ciap_Bem |
| Mov_Ciap_Movimentacao | 4 | obrigatória para Mov_Ciap_Bem |
| Mov_Ciap_Movimentacao_Documento | 4 | obrigatória para Mov_Ciap_Movimentacao |
| Mov_Dfe_Produto_Perigoso | 3 | obrigatória para Mov_Mdfe_Documento |
| Mov_Estoque_Abertura_Cbs_Estorno | 4 | obrigatória para Mov_Devolucao_Compra_Item |
| Mov_Icms_St_Base_Calculo_Item | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Icms_St_Complemento_Devolucao_Saida | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Icms_St_Complemento_Entrada | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Icms_St_Complemento_Saida | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Icms_St_Complemento_Saida_Entrada | 4 | obrigatória para Mov_Icms_St_Complemento_Saida |
| Mov_Icms_St_Ressarcimento | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item, Mov_Nota_Fiscal_Saida_Item |
| Mov_Inventario_Item_Complemento_St | 4 | obrigatória para Mov_Inventario_Item |
| Mov_Inventario_Item_Tributacao | 4 | obrigatória para Mov_Inventario_Item |
| Mov_Locacao_Faturamento | 5 | obrigatória para Cad_Gestao_Contrato |
| Mov_Locacao_Pagamento | 5 | obrigatória para Cad_Gestao_Contrato |
| Mov_Locacao_Repasse | 5 | obrigatória para Cad_Gestao_Contrato |
| Mov_Nf3e_Entrada | 4 | obrigatória para Mov_Nota_Fiscal_Entrada |
| Mov_Nf3e_Entrada_Grandeza_Contratada | 4 | obrigatória para Mov_Nf3e_Entrada |
| Mov_Nf3e_Entrada_Item | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Nf3e_Entrada_Item_Bandeira | 4 | obrigatória para Mov_Nf3e_Entrada_Item |
| Mov_Nf3e_Entrada_Item_Medicao | 4 | obrigatória para Mov_Nf3e_Entrada_Item, Mov_Nf3e_Entrada_Medidor |
| Mov_Nf3e_Entrada_Item_Tarifa | 4 | obrigatória para Mov_Nf3e_Entrada_Item |
| Mov_Nf3e_Entrada_Medidor | 4 | obrigatória para Mov_Nf3e_Entrada |
| Mov_Nf3e_Entrada_Scee_Geradora | 4 | obrigatória para Mov_Nf3e_Entrada |
| Mov_Nf3e_Entrada_Scee_Saldo | 4 | obrigatória para Mov_Nf3e_Entrada |
| Mov_Nfag_Entrada | 4 | obrigatória para Mov_Nota_Fiscal_Entrada |
| Mov_Nfag_Entrada_Item | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Nfag_Entrada_Item_Medicao | 4 | obrigatória para Mov_Nfag_Entrada_Item |
| Mov_Nfag_Entrada_Medidor | 4 | obrigatória para Mov_Nfag_Entrada |
| Mov_Nfcom | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nfcom_Entrada | 4 | obrigatória para Mov_Nota_Fiscal_Entrada |
| Mov_Nfcom_Entrada_Item | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Nfcom_Fatura | 4 | obrigatória para Mov_Nfcom |
| Mov_Nfcom_Item | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Nfcom_Item_Processo | 4 | obrigatória para Mov_Nfcom_Item |
| Mov_Nfcom_Item_Processo_Numero | 4 | obrigatória para Mov_Nfcom_Item_Processo |
| Mov_Nfgas_Entrada | 4 | obrigatória para Mov_Nota_Fiscal_Entrada |
| Mov_Nfgas_Entrada_Item | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Nfgas_Entrada_Item_Medicao | 4 | obrigatória para Mov_Nfgas_Entrada_Item, Mov_Nfgas_Entrada_Medidor |
| Mov_Nfgas_Entrada_Item_Tarifa | 4 | obrigatória para Mov_Nfgas_Entrada_Item |
| Mov_Nfgas_Entrada_Medidor | 4 | obrigatória para Mov_Nfgas_Entrada |
| Mov_Nfgas_Entrada_Volume_Contratado | 4 | obrigatória para Mov_Nfgas_Entrada |
| Mov_Nota_Fiscal_Entrada_Fatura | 4 | obrigatória para Mov_Nota_Fiscal_Entrada |
| Mov_Nota_Fiscal_Entrada_Item_Lote | 4 | obrigatória para Cad_Lote_Produto, Mov_Nota_Fiscal_Entrada_Item |
| Mov_Nota_Fiscal_Entrada_Item_Tanque | 4 | obrigatória para Mov_Nota_Fiscal_Entrada_Item |
| Mov_Nota_Fiscal_Entrada_Referenciada | 4 | obrigatória para Mov_Nota_Fiscal_Entrada |
| Mov_Nota_Fiscal_Saida_Autorizado_Xml | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Combustivel_Transporte | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Item_Equiparada | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Nota_Fiscal_Saida_Item_Exportacao | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Nota_Fiscal_Saida_Item_Importacao | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Nota_Fiscal_Saida_Item_Importacao_Adicao | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item_Importacao |
| Mov_Nota_Fiscal_Saida_Item_Lote | 4 | obrigatória para Cad_Lote_Produto, Mov_Nota_Fiscal_Saida_Item |
| Mov_Nota_Fiscal_Saida_Item_St_Informacao | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Nota_Fiscal_Saida_Local | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Pagamento | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Referenciada | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Servico_Nao_Icms | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Terminal_Faturado | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Volume | 4 | obrigatória para Mov_Nota_Fiscal_Saida |
| Mov_Nota_Fiscal_Saida_Volume_Lacre | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Volume |
| Mov_Remessa_Bancaria_Item_Exterior | 3 | obrigatória para Cad_Natureza_Operacao_Cambial |
| Mov_Uso_Consumo_Pessoal_Alienacao | 4 | obrigatória para Mov_Nota_Fiscal_Saida_Item |
| Mov_Zfm_Alc_Internamento | 4 | obrigatória para Mov_Nota_Fiscal_Saida |

O dicionário continua como está (essas entidades pertencem à Fase 0 pelo desenho). A mudança é só de calendário de construção.

## 3. O que cada onda entrega

### Onda 0 — Fundação (Fase 0)

Cadastros, tabelas oficiais, motores de regra, participantes, empresas, filiais, aprovação, auditoria, plano de contas e períodos. Base de tudo. As 30 tabelas com código oficial (CFOP, NCM, municípios e outras) precisam de carga inicial antes de qualquer outra onda usá-las (seção 7).

Entidades por módulo: Motores Transversais (180).

Arquivos: `sqlserver/onda_0_Fundacao.sql` e `postgresql/onda_0_Fundacao.sql`.

### Onda 1 — Financeiro base (Contas a Pagar/Receber e Tesouraria)

Contas a pagar e a receber, títulos, baixas, remessas e retornos bancários, caixa e conciliação. Primeira onda com movimento financeiro.

Entidades por módulo: Contas a Pagar/Receber (16); Tesouraria (12).

Arquivos: `sqlserver/onda_1_Financeiro.sql` e `postgresql/onda_1_Financeiro.sql`.

### Onda 2 — Jurídico

Processos, partes, andamentos, perícias, advogados, prognósticos e suspensões. Folha & RH e Contabilidade dependem dele.

Entidades por módulo: Motores Transversais (1); Jurídico (41).

Arquivos: `sqlserver/onda_2_Juridico.sql` e `postgresql/onda_2_Juridico.sql`.

### Onda 3 — Contabilidade & Fiscal

Apuração de tributos, SPED, Reinf, DCTFWeb, MIT, LALUR e imobiliário. A maior onda em campos e a que concentra as tabelas de classificação fiscal.

Entidades por módulo: Motores Transversais (2); Tesouraria (1); Contabilidade & Fiscal (669); Jurídico (1).

Arquivos: `sqlserver/onda_3_Contabil_Fiscal.sql` e `postgresql/onda_3_Contabil_Fiscal.sql`.

### Onda 4 — Suprimentos e Comercial (Planejamento, Compras, Estoque, CRM & Vendas)

Orçamento, cotação e compras, estoque, pedidos, notas fiscais de entrada e saída, CRM e ordens de serviço.

Entidades por módulo: Planejamento & Orçamento (8); Compras (16); Estoque (20); CRM & Vendas (17); Contabilidade & Fiscal (67).

Arquivos: `sqlserver/onda_4_Suprimentos_Comercial.sql` e `postgresql/onda_4_Suprimentos_Comercial.sql`.

### Onda 5 — Produção, Expedição e Gestão de Contratos

Ordens de produção, expedição, contratos e obras, entregáveis e medições. O contrato de Gestão referencia Produção.

Entidades por módulo: Motores Transversais (1); Produção (35); Expedição (7); Contabilidade & Fiscal (4); Gestão de Contratos (12).

Arquivos: `sqlserver/onda_5_Producao_Expedicao_Contratos.sql` e `postgresql/onda_5_Producao_Expedicao_Contratos.sql`.

### Onda 6 — Folha & RH

Vínculos de emprego, cargos, folha, eventos do eSocial, benefícios, processo trabalhista e igualdade salarial. Inclui as quatro entidades de histórico de participante que a Fase 0 aponta para o vínculo.

Entidades por módulo: Motores Transversais (4); Folha & RH (127).

Arquivos: `sqlserver/onda_6_Folha_RH.sql` e `postgresql/onda_6_Folha_RH.sql`.

### Onda 7 — Portal do Cliente

Chamados do portal do cliente. Depende de Motores Transversais e entra por último.

Entidades por módulo: Portal do Cliente (1).

Arquivos: `sqlserver/onda_7_Portal_Cliente.sql` e `postgresql/onda_7_Portal_Cliente.sql`.

### 3.1. Chaves estrangeiras que esperam a onda de destino

87 chaves estrangeiras são opcionais e apontam para uma onda posterior. O DDL de cada onda não as cria; elas entram no arquivo da onda de destino, no final (comando ALTER TABLE). Até lá, a coluna existe e fica vazia.

| Criada na onda | Entidade | Campo | Aponta para | Onda da origem |
|---|---|---|---|---|
| 2 | Cad_Autoridade_Fiscal_Credencial | ID_Certificado | Cad_Certificado_Digital | 0 |
| 2 | Cad_Autoridade_Fiscal_Credencial | ID_Procuracao | Cad_Procuracao | 0 |
| 2 | Cad_Documento_Retencao | ID_Processo | Cad_Processo | 0 |
| 2 | Cad_Empresa_Responsavel | ID_Ato_Societario | Mov_Ato_Societario | 0 |
| 2 | Cad_Empresa_Responsavel | ID_Procuracao | Cad_Procuracao | 0 |
| 2 | Cad_Empresa_Socio | ID_Ato_Societario | Mov_Ato_Societario | 0 |
| 2 | Mov_Dfe_Distribuicao | ID_Procuracao | Cad_Procuracao | 0 |
| 2 | Mov_Dfe_Transmissao | ID_Certificado | Cad_Certificado_Digital | 0 |
| 3 | Cad_Dfe_Parametro_Regra | ID_Calendario | Cad_Calendario_Transicao | 0 |
| 3 | Cad_Local_Operacao | ID_Cno_Obra | Cad_Cno_Obra | 0 |
| 3 | Cad_Produto_Servico | ID_Cprb_Atividade | Cad_Cprb_Atividade | 0 |
| 3 | Cad_Produto_Servico_Dados_Produto | ID_Lista_Legal_Item_Ex | Cad_Lista_Legal_Item | 0 |
| 3 | Cad_Regra_Vencimento | ID_Obrigacao | Cad_Obrigacao_Acessoria | 0 |
| 3 | Mov_Decisao_Motor | ID_Reducao_Beneficio | Cad_Reducao_Beneficio_Federal | 0 |
| 3 | Mov_Dfe_Evento_Item | ID_Credito_Presumido_Ibs_Cbs | Cad_Credito_Presumido_Ibs_Cbs | 0 |
| 3 | Mov_Dfe_Lacre | ID_Mdfe | Mov_Mdfe | 0 |
| 3 | Mov_Lancamento | ID_Historico_Padrao | Cad_Historico_Padrao | 0 |
| 3 | Mov_Titulo | ID_Natureza_Operacao_Cambial | Cad_Natureza_Operacao_Cambial | 1 |
| 3 | Mov_Titulo_Baixa | ID_Transacao_Cartao | Mov_Transacao_Cartao | 1 |
| 3 | Mov_Distribuicao_Lucro_Pagamento | ID_Retencao | Mov_Titulo_Retencao | 2 |
| 4 | Cad_Ativo_Imobilizado | ID_Item_Nota_Entrada_Origem | Mov_Nota_Fiscal_Entrada_Item | 0 |
| 4 | Cad_Lmc_Tanque | ID_Local_Estoque | Cad_Local_Estoque | 3 |
| 4 | Mov_Apuracao_Ajuste_Criterio | ID_Nota_Fiscal_Saida | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Beneficio_Veiculo_Utilizacao | ID_Nota_Fiscal_Saida_Item | Mov_Nota_Fiscal_Saida_Item | 3 |
| 4 | Mov_Bilhete_Passagem_Consolidado | ID_Nota_Rmd | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Cooperativa_Transferencia_Credito | ID_Nota_Fiscal_Saida | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Credito_Ajuste_Documento | ID_Nota_Ajuste | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Credito_Destino_Item | ID_Nota_Debito_Antecipacao | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Credito_Estoque_Abertura | ID_Fechamento_Estoque | Mov_Estoque_Fechamento_Custo_Medio | 3 |
| 4 | Mov_Credito_Presumido_Zfm | ID_Nota_Fiscal_Entrada_Item | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 4 | Mov_Duimp_Despesa_Rateio | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Duimp_Despesa_Rateio_Item | ID_Nota_Fiscal_Entrada_Item | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 4 | Mov_Empreendimento_Deducao | ID_Nota_Fiscal_Entrada_Item | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 4 | Mov_Estoque_Abertura_Cbs | ID_Fechamento | Mov_Estoque_Fechamento_Custo_Medio | 3 |
| 4 | Mov_Estoque_Abertura_Cbs_Item | ID_Saldo_Estoque_Valor | Mov_Saldo_Estoque_Valor | 3 |
| 4 | Mov_Estoque_Abertura_Cbs_Item | ID_Item_Inventario | Mov_Inventario_Item | 3 |
| 4 | Mov_Locacao_Temporada | ID_Nota_Fiscal_Saida | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Nfse_Aceite | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Agropecuario | ID_Nota | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Agropecuario | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Compra_Governamental | ID_Nota | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Compra_Governamental | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Item_Observacao | ID_Item | Mov_Nota_Fiscal_Saida_Item | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Item_Observacao | ID_Item_Entrada | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Item_Referencia | ID_Item | Mov_Nota_Fiscal_Saida_Item | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Item_Referencia | ID_Item_Entrada | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Retencao_Transporte | ID_Nota | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Retencao_Transporte | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Transporte_Veiculo | ID_Nota | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Nota_Fiscal_Saida_Transporte_Veiculo | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Nota_Material_Discriminado | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Nota_Material_Discriminado | ID_Nota_Fiscal_Saida | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Operacao_Imobiliaria | ID_Pedido_Venda | Mov_Pedido_Venda | 3 |
| 4 | Mov_Operacao_Imobiliaria | ID_Nota_Fiscal_Saida | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Reinf_Aquisicao_Producao | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Reinf_Servico_Previdenciario | ID_Nota_Fiscal_Entrada | Mov_Nota_Fiscal_Entrada | 3 |
| 4 | Mov_Reinf_Servico_Previdenciario | ID_Nota_Fiscal_Saida | Mov_Nota_Fiscal_Saida | 3 |
| 4 | Mov_Uso_Consumo_Pessoal_Item | ID_Item_Nota_Entrada | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 4 | Mov_Zfm_Alc_Importacao_Suspensao | ID_Nota_Fiscal_Entrada_Item | Mov_Nota_Fiscal_Entrada_Item | 3 |
| 5 | Cad_Habilitacao_Regime_Especial | ID_Contrato | Cad_Gestao_Contrato | 0 |
| 5 | Cad_Local_Operacao | ID_Obra | Cad_Obra | 0 |
| 5 | Cad_Processo_Advogado | ID_Contrato_Honorarios | Cad_Gestao_Contrato | 2 |
| 5 | Mov_Processo_Pericia_Profissional | ID_Contrato_Honorarios | Cad_Gestao_Contrato | 2 |
| 5 | Cad_Arrendamento_Mercantil | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Cno_Contratante | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Cno_Obra | ID_Obra | Cad_Obra | 3 |
| 5 | Cad_Cno_Obra | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Empreendimento_Imobiliario | ID_Obra | Cad_Obra | 3 |
| 5 | Cad_Empreendimento_Imobiliario | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Locacao_Opcao | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Nfcom_Assinante | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Participante_Modelo_Intermediacao | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Cad_Ponto_Servico_Utilidade | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Mov_Locacao_Temporada | ID_Contrato | Cad_Gestao_Contrato | 3 |
| 5 | Mov_Mdfe | ID_Expedicao | Mov_Expedicao_Saida | 3 |
| 5 | Mov_Mdfe | ID_Trecho | Mov_Expedicao_Trecho | 3 |
| 5 | Mov_Nota_Material_Discriminado | ID_Contrato_Material | Cad_Gestao_Contrato_Material | 3 |
| 5 | Mov_Nota_Fiscal_Entrada | ID_Contrato | Cad_Gestao_Contrato | 4 |
| 5 | Mov_Nota_Fiscal_Saida | ID_Expedicao | Mov_Expedicao_Saida | 4 |
| 5 | Mov_Nota_Fiscal_Saida_Item | ID_Ordem_Servico_Item | Mov_Ordem_Servico_Item | 4 |
| 6 | Cad_Filial | ID_Categoria_Sindical_Padrao | Cad_Rh_Categoria_Sindical | 0 |
| 6 | Mov_Pre_Cadastro_Conversao | ID_Vaga_Candidato | Mov_Rh_Vaga_Candidato | 0 |
| 6 | Mov_Equipamento_Atribuicao | ID_Vinculo | Cad_Vinculo_Emprego | 2 |
| 6 | Mov_Politica_Uso_Aceite | ID_Vinculo | Cad_Vinculo_Emprego | 2 |
| 6 | Mov_Processo_Pericia | ID_Ambiente_Trabalho | Cad_Rh_Ambiente_Trabalho | 2 |
| 6 | Mov_Dctfweb_Declaracao | ID_Processo_Trabalhista | Mov_Rh_Processo_Trabalhista | 3 |
| 6 | Mov_Simples_Folha_Mensal | ID_Folha_Apuracao | Mov_Rh_Folha_Apuracao | 3 |

## 4. Convenções do DDL

Os dois dialetos saem do mesmo modelo, com as mesmas tabelas, colunas, chaves e índices; muda só o mapa de tipos e a sintaxe. As regras abaixo valem para as oito ondas.

| Item | SQL Server (T-SQL) | PostgreSQL 16 |
|---|---|---|
| Nomes | minúsculas com sublinhado, entre colchetes, no esquema erp; limite de 128 caracteres | minúsculas com sublinhado, no esquema padrão; limite de 63 (nome longo é encurtado com sufixo de hash) |
| identificador | bigint IDENTITY(1,1) NOT NULL PRIMARY KEY | bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY |
| referência | bigint; chave estrangeira no fim do arquivo da onda (ALTER TABLE ... ADD CONSTRAINT) | igual |
| código (n) | varchar(n) | varchar(n) |
| texto (n) | nvarchar(n) até 4.000; acima disso nvarchar(max) | varchar(n) |
| texto sem tamanho | nvarchar(max); em chave única, nvarchar(200) (D-9) | text; em chave única, varchar(200) |
| número | numeric pelo nome do campo: percentual, alíquota e fator numeric(15,8); quantidade e peso numeric(19,6); valor, total, saldo e custo numeric(19,4); número, dias e meses int; demais numeric(19,6) | igual, com integer no lugar de int |
| data, data/hora, hora | date, datetimeoffset(3), time(0) | date, timestamptz, time |
| competência | date com CHECK (DAY(coluna) = 1) | date com CHECK de primeiro dia do mês |
| enumeração | varchar(80) com CHECK (coluna IN (...)) quando os valores são bem formados | igual |
| booleano | bit; default 1 ou 0 | boolean |
| Mestre (identidade e versão) | duas tabelas; identidade com UNIQUE sobre os campos marcados "— identidade"; versão com UNIQUE (id, Vigencia_Inicio), CHECK Vigencia_Fim >= Vigencia_Inicio e índice (id, início, fim) | igual |
| Vigência sem versão | CHECK de fim >= início e índice na primeira chave estrangeira mais a vigência | igual |
| Índices | um índice em toda coluna de chave estrangeira | igual |
| Comentários | sp_addextendedproperty (MS_Description) por coluna, em comentarios.sql, depois da onda 7 | COMMENT ON COLUMN, em comentarios.sql |
| Separador de lote | GO entre blocos (SSMS e sqlcmd) | não se aplica |
| Sem chave estrangeira | as referências genéricas (par tipo + identificador: 61 campos) | igual |

As restrições de unicidade que não estão marcadas "— identidade" no dicionário não foram inventadas. O DDL não cria gatilhos, visões, partições nem permissões; isso é projeto de banco, não de dicionário. Descrições de comentário são truncadas em 250 caracteres.

**Limites do SQL Server verificados no DDL.** Chave única ou índice não aceita nvarchar(max) e tem limite de 1.700 bytes (900 na chave primária agrupada). Quatro chaves únicas do dicionário eram sobre texto sem tamanho (Cad_Imposto.Sigla, Cad_Dado_Sensivel.Entidade e Campo, Cad_Lgpd_Tratamento.Nome e Cad_Politica_Uso_Equipamento.Nome) e foram limitadas a 200 caracteres, nos dois dialetos (decisão D-9). Depois do ajuste, nenhuma chave ou índice passa do limite de bytes, e a maior tabela tem 50 colunas.

## 5. Camada de integração com o banco

Alberto definiu (04/10/2026) que o banco inicial é o SQL Server e que o projeto terá um framework de integração com o banco, de modo que, numa troca de SGBD, a mudança fique restrita ao framework e o restante funcione sem alteração. Abaixo, o que o dicionário já garante e o que a camada precisa assumir.

**O que o dicionário já garante.** Ele é neutro: usa tipos lógicos (identificador, referência, código, texto, número, data, competência, booleano, enumeração) e não cita nenhum SGBD. O DDL é derivado dele por um gerador com um adaptador por dialeto, de modo que um banco novo é um adaptador novo (mapa de tipos, sintaxe de identidade, de comentário e de separador), não uma revisão do dicionário.

**Regras que o dicionário exige e que os bancos não garantem igual.** Ficam na camada de integração, e não no código dos módulos:

| Assunto | Diferença entre bancos | O que a camada assume |
|---|---|---|
| Vigência (294 entidades) | Nenhum dos dois bancos impede, de forma portável, janelas que se sobrepõem para a mesma chave de negócio; só o CHECK de fim >= início e a unicidade de (chave, início) entram no DDL | A camada oferece a operação "vigente na data D" e a de gravar um período novo (encerrar o anterior, validar sobreposição); nenhum módulo escreve essa consulta à mão |
| Referência genérica (61 campos) | Sem chave estrangeira em nenhum banco; o par tipo + identificador não tem integridade declarativa | A camada valida o tipo e a existência do registro de destino na gravação |
| Chave gerada | SQL Server devolve a chave por OUTPUT INSERTED ou SCOPE_IDENTITY; PostgreSQL, por RETURNING | Uma única operação "inserir e devolver o identificador" |
| Unicidade com valores vazios | Em UNIQUE, o SQL Server trata dois vazios como iguais; o PostgreSQL aceita vários | Os campos "— identidade" são obrigatórios no dicionário; qualquer outra unicidade opcional é regra da camada |
| Texto: maiúsculas, acentos e ordenação | A ordenação do SQL Server depende da collation do banco (em geral ignora maiúsculas e acentos); a do PostgreSQL diferencia por padrão | Definir e testar a ordenação por tipo de campo (código x nome); a camada normaliza a comparação |
| Data e hora, fuso | datetimeoffset no SQL Server; timestamptz no PostgreSQL | Gravar sempre em UTC e converter na borda; competência é sempre o primeiro dia do mês |
| Concorrência otimista | rowversion no SQL Server; sem equivalente direto no PostgreSQL | Coluna de controle de versão tratada pela camada |
| Inserir ou atualizar, paginação, funções de data | MERGE e OFFSET/FETCH no SQL Server; ON CONFLICT e LIMIT no PostgreSQL | Operações da camada, sem SQL nativo nos módulos |
| Tamanho de nomes | 128 contra 63 caracteres | O gerador usa o menor limite como alerta; hoje nenhum nome passa de 63 |
| Comentários de coluna | Propriedade estendida contra COMMENT ON | Gerados pelo adaptador a partir da descrição do dicionário |

**Regras de uso para os módulos** (proposta, para decisão em D-12): nenhum SQL fora da camada; nenhuma função nativa de um banco; os módulos enxergam só os tipos lógicos do dicionário; migrações são geradas por dialeto a partir do dicionário e versionadas; e a camada tem uma bateria de testes de contrato que roda contra cada banco suportado, porque é isso que prova a independência prometida. O PostgreSQL já faz esse papel de segundo banco: a mesma estrutura foi executada nele.

**Pilha definida (04/10/2026): back-end em C# e front-end em React.** O React fala só com a API do back-end e nunca com o banco, então não entra na camada de integração; a camada é uma biblioteca C# (.NET) usada pelos módulos do back-end. Tipos lógicos do dicionário e o tipo C# correspondente (proposta):

| Tipo lógico | Tipo em C# |
|---|---|
| identificador, referência | long (chave de referência opcional: long?) |
| código (n), texto, texto (n) | string |
| número (valor, quantidade, percentual) | decimal; inteiro como int |
| data, hora, data/hora | DateOnly, TimeOnly, DateTimeOffset (UTC) |
| competência | tipo próprio Competencia (envolve DateOnly sempre no dia 1) |
| booleano | bool |
| enumeração | enum de C# (valores do dicionário em snake_case, convertidos na camada) ou string validada |
| referência genérica | par (tipo, identificador) validado pela camada |

**Proposta de framework (para decisão em D-12).** (a) Uma biblioteca própria de acesso a dados, fina, com interfaces de repositório e de consulta (incluindo "vigente na data D" e "gravar novo período"), que é a única que os módulos enxergam. (b) Por baixo, o Entity Framework Core com o provedor de cada banco (SQL Server primeiro; Npgsql para PostgreSQL), mais SQL escrito à mão só dentro de adaptadores por dialeto, nos casos de desempenho (por exemplo, fechamento de folha e apuração fiscal). (c) As classes de entidade e o mapeamento são gerados do dicionário, da mesma fonte do DDL, para os dois não divergirem. (d) O DDL gerado do dicionário é a fonte do esquema; as migrações do Entity Framework não são usadas para criar tabelas. Alternativas: Dapper com adaptadores por dialeto (mais controle de SQL, mais código para escrever) ou camada inteiramente própria sobre ADO.NET (máxima independência, maior custo). A recomendação é (a) a (d) porque a independência de banco fica na biblioteca própria, e o Entity Framework Core cuida do que é comum entre os bancos.

## 6. Ordem técnica e ordem de negócio

A ordem das ondas é a mais antiga possível, e não a mais urgente. Os prazos legais já registrados nas pendências são:

| Data | O que é | Onde mexe |
|---|---|---|
| 26/10/2026 | Pacote XSD do eSocial; ajustes de outubro da NT 07/2026 (infoMesmoMtv e outros) | Folha & RH (onda 6) |
| 23/11/2026 | Horas do tempo parcial e jornada 12x36 (NT 07/2026) | Folha & RH (onda 6) |
| 01/12/2026 | Códigos de incidência do Anexo I da NT 07/2026 | Folha & RH (onda 6), Cad_Rh_Codigo_Incidencia |
| 14/12/2026 | Início dos códigos de incidência 23 e seguintes (P-39, a data mais conservadora) | Folha & RH (onda 6) |
| 2027-01 | Campos do eSocial com vigência a partir de 2027-01 (P-28), e a transição tributária IBS/CBS no cadastro de classificação (Cad_Cclasstrib) | Folha & RH (onda 6); Contabilidade & Fiscal (onda 3) |

Na ordem técnica, a Folha & RH, que concentra as datas mais próximas, é a penúltima onda. Isso vem da regra de agrupar por módulo, não de uma dependência real: calculando o fecho das chaves estrangeiras **obrigatórias**, Folha & RH precisa, além da Fase 0, de apenas duas entidades de fora dela, ambas de Jurídico. Contabilidade & Fiscal, depois da revisão 3, precisa de muito mais: as notas fiscais, o título e a baixa, o estoque e o lote, o contrato de gestão, o certificado digital e o processo, porque as entidades fiscais novas apontam para elas (lista abaixo); a revisão 5 tirou a procuração (Jurídico), que deixou de ser obrigatória na configuração do Integra Contador (D-N135), e acrescentou à parte da Fase 0 a autoridade fiscal, as suas credenciais e o driver de DF-e (Mov_Cbs_Solicitacao os exige), que já estão na onda 0; o corte mínimo da Contabilidade & Fiscal deixou de ser pequeno. Por isso existe a alternativa de **corte mínimo**, útil se a prioridade for cumprir os prazos de dezembro:

- Folha & RH: Fase 0 (onda 0) mais Cad_Processo, Mov_Processo_Suspensao, depois a onda 6. As chaves opcionais para os demais módulos esperam (seção 3.1).
- Contabilidade & Fiscal: Fase 0 mais Cad_Certificado_Digital, Cad_Gestao_Contrato, Cad_Local_Estoque, Cad_Lote_Produto, Cad_Processo, Mov_Inventario, Mov_Inventario_Item, Mov_Nota_Fiscal_Entrada, Mov_Nota_Fiscal_Entrada_Item, Mov_Nota_Fiscal_Saida, Mov_Nota_Fiscal_Saida_Item, Mov_Processo_Suspensao, Mov_Titulo, Mov_Titulo_Baixa, depois a onda 3.

Cad_Processo e Mov_Processo_Suspensao fazem parte da onda 2 (Jurídico). O corte mínimo cria só o necessário dessas tabelas e deixa o restante do módulo para depois, o que obriga a separar o arquivo da onda 2 por entidade e a manter duas rotas de implantação. Não está feito; é trabalho a acrescentar se você escolher essa rota.

A escolha entre ordem técnica completa e corte mínimo é a decisão D-2.

## 7. Tabelas oficiais a carregar

69 entidades têm um campo de código marcado como identidade: 30 nos Motores Transversais (entre elas Cad_Classe_Sistema, Cad_Pais, Cad_Estado, Cad_Municipio, Cad_CFOP, Cad_Moeda, Cad_NBS, Cad_CNAE, Cad_Cst, Cad_Cclasstrib, Cad_Cest e Cad_Tabela_Oficial), 36 em Contabilidade & Fiscal (a maioria vinda das tabelas externas do SPED, documento 43), 2 em Folha & RH (Cad_Rh_Verba, Cad_Rh_Codigo_Incidencia e Cad_Rh_Lotacao_Tributaria) e 1 em Jurídico (Cad_Processo, que é o número do processo e não uma tabela oficial). As outras 68 precisam de carga inicial. Revisão 17: a ECF entra em Cad_Obrigacao_Leiaute_Versao (leiaute 12, COD_VER 0012) e traz duas cargas novas, provisórias até o contador validar (D-N320 e D-N321): o leiaute (registros e campos, extraído do manual) e as 78 tabelas dinâmicas (27.842 linhas da planilha de 24/09/2026); as duas entram na onda 3 e foram geradas em 20/10/2026 como arquivos CSV, ainda fora do banco (leiaute: 1 versão, 188 registros e 1.122 campos; tabelas dinâmicas: 18 planos, 12.744 contas de plano, 78 tabelas, 4.475 linhas e 904 relacionamentos da Parte B), com as pendências em arquivos próprios. A carga usa o mecanismo de Cad_Tabela_Oficial e Mov_Carga_Tabela_Oficial (Bloco 2). Revisão 21: a tabela de naturezas da operação cambial da ECF (arquivo da versão 9, 599 códigos e 675 versões, 139 vigentes em 31/12/2026) entra na onda 3, em Cad_Natureza_Operacao_Cambial, e foi inserida no PostgreSQL de teste sem erro; a conferência é do contador. Sem ela, nenhuma tabela que referencia esses códigos recebe dados, mesmo com o DDL no lugar; por isso a carga faz parte da onda de cada módulo e não é um item à parte. Revisão 18 (D-N327): na carga das tabelas dinâmicas, cada aba de plano referencial traz o segmento, a forma de tributação e a finalidade (22 abas, conferidas contra a matriz do documento 91) e o plano sai sem segmento; as duas pendências de plano compartilhado por segmentos diferentes foram resolvidas (Pendencias_Carga passou de 31 para 29 linhas); o pacote foi regerado. Revisão 19 (D-N338 e D-N333): a carga ganhou a vigência própria do plano (Cad_Plano_Referencial, início 2025-01-01 e fim 9999-12-31) e o segmento nas nove abas de linhas M300, M350 e N630 nas variantes A, B e C; o resto é idêntico. Duas cargas novas, provisórias, saem da revisão 19, ambas na onda 3 e na onda 6: a lista legal por NCM e NBS e a depreciação do decreto (cerca de mil e 258 linhas, do texto que Alberto colou; os Anexos I a XV da LC 214 não vieram) e o catálogo de ocorrências do eSocial (só o "já existe" que o manual confirmar).

## 8. Bloqueios externos por módulo

Nenhuma pendência do documento 26 impede criar as tabelas; todas têm tratamento provisório. Elas condicionam a **carga** e a **lógica**:

| Onda | Pendências | Quem resolve |
|---|---|---|
| 3 (Contabilidade & Fiscal) | P-01 a P-06, P-08, P-09 (primeiro XML real da DCTFWeb); P-10 a P-14, P-31, P-32 (contador); P-20 a P-24 (material externo) | Primeiro XML real; contador |
| 6 (Folha & RH) | P-38 a P-42 (NT 07/2026; P-42, regra do horista, aberta); P-41 (migração da unidade de pagamento do salário); P-24 | RH e contador |
| 0 / transversal | P-18 (Integra Contador), P-19 (formato dos diagramas), P-15 a P-17 e P-33 a P-37 (decididas em 01/10/2026, aguardam sua confirmação) | Alberto |
| Equipe | P-29 e P-30 (limpeza e envio dos arquivos ao Projeto) | Equipe |

P-25 a P-27 são limites de escopo assumidos e não bloqueiam nada.

## 9. Decisões para o Alberto

Uma decisão já está tomada (D-1). As demais não alteram o dicionário; D-9 pede só que o dicionário passe a declarar tamanho de texto em quatro campos-chave.

| Código | Decisão | Situação ou recomendação |
|---|---|---|
| D-1 | Banco de dados | **Decidido (04/10/2026): SQL Server**, com uma camada de integração que isole o banco. O DDL é gerado em T-SQL e em PostgreSQL 16 (seção 4) |
| D-2 | Ordem de implementação: técnica completa (ondas 0 a 7) ou corte mínimo para os prazos de dezembro (Fase 0, Folha & RH, mais as duas entidades de Jurídico de que ela depende; Contabilidade & Fiscal e comerciais depois) | Corte mínimo se os prazos da NT 07/2026 valem para a Mlegate; ordem técnica completa caso contrário |
| D-3 | Identificador: bigint sequencial (como no DDL) ou uuid | bigint, por tamanho de índice e legibilidade; uuid só se houver integração com sistemas externos que gerem a chave |
| D-4 | Competência como date com CHECK de primeiro dia do mês, ou como inteiro AAAAMM | date com CHECK |
| D-5 | Precisão numérica: o mapa por nome de campo (seção 4) é heurístico | Aprovar o mapa ou listar as exceções; a lista de campos por tipo sai do gerador |
| D-6 | Alvo alternativo (R-7 do documento 30) | **Resolvido (04/10/2026)**: nenhum campo aponta mais para duas entidades; os onze foram tratados no dicionário (documento 30) |
| D-7 | Partição das grandes tabelas de movimento (notas fiscais, itens de folha, remessa bancária) | Decidir com volume real; não afeta o dicionário |
| D-8 | Ferramenta de migração (versionamento dos arquivos de DDL) | Cada onda é uma migração, e os arquivos já têm a ordem; com C#, DbUp ou Flyway rodam os scripts por dialeto; as migrações do Entity Framework não seriam a fonte do esquema (seção 5) |
| D-9 | Texto sem tamanho em chave única: Cad_Imposto.Sigla, Cad_Dado_Sensivel.Entidade e Campo, Cad_Lgpd_Tratamento.Nome, Cad_Politica_Uso_Equipamento.Nome. O SQL Server não indexa nvarchar(max) | Declarar "texto (n)" nesses cinco campos no dicionário; o DDL já usa 200 caracteres. Mais geral: definir um tamanho padrão para "texto" de nomes e siglas (hoje é nvarchar(max), que não pode ser indexado nem pesquisado com eficiência) |
| D-10 | Linguagem e pilha do sistema | **Decidido (04/10/2026): C# no back-end e React no front-end** |
| D-12 | Framework de integração com o banco em C#, e as regras de uso da seção 5 (nenhum SQL fora da camada, nenhuma função nativa, testes de contrato contra cada banco) | Biblioteca própria sobre o Entity Framework Core com provedores por banco, entidades e mapeamento gerados do dicionário (seção 5, a a d); alternativas: Dapper ou ADO.NET puro |
| D-11 | Nvarchar ou varchar para texto no SQL Server: usei nvarchar para "texto" (aceita qualquer alfabeto, inclusive nomes de participantes estrangeiros) e varchar para "código" | Manter; custa o dobro de espaço em texto longo |

## 10. Como foi verificado

**Revisão 73 (documento 291; D-N790): o DDL foi regerado e executado de novo.** O PostgreSQL 16 executou os oito arquivos de onda e o de comentários numa instância nova **sem erro**: **1.614 tabelas, 4.270 chaves estrangeiras, 4.672 índices, 2.278 CHECK, 575 chaves únicas e 13.508 comentários**. **Nenhuma tabela nova:** `Cad_Certificado_Digital_Uso` (onda 2, Jurídico) ganhou 3 colunas (`id_empresa_representada`, `id_procuracao` e `papel`), 2 chaves estrangeiras (`Cad_Empresa` e `Cad_Procuracao`) e 1 CHECK. O dicionário mede **1.326 entidades, 15.692 campos, 3.983 chaves estrangeiras de campo e 288 mestres**. O T-SQL foi gerado e **não foi executado no SQL Server**.

**Revisão 72 (documento 290; D-N786): o DDL foi regerado com o gerador do documento 287 e executado de novo.** O PostgreSQL 16 executou os oito arquivos de onda e o de comentários numa instância nova **sem erro**: **1.614 tabelas, 4.268 chaves estrangeiras, 4.670 índices, 2.277 CHECK, 575 chaves únicas e 13.505 comentários**; as tabelas por onda são as da tabela da seção 2. O T-SQL foi gerado e **não foi executado no SQL Server**. Os 13 textos em chave única passaram a `texto (200)` no dicionário (Q287-1), de modo que dicionário e DDL dizem a mesma coisa.

**Revisão 71 (documento 287; D-N775): o gerador foi reconstruído e o DDL regerado.** O PostgreSQL 16 executou os oito arquivos de onda e o de comentários numa instância nova **sem erro**: **1.593 tabelas, 15.727 colunas, 4.210 chaves estrangeiras, 4.602 índices, 566 chaves únicas, 2.234 CHECK e 13.276 comentários**; as tabelas por onda são as da tabela da seção 2. O T-SQL (23.681 comandos) passou na verificação de sintaxe, **sem execução no SQL Server**; maior chave única, 1.200 bytes; maior tabela, 134 colunas (`Mov_Nota_Fiscal_Saida_Item`). Campos de texto sem tamanho em chave única (D-9): **13**, limitados a 200 (a Q287-1 propõe declarar o tamanho no dicionário). **O texto abaixo, de revisões anteriores, fica como histórico.**

O gerador lê o modelo extraído do dicionário e escreve, por dialeto, os oito arquivos de onda e o de comentários. **PostgreSQL 16:** os arquivos foram executados em ordem numa instância nova, sem erro: 1566 tabelas, 4123 chaves estrangeiras, 4211 índices (explícitos) e 12851 comentários. **SQL Server:** o ambiente desta sessão não tem uma instância do SQL Server; os 22.752 comandos do T-SQL (18.595 na revisão 32, 18.599 na 33, mais 535 na revisão 34, mais 45 na revisão 35, mais 140 na revisão 36 mais 248 na revisão 37, mais 278 na revisão 38, mais 177 na revisão 39, mais 627 na revisão 40, mais 94 na revisão 41, mais 136 na revisão 42, mais 404 na revisão 43, mais 152 na revisão 44, mais 162 na revisão 45, mais 1 na revisão 46, mais 51 na revisão 47, nenhum na revisão 48, mais 54 na revisão 49 (2 tabelas, 10 chaves estrangeiras, 10 índices e 32 comentários) mais 6 na revisão 50 (6 comentários) mais 8 na revisão 51 (2 chaves estrangeiras, 2 índices e 4 comentários) mais 1 na revisão 52 (1 comentário) mais 9 na revisão 53 (9 comentários) mais 19 na revisão 54 (1 tabela, 3 chaves estrangeiras, 4 índices e 11 comentários) mais 108 na revisão 55 (9 tabelas, 18 chaves estrangeiras, 18 índices e 63 comentários) mais 443 na revisão 56 (21 tabelas, 48 chaves estrangeiras, 48 índices e 326 comentários) e mais 92 na revisão 57 (4 tabelas, 17 chaves estrangeiras, 17 índices e 54 comentários) e mais 9 na revisão 58 (2 tabelas, 1 chave estrangeira, 1 índice e 5 comentários) e mais 17 na revisão 59 (2 tabelas, 3 chaves estrangeiras, 3 índices e 9 comentários) e mais 156 na revisão 60 (9 tabelas, 27 chaves estrangeiras, 27 índices e 93 comentários) e mais 72 na revisão 61 (3 tabelas, 14 chaves estrangeiras, 14 índices e 41 comentários) e mais 102 na revisão 62 (6 tabelas, 21 chaves estrangeiras, 19 índices e 56 comentários) e mais 7 na revisão 63 (1 tabela, 2 chaves estrangeiras e 4 comentários; nenhum nas revisões 64 e 65): 17 tabelas, 26 chaves estrangeiras, 26 índices e 93 comentários na 45, 1 comentário na 46, e 1 tabela, 9 chaves estrangeiras, 9 índices e 32 comentários na 47) foram lidos por um analisador de sintaxe T-SQL (sqlglot) sem erro, e o limite de largura de chaves e de índices foi verificado por programa (seção 4). Isso **não** equivale a executar. A primeira execução do DDL num SQL Server deve ser feita pela equipe, onda por onda, antes de qualquer outro trabalho sobre ele; como a estrutura é a mesma que já rodou no PostgreSQL, o risco está em sintaxe e em limites do T-SQL, não na ordem das ondas. O teste cobre sintaxe, ordem e consistência das referências, não volume nem desempenho; o dicionário não define unicidades além das marcadas "— identidade", então o banco ainda aceita duplicidades que a camada de integração deverá impedir.

Alertas do gerador: 8 (campos de texto sem tamanho em chave única, limitados a 200 pelo gerador, decisão D-9; o texto anterior deste documento dizia cinco e o gerador acusa oito: um novo na revisão 38, Cad_Parametro_Efeito_Obrigacao.Quando_Valor, e um novo na revisão 44, Cad_Lmc_Bomba.Numero_Serie, porque o Guia da EFD não fixa o tamanho do número de série da bomba; declarar texto (n) nos oito é decisão sua). Nenhum nome passa de 63 caracteres, e nenhum campo aponta para duas entidades.

# Origem: documento 32

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Análise de Conformidade com a Legislação Brasileira — Documento 32

*Confronto do dicionário de dados (Fase 0 revisão 50, Folha & RH 20, Contabilidade & Fiscal 21, CRM & Vendas 16, Compras 20, Produção 14, Portal do Cliente 3) com as obrigações fiscais, contábeis, previdenciárias e trabalhistas brasileiras, em 04/10/2026. Não altera o dicionário. Documento de análise para decisão de Alberto.*

Mlegate · Alberto Beyeler · Outubro de 2026

*Atualização de 04/10/2026: as três perguntas da seção 8 foram respondidas por Alberto (Simples Nacional entra no escopo; a emissão será do próprio ERP, em módulo independente; clientes com ICMS, IPI, ICMS-ST e imóveis). O desenho resultante está no documento 33.*

## 1. Resumo

A pergunta foi se o sistema atende SPED, Reinf e eSocial, se falta algo, se atende Lucro Real, Lucro Presumido, Simples Nacional e ME, e como está a emissão de nota pelo sistema nacional (NF-e para produtos, NFS-e Nacional para serviços). A resposta curta é esta.

**O que está forte.** EFD-Reinf (36 entidades, os 23 eventos do leiaute 2.1.2b), eSocial (módulo Folha & RH com 105 entidades, alinhado à NT S-1.3 de julho/2026), DCTFWeb e MIT, extinção da DIRF (coberta por S-1210/S-2501 e R-4010/R-4020), IRPJ/CSLL com LALUR parte A e B, presunção e arbitramento (Lucro Real, Lucro Presumido e Arbitrado), PIS/COFINS cumulativo e não-cumulativo, ECD (plano referencial, Bloco J, signatários, NIRE), identificação da ECF (sócios, Y600, retenções) e toda a camada de IBS/CBS da reforma tributária (cronograma, CST, cClassTrib, DeRE, regime unificado ou híbrido, ZFM, split payment). A tributação **por item de nota** é rica: CST, cClassTrib, NCM, NBS, CEST, GTIN, benefício fiscal (cBenef), código de tributação nacional do serviço (cTribNac) e local de incidência do ISS e do IBS.

**O que falta, em ordem de importância.**

1. **O ciclo de emissão e recepção dos documentos fiscais eletrônicos.** O dicionário guarda muito bem *o que a nota diz* (tributos, itens, chave, protocolo), mas não tem as estruturas de *como a nota nasce e vive*: série e numeração, ambiente, tipo de emissão e contingência, lote e recibo, eventos (cancelamento, carta de correção, inutilização, manifestação do destinatário, eventos do IBS/CBS), XML autorizado, DPS da NFS-e Nacional. A nota tem só dois status (emitida, cancelada). Esse é o ponto mais sensível, porque os prazos de IBS/CBS no documento fiscal já estão correndo (seção 6).
2. **Grupos obrigatórios da NF-e que não aparecem no cabeçalho:** documentos referenciados (devolução, complementar, ajuste), pagamento (detPag), intermediador, informações complementares, importação e exportação, responsável técnico.
3. **SPED Fiscal (EFD ICMS/IPI):** os documentos (Bloco C) e o perfil estão bem cobertos, mas não há apuração periódica do ICMS/IPI (Bloco E), códigos de ajuste e obrigações a recolher, nem CIAP (Bloco G).
4. **Simples Nacional, ME e MEI como regime da própria empresa.** O sistema reconhece o regime do *parceiro* (cliente ou fornecedor optante) e o CSOSN, mas a apuração do DAS, o PGDAS-D, o Fator R, os Anexos I a V e a DEFIS estão **fora de escopo por decisão registrada** (documento 10, seção 7). Não há atributo de porte (ME, EPP, demais). Isso depende de uma resposta sua (seção 8).
5. **Pontos de menor urgência:** escrituração periódica do IBS/CBS (leiaute oficial ainda não fechado), registros consolidados da EFD-Contribuições e de PIS/COFINS sobre o ativo, blocos X, Y e W da ECF, controle de arquivo e recibo das escriturações SPED, subvenções para investimento (Lei 14.789/2023) e DIMOB.

**Uma ressalva de leitura.** O dicionário é um modelo de dados. A *geração* dos arquivos (SPED, Reinf, eSocial) e a *comunicação* com a Receita, as SEFAZ e as prefeituras são camadas de aplicação, que a decisão de projeto manda tratar como framework/plugin (documento 14, seção 21). Por isso a análise separa duas perguntas: o dado necessário existe? E a estrutura que registra o que foi transmitido e o que voltou existe? Para Reinf, eSocial, DCTFWeb e MIT a resposta é sim para as duas. Para NF-e, NFS-e e SPED Fiscal/Contribuições/ECD/ECF, só para a primeira, em graus diferentes.

## 2. Escopo, método e ressalvas

O método foi: (1) levantar a legislação e os cronogramas vigentes em 04/10/2026; (2) pesquisar no modelo normalizado (539 entidades, 4.963 campos) e nos 30 documentos Markdown, entidade por entidade e termo por termo; (3) classificar cada obrigação em Coberto, Parcial, Lacuna, Fora de escopo ou Plugin; (4) priorizar. A ausência de uma lacuna foi **verificada** (busca por nome de campo e por termo nos documentos), não presumida.

Estas classificações significam: **Coberto** — o dado e a estrutura de registro existem. **Parcial** — existe parte; a seção diz o que falta. **Lacuna** — não há estrutura no dicionário. **Fora de escopo** — decisão registrada de não modelar. **Plugin** — a obrigação é comunicação ou geração de arquivo, que a arquitetura entrega ao framework, sem tabelas próprias no núcleo.

Quatro ressalvas. Primeira: este documento não é parecer jurídico nem contábil; as conclusões devem ser confirmadas com a contabilidade e o jurídico da Mlegate. Segunda: parte dos prazos vem de fontes secundárias (portais de notícia e de software house), porque a consulta aos portais oficiais (Portal Nacional da NF-e, SPED, CGSN) não foi possível nesta pesquisa (parte das páginas recusou a leitura automática e as consultas que pediam aprovação de acesso não foram aprovadas a tempo); as datas estão marcadas na seção 6 com o grau de confirmação. Terceira: onde o leiaute oficial (XSD, manual) não foi lido campo a campo, a seção diz "a conferir"; não afirmo que um campo falta sem ter verificado a sua ausência no dicionário. Quarta: as lacunas de segmento (NFC-e, MDF-e, DIMOB e outras) dependem do que a Mlegate e seus clientes operam; marquei como condicionais.

## 3. Matriz — emissão e recepção de documentos fiscais eletrônicos

| Obrigação | Situação | O que o dicionário tem | O que falta |
|---|---|---|---|
| NF-e (modelo 55), dados fiscais do item | Coberto | Mov_Nota_Fiscal_Saida_Item: CFOP, CST, cClassTrib, NCM, CEST, Ex-TIPI, GTIN, NBS, cBenef, SUFRAMA, origem, desconto/frete/seguro/outras; tributos por item em Mov_Apuracao_Tributo_Item (ICMS, ST, DIFAL, FCP, IPI, PIS/COFINS, IBS, CBS, IS) | Conferir campo a campo contra as NTs 2025.002 v1.52, 2026.002, 2026.007, 2026.008 e 2026.010 (valores líquidos de IBS/CBS, crédito presumido, ZFM) |
| NF-e, cabeçalho | Parcial | Chave (44), número, série, modelo, situação, finalidade, natureza da operação, consumidor final, presença, modalidade do frete, protocolo e data/hora de autorização | Tipo de operação (entrada ou saída), documentos referenciados (obrigatório em devolução, complementar e ajuste), pagamento (detPag), intermediador, informações complementares e ao fisco, locais de retirada e entrega, importação (DI/DUIMP, adições), exportação (UF e local de embarque), responsável técnico, autorizados a baixar o XML |
| Ciclo de vida da nota | **Lacuna** | Status {emitida, cancelada} na saída; Cad_Documento_Complemento com tipo {cancelamento, evento_adicional} (só GED) | Estados (digitação, assinada, transmitida, autorizada, rejeitada, denegada), cancelamento com justificativa e protocolo, carta de correção, inutilização de faixa, contingência, eventos do IBS/CBS (ex.: crédito presumido, ator interessado), um registro por evento com sequência, protocolo e XML |
| Série e numeração | **Lacuna** | Número e série no cabeçalho | Cadastro de séries por filial, modelo e ambiente com próximo número; controle de saltos e inutilização |
| Ambiente e tipo de emissão | **Lacuna** | Cad_Certificado_Digital (A1/A3, validade, guarda); Mov_Reinf_Lote tem Ambiente | Ambiente (produção ou homologação), tipo de emissão (normal, contingência SVC/offline), versão do leiaute, CSC e identificador do CSC (NFC-e) |
| XML e DANFE | Parcial | Cad_Documento e Cad_Documento_Vinculo (GED com retenção legal) | Vínculo explícito do XML autorizado e do XML de retorno à nota, com hash e prazo de guarda; geração do DANFE é plugin |
| Recepção de NF-e e CT-e (compras) | Parcial | Mov_Nota_Fiscal_Entrada (chave, protocolo, status, motivo de recusa); decisão de entrada sempre ancorada em XML | Distribuição DF-e por NSU, manifestação do destinatário (ciência, confirmação, desconhecimento, não realizada) e seu evento; campos do CT-e (modal, origem e destino, tomador) para o Bloco D |
| NFS-e Nacional, dados do serviço | Coberto | cTribNac (ID_Servico_Tributacao), NBS, correlação entre códigos municipal e nacional, local da operação e critério (LC 214/2025), município de incidência do ISS e do IBS, empreendimento | Conferir contra o leiaute nacional vigente (Anexo I e XSD): imunidade, suspensão da exigibilidade, retenção do ISSQN e responsável, benefícios municipais, dedução e redução, obra |
| NFS-e Nacional, ciclo de emissão | **Lacuna** | Mesmo cabeçalho da nota; mesma entidade recebe NF-e, CT-e e NFS-e | DPS (identificador, série e número da DPS, distinto do número da NFS-e), emitente (prestador, tomador ou intermediário), ambiente, integração ao ADN, eventos (cancelamento, substituição, manifestação), nota substituída |
| NFC-e (modelo 65) | Lacuna condicional | Modelo previsto na tabela 4.1.1 | CSC, QR Code, contingência offline, pagamento. Só se a Mlegate ou seus clientes vendem a consumidor presencial |
| CT-e e MDF-e emitidos | Lacuna condicional | Expedição tem Tipo_Execucao_Transporte {veículo próprio, transportadora}; frete é tratado como compra (CT-e recebido) | Emissão de MDF-e para transporte próprio interestadual e de CT-e próprio, se aplicável (confirmar com o fiscal) |
| NFCom, BP-e, NF3e e demais DF-e | Fora do núcleo | Cad_Obrigacao_Acessoria é cadastro aberto | NFCom entra no cronograma de 01/10/2026; só afeta a Mlegate se operar telecomunicações |
| Certificado digital | Coberto | Cad_Certificado_Digital e Cad_Certificado_Digital_Uso, com substituto e aviso de vencimento | Nada a acrescentar no núcleo |

**Leitura.** A decisão de projeto é emitir XML por um framework que fala com a Receita, as SEFAZ e as prefeituras (documento 14, seção 8), mas esse framework **não tem hoje nenhuma entidade de apoio**: não há cadastro de integração por autoridade fiscal, nem fila ou log de transmissão para notas. Reinf e eSocial têm lote, evento, retorno e recibo; NF-e e NFS-e não têm. Recomendo um módulo próprio, "DF-e: Emissão e Recepção", espelhando o padrão de Mov_Reinf_Lote, Mov_Reinf_Evento e Mov_Esocial_Evento (seção 7, G-01 a G-05).

## 4. Matriz — SPED e escriturações

| Obrigação | Situação | O que o dicionário tem | O que falta |
|---|---|---|---|
| EFD ICMS/IPI, Registro 0 e perfil | Coberto | Cad_Filial_Perfil_Fiscal (indicador de atividade, perfil EFD, contribuinte ICMS e IPI, regime de apuração do ICMS); inscrições por UF; Cad_Filial_Regime_Icms; participantes e produtos com tipo de item SPED | Conferir o Guia Prático vigente (versão 3.2.3, fonte secundária) |
| EFD ICMS/IPI, Bloco C (documentos) | Coberto | Notas de entrada e saída com tabela 4.1.1, situação do documento, itens e tributos analíticos por CST, CFOP e alíquota | — |
| EFD ICMS/IPI, Bloco D (transporte) | Parcial | CT-e recebido como compra de frete | Campos do CT-e para D100 e D190 (modal, UF e município de origem e destino) |
| EFD ICMS/IPI, Bloco E (apuração) | **Lacuna** | Tributo por item (Mov_Apuracao_Tributo_Item); DIFAL e FCP no item; Cad_Beneficio_Fiscal_Icms | Apuração **periódica** do ICMS, ICMS-ST por UF, DIFAL/FCP e IPI: débitos, créditos, estornos, saldo credor transportado, ajustes com código (tabela 5.1.1) e obrigações a recolher (tabela 5.4) |
| EFD ICMS/IPI, Bloco G (CIAP) | **Lacuna** | Cad_Ativo_Imobilizado e depreciação | Controle do crédito de ICMS sobre o ativo permanente (parcelas, fator de apropriação, saídas tributadas sobre saídas totais) |
| EFD ICMS/IPI, Bloco H (inventário) | Parcial | Mov_Saldo_Estoque_Valor (alimenta H e K), Mov_Inventario, propriedade da mercadoria (próprio ou em poder de terceiros) | Motivo do inventário (H005) e informações de tributação do item inventariado (H020) |
| EFD ICMS/IPI, Bloco K (produção) | Parcial | Ordem de produção, consumo e apontamentos; saldo de estoque | Conferir K200, K220, K230/K235, K250/K255 e a correção de apontamento (K270, K275) contra o módulo de Produção |
| EFD-Contribuições, tabelas e itens | Coberto | Natureza da receita, CST, tipo e base de crédito, retenções (F600 via Mov_Titulo_Retencao) | — |
| EFD-Contribuições, consolidação | Parcial | Apuração por item; crédito fiscal e sua aplicação (Mov_Credito_Fiscal) | Registros consolidados do período (M100, M200, M500, M600), ajustes, e PIS/COFINS sobre depreciação e aquisição de bens (F100, F120, F130). Válida até 31/12/2026 e depois mantida só para controle de créditos (NT 011/2026, fonte secundária) |
| Escrituração digital do IBS/CBS | Parcial | Cad_Obrigacao_Acessoria já prevê ESCRITURACAO_IBS_CBS (vigência 2026); tributo por item; Mov_Credito_Fiscal; DeRE; split payment | Apuração periódica consolidada (débitos, créditos, ajustes, saldo, recolhimento) e o leiaute oficial, que ainda não foi fechado. Fica em monitoramento |
| ECD | Coberto | Plano referencial, Bloco J (J100, J150), I051, I050, signatários, NIRE, mapeamento conta–bloco, lançamentos | Registro de arquivo gerado, recibo e retificação (G-11) |
| ECF, núcleo | Coberto | IRPJ/CSLL, LALUR parte A e B (Mov_Lalur_*), presunção, retenções como antecipação, quadro societário e Y600 | — |
| ECF, blocos X, Y (exceto Y600) e W | Lacuna a conferir | Y600 existe | Informações econômicas e participações no exterior (X), outras informações (Y) e país a país (W), conforme o perfil da empresa. Leiaute 12.1.0 (fonte secundária) |
| Arquivo, recibo e retificação das escriturações | **Lacuna** | Reinf (Mov_Reinf_Lote), DCTFWeb (Mov_Dctfweb_Declaracao) e MIT (Mov_Mit_Apuracao) têm | Estrutura equivalente para EFD ICMS/IPI, EFD-Contribuições, ECD e ECF: período, versão, hash, retificadora, recibo, resultado do validador |

## 5. Matriz — Reinf, DCTFWeb, eSocial, regimes e demais obrigações

| Obrigação | Situação | O que o dicionário tem | Observação |
|---|---|---|---|
| EFD-Reinf | Coberto | 36 entidades: os 23 eventos do leiaute 2.1.2b (séries R-1000, R-2000, R-4000 e R-9000), lote, retorno, ocorrências, fechamento, espetáculos, CPRB, plano de saúde, rendimentos | Alinhado ao XSD v2.1.2 de 23/09/2026 e ao pacote do CNPJ alfanumérico (documento 24) |
| DCTFWeb e MIT | Coberto | 7 entidades de DCTFWeb (declaração, débito, quota, vinculação, DARF) e 5 de MIT; SISTAD; PER/DCOMP | A DCTF mensal foi substituída pela DCTFWeb/MIT |
| DIRF | Encerrada | Substituída por S-1210/S-2501 (eSocial) e R-4010/R-4020/R-4099 (Reinf) | Cobertura ok |
| Lei 15.270/2025 (IRRF de 10% sobre dividendos acima de R$ 50 mil por mês) | Coberto | Mov_Distribuicao_Lucro (inclui regime de transição), R-4010, DARF 1841-01/02 | Documento 20 |
| eSocial | Coberto | Folha & RH com 105 entidades; Mov_Esocial_Evento, retorno, mensagens, cadastro do empregador e estabelecimento; S-1.3 | NT S-1.3 de 07/2026, com datas de 26/10/2026, 23/11/2026, 14/12/2026 e 18/01/2027 (fonte secundária, a conferir no portal) |
| Lucro Real | Coberto | Apuração trimestral ou anual por estimativa; LALUR A e B; compensação de prejuízo por tributo (Valor_Compensacao_Prejuizo); PIS/COFINS não-cumulativo com créditos; ECD e ECF | Lacuna periférica: subvenções para investimento (Lei 14.789/2023) |
| Lucro Presumido | Coberto | Cad_Percentual_Presuncao e acréscimos, vigência por atividade; PIS/COFINS cumulativo; Cad_Empresa_Perfil_Fiscal.Incidencia_Pis_Cofins {cumulativo, não-cumulativo, ambos} | Presumido com ECF e ECD conforme o caso |
| Lucro Arbitrado | Coberto | Mov_Apuracao_Irpj_Csll.Regime_Aplicado {real, presumido, arbitrado} | — |
| Simples Nacional, ME/EPP, MEI como regime **da empresa** | **Fora de escopo** | Regime_Tributario em Cad_Participante {lucro_real, lucro_presumido, simples_nacional, mei}, com vigência; CSOSN em Cad_Cst; Excesso_Sublimite na filial; ZFM; MIT admite "optante_simples" | Sem DAS, PGDAS-D, RBT12, Anexos I a V, Fator R, partilha, sublimite estadual, DEFIS, DASN-SIMEI e porte (ME, EPP). Ver G-13 e G-14 |
| Simples Nacional como **parceiro** (cliente ou fornecedor optante) | Coberto | Regime IBS/CBS unificado ou híbrido; crédito do adquirente limitado ao valor embutido no DAS do fornecedor; semestres de opção | O documento 10 (seção 7) já registra a regra |
| IBS/CBS, ano de teste de 2026 (CBS 0,9% e IBS 0,1%) | Coberto | Cad_Cronograma_Transicao_Tributaria com percentuais por ano | Atualizar quando houver nova regulamentação |
| DIMOB, DMED | Lacuna condicional | Não há registro | DIMOB aplica-se a quem comercializa, loca ou intermedeia imóveis; há módulo imobiliário no dicionário, então vale confirmar |
| Obrigações estaduais e municipais (GIA, DeSTDA, DIME, declarações do ISS) | Plugin | Cad_Obrigacao_Acessoria aberto, sem entidades de dados | Variam por UF e município; cobrir por linha de cadastro e pelo framework |

## 6. Calendário regulatório relevante (outubro/2026 a março/2027)

As datas abaixo vêm da pesquisa em portais públicos; marquei o grau de confirmação. Onde a fonte oficial não pôde ser lida, está dito.

| Data | Marco | Efeito no sistema | Confirmação |
|---|---|---|---|
| 29/09/2026 (já passou) e 26/10/2026 | eSocial NT S-1.3 de 07/2026, etapas de leiaute | Folha & RH (documento 28) | Fonte secundária (Senior) |
| 01/10/2026 | NFS-e (maioria dos municípios) e NFCom: destaque de IBS/CBS no documento | Itens de nota de serviço e DPS | Fonte secundária (Receita adiou o cronograma, DGABC) |
| 01/11/2026 | NFS-e Nacional obrigatória para ME e EPP do Simples Nacional (CGSN 191/2026 moveu de 01/09) | Emissão de NFS-e pelos optantes | **Oficial** (gov.br/Receita) |
| 03/11/2026, 01/12/2026, 14/12/2026 | Etapas das NTs 2026.002, .007, .008 e .010 (NF-e e NFC-e com IBS/CBS) | Cabeçalho e itens da NF-e | Fonte secundária (a conferir no Portal Nacional da NF-e) |
| 15/11/2026 | Eventos da DeRE | Eventos de documento (G-01) | Fonte secundária |
| 01/12/2026 | Plataformas e demais marcos do cronograma | Eventos de documento | Fonte secundária |
| 31/12/2026 | Fim da EFD-Contribuições como escrituração de apuração; permanece para controle de créditos | Consolidação PIS/COFINS | Fonte secundária (reformatributaria.com) |
| 01/01/2027 | Destaque obrigatório para optantes do Simples e importações; PGDAS-D absorve a DEFIS | Simples (se no escopo) | Fonte secundária |
| 18/01/2027 e 01/03/2027 | Última etapa do eSocial S-1.3; vigência de NT 2026.x de NF-e | Folha & RH, NF-e | Fonte secundária |

## 7. Lacunas priorizadas e ação recomendada

Cada lacuna é uma **proposta**: nada disto altera o dicionário sem o seu "consolidar", e as estruturas novas seguem as convenções da Fase 0 (prefixos Cad_ e Mov_, ID_, vigência, enumeração fechada pequena inline, referência genérica quando preciso). A prioridade considera prazo legal e dependência.

| Código | Lacuna | Prioridade | Ação recomendada | Depende de |
|---|---|---|---|---|
| G-01 | Ciclo de vida e eventos de DF-e (cancelamento, CC-e, inutilização, manifestação, eventos IBS/CBS), XML autorizado, lote e recibo | **Alta** (prazos 01/10 a 14/12/2026) | Novo módulo "DF-e": Mov_Documento_Fiscal_Transmissao, Mov_Documento_Fiscal_Evento e vínculo do XML ao GED, no padrão do Reinf e do eSocial | Decisão de escopo (seção 8, pergunta 2) |
| G-02 | Série, numeração, ambiente, tipo de emissão e contingência | **Alta** | Cad_Serie_Documento_Fiscal (filial, modelo, série, ambiente, próximo número, vigência) e campos de ambiente e tipo de emissão na transmissão | G-01 |
| G-03 | Grupos obrigatórios da NF-e ausentes: referenciados, pagamento, intermediador, informações complementares, importação e exportação, responsável técnico | **Alta** | Conferir contra o XSD e criar Mov_Documento_Fiscal_Referenciado, _Pagamento e campos de intermediador e informações adicionais | Leitura do XSD vigente |
| G-04 | NFS-e Nacional: DPS, emitente, ADN, eventos, substituição | **Alta** (01/11/2026 para ME/EPP; municípios já aderidos) | Mov_Nfse_Dps e eventos próprios; conferir o Anexo I do leiaute nacional | G-01 |
| G-05 | Cadastro de integração por autoridade fiscal (SEFAZ, ADN, prefeitura, versão de leiaute, endpoints por ambiente) | Alta | Cad_Integracao_Autoridade_Fiscal, materializando o princípio framework/plugin do documento 14 | G-01 |
| G-06 | Apuração periódica do ICMS, ICMS-ST e IPI (Bloco E), com ajustes (5.1.1) e obrigações a recolher (5.4) | **Alta** se a Mlegate for contribuinte de ICMS ou IPI | Mov_Apuracao_Icms_Periodo e correlatas, alimentadas por Mov_Apuracao_Tributo_Item | Perfil fiscal da Mlegate |
| G-07 | CIAP (Bloco G) | Média | Entidades de controle do crédito de ICMS sobre ativo, ligadas a Cad_Ativo_Imobilizado | G-06 |
| G-08 | Blocos H e K: motivo do inventário, informações de tributação, correção de apontamento | Média | Campos adicionais em Mov_Inventario e conferência de Produção contra K200 a K275 | — |
| G-09 | EFD-Contribuições consolidada e PIS/COFINS sobre o ativo | Média (válida até 31/12/2026) | Decidir se vale o esforço antes do fim da escrituração; manter só o controle de créditos depois | — |
| G-10 | Escrituração periódica do IBS/CBS | Média, **monitorar** | Aguardar o leiaute oficial; reservar Cad_Obrigacao_Acessoria e o nome do módulo | Publicação do leiaute |
| G-11 | Arquivo, recibo e retificação das escriturações SPED (EFD, ECD, ECF); blocos X, Y e W da ECF | Média | Mov_Escrituracao_Arquivo (genérico, com referência ao tipo de obrigação) e conferência do perfil de ECF | — |
| G-12 | Subvenções para investimento (Lei 14.789/2023) e seu efeito no LALUR e na ECF | Média (Lucro Real) | Confirmar aplicabilidade e modelar o crédito fiscal | Contabilidade |
| G-13 | Simples Nacional, ME e MEI como regime da própria empresa (DAS, PGDAS-D, RBT12, Anexos, Fator R, DEFIS, DASN-SIMEI) | Definir | Só modelar se você disser que há empresa optante no escopo | Seção 8, pergunta 1 |
| G-14 | Atributo de porte (ME, EPP, demais) e enquadramento de MEI | Baixa a média | Campo com vigência em Cad_Participante ou entidade própria | G-13 |
| G-15 | DIMOB e DMED | Baixa, condicional | Confirmar se a Mlegate ou seus clientes têm operação imobiliária que obrigue | Contabilidade |
| G-16 | NFC-e, MDF-e e CT-e emitidos | Condicional | Incluir no módulo DF-e só se houver operação de varejo presencial ou transporte próprio interestadual | Seção 8 |

## 8. Perguntas de escopo para Alberto

1. **Simples Nacional, ME e MEI.** A Mlegate, ou algum cliente do ERP multi-empresa, é optante do Simples Nacional, ME, EPP ou MEI? Se sim, o sistema precisa apurar o DAS e gerar o PGDAS-D (G-13), e o porte vira atributo (G-14). Se não, o que está hoje (reconhecer o optante como parceiro) basta.
2. **Quem emite a nota.** A emissão de NF-e e NFS-e será feita pelo próprio ERP (framework próprio falando com a SEFAZ e com o ADN) ou por um provedor externo plugado? A resposta decide se o módulo "DF-e" guarda o ciclo completo (eventos, XML, lote) ou só o retorno do provedor.
3. **Perfil fiscal.** A Mlegate é contribuinte de ICMS e IPI, tem ativo permanente com crédito de ICMS, ou opera imóveis? Isso decide a prioridade de G-06, G-07 e G-15.

## 9. Fontes e como foi verificado

**Dicionário.** Confronto direto contra o modelo normalizado (539 entidades, 4.963 campos) e os documentos 00, 00b, 01 a 15 e 20 a 31: listagem de entidades fiscais, campos de Mov_Nota_Fiscal_Saida, _Saida_Item e _Entrada, Cad_Certificado_Digital, Mov_Reinf_Lote, Mov_Esocial_Evento, Mov_Dctfweb_Declaracao, Mov_Mit_Apuracao, Cad_Filial_Perfil_Fiscal, Cad_Empresa_Perfil_Fiscal, Cad_Participante e Cad_Ativo_Imobilizado; busca por termos (DPS, ADN, inutilização, cancelamento, referenciado, detPag, intermediador, DANFE, tpEmis, CIAP, Bloco K, porte, DIMOB, subvenção, NSU) com o resultado documentado.

**Legislação e cronogramas (pesquisados em 04/10/2026).** Fonte oficial confirmada: Receita Federal, *Simples Nacional: NFS-e Nacional será obrigatória para ME e EPP a partir de 1º de novembro de 2026* (CGSN 191/2026). Fontes secundárias: portais de informação fiscal e contábil e de software house (Senior, Contábeis, Reformatributaria, DGABC, Tecnospeed, IOB e outros), citados na mensagem de entrega. Os portais oficiais do SPED, do Portal Nacional da NF-e e do CGSN não puderam ser consultados (recusa de leitura automática ou falta de aprovação de acesso); as datas e versões de leiaute que dependem deles estão marcadas "fonte secundária" e devem ser conferidas por quem opera a obrigação.

**O que não foi feito.** Não li os XSD e manuais oficiais campo a campo; as lacunas G-03, G-04 e G-08 incluem essa conferência como primeiro passo. Não validei a aplicabilidade das obrigações condicionais ao negócio da Mlegate (G-12, G-15, G-16).

# Origem: documento 94

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Perfis de Cliente Previstos e Fila de Desenho — Documento 94

> **Resposta (27/10/2026):** Q94-5, os oito perfis sem resposta (seção 2.3) **ficam como gancho, para desenhar no futuro** (suas palavras: "fica como gancho para futuramente desenhar"). Nenhum desenho agora; os 33 nomes de ganchos seguem como estão. **Q94-6: "sim"** (lido como a recomendação: o split payment **segue adiado para janeiro de 2028**, a D-N282 **não é reaberta** e só o marketplace avança; o PSP fica previsto, sem desenho). Q94-2 (Duimp: só registra) e Q94-4 (leitura: o campo entra no cadastro) estão no documento 115. Nada foi aplicado ao dicionário.

> **Correção (04/11/2026, revisão 31, documento 157):** o B0a, o B5 e os combustíveis foram desenhados nos documentos 157, 150, 170 e 173 e **entraram no dicionário na revisão 31** (documento 174). A redução de 0,1 ponto da CBS em 2027 e 2028 é do art. 347 da LC 214 (e do art. 585 do Decreto), e os acréscimos do art. 27 têm **22 artigos** do Decreto que remetem a ele, e não "mais de dez".

> **Correção (26/10/2026, documento 115):** o texto original dizia que 78 nomes caem nos oito blocos; o certo é **67** (19 + 16 + 4 + 10 + 8 + 5 + 4 + 1), porque 67 + 11 superados + 33 ganchos = 111. A ordem e as dependências não mudam. O detalhamento da Q94-1 está no documento 115.

> **Segunda correção (26/10/2026, documento 115 v3):** este documento dizia que faltavam o texto do art. 27 e o do art. 274. **Os dois já estavam no decreto que você colou em 13/10/2026** (documento 86, seção 14.1). Faltam só a LC 225/2026, o Decreto 13.133/2026, a confirmação da consolidação com o Decreto 13.075/2026 e os Anexos I a XV da LC 214. Você também respondeu a Q94-1: o B2 é desenhado primeiro, sozinho, e depois o B0a, com os acréscimos do art. 27 (que saem do B1 e vão para o B0a).

*Cruza os 14 perfis que você marcou como "previsto" na Q70-1 (21/10/2026) com as lacunas do Decreto 12.955/2026 que o documento 70 apontou, e propõe uma ordem de desenho. É um relatório e uma proposta: **nada foi alterado no dicionário** e nenhuma entidade nova nasce daqui. Cada bloco só vira desenho (documento próprio, com lista de campos) quando você escolher a ordem. Os nomes de entidade são os que as leituras do documento 70 propuseram; as duplicatas se unem no desenho.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- Você marcou **14 perfis como "previsto"** e **nenhum como "hoje"**: prestador de serviço de pagamento (PSP), marketplace, seguradora, plano de saúde, SAF ou clube, cooperativa, agência de turismo, bar/restaurante/hotel, venda a órgão público, Zona Franca de Manaus ou ALC, montadora, importador, exportador e comercial exportadora. **Oito perfis ficaram sem resposta** (seção 2.3).
- Como o princípio do projeto é não limitar o tipo de cliente, **tudo entra mais cedo ou mais tarde**. O que a resposta decide é a ordem. Como nenhum perfil é "hoje", não há cliente esperando; a ordem é sua.
- Dos nomes de entidade que o Anexo A do documento 70 propôs, **111 ainda não existem no modelo** (as revisões 17 a 19 já criaram 5 dos nomes: lista legal, depreciação, operação equiparada, agência de turismo e auto de infração). Dos 111, **67 caem nos oito blocos dos seus perfis**, **11 foram superados** por decisões que você tomou (por exemplo, a D-N284 decidiu que o ERP só registra o auto de infração, sem calcular multa) ou são nomes de entidade que já existe, e **33 não têm perfil marcado** (ganchos).
- Proponho oito blocos (B0 a B7) e a ordem **B2 e B0, B1, B5, B3, B4, B6, B7** (seção 4). Sete perguntas (seção 5).

## 2. Seus perfis contra as lacunas

### 2.1 Os 14 perfis marcados "previsto"

| Perfil | O que o decreto exige e o dicionário não tem | O que o dicionário já tem | Bloco |
|---|---|---|---|
| Importador | Processo da importação: valor aduaneiro, componentes da base, câmbio, fato gerador, pagamento, crédito só da CBS paga, responsável (transportadora, armazém geral, courier) | Dados da DI e da Duimp por item da nota (`Mov_Nota_Fiscal_Saida_Item_Importacao` e a adição) | B1 |
| Exportador | Comprovação em 180 dias (averbação da DU-E, prorrogação, devolução simbólica, conversão em operação onerosa), suspensão com prazo | Dados de exportação por item da nota (`Mov_Nota_Fiscal_Saida_Item_Exportacao`) | B1 |
| Comercial exportadora | Suspensão e alíquota zero com prazo, vínculo com o fornecedor, acréscimos do art. 27 se a exportação não ocorrer | `Cad_Aliquota.Eh_Suspensao` (D-N277) | B1 |
| Venda a órgão público | Redutor por ano (art. 601) e regra por tipo de ente (arts. 439 a 443); estatal fica fora | `Mov_Nota_Fiscal_Saida_Compra_Governamental` (tipo do ente e redutor por nota) | B3 e B2 |
| Zona Franca de Manaus ou ALC | Importação com suspensão de 48 meses e conversão em isenção, internamento, produtos por regra, transição própria, habilitação Suframa | `Mov_Credito_Presumido_Zfm` (sem saldo nem expiração de cinco anos), tipo de crédito presumido no item | B3 |
| Seguradora | Regime específico de serviços financeiros (arts. 269 a 329): aferição mensal, base negativa compensável, deduções por regime, DeRE por segurado | `Cad_Participante_Regime_Especifico`, `Cad_Cod_Trib_Dere`, `Cad_Redutor_Base_Dere`, mapeamento de contas | B4 |
| Plano de saúde | Arts. 330 a 346: coeficiente de rateio, DeRE com titulares e dependentes, glosa | Os mesmos de B4 e o lado REINF (`Mov_Reinf_Rendimento_Plano_Saude`) | B4 |
| Cooperativa | Transferência de crédito do cooperado e cálculo do limite (arts. 394 e 395) | `Cad_Cooperativa_Associado`, `Mov_Cooperativa_Listagem_Envio` | B5 e B2 |
| SAF ou clube | Apuração mensal por caixa (arts. 421 a 429) | Nada | B5 |
| Agência de turismo | Falta o tipo do serviço da agência (intermediação ou fornecimento direto) | `Mov_Agencia_Turismo_Repasse` (revisão 19, D-N283) | B5 |
| Bar, restaurante e hotel | Exclusão da gorjeta da base, limite de 15% (art. 399, ambíguo); locação por temporada até 90 dias (art. 410) | Nada específico (a locação imobiliária de longo prazo existe) | B5 |
| Montadora | Regime automotivo (arts. 518 a 527): percentual por ano e mês, apuração, uso do crédito pela fração dos débitos próprios, devolução | Nada | B6 |
| Marketplace | Responsabilidade da plataforma e vínculo plataforma-fornecedor (`Cad_Participante_Plataforma_Fornecedor`) | Nada | B7 |
| PSP | Arts. 579 a 581: transações, segregação, recolhimento, tolerância mensal; é um módulo inteiro | Só `Mov_Titulo_Baixa.Canal_Split` | B7 |

### 2.2 O que já foi feito desde o documento 70

Entraram até a revisão 19: a lista legal por NCM e NBS (`Cad_Lista_Legal_Item`, `Cad_Taxa_Depreciacao_Cbs`, D-N269), a idoneidade do documento fiscal (D-N272), o redutor da DeRE por `codTrib` (D-N273, ainda sujeito ao documento 96), a suspensão como marcador na alíquota (D-N277), a nota de entrada com crédito presumido e a categoria (D-N280, D-N281, D-N334), a agência de turismo (D-N283), o auto de infração (D-N284), brindes, doações e retiradas (D-N285 a D-N290) e a parte relacionada pela vinculação existente (D-N288).

**Ainda sem entidade e sem decisão de campos:** qualificação do participante (a D-N268 diz que tem de ser guardada, mas a estrutura não foi confirmada), Comércio Exterior (D-N267 decidiu o módulo completo; o desenho está pendente, com a pergunta da Duimp aberta), e todo o resto dos blocos abaixo.

### 2.3 Os oito perfis sem resposta

Distribuidora de energia, água, gás ou telecomunicações (cashback, arts. 492 a 514); câmbio (regime financeiro); combustíveis (arts. 259 a 268); loteria ou aposta (prognósticos, arts. 347 a 358); ensino superior (ProUni, arts. 516 e 517); Repetro; Reporto (Anexos II e III do decreto, regimes aduaneiros); e PNCT (arts. 551 e 578). **Não decidi nada por eles.** Pelo princípio de não limitar o cliente, eles continuam como ganchos sem desenho; as 33 entidades sem perfil (seção "Ganchos") são deles.

## 3. Os blocos

A contagem de nomes é a do Anexo A do documento 70, **antes** de unir as duplicatas.

### B0. O que vale para qualquer cliente (19 nomes)

Restante da base de cálculo e do fato gerador (**arts. 11, 13 e 57 a 64 do Decreto 12.955**; correção de 04/11/2026, revisão 30: essa é a numeração do **Decreto**, não da LC 214, em que a base de cálculo é o art. 12 e o uso e consumo pessoal é o art. 57; no Decreto, a base está nos arts. 13 e 14 e o uso pessoal nos arts. 62 a 64): `Cad_Regra_Base_Calculo_Cbs`, `Cad_Regra_Fato_Gerador_Cbs`, `Mov_Fornecimento_Antecipacao`; valor de mercado (`Cad_Regra_Valor_Mercado`, `Mov_Valor_Mercado_Apuracao`, `Cad_Valor_Mercado_Locacao_Parametro`); ajuste genérico de operação (`Mov_Cbs_Ajuste_Operacao` e efeito); uso e consumo pessoal; devolução de venda; transição de 2026 (`Mov_Cbs_Transicao_2026_Periodo`) e o campo da redução de 0,1 ponto da alíquota de 2027 e 2028 (**art. 347 da LC 214 e art. 585 do Decreto 12.955**; correção de 04/11/2026, revisão 31: o documento 157 mostrou que a LC não tem art. 585); entrega do XML ao adquirente e evento cadastral da filial; selo de conformidade (LC 225). Mais o **lado de quem toma o serviço financeiro**, que atinge qualquer cliente com empréstimo, leasing de frota ou antecipação de cartão: `Mov_Credito_Servico_Regime_Especifico`, `Cad_Arrendamento_Mercantil`, `Mov_Arrendamento_Parcela`, `Mov_Antecipacao_Recebivel`; e o plano de saúde dos empregados (`Mov_Rh_Beneficio_Credito_Cbs`).

*Depende de:* da LC 225 (selos). O art. 27 (acréscimos) já está no decreto colado e, pela Q115-2, o parâmetro passa a ficar no B0a. *Observação:* é o bloco que o documento 70 recomendou desenhar primeiro.

### B1. Comércio exterior completo (16 nomes)

Importação (`Mov_Importacao`, itens e componentes da base), regras (`Cad_Regra_Comex_Cbs`, `Cad_Regime_Suspensao_Parametro`), suspensão com eventos (`Mov_Suspensao_Cbs` e evento), exportação (`Mov_Declaracao_Exportacao`, `Mov_Exportacao_Comprovacao`, suspensão da exportação), drawback (`Cad_Ato_Concessorio`, itens, vínculo), acréscimos legais (`Cad_Acrescimo_Legal_Cbs`) e remessa internacional. Decidido: **módulo completo** (D-N267) e suspensão **sem habilitação** quando for o caso do art. 196 (D-N277).

*Depende de:* a pergunta da **Duimp** (o ERP gera e transmite ou só registra o que o despachante devolve?) (o art. 27 já está no decreto colado). A qualificação do participante (B2) entra para o responsável na importação.

### B2. Qualificação do participante perante a CBS (4 nomes, que viram uma entidade)

`Cad_Participante_Qualificacao_Cbs`, `Cad_Participante_Enquadramento_Cbs`, `Cad_Participante_Imunidade`, `Cad_Participante_Fundo` são a mesma ideia com nomes diferentes. Proposta já dada no documento 86: **uma entidade com vigência e tipo em domínio aberto**, lida pelo Motor (condomínio, consórcio, SCP, nanoempreendedor, fundo, produtor rural, transportador autônomo, administração pública, entidade de saúde, ICT e outros), mais `Participa_Pnct` no perfil fiscal. Você decidiu que a qualificação **tem de ser guardada** (D-N268), mas não confirmou a estrutura.

*É pré-requisito de* B3 (tipo do ente), B5 (cooperado) e B1 (responsável na importação).

### B3. Compras governamentais e Zona Franca (10 nomes)

`Cad_Redutor_Compra_Governamental`, `Cad_Regra_Compra_Governamental`; ZFM e ALC: `Cad_Regra_Zfm_Alc_Cbs`, `Cad_Zfm_Alc_Produto_Regra`, `Cad_Cronograma_Transicao_Zfm`, `Cad_Area_Incentivada` (e municípios), `Mov_Zfm_Alc_Internamento`, `Mov_Importacao_Suspensao_Zfm_Alc`, `Mov_Habilitacao_Suframa_Ocorrencia`; e o saldo e a expiração de cinco anos do crédito presumido ZFM (hoje `Mov_Credito_Presumido_Zfm` não tem).

*Depende de:* B2 (tipo do ente) e B1 (a importação com suspensão da ZFM usa o processo de importação).

### B4. Regimes específicos financeiro, seguro e saúde (8 nomes)

`Cad_Deducao_Regime_Especifico`, `Cad_Regime_Especifico_Parametro`, `Cad_Regime_Aliquota_Soma`, `Mov_Regime_Especifico_Afericao`, `Mov_Regime_Especifico_Saldo_Dedutivel`, `Mov_Dere_Individualizacao` (e dependente), `Cad_Coeficiente_Rateio_Plano_Saude`. É o lugar onde nasce a **apuração completa da DeRE**, hoje inexistente no dicionário, e onde a proposta do documento 96 (redutor por contas) encaixa.

*Depende de:* aprovação do documento 96, e da definição de segurado, titular e dependente na DeRE. Seguradora e plano de saúde entram juntas.

### B5. Regimes setoriais (5 nomes, mais um campo pendente)

Cooperativa (`Mov_Cooperativa_Transferencia_Credito`, `Mov_Operacao_Cooperativa`), SAF e TEF (`Cad_Regime_Tef_Parametro`, `Mov_Apuracao_Tef` e itens). Sem nome no documento 70: a gorjeta de bar, restaurante e hotel (art. 399, ambíguo entre os §§ 1º e 3º), a locação por temporada de até 90 dias (art. 410) e o **tipo de serviço da agência de turismo** (`Tipo_Servico_Agencia`: intermediação ou fornecimento direto), que faltou na revisão 19. A CBS de 2029 a 2032 foi omitida no art. 425 (SAF): não deve ser inventada.

*Depende de:* B2 (cooperado, tipo de ente do clube).

### B6. Regime automotivo (4 nomes)

`Cad_Credito_Automotivo_Percentual`, `Mov_Credito_Automotivo_Apuracao`, `Mov_Credito_Automotivo_Debitos_Proprios`, `Mov_Credito_Automotivo_Devolucao`. Percentuais por ano e mês de fruição, uso do crédito pela fração dos débitos próprios e devolução com F1, F2 e F3 (arts. 518 a 527).

*Depende de:* B1 (importação) e de habilitação (a habilitação genérica já existe).

### B7. Marketplace e PSP (1 nome, mais o módulo do PSP)

`Cad_Participante_Plataforma_Fornecedor` para o marketplace. O lado do **prestador de pagamento** (arts. 579 a 581) é um módulo inteiro e depende do split payment, que você **adiou para janeiro de 2028** (D-N282). O "previsto" do PSP é justamente o gatilho que a D-N282 pedia ("reabrir com cliente prestador de pagamento"), por isso pergunto na Q94-6, sem reabrir sozinho.

### Superados ou nomes que já existem (11 nomes)

`Cad_Anexo_Beneficio_Ncm` e `Cad_Classificacao_NCM` (existem como `Cad_Lista_Legal_Item` e `Cad_Classificacao_Mercadoria`); `Cad_Cronograma_Transicao_Tributaria` (o nome real é `Cad_Calendario_Transicao`, e o campo da redução de 0,1 ponto está em B0); `Cad_Participante_Relacao` (a D-N288 usa `Cad_Participante_Vinculacao`); e sete nomes de penalidade e procedimento fiscal (`Mov_Auto_Infracao_Exigencia`, `Cad_Penalidade_Cbs`, `Cad_Cbs_Penalidade_Parametro`, `Cad_Regra_Reducao_Multa_Pagamento`, `Mov_Procedimento_Fiscal`, `Mov_Regime_Especial_Fiscalizacao` e a medida), que a D-N284 deixou de fora ao decidir que o ERP só registra.

### Ganchos: 33 nomes sem perfil marcado

Combustíveis (4: `Cad_Combustivel_Cbs`, `Cad_Combustivel_Mistura`, `Mov_Combustivel_Mistura_Apuracao`, `Cad_Participante_Agente_Combustivel`); cashback (4); habilitações detalhadas, que servem a Repetro, Reporto, REIDI e semelhantes (10: `Cad_Habilitacao_Atividade`, `Cad_Habilitacao_Bem_Classificacao`, `Cad_Habilitacao_Bem_Incentivado`, `Cad_Habilitacao_Compromisso`, `Cad_Habilitacao_Imovel`, `Cad_Habilitacao_Produto`, `Mov_Habilitacao_Apuracao_Anual`, `Mov_Habilitacao_Compromisso`, `Mov_Habilitacao_Compromisso_Realizado`, `Mov_Habilitacao_Requisito`); imobiliário e bens usados de pessoa física (5); ProUni, turista estrangeiro, fidelidade, rota aérea regional, consulta tributária, beneficiário de tratado, viajante e lista legal por atividade (10). Ficam como gancho até alguém marcar o perfil.

## 4. Ordem sugerida

| Ordem | Bloco | Por quê |
|---:|---|---|
| 1 | **B2** (qualificação) e **B0** (qualquer cliente) | B2 é pré-requisito de B1, B3 e B5; B0 vale para todos e foi a recomendação do documento 70 |
| 2 | **B1** (comércio exterior) | Três dos seus 14 perfis (importador, exportador, comercial exportadora) e o maior bloco; a D-N267 já decidiu o escopo |
| 3 | **B5** (setoriais) | Quatro perfis (cooperativa, SAF, agência, bar/restaurante/hotel), sem dependência pesada além de B2 |
| 4 | **B3** (governo e ZFM) | Dois perfis; depende de B2 e B1 |
| 5 | **B4** (financeiro, seguro e saúde) | Dois perfis; depende do documento 96 (o art. 274 já está no decreto colado) |
| 6 | **B6** (automotivo) | Um perfil; depende de B1 |
| 7 | **B7** (marketplace e PSP) | O PSP depende do split (adiado para 2028); o marketplace pode vir antes se você quiser |

A ordem é uma sugestão; se você preferir outra, os documentos seguem a sua.

## 5. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q94-1 | Aprova os oito blocos e a ordem da seção 4? Qual desenho eu escrevo primeiro? | B2 e B0 juntos, depois B1 |
| Q94-2 | **Duimp:** o ERP gera e transmite, ou só registra o que o despachante devolve? (aberta desde a D-N267; muda o tamanho de B1) | Só registrar |
| Q94-3 | Confirma a estrutura única `Cad_Participante_Qualificacao_Cbs`, com vigência e tipo em domínio aberto (D-N268 só confirmou a necessidade)? | Sim |
| Q94-4 | Agência de turismo: acrescentar `Tipo_Servico_Agencia` {intermediação, fornecimento direto}, que o decreto exige e a revisão 19 não tem? | Sim, em B5 |
| Q94-5 | ~~Os oito perfis sem resposta (seção 2.3): ficam como gancho sem desenho até você marcá-los, ou quer marcar algum agora?~~ **Respondida em 27/10/2026: gancho, para desenhar no futuro** | Gancho |
| Q94-6 (**respondida em 27/10/2026: sim, split adiado**) | PSP e split: o "previsto" do PSP reabre a D-N282, ou o split segue adiado para 2028 e só o marketplace avança? | Split adiado; marketplace pode avançar |
| Q94-7 | Quais textos da Q70-13 você consegue mandar primeiro? LC 225 e Decreto 13.133 (B0b e ganchos), a confirmação da consolidação com o Decreto 13.075 e os **Anexos I a XV da LC 214** (a carga da lista legal nasce vazia sem eles). O art. 27 e o art. 274 **já estavam no decreto colado e saíram da pergunta** | Anexos da LC 214 |

## 6. Limites

A classificação artigo a artigo é a do documento 70, feita por leituras independentes e **só reconferida em seis achados**. A associação dos nomes de entidade aos blocos é minha (por assunto, não por decisão sua). A contagem de nomes **não** é a de entidades finais: várias descrevem a mesma coisa. O texto do decreto usado é o que você colou, sem as consolidações posteriores (Decreto 13.075/2026) nem o Decreto 13.133/2026. Nada foi conferido nas fontes oficiais.

# Origem: documento 287

*Título original, texto inteiro e sem alteração (os títulos descem um nível). A origem não traz linha de autoria com data.*

## Reconstrução do DDL — Documento 287

*Mlegate · ERP · Dicionário de dados · 04/12/2026*

*Você escolheu «Reconstruir o DDL» no próximo passo. O gerador de DDL e de T-SQL estava perdido desde a revisão 65; este documento diz o que foi reconstruído, como foi verificado e o que precisa da sua decisão. Nada foi alterado no dicionário.*

## 1. Resumo

O gerador foi **reconstruído do zero** (três programas pequenos em Python: leitura do dicionário, modelo físico e escrita por dialeto) e **gerou o DDL da revisão 71 inteira**, nos dois dialetos, nos mesmos oito arquivos de onda e no arquivo de comentários do documento 31. **Aplica as convenções da seção 4 do documento 31** e a mesma regra de divisão em ondas: **nenhuma chave estrangeira obrigatória aponta para uma onda posterior**.

| Verificação | Resultado |
|---|---|
| PostgreSQL 16, instância nova, arquivos em ordem | **0 erros**; 1.593 tabelas, 15.727 colunas, 4.210 chaves estrangeiras, 4.602 índices, 566 chaves únicas de identidade, 2.234 restrições CHECK, 13.276 comentários |
| Contagem contra o dicionário | **Bate exatamente**: 1.593 tabelas (1.308 entidades + 285 mestres); 4.210 chaves estrangeiras = 3.925 do dicionário + 285 que ligam cada versão à sua identidade; 15.727 colunas = 15.442 campos + 285 colunas de identidade repetidas na versão |
| Ondas | **Iguais à tabela do documento 31**: 261, 53, 53, 845, 132, 67, 181 e 1 tabelas físicas (193, 44, 46, 680, 130, 60, 154 e 1 entidades); **81 entidades** ficam em onda posterior à do seu módulo, como no documento |
| SQL Server (T-SQL) | **Não foi executado** (não há instância do SQL Server aqui). Os **23.681 comandos** passaram na verificação de sintaxe do T-SQL, e nenhuma chave única passa do limite de 1.700 bytes (a maior tem 1.200) |
| Nomes | O maior nome de tabela tem 57 caracteres e o de coluna 50: **nenhum precisou ser encurtado** (limite de 63 no PostgreSQL) |
| Repetição | Gerar de novo, de outra pasta, produz arquivos **idênticos** |

## 2. O que o gerador faz

- **Tipos** (documento 31, seção 4): identificador `bigint` com identidade; referência `bigint` com chave estrangeira; código `varchar(n)`; texto `varchar(n)` (PostgreSQL) ou `nvarchar(n)` (T-SQL, `nvarchar(max)` acima de 4.000); número `numeric` pelo nome do campo (percentual, alíquota e fator 15,8; quantidade e peso 19,6; valor, total, saldo e custo 19,4; número, dias e meses `int`; demais 19,6) ou pela precisão declarada; data, data/hora (`timestamptz` ou `datetimeoffset(3)`), hora, competência (data com CHECK de primeiro dia do mês); enumeração `varchar(80)` com CHECK quando os valores são bem formados (**1.661** campos com CHECK e **23** sem, por valor com acento ou texto livre); booleano.
- **Mestres** (285): duas tabelas, identidade (com `UNIQUE` sobre os campos «identidade») e versão (`UNIQUE (id, início)`, CHECK de fim maior ou igual ao início e índice por `id, início, fim`).
- **Chave primária composta** (20 entidades) e **compartilhada** (17, a chave é também referência da entidade-pai).
- **Chaves estrangeiras no fim** do arquivo da onda (`ALTER TABLE`), incluindo as de ondas anteriores que apontam para esta; as **93 opcionais para onda posterior** entram na onda de destino; **71 campos** são referências genéricas (par tipo mais identificador) e **ficam sem chave estrangeira**.
- **Índice em toda coluna de chave estrangeira**, e índice de vigência para as entidades com vigência sem versão.
- **Comentário de coluna** com a descrição do dicionário (até 250 caracteres): `COMMENT ON COLUMN` ou `sp_addextendedproperty`.
- **Não cria** gatilhos, visões, partições, permissões nem valores iniciais (as cargas continuam à parte).

## 3. Diferenças em relação ao documento 31 (revisão 65)

| Item | Revisão 65 (documento 31) | Revisão 71 (agora) |
|---|---|---|
| Tabelas | 1.566 | **1.593** |
| Chaves estrangeiras | 4.123 | **4.210** |
| Índices | 4.211 | **4.602** |
| Comentários | 12.851 | **13.276** |
| Comandos T-SQL | 22.752 | **23.681** |
| Campos de texto sem tamanho em chave única (D-9) | 8 | **13** |
| Maior tabela (colunas) | 50 | **134** (`Mov_Nota_Fiscal_Saida_Item`) |

Os números do documento 31 para chaves estrangeiras, índices e comentários vinham de revisões anteriores à auditoria universal e ao cofre; a diferença de **maior tabela** (50 para 134) é provavelmente **contagem diferente** do gerador antigo, que se perdeu; 134 colunas está longe do limite de 1.024 do SQL Server.

## 4. Leituras minhas, para você corrigir

- **Obrigatório quando o dicionário não diz «opcional».** Toda coluna sem a palavra «opcional» no tipo é `NOT NULL` (**9.272** colunas) e as demais podem ser vazias (**6.170**). Este é o ponto de maior efeito: se alguma coluna deveria aceitar vazio, a correção é no dicionário.
- **Unicidade só onde o dicionário marca «identidade»** (como no documento 31); não inventei outras. A vigência **não** entra na chave única de ninguém, salvo quando o dicionário a marca.
- **Booleano sem valor padrão**: o dicionário não diz o padrão; nenhum foi inventado.
- **Dois campos com tipo em branco** (`Cad_Feriado.Vale_Descanso_Trabalhista` e `Cad_Rh_Parametro_Dsr.Falta_Faz_Perder_Feriado_Da_Semana`) foram lidos como **booleano**. Eles precisam de tipo no dicionário.
- **Um campo `texto / referência`** (`Cad_Destinacao.Regra_Credito_Fiscal`) virou **texto**, sem chave estrangeira.
- **Chaves de entidade com chave composta não têm chave estrangeira apontando para elas**: nenhum caso aconteceu (0 alertas).
- **A ordem das ondas é a do documento 31** (por módulo e pelas dependências obrigatórias), calculada pelo gerador, e não lida de uma lista.

## 5. Alerta do gerador e pergunta para você

O gerador acusa **13 campos de texto sem tamanho em chave única**, que ele limitou a **200 caracteres** nos dois dialetos (decisão D-9), porque o SQL Server não indexa `nvarchar(max)`: `Cad_Imposto.Sigla`, `Cad_Dado_Sensivel.Entidade` e `.Campo`, `Cad_Parametro_Efeito_Obrigacao.Quando_Valor`, `Cad_Lmc_Bomba.Numero_Serie`, `Cad_Lgpd_Tratamento.Nome`, `Cad_Politica_Uso_Equipamento.Nome`, `Cad_Conta_Consolidada_Mapa.Codigo_Conta_Empresa` e os cinco das revisões 69 e 70: `Cad_Rastreio_Relacao` (`Entidade_Origem`, `Entidade_Derivada` e `Campo_Ligacao`), `Cad_Transmissao_Familia.Nome` e `Cad_Transmissao_Resultado_Mapa.Valor_Local`.

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| **Q287-1** | **Declarar `texto (200)` nesses 13 campos no dicionário**, para o dicionário e o DDL dizerem a mesma coisa (hoje só o gerador impõe o 200). Não muda nenhuma coluna do banco. | **Sim**, na próxima consolidação |

## 6. O que não entrou

- **A carga** dos catálogos (relações do grafo, famílias de transmissão, mapa de resultados) e as demais cargas continuam à parte.
- **A execução no SQL Server**: o T-SQL foi só verificado na sintaxe; vale rodar numa instância antes de adotar.
- **Teste de carga e desempenho**: o DDL cria a estrutura; não foi testado com dados.

## 7. Arquivos

Pacote **DDL-Revisao71.zip**: `postgresql` e `sqlserver` (oito arquivos de onda e `comentarios.sql` em cada), `ferramentas` (o gerador `gen.py`, `model.py`, `extract.py` e a auditoria `audit.py`) e um `LEIA-ME.txt`. Para gerar de novo depois de uma revisão: `python3 ferramentas/gen.py <pasta dos módulos> <saída>`.

**Próximos números: D-N776, documento 288.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*

