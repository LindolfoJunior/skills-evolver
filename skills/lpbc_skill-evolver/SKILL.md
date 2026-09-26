---
name: lpbc_skill-evolver
description: Sistema de evolução contínua de skills (learning loop). Use esta skill SEMPRE que (1) uma tarefa que usou qualquer skill terminar, especialmente se houve erro corrigido, retrabalho ou correção do usuário; (2) o usuário disser "aprenda com isso", "registre essa lição", "não erre isso de novo", "evolua a skill", "suba de nível"; (3) uma demanda estiver fora do escopo da skill ativa e for preciso rotear para outra skill ou sugerir a criação de uma nova; (4) o usuário pedir o nível/status/relatório de uma skill. Deve ser consultada mesmo que o usuário não mencione "skill" explicitamente — o gatilho é qualquer ciclo de erro→correção durante o trabalho.
---

# Skill Evolver — Fez → Errou → Corrigiu → Aprendeu → Evoluiu

Esta skill transforma cada erro corrigido em conhecimento permanente dentro da skill que estava em uso. O objetivo: quanto mais uso, mais sênior a skill fica, e menos tokens são gastos repetindo os mesmos erros.

Princípio: **errar não é o problema; repetir o mesmo erro é.**

## Arquitetura

Cada skill evoluível ganha um arquivo `LEARNINGS.md` na sua pasta:

```
react-expert/
├── SKILL.md        ← conhecimento consolidado (regras promovidas vivem aqui)
└── LEARNINGS.md    ← lições em observação (candidatas e validadas)
```

O `SKILL.md` da skill deve conter, logo no início do corpo, a linha:

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Se essa linha não existir na skill que está sendo evoluída, adicione-a (copie a skill para local gravável se a original for somente leitura).

## O Ciclo (executar ao FINAL de toda tarefa que usou uma skill)

Ao concluir uma tarefa, faça esta auto-revisão em 5 passos:

1. **FEZ** — Qual skill estava ativa? O que foi entregue?
2. **ERROU?** — Houve erro? Considere erro: exceção/falha de build ou teste, correção feita pelo usuário, retrabalho, abordagem descartada, ou o usuário repetindo uma instrução já dada antes (sinal forte de lição não aprendida).
3. **CORRIGIU** — Qual foi a correção que funcionou? Seja específico (código, config, decisão).
4. **APRENDEU** — Destile a lição em UMA regra acionável e geral (não o caso específico). Formato: "Sempre/Nunca X quando Y, porque Z."
5. **EVOLUIU** — Registre em `LEARNINGS.md` conforme o ciclo de vida abaixo. Se a lição já existir, incremente o contador dela em vez de duplicar.

Se não houve nenhum erro na tarefa, não registre nada — silêncio é o comportamento correto. Não infle o arquivo com "lições" triviais.

## Ciclo de vida de uma lição (como a skill "sobe de nível")

Cada lição em `LEARNINGS.md` tem um status:

- 🟡 **Candidata** — registrada na primeira ocorrência. `hits: 1`.
- 🟢 **Validada** — a mesma lição foi útil/necessária de novo (`hits >= 2`) OU o usuário confirmou explicitamente.
- ⬆️ **Promovida** — lição validada com `hits >= 3` é MOVIDA do `LEARNINGS.md` para o corpo do `SKILL.md` da skill, numa seção `## Regras aprendidas (promovidas)`. Ela vira conhecimento permanente e sai da lista de observação.
- 🗑️ **Expirada** — candidata sem novo hit há mais de 45 dias, ou lição que se provou errada: mover para a seção `## Arquivo` no final do LEARNINGS.md (não apague, histórico importa).

### Regras de curadoria (anti-inchaço de tokens)

- Máximo de **25 lições ativas** por LEARNINGS.md. Ao passar disso, arquive as candidatas mais antigas sem hits recentes.
- **Deduplicar sempre**: antes de criar uma lição, procure uma equivalente e incremente `hits`.
- Lições devem ter no máximo **3 linhas**. Detalhes longos (snippets, configs) vão em `references/` da skill, com link.
- Nunca registre segredos, tokens, senhas ou dados de clientes nas lições.

## Sistema de níveis

O nível da skill é derivado do número de regras **promovidas** no SKILL.md:

| Nível | Regras promovidas |
|---|---|
| 🥉 Júnior | 0–50 |
| 🥈 Pleno | 51–100 |
| 🥇 Sênior | 101–200 |
| 🏆 Especialista | 200+ |

Mantenha uma linha de status logo após o título do LEARNINGS.md:
`Nível: Pleno (7 regras promovidas) · Lições ativas: 12 · Última evolução: 2026-07-03`

Quando uma skill subir de nível, informe ao usuário: "🎉 A skill react-expert subiu para Pleno."

## Roteamento de escopo (demanda fora da skill ativa)

Antes de executar qualquer sub-tarefa, verifique: **isso pertence ao escopo da skill ativa?**

Se NÃO pertence:

1. Procure na lista de skills disponíveis uma que cubra a demanda.
2. **Se existir** → informe ("isso é assunto da /sql-pro, vou usá-la") e use-a. Registre a troca; se o desvio para esse tema se repetir 3+ vezes a partir da mesma skill, sugira criar uma referência cruzada entre elas.
3. **Se NÃO existir** → NÃO pare o trabalho. Faça nesta ordem:
   a. Avise: "Não existe skill para [tema]. Recomendo criarmos uma skill `nome-sugerido` para esse tipo de demanda — quer que eu crie com o skill-creator depois de terminar?"
   b. Continue e conclua a tarefa atual normalmente.
   c. Ao final, se o usuário aceitou, use a skill `lpbc_skill-creator` para criar a nova skill, já semeando o LEARNINGS.md dela com o que foi aprendido nesta tarefa.

## Formato do LEARNINGS.md

Use o template em `references/LEARNINGS-template.md` (desta skill). Estrutura mínima:

```markdown
# Learnings — <nome-da-skill>
Nível: Júnior (0 regras promovidas) · Lições ativas: N · Última evolução: AAAA-MM-DD

## Lições ativas
### L-001 🟢 [hits: 2] [criada: 2026-07-03] [último hit: 2026-07-10]
Sempre persistir estado de sessão em storage antes de navegação/reload, porque
useState puro perde tudo; oferecer hook useSessionState como padrão.

## Arquivo
(lições expiradas ou invalidadas, com motivo)
```

## Comandos que o usuário pode usar

- **"status das skills"** → resolva o hub sem caminho absoluto de máquina e liste cada skill evoluível com nível, lições ativas e última evolução:

```powershell
$RepoRoot = git rev-parse --show-toplevel 2>$null
$SkillsRoot = if ($env:AI_SKILLS_HOME) { $env:AI_SKILLS_HOME } elseif ($RepoRoot -and (Test-Path (Join-Path $RepoRoot 'skills'))) { Join-Path $RepoRoot 'skills' } elseif (Test-Path (Join-Path (Get-Location) 'skills')) { Join-Path (Get-Location) 'skills' } else { Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Sistemas\AI\skills' }
Get-ChildItem -Path (Join-Path $SkillsRoot '*\LEARNINGS.md')
```

Se não retornar nada, reporte o `$SkillsRoot` resolvido e a discrepância; nunca conclua que não há lições a partir de uma busca falha.
- **"promova a lição X"** / **"essa lição está errada"** → promoção/invalidação manual (usuário sempre tem a palavra final).
- **"consolide a skill X"** → revisão geral: dedup, promoção das maduras, arquivamento das mortas, reescrita das confusas.

## Regra de ouro

O ciclo roda ao FINAL da tarefa, nunca no meio (não interrompa o trabalho para burocracia). Uma tarefa = no máximo 1–3 lições novas. Qualidade da destilação vale mais que quantidade.
