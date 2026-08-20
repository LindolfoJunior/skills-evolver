# Memória — skills Manus ainda não promovidas

Atualizado em: 2026-08-20

Fonte analisada: `work/skill-manus/`

Este arquivo registra as skills do pacote Manus que ainda **não foram promovidas como pastas próprias** para `skills/`. As skills abaixo não devem ser copiadas diretamente: vinte têm sobreposição com capacidades existentes e devem ser usadas como fonte de aprimoramento; uma permanece em quarentena.

## Resumo

| Situação | Quantidade |
|---|---:|
| Aguardando incorporação seletiva em skills existentes | 20 |
| Em quarentena | 1 |
| Total ainda não promovido | 21 |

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
