# Registro de validações dos blocos 1 a 5 (volume 1): destino R1

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este é um dos três volumes do **Registro de revisões e validações** (primeiro destino do plano de concentração, documento 289, Q289-3). Reúne, **em ordem cronológica e com o texto inteiro**, 13 relatórios que estavam em documentos numerados separados. **Nenhum texto foi alterado**: cada relatório está numa seção com o número e o título originais, e os arquivos originais **não foram apagados**. O registro é dividido em três volumes porque, junto, passa de 1,6 MB (a regra do plano é dividir por tema quando um destino passa de cerca de 300 KB): **R1** validação dos blocos 1 a 5; **R2** revisões 3 a 38; **R3** revisões 39 a 71.*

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
| A. Validação dos blocos 1 a 5 | 18 | Validação do bloco 2: desenho | 212 |
| A. Validação dos blocos 1 a 5 | 19 | Histórico de decisões — Validação Geral, Bloco 2 (fiscal) | 7 |
| A. Validação dos blocos 1 a 5 | 20 | Validação do bloco 3: desenho | 205 |
| A. Validação dos blocos 1 a 5 | 22 | Histórico de decisões — Validação Geral, Bloco 3 (folha e jurídico) | 9 |
| A. Validação dos blocos 1 a 5 | 23 | Validação do bloco 4: desenho | 148 |
| A. Validação dos blocos 1 a 5 | 24 | Histórico de decisões — Validação Geral, Bloco 4 (EFD-Reinf e cadastro do empregador do eSocial) | 8 |
| A. Validação dos blocos 1 a 5 | 25 | Validação do bloco 5: desenho | 125 |
| A. Validação dos blocos 1 a 5 | 27 | Histórico de decisões --- Validação Geral, Bloco 5 (MIT, DCTFWeb e recolhimento dos tributos federais) | 7 |
| A. Validação dos blocos 1 a 5 | 28 | Validação dos ajustes da folha: desenho | 33 |
| A. Validação dos blocos 1 a 5 | 30 | Revisão Final Cruzada do Dicionário — Documento 30 | 14 |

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

## Documento 18: Validação do bloco 2: desenho

*Origem: documento 18 (`18-Validacao-Bloco2-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 2**

**Desenho do Bloco 2 --- Fiscal**

*Produto e serviço, documento fiscal, perfil fiscal da empresa,
tributos, IRPJ/CSLL, ECD/ECF, EFD-Reinf e o rastro das decisões fiscais
para sugerir tratamentos*

Consolidado em 29 de setembro de 2026, por decisão de Alberto
(\"consolidar\"): Fase 0 (revisão 43), Compras (17), CRM & Vendas (12) e
Contabilidade & Fiscal (15). Este documento guarda o desenho aprovado e
as decisões.

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 2 do Relatório de Validação Geral --- os
achados V-18 a V-29 --- e acrescenta o requisito que Alberto fez depois
do desenho preliminar: no módulo fiscal o sistema tem de deixar rastros
do que foi decidido em cada operação, para poder sugerir tratamentos
fiscais com base nos parâmetros da empresa (seções 4 e 9).

Decisões de Alberto aplicadas: (1) o rastro das decisões vive no Motor
de Regras, na Fase 0, e vale para todas as áreas (fiscal, tesouraria,
estoque, contabilidade, folha); (2) uma regra aprendida só entra em
vigor com aprovação de uma pessoa autorizada; (3) o perfil fiscal reúne
regime e Simples, incidência de PIS/COFINS, apuração de IRPJ/CSLL,
benefícios fiscais por UF e regimes de ICMS (o REIDI e o REPES, pela
resposta mais recente de Alberto, ficam na linha de destinação do
pedido, e não no perfil; seção 4.1); (4) a tabela de precedentes é
guardada e pode ser recalculada, pelo critério de otimização das
consultas.

Respostas de Alberto à primeira versão deste desenho, já incorporadas:
(a) o acréscimo da LC 224/2025 incide só sobre o que excede os R\$ 5
milhões, e esse limite não é fixo --- pode ser revisado ano a ano (seção
6); (b) REIDI e REPES estão vinculados à destinação dos produtos e
serviços, isto é, onde vão ser aplicados, conforme a Lei 11.488/2007 e o
Decreto 6.144/2007; e, em seguida, que essa destinação está ligada ao
pedido de compra, e não ao participante: concreto para uma estrada entra
no REIDI, o mesmo concreto para ampliar a fábrica não (seção 4.1); (c) o
Código de Tributação Nacional passa a prever 12 caracteres, para não ser
preciso reescrever se a estrutura for ampliada (seção 2.3); (d) a
Chave_Contexto foi aprovada (seção 9.3); (e) os parâmetros ficam na
pessoa jurídica, mas um estabelecimento pode estar em outro estado,
então PIS/COFINS (e o futuro IBS e CBS) admite diferenças por estado, e
IRPJ e CSLL são pelo CNPJ raiz (seção 4); para IBS e CBS o estado que
decide é o do local da operação, informado no pedido (seção 3.1); (f) as
cargas iniciais das tabelas oficiais são confirmadas, com manutenção
pelo usuário e atualização automática pela base oficial, e, quando a
carga automática divergir de uma edição do usuário, ela fica com
pendência para o usuário decidir, sem sobrescrever (seção 10); (i) no
item do pedido de venda e da nota de saída entra a habilitação do
cliente (seção 4.1); (j) IBS e CBS dependem do local do serviço ou do
material, e não só do estado do estabelecimento: no pedido o sistema
pergunta se o local é o do contratante e, se não for, exige o local de
destino (seção 3.1); (l) a pergunta do local é por linha do pedido, o
contratante da compra é o estabelecimento do CNPJ do pedido (matriz ou
filial) e Cad_Aliquota ganha estado e município (seções 3.1 e 4.2); (n)
Alberto disse que o sistema pode ser vendido para incorporadora, então o
RET da incorporação imobiliária fica no desenho (seção 6.1), ativo só
para a empresa que tiver incorporação; (m) Alberto indicou também a Lei
15.504/2026 (REPES; o REDATA, que expira em 31/12/2026, ficou fora do
desenho), a Lei 10.931/2004 e a Lei 12.024/2009 (RET da incorporação
imobiliária), tratadas nas seções 4.1 e 6.1, e a Instrução Normativa RFB
2.179/2024, já lida (seção 6.1); (k) os valores iniciais da proporção do
limite, divididos por meses (mensal 1/12, bimestral 2/12, trimestral
25%, semestral 50%, anual 100%), estão aprovados (seção 6); (h) o
usuário escolhe a habilitação REIDI/REPES na própria linha de destinação
do pedido, entre as vigentes do comprador, e o motor valida (seção 4.1);
ligar a habilitação à obra ou ao item do orçamento, para o sistema
sugerir sozinho, fica como evolução futura, sem mudar o que está
desenhado; (g) a proporção do limite de R\$ 5 milhões para cada
periodicidade de apuração (mensal, bimestral, trimestral, semestral,
anual) passa a ser cadastro, com o período e o valor da proporção (seção
6); (o) o RET na reforma tributária, lido na LC 214 com as alterações da
LC 227 que Alberto colou: a regra fica fixada por empreendimento na data
da opção, a composição tem vigência própria por competência, CBS e IBS
entram como tributos com repartição pelas alíquotas de referência, e os
efeitos do art. 485, §§ 2º a 6º, são indicadores da regra (seção 6.1);
(p) os regimes dos arts. 486 e 487 (3,65% definitivo) entram no Bloco 2
(seção 6.2); (q) o regime geral de bens imóveis, arts. 251 a 270 e 488
da LC 214, entra no Bloco 2 (seção 6.3).

Já resolvidos no Bloco 1 e na revisão 42, e por isso não repetidos aqui:
tipo do item do SPED, Ex da TIPI, Cad_Participante_Inscricao (IE,
indicador da IE, IM, SUFRAMA, IE de substituto), Nome_Fantasia, número e
série separados, NCM hierárquico e o NCM como base do Imposto Seletivo.

Remanejados para o Bloco 3, para não criar estrutura que o módulo
Jurídico vai redesenhar: o vínculo da retenção com o processo que a
suspende (R-1070), a marcação da apuração como suspensa por decisão
judicial (a liminar contra o acréscimo da LC 224/2025 só ganha vínculo
com o processo quando o cadastro de processos existir) e os valores
pagos a cada sócio (distribuição de lucros, J-05).

*Premissa do relatório, mantida: tabela oficial só de código e descrição
vira domínio de Cad_Classe_Sistema (já tem vigência); tabela com
atributos ou relações próprias vira entidade. As tabelas de campos
seguem o formato do dicionário; nas entidades novas com vigência, o trio
de vigência está listado.*

2\. Produto e Serviço (V-18, V-20)

O produto ganha os atributos que a NF-e e a EFD ICMS/IPI exigem por
item, e o serviço ganha o Código de Tributação Nacional da NFS-e
nacional, obrigatória desde janeiro de 2026.

2.1. Cad_Produto_Servico_Dados_Produto --- campos novos

Cad_Produto_Servico_Dados_Produto (campos novos)

Campos que passam a existir na extensão de produto, além de
ID_Classificacao_NCM e ID_Ex_Tipi (revisão 42). Na exportação, a unidade
tributável tem de ser a unidade estatística do NCM.

*Vigência: sim --- os atributos fiscais mudam sem trocar o produto
(mesma vigência de Dados_Produto).*

  --------------------------- ---------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**        **Descrição / regra**

  **ID_Origem_Mercadoria**    *referência            Tabela A do ICMS, de 0 a 8. Obrigatória
                              (Cad_Classe_Sistema,   em todo item; hoje está embutida no
                              domínio =              texto do CST --- passa a ser atributo do
                              origem_mercadoria)*    produto e do item da nota.

  **Gtin**                    *código (até 14),      GTIN-8, 12, 13 ou 14. Vazio = a nota sai
                              opcional*              com \"SEM GTIN\".

  **Gtin_Tributavel**         *código (até 14),      GTIN da unidade tributável, quando
                              opcional*              diferente da comercial.

  **ID_Cest**                 *referência (Cad_Cest, Obrigatório em item sujeito a
                              opcional)*             substituição tributária. Sugerido pelo
                                                     NCM (Cad_Cest_Classificacao).

  **Codigo_Anp**              *código (9), opcional* Combustíveis e lubrificantes --- casa
                                                     com o Indicador_Combustivel do CFOP
                                                     (revisão 40).

  **Peso_Liquido**            *número, opcional*     Em quilos --- volumes da NF-e e
                                                     Expedição.

  **Peso_Bruto**              *número, opcional*     Em quilos.

  **ID_Unidade_Tributavel**   *referência            Vazio = a própria unidade comercial.
                              (Cad_Unidade_Medida,   Diferente = usar
                              opcional)*             Cad_Produto_Servico_Conversao_Unidade.
  --------------------------- ---------------------- ----------------------------------------

Cad_Produto_Servico_Conversao_Unidade

Nova. Conversão entre a unidade comercial e a tributável de um produto
--- registro 0220 da EFD ICMS/IPI.

*Vigência: sim --- o fator pode mudar por embalagem ou fornecedor.*

  ------------------------ ------------------------ ----------------------------------------
  **Campo**                **Tipo lógico**          **Descrição / regra**

  **ID_Conversao**         *identificador*          ---

  **ID_Produto_Servico**   *referência              ---
                           (Cad_Produto_Servico)*   

  **ID_Unidade_Origem**    *referência              ---
                           (Cad_Unidade_Medida)*    

  **ID_Unidade_Destino**   *referência              ---
                           (Cad_Unidade_Medida)*    

  **Fator**                *número*                 Quantidade na unidade de destino por
                                                    unidade de origem.

  **Vigencia_Inicio**      *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                   Último dia em que esta versão vale
                                                    (inclusive). Sempre preenchida:
                                                    31/12/9999 quando o fim é indefinido
                                                    (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*        Por que esta versão foi criada.
  ------------------------ ------------------------ ----------------------------------------

2.2. CEST

Cad_Cest

Nova. Código Especificador da Substituição Tributária (Convênio ICMS
142/2018 e atualizações).

*Vigência: sim --- descrição e segmento mudam em nova versão; código
novo é registro novo (Fase 0, seção 2.3).*

  ---------------------- ---------------------- ----------------------------------------
  **Campo**              **Tipo lógico**        **Descrição / regra**

  **ID_Cest**            *identificador*        ---

  **ID_Cest_Versao**     *identificador da      Chave primária da versão --- mestre
                         versão*                referenciado (Fase 0, seção 2).

  **Codigo**             *código (7) ---        Sem pontos.
                         identidade*            

  **Descricao**          *texto*                ---

  **ID_Segmento_Cest**   *referência            Os segmentos de 01 a 28 do convênio.
                         (Cad_Classe_Sistema,   
                         domínio =              
                         segmento_cest)*        

  **Vigencia_Inicio**    *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**       *data*                 Último dia em que esta versão vale
                                                (inclusive). Sempre preenchida:
                                                31/12/9999 quando o fim é indefinido
                                                (versão vigente).

  **Motivo_Vigencia**    *texto, opcional*      Por que esta versão foi criada.
  ---------------------- ---------------------- ----------------------------------------

Cad_Cest_Classificacao

Nova. Quais NCMs cada CEST cobre. O vínculo pode ser feito em qualquer
nível da árvore do NCM e vale para todos os descendentes (mesmo critério
do Imposto Seletivo, revisão 42).

*Vigência: sim --- o convênio muda a lista por ato.*

  --------------------------- --------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                   **Descrição / regra**

  **ID_Cest_Classificacao**   *identificador*                   ---

  **ID_Cest**                 *referência (Cad_Cest)*           ---

  **ID_Classificacao**        *referência                       Da nomenclatura NCM, de qualquer nível.
                              (Cad_Classificacao_Mercadoria)*   

  **Vigencia_Inicio**         *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                            Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*                 Por que esta versão foi criada.
  --------------------------- --------------------------------- ----------------------------------------

2.3. Serviço --- Código de Tributação Nacional (cTribNac)

Cad_Servico_Tributacao_Nacional

Nova. O enquadramento do serviço na lista da LC 116/2003, como a NFS-e
nacional exige. É hierárquico: item, subitem e desdobro. Não há
correspondência automática com o CNAE --- um CNAE pode levar a mais de
um enquadramento.

*Vigência: sim --- descrição muda em nova versão; código novo é registro
novo.*

  ---------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                     **Descrição / regra**

  **ID_Servico_Tributacao**          *identificador*                     ---

  **ID_Servico_Tributacao_Versao**   *identificador da versão*           Chave primária da versão --- mestre
                                                                         referenciado.

  **Codigo**                         *código (12) --- identidade*        Sem pontos. Hoje o código tem 6 posições
                                                                         (item, subitem e desdobro, 2 cada); o
                                                                         campo prevê 12 caracteres, por decisão
                                                                         de Alberto, para o caso de a estrutura
                                                                         ser ampliada sem exigir reescrita. O
                                                                         nível é dado pelo tamanho do código
                                                                         usado.

  **ID_Servico_Tributacao_Pai**      *referência                         O nível acima. Vazio no item.
                                     (Cad_Servico_Tributacao_Nacional,   
                                     opcional)*                          

  **Nivel**                          *enumeração {item, subitem,         ---
                                     desdobro}*                          

  **Analitico**                      *booleano*                          Verdadeiro só no nível que a nota
                                                                         aceita.

  **Descricao**                      *texto*                             ---

  **Vigencia_Inicio**                *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                              Último dia em que esta versão vale
                                                                         (inclusive). Sempre preenchida:
                                                                         31/12/9999 quando o fim é indefinido
                                                                         (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*                   Por que esta versão foi criada.
  ---------------------------------- ----------------------------------- ----------------------------------------

Cad_Servico_Tributacao_Nacional_Correlacao

Nova. A tabela de correlação entre o serviço, o NBS, o cClassTrib e o
indicador da operação, publicada pela Receita no anexo da NFS-e --- o
próprio anexo é descrito como trabalho em desenvolvimento, por isso a
estrutura é só de consulta e sugestão.

*Vigência: sim --- a Receita ainda revisa a tabela.*

  --------------------------- ------------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                      **Descrição / regra**

  **ID_Correlacao**           *identificador*                      ---

  **ID_Servico_Tributacao**   *referência                          ---
                              (Cad_Servico_Tributacao_Nacional)*   

  **ID_NBS**                  *referência (Cad_NBS)*               ---

  **ID_Cclasstrib**           *referência (Cad_Cclasstrib,         ---
                              opcional)*                           

  **ID_Indicador_Operacao**   *referência (Cad_Classe_Sistema,     cIndOp.
                              domínio = indicador_operacao_nfse,   
                              opcional)*                           

  **Vigencia_Inicio**         *data*                               Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                               Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*                    Por que esta versão foi criada.
  --------------------------- ------------------------------------ ----------------------------------------

Cad_Produto_Servico_Dados_Servico ganha ID_Servico_Tributacao
(referência, Cad_Servico_Tributacao_Nacional, opcional até a implantação
da NFS-e nacional), e o item da nota de serviço passa a copiar esse
código, junto com o NBS e o código municipal que já copia.

3\. Documento Fiscal --- Compras e CRM & Vendas (V-19)

Hoje a mesma entidade recebe NF-e, CT-e de frete e NFS-e sem distinguir
o modelo, e a situação se resume a lançada, recusada e cancelada. Os
campos abaixo entram dos dois lados, simetricamente (o padrão já adotado
entre Compras e CRM & Vendas). O Status que existe hoje continua sendo o
andamento interno da nota; a Situacao_Documento é a situação fiscal.

Mov_Nota_Fiscal_Entrada e Mov_Nota_Fiscal_Saida --- campos novos no
cabeçalho

Os mesmos campos nas duas entidades.

*Vigência: não --- campos de documento; o histórico de situação é
registrado como evento.*

  -------------------------------- ----------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**               **Descrição / regra**

  **ID_Modelo_Documento**          *referência                   Tabela 4.1.1 da EFD ICMS/IPI (55, 57,
                                   (Cad_Classe_Sistema, domínio  65, NFS-e e demais).
                                   = modelo_documento_fiscal)*   

  **ID_Situacao_Documento**        *referência                   Tabela 4.1.2 --- regular, cancelado,
                                   (Cad_Classe_Sistema, domínio  denegado, inutilizado, complementar,
                                   = situacao_documento_fiscal)* extemporâneo e demais.

  **Finalidade**                   *enumeração {normal,          finNFe.
                                   complementar, ajuste,         
                                   devolucao}*                   

  **Natureza_Operacao**            *texto*                       natOp.

  **Indicador_Consumidor_Final**   *booleano*                    Na nota, porque no leiaute é por
                                                                 operação. O padrão vem do indicador da
                                                                 IE do destinatário (não contribuinte =
                                                                 consumidor final).

  **ID_Indicador_Presenca**        *referência                   indPres.
                                   (Cad_Classe_Sistema, domínio  
                                   = indicador_presenca)*        

  **Protocolo_Autorizacao**        *código (até 15), opcional*   Vazio até a autorização (saída) ou
                                                                 quando o documento não é eletrônico.

  **Data_Hora_Autorizacao**        *data/hora, opcional*         ---

  **ID_Modalidade_Frete**          *referência                   modFrete: emitente, destinatário,
                                   (Cad_Classe_Sistema, domínio  terceiros, sem frete.
                                   = modalidade_frete)*          

  **Data_Hora_Saida_Entrada**      *data/hora*                   Prazo de escrituração e DIFAL.
  -------------------------------- ----------------------------- ----------------------------------------

Mov_Nota_Fiscal_Entrada_Item e Mov_Nota_Fiscal_Saida_Item --- campos
novos

Os mesmos campos nas duas entidades. Desconto, frete, seguro e outras
despesas entram na base de cálculo e por isso são rateados por item, e
não só no total. O restante é cópia congelada no momento da emissão,
mesmo princípio já aplicado a NCM e NBS.

*Vigência: não --- cópia congelada.*

  -------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                     **Descrição / regra**

  **Numero_Item**                  *número*                            nItem --- sequencial dentro da nota.

  **Valor_Desconto_Item**          *número, opcional*                  ---

  **Valor_Frete_Item**             *número, opcional*                  Rateio do frete do cabeçalho.

  **Valor_Seguro_Item**            *número, opcional*                  ---

  **Valor_Outras_Despesas_Item**   *número, opcional*                  ---

  **ID_Origem_Mercadoria**         *referência (Cad_Classe_Sistema,    Cópia do produto.
                                   domínio = origem_mercadoria)*       

  **ID_Cest**                      *referência (Cad_Cest, opcional)*   Cópia.

  **ID_Ex_Tipi**                   *referência (Cad_NCM_Ex_Tipi,       Cópia.
                                   opcional)*                          

  **Gtin**                         *código (até 14), opcional*         Cópia.

  **ID_Beneficio_Fiscal_Icms**     *referência                         cBenef --- exigido por várias UFs quando
                                   (Cad_Beneficio_Fiscal_Icms,         o CST indica isenção, redução ou
                                   opcional)*                          diferimento.

  **ID_Servico_Tributacao**        *referência                         cTribNac --- só em item de serviço.
                                   (Cad_Servico_Tributacao_Nacional,   
                                   opcional)*                          
  -------------------------------- ----------------------------------- ----------------------------------------

3.1. Local da operação --- onde o serviço é prestado ou o material é
entregue

Alberto pediu que o sistema pergunte, no pedido, onde o serviço vai ser
prestado ou o material entregue. O exemplo dele: uma empresa de Sorocaba
contrata uma empresa de Suzano para fazer uma obra em Andradas. A nota
tem de indicar o comprador (Sorocaba) e o local da prestação (Andradas).
Por isso, no pedido, a primeira pergunta é se o local é o do
contratante; se não for, o usuário informa o local de destino.

Por que isso pesa: na LC 214/2025 (art. 11; li no site do Planalto os
incisos I, II, III, V e X, este com a redação da LC 227/2026) o IBS e a
CBS seguem o local da operação, e esse local muda conforme o caso. Para
bem móvel material, é o local da entrega ao destinatário. Para serviço
em geral, é o domicílio do adquirente. Para bem imóvel, direito
relacionado a imóvel e serviço prestado fisicamente sobre imóvel, o que
inclui a obra de construção civil, é o local onde o imóvel está situado
(inciso II). Para serviço prestado fisicamente sobre a pessoa, é o local
da prestação (inciso III); o mesmo vale para serviço sobre bem móvel
material e para serviços portuários (inciso V). Um resumo de terceiros
diz que, se o imóvel estiver em mais de um município, vale onde fica a
maior parte da área, e isso não confirmei no texto. Quais dados do local
o documento fiscal deve trazer não está na lei complementar: fica para a
regulamentação e para os leiautes da NF-e e da NFS-e. Na NFS-e nacional
o município de incidência do ISS (cLocIncid) é devolvido pelo ambiente
nacional, a partir do cTribNac e do local da prestação (cLocPrestacao).
Como o ISS e o IBS convivem na transição e têm regras de local
diferentes, o item da nota guarda os dois municípios.

-   Onde se pergunta: em cada linha do pedido de compra e do pedido de
    venda, com o preenchimento de uma vez só para todas as linhas quando
    o local é o mesmo. Uma linha de material pode ir para uma obra e uma
    de serviço para outra.

-   Se o local é o do contratante (resposta padrão), o sistema usa o
    endereço vigente do contratante e congela a versão usada. O
    contratante é quem compra: no pedido de venda, o cliente; no pedido
    de compra, o estabelecimento do CNPJ do pedido (ID_Filial), que pode
    ser a matriz ou uma filial, cada uma com o seu endereço, porque o
    IBS e a CBS podem variar por estado e município.

-   Se não é, o usuário escolhe um local já cadastrado ou cadastra na
    hora, com o facilitador de CEP. O local é um cadastro próprio, e não
    um endereço de participante, porque uma obra em Andradas não é
    endereço de ninguém e pode ser usada por vários pedidos.

-   A regra do art. 11 aplicada (entrega do bem, domicílio do
    adquirente, local do imóvel, local da prestação) é resolvida pelo
    Motor de Regras, pelo tipo do item (NCM ou cTribNac). O resultado, o
    município de incidência, fica gravado na nota.

-   Se o local é uma obra, o código da obra e o CIB são obrigatórios
    (regra de Alberto): o sistema não deixa gravar o pedido nem emitir a
    nota sem eles.

-   Um local que aponta para uma obra pode, no futuro, ajudar o sistema
    a sugerir a habilitação REIDI/REPES (seção 4.1), mas isso continua
    como evolução futura, como Alberto decidiu.

Cad_Local_Operacao

Nova, na Fase 0. Um local de prestação de serviço ou de entrega de
material que não é o endereço do contratante --- a obra, o canteiro, o
depósito. Usa os mesmos campos e as mesmas regras de validação do
endereço de Cad_Participante_Endereco (CEP, município do IBGE, endereço
no exterior em texto).

*Vigência: não --- um local é um fato: se o endereço muda, cria-se outro
local. Depois de usado num documento autorizado, o registro não é
alterado.*

  ---------------------------- ---------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**        **Descrição / regra**

  **ID_Local_Operacao**        *identificador*        ---

  **Descricao**                *texto*                Nome que o usuário reconhece, ex.:
                                                      \"Obra Andradas --- Rodovia X\".

  **Tipo_Local**               *enumeração {obra,     ---
                               entrega,               
                               prestacao_servico,     
                               outro}*                

  **ID_Participante**          *referência            O cliente ou fornecedor a quem o local
                               (Cad_Participante,     está associado, só para o usuário
                               opcional)*             reencontrá-lo.

  **ID_Obra**                  *referência (Cad_Obra, Quando o local é uma obra de construção
                               opcional)*             civil.

  **Codigo_Obra**              *código (até 30),      Obrigatório quando Tipo_Local = obra
                               opcional*              (regra de Alberto). Identificação da
                                                      obra exigida pela NFS-e (CNO); tamanho a
                                                      conferir no leiaute.

  **Codigo_Cib**               *código (até 30),      Obrigatório quando Tipo_Local = obra
                               opcional*              (regra de Alberto). Cadastro Imobiliário
                                                      Brasileiro; tamanho a conferir no
                                                      leiaute.

  **Cep**                      *código (8)*           Obrigatório para local no Brasil.

  **ID_Tipo_Logradouro**       *referência            ---
                               (Cad_Classe_Sistema,   
                               domínio =              
                               tipo_logradouro,       
                               opcional)*             

  **Logradouro**               *texto*                ---

  **Numero**                   *texto*                Aceita \"S/N\".

  **Complemento**              *texto, opcional*      ---

  **Bairro**                   *texto, opcional*      Obrigatório para local no Brasil.

  **ID_Municipio**             *referência            Obrigatório para local no Brasil. O
                               (Cad_Municipio,        estado sai do município.
                               opcional)*             

  **ID_Pais**                  *referência            ---
                               (Cad_Pais)*            

  **Cidade_Exterior**          *texto, opcional*      Só fora do Brasil.

  **Regiao_Exterior**          *texto, opcional*      ---

  **Codigo_Postal_Exterior**   *código (até 12),      ---
                               opcional*              
  ---------------------------- ---------------------- ----------------------------------------

Mov_Pedido_Item, Mov_Pedido_Venda_Item, Mov_Nota_Fiscal_Entrada_Item e
Mov_Nota_Fiscal_Saida_Item --- campos novos

O local da operação em cada linha. Nas duas notas é cópia congelada do
pedido; na nota de entrada sem pedido, vem do XML do fornecedor ou é
informado pelo usuário.

*Vigência: não --- cópia congelada na nota.*

  --------------------------------- ----------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**               **Descrição / regra**

  **Local_Na_Contratante**          *booleano*                    Padrão sim. Sim = o local é o endereço
                                                                  do contratante; não = o local está em
                                                                  ID_Local_Operacao.

  **ID_Endereco_Contratante**       *referência                   A versão do endereço do contratante
                                    (Cad_Participante_Endereco,   usada; preenchida quando
                                    opcional)*                    Local_Na_Contratante = sim.

  **ID_Local_Operacao**             *referência                   Obrigatória quando Local_Na_Contratante
                                    (Cad_Local_Operacao,          = não; vazia quando = sim.
                                    opcional)*                    

  **ID_Criterio_Local_Operacao**    *referência                   Só nas notas. A regra aplicada: entrega
                                    (Cad_Classe_Sistema, domínio  do bem, domicílio do adquirente, local
                                    = criterio_local_operacao,    do imóvel, local da prestação, entre
                                    opcional)*                    outras.

  **ID_Municipio_Incidencia_Ibs**   *referência (Cad_Municipio,   Só nas notas. O município de destino do
                                    opcional)*                    IBS, e, por ele, a UF.

  **ID_Municipio_Incidencia_Iss**   *referência (Cad_Municipio,   Só nas notas. Na NFS-e de saída, o
                                    opcional)*                    cLocIncid devolvido pelo ambiente
                                                                  nacional.
  --------------------------------- ----------------------------- ----------------------------------------

4\. Regime e Perfil Fiscal da Empresa (V-21 e Parâmetros da Empresa)

O regime tributário continua num lugar só:
Cad_Participante.Regime_Tributario, que tem vigência e vale para a
matriz e para as filiais, que já são participantes. O CRT da NF-e (1
Simples, 2 Simples com excesso de sublimite, 3 normal, 4 MEI) deixa de
ser um dado e passa a ser derivado do regime mais o excesso de
sublimite.

O que faltava é o resto dos parâmetros que decidem o tratamento fiscal
de uma operação. Como Alberto definiu, ficam na pessoa jurídica (a
empresa, identificada pelo CNPJ raiz) --- mas um estabelecimento pode
estar em outro estado, e por isso PIS/COFINS, e no futuro IBS e CBS,
admitem diferenças por estado. IRPJ e CSLL são apurados pelo CNPJ raiz,
sem diferença por estado. ICMS, IPI e o excesso de sublimite (que é por
UF) são do estabelecimento. A regra de resolução para uma operação:
parâmetro do estado do estabelecimento, se existir; senão, o padrão da
empresa. No IBS e na CBS há uma diferença que Alberto apontou: o estado
que decide o imposto de uma operação não é o do estabelecimento, e sim o
do local da operação (seção 3.1). No exemplo dele, com comprador em
Sorocaba, fornecedor em Suzano e obra em Andradas, o IBS segue Andradas.
Por isso as duas coisas ficam separadas: Cad_Empresa_Perfil_Fiscal_Uf
guarda os parâmetros da empresa em cada estado onde tem estabelecimento,
e o estado e o município do local da operação vêm da linha do pedido e
da nota.

Cad_Empresa_Perfil_Fiscal

Nova. Parâmetros fiscais da pessoa jurídica (CNPJ raiz), valendo como
padrão para todos os estados.

*Vigência: sim --- a opção é feita por período (em regra, anual) e pode
mudar com data.*

  --------------------------- ------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**          **Descrição / regra**

  **ID_Perfil_Empresa**       *identificador*          ---

  **ID_Empresa**              *referência              Uma empresa é a pessoa jurídica: a
                              (Cad_Empresa) ---        matriz e as filiais compartilham o CNPJ
                              identidade*              raiz.

  **Incidencia_Pis_Cofins**   *enumeração {cumulativo, Padrão para todos os estados. \"ambos\"
                              nao_cumulativo, ambos}*  cobre a pessoa jurídica com parte da
                                                       receita em cada regime, por lei. Decide
                                                       quais CSTs e créditos o motor sugere.

  **Forma_Apuracao_Irpj**     *enumeração {trimestral, Vale para IRPJ e CSLL, sempre pelo CNPJ
                              anual_por_estimativa}*   raiz. Presumido apura por trimestre;
                                                       Real escolhe.

  **Vigencia_Inicio**         *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                   Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*        Por que esta versão foi criada.
  --------------------------- ------------------------ ----------------------------------------

Cad_Empresa_Perfil_Fiscal_Uf

Nova. Diferenças por estado dos parâmetros da pessoa jurídica: uma linha
só existe quando o estado diverge do padrão de
Cad_Empresa_Perfil_Fiscal. Hoje cobre PIS/COFINS; os parâmetros do IBS e
da CBS que forem da empresa em cada estado entram nesta mesma tabela
quando o Comitê Gestor os definir. A alíquota, porém, depende do local
da operação, e não desta tabela (seção 4.2). O regime do Simples para
IBS/CBS continua em Cad_Participante_Regime_Ibs_Cbs, por participante.

*Vigência: sim --- uma linha por período.*

  --------------------------- ----------------- ----------------------------------------
  **Campo**                   **Tipo lógico**   **Descrição / regra**

  **ID_Perfil_Empresa_Uf**    *identificador*   ---

  **ID_Empresa**              *referência       ---
                              (Cad_Empresa) --- 
                              identidade*       

  **ID_Estado**               *referência       A UF do estabelecimento.
                              (Cad_Estado) ---  
                              identidade*       

  **Incidencia_Pis_Cofins**   *enumeração       Sobrepõe o padrão da empresa neste
                              {cumulativo,      estado.
                              nao_cumulativo,   
                              ambos}*           

  **Vigencia_Inicio**         *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*            Último dia em que esta versão vale
                                                (inclusive). Sempre preenchida:
                                                31/12/9999 quando o fim é indefinido
                                                (versão vigente).

  **Motivo_Vigencia**         *texto, opcional* Por que esta versão foi criada.
  --------------------------- ----------------- ----------------------------------------

Cad_Filial_Perfil_Fiscal

Nova. Parâmetros fiscais do estabelecimento.

*Vigência: sim --- uma linha por período de validade.*

  --------------------------------- ---------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**              **Descrição / regra**

  **ID_Perfil_Filial**              *identificador*              ---

  **ID_Filial**                     *referência (Cad_Filial) --- ---
                                    identidade*                  

  **Excesso_Sublimite**             *booleano*                   O sublimite do Simples é por UF, por
                                                                 isso está no estabelecimento. Junto com
                                                                 o regime do participante, define o CRT.

  **ID_Indicador_Atividade_Sped**   *referência                  Industrial ou equiparado, ou outros ---
                                    (Cad_Classe_Sistema, domínio registro 0000 da EFD ICMS/IPI.
                                    = indicador_atividade_sped)* 

  **ID_Perfil_Efd**                 *referência                  Perfil A, B ou C.
                                    (Cad_Classe_Sistema, domínio 
                                    = perfil_efd)*               

  **Contribuinte_Icms**             *booleano*                   ---

  **Contribuinte_Ipi**              *booleano*                   ---

  **ID_Regime_Apuracao_Icms**       *referência                  Periódico (conta corrente fiscal),
                                    (Cad_Classe_Sistema, domínio estimativa e os demais que a UF prevê. A
                                    = regime_apuracao_icms)*     estimativa é determinada pelo Fisco
                                                                 estadual, com reconciliação semestral.

  **Vigencia_Inicio**               *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*                       Último dia em que esta versão vale
                                                                 (inclusive). Sempre preenchida:
                                                                 31/12/9999 quando o fim é indefinido
                                                                 (versão vigente).

  **Motivo_Vigencia**               *texto, opcional*            Por que esta versão foi criada.
  --------------------------------- ---------------------------- ----------------------------------------

Cad_Filial_Regime_Icms

Nova. Regimes especiais de ICMS concedidos pelo Fisco estadual ao
estabelecimento --- diferimento, crédito presumido, redução de base,
substituição tributária com MVA ajustada, crédito acumulado, TARE e
outros. Cada estado segue o seu processo, e a concessão vem por ato, com
prazo.

*Vigência: sim --- a concessão tem prazo.*

  --------------------------- ---------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**        **Descrição / regra**

  **ID_Filial_Regime_Icms**   *identificador*        ---

  **ID_Filial**               *referência            ---
                              (Cad_Filial)*          

  **ID_Estado**               *referência            A UF que concedeu.
                              (Cad_Estado)*          

  **ID_Tipo_Regime_Icms**     *referência            Domínio aberto.
                              (Cad_Classe_Sistema,   
                              domínio =              
                              tipo_regime_icms)*     

  **Numero_Ato**              *código (até 30)*      Ato ou processo da concessão.

  **Fundamento_Legal**        *texto, opcional*      ---

  **Vigencia_Inicio**         *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                 Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*      Por que esta versão foi criada.
  --------------------------- ---------------------- ----------------------------------------

Cad_Filial_Beneficio_Fiscal

Nova. Os benefícios fiscais de ICMS (cBenef) que o estabelecimento pode
usar.

*Vigência: sim.*

  ------------------------------ ------------------------------ ----------------------------------------
  **Campo**                      **Tipo lógico**                **Descrição / regra**

  **ID_Filial_Beneficio**        *identificador*                ---

  **ID_Filial**                  *referência (Cad_Filial)*      ---

  **ID_Beneficio_Fiscal_Icms**   *referência                    ---
                                 (Cad_Beneficio_Fiscal_Icms)*   

  **Vigencia_Inicio**            *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*                         Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**            *texto, opcional*              Por que esta versão foi criada.
  ------------------------------ ------------------------------ ----------------------------------------

4.1. REIDI, REPES e a destinação dos produtos e serviços

Segundo Alberto, o REIDI e o REPES não são atributo do comprador nem do
fornecedor: acompanham a destinação, isto é, onde o produto ou serviço
vai ser aplicado, e essa destinação é decidida no pedido de compra,
linha a linha. O exemplo dele: comprar concreto para fazer uma estrada
entra no REIDI; comprar o mesmo concreto, do mesmo fornecedor, para
ampliar a fábrica não entra. O modelo segue exatamente isso e usa o
mecanismo que já existe, a linha de destinação do pedido
(Mov_Pedido_Item_Destinacao, Compras), sem criar um caminho paralelo:

-   Quem dispara o benefício é a linha de destinação do pedido (e da
    nota sem pedido). Se a linha cita uma habilitação, o item foi
    comprado para ser aplicado no projeto habilitado; se não cita, não
    há regime especial. A mesma linha do pedido pode ser dividida em
    duas destinações (Quantidade para produto, Fator para serviço):
    parte do concreto na estrada, com a habilitação, e parte na fábrica,
    sem ela.

-   Cad_Destinacao não muda. \"Imobilizado --- obra em andamento\" é a
    mesma destinação para a estrada e para a ampliação da fábrica; o que
    as diferencia é o projeto em que o item será aplicado, e não o tipo
    de destinação. Por isso a proposta anterior, de pôr
    ID_Tipo_Regime_Especial em Cad_Destinacao, foi retirada.

-   A habilitação é um cadastro próprio de atos de aprovação
    (Cad_Habilitacao_Regime_Especial, Fase 0): o participante aparece
    ali apenas como titular do ato, porque a portaria é emitida para uma
    pessoa jurídica e o fornecedor precisa citá-la na nota. O titular
    não decide nada sozinho; o que decide é a linha que cita a
    habilitação.

-   O que a lei e o decreto dizem (Lei 11.488/2007, arts. 1º a 5º, e
    Decreto 6.144/2007, os dois lidos no site do Planalto): o REIDI é
    para a pessoa jurídica titular de projeto aprovado de obra de
    infraestrutura, em setores como transportes, energia, saneamento
    básico e irrigação; quem é optante do Simples não pode aderir; o
    projeto é aprovado por portaria do ministério, publicada no Diário
    Oficial, e a habilitação é um ato da Receita Federal; a
    co-habilitação (Decreto, art. 5º, § 2º) é da pessoa jurídica que
    executa, por empreitada, a obra de construção civil contratada pela
    habilitada, o que cobre o construtor do exemplo do concreto; a venda
    de máquinas e equipamentos novos, materiais de construção, serviços
    e locação de máquinas para a obra sai com suspensão de PIS/COFINS; a
    nota tem de citar o número da portaria do projeto, o número do ato
    de habilitação ou co-habilitação e uma frase, uma para bens e outra
    para serviços (Decreto, art. 11); a suspensão se converte em
    alíquota zero depois da incorporação ou utilização na obra (Decreto,
    art. 14); e o benefício vale para as aquisições e importações de 5
    anos, contados da habilitação do titular do projeto, acrescidos do
    tempo entre a aprovação do projeto e a habilitação, quando for o
    caso.

-   Cancelamento (Decreto, art. 10): a habilitação é cancelada a pedido
    ou de ofício, quando o beneficiário não cumpre os requisitos; o
    cancelamento da habilitação cancela automaticamente as
    co-habilitações ligadas a ela; e, depois de cancelada, a pessoa
    jurídica não pode mais comprar ao amparo do REIDI para aquele
    projeto. No modelo, o cancelamento encerra a vigência (Vigencia_Fim,
    com o motivo em Motivo_Vigencia), e o encerramento da habilitação
    principal encerra as co-habilitações ligadas a ela.

-   REPES (Lei 11.196/2005, lida no site do Planalto): é para a pessoa
    jurídica que exerce preponderantemente o desenvolvimento de software
    ou a prestação de serviços de tecnologia da informação, com
    exportação de pelo menos 50% da receita bruta anual; quem é optante
    do Simples não pode aderir; a compra de bens novos para o ativo
    imobilizado e de serviços sai com suspensão de PIS/COFINS (e de IPI
    na importação de bem sem similar nacional), e a suspensão se
    converte em alíquota zero depois de cumprida a condição de
    exportação, e não depois da utilização do bem, como no REIDI; a nota
    traz uma frase para bens e outra para serviços, com o dispositivo
    legal (art. 4º, § 1º, e art. 5º, § 1º). O descumprimento cancela a
    habilitação, obriga a recolher o tributo com juros e multa desde a
    aquisição, proíbe nova adesão por 2 anos e pode gerar multa
    proporcional ao que faltou de exportação (art. 8º). O Decreto
    5.712/2006, que regulamenta o REPES, acrescenta que a habilitação é
    concedida pela Receita Federal à pessoa jurídica, e não por projeto;
    que a nota cita o número do ato de habilitação e a frase; que a
    utilização do bem não pode começar mais de um ano depois da
    aquisição; que a exportação se apura sobre a média de três
    anos-calendário ou sobre as vendas do ano seguinte; e que o decreto
    não fixa a validade da habilitação. Ele ainda traz percentuais de
    exportação de redações antigas (80% e depois 60%), enquanto a lei
    lida hoje diz 50%. A Lei 15.504/2026 confirma os 50% e passa a
    excluir do REPES os serviços de datacenter, que ganharam o REDATA
    (fora deste desenho, como descrito abaixo). Por isso o percentual é
    dado cadastrado, e não regra no código. O mesmo cadastro atende os
    regimes: o REIDI tem uma linha por projeto, e o REPES, uma linha por
    pessoa jurídica.

-   Quais tributos ficam suspensos depende do regime e é regra do Motor
    de Regras, não coluna: no REIDI, PIS/COFINS; no REPES, PIS/COFINS e,
    na importação, IPI.

-   REDATA (regime de datacenter da Lei 15.504/2026): fica fora do
    desenho. Alberto decidiu desconsiderá-lo porque os benefícios de
    PIS/Cofins e IPI expiram em 31/12/2026. O domínio de tipos de regime
    é aberto, então o REDATA pode entrar depois sem mudar o dicionário.

-   Validações na linha, na data do fato: a habilitação está vigente e
    ativa; o titular é quem compra (a filial ou a empresa) e não é
    optante do Simples; a rota operacional da destinação é compatível
    com o regime (por exemplo, obra de infraestrutura e imobilizado); e
    o produto ou serviço é elegível ao regime. As duas últimas são
    regras do Motor de Regras, por NCM, serviço e destinação, e não
    colunas fixas. Quando uma validação falha, o sistema avisa o usuário
    e registra o motivo no rastro.

-   A habilitação é escolhida pelo usuário na própria linha, entre as
    vigentes do comprador (decisão de Alberto); ligar a habilitação à
    obra ou ao item do orçamento, para o sistema sugerir sozinho, fica
    como evolução futura. O motor usa a habilitação da linha como
    critério: com habilitação vigente, sugere a suspensão da
    contribuição; ao vencer a habilitação, deixa de sugerir. O perfil
    fiscal da empresa (seção 4) não guarda mais REIDI e REPES; guarda só
    os regimes que são da empresa como um todo.

-   Nas vendas, o raciocínio é o mesmo, na linha: o cliente informa em
    que vai aplicar o item e qual habilitação vale. Alberto confirmou
    que Mov_Pedido_Venda_Item e Mov_Nota_Fiscal_Saida_Item ganham
    ID_Habilitacao (opcional), com o titular igual ao destinatário, para
    a nota poder citar a habilitação e suspender a contribuição.

Cad_Habilitacao_Regime_Especial

Nova, na Fase 0 (no lugar da Cad_Participante_Habilitacao_Fiscal da
primeira versão). Ato de habilitação num regime especial federal ---
REIDI, REPES e os que vierem (Reporto, Recof, Padis, entre outros), por
domínio aberto. O REIDI é por projeto: cada projeto aprovado é uma
linha. O REPES é por pessoa jurídica. O participante é apenas o titular
do ato.

*Vigência: sim --- a habilitação tem início e fim. Para o REIDI, o
início é a data da habilitação e o fim vem dos 5 anos do art. 5º,
acrescidos do tempo entre a aprovação do projeto e a habilitação. Como a
reforma tributária extingue PIS/COFINS em 2027, o fim de cada
habilitação decide até quando o motor sugere a suspensão.*

  ---------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                     **Descrição / regra**

  **ID_Habilitacao**                 *identificador*                     ---

  **ID_Participante_Titular**        *referência (Cad_Participante)*     Pessoa jurídica titular do ato: a
                                                                         empresa própria, quando compra, ou o
                                                                         cliente, quando vende.

  **ID_Tipo_Regime_Especial**        *referência (Cad_Classe_Sistema,    REIDI, REPES e demais.
                                     domínio =                           
                                     tipo_regime_especial_federal)*      

  **Numero_Habilitacao**             *código (até 30)*                   O número do ato da Receita Federal que
                                                                         concedeu a habilitação ou a
                                                                         co-habilitação. A nota cita esse número.

  **Tipo_Habilitacao**               *enumeração {habilitacao,           Habilitação é do titular do projeto;
                                     co_habilitacao}*                    co-habilitação é da empresa que executa
                                                                         a obra por empreitada contratada pelo
                                                                         titular (Decreto 6.144/2007, art. 5º, §
                                                                         2º).

  **ID_Habilitacao_Principal**       *referência                         Na co-habilitação, a habilitação do
                                     (Cad_Habilitacao_Regime_Especial,   titular do projeto. Obrigatória quando
                                     opcional)*                          Tipo_Habilitacao = co_habilitacao.

  **ID_Contrato**                    *referência (Cad_Gestao_Contrato,   Na co-habilitação, o contrato de
                                     Fase 6, opcional)*                  empreitada entre o titular e a
                                                                         executora.

  **ID_Setor_Infraestrutura**        *referência (Cad_Classe_Sistema,    O setor da obra, conforme a lei e o
                                     domínio =                           decreto. Domínio aberto, porque a lista
                                     setor_infraestrutura_reidi,         muda por lei. Só para o REIDI.
                                     opcional)*                          

  **Situacao_Habilitacao**           *enumeração {ativa, suspensa,       Ativa é a única que aceita novas
                                     cancelada}*                         aquisições. Suspensa: os benefícios
                                                                         ficam suspensos para novas aquisições
                                                                         até a regularização. Cancelada:
                                                                         encerrada (a pedido ou de ofício). A
                                                                         mudança de situação abre nova linha de
                                                                         vigência.

  **Percentual_Minimo_Exportacao**   *número, opcional*                  Só para o REPES: o percentual mínimo de
                                                                         exportação da receita bruta anual. 50 na
                                                                         Lei 11.196/2005 e na Lei 15.504/2026; o
                                                                         Decreto 5.712/2006 ainda cita 80 e 60,
                                                                         de redações antigas.

  **Numero_Ato_Aprovacao**           *código (até 30), opcional*         Número da portaria do ministério que
                                                                         aprovou o projeto (REIDI), publicada no
                                                                         Diário Oficial. A nota cita esse número.

  **Data_Aprovacao_Projeto**         *data, opcional*                    Entra no cálculo do prazo: o período
                                                                         entre a aprovação do projeto e a
                                                                         habilitação é acrescido aos 5 anos (art.
                                                                         5º).

  **Texto_Nota_Fiscal_Bens**         *texto, opcional*                   A frase que o decreto manda constar na
                                                                         venda de bens. Fica no cadastro, e não
                                                                         no código, para acompanhar o regime.

  **Texto_Nota_Fiscal_Servicos**     *texto, opcional*                   A frase para a venda de serviços.

  **Descricao_Projeto**              *texto, opcional*                   Nome do projeto habilitado, o \"onde
                                                                         será aplicado\".

  **Fundamento_Legal**               *texto, opcional*                   Ex.: Lei 11.488/2007 e Decreto
                                                                         6.144/2007, para o REIDI.

  **Vigencia_Inicio**                *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                              Último dia em que esta versão vale
                                                                         (inclusive). Sempre preenchida:
                                                                         31/12/9999 quando o fim é indefinido
                                                                         (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*                   Por que esta versão foi criada.
  ---------------------------------- ----------------------------------- ----------------------------------------

Mov_Pedido_Item_Destinacao, Mov_Nota_Fiscal_Entrada_Item_Destinacao,
Mov_Pedido_Venda_Item e Mov_Nota_Fiscal_Saida_Item --- campos novos

A habilitação, e o acompanhamento da suspensão até a conversão em
alíquota zero, na linha onde a aplicação do item é decidida.

*Vigência: sim --- a destinação e o item têm vigência própria.*

  ------------------------------------------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                                                           **Tipo lógico**                       **Descrição / regra**

  **Mov_Pedido_Item_Destinacao.ID_Habilitacao**                       *referência                           Preenchido quando essa parcela do item
                                                                      (Cad_Habilitacao_Regime_Especial,     será aplicada em projeto habilitado.
                                                                      opcional)*                            

  **Mov_Nota_Fiscal_Entrada_Item_Destinacao.ID_Habilitacao**          *referência                           Idem, para a nota sem pedido. Com
                                                                      (Cad_Habilitacao_Regime_Especial,     pedido, herda da destinação do pedido.
                                                                      opcional)*                            

  **Mov_Pedido_Item_Destinacao.ID_Situacao_Suspensao**                *referência (Cad_Classe_Sistema,      Suspensa, convertida em alíquota zero ou
                                                                      domínio =                             revertida (tributo recolhido com juros e
                                                                      situacao_suspensao_regime_especial,   multa por descumprimento). Preenchida
                                                                      opcional)*                            quando há habilitação. No REIDI, a
                                                                                                            conversão vem depois da incorporação ou
                                                                                                            utilização do bem na obra; no REPES,
                                                                                                            depois de cumprida a condição de
                                                                                                            exportação.

  **Mov_Pedido_Item_Destinacao.Data_Conversao**                       *data, opcional*                      Quando a suspensão virou alíquota zero
                                                                                                            ou foi revertida.

  **Mov_Nota_Fiscal_Entrada_Item_Destinacao.ID_Situacao_Suspensao**   *referência (Cad_Classe_Sistema,      Idem, para a nota sem pedido.
                                                                      domínio =                             
                                                                      situacao_suspensao_regime_especial,   
                                                                      opcional)*                            

  **Mov_Nota_Fiscal_Entrada_Item_Destinacao.Data_Conversao**          *data, opcional*                      Idem.

  **Mov_Pedido_Venda_Item.ID_Habilitacao**                            *referência                           Habilitação do cliente, informada por
                                                                      (Cad_Habilitacao_Regime_Especial,     ele para essa linha (confirmado por
                                                                      opcional)*                            Alberto).

  **Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao**                       *referência                           Herdada do pedido de venda; citada na
                                                                      (Cad_Habilitacao_Regime_Especial,     nota.
                                                                      opcional)*                            
  ------------------------------------------------------------------- ------------------------------------- ----------------------------------------

4.2. Alíquotas por estado e município do local da operação

A alíquota do IBS depende do estado e do município do local da operação.
Cad_Aliquota (Fase 0) hoje distingue a alíquota só pela descrição. Para
o sistema achar a alíquota pela chave, sem depender de texto, e pela
regra de otimização das consultas, ela ganha o estado e o município.

Cad_Aliquota --- campos novos

Chaves de consulta da alíquota por localidade.

*Vigência: sim --- a alíquota já tem vigência.*

  ---------------------------- ----------------- ----------------------------------------
  **Campo**                    **Tipo lógico**   **Descrição / regra**

  **ID_Estado**                *referência       A UF a que a alíquota se aplica; no IBS,
                               (Cad_Estado,      a UF do local da operação. Vazio para
                               opcional)*        alíquota federal.

  **ID_Municipio**             *referência       O município a que a alíquota se aplica,
                               (Cad_Municipio,   para o IBS e para o ISS. Vazio quando a
                               opcional)*        alíquota vale para o estado inteiro.

  **Eh_Aliquota_Referencia**   *booleano*        Se a linha é a alíquota de referência do
                                                 tributo e do ente, e não a alíquota
                                                 própria que o estado ou o município
                                                 fixou. A repartição dos regimes
                                                 especiais de imóveis (arts. 485, § 8º,
                                                 486, § 13, e 487, § 12, da LC 214) usa a
                                                 alíquota de referência (art. 344,
                                                 parágrafo único, IV; seção 6.1).
  ---------------------------- ----------------- ----------------------------------------

5\. Tributos e Apuração (V-22 a V-25)

5.1. CST, CSOSN e direção de uso (V-22)

Cad_Cst ganha o campo Aplicacao (enumeração {entrada, saida, ambas}) ---
o CST de IPI e o de PIS/COFINS têm faixas diferentes para entrada e
saída --- e a família csosn (101, 102, 103, 201, 202, 203, 300, 400, 500
e 900, publicados pelo Comitê Gestor do Simples Nacional e pelo CONFAZ).
Assim, a nota de um fornecedor do Simples passa a ter onde apontar.

5.2. DIFAL e Fundo de Combate à Pobreza (V-23)

Não entram colunas novas por tributo. O modelo do dicionário já é uma
linha de Mov_Apuracao_Tributo_Item por tributo; DIFAL e FCP entram como
tributos em Cad_Imposto (ICMS da UF de destino, FCP, FCP da substituição
tributária e FCP da UF de destino), cada um com a sua base e a sua
alíquota. Mov_Apuracao_Tributo_Item ganha ID_Estado_Destino, e a
apuração passa a ser por UF de destino quando houver DIFAL (registro
E300). As alíquotas de FCP por UF ficam em Cad_Aliquota.

5.3. Códigos complementares da NF-e (V-24)

Mov_Apuracao_Tributo_Item --- campos novos

Códigos complementares exigidos pela NF-e e pela EFD.

*Vigência: não.*

  -------------------------------- ----------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**               **Descrição / regra**

  **ID_Estado_Destino**            *referência (Cad_Estado,      UF de destino do DIFAL e do FCP de
                                   opcional)*                    destino.

  **ID_Beneficio_Fiscal_Icms**     *referência                   cBenef.
                                   (Cad_Beneficio_Fiscal_Icms,   
                                   opcional)*                    

  **ID_Enquadramento_Ipi**         *referência                   cEnq --- 3 dígitos.
                                   (Cad_Classe_Sistema, domínio  
                                   = enquadramento_ipi,          
                                   opcional)*                    

  **ID_Motivo_Desoneracao_Icms**   *referência                   Valor_Desonerado já existe; faltava o
                                   (Cad_Classe_Sistema, domínio  motivo.
                                   = motivo_desoneracao_icms,    
                                   opcional)*                    

  **ID_Modalidade_Base_Icms**      *referência                   modBC.
                                   (Cad_Classe_Sistema, domínio  
                                   = modalidade_base_icms,       
                                   opcional)*                    

  **ID_Modalidade_Base_Icms_St**   *referência                   modBCST.
                                   (Cad_Classe_Sistema, domínio  
                                   = modalidade_base_icms_st,    
                                   opcional)*                    
  -------------------------------- ----------------------------- ----------------------------------------

Cad_Beneficio_Fiscal_Icms

Nova. Código de benefício fiscal do ICMS, tabela por UF.

*Vigência: sim --- a UF revisa a tabela.*

  ------------------------------------- ----------------- ----------------------------------------
  **Campo**                             **Tipo lógico**   **Descrição / regra**

  **ID_Beneficio_Fiscal_Icms**          *identificador*   ---

  **ID_Beneficio_Fiscal_Icms_Versao**   *identificador da Chave primária da versão --- mestre
                                        versão*           referenciado.

  **ID_Estado**                         *referência       ---
                                        (Cad_Estado) ---  
                                        identidade*       

  **Codigo**                            *código (até 10)  Único por UF.
                                        --- identidade*   

  **Descricao**                         *texto*           ---

  **Vigencia_Inicio**                   *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                      *data*            Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**                   *texto, opcional* Por que esta versão foi criada.
  ------------------------------------- ----------------- ----------------------------------------

Cad_Beneficio_Fiscal_Icms_Cst

Nova. Quais CSTs cada benefício admite.

*Vigência: não --- a validade é a do benefício.*

  ------------------------------ ----------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**               **Descrição / regra**

  **ID_Beneficio_Fiscal_Icms**   *referência                   ---
                                 (Cad_Beneficio_Fiscal_Icms)   
                                 --- chave primária            
                                 (composta)*                   

  **ID_Cst**                     *referência (Cad_Cst) ---     ---
                                 chave primária (composta)*    
  ------------------------------ ----------------------------- ----------------------------------------

5.4. EFD-Contribuições (V-25)

As tabelas 4.3.5 (contribuição social), 4.3.6 (tipo de crédito) e 4.3.7
(base do crédito) são só código e descrição, e entram como domínios. A
natureza da receita (tabelas 4.3.10 a 4.3.17) tem relações próprias e
vira entidade. É obrigatória na receita com CST 04 a 09 (monofásica,
alíquota zero, suspensão, não incidência). Continua necessária depois da
extinção de PIS/COFINS em 2027, para retificar períodos dentro dos 5
anos de decadência.

Mov_Apuracao_Tributo_Item --- campos novos de PIS/COFINS

Preenchidos só na apuração de PIS/COFINS.

*Vigência: não.*

  ---------------------------- ----------------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**                     **Descrição / regra**

  **ID_Contribuicao_Social**   *referência (Cad_Classe_Sistema,    Tabela 4.3.5.
                               domínio =                           
                               contribuicao_social_pis_cofins,     
                               opcional)*                          

  **ID_Tipo_Credito**          *referência (Cad_Classe_Sistema,    Tabela 4.3.6 --- para todo crédito
                               domínio = tipo_credito_pis_cofins,  tomado.
                               opcional)*                          

  **ID_Base_Credito**          *referência (Cad_Classe_Sistema,    Tabela 4.3.7 --- natureza da base do
                               domínio = base_credito_pis_cofins,  crédito.
                               opcional)*                          

  **ID_Natureza_Receita**      *referência                         Obrigatória na receita com CST 04 a 09.
                               (Cad_Natureza_Receita_Pis_Cofins,   
                               opcional)*                          
  ---------------------------- ----------------------------------- ----------------------------------------

Cad_Natureza_Receita_Pis_Cofins

Nova. Natureza da receita para CST 04 a 09.

*Vigência: sim.*

  -------------------------------- -------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**            **Descrição / regra**

  **ID_Natureza_Receita**          *identificador*            ---

  **ID_Natureza_Receita_Versao**   *identificador da versão*  Chave primária da versão --- mestre
                                                              referenciado.

  **Codigo**                       *código (3) ---            ---
                                   identidade*                

  **Descricao**                    *texto*                    ---

  **ID_Grupo_Natureza**            *referência                Tabelas 4.3.10 a 4.3.17: monofásico,
                                   (Cad_Classe_Sistema,       alíquota zero, suspensão e demais.
                                   domínio =                  
                                   grupo_natureza_receita)*   

  **Fundamento_Legal**             *texto, opcional*          ---

  **Vigencia_Inicio**              *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                     Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*          Por que esta versão foi criada.
  -------------------------------- -------------------------- ----------------------------------------

Cad_Natureza_Receita_Pis_Cofins_Cst

Nova. Quais CSTs cada natureza admite.

*Vigência: não.*

  ------------------------- ----------------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**                     **Descrição / regra**

  **ID_Natureza_Receita**   *referência                         ---
                            (Cad_Natureza_Receita_Pis_Cofins)   
                            --- chave primária (composta)*      

  **ID_Cst**                *referência (Cad_Cst) --- chave     ---
                            primária (composta)*                
  ------------------------- ----------------------------------- ----------------------------------------

Cad_Natureza_Receita_Pis_Cofins_Classificacao

Nova. A quais NCMs cada natureza se aplica --- é o que permite sugerir a
natureza pelo NCM, subindo a árvore (nas tabelas oficiais o vínculo é
por posição ou por código).

*Vigência: sim.*

  ------------------------------- ------------------------------------ ----------------------------------------
  **Campo**                       **Tipo lógico**                      **Descrição / regra**

  **ID_Natureza_Classificacao**   *identificador*                      ---

  **ID_Natureza_Receita**         *referência                          ---
                                  (Cad_Natureza_Receita_Pis_Cofins)*   

  **ID_Classificacao**            *referência                          Da nomenclatura NCM, de qualquer nível.
                                  (Cad_Classificacao_Mercadoria)*      

  **Vigencia_Inicio**             *data*                               Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                               Último dia em que esta versão vale
                                                                       (inclusive). Sempre preenchida:
                                                                       31/12/9999 quando o fim é indefinido
                                                                       (versão vigente).

  **Motivo_Vigencia**             *texto, opcional*                    Por que esta versão foi criada.
  ------------------------------- ------------------------------------ ----------------------------------------

6\. IRPJ e CSLL (V-26)

Seção nova em Contabilidade & Fiscal. O regime (real, presumido,
arbitrado) é o do participante; a forma de apuração vem de
Cad_Empresa_Perfil_Fiscal (seção 4). O IRPJ e a CSLL são da pessoa
jurídica, apuradas pelo CNPJ raiz e sem diferença por estado, conforme
Alberto: a apuração é por empresa, e o fechamento do bloco fiscal
referencia a filial matriz.

Cad_Percentual_Presuncao

Nova. Percentuais de presunção do Lucro Presumido, por atividade.

*Vigência: sim --- a lei altera percentuais por data.*

  ----------------------------- ----------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**         **Descrição / regra**

  **ID_Percentual_Presuncao**   *identificador*         ---

  **ID_Atividade_Presuncao**    *referência             Comércio, indústria, serviços em geral,
                                (Cad_Classe_Sistema,    transporte, entre outras.
                                domínio =               
                                atividade_presuncao)*   

  **Percentual_Irpj**           *número*                ---

  **Percentual_Csll**           *número*                ---

  **Vigencia_Inicio**           *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                  Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*       Por que esta versão foi criada.
  ----------------------------- ----------------------- ----------------------------------------

Cad_Presuncao_Acrescimo

Nova. O acréscimo da LC 224/2025 sobre os percentuais de presunção: 10%,
e só sobre o que exceder o limite de receita bruta anual --- hoje R\$ 5
milhões. Como o limite pode ser revisado ano a ano, é uma linha com
vigência, e não um valor no código.

*Vigência: sim --- o limite e o acréscimo podem ser revistos ano a ano.*

  ---------------------------- ----------------- ----------------------------------------
  **Campo**                    **Tipo lógico**   **Descrição / regra**

  **ID_Presuncao_Acrescimo**   *identificador*   ---

  **Limite_Receita_Anual**     *número*          A receita bruta anual acima da qual se
                                                 aplica o acréscimo. Só a parcela que
                                                 exceder o limite recebe o acréscimo.

  **Percentual_Acrescimo**     *número*          10, hoje. Incide sobre os percentuais de
                                                 presunção de IRPJ e CSLL.

  **Fundamento_Legal**         *texto, opcional* ---

  **Vigencia_Inicio**          *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*            Último dia em que esta versão vale
                                                 (inclusive). Sempre preenchida:
                                                 31/12/9999 quando o fim é indefinido
                                                 (versão vigente).

  **Motivo_Vigencia**          *texto, opcional* Por que esta versão foi criada.
  ---------------------------- ----------------- ----------------------------------------

Cad_Presuncao_Acrescimo_Periodo

Nova, por sugestão de Alberto. A proporção do limite anual para cada
periodicidade de apuração: hoje a apuração é trimestral, mas o cadastro
prevê mensal, bimestral, semestral e anual, cada uma com a sua
proporção. O limite do período é o limite anual multiplicado pela
proporção; nada disso fica no código.

*Vigência: não --- pertence à linha de Cad_Presuncao_Acrescimo e herda a
vigência dela; quando o limite é revisto, a nova linha traz as suas
proporções.*

  ------------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**                    **Descrição / regra**

  **ID_Presuncao_Acrescimo_Periodo**   *identificador*                    ---

  **ID_Presuncao_Acrescimo**           *referência                        A linha do limite a que a proporção
                                       (Cad_Presuncao_Acrescimo)*         pertence; único por
                                                                          (ID_Presuncao_Acrescimo,
                                                                          ID_Periodicidade).

  **ID_Periodicidade**                 *referência (Cad_Classe_Sistema,   Mensal (1 mês), bimestral (2),
                                       domínio =                          trimestral (3), semestral (6) e anual
                                       periodicidade_limite_presuncao)*   (12). O número de meses de cada valor
                                                                          faz parte da definição do domínio.

  **Percentual_Limite**                *número*                           A proporção do limite anual válida para
                                                                          essa periodicidade, em percentual. Carga
                                                                          inicial aprovada por Alberto, dividindo
                                                                          por meses: mensal 1/12, bimestral 2/12,
                                                                          trimestral 25, semestral 50, anual 100.
  ------------------------------------ ---------------------------------- ----------------------------------------

Cálculo da base presumida: a receita do período até o limite do período
usa o percentual de presunção; a parcela que excede esse limite usa o
percentual multiplicado pelo acréscimo (por exemplo, 8% passa a 8,8%). O
limite do período é Limite_Receita_Anual × Percentual_Limite ÷ 100, na
linha de Cad_Presuncao_Acrescimo vigente e na periodicidade da apuração:
o sistema conta os meses entre Competencia_Inicio e Competencia_Fim de
Mov_Apuracao_Irpj_Csll e procura a periodicidade com esse número de
meses. Se a periodicidade não estiver cadastrada, a apuração fica com
pendência em vez de assumir uma proporção. Como a proporção é dado, e
não regra no código, uma correção depois da leitura do texto da lei não
exige mudar o dicionário.

Mov_Apuracao_Irpj_Csll

Nova. Uma apuração de IRPJ e CSLL de uma empresa, para um período.

*Vigência: não.*

  ------------------------ ----------------------- ----------------------------------------
  **Campo**                **Tipo lógico**         **Descrição / regra**

  **ID_Apuracao_Irpj**     *identificador*         ---

  **ID_Empresa**           *referência             ---
                           (Cad_Empresa)*          

  **Competencia_Inicio**   *competência*           Primeiro mês do período apurado.

  **Competencia_Fim**      *competência*           Último mês (igual ao início na
                                                   estimativa mensal).

  **Tipo_Apuracao**        *enumeração             Estimativa mensal e balancete de
                           {trimestral,            suspensão ou redução ficam em
                           estimativa_mensal,      estimativa_mensal.
                           anual}*                 

  **Regime_Aplicado**      *enumeração             Cópia do regime vigente na época.
                           {lucro_real,            
                           lucro_presumido,        
                           arbitrado}*             

  **Receita_Bruta**        *número*                ---

  **Status**               *enumeração {calculada, Confirmada = gerou o lançamento
                           confirmada}*            contábil.

  **ID_Lote**              *referência             O lote que contabilizou a provisão.
                           (Mov_Lote_Lancamento,   
                           opcional)*              
  ------------------------ ----------------------- ----------------------------------------

Mov_Apuracao_Irpj_Csll_Item

Nova. Uma linha por tributo da apuração: IRPJ, adicional de 10% do IRPJ
e CSLL.

*Vigência: não.*

  -------------------------------- --------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**             **Descrição / regra**

  **ID_Apuracao_Item**             *identificador*             ---

  **ID_Apuracao_Irpj**             *referência                 ---
                                   (Mov_Apuracao_Irpj_Csll)*   

  **ID_Imposto**                   *referência (Cad_Imposto,   ---
                                   Fase 0)*                    

  **Base_Calculo**                 *número*                    Presumida ou real.

  **Aliquota**                     *número*                    ---

  **Valor_Bruto**                  *número*                    ---

  **Valor_Deducoes**               *número*                    Incentivos, retenções na fonte e
                                                               estimativas já pagas.

  **Valor_Compensacao_Prejuizo**   *número*                    Limitada a 30% do lucro no Lucro Real.

  **Valor_A_Pagar**                *número*                    ---
  -------------------------------- --------------------------- ----------------------------------------

Lucro Real (e-LALUR e e-LACS): a Parte A registra as adições, exclusões
e compensações do período; a Parte B controla o que passa de um período
para outro. O saldo da Parte B é guardado por período fechado, pelo
mesmo critério dos saldos contábeis e de estoque.

Cad_Lalur_Tabela_Dinamica

Nova. A tabela dinâmica oficial da ECF (M300/M350): as linhas de adição,
exclusão e compensação.

*Vigência: sim --- muda a cada leiaute da ECF.*

  --------------------- ----------------- ----------------------------------------
  **Campo**             **Tipo lógico**   **Descrição / regra**

  **ID_Lalur_Tabela**   *identificador*   ---

  **Codigo**            *código (até 10)  Como publicado no leiaute da ECF.
                        --- identidade*   

  **Descricao**         *texto*           ---

  **Tipo_Lancamento**   *enumeração       ---
                        {adicao,          
                        exclusao,         
                        compensacao}*     

  **Tributo**           *enumeração       ---
                        {irpj, csll,      
                        ambos}*           

  **Vigencia_Inicio**   *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**      *data*            Último dia em que esta versão vale
                                          (inclusive). Sempre preenchida:
                                          31/12/9999 quando o fim é indefinido
                                          (versão vigente).

  **Motivo_Vigencia**   *texto, opcional* Por que esta versão foi criada.
  --------------------- ----------------- ----------------------------------------

Mov_Lalur_Lancamento_Parte_A

Nova. Um lançamento da Parte A.

*Vigência: não.*

  ------------------------- ------------------------------ ----------------------------------------
  **Campo**                 **Tipo lógico**                **Descrição / regra**

  **ID_Lalur_Lancamento**   *identificador*                ---

  **ID_Apuracao_Irpj**      *referência                    ---
                            (Mov_Apuracao_Irpj_Csll)*      

  **ID_Lalur_Tabela**       *referência                    ---
                            (Cad_Lalur_Tabela_Dinamica)*   

  **Valor**                 *número*                       ---

  **ID_Conta_Contabil**     *referência                    A conta que originou o ajuste.
                            (Cad_Conta_Contabil,           
                            opcional)*                     

  **ID_Lancamento**         *referência (Mov_Lancamento,   O lançamento contábil de origem.
                            opcional)*                     

  **Historico**             *texto, opcional*              ---
  ------------------------- ------------------------------ ----------------------------------------

Cad_Lalur_Conta_Parte_B

Nova. Uma conta de controle da Parte B: prejuízo fiscal, base negativa
da CSLL e demais.

*Vigência: sim.*

  ---------------------------- --------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**       **Descrição / regra**

  **ID_Lalur_Conta_Parte_B**   *identificador*       ---

  **ID_Empresa**               *referência           ---
                               (Cad_Empresa)*        

  **Tipo_Conta**               *enumeração           ---
                               {prejuizo_fiscal,     
                               base_negativa_csll,   
                               outra_controle}*      

  **Descricao**                *texto*               ---

  **Data_Constituicao**        *data*                Origem do saldo.

  **Vigencia_Inicio**          *data*                Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*     Por que esta versão foi criada.
  ---------------------------- --------------------- ----------------------------------------

Mov_Lalur_Parte_B_Movimento

Nova. Constituição, utilização, baixa ou ajuste de uma conta da Parte B.

*Vigência: não.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Lalur_Movimento**       *identificador*              ---

  **ID_Lalur_Conta_Parte_B**   *referência                  ---
                               (Cad_Lalur_Conta_Parte_B)*   

  **ID_Apuracao_Irpj**         *referência                  ---
                               (Mov_Apuracao_Irpj_Csll)*    

  **Tipo_Movimento**           *enumeração {constituicao,   ---
                               utilizacao, baixa, ajuste}*  

  **Valor**                    *número*                     ---

  **Data_Movimento**           *data*                       ---
  ---------------------------- ---------------------------- ----------------------------------------

Mov_Lalur_Parte_B_Saldo

Nova. Saldo de uma conta da Parte B ao fim da competência, guardado no
fechamento do bloco fiscal.

*Vigência: não --- retrato de um período fechado.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Lalur_Saldo**           *identificador*              ---

  **ID_Lalur_Conta_Parte_B**   *referência                  ---
                               (Cad_Lalur_Conta_Parte_B)*   

  **Competencia**              *competência*                Único por (conta, competência).

  **Saldo_Inicial**            *número*                     ---

  **Valor_Constituicoes**      *número*                     ---

  **Valor_Utilizacoes**        *número*                     ---

  **Saldo_Final**              *número*                     ---

  **Data_Hora_Geracao**        *data/hora*                  Quando foi gravado, ou regravado depois
                                                            de uma reabertura.
  ---------------------------- ---------------------------- ----------------------------------------

6.1. Regime Especial de Tributação da incorporação imobiliária (RET) e a
opção do art. 485 da LC 214

Alberto indicou a Lei 10.931/2004 e a Lei 12.024/2009 e depois colou o
texto da Instrução Normativa RFB 2.179, de 5 de março de 2024, que
regulamenta os regimes especiais de tributação e o pagamento unificado
de tributos das incorporações imobiliárias e das construções do Minha
Casa, Minha Vida e do Casa Verde e Amarela. Esta seção segue o texto da
instrução normativa, que reúne três regimes, cada um com regra própria:
(1) o RET da incorporação imobiliária em geral, com 4% da receita mensal
recebida, dividido em 1,71% de Cofins, 0,37% de PIS/Pasep, 1,26% de IRPJ
e 0,66% de CSLL, com o código de receita 4095 no DARF; (2) o RET da
incorporação ou construção de interesse social do Minha Casa, Minha Vida
(Faixa Urbano 1), com 1% da receita, dividido em 0,44% de Cofins, 0,09%
de PIS/Pasep, 0,31% de IRPJ e 0,16% de CSLL, com o código 1068, e sem
depender do valor da unidade; (3) o regime da construtora contratada no
Minha Casa, Minha Vida e no Casa Verde e Amarela (art. 29), com 1% da
receita auferida pelo contrato, quando a unidade custa até R\$ 100 mil
(contratos de 2009 a 2018), ou 4%, quando a unidade custa até R\$ 124
mil (contratos a partir de 2020).

O que mais a instrução normativa fixa e que o desenho usa: a opção é
feita pela incorporadora, por incorporação, com o Ato Declaratório
Executivo emitido pela Receita e a inscrição do CNPJ específico da
incorporação (evento 109); o pagamento é unificado, feito até o dia 20
do mês seguinte (o próximo dia útil quando cair em dia sem expediente) e
é definitivo; a base admite deduzir vendas canceladas, devoluções e
descontos incondicionais, e o excesso não deduzido no mês passa para o
seguinte; a escrituração contábil é segregada por incorporação; a
incorporação pode ser feita em sociedade em conta de participação (SCP);
o loteamento vinculado à construção de unidades é tratado como
incorporação desde 28/06/2022; o regime termina com o recebimento
integral das vendas das unidades ou do contrato; a baixa do CNPJ da
incorporação segue o art. 36; e os requisitos do art. 38 têm de ser
mantidos durante toda a fruição. Enquanto a exigibilidade estiver
suspensa, o DARF usa um código por tributo (4112, 4153, 4138 e 4166), e
não o código unificado.

Como Alberto disse que o sistema pode ser vendido para incorporadora,
esta seção fica no produto: as tabelas existem para todas as empresas, e
só a empresa que tiver um empreendimento cadastrado passa a apurar o
RET. Percentuais, composições, códigos de DARF e limites de valor são
dados com vigência, e não regra no código. Como Alberto apontou, o
limite de valor da unidade oscila ao longo do tempo. Pela instrução
normativa, o limite só se aplica ao regime da construtora do art. 29
(R\$ 100 mil e R\$ 124 mil conforme a época do contrato), e não ao RET
de interesse social do item 2, e por isso fica na regra, com vigência.

O RET na reforma tributária, lido no texto da Lei Complementar 214/2025
com as alterações da Lei Complementar 227/2026, que Alberto colou. O
art. 485 permite à incorporação imobiliária com patrimônio de afetação,
que tenha a opção pelo RET efetivada antes de 1º de janeiro de 2029,
optar pelo recolhimento do IBS e da CBS: 2,08% da receita mensal
recebida no RET geral (inciso I) e 0,53% no RET do Minha Casa, Minha
Vida (inciso II). O art. 510 unifica o IRPJ e a CSLL desses regimes em
1,92% e 0,47%, e o art. 542, XXVI, revoga o PIS e a COFINS; pelo art.
544, III, os arts. 509 a 515 e 542 valem desde 1º de janeiro de 2027.
Assim o total continua em 4% e em 1%, e só a composição muda: em vez de
PIS, COFINS, IRPJ e CSLL, passam a ser IRPJ e CSLL (1,92% no geral) mais
IBS e CBS (2,08% no geral). As alíquotas de 2,08%, 0,53% e 3,65% são
uniformes em todo o país (art. 472, parágrafo único, II), e o valor pago
é repartido entre a CBS e as parcelas estadual, distrital e municipal do
IBS na proporção das alíquotas de referência (art. 485, § 8º; art. 344,
parágrafo único, IV). Por isso o desenho não guarda um percentual fixo
por estado: guarda o percentual conjunto de IBS e CBS e faz a repartição
pelas alíquotas de referência de Cad_Aliquota.

Três ajustes do desenho, aprovados por Alberto: (1) a regra que vale
para o empreendimento fica fixada na data da opção
(Cad_Regra_Imobiliaria, referenciada por
Cad_Empreendimento_Imobiliario), e a composição do percentual tem
vigência própria e vale pela competência (a mesma regra é paga com PIS e
COFINS até dezembro de 2026 e com IBS e CBS depois); (2) CBS e IBS
entram na composição como tributos de Cad_Imposto, com a linha conjunta
de 2,08% repartida na apuração; (3) os efeitos do art. 485, §§ 2º a 6º
(créditos vedados, redutores não usados, aquisição por contribuinte do
regime regular, estorno dos créditos de custos indiretos) são
indicadores da regra, e não lógica no código. O mesmo mecanismo passa a
atender o parcelamento do solo do art. 486 e a locação do art. 487, com
3,65% (seção 6.2), e a incorporação que não optou pelo RET segue o
regime geral do Livro sobre bens imóveis (seção 6.3). Como o mecanismo
deixou de ser só do RET, as entidades ganharam nomes gerais:
Cad_Empreendimento_Imobiliario, Cad_Regra_Imobiliaria,
Cad_Regra_Imobiliaria_Composicao, Mov_Apuracao_Imobiliaria e
Mov_Apuracao_Imobiliaria_Item.

-   O empreendimento é um cadastro próprio, ligado à obra (Cad_Obra tem
    a modalidade incorporação imobiliária) e a um participante que
    representa o CNPJ específico do empreendimento, como já se faz com a
    matriz e as filiais (art. 270: a apuração é por empreendimento,
    vinculada a um CNPJ ou CPF específico, com cada obra, incorporação
    ou parcelamento como centro de custo distinto). A mesma tabela
    atende a construtora do art. 29, que não tem patrimônio de afetação:
    nesse caso o empreendimento aponta para o contrato de construção
    (Cad_Gestao_Contrato) em vez do memorial de incorporação.

-   A escrituração segregada usa o mecanismo de dimensão contábil que a
    obra já usa. Os custos e despesas indiretos são apropriados a cada
    empreendimento na proporção dos custos diretos próprios (Lei 10.931,
    art. 4º, § 4º; LC 214, art. 486, § 10), pela entidade
    Mov_Alocacao_Custo_Indireto_Imobiliario (seção 6.2).

-   As receitas e os custos de um empreendimento no RET ficam fora da
    apuração regular de IRPJ, CSLL, PIS e COFINS da empresa (Lei 12.024,
    art. 2º, § 3º) e, com a opção do art. 485, fora da apuração regular
    do IBS e da CBS (§ 1º). A apuração de IRPJ e CSLL da seção 6 passa a
    excluir as linhas ligadas a um empreendimento no RET, e a apuração
    de tributos por item (Mov_Apuracao_Tributo_Item) não gera crédito
    para as compras marcadas com o empreendimento (art. 485, § 2º; seção
    6.3).

Cad_Empreendimento_Imobiliario

Nova, em Contabilidade & Fiscal (antes Cad_Incorporacao_Imobiliaria). Um
empreendimento da empresa: a incorporação imobiliária, com o patrimônio
de afetação, o parcelamento do solo, ou a construção contratada no Minha
Casa, Minha Vida ou no Casa Verde e Amarela. É a unidade de apuração do
art. 270 da LC 214: cada empreendimento tem CNPJ ou CPF específico e é
um centro de custo distinto.

*Vigência: não --- a opção é irretratável e o fim é um fato, a data do
recebimento integral; a regra fica fixada na data da opção
(ID_Regra_Imobiliaria) e o que muda por competência está na composição.*

  ---------------------------------------- ------------------------- ------------------------------------------------------------
  **Campo**                                **Tipo lógico**           **Descrição / regra**

  **ID_Empreendimento**                    *identificador*           ---

  **ID_Empresa**                           *referência               A incorporadora, a loteadora ou a construtora.
                                           (Cad_Empresa)*            

  **Tipo_Empreendimento**                  *enumeração               A construção contratada é o caso do art. 29 da IN 2.179; o
                                           {incorporacao,            parcelamento do solo é o do art. 486 da LC 214.
                                           parcelamento_solo,        
                                           construcao_contratada}*   

  **ID_Participante_Especifico**           *referência               O participante com o CNPJ ou o CPF específico do
                                           (Cad_Participante,        empreendimento, exigido no DARF (Lei 10.931, art. 5º,
                                           opcional)*                parágrafo único; IN 2.179, inscrição no evento 109) e na
                                                                     apuração do IBS e da CBS (LC 214, art. 270).

  **ID_Obra**                              *referência (Cad_Obra,    A obra do empreendimento.
                                           opcional)*                

  **ID_Contrato**                          *referência               O contrato de construção, quando o empreendimento é a
                                           (Cad_Gestao_Contrato,     construção contratada do art. 29.
                                           Fase 6, opcional)*        

  **ID_Municipio**                         *referência               O município onde fica o imóvel; é ele que decide a parcela
                                           (Cad_Municipio)*          municipal e a estadual do IBS na repartição do pagamento.

  **Descricao**                            *texto*                   O nome do empreendimento.

  **Codigo_Obra_Cadastro**                 *código (até 30),         A identificação cadastral da obra de construção civil no
                                           opcional*                 cadastro imobiliário (LC 214, art. 269 e 265). O tamanho
                                                                     definitivo depende do leiaute oficial (seção 12).

  **Estrutura_Juridica**                   *enumeração {direta,      Se o empreendimento é feito direto pela empresa ou por
                                           scp}*                     sociedade em conta de participação; na SCP o sócio ostensivo
                                                                     recolhe (LC 214, art. 264).

  **Numero_Registro_Incorporacao**         *código (até 30),         O registro do memorial de incorporação no cartório de
                                           opcional*                 imóveis. Vazio na construção do art. 29 e no parcelamento.

  **Data_Registro_Memorial**               *data, opcional*          ---

  **Data_Afetacao**                        *data, opcional*          O registro da afetação, requisito da opção pelo RET da
                                                                     incorporação e do art. 485.

  **Numero_Registro_Parcelamento**         *código (até 30),         O registro do parcelamento do solo (Lei 6.766/1979); o
                                           opcional*                 pedido de registro tem de estar efetivado antes de 1º de
                                                                     janeiro de 2029 para a opção do art. 486.

  **Data_Registro_Parcelamento**           *data, opcional*          ---

  **ID_Regra_Imobiliaria**                 *referência               A regra fixada na data da opção (RET, ou art. 485/486);
                                           (Cad_Regra_Imobiliaria,   vazio se o empreendimento não optou por regime especial e
                                           opcional)*                segue o regime geral da seção 6.3. Cada linha de
                                                                     Cad_Regra_Imobiliaria é uma versão, e a referência guarda a
                                                                     que valia na data da opção.

  **Numero_Ade_Opcao**                     *código (até 30),         O número do Ato Declaratório Executivo da Receita que
                                           opcional*                 reconhece a opção pelo RET.

  **Data_Ade_Opcao**                       *data, opcional*          A data do Ato Declaratório Executivo; é a data da opção que
                                                                     fixa a regra. A opção é irretratável.

  **Opcao_Ibs_Cbs**                        *booleano*                Se a empresa optou pelo recolhimento de IBS e CBS na forma
                                                                     do art. 485 (RET) ou do art. 486 (parcelamento do solo).
                                                                     Verdadeiro muda a composição aplicada
                                                                     (Cad_Regra_Imobiliaria_Composicao.Condicao_Opcao_Ibs_Cbs).

  **Data_Opcao_Ibs_Cbs**                   *data, opcional*          A data da opção pelo IBS e pela CBS; só preenchida quando
                                                                     Opcao_Ibs_Cbs é verdadeiro. A forma e o prazo da opção
                                                                     dependem de regulamento (seção 12).

  **Data_Inscricao_Cnpj_Empreendimento**   *data, opcional*          A inscrição do CNPJ específico do empreendimento (evento
                                                                     109).

  **Data_Baixa_Cnpj_Empreendimento**       *data, opcional*          A baixa do CNPJ do empreendimento, feita depois do fim do
                                                                     regime (IN 2.179, art. 36).

  **Data_Recebimento_Integral**            *data, opcional*          O recebimento integral das vendas das unidades ou do
                                                                     contrato, quando o RET termina.
  ---------------------------------------- ------------------------- ------------------------------------------------------------

Cad_Regra_Imobiliaria

Nova, em Contabilidade & Fiscal (antes Cad_Ret_Regra). Os parâmetros de
cada regime especial de tributação de imóveis: os três tipos de RET e as
opções dos arts. 486 e 487 da LC 214. Alberto apontou que o limite de
valor oscila ao longo do tempo, por isso é dado com vigência, e não
valor no código. Os efeitos do art. 485, §§ 2º a 6º, e dos artigos
correspondentes são indicadores da regra.

*Vigência: sim --- a lei muda critérios, códigos, limites e efeitos por
data; uma mudança é uma nova linha, e a antiga continua valendo para os
empreendimentos que optaram na sua época.*

  ------------------------------------ --------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**             **Descrição / regra**

  **ID_Regra_Imobiliaria**             *identificador*             ---

  **ID_Tipo_Regime_Imobiliario**       *referência                 Um de cinco: ret_geral (4%),
                                       (Cad_Classe_Sistema,        ret_interesse_social (1%),
                                       domínio =                   ret_construtora_art29,
                                       tipo_regime_imobiliario)*   parcelamento_art486 (3,65%) ou
                                                                   locacao_art487 (3,65%).

  **Criterio_Receita**                 *enumeração {recebida,      Recebida no RET da incorporação, no
                                       auferida}*                  parcelamento e na locação; auferida pelo
                                                                   contrato na construtora do art. 29.

  **Codigo_Receita_Darf**              *código (até 6), opcional*  O código de arrecadação unificado no
                                                                   DARF (carga inicial: 4095 no RET geral,
                                                                   1068 no de interesse social). Vazio nas
                                                                   linhas cujo recolhimento não é por DARF.

  **Valor_Maximo_Unidade**             *número, opcional*          O limite de valor da unidade. Só existe
                                                                   no regime da construtora do art. 29 (R\$
                                                                   100 mil ou R\$ 124 mil, conforme a
                                                                   vigência). Vazio nos outros.

  **Data_Limite_Opcao**                *data, opcional*            A data antes da qual o pedido de opção
                                                                   tem de estar efetivado: 1º de janeiro de
                                                                   2029 no art. 485, no art. 486 e no RET
                                                                   que conta para a opção do IBS e da CBS.

  **Pagamento_Definitivo**             *booleano*                  Se o pagamento é definitivo, sem
                                                                   restituição nem compensação (RET; art.
                                                                   486, § 8º; art. 487, § 7º).

  **Restituicao_No_Distrato**          *booleano*                  Se há restituição em caso de distrato da
                                                                   operação (só o art. 486, § 8º).

  **Veda_Credito_Ibs_Cbs**             *booleano*                  Se o crédito de IBS e CBS das aquisições
                                                                   do empreendimento é vedado (art. 485, §
                                                                   2º; art. 486, § 3º; art. 487, § 4º).

  **Veda_Redutores_Ajuste_Social**     *booleano*                  Se a opção impede o redutor de ajuste e
                                                                   o redutor social na alienação do imóvel
                                                                   (art. 485, § 3º; art. 486, § 4º; art.
                                                                   487, § 5º, só o social).

  **Estorna_Credito_Custo_Indireto**   *booleano*                  Se os créditos de IBS e CBS dos custos e
                                                                   despesas indiretos apropriados ao
                                                                   empreendimento têm de ser estornados
                                                                   (art. 485, § 6º; art. 486, § 11; art.
                                                                   487, § 10).

  **Impede_Deducao_Art_488**           *booleano*                  Se a dedução do art. 488 (seção 6.3) não
                                                                   pode ser usada por quem tem a opção
                                                                   (art. 488, § 5º).

  **Gera_Redutor_Ajuste_Adquirente**   *booleano*                  Se o adquirente do regime regular
                                                                   constitui redutor de ajuste como se
                                                                   comprasse de não contribuinte (art. 485,
                                                                   § 5º; art. 486, § 6º) e não tem crédito
                                                                   da aquisição (art. 485, § 4º; art. 486,
                                                                   § 5º).

  **Fundamento_Legal**                 *texto, opcional*           A lei ou a norma que fixou os parâmetros
                                                                   desta linha.

  **Vigencia_Inicio**                  *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                      Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*           Por que esta versão foi criada.
  ------------------------------------ --------------------------- ----------------------------------------

Cad_Regra_Imobiliaria_Composicao

Nova, em Contabilidade & Fiscal (antes Cad_Ret_Composicao). A composição
do percentual por tributo: quanto de IRPJ, CSLL, PIS, COFINS, CBS e IBS
há em cada linha da regra, em cada período. Tem vigência própria porque
a mesma regra é paga com uma composição até dezembro de 2026 e com outra
depois (LC 214, arts. 485, 510 e 542, XXVI).

*Vigência: sim --- própria, pela competência; o percentual conjunto e o
de cada tributo mudam por lei, e uma mudança é uma nova linha.*

  ------------------------------------- -------------------------- -------------------------------------------------
  **Campo**                             **Tipo lógico**            **Descrição / regra**

  **ID_Regra_Imobiliaria_Composicao**   *identificador*            ---

  **ID_Regra_Imobiliaria**              *referência                Única por (ID_Regra_Imobiliaria, ID_Imposto,
                                        (Cad_Regra_Imobiliaria)*   Tipo_Linha, Condicao_Opcao_Ibs_Cbs,
                                                                   Vigencia_Inicio).

  **Tipo_Linha**                        *enumeração {tributo,      tributo = uma linha de um tributo de Cad_Imposto.
                                        conjunto_ibs_cbs}*         conjunto_ibs_cbs = o percentual conjunto de IBS e
                                                                   CBS (2,08% no RET geral e 0,53% no de interesse
                                                                   social), sem ID_Imposto, que a apuração reparte
                                                                   pelas alíquotas de referência.

  **ID_Imposto**                        *referência (Cad_Imposto,  IRPJ, CSLL, PIS, COFINS, CBS ou IBS. Vazio quando
                                        Fase 0, opcional)*         Tipo_Linha é conjunto_ibs_cbs.

  **Percentual_Receita**                *número*                   Percentual sobre a receita mensal. Carga inicial
                                                                   do RET geral até dezembro de 2026: 1,26 de IRPJ,
                                                                   0,66 de CSLL, 0,37 de PIS e 1,71 de COFINS,
                                                                   somando 4. A partir de janeiro de 2027, com a
                                                                   opção: 1,92 de IRPJ e CSLL (a divisão entre os
                                                                   dois é ponto de confirmação) e 2,08 conjuntos de
                                                                   IBS e CBS, somando 4. No de interesse social:
                                                                   0,31, 0,16, 0,09 e 0,44 (soma 1) e, a partir de
                                                                   2027, 0,47 de IRPJ e CSLL e 0,53 de IBS e CBS
                                                                   (soma 1). No art. 486 e no 487: 3,65 conjuntos.

  **Condicao_Opcao_Ibs_Cbs**            *enumeração {qualquer,     Se a linha vale só para o empreendimento que
                                        com_opcao, sem_opcao}*     optou pelo IBS e pela CBS
                                                                   (Cad_Empreendimento_Imobiliario.Opcao_Ibs_Cbs),
                                                                   só para o que não optou, ou para os dois.

  **Codigo_Receita_Darf_Suspensa**      *código (até 6), opcional* O código do DARF deste tributo enquanto a
                                                                   exigibilidade está suspensa (carga inicial: 4112,
                                                                   4153, 4138 e 4166, conforme o tributo). Vazio se
                                                                   a linha não previr.

  **Vigencia_Inicio**                   *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                      *data*                     Último dia em que esta versão vale (inclusive).
                                                                   Sempre preenchida: 31/12/9999 quando o fim é
                                                                   indefinido (versão vigente).

  **Motivo_Vigencia**                   *texto, opcional*          Por que esta versão foi criada.
  ------------------------------------- -------------------------- -------------------------------------------------

Mov_Apuracao_Imobiliaria

Nova, em Contabilidade & Fiscal (antes Mov_Apuracao_Ret). A apuração
mensal de um empreendimento com regime especial, ou de uma locação
optante do art. 487, com pagamento unificado.

*Vigência: não.*

  -------------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                    **Descrição / regra**

  **ID_Apuracao_Imobiliaria**            *identificador*                    ---

  **ID_Empreendimento**                  *referência                        O empreendimento apurado. Exatamente um
                                         (Cad_Empreendimento_Imobiliario,   entre ID_Empreendimento e
                                         opcional)*                         ID_Locacao_Opcao é preenchido.

  **ID_Locacao_Opcao**                   *referência (Cad_Locacao_Opcao,    A opção de locação apurada (art. 487,
                                         opcional)*                         seção 6.2).

  **ID_Regra_Imobiliaria**               *referência                        A regra do empreendimento ou da opção,
                                         (Cad_Regra_Imobiliaria)*           fixada na data da opção; guarda de onde
                                                                            vieram os parâmetros. As linhas de
                                                                            composição são escolhidas pela
                                                                            competência.

  **Competencia**                        *competência*                      ---

  **Valor_Receita_Bruta**                *número*                           A receita do mês pelo critério da regra:
                                                                            recebida das unidades, mais receitas
                                                                            financeiras e variações monetárias (art.
                                                                            486, § 7º; art. 487, § 6º), ou auferida
                                                                            pelo contrato.

  **Valor_Deducoes**                     *número*                           Vendas canceladas, devoluções e
                                                                            descontos incondicionais do mês, mais o
                                                                            excesso não deduzido de meses
                                                                            anteriores, limitado à receita.

  **Valor_Excesso_Deducao_Proximo**      *número*                           O que sobrou de dedução e passa para o
                                                                            mês seguinte.

  **Valor_Base_Calculo**                 *número*                           A receita menos as deduções.

  **Valor_Total_A_Pagar**                *número*                           A soma dos itens. Pagamento definitivo,
                                                                            quando a regra assim previr.

  **Data_Vencimento**                    *data*                             O dia 20 do mês seguinte à receita, ou o
                                                                            próximo dia útil.

  **Indicador_Exigibilidade_Suspensa**   *booleano*                         Se a exigibilidade estava suspensa;
                                                                            nesse caso o DARF sai por tributo, com o
                                                                            código da composição.

  **Codigo_Receita_Darf**                *código (até 6), opcional*         O código unificado da regra, que leva o
                                                                            CNPJ do empreendimento. Vazio quando a
                                                                            exigibilidade estava suspensa e o código
                                                                            está nos itens, e quando o recolhimento
                                                                            do IBS e da CBS não é por DARF (seção
                                                                            12).

  **Status**                             *enumeração {calculada,            Confirmada = gerou o lançamento
                                         confirmada}*                       contábil.

  **ID_Lote**                            *referência (Mov_Lote_Lancamento,  O lote que contabilizou a apuração.
                                         opcional)*                         
  -------------------------------------- ---------------------------------- ----------------------------------------

Mov_Apuracao_Imobiliaria_Item

Nova, em Contabilidade & Fiscal (antes Mov_Apuracao_Ret_Item). Uma linha
por tributo, e por ente destinatário no caso do IBS e da CBS, da
apuração.

*Vigência: não.*

  ------------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                             **Tipo lógico**                       **Descrição / regra**

  **ID_Apuracao_Imobiliaria_Item**      *identificador*                       ---

  **ID_Apuracao_Imobiliaria**           *referência                           ---
                                        (Mov_Apuracao_Imobiliaria)*           

  **ID_Regra_Imobiliaria_Composicao**   *referência                           A linha de composição usada, escolhida
                                        (Cad_Regra_Imobiliaria_Composicao)*   pela competência; guarda a origem do
                                                                              percentual.

  **ID_Imposto**                        *referência (Cad_Imposto, Fase 0)*    O tributo. Na linha conjunta de IBS e
                                                                              CBS, o item gera uma linha para a CBS e
                                                                              uma para o IBS de cada ente.

  **Percentual_Aplicado**               *número*                              O percentual da composição na época; na
                                                                              linha conjunta, o percentual conjunto
                                                                              multiplicado pela proporção da alíquota
                                                                              de referência do tributo e do ente.

  **Valor_Tributo**                     *número*                              ---

  **Ente_Destino**                      *enumeração {uniao, estado,           A quem o valor pertence: união (CBS e
                                        municipio}*                           tributos federais), estado (parcela
                                                                              estadual do IBS) ou município (parcela
                                                                              municipal). O Distrito Federal tem a
                                                                              parcela estadual e a municipal, e cada
                                                                              uma vira uma linha.

  **ID_Estado**                         *referência (Cad_Estado, opcional)*   O estado, quando Ente_Destino é estado.

  **ID_Municipio**                      *referência (Cad_Municipio,           O município, quando Ente_Destino é
                                        opcional)*                            município.

  **ID_Aliquota_Referencia**            *referência (Cad_Aliquota, opcional)* A alíquota de referência
                                                                              (Cad_Aliquota.Eh_Aliquota_Referencia)
                                                                              que deu a proporção da repartição; vazio
                                                                              nos tributos que não são repartidos.

  **Codigo_Receita_Darf**               *código (até 6), opcional*            O código deste tributo no DARF quando a
                                                                              exigibilidade estava suspensa.
  ------------------------------------- ------------------------------------- ----------------------------------------

6.2. Parcelamento do solo e locação optantes: arts. 486 e 487 da LC 214

Alberto decidiu que estes dois regimes entram no Bloco 2. Pelo art. 486,
quem aliena imóvel decorrente de parcelamento do solo, com o pedido de
registro efetivado antes de 1º de janeiro de 2029, pode optar pelo
recolhimento de IBS e CBS de 3,65% da receita bruta recebida, e o
pagamento é definitivo, salvo distrato. Pelo art. 487, quem faz locação,
cessão onerosa ou arrendamento de imóvel por prazo determinado pode
optar pelos mesmos 3,65%, só para os contratos que a lei descreve: os
não residenciais, firmados até a publicação da LC 227 e registrados em
cartório até 31 de dezembro de 2025 (ou disponibilizados à Receita e ao
Comitê Gestor), pelo prazo original; e os residenciais, firmados até a
publicação, pelo prazo original ou até 31 de dezembro de 2028, o que
ocorrer primeiro. Os dois regimes usam Cad_Regra_Imobiliaria, a
composição e a apuração da seção 6.1. O parcelamento do solo é um
empreendimento (Tipo_Empreendimento = parcelamento_solo), e a locação é
uma opção por contrato, que a entidade abaixo registra.

Cad_Locacao_Opcao

Nova, em Contabilidade & Fiscal. A opção do art. 487 da LC 214 para um
contrato de locação, cessão onerosa ou arrendamento de imóvel por prazo
determinado, com os dados que a lei exige para a opção valer.

*Vigência: não --- a opção nasce de um contrato com data certa e o fim é
um fato calculado na criação; um aditivo que mude o prazo é tratado na
consolidação.*

  --------------------------------- -------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**            **Descrição / regra**

  **ID_Locacao_Opcao**              *identificador*            ---

  **ID_Empresa**                    *referência (Cad_Empresa)* O locador, cedente ou arrendador.

  **ID_Contrato**                   *referência                O contrato de locação, quando existe no
                                    (Cad_Gestao_Contrato, Fase sistema.
                                    6, opcional)*              

  **ID_Regra_Imobiliaria**          *referência                A regra do art. 487, fixada na data da
                                    (Cad_Regra_Imobiliaria)*   opção.

  **ID_Participante_Locatario**     *referência                O locatário, cessionário ou
                                    (Cad_Participante)*        arrendatário.

  **Finalidade**                    *enumeração {residencial,  Decide o critério de prazo e a data de
                                    nao_residencial}*          fim da opção (art. 487, § 1º, I e II).

  **Data_Assinatura_Contrato**      *data*                     A data de assinatura, que tem de ser
                                                               anterior à publicação da LC 227.

  **Forma_Comprovacao_Data**        *enumeração                Como a data foi comprovada; o pagamento
                                    {firma_reconhecida,        da locação até o último dia do mês
                                    assinatura_eletronica,     seguinte ao primeiro mês do contrato
                                    pagamento_locacao}*        vale só para o residencial.

  **Data_Registro_Cartorio**        *data, opcional*           O registro no Registro de Imóveis ou no
                                                               Registro de Títulos e Documentos; até 31
                                                               de dezembro de 2025 no não residencial,
                                                               quando não houver a disponibilização.

  **Data_Disponibilizacao_Fisco**   *data, opcional*           A disponibilização do contrato à Receita
                                                               e ao Comitê Gestor do IBS, que substitui
                                                               o registro no não residencial, nos
                                                               termos do regulamento.

  **Data_Opcao**                    *data*                     A data da opção.

  **Data_Fim_Prazo_Original**       *data*                     O fim do prazo original do contrato.

  **Data_Fim_Regime**               *data*                     Até quando a opção vale: o fim do prazo
                                                               original no não residencial; o menor
                                                               entre o fim do prazo original e 31 de
                                                               dezembro de 2028 no residencial.
  --------------------------------- -------------------------- ----------------------------------------

Cad_Locacao_Opcao_Imovel

Nova, em Contabilidade & Fiscal. Os imóveis de cada contrato com opção
do art. 487; um contrato pode abranger mais de um imóvel.

*Vigência: não.*

  ----------------------------- ---------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**        **Descrição / regra**

  **ID_Locacao_Opcao_Imovel**   *identificador*        ---

  **ID_Locacao_Opcao**          *referência            Único por (ID_Locacao_Opcao, ID_Imovel).
                                (Cad_Locacao_Opcao)*   

  **ID_Imovel**                 *referência            ---
                                (Cad_Imovel, seção     
                                6.3)*                  
  ----------------------------- ---------------------- ----------------------------------------

Mov_Alocacao_Custo_Indireto_Imobiliario

Nova, em Contabilidade & Fiscal. O rateio mensal dos custos e despesas
indiretos da empresa aos empreendimentos e às locações com regime
especial: na proporção dos custos diretos próprios, no RET e no
parcelamento (Lei 10.931, art. 4º, § 4º; LC 214, art. 486, § 10), e na
proporção das receitas, na locação (art. 487, § 9º). Também serve para
os custos indiretos alocados à dedução do art. 488 (seção 6.3).

*Vigência: não.*

  -------------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                    **Descrição / regra**

  **ID_Alocacao_Custo_Indireto**         *identificador*                    ---

  **ID_Empresa**                         *referência (Cad_Empresa)*         ---

  **Competencia**                        *competência*                      ---

  **ID_Empreendimento**                  *referência                        Exatamente um entre ID_Empreendimento e
                                         (Cad_Empreendimento_Imobiliario,   ID_Locacao_Opcao é preenchido.
                                         opcional)*                         

  **ID_Locacao_Opcao**                   *referência (Cad_Locacao_Opcao,    ---
                                         opcional)*                         

  **Finalidade_Alocacao**                *enumeração {regime_especial,      Se o rateio serve à apuração do regime
                                         deducao_art_488}*                  especial (estorno dos créditos) ou à
                                                                            dedução do art. 488.

  **Criterio_Rateio**                    *enumeração {custo_direto,         custo_direto no RET, no parcelamento e
                                         receita}*                          no art. 488; receita na locação.

  **Valor_Custo_Indireto_Total**         *número*                           Os custos e despesas indiretos pagos
                                                                            pela empresa no mês.

  **Valor_Base_Rateio_Empreendimento**   *número*                           Os custos diretos (ou a receita) do
                                                                            empreendimento ou da locação no mês.

  **Valor_Base_Rateio_Total**            *número*                           A soma dos custos diretos de todas as
                                                                            atividades da empresa (ou a receita
                                                                            total) no mês.

  **Percentual_Alocado**                 *número*                           A razão entre as duas bases.

  **Valor_Alocado**                      *número*                           O custo indireto que coube ao
                                                                            empreendimento ou à locação.

  **Valor_Credito_A_Estornar**           *número, opcional*                 Os créditos de IBS e CBS desses custos
                                                                            que a regra manda estornar
                                                                            (Estorna_Credito_Custo_Indireto); vazio
                                                                            quando Finalidade_Alocacao é
                                                                            deducao_art_488.

  **ID_Lote**                            *referência (Mov_Lote_Lancamento,  O lote que contabilizou o rateio e o
                                         opcional)*                         estorno.
  -------------------------------------- ---------------------------------- ----------------------------------------

6.3. Regime geral de bens imóveis e dedução do art. 488: arts. 251 a 270
e 488 da LC 214

O empreendimento que não optou por regime especial, e o contribuinte do
regime regular que aliena, aluga ou administra imóveis, seguem o
Capítulo dos bens imóveis (arts. 251 a 270). Alberto decidiu que ele
entra no Bloco 2. O dicionário não tem cadastro de imóvel, de unidade
imobiliária nem de redutor; Cad_Obra guarda só a classificação de obra
do PAIC. O que a lei cria e o desenho registra: (1) o redutor de ajuste,
vinculado a cada imóvel do contribuinte a partir de 1º de janeiro de
2027, que reduz a base na alienação (arts. 257 e 258), corrigido pelo
IPCA, composto do valor inicial e do que entra depois (ITBI, laudêmio e
contrapartidas urbanísticas e ambientais), e que se mantém na alienação
para contribuinte do regime regular, se funde na fusão e se reparte na
divisão do imóvel; (2) o redutor social, de R\$ 100 mil por imóvel
residencial novo, R\$ 30 mil por lote residencial e R\$ 600 por mês na
locação residencial, corrigido pelo IPCA e usado uma vez por imóvel
(arts. 259 e 260); (3) a alíquota reduzida em 50% e, na locação, em 70%
(art. 261); (4) o fato gerador por tipo de operação, e o IBS e a CBS
devidos em cada pagamento na locação, na administração e, na
incorporação e no parcelamento, na alienação das unidades (arts. 254, §
2º, e 262); (5) a permuta, não tributada salvo a torna, com regras
próprias para o redutor (art. 252, §§ 2º, 5º e 5º-A); (6) o CIB, código
do imóvel no cadastro nacional (art. 265); e (7) a apuração por
empreendimento, com CNPJ ou CPF específico (art. 270). O art. 488
acrescenta a dedução, a partir de 1º de janeiro de 2029, do IBS pago nas
aquisições de 2027 a 2032 usadas na obra, com fatores de 1,0 (2027 e
2028), 0,9, 0,8, 0,7 e 0,6 (2029 a 2032), que não vale para quem optou
pelo art. 485 ou pelo art. 486.

Cad_Imovel

Nova, em Contabilidade & Fiscal. O imóvel urbano ou rural que a empresa
tem, ou teve, e sobre o qual há operação, redutor ou opção: a unidade
autônoma, o lote, o terreno, o prédio para venda ou o imóvel locado. É a
chave do redutor de ajuste e do CIB.

*Vigência: não --- o imóvel é a identidade; uso e área que valeram em
cada operação ficam copiados na operação, e a divisão ou a fusão gera
novos imóveis por Cad_Imovel_Sucessao.*

  -------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                    **Descrição / regra**

  **ID_Imovel**                    *identificador*                    ---

  **ID_Empresa**                   *referência (Cad_Empresa)*         A empresa proprietária. Muda na
                                                                      alienação, pelo evento de
                                                                      Mov_Operacao_Imobiliaria.

  **ID_Empreendimento**            *referência                        O empreendimento de que o imóvel é
                                   (Cad_Empreendimento_Imobiliario,   unidade; vazio no imóvel que não veio de
                                   opcional)*                         empreendimento.

  **Descricao**                    *texto*                            ---

  **ID_Tipo_Imovel**               *referência (Cad_Classe_Sistema,   terreno, lote, unidade_autonoma,
                                   domínio = tipo_imovel)*            predio_isolado, imovel_rural, outro
                                                                      (art. 262, § 1º, define unidade
                                                                      imobiliária).

  **Uso_Imovel**                   *enumeração {residencial,          Decide o redutor social. O uso que valeu
                                   nao_residencial}*                  em cada operação é copiado para a
                                                                      operação.

  **Codigo_Cib**                   *código (até 30), opcional*        O código do imóvel no CIB, do Sistema
                                                                      Nacional de Gestão de Informações
                                                                      Territoriais (art. 265). O tamanho
                                                                      definitivo depende do leiaute oficial
                                                                      (seção 12).

  **Numero_Matricula**             *código (até 30), opcional*        A matrícula do imóvel no cartório.

  **Numero_Inscricao_Municipal**   *código (até 30), opcional*        A inscrição do imóvel na prefeitura
                                                                      (IPTU).

  **ID_Municipio**                 *referência (Cad_Municipio)*       O município onde fica o imóvel.

  **Area_M2**                      *número, opcional*                 A área, critério de repartição do
                                                                      redutor quando não se identifica o valor
                                                                      de mercado (art. 257, § 6º, II).

  **Data_Primeira_Ocupacao**       *data, opcional*                   A primeira ocupação; sem ela o imóvel é
                                                                      novo, conceito do redutor social (art.
                                                                      259, § 1º, III, conforme regulamento).
  -------------------------------- ---------------------------------- ----------------------------------------

Cad_Imovel_Sucessao

Nova, em Contabilidade & Fiscal. A sucessão entre imóveis em divisão
(desmembramento, subdivisão, parcelamento) e em fusão (remembramento,
unificação), que decide o que acontece com o redutor de ajuste: soma na
fusão (art. 257, § 5º) e repartição na divisão (§ 6º). Mesmo padrão das
demais tabelas de sucessão do dicionário.

*Vigência: não --- registra um evento.*

  --------------------------------- ------------------ ----------------------------------------
  **Campo**                         **Tipo lógico**    **Descrição / regra**

  **ID_Imovel_Sucessao**            *identificador*    ---

  **ID_Imovel_Origem**              *referência        ---
                                    (Cad_Imovel)*      

  **ID_Imovel_Destino**             *referência        ---
                                    (Cad_Imovel)*      

  **Tipo_Sucessao**                 *enumeração        desmembramento cobre a divisão em geral;
                                    {desmembramento,   fusao cobre remembramento e unificação;
                                    fusao,             novo_codigo é a troca de código sem
                                    novo_codigo}*      mudança do imóvel.

  **Criterio_Alocacao_Redutor**     *enumeração        valor_mercado ou area na divisão (art.
                                    {valor_mercado,    257, § 6º, I e II); integral na fusão e
                                    area, integral}*   no novo código.

  **Percentual_Alocacao_Redutor**   *número*           A parcela do redutor da origem que vai
                                                       para este destino; 100 na fusão e no
                                                       novo código.

  **Data_Evento**                   *data*             ---
  --------------------------------- ------------------ ----------------------------------------

Cad_Imovel_Redutor_Ajuste

Nova, em Contabilidade & Fiscal. O redutor de ajuste vinculado a um
imóvel (art. 257): o valor inicial, a data de constituição e a situação.
O valor corrigido na data da alienação é calculado a partir do índice.

*Vigência: não --- o valor muda por componentes
(Mov_Imovel_Redutor_Componente) e pela correção do índice; a situação
muda pela alienação.*

  ------------------------------ ------------------------------ ----------------------------------------
  **Campo**                      **Tipo lógico**                **Descrição / regra**

  **ID_Imovel_Redutor**          *identificador*                ---

  **ID_Imovel**                  *referência (Cad_Imovel)*      Único: um imóvel tem um redutor vigente.
                                                                Com a extinção, a mesma linha guarda a
                                                                data.

  **ID_Tipo_Valor_Inicial**      *referência                    aquisicao_2026 (art. 258, I, a),
                                 (Cad_Classe_Sistema, domínio = valor_referencia (I, b), construcao_2026
                                 tipo_valor_inicial_redutor)*   (II), aquisicao_nao_contribuinte (III),
                                                                mantido_do_alienante (art. 257, § 4º, I,
                                                                e art. 258, § 10), alocado_sucessao
                                                                (art. 257, §§ 5º e 6º).

  **Data_Constituicao**          *data*                         31 de dezembro de 2026 nos casos I e II
                                                                do art. 258; a data da operação no caso
                                                                III.

  **Valor_Inicial**              *número*                       O valor inicial, já atualizado pelo IPCA
                                                                até a data de constituição quando
                                                                aplicável (art. 258, § 4º).

  **ID_Serie_Cotacao**           *referência                    A série do IPCA, ou do índice que o
                                 (Cad_Serie_Cotacao)*           substituir, que corrige o valor da
                                                                constituição até a data em que o imposto
                                                                é devido (art. 257, § 3º).

  **Limitado_Valor_Aquisicao**   *booleano*                     Se o redutor fica limitado ao valor de
                                                                aquisição corrigido, na venda em menos
                                                                de 3 anos de imóvel comprado de
                                                                contribuinte sem comprovação do ganho de
                                                                capital e do ITBI (art. 258, § 5º).

  **Situacao**                   *enumeração {vigente,          Extinto quando o imóvel é vendido para
                                 extinto}*                      quem não é do regime regular (art. 257,
                                                                § 4º, II).

  **Data_Extincao**              *data, opcional*               ---

  **ID_Operacao_Extincao**       *referência                    A alienação que extinguiu o redutor.
                                 (Mov_Operacao_Imobiliaria,     
                                 opcional)*                     
  ------------------------------ ------------------------------ ----------------------------------------

Mov_Imovel_Redutor_Componente

Nova, em Contabilidade & Fiscal. O que entra no redutor depois do valor
inicial (art. 257, § 2º, II, e art. 258, §§ 6º e 7º): o ITBI e o
laudêmio da aquisição, e as contrapartidas urbanísticas e ambientais
pagas ao poder público. Um evento por pagamento.

*Vigência: não --- registra um evento; uma correção gera uma nova
linha.*

  --------------------------- ------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                **Descrição / regra**

  **ID_Redutor_Componente**   *identificador*                ---

  **ID_Imovel_Redutor**       *referência                    ---
                              (Cad_Imovel_Redutor_Ajuste)*   

  **ID_Tipo_Componente**      *referência                    itbi, laudemio,
                              (Cad_Classe_Sistema, domínio = outorga_onerosa_construir,
                              tipo_componente_redutor)*      outorga_onerosa_uso,
                                                             contrapartida_urbanistica,
                                                             contrapartida_ambiental,
                                                             doacao_area_publica, outra.

  **Data_Constituicao**       *data*                         A data do pagamento dos tributos e das
                                                             contrapartidas, ou da transferência ao
                                                             poder público dos bens cedidos (art.
                                                             258, § 9º); é daí que corre a correção.

  **Valor**                   *número*                       ---

  **ID_Titulo_Baixa**         *referência (Mov_Titulo_Baixa, O pagamento que originou o componente,
                              opcional)*                     quando existe no sistema.

  **Credito_Origem_Vedado**   *booleano*                     Se o crédito de IBS e CBS das aquisições
                                                             feitas para a contrapartida é vedado
                                                             (art. 258, § 8º).
  --------------------------- ------------------------------ ----------------------------------------

Cad_Redutor_Social_Imobiliario

Nova, em Contabilidade & Fiscal. Os valores do redutor social (arts. 259
e 260): dado com vigência, e não valor no código.

*Vigência: sim --- o valor e o índice mudam por lei.*

  ---------------------------- ----------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**         **Descrição / regra**

  **ID_Redutor_Social**        *identificador*         ---

  **ID_Tipo_Redutor_Social**   *referência             venda_imovel_residencial_novo,
                               (Cad_Classe_Sistema,    venda_lote_residencial ou
                               domínio =               locacao_residencial.
                               tipo_redutor_social)*   

  **Valor_Base**               *número*                R\$ 100.000 por imóvel residencial novo,
                                                       R\$ 30.000 por lote residencial, R\$ 600
                                                       por mês na locação residencial.

  **Periodicidade_Uso**        *enumeração             Uma vez por imóvel na venda (art. 259, §
                               {uma_vez_por_imovel,    2º); por mês na locação (art. 260).
                               por_mes_por_imovel}*    

  **Data_Base_Atualizacao**    *data*                  A data de publicação da LC 214 (16 de
                                                       janeiro de 2025), de onde corre a
                                                       atualização mensal pelo IPCA (art. 259,
                                                       § 3º; art. 260, parágrafo único).

  **ID_Serie_Cotacao**         *referência             A série do IPCA, ou do índice que o
                               (Cad_Serie_Cotacao)*    substituir.

  **Fundamento_Legal**         *texto, opcional*       ---

  **Vigencia_Inicio**          *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                  Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*       Por que esta versão foi criada.
  ---------------------------- ----------------------- ----------------------------------------

Cad_Regime_Geral_Imobiliario

Nova, em Contabilidade & Fiscal. Os parâmetros do regime geral por tipo
de operação com imóvel: redução de alíquota, momento do fato gerador e
efeitos sobre os redutores (arts. 253, 254, 261 e 262). Dado com
vigência, e não regra no código.

*Vigência: sim --- a lei muda percentuais e momentos por data; uma
mudança é uma nova linha.*

  ---------------------------------- ----------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**               **Descrição / regra**

  **ID_Regime_Geral_Imobiliario**    *identificador*               ---

  **ID_Tipo_Operacao_Imobiliaria**   *referência                   alienacao,
                                     (Cad_Classe_Sistema, domínio  alienacao_incorporacao_parcelamento,
                                     = tipo_operacao_imobiliaria)* cessao_direitos_reais,
                                                                   locacao_cessao_arrendamento,
                                                                   locacao_ate_90_dias (art. 253, regras de
                                                                   hotelaria), administracao_intermediacao,
                                                                   construcao_civil.

  **Percentual_Reducao_Aliquota**    *número*                      50 nas operações do Capítulo; 70 na
                                                                   locação, cessão onerosa e arrendamento
                                                                   (art. 261 e parágrafo único).

  **Momento_Fato_Gerador**           *enumeração {ato_alienacao,   Art. 254: no ato da alienação, na
                                     celebracao_ato, pagamento,    celebração do ato de direito real, no
                                     fornecimento}*                pagamento (locação, administração e
                                                                   intermediação) ou no fornecimento
                                                                   (construção civil).

  **Devido_Em_Cada_Pagamento**       *booleano*                    Se o imposto é devido em cada pagamento,
                                                                   o caso da locação e da administração
                                                                   (art. 254, § 2º) e da alienação na
                                                                   incorporação e no parcelamento (art.
                                                                   262).

  **Permite_Redutor_Ajuste**         *booleano*                    Se o redutor de ajuste reduz a base
                                                                   (alienação, art. 257, § 1º).

  **Permite_Redutor_Social**         *booleano*                    Se o redutor social reduz a base
                                                                   (alienação residencial nova, lote e
                                                                   locação residencial).

  **Fundamento_Legal**               *texto, opcional*             ---

  **Vigencia_Inicio**                *data*                        Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                        Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*             Por que esta versão foi criada.
  ---------------------------------- ----------------------------- ----------------------------------------

Mov_Operacao_Imobiliaria

Nova, em Contabilidade & Fiscal. Uma operação com imóvel no regime
geral: alienação, cessão de direitos reais, locação, administração ou
intermediação, ou construção civil. Guarda o valor, os redutores
aplicados e a base; a apuração do imposto vai para
Mov_Apuracao_Tributo_Item (Origem_Tipo = pagamento_imobiliario).

*Vigência: não.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Operacao_Imobiliaria**       *identificador*                    ---

  **ID_Empresa**                    *referência (Cad_Empresa)*         ---

  **ID_Imovel**                     *referência (Cad_Imovel)*          ---

  **ID_Empreendimento**             *referência                        O empreendimento, quando a operação é
                                    (Cad_Empreendimento_Imobiliario,   dele; a apuração é por empreendimento
                                    opcional)*                         (art. 270).

  **ID_Regime_Geral_Imobiliario**   *referência                        A linha vigente na data do fato gerador.
                                    (Cad_Regime_Geral_Imobiliario)*    

  **ID_Participante_Contraparte**   *referência (Cad_Participante)*    O adquirente, locatário, ou tomador.

  **Contraparte_Regime_Regular**    *booleano*                         Se a contraparte é contribuinte do
                                                                       regime regular; decide se o redutor se
                                                                       mantém ou se extingue (art. 257, § 4º) e
                                                                       se o adquirente tem direito ao crédito.

  **Data_Fato_Gerador**             *data*                             A data do ato, na alienação (art. 254, §
                                                                       1º), ou do primeiro pagamento nos
                                                                       demais.

  **Uso_Imovel**                    *enumeração {residencial,          O uso na operação, copiado do cadastro.
                                    nao_residencial}*                  

  **Eh_Imovel_Novo**                *booleano*                         Se o imóvel era novo na operação,
                                                                       conceito do redutor social.

  **Valor_Operacao**                *número*                           O valor total da operação, com juros e
                                                                       variações monetárias (art. 255, § 1º).

  **ID_Pedido_Venda**               *referência (Mov_Pedido_Venda,     O pedido de venda que originou a
                                    opcional)*                         operação, quando existe.

  **ID_Nota_Fiscal_Saida**          *referência                        O documento fiscal emitido, quando
                                    (Mov_Nota_Fiscal_Saida, opcional)* existe.

  **Status**                        *enumeração {calculada,            Confirmada = gerou o lançamento
                                    confirmada}*                       contábil.
  --------------------------------- ---------------------------------- ----------------------------------------

Mov_Operacao_Imobiliaria_Pagamento

Nova, em Contabilidade & Fiscal. Cada pagamento de uma operação, com a
parte do redutor de ajuste e do redutor social que cabe a ele: os
redutores são deduzidos de cada parcela na proporção do valor total do
imóvel (art. 262, § 4º), inclusive as pagas antes de 1º de janeiro de
2027 (§ 5º).

*Vigência: não.*

  ---------------------------------- ----------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**               **Descrição / regra**

  **ID_Operacao_Pagamento**          *identificador*               ---

  **ID_Operacao_Imobiliaria**        *referência                   ---
                                     (Mov_Operacao_Imobiliaria)*   

  **Data_Pagamento**                 *data*                        ---

  **Valor_Pago**                     *número*                      ---

  **Percentual_Sobre_Valor_Total**   *número*                      A razão entre o valor pago e o valor
                                                                   total da operação, que rateia os
                                                                   redutores.

  **Valor_Redutor_Ajuste**           *número*                      A parte do redutor de ajuste, corrigido
                                                                   na data, que reduz a base desta parcela.

  **Valor_Redutor_Social**           *número*                      A parte do redutor social que reduz a
                                                                   base desta parcela, até o limite da
                                                                   base.

  **Valor_Base_Calculo**             *número*                      O valor pago menos os redutores.

  **ID_Titulo_Baixa**                *referência                   A baixa do título que recebeu o
                                     (Mov_Titulo_Baixa, opcional)* pagamento.
  ---------------------------------- ----------------------------- ----------------------------------------

Mov_Permuta_Imovel

Nova, em Contabilidade & Fiscal. A permuta de imóveis, não tributada
salvo a torna (art. 252, § 2º, I), e o que acontece com o redutor de
ajuste do imóvel dado e do recebido (§§ 5º e 5º-A; § 6º para a dação em
pagamento).

*Vigência: não --- registra um evento.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Permuta_Imovel**             *identificador*                    ---

  **ID_Empresa**                    *referência (Cad_Empresa)*         ---

  **ID_Participante_Contraparte**   *referência (Cad_Participante)*    ---

  **ID_Imovel_Dado**                *referência (Cad_Imovel)*          O imóvel que a empresa entrega.

  **ID_Imovel_Recebido**            *referência (Cad_Imovel,           O imóvel que a empresa recebe; vazio
                                    opcional)*                         enquanto a unidade a construir não
                                                                       existe.

  **ID_Empreendimento**             *referência                        O empreendimento das unidades a
                                    (Cad_Empreendimento_Imobiliario,   construir, na permuta para entrega
                                    opcional)*                         futura.

  **Data_Permuta**                  *data*                             ---

  **Contraparte_Regime_Regular**    *booleano*                         Se a contraparte é contribuinte do
                                                                       regime regular; decide qual regra do
                                                                       art. 252, § 5º ou § 5º-A vale para o
                                                                       redutor.

  **Fracao_Ideal_Percentual**       *número, opcional*                 A fração ideal das unidades permutadas,
                                                                       que rateia o redutor na permuta para
                                                                       entrega de unidades a construir (art.
                                                                       252, § 5º, II).

  **Valor_Torna**                   *número, opcional*                 A torna, que é tributada; vazio se não
                                                                       houver.

  **Sentido_Torna**                 *enumeração {paga, recebe},        Se a empresa paga ou recebe a torna;
                                    opcional*                          decide o cálculo do redutor do imóvel
                                                                       recebido (art. 252, § 5º-A, II, alíneas
                                                                       a a c).

  **ID_Criterio_Redutor**           *referência (Cad_Classe_Sistema,   mantido_do_dado (§ 5º, I),
                                    domínio =                          proporcional_fracao_ideal (§ 5º, II),
                                    criterio_redutor_permuta)*         sem_redutor_nao_contribuinte (§ 5º-A,
                                                                       I), igual_ao_dado (§ 5º-A, II, a),
                                                                       dado_mais_torna (b) ou dado_menos_torna
                                                                       (c).

  **Valor_Redutor_Recebido**        *número*                           O redutor constituído para o imóvel
                                                                       recebido; vazio se ele não existe ainda
                                                                       ou se não é constituído.

  **ID_Operacao_Torna**             *referência                        A operação que tributa a torna.
                                    (Mov_Operacao_Imobiliaria,         
                                    opcional)*                         
  --------------------------------- ---------------------------------- ----------------------------------------

Cad_Empreendimento_Parceiro

Nova, em Contabilidade & Fiscal. Os parceiros de um empreendimento de
loteamento por contrato de parceria e o percentual de cada um, que
rateia o redutor de ajuste e o redutor social (art. 257, § 7º; art. 259,
§ 4º).

*Vigência: sim --- o contrato de parceria pode ser aditado.*

  -------------------------------- ----------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                     **Descrição / regra**

  **ID_Empreendimento_Parceiro**   *identificador*                     ---

  **ID_Empreendimento**            *referência                         Único por (ID_Empreendimento,
                                   (Cad_Empreendimento_Imobiliario)*   ID_Participante, Vigencia_Inicio).

  **ID_Participante**              *referência (Cad_Participante)*     ---

  **Percentual_Parceria**          *número*                            O percentual do parceiro no contrato de
                                                                       parceria.

  **Vigencia_Inicio**              *data*                              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                              Último dia em que esta versão vale
                                                                       (inclusive). Sempre preenchida:
                                                                       31/12/9999 quando o fim é indefinido
                                                                       (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*                   Por que esta versão foi criada.
  -------------------------------- ----------------------------------- ----------------------------------------

Cad_Deducao_Imobiliaria_Fator

Nova, em Contabilidade & Fiscal. Os fatores da dedução do art. 488 (a
partir de 2029) por período de aquisição do bem ou serviço. A vigência
desta tabela é o período de aquisição.

*Vigência: sim --- o fator é por período de aquisição: Vigencia_Inicio e
Vigencia_Fim são o primeiro e o último dia do período em que o bem ou
serviço foi adquirido.*

  ---------------------------- ----------------- ----------------------------------------
  **Campo**                    **Tipo lógico**   **Descrição / regra**

  **ID_Deducao_Fator**         *identificador*   ---

  **Fator**                    *número*          1 (aquisições de 2027 e 2028), 0,9
                                                 (2029), 0,8 (2030), 0,7 (2031) e 0,6
                                                 (2032) (art. 488, § 3º).

  **Data_Inicio_Utilizacao**   *data*            A data a partir da qual a dedução pode
                                                 ser usada: 1º de janeiro de 2029.

  **Fundamento_Legal**         *texto, opcional* ---

  **Vigencia_Inicio**          *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*            Último dia em que esta versão vale
                                                 (inclusive). Sempre preenchida:
                                                 31/12/9999 quando o fim é indefinido
                                                 (versão vigente).

  **Motivo_Vigencia**          *texto, opcional* Por que esta versão foi criada.
  ---------------------------- ----------------- ----------------------------------------

Mov_Empreendimento_Deducao

Nova, em Contabilidade & Fiscal. A dedução do art. 488 gerada por uma
aquisição do empreendimento (bem ou serviço adquirido entre 2027 e 2032,
com incidência de ICMS ou ISS, contabilizado como custo direto e com
documento fiscal idôneo), ou por um custo indireto alocado (art. 488, §
2º).

*Vigência: não --- registra um evento; uma correção gera uma nova
linha.*

  --------------------------------- ------------------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                             **Descrição / regra**

  **ID_Empreendimento_Deducao**     *identificador*                             ---

  **ID_Empreendimento**             *referência                                 ---
                                    (Cad_Empreendimento_Imobiliario)*           

  **ID_Nota_Fiscal_Entrada_Item**   *referência (Mov_Nota_Fiscal_Entrada_Item,  O item da nota de entrada, no custo
                                    opcional)*                                  direto. Exatamente um entre este e
                                                                                ID_Alocacao_Custo_Indireto é preenchido.

  **ID_Alocacao_Custo_Indireto**    *referência                                 O rateio de custo indireto sujeito a
                                    (Mov_Alocacao_Custo_Indireto_Imobiliario,   ICMS ou ISS.
                                    opcional)*                                  

  **Data_Aquisicao**                *data*                                      Decide o fator.

  **Tributo_Incidente**             *enumeração {icms, iss}*                    O imposto sobre o qual a aquisição
                                                                                incidiu (art. 488, § 1º, I).

  **Valor_Base_Documento**          *número*                                    A base de cálculo do IBS e da CBS
                                                                                registrada no documento fiscal (art.
                                                                                488, § 3º).

  **ID_Deducao_Fator**              *referência                                 O fator do período de aquisição.
                                    (Cad_Deducao_Imobiliaria_Fator)*            

  **Fator_Aplicado**                *número*                                    Cópia do fator na época.

  **Valor_Dedutivel**               *número*                                    A base do documento multiplicada pelo
                                                                                fator.
  --------------------------------- ------------------------------------------- ----------------------------------------

Mov_Empreendimento_Deducao_Uso

Nova, em Contabilidade & Fiscal. O uso da dedução do art. 488 na base do
IBS de um pagamento, ou o ajuste da base de períodos anteriores ou
seguintes do mesmo empreendimento, quando a dedução excede a base do
período (art. 488, § 6º).

*Vigência: não --- registra um evento.*

  ------------------------------- -------------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Deducao_Uso**              *identificador*                        ---

  **ID_Empreendimento_Deducao**   *referência                            ---
                                  (Mov_Empreendimento_Deducao)*          

  **ID_Operacao_Pagamento**       *referência                            O pagamento cuja base foi reduzida.
                                  (Mov_Operacao_Imobiliaria_Pagamento,   
                                  opcional)*                             

  **Competencia_Ajustada**        *competência, opcional*                O período anterior ou seguinte ajustado,
                                                                         quando a dedução excedeu a base do
                                                                         período de origem.

  **Valor_Utilizado**             *número*                               O saldo da dedução é o valor dedutível
                                                                         menos a soma dos usos.
  ------------------------------- -------------------------------------- ----------------------------------------

Ligações com o resto do desenho, fora das entidades acima: o item do
pedido de compra e o item das notas de entrada e de saída ganham o
empreendimento, para a apuração por empreendimento e para negar o
crédito onde a regra o veda; Mov_Credito_Fiscal ganha o empreendimento,
para separar o crédito que o empreendimento gerou;
Mov_Apuracao_Tributo_Item ganha o valor pagamento_imobiliario em
Origem_Tipo, apontando o item de origem para
Mov_Operacao_Imobiliaria_Pagamento; e Cad_Aliquota ganha o indicador de
alíquota de referência (seção 4.2).

Mov_Pedido_Item, Mov_Nota_Fiscal_Entrada_Item,
Mov_Nota_Fiscal_Saida_Item, Mov_Credito_Fiscal --- campos novos

Ligação com o empreendimento.

*Vigência: não --- segue a tabela de origem.*

  ----------------------- ---------------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**                    **Descrição / regra**

  **ID_Empreendimento**   *referência                        O empreendimento a que a compra, a venda
                          (Cad_Empreendimento_Imobiliario,   ou o crédito pertence. Vazio na maior
                          opcional)*                         parte das empresas, que não têm
                                                             empreendimento.
  ----------------------- ---------------------------------- ----------------------------------------

Mov_Apuracao_Tributo_Item --- Origem_Tipo

Novo valor na enumeração existente.

*Vigência: não --- segue a tabela de origem.*

  ----------------- -------------------------- ----------------------------------------
  **Campo**         **Tipo lógico**            **Descrição / regra**

  **Origem_Tipo**   *enumeração                pagamento_imobiliario: a linha nasce de
                    {nota_fiscal_entrada,      um pagamento de
                    nota_fiscal_saida,         Mov_Operacao_Imobiliaria_Pagamento, e
                    evento_conta_financeira,   ID_Item_Origem aponta para ele.
                    pagamento_imobiliario}*    
  ----------------- -------------------------- ----------------------------------------

Domínios novos de Cad_Classe_Sistema desta seção:
tipo_regime_imobiliario, tipo_imovel, tipo_valor_inicial_redutor,
tipo_componente_redutor, tipo_redutor_social, tipo_operacao_imobiliaria
e criterio_redutor_permuta. O domínio tipo_ret, previsto na versão
anterior desta seção, é substituído por tipo_regime_imobiliario. Não
modelei os limites de pessoa física do art. 251 (R\$ 240 mil de locação
e mais de três imóveis), porque a empresa da Mlegate e as incorporadoras
são pessoas jurídicas; se o sistema for vendido a quem tenha esse
controle, entram como parâmetro.

7\. ECD e ECF (V-27, V-28)

7.1. ECD --- natureza da conta e signatários (V-27)

Cad_Conta_Contabil.Natureza ganha compensacao e outras, e o mapeamento
para o COD_NAT do registro I050 passa a ser explícito:

  ------------------------ ------------------------------------- -----------------
  **Natureza no            **COD_NAT (I050)**                    **Significado**
  dicionário**                                                   

  **ativo**                01                                    *Ativo*

  **passivo**              02                                    *Passivo*

  **patrimonio_liquido**   03                                    *Patrimônio
                                                                 líquido*

  **resultado**            04                                    *Contas de
                                                                 resultado*

  **compensacao (novo)**   05                                    *Contas de
                                                                 compensação*

  **outras (novo)**        09                                    *Outras*
  ------------------------ ------------------------------------- -----------------

Cad_Empresa_Responsavel --- campos novos

Registro J930 da ECD (signatários). Tipo_Papel ganha
auditor_independente, obrigatório na ECD de sociedade de grande porte.

*Vigência: sim --- mesma vigência de Cad_Empresa_Responsavel.*

  --------------------------------- ------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**           **Descrição / regra**

  **ID_Qualificacao_Assinante**     *referência               Ex.: 203 diretor, 205 administrador, 309
                                    (Cad_Classe_Sistema,      procurador, 900 contador, 920 auditor
                                    domínio =                 independente.
                                    qualificacao_assinante,   
                                    opcional)*                

  **ID_Estado_Crc**                 *referência (Cad_Estado,  UF do CRC --- só para contador.
                                    opcional)*                

  **Numero_Sequencial_Crc**         *código (até 12),         Número sequencial da certidão de
                                    opcional*                 regularidade profissional.

  **Data_Validade_Crc**             *data, opcional*          Validade da certidão.

  **Indicador_Responsavel_Legal**   *booleano*                ---
  --------------------------------- ------------------------- ----------------------------------------

7.2. ECF --- quadro societário (V-28)

Cad_Empresa_Socio --- campos novos

Registro Y600 da ECF.

*Vigência: sim --- mesma vigência de Cad_Empresa_Socio.*

  ----------------------------------------- ---------------------- ----------------------------------------
  **Campo**                                 **Tipo lógico**        **Descrição / regra**

  **ID_Qualificacao_Socio**                 *referência            Tabela de qualificação do QSA da
                                            (Cad_Classe_Sistema,   Receita.
                                            domínio =              
                                            qualificacao_socio,    
                                            opcional)*             

  **Percentual_Capital_Votante**            *número, opcional*     Separado do percentual do capital total
                                                                   (Percentual_Participacao, que já
                                                                   existe).

  **ID_Participante_Representante_Legal**   *referência            Sócio estrangeiro ou menor.
                                            (Cad_Participante,     
                                            opcional)*             

  **ID_Qualificacao_Representante**         *referência            Qualificação do representante.
                                            (Cad_Classe_Sistema,   
                                            domínio =              
                                            qualificacao_socio,    
                                            opcional)*             
  ----------------------------------------- ---------------------- ----------------------------------------

Os valores pagos a cada sócio no ano (pró-labore, lucros e dividendos,
juros sobre capital próprio e IR retido) não são gravados: são derivados
da folha, da distribuição de lucros (Bloco 3) e de Mov_Titulo_Retencao.

8\. EFD-Reinf (V-29)

Desde 2023, com a extinção da DIRF, a natureza do rendimento é
obrigatória nos eventos R-4010 e R-4020. A retenção hoje guarda tipo e
valor, mas não a base, a alíquota, o código de receita do DARF nem a
data do fato gerador.

Mov_Titulo_Retencao --- campos novos

Campos exigidos pela EFD-Reinf.

*Vigência: não.*

  ---------------------------- --------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**             **Descrição / regra**

  **ID_Natureza_Rendimento**   *referência                 Obrigatória nas retenções dos eventos
                               (Cad_Natureza_Rendimento,   R-4010 e R-4020.
                               opcional)*                  

  **Base_Calculo**             *número, opcional*          ---

  **Aliquota_Aplicada**        *número, opcional*          ---

  **Codigo_Receita**           *código (4), opcional*      Código de receita do DARF; validado
                                                           contra o que a natureza admite.

  **Data_Fato_Gerador**        *data*                      ---

  **ID_Tipo_Servico_Inss**     *referência                 Tabela 06 da Reinf --- cessão de mão de
                               (Cad_Classe_Sistema,        obra e empreitada (R-2010).
                               domínio =                   
                               tipo_servico_reinf,         
                               opcional)*                  

  **Cno**                      *código (12), opcional*     Cadastro Nacional de Obras, quando o
                                                           serviço é de obra.
  ---------------------------- --------------------------- ----------------------------------------

Cad_Natureza_Rendimento

Nova. Tabela 01 da EFD-Reinf.

*Vigência: sim.*

  ----------------------------------- ------------------------ ----------------------------------------
  **Campo**                           **Tipo lógico**          **Descrição / regra**

  **ID_Natureza_Rendimento**          *identificador*          ---

  **ID_Natureza_Rendimento_Versao**   *identificador da        Chave primária da versão --- mestre
                                      versão*                  referenciado.

  **Codigo**                          *código (5) ---          ---
                                      identidade*              

  **Descricao**                       *texto*                  ---

  **Evento_Reinf**                    *enumeração              ---
                                      {r4010_pessoa_fisica,    
                                      r4020_pessoa_juridica,   
                                      ambos}*                  

  **Vigencia_Inicio**                 *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                    *data*                   Último dia em que esta versão vale
                                                               (inclusive). Sempre preenchida:
                                                               31/12/9999 quando o fim é indefinido
                                                               (versão vigente).

  **Motivo_Vigencia**                 *texto, opcional*        Por que esta versão foi criada.
  ----------------------------------- ------------------------ ----------------------------------------

Cad_Natureza_Rendimento_Codigo_Receita

Nova. Os códigos de receita do DARF associados a cada natureza.

*Vigência: sim.*

  -------------------------------- ---------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**              **Descrição / regra**

  **ID_Natureza_Codigo_Receita**   *identificador*              ---

  **ID_Natureza_Rendimento**       *referência                  ---
                                   (Cad_Natureza_Rendimento)*   

  **Codigo_Receita**               *código (4)*                 ---

  **Aliquota_Padrao**              *número, opcional*           Sugestão de alíquota.

  **Vigencia_Inicio**              *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                       Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*            Por que esta versão foi criada.
  -------------------------------- ---------------------------- ----------------------------------------

9\. Rastro das Decisões e Sugestão de Tratamento (Requisito de Alberto)

9.1. O que existe hoje e o que falta

O Motor de Regras (Fase 0) tem regras, critérios, resultados e
Mov_Motor_Regra_Aplicacao_Log, que registra qual regra foi aplicada e o
resultado. O \"aprender com o tempo\" --- no CFOP de entrada de Compras
e no de saída de CRM & Vendas --- está descrito só como comportamento
(\"não é um campo novo de dados\"): não há onde gravar o rastro. O log
registra apenas quando uma regra bateu; não guarda o que foi sugerido, o
que o usuário fez, o contexto da operação nem o perfil da empresa
naquele dia.

9.2. Como o sistema sugere

-   Ordem: (1) a regra vigente, com a mais específica vencendo; (2) o
    precedente da própria filial, com o mesmo contexto e o mesmo
    perfil; (3) o padrão do cadastro do produto; (4) sem sugestão.

-   Sempre mostra a origem e o motivo, e nunca grava sozinho: o usuário
    aceita ou corrige.

-   O perfil da empresa (seção 4) entra na decisão como contexto:
    regime, incidência de PIS/COFINS, excesso de sublimite, regimes de
    ICMS. A habilitação em regime especial (REIDI, REPES) não vem do
    perfil: vem da linha de destinação da operação, como parte do
    contexto. Assim, o precedente de uma operação sob um perfil não vale
    para outro perfil. Não há chave estrangeira do Motor (Fase 0) para
    as tabelas de perfil (Contabilidade & Fiscal), o que inverteria a
    dependência entre os documentos.

9.3. A trilha

Mov_Decisao_Motor

Nova, na Fase 0. Uma linha por tratamento decidido --- CFOP, CST,
cClassTrib, natureza da receita, cBenef, tipo de crédito, natureza do
rendimento, conta contábil e os demais. Imutável: corrigir depois de
gravado gera uma nova decisão ligada à anterior.

*Vigência: não --- registro histórico imutável. Índice principal:
(ID_Filial, ID_Tipo_Tratamento, Data_Fato).*

  ---------------------------- -------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**            **Descrição / regra**

  **ID_Decisao**               *identificador*            ---

  **ID_Decisao_Anterior**      *referência                A decisão que esta corrige.
                               (Mov_Decisao_Motor,        
                               opcional)*                 

  **ID_Filial**                *referência (Cad_Filial)*  ---

  **ID_Tipo_Transacao**        *referência                Ex.: item de nota de entrada, item de
                               (Cad_Classe_Sistema,       nota de saída, lançamento, retenção.
                               domínio =                  
                               tipo_transacao_motor)*     

  **ID_Transacao**             *referência genérica*      ---

  **Data_Fato**                *data*                     A data do fato --- decide o perfil e a
                                                          regra vigentes.

  **ID_Area_Negocio**          *referência                Mesmo domínio de Cad_Motor_Regra.
                               (Cad_Classe_Sistema,       
                               domínio =                  
                               area_negocio_regra)*       

  **ID_Tipo_Tratamento**       *referência                O que foi decidido: cfop, cst_icms,
                               (Cad_Classe_Sistema,       cst_ipi, cst_pis_cofins, cst_ibs_cbs,
                               domínio =                  cclasstrib, natureza_receita, cbenef,
                               tipo_tratamento_motor)*    tipo_credito, natureza_rendimento,
                                                          conta_contabil, destinacao e demais.

  **Codigo_Sugerido**          *código (até 30),          Vazio quando não havia sugestão.
                               opcional*                  

  **Origem_Sugestao**          *enumeração {regra,        ---
                               precedente,                
                               cadastro_produto,          
                               nenhuma}*                  

  **ID_Regra**                 *referência                Quando Origem_Sugestao = regra.
                               (Cad_Motor_Regra,          
                               opcional)*                 

  **Quantidade_Precedentes**   *número, opcional*         Quantos precedentes sustentaram a
                                                          sugestão, quando Origem_Sugestao =
                                                          precedente.

  **Codigo_Decidido**          *código (até 30)*          ---

  **Acao_Usuario**             *enumeração {aceitou,      ---
                               corrigiu, sem_sugestao}*   

  **ID_Motivo_Correcao**       *referência                Só quando Acao_Usuario = corrigiu.
                               (Cad_Classe_Sistema,       Valores iniciais: erro_anterior (o
                               domínio =                  passado estava errado), mudanca_politica
                               motivo_correcao_decisao,   (a política mudou daqui pra frente),
                               opcional)*                 mudanca_legislacao, excecao_operacao,
                                                          outro. Só o que não é erro alimenta o
                                                          aprendizado.

  **Justificativa**            *texto, opcional*          Obrigatória ou não, por parâmetro do
                                                          tratamento.

  **ID_Usuario**               *referência (Cad_Usuario)* ---

  **Data_Hora_Decisao**        *data/hora*                ---
  ---------------------------- -------------------------- ----------------------------------------

Mov_Decisao_Motor_Contexto

Nova, na Fase 0. Uma linha por característica da operação no momento da
decisão: UF de origem e de destino (a de destino é a do local da
operação), município do local, NCM, CFOP, indicador da IE do
destinatário, consumidor final, finalidade, origem da mercadoria --- e
os parâmetros do perfil fiscal vigentes. Usa o mesmo vocabulário dos
critérios das regras, então uma regra nova nasce direto do padrão.

*Vigência: não --- histórico imutável.*

  ----------------------- ----------------------- ---------------------------------------------
  **Campo**               **Tipo lógico**         **Descrição / regra**

  **ID_Decisao**          *referência             ---
                          (Mov_Decisao_Motor) --- 
                          chave primária          
                          (composta)*             

  **ID_Campo_Criterio**   *referência             O mesmo domínio de
                          (Cad_Classe_Sistema,    Cad_Motor_Regra_Criterio.ID_Campo_Criterio.
                          domínio =               
                          campo_criterio_regra)   
                          --- chave primária      
                          (composta)*             

  **Valor**               *código (até 30)*       ---
  ----------------------- ----------------------- ---------------------------------------------

Mov_Decisao_Motor_Precedente

Nova, na Fase 0. O agregado guardado, para a sugestão não varrer a
trilha: quantas vezes cada tratamento foi decidido em cada contexto.
Atualizado a cada decisão e recalculável a partir da trilha, pelo
critério de otimização das consultas.

*Vigência: não --- agregado recalculável.*

  ------------------------- ------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**           **Descrição / regra**

  **ID_Precedente**         *identificador*           Único por (ID_Filial,
                                                      ID_Tipo_Tratamento, Chave_Contexto,
                                                      Codigo_Decidido).

  **ID_Filial**             *referência (Cad_Filial)* ---

  **ID_Area_Negocio**       *referência               ---
                            (Cad_Classe_Sistema,      
                            domínio =                 
                            area_negocio_regra)*      

  **ID_Tipo_Tratamento**    *referência               ---
                            (Cad_Classe_Sistema,      
                            domínio =                 
                            tipo_tratamento_motor)*   

  **Chave_Contexto**        *código (64)*             Chave técnica derivada: resumo (SHA-256)
                                                      das linhas de contexto em ordem fixa. É
                                                      o único campo do dicionário que resume
                                                      vários valores, e existe só para o
                                                      índice --- a fonte de verdade é
                                                      Mov_Decisao_Motor_Contexto.

  **Codigo_Decidido**       *código (até 30)*         ---

  **Quantidade_Decisoes**   *número*                  Só decisões que não foram correção de
                                                      erro.

  **Data_Ultima_Decisao**   *data*                    ---
  ------------------------- ------------------------- ----------------------------------------

9.4. Aprendizado com aprovação

Quando o mesmo tratamento se repete no mesmo contexto, o sistema propõe
uma regra. A proposta nunca vira regra sozinha: uma pessoa com a
permissão de aprovar sugestões de regra a aprova ou rejeita, e a
aprovação gera a regra no Motor. O mínimo de decisões e o percentual de
concordância são parâmetros, por área e por tipo de tratamento.

Mov_Motor_Regra_Sugestao

Nova, na Fase 0. Uma regra proposta a partir da trilha.

*Vigência: não --- registra um evento.*

  ------------------------------------- ------------------------- ----------------------------------------
  **Campo**                             **Tipo lógico**           **Descrição / regra**

  **ID_Sugestao**                       *identificador*           ---

  **ID_Area_Negocio**                   *referência               ---
                                        (Cad_Classe_Sistema,      
                                        domínio =                 
                                        area_negocio_regra)*      

  **ID_Tipo_Tratamento**                *referência               ---
                                        (Cad_Classe_Sistema,      
                                        domínio =                 
                                        tipo_tratamento_motor)*   

  **Codigo_Proposto**                   *código (até 30)*         ---

  **Quantidade_Decisoes_Base**          *número*                  Quantas decisões sustentam.

  **Quantidade_Decisoes_Divergentes**   *número*                  Quantas, no mesmo contexto, decidiram
                                                                  outro tratamento.

  **Data_Inicio_Base**                  *data*                    Janela analisada.

  **Data_Fim_Base**                     *data*                    ---

  **Status**                            *enumeração {pendente,    ---
                                        aprovada, rejeitada}*     

  **ID_Usuario_Decisor**                *referência (Cad_Usuario, ---
                                        opcional)*                

  **Data_Hora_Decisao**                 *data/hora, opcional*     ---

  **Motivo_Rejeicao**                   *texto, opcional*         ---

  **ID_Regra_Gerada**                   *referência               Preenchida quando aprovada.
                                        (Cad_Motor_Regra,         
                                        opcional)*                

  **Data_Hora_Geracao**                 *data/hora*               ---
  ------------------------------------- ------------------------- ----------------------------------------

Mov_Motor_Regra_Sugestao_Criterio

Nova, na Fase 0. Os critérios da regra proposta.

*Vigência: não.*

  ----------------------- ---------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**              **Descrição / regra**

  **ID_Sugestao**         *referência                  ---
                          (Mov_Motor_Regra_Sugestao)   
                          --- chave primária           
                          (composta)*                  

  **ID_Campo_Criterio**   *referência                  ---
                          (Cad_Classe_Sistema, domínio 
                          = campo_criterio_regra) ---  
                          chave primária (composta)*   

  **Valor**               *código (até 30)*            ---
  ----------------------- ---------------------------- ----------------------------------------

Cad_Motor_Aprendizado_Parametro

Nova, na Fase 0. Quando o sistema deve propor uma regra.

*Vigência: sim.*

  ------------------------------------ ------------------------ ----------------------------------------
  **Campo**                            **Tipo lógico**          **Descrição / regra**

  **ID_Parametro_Aprendizado**         *identificador*          ---

  **ID_Area_Negocio**                  *referência              ---
                                       (Cad_Classe_Sistema,     
                                       domínio =                
                                       area_negocio_regra)*     

  **ID_Tipo_Tratamento**               *referência              Vazio = vale para toda a área.
                                       (Cad_Classe_Sistema,     
                                       domínio =                
                                       tipo_tratamento_motor,   
                                       opcional)*               

  **Minimo_Decisoes**                  *número*                 ---

  **Percentual_Minimo_Concordancia**   *número*                 ---

  **Meses_Janela**                     *número*                 ---

  **Vigencia_Inicio**                  *data*                   Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                   Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*        Por que esta versão foi criada.
  ------------------------------------ ------------------------ ----------------------------------------

9.5. Ajustes no Motor existente

-   Cad_Motor_Regra_Criterio.Campo, hoje uma lista fixa, passa a
    ID_Campo_Criterio: domínio aberto (campo_criterio_regra), com os
    valores atuais e os novos campos fiscais --- UF de origem e de
    destino (a de destino é a do local da operação, e não a do cadastro
    do comprador), município do local da operação e regra do local
    aplicada, regime do emitente e do destinatário, tipo de operação,
    consumidor final, origem da mercadoria, CEST, incidência de
    PIS/COFINS, excesso de sublimite, regime de apuração do ICMS, UF do
    estabelecimento, destinação e habilitação em regime especial (REIDI,
    REPES).

-   Mov_Motor_Regra_Aplicacao_Log continua e ganha ID_Decisao
    (referência, Mov_Decisao_Motor, opcional). Transacao_Tipo, hoje
    texto livre, passa a ID_Tipo_Transacao (domínio
    tipo_transacao_motor).

-   Retenção: a trilha e os precedentes ficam pelo menos 5 anos, pelo
    prazo de decadência, e nunca são apagados; partição por ano é
    permitida.

10\. Cargas e Manutenção das Tabelas Oficiais

Confirmado por Alberto: as tabelas oficiais (NCM, CEST, natureza da
receita, cBenef, cTribNac, natureza do rendimento, CST, cClassTrib,
CFOP, tabela dinâmica do LALUR e as demais) têm carga inicial, o usuário
pode fazer a manutenção, e o sistema pode buscar automaticamente na base
do órgão para atualizar. A revisão 42 criou uma carga só para a
classificação de mercadorias (Mov_Classificacao_Mercadoria_Carga); como
o mesmo mecanismo serve a todas as tabelas, ela é generalizada aqui e
passa a ser substituída por Mov_Carga_Tabela_Oficial.
Cad_Classificacao_Mercadoria_Sucessao.ID_Carga passa a apontar para ela.

-   A busca automática segue a arquitetura de plugin do sistema: a fonte
    de cada tabela é um plugin, e pode mudar sem mudar a estrutura.

-   A atualização automática nunca sobrescreve em silêncio uma edição do
    usuário: quando o registro oficial diverge do que o usuário editou,
    a carga fica com pendência e o usuário decide.

-   Toda edição feita pelo usuário numa tabela oficial é uma nova versão
    do registro, com Motivo_Vigencia, e é registrada como carga do tipo
    edição manual.

Cad_Tabela_Oficial

Nova, na Fase 0. O catálogo das tabelas oficiais mantidas por carga, com
a forma de atualização de cada uma.

*Vigência: não --- configuração.*

  ----------------------- ----------------- ----------------------------------------
  **Campo**               **Tipo lógico**   **Descrição / regra**

  **ID_Tabela_Oficial**   *identificador*   ---

  **Codigo**              *código (até 40)  Ex.: ncm, cest,
                          --- identidade*   natureza_receita_pis_cofins,
                                            cbenef_icms, ctribnac,
                                            natureza_rendimento_reinf, cst,
                                            cclasstrib, cfop, lalur_tabela_dinamica.

  **Nome**                *texto*           ---

  **Orgao_Responsavel**   *texto*           Ex.: Receita Federal, Confaz, Comitê
                                            Gestor, Sefaz da UF.

  **Forma_Atualizacao**   *enumeração       ---
                          {automatica,      
                          manual, ambas}*   

  **Periodicidade**       *enumeração       Com que frequência a busca automática
                          {diaria, semanal, consulta a fonte.
                          mensal, anual,    
                          por_ato}*         

  **Fonte_Oficial**       *texto, opcional* Onde a tabela é publicada.

  **Ativa**               *booleano*        ---
  ----------------------- ----------------- ----------------------------------------

Mov_Carga_Tabela_Oficial

Nova, na Fase 0 --- substitui Mov_Classificacao_Mercadoria_Carga
(revisão 42). Cada carga de uma tabela oficial, automática ou manual.

*Vigência: não --- registra um evento.*

  ------------------------------ ------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                 **Descrição / regra**

  **ID_Carga**                   *identificador*                 ---

  **ID_Tabela_Oficial**          *referência                     ---
                                 (Cad_Tabela_Oficial)*           

  **ID_Nomenclatura**            *referência                     Só nas cargas da classificação de
                                 (Cad_Nomenclatura_Mercadoria,   mercadorias.
                                 opcional)*                      

  **Origem_Carga**               *enumeração {automatica,        ---
                                 arquivo_manual, edicao_manual}* 

  **Data_Hora_Carga**            *data/hora*                     ---

  **ID_Usuario**                 *referência (Cad_Usuario)*      Na carga automática, o usuário de
                                                                 serviço do plugin.

  **Ato_Legal**                  *texto, opcional*               O ato do cabeçalho da tabela oficial.

  **Data_Atualizacao_Oficial**   *data, opcional*                A data da última atualização informada
                                                                 pela fonte.

  **ID_Documento**               *referência (Cad_Documento,     O arquivo baixado, guardado no GED.
                                 opcional)*                      

  **Quantidade_Incluidos**       *número*                        ---

  **Quantidade_Alterados**       *número*                        ---

  **Quantidade_Encerrados**      *número*                        ---

  **Status**                     *enumeração {processada,        com_pendencia: há desmembramento ou
                                 com_pendencia, rejeitada}*      divergência de edição do usuário à
                                                                 espera de decisão.
  ------------------------------ ------------------------------- ----------------------------------------

11\. Documentos Afetados

  -------------------------- ------------------------------------------ -------------
  **Documento**              **O que muda**                             **Efeito**

  **Fase 0 --- Dicionário de Cad_Produto_Servico_Dados_Produto e        *Revisão 43*
  Dados**                    \_Dados_Servico;                           
                             Cad_Produto_Servico_Conversao_Unidade;     
                             Cad_Cest e Cad_Cest_Classificacao;         
                             cTribNac (a correlação com NBS e           
                             cClassTrib fica em Contabilidade & Fiscal, 
                             porque a Fase 0 não aponta para a Fase 2); 
                             Cad_Habilitacao_Regime_Especial            
                             (Cad_Destinacao não muda);                 
                             Cad_Local_Operacao e campos de estado e    
                             município em Cad_Aliquota;                 
                             Cad_Tabela_Oficial e                       
                             Mov_Carga_Tabela_Oficial (em lugar de      
                             Mov_Classificacao_Mercadoria_Carga); Motor 
                             de Regras: trilha, contexto, precedente,   
                             sugestão, parâmetro e ajustes; domínios    
                             novos                                      

  **Compras**                Cabeçalho e item da nota de entrada (seção *Nova
                             3); local da operação no item do pedido e  revisão*
                             da nota (seção 3.1); habilitação nas       
                             linhas de destinação do pedido e da nota   
                             sem pedido (seção 4.1); empreendimento no  
                             item do pedido e da nota (seção 6.3)       

  **CRM & Vendas**           Cabeçalho e item da nota de saída (seção   *Nova
                             3); habilitação no item do pedido de venda revisão*
                             e da nota de saída (seção 4.1); local da   
                             operação no item do pedido e da nota       
                             (seção 3.1); empreendimento no item da     
                             nota de saída (seção 6.3)                  

  **Contabilidade & Fiscal** Perfil fiscal (5 tabelas: empresa, empresa *Nova
                             por UF, estabelecimento, regimes de ICMS e revisão*
                             benefícios); Cad_Cst; DIFAL e FCP; códigos 
                             complementares; cBenef; EFD-Contribuições; 
                             IRPJ/CSLL; regimes especiais e regime      
                             geral de bens imóveis (seções 6.1 a 6.3:   
                             Cad_Empreendimento_Imobiliario,            
                             Cad_Regra_Imobiliaria e \_Composicao,      
                             Mov_Apuracao_Imobiliaria e \_Item,         
                             Cad_Locacao_Opcao e \_Imovel,              
                             Mov_Alocacao_Custo_Indireto_Imobiliario,   
                             Cad_Imovel e \_Sucessao,                   
                             Cad_Imovel_Redutor_Ajuste,                 
                             Mov_Imovel_Redutor_Componente,             
                             Cad_Redutor_Social_Imobiliario,            
                             Cad_Regime_Geral_Imobiliario,              
                             Mov_Operacao_Imobiliaria e \_Pagamento,    
                             Mov_Permuta_Imovel,                        
                             Cad_Empreendimento_Parceiro,               
                             Cad_Deducao_Imobiliaria_Fator,             
                             Mov_Empreendimento_Deducao e \_Uso, e      
                             campos novos de empreendimento e de        
                             Origem_Tipo em Mov_Apuracao_Tributo_Item e 
                             Mov_Credito_Fiscal), acréscimo da LC 224   
                             com a proporção do limite por              
                             periodicidade                              
                             (Cad_Presuncao_Acrescimo_Periodo) e LALUR; 
                             natureza do rendimento;                    
                             Mov_Titulo_Retencao                        

  **Fase 0 ---               ECD e ECF (seção 7)                        *Revisão 43*
  Cad_Conta_Contabil,                                                   
  Cad_Empresa_Responsavel,                                              
  Cad_Empresa_Socio**                                                   

  **Demais módulos**         ---                                        *Sem
                                                                        alteração*

  **Modelo                   Novas entidades e campos                   *Regerado*
  entidade-relacional (14                                               
  documentos)**                                                         
  -------------------------- ------------------------------------------ -------------

12\. Pontos em Aberto Depois da Consolidação

-   Proporção do limite de R\$ 5 milhões: os valores iniciais foram
    aprovados por Alberto, divididos por meses. Não conferi essa divisão
    no texto da LC 224; como a proporção é dado cadastrado, uma correção
    depois não muda o dicionário. Continua havendo liminar suspendendo a
    cobrança em alguns casos.

-   REIDI e REPES, textos legais: li a Lei 11.488/2007 (arts. 1º a 5º),
    o Decreto 6.144/2007, a Lei 11.196/2005, o Decreto 5.712/2006 e a
    Lei 15.504/2026, todos no Planalto. A Lei 15.504 confirma os 50% do
    REPES, e assim a divergência com o decreto antigo fica resolvida. O
    REDATA, criado pela mesma lei, ficou fora do desenho, porque Alberto
    decidiu que, como os benefícios expiram em 31/12/2026, pode ser
    desconsiderado.

-   RET da incorporação imobiliária e regimes de imóveis: Alberto
    confirmou que as seções 6.1 a 6.3 ficam no Bloco 2. Li o texto da
    Instrução Normativa RFB 2.179/2024 e o da LC 214/2025 com as
    alterações da LC 227/2026, que ele colou (arts. 251 a 270, 485 a
    488, 510, 542 e 544). O art. 544, III, confirma que os arts. 509 a
    515 e 542 valem desde 1º de janeiro de 2027. A carga inicial dos
    percentuais e dos códigos de DARF confere com o texto vigente. Não
    modelei as hipóteses de exclusão da opção e os requisitos do art. 38
    da instrução normativa além da data de fim do regime.

-   Divisão do 1,92% e do 0,47% entre IRPJ e CSLL: o art. 510 unifica os
    dois percentuais na redação da Lei 10.931, art. 8º, e eu não li a
    divisão entre eles. A composição guarda uma linha para cada tributo,
    então a carga inicial é dado, e não estrutura; falta confirmar a
    divisão e o momento em que ela passa a valer.

-   Primeira competência com a nova composição: minha leitura é que a
    receita de janeiro de 2027, paga em fevereiro de 2027, é a primeira
    com IBS e CBS no lugar de PIS e COFINS. Não encontrei no texto uma
    regra de transição por competência. O tratamento em 2026 da opção do
    art. 485 (alíquotas de teste, art. 348, § 1º) e o art. 408, § 2º,
    também ficam para confirmar; como a composição tem vigência própria,
    o que for definido entra como linha nova.

-   Opção do art. 485 e do art. 486: o texto não diz como a opção é
    feita (forma, prazo, se é irretratável) e o desenho assume que segue
    a opção pelo RET (irretratável), com a data em Data_Opcao_Ibs_Cbs. O
    veículo do pagamento da parcela de IBS e CBS (não é DARF) também
    depende do regulamento e do Comitê Gestor; até lá,
    Codigo_Receita_Darf fica vazio nessa parcela.

-   Tamanhos e leiautes: o código da obra e o CIB (Codigo_Obra_Cadastro
    e Codigo_Cib estão com 30 posições, provisório), e o grupo de local
    na NF-e e na NFS-e, dependem dos leiautes oficiais.

-   Regime geral de imóveis, pontos que a lei deixa ao regulamento: o
    que são imóveis distintos (art. 251, § 6º), o conceito de imóvel
    novo (art. 259, § 1º, III), a forma de uso do redutor de ajuste
    (art. 257, § 8º) e o valor de referência do imóvel (art. 256). Não
    modelei os limites de pessoa física do art. 251, e a multa em UPF só
    entra se o sistema calcular penalidades. O Simples Nacional não foi
    tratado nesta seção.

-   Local da operação, leiautes: o código da obra e o CIB são
    obrigatórios quando o local é obra, e falta só conferir nos leiautes
    oficiais da NFS-e e da NF-e o tamanho de cada campo e o grupo do
    local de entrega. O texto da LC 214/2025 que Alberto colou traz os
    incisos IV e VI a IX do art. 11 (transporte, telefonia, exploração
    de vias e outros) e o parágrafo sobre imóvel em mais de um
    município, que ainda não conferi contra o critério do local; o
    critério é domínio aberto, então o que faltar entra sem mudar a
    estrutura.

## Documento 19: Histórico de decisões — Validação Geral, Bloco 2 (fiscal)

*Origem: documento 19 (`19-Historico-Decisoes-Validacao-Bloco2`).*

Consolidado em 29/09/2026, depois do comando "consolidar" de Alberto. Revisões: Fase 0 → 43 (44 depois dos ajustes de 30/09/2026); Compras → 17; CRM & Vendas → 12; Contabilidade & Fiscal → 15 (16 depois dos ajustes de 30/09/2026). Os demais módulos não mudaram. O desenho completo, com o texto das leis lidas, está em `documentos/18-Validacao-Bloco2-Desenho.md`.

#### Requisito que orientou o bloco

No módulo fiscal o sistema deixa rastro do que foi decidido em cada operação, para poder sugerir tratamentos fiscais com base nos parâmetros da empresa. O rastro vive no Motor de Regras (Fase 0) e vale para todas as áreas. Uma regra aprendida só entra em vigor com a aprovação de uma pessoa autorizada.

#### Decisões de Alberto, na ordem em que aconteceram

- Parâmetros fiscais ficam na pessoa jurídica (CNPJ raiz); PIS/COFINS, e no futuro IBS e CBS, admitem diferença por estado; IRPJ e CSLL são pelo CNPJ raiz; ICMS, IPI e excesso de sublimite são do estabelecimento.
- Acréscimo da LC 224/2025 só sobre o que excede R$ 5 milhões, e o limite pode ser revisto ano a ano (linha com vigência). A proporção do limite por periodicidade é cadastro (Cad_Presuncao_Acrescimo_Periodo): mensal 1/12, bimestral 2/12, trimestral 25%, semestral 50%, anual 100%.
- REIDI e REPES seguem a destinação do produto ou serviço, decidida na linha do pedido, e não o participante. O usuário escolhe a habilitação na linha, entre as vigentes do comprador. Nas vendas, o cliente informa a habilitação. O REDATA ficou fora (benefícios expiram em 31/12/2026).
- Código de Tributação Nacional (cTribNac) com 12 caracteres previstos.
- Local da operação para IBS e CBS: o pedido pergunta, por linha, se o local é o do contratante; se não for, exige o local de destino. Se o local é uma obra, o código da obra e o CIB são obrigatórios. O contratante da compra é o CNPJ do pedido (matriz ou filial). Cad_Aliquota ganhou estado e município.
- Cargas das tabelas oficiais: carga inicial, manutenção pelo usuário e atualização automática pela base oficial; quando a carga automática diverge de uma edição do usuário, fica pendência e nada é sobrescrito.
- O sistema pode ser vendido para incorporadora, então o RET da incorporação imobiliária entra no produto, ativo só para a empresa que tiver empreendimento. O limite de valor da unidade do Minha Casa, Minha Vida é parâmetro com vigência.
- RET na reforma tributária (LC 214 com as alterações da LC 227/2026): a regra fica fixada por empreendimento na data da opção; a composição do percentual tem vigência própria por competência; CBS e IBS entram como impostos, com o percentual conjunto repartido pelas alíquotas de referência; os efeitos do art. 485, §§ 2º a 6º, são indicadores da regra.
- Entram também no Bloco 2 os arts. 486 e 487 (3,65% definitivo) e o regime geral de bens imóveis (arts. 251 a 270 e 488).

#### O que entrou em cada módulo

- **Fase 0 (revisão 43):** atributos fiscais do produto e Cad_Produto_Servico_Conversao_Unidade; Cad_Cest e Cad_Cest_Classificacao; Cad_Servico_Tributacao_Nacional; Cad_Local_Operacao; Cad_Habilitacao_Regime_Especial; campos de estado, município e alíquota de referência em Cad_Aliquota; ECD e ECF (natureza da conta, signatários, quadro societário); trilha de decisões (Mov_Decisao_Motor, _Contexto, _Precedente), sugestão e aprendizado (Mov_Motor_Regra_Sugestao e _Criterio, Cad_Motor_Aprendizado_Parametro); Cad_Tabela_Oficial e Mov_Carga_Tabela_Oficial, que substituem Mov_Classificacao_Mercadoria_Carga; 39 domínios novos em Cad_Classe_Sistema.
- **Compras (17) e CRM & Vendas (12):** campos fiscais do cabeçalho e do item das notas; local da operação por linha do pedido e da nota; habilitação nas linhas de destinação e nos itens de venda; empreendimento no item.
- **Contabilidade & Fiscal (15):** perfil fiscal (5 tabelas); CST com direção de uso e CSOSN; DIFAL e FCP como tributos; cBenef; EFD-Contribuições; correlação do cTribNac; IRPJ e CSLL; LALUR; regimes especiais e regime geral de bens imóveis (seção 20 do documento); natureza do rendimento e campos da Reinf em Mov_Titulo_Retencao.

#### Ajustes feitos na consolidação, além do desenho aprovado

- A correlação do cTribNac com NBS e cClassTrib ficou em Contabilidade & Fiscal, e não na Fase 0, porque a Fase 0 não aponta para a Fase 2.
- Pela regra de identidade + versão para cadastros mestres referenciados, ganharam ID de versão: Cad_Habilitacao_Regime_Especial, Cad_Regime_Geral_Imobiliario, Cad_Lalur_Tabela_Dinamica e Cad_Lalur_Conta_Parte_B (Cad_Cest, Cad_Servico_Tributacao_Nacional, Cad_Beneficio_Fiscal_Icms, Cad_Natureza_Receita_Pis_Cofins e Cad_Natureza_Rendimento já tinham).
- Cad_Conta_Contabil.Natureza mantém receita, despesa e custo (o desenho falava em "resultado"), todos mapeados para o COD_NAT 04 do registro I050; compensacao (05) e outras (09) foram acrescentadas.
- Cad_Motor_Regra_Criterio.Campo virou ID_Campo_Criterio (domínio aberto) e Mov_Motor_Regra_Aplicacao_Log.Transacao_Tipo virou ID_Tipo_Transacao.

#### Resultado da auditoria

402 entidades (eram 345), 981 chaves estrangeiras diretas, 14 referências genéricas, 0 chaves estrangeiras sem alvo, 0 nomes duplicados, 0 entidades sem chave primária, 0 campos compostos, 0 entidades com vigência sem o trio de campos. Modelo entidade-relacional regerado (39 diagramas de módulo mais o índice).

#### Pontos em aberto respondidos por Alberto (30/09/2026)

Consolidados em Fase 0 → 44 e Contabilidade & Fiscal → 16; a auditoria seguiu limpa, com 402 entidades e 983 chaves estrangeiras diretas (duas a mais: ID_Forma_Opcao e ID_Meio_Recolhimento).

- Divisão do 1,92% e do 0,47% entre IRPJ e CSLL: parâmetro, porque pode mudar. A estrutura já era dado com vigência (Cad_Regra_Imobiliaria_Composicao); a carga inicial reproduz a divisão anterior (1,26 e 0,66; 0,31 e 0,16, cujas somas dão exatamente 1,92 e 0,47), marcada como provisória.
- Primeira competência da nova composição do RET: em princípio janeiro de 2027, pago em fevereiro, sem definição clara; é a vigência das linhas de composição, editável.
- Forma, prazo e irretratabilidade da opção dos arts. 485 e 486: parâmetros da regra (Opcao_Irretratavel, ID_Forma_Opcao, Data_Inicio_Opcao e Data_Limite_Opcao); Numero_Ade_Opcao e Data_Ade_Opcao viraram Numero_Ato_Opcao e Data_Ato_Opcao; Data_Retratacao_Opcao no empreendimento e na locação optante.
- Pagamento do IBS e da CBS: guia gerada no site do governo. Mov_Apuracao_Imobiliaria ganhou ID_Meio_Recolhimento (novo domínio meio_recolhimento_tributo), Numero_Guia e Data_Emissao_Guia.
- Código da obra, CIB e grupo de local: 30 caracteres, definitivo.
- O que a lei deixa ao regulamento no regime geral de bens imóveis: indefinido; segue em aberto e nada pode ser modelado antes.

#### Pontos ainda em aberto

O que o regulamento definir no regime geral de bens imóveis; limites de pessoa física do art. 251 e Simples Nacional, não modelados.

#### Próximo passo

Bloco 3 (folha e jurídico), com desenho próprio para aprovação antes de consolidar.

## Documento 20: Validação do bloco 3: desenho

*Origem: documento 20 (`20-Validacao-Bloco3-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 3**

**Desenho do Bloco 3 --- Folha e Jurídico**

*Tabelas progressivas, incidências e lotação do eSocial, dados pessoais,
processo trabalhista, o novo módulo Jurídico (processos, contingências,
garantias, societário, dividendos, LGPD, certificados e procurações),
contratos e guarda de documentos.*

Proposta para aprovação. Nada foi alterado nos documentos do dicionário;
a consolidação só acontece depois do comando "consolidar".

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 3 do Relatório de Validação Geral: os
achados V-30 a V-34 (folha e eSocial), J-02 a J-07 (jurídico), V-12 e
V-13 (processo e escopo de acesso, que dependiam do módulo Jurídico) e
os itens que o Bloco 2 remanejou para cá. O desenho parte do texto do
relatório 15 e do que a pesquisa deste bloco leu nos leiautes do eSocial
S-1.3, no Guia da EFD-Reinf, na Lei 15.270/2025, na Resolução CNJ
65/2008, no CPC 25 e na LGPD.

Decisões de Alberto aplicadas: (1) LGPD, certificados digitais,
procurações e o societário (atos, capital social, distribuição de lucros
e JCP) ficam no novo módulo Fase 8 --- Jurídico; Cad_Empresa_Socio e
Cad_Empresa_Responsavel continuam na Fase 0 e o Jurídico só as
referencia. (2) Cria-se o Cad_Usuario_Escopo genérico na Fase 0 e as
três estruturas paralelas de escopo (Estoque, Folha & RH e régua de
aprovação) deixam de existir como entidades vivas. (3) Dado sensível
ganha cadastro próprio (Cad_Dado_Sensivel) e uma permissão própria, "ver
dado sensível". (4) O processo trabalhista (S-2500 e S-2501) é modelado
por inteiro: contrato reconhecido, vínculo, desligamento, remuneração
por período de apuração, bases, FGTS e tributos decorrentes. Decisões
anteriores mantidas: D-1 (identidade mais versão nos cadastros mestres
referenciados), D-2 (a filial é um participante), D-3 opção B (processos
no módulo Jurídico) e D-4 (consolidar em três blocos).

Premissas de modelagem, as mesmas dos blocos anteriores: tabela oficial
só de código e descrição vira domínio de Cad_Classe_Sistema (já tem
vigência); tabela com atributos ou relações próprias vira entidade;
valor que a lei muda com o tempo (alíquota, limite, faixa, data de
corte) é linha com vigência ou parâmetro, nunca constante no código; e a
carga inicial de qualquer valor legal sai marcada como provisória até o
contador da Mlegate conferir.

Respostas de Alberto ao desenho: aprovou as cinco decisões da seção 11
como recomendadas (sexo e cor ou raça na extensão de pessoa física;
escopo sem linha = sem restrição; beneficiário final entra agora;
ID_Aprovador no escopo genérico; rótulo Fase 8). Acrescentou requisitos,
já incorporados: (a) os leiautes S-2500 e S-2501 são conferidos contra o
XSD oficial e os eventos passam por validação de esquema antes do envio
(seção 2.5); (b) os valores iniciais de INSS, IRRF e dividendos entram
como provisórios, com tela de validação pelo RH e pelo contador para
efetivar os dados (seção 5.3); (c) o processo pode passar por perícia,
com acompanhamento de perito, assistentes técnicos e fase (seção 4.7);
(d) as regras de uso de equipamentos da empresa entram junto da LGPD
(seção 7.2); (e) o acréscimo da LC 224/2025 é sempre calculado, e a
empresa decide, com registro, se cumpre ou assume o risco, se deposita
em juízo e se lança provisão (seções 4.2 e 4.6).

Nota sobre a confiança do texto: o que veio de norma que li inteira está
afirmado; o que veio de resumo de terceiros ou de leiaute que não
consegui baixar no formato oficial (tabelas de campos do S-2500 e do
S-2501, quantidade de códigos de cada tabela do eSocial, subcódigos do
DARF, resultado final das ADIs contra a LC 224) está marcado "não
confirmado" e listado na seção 11. Nesses pontos o desenho fixa a
estrutura, e o tamanho e os valores dos campos são conferidos contra o
leiaute oficial no momento da consolidação.

2\. Folha e eSocial (V-30 a V-34)

Cinco blocos de mudança em Folha & RH e na Fase 0: as tabelas
progressivas do INSS e do IRRF, a rubrica com as incidências oficiais, o
estabelecimento e a lotação tributária, os dados pessoais do trabalhador
e o processo trabalhista. Um sexto item recolhe as tabelas oficiais do
eSocial que viram domínio.

2.1. Tabelas progressivas do INSS e do IRRF (V-30)

Hoje só existem o salário mínimo e o limite de renda do dependente; as
faixas ficam em fórmula livre dentro de Cad_Rh_Verba, sem vigência. A
proposta separa três coisas: a tabela (qual imposto e como se calcula),
as faixas (com vigência, uma linha por faixa e por ato legal) e os
parâmetros do IRRF que não são faixa (desconto simplificado, dedução por
dependente e a redução da Lei 15.270/2025).

Cad_Rh_Tabela_Progressiva

Nova. Uma linha por tabela de cálculo. Não tem vigência própria: quem
muda com o tempo são as faixas.

*Vigência: não --- o que muda é a faixa
(Cad_Rh_Tabela_Progressiva_Faixa).*

  --------------------------- ---------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**              **Descrição / regra**

  **ID_Tabela_Progressiva**   *identificador*              ---

  **ID_Tipo_Tabela**          *referência                  Valores iniciais: inss_empregado,
                              (Cad_Classe_Sistema, domínio irrf_mensal. Outros tributos
                              = tipo_tabela_progressiva)*  progressivos entram como novo valor do
                                                           domínio.

  **Metodo_Calculo**          *enumeração {faixa_marginal, faixa_marginal: cada faixa é aplicada só
                              aliquota_parcela_deduzir}*   sobre a parte do valor que cai nela
                                                           (INSS do empregado).
                                                           aliquota_parcela_deduzir: acha-se a
                                                           faixa do valor total, aplica-se a
                                                           alíquota e subtrai-se a parcela (IRRF
                                                           mensal).

  **Nome**                    *texto*                      ---
  --------------------------- ---------------------------- ----------------------------------------

Cad_Rh_Tabela_Progressiva_Faixa

Nova. Uma faixa da tabela, com o ato legal que a instituiu.

*Vigência: sim --- o INSS muda a cada janeiro; o IRRF muda por ato.
Regra de integridade: as faixas de uma tabela, na mesma data, não têm
buracos nem sobreposição.*

  ---------------------------- ------------------------------ ----------------------------------------
  **Campo**                    **Tipo lógico**                **Descrição / regra**

  **ID_Faixa**                 *identificador*                ---

  **ID_Tabela_Progressiva**    *referência                    ---
                               (Cad_Rh_Tabela_Progressiva)*   

  **Ordem**                    *número*                       Posição da faixa dentro da tabela, da
                                                              menor para a maior.

  **Valor_Inicial**            *número*                       Limite inferior (exclusive na primeira,
                                                              inclusive nas demais, conforme o
                                                              método).

  **Valor_Final**              *número, opcional*             Vazio = última faixa, sem teto. No INSS,
                                                              o Valor_Final da última faixa é o teto
                                                              do salário de contribuição.

  **Aliquota**                 *número*                       Percentual da faixa.

  **Parcela_Deduzir**          *número, opcional*             Só no método aliquota_parcela_deduzir.

  **Ato_Legal**                *texto*                        Portaria, medida provisória ou lei que
                                                              fixou a faixa. Obrigatório para que a
                                                              folha antiga possa ser recalculada e
                                                              conferida.

  **Situacao_Dado**            *enumeração {provisorio,       Seção 5.3. A carga inicial entra como
                               validado}*                     provisória e só passa a validada com a
                                                              aprovação de RH e contador.

  **ID_Instancia_Aprovacao**   *referência                    Validação pela régua de aprovação (seção
                               (Mov_Aprovacao_Instancia,      5.3).
                               opcional)*                     

  **Vigencia_Inicio**          *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                         Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*              Por que esta versão foi criada.
  ---------------------------- ------------------------------ ----------------------------------------

Cad_Rh_Parametro_Irrf

Nova. Parâmetros do IRRF que não são faixa. Guarda a redução da Lei
15.270/2025, que zera o imposto até um limite e reduz gradualmente a
partir dele até outro limite.

*Vigência: sim --- a carga inicial reproduz a Lei 15.270/2025 (janeiro
de 2026) e sai marcada como provisória; o contador confere os valores
antes da folha real.*

  ---------------------------- --------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**             **Descrição / regra**

  **ID_Parametro_Irrf**        *identificador*             ---

  **Desconto_Simplificado**    *número*                    Valor do desconto simplificado mensal.

  **Deducao_Dependente**       *número*                    Dedução mensal por dependente elegível.
                                                           Continua valendo com
                                                           Cad_Rh_Limite_Renda_Dependente_Irrf, que
                                                           fica como está.

  **Limite_Reducao_Total**     *número, opcional*          Renda mensal até a qual o redutor zera o
                                                           imposto.

  **Limite_Reducao_Parcial**   *número, opcional*          Renda mensal acima da qual o redutor
                                                           deixa de existir.

  **Redutor_Valor_Fixo**       *número, opcional*          Parte fixa da fórmula do redutor na
                                                           faixa intermediária.

  **Redutor_Coeficiente**      *número, opcional*          Coeficiente multiplicado pela renda na
                                                           fórmula do redutor.

  **Ato_Legal**                *texto*                     ---

  **Situacao_Dado**            *enumeração {provisorio,    Seção 5.3. A carga inicial entra como
                               validado}*                  provisória e só passa a validada com a
                                                           aprovação de RH e contador.

  **ID_Instancia_Aprovacao**   *referência                 Validação pela régua de aprovação (seção
                               (Mov_Aprovacao_Instancia,   5.3).
                               opcional)*                  

  **Vigencia_Inicio**          *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                      Último dia em que esta versão vale
                                                           (inclusive). Sempre preenchida:
                                                           31/12/9999 quando o fim é indefinido
                                                           (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*           Por que esta versão foi criada.
  ---------------------------- --------------------------- ----------------------------------------

Como a folha usa: o cálculo do INSS lê a tabela vigente na competência e
aplica o método da tabela; o do IRRF calcula a base (remuneração menos
INSS, dependentes e o maior entre desconto simplificado e deduções
legais), acha a faixa, subtrai a parcela e depois aplica o redutor de
Cad_Rh_Parametro_Irrf. O 13º e as férias usam a mesma tabela vigente no
mês do pagamento. Nada disso fica em Formula de Cad_Rh_Verba: a fórmula
da verba chama a tabela pelo tipo, e a Formula deixa de guardar
constantes legais.

2.2. Rubrica e incidências (V-31)

A rubrica do eSocial (S-1010) é a tabela do próprio empregador: o código
é escolhido por ele (até 30 caracteres) e cada rubrica declara a
natureza (Tabela 03) e um código de incidência para a contribuição
previdenciária, o IRRF, o FGTS e, no regime próprio, a contribuição do
RPPS. Hoje Cad_Rh_Verba tem três booleanos de incidência, um tipo com
três valores e aponta para um domínio rubrica_esocial, como se o eSocial
fornecesse a lista de rubricas. Ele não fornece: a rubrica é a verba.

Cad_Rh_Codigo_Incidencia

Nova. Os códigos oficiais de incidência (codIncCP, codIncIRRF,
codIncFGTS e codIncCPRP) com a leitura que o cálculo precisa: incide ou
não incide. É entidade, e não domínio, porque cada código carrega um
atributo próprio.

*Vigência: sim --- o eSocial cria e encerra códigos por nota técnica (a
NT 07/2026 prevê novos códigos de incidência previdenciária a partir de
14/12/2026).*

  --------------------------------- ------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                 **Descrição / regra**

  **ID_Codigo_Incidencia**          *identificador*                 ---

  **ID_Codigo_Incidencia_Versao**   *identificador da versão*       Chave primária da versão --- mestre
                                                                    referenciado (Fase 0, seção 2).

  **Tributo**                       *enumeração                     Identidade, junto com Codigo.
                                    {contribuicao_previdenciaria,   
                                    irrf, fgts, contribuicao_rpps}* 

  **Codigo**                        *código (2) --- identidade*     Como no leiaute: 00, 11, 12, 13...
                                                                    conforme o tributo.

  **Descricao**                     *texto*                         ---

  **Incide**                        *booleano*                      Verdadeiro quando o código faz a rubrica
                                                                    entrar na base do tributo, ainda que só
                                                                    em parte (ex.: só no 13º). Alimenta os
                                                                    booleanos derivados de Cad_Rh_Verba.

  **Restrito_Ao_Tipo_Rubrica**      *enumeração {qualquer,          Alguns códigos só valem para certos
                                    vencimento, desconto,           tipos; o sistema recusa a combinação
                                    informativa,                    inválida.
                                    informativa_dedutora},          
                                    opcional*                       

  **Vigencia_Inicio**               *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*                          Último dia em que esta versão vale
                                                                    (inclusive). Sempre preenchida:
                                                                    31/12/9999 quando o fim é indefinido
                                                                    (versão vigente).

  **Motivo_Vigencia**               *texto, opcional*               Por que esta versão foi criada.
  --------------------------------- ------------------------------- ----------------------------------------

Cad_Rh_Verba (campos novos e alterados)

Campos que mudam em Cad_Rh_Verba, na revisão seguinte de Folha & RH. Os
demais campos ficam como estão.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  ---------------------------------- ------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                 **Descrição / regra**

  **Codigo_Rubrica**                 *código (30)*                   Novo. Código da rubrica no eSocial
                                                                     (codRubr), escolhido pela empresa.
                                                                     Identidade dentro da empresa e da tabela
                                                                     de rubricas.

  **Identificador_Tabela_Rubrica**   *código (8)*                    Novo. ideTabRubr: identifica qual tabela
                                                                     de rubricas do empregador a rubrica
                                                                     integra. Padrão único por empresa.

  **ID_Natureza_Rubrica**            *referência                     Novo. Tabela 03 do eSocial (natRubr, 4
                                     (Cad_Classe_Sistema, domínio =  dígitos). Domínio, porque é só código e
                                     natureza_rubrica_esocial)*      descrição.

  **Tipo**                           *enumeração {provento,          Alterado. Antes: provento, desconto,
                                     desconto, informativa,          informativo. Mapeia para tpRubr 1 a 4. A
                                     informativa_dedutora}*          informativa dedutora entra em Formula
                                                                     como redutora de base (ex.: dedução de
                                                                     pensão na base do IRRF).

  **ID_Incidencia_Previdenciaria**   *referência                     Novo. codIncCP.
                                     (Cad_Rh_Codigo_Incidencia,      
                                     tributo =                       
                                     contribuicao_previdenciaria)*   

  **ID_Incidencia_Irrf**             *referência                     Novo. codIncIRRF.
                                     (Cad_Rh_Codigo_Incidencia,      
                                     tributo = irrf)*                

  **ID_Incidencia_Fgts**             *referência                     Novo. codIncFGTS. Vazio quando a rubrica
                                     (Cad_Rh_Codigo_Incidencia,      é de vínculo sem FGTS.
                                     tributo = fgts, opcional)*      

  **ID_Incidencia_Rpps**             *referência                     Novo. codIncCPRP. Só para vínculo
                                     (Cad_Rh_Codigo_Incidencia,      estatutário.
                                     tributo = contribuicao_rpps,    
                                     opcional)*                      

  **Sujeita_Teto_Remuneratorio**     *booleano*                      Novo. tetoRemun: a rubrica entra no
                                                                     cálculo do teto constitucional do setor
                                                                     público.

  **Observacao_Esocial**             *texto, opcional*               Novo. Obrigatório para a rubrica
                                                                     informativa dedutora a partir de
                                                                     23/11/2026 (NT 07/2026).

  **Incide_Inss, Incide_Fgts,        *booleano*                      Alterados. Passam a ser calculados a
  Incide_Irrf**                                                      partir do código de incidência e
                                                                     armazenados; o usuário não edita. O
                                                                     motor de cálculo continua lendo os
                                                                     booleanos, o que evita mexer nas
                                                                     fórmulas.

  **ID_Rubrica_Esocial**             *---*                           Aposentado. Substituído por
                                                                     Codigo_Rubrica: a lista de rubricas é da
                                                                     empresa, e não uma tabela oficial. O
                                                                     domínio rubrica_esocial sai de
                                                                     Cad_Classe_Sistema depois de conferido
                                                                     que nenhum outro campo o usa.
  ---------------------------------- ------------------------------- ----------------------------------------

2.3. Estabelecimento e lotação tributária (V-32)

O S-1005 descreve cada estabelecimento para a folha (CNAE preponderante,
RAT, FAP, contratação de aprendiz e de pessoa com deficiência, ponto
eletrônico) e o S-1020 descreve cada lotação tributária (onde o
trabalhador está para fins de contribuição: FPAS, terceiros, tipo). O
trabalhador aponta para uma lotação, e ela pode mudar sem mudar o
vínculo.

Cad_Rh_Estabelecimento_Esocial

Nova. Dados do estabelecimento que o S-1005 exige, um por filial e por
vigência. A filial é um participante (D-2), então a inscrição (CNPJ,
CAEPF ou CNO) vem do participante.

*Vigência: sim --- RAT, FAP e CNAE mudam por ano ou por decisão; o
histórico serve à DCTFWeb de períodos passados.*

  ------------------------------------ -------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**            **Descrição / regra**

  **ID_Estabelecimento_Esocial**       *identificador*            ---

  **ID_Filial**                        *referência (Cad_Filial)*  ---

  **Tipo_Inscricao_Esocial**           *enumeração {cnpj, caepf,  tpInsc: 1 CNPJ, 3 CAEPF, 4 CNO. O número
                                       cno}*                      sai de Cad_Participante_Inscricao ou do
                                                                  documento principal do participante.

  **ID_Cnae_Preponderante**            *referência (Cad_CNAE)*    cnaePrep, 7 posições.

  **Aliquota_Rat**                     *enumeração {1, 2, 3}*     Alíquota do RAT do estabelecimento, em
                                                                  percentual.

  **Fap**                              *número*                   Fator Acidentário de Prevenção, de
                                                                  0,5000 a 2,0000.

  **ID_Processo_Suspensao_Rat**        *referência                Processo que suspende a exigibilidade do
                                       (Mov_Processo_Suspensao,   RAT (procAdmJudRat). Ver seção 4.5.
                                       opcional)*                 

  **ID_Processo_Suspensao_Fap**        *referência                Processo que suspende a exigibilidade do
                                       (Mov_Processo_Suspensao,   FAP (procAdmJudFap).
                                       opcional)*                 

  **ID_Regime_Ponto**                  *referência                regPt: não utiliza, manual, mecânico,
                                       (Cad_Classe_Sistema,       eletrônico ou outros. Casa com
                                       domínio =                  Mov_Rh_Ponto.
                                       regime_ponto_esocial)*     

  **Obrigatoriedade_Aprendiz**         *enumeração {dispensado,   contApr. Quando por decisão, aponta o
                                       obrigado,                  processo em
                                       dispensado_por_decisao}*   ID_Processo_Suspensao_Aprendiz.

  **ID_Processo_Suspensao_Aprendiz**   *referência                ---
                                       (Mov_Processo_Suspensao,   
                                       opcional)*                 

  **Obrigatoriedade_Pcd**              *enumeração {dispensado,   contPCD, cota do art. 93 da Lei
                                       obrigado,                  8.213/1991. O campo infoCota do S-2200
                                       dispensado_por_decisao}*   sai do leiaute em 26/10/2026 (NT
                                                                  07/2026) e por isso não é modelado.

  **ID_Processo_Suspensao_Pcd**        *referência                ---
                                       (Mov_Processo_Suspensao,   
                                       opcional)*                 

  **Substituicao_Patronal_Obra**       *booleano, opcional*       Só para inscrição por CNO.

  **Vigencia_Inicio**                  *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                     Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*          Por que esta versão foi criada.
  ------------------------------------ -------------------------- ----------------------------------------

Cad_Rh_Lotacao_Tributaria

Nova. Lotação tributária do S-1020, da empresa. Uma lotação pode reunir
vários estabelecimentos ou uma obra.

*Vigência: sim --- FPAS e terceiros mudam por enquadramento.*

  ---------------------------------- -------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**            **Descrição / regra**

  **ID_Lotacao**                     *identificador*            ---

  **ID_Lotacao_Versao**              *identificador da versão*  Chave primária da versão --- mestre
                                                                referenciado.

  **ID_Empresa**                     *referência (Cad_Empresa)  ---
                                     --- identidade*            

  **Codigo_Lotacao**                 *código (30) ---           codLotacao, escolhido pela empresa.
                                     identidade*                

  **ID_Tipo_Lotacao**                *referência                Tabela 10 do eSocial.
                                     (Cad_Classe_Sistema,       
                                     domínio =                  
                                     tipo_lotacao_esocial)*     

  **ID_Filial**                      *referência (Cad_Filial,   Estabelecimento da lotação, quando a
                                     opcional)*                 lotação é o próprio estabelecimento.

  **Tipo_Inscricao_Lotacao**         *enumeração {cnpj, cpf,    Quando a lotação tem inscrição diferente
                                     caepf, cno}, opcional*     do estabelecimento (obra, tomador).

  **Numero_Inscricao_Lotacao**       *código (14), opcional*    CNPJ alfanumérico quando for CNPJ.

  **ID_Fpas**                        *referência                Código do FPAS (3 dígitos).
                                     (Cad_Classe_Sistema,       
                                     domínio = fpas_esocial)*   

  **Tipo_Inscricao_Contratante**     *enumeração {cnpj, cpf},   infoEmprParcial: empresa contratante
                                     opcional*                  quando a lotação é de empreitada
                                                                parcial.

  **Numero_Inscricao_Contratante**   *código (14), opcional*    ---

  **ID_Processo_Suspensao**          *referência                infoProcJud: decisão que altera a
                                     (Mov_Processo_Suspensao,   alíquota de terceiros ou de
                                     opcional)*                 contribuição.

  **Vigencia_Inicio**                *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                   *data*                     Último dia em que esta versão vale
                                                                (inclusive). Sempre preenchida:
                                                                31/12/9999 quando o fim é indefinido
                                                                (versão vigente).

  **Motivo_Vigencia**                *texto, opcional*          Por que esta versão foi criada.
  ---------------------------------- -------------------------- ----------------------------------------

Cad_Rh_Lotacao_Terceiros

Nova. Os códigos de terceiros (Sistema S, salário-educação, INCRA) de
cada lotação.

*Vigência: sim.*

  --------------------------- ------------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**                **Descrição / regra**

  **ID_Lotacao_Terceiros**    *identificador*                ---

  **ID_Lotacao**              *referência                    ---
                              (Cad_Rh_Lotacao_Tributaria)*   

  **ID_Codigo_Terceiros**     *referência                    codTercs, 4 posições.
                              (Cad_Classe_Sistema, domínio = 
                              codigo_terceiros_esocial)*     

  **Suspenso**                *booleano*                     Verdadeiro quando a contribuição desse
                                                             terceiro está suspensa por decisão.

  **ID_Processo_Suspensao**   *referência                    Obrigatório quando Suspenso.
                              (Mov_Processo_Suspensao,       
                              opcional)*                     

  **Vigencia_Inicio**         *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**            *data*                         Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente).

  **Motivo_Vigencia**         *texto, opcional*              Por que esta versão foi criada.
  --------------------------- ------------------------------ ----------------------------------------

Cad_Vinculo_Lotacao

Nova. Histórico da lotação tributária de cada vínculo. A lotação entra
na admissão (S-2200) e muda por alteração contratual (S-2206). Substitui
a ausência de lotação em Cad_Vinculo_Emprego.

*Vigência: sim --- janela sem sobreposição por vínculo.*

  ------------------------ ------------------------------ ----------------------------------------
  **Campo**                **Tipo lógico**                **Descrição / regra**

  **ID_Vinculo_Lotacao**   *identificador*                ---

  **ID_Vinculo**           *referência                    ---
                           (Cad_Vinculo_Emprego)*         

  **ID_Lotacao**           *referência                    ---
                           (Cad_Rh_Lotacao_Tributaria)*   

  **Vigencia_Inicio**      *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                         Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*              Por que esta versão foi criada.
  ------------------------ ------------------------------ ----------------------------------------

2.4. Dados pessoais do trabalhador (V-33)

O S-2200 pede dados que o cadastro do participante não tem. Como valem
só para pessoa física, entram em extensões de Cad_Participante, no mesmo
padrão de Cad_Produto_Servico_Dados_Produto. Sexo e cor ou raça, que
hoje estão em Cad_Participante e só existem para pessoa física, mudam
para a extensão. A cor ou raça, a deficiência e o estado de saúde entram
em Cad_Dado_Sensivel (seção 5).

Cad_Participante_Dados_Pessoa_Fisica

Nova. Extensão 1:1 de Cad_Participante, só para pessoa física. Recebe
Sexo e Cor_Raca, que saem de Cad_Participante.

*Vigência: sim --- estado civil, grau de instrução e nome social mudam
ao longo da vida.*

  ----------------------------- ------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**           **Descrição / regra**

  **ID_Participante**           *referência               Extensão 1:1.
                                (Cad_Participante) ---    
                                chave primária            
                                compartilhada*            

  **Nome_Social**               *texto, opcional*         nmSoc do S-2200.

  **Sexo**                      *enumeração {M, F},       Movido de Cad_Participante. Alimenta a
                                opcional*                 Lei 14.611/2023.

  **Cor_Raca**                  *enumeração {branca,      Movido de Cad_Participante. Dado
                                preta, parda, amarela,    sensível (LGPD art. 11).
                                indigena, nao_informada}, 
                                opcional*                 

  **ID_Estado_Civil**           *referência               Códigos de 1 a 5.
                                (Cad_Classe_Sistema,      
                                domínio =                 
                                estado_civil_esocial,     
                                opcional)*                

  **ID_Grau_Instrucao**         *referência               Códigos de 01 a 12.
                                (Cad_Classe_Sistema,      
                                domínio =                 
                                grau_instrucao_esocial,   
                                opcional)*                

  **Data_Nascimento**           *data, opcional*          ---

  **ID_Pais_Nascimento**        *referência (Cad_Pais,    Tabela 06 do eSocial; respeita a
                                opcional)*                sucessão de países do Bloco 1.

  **ID_Pais_Nacionalidade**     *referência (Cad_Pais,    ---
                                opcional)*                

  **ID_Municipio_Nascimento**   *referência               Só quando nasceu no Brasil.
                                (Cad_Municipio,           
                                opcional)*                

  **Reabilitado_Inss**          *booleano*                reabReadap do S-2200: beneficiário
                                                          reabilitado ou readaptado do INSS. Dado
                                                          sensível (saúde). Fica aqui porque é do
                                                          trabalhador, e não de uma deficiência
                                                          específica.

  **Vigencia_Inicio**           *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                    Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*         Por que esta versão foi criada.
  ----------------------------- ------------------------- ----------------------------------------

Cad_Participante_Deficiencia

Nova. Uma linha por deficiência do trabalhador (infoDeficiencia do
S-2200), cada uma com a sua data de início: algumas a pessoa tem desde o
nascimento, outras aparecem ao longo da vida. Substitui os cinco
indicadores em uma linha só, que não guardavam data. Dado sensível: base
legal de cumprimento de obrigação legal (LGPD art. 11, II, a), acesso só
com a permissão "ver dado sensível".

*Vigência: sim --- a linha é corrigida por versão (por exemplo, se a
data de início foi informada errada); cada deficiência é uma identidade
própria. Cada deficiência tem seu início, e uma nova deficiência é uma
nova linha, sem alterar as demais.*

  ----------------------------- ---------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**        **Descrição / regra**

  **ID_Deficiencia**            *identificador*        ---

  **ID_Participante**           *referência            ---
                                (Cad_Participante) --- 
                                identidade*            

  **ID_Tipo_Deficiencia**       *referência            fisica, visual, auditiva, mental,
                                (Cad_Classe_Sistema,   intelectual. A pessoa pode ter mais de
                                domínio =              uma, cada uma em sua linha.
                                tipo_deficiencia) ---  
                                identidade*            

  **Origem_Deficiencia**        *enumeração            congenita: desde o nascimento.
                                {congenita,            adquirida: surgiu depois (doença,
                                adquirida}*            acidente ou outra causa).

  **Data_Inicio_Deficiencia**   *data*                 Quando a deficiência começou. Na
                                                       congênita, o sistema propõe a data de
                                                       nascimento de
                                                       Cad_Participante_Dados_Pessoa_Fisica, e
                                                       o usuário pode corrigir. Na adquirida, é
                                                       obrigatória e informada.

  **Observacao**                *texto, opcional*      ---

  **Vigencia_Inicio**           *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                 Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*      Por que esta versão foi criada.
  ----------------------------- ---------------------- ----------------------------------------

O indicador de reabilitado do INSS (reabReadap) é do trabalhador, e não
de cada deficiência, e por isso fica em
Cad_Participante_Dados_Pessoa_Fisica (campo Reabilitado_Inss, abaixo),
também como dado sensível. Os cinco indicadores do S-2200 (defFisica,
defVisual, defAuditiva, defMental, defIntelectual) passam a ser
derivados: verdadeiros quando há linha vigente daquele tipo na data do
evento.

Cad_Participante_Estrangeiro

Nova. Dados do trabalhador estrangeiro (trabEstrangeiro do S-2200).

*Vigência: sim.*

  ------------------------------- ------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                 **Descrição / regra**

  **ID_Participante**             *referência (Cad_Participante)  Extensão 1:1.
                                  --- chave primária              
                                  compartilhada*                  

  **Data_Chegada_Brasil**         *data, opcional*                ---

  **ID_Classe_Condicao**          *referência                     Condição de ingresso e permanência.
                                  (Cad_Classe_Sistema, domínio =  
                                  classe_condicao_estrangeiro)*   

  **Casado_Com_Brasileiro**       *booleano*                      ---

  **Possui_Filhos_Brasileiros**   *booleano*                      ---

  **Vigencia_Inicio**             *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                          Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente).

  **Motivo_Vigencia**             *texto, opcional*               Por que esta versão foi criada.
  ------------------------------- ------------------------------- ----------------------------------------

Cad_Participante_Documento_Fiscal (campos novos)

Ajustes para receber os documentos do S-2200 (RG, CTPS, CNH, RIC,
registro de classe, RNE ou CRNM) sem criar entidade nova.

*Vigência: sim --- já vigente.*

  ----------------------- ------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**           **Descrição / regra**

  **Data_Emissao**        *data, opcional*          Novo.

  **ID_Estado_Emissor**   *referência (Cad_Estado,  Novo.
                          opcional)*                

  **Data_Validade**       *data, opcional*          Novo. Usado na CNH e no registro de
                                                    classe.

  **ID_Tipo_Documento**   *referência               Ganha valores para os documentos
                          (Cad_Classe_Sistema,      pessoais do S-2200. O nome do domínio
                          domínio =                 continua; um documento pessoal também é
                          tipo_documento_fiscal)*   documento de identificação para fins
                                                    fiscais.
  ----------------------- ------------------------- ----------------------------------------

Endereço residencial: Cad_Participante_Endereco.Tipo_Endereco ganha o
valor residencial, que o S-2200 exige e que hoje não existe (fiscal,
cobranca, entrega, outro). O endereço no exterior já está coberto pelos
campos do Bloco 1. Dependentes: o CPF do dependente passa a ser validado
contra a base da Receita a partir de 23/11/2026 (NT 07/2026); a regra
fica como validação de aplicação, sem campo novo, e vale para o CPF de
Cad_Participante_Dependente.

2.5. Processo trabalhista --- S-2500 e S-2501 (V-34)

O S-2500 informa ao governo a decisão ou o acordo de uma reclamatória
trabalhista: quem é o reclamante, qual contrato foi reconhecido, o
vínculo, o desligamento e a remuneração de cada período. O S-2501
informa os valores pagos e os tributos que decorrem deles, por período
de apuração. A partir de 01/05/2026 o FGTS dessa origem é recolhido pelo
FGTS Digital (retorno pelo S-5503). Alberto decidiu modelar completo. O
processo em si (número, partes, andamentos) vive no Jurídico; aqui entra
só o que é da folha.

Mov_Rh_Processo_Trabalhista

Nova. A parte trabalhista de um processo. Extensão 1:1 de Cad_Processo
(Fase 8), com os dados do S-2500 que só existem em ação trabalhista.
Vara, comarca e órgão não ficam aqui: o processo pode nascer numa vara e
ser transferido, e essa movimentação está em Mov_Processo_Juizo.

*Vigência: sim --- o processo tem retificação de sentença e novo acordo;
o S-2500 é enviado de novo.*

  ------------------------------------------- ------------------------------ ----------------------------------------
  **Campo**                                   **Tipo lógico**                **Descrição / regra**

  **ID_Processo**                             *referência (Cad_Processo,     O processo tem de ter Area =
                                              Fase 8) --- chave primária     trabalhista.
                                              compartilhada*                 

  **ID_Participante_Reclamante**              *referência                    O trabalhador (CPF no participante).
                                              (Cad_Participante)*            

  **ID_Participante_Responsavel_Pagamento**   *referência (Cad_Participante, ideResp: quem paga em nome do
                                              opcional)*                     empregador, quando não é a empresa
                                                                             (responsabilidade indireta, ex.:
                                                                             subsidiária).

  **Origem_Processo**                         *enumeração {judicial,         Origem da decisão ou do acordo.
                                              comissao_conciliacao_previa,   
                                              negociacao_previa}*            

  **Data_Sentenca_Acordo**                    *data*                         Data da sentença, do acórdão ou da
                                                                             homologação do acordo.

  **ID_Juizo_Decisao**                        *referência                    O juízo em que a decisão ou o acordo foi
                                              (Mov_Processo_Juizo)*          proferido: o vigente em
                                                                             Data_Sentenca_Acordo. Daí saem ufVara,
                                                                             codMunic e idVara do S-2500. O processo
                                                                             pode ter sido transferido depois; o
                                                                             evento continua apontando para o juízo
                                                                             da decisão, e a movimentação posterior
                                                                             fica em Mov_Processo_Juizo (seção 4.2).

  **Contribuicao_Previdenciaria_Devida**      *booleano*                     Se a decisão ou o acordo gera
                                                                             contribuição previdenciária.

  **Observacao**                              *texto, opcional*              ---

  **Vigencia_Inicio**                         *data*                         Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                            *data*                         Último dia em que esta versão vale
                                                                             (inclusive). Sempre preenchida:
                                                                             31/12/9999 quando o fim é indefinido
                                                                             (versão vigente).

  **Motivo_Vigencia**                         *texto, opcional*              Por que esta versão foi criada.
  ------------------------------------------- ------------------------------ ----------------------------------------

Mov_Rh_Processo_Trabalhista_Contrato

Nova. Um contrato reconhecido ou declarado na decisão (infoContr). Um
processo pode reconhecer mais de um.

*Vigência: não --- registra o que a decisão reconheceu.*

  ------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                    **Descrição / regra**

  **ID_Contrato_Processo**        *identificador*                    ---

  **ID_Processo**                 *referência                        ---
                                  (Mov_Rh_Processo_Trabalhista)*     

  **ID_Tipo_Contrato**            *referência (Cad_Classe_Sistema,   tpContr: reconhecimento de vínculo,
                                  domínio =                          alteração de dados de vínculo já
                                  tipo_contrato_processo_esocial)*   existente, desligamento, entre outros
                                                                     valores do leiaute.

  **ID_Vinculo**                  *referência (Cad_Vinculo_Emprego,  Vínculo existente na folha. Vazio quando
                                  opcional)*                         o contrato é reconhecido só pela
                                                                     decisão; nesse caso o vínculo pode ser
                                                                     criado depois com Origem = processo.

  **ID_Filial**                   *referência (Cad_Filial)*          Estabelecimento onde o contrato foi
                                                                     reconhecido (ideEstab).

  **ID_Categoria_Esocial**        *referência (Cad_Classe_Sistema,   ---
                                  domínio =                          
                                  categoria_trabalhador_esocial)*    

  **Data_Admissao_Reconhecida**   *data*                             ---

  **Data_Admissao_Original**      *data, opcional*                   Quando a decisão altera a data de um
                                                                     vínculo já registrado.

  **Reintegracao**                *booleano*                         indReint.

  **ID_Cargo**                    *referência (Cad_Rh_Cargo,         CBO sai do cargo.
                                  opcional)*                         

  **ID_Lotacao**                  *referência                        ---
                                  (Cad_Rh_Lotacao_Tributaria)*       

  **Data_Desligamento**           *data, opcional*                   ---

  **ID_Motivo_Desligamento**      *referência                        ---
                                  (Cad_Rh_Motivo_Desligamento,       
                                  opcional)*                         

  **Tipo_Aviso_Previo**           *enumeração {trabalhado,           Mesmos valores de Cad_Vinculo_Emprego.
                                  indenizado, descontado,            
                                  dispensado_cumprimento}, opcional* 

  **Dias_Aviso_Previo**           *número, opcional*                 ---

  **Data_Projecao_Termino**       *data, opcional*                   Projeção do aviso, quando o vínculo
                                                                     termina depois da data de saída.

  **Observacao**                  *texto, opcional*                  ---
  ------------------------------- ---------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Remuneracao

Nova. Remuneração reconhecida por período de apuração (remunPerApur).

*Vigência: não.*

  ------------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                           **Descrição / regra**

  **ID_Remuneracao_Processo**     *identificador*                           ---

  **ID_Contrato_Processo**        *referência                               ---
                                  (Mov_Rh_Processo_Trabalhista_Contrato)*   

  **Competencia**                 *competência*                             Mês a que a remuneração se refere.

  **Valor_Remuneracao**           *número*                                  ---

  **Indicador_Ferias**            *booleano*                                A competência inclui férias.

  **Indicador_Decimo_Terceiro**   *booleano*                                A competência é a do 13º.
  ------------------------------- ----------------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Apuracao

Nova. O S-2501: valores pagos e tributos decorrentes, por trabalhador e
por período de apuração do pagamento.

*Vigência: não.*

  --------------------------- ---------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                    **Descrição / regra**

  **ID_Apuracao_Processo**    *identificador*                    ---

  **ID_Processo**             *referência                        ---
                              (Mov_Rh_Processo_Trabalhista)*     

  **Competencia_Pagamento**   *competência*                      perApurPgto.

  **Data_Pagamento**          *data*                             ---

  **Valor_Total_Pago**        *número*                           ---

  **ID_Deposito_Garantia**    *referência                        Depósito judicial ou garantia que serviu
                              (Mov_Processo_Deposito_Garantia,   ao pagamento.
                              opcional)*                         

  **ID_Titulo**               *referência (Mov_Titulo,           Título de Contas a Pagar do pagamento.
                              opcional)*                         

  **Status**                  *enumeração {calculada, enviada,   ---
                              fechada}*                          

  **Observacao**              *texto, opcional*                  ---
  --------------------------- ---------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Apuracao_Base

Nova. Bases e valores devidos por competência de referência dentro de
uma apuração (calcTrib).

*Vigência: não.*

  --------------------------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                                     **Tipo lógico**                           **Descrição / regra**

  **ID_Apuracao_Base**                          *identificador*                           ---

  **ID_Apuracao_Processo**                      *referência                               ---
                                                (Mov_Rh_Processo_Trabalhista_Apuracao)*   

  **ID_Contrato_Processo**                      *referência                               ---
                                                (Mov_Rh_Processo_Trabalhista_Contrato)*   

  **Competencia_Referencia**                    *competência*                             Mês a que a base se refere (perRef).

  **Base_Contribuicao_Mensal**                  *número*                                  vrBcCpMensal.

  **Base_Contribuicao_Decimo_Terceiro**         *número*                                  vrBcCp13.

  **Base_Fgts**                                 *número*                                  Base do FGTS Digital.

  **Valor_Fgts_Devido**                         *número*                                  O recolhimento em si é feito pelo FGTS
                                                                                          Digital; o retorno (S-5503) chega em
                                                                                          Mov_Esocial_Mensagem.

  **Base_Irrf**                                 *número*                                  ---

  **Valor_Desconto_Contribuicao_Trabalhador**   *número*                                  Parte da contribuição descontada do
                                                                                          trabalhador.
  --------------------------------------------- ----------------------------------------- ----------------------------------------

Mov_Rh_Processo_Trabalhista_Tributo

Nova. Tributos decorrentes da apuração, um por código de receita
(contribuição previdenciária do empregador e do trabalhador, IRRF sobre
a decisão).

*Vigência: não.*

  -------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**                           **Descrição / regra**

  **ID_Tributo_Processo**    *identificador*                           ---

  **ID_Apuracao_Processo**   *referência                               ---
                             (Mov_Rh_Processo_Trabalhista_Apuracao)*   

  **ID_Imposto**             *referência (Cad_Imposto)*                ---

  **Codigo_Receita**         *código (6), opcional*                    Código do DARF ou da guia do DCTFWeb.

  **Base_Calculo**           *número*                                  ---

  **Aliquota_Aplicada**      *número, opcional*                        ---

  **Valor_Tributo**          *número*                                  ---

  **ID_Titulo**              *referência (Mov_Titulo, opcional)*       Título a pagar da guia.
  -------------------------- ----------------------------------------- ----------------------------------------

Ligação com o resto: Mov_Esocial_Evento.Origem_Tipo ganha
mov_rh_processo_trabalhista e mov_rh_processo_trabalhista_apuracao, para
que o envio do S-2500 e do S-2501 fique rastreado como os demais
eventos. O pagamento passa a ser título em Contas a Pagar com
Origem_Tipo = processo_trabalhista (valor novo em
Mov_Titulo.Origem_Tipo). A provisão da contingência trabalhista sai do
prognóstico (seção 4.2), e o pagamento baixa a provisão.

Como no resto dos leiautes que não consegui ler no formato oficial: as
entidades acima fixam a estrutura (processo, contrato, remuneração,
apuração, base e tributo), e a lista final de campos, o tamanho e os
valores das enumerações do leiaute S-1.3 são conferidos no momento da
consolidação, item por item, contra o XSD oficial. Pontos ainda não
confirmados estão na seção 11.

Mov_Esocial_Evento (campos novos)

Validação de esquema antes do envio. Alberto pediu que os dados dos
eventos, em especial S-2500 e S-2501, sejam validados: o sistema valida
o XML contra o XSD oficial da versão do leiaute em vigor e não envia
evento inválido. Entra também o certificado que assinou o envio (seção
8).

*Vigência: não --- registra o evento; já sem vigência.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **Versao_Leiaute**                *código (10)*               Versão do leiaute do eSocial usada para
                                                                montar o evento (ex.: S-1.3).

  **Resultado_Validacao_Esquema**   *enumeração {nao_validado,  Evento inválido não passa para o status
                                    valido, invalido}*          enviado.

  **Mensagem_Validacao_Esquema**    *texto, opcional*           Erros do esquema, campo a campo, para o
                                                                usuário corrigir.

  **Data_Hora_Validacao**           *data/hora, opcional*       ---

  **ID_Certificado**                *referência                 Certificado que assinou o envio (seção
                                    (Cad_Certificado_Digital,   8).
                                    opcional)*                  
  --------------------------------- --------------------------- ----------------------------------------

2.6. Tabelas oficiais do eSocial que viram domínio

Conforme a premissa, cada tabela do eSocial que é só código e descrição
entra como domínio de Cad_Classe_Sistema. Domínios novos deste bloco (a
quantidade de códigos de cada um não foi confirmada e a carga inicial
vem do manual oficial na consolidação):

  ------------------------------------ ------------------------------------- ----------------------------------------
  **Domínio**                          **Fonte oficial**                     **Onde é usado**

  **natureza_rubrica_esocial**         Tabela 03 --- natureza da rubrica     *Cad_Rh_Verba.ID_Natureza_Rubrica*

  **tipo_lotacao_esocial**             Tabela 10 --- tipo de lotação         *Cad_Rh_Lotacao_Tributaria*
                                       tributária                            

  **fpas_esocial**                     FPAS                                  *Cad_Rh_Lotacao_Tributaria*

  **codigo_terceiros_esocial**         Códigos de terceiros                  *Cad_Rh_Lotacao_Terceiros*

  **regime_ponto_esocial**             Registro de ponto do S-1005           *Cad_Rh_Estabelecimento_Esocial*

  **estado_civil_esocial**             Estado civil (1 a 5)                  *Cad_Participante_Dados_Pessoa_Fisica*

  **grau_instrucao_esocial**           Grau de instrução (01 a 12)           *Cad_Participante_Dados_Pessoa_Fisica*

  **classe_condicao_estrangeiro**      Condição do trabalhador estrangeiro   *Cad_Participante_Estrangeiro*

  **tipo_contrato_processo_esocial**   Tipo de contrato do S-2500            *Mov_Rh_Processo_Trabalhista_Contrato*

  **tipo_tabela_progressiva**          Tipos de tabela progressiva           *Cad_Rh_Tabela_Progressiva*

  **tipo_deficiencia**                 Tipos de deficiência do S-2200        *Cad_Participante_Deficiencia*
                                       (física, visual, auditiva, mental,    
                                       intelectual)                          
  ------------------------------------ ------------------------------------- ----------------------------------------

Já existem e continuam: categoria_trabalhador_esocial,
tipo_dependente_esocial, tipo_evento_esocial, codigo_suspensao_esocial,
cbo. Os domínios area_rh e tipo_servico_lote_cnab, hoje usados por
campos mas ausentes da lista de Cad_Classe_Sistema.Dominio, entram na
lista na consolidação (correção de anomalia, seção 10).

3\. O Módulo Fase 8 --- Jurídico

Por decisão de Alberto (D-3, opção B), o contencioso vira módulo
próprio, com documento próprio, chamado aqui de Fase 8 --- Jurídico. O
rótulo segue a numeração de entrega dos documentos e não reclassifica o
módulo no plano geral: o Jurídico não depende de fase nova, ele
reaproveita Fase 0 (participante, documento, motor de regras, régua de
aprovação), Contas a Pagar/Receber (depósitos, pagamentos e dividendos
viram título), Contabilidade & Fiscal (provisão, retenção, IRPJ/CSLL) e
Folha & RH (processo trabalhista). Quando qualquer desses módulos
precisa de um dado jurídico, ele aponta para o Jurídico; o inverso nunca
acontece, exceto pelas entidades de Fase 0 que o Jurídico referencia
(Cad_Empresa_Socio e Cad_Empresa_Responsavel).

  -------------------- ------------------------------------- -------------
  **Bloco do módulo**  **Entidades**                         **Onde está
                                                             neste
                                                             documento**

  **Processos e        Cad_Processo, \_Parte, \_Advogado;    *Seção 4*
  contencioso (J-02,   Mov_Processo_Juizo, \_Andamento,      
  V-12)**              \_Pericia (com \_Fase, \_Profissional 
                       e \_Quesito), \_Prognostico,          
                       \_Deposito_Garantia,                  
                       \_Deposito_Movimento, \_Suspensao     

  **Societário e       Cad_Empresa_Capital_Social;           *Seção 6*
  distribuição de      Mov_Ato_Societario;                   
  lucros (J-05,        Cad_Distribuicao_Lucro_Parametro;     
  V-28)**              Mov_Distribuicao_Lucro, \_Socio,      
                       \_Pagamento                           

  **LGPD (J-03)**      Cad_Lgpd_Parametro,                   *Seção 7*
                       Cad_Lgpd_Tratamento;                  
                       Mov_Lgpd_Consentimento,               
                       \_Solicitacao_Titular, \_Incidente    

  **Certificados e     Cad_Certificado_Digital, \_Uso;       *Seção 8*
  procurações (J-04)** Cad_Procuracao, \_Poder               

  **Fica na Fase 0**   Cad_Empresa_Socio,                    *Seções 5 e
                       Cad_Empresa_Responsavel,              6*
                       Cad_Usuario_Escopo,                   
                       Cad_Dado_Sensivel,                    
                       Mov_Acesso_Dado_Sensivel              

  **Fica em Gestão de  Garantias, penalidades e campos       *Seção 9*
  Contratos**          jurídicos do contrato                 
  -------------------- ------------------------------------- -------------

O novo documento leva a mesma estrutura dos demais: função e dados
juntos, entidade por entidade. Ele nasce na revisão 1, junto com a
consolidação deste bloco.

4\. Processos e Contencioso (J-02, V-12)

Um cadastro único de processos, judiciais e administrativos, que serve a
todos os módulos. Substitui Cad_Rh_Processo_Administrativo_Judicial, que
só existia para o eSocial, e dá ao GED, à Reinf, à apuração de IRPJ e
CSLL e ao trabalhista um lugar comum para apontar.

4.1. O processo, as partes e os advogados

Cad_Processo

Nova. O processo judicial ou administrativo. A numeração segue a
Resolução CNJ 65/2008 (20 dígitos, NNNNNNN-DD.AAAA.J.TR.OOOO, dígito
verificador módulo 97) nos processos judiciais, o NUP de 17 dígitos nos
administrativos federais, e livre nos demais.

*Vigência: sim --- objeto, valor da causa, situação e responsável mudam;
o número e a empresa não (identidade).*

  --------------------------------- ---------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**              **Descrição / regra**

  **ID_Processo**                   *identificador*              ---

  **ID_Processo_Versao**            *identificador da versão*    Chave primária da versão --- mestre
                                                                 referenciado (Fase 0, seção 2).

  **ID_Empresa**                    *referência (Cad_Empresa)    Empresa do grupo que é parte.
                                    --- identidade*              

  **Formato_Numero**                *enumeração {cnj, nup,       Diz como validar Numero_Processo.
                                    outro} --- identidade*       

  **Numero_Processo**               *código (30) --- identidade* Só dígitos ou caracteres, sem máscara.
                                                                 cnj: 20 dígitos com dígito verificador
                                                                 módulo 97 validado; nup: 17 dígitos.
                                                                 Substitui o campo de 21 posições de
                                                                 Folha & RH, que não cabia no padrão do
                                                                 CNJ.

  **Tipo_Processo**                 *enumeração {judicial,       Alimenta o tipo de processo do S-1070 e
                                    administrativo, arbitral}*   do R-1070 (judicial ou administrativo).

  **ID_Area_Processo**              *referência                  trabalhista, tributario, civel,
                                    (Cad_Classe_Sistema, domínio consumidor, ambiental, previdenciario,
                                    = area_processo)*            familia, societario, regulatorio, outro.
                                                                 "familia" cobre a pensão alimentícia.

  **Polo_Empresa**                  *enumeração {ativo, passivo, ---
                                    terceiro_interessado}*       

  **Data_Distribuicao**             *data, opcional*             Distribuição inicial. Onde o processo
                                                                 tramita em cada momento está em
                                                                 Mov_Processo_Juizo (seção 4.2).

  **Valor_Causa**                   *número, opcional*           ---

  **Objeto**                        *texto*                      Resumo do que se discute.

  **Situacao**                      *enumeração {em_andamento,   ---
                                    suspenso,                    
                                    arquivado_provisoriamente,   
                                    encerrado}*                  

  **Data_Encerramento**             *data, opcional*             ---

  **Sigiloso**                      *booleano*                   Processo em segredo de justiça: exige a
                                                                 permissão "ver dado sensível".

  **ID_Processo_Principal**         *referência (Cad_Processo,   Recurso, apenso ou execução ligados ao
                                    autorreferência, opcional)*  processo de origem. Recurso com número
                                                                 novo é processo novo apontando para o
                                                                 principal.

  **ID_Participante_Responsavel**   *referência                  Responsável interno pelo acompanhamento.
                                    (Cad_Participante,           
                                    opcional)*                   

  **Vigencia_Inicio**               *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*                       Último dia em que esta versão vale
                                                                 (inclusive). Sempre preenchida:
                                                                 31/12/9999 quando o fim é indefinido
                                                                 (versão vigente).

  **Motivo_Vigencia**               *texto, opcional*            Por que esta versão foi criada.
  --------------------------------- ---------------------------- ----------------------------------------

Cad_Processo_Parte

Nova. Quem é parte no processo, além da própria empresa.

*Vigência: sim --- a parte entra e sai do processo.*

  ------------------------- ---------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**        **Descrição / regra**

  **ID_Processo_Parte**     *identificador*        ---

  **ID_Processo**           *referência            ---
                            (Cad_Processo)*        

  **ID_Participante**       *referência            ---
                            (Cad_Participante)*    

  **ID_Papel_Processual**   *referência            autor, reu, litisconsorte,
                            (Cad_Classe_Sistema,   terceiro_interessado, assistente,
                            domínio =              perito, testemunha.
                            papel_processual)*     

  **Polo**                  *enumeração {ativo,    ---
                            passivo, neutro}*      

  **Parte_Do_Grupo**        *booleano*             Verdadeiro quando a parte é empresa do
                                                   grupo (Cad_Grupo_Economico).

  **Vigencia_Inicio**       *data*                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                 Último dia em que esta versão vale
                                                   (inclusive). Sempre preenchida:
                                                   31/12/9999 quando o fim é indefinido
                                                   (versão vigente).

  **Motivo_Vigencia**       *texto, opcional*      Por que esta versão foi criada.
  ------------------------- ---------------------- ----------------------------------------

Cad_Processo_Advogado

Nova. Advogado ou escritório que atua no processo.

*Vigência: sim --- troca de patrono.*

  ---------------------------- ----------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**         **Descrição / regra**

  **ID_Processo_Advogado**     *identificador*         ---

  **ID_Processo**              *referência             ---
                               (Cad_Processo)*         

  **ID_Participante**          *referência             Advogado (pessoa física) ou escritório
                               (Cad_Participante)*     (pessoa jurídica).

  **Tipo_Atuacao**             *enumeração {interno,   ---
                               escritorio_externo,     
                               correspondente}*        

  **Numero_Oab**               *código (até 10),       ---
                               opcional*               

  **ID_Estado_Oab**            *referência             Seccional da OAB.
                               (Cad_Estado, opcional)* 

  **ID_Procuracao**            *referência             Procuração que lhe dá poderes neste
                               (Cad_Procuracao,        processo (seção 8).
                               opcional)*              

  **ID_Contrato_Honorarios**   *referência             Contrato de honorários, se houver.
                               (Cad_Gestao_Contrato,   
                               opcional)*              

  **Vigencia_Inicio**          *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                  Último dia em que esta versão vale
                                                       (inclusive). Sempre preenchida:
                                                       31/12/9999 quando o fim é indefinido
                                                       (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*       Por que esta versão foi criada.
  ---------------------------- ----------------------- ----------------------------------------

4.2. Juízo e movimentação, andamentos, prazos e prognóstico (CPC 25)

Mov_Processo_Juizo

Nova. Onde o processo tramita, com o histórico da movimentação. O
processo pode nascer numa vara e ser transferido para outra
(redistribuição, declínio de competência), ou subir para outra instância
em recurso; cada passagem é uma linha, e a vigente é a que cobre a data.
O tribunal, a vara e a classe processual saíram de Cad_Processo para cá,
porque mudam a cada movimentação.

*Vigência: sim --- a vigência é o período em que o processo esteve
naquele juízo. Regra de integridade: no mesmo processo, um único juízo
por data, sem buracos entre a distribuição e o encerramento.*

  -------------------------- --------------------------- ----------------------------------------
  **Campo**                  **Tipo lógico**             **Descrição / regra**

  **ID_Juizo**               *identificador*             ---

  **ID_Processo**            *referência (Cad_Processo)* ---

  **Instancia**              *enumeração {primeiro_grau, ---
                             segundo_grau,               
                             tribunal_superior,          
                             supremo_tribunal_federal,   
                             administrativa}*            

  **ID_Tribunal**            *referência                 Órgão do Judiciário (segmento e tribunal
                             (Cad_Classe_Sistema,        do número CNJ), ou o órgão
                             domínio =                   administrativo. Domínio, com a carga da
                             orgao_judicial_cnj,         tabela do CNJ.
                             opcional)*                  

  **ID_Estado**              *referência (Cad_Estado,    UF da vara ou do órgão.
                             opcional)*                  

  **ID_Municipio**           *referência (Cad_Municipio, Comarca ou município da vara.
                             opcional)*                  

  **Identificador_Vara**     *código (até 4), opcional*  Código da vara ou do órgão julgador
                                                         (idVara do eSocial).

  **Nome_Vara_Ou_Orgao**     *texto, opcional*           Ex.: "3ª Vara do Trabalho de Sorocaba",
                                                         "2ª Turma".

  **ID_Classe_Processual**   *referência                 Classe na instância, da Tabela
                             (Cad_Classe_Sistema,        Processual Unificada. Muda quando o
                             domínio =                   processo sobe em recurso.
                             classe_processual_cnj,      
                             opcional)*                  

  **Motivo_Movimentacao**    *enumeração                 Por que o processo passou a tramitar
                             {distribuicao_inicial,      aqui. A primeira linha é sempre
                             redistribuicao,             distribuicao_inicial.
                             declinio_competencia,       
                             remessa_em_recurso,         
                             retorno_do_recurso, outro}* 

  **ID_Juizo_Anterior**      *referência                 De onde veio. Vazio na distribuição
                             (Mov_Processo_Juizo,        inicial.
                             autorreferência, opcional)* 

  **ID_Andamento_Origem**    *referência                 O andamento que registrou a remessa ou a
                             (Mov_Processo_Andamento,    redistribuição.
                             opcional)*                  

  **Numero_No_Orgao**        *código (30), opcional*     Número do processo no órgão de destino,
                                                         quando o recurso recebe numeração
                                                         própria. O número de Cad_Processo é o de
                                                         origem.

  **Vigencia_Inicio**        *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**           *data*                      Último dia em que esta versão vale
                                                         (inclusive). Sempre preenchida:
                                                         31/12/9999 quando o fim é indefinido
                                                         (versão vigente).

  **Motivo_Vigencia**        *texto, opcional*           Por que esta versão foi criada.
  -------------------------- --------------------------- ----------------------------------------

Mov_Processo_Andamento

Nova. Cada movimento do processo e cada prazo que ele cria.

*Vigência: não --- registra um evento.*

  --------------------------------------- --------------------------- ----------------------------------------
  **Campo**                               **Tipo lógico**             **Descrição / regra**

  **ID_Andamento**                        *identificador*             ---

  **ID_Processo**                         *referência (Cad_Processo)* ---

  **Data_Hora_Andamento**                 *data/hora*                 ---

  **ID_Tipo_Andamento**                   *referência                 Movimentos mais usados da TPU do CNJ.
                                          (Cad_Classe_Sistema,        
                                          domínio =                   
                                          tipo_andamento_processo)*   

  **Descricao**                           *texto*                     ---

  **ID_Documento**                        *referência (Cad_Documento, Peça, decisão ou publicação guardada no
                                          opcional)*                  GED.

  **ID_Pericia**                          *referência                 Preenchido quando o andamento trata de
                                          (Mov_Processo_Pericia,      uma perícia (seção 4.7).
                                          opcional)*                  

  **Origem_Andamento**                    *enumeração {manual,        ---
                                          publicacao,                 
                                          integracao_tribunal}*       

  **Data_Prazo_Fatal**                    *data, opcional*            Preenchida quando o andamento abre um
                                                                      prazo.

  **Data_Prazo_Cumprido**                 *data, opcional*            ---

  **ID_Participante_Responsavel_Prazo**   *referência                 ---
                                          (Cad_Participante,          
                                          opcional)*                  
  --------------------------------------- --------------------------- ----------------------------------------

Mov_Processo_Prognostico

Nova. Avaliação do risco de perda, pelo CPC 25, e a decisão da empresa
sobre o tratamento contábil. O sistema sugere pelo CPC 25 (provável:
provisão; possível: divulgação em nota explicativa; remoto: nada), mas
quem decide é a empresa. Só uma avaliação vale por vez (a janela de
vigência não se sobrepõe).

*Vigência: sim --- o prognóstico e o valor estimado mudam ao longo do
processo; o histórico responde à auditoria.*

  ------------------------------- --------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**             **Descrição / regra**

  **ID_Prognostico**              *identificador*             ---

  **ID_Processo**                 *referência (Cad_Processo)* ---

  **Data_Avaliacao**              *data*                      ---

  **ID_Participante_Avaliador**   *referência                 Advogado interno ou externo que emitiu o
                                  (Cad_Participante)*         parecer.

  **Classificacao_Risco**         *enumeração {provavel,      ---
                                  possivel, remoto}*          

  **Valor_Estimado_Perda**        *número, opcional*          ---

  **Base_Estimativa**             *enumeração {laudo_externo, ---
                                  avaliacao_interna,          
                                  valor_causa,                
                                  calculo_pericial, outro}*   

  **Fundamentacao**               *texto*                     ---

  **Tratamento_Sugerido**         *enumeração {provisionar,   Calculado e armazenado pelo CPC 25 a
                                  divulgar_sem_provisao,      partir de Classificacao_Risco: provável
                                  sem_registro}*              = provisionar; possível =
                                                              divulgar_sem_provisao; remoto =
                                                              sem_registro.

  **Tratamento_Contabil**         *enumeração {provisionar,   A decisão da empresa. Começa igual à
                                  divulgar_sem_provisao,      sugestão e pode ser mudada por quem tem
                                  sem_registro}*              alçada.

  **Justificativa_Tratamento**    *texto, opcional*           Obrigatória quando Tratamento_Contabil
                                                              difere de Tratamento_Sugerido. O
                                                              contador e o auditor leem essa
                                                              justificativa; a divergência do CPC 25
                                                              fica visível no relatório de
                                                              contingências.

  **Valor_Provisionado**          *número*                    Igual a Valor_Estimado_Perda quando
                                                              Tratamento_Contabil = provisionar; zero
                                                              nos demais.

  **Valor_Divulgado**             *número*                    Valor a divulgar em nota explicativa
                                                              quando Tratamento_Contabil =
                                                              divulgar_sem_provisao.

  **ID_Lote**                     *referência                 Lançamento da diferença de provisão
                                  (Mov_Lote_Lancamento,       contra a avaliação anterior.
                                  opcional)*                  

  **ID_Instancia_Aprovacao**      *referência                 Mudança de classificação ou de valor
                                  (Mov_Aprovacao_Instancia,   acima do limite da régua de aprovação da
                                  opcional)*                  Fase 0 exige aprovação.

  **Vigencia_Inicio**             *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                *data*                      Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**             *texto, opcional*           Por que esta versão foi criada.
  ------------------------------- --------------------------- ----------------------------------------

Como a provisão sai: a provisão nasce da decisão da empresa
(Tratamento_Contabil), e não da classificação de risco isolada. Quando a
nova avaliação aumenta o valor provisionado, o lote sai com Origem_Tipo
= provisao_contingencia; quando diminui ou muda para possível ou remoto,
com reversao_provisao_contingencia; a atualização monetária e os juros
da provisão saem como atualizacao_provisao_contingencia. Os três valores
são novos em Mov_Lote_Lancamento.Origem_Tipo. O contador escolhe as
contas de resultado e de passivo no Motor de Regras, como nas demais
provisões da Fase 0; o Jurídico não conhece plano de contas.

4.3. Depósitos judiciais e garantias

Mov_Processo_Deposito_Garantia

Nova. Depósito judicial ou recursal e qualquer garantia oferecida ou
tomada no processo (seguro-garantia, carta de fiança, penhora, bloqueio,
caução). Quando o depósito é integral e suspende a exigibilidade de
tributo, é Mov_Processo_Suspensao que aponta para ele.

*Vigência: não --- o saldo e as mudanças estão em
Mov_Processo_Deposito_Movimento.*

  ----------------------------- ---------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**        **Descrição / regra**

  **ID_Deposito_Garantia**      *identificador*        ---

  **ID_Processo**               *referência            ---
                                (Cad_Processo)*        

  **Tipo_Garantia**             *enumeração            ---
                                {deposito_judicial,    
                                deposito_recursal,     
                                seguro_garantia,       
                                carta_fianca, penhora, 
                                bloqueio_judicial,     
                                caucao, outro}*        

  **Data_Constituicao**         *data*                 ---

  **Valor_Original**            *número*               ---

  **Data_Vencimento**           *data, opcional*       Apólice ou fiança com prazo.

  **ID_Participante_Emissor**   *referência            Seguradora ou banco.
                                (Cad_Participante,     
                                opcional)*             

  **Numero_Documento**          *código (40),          Guia, apólice ou carta de fiança.
                                opcional*              

  **ID_Conta_Bancaria**         *referência            Conta judicial ou conta debitada.
                                (Cad_Conta_Bancaria,   
                                opcional)*             

  **ID_Baixa**                  *referência            Pagamento que originou o depósito,
                                (Mov_Titulo_Baixa,     quando passou por Contas a Pagar.
                                opcional)*             

  **ID_Documento**              *referência            ---
                                (Cad_Documento,        
                                opcional)*             

  **Situacao**                  *enumeração {vigente,  ---
                                levantado,             
                                convertido_em_renda,   
                                substituido,           
                                expirado}*             

  **Data_Encerramento**         *data, opcional*       ---
  ----------------------------- ---------------------- ----------------------------------------

Mov_Processo_Deposito_Movimento

Nova. Cada movimento do depósito, que gera lançamento contábil próprio.

*Vigência: não.*

  --------------------------- ----------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                     **Descrição / regra**

  **ID_Deposito_Movimento**   *identificador*                     ---

  **ID_Deposito_Garantia**    *referência                         ---
                              (Mov_Processo_Deposito_Garantia)*   

  **Tipo_Movimento**          *enumeração {constituicao,          ---
                              complemento, atualizacao,           
                              levantamento, conversao_em_renda}*  

  **Data_Movimento**          *data*                              ---

  **Valor**                   *número*                            ---

  **ID_Lote**                 *referência (Mov_Lote_Lancamento,   Origem_Tipo = deposito_judicial
                              opcional)*                          (constituição e complemento),
                                                                  atualizacao_deposito_judicial ou
                                                                  levantamento_deposito_judicial
                                                                  (levantamento e conversão em renda).
  --------------------------- ----------------------------------- ----------------------------------------

4.4. Substituições e vínculos com os demais módulos

  ---------------------------------------------------- ------------------------------------- ----------------
  **Onde**                                             **Mudança**                           **Módulo**

  **Cad_Rh_Processo_Administrativo_Judicial (Folha &   Aposentada. Vira parágrafo histórico. *Folha & RH*
  RH)**                                                O número passa para Cad_Processo, e o 
                                                       código de suspensão do eSocial passa  
                                                       para Mov_Processo_Suspensao.          

  **Cad_Rh_Pensao_Alimenticia.ID_Processo_Judicial**   Passa a apontar para Cad_Processo     *Folha & RH*
                                                       (área família ou civil).              

  **Mov_Rh_Processo_Disciplinar.ID_Processo**          Renomeado para                        *Folha & RH*
                                                       ID_Processo_Disciplinar: o nome hoje  
                                                       colide com a chave de Cad_Processo    
                                                       (seção 10). É sindicância ou PAD      
                                                       interno, não contencioso.             

  **Cad_Documento_Retencao.Sob_Processo_Judicial**     Campo booleano sai; entra ID_Processo *Fase 0*
                                                       (opcional). O sistema calcula a       
                                                       guarda suspensa enquanto o processo   
                                                       estiver em andamento ou suspenso,     
                                                       judicial ou administrativo (V-12).    

  **Mov_Titulo_Retencao**                              Ganha ID_Processo_Suspensao           *Contabilidade &
                                                       (opcional) e Valor_Suspenso           Fiscal*
                                                       (opcional) para a retenção suspensa   
                                                       por decisão (R-1070, R-4010, R-4020). 
                                                       Cno passa de 12 para 30 posições,     
                                                       igual ao código da obra decidido no   
                                                       Bloco 2.                              

  **Mov_Apuracao_Irpj_Csll**                           Ganha ID_Processo_Suspensao           *Contabilidade &
                                                       (opcional) e Valor_Suspenso           Fiscal*
                                                       (opcional): parte do tributo com      
                                                       exigibilidade suspensa, como a do     
                                                       acréscimo da LC 224/2025 sob liminar. 

  **Mov_Lote_Lancamento.Origem_Tipo**                  Novos valores: provisao_contingencia, *Fase 0*
                                                       reversao_provisao_contingencia,       
                                                       atualizacao_provisao_contingencia,    
                                                       deposito_judicial,                    
                                                       atualizacao_deposito_judicial,        
                                                       levantamento_deposito_judicial,       
                                                       distribuicao_lucro e                  
                                                       juros_capital_proprio.                

  **Mov_Titulo.Origem_Tipo**                           Novos valores: processo_judicial      *Contas a
                                                       (condenação, acordo, custas e         Pagar/Receber*
                                                       honorários pagos),                    
                                                       processo_trabalhista e                
                                                       distribuicao_lucro.                   

  **Cad_Bloco_Fechamento**                             Novo bloco "juridico": trava criação  *Fase 0*
                                                       e alteração de prognóstico, movimento 
                                                       de depósito e deliberação de          
                                                       distribuição de lucros em competência 
                                                       fechada.                              
  ---------------------------------------------------- ------------------------------------- ----------------

4.5. Suspensão de exigibilidade (S-1070, R-1070, LC 224)

O processo pode suspender a cobrança de um tributo por liminar,
depósito, tutela ou sentença (CTN art. 151). O eSocial (S-1070) e a
Reinf (R-1070) pedem que essa suspensão seja cadastrada antes de ser
usada na declaração. Uma entidade só serve às duas obrigações e aos usos
internos: a retenção, o estabelecimento do eSocial, a lotação, a
apuração de IRPJ e CSLL. É a peça que liga o processo à tributação. As
liminares contra a LC 224/2025 usam o mesmo caminho: o Tribunal Regional
Federal decide caso a caso e há ações diretas de inconstitucionalidade
pendentes (7936 e 7982; resultado não confirmado), então o sistema
guarda a decisão e o efeito de cada empresa, sem assumir qual lado
vence.

Mov_Processo_Suspensao

Nova. Uma suspensão de exigibilidade que um processo concede sobre um
tributo ou contribuição. A vigência é a da eficácia da decisão.

*Vigência: sim --- a liminar vale de uma data a outra; cassação ou
revogação encerra a vigência. O envio ao eSocial e à Reinf fica em
Mov_Esocial_Evento e no evento da Reinf.*

  ----------------------------- ---------------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**                    **Descrição / regra**

  **ID_Processo_Suspensao**     *identificador*                    ---

  **ID_Processo**               *referência (Cad_Processo)*        ---

  **ID_Indicativo_Suspensao**   *referência (Cad_Classe_Sistema,   indSusp: liminar, depósito, tutela
                                domínio =                          antecipada, sentença, acórdão e demais
                                codigo_suspensao_esocial)*         valores (01 a 13, 90 e 92). Mesmo
                                                                   domínio já existente; a igualdade da
                                                                   lista entre eSocial e Reinf não foi
                                                                   confirmada.

  **Codigo_Suspensao**          *código (14), opcional*            codSusp: número da decisão, do depósito
                                                                   ou do ato que suspende.

  **Data_Decisao**              *data*                             dtDecisao.

  **Deposito_Integral**         *booleano*                         indDeposito.

  **ID_Deposito_Garantia**      *referência                        O depósito que sustenta a suspensão.
                                (Mov_Processo_Deposito_Garantia,   
                                opcional)*                         

  **ID_Imposto**                *referência (Cad_Imposto,          Tributo ou contribuição que a decisão
                                opcional)*                         alcança.

  **Abrangencia**               *enumeração                        Escopo da decisão dentro do tributo.
                                {contribuicao_previdenciaria, rat, 
                                fap, terceiros, irrf_retencao,     
                                pis_cofins, irpj_csll,             
                                acrescimo_lc_224, outra}*          

  **Situacao_Eficacia**         *enumeração {vigente, cassada,     ---
                                revogada, transitada_em_julgado}*  

  **Observacao**                *texto, opcional*                  ---

  **Vigencia_Inicio**           *data*                             Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                             Último dia em que esta versão vale
                                                                   (inclusive). Sempre preenchida:
                                                                   31/12/9999 quando o fim é indefinido
                                                                   (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*                  Por que esta versão foi criada.
  ----------------------------- ---------------------------------- ----------------------------------------

4.6. Decisão da empresa sobre o risco: o acréscimo da LC 224

Requisito de Alberto: o sistema considera sempre a majoração da LC
224/2025 no cálculo, e a empresa decide se cumpre ou assume o risco,
porque o assunto está na Justiça e não há clareza. Ou seja, a apuração
de IRPJ e CSLL calcula os dois valores (com e sem o acréscimo), e as
escolhas ficam com a empresa: pagar ou não pagar, depositar em juízo ou
não, lançar provisão ou não. Cada uma é uma decisão registrada, aprovada
e rastreável. O mesmo desenho serve depois para outra matéria
contestada, porque a abrangência é um domínio.

Mov_Apuracao_Decisao_Risco

Nova (Contabilidade & Fiscal, referenciando o Jurídico). A decisão da
empresa, por apuração e por matéria contestada, de recolher ou não o
valor em discussão.

*Vigência: não --- a mudança de decisão (por decisão judicial nova, por
exemplo) é outro registro, que substitui o anterior na apuração
retificadora.*

  ------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                    **Descrição / regra**

  **ID_Decisao_Risco**           *identificador*                    ---

  **ID_Apuracao_Irpj**           *referência                        ---
                                 (Mov_Apuracao_Irpj_Csll)*          

  **ID_Abrangencia_Risco**       *referência (Cad_Classe_Sistema,   acrescimo_lc_224 na carga inicial.
                                 domínio =                          Outras matérias contestadas entram como
                                 abrangencia_risco_fiscal)*         novo valor do domínio.

  **Valor_Com_Majoracao**        *número*                           Tributo calculado considerando a
                                                                    majoração. Calculado e armazenado.

  **Valor_Sem_Majoracao**        *número*                           Tributo calculado sem a majoração.
                                                                    Calculado e armazenado.

  **Valor_Em_Discussao**         *número*                           Diferença entre os dois. Calculado e
                                                                    armazenado.

  **Decisao_Recolhimento**       *enumeração {recolher,             recolher: paga a majoração.
                                 nao_recolher}*                     nao_recolher: a empresa não paga o valor
                                                                    em discussão.

  **ID_Processo_Suspensao**      *referência                        Decisão judicial que ampara o não
                                 (Mov_Processo_Suspensao,           recolhimento, quando existe (liminar,
                                 opcional)*                         depósito). Sem ela, o não recolhimento é
                                                                    risco assumido pela empresa.

  **Deposita_Em_Juizo**          *booleano*                         A empresa decide se deposita o valor em
                                                                    juízo. Vale com ou sem processo
                                                                    suspendendo a exigibilidade; o depósito
                                                                    integral é o que a suspende quando não
                                                                    há liminar.

  **ID_Deposito_Garantia**       *referência                        Obrigatório quando Deposita_Em_Juizo.
                                 (Mov_Processo_Deposito_Garantia,   
                                 opcional)*                         

  **ID_Prognostico**             *referência                        Avaliação de risco e decisão de
                                 (Mov_Processo_Prognostico,         provisionar, divulgar ou nada registrar
                                 opcional)*                         (seção 4.2). Obrigatória em
                                                                    nao_recolher: é ali que a empresa decide
                                                                    se lança provisão.

  **Valor_Nao_Recolhido**        *número*                           Parte de Valor_Em_Discussao que a
                                                                    empresa decidiu não pagar. Alimenta
                                                                    Mov_Apuracao_Irpj_Csll.Valor_Suspenso
                                                                    quando amparado.

  **Valor_Encargos_Estimados**   *número, opcional*                 Multa e juros que incidiriam se a
                                                                    empresa perder, para dimensionar o
                                                                    risco.

  **Justificativa**              *texto*                            Por que a empresa decidiu assim.

  **ID_Participante_Decisor**    *referência (Cad_Participante)*    ---

  **ID_Instancia_Aprovacao**     *referência                        A decisão passa pela régua de aprovação
                                 (Mov_Aprovacao_Instancia)*         da Fase 0, por faixa de
                                                                    Valor_Em_Discussao.

  **Data_Decisao**               *data*                             ---

  **ID_Titulo**                  *referência (Mov_Titulo,           Guia do valor recolhido.
                                 opcional)*                         
  ------------------------------ ---------------------------------- ----------------------------------------

Regras: enquanto houver valor em discussão sem decisão registrada, a
apuração fica com pendência e não pode ser confirmada (Status =
confirmada); o cálculo do LALUR e da ECF continua com a majoração, e o
valor não recolhido aparece como tributo devido não pago; se a empresa
decidir provisionar, o lançamento sai pelo prognóstico
(provisao_contingencia) e é revertido se ela ganhar
(reversao_provisao_contingencia); se decidir depositar, o depósito e
seus movimentos seguem a seção 4.3 e o valor sai do caixa para a conta
de depósito. O sistema sugere o tratamento pelo CPC 25, mas não impõe:
mostra os dois valores, o encargo estimado e o prognóstico vigente do
processo, quando existir, e registra o que a empresa decidiu, com
justificativa quando diverge da sugestão. mostra os dois valores, o
encargo estimado e o prognóstico vigente do processo, quando existir, e
registra o que a empresa decidiu. O resultado final das ADIs 7936 e 7982
e a divergência entre os tribunais regionais não alteram a estrutura.

4.7. Perícia: acompanhamento, perito, assistentes técnicos e fase

Requisito de Alberto: o processo pode passar por perícia, e o sistema
acompanha a perícia --- quem é o perito, quem são os assistentes
técnicos e em que momento ela está. O rito segue a prova pericial do
Código de Processo Civil (arts. 464 a 480): o juízo determina, nomeia o
perito, fixa honorários, as partes indicam assistentes técnicos e
apresentam quesitos, há a diligência, o laudo e a manifestação das
partes sobre ele. A fase atual é sempre a última do histórico de fases,
e a data do laudo aciona a reavaliação do prognóstico (seção 4.2).

Mov_Processo_Pericia

Nova. Uma perícia dentro de um processo. Um processo pode ter mais de
uma (contábil e médica, por exemplo).

*Vigência: não --- o andamento da perícia está em
Mov_Processo_Pericia_Fase.*

  -------------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                    **Descrição / regra**

  **ID_Pericia**                         *identificador*                    ---

  **ID_Processo**                        *referência (Cad_Processo)*        ---

  **ID_Juizo**                           *referência (Mov_Processo_Juizo,   O juízo que determinou a perícia.
                                         opcional)*                         

  **ID_Tipo_Pericia**                    *referência (Cad_Classe_Sistema,   contabil, medica, engenharia,
                                         domínio = tipo_pericia)*           insalubridade_periculosidade,
                                                                            grafotecnica, informatica_forense,
                                                                            avaliacao_de_bens, outra.

  **Objeto**                             *texto*                            O que o juízo mandou periciar.

  **Requerente**                         *enumeração {mlegate,              ---
                                         parte_contraria, juizo_de_oficio}* 

  **Data_Determinacao**                  *data*                             ---

  **Responsavel_Honorarios**             *enumeração {mlegate,              ---
                                         parte_contraria, dividido,         
                                         justica_gratuita}*                 

  **Valor_Honorarios_Proposto**          *número, opcional*                 Proposta do perito.

  **Valor_Honorarios_Fixado**            *número, opcional*                 Valor arbitrado pelo juízo.

  **ID_Deposito_Garantia**               *referência                        Depósito dos honorários, quando a
                                         (Mov_Processo_Deposito_Garantia,   Mlegate é a responsável.
                                         opcional)*                         

  **ID_Titulo_Honorarios**               *referência (Mov_Titulo,           Título a pagar dos honorários
                                         opcional)*                         (Origem_Tipo = processo_judicial).

  **ID_Fase_Atual**                      *referência (Cad_Classe_Sistema,   Calculada e armazenada: a última fase de
                                         domínio = fase_pericia)*           Mov_Processo_Pericia_Fase.

  **Data_Prazo_Proxima_Etapa**           *data, opcional*                   Calculada e armazenada a partir do prazo
                                                                            da última fase. Alimenta o aviso de
                                                                            prazo da Fase 0.

  **Data_Laudo**                         *data, opcional*                   ---

  **ID_Documento_Laudo**                 *referência (Cad_Documento,        Laudo no GED. Em perícia médica ou de
                                         opcional)*                         insalubridade, a classe do documento é
                                                                            sensível (seção 5.2).

  **Resultado_Laudo**                    *enumeração {pendente, favoravel,  Do ponto de vista da Mlegate.
                                         parcialmente_favoravel,            
                                         desfavoravel}*                     

  **Valor_Apurado_Laudo**                *número, opcional*                 Valor que o laudo apura. Serve de base
                                                                            ao prognóstico (Base_Estimativa =
                                                                            calculo_pericial).

  **Reavaliacao_Prognostico_Pendente**   *booleano*                         Calculado e armazenado: verdadeiro
                                                                            quando há laudo e nenhuma avaliação de
                                                                            Mov_Processo_Prognostico posterior à
                                                                            data do laudo.

  **ID_Ambiente_Trabalho**               *referência                        Na perícia de insalubridade ou
                                         (Cad_Rh_Ambiente_Trabalho,         periculosidade, o ambiente periciado.
                                         opcional)*                         
  -------------------------------------- ---------------------------------- ----------------------------------------

Mov_Processo_Pericia_Fase

Nova. O histórico das fases da perícia: em que momento ela se encontra e
por onde passou.

*Vigência: não --- registra um evento.*

  --------------------------------- -------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**            **Descrição / regra**

  **ID_Pericia_Fase**               *identificador*            ---

  **ID_Pericia**                    *referência                ---
                                    (Mov_Processo_Pericia)*    

  **ID_Fase_Pericia**               *referência                determinada, perito_nomeado,
                                    (Cad_Classe_Sistema,       proposta_de_honorarios,
                                    domínio = fase_pericia)*   honorarios_fixados,
                                                               honorarios_depositados,
                                                               assistentes_e_quesitos_indicados,
                                                               diligencia_agendada,
                                                               diligencia_realizada, laudo_entregue,
                                                               manifestacao_sobre_laudo,
                                                               esclarecimentos_solicitados,
                                                               laudo_complementar, encerrada,
                                                               cancelada. A lista é do sistema, e não
                                                               oficial, e acompanha o rito; os códigos
                                                               são numerados na ordem usual (10, 20,
                                                               30...), mas a perícia pode pular ou
                                                               repetir fases.

  **Data_Hora_Fase**                *data/hora*                ---

  **Data_Prazo**                    *data, opcional*           Prazo da etapa seguinte, quando a fase
                                                               abre um.

  **ID_Andamento_Origem**           *referência                O andamento do processo que registrou a
                                    (Mov_Processo_Andamento,   fase.
                                    opcional)*                 

  **ID_Participante_Responsavel**   *referência                Quem na Mlegate acompanha a etapa.
                                    (Cad_Participante,         
                                    opcional)*                 

  **Observacao**                    *texto, opcional*          ---
  --------------------------------- -------------------------- ----------------------------------------

Mov_Processo_Pericia_Profissional

Nova. O perito e os assistentes técnicos da perícia. Os dados de contato
saem de Cad_Participante; o registro no conselho profissional fica aqui.

*Vigência: sim --- a substituição do perito ou do assistente é uma nova
versão, com o motivo.*

  -------------------------------------- -------------------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**                        **Descrição / regra**

  **ID_Pericia_Profissional**            *identificador*                        ---

  **ID_Pericia**                         *referência (Mov_Processo_Pericia)*    ---

  **ID_Participante**                    *referência (Cad_Participante)*        Pessoa física ou empresa.

  **Papel**                              *enumeração {perito_judicial,          ---
                                         assistente_tecnico_mlegate,            
                                         assistente_tecnico_parte_contraria}*   

  **ID_Conselho_Profissional**           *referência (Cad_Classe_Sistema,       CRC, CREA, CRM, CORECON, CAU e outros.
                                         domínio = conselho_profissional,       
                                         opcional)*                             

  **Numero_Registro**                    *código (20), opcional*                ---

  **ID_Estado_Registro**                 *referência (Cad_Estado, opcional)*    ---

  **Especialidade**                      *texto, opcional*                      ---

  **Data_Indicacao**                     *data*                                 Nomeação do perito ou indicação do
                                                                                assistente.

  **Data_Fim**                           *data, opcional*                       Substituição ou dispensa.

  **Impedimento_Ou_Suspeicao_Arguida**   *booleano*                             ---

  **Data_Arguicao**                      *data, opcional*                       ---

  **Resultado_Arguicao**                 *enumeração {pendente, acolhida,       ---
                                         rejeitada}, opcional*                  

  **Valor_Honorarios_Acordado**          *número, opcional*                     Só do assistente técnico da Mlegate.

  **ID_Contrato_Honorarios**             *referência (Cad_Gestao_Contrato,      ---
                                         opcional)*                             

  **Data_Parecer**                       *data, opcional*                       Parecer do assistente técnico sobre o
                                                                                laudo.

  **ID_Documento_Parecer**               *referência (Cad_Documento, opcional)* ---

  **Vigencia_Inicio**                    *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                       *data*                                 Último dia em que esta versão vale
                                                                                (inclusive). Sempre preenchida:
                                                                                31/12/9999 quando o fim é indefinido
                                                                                (versão vigente).

  **Motivo_Vigencia**                    *texto, opcional*                      Por que esta versão foi criada.
  -------------------------------------- -------------------------------------- ----------------------------------------

Mov_Processo_Pericia_Quesito

Nova. Os quesitos da perícia e as respostas do perito.

*Vigência: não.*

  --------------------- ------------------------- ----------------------------------------
  **Campo**             **Tipo lógico**           **Descrição / regra**

  **ID_Quesito**        *identificador*           ---

  **ID_Pericia**        *referência               ---
                        (Mov_Processo_Pericia)*   

  **Autoria**           *enumeração {mlegate,     ---
                        parte_contraria, juizo}*  

  **Numero_Quesito**    *número*                  ---

  **Texto_Quesito**     *texto*                   ---

  **Resposta_Perito**   *texto, opcional*         ---

  **Data_Resposta**     *data, opcional*          ---
  --------------------- ------------------------- ----------------------------------------

Ligações: Mov_Processo_Andamento ganha ID_Pericia (opcional), para o
andamento que trata da perícia; o pagamento dos honorários usa Contas a
Pagar e o depósito da seção 4.3; a mudança de fase que passa por laudo
entregue gera o aviso de reavaliação do prognóstico. O laudo em perícia
médica ou de insalubridade é dado de saúde: a classe de documento
correspondente é sensível.

5\. Escopo de Acesso, Dado Sensível e Validação de Dados Provisórios
(V-13, J-03)

5.1. Escopo genérico do usuário

Cada módulo criou a sua restrição de acesso: Estoque restringe por
local, produto e classificação; Folha & RH por filial, departamento e
área de RH; a régua de aprovação por valor de dimensão contábil. A
decisão de Alberto é um único cadastro genérico e a aposentadoria dos
três.

Cad_Usuario_Escopo

Nova (Fase 0). Restrição de dados por usuário: em cada módulo, o usuário
só enxerga ou só age sobre os registros dos tipos indicados.

*Vigência: sim --- o escopo muda com a função do usuário e o histórico
serve à auditoria de acesso.*

  ------------------------ ------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**           **Descrição / regra**

  **ID_Usuario_Escopo**    *identificador*           ---

  **ID_Usuario**           *referência               ---
                           (Cad_Usuario)*            

  **Modulo**               *texto*                   Mesmo valor de Cad_Permissao.Modulo.
                                                     "aprovacao" para as restrições da régua.

  **ID_Tipo_Restricao**    *referência               filial, departamento, area_rh,
                           (Cad_Classe_Sistema,      local_estoque, produto,
                           domínio =                 classificacao_produto,
                           tipo_restricao_escopo)*   valor_dimensao_contabil.

  **ID_Valor_Restricao**   *referência genérica*     Registro restringido, conforme o tipo (a
                                                     mesma técnica de
                                                     Cad_Estoque_Escopo_Usuario, que já usava
                                                     um identificador genérico).

  **ID_Aprovador**         *referência               Só nas restrições de aprovação: a
                           (Cad_Regua_Aprovador,     restrição vale para o aprovador daquela
                           opcional)*                faixa, e não para toda aprovação do
                                                     usuário. Ajuste ao que foi decidido,
                                                     aprovado por Alberto e explicado abaixo.

  **Vigencia_Inicio**      *data*                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                    Último dia em que esta versão vale
                                                     (inclusive). Sempre preenchida:
                                                     31/12/9999 quando o fim é indefinido
                                                     (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*         Por que esta versão foi criada.
  ------------------------ ------------------------- ----------------------------------------

Regra de combinação: linhas do mesmo tipo somam (o usuário vê a filial 1
ou a filial 2); linhas de tipos diferentes se cruzam (a filial 1 e o
departamento X). Usuário sem nenhuma linha de um tipo no módulo não tem
restrição desse tipo. Premissa aprovada por Alberto.

Ajuste ao decidido (aprovado por Alberto): Cad_Regua_Aprovador_Escopo
não é escopo do usuário, é escopo do aprovador de uma faixa (o mesmo
usuário pode aprovar dimensões diferentes em faixas diferentes). Por
isso o genérico ganha ID_Aprovador opcional. Sem esse campo, a migração
perderia a ligação com a faixa.

  -------------------------------- ------------------------------------- --------------
  **Entidade aposentada**          **Como migra**                        **Situação**

  **Cad_Estoque_Escopo_Usuario**   Tipo_Escopo → ID_Tipo_Restricao       *Aposentada*
                                   (local_estoque, produto,              
                                   classificacao_produto); ID_Escopo →   
                                   ID_Valor_Restricao; Modulo = estoque  

  **Cad_Rh_Escopo_Usuario**        ID_Filial, ID_Departamento,           *Aposentada*
                                   ID_Area_Rh → uma linha por valor      
                                   preenchido (filial, departamento,     
                                   area_rh); Modulo = folha_rh. Corrige  
                                   a falta de vigência da entidade       
                                   antiga.                               

  **Cad_Regua_Aprovador_Escopo**   ID_Aprovador → ID_Aprovador;          *Aposentada*
                                   ID_Valor_Dimensao →                   
                                   ID_Valor_Restricao                    
                                   (valor_dimensao_contabil); ID_Usuario 
                                   sai do participante do aprovador;     
                                   Modulo = aprovacao                    
  -------------------------------- ------------------------------------- --------------

As três aposentadas viram parágrafo histórico, o mesmo tratamento de
Cad_Estoque_Periodo_Custo_Medio e de Cad_ClassTrib, e deixam de aparecer
como entidades no modelo ER.

5.2. Cadastro de dado sensível e a permissão "ver dado sensível"

Dado sensível é o do art. 11 da LGPD: origem racial ou étnica, convicção
religiosa, opinião política, filiação sindical, saúde, vida sexual, dado
genético ou biométrico. O dicionário tem pouco dele hoje, e vai ter mais
(deficiência, atestados, ASO). O cadastro diz quais campos são
sensíveis; o sistema esconde o valor de quem não tem permissão e
registra quem viu.

Cad_Dado_Sensivel

Nova (Fase 0). Catálogo dos campos sensíveis do dicionário.

*Vigência: sim --- um campo passa a ser tratado como sensível a partir
de uma data.*

  ----------------------------- --------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**             **Descrição / regra**

  **ID_Dado_Sensivel**          *identificador*             ---

  **ID_Dado_Sensivel_Versao**   *identificador da versão*   Chave primária da versão --- mestre
                                                            referenciado.

  **Entidade**                  *texto --- identidade*      Nome da entidade, como no dicionário.

  **Campo**                     *texto --- identidade*      Nome do campo. "\*" quando a entidade
                                                            inteira é sensível (ex.:
                                                            Cad_Participante_Deficiencia).

  **ID_Categoria_Sensivel**     *referência                 origem_racial_etnica,
                                (Cad_Classe_Sistema,        convicao_religiosa, opiniao_politica,
                                domínio =                   filiacao_sindical, saude, vida_sexual,
                                categoria_dado_sensivel)*   genetico, biometrico.

  **ID_Base_Legal**             *referência                 Base do art. 11 que autoriza o
                                (Cad_Classe_Sistema,        tratamento (obrigação legal, tutela da
                                domínio = base_legal_lgpd)* saúde, consentimento, exercício regular
                                                            de direitos, entre outras).

  **Mascarar_Por_Padrao**       *booleano*                  Verdadeiro: a tela mostra o valor
                                                            mascarado a quem não tem a permissão.

  **Registrar_Acesso**          *booleano*                  Verdadeiro: cada visualização vai para
                                                            Mov_Acesso_Dado_Sensivel.

  **Vigencia_Inicio**           *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                      Último dia em que esta versão vale
                                                            (inclusive). Sempre preenchida:
                                                            31/12/9999 quando o fim é indefinido
                                                            (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*           Por que esta versão foi criada.
  ----------------------------- --------------------------- ----------------------------------------

Mov_Acesso_Dado_Sensivel

Nova (Fase 0). Registro de acesso: quem viu, quando, o quê. A negativa
por falta de permissão também fica registrada.

*Vigência: não --- registra um evento.*

  ---------------------- ------------------------ ----------------------------------------
  **Campo**              **Tipo lógico**          **Descrição / regra**

  **ID_Acesso**          *identificador*          ---

  **ID_Usuario**         *referência              ---
                         (Cad_Usuario)*           

  **ID_Dado_Sensivel**   *referência              ---
                         (Cad_Dado_Sensivel)*     

  **ID_Registro**        *referência genérica*    Registro consultado.

  **Data_Hora**          *data/hora*              ---

  **Acao**               *enumeração {visualizou, ---
                         exportou, alterou,       
                         negado_sem_permissao}*   

  **Canal**              *enumeração {tela,       ---
                         relatorio, exportacao,   
                         api}*                    

  **Motivo**             *texto, opcional*        Justificativa pedida em exportação.
  ---------------------- ------------------------ ----------------------------------------

Cad_Permissao.Acao ganha o valor ver_dado_sensivel. Sem ela, o valor
aparece mascarado e o acesso vira uma linha de log; com ela, aparece e
vira linha de log de qualquer forma. Para documentos,
Cad_Documento_Classe ganha ID_Categoria_Sensivel (opcional): a classe
ASO, atestado, laudo de PCD ou prontuário ocupacional torna sensíveis
todos os seus documentos, e a permissão vale para abrir o arquivo.

Carga inicial proposta, achada na varredura do dicionário:
Mov_Processo_Pericia (quando o tipo é médica ou de insalubridade),
Cad_Participante_Dados_Pessoa_Fisica.Cor_Raca (origem racial),
Cad_Participante_Deficiencia inteira e
Cad_Participante_Dados_Pessoa_Fisica.Reabilitado_Inss (saúde),
Mov_Rh_Ficha_Evento.Detalhe e Mov_Rh_Estabilidade_Provisoria
(afastamento, acidente, gestação: saúde), Cad_Pre_Cadastro.Dados_Basicos
e as classes de documento de saúde ocupacional (seção 9). A biometria do
ponto não é modelada: o modelo guarda a marcação, e o gabarito
biométrico fica no relógio ou no aplicativo. Filiação sindical: o
dicionário guarda o enquadramento da categoria
(Cad_Rh_Categoria_Sindical), que é do cargo e não do trabalhador; o
desconto da contribuição sindical do vínculo ainda não existe e, quando
existir, entra no catálogo. A lista final é fechada na consolidação, por
nova varredura.

5.3. Validação de dados legais provisórios

Requisito de Alberto: os valores legais que entram na carga inicial
(faixas do INSS e do IRRF, parâmetros do IRRF e da Lei 15.270/2025,
parâmetros de dividendos e de LGPD) entram como provisórios, com uma
tela de validação pelo RH e pelo contador, e só depois disso são
efetivados. O mecanismo reaproveita a régua de aprovação da Fase 0, em
vez de criar uma estrutura nova: uma área de aprovação chamada
validacao_dado_legal, com dois aprovadores obrigatórios (o de RH e o de
contabilidade), e a tela de validação é a caixa de aprovação filtrada
nessa área.

  ---------------------------- ------------------------------------- -------------
  **Elemento**                 **Como funciona**                     

  **Situacao_Dado**            Campo novo nas entidades de parâmetro 
                               legal:                                
                               Cad_Rh_Tabela_Progressiva_Faixa,      
                               Cad_Rh_Parametro_Irrf,                
                               Cad_Distribuicao_Lucro_Parametro e    
                               Cad_Lgpd_Parametro. Valores:          
                               provisorio e validado. A carga        
                               inicial sempre entra provisorio.      

  **ID_Instancia_Aprovacao**   Aponta a instância de aprovação em    
                               que RH e contador validaram.          
                               Situacao_Dado passa a validado quando 
                               as duas aprovações obrigatórias       
                               existem; rejeição devolve o registro  
                               para edição.                          

  **Uso do dado provisório**   Premissa, salvo objeção: o dado       
                               provisório calcula normalmente em     
                               simulação e em folha aberta, com      
                               aviso na tela; fechar a folha real,   
                               gerar guia ou pagar distribuição de   
                               lucros com dado provisório exige que  
                               ele esteja validado. Sem a validação, 
                               o fechamento fica com pendência.      

  **Nova versão**              Toda nova versão de valor legal (nova 
                               faixa, novo ano, nova alíquota) nasce 
                               provisória e passa pelo mesmo         
                               caminho, o que atende também às       
                               mudanças de lei.                      

  **Outros valores             Proposta, salvo objeção: estender o   
  provisórios**                mesmo campo às linhas de              
                               Cad_Regra_Imobiliaria_Composicao (a   
                               divisão do 1,92% e do 0,47% entre     
                               IRPJ e CSLL e a primeira competência  
                               do RET, que o Bloco 2 deixou como     
                               carga provisória).                    
  ---------------------------- ------------------------------------- -------------

6\. Societário e Distribuição de Lucros (J-05, V-28)

Cad_Empresa_Socio e Cad_Empresa_Responsavel ficam na Fase 0, como
decidido. O Jurídico acrescenta o que faltava em volta deles: o capital
social, os atos que criam e mudam a sociedade, e a distribuição de
lucros e de juros sobre o capital próprio. A distribuição é o que
alimenta os valores pagos por sócio do registro Y600 da ECF, que o Bloco
2 deixou esperando (V-28); o pró-labore vem da folha.

6.1. Capital social e atos societários

Mov_Ato_Societario

Nova. Contrato social, alteração, ata de assembleia ou de reunião,
distrato e demais atos que mudam a sociedade ou deliberam sobre ela, com
o arquivamento na Junta Comercial.

*Vigência: não --- registra o ato. Ato de retificação é outro registro.*

  ------------------------- ----------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**         **Descrição / regra**

  **ID_Ato_Societario**     *identificador*         ---

  **ID_Empresa**            *referência             ---
                            (Cad_Empresa)*          

  **ID_Tipo_Ato**           *referência             contrato_social, alteracao_contratual,
                            (Cad_Classe_Sistema,    distrato, ata_assembleia,
                            domínio =               ata_reuniao_socios, ata_conselho,
                            tipo_ato_societario)*   ata_diretoria,
                                                    protocolo_incorporacao_cisao_fusao.

  **Data_Ato**              *data*                  ---

  **Descricao**             *texto*                 O que o ato decide.

  **ID_Junta_Comercial**    *referência             ---
                            (Cad_Junta_Comercial,   
                            opcional)*              

  **Numero_Arquivamento**   *código (até 20),       NIRE ou número do protocolo de
                            opcional*               arquivamento.

  **Data_Arquivamento**     *data, opcional*        ---

  **ID_Documento**          *referência             O ato assinado, no GED.
                            (Cad_Documento,         
                            opcional)*              

  **ID_Ato_Retificado**     *referência             ---
                            (Mov_Ato_Societario,    
                            autorreferência,        
                            opcional)*              

  **Situacao**              *enumeração {rascunho,  ---
                            assinado, arquivado,    
                            cancelado}*             
  ------------------------- ----------------------- ----------------------------------------

Cad_Empresa_Capital_Social

Nova. Capital social da empresa, com histórico.

*Vigência: sim --- cada aumento ou redução é uma nova versão, com o ato
que a motivou.*

  ----------------------------- ----------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**         **Descrição / regra**

  **ID_Capital_Social**         *identificador*         ---

  **ID_Empresa**                *referência             ---
                                (Cad_Empresa)*          

  **Valor_Subscrito**           *número*                ---

  **Valor_Integralizado**       *número*                ---

  **Quantidade_Quotas_Acoes**   *número, opcional*      ---

  **Valor_Nominal**             *número, opcional*      Valor de cada quota ou ação.

  **ID_Ato_Societario**         *referência             O ato que fixou esse capital.
                                (Mov_Ato_Societario)*   

  **Vigencia_Inicio**           *data*                  Primeiro dia em que esta versão vale.

  **Vigencia_Fim**              *data*                  Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente).

  **Motivo_Vigencia**           *texto, opcional*       Por que esta versão foi criada.
  ----------------------------- ----------------------- ----------------------------------------

Nas entidades da Fase 0, ganham ID_Ato_Societario (opcional):
Cad_Empresa_Socio (o ato que admitiu ou alterou a participação) e
Cad_Empresa_Responsavel (o ato que nomeou o administrador ou o
procurador). Em Cad_Empresa_Responsavel, Tipo_Papel ganha
encarregado_dados (seção 7), e Registro_Crc, um texto que repete
Estado_Crc e Numero_Sequencial_Crc, é aposentado (seção 10).

6.2. Distribuição de lucros e JCP (Lei 15.270/2025)

A Lei 15.270/2025 passou a reter 10% de imposto de renda na fonte sobre
lucros e dividendos que uma mesma pessoa jurídica paga a uma mesma
pessoa física acima de R\$ 50 mil no mês (pelo que li, incidindo sobre o
total pago no mês, e não só sobre o excedente; o parâmetro abaixo aceita
as duas leituras), com transição para lucros apurados até 2025 e
deliberados até 31/12/2025, e 10% também para o beneficiário no
exterior. O JCP tem alíquota própria. Como a legislação mudou há pouco e
pode mudar de novo, todos os números vão para parâmetro com vigência, e
a carga inicial sai marcada como provisória.

Cad_Distribuicao_Lucro_Parametro

Nova. Parâmetros da retenção sobre distribuição de lucros e JCP. Uma
linha por vigência.

*Vigência: sim --- a legislação mudou em 2025 e pode mudar de novo; a
distribuição usa a versão vigente na data do pagamento.*

  --------------------------------------- --------------------------- ----------------------------------------
  **Campo**                               **Tipo lógico**             **Descrição / regra**

  **ID_Parametro_Distribuicao**           *identificador*             ---

  **Limite_Mensal_Retencao**              *número*                    Carga inicial: R\$ 50 mil por fonte
                                                                      pagadora e beneficiário pessoa física no
                                                                      mês de pagamento. Provisório.

  **Base_Incidencia**                     *enumeração                 Como a retenção incide quando o limite é
                                          {total_pago_no_mes,         passado. Carga inicial:
                                          excedente_ao_limite}*       total_pago_no_mes. Provisório.

  **Criterio_Acumulo_Fonte**              *enumeração {cnpj_raiz,     O que conta como "mesma fonte pagadora"
                                          cnpj_completo}*             no acúmulo. Carga inicial: cnpj_raiz
                                                                      (mesma pessoa jurídica). Provisório.

  **Aliquota_Irrf_Residente**             *número*                    Carga inicial: 10%.

  **Aliquota_Irrf_Nao_Residente**         *número*                    Carga inicial: 10%.

  **Aliquota_Irrf_Jcp**                   *número*                    Carga inicial: 17,5%, confirmada na revisão 4 pelo art. 8º da LC 224/2025 (desde 01/01/2026).

  **Data_Corte_Lucro_Transicao**          *data*                      Carga inicial: 31/12/2025. Lucro apurado
                                                                      até essa data e deliberado até a data
                                                                      limite fica fora da retenção.

  **Data_Limite_Deliberacao_Transicao**   *data*                      Carga inicial: 31/12/2025.

  **Ano_Limite_Pagamento_Transicao**      *número, opcional*          Carga inicial: 2028. Provisório.

  **Codigo_Receita_Darf**                 *código (4), opcional*      Carga inicial: 1841. Não confirmado.

  **ID_Natureza_Rendimento**              *referência                 Natureza do rendimento na Reinf, em
                                          (Cad_Natureza_Rendimento,   geral a de lucros e dividendos.
                                          opcional)*                  

  **Situacao_Dado**                       *enumeração {provisorio,    Seção 5.3. A carga inicial entra como
                                          validado}*                  provisória e só passa a validada com a
                                                                      aprovação de RH e contador.

  **ID_Instancia_Aprovacao**              *referência                 Validação pela régua de aprovação (seção
                                          (Mov_Aprovacao_Instancia,   5.3).
                                          opcional)*                  

  **Vigencia_Inicio**                     *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                        *data*                      Último dia em que esta versão vale
                                                                      (inclusive). Sempre preenchida:
                                                                      31/12/9999 quando o fim é indefinido
                                                                      (versão vigente).

  **Motivo_Vigencia**                     *texto, opcional*           Por que esta versão foi criada.
  --------------------------------------- --------------------------- ----------------------------------------

Mov_Distribuicao_Lucro

Nova. A deliberação de distribuir lucros ou pagar JCP, pelo ato
societário que a aprovou.

*Vigência: não --- registra a deliberação.*

  ----------------------------- -------------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**                  **Descrição / regra**

  **ID_Distribuicao_Lucro**     *identificador*                  ---

  **ID_Empresa**                *referência (Cad_Empresa)*       ---

  **ID_Ato_Societario**         *referência                      Ata ou alteração que deliberou.
                                (Mov_Ato_Societario)*            

  **Tipo_Distribuicao**         *enumeração {dividendo, jcp,     ---
                                antecipacao_lucro}*              

  **Data_Referencia_Lucro**     *data*                           Data do balanço ou do período de que o
                                                                 lucro sai.

  **Data_Deliberacao**          *data*                           ---

  **Data_Pagamento_Prevista**   *data, opcional*                 ---

  **Valor_Total_Deliberado**    *número*                         ---

  **Forma_Rateio**              *enumeração                      A desproporcional exige que o ato
                                {proporcional_participacao,      societário a autorize.
                                desproporcional_conforme_ato}*   

  **Lucro_Regime_Transicao**    *booleano*                       Calculado e armazenado: verdadeiro
                                                                 quando Data_Referencia_Lucro e
                                                                 Data_Deliberacao cabem nas datas de
                                                                 corte do parâmetro vigente.

  **ID_Lote**                   *referência                      Lançamento da deliberação (Origem_Tipo =
                                (Mov_Lote_Lancamento, opcional)* distribuicao_lucro ou
                                                                 juros_capital_proprio).

  **Situacao**                  *enumeração {deliberada,         ---
                                paga_parcialmente, paga,         
                                cancelada}*                      
  ----------------------------- -------------------------------- ----------------------------------------

Mov_Distribuicao_Lucro_Socio

Nova. A parte de cada sócio na deliberação.

*Vigência: não.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **ID_Distribuicao_Lucro_Socio**   *identificador*             ---

  **ID_Distribuicao_Lucro**         *referência                 ---
                                    (Mov_Distribuicao_Lucro)*   

  **ID_Socio**                      *referência                 Sócio na data da deliberação.
                                    (Cad_Empresa_Socio)*        

  **Percentual_Rateio**             *número*                    ---

  **Valor_Deliberado**              *número*                    ---

  **ID_Titulo**                     *referência (Mov_Titulo,    Obrigação a pagar ao sócio (Origem_Tipo
                                    opcional)*                  = distribuicao_lucro).
  --------------------------------- --------------------------- ----------------------------------------

Mov_Distribuicao_Lucro_Pagamento

Nova. Cada pagamento ao sócio, com o cálculo da retenção do mês. O
acúmulo é sempre do mês do pagamento.

*Vigência: não --- registra o pagamento.*

  --------------------------------- --------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                   **Descrição / regra**

  **ID_Pagamento_Lucro**            *identificador*                   ---

  **ID_Distribuicao_Lucro_Socio**   *referência                       ---
                                    (Mov_Distribuicao_Lucro_Socio)*   

  **ID_Baixa**                      *referência (Mov_Titulo_Baixa)*   O pagamento real.

  **Data_Pagamento**                *data*                            ---

  **Valor_Pago**                    *número*                          ---

  **Beneficiario_No_Exterior**      *booleano*                        Calculado do país do endereço vigente do
                                                                      sócio na data.

  **Valor_Acumulado_Antes**         *número*                          Total já pago no mês pela mesma fonte ao
                                                                      mesmo beneficiário.

  **Valor_Isento_Transicao**        *número*                          Parte que pertence ao lucro de
                                                                      transição.

  **Valor_Base_Irrf**               *número*                          Base da retenção, conforme
                                                                      Base_Incidencia do parâmetro.

  **Valor_Irrf**                    *número*                          ---

  **ID_Retencao**                   *referência (Mov_Titulo_Retencao, Retenção gerada, com natureza de
                                    opcional)*                        rendimento e código de receita para a
                                                                      Reinf e a DIRF substituta.
  --------------------------------- --------------------------------- ----------------------------------------

Como usa: o pagamento que faz o acumulado do mês passar do limite gera a
retenção do mês inteiro (ou do excedente, conforme o parâmetro) naquele
mesmo pagamento; a retenção é um Mov_Titulo_Retencao, com natureza do
rendimento (Bloco 2) e, quando a parte isenta é declarada, o tipo de
isenção da Reinf. O ECF Y600 soma por sócio e por ano os valores pagos
desta seção e o pró-labore da folha. Os títulos de pagamento passam pela
mesma régua de aprovação e pela mesma conciliação bancária dos demais.

6.3. Beneficiário final (e-BEF, IN RFB 2.290/2025) --- aprovado por
Alberto

A Instrução Normativa RFB 2.290/2025 (e-BEF) obriga a informar quem,
pessoa física, controla a empresa, ainda que por cadeia de outras
empresas. Não estava no relatório 15; Alberto decidiu que entra agora.
Como o quadro societário direto (Cad_Empresa_Socio) já está na Fase 0, o
custo é uma entidade só.

Cad_Empresa_Beneficiario_Final

Nova. Pessoa física que controla a empresa, direta ou indiretamente.

*Vigência: sim.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Beneficiario_Final**    *identificador*              ---

  **ID_Empresa**               *referência (Cad_Empresa)*   ---

  **ID_Participante**          *referência                  ---
                               (Cad_Participante, classe    
                               pessoa física)*              

  **Tipo_Controle**            *enumeração                  ---
                               {participacao_capital,       
                               direitos_de_voto,            
                               controle_por_outros_meios,   
                               direcao}*                    

  **Percentual_Direto**        *número, opcional*           Vem de Cad_Empresa_Socio quando é sócio
                                                            direto.

  **Percentual_Indireto**      *número, opcional*           Soma dos percentuais na cadeia.

  **ID_Socio_Intermediario**   *referência                  Primeira empresa da cadeia, quando
                               (Cad_Empresa_Socio,          indireto.
                               opcional)*                   

  **Vigencia_Inicio**          *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                       Último dia em que esta versão vale
                                                            (inclusive). Sempre preenchida:
                                                            31/12/9999 quando o fim é indefinido
                                                            (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*            Por que esta versão foi criada.
  ---------------------------- ---------------------------- ----------------------------------------

7\. LGPD e Regras de Uso de Equipamentos (J-03)

Hoje a LGPD só aparece no recrutamento (Cad_Pre_Cadastro). Faltam o
registro do que se trata e por quê, o consentimento fora do
recrutamento, o atendimento ao titular, o registro de incidentes e o
encarregado. O desenho segue os artigos 7, 8, 11, 18, 19, 37, 38, 41 e
48 e as Resoluções CD/ANPD 2/2022, 15/2024, 18/2024 e 19/2024. Prazos e
condições vão para parâmetro. Alberto acrescentou as regras de uso dos
equipamentos da empresa (celulares, computadores e outros), que entram
na seção 7.2 e se ligam à LGPD.

7.1. LGPD

Cad_Lgpd_Parametro

Nova. Prazos legais que o sistema controla. Uma linha por vigência.

*Vigência: sim.*

  -------------------------------------------- --------------------------- ----------------------------------------
  **Campo**                                    **Tipo lógico**             **Descrição / regra**

  **ID_Lgpd_Parametro**                        *identificador*             ---

  **Prazo_Resposta_Titular_Dias**              *número*                    Carga inicial: 15 dias para a declaração
                                                                           completa (art. 19, II). Provisório.

  **Prazo_Comunicacao_Incidente_Dias_Uteis**   *número*                    Carga inicial: 3 dias úteis a partir da
                                                                           ciência (Resolução CD/ANPD 15/2024).
                                                                           Provisório.

  **Situacao_Dado**                            *enumeração {provisorio,    Seção 5.3. A carga inicial entra como
                                               validado}*                  provisória e só passa a validada com a
                                                                           aprovação de RH e contador.

  **ID_Instancia_Aprovacao**                   *referência                 Validação pela régua de aprovação (seção
                                               (Mov_Aprovacao_Instancia,   5.3).
                                               opcional)*                  

  **Vigencia_Inicio**                          *data*                      Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                             *data*                      Último dia em que esta versão vale
                                                                           (inclusive). Sempre preenchida:
                                                                           31/12/9999 quando o fim é indefinido
                                                                           (versão vigente).

  **Motivo_Vigencia**                          *texto, opcional*           Por que esta versão foi criada.
  -------------------------------------------- --------------------------- ----------------------------------------

Cad_Lgpd_Tratamento

Nova. Registro das operações de tratamento (art. 37): o que se trata,
para quê e com qual base legal.

*Vigência: sim --- a finalidade e a base legal mudam por decisão.*

  ------------------------------------ -------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**            **Descrição / regra**

  **ID_Tratamento**                    *identificador*            ---

  **ID_Tratamento_Versao**             *identificador da versão*  Chave primária da versão --- mestre
                                                                  referenciado.

  **ID_Empresa**                       *referência (Cad_Empresa)  ---
                                       --- identidade*            

  **Nome**                             *texto --- identidade*     Ex.: "Folha de pagamento", "Banco de
                                                                  talentos".

  **Finalidade**                       *texto*                    ---

  **ID_Base_Legal**                    *referência                Arts. 7 e 11.
                                       (Cad_Classe_Sistema,       
                                       domínio =                  
                                       base_legal_lgpd)*          

  **ID_Categoria_Titular**             *referência                colaborador, candidato, cliente,
                                       (Cad_Classe_Sistema,       fornecedor, socio, visitante,
                                       domínio =                  dependente.
                                       categoria_titular_lgpd)*   

  **Trata_Dado_Sensivel**              *booleano*                 Verdadeiro liga o tratamento aos campos
                                                                  de Cad_Dado_Sensivel.

  **Compartilhado_Com**                *texto, opcional*          Órgãos e terceiros que recebem os dados.

  **Transferencia_Internacional**      *booleano*                 Art. 33.

  **ID_Documento_Classe**              *referência                A classe de documento cuja guarda
                                       (Cad_Documento_Classe,     sustenta o tratamento.
                                       opcional)*                 

  **Prazo_Retencao_Meses**             *número, opcional*         ---

  **Exige_Relatorio_Impacto**          *booleano*                 ---

  **ID_Documento_Relatorio_Impacto**   *referência                ---
                                       (Cad_Documento, opcional)* 

  **ID_Participante_Responsavel**      *referência                Área ou pessoa dona do tratamento.
                                       (Cad_Participante,         
                                       opcional)*                 

  **Vigencia_Inicio**                  *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                     Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida:
                                                                  31/12/9999 quando o fim é indefinido
                                                                  (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*          Por que esta versão foi criada.
  ------------------------------------ -------------------------- ----------------------------------------

Mov_Lgpd_Consentimento

Nova. Consentimento dado por um titular, fora ou dentro do recrutamento.
Generaliza Consentimento_Banco_Talentos e Data_Consentimento de
Cad_Pre_Cadastro, que passam a ser calculados a partir daqui.

*Vigência: não --- a revogação é a data preenchida na mesma linha.*

  --------------------------- ------------------------ ----------------------------------------
  **Campo**                   **Tipo lógico**          **Descrição / regra**

  **ID_Consentimento**        *identificador*          ---

  **ID_Tratamento**           *referência              ---
                              (Cad_Lgpd_Tratamento)*   

  **ID_Participante**         *referência              Titular já cadastrado.
                              (Cad_Participante,       
                              opcional)*               

  **ID_Pre_Cadastro**         *referência              Titular ainda em pré-cadastro
                              (Cad_Pre_Cadastro,       (candidato, lead). Uma das duas
                              opcional)*               referências é obrigatória.

  **Finalidade_Especifica**   *texto*                  ---

  **Data_Consentimento**      *data/hora*              ---

  **Meio_Coleta**             *enumeração {portal,     ---
                              formulario_web,          
                              aplicativo, email,       
                              papel}*                  

  **Versao_Texto**            *código (20)*            Versão do texto de consentimento
                                                       apresentada.

  **ID_Documento_Prova**      *referência              ---
                              (Cad_Documento,          
                              opcional)*               

  **Data_Revogacao**          *data/hora, opcional*    Revogar não apaga: a linha fica e o
                                                       tratamento cessa.

  **Situacao**                *enumeração {vigente,    ---
                              revogado, expirado}*     
  --------------------------- ------------------------ ----------------------------------------

Mov_Lgpd_Solicitacao_Titular

Nova. Pedido de um titular (art. 18) e o atendimento.

*Vigência: não.*

  ------------------------------- ---------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**              **Descrição / regra**

  **ID_Solicitacao**              *identificador*              ---

  **ID_Participante**             *referência                  Titular.
                                  (Cad_Participante)*          

  **ID_Direito_Titular**          *referência                  confirmacao_tratamento, acesso,
                                  (Cad_Classe_Sistema, domínio correcao,
                                  = direito_titular_lgpd)*     anonimizacao_bloqueio_eliminacao,
                                                               portabilidade, eliminacao_consentimento,
                                                               informacao_compartilhamento,
                                                               informacao_consequencia_nao_consentir,
                                                               revogacao_consentimento,
                                                               revisao_decisao_automatizada.

  **Canal_Recebimento**           *enumeração {portal, email,  ---
                                  telefone, presencial,        
                                  encarregado}*                

  **Data_Recebimento**            *data/hora*                  ---

  **Data_Limite_Resposta**        *data*                       Calculada e armazenada: recebimento mais
                                                               o prazo do parâmetro.

  **ID_Participante_Atendente**   *referência                  ---
                                  (Cad_Participante,           
                                  opcional)*                   

  **Data_Resposta**               *data/hora, opcional*        ---

  **Resultado**                   *enumeração {pendente,       Negativa por guarda obrigatória cita a
                                  atendida,                    retenção de Cad_Documento_Retencao.
                                  atendida_parcialmente,       
                                  negada_com_justificativa}*   

  **Justificativa**               *texto, opcional*            ---

  **ID_Documento_Resposta**       *referência (Cad_Documento,  ---
                                  opcional)*                   
  ------------------------------- ---------------------------- ----------------------------------------

Mov_Lgpd_Incidente

Nova. Incidente de segurança com dado pessoal e a comunicação à ANPD e
aos titulares (art. 48).

*Vigência: não.*

  ----------------------------------- ---------------------- ----------------------------------------
  **Campo**                           **Tipo lógico**        **Descrição / regra**

  **ID_Incidente**                    *identificador*        ---

  **ID_Empresa**                      *referência            ---
                                      (Cad_Empresa)*         

  **Data_Ocorrencia**                 *data/hora, opcional*  ---

  **Data_Ciencia**                    *data/hora*            Contagem do prazo de comunicação.

  **Descricao**                       *texto*                ---

  **Afeta_Dado_Sensivel**             *booleano*             ---

  **Quantidade_Titulares_Afetados**   *número, opcional*     ---

  **Risco_Relevante**                 *booleano*             Risco ou dano relevante aos titulares:
                                                             exige comunicação.

  **Data_Limite_Comunicacao**         *data*                 Calculada e armazenada: ciência mais o
                                                             prazo, em dias úteis.

  **Data_Comunicacao_Anpd**           *data/hora, opcional*  ---

  **Numero_Protocolo_Anpd**           *código (30),          ---
                                      opcional*              

  **Data_Comunicacao_Titulares**      *data/hora, opcional*  ---

  **Medidas_Adotadas**                *texto, opcional*      ---

  **ID_Participante_Encarregado**     *referência            ---
                                      (Cad_Participante,     
                                      opcional)*             

  **Situacao**                        *enumeração            ---
                                      {em_analise,           
                                      comunicado,            
                                      sem_risco_relevante,   
                                      encerrado}*            
  ----------------------------------- ---------------------- ----------------------------------------

Encarregado (art. 41; Resolução CD/ANPD 18/2024):
Cad_Empresa_Responsavel.Tipo_Papel ganha encarregado_dados. A identidade
e o contato do encarregado saem do participante. A eliminação atendida
ao titular respeita a guarda obrigatória: Cad_Documento_Retencao impede
o descarte antes do vencimento, e a solicitação registra a negativa
justificada. Cad_Pre_Cadastro.Dados_Basicos (campo composto) é
desmembrado na seção 10.

7.2. Regras de uso de equipamentos da empresa

Requisito de Alberto: além da LGPD, o sistema guarda as regras de uso
dos equipamentos da empresa (celulares, computadores, tablets e
semelhantes). Quatro coisas: o cadastro do equipamento, a política de
uso com as suas regras, o aceite de quem recebe e a ocorrência (perda,
furto, dano, uso indevido). As regras são dado estruturado, e não só um
documento anexado, para que o sistema consiga listar quem aceitou qual
versão, quais equipamentos estão sob qual regra e o que fazer quando o
colaborador sai. Regra que envolve monitoramento aponta para o
tratamento LGPD correspondente, porque a transparência sobre o
monitoramento é dever da empresa (LGPD art. 6º, VI).

Cad_Equipamento_Corporativo

Nova. Equipamento que a empresa fornece, ou que o colaborador traz e a
política cobre (BYOD). Vale para o que é ativo imobilizado e para o que
é despesa (o celular de baixo valor, por exemplo).

*Vigência: não --- o uso está em Mov_Equipamento_Atribuicao.*

  -------------------------------- -------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                  **Descrição / regra**

  **ID_Equipamento_Corporativo**   *identificador*                  ---

  **ID_Empresa**                   *referência (Cad_Empresa)*       ---

  **ID_Filial**                    *referência (Cad_Filial,         ---
                                   opcional)*                       

  **ID_Tipo_Equipamento**          *referência (Cad_Classe_Sistema, celular, notebook, desktop, tablet,
                                   domínio =                        monitor, impressora, chip_linha,
                                   tipo_equipamento_corporativo)*   token_ou_cartao_de_acesso, outro.

  **Marca**                        *texto, opcional*                ---

  **Modelo**                       *texto, opcional*                ---

  **Numero_Serie**                 *código (50), opcional*          ---

  **Imei**                         *código (17), opcional*          Celular e tablet com chip.

  **Numero_Linha**                 *código (15), opcional*          Linha telefônica do chip.

  **ID_Participante_Operadora**    *referência (Cad_Participante,   Operadora da linha.
                                   opcional)*                       

  **Patrimonio**                   *código (30), opcional*          Etiqueta patrimonial.

  **ID_Ativo**                     *referência                      Quando o equipamento é imobilizado.
                                   (Cad_Ativo_Imobilizado,          
                                   opcional)*                       

  **Propriedade**                  *enumeração {da_empresa, locado, do_colaborador: BYOD, coberto pelas
                                   do_colaborador}*                 regras da política.

  **Data_Aquisicao**               *data, opcional*                 ---

  **Situacao**                     *enumeração {em_estoque, em_uso, ---
                                   em_manutencao, extraviado,       
                                   baixado}*                        

  **Data_Baixa**                   *data, opcional*                 ---
  -------------------------------- -------------------------------- ----------------------------------------

Cad_Politica_Uso_Equipamento

Nova. A política de uso de equipamentos da empresa, com o texto integral
no GED.

*Vigência: sim --- cada revisão da política é uma versão. Nova versão
que muda regra exige novo aceite de quem já usa equipamento, e o sistema
abre a pendência.*

  ---------------------------- ------------------ ----------------------------------------
  **Campo**                    **Tipo lógico**    **Descrição / regra**

  **ID_Politica_Uso**          *identificador*    ---

  **ID_Politica_Uso_Versao**   *identificador da  Chave primária da versão --- mestre
                               versão*            referenciado.

  **ID_Empresa**               *referência        ---
                               (Cad_Empresa) ---  
                               identidade*        

  **Nome**                     *texto ---         ---
                               identidade*        

  **Aplica_A**                 *enumeração        ---
                               {colaborador,      
                               terceiro, ambos}*  

  **Versao_Texto**             *código (20)*      Versão do texto da política.

  **ID_Documento**             *referência        Texto integral.
                               (Cad_Documento)*   

  **Exige_Aceite**             *booleano*         Verdadeiro: sem aceite não há entrega de
                                                  equipamento.

  **Vigencia_Inicio**          *data*             Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*             Último dia em que esta versão vale
                                                  (inclusive). Sempre preenchida:
                                                  31/12/9999 quando o fim é indefinido
                                                  (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*  Por que esta versão foi criada.
  ---------------------------- ------------------ ----------------------------------------

Cad_Politica_Uso_Equipamento_Regra

Nova. Uma regra da política, estruturada.

*Vigência: sim --- a regra muda com a política.*

  ------------------------- --------------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**                   **Descrição / regra**

  **ID_Regra_Uso**          *identificador*                   ---

  **ID_Politica_Uso**       *referência                       ---
                            (Cad_Politica_Uso_Equipamento)*   

  **ID_Tipo_Equipamento**   *referência (Cad_Classe_Sistema,  Vazio: vale para todos os tipos.
                            domínio =                         
                            tipo_equipamento_corporativo,     
                            opcional)*                        

  **ID_Tipo_Regra**         *referência (Cad_Classe_Sistema,  uso_pessoal, instalacao_de_software,
                            domínio =                         email_pessoal, redes_sociais,
                            tipo_regra_uso_equipamento)*      nuvem_pessoal,
                                                              uso_de_equipamento_do_colaborador,
                                                              monitoramento_de_uso, geolocalizacao,
                                                              bloqueio_remoto,
                                                              criptografia_obrigatoria, senha_minima,
                                                              bloqueio_de_tela_minutos, backup,
                                                              uso_fora_do_expediente, uso_no_exterior,
                                                              devolucao_no_desligamento,
                                                              responsabilidade_por_dano_ou_perda.

  **Permitido**             *booleano*                        Verdadeiro: a conduta é permitida;
                                                              falso: proibida ou não exigida, conforme
                                                              o tipo.

  **Valor_Parametro**       *número, opcional*                Para as regras com número (tamanho
                                                              mínimo da senha, minutos do bloqueio,
                                                              dias de devolução).

  **Descricao**             *texto, opcional*                 Explicação da regra em linguagem
                                                              simples.

  **ID_Tratamento**         *referência (Cad_Lgpd_Tratamento, Obrigatório nas regras de
                            opcional)*                        monitoramento_de_uso e geolocalizacao: é
                                                              o tratamento de dados pessoais que o
                                                              monitoramento faz.

  **Vigencia_Inicio**       *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**          *data*                            Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**       *texto, opcional*                 Por que esta versão foi criada.
  ------------------------- --------------------------------- ----------------------------------------

Mov_Politica_Uso_Aceite

Nova. O aceite da política por um colaborador ou terceiro.

*Vigência: não --- registra o aceite.*

  --------------------------- --------------------------------- ----------------------------------------
  **Campo**                   **Tipo lógico**                   **Descrição / regra**

  **ID_Aceite**               *identificador*                   ---

  **ID_Politica_Uso**         *referência                       A versão aceita é a vigente na data do
                              (Cad_Politica_Uso_Equipamento)*   aceite.

  **ID_Participante**         *referência (Cad_Participante)*   ---

  **ID_Vinculo**              *referência (Cad_Vinculo_Emprego, ---
                              opcional)*                        

  **Data_Hora_Aceite**        *data/hora*                       ---

  **Meio_Aceite**             *enumeração                       ---
                              {assinatura_eletronica, portal,   
                              papel}*                           

  **ID_Documento_Assinado**   *referência (Cad_Documento,       ---
                              opcional)*                        
  --------------------------- --------------------------------- ----------------------------------------

Mov_Equipamento_Atribuicao

Nova. A quem o equipamento foi entregue, e a devolução.

*Vigência: não.*

  -------------------------------- -------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                  **Descrição / regra**

  **ID_Atribuicao**                *identificador*                  ---

  **ID_Equipamento_Corporativo**   *referência                      ---
                                   (Cad_Equipamento_Corporativo)*   

  **ID_Participante**              *referência (Cad_Participante)*  Colaborador ou terceiro responsável.

  **ID_Vinculo**                   *referência                      ---
                                   (Cad_Vinculo_Emprego, opcional)* 

  **ID_Aceite**                    *referência                      Obrigatório quando a política vigente
                                   (Mov_Politica_Uso_Aceite,        Exige_Aceite.
                                   opcional)*                       

  **Data_Entrega**                 *data*                           ---

  **Estado_Na_Entrega**            *enumeração {novo, bom,          ---
                                   com_avarias}*                    

  **ID_Documento_Termo**           *referência (Cad_Documento,      Termo de responsabilidade assinado.
                                   opcional)*                       

  **Data_Devolucao**               *data, opcional*                 ---

  **Estado_Na_Devolucao**          *enumeração {bom, com_avarias,   ---
                                   nao_devolvido}, opcional*        
  -------------------------------- -------------------------------- ----------------------------------------

Mov_Equipamento_Ocorrencia

Nova. Perda, furto, roubo, dano, uso indevido ou acesso indevido com um
equipamento.

*Vigência: não.*

  -------------------------------- -------------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**                  **Descrição / regra**

  **ID_Ocorrencia**                *identificador*                  ---

  **ID_Equipamento_Corporativo**   *referência                      ---
                                   (Cad_Equipamento_Corporativo)*   

  **ID_Atribuicao**                *referência                      ---
                                   (Mov_Equipamento_Atribuicao,     
                                   opcional)*                       

  **Tipo_Ocorrencia**              *enumeração {perda, furto,       ---
                                   roubo, dano, uso_indevido,       
                                   acesso_indevido}*                

  **Data_Hora_Ocorrencia**         *data/hora*                      ---

  **Descricao**                    *texto*                          ---

  **Data_Hora_Bloqueio_Remoto**    *data/hora, opcional*            ---

  **ID_Documento_Boletim**         *referência (Cad_Documento,      Boletim de ocorrência.
                                   opcional)*                       

  **ID_Incidente**                 *referência (Mov_Lgpd_Incidente, Perda ou acesso indevido de aparelho com
                                   opcional)*                       dado pessoal abre incidente LGPD, com o
                                                                    prazo de comunicação da seção 7.1.

  **Responsabilidade_Apurada**     *enumeração {empresa,            ---
                                   colaborador, terceiro,           
                                   indeterminada}, opcional*        

  **Situacao**                     *enumeração {aberta, apurada,    ---
                                   encerrada}*                      
  -------------------------------- -------------------------------- ----------------------------------------

Regras de integração: o vínculo com desligamento e equipamento sem
devolução gera pendência no fechamento da rescisão (aviso, sem bloquear
o pagamento); a ocorrência com dano e responsabilidade do colaborador
não gera desconto em folha automático: o desconto exige previsão
acordada em contrato ou no termo, ou dolo (CLT, art. 462, §1º), e o
jurídico confirma o caso; nova versão da política que altera regra abre
pendência de novo aceite para cada atribuição em aberto.

8\. Certificados Digitais e Procurações (J-04)

Toda transmissão fiscal, trabalhista e bancária depende de certificado
ICP-Brasil (e-CNPJ ou e-CPF, tipo A1 ou A3, Resolução CG 211/2024)
dentro do prazo, e várias dependem de procuração (a eletrônica do e-CAC
segue a IN RFB 1.751/2017). O dicionário guarda quem tem qual
certificado, para quê, até quando, e quem tem poder de quê. A chave
privada e a senha nunca entram no banco do ERP: ficam num cofre externo,
e o cadastro guarda só a referência.

Cad_Certificado_Digital

Nova. Certificado digital de uma empresa ou de uma pessoa física que a
representa.

*Vigência: não --- a validade é do próprio certificado; renovação é
certificado novo apontado pelo substituto.*

  ---------------------------------------- --------------------------- ----------------------------------------
  **Campo**                                **Tipo lógico**             **Descrição / regra**

  **ID_Certificado**                       *identificador*             ---

  **ID_Empresa**                           *referência (Cad_Empresa)*  ---

  **ID_Participante_Titular**              *referência                 Empresa (e-CNPJ) ou responsável (e-CPF).
                                           (Cad_Participante)*         

  **Modelo**                               *enumeração {A1, A3}*       ---

  **Numero_Serie**                         *código (40)*               ---

  **Autoridade_Certificadora**             *texto*                     ---

  **Data_Emissao**                         *data*                      ---

  **Data_Validade**                        *data*                      ---

  **Local_Guarda**                         *enumeração                 ---
                                           {arquivo_em_cofre, token,   
                                           cartao, hsm, nuvem}*        

  **Referencia_Cofre**                     *texto, opcional*           Onde a chave está guardada, sem a chave
                                                                       nem a senha.

  **Dias_Aviso_Vencimento**                *número*                    Antecedência do aviso de vencimento.

  **ID_Certificado_Substituto**            *referência                 ---
                                           (Cad_Certificado_Digital,   
                                           autorreferência, opcional)* 

  **ID_Participante_Responsavel_Guarda**   *referência                 ---
                                           (Cad_Participante,          
                                           opcional)*                  

  **Situacao**                             *enumeração {ativo,         ---
                                           vencido, revogado,          
                                           substituido}*               
  ---------------------------------------- --------------------------- ----------------------------------------

Cad_Certificado_Digital_Uso

Nova. Para que o certificado serve; o sistema escolhe o certificado
vigente pelo uso e pela empresa.

*Vigência: sim.*

  ------------------------ ---------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**              **Descrição / regra**

  **ID_Certificado_Uso**   *identificador*              ---

  **ID_Certificado**       *referência                  ---
                           (Cad_Certificado_Digital)*   

  **ID_Uso_Certificado**   *referência                  nfe, nfse, sped, esocial, reinf,
                           (Cad_Classe_Sistema, domínio dctfweb, ecac, integracao_bancaria,
                           = uso_certificado_digital)*  assinatura_contrato, outro.

  **Vigencia_Inicio**      *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                       Último dia em que esta versão vale
                                                        (inclusive). Sempre preenchida:
                                                        31/12/9999 quando o fim é indefinido
                                                        (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*            Por que esta versão foi criada.
  ------------------------ ---------------------------- ----------------------------------------

Cad_Procuracao

Nova. Procuração que a empresa outorga ou recebe.

*Vigência: sim --- a vigência é o prazo da procuração.*

  -------------------------------- -------------------------- ----------------------------------------
  **Campo**                        **Tipo lógico**            **Descrição / regra**

  **ID_Procuracao**                *identificador*            ---

  **ID_Procuracao_Versao**         *identificador da versão*  Chave primária da versão --- mestre
                                                              referenciado.

  **ID_Empresa**                   *referência (Cad_Empresa)  ---
                                   --- identidade*            

  **ID_Participante_Outorgante**   *referência                ---
                                   (Cad_Participante) ---     
                                   identidade*                

  **ID_Participante_Outorgado**    *referência                ---
                                   (Cad_Participante) ---     
                                   identidade*                

  **Forma**                        *enumeração                ---
                                   {instrumento_particular,   
                                   escritura_publica,         
                                   eletronica_ecac}*          

  **Pode_Substabelecer**           *booleano*                 ---

  **Numero_Registro**              *código (40), opcional*    Cartório ou protocolo do e-CAC.

  **ID_Documento**                 *referência                ---
                                   (Cad_Documento, opcional)* 

  **Data_Revogacao**               *data, opcional*           Revogação encerra a vigência.

  **Vigencia_Inicio**              *data*                     Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                     Último dia em que esta versão vale
                                                              (inclusive). Sempre preenchida:
                                                              31/12/9999 quando o fim é indefinido
                                                              (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*          Por que esta versão foi criada.
  -------------------------------- -------------------------- ----------------------------------------

Cad_Procuracao_Poder

Nova. O que a procuração autoriza.

*Vigência: não --- muda com a procuração.*

  ---------------------------- ---------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**        **Descrição / regra**

  **ID_Procuracao_Poder**      *identificador*        ---

  **ID_Procuracao**            *referência            ---
                               (Cad_Procuracao)*      

  **ID_Poder**                 *referência            representar_perante_receita,
                               (Cad_Classe_Sistema,   transmitir_obrigacoes,
                               domínio =              assinar_contratos, representar_em_juizo,
                               poder_procuracao)*     receber_citacao,
                                                      movimentar_conta_bancaria,
                                                      substabelecer, outro.

  **Limite_Valor**             *número, opcional*     Teto de valor para o poder, quando há.

  **Descricao_Complementar**   *texto, opcional*      ---
  ---------------------------- ---------------------- ----------------------------------------

Vínculos: Cad_Empresa_Responsavel (tipo procurador) ganha ID_Procuracao
(opcional); Cad_Processo_Advogado aponta para a procuração do processo;
Mov_Esocial_Evento ganha ID_Certificado (opcional) para registrar qual
certificado assinou cada envio; os demais módulos de transmissão passam
a fazer o mesmo quando forem implementados. Os avisos de vencimento de
certificado e de procuração e de prazo processual e de prazo LGPD usam o
mecanismo de notificação da Fase 0, que ganha quatro tipos novos.

9\. Gestão de Contratos e Guarda de Documentos (J-06, J-07)

9.1. Contratos: garantias, penalidades e forma de assinatura

Cad_Gestao_Contrato (campos novos)

Campos que entram no cabeçalho do contrato, na revisão seguinte de
Gestão de Contratos.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  ------------------------------- ------------------------------------ ----------------------------------------
  **Campo**                       **Tipo lógico**                      **Descrição / regra**

  **Forma_Assinatura**            *enumeração {manuscrita,             Lei 14.063/2020. Decide se o contrato é
                                  eletronica_simples,                  título executivo sem testemunhas (Código
                                  eletronica_avancada,                 de Processo Civil, art. 784, III e §4º).
                                  eletronica_qualificada_icp_brasil,   
                                  nao_assinado}*                       

  **Data_Assinatura**             *data, opcional*                     ---

  **Quantidade_Testemunhas**      *número, opcional*                   Dispensadas quando a assinatura é
                                                                       eletrônica verificada.

  **Renovacao_Automatica**        *booleano*                           ---

  **Prazo_Aviso_Denuncia_Dias**   *número, opcional*                   Antecedência com que uma das partes
                                                                       avisa que não renova ou denuncia o
                                                                       contrato.

  **ID_Municipio_Foro**           *referência (Cad_Municipio,          Foro eleito.
                                  opcional)*                           

  **Clausula_Arbitral**           *booleano*                           ---
  ------------------------------- ------------------------------------ ----------------------------------------

Cad_Gestao_Contrato_Garantia

Nova. Caução, fiança, seguro-garantia e demais garantias do contrato, a
favor da Mlegate ou da contraparte.

*Vigência: não.*

  ----------------------------- -------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**            **Descrição / regra**

  **ID_Garantia**               *identificador*            ---

  **ID_Contrato**               *referência                ---
                                (Cad_Gestao_Contrato)*     

  **Lado**                      *enumeração                ---
                                {a_favor_da_mlegate,       
                                a_favor_da_contraparte}*   

  **Tipo_Garantia**             *enumeração                ---
                                {caucao_dinheiro,          
                                titulos_divida_publica,    
                                seguro_garantia,           
                                fianca_bancaria,           
                                fianca_pessoal, outra}*    

  **Valor_Garantia**            *número*                   ---

  **Percentual_Contrato**       *número, opcional*         ---

  **ID_Participante_Emissor**   *referência                Seguradora ou banco.
                                (Cad_Participante,         
                                opcional)*                 

  **Numero_Documento**          *código (40), opcional*    ---

  **Data_Emissao**              *data*                     ---

  **Data_Vencimento**           *data, opcional*           Alimenta o aviso de vencimento da Fase
                                                           0.

  **Situacao**                  *enumeração {vigente,      ---
                                liberada, executada,       
                                vencida}*                  

  **ID_Documento**              *referência                ---
                                (Cad_Documento, opcional)* 
  ----------------------------- -------------------------- ----------------------------------------

Cad_Gestao_Contrato_Penalidade

Nova. Multas e penalidades previstas no contrato.

*Vigência: não --- muda por aditivo, já registrado em
Cad_Gestao_Contrato_Aditivo.*

  ------------------------- ------------------------------- ----------------------------------------
  **Campo**                 **Tipo lógico**                 **Descrição / regra**

  **ID_Penalidade**         *identificador*                 ---

  **ID_Contrato**           *referência                     ---
                            (Cad_Gestao_Contrato)*          

  **Lado**                  *enumeração                     ---
                            {aplicavel_a_mlegate,           
                            aplicavel_a_contraparte}*       

  **ID_Gatilho**            *referência                     atraso_entrega, atraso_pagamento,
                            (Cad_Classe_Sistema, domínio =  rescisao_antecipada,
                            gatilho_penalidade_contrato)*   descumprimento_nivel_servico,
                                                            quebra_confidencialidade, outro.

  **Tipo_Calculo**          *enumeração                     ---
                            {percentual_sobre_valor,        
                            valor_fixo,                     
                            percentual_por_dia}*            

  **Percentual**            *número, opcional*              ---

  **Valor**                 *número, opcional*              ---

  **Teto_Percentual**       *número, opcional*              ---

  **Prazo_Carencia_Dias**   *número, opcional*              ---

  **Clausula**              *texto, opcional*               Referência da cláusula no contrato.
  ------------------------- ------------------------------- ----------------------------------------

A aplicação da penalidade (cálculo e título a pagar ou a receber)
continua como gancho, como está hoje em Gestão de Contratos; o cadastro
só guarda a regra.

9.2. Guarda de documentos: o marco inicial (J-07)

Retencao_Padrao_Anos existe, mas não diz de quando o prazo conta, e cada
norma conta de um marco diferente.

Cad_Documento_Classe (campos novos)

Campos que entram na classe de documento.

*Vigência: não --- já sem vigência; o marco e o fundamento acompanham a
classe.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **Marco_Inicial_Retencao**   *enumeração {data_documento, De onde o prazo em anos passa a contar.
                               inicio_exercicio_seguinte,   
                               desligamento,                
                               encerramento_contrato,       
                               encerramento_processo,       
                               encerramento_vigencia,       
                               quitacao}*                   

  **Fundamento_Legal**         *texto, opcional*            Norma que fixa o prazo.

  **ID_Categoria_Sensivel**    *referência                  Classe de documento sensível (seção
                               (Cad_Classe_Sistema, domínio 5.2).
                               = categoria_dado_sensivel,   
                               opcional)*                   
  ---------------------------- ---------------------------- ----------------------------------------

Cad_Documento_Retencao passa a ter Data_Vencimento_Retencao opcional:
fica vazia enquanto o marco não aconteceu (o desligamento, o
encerramento do contrato ou do processo) e o sistema a calcula e
armazena quando o evento acontece, lendo a data no registro apontado por
Cad_Documento_Vinculo. Prazos sugeridos para as Notas do GED, todos a
confirmar pelo jurídico:

  -------------------- ------------------------------------- ----------------
  **Classe de          **Prazo sugerido**                    **Marco
  documento**                                                inicial**

  **Documento fiscal e 5 anos                                *início do
  contábil**                                                 exercício
                                                             seguinte*

  **Prontuário         20 anos                               *desligamento*
  ocupacional (PCMSO,                                        
  ASO, laudos)**                                             

  **PPP e laudos       conforme a norma previdenciária       *desligamento*
  ambientais**                                               

  **Contrato**         10 anos                               *encerramento do
                                                             contrato*

  **Peças e decisões   conforme a área                       *encerramento do
  de processo**                                              processo*
  -------------------- ------------------------------------- ----------------

10\. Anomalias Corrigidas Junto

A leitura do dicionário para este bloco achou pontos que estão errados
ou incompletos, alguns por causa do que o bloco muda. Entram na
consolidação, mesmo sem estarem no relatório 15.

  ------------------------------------------- ----------------------------------------- --------------------------------
  **Ponto**                                   **Situação hoje**                         **Correção**

  **Domínios area_rh e                        Usados por campos, ausentes da lista de   *Entram na lista.*
  tipo_servico_lote_cnab**                    Cad_Classe_Sistema.Dominio                

  **Chave ID_Processo repetida**              Cad_Rh_Processo_Administrativo_Judicial e *A primeira é aposentada; a
                                              Mov_Rh_Processo_Disciplinar               segunda passa a
                                                                                        ID_Processo_Disciplinar.*

  **Numero_Processo com 21 posições**         Padrão CNJ tem 20 dígitos                 *Resolvido em Cad_Processo
                                                                                        (seção 4.1).*

  **Mov_Titulo_Retencao.Cno com 12 posições** O Bloco 2 decidiu 30 para o código da     *Passa para código (30).*
                                              obra e o CIB                              

  **Cad_Pre_Cadastro.Dados_Basicos, "texto /  Campo composto                            *Desmembrado em Nome,
  estrutura"**                                                                          Documento_Principal,
                                                                                        Email_Contato e
                                                                                        Telefone_Contato.*

  **Cad_Empresa_Responsavel.Registro_Crc,     Repete Estado, Numero_Sequencial e        *Aposentado.*
  texto**                                     Validade do CRC                           

  **Cad_Rh_Escopo_Usuario sem vigência**      ---                                       *Resolvido pela migração para
                                                                                        Cad_Usuario_Escopo.*

  **Origem_Tipo declarado como texto**        Campos de origem sem lista de valores     *Passam a enumeração, com os
                                                                                        valores do módulo, na varredura
                                                                                        da consolidação.*

  **Mov_Lote_Lancamento.Origem_Tipo**         Sem contingência, depósito e distribuição *Recebe os valores da seção
                                                                                        4.4.*

  **Cad_Bloco_Fechamento**                    Sem bloco jurídico                        *Recebe o bloco juridico.*

  **Cad_Rh_Reajuste_Coletivo.ID_Documento**   Aponta para Cad_Documento_Vinculo         *Aponta para Cad_Documento, como
                                                                                        os demais.*

  **Domínio tipo_afastamento_esocial**        Sem uso                                   *Removido se nenhum campo o usar
                                                                                        na conferência da consolidação.*

  **Data_Fato_Generador**                     Erro de grafia                            *Data_Fato_Gerador.*

  **Cad_NCM em convencao_vigencia.js**        Nome antigo na lista de mestres           *Atualizado para
                                              versionados                               Cad_Classificacao_Mercadoria.*
  ------------------------------------------- ----------------------------------------- --------------------------------

11\. Decisões de Alberto e Pontos em Aberto

Decisões aprovadas por Alberto, todas como recomendadas:

-   Sexo e Cor_Raca saem de Cad_Participante e vão para
    Cad_Participante_Dados_Pessoa_Fisica.

-   Escopo do usuário: usuário sem linha de um tipo no módulo não tem
    restrição desse tipo.

-   Beneficiário final (e-BEF) entra agora (seção 6.3).

-   Cad_Usuario_Escopo ganha ID_Aprovador para não perder a ligação com
    a faixa da régua (seção 5.1).

-   "Fase 8 --- Jurídico" é rótulo de entrega, sem reordenar o plano.

Requisitos acrescentados por Alberto ao aprovar, já incorporados ao
desenho:

-   Leiautes S-2500 e S-2501 conferidos contra o XSD oficial na
    consolidação, e validação de esquema dos eventos antes do envio
    (seção 2.5, Mov_Esocial_Evento).

-   Valores iniciais de INSS, IRRF e dividendos entram provisórios, com
    validação por RH e contador para efetivar (seção 5.3).

-   Perícia dentro do processo: perito, assistentes técnicos, quesitos e
    a fase em que ela se encontra (seção 4.7).

-   Regras de uso de equipamentos da empresa (celulares, computadores e
    outros), além da LGPD (seção 7.2).

-   LC 224/2025: o sistema sempre calcula com a majoração; a empresa
    decide, com registro e aprovação, se recolhe ou assume o risco, se
    deposita em juízo e se lança provisão; o sistema só sugere pelo CPC
    25 (seções 4.2 e 4.6).

Pontos ainda não confirmados, que o desenho deixa parametrizados ou para
conferência na consolidação:

-   Leiautes S-2500 e S-2501: a estrutura está desenhada, e a lista
    final de campos, tamanhos e valores de enumeração é conferida no XSD
    oficial na consolidação. Se eu não conseguir obter o XSD oficial, o
    ponto continua marcado como não confirmado e eu aviso.

-   Quantidade de códigos de cada tabela do eSocial e valores das
    enumerações do S-1005 (aprendiz, pessoa com deficiência, ponto):
    conferidos no manual na carga.

-   Distribuição de lucros: base da retenção (total ou excedente),
    critério de acúmulo por fonte pagadora, alíquota do JCP, código do
    DARF e ano limite do pagamento da transição: todos parâmetros
    provisórios, sujeitos à validação da seção 5.3.

-   Premissa da seção 5.3, salvo objeção: fechar a folha real ou pagar
    distribuição com dado ainda provisório fica bloqueado.

-   Liminares contra a LC 224/2025: a divergência entre os tribunais
    regionais e o resultado das ações diretas (7936 e 7982) não estão
    confirmados; a estrutura independe do resultado, porque a decisão da
    empresa é registrada caso a caso.

-   Indicativos de suspensão: não confirmei que o eSocial e a Reinf usam
    exatamente a mesma lista; o desenho usa um domínio só e separa
    depois se divergir.

-   Prazos de guarda sugeridos: o jurídico confirma; só o prazo do CTN e
    o da NR-7 vêm de norma que citei.

-   Regime geral de bens imóveis (Bloco 2): segue em aberto até o
    regulamento.

12\. Documentos Afetados

  ----------------------- ----------------------------------------- -------------
  **Documento**           **O que muda**                            **Efeito**

  **Fase 0 --- Dicionário Cad_Usuario_Escopo; Cad_Dado_Sensivel e   *Revisão 45*
  de Dados**              Mov_Acesso_Dado_Sensivel;                 
                          Cad_Permissao.Acao (ver_dado_sensivel);   
                          Cad_Participante_Dados_Pessoa_Fisica,     
                          \_Deficiencia e \_Estrangeiro (Sexo e     
                          Cor_Raca saem de Cad_Participante);       
                          Cad_Participante_Documento_Fiscal e       
                          Cad_Participante_Endereco (residencial);  
                          Cad_Empresa_Socio e                       
                          Cad_Empresa_Responsavel (ato societário,  
                          procuração, encarregado, Registro_Crc);   
                          Cad_Documento_Classe e                    
                          Cad_Documento_Retencao; Cad_Pre_Cadastro; 
                          Mov_Lote_Lancamento.Origem_Tipo;          
                          Cad_Bloco_Fechamento; novos domínios de   
                          Cad_Classe_Sistema; área de aprovação     
                          validacao_dado_legal                      

  **Folha & RH**          Seção 2 inteira; Cad_Rh_Verba;            *Próxima
                          Cad_Vinculo_Lotacao; Mov_Esocial_Evento;  revisão*
                          Mov_Rh_Processo_Disciplinar               
                          (ID_Processo_Disciplinar);                
                          Cad_Rh_Pensao_Alimenticia; aposentadoria  
                          de                                        
                          Cad_Rh_Processo_Administrativo_Judicial e 
                          Cad_Rh_Escopo_Usuario;                    
                          Cad_Rh_Reajuste_Coletivo.ID_Documento     

  **Estoque**             Aposentadoria de                          *Próxima
                          Cad_Estoque_Escopo_Usuario                revisão*

  **Gestão de Contratos** Seção 9.1: campos do contrato, garantias  *Próxima
                          e penalidades                             revisão*

  **Contabilidade &       Mov_Titulo_Retencao (processo, valor      *Próxima
  Fiscal**                suspenso, Cno de 30);                     revisão*
                          Mov_Apuracao_Irpj_Csll (suspensão e       
                          pendência de decisão);                    
                          Mov_Apuracao_Decisao_Risco (seção 4.6);   
                          validação provisória de                   
                          Cad_Regra_Imobiliaria_Composicao (seção   
                          5.3)                                      

  **Contas a              Mov_Titulo.Origem_Tipo (novos valores)    *Próxima
  Pagar/Receber**                                                   revisão*

  **Fase 8 --- Jurídico   Seções 3, 4, 6, 7 e 8                     *Revisão 1*
  (documento novo)**                                                

  **Demais módulos**      ---                                       *Sem
                                                                    alteração*

  **Modelo                Novo módulo Jurídico (diagrama próprio);  *Regerado*
  entidade-relacional**   entidades e campos novos nos demais       
  ----------------------- ----------------------------------------- -------------

## Documento 22: Histórico de decisões — Validação Geral, Bloco 3 (folha e jurídico)

*Origem: documento 22 (`22-Historico-Decisoes-Validacao-Bloco3`).*

Consolidado em 30/09/2026, depois do comando "consolidar" de Alberto. Revisões: Fase 0 → 45; Folha & RH → 16; Estoque → 14; Gestão de Contratos → 7; Contabilidade & Fiscal → 17; Contas a Pagar/Receber → 12; Fase 8 — Jurídico → 1 (módulo novo, documento `documentos/21-Fase8-Juridico.md`). Compras (18), CRM & Vendas (13) e Planejamento & Orçamento (8) só tiveram o texto ajustado, sem entidade nova. Produção, Expedição, Tesouraria e Portal do Cliente não mudaram. O desenho aprovado, com o texto das normas lidas, está em `documentos/20-Validacao-Bloco3-Desenho.md`.

#### Requisito que orientou o bloco

Folha, eSocial e jurídico têm em comum dados que a lei muda e que o sistema não pode fixar no código: tabelas progressivas, códigos oficiais, limites, prazos de guarda. Todo valor legal é linha com vigência ou parâmetro, e a carga inicial sai marcada como provisória até o contador e o RH conferirem. Onde a lei está em disputa (acréscimo da LC 224/2025), o sistema calcula sempre e a decisão de risco é da empresa.

#### Decisões de Alberto, na ordem em que aconteceram

- LGPD, certificados digitais, procurações e o societário (atos, capital social, distribuição de lucros e JCP) ficam no módulo novo Fase 8 — Jurídico. Cad_Empresa_Socio e Cad_Empresa_Responsavel continuam na Fase 0; o Jurídico só as referencia. Processos ficam no Jurídico (D-3, opção B).
- Cad_Usuario_Escopo genérico na Fase 0; as três estruturas paralelas de escopo (Estoque, Folha & RH e régua de aprovação) deixam de existir. Escopo sem linha significa sem restrição; o aprovador é ID_Aprovador no escopo genérico.
- Dado sensível tem cadastro próprio (Cad_Dado_Sensivel) e a permissão "ver dado sensível". Sexo e cor ou raça ficam na extensão de pessoa física do participante.
- O processo trabalhista (S-2500 e S-2501) é modelado por inteiro. O beneficiário final entra agora. O rótulo do módulo é Fase 8. O e-BEF entra agora.
- Os leiautes S-2500 e S-2501 (campos e enumerações) são conferidos contra o XSD oficial na consolidação, e os eventos passam por validação de esquema antes do envio. Alberto enviou depois os manuais do eSocial (MOS S-1.3 consolidado, manual web do processo trabalhista e outros) e os pacotes de XSD do S-1.3.00; a conferência foi feita com eles.
- Valores iniciais de INSS, IRRF e dividendos entram como provisórios, com tela de validação pelo RH e pelo contador para efetivar os dados (mecanismo Situacao_Dado com ID_Instancia_Aprovacao e área de aprovação validacao_dado_legal).
- LC 224/2025: o sistema sempre calcula o acréscimo; a empresa decide, com registro, se cumpre ou assume o risco, se deposita em juízo e se lança provisão (Mov_Apuracao_Decisao_Risco, no Jurídico). O resultado final das ADIs 7936 e 7982 não foi confirmado, e o desenho não depende dele.
- Cad_Participante_Deficiencia: uma linha por deficiência, cada uma com a sua data de início (há as de nascença e as que vêm ao longo da vida).
- O processo pode nascer numa vara e ser transferido: a movimentação é prevista (Mov_Processo_Juizo e andamentos).
- Perícia: acompanhamento com dados do perito, assistentes técnicos, quesitos e fase em que a perícia se encontra.
- Além da LGPD, regras de uso dos equipamentos da empresa (celulares, computadores e outros): Cad_Equipamento_Corporativo, Cad_Politica_Uso_Equipamento e ocorrências.

#### Resultado da consolidação

- 73 entidades novas (58 do desenho aprovado e 15 acrescentadas na consolidação, ver abaixo), 4 aposentadas (Cad_Rh_Escopo_Usuario, Cad_Estoque_Escopo_Usuario, Cad_Regua_Aprovador_Escopo, Cad_Rh_Processo_Administrativo_Judicial). O módulo Fase 8 — Jurídico tem 35 entidades.
- 33 domínios novos em Cad_Classe_Sistema: 30 do Bloco 3 e três que já eram usados por campos e faltavam na lista (area_rh, tipo_servico_lote_cnab, tipo_deducao_dere). rubrica_esocial e tipo_afastamento_esocial foram aposentados. Quatro tipos novos de notificação (vencimento de certificado, vencimento de procuração, prazo processual e prazo LGPD).
- Origem_Tipo de Mov_Lote_Lancamento ganhou processo_judicial, processo_trabalhista e distribuicao_lucro, entre outros; três novos gatilhos de aprovação; bloco de fechamento juridico.
- Auditoria: 471 entidades (eram 402), 1.224 chaves estrangeiras diretas, 16 referências genéricas, 0 chaves estrangeiras sem alvo, 0 nomes duplicados, 0 entidades sem chave primária, 0 campos compostos, 0 campos duplicados, 0 entidades com vigência sem o trio de campos. Há 25 nomes de campo com tipos diferentes em módulos diferentes (por exemplo data e data/hora); são diferenças de contexto, não erros. Modelo entidade-relacional regerado: 14 módulos, 46 diagramas mais o índice mestre.

#### Conferência do S-2500 e do S-2501 contra o XSD oficial

Alberto enviou os esquemas XSD do S-1.3.00 (seis pacotes, de 27/04/2026 a 18/01/2027, segundo o nome dos arquivos) e o MOS consolidado. A conferência usou o pacote mais recente: evtProcTrab é o S-2500 e evtContProc é o S-2501. Entre os pacotes o S-2500 mudou em julho e em outubro (CBO e cargo, nome social, observações do contrato, tipos de contrato permitidos na Justiça Comum) e o S-2501 mudou em novembro e dezembro (validação de CPF e regra do código de receita 188951); o dicionário segue o último. Uma primeira conferência, feita antes com a documentação de um fornecedor, já tinha mostrado que o desenho estava incompleto; o XSD oficial mostrou mais, e o grupo Mov_Rh_Processo_Trabalhista* foi refeito por inteiro (21 entidades; seis eram do desenho aprovado):

- Mov_Rh_Processo_Trabalhista deixou de ser extensão 1:1 de Cad_Processo. Cada S-2500 tem um trabalhador, um processo pode ter vários, e o mesmo trabalhador pode ter mais de um S-2500 no processo (ideSeqTrab); a chave passou a ser própria (ID_Processo_Trabalhista).
- A remuneração do S-2500 (dtRemun, vrSalFx, undSalFixo, dscSalVar) estava modelada como a do S-1200 (remunPerApur). Corrigida.
- Origem do processo: judicial, CCP/Ninter e Justiça Comum (com cota patronal e vara obrigatórias); tipo de CCP, sindicato, data e responsável direto ficam no processo. UF, município e vara saem de Mov_Processo_Juizo, que já previa a transferência de vara.
- Contrato: os nove tipos de contrato (tpContr), os indicadores, cargo, função, regime, tempo parcial, duração, sucessão, desligamento, término de diretor não empregado (categoria 721), local de trabalho, estabelecimento e os períodos e valores (repercussão de 1 a 5, indenizações substitutivas). Tabelas próprias para observações, mudança de categoria, unicidade contratual, abono, período (bases de contribuição, grau de exposição, FGTS e mudança de categoria) e trabalho intermitente.
- S-2501: passou a ter a camada de trabalhador (o evento é do processo e admite vários), com bases por competência, códigos de receita do IRRF, imposto de renda (rendimentos, moléstia grave, RRA, despesas), advogados, dedução por dependente, pensão alimentícia, retenção com exigibilidade suspensa (por tipo de apuração) e deduções suspensas com beneficiários. Os dependentes de infoDep saem de Cad_Participante_Dependente.
- Campos do desenho aprovado que não existem no leiaute e saíram: Contribuicao_Previdenciaria_Devida (deriva da repercussão do contrato), Tipo_Aviso_Previo e Dias_Aviso_Previo no contrato do processo (só existe a data projetada do fim do aviso indenizado). Campos de cálculo do sistema (base e valor do FGTS, base do IRRF, desconto do trabalhador) ficaram na base da apuração, identificados como não pertencentes ao leiaute.
- As listas fechadas do XSD (origem, tipo de CCP, tempo parcial, unidade do salário, repercussão, grau de exposição, tipo de rendimento e outras) entraram como enumeração no campo; só tipo_contrato_processo_esocial ficou como domínio, com os nove valores. O XSD não traz as listas de códigos da Tabela 19 (motivo de desligamento), CBO e códigos de receita das contribuições; elas vêm das cargas oficiais.

Ajustes gerais além do desenho aprovado: pela regra de identidade + versão, os cadastros mestres referenciados receberam ID de versão; a tabela de conexões da Fase 0 foi atualizada com as referências ao Jurídico.

#### Pontos em aberto

- Leiautes do S-2500 e do S-2501: conferidos contra o XSD oficial (versão mais recente enviada). Não há mais ponto aberto neles, salvo a troca de versão do esquema, que o eSocial publica com frequência.
- Lista de códigos de receita do IRRF do S-2501 (593656, 056152 e 188951): o XSD lista os três, e o MOS só nomeia o 188951 (IRRF sobre RRA). O significado dos outros dois não foi lido.
- Quantidade de códigos de cada tabela oficial do eSocial e subcódigos do DARF: não conferidos.
- Resultado final das ADIs 7936 e 7982 contra a LC 224/2025: não confirmado; o desenho não depende dele.
- Prazos de guarda de documentos e demais parâmetros legais: entram provisórios e passam pela validação de RH e contador.
- Regime geral de bens imóveis (vindo do Bloco 2): aguarda o regulamento.

#### Próximo passo

Revisão final do conjunto dos três blocos e definição do plano de implementação.

## Documento 23: Validação do bloco 4: desenho

*Origem: documento 23 (`23-Validacao-Bloco4-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 4**

**Desenho do Bloco 4 --- Ente Federativo Responsável, S-1000 e
EFD-Reinf**

*O ente responsável da administração pública, o cadastro do empregador
no eSocial e os 23 eventos da EFD-Reinf 2.1.2b: cadastros do
contribuinte, dados de origem que faltavam nas notas e nos pagamentos,
suspensão de exigibilidade, lotes, fechamento e conciliação dos retornos
da Receita.*

Proposta para aprovação. Nada foi alterado nos documentos do dicionário;
a consolidação só acontece depois do comando \"consolidar\".

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
\"Atualizar campo\").*

1\. Escopo e Decisões Aplicadas

Este documento detalha o Bloco 4 da validação geral: o Ente Federativo
Responsável (EFR), o cadastro do empregador do eSocial (evento S-1000) e
os 23 eventos da EFD-Reinf, versão 2.1.2b (leiaute atualizado até a NT
03/2025), com as tabelas de 15/01/2026, a NT 04/2026 e o Manual do
Desenvolvedor versão 2.8 (25/08/2026, que adequa o envio ao CNPJ
alfanumérico).

Decisões de Alberto aplicadas: (1) modelar o EFR e o S-1000 completo,
com a carga do arquivo de entes federados que ele enviou; (2) modelar os
23 eventos da Reinf, sem deixar nenhum de fora; (3) completar a origem:
em vez de copiar para o dicionário cada grupo do leiaute, o desenho
acrescenta às notas, aos pagamentos e às retenções o que faltava para
que o evento saia deles, e guarda em separado o que é próprio do evento
(envio, lote, recibo, retorno); (4) dois cadastros de contribuinte, um
para o eSocial em Folha & RH e outro para a Reinf em Contabilidade &
Fiscal; (5) consolidar tudo em uma só rodada: Fase 0 revisão 46, Folha &
RH revisão 17, Contabilidade & Fiscal revisão 18 e Fase 8 --- Jurídico
revisão 2.

Material lido: o leiaute 2.1.2b completo, com o Anexo I (tabelas 01, 02,
03, 06, 07, 08, 09 e 10) e o Anexo II (regras), o controle de alterações
das versões 2.1.2a e 2.1.2b, as planilhas de tabelas de 15/01/2026
(natureza de rendimento e códigos de receita dos eventos R-4010, R-4020,
R-4040 e R-4080), a NT 04/2026, o Manual do Desenvolvedor 2.8, o XSD do
S-1000 (pacote S-1.3.00 de 18/01/2027), o capítulo do MOS sobre órgãos
públicos e o arquivo CSV de entes federados responsáveis (5.596 linhas).

Nota sobre a confiança do texto: o que está afirmado vem do leiaute, das
tabelas e do manual acima. Os XSD da Reinf não foram enviados; a
estrutura dos eventos foi conferida contra o texto do leiaute e não
contra o esquema oficial, e a conferência contra o XSD fica como ponto
em aberto (seção 15). As regras REGRA\_\* do Anexo II não foram
reproduzidas uma a uma: o desenho registra as que mudam a estrutura ou
que o motor de regras precisa aplicar antes do envio (seção 13).

Premissas de modelagem, as mesmas dos blocos anteriores: tabela oficial
só de código e descrição vira domínio de Cad_Classe_Sistema; tabela com
atributos vira entidade; lista fechada do leiaute entra como enumeração
no campo; código guarda zeros à esquerda e é texto; valor legal muda por
vigência e nunca por reescrita; o que o sistema calcula é \"calculado e
armazenado\"; carga oficial que diverge de edição do usuário vira
pendência e nunca sobrescreve; e os campos de inscrição aceitam CNPJ
alfanumérico de 14 posições.

2\. Como o Desenho Está Organizado

A Reinf declara fatos que já acontecem no ERP: uma nota de serviço com
retenção de INSS, um pagamento a autônomo com IRRF, a venda de produção
rural, o borderô de um espetáculo. O leiaute, porém, pede muito mais
detalhe do que o ERP guardava (o tipo de serviço da nota, o CNO da obra,
as deduções do beneficiário, o processo que suspende a retenção). O
desenho separa três camadas.

-   Origem: os fatos declaráveis. Cada fato é uma linha que nasce da
    nota, do pagamento ou da apuração e que o usuário e as regras
    conseguem corrigir antes do envio. É aqui que entram os campos que
    faltavam (seções 7, 8 e 9).

-   Evento: o registro do que foi montado, enviado e aceito.
    Mov_Reinf_Evento guarda o XML efetivamente transmitido, o recibo e a
    ligação com o evento retificado ou excluído; Mov_Reinf_Evento_Origem
    liga o evento aos fatos que ele carrega; Mov_Reinf_Lote registra o
    envio assíncrono (seção 10).

-   Retorno: o que a Receita devolve (R-9001, R-9005, R-9011 e R-9015),
    guardado por recibo, com os totais por código de receita, e
    conciliado com o que o ERP apurou (seção 11).

Os grupos do leiaute que só repetem dados que o ERP já tem não viram
entidade: o endereço do beneficiário no exterior vem do endereço do
participante, os dependentes vêm de Cad_Participante_Dependente, o
contato e o responsável vêm de Cad_Participante, a razão social das
empresas vêm do participante. O que o evento precisa em cópia fiel fica
no XML guardado em Mov_Reinf_Evento.

Mapa dos 23 eventos e das entidades que os sustentam:

  -------------------- ------------------------------------------ -------------
  **Evento da Reinf**  **Entidades**                              **Onde está**

  **R-1000 Informações Cad_Contribuinte_Reinf e                   *Seção 5.1.*
  do contribuinte**    Cad_Contribuinte_Reinf_Software_House      
                       (Contabilidade & Fiscal), com a            
                       classificação tributária no mesmo domínio  
                       do S-1000.                                 

  **R-1050 Entidades   Cad_Entidade_Ligada_Reinf.                 *Seção 5.2.*
  ligadas**                                                       

  **R-1070 Processos** Cad_Processo, Mov_Processo_Suspensao e     *Seção 5.3.
                       Mov_Processo_Juizo, do Jurídico.           Não cria
                       Cad_Processo ganha Autoria_Acao.           entidade
                                                                  nova.*

  **R-2010 Serviços    Mov_Reinf_Servico_Previdenciario (sentido  *Seção 7.1.*
  tomados**            tomado) e \_Tipo, ligados à nota de        
                       entrada.                                   

  **R-2020 Serviços    As mesmas duas entidades, no sentido       *Seção 7.1.*
  prestados**          prestado, ligadas à nota de saída.         

  **R-2030 e R-2040    Mov_Reinf_Repasse_Associacao_Desportiva,   *Seção 7.2.*
  Associação           um sentido para cada evento.               
  desportiva**                                                    

  **R-2050             Mov_Reinf_Comercializacao_Producao e       *Seção 7.3.*
  Comercialização de   \_Tipo; o item da nota de saída indica o   
  produção**           tipo de comercialização.                   

  **R-2055 Aquisição   Mov_Reinf_Aquisicao_Producao, ligada à     *Seção 7.4.*
  de produção rural**  nota de entrada do produtor.               

  **R-2060 CPRB**      Cad_Cprb_Atividade (Tabela 09),            *Seções 6.3 e
                       Mov_Reinf_Cprb_Apuracao e                  7.5.*
                       Mov_Reinf_Cprb_Ajuste.                     

  **R-3010 Espetáculos Mov_Reinf_Espetaculo, \_Boletim,           *Seção 7.6.*
  desportivos**        \_Ingresso e \_Outra_Receita.              

  **R-4010 Pagamentos  Mov_Reinf_Rendimento e os filhos de        *Seção 8.*
  a pessoa física**    dedução, isenção, decisão judicial,        
                       exterior e plano de saúde.                 

  **R-4020 Pagamentos  Mov_Reinf_Rendimento, com as retenções de  *Seção 8.*
  a pessoa jurídica**  Mov_Titulo_Retencao separadas por tributo. 

  **R-4040             Mov_Reinf_Rendimento sem participante.     *Seção 8.*
  Beneficiários não                                               
  identificados**                                                 

  **R-4080 Retenção no Mov_Reinf_Rendimento no sentido recebido,  *Seção 8.*
  recebimento**        com a fonte pagadora como contraparte.     

  **R-2098, R-2099 e   Mov_Reinf_Fechamento e dois blocos novos   *Seção 10.4.*
  R-4099 Fechamento e  em Cad_Bloco_Fechamento.                   
  reabertura**                                                    

  **R-9000 Exclusão**  Mov_Reinf_Evento com Operacao = exclusao,  *Seção 10.2.*
                       apontando o evento excluído.               

  **R-9001, R-9005,    Mov_Reinf_Retorno, \_Ocorrencia,           *Seção 11.*
  R-9011 e R-9015      \_Total_Previdenciario e \_Total_Retencao. 
  Retornos**                                                      

  **Suspensão de       Mov_Reinf_Suspensao, \_Deducao e           *Seção 9.*
  exigibilidade em     \_Deducao_Beneficiario.                    
  todos os eventos**                                              
  -------------------- ------------------------------------------ -------------

3\. Fase 0 --- Revisão 46

3.1. Ente Federativo Responsável

O ente federativo responsável (EFR) é a União, o Estado, o Distrito
Federal ou o Município a que a administração pública está subordinada. O
MOS (capítulo 20) e o item 7 do S-1000 tratam dele para os órgãos
públicos: na forma unificada, o S-1000 de um órgão traz outros CNPJs no
S-1005; na não unificada, cada raiz de CNPJ envia o seu S-1000 e o seu
fechamento; na administração direta federal (naturezas 101-5, 104-0,
107-4, 116-3 e 134-1) a inscrição enviada tem os 14 dígitos do CNPJ, e
não a raiz de 8. Um estabelecimento cadastrado no S-1005 com raiz de
CNPJ diferente da do S-1000 tem de pertencer ao mesmo EFR.

O EFR serve aos dois governos: o S-1000 informa cnpjEFR (obrigatório
para natureza jurídica do grupo 1, administração pública) e o R-1000
informa ideEFR e, quando o órgão é uma unidade autônoma, cnpjEFR. Por
isso a entidade sai de Folha & RH, onde eu a tinha proposto, e vai para
a Fase 0. Esta é a única mudança em relação ao módulo que Alberto
escolheu, e ela existe porque o cadastro é comum aos dois módulos que o
consomem (Folha & RH e Contabilidade & Fiscal) e a Fase 0 é onde ficam
os cadastros compartilhados.

O arquivo enviado por Alberto tem três colunas (CNPJ, UF e Ente
Federativo) e 5.596 linhas: a União (UF \"BR\"), o Governo do Distrito
Federal, os 26 governos estaduais e os municípios, sem CNPJ repetido. Em
1.870 linhas o CNPJ vem com 9 a 13 dígitos, porque o arquivo perdeu os
zeros à esquerda; a carga completa os zeros até 14 posições e rejeita o
que continuar diferente. O tipo do ente é deduzido na carga (UF \"BR\" é
a União, o nome que começa por \"Governo\" é estado ou Distrito Federal,
o resto é município); o município é casado por nome e UF, e o que não
casar vira pendência da carga, porque o sistema nunca escolhe sozinho.

Cad_Ente_Federativo_Responsavel

Nova. Tabela oficial dos entes federativos que podem ser responsáveis
por órgãos públicos no eSocial e na Reinf. Cadastro mestre, carregado
pelo mecanismo do Bloco 2 (Cad_Tabela_Oficial e
Mov_Carga_Tabela_Oficial).

*Vigência: sim --- o ente pode mudar de nome ou de CNPJ; o registro
antigo continua valendo para os períodos em que foi usado.*

  ------------------------ ------------------- ----------------------------------------
  **Campo**                **Tipo lógico**     **Descrição / regra**

  **ID_Ente_Federativo**   *identificador*     ---

  **Cnpj_Ente**            *código (14) ---    Texto com zeros à esquerda preservados e
                           identidade*         aceitando caracteres alfanuméricos (CNPJ
                                               alfanumérico, Manual do Desenvolvedor
                                               2.8).

  **Nome_Ente**            *texto*             Coluna \"Ente Federativo\" do arquivo de
                                               carga.

  **Tipo_Ente**            *enumeração {uniao, Deduzido na carga, conforme o texto
                           estado,             acima.
                           distrito_federal,   
                           municipio}*         

  **ID_Estado**            *referência         A União não tem UF.
                           (Cad_Estado,        
                           opcional)*          

  **ID_Municipio**         *referência         Preenchido só quando Tipo_Ente =
                           (Cad_Municipio,     municipio. Casado por nome e UF; o que
                           opcional)*          não casar fica como pendência.

  **Vigencia_Inicio**      *data*              Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*              Último dia em que esta versão vale
                                               (inclusive). Sempre preenchida:
                                               31/12/9999 quando o fim é indefinido
                                               (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*   Por que esta versão foi criada.
  ------------------------ ------------------- ----------------------------------------

3.2. Domínios novos em Cad_Classe_Sistema

Seis domínios novos, todos de tabelas oficiais numeradas da Reinf (os
textos completos vêm por carga oficial, no mecanismo de
Cad_Tabela_Oficial). A lista de códigos da Tabela 08, que eu tinha dito
não estar nos manuais enviados, está no Anexo I da Reinf (a Tabela 08 da
Reinf e a do eSocial são a mesma), e por isso o domínio é um só para os
dois governos.

  ------------------------------------------- ------------------------------------- ---------------------------
  **Domínio**                                 **Conteúdo**                          **Observação**

  **classificacao_tributaria_contribuinte**   Tabela 08, 19 códigos: 01, 02, 03,    *Os códigos 21 e 22 exigem
                                              04, 06, 07, 08, 09, 10, 11, 13, 14,   inscrição por CPF; os
                                              21, 22, 60, 70, 80, 85 e 99. Usado    demais, por CNPJ.*
                                              pelo S-1000 e pelo R-1000. Substitui  
                                              o nome                                
                                              classificacao_tributaria_esocial que  
                                              eu tinha proposto.                    

  **tipo_evento_reinf**                       Tabela 10, os 23 eventos de R-1000 a  *Usado por Mov_Reinf_Evento
                                              R-9015.                               e Mov_Reinf_Retorno.*

  **forma_tributacao_exterior**               Tabela 02, 11 códigos: 10, 11, 12, 13 *Para beneficiário
                                              e 30 (com retenção) e 40, 41, 42, 43, domiciliado no exterior.*
                                              44 e 50 (sem retenção).               

  **relacao_fonte_pagadora_exterior**         Tabela 03, 9 códigos: 500, 510, 520,  *Relação da fonte pagadora
                                              530, 540, 550, 560, 570 e 900.        com o beneficiário no
                                                                                    exterior (só R-4020).*

  **grupo_natureza_rendimento**               Os 11 grupos da Tabela 01, de 10 a    *Classifica
                                              20.                                   Cad_Natureza_Rendimento.*

  **codigo_ajuste_cprb**                      11 códigos de ajuste da CPRB          *Usado por
                                              (R-2060): regime de caixa,            Mov_Reinf_Cprb_Ajuste.*
                                              diferimento, adição de valores        
                                              diferidos, exportações diretas,       
                                              transporte internacional de cargas,   
                                              vendas canceladas e descontos         
                                              incondicionais, IPI, ICMS de          
                                              substituto, receita de infraestrutura 
                                              em concessão, aporte da Lei           
                                              11.079/2004 e demais ajustes.         
  ------------------------------------------- ------------------------------------- ---------------------------

Já existem e não mudam: tipo_servico_reinf (Tabela 06, 31 códigos de 9
dígitos) e codigo_suspensao_esocial (indicativos de suspensão, o mesmo
domínio para o eSocial e para a Reinf; o valor 14 existe só no eSocial).
A Tabela 07 (países) usa o código do Siscomex, que Cad_Pais já guarda em
Codigo_Siscomex; a carga apenas confere a lista. Um domínio existente
muda de valores: tipo_retencao_pagamento troca pis_cofins_csll_retido
por csll, cofins, pis_pasep e agregado_csll_cofins_pis, porque o R-4020
informa base e valor de cada um, ou do conjunto agregado (seção 12).

3.3. Blocos de fechamento, catálogo de tabelas oficiais e conexões

  ------------------------------ ------------------------------------- ------------------------
  **Onde**                       **O que muda**                        **Observação**

  **Cad_Bloco_Fechamento**       Dois blocos novos:                    *O R-3010 não tem
                                 reinf_previdenciario (série R-2000;   indicador no R-2099 e
                                 trava criação e alteração dos fatos   por isso é travado pela
                                 da contribuição previdenciária na     data do espetáculo
                                 competência fechada) e                dentro do bloco
                                 reinf_retencoes (série R-4000, idem   reinf_previdenciario.*
                                 para os fatos de retenção na fonte).  

  **Cad_Tabela_Oficial**         Entradas novas:                       *A Tabela 09 tem cerca
                                 entes_federativos_responsaveis        de 276 códigos e 1.106
                                 (arquivo CSV, carga manual),          linhas de vigência.*
                                 reinf_natureza_rendimento (Tabela 01  
                                 e planilhas de R-4010, R-4020, R-4040 
                                 e R-4080, de 15/01/2026),             
                                 reinf_tabelas_dominio (Tabelas 02,    
                                 03, 06, 07, 08 e 10) e                
                                 reinf_cprb_atividade (Tabela 09).     

  **Mov_Carga_Tabela_Oficial**   A NT 04/2026 acrescenta a natureza    *Ato legal: NT 04/2026.*
                                 11009 (R-4010 e R-4020, códigos de    
                                 receita 047305, 188904 e 189502) e a  
                                 natureza 20011 (R-4080, vigente a     
                                 partir de 01/10/2026), que não estão  
                                 na planilha de janeiro. A carga       
                                 registra o ato legal e trata as duas  
                                 como inclusões.                       

  **Conexões da Fase 0**         Cad_Ente_Federativo_Responsavel com   *Tabela de conexões da
                                 Cad_Estado e Cad_Municipio; o         Fase 0.*
                                 cadastro do empregador do eSocial com 
                                 Cad_Empresa, Cad_Natureza_Juridica e  
                                 o EFR; o cadastro do contribuinte da  
                                 Reinf com os mesmos.                  
  ------------------------------ ------------------------------------- ------------------------

4\. Folha & RH --- Revisão 17: o Cadastro do Empregador (S-1000)

O S-1000 informa os dados do empregador ao eSocial: um registro por
empresa e por vigência, com iniValid e fimValid transformados no trio de
vigência. Ele não existia no dicionário. As regras de \"só vale se\" do
XSD entram na descrição de cada campo e são validadas pelo motor de
regras antes do envio, junto com a validação de esquema já prevista. O
indicador indOptRegEletron deixa de ser enviado a partir de 02/2026
(validação do XSD); o campo fica só para o histórico.

Cad_Rh_Empregador_Esocial

Nova. O S-1000: dados do empregador no eSocial, um por empresa e por
vigência. A inscrição enviada vem do participante da matriz e tem 8
posições (raiz do CNPJ), ou 14 para a administração direta federal
(101-5, 104-0, 107-4, 116-3 e 134-1).

*Vigência: sim --- a classificação tributária, as opções e o EFR mudam
por decisão da empresa ou da lei; o histórico serve à retificação de
períodos passados.*

  --------------------------------------- ----------------------------------------- ------------------------------------------
  **Campo**                               **Tipo lógico**                           **Descrição / regra**

  **ID_Empregador_Esocial**               *identificador*                           ---

  **ID_Empresa**                          *referência (Cad_Empresa) --- identidade* ---

  **ID_Classificacao_Tributaria**         *referência (Cad_Classe_Sistema, domínio  classTrib, Tabela 08. Os códigos 21 e 22
                                          = classificacao_tributaria_contribuinte)* exigem inscrição por CPF (ver seção 14).
                                                                                    Para administração pública só valem 80, 85
                                                                                    e 99.

  **Indicador_Cooperativa**               *enumeração {nao_e, de_trabalho,          indCoop, valores 0 a 3. Só pode ser
                                          de_producao, outras}*                     diferente de 0 se a natureza jurídica for
                                                                                    214-3.

  **Indicador_Construtora**               *booleano*                                indConstr, obrigatório para pessoa
                                                                                    jurídica.

  **Indicador_Desoneracao_Folha**         *enumeração {nao_aplicavel,               indDesFolha, valores 0 a 2. O valor 1
                                          empresa_enquadrada,                       exige classTrib 02, 03 ou 99. O valor 2 só
                                          municipio_enquadrado}*                    vale para as naturezas 103-1, 106-6, 124-4
                                                                                    e 133-3.

  **Opcao_Contribuicao_Produtor_Rural**   *enumeração {comercializacao, folha},     indOpcCP, só para classTrib 07 ou 21.
                                          opcional*                                 Vazio significa comercialização.

  **Micro_Pequena_Empresa**               *booleano*                                indPorte. Não vale para classTrib 21 e 22.

  **Opcao_Registro_Eletronico**           *booleano, opcional*                      indOptRegEletron. Não é mais enviado a
                                                                                    partir de 02/2026; guardado só para o
                                                                                    histórico.

  **ID_Ente_Federativo_Responsavel**      *referência                               cnpjEFR. Obrigatório e exclusivo quando a
                                          (Cad_Ente_Federativo_Responsavel,         natureza jurídica é do grupo 1
                                          opcional)*                                (administração pública) da tabela CONCLA
                                                                                    (campo Grupo de Cad_Natureza_Juridica).

  **Forma_Envio_Orgao_Publico**           *enumeração {unificada, nao_unificada},   Vem do MOS, item 7.3, e não existe no XSD.
                                          opcional*                                 Na unificada, o S-1000 de um órgão traz
                                                                                    outros CNPJs no S-1005; na não unificada,
                                                                                    cada raiz envia o seu S-1000 e o seu
                                                                                    fechamento.

  **Data_Transformacao_Lei_11096**        *data, opcional*                          dtTrans11096. Tem de ser posterior a
                                                                                    21/11/2005 e não pode ser futura; não vale
                                                                                    para classTrib 21 e 22.

  **Tributa_Folha_Pis_Pasep**             *booleano*                                indTribFolhaPisPasep.

  **Pertence_Irrf**                       *booleano, opcional*                      indPertIRRF. Só para as naturezas 126-0,
                                                                                    127-9, 129-5 e 130-9.

  **Usa_Siafi**                           *booleano, opcional*                      indSiafi. Só para órgãos federais com as
                                                                                    naturezas 101-5, 104-0, 107-4, 110-4,
                                                                                    113-9, 116-3, 125-2, 128-7, 131-7, 134-1,
                                                                                    201-1 e 203-8.

  **Acordo_Isencao_Multa**                *booleano, opcional*                      infoOrgInternacional/indAcordoIsenMulta,
                                                                                    só para organismos internacionais.

  **Vigencia_Inicio**                     *data*                                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                        *data*                                    Último dia em que esta versão vale
                                                                                    (inclusive). Sempre preenchida: 31/12/9999
                                                                                    quando o fim é indefinido (versão
                                                                                    vigente).

  **Motivo_Vigencia**                     *texto, opcional*                         Por que esta versão foi criada.
  --------------------------------------- ----------------------------------------- ------------------------------------------

Cad_Rh_Empregador_Esocial_Isencao

Nova. Os dadosIsencao do S-1000 (certificado de entidade beneficente,
como o CEBAS, e similares), um por empresa e por vigência, opcional. A
vigência precisa estar contida na do S-1000.

*Vigência: sim --- o certificado é renovado periodicamente; cada
renovação é uma versão.*

  --------------------------------- ----------------- ----------------------------------------
  **Campo**                         **Tipo lógico**   **Descrição / regra**

  **ID_Isencao**                    *identificador*   ---

  **ID_Empresa**                    *referência       ---
                                    (Cad_Empresa) --- 
                                    identidade*       

  **Ministerio_Ou_Lei**             *texto (70)*      ideMinLei.

  **Numero_Certificado**            *texto (40)*      nrCertif.

  **Data_Emissao_Certificado**      *data*            dtEmisCertif.

  **Data_Vencimento_Certificado**   *data*            dtVencCertif. Gera alerta de vencimento
                                                      pelo mecanismo de notificações.

  **Numero_Protocolo_Renovacao**    *texto (40),      nrProtRenov.
                                    opcional*         

  **Data_Protocolo_Renovacao**      *data, opcional*  dtProtRenov.

  **Data_Dou**                      *data, opcional*  dtDou.

  **Pagina_Dou**                    *número,          pagDou, de 1 a 5 dígitos.
                                    opcional*         

  **Vigencia_Inicio**               *data*            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                  *data*            Último dia em que esta versão vale
                                                      (inclusive). Sempre preenchida:
                                                      31/12/9999 quando o fim é indefinido
                                                      (versão vigente).

  **Motivo_Vigencia**               *texto, opcional* Por que esta versão foi criada.
  --------------------------------- ----------------- ----------------------------------------

Cad_Rh_Estabelecimento_Esocial (S-1005) muda só na descrição: um
estabelecimento com raiz de CNPJ diferente da do S-1000 tem de pertencer
ao mesmo EFR, e essa raiz diferente só pode enviar o S-1000 e o evento
sem movimento. Fundos especiais sem personalidade jurídica que sejam
unidade pagadora entram aqui. A classificação tributária 21 e 22 (pessoa
física como empregadora) não é modelada, pelo mesmo motivo do R-1000:
Cad_Empresa é pessoa jurídica (seção 14).

5\. Contabilidade & Fiscal --- Revisão 18: Cadastros da Reinf (R-1000,
R-1050 e R-1070)

5.1. O contribuinte (R-1000)

O R-1000 é o cadastro do contribuinte na Reinf e precede todos os outros
eventos. Alberto decidiu manter dois cadastros, o do eSocial em Folha &
RH e o da Reinf aqui, porque cada governo tem a sua vigência (mês
inicial e final da validade) e alguns indicadores diferem: o indicador
de desoneração da folha vai de 0 a 2 no eSocial e só de 0 a 1 na Reinf,
e a lista de naturezas jurídicas do indicador de vínculo com a União
(indUniao, na Reinf) não é a mesma do indSiafi do S-1000. Para os dois
não se afastarem por acidente, o sistema cria o R-1000 a partir do
S-1000 vigente e, depois, alerta (sem bloquear) quando a classificação
tributária de um difere da do outro.

Só o declarante pessoa jurídica é modelado (Cad_Empresa é pessoa
jurídica). O leiaute admite declarante pessoa física (tpInsc = 2,
classificações 21 e 22, data de óbito, CAEPF); esse caso fica fora e
está listado na seção 14. Os campos de inscrição seguem o CNPJ
alfanumérico de 14 posições. A Reinf informa a raiz de 8 posições do
CNPJ, exceto na administração direta federal, em que informa os 14
dígitos.

Cad_Contribuinte_Reinf

Nova. O R-1000: dados do contribuinte na EFD-Reinf, um por empresa e por
vigência. O início e o fim da validade (iniValid e fimValid, formato
AAAA-MM) viram o trio de vigência: o início é sempre o primeiro dia do
mês e o fim, quando existe, o último dia do mês.

*Vigência: sim --- a classificação, os indicadores e o contato mudam por
decisão da empresa ou da lei; o histórico serve à retificação de
períodos passados.*

  ---------------------------------------- ----------------------------------------- ----------------------------------------
  **Campo**                                **Tipo lógico**                           **Descrição / regra**

  **ID_Contribuinte_Reinf**                *identificador*                           ---

  **ID_Empresa**                           *referência (Cad_Empresa) --- identidade* ---

  **ID_Classificacao_Tributaria**          *referência (Cad_Classe_Sistema, domínio  classTrib, Tabela 08, o mesmo domínio do
                                           = classificacao_tributaria_contribuinte)* S-1000.

  **Obrigada_Ecd**                         *booleano*                                indEscrituracao: a empresa é obrigada à
                                                                                     Escrituração Contábil Digital. Vem do
                                                                                     perfil fiscal da empresa.

  **Indicador_Desoneracao_Folha**          *enumeração {nao_aplicavel,               indDesoneracao, artigos 7º a 9º da Lei
                                           empresa_enquadrada}*                      12.546/2011. O valor empresa_enquadrada
                                                                                     só vale para as classificações 02, 03 e
                                                                                     99.

  **Acordo_Isencao_Multa**                 *booleano*                                indAcordoIsenMulta: existe acordo
                                                                                     internacional para isenção de multa.

  **Situacao_Pj**                          *enumeração {normal, extincao, fusao,     indSitPJ. Obrigatório e exclusivo para
                                           cisao, incorporacao}, opcional*           pessoa jurídica.

  **Vinculada_Uniao**                      *booleano, opcional*                      indUniao: órgão da administração federal
                                                                                     direta, autarquia, fundação, empresa
                                                                                     pública, sociedade de economia mista ou
                                                                                     entidade em que a União tem a maioria do
                                                                                     capital com voto, que recebe recursos do
                                                                                     Tesouro e registra a execução
                                                                                     orçamentária no Siafi. Obrigatório e
                                                                                     exclusivo para as naturezas 101-5,
                                                                                     104-0, 107-4, 110-4, 113-9, 116-3,
                                                                                     121-0, 122-8, 125-2, 126-0, 128-7,
                                                                                     131-7, 201-1 e 203-8.

  **Data_Transformacao_Fins_Lucrativos**   *data, opcional*                          dtTransfFinsLucr: transformação de
                                                                                     entidade beneficente de assistência
                                                                                     social isenta em sociedade com fins
                                                                                     lucrativos.

  **Pertence_Irrf**                        *booleano, opcional*                      indPertIRRF. Exclusivo para as naturezas
                                                                                     126-0, 127-9, 129-5 e 130-9.

  **Indicador_Efr**                        *booleano, opcional*                      ideEFR: verdadeiro quando o órgão é o
                                                                                     próprio EFR; falso quando é unidade
                                                                                     administrativa autônoma vinculada a um
                                                                                     EFR. A Receita valida a informação no
                                                                                     cadastro do CNPJ.

  **ID_Ente_Federativo_Responsavel**       *referência                               cnpjEFR. Obrigatório e exclusivo quando
                                           (Cad_Ente_Federativo_Responsavel,         Indicador_Efr é falso.
                                           opcional)*                                

  **ID_Participante_Contato**              *referência (Cad_Participante)*           A pessoa de contato para assuntos da
                                                                                     Reinf (nmCtt, cpfCtt, foneFixo, foneCel
                                                                                     e email). O leiaute exige nome e CPF e
                                                                                     ao menos um telefone; o sistema lê tudo
                                                                                     do cadastro do participante e barra o
                                                                                     envio se algo faltar.

  **Vigencia_Inicio**                      *data*                                    Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                         *data*                                    Último dia em que esta versão vale
                                                                                     (inclusive). Sempre preenchida:
                                                                                     31/12/9999 quando o fim é indefinido
                                                                                     (versão vigente).

  **Motivo_Vigencia**                      *texto, opcional*                         Por que esta versão foi criada.
  ---------------------------------------- ----------------------------------------- ----------------------------------------

Cad_Contribuinte_Reinf_Software_House

Nova. As empresas desenvolvedoras dos aplicativos que geram os arquivos
da Reinf (softHouse do R-1000, de 0 a 99). Para o Mlegate ERP a própria
Mlegate é a primeira; sistemas de terceiros que também transmitem
eventos entram como linhas adicionais.

*Vigência: sim --- acompanha a vigência do cadastro do contribuinte.*

  ------------------------------------ --------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**       **Descrição / regra**

  **ID_Software_House**                *identificador*       ---

  **ID_Empresa**                       *referência           ---
                                       (Cad_Empresa) ---     
                                       identidade*           

  **ID_Participante_Software_House**   *referência           CNPJ e razão social da desenvolvedora
                                       (Cad_Participante)*   (cnpjSoftHouse e nmRazao) saem do
                                                             participante.

  **Nome_Contato**                     *texto (70)*          nmCont.

  **Telefone**                         *código (13),         Somente números, com DDD e ao menos dez
                                       opcional*             dígitos.

  **Email**                            *texto (60),          ---
                                       opcional*             

  **Vigencia_Inicio**                  *data*                Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                     *data*                Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente).

  **Motivo_Vigencia**                  *texto, opcional*     Por que esta versão foi criada.
  ------------------------------------ --------------------- ----------------------------------------

5.2. Entidades ligadas (R-1050)

O R-1050 cadastra os fundos, clubes de investimento e sociedades em
conta de participação (SCP) a que os pagamentos dos eventos R-4010 e
R-4020 se referem. O CNPJ do fundo ou clube tem de ter a CNAE 6499-9/01,
6470-1/01, 6470-1/02 ou 6470-1/03 e o número de ordem 0001, e a situação
cadastral não pode ser baixada nem nula em pelo menos um dia da
validade. A entidade ligada é participante (D-2).

Cad_Entidade_Ligada_Reinf

Nova. O R-1050: uma entidade ligada ao contribuinte, por vigência.

*Vigência: sim --- o cadastro vale por período (iniValid e fimValid,
formato AAAA-MM).*

  ------------------------ --------------------------------- ----------------------------------------
  **Campo**                **Tipo lógico**                   **Descrição / regra**

  **ID_Entidade_Ligada**   *identificador*                   ---

  **ID_Empresa**           *referência (Cad_Empresa) ---     O contribuinte que administra o fundo ou
                           identidade*                       clube, ou que é sócio ostensivo da SCP.

  **ID_Participante**      *referência (Cad_Participante)*   A entidade ligada (cnpjLig).

  **Tipo_Entidade**        *enumeração {fundo_investimento,  tpEntLig, valores 1 a 4.
                           fundo_investimento_imobiliario,   
                           clube_investimento,               
                           sociedade_conta_participacao}*    

  **Vigencia_Inicio**      *data*                            Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                            Último dia em que esta versão vale
                                                             (inclusive). Sempre preenchida:
                                                             31/12/9999 quando o fim é indefinido
                                                             (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*                 Por que esta versão foi criada.
  ------------------------ --------------------------------- ----------------------------------------

5.3. Processos (R-1070) --- sem entidade nova

O R-1070 informa os processos administrativos e judiciais que suspendem
a exigibilidade de tributo ou dão direito a compensação, e os demais
eventos apontam para ele (nrProc e codSusp). Os dados já existem no
Jurídico: Cad_Processo (tpProc e nrProc), Mov_Processo_Suspensao
(codSusp, indSusp, dtDecisao e indDeposito) e Mov_Processo_Juizo
(ufVara, codMunic e idVara). Falta um campo, que entra na revisão 2 do
Jurídico:

Cad_Processo

Alterada. Um campo novo na Fase 8 --- Jurídico.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  ------------------ ------------------------ ----------------------------------------
  **Campo**          **Tipo lógico**          **Descrição / regra**

  **Autoria_Acao**   *enumeração              indAutoria do R-1070: a ação é do
                     {proprio_contribuinte,   próprio contribuinte ou de terceiro
                     terceiro}, opcional*     (outra entidade, empresa ou pessoa) em
                                              que o contribuinte é beneficiário.
                                              Obrigatório quando o processo alimenta o
                                              R-1070.
  ------------------ ------------------------ ----------------------------------------

Regras do R-1070 que o sistema aplica antes do envio: o número do
processo tem no máximo 21 posições e é válido segundo o formato do
processo (CNJ ou NUP); cada processo admite de 1 a 50 indicativos de
suspensão; e nenhum evento de fato (R-2010, R-2020, R-2030, R-2040,
R-2050, R-2055, R-2060, R-3010, R-4010, R-4020, R-4040 ou R-4080) pode
citar processo ou código de suspensão que ainda não tenha sido aceito
num R-1070 com vigência que cubra o período. A vigência de
Mov_Processo_Suspensao é a da eficácia da decisão; o intervalo enviado
no R-1070 sai dela, arredondado para meses inteiros.

6\. Tabelas Oficiais da Reinf

6.1. Natureza de rendimento (Tabela 01)

A Tabela 01 tem 297 códigos em 11 grupos e dita, para cada natureza, o
que o evento pode conter: quem pode declarar (pessoa física ou
jurídica), se aceita fundo ou clube de investimento, décimo terceiro e
rendimento recebido acumuladamente (RRA), quais tipos de dedução e de
isenção são permitidos, e se aceita beneficiário no exterior.
Cad_Natureza_Rendimento hoje guarda só código, descrição e evento. Ela
ganha esses atributos, e os tipos de dedução e de isenção permitidos,
que formam uma lista, ganham entidade própria.

Cad_Natureza_Rendimento

Alterada. Campos novos vindos da Tabela 01; Evento_Reinf sai porque cada
linha de código de receita já diz a que evento pertence (uma natureza
pode aparecer em mais de um evento).

*Vigência: sim --- já vigente; a natureza tem início e fim de vigência
na tabela oficial.*

  ----------------------------------------- ----------------------------- -----------------------------------------
  **Campo**                                 **Tipo lógico**               **Descrição / regra**

  **ID_Grupo_Natureza**                     *referência                   Novo. Grupos 10 a 20 da Tabela 01.
                                            (Cad_Classe_Sistema, domínio  
                                            = grupo_natureza_rendimento)* 

  **Declarante_Permitido**                  *enumeração {pessoa_juridica, Novo. Coluna Declarante. No arquivo de
                                            pessoa_fisica_ou_juridica}*   15/01/2026, 244 naturezas são só de
                                                                          pessoa jurídica e 53 de ambos.

  **Aceita_Fci**                            *booleano*                    Novo. Coluna FCI: aceita fundo ou clube
                                                                          de investimento.

  **Aceita_Decimo_Terceiro**                *booleano*                    Novo. Coluna 13º.

  **Aceita_Rra**                            *booleano*                    Novo. Coluna RRA.

  **Residencia_Exterior_Pessoa_Fisica**     *enumeração                   Novo. Coluna País Exterior --- PF (O, F,
                                            {somente_exterior,            N e N/A): vale para o R-4010.
                                            brasil_ou_exterior,           
                                            somente_brasil, nao_aceita}*  

  **Residencia_Exterior_Pessoa_Juridica**   *enumeração                   Novo. Coluna País Exterior --- PJ: vale
                                            {somente_exterior,            para o R-4020.
                                            brasil_ou_exterior,           
                                            somente_brasil, nao_aceita}*  

  **Evento_Reinf**                          *---*                         Aposentado. Substituído pelo Evento_Reinf
                                                                          de cada linha de
                                                                          Cad_Natureza_Rendimento_Codigo_Receita.
  ----------------------------------------- ----------------------------- -----------------------------------------

Cad_Natureza_Rendimento_Tipo_Permitido

Nova. Os tipos de dedução e de isenção que a Tabela 01 permite para cada
natureza (colunas Deduções e Rendim. isento). O R-4010 só aceita os
tipos que a natureza permite.

*Vigência: sim --- acompanha a versão da natureza.*

  ---------------------------- ---------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**              **Descrição / regra**

  **ID_Tipo_Permitido**        *identificador*              ---

  **ID_Natureza_Rendimento**   *referência                  ---
                               (Cad_Natureza_Rendimento)*   

  **Categoria**                *enumeração {deducao,        ---
                               isencao}*                    

  **Codigo_Tipo**              *código (2)*                 Categoria = deducao: valor de
                                                            indTpDeducao (1 previdência oficial, 2
                                                            previdência privada, 3 Fapi, 4 Funpresp,
                                                            5 pensão alimentícia, 7 dependentes, 8
                                                            desconto simplificado mensal). Categoria
                                                            = isencao: valor de tpIsencao (1 a 8,
                                                            10, 11 e 99), conforme
                                                            Mov_Reinf_Rendimento_Isento.

  **Vigencia_Inicio**          *data*                       Primeiro dia em que esta versão vale.

  **Vigencia_Fim**             *data*                       Último dia em que esta versão vale
                                                            (inclusive). Sempre preenchida:
                                                            31/12/9999 quando o fim é indefinido
                                                            (versão vigente).

  **Motivo_Vigencia**          *texto, opcional*            Por que esta versão foi criada.
  ---------------------------- ---------------------------- ----------------------------------------

6.2. Códigos de receita por natureza

As planilhas de R-4010, R-4020, R-4040 e R-4080 dão, para cada natureza,
o tributo, o código de receita do DARF, o período de apuração e a
vigência, e distinguem o pagamento a residente no exterior (que se apura
por dia) do pagamento no Brasil. Nas planilhas do R-4020 há ainda a
coluna Classificação tributária 85, que aparece em pares S e N da mesma
natureza, com códigos de receita que diferem no último dígito (por
exemplo 622806 e 622805). O leiaute não explica a coluna; a leitura mais
provável é que o código muda conforme o declarante tenha ou não a
classificação 85 (administração pública), e o desenho a guarda como
enumeração para conferência com o contador. O código de receita tem 6
dígitos: o campo Codigo_Receita do dicionário tem 4, o que é um erro que
a consolidação corrige (também em Mov_Titulo_Retencao).

Cad_Natureza_Rendimento_Codigo_Receita

Alterada. Cada linha passa a representar uma combinação de natureza,
evento, tributo, residência e classificação, com o código de receita e o
período de apuração.

*Vigência: sim --- já vigente; o que muda é o conjunto de campos.*

  -------------------------------- ------------------------------ ----------------------------------------
  **Campo**                        **Tipo lógico**                **Descrição / regra**

  **Codigo_Receita**               *código (6)*                   Alterado de código (4) para código (6).
                                                                  Código de receita do DARF, com zeros à
                                                                  esquerda preservados.

  **Evento_Reinf**                 *enumeração {r4010, r4020,     Novo. O evento a que a linha pertence.
                                   r4040, r4080}*                 

  **Tributo**                      *enumeração {irpf, rra, irpj,  Novo. Coluna Tributo das planilhas: irpf
                                   csll, cofins, pis_pasep,       e rra no R-4010; irpj, csll, cofins,
                                   agregado}*                     pis_pasep e agregado no R-4020; irpj nos
                                                                  R-4040 e R-4080.

  **Residencia_Fiscal_Exterior**   *booleano*                     Novo. Verdadeiro para o pagamento a
                                                                  residente ou domiciliado no exterior.

  **Aplica_Classificacao_85**      *enumeração {nao_se_aplica,    Novo, só R-4020. Interpretação a
                                   declarante_classificacao_85,   confirmar, conforme o texto acima.
                                   demais_declarantes}, opcional* 

  **Periodo_Apuracao**             *enumeração {mensal,           Novo. Como o tributo é apurado. O
                                   decendial, semanal, quinzenal, pagamento a residente no exterior é
                                   diario}*                       diário.
  -------------------------------- ------------------------------ ----------------------------------------

6.3. Atividades da CPRB (Tabela 09)

A Tabela 09 lista as atividades, produtos e serviços sujeitos à
contribuição previdenciária sobre a receita bruta, com alíquota, código
de receita e vigência: cerca de 276 códigos e 1.106 linhas de vigência.
Como a alíquota muda por ano (por exemplo, a atividade de TI e TIC passa
de 4,5% a 3,6%, 2,7% e 1,8% entre 2018 e 2027), cada linha de vigência é
uma versão da atividade. Alguns códigos são o próprio NCM do produto,
com 8 dígitos.

Cad_Cprb_Atividade

Nova. Tabela 09 da Reinf.

*Vigência: sim --- a alíquota e o código de receita mudam por lei; cada
mudança é uma versão.*

  ----------------------- ------------------------------- ----------------------------------------
  **Campo**               **Tipo lógico**                 **Descrição / regra**

  **ID_Cprb_Atividade**   *identificador*                 ---

  **Codigo**              *código (8) --- identidade*     codAtivEcon.

  **Descricao**           *texto*                         ---

  **ID_Nomenclatura**     *referência                     Preenchido quando a linha da tabela traz
                          (Cad_Nomenclatura_Mercadoria,   o NCM.
                          opcional)*                      

  **Aliquota**            *número*                        Percentual da CPRB para a vigência.

  **Codigo_Receita**      *código (6)*                    Código de receita da contribuição.

  **Vigencia_Inicio**     *data*                          Primeiro dia em que esta versão vale.

  **Vigencia_Fim**        *data*                          Último dia em que esta versão vale
                                                          (inclusive). Sempre preenchida:
                                                          31/12/9999 quando o fim é indefinido
                                                          (versão vigente).

  **Motivo_Vigencia**     *texto, opcional*               Por que esta versão foi criada.
  ----------------------- ------------------------------- ----------------------------------------

7\. Origem --- Contribuição Previdenciária (R-2010 a R-2060 e R-3010)

A série R-2000 declara a contribuição previdenciária que a empresa
retém, sofre ou deve por atividades específicas. Cada evento é montado a
partir de fatos que o ERP conhece pelas notas fiscais, pelas retenções e
pela apuração. As entidades desta seção são esses fatos, no nível de
detalhe que o leiaute pede. Os totais do cabeçalho de cada evento
(vlrTotalBruto, vlrTotalBaseRet, vlrTotalRetPrinc e semelhantes) são
somas dos fatos e não são guardados: o evento os recalcula no momento da
montagem.

7.1. Serviços com retenção de INSS (R-2010 e R-2020)

O R-2010 declara o serviço tomado com cessão de mão de obra ou
empreitada, e o R-2020 o serviço prestado; os dois são espelhos. A
retenção é de 11% da base, ou de 3,5% quando o prestador é contribuinte
da CPRB, e há um adicional sobre os serviços prestados por segurados em
condições especiais (4% sobre os de 15 anos, 3% sobre os de 20 e 2%
sobre os de 25). Hoje o dicionário registra a retenção por baixa de
título, com o tipo de serviço e o CNO. A Reinf exige o dado por nota
fiscal, na competência de emissão, e por tipo de serviço dentro da nota,
com base, retenção principal, adicional, retenção da subcontratada e o
valor não retido por decisão. Os percentuais são parâmetros com vigência
do motor de regras, não constantes.

A nota fiscal fornece série, número, data de emissão e valor bruto. A
série da nota de entrada e da de saída hoje tem no máximo 3 caracteres,
e o campo serie da Reinf aceita até 5 (série da nota fiscal, da fatura
ou do Recibo Provisório de Serviço): a consolidação amplia Serie para
até 5 nas duas notas (seção 12).

Mov_Reinf_Servico_Previdenciario

Nova. Uma nota fiscal de serviço sujeita à retenção previdenciária, no
sentido tomado (R-2010, nota de entrada) ou prestado (R-2020, nota de
saída).

*Vigência: não --- é um fato ligado à nota; uma correção altera o
registro antes do envio, e depois do envio gera retificação do evento.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **ID_Servico_Previdenciario**     *identificador*             ---

  **Sentido**                       *enumeração {tomado,        ---
                                    prestado}*                  

  **ID_Nota_Fiscal_Entrada**        *referência                 Obrigatório e exclusivo no sentido
                                    (Mov_Nota_Fiscal_Entrada,   tomado.
                                    opcional)*                  

  **ID_Nota_Fiscal_Saida**          *referência                 Obrigatório e exclusivo no sentido
                                    (Mov_Nota_Fiscal_Saida,     prestado.
                                    opcional)*                  

  **ID_Filial**                     *referência (Cad_Filial)*   O estabelecimento contratante
                                                                (ideEstabObra, R-2010) ou prestador
                                                                (ideEstabPrest, R-2020). Não pode ser o
                                                                próprio prestador ou tomador da nota.

  **ID_Participante_Contraparte**   *referência                 O prestador (cnpjPrestador, R-2010) ou o
                                    (Cad_Participante)*         tomador (R-2020). No R-2010 não pode
                                                                pertencer ao declarante.

  **Indicador_Obra**                *enumeração {nao_e_obra,    indObra, valores 0 a 2. No R-2010,
                                    empreitada_total,           nao_e_obra usa o CNPJ do declarante como
                                    empreitada_parcial}*        estabelecimento; empreitada_total exige
                                                                um CNO de propriedade do prestador;
                                                                empreitada_parcial, um CNO do
                                                                declarante.

  **Cno**                           *código (30), opcional*     Cadastro Nacional de Obras. Obrigatório
                                                                quando Indicador_Obra não é nao_e_obra e
                                                                o estabelecimento ou tomador é
                                                                identificado por CNO.

  **Prestador_Contribuinte_Cprb**   *booleano, opcional*        indCPRB, só no sentido tomado.
                                                                Verdadeiro reduz a retenção de 11% para
                                                                3,5%. Vem do cadastro do prestador
                                                                quando ele é participante do grupo;
                                                                senão é informado.

  **Competencia_Apuracao**          *competência*               Calculado e armazenado: mês da data de
                                                                emissão da nota (perApur). O evento
                                                                inclui só as notas do mês.

  **Observacao**                    *texto (250), opcional*     obs da nota no evento.
  --------------------------------- --------------------------- ----------------------------------------

Mov_Reinf_Servico_Previdenciario_Tipo

Nova. Um tipo de serviço dentro da nota (infoTpServ, de 1 a 9 por nota),
com a base, a retenção e o adicional.

*Vigência: não --- é um fato ligado à nota.*

  ---------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**                       **Descrição / regra**

  **ID_Servico_Tipo**                *identificador*                       ---

  **ID_Servico_Previdenciario**      *referência                           ---
                                     (Mov_Reinf_Servico_Previdenciario)*   

  **ID_Tipo_Servico**                *referência (Cad_Classe_Sistema,      tpServico, Tabela 06.
                                     domínio = tipo_servico_reinf)*        

  **Valor_Base_Retencao**            *número*                              vlrBaseRet.

  **Valor_Retencao**                 *número*                              vlrRetencao: 11% ou 3,5% da base, e
                                                                           nunca mais que 11%.

  **Valor_Retencao_Subcontratada**   *número, opcional*                    vlrRetSub. Não pode ser maior que
                                                                           Valor_Retencao.

  **Valor_Nao_Retido_Principal**     *número, opcional*                    vlrNRetPrinc: a retenção principal que
                                                                           deixou de ser feita, ou foi depositada
                                                                           em juízo, por decisão. A decisão fica em
                                                                           Mov_Reinf_Suspensao.

  **Valor_Servicos_15**              *número, opcional*                    vlrServicos15: serviços de segurados que
                                                                           dão aposentadoria especial aos 15 anos.

  **Valor_Servicos_20**              *número, opcional*                    vlrServicos20.

  **Valor_Servicos_25**              *número, opcional*                    vlrServicos25. A soma dos três não pode
                                                                           ser maior que Valor_Base_Retencao.

  **Valor_Adicional**                *número, opcional*                    vlrAdicional: 4% do de 15 anos mais 3%
                                                                           do de 20 mais 2% do de 25.

  **Valor_Nao_Retido_Adicional**     *número, opcional*                    vlrNRetAdic.
  ---------------------------------- ------------------------------------- ----------------------------------------

7.2. Recursos de associação desportiva (R-2030 e R-2040)

O R-2030 é enviado pela associação desportiva que mantém equipe de
futebol profissional e declara os recursos que recebeu de empresas a
título de patrocínio, licenciamento de marcas, publicidade, propaganda e
transmissão de espetáculos, com a retenção que essas empresas fizeram. O
R-2040 é o espelho, enviado pela empresa que repassou. Os dois têm a
mesma forma e por isso são uma entidade só, com o sentido. Uma empresa
domiciliada no exterior e sem CNPJ (recEmprExt e nmEmprExt do R-2030) é
participante estrangeiro; não há campo próprio.

Mov_Reinf_Repasse_Associacao_Desportiva

Nova. Um repasse de recurso de ou para associação desportiva que mantém
equipe de futebol profissional.

*Vigência: não --- é um fato.*

  --------------------------------- -------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                  **Descrição / regra**

  **ID_Repasse_Associacao**         *identificador*                  ---

  **Sentido**                       *enumeração {recebido,           recebido alimenta o R-2030; repassado, o
                                    repassado}*                      R-2040.

  **ID_Filial**                     *referência (Cad_Filial)*        O estabelecimento que recebeu (R-2030)
                                                                     ou repassou (R-2040).

  **ID_Participante_Contraparte**   *referência (Cad_Participante)*  A empresa que repassou o recurso
                                                                     (cnpjOrigRecurso, R-2030) ou a
                                                                     associação desportiva que o recebeu
                                                                     (cnpjAssocDesp, R-2040).

  **Competencia_Apuracao**          *competência*                    Calculado e armazenado a partir da data
                                                                     do recurso.

  **Tipo_Repasse**                  *enumeração {patrocinio,         tpRepasse, valores 1 a 5.
                                    licenciamento_marcas_simbolos,   
                                    publicidade, propaganda,         
                                    transmissao_espetaculos}*        

  **Descricao**                     *texto (20)*                     descRecurso.

  **Valor_Bruto**                   *número*                         vlrBruto.

  **Valor_Retencao**                *número*                         vlrRetApur: contribuição previdenciária
                                                                     retida. O que deixou de ser retido por
                                                                     decisão vai em Mov_Reinf_Suspensao.
  --------------------------------- -------------------------------- ----------------------------------------

7.3. Comercialização da produção (R-2050)

O produtor rural pessoa jurídica e a agroindústria declaram a receita
bruta da comercialização da produção, por tipo (produção própria,
produção isenta da Lei 13.606/2018, venda a entidade do Programa de
Aquisição de Alimentos e mercado externo), e a contribuição
previdenciária, o RAT e o Senar que dela resultam. A origem é o item da
nota de saída, que ganha o tipo de comercialização (seção 12). As
alíquotas de CP, RAT e Senar são parâmetros com vigência.

Mov_Reinf_Comercializacao_Producao

Nova. A apuração mensal de um estabelecimento (R-2050). É recalculada a
partir dos itens de saída marcados e fica travada com o fechamento do
bloco reinf_previdenciario.

*Vigência: não --- é um fato mensal; uma correção gera retificação do
evento.*

  --------------------------------------- ----------------- ----------------------------------------
  **Campo**                               **Tipo lógico**   **Descrição / regra**

  **ID_Comercializacao_Producao**         *identificador*   ---

  **ID_Filial**                           *referência       O estabelecimento que comercializou a
                                          (Cad_Filial)*     produção (CNPJ).

  **Competencia_Apuracao**                *competência*     ---

  **Valor_Receita_Bruta_Total**           *número*          Calculado e armazenado: soma dos valores
                                                            por tipo (vlrRecBrutaTotal).

  **Valor_Contribuicao_Previdenciaria**   *número*          Calculado e armazenado (vlrCPApur).

  **Valor_Rat**                           *número*          Calculado e armazenado (vlrRatApur, o
                                                            GILRAT).

  **Valor_Senar**                         *número*          Calculado e armazenado (vlrSenarApur).
  --------------------------------------- ----------------- ----------------------------------------

Mov_Reinf_Comercializacao_Producao_Tipo

Nova. A receita bruta da comercialização por tipo (tipoCom, de 1 a 4 por
estabelecimento e mês).

*Vigência: não --- é um fato.*

  --------------------------------- --------------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                         **Descrição / regra**

  **ID_Comercializacao_Tipo**       *identificador*                         ---

  **ID_Comercializacao_Producao**   *referência                             ---
                                    (Mov_Reinf_Comercializacao_Producao)*   

  **Tipo_Comercializacao**          *enumeração {producao_propria,          indCom, valores 1, 7, 8 e 9.
                                    producao_isenta_lei_13606,              
                                    entidade_paa, mercado_externo}*         

  **Valor_Receita_Bruta**           *número*                                vlrRecBruta.
  --------------------------------- --------------------------------------- ----------------------------------------

7.4. Aquisição de produção rural (R-2055)

Quem adquire produção rural de produtor pessoa física ou segurado
especial, ou de produtor pessoa jurídica no caso de entidade executora
do PAA, desconta e declara a contribuição previdenciária, o RAT e o
Senar. O leiaute agrupa por produtor e por tipo de aquisição; o fato é
gravado por nota e por tipo, e o evento soma. A origem é a nota de
entrada do produtor.

Mov_Reinf_Aquisicao_Producao

Nova. Uma aquisição de produção rural, por nota e por tipo (detAquis).

*Vigência: não --- é um fato.*

  ------------------------------ ----------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**               **Descrição / regra**

  **ID_Aquisicao_Producao**      *identificador*               ---

  **ID_Nota_Fiscal_Entrada**     *referência                   A nota de entrada do produtor, quando
                                 (Mov_Nota_Fiscal_Entrada,     existe.
                                 opcional)*                    

  **ID_Filial**                  *referência (Cad_Filial)*     O estabelecimento adquirente (CNPJ).

  **ID_Participante_Produtor**   *referência                   O produtor rural, pessoa física ou
                                 (Cad_Participante)*           jurídica (CPF ou CNPJ).

  **Opcao_Contribuicao_Folha**   *booleano, opcional*          indOpcCP: o produtor optou pela
                                                               contribuição sobre a folha; vazio
                                                               significa comercialização. Copiado do
                                                               S-1000 do produtor quando ele é do
                                                               grupo; senão é informado.

  **Competencia_Apuracao**       *competência*                 ---

  **Tipo_Aquisicao**             *enumeração                   indAquis, valores 1 a 7. Produtor pessoa
                                 {pf_ou_segurado_especial,     jurídica só aceita pj_por_entidade_paa e
                                 pf_por_entidade_paa,          pj_por_entidade_paa_isenta; pessoa
                                 pj_por_entidade_paa,          física ou segurado especial aceita os
                                 pf_isenta_lei_13606,          demais. Declarante pessoa física só
                                 pf_por_entidade_paa_isenta,   aceita pf_ou_segurado_especial,
                                 pj_por_entidade_paa_isenta,   pf_isenta_lei_13606 e pf_exportacao.
                                 pf_exportacao}*               

  **Valor_Bruto**                *número*                      vlrBruto.

  **Valor_Cp_Descontada**        *número*                      vlrCPDescPR.

  **Valor_Rat_Descontada**       *número*                      vlrRatDescPR.

  **Valor_Senar_Descontada**     *número*                      vlrSenarDesc. O que deixou de ser
                                                               descontado por processo vai em
                                                               Mov_Reinf_Suspensao.
  ------------------------------ ----------------------------- ----------------------------------------

7.5. Contribuição previdenciária sobre a receita bruta (R-2060)

A empresa desonerada declara, por estabelecimento, a receita bruta de
cada atividade da Tabela 09, as exclusões e adições, a base e a CPRB
apurada, mais os ajustes de redução e de acréscimo. A receita vem dos
itens de nota de saída cujo produto ou serviço aponta uma atividade da
tabela; para isso Cad_Produto_Servico ganha ID_Cprb_Atividade (seção
12).

Mov_Reinf_Cprb_Apuracao

Nova. A apuração da CPRB de uma atividade, num estabelecimento e mês
(tipoCod).

*Vigência: não --- é um fato mensal.*

  ----------------------------- ----------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**         **Descrição / regra**

  **ID_Cprb_Apuracao**          *identificador*         ---

  **ID_Filial**                 *referência             ---
                                (Cad_Filial)*           

  **Competencia_Apuracao**      *competência*           ---

  **ID_Cprb_Atividade**         *referência             codAtivEcon.
                                (Cad_Cprb_Atividade)*   

  **Valor_Receita_Atividade**   *número*                vlrRecBrutaAtiv.

  **Valor_Exclusoes**           *número*                vlrExcRecBruta.

  **Valor_Adicoes**             *número*                vlrAdicRecBruta.

  **Valor_Base_Calculo**        *número*                Calculado e armazenado: receita menos
                                                        exclusões mais adições (vlrBcCPRB).

  **Valor_Cprb_Apurada**        *número, opcional*      Calculado e armazenado: base vezes a
                                                        alíquota vigente da atividade
                                                        (vlrCPRBapur).
  ----------------------------- ----------------------- ----------------------------------------

Mov_Reinf_Cprb_Ajuste

Nova. Um ajuste de redução ou de acréscimo da CPRB (tipoAjuste).

*Vigência: não --- é um fato.*

  ---------------------- ---------------------------- ----------------------------------------
  **Campo**              **Tipo lógico**              **Descrição / regra**

  **ID_Cprb_Ajuste**     *identificador*              ---

  **ID_Cprb_Apuracao**   *referência                  ---
                         (Mov_Reinf_Cprb_Apuracao)*   

  **Tipo_Ajuste**        *enumeração {reducao,        tpAjuste, valores 0 e 1.
                         acrescimo}*                  

  **ID_Codigo_Ajuste**   *referência                  codAjuste, 11 códigos.
                         (Cad_Classe_Sistema, domínio 
                         = codigo_ajuste_cprb)*       

  **Valor_Ajuste**       *número*                     vlrAjuste.

  **Descricao**          *texto (20)*                 descAjuste.

  **Mes_Referencia**     *competência*                dtAjuste: o mês do ajuste, que pode ser
                                                      diferente do mês do evento.
  ---------------------- ---------------------------- ----------------------------------------

7.6. Receita de espetáculos desportivos (R-3010)

O R-3010 tem uma particularidade: o período é uma data, a do espetáculo,
e não um mês. O promotor declara os boletins do espetáculo, a receita de
ingressos e as outras receitas, e a contribuição sobre a receita bruta.
O clube mandante e o visitante são participantes (o visitante pode ser
só um nome). O R-3010 não entra no fechamento do R-2099.

Mov_Reinf_Espetaculo

Nova. Os totais de um espetáculo desportivo declarado por um
estabelecimento promotor, numa data (receitaTotal).

*Vigência: não --- é um fato por data.*

  --------------------------------------- ----------------- ----------------------------------------
  **Campo**                               **Tipo lógico**   **Descrição / regra**

  **ID_Espetaculo**                       *identificador*   ---

  **ID_Filial**                           *referência       O estabelecimento promotor (CNPJ).
                                          (Cad_Filial)*     

  **Data_Apuracao**                       *data*            dtApuracao: a data de realização do
                                                            espetáculo. Não pode ser futura.

  **Valor_Receita_Bruta_Total**           *número*          Calculado e armazenado: soma dos
                                                            ingressos e das outras receitas de todos
                                                            os boletins (vlrReceitaTotal).

  **Valor_Contribuicao_Previdenciaria**   *número*          Calculado e armazenado (vlrCP).

  **Valor_Receita_Clubes**                *número*          vlrReceitaClubes: a parte da receita
                                                            destinada aos clubes participantes.

  **Valor_Retido_Parcelamento**           *número*          vlrRetParc: valor retido do clube para
                                                            amortizar o parcelamento especial da Lei
                                                            8.641/1993. Zero quando não há retenção.
  --------------------------------------- ----------------- ----------------------------------------

Mov_Reinf_Espetaculo_Boletim

Nova. Um boletim do espetáculo (de 1 em diante por espetáculo).

*Vigência: não --- é um fato.*

  ------------------------------- ------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**           **Descrição / regra**

  **ID_Boletim**                  *identificador*           ---

  **ID_Espetaculo**               *referência               ---
                                  (Mov_Reinf_Espetaculo)*   

  **Numero_Boletim**              *código (7)*              nrBoletim. Não pode repetir.

  **Tipo_Competicao**             *enumeração {oficial,     tpCompeticao.
                                  nao_oficial}*             

  **Categoria_Evento**            *enumeração               categEvento.
                                  {internacional,           
                                  interestadual, estadual,  
                                  local}*                   

  **Modalidade**                  *texto (100)*             modDesportiva.

  **Nome_Competicao**             *texto (100)*             nomeCompeticao.

  **ID_Participante_Mandante**    *referência               cnpjMandante.
                                  (Cad_Participante)*       

  **ID_Participante_Visitante**   *referência               cnpjVisitante.
                                  (Cad_Participante,        
                                  opcional)*                

  **Nome_Visitante**              *texto (80), opcional*    nomeVisitante. Obrigatório quando não há
                                                            participante visitante.

  **Praca_Desportiva**            *texto (100)*             pracaDesportiva.

  **ID_Estado**                   *referência (Cad_Estado)* uf.

  **ID_Municipio**                *referência               codMunic.
                                  (Cad_Municipio,           
                                  opcional)*                

  **Quantidade_Pagantes**         *número*                  qtdePagantes.

  **Quantidade_Nao_Pagantes**     *número*                  qtdeNaoPagantes.
  ------------------------------- ------------------------- ----------------------------------------

Mov_Reinf_Espetaculo_Ingresso

Nova. A receita de um tipo de ingresso num boletim (receitaIngressos,
até 999).

*Vigência: não --- é um fato.*

  ------------------------------- --------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                   **Descrição / regra**

  **ID_Ingresso**                 *identificador*                   ---

  **ID_Boletim**                  *referência                       ---
                                  (Mov_Reinf_Espetaculo_Boletim)*   

  **Tipo_Ingresso**               *enumeração {arquibancada, geral, tpIngresso.
                                  cadeiras, camarote}*              

  **Descricao**                   *texto (30)*                      descIngr.

  **Quantidade_Colocada_Venda**   *número*                          qtdeIngrVenda.

  **Quantidade_Vendida**          *número*                          qtdeIngrVendidos. Não pode passar da
                                                                    quantidade colocada à venda.

  **Quantidade_Devolvida**        *número*                          qtdeIngrDev. Não pode passar da
                                                                    quantidade vendida.

  **Preco_Individual**            *número*                          precoIndiv.

  **Valor_Total**                 *número*                          Calculado e armazenado: quantidade
                                                                    vendida vezes o preço (vlrTotal).
  ------------------------------- --------------------------------- ----------------------------------------

Mov_Reinf_Espetaculo_Outra_Receita

Nova. Uma receita do boletim que não é ingresso (outrasReceitas, até
999).

*Vigência: não --- é um fato.*

  ---------------------- --------------------------------- ----------------------------------------
  **Campo**              **Tipo lógico**                   **Descrição / regra**

  **ID_Outra_Receita**   *identificador*                   ---

  **ID_Boletim**         *referência                       ---
                         (Mov_Reinf_Espetaculo_Boletim)*   

  **Tipo_Receita**       *enumeração {transmissao,         tpReceita.
                         propaganda, publicidade, sorteio, 
                         outros}*                          

  **Valor_Receita**      *número*                          vlrReceita.

  **Descricao**          *texto (20)*                      descReceita.
  ---------------------- --------------------------------- ----------------------------------------

8\. Origem --- Retenções na Fonte (R-4010, R-4020, R-4040 e R-4080)

Desde 2023, com a extinção da DIRF, a Reinf recebe os pagamentos e
créditos com retenção de imposto de renda, CSLL, COFINS e PIS/Pasep: o
R-4010 para beneficiário pessoa física, o R-4020 para pessoa jurídica, o
R-4040 para beneficiário não identificado e o R-4080 para a retenção
sofrida no recebimento. O dicionário já tem Mov_Titulo_Retencao, uma
linha por baixa e por tributo, com natureza do rendimento, base,
alíquota, código de receita e data do fato gerador. O que falta é o fato
gerador do rendimento como um todo (quem recebeu, em que natureza, com
quais deduções e isenções, se veio de decisão judicial ou do exterior),
porque a retenção sozinha não carrega isso. Nasce Mov_Reinf_Rendimento,
e cada Mov_Titulo_Retencao passa a apontar o rendimento a que pertence
(seção 12).

Uma premissa que precisa de confirmação: o leiaute não diz quando o
R-4010 substitui o eSocial. A natureza 10001 (trabalho com vínculo
empregatício) e a 10002 (sem vínculo) existem na Tabela 01, e o sistema
parte de que o rendimento já declarado no eSocial (S-1200, S-1210,
S-2500 e S-2501) não gera Mov_Reinf_Rendimento. Isto vai para os pontos
em aberto.

Mov_Reinf_Rendimento

Nova. O fato gerador de um rendimento pago, creditado, empregado,
remetido ou recebido, por natureza e por data. Um rendimento gera de
zero a várias retenções (Mov_Titulo_Retencao) e, no R-4010, os filhos de
dedução, isenção, decisão judicial, exterior e plano de saúde. Sem
participante, o rendimento é de beneficiário não identificado (R-4040).

*Vigência: não --- é um fato ligado ao pagamento; uma correção altera o
registro antes do envio e gera retificação depois.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Rendimento**                 *identificador*                    ---

  **Sentido**                       *enumeração {pago_ou_creditado,    pago_ou_creditado alimenta o R-4010, o
                                    recebido_com_retencao}*            R-4020 e o R-4040;
                                                                       recebido_com_retencao, o R-4080.

  **ID_Filial**                     *referência (Cad_Filial)*          O estabelecimento declarante (ideEstab).

  **ID_Participante_Contraparte**   *referência (Cad_Participante,     O beneficiário (cpfBenef ou cnpjBenef)
                                    opcional)*                         quando o sentido é pago_ou_creditado; a
                                                                       fonte pagadora (cnpjFont) quando é
                                                                       recebido_com_retencao. Vazio só para
                                                                       natureza do grupo 19 (beneficiário não
                                                                       identificado). O beneficiário no
                                                                       exterior, sem CPF ou CNPJ, é
                                                                       participante estrangeiro; o nome vem do
                                                                       participante.

  **ID_Baixa**                      *referência (Mov_Titulo_Baixa,     A baixa que pagou ou recebeu. Vazio para
                                    opcional)*                         o crédito sem baixa (por exemplo, o
                                                                       R-4040).

  **ID_Natureza_Rendimento**        *referência                        natRend, Tabela 01. Tem de admitir o
                                    (Cad_Natureza_Rendimento)*         declarante, o beneficiário e o evento
                                                                       (seção 6.1).

  **Data_Fato_Gerador**             *data*                             dtFG. No R-4010, quando o rendimento é
                                                                       não tributável, a data do pagamento.

  **Competencia_Rendimento**        *competência, opcional*            compFP. Só para as naturezas do grupo 10
                                                                       ou que aceitam 13º. É AAAA (só o ano)
                                                                       quando Decimo_Terceiro é verdadeiro e
                                                                       AAAA-MM nos demais casos. Não pode ser
                                                                       futura.

  **Decimo_Terceiro**               *booleano*                         indDecTerc. Só para naturezas que
                                                                       aceitam 13º.

  **Decisao_Judicial**              *booleano, opcional*               indJud: rendimento que não é RRA e vem
                                                                       de decisão judicial. Obrigatório para as
                                                                       naturezas 11001, 11002, 11003 e 11006.
                                                                       Quando verdadeiro, o RRA fica vazio.

  **ID_Entidade_Ligada**            *referência                        nrInscFciScp: o fundo, clube de
                                    (Cad_Entidade_Ligada_Reinf,        investimento ou SCP de que o
                                    opcional)*                         beneficiário faz parte. Precisa estar no
                                                                       R-1050. O tipo do vínculo (indFciScp)
                                                                       sai do tipo da entidade: fundo ou clube
                                                                       é 1; SCP é 2.

  **Percentual_Scp**                *número, opcional*                 percSCP: participação do beneficiário na
                                                                       SCP, obrigatório para a natureza 12001
                                                                       com SCP. Até 100.

  **ID_Pais_Residencia_Exterior**   *referência (Cad_Pais, opcional)*  paisResidExt: país de destino da
                                                                       remessa, Tabela 07 (código do Siscomex),
                                                                       exceto o Brasil (105). Vazio para
                                                                       pagamento feito no Brasil.

  **Isencao_Imunidade**             *enumeração {nao_se_aplica,        isenImun do R-4020, valores 2 e 3. Só é
                                    educacao_assistencia_art_12,       aceito de declarante federal com
                                    filantropica_recreativa_art_15},   Vinculada_Uniao verdadeiro.
                                    opcional*                          

  **Data_Escrituracao_Contabil**    *data, opcional*                   dtEscrCont: data da escrituração
                                                                       contábil dos juros sobre capital
                                                                       próprio. Obrigatório para a natureza
                                                                       12052 e igual ou anterior ao período de
                                                                       apuração.

  **Valor_Bruto**                   *número, opcional*                 vlrRendBruto (R-4010) ou vlrBruto
                                                                       (R-4020 e R-4080).

  **Valor_Tributavel**              *número, opcional*                 vlrRendTrib do R-4010. A base e o valor
                                                                       retido de cada tributo ficam nas linhas
                                                                       de Mov_Titulo_Retencao.

  **Valor_Liquido**                 *número, opcional*                 vlrLiq do R-4040.

  **Observacao**                    *texto (200), opcional*            observ. No R-4040 é a descrição do
                                                                       pagamento (descr), obrigatória.
  --------------------------------- ---------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Deducao

Nova. Uma dedução do rendimento tributável (detDed, até 25 por
rendimento). Só no R-4010.

*Vigência: não --- é um fato.*

  ------------------------------------------ -------------------------------- -------------------------------------------
  **Campo**                                  **Tipo lógico**                  **Descrição / regra**

  **ID_Deducao**                             *identificador*                  ---

  **ID_Rendimento**                          *referência                      ---
                                             (Mov_Reinf_Rendimento)*          

  **Tipo_Deducao**                           *enumeração                      indTpDeducao, valores 1, 2, 3, 4, 5, 7 e 8.
                                             {previdencia_oficial,            Tem de constar entre os tipos permitidos da
                                             previdencia_privada, fapi,       natureza
                                             funpresp, pensao_alimenticia,    (Cad_Natureza_Rendimento_Tipo_Permitido).
                                             dependentes,                     
                                             desconto_simplificado_mensal}*   

  **Valor_Deducao**                          *número*                         vlrDeducao.

  **ID_Participante_Entidade_Previdencia**   *referência (Cad_Participante,   nrInscPrevComp: a entidade de previdência
                                             opcional)*                       complementar, quando há. O indicador
                                                                              infoEntid sai da existência do campo.

  **Valor_Patrocinio_Funpresp**              *número, opcional*               vlrPatrocFunp: contribuição do ente público
                                                                              patrocinador da Funpresp.
  ------------------------------------------ -------------------------------- -------------------------------------------

Mov_Reinf_Rendimento_Deducao_Beneficiario

Nova. O beneficiário de uma dedução por dependente ou por pensão
alimentícia (benefPen, até 99).

*Vigência: não --- é um fato.*

  ----------------------------- --------------------------------- ----------------------------------------
  **Campo**                     **Tipo lógico**                   **Descrição / regra**

  **ID_Deducao_Beneficiario**   *identificador*                   ---

  **ID_Deducao**                *referência                       ---
                                (Mov_Reinf_Rendimento_Deducao)*   

  **ID_Dependente**             *referência                       cpfDep: o dependente ou o beneficiário
                                (Cad_Participante_Dependente)*    da pensão. O CPF é obrigatório para este
                                                                  uso.

  **Valor_Deducao**             *número*                          vlrDepen.
  ----------------------------- --------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Isento

Nova. Um rendimento isento ou não tributável (rendIsento, até 25). Só no
R-4010.

*Vigência: não --- é um fato.*

  ------------------- ----------------------------------------- ----------------------------------------
  **Campo**           **Tipo lógico**                           **Descrição / regra**

  **ID_Isento**       *identificador*                           ---

  **ID_Rendimento**   *referência (Mov_Reinf_Rendimento)*       ---

  **Tipo_Isencao**    *enumeração {parcela_isenta_65_anos,      tpIsencao, valores 1 a 8, 10, 11 e 99.
                      diaria_viagem, indenizacao_rescisao,      Tem de constar entre os tipos permitidos
                      abono_pecuniario,                         da natureza.
                      titular_socio_microempresa,               
                      molestia_grave_ou_acidente,               
                      complementacao_aposentadoria_1989_1995,   
                      ajuda_custo, juros_mora_remuneracao,      
                      resgate_previdencia_molestia_grave,       
                      outros}*                                  

  **Valor_Isento**    *número*                                  vlrIsento.

  **Descricao**       *texto (100), opcional*                   descRendimento. Obrigatório quando o
                                                                tipo é outros.

  **Data_Laudo**      *data, opcional*                          dtLaudo: data da moléstia grave
                                                                atribuída pelo laudo, para
                                                                molestia_grave_ou_acidente e
                                                                resgate_previdencia_molestia_grave.
  ------------------- ----------------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Judicial

Nova. As informações complementares de rendimento recebido
acumuladamente (infoRRA, só no R-4010) ou decorrente de decisão judicial
(infoProcJud, no R-4010 e no R-4020).

*Vigência: não --- é um fato.*

  ------------------------------------ ------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**           **Descrição / regra**

  **ID_Judicial**                      *identificador*           ---

  **ID_Rendimento**                    *referência               ---
                                       (Mov_Reinf_Rendimento)*   

  **Tipo_Informacao**                  *enumeração {rra,         rra alimenta infoRRA; decisao_judicial,
                                       decisao_judicial}*        infoProcJud.

  **Tipo_Processo**                    *enumeração               tpProcRRA, valores 1 a 3, só para rra.
                                       {administrativo,          Para decisao_judicial o processo é
                                       judicial, sem_processo}*  sempre judicial.

  **ID_Processo**                      *referência               nrProcRRA ou nrProc. Obrigatório quando
                                       (Cad_Processo, opcional)* judicial. O número só admite letras
                                                                 maiúsculas e dígitos e não pode ser só
                                                                 de letras.

  **Origem_Recurso**                   *enumeração               indOrigRec. terceiros significa que o
                                       {proprio_declarante,      declarante é a instituição financeira
                                       terceiros}*               que repassa o valor; só admitido para
                                                                 declarante do grupo 1 ou 2 da tabela de
                                                                 naturezas jurídicas. Para RRA de
                                                                 processo administrativo ou sem processo,
                                                                 só proprio_declarante.

  **ID_Participante_Origem_Recurso**   *referência               cnpjOrigRecurso: a empresa que repassou
                                       (Cad_Participante,        os recursos. Exclusivo quando a origem é
                                       opcional)*                terceiros.

  **Descricao**                        *texto (50), opcional*    descRRA ou desc. Ao menos 4 caracteres,
                                                                 com uma letra.

  **Quantidade_Meses_Rra**             *número, opcional*        qtdMesesRRA, com uma casa decimal. Só
                                                                 para rra.

  **Valor_Despesa_Custas**             *número, opcional*        vlrDespCustas (despProcJud).

  **Valor_Despesa_Advogados**          *número, opcional*        vlrDespAdvogados.
  ------------------------------------ ------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Judicial_Advogado

Nova. Um advogado das despesas do processo (ideAdv, até 99).

*Vigência: não --- é um fato.*

  ------------------------------ ---------------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**                    **Descrição / regra**

  **ID_Judicial_Advogado**       *identificador*                    ---

  **ID_Judicial**                *referência                        ---
                                 (Mov_Reinf_Rendimento_Judicial)*   

  **ID_Participante_Advogado**   *referência (Cad_Participante)*    tpInscAdv e nrInscAdv: CPF ou CNPJ do
                                                                    advogado.

  **Valor_Advogado**             *número, opcional*                 vlrAdv.
  ------------------------------ ---------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Exterior

Nova. As informações de pagamento a residente ou domiciliado no exterior
(infoPgtoExt), um por rendimento. O endereço do beneficiário sai do
endereço do participante (Cad_Participante_Endereco), que já tem cidade,
região e código postal do exterior.

*Vigência: não --- é um fato.*

  --------------------------------- ---------------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**                    **Descrição / regra**

  **ID_Rendimento_Exterior**        *identificador*                    ---

  **ID_Rendimento**                 *referência                        ---
                                    (Mov_Reinf_Rendimento)*            

  **Indicador_Nif**                 *enumeração {com_nif, dispensado,  indNIF, valores 1 a 3.
                                    pais_nao_exige}*                   

  **Numero_Identificacao_Fiscal**   *código (30), opcional*            nifBenef. Obrigatório e exclusivo quando
                                                                       o indicador é com_nif.

  **ID_Relacao_Fonte_Pagadora**     *referência (Cad_Classe_Sistema,   relFontPg, Tabela 03. Só no R-4020.
                                    domínio =                          
                                    relacao_fonte_pagadora_exterior,   
                                    opcional)*                         

  **ID_Forma_Tributacao**           *referência (Cad_Classe_Sistema,   frmTribut, Tabela 02. Códigos de 10 a 30
                                    domínio =                          exigem imposto retido; de 40 a 50 não
                                    forma_tributacao_exterior)*        admitem.

  **ID_Endereco_Beneficiario**      *referência                        endExt.
                                    (Cad_Participante_Endereco,        
                                    opcional)*                         
  --------------------------------- ---------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Plano_Saude

Nova. Uma operadora de plano de saúde coletivo empresarial com dedução
do titular (ideOpSaude, até 99). Só no R-4010.

*Vigência: não --- é um fato.*

  ------------------------------- ------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**           **Descrição / regra**

  **ID_Plano_Saude**              *identificador*           ---

  **ID_Rendimento**               *referência               ---
                                  (Mov_Reinf_Rendimento)*   

  **ID_Participante_Operadora**   *referência               nrInsc: CNPJ da operadora.
                                  (Cad_Participante)*       

  **Registro_Ans**                *código (6), opcional*    regANS.

  **Valor_Saude_Titular**         *número*                  vlrSaude: dedução do titular.
  ------------------------------- ------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Plano_Saude_Dependente

Nova. Um dependente do titular no plano de saúde (infoDependPl, até 99).

*Vigência: não --- é um fato.*

  ------------------------------- ------------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                       **Descrição / regra**

  **ID_Plano_Saude_Dependente**   *identificador*                       ---

  **ID_Plano_Saude**              *referência                           ---
                                  (Mov_Reinf_Rendimento_Plano_Saude)*   

  **ID_Dependente**               *referência                           cpfDep.
                                  (Cad_Participante_Dependente)*        

  **Valor_Saude**                 *número*                              vlrSaude: dedução do dependente.
  ------------------------------- ------------------------------------- ----------------------------------------

Mov_Reinf_Rendimento_Plano_Saude_Reembolso

Nova. Um reembolso de despesa de saúde ao titular ou a um dependente
(infoReemb e infoReembDep, até 99 cada).

*Vigência: não --- é um fato.*

  ------------------------------------- ----------------------------------------------- ----------------------------------------
  **Campo**                             **Tipo lógico**                                 **Descrição / regra**

  **ID_Plano_Saude_Reembolso**          *identificador*                                 ---

  **ID_Plano_Saude**                    *referência (Mov_Reinf_Rendimento_Plano_Saude)* ---

  **ID_Plano_Saude_Dependente**         *referência                                     Vazio quando o reembolso é do titular.
                                        (Mov_Reinf_Rendimento_Plano_Saude_Dependente,   
                                        opcional)*                                      

  **ID_Participante_Prestador**         *referência (Cad_Participante)*                 tpInsc e nrInsc: o prestador de serviços
                                                                                        de assistência à saúde, pessoa física ou
                                                                                        jurídica.

  **Valor_Reembolso**                   *número, opcional*                              vlrReemb: reembolso do período de
                                                                                        apuração.

  **Valor_Reembolso_Anos_Anteriores**   *número, opcional*                              vlrReembAnt.
  ------------------------------------- ----------------------------------------------- ----------------------------------------

9\. Suspensão de Exigibilidade nos Eventos

Quase todos os eventos de fato têm um grupo de processos: retenção que
deixou de ser feita, contribuição com exigibilidade suspensa, depósito
judicial, compensação. As formas variam (o R-2010 informa a retenção
principal e a adicional por processo, o R-2050 a contribuição, o RAT e o
Senar, o R-4010 a base, o valor não retido, o depósito e as compensações
do IRRF, o R-4020 os mesmos para quatro tributos), mas todas ligam um
fato a uma decisão já cadastrada no R-1070 e dizem um valor por tributo.
Uma entidade só as reúne, com o fato de origem identificado por
Origem_Tipo e ID_Origem, o mesmo padrão de referência genérica que o
dicionário usa em outros lugares. As deduções suspensas do R-4010
(dedSusp e benefPen) são filhos dessa linha.

Mov_Reinf_Suspensao

Nova. Um valor de um tributo com exigibilidade suspensa (ou não retido,
ou depositado) por causa de uma decisão, numa linha de fato. Substitui o
par ID_Processo_Suspensao e Valor_Suspenso de Mov_Titulo_Retencao.

*Vigência: não --- é um fato.*

  -------------------------------------- --------------------------- ----------------------------------------
  **Campo**                              **Tipo lógico**             **Descrição / regra**

  **ID_Suspensao_Reinf**                 *identificador*             ---

  **Origem_Tipo**                        *enumeração                 Referência genérica de qual fato, entre
                                         {servico_previdenciario,    as seções 7 e 8, a suspensão afeta.
                                         repasse_associacao,         
                                         comercializacao, aquisicao, 
                                         cprb_apuracao, espetaculo,  
                                         rendimento}*                

  **ID_Origem**                          *identificador do registro  Conforme Origem_Tipo.
                                         de origem*                  

  **ID_Processo_Suspensao**              *referência                 A decisão (nrProc, tpProc e codSusp).
                                         (Mov_Processo_Suspensao)*   Precisa estar aceita num R-1070 com
                                                                     vigência que cubra o período.

  **Tributo**                            *enumeração {cp_principal,  Qual tributo ou contribuição a decisão
                                         cp_adicional, rat, senar,   suspende neste fato.
                                         cprb, irrf, csll, cofins,   
                                         pis_pasep}*                 

  **Valor_Base_Suspensa**                *número, opcional*          vlrBaseSuspIR e similares: a base com
                                                                     exigibilidade suspensa.

  **Valor_Suspenso**                     *número, opcional*          O valor que deixou de ser retido ou
                                                                     pago: valorPrinc, valorAdic, vlrNRet,
                                                                     vlrCPSusp, vlrCPNRet, vlrCPRBSusp,
                                                                     vlrNIR e semelhantes.

  **Valor_Deposito_Judicial**            *número, opcional*          vlrDepJud, vlrDepIR e semelhantes. Só
                                                                     quando o processo tem depósito do
                                                                     montante integral (indDeposito
                                                                     verdadeiro no R-1070).

  **Valor_Compensado_Ano_Calendario**    *número, opcional*          vlrCmpAnoCal. Só para IRRF do R-4010 em
                                                                     processo judicial.

  **Valor_Compensado_Anos_Anteriores**   *número, opcional*          vlrCmpAnoAnt.

  **Valor_Rendimento_Suspenso**          *número, opcional*          vlrRendSusp do R-4010.
  -------------------------------------- --------------------------- ----------------------------------------

Mov_Reinf_Suspensao_Deducao

Nova. Uma dedução da base do imposto de renda com exigibilidade suspensa
(dedSusp, até 25). Só no R-4010.

*Vigência: não --- é um fato.*

  ---------------------------- -------------------------------- ----------------------------------------
  **Campo**                    **Tipo lógico**                  **Descrição / regra**

  **ID_Suspensao_Deducao**     *identificador*                  ---

  **ID_Suspensao_Reinf**       *referência                      ---
                               (Mov_Reinf_Suspensao)*           

  **Tipo_Deducao**             *enumeração                      indTpDeducao, os mesmos valores de
                               {previdencia_oficial,            Mov_Reinf_Rendimento_Deducao.
                               previdencia_privada, fapi,       
                               funpresp, pensao_alimenticia,    
                               dependentes,                     
                               desconto_simplificado_mensal}*   

  **Valor_Deducao_Suspensa**   *número, opcional*               vlrDedSusp.
  ---------------------------- -------------------------------- ----------------------------------------

Mov_Reinf_Suspensao_Deducao_Beneficiario

Nova. O beneficiário de uma dedução suspensa por dependente ou pensão
alimentícia (benefPen de dedSusp, até 99).

*Vigência: não --- é um fato.*

  ------------------------------- -------------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**                  **Descrição / regra**

  **ID_Suspensao_Beneficiario**   *identificador*                  ---

  **ID_Suspensao_Deducao**        *referência                      ---
                                  (Mov_Reinf_Suspensao_Deducao)*   

  **ID_Dependente**               *referência                      cpfDep.
                                  (Cad_Participante_Dependente)*   

  **Valor_Deducao_Suspensa**      *número*                         vlrDepenSusp.
  ------------------------------- -------------------------------- ----------------------------------------

10\. Eventos, Lotes e Fechamento

10.1. O evento e a ligação com os fatos

Mov_Reinf_Evento guarda cada evento montado, na mesma forma de
Mov_Esocial_Evento: o XML efetivamente enviado, o resultado da validação
de esquema, o recibo e a ligação com o evento retificado ou excluído.
Uma retificação nasce como evento novo apontando o original. A
identidade do evento (o campo Id e o hash) não pode mudar entre uma
tentativa de envio e a seguinte, porque o Manual 2.8 (item 6) recupera o
recibo de um evento já aceito reenviando o mesmo evento, com o mesmo Id
e o mesmo hash.

Cada evento carrega vários fatos (uma nota, uma retenção, um pagamento).
Mov_Reinf_Evento_Origem liga os dois, e um fato pode aparecer em mais de
um evento ao longo do tempo (o original e as retificações). O
agrupamento dos fatos em eventos segue a chave que o próprio Manual usa
para consultar recibos: no R-2010, estabelecimento, período e prestador;
no R-4010, estabelecimento, beneficiário e identificador de evento
adicional; e assim por diante. O identificador de evento adicional
(ideEvtAdic) existe para o declarante separar em mais de um evento o que
passaria dos limites do leiaute.

Mov_Reinf_Evento

Nova. Um evento da Reinf a transmitir, ou já transmitido, do R-1000 ao
R-4099. Os retornos da Receita (R-9001, R-9005, R-9011 e R-9015) ficam
em Mov_Reinf_Retorno.

*Vigência: não --- é um evento; uma retificação é um novo evento.*

  ------------------------------------ --------------------------- ----------------------------------------
  **Campo**                            **Tipo lógico**             **Descrição / regra**

  **ID_Evento_Reinf**                  *identificador*             ---

  **ID_Empresa**                       *referência (Cad_Empresa)*  O contribuinte declarante.

  **ID_Filial**                        *referência (Cad_Filial,    O estabelecimento do evento, quando o
                                       opcional)*                  evento é por estabelecimento.

  **ID_Tipo_Evento**                   *referência                 Tabela 10.
                                       (Cad_Classe_Sistema,        
                                       domínio =                   
                                       tipo_evento_reinf)*         

  **Operacao**                         *enumeração {original,      Nos eventos das séries R-2000, R-3000 e
                                       retificacao, inclusao,      R-4000: original ou retificacao
                                       alteracao, exclusao}*       (indRetif 1 e 2). Nos eventos R-1000,
                                                                   R-1050 e R-1070: inclusao, alteracao ou
                                                                   exclusao. No R-9000: exclusao. Nos
                                                                   fechamentos: original.

  **Periodo_Apuracao**                 *competência, opcional*     perApur.

  **Data_Apuracao**                    *data, opcional*            dtApuracao, só do R-3010.

  **Identificador_Evento_Adicional**   *código (8), opcional*      ideEvtAdic, nos R-4010, R-4020 e R-4040.

  **ID_Natureza_Juridica_Declarada**   *referência                 natJur dos R-4010 e R-4020: só quando a
                                       (Cad_Natureza_Juridica,     natureza jurídica na Receita está
                                       opcional)*                  desatualizada.

  **Identificador_Evento**             *código (36)*               Id: identificação única do evento.

  **Ambiente**                         *enumeração {producao,      tpAmb.
                                       producao_restrita}*         

  **Versao_Processo_Emissao**          *código (20)*               verProc: a versão do Mlegate ERP que
                                                                   montou o evento.

  **Versao_Leiaute**                   *código (10)*               Ex.: 2.1.2b.

  **Xml_Evento**                       *texto, opcional*           O XML efetivamente montado para envio,
                                                                   guardado como registro do que foi
                                                                   transmitido.

  **Hash_Evento**                      *código (60), opcional*     Hash do arquivo enviado.

  **Resultado_Validacao_Esquema**      *enumeração {nao_validado,  Evento inválido não passa para em_lote.
                                       valido, invalido}*          

  **Mensagem_Validacao_Esquema**       *texto, opcional*           Erros do esquema, campo a campo, para o
                                                                   usuário corrigir.

  **Data_Hora_Validacao**              *data/hora, opcional*       ---

  **Status**                           *enumeração {pendente,      excluido: um R-9000 aceito apagou o
                                       em_lote, enviado,           evento. retificado: um evento posterior
                                       processando, aceito,        o substituiu.
                                       rejeitado, excluido,        
                                       retificado}*                

  **Numero_Recibo**                    *código (52), opcional*     nrRecibo: preenchido quando Status =
                                                                   aceito.

  **Data_Hora_Envio**                  *data/hora, opcional*       ---

  **ID_Lote_Reinf**                    *referência                 ---
                                       (Mov_Reinf_Lote, opcional)* 

  **ID_Evento_Relacionado**            *referência                 O evento retificado (Operacao =
                                       (Mov_Reinf_Evento,          retificacao) ou o excluído (R-9000).
                                       autorreferência, opcional)* 

  **ID_Certificado**                   *referência                 O certificado que assinou o evento (Fase
                                       (Cad_Certificado_Digital,   8 --- Jurídico).
                                       opcional)*                  
  ------------------------------------ --------------------------- ----------------------------------------

Mov_Reinf_Evento_Origem

Nova. Os fatos, ou os cadastros, que um evento carrega.

*Vigência: não --- é um registro de ligação.*

  ---------------------- ------------------------- ----------------------------------------
  **Campo**              **Tipo lógico**           **Descrição / regra**

  **ID_Evento_Origem**   *identificador*           ---

  **ID_Evento_Reinf**    *referência               ---
                         (Mov_Reinf_Evento)*       

  **Origem_Tipo**        *enumeração               Referência genérica de qual registro
                         {contribuinte_reinf,      entra no evento.
                         entidade_ligada,          
                         processo_suspensao,       
                         servico_previdenciario,   
                         repasse_associacao,       
                         comercializacao,          
                         aquisicao, cprb_apuracao, 
                         espetaculo, rendimento}*  

  **ID_Origem**          *identificador do         Conforme Origem_Tipo.
                         registro de origem*       
  ---------------------- ------------------------- ----------------------------------------

10.2. Exclusão (R-9000)

O R-9000 exclui um evento já aceito das séries R-2000, R-3000 e R-4000
(R-2010 a R-2060, R-3010 e R-4010 a R-4080), informando o tipo, o recibo
e o período. Não tem entidade própria: é um Mov_Reinf_Evento com
Operacao = exclusao e ID_Evento_Relacionado apontando o excluído, que
passa a Status = excluido quando o R-9000 é aceito. A exclusão de linhas
dos cadastros R-1000, R-1050 e R-1070 é feita dentro do próprio evento,
com Operacao = exclusao.

10.3. Lote de envio

O envio é sempre assíncrono: o lote é recebido, a Receita devolve um
protocolo e o resultado é consultado depois. O lote tem no máximo 50
eventos e 54 MB (acima disso a resposta é HTTP 413). O código de
resposta do envio é 1 (em processamento), 7 (lote não recebido por
ocorrências a corrigir) ou 99 (erro interno); o da consulta é 1 (ainda
em processamento), 2 (processado sem ocorrências), 3 (processado com
ocorrências em algum evento), 8 (a consulta tem ocorrências), 9 (lote
não encontrado) ou 99. Consultas em excesso recebem HTTP 429 e podem ser
tratadas como uso abusivo; o sistema espaça as consultas.

Mov_Reinf_Lote

Nova. Um lote de eventos enviado à Reinf.

*Vigência: não --- é um registro de envio.*

  ------------------------------- ----------------------------- ----------------------------------------
  **Campo**                       **Tipo lógico**               **Descrição / regra**

  **ID_Lote_Reinf**               *identificador*               ---

  **ID_Empresa**                  *referência (Cad_Empresa)*    ---

  **Ambiente**                    *enumeração {producao,        ---
                                  producao_restrita}*           

  **Data_Hora_Envio**             *data/hora, opcional*         ---

  **Quantidade_Eventos**          *número*                      Até 50.

  **Tamanho_Bytes**               *número*                      Até 54 MB.

  **Numero_Protocolo**            *código (30), opcional*       Protocolo de recebimento do lote
                                                                assíncrono.

  **Codigo_Resposta**             *código (2), opcional*        cdResposta do último envio ou consulta.

  **Situacao**                    *enumeração {montado,         ---
                                  enviado, em_processamento,    
                                  processado,                   
                                  processado_com_ocorrencias,   
                                  nao_recebido, erro}*          

  **Data_Hora_Ultima_Consulta**   *data/hora, opcional*         ---

  **ID_Certificado**              *referência                   O certificado da comunicação mútua por
                                  (Cad_Certificado_Digital,     TLS.
                                  opcional)*                    
  ------------------------------- ----------------------------- ----------------------------------------

10.4. Fechamento e reabertura (R-2098, R-2099 e R-4099)

O R-2099 fecha o período da série R-2000 e informa, em sete indicadores,
quais eventos existem no período; o R-2098 o reabre. O R-4099 fecha ou
reabre o período da série R-4000 (só é aceito se houver algum evento
R-4000 no período). O Manual recomenda enviar o fechamento em lote
separado, só depois do processamento dos eventos do período, e o sistema
assim o faz; e, enquanto o R-2099 é processado, um evento do período que
chegue é rejeitado, por isso o sistema segura o envio até o fim do
processamento. No sistema, o fechamento é o do bloco
(reinf_previdenciario ou reinf_retencoes, em Cad_Periodo_Fechamento):
fechado o bloco, nenhum fato da competência muda, e reabrir exige o
evento de reabertura aceito. Mov_Reinf_Fechamento guarda o que é próprio
da Reinf.

Mov_Reinf_Fechamento

Nova. Um fechamento ou reabertura de período da Reinf, com os
indicadores do R-2099.

*Vigência: não --- é um evento de controle.*

  --------------------------------- --------------------------- ----------------------------------------
  **Campo**                         **Tipo lógico**             **Descrição / regra**

  **ID_Fechamento_Reinf**           *identificador*             ---

  **ID_Empresa**                    *referência (Cad_Empresa)*  ---

  **ID_Evento_Reinf**               *referência                 O evento R-2098, R-2099 ou R-4099.
                                    (Mov_Reinf_Evento,          
                                    opcional)*                  

  **ID_Periodo_Fechamento**         *referência                 O período do bloco reinf_previdenciario
                                    (Cad_Periodo_Fechamento)*   ou reinf_retencoes.

  **Serie**                         *enumeração                 ---
                                    {r2000_previdenciaria,      
                                    r4000_retencoes}*           

  **Acao**                          *enumeração {fechamento,    No R-4099: fechRet 0 e 1.
                                    reabertura}*                

  **ID_Participante_Responsavel**   *referência                 ideRespInf: nome, CPF, telefone e e-mail
                                    (Cad_Participante,          do responsável pelas informações.
                                    opcional)*                  

  **Informa_Servico_Tomado**        *booleano, opcional*        evtServTm. Calculado e armazenado:
                                                                existe R-2010 aceito no período. Só no
                                                                fechamento da série R-2000.

  **Informa_Servico_Prestado**      *booleano, opcional*        evtServPr (R-2020).

  **Informa_Recurso_Recebido**      *booleano, opcional*        evtAssDespRec (R-2030).

  **Informa_Repasse**               *booleano, opcional*        evtAssDespRep (R-2040).

  **Informa_Comercializacao**       *booleano, opcional*        evtComProd (R-2050).

  **Informa_Cprb**                  *booleano, opcional*        evtCPRB (R-2060).

  **Informa_Aquisicao**             *booleano, opcional*        evtAquis (R-2055).
  --------------------------------- --------------------------- ----------------------------------------

11\. Retornos da Receita e Conciliação

Depois de processar os eventos, a Reinf devolve quatro eventos: o R-9001
(bases e tributos da contribuição previdenciária de um evento), o R-9005
(bases e tributos das retenções de um evento), o R-9011 (consolidação da
contribuição previdenciária do período) e o R-9015 (consolidação das
retenções). Cada um traz o recibo do evento de origem, o protocolo, as
datas de recepção e de processamento, ocorrências e totais. O R-9011 e o
R-9015 trazem também o identificador da escrituração na DCTFWeb
(identEscritDCTF), que liga a Reinf ao débito na DCTFWeb, e os valores
para a DCTF. Como os quatro têm a mesma forma de cabeçalho, ocorrências
e totais, são uma entidade só, com o tipo do evento.

Os totais de R-9005 e R-9015 repetem o mesmo bloco cinco vezes, para os
tributos de apuração mensal, quinzenal, decendial, semanal e diária. O
desenho guarda uma linha por código de receita e período, com a
periodicidade no campo, em vez de cinco entidades.

Mov_Reinf_Retorno

Nova. Um retorno da Receita (R-9001, R-9005, R-9011 ou R-9015).

*Vigência: não --- é um registro recebido.*

  ---------------------------------------- ------------------------ ----------------------------------------
  **Campo**                                **Tipo lógico**          **Descrição / regra**

  **ID_Retorno_Reinf**                     *identificador*          ---

  **ID_Empresa**                           *referência              ---
                                           (Cad_Empresa)*           

  **ID_Tipo_Evento**                       *referência              R-9001, R-9005, R-9011 ou R-9015.
                                           (Cad_Classe_Sistema,     
                                           domínio =                
                                           tipo_evento_reinf)*      

  **ID_Evento_Reinf**                      *referência              O evento enviado que originou o retorno,
                                           (Mov_Reinf_Evento,       achado pelo recibo em
                                           opcional)*               Numero_Recibo_Base.

  **Periodo_Apuracao**                     *competência, opcional*  perApur.

  **Data_Apuracao**                        *data, opcional*         O R-9001 de um R-3010 traz o dia.

  **Numero_Recibo_Base**                   *código (52), opcional*  nrRecArqBase.

  **Numero_Protocolo**                     *código (49), opcional*  nrProtEntr (R-9001 e R-9011) ou
                                                                    nrProtLote (R-9005 e R-9015).

  **Codigo_Retorno**                       *enumeração {sucesso,    cdRetorno, valores 0 a 2. O R-9005 e o
                                           erro, em_processamento}* R-9015 só têm sucesso e erro.

  **Descricao_Retorno**                    *texto (1000)*           descRetorno.

  **Data_Hora_Recepcao**                   *data/hora*              dhRecepcao.

  **Data_Hora_Processamento**              *data/hora*              dhProcess.

  **Tipo_Evento_Processado**               *código (6)*             tpEv.

  **Identificador_Evento_Processado**      *código (36)*            idEv.

  **Hash_Processado**                      *código (60)*            hash.

  **ID_Filial**                            *referência (Cad_Filial, ideEstab dos totais.
                                           opcional)*               

  **ID_Participante_Beneficiario**         *referência              nrInscBenef e nmBenef do R-9005: o
                                           (Cad_Participante,       beneficiário do pagamento.
                                           opcional)*               

  **Identificador_Evento_Adicional**       *código (8), opcional*   ideEvtAdic do R-9005.

  **Finalidade_Fechamento**                *enumeração {fechamento, fechRet do R-9015.
                                           reabertura}, opcional*   

  **Existencia_Informacao**                *enumeração {ha_valores, indExistInfo do R-9011 e do R-9015,
                                           movimento_sem_valores,   valores 1 a 3.
                                           sem_movimento},          
                                           opcional*                

  **Identificador_Escrituracao_Dctfweb**   *código (até 40),        identEscritDCTF: número sequencial único
                                           opcional*                da escrituração da Reinf na DCTFWeb.

  **Xml_Retorno**                          *texto, opcional*        O retorno como recebido.

  **Situacao_Conciliacao**                 *enumeração              Resultado da comparação com o que o ERP
                                           {nao_conferido,          apurou (abaixo).
                                           conferido, divergente}*  

  **Data_Hora_Conciliacao**                *data/hora, opcional*    ---
  ---------------------------------------- ------------------------ ----------------------------------------

Mov_Reinf_Retorno_Ocorrencia

Nova. Uma ocorrência (erro, aviso ou informação) devolvida num retorno
ou na resposta do lote (regOcorrs).

*Vigência: não --- é um registro recebido.*

  ------------------------ --------------------- ----------------------------------------
  **Campo**                **Tipo lógico**       **Descrição / regra**

  **ID_Ocorrencia**        *identificador*       ---

  **ID_Retorno_Reinf**     *referência           Exatamente um entre este campo e
                           (Mov_Reinf_Retorno,   ID_Lote_Reinf.
                           opcional)*            

  **ID_Lote_Reinf**        *referência           Ocorrência da resposta de envio ou de
                           (Mov_Reinf_Lote,      consulta do lote (cdResposta 7 e 8).
                           opcional)*            

  **Tipo_Ocorrencia**      *enumeração {erro,    tpOcorr.
                           aviso, informacao}*   

  **Local_Erro_Aviso**     *texto (200),         localErroAviso: o campo que originou a
                           opcional*             ocorrência.

  **Codigo_Resposta**      *código (6)*          codResp.

  **Descricao_Resposta**   *texto (999)*         dscResp.
  ------------------------ --------------------- ----------------------------------------

Mov_Reinf_Retorno_Total_Previdenciario

Nova. Um total da contribuição previdenciária (R-9001 e R-9011), por
grupo: serviço tomado (RTom), prestado (RPrest), repasse a associação
desportiva (RRecRepAD), comercialização (RComl), aquisição (RAquis),
CPRB (RCPRB) e espetáculo (RRecEspetDesp).

*Vigência: não --- é um registro recebido.*

  ---------------------------------- ---------------------- ----------------------------------------
  **Campo**                          **Tipo lógico**        **Descrição / regra**

  **ID_Total_Previdenciario**        *identificador*        ---

  **ID_Retorno_Reinf**               *referência            ---
                                     (Mov_Reinf_Retorno)*   

  **Grupo**                          *enumeração            ---
                                     {servico_tomado,       
                                     servico_prestado,      
                                     repasse_associacao,    
                                     comercializacao,       
                                     aquisicao, cprb,       
                                     espetaculo}*           

  **ID_Participante_Contraparte**    *referência            O prestador (RTom), o tomador (RPrest)
                                     (Cad_Participante,     ou a associação desportiva (RRecRepAD),
                                     opcional)*             achado pela inscrição. Vazio se não for
                                                            participante.

  **Numero_Inscricao_Contraparte**   *código (14),          cnpjPrestador, nrInscTomador ou
                                     opcional*              cnpjAssocDesp, como veio.

  **Cno**                            *código (30),          cno do RTom.
                                     opcional*              

  **Codigo_Receita**                 *código (6), opcional* CRTom, CRRecRepAD, CRComl, CRAquis,
                                                            CRCPRB ou CRRecEspetDesp.

  **Valor_Base**                     *número, opcional*     vlrTotalBaseRet.

  **Valor_Retencao_Principal**       *número, opcional*     vlrTotalRetPrinc (RPrest).

  **Valor_Retencao_Adicional**       *número, opcional*     vlrTotalRetAdic (RPrest).

  **Valor_Nao_Retido_Principal**     *número, opcional*     vlrTotalNRetPrinc (RPrest).

  **Valor_Nao_Retido_Adicional**     *número, opcional*     vlrTotalNRetAdic (RPrest).

  **Valor_Receita_Ou_Repasse**       *número, opcional*     vlrTotalRep (RRecRepAD) ou
                                                            vlrReceitaTotal (RRecEspetDesp).

  **Valor_Contribuicao**             *número, opcional*     vlrCRTom, vlrCRRecRepAD, vlrCRComl,
                                                            vlrCRAquis, vlrCRCPRB ou
                                                            vlrCRRecEspetDesp.

  **Valor_Contribuicao_Suspensa**    *número, opcional*     Os campos \...Susp correspondentes.
  ---------------------------------- ---------------------- ----------------------------------------

Mov_Reinf_Retorno_Total_Retencao

Nova. Um total das retenções na fonte (R-9005 e R-9015), por código de
receita, natureza e período de apuração. No R-9015, o bloco infoTotalCR
(consolidado por código de receita, sem natureza) é uma linha sem
natureza.

*Vigência: não --- é um registro recebido.*

  ------------------------------ --------------------------- ----------------------------------------
  **Campo**                      **Tipo lógico**             **Descrição / regra**

  **ID_Total_Retencao**          *identificador*             ---

  **ID_Retorno_Reinf**           *referência                 ---
                                 (Mov_Reinf_Retorno)*        

  **Periodicidade_Apuracao**     *enumeração {mensal,        Qual dos cinco blocos (totApurMen, Qui,
                                 quinzenal, decendial,       Dec, Sem, Dia) a linha veio.
                                 semanal, diaria}*           

  **Numero_Periodo**             *número, opcional*          perApurQui, perApurDec, perApurSem ou
                                                             perApurDia. Vazio no mensal.

  **Codigo_Receita**             *código (6)*                CRMen, CRQui, CRDec, CRSem ou CRDia.

  **ID_Natureza_Rendimento**     *referência                 natRend. Vazio nas linhas consolidadas
                                 (Cad_Natureza_Rendimento,   por código de receita do R-9015.
                                 opcional)*                  

  **Valor_Base**                 *número, opcional*          vlrBaseCR\...: rendimento tributável ou
                                                             base do tributo (R-9005).

  **Valor_Base_Suspensa**        *número, opcional*          vlrBaseCR\...Susp.

  **Valor_Informado**            *número, opcional*          vlrCR\...Inf: o tributo retido, como
                                                             informado no evento.

  **Valor_Calculado**            *número, opcional*          vlrCR\...Calc: o tributo calculado pela
                                                             Receita.

  **Valor_Dctf**                 *número, opcional*          vlrCR\...DCTF: o valor que segue para a
                                                             DCTFWeb (R-9015).

  **Valor_Suspenso_Informado**   *número, opcional*          vlrCR\...SuspInf.

  **Valor_Suspenso_Calculado**   *número, opcional*          vlrCR\...SuspCalc.

  **Valor_Suspenso_Dctf**        *número, opcional*          vlrCR\...SuspDCTF.
  ------------------------------ --------------------------- ----------------------------------------

Conciliação. Para cada retorno recebido o sistema compara os totais com
o que o ERP apurou no mesmo período e marca a Situacao_Conciliacao. No
R-9005 e no R-9015, compara Valor_Informado com a soma de
Mov_Titulo_Retencao por código de receita e natureza, e Valor_Informado
com Valor_Calculado (a Receita pode calcular um valor diferente do
informado). No R-9001 e no R-9011, compara Valor_Contribuicao com o que
os fatos da seção 7 e a retenção previdenciária somam por código de
receita. Uma divergência não altera nada sozinha: vira pendência para o
contador, e a correção passa pela retificação do evento de origem.

12\. Ajustes em Entidades Existentes

  ------------------------------------------ ------------------------------------- ----------------
  **Entidade**                               **O que muda**                        **Onde**

  **Mov_Titulo_Retencao**                    Codigo_Receita passa de código (4)    *Revisão 18. Em
                                             para código (6). ID_Tipo_Retencao     base com dados,
                                             troca o valor pis_cofins_csll_retido  os valores dos
                                             por csll, cofins, pis_pasep e         campos que saem
                                             agregado_csll_cofins_pis. Entram      são migrados
                                             ID_Rendimento (opcional, para a       para as
                                             retenção de IRRF, CSLL, COFINS e      entidades
                                             PIS/Pasep) e                          novas.*
                                             ID_Servico_Previdenciario (opcional,  
                                             para a de INSS); só um dos dois pode  
                                             ser preenchido. Saem                  
                                             ID_Tipo_Servico_Inss, Cno,            
                                             ID_Processo_Suspensao e               
                                             Valor_Suspenso: o tipo e o CNO vão    
                                             para a nota (seção 7.1) e a suspensão 
                                             para Mov_Reinf_Suspensao (seção 9).   

  **Mov_Nota_Fiscal_Entrada e                Serie passa de código (até 3) para    *Compras e CRM &
  Mov_Nota_Fiscal_Saida**                    código (até 5), porque o campo serie  Vendas: só o
                                             da Reinf aceita até 5 caracteres      texto do campo.*
                                             (nota fiscal, fatura ou Recibo        
                                             Provisório de Serviço).               

  **Mov_Nota_Fiscal_Saida_Item**             Campo novo                            *CRM & Vendas.*
                                             Tipo_Comercializacao_Rural,           
                                             enumeração {producao_propria,         
                                             producao_isenta_lei_13606,            
                                             entidade_paa, mercado_externo},       
                                             opcional. Alimenta o R-2050.          

  **Cad_Produto_Servico**                    Campo novo ID_Cprb_Atividade,         *Fase 0.*
                                             referência a Cad_Cprb_Atividade,      
                                             opcional. Alimenta o R-2060.          

  **Cad_Natureza_Rendimento e                Conforme as seções 6.1 e 6.2.         *Contabilidade &
  Cad_Natureza_Rendimento_Codigo_Receita**                                         Fiscal.*

  **Cad_Processo**                           Campo novo Autoria_Acao (seção 5.3).  *Fase 8 ---
                                                                                   Jurídico,
                                                                                   revisão 2.*

  **Mov_Esocial_Evento**                     Origem_Tipo ganha o valor             *Folha & RH.*
                                             cad_rh_empregador_esocial, para o     
                                             S-1000.                               

  **Cad_Classe_Sistema**                     Seis domínios novos e a troca de      *Fase 0.*
                                             valores de um (seção 3.2). O total de 
                                             domínios sobe de acordo.              

  **Cad_Bloco_Fechamento, Cad_Tabela_Oficial Conforme a seção 3.3.                 *Fase 0.*
  e Mov_Carga_Tabela_Oficial**                                                     

  **Cad_Rh_Estabelecimento_Esocial**         Só a descrição (seção 4).             *Folha & RH.*
  ------------------------------------------ ------------------------------------- ----------------

13\. Regras de Validação e de Negócio

Estas são as regras que mudam a estrutura ou que o motor de regras
aplica antes do envio. As demais regras do Anexo II do leiaute (as
REGRA\_\*) são implementadas na validação do evento e não são
reproduzidas aqui.

-   Ordem: o R-1000 vem primeiro; R-1050 e R-1070 antes dos eventos que
    os citam; os fatos antes do fechamento; o fechamento em lote
    separado (recomendação do Manual) e sem novos eventos do período
    enquanto ele é processado.

-   Inscrição: o CNPJ é a raiz de 8 posições, exceto na administração
    direta federal (101-5, 104-0, 107-4, 116-3 e 134-1), em que são os
    14 dígitos. Todo campo de CNPJ aceita 14 caracteres alfanuméricos.

-   Período aberto: nenhum fato de uma competência fechada muda; a
    alteração depois do envio gera retificação do evento (Operacao =
    retificacao, com o recibo do original).

-   Correspondência do dependente: cônjuge, companheiro, filho ou
    enteado, irmão, neto ou bisneto sob guarda, pais, avós e bisavós,
    menor sob guarda, incapaz sob curatela, ex-cônjuge e agregado
    (domínio tipo_dependente_esocial) correspondem a 1, 2, 3, 6, 9, 10,
    11, 12 e 99 do relDep do R-4010.

-   Correspondência dos tipos de dedução e de isenção: as enumerações de
    Mov_Reinf_Rendimento_Deducao e \_Isento correspondem, na ordem em
    que estão escritas, aos códigos 1, 2, 3, 4, 5, 7 e 8 (dedução) e 1 a
    8, 10, 11 e 99 (isenção) do leiaute.

-   Fronteira com o eSocial: o rendimento já declarado nos eventos
    S-1200, S-1210, S-2500 e S-2501 não gera Mov_Reinf_Rendimento
    (premissa, seção 15).

-   Natureza de rendimento: a natureza tem de admitir o tipo de
    declarante (Declarante_Permitido), o beneficiário no Brasil ou no
    exterior, o FCI, o 13º e o RRA; e o tributo e o código de receita
    têm de existir para o evento e a residência, na vigência do fato.

-   Processo: nenhum fato pode citar processo ou código de suspensão não
    aceito no R-1070 com vigência que cubra o período; a soma dos
    valores por processo é igual ao total do fato.

-   Recibo: um evento já aceito só é reenviado com o mesmo Id e o mesmo
    hash, e serve para recuperar o recibo; a alteração de conteúdo gera
    outro evento.

-   Conciliação: divergência entre o retorno e o apurado nunca é
    corrigida sozinha (seção 11).

-   Parâmetros legais: os percentuais de retenção (11%, 3,5%, 4%, 3% e
    2%), as alíquotas de CP, RAT, Senar e CPRB e os prazos entram como
    parâmetros com vigência e ficam provisórios até o contador validar,
    pelo mecanismo do Bloco 3 (Situacao_Dado e ID_Instancia_Aprovacao).

14\. Correções, Desvios e Limitações

-   Correção: eu tinha afirmado que a lista de códigos da Tabela 08 não
    estava nos manuais enviados. Ela está no Anexo I da Reinf (19
    códigos), e é a mesma do eSocial; por isso o domínio
    classificacao_tributaria_contribuinte é único.

-   Desvio do que Alberto escolheu: o EFR sai de Folha & RH e vai para a
    Fase 0, porque o consomem dois módulos (seção 3.1).

-   Defeito do dicionário: Codigo_Receita tem 4 posições em
    Cad_Natureza_Rendimento_Codigo_Receita e em Mov_Titulo_Retencao, e o
    código de receita tem 6. Corrigido nas duas.

-   Defeito do dicionário: Serie das notas tem no máximo 3 posições, e a
    Reinf aceita 5. Corrigido nas duas notas.

-   Campos aposentados: Evento_Reinf de Cad_Natureza_Rendimento, e
    ID_Tipo_Servico_Inss, Cno, ID_Processo_Suspensao e Valor_Suspenso de
    Mov_Titulo_Retencao (estes dois últimos tinham sido acrescentados na
    revisão 17).

-   Limitação: o declarante pessoa física (tpInsc = 2, classificações
    tributárias 21 e 22, data de óbito e CAEPF) não é modelado, no
    S-1000 nem no R-1000, porque Cad_Empresa é pessoa jurídica. Isso
    afeta um produtor rural pessoa física ou um empregador doméstico que
    use o ERP; para a Mlegate e para incorporadoras e órgãos públicos,
    não.

-   Referências genéricas (Origem_Tipo e ID_Origem): passam de 16 para
    18, com Mov_Reinf_Suspensao e Mov_Reinf_Evento_Origem.

15\. Pontos em Aberto e Premissas, Salvo Objeção

-   XSD da Reinf: não foi enviado. A estrutura dos eventos foi conferida
    contra o texto do leiaute; a conferência contra o esquema oficial, e
    a validação de esquema antes do envio, ficam para quando o XSD for
    obtido. As versões do leiaute mudam com frequência (a 2.1.2b
    atualizada até a NT 03/2025 é a última do material enviado).

-   Fronteira com o eSocial: o leiaute não diz quando o R-4010 substitui
    a declaração do rendimento de trabalho no eSocial. A premissa do
    desenho é que o rendimento declarado no eSocial não gera R-4010.
    Precisa de confirmação do contador.

-   Coluna Classificação tributária 85 do R-4020: a leitura de que o
    código de receita muda conforme o declarante tenha ou não a
    classificação 85 (administração pública) vem do padrão dos pares S
    e N. O leiaute não a explica.

-   Recolhimento: os totais de R-9011 e R-9015 (inclusive Valor_Dctf)
    dizem o que a DCTFWeb vai cobrar, mas não desenhei a geração do
    título a pagar a partir deles, nem li o manual da DCTFWeb. Proponho
    tratar quando esse manual for estudado.

-   Parâmetros legais: os percentuais e as alíquotas citados entram como
    valores provisórios, sujeitos à validação do contador.

-   Premissa, salvo objeção: manter Cad_Ente_Federativo_Responsavel na
    Fase 0 (e não em Folha & RH); aposentar em Mov_Titulo_Retencao os
    campos de tipo de serviço, CNO e suspensão; e unificar a suspensão
    de todos os eventos em Mov_Reinf_Suspensao.

-   Notas técnicas posteriores: a NT 04/2026 entra na carga (naturezas
    11009 e 20011); notas futuras mudam a tabela oficial, e não a
    estrutura.

16\. Documentos Afetados

  ----------------------- ------------------------------------- -------------
  **Documento**           **O que muda**                        **Efeito**

  **Fase 0 --- Dicionário Cad_Ente_Federativo_Responsavel; seis *Revisão 46*
  de Dados**              domínios novos em Cad_Classe_Sistema  
                          e a troca de valores de               
                          tipo_retencao_pagamento; dois blocos  
                          em Cad_Bloco_Fechamento; catálogo de  
                          Cad_Tabela_Oficial;                   
                          Cad_Produto_Servico                   
                          (ID_Cprb_Atividade); lista de         
                          mestres; tabela de conexões           

  **Folha & RH**          Seção 4: Cad_Rh_Empregador_Esocial e  *Revisão 17*
                          \_Isencao;                            
                          Cad_Rh_Estabelecimento_Esocial        
                          (texto); Mov_Esocial_Evento           
                          (Origem_Tipo)                         

  **Contabilidade &       Seção 21 reescrita e ampliada com as  *Revisão 18*
  Fiscal**                seções 5 a 11 deste documento (38     
                          entidades novas e 2 alteradas);       
                          Mov_Titulo_Retencao; lista de mestres 
                          (Cad_Cprb_Atividade)                  

  **Fase 8 --- Jurídico** Cad_Processo (Autoria_Acao)           *Revisão 2*

  **Compras**             Serie de Mov_Nota_Fiscal_Entrada      *Só o texto*

  **CRM & Vendas**        Serie de Mov_Nota_Fiscal_Saida;       *Só o texto e
                          Tipo_Comercializacao_Rural do item    um campo*

  **Demais módulos**      ---                                   *Sem
                                                                alteração*

  **Modelo                Entidades e campos novos em Fase 0,   *Regerado*
  entidade-relacional**   Folha & RH, Contabilidade & Fiscal e  
                          Jurídico; diagramas regerados         
  ----------------------- ------------------------------------- -------------

## Documento 24: Histórico de decisões — Validação Geral, Bloco 4 (EFD-Reinf e cadastro do empregador do eSocial)

*Origem: documento 24 (`24-Historico-Decisoes-Validacao-Bloco4`).*

Consolidado em 01/10/2026, depois do comando "consolidar" de Alberto, com a escolha de conferir o desenho contra o XSD e o MOR antes de consolidar. Revisões: Fase 0 → 46; Folha & RH → 17; Contabilidade & Fiscal → 18; Fase 8 — Jurídico → 2; Compras → 19 e CRM & Vendas → 14 (série da nota com 5 posições; o CRM & Vendas ganha também um campo). Estoque, Produção, Expedição, Tesouraria, Contas a Pagar/Receber, Gestão de Contratos, Planejamento & Orçamento e Portal do Cliente não mudaram. O desenho aprovado está em `documentos/23-Validacao-Bloco4-Desenho.md`.

#### Requisito que orientou o bloco

A Reinf declara fatos que o ERP já conhece (nota de serviço com retenção de INSS, pagamento com IRRF, venda de produção rural, borderô de espetáculo), mas o leiaute pede mais detalhe do que o ERP guardava. O desenho separa três camadas: a origem (os fatos declaráveis, corrigíveis antes do envio), o evento (o que foi montado, enviado e aceito) e o retorno (o que a Receita devolve, conciliado com o que o ERP apurou). Toda tabela oficial entra como linha com vigência, carregada por catálogo, e nunca como regra fixa no código.

#### Material usado na conferência

- XSD da EFD-Reinf v2.1.2 de 23/09/2026 (namespace v2_01_02), pacote de CNPJ alfanumérico de maio/2026 (lote assíncrono e consulta de recibos), tabelas de 15/01/2026, Tabela 01 e Anexo I do MOR.
- Manual de Orientação do Usuário (MOR) 2.1.2.1, Manual do Desenvolvedor 2.8 e manual da comunicação assíncrona 1.00.00.
- Pacote XSD do eSocial S-1.3 de 26/10/2026 (para o S-1000) e leiaute da NT 07/2026.
- Consulta pública de códigos de receita da Receita (SIEF Receitas), 1.128 códigos.

#### Decisões de Alberto e instruções da rodada, na ordem em que aconteceram

- O desenho do Bloco 4 foi aprovado como proposto, com o comando "consolidar" e a escolha de conferir contra o XSD e o MOR antes (as três opções eram: conferir e consolidar junto, consolidar como estava, ou confirmar com Alberto antes).
- A contratação do Integra Contador (Serpro) fica para depois. O desenho do bloco seguinte parte do fluxo manual (JSON do MIT importado no e-CAC e XML de saída da DCTFWeb importado no ERP), com um campo de canal (manual ou API) em cada envio e retorno, para que a API entre depois sem mudar o dicionário.
- A remoção de documentação duplicada do projeto foi autorizada; o Claude não tem permissão de apagar arquivos do projeto, e a lista do que pode sair foi entregue (cópias idênticas do XSD de 2022, XSDs superados, tabelas de 30/09/2025, pacote de lote assíncrono de 2021, pacote de comunicação do eSocial 1.6 sem a versão Alfa, XSDs antigos da saída da DCTFWeb).

#### Resultado da conferência contra o XSD e o MOR

O desenho estava correto na estrutura. O que mudou:

- **Fronteira eSocial × R-4010.** Era premissa. Agora segue o MOR 2.1.2.1: rendimento do trabalho vai só ao eSocial; vão à Reinf a pensão a ex-empregado ou dependente, o plano de saúde e outros pagamentos posteriores à rescisão sem contrato ativo; no pagamento de ação trabalhista por depósito judicial, quem declara é o banco. Casos que o sistema não consiga decidir pela competência viram pendência para o contador.
- **Classificação tributária 85 do R-4020.** Era hipótese. O Anexo I lista 217 pares Sim e Não por natureza e tributo, com código de receita diferente só na extensão. A linha válida é escolhida pela classificação do declarante no R-1000. Para a Mlegate valem as linhas Não. A regra de interpretação continua como observação ao contador.
- **identEscritDCTF** tem 19 posições (o desenho dizia 40).
- **Id do evento:** regra de 36 posições (ID, tipo de inscrição, 14 caracteres alfanuméricos, AAAAMMDDHHMMSS e sequencial de 5 dígitos), do Manual do Desenvolvedor 2.8.
- **Validação de esquema** antes de entrar em lote passou a ser regra.
- **Código de receita** com 6 posições (raiz de 4 e extensão de 2). A planilha do Anexo I perdeu os zeros à esquerda de 92 códigos (52 do R-4010 e 40 do R-4020); a carga trata o código como texto.
- **Raiz de 4 dígitos** conferida contra a consulta pública SIEF Receitas. Todas as raízes da tabela do MIT existem e estão ativas. Cinco códigos foram criados depois de janeiro/2025 (4948, 4977, 6491, 6518 e 6524); o 6518 (IOF) é o único que pode interessar à Mlegate.
- **XSD da Reinf com grafia fora do padrão:** vlrCRQuisSuspCalc no R-9015. O leitor de retorno usa o nome do esquema oficial.
- **S-1000 conferido contra o XSD do eSocial:** todos os campos do desenho existem, menos indSiafi, que está no leiaute mas ainda não no pacote XSD de 26/10/2026. O campo fica e só é enviado quando o esquema o aceitar.
- **Versão nas entidades mestre:** Cad_Natureza_Rendimento, Cad_Entidade_Ligada_Reinf, Cad_Cprb_Atividade e Cad_Ente_Federativo_Responsavel ganham o campo de versão (identidade + versão, Fase 0, seção 2).
- Pontos do desenho que dependiam de material ainda não enviado (XSD, MOR, Manual do Desenvolvedor) ficaram resolvidos com a chegada dele; a seção 15 do desenho (pontos em aberto) não entra no documento consolidado.

#### Resultado da consolidação

- 38 entidades novas e 2 alteradas na Contabilidade & Fiscal (seção 21 reescrita e renumerada em 21.1 a 21.9), 2 novas na Folha & RH (Cad_Rh_Empregador_Esocial e Cad_Rh_Empregador_Esocial_Isencao) e 1 na Fase 0 (Cad_Ente_Federativo_Responsavel).
- Mov_Titulo_Retencao: Codigo_Receita de 4 para 6 posições; entram ID_Rendimento e ID_Servico_Previdenciario (só um dos dois); saem ID_Tipo_Servico_Inss, Cno, ID_Processo_Suspensao e Valor_Suspenso.
- 6 domínios novos em Cad_Classe_Sistema (classificacao_tributaria_contribuinte, tipo_evento_reinf, forma_tributacao_exterior, relacao_fonte_pagadora_exterior, grupo_natureza_rendimento e codigo_ajuste_cprb) e troca dos valores de tipo_retencao_pagamento.
- Blocos de fechamento reinf_previdenciario e reinf_retencoes.
- Cad_Tabela_Oficial: entes_federativos_responsaveis, reinf_natureza_rendimento, reinf_tabelas_dominio, reinf_cprb_atividade e codigo_receita_darf.
- NT 04/2026: naturezas 11009 e 20011 tratadas como inclusões na carga.
- Mov_Esocial_Evento.Origem_Tipo ganha cad_rh_empregador_esocial; Cad_Processo ganha Autoria_Acao; Cad_Produto_Servico ganha ID_Cprb_Atividade; Mov_Nota_Fiscal_Saida_Item ganha Tipo_Comercializacao_Rural; a série das notas passa de 3 para 5 posições.
- Auditoria do modelo ER: 512 entidades, 1.324 chaves estrangeiras diretas e 18 referências genéricas; 0 chaves estrangeiras sem alvo, 0 nomes duplicados e 0 entidades sem chave primária. O modelo foi regerado nos módulos 01, 10, 11 e 14 e no índice mestre. Os 4 diagramas novos do módulo 10 e os dos módulos 01 e 11 estão em notação Mermaid, e não em imagem, porque o gerador original não estava disponível. Os módulos 03 e 05 não precisaram de regeração.

#### Pontos que seguem em aberto

- Percentuais de retenção (11%, 3,5%, 4%, 3% e 2%), alíquotas de CP, RAT, Senar e CPRB e prazos: provisórios até o contador validar, pelo mecanismo do Bloco 3.
- Declarante pessoa física (classificações 21 e 22, CAEPF, data de óbito): não modelado, porque Cad_Empresa é pessoa jurídica.
- Geração do título a pagar a partir dos totais R-9011 e R-9015: tratada no bloco MIT e DCTFWeb.
- Ajustes da Folha trazidos pela NT 07/2026, a aprovar por Alberto em documento próprio: salário-paternidade a partir de 2027-01 (ainda não no XSD de 26/10/2026), infoMesmoMtv no S-2230 e fim de infoCota a partir de 2026-10-26, cargo e local de trabalho do S-2500 a partir de 2026-10-26, limite de horas do tempo parcial a partir de 2026-11-23 e indTribFolhaPisPasep.
- Tabela de códigos de receita do MIT com as extensões posteriores a janeiro/2025: quatro conhecidas (8109-19, 8109-20, 2172-19 e 2172-20) entram na carga; qualquer outra é linha nova.
- Vencimentos tributários por periodicidade (principalmente IRRF diária, decendial e quinzenal): a validar pelo contador no bloco seguinte.

#### Próximo bloco

MIT e DCTFWeb: totalizadores S-5011, S-5012 e S-5501 e R-9011 e R-9015 como origem, JSON do MIT como saída, XML de saída da DCTFWeb como retorno com conferência do vencimento oficial (dtVenc), calendário de feriados (Banco Central) e regras de antecipa ou prorroga, SISTAD (troca do número do DARF sem perder o histórico) e PER/DCOMP (a matriz atua; sucessora usa o crédito da sucedida; cancelamento irreversível).

## Documento 25: Validação do bloco 5: desenho

*Origem: documento 25 (`25-Validacao-Bloco5-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · BLOCO 5**

**Desenho do Bloco 5 --- MIT, DCTFWeb e Recolhimento dos Tributos
Federais**

*Calendário de feriados e regras de vencimento, códigos de receita, os
totalizadores do eSocial que alimentam a DCTFWeb, o arquivo JSON do MIT,
o retorno da DCTFWeb com DARF e vinculações, a provisão da folha e o
título a pagar, o ajuste de DARF pago (SISTAD) e a compensação
(PER/DCOMP).*

Proposta para aprovação. Nada foi alterado nos documentos do dicionário;
a consolidação só acontece depois do comando "consolidar".

Mlegate

Alberto Beyeler

Outubro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
"Atualizar campo").*

1\. Escopo e Decisões Aplicadas

Este bloco fecha o que o Bloco 4 deixou para trás: os totais que a
Receita devolve na Reinf (R-9011 e R-9015) e no eSocial (S-5011, S-5012
e S-5501) dizem quanto a DCTFWeb vai cobrar, mas o dicionário ainda não
tinha a declaração, o DARF nem o título a pagar que nasce dele. O bloco
cobre:

-   O MIT (Módulo de Inclusão de Tributos): o arquivo JSON de importação
    que leva à DCTFWeb os tributos que não vêm do eSocial nem da Reinf
    (IRPJ, CSLL, IRRF, IPI, IOF, PIS/Pasep, Cofins, contribuições
    diversas, CPSS e RET/pagamento unificado).
-   A DCTFWeb: o retorno da declaração (XML de saída), com os débitos,
    as quotas, as vinculações (suspensão, compensação, parcelamento,
    deduções) e os DARFs.
-   Os três totalizadores do eSocial que alimentam a DCTFWeb (S-5011,
    S-5012 e S-5501), que ainda não existiam no dicionário.
-   O calendário de feriados, os códigos de receita e as regras de
    vencimento e de prazo de entrega.
-   O recolhimento: a provisão da folha, o título a pagar, o ajuste de
    DARF pago no SISTAD e o registro do PER/DCOMP.

Decisões que orientam o desenho:

-   Base única: as decisões seguem os documentos de Alberto. Onde o
    material oficial pede algo que o dicionário não tinha, a entidade
    nova entra no módulo dono do assunto e as existentes só ganham campo
    quando não há alternativa.
-   Integra Contador (Serpro) fica para depois, por decisão de Alberto.
    O desenho parte do fluxo manual: o ERP gera o JSON do MIT, uma
    pessoa o importa no e-CAC, transmite a DCTFWeb e importa de volta o
    XML de saída. Cada envio e cada retorno registra o canal (manual ou
    API) e uma referência do canal, para que a API entre depois sem
    mudar o dicionário.
-   Folha e recolhimento (decisão de 01/10/2026, a confirmar pelo
    Alberto na aprovação do bloco): a folha lança INSS e IRRF só como
    provisão contábil, sem gerar título. Quando chegam o S-5011 e o
    S-5012, nasce o título no Contas a Pagar e o lançamento contábil
    baixa a provisão contra o a pagar, o mesmo padrão da comissão e do
    royalty (Contas a Pagar/Receber, seção 7). O DARF da DCTFWeb passa a
    se ligar aos títulos que já existem.
-   A DCTFWeb não calcula nada: recebe valores prontos do eSocial, da
    Reinf e do MIT. O ERP controla as três origens e confere cada uma.
-   O MIT não informa forma de quitação. Pagamento, compensação e
    parcelamento são reconhecidos pela Receita automaticamente; o ERP só
    registra o que a Receita devolve no XML.
-   Declaração, MIT, DARF e PER/DCOMP são sempre da matriz (CNPJ raiz).
    O MIT bloqueia o encerramento por filial desde setembro de 2025, e o
    PER/DCOMP exige acesso pela matriz mesmo quando o crédito foi
    apurado por uma filial.

Material usado: Manual da DCTFWeb (janeiro/2025), Perguntas e Respostas
da DCTFWeb (23/09/2025), guia rápido da DCTFWeb, XSD do XML de saída da
DCTFWeb (08/08/2025, mais o da reclamatória trabalhista de 29/03/2023),
Manual do MIT (janeiro/2025), leiaute do JSON do MIT (retificado em
20/02/2025), esquema JSON e exemplos, pacote XSD do eSocial S-1.3 de
26/10/2026 (S-5011, S-5012 e S-5501), Manual do SISTAD v03
(setembro/2024), Orientações do e-CAC e do PER/DCOMP Web (21/07/2026), a
consulta pública de códigos de receita da Receita (SIEF Receitas) e o
catálogo do Integra Contador, só como referência futura.

2\. Como o Desenho Está Organizado

O ciclo do mês, na ordem em que acontece:

1.  A folha fecha e lança o INSS e o IRRF só como provisão contábil, sem
    título. O eSocial processa e devolve o S-5011 (contribuições e
    PIS/Pasep sobre a folha) e o S-5012 (IRRF). Cada um vira um
    Mov_Esocial_Retorno, com uma linha por código de receita; cada linha
    gera o título a pagar e o lançamento que baixa a provisão contra o a
    pagar.
2.  A Reinf fecha as séries R-2000 e R-4000 e devolve o R-9011 e o
    R-9015. Esses retornos já existem no dicionário (Mov_Reinf_Retorno,
    Bloco 4).
3.  O fiscal fecha as apurações de IRPJ, CSLL, PIS, Cofins, IPI, IOF e
    RET. Cada valor a recolher vira um Mov_Mit_Debito, com o código de
    receita resolvido pelo cadastro.
4.  O sistema valida a apuração do MIT, gera o JSON com o nome oficial e
    guarda o arquivo. Uma pessoa o importa no MIT (e-CAC, pela matriz),
    confere e encerra a apuração.
5.  A pessoa transmite a DCTFWeb no e-CAC, com certificado ou
    procuração, até o prazo de entrega.
6.  A pessoa baixa o XML de saída e o importa no ERP. A importação cria
    a declaração, os débitos, as vinculações e os DARFs.
7.  O sistema concilia: cada débito contra a origem (S-5011, S-5012,
    S-5501, R-9011, R-9015, MIT) e o vencimento calculado contra o
    oficial (dtVenc).
8.  A Tesouraria paga o DARF e a baixa fecha os títulos ligados a ele;
    só os débitos que não têm título anterior (MIT e, se for o caso,
    Reinf) geram título a partir do DARF.
9.  Se um DARF pago precisar de ajuste, o SISTAD gera um novo DARF no
    mesmo valor; se houver crédito para usar, o PER/DCOMP registra a
    compensação.

  -------------------------- -------------------------------------------------------------- ----------------------
  **Etapa**                  **Entidades**                                                  **Onde está**

  **Calendário e prazos**    Cad_Feriado, Cad_Regra_Vencimento                              *Seção 3.*

  **Códigos de receita**     Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita                    *Seção 3.*

  **Origem eSocial**         Mov_Esocial_Retorno, \_Cr e \_Base_Pis_Pasep (Folha & RH)      *Seção 4.*

  **Origem Reinf**           Mov_Reinf_Retorno e filhos (já existem)                        *Bloco 4.*

  **MIT**                    Mov_Mit_Apuracao, \_Evento_Especial, \_Debito, \_Suspensao e   *Seção 5.*
                             \_Suspensao_Debito

  **DCTFWeb**                Mov_Dctfweb_Declaracao, \_Origem, \_Debito, \_Debito_Quota,    *Seção 6.*
                             \_Vinculacao, \_Darf e \_Darf_Item

  **Título a pagar e         Mov_Titulo (três valores novos de Origem_Tipo), a reversão da  *Seção 7.*
  provisão**                 provisão da folha e Mov_Retencao_Consolidacao e \_Item

  **Ajuste e compensação**   Mov_Sistad_Ajuste, \_Item, Mov_Perdcomp e \_Debito,            *Seção 8.*
                             Mov_Pagamento_A_Maior
  -------------------------- -------------------------------------------------------------- ----------------------

3\. Fase 0 --- Revisão 47

Quatro cadastros nascem na Fase 0, pelo mesmo motivo que levou o ente
federativo responsável para lá no Bloco 4: mais de um módulo os consome.
O calendário de feriados e as regras de vencimento servem ao Fiscal, à
Folha (vencimento de INSS, FGTS e IRRF) e à Tesouraria; os códigos de
receita servem a todos os módulos que geram guia. Esta posição foi
confirmada em 01/10/2026 (registrado na conversa; o Alberto a confirma
na aprovação do bloco).

3.1. Calendário de feriados

O dicionário não tinha calendário. Qualquer regra de "antecipa" ou
"prorroga" precisa dele. A fonte oficial dos feriados bancários é o
calendário do Banco Central; o dia não útil para fins de pagamento é
sábado, domingo ou feriado bancário. Estado e município entram para os
módulos que dependem do calendário local (Folha e Tesouraria); para
tributo federal vale o calendário nacional (premissa, seção 13).

Cad_Feriado

Nova. Um dia que não é útil para o calendário indicado. Carga anual pelo
mecanismo de Cad_Tabela_Oficial (feriados_bancarios_bcb); feriados
estaduais e municipais são cadastrados à mão. A unicidade é por data,
abrangência, estado e município.

*Vigência: não --- cada linha é um dia; um feriado revogado é excluído da lista.*

  ---------------------- -------------------------------------- ----------------------------------------------
  **Campo**              **Tipo lógico**                        **Descrição / regra**

  **ID_Feriado**         *identificador*                        ---

  **Data**               *data*                                 O dia do feriado.

  **Descricao**          *texto (100)*                          Nome do feriado.

  **Abrangencia**        *enumeração {nacional, estadual,       Nacional vale para todo o país.
                         municipal}*

  **ID_Estado**          *referência (Cad_Estado, opcional)*    Obrigatório quando Abrangencia = estadual.

  **ID_Municipio**       *referência (Cad_Municipio, opcional)* Obrigatório quando Abrangencia = municipal.

  **Feriado_Bancario**   *booleano*                             Verdadeiro quando não há expediente bancário
                                                                no dia. Só os feriados bancários tornam o dia
                                                                não útil para pagamento de tributo.

  **Fonte**              *texto, opcional*                      Calendário do Banco Central, ato legal ou
                                                                lançamento manual.
  ---------------------- -------------------------------------- ----------------------------------------------

3.2. Códigos de receita

Os campos Codigo_Receita já existentes (Mov_Titulo_Retencao e
Cad_Natureza_Rendimento_Codigo_Receita) continuam como texto de 6
posições e passam a ser validados contra estes cadastros. Há duas
camadas, porque as duas fontes oficiais têm formas diferentes: a
consulta pública da Receita (SIEF Receitas) traz só a raiz de 4 dígitos,
com denominação, base legal, criação e extinção, e a tabela do Manual do
MIT traz o código completo de 6 dígitos (raiz mais extensão), com grupo
e periodicidade. A tabela do manual é de janeiro/2025, não tem as
extensões criadas depois (8109-19, 8109-20, 2172-19 e 2172-20, do
Perguntas e Respostas) e é complementada pela carga.

Cad_Codigo_Receita_Raiz

Nova. A raiz de 4 dígitos de um código de receita de DARF. Carga da
consulta pública da Receita (1.128 códigos, dos quais 944 ativos na data
da carga). A criação e a extinção da raiz são o início e o fim da
vigência.

*Vigência: sim.*

  ----------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                           **Tipo lógico**                        **Descrição / regra**

  **ID_Codigo_Receita_Raiz**          *identificador*                        ---

  **ID_Codigo_Receita_Raiz_Versao**   *identificador da versão*              Chave primária da versão (tabela física
                                                                             Cad_Codigo_Receita_Raiz_Versao).
                                                                             ID_Codigo_Receita_Raiz é a identidade, única e
                                                                             referenciada pelas outras tabelas; cada versão
                                                                             guarda a sua janela de vigência --- Fase 0,
                                                                             seção 2.

  **Codigo**                          *código (4) --- identidade*            Texto com zeros à esquerda preservados.

  **Denominacao**                     *texto (250)*                          Denominação oficial. A consulta pública a
                                                                             corta em alguns códigos; a carga guarda o que
                                                                             veio.

  **Base_Legal**                      *texto, opcional*                      Base legal da consulta pública.

  **ID_Imposto**                      *referência (Cad_Imposto, opcional)*   O tributo a que a raiz pertence, quando o
                                                                             catálogo de tributos o tiver.

  **Vigencia_Inicio**                 *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                    *data*                                 Último dia em que esta versão vale
                                                                             (inclusive). Sempre preenchida: 31/12/9999
                                                                             quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**                 *texto, opcional*                      Por que esta versão foi criada.
  ----------------------------------- -------------------------------------- ----------------------------------------------

Cad_Codigo_Receita

Nova. O código de receita completo, de 6 dígitos, como o MIT, a DCTFWeb,
a Reinf e o eSocial o enxergam. Carga da tabela do Manual do MIT (240
códigos, com periodicidade), do Anexo I do Manual da DCTFWeb (origem) e
do Anexo II (suspensão direta), mais as extensões criadas depois de
janeiro/2025.

*Vigência: sim.*

  ------------------------------ -------------------------------------- ----------------------------------------------
  **Campo**                      **Tipo lógico**                        **Descrição / regra**

  **ID_Codigo_Receita**          *identificador*                        ---

  **ID_Codigo_Receita_Versao**   *identificador da versão*              Chave primária da versão (tabela física
                                                                        Cad_Codigo_Receita_Versao). ID_Codigo_Receita
                                                                        é a identidade, única e referenciada pelas
                                                                        outras tabelas; cada versão guarda a sua
                                                                        janela de vigência --- Fase 0, seção 2.

  **ID_Codigo_Receita_Raiz**     *referência (Cad_Codigo_Receita_Raiz)  A raiz do código. Os 4 primeiros dígitos de
                                 --- identidade*                        Codigo.

  **Codigo**                     *código (6) --- identidade*            Raiz mais extensão (por exemplo 022012), zeros
                                                                        à esquerda preservados.

  **Descricao**                  *texto (250)*                          Descrição do código.

  **Grupo_Tributo_Mit**          *enumeração {irpj, csll, irrf, ipi,    O grupo do arquivo JSON do MIT a que o código
                                 iof, pis_pasep, cofins,                pertence. Vazio nos códigos que o MIT não
                                 contribuicoes_diversas, cpss,          aceita (os que vêm do eSocial e da Reinf).
                                 ret_pagamento_unificado}, opcional*

  **Periodicidade**              *enumeração {diaria, semanal,          Periodicidade do débito. Define se PaDebito é
                                 decendial, quinzenal, mensal,          exigido (diária, decendial e quinzenal) e se o
                                 trimestral, anual}, opcional*          ano e o trimestre postergados se aplicam.

  **Origem_Declaracao**          *enumeração {esocial, reinf_cp,        A origem na DCTFWeb (Anexo I do manual). Vazio
                                 reinf_ret, mit, sero}, opcional*       quando o mesmo código aparece em mais de uma
                                                                        origem; nesse caso a validação não usa a
                                                                        origem.

  **Permite_Suspensao_Direta**   *booleano*                             Verdadeiro para os códigos do Anexo II do
                                                                        Manual da DCTFWeb, que aceitam suspensão
                                                                        direta.

  **Fonte**                      *texto*                                De onde a linha veio: tabela do Manual do MIT,
                                                                        Perguntas e Respostas, Anexo I, consulta
                                                                        pública ou lançamento manual.

  **Vigencia_Inicio**            *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**               *data*                                 Último dia em que esta versão vale
                                                                        (inclusive). Sempre preenchida: 31/12/9999
                                                                        quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**            *texto, opcional*                      Por que esta versão foi criada.
  ------------------------------ -------------------------------------- ----------------------------------------------

3.3. Regras de vencimento e de prazo de entrega

A DCTFWeb tem duas datas que não se confundem: o prazo de entrega da
declaração (último dia útil do mês seguinte, na categoria Geral) e o
vencimento do DARF (dia 20 do mês seguinte, para a contribuição
previdenciária, e outros dias para os demais tributos). O ERP calcula as
duas como previsão, a partir desta tabela e do calendário. O vencimento
oficial vem no XML de saída (dtVenc do grupo PerfilDarf) e prevalece
sobre a previsão; a diferença vira pendência (seção 9).

Cada regra diz a quem se aplica (origem, periodicidade e, se preciso,
uma raiz de código de receita), a partir de que fim de período conta e
como cai quando o dia não é útil. A regra mais específica vence: raiz de
código antes de origem e periodicidade. A carga inicial é provisória até
o contador validar, pelo mecanismo do Bloco 3 (Situacao_Dado e
ID_Instancia_Aprovacao). Os valores iniciais que já tenho:

  -------------------------------------- ---------------------------------------------------- ----------------------
  **Aplica-se a**                        **Prazo**                                            **Dia não útil**

  **Contribuição previdenciária (eSocial Dia 20 do mês seguinte (confirmado pelo guia rápido) *Antecipa.*
  e Reinf CP, pela DCTFWeb)**

  **IRPJ e CSLL, estimativa mensal**     Último dia útil do mês seguinte                      *Já é dia útil.*

  **IRPJ e CSLL, trimestral**            Último dia útil do mês seguinte ao trimestre; quotas *Já é dia útil.*
                                         nos dois meses seguintes

  **IRPJ e CSLL, ajuste anual (lucro     Último dia útil de março do ano seguinte             *Já é dia útil.*
  real)**

  **PIS/Pasep e Cofins**                 Dia 25 do mês seguinte (financeiras: dia 20, a       *Antecipa.*
                                         confirmar)

  **IPI**                                Dia 25 do mês seguinte (exceções por produto, a      *Antecipa.*
                                         confirmar)

  **FGTS Digital**                       Dia 7 do mês seguinte                                *Antecipa.*

  **DAS (Simples Nacional)**             Dia 20 do mês seguinte                               *Prorroga.*

  **Entrega: DCTFWeb Geral e             Último dia útil do mês seguinte                      *Já é dia útil.*
  Reclamatória**

  **Entrega: DCTFWeb 13º salário**       Dia 20 de dezembro                                   *Conforme a regra.*

  **Entrega: Espetáculo Desportivo e     Segundo dia útil após o evento; último dia útil do   *Já é dia útil.*
  Aferição**                             mês da aferição

  **IRRF (mensal, diário, decendial,     *Sem valor inicial: a tabela completa depende do     *A definir.*
  quinzenal e semanal), IOF, CIDE e      contador.*
  demais**
  -------------------------------------- ---------------------------------------------------- ----------------------

Cad_Regra_Vencimento

Nova. Uma regra de prazo para pagamento de tributo ou entrega de
declaração, por vigência. A data vem da regra, e nunca de uma exceção
escrita no código.

*Vigência: sim.*

  -------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                        **Tipo lógico**                        **Descrição / regra**

  **ID_Regra_Vencimento**          *identificador*                        ---

  **ID_Regra_Vencimento_Versao**   *identificador da versão*              Chave primária da versão (tabela física
                                                                          Cad_Regra_Vencimento_Versao).
                                                                          ID_Regra_Vencimento é a identidade, única e
                                                                          referenciada pelas outras tabelas; cada versão
                                                                          guarda a sua janela de vigência --- Fase 0,
                                                                          seção 2.

  **Finalidade**                   *enumeração {pagamento,                O vencimento do DARF ou o prazo de entrega da
                                   entrega_declaracao}*                   declaração.

  **Origem_Declaracao**            *enumeração {esocial, reinf_cp,        A que fonte a regra se aplica. Vazio vale para
                                   reinf_ret, mit, sero, fgts_digital,    qualquer origem.
                                   das, outra}, opcional*

  **Periodicidade**                *enumeração {diaria, semanal,          Periodicidade do débito. Vazio vale para
                                   decendial, quinzenal, mensal,          qualquer uma.
                                   trimestral, anual}, opcional*

  **ID_Codigo_Receita_Raiz**       *referência (Cad_Codigo_Receita_Raiz,  Regra específica de uma raiz de código de
                                   opcional)*                             receita; vence as de origem e periodicidade.

  **Referencia_Fim**               *enumeração {fim_do_mes,               O ponto a partir do qual o prazo conta.
                                   fim_do_trimestre, fim_do_decendio,
                                   fim_da_quinzena, fim_da_semana,
                                   dia_do_fato, ano_calendario}*

  **Meses_Deslocamento**           *número*                               Quantos meses depois do ponto de referência
                                                                          (por exemplo 1 para o mês seguinte).

  **Tipo_Dia**                     *enumeração {dia_fixo,                 Como o dia é escolhido dentro do mês.
                                   ultimo_dia_util, dias_uteis_apos}*

  **Dia_Fixo**                     *número, opcional*                     O dia do mês quando Tipo_Dia = dia_fixo.

  **Mes_Fixo**                     *número, opcional*                     O mês do ano quando o prazo cai em mês fixo
                                                                          (março no ajuste anual, dezembro no 13º).

  **Dias_Uteis_Apos**              *número, opcional*                     Quando Tipo_Dia = dias_uteis_apos (por exemplo
                                                                          2 no espetáculo desportivo).

  **Dia_Nao_Util**                 *enumeração {antecipa, prorroga}*      Para onde vai a data quando cai em sábado,
                                                                          domingo ou feriado bancário.

  **Fundamento_Legal**             *texto, opcional*                      A norma que fixa o prazo.

  **Situacao_Dado**                *enumeração {provisorio, validado}*    A carga inicial sai provisória até o contador
                                                                          validar (mecanismo do Bloco 3).

  **ID_Instancia_Aprovacao**       *referência (Mov_Aprovacao_Instancia,  A validação do contador, pela área de
                                   opcional)*                             aprovação validacao_dado_legal.

  **Vigencia_Inicio**              *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**                 *data*                                 Último dia em que esta versão vale
                                                                          (inclusive). Sempre preenchida: 31/12/9999
                                                                          quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**              *texto, opcional*                      Por que esta versão foi criada.
  -------------------------------- -------------------------------------- ----------------------------------------------

3.4. Domínios, tabelas oficiais e demais ajustes da Fase 0

  ---------------------------- ------------------------------------------------------------ ------------------------
  **Onde**                     **O que muda**                                               **Observação**

  **Cad_Classe_Sistema**       Domínios novos: categoria_dctfweb (os sete códigos do XSD:   *Quais códigos são quais
                               40, 41, 44, 45, 46, 50 e 51; o manual lista sete categorias  categorias: ver seção
                               --- Geral, Geral PF, 13º salário, 13º salário PF, Espetáculo 13.*
                               Desportivo, Aferição e Reclamatória Trabalhista --- mas não
                               diz qual código é qual); qualificacao_pj_mit (as 12
                               qualificações da pessoa jurídica); motivo_suspensao (os 13
                               motivos que o XML da DCTFWeb aceita: 1, 2, 3, 4, 5, 8, 9,
                               10, 11, 12, 13, 14 e 15; o MIT usa só 10 deles: 1, 2, 4, 5,
                               8, 9, 10, 11, 12 e 13).

  **Cad_Classe_Sistema**       tipo_evento_esocial ganha S-5011, S-5012 e S-5501.           *Domínio que já existe.*

  **Cad_Classe_Sistema**       meio_recolhimento_tributo (domínio que já existe) passa a    *Valor novo.*
                               distinguir o DARF da DCTFWeb do DARF avulso.

  **Mov_Lote_Lancamento**      Origem_Tipo ganha reversao_provisao_encargos_folha e         *Padrão da reversão da
                               estorno_reversao_provisao_encargos_folha, os dois com        comissão.*
                               ID_Origem apontando para Mov_Esocial_Retorno_Cr. Campo novo
                               ID_Lote_Estornado (referência a Mov_Lote_Lancamento,
                               autorreferência, opcional): o lote que o estorno desfaz. O
                               estorno traz sempre a descrição "Reversão de dados
                               contabilizados".

  **Cad_Classe_Sistema**       campo_criterio_regra (domínio que já existe) ganha           *Valor novo.*
                               natureza_titulo_folha, para o Motor de Regras escolher a
                               conta de provisão de INSS e IRRF em vez do contas a pagar.

  **Cad_Obrigacao_Acessoria**  Linha nova: MIT. DCTFWEB e REINF já existem.                 *Cadastro aberto.*

  **Cad_Tabela_Oficial**       Entradas novas: feriados_bancarios_bcb (anual),              *codigo_receita_darf já
                               codigo_receita_mit (tabela do manual, 240 códigos),          foi criada no Bloco 4.*
                               codigo_receita_dctfweb (Anexos I e II).
  ---------------------------- ------------------------------------------------------------ ------------------------

4\. Folha & RH --- Revisão 18: Retornos do eSocial para a DCTFWeb

O eSocial devolve três totalizadores que alimentam a DCTFWeb. O S-5011
traz as contribuições sociais por código de receita, consolidadas e por
estabelecimento, com o valor suspenso, e as bases do PIS/Pasep sobre a
folha. O S-5012 traz o IRRF por código de receita, mensal e diário
(residentes no exterior). O S-5501 traz os tributos de um processo
trabalhista e alimenta a DCTFWeb de Reclamatória Trabalhista. As bases
de remuneração por lotação e categoria do S-5011 ficam só no XML
guardado: a conciliação desta seção compara apenas os valores por código
de receita.

Decisão de 01/10/2026 (P-15): a liquidação da folha não gera mais título
de INSS nem de IRRF retido; lança só a provisão contábil. O S-5011 e o
S-5012 passam a ser o gatilho do título e da baixa da provisão (seção
7). O FGTS Digital, a pensão alimentícia, o consignado e o líquido do
colaborador não mudam.

Mov_Esocial_Retorno

Nova. Um totalizador recebido do eSocial (S-5011, S-5012 ou S-5501).

*Vigência: não.*

  -------------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                              **Tipo lógico**                        **Descrição / regra**

  **ID_Retorno_Esocial**                 *identificador*                        ---

  **ID_Empresa**                         *referência (Cad_Empresa)*             O empregador (matriz).

  **ID_Tipo_Evento**                     *referência (Cad_Classe_Sistema,       S-5011, S-5012 ou S-5501.
                                         domínio = tipo_evento_esocial)*

  **Indicador_Apuracao**                 *enumeração {mensal, anual_13o}*       indApuracao do S-5011, valores 1 e 2 (XSD de
                                                                                26/10/2026): 2 é a apuração anual do 13º
                                                                                salário. O S-5012 e o S-5501 são sempre
                                                                                mensais.

  **Periodo_Apuracao**                   *competência, opcional*                perApur no formato AAAA-MM, quando a apuração
                                                                                é mensal. Vazio no S-5501, que traz o período
                                                                                de referência por linha, e na apuração anual.

  **Ano_Referencia**                     *número, opcional*                     perApur no formato AAAA, quando
                                                                                Indicador_Apuracao = anual_13o. Exatamente um
                                                                                entre Periodo_Apuracao e Ano_Referencia é
                                                                                preenchido, como em Mov_Rh_Folha_Apuracao.

  **ID_Processo_Trabalhista_Apuracao**   *referência                            Só no S-5501: a apuração do processo
                                         (Mov_Rh_Processo_Trabalhista_Apuracao, trabalhista (nrProcTrab) que o originou.
                                         opcional)*

  **Numero_Recibo_Base**                 *texto (60)*                           nrRecArqBase: o recibo do evento de origem,
                                                                                como veio.

  **ID_Evento_Esocial**                  *referência (Mov_Esocial_Evento,       O evento enviado que originou o totalizador,
                                         opcional)*                             achado pelo recibo.

  **Situacao_Vigencia**                  *enumeração {vigente, substituido}*    substituido quando um totalizador posterior da
                                                                                mesma chave (empresa, tipo de evento,
                                                                                indicador de apuração e período) o substitui,
                                                                                depois da reabertura e do novo fechamento da
                                                                                folha (seção 7.6).

  **ID_Retorno_Anterior**                *referência (Mov_Esocial_Retorno,      O totalizador que este substitui.
                                         autorreferência, opcional)*

  **Existencia_Informacao**              *enumeração {ha_valores,               indExistInfo, valores 1 a 3 (S-5011 e S-5012).
                                         movimento_sem_valores, sem_movimento}*

  **Valor_Desconto_Segurado**            *número, opcional*                     vrDescCP do S-5011 (infoCPSeg): o total
                                                                                descontado dos segurados. Base de comparação
                                                                                com o INSS retido que a folha provisionou.

  **Valor_Contribuicao_Segurado**        *número, opcional*                     vrCpSeg do S-5011: a contribuição do segurado
                                                                                calculada pelo eSocial.

  **Valor_Provisao_Folha**               *número, opcional*                     A provisão de INSS (S-5011) ou de IRRF retido
                                                                                (S-5012) que as folhas contabilizadas da
                                                                                competência lançaram, somada na matriz.
                                                                                Calculada na conciliação, e não digitada.

  **Valor_Diferenca_Provisao**           *número, opcional*                     O valor oficial menos Valor_Provisao_Folha,
                                                                                pela base que a P-31 definir. Diferente de
                                                                                zero (acima da tolerância) marca o retorno
                                                                                como divergente.

  **ID_Lote_Diferenca**                  *referência (Mov_Lote_Lancamento,      O lançamento que levou a diferença para a
                                         opcional)*                             conta de diferença (seção 7.2).

  **Origem_Recebimento**                 *enumeração {consulta_webservice,      Como o totalizador chegou ao ERP.
                                         importacao_manual}*

  **Data_Hora_Recebimento**              *data/hora*                            ---

  **Xml_Retorno**                        *texto*                                O totalizador como recebido, com as bases de
                                                                                remuneração por lotação e categoria.

  **Situacao_Conciliacao**               *enumeração {nao_conferido, conferido, Resultado da comparação com o que a folha
                                         divergente}*                           apurou (seção 9).

  **Data_Hora_Conciliacao**              *data/hora, opcional*                  ---
  -------------------------------------- -------------------------------------- ----------------------------------------------

Mov_Esocial_Retorno_Cr

Nova. Um valor por código de receita de um totalizador. O S-5011 e o
S-5501 trazem o nível do contribuinte (infoCRContrib) e, no S-5011, o do
estabelecimento (infoCREstab); o S-5012 traz o IRRF mensal (infoCRMen) e
o diário (infoCRDia).

*Vigência: não.*

  ---------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                    **Tipo lógico**                        **Descrição / regra**

  **ID_Retorno_Cr**            *identificador*                        ---

  **ID_Retorno_Esocial**       *referência (Mov_Esocial_Retorno)*     ---

  **Nivel**                    *enumeração {contribuinte,             infoCRContrib ou infoCREstab.
                               estabelecimento}*

  **ID_Filial**                *referência (Cad_Filial, opcional)*    O estabelecimento (ideEstab) quando Nivel =
                                                                      estabelecimento.

  **Grupo**                    *enumeração                            S-5011: contribuição; S-5012: IRRF; S-5501
                               {contribuicao_previdenciaria, irrf}*   traz os dois (infoCRContrib e infoCRIRRF).

  **Periodicidade**            *enumeração {mensal, diaria}*          Mensal (CRMen) ou diária (CRDia, residente no
                                                                      exterior).

  **Dia_Apuracao**             *número, opcional*                     perApurDia do IRRF diário.

  **Competencia_Referencia**   *competência, opcional*                perRef do S-5501.

  **Codigo_Receita**           *código (6)*                           tpCR, CRMen ou CRDia. Validado contra
                                                                      Cad_Codigo_Receita na data do fato.

  **Valor_Cr**                 *número*                               vrCR, vrCRMen ou vrCRDia: o valor do código de
                                                                      receita.

  **Valor_Cr_Suspenso**        *número, opcional*                     vrCRSusp ou vrSuspCR: a parte com
                                                                      exigibilidade suspensa.

  **ID_Titulo**                *referência (Mov_Titulo, opcional)*    O título a pagar que nasceu desta linha (seção
                                                                      7). Só as linhas de nível contribuinte com
                                                                      valor maior que zero geram título; o nível
                                                                      estabelecimento serve à conciliação.

  **ID_Lote_Reversao**         *referência (Mov_Lote_Lancamento,      O lançamento que baixou a provisão da folha
                               opcional)*                             contra o contas a pagar (Origem_Tipo =
                                                                      reversao_provisao_encargos_folha).

  **ID_Lote_Estorno**          *referência (Mov_Lote_Lancamento,      O lançamento que estornou a reversão quando o
                               opcional)*                             totalizador foi substituído (Origem_Tipo =
                                                                      estorno_reversao_provisao_encargos_folha,
                                                                      seção 7.6).

  **Tratamento_Retificacao**   *enumeração {integral, complementar,   Como a linha foi tratada quando substituiu
                               sem_alteracao, pagamento_a_maior},     outra: integral (estorno e valor correto
                               opcional*                              integral, seção 7.6), complementar (título só
                                                                      pela diferença, título anterior já pago),
                                                                      sem_alteracao (valor igual) ou
                                                                      pagamento_a_maior (valor menor depois do
                                                                      pagamento: registrado em
                                                                      Mov_Pagamento_A_Maior, seção 8.2).
  ---------------------------- -------------------------------------- ----------------------------------------------

Mov_Esocial_Retorno_Base_Pis_Pasep

Nova. A base do PIS/Pasep sobre a folha (basesPisPasep do S-5011),
enviada quando o empregador optou por esse regime (indTribFolhaPisPasep
do S-1000 e do S-5011, em vigor desde janeiro/2025).

*Vigência: não.*

  ------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                 **Tipo lógico**                        **Descrição / regra**

  **ID_Base_Pis_Pasep**     *identificador*                        ---

  **ID_Retorno_Esocial**    *referência (Mov_Esocial_Retorno)*     ---

  **ID_Filial**             *referência (Cad_Filial, opcional)*    O estabelecimento, quando o totalizador a
                                                                   informa por estabelecimento.

  **Valor_Base**            *número*                               vrBcPisPasep.

  **Valor_Base_Suspensa**   *número, opcional*                     vrBcPisPasepSusp.
  ------------------------- -------------------------------------- ----------------------------------------------

5\. Contabilidade & Fiscal --- Revisão 19: o MIT

O MIT reúne os tributos federais não previdenciários que não vêm do
eSocial nem da Reinf. O ERP guarda a apuração do mês em entidades
próprias, valida as regras que o esquema JSON oficial não traz (as
regras condicionais entre qualificação da pessoa jurídica e grupos de
tributo, o balanço de redução, os débitos após evento especial) e gera o
arquivo. O nome do arquivo é a raiz do CNPJ da matriz (8 caracteres,
aceitando o CNPJ alfanumérico), mais "-MIT-" e o período AAAAMM, mais
".json" (exemplo 87654321-MIT-202504.json).

Os valores dos débitos não são digitados: cada Mov_Mit_Debito aponta
para a apuração que o gerou (IRPJ e CSLL, PIS, Cofins, IPI, ou a
apuração imobiliária do RET). Só o que não tem apuração no ERP (IOF,
CIDE, CPSS, contribuições diversas e IRRF que não vem do eSocial nem da
Reinf) é lançado à mão, com justificativa.

Mov_Mit_Apuracao

Nova. A apuração do MIT de uma empresa para um mês. Cada retificação é
uma nova apuração, ligada à anterior.

*Vigência: não.*

  --------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                         **Tipo lógico**                        **Descrição / regra**

  **ID_Apuracao_Mit**               *identificador*                        ---

  **ID_Empresa**                    *referência (Cad_Empresa)*             A matriz. O MIT é sempre da raiz do CNPJ.

  **Competencia**                   *competência*                          MesApuracao e AnoApuracao.

  **Sem_Movimento**                 *booleano*                             SemMovimento. Verdadeiro dispensa débitos.

  **ID_Qualificacao_Pj**            *referência (Cad_Classe_Sistema,       QualificacaoPj, valores 1 a 12. Cópia do
                                    domínio = qualificacao_pj_mit)*        perfil fiscal na época.

  **Tributacao_Lucro**              *enumeração {real_anual,               TributacaoLucro, valores 1 a 7. Obrigatória
                                    real_trimestral, presumido, arbitrado, quando não é sem movimento e a qualificação
                                    imune_irpj, isenta_irpj,               não é 11. Vem de
                                    optante_simples}, opcional*            Cad_Empresa_Perfil_Fiscal.Forma_Apuracao_Irpj.

  **Variacoes_Monetarias**          *enumeração {caixa, competencia,       VariacoesMonetarias, valores 1 a 3.
                                    caixa_oscilacao_cambial}, opcional*    Obrigatória quando não é sem movimento.

  **Regime_Pis_Cofins**             *enumeração {nao_cumulativa,           RegimePisCofins, valores 1 a 4. Obrigatório
                                    cumulativa,                            nas combinações de qualificação e tributação
                                    nao_cumulativa_e_cumulativa,           que o leiaute lista. Vem de
                                    nao_se_aplica}, opcional*              Cad_Empresa_Perfil_Fiscal.Incidencia_Pis_Cofins.

  **Balanco_Lucro_Real**            *booleano, opcional*                   BalancoLucroReal: a empresa levantou balanço
                                                                           ou balancete de suspensão ou redução no mês.
                                                                           Obrigatório no lucro real anual, salvo nas
                                                                           exceções de evento especial do leiaute.

  **ID_Participante_Responsavel**   *referência (Cad_Participante)*        O responsável pelo preenchimento. CPF,
                                                                           telefone e e-mail saem do cadastro do
                                                                           participante; o sistema barra a geração se
                                                                           faltar o CPF.

  **ID_Empresa_Responsavel_Crc**    *referência (Cad_Empresa_Responsavel,  O registro no CRC do responsável (UfRegistro e
                                    opcional)*                             NumRegistro), quando houver.

  **Numero_Retificacao**            *número*                               0 na apuração original; cresce a cada
                                                                           retificação.

  **ID_Apuracao_Anterior**          *referência (Mov_Mit_Apuracao,         A apuração que esta retifica.
                                    autorreferência, opcional)*

  **Resultado_Validacao**           *enumeração {nao_validado, valido,     Resultado do esquema JSON e das regras
                                    invalido}*                             condicionais. Apuração inválida não gera
                                                                           arquivo.

  **Mensagem_Validacao**            *texto, opcional*                      Erros campo a campo, para o usuário corrigir.

  **Status**                        *enumeração {em_preparo,               encerrada_no_ecac: a pessoa confirma que
                                    arquivo_gerado, encerrada_no_ecac,     importou e encerrou a apuração no MIT.
                                    substituida}*                          substituida: uma retificação a substituiu.

  **Nome_Arquivo**                  *texto (40), opcional*                 Raiz do CNPJ, "-MIT-", AAAAMM e ".json".

  **Arquivo_Json**                  *texto, opcional*                      O JSON efetivamente gerado.

  **Hash_Arquivo**                  *código (64), opcional*                Hash do arquivo gerado.

  **Data_Hora_Geracao**             *data/hora, opcional*                  ---

  **Canal_Envio**                   *enumeração {manual,                   Hoje só manual. A API entra depois sem mudar o
                                    api_integra_contador}, opcional*       dicionário.

  **Referencia_Canal**              *texto, opcional*                      Protocolo ou identificador do canal, quando
                                                                           houver.

  **Data_Hora_Encerramento**        *data/hora, opcional*                  ---

  **ID_Declaracao_Dctfweb**         *referência (Mov_Dctfweb_Declaracao,   A declaração que consumiu a apuração,
                                    opcional)*                             preenchida quando o XML de saída é importado.
  --------------------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Evento_Especial

Nova. Um evento especial da apuração (extinção, fusão, cisão ou
incorporação), até cinco por apuração, em ordem cronológica e sem
repetir o dia.

*Vigência: não.*

  --------------------- -------------------------------------- ----------------------------------------------
  **Campo**             **Tipo lógico**                        **Descrição / regra**

  **ID_Evento_Mit**     *identificador*                        ---

  **ID_Apuracao_Mit**   *referência (Mov_Mit_Apuracao)*        ---

  **Numero_Evento**     *número*                               IdEvento: sequencial de 1 a 5.

  **Dia_Evento**        *número*                               DiaEvento.

  **Tipo_Evento**       *enumeração {extincao, fusao,          TipoEvento, valores 1 a 6.
                        cisao_total, cisao_parcial,
                        incorporacao_incorporada,
                        incorporacao_incorporadora}*
  --------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Debito

Nova. Um débito da apuração, por grupo de tributo. Os débitos de depois
de um evento especial (ListaDebitosAposEvento) são marcados no campo
próprio.

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Debito_Mit**               *identificador*                        ---

  **ID_Apuracao_Mit**             *referência (Mov_Mit_Apuracao)*        ---

  **Numero_Debito**               *número*                               IdDebito: sequencial de 1 até a quantidade de
                                                                         débitos da apuração.

  **ID_Evento_Mit**               *referência (Mov_Mit_Evento_Especial,  IdEventoDebito: o evento até cuja data os
                                  opcional)*                             fatos geradores foram considerados.

  **Apos_Evento**                 *booleano*                             Verdadeiro para os débitos de
                                                                         ListaDebitosAposEvento.

  **Grupo_Tributo**               *enumeração {irpj, csll, irrf, ipi,    O objeto do JSON. A ordem de apresentação no
                                  iof, pis_pasep, cofins,                arquivo segue a desta lista.
                                  contribuicoes_diversas, cpss,
                                  ret_pagamento_unificado}*

  **ID_Codigo_Receita**           *referência (Cad_Codigo_Receita)*      CodigoDebito (6 dígitos). O código tem de ser
                                                                         vigente na data do fato e pertencer ao grupo.

  **Numero_Periodo**              *número, opcional*                     PaDebito: dia (1 a 31, diária), decêndio (1 a
                                                                         3) ou quinzena (1 ou 2).

  **Ano_Postergado**              *número, opcional*                     AnoPostergado, obrigatório no IRPJ e na CSLL
                                                                         quando o código termina em 10.

  **Trimestre_Postergado**        *número, opcional*                     TrimPostergado, quando há ano postergado e a
                                                                         periodicidade é trimestral.

  **Ano_Debito**                  *número, opcional*                     AnoDebito: ano do ajuste anual do IRPJ e da
                                                                         CSLL declarado junto com o do ano anterior
                                                                         (apurações de janeiro a março, lucro real
                                                                         anual).

  **Cnpj_Estabelecimento**        *código (6), opcional*                 Seis últimos dígitos do CNPJ do
                                                                         estabelecimento. Obrigatório no IPI e nos
                                                                         códigos da CIDE.

  **Cnpj_Incorporacao**           *código (14), opcional*                Seis últimos dígitos do CNPJ da incorporação,
                                                                         ou o CNPJ completo da SCP, no RET/pagamento
                                                                         unificado.

  **Cnpj_Scp**                    *código (14), opcional*                CNPJ da SCP, nos códigos de SCP do IRPJ, CSLL,
                                                                         PIS/Pasep e Cofins posteriores a 2024.

  **Codigo_Municipio_Ouro**       *código (7), opcional*                 Município de origem do ouro, obrigatório no
                                                                         código 402802 do IOF.

  **Valor_Debito**                *número*                               ValorDebito, com até 2 casas decimais.

  **Origem_Tipo**                 *enumeração {apuracao_irpj_csll,       Referência genérica do fato que gerou o
                                  apuracao_tributo,                      débito.
                                  apuracao_imobiliaria,
                                  lancamento_manual}*

  **ID_Origem**                   *referência genérica*                  Conforme Origem_Tipo:
                                                                         Mov_Apuracao_Irpj_Csll_Item,
                                                                         Mov_Apuracao_Tributo_Item ou
                                                                         Mov_Apuracao_Imobiliaria. Vazio no lançamento
                                                                         manual.

  **Justificativa**               *texto, opcional*                      Obrigatória no lançamento manual.

  **Data_Vencimento_Calculada**   *data*                                 Previsão pela regra de Cad_Regra_Vencimento e
                                                                         pelo calendário.
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Suspensao

Nova. Uma suspensão de exigibilidade informada na apuração. O número do
processo, a data da decisão, a vara e o município da vara saem dos dados
do processo no Jurídico (Cad_Processo, Mov_Processo_Suspensao e
Mov_Processo_Juizo); aqui ficam só as classificações próprias do MIT. A
suspensão só existe em apuração com movimento e sem evento especial.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Suspensao_Mit**        *identificador*                        ---

  **ID_Apuracao_Mit**         *referência (Mov_Mit_Apuracao)*        ---

  **ID_Processo_Suspensao**   *referência (Mov_Processo_Suspensao)*  A decisão no Jurídico (Fase 8, seção 5).

  **Tipo_Suspensao**          *enumeração {administrativa,           TipoSuspensao, valores 1 e 2.
                              judicial}*

  **ID_Motivo_Suspensao**     *referência (Cad_Classe_Sistema,       MotivoSuspensao: só os 10 valores do leiaute
                              domínio = motivo_suspensao, opcional)* do MIT (1, 2, 4, 5, 8, 9, 10, 11, 12 e 13).
                                                                     Obrigatório na suspensão judicial.

  **Com_Deposito**            *booleano, opcional*                   ComDeposito. Obrigatório na suspensão judicial
                                                                     cujo motivo não é o depósito do montante
                                                                     integral (motivo 2).

  **Processo_Terceiro**       *booleano, opcional*                   ProcessoTerceiro: falso quando o contribuinte
                                                                     é o autor. Obrigatório na suspensão judicial.
  --------------------------- -------------------------------------- ----------------------------------------------

Mov_Mit_Suspensao_Debito

Nova. O débito objeto de uma suspensão, com o valor suspenso.

*Vigência: não.*

  ------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                 **Tipo lógico**                        **Descrição / regra**

  **ID_Suspensao_Debito**   *identificador*                        ---

  **ID_Suspensao_Mit**      *referência (Mov_Mit_Suspensao)*       ---

  **ID_Debito_Mit**         *referência (Mov_Mit_Debito)*          IdDebitoSuspenso.

  **Valor_Suspenso**        *número*                               ValorSuspenso. Não pode passar do valor do
                                                                   débito.
  ------------------------- -------------------------------------- ----------------------------------------------

6\. Contabilidade & Fiscal --- Revisão 19: a DCTFWeb

O XML de saída da DCTFWeb (esquema de 08/08/2025; o da Reclamatória
Trabalhista é um esquema à parte, de 29/03/2023) é a declaração como a
Receita a recebeu: identificação, dados iniciais, o conjunto de créditos
tributários apurados por código de receita e, para cada um, o que foi
vinculado (exclusão, suspensão, dedução de salário-família e
salário-maternidade, retenção da Lei 9.711, retenção antecipada,
compensação e parcelamento), as quotas e os DARFs. A importação valida o
XML contra o esquema, guarda o arquivo e abre as linhas abaixo.

A categoria da declaração cobre as sete do manual. Para a Reclamatória
Trabalhista, o processo (tipo, número, CCP, decisão, vara e município)
sai de Mov_Rh_Processo_Trabalhista e de Mov_Processo_Juizo. A categoria
Aferição (Sero) é importada, mas o ERP não gera nada dela (seção 12).

Mov_Dctfweb_Declaracao

Nova. Uma declaração DCTFWeb transmitida, como devolvida no XML de
saída. Retificar ou excluir gera nova linha, ligada à anterior.

*Vigência: não.*

  ----------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                     **Tipo lógico**                        **Descrição / regra**

  **ID_Declaracao_Dctfweb**     *identificador*                        ---

  **ID_Empresa**                *referência (Cad_Empresa)*             A matriz (inscContrib).

  **Periodo_Apuracao**          *competência, opcional*                perApuracao nas categorias mensais: no XSD é
                                                                       texto de até 8 posições (PAString8Type); a
                                                                       importação converte para competência. O
                                                                       formato exato depende do primeiro XML real
                                                                       (seção 13).

  **Ano_Referencia**            *número, opcional*                     perApuracao na categoria 13º salário, cujo
                                                                       período é o ano (AAAA, que cabe nas 8
                                                                       posições). Exatamente um entre
                                                                       Periodo_Apuracao e Ano_Referencia é
                                                                       preenchido.

  **ID_Categoria**              *referência (Cad_Classe_Sistema,       categoriaDCTF.
                                domínio = categoria_dctfweb)*

  **Tipo**                      *enumeração {original, retificadora,   Derivado na importação: original quando não há
                                exclusao}*                             recibo anterior e o indicador vem vazio
                                                                       (informação do usuário sobre os XMLs reais);
                                                                       retificadora ou exclusão pelo indicador. A
                                                                       exclusão não se aplica às categorias Geral e
                                                                       13º salário.

  **Indicador_Retificacao**     *número, opcional*                     indRetificacao como veio (valores 1 a 3). No
                                                                       XSD o elemento é obrigatório e só aceita 1, 2
                                                                       ou 3; a importação aceita também vazio e trata
                                                                       como original. Quais valores são retificadora
                                                                       e exclusão fica a confirmar com o primeiro XML
                                                                       de retificação (seção 13).

  **Sem_Movimento**             *booleano*                             indZerada.

  **Numero_Recibo**             *código (19)*                          numeroRecibo.

  **Numero_Recibo_Anterior**    *código (19), opcional*                O recibo da declaração retificada ou excluída
                                                                       (numRecibo).

  **ID_Declaracao_Anterior**    *referência (Mov_Dctfweb_Declaracao,   A declaração que esta retifica ou exclui.
                                autorreferência, opcional)*

  **Data_Hora_Transmissao**     *data/hora*                            dataHoraTransmissao.

  **Indicador_Decadencia**      *booleano, opcional*                   indicadorDecadencia.

  **ID_Certificado**            *referência (Cad_Certificado_Digital,  O certificado que assinou a transmissão
                                opcional)*                             (numeroSerieCertificado e
                                                                       entidadeEmissoraCertificado).

  **ID_Procuracao**             *referência (Cad_Procuracao,           A procuração eletrônica, quando quem
                                opcional)*                             transmitiu foi um procurador.

  **ID_Processo_Trabalhista**   *referência                            Só na Reclamatória Trabalhista.
                                (Mov_Rh_Processo_Trabalhista,
                                opcional)*

  **Data_Prazo_Entrega**        *data*                                 Previsão pela regra de entrega e pelo
                                                                       calendário.

  **Status**                    *enumeração {importada, conciliada,    substituida: uma retificadora a substituiu.
                                com_divergencia, substituida,          excluida: uma exclusão a anulou.
                                excluida}*

  **Canal_Retorno**             *enumeração {manual,                   Hoje só manual.
                                api_integra_contador}*

  **Referencia_Canal**          *texto, opcional*                      Protocolo ou identificador do canal, quando
                                                                       houver.

  **Versao_Esquema**            *código (20)*                          O esquema com que o XML foi validado (por
                                                                       exemplo 20250808).

  **Xml_Retorno**               *texto*                                O XML de saída como importado.

  **Hash_Xml**                  *código (64)*                          ---

  **Data_Hora_Importacao**      *data/hora*                            ---

  **Situacao_Conciliacao**      *enumeração {nao_conferido, conferido, Resultado da conciliação (seção 9).
                                divergente}*

  **Data_Hora_Conciliacao**     *data/hora, opcional*                  ---
  ----------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Origem

Nova. Os retornos e apurações que alimentaram a declaração, por origem
(eSocial, Reinf CP, Reinf RET, MIT e Sero), para a conciliação.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Origem_Dctfweb**       *identificador*                        ---

  **ID_Declaracao_Dctfweb**   *referência (Mov_Dctfweb_Declaracao)*  ---

  **Origem_Declaracao**       *enumeração {esocial, reinf_cp,        A origem do débito ou crédito (seção 8.2 do
                              reinf_ret, mit, sero}*                 manual).

  **Origem_Tipo**             *enumeração {esocial_retorno,          Referência genérica do que alimentou a
                              reinf_retorno, mit_apuracao}*          declaração. O Sero não tem origem no ERP.

  **ID_Origem**               *referência genérica*                  Conforme Origem_Tipo: Mov_Esocial_Retorno,
                                                                     Mov_Reinf_Retorno (R-9011 ou R-9015) ou
                                                                     Mov_Mit_Apuracao.
  --------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Debito

Nova. Um crédito tributário apurado da declaração (A050), por código de
receita e período, com o saldo a pagar e o vencimento.

*Vigência: não.*

  --------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                         **Tipo lógico**                        **Descrição / regra**

  **ID_Debito_Dctfweb**             *identificador*                        ---

  **ID_Declaracao_Dctfweb**         *referência (Mov_Dctfweb_Declaracao)*  ---

  **Origem_Declaracao**             *enumeração {esocial, reinf_cp,        De onde o débito veio.
                                    reinf_ret, mit, sero}*

  **ID_Codigo_Receita**             *referência (Cad_Codigo_Receita)*      codReceita.

  **Codigo_Grupo**                  *código (2), opcional*                 ctCodGrupo; a descrição vem de
                                                                           ctDescricaoTributo e ctDescGrupo, guardadas no
                                                                           XML.

  **Periodo_Apuracao**              *competência, opcional*                paDebito: texto de exatamente 8 posições no
                                                                           XSD; convertido na importação.

  **Ano_Referencia**                *número, opcional*                     O período do débito da categoria 13º salário,
                                                                           que é o ano.

  **Periodicidade**                 *enumeração {diaria, semanal,          Periodicidade do código.
                                    decendial, quinzenal, mensal,
                                    trimestral, anual}*

  **Numero_Periodo**                *número, opcional*                     Dia, decêndio, quinzena ou semana, quando a
                                                                           periodicidade pede.

  **ID_Filial**                     *referência (Cad_Filial, opcional)*    O estabelecimento do débito (ctCnpjDebito).
                                                                           Vazio quando o débito é da matriz ou de outro
                                                                           CNPJ.

  **Numero_Inscricao_Debito**       *código (14), opcional*                ctCnpj ou ctCnpjDebito, como veio.

  **Codigo_Municipio_Debito**       *código (4), opcional*                 codMunicipioDebito como veio: 4 dígitos no XSD
                                                                           (CodMunicipioType), o mesmo tipo do município
                                                                           do endereço do contribuinte (cadMunicipio, que
                                                                           vem com a sigla da UF em cadUf).

  **ID_Municipio_Debito**           *referência (Cad_Municipio, opcional)* O município resolvido a partir do código de 4
                                                                           dígitos. A tabela de que o código vem
                                                                           (Codigo_Siafi de Cad_Municipio, ou o miolo de
                                                                           4 dígitos do Codigo_IBGE, que são os dígitos 3
                                                                           a 6) é calibrada na primeira importação (seção
                                                                           13). Sem resolução, vira pendência e o código
                                                                           bruto é preservado.

  **Cno_Obra**                      *código (até 13), opcional*            cnoObra (CnoType, até 13 posições).

  **Numero_Processo_Trabalhista**   *código (30), opcional*                nrProcTrab, na Reclamatória Trabalhista.

  **Valor_Apurado**                 *número*                               ctValor.

  **Valor_Creditos_Vinculados**     *número*                               vlTotalCred.

  **Saldo_A_Pagar**                 *número*                               saldoaPagar.

  **ID_Regra_Vencimento**           *referência (Cad_Regra_Vencimento,     A regra que calculou a previsão.
                                    opcional)*

  **Data_Vencimento_Calculada**     *data*                                 Previsão pela regra e pelo calendário.

  **Data_Vencimento_Oficial**       *data, opcional*                       dtVenc do PerfilDarf. Prevalece sobre a
                                                                           previsão.

  **Valor_Esperado_Origem**         *número, opcional*                     Soma da origem (S-5011, S-5012, S-5501,
                                                                           R-9011, R-9015 ou MIT) para o mesmo código e
                                                                           período.

  **Situacao_Conciliacao**          *enumeração {nao_conferido, conferido, Valor_Apurado contra Valor_Esperado_Origem e
                                    divergente}*                           vencimento oficial contra o calculado.
  --------------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Debito_Quota

Nova. Uma quota do débito (IRPJ e CSLL trimestrais pagos em até três
quotas).

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Quota**                    *identificador*                        ---

  **ID_Debito_Dctfweb**           *referência (Mov_Dctfweb_Debito)*      ---

  **Numero_Quota**                *número*                               sqQuota.

  **Valor_Quota**                 *número*                               vlQuota.

  **Data_Vencimento_Calculada**   *data*                                 Previsão pela regra (quotas nos meses
                                                                         seguintes ao trimestre).
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Vinculacao

Nova. Um valor vinculado a um débito: o que reduz ou suspende o saldo a
pagar. As nove formas do XML (blocos A100 a A400, com os dados dos
blocos A010 a A040) ficam numa só entidade, com o tipo no campo.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Vinculacao_Dctfweb**   *identificador*                        ---

  **ID_Debito_Dctfweb**       *referência (Mov_Dctfweb_Debito)*      ---

  **Tipo_Vinculacao**         *enumeração {exclusao, suspensao,      Qual bloco do XML a linha representa.
                              deposito_judicial,
                              deducao_salario_familia,
                              deducao_salario_maternidade,
                              retencao_lei_9711,
                              retencao_antecipada, compensacao,
                              parcelamento}*

  **Valor**                   *número*                               vlExcluido, vlSuspenso, vlDeposito,
                                                                     vlCompensado, vlParcVinculado ou o valor da
                                                                     dedução ou retenção.

  **ID_Processo_Suspensao**   *referência (Mov_Processo_Suspensao,   A decisão de suspensão, no Jurídico. A DCTFWeb
                              opcional)*                             exige número do processo, motivo, autor da
                                                                     ação e vara.

  **Tipo_Suspensao**          *enumeração {administrativa,           tpSusp, valores 1 e 2.
                              judicial}, opcional*

  **ID_Motivo_Suspensao**     *referência (Cad_Classe_Sistema,       motivoSusp: no XML da DCTFWeb tem 13 valores
                              domínio = motivo_suspensao, opcional)* (1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14 e
                                                                     15).

  **Autor_Acao**              *enumeração {valor_1, valor_2},        autorAcao, valores 1 e 2: quem é o autor da
                              opcional*                              ação. A correspondência com contribuinte e
                                                                     terceiro depende do primeiro XML real.

  **Indicador_Deposito**      *booleano, opcional*                   indDeposito.

  **ID_Deposito_Movimento**   *referência                            O depósito judicial vinculado (idDeposito e
                              (Mov_Processo_Deposito_Movimento,      seqDeposito).
                              opcional)*

  **Numero_Processo**         *código (até 17), opcional*            numProc (NumProcesso17Type), quando não houver
                                                                     processo no Jurídico.

  **Numero_Documento**        *código (até 24), opcional*            numDoc: o PER/DCOMP da compensação.

  **ID_Perdcomp**             *referência (Mov_Perdcomp, opcional)*  O PER/DCOMP registrado no ERP que originou a
                                                                     compensação.

  **Numero_Parcelamento**     *código (até 17), opcional*            numProc do parcelamento.
  --------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Darf

Nova. Um DARF emitido a partir da declaração (A500). O número é lido do
XML ou informado pelo usuário depois da emissão no e-CAC, pelo mesmo
caminho do Numero_Guia da apuração imobiliária. Um DARF cobre um código
de receita, com multa e juros em códigos próprios.

*Vigência: não.*

  ----------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                     **Tipo lógico**                        **Descrição / regra**

  **ID_Darf_Dctfweb**           *identificador*                        ---

  **ID_Declaracao_Dctfweb**     *referência (Mov_Dctfweb_Declaracao)*  ---

  **Numero_Darf**               *código (até 17)*                      numDarf: texto de até 17 posições no XSD
                                                                       (NumProcesso17Type). A estrutura interna do
                                                                       número não é publicada nos manuais lidos; o
                                                                       ERP não a interpreta.

  **Periodo_Apuracao**          *competência, opcional*                paDarf: texto de até 8 posições no XSD;
                                                                       convertido na importação.

  **Ano_Referencia**            *número, opcional*                     paDarf do DARF da categoria 13º salário, em
                                                                       que o período é o ano.

  **ID_Codigo_Receita**         *referência (Cad_Codigo_Receita)*      codReceita.

  **Referencia**                *texto (até 17), opcional*             referencia do DARF (também NumProcesso17Type).

  **Data_Vencimento**           *data*                                 dtVenc do DARF.

  **Data_Validade**             *data, opcional*                       dtValidDarf.

  **Valor_Principal**           *número*                               vlPrincipal.

  **ID_Codigo_Receita_Multa**   *referência (Cad_Codigo_Receita,       codReceMulta.
                                opcional)*

  **Valor_Multa**               *número, opcional*                     vlMulta.

  **ID_Codigo_Receita_Juros**   *referência (Cad_Codigo_Receita,       codReceJuros.
                                opcional)*

  **Valor_Juros**               *número, opcional*                     vlJuros.

  **Valor_Total**               *número*                               vlTotal: principal, multa e juros.

  **Data_Recolhimento**         *data, opcional*                       dtRecol: a data de recolhimento que a Receita
                                                                       conhece. Conferida com a baixa do título.

  **Situacao**                  *enumeração {emitido, substituido,     substituido: o SISTAD trocou o número do DARF
                                cancelado}*                            (seção 8.1). O pagamento é derivado da baixa
                                                                       do título.

  **ID_Darf_Substituido**       *referência (Mov_Dctfweb_Darf,         O DARF original que este substituiu.
                                autorreferência, opcional)*
  ----------------------------- -------------------------------------- ----------------------------------------------

Mov_Dctfweb_Darf_Item

Nova. O perfil de um DARF (A510): quais débitos, em que valor, entram
nele.

*Vigência: não.*

  ----------------------- -------------------------------------- ----------------------------------------------
  **Campo**               **Tipo lógico**                        **Descrição / regra**

  **ID_Darf_Item**        *identificador*                        ---

  **ID_Darf_Dctfweb**     *referência (Mov_Dctfweb_Darf)*        ---

  **ID_Debito_Dctfweb**   *referência (Mov_Dctfweb_Debito)*      ---

  **Valor_Principal**     *número*                               vlPrincipal.

  **Valor_Multa**         *número, opcional*                     vlMulta.

  **Valor_Juros**         *número, opcional*                     vlJuros.

  **Valor_Total**         *número*                               vlTotal.

  **Valor_Utilizado**     *número, opcional*                     vlUtilizado.

  **Data_Vencimento**     *data*                                 dtVenc do item: a base da conferência com a
                                                                 previsão.

  **ID_Titulo**           *referência (Mov_Titulo, opcional)*    O título que este item quita: o do S-5011 ou
                                                                 do S-5012, ou o criado a partir do DARF (seção
                                                                 7.3).
  ----------------------- -------------------------------------- ----------------------------------------------

7\. Provisão da Folha e Título a Pagar

Decisão de 01/10/2026 (fecha a P-15): a folha lança INSS e IRRF só como
provisão contábil, sem título; o título nasce quando chega o movimento
do S-5011 e do S-5012, e o lançamento contábil baixa a provisão contra o
contas a pagar. É o mesmo mecanismo que Alberto definiu para a comissão
e o royalty (Contas a Pagar/Receber, seção 7): a estimativa fica na
contabilidade como provisão e, no fato que a confirma, reverte contra as
obrigações a pagar, e só então entra no financeiro.

7.1. No fechamento da folha

A liquidação de Mov_Rh_Folha_Apuracao continua gerando um título por
natureza para o líquido do colaborador, o FGTS, a pensão alimentícia, o
consignado e as demais, mas deixa de gerar para inss e irrf_retido. O
lançamento contábil da folha (Mov_Lote_Lancamento, Origem_Tipo =
folha_pagamento) segue igual, com uma diferença: nas pernas de INSS e
IRRF retido, o crédito vai para a conta de provisão de encargos a
recolher, e não para o contas a pagar. A conta é resolvida pelo Motor de
Regras, com o critério novo natureza_titulo_folha. Os valores inss e
irrf_retido continuam no domínio de Natureza_Titulo_Folha só para os
dados migrados.

7.2. Na chegada do S-5011 e do S-5012

Para cada linha de Mov_Esocial_Retorno_Cr de nível contribuinte e com
valor maior que zero, nascem juntos dois registros, como na reversão da
comissão: (1) um Mov_Titulo, com Tipo = pagar, Origem_Tipo =
esocial_retorno_cr, ID_Origem = a linha, participante a Receita Federal,
filial a matriz, Valor_Titulo = Valor_Cr e vencimento calculado pela
regra e pelo calendário; (2) um Mov_Lote_Lancamento com Origem_Tipo =
reversao_provisao_encargos_folha, que debita a provisão da competência e
credita o contas a pagar. O título nasce com o valor oficial do eSocial.
A diferença entre esse valor e a provisão que a folha lançou vira
pendência para o contador e fica numa conta de diferença (P-31); nunca é
absorvida em silêncio. O mesmo vale para o S-5012, que traz o IRRF
mensal e o diário.

7.3. Na DCTFWeb

Cada item do DARF (Mov_Dctfweb_Darf_Item) aponta para o título que ele
quita: o título criado no S-5011 ou no S-5012, para os débitos de origem
eSocial, o título da consolidação de retenções (seção 7.7), para os
débitos de retenção da Reinf, ou um título criado a partir do próprio
DARF (Origem_Tipo = dctfweb_darf, ID_Origem = o DARF), para os débitos
que não têm título anterior, como os do MIT e a Reinf própria
(confirmado em 01/10/2026, P-36). As vinculações da declaração (dedução
de salário-família e de salário-maternidade, retenção da Lei 9.711,
compensação, suspensão, exclusão) reduzem o saldo a pagar sem passar
pelo caixa: viram uma baixa do título sem movimento de caixa
(Mov_Titulo_Baixa, Origem_Tipo = vinculacao_dctfweb), e o Valor_Titulo
não é recalculado. A contabilização dessa baixa depende do contador
(P-32). O vencimento do título, calculado pela regra, é ajustado para o
vencimento oficial (dtVenc) quando a declaração é importada; a diferença
vira pendência (seção 9).

7.4. No pagamento

A Tesouraria paga o DARF pelo valor total. A baixa de cada título ligado
ao DARF registra o principal em Valor_Baixado e a multa e os juros em
Valor_Juros_Multa. A data de recolhimento do XML (A500) é conferida com
a data da baixa. Se um DARF pago precisar de ajuste, o SISTAD gera um
novo número no mesmo valor e a cadeia dos DARFs é mantida (seção 8).

7.5. O que não muda

FGTS Digital, pensão alimentícia, consignado e líquido do colaborador
continuam gerando título na liquidação da folha. O FGTS Digital não
passa pela DCTFWeb e agora tem o vencimento calculado pela regra e pelo
calendário. O IRRF e a contribuição previdenciária retidos de
fornecedores continuam por Mov_Titulo_Retencao (Bloco 4) e entram na
DCTFWeb pela Reinf.

7.6. Quando o S-5011 ou o S-5012 é retificado

Decisão de 01/10/2026 (fecha a P-33): o ERP reverte o lançamento
anterior, identificado como reversão de dados contabilizados, e lança o
valor correto integral, para manter a rastreabilidade com as guias. Não
há lançamento de diferença. A retificação acontece quando a folha é
reaberta e fechada de novo, e o eSocial devolve um novo totalizador para
a mesma chave (empresa, tipo de evento, indicador de apuração e
período). Para cada linha de código de receita do totalizador
substituído, na ordem:

1.  Estorno: um Mov_Lote_Lancamento com Origem_Tipo =
    estorno_reversao_provisao_encargos_folha, ID_Origem na linha
    substituída e ID_Lote_Estornado no lote da reversão original,
    descrição "Reversão de dados contabilizados". Ele desfaz a reversão:
    a provisão volta e o contas a pagar sai.
2.  Título anterior: cancelado (Status = cancelado), com
    ID_Titulo_Substituto apontando para o novo título, desde que não
    tenha baixa. Se tiver baixa, vale o tratamento do título já pago,
    logo abaixo.
3.  Valor correto integral: novo Mov_Titulo com o valor do totalizador
    novo, e novo lote de reversão da provisão pelo valor integral. A
    diferença para a provisão da folha continua sendo calculada como na
    seção 9, sobre o valor integral.
4.  Cadeia: o totalizador antigo passa a substituido, o novo é vigente e
    aponta para ele (ID_Retorno_Anterior).

A rastreabilidade com as guias fica assim: cada DARF liga-se aos títulos
pelos itens (seção 7.3); o título cancelado aponta para o seu
substituto; a declaração retificadora
(Mov_Dctfweb_Declaracao.ID_Declaracao_Anterior) e o DARF substituído
(Mov_Dctfweb_Darf.ID_Darf_Substituido) completam a cadeia. Do lançamento
contábil até a guia, nada é sobrescrito.

Título já pago (decisão de 01/10/2026, fecha a P-35): se o título
anterior tem baixa, o tratamento é por diferença, porque a retificadora
da DCTFWeb gera uma guia da diferença para pagamento. O ERP não estorna
nem cancela o título pago. Compara o valor novo com o Valor_Titulo
anterior: se o valor novo é maior, nasce um título complementar só pela
diferença (Origem_Tipo = esocial_retorno_cr, ID_Titulo_Complementado
apontando para o título pago), com o lançamento da reversão da provisão
pela diferença, e a guia da diferença se liga a ele pelos itens do DARF;
se é igual, nada nasce, e só a cadeia dos totalizadores é atualizada; se
é menor, o excesso pago é registrado como pagamento a maior e só pode
ser recuperado por PER/DCOMP, nunca usado diretamente (P-37, seção 8.2).
O pagamento anterior aparece no XML da retificadora como valor utilizado
no perfil do DARF (vlUtilizado), o que se confere no primeiro XML real.

Resumo da regra: título sem baixa, estorno e valor correto integral
(P-33); título com baixa e valor novo maior, título complementar pela
diferença (P-35); título com baixa e valor novo menor, pagamento a maior
recuperável só por PER/DCOMP (P-37). A coluna Tratamento_Retificacao de
cada linha registra qual caminho foi seguido.

7.7. Retenções acumuladas e guia única

Decisão de 01/10/2026 (fecha a P-34): as retenções acumulam, e a guia é
única. As retenções feitas pela Mlegate ao pagar fornecedores
(Mov_Titulo_Retencao, Tipo = retido_por_mlegate, com código de receita)
não geram título uma a uma. Elas ficam acumuladas por código de receita
e período, e quem consolida é o operador do sistema, que gera um título
único, e portanto uma só guia, por código e período. A consolidação é um
ato do operador, e não automática. As retenções que o cliente faz sobre
a Mlegate (retido_pelo_cliente) são crédito a compensar, e não entram. O
ISS retido, o IBS e a CBS também não, porque não vão em DARF federal.

O operador escolhe o grupo (código de receita, período e, quando o
código pede, o estabelecimento). O sistema lista as retenções do grupo
que ainda não foram consolidadas, e o operador confirma. A confirmação
gera o título (Origem_Tipo = consolidacao_retencoes, participante a
Receita Federal, vencimento pela regra e pelo calendário) e registra o
operador e a hora. Uma retenção entra em uma única consolidação ativa.
Desfazer a consolidação só é possível enquanto o título não tem baixa. A
obrigação de recolher já foi contabilizada na retenção (ID_Lote de
Mov_Titulo_Retencao), então a consolidação não gera lançamento novo; é
premissa a confirmar com o contador (P-31). A retenção do tipo
retido_por_mlegate que continua sem consolidação depois do dia de corte
aparece na lista de pendências.

Mov_Retencao_Consolidacao

Nova. A consolidação, feita pelo operador, das retenções de um código de
receita e de um período, que dá origem a um título e a uma guia únicos.

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Consolidacao**             *identificador*                        ---

  **ID_Empresa**                  *referência (Cad_Empresa)*             A matriz.

  **ID_Codigo_Receita**           *referência (Cad_Codigo_Receita)*      O código de receita das retenções
                                                                         consolidadas.

  **Periodicidade**               *enumeração {diaria, semanal,          Periodicidade do código de receita (Tabela 01
                                  decendial, quinzenal, mensal}*         da Reinf).

  **Periodo_Apuracao**            *competência*                          O mês do período de apuração.

  **Numero_Periodo**              *número, opcional*                     O dia, a semana, o decêndio ou a quinzena,
                                                                         quando a periodicidade pede.

  **ID_Filial**                   *referência (Cad_Filial, opcional)*    O estabelecimento do débito, quando o código
                                                                         de receita o exige.

  **Valor_Total**                 *número*                               A soma dos itens.

  **Status**                      *enumeração {consolidada, desfeita}*   desfeita: o operador a desfez antes de haver
                                                                         baixa no título.

  **ID_Titulo**                   *referência (Mov_Titulo, opcional)*    O título único gerado (Origem_Tipo =
                                                                         consolidacao_retencoes, ID_Origem = esta
                                                                         consolidação). Vazio quando desfeita.

  **ID_Usuario_Operador**         *referência (Cad_Usuario)*             O operador que consolidou. A permissão segue o
                                                                         controle de acesso da Fase 0.

  **Data_Hora_Consolidacao**      *data/hora*                            ---

  **Data_Vencimento_Calculada**   *data*                                 Previsão pela regra de Cad_Regra_Vencimento e
                                                                         pelo calendário.

  **ID_Debito_Dctfweb**           *referência (Mov_Dctfweb_Debito,       O débito da declaração que corresponde a esta
                                  opcional)*                             consolidação, preenchido na importação do XML.

  **Situacao_Conciliacao**        *enumeração {nao_conferido, conferido, Valor_Total contra o Valor_Dctf do R-9015 (ou
                                  divergente}*                           do R-9011, na retenção previdenciária) do
                                                                         mesmo código e período, e contra o débito da
                                                                         DCTFWeb.

  **Observacao**                  *texto, opcional*                      ---
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Retencao_Consolidacao_Item

Nova. Uma retenção incluída numa consolidação.

*Vigência: não.*

  -------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                  **Tipo lógico**                        **Descrição / regra**

  **ID_Consolidacao_Item**   *identificador*                        ---

  **ID_Consolidacao**        *referência                            ---
                             (Mov_Retencao_Consolidacao)*

  **ID_Retencao**            *referência (Mov_Titulo_Retencao)*     A retenção consolidada.

  **Valor**                  *número*                               O valor retido no momento da consolidação.
  -------------------------- -------------------------------------- ----------------------------------------------

8\. Ajuste de DARF Pago e Compensação

8.1. O ajuste de DARF pago (SISTAD)

O SISTAD ajusta os dados de um DARF já pago (período de apuração, código
de receita, valores). Quando o ajuste é confirmado, o DARF pago é
cancelado e substituído por um novo, no mesmo valor, com outro número, e
o comprovante registra o documento anterior; o ajuste pode deixar saldo
a restituir ou saldo devedor por código. O ERP registra o pedido, o
resultado e a cadeia dos números sem perder o histórico: o DARF original
fica com Situacao = substituido, o novo nasce em Mov_Dctfweb_Darf com
ID_Darf_Substituido, e o título continua apontando para o original (o
DARF vigente é o último da cadeia).

Mov_Sistad_Ajuste

Nova. Um pedido de ajuste de DARF pago no SISTAD.

*Vigência: não.*

  -------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                  **Tipo lógico**                        **Descrição / regra**

  **ID_Ajuste_Sistad**       *identificador*                        ---

  **ID_Empresa**             *referência (Cad_Empresa)*             A matriz.

  **ID_Titulo_Baixa**        *referência (Mov_Titulo_Baixa)*        O pagamento do DARF que será ajustado.

  **ID_Darf_Original**       *referência (Mov_Dctfweb_Darf,         Vazio quando o DARF pago não veio da DCTFWeb.
                             opcional)*

  **Numero_Darf_Original**   *código (30)*                          O número que o ajuste substitui.

  **Numero_Darf_Novo**       *código (30), opcional*                O número do DARF que o SISTAD gerou,
                                                                    preenchido na confirmação.

  **ID_Darf_Novo**           *referência (Mov_Dctfweb_Darf,         O DARF novo no ERP.
                             opcional)*

  **Situacao**               *enumeração {solicitado, confirmado,   ---
                             rejeitado}*

  **Data_Pedido**            *data*                                 ---

  **Data_Confirmacao**       *data, opcional*                       ---

  **Numero_Comprovante**     *código (30), opcional*                O comprovante do ajuste, que cita o DARF
                                                                    anterior.

  **Observacao**             *texto, opcional*                      ---
  -------------------------- -------------------------------------- ----------------------------------------------

Mov_Sistad_Ajuste_Item

Nova. A composição de um ajuste, por código de receita: o valor antes e
depois e o que sobrou.

*Vigência: não.*

  ----------------------- -------------------------------------- ----------------------------------------------
  **Campo**               **Tipo lógico**                        **Descrição / regra**

  **ID_Ajuste_Item**      *identificador*                        ---

  **ID_Ajuste_Sistad**    *referência (Mov_Sistad_Ajuste)*       ---

  **ID_Codigo_Receita**   *referência (Cad_Codigo_Receita)*      ---

  **Periodo_Apuracao**    *competência, opcional*                ---

  **Valor_Anterior**      *número*                               ---

  **Valor_Novo**          *número*                               ---

  **Resultado**           *enumeração {sem_saldo,                O saldo por código que o ajuste deixou.
                          saldo_a_restituir, saldo_devedor}*

  **Valor_Saldo**         *número, opcional*                     ---
  ----------------------- -------------------------------------- ----------------------------------------------

8.2. O PER/DCOMP

O PER/DCOMP Web requer ou usa créditos de tributos federais. O ERP não
transmite nada; registra o que foi feito no e-CAC e liga o crédito ao
débito. Há cinco tipos de documento: declaração de compensação (quita
débitos, e não gera direito a receber o remanescente em conta), pedido
de restituição (devolução em conta nos casos gerais), pedido de
ressarcimento (IPI, PIS/Pasep e Cofins não cumulativos e Reintegra; é
obrigatório mesmo que o contribuinte depois queira compensar), pedido de
reembolso (salário-família e salário-maternidade) e pedido de
cancelamento. O cancelamento é irreversível, e os débitos compensados
voltam a ser cobrados; ele não é possível depois que a Receita analisou
o documento ou intimou o contribuinte.

Mov_Perdcomp

Nova. Um documento do PER/DCOMP Web da empresa. O acesso é pela matriz;
quando o crédito é de empresa incorporada, fundida ou cindida, quem o
usa é a sucessora.

*Vigência: não.*

  ------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                       **Tipo lógico**                        **Descrição / regra**

  **ID_Perdcomp**                 *identificador*                        ---

  **ID_Empresa**                  *referência (Cad_Empresa)*             A matriz que transmitiu.

  **ID_Empresa_Origem_Credito**   *referência (Cad_Empresa, opcional)*   A empresa sucedida que apurou o crédito,
                                                                         quando for outra.

  **Tipo_Documento**              *enumeração {declaracao_compensacao,   ---
                                  pedido_restituicao,
                                  pedido_ressarcimento,
                                  pedido_reembolso,
                                  pedido_cancelamento}*

  **Numero_Perdcomp**             *código (40), opcional*                Preenchido na transmissão.

  **ID_Credito_Fiscal**           *referência (Mov_Credito_Fiscal,       O crédito de origem.
                                  opcional)*

  **ID_Pagamento_Maior**          *referência (Mov_Pagamento_A_Maior,    O pagamento a maior que originou o documento.
                                  opcional)*                             Só um entre ID_Credito_Fiscal e
                                                                         ID_Pagamento_Maior é preenchido.

  **Valor_Credito**               *número*                               ---

  **ID_Perdcomp_Cancelado**       *referência (Mov_Perdcomp,             O documento que o pedido de cancelamento
                                  autorreferência, opcional)*            desfaz.

  **Situacao**                    *enumeração {rascunho, transmitido,    ---
                                  cancelado}*

  **Analisado_Pela_Receita**      *booleano*                             Verdadeiro bloqueia o cancelamento.

  **Intimado**                    *booleano*                             Verdadeiro bloqueia o cancelamento.

  **Data_Transmissao**            *data, opcional*                       ---

  **ID_Documento**                *referência (Cad_Documento, opcional)* A cópia do documento e do recibo, guardada no
                                                                         GED.
  ------------------------------- -------------------------------------- ----------------------------------------------

Mov_Perdcomp_Debito

Nova. O débito que uma declaração de compensação quita.

*Vigência: não.*

  --------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                   **Tipo lógico**                        **Descrição / regra**

  **ID_Perdcomp_Debito**      *identificador*                        ---

  **ID_Perdcomp**             *referência (Mov_Perdcomp)*            ---

  **ID_Vinculacao_Dctfweb**   *referência (Mov_Dctfweb_Vinculacao,   A vinculação na DCTFWeb, quando o débito está
                              opcional)*                             nela.

  **ID_Codigo_Receita**       *referência (Cad_Codigo_Receita)*      ---

  **Periodo_Apuracao**        *competência*                          ---

  **Valor_Compensado**        *número*                               ---
  --------------------------- -------------------------------------- ----------------------------------------------

Pagamento a maior (decisão de 01/10/2026, fecha a P-37): quando uma
retificação do S-5011 ou do S-5012 reduz o valor de um título que já foi
pago, o excesso não pode ser usado diretamente, nem abatido de um DARF
futuro. Ele é registrado como pagamento a maior e só se recupera por
PER/DCOMP: pedido de restituição ou declaração de compensação, conforme
o operador decidir ao transmitir. O ERP não aplica o excesso em nenhuma
baixa. O saldo do pagamento a maior é derivado dos PER/DCOMP que o
citam, e nunca armazenado.

Mov_Pagamento_A_Maior

Nova. O valor pago a mais que o devido, apurado numa retificação depois
do pagamento, à espera de recuperação por PER/DCOMP.

*Vigência: não.*

  ------------------------ -------------------------------------- ----------------------------------------------
  **Campo**                **Tipo lógico**                        **Descrição / regra**

  **ID_Pagamento_Maior**   *identificador*                        ---

  **ID_Empresa**           *referência (Cad_Empresa)*             A matriz, que é quem faz o PER/DCOMP.

  **ID_Codigo_Receita**    *referência (Cad_Codigo_Receita)*      ---

  **Periodo_Apuracao**     *competência, opcional*                Vazio na categoria 13º salário.

  **Ano_Referencia**       *número, opcional*                     Na categoria 13º salário.

  **Origem_Tipo**          *enumeração {esocial_retorno_cr,       Referência genérica do fato que reduziu o
                           retencao_consolidacao}*                valor.

  **ID_Origem**            *referência genérica*                  Mov_Esocial_Retorno_Cr (a linha do totalizador
                                                                  retificado) ou Mov_Retencao_Consolidacao.

  **ID_Titulo_Pago**       *referência (Mov_Titulo)*              O título que recebeu o pagamento.

  **ID_Darf_Dctfweb**      *referência (Mov_Dctfweb_Darf,         O DARF pago.
                           opcional)*

  **Valor_Excesso**        *número*                               O valor pago menos o valor novo do título.

  **Data_Identificacao**   *data*                                 Quando a retificação foi importada.

  **ID_Lote**              *referência (Mov_Lote_Lancamento,      O lançamento que reconhece o tributo a
                           opcional)*                             recuperar. A conta é definida com o contador
                                                                  (P-31).

  **Status**               *enumeração {identificado, cancelado}* cancelado: reconhecido por engano. O uso do
                                                                  excesso (saldo e documentos) é sempre derivado
                                                                  de Mov_Perdcomp.ID_Pagamento_Maior.

  **Observacao**           *texto, opcional*                      ---
  ------------------------ -------------------------------------- ----------------------------------------------

9\. Conciliação

Cada importação compara o que a Receita devolveu com o que o ERP tem. A
divergência nunca é corrigida sozinha: marca Situacao_Conciliacao =
divergente e vira pendência para o contador, e a correção passa pela
retificação do evento ou da declaração de origem (mesma regra do Bloco
4). As comparações:

-   Débito contra origem: para cada código de receita e período,
    Mov_Dctfweb_Debito.Valor_Apurado contra a soma de
    Mov_Esocial_Retorno_Cr (S-5011, S-5012, S-5501),
    Mov_Reinf_Retorno_Total_Previdenciario e
    Mov_Reinf_Retorno_Total_Retencao (Valor_Dctf do R-9011 e do R-9015),
    ou Mov_Mit_Debito, conforme a origem. O resultado vai para
    Valor_Esperado_Origem.
-   Origem contra a folha e a apuração: o S-5011 e o S-5012 contra o que
    a folha apurou, e o MIT contra as apurações de IRPJ, CSLL, PIS,
    Cofins, IPI e RET.
-   Vencimento: Data_Vencimento_Calculada contra
    Data_Vencimento_Oficial. A diferença de um dia que seja é pendência,
    porque indica regra de vencimento ou calendário errados.
-   Provisão da folha contra o retorno: na chegada do S-5011 e do
    S-5012, o ERP soma a provisão de INSS e de IRRF retido que as folhas
    contabilizadas da competência lançaram (todas as filiais, porque o
    totalizador é da matriz) e compara com o valor oficial. No S-5011 a
    comparação direta é com vrDescCP, o que foi descontado dos
    segurados; a parte patronal, o RAT e os terceiros só entram se a
    provisão da folha os cobrir (P-31). A diferença vai para a conta de
    diferença, o retorno fica divergente e a pendência traz as duas
    pontas. É o que permite ao contador pegar o erro de base ou de regra
    entre a folha do ERP e o cálculo do eSocial antes do vencimento.
-   Provisão sem reversão: o saldo da provisão de uma competência que
    continua aberto depois do dia de corte (parâmetro, provisório)
    indica S-5011 ou S-5012 que não chegou, evento de fechamento não
    enviado ou folha reprocessada sem reenvio. O saldo aberto aparece na
    lista de pendências e no balancete.
-   Pagamento a maior sem PER/DCOMP: o excesso identificado que nenhum
    Mov_Perdcomp cobre aparece na lista de pendências, com a idade, até
    o documento ser registrado.
-   Consolidação de retenções: Valor_Total contra o Valor_Dctf do R-9015
    (ou do R-9011) do mesmo código e período e contra o débito da
    DCTFWeb; a diferença marca a consolidação como divergente e abre
    pendência, e nada é ajustado em silêncio.
-   DARF: Valor_Total contra o título; Data_Recolhimento contra a data
    da baixa.
-   Declaração sem movimento: não pode haver débito nem apuração do MIT
    com valor para o mês.

10\. Ajustes em Entidades Existentes

  ---------------------------------- -------------------------------------------------------- ----------------------
  **Entidade**                       **O que muda**                                           **Onde**

  **Mov_Titulo**                     Origem_Tipo ganha esocial_retorno_cr (ID_Origem =        *Contas a
                                     Mov_Esocial_Retorno_Cr) dctfweb_darf (ID_Origem =        Pagar/Receber, revisão
                                     Mov_Dctfweb_Darf) e consolidacao_retencoes (ID_Origem =  13.*
                                     Mov_Retencao_Consolidacao). Campo novo
                                     ID_Titulo_Substituto (referência a Mov_Titulo,
                                     autorreferência, opcional): o título que substituiu este
                                     quando o S-5011 ou o S-5012 foi retificado. Campo novo
                                     ID_Titulo_Complementado (referência a Mov_Titulo,
                                     autorreferência, opcional): o título já pago que este
                                     complementa pela diferença. Natureza_Titulo_Folha: inss
                                     e irrf_retido deixam de ser gerados pela folha; os
                                     valores ficam no domínio só para dados migrados.

  **Mov_Titulo_Baixa**               Origem_Tipo ganha vinculacao_dctfweb: baixa sem          *Contas a
                                     movimento de caixa, nascida da vinculação na DCTFWeb     Pagar/Receber, revisão
                                     (dedução, compensação, suspensão, exclusão).             13.*

  **Mov_Rh_Folha_Apuracao e títulos  A liquidação deixa de gerar título de INSS e de IRRF     *Folha & RH, revisão
  da folha**                         retido e lança só a provisão (seção 7.1). O vencimento   18.*
                                     do título de FGTS passa a vir de Cad_Regra_Vencimento e
                                     do calendário; a política de folha continua valendo para
                                     o líquido.

  **Cad_Empresa_Perfil_Fiscal**      Campos novos ID_Qualificacao_Pj_Mit (referência a        *Contabilidade &
                                     Cad_Classe_Sistema, domínio qualificacao_pj_mit) e       Fiscal, revisão 19.*
                                     Criterio_Variacao_Monetaria (enumeração {caixa,
                                     competencia, caixa_oscilacao_cambial}).
                                     Forma_Apuracao_Irpj e Incidencia_Pis_Cofins já existem e
                                     alimentam o MIT. Campos confirmados em 01/10/2026,
                                     sempre com vigência: a tabela já guarda Vigencia_Inicio,
                                     Vigencia_Fim e Motivo_Vigencia, então uma mudança de
                                     qualificação ou de critério é uma linha nova, e a
                                     apuração do MIT copia o valor vigente na competência.

  **Mov_Credito_Fiscal_Aplicacao**   Campo novo ID_Perdcomp (referência a Mov_Perdcomp,       *Contabilidade &
                                     opcional): a compensação que consumiu o crédito.         Fiscal, revisão 19.*

  **Mov_Esocial_Evento**             Sem mudança: o retorno aponta para o evento enviado.     *Folha & RH.*

  **Cad_Classe_Sistema,              Conforme a seção 3.4.                                    *Fase 0.*
  Cad_Obrigacao_Acessoria e
  Cad_Tabela_Oficial**

  **Mov_Titulo_Retencao e            Sem mudança de estrutura: Codigo_Receita continua texto  *Contabilidade &
  Cad_Natureza_Rendimento_Codigo_Receita**de 6 posições, agora validado contra Cad_Codigo_Receita.Fiscal.*

  **Modelo entidade-relacional**     26 entidades novas e os campos acima nos diagramas.      *Regerado.*
  ---------------------------------- -------------------------------------------------------- ----------------------

11\. Regras de Validação e de Negócio

-   Matriz: declaração, MIT, DARF, SISTAD e PER/DCOMP são da matriz
    (raiz do CNPJ, 8 posições, aceitando o CNPJ alfanumérico). Nenhum
    fato de filial gera declaração própria.
-   Esquema: o XML de saída é validado contra o esquema da DCTFWeb de
    08/08/2025 (ou o da Reclamatória Trabalhista de 29/03/2023) antes de
    abrir as linhas; o JSON do MIT é validado contra o esquema oficial e
    as regras que o esquema não traz. O esquema JSON oficial tem um erro
    de grafia ("mininum" em VariacoesMonetarias), que faz o mínimo não
    ser validado; o ERP valida o mínimo por conta própria.
-   Regras condicionais do MIT, validadas pelo motor de regras: Irpj e
    Csll só existem para qualificação diferente de 11;
    RetPagamentoUnificado só para as qualificações 1, 7, 10 e 12; Cpss
    só para as qualificações que o leiaute lista; TributacaoLucro e
    RegimePisCofins obrigatórios nas combinações do leiaute;
    BalancoLucroReal obrigatório no lucro real anual, salvo as exceções
    de evento especial.
-   Vigência do perfil: a apuração do MIT usa o perfil fiscal vigente na
    competência e guarda uma cópia dos valores. Se a qualificação da
    pessoa jurídica mudou dentro do mês (duas linhas de perfil com
    qualificações diferentes cobrindo a competência), a apuração assume
    a qualificação 12, "mais de uma qualificação durante o mês", que o
    leiaute prevê. Mudança de tributação do lucro no meio do mês não é
    aceita: vira pendência.
-   Eventos especiais: no máximo cinco, em ordem cronológica, sem
    repetir o dia; IdEvento sequencial de 1 a 5. Com evento especial, os
    débitos se dividem entre ListaDebitos e ListaDebitosAposEvento e a
    apuração não aceita suspensão.
-   Débitos: ao menos um em apuração com movimento; IdDebito sequencial;
    PaDebito só em periodicidade diária, decendial ou quinzenal; ano e
    trimestre postergados exigidos no IRPJ e na CSLL de código terminado
    em 10; CnpjEstabelecimento no IPI e na CIDE; município do ouro no
    código 402802 do IOF. Os grupos seguem a ordem do leiaute.
-   Código de receita: tem de existir em Cad_Codigo_Receita, vigente na
    data do fato, e pertencer ao grupo do débito. Uma raiz extinta
    bloqueia o lançamento novo.
-   Suspensão: o valor suspenso não passa do valor do débito; o processo
    e o motivo vêm do Jurídico e têm de estar aceitos; o código de
    receita tem de permitir suspensão direta quando a suspensão é
    direta.
-   Prazo e vencimento: o prazo de entrega e o vencimento do DARF são
    regras diferentes. A data é sempre a de Cad_Regra_Vencimento
    ajustada pelo calendário; o vencimento oficial do XML prevalece e a
    diferença é pendência.
-   Declaração e retificação: a retificadora e a exclusão nascem como
    nova linha com ID_Declaracao_Anterior; a anterior passa a
    substituida ou excluida. O DARF que ela substituiu fica com Situacao
    = substituido.
-   Provisão e título: a folha não gera título de INSS nem de IRRF
    retido. O título nasce no S-5011 e no S-5012, um por linha de código
    de receita de nível contribuinte, com valor e vencimento copiados; o
    lançamento da reversão sai no mesmo ato. O título do DARF só nasce
    para débito sem título anterior. Valor_Titulo nunca é recalculado: a
    vinculação reduz o saldo por baixa sem caixa. Retificação do
    totalizador: estorno da reversão anterior, cancelamento do título
    (se não houver baixa) e lançamento do valor correto integral; se o
    título já tem baixa, só a diferença a maior gera título complementar
    (seção 7.6). Retenções: acumulam por código de receita e período, e
    o operador as consolida em um título único (seção 7.7); só o tipo
    retido_por_mlegate entra.
-   PER/DCOMP: o pedido de cancelamento só é aceito se o documento não
    foi analisado nem intimado; o ressarcimento de IPI, PIS/Pasep e
    Cofins não cumulativos e do Reintegra vem antes da compensação. O
    pagamento a maior não é usado diretamente em nenhuma baixa: só se
    recupera por PER/DCOMP.
-   Período fechado: a apuração do MIT encerrada não muda; a correção é
    retificação. Não há bloco de fechamento novo, porque o encerramento
    do MIT já trava a apuração.
-   Parâmetros legais: os prazos e os dias de vencimento da seção 3.3
    entram como parâmetros com vigência e ficam provisórios até o
    contador validar, pelo mecanismo do Bloco 3.

12\. Correções, Desvios e Limitações

-   Pendência do Bloco 4 resolvida: eu tinha deixado a geração do título
    a pagar dos totais R-9011 e R-9015 para depois de estudar o Manual
    da DCTFWeb. O estudo mostrou que o título nasce do DARF (A500), e
    não dos totais da Reinf, e que os totais servem à conciliação.
-   Desvio do que o dicionário indicava: a liquidação da folha gerava
    título de INSS e de IRRF retido (Contas a Pagar/Receber, revisão 8,
    a pedido de Alberto: "lança tudo no a pagar"); passa a lançar só a
    provisão, e o título nasce no S-5011 e no S-5012 (seção 7). O FGTS e
    as demais naturezas não mudam.
-   Posição confirmada em 01/10/2026: os quatro cadastros novos ficam na
    Fase 0, e não em Contabilidade & Fiscal (seção 3), pelo mesmo
    critério do ente federativo responsável.
-   Material oficial com defeito: o esquema JSON do MIT tem o erro de
    grafia citado na seção 11, e não traz as regras condicionais; a
    tabela de códigos de receita do manual é de janeiro/2025 e não tem
    as extensões criadas depois.
-   Limitação: a categoria Aferição (Sero) é importada, mas o ERP não
    gera nem concilia nada dela, porque o Sero é um sistema à parte. O
    mesmo vale para as categorias de empregador pessoa física (Geral PF
    e 13º salário PF), que não são modeladas, porque Cad_Empresa é
    pessoa jurídica (a mesma limitação do Bloco 4).
-   Limitação: o Integra Contador não é usado. As entidades registram o
    canal e uma referência do canal, mas nenhuma chamada de API é
    desenhada. As páginas de detalhe dos serviços não foram lidas.
-   Limitação: a DCTFWeb de espetáculo desportivo (diária, origem na
    Reinf) tem estrutura prevista (categoria e prazo de entrega), mas
    não foi testada com um XML real.

13\. Pontos em Aberto e Premissas, Salvo Objeção

-   Contas da provisão e da diferença (P-31): a conta de provisão de
    encargos a recolher, a conta de diferença entre a provisão e o valor
    oficial e as regras do Motor de Regras para INSS e IRRF precisam ser
    definidas com o contador.
-   Vinculações da DCTFWeb (P-32): como contabilizar a baixa sem caixa
    de salário-família, salário-maternidade, retenção da Lei 9.711,
    compensação e suspensão, e confirmar na primeira importação que o
    vrCR do S-5011 não inclui o vrCRSusp.
-   Retificação do S-5011 e do S-5012 (P-33 e P-35, decididas em
    01/10/2026): sem baixa no título, reverte o lançamento anterior,
    identificado como reversão de dados contabilizados, e lança o valor
    correto integral; com baixa, tratamento por diferença, com título
    complementar e guia da diferença (seção 7.6). Valor menor depois do
    pagamento: o excesso é recuperado só por PER/DCOMP (P-37, decidida
    em 01/10/2026; seções 7.6 e 8.2).
-   Retenções (P-34, decidida em 01/10/2026): acumulam, e o operador
    consolida em uma guia única por código de receita e período (seção
    7.7). Os débitos que não são retenção, o MIT e a Reinf própria
    (CPRB, comercialização rural, espetáculo desportivo), têm o título
    criado pelo DARF, um por DARF (P-36, confirmado em 01/10/2026).
-   Vencimentos: os valores iniciais da seção 3.3 são provisórios.
    Faltam as regras do IRRF por periodicidade (diária, decendial,
    quinzenal e semanal), do IOF e da CIDE, do PIS/Cofins das
    instituições financeiras e as exceções do IPI. O contador valida
    pela tela de dados legais.
-   Calendário: a premissa é que, para tributo federal, o dia não útil é
    sábado, domingo ou feriado bancário nacional do calendário do Banco
    Central. Feriado estadual e municipal só vale para Folha e
    Tesouraria.
-   Categorias da DCTFWeb: o XSD tem sete códigos (40, 41, 44, 45, 46,
    50 e 51), sem nomes, e o manual lista sete categorias. Recebi uma
    lista de nomes para os códigos que não bate com o manual: ela
    dispensa Geral PF e 13º salário PF e inclui "Mudança de Regime" e
    "Extinção/Fusão/Cisão/Incorporação", que não são categorias no
    manual (a situação especial vai no grupo A051, campo codEvento). Não
    a adotei; o domínio guarda os códigos e os nomes ficam a confirmar
    com o primeiro XML real ou com a fonte da lista.
-   Tipo de declaração: no XSD, indRetificacao é obrigatório e aceita 1,
    2 ou 3; o que é opcional é numRecibo (o recibo da declaração
    retificada), que fica ausente na original. Foi informado que, na
    original, indRetificacao vai em branco nos XMLs reais; um valor
    vazio não passaria no XSD, então a importação aceita vazio e trata
    como original. Como o manual tem três tipos (original, retificadora
    e exclusão) e o indicador traz três valores, a correspondência dos
    valores 1 a 3 com retificadora e exclusão só se fecha com um XML
    real de retificação e de exclusão.
-   Município de 4 dígitos (codMunicipioDebito, codMunicipio e
    cadMunicipio): o código IBGE tem 7 dígitos --- 2 da UF, 4
    sequenciais do município e 1 verificador --- e o XML traz 4 dígitos,
    no mesmo tipo do município do endereço do contribuinte. Duas
    leituras cabem: o miolo de 4 dígitos do IBGE (dígitos 3 a 6), que só
    identifica o município junto com a UF, ou o código SIAFI de 4
    dígitos, que a Receita usa nos cadastros e que é único no país.
    Cad_Municipio já guarda os dois (Codigo_IBGE e Codigo_Siafi). A
    primeira importação se calibra sozinha: o cadMunicipio e o cadUf do
    XML têm de bater com o município da matriz, e o código que casar
    (SIAFI ou miolo do IBGE) vira a regra, que fica registrada. Enquanto
    isso, o código bruto é guardado e o município resolvido é opcional.
-   Formatos no XML: o eSocial (7 posições, AAAA-MM) e a Reinf (AAAA-MM)
    têm período com formato fixado nos seus esquemas, e o ERP os lê
    assim. O XML de saída da DCTFWeb é outro esquema: perApuracao e
    paDarf são texto de até 8 posições, então AAAA-MM (7) cabe, mas
    paDebito tem exatamente 8 posições e não pode ser AAAA-MM;
    AAAA-MM-DD (10 posições) não cabe em nenhum. O paDebito aparece nas
    apurações de débito (ApuracaoDebito), nas suspensões (A020), nas
    compensações (A035), nos parcelamentos (A040) e nos créditos
    tributários apurados (A050); as datas do mesmo esquema (dtVenc,
    dtRecol, dtDecisao) são numéricas de 8 dígitos no formato AAAAMMDD,
    e a hipótese de trabalho é que o paDebito siga o mesmo formato, o
    que serviria à periodicidade diária. O formato real só se vê no
    primeiro XML. Até lá, a importação aceita AAAA-MM, AAAAMM, MM/AAAA e
    AAAAMMDD e preserva o texto bruto. numDarf é texto de até 17
    posições, sem estrutura publicada. codReceita é numérico de 6
    dígitos no XML, e a importação completa os zeros à esquerda.
-   13º salário (confirmado em 01/10/2026): o período da DCTFWeb do 13º
    é o ano, e não uma competência. No eSocial o S-5011 traz indApuracao
    = 2 e perApur no formato AAAA (XSD de 26/10/2026), e o S-5012 só tem
    apuração mensal. As entidades guardam o ano em Ano_Referencia,
    exclusivo com a competência, o mesmo padrão da folha; o prazo de
    entrega é o dia 20 de dezembro, pela regra de vencimento. Só o
    formato exato do texto no XML da DCTFWeb continua pendente (P-03).
-   Códigos de receita: a carga junta a tabela do manual do MIT, as
    quatro extensões de 2025 e a consulta pública da Receita. Qualquer
    extensão nova é linha nova, sem mudança de estrutura. O código 6518
    (IOF, seguro de vida) foi criado em 2025 e não está na tabela do
    manual; a extensão com que entra no MIT não é conhecida.
-   Perfil fiscal (confirmado em 01/10/2026, sempre com vigência): a
    qualificação da pessoa jurídica e o critério de variações monetárias
    ficam em Cad_Empresa_Perfil_Fiscal, que já tem vigência. A carga
    inicial dos dois valores é tarefa de implantação, a cargo do
    contador, pela tela de dados legais (premissa nossa, a confirmar).
    Sem perfil vigente com os dois campos, a apuração do MIT não é
    gerada.
-   Integra Contador (Serpro): adiado por Alberto. Quando for retomado,
    o desenho precisa das páginas de detalhe de encerrar apuração do
    MIT, transmitir declaração e consultar o XML.
-   Notas técnicas posteriores: mudanças na tabela de códigos, nos
    esquemas ou nos prazos mudam a carga ou os parâmetros, e não a
    estrutura.

14\. Documentos Afetados

  -------------------------------- -------------------------------------------------------------- ------------------
  **Documento**                    **O que muda**                                                 **Efeito**

  **Fase 0 --- Dicionário de       Cad_Feriado, Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e     *Revisão 47*
  Dados**                          Cad_Regra_Vencimento; três domínios novos e valores novos em
                                   tipo_evento_esocial e meio_recolhimento_tributo; linha MIT em
                                   Cad_Obrigacao_Acessoria; três entradas em Cad_Tabela_Oficial;
                                   Origem_Tipo reversao_provisao_encargos_folha e
                                   estorno_reversao_provisao_encargos_folha e campo
                                   ID_Lote_Estornado em Mov_Lote_Lancamento; critério
                                   natureza_titulo_folha no Motor de Regras; lista de mestres.

  **Folha & RH**                   Mov_Esocial_Retorno, \_Cr (com ID_Titulo e ID_Lote_Reversao) e *Revisão 18*
                                   \_Base_Pis_Pasep; a liquidação deixa de gerar título de INSS e
                                   IRRF retido e lança só a provisão; vencimento do FGTS pela
                                   regra e pelo calendário.

  **Contabilidade & Fiscal**       Seção 22 nova (MIT, DCTFWeb, recolhimento, SISTAD e PER/DCOMP, *Revisão 19*
                                   19 entidades novas); Cad_Empresa_Perfil_Fiscal e
                                   Mov_Credito_Fiscal_Aplicacao ganham campos; conexões, notas e
                                   próximo passo atualizados.

  **Contas a Pagar/Receber**       Mov_Titulo: Origem_Tipo esocial_retorno_cr, dctfweb_darf e     *Revisão 13*
                                   consolidacao_retencoes e campos ID_Titulo_Substituto e
                                   ID_Titulo_Complementado; inss e irrf_retido deixam de ser
                                   gerados; Mov_Titulo_Baixa: Origem_Tipo vinculacao_dctfweb.

  **Fase 8 --- Jurídico**          Sem mudança de estrutura: Mov_Processo_Suspensao e             *Só o texto*
                                   Mov_Processo_Deposito_Movimento passam a ser referenciados.

  **Demais módulos**               ---                                                            *Sem alteração*

  **Modelo entidade-relacional**   Entidades e campos novos em Fase 0, Folha & RH, Contabilidade  *Regerado*
                                   & Fiscal e Contas a Pagar/Receber; diagramas regerados.
  -------------------------------- -------------------------------------------------------------- ------------------

## Documento 27: Histórico de decisões --- Validação Geral, Bloco 5 (MIT, DCTFWeb e recolhimento dos tributos federais)

*Origem: documento 27 (`27-Historico-Decisoes-Validacao-Bloco5`).*

Consolidado em 01/10/2026, depois do comando "consolidar". Revisões:
Fase 0 → 47; Folha & RH → 18; Contabilidade & Fiscal → 19; Contas a
Pagar/Receber → 13. Os demais módulos não mudaram em estrutura. O
desenho está em `documentos/25-Validacao-Bloco5-Desenho.md` e as
pendências em `documentos/26-Pendencias-Para-Definicao-Futura.md`. As
decisões abaixo foram registradas pela conversa com a equipe de TI; o
Alberto as confirma na aprovação do bloco.

#### Requisito que orientou o bloco

O Bloco 4 deixou em aberto o que a Receita cobra: os totais da Reinf
(R-9011 e R-9015) e do eSocial (S-5011, S-5012 e S-5501) dizem quanto a
DCTFWeb vai cobrar, mas o dicionário não tinha a declaração, o DARF nem
o título a pagar. O bloco entrega o ciclo do mês dos tributos federais:
o calendário e os prazos, os códigos de receita, os totalizadores do
eSocial, o arquivo do MIT, o retorno da DCTFWeb, a provisão e o título,
as retenções, o ajuste de DARF pago (SISTAD) e a compensação
(PER/DCOMP).

#### Material usado

-   Manual da DCTFWeb (janeiro/2025), Perguntas e Respostas
    (23/09/2025), guia rápido e XSD do XML de saída (08/08/2025, mais o
    da reclamatória trabalhista de 29/03/2023).
-   Manual do MIT (janeiro/2025), leiaute do JSON (retificado em
    20/02/2025), esquema JSON e exemplos.
-   Pacote XSD do eSocial S-1.3 de 26/10/2026 (S-5011, S-5012 e S-5501).
-   Manual do SISTAD v03 (setembro/2024) e Orientações do e-CAC e do
    PER/DCOMP Web (21/07/2026).
-   Consulta pública de códigos de receita da Receita (SIEF Receitas),
    1.128 códigos.
-   Catálogo do Integra Contador (Serpro), só como referência futura.

#### Decisões, na ordem em que aconteceram

-   Integra Contador (Serpro): a contratação fica para depois. O desenho
    parte do fluxo manual (o ERP gera o JSON do MIT, uma pessoa o
    importa no e-CAC, transmite a DCTFWeb e importa o XML de volta), e
    cada envio e retorno guarda o canal e uma referência do canal, para
    que a API entre depois (P-18).
-   P-15 --- títulos de INSS e IRRF da folha: a folha lança só a
    provisão contábil, sem título. Na chegada do S-5011 e do S-5012,
    nasce o título no Contas a Pagar e o lançamento baixa a provisão
    contra o a pagar, no padrão da comissão e do royalty. A comparação
    entre a provisão da folha e o valor oficial pega a divergência.
-   P-16 --- Cad_Feriado, Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e
    Cad_Regra_Vencimento ficam na Fase 0.
-   P-17 --- a qualificação da pessoa jurídica no MIT e o critério de
    variações monetárias ficam em Cad_Empresa_Perfil_Fiscal, sempre com
    vigência. Duas qualificações no mesmo mês geram a qualificação 12 no
    MIT.
-   P-07 --- o período da DCTFWeb de 13º salário é o ano (confirmado
    também no S-5011, com indApuracao = 2 e perApur AAAA).
-   P-33 --- retificação do S-5011 e do S-5012: reverte o lançamento
    anterior, como reversão de dados contabilizados, e lança o valor
    correto integral, para manter a rastreabilidade com as guias.
-   P-35 --- se o título já foi pago, o tratamento é por diferença:
    título complementar quando o valor novo é maior (a retificadora da
    DCTFWeb gera a guia da diferença); nada quando igual.
-   P-37 --- se o valor novo é menor depois do pagamento, o excesso é
    registrado como pagamento a maior e só se recupera por PER/DCOMP,
    nunca usado diretamente.
-   P-34 --- as retenções que a Mlegate faz ao pagar fornecedores
    acumulam, e o operador do sistema as consolida em uma guia única por
    código de receita e período.
-   P-36 --- os débitos que não são retenção (MIT e Reinf própria) têm o
    título gerado pelo DARF, um por DARF.

#### Conferência contra os esquemas e correções

-   O esquema JSON do MIT tem um erro de grafia ("mininum" em
    VariacoesMonetarias) e não traz as regras condicionais; o ERP valida
    o mínimo e as regras por conta própria.
-   Os tamanhos de campos do XML de saída da DCTFWeb foram ajustados ao
    XSD: número do DARF até 17 posições, processo até 17, PER/DCOMP até
    24, CNO até 13, município do débito 4 dígitos, motivo de suspensão
    com 13 valores (o MIT usa 10).
-   Período: o eSocial e a Reinf têm AAAA-MM fixado nos esquemas deles;
    o campo paDebito da DCTFWeb tem exatamente 8 posições, e perApuracao
    e paDarf até 8. O formato exato só se vê no primeiro XML real
    (P-03).
-   Indicador de retificação: o XSD exige indRetificacao com valores 1 a
    3; foi informado que na original o campo vai em branco. A importação
    aceita vazio e trata como original, e a correspondência dos valores
    fica a confirmar (P-02).
-   Município de 4 dígitos: a leitura do miolo do código IBGE (dígitos 3
    a 6) e a do código SIAFI cabem; a primeira importação se calibra
    comparando o município do endereço da matriz (P-05).
-   Uma lista de nomes para os códigos de categoria da DCTFWeb recebida
    de fora do manual não foi adotada: ela dispensa as categorias de
    pessoa física e inclui "Mudança de Regime" e
    "Extinção/Fusão/Cisão/Incorporação", que no XML são situações
    especiais e não categorias (P-01).
-   O XSD da DCTFWeb parece ter os tipos de paDarf e paDebito trocados
    no PerfilDarf de dois dos três blocos de declaração (P-03).

#### Resultado da consolidação

-   26 entidades novas: 4 na Fase 0 (Cad_Feriado,
    Cad_Codigo_Receita_Raiz, Cad_Codigo_Receita e Cad_Regra_Vencimento),
    3 em Folha & RH (Mov_Esocial_Retorno, Mov_Esocial_Retorno_Cr e
    Mov_Esocial_Retorno_Base_Pis_Pasep) e 19 em Contabilidade & Fiscal
    (a apuração do MIT e seus eventos, débitos e suspensões; a
    declaração da DCTFWeb com origens, débitos, quotas, vinculações,
    DARF e itens; a consolidação de retenções e seus itens; o ajuste de
    DARF pago e seus itens; o PER/DCOMP e seus débitos; o pagamento a
    maior).
-   Contabilidade & Fiscal: nova seção 22 (MIT, DCTFWeb e recolhimento);
    as seções 22 a 24 anteriores passam a 23 a 25.
    Cad_Empresa_Perfil_Fiscal ganha a qualificação da pessoa jurídica no
    MIT e o critério de variações monetárias;
    Mov_Credito_Fiscal_Aplicacao ganha ID_Perdcomp;
    Cad_Obrigacao_Acessoria ganha a linha MIT.
-   Contas a Pagar/Receber: Mov_Titulo ganha três valores de Origem_Tipo
    (esocial_retorno_cr, dctfweb_darf e consolidacao_retencoes) e os
    campos ID_Titulo_Substituto e ID_Titulo_Complementado;
    Mov_Titulo_Baixa ganha vinculacao_dctfweb; INSS e IRRF retido deixam
    de ser gerados pela folha.
-   Fase 0: três domínios novos (categoria_dctfweb, qualificacao_pj_mit
    e motivo_suspensao), valores novos em tipo_evento_esocial,
    meio_recolhimento_tributo e campo_criterio_regra;
    Mov_Lote_Lancamento ganha reversao_provisao_encargos_folha,
    estorno_reversao_provisao_encargos_folha e ID_Lote_Estornado; três
    entradas em Cad_Tabela_Oficial.
-   Modelo entidade-relacional regerado nos módulos 01, 08, 10 e 11 e no
    índice mestre: 538 entidades, 1.417 chaves estrangeiras diretas e 21
    referências genéricas (eram 512, 1.324 e 18). Nenhuma chave
    estrangeira sem alvo, nenhum nome duplicado, nenhuma entidade sem
    chave primária. Os diagramas novos estão em notação Mermaid (P-19).

#### Pontos que seguem em aberto

Estão no documento 26. Em resumo: o formato e o significado de vários
códigos do XML de saída da DCTFWeb, que dependem do primeiro XML real;
os vencimentos por periodicidade e as contas da provisão, da diferença e
do tributo a recuperar, que dependem do contador; os ajustes da Folha
trazidos pela NT 07/2026 do eSocial, três deles com vigência a partir de
26/10/2026; o Integra Contador; e os diagramas. Também seguem abertas as
limitações assumidas (declarante pessoa física e categoria Aferição).

#### Próximo bloco

A definir pelo Alberto.

## Documento 28: Validação dos ajustes da folha: desenho

*Origem: documento 28 (`28-Validacao-Ajustes-Folha-Desenho`).*

**ERP --- DICIONÁRIO DE DADOS · VALIDAÇÃO GERAL · AJUSTES DA FOLHA**

**Desenho dos Ajustes da Folha --- NT 07/2026 do eSocial (S-1.3)**

*Afastamento com a mesma doença (S-2230), cargo e local de trabalho do
S-2500, horário contratual e limite de horas do tempo parcial (S-2200 e
S-2206), unidade de pagamento do salário (mensalista e horista),
salário-paternidade e PIS/Pasep sobre a folha.*

Aprovado por Alberto em 04/10/2026 (comando "consolidar") e aplicado na
Fase 0, revisão 48, e na Folha & RH, revisão 19, nos arquivos Markdown do
Projeto; os documentos Word e os diagramas do modelo entidade-relacional
ficam para quando os scripts de geração estiverem disponíveis. Corresponde
à pendência P-28 do registro de pendências (documento 26).

Mlegate

Alberto Beyeler

Outubro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o
sumário e pressione F9 (ou clique com o botão direito e escolha
"Atualizar campo").*

1\. Escopo e o que a Conferência Mostrou

A lista da pendência P-28 trazia seis mudanças do leiaute S-1.3 que a
Folha não cobria. Antes de desenhar, conferi cada uma contra o
dicionário da Folha (revisão 18) e contra o leiaute S-1.3 consolidado
até a NT 07/2026 (revisada), o Anexo I (tabelas), o Anexo II (regras) e
o pacote XSD de 26/10/2026. A conferência corrigiu a lista original em
quatro pontos, e acrescentou dois itens que não estavam nela: o
PIS/Pasep sobre a folha, que estava marcado como "já em vigor" mas não
tem o lado da Folha, e a unidade de pagamento do salário, que a Mlegate
precisa porque tem empregados mensalistas e horistas:

-   O campo infoCota do S-2200 e do S-2205 nunca foi modelado. O
    dicionário já registra isso (Obrigatoriedade_Pcd, nota na seção do
    S-1005). Não há o que ajustar, e a lista dizia o contrário ("campo
    existe, falta o fim de vigência").
-   A regra do 14º algarismo do número do processo (a partir de
    27/04/2026) já está no dicionário, na descrição de
    Mov_Rh_Processo_Trabalhista.ID_Processo, com os dois casos: 5 na
    origem judicial e 4 ou 8 na Justiça Comum. Não há o que ajustar.
-   O cargo e o local de trabalho do S-2500 existem em
    Mov_Rh_Processo_Trabalhista_Contrato. Faltam as regras de
    obrigatoriedade com data, que hoje estão descritas de forma vaga
    ("posterior à regra do leiaute").
-   O limite de horas do tempo parcial é regra do S-2200 e do S-2206
    (campo qtdHrsSem do horário contratual). O dicionário só tem o
    Tempo_Parcial do S-2500, que não leva horas. O horário contratual do
    S-2200 não está modelado, e por isso a regra não tem onde ser
    aplicada.
-   O salário do colaborador (Cad_Participante_Historico_Salario, Fase
    0) é só um número, sem a unidade. O S-2200 e o S-2206 exigem o campo
    undSalFixo (1 por hora, 2 por dia, 3 por semana, 4 por quinzena, 5
    por mês, 6 por tarefa e 7 salário exclusivamente variável). Sem ele,
    a Folha atende o mensalista por convenção implícita, mas não declara
    o horista; o dicionário só tem a unidade no S-2500
    (Mov_Rh_Processo_Trabalhista_Remuneracao.Unidade_Salario_Fixo).

A tabela mostra o resultado da conferência para as nove mudanças, e o
que este documento propõe em cada uma.

  -------------------------------- -------------------- ------------------------------------------ ----------------------------------------
  **Mudança**                      **Vigência**         **Situação encontrada**                    **Ajuste proposto**

  **infoMesmoMtv no S-2230**       *2026-10-26*         *A ficha de evento é genérica e não guarda *Dois campos novos em
  (afastamento pela mesma doença,                       o motivo de afastamento (Tabela 18).*      Mov_Rh_Ficha_Evento e um domínio novo
  dentro de 60 dias)                                                                               (seção 3.1).*

  **infoCota no S-2200 e no        *2026-10-26*         *Nunca foi modelado.*                      *Nenhum.*
  S-2205** (cota PCD)

  **Cargo e CBO no S-2500**        *2026-10-26*         *Os campos existem; a regra não traz a     *Regra datada na descrição dos campos
                                                        data.*                                     (seção 3.3).*

  **Local de trabalho no S-2500**  *2026-10-26*         *Os campos existem; falta a regra por      *Regra datada por categoria (seção
                                                        categoria.*                                3.3).*

  **14º algarismo do processo no   *2026-04-27*         *Já está no dicionário.*                   *Nenhum.*
  S-2500**

  **Limite de horas do tempo       *2026-11-23*         *O horário contratual não está modelado.*  *Entidade nova,
  parcial no S-2200 e no S-2206**                                                                  Cad_Vinculo_Horario_Contratual (seção
                                                                                                   3.2).*

  **Salário-paternidade**          *2026-12-01 para as  *O dicionário já prevê os códigos de       *Cargas e regras, sem estrutura nova
  (codIncCP 23, 24, 27 e 28;       naturezas; 2027-01   incidência; faltam as naturezas e as       (seção 3.4).*
  natRubr 4052, 4053, 9928 e 9929; para o vrSalPat*     regras.*
  vrSalPat)

  **Unidade de pagamento do        *já exigida; sem     *Cad_Participante_Historico_Salario guarda *Dois campos novos na Fase 0 e regras de
  salário** (undSalFixo no S-2200  data nova*           só o valor, sem a unidade.*                cálculo do horista (seção 3.5).*
  e no S-2206, e dscSalVar)

  **PIS/Pasep sobre a folha**      *desde 2025-01*      *O S-1000 tem o indicador (Bloco 4); a     *Tributo novo na tabela de incidência e
  (codIncPisPasep no S-1010)                            rubrica não tem o código.*                 campo novo na verba (seção 3.4).*
  -------------------------------- -------------------- ------------------------------------------ ----------------------------------------

2\. Fase 0 --- Revisão 48

A Fase 0 ganha dois campos no histórico salarial e o que é domínio ou
carga. Nenhuma entidade nova.

  ---------------------------- ------------------------------------------------------------------ ------------------------------
  **Onde**                     **O que muda**                                                     **Observação**

  **Cad_Participante_Historico_Salario**Dois campos novos: Unidade_Pagamento {hora, dia, semana, quinzena,*Entidade que já existe na
                               mes, tarefa, nao_aplicavel} e Descricao_Salario_Variavel (seção    Fase 0.*
                               3.5). Mudam com a mesma vigência do valor.

  **Cad_Classe_Sistema**       Domínio novo motivo_afastamento_esocial: os motivos de afastamento *Domínio, porque é só código e
                               da Tabela 18 do eSocial (codMotAfast). Os motivos 01 (acidente ou  descrição.*
                               doença do trabalho) e 03 (acidente ou doença não relacionada ao
                               trabalho) são os que acionam o infoMesmoMtv.

  **Cad_Tabela_Oficial**       Entrada nova esocial_tabela_18 (motivos de afastamento, com início *Cargas pelo mecanismo
                               e fim de vigência por motivo). Na carga, os motivos 18 e 20 têm    existente.*
                               fim de vigência em 31/12/2026, segundo o Anexo I. Carga das
                               naturezas de rubrica 4052 e 4053 (salário-paternidade) e 9928 e
                               9929 (informativas do salário-paternidade pago pela Previdência),
                               todas com início em 01/12/2026, no domínio
                               natureza_rubrica_esocial (Tabela 03).
  ---------------------------- ------------------------------------------------------------------ ------------------------------

3\. Folha & RH --- Revisão 19

3.1. Afastamento pela mesma doença (S-2230)

O S-2230 informa o afastamento temporário do trabalhador. A partir de
26/10/2026, o campo infoMesmoMtv indica se o afastamento decorre da
mesma doença que gerou os afastamentos anteriores dentro de 60 dias. O
dicionário registra o afastamento na ficha do colaborador
(Mov_Rh_Ficha_Evento), com um tipo de evento que aponta para o S-2230,
mas guarda o detalhamento em texto livre ("sem campos estruturados
dedicados por tipo") e não guarda o motivo da Tabela 18. Como a regra
depende do motivo, ele passa a ser um campo.

Campos novos em Mov_Rh_Ficha_Evento:

  --------------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                               **Tipo lógico**                        **Descrição / regra**

  **ID_Motivo_Afastamento_Esocial**       *referência (Cad_Classe_Sistema,       codMotAfast. Obrigatório quando o tipo do
                                          domínio = motivo_afastamento_esocial,  evento aponta para o S-2230. A ficha continua
                                          opcional)*                             aceitando eventos sem motivo para os tipos que
                                                                                 não vão ao eSocial.

  **Mesma_Doenca_Afastamento_Anterior**   *booleano, opcional*                   infoMesmoMtv: o afastamento decorre da mesma
                                                                                 doença que gerou o afastamento anterior. Se
                                                                                 Data_Evento é igual ou posterior a 26/10/2026,
                                                                                 o campo é obrigatório e exclusivo quando o
                                                                                 motivo é 01 ou 03 e existe, no mesmo vínculo,
                                                                                 outro afastamento anterior com o mesmo motivo
                                                                                 dentro de 60 dias. Em qualquer outro caso, não
                                                                                 é informado. É declaração do RH, e o sistema
                                                                                 só cobra o preenchimento e acusa o excesso.
  --------------------------------------- -------------------------------------- ----------------------------------------------

A busca do afastamento anterior é feita sobre a própria ficha: mesmo
vínculo, mesmo motivo e Data_Fim do anterior até 60 dias antes do
Data_Evento do novo. O leiaute não diz de onde os 60 dias são contados;
a premissa é do término do afastamento anterior até o início do novo
(P-38).

3.2. Horário contratual e limite de horas do tempo parcial (S-2200 e S-2206)

O S-2200 (admissão) e o S-2206 (alteração contratual) informam o horário
contratual: horas semanais, tipo de jornada, tempo parcial, horário
noturno e a descrição da jornada. O dicionário tem a escala do
colaborador (Cad_Rh_Escala, por dia da semana e turno), mas não tem esse
conjunto de dados contratuais, e a NT cria regras sobre ele a partir de
23/11/2026. A proposta é uma entidade com vigência, pelo mesmo padrão de
Cad_Vinculo_Lotacao: o S-2200 abre a primeira linha e cada S-2206 abre
uma nova, e o histórico do contrato fica de graça.

Cad_Vinculo_Horario_Contratual

Nova na revisão 19 (Bloco de ajustes da Folha). O horário contratual de
um vínculo, por vigência, como o S-2200 e o S-2206 o informam.

*Vigência: sim.*

  ------------------------ -------------------------------------- ----------------------------------------------
  **Campo**                **Tipo lógico**                        **Descrição / regra**

  **ID_Vinculo_Horario**   *identificador*                        ---

  **ID_Vinculo**           *referência (Cad_Vinculo_Emprego)*     ---

  **Horas_Semanais**       *número, opcional*                     qtdHrsSem: quantidade média de horas da
                                                                  jornada semanal (até 4 dígitos, 2 decimais).
                                                                  Obrigatório quando a categoria é diferente de
                                                                  111 (intermitente); se informado, maior que
                                                                  zero. Pode ser sugerido pela soma da escala
                                                                  (Cad_Rh_Escala e Cad_Rh_Turno), mas o valor
                                                                  contratual é o que vale.

  **Tipo_Jornada**         *enumeração {doze_por_trinta_e_seis,   tpJornada, valores 2 a 7 e 9. Obrigatório.
                           folga_variavel, folga_fixa_domingo,
                           folga_fixa_exceto_domingo,
                           folga_fixa_outro_dia_com_domingo_periodico,
                           turno_ininterrupto_revezamento,
                           demais}*

  **Tempo_Parcial**        *enumeração {nao_e_tempo_parcial,      tmpParc, valores 0 a 3, como em
                           ate_25_horas, ate_30_horas,            Mov_Rh_Processo_Trabalhista_Contrato. O código
                           ate_26_horas}*                         1 só vale na categoria 104; os códigos 2 e 3
                                                                  não valem na 104.

  **Horario_Noturno**      *booleano, opcional*                   horNoturno: a jornada semanal tem horário
                                                                  noturno, no todo ou em parte. Obrigatório
                                                                  quando a categoria é diferente de 111.

  **Descricao_Jornada**    *texto (999)*                          dscJorn: os dias da semana e os horários
                                                                  contratuais (entrada, saída e intervalos).
                                                                  Obrigatório. Pode ser gerado a partir da
                                                                  escala.

  **Vigencia_Inicio**      *data*                                 Primeiro dia em que esta versão vale.

  **Vigencia_Fim**         *data*                                 Último dia em que esta versão vale
                                                                  (inclusive). Sempre preenchida: 31/12/9999
                                                                  quando o fim é indefinido (versão vigente).

  **Motivo_Vigencia**      *texto, opcional*                      Por que esta versão foi criada.
  ------------------------ -------------------------------------- ----------------------------------------------

Regras datadas, validadas pelo motor de regras antes do envio. A data de
referência é a maior entre a admissão e a transferência (S-2200), ou a
data da alteração (S-2206), que é o Vigencia_Inicio da linha:

-   A partir de 23/11/2026, se Tempo_Parcial = ate_25_horas,
    Horas_Semanais não passa de 25; se ate_30_horas, não passa de 30; se
    ate_26_horas, não passa de 26.
-   A partir de 23/11/2026, se Tipo_Jornada = doze_por_trinta_e_seis (12
    x 36), Tempo_Parcial tem de ser nao_e_tempo_parcial.
-   Antes de 23/11/2026, valem só as regras que já existiam (o código 1
    só na categoria 104, os códigos 2 e 3 nunca na 104).

O Tempo_Parcial do S-2500 (Mov_Rh_Processo_Trabalhista_Contrato) não
muda: o S-2500 não leva horas semanais, e a NT não cria regra de horas
para ele.

3.3. Cargo e local de trabalho do S-2500

Mov_Rh_Processo_Trabalhista_Contrato já tem os campos. O ajuste é só nas
regras, que passam a constar na descrição de cada campo, com as datas e
as categorias do leiaute. Elas só se aplicam quando o grupo infoCompl é
enviado, isto é, quando o vínculo não foi declarado ao eSocial
(Vinculo_Informado_Esocial = falso), como o dicionário já registra.

  -------------------------------------- ----------------------------------------------------------------------------------------------------
  **Campo**                              **Regra nova ou corrigida**

  **Nome_Cargo** (nmCargo)               *Obrigatório quando a categoria é diferente de 901, 903, 904 e 906 e (Data_Sentenca_Acordo, na
                                         origem judicial e na Justiça Comum, ou a data do acordo na CCP/Ninter) é igual ou posterior a
                                         26/10/2026. Substitui "posterior à regra do leiaute".*

  **ID_Cbo** (codCBO)                    *Obrigatório quando a categoria é diferente de 901, 903, 904 e 906, sem limite de data.*

  **Grupo do local de trabalho**         *Obrigatório quando a categoria é 1XX, 301, 302, 303, 306, 307, 309, 310, 312 ou 314 e
  (Tipo_Inscricao_Local_Trabalho,        Data_Admissao_Reconhecida é igual ou posterior a 26/10/2026; ou quando a categoria é 2XX, 304, 305,
  Numero_Inscricao_Local_Trabalho,       4XX, 721, 722, 723, 731, 734, 738, 761, 771, 901, 902 ou 906 e Data_Inicio_Tsve é igual ou posterior
  Descricao_Complemento_Local_Trabalho e a 26/10/2026. Proibido nas mesmas categorias com data anterior. Não informado nas demais.*
  ID_Endereco_Trabalho_Temporario)

  **Local de trabalho geral**            *Não informado na categoria 104; obrigatório nas demais categorias do grupo.*
  (Tipo_Inscricao_Local_Trabalho e
  Numero_Inscricao_Local_Trabalho)
  -------------------------------------- ----------------------------------------------------------------------------------------------------

3.4. Salário-paternidade e PIS/Pasep sobre a folha

Salário-paternidade. O dicionário já prevê, em Cad_Rh_Codigo_Incidencia,
os novos códigos de incidência previdenciária (revisão 16). O leiaute
traz os códigos 23 e 24 (salário-paternidade mensal e do 13º, pago pelo
empregador) e 27 e 28 (pago pelo INSS). As naturezas de rubrica 4052 e
4053 (salário-paternidade pago pelo empregador ou órgão público) e 9928
e 9929 (informativas, pago pela Previdência) começam em 01/12/2026, pelo
Anexo I. O leiaute relaciona o salário-paternidade (tpValor 33 do
S-5001) às rubricas com o código 23 ou 24, ou com a natureza 4052 ou
4053 e o código 9X. Nada disso exige estrutura nova: são cargas em
Cad_Rh_Codigo_Incidencia (quatro linhas novas) e em
natureza_rubrica_esocial (Fase 0, seção 2). O valor devolvido no S-5011
(vrSalPat, a partir de 2027-01) fica no XML guardado, no mesmo critério
que o Bloco 5 adotou para as bases por categoria.

Datas. As naturezas começam em 01/12/2026 (Anexo I), e a devolução do
vrSalPat começa com o período de apuração 2027-01 (leiaute). A revisão
16 do dicionário registra 14/12/2026 como início dos novos códigos de
incidência previdenciária, e não consegui confirmar esse dia nos
arquivos que tenho (a nota técnica em si não veio no pacote). Proponho
usar 14/12/2026 como Vigencia_Inicio dos quatro códigos, que é o mais
restritivo, e confirmar (P-39).

PIS/Pasep sobre a folha. O S-1010 tem o campo codIncPisPasep (valores
00, 11, 12, 91 e 92), usado quando o empregador tem indTribFolhaPisPasep
= S no S-1000, e o S-5011 devolve as bases de PIS/Pasep (basesPisPasep)
para períodos de apuração a partir de 2025-01 e calcula os códigos de
receita 8301-02 e 8301-22 sobre elas. Esses dois códigos precisam
constar da carga de Cad_Codigo_Receita (Bloco 5), o que se confere na
carga. O Bloco 4 modelou o indicador
(Cad_Rh_Empregador_Esocial.Tributa_Folha_Pis_Pasep), e o Bloco 5, o
retorno (Mov_Esocial_Retorno_Base_Pis_Pasep). A rubrica, porém, não tem
o código. Atenção: o leiaute presume o valor 00 quando o campo não é
informado, o que faria uma rubrica esquecida entrar com base zero, sem
aviso.

Alterações:

  ------------------------------------ ----------------------------------------------------------------------------------------------------
  **Entidade**                         **O que muda**

  **Cad_Rh_Codigo_Incidencia**         *Tributo ganha o valor pis_pasep, com os códigos 00, 11, 12, 91 e 92. Os códigos 91 e 92 (incidência
                                       suspensa por decisão judicial) só valem com o grupo de processo (Cad_Processo, Fase 8). Quatro
                                       linhas novas de contribuicao_previdenciaria: 23, 24, 27 e 28.*

  **Cad_Rh_Verba**                     *Campo novo ID_Incidencia_Pis_Pasep (referência a Cad_Rh_Codigo_Incidencia, tributo = pis_pasep,
                                       opcional): codIncPisPasep. Obrigatório de forma explícita quando o empregador vigente tem
                                       Tributa_Folha_Pis_Pasep verdadeiro, para a rubrica nunca assumir 00 por omissão. Vazio nos demais
                                       casos.*
  ------------------------------------ ----------------------------------------------------------------------------------------------------

3.5. Mensalista e horista (unidade de pagamento do salário)

A Mlegate tem empregados nos dois modelos: o mensalista, com valor fixo
por mês, e o horista, pago por hora. O dicionário calcula a folha por
verbas com fórmula (Cad_Rh_Verba.Formula) e guarda o salário do
colaborador em Cad_Participante_Historico_Salario, com vigência, step da
tabela salarial e origem da alteração. O que falta é dizer a unidade em
que o Valor_Salario é expresso. Sem isso, o horista só funciona se
alguém escrever uma fórmula que presuma "por hora", sem campo que a
sustente, e o S-2200 e o S-2206 não podem ser montados corretamente,
porque o campo undSalFixo é obrigatório.

Campos novos em Cad_Participante_Historico_Salario (Fase 0):

  -------------------------------- -------------------------------------- ----------------------------------------------
  **Campo**                        **Tipo lógico**                        **Descrição / regra**

  **Unidade_Pagamento**            *enumeração {hora, dia, semana,        undSalFixo, valores 1 a 7 nesta ordem (por
                                   quinzena, mes, tarefa, nao_aplicavel}* hora, por dia, por semana, por quinzena, por
                                                                          mês, por tarefa, não aplicável --- salário
                                                                          exclusivamente variável). Obrigatório. Muda
                                                                          com a mesma vigência do Valor_Salario. Quando
                                                                          é nao_aplicavel, o Valor_Salario é zero (regra
                                                                          do leiaute para o vrSalFx).

  **Descricao_Salario_Variavel**   *texto (999), opcional*                dscSalVar: a descrição do salário por tarefa
                                                                          ou variável e de como é calculado (por
                                                                          exemplo, comissão de 10% sobre as vendas).
                                                                          Obrigatório quando Unidade_Pagamento é tarefa
                                                                          ou nao_aplicavel.
  -------------------------------- -------------------------------------- ----------------------------------------------

Migração: todo Valor_Salario existente assume a unidade mes. Como a
Mlegate tem horistas, o RH precisa indicar, vínculo a vínculo, quais são
horistas (e quais usam as demais unidades) antes do primeiro envio do
S-2200 ou do S-2206 depois da consolidação (P-41).

Regras de cálculo, que são de aplicação e não de estrutura:

-   Mensalista (Unidade_Pagamento = mes): o salário-base entra como
    valor fixo da competência. O Valor_Salario não é multiplicado por
    horas.
-   Horista (Unidade_Pagamento = hora): o salário-base é Valor_Salario
    multiplicado pelas horas pagas na competência. A Quantidade do
    Mov_Rh_Folha_Item (já existente) leva as horas, vindas de
    Mov_Rh_Ponto e do banco de horas, e o Valor é o resultado. O
    descanso semanal remunerado do horista e o divisor do valor-hora
    ficam para definição com o RH e o contador (P-42).
-   Mensalista que faz hora extra ou tem desconto por falta em horas: o
    valor-hora é derivado do salário mensal e das horas contratuais
    (Cad_Vinculo_Horario_Contratual.Horas_Semanais, seção 3.2). O
    divisor é parâmetro (P-42).
-   Dia, semana e quinzena seguem o mesmo princípio: a unidade diz por
    que o Valor_Salario é multiplicado, e a Quantidade leva dias,
    semanas ou quinzenas.

Campo novo em Mov_Rh_Folha_Item, para o S-1200 de horista e de hora
extra:

  ------------------- -------------------------------------- ----------------------------------------------
  **Campo**           **Tipo lógico**                        **Descrição / regra**

  **Fator_Rubrica**   *número, opcional*                     fatorRubr: o fator ou percentual da rubrica,
                                                             quando necessário (por exemplo, 50 para o
                                                             adicional de 50% de hora extra). Maior que
                                                             zero. A Quantidade, que já existe, é o qtdRubr
                                                             (horas, dias ou outra referência), também
                                                             maior que zero quando informada.
  ------------------- -------------------------------------- ----------------------------------------------

A conferência não encontrou campo equivalente ao fatorRubr no dicionário
da Folha. O Mov_Rh_Folha_Item.Quantidade já cobre o qtdRubr.

4\. Regras Datadas

Todas as regras abaixo são validadas pelo motor de regras antes do
envio, junto com a validação de esquema, e entram na descrição de cada
campo, como no S-1000 do Bloco 4. Nenhuma depende de código: a data de
cada uma é parâmetro.

  ---------------------------------------------------------- -------------------- ---------------------------------------- --------------
  **Regra**                                                  **Vigência**         **Campos**                               **Evento**

  **infoMesmoMtv** obrigatório e exclusivo quando o motivo é *Data_Evento >=      *Mov_Rh_Ficha_Evento*                    *S-2230*
  01 ou 03 e há afastamento anterior com o mesmo motivo      2026-10-26*
  dentro de 60 dias

  **Cargo (nmCargo)** obrigatório fora das categorias 901,   *sentença ou acordo  *Mov_Rh_Processo_Trabalhista_Contrato*   *S-2500*
  903, 904 e 906                                             >= 2026-10-26*

  **CBO** obrigatório fora das categorias 901, 903, 904 e    *sem data*           *Mov_Rh_Processo_Trabalhista_Contrato*   *S-2500*
  906

  **Local de trabalho** obrigatório, proibido ou não         *admissão ou início  *Mov_Rh_Processo_Trabalhista_Contrato*   *S-2500*
  informado, por categoria                                   >= 2026-10-26*

  **Horas semanais** limitadas a 25, 30 ou 26 conforme o     *>= 2026-11-23*      *Cad_Vinculo_Horario_Contratual*         *S-2200 e
  tempo parcial                                                                                                            S-2206*

  **Jornada 12 x 36** não pode ser tempo parcial             *>= 2026-11-23*      *Cad_Vinculo_Horario_Contratual*         *S-2200 e
                                                                                                                           S-2206*

  **undSalFixo** obrigatório; valor zero quando é 7;         *sem data (já        *Cad_Participante_Historico_Salario*     *S-2200 e
  dscSalVar obrigatório quando é 6 ou 7                      exigido)*                                                     S-2206*

  **qtdRubr e fatorRubr** maiores que zero quando informados *sem data (já        *Mov_Rh_Folha_Item*                      *S-1200*
                                                             exigido)*

  **codIncPisPasep** explícito quando o empregador tributa a *desde 2025-01*      *Cad_Rh_Verba*                           *S-1010*
  folha

  **Códigos 23, 24, 27 e 28** de incidência previdenciária   *a partir de         *Cad_Rh_Codigo_Incidencia*               *S-1010*
                                                             2026-12-14 (P-39)*
  ---------------------------------------------------------- -------------------- ---------------------------------------- --------------

5\. Correções, Desvios e Limitações

-   Correção da minha lista anterior: o infoCota e o 14º algarismo do
    processo não precisavam de ajuste, e o limite de horas do tempo
    parcial não era um ajuste de regra, mas de estrutura. A lista da
    P-28 e do capítulo 14 do relatório de validação foi atualizada.
-   Desvio: uma entidade nova, Cad_Vinculo_Horario_Contratual, que o
    dicionário não tinha. A alternativa seria não modelar o horário
    contratual e deixar a regra de horas para o momento em que o S-2200
    for desenhado. Escolhi modelar agora porque a regra entra em vigor
    em 23/11/2026, e a entidade serve ao S-2200 e ao S-2206.
-   Limitação: o salário-paternidade é tratado só como carga e regra. O
    dicionário não calcula o benefício, e o S-5001 (bases por
    trabalhador) continua não modelado.
-   Limitação: as regras de cálculo do horista (divisor do valor-hora,
    descanso semanal remunerado, horas pagas) são de aplicação e não
    ficam no dicionário. O desenho só garante o campo que as sustenta e
    a Quantidade que já existia (P-42).
-   Limitação: não conferi as regras do S-2200 para a categoria
    intermitente (111), que pode combinar com o pagamento por hora. As
    regras de horas já desenhadas na seção 3.2 não se aplicam a ela.
-   Limitação: a Tabela 18 completa entra por carga. Os motivos 18 e 20
    têm fim de vigência em 31/12/2026 e deixam de ser aceitos depois
    dessa data.

6\. Pontos em Aberto e Premissas, Salvo Objeção

-   Contagem dos 60 dias do infoMesmoMtv (P-38): do término do
    afastamento anterior até o início do novo. O leiaute não esclarece.
    A confirmar com o RH.
-   Data dos códigos 23, 24, 27 e 28 (P-39): o dicionário (revisão 16)
    diz 14/12/2026, e as naturezas do Anexo I começam em 01/12/2026.
    Proponho a data mais restritiva até confirmar com a nota técnica.
-   Salário-paternidade na DCTFWeb (P-40): o Bloco 5 modelou as deduções
    de salário-família e de salário-maternidade
    (Mov_Dctfweb_Vinculacao). Não sei se a DCTFWeb passará a trazer uma
    dedução de salário-paternidade a partir de 2027-01. Se trouxer, o
    tipo de vinculação ganha um valor novo. A confirmar com o primeiro
    XML do período.
-   Horas semanais: a sugestão de preenchimento pela escala é uma
    conveniência. Se a soma da escala diferir do valor contratual, o
    sistema avisa, mas não impede.
-   Migração da unidade (P-41): todo salário existente assume a unidade
    mes, e o RH confirma quais vínculos são horistas antes do primeiro
    S-2200 ou S-2206 depois da consolidação. Se houver horista migrado
    como mês, o S-2200 sai com o valor mensal declarado errado.
-   Regras de cálculo do horista (P-42): o divisor do valor-hora do
    mensalista, o descanso semanal remunerado do horista e a origem das
    horas pagas precisam ser definidos com o RH e o contador. Não
    verifiquei como o motor de verbas trata essas regras hoje.
-   Prazo: as regras de 26/10/2026 e de 23/11/2026 precisam estar em
    vigor antes das datas. A aprovação deste documento, e o comando
    "consolidar", são o que as coloca no dicionário.

7\. Documentos Afetados

  ------------------------------ ---------------------------------------------------------------------------------- ------------------
  **Documento**                  **O que muda**                                                                     **Efeito**

  **Fase 0 --- Dicionário de     Cad_Participante_Historico_Salario: Unidade_Pagamento e                            *Revisão 48*
  Dados**                        Descricao_Salario_Variavel; domínio motivo_afastamento_esocial em
                                 Cad_Classe_Sistema; entrada esocial_tabela_18 e cargas das naturezas 4052, 4053,
                                 9928 e 9929 em Cad_Tabela_Oficial.

  **Folha & RH**                 Mov_Rh_Ficha_Evento: dois campos novos. Cad_Vinculo_Horario_Contratual: entidade   *Revisão 19*
                                 nova. Mov_Rh_Processo_Trabalhista_Contrato: regras de cargo, CBO e local.
                                 Cad_Rh_Codigo_Incidencia: tributo pis_pasep e quatro códigos novos. Cad_Rh_Verba:
                                 ID_Incidencia_Pis_Pasep. Mov_Rh_Folha_Item: Fator_Rubrica.

  **Modelo entidade-relacional** Cad_Vinculo_Horario_Contratual (entidade nova) e os campos novos em                *Regerado*
                                 Mov_Rh_Ficha_Evento, Cad_Rh_Verba, Mov_Rh_Folha_Item e
                                 Cad_Participante_Historico_Salario; contagens e índice regerados.

  **Demais módulos**             ---                                                                                *Sem alteração*
  ------------------------------ ---------------------------------------------------------------------------------- ------------------

## Documento 30: Revisão Final Cruzada do Dicionário — Documento 30

*Origem: documento 30 (`30-Revisao-Final-Cruzada`).*

*Verificações adicionais sobre o modelo consolidado até a Fase 0 revisão 49 (Folha & RH 20, Contabilidade & Fiscal 20, CRM & Vendas 15, Portal do Cliente 3). Relatório de achados; não altera o dicionário. Documento de controle da equipe.*

Mlegate · Alberto Beyeler · Outubro de 2026

**Situação em 04/10/2026.** Os sete achados abaixo foram aprovados por Alberto ("pode fazer de r-1 a r-7") e aplicados: Fase 0 revisão 50, Contabilidade & Fiscal 21, Compras 20, CRM & Vendas 16 e Produção 14. O texto abaixo é o relatório original; cada achado traz, ao final, o que foi feito. Dois diagnósticos precisaram de correção ao aplicar (R-3 e R-7). Números depois da aplicação: 1.417 campos de referência direta, 29 campos de referência genérica, nenhum campo com alvo alternativo, 118 domínios em Cad_Classe_Sistema (só area_rh sem campo próprio, por ser usado por referência genérica).

### 1. Escopo e método

Os scripts originais de geração não estavam disponíveis; esta revisão foi feita por programas novos que leem os arquivos Markdown do dicionário (539 entidades, 1417 campos de referência direta, 4963 campos). Além da auditoria de nomenclatura (documento 29), foram verificados: domínios de Cad_Classe_Sistema, enumerações repetidas, referências genéricas, tipos de código, chaves estrangeiras para versão, campos compostos, ciclos de chaves estrangeiras, cadastros sem uso, referências da Fase 0 para os módulos, cadastros de janela de vigência que outras entidades referenciam e alvos alternativos ("A ou B"). Foram lidos só os Markdown; os Word não entram.

### 2. Resumo

| Verificação | Resultado |
|---|---|
| Domínios usados em Cad_Classe_Sistema e não definidos no enum | 0 de 117 usados |
| Domínios definidos no enum e nunca usados por um campo | 4 (area_rh); 2 são achados (R-1, R-2) e 2 são uso por referência genérica ou texto (R-3 e nota 4.1) |
| Campo de referência a domínio sem o rótulo "domínio =" | 1 (R-3) |
| Referências genéricas sem campo que diga o alvo | 1 de 29 (R-4) |
| Chaves estrangeiras apontando para a chave da versão | 0 |
| Campos de código declarados como número | 0 (3 contadores de inventário são números de verdade) |
| Campos compostos (lista em texto) | 0 |
| Ciclos de chaves estrangeiras | 4, todos com pelo menos uma ponta opcional (nenhum impede gravar) |
| Autorreferências (hierarquias) | 30 entidades |
| Entidades de janela de vigência referenciadas por outras | 11 (R-5) |
| Referências da Fase 0 para entidades de módulos | 15 (R-6) |
| Campos de referência com alvo alternativo ("A ou B") | 11 (R-7) |

### 3. Achados que pedem decisão

Nenhum bloqueia a implementação. Cada um traz uma recomendação; nada é alterado sem o seu "consolidar".

#### R-1. Domínio "outro" em Cad_Classe_Sistema.Dominio

A lista de domínios tem um valor literalmente chamado `outro`, entre `tipo_beneficio_rh` e `tipo_item_sped`. Nenhum campo o usa e nenhum texto o descreve; parece resíduo de edição. **Recomendação:** remover da lista.

**Aplicado (04/10/2026).** Valor `outro` removido de Cad_Classe_Sistema.Dominio (Fase 0 revisão 50).

#### R-2. Domínio natureza_conta sem uso

O domínio está na lista, mas Cad_Conta_Contabil.Natureza é uma enumeração inline (ativo, passivo, patrimonio_liquido, receita, despesa, custo, compensacao, outras), consolidada no Bloco 2. Nenhum campo referencia o domínio. **Recomendação:** remover da lista e manter a enumeração inline, que é a regra da Fase 0 para listas pequenas e fechadas. Migrar o campo para o domínio é possível, mas ficaria com dois lugares para o mesmo conjunto.

**Aplicado (04/10/2026).** Valor `natureza_conta` removido do mesmo enum; Cad_Conta_Contabil.Natureza continua enumeração inline.

#### R-3. Cad_Rh_Beneficio.ID_Tipo_Beneficio sem o rótulo de domínio

O tipo está escrito como `referência (Cad_Classe_Sistema, tipo_beneficio_rh)`, sem "domínio =", ao contrário dos outros 115 campos. A ferramenta que gera o modelo ER não mostra a condição por isso. **Recomendação:** acrescentar "domínio =" (só texto).

**Aplicado (04/10/2026), com diagnóstico corrigido.** O texto já dizia "domínio =" (estava na linha de baixo da célula). O defeito era de layout: a linha da tabela estava deslocada, resultado do renomear para ID_Tipo_Beneficio, e a leitura automática perdia o rótulo. A linha foi realinhada, e pelo mesmo motivo outras cinco linhas renomeadas na correção anterior (ID_Cargo_Comercial, ID_Papel_Comissionado em duas tabelas, ID_Tipo_Valor_Inicial, ID_Tipo_Componente e ID_Estado). Nenhum texto mudou.

#### R-4. Mov_Credito_Fiscal_Aplicacao.ID_Periodo_Apuracao

O campo está declarado como "referência genérica", mas não tem campo-tipo irmão e a descrição fala em "mês/ano de referência". Hoje ele não aponta para nada definido. Duas saídas: (a) tipo `competência`, com o nome Competencia; (b) referência a Cad_Periodo_Fechamento (empresa, bloco e competência), que já existe na Fase 0. **Recomendação:** (a), por ser o que a descrição diz; se o consumo precisar ficar preso ao período fechado, (b).

**Aplicado (04/10/2026).** Opção (a): o campo passa a Competencia, tipo competência (Contabilidade & Fiscal revisão 21).

#### R-5. Entidades de janela de vigência referenciadas por outras

A Fase 0, seção 2.2, diz que o cadastro mestre referenciado tem identidade e versão, e que o histórico ou associação com vigência não tem identidade, porque cada linha já é um período. Onze entidades com vigência (191 no total, das quais 90 são mestres) são referenciadas e ficaram só como janela:

| Entidade | Referenciada por |
|---|---|
| Cad_Empresa_Responsavel | Mov_Mit_Apuracao.ID_Empresa_Responsavel_Crc |
| Cad_Empresa_Socio | Mov_Distribuicao_Lucro_Socio.ID_Socio; Cad_Empresa_Beneficiario_Final.ID_Socio_Intermediario |
| Cad_Presuncao_Acrescimo | Cad_Presuncao_Acrescimo_Periodo.ID_Presuncao_Acrescimo |
| Cad_Regra_Imobiliaria | Cad_Empreendimento_Imobiliario.ID_Regra_Imobiliaria; Cad_Regra_Imobiliaria_Composicao.ID_Regra_Imobiliaria; Mov_Apuracao_Imobiliaria.ID_Regra_Imobiliaria; Cad_Locacao_Opcao.ID_Regra_Imobiliaria |
| Cad_Regra_Imobiliaria_Composicao | Mov_Apuracao_Imobiliaria_Item.ID_Regra_Imobiliaria_Composicao |
| Cad_Deducao_Imobiliaria_Fator | Mov_Empreendimento_Deducao.ID_Deducao_Fator |
| Mov_Rh_Processo_Trabalhista | Mov_Dctfweb_Declaracao.ID_Processo_Trabalhista; Mov_Rh_Processo_Trabalhista_Contrato.ID_Processo_Trabalhista; Mov_Rh_Processo_Trabalhista_Apuracao_Trabalhador.ID_Processo_Trabalhista |
| Cad_Rh_Pensao_Alimenticia | Mov_Rh_Processo_Trabalhista_Pensao.ID_Pensao; Cad_Rh_Pensao_Alimenticia.ID_Pensao_Origem |
| Mov_Processo_Juizo | Mov_Rh_Processo_Trabalhista.ID_Juizo_Decisao; Mov_Processo_Juizo.ID_Juizo_Anterior; Mov_Processo_Pericia.ID_Juizo |
| Mov_Processo_Prognostico | Mov_Apuracao_Decisao_Risco.ID_Prognostico |
| Mov_Processo_Suspensao | Mov_Apuracao_Irpj_Csll.ID_Processo_Suspensao; Mov_Apuracao_Decisao_Risco.ID_Processo_Suspensao; Mov_Reinf_Suspensao.ID_Processo_Suspensao; Mov_Mit_Suspensao.ID_Processo_Suspensao (+8) |

Quatro delas são movimentações (Mov_), em que cada linha é um evento e a referência a uma linha específica é o esperado. Em Cad_Regra_Imobiliaria e Cad_Regra_Imobiliaria_Composicao o desenho diz de propósito que a composição herda a vigência da regra. **Recomendação:** aceitar as onze e registrar a exceção na seção 2.2 da Fase 0 ("janela referenciada pelas filhas, resolvida pelo período da própria filha"). A alternativa é promover as sete Cad_ a mestre (identidade e versão), o que cria 7 tabelas físicas a mais e exige decidir qual versão cada filha referencia.

**Aplicado (04/10/2026).** Exceção registrada na Fase 0, seção 2.2 (revisão 50). Nenhuma entidade promovida.

#### R-6. Fase 0 referencia módulos

Há 15 referências da Fase 0 para entidades de outros módulos (Folha & RH, Jurídico, Contabilidade & Fiscal e Gestão de Contratos); 6 são obrigatórias:

| Entidade da Fase 0 | Campo | Aponta para | Módulo | Obrigatória |
|---|---|---|---|---|
| Cad_Participante_Historico_Cargo | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Cargo | ID_Cargo | Cad_Rh_Cargo | Folha & RH | sim |
| Cad_Participante_Historico_Departamento | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Filial | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Salario | ID_Vinculo | Cad_Vinculo_Emprego | Folha & RH | sim |
| Cad_Participante_Historico_Salario | ID_Step_Tabela_Salarial | Cad_Rh_Tabela_Salarial_Step | Folha & RH | não |
| Cad_Produto_Servico | ID_Cprb_Atividade | Cad_Cprb_Atividade | Contabilidade & Fiscal | não |
| Cad_Habilitacao_Regime_Especial | ID_Contrato | Cad_Gestao_Contrato | Gestão de Contratos | não |
| Cad_Filial | ID_Categoria_Sindical_Padrao | Cad_Rh_Categoria_Sindical | Folha & RH | não |
| Cad_Empresa_Responsavel | ID_Ato_Societario | Mov_Ato_Societario | Jurídico | não |
| Cad_Empresa_Responsavel | ID_Procuracao | Cad_Procuracao | Jurídico | não |
| Cad_Empresa_Socio | ID_Ato_Societario | Mov_Ato_Societario | Jurídico | não |
| Mov_Pre_Cadastro_Conversao | ID_Vaga_Candidato | Mov_Rh_Vaga_Candidato | Folha & RH | não |
| Cad_Documento_Retencao | ID_Processo | Cad_Processo | Jurídico | não |
| Cad_Obra | ID_Contrato | Cad_Gestao_Contrato | Gestão de Contratos | sim |

Não é erro, mas a Fase 0 não pode ser entregue sozinha e completa: as cinco entidades com referência obrigatória (Cad_Participante_Historico_Cargo, _Departamento, _Filial, _Salario e Cad_Obra) só podem existir junto com Folha & RH e Gestão de Contratos. O plano de implementação (documento 31) as coloca fisicamente nessas ondas, sem mudar o dicionário. **Recomendação:** manter no dicionário e tratar no plano.

**Aplicado (04/10/2026).** Sem mudança no dicionário; tratado no documento 31.

#### R-7. Campos com alvo alternativo

Onze campos apontam para uma entre duas entidades: ID_Proponente (Mov_Cotacao_Proposta) e ID_Solicitante (Mov_Cotacao_Venda), para Cad_Participante ou Cad_Pre_Cadastro; e ID_Valor, em nove entidades de Produção, para Cad_Dimensao_Contabil_Valor ou Cad_Area_Producao. Um banco relacional não faz chave estrangeira para duas tabelas na mesma coluna. **Recomendação** (muda o dicionário, só com o seu "consolidar"): duas colunas opcionais, cada uma com a sua chave estrangeira, e uma regra de que exatamente uma é preenchida. Até lá, o DDL do documento 31 cria esses onze campos sem chave estrangeira.

**Aplicado (04/10/2026), com solução mais simples que a recomendada.** A análise ao aplicar mostrou que a premissa estava errada. (a) ID_Proponente (Compras revisão 20) e ID_Solicitante (CRM & Vendas revisão 16) já têm o campo-tipo irmão e já eram descritos como o padrão de referência genérica da Fase 0; passam a ser declarados como referência genérica, sem mudar a estrutura. (b) Os nove ID_Valor de Produção (revisão 14) não tinham dois alvos: Cad_Area_Producao é extensão de Cad_Dimensao_Contabil_Valor e as duas compartilham a chave primária, e em todos os nove campos o valor é uma área; o tipo passa a referência (Cad_Area_Producao). A proposta de duas colunas com uma só preenchida não foi necessária.

### 4. Verificações sem achado

#### 4.1. Domínios

Dos 118 domínios do enum, 117 são usados por algum campo de referência; nenhum campo usa um domínio que não esteja no enum. `area_rh` não tem campo próprio porque é usado como valor de restrição em Cad_Usuario_Escopo, por referência genérica (Fase 0, seção 13), e como classificador de área na régua de aprovação.

#### 4.2. Ciclos de chaves estrangeiras

| Ciclo | Ponta opcional |
|---|---|
| Cad_Vinculo_Emprego, Mov_Rh_Ficha_Evento | Cad_Vinculo_Emprego.ID_Evento_Ficha_Origem_Obito |
| Cad_Equipamento, Mov_Nota_Fiscal_Saida_Item, Mov_Ordem_Servico, Mov_Ordem_Servico_Item | Mov_Nota_Fiscal_Saida_Item.ID_Ordem_Servico_Item |
| Mov_Processo_Andamento, Mov_Processo_Juizo, Mov_Processo_Pericia | Mov_Processo_Juizo.ID_Andamento_Origem; Mov_Processo_Andamento.ID_Pericia; Mov_Processo_Pericia.ID_Juizo |
| Mov_Gestao_Contrato_Entregavel, Mov_Gestao_Contrato_Medicao | Mov_Gestao_Contrato_Medicao.ID_Entregavel; Mov_Gestao_Contrato_Entregavel.ID_Medicao |

Em todos os ciclos dá para gravar um registro de cada vez, sem que um exija o outro já existir. Cad_Equipamento exige a nota de saída que o vendeu porque, pelo desenho, a unidade só nasce depois da venda.

#### 4.3. Outros

Autorreferências em 30 entidades (hierarquias de contas, participantes, classificação de mercadoria, dimensões, processos e outras). Nenhum campo de código é numérico. Nenhuma lista em texto separada por vírgula.

### 5. Informativos

**Enumerações repetidas.** 25 conjuntos de valores aparecem em mais de uma entidade. O maior é o tipo de sucessão (desmembramento, fusão, incorporação, novo_código), em 9 tabelas de sucessão. Seguem a regra da Fase 0 (listas pequenas e fechadas ficam inline); a regra de Alberto de não repetir cadastro vale para cadastros, não para listas de 3 a 6 valores. Nada a fazer; só não esquecer de mudar todas se um conjunto mudar.

**Cadastros sem nenhuma referência de entrada.** 126 entidades Cad_ não são referenciadas por outra; 101 são tabelas filhas, histórico ou versão (nascem de um pai e ninguém mais as referencia) e 25 são cadastros independentes, lidos pelo motor de regras ou por rotinas: Cad_Feriado, Cad_NCM_Imposto_Seletivo, Cad_Motor_Aprendizado_Parametro, Cad_Permissao, Cad_Banda_Aging, Cad_Redutor_Base_Dere, Cad_Obrigacao_Acessoria, Cad_Percentual_Presuncao, Cad_Redutor_Social_Imobiliario, Cad_Empreendimento_Parceiro, Cad_Contribuinte_Reinf, Cad_Rh_Politica_Retencao_Candidato, Cad_Rh_Parametro_Irrf, Cad_Rh_Escala, Cad_Rh_Politica_Ferias, Cad_Rh_Empregador_Esocial, Cad_Rh_Estabelecimento_Esocial, Cad_Rh_Lotacao_Terceiros, Cad_Vinculo_Lotacao, Cad_Vinculo_Horario_Contratual, Cad_Rh_Plano_Acao_Equidade, Cad_Rh_Salario_Minimo, Cad_Rh_Limite_Renda_Dependente_Irrf, Cad_Distribuicao_Lucro_Parametro, Cad_Lgpd_Parametro. São parâmetros e cadastros de consulta; nenhuma parece esquecida.

**Números do índice mestre antigo.** Duas diferenças de 1 continuam sem explicação (Contabilidade & Fiscal → Motores Transversais, 176 contra 177; Cad_Classe_Sistema referenciada 120 vezes contra 121) e os 28 campos de referência genérica contra os 21 do índice antigo, cujo critério não consegui reconstituir. Não afetam o modelo.

**Diagramas (P-19).** Os diagramas deste pacote foram feitos em Graphviz (imagens PNG) e não em Mermaid. Se a preferência da pendência P-19 for Mermaid, o gerador é trocado sem tocar no dicionário.
