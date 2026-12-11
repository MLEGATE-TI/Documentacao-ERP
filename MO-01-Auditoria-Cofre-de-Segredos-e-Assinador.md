# MO-01 Motor de Auditoria, Cofre de Segredos e Assinador: destino MO-01

*Mlegate · ERP · 07/12/2026 · versão 2*

*Versão 5 (07/12/2026): você escreveu **«consolidar»** e a **revisão 73** (documento 291, D-N790) **aplicou a Q-MO01-2**: `Cad_Certificado_Digital_Uso` ganhou **`ID_Empresa_Representada`, `ID_Procuracao` e `Papel`** (**+3 campos e +2 FK**, o que estimei: **medido 15.689 para 15.692 campos e 3.981 para 3.983 FK**; nenhuma entidade nova) e a regra (10) do assinador; o parâmetro **`certificado_terceiro_aceito`** entrou com **8 linhas de carga provisória** (Fase 0, seção 46). **Leitura minha para você corrigir:** a chave do parâmetro é o **uso do certificado** (`uso_certificado_digital`), não o alvo de assinatura, porque a linha de uso é quem o assinador consulta. O DDL foi regerado e rodou no PostgreSQL 16 sem erro. **Continua sem pergunta aberta.***

*Versão 4 (07/12/2026): você respondeu **«Q-MO01-1 e Q-MO01-2 seguir com as recomendações»** (D-N789). **Q-MO01-1:** o A1 é o padrão do automático; com só A3, a transmissão usa o A1 da Mlegate como procurador (ou um A1 da empresa) e o agente local fica só para a assinatura; **o desenho do agente espera um caso real**. **Q-MO01-2:** os 3 campos de `Cad_Certificado_Digital_Uso` e o parâmetro `certificado_terceiro_aceito` **entravam no próximo «consolidar»** (**aplicados na versão 5**). **Não havia pergunta aberta neste destino.** **Nesta versão nada tinha sido aplicado ao dicionário.***

*Versão 3 (07/12/2026): você informou que **a SEFAZ aceita a transmissão com outro certificado, que não seja o da empresa, desde que haja procuração eletrônica registrada no e-CAC** (D-N788). Isso muda o estudo do A3: **fecha a dúvida sobre o certificado de transmissão** e abre a saída de usar **o A1 da própria Mlegate como procurador** dos clientes. A nova **seção 2.6.2** traz o que isso muda no desenho, **o que já existe no dicionário**, **o que falta (3 campos e 1 parâmetro, não aplicados)** e **o que não consegui confirmar** (a assinatura da NF-e). **Pergunta nova: Q-MO01-2.***

*Versão 2 (07/12/2026): você respondeu a pergunta do certificado: **A1 fica salvo no banco, cifrado, com a senha também cifrada, e instalado no servidor para facilitar a assinatura; o A3 precisa de estudo técnico** (como o servidor usa um certificado que está numa máquina cliente). **Registrei a resposta (D-N787) e escrevi o estudo na nova seção 2.6.1.** A seção 2.6.1 traz uma **leitura minha do «instalado no servidor»** (para você corrigir) e **uma pergunta** (Q-MO01-1). **Nada foi aplicado ao dicionário.***

*Este é o **destino MO-01** do plano de concentração (documento 289): reúne o **motor de auditoria universal** (inventário nº 12), o **cofre de segredos** e o **assinador único**, que o dicionário trata como um só serviço de base. Absorve os documentos **276, 279, 280, 281, 282 e 283**. **A seção 2 é um resumo meu do que vale hoje** (o desenho dos documentos 282 e 283 vale sobre o 280; o 276 vale na parte do assinador e dos parâmetros); **o texto inteiro de cada documento está na seção «Origem»**, com a numeração original e **sem nenhuma palavra alterada**. Onde a origem e a seção 2 divergirem, **vale a seção 2**. O que está no dicionário foi **medido no dicionário da revisão 72**.*

# O que o motor faz

É o serviço de base que **todos os módulos usam e nenhum reimplementa**. Tem **três faces**:

1. **Auditoria universal.** Responde, para qualquer dado, **quem lançou, quando, quem alterou, o que mudou, de onde veio e o que ele provocou**, mesmo quando o autor é uma rotina automática. A trilha é **independente da tabela de origem** (apagar o registro não apaga o rastro), guarda **todas as alterações** e permite **restaurar** o que foi apagado. Cobre também as **transmissões** (nota, eSocial, Reinf, DCTFWeb, SPED, bancos, DeRE): o que foi enviado, o hash, a retificação e o retorno.
2. **Cofre de segredos.** Guarda **cifrado** o certificado A1, a senha, o Client Secret, o CSC e o CSRT de cada empresa. **A chave mestra fica fora do banco**, num serviço de chaves gerenciado. O segredo **nunca volta** em consulta, nem para o administrador.
3. **Assinador único.** **Nenhum módulo assina por conta própria**: todos pedem ao assinador, que escolhe o **certificado vigente** e o **perfil de assinatura vigente** (formato, algoritmo, canonicalização, elemento assinado), busca a chave no cofre, assina e **grava a evidência**. Recusa certificado vencido e alvo sem perfil na data.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor**. A auditoria é o nº 12 do documento 246; o **assinador e o cofre ainda não têm número próprio** no 246 (os registros 40 e 41 do 246 os citam como componente a inventariar). O percentual do nº 12 no 246 **não foi recalculado** desde a revisão 69 |
| **No dicionário** | **Aplicado** (revisões 68 a 71 e 73): **21 entidades** (seção 3), **9 delas cadastros mestres**, parâmetros com vigência e domínios |
| **Gerador de DDL** | Cobre as 21 entidades (revisão 73, PostgreSQL 16 sem erro) |
| **Perguntas em aberto** | **Nenhuma** (Q-MO01-1 e Q-MO01-2 respondidas em 07/12/2026; seção 4). O que falta é do meu lado: conferir a assinatura da NF-e e a procuração nas SEFAZ |
| **Decisões** | D-N752 a D-N754, D-N763 a D-N774, **D-N787, D-N788 e D-N789** (documento 14) |
| **O que não está pronto** | O **agente de assinatura do certificado A3** (estudo na seção 2.6.1, a decidir), os **gatilhos no banco** (requisito de infraestrutura), a **carga dos perfis de assinatura dos documentos fiscais, da Reinf e do SPED** (provisória até os manuais) e a **carga inicial do catálogo de relações e de famílias** (seção 3.3), que **não foi feita** |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

## 2.1 Autoria e histórico completo

- **Nenhuma coluna de autoria nas tabelas.** As quatro colunas do documento 280 (`Criado_Em`, `ID_Agente_Criacao`, `Alterado_Em`, `ID_Agente_Alteracao`) **foram retiradas** (Q282-1). «Criado por», «alterado por último» e «número de alterações» são **leituras da trilha**, nunca fonte da verdade.
- **Dois registros imutáveis:** `Mov_Auditoria_Evento` (um evento por ação, com **número da alteração do registro**, **rótulo do registro na hora**, **nome do autor na hora**, evento de correlação e de causa, motivo, aprovação da Régua, hash encadeado) e `Mov_Auditoria_Alteracao` (uma linha por campo, com valor anterior e novo; **a exclusão grava a imagem completa antes de apagar**, na mesma transação).
- **O autor pode ser um agente.** `Cad_Usuario` tem tipo de agente (pessoa, rotina interna, integração, Motor de Regras, importação, portal), **responsável** pelo agente que não é pessoa e **«em nome de»** no evento: «quem lançou?» sempre tem resposta.
- **Independência.** O registro auditado é referenciado por **texto (entidade e identificador), sem chave estrangeira**. **Só a regra de guarda apaga** linha de auditoria. A trilha é gravada pela camada de persistência **na mesma transação**; a alteração **por fora do sistema** é coberta por **gatilhos no banco como segunda rede** (Q282-2), e o acesso direto ao banco de produção só por conta registrada.
- **Inviolabilidade.** Cada evento leva o **hash do anterior**, por empresa, com conferência periódica.
- **Nível, motivo e guarda são parâmetros com vigência** (D-N752): `auditoria_nivel_trilha` (inicial `campo` para tudo; `nenhum` nas cinco tabelas técnicas que já são o próprio registro; `cabecalho` no cofre), `auditoria_exige_motivo` (estorno, cancelamento, reabertura, substituição de vigência, exclusão, restauração e reversão) e `auditoria_prazo_guarda_meses` (60, provisório).

## 2.2 Rastreabilidade como grafo

- **Nó** = um registro; **aresta** = «este veio daquele», com a natureza da relação (`origem_do_dado`, `gera`, `calcula`, `estorna`, `substitui`, `retifica`, `agrupa`, `rateia`, `comprova`, `transmite`, `decide`) e a parte do valor que veio. Um nó tem **vários pais e vários filhos**; **não há nível fixo**.
- **`Mov_Rastreio_Vinculo` é a única fonte do grafo** e **grava a aresta na hora**, com rótulo e módulo das duas pontas. **Quem grava é o motor, não o módulo**, a partir do catálogo `Cad_Rastreio_Relacao` (módulo novo só é aceito com as relações no catálogo). **Desfazer é gravar** uma aresta de desfazer: a original nunca é editada.
- **Consulta:** precedentes, dependentes ou ambos; lista **todos os caminhos** entre dois nós; marca **ciclo**; profundidade máxima por caminho (`rastreio_profundidade_maxima`, 10, provisório).
- **Permissão por nó:** o nó sem permissão aparece como «registro de outro módulo, sem permissão» e **bloqueia só o seu caminho**. O `Acesso_Total` (campo do perfil) vê tudo, **mas toda consulta fica registrada** em `Mov_Auditoria_Consulta`.

## 2.3 Transmissão independente dos módulos

- **Cada envio é uma linha imutável** (`Mov_Transmissao_Registro`, com hash do que **saiu**, depois da assinatura, certificado, ambiente, tentativa, envio anterior e recibo referenciado) e **cada resposta é outra linha** (`Mov_Transmissao_Retorno`); as críticas ficam em `Mov_Transmissao_Ocorrencia`. **Nada é atualizado**: o resultado vem do último retorno.
- **O motor grava as linhas** na mesma transação em que o módulo muda o estado; **os módulos não ganham campo novo** e o motor **confere** o hash e o recibo do módulo contra o que gravou, alertando se divergir.
- **Catálogo por família** (`Cad_Transmissao_Familia`: onde estão hash, recibo, envio anterior e resultado em cada módulo) e **mapa de resultados** (`Cad_Transmissao_Resultado_Mapa`: traduz o resultado de cada família para o comum: aguardando, aceita, aceita com ocorrência, recusada, falha de comunicação, expirada, duplicada).
- **Recusa** fica pendente até alguém tratar (o tratamento é evento da trilha); **a correção é sempre um envio novo** que aponta para o anterior. **DeRE** entra por esta estrutura sem esperar o manual.
- **Guarda do transmitido:** segue `Cad_Obrigacao_Guarda_Arquivo` (5 anos da última transmissão aceita, reiniciado a cada retificação, suspenso em fiscalização).

## 2.4 Restauração do que foi apagado (documento 283)

**Três operações, uma regra: restaurar é um ato novo, nunca apagar a história.** (1) **Restaurar registro apagado**, com o **mesmo identificador**, que nunca é reaproveitado; (2) **reverter alteração** (voltar a uma `Sequencia_Registro` anterior); (3) **reverter operação** (tudo o que uma tela, lote ou importação fez, achada pelo evento de correlação, e, se o usuário quiser, o que ela provocou, pela cadeia de causa).

Regras R1 a R11, em resumo: **passa pelas mesmas regras da criação** (ninguém restaura para escapar de bloqueio); **pai antes do filho**; **simulação obrigatória** do impacto antes de executar; **o que saiu do ERP não volta** (a transmissão não é desfeita: o ERP avisa que cabe retificação); **permissão por módulo, motivo obrigatório e aprovação da Régua** (parâmetro; inicial: exigida nos módulos fiscal, contábil e folha); **dado sensível volta cifrado**; **dicionário que mudou** é tratado pela versão gravada no evento; **prazo** igual à guarda (`auditoria_restauracao_prazo_dias`, 1.825, provisório); restaurar grava de novo as arestas. **A correção normal continua sendo o estorno e a nova versão.**

## 2.5 Cofre de segredos (documentos 284 a 286, nas revisões 70 e 71)

- `Cad_Cofre_Segredo` guarda cada segredo **cifrado** (AES-256-GCM, vetor e versão da chave de dados). **Cada empresa tem uma chave de dados**, cifrada pela **chave mestra, que fica num serviço de chaves gerenciado (KMS com HSM)**, fora do banco (requisito de infraestrutura, documento 31). Quem tem acesso ao banco **não decifra**.
- **O segredo nunca volta** (nem para o administrador); o assinador o decifra **só em memória**. **Cada uso gera evento** (`usar_segredo`, sem o valor); troca, rotação e revogação são `gerir_segredo`, com motivo obrigatório. A trilha do cofre registra **que** mudou, nunca o conteúdo.
- **Não sobra campo de «onde está o segredo» em texto:** Fase 0 (CSC e CSRT da NFC-e e Client Secret), Tesouraria (canal bancário) e Contabilidade e Fiscal (PFE e Integra Contador) apontam para o cofre.
- **Vencimento ativo do certificado:** parâmetros `certificado_aviso_dias` (60, 30, 15 e 7) e `certificado_bloquear_vencido` (sim); **o assinador recusa certificado vencido em todo uso**.

## 2.6 Assinador único (documentos 276 e 277)

- **O certificado já era único** (`Cad_Certificado_Digital` e `Cad_Certificado_Digital_Uso`, Fase 8). O que faltava era o **«como assinar»**, que muda por documento: **XML assinado dentro do documento**, **arquivo `.p7s`** (SPED, DES-IF, LCDPR) e **mTLS** (webservices e bancos; não assina, autentica a conexão).
- **Três entidades:** `Cad_Assinatura_Perfil` (como assinar, com vigência), `Cad_Assinatura_Perfil_Alvo` (qual perfil vale para qual alvo, com vigência) e `Mov_Assinatura` (evidência imutável: certificado, perfil, alvo, hash do conteúdo, resultado), mais `Cad_Procuracao_Perfil_Esocial` (perfis 1 a 9 da procuração do eSocial).
- **Regras:** sem perfil vigente na data, o assinador **recusa** (nunca assina com padrão escondido); **não decide o conteúdo, só assina** (a validação fica no módulo); a chave e a senha ficam no cofre; o PAA do CT-e só é guardado (o ERP não o implementa); **assinatura de contrato** (Lei 14.063) **não passa por aqui**.
- **Algoritmo do eSocial: decidido e validado** no Manual do Desenvolvedor v1.16 (documento 277): XML enveloped, **RSA-SHA256**, digest SHA-256, C14N 1.0, só o certificado do assinante, ICP-Brasil A1 ou A3. **As duas bibliotecas abertas que discordavam (SHA-1 e SHA-256) não valem como fonte.** Os perfis dos demais alvos seguem **provisórios** até os manuais de cada um (SHA-1 permanece `provisorio`).
- **Dois atores no eSocial:** o certificado de **transmissão** (TLS mútuo) e o de **assinatura do evento** (do declarante ou de um procurador com perfil).

### 2.6.1 Certificado A1 e A3 (sua resposta de 07/12/2026, D-N787)

**Sua resposta, como registrei:** **(A1)** o certificado fica **salvo no banco com criptografia, com a senha também criptografada, e instalado no servidor para facilitar a assinatura**; **(A3)** é preciso **ver tecnicamente** como o ERP, que roda no servidor, **acessaria a máquina cliente** onde está o certificado, já que essa máquina **não é o servidor**.

**A1: o que o dicionário já faz, e uma leitura minha (corrija se errei).** O cofre (`Cad_Cofre_Segredo`) já guarda o arquivo do certificado e a senha como **dois segredos cifrados**, e o assinador os usa no servidor: **isso é o que você descreveu.** O ponto é o «**instalado no servidor**». **Leio assim:** o assinador **carrega o certificado do cofre na memória do servidor no momento de assinar** (com um cache curto no processo, para não decifrar a cada nota) e **não o instala no repositório de certificados do sistema operacional**. **Razões:** (1) cada empresa tem o seu certificado e ele **renova todo ano**: instalar no sistema operacional exigiria alguém instalar e remover em cada servidor a cada renovação; (2) a chave instalada no sistema operacional fica **fora do cofre**, e o desenho de hoje não deixa segredo fora dele; (3) o servidor pode ser **mais de um** (balanceamento) e o cofre serve todos. **Se você quiser mesmo instalar no sistema operacional do servidor, é possível**, mas aí a chave sai do cofre e a regra «o segredo nunca volta» deixa de valer para esses certificados. **Recomendo a leitura da memória.** Se o framework for .NET (decisão D-12, ainda aberta), o carregamento em memória, sem gravar a chave em disco, existe no próprio X509Certificate2 (conferir na implantação).

**A3: o fato que define tudo.** No A3 a chave privada **nasce dentro do token ou cartão e nunca sai dele**. Para assinar, é preciso **o token ligado numa máquina e o PIN digitado**. **O servidor em nuvem não enxerga esse token.** Logo, o ERP **não pode assinar sozinho** com A3: alguém, em algum lugar, precisa ter o token. Há **quatro caminhos**:

| Caminho | Como funciona | O que cabe | Limite |
|---|---|---|---|
| **(a) Agente local na máquina cliente** | Um programa pequeno (serviço) instalado na máquina que tem o token. Ele **abre uma conexão de saída** para o ERP (a máquina cliente não abre porta). O ERP **monta e canonicaliza o XML, calcula o resumo (digest) do bloco assinado e manda só esse resumo**; o agente **assina o resumo com a chave do token** (PKCS#11) e devolve; o ERP monta o XML assinado. **A chave e o PIN não saem da máquina.** É o modelo dos assinadores em nuvem que usam «agente desktop» (li a documentação de um, que roda em Windows, detecta o token, lista os certificados e assina localmente) | Assinar **XML dos documentos fiscais, eventos do eSocial e da Reinf, arquivos** | A **máquina precisa estar ligada, com o token e o agente rodando, e o PIN informado**: **não assina de madrugada nem em lote sem ninguém**. Um agente comprometido, com o token ligado, **assina o que o ERP pedir**: precisa de limites (abaixo) |
| **(b) Certificado em nuvem (A3 guardado num HSM da autoridade certificadora)** | A chave fica no HSM da AC; o titular se autentica (senha, aplicativo ou biometria) e a assinatura volta pronta. **Não há token nem agente** | Assinatura em que **o titular está presente** | A documentação que li descreve a **autenticação a cada assinatura**; **não diz** se existe credencial de longa duração para rotina automática, nem se serve para a conexão **TLS mútua** com os webservices. **A conferir com o fornecedor** |
| **(c) HSM próprio (ou do provedor de nuvem) com certificado A3 em HSM** | O certificado é emitido **dentro de um HSM** que o servidor acessa pela rede (PKCS#11). **Assina sem ninguém presente** | **Tudo, inclusive lote** | **Custo e operação** de um HSM; o dicionário já prevê o `Local_Guarda` = `hsm` |
| **(d) Ter também um A1** | A empresa pode **ter os dois**: o A3 para o que exige presença e **um A1 para as rotinas automáticas**, ou **usar o A1 de um procurador** (a Mlegate, com procuração eletrônica no e-CAC; seção 2.6.2) | Todo o automático (nota, eSocial, Reinf, SPED, bancos) | Custo de um segundo certificado; **é a saída mais simples** |

**A conexão TLS mútua é um problema à parte.** Nos webservices (NF-e, eSocial, Reinf, bancos) o certificado **autentica a conexão**, e isso exige a chave **durante o aperto de mão TLS**: **um servidor em nuvem não consegue fazê-lo com a chave que está num token em outra máquina**. Com A3, só há duas saídas: **a chamada passa pelo agente da máquina cliente** (perde a automação) ou **usa-se outro certificado para o transporte** (um A1, caminho d, ou o HSM, caminho c). **O documento 277 já separa os dois atores do eSocial** (certificado de **transmissão** e certificado de **assinatura do evento**, que pode ser de um procurador), o que ajuda: o A1 transmite e o A3 assina só onde a regra pedir. **Sua informação de 07/12/2026 resolve a transmissão** (seção 2.6.2): a SEFAZ aceita transmitir com certificado de outro titular se houver procuração eletrônica no e-CAC. **A assinatura é outro ponto** (seção 2.6.2).

**Como o agente (caminho a) seria, se for escolhido** (**proposta minha, nada aplicado**):

1. **Cadastro do agente:** cada máquina com token se registra com um par de chaves próprio e **um responsável aprova o registro** (a máquina vira um agente do tipo `rotina_interna`, com responsável, como no desenho da trilha). O agente **lista os certificados do token** (só a impressão digital e o titular) e o ERP **confere o CNPJ ou o CPF do titular** com o da empresa.
2. **Solicitação de assinatura:** uma fila no ERP: o módulo pede ao assinador, o assinador vê que o certificado é A3 e **coloca o pedido na fila do agente**, com validade curta. O agente busca (conexão de saída), **mostra o que vai assinar** (alvo, empresa, quantidade) e assina com o PIN que o usuário digitou na máquina (**o PIN nunca vai para o ERP**).
3. **Resposta:** o agente devolve a assinatura do resumo; o ERP monta o XML, grava `Mov_Assinatura` (como em qualquer assinatura) e envia.
4. **Limites contra abuso (parâmetros com vigência):** só assina **alvos com perfil vigente**; **teto de assinaturas por minuto**; **janela de horário**; **só o resumo trafega** (o conteúdo fiscal não sai do ERP); toda assinatura **registrada nos dois lados** (ERP e agente); agente **revogável** pelo responsável.
5. **Se o token sumir** (desligado, PIN pendente, máquina fora do ar): o pedido **expira**, o módulo recebe a ocorrência «assinatura A3 indisponível» e a **fila de tratamento** da transmissão mostra o que ficou pendente.

**O que o dicionário ganharia (estimativa minha, a medir pelo programa de auditoria depois de aplicar):** **2 entidades novas**: `Cad_Agente_Assinatura` (a máquina: empresa, nome, chave pública, versão, última conexão, situação, responsável) e `Mov_Assinatura_Solicitacao` (a fila: certificado, agente, resumo, validade, resultado), **mais 3 ou 4 parâmetros com vigência** (validade do pedido, teto por minuto, janela de horário). **`Mov_Assinatura` continua como a evidência.** **Nada disso entra antes do seu «consolidar».**

**O que li para escrever isto** (limites): a documentação de um assinador com agente desktop (roda em Windows 11, detecta o token, assina localmente e o PIN não trafega; **não descreve** o que o servidor envia) e uma página sobre certificado em nuvem (a chave fica no HSM da AC; autenticação a cada assinatura; **não trata** de TLS mútua nem de rotina sem usuário). **Os detalhes de cada caminho precisam ser confirmados com o fornecedor escolhido**; **não testei nada com token**.

### 2.6.2 Certificado de procurador: transmissão (e assinatura) por outro titular (sua informação de 07/12/2026, D-N788)

**O que você informou:** **a SEFAZ aceita a transmissão com outro certificado, que não seja o da empresa, desde que exista procuração eletrônica registrada no e-CAC.**

**Por que isto importa para a Mlegate.** Como a Mlegate faz BPO contábil e financeiro, **um único A1 da Mlegate (e-CNPJ), com procuração de cada cliente, pode transmitir por todos eles**. Isso tira o A3 do caminho **da transmissão**: o certificado A3 do cliente deixa de ser necessário para o **TLS mútuo**, que era o ponto que um servidor em nuvem não consegue fazer com token em outra máquina. **O certificado de transmissão e o de assinatura são dois papéis** (o documento 277 já os separa no eSocial).

**O que o dicionário já tem para isto:**

| Peça | Onde | Situação |
|---|---|---|
| **A procuração** | `Cad_Procuracao` (Fase 8): `Forma` inclui `eletronica_ecac`, `Numero_Registro` («cartório ou protocolo do e-CAC»), outorgante, outorgado, vigência, revogação | **Existe** |
| **Os perfis da procuração no eSocial** | `Cad_Procuracao_Perfil_Esocial` (perfis 1 a 9) | **Existe** |
| **A regra «titular diferente do da empresa»** | `Cad_Certificado_Digital.Cnpj_Titular`: «tem de ser o da empresa, ou haver procuração vigente; divergência é ocorrência» | **Existe como regra de texto** |
| **Quem usa a procuração hoje** | `Cad_Autoridade_Fiscal_Credencial`, `Cad_Integra_Contador_Configuracao`, `Mov_Dctfweb_Declaracao`, `Mov_Simples_Apuracao`, `Mov_Dfe_Distribuicao`, `Cad_Empresa_Responsavel` | **Existe** (cada um aponta a procuração) |
| **O certificado do procurador no eSocial** | `Mov_Assinatura.ID_Certificado`: «o do declarante ou o do procurador, dentro do cofre dele» | **Existe** |

**O que faltava (aplicado na revisão 73, D-N790).** O assinador escolhe o certificado pela **empresa** e pelo **uso**, mas **`Cad_Certificado_Digital_Uso` não diz para qual empresa o certificado vale nem por qual procuração**. Com um A1 da Mlegate valendo para vários clientes, isso precisa ser dito **por linha**:

| Acréscimo | O que faz |
|---|---|
| **`Cad_Certificado_Digital_Uso.ID_Empresa_Representada`** (referência à empresa) | A empresa **em nome da qual** o certificado transmite ou assina nesta linha |
| **`Cad_Certificado_Digital_Uso.ID_Procuracao`** (referência, opcional) | A procuração que autoriza. **Obrigatória** quando o CNPJ do titular do certificado **não é** o da empresa representada; o assinador **confere** que a procuração está **vigente na data**, não foi **revogada** e **cobre o uso** |
| **`Cad_Certificado_Digital_Uso.Papel`** (`transmissao`, `assinatura`, `transmissao_e_assinatura`) | **O papel** que o certificado tem naquela linha |
| **Parâmetro com vigência** `certificado_terceiro_aceito` (chave: o alvo; valor: se aceita certificado de terceiro **na transmissão** e **na assinatura**; fonte e data) | **Cada autoridade diz o que aceita**, sem travar no código (D-N752) |

**Valor inicial proposto para o parâmetro** (**provisório**; a fonte de cada linha é o que está dito abaixo): **eSocial, Reinf, DCTFWeb e Integra Contador**: transmissão **sim** e assinatura **sim**, **com procuração do e-CAC** (o eSocial está no Manual do Desenvolvedor v1.16, documento 277; os outros pela mesma procuração, **a conferir**). **NF-e, NFC-e, CT-e e MDF-e**: transmissão **sim** (**sua informação**) e assinatura **não** (**ver o que não confirmei**, abaixo). **Bancos**: **não** (o certificado do banco é da empresa e do canal; a procuração do e-CAC não vale para banco).

**Contagem (estimativa minha, confirmada pelo programa de auditoria na revisão 73):** **+3 campos e +2 FK** em uma entidade existente, **nenhuma entidade nova** e **+1 valor** no domínio `parametro_vigente`, com as linhas de carga.

**O que não consegui confirmar (a conferir por fonte oficial, do meu lado):**

1. **A assinatura do XML da NF-e.** A única fonte que achei é uma página de **suporte de um fabricante de software** (a rejeição 213): ela diz que o **CNPJ-base do certificado tem de ser o do emitente**. **Não é o manual**, e **não diz** se a procuração muda isso. Se valer para a **assinatura**, o certificado de procurador serve **só para transmitir**, e a assinatura da NF-e continua precisando do certificado **da própria empresa** (A1, ou A3 pelo agente local).
2. **O e-CAC é o portal da Receita Federal.** A procuração eletrônica dele vale, **que eu saiba**, para os serviços da **Receita** (eSocial, Reinf, DCTFWeb, Integra Contador). **Para a SEFAZ**, não achei fonte e **pode haver cadastro próprio de procuração em cada SEFAZ**. **Confio na sua informação** e **proponho confirmar no Manual de Orientação do Contribuinte (MOC) da NF-e e no manual de cada SEFAZ** em que a Mlegate emite.
3. **O CT-e, o MDF-e e a NFS-e** (cada prefeitura ou o padrão nacional) **não foram vistos**.

**Efeito no estudo do A3 (seção 2.6.1):** **a transmissão deixa de depender do token**, e o agente local fica **só para assinar** o que a regra exigir com o certificado da empresa. **Se a empresa tiver A1, nada disso é preciso.**

## 2.7 Tudo que tem validade é parâmetro (D-N752, documento 276)

Regra permanente: **tudo que tem validade fica como parâmetro com vigência, nunca no código, no texto da regra ou em enumeração fixa**. Mecanismo: listas de códigos em `Cad_Classe_Sistema` com vigência por valor; condições no Motor de Regras com vigência; **valores, datas e limites em `Cad_Parametro_Vigente`**; a vigência se compara com a **data de referência do fato**; **sem linha vigente a validação falha com ocorrência**. `Cad_Calendario_Transicao` **fica ao lado** (Q276-2 a). As enumerações de código oficial viram domínios **em ondas por módulo** (Q276-1 b; a primeira onda foi `Tipo_Jornada` e `Tempo_Parcial`).

## 2.8 O que cada documento deixou de valer

| Origem | O que **vale** | O que foi **substituído ou superado** |
|---|---|---|
| **276** | Regra D-N752; `Cad_Parametro_Vigente`; assinador único (seção 6.2) | O algoritmo do eSocial «sem decidir» (superado pelo 277); o item 5 da seção 5 (corrigido na versão 4) |
| **279** | Método de medição do dicionário (programa de auditoria) | Nada; é uma medição de uma data (revisão 68). **Os totais de hoje estão no documento 290** |
| **280** | Agente automático; trilha de alteração; ações e canais; parâmetros; inviolabilidade; permissão e `Acesso_Total`; `Mov_Auditoria_Consulta` | **As quatro colunas de autoria**, o «nível 1» lido da origem, a «cadeia» da consulta, o **registro único editável de transmissão** e as perguntas Q280-1 a Q280-11 (reescritas no 282) |
| **281** | A correção que originou o catálogo por família; a guarda pelo `Cad_Obrigacao_Guarda_Arquivo` | As opções A, B e C (substituídas pela seção 4 do 282) |
| **282** | **Tudo** (versão 2 da auditoria): histórico completo, grafo gravado, transmissão independente, guarda | Nada |
| **283** | Restauração (R1 a R11) e o exemplo da transmissão independente | Nada |

# 3. O que está no dicionário e o que não está

## 3.1 As 21 entidades (medidas na revisão 73)

| Entidade | Onde | Campos | FK | Mestre | Papel |
|---|---|---|---|---|---|
| `Mov_Auditoria_Evento` | Fase 0, seção 43 | 25 | 10 | não | Um evento por ação, com hash encadeado |
| `Mov_Auditoria_Alteracao` | Fase 0, seção 43 | 6 | 1 | não | Uma linha por campo e por evento |
| `Mov_Auditoria_Consulta` | Fase 0, seção 43 | 10 | 1 | não | Quem consultou o rastreio ou a simulação |
| `Cad_Rastreio_Relacao` | Fase 0, seção 43 | 14 | 1 | sim | Catálogo: quais campos geram aresta |
| `Mov_Rastreio_Vinculo` | Fase 0, seção 43 | 16 | 4 | não | Arestas do grafo, gravadas na hora |
| `Cad_Parametro_Vigente` | Fase 0, seção 42 | 15 | 1 | sim | Parâmetros com vigência |
| `Cad_Cofre_Segredo` | Fase 0, seção 44 | 16 | 4 | sim | Segredo cifrado |
| `Cad_Dado_Sensivel` | Fase 0 | 11 | 2 | sim | Lista única do que é mascarado |
| `Mov_Acesso_Dado_Sensivel` | Fase 0 | 8 | 2 | não | Acesso a dado sensível (existia) |
| `Cad_Certificado_Digital` | Fase 8 (documento 21) | 16 | 6 | não | Certificado, com referências ao cofre |
| `Cad_Certificado_Digital_Uso` | Fase 8 | 9 | 4 | não | Para que serve cada certificado, em nome de quem e com que papel (revisão 73) |
| `Cad_Assinatura_Perfil` | Fase 8, seção 20 | 16 | 4 | sim | Como assinar |
| `Cad_Assinatura_Perfil_Alvo` | Fase 8, seção 20 | 7 | 2 | sim | Qual perfil vale para qual alvo |
| `Mov_Assinatura` | Fase 8, seção 20 | 9 | 4 | não | Evidência de cada assinatura |
| `Cad_Procuracao_Perfil_Esocial` | Fase 8, seção 20 | 3 | 2 | não | Perfis 1 a 9 da procuração |
| `Mov_Transmissao_Registro` | Contabilidade e Fiscal (documento 10) | 30 | 13 | não | Cada envio (imutável) |
| `Mov_Transmissao_Retorno` | Contabilidade e Fiscal | 11 | 3 | não | Cada resposta (imutável) |
| `Mov_Transmissao_Ocorrencia` | Contabilidade e Fiscal | 9 | 1 | não | Críticas de cada resposta |
| `Cad_Transmissao_Familia` | Contabilidade e Fiscal | 13 | 0 | sim | Catálogo de famílias |
| `Cad_Transmissao_Resultado_Mapa` | Contabilidade e Fiscal | 9 | 1 | sim | Resultado local para o comum |
| `Cad_Obrigacao_Guarda_Arquivo` | Contabilidade e Fiscal | 13 | 2 | sim | Prazo de guarda do transmitido (existia) |

**Soma: 266 campos e 68 FK** (263 e 66 na revisão 72). As entidades `Cad_Usuario` (tipo de agente, nome do agente e responsável) e `Cad_Perfil` (`Acesso_Total`) também foram alteradas e **não** estão na tabela (existiam). Os **domínios** do motor (`tipo_acao_auditoria`, `canal_acao_auditoria`, `tipo_relacao_rastreio`, `tipo_transmissao`, `motivo_retificacao_transmissao`, `tipo_segredo_cofre`, `formato_assinatura`, `algoritmo_digest_assinatura`, `algoritmo_assinatura`, `canonicalizacao_assinatura`, `alvo_assinatura`, `perfil_procuracao_esocial`) estão em `Cad_Classe_Sistema`.

## 3.2 Parâmetros com vigência do motor

`auditoria_nivel_trilha`, `auditoria_exige_motivo`, `auditoria_prazo_guarda_meses`, `rastreio_profundidade_maxima`, `auditoria_restauracao_prazo_dias`, `auditoria_restauracao_exige_aprovacao`, `certificado_aviso_dias`, `certificado_bloquear_vencido` e `certificado_terceiro_aceito` (revisão 73; chave = uso do certificado; 8 linhas provisórias). **Todos com valor inicial meu (provisório)**; o prazo de guarda por tipo (nota, folha, eSocial, Reinf) **depende do contador**.

## 3.3 O que não está no dicionário

| Item | Situação |
|---|---|
| **Gatilhos no banco** (segunda rede da trilha, Q282-2) | **Requisito de infraestrutura**, não é entidade; entra no desenho da implantação (documento 31) |
| **Agente de assinatura para certificado A3** | **Estudo na seção 2.6.1** (quatro caminhos e a proposta do agente); **não aplicado**; **Q-MO01-1 aprovada** (D-N789): o agente **espera um caso real de A3** |
| **Certificado de procurador** (`ID_Empresa_Representada`, `ID_Procuracao`, `Papel` e o parâmetro `certificado_terceiro_aceito`) | **Aplicado na revisão 73** (Q-MO01-2, D-N789 e D-N790), com a carga **provisória** de 8 linhas (seção 2.6.2) |
| **Carga dos perfis de assinatura** | Só o perfil do **eSocial** (validado) e o de transporte; os de NF-e, CT-e, MDF-e, NFS-e, Reinf, SPED, DES-IF e LCDPR seguem **provisórios** até os manuais |
| **Carga do catálogo de relações e de famílias** | O documento 280 previa gerar o catálogo inicial **por script a partir do dicionário**; **a carga da revisão 69 foi só de domínios e parâmetros** (5 domínios, 6 valores de `parametro_vigente` e 20 linhas de `Cad_Parametro_Vigente`): **as linhas de `Cad_Rastreio_Relacao` e de `Cad_Transmissao_Familia` não foram carregadas** |
| **Mapa de resultados por família** | **Provisório**, fechado módulo a módulo na onda de cada um |
| **Prazos de guarda por tipo** | **Contador** (ainda sem pergunta no 188) |
| **DeRE (entidade da declaração)** | Fica para depois do manual oficial (Q198-12) |
| **Dado migrado de outro sistema** | Entra **sem histórico anterior** (a trilha começa na migração) |

# 4. Perguntas

**Nenhuma aberta.** Respondidas em 07/12/2026 («seguir com as recomendações», D-N789):

| Id | Pergunta | O que fica decidido |
|---|---|---|
| **Q-MO01-1** | Certificado A3 | **(1)** O **A1 é o padrão** de tudo o que roda sozinho (nota, eSocial, Reinf, SPED, bancos). **(2)** Quando a empresa **só tiver A3**, a transmissão usa o **A1 da Mlegate como procurador** (seção 2.6.2) ou um **A1 da própria empresa**, e o **agente local** fica **só para a assinatura** que exigir o token da empresa. **(3)** O **desenho do agente fica para quando houver um caso real**; o HSM só se o volume justificar. **Não entra nada no dicionário por esta pergunta** |
| **Q-MO01-2** | Certificado de procurador no dicionário | **`Cad_Certificado_Digital_Uso` ganha `ID_Empresa_Representada`, `ID_Procuracao` (obrigatória quando o titular não é a empresa) e `Papel`**, e **entra o parâmetro `certificado_terceiro_aceito`** (por alvo, com vigência), com o valor inicial da seção 2.6.2 e a **carga provisória**. **Aplicada na revisão 73** (+3 campos, +2 FK e +1 valor em `parametro_vigente`, medidos; D-N790) |

**Anteriores, já respondidas:** a pergunta à TI («A1 ou A3?») e a informação sobre a procuração no e-CAC (D-N787 e D-N788). **Pedido que não bloqueia:** os manuais de assinatura dos documentos fiscais, da Reinf e dos arquivos SPED, para validar a carga dos perfis.

**Do meu lado (sem pergunta para você):** conferir a **assinatura da NF-e** no MOC e a **procuração** no manual de cada SEFAZ em que a Mlegate emite, para fechar a carga do parâmetro `certificado_terceiro_aceito`.

**Leitura minha para você corrigir (seção 2.6.1):** «instalado no servidor» = **carregado do cofre na memória do servidor ao assinar**, e não instalado no sistema operacional.

# 5. Fontes e limites

- **Fontes:** os documentos de origem abaixo; o Manual de Orientação do Desenvolvedor do eSocial v1.16 (lido no documento 277); o dicionário da revisão 73 (medido por programa).
- **Fontes do estudo do A3 (versão 2):** a documentação de um assinador com agente desktop (documentacao.senior.com.br, ativação do agente desktop) e o artigo da Tecnospeed sobre certificado em nuvem (blog.tecnospeed.com.br/certificado-digital-na-nuvem), lidos em 07/12/2026. **São material de fornecedor, não norma**; o que eles não dizem está marcado como «a conferir».
- **Limites herdados:** os nomes dos domínios e das enumerações são **meus e provisórios**; os 5 anos de guarda são os do Motor de Regras, **não um prazo legal verificado**; **o volume** da trilha por campo, das arestas e dos envios é grande e a contenção (partição, guarda) é decisão de infraestrutura; a alteração **por fora do sistema** só é pega se houver gatilho no banco.
- **O que não li inteiro** (do documento 281, seção 2): o 250 fora do desenho, o 252 e o 259 restantes, o 188 e o 167.
- **Os documentos 284, 285 e 286** (consolidações das revisões 69 a 71, que aplicaram o cofre e a trilha) **estão no registro de revisões (R3)**; a seção 2.5 resume o que eles aplicaram, a partir do dicionário.
- **Nada foi alterado nos documentos de origem.** Os originais continuam onde estão até você conferir este destino.

# Origem: documento 276

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026. *

## Tudo que tem validade vira parâmetro, e um assinador único — Documento 276

*Você respondeu a **Q275-1** com uma **regra permanente**: **tudo que tem validade fica como parâmetro com vigência, nunca travado no código, e o que estiver travado muda**. E respondeu a **Q275-2** pedindo que eu **confira se o assinador da nota fiscal, do eSocial, da DeRE e dos outros é o mesmo** e, se for, **deixe o assinador num lugar único**. **Este documento faz as duas coisas:** (1) **fixa a regra** e mostra **o que a varredura achou travado** e **como cada item passa a parâmetro**; (2) **mostra o resultado da conferência do assinador** e **propõe o serviço único**. **Nada entra no dicionário antes do seu «consolidar».**

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 68 (04/12/2026; documento 278; D-N762): `Cad_Parametro_Vigente` (documento 01, seção 42, com 104 linhas de carga), `ID_Parametro` no Motor de Regras, o serviço de assinatura único (documento 21, seção 20) e a conversão de `Tipo_Jornada` e `Tempo_Parcial` (primeira onda; as demais enumerações de código oficial ficam para as ondas seguintes, Q276-1 b). Onde este documento diz «nada aplicado», leia-se o estado anterior à revisão 68.*

*Versão 4 (04/12/2026): **corrige o item 5 da seção 5 e o D-N755** (documento 277, D-N756). **Li o MOS do S-2200 e do S-2206: a regra de jornada depende da data de admissão ou da alteração, não do fim da vigência do código.** **Contrato existente continua com 3 a 6; só o admitido de 01 a 15/12/2026 com 3 a 6 envia S-2206 (prazo 15/01/2027).** **O aviso `aviso_fim_vigencia_dominio_dias` sai.** **A seção 6.1 (item 4) e o pedido da seção 7 sobre o algoritmo do eSocial também ficam superados: o Manual do Desenvolvedor traz RSA-SHA256 (documento 277, seção 4).** **Nada aplicado.***

*Versão 3 (04/12/2026): **você disse que toda jornada tem vigência de início e fim e que isso resolve a troca dos tipos 3 a 6 pelos códigos 13 a 19** (D-N755). **A pergunta ao RH sobre as escalas saiu** (seção 5, item 5): **cada horário contratual, escala e turno já tem vigência no dicionário**, então **a troca é nova versão, não mapeamento manual**. **Nada aplicado.***

*Versão 2 (04/12/2026): **você respondeu «Q276-1 a 3 seguir com a orientação» (D-N754): as três recomendações estão aprovadas para o próximo «consolidar».** **Q276-1 (b):** conversão das enumerações de código oficial **em ondas** (`Tipo_Jornada` e `Tempo_Parcial` na primeira). **Q276-2 (a):** `Cad_Parametro_Vigente` **ao lado** de `Cad_Calendario_Transicao`. **Q276-3:** **serviço de assinatura único** (3 entidades e 5 domínios; carga dos perfis provisória). **Nenhuma pergunta aberta neste documento.** **Nada aplicado.***

## 1. Resumo

1. **Regra (D-N752).** **Valor, data, limite, lista de códigos ou algoritmo que pode mudar por lei, norma técnica ou decisão da empresa não aparece no código, nem no texto de uma regra, nem numa enumeração fixa.** Vira **parâmetro com vigência** (seção 2). **A vigência se compara com a data de referência do fato** (a do evento, do documento ou da competência), **nunca com a data de hoje**, para que o histórico se reproduza.
2. **Tinha coisa travada, sim** (seção 4). **O dicionário já parametriza quase tudo do lado fiscal** (calendário da transição, alíquotas, cargas com vigência). **O travado está em três lugares:** **(a)** **enumerações que espelham códigos oficiais** (varredura: **1.574 enumerações nos 14 documentos que consegui ler; pelo menos 145 espelham tabela ou lista oficial**; entre elas **`Tipo_Jornada` e `Tempo_Parcial`**); **(b)** **datas e limites escritos dentro do texto da regra** (**38 trechos** achados; os principais estão na seção 4.2); **(c)** **as conferências que eu mesmo propus** nos documentos 263 a 275 (listas de naturezas, datas, valores aceitos).
3. **Mecanismo (seção 3): reaproveita o que já existe.** **Listas de códigos** ficam em **`Cad_Classe_Sistema`** (um domínio, **vigência em cada valor**). **Condições** ficam no **Motor de Regras** (regra com vigência). **Valores, datas e limites** ficam numa **entidade nova e genérica, `Cad_Parametro_Vigente`** (uma linha por parâmetro, chave e vigência). **Uma entidade só para tudo isso, nunca uma por assunto.**
4. **Q275-1 aprovada e aplicada ao desenho** (seção 5): **`Tipo_Jornada` deixa de ser enumeração fixa** e vira **domínio `tipo_jornada_esocial` com vigência por código** (**13 a 19 a partir de 01/12/2026; 3 a 6 até 15/12/2026**); **`Tempo_Parcial` idem**; **as datas (23/11/2026, 01/12/2026, 16/12/2026) e os limites (25, 30, 26 horas) viram linhas de parâmetro**, não texto de regra; **a data de referência do S-2200 inclui a mudança de CPF**.
5. **Assinador (seção 6): o certificado já é único; o assinador não.** **O dicionário tem um cadastro único de certificado** (`Cad_Certificado_Digital` e `Cad_Certificado_Digital_Uso`, documento 21) **que todos os módulos já usam**. **Mas o *como assinar* não está desenhado em lugar nenhum** e **os formatos não são todos iguais**: **XML assinado dentro do documento** (documentos fiscais, eSocial, Reinf), **arquivo assinado inteiro em `.p7s`** (DES-IF, arquivos de escrituração) e **autenticação mTLS** (webservices e bancos). **Dentro do XML assinado, as duas bibliotecas abertas que li *discordam* no algoritmo do eSocial** (`esociallib`: SHA-1; `sped-esocial`: SHA-256), **o que confirma que o algoritmo tem de ser parâmetro com vigência.** **Proponho um serviço único de assinatura com perfis parametrizados** (3 entidades novas; seção 6).
6. **Q275-2:** **fica a opção (b)** (desenhar a leitura do histórico pelo webservice **depois** da transmissão e do certificado). **Este documento é o desenho do certificado e da assinatura** que ela esperava; **se você aprovar a Q276-3, a leitura do histórico passa a poder ser aberta** (documento 277).
7. **Aplicado: nada.** **Entra tudo no próximo «consolidar».**

## 2. A regra, em palavras simples

- **O que “tem validade”:** qualquer coisa que **comece ou acabe numa data**, **possa ser trocada por outro valor** ou **possa ganhar ou perder itens**: data de início ou fim de regra; **limite numérico** (horas, tamanho, quantidade de eventos por lote); **lista de códigos** (tipos, naturezas, classificações); **valor aceito** (ambiente, indicador); **algoritmo e formato** de assinatura; **alíquota e percentual**; **prazo** (dias de aviso, prazos legais).
- **O que não é validade** (continua enumeração): **estado do próprio ERP** (`ativo`, `vencido`, `montada`, `enviada`) e **escolhas de comportamento interno** que nenhuma norma externa controla. **Teste prático:** *“se uma lei, norma técnica ou o RH puder acrescentar, tirar ou trocar um valor, ele é parâmetro”*.
- **Como o texto de regra passa a ser escrito:** **“vale a regra `esocial_tempo_parcial_limite_horas` na data de referência”** e **nunca** “a partir de 23/11/2026, até 25 horas”. **A data e o número moram na linha do parâmetro**, com **fonte (norma, artigo, nota técnica)** e **situação do dado** (validado ou provisório).
- **Para aumentar ou diminuir um valor ou prazo:** **nova linha com nova vigência**, **sem mudar estrutura, sem mexer em código e sem apagar a linha antiga** (o histórico continua reproduzível).

## 3. Onde cada tipo de coisa mora

| O que é | Onde fica | Já existe? |
|---|---|---|
| **Lista de códigos** (tipos de jornada, naturezas barradas, tipos de rubrica) | **`Cad_Classe_Sistema`**, **um domínio por lista**, **vigência em cada valor** | **Sim.** É o padrão do dicionário (“um domínio novo é uma linha nova, nunca uma tabela nova”) e já é usado em `tipo_admissao_esocial`, `categoria_trabalhador_esocial`, `uso_certificado_digital` e outros |
| **Condição de uma regra** (“se X então Y”, com data) | **Motor de Regras** (`Cad_Motor_Regra`, critérios e resultado), **regra com vigência** | **Sim** (critérios `igual`, `diferente`, `em_lista`, `faixa`) |
| **Valor, data, limite ou prazo** (25 horas, 50 eventos, 01/12/2026) | **`Cad_Parametro_Vigente`** (seção 3.1) | **Não: entidade nova** |
| **Calendário da transição tributária** | **`Cad_Calendario_Transicao`** | **Sim, fica como está** (Q276-2) |
| **Algoritmo e formato de assinatura** | **`Cad_Assinatura_Perfil`** (seção 6), com os códigos em domínios de `Cad_Classe_Sistema` | **Não: entidade nova** |

### 3.1 `Cad_Parametro_Vigente` (nova; Fase 0, junto de `Cad_Calendario_Transicao`)

*Vigência: sim (versão própria, como as demais entidades versionadas).*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Parametro_Vigente** | *identificador* | — |
| **ID_Parametro_Vigente_Versao** | *identificador da versão* | Chave da versão, como nas demais (Fase 0, seção 2). |
| **ID_Parametro** | *referência (Cad_Classe_Sistema, domínio = parametro_vigente) — identidade* | **O nome do parâmetro** (por exemplo `esocial_tempo_parcial_limite_horas`). Domínio **aberto**: parâmetro novo é **linha nova**. |
| **Chave** | *código (até 60), opcional — identidade* | **Qualifica o parâmetro**: o código ao qual o valor se aplica (tempo parcial `1`, `2`, `3`) ou o item de uma lista (a natureza `119-8`). Vazio quando o parâmetro tem **um valor só**. **Lista = várias linhas do mesmo parâmetro, cada uma com a sua chave** (nunca uma lista dentro de um campo). |
| **Tipo_Valor** | *enumeração {inteiro, decimal, data, texto, booleano}* | O mesmo tipo em **todas** as linhas do mesmo parâmetro. **Só o campo de valor desse tipo pode estar preenchido.** (Enumeração de comportamento interno: não é validade.) |
| **Valor_Inteiro**, **Valor_Decimal**, **Valor_Data**, **Valor_Texto**, **Valor_Booleano** | *opcionais* | O valor. |
| **Fonte_Norma** | *texto* | **Norma, artigo, nota técnica ou decisão** que sustenta o valor (obrigatório; sem fonte o valor não entra como validado). |
| **Situacao_Dado** | *enumeração {validado, provisorio}* | Como no resto do dicionário. |
| **Vigencia_Inicio**, **Vigencia_Fim**, **Motivo_Vigencia** | *data, data, texto* | Padrão da Fase 0 (`Vigencia_Fim` sempre preenchida; `31/12/9999` quando aberta). |

**Regras.** (1) **Identidade = parâmetro + chave + vigência, sem sobreposição.** (2) **O motor lê o valor vigente na data de referência do fato**, não na de hoje. (3) **Sem linha vigente na data de referência, a validação falha com ocorrência clara** (“parâmetro sem valor na data”), **nunca assume padrão escondido** no código. (4) **Mudança = linha nova.** (5) **Cada parâmetro tem dono** (RH, fiscal, contábil, TI) **na descrição do domínio**, para saber quem atualiza.

**Ligação com o Motor de Regras.** **`Cad_Motor_Regra_Criterio` ganha um campo opcional `ID_Parametro`**, **alternativo ao `Valor` em texto**: quando preenchido, **o valor de comparação vem do parâmetro vigente** (e a lista, das linhas do parâmetro). **Assim a regra fica sem número e sem data no texto**, e quem muda o valor não mexe na regra. *(O desenho exato do campo é conferido no «consolidar».)*

## 4. O que a varredura achou travado

**Método.** **Li as 14 versões do dicionário que consigo abrir aqui** (documentos 01 a 13 e 21; os demais estão só no seu computador e **não entraram**) e **procurei** (1) enumerações que citam código oficial, (2) datas escritas dentro de regra. **É heurística:** **acho o que parece travado; o «consolidar» confirma um a um.** **Lembrete:** o dicionário é um **desenho**, não código; **“travado” aqui = o valor está escrito na regra ou na enumeração, e não numa linha de parâmetro**.

### 4.1 Enumerações que espelham códigos oficiais

| Documento | Enumerações | Candidatas (cita código, tabela, esquema ou norma) |
|---|---:|---:|
| 01 (Fase 0) | 198 | 9 |
| 03 (Compras) | 13 | 4 |
| 05 (CRM e Vendas) | 28 | 6 |
| 10 (Contabilidade e Fiscal) | 958 | 90 |
| 11 (Folha e RH) | 152 | 31 |
| 21 (Jurídico) | 58 | 5 |
| 02, 04, 06, 07, 08, 09, 12, 13 | 167 | 0 (nenhuma cita código oficial) |
| **Total** | **1.574** | **145** |

**Exemplos confirmados no documento 11:** **`Tipo_Jornada`** (`tpJornada`, valores 2 a 7 e 9), **`Tempo_Parcial`** (`tmpParc`, 0 a 3), **`Indicador_Cooperativa`** (`indCoop`, 0 a 3), **`Indicador_Desoneracao_Folha`** (`indDesFolha`, 0 a 2), **`Indicador_Apuracao`** (S-5011, 1 e 2), **`Existencia_Informacao`** (1 a 3). **No documento 10:** **`Tributacao_Lucro`** (1 a 7), **`Regime_Pis_Cofins`** (1 a 4), **`Tipo_Entidade`** (1 a 4), **`Indicador_Obra`**, **`Indicador_Nif`**, **`Codigo_Retorno`** e outras. **Contra-exemplo: já está certo** (domínio com vigência): `tipo_admissao_esocial`, `categoria_trabalhador_esocial`, `regime_previdenciario`, `uso_certificado_digital`, `parametro_transicao`.

**Tratamento.** **Cada uma vira um domínio de `Cad_Classe_Sistema`, com os mesmos valores** (o nome do valor no dicionário **não muda**; **o campo passa de enumeração a referência** e **ganha vigência por valor**). **Os 145 não precisam ser feitos de uma vez** (Q276-1).

### 4.2 Datas e limites escritos dentro da regra (principais, com o destino)

| Onde | O que está escrito | Vira |
|---|---|---|
| **11**, `Tipo_Jornada` / `Tempo_Parcial` (S-2200, S-2206) | **23/11/2026**; **25, 30 e 26 horas**; **12 x 36 sem tempo parcial** | **Parâmetro `esocial_tempo_parcial_limite_horas`** (chave 1, 2, 3) **e regra do Motor** com vigência (seção 5) |
| **11**, rubrica informativa dedutora; **01**, base da Receita | **23/11/2026** (NT 07/2026) | **Regra do Motor com vigência** (data na regra, não no texto) |
| **11**, PCD (`infoCota`) e `infoMesmoMtv` do S-2230 | **26/10/2026** | **Parâmetros de data** `esocial_infocota_fim_admissao` e `esocial_infomesmomtv_inicio` |
| **11**, S-1000 (`indSiafi`; `indOptRegEletron`) | **14/12/2026** (campo existe só depois); **02/2026** (campo proibido) | **Parâmetro “campo disponível desde” e “campo proibido desde”**, **chave = elemento** (`S-1000.indSiafi`) |
| **11**, `codIncCP` 23, 24, 27 e 28 | **14/12/2026** | Vigência no **domínio** do código |
| **11**, aprendiz 103; `ideEstabVinc`; `matricAnt` | **22/04/2024** | **Parâmetro de data** `esocial_vinculo_regra_2024_inicio` |
| **01** e **11**, estrangeiro (`tmpResid`) | **19/07/2021** | **Parâmetro de data** |
| **11**, DSR sobre hora extra (Tema 9 do TST) | **20/03/2023** | **Parâmetro de data** `tst_tema9_inicio` (**já com texto “a data é parâmetro”**; falta a linha) |
| **11**, FGTS (método do histórico) | **03/2024** | **Parâmetro de data** |
| **10**, Simples caixa (D-N106) | **até 12/2026** (rejeita caixa de 01/2027 em diante) | **Parâmetro de data** `pgdas_caixa_ultima_competencia` |
| **10**, EFD `IND_BENEFICIO` | **a partir de 01/2027** | **Parâmetro de data** |
| **10**, COSIF no ISS (DES-IF) | **10 dígitos desde 01/2025; 8 até 12/2024** | **Parâmetro de inteiro por vigência** (tamanho do código) |
| **10**, NFS-e e leiaute 2 (IBS/CBS) | **a partir de 01/01/2026** | **Parâmetro de data** (e a versão do leiaute escolhida pela data) |
| **10**, transporte aéreo (campos obrigatórios) | **a partir de 01/12/2026** | **Regra do Motor com vigência** |
| **10**, projeto de crédito automotivo | **valores com o ano no nome** (`projeto_aprovado_ate_2024`, `novo_projeto_aprovado_ate_2025`) | **Domínio com vigência**; **o ano sai do nome do valor** |
| **10**, `Exclusao_Icms_Iss_Ate_2032` | **campo com o ano no nome** | **Campo sem o ano** (`Exclusao_Icms_Iss_Transitoria`) **e o ano no calendário/parâmetro** |
| **10**, IVA-ST divulgado pela UF | **SP até 30/09/2026** | **Vigência** na linha da UF (já é cadastro) |
| **03** e **05**, Cadastro Centralizado (GTIN) | **a partir de 01/09/2027** | **Parâmetro de data** |

*A lista completa das 38 ocorrências (documento, linha e trecho) **eu entrego no «consolidar»**, junto com a decisão de cada uma.*

### 4.3 O que **eu** propus e estava travado (documentos 263 a 275)

| Onde | Item | Vira |
|---|---|---|
| **270**, conferências do S-1000 (RM1 a RM11) | **13 naturezas barradas** como empregador (119-8, 212-7, 228-3, 303-4, 310-7, 323-9, 324-7, 329-8, 402-2, 408-1, 409-0, 411-1, 412-0) | **Parâmetro-lista** `s1000_natureza_nao_empregador` (**13 linhas, chave = natureza**) |
| **270** | `classTrib` 70 só para a raiz 07752497; `classTrib` 85 só para o grupo 1; grupo 1 → 80, 85 e 99 | **Domínios com vigência** e **parâmetro-lista** por natureza |
| **270** | `indSiafi` só para as naturezas federais (101-5, 104-0, 107-4, 110-4, 113-9, 116-3, 125-2, 128-7, 131-7, 134-1, 201-1, 203-8); inscrição federal de 14 posições (101-5, 104-0, 107-4, 116-3, 134-1); `indDesFolha` e `indCoop` por natureza (103-1, 106-6, 124-4, 133-3; 214-3) | **Parâmetros-lista** (chave = natureza) |
| **270** | `dtTrans11096` **maior que 21/11/2005**; `tpAmb` **aceito = 1** | **Parâmetros** `esocial_dttrans11096_minima` e `esocial_tpamb_aceito` |
| **270**, **275** | **Data mínima 1890-01-01** (`TS_dt1890`); **CPFs de dependente proibidos** (11111111111 etc.) | **Parâmetros** |
| **263** a **270** | **Lote de no máximo 50 eventos** | **Parâmetro** `esocial_lote_max_eventos` |
| **274**, Q274-1 | **Terceiros 0067, 0071 e 0075 → 0079 desde 05/2026**; **tipo 08 ⇒ FPAS 680 e terceiros 0131** | **Linhas de vigência** nas entidades de consulta (Tabelas 12 e 22) e **parâmetro** |

**Nos documentos 270 e 274 isso entra como nota (versão 7 do 270, quando você aprovar a Q270-10).** **Os desenhos não mudam; muda onde o valor mora.**

## 5. Q275-1 aplicada: tipo de jornada e tempo parcial

**Decisão: aprovada.** **Como fica, sem campo novo no contrato e sem enumeração:**

1. **`Tipo_Jornada` vira referência a `Cad_Classe_Sistema`, domínio `tipo_jornada_esocial`** (campo `ID_Tipo_Jornada`, no `Cad_Vinculo_Horario_Contratual` e na jornada do S-2206). **A vigência de cada valor se compara com a data de referência do evento** (**S-2200:** a maior entre a admissão, a transferência por sucessão ou domínio e **a mudança de CPF**; **S-2206:** a data da alteração).

| Código | Nome no dicionário | Vigência |
|---:|---|---|
| 2 | `doze_por_trinta_e_seis` | sempre |
| 3 | `folga_variavel` | **até 15/12/2026** |
| 4 | `folga_fixa_domingo` | **até 15/12/2026** |
| 5 | `folga_fixa_exceto_domingo` | **até 15/12/2026** |
| 6 | `folga_fixa_outro_dia_com_domingo_periodico` | **até 15/12/2026** |
| 7 | `turno_ininterrupto_revezamento` | sempre |
| 9 | `demais` | sempre |
| 13 | `um_dsr_domingo_e_outro_fixo` | **a partir de 01/12/2026** |
| 14 | `um_dsr_domingo_e_outro_variavel` | **a partir de 01/12/2026** |
| 15 | `dois_dsr_variaveis_com_domingo_periodico` | **a partir de 01/12/2026** |
| 16 | `dois_dsr_fixos_nao_domingo_com_folga_extra_domingo_periodica` | **a partir de 01/12/2026** |
| 17 | `dois_dsr_variaveis_nunca_domingo` | **a partir de 01/12/2026** |
| 18 | `dois_dsr_fixos_nunca_domingo` | **a partir de 01/12/2026** |
| 19 | `regime_compensatorio_diferente_de_5x2` | **a partir de 01/12/2026** (convenção, acordo ou portaria; média mínima de 2 folgas semanais) |

*Os nomes 13 a 19 são **meus**, a partir do texto do esquema oficial; **provisórios** até a conferência com o RH e com o manual.*

2. **`Tempo_Parcial` vira domínio `tempo_parcial_esocial`** (0 a 3), **e os limites de horas saem do texto**: **parâmetro `esocial_tempo_parcial_limite_horas`**, **chave 1 → 25, chave 2 → 30, chave 3 → 26**, **vigência a partir de 23/11/2026**, fonte NT 07/2026, **validado**. **A regra “12 x 36 exige não ser tempo parcial” vira regra do Motor com vigência a partir de 23/11/2026.** **As regras de 01/12/2026 (13 a 19 proibidos antes) e de 16/12/2026 (3 a 6 proibidos depois) deixam de existir como regra**: **são só a vigência dos valores do domínio.** **Dois mecanismos a menos, e o mesmo efeito.**
3. **O texto datado da seção do documento 11** (“Regras datadas… a partir de 23/11/2026…”) **é reescrito** para **citar os parâmetros pelo nome**, **sem data e sem número**.
4. **Intermitente (111):** continua fora das regras de horas (como já estava; **as regras do S-2200 do intermitente não foram conferidas**).
5. **Troca dos tipos 3 a 6 pelos 13 a 19 (Alberto, D-N755: «todas [as jornadas] têm de ter vigência de início e fim, com isso resolve»). *Corrigido na versão 4 (D-N756).*** **O horário contratual, a escala e o turno já têm vigência sem sobreposição**, então **não há mapeamento manual por escala.** **Mas a vigência do valor do domínio se compara com a data do ato que grava a linha (admissão no S-2200, alteração no S-2206), não com hoje:** **contrato existente continua com 3 a 6 depois de 16/12/2026**; **a linha nova com 13 a 19 só nasce numa alteração de jornada a partir de 16/12/2026.** **A única obrigação de S-2206 é para quem foi admitido de 01 a 15/12/2026 com 3 a 6 (prazo 15/01/2027, parâmetro).** **Detalhe no documento 277, seção 2.** ~~O texto anterior (versão 3) dizia que a versão com 3 a 6 termina em 15/12/2026 e que havia aviso de fim de vigência: errado.~~

## 6. Assinador: o que o dicionário já tem e o que falta

### 6.1 O que a conferência achou

**O certificado já é único.** **`Cad_Certificado_Digital`** (titular, modelo A1 ou A3, validade, **referência do cofre**; **a chave e a senha nunca entram no banco**) **e `Cad_Certificado_Digital_Uso`** (para que serve, por empresa e vigência) **ficam na Fase 8 (documento 21)**. **Todos os módulos só apontam para ele:**

| Quem usa | Entidade | Para quê |
|---|---|---|
| **Documentos fiscais eletrônicos** (NF-e, NFC-e, CT-e, MDF-e, NFS-e, NFCom e a **DeRE**, que é um modelo do mesmo cadastro de modelos) | `Cad_Dfe_Emitente_Configuracao`; `Mov_Dfe_Transmissao` | **Assinar e transmitir** (TLS mútuo) |
| **Eventos dos documentos fiscais** | `Cad_Dfe_Evento_Tipo` | Marca **`Exige_Assinatura`** (assinatura XML do pedido) |
| **eSocial** | `Mov_Esocial_Evento` | Certificado que **assinou o envio** |
| **EFD-Reinf** | `Mov_Reinf_Evento` | Certificado que **assinou o evento** |
| **DCTFWeb, Simples, Integra Contador, Cooperativa** | `Mov_Dctfweb_Declaracao`, `Mov_Simples_Apuracao`, `Cad_Integra_Contador_Configuracao`, `Mov_Cooperativa_Listagem_Envio` | **Assinar ou autenticar** |
| **Arquivos SPED, LCDPR, DES-IF** | `Mov_Escrituracao_Arquivo`, `Mov_Lcdpr_Periodo`, `Cad_Desif_Instituicao`, `Mov_Desif_Declaracao` | **Arquivo inteiro assinado em `.p7s`** |
| **Portal Único / autoridades** | `Cad_Autoridade_Fiscal_Credencial` | **Autenticar** com o certificado |
| **Bancos** | `Cad_Conta_Bancaria_Canal` | **mTLS** (e outros modos de autenticação) |
| **Contratos** | `Cad_Gestao_Contrato.Forma_Assinatura` | **Outro assunto** (assinatura de contrato, Lei 14.063): **não entra no assinador fiscal** |

**O que falta: o *como assinar* não existe em nenhum documento.** **Só se diz “assina com o certificado”.** **E os formatos são diferentes:**

1. **XML assinado dentro do documento** (documentos fiscais, eSocial, Reinf): **muda o elemento assinado, a posição da assinatura, o algoritmo e a canonicalização por documento e por versão do leiaute.**
2. **Arquivo assinado inteiro em `.p7s`** (DES-IF e escrituração): **outro formato**, com o conteúdo anexado.
3. **mTLS** (webservices e bancos): **não assina nada**; **o certificado autentica a conexão.**
4. **Evidência de que o algoritmo muda e discorda:** **`esociallib` diz que o governo exige RSA-SHA1 e C14N 1.0**; **`sped-esocial` assina com SHA-256**. **Eu não li o Manual de Orientação do Desenvolvedor**, então **não afirmo qual vale hoje** (**a regra por documento e por data é exatamente o que tem de ser parâmetro**). **O QR Code da NFC-e também usa SHA-1** (campo `Versao_Qrcode`, documento 01).

**Resposta curta à sua pergunta: o certificado é o mesmo e já está num lugar único; o assinador tem a mesma *ferramenta* (assinatura digital ICP-Brasil) mas *perfis diferentes* por documento, e isso hoje não está registrado.** **Deixar num lugar único é possível e recomendável, com perfis.**

### 6.2 Proposta: serviço de assinatura único

**Um componente só, o assinador.** **Nenhum módulo (documentos fiscais, eSocial, Reinf, SPED, DES-IF, bancos) assina por conta própria**: **todos pedem ao assinador** *“assine este conteúdo, para este alvo, com a empresa tal, na data tal”*. **O assinador:** (1) **escolhe o certificado vigente** por empresa e uso (`Cad_Certificado_Digital_Uso`); (2) **escolhe o perfil de assinatura vigente** para o alvo (abaixo); (3) **busca a chave no cofre** (nunca no banco); (4) **assina**; (5) **grava a evidência** e **devolve o conteúdo assinado**. **Os campos `ID_Certificado` que já existem nos módulos ficam** (dizem qual certificado foi usado naquele envio).

**Três entidades novas** (Fase 8, junto de `Cad_Certificado_Digital`; **provisórias** até a conferência com os manuais):

**`Cad_Assinatura_Perfil`** *(vigência: sim)* — **como assinar**: `Codigo_Perfil`; **`ID_Formato`** (domínio `formato_assinatura`: `xml_enveloped`, `cms_p7s_anexado`, `cms_p7s_destacado`, `mtls_transporte`); **`ID_Algoritmo_Digest`** (domínio `algoritmo_digest_assinatura`); **`ID_Algoritmo_Assinatura`** (domínio `algoritmo_assinatura`); **`ID_Canonicalizacao`** (domínio `canonicalizacao_assinatura`); **`Elemento_Assinado`** (a tag cujo `Id` é referenciado, por exemplo o evento ou o lote); **`Posicao_Assinatura`**; **`Inclui_Cadeia_Certificado`** (booleano); **`Fonte_Norma`**; **`Situacao_Dado`**; **vigência**. **Os códigos dos quatro domínios ficam em `Cad_Classe_Sistema`, com vigência por valor** (SHA-1 pode deixar de valer e SHA-256 passar a ser o único, **sem mexer em estrutura**).

**`Cad_Assinatura_Perfil_Alvo`** *(vigência: sim)* — **qual perfil vale para qual alvo**: **`ID_Alvo_Assinatura`** (domínio `alvo_assinatura`: `nfe`, `nfce`, `cte`, `mdfe`, `nfse_nacional`, `nfcom`, `dere`, `evento_dfe`, `esocial_evento`, `esocial_lote`, `reinf_evento`, `reinf_lote`, `sped_arquivo`, `desif_arquivo`, `lcdpr_arquivo`, `mtls_webservice`, `mtls_banco`); **`ID_Assinatura_Perfil`**; **vigência**. **Mudou o algoritmo do eSocial: linha nova com a vigência nova.**

**`Mov_Assinatura`** *(imutável)* — **evidência**: **`ID_Empresa`**, **`ID_Certificado`**, **`ID_Assinatura_Perfil`**, **`ID_Alvo_Assinatura`**, **`Hash_Conteudo_Assinado`** (SHA-256), **`Data_Hora`**, **`Resultado`**, **`Mensagem`**. **Serve de prova de qual perfil e qual certificado assinaram cada envio** e **de auditoria** quando uma regra mudar.

**Regras.** (1) **Sem perfil vigente para o alvo na data, o assinador recusa e avisa**; **nunca assina com padrão escondido.** (2) **O assinador não decide o conteúdo, só assina**; **a validação do conteúdo continua no módulo** (esquema, regras). (3) **A chave privada e a senha ficam no cofre**; **`Mov_Assinatura` guarda só o resumo (hash)**, nunca o conteúdo nem a chave. (4) **A assinatura por token ou cartão (A3) exige um agente no computador onde o dispositivo está** (**ponto aberto do desenho da transmissão**, abaixo). (5) **O provedor de assinatura e autorização do CT-e (PAA)** continua só **guardado** (`Cnpj_Provedor_Paa`): **o ERP não o implementa** (decisão já existente). (6) **A assinatura de contrato** (`Forma_Assinatura`) **não passa por aqui.**

### 6.3 Ponto aberto: A1 e A3

**Certificado A1 (arquivo)** é assinado **no servidor**, com a chave no cofre. **Certificado A3 (token ou cartão)** **não deixa a chave sair do dispositivo**: **assinar exige um agente local** ou **um HSM**. **O dicionário já registra o `Local_Guarda`** (`arquivo_em_cofre`, `token`, `cartao`, `hsm`, `nuvem`). **O desenho do agente (como o ERP em nuvem usa o token na máquina da empresa) fica para o desenho da transmissão** (documento 277, se você aprovar a Q276-3). **Pergunta que trava esse desenho: a Mlegate usa A1 ou A3 hoje?** (Pedido ao responsável; não bloqueia o resto.)

## 7. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q276-1** — RESPONDIDA em 04/12/2026 (D-N754: seguir a recomendação) | **Converter as ≥145 enumerações de código oficial em domínios com vigência: (a)** **todas de uma vez** no próximo «consolidar»; **(b)** **em ondas por módulo**, começando já pelas **da Folha e do eSocial que tenham mudança anunciada** (`Tipo_Jornada` e `Tempo_Parcial` **entram já**), **e as demais junto de cada rodada de desenho do módulo**; **(c)** só quando mudar | **(b).** **(a)** mexe em **mais de 145 campos de uma vez** sem o gerador de DDL (**perdido desde a revisão 66**) e **sem conferir cada lista com a fonte**. **(b) cumpre a sua regra** (nada fica travado **sem estar na fila**) **com conferência a cada onda**. **Cada onda é registrada num documento** (lista de campos, valores e vigências). **Se você quiser (a), faço; o custo é mais risco de erro nas listas.** |
| **Q276-2** — RESPONDIDA em 04/12/2026 (D-N754: seguir a recomendação) | **`Cad_Parametro_Vigente`** (genérica) **ao lado de `Cad_Calendario_Transicao`**: **(a)** **manter as duas** (o calendário tem 27 parâmetros e **chaves estrangeiras de movimentos fiscais**); **(b)** **unificar** o calendário dentro de `Cad_Parametro_Vigente` | **(a) por ora.** **O desenho das duas é o mesmo** (parâmetro, chave ou ano, tipo, valor, vigência), **então a unificação depois é mecânica** e **sem perda**; **fazer agora** mexe em **entidades fiscais já consolidadas**. |
| **Q276-3** — RESPONDIDA em 04/12/2026 (D-N754: seguir a recomendação) | **Serviço de assinatura único** (seção 6.2): **3 entidades** (`Cad_Assinatura_Perfil`, `Cad_Assinatura_Perfil_Alvo`, `Mov_Assinatura`) **e 5 domínios novos**, **perfis com vigência**, **nenhum módulo assina por conta própria** | **Aprovar.** **É o desenho do certificado e da assinatura** que a Q275-2 esperava. **A carga dos perfis fica provisória** até conferir com os manuais (pedido abaixo). |

**Pedido que não bloqueia:** **o Manual de Orientação do Desenvolvedor do eSocial** (e **os manuais de assinatura** dos documentos fiscais, da Reinf e dos arquivos SPED, se tiver): **eu li só esquemas e códigos abertos** e **os dois códigos abertos discordam no algoritmo do eSocial**. **Pergunta ao responsável de TI (não bloqueia):** **A1 ou A3** (seção 6.3).

## 8. O que fica comigo (sem pergunta)

1. **No «consolidar»:** **aplicar a Q275-1 (seção 5)**; **criar `Cad_Parametro_Vigente`** e o domínio `parametro_vigente`; **a carga inicial do que já está confirmado** (tempo parcial, datas da seção 4.2 e **listas do S-1000**, seção 4.3); **reescrever os textos datados** do documento 11 **citando parâmetros**.
2. **Entregar a lista completa** das 38 ocorrências de data escrita na regra e das 145 enumerações candidatas, **com a decisão de cada uma**.
3. **Varrer os documentos que ainda não li** (14 a 20, 22 e seguintes, 33 a 48 e as propostas 49 em diante), **que não consigo abrir aqui**, e **trazer o que mais estiver travado**.
4. **Conferir a carga dos perfis de assinatura** com o manual quando você mandar; **até lá, provisória** (SHA-1 e SHA-256 do eSocial **sem decidir**).
5. **Seguir a D-N751 (CNPJ com letras)** nos parâmetros e listas novos.
6. **Pendências já abertas:** motivo 43; carga de FPAS e terceiros; **regenerar o DDL e a auditoria** (gerador perdido desde a revisão 66; declarado).

## 9. Decisões

- **D-N752 (04/12/2026): tudo que tem validade é parâmetro com vigência; nada travado no código, no texto da regra ou em enumeração fixa; o que estiver travado muda (documento 276).** Alberto respondeu à **Q275-1** aprovando a inclusão dos **tipos de jornada 13 a 19** e **estabelecendo a regra permanente**. **Mecanismo:** listas de códigos em **`Cad_Classe_Sistema` com vigência por valor**; condições no **Motor de Regras** com vigência; valores, datas e limites em **`Cad_Parametro_Vigente`** (nova, genérica); **a vigência se compara com a data de referência do fato**; **sem linha vigente, a validação falha com ocorrência** (**nunca padrão escondido**). **`Tipo_Jornada` e `Tempo_Parcial` passam a domínios**; **as datas 23/11/2026, 01/12/2026 e 16/12/2026 e os limites 25, 30 e 26 horas saem do texto**; **a data de referência do S-2200 inclui a mudança de CPF**. **A conversão das demais enumerações de código oficial é feita em ondas (Q276-1).** **Nada aplicado; entra no próximo «consolidar».**
- **D-N753 (04/12/2026): assinatura digital num lugar único (documento 276; Q275-2).** Alberto pediu para **conferir se o assinador é o mesmo** em nota fiscal, eSocial, DeRE e outros e, se for, **deixá-lo num lugar único**. **Conferência:** **o certificado já é único** (`Cad_Certificado_Digital` e `_Uso`, documento 21); **o *como assinar* não está desenhado** e **os formatos diferem** (XML assinado, `.p7s`, mTLS); **as duas bibliotecas abertas discordam do algoritmo do eSocial (SHA-1 e SHA-256)**. **Proposta:** **um serviço de assinatura** com **3 entidades novas** e **perfis com vigência** (**Q276-3**). **A Q275-2 fica na opção (b)**; **a leitura do histórico pelo webservice abre depois da Q276-3.** **Nada aplicado.**

- **D-N755 (04/12/2026): toda jornada tem vigência de início e fim.** Alberto: «com relação a jornadas todas tem que ter vigencia inicio e fim com isto resolve isto». **A conferência do dicionário vale (vigência sem sobreposição; sem pergunta ao RH); a leitura da troca 3 a 6 por 13 a 19 e o aviso de fim de vigência estavam errados e foram corrigidos no D-N756 (documento 277).** **Nada aplicado.**
- **D-N754 (04/12/2026): Q276-1, Q276-2 e Q276-3 aprovadas.** Alberto: «Q276-1 a 3 seguir com a orientacao». **Aprovado para o próximo «consolidar»:** **(Q276-1 b)** conversão em ondas, com **`Tipo_Jornada` e `Tempo_Parcial` na primeira onda**; **(Q276-2 a)** **`Cad_Parametro_Vigente` nova e `Cad_Calendario_Transicao` mantida** (unificação possível depois, sem perda); **(Q276-3)** **serviço de assinatura único**: **`Cad_Assinatura_Perfil`, `Cad_Assinatura_Perfil_Alvo` e `Mov_Assinatura`** e **5 domínios** (`formato_assinatura`, `algoritmo_digest_assinatura`, `algoritmo_assinatura`, `canonicalizacao_assinatura`, `alvo_assinatura`), perfis com vigência, carga **provisória** até conferir com os manuais. **Efeito previsto no dicionário (a confirmar no «consolidar»): +4 entidades (`Cad_Parametro_Vigente` e as 3 de assinatura).** **Nada aplicado.**

## 10. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

## 11. Fontes e limites

- **Varredura por texto** nos **14 documentos do dicionário que consegui abrir** (01 a 13 e 21); **os outros ficam fora até eu poder abri-los** (item 3 da seção 8). **A contagem de 145 enumerações é heurística** (procura citação de código, tabela, esquema ou norma na descrição); **pode haver mais e pode haver falso positivo.**
- **A comparação SHA-1 e SHA-256** vem **só do código dos dois pacotes** (`assinatura.py` do `esociallib` e `Tools.php` e `Factory.php` do `sped-esocial`); **não li o Manual de Orientação do Desenvolvedor** e **não afirmo o algoritmo vigente**.
- **Os nomes dos tipos de jornada 13 a 19** são **meus**, do texto do esquema; **provisórios**.
- **A DeRE** aparece no dicionário como **modelo de documento fiscal** (`Cad_Modelo_Documento_Fiscal`), **mesmo cadastro dos demais**; **não vi o manual de assinatura dela**.

Próximos números: D-N756, contador C378 (a C377 está proposta no documento 274), documento 277 (leitura do histórico do eSocial pelo webservice, se a Q276-3 for aprovada), seções do doc 38 a partir de 1.59 (sem pergunta aberta de Alberto nos documentos 275 e 276), RM12 e Q270-11 (documento 270), Q274-2 (documento 274).

# Origem: documento 279

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026. *

## Auditoria reconstruída da Revisão 68 — Documento 279

*Você escreveu **«proximo passo»**. Entre as opções que eu tinha, escolhi (decisão minha) **reconstruir a auditoria do dicionário**, que se perdeu desde a revisão 66: todos os totais das revisões 66, 67 e 68 eram somas minhas, sem uma medição por trás. Escrevi um programa que **lê os arquivos de módulo e conta sozinho**, e o rodei sobre o dicionário da revisão 68. **Nada foi alterado no dicionário**; este documento só mede e relata.*

Mlegate · Alberto Beyeler · Dezembro de 2026

## 1. Resultado em uma frase

**As contas da revisão 68 batem com a medição em quatro dos cinco totais, exatamente:** 1.297 entidades, 15.277 campos, 281 mestres e 392 domínios. **O quinto, as chaves estrangeiras (FK), dá 3.876 contra os 3.875 que declarei: diferença de 1**, que não consegui localizar (seção 4). Nenhuma verificação de integridade encontrou erro; duas deram **avisos informativos** (seção 5).

## 2. Declarado contra medido

| **Medida** | **Declarado (documento 278)** | **Medido (programa)** | **Situação** |
|---|---|---|---|
| Entidades | 1.297 | **1.297** | confere |
| Campos | 15.277 | **15.277** | confere |
| Chaves estrangeiras (FK) | 3.875 | **3.876** | **diferença de 1** |
| Cadastros mestres (com identidade + versão) | 281 | **281** | confere |
| Domínios de `Cad_Classe_Sistema` | 392 | **392** | confere |
| Tabelas físicas previstas (entidades + versões dos mestres) | 1.578 | **1.578** (1.297 + 281) | confere |

**A variação da revisão 68, medida sozinha, também confere.** Medi os arquivos antes e depois da revisão: Fase 0 (+1 entidade, +16 campos, +2 FK), Folha e RH (+3, +57, +15) e Jurídico (+4, +35, +12). **Soma: +8 entidades, +108 campos, +29 FK**, exatamente os +8 e +108 do documento 278.

## 3. Por módulo (revisão 68)

| **Módulo** | **Entidades** | **Campos** | **FK** |
|---|---|---|---|
| 01 Fase 0 (dicionário) | 195 | 2.043 | 479 |
| 02 Planejamento e orçamento | 8 | 51 | 22 |
| 03 Compras | 16 | 266 | 87 |
| 04 Estoque | 22 | 211 | 71 |
| 05 CRM e vendas | 17 | 321 | 106 |
| 06 Produção | 36 | 298 | 105 |
| 07 Expedição | 7 | 45 | 20 |
| 08 Contas a pagar e a receber | 16 | 178 | 63 |
| 09 Tesouraria | 29 | 507 | 79 |
| 10 Contabilidade e fiscal | 742 | 9.215 | 2.250 |
| 11 Folha e RH | 150 | 1.445 | 389 |
| 12 Gestão de contratos | 12 | 159 | 41 |
| 13 Portal do cliente | 1 | 8 | 2 |
| 21 Jurídico | 46 | 530 | 162 |
| **Total** | **1.297** | **15.277** | **3.876** |

## 4. A diferença de 1 nas FK

O programa conta como FK todo campo cujo tipo é «referência (Entidade…)». Resultado: **3.876**. Desses, **3.874** apontam para uma entidade que existe no dicionário e **2** são autorreferências escritas como «referência (esta mesma entidade)»: `Cad_Plano_Referencial_Conta.ID_Codigo_Pai` e `Cad_Estrutura_Demonstrativo_Linha.ID_Linha_Pai`. As outras 66 autorreferências usam o nome da própria entidade e entram na conta normalmente. **Nenhuma FK aponta para entidade inexistente.**

**Leitura minha:** o gerador antigo, que se perdeu, devia tratar algum caso de forma diferente (por exemplo, contar de outro jeito uma dessas duas autorreferências), e o 3.875 já vinha dele na revisão 65 e foi somado por mim nas revisões 66 a 68. Não tenho como confirmar. **Proposta:** daqui em diante o número oficial é o do programa (3.876), e o 3.875 do documento 278 fica corrigido para 3.876. Se você preferir manter o 3.875, é só dizer, mas aí não haveria como reproduzir a conta.

## 5. Verificações de integridade

| **Verificação** | **Resultado** |
|---|---|
| Nome de entidade repetido entre os módulos | 0 |
| Campo repetido dentro da mesma entidade | 0 |
| Primeiro campo que não seja `ID_` | 0 |
| Mestre sem `Vigencia_Inicio`, `Vigencia_Fim` e `Motivo_Vigencia` | 0 |
| `ID_X_Versao` fora do padrão (deve ser o 2º campo e casar com `ID_X`) | 0 |
| FK para entidade que não existe | 0 |
| Domínio usado num campo e ausente da lista de `Cad_Classe_Sistema.Dominio` | 0 |
| **Domínio na lista que nenhum campo usa** | **45 (informativo)** |
| **Entidade sem FK de entrada nem de saída** | **8 (informativo)** |

**Os 45 domínios sem campo.** Estão na lista de `Cad_Classe_Sistema.Dominio`, e quase todos têm carga ou texto de desenho (nenhum está sem menção alguma), mas **nenhum campo com «referência … domínio = X» aponta para eles**. Podem ser domínios criados antes do campo que vai usá-los, ou campos escritos como enumeração em vez de referência. Não afirmo que seja erro: `area_rh`, `bandeira_cartao_dfe`, `canal_analise_risco`, `classificacao_contribuinte_ipi`, `codigo_receita_icms`, `controle_carga`, `forma_pagamento_bpe`, `grupo_documento_opcao_efd`, `indicador_pagamento_documento`, `meio_pagamento_dfe`, `motivo_baixa_titulo_bancario`, `motivo_insucesso_entrega`, `motivo_substituicao_nf3e`, `motivo_substituicao_nfag`, `motivo_substituicao_nfgas`, `natureza_processo_administrativo_efd`, `origem_reembolso_saude`, `produto_usina_sucroalcooleira`, `regime_jornada_esocial`, `resultado_analise_risco_anuente`, `resultado_analise_risco_rfb`, `resultado_tratamento_administrativo`, `selo_controle_ipi`, `situacao_analise_retificacao`, `situacao_conferencia_aduaneira`, `situacao_conferencia_anuente`, `situacao_duimp`, `situacao_licenciamento`, `situacao_pcce_icms`, `tipo_antecipacao_parcelas`, `tipo_chamado_portal`, `tipo_componente_pagamento_frete`, `tipo_cte_efd`, `tipo_desconto_bpe_aereo`, `tipo_despesa_importacao`, `tipo_detalhamento_cprb`, `tipo_documento_anterior`, `tipo_documento_iss_df`, `tipo_equipamento_fiscal`, `tipo_evento_pcce_icms`, `tipo_periodo_entrega`, `tipo_tratamento_icms`, `tipo_utilizacao_credito_icms`, `tipo_vale_pedagio`, `tipo_viagem_bpe_aereo`. **Um deles é da revisão 68: `regime_jornada_esocial`** (tpRegJor, valores 1 a 4). **Aqui é por desenho, não falha:** o tpRegJor não é campo; é derivado de `Motivo_Exclusao_Jornada` pelo parâmetro `esocial_regime_jornada_por_motivo` (documento 11, anexo 35), que é quem usa o domínio. Por isso o programa não vê campo apontando para ele.

**As 8 entidades isoladas** (ninguém aponta para elas e elas não apontam para ninguém): `Cad_Bloco_K_Exigencia_Registro`, `Cad_Cobranca_Parametro`, `Cad_Comex_Codigo`, `Cad_Duimp_Fundamento_Cclasstrib`, `Cad_Rh_Limite_Renda_Dependente_Irrf`, `Cad_Utilidade_Classificacao_Efd`, `Mov_Nota_Fiscal_Fatura_Comercial` e `Mov_Nota_Iss_Df_Complemento`. Catálogos de consulta podem mesmo ser assim; as duas `Mov_` merecem uma olhada, porque um movimento sem ligação com o documento a que pertence é incomum.

## 6. Como o programa conta (para poder repetir)

- **Formato dos arquivos.** O dicionário tem **três formatos de tabela de campos**: a tabela de barras com separador (Fase 0, Contabilidade, Folha), a tabela «simples» do Word, com colunas por posição e linhas quebradas (Fase 0 antiga, Planejamento, Compras, Estoque, CRM, Contratos, Jurídico), e a tabela de barras **sem a linha separadora** nos módulos de Produção, Expedição e Tesouraria. O programa lê os três.
- **Entidade.** Cada tabela cujo cabeçalho é «Campo / Tipo lógico / Descrição» é uma entidade; o nome é a linha com identificador que a antecede.
- **Campo.** Cada linha da tabela com o nome em negrito na primeira coluna.
- **FK.** Cada ocorrência de «referência (Entidade…» no tipo do campo.
- **Mestre.** Entidade que tem o campo «identificador da versão» (`ID_X_Versao`).
- **Domínio.** Cada valor da enumeração do campo `Dominio` de `Cad_Classe_Sistema`.
- **O erro que o programa pegou nele mesmo.** Na primeira versão, o programa descartava o **primeiro campo** das tabelas sem linha separadora (Produção, Expedição e Tesouraria) e contava 15.239 campos, 38 a menos. A diferença sumiu exatamente quando corrigi isso, e foi o que mostrou que a conta de 15.277 estava certa.

O programa se chama `audit.py`, só lê (não grava no dicionário) e imprime os totais, o quadro por módulo e as verificações da seção 5. Rodei-o sobre cópias dos 14 arquivos de módulo.

## 7. O que este documento não mede

- **O DDL.** As chaves estrangeiras físicas, os índices e os comentários do script de criação **não foram recalculados**; a última medição foi na revisão 65 (4.123 FK, 4.211 índices, 12.851 comentários). Isso pede o **gerador do DDL**, que também se perdeu e é o passo seguinte natural (seção 8).
- **O conteúdo.** O programa confere **estrutura**: nome, quantidade, ligação, vigência. Não confere se uma regra está certa, nem se o campo de destino da FK existe com o nome esperado (só que a entidade existe).
- **Os documentos fora dos módulos.** Entidades descritas só em documentos numerados (como o 250, o 252 e o 259) e não copiadas para um módulo não entram na conta. Pelo resultado (1.297 = 1.297), tudo o que está no total declarado está nos arquivos de módulo.

## 8. O que fica aberto

| **Item** | **O que falta** |
|---|---|
| FK: 3.875 ou 3.876 | Você aceitar o número do programa (3.876) como oficial. Não bloqueia nada. |
| 45 domínios sem campo | Decidir, por grupo, se cada um ganha o campo que o usa, se o campo existe como enumeração, ou se o domínio sai. Peço **só a olhada nos 2 de maior risco**: `motivo_baixa_titulo_bancario` (a baixa do boleto) e `tipo_chamado_portal`. O `regime_jornada_esocial` é derivado por desenho (seção 5). |
| 2 entidades `Mov_` isoladas | Conferir a ligação de `Mov_Nota_Fiscal_Fatura_Comercial` e `Mov_Nota_Iss_Df_Complemento` com a nota. |
| Gerador do DDL | Reconstruir (próximo passo que proponho): leitura dos mesmos arquivos para produzir o script de criação, com FK, índices e comentários. |

**Próximos números: D-N763, documento 280.**

# Origem: documento 280

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026. **Parcialmente superado pelos documentos 282 e 283 (ver a seção 2.8).***

## Auditoria universal: autoria, rastreabilidade e transmissões — Documento 280

*Você escreveu que a auditoria que faltava são **duas coisas**: (1) **rastreabilidade**, ou seja, de onde cada dado veio e o que ele afetou, nativa em cada módulo, com acesso limitado por permissão e total para o administrador; e (2) **autoria**: quem lançou, quando, e quem alterou e quando, **mesmo quando for automático**. Em seguida pediu que isso cubra as **transmissões** (notas, eSocial, Reinf, DeRE): origem, hash de envio e retificações, e o **retorno** (sucesso, recusa e outros). A «auditoria» do documento 279 era só a conferência de contagem do dicionário; **não era isto**. Este documento é o desenho. **Nada foi aplicado ao dicionário**; ele só entra quando você escrever «consolidar».*


> **Atualização (04/12/2026, documento 282):** você corrigiu este desenho (rastreabilidade não linear; histórico completo; trilha independente da origem). **O documento 282 substitui a convenção das quatro colunas (seção 3.1, Q280-1), o «nível 1» do rastreio (seção 4.1), a «cadeia» da consulta (4.3), o registro único de transmissão (seção 5, Q280-8) e ajusta as Q280-5 e Q280-10.** O restante vale. **As perguntas Q280-1 a Q280-11 estão todas, reescritas, no documento 282 (Q282-1 a Q282-12); não responda por aqui.**

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado em parte na revisão 69 (04/12/2026; documento 284; D-N770): o que sobreviveu ao documento 282 (a trilha de alteração, o agente automático, o `Acesso_Total`, as ações, os parâmetros, a consulta de rastreio) está no dicionário (Fase 0, seção 43); **as quatro colunas de autoria, o «nível 1» lido da origem, o registro único editável de transmissão e as Q280 foram substituídos pelo documento 282**. Este documento fica como histórico.*

## 1. Resumo

**O que você pediu já é um princípio seu.** O documento 00 diz: «Auditabilidade universal: quem fez, quando e por quê é registrado em todo módulo e em toda exceção ou override». O inventário dos motores (documento 246, nº 12) marca esse motor em **35%**: hoje só existem logs específicos (aplicação de regra, acesso a dado sensível, fechamento) e falta a trilha geral. A **Q246-3** perguntava isso e está aberta; a sua mensagem a responde no sentido da trilha geral (**leitura minha**, a confirmar na Q280-2).

**O que o dicionário tem hoje, em três frases.** (1) **Autoria é avulsa:** 71 entidades têm algum campo `ID_Usuario…` (20 nomes diferentes: `ID_Usuario`, `ID_Usuario_Confirmacao`, `ID_Usuario_Registro`…), cada uma do seu jeito; nenhuma regra faz toda tabela dizer quem criou e quem alterou, e o `Cad_Usuario` só comporta pessoa, então **uma ação automática não tem autor**. (2) **A rastreabilidade é por módulo:** há 63 campos de «referência genérica» e algumas tabelas de origem (`Mov_Reinf_Evento_Origem`, `Mov_Dctfweb_Origem`, `Mov_Efd_Origem_Contabil`, `Mov_Desif_Compensacao_Origem`), mas **nenhuma forma de partir de um dado e andar para trás e para frente por todos os módulos**. (3) **As transmissões seguem cada uma o seu modelo:** só a Reinf e a DCTFWeb guardam o hash do conteúdo; cada módulo tem a sua própria lista de situações (7 na NF-e, 6 no eSocial, 8 na Reinf, 7 na DCTFWeb); e a **DeRE não tem entidade de transmissão** (seção 2.3).

**A proposta, em uma linha por parte.**

| **Parte** | **O que entra** |
|---|---|
| **A. Autoria** | Quatro colunas padrão em **toda** tabela (criou, quando, alterou, quando), por convenção geral. Usuário passa a poder ser **agente automático**, com «em nome de». **Trilha de alteração geral**: um evento por ação (`Mov_Auditoria_Evento`) e uma linha por campo mudado, com valor anterior e novo (`Mov_Auditoria_Alteracao`). Nível, motivo exigido e prazo de guarda **são parâmetros com vigência** (D-N752). |
| **B. Rastreabilidade** | **Catálogo de relações** (`Cad_Rastreio_Relacao`): cada módulo registra quais entidades derivam de quais, e como (campo, tabela de origem ou vínculo gravado). **Vínculo gravado** (`Mov_Rastreio_Vinculo`) só onde não há campo nem tabela de origem, e para valor calculado, com a contribuição. Consulta de **precedentes e dependentes** com permissão por nó; o administrador (**Acesso Total**) vê tudo, mas **a consulta também fica registrada** (`Mov_Auditoria_Consulta`). |
| **C. Transmissões** | Um **registro de transmissão único** (`Mov_Transmissao_Registro`), uma linha por envio: origem, **hash do conteúdo exato enviado**, assinatura, tipo de envio (original, retificação, exclusão, substituição, nova tentativa), **resultado** (aceita, aceita com ocorrência, recusada, falha de comunicação, expirada) e recibo ou protocolo. As **ocorrências** do retorno ficam em `Mov_Transmissao_Ocorrencia`. As entidades de cada módulo (eSocial, Reinf, NF-e…) **continuam**, com o que é próprio do leiaute. |

**Custo se aprovado:** 7 entidades novas, 4 campos novos em 2 existentes, 5 domínios novos, 3 parâmetros novos e **uma convenção na Fase 0**. As quatro colunas de autoria entram **no gerador do DDL, não repetidas nas 1.297 entidades do dicionário** (seção 8).

## 2. O que o dicionário já tem

### 2.1. Autoria

| **Situação hoje** | **Medido nos arquivos de módulo** |
|---|---|
| Campos de autoria avulsos | 74 campos `ID_Usuario…` em 71 entidades, com 22 nomes diferentes (`ID_Usuario` em 23, `ID_Usuario_Confirmacao` em 13, `ID_Usuario_Registro` em 6, e os demais com 1 a 4). Dois deles são só o nome da chave de uma tabela (`ID_Usuario_Perfil`, `ID_Usuario_Escopo`). São **fatos de negócio** («quem decidiu», «quem confirmou») e **ficam**. |
| Autoria sistemática (criou/alterou, quando) | **Não existe** em nenhuma das 1.297 entidades. |
| Quem alterou o quê (valor anterior e novo) | **Só onde há versão com vigência** (281 mestres: cada mudança é uma versão nova, com `Motivo_Vigencia`) e nos movimentos «imutáveis» (corrige-se por estorno, nunca editando). Campo que muda **sem** versão e sem estorno (status, saldo, situação) **não deixa rastro de quem mudou**. |
| Autor automático | `Cad_Usuario` tem `ID_Participante`, `Login` e `Status`: só pessoa. Rotina agendada, importação, retorno bancário e Motor de Regras **não têm onde assinar**. |

### 2.2. Rastreabilidade

Existem **peças soltas**: `Cad_Documento_Vinculo` (documento do GED ligado a um registro, com o par `Entidade_Relacionada_Tipo` e `ID_Entidade_Relacionada`), `Mov_Decisao_Motor` (por que o Motor decidiu o que decidiu, com a regra e o usuário), `Mov_Motor_Regra_Aplicacao_Log`, as quatro tabelas de origem acima e os 63 campos genéricos. **Faltam** (a) um catálogo de quais relações existem entre entidades, para a consulta saber por onde andar, e (b) o registro do que **foi calculado a partir de quê** quando não há um campo que aponte.

### 2.3. Transmissões (leitura dos campos de cada entidade)

| **Transmissão** | **Entidade hoje** | **Origem** | **Hash do envio** | **Retificação** | **Retorno** |
|---|---|---|---|---|---|
| NF-e, NFC-e, CT-e, MDF-e | `Mov_Dfe_Transmissao` e `Mov_Dfe_Transmissao_Documento` | liga ao documento fiscal | **não** (guarda o XML de envio e o de retorno como documentos, sem hash) | `ID_Transmissao_Anterior` (nova tentativa); a nota em si não se retifica (cancelamento e carta de correção são eventos) | `Situacao` com 7 valores, um `Codigo_Retorno` e uma `Descricao_Retorno`, recibo |
| NFS-e | `Mov_Nfse_Rps` | o próprio documento fiscal | **não** | `ID_Nfse_Substituida` e `ID_Nfse_Substituta` | número da NFS-e, código de verificação |
| eSocial | `Mov_Esocial_Evento` | `Origem_Tipo` e `ID_Origem` (**uma** origem) | **não** no evento (`Hash_Xml` só existe no histórico baixado) | `ID_Evento_Retificado` | `Status` (6 valores), recibo, `Mov_Esocial_Evento_Ocorrencia` (várias) e `Mov_Esocial_Retorno` |
| Reinf | `Mov_Reinf_Evento` e `Mov_Reinf_Lote` | `Mov_Reinf_Evento_Origem` (**várias**) | **sim** (`Hash_Evento`) | `Operacao` e `ID_Evento_Relacionado` | `Status` (8 valores), recibo, protocolo e código de resposta do lote |
| DCTFWeb | `Mov_Dctfweb_Declaracao` | `Mov_Dctfweb_Origem` | **sim** (`Hash_Xml`) | `Indicador_Retificacao`, `Numero_Recibo_Anterior`, `ID_Declaracao_Anterior` | `Status` (7 valores), recibo, `Xml_Retorno` |
| Simples e Integra Contador | `Mov_Simples_Transmissao`, `Mov_Integra_Contador_Chamada` | `Origem_Tipo` e `ID_Origem` | **não** | **não** | `Situacao`, `Codigo_Retorno`, `Mensagem_Retorno`, protocolo |
| DES-IF | `Mov_Desif_Declaracao` | `Origem_Dados` | **não** | pelo `Tipo` da declaração | protocolo externo, `Entregue_Fora_Do_Erp` |
| **DeRE** | **nenhuma** (só as linhas: `Mov_Dere_Linha_Mes`, `Mov_Dere_Individualizacao` e outras) | — | — | — | — (o leiaute oficial ainda é fonte secundária, Q198-12) |
| Assinatura (rev. 68) | `Mov_Assinatura` | — | **sim** (`Hash_Conteudo_Assinado`), mas **nenhuma transmissão aponta para ela** | — | — |

**O que isto mostra.** O mesmo assunto («o que mandei, de onde veio, o que a autoridade respondeu, o que retifiquei») está modelado **de sete jeitos**, e as três perguntas que você fez não têm resposta uniforme: *qual o hash do que foi enviado?* (só 2 das 8 transmissões), *de que registros veio?* (cada um do seu jeito) e *a recusa foi tratada?* (só o eSocial guarda a ocorrência com tratamento).

## 3. Parte A: Autoria

### 3.1. Quatro colunas em toda tabela (convenção da Fase 0)

Como a vigência (Fase 0, seção 2), a autoria é **convenção**: **toda tabela física** do ERP carrega

| **Coluna** | **Regra** |
|---|---|
| `Criado_Em` | Data e hora do servidor (UTC) em que a linha nasceu. Nunca vem da tela. |
| `ID_Agente_Criacao` | Quem criou: pessoa **ou agente automático** (seção 3.2). Obrigatório. |
| `Alterado_Em` | Data e hora da última alteração. Vazio se nunca foi alterada. |
| `ID_Agente_Alteracao` | Quem alterou por último. Vazio se nunca foi alterada. |

**O nome `ID_Agente_…` evita o choque com o `ID_Usuario_Alteracao` que já existe em `Mov_Ecf_Apuracao_Linha_Valor` (quem alterou a linha à mão, fato de negócio, que fica).** **Não escrevo as quatro colunas nas 1.297 entidades** (seriam 5.188 linhas repetidas, e qualquer mudança de nome viraria 1.297 edições). A convenção vale por regra e o **gerador do DDL as inclui** em todas as tabelas, inclusive nas de versão: **em tabela de versão elas dizem quem criou aquela versão**, e a tabela do mestre diz quem criou o cadastro.

**Quem preenche é o sistema, nunca o usuário**: a coluna sai do usuário autenticado na sessão (ou do agente que está executando). Linha sem autor é recusada na gravação.

**Movimento imutável** (nota, baixa, lançamento, evento) só tem `Criado_*`; `Alterado_*` fica vazio para sempre, e a correção é um registro novo (estorno), com autor próprio.

### 3.2. Agente automático: o autor quando não é uma pessoa

A regra é simples: **todo `ID_Usuario` do dicionário passa a aceitar um agente**, porque o agente é uma linha de `Cad_Usuario`.

| **Campo em `Cad_Usuario`** | **Regra** |
|---|---|
| `Tipo_Agente` (novo) | `pessoa`, `rotina_interna`, `integracao_externa`, `motor_de_regras`, `importacao` ou `portal_externo`. |
| `Nome_Agente` (novo, opcional) | Nome legível do agente não pessoa (por exemplo «Retorno bancário», «Distribuição de DF-e», «Apuração automática»). |
| `ID_Usuario_Responsavel` (novo, opcional) | A **pessoa responsável** pelo agente automático (quem responde por ele). Obrigatório nos agentes que não são pessoa. |
| `ID_Participante` (já existe) | **Passa a opcional**: só a pessoa e o usuário do portal têm participante. |

**Em nome de.** Quando uma pessoa dispara algo que o sistema executa sozinho (ela clica em «gerar apuração» e a rotina grava mil linhas), o autor das linhas é **o agente**, e o `Mov_Auditoria_Evento` guarda também **`ID_Usuario_Em_Nome_De`**: a pessoa que desencadeou. Quando é agendamento puro, o campo fica vazio e **o responsável do agente é quem responde**. Assim a pergunta «quem lançou?» sempre tem resposta: a pessoa, ou o agente + a pessoa que o disparou + o responsável pelo agente.

### 3.3. Trilha de alteração geral

Duas entidades **imutáveis** (só se grava, nunca se edita nem se apaga antes do prazo de guarda).

Mov_Auditoria_Evento

*Seção 3.3 deste documento. Um evento é **uma ação de um autor num momento**: criar, alterar, estornar, aprovar, importar, transmitir. Uma tela que mexe em 40 linhas gera **um evento** com `ID_Evento_Correlacao` igual para todos os 40; uma ação automática que nasce de outra aponta para ela em `ID_Evento_Causa`. **É daqui que sai a cadeia «este lançamento automático nasceu daquela importação, que o fulano disparou».** Guarda **só quem, quando, o quê e por quê**; os valores ficam em `Mov_Auditoria_Alteracao`.*

*Vigência: não — evento imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Evento** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | A empresa do registro afetado, quando houver. |
| **ID_Filial** | *referência (Cad_Filial), opcional* | A filial do registro afetado, quando houver. Serve ao escopo de quem pode ver o evento. |
| **Data_Hora** | *data/hora* | Quando aconteceu, do servidor (UTC). |
| **ID_Usuario** | *referência (Cad_Usuario)* | **Quem executou**: pessoa ou agente automático (seção 3.2). |
| **ID_Usuario_Em_Nome_De** | *referência (Cad_Usuario), opcional* | A pessoa que desencadeou a ação automática. Vazio quando o autor já é a pessoa ou quando foi agendamento. |
| **ID_Tipo_Acao** | *referência (Cad_Classe_Sistema, domínio = tipo_acao_auditoria)* | O que foi feito (seção 3.4). |
| **ID_Canal** | *referência (Cad_Classe_Sistema, domínio = canal_acao_auditoria)* | Por onde: tela, API, importação, lote agendado, portal, Motor de Regras, integração externa. |
| **Modulo** | *texto* | O módulo, com o mesmo nome de `Cad_Permissao.Modulo`. Serve à permissão da consulta. |
| **Entidade** | *texto* | A entidade do registro afetado. |
| **ID_Registro** | *referência genérica* | O registro afetado (entidade + identificador). |
| **ID_Evento_Correlacao** | *referência (Mov_Auditoria_Evento), opcional* | O primeiro evento da mesma operação do usuário (uma tela, um lote). Vazio no primeiro. |
| **ID_Evento_Causa** | *referência (Mov_Auditoria_Evento), opcional* | O evento que **provocou** este (cadeia automática). |
| **Motivo** | *texto, opcional* | O **porquê**. Obrigatório nas ações que o parâmetro `auditoria_exige_motivo` marcar (seção 3.5). |
| **ID_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A aprovação da Régua que autorizou a exceção ou o override, quando houve. |
| **Referencia_Execucao** | *texto, opcional* | A execução que fez a ação (número do lote, do agendamento, **versão do programa**). |
| **Identificador_Sessao** | *texto, opcional* | A sessão do usuário. |
| **Origem_Rede** | *texto, opcional* | O endereço de rede. Dado pessoal: só aparece com a permissão `ver_dado_sensivel`. |
| **Hash_Anterior** | *código (64), opcional* | O `Hash_Evento` do evento anterior da mesma sequência (seção 3.6). Vazio no primeiro. |
| **Hash_Evento** | *código (64)* | O resumo (SHA-256) dos campos deste evento mais o `Hash_Anterior`. |

Mov_Auditoria_Alteracao

*Seção 3.3 deste documento. **Uma linha por campo que mudou** num evento, com o valor anterior e o novo. Vale para a **criação** (valor anterior vazio) e para a alteração. Campo marcado em `Cad_Dado_Sensivel` com `Mascarar_Por_Padrao` é **guardado cifrado** e só aparece a quem tem `ver_dado_sensivel`; o dado sensível já catalogado passa a ser a **lista única** do que é mascarado também na trilha.*

*Vigência: não — imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Alteracao** | *identificador* | --- |
| **ID_Evento** | *referência (Mov_Auditoria_Evento)* | O evento a que a mudança pertence. |
| **Campo** | *texto* | O nome do campo, como no dicionário. |
| **Valor_Anterior** | *texto, opcional* | O valor antes. Vazio na criação. |
| **Valor_Novo** | *texto, opcional* | O valor depois. Vazio quando o campo foi esvaziado. |
| **Valor_Cifrado** | *booleano* | Verdadeiro quando os dois valores estão cifrados por serem dado sensível. |

### 3.4. Ações (domínio `tipo_acao_auditoria`, provisório)

`criou`, `alterou`, `estornou`, `cancelou`, `aprovou`, `reprovou`, `importou`, `gerou_automaticamente`, `transmitiu`, `reabriu`, `excluiu_logicamente`, `substituiu_vigencia`. **Canais** (domínio `canal_acao_auditoria`): `tela`, `api`, `importacao`, `lote_agendado`, `portal_externo`, `motor_de_regras`, `integracao_externa`. Os dois domínios são **abertos** e entram **provisórios**: os nomes são meus.

### 3.5. Nível, motivo e prazo: parâmetros com vigência (D-N752)

Nada disso fica escrito no código. Três parâmetros novos entram no domínio `parametro_vigente` e em `Cad_Parametro_Vigente`:

| **Parâmetro** | **Chave** | **Valor inicial (provisório)** |
|---|---|---|
| `auditoria_nivel_trilha` | a entidade, ou `*` para todas | `*` = `campo` (valor anterior e novo de **todo campo de toda entidade alterável**). Exceção explícita para as tabelas técnicas de volume: `Mov_Auditoria_Evento`, `Mov_Auditoria_Alteracao`, `Mov_Rastreio_Vinculo`, `Mov_Auditoria_Consulta` e `Mov_Motor_Regra_Aplicacao_Log` = `nenhum` (**já são o próprio registro**), com a razão na fonte. Valores possíveis: `campo`, `cabecalho` (só o evento, sem os valores), `nenhum`. |
| `auditoria_exige_motivo` | a ação (domínio `tipo_acao_auditoria`) | `verdadeiro` em `estornou`, `cancelou`, `reabriu`, `substituiu_vigencia` e `excluiu_logicamente`; `falso` nas demais. **Em toda exceção ou override, o motivo vem da Régua** (`ID_Aprovacao`). |
| `auditoria_prazo_guarda_meses` | a entidade, ou `*` | `*` = 60 (cinco anos, **o mesmo que o Motor de Regras já usa para a trilha e os precedentes**). Transmissões e folha podem pedir mais: **a confirmar com o contador**; vira pergunta do documento 188 quando você aprovar o desenho. |

**Regra do valor padrão (`*`)**: é uma **linha carregada e visível**, não um padrão escondido. Se a entidade não tem linha própria, vale a de `*`; se nem `*` existe na data do fato, **ocorrência «parâmetro sem valor na data»**, como em todo parâmetro (D-N752).

### 3.6. Inviolabilidade

O `Hash_Evento` de cada evento inclui o `Hash_Anterior`: **adulterar ou apagar um evento quebra a sequência dali em diante**, e uma rotina de conferência recalcula e acusa. A cadeia é **por empresa**. É barato, e responde «a trilha pode ter sido mexida?». Pergunta Q280-7.

## 4. Parte B: Rastreabilidade

### 4.1. Dois níveis, para não duplicar o que já existe

**Nível 1 — o catálogo de relações.** Cada módulo **declara** as relações de origem e consequência que as suas entidades têm, e **como** estão gravadas. A consulta anda por esse catálogo.

Cad_Rastreio_Relacao

*Seção 4.1 deste documento. **Uma linha por relação entre duas entidades**: «`Mov_Titulo` nasce de `Mov_Nota_Fiscal_Entrada`, pelo campo tal». Carga inicial **gerada do próprio dicionário** (cada campo de referência é uma relação candidata; os 63 genéricos e as tabelas de origem são classificados à mão, módulo a módulo). **Módulo novo só é aceito quando registra as suas relações**: é o critério de aceite da rastreabilidade nativa.*

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Rastreio_Relacao** | *identificador* | --- |
| **ID_Rastreio_Relacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Rastreio_Relacao_Versao). ID_Rastreio_Relacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Entidade_Origem** | *texto --- identidade* | A entidade de onde o dado vem (a **precedente**). |
| **Entidade_Derivada** | *texto --- identidade* | A entidade que nasce, é calculada ou muda por causa dela (a **dependente**). |
| **Campo_Ligacao** | *texto, opcional --- identidade* | O campo da derivada que aponta para a origem. Vazio quando a ligação é por tabela de origem ou por vínculo gravado. |
| **Modulo_Origem** | *texto* | O módulo da origem, para a permissão. |
| **Modulo_Derivada** | *texto* | O módulo da derivada, para a permissão. |
| **ID_Tipo_Relacao** | *referência (Cad_Classe_Sistema, domínio = tipo_relacao_rastreio)* | A natureza da relação (seção 4.2). |
| **Forma_Ligacao** | *enumeração {campo_de_referencia, tabela_de_origem, vinculo_gravado}* | **Como a ligação existe**: o campo `Campo_Ligacao`; uma tabela de origem que já existe (por exemplo `Mov_Reinf_Evento_Origem`); ou linha gravada em `Mov_Rastreio_Vinculo`. |
| **Entidade_Ligacao** | *texto, opcional* | A tabela de origem usada, quando `Forma_Ligacao` = `tabela_de_origem`. |
| **Rotulo** | *texto* | Como a relação aparece na tela de rastreio («Título a pagar gerado pela nota de entrada»). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**Nível 2 — o vínculo gravado.** Só onde **não há campo nem tabela de origem** e para **valor calculado**, em que importa **quanto** de cada origem entrou.

Mov_Rastreio_Vinculo

*Seção 4.1 deste documento. Uma linha diz «este destino veio daquela origem», **com a parte do valor que veio**, quando fizer sentido (um rateio, uma apuração que soma 300 notas, um lançamento contábil gerado de um documento). Quem gera dado derivado (apuração, contabilização, folha, rateio, geração de título) **grava os vínculos na mesma transação**. **Regra: não se grava vínculo onde já existe campo ou tabela de origem**; o catálogo diz qual é o caso, e assim nada é gravado duas vezes.*

*Vigência: não — imutável. Desfazer um vínculo é gravar outro que o estorna (`ID_Vinculo_Estornado`); o vínculo está **vigente** quando nenhum outro o estorna.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Vinculo** | *identificador* | --- |
| **Entidade_Origem** | *texto* | A entidade da origem. |
| **ID_Origem** | *referência genérica* | O registro de origem. |
| **Entidade_Destino** | *texto* | A entidade do destino (o dado derivado). |
| **ID_Destino** | *referência genérica* | O registro derivado. |
| **ID_Tipo_Relacao** | *referência (Cad_Classe_Sistema, domínio = tipo_relacao_rastreio)* | A natureza da relação. |
| **Campo_Destino** | *texto, opcional* | O campo do destino que recebeu o valor, quando a relação é de um valor e não do registro inteiro. |
| **Valor_Contribuido** | *número, opcional* | A parte do valor da origem que entrou no destino. |
| **ID_Vinculo_Estornado** | *referência (Mov_Rastreio_Vinculo), opcional* | O vínculo que esta linha desfaz. |
| **ID_Evento** | *referência (Mov_Auditoria_Evento)* | O evento que criou o vínculo (autor, momento, causa). |

### 4.2. Natureza da relação (domínio `tipo_relacao_rastreio`, provisório)

`origem_do_dado` (veio de), `gera` (deu origem a), `calcula` (calculado a partir de), `estorna`, `substitui`, `retifica`, `agrupa`, `rateia`, `comprova` (documento ou arquivo que sustenta), `transmite` (conteúdo enviado a uma autoridade), `decide` (decisão do Motor de Regras). Os nomes são meus; domínio **aberto**.

### 4.3. A consulta: precedentes e dependentes

A partir de **qualquer registro**, a tela e a API oferecem duas leituras:

- **Precedentes** (para trás): de onde o dado veio, nível a nível, até a origem primária (o XML recebido, o lançamento manual, a importação).
- **Dependentes** (para frente): o que foi gerado, calculado ou transmitido a partir dele, nível a nível, até o último efeito (a guia paga, o evento aceito pela autoridade, o lançamento contábil).

Cada nó mostra **a entidade, o registro, o rótulo da relação, quem criou e quando, quem alterou por último e quando** (as colunas da seção 3.1) e **a ligação para a trilha de alteração** daquele registro. A profundidade tem limite (parâmetro com vigência, `rastreio_profundidade_maxima`, valor inicial 10, provisório) e o cálculo é por **percurso do catálogo**: `campo_de_referencia` e `tabela_de_origem` são lidos onde já estão, `vinculo_gravado` de `Mov_Rastreio_Vinculo`.

### 4.4. Permissão, e o administrador

A permissão usa o que já existe, `Cad_Permissao` (módulo + ação) e `Cad_Usuario_Escopo` (filial e outras restrições), com **três ações novas** no domínio da coluna `Acao`: `rastrear_origem`, `rastrear_consequencia` e `ver_historico_alteracao`.

| **Regra** | **Efeito** |
|---|---|
| **Por nó** | O usuário vê um nó se tem `visualizar` no **módulo daquele nó**, está no escopo (filial, empresa) e tem a ação de rastreio do sentido pedido. |
| **Nó sem permissão** | Aparece como **«registro de outro módulo, sem permissão»**, **sem dado**, e a cadeia **para ali** (com a indicação de que há mais níveis ocultos). Assim ninguém deduz o conteúdo pelo caminho. Pergunta Q280-5. |
| **Histórico de alteração** | Só com `ver_historico_alteracao` no módulo do registro; valor cifrado só com `ver_dado_sensivel`. |
| **Administrador** | `Cad_Perfil` ganha o campo booleano **`Acesso_Total`**. Perfil com `Acesso_Total` vê **todos os nós**, em ambos os sentidos, e todo histórico, sem depender das ações acima. |
| **Quem consulta também é registrado** | Toda consulta de rastreio grava uma linha em `Mov_Auditoria_Consulta`, **inclusive a do administrador**. O dado sensível continua registrado em `Mov_Acesso_Dado_Sensivel`. Acesso Total não é acesso invisível. Pergunta Q280-6. |

Mov_Auditoria_Consulta

*Seção 4.4 deste documento. Quem consultou a rastreabilidade ou o histórico de um registro, quando, e quanto viu. Serve a auditar quem audita.*

*Vigência: não — imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Consulta** | *identificador* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem consultou. |
| **Data_Hora** | *data/hora* | Quando. |
| **Tipo_Consulta** | *enumeração {precedentes, dependentes, historico_alteracao}* | O que foi pedido. |
| **Entidade** | *texto* | A entidade do registro de partida. |
| **ID_Registro** | *referência genérica* | O registro de partida. |
| **Profundidade_Maxima** | *inteiro, opcional* | A profundidade pedida. |
| **Como_Administrador** | *booleano* | Verdadeiro quando o acesso veio do `Acesso_Total` e não das ações comuns. |
| **Quantidade_Nos** | *inteiro* | Quantos nós foram mostrados. |
| **Quantidade_Nos_Ocultos** | *inteiro* | Quantos ficaram ocultos por falta de permissão. |

## 5. Parte C: Transmissões

### 5.1. Um registro de transmissão único

Cada envio a uma autoridade (ou a um órgão, banco ou plataforma) gera **uma linha** em `Mov_Transmissao_Registro`, **além** da linha da entidade do módulo. A entidade do módulo continua com o que é do leiaute (os campos do S-1200, do R-2010, da NF-e); o registro único guarda **o que é comum e que hoje está espalhado**: a origem, o hash do que saiu, a assinatura, o tipo de envio, o retorno.

Mov_Transmissao_Registro

*Seção 5.1 deste documento. **Uma linha por tentativa de envio.** O conteúdo enviado é guardado **byte a byte** como documento imutável do GED (`ID_Documento_Conteudo`), e o `Hash_Conteudo_Enviado` permite **provar depois** que aquilo é exatamente o que saiu: a conferência recalcula o hash do documento e compara. **Uma retificação, uma exclusão ou uma nova tentativa é sempre uma linha nova** que aponta para a anterior; a linha já enviada **nunca é reescrita**, exceto nos campos do **retorno**, que são preenchidos quando a autoridade responde (e cada mudança vai para a trilha geral, `Mov_Auditoria_Alteracao`).*

*Vigência: não — registro de evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Transmissao_Registro** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa que transmite. |
| **ID_Filial** | *referência (Cad_Filial), opcional* | A filial, quando a transmissão é por filial. |
| **ID_Tipo_Transmissao** | *referência (Cad_Classe_Sistema, domínio = tipo_transmissao)* | O que foi transmitido (seção 5.4). |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal), opcional* | A autoridade, órgão ou plataforma de destino. |
| **ID_Ambiente_Envio** | *referência (Cad_Classe_Sistema, domínio = ambiente_envio)* | `producao` ou `producao_restrita` (domínio da revisão 68, D-N759; `homologacao` é sinônimo). |
| **Entidade_Transmissao** | *texto* | A entidade do módulo que tem o conteúdo (por exemplo `Mov_Esocial_Evento`, `Mov_Reinf_Evento`, `Mov_Dfe_Transmissao`). |
| **ID_Registro_Transmissao** | *referência genérica* | O registro daquela entidade. |
| **Tipo_Envio** | *enumeração {original, retificacao, exclusao_cancelamento, substituicao, nova_tentativa}* | **O que este envio é.** `nova_tentativa` reenvia o mesmo conteúdo (falha de comunicação, lote que não chegou); os outros mudam o conteúdo ou o estado do que a autoridade tem. |
| **ID_Transmissao_Anterior** | *referência (Mov_Transmissao_Registro), opcional* | O envio que este retifica, exclui, substitui ou repete. Vazio no original. **A cadeia de retificações se lê andando por este campo.** |
| **Numero_Recibo_Referenciado** | *código (até 60), opcional* | O recibo **do que está sendo retificado ou excluído**, como a autoridade o conhece (o recibo do evento original no eSocial e na Reinf, o recibo anterior na DCTFWeb). |
| **ID_Motivo_Retificacao** | *referência (Cad_Classe_Sistema, domínio = motivo_retificacao_transmissao), opcional* | Obrigatório em `retificacao`, `exclusao_cancelamento` e `substituicao`. |
| **Justificativa** | *texto, opcional* | O porquê em palavras, obrigatório quando o motivo é `outro`. |
| **Numero_Tentativa** | *inteiro* | 1 no original; cresce a cada `nova_tentativa` do mesmo conteúdo. |
| **Versao_Leiaute** | *código (até 20), opcional* | A versão do leiaute em que o conteúdo foi montado. |
| **ID_Documento_Conteudo** | *referência (Cad_Documento)* | O conteúdo **exato** que saiu (XML assinado, ZIP, arquivo de lote), guardado imutável. |
| **Hash_Conteudo_Enviado** | *código (64)* | O resumo do conteúdo exato, **depois da assinatura e do empacotamento**. |
| **ID_Algoritmo_Digest** | *referência (Cad_Classe_Sistema, domínio = algoritmo_digest_assinatura)* | O algoritmo do resumo (o domínio da revisão 68). |
| **Tamanho_Bytes** | *inteiro* | O tamanho do conteúdo enviado. |
| **ID_Assinatura** | *referência (Mov_Assinatura), opcional* | A assinatura do assinador único (certificado, perfil, hash do conteúdo assinado). Vazio no envio que não assina (autenticação só no transporte). |
| **Data_Hora_Envio** | *data/hora* | Quando saiu. |
| **ID_Usuario_Envio** | *referência (Cad_Usuario)* | **Quem enviou**: pessoa ou agente automático (seção 3.2). |
| **ID_Evento_Auditoria** | *referência (Mov_Auditoria_Evento)* | O evento de auditoria do envio (autor, em nome de, causa). |
| **Resultado** | *enumeração {aguardando_retorno, aceita, aceita_com_ocorrencia, recusada, falha_de_comunicacao, expirada}* | **O desfecho, na mesma régua para todas as autoridades** (seção 5.3). Nasce `aguardando_retorno`. |
| **Codigo_Retorno** | *código (até 20), opcional* | O código principal devolvido pela autoridade. |
| **Descricao_Retorno** | *texto, opcional* | O texto principal do retorno. |
| **Numero_Recibo_Protocolo** | *código (até 60), opcional* | O recibo ou protocolo que **a autoridade devolveu** para este envio. |
| **Data_Hora_Retorno** | *data/hora, opcional* | Quando a resposta chegou. |
| **ID_Documento_Retorno** | *referência (Cad_Documento), opcional* | O retorno **exato**, guardado imutável. |
| **Hash_Retorno** | *código (64), opcional* | O resumo do retorno guardado. |
| **Situacao_Tratamento** | *enumeração {nao_se_aplica, pendente, tratada}* | Em `recusada`, `aceita_com_ocorrencia` e `falha_de_comunicacao` nasce `pendente`; vira `tratada` quando alguém decide o que fazer (corrigir e retificar, reenviar, aceitar). Nos demais, `nao_se_aplica`. |
| **ID_Usuario_Tratamento** | *referência (Cad_Usuario), opcional* | Quem tratou. |
| **Data_Hora_Tratamento** | *data/hora, opcional* | Quando tratou. |

Mov_Transmissao_Ocorrencia

*Seção 5.1 deste documento. **Cada ocorrência que a autoridade devolveu** para um envio: uma rejeição, uma advertência, um aviso. Uma transmissão pode trazer várias. O `Mov_Esocial_Evento_Ocorrencia` **continua** para o que é próprio do eSocial (decisão de matrícula, tratamento por ocorrência); esta entidade é a leitura comum a todas as autoridades, e a carga de uma pela outra é regra do módulo.*

*Vigência: não — imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Transmissao_Ocorrencia** | *identificador* | --- |
| **ID_Transmissao_Registro** | *referência (Mov_Transmissao_Registro)* | O envio a que a ocorrência pertence. |
| **Codigo_Recebido** | *código (até 20)* | O código **como a autoridade devolveu**. |
| **Gravidade** | *enumeração {rejeicao, advertencia, informativo}* | Se a ocorrência **impede** o aceite (`rejeicao`), só alerta, ou só informa. |
| **Texto_Ocorrencia** | *texto* | O texto da autoridade. |
| **Localizacao** | *texto, opcional* | Onde no conteúdo (a tag, o campo, o trecho). |
| **Entidade_Item** | *texto, opcional* | A entidade do item do conteúdo a que a ocorrência se refere (o evento dentro do lote, o documento dentro do lote). |
| **ID_Item** | *referência genérica, opcional* | O item daquela entidade. |
| **Data_Hora_Recebimento** | *data/hora* | Quando a ocorrência chegou. |

### 5.2. A origem do conteúdo

A origem do que foi transmitido **não ganha campo novo**: entra pelo mecanismo da Parte B. Cada registro de origem (a nota, o item da folha, a apuração) é uma relação `transmite` entre a origem e o `Mov_Transmissao_Registro`. Onde o módulo **já** guarda a origem (`Mov_Reinf_Evento_Origem`, `Mov_Dctfweb_Origem`, `Origem_Tipo` e `ID_Origem` do eSocial e do Simples), o catálogo registra a relação como `tabela_de_origem` ou `campo_de_referencia` e **nada é gravado duas vezes**. Onde não há (DES-IF, DeRE, as notas com mais de uma origem), grava-se em `Mov_Rastreio_Vinculo`.

### 5.3. O resultado, na mesma régua

Hoje cada módulo tem a sua lista de situações (7 na NF-e, 6 no eSocial, 8 na Reinf, 7 na DCTFWeb). O `Resultado` do registro único **classifica** o desfecho do **envio** (a situação do módulo continua, com a sua riqueza), e o módulo preenche o `Resultado` pela regra abaixo:

| **Resultado** | **Quando** | **Exemplos nas listas de hoje** |
|---|---|---|
| `aguardando_retorno` | Saiu, a autoridade ainda não respondeu (envio assíncrono). | NF-e `enviada` e `em_processamento`; eSocial `enviado` e `processando`; Reinf `enviado` e `processando`. |
| `aceita` | A autoridade recebeu e aceitou, sem ocorrência. | NF-e `processada`; eSocial e Reinf `aceito`; DCTFWeb `transmitida_pelo_erp` com recibo. |
| `aceita_com_ocorrencia` | Aceitou **com advertência ou alerta**. | NF-e autorizada com alerta (`Autorizado_Com_Alerta`). |
| `recusada` | A autoridade **recusou** o conteúdo. | NF-e `rejeitada`; eSocial e Reinf `rejeitado`. |
| `falha_de_comunicacao` | **Não houve resposta** utilizável (rede, indisponibilidade, certificado). | NF-e `erro_comunicacao`. |
| `expirada` | Passou o prazo sem retorno que se possa esperar. | NF-e `expirada`. |

**Retorno recusado nunca se perde nem se «conserta» no lugar**: o envio recusado fica como está, com as ocorrências, com `Situacao_Tratamento` = `pendente`; a correção é **um novo envio** (`retificacao` ou `nova_tentativa`) apontando para ele, e só então o recusado passa a `tratada`. **A fila de tratamento da recusa** é, portanto, uma consulta: `Resultado` em (`recusada`, `aceita_com_ocorrencia`, `falha_de_comunicacao`) e `Situacao_Tratamento` = `pendente`.

**Mapeamento das situações dos módulos para o `Resultado`**: provisório, fechado módulo a módulo na onda de cada um; **nenhuma situação do módulo é apagada**.

### 5.4. Tipos de transmissão (domínio `tipo_transmissao`, provisório)

`nfe`, `nfce`, `cte`, `mdfe`, `nfse_nacional`, `nfse_municipal`, `nfcom`, `evento_dfe`, `esocial`, `reinf`, `dctfweb`, `desif`, `dere`, `efd_contribuicoes`, `efd_icms_ipi`, `ecd`, `ecf`, `simples_nacional`, `integra_contador`, `plataforma_cbs_ibs` e `remessa_bancaria`. **Aberto**: transmissão nova é valor novo. Os nomes são meus. **Motivos de retificação** (domínio `motivo_retificacao_transmissao`, provisório): `erro_de_dado`, `mudanca_de_calculo`, `mudanca_de_base_legal`, `solicitacao_da_autoridade`, `decisao_administrativa_ou_judicial`, `outro`.

### 5.5. Regras que ligam o registro único aos módulos

1. **Toda transmissão tem exatamente uma linha de registro por tentativa**, criada **antes** do envio (com o conteúdo e o hash) e completada quando o retorno chega. Envio sem registro é recusado pelo sistema.
2. **O hash é do que saiu**, depois da assinatura e do empacotamento. O `Hash_Evento` da Reinf, o `Hash_Xml` da DCTFWeb e o `Hash_Zip` do histórico do eSocial **ficam** como estão; o do registro único é o **oficial** da evidência.
3. **Retificação coerente**: onde a entidade do módulo já tem o seu campo (`ID_Evento_Retificado`, `ID_Evento_Relacionado`, `ID_Declaracao_Anterior`, `ID_Nfse_Substituida`), **ele e o registro único dizem a mesma coisa**; divergência é ocorrência do módulo.
4. **Conferência de integridade**: uma rotina recalcula o hash dos documentos guardados e compara. Diferença é ocorrência grave e vira evento de auditoria.
5. **Reenvio em lote** (por exemplo, o lote da Reinf com vários eventos): uma linha **do lote** (`Mov_Reinf_Lote` é a entidade do módulo) e uma linha **de cada evento** quando o evento tem retorno próprio; as ocorrências apontam o item pelo `Entidade_Item` e `ID_Item`.
6. **DeRE**: o registro único já cobre o **arquivo gerado**; **a entidade da declaração fica para depois do manual oficial** (Q198-12). Até lá, a DeRE tem origem, hash, retorno e retificação como as outras.

## 6. Três exemplos

**1. Uma nota de entrada cai no estoque, no contas a pagar e na apuração; quem lançou?** O XML chega pela distribuição de DF-e (`Mov_Dfe_Distribuicao`), o agente «Distribuição de DF-e» cria `Mov_Nota_Fiscal_Entrada` (autor: o agente; `ID_Evento_Causa`: o evento da importação; `ID_Usuario_Em_Nome_De`: vazio, foi agendamento; responsável: o usuário indicado no cadastro do agente). A conferência é feita por uma pessoa: segundo evento, com o autor dela. O **precedente** da nota é o XML e a distribuição; os **dependentes** são o movimento de estoque (`Mov_Estoque_Movimento`), o título a pagar (`Mov_Titulo`), os itens da apuração (`Mov_Apuracao_Tributo_Item`) e a escrituração. O comprador, sem permissão da contabilidade, vê o estoque e o título e vê a apuração como «registro de outro módulo, sem permissão». **Essa cadeia é um exemplo ilustrativo:** a real é a que o catálogo registrar módulo a módulo.

**2. Um evento do eSocial é recusado e retificado.** O `Mov_Esocial_Evento` S-1200 nasce de um item da folha (relação `transmite`, origem = item da folha). O envio 1 grava `Mov_Transmissao_Registro` (`original`, conteúdo e hash guardados, `ID_Assinatura` do assinador). A autoridade devolve a rejeição: `Resultado` = `recusada`, duas linhas em `Mov_Transmissao_Ocorrencia` (`Gravidade` = `rejeicao`), `Situacao_Tratamento` = `pendente`, e o evento cai na fila. O RH corrige o dado (a trilha de alteração guarda quem corrigiu, o valor anterior e o novo) e reenvia: o envio 2 é `retificacao` (se o 1 tinha sido aceito) ou `nova_tentativa` (se foi recusado), com `ID_Transmissao_Anterior` = 1 e novo hash. O envio 1 passa a `tratada`. **Qualquer pessoa consegue ler a história inteira andando pelo `ID_Transmissao_Anterior`.**

**3. Alguém altera um salário e a folha muda.** O campo de salário do vínculo é dado sensível: o evento de alteração guarda quem, quando e por quê (a Régua, se foi exceção), e os valores anterior e novo **cifrados**. Quem tem `ver_historico_alteracao` no módulo de Folha e RH vê que houve alteração e por quem, e só quem tem também `ver_dado_sensivel` vê os valores. O **dependente** do salário alterado é o cálculo da folha (`calcula`, com `Valor_Contribuido`), e dali o S-1200, a guia e o título. O administrador percorre tudo, e a consulta dele fica em `Mov_Auditoria_Consulta`.

## 7. O que já existe e **não** muda

Os campos de autoria de negócio (`ID_Usuario_Confirmacao`, `ID_Usuario_Decisao`, `ID_Gestor_Registro`…) **ficam**: dizem quem **decidiu** ou **confirmou** e não são o autor técnico. `Mov_Decisao_Motor` e `Mov_Motor_Regra_Aplicacao_Log` ficam (são a decisão do Motor). `Mov_Acesso_Dado_Sensivel` fica (acesso a dado sensível). As tabelas de origem e as de histórico (`Mov_Esocial_Historico_*`, `Cad_Participante_Historico_*`) ficam. A versão com vigência continua sendo o histórico dos 281 mestres; a trilha geral **complementa** o que muda **sem** versão.

## 8. Impacto no dicionário, se aprovado (nada aplicado)

| **Item** | **Efeito** |
|---|---|
| Entidades novas | **7**: `Mov_Auditoria_Evento`, `Mov_Auditoria_Alteracao`, `Cad_Rastreio_Relacao`, `Mov_Rastreio_Vinculo`, `Mov_Auditoria_Consulta`, `Mov_Transmissao_Registro` e `Mov_Transmissao_Ocorrencia`. **1 mestre** novo (`Cad_Rastreio_Relacao`). |
| Entidades existentes | `Cad_Usuario` (+3 campos, `ID_Participante` opcional) e `Cad_Perfil` (+1 campo, `Acesso_Total`); `Cad_Permissao.Acao` ganha 3 valores. |
| Domínios novos em `Cad_Classe_Sistema` | **5**: `tipo_acao_auditoria`, `canal_acao_auditoria`, `tipo_relacao_rastreio`, `tipo_transmissao` e `motivo_retificacao_transmissao`. |
| Parâmetros novos | **4** valores no domínio `parametro_vigente`: `auditoria_nivel_trilha`, `auditoria_exige_motivo`, `auditoria_prazo_guarda_meses` e `rastreio_profundidade_maxima`, com a carga inicial da seção 3.5. |
| Convenção | Nova seção na Fase 0 (**padrão de autoria**): as quatro colunas em toda tabela, geradas pelo DDL. |
| Onde entra | Fase 0 (documento 01): autoria, trilha, rastreabilidade, usuário e perfil; transmissão e ocorrência em **Contabilidade e Fiscal** (documento 10), onde ficam as transmissões fiscais, com o eSocial lendo o mesmo registro. |
| Ordem de construção | **Antes dos módulos de negócio**: a convenção de autoria, o agente automático e a trilha são **base**; cada módulo novo já nasce com o catálogo de relações. Para os módulos **já desenhados**, o catálogo inicial sai do dicionário (os campos de referência) por script, sem desenho módulo a módulo. |

**Contagens se aprovado** (medidas no texto deste documento): quadro abaixo, com o mesmo programa do documento 279.

| **Medida** | **Revisão 68** | **Se aprovado** | **Diferença** |
|---|---|---|---|
| Entidades | 1.297 | **1.304** | **+7** |
| Campos | 15.277 | **15.383** | **+106** (102 nas entidades novas, 4 nas existentes) |
| Chaves estrangeiras (FK) | 3.876 | **3.907** | **+31** (30 nas novas, 1 em `Cad_Usuario.ID_Usuario_Responsavel`) |
| Cadastros mestres | 281 | **282** | **+1** (`Cad_Rastreio_Relacao`) |
| Domínios de `Cad_Classe_Sistema` | 392 | **397** | **+5** |
| Tabelas físicas previstas | 1.578 | **1.586** | **+8** (7 entidades e 1 tabela de versão) |
| Colunas físicas de autoria (geradas, fora da contagem de campos) | 0 | **6.344** | 4 em cada uma das 1.586 tabelas |

As entidades novas, medidas pelo programa: `Mov_Auditoria_Evento` 20 campos e 9 FK; `Mov_Auditoria_Alteracao` 6 e 1; `Cad_Rastreio_Relacao` 14 e 1; `Mov_Rastreio_Vinculo` 10 e 3; `Mov_Auditoria_Consulta` 10 e 1; `Mov_Transmissao_Registro` 33 e 14; `Mov_Transmissao_Ocorrencia` 9 e 1. **Nenhuma FK aponta para entidade inexistente e nenhum nome colide com o dicionário.** Os totais da coluna «Se aprovado» são a soma da revisão 68 medida (documento 279) com estas medições; o DDL (FK físicas, índices, comentários) **não foi recalculado**.

## 9. Limites e riscos que você deve saber

- **Volume.** Trilha por campo em toda entidade alterável é a maior fonte de linhas do sistema. O desenho **permite** reduzir por parâmetro (`cabecalho` ou `nenhum` por entidade) e particionar por mês e arquivar depois do prazo, mas isso é decisão de **infraestrutura** (framework, D-12), não do dicionário.
- **LGPD.** A trilha guarda dado pessoal (valor anterior de salário, endereço de rede). Por isso o valor cifrado e o `Origem_Rede` ficam atrás de `ver_dado_sensivel`, e **a trilha tem o prazo de guarda como parâmetro**: guardar para sempre também é risco.
- **Transmissão antiga.** O registro único vale **daqui para frente**. O que já foi transmitido pelo sistema anterior não tem conteúdo guardado: a carga inicial não inventa hash; entra `Situacao_Dado` provisória na migração, se houver.
- **O resultado é leitura comum.** O mapeamento das situações de cada módulo para `Resultado` é o ponto mais sujeito a ajuste; por isso é provisório.
- **Não verifiquei normas.** Os prazos de guarda por tipo (folha, eSocial, Reinf, nota) dependem do contador. Os 5 anos são os do Motor de Regras, não um prazo legal verificado por mim.
- **Não li os módulos fora do dicionário** (documentos 14 a 20, 22 e 33 em diante, e os de desenho 250, 252 e 259) em busca de outro campo de autoria ou de hash; a tabela da seção 2.3 é **dos campos das entidades**.

## 10. Perguntas para você

**Recomendação marcada em todas; se «seguir com as recomendações», aplico todas.**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q280-1 | **Autoria por convenção.** Quatro colunas (`Criado_Em`, `ID_Agente_Criacao`, `Alterado_Em`, `ID_Agente_Alteracao`) em toda tabela, geradas pelo DDL e descritas uma vez na Fase 0, sem repetir nas 1.297 entidades? | **Sim.** |
| Q280-2 | **Trilha de alteração.** Valor anterior e novo de **todo campo de toda entidade alterável**, com exceções por parâmetro (e não só dos campos sensíveis, como eu recomendava na Q246-3)? | **Sim, todos**, com `nenhum` só nas tabelas técnicas da seção 3.5. Responde a Q246-3. |
| Q280-3 | **Agente automático.** O `Cad_Usuario` passa a ter tipo (pessoa, rotina, integração, Motor, importação, portal), um **responsável** para o agente que não é pessoa, e o evento guarda **em nome de** quem disparou? | **Sim.** |
| Q280-4 | **Rastreabilidade em dois níveis.** Catálogo de relações (gerado do dicionário) e vínculo gravado **só onde falta campo ou tabela de origem**, com a regra «módulo novo só é aceito com as relações registradas»? | **Sim.** |
| Q280-5 | **Nó sem permissão.** Aparece como «registro de outro módulo, sem permissão» e a cadeia **para ali**, em vez de sumir ou de continuar? | **Aparecer oculto e parar.** |
| Q280-6 | **Administrador.** `Acesso_Total` vê todos os nós, todo histórico e o dado sensível, **mas toda consulta fica registrada** em `Mov_Auditoria_Consulta`? | **Sim.** |
| Q280-7 | **Inviolabilidade.** Cada evento de auditoria leva o hash do anterior (cadeia por empresa), com conferência periódica? | **Sim.** |
| Q280-8 | **Transmissões.** Um **registro único** de envio para todas as autoridades, **mantendo** as entidades de cada módulo, em vez de completar cada uma com hash, origem e retificação? | **Sim, o registro único.** |
| Q280-9 | **Retorno e recusa.** Recusa fica `pendente` até alguém tratar; a correção é **sempre um envio novo** que aponta para o anterior, e o envio já feito só muda nos campos de retorno? | **Sim.** |
| Q280-10 | **Prazo de guarda.** Começar com 60 meses para tudo, provisório, e levar ao contador a pergunta do prazo por tipo (nota, folha, eSocial, Reinf)? | **Sim.** |
| Q280-11 | **DeRE.** Cobrir o arquivo gerado com o registro único agora e deixar a entidade da declaração para depois do manual oficial (Q198-12)? | **Sim.** |

**Próximos números: D-N764, documento 281.**

# Origem: documento 281

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026. **Parcialmente superado pelos documentos 282 e 283 (ver a seção 2.8).***

## Leitura dos documentos restantes e correções ao documento 280 — Documento 281

*Você escreveu **«ler todos os documento que não foram lidos»**. Li os documentos numerados que eu ainda não tinha lido nesta sessão (115, 138 a 270, mais 94 e o LEIA-ME), **comparando com o desenho da auditoria universal do documento 280**. O resultado mais importante é uma **correção**: o documento 280 descreveu as transmissões de forma incompleta e ignorou um prazo de guarda que já existe. **Nada foi alterado no dicionário**; este documento relata e propõe.*

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 69 (04/12/2026; documento 284; D-N770): as Q281-2 a Q281-5 aprovadas entraram pelo desenho do documento 282 (guarda do transmitido pelo `Cad_Obrigacao_Guarda_Arquivo`, régua comum de resultado, DeRE pelo envio e retorno). A Q281-1 foi detalhada no documento 283.*

## 1. Resultado em uma frase

**O documento 280 só olhou 8 das pelo menos 16 famílias de transmissão que o dicionário já modela, e por isso concluiu que «só 2 das 8 guardam o hash do que foi enviado».** Com as famílias que faltavam, **pelo menos 7 já guardam hash**, várias já têm retificação encadeada, recibo e retorno, e o registro único de transmissão que propus **duplicaria** campos que existem. Proponho trocar o registro único por **um catálogo que aponta para o que já existe** e completar só o que falta (seção 5).

## 2. O que li, e como (limites honestos)

A pasta tem **143 arquivos** (inclusive os que eu já tinha lido), na casa de 15 MB (o 250 sozinho tem 612 KB). **Não li todos linha a linha.** O que fiz:

| **Como** | **Documentos** |
|---|---|
| **Índice e contagem automática** (título, tamanho, ocorrências de hash, autoria, recibo, retorno, retificação) | todos os arquivos `.md` da pasta |
| **Leitura completa dos trechos que afetam o 280** | 250 (seções 4.1 a 4.7, 4.12 e 4.13: o motor bancário, a mensagem, o histórico da remessa, os campos de retorno), 252 (3.2 e 3.3: retorno do FGTS e guia), 259 (3.1 e 3.2: retorno por trabalhador e importação por lote), 222 (3.9 e 3.10: prazo de guarda), 94 (início: perfis) |
| **Busca dirigida (hash, autoria, guarda, rastreio) com leitura do contexto** | 167, 183, 192, 226, 227, 230, 241, 243, 246, 263, 265, 267, 268, 270 |
| **Só índice e contagem** (os assuntos não tocam o 280: regimes setoriais, combustíveis, automotivo, IPI, LC 214/225/227, bônus da CSLL, depreciação, estoque proativo e as consolidações de revisão 28 a 66) | demais |

**Não li inteiros:** o 250 fora das seções acima (as fontes dos bancos, as regras R1 a R109 e as perguntas), o 252 (resto), o 259 (resto), o 188 (440 KB, perguntas ao contador) e o 167 (150 KB, cobertura da EFD). **Posso ler esses a seguir**, se você quiser; o que li não indica nada nesses trechos que mude a conclusão, mas não afirmo que não haja.

## 3. O que achei

### 3.1. As transmissões que o 280 não listou

Medi o dicionário (revisão 68) procurando entidades com recibo, protocolo, hash, data de envio ou código de retorno: **64 entidades** têm algum desses campos. As famílias que o 280 omitiu:

| **Família** | **Entidades** | **O que já guarda** |
|---|---|---|
| **SPED: EFD ICMS/IPI, EFD-Contribuições, ECD, ECF** | `Mov_Escrituracao_Arquivo` (+ `Mov_Escrituracao_Arquivo_Validacao`, `Mov_Ecf_Periodo`) | Hash do arquivo gerado (`Hash`), **hash do recibo** (`Hash_Escrituracao`), arquivo assinado, certificado, **recibo**, **recibo anterior**, **hash do arquivo substituído**, `ID_Arquivo_Substituido`, número da versão, `Status`, resultado do validador, quem fechou e quando. **É a trilha mais completa do dicionário**, e o 280 não a viu. |
| **MIT / DCTFWeb (apuração)** | `Mov_Mit_Apuracao` | `Hash_Arquivo`, `Numero_Retificacao`, `ID_Apuracao_Anterior`, canal de envio, resultado da validação, protocolo de encerramento, `Status`. |
| **Bancos (CNAB e API)** | `Mov_Banco_Mensagem`, `Mov_Remessa_Bancaria` (+ `_Evento`), `Mov_Retorno_Bancario` (+ `_Item`) | **Idempotência** (`Chave_Idempotencia`), direção, tentativa, próxima tentativa, `Status` de 7 valores, código e descrição do retorno, corpo enviado e recebido como documentos, **`Hash_Arquivo`** na remessa e no retorno (recusa o mesmo retorno duas vezes), **histórico de situação da remessa** com o responsável e a mensagem que causou a mudança, e o **código bruto do banco** guardado no item (para que trocar o mapa de ocorrências não reescreva o que o banco disse). |
| **FGTS** | `Mov_Fgts_Guia` (+ `_Debito`), `Mov_Esocial_Retorno_Fgts` | Guia refeita (`ID_Fgts_Guia_Substituida`, situação `substituida`), origem da importação, retorno que **substitui o anterior** (`Situacao_Vigencia`, `ID_Retorno_Anterior`), XML do retorno inteiro, recibo de origem. Não há hash (a guia vem de relatório, sem API). |
| **Retornos do eSocial com dado** (S-5001, 5002, 5003, 5011, 5012, 5013) | `Mov_Esocial_Retorno_Trabalhador`, `Mov_Esocial_Retorno_Fgts`, `Mov_Esocial_Retorno` | O mesmo padrão: retorno novo da mesma chave vira `vigente` e o antigo `substituido`; liga ao evento enviado pelo recibo (`Numero_Recibo_Base`, `ID_Evento_Esocial`). |
| **Importação de arquivo (entrada)** | `Mov_Rh_Folha_Externa_Lote` (S-1000, 1005, 1010, 1020, 1070 e folha externa), `Mov_Carga_Tabela_Oficial`, `Mov_Duimp_Importacao`, `Mov_Ecf_Importacao_Bloco`, `Mov_Esocial_Historico_Pedido` | **Hash do arquivo** (o mesmo hash já importado barra), arquivo guardado, **usuário e data e hora**, situação, «tudo ou nada». O lote é o **autor lógico** de tudo que a importação criou. |
| **Outras** | `Mov_Cbs_Solicitacao` (hash do arquivo baixado), `Mov_Cooperativa_Listagem_Envio` (hash, recibo), `Mov_Simples_Declaracao_Anual` e `Mov_Mei_Declaracao_Anual` (recibo), `Mov_Doi_Declaracao` (recibo), `Mov_Documento_Fiscal_Entrega_Xml`, `Mov_Filial_Evento_Cadastral` (protocolo), `Mov_Dfe_Evento` (`Hash_Comprovante`, `Data_Hora_Hash`), `Mov_Documento_Fiscal` (`Hash_Xml` do XML autorizado) | Cada uma com um pedaço da trilha. |

**Correção da frase do 280.** Com estas, **guardam hash do que foi gerado ou enviado: SPED, Reinf, DCTFWeb, MIT, CBS, cooperativas e bancos (7)**; **não guardam: NF-e (transmissão), NFS-e, eSocial (evento), Simples e Integra Contador, DES-IF, FGTS**. A pergunta «qual o hash do que foi enviado?» tem resposta em **7 das 16 famílias**, só que **em campos de nomes diferentes** (`Hash`, `Hash_Arquivo`, `Hash_Evento`, `Hash_Xml`, `Hash_Escrituracao`).

**O ponto sobre os «sete jeitos».** O 280 dizia que o assunto estava modelado «de sete jeitos». São **mais de dez**, e **o jeito mais completo (SPED) e o mais disciplinado (bancos, com idempotência) ficaram fora da conta**. A conclusão de que falta uniformidade continua certa; a de que falta hash na maioria **não**.

### 3.2. O prazo de guarda já existe (e o 280 propôs outro)

O 280 propôs o parâmetro `auditoria_prazo_guarda_meses` (60, provisório). **Já existe, desde a revisão 45 (Q188-7, D-N584):** `Cad_Obrigacao_Guarda_Arquivo` (5 anos **da última transmissão aceita**, **reiniciado a cada retificação**, em todas as versões do período), `Mov_Escrituracao_Retencao_Fiscalizacao` (retenção sem prazo enquanto houver fiscalização) e, em `Mov_Escrituracao_Arquivo`, `Data_Descarte_Prevista` e `Retido_Por_Fiscalizacao`. Há ainda `Cad_Obrigacao_Decadencia` (a decadência do tributo, outro prazo). O fundamento legal segue aberto com o contador (C27).

**Consequência:** a trilha de auditoria **de um registro transmitido** deve seguir **o mesmo prazo e a mesma suspensão por fiscalização** do arquivo. Para o resto (alterações comuns), o parâmetro do 280 continua útil, mas **não deve ser uma segunda regra para o mesmo assunto**.

### 3.3. A autoria de negócio também usa `Participante`

No 250, o histórico da remessa (`Mov_Remessa_Bancaria_Evento`) usa `ID_Participante_Responsavel`, e no `Mov_Mit_Apuracao` também. O 280 só contou os campos `ID_Usuario…` (74 campos, 71 entidades). **Há autoria escrita com `ID_Participante_…` que a contagem não pegou.** Não muda o desenho (são fatos de negócio e ficam), mas o número «74» é **parcial**; refaço a contagem se você aprovar o 280.

### 3.4. O que confirmou o 280

| **Ponto do 280** | **O que achei** |
|---|---|
| Autoria automática (agente) | O lote de importação (`Mov_Rh_Folha_Externa_Lote`) já guarda **usuário, data e hora, hash e situação**; o tipo de agente `importacao` e o `ID_Evento_Correlacao` apontando para o lote **encaixam** sem mudança. |
| «Guardar o que o outro lado disse como veio» | O 250 já aplica: `Codigo_Bruto_Banco` e `Motivo_Baixa` copiado do mapa. O `Valor_Cifrado`/valor anterior do 280 segue a mesma ideia. |
| Retorno novo substitui o anterior sem apagar | Padrão do eSocial e do FGTS (`vigente`/`substituido`). O 280 (recusa tratada por **novo envio** que aponta para o anterior) é **compatível**. |
| Lacuna de auditoria geral (nº 12 do 246, 35%) | Confirmada: só existem `Mov_Acesso_Dado_Sensivel` e `Mov_Motor_Regra_Aplicacao_Log`, mais históricos por assunto. |
| DeRE sem entidade de declaração | Continua (Q198-12); o 94 só repete que o perfil é «previsto». |

## 4. Os resultados de cada família não são iguais

O 280 propunha 6 resultados comuns (aceita, aceita com ocorrência, recusada, falha de comunicação, expirada, aguardando retorno). As listas **que já existem**: `Mov_Banco_Mensagem.Status` (pendente, enviada, aceita, rejeitada, erro transiente, erro definitivo, **duplicada**), `Mov_Dfe_Transmissao.Situacao` (7), `Mov_Esocial_Evento.Status` (6), `Mov_Reinf_Evento.Status` (8), `Mov_Dctfweb_Declaracao.Status` (7), SPED `Status`. **Valores que o 280 não tinha e que existem:** `duplicada` e `erro_transiente` com **próxima tentativa** (bancos), **recibo recebido e arquivo substituído** (SPED). Uma régua comum é possível **por tradução** (cada valor local aponta para um resultado comum), **não substituindo** o valor local, igual ao mapa de ocorrências do 250.

## 5. O que proponho mudar no 280 (nada aplicado)

| **Opção** | **O que é** | **Efeito** |
|---|---|---|
| **A. Manter o 280 como está** | Tabela única `Mov_Transmissao_Registro` (33 campos) e `Mov_Transmissao_Ocorrencia`, uma linha por envio. | **Duplica** hash, recibo, anterior e retorno de pelo menos 7 famílias; dois lugares para a mesma verdade, e o risco de divergirem. |
| **B. Catálogo + completar o que falta** (**recomendo**) | Em vez da tabela única: (1) **um catálogo versionado** `Cad_Transmissao_Familia` que diz, **por família**, qual entidade guarda o envio e **qual campo é** o hash, o recibo, o envio anterior, o resultado, o conteúdo e a origem, e **como o valor local se traduz** num resultado comum; (2) **painel único** de transmissões lendo o catálogo (a pergunta «qual o hash, de onde veio, o que respondeu, o que retifiquei» responde em qualquer família); (3) **completar só o que falta**: hash do enviado no eSocial, na NFS-e, no Simples/Integra Contador, no DES-IF e no FGTS; ligação `ID_Assinatura` para `Mov_Assinatura` onde a transmissão é assinada. | **Uma entidade nova** (o catálogo) e poucos campos, em vez de duas entidades grandes; **mantém** a verdade onde ela já está. Segue o seu padrão (D-N720: «sem entidade nova»; o 252 e o 259 repetem o padrão do retorno do eSocial). |
| **C. Misto** | Opção B e, **só para o que não tem entidade própria** (DeRE, depois do manual oficial), a tabela única. | Cobre a lacuna do DeRE sem duplicar o resto. |

**Os campos de autoria e a rastreabilidade (partes A e B do 280) não mudam.** `Mov_Rastreio_Vinculo` e `Cad_Rastreio_Relacao`, do 280, continuam, e o catálogo das famílias de transmissão é **um tipo de relação** dentro dele (o retorno aponta para o envio, o envio para a origem). **O parâmetro de guarda** passa a **obedecer** `Cad_Obrigacao_Guarda_Arquivo` para registro transmitido (seção 3.2).

**Não calculei as novas contagens** (entidades, campos, FK) da opção B; só o faço quando você escolher, porque dependem de quais famílias entram.

## 6. Perguntas para você

**Recomendação marcada em todas.**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q281-1 | **Registro único (opção A) ou catálogo (opção B/C)?** Isto **substitui a Q280-8**. | **B** agora; **C** para o DeRE quando o manual oficial vier. |
| Q281-2 | **O prazo de guarda da trilha de um registro transmitido** segue `Cad_Obrigacao_Guarda_Arquivo` (5 anos da última transmissão, reinício na retificação, suspensão em fiscalização), e o parâmetro de 60 meses fica **só para alteração comum**? **Ajusta a Q280-10.** | **Sim.** |
| Q281-3 | **Régua comum de resultado por tradução** (cada valor local aponta para um resultado comum, sem trocar o valor local)? | **Sim.** |
| Q281-4 | **Completar o hash do enviado** no eSocial, na NFS-e, no Simples/Integra Contador, no DES-IF e no FGTS, e ligar cada envio assinado a `Mov_Assinatura`? | **Sim**, no hash do conteúdo exato após a assinatura, como o 280 definiu. |
| Q281-5 | **Ler o resto** (250 fora do desenho, 252, 259, 188 e 167 inteiros) antes de você escolher? | **Não é necessário**; faço se você pedir. |

Se você disser **«seguir com as recomendações»**, o 280 passa à **versão 2** com a opção B (catálogo e campos que faltam), o prazo de guarda alinhado e as contagens recalculadas, **ainda sem aplicar** ao dicionário. As Q280-1 a Q280-7, Q280-9 e Q280-11 **não mudam**.

## 7. O que fica aberto

- **Respostas à Q281-1 a Q281-5** e às Q280-1 a Q280-7, Q280-9 e Q280-11 (documento 38, seções 1.58 e 1.59).
- Pendências anteriores: aceitar o 3.876 como contagem oficial das FK; os 45 domínios sem campo (prioridade: `motivo_baixa_titulo_bancario` e `tipo_chamado_portal`); as duas entidades `Mov_` isoladas; e as perguntas ao contador do 188.

**Próximos números: D-N765, documento 282.**

# Origem: documento 282

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026. *

## Auditoria universal, versão 2: histórico completo, grafo de rastreio e trilha independente — Documento 282

*Você corrigiu o desenho do documento 280 em dois pontos: **(1)** a rastreabilidade **não é linear**: uma nota pode ir do fiscal direto para o contábil, outra do fiscal para o estoque e do estoque para a contabilidade; **(2)** a auditoria **não pode ficar em quatro campos na tabela**, porque isso guarda só a última alteração: você precisa do **histórico de todas as alterações, mesmo que o registro mude 100 vezes**, e, se o rastro ficasse no registro de origem e ele fosse apagado, **perderia o rastro**: **os registros de auditoria têm de ser independentes das tabelas de origem**. Este documento refaz o 280 com isso e incorpora a leitura do 281. **Nada foi aplicado ao dicionário.***


> **Situação (04/12/2026):** Alberto aprovou as **Q282-1 a Q282-12** («seguir com as recomendações»; D-N766 e D-N769); entram no próximo «consolidar». **Não resta pergunta aberta neste documento.** A restauração do que foi apagado (rollback), que este documento não descrevia, está no **documento 283**.

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 69 (04/12/2026; documento 284; D-N770): as Q282-1 a Q282-12 entraram no dicionário (Fase 0, seção 43; Contabilidade e Fiscal, seção 63). Contagem medida pelo programa de auditoria: **1.307 entidades, 15.424 campos, 3.912 FK, 284 mestres, 397 domínios**, igual à prevista aqui (seção 7). Três acréscimos meus estão no documento 284, seção 4.*

## 1. Resumo

**Você tem razão nos dois pontos, e eles pegam em partes diferentes do 280.**

| **Ponto seu** | **O que o 280 fazia** | **O que muda** |
|---|---|---|
| **Histórico completo** | A trilha de alteração (`Mov_Auditoria_Evento` e `_Alteracao`) **já** guardava todas as alterações, uma linha por campo e por evento. Mas a **convenção das quatro colunas** (`Criado_Em`, `ID_Agente_Criacao`, `Alterado_Em`, `ID_Agente_Alteracao`) em toda tabela guardava só **o último** autor. | **As quatro colunas saem** (Q280-1 fica sem efeito). «Quem criou» e «quem alterou por último» passam a ser **leituras da trilha**, nunca colunas. O evento ganha o **número da alteração** do registro (1, 2, … 100) e o **rótulo do registro** como era na hora. |
| **Independência da origem** | A trilha de alteração já referenciava a entidade por **texto e identificador**, sem chave estrangeira. Mas a **rastreabilidade** era **lida dos campos** das tabelas de origem (nível 1) e só o resto era gravado (nível 2); e as **transmissões** do 281 ficariam nas entidades de cada módulo. Se a origem fosse apagada, o rastro sumia. | **Toda aresta do rastreio é gravada** na hora, numa tabela própria, com o **rótulo das duas pontas**; **todo envio e todo retorno de transmissão é gravado** numa tabela própria, **independente** da entidade do módulo. Nada da auditoria depende de a origem continuar existindo. |
| **Rastreio não linear** | O 280 falava em «nível a nível», «cadeia» e «a cadeia para ali». | O rastreio é um **grafo**: um nó tem **vários pais e vários filhos**, o mesmo nó pode ser alcançado por **caminhos de tamanhos diferentes**, e o que está oculto por permissão **bloqueia só o seu caminho**. |

**Custo se aprovado (calculado por mim, a conferir com o programa de auditoria depois de aplicar):** **10 entidades novas** (as 7 do 280 viram 10, porque a transmissão passa a ter envio, retorno e catálogo), **4 campos novos em 2 entidades existentes**, **nenhuma coluna de autoria nas 1.297 tabelas**. Contagem: **1.307 entidades, 15.422 campos, 3.911 FK, 284 mestres e 397 domínios**.

## 2. A trilha de alteração: histórico completo e independente

### 2.1. As quatro colunas saem

A convenção da seção 3.1 do 280 **é retirada**. Nenhuma tabela ganha colunas de criação e alteração. **Razão:** coluna na tabela guarda um estado, não uma história; a própria tabela é o que pode ser alterado, e, se o registro for apagado, as colunas vão com ele. O autor e o momento de cada ato ficam **só** na trilha.

**«Criado por», «criado em», «alterado por último», «alterado em» e «número de alterações»** aparecem em toda tela e relatório como **leitura da trilha** (o primeiro e o último evento do registro). Se o desempenho pedir, cria-se **um índice derivado e reconstruível** a partir da trilha; **nunca** uma fonte da verdade.

### 2.2. O que a trilha guarda (ajustes sobre o 280)

`Mov_Auditoria_Evento` (um evento por ação) e `Mov_Auditoria_Alteracao` (uma linha por campo e por evento) **continuam como no 280**, com **três campos novos no evento** (de 20 para **23**):

| **Campo novo** | **Regra** |
|---|---|
| `Sequencia_Registro` | **O número da alteração daquele registro**: 1 na criação, 2 na primeira alteração, 100 na centésima. Único por entidade e registro; **permite reconstruir o registro em qualquer ponto** e achar buracos. |
| `Rotulo_Registro` | **Como o registro se chamava na hora** («NF-e 1234, série 1, fornecedor X»). Fica legível mesmo que o registro seja apagado ou renomeado. |
| `Nome_Usuario_Registrado` | O nome e o login **do autor na hora**. Fica legível mesmo que o usuário seja inativado ou alterado. |

**Reconstituição.** Criação = uma linha por campo com o valor novo; alteração = só os campos que mudaram; **exclusão = uma linha por campo com o valor anterior** (a imagem completa do registro no momento em que foi apagado). Repetir a trilha do registro, em ordem de `Sequencia_Registro`, **reconstrói o registro em qualquer data**, inclusive de um registro que já não existe.

### 2.3. As regras da independência

| **Regra** | **Efeito** |
|---|---|
| **Sem chave estrangeira para a origem** | O registro auditado é referenciado por **entidade (texto) e identificador (texto)**, como no 280; **nunca** por FK. Apagar ou alterar a origem **não toca** a trilha. |
| **Exclusão também é evento** | Apagar um registro **grava o evento e a imagem completa antes de apagar**, na mesma transação. Sem a gravação, a exclusão é recusada. |
| **Só a regra de guarda apaga** | Nenhuma tela, rotina ou cascata apaga linha de auditoria. Só o descarte pelo prazo de guarda (seção 5), com registro próprio. |
| **A trilha é gravada pela camada de persistência, na mesma transação** | Se o dado gravou, a trilha gravou; se a trilha falhou, o dado não grava. |
| **Alteração por fora do sistema** | Um comando direto no banco **escapa** da camada de persistência. Para pegá-la, a trilha precisa de **gatilhos no banco** como segunda rede, **ou** o acesso direto ao banco de produção é proibido por regra. **Peço a sua decisão (Q282-2).** |
| **Cadeia de hash** | Como no 280: cada evento leva o hash do anterior, por empresa, com conferência periódica. |

## 3. A rastreabilidade como grafo

### 3.1. O que é o grafo

**Nó** = um registro (entidade e identificador). **Aresta** = «este nó veio daquele», com a natureza da relação e, quando fizer sentido, **a parte do valor** que veio. Um nó pode ter **vários pais** (um lançamento contábil que nasce de uma nota **e** de uma movimentação de estoque) e **vários filhos** (uma nota que gera escrituração fiscal, movimento de estoque, título e lançamento contábil). **Não há «nível» fixo:** o mesmo nó pode ser alcançado por um caminho curto e por um longo.

| **Exemplo** | **Caminhos no grafo** |
|---|---|
| **Nota de entrada de mercadoria** | Nota → escrituração fiscal (EFD) · Nota → movimento de estoque → custo → lançamento contábil · Nota → título a pagar → baixa → lançamento contábil |
| **Lançamento contábil do custo** | Tem **dois pais**: o movimento de estoque (que veio da nota) **e** a própria nota (pela apropriação). O mesmo lançamento aparece por **dois caminhos de tamanhos diferentes**, e a tela o mostra **uma vez**, com as duas arestas de entrada. |
| **Nota de serviço** | Nota → lançamento contábil **direto** (sem estoque) · Nota → apuração de ISS → guia. |

### 3.2. Regras da consulta (substituem a seção 4.3 do 280)

| **Regra** | **Efeito** |
|---|---|
| **Resultado em grafo** | A consulta devolve **nós e arestas**, não uma lista em níveis. A tela pode mostrar como árvore, mas **cada nó aparece uma vez** com todas as suas arestas. |
| **Dois sentidos** | **Precedentes** (para trás), **dependentes** (para frente) ou **ambos**, a partir de qualquer nó. |
| **Caminhos** | A tela lista **todos os caminhos** entre dois nós (por exemplo, da nota ao lançamento: por estoque, por título e direto) e destaca o de maior valor contribuído. |
| **Ciclo** | Se a consulta volta a um nó já visitado, **marca o ciclo** e não repete (por exemplo, estorno que refaz o lançamento). |
| **Limite** | `rastreio_profundidade_maxima` (10, provisório) vale **por caminho**; o que passa do limite aparece como «há mais». |
| **Filtro** | Por módulo, por natureza da relação (só `gera`, só `transmite`) e por período. |
| **Nó sem permissão** | Aparece como **«registro de outro módulo, sem permissão»**, sem dado, e **só o caminho que passa por ele para ali**: **os outros caminhos continuam**. |
| **Administrador** | `Acesso_Total` vê todos os nós e arestas; toda consulta fica registrada (Q280-6, sem mudança). |

### 3.3. O grafo é gravado, não lido da origem

**Mudança principal.** No 280, o «nível 1» **lia** as ligações nos campos das tabelas de origem (`campo_de_referencia`, `tabela_de_origem`) e só o resto ia para `Mov_Rastreio_Vinculo`. Com a sua correção, **isso deixa de servir**: se o registro de origem fosse apagado ou o campo mudasse, a ligação sumiria. Agora:

- **`Mov_Rastreio_Vinculo` passa a ser a única fonte do grafo.** Cada aresta é **gravada na hora** em que a ligação nasce, **na mesma transação** do dado, com **a entidade, o identificador e o rótulo das duas pontas** e o **módulo** de cada uma (para a permissão), **independente** das duas tabelas.
- **Quem grava é o motor, não o módulo.** O catálogo `Cad_Rastreio_Relacao` continua, e passa a dizer **ao motor** quais campos e tabelas geram arestas: ao gravar uma linha cujo campo de referência está catalogado, o motor grava a aresta. O módulo **não escreve vínculo à mão**, e módulo novo só é aceito com as relações no catálogo (critério do 280, mantido). Onde o dado é **calculado** (apuração que soma 300 notas, rateio), o módulo informa as arestas e o `Valor_Contribuido`.
- **Desfazer é gravar.** Se o campo de referência muda ou o registro é apagado, **grava-se uma aresta de desfazer** que aponta para a original. A aresta original **não é apagada nem editada**: o grafo **na data X** pode ser reconstituído, e o que foi apagado continua no histórico.

**`Mov_Rastreio_Vinculo` (16 campos, 4 FK; era 10 campos e 3 FK):** `ID_Vinculo`; `Operacao` {criar, desfazer}; `ID_Empresa`; `Entidade_Origem`, `ID_Origem`, `Rotulo_Origem`, `Modulo_Origem`; `Entidade_Destino`, `ID_Destino`, `Rotulo_Destino`, `Modulo_Destino`; `ID_Tipo_Relacao`; `Campo_Destino` (opcional); `Valor_Contribuido` (opcional); `ID_Vinculo_Desfeito` (opcional, a aresta que esta desfaz; substitui `ID_Vinculo_Estornado`); `ID_Evento` (o evento da trilha que criou a aresta). **Vigente** é a aresta de criar que nenhuma de desfazer aponta.

**`Cad_Rastreio_Relacao` (14 campos, sem mudança de quantidade):** só os valores de `Forma_Ligacao` mudam, de {campo_de_referencia, tabela_de_origem, vinculo_gravado} para {**campo_de_referencia**, **tabela_de_origem**, **informada_pelo_modulo**}, e a descrição passa a dizer **«como o motor descobre a aresta»**, não «onde a consulta a lê».

**Custo e volume.** Gravar cada aresta cria **muitas linhas** (uma nota com 50 itens, estoque e contabilidade pode gerar centenas). É o preço de o rastro não depender da origem. Contenção: partição por empresa e ano; descarte pela regra de guarda (seção 5); **nenhuma aresta** para tabelas técnicas (`nenhum` no parâmetro de nível).

## 4. Transmissões: envio, retorno e catálogo, independentes dos módulos

Esta seção **substitui a seção 5 do 280 e as opções A, B e C do 281**. Com a independência, a transmissão tem de ser **gravada à parte**, mas **sem criar campos de hash nos módulos** nem duplicar à mão.

### 4.1. O princípio

- **Cada envio é uma linha** (`Mov_Transmissao_Registro`) e **cada resposta, consulta de situação ou webhook é outra linha** (`Mov_Transmissao_Retorno`). **Nada é atualizado:** o envio nunca muda, e o resultado vem dos retornos, o último vale. Assim o histórico tem **todos** os envios e **todas** as respostas, mesmo que sejam 100.
- **O motor de transmissão grava as duas linhas** na mesma transação em que o módulo muda o seu estado, **a partir do conteúdo exato** (o hash sai dos bytes enviados, depois da assinatura). **Os módulos não precisam de campo novo** (cai a Q281-4): onde já existe hash ou recibo (SPED, Reinf, DCTFWeb, MIT, bancos), o motor **confere** o valor do módulo contra o que gravou e **alerta** se divergir.
- **O catálogo `Cad_Transmissao_Familia`** diz ao motor, para cada família (NF-e, NFS-e, eSocial, Reinf, DCTFWeb, SPED, MIT, bancos, FGTS, Simples e Integra Contador, DES-IF, DeRE, CBS, cooperativas…), **em que entidade e campos do módulo** estão o hash, o recibo, o envio anterior e o resultado, e **`Cad_Transmissao_Resultado_Mapa`** traduz o resultado de cada família (os 7 do banco, os 7 de DF-e, os 6 do eSocial, os 8 da Reinf) para o **resultado comum**, sem trocar o valor local.
- **A origem do conteúdo** (de que registros veio o envio) **é o grafo**: cada envio gera arestas de natureza `transmite` em `Mov_Rastreio_Vinculo`, uma por registro de origem. Por isso o envio **não** guarda lista de origens.

### 4.2. As entidades

**`Mov_Transmissao_Registro` (30 campos, 13 FK):** `ID_Transmissao`; `ID_Empresa`; `ID_Filial` (opc.); `ID_Transmissao_Familia`; `Entidade_Modulo` e `ID_Registro_Modulo` (a entidade do módulo que tem o conteúdo, **por texto, sem FK**); `Rotulo_Registro`; `Tipo_Envio` {original, retificacao, exclusao_cancelamento, substituicao, nova_tentativa}; `ID_Transmissao_Anterior` (opc., o envio que este retifica, substitui ou repete); `Numero_Recibo_Referenciado` (opc., o recibo do envio anterior, como a autoridade exige); `ID_Motivo_Retificacao` (opc.; domínio `motivo_retificacao_transmissao`) e `Motivo` (opc.); `ID_Autoridade_Fiscal` (opc.) e `Destinatario` (texto, para o banco e outros); `Servico`; `ID_Ambiente_Envio`; `Canal` {api, webservice, arquivo, portal, manual}; `Data_Hora_Envio`; `ID_Usuario` e `ID_Usuario_Em_Nome_De`; `ID_Evento` (da trilha); `Hash_Conteudo_Enviado` e `Tamanho_Bytes`; `ID_Documento_Conteudo`; `ID_Assinatura` (liga a `Mov_Assinatura`) e `ID_Certificado`; `Versao_Leiaute`; `Periodo_Referencia`; `Numero_Tentativa`; `Chave_Idempotencia`. **Imutável.**

**`Mov_Transmissao_Retorno` (11 campos, 3 FK):** `ID_Transmissao_Retorno`; `ID_Transmissao`; `Data_Hora_Retorno`; `Origem_Retorno` {resposta_imediata, consulta, webhook, arquivo_retorno, informado_manual}; `Resultado` {aguardando_processamento, aceita, aceita_com_ocorrencia, recusada, falha_de_comunicacao, expirada, duplicada}; `Resultado_Local` (o valor como a autoridade ou o módulo disse); `Codigo_Retorno`; `Descricao_Retorno`; `Numero_Recibo_Protocolo`; `ID_Documento_Retorno`; `ID_Evento`. **Imutável.** (`duplicada` vem do 250, dos bancos.)

**`Mov_Transmissao_Ocorrencia` (9 campos, 1 FK):** as mesmas do 280, agora ligadas ao **retorno** (e não ao envio): cada crítica ou rejeição de cada resposta. **O tratamento de uma recusa é um evento da trilha** (ação `tratar_ocorrencia`, com motivo), não uma coluna que se edita; a recusa está «pendente» enquanto não houver o evento, e **a correção é sempre um envio novo** (`retificacao` ou `nova_tentativa`) que aponta para o anterior (Q280-9, mantida e reforçada).

**`Cad_Transmissao_Familia` (mestre, 13 campos, 0 FK):** `Nome`, `Modulo`, `Entidade_Modulo`, `Campo_Hash`, `Campo_Recibo`, `Campo_Envio_Anterior`, `Campo_Resultado_Local`, `Campo_Conteudo` (os campos opcionais), mais identidade, versão e vigência. **`Cad_Transmissao_Resultado_Mapa` (mestre, 9 campos, 1 FK):** `Valor_Local`, `Resultado_Comum`, `Exige_Tratamento` (a recusa precisa de tratamento), mais identidade, versão, família e vigência.

**DeRE.** Sem entidade de declaração (Q198-12), o DeRE entra por esta estrutura **sem esperar o manual**: o envio do arquivo é gravado como qualquer outro, com `Entidade_Modulo` vazia.

## 5. Prazo de guarda (ajusta a Q280-10 e a Q281-2)

- **Registro transmitido** (envio, retorno e a trilha dele): segue **`Cad_Obrigacao_Guarda_Arquivo`**, 5 anos da última transmissão aceita, reiniciado a cada retificação, **suspenso em fiscalização** (`Mov_Escrituracao_Retencao_Fiscalizacao`).
- **Trilha comum e grafo:** parâmetro `auditoria_prazo_guarda_meses` (60, provisório), contado **da data do evento** e **não da existência da origem**: apagar a origem não encurta a guarda.
- **Descartar** é um ato que se registra (quem, quando, o quê, pelo quê); fiscalização em curso suspende o descarte.

## 6. O que muda, resumido

| **Item** | **280** | **282** |
|---|---|---|
| Autoria | 4 colunas em toda tabela + trilha | **Só a trilha**, com nº da alteração, rótulo e nome do autor na hora |
| Histórico | Já completo na trilha | Completo, **reconstituível a qualquer data**, inclusive de registro apagado |
| Rastreio | Lido dos campos da origem + vínculo onde faltava; «níveis» e «cadeia» | **Grafo gravado**; vários pais e filhos; caminhos; ciclo; o oculto bloqueia só o seu caminho |
| Transmissão | Um registro por envio, resultado editável | Envio **imutável** + retorno **a cada resposta** + catálogo; **independente** dos módulos |
| Campos novos nos módulos | 1 por família sem hash (281) | **Nenhum** |
| Entidades novas | 7 | **10** |

**Não mudam:** o agente automático (`Cad_Usuario` com tipo, responsável e «em nome de»), a permissão por nó e o `Acesso_Total` com consulta registrada, a cadeia de hash, os parâmetros com vigência (D-N752), os logs que já existem (`Mov_Acesso_Dado_Sensivel`, `Mov_Motor_Regra_Aplicacao_Log`) e as entidades operacionais de cada módulo.

## 7. Impacto no dicionário, se aprovado (nada aplicado)

| **Medida** | **Revisão 68** | **Se aprovado** |
|---|---|---|
| Entidades | 1.297 | **1.307** (+10) |
| Campos | 15.277 | **15.422** (+145: 141 nas novas, 3 em `Cad_Usuario`, 1 em `Cad_Perfil`) |
| FK | 3.876 | **3.911** (+35) |
| Mestres | 281 | **284** (+3: relação, família, mapa) |
| Domínios | 392 | **397** (+5, como no 280) |
| Tabelas físicas | 1.578 | **1.591** |
| Colunas de autoria | — | **0** (a convenção cai) |

Os campos novos de `Cad_Usuario` (`Tipo_Agente`, `Nome_Agente`, `ID_Usuario_Responsavel`), de `Cad_Perfil` (`Acesso_Total`) e de `Cad_Permissao.Acao` (valores novos) **são os do 280**. As contagens são **minhas**; refaço com o programa de auditoria depois de aplicar.

## 8. Limites e riscos

- **Volume.** Trilha de todo campo + toda aresta + todo envio e retorno é muito dado. É a consequência direta do que você pediu; a contenção é partição e guarda, e o nível da trilha segue **parâmetro** (`auditoria_nivel_trilha`).
- **Gravação por fora do sistema** (seção 2.3): sem gatilho no banco ou sem proibir o acesso direto, a trilha tem um buraco.
- **Dado antigo.** O ERP é novo; o que for **migrado** de outro sistema entra sem histórico anterior (a trilha começa na migração, com o evento de importação como origem).
- **O que ainda não li inteiro** (documento 281, seção 2): o 250 fora do desenho, o 252 e o 259 restantes, o 188 e o 167. Nada do que li indica que mude isto.
- **Os nomes dos domínios e das enumerações são meus** e provisórios.

## 9. Perguntas para você

**Doze perguntas, todas aprovadas com a recomendação (Q282-1 a Q282-7 em D-N766; Q282-8 a Q282-12 em D-N769).**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q282-1 | **Retirar as quatro colunas** (Q280-1) e ler «criado» e «alterado» da trilha, com o nº da alteração, o rótulo do registro e o nome do autor na hora no evento? | **Sim.** |
| Q282-2 | **Alteração por fora do sistema.** Gatilhos no banco como segunda rede **ou** acesso direto ao banco de produção proibido por regra? | **Gatilhos no banco**, e acesso direto só por conta registrada. |
| Q282-3 | **Rastreio em grafo**, com as arestas **gravadas na hora pelo motor** (a partir do catálogo) e independentes das tabelas de origem? | **Sim.** |
| Q282-4 | **Nó sem permissão** bloqueia **só o seu caminho**, e os outros continuam? (Ajusta a Q280-5.) | **Sim.** |
| Q282-5 | **Transmissão independente**: envio imutável, um retorno por resposta, catálogo de famílias e mapa de resultados, **sem campo novo nos módulos**? Substitui a Q280-8 e as Q281-1 e Q281-4. | **Sim.** |
| Q282-6 | **Régua comum de resultado por tradução** (Q281-3) e **guarda** conforme a seção 5 (Q281-2)? | **Sim.** |
| Q282-7 | **DeRE** entra pelo envio e retorno agora, sem esperar a entidade da declaração (Q280-11)? | **Sim.** |

**As perguntas do 280 que continuam valendo** (reescritas aqui, para que **toda pergunta aberta esteja neste documento**):

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q282-8 | **Trilha de alteração** (era Q280-2). Valor anterior e novo de **todo campo de toda entidade alterável**, com exceções por parâmetro (`nenhum` só nas tabelas técnicas), e não só dos campos sensíveis? Responde a Q246-3. | **Sim, todos.** |
| Q282-9 | **Agente automático** (era Q280-3). `Cad_Usuario` com tipo (pessoa, rotina, integração, Motor, importação, portal), **responsável** pelo agente que não é pessoa, e «em nome de» no evento? | **Sim.** |
| Q282-10 | **Administrador** (era Q280-6). `Acesso_Total` vê todos os nós, todo o histórico e o dado sensível, **mas toda consulta fica registrada** em `Mov_Auditoria_Consulta`? | **Sim.** |
| Q282-11 | **Inviolabilidade** (era Q280-7). Hash de cada evento encadeado com o anterior, por empresa, com conferência periódica? | **Sim.** |
| Q282-12 | **Retorno e recusa** (era Q280-9, reescrita para o 282). A recusa fica **pendente** até alguém tratar (o tratamento é um evento da trilha, com motivo); a correção é **sempre um envio novo** que aponta para o anterior; **o envio nunca muda e cada resposta é uma linha nova**? | **Sim.** |

**Correspondência com o 280:** Q280-1 → Q282-1; Q280-2 → Q282-8; Q280-3 → Q282-9; **Q280-4 (dois níveis) → fica sem efeito, vale a Q282-3** (arestas gravadas); Q280-5 → Q282-4; Q280-6 → Q282-10; Q280-7 → Q282-11; Q280-8 → Q282-5; Q280-9 → Q282-12; Q280-10 → Q282-6; Q280-11 → Q282-7. **Das Q281, as Q281-1 e Q281-4 foram substituídas pela Q282-5, e as Q281-2 e Q281-3 estão na Q282-6.**

**Próximos números: D-N770, documento 284.**

# Origem: documento 283

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem: 04/12/2026. *

## Restauração do que foi apagado (rollback) e detalhe da transmissão independente — Documento 283

*Você aprovou as **Q282-1 a Q282-7** («seguir com as recomendações»), as **Q281-2 a Q281-5** (idem) e pediu para **detalhar a Q281-1**. E apontou uma falta: **«não achei nada de guardar o que foi apagado, para numa eventualidade ter que fazer um rollback»**. Você tem razão em parte: o documento 282 **guarda** a imagem do registro que foi apagado (seção 2.2), mas **não descreve a restauração**: guardar sem poder devolver não é rollback. Este documento fecha isso (partes 1 e 2) e detalha a Q281-1 com um exemplo (parte 3). **Nada foi aplicado ao dicionário.***


> **Situação (04/12/2026):** Alberto aprovou as **Q283-1 a Q283-4** («seguir com as recomendações»); entram no próximo «consolidar», junto com as Q282-1 a Q282-7. Nada aplicado.

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 69 (04/12/2026; documento 284; D-N770): as Q283-1 a Q283-4 entraram no dicionário (Fase 0, seção 43.4; as duas ações de permissão, o evento com `ID_Evento_Revertido` e `Versao_Dicionario`, os parâmetros de prazo e aprovação). Contagem medida: **1.307 entidades, 15.424 campos, 3.912 FK**, igual à prevista na seção 2.3.*

## 1. O que o 282 já tinha, e o que faltava

| **Já no 282** | **Faltava** |
|---|---|
| A exclusão grava, **antes de apagar**, uma linha por campo com o valor anterior (a imagem completa), na mesma transação. | **Devolver** o registro: o 282 não diz quem pode, com que regras, o que acontece com o que dependia dele, nem o que fazer se o dicionário mudou desde então. |
| `Sequencia_Registro` permite reconstruir o registro em qualquer ponto. | **Reverter uma alteração** (voltar ao valor da alteração 37, por exemplo) e **reverter uma operação inteira** (uma tela, um lote, uma importação que mexeu em 40 linhas). |
| O grafo grava as arestas e a aresta de desfazer. | Que a restauração **refaça** as arestas e **mostre o impacto** antes de executar. |

## 2. O desenho da restauração

### 2.1. Três operações, uma regra

| **Operação** | **O que faz** | **Exemplo** |
|---|---|---|
| **Restaurar registro apagado** | Recria o registro a partir da imagem da exclusão, **com o mesmo identificador**. | Alguém apagou uma filial por engano. |
| **Reverter alteração** | Devolve o registro ao estado de uma `Sequencia_Registro` anterior (só os campos que mudaram desde então). | O preço foi alterado 5 vezes; volta ao da alteração 2. |
| **Reverter operação** | Desfaz **tudo o que uma operação fez**, achada pelo `ID_Evento_Correlacao` (e, se o usuário quiser, também o que ela **provocou**, pela cadeia `ID_Evento_Causa`). | Uma importação de 300 linhas estava errada; desfaz as 300 e os lançamentos que ela gerou. |

**A regra que vale para as três: restaurar é um ato novo, nunca um apagamento da história.** O evento de exclusão **fica**; a restauração é **outro evento** (ações novas `restaurar_registro`, `reverter_alteracao` e `reverter_operacao`) com o campo novo **`ID_Evento_Revertido`**, que aponta para o evento desfeito. A trilha mostra: criou (1), alterou (2 a 5), **apagou (6), restaurou (7)**. É permitido **reverter a reversão**.

### 2.2. As regras

| **Regra** | **Efeito** |
|---|---|
| **R1. Mesmo identificador, nunca reaproveitado** | Um identificador apagado **nunca é dado a outro registro**. Sem isso, a restauração, o grafo e as referências antigas não fecham. |
| **R2. Passa pelas mesmas regras da criação** | A restauração **valida como se fosse um registro novo**: campos obrigatórios, referências, período fechado, regras do módulo e do Motor de Regras. Se uma regra recusa, a restauração **não acontece** e a tela diz qual regra e por quê. **Ninguém restaura para escapar de um bloqueio.** |
| **R3. Pai antes do filho** | Se o que foi apagado referenciava outro registro que **também foi apagado na mesma operação**, a restauração **recria os dois, na ordem das dependências** (a imagem da operação diz quais foram e em que ordem). Se o pai foi apagado **em outra operação**, a tela avisa e pede restaurar o pai primeiro. |
| **R4. Mostrar o impacto antes** | Toda restauração tem **simulação**: lista o que será recriado, o que será revertido, os conflitos e o que **depende** do registro (pelo grafo e pela cadeia `ID_Evento_Causa`). Só executa depois da confirmação. A simulação também é registrada (em `Mov_Auditoria_Consulta`, com o tipo novo `simulacao_restauracao`). |
| **R5. Os efeitos de fora não voltam sozinhos** | Se a exclusão **provocou** outros eventos (um estorno, um lançamento), a tela os **lista** e oferece **reverter com os efeitos**, que desfaz a cadeia. O que saiu do ERP **não volta**: **um envio a uma autoridade não é desfeito**; se o registro restaurado foi transmitido como excluído, o ERP **avisa** que cabe **nova transmissão** (retificação, pelo desenho da transmissão), sem fazê-la sozinho. |
| **R6. Permissão e motivo** | Ação `restaurar_registro` (e `reverter_alteracao`) em `Cad_Permissao`, **por módulo**; **motivo obrigatório**; aprovação da Régua quando o parâmetro `auditoria_restauracao_exige_aprovacao` marcar (por módulo ou entidade). `Acesso_Total` pode, **com a consulta e o ato registrados**. |
| **R7. Dado sensível** | Valor guardado cifrado **volta cifrado**; só quem tem `ver_dado_sensivel` vê o valor na simulação. |
| **R8. Dicionário que mudou** | O evento guarda a **versão do dicionário** em que foi gravado (campo novo `Versao_Dicionario`). Na restauração, o campo que **mudou de nome ou saiu** é mapeado pelo dicionário daquela versão; o que **não tem mais destino** aparece na simulação como «campo sem destino» e o usuário decide (descartar ou parar). |
| **R9. Prazo** | Só se restaura **enquanto a imagem existir**, isto é, dentro da guarda (seção 5 do 282). Parâmetro novo `auditoria_restauracao_prazo_dias` (valor inicial: **igual ao prazo de guarda**, provisório); passado o prazo, a imagem pode ser descartada pela regra de guarda e **a restauração deixa de ser possível**. Para o registro transmitido, a imagem **acompanha a guarda do arquivo**. |
| **R10. Grafo** | Restaurar um registro **grava de novo as arestas** dele (`criar`, pelo motor), apontando para o mesmo identificador. A aresta de `desfazer` da exclusão **fica** na história. |
| **R11. Restaurar não é o caminho normal** | O caminho normal de correção continua sendo **estorno e nova versão**; a exclusão física é exceção e deve ter `auditoria_exige_motivo`. A restauração é a **rede de segurança** para o que foi apagado. |

### 2.3. O que muda no dicionário, se aprovado (nada aplicado)

| **Onde** | **Mudança** |
|---|---|
| `Mov_Auditoria_Evento` | **+2 campos** (de 23 para **25**): `ID_Evento_Revertido` (referência a ele mesmo, opcional) e `Versao_Dicionario` (texto). **+1 FK.** |
| `tipo_acao_auditoria` (domínio provisório) | **+3 valores**: `restaurar_registro`, `reverter_alteracao`, `reverter_operacao`. |
| `Cad_Permissao.Acao` | **+2 valores**: `restaurar_registro` e `reverter_alteracao`. |
| `Mov_Auditoria_Consulta.Tipo_Consulta` | **+1 valor**: `simulacao_restauracao`. |
| Parâmetros com vigência (D-N752) | **+2**: `auditoria_restauracao_prazo_dias` e `auditoria_restauracao_exige_aprovacao`. Com os do 280, são **6** novos valores de `parametro_vigente`. |
| Entidades novas | **Nenhuma.** |

**Contagem se o 282 e este documento forem aplicados (minha, a conferir com o programa de auditoria):** **1.307 entidades, 15.424 campos, 3.912 FK, 284 mestres, 397 domínios, 1.591 tabelas físicas.**

### 2.4. Limites

- **O que a restauração não desfaz:** o que **saiu** do ERP (transmitido, pago no banco, enviado por e-mail). Ela avisa, não corrige fora.
- **Registro apagado antes de existir a trilha** (dado migrado) **não tem imagem**; não se restaura.
- **Volume:** a imagem de cada exclusão é uma linha por campo; fica dentro do volume já previsto no 282.
- **Dependem da decisão da Q282-2** (gatilhos no banco): uma exclusão feita **direto no banco, por fora do sistema**, só tem imagem se houver gatilho.

## 3. A Q281-1 detalhada: a transmissão independente, com um exemplo

**O que a Q281-1 perguntava:** se cada transmissão (eSocial, SPED, banco…) continuava só na entidade do módulo, ou ganhava um registro único. **Você aprovou a Q282-5**, que responde assim: **o módulo continua com o seu estado de trabalho; o motor grava, à parte, a prova de cada envio e de cada resposta.** O exemplo mostra o que fica em cada lugar.

**Exemplo: o evento S-1200 (remuneração) de um trabalhador, em junho.**

| **Passo** | **No módulo (Folha e RH)** | **Na transmissão independente** | **Na trilha e no grafo** |
|---|---|---|---|
| **1. Gera e envia** | `Mov_Esocial_Evento`: criado, `Status` «enviado», `Xml_Evento`, `Data_Hora_Envio`. | **Linha em `Mov_Transmissao_Registro`**: `Tipo_Envio` original, hash do XML **assinado** (exato), `ID_Assinatura`, certificado, ambiente, tentativa 1, `ID_Transmissao_Anterior` vazio. | Evento de auditoria «transmitir»; **arestas `transmite`**: da folha de junho e do vínculo para este envio. |
| **2. Recusa** (erro de esquema) | `Status` do evento vira «rejeitado»; ocorrência em `Mov_Esocial_Evento_Ocorrencia`. | **Linha em `Mov_Transmissao_Retorno`**: `Resultado` recusada, `Resultado_Local` como o eSocial disse, código e descrição; **linhas em `Mov_Transmissao_Ocorrencia`** (cada crítica). O envio do passo 1 **não muda**. | O tratamento da recusa é **evento da trilha**, com motivo. |
| **3. Corrige e reenvia** | Novo `Mov_Esocial_Evento` (ou o mesmo, conforme o módulo), `Status` «enviado». | **Nova linha em `Mov_Transmissao_Registro`**: `Tipo_Envio` nova_tentativa, **`ID_Transmissao_Anterior` = o envio do passo 1**, **novo hash**, tentativa 2. | Novas arestas `transmite`; aresta `retifica` entre os dois envios. |
| **4. Aceita** | `Status` «aceito», `Numero_Recibo`. | **Linha em `Mov_Transmissao_Retorno`**: `Resultado` aceita, `Numero_Recibo_Protocolo`. | Evento de auditoria «retorno recebido». |
| **5. Meses depois, retifica** | Novo evento com `ID_Evento_Retificado`. | **Nova linha em `Mov_Transmissao_Registro`**: `Tipo_Envio` retificação, `Numero_Recibo_Referenciado` = o recibo do passo 4, `ID_Motivo_Retificacao`, novo hash. | Aresta `retifica` até o envio aceito. |

**O que se ganha:** a pergunta «qual o hash do que foi enviado, de onde veio, o que a autoridade respondeu e o que retifiquei» **responde igual em qualquer família**, lendo `Mov_Transmissao_Registro` e `Mov_Transmissao_Retorno`, **mesmo que o evento do módulo seja apagado ou alterado**. **O que se paga:** uma cópia de prova (hash, recibo, resultado) por envio e por resposta, **gravada pelo motor** (não digitada) e **conferida** contra o módulo; se divergir, o ERP alerta.

**Para o SPED, os bancos e as demais famílias** a mecânica é a mesma: o catálogo `Cad_Transmissao_Familia` diz ao motor onde estão, no módulo, o hash, o recibo, o envio anterior e o resultado (no SPED: `Hash`, `Numero_Recibo`, `Hash_Escrituracao_Anterior`, `Status`; nos bancos: `Hash_Arquivo`, `Chave_Idempotencia`, `Status` da mensagem), e o mapa traduz o resultado de cada família para o resultado comum.

## 4. Perguntas para você

**Recomendação marcada em todas.**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q283-1 | **Restauração do que foi apagado.** As três operações (restaurar registro, reverter alteração, reverter operação) e as regras R1 a R11 da seção 2.2, com a restauração como **ato novo** que aponta para o evento desfeito? | **Sim.** |
| Q283-2 | **Prazo para restaurar.** Valor inicial **igual ao prazo de guarda** (a imagem existe enquanto a guarda existir), como parâmetro com vigência? | **Sim.** |
| Q283-3 | **Aprovação da Régua** para restaurar: parâmetro por módulo, valor inicial **exigir nos módulos fiscal, contábil e folha**, e dispensar nos demais? | **Sim**, e você ajusta por módulo depois. |
| Q283-4 | **Reverter com os efeitos** (a cadeia `ID_Evento_Causa`): a tela lista o que a exclusão provocou e oferece reverter junto, **mas nunca desfaz o que já saiu do ERP** (aviso de retificação)? | **Sim.** |

**Próximos números: D-N768, documento 284.**

