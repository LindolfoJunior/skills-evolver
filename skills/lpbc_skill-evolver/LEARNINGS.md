# Learnings — lpbc_skill-evolver
Nível: Júnior (0 regras promovidas) · Lições ativas: 22 · Última evolução: 2026-12-30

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

### L-008 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Nunca contar lições de um LEARNINGS.md sem antes descartar os blocos de código: o template `- id: L-00N` dentro da seção "Lições ativas" é exemplo, não lição, e inflou o painel de duas skills nesta auditoria.

### L-009 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Sempre confirme que a seção existe em cada arquivo antes de editar "o mesmo item" em documentos espelho (CLAUDE.md e AGENTS.md do hub), porque eles divergem: o item 8 só existe no CLAUDE.md e a edição falhou no AGENTS.md.

### L-010 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Nunca interprete "arquivos modificados recentemente" como adoção do protocolo sem checar granularidade: centenas de LEARNINGS.md com o mesmo timestamp são sync em lote, não aprendizado — meça adoção por contagem de hits reais (`grep "\[hits: [1-9]"`).

### L-012 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Nunca declarar que um caminho quebrado "não tem destino no hub" sem testar o nome candidato com `Test-Path`: dito das 156 referências a pasta, 66 tinham `lpbc_<nome>` existente, e o usuário teve de perguntar para a verificação ser feita. Classificar como intratável custa mais que a checagem.

### L-013 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre exclua a elipse de documentação (`.../arquivo`) ao varrer caminhos relativos em Markdown, porque `(\.\./)+` casa com o `../` de dentro de `...`: isso criou 20 falsos positivos (`.../onboard.py`) que quase viraram "script faltando" no relatório.

### L-014 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre preserve a newline final ao gravar backup e arquivo editado (`$lines -join` não a recoloca), porque restaurar do backup entrou num commit como "\ No newline at end of file" e só se corrigiu no commit seguinte.

### L-015 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre gravar a saída de um script no `/output` do container (o diretório de
`--output`) quando ele produzir mais de alguns KB, porque o workspace é montado
read-only e o relatório do worker corta stdout em ~100 mil caracteres, truncando
o JSON no meio sem acusar erro.
### L-016 🔴 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre rodar `tools/skill-audit/check-tool-coupling.ps1` antes de promover uma
skill ou trazer melhoria do upstream, e declarar todo conteúdo específico de
ferramenta (cliente no frontmatter **e** bloco por ferramenta ou cliente
nomeado na linha), porque o hub é carregado por Claude Code, Codex, Kimi, Qwen
e Gemini pela mesma pasta e a instrução de um cliente falha em silêncio nos
outros — o agente a segue e reporta sucesso.
### L-017 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre medir um padrão de detecção nos dois sentidos — falso positivo E falso
negativo — antes de reportar a contagem, porque um padrão cego por omissão
inverte a conclusão: o de `/comando` lia 170 caminhos como comando mas deixava
passar 468 comandos reais, e "corrigir" subiu o placar de 11 para 28 em vez de
baixá-lo.
### L-018 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Nunca generalizar um caminho antes de verificar se a biblioteca o declara como
canônico, porque caminho fixo que a própria skill cria é portável e
fragmentá-lo quebra a busca entre skills irmãs: `.claude/product-marketing-
context.md` é "the canonical path every marketing skill in this library
reads", e eu o dividi por cliente em 30 skills antes de ler isso.
### L-019 🔴 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre escrever script de análise ou de aplicação em Python, rodando pelo
Document Lab, e não em PowerShell, porque o usuário corrigiu isso depois de uma
sessão inteira de defeitos de sintaxe PS: `$l` e `$L` são a mesma variável,
`"$s:"` vira qualificador de drive, `cd` não muda o diretório do .NET.
### L-020 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre pontuar cada regra candidata de um padrão contra o acervo inteiro (quanto
tira de falso positivo × quanto custa de acerto) antes de adotá-la, porque a
regra que parece óbvia é a cara: rejeitar barra dentro de fence parecia limpar
47 ruídos e custaria 73 comandos reais.
### L-021 🔴 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Sempre escrever a declaração com o vocabulário literal da convenção e na linha
do comando ou nas 3 acima, porque o verificador procura frases exatas numa
janela curta: "where the command is registered" e "where registered" partido no
fim da linha passam para humano e falham no lint, e eu tive de refazer 3 skills.
### L-022 🟡 [hits: 1] [criada: 2026-12-29] [último hit: 2026-12-29]
Nunca colocar texto acentuado como agulha de busca num script passado por
heredoc a `python -` no Windows, porque a entrada padrão é lida em cp1252 e a
agulha corrompida casa zero vezes; grave o script em arquivo com `# -*- coding:
utf-8 -*-` e rode-o pelo caminho.
### L-023 🟡 [hits: 2] [criada: 2026-12-29] [último hit: 2026-12-30]
Sempre reler o verificador antes de escrever a marcação que ele deve aceitar
e antes de crer no zero que ele reporta, porque ele lê estruturas parciais: a
nota de portabilidade era casada só na primeira linha, então 28 notas corretas
não declararam nada e os `~/.codex/` delas viraram marcas novas — a nota
piorou o placar antes de melhorá-lo; e `find_missing.py`, que só casa links
markdown `](../x/SKILL.md)` e crases `` `lpbc_x` ``, reportou "ausentes do
hub: 0" com 373 caminhos upstream quebrados no acervo.
## Arquivo

### L-011 [arquivada em 2026-12-28]
Sempre alinhe com o usuário a escala de níveis antes de reportar, porque o AGENTS.md global do usuário (Júnior 0–4, Pleno 5–14, Sênior 15–29, Especialista 30+) diverge do SKILL.md do evolver (0–50/51–100/101–200/200+) e relatórios de nível ficam ambíguos.
Motivo: escala alinhada pelo usuário em 2026-12-28 (Júnior 0–50, Pleno 51–100, Sênior 101–200, Especialista 201+); divergência eliminada nos documentos do hub, em ~/.agents/AGENTS.md e no SKILL.md do evolver.
