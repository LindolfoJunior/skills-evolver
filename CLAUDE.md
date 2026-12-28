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
- Kimi Code: `$env:USERPROFILE\.kimi-code\skills`
- Qwen: `$env:USERPROFILE\.qwen\skills`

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

## Workspace de demandas e política de versionamento

**Escopo:** esta seção só vale quando a pasta de trabalho da tarefa atual é
este próprio hub (`Documents\Trabalhos\AI` ou o clone apontado por
`AI_SKILLS_HOME`) — ou seja, quando a demanda é manter, criar ou consolidar
skills do hub. Quando uma skill deste hub é usada a partir de outro projeto
(pasta de trabalho fora do hub), esta política de `./work/` e de
versionamento NÃO se aplica; a skill segue as convenções do projeto atual
(estrutura de pastas, `.gitignore`, onde salvar artefatos), sem a obrigação
de usar `./work/` nem de checar `git status --short` neste repositório. O
protocolo de aprendizado contínuo (seção "PROTOCOLO DE EVOLUÇÃO DE SKILLS"
abaixo) e o uso do Document Lab continuam valendo em qualquer projeto — só
esta seção de workspace é exclusiva do hub.

Use obrigatoriamente `./work/` como diretório de trabalho para toda demanda.
Crie ali, desde o início, entradas, cópias de fontes, rascunhos, apresentações,
documentos, planilhas, imagens renderizadas, relatórios, entregáveis, arquivos
temporários, dependências e scripts específicos da tarefa. `./work/` é local,
está no `.gitignore` e nunca deve ser adicionado, commitado ou enviado ao
GitHub.

As únicas exceções são conteúdo destinado e revisado como parte reutilizável do
hub:

- skills e seus arquivos em `./skills/`;
- ferramentas e scripts de orquestração compartilhados em `./tools/`;
- scripts de instalação, configuração ou manutenção do hub em `./scripts/`;
- documentação e configuração permanentes do próprio repositório.

Um script criado para produzir o resultado de uma demanda continua sendo
artefato da demanda e deve ficar em `./work/`, mesmo que possa ser executado
novamente. Só mova algo de `./work/` para uma área versionada após remover dados
específicos da demanda, torná-lo genérico e confirmar que ele integra o hub.
Antes de concluir qualquer tarefa, verifique `git status --short` e corrija
arquivos de demanda criados fora de `./work/`.

Leia o `MEMORY.md` na raiz deste hub antes de começar e mantenha-o atualizado:
ele guarda as decisões e a evolução do hub que não se deduzem do código nem do
histórico do git. Todo projeto deve ter o seu; se o repositório em que você
estiver trabalhando não tiver `MEMORY.md`, crie-o.

## Execução reproduzível com Document Lab

Antes de executar qualquer script Python criado ou utilizado por uma skill,
incluindo testes, validadores, conversores e scripts auxiliares:

1. Resolva o diretório do Document Lab nesta ordem: `AI_DOCUMENT_LAB_HOME`;
   pasta `tools/document-lab` ao lado de `AI_SKILLS_HOME`; ou
   `Documents\Trabalhos\AI\tools\document-lab`.

   ```powershell
   $DocumentLabHome = if ($env:AI_DOCUMENT_LAB_HOME) { $env:AI_DOCUMENT_LAB_HOME } elseif ($env:AI_SKILLS_HOME) { Join-Path (Split-Path $env:AI_SKILLS_HOME -Parent) 'tools\document-lab' } else { Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Trabalhos\AI\tools\document-lab' }
   $DocumentLab = Join-Path $DocumentLabHome 'scripts\document-lab.ps1'
   & $DocumentLab --json doctor --capability python
   ```

2. Execute `document-lab --json doctor --capability python`.
3. **Regra obrigatória para qualquer teste:** antes de executar testes ou outra
   operação que dependa de bibliotecas, verifique se o container `test-runner`
   está no ar. Se não estiver, execute
   `tools/document-lab/scripts/test-container.ps1`; o script deve tentar
   construir e subir o container antes da primeira execução. Rode no container
   todos os testes compatíveis e instale somente nele as dependências adicionais
   declaradas (`-PythonRequirements` ou `-NpmPackages`) quando necessário. Não
   instale bibliotecas no host para preparar ou destravar testes.
4. Prefira o executor Docker e use `document-lab python`, `test-python`,
   `validate-python`, `run` ou `test-container.ps1 -- COMANDO` antes de
   considerar execução direta local. Tente no container o máximo de testes
   compatíveis; uma falha de teste não autoriza repetir localmente.
5. Monte o workspace como somente leitura e grave artefatos em
   `./work/.document-lab` ou em outro caminho dentro de `./work/` fornecido por
   `DOCUMENT_LAB_OUTPUT`.
6. Somente se não for possível construir ou subir o container após a tentativa
   obrigatória, siga os procedimentos padrões no host. Uma falha do teste dentro
   de um container funcional não autoriza repeti-lo localmente. O fallback local
   também é permitido quando a operação exigir uma API nativa do sistema.
   Registre no relatório o executor, a tentativa de bootstrap, o erro que tornou
   o container indisponível e o motivo do fallback. O bootstrap é bloqueante por
   padrão: somente depois desse registro autorize conscientemente a execução local com
   `DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK=1`. Nunca defina essa variável como
   configuração permanente da máquina ou do repositório.
7. Nunca instale dependências no Python global para atender uma skill.
8. Se o Document Lab não suportar a operação, reporte a lacuna; não faça
   fallback local silencioso.

Comandos shell triviais que não executam Python não passam pelo Document Lab.

# === PROTOCOLO DE EVOLUÇÃO DE SKILLS ===

**Seleção de skill (antes de responder)**: a cada nova demanda, avalie se
alguma skill do hub resolve melhor do que o comportamento padrão. Quando a
tarefa cair numa área coberta, consulte o índice da área em `skills/` (ou o
inventário em `docs/skills-inventory/`) e escolha a skill pertinente antes de
começar — o protocolo abaixo só produz aprendizado se a skill certa for
escolhida.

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
     do SKILL.md, atualize o painel de nível do LEARNINGS.md e informe ao
     usuário se a skill subiu de nível.
   - Sem erros → não registre nada.
   - Candidatas sem hit há 45 dias → mover para a seção "Arquivo".

   **Escala de níveis — padrão global**: Júnior 0–50, Pleno 51–100,
   Sênior 101–200, Especialista 201+ regras promovidas. Vale para toda skill
   que não diga o contrário. Uma skill pode definir escala própria quando o
   usuário entender que há necessidade: nesse caso ela declara a escala no
   próprio `SKILL.md`, em seção intitulada "Escala de níveis", e o
   `LEARNINGS.md` dela é lido por essa escala, não pela global. Na ausência
   dessa seção, aplique sempre a global — nunca presuma escala personalizada
   nem invente faixas.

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

   **Formato canônico do LEARNINGS.md** (obrigatório, não criar variantes):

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
   `rule:`); ids são `L-NNN`. Os contadores do painel derivam do conteúdo:
   ao editar lições, recalcule-os na mesma edição, e derive o nível das
   **promovidas** (Júnior 0–50, Pleno 51–100, Sênior 101–200, Especialista 201+).

6. **Comandos do usuário**:
   - "status das skills" = executar em PowerShell EXATAMENTE:

     ```powershell
     $RepoRoot = git rev-parse --show-toplevel 2>$null
     $SkillsRoot = if ($env:AI_SKILLS_HOME) { $env:AI_SKILLS_HOME } elseif ($RepoRoot -and (Test-Path (Join-Path $RepoRoot 'skills'))) { Join-Path $RepoRoot 'skills' } elseif (Test-Path (Join-Path (Get-Location) 'skills')) { Join-Path (Get-Location) 'skills' } else { Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Trabalhos\AI\skills' }
     Get-ChildItem -Path (Join-Path $SkillsRoot '*\LEARNINGS.md')
     ```

     Para cada arquivo encontrado, ler a linha que começa com `Nível:` (é a
     linha 2; a linha 1 é o título `# Learnings — <skill>`) e reportar nível,
     lições ativas e última evolução. Se o comando não retornar nada, REPORTAR
     a discrepância, mostrar o comando executado e o `$SkillsRoot` resolvido —
     NUNCA concluir que não há lições sem confirmar com o comando acima.

     O glob `*\LEARNINGS.md` só alcança o primeiro nível de `skills/`. As
     sub-skills jurídicas têm `LEARNINGS.md` próprio aninhado e ficam de fora;
     para incluí-las, acrescentar:

     ```powershell
     Get-ChildItem -Path (Join-Path $SkillsRoot 'escritorio-juridico\referencias') -Recurse -Filter LEARNINGS.md
     ```

     Em instalações locais, `.claude\skills`, `.codex\skills`,
     `.kimi-code\skills` e `.qwen\skills` são apenas junctions para o hub, e
     ferramentas de busca podem não atravessá-las: use sempre o caminho real
     resolvido em `$SkillsRoot`.
   - "consolide a skill X" = curadoria: dedup, promover maduras (hits >= 3),
     arquivar mortas, reescrever confusas.
   - "aprenda com isso" = registrar imediatamente a lição do erro/correção
     mais recente na skill pertinente.

7. **Versionamento**: este hub é um repositório git. Após registrar ou
   promover lições, faça commit com mensagem curta em en-US
   (ex.: `react-expert: promote L-001 session state`).

8. **Skills de origem vendorizada e retroalimentação cruzada**: a pasta
   `skills/.system/` não existe mais (removida em `5cdf1ff`). As seis skills
   que moravam nela — `lpbc_imagegen`, `lpbc_openai-docs`,
   `lpbc_plugin-creator`, `lpbc_review-agent`, `lpbc_skill-creator`,
   `lpbc_skill-installer` — passaram para a raiz de `skills/`, estão
   versionadas e têm `LEARNINGS.md` próprio como qualquer outra: **registrar
   lição nelas agora é normal e esperado**. Reconhece-se a origem vendorizada
   pelo `LICENSE.txt` (Apache 2.0) e/ou pelo `agents/openai.yaml` na raiz da
   skill. Como elas vieram de um bundle externo, um resync futuro pode
   sobrescrevê-las: antes de confiar numa lição antiga de uma delas, confira
   se ela ainda está lá, e se um sync precisar ser reintroduzido, aponte-o
   para fora de `skills/` em vez de recriar `.system/`.
   A retroalimentação cruzada continua valendo: quando uma skill vendorizada
   tiver par autoral no hub (ex.: `lpbc_imagegen` ↔
   `lpbc_image-generation-toolkit`), ao final da tarefa avalie se o que foi
   aprendido também serve para aprimorar a correlata (mesmo tema, provedor
   diferente, ou skill adjacente) — o objetivo é manter o hub completo e
   sem lacunas, em vez de deixar o conhecimento preso a uma única skill.
