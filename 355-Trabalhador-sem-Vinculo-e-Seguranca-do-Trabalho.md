# Trabalhador sem Vínculo e Segurança do Trabalho no eSocial — Documento 355

*Mlegate · ERP · Dicionário de dados · 28/12/2026 · versão 4 (**aplicada na revisão 96**; documento 357)*

*Versão 3: você aprovou as Q355-7 a 9. Todo aviso de segurança do trabalho passa a pedir **confirmação** (regra PR13), e a empresa pode mudar a escala de riscos (PR14) (D-N951).*

*Versão 2: você aprovou as Q355-1 a 4 e mandou incluir já o resultado do toxicológico (Q355-5) e o inventário de riscos (Q355-6). Eles estão nas seções 3.5 e 5 (D-N948).*

*São as partes 3 e 4 do desenho dos eventos do trabalhador, que começou no documento 336 (Q344-9; D-N947).*

# 1. Resumo

Comparei os **343 campos** de sete eventos com o dicionário, um a um, pelo leiaute oficial (S-1.3), e li o texto deles no manual do eSocial. **201 já têm de onde sair, e 142 faltam.**

| Evento | Campos | Já têm origem | Faltam |
|------------------------|------|------|------|
| **S-2300**, início sem vínculo | 110 | 77 | 33 |
| **S-2306**, alteração sem vínculo | 41 | 24 | 17 |
| **S-2399**, término sem vínculo | 55 | 54 | 1 |
| **S-2210**, acidente de trabalho (CAT) | 55 | 15 | 40 |
| **S-2220**, exame ocupacional (ASO) | 25 | 10 | 15 |
| **S-2221**, exame toxicológico | 15 | 9 | 6 |
| **S-2240**, riscos do trabalho | 42 | 12 | 30 |

- **Sem vínculo:** faltam o estágio e o vínculo de origem de quem veio de outro empregador.
- **Segurança do trabalho:** o ERP só tinha um texto livre na ficha do colaborador. Falta quase tudo.
- **Um erro no dicionário:** o código do risco apontava para a lista de eventos, e não para a tabela de agentes nocivos.
- **O que proponho:** 31 tabelas e 325 campos. Dez tabelas são da versão 2: o resultado do toxicológico e o inventário de riscos. Uma é da versão 3: os avisos com confirmação. Não há pergunta aberta.

**Nada muda nestes eventos em janeiro:** os esquemas oficiais de 14/12/2026 e de 18/01/2027 são iguais.

# 2. Trabalhador sem vínculo

## 2.1. Quem vai ao eSocial

| Quem | Vai no S-2300? |
|------------------------------|--------------------|
| Estagiário, **mesmo sem bolsa** | Sempre |
| Diretor não empregado, com ou sem FGTS | Sempre |
| Cooperado, avulso, médico residente, conselheiro tutelar | Sempre |
| Trabalhador cedido, informado por quem o recebe | Sempre |
| Sócio, membro de conselho, dirigente sindical, associado eleito | **Só se a empresa o paga** |
| Autônomo comum | **Opcional**. A remuneração vai no S-1200 |

Cada categoria vira uma linha de cadastro, com vigência: o evento, os grupos que ela pede e se a segurança do trabalho se aplica.

## 2.2. Estágio

O ERP guarda o que o eSocial pede e **avisa** o que a [Lei 11.788](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11788.htm) manda. O descumprimento pode virar vínculo de emprego (arts. 3º, § 2º, e 15).

| Regra | Artigo |
|------------------------------------------|--------|
| Até **2 anos** na mesma empresa, salvo pessoa com deficiência | 11 |
| Até 6 horas por dia e 30 por semana (superior, técnico e médio). Até 4 e 20 na educação especial e no fundamental de jovens e adultos | 10 |
| Seguro contra acidentes pessoais | 9º, IV |
| Até **10 estagiários** por supervisor | 9º, III |
| Relatório a cada 6 meses e termo de realização na saída | 9º, V e VII |
| Recesso de 30 dias por ano, remunerado se há bolsa | 13 |
| Bolsa e auxílio-transporte obrigatórios no estágio não obrigatório | 12 |
| Limite por estabelecimento: 1, 2, 5 ou 20% dos empregados. **Não vale** para nível superior e médio profissional | 17 |

**Trocar de escola** por vontade do estagiário não é alteração: encerra-se o estágio e abre-se outro.

## 2.3. Prazos

| Evento | Prazo |
|------------------|------------------------------|
| S-2300 e S-2306 | Dia 15 do mês seguinte; em dia não útil, passa para o próximo |
| S-2399 | O mesmo. **Diretor com FGTS: 10 dias**, e em dia não útil antecipa |

# 3. Segurança do trabalho

## 3.1. O que o ERP passa a guardar

| Assunto | O que entra |
|---------------|--------------------------------------|
| **Acidente (CAT)** | Os dados do acidente, do local, da lesão e do atestado. Uma CAT por fato; a reabertura e o óbito se ligam à primeira |
| **Exame ocupacional (ASO)** | O atestado e os exames que constam dele, com a grade do médico (PCMSO) por cargo ou por risco |
| **Exame toxicológico** | Só dos motoristas profissionais |
| **Riscos (S-2240)** | Os laudos, a medição de cada risco, as proteções e a condição de cada pessoa por período |
| **EPI** | O equipamento, o certificado (CA) e a ficha de entrega, ligada à saída do estoque |
| **Profissionais e programas** | Médico, engenheiro e técnico; PGR, PCMSO, LTCAT e ergonomia, com a data da próxima revisão |

## 3.2. Prazos

| Evento | Prazo |
|--------------|----------------------------------|
| **CAT** | **1º dia útil seguinte** ao acidente. Morte: **de imediato** ([Lei 8.213](https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm), art. 22) |
| **ASO** | Dia 15 do mês seguinte ao do ASO; no admissional, ao da admissão |
| **Toxicológico** | Dia 15 do mês seguinte ao do exame |
| **Riscos** | Dia 15 do mês seguinte ao da admissão ou da mudança |

## 3.3. As regras

| Nº | Regra |
|---|---------------------------------------|
| **SG1** | Toda CAT é aberta, **mesmo sem afastamento**. Com afastamento, o ERP exige também o S-2230 |
| **SG2** | Exame sem ASO não vai sozinho ao eSocial |
| **SG3** | O **resultado do exame** só vai com autorização do trabalhador |
| **SG4** | Exame periódico: todo ano para quem tem risco, a cada 2 anos para os demais. Retorno: depois de **30 dias ou mais** afastado por doença ou acidente. Demissional: até 10 dias depois da saída, dispensado se há exame recente, de 135 dias (grau de risco 1 e 2) ou 90 dias (3 e 4) ([NR-7](https://sau.usp.br/wp-content/uploads/sites/646/2024/09/nr-07-atualizada-2022-1.pdf)) |
| **SG5** | Motorista: exame antes da admissão, na saída e a cada **2 anos e 6 meses**, por sorteio. O da CNH serve se foi feito nos últimos 60 dias ([Portaria MTE 612/2024](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/seguranca-e-saude-no-trabalho/sst-portarias/2024/portaria-mte-no-612-exame-toxicologico-altera-portaria-mtp-no-672_21.pdf)) |
| **SG6** | O S-2240 repete tudo a cada mudança: cargo, setor, risco, proteção ou **responsável pelo laudo**. O ERP abre um por pessoa e espera a conferência |
| **SG7** | Mudança não é retificação. Retifica-se só o que foi informado errado |
| **SG8** | Quem não tem risco também tem S-2240, com o código de ausência |
| **SG9** | Risco com limite de tolerância só vai se passar do **nível de ação** |
| **SG10** | Risco informado **mesmo com EPI eficaz**. A medição vai sem descontar a proteção |
| **SG11** | Gestante afastada do risco: um S-2240 na saída e outro na volta. Férias e licença não abrem evento |
| **SG12** | O S-2240 e a CAT são do **cedente**, e não de quem recebe o trabalhador cedido |

## 3.4. Dados de saúde

- **CID:** só na CAT, onde é obrigatório. O acesso segue a mesma restrição da ficha de saúde.
- **Toxicológico:** o ERP guarda a conclusão, com acesso restrito (seção 3.5).
- **Prontuário médico:** fica com o médico, por 20 anos. O ERP guarda só o ASO, que não é sigiloso.

## 3.5. Resultado do exame toxicológico

**O resultado entra no ERP, com três travas da lei.** A CLT garante a **confidencialidade** e a contraprova ([art. 168, § 6º](https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm)).

| O que a norma diz | O que o ERP faz |
|------------------------------|--------------------------------|
| A empresa recebe um relatório que conclui se houve **uso indevido, ou não**, sem dizer a substância nem o nível ([Portaria 672/2021](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/legislacao/portarias-1/portaria-no-672-de-8-de-novembro-de-2021-compilada-06-10-2023-pdf-para-publicacao.pdf/@@download/file), art. 64, § 5º) | Guarda só a conclusão. **Não existe campo** para a substância nem para o nível |
| O exame não vai no ASO nem define a aptidão, na admissão ou na saída (art. 61, § 2º) | O resultado não aparece no ASO e não trava admissão nem desligamento |
| Resultado positivo: a empresa providencia avaliação clínica. Se houver dependência: afasta do trabalho, encaminha ao INSS, revê os riscos e, com suspeita de origem no trabalho, abre CAT (art. 62-A) | Abre as providências e cobra cada uma |

**Quem vê:** só quem tem a permissão de dado sensível. Para os outros, aparece mascarado. **Cada consulta fica registrada,** com nome e hora. O resultado não sai em e-mail, WhatsApp, BI nem relatório comum, e **não vai ao eSocial**.

# 4. Quem envia: o ERP ou a clínica

Em muitas empresas, a clínica de medicina do trabalho envia estes quatro eventos direto, com procuração. **O ERP precisa aceitar os dois jeitos**, por empresa:

- **O ERP envia:** o RH digita ou importa os dados e confere.
- **A clínica envia:** o ERP importa os arquivos, guarda os recibos e avisa o que está faltando ou fora do prazo.

Sem isso, os dois podem mandar o mesmo evento.

# 5. Inventário de riscos do PGR

Segue o capítulo 1.5 da [NR-1](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-01-atualizada-2025-i.pdf).

## 5.1. Como funciona

1. **Critério.** A empresa registra a sua escala de severidade e de probabilidade e os níveis de risco. A norma exige o critério escrito e deixa a escolha livre.
2. **Grupo.** Reúne os cargos expostos aos mesmos riscos num ambiente.
3. **Risco.** Cada perigo do grupo recebe fonte, lesões possíveis, exposição, medidas que já existem e nota. O ERP calcula o nível.
4. **Plano de ação.** Cada risco que pede ação ganha medida, responsável, prazo e resultado.
5. **Revisão.** O ERP avisa e guarda as versões antigas.

## 5.2. As regras

| Nº | Regra |
|---|---------------------------------------|
| **PR1** | O inventário fala do **grupo**, e nunca de uma pessoa. Trabalhadores, sindicato e fiscalização podem consultá-lo |
| **PR2** | Os **fatores psicossociais** entram como os outros riscos: assédio, excesso de demanda, falta de apoio, pouca autonomia e outros. Avalia-se o trabalho, e não a saúde mental de cada um |
| **PR3** | Pesquisa psicossocial é **anônima**: o ERP guarda só o resultado do grupo |
| **PR4** | Vale a lesão **mais grave** possível, e não a mais comum |
| **PR5** | Revisão a cada **2 anos**, ou 3 com certificação em segurança. Antes disso, se houver mudança, acidente, medida ineficaz, lei nova ou pedido justificado dos trabalhadores |
| **PR6** | Ordem das medidas: eliminar, proteção coletiva, medida administrativa e, por último, EPI. **EPI pede justificativa** |
| **PR7** | Medida ineficaz ou acidente abre a revisão do risco |
| **PR8** | O histórico fica guardado por **20 anos** |
| **PR9** | O PGR **não** define insalubridade nem periculosidade. Elas vêm de laudo próprio |
| **PR10** | Agente nocivo medido no inventário alimenta o S-2240, e ninguém digita duas vezes |
| **PR11** | Empresa dispensada do PGR ainda precisa da **avaliação ergonômica preliminar**, com os fatores psicossociais |
| **PR12** | Contratada que trabalha no local: entra no PGR da empresa, ou a empresa usa o programa dela |
| **PR13** | **O ERP avisa e pede confirmação; não bloqueia.** O aviso fica pendente, e o ERP cobra, até alguém com permissão confirmar. Quem confirma diz se vai corrigir ou seguir assim, e **seguir assim pede justificativa**. Ficam gravados a pessoa, a data e a hora (`Mov_Rh_Aviso_Sst`). Vale também para os avisos do documento 356. O único bloqueio é o do menor de 18 anos em atividade com risco (Q356-3) |
| **PR14** | A empresa começa com a escala de exemplo e depois **muda, inclui ou tira** graus, notas e níveis. Avaliação já feita guarda a escala da época |

**Quem é dispensado do PGR:** o MEI, e a micro e pequena empresa de grau de risco 1 ou 2, sem agente físico, químico ou biológico e com a declaração digital (NR-1, 1.8).

**Entrou também a análise de acidente e de quase acidente.** Na versão 1 eu a tinha deixado de fora, como gestão interna. **Eu estava errado:** a NR-1 obriga a documentar (1.5.5.5).

## 5.3. O que vem na carga

- **Perigos:** os exemplos do [manual do Ministério](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/manuais-e-publicacoes/manual_gro_pgr_da_nr_1.pdf) e do [guia dos psicossociais](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/guia-nr-01-revisado.pdf). A lista é aberta.
- **Escala de exemplo do manual:** cinco graus de severidade, de leve a morte, e cinco de probabilidade.
- **Tabelas oficiais do eSocial:** cerca de 1.950 códigos.

# 6. O que fica de fora

- **CIPA e brigada:** a eleição, as atas e o treinamento. A manifestação da CIPA sobre riscos entra.
- **O prontuário médico,** que é do médico.

# 7. Perguntas respondidas

| **Nº** | **Decisão** |
|-----|----------------------------------------|
| **Q355-1 a 4** | Sim (24/12/2026) |
| **Q355-5 e 6** | Incluir agora o resultado do toxicológico e o inventário de riscos (24/12/2026) |
| **Q355-7** | O resultado do toxicológico é visto só por quem cuida da saúde ocupacional e por um responsável do RH. O gestor vê que há restrição, sem o motivo (28/12/2026) |
| **Q355-8** | A empresa começa com a escala de exemplo e depois cadastra as que precisar. As faixas de pontos de cada nível ficam vazias até o profissional de segurança definir (28/12/2026) |
| **Q355-9** | Só avisar, **com confirmação obrigatória** (28/12/2026) |

# 8. Limites

- **Li no manual do eSocial, inteiros:** os sete eventos, na versão consolidada até a nota orientativa 13/2026.
- **Li por ferramenta, em parte:** a NR-7, numa cópia de 2022, e a Portaria 612. **Confira a NR-7 no site do Ministério** antes de usar os prazos.
- **Também por ferramenta:** a NR-1, capítulos 1.5 e 1.8 inteiros, o guia dos psicossociais e o manual do Ministério, este até a seção 12. A cópia do manual termina ali.
- **Da Portaria 672,** li por ferramenta os arts. 60 a 64, na versão de 2023. A Portaria 612, de 2024, mudou partes dela, e a cópia que li omite trechos. **Confira a versão atual** antes de programar as providências do toxicológico.
- **Leitura minha, para o médico ou o técnico de segurança confirmar:** o estagiário faz os exames (Lei 11.788, art. 14), mas o envio do S-2220 não é obrigatório, porque o manual só fala em empregado pela CLT.
- **«Já têm origem» não quer dizer testado:** nenhum evento foi gerado nem enviado.
- **Teste em PostgreSQL:** 3.074 conferências, todas certas, 42 delas com casos deste documento e 17 com os do documento 356. O script do SQL Server só foi gerado.
