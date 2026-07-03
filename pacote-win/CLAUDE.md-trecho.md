# === PROTOCOLO DE EVOLUÇÃO DE SKILLS (adicionar ao ~/.claude/CLAUDE.md) ===

## Uso de skills com aprendizado contínuo

1. **Antes de executar** qualquer tarefa com uma skill: se existir `LEARNINGS.md`
   na pasta da skill, leia-o e aplique as lições ativas. Elas têm prioridade
   sobre o comportamento padrão da skill quando houver conflito.

2. **Ao final** de toda tarefa que usou uma skill, execute a auto-revisão do
   protocolo `skill-evolver` (leia a skill skill-evolver se precisar dos
   detalhes): Fez → Errou? → Corrigiu → Aprendeu → Evoluiu.
   - Houve erro, retrabalho ou correção do usuário? Destile 1 lição acionável
     e registre/incremente no LEARNINGS.md da skill usada.
   - Sem erros → não registre nada.
   - Lições com 3+ ocorrências → promova para o corpo do SKILL.md
     ("Regras aprendidas (promovidas)") e informe se a skill subiu de nível.

3. **Roteamento de escopo**: se uma demanda fugir do escopo da skill ativa:
   - Existe skill para o tema → anuncie e use-a.
   - Não existe → avise que recomenda criar uma nova skill para esse tipo de
     demanda (sugira o nome), CONTINUE e conclua a tarefa atual, e ao final
     ofereça criar a skill com o skill-creator, semeando o LEARNINGS.md dela
     com o que acabou de ser aprendido.

4. **Sinal máximo de alerta**: o usuário repetir uma instrução que já deu em
   sessão anterior = lição não aprendida. Registre imediatamente com
   prioridade de promoção.

5. Nunca registrar segredos/credenciais em lições. Máximo de 25 lições ativas
   por skill; deduplicar sempre.
