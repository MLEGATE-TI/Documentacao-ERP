# Consolidação da Revisão 70 — Documento 285

*Mlegate · ERP · Dicionário de dados · 04/12/2026*

*Alberto escreveu «consolidar» depois de aprovar a Q284-1 e a Q284-2 pela recomendação (D-N771). Este documento diz o que entrou no dicionário, o que mudou em relação ao que eu tinha proposto e o que ainda precisa de decisão.*

# 1. Resumo

A **revisão 70** aplica ao dicionário o **cofre de segredos cifrado** e o **vencimento ativo do certificado** (Q284-2) e a **trilha `nenhum`** das três entidades imutáveis da transmissão (Q284-1). Resposta à sua pergunta sobre o assinador universal: o certificado de cada empresa, a senha **cifrada** e a vigência estão agora desenhados.

A contagem foi **medida pelo programa de auditoria** (`audit.py`), sobre os 14 arquivos de módulo:

| Medida | Revisão 69 | Revisão 70 | Diferença |
|---|---|---|---|
| Entidades | 1.307 | **1.308** | +1 |
| Campos | 15.424 | **15.442** | +18 |
| Campos de referência (FK) | 3.912 | **3.921** (3.919 para entidade; 2 autorreferências) | +9 |
| Entidades mestres | 284 | **285** | +1 |
| Domínios em `Cad_Classe_Sistema` | 397 | **398** | +1 |
| Tabelas físicas esperadas | 1.591 | **1.593** | +2 |

**Nenhum erro de integridade:** nenhum nome repetido, campo duplicado, versão fora do padrão, domínio fora da lista ou chave estrangeira para entidade inexistente. Os avisos informativos não mudaram (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0, revisão 107** (seção 44) e **Jurídico (Fase 8), revisão 11**. Os outros 12 não foram alterados.

# 2. O que entrou

| Item | Onde | O que mudou |
|---|---|---|
| **`Cad_Cofre_Segredo`** (nova, mestre, 16 campos, 4 FK) | Fase 0, seção 44 | O cofre: certificado A1 (arquivo), senha ou PIN, Client Secret, CSC e CSRT, **cifrados** (AES-256-GCM, vetor, versão da chave de dados). Segredo substituído ou revogado não assina mais. |
| `Cad_Certificado_Digital` | Jurídico, seção 12 | **+4**: `Impressao_Digital`, `Cnpj_Titular` (alfanumérico, D-N751), `ID_Segredo_Arquivo`, `ID_Segredo_Senha`. **−2**: `Referencia_Cofre` e `Dias_Aviso_Vencimento`. Saldo +2 campos. |
| 3 campos de referência ao cofre | Fase 0 | `Referencia_Cofre_Csrt`, `Referencia_Cofre_Csc` (configuração de emissão) e `Referencia_Cofre_Segredo` (credencial das autoridades) viram `ID_Segredo_Csrt`, `ID_Segredo_Csc` e `ID_Segredo_Client`, **referência ao cofre**. |
| `Cad_Permissao.Acao` | Fase 0 | +`gerir_segredo`. |
| Domínio `tipo_segredo_cofre` (5 valores) | `Cad_Classe_Sistema` | `certificado_pfx`, `senha_certificado`, `client_secret`, `csc`, `csrt`. Aberto, provisório. |
| `tipo_acao_auditoria` | Fase 0, seção 43.5 | De 18 para **20 ações**: +`gerir_segredo` e +`usar_segredo`. |
| 2 parâmetros novos | `parametro_vigente` (55 para 57) | `certificado_aviso_dias` (60, 30, 15, 7) e `certificado_bloquear_vencido` (sim). |
| 7 linhas de carga | `Cad_Parametro_Vigente` (124 para 131) | Os 2 parâmetros acima; **Q284-1**: trilha `nenhum` em `Mov_Transmissao_Registro`, `_Retorno` e `_Ocorrencia`; trilha `cabecalho` em `Cad_Cofre_Segredo`; motivo obrigatório em `gerir_segredo`. Tudo provisório, início em 04/12/2026. |
| Regras do assinador | Jurídico, seção 20 | O assinador decifra o segredo só em memória; cada uso gera o evento `usar_segredo` **sem o valor**; **certificado vencido, revogado ou substituído é recusado em todo uso**. |

# 3. O que não entrou

- **A carga do catálogo de relações do grafo** e das **famílias de transmissão e do mapa de resultados** (documento 284, seção 3), como antes.
- **O DDL e o T-SQL** não foram regerados (o gerador continua perdido). Esperadas: **1.593 tabelas físicas**.
- **O serviço de chaves** (onde fica a chave mestra) é decisão de infraestrutura e não está no dicionário: Q285-2.

# 4. Leituras minhas, para você corrigir

- **O cofre tem 16 campos, não 11.** Eu tinha dito «cerca de 11». Por ser mestre, a entidade leva `ID_Segredo_Versao` e as três colunas de vigência (4 campos a mais). Se preferir o cofre **sem vigência** (versão nova = segredo novo, ligado pelo `ID_Segredo_Substituido`), cai para 12 campos e deixa de ser mestre.
- **O certificado ganhou 4 campos e perdeu 2** (saldo +2). A Q284-2 dizia «3 campos novos» e a D-N771 «4»; valeu a D-N771. A perda de `Dias_Aviso_Vencimento` é a «substituição pelo parâmetro» que você aprovou; o aviso deixa de poder ser diferente por certificado.
- **Só quatro dos nove campos `Referencia_Cofre*` foram trocados** (certificado, CSC, CSRT e Client Secret, os que a Q284-2 citou). **Ficaram como texto** os cinco do canal bancário (`Referencia_Cofre_Segredo`, `Referencia_Cofre_Chave_Aplicacao`, `Referencia_Cofre_Callback`; Tesouraria) e da credencial do PFE (`Referencia_Cofre_Credenciais` nas duas entidades; Contabilidade e Fiscal): Q285-1.
- **Duas ações novas** em `tipo_acao_auditoria` (`gerir_segredo` e `usar_segredo`), porque a Q284-2 manda gerar evento a cada uso e a cada troca e a lista não tinha. **O motivo é obrigatório** na troca (`auditoria_exige_motivo`).
- **`cabecalho` na trilha do cofre:** a trilha registra que o segredo mudou, nunca o conteúdo.
- **O `Acesso_Total` não vê o conteúdo do segredo** (nem o administrador). Está escrito na seção 44.1.
- **Valores iniciais meus:** avisos em 60, 30, 15 e 7 dias; bloqueio sim; todos `provisorio`.

# 5. Perguntas (respondidas em 04/12/2026: seguir as recomendações, D-N773; nada aplicado, entram na próxima consolidação)

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| **Q285-1** | **Migrar para o cofre os 5 campos que ficaram como texto?** Canal bancário (3 campos, Tesouraria) e credencial do PFE (2 campos, Contabilidade e Fiscal). Hoje só dizem «onde está» num cofre de fora. Migrar dá uma regra única para todo segredo do ERP, com cifra, rotação e evento de uso; custa 5 campos trocados por referência (+5 FK), sem entidade nova, e mexe no texto do documento 250. | **APROVADA em 04/12/2026 (D-N773).** **Sim**, os 5 na próxima consolidação |
| **Q285-2** | **Onde fica a chave mestra?** (a) **serviço de chaves gerenciado** (KMS, com HSM do provedor), (b) HSM próprio, (c) chave num arquivo protegido do servidor. A escolha **não muda o dicionário** (a entidade tem `Versao_Chave_Dados`), mas muda custo, a exigência do contador e o plano de recuperação. | **APROVADA em 04/12/2026 (D-N773).** **(a)**: serviço de chaves gerenciado; (c) só em desenvolvimento |

**Segue em aberto, sem bloquear:** A1 ou A3 (o A3 exige agente local ou HSM para assinar; o desenho do agente fica para o documento da transmissão) e certificado próprio ou procurador.

**Próximos números: D-N774, documento 286.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*

*Q285-1 e Q285-2 aplicadas na revisão 71 (04/12/2026; documento 286; D-N774).*
