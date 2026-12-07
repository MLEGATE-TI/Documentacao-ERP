# Consolidação da Revisão 68 — Documento 278

*Você escreveu **«consolidar»**. Apliquei ao dicionário o que você aprovou e ainda não estava nele: os **documentos 275, 276 e 277 (versão 5)** (D-N752 a D-N761). A **regra permanente** (D-N752) agora está escrita no dicionário e na carga: **tudo que tem validade é parâmetro com vigência**, a validade se compara com a **data de referência do fato** (nunca com a de hoje) e, sem parâmetro vigente, a validação **falha com ocorrência**, nunca com padrão escondido. Entraram **8 entidades novas**, **16 domínios novos**, **104 linhas de parâmetro** e **16 campos novos em entidades existentes**: o dicionário passa a ter **1.297 entidades, 15.277 campos e 3.875 referências**. **O DDL e a auditoria automática NÃO foram executados** (o gerador continua perdido), e as contagens foram **refeitas por mim, somando os anexos, não medidas por programa**.*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

| **Medida** | **Revisão 67** | **Revisão 68** | **Diferença** |
|---|---|---|---|
| Entidades | 1.289 | **1.297** | **+8** |
| Campos | 15.169 | **15.277** | **+108** (92 nas entidades novas, 16 nas existentes) |
| Campos de referência (FK) | 3.846 | **3.875** | **+29** (23 nas entidades novas, 6 nas existentes) |
| Entidades mestres (com vigência) | 277 | **281** | **+4** |
| Domínios de `Cad_Classe_Sistema` | 376 | **392** | **+16** |
| Linhas de carga | | | **104** parâmetros (`Cad_Parametro_Vigente`), **2** perfis de assinatura com **3** alvos, valores dos 16 domínios |
| Tabelas físicas, chaves estrangeiras, índices, comentários, T-SQL | 1.566 / 4.123 / 4.211 / 12.852 / 22.752, **não medidos** desde a revisão 65 | **não regerados** | esperado: **1.578 tabelas**; o resto **não recalculado** |
| Revisão dos módulos | Fase 0 104, Folha & RH 39, Jurídico 9, Contabilidade & Fiscal 74 | Fase 0 **105**, Folha & RH **40**, Jurídico **10**, Contabilidade & Fiscal **74** (não tocada) | |

**Por onda do plano de implementação (documento 31):** Fase 0 (onda 0) **+1 entidade**; Jurídico (onda 2) **+4**; Folha & RH (onda 6) **+3**.

# 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **Fase 0 (documento 01, seção 42)** | **`Cad_Parametro_Vigente`** (15 campos; parâmetro, chave, tipo, cinco campos de valor, fonte, situação, vigência) e o domínio **`parametro_vigente`** (49 nomes, cada um com o dono, RH ou TI). **Carga de 104 linhas** com fonte e situação: jornada e repouso da EC 141, tempo parcial (25, 30 e 26 horas), tolerância de atraso da CLT (5 e 10 minutos), as datas que estavam escritas em regra, as listas do S-1000 (naturezas e classificações), os limites de envio e de histórico do eSocial, as cifras TLS e os endereços dos serviços | D-N752, D-N754 |
| **Fase 0** | **`Cad_Motor_Regra_Criterio.ID_Parametro`**: o valor de comparação da regra vem do parâmetro vigente, sem número nem data no texto | D-N752 |
| **Jurídico (documento 21, seção 20)** | **Serviço de assinatura único:** **`Cad_Assinatura_Perfil`** (com o campo novo `Transformacoes`), **`Cad_Assinatura_Perfil_Alvo`** (17 alvos) e **`Mov_Assinatura`** (a evidência). **Procuração do eSocial:** **`Cad_Procuracao_Perfil_Esocial`** (perfis 1 a 9, reaproveitando `Cad_Procuracao`). **6 domínios.** **Carga:** o perfil do eSocial por XML (RSA-SHA256, digest SHA-256, C14N 1.0, enveloped, só o certificado do assinante), validado no Manual do Desenvolvedor v1.16, e o do transporte | D-N754, D-N756 |
| **Folha & RH (documento 11, seção 35)** | **`Cad_Rh_Parametro_Abono`** (cota de faltas e atrasos abonados sem comprovante); **`Mov_Esocial_Historico_Pedido`** e **`Mov_Esocial_Historico_Evento`** (leitura do histórico pelo ZIP e pelo webservice); **9 domínios** (`tipo_jornada_esocial` com 14 valores, `tempo_parcial_esocial`, `regime_jornada_esocial`, `ambiente_envio` e mais cinco) | D-N757 a D-N761 |
| **`Cad_Vinculo_Horario_Contratual`** | **`Tipo_Jornada` e `Tempo_Parcial` deixaram de ser enumeração** e viraram **`ID_Tipo_Jornada` e `ID_Tempo_Parcial`** (domínios com vigência por valor). Regras reescritas **citando parâmetro**: a data de referência inclui a mudança de CPF; os contratos com os códigos 3 a 6 continuam válidos; só o admitido na janela de transição envia S-2206 até o prazo do parâmetro | D-N752, D-N755, D-N756 |
| **`Cad_Vinculo_Emprego`** | **`Novo_Cpf` e `Cpf_Desvinculado`** (mudança de CPF no desligamento, motivo 36) e o valor **`ec141_art8`** em `Motivo_Exclusao_Jornada` (mapeado para `tpRegJor` 3; elegibilidade só com **aviso**) | D-N756, D-N761 |
| **`Cad_Rh_Parametro_Dsr`** | **`Minimo_Atrasos_Semana_Perde_Dsr`, `Minutos_Atraso_Semana_Perde_Dsr`, `Tolerancia_Atraso_Minutos`, `Maximo_Dsr_Perdidos_Semana`** (valor inicial 1) e **`Regime_Trabalhista`** (nível opcional). **Atraso vazio** (não conta) como valor inicial | D-N758, D-N761 |
| **`Mov_Rh_Dsr_Perda_Confirmacao`** | **`Atrasos_Considerados`, `Minutos_Atraso_Considerados`, `Qtd_Dsr_Perdidos` e `Justificativa`**: **quem decide a perda do DSR é o RH** (a apuração só sugere) | D-N760 |
| **`Cad_Rh_Parametro_Jornada`** | **`ID_Cargo`** (nível mais específico) e **`Horas_Semanais_Padrao`**: o cargo que mantém 44 horas | D-N757, D-N761 |
| **`Mov_Rh_Ponto_Abono`** | **`ID_Ficha_Evento`** (o comprovante; vazio = abono sem comprovante, que consome a cota) | D-N758, D-N761 |
| **`Mov_Esocial_Evento`** | **`ID_Ambiente_Envio`** (obrigatório): **produção é o padrão sempre**, a produção restrita é a escolha de quem testa; regras de isolamento do teste | D-N759, D-N761 |
| **Datas e listas fora do texto** | Em mais de uma dezena de linhas do documento 11, as datas (22/04/2024, 26/10/2026, 19/07/2021, 23/11/2026, 14/12/2026, 02/2026, 20/03/2023, 03/2024) e as listas de naturezas e classificações do S-1000 passaram a **citar o parâmetro** | D-N752 |
| **Documentos 29, 31 e 246; 275, 276 e 277** | Contagens, ondas e notas de «aplicado na revisão 68» | |

# 3. O que não entrou

- **Os campos do reembolso de despesa de saúde (S-1210, `infoReembMed`, lacuna L1).** Só o **domínio `origem_reembolso_saude`** (3 valores) entrou. **Não há entidade do S-1210 no dicionário**; desenho próprio, quando você pedir.
- **A lista de naturezas da MS0646 (lacuna L5).** O MOS diz que o **CNPJ completo** só vale para órgão público com as naturezas **1015, 1040, 1074 e 1163**; o documento 270 e o dicionário têm **cinco** (101-5, 104-0, 107-4, 116-3 e 134-1). **Não resolvi a diferença**; carreguei a lista do documento 270 (parâmetro `s1000_natureza_inscricao_completa`) e **peço a conferência** (documento 38).
- **A regra do `nrInsc` em letra minúscula (lacuna L6)** e a regra de que o **`Id` do evento** usa a inscrição com zeros à direita: **não foram escritas** como regra do Motor. O parâmetro de **pacote de comunicação** (`esocial_pacote_comunicacao`, por empresa) entrou **no domínio, sem linha de carga**.
- **O teto do RGPS** para a elegibilidade do art. 8º: **não achei tabela com vigência no dicionário** (o documento 11 trata o teto como «parametrização»). **Não criei o parâmetro `teto_rgps_mensal`**, porque **não confirmei o valor**; o aviso do art. 8º depende dele.
- **A lista das regras do documento 11 que dependem de 44 horas, de 1 DSR e de 220 horas** (item 3 da seção 8 do documento 277): **não foi feita**. Os parâmetros e os avisos entraram; a varredura do texto antigo não.
- **Os perfis de assinatura dos outros alvos** (NF-e, NFC-e, CT-e, MDF-e, NFS-e, NFCom, DeRE, Reinf, SPED, DES-IF, LCDPR, bancos): **o alvo está no domínio (provisório), mas não há perfil carregado**. Sem perfil vigente, o assinador **recusa e avisa** (é o que o desenho quer até conferir o manual de cada documento).
- **As demais enumerações de código oficial** (cerca de 145 candidatas no levantamento do documento 276) e **os itens de datas do documento 10** (Contabilidade & Fiscal): **ondas seguintes** (Q276-1 b). O `Tempo_Parcial` do **S-2500** continua enumeração.
- **O texto do lote de importação** (documento 11, as seções do lote da folha externa): **não foi reescrito** para o arquivo de teste (`tpAmb` diferente de 1). A decisão (Q277-6 c: **barrar** quando alimenta o cadastro; **aceitar só como registro** de `producao_restrita`) está no **anexo 35.3**; **os valores de ocorrência do lote não foram criados**.
- **As regras de validação não são restrição de tabela:** o aviso do art. 8º, o salário que não pode cair, o prazo do S-2206, o isolamento do teste e a pré-validação do assinante são **regras do ERP** (Motor e aplicação); o banco de dados não as impõe.

# 4. Leituras minhas e limites

- **DDL e auditoria não regerados.** O gerador se perdeu numa troca de ambiente (desde a revisão 66). **As contagens da seção 1 são soma minha:** conferi, por programa, que as 8 entidades novas têm 15, 16, 7, 9, 3, 13, 18 e 11 campos e 1, 4, 2, 4, 2, 4, 4 e 2 referências; os **+16 campos e +6 referências nas entidades existentes** são contagem manual. **Antes da próxima revisão que mexa em campos vale reconstruir o gerador, regerar o DDL e rodar a auditoria** (o «0 achados em aberto» da revisão 65 **não está confirmado** para as revisões 66, 67 e 68).
- **Os nomes dos tipos de jornada 13 a 19 e os do `regime_jornada_esocial` são meus** (o código e o texto são do MOS): ficam com a nota «nome `provisorio`».
- **A permissão** (`confirmar_perda_dsr`, `manter_parametro_dsr`, `enviar_em_producao_restrita`): o dicionário só tem **módulo e ação** (`Cad_Permissao`); **expressei as três assim, sem estrutura nova**. É **leitura minha**; um modelo mais fino não existe.
- **Motivo 36 de desligamento:** vem da **Tabela 19** do eSocial (carga das tabelas oficiais). **Não conferi** se a carga traz o 36.
- **Parâmetros `provisorio`** (entram, com aviso): o limite de 40 horas de 16/12/2027, o repouso compensatório, os dois mapeamentos de `tpRegJor` que são meus, as datas de 22/04/2024 e 19/07/2021, o Tema 9 do TST, o corte do FGTS (03/2024), os limites do portal web de 2023 e os algoritmos SHA-1 dos documentos fiscais. **Cada um tem a fonte a conferir escrita na linha.**
- **A data do prazo de «1 ano depois» da EC 141** (16/12/2027) é **cálculo meu**; o seu «2027 para 42 horas» ficou **como o texto da Emenda** (16/12/2026), conforme o documento 277. **Confirme a data que a Mlegate pratica**: é uma linha de parâmetro.
- **Q270-8:** a Q277-6 (c) que você aprovou **cobre** a recomendação (barrar na importação que alimenta o cadastro). **Mantive a seção 1.56 do documento 38 aberta** até você confirmar que vale para as cinco tabelas (S-1000, S-1005, S-1010, S-1020, S-1070).
- **O Word** destes documentos é gerado por pandoc, **com Sumário**: o Word pergunta se deve atualizar os campos ao abrir; responda **Sim**.

# 5. O que fica aberto

- **Você:** o valor do **teto do RGPS** com vigência (ou autorizo-me a buscar na Portaria); a **conferência da lista da MS0646** (4 ou 5 naturezas); **A1 ou A3** (TI); **certificado próprio ou procurador**; **a data exata do «1 ano depois»**; **a lei ou o estatuto do primeiro cliente do ramo público** (cota de abono); **Q270-8 (confirmar para as cinco tabelas), Q270-9, Q270-10 e Q274-1**; os três detalhes da **Q250-47 (b)**, a **amostra da folha** (Q259-8 b), as **37 perguntas** do envio bancário (documento 254) e os demais itens do documento 38.
- **Contador:** a **C374** (item a) e a **C376**, no documento 188; a **C375** e a **C377** são só proposta.
- **Meu lado, se você pedir:** **reconstruir o gerador do DDL e da auditoria**, o **desenho do S-1210** (reembolso de saúde), a **varredura dos documentos que não abro na nuvem** (14 a 20, 22, 33 a 48, 49 em diante), a **segunda onda de conversão** das enumerações de código oficial, os **perfis dos outros alvos de assinatura**, os **eventos do trabalhador** (D-N744), o **documento 271** (alocação em obra) e a **auditoria do CNPJ alfanumérico**.

Próximos números: D-N763, documento 279, contador C378 (a C377, sobre o PIS/Pasep da folha a partir de 01/2027, está só proposta no documento 274), documentos 275, 276 e 277 (**aplicados na revisão 68**; sem pergunta aberta), documento 270 (**Q270-8** coberta pela Q277-6 c, a confirmar; **Q270-9** e **Q270-10** abertas; RM10 e RM11), documento 274 (**Q274-1** aberta), documento 272 (consolidação da revisão 67), documento 259 (R28 e Q259-17), documento 252 (R22 e Q252-13), documento 271 (alocação em obra, a abrir); seções do doc 38 a partir de 1.58.
