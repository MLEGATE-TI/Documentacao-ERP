# Roteiro da Prova: os três bancos, as classes em C# e os testes — Documento 389

*Mlegate · ERP · para a equipe de programação · 29/12/2026 · versão 13, de 31/12/2026, com os números da revisão 120 (D-N999, D-N1000, D-N1026, D-N1028, D-N1034, D-N1052, D-N1054, D-N1057, D-N1061, D-N1064 e D-N1066)*

*Você escreveu «seguir as recomendações, deixar em framework e c#, e react» e «colocar os testes de banco também em oracle».*

# 1. O que a equipe recebe

Tudo está no **DDL-Revisao120.zip** (revisão 120, documento 428), que substitui os anteriores.

| **Pasta** | **O que é** | **Já foi testado?** |
|--------------------|----------------------------------------|------------------------------|
| `sqlserver` | Script das 2.274 tabelas, com a coluna que detecta conflito | **Não.** Só gerado |
| `postgresql` | O mesmo, para PostgreSQL 16 | **Sim.** 4.297 conferências certas, e 143 de permissão |
| `oracle` | O mesmo, para Oracle 19c ou mais novo. **Novo** | **Não.** Só gerado e conferido na sintaxe |
| `csharp` | As classes geradas do dicionário e a ligação com o Entity Framework. **Novo** | Em parte (seção 2) |
| `csharp/Mlegate.Erp.Acesso` | O login. **Novo** | **Sim**, 32 casos, sem o banco |
| `avisos_efd_icms` | As 22 consultas dos avisos | PostgreSQL **sim**, 50 casos. SQL Server e Oracle **não** |
| `avisos_ecd_ecf` | As 89 consultas: ECD, ECF, notas, cartão, bônus e multas | PostgreSQL **sim**, 274 casos. SQL Server e Oracle **não** |
| `avisos_producao_expedicao` | As 119 consultas de produção, confecção, consignação, vencido, rota, garantia, entrega, importação, qualidade e requisição de compra. **Novo** | PostgreSQL **sim**, 994 casos. SQL Server e Oracle **não** |
| `consultas_estoque_expedicao_compra` | Disponível, painel da expedição, sugestão, prazo da consignação, entrada e horários da rota, e fila do comprador. **Novo** | PostgreSQL **sim**, 261 casos e 250 empresas sorteadas. SQL Server e Oracle **não** |
| `calculadora_agenda`, `_producao`, `_confeccao_consignacao`, `_rota`, `_garantia`, `_parcelas`, `_importacao`, `_qualidade` e `_requisicao` | As regras em Python, com as provas, para passar para C#. **Novo** | **Sim** |
| `copia_de_seguranca` | Cópia e restauração. **Novo** | PostgreSQL **sim**. SQL Server e Oracle **não** |
| `ferramentas` | Os geradores | Sim |

# 2. O que conferi e o que falta

- **Classes:** são **2.274**, uma por tabela. No documento 388 eu disse 1.663, porque contei o cadastro com vigência como uma classe só. Ele precisa de duas.
- **Classes contra o banco:** comparei os 23.518 campos com as tabelas criadas no PostgreSQL: nome, tipo, tamanho e se aceita vazio. **Nenhuma diferença.**
- **Ligação com o Entity Framework** (`ErpContexto.cs`): compila contra uma imitação que escrevi, e **não** contra o verdadeiro. O primeiro passo da equipe é compilar de verdade.
- **SQL Server e Oracle:** nenhum dos dois scripts foi executado. Espere ajustes.

# 3. O que é diferente em cada banco

| **Assunto** | **SQL Server** | **PostgreSQL** | **Oracle** |
|--------------------|----------------------|----------------------|----------------------------|
| **Duas gravações do mesmo registro** | Coluna `versao_linha`, automática | Coluna `xmin`, que já existe | Coluna `VERSAO_LINHA`. A biblioteca soma 1 |
| **Vigência sobreposta** | Gatilho | Restrição do próprio banco | Gatilho, com reserva do registro |
| **Texto vazio** | Diferente de nulo | Diferente de nulo | **Igual a nulo** |
| **Data** | Só o dia | Só o dia | Guarda a hora. O script barra hora diferente de zero |
| **Sim ou não** | `bit` | `boolean` | `NUMBER(1)`, 0 ou 1 |
| **Texto longo** | Aceita comparar | Aceita comparar | **Não aceita** comparar com `=` |
| **Unicidade com condição** | Índice com filtro | Índice com filtro | Índice sobre expressão |

**Três regras que valem para os três bancos, por causa do Oracle:**

1. **Texto vazio nunca é gravado.** A biblioteca troca por nulo.
2. **Texto longo não entra em busca exata.** São cerca de 1.600 colunas. Nome e sigla ganharam tamanho (200 letras) e podem ser pesquisados.
3. **O provedor da Oracle [não aceita](https://www.nuget.org/packages/Oracle.EntityFrameworkCore/) o tipo de data simples do C#** (`DateOnly`). O `ErpContexto` já converte. A nota é da versão 11 do provedor, e supus que a 10 seja igual.

# 4. Passo a passo

## Passo 1. Preparar

- .NET 10 (SDK), numa máquina de desenvolvimento.
- Três **bases de teste vazias**, nunca de produção: SQL Server, PostgreSQL 16 e Oracle.
- No Oracle, a equipe pode usar uma base de cliente ou o [Oracle Free](https://www.oracle.com/database/free/), com 2 processadores, 2 GB de memória e 12 GB de dados. **Leiam a licença antes:** eu não a li.

**Se a base de teste já tem dados da revisão 116:** preencher antes as colunas novas obrigatórias (o número em 10 tabelas; a filial no inventário e no bloqueio) e acertar os repetidos, porque entram 76 travas contra cadastro repetido. A lista está no LEIA-ME do pacote. Em base vazia, nada disso é preciso.

## Passo 2. Criar as tabelas

Rodar da onda 0 à 9, depois `vigencia.sql`, `comentarios.sql` e, por último, `seguranca.sql`. Antes dele, criar à mão o acesso `erp_dono`. Se der erro, parar e me mandar a mensagem.

**SQL Server** (o `-I` e o `-f 65001` são obrigatórios: aspas e acentos):

```
sqlcmd -S SERVIDOR -d master -E -Q "CREATE DATABASE erp_teste; ALTER DATABASE erp_teste SET READ_COMMITTED_SNAPSHOT ON;"
sqlcmd -S SERVIDOR -d erp_teste -E -b -I -f 65001 -i sqlserver\onda_0_Fundacao.sql
```

**PostgreSQL:**

```
createdb erp_teste
psql -v ON_ERROR_STOP=1 -d erp_teste -f postgresql/onda_0_Fundacao.sql
```

**Oracle** (o programa pede a senha; use SQL*Plus ou SQLcl):

```
set NLS_LANG=AMERICAN_AMERICA.AL32UTF8
sqlplus ERP@//SERVIDOR:1521/BASE @oracle/onda_0_Fundacao.sql
```

**Passa se:** os três terminam com 2.222 tabelas.

## Passo 3. Testar a trava de vigência

No SQL Server, rodar `teste_vigencia_sqlserver.sql`. **Passa se** todas as linhas disserem OK. No PostgreSQL já passou. No Oracle, repetir os mesmos casos à mão.

## Passo 3-A. Testar as permissões e a cópia (novo)

- **Permissões:** entrar como `erp_aplicacao` e tentar alterar `mov_auditoria_evento` e apagar uma tabela. **Passa se** o banco recusar as duas. No PostgreSQL já passou.
- **SQL Server Standard:** rodar `instalacao_sqlserver_standard.sql` numa base de teste. **Passa se** `encryption_state` chegar a 3.
- **Cópia:** copiar, apagar uma tabela de propósito e restaurar **ao lado**, até o minuto anterior. **Passa se** a tabela voltar inteira. Anotar o tempo e o tamanho do banco.

- **Avisos da EFD-ICMS/IPI:** rodar as 22 consultas de `avisos_efd_icms` do seu banco, com um mês qualquer. **Passa se** nenhuma der erro.
- **Avisos da ECD, da ECF e das multas:** o mesmo com as 89 de `avisos_ecd_ecf`.
- **Avisos e consultas da produção e da expedição:** o mesmo com as 119 de `avisos_producao_expedicao` e as 7 de `consultas_estoque_expedicao_compra`. Nestas, anotar também **o tempo**, com muitos dados.

## Passo 4. Compilar

```
cd csharp/Mlegate.Erp.Banco
dotnet build
```

O comando baixa o Entity Framework e os provedores dos três bancos. **Passa se** compilar sem erro. As versões estão em aberto dentro da 10: depois do primeiro acerto, fixem o número exato.

Para repetir a comparação das classes com o banco:

```
psql -X -At -F"|" -d erp_teste -o colunas.csv -c "select table_name, column_name, data_type, is_nullable, coalesce(character_maximum_length,0), coalesce(numeric_precision,0), coalesce(numeric_scale,0), is_identity from information_schema.columns where table_schema='public' order by 1, ordinal_position"
dotnet run --project csharp/Mlegate.Erp.Confere -- colunas.csv
```

## Passo 5. Escrever as oito operações

Ficam na biblioteca `Mlegate.Erp.Banco`. Cada uma com o seu teste, nos três bancos:

| **Operação** | **Passa se** |
|------------------------------|--------------------------------------------------|
| **1. O que vale numa data** (já escrita: `VigenteEm`) | Traz um registro só, no primeiro e no último dia do período |
| **2. Trocar a vigência** | Fecha a antiga e abre a nova na mesma transação, sem buraco |
| **3. Gravar com auditoria** | Mostra quem, quando, o valor antigo e o novo |
| **4. Conferir referência genérica** | Recusa o que aponta para registro que não existe |
| **5. Numerar em sequência** | Duas pessoas ao mesmo tempo: sem número repetido e sem buraco |
| **6. Gravar em lote** | Grava 100 mil linhas. Anotar o tempo |
| **7. Detectar conflito** | Duas pessoas no mesmo registro: a segunda recebe aviso |
| **8. Controlar a transação** | Erro no meio desfaz tudo |

## Passo 6. O caminho completo

1. Cadastrar empresa, filial, usuário e participante.
2. Lançar um título a pagar de 1.000,00.
3. Pagar 1.000,00.
4. Contabilizar o título e o pagamento.

**Passa se** o débito bate com o crédito, o título fica zerado e a auditoria mostra os passos. Tudo **igual nos três bancos**, sem mudar uma linha do código do módulo.

## Passo 7. Medir

Anotar, em cada banco: o tempo para ligar com as 31 tabelas da prova e com as 323 da base, e o tempo de gravar e de consultar. O limite aceitável é a equipe que define.

## Passo 8. Decidir

- **Deu certo:** seguir para a base e o financeiro.
- **Falhou só no Entity Framework:** trocar a peça dentro da biblioteca. São 31 tabelas, e não mil.
- **Falhou num banco só:** corrigir no gerador, e nunca à mão.

# 5. O React

O React **não fala com o banco**. Fala com o serviço em C#. Na prova, uma tela basta: a lista de títulos, com o botão de pagar. Ela mostra o aviso quando outra pessoa mudou o registro antes.

# 6. As regras, em uma linha cada

- **Nenhum SQL fora** da biblioteca `Mlegate.Erp.Banco`.
- **Ninguém edita** a pasta `Gerado`. Mudou o dicionário, gera de novo.
- **Toda entrega** roda os testes nos três bancos.
- **A agenda** das rotinas fica no serviço em C#, e não no banco.
- **Senha nunca** vai no código nem no repositório.

# 7. O que preciso de volta

- As mensagens de erro do passo 2 e do passo 3-A, no SQL Server e no Oracle.
- Os tempos do passo 7.
- O que os dois programadores já conhecem (Q388-10).
