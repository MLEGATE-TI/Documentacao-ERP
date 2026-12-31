# Dois Servidores e o que Falta nos Itens Parciais — Documento 400

*Mlegate · ERP · 29/12/2026 · versão 5 (**aplicada na revisão 112**; documento 404). Completa os documentos 398 e 399.*

*A versão 4 registra os **três bancos** e as perguntas aprovadas. A versão 3 fixa **principal e secundário**, registra **Estados Unidos, Canadá e União Europeia**, e prevê **servidor físico, Azure, AWS e Google Cloud**.*

# 1. Respostas

**Principal no Brasil e secundário fora: pode, com condições.** O secundário assume na queda. Ele recebe tudo cifrado e só ganha a chave nessa hora. O cliente autoriza por escrito, e **órgão público fica só no Brasil** (seções 2 e 3).

**Servidor físico, Azure, AWS ou Google Cloud: o ERP roda igual nos quatro.** O banco é sempre instalado pela Mlegate, e não o banco pronto do provedor. **Atenção à licença do SQL Server**, que muda para quem vende o ERP como serviço (seção 2.2).

**Itens parciais na segurança:** eram sete. Li o que faltava ler e desenhei o que faltava desenhar. O que resta **não é dicionário**: é programa, contratação, norma paga e auditor (seção 4).

**Itens parciais nos motores:** são 38 dos 69. **Nove dependem só de mim.** Os outros esperam material oficial, contador ou fornecedor (seção 5).

# 2. Os dois servidores

| **Ponto** | **Desenho** |
|------------------------------|------------------------------------------------------------|
| **Papel** | Um **principal**, no Brasil, e um **secundário**, que assume na queda. Os dois gravando juntos não existe: a edição Standard não faz, e a numeração das notas repetiria |
| **Troca** | Uma pessoa decide, outra libera a chave, e tudo fica registrado. Ensaio a cada seis meses |
| **Chave da criptografia** | Fica no Brasil, em empresa **diferente** da que hospeda o secundário. Sem ela, o provedor de fora não lê nada |
| **Autorização** | Do cliente, por escrito. Pela resolução, quem responde pela transferência é ele (art. 4º) |
| **Pedido de autoridade de fora** | Registrado, com aviso ao cliente (Anexo II, cláusula 19) |
| **Aviso no site do cliente** | O ERP monta o texto: país, finalidade, proteção, contato e direitos (art. 17) |

## 2.1. Países registrados

| **País** | **ANPD** | **O que é preciso** |
|--------------------|------------------------------|----------------------------------------|
| **União Europeia**, com Islândia, Liechtenstein e Noruega | [Reconhecida](https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados) desde 26/01/2026 | Só a autorização do cliente |
| **Estados Unidos** | Não reconhecido | [Cláusulas da ANPD](https://arq.migalhas.com.br/arquivos/2026/2/DC8DD5485D6EBE_RESOLUCAOCD_ANPDN%C2%BA19,DE23DEAGO.pdf) assinadas, sem mudar uma palavra (art. 16) |
| **Canadá** | Não reconhecido | As mesmas cláusulas |

País fora da lista é recusado. Nas cláusulas, a Mlegate assina como quem envia, o provedor como quem recebe, e o cliente aparece no contrato. Se a transferência for irregular, a Mlegate **responde junto** (Anexo II, cláusula 4.2, opção B; leitura minha).

**A lei americana** obriga o provedor a entregar dado quando a justiça manda, [onde quer que ele esteja guardado](https://morganlewis.com/blogs/sourcingatmorganlewis/2018/04/government-requests-for-data-cloud-act-attempts-to-provide-guidance). Vale também para Azure, AWS e Google com servidor no Brasil ou na Europa. É mais um motivo para a chave ficar em outra empresa.

## 2.2. Servidor físico ou nuvem

| **Ponto** | **Servidor físico contratado** | **Azure, AWS ou Google Cloud** |
|------------------------------|----------------------------------------|----------------------------------------|
| **Custo** | Fixo por mês | Por uso. Cresce com o cliente |
| **Aumentar** | Trocar ou somar máquina, em dias | Em minutos |
| **Quem cuida** | A Mlegate: atualização, cópia, rede e disco cifrado | O provedor cuida do prédio e da máquina. O resto é da Mlegate |
| **Máquina quebrou** | Para até consertar, ou até o secundário assumir | Volta em outra máquina |
| **Certificado do prédio** | Pedir a ISO 27001 do provedor | Pedir a do provedor, com a região usada |

**Recomendo:** principal num **servidor físico contratado no Brasil** e secundário na **nuvem**. A máquina física não tem par, e a nuvem só cobra mais quando assume.

**O banco pronto do provedor não serve.** No Google, [não há acesso de administrador nem restauração livre](https://docs.cloud.google.com/sql/docs/sqlserver/features?hl=en). Na AWS, é [o provedor que guarda o certificado](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.SQLServer.Options.TDE.html). Usar máquina com o SQL Server instalado por vocês.

**A chave no servidor físico.** O SQL Server instalado fora da nuvem [pode usar o cofre de chaves do Azure](https://learn.microsoft.com/sql/relational-databases/security/encryption/setup-steps-for-extensible-key-management-using-the-azure-key-vault), e a edição Standard tem esse recurso. Azure e AWS dizem ter equipamento FIPS 140-3, nível 3, e que os seus funcionários não extraem a chave. Não confirmei o cofre do Azure na região do Brasil.

**Licença do SQL Server: leia antes de comprar.**

- A licença comum **não permite** oferecer o ERP como serviço a clientes (leitura minha; confirme com o revendedor). É preciso ter a garantia da Microsoft, o [Software Assurance](https://www.microsoft.com/licensing/guidance/Self-Hosted-Applications).
- Com ela, o cliente **não pode acessar o banco direto**. Power BI de cliente ligado ao banco quebra a regra: tem de ler por API ou arquivo.
- No servidor físico, a alternativa é **alugar a licença do provedor** (SPLA).
- Em Azure, AWS e Google, o aluguel por SPLA [acabou em outubro de 2025](https://www.octopus.cloud/blog/october-2025-listed-provider-restrictions-the-end-of-spla-on-public-clouds), segundo consultoria. Se a licença por hora da nuvem serve para vender serviço, **não consegui confirmar**. Pergunte a um revendedor Microsoft.
- **PostgreSQL não tem esse custo**, e o ERP já roda nele.

**Os três bancos (Q400-8).** O ERP é oferecido em SQL Server, PostgreSQL e Oracle. A política é a mesma; muda a ferramenta:

| **Ponto** | **SQL Server Standard** | **PostgreSQL** | **Oracle Standard (SE2)** |
|--------------------|------------------------------|------------------------------|------------------------------|
| **Cifra do banco** | O próprio banco | Disco do servidor | Disco do servidor |
| **Cifra da cópia** | O próprio banco | O arquivo, antes de sair | O arquivo, antes de sair |
| **Secundário** | Cópia das transações | Cópia das transações | Cópia das transações: o Data Guard [só existe na Enterprise](https://docs.aws.amazon.com/prescriptive-guidance/latest/evaluate-downgrading-oracle-edition/compare-features.html) |
| **Licença para vender como serviço** | Ver acima | Não tem | **Não conferi** |
| **Testado** | Só escrito | **Sim** | Só escrito |

**Cláusulas da ANPD em cada provedor**

| **Provedor** | **O que achei** |
|------------------------------|------------------------------------------------------------|
| **Google Cloud** | [Tem as cláusulas brasileiras para o cliente](https://cloud.google.com/sccs/br-c2p), de 21/08/2025, com o cliente como controlador. Li a segunda metade por resumo |
| **Microsoft Azure** | **Não achei** no [contrato de dados de novembro de 2026](https://cdn.prod.website-files.com/6aa7db3d481f6635fe775e96/6afda36b26bea27fa656eb8d_microsoft-data-protection-addendum-november-2026-en.pdf), lido em parte |
| **Amazon (AWS)** | Não achei o contrato com o cliente |

**Imposto.** Pagar servidor a empresa de fora é importar serviço. A Receita trata data center como [prestação de serviço](https://www.iobonline.com.br/Repository/ServContent?guid=SolucaoConsultaCosit_9_2026) (Cosit 9/2026), com IRRF, Cide e PIS e Cofins de importação (Cosit 6/2014, [lida por artigo](https://conjur.com.br/2014-out-25/contratacao-data-center-passou-tributada-servico/)). Com a reforma, quem paga a CBS e o IBS é o comprador (li por fonte secundária). Contratar pelo CNPJ brasileiro do provedor simplifica (leitura minha).

# 3. Quem não pode usar o servidor de fora

| **Cliente** | **Regra** |
|------------------------------|------------------------------------------------------------|
| **Órgão federal** | Dado e cópia no Brasil. Documento com restrição de acesso não sai do país, nem em cópia ([IN GSI/PR 5/2021](https://www.normasbrasil.com.br/norma/instrucao-normativa-5-2021_419510.html), art. 18). Foi alterada em 2025, e não li a alteração |
| **Prefeitura, câmara, Estado** | A instrução não os obriga. Recomendo o mesmo, por prudência |
| **Autorizado pelo Banco Central**, como a CAIXA Cartões | Pode. O contrato diz os países, e o cliente avisa o Banco Central em **10 dias**. Sem convênio com o país, pede autorização **60 dias antes** ([Resolução BCB 85/2021](https://www.normasbrasil.com.br/norma/resolucao-85-2021_412501.html), arts. 15 a 17) |
| **Empresa comum** | Pode, com a autorização. Não achei proibição do fisco para guardar livro ou nota fora do Brasil. Uma resposta de São Paulo sobre o assunto não abriu |

**Convênio do Banco Central.** *Estados Unidos:* há acordo com o [supervisor bancário de Nova York](https://www.bcb.gov.br/content/estabilidadefinanceira/memorandos_supervisao/MOU%20DFS%20%20Portugu%C3%AAs.pdf), de 2023, que cita computação em nuvem. Um [relatório do FMI de 2018](https://www.imf.org/-/media/files/publications/cr/2018/cr18340.pdf), lido por resumo, cita também os três supervisores federais. *União Europeia:* há acordo com o [Banco Central Europeu](https://www.bankingsupervision.europa.eu/legalframework/mous/html/ssm.mou_2017_brbcb~98e760f9d8.en.pdf). *Canadá:* não achei. Nos três, o cliente confirma com o Banco Central antes de contratar.

# 4. Segurança: o que faltava e o que ainda falta

| **Item** | **O que fiz agora** | **O que ainda falta** | **De quem** |
|--------------------|------------------------------|------------------------------|--------------------|
| **OWASP ASVS** | Li mais 11 capítulos, com os 84 requisitos de nível 1 e 2 que pedem tabela, regra ou documento. Fechei sete lacunas | Cinco capítulos que são só código, e **construir o programa** | Programadores |
| **ISO 27001** | **Você decidiu buscar a certificação.** Plano no documento 401 e minutas no 402 | O que está no documento 401 | Mlegate |
| **GDPR** (Europa) | Li os artigos 3º, 25 a 37 e 44 a 49. Acrescentei quatro campos | O jurídico confirmar que ter o secundário na Europa não põe a Mlegate sob a lei europeia | Jurídico |
| **ICP-Brasil** | Li a [versão 6.0, de 30/01/2026](https://www.gov.br/iti/pt-br/assuntos/legislacao/documentos-principais/IN2022_22_DOCICP01.01_compilada.pdf). O ERP aceita os algoritmos novos | Nada no desenho | — |
| **Chave mestra** (FIPS 140-3) | Nada a desenhar | **Escolher o serviço de chaves** | Mlegate |
| **Banco Central** | Li a [minuta oficial](https://normativos.bcb.gov.br/Votos/CMN/202588/Voto_do_CMN_88_2025.pdf) inteira, com os 14 controles | O texto final das Resoluções 538 e 5.274, e o **teste de invasão** | Você e Mlegate |
| **Órgão federal** | Li os controles 0 a 12, e parte do 13, do [guia do programa federal](https://www.gov.br/governodigital/pt-br/privacidade-e-seguranca/ppsi-2.0/arquivos/guiafwppsi2-0-v1-2-11062026.pdf) | Os controles 14 a 25: o arquivo corta na minha leitura. Se você baixar o PDF e me mandar, termino | Você |

**As sete lacunas que fechei no dicionário:**

- **Documento guardado** não tinha nome original, tamanho, resumo nem antivírus. Duas regras já mandavam conferir o resumo, e não havia onde guardar.
- **Campo escondido por perfil**, como custo e margem. Só havia permissão por tela e para dado sensível.
- **Nível de proteção** de cada campo.
- **Lista das conexões** que o servidor pode fazer.
- **Lista dos algoritmos** em uso e até quando valem.
- **Registro de erro e de tentativa sem permissão.** A pessoa vê só o número do protocolo.
- **Limites:** entradas ao mesmo tempo, chamadas por minuto e relatórios pesados.

# 5. Motores: o que falta nos 38 parciais

«Parcial» quer dizer desenho abaixo de 85% no documento 246. Separei pelo que mais segura cada um (classificação minha).

| **O que segura** | **Quantos** | **Quais** |
|------------------------------|----------|--------------------------------------------------|
| **Só depende de mim** | **9** | Usuários (10), auditoria (12), modelo entre empresas (14), BI (15), Simples (24), EFD-ICMS/IPI (26), TEF e SAF (40), projetos (47), agenda da produção (64) |
| **Material oficial ou lista a conferir** | **14** | Classificação fiscal (16), emissão (17) e recebimento (18) de notas, ICMS (19), ISS (21), CBS e IBS (22), outras declarações (29), comércio exterior (30), setoriais (31), tabelas (32), folha (55), eSocial (56), contabilidade pública (66), licitações (69) |
| **Contador ou Receita** | **6** | PIS e Cofins (20), IRPJ e CSLL (23), EFD-Contribuições (27), ECD e ECF (28), caixa (37), depreciação (39) |
| **Fornecedor, teste ou caso real** | **9** | Prova dos três bancos (13), Reinf e DCTFWeb (25), bancos (35), migração (61), WhatsApp (62), pagamento de loja (63), e-mail (65), Comprev (67), construção (68) |

**Ordem que recomendo para os nove:**

1. **Usuários (10):** **fechado** na revisão 112, com 90%.
2. **Auditoria (12)** e **EFD-ICMS/IPI (26):** cargas e 18 avisos já registrados, que falta programar no Motor.
3. **Agenda da produção (64)**, **projetos (47)** e **BI (15)**.
4. **Modelo entre empresas (14)** e **Simples (24):** conferências curtas.
5. **TEF e SAF (40):** só se houver cliente, porque é clube de futebol.

O documento 246 tem linhas atrasadas: havia pergunta já respondida que ainda aparecia como falta. Corrigi na versão 51 as que achei.

# 6. O que foi testado

| **Teste** | **Resultado** |
|----------------------------------------|----------------------------------------|
| Dicionário numa cópia, com 398 a 403 | 1.832 entidades e 21.567 campos, sem erro de estrutura |
| Gravação no PostgreSQL | **4.073 certos, 0 com falha** |
| Dois servidores principais ao mesmo tempo | **O banco recusa** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Login no ASP.NET Core 10 | **32 certos, 0 com falha** |
| Classes em C# | 2.126, iguais ao banco |
| Scripts do Oracle | Lidos por programa, sem erro. Não executados |

**Não testei:** a passagem de um servidor para o outro nem a liberação da chave. Não há servidor. O prazo de 4 horas depende do tamanho do banco. A licença do SQL Server para o secundário depende da escolha da seção 2.2.

# 7. Perguntas

| **Nº** | **Pergunta** | **Recomendação** |
|----------------|--------------------------------|----------------------------------------|
| **Q400-1** | O de fora assume o serviço numa queda? | **Respondida em 29/12/2026:** sim, é o secundário |
| **Q400-2** | Em que país? | **Respondida em 29/12/2026:** registrar Estados Unidos, Canadá e União Europeia |
| **Q400-3** | Órgão público: ter um segundo lugar no Brasil para a cópia? | **Aprovada em 30/12/2026.** **Sim**, e guardar ali também a cópia de todos os clientes |
| **Q400-4** | Quanto se aceita perder e esperar numa queda? | **Aprovada em 30/12/2026.** **15 minutos** de dados e **4 horas** para voltar. Muda por cliente |
| **Q400-5** | Seguir com os nove motores na ordem da seção 5? | **Aprovada em 30/12/2026.** **Sim**, depois de consolidar |
| **Q400-6** | Principal no servidor físico no Brasil e secundário na nuvem? | **Aprovada em 30/12/2026.** **Sim** |
| **Q400-7** | Por qual dos três países começar? | **Aprovada em 30/12/2026.** **União Europeia**, que dispensa as cláusulas |
| **Q400-8** | Em que banco oferecer o ERP como serviço? | **Respondida em 30/12/2026:** os três, SQL Server **Standard**, PostgreSQL e Oracle |
