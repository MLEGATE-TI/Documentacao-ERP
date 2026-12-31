# Consolidação da Revisão 119 — Documento 426

*Mlegate · ERP · Dicionário de dados · 31/12/2026*

*Você escreveu «seguir com as recomendações, consolidar e próximo» (D-N1064).*

# 1. Resumo

A **revisão 119** aplica a qualidade (documento 425) e corrige um erro do estoque.

| Medida | Revisão 118 | Revisão 119 | Diferença |
|---|---|---|---|
| Entidades | 1.952 | **1.970** | +18 |
| Campos | 22.928 | **23.141** | +213 |
| Campos de referência (FK) | 5.874 | **5.955** | +81 |
| Entidades mestres | 299 | **299** | 0 |
| Domínios | 435 | **436** | +1 |
| Tabelas físicas | 2.251 | **2.269** | +18 |
| Avisos | 209 | **221** | +12 |

# 2. O que entrou

**Vale para todas as empresas:** a **não conformidade**, com o destino de cada parte da quantidade.

**Nasce desligado**, no módulo `qualidade`:

- plano de inspeção, com amostra por tamanho de lote;
- ação corretiva em cinco etapas, com prazo por cliente ou fornecedor;
- nota, classe e homologação do fornecedor;
- instrumentos e calibração.

Vieram prontos, para cada empresa mudar: os pesos da nota, as quatro classes, os cinco prazos e oito parâmetros.

## As ligações de sempre

| **Onde** | **O que mudou** |
|----------------------------|------------------------------------------------------|
| **Estoque** | Cada não conformidade conta à parte. O que espera inspeção sai do disponível |
| **Painel da expedição** | Coluna nova, **qualidade**: lote com problema, inspeção pendente ou reprovada |
| **Sugestão de compra** | O reprovado vira falta. O ERP diz **de quem comprar** e por quê: o da política, ou o homologado com a melhor nota |

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.288 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Avisos no PostgreSQL | **1.172 de 1.172** casos: 190 dos novos e 982 dos antigos, refeitos |
| Disponível, painel, sugestão, prazo e rota | **193 de 193** casos à mão, e 250 empresas sorteadas, sem diferença |
| Ligações do rastreio no PostgreSQL | **1.932** rodam. As outras 29 são informadas pelo módulo |
| Falhas plantadas nos avisos e nas consultas | 113. Acrescentei casos para pegar as que escaparam na primeira rodada; no fim, **todas pegas** |
| Classes em C# | 2.269, com 23.440 campos, compiladas e iguais ao banco |
| Cargas | 36.216 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 4. Mudei em relação à proposta

- **Doze avisos, e não dez.** O instrumento errado atinge inspeção ou laudo, e a compra de fornecedor suspenso é diferente da compra de não homologado.
- **A sugestão diz o fornecedor.** Antes ela só dizia a quantidade.
- **A cobrança do fornecedor** usa o reembolso que já existia na garantia.

# 5. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| **Trocar todas as consultas** de estoque, painel e sugestão. As antigas mostram disponível a mais | Equipe |
| Cadastrar defeitos, planos de amostragem e instrumentos | Cada empresa |
| Confirmar no texto federal o prazo da verificação das balanças | Equipe |
| Rodar os scripts e as consultas no SQL Server e no Oracle | Equipe |

# 6. O pacote para a equipe

O **DDL-Revisao119.zip** substitui os anteriores. Entra `calculadora_qualidade`. As colunas novas em tabelas antigas são todas opcionais. **Apagar a pasta `Gerado` antes de copiar.**

# 7. O que vem depois

1. **Requisição de compra** (F3): proposta no documento 427.
2. **Viagens e prestação de contas** (F4).
3. **Os 133 avisos** que ainda estão só em texto.

**Datas:**

- **31/12/2026:** opção de 2027 para a transferência entre Estados, e contagem do estoque para o crédito da CBS.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** a Dirbi de novembro.

*Mlegate · Alberto Beyeler · Dezembro de 2026*
