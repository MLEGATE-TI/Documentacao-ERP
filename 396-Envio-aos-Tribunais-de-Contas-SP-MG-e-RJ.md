# Envio aos Tribunais de Contas de São Paulo, Minas Gerais e Rio de Janeiro — Documento 396

*Mlegate · ERP · 29/12/2026 · versão 2 (**aplicada na revisão 111**; documento 397). Completa o documento 395.*

# 1. Resposta

**O ERP passa a controlar todos os prazos de licitação e contrato nos três Estados. O arquivo de envio está pronto só em parte**, porque alguns leiautes não abriram para mim. A seção 6 diz quais e onde baixar.

| **Tribunal** | **Sistema** | **Prazos** | **Leiaute no ERP** |
|------------------------|----------------|----------------|----------------------------------------|
| **São Paulo** | Audesp | Prontos | Edital pronto, a conferir. Faltam licitação, ata, contrato e empenho |
| **Minas Gerais** | Sicom | Prontos | Falta tudo |
| **Rio de Janeiro** | Sigfis | Prontos | Edital, licitação e contrato são **digitados no site**. Das contas do mês, 5 de 37 arquivos |

**As duas capitais têm tribunal próprio.** A prefeitura de São Paulo e a do Rio não enviam ao tribunal do Estado (seção 5).

# 2. São Paulo: Audesp

Vale para valor estimado de **2.500 UFESP** ou mais. Obrigatório desde 03/11/2026 ([Comunicado SDG 50/2026](https://www.tce.sp.gov.br/legislacao/comunicado/nova-fase-iv-sistema-audesp)).

| **O que envia** | **Prazo em dias úteis** | **Exemplo** |
|------------------------------------|----------------|--------------------------------|
| Edital ou contratação direta | 5 | Publicado em 01/03/2027: até **08/03** |
| Licitação | 10 | Homologada em 05/04/2027: até **19/04** |
| Ata | 15 | Assinada em 12/04/2027: até **04/05** |
| Contrato, ou empenho que o substitui | 22 | Assinado em 19/04/2027: até **20/05** |

- **Valor mínimo:** 2.500 UFESP são **96.050,00** em 2026 e **100.175,00** em 2027. A UFESP de 2027 é 40,07, por [site secundário](https://www.sijur.com.br/ferramentas/ufesp/).
- **Empenho de contrato já enviado** vai em arquivo próprio. O comunicado não diz o prazo.
- **Contrato vindo de ata** vai sempre, qualquer que seja o valor.
- **Não vai:** licitação deserta, fracassada ou revogada no caminho.
- **O que ficou para trás:** acaba em **01/02/2027**.
- **Obra que já estava no sistema antigo** continua nele até acabar. Atualiza-se até **12/04/2027** e até **13/10/2027** ([calendário de 2027](https://www.tce.sp.gov.br/legislacao/comunicado/calendario-obrigacoes-sistema-audesp-para-2027)).
- **Órgão do Estado** que usa o Contratos.gov.br não envia pelo ERP.
- **Envio:** direto do ERP ao tribunal, com ambiente de teste. O retorno traz o erro e o campo.

# 3. Minas Gerais: Sicom

| **O que envia** | **Prazo** | **Exemplo** |
|----------------------------------------|----------------------------|--------------------------------|
| Edital e licitação | 5 dias úteis de **cada ato** | Homologada em 05/04/2027: até **12/04** |
| Acompanhamento mensal, balancete, folha e obras | Fim do mês seguinte | Março de 2027: até **30/04** |

- **Cada ato conta:** publicação, julgamento, homologação, dispensa, anulação, deserta ou fracassada e adesão a ata.
- **Não achei valor mínimo.** O ERP manda tudo.
- **Corrigir um mês:** só do dia 8 ao dia 17. Trocar o acompanhamento mensal **derruba os meses seguintes**, e o ERP lista o que vai de novo.
- **Fontes:** o [ofício do tribunal de 12/12/2025](https://sapl.manhumirim.mg.leg.br/docadm/texto_integral/2326) confirma os 5 dias. Os prazos do mês vêm da [agenda da Amvap](https://www.amvapmg.org.br/1/wp-content/uploads/2026/09/Agenda-10-2026-1.pdf), uma associação de municípios.

# 4. Rio de Janeiro: Sigfis

| **O que envia** | **Prazo** | **Como** | **Exemplo** |
|----------------------------|----------------------------|----------------|--------------------------------|
| Edital | 2 dias úteis da publicação | Digitado | Publicado em 01/03/2027: até **03/03** |
| Licitação, ata, dispensa e contrato | Último dia **útil** do mês seguinte | Digitado | Abril de 2027: até **31/05** |
| Empenho, liquidação, pagamento, balancete | Último dia **útil** do mês seguinte | Arquivo XML | Setembro de 2027: até **29/10** |

- **O que é digitado:** o ERP monta a folha na ordem da tela e guarda o protocolo.
- **O número do Sigfis volta para o ERP.** O empenho do mês precisa do número do contrato e da licitação. Sem eles, precisa do motivo.
- **14 remessas por ano:** abertura, doze meses e encerramento.
- **Corrigir um mês:** vai de novo tudo daquele mês **e dos seguintes**.
- **Fontes:** manuais de 2024 do tribunal, publicados por Macaé: [editais](https://macae.rj.gov.br/conteudo/arquivo/id/14114), [atos jurídicos](https://www.macae.rj.gov.br/midia/conteudo/arquivos/1735922053.pdf) e [arquivos do mês](https://macae.rj.gov.br/midia/conteudo/arquivos/1735845132.pdf). **Não consegui confirmar se há versão de 2025 ou 2026.**

# 5. As duas capitais

O ERP escolhe o tribunal pelo **ente**. Campinas usa o do Estado, e a prefeitura de São Paulo, o do município. O governo do Estado usa sempre o do Estado. Essa divisão está na Constituição (art. 31), que cito de memória.

| **Capital** | **O que achei** |
|------------------------|------------------------------------------------------------|
| **Rio** | [Quadro de 2019](https://www.tcmrio.tc.br/Noticias/13788/Remessa.obrigatoria.de.atos.documentos.TCMRJ.pdf): edital de concorrência em 3 dias úteis. Ata, contrato e convênio acima de 1.430.000,00, em 30 dias. O valor pode ter mudado |
| **São Paulo** | [Resolução 16/2022](https://legislacao.prefeitura.sp.gov.br/resolucao-tribunal-de-contas-do-municipio-tcm-16-de-25-de-maio-de-2022): emergência tem processo aberto em **1 dia útil**, com acesso ao tribunal. Não achei regra geral para edital e contrato |

# 6. O que preciso que você baixe

Estes arquivos são públicos, mas não abriram para mim. Pode anexar aqui ou salvar na pasta do projeto.

| **Estado** | **Onde** | **Quais** |
|----------------|--------------------------------|----------------------------------------|
| **SP** | [Documentação do Audesp](https://www.tce.sp.gov.br/audesp/documentacao), linha «Reformulação da Fase IV» | Os cinco arquivos zip, a planilha «Novo Modelo da Fase IV 2026 v05» e o manual do módulo Execução |
| **MG** | [Leiautes do Sicom](https://portalsicom1.tce.mg.gov.br/leiautes/) | Leiautes de **2027**: Edital e Licitação, Acompanhamento Mensal, Obras, Balancete e Cadastro Básico |
| **RJ** | [Portal do TCE-RJ](https://www.tcerj.tc.br/portalnovo/pagina/sigfis_2024) | Manuais mais novos do Sigfis e a Deliberação 312/2020 |

# 7. O que muda no ERP

- **Leiaute é dado, e não programa.** Uso o cadastro que já guarda o leiaute da ECF. Leiaute novo é carga nova.
- **5 tabelas novas:** cadastro do órgão no tribunal, origem de cada campo, tradução de códigos, número de cada ato e erros devolvidos.
- **Campos que faltavam:** informação complementar, endereço da disputa, bem do órgão à venda, incentivo produtivo, motivo do empenho sem licitação ou sem contrato e quem autorizou a anulação.
- **Código sem par trava o envio.** O item exclusivo para MEI, por exemplo, não está na lista do edital de São Paulo que li. O ERP não escolhe um código parecido.
- **PNCP e tribunal são envios separados**, com o mesmo dado. Ninguém digita de novo no ERP.

# 8. O que foi testado e o que falta

| **Teste** | **Resultado** |
|----------------------------------------|------------------------------------|
| Dicionário numa cópia, com o 395 | 1.794 entidades e 21.108 campos, sem erro de estrutura |
| Gravação no PostgreSQL | **3.958 certos, 0 com falha** |
| SQL Server e Oracle | Só a escrita: 0 erros. Não foram executados |
| Classes em C# | 2.088, iguais ao banco |
| Campos dos leiautes ligados ao ERP | 115 de 115 com origem no dicionário |

**Nenhum arquivo foi enviado a tribunal**, nem em ambiente de teste.

**Além de licitação e contrato, os três tribunais pedem contabilidade, folha e outros.** Em São Paulo, o balancete de janeiro de 2027 vence em **19/03/2027**. As datas de 2027 do balancete e da conciliação entraram na carga; as de agosto em diante eu li em resumo. Os leiautes ficam para a etapa seguinte (Q396-3).

**Não achei** a multa por atraso em texto que eu tenha lido.

# 9. Perguntas

*Respondidas em 29/12/2026 (D-N1015): ainda **não há órgão público definido** (Q396-1). As outras três, pela recomendação.*

| **Nº** | **Pergunta** | **Recomendação** |
|----------------|--------------------------------|--------------------------------|
| **Q396-1** | Quem são os clientes: prefeitura, câmara, autarquia ou governo do Estado? Alguma das duas capitais? | **Só você sabe.** Muda o tribunal e o que se envia |
| **Q396-2** | Os 2.500 UFESP contam pela UFESP do ano em que o edital saiu? | **Sim** (leitura minha; o comunicado não diz) |
| **Q396-3** | Desenhar em seguida o envio da contabilidade e da folha aos três tribunais? | **Sim.** Sem isso a prefeitura não fecha o mês com o tribunal |
| **Q396-4** | No Rio, o ERP monta a folha para digitar e guarda o protocolo? | **Sim** |
