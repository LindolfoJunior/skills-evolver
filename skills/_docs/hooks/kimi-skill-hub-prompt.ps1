# Hook UserPromptSubmit: injeta lembrete de selecao de skills + ciclo evolver.
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$null = [Console]::In.ReadToEnd()

$context = @'
[hub-de-skills] Selecione as skills aplicáveis. Antes de usar cada skill, leia seu LEARNINGS.md e aplique as lições ativas. Ao concluir a tarefa, se houve erro, retrabalho ou correção do usuário, registre UMA regra acionável no LEARNINGS.md da skill usada; deduplique e promova com hits >= 3 conforme lpbc_skill-evolver. Sem erro, não registre lição. Faça a revisão no próprio turno, sem resposta adicional.
'@

$out = @{ hookSpecificOutput = @{ additionalContext = $context } }
[Console]::Out.Write(($out | ConvertTo-Json -Depth 5 -Compress))
exit 0
