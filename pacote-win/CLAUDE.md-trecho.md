# === PROTOCOLO DE EVOLUÇÃO DE SKILLS (adicionar ao ~/.claude/CLAUDE.md) ===

## Uso de skills com aprendizado contínuo

As skills ficam em `./skills`, no caminho indicado por `AI_SKILLS_HOME`, ou na
junction de usuário `$env:USERPROFILE\.claude\skills`. O hub deve ser
versionado no git para que a equipe compartilhe as evoluções.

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

6. **Comandos do usuário**:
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

7. Após registrar ou promover lições, faça commit no hub com mensagem curta em
   en-US.
