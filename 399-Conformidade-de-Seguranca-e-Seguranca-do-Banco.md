# Conformidade de Segurança e Segurança do Banco — Documento 399

*Mlegate · ERP · 29/12/2026 · versão 5 (**aplicada na revisão 112**; documento 404). Completa o documento 398.*

*A versão 2 fixa o **SQL Server Standard** como edição do ERP (seção 4.1). As versões 3 e 4 registram as respostas das Q399-2 e Q399-5. O que faltava nos itens «Em parte» está no **documento 400**, seção 4.*

# 1. Resposta

**O desenho segue as principais normas de acesso e criptografia, daqui e de fora. Ainda não dá para dizer que o ERP «cumpre».** Três motivos:

- **O programa ainda não existe.** Norma se cumpre no sistema rodando, e não no papel.
- **Boa parte depende do servidor e da rotina:** cópia, atualização, teste de invasão, revisão de quem tem acesso.
- **Certificado é dado por auditor**, à empresa e ao processo. Nenhum dicionário recebe ISO 27001.

A conferência achou **falhas no desenho**, inclusive no login que propus hoje. Corrigi todas as que cabem no dicionário (seção 3).

**Segurança do banco de dados:** faltava. O pacote criava as tabelas e nenhuma permissão. Agora cria, e testei: **122 certos, 0 com falha** (seção 4).

# 2. Norma por norma

**Situação:** *Desenhado* = está nas tabelas e regras. *Em parte* = falta algo do servidor, do processo ou da leitura.

| **Norma** | **O que pede** | **Situação** |
|------------------------------|----------------------------------------|------------------------------|
| **NIST 800-63B** (EUA): senha e login | Senha comprida, segundo fator, sessão com fim | **Desenhado** |
| **OWASP ASVS 5.0** (mundial): programa seguro | 17 capítulos | **Em parte.** Li o de login. Os outros, só o nível 1 |
| **OWASP**: guarda de senha | 220 mil voltas | **Desenhado** e testado |
| **FIPS 140-3** (EUA): equipamento que guarda a chave | Certificado novo. O 140-2 foi para a lista histórica em 21/09/2026 | **Em parte:** depende do serviço contratado |
| **ISO 27001 e 27002** (mundial) | Gestão da segurança | **Em parte.** A norma é paga e não li. Citei os itens de memória |
| **PCI DSS** (cartão) | Proteger o número do cartão | **Fora:** o ERP não guarda cartão |
| **LGPD**, arts. 46 a 49 | Proteger desde o projeto, avisar vazamento | **Desenhado** |
| **ANPD, Resolução 15/2024** | Três dias úteis, registro por cinco anos | **Desenhado.** Faltavam 14 campos |
| **GDPR** (Europa) | Proteção equivalente | **Em parte.** Brasil e Europa se [reconhecem desde 26/01/2026](https://www.serpro.gov.br/menu/noticias/noticias-2026/brasil-e-uniao-europeia-reconhecem-adequacao-em-protecao-de-dados-efeitos-sobre-fluxos-internacionais). Não conferi artigo por artigo |
| **Marco Civil** e Decreto 8.771 | Registro de acesso por seis meses | **Desenhado** |
| **ICP-Brasil** | Algoritmos do certificado | **Em parte.** A instrução nova, de 2026, não abriu; li por site secundário |
| **Banco Central**, Resoluções 538 e 5.274 | Segundo fator, teste de invasão anual, chave do Pix isolada | **Em parte.** Li por [escritório](https://ndmadvogados.com.br/artigo/seguranca-cibernetica-bcb-538-cmn-5274/) e fornecedor, e não o texto |
| **Órgão público**, Decreto 10.540 | CPF ou certificado, termo, funções separadas | **Desenhado** |
| **Órgão federal**, [Portaria 9.511/2025](https://assespropr.org.br/wp-content/uploads/2025/11/Portaria-MGI-n%C2%B0-9.511-2025.pdf) | Programa próprio de segurança | **Em parte.** Obriga o órgão, que repassa em contrato. Não li a lista de controles |
| **Informação sigilosa do Estado** | Nuvem própria no Brasil | **Não atende**, e não precisa: não é o uso do ERP |

**A CAIXA Cartões Pré-Pagos**, por ser instituição de pagamento, deve cair nas regras do Banco Central. Se ela usar o ERP, a Mlegate entra como fornecedora e terá de mostrar provas.

# 3. O que estava errado ou faltando

| **Ponto** | **Antes** | **Agora** |
|------------------------------|------------------------------|------------------------------|
| Força da senha guardada | 100 mil voltas, o padrão da Microsoft | **220 mil.** Senha antiga é refeita quando a pessoa entra |
| Código de recuperação | 16 letras | **24**, para guardar com resumo simples |
| Travar a conta de um colega de propósito | Bastava errar cem vezes | Passkey e aparelho confiável **não** são barrados |
| Vazamento de dados | Faltavam causa, risco, motivo da demora e prazo de guarda | Entraram |
| Permissão no banco | Nenhuma | Quatro acessos separados |
| Prova para o auditor | Não havia onde guardar | Duas tabelas, com 10 rotinas prontas |

**Duas fraquezas que não são nossas:** a nota fiscal ainda se assina com SHA-1 (a conferir no manual de cada nota), e o eSocial aceita cifras antigas. O ERP usa isso **só nesses canais**, porque o governo exige.

# 4. Segurança do banco de dados

**O ERP não entra mais como dono do banco.** Se alguém invadir o programa, não derruba tabela nem apaga o rastro.

| **Acesso** | **Quem usa** | **O que pode** |
|--------------------|--------------------|----------------------------------------|
| `erp_dono` | Só o instalador. É criado à mão, na instalação | Cria e muda tabela |
| `erp_aplicacao` | O ERP | Lê e grava. Em 16 tabelas de registro, **só acrescenta** |
| `erp_leitura` | O BI | Lê, menos senha, chave e dado sensível |
| `erp_guarda` | A rotina de limpeza | Apaga registro vencido, e nada mais |

**Provado no PostgreSQL:** o ERP não altera a auditoria, não cria tabela, não dá permissão a si mesmo e não grava arquivo no servidor. O login de um cliente não entra no banco de outro.

**Disco e cópia cifrados: a edição importa.**

| **Banco** | **O que oferece** |
|----------------------------|--------------------------------------------------|
| **SQL Server Standard ou Enterprise** | [Cifra o banco e a cópia](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022?view=sql-server-ver16) |
| **SQL Server Express ou Web** | **Não cifra** nem o banco nem a cópia |
| **PostgreSQL** | [Não cifra sozinho](https://www.postgresql.org/docs/16/encryption-options.html). Cifra-se o disco do servidor |
| **Oracle** | Só no Enterprise, com licença extra |

**Atenção:** quem perde a chave da cópia perde a cópia. Ela fica guardada em outro lugar.

## 4.1. SQL Server Standard

**A Standard atende.** Tem a criptografia do banco e da cópia, a auditoria e todas as permissões desta seção. Procurei nos scripts do ERP e **não há nada que só exista na Enterprise**.

| **Limite da Standard** | [**2022**](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022?view=sql-server-ver16) | [**2025**](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025?view=sql-server-ver17) |
|------------------------------|--------------------|--------------------|
| Núcleos | 24 | **32** |
| Memória para dados | 128 GB | **256 GB** |
| Reconstruir índice com o sistema em uso | Não | Não |
| Edição de teste igual à Standard | Não | **Sim** (Standard Developer) |

- **Os limites são por servidor**, somando todos os clientes que estiverem nele.
- **Manutenção de índice** fica para a madrugada, porque para a tabela.
- **Servidor reserva:** a Standard aceita um banco por grupo. Com um banco por cliente, é um grupo por cliente.
- **Confira o servidor atual.** A Standard tem o SQL Server Agent, e o servidor contratado não tem. Pode ser outra edição, ou o Agent pode estar desligado. O comando `SELECT SERVERPROPERTY('Edition')` responde.
- **Preparar o banco:** deixei escrito um roteiro que recusa a edição errada, guarda a chave, cifra o banco e faz a primeira cópia. **Não foi executado.** Entra no pacote quando você aprovar.

**Se a pergunta era sobre o banco financeiro:** já está desenhado. As chaves de cada banco ficam cifradas no cofre, e a conexão usa certificado dos dois lados quando o banco oferece.

# 5. O que depende da Mlegate

| **Rotina** | **De quanto em quanto tempo** |
|--------------------------------------------------|------------------------------|
| Aplicar correção de segurança e procurar falha conhecida | Todo mês |
| Restaurar uma cópia e conferir | 3 meses |
| Revisar quem tem acesso | 6 meses |
| Trocar a chave de dados e ensaiar um incidente | 1 ano |
| Teste de invasão, por gente de fora | 1 ano |

Os prazos são escolha minha, menos o teste anual do cliente regulado pelo Banco Central.

# 6. O que foi testado

| **Teste** | **Resultado** |
|----------------------------------------|------------------------------------|
| Dicionário numa cópia, com o 398 | 1.811 entidades e 21.316 campos, sem erro de estrutura |
| Gravação no PostgreSQL | **4.005 certos, 0 com falha** |
| Permissões no PostgreSQL | **122 certos, 0 com falha** |
| Login no ASP.NET Core 10 | **32 certos, 0 com falha** |
| Classes em C# | 2.105, iguais ao banco |
| Permissões no SQL Server e no Oracle | **Só escritas. Não foram executadas** |

**Não testei:** invasão, criptografia do disco, cópia e servidor. Nada disso existe ainda.

# 7. Perguntas

| **Nº** | **Pergunta** | **Recomendação** |
|----------------|--------------------------------|--------------------------------|
| **Q399-1** | Qual é a edição do SQL Server do servidor de vocês? | **Respondida em 29/12/2026:** considerar a **Standard** |
| **Q399-2** | O ERP fica hospedado no Brasil? | **Respondida em 29/12/2026:** um servidor no Brasil e um fora (documento 400) |
| **Q399-3** | A Mlegate avisa o cliente de um vazamento em até 24 horas? | **Aprovada em 30/12/2026.** **Sim**, no contrato. O jurídico confirma |
| **Q399-4** | Teste de invasão por empresa de fora, antes do primeiro cliente e depois todo ano? | **Aprovada em 30/12/2026.** **Sim** |
| **Q399-5** | Buscar a certificação ISO 27001 agora? | **Respondida em 29/12/2026: sim.** Plano no documento 401 e minutas no 402 |
| **Q399-6** | Versão 2022 ou 2025? | **Aprovada em 30/12/2026.** **2025.** Aceita mais núcleos e memória, e tem edição de teste igual à Standard para os dois programadores. Não conferi o preço |
