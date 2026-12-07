# Reconstrução do DDL — Documento 287

*Mlegate · ERP · Dicionário de dados · 04/12/2026*

*Você escolheu «Reconstruir o DDL» no próximo passo. O gerador de DDL e de T-SQL estava perdido desde a revisão 65; este documento diz o que foi reconstruído, como foi verificado e o que precisa da sua decisão. Nada foi alterado no dicionário.*

# 1. Resumo

O gerador foi **reconstruído do zero** (três programas pequenos em Python: leitura do dicionário, modelo físico e escrita por dialeto) e **gerou o DDL da revisão 71 inteira**, nos dois dialetos, nos mesmos oito arquivos de onda e no arquivo de comentários do documento 31. **Aplica as convenções da seção 4 do documento 31** e a mesma regra de divisão em ondas: **nenhuma chave estrangeira obrigatória aponta para uma onda posterior**.

| Verificação | Resultado |
|---|---|
| PostgreSQL 16, instância nova, arquivos em ordem | **0 erros**; 1.593 tabelas, 15.727 colunas, 4.210 chaves estrangeiras, 4.602 índices, 566 chaves únicas de identidade, 2.234 restrições CHECK, 13.276 comentários |
| Contagem contra o dicionário | **Bate exatamente**: 1.593 tabelas (1.308 entidades + 285 mestres); 4.210 chaves estrangeiras = 3.925 do dicionário + 285 que ligam cada versão à sua identidade; 15.727 colunas = 15.442 campos + 285 colunas de identidade repetidas na versão |
| Ondas | **Iguais à tabela do documento 31**: 261, 53, 53, 845, 132, 67, 181 e 1 tabelas físicas (193, 44, 46, 680, 130, 60, 154 e 1 entidades); **81 entidades** ficam em onda posterior à do seu módulo, como no documento |
| SQL Server (T-SQL) | **Não foi executado** (não há instância do SQL Server aqui). Os **23.681 comandos** passaram na verificação de sintaxe do T-SQL, e nenhuma chave única passa do limite de 1.700 bytes (a maior tem 1.200) |
| Nomes | O maior nome de tabela tem 57 caracteres e o de coluna 50: **nenhum precisou ser encurtado** (limite de 63 no PostgreSQL) |
| Repetição | Gerar de novo, de outra pasta, produz arquivos **idênticos** |

# 2. O que o gerador faz

- **Tipos** (documento 31, seção 4): identificador `bigint` com identidade; referência `bigint` com chave estrangeira; código `varchar(n)`; texto `varchar(n)` (PostgreSQL) ou `nvarchar(n)` (T-SQL, `nvarchar(max)` acima de 4.000); número `numeric` pelo nome do campo (percentual, alíquota e fator 15,8; quantidade e peso 19,6; valor, total, saldo e custo 19,4; número, dias e meses `int`; demais 19,6) ou pela precisão declarada; data, data/hora (`timestamptz` ou `datetimeoffset(3)`), hora, competência (data com CHECK de primeiro dia do mês); enumeração `varchar(80)` com CHECK quando os valores são bem formados (**1.661** campos com CHECK e **23** sem, por valor com acento ou texto livre); booleano.
- **Mestres** (285): duas tabelas, identidade (com `UNIQUE` sobre os campos «identidade») e versão (`UNIQUE (id, início)`, CHECK de fim maior ou igual ao início e índice por `id, início, fim`).
- **Chave primária composta** (20 entidades) e **compartilhada** (17, a chave é também referência da entidade-pai).
- **Chaves estrangeiras no fim** do arquivo da onda (`ALTER TABLE`), incluindo as de ondas anteriores que apontam para esta; as **93 opcionais para onda posterior** entram na onda de destino; **71 campos** são referências genéricas (par tipo mais identificador) e **ficam sem chave estrangeira**.
- **Índice em toda coluna de chave estrangeira**, e índice de vigência para as entidades com vigência sem versão.
- **Comentário de coluna** com a descrição do dicionário (até 250 caracteres): `COMMENT ON COLUMN` ou `sp_addextendedproperty`.
- **Não cria** gatilhos, visões, partições, permissões nem valores iniciais (as cargas continuam à parte).

# 3. Diferenças em relação ao documento 31 (revisão 65)

| Item | Revisão 65 (documento 31) | Revisão 71 (agora) |
|---|---|---|
| Tabelas | 1.566 | **1.593** |
| Chaves estrangeiras | 4.123 | **4.210** |
| Índices | 4.211 | **4.602** |
| Comentários | 12.851 | **13.276** |
| Comandos T-SQL | 22.752 | **23.681** |
| Campos de texto sem tamanho em chave única (D-9) | 8 | **13** |
| Maior tabela (colunas) | 50 | **134** (`Mov_Nota_Fiscal_Saida_Item`) |

Os números do documento 31 para chaves estrangeiras, índices e comentários vinham de revisões anteriores à auditoria universal e ao cofre; a diferença de **maior tabela** (50 para 134) é provavelmente **contagem diferente** do gerador antigo, que se perdeu; 134 colunas está longe do limite de 1.024 do SQL Server.

# 4. Leituras minhas, para você corrigir

- **Obrigatório quando o dicionário não diz «opcional».** Toda coluna sem a palavra «opcional» no tipo é `NOT NULL` (**9.272** colunas) e as demais podem ser vazias (**6.170**). Este é o ponto de maior efeito: se alguma coluna deveria aceitar vazio, a correção é no dicionário.
- **Unicidade só onde o dicionário marca «identidade»** (como no documento 31); não inventei outras. A vigência **não** entra na chave única de ninguém, salvo quando o dicionário a marca.
- **Booleano sem valor padrão**: o dicionário não diz o padrão; nenhum foi inventado.
- **Dois campos com tipo em branco** (`Cad_Feriado.Vale_Descanso_Trabalhista` e `Cad_Rh_Parametro_Dsr.Falta_Faz_Perder_Feriado_Da_Semana`) foram lidos como **booleano**. Eles precisam de tipo no dicionário.
- **Um campo `texto / referência`** (`Cad_Destinacao.Regra_Credito_Fiscal`) virou **texto**, sem chave estrangeira.
- **Chaves de entidade com chave composta não têm chave estrangeira apontando para elas**: nenhum caso aconteceu (0 alertas).
- **A ordem das ondas é a do documento 31** (por módulo e pelas dependências obrigatórias), calculada pelo gerador, e não lida de uma lista.

# 5. Alerta do gerador e pergunta para você

O gerador acusa **13 campos de texto sem tamanho em chave única**, que ele limitou a **200 caracteres** nos dois dialetos (decisão D-9), porque o SQL Server não indexa `nvarchar(max)`: `Cad_Imposto.Sigla`, `Cad_Dado_Sensivel.Entidade` e `.Campo`, `Cad_Parametro_Efeito_Obrigacao.Quando_Valor`, `Cad_Lmc_Bomba.Numero_Serie`, `Cad_Lgpd_Tratamento.Nome`, `Cad_Politica_Uso_Equipamento.Nome`, `Cad_Conta_Consolidada_Mapa.Codigo_Conta_Empresa` e os cinco das revisões 69 e 70: `Cad_Rastreio_Relacao` (`Entidade_Origem`, `Entidade_Derivada` e `Campo_Ligacao`), `Cad_Transmissao_Familia.Nome` e `Cad_Transmissao_Resultado_Mapa.Valor_Local`.

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| **Q287-1** | **Declarar `texto (200)` nesses 13 campos no dicionário**, para o dicionário e o DDL dizerem a mesma coisa (hoje só o gerador impõe o 200). Não muda nenhuma coluna do banco. | **Sim**, na próxima consolidação |

# 6. O que não entrou

- **A carga** dos catálogos (relações do grafo, famílias de transmissão, mapa de resultados) e as demais cargas continuam à parte.
- **A execução no SQL Server**: o T-SQL foi só verificado na sintaxe; vale rodar numa instância antes de adotar.
- **Teste de carga e desempenho**: o DDL cria a estrutura; não foi testado com dados.

# 7. Arquivos

Pacote **DDL-Revisao71.zip**: `postgresql` e `sqlserver` (oito arquivos de onda e `comentarios.sql` em cada), `ferramentas` (o gerador `gen.py`, `model.py`, `extract.py` e a auditoria `audit.py`) e um `LEIA-ME.txt`. Para gerar de novo depois de uma revisão: `python3 ferramentas/gen.py <pasta dos módulos> <saída>`.

**Próximos números: D-N776, documento 288.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
