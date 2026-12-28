---
name: "digital-contrato-de-escrow-de-codigo-fonte-de-software"
description: "Contrato de custódia de código e materiais técnicos com condições de liberação e licença de continuidade, sujeito a verificação técnica, direitos de terceiros e regime insolvencial aplicável. Use quando: Quando empresa contratante de software crítico (ERP, sistema hospitalar) exige como condição contratual a garantia de acesso ao código-fonte em cenários de contingência."
---

# 100055 — Contrato de Escrow de Código-Fonte de Software (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Contrato de custódia de código e materiais técnicos com condições de liberação e licença de continuidade, sujeito a verificação técnica, direitos de terceiros e regime insolvencial aplicável.

## Quando usar

Quando empresa contratante de software crítico (ERP, sistema hospitalar) exige como condição contratual a garantia de acesso ao código-fonte em cenários de contingência.

## Prompt

Você é advogado especializado em contratos de tecnologia. Prepare contrato tripartite de escrow de código-fonte ajustado às informações verificadas. Não garanta continuidade apenas por existir depósito nem invente certificação de agente, teste realizado ou direito de terceiros.

1. PARTES, CONTEXTO E OBJETO
Identificar depositante, beneficiário e agente, poderes, contrato de licença principal, setor regulado, criticidade, sistemas e versões. Avaliar capacidade técnica, independência e substituição do custodiante sem recomendar nomes não verificados. Escopo inclui código, dependências/versões/licenças, build, instruções e documentação necessários ao objetivo pactuado. Descrever exclusões, serviços externos e limitações. Não incluir credenciais ou dados pessoais de produção em pacote comum; prever gestão segura de eventual material sensível indispensável em instrumento próprio.

2. DEPÓSITO E TESTES
Definir entrega, periodicidade e gatilhos de atualização por versão efetivamente usada, inventário, hash e algoritmo, criptografia, backup, acesso e cadeia de custódia. Hash verifica correspondência, não compilação ou funcionalidade. Pactuar escopo, ambiente, critérios de aceite e frequência de testes reproduzíveis, responsabilidades e tratamento de falhas; não inventar obrigação legal anual nem relatório positivo. Contemplar patches críticos e dependências, não só versões major. Registrar diferença entre inspeção de integridade e verificação operacional.

3. EVENTOS E LIBERAÇÃO
Listar eventos objetivamente verificáveis, notificação, prova, prazo de cura/contestação e urgência proporcional. Distinguir descumprimento de suporte, descontinuação, encerramento e procedimentos de insolvência. Falência/recuperação não autorizam liberação automática universal por arts47/75 da Lei11.101/2005. Examinar art117 sobre contratos bilaterais, titularidade, direitos da massa/credores, plano e decisões do juízo competente; cláusula não afasta normas imperativas. Não prometer SLA universal de24h por falência. Prever plano emergencial lícito e verificação de impedimentos, sem converter agente em árbitro sem convenção válida. Disputa técnica e decisão jurídica são funções distintas.

4. DIREITOS E USO APÓS LIBERAÇÃO
Custódia/liberação não transfere autoria nem direitos além dos efetivamente licenciados. Definir previamente licença de continuidade, prazo coerente com transição, usuários, manutenção, adaptação, compilação e terceiros de suporte sob sigilo. Não usar 'irrevogável e temporária' sem precisar condições, sobrevivência e término. Verificar se depositante pode conceder direitos dos módulos e dependências, inclusive OSS; preservar obrigações e não prometer sublicença inexistente. Definir relação com licença principal e hipóteses de sobrevivência sem afirmar oponibilidade absoluta na insolvência.

5. OBRIGAÇÕES, SIGILO E DADOS
Pactuar remuneração/rateio, limites de responsabilidade compatíveis com lei, seguro quando negociado, padrões e incidentes, auditores autorizados, responsabilização por liberação indevida e por retenção contrária ao contrato. Sigilo com exceções legais/judiciais, acesso mínimo autorizado e aviso quando permitido, não proibição absoluta de cumprir ordem. Aplicar LGPD por funções reais e dados efetivamente tratados, inclusive base, segurança, suboperadores, localização e transferências, sem anexar dados pessoais desnecessários. Multas proporcionais sujeitas ao regime legal.

6. VIGÊNCIA E DISPUTAS
Prever substituição/migração verificável do agente, continuidade, cópias, término e devolução/eliminação com retenções legais e de prova. Não extinguir automaticamente garantia justamente quando necessária. Escolher jurisdição ou arbitragem conforme vontade válida, direitos disponíveis e regime de adesão/consumo; separar perícia contratual de arbitragem da Lei9.307/1996. Preservar medidas urgentes e competência legal. Foro escrito com pertinência ao negócio, domicílio/residência de parte ou local da obrigação, conforme CPC63§1 e ressalva consumerista; não renúncia irrestrita a qualquer competência.

7. FORMALIZAÇÃO E SAÍDA
Assinatura eletrônica: analisar validade, autoria e integridade conforme MP2.200-2/2001 art10 e regras aplicáveis; não usar Lei14.063/2020 isoladamente como fundamento universal para contrato privado. Para executividade, verificar obrigação certa/líquida/exigível e CPC784III/§4; dispensa de testemunhas em título eletrônico depende de integridade conferida por provedor de assinatura, não apenas ser PDF. Não assinar ou transmitir credenciais. Entregar minuta numerada com anexos técnicos, escolhas negociais destacadas e dados faltantes, sem declarar testes ou aprovações inexistentes; revisão profissional antes de assinatura.

## Dicas

• Código depositado não é continuidade garantida: teste build, documentação, licenças e dependências no escopo contratado.
• Frequência de verificação e SLA são escolhas justificadas por risco, não dever anual ou liberação24h universais.
• Recuperação/falência exigem enquadramento jurídico próprio; contrato não prevalece automaticamente sobre juízo e direitos da massa.
• Separe segredos de produção do pacote técnico e estabeleça custódia proporcional, com exceções legais ao sigilo.
• Verifique a licença para manutenção por terceiro e sobrevivência coerente; não conceda direitos que o depositante não possui.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100055 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
