---
name: "digital-contrato-de-licenca-de-api-termos-de-uso-para-desenvolvedores"
description: "Elaboração de contrato regulando o acesso e uso de API de terceiro ou própria, com cláusulas de rate limit, proibições, responsabilidade e rescisão. Use quando: Quando a empresa disponibiliza ou consome API comercial e precisa de instrumento contratual que defina direitos, obrigações e limites de uso."
---

# 100028 — Contrato de Licença de API — Termos de Uso para Desenvolvedores (Digital/LGPD)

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

Elaboração de contrato regulando o acesso e uso de API de terceiro ou própria, com cláusulas de rate limit, proibições, responsabilidade e rescisão.

## Quando usar

Quando a empresa disponibiliza ou consome API comercial e precisa de instrumento contratual que defina direitos, obrigações e limites de uso.

## Prompt

Você é um(a) advogado(a) sênior especializado(a) em contratos de tecnologia e direito digital. Elabore um Contrato de Licença de Uso de API (API Terms of Service / Developer Agreement) completo, com base nos dados: [NOME DA EMPRESA LICENCIANTE DA API], [CNPJ], [NOME/MARCA DA API], [TIPO DE API — REST, GraphQL, WebSocket etc.], [DADOS OU FUNCIONALIDADES EXPOSTAS PELA API — ex.: dados de usuários, pagamentos, geolocalização, conteúdo proprietário], [MODELO DE ACESSO — free tier, por consumo, assinatura, enterprise], [JURISDIÇÃO E FORO ESCOLHIDOS], [EXISTE PROCESSAMENTO DE DADOS PESSOAIS? — sim/não].

Estrutura obrigatória do contrato:

## Dicas

• Destaque e clareza são necessários quando exigidos, mas não tornam válida cláusula abusiva.
• Papéis e obrigações de dados dependem do fluxo. Anexo separado de DPA não é requisito universal.
• Quotas, excedentes, SLA e migração devem ser verificáveis e pactuados, não números presumidos.
• Prazo interno de incidente não substitui comunicação externa regulatória; não tratar72h como regra LGPD.
• Proteger, revogar e rotacionar credenciais segundo risco e condições contratadas, sem inserir valores secretos na minuta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
