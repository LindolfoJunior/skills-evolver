# Migração para Hub Único de Skills — Windows 11 Pro

## O que este pacote faz

Cria ou usa a fonte única de verdade em `skills/`, aponta o Claude Code
(`%USERPROFILE%\.claude\skills`) e o Codex (`%USERPROFILE%\.codex\skills`)
para lá via **junctions** (links de pasta do NTFS — não exigem administrador),
instala a skill-evolver, injeta o protocolo de evolução nos arquivos globais
(CLAUDE.md e AGENTS.md) e versiona tudo com git.

Quando este pacote está dentro do repositório clonado, o script usa a pasta
`skills/` do próprio clone. Se quiser apontar para outro lugar, defina
`AI_SKILLS_HOME` com o caminho completo da pasta `skills`.

## Como executar

1. Clone o repositório ou extraia este pacote em qualquer pasta.
2. Feche o Claude Code e o Codex.
3. Abra o PowerShell (não precisa ser como administrador) e rode:

```powershell
cd caminho\do\clone\pacote-win
powershell -ExecutionPolicy Bypass -File .\migrar-skills.ps1
```

4. Reabra as ferramentas e teste: `status das skills`.

O script é seguro de repetir: detecta se a migração já foi feita, preserva as
pastas antigas como `skills.bak-DATA` e não duplica o protocolo nos arquivos
globais se rodar duas vezes.

## Organização sugerida para a sua pasta AI (integrando o que você já criou)

```
<clone-ou-hub>\
├── skills\                  ← FONTE ÚNICA (Claude Code + Codex leem daqui)
├── skills-arquivadas\       ← skills fora de uso (fora do contexto; use arquivar-skill.ps1)
├── catalogo-externo\        ← repositórios de terceiros p/ garimpo (ex.: claude-skills, 764 skills)
├── GLOBAL\                  ← seu AI OS (bootstrap, agent map, core memory)   [já existe]
├── TEMPLATES\               ← templates de estado                             [já existe]
├── PROJETO_AGENTES_DEV\     ← estado por projeto (BASE_STATE, TASK_CONTEXT)   [já existe]
├── INFRA_NUUVM\             ← estado por projeto                              [já existe]
├── INFRAESTRUTURA\          ← prompts de agentes (candidatos a virarem skills)[já existe]
├── Designer\                ← idem                                            [já existe]
└── Jurídico\                ← idem                                            [já existe]
```

O script NÃO toca nas suas pastas existentes — só cria `skills\` e
`catalogo-externo\`. Como tudo fica dentro do mesmo hub, um único `git` na
raiz versiona skills + AI OS + estados de projeto juntos.

## Como suas peças se encaixam

- **Skills (com LEARNINGS.md)** = o que o agente SABE FAZER e o que ele APRENDEU.
- **Seu AI OS (GLOBAL/ + estados)** = o ESTADO DO MUNDO: qual projeto, onde parou,
  qual agente atende. São camadas complementares. Sugestão: no seu
  BOOTSTRAP_AI_OS, quando um agente for ativado, instrua-o a carregar a skill
  correspondente do hub — assim os 14 agentes do seu mapa passam a se
  beneficiar da evolução das skills.
- **Prompts .txt (Designer, Jurídico, Infra)** = personas. Converta em skills
  aos poucos, sob demanda: quando o roteador do skill-evolver disser "não
  existe skill para isso", a persona correspondente é a matéria-prima ideal
  para o skill-creator.
- **catalogo-externo** = o repositório claude-skills que veio no seu AI.zip
  (764 skills, 63 MB). NÃO despeje no hub: você já tem 426 ativas e mais
  volume = mais tokens de metadados por sessão + mais disparos errados.
  Garimpe dali skill por skill quando precisar.

## Curadoria (recomendado após 2–4 semanas de uso)

Só as skills ATIVAS têm nome+descrição carregados em toda sessão — com 426,
isso custa dezenas de milhares de tokens por sessão. Após algumas semanas, o
próprio sistema te dá o critério: skills com `LEARNINGS.md` movimentado são
as que trabalham; as intocadas são candidatas ao arquivo:

```powershell
.\arquivar-skill.ps1 -Listar
.\arquivar-skill.ps1 nome-da-skill            # arquivar
.\arquivar-skill.ps1 nome-da-skill -Reativar  # voltar
```

## Observações

- **OneDrive**: se seus Documentos são sincronizados, o hub também será — o
  script avisa. Funciona e vira backup de graça; se preferir fora do OneDrive,
  mova o hub e recrie as junctions:
  `New-Item -ItemType Junction -Path $env:USERPROFILE\.claude\skills -Target NOVO\CAMINHO\skills`
  (idem para `.codex`).
- **WSL**: este script é para Claude Code/Codex NATIVOS no Windows. Se você
  roda algum deles dentro do WSL, me avise que gero a variante (o caminho do
  hub vira `/mnt/c/...` e o link vira symlink Linux).
- **git**: se não estiver instalado, `winget install Git.Git` e o script
  indica os comandos para versionar depois.
- **Rollback total**: apague as junctions e renomeie os `skills.bak-DATA`
  de volta para `skills` em `.claude` e `.codex`.
