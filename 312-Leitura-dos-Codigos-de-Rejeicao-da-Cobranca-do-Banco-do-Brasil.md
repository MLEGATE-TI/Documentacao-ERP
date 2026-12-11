# Leitura dos Códigos de Rejeição da Cobrança do Banco do Brasil — Documento 312

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Aprovado em 10/12/2026 («consolidar» de Alberto, D-N863; documento 314, revisão 80; documento 250, versão 54). Onde este documento diz «nada aplicado» ou «a escrever na versão 54», leia-se: as regras e as perguntas propostas aqui entraram no documento 250; o dicionário recebeu só os 7 campos descritos no documento 314 (e só o documento 313 os originou).*

*Alberto escreveu a lista de códigos «repassados pelo próprio Banco do Brasil»: 01 a 67, mais o 88 e o 99. Não veio manual nem arquivo, só o texto da mensagem. Este documento compara a lista com os códigos que já li do Santander (documento 310) e do Bradesco (documento 311) e diz o que muda no motor. **Nada foi alterado no dicionário nem no documento 250.** São leituras minhas; corrija-me.*

# 1. Resumo

**Os códigos 01 a 67 do Banco do Brasil são o padrão FEBRABAN dos motivos de rejeição** (campo C047-A: rejeições ligadas aos movimentos 02, 03, 26 e 30 do retorno em CNAB 240). Comparei um a um com o Santander e o Bradesco: **os 67 têm o mesmo sentido** nos três bancos; as diferenças são só de redação (por exemplo, o 32 é «valor do IOF» no BB e no Bradesco e «percentual do IOF» no Santander; o 35 é «abatimento a conceder não confere» no BB e «valor a conceder não confere» no Santander; o 41, o 49, o 53 e o 54 têm redação um pouco diferente no Bradesco).

**O que é do Banco do Brasil e não do padrão são dois códigos, e os dois têm outro sentido nos outros bancos:**

| Código | Banco do Brasil | Santander | Bradesco 240 |
|---|---|---|---|
| **88** | **Arquivo em duplicidade** | e-mail lido | e-mail lido (não tratado) |
| **99** | **Contrato inexistente** | não consta | rejeição da alteração do número do título (não tratado) |

**Conclusão para o desenho:** o mapa de ocorrências tem de ser **por banco** (e layout), nunca só pelo número. O 250 já diz isso para os comandos (a chave é `Codigo_Banco` mais `Codigo_Complementar_Banco`); esta lista é o exemplo concreto de que o mesmo número significa coisas diferentes em cada banco.

**O que não está na lista:** os motivos 68 a 86 (débito automático, e-mail e SMS) e 87 em diante. Não sei se o Banco do Brasil não os usa ou se a lista que lhe passaram é só um recorte; **«não está na lista» não é «não existe»**.

# 2. O que a lista traz (e o que falta para tratá-la como fonte)

- **Terminologia antiga:** a lista usa «cedente», «sacado», «sacador/avalista» e «título»; os manuais de 2024 e 2026 que li usam «beneficiário», «pagador» e «boleto». Leitura minha: a lista vem de uma versão **anterior** do padrão FEBRABAN. Não muda o sentido, mas mostra que **não é um manual vigente**.
- **Itens cortados:** o 25 termina em «posterior a data» (no padrão, «à data de entrada») e o 19 traz «XX dias», que no padrão é um prazo de cada banco. O 53 e o 54 falam em «sacador/avalista» no BB e em «beneficiário final» nos manuais novos.
- **Faltam três coisas para fechar:** (a) **qual layout** (CNAB 240 ou 400; a numeração é a do 240); (b) **com qual movimento** do retorno cada código vem e em que posição do registro (no 240 do padrão, o segmento T, posições 214 a 223, até cinco motivos; no BB não sei); (c) **o resto do domínio do BB**: movimentos de remessa, ocorrências de retorno, tarifas e códigos de liquidação e baixa.

# 3. O que muda no motor (leitura minha)

Todos os códigos 01 a 67 são rejeição de entrada ou de instrução: a ação do ERP é **`rejeitar`**, com o texto do motivo gravado em `Motivo_Rejeicao` (como no mapa da Caixa, 3.20.4 do 250). Quatro códigos pedem tratamento próprio, por causa do reenvio (R28, resposta incerta se consulta antes de reenviar):

| Código | O que é | Tratamento proposto |
|---|---|---|
| **09** nosso número duplicado e **63** entrada para título já cadastrado | O banco já tem o boleto | Se o ERP está **reenviando** depois de uma resposta incerta, **não é falha**: consultar o título e, se for o mesmo, tratar como `confirmar_registro`; se for outro boleto com o mesmo nosso número, `alertar` (nosso número repetido, regra de numeração) |
| **60** movimento para título não cadastrado | A instrução chegou antes do registro ou o boleto não existe | `rejeitar` e `alertar`: o ERP comandou instrução de um título que o banco não tem |
| **88 arquivo em duplicidade** | **Rejeita o arquivo inteiro** | Igual à regra da sequência do Bradesco (R96): **não reenviar com o mesmo número**, abrir alerta e a pessoa decide |
| **99 contrato inexistente** | Convênio ou contrato errado no cadastro do canal | **Bloquear o canal** (`alertar` o responsável) em vez de repetir o envio: o erro não some com nova tentativa |

# 4. O que isto fecha e o que continua aberto

| Pergunta | Efeito |
|---|---|
| **Q250-27 (i)**, «os manuais de CNAB … do BB» | **Continua aberta**: veio só a lista de rejeição (e sem layout). Mantém-se o pedido dos manuais de CNAB, de pagamento e de DDA. |
| Q250-27 (a), «a lista de erros» do guia do webhook | **Não é essa**: aquele é do webhook da API; este é do CNAB. |
| Mapa de ocorrências do Banco do Brasil (R107) | **Parcial**: só a tabela de rejeição. Os outros grupos (liquidação, baixa, protesto, tarifas) continuam sem fonte. |

# 5. Proposta para você decidir (nada foi aplicado)

**Q250-84 (nova, Banco do Brasil, CNAB).** (a) a lista veio de qual **manual**, **layout** (240 ou 400) e **data**; pode mandar o arquivo? (b) o BB tem os códigos 68 a 86 (débito automático e e-mail) ou só os 67 primeiros? (c) o **88** (arquivo em duplicidade) rejeita o arquivo inteiro e o BB aceita reenviar com o mesmo número depois? (d) o **99** (contrato inexistente) vem no arquivo inteiro ou só no título?

**Regra para o motor (R167, para a versão 54 do 250, junto com as R159 a R166):** a tradução do motivo de rejeição é **por banco, layout e versão**: o mesmo número (88, 99 e outros) tem sentidos diferentes entre Banco do Brasil, Santander e Bradesco. A rejeição de **arquivo** (BB 88, Bradesco por sequência) **bloqueia o reenvio com o mesmo número**; a rejeição de **contrato** (BB 99) **bloqueia o canal**.

**Efeito no dicionário:** nenhuma entidade nem campo novo; `Motivo_Rejeicao` e o mapa por banco já existem no 250.

# 6. Limites desta leitura

- A fonte é **a sua mensagem**, sem arquivo. Não conferi com o manual do banco; tratei a sua informação («repassados pelo próprio banco») como informação do banco, mas sem versão nem data.
- A comparação com Santander e Bradesco foi feita por texto, com normalização de «cedente» para «beneficiário» e de «sacado» para «pagador», por programa; os poucos que saíram com redação diferente (32, 41, 49, 53 e 54) li à mão e têm o mesmo sentido.
- Que o 88 e o 99 sejam «de arquivo» e «de contrato» é **leitura minha pelo nome**; o banco confirma.
