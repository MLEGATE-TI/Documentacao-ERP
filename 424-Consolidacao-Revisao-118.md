# Consolidação da Revisão 118 — Documento 424

*Mlegate · ERP · Dicionário de dados · 31/12/2026*

*Você escreveu «seguir com as orientações, consolidar e próximo passo» (D-N1061).*

# 1. Resumo

A **revisão 118** aplica o conteúdo de importação e a FCI (documento 423).

| Medida | Revisão 117 | Revisão 118 | Diferença |
|---|---|---|---|
| Entidades | 1.946 | **1.952** | +6 |
| Campos | 22.842 | **22.928** | +86 |
| Campos de referência (FK) | 5.853 | **5.874** | +21 |
| Entidades mestres | 299 | **299** | 0 |
| Domínios | 434 | **435** | +1 |
| Tabelas físicas | 2.245 | **2.251** | +6 |
| Avisos | 201 | **209** | +8 |

# 2. O que entrou

- **A conta do conteúdo de importação**, todo mês, com as notas que formaram cada média.
- **A ficha:** quando fazer uma nova, o arquivo da Fazenda e a leitura do retorno.
- **O número na nota**, na revenda e no lote.
- **Oito avisos.** A nota para outro Estado sem ficha pede justificativa.
- **Cinco parâmetros** e a regra de São Paulo e de Minas Gerais, esta provisória.

O módulo nasce **desligado**. Cada empresa que usa insumo importado liga o seu.

## As ligações de sempre

| **Onde** | **O que mudou** |
|----------------------------|------------------------------------------------------|
| **Estoque** | O lote guarda a origem e o número da ficha |
| **Painel da expedição** | Duas colunas novas: a **origem** e o aviso de **falta a ficha**. O que não vai para outro Estado não recebe o aviso |
| **Sugestão de compra** | Mostra o conteúdo que o produto terá com o fornecedor sugerido |

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.260 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Avisos no PostgreSQL | **982 de 982** casos: 136 dos novos e 846 dos antigos, refeitos |
| Painel, disponível, sugestão, prazo e rota | **132 de 132** casos à mão, e 250 empresas sorteadas, sem diferença |
| Ligações do rastreio no PostgreSQL | **1.906** rodam. As outras 29 são informadas pelo módulo |
| Falhas plantadas nos avisos e no painel | 74. Acrescentei casos para pegar as que escaparam na primeira rodada; as que restam não mudam o resultado |
| Classes em C# | 2.251, com 23.227 campos, compiladas e iguais ao banco |
| Cargas | 35.513 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

**Um defeito antigo apareceu.** No rastreio, a parte de uma parte não chegava ao documento de origem. Faltavam **20 ligações** de revisões anteriores. Foram corrigidas, e a carga do rastreio precisa ser **refeita inteira**.

# 4. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| Testar o arquivo no Validador da Fazenda, inclusive com CNPJ com letras | Equipe |
| Ligar cada unidade de medida à da FCI | Cada empresa |
| Transferência entre filiais fica fora da média de venda? (C426) | Contador |
| Outros Estados: a ficha antiga serve de novo? | Equipe |
| Rodar os scripts e as consultas no SQL Server e no Oracle | Equipe |

# 5. O pacote para a equipe

O **DDL-Revisao118.zip** substitui os anteriores. Entra `calculadora_importacao`. As colunas novas em tabelas antigas são todas opcionais. **Apagar a pasta `Gerado` antes de copiar.**

# 6. O que vem depois

1. **Qualidade** (F2): proposta no documento 425.
2. **Requisição de compra e viagens** (F3 e F4).
3. **Os 133 avisos** que ainda estão só em texto.

**Datas:**

- **31/12/2026:** opção de 2027 para a transferência entre Estados, e contagem do estoque para o crédito da CBS.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** a Dirbi de novembro.

*Mlegate · Alberto Beyeler · Dezembro de 2026*
