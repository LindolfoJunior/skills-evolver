# Memória — skills externas ainda não promovidas

## Higiene de referências cruzadas — auditoria de 2026-12-29

O rename em massa para o prefixo `lpbc_` (commit `8757eac`) quebrou as
referências relativas entre skills. A auditoria fechou a parte mecânica e
classificou o resto. Base: 468 referências relativas nos `SKILL.md` de
`skills/`, das quais 297 resolvem hoje.

**Corrigido (commit `4d99263`):** 90 referências em 29 `SKILL.md` que nomeavam
uma skill já promovida — nome sem prefixo (`../compliance-readiness/`), pasta
agrupadora que o hub nunca teve (`../../../ra-qm-team/skills/qms-audit-expert/`)
ou profundidade errada. Todas repontadas para a pasta `lpbc_` real e validadas
em disco. Não resta nenhuma referência quebrada que nomeie uma skill promovida
pelo próprio nome dela.

**Pendente de decisão — 57 referências quebradas, em 5 classes.** Nenhuma delas
aguarda promoção em `work/`: a varredura recursiva não achou **nenhum**
`cs-*.md`, **nenhum** `*megaprompt*`, nem `llm-wiki-bridge.md` /
`persona-voices.md` em toda a árvore de `work/`. Esses arquivos pertenciam aos
pacotes originais e nunca entraram no hub — só a parte `skills/` deles foi
promovida.

| Classe | Ocorr. | O que é | Contrapartida já promovida | Tratamento indicado |
|---|---:|---|---|---|
| `agents/cs-*.md` | 27 | definição de subagente do pacote c-level | **sim, 22/22** sob outro nome (`cs-cdo-advisor` → `lpbc_chief-data-officer-advisor`, `cs-dpo-gdpr` → `lpbc_gdpr-dsgvo-expert` etc.) | repontar para a skill promovida |
| `megaprompts/NN-*.md` | 13 | megaprompt do pacote, um por skill | não existe em lugar nenhum | remover a referência |
| `references/llm-wiki-bridge.md` | 8 | ponte de memória persistente | sim — `lpbc_llm-wiki` | repontar |
| pastas agrupadoras | 5 | `business-growth/`, `ra-qm-team/`, `marketing-skill/` | sim — `lpbc_business-growth-skills`, `lpbc_ra-qm-skills`, `lpbc_marketing-skills` | repontar |
| `references/persona-voices.md` (2), `commands/cs-grill-with-docs.md` (1), `../../../CLAUDE.md` (1) | 4 | recursos soltos do pacote | grill-with-docs e CLAUDE.md sim (`lpbc_grill-with-docs`, `global/CLAUDE.md`); persona-voices não | repontar 2, internalizar ou remover persona-voices |

**Nenhuma skill nova se justifica para essas 57.** 42 têm capacidade já
promovida sob outro nome — é repontar, não criar. As 15 restantes (13
megaprompts + 2 persona-voices) apontam para conteúdo que não existe no hub nem
em `work/`.

**As 42 foram repontadas (commit `10f8782`).** Cada bullet passou a nomear a
skill promovida equivalente, mantendo o nome do artefato original como texto
simples para continuar pesquisável. Onde um bullet irmão já linkava a mesma
skill, a linha diz isso em vez de repetir o link; onde o bullet tinha nota
própria ("enforces freezes in routing"), a nota foi preservada. Referências que
resolvem: 297 → 315. Restam só as 15 mortas e 17 exemplos de código.

### Origem das 15 referências mortas — rastreada em 2026-12-29

Para busca nos pacotes comprados. Os dois conjuntos vêm do **mesmo
repositório**, num layout de marketplace multi-plugin.

**Repositório: `github.com/alirezarezvani/claude-skills`** — citado
explicitamente em 10 `SKILL.md` do hub; `author: Alireza Rezvani` aparece em
**100** skills. As `category` declaradas (`c-level` 35, `marketing` 39,
`engineering` 5, `ra-qm-team` 2, `business-growth` 1, `product` 2) batem
exatamente com as pastas agrupadoras que as referências quebradas citavam, o que
confirma a correspondência. Os roteadores de área do hub (`lpbc_*-skills`) são
os arquivos de índice de plugin desse repo.

Layout reconstruído a partir da profundidade das referências:

```
<repo>/
├── CLAUDE.md                        <- "Parent c-level CLAUDE.md"
├── agents/cs-*.md                   <- 13 personas + c-level/cs-cto-advisor.md
├── commands/cs-*.md
├── references/persona-voices.md     <- FALTA (2 refs)
├── references/llm-wiki-bridge.md
├── megaprompts/01..13-*.md          <- FALTA (13 refs)
└── <plugin>/skills/<skill>/SKILL.md
```

**A recuperar — `references/persona-voices.md`:** specs de voz dos 13 agentes
`cs-*` (cada um tinha voz cognitiva própria + forcing questions). Referenciado
por `lpbc_c-level-agents`.

**A recuperar — os 13 megaprompts**, na raiz do mesmo repo:
`01-pulse`, `02-reflect`, `03-notebooklm`, `04-landing`, `05-capture`,
`06-inbox-setup`, `07-inbox-triage`, `08-grants`, `09-litreview`,
`10-syllabus`, `11-patent`, `12-dossier`, `13-research` (sufixo
`-megaprompt.md`). Marcadores para confirmar a origem: `source_spec:` no
frontmatter, `build_pattern: "Path B (direct conversion)"`,
`research_pack_convention: "Agent Integrity Rules block preserved verbatim per
PR #657 audit"`, e o rodapé mandando re-grill com `/cs:grill-with-docs` —
comando do próprio pacote. Seis das treze (`dossier`, `grants`, `litreview`,
`patent`, `pulse`, `syllabus`) formam o "research pack" e citam o **PR #657**.

**Não confundir:** `github.com/mattpocock/skills` aparece 10 vezes, mas é a
origem só de `grill-with-docs` (MIT, © Matt Pocock) — o pacote de Alireza
declara derivar dele. Os megaprompts não são de lá.

### Repositório upstream baixado e conferido — 2026-12-29

Cópia em `work/claude-skills` (sem `.git` próprio; `git` lá dentro responde pelo
repo do hub — não confundir). **v2.14.20**, MIT © 2025 Alireza Rezvani.

**Higiene de referências encerrada (commit `c0f1728`).**

- `persona-voices.md` e `llm-wiki-bridge.md` **existem** em
  `c-level-agents/references/` e foram copiados para
  `skills/lpbc_c-level-agents/references/`. `lpbc_decide` e `lpbc_onboard`
  passaram a linkar o bridge (que documenta a ligação) em vez da skill
  `lpbc_llm-wiki`.
- **Os 13 megaprompts não são recuperáveis e não precisam ser.** O `.gitignore`
  do upstream exclui `megaprompts/` como "pre-skill draft specs (Path-B source
  material)" — nunca foram publicados. E a convenção Path B é "megaprompt body →
  SKILL.md **verbatim**", então o spec não guarda nada que a skill já não tenha.
  Cada rodapé virou nota de proveniência em texto puro.
- **Não resta referência cruzada quebrada no hub.** Os 17 caminhos relativos que
  não resolvem são todos exemplo de código ou prosa.

**Defasagem medida.** Hub e repo comparados skill a skill, pelo corpo do
`SKILL.md` (sem frontmatter e sem a linha do protocolo), excluindo as pastas
espelho `.gemini/.codex/.hermes`, que são cópias geradas e não skills.

| | |
|---|---:|
| Skills reais no repo (sem espelhos) | 435 |
| Existem no hub mas divergem | 332 |
| — divergência trivial (±4 linhas, quase só o repontamento `lpbc_`) | 273 |
| — **repo mais completo em 5+ linhas** | **44** |
| — hub mais completo em 5+ linhas | 15 |
| **Ausentes no hub** | **103** (≈86 nomes distintos) |

Versão máxima declarada nas skills do hub: **v2.11.0**. O repo está em
**v2.14.20** — três minors à frente.

**Mudança de arquitetura upstream, relevante para a decisão da skill-índice.**
O upstream resolveu o mesmo problema de contexto que medimos: **22 skills** usam
`context: fork` e viraram *domain orchestrators* — roteamento determinístico por
script com código de saída (route 0 / ask 2 / refuse 3) em vez de tabela em
prosa, mais um contrato de laço agêntico (`loop-library/`, pacote vendorizado
verbatim: Observe → Choose → Act → Verify → Record → Repeat-or-stop). Os dois
maiores deltas são exatamente isso: `pm-skills` 32 → 162 linhas e
`product-skills` 43 → 169. Não presumir que é só "mais texto".

**Ausentes, por tema** (nomes, sem avaliação de mérito — a comparação foi
estrutural, não revisão de conteúdo):

- **Infra de agente (engineering, ~20):** `agent-harness`, `agent-memory`,
  `agent-regression-evals`, `agent-run-forensics`, `human-gate`, `hivemind`,
  `hub-init/run/status`, `ar-loop/resume/run/status`, `memory-engineering`,
  `skill-retro`, `zero-hallucination-coder`, `strict-api`, `mcp-oauth-triage`,
  `skillopt-sleep`, `book-to-skill`, `commit-craft`, `readme-polish`.
- **`loop-library`** (1) — contrato de que os orquestradores dependem.
- **`agent-launcher`** (6) — Claude Managed Agents.
- **Regulatório (ra-qm-team, 7):** `nis2-readiness`, `dora-readiness`,
  `cra-readiness`, `cmmc-readiness`, `access-lifecycle`,
  `medical-device-software`, `agent-decision-receipts`.
- **Produtividade (8):** `weekly-review`, `deep-work`, `meetings`,
  `session-handoff`, `fable-goal`, `monetize`, `roast`, `swedish-mentor`.
- **`marketing/linkedin-*`** (6) · **`video/`** (4) · **`finance`** (4:
  `month-end-close`, `passive-deal-screener`, `stock-analysis`) ·
  **`engineering-team`** (7) · **`research`** (2: `deepread`, `meta-research`) ·
  avulsos (`design-qa`, `support-ops`, `arquiteto-de-empresa`,
  `interview-mapper`, `local-seo-manager`, `business-name-fit`,
  `cinematic-shot-prompting`, `ai-decision-authority`, `source-audit`).

Nada disso foi promovido. Vale a regra de curadoria do topo deste arquivo:
comparar fonte e destino, incorporar só ganho concreto, registrar a decisão.

**Fora da contagem:** 17 ocorrências são exemplo de código ou prosa
(`../src/lib/auth`, `../out.docx`, `../../../etc/passwd` num exemplo de path
traversal) e 103 usam `./`, todas do mesmo tipo. Não são referências a skill.
A elipse de documentação (`.../onboard.py`) casa com `(\.\./)+` e gera falso
positivo — excluir sempre na varredura.

### Skill-índice única — medição de 2026-12-29

Viável, mas **não** criando mais uma skill. O catálogo custa ~50 mil tokens por
sessão: 482 skills de topo × 414 caracteres de `description` em média (199.663
no total; 226 delas passam de 400 caracteres). O host enumera o frontmatter de
toda skill instalada, então acrescentar um índice ao topo **soma** ao catálogo
em vez de reduzi-lo.

O que reduz é o padrão que o hub já usa em `escritorio-juridico`: 1.551
sub-skills vivem em `escritorio-juridico/referencias/` e não aparecem no
catálogo — só os 23 roteadores `escritorio-*` aparecem, e cada um declara que as
sub-skills são conteúdo de referência lido sob demanda com o Read. Replicar isso
no resto do hub levaria o topo de 482 para ~40 entradas (~5 mil tokens). Já
existem 15 roteadores de área (`lpbc_*-skills`, `lpbc_agenthub`,
`lpbc_operation-router`) para servir de base.

Custo: mover ~440 pastas quebra de novo todas as referências relativas — o
problema que acabou de ser corrigido. Fazer só depois de fechar a higiene de
referências, e reescrever os caminhos no mesmo movimento, automatizado.

## Critério de curadoria reafirmado em 2026-12-23

`work/` abriga fontes, documentos e skills candidatas para análise, além dos
artefatos locais previstos no AGENTS.md. Estar nessa pasta não significa ser uma
skill aprovada ou disponível para uso operacional. `skills/` contém o conteúdo
promovido ao hub.

Antes de analisar um lote, consultar esta memória, respeitar decisões e filas
anteriores e comparar fonte e destino. Registrar um dos resultados:

1. **Aprimorar skill existente:** incorporar somente o ganho concreto identificado.
2. **Criar skill nova:** justificar uma lacuna real e a qualidade da candidata.
3. **Não incorporar:** registrar insuficiência, redundância ou inadequação; não
   criar atividade ou promover conteúdo apenas porque existe material em `work/`.

Manter rastreabilidade entre fonte, destino, justificativa, validação e pendências.
Testes de sintaxe, metadados ou scanner não demonstram, por si, eficácia de uma skill.
Não reabrir lotes concluídos sem motivo explícito; preservar a ordem combinada abaixo.

### Kit IA Dev — registro das fases 1 e 2

**Decisão vigente após revisão em 2026-12-23:** manter os aprimoramentos nas
sete skills existentes e retirar as duas promoções próprias. O registro de
2026-12-22 abaixo permanece como histórico, não como recomendação vigente.

| Candidata | Decisão | Destino e justificativa |
|---|---|---|
| `lpbc_mcp-governance` | Não manter skill própria; absorver o ganho | `lpbc_mcp-developer/references/consumer-audit.md` já cobre inventário, permissões, origem, conteúdo externo, uso e custo. Acrescentados formato de relatório, limites de medição e rollback; nenhuma lacuna independente demonstrada. |
| `lpbc_pr-writer` | Não manter skill própria; absorver o ganho | `lpbc_git-comment/references/pull-request-writing.md`: extensão delimitada da redação de mudanças Git, com base correta, escopo commitado e testes observados. Revisão de defeitos continua em `lpbc_code-reviewer`/`lpbc_pr-review-expert`. |

As pastas candidatas completas, incluindo avaliações e LEARNINGS locais, estão em
`work/kit_ia_dev_review/candidates/`; não são skills operacionais nem voltam
automaticamente à fila. Reconsiderar promoção própria somente com demanda
distinta, inadequação demonstrada do destino existente e validação de comportamento.
As sete melhorias foram revisadas por ganho incremental e aderência ao destino;
não há alegação de eficácia geral baseada apenas em testes estruturais.
Relatório: `work/kit_ia_dev_review/review.md`. Um avaliador com contexto mínimo
exercitou os fluxos consolidados e um caso adjacente de roteamento; isso não é
benchmark comparativo nem validação de integrações reais.

Demanda específica autorizada pelo usuário, sem alteração da fila Kimi/Manus.
Fontes em `docs/kit_ia_dev/`; cópias para análise em
`work/kit_ia_dev_analysis/unpacked/`. Implementação registrada no commit `a8de4b9`
em 2026-12-22:

- **Aprimoramento:** `lpbc_engineering-workflow`, `lpbc_codebase-onboarding`,
  `lpbc_dependency-auditor`, `lpbc_mcp-developer`, `lpbc_git-comment`,
  `lpbc_skill-security-auditor` e `lpbc_scrum-master`.
- **Novas capacidades:** `lpbc_mcp-governance` e `lpbc_pr-writer`, justificadas na
  análise como lacunas de governança de integrações e redação de PRs.
- **Sem importação em bloco:** fontes redundantes foram usadas seletivamente;
  o conteúdo promovido foi redigido para o hub. Fase 3 de hooks não executada.
- **Validação registrada:** seis testes do scanner e validação estrutural das
  nove skills; benchmark comportamental das novas skills ainda não executado.
- **Rastreabilidade detalhada:** `work/kit_ia_dev_analysis/analysis_report.md` e
  `work/kit_ia_dev_implementation/completion_report.md`.

Correção de processo: o MEMORY.md não foi consultado na execução original desse
lote. Este registro recupera o histórico; não equivale a uma nova avaliação de
eficácia nem encerra as demais pendências da memória.

### Kit IA Dev — fase 3 avaliada em 2026-12-23

**Decisão vigente: não promover nem instalar os hooks do pacote.** A proposta
anterior de criar diretamente `tools/agent-guardrails` fica substituída por uma
etapa de experimentação local, ainda não implementada nem automaticamente aprovada
para instalação. Não criar nova skill para nomear essa infraestrutura.

- Vale prototipar em `work/`: avaliador puro de eventos e caminhos, sem executar
  ações, com testes de contrato, escopo, autorização, precisão e privacidade.
- Vale avaliar depois um recibo de testes vinculado ao projeto/conteúdo atual,
  aproveitando Document Lab e o contrato da `lpbc_engineering-workflow`, em vez de
  um executor paralelo acionado a cada Stop.
- Permanecem em `work/`: os guardas regex originais, formatador automático, logger
  de comandos brutos, gate que libera após duas falhas, adaptadores e instalação
  multi-host. Seu ganho não justifica promoção no estado atual.
- Não incorporar bloqueio geral de migrations ou autorização baseada apenas em
  nomes de arquivo, regex de exceção ou presença de `--force-with-lease`.
- Destinos comparados: Document Lab, `lpbc_security-guidance`,
  `lpbc_env-secrets-manager`, `lpbc_engineering-workflow`, `lpbc_ship-gate` e
  integração Kimi. O lembrete Kimi não é barreira de acesso; a skill security-guidance
  não traz o executável descrito no diretório examinado. Não presumir instalação.
- Correção factual do relatório antigo: configurações Claude do kit declaram
  timeout de 600s; faltam controles próprios nos scripts e validação da expiração
  no host. Não confundir timeout do host com controle do subprocesso.

Relatório e critérios para eventual promoção:
`work/kit_ia_dev_phase3_review/assessment.md`; evidências por arquivo/linha em
`evidence.csv` e hashes dos dez scripts em `source-hashes.csv` na mesma pasta.
Avaliação estática, sem executar hooks ou validar compatibilidade atual dos hosts.
Nenhuma configuração foi alterada e nenhum protótipo operacional foi promovido.
Essa demanda não muda a fila Kimi/Manus.

Atualizado em: 2026-08-22 (ordem histórica de trabalho — ver seção abaixo). Ver também "Incorporações da sessão de 2026-08-20".

## Ordem de trabalho combinada (definida em 2026-08-22)

Reagrupamento por **tema de destino no hub** (independe de a fonte ser Kimi ou Manus), feito para decidir a ordem de análise/promoção. Sequência acordada com o usuário:

**G → E → C → D → A → B → F → H → I → J**

O **grupo J** (quarentena) só será revisitado depois que **todos** os demais grupos (G a I) tiverem fechado a análise/promoção — não entra na fila enquanto houver qualquer outro grupo pendente.

Status de cada grupo é rastreado aqui conforme avançamos (`pendente` / `em andamento` / `concluído`):

| Ordem | Grupo | Tema | Fontes | Qtd. aprox. | Status |
|---|---|---|---|---:|---|
| 1 | **G** | IA/LLM, mobile e meta-skills | Manus | 6 | concluído (2026-08-22) |
| 2 | **E** | Automação, e-mail e operações | Kimi | 14 | concluído (2026-08-23) |
| 3 | **C** | Engenharia, arquitetura e qualidade | Kimi + Manus | 30 | concluído (2026-08-23) |
| 4 | **D** | Documentos, mídia e apresentações | Kimi + Manus | ≈30 | pendente |
| 5 | **A** | Conteúdo, redação e marketing | Kimi | 85 | pendente (dividido em A1–A5) |
| 6 | **B** | Produto, negócio e financeiro | Kimi + Manus | 58 | pendente (dividido em B1–B3) |
| 7 | **F** | Aprendizagem e dados/estatística | Kimi | 12 | pendente |
| 8 | **H** | Kimi "Nova" — utilidades pessoais | Kimi | 12 | pendente |
| 9 | **I** | Kimi runtime/produto — 3º momento | Kimi | 6 | pendente |
| 10 | **J** | Quarentena | Manus | 1 | bloqueado até 1–9 fecharem |

### Grupo G — IA/LLM, mobile e meta-skills (Manus, 6) — concluído em 2026-08-22

| Fonte Manus | Destino no hub | Resultado |
|---|---|---|
| `builtin-llm-models` | `llm-cost-optimizer` | Incorporado: armadilha de parâmetro de limite de saída por família de modelo (GPT `max_completion_tokens` vs Claude `max_tokens` > `budget_tokens` vs Gemini `max_tokens`-only, com o modo de falha de cada uma), e o padrão de lote "barato primeiro + gate de qualidade + reprocessa só as falhas" no Model Routing |
| `webdev-llm-integration` + `webdev-readme-mobile-backend` | `prompt-engineer` | Incorporado: fallback para `json_object` + schema descrito no prompt quando o schema é genuinamente aninhado e o modo estrito `json_schema` não aceita bem, reforçando a linha de pitfall já existente |
| `webdev-llm-integration` + `webdev-readme-mobile-backend` | `websocket-engineer` | Incorporado: `references/alternatives.md` — seção nova sobre proxy de stream SSE de upstream (ouvir `close` do `res`, não do `req`, com flag `finished`), distinto de servir SSE próprio |
| `webdev-readme-mobile` | `react-native-expert` | Incorporado: padrão `ScreenContainer` (fundo full-bleed atrás da SafeArea), tabela de crash/bug patterns (worklet `runOnJS`, `AnimatedSvg` no web, `Pressable` com `className`, `expo-file-system/legacy`, `ph://` do MediaLibrary), gotcha de estabilidade de seletor Zustand |
| `webdev-readme-mobile-backend` | `senior-fullstack` | Incorporado: `references/architecture_patterns.md` — seção nova "Cross-Platform Auth" (bearer+secure-store nativo vs cookie httpOnly web sobre a mesma camada de API) + padrão de tratamento de `UNAUTHORIZED` no frontend |
| `skill-creator` (Manus) | `skills/skill-creator` (hub, não `.system/`) | **Sem incorporação** — conteúdo é a mesma metodologia oficial já presente (e mais evoluída) no `skill-creator` autoral do hub; nada de novo nos 3 references comparados |
| `game-dev` (Babylon.js/godogen) | `game-developer` | **Sem incorporação nesse destino** — `game-developer` é Unity/Unreal nativo, domínio distinto de jogos browser; o gotcha de StrictMode/resize de canvas foi para `react-expert` (`references/hooks-patterns.md`) |
| `game-dev` (Babylon.js/godogen) | **`browser-game-developer` (skill nova)** | Incorporado como skill própria — não existia par no hub para jogos de navegador (Babylon.js/Three.js/PixiJS/Phaser). Metodologia do pipeline godogen reescrita de forma agnóstica de produto: risco-primeiro (`references/decomposer.md`), arquitetura de ownership objeto-dono-do-node-do-engine (`references/architecture.md`), scaffold + contrato de hot-reload (`references/scaffold.md`), padrões de módulo de cena (`references/scene-generation.md`), metodologia de planejamento/priorização de assets com técnica âncora→derivado (`references/visual-target-and-assets.md`, aponta para `image-generation-toolkit` em vez de prescrever uma API), disciplina de verificação visual "confie na imagem, não no código" + gotchas de engine/browser (`references/verification-and-quirks.md`) |
| `webdev-llm-integration`, `webdev-readme-mobile-backend` | `image-generation-toolkit` | Incorporado: reforço do princípio "engine pode exigir URL pública para imagem de referência/entrada" com uma segunda fonte corroborando (visão do Manus LLM + geração de imagem), generalizando além do gateway Kimi |

Nenhum código/config proprietário Manus foi copiado (WebDev/tRPC/Drizzle scaffolding, helpers `manus-*`, economia em centavos do gerador de assets do Manus, catálogo de modelos com IDs proprietários) — só princípios, metodologia e gotchas técnicos reescritos nos termos do hub. `browser-game-developer` é a primeira skill totalmente nova promovida a partir de todo o lote já elevado (as 7 pastas Manus + as 25 Kimi de `Existente-raised`) — em todos os outros casos a decisão foi reforçar uma skill já existente ou descartar (ex.: `ui-blueprint` e `split-test-evaluator` no lote Kimi, sem incorporação em lugar nenhum). As demais entradas da tabela acima do Grupo G aprimoraram skills já existentes.

#### Separação física: pastas-fonte Manus movidas para `skill-manus-raised`

As 6 pastas-fonte acima foram movidas de `work/skill-manus/<nome>` para `work/skill-manus-raised/<nome>`. **Nenhuma sessão futura deve reanalisá-las.** `work/skill-manus/` ficou com 7 pastas restantes: `finance-pro-playbooks` (Grupo B), `gws-best-practices` + `persistent-computing` (Grupo C), `imagegen` + `manus-pptx` + `typst-pdf-maker` + `webdev-image-generation` (Grupo D), além de `data-backup-restoration` (Grupo J, quarentena) e `INVENTARIO.md`.

### Grupo E — Automação, e-mail e operações (Kimi, 14) — concluído em 2026-08-23

Analisado via 5 subagentes em paralelo (um por cluster de destino), cada um aplicando a metodologia padrão: ler fonte inteira, ler destino inteiro, comparar fato a fato, testar "remove o nome do produto" antes de portar qualquer coisa. Revisão de qualidade feita por amostragem nos diffs antes de consolidar.

| Fonte Kimi | Destino no hub | Resultado |
|---|---|---|
| `legal-risk-analyzer` + `legal-risk-assessment` (duplicata zh/en) | `contract-reviewer` | Incorporado: seção nova "When to Tell Someone to Actually Get a Lawyer" — critérios de escalonamento para advogado real (responsabilidade sem teto, non-compete que bloqueia próximo emprego, cessão de IP além do escopo, garantia pessoal, foro/arbitragem desfavorável, indício de litígio) |
| `tos-clause-scanner` + `tos-risk-checker` (duplicata en/zh) | `contract-reviewer` | Incorporado: assimetria cancelamento×assinatura como red flag por si só, mudança unilateral de termos sem aviso + "uso contínuo = aceite", licença de conteúdo que sobrevive à exclusão de conta (inclui treino de IA), regra "sempre sinalizar arbitragem obrigatória/renúncia de ação coletiva" em qualquer tipo de contrato |
| `legal-contract-gen` | `contract-reviewer` | **Sem incorporação** — é gerador/redator de contrato do zero (NDA, prestação de serviço) sob direito da RPC, domínio diferente de revisar contrato já apresentado |
| `browse` (CLI Browserbase) | `browser-automation` | Incorporado: técnica de ler estado da página via árvore de acessibilidade em vez de screenshot de pixel, e o princípio de escada de escalonamento local→remoto |
| `fast-browser-use` + `rust-browser-pilot` (mesma CLI Rust, cópias en/zh) | `browser-automation` | Incorporado: técnica "set-of-mark" (overlay numerado em elementos interativos) e extração de conteúdo principal via Mozilla Readability |
| `smart-web-scraper` | `browser-automation` | Incorporado: flag `--disable-blink-features=AutomationControlled`, mock de `window.chrome` e de `navigator.permissions.query`, detecção explícita de página de desafio (Cloudflare/hCaptcha), emulação mobile como fallback ao stealth desktop, e dois achados negativos (spoofing só de UA não funciona sozinho; isolamento Docker não engana fingerprinting) |
| `process-doc` + `sop-writer` (mesmo conteúdo en/zh, corrobora) | `administrative-workflow` | Incorporado: `references/procedure-sop.md` novo — estrutura de documento de SOP (RACI, fluxo, exceções, métricas) + táticas de elicitação (capturar exceções explicitamente, nomear pessoas reais) |
| `incident-retrospective` + `incident-review-guide` (mesmo conteúdo, script byte-idêntico) | `incident-response` | **Sem incorporação** — `incident-response` cobre triagem/escalonamento/forense reativos (SEV1-4), as fontes são sobre o artefato pós-mortem técnico (5 Whys, TTD/TTR/TTN, wording blameless), etapa seguinte que a skill não cobre. **Lacuna real identificada**: o hub tem `post-mortem`/`postmortem` mas ambos são retrospectivas de negócio/executivas, não pós-mortem técnico de incidente SRE — candidato a skill nova, ver decisão pendente abaixo |
| `email-manager` | `inbox-triage` | **Sem incorporação** — é ferramenta de protocolo bruto IMAP/SMTP (flags de CLI, variáveis de ambiente), `inbox-triage` opera acima da camada de transporte (classificação, framework de decisão TAKE-IT/WORTH/PASS/FLAG) e trata provedor de e-mail como adaptador abstrato |

**Decisão da lacuna, resolvida em 2026-08-23**: usuário confirmou criar skill nova. `incident-retrospective` + `incident-review-guide` → **`incident-postmortem` (skill nova)** — pós-mortem técnico blameless de incidente, cobrindo timeline com tags TRIGGER/DETECT/ACTION/RESOLVE e derivação de TTD/TTR/TTN (`references/severity-and-metrics.md`), 5 Whys + taxonomia de causa raiz + action items SMART (`references/five-whys-and-root-cause.md`), checklist de wording blameless (`references/blameless-wording.md`), e um gerador opcional `scripts/generate_postmortem.py` (reescrito do zero em inglês, testado via Document Lab/Docker, não copiado do script original). `incident-response` ganhou uma linha de cross-reference apontando para essa skill no handoff pós-fechamento operacional. Segue o mesmo padrão do `browser-game-developer` (Grupo G): lacuna real identificada por comparação de conteúdo, confirmada com o usuário antes de criar.

Nenhum código/config proprietário Kimi foi copiado (flags de CLI específicas do Browserbase/Rust binary, nomes de tool MCP, variáveis de ambiente IMAP/SMTP) — só técnicas reescritas em termos genéricos (Playwright-agnóstico onde aplicável).

#### Separação física: pastas-fonte movidas para `Existente-raised`

As 14 pastas-fonte da tabela acima foram movidas de `work/skills-do-sandbox-separated/Existente/skills/<nome>` para `work/skills-do-sandbox-separated/Existente-raised/skills/<nome>`. **Nenhuma sessão futura deve reanalisá-las.** `Existente-raised/` ficou com 39 pastas (25 anteriores + 14 novas); `Existente/skills/` ficou com 203 pastas restantes (era 217).

### Grupo C — Engenharia, arquitetura e qualidade (Kimi + Manus, 30) — concluído em 2026-08-23

Analisado via 8 subagentes em paralelo (7 na primeira leva + 1 disparado depois para cobrir `legacy-modernizer`, que ficou de fora da primeira leva por engano — corrigido antes de mover as pastas-fonte). Revisão de qualidade por amostragem nos diffs antes de consolidar.

| Fonte | Destino no hub | Resultado |
|---|---|---|
| `dev-guide-generator` + `dev-guide-writer` (duplicata en/zh) | `code-documenter` | Incorporado: heurística de escopo de tutorial (limite de ~200 palavras para pré-requisito antes de virar digressão), tiers must-know/nice-to-know, troubleshooting ordenado por probabilidade com guardrails (nunca `chmod 777` / desabilitar segurança como "solução"), seções de cheatsheet e checklist de qualidade de tutorial |
| `code-to-chart` + `code-to-diagram` (duplicata) | `code-documenter` | Incorporado: técnica de gerar diagrama de arquitetura a partir do grafo de imports do código (scan → extrair imports por linguagem → resolver arestas internas → escolher granularidade → limitar tamanho do scan) |
| `code-mentor` + `programming-tutor` (duplicata) | `code-documenter` | **Sem incorporação** — são tutores socráticos interativos (8 modos de ensino, log de progresso persistente), não geração de documentação. **Lacuna real**: não há skill de tutoria/mentoria interativa de programação no hub hoje |
| `domain-glossary` + `ddd-glossary-gen` (duplicata) | `architecture-designer` | Incorporado: extração de linguagem ubíqua antes de desenhar fronteiras (glossário canônico, sinônimos redundantes, um termo cobrindo dois conceitos = fronteira errada), novo passo "1b" no workflow + `references/domain-glossary.md` |
| `cross-platform-adapter` | `architecture-designer` | **Sem incorporação** — mismatch de domínio: é skill de adaptação de conteúdo para redes sociais (LinkedIn/Twitter/WeChat), nada a ver com arquitetura |
| `vibecoding-general-swarm` | `architecture-designer` | **Sem incorporação** — mecânica de orquestração multi-agente proprietária (git worktree por subagente, layout de arquivo específico); o único princípio genuíno (spec antes de implementar) já está coberto pelo "design it twice" existente |
| `http-load-profiler` + `http-load-tester` (duplicata) | `performance-profiler` | Incorporado: metodologia de rampa de concorrência escalonada + algoritmo de detecção de ponto de inflexão (4 regras: aceleração de p99, queda de eficiência de RPS/conexão, saturação, surto de erro), diferença de precisão de percentil wrk (HdrHistogram) vs. ab |
| `py-perf-analyzer` | `performance-profiler` | Incorporado: profiling combinado CPU+memória em uma única execução, diff de snapshot `tracemalloc` para isolar crescimento vs. alocação estática, injeção de `@profile` via AST para rodar `line_profiler` sem `kernprof` |
| `log-error-digest` + `log-diagnostic` (duplicata) | `debugging-wizard` | Incorporado: `references/log-analysis.md` novo — auto-detecção de formato de log, clustering de erro por normalização regex, normalização de severidade entre formatos, parsing de timestamp multi-formato, histograma de distribuição temporal |
| `conventional-commit-gen` + `smart-commit-gen` (duplicata) | `engineering-workflow` | Incorporado: heurística de path/diff-stat classifica categorias estruturais de commit (docs/test/ci/build) mas não distingue feat/fix/refactor — isso exige ler a semântica do diff |
| `git-repo-audit` + `repo-audit` (duplicata) | `code-reviewer` | Incorporado apenas: lista de formatos de credencial vazada sem padrão `nome = valor` (AWS AKIA, GitHub ghp_, Stripe sk_live_, JWT, bloco PEM etc.). **Sem incorporação** do restante — mismatch de domínio: são ferramentas de forense de repositório (hotspot de commits, ownership/blame, secret-scan de histórico completo), `code-reviewer` revisa diff/PR único, não histórico. **Lacuna real**: não há skill de forense/higiene de repositório no hub hoje |
| `code-arch-optimizer` + `deep-module-refactor` (duplicata) | `legacy-modernizer` | Incorporado apenas: framework de 4 categorias de dependência para decidir quando vale introduzir um adapter/port, princípio "substitua, não empilhe" testes (aposentar teste unitário superado quando já existe teste de fronteira). **Sem incorporação** do fluxo principal — mismatch de domínio: é revisão de arquitetura/testabilidade genérica (competição de 3+ subagentes, RFC via `gh issue create`), não migração de sistema legado. Pode caber em `architecture-designer` ou `senior-architect` — não decidido |
| `terraform-deploy-pitfalls` + `terraform-deploy-traps` (duplicata) | `terraform-engineer` | Incorporado: `references/operational-pitfalls.md` novo — armadilhas de ordenação de provisioner (timing de cloud-init, conflito local-exec/SSH, EACCES de permissão de volume, falha silenciosa de `set -e`), padrão de seed-data só no primeiro boot, colisão de nomenclatura entre ambientes, contaminação cross-ambiente de data source + anti-padrão `count` em data source, checklists de validação pré-deploy e zero-a-deploy |
| `k8s-cluster-ops` + `kubectl` (duplicata) | `kubernetes-specialist` | **Sem incorporação** — conteúdo é referência de CLI `kubectl` genérica/textbook, já coberto com mais profundidade em `references/troubleshooting.md` e `multi-cluster.md` existentes; o próprio destino prioriza YAML declarativo sobre `kubectl` imperativo |
| `pipeline-blueprint` | `ci-cd-pipeline-builder` | Incorporado: pin de imagem por SHA (não `latest`), OIDC em vez de secret de longa duração, "build once, promote the same artifact", checklist de segurança (auditoria de action de terceiros, scan de dependência/SAST, rotação de secret), tabela de estratégia de cache por ecossistema, padrões de service container, build-and-push Docker com tag SHA, detecção de mudança em monorepo, template `workflow_call` reutilizável, proteção de ambiente |
| `playwright-scraper-skill` | `playwright-expert` | **Sem incorporação** — mismatch de domínio: é toolkit de scraping anti-bot (stealth, bypass Cloudflare), não teste E2E; conteúdo equivalente já foi incorporado a `browser-automation` no Grupo E |
| `iso-27001-evidence-collection` | `iso27001-audit-prep` | Incorporado: seção "Evidence Quality Bar" — hierarquia de qualidade de evidência (export de API > relatório de sistema > export de config > screenshot > atestado) e limiares de "evidência velha" (90 dias acesso/config, 30 dias scan de vulnerabilidade, 12 meses treinamento/política/pentest) |
| `gws-best-practices` (Manus) | `google-workspace-cli` | Incorporado: quando usar `batchUpdate` (preserva comentários/sugestões) vs. gerar localmente e fazer upload com `mimeType` do Google Workspace para conversão automática; distinção `\n` (novo parágrafo) vs. `\v` (quebra suave) em Slides; prática de segurança "preferir lixeira/arquivar a exclusão permanente" |
| `persistent-computing` (Manus) | `cloud-architect` | Incorporado: matriz de decisão de tier de computação (serverless sem estado vs. instância persistente única vs. VM completa) + nota sobre estado em memória quebrar sob autoscaling horizontal em `references/gcp.md` |
| `persistent-computing` (Manus) | `devops-engineer` | Incorporado: gotchas de migração de hospedagem (OAuth redirect preso ao domínio antigo, validar round-trip funcional real e não só health check, ambiente antigo não se auto-desativa após corte) em `references/deployment-strategies.md` |
| `persistent-computing` (Manus) | `capacity-planner` | **Sem incorporação** — mismatch de domínio: `capacity-planner` é dimensionamento de headcount de operações humanas (Erlang-C), não capacidade de computação em nuvem |

**Duas lacunas resolvidas em 2026-08-23** (mesmo padrão do `browser-game-developer` e `incident-postmortem`), usuário confirmou criar as duas:

1. `code-mentor`/`programming-tutor` → **`programming-mentor` (skill nova)** — tutor socrático interativo de programação. Regra central: nunca entregar a resposta quando o aprendiz consegue chegar lá sozinho (perguntar antes de afirmar, escalar dicas gradualmente, calibrar pelo nível demonstrado — não pelo declarado, saber quando parar de sondar e responder direto, nunca fazer a lição de casa pela pessoa). 8 modos de ensino em `references/teaching-modes.md` (explicação de conceito, code review como ensino, debugging guiado, prática de algoritmo/estrutura de dados, orientação de projeto/arquitetura, coaching de design pattern, preparo de entrevista, ponte entre linguagens), mais `references/algorithm-patterns.md`, `data-structures.md`, `design-patterns.md`, `clean-code-practices.md`, `language-notes.md` (todos reescritos do zero, conhecimento genérico de CS condensado, não cópia da fonte), convenção leve de `learning-notes.md` para continuidade entre sessões, e `scripts/complexity_estimator.py` (estimador de Big-O via AST, reescrito do zero, validado via Document Lab/Docker). Dos 3 scripts da fonte, só o estimador de complexidade foi portado — os outros dois (linting de estilo/segurança e wrapper de test-runner) já são cobertos por `code-reviewer`/`secure-code-guardian` ou não agregam valor sobre o agente rodar o comando direto.
2. `git-repo-audit`/`repo-audit` → **`repo-health-auditor` (skill nova)** — três técnicas de forense de histórico git, somente leitura: análise de hotspot/churn (`scripts/hotspot-churn.sh`, com guia de interpretação: churn alto + baixa cobertura de teste = risco real, não apenas "arquivo que muda muito"), ownership/blame para roteamento de revisor (`scripts/code-ownership.sh`, explicitamente não é métrica de performance nem ferramenta de culpa), e secret-scan de histórico completo — todas as branches, inclusive commits deletados (`scripts/secret-history-scan.sh`, lista de credenciais alinhada com a já adicionada em `code-reviewer/rules/universal.md` no Grupo C, para consistência). Todos os 3 scripts foram reescritos do zero (agregação em passe único com `awk`, mais rápido que a fonte que fazia um `git log` por arquivo/autor) e testados de verdade contra o histórico deste próprio hub — o teste do secret-scan usou um repositório git descartável no scratchpad com uma chave AWS falsa e senha, deletadas num commit seguinte, confirmando que "removido depois" ainda é encontrado no histórico. A skill deixa explícito: nunca propor `filter-branch`/`filter-repo`/force-push como primeira resposta a um achado — rotacionar a credencial é sempre o primeiro passo, reescrever histórico é decisão à parte que exige confirmação explícita do usuário.

Nenhum código/config proprietário foi copiado (scripts específicos de CLI, orquestração multi-agente proprietária, mecânica de produto Manus) — só técnicas reescritas em termos genéricos.

#### Separação física: pastas-fonte movidas para `Existente-raised` / `skill-manus-raised`

As 28 pastas-fonte Kimi da tabela acima foram movidas de `work/skills-do-sandbox-separated/Existente/skills/<nome>` para `Existente-raised/skills/<nome>` (total agora 67, era 39; `Existente/skills/` ficou com 175, era 203). As 2 pastas-fonte Manus foram movidas de `work/skill-manus/<nome>` para `work/skill-manus-raised/<nome>` (total agora 15; `work/skill-manus/` ficou com 5 pastas ainda pendentes de análise: `finance-pro-playbooks`, `imagegen`, `manus-pptx`, `typst-pdf-maker`, `webdev-image-generation` — mais quarentena e itens já promovidos). **Nenhuma sessão futura deve reanalisá-las.**

### Grupo D — Documentos, mídia e apresentações (Kimi + Manus, ≈30)

Kimi: `imagegen` (14 sub-skills chart/foto/infográfico) · `board-deck-builder` (7: `business-plan-ppt`, `geo-magazine-slides`, `geo-magazine-slides-cn`, `guizang-ppt-skill`, `investor-pitch-planner`, `keynote-composer`, `pitch-deck-creator`) · `demo-video` (2: `video-compare-tool`, `video-quality-diff`) · `docx`(1) · `pdf`(1) · `theme-factory`(1).
Manus: `manus-pptx` (→ `pptx`, `slide-deck-builder`), `typst-pdf-maker` (→ `pdf`), `imagegen` (→ `.system/imagegen`), `webdev-image-generation` (→ `.system/imagegen`, `image_generation`).

### Grupo A — Conteúdo, redação e marketing (Kimi, 85) — dividido em 5 sub-lotes

| Sub-lote | Tema | Fontes | Qtd. |
|---|---|---|---:|
| A1 | Redação geral (o maior bloco isolado) | `content-creator` (27 sub-skills: `audience-adapter`, `audience-adaptive-comms`, `creative-writing`, `customer-reply-craft`, `general-writing` e variantes de gênero, `longread`, `podcast-episode-writer`, `rhetoric-speech-craft`, `short-video-script`, `support-response-writer`, `video-outline-planner`, `wechat-post-craft`, `x-thread-crafter`, `xhs-note-creator`, `zhihu-viral-answer`) | 27 |
| A2 | Copywriting e e-mail marketing | `copywriting`(9), `email-template-builder`(4), `email-drafter`(2), `ad-creative`(1) | 16 |
| A3 | Pesquisa, relatórios e atas | `report`(8), `litreview`(7), `research`(6), `market-research`(2), `competitive-intel`(2), `meeting-analyzer`(2) | 27 |
| A4 | Edição, humanização e currículo | `humanizer`(3), `copy-editing`(2), `resume`(2), `md-document`(1) | 8 |
| A5 | Marketing de página, SEO e marca | `landing-page-generator`(2), `seo-audit`(2), `brand-guidelines`(2), `content-strategy`(1) | 7 |

### Grupo B — Produto, negócio e financeiro (Kimi + Manus, 58) — dividido em 3 sub-lotes

| Sub-lote | Tema | Fontes | Qtd. |
|---|---|---|---:|
| B1 | Pesquisa financeira e investimento | `research-finance`(24), `business-investment-advisor`(3), `financial-analyst`(2), `finance-skills`(1), Manus `finance-pro-playbooks`(1) | 31 |
| B2 | Produto, planejamento e capacidade | `agile-product-owner`(6), `capacity-planner`(4), `cpo-advisor`(2), `code-to-prd`(2), `interview-system-designer`(2) | 16 |
| B3 | Estratégia, decisão e risco | `decide`(2), `challenge`(2), `churn-prevention`(2), `pricing-strategy`(2), `compliance-readiness`(2), `risk-management-specialist`(1) | 11 |

### Grupo F — Aprendizagem e dados/estatística (Kimi, 12)

`statistical-analyst` (7: `auto-hypothesis-test`, `auto-stat-test`, `corr-insight`, `correlation-auditor`, `outlier-scan`, `regression-insight`, `regression-modeler`), `learning-path-generator` (3: `anki-card-maker`, `bloom-quiz-maker`, `flashcard-studio`), `data-quality-auditor` (2: `dataset-health-audit`, `dataset-quality-audit`).

### Grupos H, I, J

Ver seções "Skills `Nova` ainda pendentes" (H), "Skills específicas do produto/runtime Kimi — terceiro momento" (I) e "Em quarentena" (J) mais abaixo neste arquivo — conteúdo inalterado, só a posição na fila de execução mudou conforme a ordem acima.

## Incorporações Manus da sessão de 2026-08-20 (projeto Laravel + React)

Segunda rodada da mesma sessão, repetindo o processo com o pacote Manus (`work/skill-manus/`). Analisadas as 7 skills com maior aderência a um projeto Laravel + React (site + sistema); deixadas de fora deliberadamente por não serem núcleo do projeto: `finance-pro-playbooks`, `game-dev`, `gws-best-practices`, `manus-pptx`, `typst-pdf-maker`, `skill-creator`, `webdev-readme-mobile`, `webdev-readme-mobile-backend`, `persistent-computing`, `builtin-llm-models`, `webdev-llm-integration`, `imagegen`, `webdev-image-generation` (seguem na fila normal, sem mudança de status).

| Fonte Manus | Destino no hub | Resultado |
|---|---|---|
| `webdev-readme-fullstack` | `fullstack-guardian` | Incorporado: disciplina UTC-no-armazenamento (conversão local só na exibição), padrão "arquivo por referência, nunca BLOB", camadas de autorização como middleware nomeado |
| `webdev-readme-static` | `frontend-design` | Incorporado: tabela de timing/easing de motion por tipo de interação, classe de bug "SVG divider vazando fundo da seção anterior" (verificado: resto do conteúdo já coberto pelas melhorias Kimi da rodada anterior) |
| `webdev-readme-fullstack` + `webdev-readme-static` + `webdev-ssr-conversion` | `react-expert` | Incorporado: loop infinito de refetch por referência instável em query key, modelo de dois modos de falha de hidratação (texto se autocorrige, atributo nunca se autocorrige e falha silenciosamente em produção), pitfalls de Radix/shadcn/router |
| `webdev-file-storage` | `cloud-architect` | Incorporado: `references/storage.md` novo — soft delete via desreferenciamento + lifecycle policy, em vez de delete síncrono na API de storage |
| `webdev-custom-dockerfile` | `docker-development` | Incorporado: orçamento de build cache "cold" por estágio em builders gerenciados, invalidação de cache por bloco `ENV` de secrets, inversão de imagem base para múltiplos runtimes, Pattern 4 (browser headless em container), aviso musl×glibc no Pattern 1 |
| `automation-and-scheduling` + `webdev-periodic-updates` | `monitoring-expert` | Incorporado: `references/scheduled-jobs-reliability.md` novo — checklist de confiabilidade para jobs recorrentes (estado incremental, idempotência, política de retry, aprovação humana) + contrato idempotente de handler com status HTTP como contrato de retry e identificação de registro por token assinado, nunca por `req.body` |
| `automation-and-scheduling` + `webdev-periodic-updates` | `workflow-builder` | **Sem incorporação** — `workflow-builder` é sobre autoria de scripts de orquestração de sub-agentes do Claude Code, domínio de produto diferente de agendamento de trabalho recorrente numa aplicação web; nenhuma sobreposição genuína |
| `webdev-ssr-conversion` | `nextjs-developer` | Incorporado (condicional — só relevante se o projeto adotar Next.js/SSR em vez de SPA pura): XSS em `generateMetadata` com dado de CMS/banco não sanitizado, `Cache-Control` diferenciado para HTML dependente de sessão, cross-ref ao modelo de dois modos de hidratação |
| `webdev-ssr-conversion` | `senior-fullstack` | **Sem incorporação** — nenhum achado distinto do já coberto em `fullstack-guardian` |

Nenhum código/config proprietário Manus foi copiado (proxies internos, helpers `manus-*`, limites de créditos, templates de scaffold) — só princípios reescritos nos termos do hub/Laravel. Consultado também `work/skill-manus-review/SECURITY.md`: nenhuma das 7 fontes acima está na lista de achados de risco alto/médio dessa revisão.

### Separação física: pastas-fonte Manus movidas para `skill-manus-raised`

As 7 pastas-fonte Manus da tabela acima foram movidas fisicamente de `work/skill-manus/<nome>` para `work/skill-manus-raised/<nome>` (mesmo princípio da separação Kimi documentada abaixo — `work/` é gitignored, então é só movimentação em disco). **Nenhuma sessão futura deve reanalisá-las.**

Pastas movidas (7): `webdev-readme-fullstack`, `webdev-readme-static`, `webdev-file-storage`, `webdev-custom-dockerfile`, `automation-and-scheduling`, `webdev-periodic-updates`, `webdev-ssr-conversion`.

`work/skill-manus/` ficou com 25 pastas restantes (32 originais − 7 movidas), incluindo `INVENTARIO.md` e as 10 já promovidas anteriormente (`manus-api`, `manus-config`, `music-prompter`, `read-special-images`, `tts-prompter`, `webdev-data-api`, `webdev-manus-oauth`, `webdev-maps-integration`, `webdev-owner-notifications`, `webdev-voice-transcription` — ver tabela "Skills do pacote já promovidas" abaixo) e as 13 ainda fora de escopo desta rodada listadas acima.

## Incorporações da sessão de 2026-08-20 (projeto Laravel + React)

Análise e incorporação de melhorias concretas — nenhum código Kimi copiado, apenas princípios reescritos — motivada pelo início de um projeto Laravel + React. Estas entradas Kimi **não devem voltar à fila de análise**:

| Fonte Kimi | Destino no hub | Resultado |
|---|---|---|
| `webapp-building`, `webapp-building-swarm`, `vibecoding-webapp-swarm` | `frontend-design` | Incorporado: Fase 0 (decomposição para sites grandes), contrato Layout/routing, contrato Navbar, regras de performance de animação, manifesto de assets |
| `design-system-builder`, `theme-kit` | `design-system` | Incorporado: extensão opcional de dark mode variant (`references/dark_mode_variants.md`), 10 presets de tema (`references/preset_themes.md`) |
| `interface-design-lab` | `canvas-design` | Incorporado: exploração de 2-3 direções concorrentes antes de comprometer-se |
| `ui-blueprint` | — | Sem incorporação: redundante com `design-system-builder`, mesma pipeline, nada de novo |
| `backend-building`, `backend-building-swarm` | `architecture-designer` | Incorporado só o princípio (fontes sem licença, stack Kimi proprietário): "design it twice" com critérios de profundidade de módulo, camadas de autorização público/autenticado/admin, recuperação de migração sem `DROP TABLE` |
| `route-to-openapi`/`api-doc-gen`, `api-shape-explorer` | `api-designer` | Incorporado: verificação de deriva spec↔código via `route:list`, critérios de profundidade/simplicidade aplicados a modelagem de recurso |
| `database-inspector`/`database-scout`, `sql-insight`/`sql-tutor` | `database-optimizer` | Incorporado: checklist de 13 anti-padrões de SQL, limiar de 10x para estatísticas obsoletas, geração de ER diagram via introspecção, nota de conexão somente-leitura para tooling |
| `code-safety-audit`/`code-vuln-audit`, `secure-code-review`/`web-security-audit` | `secure-code-guardian` | Incorporado: scanner de padrões de segredo + entropia, `unserialize()` inseguro em PHP, Audit Workflow (RED/YELLOW/GREEN, cobertura das 10 categorias), seções A04 Insecure Design e A10 SSRF |
| `code-safety-audit`/`code-vuln-audit`, `secure-code-review`/`web-security-audit` | `ai-security` | **Sem incorporação** — conteúdo é segurança de app web genérica, fora do escopo real de `ai-security` (prompt injection, jailbreak, model inversion); confirmado e descartado deliberadamente |
| `software-testing-guide`/`test-suite-architect` | `api-test-suite-builder` | Incorporado: convenção de severidade P0-P4 com SLA, Quality Gates com limiares objetivos, princípio de fonte única de verdade |
| `split-test-evaluator` | — | Sem incorporação: é ferramenta de teste A/B estatístico, destino correto seria `ab-test-setup`, fora do escopo desta rodada |
| `tdd-coach`/`test-driven-dev` | `tdd-guide` | Incorporado: anti-padrão horizontal slicing vs. tracer bullet, regra "mock só na fronteira", design de interface estilo SDK, critérios de deep module, checklist de refatoração pós-TDD, exemplo de verificação via interface, checklist por ciclo |
| MariaDB (não era do lote Kimi/Manus, pedido direto do usuário) | `database-optimizer` | Incorporado: `references/mariadb-tuning.md` + seção "MariaDB vs MySQL" no SKILL.md |

**Ainda pendente do lote arquitetura/API**: `cross-platform-adapter`, `ddd-glossary-gen`, `domain-glossary`, `vibecoding-general-swarm` (destino `architecture-designer`) não foram analisados nesta sessão — só `backend-building`/`backend-building-swarm` o foram. Seguem na fila "Existente aguardando análise" abaixo.

### Separação física: pastas-fonte movidas para `Existente-raised`

As 25 pastas-fonte Kimi listadas na tabela acima (as que tiveram decisão tomada — incorporadas ou explicitamente descartadas com motivo registrado) foram movidas fisicamente de:

`work/skills-do-sandbox-separated/Existente/skills/<nome>`

para:

`work/skills-do-sandbox-separated/Existente-raised/skills/<nome>`

Isso separa fisicamente o que já foi "elevado" (raised) — analisado e cuja decisão (incorporar ou descartar) já está registrada e aplicada no hub — do que ainda está na fila de análise em `Existente/skills/`. **Nenhuma sessão futura deve reanalisar o conteúdo de `Existente-raised/`**; se precisar consultar o que foi extraído de uma dessas pastas, a tabela acima e o histórico de commits do hub (`git log --oneline -- skills/`) são a referência.

Pastas movidas (25): `webapp-building`, `webapp-building-swarm`, `vibecoding-webapp-swarm`, `design-system-builder`, `theme-kit`, `interface-design-lab`, `ui-blueprint`, `backend-building`, `backend-building-swarm`, `route-to-openapi`, `api-doc-gen`, `api-shape-explorer`, `database-inspector`, `database-scout`, `sql-insight`, `sql-tutor`, `code-safety-audit`, `code-vuln-audit`, `secure-code-review`, `web-security-audit`, `software-testing-guide`, `split-test-evaluator`, `test-suite-architect`, `tdd-coach`, `test-driven-dev`.

`Existente/skills/` ficou com 217 pastas de topo ainda aguardando análise (era ~242 antes da separação, contando também as 25 acima).

Fontes analisadas:

- `work/skill-manus/`
- `work/skills-do-sandbox/`
- `work/skills-do-sandbox-stage/`
- `work/skills-do-sandbox-separated/`

Este arquivo registra skills de pacotes externos que ainda **não foram promovidas como pastas próprias** para `skills/`. As skills abaixo não devem ser copiadas diretamente: algumas têm sobreposição com capacidades existentes e devem ser usadas como fonte de aprimoramento; outras são específicas de uma ferramenta/runtime e devem ficar separadas para decisão posterior.

> **Contexto recuperado:** todo o pacote `work/skills-do-sandbox*` é originário do Kimi. A pasta `work/skills-do-sandbox-separated/Kimi/` contém somente as seis skills classificadas como **específicas do produto/runtime Kimi**; ela não representa o universo total das skills do Kimi.

## Resumo

| Situação | Quantidade |
|---|---:|
| Manus: aguardando incorporação seletiva em skills existentes | 5 (20 originais − 15 já elevadas: 7 em 2026-08-20, 6 no Grupo G em 2026-08-22, 2 no Grupo C em 2026-08-23) |
| Manus: em quarentena | 1 |
| Kimi: skills `Existente` aguardando análise de aprimoramento | 175 (254 originais − 79 já elevadas: 25 em 2026-08-20, 14 no Grupo E + 28 no Grupo C em 2026-08-23) |
| Kimi: skills `Nova` aguardando decisão, reescrita ou retomada | 12 |
| Kimi: específicas do produto/runtime, reservadas para terceiro momento | 6 |
| **Total Kimi ainda pendente** | **193** |
| **Total geral ainda pendente** | **199** |

> Os números originais (254/272/293) e a reconciliação de 354 abaixo são o snapshot histórico anterior à sessão de 2026-08-20. As 25 pastas movidas para `Existente-raised/` (seção acima) saíram da fila ativa — a tabela de reconciliação abaixo não foi reescrita retroativamente para não arriscar erro aritmético, mas essas 25 entradas nela listadas já estão resolvidas.

# Skills Kimi ainda não promovidas

Fontes analisadas: todo o conjunto `work/skills-do-sandbox*`.

## Reconciliação das 354 skills do pacote Kimi

| Situação | Entradas-fonte | Resultado |
|---|---:|---|
| Incorporadas ao hub | 80 | Consolidadas nas skills `localization-toolkit`, `citation-toolkit` e `gitlab-cli` |
| Duplicidades internas encerradas sem promoção própria | 2 | `speech-synthesis` absorvida pela análise de `edge-tts`; `sunlight-analysis` absorvida pela análise de `sun-path` |
| `Existente` aguardando análise de aprimoramento | 254 | Comparar com a skill correspondente do hub e propor melhorias técnicas e de segurança |
| `Nova` aguardando decisão, reescrita ou retomada | 12 | Manter nas filas já decididas nesta sessão |
| Específicas do produto/runtime Kimi | 6 | Manter separadas para um terceiro momento |
| **Total reconciliado** | **354** | Cada entrada aparece em exatamente uma situação |

### Entradas Kimi já incorporadas ao hub

Estas entradas não devem voltar à fila de análise como skills independentes:

| Entradas-fonte do pacote Kimi | Quantidade | Destino no hub |
|---|---:|---|
| `localization-toolkit`, `locale-guard` | 2 | `localization-toolkit` |
| `cite-style-converter`, `ref-style-converter` | 2 | `citation-toolkit` |
| `gitlab-cli-guide` e suas 37 entradas; `gitlab-cli-skills` e suas 37 entradas | 76 | `gitlab-cli` |
| **Total incorporado** | **80** | 3 skills consolidadas no hub |

## Skills `Nova` ainda pendentes

| Skill Kimi original | Status decidido | Próxima ação |
|---|---|---|
| `adhd-assistant` | Definir depois | Deixar para o final de todas as skills por estar fora da prioridade técnica |
| `adhd-daily-planner` | Definir depois | Avaliar junto com `adhd-assistant`, também fora da prioridade técnica |
| `batch-download` | Em espera | Reaproveitar o padrão dentro de skills que precisem de coleta/download em lote; não promove download segmentado de um único arquivo |
| `email-to-calendar` | Em espera | Reescrever com conectores reais, privacidade e confirmação antes de criar eventos |
| `whatsapp-integration` | Em espera | Retomar em lote específico de mensageria e integrações externas |
| `edge-tts` | Reescrever depois | Criar abordagem agnóstica de provedor, com proteção para texto sensível enviado a serviço externo |
| `imap-smtp-email` | Reescrever depois | Adicionar política de credenciais, confirmação de envio e testes com fixtures |
| `r2-upload` | Reescrever depois | Adaptar para upload seguro R2/S3, proteção de segredos e confirmação de destino |
| `storage-analyzer-khazix` | Reescrever depois | Tornar read-only por padrão e isolar qualquer exclusão atrás de confirmação explícita |
| `sun-path` | Reescrever depois | Revisar licença, dependências e validar os scripts via Document Lab |
| `translation-craft` | Reescrever depois | Refazer o conteúdo técnico porque a tradução automática ficou corrompida |
| `xindaya-translator` | Reescrever depois | Reavaliar alinhamento técnico e refazer o conteúdo traduzido |

## Skills `Existente` aguardando análise de aprimoramento

As 254 skills abaixo já possuem sobreposição funcional material com o hub. Elas não devem ser promovidas como cópia: cada grupo deve ser comparado com o destino indicado para extrair melhorias concretas, sempre com revisão técnica, de segurança, licença e portabilidade entre ChatGPT/Codex e Claude.

| Destino no hub | Qtd. | Skills-fonte do pacote Kimi |
|---|---:|---|
| `ad-creative` | 1 | `ad-creative` |
| `administrative-workflow` | 2 | `process-doc`, `sop-writer` |
| `agent-workflow-designer` | 1 | `swarm-workspace` |
| `agile-product-owner` | 6 | `iteration-planner`, `project-sizing-guide`, `sprint-plan-builder`, `story-map-builder`, `user-story-canvas`, `workload-calculator` |
| `ai-security` | 4 | `code-safety-audit`, `code-vuln-audit`, `secure-code-review`, `web-security-audit` |
| `api-designer` | 3 | `api-doc-gen`, `api-shape-explorer`, `route-to-openapi` |
| `api-test-suite-builder` | 3 | `software-testing-guide`, `split-test-evaluator`, `test-suite-architect` |
| `architecture-designer` | 6 | `backend-building`, `backend-building-swarm`, `cross-platform-adapter`, `ddd-glossary-gen`, `domain-glossary`, `vibecoding-general-swarm` |
| `board-deck-builder` | 7 | `business-plan-ppt`, `geo-magazine-slides`, `geo-magazine-slides-cn`, `guizang-ppt-skill`, `investor-pitch-planner`, `keynote-composer`, `pitch-deck-creator` |
| `brand-guidelines` | 2 | `brand-name-forge`, `brand-naming-lab` |
| `browser-automation` | 4 | `browse`, `fast-browser-use`, `rust-browser-pilot`, `smart-web-scraper` |
| `business-investment-advisor` | 3 | `fundraising-bp-planner`, `investor-letter-writer`, `vc-industry-research` |
| `canvas-design` | 2 | `interface-design-lab`, `ui-blueprint` |
| `capacity-planner` | 4 | `chrono-flow`, `gantt-chart-builder`, `gantt-planner`, `timeline-builder` |
| `challenge` | 2 | `cross-examine`, `deep-probe` |
| `churn-prevention` | 2 | `churn-prevention`, `retention-manager` |
| `ci-cd-pipeline-builder` | 1 | `pipeline-blueprint` |
| `code-documenter` | 6 | `code-mentor`, `code-to-chart`, `code-to-diagram`, `dev-guide-generator`, `dev-guide-writer`, `programming-tutor` |
| `code-reviewer` | 2 | `git-repo-audit`, `repo-audit` |
| `code-to-prd` | 2 | `idea-to-prd`, `product-spec-writer` |
| `competitive-intel` | 2 | `competitive-seo-intel`, `competitor-analysis` |
| `compliance-readiness` | 2 | `compliance-review-planner`, `regulatory-audit-generator` |
| `content-creator` | 27 | `audience-adapter`, `audience-adaptive-comms`, `creative-writing`, `customer-reply-craft`, `general-writing`, `general-writing/_fallback`, `general-writing/drama`, `general-writing/essay`, `general-writing/fanfiction`, `general-writing/fiction`, `general-writing/game-writing`, `general-writing/letter`, `general-writing/lyrics`, `general-writing/murder-mystery`, `general-writing/poetry`, `general-writing/screenplay`, `general-writing/trpg`, `longread`, `podcast-episode-writer`, `rhetoric-speech-craft`, `short-video-script`, `support-response-writer`, `video-outline-planner`, `wechat-post-craft`, `x-thread-crafter`, `xhs-note-creator`, `zhihu-viral-answer` |
| `content-strategy` | 1 | `podcast-blueprint` |
| `contract-reviewer` | 5 | `legal-contract-gen`, `legal-risk-analyzer`, `legal-risk-assessment`, `tos-clause-scanner`, `tos-risk-checker` |
| `copy-editing` | 2 | `copy-editing`, `copy-editor` |
| `copywriting` | 9 | `ad-copywriter`, `campaign-plan`, `campaign-planner`, `copywriting`, `ecom-copy-assistant`, `ecom-listing-copywriter`, `marketing-writer`, `seo-content-writer`, `seo-copywriting-guide` |
| `cpo-advisor` | 2 | `okr-planner`, `okr-strategist` |
| `data-quality-auditor` | 2 | `dataset-health-audit`, `dataset-quality-audit` |
| `database-optimizer` | 4 | `database-inspector`, `database-scout`, `sql-insight`, `sql-tutor` |
| `debugging-wizard` | 2 | `log-diagnostic`, `log-error-digest` |
| `decide` | 2 | `weighted-scorer`, `weighted-scoring` |
| `demo-video` | 2 | `video-compare-tool`, `video-quality-diff` |
| `design-system` | 2 | `design-system-builder`, `theme-kit` |
| `docx` | 1 | `docx` |
| `email-drafter` | 2 | `pro-email-composer`, `professional-email-composer` |
| `email-template-builder` | 4 | `email-newsletter-builder`, `html-email-builder`, `html-mail-builder`, `html-mailer-builder` |
| `engineering-workflow` | 2 | `conventional-commit-gen`, `smart-commit-gen` |
| `finance-skills` | 1 | `cn-finance-data` |
| `financial-analyst` | 2 | `cashflow-valuation`, `discounted-cashflow-model` |
| `frontend-design` | 3 | `vibecoding-webapp-swarm`, `webapp-building`, `webapp-building-swarm` |
| `humanizer` | 3 | `humanizer`, `humanizer-zh`, `humanizer-zh-by-guizang` |
| `imagegen` | 14 | `about-me-avatar`, `baoyu-infographic`, `chart-gen`, `chart-image`, `data-viz-gen`, `data-viz-renderer`, `fashion-sketch`, `fashion-sketch-cn`, `journalistic-portrait`, `journalistic-portrait-cn`, `photo-magazine`, `photo-magazine-cn`, `retro-tech-illustration`, `retro-tech-illustration-cn` |
| `inbox-triage` | 1 | `email-manager` |
| `incident-response` | 2 | `incident-retrospective`, `incident-review-guide` |
| `interview-system-designer` | 2 | `interview-simulator`, `mock-interview-drill` |
| `iso27001-audit-prep` | 1 | `iso-27001-evidence-collection` |
| `kubernetes-specialist` | 2 | `k8s-cluster-ops`, `kubectl` |
| `landing-page-generator` | 2 | `landing-page-scaffold`, `lp-proto-gen` |
| `learning-path-generator` | 3 | `anki-card-maker`, `bloom-quiz-maker`, `flashcard-studio` |
| `legacy-modernizer` | 2 | `code-arch-optimizer`, `deep-module-refactor` |
| `litreview` | 7 | `academic-paper-reviewer`, `paper-review-coach`, `paper-writing`, `research-paper-refiner`, `scholarly-writing-refiner`, `sci-paper`, `sci-paper-cn` |
| `market-research` | 2 | `market-research-brief`, `primary-market-research` |
| `md-document` | 1 | `obsidian-markdown` |
| `meeting-analyzer` | 2 | `meeting-recap`, `structured-minutes` |
| `pdf` | 1 | `pdf` |
| `performance-profiler` | 3 | `http-load-profiler`, `http-load-tester`, `py-perf-analyzer` |
| `playwright-expert` | 1 | `playwright-scraper-skill` |
| `pricing-strategy` | 2 | `pricing-advisor`, `pricing-strategy` |
| `report` | 8 | `astro-observation-report`, `astro-observation-report-cn`, `financial-report-reader`, `interactive-research-report-en`, `market-insight-report`, `report-writing`, `work-recap-writer`, `work-report-writer` |
| `research` | 6 | `content-research-writer`, `deep-research`, `deep-research-swarm`, `research-advisor`, `research-writer`, `scientific-problem-selection` |
| `research-finance` | 24 | `commodities-outlook`, `commodity-research-outlook`, `earnings-review-note`, `equity-earnings-review`, `equity-research`, `equity-research-report`, `equity-research-report-cn`, `equity-researcher`, `event-etf-study`, `financial-ratio-toolkit`, `financial-statement-analyzer`, `fund-risk-analyzer`, `fund-risk-compare`, `investment-memo`, `quick-event-etf-study`, `quick-strategy-backtest`, `stock-finance-profiler`, `stock-research-report`, `stock-research-report-cn`, `stock-signal-analyzer`, `stock-tech-analysis`, `trading-strategy-backtest`, `value-invest-scorer`, `value-investing-scorecard` |
| `resume` | 2 | `cv-tailor`, `resume-craft` |
| `risk-management-specialist` | 1 | `risk-heatmap` |
| `saas-metrics-coach` | 2 | `saas-analyzer`, `saas-metrics-coach` |
| `seo-audit` | 2 | `seo-analyzer`, `seo-audit` |
| `skill-creator` | 3 | `nuwa-by-huashu`, `skill-creator`, `skill-creator-swarm` |
| `statistical-analyst` | 7 | `auto-hypothesis-test`, `auto-stat-test`, `corr-insight`, `correlation-auditor`, `outlier-scan`, `regression-insight`, `regression-modeler` |
| `tdd-guide` | 2 | `tdd-coach`, `test-driven-dev` |
| `terraform-engineer` | 2 | `terraform-deploy-pitfalls`, `terraform-deploy-traps` |
| `theme-factory` | 1 | `theme-factory` |
| `xlsx` | 1 | `xlsx` |

## Skills específicas do produto/runtime Kimi — terceiro momento

Fonte de separação: `work/skills-do-sandbox-separated/Kimi/skills/`.

Nenhuma das skills Kimi abaixo existe atualmente como pasta própria em `skills/`. Elas devem permanecer separadas para análise em momento específico de Kimi/Moonshot, porque parte do conteúdo depende de runtime, DSL, iframe, CLI ou contratos próprios do Kimi.

### Resumo do terceiro momento

| Situação | Quantidade |
|---|---:|
| Aguardando reescrita/curadoria para possível reaproveitamento | 4 |
| Duplicidade interna do pacote Kimi | 1 |
| Específica de produto/runtime Kimi | 1 |
| Total separado para o terceiro momento | 6 |

### Lista específica

| Skill Kimi original | Status | Destino(s) sugerido(s) no hub | Conteúdo aproveitável / motivo |
|---|---|---|---|
| `kimi-design` | Reescrever/curar antes de promover | `canvas-design`, `explainer-graphic`, `brand-guidelines`, `pptx` | DSL `.pptd` para peças visuais, cartazes, infográficos, resumes, tabelas e charts. Não copiar diretamente porque impõe uso obrigatório do DSL Kimi e proíbe outras ferramentas de imagem. |
| `kimi-find-skills` | Reescrever/curar antes de promover | `agenthub`, `skill-installer`, `operation-router` | Workflow de descoberta de skills e recomendação de capacidade. Pode aprimorar busca/roteamento, mas precisa ser adaptado ao hub unificado. |
| `kimi-help-center` | Específica de produto Kimi | `openai-docs` apenas como referência de padrão, ou futura `kimi-help` se houver necessidade | Help center de produto Kimi/Moonshot: Agent mode, Kimi Code, API, Docs/Sheets, PPT/Slides, billing e conta. Não promover no hub técnico geral sem decisão explícita sobre suporte a produto Kimi. |
| `kimi-skills-finder` | Duplicidade interna | `agenthub`, `skill-installer`, `operation-router` | Variante chinesa/localizada de `kimi-find-skills`. Manter como fonte secundária; não promover separadamente. |
| `kimi-slides` | Reescrever/curar antes de promover | `pptx`, `md-slides`, `board-deck-builder`, `presentations:Presentations` | DSL `.pptd`, templates/design systems e conversão PPTX→DSL. Alto potencial, mas depende de CLI/contrato Kimi e assets volumosos; avaliar licenciamento e compatibilidade antes de copiar. |
| `kimi-widget` | Reescrever/curar antes de promover | `canvas-design`, `frontend-design`, `explainer-graphic` | Sistema de widgets inline em iframe com design system próprio. Útil como referência para mini-interfaces/visualizações, mas depende do runtime Kimi e de CSS/assets específicos. |

### Ordem sugerida para o terceiro momento

1. Analisar `kimi-slides` primeiro, porque tem maior potencial de reaproveitamento em `pptx`/`md-slides`, mas também maior risco por DSL, CLI e assets.
2. Analisar `kimi-design` em seguida, separando princípios de composição visual do DSL proprietário.
3. Consolidar `kimi-find-skills` e `kimi-skills-finder` em melhorias para descoberta/roteamento de skills.
4. Manter `kimi-widget` como referência de visualizações inline, sem promover runtime/iframe Kimi.
5. Manter `kimi-help-center` fora da fila principal até haver decisão explícita de criar suporte de produto Kimi no hub.

# Skills Manus ainda não promovidas

## Aguardando aprimoramento de skills existentes

| Skill Manus original | Destino(s) sugerido(s) no hub | Conteúdo aproveitável |
|---|---|---|
| `automation-and-scheduling` | `workflow-builder`, `monitoring-expert`, `operation-router` | Matriz de decisão entre execução determinística ou com IA, polling ou webhook, frequência, persistência, interface e custo. |
| `builtin-llm-models` | `llm-cost-optimizer`, `prompt-engineer` | Seleção de modelos por capacidade, saída estruturada, visão, ferramentas e concorrência limitada. |
| `finance-pro-playbooks` | `financial-analyst`, `research-finance`, `finance-skills` | Hierarquia de fontes, disciplina de períodos fiscais, verificações de modelos e padrões de entregáveis. |
| `game-dev` | `game-developer` | Etapas de alvo visual, decomposição de riscos, planejamento de assets e verificação jogável. |
| `gws-best-practices` | `google-workspace-cli` | Paginação, leitura antes de escrita, segurança de atualizações parciais e tratamento de IDs. |
| `imagegen` | `.system/imagegen` | Matriz de roteamento visual, receitas de prompt e checklist de qualidade ainda não cobertos. |
| `manus-pptx` | `pptx`, `slide-deck-builder` | Princípios independentes de formato sobre layout e validação; não importar a sintaxe XML proprietária sem suporte. |
| `persistent-computing` | `cloud-architect`, `devops-engineer`, `capacity-planner` | Matriz de decisão sobre persistência, processos contínuos, hospedagem e capacidade. |
| `skill-creator` | `.system/skill-creator` | Comparar padrões de workflow, validação, concisão e divulgação progressiva. |
| `typst-pdf-maker` | `pdf` | Typst como renderizador opcional, ritmo de layout e ciclo de renderização/revisão. |
| `webdev-custom-dockerfile` | `docker-development` | Contexto de build, injeção segura de segredos e separação de dependências de build e runtime. |
| `webdev-file-storage` | `cloud-architect`, `fullstack-guardian` | Validação de uploads, URLs assinadas, retenção, autorização e segurança de armazenamento. |
| `webdev-image-generation` | `.system/imagegen`, `image_generation` | Controles de integração server-side e seleção de modelos, removendo helpers exclusivos do Manus. |
| `webdev-llm-integration` | `claude-api`, `llm-cost-optimizer`, `prompt-engineer` | Streaming, saída estruturada, timeout, retry e limites de chamadas de ferramentas. |
| `webdev-periodic-updates` | `monitoring-expert`, `workflow-builder` | Idempotência, prevenção de sobreposição, retries, fusos horários e observabilidade de tarefas periódicas. |
| `webdev-readme-fullstack` | `senior-fullstack`, `fullstack-guardian` | Práticas independentes de template para autenticação, APIs, acessibilidade e testes. |
| `webdev-readme-mobile` | `react-native-expert` | Práticas Expo, acessibilidade móvel e testes por plataforma, após verificação das versões. |
| `webdev-readme-mobile-backend` | `react-native-expert`, `senior-fullstack` | Contratos mobile/backend, fronteiras de autenticação e comportamento de APIs com conectividade instável. |
| `webdev-readme-static` | `frontend-design`, `react-expert` | Design tokens, responsividade, acessibilidade e reutilização de componentes. |
| `webdev-ssr-conversion` | `react-expert`, `nextjs-developer` | Segurança de SSR, invariantes de hidratação, cache de dados privados e validação para crawlers. |

## Em quarentena

### `data-backup-restoration`

- Motivo: contém datas, prazos e consequências de exclusão/restauração específicos de uma mudança de serviço Manus em agosto de 2026.
- Risco: orientação desatualizada ou não confirmada pode contribuir para perda de dados ou decisões incorretas sobre contas.
- Condição para reavaliação: confirmar cada regra em fontes oficiais acessíveis e atuais; mesmo confirmada, preferir documentação de suporte temporária em vez de uma skill permanente.

## Skills do pacote já promovidas

Para evitar reanálise e duplicação, estas entradas do pacote Manus já possuem destino no hub:

| Skill original | Skill promovida |
|---|---|
| `manus-api` | `manus-api` |
| `manus-config` | `manus-config` |
| `webdev-data-api` | `manus-webdev-data-api` |
| `webdev-owner-notifications` | `manus-webdev-owner-notifications` |
| `music-prompter` | `music-prompter` |
| `read-special-images` | `read-special-images` |
| `tts-prompter` | `tts-prompter` |
| `webdev-manus-oauth` | `oauth-redirect-security` |
| `webdev-maps-integration` | `map-integration` |
| `webdev-voice-transcription` | `speech-transcription` |

## Próxima ordem sugerida

1. Consolidar `automation-and-scheduling` e `webdev-periodic-updates` nos destinos de automação e monitoramento.
2. Consolidar as quatro referências WebDev gerais nas skills de frontend, full-stack e React Native.
3. Consolidar `finance-pro-playbooks`, devido ao volume e ao potencial de duplicação entre três skills financeiras.
4. Revisar os aprimoramentos de imagem, PDF, Docker, armazenamento, LLM e Google Workspace em lotes menores.
5. Manter `data-backup-restoration` fora da fila de promoção enquanto estiver em quarentena.

## Orquestradores de área e o contrato de loop (2026-12-29)

O pedido foi portar o `loop-library` do upstream e converter os roteadores de
área em orquestradores. Ambos feitos; quatro commits locais
(`7c8cec9`, `5cf5510`, `d69efc3`, `e4932a4`).

### O que o loop-library é, e de quem

`skills/lpbc_loop-library` veio de `alirezarezvani/claude-skills` v2.14.1, que
por sua vez o vendoriza **verbatim** de `Forward-Future/loop-library`. A
licença é **MIT © 2026 Forward Future**, não do Alireza — foi essa checagem que
evitou atribuir o pacote à fonte errada. O `README.md` da pasta lista os dois
únicos desvios do hub (prefixo `lpbc_` no `name`, aviso do protocolo após o H1)
para que um re-vendor consiga reaplicá-los. `LEARNINGS.md` já nasce com a lição
L-001: não editar a skill no lugar.

Os loops publicados **não** estão no repositório e nem no upstream original:
ficam num catálogo vivo em `signals.forwardfuture.ai`, buscado em tempo de
execução. Logo, *achar* um loop publicado toca um serviço externo; descobrir,
auditar e desenhar loops funciona offline.

O contrato que interessa ao hub: **Observe → Choose → Act → Verify → Record →
Repeat-or-stop**, com estados terminais nomeados (success, clean no-op,
blocked, approval-required, exhausted, stagnated) e a regra de que erro ou
orçamento esgotado nunca é reportado como sucesso.

### Como os 12 roteadores viraram orquestradores

Levantamento prévio: dos 12 roteadores de área, **3 já declaravam
`context: fork`** (`business-operations-skills`, `commercial-skills`,
`research-ops-skills`) e **nenhum tinha script**. O upstream só construiu
roteador determinístico para 3 domínios (`pm`, `product`, `linkedin`); os
demais ficaram em prosa. O hub agora tem os 12.

Cada `SKILL.md` ganhou duas seções logo após o aviso do protocolo:

- **Route the request (deterministic)** — manda classificar a meta com o
  script próprio antes de responder. Exit 0 roteia, exit 2 faz UMA pergunta
  nomeando os candidatos, exit 3 cai no mapa em prosa que já existia. O mapa
  foi **mantido** de propósito: é o fallback, então uma tabela magra degrada
  para o comportamento de hoje em vez de errar o destino.
- **Delivery loop** — amarra a entrega ao contrato do `lpbc_loop-library`.

Nove ganharam `context: fork`. São 108 lanes nos 12, e as 108 apontam para
skill que existe em disco (verificado, não presumido).

### De onde vêm as palavras-chave

Nada foi inventado nem copiado de outro repositório. `derive_lanes.py` extrai
n-gramas da `description`, do nome da pasta e das `tags` do **próprio alvo**, e
filtra em três níveis:

1. nenhum termo pode aparecer em duas lanes do mesmo roteador — se aparecer,
   as duas pontuam e a decisão cai para ASK, anulando a disciplina de dois
   sinais;
2. palavra isolada presente em mais de 15% das 482 descrições do hub é
   descartada (matou `client`, `create`, `professional`);
3. n-grama com qualquer stopword interna é descartado (matou
   `management or executive-level`).

**A descoberta que mudou o desenho:** descrições são escritas em estilo nominal
formal ("velocity tracking retrospectives standup facilitation") e o usuário
escreve "our sprints feel off". A primeira versão pontuou **zero** nesse caso.
Daí duas correções: radicais de palavra (`retrospectives` → `retrospective`) e
uma lista **`SEEDS`** curada à mão com os termos curtos que um profissional
digita de fato (`sprint`, `retro`, `capa`, `slo`, `arr`, `jql`, `cro`, `gdpr`).
Um seed **vence**: é removido de toda lane irmã e vale **o dobro** de um
n-grama derivado. Foi o peso duplo que resolveu um empate 2–2 em
`business-growth` e uma margem 3–2 em `c-level` — ambos viravam ASK antes.

### A verificação é a entrega

`check_routers.py` exige de cada roteador: compila, `--list-lanes` funciona,
`--sample` roteia para a lane declarada, texto vazio devolve 3 (NO_SIGNAL) e
texto fora do domínio devolve 2 ou 3 — **nunca** uma rota. Começou 4/12 e
fechou **12/12**, e cada falha intermediária apontou um defeito real da tabela,
não do teste.

`regen-area-routers.ps1` roda os três estágios dentro do container do Document
Lab e só grava em `skills/` com `-Apply` **e** depois do smoke test passar.
Logo, reescrever a `description` de uma skill-alvo não quebra roteamento em
silêncio: a regeneração acusa.

### Restrições do ambiente que custaram tempo

- O container monta o workspace **read-only**. Saída vai para `/output`, que
  mapeia a pasta passada em `--output`; `DOCUMENT_LAB_OUTPUT` confirma.
- O relatório do worker **corta stdout em ~100 mil caracteres**. Gerar 12
  arquivos por stdout truncou o JSON no meio. Por isso o emissor grava em
  `/output` em vez de imprimir.
- `document-lab python` não enxerga nada fora do workspace, e o hub está fora
  dele. Por isso o frontmatter das 483 skills é exportado para um JSON antes.
- `validate-python` sai com código 5 quando não há teste coletado; a
  compilação em si passou. Não confundir com falha de compilação.

### Pendências herdadas, não tocadas

Dos 12 arquivos, **2** (`engineering-skills`, `engineering-advanced-skills`)
ainda tinham a linha do protocolo não commitada; foi commitada à parte em
`7c8cec9` antes da conversão, para o diff da conversão sair simétrico. Os
outros 10 já a tinham commitada — a contagem anterior confundia linha de
contexto do diff com linha adicionada.

## Grupo A do diff do upstream aplicado (2026-12-29)

Das 44 skills em que o upstream está mais completo, **35 diferiam só por uma
seção** `## More in this skill`: um índice das próprias `references/` com a
instrução "Load these only when the task needs them". Aplicado em `d182bd9`,
com a linha do protocolo pendente de 26 delas commitada antes, à parte, em
`0787d20`.

Decisão de implementação que importa: o índice foi **gerado a partir das
`references/` do próprio hub**, não copiado do upstream, porque
`lpbc_dependency-auditor` carrega `evidence-based-audit.md` que a lista do
upstream omite — copiar literal teria sub-listado a própria skill. Cada entrada
é titulada pelo H1 do arquivo de referência. São 113 links, todos internos à
pasta da skill (sem `../`), então o prefixo `lpbc_` não os quebra.

As 44 se separam em cinco grupos, com decisões diferentes; o levantamento
completo está em `Rascunhos/diff-upstream-44.md` da sessão. Resumo: **A** (35,
aplicado), **B** `pm-skills`/`product-skills` (maquinário real faltando, ~40 KB
cada, mas colide com a conversão em orquestrador — merge manual), **C**
`seo-audit` (o hub está na frente: reescrita pt-BR com 10 references contra 4 —
não mexer), **D** `pulse`/`litreview`/`senior-ml-engineer` (melhoria real; o
último troca uma tabela de preços hardcoded hoje errada), **E**
`browserstack`/`testrail`/`pw`/`helm-chart-builder` (descrevem o empacotamento
de plugin do upstream, que não existe no hub).

## PENDÊNCIA ABERTA — acoplamento a ferramenta específica

Levantada pelo usuário em 2026-12-29 e **não analisada em nenhuma etapa
anterior**. O hub é instalado em Claude Code, Codex, Kimi, Qwen e Gemini por
junctions para a mesma pasta, então toda skill é carregada por todo cliente.
Uma skill que assume um cliente em silêncio — um `/comando`, um nome de
ferramenta MCP, um caminho `CLAUDE.md` — falha **sem avisar** nos outros: o
agente segue uma instrução que não pode funcionar e reporta sucesso.

Medição de 2026-12-29, por `tools/skill-audit/check-tool-coupling.ps1`, sobre
as 483 skills de topo — 179 têm alguma marca de ferramenta:

| Status | Skills | O que é |
|---|---|---|
| `CONFLITO` | **28** | declara vários clientes no frontmatter, mas o corpo instrui um só, sem bloco |
| `implicito` | **163** | não declara cliente e não isola a parte específica |
| `parcial` | 8 | tem bloco por ferramenta, mas nem toda marca está dentro dele |
| `declarado` | 3 | toda marca está numa linha que nomeia o cliente |

> Estes são os números **corrigidos** (`535e705`). A primeira medição deu
> 11/157/9/2 e estava errada nos dois sentidos: o padrão de `/comando` exigia
> espaço antes da barra e não tinha guarda depois dela, então lia caminho POSIX
> como comando (170 marcas falsas: `/tmp/slides.json`, `/dev/stdin`) e **não
> via 468 comandos reais**, porque quase todos aparecem entre crases ou em
> célula de tabela (`` `/cs:decide` ``, `` | `/helm:create` | ``). Um segundo
> defeito, introduzido ao alargar o lookbehind, lia tag HTML de fechamento como
> comando (`/div` 28x, `/script` 9x). O número subiu porque a cegueira do
> padrão antigo pesava mais que o seu ruído. `test-slash-pattern.ps1` fixa os
> 25 casos e lê o padrão do próprio verificador, para os dois não
> dessincronizarem.

Outros números: **444 das 483 não declaram cliente nenhum**; só **4**
documentam comando por ferramenta (`### Claude Code` / `### Codex CLI`); 4
citam ferramenta MCP pelo nome (`mcp__*`); 4 citam `browserstack_*`/
`testrail_*`; 76 citam `CLAUDE.md` ou `.claude/`; 11 citam `AGENTS.md` ou
`.codex/`.

Os 28 `CONFLITO` são a fila de ataque, piores primeiro: `llm-wiki` (15),
`md-document` (4), depois `clinical-research`, `karpathy-coder`,
`knowledge-ops`, `markdown-html-orchestrator`, `market-research`, `md-review`,
`product-research`, `research-finance` (3 cada), `design-system`,
`finance-skills`, `marketing-skills`, `md-slides` (2 cada) e mais 14 com 1
marca.

O que há neles, conferido linha a linha: quatro famílias de comando de outro
plugin — `/ar:*` (autoresearch-agent) em `clinical-research`,
`market-research`, `product-research`, `research-finance`; `/cs:*` (suíte
c-level, 44 ocorrências só de `/cs:decide`); `/si:*`; `/hub:*`. E caminho
específico de cliente, do qual o caso mais concreto é `marketing-skills`, que
manda criar e depois ler `.claude/product-marketing-context.md` — no Codex a
pasta é `.codex/`, no Kimi `.agents/`, e a skill diz "read it before any
marketing task".

**É lint, não veredito.** Classe de falso positivo conhecida: skill cujo
*assunto* é configuração por cliente (`llm-wiki` gera templates de `CLAUDE.md`
e `AGENTS.md`; `skill-installer` instala em cada cliente) aparece como acoplada
sendo justamente o caso portável. Rodar com `-Detail` e ler as linhas antes de
mexer.

### Critério de validação, válido a partir de agora

Toda skill promovida e toda melhoria trazida do upstream passa por
`check-tool-coupling.ps1` antes de entrar. Conteúdo específico de ferramenta
não é proibido — é obrigatório **declarar**: nomear os clientes no frontmatter
(`agents:`/`compatible_tools:`) **e** isolar a parte específica num bloco por
ferramenta (`### Claude Code`, `### Codex CLI`) ou nomear o cliente na própria
linha. Exit 1 do script barra a entrada.

Isso se aplica retroativamente ao Grupo D ainda não aplicado: o texto novo de
`senior-ml-engineer` cita
`engineering-team/skills/senior-prompt-engineer/scripts/prompt_optimizer.py`,
caminho do upstream que entraria quebrado, e os avisos de `browserstack`/
`testrail` apontam para `integrations/*-mcp` e o `CLAUDE.md` do plugin, que não
existem aqui.

## Convenção condicional de comando (2026-12-29)

O objetivo deixou de ser remover comando de ferramenta e passou a ser **usá-lo
onde existe**: o atalho encapsula passos e já traz os argumentos certos, e o
problema era só depender dele em silêncio. A convenção está em
`tools/skill-audit/CONVENTION.md` e o lint a reconhece.

Antes de desenhar, a premissa foi conferida e **não se sustentou**: há 753
referências a comando nos `SKILL.md`, **zero** pastas `commands/` dentro de
`skills/` e **nenhuma** pasta `commands/` em `.claude/`, `.codex/`, `.agents/`
ou `.qwen/`. Os atalhos não funcionam em cliente nenhum hoje, Claude Code
incluído. O upstream tem 67 pastas `commands/` nunca portadas. E `/cs:` (407
referências), `/ar:`, `/hub:` e `/helm:` **só existem no hub** — a versão
upstream dessas mesmas skills não usa a forma com dois-pontos, e o upstream já
renomeou `/helm:create` para `/helm-chart-builder create`.

Aplicada nas 28 `CONFLITO` (`3077642`, 28 arquivos, +60/−44). **`CONFLITO`
zerado**: 0 CONFLITO, 160 implícito, 8 parcial, 31 declarado.

Quatro formas, conforme o que a marca era de fato:

- `/cs:grill-*` em 13 skills **já nomeava** o orquestrador como alternativa; só
  faltou marcar o comando como atalho.
- `/ar:setup` e `/ar:loop` embrulham scripts do `autoresearch-agent`, agora
  nomeados em comentário acima de cada linha da fence.
- `/karpathy-check`, `/chaos-experiment`, `/flag-cleanup`, `/operator-audit`,
  `/slo-design`, `/financial-health` e `/saas-health` embrulham scripts da
  própria skill.
- `CLAUDE.md` e `.claude/` passaram a nomear o arquivo de cada cliente. O caso
  mais concreto era `marketing-skills`, que criava e depois lia
  `.claude/product-marketing-context.md` — caminho inexistente no Codex, Kimi e
  Qwen, para um arquivo que ela manda ler antes de qualquer tarefa.

O lint ganhou duas regras de contexto: janela de 3 linhas acima da marca, e
para marca dentro de tabela o **cabeçalho da tabela** também conta, porque o
hub documenta comandos em tabelas de uma dúzia de linhas.

### Defeitos do próprio lint corrigidos no caminho

Quatro, todos achados por estranhar o dado, não por sorte:

1. Exigia espaço antes da barra → **468 comandos reais invisíveis**, porque
   quase todos estão entre crases ou em célula de tabela.
2. Sem guarda depois da barra → 170 caminhos lidos como comando (`/tmp/...`).
3. Lookbehind alargado passou a ler tag HTML de fechamento (`/div` 28x,
   `/script` 9x) e caminho após chave de template
   (`{default_output_dir}/doc-{slug}.html`).
4. Endpoints de probe do Kubernetes (`/healthz`, `/readyz`, `/livez`) têm a
   forma exata de um comando e nunca são um.

`test-slash-pattern.ps1` fixa 29 casos e **lê o padrão de dentro do
verificador**. Ele mesmo teve um defeito: lia só dois trechos da lista de nomes
depois que ela cresceu para três, e reportou uma falha que o lint não tinha.

### Pendência aberta

Portar as 67 pastas `commands/` do upstream é o que **cria** o ganho, e exige
resolver antes a sintaxe: o hub escreve `/cs:decide` e não existe `decide.md`
em lugar nenhum, nem aqui nem lá.

## As 38 de caminho de cliente (2026-12-29)

`implicito` 160 → **122**; `declarado` 31 → **69**. Commits `bcfb67b`
(protocolo), `dd781e9` (convenção, 39 arquivos, +117/−45) e `73e4b8a` (lint).

A descoberta que mudou o tratamento: **nem todo `.claude/` é caminho de
cliente**. `lpbc_marketing-context` declara
`.claude/product-marketing-context.md` como *"the canonical path every
marketing skill in this library reads. Always write to this path"*, e ainda
traz nota mandando **mover** `.agents/marketing-context.md` para lá. É pasta de
projeto que a própria biblioteca cria, lida igual em qualquer cliente.
Fragmentá-la por cliente deixaria 30 skills procurando em `.codex/` enquanto
`marketing-context` grava em `.claude/` — quebraria a busca entre skills irmãs.

**Isso era um defeito meu**: o commit `3077642` (convenção nas 28) fragmentou
exatamente esse caminho em `marketing-skills`. Desfeito em `dd781e9`.

Regra que fica: antes de generalizar um caminho, verificar se a biblioteca o
declara como canônico. Caminho fixo criado pela própria skill é portável; só é
acoplamento quando aponta para a configuração do cliente.

Dois tratamentos, conforme o que a marca é:

- **Caminho fixo da biblioteca** (36 skills) → uma **nota de portabilidade**
  por arquivo, abaixo do aviso do protocolo. O lint passou a aceitar nota em
  nível de arquivo para marcas de caminho, porque o fato é do arquivo e não da
  linha — mesma lógica do cabeçalho de tabela.
- **`CLAUDE.md` como arquivo de regras do usuário** (3 skills:
  `monorepo-navigator`, `invoice-generator`, `email-drafter`) → nomear
  `AGENTS.md` ao lado, linha a linha. Esse é acoplamento de verdade.

O regex da nota teve um defeito: eu escrevi `**Portability:**` e o padrão
esperava `**Portability**:`, então as 36 notas entraram e **não declararam
nada** até eu corrigir. Agora aceita as duas formas.

Verificado: 39/39 `declarado`, markdown íntegro, nenhum arquivo ganhou LF solto
(comparado com os backups: 39 iguais ou melhores, 0 piores).

### O que resta em `implicito` (122)

Mantidas de fora por decisão do usuário: a suíte `/cs:*` (23 skills, 294
marcas), travada até resolver a sintaxe e portar as `commands/`; e as 6 de
ferramenta MCP (`jira-expert`, `confluence-expert`, `atlassian-*`,
`browserstack`, `testrail`, 83 marcas), que precisam de convenção própria —
`mcp__atlassian__*` não é comando com script atrás.

## 2026-12-29 — padrão de `/comando` estreitado por medição

A regra deixou de ser escolhida por intuição. `tools/skill-audit/try_rules.py`
pontua cada candidata contra os 483 `SKILL.md` antes de adotá-la: quanto tira
de falso positivo × quanto custa de comando real.

Adotadas (custo zero): aspas (`'` `"`) ou pontuação (`)` `>` `]` `*` `,`) antes
da barra; `?` ou `=` depois dela. Recusadas pela medição: rejeitar barra dentro
de fence (custaria **73** comandos reais) e exigir crase em célula de tabela
(custaria `/cs:setup` e `/cs:unfreeze`, que o hub escreve sem crase).

Efeito no hub, sem editar skill nenhuma: 727 → 698 marcas, 122 → 110 skills
`implicito`. O único "comando" perdido foi `ENTRYPOINT ["/server"]`, caminho de
Dockerfile.

Os três scripts Python de `tools/skill-audit/` leem o padrão de dentro do
próprio `check-tool-coupling.ps1` (`slash_pattern.py`), porque cópia do padrão
já fez o teste de guarda acusar falha que o lint não tinha.

Residuo conhecido: 37 marcas de falso positivo que o formato não distingue de
comando — `WORKDIR /app` (8x), rotas em prosa (`/login`, `/dashboard`,
`/settings`), nomes de método do CDP (`/eval`, `/screenshot`, `/scroll`).
Persegui-las exigiria lista de nomes, que criaria falso negativo em `/eval` e
`/memory`, que são comandos reais noutras skills.

**Decisão do usuário (2026-12-29):** scripts de análise e de aplicação passam a
ser escritos em Python, rodados pelo Document Lab, não em PowerShell.

## 2026-12-29 — convenção aplicada às skills de comando próprio

Seis skills embrulham trabalho próprio atrás de um slash: `a11y-audit`,
`code-to-prd`, `self-eval`, `adversarial-reviewer`, `claude-api` e
`security-guidance`. O caminho portável de cada uma é curto e real — os dois
scripts, o nome da própria skill, o subcomando em prosa — então a convenção
coube direto. **Cinco ficaram `declarado`.**

`security-guidance` é a exceção declarada: é um hook `PreToolUse` do Claude
Code, `/plugin install` é comando do próprio Claude Code, e os `~/.claude/...`
são estado que o hook dela escreve. Nomear pasta por cliente seria ficção,
porque o hook não roda em lugar nenhum fora do Claude Code; a nota manda ler o
catálogo de anti-padrões e aplicá-lo à mão.

`claude-api` segue `implicito` com 8 marcas de `WebFetch` — ferramenta do
cliente, não comando com script atrás, e essa classe ainda não tem convenção.

O lint ganhou a regra de fence: a prosa que introduz um bloco vale para todas
as linhas dentro dele, como já valia para o cabeçalho de tabela. Medida antes
e depois nas 483: **o placar não se moveu**, então nenhuma skill estava sendo
acusada à toa.

Três enganos meus nesta etapa, todos pegos por conferir o resultado em vez de
confiar na aplicação: escrevi "where **the command** is registered" em vez de
`where registered`; parti `where registered` no fim da linha; e deixei
`Portable (any client)` a 4 linhas do bloco, fora da janela de 3.

Placar do hub: **122 → 105 skills `implicito`**, 69 → 74 `declarado`.

## 2026-12-29 — caminhos de cliente: 28 skills, quatro tratamentos

Não eram 15. O número vinha do levantamento das 66, onde contei skills que
*têm* marca de caminho; pelo lint são **28** — 3 só de caminho, 25 misturadas
com comandos `/cs:`, que seguem travados.

E não dava para repetir o tratamento das 38, porque **metade compartilha um
armazenamento só**: `~/.claude/company-context.md` é declarado "single source of
truth for all C-suite skills. Do not move it", e o layout sob
`~/.claude/decisions/` é canônico para a suíte inteira, definido pela
`lpbc_agent-protocol`. Repetir o mapeamento por cliente em cada uma é como se
fragmenta um armazenamento compartilhado — foi o erro cometido em
`.claude/product-marketing-context.md`. A `lpbc_site-architecture` lê esse mesmo
caminho do marketing.

Os quatro tratamentos:

| Tier | Skills | Nota |
|---|---|---|
| Dono do armazenamento | `cs-onboard`, `agent-protocol` | declara o mapeamento uma vez |
| Irmã da suíte | 12 | aponta para o dono |
| Estrutura só do Claude Code | 6 | diz que não há equivalente |
| Caminho independente | 7 | mapeamento simples, como nas 38 |
| Canônico do marketing | `site-architecture` | aponta para `marketing-context` |

`.claude/projects/`, `.claude/rules/` e `.claude/workflows/` são do próprio
Claude Code e não têm equivalente: a nota manda trabalhar a partir da sessão em
mãos, em vez de inventar pasta.

**Defeito do lint que isso revelou:** a nota era casada só na primeira linha,
mas os nomes dos clientes caem na segunda ou terceira. As 28 notas corretas não
declararam nada e os `~/.codex/` delas viraram marcas novas — `boardroom` subiu
de 23 para 24. Uma citação é uma estrutura só, como tabela e fence; o padrão
agora vai até o fim dela. Registrado como L-023.

Ferramenta nova: `tools/skill-audit/inspect_paths.py`, que imprime todo caminho
de uma skill junto de qualquer afirmação de canonicidade por perto. Foi ela que
pegou a suíte C-level.

Placar: marcas não declaradas nas 28 de **306 → 207**; hub de **105 → 102**
`implicito` e **74 → 77** `declarado`.
