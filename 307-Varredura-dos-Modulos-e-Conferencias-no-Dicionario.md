# Varredura dos Módulos e Conferências no Dicionário — Documento 307

*Mlegate · ERP · Dicionário de dados · 09/12/2026*

*Alberto respondeu «sim faça esta varredura» à oferta do documento 306: (1) procurar funções que não estejam no inventário dos motores e (2) conferir no dicionário as pendências da equipe que eram do tipo «conferir no DDL». Este documento traz o resultado. **Nada foi alterado no dicionário.***

# 1. Resumo

**Não achei nenhum motor novo.** Os 64 motores do inventário cobrem todos os módulos do escopo original (Documento Analítico e Visão Geral). Achei **seis funções menores, fora do inventário**, quase todas **já marcadas como «fora do escopo» por você** em revisões antigas (seção 3). A única que continua como ponto de atenção sem decisão é o **evento da admissão que gera o compromisso orçamentário da folha**.

**As conferências no dicionário mudaram o quadro da seção 3 do documento 38:** dos **15 itens** que eu tinha listado como «posso conferir», **sete já estavam resolvidos** (o 38 estava desatualizado), **dois estão em parte** e **seis seguem abertos** (seção 2). Os 15 foram marcados no 38.

**Limite:** conferi **por busca de nome de campo e de entidade e pela leitura das descrições**, não li cada entidade inteira. Como no documento 32, **«não achei» não prova que falta**; só os itens da coluna «Aberta» têm isso dito, e dizem o que procurei.

# 2. As conferências, item por item

| Item | Pergunta | Resultado | Onde achei |
|---|---|---|---|
| Q164-E2 | `xPag` e `xBand` existem em `Mov_Nota_Fiscal_Saida_Pagamento`? | **Resolvida.** Não existiam e foram criados na revisão 30 (`Descricao_Forma_Pagamento` e `Descricao_Bandeira`) | Arquivo 10, entidade da nota de saída (pagamento) |
| Q165-E1 | Campos de nota antecipada na entrada e de nota em papel na referenciada? | **Resolvida.** Existem: `Chave_Dfe_Pagamento_Antecipado` e `Numero_Item_Pagamento_Antecipado` no item de entrada; `Modelo_Papel`, `Cnpj_Emitente_Papel`, `Serie_Papel`, `Numero_Papel` e `Competencia_Apuracao_Papel` na referenciada | Arquivos 03 e 10 |
| Q176-E1 | A baixa por retorno bancário traz a instituição do repasse? | **Resolvida.** `Mov_Titulo_Baixa.ID_Participante_Instituicao_Pagamento` (revisão 32) | Arquivo 08 |
| Q176-E2 | A baixa por cartão ou marketplace chega com a credenciadora? | **Resolvida.** `Mov_Titulo_Baixa.ID_Transacao_Cartao` (revisão 34) liga à `Mov_Transacao_Cartao`, que tem `ID_Participante_Credenciadora` | Arquivos 08 e 10 |
| Q150-E5 | A conferência da transferência de crédito lê o saldo credor da conta do espelho? | **Resolvida.** `Valor_Saldo_Credor_Apuracao` é lido da conta `saldo_credor_periodo_seguinte` (domínio `conta_apuracao_cbs`) | Arquivos 01 e 10 |
| Q170-E5 | A nota de entrada com `gMonoRet` grava uma linha de complemento por item e tributo? | **Resolvida na estrutura.** `Mov_Apuracao_Tributo_Item_Complemento` tem `Tipo_Complemento` com `monofasia_padrao`, `monofasia_retencao` e `monofasia_retida_anteriormente`. **A leitura do XML é construção**, não dicionário | Arquivo 10 |
| Q176-E3 | A entrada por transferência vale na entrada física ou na saída da origem? | **Resolvida pela fonte** (FAQ da Receita, item 16.3.1.19: entrada física), leitura que o 38 já registrava | Documento 176 |
| Q170-E3 | A tabela da ANP (`Cad_Produto_Anp`) já está carregada com vigência? | **Em parte.** A **estrutura** tem vigência (`Cad_Produto_Anp_Versao`); a **carga está vazia** até a tabela da ANP chegar (documento 170, Q170-2) | Arquivo 01 |
| Q150-E6 | O crédito da agência de turismo deixa de fora o valor deduzido da base? | **Em parte.** `Mov_Agencia_Turismo_Repasse.Valor_Deduzido` existe (igual ao repassado quando conferido, zero quando diverge); **a regra do crédito não conferi** | Arquivo 10 |
| Q157-E3 | Há ligação entre `Mov_Credito` (pagar) e `Mov_Credito_Fiscal` para o crédito do adquirente na extinção do débito da antecipação? | **Aberta.** Procurei `ID_Credito_Origem` e outro campo de ligação: **não achei**. `Mov_Credito` só tem a referência genérica (`Origem_Tipo` e `ID_Origem`) e `Mov_Credito_Fiscal` tem origens próprias, sem apontar para o crédito a pagar. A proposta do 38 (`ID_Credito_Origem` em `Mov_Credito_Fiscal`) continua | Arquivos 08 e 10 |
| Q158-E3 | A inscrição Suframa do cliente está no cadastro e a nota leva o número em campo próprio? | **Aberta, metade resolvida.** A inscrição está no cadastro (`Cad_Participante_Inscricao`, `Tipo_Inscricao` = `suframa`) e a regra `Exige_Inscricao_Suframa_No_Documento` existe em `Cad_Zfm_Alc_Regra`. **Campo próprio na nota de saída: não achei** (só o número do processo no item) | Arquivos 01 e 10 |
| Q170-E4 | O exportador de combustíveis mantém o crédito (Decreto, art. 267, § 2º)? | **Aberta.** Procurei o artigo e «exportador» com combustível: **não achei regra** | Arquivo 10 |
| Q175-E2 | `Mov_Cte` aceita o BP-e (modelo 63), sem `COD_PART`, `SUB` e `IND_FRT`? | **Aberta, não conferi a fundo.** `Mov_Cte` tem 27 campos e não vi o modelo 63 tratado ali | Arquivo 10 |
| Q176-E4 | O Motor distingue produção sem ordem de ordem sem apontamento? | **Aberta.** Procurei os termos: **não achei** | Arquivos 06 e 10 |
| Q176-E5 | Cada conta contábil de banco corresponde a **uma só** conta bancária (para achar a filial do 1601)? | **Aberta.** `Cad_Conta_Bancaria` tem até **três** contas contábeis (corrente, poupança e aplicação), e **não achei a regra de unicidade** | Arquivo 09 |

**Resumo:** 7 resolvidas (Q164-E2, Q165-E1, Q176-E1, Q176-E2, Q150-E5, Q170-E5, Q176-E3), 2 em parte (Q170-E3, Q150-E6) e **6 abertas** (Q157-E3, Q158-E3, Q170-E4, Q175-E2, Q176-E4, Q176-E5).

**Para as seis abertas, o que decidir:** a Q157-E3 e a Q158-E3 viram **proposta de campo** (um campo opcional cada, que eu levaria para uma rodada de desenho com recomendação); a Q170-E4, a Q175-E2, a Q176-E4 e a Q176-E5 pedem **leitura da fonte ou do módulo** antes de dizer se falta algo. **Posso fazer isso numa rodada seguinte**; não fiz agora para não propor campo sem ler a fonte.

# 3. Varredura de funções fora do inventário

Procurei, nos 14 arquivos do dicionário e nos documentos do projeto (Visão Geral, Documento Analítico, documentos 31, 32 e 37), o que está descrito como **fora do escopo, adiado ou ponto de atenção**.

| Função | Situação | Decisão registrada |
|---|---|---|
| **Cadastro de motorista fixo por veículo** (`Cad_Motorista`) | Não existe; a nota de transporte guarda `Cpf_Motorista` | Fora, por decisão de escopo (arquivo 07, revisão 4) |
| **Critério de sugestão do rateio de frete** (por valor, peso ou quantidade) | Só a dimensão (pedido) está fixada, e a sugestão fica sobreponível | Fora, por decisão de escopo (arquivo 07, revisão 4) |
| **Portal do Fornecedor** | Não existe | Fora do escopo original; só «se vier a ser levantado» (arquivo 13) |
| **Estimativa de valor no acompanhamento do atendimento do Portal do Cliente** | Só aparece o valor depois da nota | Extensão futura de Produção (arquivo 13) |
| **Conferência da base acumulada de RH migrada** (IRRF, informe de rendimentos) | Sem tela de conciliação | Ponto de atenção para a migração real (arquivo 11); cabe no nº 61 |
| **Evento da admissão que gera o compromisso orçamentário da folha** | `Mov_Compromisso_Orcamentario.Origem_Tipo` é texto livre, então **cabe sem campo novo**, mas **a regra não está escrita** | **Ponto de atenção sem decisão** desde as primeiras revisões da Folha (arquivo 11); o Documento Analítico diz que a folha compromete os meses seguintes após a efetivação |

**O que já foi resolvido e podia parecer lacuna:** as lacunas do Bloco K do documento 37 (**desmontagem K210 e K215, reprocesso K260 e K265, correção K270 e K275, reclassificação K220**) **estão modeladas** (`Mov_Producao_Desmontagem`, `Mov_Producao_Correcao` e `Mov_Estoque_Reclassificacao`); o documento 37 descreve o estado antes dessas revisões.

**Sobre os motores:** as menções a «motor» nos arquivos (Motor de Regras, motor de folha, motor bancário, de mensagens, de pagamento de loja, de migração, de usuários e permissões, de régua de aprovação) **correspondem todas a motores já no inventário** (nºs 5, 55, 35, 62, 63, 61, 10 e 6). Não vi «motor» citado sem número correspondente.

# 4. Leituras minhas, para você corrigir

- **A varredura de motores é por leitura e busca**, não por inventário campo a campo. O nº 64 estava fora porque nasceu de um pedido seu depois do levantamento; outra função que **você sabe que falta e não aparece nos documentos** só você enxerga. Se lembrar de alguma, diga.
- **«Resolvida» na seção 2 vale para o dicionário**, não para a construção: ler o XML, calcular o crédito ou mostrar a tela continuam no fim do roteiro.
- **A Q176-E3** conto como resolvida porque o FAQ da Receita responde; a leitura era minha.

# 5. Perguntas para você

**Uma:** **a regra da admissão como origem do compromisso orçamentário** (seção 3, última linha). **Recomendação:** registrar a regra (a efetivação da contratação cria o compromisso dos meses seguintes pela folha prevista, `Origem_Tipo` = `admissao`, sem campo novo) numa rodada de desenho própria, porque o Documento Analítico já a pede. **Q307-1**.

**Próximos números: D-N853, documento 308.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
