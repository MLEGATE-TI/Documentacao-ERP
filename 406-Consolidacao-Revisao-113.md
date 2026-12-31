# Consolidação da Revisão 113 — Documento 406

*Mlegate · ERP · Dicionário de dados · 30/12/2026*

*Você escreveu «seguir recomendações e consolidar. Verificar o manual e notas» (D-N1028).*

# 1. Resumo

A **revisão 113** aplica o documento 405: as cargas da auditoria universal e os avisos da EFD-ICMS/IPI. Antes de aplicar, conferi o Guia Prático, o FAQ e as notas técnicas da EFD.

| Medida | Revisão 112 | Revisão 113 | Diferença |
|---|---|---|---|
| Entidades | 1.832 | **1.832** | +1 e −1 |
| Campos | 21.567 | **21.575** | +8 |
| Campos de referência (FK) | 5.455 | **5.454** | −1 |
| Entidades mestres | 294 | **293** | −1 |
| Domínios | 433 | **433** | 0 |
| Tabelas físicas | 2.126 | **2.125** | −1 |

# 2. O que a verificação mudou

| **Achado** | **Efeito** |
|--------------------------------------------------|----------------------------------------|
| A nota técnica confirma a **tabela 5.3** com 10 caracteres | Mudança mantida. Responde a **C180 e a C181** do contador |
| O **FAQ 7.9 retirou** a orientação do valor bruto e manda perguntar ao Estado | O ERP segue no bruto. Pergunta nova ao contador: **C421** |
| O indicador de benefício é obrigatório nos ajustes desde janeiro de 2027 | Mais **dois avisos** |
| Saiu a regra da conta de gás no C500, mas sem a lista dos códigos | Regra escrita. O mapa do gás segue vazio |

# 3. O que entrou

- **Avisos:** 22, no catálogo `Cad_Aviso_Motor`. Só avisam; a empresa liga a justificativa se quiser.
- **Rastreio:** 1.766 ligações.
- **Transmissões:** 43 famílias e 287 traduções.
- **Baixa de título:** a conta bancária.
- **Tabela 5.3:** passa a `Cad_Icms_Codigo_Ajuste`. Sai a entidade que a guardava.

# 4. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.084 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Ligações do rastreio no PostgreSQL | **1.737 de 1.737** |
| Avisos no PostgreSQL | **50 de 50** |
| Classes em C# | 2.125, iguais ao banco |
| Login | 32 certos, sem o banco |
| Cargas novas | 25.506 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 5. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| Recarregar a tabela 5.3 (3.376 linhas) no lugar novo | Equipe |
| Rever o português dos textos do rastreio | Equipe |
| Rodar as consultas dos avisos no SQL Server e no Oracle | Equipe |
| Valor bruto na EFD-ICMS/IPI, por Estado (C421) | Contador |
| Lista dos códigos da conta de gás | Ninguém publicou ainda |

# 6. O pacote para a equipe

O **DDL-Revisao113.zip** substitui os anteriores. Traz as pastas `carga_auditoria_efd` e `avisos_efd_icms`. **Apagar a pasta `Gerado` antes de copiar**, porque duas classes saíram.

# 7. O que vem depois

**Próximo passo, já aprovado (Q405-6):** os outros 35 avisos registrados: ECD (20), cartão (3), bônus da CSLL (3) e multas (9). Depois, a agenda da produção.

- **31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo, com o indicador de benefício nos ajustes.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** receita de dezembro de quem entra no Simples, e a Dirbi de novembro.
