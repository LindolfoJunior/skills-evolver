# AGENTS.md — Regras do hub compartilhado de skills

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

O protocolo completo — seleção de skill, ciclo de aprendizado, escala de
níveis, formato canônico do `LEARNINGS.md`, comandos do usuário e
versionamento — é **global** e vive em [`global/CLAUDE.md`](global/CLAUDE.md)
(mesmo conteúdo em `global/AGENTS.md`), de onde o instalador liga os arquivos
de cada cliente. Essa é a fonte única: não duplique o protocolo aqui nem nos
arquivos globais instalados; alterou a regra, altere em `global/`.

Vale neste repositório tudo o que está lá, mais o item abaixo, que só faz
sentido dentro do hub:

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
