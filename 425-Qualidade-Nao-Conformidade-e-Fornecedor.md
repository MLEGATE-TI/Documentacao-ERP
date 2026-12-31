# Qualidade: Não Conformidade, Ação Corretiva e Fornecedor — Documento 425

*Mlegate · ERP · 31/12/2026 · versão 2 (**aplicada na revisão 119**; documento 426). É a função F2 do documento 421. Decisões D-N1062 e D-N1064.*

# 1. Resposta

O ERP já tem a inspeção na compra e na saída, o laudo do lote, o reprocesso, a devolução e o recall. Mas a inspeção só diz **aprovado** ou **reprovado**. Depois disso ninguém registra o que foi feito, por que aconteceu e se voltou a acontecer.

O desenho novo junta tudo numa folha só, a **não conformidade**, venha o problema da compra, da fábrica, da devolução ou da garantia.

**Corrigiu um erro que já existia.** Se o mesmo produto, sem lote, era rejeitado duas vezes no mesmo local, a segunda rejeição **apagava a primeira**, e o ERP oferecia peça ruim como boa. Com 110 peças, 5 rejeitadas e depois 3, ele mostrava 107 disponíveis, em vez de 102. Por isso a não conformidade vale para todas as empresas.

# 2. Como funciona

1. **Inspeciona.** O plano diz quantas peças olhar. Até o resultado, a mercadoria não está disponível.
2. **Separa.** Reprovou, o ERP abre a não conformidade e tira a quantidade do disponível.
3. **Decide o destino** de cada parte.
4. **Trata a causa**, quando precisa.
5. **Confere** se resolveu, e só então fecha.

**Exemplo inventado.** Chegam 1.000 suportes, e 120 têm furo fora de medida.

| **Destino** | **Peças** | **Volta ao estoque?** |
|------------------------------|--------|----------------------------------------|
| Retrabalho | 70 | Só depois de conferidas de novo |
| Volta ao fornecedor | 30 | Não |
| Refugo | 20 | Não |

Há ainda a **segunda linha** e a **concessão**: uma licença para usar assim mesmo, com quem autorizou, prazo e quantidade. A concessão não vale para exigência de lei ou de segurança. O Código de Defesa do Consumidor proíbe vender produto fora das normas oficiais (art. 39, VIII).

# 3. Ação corretiva

São cinco etapas: conter, achar a causa, planejar, implantar e conferir. É o que as montadoras chamam de 8D.

A ISO 9001 não manda abrir ação para tudo, mas manda registrar a decisão. Por isso, quem fecha sem ação **escreve por quê**. Se o mesmo defeito volta três vezes em 180 dias, o ERP sugere abrir uma.

**Os prazos são de cada cliente.** Comparei três manuais de fornecedor:

| **Etapa** | **Randon (2021)** | **Cummins (2026)** | **Rudolph (2026)** |
|----------------------|----------------|--------------------|----------------|
| Conter | 24 horas | 24 horas | 48 horas |
| Causa | 7 dias | 48 horas | 10 dias |
| Implantar | 60 dias | 30 dias | 60 dias |
| Conferir se resolveu | 120 dias | Não achei | Não achei |

O ERP guarda um prazo da casa e, se preciso, um prazo para cada cliente ou fornecedor.

# 4. Nota do fornecedor

Uma nota por mês, sobre os últimos 12 meses. Só conta contra o fornecedor o que foi causa dele. **Exemplo:**

| **Critério** | **Peso** | **Resultado** | **Meta e limite** | **Pontos** |
|----------------------------|------|--------------------|--------------------|--------|
| Peças ruins | 40 | 18 em 12.000, ou 1.500 por milhão | 500 e 2.500 | 50 |
| Entrega no prazo | 30 | 92% | 98% e 80% | 66,7 |
| Quantidade certa | 20 | 99% | 99% e 90% | 100 |
| Resposta no prazo | 10 | Sem movimento | | Fora da conta |
| **Nota** | | | | **66,7: classe C** |

A classe muda a compra: livre, avisa, pede justificativa ou não é sugerido. **O ERP não proíbe comprar.** A pessoa compra, com justificativa.

# 5. Instrumentos de medição

Paquímetro, balança e termômetro têm calibração com validade. Se um deles é achado **errado**, o ERP lista tudo o que ele mediu desde a última calibração boa.

A balança usada para **vender** também passa por verificação periódica do Inmetro. O órgão da Bahia diz que ela vale um ano; não consegui confirmar esse prazo no texto federal. Se a balança não estiver aferida, quem pesa responde pelo erro (Código de Defesa do Consumidor, art. 19, § 2º).

# 6. As ligações de sempre

| **Onde** | **O que muda** |
|--------------------------|------------------------------------------------------|
| **Estoque** | Cada não conformidade conta à parte. O que espera inspeção sai do disponível |
| **Painel da expedição** | Mostra a entrega que espera inspeção e o motivo. Lote com problema aberto não é oferecido para separar |
| **Sugestão de compra** | O reprovado volta a ser necessidade. O ERP sugere o fornecedor da política; se ele está suspenso, passa ao homologado com a melhor nota |
| **Produção** | O retrabalho usa o reprocesso que já alimenta o Bloco K |
| **Venda** | Problema achado depois mostra quais clientes receberam o lote e, se há risco, sugere o recall |

# 7. O que testei

- **As contas:** amostra, destino, nota e instrumento, com 20.000 sorteios conferidos por outro caminho, sem diferença.
- **Falhas plantadas:** 39. Pegas 38; a outra não muda o resultado.
- **O banco:** criei as tabelas numa cópia do PostgreSQL, com 4.288 conferências e nenhuma falha.
- **Estoque e sugestão:** 16 casos novos e os 132 antigos, todos certos, com a correção da rejeição dupla.
- **Painel, fornecedor da sugestão e avisos:** testados na consolidação (documento 426, seção 3).

**Tamanho:** 18 entidades, 213 campos, 81 referências e um domínio. O dicionário foi a 1.970 entidades e 23.141 campos. São 21 regras (QL1 a QL21) e oito parâmetros.

# 8. Leituras minhas, para você corrigir

- **ISO 9001:2026:** não li a norma, que é paga. Usei resumos de consultorias. Só uma delas informa que a versão brasileira saiu em outubro de 2026, com prazo até setembro de 2029 para mudar.
- **Manuais de fornecedor:** li parte do texto e parte em resumo. Os prazos da tabela são para comparar, e não para copiar.
- **Tabela de amostragem** (NBR 5426): também é paga. O ERP traz o lugar, e cada empresa preenche a sua.
- **Pesos, metas e classes** do exemplo são escolha minha.
- **Fora desta proposta:** aprovação de peça nova pela montadora (PPAP) e controle estatístico do processo. Faço se houver cliente.

# 9. Perguntas para você

| **Nº** | **Pergunta** | **Recomendação** |
|--------|------------------------------------------|------------------------------------------|
| Q425-1 | Aprova o desenho e as regras QL1 a QL20? | **Aprovada em 31/12/2026.** Sim |
| Q425-2 | A não conformidade vale para **todas** as empresas, e o resto é ligado por quem quiser? | **Aprovada em 31/12/2026.** Sim, porque corrige o erro da seção 1 |
| Q425-3 | Prazos iniciais da casa: conter em 1 dia, causa em 10, plano em 15, implantar em 60 e conferir em 120? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q425-4 | Pesos da nota: 40, 30, 20 e 10, e classes A a partir de 90, B de 80 e C de 60? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q425-5 | Fornecedor da classe D: pede justificativa. Suspenso: não é sugerido. Nenhum é proibido? | **Aprovada em 31/12/2026.** Sim |
| Q425-6 | Medir com instrumento vencido: o ERP **pede justificativa**, sem travar? | **Aprovada em 31/12/2026.** Sim, como parâmetro |
| Q425-7 | O custo do retrabalho e do refugo causado pelo fornecedor vira **cobrança** dele, com aprovação de uma pessoa? | **Aprovada em 31/12/2026.** Sim, usando a cobrança que já existe na garantia |
| Q425-8 | Quem abriu a não conformidade crítica **não pode fechar**? | **Aprovada em 31/12/2026.** Sim, só na crítica |
| Q425-9 | Incluo dez avisos: mercadoria parada sem decisão, inspeção parada, etapa vencida, eficácia não conferida, defeito repetido, concessão vencida ou esgotada, instrumento vencendo, instrumento errado com medições suspeitas, compra de fornecedor suspenso e fornecedor que caiu de classe? | **Aprovada. Ficaram doze: dividi dois.** Sim, os dez |

# 10. Fontes

- ISO 9001: [docnix, sobre a versão de 2026](https://docnix.com.br/estrategia-processos-pessoas/iso-90012026-a-nova-revisao-da-norma-ja-tem-data-para-ser-publicada/); [saída não conforme, item 8.7](https://www.iso-9001-checklist.co.uk/8.7-control-of-nonconforming-process-outputs-products-and-services.htm); [não conformidade e ação corretiva](https://www.aplyon.com/post/iso-9001-2026-nonconformity-vs-corrective-action); [item 10.2](https://iso9001-2026.com/article/iso-9001-2026-corrective-action-clause-10-2)
- Manuais de fornecedor: [Randon, 2021](https://www.randoncorp.com/media/1957/manual-de-requisitos-para-fornecedores-8%C2%AA-edi%C3%A7%C3%A3o-2%C2%AA-revis%C3%A3o-cap%C3%ADtulos-_01042021_oficial.pdf); [Cummins, janeiro de 2026](https://supplier.cummins.com/sites/supplier-portal/files/SiteCollectionDocuments/Supplier%20Handbook/Supplier%20Handbook-Portuguese-January%202026_0.pdf); [Rudolph, 2026](https://rudolph.com.br/wp-content/uploads/2026/02/qm-002-rev33-pt-compactado.pdf)
- Balança: [Portaria Inmetro 157/2022](https://sibapem.com.br/wp-content/uploads/2023/01/Portaria-157-2022.pdf), lida em parte; [Portaria Inmetro 657/2025](https://www.normasbrasil.com.br/norma/portaria-657-2025_484841.html), lida inteira; [Ibametro](https://www.ba.gov.br/ibametro/node/23)
- [Código de Defesa do Consumidor](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), arts. 10, 18, 19 e 39

*Mlegate · Alberto Beyeler · Dezembro de 2026*
