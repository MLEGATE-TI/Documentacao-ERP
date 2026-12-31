# Consolidação da Revisão 94 — Documento 352

*Mlegate · ERP · Dicionário de dados · 23/12/2026*

*Você escreveu «seguir as recomendacoes e consolidar» (D-N944).*

# 1. Resumo

A **revisão 94** aplica o documento 351: a nota técnica 2025.002 v1.61 da NF-e e os 14 eventos novos da NT 2026.011.

| Medida | Revisão 93 | Revisão 94 | Diferença |
|---|---|---|---|
| Entidades | 1.421 | **1.423** | +2 |
| Campos | 16.782 | **16.810** | +28 |
| Campos de referência (FK) | 4.286 | **4.292** | +6 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 412 | **412** | 0 |
| Tabelas físicas | 1.715 | **1.717** | +2 |
| Chaves únicas no banco | 784 | **786** | +2 |
| Travas de vigência | 470 | **470**, em 465 tabelas | 0 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **2.954 conferências, todas certas**.
- **Carga:** as rejeições, os eventos e as regras foram gravados numa cópia do banco, sem erro.
- **SQL Server:** continua sem execução. O script só foi gerado.

# 2. O que entrou

| Assunto | O que mudou |
|------------|---------------------------------------|
| **Adiantamento** | Vai no item da nota, até 99 notas por item. O cabeçalho deixa de ser usado |
| **Perda em estoque** | A perda registrada no estoque monta a nota de débito 07. O Fiscal confere e libera |
| **Recusa parcial** | Nota de débito 09, nova, emitida por quem recebeu |
| **Venda de máquina usada** | Redução da base também no IBS, a partir de 2029. A CBS já existia |
| **PIS e Cofins** | A nota de 01/01/2027 em diante sai sem eles, menos nas operações de 2026 ainda tributadas |
| **Produtor rural** | Cinco tipos de contranota |
| **Zona Franca** | Número do demonstrativo de produto internado |
| **IMEI, RENAVAM e número de série** | Tabela própria, até 500 números por item |
| **Eventos** | 14 tipos novos, com as datas de produção: 18/01/2027 e 05/04/2027 |

As regras NF1 a NF10 estão no arquivo 10, anexo 70.

# 3. O que ficou diferente da proposta

- **Dois campos a mais, para a Q351-3.** Uma marca no tipo de movimento do estoque diz que ele é perda. E o item da nota aponta para o movimento, para a mesma perda não virar duas notas.
- **Seis regras a mais lidas.** O documento 351 dizia 139 regras criadas ou alteradas; são **145**. As seis que faltavam não mudam o desenho.

# 4. Correções na carga da NF-e

- **Valor total com os tributos novos:** obrigatório em produção desde 26/04/2027, e não 01/01/2027.
- **Venda a não contribuinte:** entra o CST 61, e o CST 02 na exceção que depende de cada Estado.
- **70 linhas de rejeição** (58 códigos, por modelo) e **212 regras**, no lugar das 193.
- **Nomes oficiais** dos tipos de nota de débito e de crédito.

# 5. Provisório, a rever

- **CST 61:** pus início em 14/12/2026, a data da versão que li. A regra pode ser mais antiga.
- **Classificação dos eventos** (categoria e efeito): leitura minha.
- **Notas de compra da perda:** o ERP sugere as compras mais recentes do produto. A nota técnica não diz qual critério usar, e o Fiscal pode trocar.

# 6. O pacote para a equipe

O arquivo **DDL-Revisao94.zip** traz os scripts do banco e a pasta nova **carga_nfe**, com as quatro planilhas de carga. A calculadora da folha e a carga da Dirbi seguem iguais.

# 7. O que ficou para depois

- **Meu lado:** conferir o resto dos dois regulamentos novos do IBS e da CBS (Q347-7). Depois, os trabalhadores sem vínculo e a segurança do trabalho.
- **Contador:** ver se houve em 2026 algum caso que pedia evento, como perda de mercadoria ou crédito presumido (documento 351, seção 5). E a planilha da Dirbi.
- **Equipe:** os dois manuais do Split Payment, a tabela oficial de alíquotas da CBS e o `teste_vigencia_sqlserver.sql` num banco de teste.
- **Nenhuma nota nem evento foi gerado ou enviado.**
