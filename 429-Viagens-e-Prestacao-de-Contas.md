# Viagens e Prestação de Contas — Documento 429

*Mlegate · ERP · 31/12/2026 · versão 1 (**proposta; nada aplicado até «consolidar»**). É a função F4 do documento 421. Decisão D-N1067.*

# 1. Resposta

O setor público já tem o adiantamento no ERP. **A empresa privada não tem.** Falta onde pedir a viagem, entregar o dinheiro, juntar as notas e acertar a diferença. Também falta controlar o **cartão da empresa** e a **caixinha**.

O desenho novo cobre os quatro e já separa o que paga imposto do que não paga.

# 2. Como funciona

1. **Pede** a viagem: motivo, datas, lugares e quanto deve custar.
2. **Aprova** outra pessoa, antes de ir.
3. **Recebe** adiantamento, leva o cartão da empresa ou paga do bolso.
4. **Presta contas** na volta, com a foto de cada nota.
5. **Acerta:** a empresa paga a diferença, ou a pessoa devolve.

**Exemplo inventado.** A pessoa levou R$ 1.500 de adiantamento. O limite de refeição é de R$ 100 por dia.

| **Gasto** | **Pago com** | **Valor, em reais** | **Aceito, em reais** |
|----------------------|----------------------|--------------|--------------|
| Hotel | Adiantamento | 900 | 900 |
| Refeições do dia | Adiantamento | 130 | 100 |
| Táxi | Bolso | 80 | 80 |
| Passagem | Cartão da empresa | 700 | 700 |
| Compra pessoal | Cartão da empresa | 60 | 0 |

**A pessoa devolve R$ 480:** os R$ 1.500, menos R$ 1.080 que foram aceitos e saíram do adiantamento ou do bolso, mais os R$ 60 da compra pessoal.

**Diária em vez de reembolso:** quem sai dia 1º às 8h e volta dia 4 às 18h tem três diárias cheias e uma sem pernoite.

# 3. O imposto da pessoa

| **O que ela recebe** | **INSS** | **Imposto de renda** |
|--------------------------------------------------|------------------|------------------------------|
| Reembolso com comprovante | Não | Não |
| Diária de **empregado**, em outro município | Não | Não, se for para comer e dormir |
| Diária de empregado, no **mesmo município** | Não | **Sim** |
| Quilômetro no carro do **empregado**, comprovado | Não | Não |
| Quilômetro no carro de **sócio ou diretor** | **Sim** | **Sim** |
| Qualquer valor **sem comprovação** | **Sim** | **Sim** |

O que for tributado vai para a folha sozinho.

A regra antiga, de tributar a diária acima de metade do salário, **acabou**. A Receita confirmou em junho de 2026 (Solução de Consulta Cosit 90). Mas ela avisa que valor exagerado pode perder a isenção, e pede prova: passagem e nota do hotel no nome da pessoa.

# 4. O imposto da empresa

- **Lucro real:** gasto sem comprovante não se deduz. Refeição de sócio e administrador também não, mesmo com nota (Lei 9.249/1995, art. 13).
- **CBS e IBS:** **hotel e restaurante não dão crédito.** Passagem dá, se a nota sair no nome da empresa. Carro alugado, combustível e pedágio ficam para o fiscal decidir.

# 5. Os controles

| **Risco** | **O que o ERP faz** |
|------------------------------|------------------------------------------------------|
| **A mesma nota duas vezes** | Não aceita a chave repetida. Avisa quando fornecedor, dia e valor são iguais |
| **Adiantamento esquecido** | Cobra depois do prazo. Novo adiantamento pede justificativa |
| **Cartão sem explicação** | Cada linha da fatura precisa de uma despesa. O ERP sugere o par pelo valor e pela data |
| **Caixinha** | Dinheiro mais notas somam sempre o fundo. Há contagem de surpresa |
| **Aprovar a si mesmo** | Não deixa |
| **Número do cartão** | Guarda só os quatro últimos |

# 6. As ligações de sempre

| **Onde** | **O que muda** |
|--------------------------|------------------------------------------------------|
| **Painel da expedição e rota** | O gasto do motorista entra no custo da entrega, para comparar com a transportadora |
| **Estoque** | Mercadoria comprada na viagem entra por nota, e não como despesa |
| **Sugestão de compra** | Não muda |
| **Orçamento** | A viagem aprovada reserva o valor. A prestação entra no lugar |
| **Folha** | Recebe o que é tributado e, se alguém aprovar, o que a pessoa não devolveu |
| **Cliente** | Despesa que ele paga entra na cobrança dele |

# 7. O que testei

- **As contas:** 20.000 sorteios conferidos por outro caminho, sem diferença.
- **Falhas plantadas:** 42, todas pegas.
- **O banco:** criei as tabelas numa cópia do PostgreSQL, com 4.316 conferências e nenhuma falha.
- **Falta:** os avisos e a ligação com a folha. Entram na consolidação.

**Tamanho:** 13 entidades, 158 campos e 53 referências. O dicionário iria a 1.988 entidades e 23.377 campos. São 20 regras (VD1 a VD20) e sete parâmetros. O módulo nasce **desligado**.

# 8. Leituras minhas, para você corrigir

- **Quilômetro de sócio e diretor:** a Solução de Consulta Cosit 146/2025, que li inteira, trata de diretor **eleito de conselho profissional**. Aplicar ao sócio e ao diretor de empresa é leitura minha.
- **Diária de sócio e diretor:** a consulta de 2026 não responde sobre o INSS. Fica para o contador.
- **Valor fixo por quilômetro:** a lei fala em despesa **comprovada**. O ERP guarda origem, destino, placa e quilômetros. Não achei norma que diga se isso basta sem a nota do combustível.
- **Crédito em hotel, restaurante e passagem:** li num site de contabilidade, que cita os artigos 276, 283 e 287 da LC 214. O texto da lei abriu **cortado** antes deles. Alguém precisa conferir.
- **Desconto na folha:** a CLT (art. 462) permite descontar adiantamento. Cito de memória, porque a página não abriu até ali.

# 9. Perguntas para você

| **Nº** | **Pergunta** | **Recomendação** |
|--------|------------------------------------------|------------------------------------------|
| Q429-1 | Aprova o desenho e as regras VD1 a VD20? | Sim |
| Q429-2 | O ERP aceita os dois jeitos, **diária e reembolso**, e cada empresa escolhe? | Sim |
| Q429-3 | Prazo de **5 dias** depois da volta para prestar contas? | Sim, como parâmetro |
| Q429-4 | Quem deve contas e pede novo adiantamento: **pede justificativa**, sem travar? | Sim, como parâmetro |
| Q429-5 | O que não foi devolvido pode ir para a **folha**, só com aprovação de uma pessoa? | Sim |
| Q429-6 | Sem comprovante, aceita algum valor miúdo? | Começa em **zero**, e cada empresa muda |
| Q429-7 | Quilômetro no carro de **sócio ou diretor**: tributa, até o contador responder? | Sim, é o lado seguro |
| Q429-8 | Mando duas perguntas ao contador: diária e quilômetro de sócio e diretor (C427), e o imposto da despesa cobrada do cliente (C428)? | Sim |
| Q429-9 | Incluo nove avisos: prestação atrasada, viagem sem aprovação, despesa repetida, fatura sem despesa, gasto acima do limite, caixinha com diferença, acerto não pago, diária sem prova da viagem e valor tributado que não foi à folha? | Sim, os nove |

# 10. Fontes

- [Solução de Consulta Cosit 90/2026](https://fenacon.org.br/wp-content/uploads/2026/06/SC-Cosit-no-90-2026.pdf), lida inteira: diárias
- [Solução de Consulta Cosit 87/2023](https://www.ibet.com.br/wp-content/uploads/2023/05/SC_Cosit_n_87-2023.pdf), lida inteira: reembolso com comprovação
- [Solução de Consulta Cosit 146/2025](https://www.reformatributaria.com/wp-content/uploads/2025/08/SC-Cosit-no-146-2025.pdf?mc_eid=UNIQID), lida inteira: veículo próprio
- [Lei 8.212/1991, art. 28, § 9º](https://www.planalto.gov.br/ccivil_03/leis/L8212compilado.htm); [Lei 9.249/1995, art. 13](https://www.planalto.gov.br/ccivil_03/leis/l9249.htm)
- [Conexes, crédito em hotel e passagem](https://conexescontabilidade.com.br/br/seo/hotel-e-passagem-no-cnpj-geram-credito-de-cbs/), site de contabilidade

*Mlegate · Alberto Beyeler · Dezembro de 2026*
