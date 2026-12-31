# Rota: Horário do Cliente e Restrição de Caminhão — Documento 418

*Mlegate · ERP · 30/12/2026 · versão 2 (**aplicada na revisão 116**; documento 419). Atende à Q415-14. Decisões D-N1053 e D-N1054.*

# 1. Resposta

A rota passa a olhar o relógio. O ERP só sugere uma parada quando **o cliente está recebendo** e **o caminhão pode estar ali**. Quem não cabe aparece à parte, com o motivo.

O cuidado começa antes da rota:

| **Onde** | **O que muda** |
|--------------------|------------------------------------------------------|
| **Venda** | Avisa se a data prometida cai num dia em que o cliente não recebe |
| **Painel da expedição** | O último dia para sair volta para o dia anterior em que ele recebe. Duas colunas novas: recebe no dia, e hora agendada |
| **Rota** | Escolhe a ordem pelo horário, atrasa a saída para não esperar na porta, e sugere a segunda viagem do dia |

**Estoque e sugestão de compra** não mudam. A rota só lê o que o painel já mostrou como pronto.

# 2. O horário do cliente

Cada endereço diz os dias e as horas em que recebe. Quem fecha para o almoço tem duas linhas no dia.

- **A descarga inteira** tem de caber no horário, e não só a chegada.
- **Feriado** da cidade, do Estado ou do país é dia sem recebimento, salvo se o cliente disser que recebe.
- **Hora marcada:** o cliente que exige agendamento só entra na rota com ela. Vale meia hora antes ou depois, por parâmetro.
- **Quem ninguém cadastrou** recebe a qualquer hora, e o painel mostra que falta cadastrar.
- **O endereço também diz** quanto demora a parada e o maior caminhão que encosta.

Exemplo inventado: a loja recebe às terças e quintas, e alguém prometeu para sexta, 15/01. O ERP avisa na venda. Se ninguém corrigir, a entrega sai para chegar na quinta, 14/01.

# 3. A cidade que proíbe

O cadastro é único e serve para qualquer cidade: a área, os dias, as horas, o tamanho atingido e os finais de placa.

**O que li de São Paulo**, no catálogo de leis da Prefeitura:

| **Regra** | **Quando** | **Quem é atingido** | **Quem escapa** |
|----------------|----------------------------|----------------|--------------------------------|
| **Zona de restrição** (Portaria SMT 137/2018, art. 1º) | Segunda a sexta, 5h às 21h. Sábado, 10h às 14h. Feriado, não | Caminhão | O VUC com autorização, o dia todo. Perecível com autorização, das 5h às 12h |
| **Rodízio** (Decreto 58.584/2018) | Segunda a sexta, 7h às 10h e 17h às 20h. Feriado, não | Dois finais de placa por dia | VUC e perecível, com autorização |

- **VUC** é o caminhão pequeno: até 7,20 m de comprimento e **2,50 m de largura**. A largura era 2,20 m e mudou em 2021 (Portaria 57). Vários sites ainda trazem a antiga.
- **A autorização vale até dois anos**, por veículo, e pode ser renovada nos últimos 30 dias. O ERP avisa.
- **Exemplo do rodízio:** segunda, finais 1 e 2; quinta, finais 7 e 8.

**A filial dentro da área** também conta: o caminhão não sai nem volta na hora proibida.

**Veículo sem peso, tamanho ou placa no cadastro** é tratado como atingido. Assim o ERP erra para o lado seguro.

# 4. Um dia de exemplo

Tudo inventado, em 14/01/2027, com um caminhão grande, uma van e uma área proibida em Pinheiros:

| **Viagem** | **Sai** | **Paradas** | **Volta** |
|--------------------|--------|------------------------------------------------|--------|
| **Van, 1ª** | 7h30 | Pinheiros, 8h00. O caminhão grande não pode entrar ali | 8h50 |
| **Caminhão** | 8h01 | São Miguel, 8h53. Itaquera, 9h30, com hora marcada para as 10h | 11h04 |
| **Van, 2ª** | 11h10 | Lapa, 11h40, que fecha ao meio-dia. Osasco, 13h00, que abre às 13h | 14h12 |

| **Ficou de fora** | **Motivo que a pessoa lê** |
|----------------------------|----------------------------------------|
| Mercado Sul | Falta agendar |
| Oficina Norte | Não recebe neste dia |
| Papelaria Sol, a do dia 21/01 | Fica para depois. Não há pressa |

- **A van fez duas viagens** porque faltava veículo. As duas juntas não passam de 8 horas.
- **Com o caminhão autorizado** em Pinheiros, a van não precisaria da segunda viagem, e a entrega do dia 21 sairia adiantada.
- **Só com o caminhão**, Pinheiros apareceria com «caminhão não entra».

# 5. O que muda no dicionário

| **Arquivo** | **Entra** |
|----------------|----------------------------------------------------------------|
| 01, Fase 0 | **Horário de recebimento** e **acesso ao endereço**, duas entidades. Cinco parâmetros |
| 05, Vendas | Hora agendada e senha, na entrega |
| 07, Expedição | **Restrição**, com **horário** e **contorno**, e **autorização do veículo**, quatro entidades. Hora de saída, viagem do dia e espera, na rota |
| 10, Fiscal | Comprimento, largura, altura e eixos do veículo |

**Contagem prevista:** 1.923 entidades, 22.541 campos, 5.742 referências, 2.222 tabelas e 185 avisos. Regras HR1 a HR10.

**5 avisos novos:**

| **Código** | **Onde** | **O que a pessoa lê** |
|----------|--------------------------------------|----------------------------------------|
| HR01 | Entrega futura de pedido confirmado, em endereço com horário cadastrado e sem horário naquele dia. | **Cliente não recebe neste dia.** A entrega foi marcada para um dia em que o cliente não recebe. Mude a data com ele. |
| HR02 | Entrega futura, em endereço que exige agendamento, sem hora marcada, perto do prazo do cliente. | **Falta agendar a entrega.** Este cliente só recebe com hora marcada, e ninguém marcou. Agende. |
| HR03 | Autorização de veículo perto de vencer, sem outra que continue. | **Autorização do veículo acabando.** A licença para rodar na área proibida está no fim. Peça a renovação antes de vencer. |
| HR04 | Parada de rota aceita com hora prevista fora do horário do endereço. | **Parada fora do horário do cliente.** A viagem aceita chega quando o cliente não recebe. Mude a ordem, a saída ou a data. |
| HR05 | Restrição vigente sem o contorno da área. | **Restrição de cidade sem a área.** A regra está cadastrada, mas o contorno não foi desenhado. A rota não enxerga essa proibição. |

# 6. Testes

| **Teste** | **Resultado** |
|----------------------------------------|----------------------------------------|
| Dicionário, PostgreSQL 16 | **4.219 conferências, 0 falha** |
| Consultas: casos feitos à mão | **94 de 94** |
| Consultas: empresas inventadas por sorteio | 600 empresas e 13.311 linhas, refeitas em Python: **0 diferença** |
| Rota: casos feitos à mão | **45 de 45** |
| Rota com horário e proibição, por sorteio | 14.000 dias e 14.261 viagens, refeitas por outro programa que anda no relógio: **0 diferença** |
| Rota sem horário, por sorteio | 9.000 dias, para ver se nada do que valia mudou: **0 diferença** |
| O conferente funciona? | Plantei 11 erros nas consultas e 29 na rota. **Os 40 foram pegos**, quatro só depois que acrescentei um caso ou mais sorteios |
| Avisos | **46 de 46** casos |
| SQL Server e Oracle | Escrita aprovada no analisador. **Não executados** |

# 7. Perguntas

| **Nº** | **Pergunta** | **Recomendo** |
|----------|----------------------------------------|----------------------------------------|
| Q418-1 | Se o cliente não recebe no dia prometido, a entrega **volta** para o dia anterior em que recebe? | **Aprovada em 30/12/2026.** Sim. Chegar antes é melhor que atrasar, e o aviso na venda deixa combinar outra data |
| Q418-2 | O mesmo caminhão pode fazer **duas viagens** no dia, até 8 horas somadas? | **Aprovada em 30/12/2026.** Sim. São parâmetros |
| Q418-3 | Veículo sem peso, tamanho ou placa fica **fora** da área proibida? | **Aprovada em 30/12/2026.** Sim, até alguém cadastrar |
| Q418-4 | Começo por **São Paulo**? Quais outras cidades vocês entregam com caminhão? | **Aprovada em 30/12/2026.** São Paulo primeiro. As outras, quando você disser |
| Q418-5 | Os 5 avisos? | **Aprovada em 30/12/2026.** Sim |

# 8. Limites

- **O caminho não é conferido.** O ERP sabe onde o caminhão para, e não por qual rua passa. Marginal, Bandeirantes e outras avenidas proibidas continuam com o motorista. Só um serviço de mapa com perfil de caminhão resolve.
- **Falta desenhar a área.** A portaria dá a zona em 57 trechos de rua, e o decreto dá o rodízio em 10 vias. A carga traz os horários, mas **não traz o contorno**. Até a equipe desenhar, o aviso HR05 fica aceso.
- **O peso de 3.500 kg** para dizer o que é caminhão vem de um site comercial. O decreto não fala em peso.
- **Portaria 137:** li o texto até o art. 33. O resto veio em resumo. A lista de exceções tem outras atividades, como mudança, concreto e valores.
- **Outras cidades:** não carreguei. No Rio, a página da Prefeitura cita uma suspensão de 2020, e não sei se os horários valem. Em Belo Horizonte, só achei matéria de imprensa, e as fontes não batem.
- **Jornada do motorista** (Lei 13.103/2015): não está na conta. O limite é o tamanho da viagem.
- **Acima de 9 paradas**, a ordem é aproximada, e pode deixar de achar uma viagem que caberia.
