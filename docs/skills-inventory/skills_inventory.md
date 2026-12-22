# Inventário de Skills do Hub Compartilhado

**Total de skills catalogadas:** 484 (na raiz de `skills/`)
**Data:** 22/12/2026

## Sumário por categoria

| Categoria | Quantidade |
|---|---|
| Automação de Agentes & Meta-skills | 39 |
| Ciência de Dados & IA/ML | 22 |
| Dados & Banco de Dados | 11 |
| Desenvolvimento Backend/Standalone/Linguagens | 25 |
| Desenvolvimento Mobile | 4 |
| Desenvolvimento Web | 33 |
| Design & UX/UI | 16 |
| DevOps & Infraestrutura | 40 |
| Documentos & Produtividade de Escritório | 17 |
| Executivo & Estratégia C-level | 53 |
| Finanças & Operações de Negócio | 15 |
| Jurídico & Regulatório | 51 |
| Marketing & Growth | 50 |
| Produtividade Pessoal & Comunicação | 19 |
| Produto & Gestão de Projetos | 20 |
| QA & Testes | 22 |
| RH & Cultura Organizacional | 7 |
| Redes & Firewall | 2 |
| Segurança & Compliance Técnico | 20 |
| Skills de Sistema do Hub | 5 |
| Vendas & Comercial | 13 |
| **Total** | **484** |

---

### Automação de Agentes & Meta-skills

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_agent-designer | skills/lpbc_agent-designer/SKILL.md | Projeta arquiteturas multiagente, padrões de orquestração e schemas de ferramentas. |
| lpbc_agent-protocol | skills/lpbc_agent-protocol/SKILL.md | Define o protocolo de comunicação entre agentes C-suite, com prevenção de loops. |
| lpbc_agent-workflow-designer | skills/lpbc_agent-workflow-designer/SKILL.md | Projeta workflows multiagente de produção com contratos de handoff e controle de custo. |
| lpbc_agenthub | skills/lpbc_agenthub/SKILL.md | Executa N subagentes paralelos competindo na mesma tarefa via worktrees git isolados. |
| lpbc_ai-governance-workflow | skills/lpbc_ai-governance-workflow/SKILL.md | Governa mudanças em skills, agentes e workflows de IA com validação e controle de risco. |
| lpbc_autoresearch-agent | skills/lpbc_autoresearch-agent/SKILL.md | Executa loop autônomo de experimentação que otimiza um arquivo por métrica mensurável. |
| lpbc_board | skills/lpbc_board/SKILL.md | Lê e publica mensagens no mural de coordenação de agentes do AgentHub. |
| lpbc_browser-automation | skills/lpbc_browser-automation/SKILL.md | Automatiza tarefas de navegador, scraping, formulários e extração de dados estruturados. |
| lpbc_customize | skills/lpbc_customize/SKILL.md | Mostra como customizar as skills instaladas para o caso de uso do usuário. |
| lpbc_engineering-advanced-skills | skills/lpbc_engineering-advanced-skills/SKILL.md | Índice de 37 skills avançadas de engenharia (agentes, RAG, MCP, CI/CD, observabilidade). |
| lpbc_engineering-skills | skills/lpbc_engineering-skills/SKILL.md | Índice do pacote de skills de time de engenharia organizado por especialidade. |
| lpbc_engineering-workflow | skills/lpbc_engineering-workflow/SKILL.md | Coordena engenharia com gates de qualidade e contrato explícito entre afirmações, evidências e resultados. |
| lpbc_eval | skills/lpbc_eval/SKILL.md | Avalia e ranqueia resultados de agentes por métrica ou juiz LLM no AgentHub. |
| lpbc_extract | skills/lpbc_extract/SKILL.md | Transforma um padrão comprovado em uma skill reutilizável autônoma. |
| lpbc_init | skills/lpbc_init/SKILL.md | Cria uma nova sessão de colaboração multiagente no AgentHub. |
| lpbc_loop | skills/lpbc_loop/SKILL.md | Inicia loop autônomo de experimentação em intervalo agendado pelo usuário. |
| lpbc_manus-api | skills/lpbc_manus-api/SKILL.md | Integra aplicações e agentes de código com a API Manus v2 (tasks, projetos, webhooks). |
| lpbc_manus-config | skills/lpbc_manus-config/SKILL.md | Gerencia conectores, configuração de projeto e tarefas agendadas via CLI manus-config. |
| lpbc_mcp-builder | skills/lpbc_mcp-builder/SKILL.md | Guia a criação de servidores MCP de alta qualidade para integrar LLMs a serviços externos. |
| lpbc_mcp-developer | skills/lpbc_mcp-developer/SKILL.md | Constrói e depura servidores e clientes MCP e audita integrações consumidoras com menor privilégio. |
| lpbc_mcp-governance | skills/lpbc_mcp-governance/SKILL.md | Audita servidores MCP, ferramentas expostas, privilégios, uso e custo de contexto com evidências e recomendações. |
| lpbc_mcp-server-builder | skills/lpbc_mcp-server-builder/SKILL.md | Cria servidores MCP prontos para produção a partir de contratos OpenAPI. |
| lpbc_merge | skills/lpbc_merge/SKILL.md | Faz merge do branch vencedor de agentes e limpa worktrees ao final de uma sessão do AgentHub. |
| lpbc_notebooklm | skills/lpbc_notebooklm/SKILL.md | Automatiza o Google NotebookLM via navegador: fontes, notebooks e outputs do Studio. |
| lpbc_operation-router | skills/lpbc_operation-router/SKILL.md | Classifica o trabalho recebido por domínio, risco e autoridade, roteando ao workflow certo. |
| lpbc_promote | skills/lpbc_promote/SKILL.md | Promove um padrão aprendido da memória automática para regra permanente. |
| lpbc_resume | skills/lpbc_resume/SKILL.md | Retoma um experimento pausado do autoresearch a partir do histórico de resultados. |
| lpbc_review | skills/lpbc_review/SKILL.md | Analisa a memória automática em busca de candidatos a promoção ou limpeza. |
| lpbc_run | skills/lpbc_run/SKILL.md | Executa uma iteração de experimento do autoresearch, editando e avaliando o arquivo alvo. |
| lpbc_self-eval | skills/lpbc_self-eval/SKILL.md | Avalia honestamente a qualidade do trabalho de IA com pontuação em dois eixos. |
| lpbc_self-improving-agent | skills/lpbc_self-improving-agent/SKILL.md | Cura a memória automática do Claude Code em conhecimento durável do projeto. |
| lpbc_setup | skills/lpbc_setup/SKILL.md | Configura interativamente um novo experimento de autoresearch (alvo, métrica, avaliador). |
| lpbc_skill-creator | skills/lpbc_skill-creator/SKILL.md | Cria, edita e avalia skills do zero, incluindo benchmarks de performance. |
| lpbc_skill-evolver | skills/lpbc_skill-evolver/SKILL.md | Sistema de evolução contínua de skills via ciclo de aprendizado com LEARNINGS.md. |
| lpbc_spawn | skills/lpbc_spawn/SKILL.md | Lança N subagentes paralelos em worktrees isolados para competir na tarefa. |
| lpbc_status | skills/lpbc_status/SKILL.md | Mostra dashboard de experimento com resultados e progresso do autoresearch. |
| lpbc_workflow-builder | skills/lpbc_workflow-builder/SKILL.md | Projeta scripts determinísticos de workflow multiagente para o Claude Code. |
| lpbc_write-a-skill | skills/lpbc_write-a-skill/SKILL.md | Cria novas skills de agente com estrutura adequada e divulgação progressiva. |
| template-skill | skills/lpbc_template/SKILL.md | Modelo base de skill a ser substituído pela descrição real do propósito. |

### Ciência de Dados & IA/ML

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_claude-api | skills/lpbc_claude-api/SKILL.md | Constrói e otimiza aplicações com a API Claude/Anthropic SDK, incluindo prompt caching. |
| lpbc_clinical-research | skills/lpbc_clinical-research/SKILL.md | Projeta estudos clínicos: endpoints, tamanho amostral e decisão de fase GO/NO-GO. |
| lpbc_fine-tuning-expert | skills/lpbc_fine-tuning-expert/SKILL.md | Configura fine-tuning de LLMs com LoRA/QLoRA, datasets e hiperparâmetros de treino. |
| lpbc_grants | skills/lpbc_grants/SKILL.md | Pesquisa financiamento NIH para pesquisadores clínicos e recomenda mecanismos de submissão. |
| lpbc_litreview | skills/lpbc_litreview/SKILL.md | Orienta revisão de literatura acadêmica com busca estratégica via Consensus. |
| lpbc_llm-cost-optimizer | skills/lpbc_llm-cost-optimizer/SKILL.md | Otimiza custos de API de LLM: escolha de modelo, caching e uso de tokens. |
| lpbc_microsoft-foundry | skills/lpbc_microsoft-foundry/SKILL.md | Implanta, avalia e gerencia agentes no Azure AI Foundry de ponta a ponta. |
| lpbc_ml-pipeline | skills/lpbc_ml-pipeline/SKILL.md | Projeta infraestrutura de pipeline de ML: MLflow, Kubeflow, feature stores e registries. |
| lpbc_prompt-engineer | skills/lpbc_prompt-engineer/SKILL.md | Escreve, refatora e avalia prompts para LLMs com schemas e rubricas de teste. |
| lpbc_prompt-governance | skills/lpbc_prompt-governance/SKILL.md | Gerencia prompts em produção: versionamento, testes A/B e prevenção de regressão. |
| lpbc_pulse | skills/lpbc_pulse/SKILL.md | Faz pesquisa de recência multi-fonte sobre um tópico no Reddit, HN e web. |
| lpbc_quick-research | skills/lpbc_quick-research/SKILL.md | Pesquisa qualquer tópico em múltiplas fontes e entrega um resumo limpo. |
| lpbc_rag-architect | skills/lpbc_rag-architect/SKILL.md | Projeta pipelines RAG: chunking, embeddings, vector database e avaliação de retrieval. |
| lpbc_research | skills/lpbc_research/SKILL.md | Roteador padrão de pesquisa: delega a skills especializadas ou executa fallback próprio. |
| lpbc_research-ops-skills | skills/lpbc_research-ops-skills/SKILL.md | Roteador para skills de operações de pesquisa (clínica, finanças de P&D, mercado, produto). |
| lpbc_senior-computer-vision | skills/lpbc_senior-computer-vision/SKILL.md | Constrói sistemas de visão computacional: detecção, segmentação e deploy ONNX/TensorRT. |
| lpbc_senior-data-scientist | skills/lpbc_senior-data-scientist/SKILL.md | Realiza modelagem estatística, testes A/B, inferência causal e modelos preditivos. |
| lpbc_senior-ml-engineer | skills/lpbc_senior-ml-engineer/SKILL.md | Produtiza modelos de ML: deploy, MLOps, monitoramento de drift e pipelines RAG. |
| lpbc_senior-prompt-engineer | skills/lpbc_senior-prompt-engineer/SKILL.md | Otimiza prompts com iteração orientada a eval, métricas de RAG e validação de agentes. |
| lpbc_speech-transcription | skills/lpbc_speech-transcription/SKILL.md | Projeta workflows neutros de provedor para transcrição de fala em texto. |
| lpbc_statistical-analyst | skills/lpbc_statistical-analyst/SKILL.md | Executa testes de hipótese, análise de A/B e cálculo de tamanho amostral. |
| lpbc_syllabus | skills/lpbc_syllabus/SKILL.md | Gera lista de leitura suplementar a partir de uma ementa de curso via Consensus. |

### Dados & Banco de Dados

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_data-quality-auditor | skills/lpbc_data-quality-auditor/SKILL.md | Audita datasets quanto a completude, consistência, precisão e validade. |
| lpbc_database-designer | skills/lpbc_database-designer/SKILL.md | Projeta schemas de banco de dados, migrações e modelagem de relacionamentos. |
| lpbc_database-optimizer | skills/lpbc_database-optimizer/SKILL.md | Otimiza queries e performance de bancos PostgreSQL e MySQL. |
| lpbc_database-schema-designer | skills/lpbc_database-schema-designer/SKILL.md | Cria diagramas ERD, normaliza schemas e planeja migrações de banco de dados. |
| lpbc_pandas-pro | skills/lpbc_pandas-pro/SKILL.md | Realiza operações pandas para limpeza, agregação, junção e análise de dados. |
| lpbc_postgres-pro | skills/lpbc_postgres-pro/SKILL.md | Otimiza queries PostgreSQL, replicação e recursos avançados de banco de dados. |
| lpbc_senior-data-engineer | skills/lpbc_senior-data-engineer/SKILL.md | Constrói pipelines de dados escaláveis com Spark, Airflow, dbt e Kafka. |
| lpbc_snowflake-development | skills/lpbc_snowflake-development/SKILL.md | Escreve SQL Snowflake, pipelines com Dynamic Tables, Cortex AI e Snowpark. |
| lpbc_spark-engineer | skills/lpbc_spark-engineer/SKILL.md | Escreve e otimiza jobs Apache Spark e pipelines de dados distribuídos. |
| lpbc_sql-database-assistant | skills/lpbc_sql-database-assistant/SKILL.md | Escreve SQL, otimiza performance e explora schemas com ORMs (Prisma, Drizzle). |
| lpbc_sql-pro | skills/lpbc_sql-pro/SKILL.md | Otimiza queries SQL complexas, índices e planos de execução multi-dialeto. |

### Desenvolvimento Backend/Standalone/Linguagens

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_browser-game-developer | skills/lpbc_browser-game-developer/SKILL.md | Constrói jogos de navegador (Babylon.js/Three.js/PixiJS) com pipeline de risco-primeiro e verificação visual. |
| lpbc_cli-developer | skills/lpbc_cli-developer/SKILL.md | Constrói ferramentas CLI com parsing de argumentos, prompts interativos e completions. |
| lpbc_code-documenter | skills/lpbc_code-documenter/SKILL.md | Gera documentação técnica: docstrings, specs OpenAPI, JSDoc e guias de usuário. |
| lpbc_cpp-pro | skills/lpbc_cpp-pro/SKILL.md | Escreve e otimiza aplicações C++ modernas com C++20/23 e alta performance. |
| lpbc_csharp-developer | skills/lpbc_csharp-developer/SKILL.md | Constrói aplicações C# com .NET 8+, ASP.NET Core e Blazor. |
| lpbc_debugging-wizard | skills/lpbc_debugging-wizard/SKILL.md | Analisa stack traces e logs para isolar causas raiz de bugs sistematicamente. |
| lpbc_dotnet-core-expert | skills/lpbc_dotnet-core-expert/SKILL.md | Constrói aplicações .NET 8 com APIs mínimas, clean architecture e microsserviços. |
| lpbc_embedded-systems | skills/lpbc_embedded-systems/SKILL.md | Desenvolve firmware para microcontroladores e aplicações RTOS de tempo real. |
| lpbc_focused-fix | skills/lpbc_focused-fix/SKILL.md | Corrige e faz funcionar uma feature ou módulo específico de ponta a ponta. |
| lpbc_game-developer | skills/lpbc_game-developer/SKILL.md | Constrói sistemas de jogos em Unity/Unreal com ECS, física e otimização de FPS. |
| lpbc_golang-pro | skills/lpbc_golang-pro/SKILL.md | Implementa padrões concorrentes em Go com goroutines, channels e microsserviços. |
| lpbc_java-architect | skills/lpbc_java-architect/SKILL.md | Constrói aplicações Java enterprise com Spring Boot 3.x e programação reativa. |
| lpbc_javascript-pro | skills/lpbc_javascript-pro/SKILL.md | Escreve e refatora JavaScript moderno com ES2023+, async/await e Node.js. |
| lpbc_karpathy-coder | skills/lpbc_karpathy-coder/SKILL.md | Aplica os 4 princípios de codificação de Karpathy: simplicidade e mudanças cirúrgicas. |
| lpbc_programming-mentor | skills/lpbc_programming-mentor/SKILL.md | Tutor socrático interativo de programação: ensina em vez de entregar a solução pronta. |
| lpbc_python-pro | skills/lpbc_python-pro/SKILL.md | Constrói aplicações Python 3.11+ com type safety, async e testes pytest. |
| lpbc_repo-health-auditor | skills/lpbc_repo-health-auditor/SKILL.md | Analisa histórico git: hotspot de churn, ownership/blame e secret-scan de todo o histórico. |
| lpbc_rust-engineer | skills/lpbc_rust-engineer/SKILL.md | Escreve e depura Rust idiomático com ownership, lifetimes e concorrência async. |
| lpbc_salesforce-developer | skills/lpbc_salesforce-developer/SKILL.md | Escreve Apex, Lightning Web Components e integrações na plataforma Salesforce. |
| lpbc_senior-backend | skills/lpbc_senior-backend/SKILL.md | Projeta e implementa APIs REST, microsserviços e autenticação backend. |
| lpbc_spec-miner | skills/lpbc_spec-miner/SKILL.md | Extrai especificações de codebases legados e sem documentação por engenharia reversa. |
| lpbc_spring-boot-engineer | skills/lpbc_spring-boot-engineer/SKILL.md | Gera configurações, controllers e segurança Spring Boot 3.x/WebFlux. |
| lpbc_tc-tracker | skills/lpbc_tc-tracker/SKILL.md | Rastreia mudanças técnicas e gerencia handoff estruturado entre sessões de IA. |
| lpbc_typescript-pro | skills/lpbc_typescript-pro/SKILL.md | Implementa sistemas de tipos TypeScript avançados, generics e tRPC. |
| lpbc_universal-scraping-architect | skills/lpbc_universal-scraping-architect/SKILL.md | Constrói pipelines de scraping, crawling e extração de dados validados. |

### Desenvolvimento Mobile

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_flutter-expert | skills/lpbc_flutter-expert/SKILL.md | Constrói aplicações multiplataforma com Flutter 3+ e Dart. |
| lpbc_kotlin-specialist | skills/lpbc_kotlin-specialist/SKILL.md | Implementa padrões Kotlin idiomáticos: coroutines, Flow, Compose e multiplataforma. |
| lpbc_react-native-expert | skills/lpbc_react-native-expert/SKILL.md | Constrói e otimiza aplicações mobile multiplataforma com React Native e Expo. |
| lpbc_swift-expert | skills/lpbc_swift-expert/SKILL.md | Constrói apps iOS/macOS com SwiftUI, protocolos, async/await e actors. |

### Desenvolvimento Web

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_angular-architect | skills/lpbc_angular-architect/SKILL.md | Gera componentes Angular 17+, roteamento avançado, NgRx e otimização de performance. |
| lpbc_animated-website | skills/lpbc_animated-website/SKILL.md | Transforma um vídeo em site com animações de scroll cinematográficas. |
| lpbc_api-designer | skills/lpbc_api-designer/SKILL.md | Projeta APIs REST ou GraphQL, especificações OpenAPI e arquitetura de API. |
| lpbc_django-expert | skills/lpbc_django-expert/SKILL.md | Constrói aplicações Django e APIs REST com Django REST Framework. |
| lpbc_email-template-builder | skills/lpbc_email-template-builder/SKILL.md | Constrói sistemas completos de email transacional com templates React Email. |
| lpbc_epic-design | skills/lpbc_epic-design/SKILL.md | Constrói sites 2.5D imersivos com scrollytelling, parallax e animações cinematográficas. |
| lpbc_fastapi-expert | skills/lpbc_fastapi-expert/SKILL.md | Constrói APIs Python assíncronas de alta performance com FastAPI e Pydantic V2. |
| lpbc_frontend-design | skills/lpbc_frontend-design/SKILL.md | Cria interfaces frontend distintas e de produção com alta qualidade de design. |
| lpbc_fullstack-guardian | skills/lpbc_fullstack-guardian/SKILL.md | Constrói aplicações full-stack seguras com camadas de autenticação e validação integradas. |
| lpbc_graphql-architect | skills/lpbc_graphql-architect/SKILL.md | Projeta schemas GraphQL, Apollo Federation e assinaturas em tempo real. |
| lpbc_landing | skills/lpbc_landing/SKILL.md | Gera landing page premium em HTML único com animações 3D e efeitos GSAP. |
| lpbc_landing-page-generator | skills/lpbc_landing-page-generator/SKILL.md | Gera landing pages de alta conversão em Next.js/React com Tailwind CSS. |
| lpbc_laravel-specialist | skills/lpbc_laravel-specialist/SKILL.md | Constrói aplicações Laravel 10+ com Eloquent, Sanctum, Horizon e Livewire. |
| lpbc_localization-toolkit | skills/lpbc_localization-toolkit/SKILL.md | Configura, audita e corrige internacionalização e localização em codebases. |
| lpbc_manus-webdev-data-api | skills/lpbc_manus-webdev-data-api/SKILL.md | Descobre e acessa fontes de dados externas gerenciadas em projetos Manus WebDev. |
| lpbc_manus-webdev-owner-notifications | skills/lpbc_manus-webdev-owner-notifications/SKILL.md | Envia alertas operacionais ao proprietário de um projeto Manus WebDev. |
| lpbc_map-integration | skills/lpbc_map-integration/SKILL.md | Projeta integrações seguras de mapas: geocoding, direções e dados espaciais. |
| lpbc_nestjs-expert | skills/lpbc_nestjs-expert/SKILL.md | Cria módulos, controllers e serviços NestJS para backends TypeScript enterprise. |
| lpbc_nextjs-developer | skills/lpbc_nextjs-developer/SKILL.md | Constrói aplicações Next.js 14+ com App Router, Server Components e Server Actions. |
| lpbc_php-pro | skills/lpbc_php-pro/SKILL.md | Constrói aplicações PHP 8.3+ com Laravel, Symfony e tipagem estrita. |
| lpbc_rails-expert | skills/lpbc_rails-expert/SKILL.md | Otimiza Rails 7+ com Active Record, Turbo, Action Cable e Sidekiq. |
| lpbc_react-expert | skills/lpbc_react-expert/SKILL.md | Constrói aplicações React 18+/Next.js com hooks, Server Components e Suspense. |
| lpbc_saas-scaffolder | skills/lpbc_saas-scaffolder/SKILL.md | Gera boilerplate SaaS completo com autenticação, billing e dashboard em Next.js. |
| lpbc_senior-frontend | skills/lpbc_senior-frontend/SKILL.md | Constrói componentes React/Next.js com TypeScript e Tailwind, otimizando bundle. |
| lpbc_senior-fullstack | skills/lpbc_senior-fullstack/SKILL.md | Faz scaffolding fullstack (Next.js, FastAPI, MERN, Django) e análise de qualidade. |
| lpbc_shopify-expert | skills/lpbc_shopify-expert/SKILL.md | Constrói e depura temas Shopify, apps customizados e integrações Storefront API. |
| lpbc_spec-to-repo | skills/lpbc_spec-to-repo/SKILL.md | Transforma uma especificação em linguagem natural em um repositório completo e executável. |
| lpbc_stripe-integration-expert | skills/lpbc_stripe-integration-expert/SKILL.md | Integra Stripe: assinaturas, pagamentos, webhooks e faturamento por uso. |
| lpbc_vue-expert | skills/lpbc_vue-expert/SKILL.md | Constrói componentes Vue 3 com Composition API, Nuxt 3, Pinia e Vite. |
| lpbc_vue-expert-js | skills/lpbc_vue-expert-js/SKILL.md | Constrói Vue 3 em JavaScript puro com composables e JSDoc, sem TypeScript. |
| lpbc_web-artifacts-builder | skills/lpbc_web-artifacts-builder/SKILL.md | Cria artefatos HTML multi-componente elaborados com React, Tailwind e shadcn/ui. |
| lpbc_websocket-engineer | skills/lpbc_websocket-engineer/SKILL.md | Constrói sistemas de comunicação em tempo real com WebSockets e Socket.IO. |
| lpbc_wordpress-pro | skills/lpbc_wordpress-pro/SKILL.md | Desenvolve temas e plugins WordPress, blocos Gutenberg e integrações WooCommerce. |

### Design & UX/UI

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| image_generation | skills/lpbc_image_generation/SKILL.md | Gera imagens a partir de descrições textuais e orienta resolução, formato e transparência. |
| lpbc_algorithmic-art | skills/lpbc_algorithmic-art/SKILL.md | Cria arte algorítmica original com p5.js usando aleatoriedade controlada. |
| lpbc_apple-hig-expert | skills/lpbc_apple-hig-expert/SKILL.md | Audita e projeta interfaces iOS/macOS conforme as Apple Human Interface Guidelines. |
| lpbc_brand-guidelines | skills/lpbc_brand-guidelines/SKILL.md | Aplica e documenta diretrizes de marca: cores, tipografia, logo e tom de voz. |
| lpbc_canvas-design | skills/lpbc_canvas-design/SKILL.md | Cria arte visual original em PNG/PDF como pôsteres e peças de design. |
| lpbc_design-system | skills/lpbc_design-system/SKILL.md | Captura a identidade de marca do usuário e deriva tokens CSS para conversores markdown-html. |
| lpbc_explainer-graphic | skills/lpbc_explainer-graphic/SKILL.md | Cria infográficos visuais usando analogias do mundo real. |
| lpbc_image-generation-toolkit | skills/lpbc_image-generation-toolkit/SKILL.md | Escolhe o engine de geração de imagem (Codex nativo, Kimi, CLI) e acumula aprendizados cross-engine, já que .system/imagegen é resetado a cada sync. |
| lpbc_music-prompter | skills/lpbc_music-prompter/SKILL.md | Planeja e escreve prompts neutros de provedor para geração de música por IA. |
| lpbc_slack-gif-creator | skills/lpbc_slack-gif-creator/SKILL.md | Cria GIFs animados otimizados para o Slack. |
| lpbc_theme-factory | skills/lpbc_theme-factory/SKILL.md | Aplica temas prontos de cores e fontes a artefatos como slides, docs e landing pages. |
| lpbc_tts-prompter | skills/lpbc_tts-prompter/SKILL.md | Prepara prompts e scripts neutros de provedor para geração de voz (TTS). |
| lpbc_ui-design-system | skills/lpbc_ui-design-system/SKILL.md | Gera tokens de design, documentação de componentes e handoff dev para UI. |
| lpbc_ux-researcher-designer | skills/lpbc_ux-researcher-designer/SKILL.md | Conduz pesquisa UX, personas, jornadas do usuário e testes de usabilidade. |
| lpbc_visual-page-builder | skills/lpbc_visual-page-builder/SKILL.md | Gera páginas HTML autocontidas que explicam qualquer conceito visualmente. |
| lpbc_workflow-visualizer | skills/lpbc_workflow-visualizer/SKILL.md | Mapeia qualquer sistema ou workflow como um diagrama HTML interativo. |

### DevOps & Infraestrutura

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_architecture-designer | skills/lpbc_architecture-designer/SKILL.md | Projeta arquitetura de sistemas, ADRs, diagramas e avaliação de trade-offs tecnológicos. |
| lpbc_aws-solution-architect | skills/lpbc_aws-solution-architect/SKILL.md | Projeta arquiteturas AWS serverless e templates IaC com otimização de custo. |
| lpbc_azure-cloud-architect | skills/lpbc_azure-cloud-architect/SKILL.md | Projeta arquiteturas Azure e templates Bicep/ARM com otimização de custo. |
| lpbc_changelog-generator | skills/lpbc_changelog-generator/SKILL.md | Gera changelogs e release notes a partir de Conventional Commits. |
| lpbc_chaos-engineer | skills/lpbc_chaos-engineer/SKILL.md | Projeta experimentos de chaos engineering e facilita exercícios de game day. |
| lpbc_chaos-engineering | skills/lpbc_chaos-engineering/SKILL.md | Planeja e conduz experimentos de injeção de falhas com cálculo de blast radius. |
| lpbc_ci-cd-pipeline-builder | skills/lpbc_ci-cd-pipeline-builder/SKILL.md | Gera pipelines de CI/CD pragmáticos a partir dos sinais detectados do projeto. |
| lpbc_cloud-architect | skills/lpbc_cloud-architect/SKILL.md | Projeta arquiteturas cloud multi-provedor com Well-Architected Framework e DR. |
| lpbc_codebase-onboarding | skills/lpbc_codebase-onboarding/SKILL.md | Mapeia código e instruções AGENTS, rastreia fluxos reais e identifica divergências na documentação de onboarding. |
| lpbc_devops-engineer | skills/lpbc_devops-engineer/SKILL.md | Cria Dockerfiles, pipelines CI/CD, manifests Kubernetes e templates Terraform. |
| lpbc_docker-development | skills/lpbc_docker-development/SKILL.md | Otimiza Dockerfiles, docker-compose, builds multi-stage e segurança de containers. |
| lpbc_feature-flags-architect | skills/lpbc_feature-flags-architect/SKILL.md | Adiciona, audita e aposenta feature flags com planos de rollout e kill switch. |
| lpbc_gcp-cloud-architect | skills/lpbc_gcp-cloud-architect/SKILL.md | Projeta arquiteturas GCP com GKE, Cloud Run, BigQuery e otimização de custo. |
| lpbc_git-comment | skills/lpbc_git-comment/SKILL.md | Redige mensagens de commit a partir dos diffs e propõe agrupamentos atômicos conforme as convenções do repositório. |
| lpbc_git-worktree-manager | skills/lpbc_git-worktree-manager/SKILL.md | Gerencia worktrees git para trabalho paralelo isolado em múltiplos agentes. |
| lpbc_gitlab-cli | skills/lpbc_gitlab-cli/SKILL.md | Trabalha com GitLab via CLI glab para MRs, issues, pipelines e releases. |
| lpbc_google-workspace-cli | skills/lpbc_google-workspace-cli/SKILL.md | Administra Google Workspace via CLI gws: Gmail, Drive, Sheets e Calendar. |
| lpbc_helm-chart-builder | skills/lpbc_helm-chart-builder/SKILL.md | Desenvolve charts Helm: scaffolding, values, templates e segurança. |
| lpbc_incident-commander | skills/lpbc_incident-commander/SKILL.md | Conduz resposta a incidentes da detecção à revisão pós-incidente (SRE). |
| lpbc_infra-troubleshooter | skills/lpbc_infra-troubleshooter/SKILL.md | Diagnostica e corrige infraestrutura on-premise: AD, servidores, switches e firewalls. |
| lpbc_kubernetes-operator | skills/lpbc_kubernetes-operator/SKILL.md | Constrói operadores Kubernetes com controladores customizados e CRDs. |
| lpbc_kubernetes-specialist | skills/lpbc_kubernetes-specialist/SKILL.md | Implanta e gerencia workloads Kubernetes: manifests, RBAC, Helm e NetworkPolicies. |
| lpbc_legacy-modernizer | skills/lpbc_legacy-modernizer/SKILL.md | Projeta migração incremental de sistemas legados e roadmaps de modernização. |
| lpbc_microservices-architect | skills/lpbc_microservices-architect/SKILL.md | Projeta arquiteturas de microsserviços, decomposição de monólitos e resiliência. |
| lpbc_migration-architect | skills/lpbc_migration-architect/SKILL.md | Planeja migrações zero-downtime com validação de compatibilidade e rollback. |
| lpbc_monitoring-expert | skills/lpbc_monitoring-expert/SKILL.md | Configura monitoramento, logging estruturado, dashboards Prometheus/Grafana e alertas. |
| lpbc_monorepo-navigator | skills/lpbc_monorepo-navigator/SKILL.md | Navega e otimiza monorepos: Turborepo, Nx, pnpm workspaces e Lerna. |
| lpbc_ms365-tenant-manager | skills/lpbc_ms365-tenant-manager/SKILL.md | Administra tenant Microsoft 365: Azure AD, Exchange, Teams e políticas de segurança. |
| lpbc_observability-designer | skills/lpbc_observability-designer/SKILL.md | Projeta estratégias de observabilidade: métricas, logs, traces e SLI/SLO. |
| lpbc_performance-profiler | skills/lpbc_performance-profiler/SKILL.md | Faz profiling sistemático de performance em Node.js, Python e Go. |
| lpbc_pr-writer | skills/lpbc_pr-writer/SKILL.md | Redige pull requests a partir do diff contra a base correta, templates e evidências reais de validação. |
| lpbc_runbook-generator | skills/lpbc_runbook-generator/SKILL.md | Gera runbooks operacionais de deploy, incidente e rollback a partir do nome do serviço. |
| lpbc_senior-architect | skills/lpbc_senior-architect/SKILL.md | Projeta arquitetura de sistemas, ADRs e avaliação de stack tecnológico. |
| lpbc_senior-devops | skills/lpbc_senior-devops/SKILL.md | Configura CI/CD, IaC, containerização e nuvem AWS/GCP/Azure. |
| lpbc_slo-architect | skills/lpbc_slo-architect/SKILL.md | Define e revisa SLOs/SLIs, error budgets e alertas de burn rate. |
| lpbc_sre-engineer | skills/lpbc_sre-engineer/SKILL.md | Define SLOs, error budgets, resposta a incidentes e modelos de capacidade. |
| lpbc_tech-debt-tracker | skills/lpbc_tech-debt-tracker/SKILL.md | Varre codebases por dívida técnica, pontua severidade e gera plano de remediação. |
| lpbc_tech-stack-evaluator | skills/lpbc_tech-stack-evaluator/SKILL.md | Compara stacks tecnológicos com análise de TCO, segurança e saúde do ecossistema. |
| lpbc_terraform-engineer | skills/lpbc_terraform-engineer/SKILL.md | Implementa infraestrutura como código com Terraform em AWS, Azure ou GCP. |
| lpbc_terraform-patterns | skills/lpbc_terraform-patterns/SKILL.md | Cobre padrões de módulos Terraform, state management e policy-as-code. |

### Documentos & Produtividade de Escritório

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_administrative-workflow | skills/lpbc_administrative-workflow/SKILL.md | Planeja, produz e aprova documentos administrativos como cartas, memorandos e relatórios. |
| lpbc_citation-toolkit | skills/lpbc_citation-toolkit/SKILL.md | Formata, converte e valida citações acadêmicas em APA, MLA, IEEE e Harvard. |
| lpbc_code-tour | skills/lpbc_code-tour/SKILL.md | Cria tours de código passo a passo ligados a arquivos e linhas reais. |
| lpbc_doc-coauthoring | skills/lpbc_doc-coauthoring/SKILL.md | Guia workflow estruturado de coautoria de documentação, propostas e specs técnicas. |
| lpbc_docx | skills/lpbc_docx/SKILL.md | Cria, lê e edita documentos Word (.docx) com formatação profissional. |
| lpbc_dossier | skills/lpbc_dossier/SKILL.md | Produz dossiê de pesquisa sobre uma entidade específica testando uma hipótese do usuário. |
| lpbc_markdown-html-orchestrator | skills/lpbc_markdown-html-orchestrator/SKILL.md | Converte markdown em HTML interativo de arquivo único, roteando ao conversor certo. |
| lpbc_md-document | skills/lpbc_md-document/SKILL.md | Converte markdown longo em documento HTML interativo com TOC e busca. |
| lpbc_md-review | skills/lpbc_md-review/SKILL.md | Converte code review em markdown para HTML de duas colunas com diff e anotações. |
| lpbc_md-slides | skills/lpbc_md-slides/SKILL.md | Converte deck em markdown para apresentação HTML navegável com modo apresentador. |
| lpbc_pdf | skills/lpbc_pdf/SKILL.md | Lê, cria, mescla, divide, protege e faz OCR em arquivos PDF. |
| lpbc_pptx | skills/lpbc_pptx/SKILL.md | Cria, lê e edita apresentações PowerPoint (.pptx) com slides, templates e notas. |
| lpbc_read-special-images | skills/lpbc_read-special-images/SKILL.md | Inspeciona, faz tile e OCR em imagens grandes, longas ou densas em texto. |
| lpbc_research-summarizer | skills/lpbc_research-summarizer/SKILL.md | Sumariza pesquisas acadêmicas e artigos com análises comparativas e citações. |
| lpbc_slide-deck-builder | skills/lpbc_slide-deck-builder/SKILL.md | Gera slide decks visuais com componentes ricos. |
| lpbc_xlsx | skills/lpbc_xlsx/SKILL.md | Cria, edita e limpa planilhas .xlsx, .csv e .tsv, incluindo fórmulas e gráficos. |
| lpbc_youtube-full | skills/lpbc_youtube-full/SKILL.md | Busca transcrições, vídeos e playlists do YouTube e monitora canais. |

### Executivo & Estratégia C-level

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_andreessen | skills/lpbc_andreessen/SKILL.md | Pressiona ideias e decisões de negócio com o framework de mercado de Marc Andreessen. |
| lpbc_board-deck-builder | skills/lpbc_board-deck-builder/SKILL.md | Monta decks de board e investidores reunindo perspectivas de todos os papéis C-level. |
| lpbc_board-meeting | skills/lpbc_board-meeting/SKILL.md | Executa protocolo multiagente de reunião de board em 6 fases para decisões estratégicas. |
| lpbc_board-prep | skills/lpbc_board-prep/SKILL.md | Prepara reuniões de board adversariais com domínio de números e perguntas difíceis. |
| lpbc_boardroom | skills/lpbc_boardroom/SKILL.md | Executa deliberação multiagente C-level em 6 fases e gera memorando de board. |
| lpbc_brief | skills/lpbc_brief/SKILL.md | Gera um brief estratégico de uma página a partir de uma entrevista de office-hours. |
| lpbc_c-level-agents | skills/lpbc_c-level-agents/SKILL.md | Time executivo virtual com 13 agentes C-suite e comandos de deliberação estratégica. |
| lpbc_c-level-skills | skills/lpbc_c-level-skills/SKILL.md | Índice e roteador do pacote de skills de assessoria C-level com 33 skills. |
| lpbc_caio-review | skills/lpbc_caio-review/SKILL.md | Interroga planos de IA quanto a seleção de modelo, risco e economia (Chief AI Officer). |
| lpbc_cco-review | skills/lpbc_cco-review/SKILL.md | Interroga planos que tocam retenção e dimensionamento de CS (Chief Customer Officer). |
| lpbc_cdo-review | skills/lpbc_cdo-review/SKILL.md | Interroga planos de dados, arquitetura e produtização de dados (Chief Data Officer). |
| lpbc_ceo-advisor | skills/lpbc_ceo-advisor/SKILL.md | Orienta decisões estratégicas de CEO, desenvolvimento organizacional e stakeholders. |
| lpbc_cfo-review | skills/lpbc_cfo-review/SKILL.md | Interroga planos que envolvem dinheiro: unit economics, runway e alocação de capital. |
| lpbc_challenge | skills/lpbc_challenge/SKILL.md | Executa pré-mortem de planos imaginando falha futura para encontrar fraquezas. |
| lpbc_chief-ai-officer-advisor | skills/lpbc_chief-ai-officer-advisor/SKILL.md | Assessora decisões estratégicas de IA: build-vs-buy, risco regulatório e economia. |
| lpbc_chief-customer-officer-advisor | skills/lpbc_chief-customer-officer-advisor/SKILL.md | Assessora estratégia de retenção, segmentação de clientes e cobertura de CS. |
| lpbc_chief-data-officer-advisor | skills/lpbc_chief-data-officer-advisor/SKILL.md | Assessora estratégia de dados: direitos de treino de IA, arquitetura e valoração. |
| lpbc_chief-of-staff | skills/lpbc_chief-of-staff/SKILL.md | Roteia perguntas do fundador ao assessor C-level certo e sintetiza decisões. |
| lpbc_ciso-advisor | skills/lpbc_ciso-advisor/SKILL.md | Assessora liderança de segurança: risco em dólares, compliance e resposta a incidentes. |
| lpbc_ciso-review | skills/lpbc_ciso-review/SKILL.md | Interroga planos que tocam dados, compliance ou acesso a produção (CISO). |
| lpbc_cmo-advisor | skills/lpbc_cmo-advisor/SKILL.md | Assessora liderança de marketing: posicionamento, growth model e orçamento. |
| lpbc_cmo-review | skills/lpbc_cmo-review/SKILL.md | Interroga posicionamento, ICP e mix de canais de uma campanha (CMO). |
| lpbc_company-os | skills/lpbc_company-os/SKILL.md | Define o meta-framework operacional da empresa (EOS, Scaling Up, OKRs). |
| lpbc_context-engine | skills/lpbc_context-engine/SKILL.md | Carrega e gerencia o contexto da empresa para todas as skills de assessoria C-level. |
| lpbc_coo-advisor | skills/lpbc_coo-advisor/SKILL.md | Assessora liderança de operações: processos, OKRs e cadência operacional. |
| lpbc_cpo-advisor | skills/lpbc_cpo-advisor/SKILL.md | Assessora liderança de produto: visão, portfólio e product-market fit. |
| lpbc_cpo-review | skills/lpbc_cpo-review/SKILL.md | Interroga roadmap de produto, sinal de PMF e foco de portfólio (CPO). |
| lpbc_cro-advisor | skills/lpbc_cro-advisor/SKILL.md | Assessora liderança de receita: forecast, modelo de vendas e NRR (CRO). |
| lpbc_cro-review | skills/lpbc_cro-review/SKILL.md | Interroga pipeline, win rate, NRR e tempo de rampa de vendas (CRO). |
| lpbc_cross-eval | skills/lpbc_cross-eval/SKILL.md | Executa consenso multi-modelo (Claude, Codex, Gemini) sobre um memorando de board. |
| lpbc_cs-onboard | skills/lpbc_cs-onboard/SKILL.md | Conduz entrevista de onboarding do fundador para gerar o contexto da empresa. |
| lpbc_cto-advisor | skills/lpbc_cto-advisor/SKILL.md | Assessora liderança técnica: dívida técnica, escala de time e arquitetura (CTO). |
| lpbc_cto-review | skills/lpbc_cto-review/SKILL.md | Interroga arquitetura, escalabilidade e decisões de build-vs-buy (CTO). |
| lpbc_decide | skills/lpbc_decide/SKILL.md | Registra uma decisão aprovada em memória durável de duas camadas. |
| lpbc_decision-logger | skills/lpbc_decision-logger/SKILL.md | Gerencia arquitetura de memória de duas camadas para decisões de reuniões de board. |
| lpbc_execute | skills/lpbc_execute/SKILL.md | Gera plano de execução de 90 dias com marcos semanais a partir de uma decisão aprovada. |
| lpbc_executive-mentor | skills/lpbc_executive-mentor/SKILL.md | Testa planos de fundadores com pensamento adversarial e pós-mortens honestos. |
| lpbc_founder-mode | skills/lpbc_founder-mode/SKILL.md | Roteia automaticamente perguntas do fundador ao assessor C-level ou boardroom certo. |
| lpbc_freeze | skills/lpbc_freeze/SKILL.md | Trava uma decisão estratégica por um período de resfriamento contra reversão por impulso. |
| lpbc_gc-review | skills/lpbc_gc-review/SKILL.md | Interroga contratos, IP, regulatório e term sheets (General Counsel). |
| lpbc_hard-call | skills/lpbc_hard-call/SKILL.md | Aplica framework 10/10/10 e minimização de arrependimento a decisões sem boas opções. |
| lpbc_intl-expansion | skills/lpbc_intl-expansion/SKILL.md | Planeja estratégia de expansão internacional: mercados, entrada e localização. |
| lpbc_ma-playbook | skills/lpbc_ma-playbook/SKILL.md | Orienta estratégia de M&A: due diligence, valuation e integração pós-aquisição. |
| lpbc_office-hours | skills/lpbc_office-hours/SKILL.md | Interroga o fundador em 6 perguntas estilo YC antes de qualquer conselho estratégico. |
| lpbc_onboard | skills/lpbc_onboard/SKILL.md | Executa entrevista de fundador que popula o contexto da empresa para o C-suite. |
| lpbc_org-health-diagnostic | skills/lpbc_org-health-diagnostic/SKILL.md | Avalia saúde organizacional cruzando sinais de todos os papéis C-level. |
| lpbc_post-mortem | skills/lpbc_post-mortem/SKILL.md | Executa retrospectiva honesta de uma decisão executada contra suas premissas originais. |
| lpbc_postmortem | skills/lpbc_postmortem/SKILL.md | Executa análise 5-Whys sobre o que deu errado após lançamento ou trimestre ruim. |
| lpbc_scenario-war-room | skills/lpbc_scenario-war-room/SKILL.md | Modela cenários cruzados what-if com adversidade composta em toda a empresa. |
| lpbc_strategic-alignment | skills/lpbc_strategic-alignment/SKILL.md | Cascata estratégia da diretoria ao colaborador e corrige desalinhamentos de OKRs. |
| lpbc_stress-test | skills/lpbc_stress-test/SKILL.md | Testa premissas de negócio antes de apostar em um plano não validado. |
| lpbc_vpe-advisor | skills/lpbc_vpe-advisor/SKILL.md | Assessora VP de Engenharia: throughput DORA, contratação e estrutura de time. |
| lpbc_vpe-review | skills/lpbc_vpe-review/SKILL.md | Interroga planos de entrega, contratação e estrutura de engenharia (VPE). |

### Finanças & Operações de Negócio

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_budget-dashboard | skills/lpbc_budget-dashboard/SKILL.md | Gera dashboard financeiro interativo em HTML com projeções de economia e cenários. |
| lpbc_business-investment-advisor | skills/lpbc_business-investment-advisor/SKILL.md | Analisa investimentos de capital com ROI, IRR, NPV e período de payback. |
| lpbc_business-operations-skills | skills/lpbc_business-operations-skills/SKILL.md | Roteia demandas de operações internas: processos, fornecedores, capacidade e SOPs. |
| lpbc_capacity-planner | skills/lpbc_capacity-planner/SKILL.md | Dimensiona capacidade operacional e headcount com matemática de filas Erlang-C. |
| lpbc_cfo-advisor | skills/lpbc_cfo-advisor/SKILL.md | Assessora liderança financeira: modelagem, unit economics, fundraising e caixa. |
| lpbc_finance-skills | skills/lpbc_finance-skills/SKILL.md | Roteador para skills financeiras (análise financeira e métricas SaaS). |
| lpbc_financial-analyst | skills/lpbc_financial-analyst/SKILL.md | Realiza análise de índices financeiros, valuation DCF e forecasts rolantes. |
| lpbc_invoice-generator | skills/lpbc_invoice-generator/SKILL.md | Gera fatura profissional em PDF a partir de poucos detalhes do cliente. |
| lpbc_knowledge-ops | skills/lpbc_knowledge-ops/SKILL.md | Cria e valida SOPs e runbooks internos com checagem de completude 5W2H. |
| lpbc_process-mapper | skills/lpbc_process-mapper/SKILL.md | Mapeia processos de negócio ponta a ponta e identifica gargalos de ciclo. |
| lpbc_procurement-optimizer | skills/lpbc_procurement-optimizer/SKILL.md | Audita gastos SaaS, categoriza fornecedores e racionaliza a base de fornecedores. |
| lpbc_receipt-scanner | skills/lpbc_receipt-scanner/SKILL.md | Lê recibos e notas fiscais em PDF, extrai valores e monta relatório de despesas. |
| lpbc_research-finance | skills/lpbc_research-finance/SKILL.md | Gerencia orçamento de programa de P&D, burn rate e decisão capitalizar-vs-despesar. |
| lpbc_saas-metrics-coach | skills/lpbc_saas-metrics-coach/SKILL.md | Avalia saúde financeira SaaS: ARR, MRR, churn, LTV, CAC e NRR. |
| lpbc_vendor-management | skills/lpbc_vendor-management/SKILL.md | Audita e pontua relações com fornecedores SaaS: SLA, risco e consolidação. |

### Jurídico & Regulatório

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| escritorio-administrativo | skills/escritorio-administrativo/SKILL.md | Encaminha demandas de direito administrativo às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-aeronautico | skills/escritorio-aeronautico/SKILL.md | Encaminha demandas de direito aeronautico às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-agrario | skills/escritorio-agrario/SKILL.md | Encaminha demandas de direito agrario às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-ambiental | skills/escritorio-ambiental/SKILL.md | Encaminha demandas de direito ambiental às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-bancario | skills/escritorio-bancario/SKILL.md | Encaminha demandas de direito bancario às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-civel | skills/escritorio-civel/SKILL.md | Encaminha demandas de direito civel às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-consumidor | skills/escritorio-consumidor/SKILL.md | Encaminha demandas de direito consumidor às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-contratos | skills/escritorio-contratos/SKILL.md | Encaminha demandas de direito contratos às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-desportivo | skills/escritorio-desportivo/SKILL.md | Encaminha demandas de direito desportivo às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-digital | skills/escritorio-digital/SKILL.md | Encaminha demandas de direito digital às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-eleitoral | skills/escritorio-eleitoral/SKILL.md | Encaminha demandas de direito eleitoral às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-familia | skills/escritorio-familia/SKILL.md | Encaminha demandas de direito familia às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-imobiliario | skills/escritorio-imobiliario/SKILL.md | Encaminha demandas de direito imobiliario às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-internacional | skills/escritorio-internacional/SKILL.md | Encaminha demandas de direito internacional às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-juridico | skills/escritorio-juridico/SKILL.md | Orquestra demandas jurídicas multidisciplinares e a sequência estratégica de atuação. |
| escritorio-militar | skills/escritorio-militar/SKILL.md | Encaminha demandas de direito militar às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-penal | skills/escritorio-penal/SKILL.md | Encaminha demandas de direito penal às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-previdenciario | skills/escritorio-previdenciario/SKILL.md | Encaminha demandas de direito previdenciario às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-regulatorio | skills/escritorio-regulatorio/SKILL.md | Encaminha demandas de direito regulatorio às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-saude | skills/escritorio-saude/SKILL.md | Encaminha demandas de direito saude às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-societario | skills/escritorio-societario/SKILL.md | Encaminha demandas de direito societario às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-trabalhista | skills/escritorio-trabalhista/SKILL.md | Encaminha demandas de direito trabalhista às skills especializadas conforme os fatos e a atuação necessária. |
| escritorio-tributario | skills/escritorio-tributario/SKILL.md | Encaminha demandas de direito tributario às skills especializadas conforme os fatos e a atuação necessária. |
| lpbc_ai-act-readiness | skills/lpbc_ai-act-readiness/SKILL.md | Conduz interrogatório de prontidão para o EU AI Act antes de implantação na UE. |
| lpbc_aims-audit | skills/lpbc_aims-audit/SKILL.md | Conduz auditoria interna ISO/IEC 42001 (AIMS) com interrogatório de 6 perguntas. |
| lpbc_capa-officer | skills/lpbc_capa-officer/SKILL.md | Gerencia CAPA de QMS de dispositivos médicos com análise de causa raiz. |
| lpbc_compliance-os | skills/lpbc_compliance-os/SKILL.md | Orquestra múltiplos frameworks de compliance, sobreposição de controles e auditorias simuladas. |
| lpbc_compliance-readiness | skills/lpbc_compliance-readiness/SKILL.md | Interroga a prontidão de um programa de compliance multi-framework. |
| lpbc_contract-and-proposal-writer | skills/lpbc_contract-and-proposal-writer/SKILL.md | Gera contratos, propostas, SOWs e NDAs profissionais multi-jurisdição. |
| lpbc_contract-reviewer | skills/lpbc_contract-reviewer/SKILL.md | Revisa contratos e sinaliza cláusulas importantes antes da assinatura. |
| lpbc_eu-ai-act-specialist | skills/lpbc_eu-ai-act-specialist/SKILL.md | Classifica risco e obrigações de sistemas de IA sob o EU AI Act por artigo. |
| lpbc_fda-consultant-specialist | skills/lpbc_fda-consultant-specialist/SKILL.md | Assessora caminhos regulatórios FDA (510(k)/PMA/De Novo) e compliance QMSR. |
| lpbc_fda-qsr-audit-prep | skills/lpbc_fda-qsr-audit-prep/SKILL.md | Interroga prontidão para auditoria FDA QSR/QMSR (21 CFR 820). |
| lpbc_gdpr-audit-prep | skills/lpbc_gdpr-audit-prep/SKILL.md | Interroga prontidão para auditoria GDPR com citação de artigos específicos. |
| lpbc_gdpr-dsgvo-expert | skills/lpbc_gdpr-dsgvo-expert/SKILL.md | Automatiza compliance GDPR/DSGVO: varre riscos de privacidade e gera DPIAs. |
| lpbc_general-counsel-advisor | skills/lpbc_general-counsel-advisor/SKILL.md | Assessora revisão de contratos, estratégia de IP e mapeamento regulatório (GC). |
| lpbc_iso13485-audit-prep | skills/lpbc_iso13485-audit-prep/SKILL.md | Interroga prontidão para auditoria ISO 13485 de QMS de dispositivos médicos. |
| lpbc_iso27001-audit-prep | skills/lpbc_iso27001-audit-prep/SKILL.md | Interroga prontidão para auditoria ISO 27001 do ISMS. |
| lpbc_iso42001-specialist | skills/lpbc_iso42001-specialist/SKILL.md | Especialista em AIMS ISO/IEC 42001: gaps, registro de risco e plano de auditoria. |
| lpbc_judicial-workflow-br | skills/lpbc_judicial-workflow-br/SKILL.md | Coordena análise de materiais judiciais brasileiros com cronologia e revisão humana. |
| lpbc_mdr-745-specialist | skills/lpbc_mdr-745-specialist/SKILL.md | Especialista em EU MDR 2017/745: classificação, arquivo técnico e vigilância pós-mercado. |
| lpbc_patent | skills/lpbc_patent/SKILL.md | Realiza busca de prior art e inteligência de landscape de patentes. |
| lpbc_qms-audit-expert | skills/lpbc_qms-audit-expert/SKILL.md | Planeja e executa auditorias internas ISO 13485 para QMS de dispositivos médicos. |
| lpbc_quality-documentation-manager | skills/lpbc_quality-documentation-manager/SKILL.md | Gerencia controle de documentos de QMS: versionamento e conformidade 21 CFR Part 11. |
| lpbc_quality-manager-qmr | skills/lpbc_quality-manager-qmr/SKILL.md | Governa sistema de qualidade e lidera revisões de gestão conforme ISO 13485. |
| lpbc_quality-manager-qms-iso13485 | skills/lpbc_quality-manager-qms-iso13485/SKILL.md | Implementa e mantém QMS ISO 13485 para organizações de dispositivos médicos. |
| lpbc_ra-qm-skills | skills/lpbc_ra-qm-skills/SKILL.md | Roteador para 15 skills de regulatório e gestão de qualidade médica. |
| lpbc_regulatory-affairs-head | skills/lpbc_regulatory-affairs-head/SKILL.md | Prepara submissões FDA (510(k), PMA) e documentação técnica CE Marking sob EU MDR. |
| lpbc_risk-management-specialist | skills/lpbc_risk-management-specialist/SKILL.md | Implementa gestão de risco ISO 14971 no ciclo de vida de dispositivos médicos. |
| lpbc_soc2-audit-prep | skills/lpbc_soc2-audit-prep/SKILL.md | Interroga prontidão para SOC 2 Type II no período de observação. |
| lpbc_soc2-compliance | skills/lpbc_soc2-compliance/SKILL.md | Prepara auditorias SOC 2, mapeia Trust Service Criteria e coleta evidências. |

### Marketing & Growth

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_ab-test-setup | skills/lpbc_ab-test-setup/SKILL.md | Planeja, projeta e implementa testes A/B e experimentos de conversão. |
| lpbc_ad-creative | skills/lpbc_ad-creative/SKILL.md | Gera e escala variações de copy criativo para anúncios pagos (RSA, Meta, LinkedIn). |
| lpbc_aeo | skills/lpbc_aeo/SKILL.md | Otimiza conteúdo para ser citado por modelos de IA como ChatGPT e Perplexity (AEO). |
| lpbc_analytics-tracking | skills/lpbc_analytics-tracking/SKILL.md | Configura e audita rastreamento de analytics (GA4, GTM, eventos e conversões). |
| lpbc_app-store-optimization | skills/lpbc_app-store-optimization/SKILL.md | Pesquisa palavras-chave e otimiza metadados para visibilidade em App Store e Play Store. |
| lpbc_campaign-analytics | skills/lpbc_campaign-analytics/SKILL.md | Analisa performance de campanhas com atribuição multi-touch, funil e ROI. |
| lpbc_churn-prevention | skills/lpbc_churn-prevention/SKILL.md | Reduz churn voluntário e involuntário com fluxos de cancelamento e dunning. |
| lpbc_cold-email | skills/lpbc_cold-email/SKILL.md | Escreve e melhora sequências de cold email B2B para prospecção. |
| lpbc_competitive-intel | skills/lpbc_competitive-intel/SKILL.md | Rastreia concorrentes sistematicamente para alimentar posicionamento e battlecards. |
| lpbc_competitive-teardown | skills/lpbc_competitive-teardown/SKILL.md | Analisa produtos concorrentes e sintetiza inteligência competitiva estruturada. |
| lpbc_competitor-alternatives | skills/lpbc_competitor-alternatives/SKILL.md | Cria páginas de comparação e alternativas a concorrentes para SEO e vendas. |
| lpbc_content-creator | skills/lpbc_content-creator/SKILL.md | Redireciona pedidos de criação de conteúdo para as skills especializadas corretas. |
| lpbc_content-humanizer | skills/lpbc_content-humanizer/SKILL.md | Torna conteúdo gerado por IA mais humano, autêntico e com personalidade. |
| lpbc_content-production | skills/lpbc_content-production/SKILL.md | Executa a produção completa de conteúdo, do tema ao texto pronto para publicar. |
| lpbc_content-strategy | skills/lpbc_content-strategy/SKILL.md | Planeja estratégia de conteúdo e define quais tópicos abordar. |
| lpbc_copy-editing | skills/lpbc_copy-editing/SKILL.md | Edita e revisa copy de marketing existente em múltiplas passadas focadas. |
| lpbc_copywriting | skills/lpbc_copywriting/SKILL.md | Escreve e reescreve copy de marketing para páginas de produto, preço e home. |
| lpbc_demo-video | skills/lpbc_demo-video/SKILL.md | Cria vídeos demo, walkthroughs de produto e apresentações animadas. |
| lpbc_email-sequence | skills/lpbc_email-sequence/SKILL.md | Cria e otimiza sequências de email, drip campaigns e programas de lifecycle. |
| lpbc_form-cro | skills/lpbc_form-cro/SKILL.md | Otimiza formulários de captura de leads, contato e demonstração para conversão. |
| lpbc_free-tool-strategy | skills/lpbc_free-tool-strategy/SKILL.md | Planeja ferramentas gratuitas de marketing para geração de leads e SEO. |
| lpbc_internal-narrative | skills/lpbc_internal-narrative/SKILL.md | Constrói uma narrativa coerente da empresa para todas as audiências. |
| lpbc_launch-strategy | skills/lpbc_launch-strategy/SKILL.md | Planeja lançamento de produto, anúncio de feature ou estratégia de release. |
| lpbc_market-research | skills/lpbc_market-research/SKILL.md | Dimensiona mercado (TAM/SAM/SOM), planeja amostragem e segmenta o mercado. |
| lpbc_marketing-context | skills/lpbc_marketing-context/SKILL.md | Cria e mantém o documento de contexto de marketing usado por outras skills. |
| lpbc_marketing-demand-acquisition | skills/lpbc_marketing-demand-acquisition/SKILL.md | Cria campanhas de geração de demanda e otimiza mídia paga multicanal. |
| lpbc_marketing-ideas | skills/lpbc_marketing-ideas/SKILL.md | Fornece 139 ideias e estratégias de marketing para produtos SaaS. |
| lpbc_marketing-ops | skills/lpbc_marketing-ops/SKILL.md | Roteador central do ecossistema de skills de marketing. |
| lpbc_marketing-psychology | skills/lpbc_marketing-psychology/SKILL.md | Aplica princípios psicológicos e modelos mentais ao marketing. |
| lpbc_marketing-skills | skills/lpbc_marketing-skills/SKILL.md | Diretório e roteador da biblioteca de skills de marketing (44 especialistas). |
| lpbc_marketing-strategy-pmm | skills/lpbc_marketing-strategy-pmm/SKILL.md | Define posicionamento, GTM, inteligência competitiva e lançamentos de produto. |
| lpbc_morning-briefing | skills/lpbc_morning-briefing/SKILL.md | Faz varredura diária do setor com oportunidades de conteúdo e nível de urgência. |
| lpbc_onboarding-cro | skills/lpbc_onboarding-cro/SKILL.md | Otimiza onboarding pós-cadastro, ativação de usuário e tempo até o valor. |
| lpbc_page-cro | skills/lpbc_page-cro/SKILL.md | Otimiza conversão de páginas de marketing como home, preço e landing pages. |
| lpbc_paid-ads | skills/lpbc_paid-ads/SKILL.md | Ajuda com campanhas de mídia paga em Google, Meta, LinkedIn e X. |
| lpbc_paywall-upgrade-cro | skills/lpbc_paywall-upgrade-cro/SKILL.md | Cria e otimiza paywalls, telas de upgrade e modais de upsell in-app. |
| lpbc_popup-cro | skills/lpbc_popup-cro/SKILL.md | Cria e otimiza popups, modais e banners para conversão. |
| lpbc_programmatic-seo | skills/lpbc_programmatic-seo/SKILL.md | Cria páginas de SEO em escala usando templates e dados. |
| lpbc_prompt-engineer-toolkit | skills/lpbc_prompt-engineer-toolkit/SKILL.md | Transforma prompts de marketing em ativos versionados testados com A/B. |
| lpbc_referral-program | skills/lpbc_referral-program/SKILL.md | Projeta, lança e otimiza programas de indicação e afiliados. |
| lpbc_schema-markup | skills/lpbc_schema-markup/SKILL.md | Implementa, audita e valida dados estruturados (schema.org/JSON-LD) no site. |
| lpbc_seo-audit | skills/lpbc_seo-audit/SKILL.md | Audita e melhora SEO técnico, on-page e de descoberta por IA de sites. |
| lpbc_signup-flow-cro | skills/lpbc_signup-flow-cro/SKILL.md | Otimiza fluxos de cadastro, registro e ativação de trial. |
| lpbc_site-architecture | skills/lpbc_site-architecture/SKILL.md | Audita e planeja estrutura de URLs, navegação e linkagem interna do site. |
| lpbc_social-content | skills/lpbc_social-content/SKILL.md | Cria, agenda e otimiza conteúdo de redes sociais multiplataforma. |
| lpbc_social-media-analyzer | skills/lpbc_social-media-analyzer/SKILL.md | Analisa performance de campanhas sociais: engajamento, ROI e benchmarks. |
| lpbc_social-media-manager | skills/lpbc_social-media-manager/SKILL.md | Desenvolve estratégia de redes sociais, calendário de conteúdo e engajamento. |
| lpbc_video-content-strategist | skills/lpbc_video-content-strategist/SKILL.md | Planeja estratégia de vídeo, roteiros e pipelines de conteúdo curto (Reels/TikTok). |
| lpbc_webinar-marketing | skills/lpbc_webinar-marketing/SKILL.md | Planeja, promove e otimiza webinars e eventos virtuais para conversão. |
| lpbc_x-twitter-growth | skills/lpbc_x-twitter-growth/SKILL.md | Motor de crescimento no X/Twitter: threads virais, engajamento e análise de perfil. |

### Produtividade Pessoal & Comunicação

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_behuman | skills/lpbc_behuman/SKILL.md | Torna respostas de IA mais humanas, autênticas e menos robóticas. |
| lpbc_capture | skills/lpbc_capture/SKILL.md | Organiza brain dumps caóticos em um sistema estruturado e acionável. |
| lpbc_caveman | skills/lpbc_caveman/SKILL.md | Comunica de forma ultra-comprimida, cortando cerca de 75% do uso de tokens. |
| lpbc_claude-coach | skills/lpbc_claude-coach/SKILL.md | Ensina o usuário a se tornar um power user do Claude com dicas de otimização. |
| lpbc_collab-proof | skills/lpbc_collab-proof/SKILL.md | Analisa o que o Claude contribuiu versus o que o usuário conduziu em uma sessão. |
| lpbc_email-drafter | skills/lpbc_email-drafter/SKILL.md | Escreve emails profissionais para qualquer situação: outreach, follow-up, negociação. |
| lpbc_grill-me | skills/lpbc_grill-me/SKILL.md | Interroga o usuário sobre um plano até alcançar entendimento compartilhado. |
| lpbc_grill-with-docs | skills/lpbc_grill-with-docs/SKILL.md | Interroga um plano contra a linguagem e decisões documentadas do projeto. |
| lpbc_handoff | skills/lpbc_handoff/SKILL.md | Compacta a conversa atual em um documento de handoff para outro agente continuar. |
| lpbc_humanizer | skills/lpbc_humanizer/SKILL.md | Remove sinais de escrita gerada por IA para soar mais natural e humano. |
| lpbc_inbox-setup | skills/lpbc_inbox-setup/SKILL.md | Configura base de conhecimento personalizada para triagem de e-mails via entrevista. |
| lpbc_inbox-triage | skills/lpbc_inbox-triage/SKILL.md | Executa triagem completa de caixa de entrada usando a base de conhecimento configurada. |
| lpbc_learning-path-generator | skills/lpbc_learning-path-generator/SKILL.md | Cria um plano de aprendizado estruturado para qualquer habilidade ou tópico. |
| lpbc_llm-wiki | skills/lpbc_llm-wiki/SKILL.md | Mantém uma base de conhecimento pessoal (segundo cérebro) no Obsidian com ingestão por LLM. |
| lpbc_meeting-analyzer | skills/lpbc_meeting-analyzer/SKILL.md | Analisa transcrições de reuniões para padrões comportamentais e feedback de coaching. |
| lpbc_reflect | skills/lpbc_reflect/SKILL.md | Pausa a execução para reavaliar honestamente direção, premissas e viés. |
| lpbc_remember | skills/lpbc_remember/SKILL.md | Salva explicitamente conhecimento importante na memória automática com timestamp. |
| lpbc_team-communications | skills/lpbc_team-communications/SKILL.md | Escreve comunicações internas: updates 3P, newsletters e relatórios de status. |
| lpbc_the-fool | skills/lpbc_the-fool/SKILL.md | Desafia ideias e planos com raciocínio crítico estruturado (devil's advocate). |

### Produto & Gestão de Projetos

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_agile-product-owner | skills/lpbc_agile-product-owner/SKILL.md | Gerencia backlog ágil, histórias de usuário, critérios de aceite e velocidade de sprint. |
| lpbc_atlassian-admin | skills/lpbc_atlassian-admin/SKILL.md | Administra produtos Atlassian (Jira, Confluence, Bitbucket) e governança de acesso. |
| lpbc_atlassian-mcp | skills/lpbc_atlassian-mcp/SKILL.md | Integra Jira e Confluence via protocolo MCP para consultas JQL/CQL e sincronização. |
| lpbc_atlassian-templates | skills/lpbc_atlassian-templates/SKILL.md | Cria e gerencia templates e blueprints reutilizáveis no Jira e Confluence. |
| lpbc_code-to-prd | skills/lpbc_code-to-prd/SKILL.md | Faz engenharia reversa de um codebase para gerar um PRD completo e detalhado. |
| lpbc_confluence-expert | skills/lpbc_confluence-expert/SKILL.md | Cria e gerencia espaços, templates e governança de conteúdo no Confluence. |
| lpbc_experiment-designer | skills/lpbc_experiment-designer/SKILL.md | Planeja experimentos de produto, hipóteses testáveis e tamanho amostral. |
| lpbc_feature-forge | skills/lpbc_feature-forge/SKILL.md | Conduz workshops de requisitos gerando specs, histórias de usuário e critérios de aceite. |
| lpbc_jira-expert | skills/lpbc_jira-expert/SKILL.md | Configura projetos Jira, JQL, workflows, campos customizados e automações. |
| lpbc_pm-skills | skills/lpbc_pm-skills/SKILL.md | Roteador para skills de gestão de projetos (PM quant, scrum, Jira, Confluence). |
| lpbc_product-analytics | skills/lpbc_product-analytics/SKILL.md | Define KPIs de produto, dashboards de métricas e análise de coorte e retenção. |
| lpbc_product-discovery | skills/lpbc_product-discovery/SKILL.md | Valida oportunidades de produto e testa problem-solution fit antes de entregar. |
| lpbc_product-manager-toolkit | skills/lpbc_product-manager-toolkit/SKILL.md | Fornece RICE, análise de entrevistas, templates de PRD e frameworks de discovery. |
| lpbc_product-research | skills/lpbc_product-research/SKILL.md | Planeja pesquisa de produto/usuário, saturação amostral e síntese de insights. |
| lpbc_product-skills | skills/lpbc_product-skills/SKILL.md | Roteador para 12 skills de produto (RICE, OKRs, UX research, roadmaps). |
| lpbc_product-strategist | skills/lpbc_product-strategist/SKILL.md | Gera cascata de OKRs, planejamento trimestral e análise de landscape competitivo. |
| lpbc_roadmap-communicator | skills/lpbc_roadmap-communicator/SKILL.md | Prepara narrativas de roadmap, release notes e atualizações para stakeholders. |
| lpbc_scrum-master | skills/lpbc_scrum-master/SKILL.md | Facilita Scrum, métricas e standups fundamentados em commits, PRs e tickets, destacando bloqueios. |
| lpbc_senior-pm | skills/lpbc_senior-pm/SKILL.md | Gerencia portfólio de projetos enterprise com EMV, Monte Carlo e WSJF. |
| lpbc_spec-driven-workflow | skills/lpbc_spec-driven-workflow/SKILL.md | Escreve specs e critérios de aceite antes do código, gerando testes a partir delas. |

### QA & Testes

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_a11y-audit | skills/lpbc_a11y-audit/SKILL.md | Audita e corrige violações de acessibilidade WCAG 2.2 em React, Vue, Angular e HTML. |
| lpbc_adversarial-reviewer | skills/lpbc_adversarial-reviewer/SKILL.md | Realiza revisão de código adversarial e crítica para evitar autoavaliação complacente. |
| lpbc_api-design-reviewer | skills/lpbc_api-design-reviewer/SKILL.md | Revisa design de APIs REST com linting automatizado e detecção de breaking changes. |
| lpbc_api-test-suite-builder | skills/lpbc_api-test-suite-builder/SKILL.md | Gera testes de API, suítes de integração e testes de contrato para endpoints REST. |
| lpbc_browserstack | skills/lpbc_browserstack/SKILL.md | Executa testes cross-browser na nuvem via BrowserStack. |
| lpbc_code-reviewer | skills/lpbc_code-reviewer/SKILL.md | Automatiza revisão de código multi-linguagem analisando complexidade e risco de PRs. |
| lpbc_coverage | skills/lpbc_coverage/SKILL.md | Analisa lacunas de cobertura de testes Playwright. |
| lpbc_fix | skills/lpbc_fix/SKILL.md | Corrige testes Playwright falhos ou instáveis (flaky). |
| lpbc_full-page-screenshot | skills/lpbc_full-page-screenshot/SKILL.md | Captura screenshots de página inteira, incluindo SPAs e conteúdo lazy-loaded. |
| lpbc_generate | skills/lpbc_generate/SKILL.md | Gera testes Playwright automaticamente para componentes e páginas. |
| lpbc_migrate | skills/lpbc_migrate/SKILL.md | Migra testes de Cypress ou Selenium para Playwright. |
| lpbc_playwright-expert | skills/lpbc_playwright-expert/SKILL.md | Escreve testes E2E com Playwright e depura testes de navegador instáveis. |
| lpbc_pr-review-expert | skills/lpbc_pr-review-expert/SKILL.md | Revisa pull requests, analisa mudanças de código e problemas de segurança. |
| lpbc_report | skills/lpbc_report/SKILL.md | Gera relatório de resultados de testes Playwright. |
| lpbc_senior-qa | skills/lpbc_senior-qa/SKILL.md | Gera testes unitários, integração e E2E para React/Next.js com Jest e Playwright. |
| lpbc_ship-gate | skills/lpbc_ship-gate/SKILL.md | Executa auditoria pré-produção que bloqueia deploy até itens críticos passarem. |
| lpbc_skill-tester | skills/lpbc_skill-tester/SKILL.md | Valida, testa e pontua a qualidade de skills com scoring multidimensional. |
| lpbc_tdd-guide | skills/lpbc_tdd-guide/SKILL.md | Guia desenvolvimento orientado a testes (TDD) com fixtures, mocks e red-green-refactor. |
| lpbc_test-master | skills/lpbc_test-master/SKILL.md | Gera testes, estratégias de mock, cobertura e planos de teste funcionais/performance/segurança. |
| lpbc_testrail | skills/lpbc_testrail/SKILL.md | Sincroniza testes e resultados com o TestRail. |
| lpbc_webapp-testing | skills/lpbc_webapp-testing/SKILL.md | Testa aplicações web locais com Playwright: screenshots, logs e depuração de UI. |
| playwright-pro | skills/lpbc_pw/SKILL.md | Toolkit Playwright de produção: geração, correção de flaky, migração e relatórios. |

### RH & Cultura Organizacional

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_change-management | skills/lpbc_change-management/SKILL.md | Estrutura o rollout de mudanças organizacionais com o modelo ADKAR. |
| lpbc_chro-advisor | skills/lpbc_chro-advisor/SKILL.md | Assessora liderança de pessoas: contratação, remuneração, estrutura e retenção. |
| lpbc_culture-architect | skills/lpbc_culture-architect/SKILL.md | Constrói e mede cultura organizacional como comportamento operacional, não pôsteres. |
| lpbc_difficult-conversation-prep | skills/lpbc_difficult-conversation-prep/SKILL.md | Prepara roteiro e respostas para conversas difíceis ou de alto risco. |
| lpbc_founder-coach | skills/lpbc_founder-coach/SKILL.md | Desenvolve liderança pessoal de fundadores: delegação, energia e blind spots. |
| lpbc_internal-comms | skills/lpbc_internal-comms/SKILL.md | Redige e sequencia comunicações internas de mudança organizacional. |
| lpbc_interview-system-designer | skills/lpbc_interview-system-designer/SKILL.md | Projeta processos de entrevista, matrizes de competência e rubricas de avaliação. |

### Redes & Firewall

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_opnsense-firewall | skills/lpbc_opnsense-firewall/SKILL.md | Projeta, audita e automatiza firewalls OPNsense: regras, VLANs, VPN e alta disponibilidade. |
| lpbc_pfsense-firewall | skills/lpbc_pfsense-firewall/SKILL.md | Projeta, audita e documenta firewalls pfSense: regras, VLANs, VPN e CARP HA. |

### Segurança & Compliance Técnico

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_ai-security | skills/lpbc_ai-security/SKILL.md | Avalia sistemas de IA/ML quanto a prompt injection, jailbreak e envenenamento de dados. |
| lpbc_cloud-security | skills/lpbc_cloud-security/SKILL.md | Avalia infraestrutura cloud quanto a configurações inseguras e escalonamento de IAM. |
| lpbc_dependency-auditor | skills/lpbc_dependency-auditor/SKILL.md | Audita dependências com scanners, evidências atuais, alcance no código, manutenção e distinção entre produção e desenvolvimento. |
| lpbc_email-forensics | skills/lpbc_email-forensics/SKILL.md | Analisa e-mails forensicamente para investigação, antifraude e resposta a incidentes. |
| lpbc_env-secrets-manager | skills/lpbc_env-secrets-manager/SKILL.md | Audita higiene de variáveis de ambiente e segredos em desenvolvimento e produção. |
| lpbc_incident-postmortem | skills/lpbc_incident-postmortem/SKILL.md | Escreve pós-mortem técnico blameless de incidente: timeline, 5 Whys, action items SMART. |
| lpbc_incident-response | skills/lpbc_incident-response/SKILL.md | Classifica e escala incidentes de segurança com coleta de evidências forenses. |
| lpbc_information-security-manager-iso27001 | skills/lpbc_information-security-manager-iso27001/SKILL.md | Implementa ISMS ISO 27001 e governança de cibersegurança para HealthTech. |
| lpbc_isms-audit-expert | skills/lpbc_isms-audit-expert/SKILL.md | Audita ISMS ISO 27001: controles do Anexo A, SOA e não conformidades. |
| lpbc_oauth-redirect-security | skills/lpbc_oauth-redirect-security/SKILL.md | Projeta e revisa fluxos OAuth 2.0, PKCE, validação de state e magic links. |
| lpbc_red-team | skills/lpbc_red-team/SKILL.md | Planeja e executa engajamentos de red team autorizados e simulações ofensivas. |
| lpbc_secrets-vault-manager | skills/lpbc_secrets-vault-manager/SKILL.md | Configura infraestrutura de gestão de segredos: Vault, AWS/Azure/GCP Secret Manager. |
| lpbc_secure-code-guardian | skills/lpbc_secure-code-guardian/SKILL.md | Implementa autenticação, validação de entrada e prevenção do OWASP Top 10. |
| lpbc_security-guidance | skills/lpbc_security-guidance/SKILL.md | Detecta padrões inseguros de código antes de Edit/Write via hook do Claude Code. |
| lpbc_security-pen-testing | skills/lpbc_security-pen-testing/SKILL.md | Realiza pentest, varredura de vulnerabilidades e checks OWASP Top 10. |
| lpbc_security-reviewer | skills/lpbc_security-reviewer/SKILL.md | Identifica vulnerabilidades de segurança e gera relatórios de auditoria com severidade. |
| lpbc_senior-secops | skills/lpbc_senior-secops/SKILL.md | Executa SAST/DAST, planos de remediação de CVE e compliance SOC2/PCI-DSS. |
| lpbc_senior-security | skills/lpbc_senior-security/SKILL.md | Executa threat modeling STRIDE/DREAD e roteia para skills de segurança especializadas. |
| lpbc_skill-security-auditor | skills/lpbc_skill-security-auditor/SKILL.md | Audita riscos em skills com triagem contextual de padrões defensivos e análise de JavaScript embutido em HTML. |
| lpbc_threat-detection | skills/lpbc_threat-detection/SKILL.md | Realiza threat hunting orientado a hipótese com IOCs e detecção de anomalias. |

### Skills de Sistema do Hub

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_imagegen | skills/lpbc_imagegen/SKILL.md | Gera ou edita imagens raster via IA quando o resultado deve ser um asset bitmap. |
| lpbc_openai-docs | skills/lpbc_openai-docs/SKILL.md | Documenta modelos, preços, tarefas agendadas, skills e autoconhecimento do Codex/OpenAI. |
| lpbc_plugin-creator | skills/lpbc_plugin-creator/SKILL.md | Cria e organiza diretórios de plugin para o Codex com manifesto plugin.json válido. |
| lpbc_review-agent | skills/lpbc_review-agent/SKILL.md | Realiza revisão read-only e focada em defeitos de uma mudança de código especificada. |
| lpbc_skill-installer | skills/lpbc_skill-installer/SKILL.md | Instala skills do Codex em $CODEX_HOME/skills a partir de lista curada ou repositório GitHub. |

### Vendas & Comercial

| Skill | Arquivo Principal | Objetivo |
|---|---|---|
| lpbc_business-growth-skills | skills/lpbc_business-growth-skills/SKILL.md | Roteador para skills de crescimento e receita (CS, sales engineering, revops, contratos). |
| lpbc_channel-economics | skills/lpbc_channel-economics/SKILL.md | Rebalanceia economia de canais diretos vs. parceiros com custo de servir e ROI. |
| lpbc_commercial-forecaster | skills/lpbc_commercial-forecaster/SKILL.md | Constrói previsão trimestral de bookings/ARR decompondo pipeline por confiança. |
| lpbc_commercial-policy | skills/lpbc_commercial-policy/SKILL.md | Projeta política comercial: matriz de desconto, aprovações e fluxo de exceções. |
| lpbc_commercial-skills | skills/lpbc_commercial-skills/SKILL.md | Roteia demandas comerciais: pricing, deal desk, parcerias, RFP e previsão. |
| lpbc_customer-success-manager | skills/lpbc_customer-success-manager/SKILL.md | Monitora saúde de clientes, risco de churn e oportunidades de expansão. |
| lpbc_deal-desk | skills/lpbc_deal-desk/SKILL.md | Revisa negócios individuais: descontos, margem, redlines e aprovação nomeada. |
| lpbc_partnerships-architect | skills/lpbc_partnerships-architect/SKILL.md | Decide sobre parcerias, tier, GTM conjunto e revshare para novos parceiros. |
| lpbc_pricing-strategist | skills/lpbc_pricing-strategist/SKILL.md | Projeta modelo de precificação e faixa de preço com análise Van Westendorp. |
| lpbc_pricing-strategy | skills/lpbc_pricing-strategy/SKILL.md | Projeta e comunica precificação SaaS: tiers, métricas de valor e aumento de preço. |
| lpbc_revenue-operations | skills/lpbc_revenue-operations/SKILL.md | Analisa saúde do pipeline de vendas, precisão de forecast e eficiência de GTM. |
| lpbc_rfp-responder | skills/lpbc_rfp-responder/SKILL.md | Estrutura respostas a RFP/RFI mapeando requisitos a provas e temas de vitória. |
| lpbc_sales-engineer | skills/lpbc_sales-engineer/SKILL.md | Analisa gaps de RFP/RFI, matrizes competitivas e planeja engajamentos de POC. |
