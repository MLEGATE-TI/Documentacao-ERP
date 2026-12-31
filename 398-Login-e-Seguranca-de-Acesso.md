# Login e Segurança de Acesso — Documento 398

*Mlegate · ERP · 29/12/2026 · versão 3 (**aplicada na revisão 112**; documento 404)*

*A versão 2 traz três correções vindas da conferência com as normas (documento 399): senha guardada com mais força, código de recuperação maior e proteção contra quem trava a conta de outro.*

# 1. Por que agora

**O dicionário não tinha senha, segundo fator nem sessão.** Ele dizia que isso ficava «fora», na aplicação. É a primeira coisa que os dois programadores vão construir, e todos os módulos dependem dela.

A proposta traz **15 tabelas**, 8 campos no que já existe e 22 regras. Para aplicar, responda à seção 9 e escreva **«consolidar»**.

# 2. Como a pessoa entra

| **Forma** | **Como é** | **Quem usa** |
|------------------------|------------------------------------------|------------------------|
| **Passkey** (recomendada) | Digital, rosto ou PIN do aparelho, sem senha | Todos |
| **Senha e aplicativo de código** | O código de seis números que muda a cada 30 segundos | Quem não tem passkey |
| **Login único** | A conta Microsoft ou Google da empresa | Cliente que já tem uma |
| **Certificado digital** | O e-CPF | Órgão público e quem preferir |

- **SMS e e-mail não valem como segundo fator.** A [norma americana de senhas](https://pages.nist.gov/800-63-4/sp800-63b/authenticators), de referência no mundo, proíbe o e-mail e restringe o SMS.
- **O gov.br só atende órgão público.** Cliente privado [não pode usar](https://www.gov.br/governodigital/pt-br/estrategias-e-governanca-digital/transformacao-digital/servico-de-integracao-aos-produtos-de-identidade-digital-gov.br).

# 3. A senha

| **Antes se exigia** | **O que a norma diz hoje** | **No ERP** |
|----------------------------|----------------------------------|------------------------------|
| Maiúscula, número e símbolo | Não exigir | Não exige |
| Trocar a cada 90 dias | Só trocar se vazou | Não vence |
| 8 letras | 15 sozinha, 8 com segundo fator | Igual à norma |
| Pergunta secreta | Proibida | Não existe |

**Exemplos:** «cavalo azul na serra» passa. «Senha@123» não passa, porque é curta. «mlegate do coração azul» não passa, porque tem o nome da empresa.

**Erros:** cinco seguidos bloqueiam por cinco minutos. Cem erros sem nenhum acesso no meio **desativam** a senha, e a pessoa recupera por outro caminho. Num ataque sem parar, isso leva cerca de uma hora e meia. Quem entra por passkey ou de aparelho confiável não é barrado pelos erros dos outros.

**Tudo é parâmetro.** O cliente que quiser senha com prazo preenche um campo.

# 4. O dia a dia

| **Situação** | **O que o ERP faz** |
|----------------------------|--------------------------------------------------|
| **Desligado na folha** | Perde o acesso na data e hora do desligamento, sem alguém lembrar |
| **Perdeu o celular** | Usa um dos dez códigos que guardou. Cada um vale uma vez |
| **Aparelho novo ou senha trocada** | Avisa a pessoa por e-mail |
| **Ficou parado** | Sai depois de 60 minutos, ou 15 no administrador |
| **Mesma pessoa cria o fornecedor e aprova o pagamento** | Avisa. São 9 pares prontos, e o cliente muda |
| **Fora do horário** | Avisa ou impede, se o cliente quiser. Nasce desligado |
| **Suporte da Mlegate** | Só entra com autorização do cliente, com prazo e só para ler |
| **Outro sistema** | Entra com chave própria, com validade, e nunca com a senha de uma pessoa |
| **Login único caiu** | Há uma conta de emergência. Cada uso avisa os administradores |

# 5. O que a lei pede

- **Marco Civil** ([Lei 12.965/2014, art. 15](https://planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm)): quem oferece aplicação na internet guarda os registros de acesso por **seis meses**, em sigilo. Vale para o ERP na nuvem e para os portais. No ERP instalado só dentro da empresa, entendo que não obriga (leitura minha). O padrão é 190 dias, e depois o ERP apaga.
- **[Decreto 8.771/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm), art. 13:** controle e registro de quem acessa os dados, com autenticação dupla como exemplo.
- **Órgão público** ([Decreto 10.540/2020, art. 11](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/decreto/d10540.htm)): CPF e senha ou certificado, termo assinado, autorização da chefia. Usuário genérico é proibido.
- **ANPD:** o guia de segurança recomenda dois fatores e proibição de conta compartilhada. É recomendação, e não obrigação.

# 6. Para os programadores

**Usem o ASP.NET Core Identity, com as nossas tabelas no lugar das dele.** Ninguém escreve criptografia. O código da ligação está pronto e testado (`Mlegate.Erp.Acesso`), e entra no pacote quando você aprovar.

| **Interface do Identity** | **Tabela** |
|----------------------------------------|----------------------------------------|
| Pessoa, e-mail e selo | `Cad_Usuario` |
| Senha e bloqueio | `Cad_Usuario_Senha` |
| Aplicativo de código | `Cad_Usuario_Fator` |
| Passkey | `Cad_Usuario_Fator` e `Cad_Usuario_Fator_Passkey` |
| Códigos de recuperação | `Cad_Usuario_Codigo_Recuperacao` |
| Login único | `Cad_Usuario_Login_Unico` |

**Sete cuidados que a prova mostrou:**

1. O padrão da Microsoft exige seis letras com símbolo. Precisa ser **trocado** pelo nosso conferente.
2. O contador de erros dele zera a cada bloqueio. O total, que desativa a senha, fica por nossa conta.
3. O modelo pronto **não conta** o erro de senha para o bloqueio. É preciso ligar.
4. Ele não impede usar o mesmo código do aplicativo duas vezes. O nosso impede.
5. O código de recuperação dele tem 10 letras. O nosso tem 24, como a OWASP pede.
6. A passkey é presa ao **endereço**. Cada cliente precisa do endereço próprio desde o primeiro dia. Mudar depois apaga as passkeys.
7. A senha dele é embaralhada 100 mil vezes. A nossa, 220 mil.

# 7. O que foi testado

| **Teste** | **Resultado** |
|----------------------------------------|------------------------------------|
| Dicionário numa cópia | 1.809 entidades e 21.278 campos, sem erro de estrutura |
| Gravação no PostgreSQL | **3.997 certos, 0 com falha** |
| Login de verdade no ASP.NET Core 10 | **32 certos, 0 com falha** |
| Classes em C# | 2.103, iguais ao banco |
| SQL Server e Oracle | Só a escrita: 0 erros. Não foram executados |

O teste do login achou um erro no meu desenho, já corrigido: o contador da passkey não cabia no campo.

**Não testei:** passkey com aparelho e navegador reais, Microsoft, Google, gov.br e certificado. A ligação com o Entity Framework ainda não roda aqui, porque falta liberar o acesso ao `api.nuget.org`.

**Não li:** o texto da LGPD nesta rodada, a versão final do guia da ANPD (li a de julho de 2021, em parte) e o fim da página da Microsoft sobre passkey.

# 8. Correção no pacote da revisão 111

Nas revisões 110 e 111, as classes em C# saíram **dentro de uma pasta repetida**. O erro foi meu. Compila, mas quem gerasse de novo teria as classes em dobro. O **DDL-Revisao111-v2.zip** corrige. Os scripts do banco não mudaram. Quem já copiou apaga a pasta `Gerado` antes.

# 9. Perguntas

| **Nº** | **Pergunta** | **Recomendação** |
|----------------|--------------------------------|--------------------------------|
| **Q398-1** | Segundo fator obrigatório para todos os usuários internos? | **Aprovada em 30/12/2026.** **Sim.** No portal do cliente, só nos perfis que o cliente escolher |
| **Q398-2** | Senha sem prazo de validade, com campo para quem quiser prazo? | **Aprovada em 30/12/2026.** **Sim** |
| **Q398-3** | Desligado na folha perde o acesso na hora, sozinho? | **Aprovada em 30/12/2026.** **Sim** |
| **Q398-4** | Suporte da Mlegate só entra com autorização do cliente e prazo? | **Aprovada em 30/12/2026.** **Sim** |
| **Q398-5** | A mesma pessoa em funções que se fiscalizam: avisar ou impedir? | **Aprovada em 30/12/2026.** **Avisar.** Empresa pequena não tem gente para separar tudo. O cliente pode mudar para impedir |
| **Q398-6** | Login único com Microsoft e Google entra na primeira versão? | **Aprovada em 30/12/2026.** **Não.** As tabelas ficam prontas, e se programa quando um cliente pedir |
| **Q398-7** | Cada cliente com endereço próprio desde o início, como cliente.seudominio.com.br? | **Aprovada em 30/12/2026.** **Sim.** O domínio ainda não foi escolhido (30/12/2026). Precisa existir **antes** de cadastrar a primeira passkey, porque ela vale só nele |
