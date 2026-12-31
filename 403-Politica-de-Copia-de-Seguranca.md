# Política de Cópia de Segurança — Documento 403

*Mlegate · ERP · 30/12/2026 · versão 2 (**aplicada na revisão 112**; documento 404). Vale para SQL Server, PostgreSQL e Oracle. A direção aprova.*

# 1. Regra em uma linha

**Três cópias cifradas, a cada 15 minutos, uma delas que ninguém consegue apagar, e restauração testada a cada três meses.** Cópia que nunca foi restaurada não conta.

# 2. O que se copia

| **O quê** | **De quanto em quanto tempo** |
|--------------------------------------------------|----------------------------------------|
| Banco inteiro | Todo dia, de madrugada |
| Transações do banco | A cada **15 minutos** |
| Documentos do GED (notas, contratos, imagens) | A cada 15 minutos. Ficam fora do banco e **precisam ir junto** |
| Chaves e certificados | A cada troca e uma vez por dia, num cofre **separado** da cópia |
| Configuração do servidor | Todo dia |
| Código-fonte da Mlegate | A cada mudança, em repositório com cópia em outra empresa |

# 3. Onde fica e por quanto tempo

| **Lugar** | **Serve para** | **Quanto tempo** | **Alguém apaga?** |
|------------------------------|------------------------------|--------------------|--------------------|
| **No servidor principal** | Voltar rápido de um erro | 7 dias | Pelo prazo |
| **Segundo local no Brasil** | Ataque, incêndio, erro antigo | **35 dias**, mais a de fim de mês por **12 meses** | **Não, nem o administrador** |
| **Servidor secundário** | Assumir na queda | 7 dias | Pelo prazo |

- **Órgão público:** os três lugares ficam no Brasil.
- **Cópia não é arquivo.** O que a lei manda guardar por cinco anos ou mais fica no banco e no GED, e não numa cópia velha.

# 4. Quanto se perde e em quanto tempo volta

| **Situação** | **Perda máxima** | **Volta em** |
|----------------------------------------|--------------------|--------------------|
| Queda do principal | 15 minutos | 4 horas |
| Alguém apagou ou estragou dados | Zero, até o instante do erro, se a cópia das transações existir | 4 horas |
| Ataque que cifra o servidor | 15 minutos | 1 dia, porque o servidor é refeito |

*São metas. Só prometer ao cliente depois de medir com o tamanho real do banco dele.*

# 5. Proteção da cópia

1. **Cifrada** antes de sair do servidor. A chave **nunca** vai junto. Sem ela, a cópia não volta: por isso há duas guardas da chave, em lugares diferentes.
2. **Conta separada.** Quem administra o servidor não tem a senha do segundo local. Se o servidor for invadido, a cópia sobrevive.
3. **Segundo fator** em todo acesso à cópia.
4. **Conferida** logo depois de feita: o arquivo abre e está inteiro.
5. **Vigiada.** Uma falha avisa. Duas seguidas, ou uma hora sem cópia, é incidente.

O [guia federal contra ataque de resgate](https://www.gov.br/governodigital/pt-br/privacidade-e-seguranca/ppsi-2.0/arquivos/guia_ransomware_v1-3.pdf) pede o mesmo: três cópias, uma fora, uma isolada e uma que não se apaga (li essa parte por resumo). O [CERT.br](https://cert.br/docs/ransomware/certbr-ransomware.pdf) pede cópia fora da rede e teste de restauração.

# 6. Restaurar

1. **Pedido escrito**, com o motivo e o instante a que se quer voltar. Banco de cliente: o cliente autoriza.
2. Quem pede **não** é quem autoriza.
3. Restaura-se **ao lado**, nunca por cima do banco em uso.
4. **Apagar de novo** os dados que alguém mandou eliminar depois daquela cópia (LGPD).
5. **Conferir:** quantidade de registros, saldo contábil, última nota emitida.
6. Só então trocar. Antes de emitir nota, conferir a numeração com o fisco.
7. Registrar o tempo gasto e a perda.

**Teste:** a cada três meses, a restauração completa, em servidor separado. Todo mês, uma cópia sorteada é aberta.

# 7. Dado pessoal que o titular mandou apagar

Ele sai do ERP na hora e continua nas cópias até elas vencerem: até 35 dias, ou 12 meses na cópia de fim de mês. A pessoa é avisada disso. Se uma cópia antiga for restaurada, o ERP apaga de novo antes de abrir. **Não achei orientação da ANPD sobre esse ponto:** o jurídico confirma se os 12 meses são aceitáveis.

# 8. Os três bancos

| **Ponto** | **SQL Server Standard** | **PostgreSQL** | **Oracle** |
|--------------------|------------------------------|------------------------------|------------------------------|
| **Ferramenta** | BACKUP do próprio banco | [pg\_basebackup e arquivo contínuo](https://www.postgresql.org/docs/18/continuous-archiving.html) | RMAN |
| **Cifra da cópia** | Do próprio banco | Arquivo cifrado antes de sair | Standard: arquivo cifrado antes de sair. [Enterprise com licença extra](https://docs.oracle.com/en/database/oracle/oracle-database/19/dblic/Licensing-Information.html): o próprio banco |
| **Voltar a um instante** | Um banco de cada vez | **O servidor inteiro.** Por isso, um servidor de banco por cliente, ou restaurar ao lado | O banco inteiro |
| **Cópia rápida só do que mudou** | Sim | Sim, a partir da versão 17 | [Só na Enterprise](https://docs.aws.amazon.com/prescriptive-guidance/latest/evaluate-downgrading-oracle-edition/compare-features.html) |
| **Roteiro** | Escrito, **não executado** | Escrito e **testado** | Escrito, **não executado** |

# 9. O que foi testado

Montei o banco inteiro do ERP no PostgreSQL, com 150 mil lançamentos, e apaguei uma tabela de propósito. **13 certos, 0 com falha:**

- A cópia saiu cifrada, sem nenhum nome de tabela visível.
- A restauração voltou ao instante anterior ao erro, **com todos os lançamentos**, e o principal seguiu no ar.
- Chave errada, cópia adulterada, chave guardada junto e restauração por cima: **tudo recusado**.

A cópia levou 4 segundos e a restauração, 3. **O banco tinha só 161 MB:** esses tempos não servem de promessa para banco grande.

**Não testei:** a cópia para outro local, a trava contra apagar e a cópia dos documentos do GED. Dependem do servidor contratado.

**No dicionário:** `Cad_Copia_Politica`, `Mov_Copia_Execucao`, `Mov_Copia_Restauracao` e `Mov_Lgpd_Eliminacao`, com as regras CS1 a CS14. Banco: 4.073 gravações e 143 permissões certas, 0 com falha.

# 10. Quem faz o quê

| **Papel** | **Quem** |
|----------------------------------------|--------------------|
| Cuida das cópias todo dia | [programador 1] |
| Guarda a conta do segundo local | [quem responde pela segurança] |
| Autoriza restauração | [direção] e o cliente |
| Confere o teste a cada três meses | [quem não fez a cópia] |

# 11. Perguntas

| **Nº** | **Pergunta** | **Recomendação** |
|----------------|--------------------------------|----------------------------------------|
| **Q403-1** | Guardar a cópia por 35 dias, mais a de fim de mês por 12 meses? | **Aprovada em 30/12/2026.** **Sim** |
| **Q403-2** | Oracle: oferecer na Standard (SE2) ou só na Enterprise? | **Aprovada em 30/12/2026.** **Na Standard**, com disco e arquivo cifrados por fora. Na Enterprise, quando o cliente já tiver |
| **Q403-3** | Um servidor de PostgreSQL para cada cliente, na mesma máquina? | **Aprovada em 30/12/2026.** **Sim.** Assim um cliente volta no tempo sem mexer nos outros |

Aprovada por: [ ]  Data: [ ]
