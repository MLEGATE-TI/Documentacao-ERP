# Consolidação da Revisão 71 — Documento 286

*Mlegate · ERP · Dicionário de dados · 04/12/2026*

*Alberto escreveu «consolidar» depois de aprovar a Q285-1 e a Q285-2 pela recomendação (D-N773). Este documento diz o que entrou no dicionário e o que mudou em relação ao que eu tinha proposto.*

# 1. Resumo

A **revisão 71** migra para o cofre de segredos cifrado os **5 campos de texto** que tinham ficado com «onde está o segredo» (Q285-1) e registra a decisão da **chave mestra** (Q285-2). **Nenhuma entidade nova e nenhum campo a mais**: cada campo de texto foi **trocado** por uma referência a `Cad_Cofre_Segredo`. Agora **todo segredo do ERP** (certificado, senha, Client Secret, CSC, CSRT, chave da aplicação do banco, segredo do webhook e credencial do PFE) tem a mesma regra: cifrado, com rotação e evento de uso.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 70 | Revisão 71 | Diferença |
|---|---|---|---|
| Entidades | 1.308 | **1.308** | 0 |
| Campos | 15.442 | **15.442** | 0 |
| Campos de referência (FK) | 3.921 | **3.926** (3.924 para entidade; 2 autorreferências) | +5 |
| Entidades mestres | 285 | **285** | 0 |
| Domínios em `Cad_Classe_Sistema` | 398 | **398** | 0 (os valores de `tipo_segredo_cofre` vão de 5 para 8) |
| Tabelas físicas esperadas | 1.593 | **1.593** | 0 |

**Nenhum erro de integridade** (nome repetido, campo duplicado, versão fora do padrão, domínio fora da lista, FK para entidade inexistente); avisos iguais (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0 (revisão 108)**, **Tesouraria (revisão 16)** e **Contabilidade e Fiscal (revisão 76)**; o texto do **documento 250** ganhou uma nota. Os outros 11 módulos não foram alterados.

# 2. O que entrou

| Módulo | Entidade | Saiu (texto) | Entrou (referência ao cofre) | Tipo do segredo |
|---|---|---|---|---|
| Tesouraria | `Cad_Conta_Bancaria_Canal` | `Referencia_Cofre_Segredo` | `ID_Segredo_Client` (opcional) | `client_secret` |
| Tesouraria | `Cad_Conta_Bancaria_Canal` | `Referencia_Cofre_Chave_Aplicacao` | `ID_Segredo_Chave_Aplicacao` (opcional) | `chave_aplicacao` |
| Tesouraria | `Cad_Conta_Bancaria_Canal_Webhook` | `Referencia_Cofre_Callback` | `ID_Segredo_Callback` (opcional) | `segredo_callback` |
| Contabilidade e Fiscal | `Cad_Integra_Contador_Configuracao` | `Referencia_Cofre_Credenciais` | `ID_Segredo_Credenciais` | `credencial_pfe` |
| Contabilidade e Fiscal | `Cad_Destda_Parametro_Uf` | `Referencia_Cofre_Credenciais` | `ID_Segredo_Credenciais` (opcional) | `credencial_pfe` |

Também entraram: **3 valores novos** em `tipo_segredo_cofre` (`chave_aplicacao`, `segredo_callback`, `credencial_pfe`), a **regra da chave mestra** na seção 44.1 da Fase 0 (**serviço de chaves gerenciado**, KMS com HSM do provedor; arquivo protegido do servidor só em desenvolvimento) e o **requisito de infraestrutura** no plano de implementação (documento 31).

# 3. O que não entrou

- **As cargas** do catálogo de relações do grafo (`Cad_Rastreio_Relacao`, ~3.900 candidatas) e das famílias de transmissão e do mapa de resultados.
- **O DDL e o T-SQL** não foram regerados (o gerador continua perdido). Esperadas: **1.593 tabelas físicas**.
- **A escolha do provedor do serviço de chaves** (nuvem e produto) e o plano de recuperação da chave mestra: é decisão de infraestrutura, fora do dicionário.

# 4. Leituras minhas, para você corrigir

- **Reaproveitei `client_secret` para o segredo do canal bancário** (em vez de criar um valor só para o banco). Os três valores novos (`chave_aplicacao`, `segredo_callback`, `credencial_pfe`) são nomes meus.
- **O `Dias_Aviso_Vencimento` do canal bancário (Tesouraria) ficou**: é o aviso de vencimento da credencial do banco; só o do **certificado** virou parâmetro (revisão 70).
- **Os campos novos mantêm a obrigatoriedade dos antigos**: o do Integra Contador continua obrigatório; os demais, opcionais.
- **No documento 250 não reescrevi as tabelas antigas**: acrescentei uma nota no fim dizendo que os nomes `Referencia_Cofre*` são lidos como os campos novos (o texto original fica como histórico).

# 5. Perguntas para você

Nenhuma nova. **Seguem abertas, sem bloquear:** A1 ou A3 (o A3 exige agente local ou HSM para assinar) e certificado próprio ou procurador.

**Próximos números: D-N775, documento 287.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
