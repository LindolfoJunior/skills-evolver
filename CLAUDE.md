# CLAUDE.md — Regras do hub compartilhado de skills

Este repositório é a fonte versionada das skills da equipe. Regras globais de
cada máquina podem apontar para este hub, mas o conhecimento compartilhado vive
em `./skills`.

## Idioma

Comunicação com o usuário em **pt-BR**. Código, identificadores, configs e
mensagens de commit em **en-US**.

## Skills — fonte única compartilhada

As skills ficam na pasta `skills/` deste repositório. Em instalações locais,
Claude Code e Codex podem apontar suas pastas de usuário para este mesmo hub via
junction/symlink:

- Claude Code: `$env:USERPROFILE\.claude\skills`
- Codex: `$env:USERPROFILE\.codex\skills`

Para clones fora da raiz padrão, defina `AI_SKILLS_HOME` apontando diretamente
para a pasta `skills` do clone.

## Inventário de skills

O catálogo de todas as skills do hub — categorizado por tipo, com skill,
arquivo principal (`skills/<pasta>/SKILL.md`) e objetivo de cada uma — vive em
`docs/skills-inventory/` (`skills_catalog.html` interativo, mais
`skills_inventory.md`, `.csv` e `.json`).

**Regra obrigatória:** sempre que uma skill nova for promovida ao hub (nova
pasta com `SKILL.md` adicionada em `./skills/`), ou uma skill existente for
removida ou renomeada, atualize os quatro arquivos de
`docs/skills-inventory/` antes de concluir a tarefa — liste as pastas de
`skills/*/SKILL.md`, extraia `name`/`description` do frontmatter, condense o
objetivo em pt-BR, classifique na categoria de tipo já usada no inventário (ou
crie uma nova categoria só se nenhuma existente couber) e regrave os quatro
arquivos mantendo a mesma estrutura. Não deixe o inventário desatualizado —
ele é a fonte de consulta rápida de "o que existe no hub".

# === PROTOCOLO DE EVOLUÇÃO DE SKILLS ===

1. **Antes de executar**: ao usar uma skill, se existir `LEARNINGS.md` na
   pasta dela, leia-o e aplique as lições ativas. Elas têm prioridade sobre o
   comportamento padrão da skill quando houver conflito.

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

3. **Roteamento**: demanda fora do escopo da skill ativa?
   - Existe outra skill no hub para o tema → anuncie e use-a.
   - Não existe → recomende criar uma skill nova (sugira o nome), conclua a
     tarefa atual mesmo assim e, ao final, ofereça criar a pasta da nova
     skill com SKILL.md + LEARNINGS.md semeado com o que foi aprendido.

4. **Sinal máximo de alerta**: o usuário repetir uma instrução já dada em
   sessão anterior = lição não aprendida. Registre imediatamente com
   prioridade de promoção.

5. **Higiene**: nunca registrar segredos/credenciais em lições. Máximo de 25
   lições ativas por skill; deduplicar sempre.

6. **Comandos do usuário**:
   - "status das skills" = executar em PowerShell EXATAMENTE:

     ```powershell
     $RepoRoot = git rev-parse --show-toplevel 2>$null
     $SkillsRoot = if ($env:AI_SKILLS_HOME) { $env:AI_SKILLS_HOME } elseif ($RepoRoot -and (Test-Path (Join-Path $RepoRoot 'skills'))) { Join-Path $RepoRoot 'skills' } elseif (Test-Path (Join-Path (Get-Location) 'skills')) { Join-Path (Get-Location) 'skills' } else { Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Sistemas\AI\skills' }
     Get-ChildItem -Path (Join-Path $SkillsRoot '*\LEARNINGS.md')
     ```

     Para cada arquivo encontrado, ler a linha que começa com `Nível:` e
     reportar nível, lições ativas e última evolução. Se o comando não retornar
     nada, REPORTAR a discrepância, mostrar o comando executado e o
     `$SkillsRoot` resolvido — NUNCA concluir que não há lições sem confirmar
     com o comando acima.
   - "consolide a skill X" = curadoria: dedup, promover maduras (hits >= 3),
     arquivar mortas, reescrever confusas.
   - "aprenda com isso" = registrar imediatamente a lição do erro/correção
     mais recente na skill pertinente.

7. **Versionamento**: este hub é um repositório git. Após registrar ou
   promover lições, faça commit com mensagem curta em en-US
   (ex.: `react-expert: promote L-001 session state`).
