# Minutas das Políticas de Segurança — Documento 402

*Mlegate · 29/12/2026 · versão 2, de 30/12/2026. As tabelas entraram no ERP na revisão 112. **Os textos seguem minutas:** só valem depois de lidas com a norma na mão, aprovadas pela direção e comunicadas a todos. Onde está [ ], a Mlegate preenche.*

# 1. Escopo (cláusula 4.3)

O sistema de gestão da segurança da informação cobre o **desenvolvimento, a hospedagem e o suporte do ERP Mlegate**.

- **Entra:** as pessoas que desenvolvem e atendem, o código, os ambientes, os bancos dos clientes, as cópias e os fornecedores de hospedagem.
- **Fica fora:** os demais serviços da Mlegate, com a justificativa: [ ].
- **Local:** [endereço], trabalho remoto, e os servidores em [provedor e país].
- **Clima (emenda de 2024):** a direção avaliou e concluiu que importa para a escolha do local dos servidores, por enchente, calor e falta de energia. *(proposta minha)*

# 2. Política de segurança da informação (cláusula 5.2)

A Mlegate guarda dados fiscais, contábeis e de pessoas dos seus clientes. A direção se compromete a:

1. Proteger o **sigilo**, a **integridade** e a **disponibilidade** desses dados.
2. Cumprir a LGPD, os contratos e as normas que alcançam cada cliente.
3. Dar a cada pessoa **só o acesso de que precisa**, e registrar o que é feito.
4. Avaliar os riscos todo ano, e a cada mudança grande.
5. Avisar o cliente de um incidente em até **24 horas** da ciência. *(prazo sugerido; confirma na Q399-3)*
6. Melhorar sempre, corrigindo a causa de cada falha.

Quem descumpre responde conforme o contrato e a lei. A política é revista uma vez por ano.

Aprovada por: [ ]  Data: [ ]

# 3. Objetivos (cláusula 6.2)

| **Objetivo** | **Meta** | **Como se mede** | **Quem** |
|------------------------------|--------------------|------------------------------|----------|
| Serviço no ar | 99,5% no mês | Horas paradas | [ ] |
| Cópia que volta | 100% dos testes | Teste a cada três meses | [ ] |
| Falha crítica corrigida | Em 7 dias | Lista das bibliotecas | [ ] |
| Acesso revisado | A cada 6 meses | Rotina no ERP | [ ] |
| Pessoas treinadas | 100% ao ano | Registro de treinamento | [ ] |
| Secundário pronto | 4 horas para voltar | Ensaio a cada 6 meses | [ ] |

*As metas são sugestão minha. Só prometer ao cliente o que já foi medido.*

# 4. Método de risco (cláusulas 6.1.2 e 6.1.3)

1. Listar o que pode dar errado com o sigilo, a integridade ou a disponibilidade.
2. Dar nota de 1 a 5 à **probabilidade** e ao **impacto**. A nota do risco é a multiplicação.
3. **15 ou mais:** tratar, sem aceitar como está. **De 8 a 14:** tratar com prazo. **Abaixo de 8:** pode aceitar.
4. Cada risco tem um **dono**, que aprova o plano e aceita o que restar, com nome e data.
5. Comparar os controles escolhidos com os 93 da norma, para não esquecer nenhum.
6. Repetir todo ano, e quando mudar servidor, provedor ou lei.

# 5. Acesso e uso aceitável

- Uma pessoa, um usuário. Ninguém empresta senha.
- Segundo fator em tudo: e-mail, repositório, servidor e ERP.
- Senha no gerenciador da empresa. Nunca em planilha, mensagem ou código.
- Disco cifrado e bloqueio de tela em toda máquina.
- Dado de cliente **não sai** do ambiente do cliente: nem para notebook, nem para e-mail, nem para ferramenta de inteligência artificial sem contrato aprovado.
- Quem sai perde todos os acessos no mesmo dia.

# 6. Desenvolvimento seguro

1. Todo código entra pelo repositório, por pedido de mudança. **O outro programador revisa** antes de entrar.
2. Desenvolvimento, teste e produção são separados. Programador não grava em produção.
3. Teste usa **dado inventado**. Nunca cópia de cliente.
4. Senha e chave ficam no cofre. Uma busca automática recusa código com segredo.
5. A cada versão: testes automáticos, lista das bibliotecas e procura de falha conhecida.
6. O roteiro de requisitos é o **OWASP ASVS 5.0, nível 2**.
7. Toda mudança em produção tem pedido, teste, aprovação e como voltar atrás.
8. Teste de invasão antes do primeiro cliente e depois todo ano.

# 7. Fornecedores

- Antes de contratar hospedagem: certificado ISO 27001 com a região usada, país dos dados e subcontratados.
- No contrato: aviso de incidente em até 24 horas, devolução e destruição dos dados, direito de receber o relatório de auditoria, e as cláusulas da ANPD quando o país exigir.
- Revisão do fornecedor uma vez por ano.

# 8. Incidentes

1. **Relatar:** qualquer suspeita, na hora, para [canal único].
2. **Conter:** isolar o servidor ou a conta, sem apagar prova.
3. **Avisar o cliente** em até 24 horas. Ele, como controlador, avisa a ANPD e as pessoas em **três dias úteis**, se houver risco relevante.
4. **Corrigir** e voltar.
5. **Aprender:** causa, correção e conferência, registradas no ERP.

Um ensaio por ano. Contatos: responsável [ ], jurídico [ ], provedor [ ], CERT.br.

# 9. Continuidade

- Perda máxima de **15 minutos** de dados e volta em **4 horas**. *(Q400-4)*
- Queda do principal: uma pessoa decide, outra libera a chave, e o secundário assume.
- Antes de emitir nota pelo secundário, conferir a numeração com o fisco.
- Ensaio a cada seis meses, com o tempo medido.

# 10. Pessoas

- Termo de confidencialidade antes do primeiro acesso.
- Treinamento na entrada e todo ano, com registro.
- Consequência do descumprimento escrita e conhecida de todos. O jurídico trabalhista confere.

# 11. Cópia de segurança

A política completa está no **documento 403**. Em uma frase: três cópias, cifradas, a cada 15 minutos, com uma que ninguém apaga, e restauração testada a cada três meses.

# 12. Privacidade (ISO 27701 e LGPD)

**Papéis.** Para os dados dos clientes, a Mlegate é **operadora**. Para os dos seus empregados e usuários, é **controladora**. Encarregado: [ ].

**O que entra no contrato com o cliente** *(o jurídico escreve o texto final)*

1. A Mlegate trata os dados **só** para prestar o serviço, conforme as ordens do cliente.
2. Não usa os dados para propaganda, estatística própria nem treino de inteligência artificial.
3. Avisa quando uma ordem parecer contrária à lei.
4. Avisa um incidente em até 24 horas.
5. Informa os fornecedores que tratam os dados, e avisa trinta dias antes de trocar. O cliente pode se opor.
6. Informa o país onde os dados ficam. Fora do Brasil, só com autorização.
7. Avisa pedido de autoridade, quando a lei deixar, e só entrega o que for obrigatório.
8. Ajuda o cliente a atender as pessoas e a ANPD.
9. No fim, devolve os dados e apaga tudo em noventa dias, com declaração.
10. O cliente pode pedir o relatório de auditoria.

**Aviso de privacidade da Mlegate, em português simples:** que dados pega, para quê, com que base na lei, com quem divide, em que país ficam, por quanto tempo, que direitos a pessoa tem e como falar com o encarregado.

**Relatório de impacto:** fazer antes de ligar o servidor fora do Brasil, e em cada tratamento novo de dado sensível.
