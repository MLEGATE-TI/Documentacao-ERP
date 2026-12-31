# Consolidação da Revisão 112 — Documento 404

*Mlegate · ERP · Dicionário de dados · 30/12/2026*

*Você escreveu «seguir recomendações e consolidar, não tenho ainda o dominio do ERP» (D-N1026).*

# 1. Resumo

A **revisão 112** aplica os documentos 398 a 403: login, segurança do banco, hospedagem, preparo para a ISO 27001 e a ISO 27701, e cópia de segurança.

| Medida | Revisão 111 | Revisão 112 | Diferença |
|---|---|---|---|
| Entidades | 1.794 | **1.832** | +38 |
| Campos | 21.108 | **21.567** | +459 |
| Campos de referência (FK) | 5.387 | **5.455** | +68 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 433 | **433** | 0 |
| Tabelas físicas | 2.088 | **2.126** | +38 |
| Travas de vigência | 534 | **552**, em 546 tabelas | +18 |

# 2. O que entrou

| Assunto | O que mudou | Regras |
|----------------|--------------------------------------------|----------------|
| **Login** | Senha, passkey, aplicativo de código, sessão, tentativas e suporte com autorização | SA1 a SA22 |
| **Segurança do banco** | Quatro acessos. O ERP não é mais dono do banco e não altera a auditoria | SA23 a SA40 |
| **Proteção do dado** | Nível de cada campo, campo escondido por perfil, conexões permitidas, registro de erro | SA41 a SA50 |
| **Hospedagem** | Principal no Brasil e secundário fora. Físico, Azure, AWS ou Google | HO1 a HO13 |
| **ISO 27001 e 27701** | 171 controles carregados, riscos e registros da gestão | GI1 a GI7 |
| **Cópia de segurança** | Política, execução e restauração | CS1 a CS14 |
| **LGPD** | Suboperadores, compartilhamento, eliminação e pedido de autoridade | PP1 a PP7 |

**Nomes trocados.** Três prefixos de regra já existiam em outros módulos. Nos documentos 398 a 403, AS virou **SA**, SG virou **GI** e PV virou **PP**. Os números são os mesmos.

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.073 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Cópia e restauração no PostgreSQL | **13 certos, 0 com falha** |
| Login no ASP.NET Core 10 | **32 certos, 0 com falha**, sem o banco |
| Classes em C# | 2.126, iguais ao banco |
| Cargas novas | 2.746 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 4. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| **Domínio do ERP.** Precisa existir antes da primeira passkey, que vale só nele | **Você** |
| Confirmar quem responde pela segurança. Registrei você | **Você** |
| Comprar a ISO 27001 e a ISO 27701 | **Você** |
| Cotar a licença do SQL Server e a do Oracle para oferecer o ERP como serviço | **Você**, com um revendedor |
| Escolher o servidor, o provedor do secundário e o serviço de chaves | **Você** |
| Cláusulas do contrato com o cliente e o prazo da cópia de fim de mês | Jurídico |
| Executar as permissões e a cópia no SQL Server e no Oracle | Equipe |

# 5. O pacote para a equipe

O **DDL-Revisao112.zip** substitui os anteriores. Traz as permissões de cada banco, os roteiros de cópia, o login em C# e a pasta `carga_seguranca`. **Quem já copiou o da 110 ou o primeiro da 111:** apagar a pasta `Gerado` antes. O documento 389 ganhou o passo 3-A, para testar permissões e cópia.

# 6. Contador

Nada novo. Nenhuma pergunta deste conjunto é contábil.

# 7. O que vem depois

**Próximo passo, já aprovado (Q400-5):** auditoria (nº 12) e EFD-ICMS/IPI (nº 26). Falta carregar as famílias de transmissão e programar os 18 avisos já registrados.

- **31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** receita de dezembro de quem entra no Simples, e a Dirbi de novembro.
