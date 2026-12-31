# Consolidação da Revisão 116 — Documento 419

*Mlegate · ERP · Dicionário de dados · 30/12/2026*

*Você escreveu «seguir com as recomendações e consolidar» (D-N1054).*

# 1. Resumo

A **revisão 116** aplica o documento 418: o horário em que o cliente recebe, o agendamento e a restrição de caminhão entram na venda, no painel e na rota.

| Medida | Revisão 115 | Revisão 116 | Diferença |
|---|---|---|---|
| Entidades | 1.917 | **1.923** | +6 |
| Campos | 22.467 | **22.541** | +74 |
| Campos de referência (FK) | 5.734 | **5.742** | +8 |
| Entidades mestres | 298 | **299** | +1 |
| Domínios | 434 | **434** | 0 |
| Tabelas físicas | 2.215 | **2.222** | +7 |

# 2. O que entrou

- **Venda:** aviso quando a data prometida cai num dia em que o cliente não recebe. Hora agendada e senha.
- **Painel da expedição:** 34 colunas. O último dia para sair volta para o dia anterior em que o cliente recebe.
- **Rota:** horário do cliente, hora marcada, tamanho do caminhão, zona proibida, rodízio, autorização e segunda viagem do dia.
- **Avisos:** o catálogo vai de 180 para **185**.
- **São Paulo:** os horários da zona de restrição e do rodízio vêm na carga, como provisórios. **Falta o contorno das áreas.**

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.219 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Ligações do rastreio no PostgreSQL | **1.824** rodam. As outras 29 são informadas pelo módulo |
| Avisos no PostgreSQL | **724 de 724** casos: 46 dos novos e 678 dos antigos, refeitos |
| Disponível, painel, sugestão, prazo e rota | **94 de 94** casos à mão, e 660 empresas sorteadas, sem diferença |
| Rota | **45 de 45** casos à mão, e 23.000 dias sorteados, sem diferença |
| Classes em C# | 2.222, com 22.840 campos, compiladas e iguais ao banco |
| Cargas | 33.349 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 4. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| Desenhar o contorno da zona de restrição e do rodízio de São Paulo | Equipe |
| Localização de cada CEP, com o cadastro de endereços do IBGE | Equipe |
| Rodar os scripts e as consultas no SQL Server e no Oracle, anotando o tempo | Equipe |
| Horário de recebimento dos clientes | Cada empresa |
| Peso, tamanho, placa e autorização dos veículos | Cada empresa |
| Em que outras cidades vocês entregam com caminhão | Você, quando houver |

# 5. O pacote para a equipe

O **DDL-Revisao116.zip** substitui os anteriores. Duas pastas mudaram de nome, para não trocar a cada revisão: `carga_producao_expedicao` e `avisos_producao_expedicao`. **Apagar a pasta `Gerado` antes de copiar.**

# 6. O que vem depois

1. **Provisão de garantia de fábrica** (Q412-7), pela norma CPC 25.
2. **Os 133 avisos** que ainda estão só em texto, em três lotes.

**Datas:**

- **31/12/2026:** contar o estoque para o crédito da CBS, com o que está em lojas e facções.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** a Dirbi de novembro.
