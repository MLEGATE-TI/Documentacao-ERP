# Consolidação da Revisão 61 — Documento 260

*Você escreveu **«consolidar»**. Apliquei ao dicionário **tudo o que você já tinha aprovado** e esperava a aplicação: o **desenho da folha processada fora do ERP do documento 259** (versão 2), em **3 entidades novas e 41 campos**, mais **4 campos novos e mudanças em quatro entidades que já existiam** (o lote do documento 252, as ocorrências do lote, o retorno do eSocial do INSS e do IRRF e o retorno do FGTS). Resultado: **1.282 entidades e 15.100 campos**. Ficou de fora, de propósito, o que depende da **Q259-7**, que você ainda não respondeu.*

Mlegate · Alberto Beyeler · Novembro de 2026

*Atualização (30/11/2026, depois da consolidação): você respondeu à **Q259-7** («segui com a recomendação»: o campo `ID_Lote_Contabil` e o valor `folha_externa` do lote contábil estão **aprovados** para o próximo «consolidar») e fez duas observações (contabilização **por verba** e **layout de importação configurável**). Elas estão no **documento 259, versão 4**, ainda como proposta. **Esta consolidação não muda**: 1.282 entidades e 15.100 campos. **Versão 5 do documento 259 (30/11/2026):** você respondeu a Q259-8 (a), a Q259-9 e a Q259-12; a proposta foi refeita (6 entidades e 61 campos; 1.288 / 15.164 / 3.844 se tudo entrar). Nada foi aplicado além desta revisão.*

# 1. Resumo

| **Medida** | **Revisão 60** | **Revisão 61** | **Diferença** |
|---|---|---|---|
| Entidades | 1.279 | **1.282** | +3 (todas em Folha & RH) |
| Campos | 15.055 | **15.100** | +45 (41 das três entidades novas e 4 campos novos nas entidades que já existiam; os valores novos de enumeração não contam como campo) |
| Campos de referência (FK) | 3.809 | **3.823** | +14 |
| Entidades mestres (com vigência) | 277 | 277 | 0 (nenhuma das três tem vigência) |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 |
| Tabelas físicas (DDL) | 1.556 | **1.559** | +3 (sem tabela de versão, porque nenhuma tem vigência) |
| Chaves estrangeiras (DDL) | 4.086 | **4.100** | +14 |
| Índices (DDL) | 4.178 | **4.192** | +14 |
| Comentários (DDL) | 12.750 | **12.791** | +41 |
| Comandos do T-SQL | 22.571 | **22.643** | +72 |
| Chaves opcionais que esperam a onda de destino | sem mudança | sem mudança | 0 (as 14 novas apontam para a mesma onda ou para ondas anteriores) |
| Alertas do gerador de DDL | 8 | 8 | 0 |
| Revisão dos módulos | Contas a Pagar/Receber 32, Folha & RH 32 | Contas a Pagar/Receber **33**, Folha & RH **33** (Tesouraria continua na 15 e a Fase 0 na 102) | |

O DDL foi executado em ordem, em PostgreSQL 16, sem erro (1.559 tabelas, 4.100 chaves estrangeiras, 12.791 comentários). O T-SQL foi só lido (contagem de comandos), não executado num SQL Server. A auditoria fechou com **0 achados em aberto**, sem acrescentar nenhuma entidade à lista de aceitos de propósito.

# 2. O que entrou

As três entidades ficaram no módulo **Folha & RH** (anexo, seção 33), na onda 6 do DDL, e **nenhuma tem vigência**.

| **Entidade** | **Campos** | **O que é** | **Decisões** |
|---|---|---|---|
| **`Mov_Esocial_Retorno_Trabalhador`** | 16 | O **retorno do eSocial por trabalhador**: um registro por **S-5001** (INSS do trabalhador) ou **S-5002** (IRRF do trabalhador), com o XML inteiro. Serve só à **conferência** do consolidado (soma dos trabalhadores contra o S-5011 e o S-5012, por código de receita) e **não gera título**. O retorno novo da mesma chave substitui o anterior sem apagá-lo | D-N707, D-N710; R3, R4, R5 |
| **`Mov_Esocial_Retorno_Trabalhador_Valor`** | 12 | Os **valores** do retorno por trabalhador, **uma linha por valor** (contribuição do segurado, de terceiros, base de contribuição e IRRF mensal): o eSocial acrescenta códigos sem aviso e a tabela não muda | D-N707; R3 |
| **`Mov_Rh_Folha_Externa_Pagamento`** | 13 | As **linhas do CSV de pagamentos** (líquido, pensão alimentícia, consignado e outro): favorecido, valor, data de pagamento (vira o vencimento) e a ligação ao **título** que a linha alimentou (`ID_Titulo`) | D-N707, D-N710; R6, R7 |
| **Total** | **41** | | |

| **Mudança em entidade que já existia** | **O que entrou** |
|---|---|
| **`Mov_Rh_Folha_Externa_Lote`** (14 para **16** campos) | **`Indicador_Apuracao`** e **`Ano_Referencia`** (corrigem a lacuna do **13º anual**, que o lote da revisão 60 não cobria); **`Competencia` passa a opcional** (exatamente um entre `Competencia` e `Ano_Referencia`); `Formato_Arquivo` ganha **cinco valores** (`xml_s5001`, `xml_s5002`, `xml_s5011`, `xml_s5012` e `csv_pagamentos`); `Situacao` ganha **`retorno_gravado`**; a descrição de `ID_Titulo` passa a dizer que **só o lote de FGTS tem um título único** |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia`** | `Codigo_Ocorrencia` ganha **cinco valores**: `favorecido_nao_encontrado`, `natureza_invalida`, `tipo_folha_invalido`, `data_pagamento_invalida` e `coluna_ausente` |
| **`Mov_Esocial_Retorno`** (22 para **23** campos) | **`ID_Lote_Folha_Externa`**: de qual lote o S-5011 ou o S-5012 veio; **é o marcador do modo externo** (sem provisão e sem reversão) |
| **`Mov_Esocial_Retorno_Fgts`** (23 para **24** campos) | **`Ano_Referencia`**; **`Periodo_Apuracao` passa a opcional** (o S-5003 e o S-5013 anuais trazem o ano, não a competência) |
| **`Mov_Titulo.Natureza_Titulo_Folha`** (módulo 08, só a descrição) | Passa a valer também para `Origem_Tipo` = `folha_externa` (o FGTS e os pagamentos da folha externa têm natureza) |

# 3. O que não entrou

- **O lançamento contábil na entrada do contas a pagar** (R14 e R15 do documento 259): você respondeu à Q259-6 de outro jeito que o recomendado, e a minha **leitura** (o lançamento nasce na confirmação da importação, exceção ao princípio do documento 08) espera a sua confirmação na **Q259-7**. Por isso **não** apliquei o campo `ID_Lote_Contabil` no lote (de 16 para 17 campos), o valor `folha_externa` em `Mov_Lote_Lancamento.Origem_Tipo` nem nenhuma mudança nos documentos 08 e 10 sobre o lançamento de entrada. **Se você aprovar, entra num próximo «consolidar» (15.101 campos e 3.824 referências).**
- **As contas do lançamento de entrada** (**C376**): só **proposta** no documento 259, **não** escrita no documento 188. A **C375** (FGTS) também continua só proposta no documento 252.
- **Todo o resto do documento 254:** as 37 perguntas abertas por banco continuam fora do dicionário, e a **carga do mapa de ocorrências da Caixa não foi feita** (depende da Q250-76 d).

# 4. A Carga

**Não há Carga61.** Os dois valores novos do domínio `tipo_evento_esocial` (**S-5001** e **S-5002**) são **cadastro do usuário** (o domínio é aberto: a Receita publica o evento e a Mlegate só cadastra o valor, nunca uma tabela nova), como foram o S-5003 e o S-5013. As três tabelas entram vazias.

# 5. Leituras minhas e limites do que apliquei

- **Módulo das entidades:** o documento 259 não dizia em qual módulo cada entidade ficava. Pus as **três em Folha & RH**, ao lado do `Mov_Esocial_Retorno` e do lote da folha externa. Se preferir o pagamento em Contas a Pagar/Receber, é só mover.
- **Chaves de negócio não são restrição de tabela.** A chave do retorno por trabalhador (empresa, tipo de evento, CPF, indicador e período, um vigente por chave), o hash do lote e a exclusividade entre `Competencia` e `Ano_Referencia` são **regras de validação do ERP**, como nos demais cadastros; o banco de dados não as impõe.
- **A soma do consolidado contra os trabalhadores** (R3) é leitura minha pelos nomes das tags; **confirmo no primeiro XML real**. Enquanto isso o ERP mostra as duas somas e marca a diferença.
- **O CSV de pagamentos é leiaute proposto por mim** (não há leiaute oficial): muda se a planilha real da folha externa mostrar outra forma (Q259-3).
- **T-SQL:** só lido, não executado; a primeira execução num SQL Server é da equipe (documento 31, seção 4).

# 6. O que fica aberto

- **Você:** a **Q259-8 (b, c)**, a **Q259-11 (b, c, d)** e a **Q259-13** e a **Q259-14** (documento 259, versão 6: verbas, pendência de classificação, layout configurável com separador, de-para e dimensões), as 37 perguntas do envio bancário, por banco, no documento 254 (inclusive a Q250-76 a, c, d, a Q250-56 b e c e a Q250-75) e os demais itens do documento 38.
- **Contador:** a **C374** (FGTS Digital: vencimento do dia 20 e multa de 40% da rescisão), no documento 188, e as propostas **C375** e **C376**, que ainda não foram escritas.
- **Meu lado:** nada pendente de desenho; falta só o que depende das suas respostas.

Próximos números: D-N712, contador C375 (proposta no documento 252) e C376 (proposta no documento 259), documento 259 (R16 e Q259-8), R159 (do documento 250), Q250-79, Q252-12, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.57.
