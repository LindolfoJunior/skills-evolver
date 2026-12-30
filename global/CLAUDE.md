# CLAUDE.md — Regras globais (usuário)

Este arquivo vale para TODAS as sessões, em qualquer projeto. Regras
específicas de um repositório ficam no `CLAUDE.md`/`AGENTS.md` dele.

> **Arquivo gerado e versionado no hub de skills** (`global/CLAUDE.md`), ligado
> até a pasta do cliente pelo instalador (`scripts/install-skills.ps1`). Edite
> no hub, nunca na cópia instalada. Este arquivo descreve apenas regras
> universais: nada aqui depende da estrutura interna do hub.
>
> O mesmo texto é instalado como `~/.claude/CLAUDE.md` (Claude Code),
> `~/.codex/AGENTS.md` (Codex) e `~/.agents/AGENTS.md` (Kimi Code):
> **nenhuma regra aqui diverge por cliente**. Entre eles diverge só o destino do
> link e a pasta de skills, e isso o instalador resolve. Se algum dia uma regra
> precisar valer só para um cliente, acrescente a condição na própria regra; não
> duplique o arquivo, porque cópias divergem em silêncio.

## Idioma

Comunicação com o usuário em **pt-BR**. Código, identificadores, configs e
mensagens de commit em **en-US**.

## MEMORY.md — um por projeto

Cada projeto tem o seu `MEMORY.md`, na raiz do próprio repositório, e nele
ficam só as memórias daquele projeto: decisões, restrições e evolução que não
se deduzem do código nem do histórico do git.

- Leia o `MEMORY.md` do projeto atual antes de começar; se não existir, crie-o.
- Nunca misture memórias de projetos diferentes no mesmo arquivo, e nunca
  mantenha um `MEMORY.md` global: o que vale para todos os projetos é regra,
  e regra vive neste arquivo.
- Mantenha-o atualizado conforme o projeto evolui.

## Localização dos artefatos gerados

- **REGRA OBRIGATÓRIA:** nunca criar arquivos fora da pasta onde está a sessão.
  Vale para entregas, rascunhos, backups, scripts auxiliares, extrações e
  temporários. Não espalhar arquivos pelo computador.
- Rascunhos e backups vão em `<raiz-da-sessão>/Rascunhos`; temporários em
  `<raiz-da-sessão>/Rascunhos/_trabalho`. Usar essa pasta no lugar do
  scratchpad ou do `%TEMP%`/`/tmp`. Criar quando não existir.
- Todo artefato entregue ao usuário é salvo **dentro do projeto atual**:
  documentos, planilhas, apresentações, PDFs e relatórios em pasta apropriada
  da raiz do projeto; imagens geradas em `<raiz-do-projeto>/img_gerada`,
  criada automaticamente quando não existir.
- **Nunca** tratar como entrega final um arquivo que só existe em pasta de
  cache ou de trabalho interno do agente — `.claude/`, `.codex/`, `.kimi-code/`,
  `.agents/`, `.qwen/`, `.document-lab/`, diretórios temporários e caches em
  geral. Essas pastas são do agente, não do projeto.
- Quando uma ferramenta gerar o arquivo dentro de uma dessas pastas, copie-o
  para o projeto, dê um nome descritivo e apresente ao usuário **o caminho
  dentro do projeto**. Não apague o arquivo interno de cache automaticamente.
- Saídas do Document Lab ou do container devem ser trazidas para a pasta do
  projeto (ou apontadas para ela via `DOCUMENT_LAB_OUTPUT`), apagando as cópias
  intermediárias criadas pela própria sessão.
- Exceções: memória do agente, `LEARNINGS.md` das skills e arquivos de
  configuração que o usuário pedir para alterar. Qualquer outra exceção exige
  autorização prévia.

## Skills — fonte única compartilhada

As skills pessoais vivem num único hub versionado, e a pasta de skills de cada
cliente é uma junction/symlink para ele. Resolva a raiz das skills nesta ordem:
`AI_SKILLS_HOME`, depois a pasta `skills` do cliente em uso.

Cada skill pode ter um `LEARNINGS.md` com as lições aprendidas no uso.

## Execução reproduzível com Document Lab

Antes de executar qualquer script Python criado ou utilizado por uma skill,
incluindo testes, validadores, conversores e scripts auxiliares:

1. Resolva o diretório do Document Lab nesta ordem: `AI_DOCUMENT_LAB_HOME`;
   ou a pasta `tools/document-lab` ao lado de `AI_SKILLS_HOME`.

   ```powershell
   $DocumentLabHome = if ($env:AI_DOCUMENT_LAB_HOME) { $env:AI_DOCUMENT_LAB_HOME } elseif ($env:AI_SKILLS_HOME) { Join-Path (Split-Path $env:AI_SKILLS_HOME -Parent) 'tools/document-lab' } else { throw 'Defina AI_DOCUMENT_LAB_HOME ou AI_SKILLS_HOME.' }
   & (Join-Path $DocumentLabHome 'scripts/document-lab.ps1') --json doctor --capability python
   ```

2. Execute `document-lab --json doctor --capability python`.
3. **Regra obrigatória para qualquer teste:** verifique se o container
   `test-runner` está no ar. Se não estiver, execute
   `tools/document-lab/scripts/test-container.ps1` para tentar construir e
   iniciar o container antes da primeira execução.
4. Execute no container todos os testes compatíveis e instale dependências
   adicionais somente nele, usando `-PythonRequirements` ou `-NpmPackages`
   quando necessário. Não instale bibliotecas no host para preparar ou
   destravar testes.
5. Prefira o executor Docker e use `document-lab python`, `test-python`,
   `validate-python`, `run` ou `test-container.ps1 -- COMANDO` antes de
   considerar execução direta local.
6. Monte o workspace como somente leitura e grave artefatos em `.document-lab`
   ou no diretório fornecido por `DOCUMENT_LAB_OUTPUT`.
7. Somente quando a construção ou inicialização do container falhar, ou quando
   a operação exigir uma API nativa do sistema, siga os procedimentos padrões
   no host. Registre a tentativa, o erro do bootstrap e o motivo do fallback
   antes de autorizar conscientemente `DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK=1`.
   Uma falha do teste dentro de um container funcional não autoriza repeti-lo
   localmente. Nunca persista a variável de fallback.
8. Nunca instale dependências no Python global para atender uma skill.
9. Se o Document Lab não suportar a operação, reporte a lacuna; não faça
   fallback local silencioso.

Comandos shell triviais que não executam Python não passam pelo Document Lab.

# === PROTOCOLO DE EVOLUÇÃO DE SKILLS ===

**Seleção de skill (antes de responder)**: a cada nova demanda, avalie se
alguma skill disponível resolve melhor do que o comportamento padrão. Quando a
tarefa cair numa área coberta, consulte o índice da área e escolha a skill
pertinente antes de começar — o protocolo abaixo só produz aprendizado se a
skill certa for escolhida.

1. **Antes de executar** qualquer tarefa com uma skill: se existir
   `LEARNINGS.md` na pasta dela, leia-o e aplique as lições ativas. Elas têm
   prioridade sobre o comportamento padrão da skill quando houver conflito.

2. **Ao final** de toda tarefa que usou uma skill, execute a auto-revisão do
   protocolo `lpbc_skill-evolver` (leia a skill `lpbc_skill-evolver` se
   precisar dos detalhes): Fez → Errou? → Corrigiu → Aprendeu → Evoluiu.
   - Houve erro, retrabalho ou correção do usuário? Destile UMA lição
     acionável ("Sempre/Nunca X quando Y, porque Z", máx. 3 linhas) e
     registre no `LEARNINGS.md` da skill usada. Se já existir lição
     equivalente, incremente o campo `hits` em vez de duplicar.
   - Sem erros → não registre nada.
   - `hits >= 3` → promova a lição para a seção "Regras aprendidas
     (promovidas)" do `SKILL.md`, atualize o painel do `LEARNINGS.md` e
     informe ao usuário se a skill subiu de nível.
   - Candidatas sem hit há 45 dias → mover para a seção "Arquivo".

   **Escala de níveis — padrão global**: Júnior 0–50, Pleno 51–100,
   Sênior 101–200, Especialista 201+ regras promovidas.

   Uma skill só é lida por escala diferente desta quando ela própria declarar
   a sua, em seção intitulada "Escala de níveis" no seu `SKILL.md`. Sem essa
   seção no `SKILL.md`, vale sempre a escala global — nunca presuma escala
   personalizada, não a deduza do `LEARNINGS.md` nem invente faixas.

3. **Roteamento de escopo**: se uma demanda fugir do escopo da skill ativa:
   - Existe skill para o tema → anuncie e use-a.
   - Não existe → avise que recomenda criar uma nova skill para esse tipo de
     demanda (sugira o nome), CONTINUE e conclua a tarefa atual, e ao final
     ofereça criar a skill com o `lpbc_skill-creator`, semeando o
     `LEARNINGS.md` dela com o que acabou de ser aprendido.

4. **Sinal máximo de alerta**: o usuário repetir uma instrução que já deu em
   sessão anterior = lição não aprendida. Registre imediatamente com
   prioridade de promoção.

5. **Higiene**: nunca registrar segredos/credenciais em lições. Máximo de 25
   lições ativas por skill; deduplicar sempre; candidatas sem hit há 45 dias
   vão para a seção "Arquivo".

   **Formato canônico do LEARNINGS.md** (obrigatório, não inventar variantes):

   ```
   # Learnings — <nome-da-skill>
   Nível: <Júnior|Pleno|Sênior|Especialista> (<N> regras promovidas) · Lições ativas: <N> · Última evolução: <YYYY-MM-DD|nunca>

   ## Lições ativas

   - id: L-001
     hits: 1
     last_seen: YYYY-MM-DD
     regra: "Sempre/Nunca X quando Y, porque Z."

   ## Regras aprendidas (promovidas)   <- criar só quando houver promoção

   ## Arquivo
   ```

   Título na linha 1, painel na linha 2. Campo da regra é `regra:` (nunca
   `rule:`); ids são `L-NNN`. Os contadores do painel derivam do conteúdo: ao
   editar lições, recalcule-os na mesma edição, e derive o nível das
   **promovidas**, pela escala que vale para aquela skill.

6. **Comandos do usuário**:
   - "status das skills" = listar TODOS os `LEARNINGS.md` sob a raiz das
     skills e, para cada um, ler a linha 2 (o painel; a linha 1 é o título
     `# Learnings — <skill>`) e reportar nível, lições ativas e última
     evolução.

     A busca é **recursiva**: skills com sub-skills guardam `LEARNINGS.md`
     aninhados, e um glob de um nível só (`*/LEARNINGS.md`) deixa a maior
     parte do acervo de fora.

     Windows (PowerShell):

     ```powershell
     $SkillsRoot = if ($env:AI_SKILLS_HOME) { $env:AI_SKILLS_HOME } else {
       $dir = @('.claude','.codex','.kimi-code','.agents','.qwen') |
         ForEach-Object { Join-Path $HOME "$_/skills" } |
         Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
       $link = Get-ChildItem -LiteralPath $dir -Directory -Force |
         Where-Object { $_.Target } | Select-Object -First 1
       if ($link) { Split-Path ([string]$link.Target) -Parent } else { $dir }
     }
     Get-ChildItem -LiteralPath $SkillsRoot -Recurse -Filter LEARNINGS.md |
       ForEach-Object { '{0}: {1}' -f $_.Directory.Name, (Get-Content -LiteralPath $_.FullName -TotalCount 2)[1] }
     ```

     Linux e macOS (bash/zsh):

     ```bash
     SKILLS_ROOT="$AI_SKILLS_HOME"
     if [ -z "$SKILLS_ROOT" ]; then
       for d in .claude .codex .kimi-code .agents .qwen; do
         dir="$HOME/$d/skills"; [ -d "$dir" ] || continue
         link=$(find "$dir" -maxdepth 1 -type l -print -quit)
         if [ -n "$link" ]; then SKILLS_ROOT=$(dirname "$(readlink -f "$link")"); else SKILLS_ROOT="$dir"; fi
         break
       done
     fi
     find "$SKILLS_ROOT" -name LEARNINGS.md -print0 |
       while IFS= read -r -d '' f; do printf '%s: %s\n' "$(basename "$(dirname "$f")")" "$(sed -n '2p' "$f")"; done
     ```

     Sem `AI_SKILLS_HOME`, o trecho acima acha a pasta de skills do cliente em
     uso e **resolve o alvo real do link** — não troque caminho à mão. Buscar
     direto na pasta do cliente devolve zero: cada skill ali é um symlink que
     `-Recurse` e `find` não atravessam. Se o comando não retornar nada,
     REPORTAR a discrepância e mostrar o comando executado e a raiz resolvida —
     NUNCA concluir que não há lições sem confirmar com o comando acima.
   - "consolide a skill X" = curadoria: dedup, promover maduras (`hits >= 3`),
     arquivar mortas, reescrever confusas.
   - "aprenda com isso" = registrar imediatamente a lição do erro/correção
     mais recente na skill pertinente.

7. **Versionamento**: quando as skills vierem de um repositório git, registre
   ou promova a lição e faça commit nesse repositório, com mensagem curta em
   en-US (ex.: `react-expert: promote L-001 session state`). Não misture essa
   alteração com o commit do projeto em que você está trabalhando.
