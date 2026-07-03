# === PROTOCOLO DE EVOLUÇÃO DE SKILLS (adicionar ao ~/.codex/AGENTS.md ou AGENTS.md do repositório) ===

## Skills evolutivas

Este ambiente usa "skills": pastas em `./skills/` (ou `~/.codex/skills/`), cada
uma com um `SKILL.md` (instruções do domínio) e um `LEARNINGS.md` (lições
aprendidas por uso). O Codex não carrega skills automaticamente, então:

1. **Seleção**: ao receber uma tarefa, verifique em `skills/` se existe uma
   skill cujo nome/descrição cubra o tema. Se existir, leia o SKILL.md e o
   LEARNINGS.md dela ANTES de executar. Lições ativas do LEARNINGS.md têm
   prioridade sobre o comportamento padrão.

2. **Ciclo de aprendizado (fim de tarefa)**: Fez → Errou? → Corrigiu →
   Aprendeu → Evoluiu.
   - Se houve erro, retrabalho ou correção do usuário: destile UMA regra
     acionável ("Sempre/Nunca X quando Y, porque Z", máx. 3 linhas) e
     registre no LEARNINGS.md da skill usada. Se lição equivalente já
     existir, incremente o campo `hits` em vez de duplicar.
   - hits >= 3 → mova a lição para a seção "Regras aprendidas (promovidas)"
     do SKILL.md e atualize o painel de nível do LEARNINGS.md
     (Júnior 0–4, Pleno 5–14, Sênior 15–29, Especialista 30+ regras promovidas).
   - Sem erros → não registre nada.
   - Candidatas sem hit há 45 dias → mover para a seção "Arquivo".
   - Máximo 25 lições ativas por skill. Nunca registrar segredos.

3. **Roteamento**: demanda fora do escopo da skill ativa?
   - Existe outra skill em `skills/` para o tema → anuncie e use-a.
   - Não existe → recomende criar uma skill nova (sugira o nome), conclua a
     tarefa atual mesmo assim e, ao final, ofereça criar a pasta da nova
     skill com SKILL.md + LEARNINGS.md semeado com o que foi aprendido.

4. Usuário repetiu uma instrução já dada antes = lição não aprendida:
   registre imediatamente.

Observação: mantenha `skills/` versionado no git para que Claude Code e Codex
compartilhem o MESMO conhecimento (fonte única de verdade).
