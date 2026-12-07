# Restauração do que foi apagado (rollback) e detalhe da transmissão independente — Documento 283

*Você aprovou as **Q282-1 a Q282-7** («seguir com as recomendações»), as **Q281-2 a Q281-5** (idem) e pediu para **detalhar a Q281-1**. E apontou uma falta: **«não achei nada de guardar o que foi apagado, para numa eventualidade ter que fazer um rollback»**. Você tem razão em parte: o documento 282 **guarda** a imagem do registro que foi apagado (seção 2.2), mas **não descreve a restauração**: guardar sem poder devolver não é rollback. Este documento fecha isso (partes 1 e 2) e detalha a Q281-1 com um exemplo (parte 3). **Nada foi aplicado ao dicionário.***


> **Situação (04/12/2026):** Alberto aprovou as **Q283-1 a Q283-4** («seguir com as recomendações»); entram no próximo «consolidar», junto com as Q282-1 a Q282-7. Nada aplicado.

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 69 (04/12/2026; documento 284; D-N770): as Q283-1 a Q283-4 entraram no dicionário (Fase 0, seção 43.4; as duas ações de permissão, o evento com `ID_Evento_Revertido` e `Versao_Dicionario`, os parâmetros de prazo e aprovação). Contagem medida: **1.307 entidades, 15.424 campos, 3.912 FK**, igual à prevista na seção 2.3.*

# 1. O que o 282 já tinha, e o que faltava

| **Já no 282** | **Faltava** |
|---|---|
| A exclusão grava, **antes de apagar**, uma linha por campo com o valor anterior (a imagem completa), na mesma transação. | **Devolver** o registro: o 282 não diz quem pode, com que regras, o que acontece com o que dependia dele, nem o que fazer se o dicionário mudou desde então. |
| `Sequencia_Registro` permite reconstruir o registro em qualquer ponto. | **Reverter uma alteração** (voltar ao valor da alteração 37, por exemplo) e **reverter uma operação inteira** (uma tela, um lote, uma importação que mexeu em 40 linhas). |
| O grafo grava as arestas e a aresta de desfazer. | Que a restauração **refaça** as arestas e **mostre o impacto** antes de executar. |

# 2. O desenho da restauração

## 2.1. Três operações, uma regra

| **Operação** | **O que faz** | **Exemplo** |
|---|---|---|
| **Restaurar registro apagado** | Recria o registro a partir da imagem da exclusão, **com o mesmo identificador**. | Alguém apagou uma filial por engano. |
| **Reverter alteração** | Devolve o registro ao estado de uma `Sequencia_Registro` anterior (só os campos que mudaram desde então). | O preço foi alterado 5 vezes; volta ao da alteração 2. |
| **Reverter operação** | Desfaz **tudo o que uma operação fez**, achada pelo `ID_Evento_Correlacao` (e, se o usuário quiser, também o que ela **provocou**, pela cadeia `ID_Evento_Causa`). | Uma importação de 300 linhas estava errada; desfaz as 300 e os lançamentos que ela gerou. |

**A regra que vale para as três: restaurar é um ato novo, nunca um apagamento da história.** O evento de exclusão **fica**; a restauração é **outro evento** (ações novas `restaurar_registro`, `reverter_alteracao` e `reverter_operacao`) com o campo novo **`ID_Evento_Revertido`**, que aponta para o evento desfeito. A trilha mostra: criou (1), alterou (2 a 5), **apagou (6), restaurou (7)**. É permitido **reverter a reversão**.

## 2.2. As regras

| **Regra** | **Efeito** |
|---|---|
| **R1. Mesmo identificador, nunca reaproveitado** | Um identificador apagado **nunca é dado a outro registro**. Sem isso, a restauração, o grafo e as referências antigas não fecham. |
| **R2. Passa pelas mesmas regras da criação** | A restauração **valida como se fosse um registro novo**: campos obrigatórios, referências, período fechado, regras do módulo e do Motor de Regras. Se uma regra recusa, a restauração **não acontece** e a tela diz qual regra e por quê. **Ninguém restaura para escapar de um bloqueio.** |
| **R3. Pai antes do filho** | Se o que foi apagado referenciava outro registro que **também foi apagado na mesma operação**, a restauração **recria os dois, na ordem das dependências** (a imagem da operação diz quais foram e em que ordem). Se o pai foi apagado **em outra operação**, a tela avisa e pede restaurar o pai primeiro. |
| **R4. Mostrar o impacto antes** | Toda restauração tem **simulação**: lista o que será recriado, o que será revertido, os conflitos e o que **depende** do registro (pelo grafo e pela cadeia `ID_Evento_Causa`). Só executa depois da confirmação. A simulação também é registrada (em `Mov_Auditoria_Consulta`, com o tipo novo `simulacao_restauracao`). |
| **R5. Os efeitos de fora não voltam sozinhos** | Se a exclusão **provocou** outros eventos (um estorno, um lançamento), a tela os **lista** e oferece **reverter com os efeitos**, que desfaz a cadeia. O que saiu do ERP **não volta**: **um envio a uma autoridade não é desfeito**; se o registro restaurado foi transmitido como excluído, o ERP **avisa** que cabe **nova transmissão** (retificação, pelo desenho da transmissão), sem fazê-la sozinho. |
| **R6. Permissão e motivo** | Ação `restaurar_registro` (e `reverter_alteracao`) em `Cad_Permissao`, **por módulo**; **motivo obrigatório**; aprovação da Régua quando o parâmetro `auditoria_restauracao_exige_aprovacao` marcar (por módulo ou entidade). `Acesso_Total` pode, **com a consulta e o ato registrados**. |
| **R7. Dado sensível** | Valor guardado cifrado **volta cifrado**; só quem tem `ver_dado_sensivel` vê o valor na simulação. |
| **R8. Dicionário que mudou** | O evento guarda a **versão do dicionário** em que foi gravado (campo novo `Versao_Dicionario`). Na restauração, o campo que **mudou de nome ou saiu** é mapeado pelo dicionário daquela versão; o que **não tem mais destino** aparece na simulação como «campo sem destino» e o usuário decide (descartar ou parar). |
| **R9. Prazo** | Só se restaura **enquanto a imagem existir**, isto é, dentro da guarda (seção 5 do 282). Parâmetro novo `auditoria_restauracao_prazo_dias` (valor inicial: **igual ao prazo de guarda**, provisório); passado o prazo, a imagem pode ser descartada pela regra de guarda e **a restauração deixa de ser possível**. Para o registro transmitido, a imagem **acompanha a guarda do arquivo**. |
| **R10. Grafo** | Restaurar um registro **grava de novo as arestas** dele (`criar`, pelo motor), apontando para o mesmo identificador. A aresta de `desfazer` da exclusão **fica** na história. |
| **R11. Restaurar não é o caminho normal** | O caminho normal de correção continua sendo **estorno e nova versão**; a exclusão física é exceção e deve ter `auditoria_exige_motivo`. A restauração é a **rede de segurança** para o que foi apagado. |

## 2.3. O que muda no dicionário, se aprovado (nada aplicado)

| **Onde** | **Mudança** |
|---|---|
| `Mov_Auditoria_Evento` | **+2 campos** (de 23 para **25**): `ID_Evento_Revertido` (referência a ele mesmo, opcional) e `Versao_Dicionario` (texto). **+1 FK.** |
| `tipo_acao_auditoria` (domínio provisório) | **+3 valores**: `restaurar_registro`, `reverter_alteracao`, `reverter_operacao`. |
| `Cad_Permissao.Acao` | **+2 valores**: `restaurar_registro` e `reverter_alteracao`. |
| `Mov_Auditoria_Consulta.Tipo_Consulta` | **+1 valor**: `simulacao_restauracao`. |
| Parâmetros com vigência (D-N752) | **+2**: `auditoria_restauracao_prazo_dias` e `auditoria_restauracao_exige_aprovacao`. Com os do 280, são **6** novos valores de `parametro_vigente`. |
| Entidades novas | **Nenhuma.** |

**Contagem se o 282 e este documento forem aplicados (minha, a conferir com o programa de auditoria):** **1.307 entidades, 15.424 campos, 3.912 FK, 284 mestres, 397 domínios, 1.591 tabelas físicas.**

## 2.4. Limites

- **O que a restauração não desfaz:** o que **saiu** do ERP (transmitido, pago no banco, enviado por e-mail). Ela avisa, não corrige fora.
- **Registro apagado antes de existir a trilha** (dado migrado) **não tem imagem**; não se restaura.
- **Volume:** a imagem de cada exclusão é uma linha por campo; fica dentro do volume já previsto no 282.
- **Dependem da decisão da Q282-2** (gatilhos no banco): uma exclusão feita **direto no banco, por fora do sistema**, só tem imagem se houver gatilho.

# 3. A Q281-1 detalhada: a transmissão independente, com um exemplo

**O que a Q281-1 perguntava:** se cada transmissão (eSocial, SPED, banco…) continuava só na entidade do módulo, ou ganhava um registro único. **Você aprovou a Q282-5**, que responde assim: **o módulo continua com o seu estado de trabalho; o motor grava, à parte, a prova de cada envio e de cada resposta.** O exemplo mostra o que fica em cada lugar.

**Exemplo: o evento S-1200 (remuneração) de um trabalhador, em junho.**

| **Passo** | **No módulo (Folha e RH)** | **Na transmissão independente** | **Na trilha e no grafo** |
|---|---|---|---|
| **1. Gera e envia** | `Mov_Esocial_Evento`: criado, `Status` «enviado», `Xml_Evento`, `Data_Hora_Envio`. | **Linha em `Mov_Transmissao_Registro`**: `Tipo_Envio` original, hash do XML **assinado** (exato), `ID_Assinatura`, certificado, ambiente, tentativa 1, `ID_Transmissao_Anterior` vazio. | Evento de auditoria «transmitir»; **arestas `transmite`**: da folha de junho e do vínculo para este envio. |
| **2. Recusa** (erro de esquema) | `Status` do evento vira «rejeitado»; ocorrência em `Mov_Esocial_Evento_Ocorrencia`. | **Linha em `Mov_Transmissao_Retorno`**: `Resultado` recusada, `Resultado_Local` como o eSocial disse, código e descrição; **linhas em `Mov_Transmissao_Ocorrencia`** (cada crítica). O envio do passo 1 **não muda**. | O tratamento da recusa é **evento da trilha**, com motivo. |
| **3. Corrige e reenvia** | Novo `Mov_Esocial_Evento` (ou o mesmo, conforme o módulo), `Status` «enviado». | **Nova linha em `Mov_Transmissao_Registro`**: `Tipo_Envio` nova_tentativa, **`ID_Transmissao_Anterior` = o envio do passo 1**, **novo hash**, tentativa 2. | Novas arestas `transmite`; aresta `retifica` entre os dois envios. |
| **4. Aceita** | `Status` «aceito», `Numero_Recibo`. | **Linha em `Mov_Transmissao_Retorno`**: `Resultado` aceita, `Numero_Recibo_Protocolo`. | Evento de auditoria «retorno recebido». |
| **5. Meses depois, retifica** | Novo evento com `ID_Evento_Retificado`. | **Nova linha em `Mov_Transmissao_Registro`**: `Tipo_Envio` retificação, `Numero_Recibo_Referenciado` = o recibo do passo 4, `ID_Motivo_Retificacao`, novo hash. | Aresta `retifica` até o envio aceito. |

**O que se ganha:** a pergunta «qual o hash do que foi enviado, de onde veio, o que a autoridade respondeu e o que retifiquei» **responde igual em qualquer família**, lendo `Mov_Transmissao_Registro` e `Mov_Transmissao_Retorno`, **mesmo que o evento do módulo seja apagado ou alterado**. **O que se paga:** uma cópia de prova (hash, recibo, resultado) por envio e por resposta, **gravada pelo motor** (não digitada) e **conferida** contra o módulo; se divergir, o ERP alerta.

**Para o SPED, os bancos e as demais famílias** a mecânica é a mesma: o catálogo `Cad_Transmissao_Familia` diz ao motor onde estão, no módulo, o hash, o recibo, o envio anterior e o resultado (no SPED: `Hash`, `Numero_Recibo`, `Hash_Escrituracao_Anterior`, `Status`; nos bancos: `Hash_Arquivo`, `Chave_Idempotencia`, `Status` da mensagem), e o mapa traduz o resultado de cada família para o resultado comum.

# 4. Perguntas para você

**Recomendação marcada em todas.**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q283-1 | **Restauração do que foi apagado.** As três operações (restaurar registro, reverter alteração, reverter operação) e as regras R1 a R11 da seção 2.2, com a restauração como **ato novo** que aponta para o evento desfeito? | **Sim.** |
| Q283-2 | **Prazo para restaurar.** Valor inicial **igual ao prazo de guarda** (a imagem existe enquanto a guarda existir), como parâmetro com vigência? | **Sim.** |
| Q283-3 | **Aprovação da Régua** para restaurar: parâmetro por módulo, valor inicial **exigir nos módulos fiscal, contábil e folha**, e dispensar nos demais? | **Sim**, e você ajusta por módulo depois. |
| Q283-4 | **Reverter com os efeitos** (a cadeia `ID_Evento_Causa`): a tela lista o que a exclusão provocou e oferece reverter junto, **mas nunca desfaz o que já saiu do ERP** (aviso de retificação)? | **Sim.** |

**Próximos números: D-N768, documento 284.**
