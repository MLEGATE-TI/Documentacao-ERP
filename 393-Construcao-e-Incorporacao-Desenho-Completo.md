# Construção e Incorporação: Desenho Completo — Documento 393

*Mlegate · ERP · 29/12/2026 · versão 2 (**aplicada na revisão 110**; documento 394)*

*Você pediu: «tem um possível cliente e já quero deixar previsto, para não ter que revisar depois». Por isso desenhei de uma vez as quatro etapas do documento 392.*

# 1. Resposta

**O desenho está pronto e testado.** Atende construtora, incorporadora e loteadora. Fica num módulo novo, o **arquivo 23**, e só se instala em quem é do ramo.

| **Parte** | **O que o ERP passa a fazer** | **Tabelas** |
|----------------------|--------------------------------------------------|----------|
| **Orçamento** | Etapas, composições, preços do Sinapi ou próprios, BDI e versões | 9 |
| **Dia a dia da obra** | Orçado x gasto, medição, diário e equipamento | 7 |
| **Venda** | Do espelho de unidades até a chave, com distrato, retomada e venda da carteira | 18 |
| **Contabilidade** | Receita pelo avanço, garantia, financiamento da obra e afetação | 8 |
| **Sero, segurança e pós-obra** | INSS da obra, canteiro e consertos | 6 |
| **Total** | | **48** |

São 48 tabelas, e não as 35 que eu tinha estimado. No que já existe, entram **23 campos novos**. Tudo nasce **desligado**.

# 2. Defeitos corrigidos

1. **A obra não exige mais contrato.** Pode ser de cliente ou própria, e ganha empresa, código, nome, centro de custo e datas.
2. **A medição ganha preço, saldo e retenção de garantia.** A retenção vira um título à parte, pago na devolução. A nota sai pelo valor cheio.
3. **O contrato de venda aceita vários índices.** Por exemplo, INCC na obra e outro depois da chave.

# 3. Obra

- **Orçamento aprovado não muda.** Revisão é versão nova, com motivo.
- **Cada gasto cai na etapa certa:** pedido, nota, estoque, medição, horas e equipamento. O total fecha com a contabilidade.
- **BDI:** usei a fórmula do TCU, como publicada pelo [INSS](https://www.gov.br/inss/pt-br/acesso-a-informacao/licitacoes-e-contratos/licitacoes-superintendencia-regional-sul-regiao-sul-do-pais/pregao-eletronico/2021/AnexoIIIdoTRComposiodaTaxadeBDI.pdf) e pelo [TCE de Mato Grosso](https://www.tce.mt.gov.br/index.php/conteudo/download/download-do-anexo-da-resolucao-normativa-no-182017/77634). Na obra pública, imposto de renda e CSLL ficam fora.

**Exemplo da etapa «estrutura»:**

| | **Valor** |
|------------------------------|--------------|
| Já gasto | 280.000,00 |
| Contratado e ainda não entregue | 150.000,00 |
| Falta contratar | 100.000,00 |
| **Previsão final** | **530.000,00** |
| Orçado | 500.000,00 |
| **Vai estourar** | **30.000,00** |

# 4. Venda

O caminho é: **espelho, reserva, contrato, parcelas, repasse ao banco, vistoria e chave.**

- **Contrato:** só fica pronto com o quadro-resumo que a [Lei 4.591](https://www.planalto.gov.br/ccivil_03/leis/l4591compilado.htm) exige.
- **Parcelas:** ficam na carteira, corrigidas todo mês. Viram título quando a cobrança é emitida.
- **Distrato:** cinco regras prontas: com afetação, sem afetação, lote, acordo e devolução total.
- **Alienação fiduciária:** não segue o distrato. Vai a leilão, com os prazos da [Lei 9.514](https://www.planalto.gov.br/ccivil_03/leis/l9514.htm).
- **Venda da carteira** a banco ou fundo: se a empresa ficou com o risco, o dinheiro entra como dívida.

**Distrato de lote** ([Lei 6.766](https://www.planalto.gov.br/ccivil_03/leis/l6766.htm), art. 32-A). Contrato de 120.000,00, com 40.000,00 pagos:

| | **Valor** |
|------------------------------|--------------|
| Pago | 40.000,00 |
| Pena de 10% **do contrato** | -12.000,00 |
| Corretagem | -6.000,00 |
| **Devolve, em até 12 parcelas** | **22.000,00** |

No lote a pena é sobre o **contrato**. No apartamento, é sobre o que foi **pago**.

# 5. Contabilidade

A receita acompanha o avanço da obra, como mostrei no documento 392. A orientação do CPC para incorporadoras ([OCPC 01](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/OCPC_01_R1_Consolidado.pdf)) completou o desenho:

- **Garantia de cinco anos:** a provisão cresce **junto com a obra**, só pelas unidades vendidas. Exemplo: custo vendido de 1.440.000,00 x 2% = **28.800,00**.
- **Parcela sem juros até a chave:** entra pelo valor de hoje. 100.000,00 daqui a 24 meses, a 0,5% ao mês, entram como **88.718,57**.
- **Corretagem:** fica no ativo e vira despesa no ritmo da receita.
- **Estande e apartamento-modelo:** imobilizado, quando usados por 12 meses ou mais. Propaganda é despesa do mês.
- **Juros da obra:** a parte das unidades vendidas vai para o resultado.

**Quando o comprador pode não pagar**, depois de a receita já ter entrado. Receita de 200.000,00, custo de 120.000,00, 75.000,00 recebidos e pena de 25%:

| | **Valor** |
|------------------------------|--------------|
| Receita que volta | -200.000,00 |
| Custo que volta ao estoque | 120.000,00 |
| Pena que a empresa retém | 18.750,00 |
| **Efeito no resultado** | **-61.250,00** |
| **Provisão para devolver** | **56.250,00** |

- **Obra para cliente:** o que foi feito e não medido vira ativo. Prejuízo previsto entra inteiro e já.
- **Obra pública no lucro real:** o lucro da parte não recebida fica para depois.
- **Afetação:** conta separada, prestação de contas a cada três meses e bloqueio de gasto de outra obra.

# 6. Sero, segurança e pós-obra

- **Sero:** o ERP soma folha, empreiteiros, concreto e pré-moldado e prepara a conta. O envio é feito na Receita.
- **Segurança:** a obra não começa sem a comunicação prévia e o programa de riscos.
- **Pós-obra:** o chamado do cliente, a garantia de cada parte da unidade, o custo e a cobrança do empreiteiro.

# 7. O que foi testado

| **Teste** | **Resultado** |
|----------------------------------------|------------------------------|
| Dicionário numa cópia | 1.735 entidades e 20.350 campos, sem erro de estrutura |
| Gravação no PostgreSQL | **3.805 certos, 0 com falha** (96 novos) |
| Oracle | Só a escrita: 0 erros. Não foi executado |
| SQL Server | Gerado, não executado |
| Classes em C# | 2.029, iguais ao banco |
| Contas | 150 mil conferências certas |

# 8. O que li e o que falta

- **Direto no Planalto:** Leis 4.591, 6.766 e 9.514, e Decreto-Lei 1.598, nos artigos usados.
- **OCPC 01:** inteira, por programa. A Resolução CVM 131 a tornou obrigatória para companhias abertas. Um site diz que ela foi revogada, mas a portaria que ele cita a lista como **vigente**.
- **BDI:** não abri o acórdão do TCU. A conta do INSS fecha com a fórmula.
- **Ofício da CVM de 2018:** não achei revogação e **não confirmei** se vale. Empresa fechada pode usar, mas aí segue **todas** as normas da CVM ([Ibracon, CT 01/2019](https://ibracon.com.br/wp-content/uploads/2023/05/19-CT01.pdf), item 18).
- **Loteamento:** não achei norma contábil própria. Só artigos, que mandam seguir o avanço da obra.
- **Fruição de 0,5% no distrato:** a lei não escreve «ao mês». Usei ao mês (leitura minha).
- **Multa de 1% por atraso:** a lei não diz de quando se conta. Dois sites de advogados contam do fim da tolerância. Virou parâmetro do contrato.
- **Fora deste desenho:** licitação e contrato público, que é a próxima etapa, e projeto em 3D (BIM).

# 9. Perguntas

*Aprovadas em 29/12/2026, pela recomendação (D-N1007). O cliente é uma **incorporadora** (Q393-2). Falta saber se ela financia o comprador direto: virou a Q394-1.*

As perguntas Q392-3 a Q392-7 já estão no desenho, pela recomendação.

| **Nº** | **Pergunta** | **Recomendação** |
|------------|----------------------------------------|------------------------------|
| **Q393-1** | Confirma as Q392-3 a Q392-7 como desenhei? | **Sim** |
| **Q393-2** | O possível cliente é construtora, incorporadora ou loteadora? Ele financia o comprador direto? | **Só você sabe.** Decide o que programar primeiro |
| **Q393-3** | A multa por atraso conta do fim da tolerância, se o contrato não disser outra coisa? | **Sim** |
| **Q393-4** | O ERP bloqueia a venda antes do registro do memorial? | **Sim.** É proibido por lei |
| **Q393-5** | Medição sem a folha ou o inventário de riscos do empreiteiro: só avisar? | **Sim**, e quem libera escreve o motivo |
| **Q393-6** | A parcela só vira título quando a cobrança é emitida? | **Sim.** Evita refazer centenas de títulos todo mês |
| **Q393-7** | A programação começa só com o contrato do cliente assinado? | **Sim.** São dois programadores, e a venda depende do financeiro pronto |

**Para o contador** (já registradas no documento 188):

- **C417:** a incorporadora fechada segue o Ofício da CVM ou reconhece a receita só na chave?
- **C418:** a loteadora reconhece pelo avanço da infraestrutura ou na entrega do lote?
- **C419:** qual o percentual da provisão de garantia de cinco anos? A norma manda usar o histórico da empresa.
