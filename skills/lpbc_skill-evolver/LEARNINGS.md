# Learnings — lpbc_skill-evolver
Nível: Júnior (0 regras promovidas) · Lições ativas: 7 · Última evolução: 2026-12-22

> Este arquivo é mantido pelo protocolo skill-evolver (Fez → Errou → Corrigiu → Aprendeu → Evoluiu).
> Lições com hits >= 3 são promovidas para a seção "Regras aprendidas (promovidas)" do SKILL.md.

## Lições ativas

### L-001 🟡 [hits: 1] [criada: 2026-07-03] [último hit: 2026-07-03]
Sempre resolver o hub por `AI_SKILLS_HOME`, raiz do repo ou diretório do usuário
quando documentar comandos compartilhados, porque caminhos absolutos de uma
máquina quebram colaboração da equipe.

### L-002 🟡 [hits: 1] [criada: 2026-07-03] [último hit: 2026-07-03]
Sempre usar `rg --files` para buscas de higiene em hubs grandes de skills,
porque varreduras recursivas com `Get-ChildItem` podem estourar tempo e gerar
retrabalho desnecessário.

### L-003 🟡 [hits: 1] [criada: 2026-07-03] [último hit: 2026-07-03]
Sempre usar copiar-validar-remover quando `Move-Item` falhar ao arquivar
diretórios no Windows, porque locks transitórios podem impedir rename/move mas
não impedem uma remoção segura após cópia validada.

### L-004 🟡 [hits: 1] [criada: 2026-07-03] [último hit: 2026-07-03]
Os comandos entre os Sistemas Operacionais são diferentes, então deve ser sempre
validado o sistema operacional antes de executar qualquer tipo de comando/script.

### L-005 🟡 [hits: 1] [criada: 2026-12-22] [último hit: 2026-12-22]
Sempre compartilhar skills por links para um hub único quando várias ferramentas
devem aprender juntas, porque cópias isolam os `LEARNINGS.md` por cliente.

### L-006 🟡 [hits: 1] [criada: 2026-12-22] [último hit: 2026-12-22]
Sempre salvar scripts PowerShell com UTF-8 BOM quando precisarem rodar no
Windows PowerShell 5.1 com texto acentuado, porque ele lê UTF-8 sem BOM incorretamente.

### L-007 🟡 [hits: 1] [criada: 2026-12-20] [último hit: 2026-12-20]
Sempre usar `ErrorActionPreference='Continue'` temporariamente ao testar comando
nativo que escreve stderr no PowerShell 5.1, porque `Stop` pode interromper antes da checagem do exit code.

## Arquivo

(lições expiradas ou invalidadas, com motivo)
