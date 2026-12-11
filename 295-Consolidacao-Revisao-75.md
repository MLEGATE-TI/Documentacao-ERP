# Consolidação da Revisão 75 — Documento 295

*Mlegate · ERP · Dicionário de dados · 08/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as catorze perguntas do documento 294 (D-N822). Este documento diz o que entrou no dicionário, o que ficou do meu lado e onde eu corrigi o que o documento 294 dizia.*

# 1. Resumo

A **revisão 75** aplica o que a D-N822 aprovou: o desenho dos motores **nº 14 (multi-tenant e template de configuração)** e **nº 15 (BI de ganho ou perda)**. Entraram **dez entidades novas** (seis do template e quatro do BI), **cinco domínios novos** em `Cad_Classe_Sistema`, **três ações novas** em `Cad_Permissao` e a **correção de texto da Fase 0, seção 6** (a empresa não é o tenant). O isolamento entre tenants **não tem entidade**: é um banco (ou esquema) por tenant, sem coluna de tenant nas tabelas.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo; **a minha conta do documento 294 se confirmou** (1.336 entidades, 15.766 campos e 4.010 chaves):

| Medida | Revisão 74 | Revisão 75 | Diferença |
|---|---|---|---|
| Entidades | 1.326 | **1.336** | +10 |
| Campos | 15.692 | **15.766** | +74 |
| Campos de referência (FK) | 3.983 (3.981 para entidade) | **4.010** (4.008 para entidade) | +27 |
| Entidades mestres | 288 | **288** | 0 |
| Domínios em `Cad_Classe_Sistema` | 401 | **406** | +5 |
| Tabelas físicas | 1.614 | **1.624** | +10 |

**Nenhum erro de integridade**; avisos iguais aos da revisão 74 (45 domínios sem campo e 8 entidades isoladas). As dez entidades novas **não ficaram isoladas**: todas têm chave de entrada ou de saída. Módulo tocado: **só a Fase 0** (arquivo 01, **revisão 111**: anexo 47, seção 6, `Cad_Classe_Sistema`, `Cad_Permissao`). Os outros 13 arquivos **não foram alterados**.

**O DDL foi regerado e executado no PostgreSQL 16 sem erro:** **1.624 tabelas (+10), 4.297 chaves estrangeiras (+27), 4.700 índices, 2.287 CHECK (+9), 575 chaves únicas e 13.572 comentários (+64)**; as dez tabelas novas existem e a auto-referência de `Mov_Resultado_Venda_Item_Componente` (o estorno) foi criada. O T-SQL foi gerado e **não foi executado no SQL Server**. Pacote: `DDL-Revisao75.zip`.

# 2. O que entrou

**Fase 0, anexo 47 (arquivo 01, revisão 111).** Seção 47.1 (as regras **R1 a R17**), seção 47.2 (as dez entidades) e seção 47.3 (domínios e carga).

| Entidade | Campos | Chaves | Vigência | O que é |
|---|---|---|---|---|
| `Cad_Template_Entidade_Exportavel` | 8 | 1 | sim | A lista do que **pode** sair no pacote (R1: o que não está na lista não sai) |
| `Cad_Template_Entidade_Campo_Excluido` | 4 | 2 | não | Os campos que **nunca** vão, mesmo na entidade permitida |
| `Mov_Template_Pacote` | 12 | 3 | não | O pacote gerado: empresa de origem, hash, revisão do dicionário e arquivo no GED |
| `Mov_Template_Pacote_Item` | 5 | 2 | não | Uma linha por entidade do pacote, com quantidade e hash |
| `Mov_Template_Aplicacao` | 10 | 5 | não | A simulação ou a aplicação do pacote numa empresa de destino, com a aprovação da régua |
| `Mov_Template_Aplicacao_Item` | 8 | 3 | não | O que aconteceu com cada registro; o evento de auditoria é o que permite reverter |
| `Cad_Bi_Visao` | 5 | 0 | não | Uma visão do BI (as sete da sua decisão vêm carregadas) |
| `Cad_Bi_Visao_Nivel` | 5 | 3 | não | Os níveis de agrupamento de cada visão |
| `Mov_Resultado_Venda_Item` | 9 | 4 | não | O razão do BI: um registro por item vendido ou devolvido |
| `Mov_Resultado_Venda_Item_Componente` | 8 | 4 | não | Cada parcela do ganho ou perda; só entra linha nova |
| **Total** | **74** | **27** | | |

**Outras mudanças.**

| Onde | O quê | Origem |
|---|---|---|
| Fase 0, `Cad_Classe_Sistema.Dominio` | **5 domínios novos**, abertos e provisórios: `grupo_exportacao_template`, `motivo_exclusao_template`, `tipo_agrupamento_bi`, `componente_resultado_venda` e `origem_componente_resultado` (a lista passa de 401 para 406) | D-N820; D-N822 |
| Fase 0, `Cad_Permissao.Acao` | **3 valores novos**: `exportar_template`, `simular_template` e `aplicar_template` (módulo `template_configuracao`). O módulo `bi` usa a ação `visualizar`, que já existe | D-N822 |
| Fase 0, seção 6 | O texto «Empresa é o tenant operacional» passa a dizer que a **empresa é a pessoa jurídica** do grupo e o **tenant é o ambiente do cliente**, isolado por banco ou esquema. **Só texto** | Q294-3 |
| Fase 0, cabeçalho | Nota da **revisão 111** (a revisão 75 do dicionário) | |

**Carga inicial (Carga75), descrita na seção 47.3 do arquivo 01.** Como nas revisões 72 e 73, a carga está **documentada no anexo** e **não gerei pacote de arquivos CSV**: são linhas provisórias, com a chave natural ainda a conferir.

| Tabela | Linhas | Conteúdo |
|---|---|---|
| `Cad_Template_Entidade_Exportavel` | 7 | Plano de contas, parâmetros vigentes, régua de aprovação, faixas da régua, regra do motor, critérios e resultados (nessa ordem de aplicação, de 10 a 70) |
| `Cad_Bi_Visao` | 7 | Por produto ou serviço, por família, licenciado ou não, por cliente, por grupo econômico, produtos mais e menos rentáveis dentro de um cliente e análise de mix |
| `Cad_Bi_Visao_Nivel` | 8 | Os níveis das sete visões (a de rentabilidade no cliente tem dois: cliente e depois produto) |

Os valores iniciais dos cinco domínios novos estão descritos na mesma seção (os nove componentes de resultado, os sete tipos de agrupamento, os quatro motivos de exclusão, os quatro grupos de exportação e as oito origens de componente).

# 3. O que não entrou

- **A construção** do multi-tenant (um banco por tenant, a camada de controle do fornecedor) e do BI. O documento 294 fechou só o **desenho**; a construção segue no fim do roteiro (Q246-6).
- **As linhas de `Cad_Template_Entidade_Campo_Excluido`.** A tabela entra **vazia**: cada exclusão (por exemplo, `ID_Empresa` de `Cad_Regua_Aprovacao`) só se cadastra quando a chave natural e o conteúdo de cada entidade da lista forem conferidos com o texto do módulo.
- **A conferência da chave natural das sete entidades da lista** e da **origem de cada componente** do resultado (nota, custo médio, fechamento do custo, provisão da comissão, royalty, rateio do CT-e, taxa de cartão) contra os módulos de Estoque, CRM e Contabilidade. Li os nomes e as colunas no DDL, **não** o texto dos módulos.
- **A definição de «receita líquida»** (Q294-9): é leitura minha e **não foi ao contador**. **Não levei ao documento 188**, porque você não pediu.
- **Gestão de projetos, caixa, TEF e SAF** e os demais motores do inventário: não foram tocados.
- **O T-SQL executado numa instância do SQL Server.**
- **As cargas das revisões 72 e 73 que seguem pendentes, por falta de dado:** os 124 e 269 pares das Tabelas 12 e 22 do eSocial, as janelas e os fusos de envio (Q288-6), os códigos de retorno do provedor de loja, a linha «comunicação por WhatsApp» da LGPD e a conferência da Tabela 04.

# 4. Leituras minhas, para você corrigir

- **Correção do documento 294 (o módulo `bi` e as ações).** O documento 294 dizia que o `Cad_Permissao` ganhava «dois valores de `Modulo`» e que o BI tinha a ação «consultar». Conferi no dicionário: `Modulo` é **texto livre** (não muda nenhum campo) e `Acao` é uma **enumeração**, que **não tem** `consultar`. Apliquei assim: o módulo `bi` usa a ação **`visualizar`**, que já existia, e o módulo `template_configuracao` ganhou **três ações novas** na enumeração (`exportar_template`, `simular_template` e `aplicar_template`). É a única diferença entre o que você aprovou e o que entrou; a estrutura de dados contada na D-N820 (10 entidades, 74 campos, 27 chaves) **não mudou**. A D-N820, que falava em «dois valores de `Modulo`», fica corrigida pela **D-N823**.
- **A chave natural de cada linha da lista** (por exemplo, `Descricao` e `Vigencia_Inicio` para a régua) **é leitura minha**: escolhi os campos que parecem identificar a regra sem o número. Se uma regra de verdade se identifica por outra coisa, a chave muda **na carga**, sem mudar o dicionário.
- **`Chave_Natural` é um texto** com os nomes dos campos separados por vírgula, e não uma tabela de campos. Motivo: a lista é curta, muda pouco e o pacote só precisa do texto para casar o registro no destino.
- **`Cad_Template_Entidade_Exportavel` tem vigência com colunas simples** (`Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia`), **sem identificador de versão**, como `Cad_Msg_Janela_Envio` e `Cad_Fuso_Horario_Regiao`. Por isso o número de entidades mestres **continua 288**.
- **O motor nº 14 passa de 20% para 70% e o nº 15 de 10% para 65%** no inventário (documento 246). É **estimativa minha** (a mesma conta do documento: 40% dados, 40% regras, 20% cargas): o que falta são as cargas conferidas, as exclusões de campo e, no nº 15, a conferência de cada componente contra o módulo.

# 5. Perguntas para você

Nenhuma nova. O que ficou com você: nada aberto do documento 294. **A Q246-6 fica respondida em parte** (o desenho está fechado e aplicado; a construção continua no fim do roteiro). O documento 14 ganhou a **D-N823**, os documentos 38, 246 e 29 foram atualizados e o documento 294 passou à **versão 3**.

**Próximos números: D-N824, documento 296.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
