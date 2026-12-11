# Registro de validações dos blocos 1 a 5 (volume 1 de 5): destino R1

*Mlegate · ERP · 07/12/2026 · versão 2*

*Este é um dos quatro registros (R1 a R4) do **Registro de revisões e validações** (primeiro destino do plano de concentração, documento 289, Q289-3). Reúne, **em ordem cronológica e com o texto inteiro**, 13 relatórios que estavam em documentos numerados separados. **Nenhum texto foi alterado**: cada relatório está numa seção com o número e o título originais, e os arquivos originais **não foram apagados**. O registro é dividido em três volumes porque, junto, passa de 1,6 MB (a regra do plano é dividir por tema quando um destino passa de cerca de 300 KB): **R1** validação dos blocos 1 a 5; **R2** revisões 3 a 38; **R3** revisões 39 a 71.*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 5 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 1 de 5** do **R1**, com os documentos 15, 16, 17. O índice abaixo lista só os relatórios **deste** volume.*

# 1. Como usar

1. **O que é.** O histórico do que entrou no dicionário a cada «consolidar» (entidades, campos, conferências e pendências do dia) e dos relatórios de validação dos cinco primeiros blocos. **Não é o desenho de um motor ou de um módulo**: o desenho vigente mora no documento do motor ou do módulo (documento 289, seção 3).
2. **Os números dentro de cada relatório valem para a data dele.** As contagens de entidades, campos e tabelas mudam a cada revisão; para o número de hoje vale a auditoria do dicionário (documento 29) e o relatório da última revisão (revisão 71, documento 286, no volume R3).
3. **As referências antigas continuam achando o caminho.** Quem citou «documento 154» procura a seção dele no volume que o índice indicar.
4. **Revisões sem relatório próprio.** As revisões 6 a 16, 18 e 27 **não têm relatório no acervo que li**: os números 59 a 83, 92 e 151 **não foram achados** nas pastas do computador nem no repositório. O que entrou nelas está no **histórico de decisões** (documento 14). A **revisão 50** tem relatório **misturado com desenho** no documento 234, que fica no motor de documentos fiscais eletrônicos (MO-05).

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| A. Validação dos blocos 1 a 5 | 15 | Relatório de validação geral | 94 |
| A. Validação dos blocos 1 a 5 | 16 | Validação do bloco 1: desenho | 99 |
| A. Validação dos blocos 1 a 5 | 17 | Histórico de Decisões — Validação Geral e Bloco 1 (fundação) | 9 |

# 3. Os relatórios

## Documento 15: Relatório de validação geral

*Origem: documento 15 (`15-Relatorio-Validacao-Geral`).*

**ERP — DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL**

**Relatório de Validação**

*Duplicidades, conformidade com as bases oficiais (IBGE, BACEN, Receita Federal, SPED, eSocial, EFD-Reinf, NF-e/NFS-e) e lacunas jurídicas nos 13 módulos do dicionário*

42 achados — 17 críticos, 17 de severidade alta, 8 de severidade média. Proposta para decisão — nada foi alterado nos documentos do dicionário.

Mlegate

Alberto Beyeler

Setembro de 2026

*Atualização de 01/10/2026: a consolidação da validação foi concluída em
cinco blocos (seção 13.1) e o capítulo 14 reúne as pendências abertas
dos Blocos 4 e 5. O restante do relatório mantém o texto de setembro de
2026.*

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o sumário e pressione F9 (ou clique com o botão direito e escolha "Atualizar campo").*

1\. Objetivo e Método

Alberto pediu uma validação geral do dicionário: procurar duplicidades, conferir as tabelas contra as bases de referência dos órgãos responsáveis (Receita Federal, IBGE, SPED, eSocial e demais), verificar se o código de município respeita a estrutura por estado e se o estado faz parte do cadastro de município, revisar as tabelas-base (NCM, CSTs e outras) com base nos manuais oficiais e apontar o que falta do ponto de vista jurídico. Durante a análise, ele acrescentou dois pontos: o Cad_Pais precisa tratar países que deixaram de existir ou mudaram de nome, e as vigências precisam aparecer de fato nas tabelas.

A validação teve duas partes. A primeira foi uma varredura automática das 322 entidades e de todos os campos dos 13 módulos (a mesma extração usada no modelo entidade-relacional), procurando nomes repetidos, campos compostos, entidades sem chave primária, tipos inconsistentes e vigências não declaradas. A segunda foi a conferência, entidade por entidade, dos cadastros e movimentos com obrigação legal contra os leiautes e tabelas oficiais — NF-e e NFS-e nacional, Guias Práticos da EFD ICMS/IPI e da EFD-Contribuições, ECD, ECF, EFD-Reinf, eSocial S-1.3, Tabela de Países do BACEN, Tabela 6 do eSocial, código de município do IBGE, Convênio ICMS 142/2018 (CEST) — e contra a legislação recente com impacto direto no modelo: CNPJ alfanumérico, Lei 15.270/2025 (dividendos e IR da folha) e LC 224/2025 (Lucro Presumido).

*Nada foi alterado nos documentos do dicionário. Cada achado traz a situação atual, a base oficial e uma proposta; as decisões estruturais que dependem de Alberto estão na seção 12. Severidade crítica significa que o dado exigido pela obrigação legal ou pelo documento fiscal não tem onde ser guardado, ou que a estrutura impede a integridade do banco; alta, que falta informação exigida por uma obrigação específica ou que há duplicidade de cadastro; média, que é qualidade ou simplificação.*

2\. Resumo Executivo

42 achados: 17 críticos, 17 de severidade alta e 8 de severidade média. Os críticos se concentram em quatro frentes: a vigência (campos implícitos e chave primária não única), os cadastros geográficos e o endereço (país, município e CEP), os dados exigidos por NF-e/SPED/eSocial/Reinf que não têm onde ser guardados (produto fiscal, atributos do documento, CSOSN, DIFAL/FCP, IRPJ/CSLL, tabelas progressivas, incidências e lotação do eSocial) e dois pontos jurídicos — o CNPJ alfanumérico, já em vigor desde 31/07/2026, e a ausência de um cadastro de processos judiciais e administrativos.

|                                                                               |                                                                                                                                            |                |
|-------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **Achado**                                                                    | **Onde**                                                                                                                                   | **Severidade** |
| **V-01 — Campos de vigência implícitos em 104 entidades**                     | Todas as entidades "Vigência: sim" dos 13 módulos                                                                                          | *Crítica*      |
| **V-02 — Chave primária de entidade versionada não é única**                  | Fase 0, seção 2 — afeta todas as FKs que apontam para entidades com vigência (Cad_Participante, Cad_Produto_Servico, Cad_Conta_Contabil, … | *Crítica*      |
| **V-03 — Cadastros que deveriam ter vigência e hoje não têm**                 | Cad_Imposto (Fase 0), Cad_Rh_Categoria_Sindical (Folha & RH)                                                                               | *Alta*         |
| **V-04 — Cad_Pais — códigos oficiais e países extintos ou renomeados**        | Cad_Pais (Fase 0)                                                                                                                          | *Crítica*      |
| **V-04a — Mudança de nome do país × mudança do país do participante**         | Cad_Pais (Fase 0) × Cad_Participante_Endereco e Cad_Participante.ID_Pais_Origem (Fase 0)                                                   | *Crítica*      |
| **V-05 — Cad_Municipio — código IBGE não amarrado ao estado**                 | Cad_Municipio (Fase 0)                                                                                                                     | *Crítica*      |
| **V-06 — Cad_Estado — sigla e nome no mesmo campo**                           | Cad_Estado (Fase 0)                                                                                                                        | *Alta*         |
| **V-07 — Endereço sem CEP e com campo composto**                              | Cad_Participante_Endereco, Cad_Empresa_Endereco, Cad_Filial_Endereco (Fase 0); Cad_Local_Estoque_Endereco (Estoque)                        | *Crítica*      |
| **V-08 — Dois catálogos de tributos**                                         | Cad_Imposto (Fase 0) e domínio tipo_tributo de Cad_Classe_Sistema                                                                          | *Alta*         |
| **V-09 — Empresa e filial duplicam o cadastro de participante**               | Cad_Empresa, Cad_Filial e seus endereços/inscrições (Fase 0) × Cad_Participante                                                            | *Alta*         |
| **V-10 — Banco em texto livre, em dois lugares**                              | Cad_Participante_Dados_Bancarios (Fase 0), Cad_Conta_Bancaria (Tesouraria)                                                                 | *Média*        |
| **V-11 — Classificação do item em três lugares — e sem a do SPED**            | Cad_Produto_Servico.Tipo_Item (Fase 0), Cad_Produto_Servico_Dados_Producao.Classificacao_Producao (Produção)                               | *Média*        |
| **V-12 — Cadastro de processo existe só dentro de Folha & RH**                | Cad_Rh_Processo_Administrativo_Judicial (Folha & RH); Cad_Documento_Retencao.Sob_Processo_Judicial (Fase 0)                                | *Média*        |
| **V-13 — Três mecanismos paralelos de escopo de acesso**                      | Cad_Estoque_Escopo_Usuario (Estoque), Cad_Rh_Escopo_Usuario (Folha & RH), Cad_Regua_Aprovador_Escopo (Fase 0)                              | *Média*        |
| **V-14 — Entidade aposentada ainda definida como entidade ativa**             | Cad_Estoque_Periodo_Custo_Medio (Estoque)                                                                                                  | *Média*        |
| **V-15 — 23 campos compostos (dois ou três campos numa linha só)**            | Fase 0: Cad_Estado, Cad_Unidade_Medida e Cad_Imposto (Sigla / Nome); os 4 endereços (Numero / Complemento / Bairro); Cad_Regua_Faixa (Val… | *Alta*         |
| **V-16 — 33 entidades sem chave primária declarada**                          | Associativas e extensões 1:1 — ex.: Cad_Participante_Classe, Cad_Usuario_Perfil, Mov_Lancamento_Dimensao, Cad_Produto_Servico_Dados_Produ… | *Alta*         |
| **V-17 — Mesmo nome de campo com tipos ou significados diferentes**           | Valor, Data_Abertura, Data_Conclusao, Parecer, Base_Calculo, Fonte (vários módulos)                                                        | *Média*        |
| **V-18 — Cadastro fiscal do produto incompleto para NF-e e SPED**             | Cad_Produto_Servico_Dados_Produto (Fase 0)                                                                                                 | *Crítica*      |
| **V-19 — Nota fiscal sem os atributos de documento exigidos**                 | Mov_Nota_Fiscal_Entrada/\_Item (Compras), Mov_Nota_Fiscal_Saida/\_Item (CRM & Vendas)                                                      | *Crítica*      |
| **V-20 — Serviço sem o Código de Tributação Nacional da NFS-e**               | Cad_Produto_Servico_Dados_Servico (Fase 0); itens de nota                                                                                  | *Alta*         |
| **V-21 — Participante e emitente sem os dados fiscais de inscrição e regime** | Cad_Participante (Fase 0); Cad_Empresa/Cad_Filial                                                                                          | *Alta*         |
| **V-22 — CST sem CSOSN e sem direção de uso**                                 | Cad_Cst (Contabilidade & Fiscal)                                                                                                           | *Crítica*      |
| **V-23 — ICMS DIFAL e Fundo de Combate à Pobreza inexistentes**               | Mov_Apuracao_Tributo_Item (Contabilidade & Fiscal); itens de nota de saída                                                                 | *Crítica*      |
| **V-24 — Códigos complementares obrigatórios da NF-e**                        | Mov_Apuracao_Tributo_Item; itens de nota                                                                                                   | *Alta*         |
| **V-25 — EFD-Contribuições sem as tabelas de natureza**                       | Mov_Apuracao_Tributo_Item (PIS/COFINS)                                                                                                     | *Alta*         |
| **V-26 — IRPJ e CSLL não modelados**                                          | Contabilidade & Fiscal                                                                                                                     | *Crítica*      |
| **V-27 — ECD — natureza da conta e signatários**                              | Cad_Conta_Contabil, Cad_Empresa_Responsavel (Fase 0)                                                                                       | *Alta*         |
| **V-28 — ECF — quadro societário incompleto**                                 | Cad_Empresa_Socio (Fase 0)                                                                                                                 | *Alta*         |
| **V-29 — EFD-Reinf — retenção sem natureza do rendimento**                    | Mov_Titulo_Retencao (Contabilidade & Fiscal)                                                                                               | *Crítica*      |
| **V-30 — Tabelas progressivas de INSS e IRRF inexistentes**                   | Folha & RH                                                                                                                                 | *Crítica*      |
| **V-31 — S-1010 — incidências da rubrica em booleanos**                       | Cad_Rh_Verba (Folha & RH)                                                                                                                  | *Crítica*      |
| **V-32 — S-1005 e S-1020 — estabelecimento e lotação tributária**             | Folha & RH / Cad_Filial                                                                                                                    | *Crítica*      |
| **V-33 — S-2200 — dados pessoais do trabalhador**                             | Cad_Participante (Fase 0)                                                                                                                  | *Alta*         |
| **V-34 — S-2500/S-2501 — processo trabalhista**                               | Folha & RH                                                                                                                                 | *Alta*         |
| **J-01 — CNPJ alfanumérico — já em vigor**                                    | Cad_Participante.CNPJ_Raiz, Cad_Filial.CNPJ, Chave_Acesso (todas as notas), Tipo_Chave_Pix, Sindicato_Cnpj e demais campos de CNPJ         | *Crítica*      |
| **J-02 — Processos judiciais e administrativos (contencioso)**                | Não existe cadastro transversal (hoje só Cad_Rh_Processo_Administrativo_Judicial)                                                          | *Crítica*      |
| **J-03 — LGPD além do recrutamento**                                          | Hoje só Cad_Pre_Cadastro (candidato)                                                                                                       | *Alta*         |
| **J-04 — Certificados digitais e procurações**                                | Não existem                                                                                                                                | *Alta*         |
| **J-05 — Societário e distribuição de lucros (Lei 15.270/2025)**              | Cad_Empresa, Cad_Empresa_Socio (Fase 0)                                                                                                    | *Alta*         |
| **J-06 — Contratos sem garantias, penalidades e forma de assinatura**         | Cad_Gestao_Contrato (Gestão de Contratos)                                                                                                  | *Média*        |
| **J-07 — Prazo de guarda sem marco inicial**                                  | Cad_Documento_Classe (GED, Fase 0)                                                                                                         | *Média*        |

O que está correto

- Nenhum nome de entidade repetido entre módulos e nenhum campo repetido dentro de uma entidade.

- Todas as 700 referências (FK) apontam para entidades que existem; auto-referências e referências com alvo alternativo resolvidas.

- Cadastros já alinhados à fonte oficial: Cad_CFOP, Cad_NCM, Cad_CNAE e Cad_Moeda (revisão 40), Cad_Natureza_Juridica (CONCLA/IBGE — mesmos códigos da Tabela 21 do eSocial), Cad_Cst por tributo + Cad_Cclasstrib (IBS/CBS), Cad_Obrigacao_Acessoria.

- Reforma tributária (IBS/CBS, cClassTrib, split payment, Imposto Seletivo, regimes específicos, DeRE) coberta em profundidade em Contabilidade & Fiscal.

- Snapshot fiscal nos itens de nota (NCM, NBS, código municipal, descrição) — princípio correto, que V-19 apenas estende.

- eSocial: condições ambientais (S-2240), afastamentos, desligamento, estabilidade, dependentes (Tabela 7), CAT via ficha do colaborador; Lei 14.611/2023 (igualdade salarial); LGPD no recrutamento; guarda de documento com aprovação de descarte e suspensão por litígio.

3\. Vigência (ponto levantado por Alberto)

Alberto pediu, durante esta validação, que as vigências apareçam de fato nas tabelas. A convenção da Fase 0 (seção 2) define Vigencia_Inicio, Vigencia_Fim e Motivo uma única vez e deixa esses campos implícitos em cada entidade marcada "Vigência: sim". A varredura mostrou que isso não se sustenta na hora de implementar — e expôs um problema de chave que precisa de decisão.

V-01 — Campos de vigência implícitos em 104 entidades

**Severidade: Crítica** · Onde: Todas as entidades "Vigência: sim" dos 13 módulos

**Base oficial:** Convenção interna (Fase 0, seção 2)

**Situação atual:** Das 322 entidades, 104 são marcadas com vigência mas não listam os campos — quem implementa lendo a tabela não cria as colunas. As poucas que listam usam três nomenclaturas diferentes: Vigencia_Inicio/Vigencia_Fim (Cad_Participante_Regime_Especifico, Cad_Obrigacao_Acessoria), Data_Vigencia_Inicio (Cad_Gestao_Contrato_Item), e Data_Inicio/Data_Fim ou Data_Entrada/Data_Saida (Cad_Empresa_Responsavel, Cad_Empresa_Socio).

**Proposta:** Listar explicitamente, em toda entidade com vigência, os três campos padrão: Vigencia_Inicio (data, obrigatória), Vigencia_Fim (data, opcional — vazia significa versão vigente) e Motivo_Vigencia (texto, opcional). Padronizar os nomes divergentes para esse mesmo trio sempre que a data for a própria janela de validade do registro. Regra de integridade: para o mesmo registro, as janelas não podem se sobrepor.

V-02 — Chave primária de entidade versionada não é única

**Severidade: Crítica** · Onde: Fase 0, seção 2 — afeta todas as FKs que apontam para entidades com vigência (Cad_Participante, Cad_Produto_Servico, Cad_Conta_Contabil, Cad_Pais, entre outras)

**Base oficial:** Integridade referencial do modelo relacional

**Situação atual:** Pela convenção, a chave de negócio (ex.: ID_Participante) se repete em cada versão do registro. Uma coluna que se repete não pode ser chave primária, e o banco não consegue garantir uma FK que aponte para ela — boa parte das 700 FKs do modelo ER fica sem garantia real.

**Proposta:** Decisão D-1. Recomendado: toda entidade com vigência vira, fisicamente, um par identidade + versão — Cad_X (ID_X, chave primária única, só atributos que nunca mudam) e Cad_X_Versao (ID_X_Versao chave primária, ID_X, Vigencia_Inicio, Vigencia_Fim, Motivo_Vigencia e os atributos que mudam). As FKs das demais tabelas continuam apontando para ID_X e são resolvidas pela data do fato gerador, exatamente como a seção 2 já descreve. A regra entra uma vez na seção 2 e é refletida no modelo ER, sem reescrever 104 entidades por extenso.

V-03 — Cadastros que deveriam ter vigência e hoje não têm

**Severidade: Alta** · Onde: Cad_Imposto (Fase 0), Cad_Rh_Categoria_Sindical (Folha & RH)

**Base oficial:** LC 214/2025 (cronograma da reforma tributária); enquadramento sindical

**Situação atual:** Cad_Imposto está como "Vigência: não", mas a reforma extingue PIS/COFINS em 2027 (substituídos pela CBS), zera o IPI a partir de 2027 (exceto Zona Franca de Manaus) e reduz ICMS/ISS de 2029 a 2032 até a extinção em 2033. A categoria sindical muda de sindicato representante por decisão de enquadramento, e uma convenção antiga precisa continuar apontando para o sindicato da época.

**Proposta:** Vigência explícita nos dois. Os demais cadastros hoje sem vigência (condição de pagamento, junta comercial, tipo de movimento de estoque, entre outros) foram revisados e continuam corretos como estão.

4\. Cadastros geográficos e endereço

Conferidos contra a Tabela de Países do BACEN (usada pela NF-e/CT-e e pelo SPED), a Tabela 6 do eSocial (países, com datas de criação e extinção), o padrão ISO 3166 e a estrutura do código de município do IBGE.

V-04 — Cad_Pais — códigos oficiais e países extintos ou renomeados

**Severidade: Crítica** · Onde: Cad_Pais (Fase 0)

**Base oficial:** Tabela de Países do BACEN (NF-e cPais, SPED registro 0150); eSocial Tabela 6 / Siscomex; ISO 3166

**Situação atual:** Só Codigo_IBGE e Nome. Cada sistema oficial usa um código diferente: NF-e/CT-e e SPED usam o código de 4 dígitos da Tabela de Países do BACEN (Brasil = 1058); eSocial (Tabela 6) e Siscomex usam 3 dígitos (Brasil = 105); bancos e SWIFT usam ISO 3166 (BR, BRA, 076). O rótulo "Codigo_IBGE" é ambíguo — a tabela de 4 dígitos é a do BACEN. A própria Tabela 6 do eSocial traz os casos que Alberto citou: extintos — 025 Alemanha Oriental e 840 URSS (extinção em 13/12/1996), 047 Antilhas Holandesas (extinção em 30/04/2018); sucessão — 388 Sérvia e Montenegro, substituída por 737 Sérvia e 498 Montenegro; renomeados com o mesmo código — 754 Essuatíni (antiga Suazilândia), 449 Macedônia do Norte.

**Proposta:** Cad_Pais com Codigo_Bacen (4 dígitos), Codigo_Siscomex (3 dígitos — eSocial/Siscomex), Codigo_Iso_Alfa2, Codigo_Iso_Alfa3, Codigo_Iso_Numerico, Nome, e vigência explícita: Vigencia_Inicio = data de criação oficial, Vigencia_Fim = data de extinção. Nova Cad_Pais_Sucessao (ID_Pais_Origem, ID_Pais_Sucessor, Data_Sucessao, Tipo {desmembramento, fusao, incorporacao, novo_codigo}) liga o país extinto aos sucessores — um para vários, no caso da Sérvia e Montenegro ou das Antilhas Holandesas. Alberto definiu que são situações diferentes e não podem ser tratadas da mesma forma — ver V-04a.

V-04a — Mudança de nome do país × mudança do país do participante

**Severidade: Crítica** · Onde: Cad_Pais (Fase 0) × Cad_Participante_Endereco e Cad_Participante.ID_Pais_Origem (Fase 0)

**Base oficial:** Definição de Alberto nesta validação; Tabela 6 do eSocial

**Situação atual:** O dicionário não distingue as situações. Mudar o nome de um país, extinguir um país e o participante mudar de país acabariam tratados como a mesma coisa — uma alteração no país.

**Proposta:** Três situações, cada uma num lugar. (1) O país só mudou de nome (ex.: Suazilândia → Essuatíni): nova versão em Cad_Pais, mesmo ID_Pais e mesmo código; o cadastro do participante não é tocado, e cada documento mostra o nome vigente na sua data. (2) O país deixou de existir e o participante continua no mesmo lugar físico (ex.: empresa em Belgrado, Sérvia e Montenegro → Sérvia): o código do país muda de fato, então o participante ganha uma nova versão de endereço — mesmo ID_Participante, histórico preservado — com o novo ID_Pais e Tipo_Alteracao = sucessao_pais, apontando para a linha de Cad_Pais_Sucessao que a motivou. Quando a sucessão é 1 para 1 (só troca de código), o sistema propõe a nova versão automaticamente e o usuário confirma; quando é 1 para vários (desmembramento), o sistema lista os participantes afetados e o usuário escolhe o sucessor de cada um. (3) O participante mudou de país de verdade: nova versão de endereço com Tipo_Alteracao = mudanca_endereco; Cad_Pais não é tocado. Cad_Participante_Endereco ganha Tipo_Alteracao {cadastro_inicial, mudanca_endereco, sucessao_pais, correcao_cadastral} e ID_Pais_Sucessao (opcional, só quando sucessao_pais); o mesmo tratamento vale para Cad_Participante.ID_Pais_Origem. Regra de integridade: uma versão de endereço só pode apontar para um país vigente durante toda a sua janela de vigência — um endereço vigente que aponte para país extinto fica pendente de migração.

V-05 — Cad_Municipio — código IBGE não amarrado ao estado

**Severidade: Crítica** · Onde: Cad_Municipio (Fase 0)

**Base oficial:** Código de município IBGE (7 dígitos = 2 da UF + 4 do município + 1 dígito verificador); Tabela de Órgãos e Municípios (TOM/SIAFI) da Receita

**Situação atual:** Codigo_IBGE e ID_Estado são independentes, sem regra que os ligue: nada impede cadastrar 3550308 (São Paulo) apontando para o estado do Rio de Janeiro. Também não há o código TOM/SIAFI, que é o código de município usado pela Receita no cadastro do CNPJ — o auto-cadastro por consulta à Receita (Origem_Cadastro = auto_receita, já previsto) devolve o município nesse código, e hoje não há como convertê-lo para o IBGE.

**Proposta:** Regra de integridade explícita: os 2 primeiros dígitos de Cad_Municipio.Codigo_IBGE devem ser iguais a Cad_Estado.Codigo_IBGE do estado referenciado, e o dígito verificador deve ser válido. Novo campo Codigo_Siafi (TOM, 4 dígitos). Codigo_IBGE obrigatório só para município brasileiro. Endereço no exterior não cadastra município: segue a regra da NF-e (código 9999999, "EXTERIOR", UF "EX") com campos de texto próprios (ver V-07). Vigência explícita — município criado, instalado ou com nome oficial corrigido.

V-06 — Cad_Estado — sigla e nome no mesmo campo

**Severidade: Alta** · Onde: Cad_Estado (Fase 0)

**Base oficial:** Código de UF do IBGE (2 dígitos); NF-e e SPED usam a sigla

**Situação atual:** "Sigla / Nome" é um campo só, e Codigo_IBGE fica obrigatório inclusive para a divisão administrativa de outro país, que não tem código IBGE.

**Proposta:** Separar Sigla (2 letras) e Nome; Codigo_IBGE obrigatório só para UF brasileira. A região (1 Norte, 2 Nordeste, 3 Sudeste, 4 Sul, 5 Centro-Oeste) é o primeiro dígito do código e não precisa de campo próprio; a regra de alíquota interestadual (7%/12%) já é resolvida pelo Motor de Regras e por Cad_Aliquota.

V-07 — Endereço sem CEP e com campo composto

**Severidade: Crítica** · Onde: Cad_Participante_Endereco, Cad_Empresa_Endereco, Cad_Filial_Endereco (Fase 0); Cad_Local_Estoque_Endereco (Estoque)

**Base oficial:** Leiautes de NF-e, CT-e, NFS-e, eSocial (S-2200) e boleto registrado

**Situação atual:** Nenhum dos quatro endereços tem CEP, obrigatório em todos esses documentos. "Numero / Complemento / Bairro" é um campo só, e a descrição de Logradouro diz "rua, número e complemento", contradizendo a separação. ID_Estado é redundante com ID_Municipio (o estado sai do município) e não há regra de consistência entre os dois. Não há campos para endereço no exterior.

**Proposta:** Mesmo conjunto de campos em todo endereço: Cep (8 posições), Tipo_Logradouro (opcional, Tabela 20 do eSocial), Logradouro, Numero (texto — aceita "S/N"), Complemento, Bairro, ID_Municipio, ID_Pais e, para exterior, Cidade_Exterior, Regiao_Exterior e Codigo_Postal_Exterior. ID_Estado passa a ser derivado do município brasileiro. Decisão D-2 (junto com V-09): quantos cadastros de endereço devem existir.

5\. Duplicidades e sobreposições

Não há nome de entidade repetido entre módulos, nem campo repetido dentro de uma mesma entidade, e todas as 700 FKs apontam para entidades existentes. As duplicidades encontradas são de conceito — o mesmo dado mestre cadastrado em mais de um lugar, contra o princípio de cadastro único do projeto.

V-08 — Dois catálogos de tributos

**Severidade: Alta** · Onde: Cad_Imposto (Fase 0) e domínio tipo_tributo de Cad_Classe_Sistema

**Base oficial:** Princípio de cadastro único

**Situação atual:** Cad_Imposto só é usado por Cad_Aliquota. Cad_Cst, Mov_Apuracao_Tributo_Item e Mov_Credito_Fiscal apontam para o domínio tipo_tributo, que lista os mesmos tributos por outro caminho. Um tributo novo precisaria ser cadastrado duas vezes.

**Proposta:** Um único cadastro: Cad_Imposto, com vigência (V-03), Sigla, Nome, Esfera {federal, estadual, municipal, compartilhado} e Natureza {consumo, renda, folha, patrimonio, outro}. As três FKs para tipo_tributo passam a apontar para Cad_Imposto, e o domínio tipo_tributo é aposentado.

V-09 — Empresa e filial duplicam o cadastro de participante

**Severidade: Alta** · Onde: Cad_Empresa, Cad_Filial e seus endereços/inscrições (Fase 0) × Cad_Participante

**Base oficial:** Princípio de cadastro único; operações intercompany já modeladas em Contabilidade & Fiscal

**Situação atual:** Cad_Empresa e Cad_Filial têm CNPJ, endereço e inscrições próprios. Quando uma empresa do grupo vende para outra, ela precisa existir também como Cad_Participante (cliente/fornecedor), e CNPJ, razão social, endereço e IE ficam cadastrados duas vezes. Cad_Empresa.CNPJ também repete o CNPJ da matriz, que é uma filial — ponto de atenção já registrado nas Notas da Fase 0 e nunca fechado.

**Proposta:** Decisão D-2. Recomendado: Cad_Filial ganha ID_Participante (o próprio estabelecimento é um participante) e os dados cadastrais passam a viver uma vez só, no participante; a matriz é uma filial com Indicador_Matriz. Com isso, Cad_Empresa_Endereco, Cad_Filial_Endereco e as duas tabelas de inscrição da empresa/filial podem ser aposentadas em favor das do participante.

V-10 — Banco em texto livre, em dois lugares

**Severidade: Média** · Onde: Cad_Participante_Dados_Bancarios (Fase 0), Cad_Conta_Bancaria (Tesouraria)

**Base oficial:** Cadastro de instituições do BACEN — código COMPE (3 dígitos) e ISPB (8 dígitos, exigido em PIX e TED)

**Situação atual:** Codigo_Banco é texto livre nas duas entidades; o dígito de agência e de conta só existe em Cad_Conta_Bancaria.

**Proposta:** Novo Cad_Instituicao_Financeira (Codigo_Compe, Codigo_Ispb, Nome, vigência) referenciado pelas duas; Digito_Agencia e Digito_Conta também em Cad_Participante_Dados_Bancarios.

V-11 — Classificação do item em três lugares — e sem a do SPED

**Severidade: Média** · Onde: Cad_Produto_Servico.Tipo_Item (Fase 0), Cad_Produto_Servico_Dados_Producao.Classificacao_Producao (Produção)

**Base oficial:** EFD ICMS/IPI, registro 0200, campo TIPO_ITEM

**Situação atual:** Existem {produto, servico} no cadastro e {materia_prima, intermediario, acabado, maquina_propria} em Produção, mas não o tipo do item exigido pelo SPED: 00 revenda, 01 matéria-prima, 02 embalagem, 03 produto em processo, 04 produto acabado, 05 subproduto, 06 intermediário, 07 uso e consumo, 08 ativo imobilizado, 09 serviços, 10 outros insumos, 99 outras. Sem ele não há registro 0200, Bloco H (inventário) nem Bloco K (produção e estoque).

**Proposta:** Tipo_Item_Sped (domínio oficial, com vigência — a mudança de destinação de um item muda o tipo) em Cad_Produto_Servico. Classificacao_Producao é aposentada, porque passa a ser derivável dele.

V-12 — Cadastro de processo existe só dentro de Folha & RH

**Severidade: Média** · Onde: Cad_Rh_Processo_Administrativo_Judicial (Folha & RH); Cad_Documento_Retencao.Sob_Processo_Judicial (Fase 0)

**Base oficial:** eSocial S-1070; EFD-Reinf R-1070; CTN art. 151

**Situação atual:** O processo só existe para a suspensão de exigibilidade no eSocial. O GED marca "sob processo judicial" com um booleano sem apontar qual processo, e os módulos fiscal, de contratos e de Contas a Pagar/Receber precisariam criar o seu próprio cadastro.

**Proposta:** Generalizar para um cadastro único de processos — ver J-02.

V-13 — Três mecanismos paralelos de escopo de acesso

**Severidade: Média** · Onde: Cad_Estoque_Escopo_Usuario (Estoque), Cad_Rh_Escopo_Usuario (Folha & RH), Cad_Regua_Aprovador_Escopo (Fase 0)

**Base oficial:** Motor de Usuários e Permissões (Fase 0, seção 13)

**Situação atual:** Cada módulo criou a sua própria restrição de acesso por usuário, fora do motor de permissões.

**Proposta:** Avaliar um Cad_Usuario_Escopo genérico (usuário × módulo × tipo de restrição × valor). Não bloqueia a implementação; é simplificação.

V-14 — Entidade aposentada ainda definida como entidade ativa

**Severidade: Média** · Onde: Cad_Estoque_Periodo_Custo_Medio (Estoque)

**Base oficial:** Revisão 10 do Estoque / revisão 37 da Fase 0

**Situação atual:** Foi aposentada e substituída por Cad_Periodo_Fechamento, mas continua com tabela de campos própria — aparece no modelo ER como entidade viva e pode ser implementada por engano.

**Proposta:** Rebaixar para parágrafo histórico, mesmo tratamento já dado a Cad_ClassTrib na Fase 0.

6\. Estrutura e qualidade do dicionário

Achados da varredura automática sobre as 322 entidades — pontos que não mudam regra de negócio, mas impedem uma implementação limpa.

V-15 — 23 campos compostos (dois ou três campos numa linha só)

**Severidade: Alta** · Onde: Fase 0: Cad_Estado, Cad_Unidade_Medida e Cad_Imposto (Sigla / Nome); os 4 endereços (Numero / Complemento / Bairro); Cad_Regua_Faixa (Valor_Min / Valor_Max); Cad_Dimensao_Contabil_Valor (Codigo / Descricao); Cad_Periodo_Fechamento (Ano / Mes); Cad_Documento_Vinculo. Planejamento: Mov_Compromisso_Orcamentario. Compras: Mov_Pedido_Item, Mov_Nota_Fiscal_Entrada (Numero / Serie; Data_Emissao / Data_Entrada), Mov_Pedido_Item_Renegociacao (2), Mov_Devolucao_Compra. Estoque: Mov_Inventario_Nota_Fiscal_Ajuste. CRM & Vendas: Mov_Nota_Fiscal_Saida, Mov_Devolucao_Venda. Expedição: Mov_Expedicao_Trecho. Folha & RH: Mov_Rh_Beneficio_Taxa_Global

**Base oficial:** Regra de modelagem: um campo = uma coluna

**Situação atual:** Cada linha "X / Y" representa dois ou três campos distintos, mas aparece como um só na tabela e no modelo ER.

**Proposta:** Desmembrar cada um em campos próprios. As competências ("Ano / Mes", "Competencia_Ano / Competencia_Mes") passam a ser um único campo Competencia, no mesmo formato em todo o dicionário.

V-16 — 33 entidades sem chave primária declarada

**Severidade: Alta** · Onde: Associativas e extensões 1:1 — ex.: Cad_Participante_Classe, Cad_Usuario_Perfil, Mov_Lancamento_Dimensao, Cad_Produto_Servico_Dados_Produto, Cad_Orcamento_Item_Dimensao, Mov_Pedido_Item_Destinacao, Cad_Rh_Verba_Filial (lista completa no Anexo A)

**Base oficial:** Modelo relacional

**Situação atual:** A chave fica implícita. Em várias associativas com vigência, a combinação dos dois IDs não basta, porque a mesma associação pode se repetir em épocas diferentes.

**Proposta:** Declarar a PK de cada uma: composta nas associativas (ex.: ID_Usuario + ID_Perfil + Vigencia_Inicio) e compartilhada com a entidade-pai nas extensões 1:1 (ex.: Cad_Produto_Servico_Dados_Produto usa ID_Produto_Servico como PK).

V-17 — Mesmo nome de campo com tipos ou significados diferentes

**Severidade: Média** · Onde: Valor, Data_Abertura, Data_Conclusao, Parecer, Base_Calculo, Fonte (vários módulos)

**Base oficial:** Consistência de vocabulário

**Situação atual:** Valor é texto no Motor de Regras e número no resto; Data_Abertura/Data_Conclusao são data/hora em Produção e Portal e só data em Folha & RH; Parecer é texto na avaliação e enumeração no estágio probatório; Base_Calculo é número na folha e enumeração na pensão alimentícia — mesmo nome, significados diferentes.

**Proposta:** Renomear quando o significado difere (ex.: Base_Calculo_Tipo na pensão alimentícia) e padronizar o tipo quando o significado é o mesmo (abertura e conclusão sempre data/hora).

7\. Produto e documento fiscal (NF-e, NFS-e, SPED ICMS/IPI)

Conferidos contra o leiaute da NF-e, o Guia Prático da EFD ICMS/IPI (tabelas 4.1.1 e 4.1.2, registros 0200 e 0220, Blocos H e K), o Convênio ICMS 142/2018 (CEST) e a NFS-e padrão nacional.

V-18 — Cadastro fiscal do produto incompleto para NF-e e SPED

**Severidade: Crítica** · Onde: Cad_Produto_Servico_Dados_Produto (Fase 0)

**Base oficial:** Leiaute NF-e (orig, cEAN, CEST, EXTIPI, código ANP, pesos, unidade tributável); EFD ICMS/IPI registro 0220; Convênio ICMS 142/2018

**Situação atual:** Só unidade de medida e NCM. Faltam: Origem da mercadoria (0 a 8, obrigatória no ICMS de todo item — hoje só citada em texto, embutida no CST); GTIN/código de barras ("SEM GTIN" quando não houver); CEST (7 dígitos, obrigatório em item sujeito a substituição tributária); EX da TIPI (exceção que muda a alíquota de IPI dentro do mesmo NCM); Tipo_Item_Sped (V-11); código ANP (combustível/lubrificante — casa com o Indicador_Combustivel do CFOP da revisão 40); peso líquido e bruto (volumes da NF-e e Expedição); unidade tributável diferente da comercial, com fator de conversão (registro 0220; na exportação a unidade tributável tem de ser a Unidade_Estatistica do NCM).

**Proposta:** Novos campos em Cad_Produto_Servico_Dados_Produto (Origem_Mercadoria, Gtin, Gtin_Tributavel, ID_Cest, ID_Ncm_Ex_Tipi, Codigo_Anp, Peso_Liquido, Peso_Bruto, ID_Unidade_Tributavel); nova Cad_Produto_Servico_Conversao_Unidade (unidade de origem, unidade de destino, fator); novas tabelas oficiais Cad_Cest (código, descrição, segmento, vigência) com Cad_Cest_Ncm (quais NCMs cada CEST cobre) e Cad_Ncm_Ex_Tipi (ID_NCM, Codigo_Ex, Descricao, Aliquota_Ipi, vigência).

V-19 — Nota fiscal sem os atributos de documento exigidos

**Severidade: Crítica** · Onde: Mov_Nota_Fiscal_Entrada/\_Item (Compras), Mov_Nota_Fiscal_Saida/\_Item (CRM & Vendas)

**Base oficial:** EFD ICMS/IPI tabelas 4.1.1 (modelo) e 4.1.2 (situação); leiaute NF-e (finNFe, natOp, modFrete, nItem, vDesc/vFrete/vSeg/vOutro, protocolo)

**Situação atual:** A mesma entidade recebe NF-e, CT-e de frete e NFS-e de serviço tomado sem distinguir o modelo. A situação se resume a lançada/recusada/cancelada, sem denegado, inutilizado, complementar ou extemporâneo. Não há finalidade (normal, complementar, ajuste, devolução), natureza da operação, protocolo de autorização (saída), modalidade de frete nem data/hora de saída ou entrada. No item: não há número sequencial nem o rateio de desconto, frete, seguro e outras despesas, que entram na base de cálculo.

**Proposta:** Incluir nos dois lados, simetricamente (padrão já adotado entre Compras e CRM & Vendas): ID_Modelo_Documento, Serie e Numero separados (V-15), Situacao_Documento (tabela 4.1.2), Finalidade, Natureza_Operacao, Protocolo_Autorizacao e Data_Hora_Autorizacao, Modalidade_Frete, Data_Hora_Saida_Entrada; no item, Numero_Item, Valor_Desconto, Valor_Frete, Valor_Seguro, Valor_Outras_Despesas e o snapshot de Origem/CEST/GTIN/EX TIPI/cBenef — mesmo princípio de snapshot já aplicado a NCM e NBS.

V-20 — Serviço sem o Código de Tributação Nacional da NFS-e

**Severidade: Alta** · Onde: Cad_Produto_Servico_Dados_Servico (Fase 0); itens de nota

**Base oficial:** NFS-e padrão nacional (obrigatória desde janeiro de 2026) — cTribNac, com base na lista da LC 116/2003

**Situação atual:** Há o NBS (nacional) e o Codigo_Servico_Municipal (por município, que corresponde ao código municipal complementar), mas não o Código de Tributação Nacional, que é o enquadramento do serviço na lista da LC 116 exigido pela NFS-e nacional.

**Proposta:** Nova Cad_Servico_Tributacao_Nacional (código, descrição, item/subitem da LC 116, vigência) + FK em Cad_Produto_Servico_Dados_Servico + snapshot nos itens de nota.

V-21 — Participante e emitente sem os dados fiscais de inscrição e regime

**Severidade: Alta** · Onde: Cad_Participante (Fase 0); Cad_Empresa/Cad_Filial

**Base oficial:** Leiaute NF-e (IE e indIEDest do destinatário, IM, ISUF, CRT e IEST do emitente)

**Situação atual:** O participante não tem Inscrição Estadual, o indicador da IE (1 contribuinte, 2 isento, 9 não contribuinte — que decide DIFAL e CFOP), Inscrição Municipal (tomador na NFS-e), inscrição SUFRAMA (hoje só há o número de processo por item), nome fantasia nem indicador de consumidor final. A empresa não tem o CRT (1 Simples, 2 Simples com excesso de sublimite, 3 regime normal, 4 MEI) nem o próprio regime tributário — Regime_Tributario existe só no participante. Também não há a IE de substituto tributário em outras UFs.

**Proposta:** Nova Cad_Participante_Inscricao (IE, indicador da IE, IM, SUFRAMA, por UF, com vigência — espelho de Cad_Filial_Inscricao) e Nome_Fantasia/Consumidor_Final no participante. Regime e CRT da empresa com vigência — resolvidos pela V-09 (a filial é um participante) ou por campo próprio. IE de substituto (IEST) por UF em Cad_Filial_Inscricao.

8\. Tributos e apuração

Conferidos contra as tabelas de CST/CSOSN, o leiaute da NF-e (DIFAL, FCP, cBenef, cEnq), o Guia Prático da EFD-Contribuições e a legislação de IRPJ/CSLL (incluindo a LC 224/2025).

V-22 — CST sem CSOSN e sem direção de uso

**Severidade: Crítica** · Onde: Cad_Cst (Contabilidade & Fiscal)

**Base oficial:** Tabela B — CSOSN (Simples Nacional); tabelas de CST de IPI e PIS/COFINS (faixas distintas para entrada e saída)

**Situação atual:** Faltam os códigos CSOSN (101, 102, 103, 201, 202, 203, 300, 400, 500, 900): uma nota de fornecedor do Simples não tem onde apontar. A origem da mercadoria (Tabela A) está embutida no texto do CST do ICMS em vez de ser um atributo do item. O CST de IPI e o de PIS/COFINS têm faixas diferentes para entrada e saída, e o cadastro não sabe disso.

**Proposta:** Cad_Cst ganha Aplicacao {entrada, saida, ambas}; o CSOSN entra no mesmo cadastro como tabela própria (Fonte_Publicacao = Comitê Gestor do Simples Nacional/CONFAZ); a origem vai para o produto e para o item de nota (V-18/V-19).

V-23 — ICMS DIFAL e Fundo de Combate à Pobreza inexistentes

**Severidade: Crítica** · Onde: Mov_Apuracao_Tributo_Item (Contabilidade & Fiscal); itens de nota de saída

**Base oficial:** EC 87/2015 e LC 190/2022 (DIFAL); leiaute NF-e (vICMSUFDest, vFCPUFDest, vFCP, vFCPST); EFD ICMS/IPI registro E300

**Situação atual:** Nenhuma menção a DIFAL ou FCP no dicionário. Venda a não contribuinte de outra UF gera ICMS de partilha para a UF de destino, e várias UFs cobram o FCP (até 2%), com campos próprios na NF-e e apuração separada por UF no SPED.

**Proposta:** Mov_Apuracao_Tributo_Item ganha os componentes de DIFAL (base e alíquota da UF de destino, valores da UF de destino e de origem) e de FCP (próprio, ST e destino), e a apuração passa a ser por UF de destino quando houver DIFAL. As alíquotas de FCP por UF ficam no Motor de Regras/Cad_Aliquota.

V-24 — Códigos complementares obrigatórios da NF-e

**Severidade: Alta** · Onde: Mov_Apuracao_Tributo_Item; itens de nota

**Base oficial:** cBenef (código de benefício fiscal do ICMS, tabela por UF); cEnq (Código de Enquadramento Legal do IPI); motDesICMS; modBC/modBCST

**Situação atual:** Valor_Desonerado existe, mas não o motivo da desoneração. Não há o código de benefício fiscal exigido por várias UFs quando o CST indica isenção, redução ou diferimento, nem o enquadramento legal do IPI (3 dígitos), nem a modalidade de determinação da base de cálculo do ICMS e do ICMS-ST.

**Proposta:** Nova Cad_Beneficio_Fiscal_Icms (UF, código, descrição, CSTs permitidos, vigência) e domínios oficiais para enquadramento do IPI, motivo de desoneração e modalidade de base de cálculo, com FKs em Mov_Apuracao_Tributo_Item.

V-25 — EFD-Contribuições sem as tabelas de natureza

**Severidade: Alta** · Onde: Mov_Apuracao_Tributo_Item (PIS/COFINS)

**Base oficial:** Guia Prático da EFD-Contribuições — tabelas 4.3.5 (contribuição social), 4.3.6 (tipo de crédito), 4.3.7 (base de cálculo do crédito), 4.3.10 a 4.3.17 (natureza da receita)

**Situação atual:** Nenhuma dessas tabelas existe. A natureza da receita é obrigatória para receita com CST 04 a 09 (monofásica, alíquota zero, suspensão, não incidência); a natureza da base do crédito, para todo crédito tomado.

**Proposta:** Domínios oficiais + FKs no item de apuração de PIS/COFINS. São necessárias até a extinção de PIS/COFINS em 2027 e depois dela, para retificar períodos passados dentro do prazo de decadência de 5 anos.

V-26 — IRPJ e CSLL não modelados

**Severidade: Crítica** · Onde: Contabilidade & Fiscal

**Base oficial:** Lucro Real (e-LALUR/e-LACS), Lucro Presumido, LC 224/2025, ECF (blocos L, M, N, P)

**Situação atual:** Não há estrutura para o Lucro Real — Parte A (adições e exclusões), Parte B (prejuízo fiscal e base negativa com trava de 30%), estimativas mensais/balancete de suspensão ou redução, adicional de 10% — nem para o Lucro Presumido, com percentuais de presunção por atividade e apuração trimestral. A LC 224/2025 aumentou em 10% a presunção sobre a receita acima de R\$ 5 milhões, e há liminares suspendendo a regra em alguns casos (ver J-02). A ECF depende disso.

**Proposta:** Nova seção em Contabilidade & Fiscal: Cad_Empresa_Regime_Irpj (vigência anual — real, presumido ou arbitrado; apuração trimestral ou anual), Cad_Percentual_Presuncao (atividade, IRPJ, CSLL, faixa de receita, vigência), Cad_Lalur_Conta_Parte_B, Mov_Lalur_Lancamento_Parte_A, Mov_Lalur_Parte_B_Saldo e Mov_Apuracao_Irpj_Csll.

9\. SPED contábil, ECF e EFD-Reinf

Conferidos contra os leiautes da ECD (registros I050 e J930), da ECF (registro Y600) e da EFD-Reinf (série R-4000, R-2010/R-2020, R-1070).

V-27 — ECD — natureza da conta e signatários

**Severidade: Alta** · Onde: Cad_Conta_Contabil, Cad_Empresa_Responsavel (Fase 0)

**Base oficial:** ECD registro I050 (COD_NAT: 01 ativo, 02 passivo, 03 PL, 04 resultado, 05 compensação, 09 outras); registro J930 (signatários)

**Situação atual:** Natureza da conta não prevê contas de compensação nem "outras", e o mapeamento para o COD_NAT não é explícito. Cad_Empresa_Responsavel não tem o código de qualificação do assinante (ex.: 203 diretor, 205 administrador, 309 procurador, 900 contador, 920 auditor independente), a UF do CRC nem os dados da certidão de regularidade profissional, e não prevê o papel de auditor independente — obrigatório na ECD de sociedade de grande porte.

**Proposta:** Natureza ganha compensacao e outras, com mapeamento explícito para COD_NAT. Cad_Empresa_Responsavel ganha Codigo_Qualificacao_Assinante, Uf_Crc e os dados da certidão, e Tipo_Papel ganha auditor_independente.

V-28 — ECF — quadro societário incompleto

**Severidade: Alta** · Onde: Cad_Empresa_Socio (Fase 0)

**Base oficial:** ECF registro Y600; Quadro de Sócios e Administradores (QSA) da Receita

**Situação atual:** Faltam a qualificação do sócio (tabela da Receita), o percentual do capital votante (separado do total), o representante legal (sócio estrangeiro ou menor) e os valores pagos a cada sócio no ano — pró-labore, lucros e dividendos, juros sobre capital próprio e IR retido —, todos exigidos no Y600.

**Proposta:** Campos novos em Cad_Empresa_Socio; os valores pagos saem de Mov_Distribuicao_Lucro (J-05) e da folha (pró-labore).

V-29 — EFD-Reinf — retenção sem natureza do rendimento

**Severidade: Crítica** · Onde: Mov_Titulo_Retencao (Contabilidade & Fiscal)

**Base oficial:** EFD-Reinf Tabela 01 — Natureza de Rendimentos (obrigatória nos eventos R-4010/R-4020 desde 2023, com a extinção da DIRF); R-2010/R-2020 (Tabela 06 — tipo de serviço); R-1070

**Situação atual:** A retenção guarda tipo e valor, mas não a natureza do rendimento (código de 5 dígitos), a base de cálculo, a alíquota aplicada, o código de receita do DARF, a data do fato gerador nem o processo que suspende a retenção. A retenção de INSS sobre cessão de mão de obra precisa do tipo de serviço e do CNO quando for obra.

**Proposta:** Campos novos em Mov_Titulo_Retencao + nova Cad_Natureza_Rendimento (código, descrição, códigos de receita associados, vigência) + vínculo com o cadastro de processos (J-02).

10\. Folha e eSocial

Conferidos contra o leiaute S-1.3 do eSocial (S-1005, S-1010, S-1020, S-2200, S-2500/S-2501) e a Lei 15.270/2025.

V-30 — Tabelas progressivas de INSS e IRRF inexistentes

**Severidade: Crítica** · Onde: Folha & RH

**Base oficial:** Tabela progressiva do INSS; tabela do IRRF; Lei 15.270/2025 (redução do IR mensal a partir de janeiro de 2026)

**Situação atual:** Só existem Cad_Rh_Salario_Minimo e Cad_Rh_Limite_Renda_Dependente_Irrf. As faixas do INSS e do IRRF — parcela a deduzir, dedução por dependente, desconto simplificado e, desde janeiro de 2026, a redução da Lei 15.270/2025 (que zera o imposto até R\$ 5.000 mensais e reduz gradualmente até R\$ 7.350) — ficam como fórmula livre em Cad_Rh_Verba, sem vigência nem histórico.

**Proposta:** Cad_Rh_Tabela_Progressiva (tipo {inss, irrf}, vigência) + Cad_Rh_Tabela_Progressiva_Faixa (limite, alíquota, parcela a deduzir) + Cad_Rh_Parametro_Irrf (dedução por dependente, desconto simplificado, parâmetros da redução, vigência).

V-31 — S-1010 — incidências da rubrica em booleanos

**Severidade: Crítica** · Onde: Cad_Rh_Verba (Folha & RH)

**Base oficial:** eSocial S-1010: codIncCP, codIncIRRF, codIncFGTS, natRubr (Tabela 3), tpRubr

**Situação atual:** Incide_Inss, Incide_Fgts e Incide_Irrf são booleanos, mas o eSocial exige códigos de incidência que distinguem a base — mensal, 13º, férias, rescisória, salário-maternidade, isenções. O Tipo não prevê "informativa dedutora".

**Proposta:** Substituir os três booleanos por FKs para os domínios oficiais de incidência (os booleanos passam a ser derivados) e incluir informativa_dedutora em Tipo.

V-32 — S-1005 e S-1020 — estabelecimento e lotação tributária

**Severidade: Crítica** · Onde: Folha & RH / Cad_Filial

**Base oficial:** eSocial S-1005 (CNAE preponderante, RAT, FAP) e S-1020 (FPAS, código de terceiros, tipo de lotação)

**Situação atual:** Não existem. Sem eles não há cálculo correto da contribuição patronal, da DCTFWeb nem do FGTS Digital.

**Proposta:** Cad_Rh_Estabelecimento_Esocial (ID_Filial, vigência, CNAE preponderante, alíquota RAT, FAP, CNO/CAEPF quando obra ou produtor rural) + Cad_Rh_Lotacao_Tributaria (código, tipo, FPAS, terceiros, vigência) + FK de lotação no histórico do vínculo.

V-33 — S-2200 — dados pessoais do trabalhador

**Severidade: Alta** · Onde: Cad_Participante (Fase 0)

**Base oficial:** eSocial S-2200 (nascimento, países, estado civil, grau de instrução, nome social, deficiência); Lei 8.213/1991, art. 93 (cota)

**Situação atual:** Data de nascimento só existe para dependente. Não há país de nascimento, nacionalidade, estado civil, grau de instrução, nome social, informação de deficiência (tipos, reabilitado, preenche cota) nem dados de trabalhador estrangeiro.

**Proposta:** Cad_Participante_Dados_Pessoa_Fisica (extensão com vigência). Deficiência é dado sensível: base legal de cumprimento de obrigação legal (LGPD art. 11, II, a) e acesso restrito (J-03).

V-34 — S-2500/S-2501 — processo trabalhista

**Severidade: Alta** · Onde: Folha & RH

**Base oficial:** eSocial S-2500 e S-2501 (obrigatórios desde 2023 para decisões e acordos em reclamatória)

**Situação atual:** Não há estrutura: a reclamatória com decisão ou acordo exige enviar a remuneração reconhecida, o período e os tributos decorrentes.

**Proposta:** Dentro do cadastro de processos (J-02), com as entidades de valores do processo trabalhista no módulo de Folha & RH.

11\. Aspectos jurídicos

Análise das lacunas legais do dicionário como um todo. Não é parecer jurídico: os pontos devem ser confirmados pelo jurídico e pelo contador responsável antes da implementação.

J-01 — CNPJ alfanumérico — já em vigor

**Severidade: Crítica** · Onde: Cad_Participante.CNPJ_Raiz, Cad_Filial.CNPJ, Chave_Acesso (todas as notas), Tipo_Chave_Pix, Sindicato_Cnpj e demais campos de CNPJ

**Base oficial:** IN RFB 2.229/2024, atualizada pela IN RFB 2.333/2026 — primeiros CNPJs alfanuméricos emitidos em 31/07/2026

**Situação atual:** Os novos CNPJs têm letras nas 12 primeiras posições (os 2 dígitos verificadores continuam numéricos; os CNPJs existentes não mudam). O dicionário descreve CNPJ_Raiz como "os 8 primeiros dígitos", a raiz da filial como "8 primeiros dígitos" e a chave de acesso como "44 dígitos" — e a chave incorpora o CNPJ do emitente. Um fornecedor ou cliente novo, com CNPJ alfanumérico, não passaria na regra descrita hoje.

**Proposta:** Todo CNPJ como texto alfanumérico de 14 posições sem máscara; CNPJ_Raiz = 8 primeiros caracteres; regra de validação do novo cálculo de dígito verificador (valor de cada caractere = código ASCII − 48); chave de acesso como texto de 44 caracteres.

J-02 — Processos judiciais e administrativos (contencioso)

**Severidade: Crítica** · Onde: Não existe cadastro transversal (hoje só Cad_Rh_Processo_Administrativo_Judicial)

**Base oficial:** eSocial S-1070, S-2500/S-2501; EFD-Reinf R-1070; CTN art. 151 (suspensão de exigibilidade); CPC 25 (provisões e contingências); Resolução CNJ 65/2008 (numeração única)

**Situação atual:** Faltam: suspensão de tributo por liminar ou depósito (ex.: liminares contra a LC 224/2025), provisão e divulgação de contingências com prognóstico provável/possível/remoto, depósitos judiciais e garantias, e o vínculo do documento sob litígio com o processo.

**Proposta:** Decisão D-3. Cad_Processo (número no padrão CNJ de 20 dígitos ou número administrativo; esfera; área {trabalhista, tributario, civel, consumidor, ambiental, previdenciario, outro}; órgão, vara ou tribunal; polo ativo ou passivo; objeto; valor da causa; datas; status) + Cad_Processo_Parte, Cad_Processo_Advogado (OAB), Mov_Processo_Andamento, Mov_Processo_Prognostico (com vigência — o prognóstico e o valor estimado mudam; a provisão contábil sai por Mov_Lote_Lancamento), Mov_Processo_Deposito_Garantia (depósito judicial, penhora, seguro-garantia, fiança) e Cad_Processo_Suspensao_Tributo (tributo, código de suspensão, período). A entidade de RH e o GED passam a referenciar esse cadastro.

J-03 — LGPD além do recrutamento

**Severidade: Alta** · Onde: Hoje só Cad_Pre_Cadastro (candidato)

**Base oficial:** LGPD arts. 7º, 11, 18, 37, 41 e 48; Resolução CD/ANPD 15/2024 (comunicação de incidente em 3 dias úteis)

**Situação atual:** Faltam o registro das operações de tratamento, com finalidade e base legal; o encarregado; o atendimento aos direitos do titular (pedido, prazo, resposta); o registro de incidentes e a comunicação à ANPD; o consentimento fora do recrutamento (ex.: Portal do Cliente); e a classificação de dado sensível (saúde/ASO, biometria do ponto, raça/cor, deficiência) para restringir acesso.

**Proposta:** Cad_Lgpd_Tratamento, Mov_Lgpd_Solicitacao_Titular, Mov_Lgpd_Incidente e Mov_Lgpd_Consentimento (generalizando os campos do candidato); encarregado como novo Tipo_Papel em Cad_Empresa_Responsavel.

J-04 — Certificados digitais e procurações

**Severidade: Alta** · Onde: Não existem

**Base oficial:** ICP-Brasil (NF-e, SPED, eSocial, Reinf, DCTFWeb, integração bancária); procurações eletrônicas do e-CAC

**Situação atual:** Toda transmissão fiscal depende de certificado (e-CNPJ/e-CPF, A1/A3) com validade; o procurador de Cad_Empresa_Responsavel não tem poderes nem prazo registrados.

**Proposta:** Cad_Certificado_Digital (titular, tipo, validade, uso, local de guarda) com alerta de vencimento, e Cad_Procuracao (outorgante, outorgado, poderes, vigência, documento no GED).

J-05 — Societário e distribuição de lucros (Lei 15.270/2025)

**Severidade: Alta** · Onde: Cad_Empresa, Cad_Empresa_Socio (Fase 0)

**Base oficial:** Lei 15.270/2025; ECF Y600; EFD-Reinf; registro de atos na Junta Comercial

**Situação atual:** Não há capital social (subscrito/integralizado), atos societários (alteração contratual/ata com arquivamento na Junta) nem registro de distribuição de lucros. Desde 2026, a Lei 15.270/2025 retém 10% de IRRF sobre dividendos pagos por uma mesma empresa a uma mesma pessoa física acima de R\$ 50 mil no mês, com transição para lucros de até 2025 deliberados até 31/12/2025 (isentos se pagos até 2028) e 10% também para beneficiário no exterior. Sem estrutura, não há como acumular por beneficiário e mês nem marcar o lucro de transição.

**Proposta:** Capital social com vigência em Cad_Empresa; Mov_Ato_Societario (tipo, data, número e data de arquivamento na Junta, documento no GED); Mov_Distribuicao_Lucro (data de deliberação, período do lucro, tipo {dividendo, jcp, antecipacao}, Lucro_Regime_Transicao) + Mov_Distribuicao_Lucro_Socio (valor, IRRF, natureza do rendimento para a Reinf). Alíquotas com vigência, porque a legislação mudou recentemente.

J-06 — Contratos sem garantias, penalidades e forma de assinatura

**Severidade: Média** · Onde: Cad_Gestao_Contrato (Gestão de Contratos)

**Base oficial:** Lei 14.063/2020 (assinatura eletrônica); CPC art. 784, III e §4º (título executivo — testemunhas dispensadas com assinatura eletrônica verificada)

**Situação atual:** Não há garantias (caução, fiança bancária, seguro-garantia), penalidades/multas, condições de rescisão, aviso de denúncia e renovação automática, foro nem forma de assinatura.

**Proposta:** Cad_Gestao_Contrato_Garantia (tipo, valor, vencimento, emissor), Cad_Gestao_Contrato_Penalidade (gatilho, percentual ou valor) e campos no cabeçalho: Forma_Assinatura, Renovacao_Automatica, Prazo_Aviso_Denuncia_Dias, Foro.

J-07 — Prazo de guarda sem marco inicial

**Severidade: Média** · Onde: Cad_Documento_Classe (GED, Fase 0)

**Base oficial:** CTN art. 173, I (fiscal: a partir do 1º dia do exercício seguinte); NR-7 (prontuário ocupacional: 20 anos após o desligamento); PPP e laudos ambientais

**Situação atual:** Retencao_Padrao_Anos existe, mas não diz a partir de quando se conta — e cada legislação conta de um marco diferente.

**Proposta:** Marco_Inicial_Retencao {data_documento, inicio_exercicio_seguinte, desligamento, encerramento_contrato, encerramento_processo} + tabela de prazos sugeridos nas Notas do GED.

12\. Decisões Pendentes para Alberto

As propostas acima dependem de quatro decisões estruturais. A quinta linha é uma premissa que será adotada, salvo objeção.

|                                                                     |                                                                                                                                                                                                                                                                                                                                                                               |            |
|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| **Decisão**                                                         | **Opções**                                                                                                                                                                                                                                                                                                                                                                    | **Status** |
| **D-1 — Vigência física (V-02)**                                    | Recomendado: par identidade + versão (Cad_X + Cad_X_Versao). Alternativa: chave primária composta (ID_X + Vigencia_Inicio), com FKs apontando para a versão exata.                                                                                                                                                                                                            | *decidir*  |
| **D-2 — Empresa/filial como participante e endereços (V-07, V-09)** | Recomendado: a filial vira um Cad_Participante; restam só Cad_Participante_Endereco e Cad_Local_Estoque_Endereco, padronizados. Alternativa: manter os 4 endereços, com o mesmo conjunto de campos.                                                                                                                                                                           | *decidir*  |
| **D-3 — Onde vive o cadastro de processos (J-02)**                  | Opção A: transversal na Fase 0 (usado por RH, fiscal, Reinf, GED e contratos). Opção B: novo módulo Jurídico, com documento próprio (andamentos, prazos, advogados, provisões).                                                                                                                                                                                               | *decidir*  |
| **D-4 — Forma da consolidação**                                     | Recomendado: em 3 blocos — (1) fundação: vigência, geografia, endereço, duplicidades, estrutura, CNPJ alfanumérico; (2) fiscal: produto, nota, tributos, SPED, Reinf, IRPJ/CSLL; (3) folha e jurídico: eSocial, tabelas progressivas, processos, LGPD, societário, contratos. Alternativa: tudo de uma vez.                                                                   | *decidir*  |
| **— — Tabelas oficiais simples**                                    | Premissa adotada, salvo objeção: tabela de código + descrição sem atributo próprio (ex.: situação do documento, incidências do eSocial, natureza da receita) entra como domínio de Cad_Classe_Sistema, que já tem vigência; tabela com atributos ou relações próprias (CEST, EX TIPI, instituição financeira, benefício fiscal por UF, natureza do rendimento) vira entidade. | *premissa* |

13\. Proposta de Consolidação

Recomendação: consolidar em três blocos, nesta ordem, porque o segundo e o terceiro dependem da fundação (vigência explícita, chave de versão, cadastro único de participante e CNPJ alfanumérico).

- Bloco 1 — Fundação (Fase 0 revisão 41 e modelo ER): V-01 a V-17 (incluindo V-04a) e J-01 — vigência explícita e chave de versão, país/estado/município/endereço, cadastros duplicados, campos compostos, chaves primárias, tipos, entidade aposentada, CNPJ alfanumérico. Reflexo leve em Estoque, Compras, CRM & Vendas, Expedição, Tesouraria, Planejamento e Folha & RH (campos compostos e referências renomeadas).

- Bloco 2 — Fiscal (Fase 0, Compras, CRM & Vendas, Estoque, Produção, Contabilidade & Fiscal, Contas a Pagar/Receber): V-18 a V-29 — cadastro fiscal do produto, atributos do documento, NFS-e nacional, inscrições do participante, CST/CSOSN, DIFAL/FCP, códigos complementares, EFD-Contribuições, IRPJ/CSLL, ECD, ECF e EFD-Reinf.

- Bloco 3 — Folha e Jurídico (Folha & RH, Gestão de Contratos, Fase 0 e, se a decisão D-3 for pelo módulo próprio, um novo documento Jurídico): V-30 a V-34 e J-02 a J-07 — tabelas progressivas, incidências, estabelecimento e lotação, dados pessoais, processo trabalhista, processos, LGPD, certificados e procurações, societário e dividendos, contratos, prazos de guarda.

*Em cada bloco, o ritual de sempre: as entidades novas e os campos são desenhados em detalhe, apresentados para confirmação e só entram nos documentos quando Alberto disser "consolidar". O modelo ER é regerado ao fim de cada bloco.*

13.1. Situação da Consolidação (atualizada em 01/10/2026)

A proposta original previa três blocos de consolidação. Ao longo da
execução, o trabalho de EFD-Reinf e do cadastro do empregador no eSocial
(Bloco 4) e o de MIT, DCTFWeb e recolhimento dos tributos federais
(Bloco 5) foram tratados em blocos próprios. Os cinco blocos estão
consolidados, cada um com o seu documento de desenho e o seu histórico
de decisões:

| **Bloco** | **Escopo** | **Desenho (doc.)** | **Histórico (doc.)** | **Revisões** |
|---|---|---|---|---|
| **1 --- Fundação** | Vigência, geografia, endereço, duplicidades e estrutura. | 16 | 17 | Fase 0 revisão 41; Contas a Pagar/Receber 11 |
| **2 --- Fiscal** | Cadastro fiscal do produto, tributos, IRPJ, CSLL, LALUR, tabelas fiscais. | 18 | 19 | Fase 0 revisões 43 e 44; Contabilidade & Fiscal 15 e 16 |
| **3 --- Folha e Jurídico** | Folha & RH, Gestão de Contratos e o módulo Jurídico. | 20 (módulo: 21) | 22 | Fase 0 revisão 45; Folha & RH 16; Contabilidade & Fiscal 17; Contas a Pagar/Receber 12; Jurídico 1 |
| **4 --- EFD-Reinf e S-1000** | Ente federativo responsável, cadastro do empregador no eSocial e os 23 eventos da EFD-Reinf. | 23 | 24 | Fase 0 revisão 46; Folha & RH 17; Contabilidade & Fiscal 18; Jurídico 2; Compras 19; CRM & Vendas 14 |
| **5 --- MIT, DCTFWeb e recolhimento** | Calendário, códigos de receita, vencimentos, totalizadores do eSocial, MIT, DCTFWeb, título a pagar, retenções, SISTAD e PER/DCOMP. | 25 (pendências: 26) | 27 | Fase 0 revisão 47; Folha & RH 18; Contabilidade & Fiscal 19; Contas a Pagar/Receber 13 |

Os números das colunas "Desenho" e "Histórico" são os dos documentos na
pasta documentos/. O modelo entidade-relacional (documentos modelo-er)
acompanha cada bloco. Em aprovação, fora dos cinco blocos: o desenho dos
ajustes da Folha trazidos pela NT 07/2026 do eSocial (documento 28).

14\. Pendências para Definição Futura (Blocos 4 e 5)

14.1. Como Usar Este Documento

Cada pendência tem um identificador (P-01 em diante), que não muda.
Quando uma pendência for resolvida, ela não é apagada: ganha a data, a
decisão e o documento em que foi aplicada, e passa para a seção 14.10. As
seções 14.3 a 14.6 separam as pendências por quem ou o que as destrava, para
que a equipe saiba a quem cobrar:

-   **Primeiro XML real da DCTFWeb (seção 14.3):** nenhum manual responde;
    só o arquivo devolvido pela Receita. Oito pendências, todas de
    formato ou de significado de código.
-   **Contador (seção 14.4):** valores legais, prazos e interpretações.
    Entram como dados provisórios, com Situacao_Dado e a aprovação do
    Bloco 3.
-   **Decisão do Alberto (seção 14.5):** escolhas de arquitetura e de
    escopo.
-   **Material ou dado externo (seção 14.6):** documentos oficiais que
    faltam, estão defasados ou têm erro.
-   **Limitações assumidas (seção 14.7), ajustes da Folha (seção 14.8) e ações
    da equipe (seção 14.9).**

14.2. Resumo


| **Grupo** | **Pendências** | **Bloqueia a consolidação?** |
|---|---|---|
| **Primeiro XML real da DCTFWeb** | *P-01 a P-06, P-08 e P-09* | *Não: o desenho guarda o valor bruto e resolve depois.* |
| **Contador** | *P-10 a P-14, P-31 e P-32* | *Não: carga provisória.* |
| **Decisão do Alberto** | *P-18 e P-19* | *Não: cada uma tem tratamento provisório. P-15 a P-17 e P-33 a P-37 foram decididas em 01/10/2026.* |
| **Material ou dado externo** | *P-20 a P-24* | *Não.* |
| **Limitações assumidas** | *P-25 a P-27* | *Não.* |
| **Ajustes da Folha (NT 07/2026)** | *P-28 e P-38 a P-42* | *Não, mas há datas de vigência próximas (seção 8).* |
| **Ações da equipe** | *P-29 e P-30* | *Não.* |


14.3. Dependem do Primeiro XML Real da DCTFWeb

O XSD de saída da DCTFWeb (08/08/2025) dá o tipo e o tamanho de cada
campo, mas não o significado de vários códigos nem o formato dos
valores. A primeira declaração real importada fecha este grupo inteiro.
Até lá, o ERP guarda o valor bruto como veio e a interpretação fica
opcional.


| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-01** | Nomes dos códigos de categoria. O XSD tem sete códigos (40, 41, 44, 45, 46, 50 e 51) e o manual sete categorias (Geral, Geral PF, 13º salário, 13º salário PF, Espetáculo Desportivo, Aferição e Reclamatória). Uma lista recebida de fora do manual dá outros nomes (inclui "Mudança de Regime" e "Extinção/Fusão/Cisão/Incorporação" e dispensa as duas de pessoa física) e não foi adotada. | O XML real, ou a fonte oficial da lista recebida. | O domínio categoria_dctfweb guarda só os sete códigos; a correspondência com os nomes fica vazia. |
| **P-02** | Tipo de declaração. O XSD exige indRetificacao com valor 1, 2 ou 3; foi informado que na original o campo vai em branco. Um vazio não passa no XSD. Também não se sabe qual dos três valores é retificadora e qual é exclusão. | Um XML de original, um de retificação e um de exclusão. | Indicador_Retificacao guarda o valor bruto e aceita vazio (tratado como original); Tipo é derivado. |
| **P-03** | Formato dos períodos no XML de saída da DCTFWeb. O eSocial (AAAA-MM, 7 posições) e a Reinf (AAAA-MM) têm o formato fixado nos esquemas deles. No esquema da DCTFWeb, perApuracao e paDarf são texto de até 8 posições (AAAA-MM cabe) e paDebito tem exatamente 8 (AAAA-MM não cabe); AAAA-MM-DD (10) não cabe em nenhum. O paDebito está nas apurações de débito, nas suspensões, nas compensações, nos parcelamentos e nos créditos tributários apurados; as datas do mesmo esquema são AAAAMMDD (8 dígitos), e a hipótese é que o paDebito siga esse formato. Há ainda uma inversão aparente no PerfilDarf (A510) de dois dos blocos de declaração: paDarf tem o tipo de 8 posições exatas e paDebito o de até 8, o contrário do A500. O formato exato por categoria e por periodicidade só se vê no XML. | Os três campos em declarações de categorias e periodicidades diferentes. | A importação aceita AAAA-MM, AAAAMM, MM/AAAA e AAAAMMDD, converte para competência e guarda o texto bruto no XML. |
| **P-04** | Estrutura do número do DARF (numDarf, texto de até 17 posições). Nenhum manual lido publica a estrutura interna. | Um DARF real e a norma de numeração da Receita, se houver. | O ERP não interpreta o número, só o guarda e o encadeia (SISTAD). |
| **P-05** | Tabela de municípios dos campos de 4 dígitos (codMunicipioDebito, codMunicipio, cadMunicipio). Duas leituras cabem: o miolo de 4 dígitos do IBGE (dígitos 3 a 6, que só identifica o município com a UF) ou o código SIAFI. | A primeira importação: o cadMunicipio e o cadUf do XML têm de bater com o município da matriz. | Código bruto guardado; ID_Municipio_Debito opcional; a regra que casar é registrada. |
| **P-06** | Valores 1 e 2 de autorAcao (autor da ação na suspensão): qual é o contribuinte e qual é o terceiro. | Um XML com suspensão judicial de cada tipo. | Campo guardado como valor_1 e valor_2; o Jurídico não é afetado. |
| **P-08** | DCTFWeb de Espetáculo Desportivo (diária, origem na Reinf): a estrutura está prevista, mas nunca foi testada com XML real. | Um XML de espetáculo, se a Mlegate algum dia o tiver. | Categoria e prazo previstos; sem lógica própria. |
| **P-09** | Código de receita no XML é numérico de 6 dígitos, o que perde os zeros à esquerda (022012 vira 22012). O mesmo problema da planilha do Anexo I da Reinf. | Confirmar no XML real como o código vem escrito. | A importação completa o código com zeros até 6 posições. |


14.4. Dependem do Contador

Todos entram como dados provisórios, pelo mecanismo do Bloco 3
(Situacao_Dado e ID_Instancia_Aprovacao, área de aprovação de dado
legal). O contador valida na tela, sem mudar o dicionário.


| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-10** | Vencimentos por periodicidade que ficaram sem valor: IRRF diário, decendial, quinzenal e semanal, IOF, CIDE e demais. Também a confirmar: PIS/Cofins das instituições financeiras (dia 20, provavelmente) e as exceções do IPI por produto. | Tabela de vencimentos validada pelo contador. | Cad_Regra_Vencimento com os valores iniciais da seção 3.3 do desenho; as linhas sem valor ficam sem previsão e geram pendência. |
| **P-11** | Valores iniciais já levantados que o contador precisa confirmar: contribuição previdenciária dia 20; PIS/Pasep e Cofins dia 25; IPI dia 25; IRPJ e CSLL no último dia útil do mês seguinte (e quotas); FGTS Digital dia 7; DAS dia 20 com prorrogação. Só o dia 20 da contribuição previdenciária está confirmado em manual. | Validação do contador. | Carga provisória. |
| **P-12** | Percentuais de retenção (11%, 3,5%, 4%, 3% e 2%), alíquotas de CP, RAT, Senar e CPRB e prazos da Reinf (Bloco 4). | Validação do contador. | Parâmetros com vigência, provisórios. |
| **P-13** | Interpretação da classificação tributária 85 do R-4020. O Anexo I lista 217 pares Sim e Não por natureza e tributo; o ERP escolhe a linha pela classificação do declarante. Isso é dedução do padrão do Anexo I e da regra do eSocial que restringe a 85 à administração pública; o Manual não a explica em texto. | Confirmação do contador de que a leitura está certa. Para a Mlegate valem as linhas Não. | Linha escolhida pela classificação do declarante. |
| **P-14** | Calendário para tributo federal: a premissa é que o dia não útil seja sábado, domingo ou feriado bancário nacional do calendário do Banco Central. Estadual e municipal só valeriam para Folha e Tesouraria. | Confirmação do contador. | Cad_Feriado com abrangência; só os feriados bancários tornam o dia não útil. |
| **P-31** | Contas da provisão de INSS e IRRF e base da comparação. Definir a conta de provisão de encargos a recolher, a conta de diferença entre a provisão da folha e o valor oficial do S-5011 e do S-5012, a conta de tributos a recuperar para o pagamento a maior (P-37), as regras do Motor de Regras (critério natureza_titulo_folha), a tolerância de arredondamento, o dia de corte da provisão sem reversão e, principalmente, o que a provisão da folha cobre: só o INSS descontado do empregado (comparável com vrDescCP) ou também a parte patronal, o RAT e os terceiros. Definir também se a consolidação de retenções gera lançamento novo (premissa do desenho: não, porque a obrigação já foi contabilizada na retenção). A diferença nunca é absorvida em silêncio. | Definição do contador e do plano de contas. | A diferença fica numa conta própria e vira pendência a cada competência; a comparação direta é com vrDescCP e o IRRF do S-5012. |
| **P-32** | Vinculações da DCTFWeb: como contabilizar a baixa sem caixa de salário-família, salário-maternidade, retenção da Lei 9.711, compensação e suspensão. Também confirmar, na primeira importação, se o vrCR do S-5011 inclui o vrCRSusp. | Definição do contador e o primeiro S-5011 real. | Baixa do título sem caixa (vinculacao_dctfweb); lançamento contábil não definido. |


14.5. Dependem de Decisão do Alberto


| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-18** | Integra Contador (Serpro). Contratação adiada pelo Alberto. As entidades já guardam o canal (manual ou API) e uma referência do canal, mas nenhuma chamada de API foi desenhada. Para retomar, faltam as páginas de detalhe de encerrar apuração do MIT, transmitir declaração e consultar o XML da declaração. | Decisão de contratar e as três páginas do catálogo. | Fluxo manual: o ERP gera o JSON, a pessoa importa no e-CAC, transmite e importa o XML de volta. |
| **P-19** | Diagramas do modelo entidade-relacional. Os grupos novos dos Blocos 4 e 5 estão em notação Mermaid, e não nas imagens PNG dos grupos antigos, porque o gerador original não estava disponível. | Preferência do Alberto; se for imagem, regerar pelo gerador dele. | Mermaid. |


14.6. Dependem de Material ou Dado Externo


| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-20** | Códigos de receita do MIT criados depois de janeiro/2025. A tabela do manual tem 240 códigos e não traz as extensões 8109-19, 8109-20, 2172-19 e 2172-20 (conhecidas pelo Perguntas e Respostas). O código 6518 (IOF, seguro de vida), criado em 2025, não está na tabela, e a extensão com que entra no MIT não é conhecida. Pode haver outros. | Versão nova da tabela do MIT, ou ocorrências reais. | Carga com os 240 códigos mais as quatro extensões; extensão nova é linha nova. |
| **P-21** | Defeitos no material oficial, a revisar a cada versão nova: o esquema JSON do MIT tem a grafia "mininum" em VariacoesMonetarias (o mínimo não é validado) e não traz as regras condicionais (o ERP valida por conta própria); o XSD da Reinf tem vlrCRQuisSuspCalc no R-9015 (com "s" a mais); o campo indSiafi do S-1000 está no leiaute, mas não no pacote XSD do eSocial de 26/10/2026. | Versões novas dos esquemas. | O ERP valida o mínimo e as regras condicionais; o leitor da Reinf usa o nome do esquema; indSiafi só é enviado quando o esquema o aceitar. |
| **P-22** | Duas versões diferentes da Tabela 01 da Reinf: a "Tabela_01_anexa_aos_Leiautes" tem conteúdo diferente da Tabela 01 que está dentro do zip de 15/01/2026. Falta saber qual é a mais nova. | Conferência da equipe contra o portal do SPED. | A do zip de 15/01/2026, mais as naturezas 11009 e 20011 da NT 04/2026. |
| **P-23** | Cargas periódicas de tabelas oficiais: feriados bancários (anual), códigos de receita (consulta pública da Receita), tabelas da Reinf e esquemas do eSocial e da DCTFWeb. Cada uma é um registro em Cad_Tabela_Oficial e muda por carga, e não por estrutura. | Rotina de carga a cada publicação. | Carga manual por Cad_Tabela_Oficial. |
| **P-24** | Esquema do eSocial: reconferir S-2500 e S-2501 e o salário-paternidade contra o pacote XSD mais novo, quando existir. O pacote de 26/10/2026 ainda não traz os códigos 23, 24, 27 e 28 de codIncCP, o tpValor 33 e o campo vrSalPat. | Pacote XSD posterior a 26/10/2026. | Campos previstos no dicionário com vigência a partir de 2027-01 (ver P-28). |


14.7. Limitações Assumidas

Não são pendências de decisão: são escolhas de escopo registradas para o
caso de o escopo mudar.


| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-25** | Declarante pessoa física (classificações tributárias 21 e 22, CAEPF e data de óbito) e as categorias Geral PF e 13º salário PF da DCTFWeb não são modeladas, porque Cad_Empresa é pessoa jurídica. | Mudança de escopo (empregador pessoa física). | Fora do dicionário. |
| **P-26** | A categoria Aferição (Sero) é importada, mas o ERP não gera nem concilia nada dela, porque o Sero é um sistema à parte. | Mudança de escopo. | Importada e guardada. |
| **P-27** | Ajuste de DARF pago e PER/DCOMP: o ERP registra o que foi feito no e-CAC e no SISTAD, mas não transmite nem calcula. Cancelamento do PER/DCOMP é irreversível. | Mudança de escopo (integração). | Registro manual. |


14.8. Ajustes da Folha Trazidos pela NT 07/2026 do eSocial

Estado em 01/10/2026: o desenho dos ajustes está no documento 28, para o
Alberto aprovar. A conferência contra o dicionário mudou a lista
original: o infoCota nunca foi modelado, o 14º algarismo do processo já
está no dicionário, o limite de horas do tempo parcial exige um horário
contratual que o dicionário não tem, e o PIS/Pasep sobre a folha, que
estava marcado como já em vigor, não tem o lado da Folha. Três ajustes
entram em vigor em semanas, e por isso a P-28 é a pendência com prazo
mais curto (26/10/2026).


| **Mudança** | **Vigência** | **Situação encontrada** | **Proposta do documento 28** |
|---|---|---|---|
| **Unidade de pagamento do salário (mensalista e horista)** | *já exigida; sem data nova* | *O salário é só um número, sem a unidade; o S-2200 e o S-2206 exigem undSalFixo.* | *Dois campos novos em Cad_Participante_Historico_Salario e Fator_Rubrica no item da folha.* |
| **infoMesmoMtv no S-2230** | *2026-10-26* | *A ficha de evento não guarda o motivo de afastamento.* | *Dois campos novos em Mov_Rh_Ficha_Evento e um domínio novo.* |
| **infoCota no S-2200 e no S-2205** | *2026-10-26* | *Nunca foi modelado.* | *Nenhum ajuste.* |
| **Cargo e CBO no S-2500** | *2026-10-26* | *Os campos existem; a regra não traz a data.* | *Regra datada.* |
| **Local de trabalho no S-2500** | *2026-10-26* | *Os campos existem; falta a regra por categoria.* | *Regra datada por categoria.* |
| **14º algarismo do processo no S-2500** | *2026-04-27* | *Já está no dicionário.* | *Nenhum ajuste.* |
| **Limite de horas do tempo parcial (S-2200 e S-2206)** | *2026-11-23* | *O horário contratual não está modelado.* | *Entidade nova, Cad_Vinculo_Horario_Contratual.* |
| **Salário-paternidade** | *2026-12-01 (naturezas) e 2027-01 (vrSalPat)* | *Os códigos de incidência já são previstos; faltam naturezas e regras.* | *Cargas e regras.* |
| **PIS/Pasep sobre a folha** | *desde 2025-01* | *A rubrica não tem o código codIncPisPasep.* | *Tributo novo na tabela de incidência e campo novo na verba.* |



| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-28** | Aprovação do Alberto para o documento 28 (desenho dos ajustes da Folha). Prazo: 26/10/2026, para os três ajustes de outubro; 23/11/2026 para as horas do tempo parcial. | Decisão do Alberto. | Nenhum; o dicionário da Folha segue sem os ajustes até a aprovação. |
| **P-41** | Migração da unidade de pagamento do salário. Todo Valor_Salario existente assume a unidade mes na consolidação; como a Mlegate tem horistas, o RH precisa indicar, vínculo a vínculo, quais são horistas (e quais usam dia, semana, quinzena ou tarefa) antes do primeiro S-2200 ou S-2206 depois da consolidação. | Lista do RH com os vínculos horistas. | Todos os salários migrados como mes. |
| **P-42** | Regras de cálculo do horista: o divisor do valor-hora do mensalista (hora extra e desconto em horas), o descanso semanal remunerado do horista e a origem das horas pagas (ponto e banco de horas). São regras de aplicação; a verificação de como o motor de verbas as trata hoje não foi feita. | Definição do RH e do contador. | Quantidade do item da folha leva as horas; o divisor e o descanso ficam como parâmetro. |
| **P-38** | Contagem dos 60 dias do infoMesmoMtv: o leiaute diz "dentro do período de 60 dias" sem dizer de onde conta. Premissa do desenho: do término do afastamento anterior até o início do novo. | Confirmação do RH. | Premissa do desenho. |
| **P-39** | Data de início dos códigos de incidência 23, 24, 27 e 28 (salário-paternidade). O dicionário (revisão 16) registra 14/12/2026; as naturezas de rubrica 4052 e 4053 começam em 01/12/2026 (Anexo I); a nota técnica em si não veio no pacote. | Texto da NT 07/2026. | Vigencia_Inicio em 14/12/2026, a mais restritiva. |
| **P-40** | Dedução de salário-paternidade na DCTFWeb a partir de 2027-01. O Bloco 5 modelou só salário-família e salário-maternidade em Mov_Dctfweb_Vinculacao; se a DCTFWeb trouxer a dedução do salário-paternidade, o tipo de vinculação ganha um valor. | Primeiro XML do período. | Sem valor novo até a confirmação. |


14.9. Ações Operacionais da Equipe


| **ID** | **Pendência** | **O que destrava** | **Tratamento provisório no desenho** |
|---|---|---|---|
| **P-29** | Remover do projeto a documentação duplicada ou superada (lista entregue em 01/10/2026). Quem tem permissão de apagar no projeto é a equipe; o Claude só lê os arquivos do projeto. | Ação da equipe, pela interface. | Sem efeito no desenho. |
| **P-30** | Subir para o projeto os arquivos revisados dos Blocos 4 e 5 (Fase 0, Folha & RH, Contabilidade & Fiscal, Contas a Pagar/Receber, Compras, CRM & Vendas, Jurídico, o modelo entidade-relacional e os documentos de histórico, desenho e pendências), substituindo os antigos. | Ação da equipe, pela interface. | Sem efeito no desenho. |


14.10. Pendências Resolvidas (Para Rastro)


| **Pendência** | **Como foi resolvida** | **Onde** |
|---|---|---|
| **XSD da Reinf** | *Pacote de 23/09/2026 recebido e usado na conferência.* | *Bloco 4* |
| **Fronteira eSocial × R-4010** | *MOR 2.1.2.1: o rendimento do trabalho vai ao eSocial, com as exceções descritas.* | *Bloco 4* |
| **Classificação tributária 85 do R-4020** | *Anexo I do MOR lista o código de cada caso; a interpretação ficou como P-13.* | *Bloco 4* |
| **Manual do Desenvolvedor da Reinf** | *Versão 2.8 recebida; regra do Id do evento aplicada.* | *Bloco 4* |
| **XSD do eSocial S-1.3 (S-5011, S-5012, S-5501)** | *Pacote de 26/10/2026 recebido e conferido.* | *Bloco 5* |
| **P-07 --- Período da DCTFWeb de 13º salário** | *Confirmado em 01/10/2026: o período é o ano. Bate com o S-5011 (indApuracao = 2, perApur AAAA, XSD de 26/10/2026) e com o manual (DCTFWeb anual, entrega até 20 de dezembro). As entidades ganharam Ano_Referencia, exclusivo com a competência. O formato do texto no XML da DCTFWeb segue na P-03.* | *Bloco 5, seções 4, 6 e 13* |
| **P-33 --- Retificação do S-5011 e do S-5012** | *Decidido em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): reverte o lançamento anterior, identificado como reversão de dados contabilizados, e lança o valor correto integral, para manter a rastreabilidade com as guias. Substitui a premissa da diferença. O caso do título já pago foi decidido na P-35.* | *Bloco 5, seção 7.6* |
| **P-35 --- Retificação depois do pagamento do título** | *Decidido em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): se o título já foi pago, o tratamento é por diferença, porque a retificadora da DCTFWeb gera uma guia da diferença para pagamento. Valor novo maior, título complementar pela diferença; valor igual, nada; valor menor, recuperação por PER/DCOMP (P-37).* | *Bloco 5, seção 7.6* |
| **P-37 --- Retificação para menos depois do pagamento** | *Decidido em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): a diferença paga a maior não pode ser usada diretamente e é recuperada só por PER/DCOMP. Entidade nova Mov_Pagamento_A_Maior; Mov_Perdcomp aponta para ela. A conta de tributos a recuperar ficou na P-31.* | *Bloco 5, seções 7.6 e 8.2* |
| **P-34 --- Títulos das retenções** | *Decidido em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): as retenções acumulam, e o operador do sistema as consolida em uma guia única por código de receita e período. Valem só as retenções feitas pela Mlegate. Os demais débitos foram tratados na P-36.* | *Bloco 5, seção 7.7* |
| **P-36 --- Títulos dos débitos que não são retenção** | *Confirmado em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): os débitos do MIT e da Reinf própria (CPRB, comercialização rural e espetáculo desportivo) têm o título gerado pelo DARF, um por DARF.* | *Bloco 5, seções 7.3 e 13* |
| **P-15 --- Títulos de INSS e IRRF da folha** | *Decidido em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): a folha lança só a provisão contábil, sem título. O S-5011 e o S-5012 geram o título no Contas a Pagar e o lançamento que baixa a provisão contra o a pagar. Efeitos novos: P-31 a P-34.* | *Bloco 5, seção 7* |
| **P-16 --- Local dos quatro cadastros novos** | *Confirmado em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): Cad_Feriado, Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e Cad_Regra_Vencimento ficam na Fase 0.* | *Bloco 5, seção 3* |
| **P-17 --- Campos novos do perfil fiscal** | *Confirmado em 01/10/2026 (registrado na conversa; o Alberto confirma na aprovação do Bloco 5): qualificação da pessoa jurídica no MIT e critério de variações monetárias em Cad_Empresa_Perfil_Fiscal, sempre com vigência. Premissa nossa: o contador faz a carga inicial. Regra nova: duas qualificações no mesmo mês geram a qualificação 12 no MIT.* | *Bloco 5, seções 10, 11 e 13* |
| **Geração do título a pagar a partir dos totais da Reinf** | *O título nasce do DARF da DCTFWeb (A500), e não dos totais R-9011 e R-9015, que servem à conciliação.* | *Bloco 5* |
| **Códigos de receita** | *Duas camadas: raiz de 4 dígitos (consulta pública SIEF Receitas) e código de 6 dígitos (tabela do MIT).* | *Bloco 5* |
| **Documentos do SISTAD e do PER/DCOMP Web** | *Recebidos; entram no desenho do Bloco 5.* | *Bloco 5* |

*As seções citadas na coluna "Onde" da tabela de pendências resolvidas são as do desenho do Bloco 5 (documento 25). No dicionário, o MIT, a DCTFWeb e o recolhimento estão na seção 22 de Contabilidade & Fiscal, e os cadastros de apoio na Fase 0, revisão 47.*

Anexo A — Entidades sem Chave Primária Declarada (V-16)

- Fase 0: Cad_Participante_Email_Tipo_Notificacao, Cad_Participante_Classe, Cad_Produto_Servico_Dados_Produto, Cad_Produto_Servico_Dados_Servico, Cad_Produto_Servico_Codigo_Municipal, Cad_Produto_Servico_Transportadora, Cad_Grupo_Economico_Membro, Cad_Grupo_Societario_Membro, Mov_Pre_Cadastro_Conversao, Cad_Regua_Aprovador_Escopo, Cad_Dimensao_Contabil_Empresa, Cad_Plano_de_Contas_Empresa, Mov_Lancamento_Dimensao, Cad_Usuario_Perfil

- Planejamento & Orçamento: Cad_Orcamento_Item_Dimensao

- Compras: Mov_Pedido_Item_Destinacao, Mov_Cotacao_Proposta_Item, Mov_Nota_Fiscal_Entrada_Item_Destinacao

- Estoque: Cad_Tipo_Movimento_Estoque_Empresa, Cad_Estoque_Periodo_Custo_Medio

- Produção: Cad_Produto_Servico_Dados_Producao, Cad_Area_Producao, Cad_Area_Producao_Driver

- Expedição: Mov_Expedicao_Trecho_Precedencia

- Folha & RH: Mov_Rh_Vaga_Candidato_Etapa_Avaliador_Nota, Mov_Rh_Avaliacao_Desempenho_Avaliador_Nota, Cad_Rh_Verba_Tipo_Vinculo, Cad_Rh_Verba_Filial, Cad_Rh_Escopo_Usuario, Cad_Rh_Reajuste_Coletivo_Faixa, Cad_Rh_Beneficio_Regra_Dependente, Mov_Rh_Beneficio_Adesao_Contribuicao, Mov_Rh_Beneficio_Adesao_Dependente

Anexo B — Campos Compostos (V-15)

- Fase 0 — Cad_Estado: "Sigla / Nome" (texto)

- Fase 0 — Cad_Participante_Endereco: "Numero / Complemento / Bairro" (texto)

- Fase 0 — Cad_Unidade_Medida: "Sigla / Nome" (texto)

- Fase 0 — Cad_Empresa_Endereco: "Numero / Complemento / Bairro" (texto)

- Fase 0 — Cad_Filial_Endereco: "Numero / Complemento / Bairro" (texto)

- Fase 0 — Cad_Imposto: "Sigla / Nome" (texto)

- Fase 0 — Cad_Regua_Faixa: "Valor_Min / Valor_Max" (número)

- Fase 0 — Cad_Dimensao_Contabil_Valor: "Codigo / Descricao" (texto)

- Fase 0 — Cad_Periodo_Fechamento: "Ano / Mes" (número)

- Fase 0 — Cad_Documento_Vinculo: "Entidade_Relacionada_Tipo / ID_Entidade_Relacionada" (referência genérica)

- Planejamento & Orçamento — Mov_Compromisso_Orcamentario: "Origem_Tipo / ID_Origem" (referência genérica)

- Compras — Mov_Pedido_Item: "Data_Inicio_Servico / Data_Fim_Servico" (data, opcional)

- Compras — Mov_Nota_Fiscal_Entrada: "Numero / Serie" (texto)

- Compras — Mov_Nota_Fiscal_Entrada: "Data_Emissao / Data_Entrada" (data)

- Compras — Mov_Pedido_Item_Renegociacao: "ID_Produto_Servico_Anterior / ID_Produto_Servico_Novo" (referência (Cad_Produto_Servico), opcional)

- Compras — Mov_Pedido_Item_Renegociacao: "Data_Entrega_Prevista_Anterior / Data_Entrega_Prevista_Nova" (data, opcional)

- Compras — Mov_Devolucao_Compra: "Numero_Nota_Devolucao / Serie" (texto, opcional)

- Estoque — Cad_Local_Estoque_Endereco: "Numero / Complemento / Bairro" (texto)

- Estoque — Mov_Inventario_Nota_Fiscal_Ajuste: "Numero_Nota_Fiscal / Serie_Nota_Fiscal" (texto)

- CRM & Vendas — Mov_Nota_Fiscal_Saida: "Numero / Serie" (texto)

- CRM & Vendas — Mov_Devolucao_Venda: "Numero_Nota_Devolucao / Serie" (texto, opcional)

- Expedição — Mov_Expedicao_Trecho: "Local_Origem_Descricao / Local_Destino_Descricao" (texto)

- Folha & RH — Mov_Rh_Beneficio_Taxa_Global: "Competencia_Ano / Competencia_Mes" (número)

Anexo C — Entidades com Vigência sem os Campos Declarados (V-01)

- Fase 0 (56): Cad_Classe_Sistema, Cad_Pais, Cad_Estado, Cad_Municipio, Cad_NCM, Cad_CFOP, Cad_Moeda, Cad_NBS, Cad_Natureza_Juridica, Cad_Participante, Cad_Participante_Endereco, Cad_Participante_Email, Cad_Participante_Dados_Bancarios, Cad_Participante_Classe, Cad_Participante_Documento_Fiscal, Cad_Participante_Historico_Cargo, Cad_Participante_Historico_Departamento, Cad_Participante_Historico_Filial, Cad_Participante_Historico_Hierarquia_Comercial, Cad_Participante_Historico_Salario, Cad_Participante_Dependente, Cad_Produto_Servico, Cad_Produto_Servico_Dados_Produto, Cad_Produto_Servico_Dados_Servico, Cad_Produto_Servico_Codigo_Municipal, Cad_Produto_Servico_Dimensao_Valor, Cad_Destinacao, Cad_Produto_Servico_Transportadora, Cad_Empresa, Cad_Empresa_Inscricao, Cad_Empresa_Endereco, Cad_Filial, Cad_Filial_Inscricao, Cad_Filial_Endereco, Cad_CNAE, Cad_Filial_Atividade, Cad_Empresa_Responsavel, Cad_Empresa_Socio, Cad_Grupo_Economico_Membro, Cad_Grupo_Societario_Membro, Cad_Grupo_Societario_Cadastro_Compartilhado, Cad_Motor_Regra, Cad_Aliquota, Cad_Regua_Aprovacao, Cad_Regua_Faixa, Cad_Regua_Aprovador, Cad_Regua_Aprovador_Escopo, Cad_Dimensao_Contabil_Empresa, Cad_Dimensao_Contabil_Valor, Cad_Plano_de_Contas, Cad_Plano_de_Contas_Empresa, Cad_Conta_Contabil, Cad_Documento_Versao, Cad_Ativo_Imobilizado_Classe, Cad_Ativo_Imobilizado_Plano_Manutencao, Cad_Usuario_Perfil

- Planejamento & Orçamento (1): Cad_Orcamento

- Estoque (4): Cad_Local_Estoque_Endereco, Cad_Tipo_Movimento_Estoque_Empresa, Mov_Estoque_Custo_Medio, Cad_Estoque_Escopo_Usuario

- Produção (8): Cad_Estrutura_Producao, Cad_Estrutura_Producao_Subproduto, Cad_Area_Producao_Conta, Cad_Area_Producao_Filtro_Dimensao, Cad_Area_Producao_Driver, Cad_Estrutura_Producao_Fase, Cad_Estrutura_Producao_Fase_Precedencia, Cad_Equipamento

- Tesouraria (4): Cad_Conta_Bancaria, Cad_Banda_Aging, Cad_Regua_Cobranca, Cad_Regua_Cobranca_Faixa

- Contabilidade & Fiscal (6): Cad_Cronograma_Transicao_Tributaria, Cad_Cst, Cad_Cclasstrib, Cad_Participante_Regime_Ibs_Cbs, Cad_Cronograma_Transicao_Zfm, Cad_Participacao_Societaria

- Folha & RH (22): Cad_Rh_Cargo, Cad_Rh_Etapa_Selecao, Cad_Rh_Criterio_Avaliacao, Cad_Rh_Checklist_Documento, Cad_Rh_Politica_Retencao_Candidato, Cad_Rh_Motivo_Desligamento, Mov_Rh_Estabilidade_Provisoria, Cad_Rh_Processo_Administrativo_Judicial, Cad_Rh_Criterio_Avaliacao_Desempenho, Cad_Rh_Verba, Cad_Rh_Turno, Cad_Rh_Escala, Cad_Rh_Politica_Ferias, Cad_Rh_Tipo_Evento_Ficha, Cad_Rh_Ambiente_Trabalho, Cad_Rh_Condicao_Risco, Cad_Rh_Declaracao_Transparencia_Salarial, Cad_Rh_Plano_Acao_Equidade, Cad_Rh_Beneficio, Cad_Rh_Beneficio_Valor, Cad_Rh_Pensao_Alimenticia, Cad_Rh_Tabela_Salarial_Step

- Gestão de Contratos (3): Mov_Gestao_Contrato_Consumo, Mov_Gestao_Contrato_Medicao, Mov_Gestao_Contrato_Entregavel

Fontes Consultadas

Além dos leiautes e manuais oficiais citados em cada achado, as seguintes publicações foram consultadas para confirmar datas e estruturas recentes:

- Receita Federal — CNPJ terá letras e números a partir de julho de 2026 — https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2024/outubro/cnpj-tera-letras-e-numeros-a-partir-de-julho-de-2026

- Radar da Reforma — CNPJ alfanumérico começa em 31 de julho (IN RFB 2.229/2024 e 2.333/2026) — https://radardareformatributaria.com/cnpj-alfanumerico-o-que-muda-empresas-empreendedores-simulador/

- VRI Consulting — Tabela 6 do eSocial: Países (datas de criação e extinção) — https://www.vriconsulting.com.br/artigo.php?id=1239&titulo=tabela-6-esocial-paises

- FazComex — Código de país para Siscomex e NF-e — https://www.fazcomex.com.br/npe/codigo-de-pais-para-siscomex-e-nf-e/

- Contábeis — Tabela de CFOP ganha títulos e descrições (NT 2023.002 v2.10) — https://www.contabeis.com.br/noticias/79327/tabela-de-cfop-ganha-titulos-e-descricoes-dos-codigos-fiscais/

- Contábeis — NFS-e nacional exige atenção a CNAE, cTribNac e NBS — https://www.contabeis.com.br/noticias/76345/nfs-e-nacional-exige-atencao-a-cnae-ctn-e-nbs/

- SPED — Manual da EFD-Reinf e Nota Técnica 03/2023 (natureza de rendimentos) — http://sped.rfb.gov.br/estatico/14/D208CE5AFFA3712EEADFC0FBD194D7ED08E0C7/Nota%20t%c3%a9cnica%20EFD-Reinf%203-2023.pdf

- Demarest — Perguntas e respostas da Receita sobre a tributação de dividendos (Lei 15.270/2025) — https://www.demarest.com.br/receita-federal-divulga-perguntas-e-respostas-sobre-a-nova-tributacao-de-dividendos-e-altas-rendas/

- Contábeis — Lucro Presumido terá aumento na base de IRPJ e CSLL (LC 224/2025) — https://www.contabeis.com.br/noticias/75900/lucro-presumido-tera-aumento-na-base-de-irpj-e-csll/

- Contmatic — S-2500: processo trabalhista, obrigatoriedade e regras de envio — https://autoatendimento.contmatic.com.br/hc/pt-br/articles/36354168672275-Folha-S-2500-Processo-trabalhista-defini%C3%A7%C3%A3o-obrigatoriedade-e-regras-de-envio

- FazComex — O que é a Tabela TIPI — https://www.fazcomex.com.br/ncm/o-que-e-a-tabela-tipi/

## Documento 16: Validação do bloco 1: desenho

*Origem: documento 16 (`16-Validacao-Bloco1-Desenho`).*

**ERP — DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 1**

**Desenho do Bloco 1 — Fundação**

*Vigência explícita, países/estados/municípios e endereço, estabelecimento próprio como participante, cadastros únicos, estrutura do dicionário e CNPJ alfanumérico — campo a campo, para aprovação*

Proposta. Nada foi alterado nos documentos do dicionário — isso só acontece depois do "consolidar".

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o sumário e pressione F9 (ou clique com o botão direito e escolha "Atualizar campo").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 1 do Relatório de Validação Geral — os achados V-01 a V-17, o V-04a e o J-01 —, com as decisões aprovadas por Alberto: D-1, vigência como par identidade + versão; D-2, o estabelecimento próprio (matriz e filiais) passa a ser um participante, com cadastro único; D-3, processos num novo módulo Jurídico (Bloco 3); D-4, consolidação em três blocos, começando por este.

Três achados do Bloco 1 foram remanejados, para não criar estrutura que o bloco seguinte vai redesenhar: V-12 (cadastro de processos) vai para o módulo Jurídico, no Bloco 3; V-13 (escopo de acesso genérico) também vai para o Bloco 3, junto com o motor de permissões; e as inscrições fiscais além da estrutura-base (CRT, regime e inscrições do Bloco 2) ficam para o Bloco 2, mas a tabela que as recebe — Cad_Participante_Inscricao — nasce aqui, porque é ela que substitui as inscrições da empresa e da filial.

*As tabelas de campos seguem o mesmo formato do dicionário. Onde uma entidade já existe, a tabela mostra a versão final proposta, e os campos novos ou alterados estão descritos como tal.*

2\. Vigência — Nova Convenção (V-01, V-02, V-03)

2.1. Os três campos, sempre visíveis

Toda entidade com vigência passa a listar, na própria tabela de campos, o trio padrão abaixo — com o mesmo nome em todo o dicionário. A seção 2 da Fase 0 deixa de dizer que os campos são implícitos.

|                     |                   |                                                                                                                           |
|---------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Campo**           | **Tipo lógico**   | **Descrição / regra**                                                                                                     |
| **Vigencia_Inicio** | *data*            | Primeiro dia em que esta versão vale.                                                                                     |
| **Vigencia_Fim**    | *data*            | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada.                                                                                           |

Mudança em relação à convenção atual, confirmada por Alberto: hoje a seção 2 descreve a janela como \[Vigencia_Inicio, Vigencia_Fim), com o fim exclusivo. A proposta é o fim inclusivo — "válido até 18/04/2018" —, que é como o usuário lê e como as tabelas oficiais publicam (a Tabela 6 do eSocial, por exemplo, traz a data de extinção). Regras de integridade: para o mesmo registro, as janelas não se sobrepõem; a versão seguinte começa no dia seguinte ao fim da anterior; só pode haver lacuna quando o registro deixa de existir (ex.: país extinto).

2.1-A. Fim sempre preenchido — 31/12/9999 (definição de Alberto)

Alberto definiu: a vigência tem sempre início e fim. Quando o fim é indefinido, Vigencia_Fim recebe 31/12/9999 — uma data válida — em vez de ficar vazia, porque isso deixa as consultas mais rápidas: não há tratamento de valor nulo. E o princípio geral: sempre pensar na otimização das consultas no banco.

- Leitura da versão vigente numa data: data do fato BETWEEN Vigencia_Inicio AND Vigencia_Fim — uma única comparação, sem "OR Vigencia_Fim IS NULL" nem função sobre a coluna, que impedem o uso do índice.

- Versão atual: Vigencia_Fim = 31/12/9999. Encerrar uma versão é trocar o 31/12/9999 pela data real; a versão seguinte nasce com Vigencia_Inicio no dia seguinte e Vigencia_Fim = 31/12/9999.

- Índice padrão em toda tabela de versão e de histórico: (chave do registro, Vigencia_Inicio, Vigencia_Fim) — cobre a busca por data e a regra de não sobreposição. Único em (chave do registro, Vigencia_Inicio).

- A data 31/12/9999 é reservada: nenhuma vigência real termina nela, e a tela mostra "indefinido" em vez da data.

- Vale só para o trio de vigência. Datas de negócio que podem ainda não ter acontecido (ex.: Data_Desligamento do vínculo, Data_Conclusao de uma ordem) continuam vazias até o fato ocorrer, porque vazio ali significa "ainda não ocorreu", e não "indefinido".

2.2. Dois tipos de entidade com vigência

A varredura classificou as 118 entidades com vigência em dois grupos, pelo critério objetivo de serem ou não referenciadas por outras entidades:

- Cadastro mestre referenciado (62 entidades — ex.: Cad_Pais, Cad_Participante, Cad_Produto_Servico, Cad_Conta_Contabil). Fisicamente vira um par: Cad_X (identidade) e Cad_X_Versao. A identidade guarda o ID — a chave única que as outras tabelas referenciam — e, nos cadastros oficiais, a chave natural (o código oficial), que por definição não muda. A versão guarda ID_X_Versao, o trio de vigência e todos os demais campos. As FKs continuam apontando para o ID da identidade, e o sistema escolhe a versão pela data do fato, como a seção 2 já descreve. Lista completa no Anexo A.

- Histórico ou associação com vigência (56 entidades — ex.: Cad_Participante_Historico_Cargo, Cad_Usuario_Perfil, Cad_Grupo_Economico_Membro). Cada linha já é um período; não há identidade separada. A chave primária é o ID próprio da linha, e a combinação chave de negócio + Vigencia_Inicio é única. Lista completa no Anexo B.

*No dicionário, cada cadastro mestre continua descrito numa única tabela lógica; os campos que ficam na identidade são marcados "identidade" no tipo, e todos os outros são da versão. O modelo entidade-relacional passa a mostrar as duas tabelas físicas.*

2.3. Nomes divergentes padronizados

Nas entidades com vigência que já tinham datas de validade com outro nome, os campos passam a ser o trio padrão. Datas de negócio de entidades sem vigência (prazo de um contrato, período de um ciclo de avaliação, exercício orçamentário) continuam com o nome que têm, porque não são versões de um registro.

|                                                                                                                   |                                                               |                                                              |
|-------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|--------------------------------------------------------------|
| **Entidade**                                                                                                      | **Mudança**                                                   | **Observação**                                               |
| **Cad_Empresa_Responsavel (Fase 0)**                                                                              | Data_Inicio / Data_Fim → Vigencia_Inicio / Vigencia_Fim       | *—*                                                          |
| **Cad_Empresa_Socio (Fase 0)**                                                                                    | Data_Entrada / Data_Saida → Vigencia_Inicio / Vigencia_Fim    | *Entrada e saída do quadro*                                  |
| **Cad_Gestao_Contrato_Item (Gestão de Contratos)**                                                                | Data_Vigencia_Inicio / \_Fim → Vigencia_Inicio / Vigencia_Fim | *Passa a "Vigência: sim" — já era versionado por nova linha* |
| **Cad_Rh_Salario_Adicional, Cad_Rh_Tabela_Salarial (Folha & RH)**                                                 | Data_Vigencia_Inicio / \_Fim → Vigencia_Inicio / Vigencia_Fim | *—*                                                          |
| **Cad_Rh_Salario_Minimo, Cad_Rh_Limite_Renda_Dependente_Irrf, Mov_Rh_Beneficio_Adesao_Contribuicao (Folha & RH)** | Data_Vigencia_Inicio → Vigencia_Inicio (+ Vigencia_Fim)       | *—*                                                          |
| **Mov_Rh_Estabilidade_Provisoria, Cad_Rh_Pensao_Alimenticia (Folha & RH)**                                        | Data_Inicio / Data_Fim → Vigencia_Inicio / Vigencia_Fim       | *Período da estabilidade / da pensão*                        |

2.4. Cadastros que passam a ter vigência (V-03)

- Cad_Imposto (Fase 0) — a reforma extingue PIS/COFINS e zera o IPI em 2027 (exceto Zona Franca de Manaus) e reduz ICMS/ISS de 2029 a 2032. Desenho completo na seção 5.1.

- Cad_Rh_Categoria_Sindical (Folha & RH) — o sindicato representante muda por decisão de enquadramento; a convenção antiga continua apontando para o sindicato da época.

- Cad_Gestao_Contrato_Item (Gestão de Contratos) — já era versionado por nova linha a cada reajuste; só a marcação estava errada.

2.5. Saldos guardados dos períodos fechados (definição de Alberto)

Alberto definiu que o mesmo critério de desempenho vale para os saldos contábeis e de estoque: hoje, sem dados, recalcular não pesa, mas com anos de uso passa a pesar diretamente na performance. O princípio "nunca guardar o que pode ser derivado" ganha uma exceção explícita na convenção da Fase 0: o saldo de um período fechado é guardado, porque o período fechado não muda mais. O saldo do período aberto continua calculado: último saldo fechado + movimentos do período aberto até a data consultada.

- Quando nasce: no fechamento do bloco ("contabilidade" ou "estoque") de cada filial e competência — o mesmo evento de Cad_Periodo_Fechamento_Filial que já existe. Nunca é digitado nem editado à mão.

- Reabertura: se o período da filial for reaberto, os saldos daquela competência e das seguintes deixam de valer e são refeitos nos novos fechamentos, em ordem cronológica (seção 2.6).

- Lançamento contábil extemporâneo — definição de Alberto: não altera o passado. É um lançamento feito num período aberto que apenas se refere a um período passado (Mov_Lancamento.ID_Periodo_Referencia), para o SPED saber a que competência ele diz respeito. Compõe o saldo do período aberto em que foi lançado; o saldo guardado do período de referência não é tocado.

- Correções de texto na Fase 0 que decorrem disso: a descrição de Mov_Lancamento.ID_Periodo_Referencia passa a dizer explicitamente que o campo é só referência para o SPED e não muda o saldo do período referenciado; e a descrição de Cad_Periodo_Fechamento_Filial deixa de citar "ajuste extemporâneo" como exemplo de motivo para reabrir uma filial — o extemporâneo nunca exige reabertura. O exemplo passa a ser o lançamento com data do próprio período fechado, que exige reabrir, ajustar e fechar de novo (seção 2.6).

- Saldo de título (Contas a Pagar/Receber) continua derivado, confirmado por Alberto: não faz sentido guardar — cada título tem poucas baixas e a consulta já é pontual por título.

Mov_Saldo_Contabil

Nova (Fase 0, seção 10). O saldo de cada conta analítica, por filial e competência, gravado no fechamento do bloco "contabilidade". Valores na moeda funcional, com sinal: positivo = devedor, negativo = credor. Alimenta diretamente balancete, balanço/DRE, ECD (registros I155 e I355) e ECF.

*Vigência: não — é o retrato de um período fechado; só é regravado se o período for reaberto.*

|                                    |                                              |                                                                                                                                              |
|------------------------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                          | **Tipo lógico**                              | **Descrição / regra**                                                                                                                        |
| **ID_Saldo_Contabil**              | *identificador*                              | —                                                                                                                                            |
| **ID_Filial**                      | *referência (Cad_Filial)*                    | —                                                                                                                                            |
| **ID_Conta**                       | *referência (Cad_Conta_Contabil)*            | Só conta analítica — a sintética soma as analíticas abaixo dela.                                                                             |
| **Competencia**                    | *competência*                                | Mês de referência. Único por (ID_Filial, ID_Conta, Competencia), que também é o índice principal.                                            |
| **ID_Periodo_Filial**              | *referência (Cad_Periodo_Fechamento_Filial)* | O fechamento que gerou este saldo.                                                                                                           |
| **Saldo_Inicial**                  | *número*                                     | Igual ao Saldo_Final da competência anterior — guardado para não precisar ler a linha anterior.                                              |
| **Total_Debitos**                  | *número*                                     | —                                                                                                                                            |
| **Total_Creditos**                 | *número*                                     | —                                                                                                                                            |
| **Saldo_Final**                    | *número*                                     | Saldo_Inicial + Total_Debitos − Total_Creditos.                                                                                              |
| **Saldo_Final_Antes_Encerramento** | *número*                                     | O saldo sem os lançamentos de encerramento do exercício (ID_Tipo_Lancamento = encerramento) — o que a DRE e o registro I355 da ECD precisam. |
| **Data_Hora_Geracao**              | *data/hora*                                  | Quando foi gravado, ou regravado depois de uma reabertura do período.                                                                        |

Mov_Saldo_Contabil_Dimensao

Nova (Fase 0, seção 10). O mesmo saldo, aberto por valor de dimensão (centro de custo, departamento etc.) — os relatórios gerenciais por centro de custo são os mais pesados de recalcular.

*Vigência: não.*

|                                    |                                            |                                                       |
|------------------------------------|--------------------------------------------|-------------------------------------------------------|
| **Campo**                          | **Tipo lógico**                            | **Descrição / regra**                                 |
| **ID_Saldo_Contabil_Dimensao**     | *identificador*                            | —                                                     |
| **ID_Saldo_Contabil**              | *referência (Mov_Saldo_Contabil)*          | A linha de conta/filial/competência que esta abre.    |
| **ID_Dimensao**                    | *referência (Cad_Dimensao_Contabil)*       | —                                                     |
| **ID_Valor**                       | *referência (Cad_Dimensao_Contabil_Valor)* | Único por (ID_Saldo_Contabil, ID_Dimensao, ID_Valor). |
| **Saldo_Inicial**                  | *número*                                   | Mesmo significado de Mov_Saldo_Contabil.              |
| **Total_Debitos**                  | *número*                                   | Mesmo significado de Mov_Saldo_Contabil.              |
| **Total_Creditos**                 | *número*                                   | Mesmo significado de Mov_Saldo_Contabil.              |
| **Saldo_Final**                    | *número*                                   | Mesmo significado de Mov_Saldo_Contabil.              |
| **Saldo_Final_Antes_Encerramento** | *número*                                   | Mesmo significado de Mov_Saldo_Contabil.              |

Mov_Saldo_Estoque

Nova (Estoque). A quantidade em estoque ao fim da competência, no menor nível físico usado nas consultas — local, posição e lote —, gravada no fechamento do bloco "estoque".

*Vigência: não.*

|                         |                                                   |                                                                                                                |
|-------------------------|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| **Campo**               | **Tipo lógico**                                   | **Descrição / regra**                                                                                          |
| **ID_Saldo_Estoque**    | *identificador*                                   | —                                                                                                              |
| **ID_Filial**           | *referência (Cad_Filial)*                         | —                                                                                                              |
| **ID_Local_Estoque**    | *referência (Cad_Local_Estoque)*                  | —                                                                                                              |
| **ID_Posicao_Estoque**  | *referência (Cad_Posicao_Estoque, opcional)*      | Vazio quando o local não usa posição.                                                                          |
| **ID_Produto_Servico**  | *referência (Cad_Produto_Servico)*                | —                                                                                                              |
| **ID_Lote**             | *referência (Cad_Lote_Produto, opcional)*         | Vazio para produto sem controle de lote.                                                                       |
| **Competencia**         | *competência*                                     | Único por (ID_Local_Estoque, ID_Posicao_Estoque, ID_Produto_Servico, ID_Lote, Competencia) — índice principal. |
| **ID_Fechamento**       | *referência (Mov_Estoque_Fechamento_Custo_Medio)* | O fechamento que gerou este saldo.                                                                             |
| **Quantidade_Inicial**  | *número*                                          | —                                                                                                              |
| **Quantidade_Entradas** | *número*                                          | —                                                                                                              |
| **Quantidade_Saidas**   | *número*                                          | —                                                                                                              |
| **Quantidade_Final**    | *número*                                          | —                                                                                                              |
| **Data_Hora_Geracao**   | *data/hora*                                       | —                                                                                                              |

Mov_Saldo_Estoque_Valor

Nova (Estoque). O valor do estoque ao fim da competência, no nível em que o custo médio é apurado — filial, produto e lote. Separado da quantidade por local porque o custo médio é da filial, e é este valor que tem de bater com a conta de estoque na contabilidade. Alimenta o Bloco H (inventário) e o Bloco K do SPED.

*Vigência: não.*

|                            |                                                   |                                                                                                                              |
|----------------------------|---------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                  | **Tipo lógico**                                   | **Descrição / regra**                                                                                                        |
| **ID_Saldo_Estoque_Valor** | *identificador*                                   | —                                                                                                                            |
| **ID_Filial**              | *referência (Cad_Filial)*                         | —                                                                                                                            |
| **ID_Produto_Servico**     | *referência (Cad_Produto_Servico)*                | —                                                                                                                            |
| **ID_Lote**                | *referência (Cad_Lote_Produto, opcional)*         | Preenchido só quando Cad_Empresa.Controla_Custo_Medio_Por_Lote.                                                              |
| **Competencia**            | *competência*                                     | Único por (ID_Filial, ID_Produto_Servico, ID_Lote, Competencia).                                                             |
| **ID_Fechamento**          | *referência (Mov_Estoque_Fechamento_Custo_Medio)* | —                                                                                                                            |
| **Quantidade_Final**       | *número*                                          | Soma das quantidades finais dos locais da filial.                                                                            |
| **Valor_Inicial**          | *número*                                          | —                                                                                                                            |
| **Valor_Entradas**         | *número*                                          | —                                                                                                                            |
| **Valor_Saidas**           | *número*                                          | —                                                                                                                            |
| **Valor_Final**            | *número*                                          | Guardado como está no fechamento, sem recalcular Quantidade × Custo — mesma fidelidade ao valor real do resto do dicionário. |
| **Custo_Medio_Final**      | *número*                                          | O custo médio vigente no fechamento (Mov_Estoque_Custo_Medio).                                                               |
| **Data_Hora_Geracao**      | *data/hora*                                       | —                                                                                                                            |

2.6. Fechamento, reabertura e sequência (definição de Alberto)

Alberto definiu a diferença entre os dois casos de lançamento no passado, e que o fechamento é por filial para haver uma sequência de fechamento:

|                                             |                                                                                                |                                                                                     |
|---------------------------------------------|------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| **Caso**                                    | **O que é**                                                                                    | **O que acontece**                                                                  |
| **Lançamento extemporâneo**                 | Feito no período aberto; só referencia o período passado (ID_Periodo_Referencia), para o SPED. | *Não reabre nada. Compõe o saldo do período aberto.*                                |
| **Lançamento com data num período fechado** | O fato é do período passado e tem de estar nele.                                               | *O período da filial é reaberto, o ajuste é lançado e o período é fechado de novo.* |

- Sequência cronológica, por filial e por bloco: a competência só pode ser fechada se a competência anterior da mesma filial e do mesmo bloco já estiver fechada.

- Reabertura em cascata para frente: reabrir uma competência reabre também as competências posteriores já fechadas da mesma filial e do mesmo bloco, porque o saldo inicial de cada uma depende da anterior — e, no estoque, o custo médio de uma competência muda o valor das saídas das seguintes. O refechamento volta a ser feito em ordem cronológica, e cada fechamento regrava o seu saldo guardado.

- A reabertura exige motivo e pode passar pela régua de aprovação (Mov_Aprovacao_Instancia, com o novo Origem_Tipo = reabertura_periodo). Aviso na tela: se já houve entrega de obrigação acessória da competência reaberta (ECD, SPED, EFD-Reinf), a retificação da entrega é decisão do usuário.

Mov_Periodo_Fechamento_Evento

Nova (Fase 0, seção 10). O histórico de cada fechamento e reabertura de uma filial num bloco e competência. O Status de Cad_Periodo_Fechamento_Filial continua sendo o estado atual; aqui fica o caminho até ele.

*Vigência: não — registra um evento.*

|                            |                                                        |                                                                                 |
|----------------------------|--------------------------------------------------------|---------------------------------------------------------------------------------|
| **Campo**                  | **Tipo lógico**                                        | **Descrição / regra**                                                           |
| **ID_Evento**              | *identificador*                                        | —                                                                               |
| **ID_Periodo_Filial**      | *referência (Cad_Periodo_Fechamento_Filial)*           | Índice por (ID_Periodo_Filial, Data_Hora).                                      |
| **Tipo_Evento**            | *enumeração {fechamento, reabertura}*                  | —                                                                               |
| **Origem_Evento**          | *enumeração {manual, cascata}*                         | cascata: reaberta automaticamente porque uma competência anterior foi reaberta. |
| **ID_Evento_Origem**       | *referência (Mov_Periodo_Fechamento_Evento, opcional)* | Na reabertura em cascata, o evento de reabertura que a provocou.                |
| **Data_Hora**              | *data/hora*                                            | —                                                                               |
| **ID_Usuario**             | *referência (Cad_Usuario)*                             | Quem fechou ou reabriu.                                                         |
| **Motivo**                 | *texto, opcional*                                      | Obrigatório na reabertura manual.                                               |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia, opcional)*       | Quando a reabertura passou pela régua de aprovação.                             |

**Ponto a confirmar: "sequência de fechamento" também entre blocos da mesma competência? Proposta: o bloco contabilidade de uma filial e competência só fecha depois que os blocos que geram lançamento contábil (estoque, folha, ativo imobilizado, contas a pagar/receber, entre outros) estiverem fechados na mesma filial e competência — nova Cad_Bloco_Fechamento_Dependencia (ID_Bloco, ID_Bloco_Pre_Requisito), configurável, sem ordem fixa no código.**

3\. País, Estado e Município (V-04, V-04a, V-05, V-06)

3.1. Cad_Pais — exemplo completo de identidade + versão

Os códigos oficiais ficam na identidade: pela definição de Alberto, código de país diferente é país diferente. Só o nome muda de uma versão para outra.

Cad_Pais

Identidade do país — uma linha por país, que nunca muda. É ela que as outras tabelas referenciam.

*Vigência: sim — ver Cad_Pais_Versao.*

|                         |                          |                                                                                                 |
|-------------------------|--------------------------|-------------------------------------------------------------------------------------------------|
| **Campo**               | **Tipo lógico**          | **Descrição / regra**                                                                           |
| **ID_Pais**             | *identificador*          | —                                                                                               |
| **Codigo_Bacen**        | *texto (4) — identidade* | Tabela de Países do BACEN, usada na NF-e/CT-e (cPais) e no SPED (registro 0150). Brasil = 1058. |
| **Codigo_Siscomex**     | *texto (3) — identidade* | Tabela 6 do eSocial e Siscomex. Brasil = 105.                                                   |
| **Codigo_Iso_Alfa2**    | *texto (2) — identidade* | ISO 3166 (BR) — bancos, SWIFT, integrações.                                                     |
| **Codigo_Iso_Alfa3**    | *texto (3) — identidade* | ISO 3166 (BRA).                                                                                 |
| **Codigo_Iso_Numerico** | *texto (3) — identidade* | ISO 3166 (076).                                                                                 |

Cad_Pais_Versao

O que muda ao longo do tempo: o nome. Uma mudança de nome é uma nova versão; a extinção é o fim da última versão, nunca a exclusão.

*Vigência: é a própria versão.*

|                     |                         |                                                                                           |
|---------------------|-------------------------|-------------------------------------------------------------------------------------------|
| **Campo**           | **Tipo lógico**         | **Descrição / regra**                                                                     |
| **ID_Pais_Versao**  | *identificador*         | —                                                                                         |
| **ID_Pais**         | *referência (Cad_Pais)* | —                                                                                         |
| **Nome**            | *texto*                 | Nome oficial durante esta versão.                                                         |
| **Vigencia_Inicio** | *data*                  | Data de criação na tabela oficial, ou data da mudança de nome.                            |
| **Vigencia_Fim**    | *data*                  | Dia anterior à mudança de nome, ou data de extinção do país. 31/12/9999 enquanto vigente. |
| **Motivo_Vigencia** | *texto, opcional*       | Por que esta versão foi criada.                                                           |

Cad_Pais_Sucessao

Nova. Liga um país extinto aos sucessores — um para vários no desmembramento (Sérvia e Montenegro → Sérvia e Montenegro).

*Vigência: não — registra um evento.*

|                      |                                                                 |                                                                                            |
|----------------------|-----------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **Campo**            | **Tipo lógico**                                                 | **Descrição / regra**                                                                      |
| **ID_Pais_Sucessao** | *identificador*                                                 | —                                                                                          |
| **ID_Pais_Origem**   | *referência (Cad_Pais)*                                         | O país extinto.                                                                            |
| **ID_Pais_Sucessor** | *referência (Cad_Pais)*                                         | Um dos países que o sucederam.                                                             |
| **Data_Sucessao**    | *data*                                                          | Primeiro dia do sucessor.                                                                  |
| **Tipo**             | *enumeração {desmembramento, fusao, incorporacao, novo_codigo}* | novo_codigo: o mesmo país passou a ter outro código na tabela oficial — sucessão 1 para 1. |
| **Observacao**       | *texto, opcional*                                               | Ato ou tabela oficial de origem.                                                           |

3.2. As três situações que não podem ser tratadas igual (V-04a)

|                                                                                                     |                                                                                                                                                              |                                                                                   |
|-----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| **Situação**                                                                                        | **Cadastro do participante**                                                                                                                                 | **Cad_Pais**                                                                      |
| **País só mudou de nome (Suazilândia → Essuatíni)**                                                 | Nada no participante. Cada documento mostra o nome vigente na sua data.                                                                                      | *Nova versão em Cad_Pais_Versao. Mesmo ID_Pais, mesmos códigos.*                  |
| **País deixou de existir; a empresa ficou no mesmo lugar (Belgrado: Sérvia e Montenegro → Sérvia)** | Nova versão do endereço do participante com o novo ID_Pais, Tipo_Alteracao = sucessao_pais e ID_Pais_Sucessao. Mesmo ID_Participante — histórico preservado. | *Cad_Pais_Versao do país extinto ganha Vigencia_Fim; linha em Cad_Pais_Sucessao.* |
| **A empresa mudou de país de verdade (Belgrado → Lisboa)**                                          | Nova versão do endereço com Tipo_Alteracao = mudanca_endereco.                                                                                               | *Nada em Cad_Pais.*                                                               |

Comportamento de aplicação: quando um país recebe Vigencia_Fim, o sistema lista os endereços e participantes vigentes nele. Na sucessão 1 para 1 (novo_codigo), propõe a nova versão sozinho e o usuário confirma. No desmembramento, o usuário escolhe o sucessor de cada participante, porque não dá para saber automaticamente se a empresa ficou na Sérvia ou em Montenegro. Até lá, o endereço fica pendente de migração: uma versão de endereço só pode apontar para um país vigente durante toda a sua janela. O mesmo vale para Cad_Participante.ID_Pais_Origem.

3.4. Regra geral dos cadastros oficiais (confirmada por Alberto)

Alberto confirmou: troca de código oficial é sempre um registro novo, para manter o histórico. A regra do país vale para todo cadastro oficial com código publicado por um órgão: só o nome ou a descrição mudou → nova versão do mesmo registro; o código mudou (novo, desdobrado, fundido ou substituído) → registro novo, com o antigo encerrado por Vigencia_Fim e nunca apagado.

Para ligar o código antigo ao novo, cada cadastro oficial que é referenciado por outros cadastros ganha sua própria tabela de sucessão, com a mesma forma de Cad_Pais_Sucessao (origem, sucessor, data, tipo {desmembramento, fusao, incorporacao, novo_codigo}, observação): Cad_Municipio_Sucessao (endereços), Cad_NCM_Sucessao (produtos — atualização da TIPI), Cad_NBS_Sucessao (serviços), Cad_CNAE_Sucessao (atividades da filial), Cad_CFOP_Sucessao (regras e sugestões do Motor de Regras), Cad_Natureza_Juridica_Sucessao, Cad_Moeda_Sucessao (troca de moeda, como nas reformas monetárias) e Cad_Cst_Sucessao/Cad_Cclasstrib_Sucessao (tabelas da reforma tributária). Uma tabela por cadastro, e não uma tabela genérica, para que o banco garanta as duas referências.

Comportamento de aplicação, igual ao do país: quando um código é encerrado, o sistema lista os registros que ainda o usam (produtos com o NCM, filiais com o CNAE, endereços com o município). Na sucessão 1 para 1, propõe a troca e o usuário confirma; no desdobramento, o usuário escolhe o código de cada um. Cada troca gera nova versão no cadastro afetado — o histórico do produto, da filial ou do endereço permanece, e documentos antigos continuam com o código da época.

3.3. Cad_Estado e Cad_Municipio — só brasileiros (confirmado por Alberto)

Proposta: Cad_Estado e Cad_Municipio passam a ser os cadastros oficiais do IBGE — só Brasil. O endereço no exterior usa campos de texto (Cidade_Exterior, Regiao_Exterior, Codigo_Postal_Exterior), como a própria NF-e exige. Isso substitui a ideia da revisão 3 da Fase 0 de cadastrar divisões administrativas de outros países, que ficou sem uso: nenhum documento fiscal brasileiro pede código de estado ou município estrangeiro.

Cad_Estado

Unidade federativa, pelo código do IBGE.

*Vigência: sim.*

|                     |                          |                                                                                                                           |
|---------------------|--------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Campo**           | **Tipo lógico**          | **Descrição / regra**                                                                                                     |
| **ID_Estado**       | *identificador*          | —                                                                                                                         |
| **Codigo_IBGE**     | *texto (2) — identidade* | Código da UF (ex.: 35 = SP). O primeiro dígito é a região (1 N, 2 NE, 3 SE, 4 S, 5 CO) — derivável, sem campo próprio.    |
| **Sigla**           | *texto (2)*              | Desmembrado do antigo "Sigla / Nome". NF-e e SPED usam a sigla.                                                           |
| **Nome**            | *texto*                  | —                                                                                                                         |
| **Vigencia_Inicio** | *data*                   | Primeiro dia em que esta versão vale.                                                                                     |
| **Vigencia_Fim**    | *data*                   | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia** | *texto, opcional*        | Por que esta versão foi criada.                                                                                           |

Cad_Municipio

Município, pelo código do IBGE — amarrado ao estado.

*Vigência: sim — município criado, instalado ou com nome corrigido.*

|                     |                                        |                                                                                                                                                                                                                      |
|---------------------|----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**           | **Tipo lógico**                        | **Descrição / regra**                                                                                                                                                                                                |
| **ID_Municipio**    | *identificador*                        | —                                                                                                                                                                                                                    |
| **Codigo_IBGE**     | *texto (7) — identidade*               | 2 dígitos da UF + 4 do município + 1 dígito verificador (ex.: 3550308 = São Paulo). Regra: os 2 primeiros dígitos têm de ser iguais a Cad_Estado.Codigo_IBGE do ID_Estado, e o dígito verificador tem de ser válido. |
| **Codigo_Siafi**    | *texto (4), opcional*                  | Novo. Código TOM/SIAFI, usado pela Receita no cadastro do CNPJ — necessário para converter o município devolvido pelo auto-cadastro (Origem_Cadastro = auto_receita).                                                |
| **Nome**            | *texto*                                | Nome oficial — muda por lei ou correção de grafia do IBGE, em nova versão.                                                                                                                                           |
| **ID_Estado**       | *referência (Cad_Estado) — identidade* | —                                                                                                                                                                                                                    |
| **Vigencia_Inicio** | *data*                                 | Primeiro dia em que esta versão vale.                                                                                                                                                                                |
| **Vigencia_Fim**    | *data*                                 | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente).                                                                                            |
| **Motivo_Vigencia** | *texto, opcional*                      | Por que esta versão foi criada.                                                                                                                                                                                      |

4\. Estabelecimento Próprio como Participante (D-2, V-07, V-09, J-01)

A matriz e cada filial passam a ser, cada uma, um Cad_Participante. CNPJ, razão social, endereço e inscrições ficam uma única vez, no participante — o mesmo usado quando a filial compra ou vende para outra empresa do grupo. Cad_Empresa e Cad_Filial ficam só com o que é da estrutura do grupo e dos parâmetros do sistema.

Cad_Empresa

A pessoa jurídica do grupo. Dados cadastrais oficiais vêm do participante da filial marcada como matriz.

*Vigência: sim. Removido: CNPJ (passa a ser o do participante da matriz).*

|                                   |                                                |                                                                                                                           |
|-----------------------------------|------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Campo**                         | **Tipo lógico**                                | **Descrição / regra**                                                                                                     |
| **ID_Empresa**                    | *identificador*                                | —                                                                                                                         |
| **Nome_Empresa**                  | *texto*                                        | Nome interno de exibição. A razão social oficial é a do participante da matriz.                                           |
| **ID_Natureza_Juridica**          | *referência (Cad_Natureza_Juridica, opcional)* | Sem alteração.                                                                                                            |
| **ID_Moeda_Funcional**            | *referência (Cad_Moeda)*                       | Sem alteração.                                                                                                            |
| **Modo_Custo_Medio**              | *enumeração {diario, mensal}*                  | Sem alteração.                                                                                                            |
| **Controla_Custo_Medio_Por_Lote** | *booleano*                                     | Sem alteração.                                                                                                            |
| **Meses_Limite_Curto_Prazo**      | *número*                                       | Sem alteração.                                                                                                            |
| **Vigencia_Inicio**               | *data*                                         | Primeiro dia em que esta versão vale.                                                                                     |
| **Vigencia_Fim**                  | *data*                                         | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia**               | *texto, opcional*                              | Por que esta versão foi criada.                                                                                           |

Cad_Filial

O estabelecimento (matriz ou filial).

*Vigência: sim. Removido: CNPJ.*

|                                  |                                                    |                                                                                                                                                             |
|----------------------------------|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                        | **Tipo lógico**                                    | **Descrição / regra**                                                                                                                                       |
| **ID_Filial**                    | *identificador*                                    | —                                                                                                                                                           |
| **ID_Empresa**                   | *referência (Cad_Empresa) — identidade*            | —                                                                                                                                                           |
| **ID_Participante**              | *referência (Cad_Participante) — identidade*       | Novo. O próprio estabelecimento como participante (Cad_Participante_Classe = estabelecimento_proprio). CNPJ, razão social, endereço e inscrições vêm daqui. |
| **Indicador_Matriz**             | *booleano*                                         | Novo. Exatamente uma filial por empresa com verdadeiro.                                                                                                     |
| **Nome_Filial**                  | *texto*                                            | Nome interno de exibição.                                                                                                                                   |
| **ID_Categoria_Sindical_Padrao** | *referência (Cad_Rh_Categoria_Sindical, opcional)* | Sem alteração.                                                                                                                                              |
| **Vigencia_Inicio**              | *data*                                             | Primeiro dia em que esta versão vale.                                                                                                                       |
| **Vigencia_Fim**                 | *data*                                             | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente).                                   |
| **Motivo_Vigencia**              | *texto, opcional*                                  | Por que esta versão foi criada.                                                                                                                             |

*Aposentadas: Cad_Empresa_Endereco, Cad_Filial_Endereco, Cad_Empresa_Inscricao e Cad_Filial_Inscricao — substituídas por Cad_Participante_Endereco e pela nova Cad_Participante_Inscricao. As referências a elas em Estoque e em Contabilidade & Fiscal (NIRE no SPED Contábil) passam a apontar para as do participante da filial.*

Cad_Participante

Mostrados só os campos novos ou alterados neste bloco; os demais seguem como estão.

*Vigência: sim.*

|                         |                                                                               |                                                                                                                                                                                                                                                                                                                              |
|-------------------------|-------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**               | **Tipo lógico**                                                               | **Descrição / regra**                                                                                                                                                                                                                                                                                                        |
| **Documento_Principal** | *texto (14) alfanumérico*                                                     | Alterado (J-01). CPF, ou CNPJ no formato alfanumérico da IN RFB 2.229/2024: letras e números nas 12 primeiras posições, 2 dígitos verificadores numéricos, sem máscara. Validação do dígito verificador pelo novo cálculo (valor de cada caractere = código ASCII − 48), que também vale para os CNPJs numéricos existentes. |
| **CNPJ_Raiz**           | *texto (8), calculado*                                                        | Alterado (J-01): os 8 primeiros caracteres (não mais "dígitos") do CNPJ.                                                                                                                                                                                                                                                     |
| **Nome_Fantasia**       | *texto, opcional*                                                             | Novo — já vem do cartão CNPJ no auto-cadastro.                                                                                                                                                                                                                                                                               |
| **ID_Pais_Origem**      | *referência (Cad_Pais)*                                                       | Mesmo tratamento do endereço quando o país se extingue (seção 3.2).                                                                                                                                                                                                                                                          |
| **Tipo_Alteracao**      | *enumeração {cadastro_inicial, alteracao, sucessao_pais, correcao_cadastral}* | Novo. Por que esta versão nasceu. correcao_cadastral corrige um erro sem parecer uma mudança real.                                                                                                                                                                                                                           |
| **ID_Pais_Sucessao**    | *referência (Cad_Pais_Sucessao, opcional)*                                    | Novo. Preenchido só quando Tipo_Alteracao = sucessao_pais.                                                                                                                                                                                                                                                                   |
| **Vigencia_Inicio**     | *data*                                                                        | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                                                                                        |
| **Vigencia_Fim**        | *data*                                                                        | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente).                                                                                                                                                                                                    |
| **Motivo_Vigencia**     | *texto, opcional*                                                             | Por que esta versão foi criada.                                                                                                                                                                                                                                                                                              |

*Cad_Participante_Classe.Classe ganha o valor estabelecimento_proprio (e o valor "funcionário" passa a "funcionario", sem acento, como os demais valores de enumeração).*

Cad_Participante_Endereco

Endereço do participante — agora também da matriz e das filiais.

*Vigência: sim. Removidos: ID_Estado (derivado do município) e o campo composto "Numero / Complemento / Bairro".*

|                            |                                                                                      |                                                                                                                                          |
|----------------------------|--------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                  | **Tipo lógico**                                                                      | **Descrição / regra**                                                                                                                    |
| **ID_Endereco**            | *identificador*                                                                      | —                                                                                                                                        |
| **ID_Participante**        | *referência (Cad_Participante) — identidade*                                         | —                                                                                                                                        |
| **Tipo_Endereco**          | *enumeração {fiscal, cobranca, entrega, outro} — identidade*                         | "cobrança" passa a "cobranca".                                                                                                           |
| **Cep**                    | *texto (8)*                                                                          | Obrigatório para endereço no Brasil — NF-e, CT-e, NFS-e, eSocial e boleto registrado. Só dígitos, sem máscara.                           |
| **ID_Tipo_Logradouro**     | *referência (Cad_Classe_Sistema, domínio = tipo_logradouro, opcional)*               | Rua, avenida, rodovia etc. — Tabela 20 do eSocial.                                                                                       |
| **Logradouro**             | *texto*                                                                              | Só o nome do logradouro — número, complemento e bairro têm campo próprio.                                                                |
| **Numero**                 | *texto*                                                                              | Texto, porque aceita "S/N" e numeração com letra.                                                                                        |
| **Complemento**            | *texto, opcional*                                                                    | —                                                                                                                                        |
| **Bairro**                 | *texto, opcional*                                                                    | Obrigatório para endereço no Brasil.                                                                                                     |
| **ID_Municipio**           | *referência (Cad_Municipio, opcional)*                                               | Obrigatório para endereço no Brasil. O estado sai do município — não há mais ID_Estado no endereço.                                      |
| **ID_Pais**                | *referência (Cad_Pais)*                                                              | —                                                                                                                                        |
| **Cidade_Exterior**        | *texto, opcional*                                                                    | Só para endereço fora do Brasil — segue a regra da NF-e (município 9999999, "EXTERIOR", UF "EX"), sem cadastrar municípios estrangeiros. |
| **Regiao_Exterior**        | *texto, opcional*                                                                    | Estado, província ou região no exterior.                                                                                                 |
| **Codigo_Postal_Exterior** | *texto, opcional*                                                                    | Código postal no exterior.                                                                                                               |
| **Tipo_Alteracao**         | *enumeração {cadastro_inicial, mudanca_endereco, sucessao_pais, correcao_cadastral}* | Novo (V-04a).                                                                                                                            |
| **ID_Pais_Sucessao**       | *referência (Cad_Pais_Sucessao, opcional)*                                           | Novo. Só quando Tipo_Alteracao = sucessao_pais.                                                                                          |
| **Vigencia_Inicio**        | *data*                                                                               | Primeiro dia em que esta versão vale.                                                                                                    |
| **Vigencia_Fim**           | *data*                                                                               | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente).                |
| **Motivo_Vigencia**        | *texto, opcional*                                                                    | Por que esta versão foi criada.                                                                                                          |

*Cad_Local_Estoque_Endereco (Estoque) recebe exatamente o mesmo conjunto de campos de endereço, sem Tipo_Endereco e sem o bloco de sucessão.*

Cad_Participante_Inscricao

Nova. Todas as inscrições do participante numa tabela tipada — substitui Cad_Empresa_Inscricao e Cad_Filial_Inscricao e já recebe as do Bloco 2.

*Vigência: sim — a inscrição muda com a mudança de endereço ou de situação cadastral.*

|                        |                                                                                     |                                                                                                                           |
|------------------------|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Campo**              | **Tipo lógico**                                                                     | **Descrição / regra**                                                                                                     |
| **ID_Inscricao**       | *identificador*                                                                     | —                                                                                                                         |
| **ID_Participante**    | *referência (Cad_Participante) — identidade*                                        | —                                                                                                                         |
| **Tipo_Inscricao**     | *enumeração {estadual, estadual_substituto, municipal, suframa, nire} — identidade* | estadual_substituto: IE de substituto tributário em outra UF.                                                             |
| **ID_Estado**          | *referência (Cad_Estado, opcional) — identidade*                                    | UF da inscrição — estadual, estadual_substituto e nire.                                                                   |
| **ID_Municipio**       | *referência (Cad_Municipio, opcional) — identidade*                                 | Município da inscrição municipal.                                                                                         |
| **Numero_Inscricao**   | *texto, opcional*                                                                   | Vazio quando o participante é isento ou não contribuinte.                                                                 |
| **Indicador_IE**       | *enumeração {contribuinte, isento, nao_contribuinte}, opcional*                     | Só em Tipo_Inscricao = estadual — é o indicador da IE do destinatário na NF-e.                                            |
| **ID_Junta_Comercial** | *referência (Cad_Junta_Comercial, opcional)*                                        | Só em Tipo_Inscricao = nire.                                                                                              |
| **Vigencia_Inicio**    | *data*                                                                              | Primeiro dia em que esta versão vale.                                                                                     |
| **Vigencia_Fim**       | *data*                                                                              | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia**    | *texto, opcional*                                                                   | Por que esta versão foi criada.                                                                                           |

5\. Cadastros Únicos (V-08, V-10, V-11)

5.1. Cad_Imposto — um único catálogo de tributos

Cad_Imposto

Absorve o domínio tipo_tributo de Cad_Classe_Sistema, que é aposentado.

*Vigência: sim (V-03).*

|                     |                                                            |                                                                                                                           |
|---------------------|------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Campo**           | **Tipo lógico**                                            | **Descrição / regra**                                                                                                     |
| **ID_Imposto**      | *identificador*                                            | —                                                                                                                         |
| **Sigla**           | *texto — identidade*                                       | Desmembrado do antigo "Sigla / Nome". Ex.: ICMS, IPI, PIS, COFINS, ISS, CBS, IBS, IS, IRPJ, CSLL, IRRF, INSS.             |
| **Nome**            | *texto*                                                    | —                                                                                                                         |
| **Esfera**          | *enumeração {federal, estadual, municipal, compartilhada}* | Novo. compartilhada: IBS (estados e municípios, via Comitê Gestor).                                                       |
| **Natureza**        | *enumeração {consumo, renda, folha, patrimonio, outro}*    | Novo.                                                                                                                     |
| **Vigencia_Inicio** | *data*                                                     | Primeiro dia em que esta versão vale.                                                                                     |
| **Vigencia_Fim**    | *data*                                                     | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia** | *texto, opcional*                                          | Por que esta versão foi criada.                                                                                           |

|                                                                        |                                        |                |
|------------------------------------------------------------------------|----------------------------------------|----------------|
| **Onde**                                                               | **Mudança**                            | **Observação** |
| **Cad_Cst.ID_Tipo_Tributo (Contabilidade & Fiscal)**                   | → ID_Imposto, referência (Cad_Imposto) | *—*            |
| **Mov_Apuracao_Tributo_Item.ID_Tipo_Tributo (Contabilidade & Fiscal)** | → ID_Imposto, referência (Cad_Imposto) | *—*            |
| **Mov_Credito_Fiscal.ID_Tipo_Tributo (Contabilidade & Fiscal)**        | → ID_Imposto, referência (Cad_Imposto) | *—*            |
| **Cad_Classe_Sistema.Dominio = tipo_tributo (Fase 0)**                 | Aposentado                             | *—*            |

5.2. Cad_Instituicao_Financeira

Cad_Instituicao_Financeira

Nova. Cadastro de instituições do BACEN — substitui Codigo_Banco em texto livre.

*Vigência: sim.*

|                               |                          |                                                                                                                           |
|-------------------------------|--------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Campo**                     | **Tipo lógico**          | **Descrição / regra**                                                                                                     |
| **ID_Instituicao_Financeira** | *identificador*          | —                                                                                                                         |
| **Codigo_Ispb**               | *texto (8) — identidade* | Exigido em PIX e TED. Toda instituição participante do SPB tem.                                                           |
| **Codigo_Compe**              | *texto (3), opcional*    | Código de compensação (ex.: 341, 001, 237). Algumas instituições de pagamento não têm.                                    |
| **Nome**                      | *texto*                  | —                                                                                                                         |
| **Vigencia_Inicio**           | *data*                   | Primeiro dia em que esta versão vale.                                                                                     |
| **Vigencia_Fim**              | *data*                   | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| **Motivo_Vigencia**           | *texto, opcional*        | Por que esta versão foi criada.                                                                                           |

*Cad_Conta_Bancaria (Tesouraria) e Cad_Participante_Dados_Bancarios (Fase 0): Codigo_Banco → ID_Instituicao_Financeira. Cad_Participante_Dados_Bancarios ganha também Digito_Agencia e Digito_Conta, que só existiam em Cad_Conta_Bancaria.*

5.3. Tipo do item do SPED — com uma correção do relatório

Cad_Produto_Servico ganha ID_Tipo_Item_Sped (referência a Cad_Classe_Sistema, novo domínio tipo_item_sped: 00 mercadoria para revenda, 01 matéria-prima, 02 embalagem, 03 produto em processo, 04 produto acabado, 05 subproduto, 06 produto intermediário, 07 material de uso e consumo, 08 ativo imobilizado, 09 serviços, 10 outros insumos, 99 outras), com vigência — a mudança de destinação muda o tipo.

Correção do relatório (V-11): ali eu disse que Classificacao_Producao (Produção) seria aposentada por ser derivável. Não é por inteiro. O valor maquina_propria não é um tipo fiscal — marca os modelos que geram Cad_Equipamento ao serem vendidos, rastreados por número de série — e o valor intermediario de Produção (semi-acabado fabricado por outra ordem) corresponde ao 03 do SPED, não ao 06, que no Guia Prático é o item consumido no processo sem integrar o produto. Proposta: materia_prima, intermediario e acabado passam a ser lidos de Tipo_Item_Sped (01, 03, 04); maquina_propria vira o booleano Gera_Equipamento_Rastreado em Cad_Produto_Servico_Dados_Producao; e Classificacao_Producao é aposentada.

6\. Estrutura do Dicionário (V-14, V-15, V-16, V-17)

6.1. Campos compostos desmembrados (V-15)

|                                                                              |                                                                               |                                                      |
|------------------------------------------------------------------------------|-------------------------------------------------------------------------------|------------------------------------------------------|
| **Entidade**                                                                 | **Hoje**                                                                      | **Proposta**                                         |
| **Cad_Estado, Cad_Unidade_Medida, Cad_Imposto (Fase 0)**                     | Sigla / Nome                                                                  | *Sigla; Nome*                                        |
| **Cad_Participante_Endereco (Fase 0), Cad_Local_Estoque_Endereco (Estoque)** | Numero / Complemento / Bairro                                                 | *Numero; Complemento; Bairro (seção 4)*              |
| **Cad_Empresa_Endereco, Cad_Filial_Endereco (Fase 0)**                       | Numero / Complemento / Bairro                                                 | *Aposentadas (seção 4)*                              |
| **Cad_Regua_Faixa (Fase 0)**                                                 | Valor_Min / Valor_Max                                                         | *Valor_Minimo; Valor_Maximo*                         |
| **Cad_Dimensao_Contabil_Valor (Fase 0)**                                     | Codigo / Descricao                                                            | *Codigo; Descricao*                                  |
| **Cad_Periodo_Fechamento (Fase 0)**                                          | Ano / Mes                                                                     | *Competencia*                                        |
| **Mov_Rh_Beneficio_Taxa_Global (Folha & RH)**                                | Competencia_Ano / Competencia_Mes                                             | *Competencia*                                        |
| **Cad_Documento_Vinculo (Fase 0)**                                           | Entidade_Relacionada_Tipo / ID_Entidade_Relacionada                           | *Entidade_Relacionada_Tipo; ID_Entidade_Relacionada* |
| **Mov_Compromisso_Orcamentario (Planejamento)**                              | Origem_Tipo / ID_Origem                                                       | *Origem_Tipo; ID_Origem*                             |
| **Mov_Pedido_Item (Compras)**                                                | Data_Inicio_Servico / Data_Fim_Servico                                        | *Data_Inicio_Servico; Data_Fim_Servico*              |
| **Mov_Nota_Fiscal_Entrada (Compras), Mov_Nota_Fiscal_Saida (CRM & Vendas)**  | Numero / Serie                                                                | *Numero; Serie*                                      |
| **Mov_Nota_Fiscal_Entrada (Compras)**                                        | Data_Emissao / Data_Entrada                                                   | *Data_Emissao; Data_Entrada*                         |
| **Mov_Pedido_Item_Renegociacao (Compras)**                                   | ID_Produto_Servico_Anterior / \_Novo; Data_Entrega_Prevista_Anterior / \_Nova | *Quatro campos próprios*                             |
| **Mov_Devolucao_Compra (Compras), Mov_Devolucao_Venda (CRM & Vendas)**       | Numero_Nota_Devolucao / Serie                                                 | *Numero_Nota_Devolucao; Serie_Nota_Devolucao*        |
| **Mov_Inventario_Nota_Fiscal_Ajuste (Estoque)**                              | Numero_Nota_Fiscal / Serie_Nota_Fiscal                                        | *Numero_Nota_Fiscal; Serie_Nota_Fiscal*              |
| **Mov_Expedicao_Trecho (Expedição)**                                         | Local_Origem_Descricao / Local_Destino_Descricao                              | *Local_Origem_Descricao; Local_Destino_Descricao*    |

*Novo tipo lógico "competência" na convenção da Fase 0: mês e ano de referência, guardado como o primeiro dia do mês — usado em todo campo Competencia do dicionário.*

6.1-A. Regra permanente e casos adicionais

Alberto confirmou a regra: evitar campo composto e desmembrar sempre que houver. Ela entra na convenção da Fase 0 como regra permanente — um campo guarda uma única informação; nenhuma combinação de valores nem lista num campo de texto; uma lista vira tabela associativa. Com essa regra, uma segunda varredura encontrou mais dois casos, além dos 23 do relatório:

- Oito campos com o tipo solto "Ano/Mês" passam ao tipo lógico competência: Mov_Ativo_Depreciacao.Periodo (Fase 0); Mov_Estoque_Fechamento_Custo_Medio.Periodo_Fechado (Estoque); Mov_Apontamento_Driver.Periodo, Mov_Apontamento_Custo_Area.Periodo, Mov_Ordem_Producao_Custo_Rateio_Detalhe.Periodo e Mov_Ordem_Producao_Custo_Mao_Obra_Direta_Detalhe.Periodo (Produção); Mov_Lancamento_Consolidacao.Data_Referencia (Contabilidade & Fiscal). O oitavo, Cad_Estoque_Periodo_Custo_Medio.Periodo_Aberto, sai com a entidade (V-14).

- Cad_Cclasstrib.Documentos_Aplicaveis (Contabilidade & Fiscal) é uma lista em texto ("NF-e, CT-e, NFS-e..."). Vira a tabela associativa Cad_Cclasstrib_Documento (ID_Cclasstrib, ID_Tipo_Documento_Fiscal — domínio tipo_documento_fiscal, que já existe em Cad_Classe_Sistema), com PK composta pelos dois.

*A mesma regra vale para o que vem nos Blocos 2 e 3: os "CSTs permitidos" do benefício fiscal do ICMS e os "códigos de receita associados" da natureza do rendimento, que aparecem assim no relatório, já nascem como tabelas associativas.*

6.2. Chaves primárias declaradas (V-16)

Regra: associação sem vigência usa chave composta pelas FKs; histórico ou associação com vigência ganha ID próprio (seção 2.2); extensão 1:1 compartilha a chave da entidade-pai; movimento com valores ganha ID próprio.

|                                                |                                                             |                            |
|------------------------------------------------|-------------------------------------------------------------|----------------------------|
| **Entidade**                                   | **Chave primária**                                          | **Módulo**                 |
| **Cad_Participante_Email_Tipo_Notificacao**    | (ID_Email, ID_Tipo_Notificacao)                             | *Fase 0*                   |
| **Cad_Participante_Classe**                    | ID_Participante_Classe (novo)                               | *Fase 0*                   |
| **Cad_Produto_Servico_Dados_Produto**          | ID_Dados_Produto (novo)                                     | *Fase 0*                   |
| **Cad_Produto_Servico_Dados_Servico**          | ID_Dados_Servico (novo)                                     | *Fase 0*                   |
| **Cad_Produto_Servico_Codigo_Municipal**       | ID_Codigo_Municipal (novo)                                  | *Fase 0*                   |
| **Cad_Produto_Servico_Transportadora**         | ID_Produto_Transportadora (novo)                            | *Fase 0*                   |
| **Cad_Grupo_Economico_Membro**                 | ID_Grupo_Economico_Membro (novo)                            | *Fase 0*                   |
| **Cad_Grupo_Societario_Membro**                | ID_Grupo_Societario_Membro (novo)                           | *Fase 0*                   |
| **Mov_Pre_Cadastro_Conversao**                 | ID_Pre_Cadastro (um pré-cadastro converte uma vez)          | *Fase 0*                   |
| **Cad_Regua_Aprovador_Escopo**                 | ID_Aprovador_Escopo (novo)                                  | *Fase 0*                   |
| **Cad_Dimensao_Contabil_Empresa**              | ID_Dimensao_Empresa (novo)                                  | *Fase 0*                   |
| **Cad_Plano_de_Contas_Empresa**                | ID_Plano_Empresa (novo)                                     | *Fase 0*                   |
| **Mov_Lancamento_Dimensao**                    | (ID_Lancamento, ID_Dimensao)                                | *Fase 0*                   |
| **Cad_Usuario_Perfil**                         | ID_Usuario_Perfil (novo)                                    | *Fase 0*                   |
| **Cad_Orcamento_Item_Dimensao**                | (ID_Item, ID_Dimensao)                                      | *Planejamento & Orçamento* |
| **Mov_Pedido_Item_Destinacao**                 | ID_Pedido_Item_Destinacao (novo)                            | *Compras*                  |
| **Mov_Cotacao_Proposta_Item**                  | (ID_Proposta, ID_Item_Cotacao)                              | *Compras*                  |
| **Mov_Nota_Fiscal_Entrada_Item_Destinacao**    | ID_Nota_Item_Destinacao (novo)                              | *Compras*                  |
| **Cad_Tipo_Movimento_Estoque_Empresa**         | ID_Tipo_Movimento_Empresa (novo)                            | *Estoque*                  |
| **Cad_Produto_Servico_Dados_Producao**         | ID_Produto_Servico (compartilhada, 1:1)                     | *Produção*                 |
| **Cad_Area_Producao**                          | ID_Valor (compartilhada com Cad_Dimensao_Contabil_Valor)    | *Produção*                 |
| **Cad_Area_Producao_Driver**                   | ID_Area_Producao_Driver (novo)                              | *Produção*                 |
| **Mov_Expedicao_Trecho_Precedencia**           | (ID_Trecho_Predecessor, ID_Trecho_Sucessor)                 | *Expedição*                |
| **Mov_Rh_Vaga_Candidato_Etapa_Avaliador_Nota** | (ID_Vaga_Candidato_Etapa_Avaliador, ID_Criterio)            | *Folha & RH*               |
| **Mov_Rh_Avaliacao_Desempenho_Avaliador_Nota** | (ID_Avaliacao_Desempenho_Avaliador, ID_Criterio_Desempenho) | *Folha & RH*               |
| **Cad_Rh_Verba_Tipo_Vinculo**                  | (ID_Verba, Tipo_Vinculo)                                    | *Folha & RH*               |
| **Cad_Rh_Verba_Filial**                        | (ID_Verba, ID_Filial)                                       | *Folha & RH*               |
| **Cad_Rh_Escopo_Usuario**                      | ID_Escopo_Usuario (novo — os filtros são opcionais)         | *Folha & RH*               |
| **Cad_Rh_Reajuste_Coletivo_Faixa**             | ID_Faixa (novo)                                             | *Folha & RH*               |
| **Cad_Rh_Beneficio_Regra_Dependente**          | (ID_Beneficio, ID_Tipo_Dependente)                          | *Folha & RH*               |
| **Mov_Rh_Beneficio_Adesao_Contribuicao**       | ID_Adesao_Contribuicao (novo)                               | *Folha & RH*               |
| **Mov_Rh_Beneficio_Adesao_Dependente**         | (ID_Adesao, ID_Dependente)                                  | *Folha & RH*               |

*A 33ª entidade da lista do relatório, Cad_Estoque_Periodo_Custo_Medio, sai do modelo (V-14): vira parágrafo histórico no documento de Estoque, como Cad_ClassTrib na Fase 0.*

6.3. Mesmo nome, significado diferente (V-17)

Depois de revisar caso a caso, só dois campos mudam de nome, porque o significado é outro: Cad_Rh_Pensao_Alimenticia.Base_Calculo (uma enumeração do tipo de base) → Base_Calculo_Tipo; Mov_Rh_Estagio_Probatorio_Avaliacao.Parecer (enumeração favorável/desfavorável) → Parecer_Resultado. Os demais ficam como estão, de propósito: Valor e Fonte têm o sentido do contexto de cada tabela, e as datas de abertura e conclusão de Folha & RH são datas jurídicas, sem hora, diferentes das ordens de Produção e dos chamados do Portal.

7\. CNPJ Alfanumérico (J-01)

Nova convenção na Fase 0 — tipo lógico "CNPJ": texto de 14 posições, sem máscara, com letras (A a Z) e números nas 12 primeiras posições e 2 dígitos verificadores numéricos; o dígito verificador usa o valor de cada caractere igual ao código ASCII menos 48, o que dá o mesmo resultado do cálculo antigo para os CNPJs numéricos. Vale desde 31/07/2026 para novas inscrições (IN RFB 2.229/2024, atualizada pela IN RFB 2.333/2026); os CNPJs existentes não mudam.

|                                                                                    |                                                  |                                        |
|------------------------------------------------------------------------------------|--------------------------------------------------|----------------------------------------|
| **Onde**                                                                           | **Mudança**                                      | **Observação**                         |
| **Cad_Participante.Documento_Principal (Fase 0)**                                  | Tipo lógico CNPJ quando PJ                       | *Seção 4*                              |
| **Cad_Participante.CNPJ_Raiz (Fase 0) e suas 9 menções em Contas a Pagar/Receber** | "8 primeiros dígitos" → "8 primeiros caracteres" | *—*                                    |
| **Cad_Empresa.CNPJ, Cad_Filial.CNPJ (Fase 0)**                                     | Removidos — passam a ser o do participante       | *D-2*                                  |
| **Chave_Acesso (Compras, CRM & Vendas, Estoque)**                                  | "texto (44 dígitos)" → "texto (44 caracteres)"   | *A chave incorpora o CNPJ do emitente* |
| **Cad_Rh_Categoria_Sindical.Sindicato_Cnpj (Folha & RH) e demais campos de CNPJ**  | Tipo lógico CNPJ                                 | *—*                                    |
| **Cad_Participante_Dados_Bancarios.Tipo_Chave_Pix = cpf_cnpj (Fase 0)**            | Aceita CNPJ alfanumérico                         | *—*                                    |

8\. Impacto por Documento

|                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |                 |
|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **Documento**                                  | **O que muda**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | **Efeito**      |
| **Fase 0 — Dicionário de Dados**               | Convenção de vigência (seção 2) e trio em todas as tabelas; exceção de saldo de período fechado e Mov_Saldo_Contabil/\_Dimensao; sequência de fechamento, reabertura em cascata e Mov_Periodo_Fechamento_Evento; Cad_Pais/Versao/Sucessao; tabelas de sucessão dos cadastros oficiais (seção 3.4); Cad_Estado; Cad_Municipio; Cad_Empresa; Cad_Filial; Cad_Participante; Cad_Participante_Endereco; nova Cad_Participante_Inscricao; 4 aposentadas; Cad_Imposto; Cad_Instituicao_Financeira; tipo_item_sped; campos compostos; PKs; CNPJ | *Revisão 41*    |
| **Estoque**                                    | Mov_Saldo_Estoque e Mov_Saldo_Estoque_Valor; Cad_Local_Estoque_Endereco; referências a Cad_Filial_Endereco; Mov_Inventario_Nota_Fiscal_Ajuste; Cad_Estoque_Periodo_Custo_Medio rebaixada; PK de Cad_Tipo_Movimento_Estoque_Empresa; Chave_Acesso                                                                                                                                                                                                                                                                                         | *Nova revisão*  |
| **Compras**                                    | Nota fiscal, renegociação, devolução, destinações e cotação (campos e PKs); Chave_Acesso                                                                                                                                                                                                                                                                                                                                                                                                                                                 | *Nova revisão*  |
| **CRM & Vendas**                               | Nota fiscal de saída e devolução; Chave_Acesso                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | *Nova revisão*  |
| **Produção**                                   | Classificacao_Producao → Gera_Equipamento_Rastreado; PKs de Dados_Producao, Area_Producao e Area_Producao_Driver                                                                                                                                                                                                                                                                                                                                                                                                                         | *Nova revisão*  |
| **Expedição**                                  | Mov_Expedicao_Trecho; PK de Mov_Expedicao_Trecho_Precedencia                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | *Nova revisão*  |
| **Planejamento & Orçamento**                   | Mov_Compromisso_Orcamentario; PK de Cad_Orcamento_Item_Dimensao                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | *Nova revisão*  |
| **Tesouraria**                                 | Cad_Conta_Bancaria → Cad_Instituicao_Financeira                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | *Nova revisão*  |
| **Contabilidade & Fiscal**                     | tipo_tributo → Cad_Imposto (3 FKs); NIRE via Cad_Participante_Inscricao                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | *Nova revisão*  |
| **Contas a Pagar/Receber**                     | CNPJ_Raiz (texto)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | *Nova revisão*  |
| **Folha & RH**                                 | Nomes de vigência; Categoria sindical com vigência; Base_Calculo_Tipo; Parecer_Resultado; PKs; Competencia; Sindicato_Cnpj                                                                                                                                                                                                                                                                                                                                                                                                               | *Nova revisão*  |
| **Gestão de Contratos**                        | Cad_Gestao_Contrato_Item com vigência e trio padrão                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | *Nova revisão*  |
| **Portal do Cliente**                          | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | *Sem alteração* |
| **Modelo entidade-relacional (14 documentos)** | Tabelas de identidade e versão, novas entidades e PKs                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | *Regerado*      |

9\. Pontos para Confirmar Antes de Consolidar

Todos os pontos confirmados por Alberto: fim de vigência inclusivo (seção 2.1); Cad_Estado e Cad_Municipio só brasileiros (seção 3.3); troca de código oficial sempre como registro novo, com tabela de sucessão (seções 3.1 e 3.4); regra permanente contra campo composto (seção 6.1-A); correção do V-11 — Classificacao_Producao aposentada, maquina_propria como Gera_Equipamento_Rastreado e intermediario como 03 do SPED (seção 5.3).

**Desde a última versão entraram a seção 2.1-A (fim de vigência sempre preenchido, 31/12/9999 quando indefinido) e a seção 2.5 (saldos contábeis e de estoque guardados por período fechado), ambas definidas por Alberto, além da seção 3.4 (tabelas de sucessão dos cadastros oficiais). Para o Bloco 1 entrar nos documentos, basta dizer "consolidar".**

Anexo A — Cadastros Mestres com Vigência (Identidade + Versão)

- Fase 0 (28): Cad_Classe_Sistema, Cad_Pais, Cad_Estado, Cad_Municipio, Cad_NCM, Cad_CFOP, Cad_Moeda, Cad_NBS, Cad_Natureza_Juridica, Cad_Participante, Cad_Participante_Endereco, Cad_Participante_Email, Cad_Participante_Dependente, Cad_Produto_Servico, Cad_Produto_Servico_Dimensao_Valor, Cad_Destinacao, Cad_Empresa, Cad_Filial, Cad_CNAE, Cad_Motor_Regra, Cad_Aliquota, Cad_Regua_Aprovacao, Cad_Regua_Faixa, Cad_Regua_Aprovador, Cad_Dimensao_Contabil_Valor, Cad_Plano_de_Contas, Cad_Conta_Contabil, Cad_Ativo_Imobilizado_Classe

- Planejamento & Orçamento (1): Cad_Orcamento

- Produção (3): Cad_Estrutura_Producao, Cad_Estrutura_Producao_Fase, Cad_Equipamento

- Tesouraria (3): Cad_Conta_Bancaria, Cad_Regua_Cobranca, Cad_Regua_Cobranca_Faixa

- Contabilidade & Fiscal (8): Cad_Cronograma_Transicao_Tributaria, Cad_Cst, Cad_Cclasstrib, Cad_Cod_Trib_Dere, Cad_Cronograma_Transicao_Zfm, Cad_Plano_Referencial_Conta, Cad_Estrutura_Demonstrativo, Cad_Participacao_Societaria

- Folha & RH (17): Cad_Rh_Cargo, Cad_Rh_Etapa_Selecao, Cad_Rh_Criterio_Avaliacao, Cad_Rh_Checklist_Documento, Cad_Rh_Motivo_Desligamento, Cad_Rh_Processo_Administrativo_Judicial, Cad_Rh_Criterio_Avaliacao_Desempenho, Cad_Rh_Verba, Cad_Rh_Salario_Adicional, Cad_Rh_Turno, Cad_Rh_Tipo_Evento_Ficha, Cad_Rh_Ambiente_Trabalho, Cad_Rh_Condicao_Risco, Rh_Declaracao_Transparencia_Salarial, Cad_Rh_Beneficio, Cad_Rh_Tabela_Salarial, Cad_Rh_Tabela_Salarial_Step

- Gestão de Contratos (2): Mov_Gestao_Contrato_Medicao, Mov_Gestao_Contrato_Entregavel

Anexo B — Históricos e Associações com Vigência (Linha = Período)

- Fase 0 (28): Cad_Participante_Dados_Bancarios, Cad_Participante_Classe, Cad_Participante_Documento_Fiscal, Cad_Participante_Historico_Cargo, Cad_Participante_Historico_Departamento, Cad_Participante_Historico_Filial, Cad_Participante_Historico_Hierarquia_Comercial, Cad_Participante_Historico_Salario, Cad_Produto_Servico_Dados_Produto, Cad_Produto_Servico_Dados_Servico, Cad_Produto_Servico_Codigo_Municipal, Cad_Produto_Servico_Transportadora, Cad_Empresa_Inscricao, Cad_Empresa_Endereco, Cad_Filial_Inscricao, Cad_Filial_Endereco, Cad_Filial_Atividade, Cad_Empresa_Responsavel, Cad_Empresa_Socio, Cad_Grupo_Economico_Membro, Cad_Grupo_Societario_Membro, Cad_Grupo_Societario_Cadastro_Compartilhado, Cad_Regua_Aprovador_Escopo, Cad_Dimensao_Contabil_Empresa, Cad_Plano_de_Contas_Empresa, Cad_Documento_Versao, Cad_Ativo_Imobilizado_Plano_Manutencao, Cad_Usuario_Perfil

- Estoque (4): Cad_Local_Estoque_Endereco, Cad_Tipo_Movimento_Estoque_Empresa, Mov_Estoque_Custo_Medio, Cad_Estoque_Escopo_Usuario

- Produção (5): Cad_Estrutura_Producao_Subproduto, Cad_Area_Producao_Conta, Cad_Area_Producao_Filtro_Dimensao, Cad_Area_Producao_Driver, Cad_Estrutura_Producao_Fase_Precedencia

- Tesouraria (1): Cad_Banda_Aging

- Contabilidade & Fiscal (7): Cad_Participante_Regime_Ibs_Cbs, Cad_Participante_Regime_Especifico, Cad_Conta_Contabil_Cod_Trib_Dere, Cad_Redutor_Base_Dere, Cad_Conta_Contabil_Referencial, Cad_Conta_Contabil_Intercompany, Cad_Obrigacao_Acessoria

- Folha & RH (10): Cad_Rh_Politica_Retencao_Candidato, Mov_Rh_Estabilidade_Provisoria, Cad_Rh_Escala, Cad_Rh_Politica_Ferias, Rh_Plano_Acao_Equidade, Cad_Rh_Salario_Minimo, Cad_Rh_Limite_Renda_Dependente_Irrf, Cad_Rh_Beneficio_Valor, Mov_Rh_Beneficio_Adesao_Contribuicao, Cad_Rh_Pensao_Alimenticia

- Gestão de Contratos (1): Mov_Gestao_Contrato_Consumo

## Documento 17: Histórico de Decisões — Validação Geral e Bloco 1 (fundação)

*Origem: documento 17 (`17-Historico-Decisoes-Validacao-Bloco1`).*

Continuação do documento 14 (Histórico de Decisões). Cobre a validação geral do dicionário pedida por Alberto em setembro de 2026 e a consolidação do Bloco 1, com a revisão 41 da Fase 0 e as novas revisões dos 11 módulos.

#### Pedido de Alberto

Fazer uma validação geral do dicionário. O pedido cobria:

- duplicidades;
- aderência às bases oficiais: Receita Federal, IBGE, SPED, eSocial, BACEN;
- estrutura de município × estado;
- tabelas base (NCM, CFOP, CST);
- lacunas jurídicas.

O resultado está nos documentos 15 (Relatório de Validação Geral) e 16 (Desenho do Bloco 1).

#### Decisões de Alberto (todas confirmadas antes de consolidar)

##### Vigência

- **Vigência sempre explícita.** Toda tabela com histórico tem Vigencia_Inicio, Vigencia_Fim e Motivo_Vigencia.
- **O fim é inclusivo e sempre preenchido.** Uma versão "válida até 18/04/2018" vale também no dia 18, e a versão seguinte começa no dia 19. Quando o fim é indefinido, grava-se 31/12/9999: é uma data válida e deixa as consultas mais rápidas, porque não há tratamento de nulo.
- **Sempre pensar na otimização das consultas no banco.** As consultas usam BETWEEN, com índice em (chave, Vigencia_Inicio, Vigencia_Fim).
- **Identidade + versão (D-1).** Os cadastros mestres referenciados por outras tabelas viram um par identidade + versão. As FKs sempre apontam para a identidade.

##### Códigos oficiais

- **Troca de código oficial é sempre um registro novo**, para manter o histórico. O novo registro é ligado ao antigo por uma tabela de sucessão própria de cada cadastro. Tabelas criadas: Cad_Pais_Sucessao, Cad_Municipio_Sucessao, NCM, CFOP, Moeda, NBS, Natureza Jurídica, CNAE, Cad_Cst_Sucessao e Cad_Cclasstrib_Sucessao.
- **País: são três situações diferentes, que não podem ser tratadas igual.**
  - Mudança de nome: é só uma nova versão do país.
  - País extinto: gera uma nova versão do endereço do participante, com Tipo_Alteracao = sucessao_pais.
  - Mudança real de país: também gera uma nova versão do endereço do participante, com Tipo_Alteracao = mudanca_endereco.
- **Cad_Estado e Cad_Municipio são só do Brasil.** O endereço no exterior é guardado em texto.

##### Um campo por informação

- **Evitar campos compostos e desmembrá-los sempre que forem encontrados.** Listas viram tabelas associativas. Exemplo: Cad_Cclasstrib_Documento.

##### Saldos

- **Guardar os saldos de período fechado:** Mov_Saldo_Contabil e Mov_Saldo_Contabil_Dimensao na Fase 0; Mov_Saldo_Estoque e Mov_Saldo_Estoque_Valor no Estoque. Hoje o sistema está sem dados e isso não pesaria, mas com anos de uso recalcular todo o histórico afeta diretamente a performance.
- **Não guardar saldo de contas a pagar e a receber** — não faz sentido.

##### Lançamentos e fechamento

- **O lançamento extemporâneo não altera o passado.** Ele é lançado num período aberto e só referencia o período passado, para o SPED.
- **Um lançamento no passado exige reabrir o período**, fazer o ajuste e encerrar de novo.
- **O fechamento é por filial e segue uma sequência:** cronológica, e também entre blocos (Cad_Bloco_Fechamento_Dependencia).

##### Outras decisões

- **Classificacao_Producao foi aposentada.** O valor maquina_propria vira Gera_Equipamento_Rastreado. Os demais valores passam a ser lidos do tipo do item do SPED; o intermediário corresponde a 03.
- **D-2: a filial vira participante.** A matriz e as filiais passam a ser participantes. Endereço e inscrições vão para Cad_Participante_Endereco e para a nova Cad_Participante_Inscricao.
- **D-3: processos vão para um novo módulo Jurídico** (Bloco 3).
- **D-4: consolidar em três blocos.**
  - Bloco 1: fundação — consolidado.
  - Bloco 2: fiscal.
  - Bloco 3: folha e jurídico.

#### O que foi consolidado (Bloco 1)

| Documento | Revisão | Principais mudanças |
|---|---|---|
| Fase 0 | 41 | Seção 2 com a convenção. Cad_Pais, Cad_Estado e Cad_Municipio reescritos. Sucessões de códigos oficiais. Participante com endereço estruturado e Cad_Participante_Inscricao. Cad_Instituicao_Financeira. Empresa e Filial ligadas a participante. Cad_Imposto como catálogo único. Saldos contábeis guardados. Sequência de fechamento. CNPJ alfanumérico. |
| Compras | 15 | Número e série, datas e período de serviço desmembrados. Chaves primárias das destinações e da proposta. Chave de acesso de 44 caracteres. |
| CRM & Vendas | 10 | Número e série desmembrados na nota de saída e na devolução. |
| Estoque | 12 | Endereço do local padronizado. Mov_Saldo_Estoque e Mov_Saldo_Estoque_Valor. Cad_Estoque_Periodo_Custo_Medio rebaixada a histórico. |
| Expedição | 7 | Origem e destino do trecho desmembrados. Chave composta da precedência. |
| Planejamento | 7 | Origem do compromisso desmembrada. Chave composta de Cad_Orcamento_Item_Dimensao. |
| Produção | 12 | Classificacao_Producao aposentada. Chaves primárias. Tipo competência. |
| Contabilidade & Fiscal | 13 | Referência a Cad_Imposto. NIRE em Cad_Participante_Inscricao. Sucessões de CST e cClassTrib. Cad_Cclasstrib_Documento. |
| Contas a Pagar/Receber | 11 | Raiz do CNPJ em caracteres. Ordem das revisões corrigida. |
| Tesouraria | 7 | Conta bancária referencia Cad_Instituicao_Financeira. |
| Folha & RH | 14 | Datas padronizadas para o trio de vigência. Categoria sindical com vigência. Nove chaves primárias. |
| Gestão de Contratos | 6 | Item do contrato com vigência. |

**Verificação automática depois da consolidação (336 entidades):**

| Verificação | Resultado |
|---|---|
| Campos compostos | 0 |
| Entidades sem chave primária declarada | 0 |
| Nomes de entidade duplicados | 0 |
| Entidades com vigência sem o trio | 0 |

O modelo ER foi regenerado. Ele passa a mostrar a chave composta (PK/FK), a chave compartilhada 1:1 e a PK da versão.

#### Próximos passos

- Bloco 2 (fiscal).
- Bloco 3 (folha e jurídico).

Cada bloco terá o próprio desenho, que precisa da aprovação de Alberto antes de ser consolidado.

---

### Revisão 42 da Fase 0 (29/09/2026): tipo "código", NCM harmonizado, Imposto Seletivo e facilitadores

#### Decisões de Alberto

##### Campos de identificação

- **Códigos são sempre caractere.** Inscrição estadual e municipal, agência, conta e todo campo que identifica algo usam o tipo lógico "código (n)", nunca numérico:
  - os zeros à esquerda fazem parte do código;
  - pela mesma lógica do CNPJ alfanumérico, o padrão pode mudar de tamanho ou passar a aceitar letras.
- **Como o código é guardado.** Guarda-se sem máscara. "Só dígitos" é regra de validação, e não o tipo do campo. O tipo "número" fica só para o que entra em conta.

##### NCM e classificação de mercadorias

- **NCM com a estrutura completa do Portal Único Siscomex (CLASSIF).** Hierarquia pai/filho, com itens sintéticos e analíticos:
  - os níveis são capítulo, posição, subposições, item e subitem;
  - só o subitem de 8 dígitos (analítico) vai para produto e nota.
- **Seções do SH (I a XXI) como cadastro:** Cad_SH_Secao.
- **NCM harmonizado com outros países:** CN e TARIC (UE), HTSUS (EUA), tarifa aduaneira da China e outras.
  - Cadastro genérico: Cad_Nomenclatura_Mercadoria, Cad_Nomenclatura_Mercadoria_Pais e Cad_Classificacao_Mercadoria (substitui o Cad_NCM), ancorado no SH6 da OMA.
  - Carga inicial: SH, NCM, CN/TARIC, HTSUS e China.
  - O produto ganha Cad_Produto_Servico_Classificacao_Exterior. O SH6 de cada código estrangeiro tem de ser igual ao do NCM do produto.
  - A edição do SH tem vigência. A SH 2028 vigora a partir de 1º/01/2028.
- **O NCM é base do Imposto Seletivo.** Cad_NCM_Imposto_Seletivo pode ficar em qualquer nível da árvore e vale para os descendentes. O IS de um produto é resolvido subindo a hierarquia do NCM.
- **Ex da TIPI:** Cad_NCM_Ex_Tipi.
- **Fica para o módulo de Comércio Exterior:** os atributos de NCM do Portal Único (DUIMP/DU-E) e as tarifas de outros países.

##### Facilitadores de preenchimento

- O sistema pré-preenche e o usuário confere e corrige; nunca grava automaticamente sem conferência. As consultas são:
  - CEP → endereço;
  - CNPJ → Receita Federal e/ou Junta Comercial;
  - IE → cadastro de contribuintes do ICMS.
- Cada consulta fica registrada em Mov_Consulta_Cadastro_Externo e Mov_Consulta_Cadastro_Externo_Campo, com o valor aceito ou corrigido campo a campo.

##### E-mail e modelo ER

- **E-mail.** O endereço já existia em Cad_Participante_Email.Email. O modelo ER só mostrava PK e FK; agora lista todos os campos, com tipo e obrigatoriedade.

#### Resíduo do Bloco 1 corrigido

Na Folha, a competência de Mov_Rh_Folha_Apuracao e de Mov_Rh_Base_Acumulada_Migrada passou para o tipo "competência". Quando a apuração não é mensal, é preenchido Ano_Referencia.

#### Revisões

| Documento | Revisão |
|---|---|
| Fase 0 | 42 |
| Compras | 16 |
| CRM & Vendas | 11 |
| Estoque | 13 |
| Expedição | 8 |
| Produção | 13 |
| Contabilidade & Fiscal | 14 |
| Tesouraria | 8 |
| Folha & RH | 15 |

Verificação automática (345 entidades): 0 campos compostos, 0 entidades sem PK, 0 nomes duplicados e nenhum campo de identificação como número.
