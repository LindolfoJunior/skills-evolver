# Instalação portátil do hub de skills

A pasta `skills/` é a fonte única. O instalador cria um link por skill no primeiro nível de Claude Code, Codex, Kimi Code e Qwen. Alterações em `SKILL.md` e `LEARNINGS.md` feitas por qualquer cliente chegam ao mesmo arquivo do hub.

## Preparação

Mantenha a pasta `skills/` inteira em um local permanente e gravável. Inclua `_docs/`, `escritorio-juridico/referencias/` e todos os `LEARNINGS.md`. Não mova essa pasta depois da instalação sem executar o instalador novamente. Instale PowerShell 7 para Linux/macOS; no Windows, PowerShell 5.1 ou 7 serve.

## Instalação com somente a pasta `skills/`

Abra o terminal na pasta que contém `skills/`.

Windows:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\skills\_docs\instalar.ps1
```

Linux/macOS:

```bash
pwsh -NoProfile -File ./skills/_docs/instalar.ps1
```

Para instalar apenas em um cliente, acrescente `-Clients Kimi` (ou `Claude`, `Codex`, `Qwen`). Para prévia, acrescente `-WhatIf`.

Para **vários** clientes de uma vez, não use `-File`: com ele o PowerShell entrega `Claude,Codex,Kimi` como uma única string e o `ValidateSet` recusa ("does not belong to the set"); separar por espaço também falha ("parâmetro posicional"). Use `-Command`, que interpreta a lista:

```powershell
pwsh -NoProfile -Command "& '<caminho>\skills\_docs\install-skills.ps1' -Clients Claude,Codex,Kimi -WhatIf"
```

Ou simplesmente omita `-Clients`, já que o padrão é instalar em todos. Em um clone completo do repositório, `scripts/setup-windows.ps1` e `scripts/install-skills.ps1` chamam o mesmo instalador portátil.

No Windows, o instalador define `AI_SKILLS_HOME` no perfil do usuário. Abra uma nova sessão para ler a variável. Em Linux/macOS, ele a define na execução e mostra o valor a persistir no perfil do shell.

## Arquivos de regras globais

Além das skills, o instalador liga o arquivo de regras globais de cada cliente
à sua fonte única em `global/` no hub:

| Cliente | Arquivo do cliente | Fonte no hub |
| --- | --- | --- |
| Claude | `~/.claude/CLAUDE.md` | `global/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` | `global/AGENTS.md` |
| Kimi | `~/.agents/AGENTS.md` | `global/AGENTS.md` |

Com isso, regra alterada no hub vale para todos os clientes sem recópia. Edite
sempre em `global/`, nunca na cópia instalada.

**Codex e Kimi compartilham a mesma fonte de propósito.** Nenhuma regra global
diverge entre os dois clientes: o que diverge é só o destino do link
(`~/.codex/AGENTS.md` contra `~/.agents/AGENTS.md` — repare que o Kimi lê de
`.agents`, embora suas skills fiquem em `.kimi-code/skills`) e a pasta de
skills, e ambos o instalador já resolve. Não existe `AGENTS_CODEX.md` nem
`AGENTS_KIMI.md`, e não convém criá-los: antes da unificação de 2026-12-28 cada
cliente tinha a sua cópia e elas divergiram em silêncio — a escala de níveis das
skills, por exemplo, chegou a valer `0–4/5–14/15–29/30+` numa cópia e
`0–50/51–100/101–200/201+` na outra. Se algum dia uma regra precisar valer só
para um cliente, escreva a condição dentro da própria regra em vez de duplicar o
arquivo.

Os dois arquivos de `global/` são o mesmo texto sob nomes diferentes: só variam
no título e na linha que cita o próprio nome. O instalador compara os dois a
cada execução, ignorando o nome do arquivo, e emite aviso se divergirem em mais
que isso.

O que o instalador faz com um arquivo que já existe no cliente:

- já é link para a fonte certa → mantém;
- é cópia idêntica à fonte → troca por link;
- é link para outro lugar → refaz;
- tem conteúdo diferente (editado à mão) → move para
  `<arquivo>.backup-<data>` antes de criar o link, e nunca o apaga.

No Windows, criar link simbólico de **arquivo** exige Modo de Desenvolvedor
ativo ou terminal elevado. Sem isso, o instalador grava uma cópia e emite
aviso: ela funciona, mas precisa de nova execução a cada mudança no hub. As
skills não têm essa limitação, pois usam junction de diretório. Em Linux e
macOS o link simbólico é criado sem privilégio adicional.

O Qwen recebe as skills, mas nenhum arquivo de regras: ele não está instalado
nesta máquina e o nome que lê não foi confirmado. Para ligá-lo, acrescente a
entrada em `$globalRuleFiles` no instalador apontando para `global/AGENTS.md`.

## Atualizações e conflitos

Execute novamente após acrescentar ou promover skills. Links existentes que já apontam ao hub são mantidos. Antes de trocar uma pasta real, o instalador compara arquivos e SHA-256: conteúdo local mais novo, diferente com data igual, ou ausente no hub vira conflito e é preservado. Uma pasta local antiga é movida para `skill-backups/<data>/` no perfil do cliente antes da criação do link. Se houver conflito, reconcilie-o no hub e rode o instalador novamente. O instalador não apaga o backup.

O Kimi recebe um hook `UserPromptSubmit` que lembra de ler o `LEARNINGS.md` e aplicar o evolver no próprio turno. O instalador salva cópia do `config.toml` antes de alterar os hooks antigos. Reinicie os clientes depois da instalação.

## Validação rápida

Confira que `~/.codex/skills/escritorio-juridico/SKILL.md` e `~/.kimi-code/skills/lpbc_skill-evolver/LEARNINGS.md` abrem. No Windows, substitua `~` pelo perfil do usuário. Os links devem apontar para a mesma pasta `skills/` preservada acima. O pacote jurídico inclui 1.551 especialidades em 22 áreas sob `escritorio-juridico/referencias/`.

Em iOS, o conteúdo usa caminhos relativos, mas esta instalação exige um ambiente com PowerShell e suporte a links simbólicos; não foi validada em iOS.
