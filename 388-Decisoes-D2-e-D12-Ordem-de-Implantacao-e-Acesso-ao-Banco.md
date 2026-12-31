# Decisões D-2 e D-12: por onde começar a programar e como o sistema fala com o banco — Documento 388

*Mlegate · ERP · 29/12/2026 · versão 3 (**aprovada**; Q388-1 a Q388-9 em 29/12/2026; MongoDB e tamanho da equipe acrescentados)*

*Você escolheu «decisoes d2 d12» (D-N998). As duas estavam abertas no documento 31 desde outubro.*

# 1. Resposta

| **Decisão** | **Recomendação** |
|----------------|------------------------------------------------------------|
| **D-2:** em que ordem programar | Criar **todas** as tabelas de uma vez e programar por **fatias**. Primeiro uma prova pequena, de 31 tabelas. Depois a base e o **financeiro** |
| **D-12:** como acessar o banco | Uma **biblioteca própria** em C#, com o **Entity Framework Core 10** por baixo e SQL escrito à mão só nos cálculos pesados |

**Um aviso importante:** não conte com o ERP novo para a virada de **01/03/2027**. Faltam dois meses e não há código. O sistema que a empresa usa hoje precisa estar pronto para a CBS e o IBS.

**O que mudou na versão 2:** você aprovou as recomendações e pediu os testes também em **Oracle**. A seção 7 responde se há outro banco bom. O roteiro para a equipe é o documento 389.

# 2. D-2: a ordem

## 2.1. A pergunta antiga mudou

Em outubro a dúvida era: seguir a ordem técnica ou adiantar a folha, por causa dos prazos do eSocial de outubro a dezembro. **Esses prazos já passaram**, e a folha atual cuida deles. Sobra a pergunta principal: o que dá resultado mais cedo, com menos risco?

## 2.2. O que eu medi

Contei, no dicionário de hoje (revisão 108), quantas tabelas cada módulo **exige** para existir:

| **Módulo** | **Tabelas exigidas** | **Precisa de quais outros, além da base?** |
|------------------------|----------|--------------------------------------------|
| Contas a pagar e receber | **38** | Nenhum |
| Contas a pagar e receber + tesouraria | **95** | 1 tabela da contabilidade |
| Compras | 42 | 1 da contabilidade |
| Vendas | 45 | 1 da contabilidade e 1 do estoque |
| Estoque | 44 | Nenhum |
| Produção | 85 | 2 de vendas e 1 da contabilidade |
| Folha | 323 | 3 da tesouraria e 2 do jurídico |
| **Contabilidade e fiscal** | **1.098** | Quase todos |

- **Não há dependência em círculo.** Qualquer módulo pode vir primeiro, menos o fiscal completo.
- **Criar tabela vazia não custa nada.** O script já cria as 1.957. Assim some a parte ruim do «corte mínimo», que era separar arquivos e manter dois caminhos de instalação.

## 2.3. As três opções

| **Opção** | **A favor** | **Contra** |
|------------------------|------------------------------|------------------------------|
| **A. Ordem técnica**, onda por onda | Simples de explicar | O jurídico viria em terceiro e o fiscal, enorme, em quarto. Demora a ter algo em uso |
| **B. Folha primeiro** | Não depende quase de ninguém | São 323 tabelas e o maior risco legal. Erro na folha vira multa e processo |
| **C. Fatias, com o financeiro primeiro** (recomendada) | São poucas tabelas, não envia nada ao governo e usa todos os motores da base | O fiscal fica para depois |

## 2.4. As fatias

| **Nº** | **Fatia** | **Tabelas novas** | **O que a empresa ganha** |
|------|------------------------------|----------|--------------------------------------|
| **1** | **Prova:** cadastrar, lançar um título, pagar e contabilizar | 31 | Nada ainda. Serve para testar a D-12 |
| **2** | **Base:** usuários, empresas, aprovação, plano de contas, auditoria | 296 | Cadastros e acesso |
| **3** | **Financeiro:** contas a pagar e receber, bancos, caixa | 66 | **O primeiro uso de verdade** |
| **4** | **Compras, estoque e vendas** | 83, mais a emissão da nota | Substitui o sistema de notas |
| **5** | **Contabilidade e fiscal** | 981 | Apurações e declarações. Será dividida por imposto |
| **6** | **Produção, contratos e jurídico** | 111 | Indústria e obra |
| **7** | **Folha** | 281 | Substitui a folha atual |
| **8** | **Portal, setor público e ramos** | 108 | Só com cliente |

O fiscal da fatia 5 é grande demais para uma etapa só. Quando chegar perto, proponho a ordem dos impostos num documento próprio.

**Quem usa primeiro:** sugiro a **própria Mlegate**, com o financeiro. Um erro ali não atinge cliente.

# 3. D-12: o acesso ao banco

## 3.1. O que já está decidido

SQL Server, C#, React e a possibilidade de trocar de banco sem refazer o sistema (04/10/2026). Falta escolher **a peça do meio**.

## 3.2. As três opções

| | **Entity Framework Core** | **Dapper** | **Tudo próprio (ADO.NET)** |
|--------------------|------------------------|------------------------|------------------------|
| **O que é** | Ferramenta da Microsoft que transforma objeto em tabela | Biblioteca leve: a equipe escreve o SQL | Só o básico do C# |
| **Trocar de banco** | Muda o provedor | Reescreve cada consulta que difere | Reescreve quase tudo |
| **Volume de código** | Menor | Médio | Maior |
| **Controle do SQL** | Menor | Total | Total |
| **Com 1.957 tabelas** | Precisa dividir por módulo | Não muda | Não muda |

**Recomendo o Entity Framework**, escondido atrás de uma biblioteca da Mlegate. Os módulos só enxergam a biblioteca. Se um dia ele não servir, troca-se por dentro. Nos cálculos pesados (fechar a folha, apurar imposto), a biblioteca usa SQL escrito à mão, num lugar só para cada banco.

## 3.3. O que eu testei

- **As classes em C# saem do dicionário.** Gerei as classes, uma por tabela: são 1.957, com 19.849 campos e 2.195 listas de valores (a versão 1 dizia 1.663, sem separar o cadastro com vigência). **Compilaram sem erro** no .NET 10 e conferem com o banco, campo a campo. Ninguém precisa digitá-las, e elas nunca ficam diferentes do banco.
- **Não consegui testar o Entity Framework.** O endereço de onde ele é baixado (`api.nuget.org`) está bloqueado para mim. Se você liberar nas configurações do Claude, em Capabilities, eu meço o tempo com as 1.957 tabelas.

## 3.4. Três cuidados que já sei

| **Risco** | **O que fazer** |
|------------------------------|------------------------------------------------|
| **Tabelas com gatilho.** São 511, pela trava de vigência. O modo padrão de gravar do Entity Framework [falha nelas](https://learn.microsoft.com/en-us/ef/core/providers/sql-server/misc) | Desligar esse modo nessas tabelas (`UseSqlOutputClause(false)`), pelo gerador. A gravação fica um pouco menos eficiente. O documento 31 indicava outro comando, `HasTrigger`: a página atual da Microsoft recomenda este |
| **Demora ao ligar.** Num [teste publicado](https://milanjovanovic.tech/blog/ef-core-compiled-models), 449 classes levaram 2 segundos. Com 1.957 tabelas, eu esperaria perto de 9, numa conta de proporção simples | Dividir por módulo e usar o modelo pré-compilado. Ele não aceita filtro automático por cliente, segundo o mesmo artigo. Para nós não é problema, porque cada cliente tem o seu banco |
| **Duas pessoas gravando o mesmo registro.** O script de hoje **não tem** a coluna que detecta isso | O gerador cria a coluna no SQL Server. No PostgreSQL, usa-se a que já vem com o banco |

## 3.5. As regras para a equipe

1. **Nenhum SQL fora da biblioteca.** Nenhum comando que só exista num banco.
2. **O dicionário manda.** Tabelas e classes são geradas dele. Ninguém cria coluna à mão.
3. **Oito operações prontas na biblioteca:** buscar o que vale numa data, trocar a vigência, gravar com auditoria, conferir referência genérica, numerar em sequência, gravar em lote, detectar conflito e controlar a transação.
4. **Os testes rodam nos três bancos**, SQL Server, PostgreSQL e Oracle. É o que prova que dá para trocar.
5. **A agenda das rotinas fica no ERP**, e não no SQL Server. O servidor que a Mlegate contratou não tem o SQL Agent.

## 3.6. As versões

| **Peça** | **Escolha** | **Por quê** |
|--------------------|----------------------|----------------------------------------|
| **.NET e Entity Framework** | **10** | É a versão de suporte longo. A 11 saiu em novembro, mas o suporte das duas [acaba no mesmo mês](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core), novembro de 2028 |
| **Atualização do banco** (D-8) | **DbUp** | [Licença livre](https://github.com/DbUp/DbUp), feito em .NET, e aceita os três bancos |

# 4. A prova: o que precisa dar certo na fatia 1

| **Teste** | **Passa se** |
|----------------------------------------|----------------------------------------|
| Script completo no **SQL Server**, em base de teste | Cria as 1.957 tabelas sem erro. **Nunca foi feito** |
| Trocar a vigência de um cadastro | Não deixa sobrepor, nem com duas pessoas ao mesmo tempo |
| Cadastrar, lançar, pagar e contabilizar um título | O débito bate com o crédito, e a auditoria mostra quem fez |
| Mesmos testes no PostgreSQL e no Oracle | O resultado é igual, sem mudar o código dos módulos |
| Tempo para ligar e para gravar | A equipe mede e define o limite aceitável |

**Se a prova falhar**, troca-se a peça do meio com 31 tabelas programadas, e não com mil.

# 5. O que não sei

- **Prazo.** São dois programadores, mas não sei a experiência deles. Só dou data depois de medir a prova.
- **Comparação de velocidade.** Não medi o Entity Framework contra o Dapper. A tabela 3.2 é avaliação minha.
- **Fontes:** as páginas da Microsoft foram lidas por programa. O teste das 449 classes é de um blog técnico, e não da Microsoft.

# 6. Perguntas

*Q388-1 a Q388-9 aprovadas em 29/12/2026, pela recomendação (D-N999). **Q388-10 respondida em parte:** são dois programadores (D-N1001). Falta saber se já conhecem C# e Entity Framework.*

| **Nº** | **Pergunta** | **Recomendação** |
|------------|----------------------------------------|------------------------------|
| **Q388-1** | **D-2:** criar todas as tabelas e programar por fatias? | **Sim** |
| **Q388-2** | O financeiro é a primeira fatia de uso? | **Sim** |
| **Q388-3** | A Mlegate usa primeiro, como piloto? | **Sim** |
| **Q388-4** | **D-12:** biblioteca própria com o Entity Framework por baixo, e SQL à mão só nos cálculos pesados? | **Sim** |
| **Q388-5** | .NET 10 e Entity Framework 10? | **Sim** |
| **Q388-6** | **D-8:** DbUp para atualizar o banco? | **Sim** |
| **Q388-7** | O gerador cria a coluna que detecta conflito de gravação? | **Sim** |
| **Q388-8** | A agenda das rotinas fica dentro do ERP? | **Sim** |
| **Q388-9** | Confirma o que o script já faz: D-3 (número sequencial), D-4 (competência como data), D-5 (casas decimais), D-9 e D-11 (tamanho e tipo do texto)? A D-7 (divisão de tabelas grandes) espera o volume real | **Sim** |
| **Q388-10** | Quantas pessoas vão programar, e já conhecem C# e Entity Framework? | **Só você sabe.** Se a equipe já domina o Dapper, eu revejo a Q388-4 |

# 7. Oracle e outros bancos

**Oracle entra nos testes desde a prova.** O gerador já faz o script dele. O [provedor](https://www.nuget.org/packages/Oracle.EntityFrameworkCore/) para o Entity Framework 10 existe, atende o Oracle 19c ou mais novo e foi atualizado em outubro de 2026.

**Tem outro banco bom? Sim, e ele já está no projeto: o PostgreSQL.** Não tem custo de licença e é o único em que o nosso script já rodou inteiro.

| **Banco** | **Aguenta o ERP?** | **Popularidade** ([dez/2026](https://db-engines.com/en/ranking/relational+dbms)) | **Recomendação** |
|----------------|--------------------------------------|----------|------------------------------|
| **SQL Server** | Sim | 3º | **O principal**, já decidido |
| **PostgreSQL** | Sim, já testado | 4º, empatado com o SQL Server | **Para o cliente que não quer pagar licença** |
| **Oracle** | Sim, com cuidados | 1º | **Para o cliente grande que já tem** |
| **MySQL e MariaDB** | As tabelas cabem, mas ele tem menos recursos de trava e de unicidade | 2º e 9º | Não. Dá trabalho e não traz nada que o PostgreSQL não tenha |
| **IBM Db2** | Sim | 7º | Só se um cliente exigir. O [provedor da IBM é pago](https://learn.microsoft.com/ef/core/providers) |
| **MongoDB** | **Não**, como banco principal. Guarda documentos, e não tabelas ligadas | Fora deste ranking, que é só de bancos relacionais | Não. O [provedor](https://www.mongodb.com/docs/entity-framework/current/limitations/) para o Entity Framework não aceita chave estrangeira, e o ERP tem 5.280 |

- **Pare em três.** Cada banco a mais repete todos os testes, em toda entrega, para sempre.
- **Oracle dá mais trabalho.** Ele trata texto vazio como nulo, guarda hora na data e não compara texto longo. O documento 389 lista as diferenças.
- **Mercado:** a [Senior](https://documentacao.senior.com.br/tecnologia/5.10.3/informacoes-tecnicas/plataformas-homologadas.htm), num manual encerrado em setembro de 2025, aceitava só SQL Server e Oracle. A página da TOTVS não abriu.
- **O que é avaliação minha:** a coluna «aguenta» e a recomendação. Só o PostgreSQL foi testado. No MySQL, conferi só que nenhuma tabela passa do tamanho máximo de linha.
