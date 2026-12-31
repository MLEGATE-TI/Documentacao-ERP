# Preparo para as Certificações ISO 27001 e ISO 27701 — Documento 401

*Mlegate · ERP · 29/12/2026 · versão 3, de 30/12/2026 (**aplicada na revisão 112**; documento 404). As minutas estão no documento 402 e a política de cópia de segurança, no 403.*

*A versão 2 inclui a **ISO 27701, de privacidade**, na mesma certificação (Q401-4).*

# 1. Resposta

**Dá para deixar tudo pronto, mas o certificado é da Mlegate, e não do software.** A ISO 27001 certifica a **gestão da segurança** de uma empresa, dentro de um escopo. O escopo proposto é: **«desenvolvimento, hospedagem e suporte do ERP Mlegate»**. O cliente vê o certificado e o nome do ERP nele.

**O certificado só sai com o sistema funcionando.** O auditor pede prova de que as rotinas acontecem. Por isso o desenho entra agora, e a auditoria vem depois dos primeiros meses de operação.

**Situação dos 93 controles:** **37 desenhados** no ERP, **45 que a Mlegate precisa fazer**, **10 que vêm do contrato** com o provedor e **1 que não se aplica**. **Nenhum está em operação**, porque o programa ainda não existe.

**ISO 27701, de privacidade:** são 78 controles, e **29 repetem os da ISO 27001**. Sobram **49 novos: 36 já desenhados** e **13 a fazer**, quase todos de contrato e de aviso (seção 6.5). Vale fazer as duas juntas: a gestão, a auditoria interna e a análise da direção são as mesmas.

# 2. As normas em vigor

- Vale a edição de **2022**, com a **emenda de 2024**, que manda decidir se a mudança do clima importa para a empresa. A de 2013 deixou de valer em 31/10/2025.
- [Não há edição nova](https://www.glocalinsight.com/resources/iso-27001-revision/) em andamento, segundo fonte de dezembro de 2026.
- O certificado vale **três anos**, com auditoria todo ano.
- A **ISO 27701** vale na edição de **2025**, que [se certifica com ou sem a 27001](https://sterling-grc.com/standards/iso-27701/annex-a/).
- **Não li nenhuma das duas**, que são pagas. Usei fontes secundárias. **É preciso comprar a 27001 e a 27701**, e, de apoio, a 27002, antes de fechar os documentos. Não achei se a 27701 de 2025 já saiu em português pela ABNT.

# 3. O caminho

| **Etapa** | **O que se faz** | **Quando** |
|----------------|--------------------------------------------|------------------------------|
| **1. Base** | Comprar a norma, nomear o responsável, aprovar escopo e política | Agora |
| **2. Risco** | Aprovar o método, dar nota aos riscos, escolher os controles | Agora |
| **3. Construir com segurança** | Repositório, revisão, ambientes separados, teste de segurança | Desde a primeira linha de código |
| **4. Operar** | Rotinas rodando, com prova guardada | Do primeiro cliente em diante |
| **5. Conferir** | Auditoria interna e análise da direção | Depois de uns três meses de operação (estimativa minha) |
| **6. Certificar** | Auditoria em duas fases: documentos e prática | Em seguida |

Uma fonte estima [de 6 a 12 meses](https://certificacaoiso.com.br/requisitos-da-iso-27001/) de implantação em empresa pequena. Não achei custo confiável para o Brasil: pedir cotação a três certificadoras acreditadas pelo Inmetro. A lista do Inmetro não abriu na minha leitura.

# 4. Documentos que a norma exige

| **Cláusula** | **Documento ou registro** | **Situação** |
|----------------|--------------------------------------------|----------------------------------------|
| 4.3 | Escopo | Minuta no 402 |
| 5.2 | Política de segurança | Minuta no 402 |
| 6.1.2 e 6.1.3 | Método de avaliar e tratar risco | Minuta no 402 |
| 6.1.3 d | Declaração de aplicabilidade | **Pronta**, na seção 6, para a direção aprovar |
| 6.1.3 e | Plano de tratamento | Começo na seção 5 |
| 6.2 | Objetivos | Minuta no 402 |
| 7.2 | Prova de competência | Falta: currículo e treinamento |
| 8.1, 8.2 e 8.3 | Registros da operação e dos riscos | Tabelas prontas no ERP |
| 9.1 | Medições | Tabelas prontas no ERP |
| 9.2 | Auditoria interna | Tabela pronta. Falta fazer |
| 9.3 | Análise da direção | Tabela pronta. Falta fazer |
| 10.2 | Falhas e correções | Tabela pronta no ERP |

**No ERP:** quatro tabelas novas guardam os controles, os riscos, a ligação entre eles e os registros. O cliente que quiser se certificar também usa.

# 5. Primeiros riscos

Nota = probabilidade vezes impacto, de 1 a 25. As notas são minhas, para a direção rever.

| **Risco** | **Nota** | **Tratamento** |
|------------------------------------------------------------|----------|--------------------------------------------------|
| Só dois programadores: um sai, e ninguém conhece a parte dele | **20** | Revisão cruzada e documentação de cada entrega |
| Senha ou chave escrita no código | **16** | Cofre de segredos e busca automática no repositório |
| Servidor principal único quebra | **16** | Secundário, ensaiado a cada seis meses |
| Cópia que não volta quando precisa | **15** | Restaurar a cada três meses |
| Programa de resgate cifra o servidor e as cópias | **15** | Cópia que ninguém do servidor consegue apagar |
| Falha conhecida numa biblioteca | **12** | Lista das bibliotecas; crítica corrigida em 7 dias |
| Funcionário vê dado de cliente sem precisar | **12** | Acesso com autorização, prazo e registro |
| Dado real usado em teste | **12** | Só dado inventado |
| Licença do SQL Server irregular | **12** | Cotar antes de oferecer o serviço |
| Um cliente vê dado de outro | **10** | Um banco, um login e uma chave por cliente |
| Provedor de fora obrigado a entregar dado | **8** | Chave no Brasil, em outra empresa |
| Notebook perdido | **8** | Disco cifrado e segundo fator |

# 6. Os 93 controles

Títulos resumidos por mim: o texto da norma é protegido. A numeração foi conferida no [quadro da ANAB](https://blog.ansi.org/anab/iso-iec-27001-2013-2022-comparison/).

## 6.1. Organização (37)

| **Nº** | **Controle** | **De quem** | **Situação** | **Onde está ou o que falta** |
|--------|------------------------------|--------------|------------------|----------------------------------------|
| 5.1 | Políticas de segurança | Mlegate | **Falta fazer** | Minuta no documento 402 |
| 5.2 | Papéis e responsabilidades | Mlegate | **Falta fazer** | Nomear quem responde pela segurança |
| 5.3 | Funções separadas | Programa | Desenhado | Cad\_Segregacao\_Funcao; SA17 |
| 5.4 | Deveres da direção | Mlegate | **Falta fazer** | Aprovar a política e os recursos |
| 5.5 | Contato com autoridades | Mlegate | **Falta fazer** | Lista: ANPD, polícia, CERT.br |
| 5.6 | Contato com grupos de segurança | Mlegate | **Falta fazer** | Assinar os avisos do CERT.br e dos fornecedores |
| 5.7 | Inteligência de ameaças | Mlegate | **Falta fazer** | Leitura mensal dos avisos |
| 5.8 | Segurança nos projetos | Mlegate | **Falta fazer** | Ponto fixo de cada entrega |
| 5.9 | Inventário de ativos | Mlegate | **Falta fazer** | Servidores, máquinas, contas e programas |
| 5.10 | Uso aceitável | Mlegate | **Falta fazer** | Minuta no documento 402 |
| 5.11 | Devolução de ativos | Mlegate | **Falta fazer** | Lista de saída de pessoa |
| 5.12 | Classificação da informação | Programa | Desenhado | Cad\_Nivel\_Protecao |
| 5.13 | Rótulo da informação | Programa | Desenhado | Cad\_Campo\_Protecao |
| 5.14 | Transferência de informação | Programa | Desenhado | SA25; Cad\_Conexao\_Rede |
| 5.15 | Controle de acesso | Programa | Desenhado | Fase 0, seções 13 e 84 |
| 5.16 | Gestão de identidade | Programa | Desenhado | SA16; Cad\_Usuario |
| 5.17 | Informação de autenticação | Programa | Desenhado | SA2, SA3 e SA23 |
| 5.18 | Direitos de acesso | Programa | Desenhado | Rotina revisao\_acesso, a cada seis meses |
| 5.19 | Segurança com fornecedores | Mlegate | **Falta fazer** | Minuta no documento 402 |
| 5.20 | Segurança no contrato do fornecedor | Mlegate | **Falta fazer** | Cláusulas da ANPD e da ISO no contrato |
| 5.21 | Cadeia de fornecimento de tecnologia | Programa | Desenhado | SA47: lista das bibliotecas |
| 5.22 | Acompanhar o fornecedor | Mlegate | **Falta fazer** | Revisão anual do provedor |
| 5.23 | Serviços em nuvem | Programa | Desenhado | HO1 a HO13 |
| 5.24 | Preparo para incidente | Mlegate | **Falta fazer** | Plano e contatos; ensaio anual |
| 5.25 | Avaliar o evento | Programa | Desenhado | Mov\_Lgpd\_Incidente |
| 5.26 | Responder ao incidente | Programa | Desenhado | SA35; Mov\_Lgpd\_Incidente |
| 5.27 | Aprender com o incidente | Programa | Desenhado | Mov\_Sgsi\_Registro |
| 5.28 | Coleta de provas | Programa | Desenhado | Trilha que não se altera (seção 43) |
| 5.29 | Segurança durante a parada | Programa | Desenhado | HO3 e HO5 |
| 5.30 | Continuidade da tecnologia | Programa | Desenhado | Cad\_Hospedagem; ensaio a cada seis meses |
| 5.31 | Requisitos legais e de contrato | Mlegate | **Falta fazer** | Lista das leis; base nos documentos 399 e 400 |
| 5.32 | Propriedade intelectual | Mlegate | **Falta fazer** | Licença de cada programa usado; HO12 |
| 5.33 | Proteção de registros | Programa | Desenhado | Cad\_Documento\_Classe: prazo e norma |
| 5.34 | Privacidade e dado pessoal | Programa | Desenhado | Módulo 21, LGPD |
| 5.35 | Revisão independente | Mlegate | **Falta fazer** | Auditoria interna por quem não fez |
| 5.36 | Cumprimento das políticas | Mlegate | **Falta fazer** | Conferência semestral |
| 5.37 | Procedimentos escritos | Mlegate | **Falta fazer** | Instalar, atualizar, copiar, restaurar, trocar de servidor |

## 6.2. Pessoas (8)

| **Nº** | **Controle** | **De quem** | **Situação** | **Onde está ou o que falta** |
|--------|------------------------------|--------------|------------------|----------------------------------------|
| 6.1 | Verificação antes de contratar | Mlegate | **Falta fazer** | Conforme a função e a lei |
| 6.2 | Termos do contrato de trabalho | Mlegate | **Falta fazer** | Cláusula de segurança |
| 6.3 | Treinamento | Mlegate | **Falta fazer** | Na entrada e todo ano, com registro |
| 6.4 | Processo disciplinar | Mlegate | **Falta fazer** | Escrito e conhecido |
| 6.5 | Saída ou mudança de função | Programa | Desenhado | SA14: acesso cai no desligamento |
| 6.6 | Termo de confidencialidade | Mlegate | **Falta fazer** | Todos, inclusive terceiros |
| 6.7 | Trabalho remoto | Mlegate | **Falta fazer** | Máquina da empresa, disco cifrado |
| 6.8 | Relato de evento | Mlegate | **Falta fazer** | Um canal só, conhecido de todos |

## 6.3. Local físico (14)

| **Nº** | **Controle** | **De quem** | **Situação** | **Onde está ou o que falta** |
|--------|------------------------------|--------------|------------------|----------------------------------------|
| 7.1 | Perímetro físico | Provedor | Vem do contrato | Certificado do provedor |
| 7.2 | Entrada física | Provedor | Vem do contrato | Certificado do provedor |
| 7.3 | Escritórios e salas | Mlegate | **Falta fazer** | Escritório da Mlegate |
| 7.4 | Vigilância física | Provedor | Vem do contrato | Certificado do provedor |
| 7.5 | Ameaça externa e do ambiente | Provedor | Vem do contrato | Certificado do provedor |
| 7.6 | Trabalho em área segura | Provedor | Vem do contrato | Certificado do provedor |
| 7.7 | Mesa e tela limpas | Mlegate | **Falta fazer** | Bloqueio de tela |
| 7.8 | Posição e proteção do equipamento | Provedor | Vem do contrato | Certificado do provedor |
| 7.9 | Equipamento fora da empresa | Mlegate | **Falta fazer** | Notebook cifrado |
| 7.10 | Mídia de armazenamento | Mlegate | **Falta fazer** | HO13: destruição com prova |
| 7.11 | Energia e utilidades | Provedor | Vem do contrato | Certificado do provedor |
| 7.12 | Cabeamento | Provedor | Vem do contrato | Certificado do provedor |
| 7.13 | Manutenção do equipamento | Provedor | Vem do contrato | Contrato do servidor físico |
| 7.14 | Descarte ou reuso | Provedor | Vem do contrato | HO13: destruição com prova |

## 6.4. Tecnologia (34)

| **Nº** | **Controle** | **De quem** | **Situação** | **Onde está ou o que falta** |
|--------|------------------------------|--------------|------------------|----------------------------------------|
| 8.1 | Aparelho do usuário | Mlegate | **Falta fazer** | Máquinas dos programadores |
| 8.2 | Acesso privilegiado | Programa | Desenhado | SA28 e SA34: quatro acessos ao banco |
| 8.3 | Restrição de acesso | Programa | Desenhado | Cad\_Perfil\_Campo; SA42 |
| 8.4 | Acesso ao código-fonte | Mlegate | **Falta fazer** | Repositório com segundo fator |
| 8.5 | Autenticação segura | Programa | Desenhado | SA1 a SA13 |
| 8.6 | Capacidade | Programa | Desenhado | SA45; medir o uso do servidor |
| 8.7 | Proteção contra programa malicioso | Programa | Desenhado | SA43 no ERP; falta nas máquinas |
| 8.8 | Falhas técnicas conhecidas | Programa | Desenhado | SA47; rotina varredura\_falhas |
| 8.9 | Configuração | Mlegate | **Falta fazer** | Padrão escrito do servidor |
| 8.10 | Eliminação de informação | Programa | Desenhado | erp\_guarda; prazos de guarda |
| 8.11 | Mascaramento | Programa | Desenhado | Cad\_Dado\_Sensivel |
| 8.12 | Vazamento de dado | Programa | Desenhado | SA30, SA41 e SA44 |
| 8.13 | Cópia de segurança | Programa | Desenhado | Documento 403; CS1 a CS14 |
| 8.14 | Redundância | Programa | Desenhado | HO1 a HO8 |
| 8.15 | Registro de eventos | Programa | Desenhado | Seção 43; Mov\_Falha\_Sistema |
| 8.16 | Monitoramento | Mlegate | **Falta fazer** | Alerta e quem olha |
| 8.17 | Relógio certo | Programa | Desenhado | Hora do servidor, em UTC; falta a fonte |
| 8.18 | Programas utilitários privilegiados | Mlegate | **Falta fazer** | Lista e registro de uso |
| 8.19 | Instalar programa em produção | Programa | Desenhado | DbUp; só o instalador usa erp\_dono |
| 8.20 | Segurança de rede | Mlegate | **Falta fazer** | Barreira do servidor; banco fora da internet |
| 8.21 | Serviços de rede | Mlegate | **Falta fazer** | Contrato e configuração |
| 8.22 | Redes separadas | Mlegate | **Falta fazer** | Produção, teste e escritório |
| 8.23 | Filtro de navegação | Mlegate | **Falta fazer** | Máquinas da empresa |
| 8.24 | Criptografia | Programa | Desenhado | SA24 a SA27; Cad\_Uso\_Criptografia |
| 8.25 | Desenvolvimento seguro | Mlegate | **Falta fazer** | Minuta no documento 402 |
| 8.26 | Requisitos de segurança do programa | Programa | Desenhado | SA1 a SA50 e OWASP ASVS |
| 8.27 | Arquitetura segura | Programa | Desenhado | Documentos 399 e 400 |
| 8.28 | Programação segura | Mlegate | **Falta fazer** | Regra escrita e revisão pelo outro programador |
| 8.29 | Teste de segurança | Programa | Desenhado | Testes de permissão e de login; falta o de invasão |
| 8.30 | Desenvolvimento por terceiro | Mlegate | Não se aplica | Não há terceiro hoje; confirmar |
| 8.31 | Ambientes separados | Mlegate | **Falta fazer** | Desenvolvimento, teste e produção |
| 8.32 | Mudanças | Mlegate | **Falta fazer** | Pedido, revisão, teste, aprovação e volta atrás |
| 8.33 | Dado de teste | Mlegate | **Falta fazer** | Dado inventado; nunca cópia de cliente |
| 8.34 | Proteção durante a auditoria | Mlegate | **Falta fazer** | Auditor só lê |

## 6.5. Privacidade: os 49 controles novos da ISO 27701

A Mlegate tem dois papéis. É **controladora** dos dados dos seus empregados e usuários, e **operadora** dos dados dos clientes. Títulos traduzidos e resumidos por mim, do [quadro da Modulos](https://docs.modulos.ai/frameworks/iso-27701/annexes).

**Como controladora (31)**

| **Nº** | **Controle** | **De quem** | **Situação** | **Onde está ou o que falta** |
|--------------|----------------------------|--------------|----------------|------------------------------------|
| A.1.2.2 | Finalidade definida e escrita | Programa | Desenhado | Cad\_Lgpd\_Tratamento.Finalidade |
| A.1.2.3 | Base legal | Programa | Desenhado | Cad\_Lgpd\_Tratamento |
| A.1.2.4 | Quando e como pedir consentimento | Programa | Desenhado | Mov\_Lgpd\_Consentimento |
| A.1.2.5 | Obter e guardar o consentimento | Programa | Desenhado | Mov\_Lgpd\_Consentimento |
| A.1.2.6 | Avaliação de impacto | Mlegate | **Falta fazer** | O campo existe; falta fazer o relatório |
| A.1.2.7 | Contrato com quem trata o dado | Mlegate | **Falta fazer** | Contrato com cada fornecedor |
| A.1.2.8 | Controlador conjunto | Programa | Desenhado | ID\_Participante\_Controlador\_Conjunto |
| A.1.2.9 | Registro dos tratamentos | Mlegate | **Falta fazer** | A tabela existe; falta preencher o da Mlegate |
| A.1.3.2 | Deveres com a pessoa | Programa | Desenhado | Módulo 21, LGPD |
| A.1.3.3 | Que informação dar | Mlegate | **Falta fazer** | Aviso de privacidade; minuta no 402 |
| A.1.3.4 | Dar a informação | Mlegate | **Falta fazer** | Publicar o aviso |
| A.1.3.5 | Mudar ou retirar o consentimento | Programa | Desenhado | Data\_Revogacao |
| A.1.3.6 | Opor-se ao tratamento | Programa | Desenhado | Mov\_Lgpd\_Solicitacao\_Titular |
| A.1.3.7 | Ver, corrigir ou apagar | Programa | Desenhado | Mov\_Lgpd\_Solicitacao\_Titular |
| A.1.3.8 | Avisar os terceiros da mudança | Programa | Desenhado | Mov\_Lgpd\_Compartilhamento diz a quem avisar |
| A.1.3.9 | Entregar cópia do dado | Programa | Desenhado | Direito de acesso e portabilidade |
| A.1.3.10 | Atender os pedidos | Programa | Desenhado | Prazo calculado na solicitação |
| A.1.3.11 | Decisão automática | Programa | Desenhado | Decisao\_Automatizada; PP7 |
| A.1.4.2 | Coletar só o necessário | Programa | Desenhado | Campo opcional por padrão |
| A.1.4.3 | Tratar só o necessário | Programa | Desenhado | Perfis e níveis de proteção |
| A.1.4.4 | Dado certo e atual | Programa | Desenhado | Vigência e trilha |
| A.1.4.5 | Metas de redução | Mlegate | **Falta fazer** | Meta escrita |
| A.1.4.6 | Anonimizar ou apagar no fim | Programa | Desenhado | Mov\_Lgpd\_Eliminacao |
| A.1.4.7 | Arquivo temporário | Programa | Desenhado | PP5 |
| A.1.4.8 | Prazo de guarda | Programa | Desenhado | Prazo\_Retencao\_Meses |
| A.1.4.9 | Descarte | Programa | Desenhado | erp\_guarda; HO13 |
| A.1.4.10 | Envio protegido | Programa | Desenhado | SA25 |
| A.1.5.2 | Base para mandar a outro país | Programa | Desenhado | Mecanismo\_Transferencia |
| A.1.5.3 | Países permitidos | Programa | Desenhado | Cad\_Pais\_Hospedagem |
| A.1.5.4 | Registro das transferências | Programa | Desenhado | Cad\_Hospedagem |
| A.1.5.5 | Registro do que se entregou a terceiro | Programa | Desenhado | Mov\_Lgpd\_Compartilhamento |

**Como operadora (18)**

| **Nº** | **Controle** | **De quem** | **Situação** | **Onde está ou o que falta** |
|--------------|----------------------------|--------------|----------------|------------------------------------|
| A.2.2.2 | Contrato com o cliente | Mlegate | **Falta fazer** | Cláusulas de proteção de dados |
| A.2.2.3 | Tratar só para o que o cliente mandou | Mlegate | **Falta fazer** | PP1; escrever no contrato |
| A.2.2.4 | Sem propaganda com o dado | Mlegate | **Falta fazer** | PP2; escrever no contrato |
| A.2.2.5 | Avisar ordem contrária à lei | Mlegate | **Falta fazer** | PP3; quem avisa e como |
| A.2.2.6 | Ajudar o cliente a cumprir | Programa | Desenhado | O ERP atende pedido, incidente e registro |
| A.2.2.7 | Registro do que se trata | Programa | Desenhado | ID\_Participante\_Controlador |
| A.2.3.2 | Meios para o cliente atender a pessoa | Programa | Desenhado | Mov\_Lgpd\_Solicitacao\_Titular |
| A.2.4.2 | Arquivo temporário | Programa | Desenhado | PP5 |
| A.2.4.3 | Devolver ou apagar no fim | Mlegate | **Falta fazer** | PP6; escrever no contrato |
| A.2.4.4 | Envio protegido | Programa | Desenhado | SA25 |
| A.2.5.2 | Base para mandar a outro país | Programa | Desenhado | HO2 e HO4 |
| A.2.5.3 | Países permitidos | Programa | Desenhado | Cad\_Pais\_Hospedagem |
| A.2.5.4 | Registro do que se entregou a terceiro | Programa | Desenhado | Mov\_Lgpd\_Compartilhamento |
| A.2.5.5 | Avisar pedido de autoridade | Programa | Desenhado | Mov\_Lgpd\_Pedido\_Autoridade |
| A.2.5.6 | Só entregar se for obrigatório | Mlegate | **Falta fazer** | Quem decide e com que jurídico |
| A.2.5.7 | Informar os subcontratados | Programa | Desenhado | Cad\_Lgpd\_Suboperador |
| A.2.5.8 | Contratar subcontratado | Mlegate | **Falta fazer** | Contrato com os mesmos deveres |
| A.2.5.9 | Troca de subcontratado | Programa | Desenhado | PP4; Data\_Aviso\_Clientes |

**Os outros 29 (A.3.3 a A.3.31)** são os mesmos da seção 6, com cuidado extra de privacidade: 5.1, 5.2, 5.12, 5.13, 5.14, 5.16, 5.18, 5.20, 5.24, 5.26, 5.31, 5.33, 5.35, 5.36, 6.3, 6.6, 7.7, 7.10, 7.14, 8.1, 8.5, 8.13, 8.15, 8.24, 8.25, 8.26, 8.27, 8.30, 8.33.

# 7. O que fazer primeiro

1. **Comprar as normas** e escolher quem responde pela segurança.
2. **Repositório de código** com segundo fator, e revisão de um programador pelo outro em toda entrega.
3. **Três ambientes separados:** desenvolvimento, teste e produção. Nunca com dado real fora da produção.
4. **Termo de confidencialidade** de todos, inclusive terceiros.
5. **Contrato do servidor:** pedir o certificado ISO 27001 do provedor e a destruição do disco na devolução.

6. **Contrato com o cliente:** cláusulas de proteção de dados, lista de fornecedores e o que acontece no fim. Base no documento 402, seção 12.
7. **Registro de tratamento** da própria Mlegate, com o relatório de impacto da hospedagem fora do Brasil.

Esses sete custam pouco agora e muito depois: o auditor pede a prova desde o começo.

# 8. O que foi testado

Dicionário numa cópia: 1.832 entidades, 21.567 campos. Gravação no PostgreSQL: **4.073 certos, 0 com falha**. Permissões: **143 certos, 0 com falha**. O registro da gestão não pode ser apagado pelo ERP.

# 9. Perguntas

| **Nº** | **Pergunta** | **Recomendação** |
|----------------|--------------------------------|----------------------------------------|
| **Q401-1** | O escopo é «desenvolvimento, hospedagem e suporte do ERP Mlegate»? | **Aprovada em 30/12/2026.** **Sim.** Deixar fora a contabilidade e os outros serviços encurta a auditoria |
| **Q401-2** | Quem responde pela segurança? | **Aprovada em 30/12/2026.** Não ser um dos dois programadores. **Falta o nome:** registro você, até indicar outro |
| **Q401-3** | Quem faz a auditoria interna? | **Aprovada em 30/12/2026.** Gente **de fora**, contratada por alguns dias |
| **Q401-4** | Incluir também a [ISO 27701](https://en.wikipedia.org/wiki/ISO/IEC_27701), de privacidade? | **Respondida em 30/12/2026: incluir agora**, junto com a ISO 27001 |
