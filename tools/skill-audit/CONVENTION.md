# Convenção: comando específico de ferramenta, sem perder o ganho

Um comando de cliente (`/tc init`, `/ar:loop`, `/cs:decide`) costuma ser um
atalho bom: encapsula vários passos, já traz os argumentos certos e poupa o
agente de reconstruir a chamada. O problema nunca foi usá-lo — foi **depender**
dele em silêncio, porque o hub é carregado por Claude Code, Codex, Kimi, Qwen e
Gemini pela mesma pasta, e onde o comando não está registrado o agente segue a
instrução, nada acontece e ele reporta sucesso.

A convenção abaixo mantém o atalho e remove a dependência.

## O estado de hoje, medido

Antes de propor qualquer coisa, os fatos levantados em 2026-12-29:

| Fato | Medição |
|---|---|
| Referências a comando nos `SKILL.md` do hub | **753**, em 174 comandos distintos |
| Pastas `commands/` dentro de `skills/` | **0** |
| Pastas `commands/` instaladas em `.claude/`, `.codex/`, `.agents/`, `.qwen/` | **0** (a pasta nem existe) |
| Pastas `commands/` no upstream, nunca portadas | 67 |

Ou seja: **nenhum desses comandos está disponível em cliente nenhum hoje**, nem
no Claude Code. O ganho não está sendo perdido por falta de condicional; ele
nunca foi ligado.

Pior, por família:

| Família | Ocorrências no hub | No upstream | Scripts que a sustentam |
|---|---|---|---|
| `/cs:` | **407** | **0** | nenhum (`lpbc_c-level-agents` não tem script) |
| `/ar:` | 59 | 0 | 3 (`lpbc_autoresearch-agent`) |
| `/hub:` | 55 | 0 | 6 (`lpbc_agenthub`) |
| `/si:` | 44 | 53 | nenhum |
| `/pw:` | 35 | 39 | nenhum |
| `/helm:` | 6 | 0 | 2 |
| `/tc` | 15 | — | 5 (`lpbc_tc-tracker`) |
| `/wiki-*` | — | — | 8 (`lpbc_llm-wiki`) |

`/cs:`, `/ar:`, `/hub:` e `/helm:` **só existem no hub**: a versão upstream
dessas mesmas skills não usa a forma com dois-pontos. No caso do `/helm:` dá
para ver a migração — o upstream já renomeou `/helm:create` para
`/helm-chart-builder create`. Então o hub carrega uma sintaxe que o upstream
abandonou, apontando para comandos que não existem nem lá nem aqui.

## A convenção

Todo ponto do `SKILL.md` que hoje manda rodar um comando passa a oferecer
**dois caminhos**, nesta ordem:

```markdown
**Portável (qualquer cliente):**

```bash
python3 scripts/tc_init.py --project <nome>
```

**Atalho, onde registrado:** `/tc init` — embrulha o mesmo script.
```

Três regras, e elas são o que separa a convenção de uma boa intenção:

1. **O portável vem primeiro e é completo.** Quem ler só a primeira linha
   consegue executar. O atalho é aceleração, nunca pré-requisito.
2. **O atalho diz "onde registrado"** — é essa expressão que o lint reconhece
   como declaração. Nomear o cliente (`no Claude Code`) também vale.
3. **Comando que não rodou não vira sucesso.** Se o cliente não tem o comando,
   o agente cai no portável; não relata o passo como feito.

### Quando não há script por trás

`/cs:`, `/si:` e `/pw:` não têm script: o comando embrulha um fluxo em prosa.
O portável então aponta a skill e o fluxo:

```markdown
**Portável (qualquer cliente):** carregue
[`lpbc_c-level-agents`](../lpbc_c-level-agents/SKILL.md) e siga a deliberação
em 6 fases da seção "Boardroom".

**Atalho, onde registrado:** `/cs:boardroom`.
```

## Como o lint valida

`check-tool-coupling.ps1` considera **declarada** a marca de comando que tiver,
na própria linha ou nas três anteriores, o nome de um cliente **ou** a expressão
`onde registrado` / `where registered` / `se registrado` / `if registered`.
Uma skill inteiramente convertida sai do status `CONFLITO`/`implicito` sem que
o comando seja removido — que é exatamente o objetivo.

```powershell
pwsh tools/skill-audit/check-tool-coupling.ps1 -Skill lpbc_tc-tracker -Detail
```

## Decisão ainda aberta

A convenção funciona com ou sem os comandos instalados. Mas o ganho só existe
de fato se o atalho existir em algum cliente, o que hoje não acontece. Duas
frentes, independentes:

- **Portar as 67 pastas `commands/`** do upstream para o hub, resolvendo antes
  a sintaxe: o hub escreve `/cs:decide`, e não há `decide.md` em lugar nenhum.
- **Aplicar a convenção** nos pontos onde hoje há comando, que é o que tira o
  risco de falha silenciosa agora.
