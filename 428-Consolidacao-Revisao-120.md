# Consolidação da Revisão 120 — Documento 428

*Mlegate · ERP · Dicionário de dados · 31/12/2026*

*Você escreveu «seguir com as recomendações, consolidar, próximo» (D-N1066).*

# 1. Resumo

A **revisão 120** aplica a requisição de compra (documento 427).

| Medida | Revisão 119 | Revisão 120 | Diferença |
|---|---|---|---|
| Entidades | 1.970 | **1.975** | +5 |
| Campos | 23.141 | **23.219** | +78 |
| Campos de referência (FK) | 5.955 | **5.985** | +30 |
| Entidades mestres | 299 | **299** | 0 |
| Domínios | 436 | **436** | 0 |
| Tabelas físicas | 2.269 | **2.274** | +5 |
| Avisos | 221 | **230** | +9 |

# 2. O que entrou

- **A requisição**, com itens, motivo, data e centro de custo.
- **O atendimento de cada parte:** estoque, transferência, cotação ou pedido.
- **A política por faixa de valor.** Vieram três faixas, para cada empresa mudar.
- **A fila do comprador:** o que falta comprar, até quando, o que já existe na empresa e quantos pedidos iguais dá para juntar.
- **Nove avisos** e dez parâmetros.

O módulo nasce **desligado**.

## As ligações de sempre

| **Onde** | **O que mudou** |
|----------------------------|------------------------------------------------------|
| **Estoque** | O que chega para quem pediu fica reservado |
| **Painel da expedição** | A previsão da venda não usa a compra que já tem dono |
| **Sugestão de compra** | Desconta a requisição que repõe estoque. Não conta a que é de alguém |

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.297 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Avisos no PostgreSQL | **1.318 de 1.318** casos: 146 dos novos e 1.172 dos antigos, refeitos |
| Disponível, painel, sugestão, prazo, rota e fila | **261 de 261** casos à mão, e 250 empresas sorteadas, sem diferença |
| Ligações do rastreio no PostgreSQL | **1.945** rodam. As outras 29 são informadas pelo módulo |
| Falhas plantadas nos avisos e nas consultas | 99. Acrescentei casos para pegar as que escaparam na primeira rodada; no fim, 97 pegas, e as outras duas não mudam o resultado |
| Classes em C# | 2.274, com 23.518 campos, compiladas e iguais ao banco |
| Cargas | 36.681 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 4. Mudei em relação à proposta

- **Família do produto:** cada empresa dá o nome que quiser ao agrupamento. O parâmetro `requisicao_nivel_familia` diz qual deles vale, e vem com «Família».
- **Rastreio:** os textos da aprovação estavam ao contrário, como «vaga decide sobre aprovação». Corrigi.

# 5. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| **Trocar outra vez** as consultas de estoque, painel e sugestão, e recarregar o rastreio | Equipe |
| Conferir as três faixas da política e dizer quem compra o quê | Cada empresa |
| Rodar os scripts e as consultas no SQL Server e no Oracle | Equipe |

# 6. O pacote para a equipe

O **DDL-Revisao120.zip** substitui os anteriores. Entram `calculadora_requisicao` e a consulta `fila_comprador`. As colunas novas em tabelas antigas são todas opcionais. **Apagar a pasta `Gerado` antes de copiar.**

# 7. O que vem depois

1. **Viagens e prestação de contas** (F4): proposta no documento 429.
2. **Os 133 avisos** que ainda estão só em texto.
3. **F5 a F9**, quando houver cliente.

**Datas:**

- **31/12/2026:** opção de 2027 para a transferência entre Estados, e contagem do estoque para o crédito da CBS.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** a Dirbi de novembro.

*Mlegate · Alberto Beyeler · Dezembro de 2026*
