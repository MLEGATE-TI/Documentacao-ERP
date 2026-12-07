# Consolidação da Revisão 66 — Documento 269

*Você escreveu **«consolidar»**. Apliquei ao dicionário o desenho dos **documentos 267 (versão 6)** e **268 (versão 2)** (D-N731 a D-N735, D-N739, D-N736 e D-N737), com as suas respostas **Q267-1 a Q267-7** e **Q268-1 a Q268-8**: o **XML do S-1005** (tabela de estabelecimentos do eSocial) e o **XML do S-1070** (tabela de processos administrativos e judiciais) entram **pelo lote da folha externa**, com as mesmas regras do S-1010 e do S-1020 (revisões 64 e 65). O S-1005 **cadastra os dados do eSocial da filial** e o S-1070 **cadastra o processo, o juízo inicial e as suspensões**. **O dicionário passa de 15.168 para 15.169 campos** (+1, `Cad_Cno_Obra.Observacoes`); continua com **1.289 entidades e 3.846 referências**. Entraram **11 valores de enumeração**, **2 valores de cadastro em domínios abertos** (sem Carga) e as descrições. **Dois avisos meus:** o **DDL e a auditoria automática não foram regerados nesta revisão** (a ferramenta que os gerava se perdeu numa troca de ambiente; seção 4), e **o campo `Obrigatoriedade_Pcd`, o `ID_Regime_Ponto` e outros três campos do estabelecimento do eSocial passam a opcionais**.*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

| **Medida** | **Revisão 65** | **Revisão 66** | **Diferença** |
|---|---|---|---|
| Entidades | 1.289 | **1.289** | 0 |
| Campos | 15.168 | **15.169** | **+1** (`Cad_Cno_Obra.Observacoes`) |
| Campos de referência (FK) | 3.846 | **3.846** | 0 |
| Entidades mestres (com vigência) | 277 | 277 | 0 |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 (**2 valores de cadastro novos**, sem Carga) |
| Valores de enumeração | | | **+11** (2 no lote, 8 nas ocorrências, 1 em `Cad_Processo.Formato_Numero`) |
| Campos que passam a opcionais | | | **5** (em `Cad_Rh_Estabelecimento_Esocial`) |
| Tabelas físicas, chaves estrangeiras, índices, comentários, T-SQL | 1.566 / 4.123 / 4.211 / 12.851 / 22.752 | **não regerados** | esperado: tabelas, chaves e índices iguais; comentários 12.852 (+1) |
| Revisão dos módulos | Fase 0 104, Folha & RH 37, Contabilidade & Fiscal 73, Jurídico 8 | Fase 0 **104** (não foi tocada), Folha & RH **38**, Contabilidade & Fiscal **74**, Jurídico **9** | |

**O DDL (PostgreSQL 16) e a auditoria automática NÃO foram executados nesta revisão** (seção 4). Os números de tabelas, chaves, índices e comentários da coluna «Revisão 66» **não foram medidos**: a coluna mostra o que se espera por construção.

# 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote.Formato_Arquivo`** | Valores **`xml_s1005`** (evento `evtTabEstab`) e **`xml_s1070`** (evento `evtTabProcesso`): um evento por arquivo, o **envio de lote** ou uma pasta compactada; mesmas regras do `xml_s1010`; **um tipo de evento por lote**; leiaute 2.x barrado; **não gera título, lançamento nem retorno** | D-N732, D-N737; Q267-1, Q268-1 |
| **`Mov_Rh_Folha_Externa_Lote`** (descrições) | `Indicador_Apuracao` (`sem_apuracao`), `Situacao` (`cadastro_aplicado`) e `Quantidade_Registros` valem também para os lotes do S-1005 e do S-1070 | D-N732, D-N737 |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia.Codigo_Ocorrencia`** | **8 valores:** `estabelecimento_divergente`, `cnae_desconhecido`, `inscricao_nao_suportada`, `obra_nao_cadastrada` (S-1005); `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido`, `municipio_desconhecido` (S-1070). `estabelecimento_nao_encontrado` (revisão 60) e `versao_mesmo_inicio` (revisão 64) valem também para os dois eventos | D-N733 a D-N737; Q267-2 a Q267-4, Q268-2, Q268-5 |
| **`Cad_Rh_Estabelecimento_Esocial`** | **Cinco campos passam a opcionais:** `Aliquota_Rat`, `Fap`, `ID_Regime_Ponto`, `Obrigatoriedade_Aprendiz` e `Obrigatoriedade_Pcd` (o S-1.3 não os traz, ou só traz RAT e FAP quando diferem do oficial); a inclusão cria com eles vazios e **avisa o RH**, a alteração **copia**. Descrições de `ID_Filial`, `Tipo_Inscricao_Esocial` (CAEPF barrado) e `ID_Cno_Obra` (só vínculo; o S-1005 nunca cria a obra) | D-N733, D-N734; Q267-2 a Q267-4, Q267-6 |
| **`Cad_Cno_Obra`** | **Campo novo `Observacoes`** (texto, opcional): os outros endereços da obra. **Alvará fora por ora** | D-N739; Q267-7 |
| **`Cad_Processo`** | Valor **`contestacao_fap`** em `Formato_Numero` (processo FAP de exercício anterior a 2019, 16 dígitos); **`fgts`** como valor de cadastro de `area_processo`; valores de criação fixos, processo existente só comparado, `fimValid` fecha só a suspensão (descrições) | D-N737; Q268-2 a Q268-4, Q268-6, Q268-7 |
| **`Mov_Processo_Suspensao`** | **`14`** (contestação administrativa do FAP) como valor de cadastro de `codigo_suspensao_esocial`; a **lista por tipo do eSocial** (que difere da da Reinf) conferida só na importação; descrições de `Codigo_Suspensao`, `Data_Decisao`, `Deposito_Integral`, `ID_Deposito_Garantia`, `Abrangencia` e `Situacao_Eficacia` | D-N737; Q268-5, Q268-6 |
| **`Mov_Processo_Juizo`** | Descrição de `Identificador_Vara`: o S-1070 cria **só o primeiro juízo** e **nunca muda** o de processo que existe | D-N737; Q268-8 |

# 3. O que não entrou

- **Nenhuma entidade nova e nenhuma Carga.** Os dois valores de domínio (`fgts` e `14`) são **valores de cadastro no domínio aberto**, como os do `tipo_evento_esocial` na revisão 61.
- **O alvará de construção** em `Cad_Cno_Obra` (Q267-7: só as «Observações»).
- **A alocação temporária de colaborador numa obra e o projeto prestado a uma obra** (Q267-5): **documento próprio, o 271** (o 270 é a proposta do S-1000), a abrir quando você pedir (decidido: depois desta consolidação, sem bloquear o S-1005).
- **CAEPF** no S-1005 (barrado), **depósito e partes do processo** (continuam do Jurídico) e **as ligações do processo com o S-1005, o S-1010 e o S-1020** (hoje só avisos; acréscimo posterior, se você pedir).
- **O S-1000 (empregador):** próxima proposta da fila aprovada (Q265-6). **O S-1030 (cargo)** não existe no S-1.3.
- **As regras de validação não são restrição de tabela:** a comparação do processo existente, a recusa do lote misto e do leiaute antigo, as conferências do leiaute do S-1070, o aviso do depósito e a exclusão que só avisa são **regras do ERP** (documentos 267, RE1 a RE6, e 268, RP1 a RP8); o banco de dados não as impõe.

# 4. Leituras minhas e limites

- **DDL e auditoria não regerados.** Os scripts e o modelo que geravam o DDL (PostgreSQL 16), o T-SQL e a auditoria de 0 achados se perderam numa troca de ambiente do assistente. **Fiz só uma conferência manual dos textos:** cada valor novo aparece no campo e na nota da revisão, e os cinco campos trazem «opcional» na coluna de tipo. **O resultado «0 achados em aberto» da revisão 65 não está confirmado para a revisão 66.** Antes da próxima revisão vale **reconstruir o gerador e regerar o DDL** (esperado: 1.566 tabelas, 4.123 chaves, 4.211 índices e 12.852 comentários); a mudança de obrigatoriedade dos cinco campos vira coluna sem `NOT NULL`.
- **Não testei a importação** do S-1005 nem a do S-1070: **não há amostra do S-1.x** (as suas do S-1005 são do leiaute 2.2.2, que o ERP barra, e do S-1070 não há nenhuma). **O mapeamento do S-1070 vem só do esquema.**
- **Valores de criação e o fim da validade do processo** (polo, abrangência, eficácia; `fimValid` não encerra o processo) são **leitura minha**, aprovada por você, mas **não conferida** com o Jurídico nem com o contador.
- **A lista de `indSusp` por tipo** vem do texto do esquema (não do XSD) e **não conferi** se a Reinf mudou no S-1.x. **Não li** o manual do S-1005 nem o do S-1070.
- **Os domínios de `area_processo` e `codigo_suspensao_esocial`:** as listas completas de valores moram na Carga (que não está nos Markdown); **conferi só as descrições**.
- **O Word** destes documentos passou a ser gerado por outra ferramenta (pandoc): o texto é o mesmo, o estilo pode diferir um pouco dos anteriores.

# 5. O que fica aberto

- **Você:** os três detalhes da **Q250-47 (b)**, a **amostra da folha** (Q259-8 b), as **37 perguntas** do envio bancário (documento 254) e os demais itens do documento 38; **amostras do S-1.x** do S-1005, S-1010, S-1020 e S-1070 (não bloqueiam). **Os documentos 267 e 268 não têm pergunta aberta.**
- **Contador:** a **C374** (item a) e a **C376**, no documento 188; a **C375** (FGTS) é só proposta.
- **Meu lado, se você pedir:** o **documento 271** (alocação temporária de colaborador e projeto em obra), o **S-1000** (empregador; **proposta feita em 04/12/2026, documento 270**) e **reconstruir o gerador do DDL e da auditoria**.

Próximos números: D-N741, contador C375 (proposta no documento 252) e C377, documento 270 (proposta do S-1000) e 271 (alocação em obra, a abrir), documento 267 (RE7 e Q267-8), documento 268 (RP9 e Q268-9), documento 265 (RL7 e Q265-7), documento 263 (RS9 e Q263-11), documento 259 (R28 e Q259-17), documento 252 (R22 e Q252-13), R159 (do documento 250), Q250-79, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.56.
