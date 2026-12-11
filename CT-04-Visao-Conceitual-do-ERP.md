# CT-04 Visão conceitual do ERP (documento analítico e visão geral da apresentação): destino CT-04

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e, depois dos motores e dos oito módulos, escolheu fazer **só os controles pequenos** (CT-01, CT-02 sem o 188 e CT-04). Este é o **CT-04**. Ele reúne os **dois documentos** que o plano 289 liga a este destino, **inteiros e sem alteração**: o **00** (o documento analítico, com os princípios, as camadas, os módulos, o quadro de dependências, a ordem de desenvolvimento e as doze decisões de desenho) e o **00b** (a visão geral, o conteúdo da apresentação em PowerPoint que acompanha o 00). **Os dois só existiam em Word e em PowerPoint**; o texto abaixo é o que extraí deles (o 00 pelo Word, o 00b pelos 12 slides), **então a formatação do original não vem junto** (as tabelas e as listas ficam como o conversor as entregou). **Nada foi aplicado ao dicionário** (revisão 74) e os documentos de origem **não mudaram**.*

*Este destino tem **1 volume**, com os documentos 00 e 00b inteiros (cerca de 42 KB).*

# 1. Resumo

É o **desenho conceitual de partida** do ERP da Mlegate, de **setembro de 2026**, escrito por você antes de qualquer entidade existir. A ideia central, nas palavras do próprio 00, é que o sistema é **«um pequeno número de motores reutilizáveis», não dezoito módulos independentes**: o que se repete (a classificação por prioridade, o versionamento por vigência, a aprovação em faixas de valor, o cadastro único de participante) é construído **uma vez** e reaproveitado. O 00 traz **nove princípios transversais**, a arquitetura em camadas, a descrição analítica de cada módulo, o quadro de dependências, a **ordem lógica de desenvolvimento em oito fases (0 a 7)** e as **doze decisões de desenho** já fechadas em duas rodadas de revisão. O 00b é a versão para apresentar a ideia: 12 slides com a mesma estrutura, sem o aprofundamento.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Controle** (CT-04 do plano 289). Não é motor nem módulo |
| **Origens** | **2 documentos inteiros**: 00 (Word) e 00b (PowerPoint), cerca de 42 KB |
| **No dicionário** | **Não cria entidade nem campo.** É o desenho em prosa que o dicionário detalhou depois (seção 3) |
| **Perguntas em aberto para você** | **Nenhuma.** Os dois documentos não têm perguntas; a seção 8 do 00 só diz que o passo seguinte é a especificação técnica |
| **Perguntas para o contador** | Nenhuma |
| **Decisões** | As **doze** do item 7 do 00. O documento 14 registra as decisões **do dicionário em diante**; **não conferi** uma a uma se as doze têm entrada própria lá |
| **O que não está pronto** | **Nada a construir.** O que fica é a **diferença de datas** (seção 3): os dois são de setembro de 2026 e o ERP já foi muito além deles |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito a partir do início, dos títulos das seções, do quadro de fases e das doze decisões do 00 e do começo do 00b. **Não li o item 4 do 00 (a descrição analítica de cada módulo) módulo por módulo** nem conferi os slides 4 a 12 um a um contra ele. **Vale o texto das origens.***

**Os nove princípios** do item 2 do 00 (e do slide 3 do 00b) sustentam todos os módulos: **framework e plugin** (o que varia por cliente, como banco, autoridade fiscal, transportadora e país, é um módulo plugável dentro de um núcleo estável), **vigência universal** (todo registro mestre leva o período de validade na própria identidade, e o histórico nunca é sobrescrito), **cadastro único** (cliente, fornecedor e colaborador são o mesmo participante, com classes; o produto segue o mesmo princípio), **pré-cadastro** (o lead e o candidato ficam separados até virarem negócio ou contratação), **motor de regras com prioridade**, sempre versionado (a regra mais específica vence e o motivo fica visível) a **régua de aprovação única**, o **«tudo é insumo de BI»** (o dado nasce estruturado), a **auditabilidade universal** e o **isolamento multi-tenant** (o dado de negócio nunca cruza tenants; só a regra de configuração pode ser exportada). Essa é a lista do slide 3 do 00b; **não conferi** que o item 2 do 00 traz os mesmos nove nesta ordem.

**A ordem de desenvolvimento** (item 6 do 00): a **fase 0** são os motores (cadastro único, vigência, motor de regras, régua de aprovação, dimensões contábeis e GED); a **1**, Planejamento e Orçamento, Compras e Estoque (o menor ciclo operacional fechado); a **2**, Contas a Pagar e Receber, Tesouraria e Contabilidade e Fiscal; a **3**, Produção e Ativo Imobilizado; a **4**, CRM e Vendas, Expedição e Portal do Cliente; a **5**, Folha e RH (que pode correr em paralelo às fases 2 a 4); a **6**, Gestão de Contratos e Gestão de Projetos; a **7**, BI, Comércio Exterior e o template de configuração entre empresas. O próprio 00 avisa que a ordem é **lógica, não cronológica**, e que a **fase 0 é o único ponto em que o paralelismo é arriscado**.

**As doze decisões** (item 7) são, em resumo: (1) Estoque Físico e Estoque Disponível, e todo gatilho usa o Disponível; (2) o limite de aprovação do gestor é parametrizável por empresa; (3) o custeio segmentado é sempre na moeda funcional e o multimoeda fica na camada de CTA; (4) o timesheet é uma só entidade, para Produção, Contratos e Projetos; (5) Grupo Econômico (participantes) e Grupo Societário (empresas do tenant) são dois cadastros; (6) «Destinação» é um conceito só, em Compras, Importação e Projeto; (7) a verba tem origem legal ou interna; (8) a estimativa de adoção da NFS-e nacional foi atualizada com pesquisa datada; (9) o rastreio de expedição é por redirecionamento ao link da transportadora; (10) todas as depreciações simultâneas de um ativo são calculadas em todas as moedas de CTA, à taxa histórica; (11) a camada extra de aprovação é só mais um degrau da mesma régua; (12) a Destinação é um cadastro parametrizável, com sugestão por produto e mudança pós-fato por vigência.

# 3. O que está no dicionário

## 3.1 Nenhuma entidade é do controle

Este destino **não tem entidade própria**: o 00 e o 00b descrevem a ideia, e o dicionário (revisão 74, 1.326 entidades, 15.692 campos) a detalhou nos módulos e motores. Por isso **não há tabela de entidades**.

## 3.2 Onde os dois documentos estão defasados (leitura minha)

- **A ordem de fases do 00 não é a ordem das ondas do plano 31.** O 00 tem **oito fases (0 a 7)** por módulo; o plano 31 (CT-01) monta **oito ondas (0 a 7)** pela dependência de chave estrangeira, e as duas **não coincidem** (por exemplo, o 31 põe o Jurídico na onda 2 e o Portal do Cliente na 7, e o 00 não trata o Jurídico como módulo). **Vale o plano 31** para a ordem técnica.
- **O 00 fala em «dezoito módulos» como o que o sistema não é**, e **o inventário atual** (documento 246) tem mais motores e módulos do que os do 00 (por exemplo, o Jurídico e os documentos fiscais eletrônicos estão desenhados em documentos próprios, e o 00 não trata o Jurídico como módulo). **Não contei** a diferença.
- **A decisão 8 (a adoção da NFS-e nacional)** é uma estimativa **datada de setembro de 2026**; o documento 41 (NFS-e Nacional) trata do assunto depois.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você:** **nenhuma.** Os dois documentos são do tipo «decisões fechadas»; o 00b não tem pergunta e o item 8 do 00 só aponta a especificação técnica.

**Conferência minha:** **se vale manter os dois como estão ou marcá-los como «histórico».** **Recomendação:** **manter como estão** (são a origem do desenho, e a regra do projeto é basear a arquitetura nos seus documentos) e **deixar a linha desta seção 3.2 como aviso**, em vez de reescrevê-los; reescrever o 00 seria um trabalho à parte e você não pediu.

# 5. Fontes e limites

**Fontes:** os dois documentos, escritos por você em setembro de 2026; o 00 cita o artefato **«Anatomia do ERP»**, publicado à parte, **que não li**. **Limites desta reunião:** os dois vieram de **extração** (Word e PowerPoint), **sem a formatação e sem as imagens do original**; li o início, os títulos e as seções 6 e 7 do 00 e os slides 1 a 3 do 00b, **mas não conferi linha a linha** o item 4 (os módulos) nem os slides 4 a 12; **não conferi** se o texto extraído é igual ao original em cada tabela. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Duas origens inteiras (00 e 00b); sem pergunta aberta; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 00

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Extração do Word (o documento só existia em Word; as tabelas e as listas ficam como o conversor as entregou; a capa traz «Setembro de 2026»). A origem não traz linha de autoria com data.*

**ERP — DESENHO CONCEITUAL**

**Documento Analítico e Ordem de Desenvolvimento**

*Consolidação módulo a módulo, quadro de dependências e roteiro lógico de construção*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o sumário e pressione F9 (ou clique com o botão direito e escolha "Atualizar campo").*

1\. Introdução

Este documento consolida, de forma analítica e estruturada, o desenho conceitual de um sistema ERP construído em torno de um pequeno número de motores reutilizáveis — não de dezoito módulos independentes. Ele é complementar à apresentação em PowerPoint que acompanha esta entrega: onde a apresentação simplifica para comunicar a ideia, este documento aprofunda cada módulo e, principalmente, propõe uma ordem lógica de desenvolvimento, com a justificativa de dependência por trás de cada fase.

O princípio central que atravessa todo o desenho é simples de enunciar e difícil de abandonar depois de adotado: o que se repete — classificação por prioridade, versionamento por vigência, aprovação em faixas de valor, cadastro único de participante — deve ser construído uma única vez, como serviço transversal, e reaproveitado por todos os módulos que precisam dele. Essa escolha é o que torna viável oferecer o sistema como produto multi-tenant, porque reduz drasticamente a necessidade de customização por cliente.

2\. Princípios arquiteturais transversais

Os nove princípios a seguir não pertencem a nenhum módulo específico — eles sustentam todos, do primeiro ao último, e qualquer decisão de especificação técnica que os contradiga deve ser tratada como uma exceção deliberada, nunca como um esquecimento.

Framework / plugin

Tudo que varia por cliente ou por integração externa — banco, autoridade fiscal, transportadora, país — é tratado como um módulo plugável dentro de um núcleo estável, nunca como um branch de código específico para aquele cliente. O mesmo padrão vale para bancos (CNAB/API), esquemas de nota fiscal, e a comunicação de Comércio Exterior com o Siscomex.

Vigência universal

Todo registro mestre — cadastro, regra, verba, depreciação, alocação de recurso a uma planta — carrega período de validade como parte da sua própria identidade. O histórico nunca é sobrescrito: uma mudança abre um novo período de vigência, e cada obrigação usa sempre o valor que estava vigente na data do fato gerador.

Cadastro único

Cliente, fornecedor e colaborador são o mesmo participante, distinguido por classes que podem coexistir na mesma pessoa ou empresa. Produto segue o mesmo princípio: matéria-prima, intermediário e produto acabado são o mesmo cadastro, todos potencialmente vendáveis.

Pré-cadastro

Relacionamentos ainda especulativos — um lead comercial, um candidato a emprego — ficam num cadastro separado e só são promovidos ao cadastro único quando o negócio fecha ou a contratação se efetiva. Isso evita contaminar a base definitiva com relações que nunca se concretizam.

Motor de regras com prioridade, sempre versionado

A mesma lógica de classificação — a regra mais específica vence a mais genérica, com o motivo da decisão sempre visível e um histórico de regra auditável — reaparece em esquema de nota fiscal, tabela de preço, tabela de comissão e comissão de royalty.

Régua de aprovação única

Uma única árvore de aprovação — faixas de valor, papéis de aprovador (obrigatório, principal, secundário) e suplentes — é reaproveitada por qualquer gatilho de desvio: orçamento, limite de crédito, ou uma camada extra de caixa acima do limite do gestor. Deliberadamente não existe uma régua por tipo de gatilho, para não multiplicar configuração.

Tudo é insumo de BI

O dado nasce estruturado no ponto de entrada, nunca como texto livre, para que possa ser cruzado e tabulado depois. Isso vale para toda a base — não é uma camada de relatório encaixada ao final, é uma restrição de desenho desde o primeiro cadastro.

Auditabilidade universal

Quem fez, quando e por quê é registrado em todo módulo e em toda exceção ou override — não apenas nas mudanças cadastrais, mas em qualquer decisão que se desvie do padrão.

Isolamento multi-tenant

Dado de negócio nunca cruza tenants. Entre tenants (clientes) diferentes, a única coisa que pode ser exportada de uma empresa para outra é regra de configuração — nunca dado — e mesmo isso respeita a modalidade de fornecimento (on-premise versus SaaS). Dentro de um mesmo tenant, porém, empresas do mesmo Grupo Societário podem ir além da regra: podem compartilhar cadastro inteiro entre si, no todo ou em parte — por exemplo, um plano de contas único servindo todas as empresas do grupo, em vez de um por empresa.

3\. Arquitetura em camadas

O sistema se organiza em cinco camadas, cada uma dependendo da anterior já existir e funcionar corretamente. Da base para o topo: o Núcleo reúne os motores transversais (cadastro único, vigência, motor de regras, régua de aprovação) que nenhum módulo de negócio reimplementa. A camada de Operação cobre o ciclo transacional principal — Planejamento/Orçamento, Compras, Estoque e Produção. A camada Financeira fecha o ciclo em valor e obrigação fiscal — Contas a Pagar/Receber, Tesouraria, Contabilidade & Fiscal e Ativo Imobilizado. A camada de Interação é onde o cliente e o colaborador efetivamente encontram o sistema — CRM & Vendas, Expedição, Portal do Cliente, Gestão de Contratos e de Projetos. E a camada Transversal — BI/Analytics, GED, Folha & RH, isolamento multi-tenant — consome e alimenta todas as camadas abaixo dela, em vez de operar isolada.

Essa mesma lógica de camadas é o que orienta a ordem de desenvolvimento proposta na seção 6: não é uma opção estética, é a sequência que evita retrabalho.

4\. Módulos — descrição analítica

Cada subseção descreve a função do módulo, os mecanismos-chave decididos ao longo da contextualização, e suas dependências diretas dentro do quadro apresentado na seção 5.

Planejamento & Orçamento

*Cluster: Núcleo transacional*

O ponto de partida deliberado do sistema é a verba/orçamento empenhado por área — mas o orçamento funciona como referência, não como bloqueio. Qualquer fuga de valor, incluindo uma reposição automática disparada por estoque mínimo, escala para a régua de aprovação em vez de travar a operação. A contratação de pessoal também empenha verba, e a Folha compromete automaticamente os meses seguintes após a efetivação da contratação.

Confirmado como decisão de gestão, não arquitetural: uma empresa pode exigir uma camada extra de aprovação mesmo quando o orçamento pré-aprovado do gestor já cobriria o valor, porque a execução orçamentária é uma visão de caixa da empresa como um todo, não isolada por departamento. Essa camada extra não é um mecanismo à parte — é apenas mais um degrau na mesma régua de aprovação, e qualquer nível da régua pode ter um ou mais aprovadores.

**Depende de:** Contabilidade (saldo histórico), dimensões contábeis **\| Alimenta:** Compras, Folha (verba de contratação), régua de aprovação

Compras

*Cluster: Núcleo transacional*

Toda entrada é ancorada em XML padrão (NF-e/NFC-e/NFS-e/CT-e) — nunca digitação manual — e roteada por Destinação: Estoque, Ordem de Produção, Imobilizado ou Custo/Despesa de uma área específica, conforme a classificação da área (produtiva, vendas, administrativa, apoio à produção, apoio geral). O módulo suporta triangulação, com notas fiscais em depósito de terceiros ou industrialização em terceiros.

Destinação é hoje um cadastro pré-registrado e parametrizável — nunca algo dinâmico que aparece e some — porque outras regras do sistema (fiscal, contábil) ficam amarradas à identidade estável de cada Destinação. Um produto carrega uma Destinação padrão como sugestão, mas quem decide de fato é o item do pedido de compra ou importação, por linha: o mesmo produto pode aparecer em duas linhas do mesmo pedido com quantidades e Destinações diferentes (por exemplo, parte para Estoque e parte para Imobilizado). Frete é tratado como uma compra normal, podendo virar contrato por km ou por entrega. Uma mudança de Destinação depois que o item já está na empresa — por exemplo, mudança de finalidade de uma importação — é tratada como um novo período de vigência daquela Destinação, e pode exigir ajustes lançados simultaneamente em Fiscal, Estoque e Imobilizado, cobrindo tanto correção de erro quanto mudança legítima de finalidade, sempre reaproveitando os mecanismos de ajuste já previstos na legislação.

**Depende de:** Cadastro único, motor de regras (esquema de nota), régua de aprovação **\| Alimenta:** Estoque, Imobilizado, Fiscal (blocos do SPED), nota de entrada

Estoque

*Cluster: Núcleo transacional*

O Estoque é proativo, não passivo: alimenta a Produção e a área comercial em vez de apenas responder a retiradas. Uma vez que um produto entra na sequência de produção, o material correspondente é empenhado; uma cotação convertida em pedido de venda reserva o produto imediatamente, para nunca dar a falsa impressão de disponibilidade e depois falhar com o cliente.

Foi formalizada a distinção canônica entre Estoque Físico (o que fisicamente existe) e Estoque Disponível (o físico menos o que está empenhado ou reservado). Todo gatilho de negócio — mínimo e segurança, reposição automática, o que o vendedor vê como vendável — opera sempre sobre o Disponível, nunca sobre o Físico bruto. Se um pedido de venda é cancelado antes da saída física, o produto volta ao Disponível.

**Depende de:** Compras, Produção (empenho) **\| Alimenta:** Produção, Vendas (reserva), Expedição

Produção

*Cluster: Núcleo transacional*

Suporta três modos — estrutura padrão (BOM), produção sob medida com estrutura própria, e produção por receita com ajuste final (indústria química). A estrutura de produto é versionada com vigência, mas é uma referência: a execução de uma ordem específica pode se desviar dela (substituição de insumo por falta, por exemplo) sem alterar a estrutura mestre, desde que o desvio seja destacado, nunca absorvido silenciosamente. O roteiro de produção é um grafo, não uma cadeia linear — etapas podem rodar em paralelo e convergir depois.

O apontamento de horas (timesheet) é uma única entidade de dado, não três estruturas paralelas: a mesma peça alimenta Produção (cronômetro por operador/máquina), Gestão de Contratos (hora corrida por colaborador/projeto) e Gestão de Projetos (hora por atividade/recurso). O custeio segmentado por tipo (matéria-prima direta/indireta, mão de obra direta/indireta, terceiros, industrialização) é sempre calculado na moeda funcional da empresa — nunca em paralelo em múltiplas moedas — e o tratamento multi-moeda fica restrito à camada de CTA na Contabilidade.

**Depende de:** Estoque (empenho), Folha/RH (MOD/MOI), Engenharia (BOM), recursos de produção **\| Alimenta:** Estoque (produto acabado, subproduto/coproduto), Vendas (prazo), Contabilidade (custeio)

CRM & Vendas

*Cluster: Núcleo transacional*

CRM e Pedido de Venda são intertrincados, não separados. Um prospect fica em pré-cadastro, separado do cadastro único, até que uma cotação seja aceita — só então o pedido de venda nasce, sempre já confirmado (a aprovação aconteceu no momento da aceitação da cotação). O status é tracked como histórico completo, por item de pedido, não um único status agregado, e o pedido pode ser entregue e faturado em múltiplas notas fiscais ao longo do tempo.

Tabela de preço e tabela de comissão compartilham as mesmas seis dimensões configuráveis de produto (classe, família, licenciamento, marca), com prioridade de regra definida pelo gestor. Desconto reduz comissão de forma proporcional ou por fator tabelado, e o mesmo motor calcula royalty de licenciamento. Crédito do cliente é consolidado no Grupo Econômico (conjunto de participantes) quando existir, distinto do Grupo Societário (conjunto de empresas do próprio tenant) — dois cadastros, dois nomes, nunca confundidos.

**Depende de:** Estoque (disponível), Produção (prazo), tabela de preço/comissão **\| Alimenta:** Expedição, Contas a Receber, BI

Expedição

*Cluster: Núcleo transacional*

Trabalha lado a lado com o Estoque — o mapeamento de posição reduz o tempo de separação — e é responsável por localizar material e obter o aval da Qualidade antes do embarque. O pedido de venda especifica a responsabilidade de cada trecho de transporte, num espectro de tipo Incoterm.

Frete é tratado como uma compra normal — nunca um módulo à parte — podendo virar contrato por km ou por entrega, reaproveitando a Gestão de Contratos. O CT-e entra como despesa de vendas, marcado pelo cliente atendido, para que o BI calcule resultado por cliente incluindo o custo de frete. O rastreio é resolvido por redirecionamento ao link da própria transportadora, sem exigir integração estruturada — o que também sinaliza ao cliente que a responsabilidade daquele trecho passou a ser de terceiro. Um envio multimodal é tratado como um projeto simples, com etapas predefinidas, reaproveitando a Gestão de Projetos.

**Depende de:** Estoque, Vendas (reserva) **\| Alimenta:** Contas a Pagar/Receber (frete), Gestão de Contratos

Contas a Pagar & Receber

*Cluster: Camada financeira*

É um único módulo, não dois — o mesmo motor, com direção diferente conforme o fluxo seja de pagamento ou recebimento. Controla adiantamentos de clientes e fornecedores, permite encontro de contas quando um fornecedor também é cliente, e verifica saldo em bancos, caixa e aplicações no momento da baixa.

O limite de crédito de um cliente é medido pela exposição total — saldo a receber em aberto mais o novo pedido — e só se recompõe com o recebimento efetivo, nunca com o simples faturamento. Quando o cliente pertence a um Grupo Econômico, o bloqueio por inadimplência aplica-se ao grupo inteiro, não apenas ao CNPJ em atraso, sem exigir consentimento prévio do cliente — é uma decisão interna de gestão de risco.

**Depende de:** Cadastro único, Fiscal (XML de entrada e saída) **\| Alimenta:** Tesouraria, BI

Tesouraria

*Cluster: Camada financeira*

Funciona como painel de gestão, não como tela puramente operacional: tem visão prospectiva (o que vence nos próximos dias) e retrospectiva (o que ficou pendente de dias anteriores) — nunca apenas o dia corrente. Sugere aplicação financeira para sobra de caixa, sem impor, e não há parâmetro fixo de caixa mínimo — fica a critério do gestor com base na informação em tela.

A régua de cobrança escala deliberadamente do gentil ao definitivo: um aviso discreto próximo do vencimento, uma notificação de pendência pouco depois do atraso, e só além de um número configurável de dias o bloqueio de novas vendas e a zeragem do limite de crédito — sempre com alerta cruzado para Vendas, Gestor de Vendas e Financeiro, porque cobrança nunca é assunto isolado da Tesouraria.

**Depende de:** Contas a Pagar/Receber, bancos (API/CNAB) **\| Alimenta:** Contabilidade, painel de gestão executivo

Contabilidade & Fiscal

*Cluster: Camada financeira*

As dimensões contábeis são configuráveis por empresa — Empresa, Filial, Grupo Societário, Centro de Custo, Gerência, Unidade de Negócio, e quantas mais forem necessárias — e uma vez registradas, são honradas em todo o sistema. O motor de esquemas de nota aprende regra de classificação fiscal (fornecedor, produto, CFOP, NCM, camada tributária) com histórico versionado e motivo sempre exibido, e o controle de período é por período aberto — o que não está aberto está implicitamente fechado — granular por módulo.

O cálculo do CTA (Ajuste Acumulado de Conversão) separa dois eixos: Movimento (Diário ou Médio) e Saldo (Final ou Histórico) por conta contábil. Contas de Imobilizado, sendo do tipo Histórico, capitalizam o ativo na moeda funcional e em cada moeda de CTA, sempre pela taxa histórica de aquisição — o que também vale, sem exceção, para cada tipo de depreciação simultânea (fiscal, acelerada, gerencial): todas são calculadas em todas as moedas de CTA. O plano de contas em si pode ser único e compartilhado entre todas as empresas do mesmo Grupo Societário, em vez de um por empresa — o mesmo mecanismo de compartilhamento de cadastro do Grupo Societário, aplicado à dimensão contábil mais central.

**Depende de:** Todos os módulos operacionais, dimensões contábeis **\| Alimenta:** Imobilizado, BI, obrigações acessórias (SPED, Reinf, DCTFWeb)

Ativo Imobilizado

*Cluster: Camada financeira*

É alimentado por notas de compra ou por imobilizado em andamento (obras, galpões), classificado por tipo/classe com uma regra de depreciação padrão que pode ser sobreposta por ativo individual. Ativos concedidos (uma rodovia com concessão até uma data fixa) têm sua taxa de depreciação calculada de trás para frente, a partir dessa data — não uma duração padrão fixa.

Um mesmo ativo pode ter múltiplas depreciações simultâneas — fiscal, acelerada, gerencial — cada uma com lançamento próprio, e cada uma delas replicada em todas as moedas de CTA, sempre à taxa histórica de aquisição, nunca à taxa do mês corrente. O mesmo vale para uma eventual baixa do ativo.

**Depende de:** Compras, Contabilidade (CTA, multi-moeda) **\| Alimenta:** Contabilidade, BI

Folha & RH

*Cluster: Pessoas*

O colaborador é um participante com classe própria dentro do cadastro único, com matrícula por vínculo — permitindo desligar e recontratar sem perder o histórico da pessoa. A ficha do colaborador concentra tudo — exames, vacinas, afastamentos, viagens, e agora também acidentes de trabalho — com cada tipo de evento mapeado ao código correspondente do eSocial, e um atributo próprio indicando se o envio deve ser imediato ou pode esperar o fechamento da folha.

Verbas são tipificadas e configuráveis por fórmula por empresa, com detecção de dependência circular na ordem de cálculo, e agora carregam também um atributo de origem — legal (base fixada por lei, como o FGTS sobre remuneração bruta) ou interna (regra livre da empresa, como previdência complementar sobre salário líquido). Esse atributo governa também o nível de acesso: um usuário pode ter permissão para alterar só verbas legais, só internas, ou ambas — e mesmo uma verba legal muda quando a legislação muda, sempre por vigência, nunca por sobrescrita direta. O ponto eletrônico cruza marcações com o horário contratual para identificar falta/atraso/hora extra, sempre sugerindo — nunca aplicando automaticamente — o preenchimento de lacunas de marcação.

**Depende de:** Cadastro único, ponto eletrônico, Orçamento (verba de contratação) **\| Alimenta:** Produção (MOD/MOI), Contabilidade, comissão de vendas

Gestão de Contratos

*Cluster: Iniciativas de ciclo longo*

Segue o mesmo princípio de cadastro único das demais áreas: um só módulo de contrato, não um para cliente e outro para fornecedor. Suporta reajuste por índice cadastrável com período configurável, e três modelos de valor — fixo, fixo mais variável por parâmetro, ou quantidade garantida apurada após o período.

Contratos por hora corrida usam o timesheet único já definido para Produção, permitindo apuração de resultado por contrato e por projeto — e, quando aplicável, alimentando diretamente o custeio de produção com o mesmo apontamento.

**Depende de:** Cadastro único, timesheet, régua de aprovação **\| Alimenta:** Contas a Pagar/Receber, Expedição (contrato de frete)

Gestão de Projetos (PPM)

*Cluster: Iniciativas de ciclo longo*

Cada atividade do projeto é estimada por três prazos (realista, pessimista, otimista), ponderados ao estilo PERT, e conectada a antecessoras e sucessoras — permitindo ao sistema identificar caminho crítico e caminhos com folga, inclusive para realocar recursos entre projetos diferentes. O timesheet, já definido para Produção e Contratos, ganha aqui uma dimensão de atividade/projeto.

O projeto é um pacote: a Destinação contábil e fiscal (Imobilizado, Custo de Produção diferido, ou Serviço/Produto em elaboração) é decidida por entregável, não pelo projeto como um todo — um mesmo projeto de implantação de planta pode ter uma edificação indo para uma conta de Imobilizado, máquinas para outra, e deslocamentos para despesa.

**Depende de:** Timesheet, Cadastro único (stakeholders), régua de aprovação **\| Alimenta:** Imobilizado, Custo de Produção, Contas a Receber

Serviços transversais

Não são módulos de negócio — são os motores que todo módulo acima reaproveita em vez de reimplementar. Tratá-los como serviços de primeira classe, com contrato próprio, é o que sustenta a viabilidade de todo o resto do desenho.

Cadastro Único & Vigência

Participante e produto com histórico versionado no PK — a base sobre a qual todo o resto é construído.

Motor de Regras

Classificação por prioridade — mais específico vence o mais genérico — com motivo sempre exibido e histórico de regra auditável.

Régua de Aprovação

Faixa de valor, papéis de aprovador e suplente, reaproveitada por qualquer gatilho de desvio.

GED

Retenção por classe de documento, com extensão automática sob processo judicial e descarte sempre sujeito a aprovação prévia.

BI / Analytics

Ganho ou perda por visões independentes e trocáveis — produto, cliente, Grupo Econômico, mix — nunca dado recalculado, sempre dado já estruturado na origem.

Isolamento multi-tenant

Dado de negócio nunca cruza tenant; entre tenants, só regra de configuração pode ser exportada. Dentro do mesmo tenant, empresas do mesmo Grupo Societário podem compartilhar cadastro inteiro entre si (ex.: plano de contas único).

5\. Quadro de dependências

Quadro completo dos treze módulos de negócio, com o que cada um consome e o que alimenta a jusante. Comércio Exterior não aparece como linha própria porque, por decisão de desenho, permanece embutido em Compras e Vendas — sua contribuição específica (DI, Siscomex, drawback) é tratada como uma extensão fiscal desses dois módulos, não como um módulo isolado.

|                              |                                                         |                                                           |
|------------------------------|---------------------------------------------------------|-----------------------------------------------------------|
| **Módulo**                   | **Consome de**                                          | **Alimenta**                                              |
| **Planejamento & Orçamento** | Contabilidade (histórico), dimensões contábeis          | Compras, Folha (verba de contratação), régua de aprovação |
| **Compras**                  | Cadastro único, motor de regras (esquema de nota)       | Estoque, Imobilizado, Fiscal (SPED), Destinação           |
| **Estoque**                  | Compras, Produção (empenho)                             | Produção (acabado/subproduto), Vendas, Expedição          |
| **Produção**                 | Estoque (empenho), Folha/RH (MOD/MOI), Engenharia (BOM) | Estoque, Vendas (prazo), Contabilidade (custeio)          |
| **CRM & Vendas**             | Estoque (disponível), Produção (prazo), tabela de preço | Expedição, Contas a Receber, BI                           |
| **Expedição**                | Estoque, Vendas (reserva)                               | Contas a Pagar/Receber (frete), Contratos                 |
| **Contas a Pagar & Receber** | Cadastro único, Fiscal (XML)                            | Tesouraria, BI                                            |
| **Tesouraria**               | Contas a Pagar/Receber, bancos                          | Contabilidade, painel de gestão                           |
| **Contabilidade & Fiscal**   | Todos os módulos operacionais, dimensões                | Imobilizado (CTA), BI, obrigações acessórias              |
| **Ativo Imobilizado**        | Compras, Contabilidade (multi-moeda/CTA)                | Contabilidade, BI                                         |
| **Folha & RH**               | Cadastro único, ponto eletrônico, Orçamento (verba)     | Produção (MOD/MOI), Contabilidade, comissão               |
| **Gestão de Contratos**      | Cadastro único, timesheet                               | Contas a Pagar/Receber, Expedição (frete)                 |
| **Gestão de Projetos (PPM)** | Timesheet, Cadastro único (stakeholders)                | Imobilizado, Custo de Produção, Contas a Receber          |

6\. Ordem lógica de precedência para desenvolvimento

A lógica geral é a mesma da arquitetura em camadas: primeiro os motores transversais, depois o menor ciclo operacional que os exercita de ponta a ponta, depois o fechamento financeiro desse ciclo, e só então as camadas que dependem de custo e crédito já calculados corretamente — produção avançada e ativos, comercial e logística. Pessoas pode correr em paralelo desde cedo, por depender pouco do restante. Iniciativas de ciclo longo e inteligência de negócio fecham o roteiro, porque ambas são, por natureza, consolidadoras: reaproveitam o que já existe em vez de o antecederem.

|          |                                                                                             |                                                                                                                                                                                                                                                       |                          |
|----------|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| **Fase** | **Módulos / componentes**                                                                   | **Por que nesta ordem**                                                                                                                                                                                                                               | **Pré-requisito direto** |
| **0**    | **Cadastro único, vigência, motor de regras, régua de aprovação, dimensões contábeis, GED** | São os motores que todo módulo posterior reaproveita. Construir qualquer módulo de negócio antes deles significa reconstruí-lo depois.                                                                                                                | Nenhum — é a base        |
| **1**    | **Planejamento/Orçamento, Compras, Estoque**                                                | Formam o menor ciclo operacional fechado (verba → compra → estoque) e validam os motores da Fase 0 sob transação real.                                                                                                                                | Fase 0                   |
| **2**    | **Contas a Pagar/Receber, Tesouraria, Contabilidade & Fiscal**                              | Precisam que Compras/Estoque já emitam os documentos fiscais que alimentam esta camada; Produção só posta custo corretamente depois que a Contabilidade existe.                                                                                       | Fase 1                   |
| **3**    | **Produção (Engenharia/BOM, recursos, timesheet), Ativo Imobilizado**                       | Dependem de Estoque (empenho) e de Contabilidade (custeio, depreciação, CTA) já operando.                                                                                                                                                             | Fase 1 e 2               |
| **4**    | **CRM & Vendas, Expedição, Portal do Cliente**                                              | Um fluxo comercial confiável exige Estoque (disponível), Produção (prazo de entrega) e Financeiro (crédito e cobrança) já maduros.                                                                                                                    | Fase 1, 2 e 3            |
| **5**    | **Folha & RH (ponto eletrônico, SST/eSocial)**                                              | Pode correr em paralelo às Fases 2–4, pois depende principalmente da Fase 0 (cadastro único, vigência, orçamento). Só a integração completa com MOD/MOI de Produção exige a Fase 3 já ativa.                                                          | Fase 0 (paralelo)        |
| **6**    | **Gestão de Contratos, Gestão de Projetos (PPM)**                                           | Reaproveitam o timesheet e a régua de aprovação já maduros, e precisam de Contas a Pagar/Receber e Imobilizado como destino de faturamento/capitalização.                                                                                             | Fase 2 e 3               |
| **7**    | **BI/Analytics, Comércio Exterior, Template de configuração entre empresas**                | São camadas de consolidação e expansão por natureza — BI precisa de dado estruturado vindo de todos os módulos; Comércio Exterior é aditivo dentro de Compras/Vendas; o template de configuração só faz sentido com uma base de clientes já operando. | Todas as anteriores      |

Duas advertências práticas sobre esta ordem. Primeiro, ela é lógica, não necessariamente cronológica rígida — nada impede que uma equipe maior trabalhe em paralelo em fases adjacentes, desde que a Fase 0 esteja de fato estável antes de qualquer outra começar; é o único ponto em que paralelismo é arriscado. Segundo, o quadro de dependências da seção 5 é a fonte de verdade caso surja dúvida sobre se um módulo específico pode adiantar-se à sua fase — a resposta está em quais dependências diretas ele lista.

7\. Decisões de desenho já fechadas

Ao longo da contextualização e de duas rodadas de revisão crítica, doze pontos de inconsistência ou lacuna foram identificados e, em seguida, resolvidos com Alberto. Eles estão detalhados, com a justificativa completa de cada resolução, no artefato "Anatomia do ERP" publicado à parte; aqui ficam apenas registrados, para que este documento sirva de referência autônoma.

> **1.** Estoque Físico (o que existe fisicamente) e Estoque Disponível (físico menos empenhado/reservado) — todo gatilho de negócio usa sempre o Disponível.
>
> **2.** Limite de aprovação do gestor: parametrizável por empresa se o orçamento pré-aprovado basta, ou se exige uma camada extra — decisão de gestão, não do sistema.
>
> **3.** Custeio segmentado por tipo é sempre calculado na moeda funcional; multi-moeda fica restrito à camada de CTA na Contabilidade.
>
> **4.** Timesheet é uma única entidade de apontamento, reaproveitada por Produção, Contratos e Projetos — nunca três estruturas paralelas.
>
> **5.** Grupo Econômico (participantes) e Grupo Societário (empresas do tenant) são dois cadastros distintos, com nomes definitivos; empresas do mesmo Grupo Societário podem compartilhar cadastro entre si, no todo ou em parte (ex.: plano de contas único para o grupo).
>
> **6.** "Destinação" é o termo correto (não "destino") e é um único conceito reaproveitado em Compras, Importação e entregáveis de Projeto.
>
> **7.** Verba tem origem legal (base fixada por lei) ou interna (regra livre da empresa) — o exemplo de FGTS foi corrigido para incidir sobre remuneração bruta.
>
> **8.** Estimativa de adoção da NFS-e nacional foi atualizada com pesquisa datada: adesão quase universal, mas operacional ainda em torno de um terço dos municípios.
>
> **9.** Rastreio de expedição resolvido por redirecionamento ao link da própria transportadora, sem exigir integração estruturada.
>
> **10.** Todas as depreciações simultâneas de um ativo (fiscal, acelerada, gerencial) são calculadas em todas as moedas de CTA, sempre à taxa histórica.
>
> **11.** A camada extra de aprovação do achado 2 não é um mecanismo à parte — é apenas mais um degrau da mesma régua de aprovação já existente.
>
> **12.** Destinação é um cadastro pré-registrado e parametrizável; sua Destinação padrão por produto é só sugestão, sobrescrita pelo item do pedido, por linha. Mudança de Destinação pós-fato é tratada por vigência, podendo exigir ajustes em Fiscal, Estoque e Imobilizado.

8\. Próximos passos

Com o desenho conceitual fechado e sem lacunas conhecidas, o passo seguinte é a especificação técnica propriamente dita: modelagem de dados módulo a módulo, a partir do quadro de dependências da seção 5, começando pelos motores da Fase 0 — eles são o contrato que toda tela e toda API subsequente vai assumir como dado. Só depois disso faz sentido prototipar telas ou discutir stack de implementação com um time de desenvolvimento.

# Origem: documento 00b

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Extração dos 12 slides do PowerPoint (o texto de cada slide, sem a formatação nem as imagens; a capa traz «Setembro de 2026»). A origem não traz linha de autoria com data.*

## ERP Mlegate — Visão Geral (conteúdo extraído da apresentação)


### Slide 1

- ERP
- Arquitetura Conceitual do Sistema
- Visão geral para apresentação da ideia — módulos, motores reutilizáveis e como se interligam
- Mlegate  ·  Alberto Beyeler  ·  Setembro de 2026

### Slide 2

- A ideia em uma frase
- O sistema não é um conjunto de módulos independentes — é um pequeno número de motores reutilizáveis, aplicados repetidamente sob nomes diferentes.
- 1
- Cadastro único
- Um participante, um produto — múltiplos papéis por contexto, nunca cadastros duplicados.
- 2
- Vigência
- Toda decisão tem período de validade — o histórico nunca é sobrescrito, só substituído a partir de uma data.
- 3
- Motor de regras com prioridade
- A mesma lógica de classificação (mais específico vence o mais genérico) reaparece em nota fiscal, preço, comissão e mais.
- 4
- Régua de aprovação única
- Uma só árvore de aprovação, por faixa de valor, serve qualquer tipo de desvio — orçamento, crédito, operação.
- ERP Mlegate — Arquitetura Conceitual
- 2

### Slide 3

- Princípios arquiteturais transversais
- O que sustenta todos os módulos, do primeiro ao último
- Framework / plugin
- O que varia por cliente (banco, autoridade fiscal, transportadora) é plugável, não codificado.
- Vigência universal
- PK com histórico completo; obrigação sempre usa o valor válido na data do fato.
- Cadastro único
- Cliente/fornecedor/colaborador são o mesmo participante com classes diferentes.
- Pré-cadastro
- Lead e candidato ficam separados até virarem negócio fechado ou contratação.
- Motor de regras versionado
- Classificação sempre mostra o motivo, com histórico de regra.
- Régua de aprovação única
- Uma árvore, reaproveitada por qualquer gatilho de desvio.
- Tudo é insumo de BI
- Dado nasce estruturado, não texto livre — para poder ser cruzado depois.
- Auditabilidade universal
- Quem fez, quando e por quê — em todo módulo, toda exceção.
- Isolamento multi-tenant
- Dado de negócio nunca cruza tenants; só regra de configuração pode ser exportada.
- ERP Mlegate — Arquitetura Conceitual
- 3

### Slide 4

- Como as camadas se sustentam
- De baixo para cima: cada camada depende da anterior já existir
- TRANSVERSAL — BI/Analytics · GED · Folha & RH · Multi-tenant
- consome e alimenta todas as camadas abaixo
- INTERAÇÃO — CRM & Vendas · Expedição · Portal do Cliente · Gestão de Contratos/Projetos
- onde o cliente e o colaborador encontram o sistema
- FINANCEIRA — Contas a Pagar/Receber · Tesouraria · Contabilidade & Fiscal · Imobilizado
- fecha o ciclo em valor e obrigação fiscal
- OPERAÇÃO — Planejamento/Orçamento · Compras · Estoque · Produção
- o ciclo transacional principal
- NÚCLEO — cadastro único · vigência · motor de regras · régua de aprovação
- a base que todo o resto reaproveita
- ERP Mlegate — Arquitetura Conceitual
- 4

### Slide 5

- Fluxo operacional principal
- Da prospecção ao fechamento financeiro — um só caminho, sem retrabalho de dado
- Pré-cadastro / CRM
- Cotação
- Pedido de Venda
- Produção / Estoque
- Expedição
- Faturamento
- Financeiro / Contabilidade
- Compras → Estoque
- reposição / empenho
- BI / Analytics — coleta dado estruturado de cada uma dessas etapas, em tempo real
- ERP Mlegate — Arquitetura Conceitual
- 5

### Slide 6

- Núcleo transacional
- O ciclo operacional do dia a dia
- Planejamento & Orçamento
- Verba por área como referência, não bloqueio — desvio escala para a régua de aprovação.
- Compras
- Toda entrada via XML, roteada por Destinação (estoque, produção, imobilizado, despesa) por linha de pedido.
- Estoque
- Proativo: empenha para produção, reserva para venda; disponível = físico menos empenhado/reservado.
- Produção
- BOM versionado por vigência, roteiro em grafo, timesheet e cronômetro alimentando o custeio direto.
- CRM & Vendas
- Pré-cadastro → cotação → pedido; tabela de preço e comissão pelas mesmas 6 dimensões de produto.
- Expedição
- Reserva confirma a saída; frete é uma compra normal; rastreio delegado ao link da transportadora.
- ERP Mlegate — Arquitetura Conceitual
- 6

### Slide 7

- Camada financeira
- Fecha o ciclo em valor, caixa e obrigação fiscal
- Contas a Pagar & Receber
- Módulo único (não dois): mesmo motor, direção diferente. Controla adiantamento, encontro de contas e limite de crédito por grupo econômico.
- Tesouraria
- Painel de gestão prospectivo e retrospectivo — nunca só o dia corrente; sugere aplicação de sobra de caixa.
- Contabilidade & Fiscal
- Dimensões configuráveis por empresa; motor de esquemas de nota aprende classificação com motivo sempre exibido.
- Ativo Imobilizado
- Depreciações simultâneas (fiscal/acelerada/gerencial), cada uma em todas as moedas de CTA, sempre à taxa histórica.
- ERP Mlegate — Arquitetura Conceitual
- 7

### Slide 8

- Pessoas e iniciativas de ciclo longo
- Quem executa, e o que é organizado como um pacote com prazo
- Folha & RH
- Ficha única do colaborador (exames, vacinas, acidentes); ponto eletrônico calibra lacunas como sugestão, nunca automaticamente; verba tem origem legal ou interna, com nível de acesso próprio.
- Gestão de Contratos
- Um só módulo para cliente e fornecedor; reajuste por índice cadastrável; timesheet único alimenta apuração de resultado por contrato/projeto.
- Gestão de Projetos (PPM)
- Três estimativas de prazo (PERT), rede de antecessoras/sucessoras, caminho crítico; Destinação decidida por entregável, não pelo projeto todo.
- ERP Mlegate — Arquitetura Conceitual
- 8

### Slide 9

- Serviços transversais
- Os motores que todo módulo acima reaproveita, em vez de reimplementar
- Cadastro Único & Vigência
- Participante e produto com histórico versionado no PK.
- Motor de Regras
- Classificação por prioridade, com motivo sempre exibido.
- Régua de Aprovação
- Faixa de valor + papéis + suplente, para qualquer desvio.
- GED
- Retenção por classe de documento, com bloqueio judicial quando aplicável.
- BI / Analytics
- Ganho/perda por visão independente — produto, cliente, grupo econômico, mix.
- Isolamento Multi-tenant
- Dado de negócio nunca cruza tenant; só regra pode ser exportada entre empresas.
- ERP Mlegate — Arquitetura Conceitual
- 9

### Slide 10

- Quadro de dependências (simplificado)
- Quadro completo, com os 13 módulos, no documento Word em anexo
| Módulo | Consome de | Alimenta |
| Planejamento/Orçamento | Contabilidade (histórico) | Compras, Folha, régua de aprovação |
| Compras | Cadastro único, motor de regras | Estoque, Imobilizado, Fiscal |
| Estoque | Compras, Produção (empenho) | Produção, Vendas, Expedição |
| Produção | Estoque, Engenharia, Folha/RH | Estoque, Vendas, Contabilidade |
| CRM & Vendas | Estoque, Produção, tabela de preço | Expedição, Contas a Receber, BI |
| Contas a Pagar/Receber | Cadastro único, Fiscal | Tesouraria, BI |
| Contabilidade & Fiscal | Todos os módulos operacionais | Imobilizado, BI, obrigações |
- ERP Mlegate — Arquitetura Conceitual
- 10

### Slide 11

- Ordem lógica de desenvolvimento
- De baixo para cima na arquitetura em camadas — detalhamento completo no documento Word
- 0
- Fundações
- Cadastro único, vigência, motor de regras, régua de aprovação
- 1
- Núcleo operacional
- Orçamento, Compras, Estoque
- 2
- Financeira
- Contas a Pagar/Receber, Tesouraria, Contabilidade & Fiscal
- 3
- Produção & Ativos
- Produção, Engenharia/BOM, Imobilizado
- 4
- Comercial
- CRM & Vendas, Expedição, Portal do Cliente
- Pessoas (Folha & RH) e Iniciativas de ciclo longo (Contratos, Projetos) podem correr em paralelo a partir da Fase 1; BI/Analytics e Comércio Exterior fecham o roadmap por serem, por natureza, consolidadores.
- ERP Mlegate — Arquitetura Conceitual
- 11

### Slide 12

- Próximos passos
- 1
- Especificação técnica
- Modelagem de dados módulo a módulo, a partir do quadro de dependências.
- 2
- Prototipagem dos motores
- Cadastro único, vigência, motor de regras e régua de aprovação primeiro — tudo o resto reaproveita.
- 3
- Validação com o time de desenvolvimento
- Confrontar este desenho com restrições reais de implementação antes da primeira tela.
- Documento Word em anexo com o detalhamento analítico completo, módulo a módulo.

