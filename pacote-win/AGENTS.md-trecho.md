# === PROTOCOLO DE EVOLUÇÃO DE SKILLS (adicionar ao ~/.codex/AGENTS.md ou AGENTS.md do repositório) ===

## Skills evolutivas

Este ambiente usa "skills": pastas em `./skills/`, no caminho indicado por
`AI_SKILLS_HOME`, ou na junction de usuário `~/.codex/skills`. Cada skill tem
um `SKILL.md` (instruções do domínio) e pode ter um `LEARNINGS.md` (lições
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
     (Júnior 0–50, Pleno 51–100, Sênior 101–200, Especialista 200+ regras promovidas).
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

5. **Comandos do usuário**:
   - "status das skills" = executar em PowerShell EXATAMENTE:

     ```powershell
     $RepoRoot = git rev-parse --show-toplevel 2>$null
     $SkillsRoot = if ($env:AI_SKILLS_HOME) { $env:AI_SKILLS_HOME } elseif ($RepoRoot -and (Test-Path (Join-Path $RepoRoot 'skills'))) { Join-Path $RepoRoot 'skills' } elseif (Test-Path (Join-Path (Get-Location) 'skills')) { Join-Path (Get-Location) 'skills' } else { Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Sistemas\AI\skills' }
     Get-ChildItem -Path (Join-Path $SkillsRoot '*\LEARNINGS.md')
     ```

     Para cada arquivo encontrado, ler a linha que começa com `Nível:` e
     reportar nível, lições ativas e última evolução. Se o comando não retornar
     nada, reporte a discrepância, mostre o comando executado e o `$SkillsRoot`
     resolvido — nunca conclua que não há lições sem confirmar com o comando
     acima.
   - "consolide a skill X" = curadoria: dedup, promover maduras (hits >= 3),
     arquivar mortas, reescrever confusas.
   - "aprenda com isso" = registrar imediatamente a lição do erro/correção
     mais recente na skill pertinente.

6. **Versionamento**: mantenha `skills/` versionado no git para que Claude Code
   e Codex compartilhem o MESMO conhecimento (fonte única de verdade). Após
   registrar ou promover lições, faça commit com mensagem curta em en-US.
