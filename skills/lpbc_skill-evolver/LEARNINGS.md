# Learnings — lpbc_skill-evolver
Nível: Júnior (0 regras promovidas) · Lições ativas: 3 · Última evolução: 2026-07-03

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

## Arquivo

(lições expiradas ou invalidadas, com motivo)
