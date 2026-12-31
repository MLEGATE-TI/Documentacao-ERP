# Cargas da Auditoria Universal e Avisos da EFD-ICMS/IPI — Documento 405

*Mlegate · ERP · 30/12/2026 · versão 2 (**aplicada na revisão 113**; documento 406). Motores nº 12 e nº 26. Decisões D-N1027 e D-N1028.*

# 1. Resumo

| **O que faltava** | **O que está pronto agora** |
|--------------------------------------------------|----------------------------------------|
| Catálogo de ligações do rastreio | **1.766 ligações**, tiradas do dicionário por programa |
| Famílias de transmissão | **43 famílias**: as 23 previstas e 20 novas |
| Tradução dos resultados | **287 linhas**: todo estado de cada família |
| 18 avisos da EFD-ICMS/IPI | **22 avisos programados**: os 18 e mais 4 |

**Seis falhas de desenho apareceram ao montar as cargas** (seção 2). A mais importante: **a tabela 5.3 do ICMS estava guardada no lugar errado.**

# 2. O que estava errado ou faltando

| **Nº** | **O que achei** | **Conserto** |
|------|----------------------------------------|----------------------------------------|
| 1 | **Tabela 5.3** (ajustes por nota, C197). O documento 175 dizia que o arquivo `AJ_BENEF_INCENTIVO` do validador não tinha número no Guia. **É a tabela 5.3.** As 3.376 linhas estavam numa entidade que nada usa, e o C197 ficava sem código | As linhas passam a `Cad_Icms_Codigo_Ajuste`, onde o C197 procura. A outra entidade sai |
| 2 | A regra do C197 mandava procurar a tabela 5.3 em `Cad_Efd_Codigo_Estadual`, que não a tem. **O aviso dispararia sempre** | Texto corrigido |
| 3 | O rastreio só sabia ler «o filho aponta o pai». Mas a baixa guarda o número do lote que ela gerou: **o pai aponta o filho**. São 234 ligações assim | Valor novo: `campo_na_origem` |
| 4 | «Origem» de um título pode ser nota, folha, guia e mais de quarenta coisas. O catálogo não tinha onde dizer qual | Dois campos: o discriminador e o valor |
| 5 | Estados como «rascunho» e «paga» não são resposta da autoridade, e a tradução não tinha o que escrever | Valor novo: `sem_resultado` |
| 6 | A família do DeRE exigia uma entidade que não existe | O campo fica opcional |

**Como cheguei à 5.3 (leitura minha):** os códigos do arquivo têm a UF e mais 8 dígitos. Os códigos da 5.3 publicados por [Santa Catarina](https://www.sef.sc.gov.br/api-portal/Documento/ver/1190) têm o mesmo formato («SC10010021»), e o [manual de Minas Gerais](https://portalsped.fazenda.mg.gov.br/spedmg/export/sites/spedmg/efd/downloads/MANUAL-AjustesDocumentos-V2-006-2016.12.06.pdf) usa códigos assim no C197 e no D197. Já os da 5.1.1, da apuração, têm 8 caracteres ao todo ([Goiás, junho de 2026](https://goias.gov.br/economia/wp-content/uploads/sites/45/2026/07/TabelaEFDjunho2026.pdf)). **A nota técnica oficial confirma** (seção 2.1), lida em resumo.

**Isto responde duas perguntas do contador:** a **C181** (onde se informa o código: no C197, C597, D197 e D737) e a **C180** (o «quarto caractere de 3 a 8» é da 5.3; de 0 a 5 e 9 é da 5.1.1. As duas leituras valem, cada uma na sua tabela).

## 2.1. Verificação do manual e das notas (versão 2)

| **Li** | **O que diz** | **Efeito no ERP** |
|--------------------|----------------------------------------|------------------------------|
| [Nota Técnica 2026.001](https://www.gov.br/sped/pt-br/assuntos/escrituracoes-digitais/efd-icms-ipi/manuais-e-documentos-tecnicos/nt-2026-001-v1-0.pdf/@@display-file/file), leiaute de 2027 | A 5.3 tem **10 caracteres**. O 3º diz o efeito no ICMS; o 4º, a apuração, e de 3 a 8 são as apurações 1 a 6. A 5.1.1 tem 8 | A mudança da tabela 5.3 está certa |
| [Guia Prático 3.2.4](https://www.gov.br/sped/pt-br/assuntos/escrituracoes-digitais/efd-icms-ipi/manuais-e-documentos-tecnicos/guia-pratico-efd-versao-3-2-4.pdf/@@display-file/file) | O 1900 depende do 4º dígito do código do C197 | Confirma o mesmo |
| [FAQ 7.9](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/efd-icms-ipi/perguntas-frequentes-efd-icms-ipi-v7-9.pdf), de 24/11/2026 | **Saíram os itens 19.2 e 19.3.** Eles mandavam usar o valor bruto. Agora a dúvida vai ao Estado ([resumo](https://www.tax360.com.br/conteudo/efd-icms-ipi-perguntas-frequentes-v79)) | O ERP segue no bruto, mas **sem a resposta da Receita por trás**. Vira pergunta ao contador, **por Estado (C421)** |
| [Nota Orientativa 2026.001](https://www.gov.br/sped/pt-br/assuntos/escrituracoes-digitais/efd-icms-ipi/nota-orientativa-efd-icms-ipi-2026-001-v1-0.pdf/@@display-file/file), da NFGás | Diz o que vai em cada campo do C500. Nota só com itens sem CST não se escritura | Regra escrita. **Não traz os grupos de cClass do gás**, e o mapa segue vazio |
| Indicador de benefício ([resumo](https://www.tax360.com.br/conteudo/nt-sped-efd-icms-ipi-2026-001-leiaute-021)) | Obrigatório nos ajustes da nota desde janeiro de 2027, quando o 3º caractere não é 9 | O campo já existia. Entram **dois avisos** (AD02 e AJ01) |
| NT 2026.008 v1.02 da NF-e ([resumo](https://www.tax360.com.br/conteudo/nt-nfe-nfce-2026-008-v102-valor-liquido)) | O valor do produto não traz CBS, IBS nem IS. Em produção desde 14/12/2026 | O dicionário já dizia isso |

O resto do leiaute de 2027 (CNPJ e chave com letras, situações 09 e 10, código do produto no C180) já estava no dicionário.

# 3. O rastreio

**Teste feito no banco:** de um pedido de compra, o ERP chegou sozinho ao lançamento contábil: pedido, nota, título, baixa, lote e lançamento.

| **Natureza** | **Ligações** | **Exemplo** |
|--------------------|----------|----------------------------------------|
| gera | 482 | A nota gera o título |
| origem do dado | 456 | O recebimento vem do item da nota |
| é parte de | 280 | O item é parte da nota |
| comprova | 181 | O documento do GED comprova o registro |
| calcula | 176 | A apuração se calcula com o item |
| transmite | 78 | O evento do eSocial transmite o afastamento |
| decide, rateia, agrupa, retifica, estorna, substitui | 113 | --- |

- **Entram** os movimentos e os cadastros que nascem de um fato: bem do ativo, contrato, obra, ata.
- **Não entram** produto, cliente, conta e município. Senão, tudo se ligaria a tudo.
- **Ligação repetida grava uma vez só.** O título aponta a guia e a guia aponta o título.
- **Conta que soma muitos registros** (29 casos: apuração, custo médio, saldo contábil) é o próprio módulo que informa, porque só ele sabe a parte de cada um.
- **Ficam fora 301 movimentos de 1.046:** 234 são itens que só têm ligação com o próprio cabeçalho, e 67 não apontam para nenhum outro registro.

**A classificação da natureza é minha**, por regra e com uma lista de exceções. Li as ligações uma a uma, menos as de comprovação e de aprovação. O texto que aparece na tela («Título gerado por nota fiscal entrada») saiu do nome das entidades e **precisa de uma revisão de português** da equipe.

# 4. As transmissões

**20 famílias novas:** inutilização de nota, lote da Reinf, DeSTDA, DOI, Dimob, LCDPR, API bancária, Dirbi, PER/DCOMP, listagem da cooperativa, Mover, ANTT, PNCP, tribunal de contas, MSC, Siafic, Comprev, cobrança da dívida ativa, prestação de contas de repasse e Sero.

**Proponho deixar fora** e-mail, WhatsApp e cobrança da loja: não são entrega a autoridade, e cada um já guarda o seu histórico.

O FGTS Digital fica como família, mas todos os estados são `sem_resultado`: quem envia é o eSocial, e o ERP só importa a guia.

# 5. Os 22 avisos

**Aviso não impede o arquivo.** Ele aparece ao gravar ou na conferência do mês, leva ao registro e some sozinho quando o erro é corrigido. A empresa pode exigir justificativa.

| **Código** | **Aviso** |
|----------|------------------------------------------------------------|
| BK01 | Insumo igual ao produto da ordem |
| BK02 | Reprocesso com produto diferente |
| BK03 | Desmontagem encerrada sem item de destino |
| BK04 | Produto intermediário (tipo 06) no consumo |
| BK05 | Produção em elaboração no estoque do mês |
| BK06 | Correção da reclassificação sem o par (K275) |
| BK07 | Correção de estoque igual à diferença do inventário |
| BK08 | Correção dentro do próprio mês |
| BK09 | Nota de ajuste com data diferente do inventário |
| **BK10** | **Novo:** ordem com movimento e sem apontamento |
| IP01 | Recebimento sem a instituição de pagamento |
| IP02 | Estado sem regra do 1601 |
| IP03 | Dinheiro na conta de outra filial |
| IP04 | Estado que dispensa o 1601 (hoje, o Paraná) |
| **IP05** | **Novo:** não se sabe em que conta do banco entrou |
| RZ01 | Totalizador da Redução Z sem número |
| RZ02 | Totalizador fora do padrão ou sem a alíquota |
| AD01 | Estado sem a tabela 5.3 |
| EN01 | Valor da conta de luz fora do mapa |
| **AD02** | **Novo:** ajuste da nota sem o indicador de benefício |
| **AJ01** | **Novo:** ajuste da apuração sem o indicador de benefício |
| GN01 | Conta de gás com item sem classificação ou fora do mapa |

- **Por estado:** os avisos do 1601 e do C197 leem a tabela de cada UF. Nenhum estado está escrito no programa.
- **BK02 pega só a troca de produto.** A «outra fase» do FAQ não dá para conferir: o reprocesso não guarda a fase.
- **BK04** confere a ordem. A estrutura de produção ainda não.

## 5.1. Duas perguntas da equipe que fecham

| **Pergunta** | **Resposta** |
|----------|------------------------------------------------------------|
| **Q176-E4** | Sim, dá para distinguir. No ERP toda produção tem ordem; quem não controla por ordem só não a imprime no arquivo. «Ordem sem apontamento» é o aviso BK10 |
| **Q176-E5** | Não dá para garantir que cada conta contábil tenha uma só conta bancária. Por isso a baixa ganha o campo da conta bancária, que o ERP preenche sozinho quando só há uma |

# 6. O que muda no dicionário

| **Onde** | **Mudança** |
|------------------------------|--------------------------------------------------|
| `Cad_Aviso_Motor` | **Entidade nova**: o catálogo dos avisos. Regras AV1 a AV6 |
| `Mov_Processo_Inconsistencia` | Tipo `aviso`, qual aviso, o mês, e dois modos de fechar |
| `Cad_Rastreio_Relacao` | Dois campos e um valor. Regras GR1 a GR8 |
| `Cad_Transmissao_Familia` e o mapa | Entidade opcional e valor `sem_resultado` |
| `Mov_Titulo_Baixa` | Conta bancária, opcional |
| `Cad_Icms_Codigo_Ajuste` | Recebe a tabela 5.3; natureza `informativo` |
| `Cad_Icms_Beneficio_Ajuste_Codigo` | **Sai** |

Fica com 1.832 entidades, 21.575 campos e 2.125 tabelas.

# 7. Testes

| **Teste** | **Resultado** |
|----------------------------------------|----------------------------------------|
| Banco criado no PostgreSQL 16 e gravação | 4.084 certos, 0 com falha |
| Cada ligação do rastreio vira consulta e roda | 1.737 de 1.737 (as outras 29 são informadas pelo módulo) |
| Avisos: um caso que dispara e um que não dispara | 50 de 50 |
| Campos das famílias existem, e todo estado tem tradução | 43 famílias, 287 estados |
| Valores das cargas contra o dicionário | 25.506, nenhum fora |
| Consultas dos avisos em SQL Server e Oracle | **Só a escrita foi conferida** por programa; não rodaram |

# 8. Percentuais

| **Motor** | **Hoje** | **Depois** | **O que ainda falta** |
|--------------------|--------|--------|------------------------------|
| nº 12, auditoria universal | 75% | **90%** | Ligar no programa; revisar os textos da tela |
| nº 26, EFD-ICMS/IPI | 75% | **85%** | Recarregar a tabela 5.3; tabela de classificação do gás; rodar com um arquivo real |

Notas minhas, a rever.

# 9. Perguntas

| **Nº** | **Pergunta** | **Recomendo** |
|--------|--------------------------------------------------|------------------------------|
| Q405-1 | O rastreio com as 1.766 ligações e as regras GR1 a GR8? | **Aprovada em 30/12/2026.** Sim |
| Q405-2 | As 20 famílias novas, deixando fora e-mail, WhatsApp e cobrança da loja? | **Aprovada em 30/12/2026.** Sim |
| Q405-3 | Os avisos só avisam, e a empresa liga a justificativa se quiser? | **Aprovada em 30/12/2026.** Sim |
| Q405-4 | A tabela 5.3 vai para `Cad_Icms_Codigo_Ajuste`, e a entidade sem uso sai? | **Aprovada em 30/12/2026.** Sim |
| Q405-5 | A baixa ganha a conta bancária, preenchida sozinha quando só há uma? | **Aprovada em 30/12/2026.** Sim |
| Q405-6 | Há mais **35 avisos** registrados e não programados: ECD (20), cartão (3), bônus da CSLL (3) e multas (9). Faço no próximo lote? | **Aprovada em 30/12/2026.** Sim, antes da agenda da produção |

# 10. Limites

- **O Guia e a nota técnica vieram cortados:** o Guia até a página 27 de 366; na nota, a tabela 5.3 veio em resumo automático, e não no texto. Ela bate com os códigos de Santa Catarina e de Minas Gerais e com o que o dicionário já tinha.
- Do FAQ 7.9 li o começo, até a página 36. A retirada dos itens 19.2 e 19.3 vem do resumo da Tax360. **A numeração dos itens citados nos avisos é a do FAQ 7.8**, que você enviou.
- Não abriram: o Ato COTEPE 86/2026 (Confaz), a nota técnica no portal da NF-e e o manual do Rio de Janeiro.
- As consultas usam a data do servidor. O banco precisa estar no **horário de Brasília**, senão um movimento da noite do último dia cai no mês seguinte.
- Os arquivos do validador não estão aqui. A recarga da 5.3 é da equipe, com o programa de carga.
