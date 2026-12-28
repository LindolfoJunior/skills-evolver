---
name: "digital-resposta-a-titular-de-dados"
description: "Gera resposta a direitos do titular previstos na LGPD, distinguindo confirmação/acesso dos demais pedidos e identificando prazo, forma de resposta e regime especial aplicável. Use quando: - Ao receber solicitação de acesso, correção ou exclusão de dados de um titular - Para responder pedidos de portabilidade de dados - Quando titular solicita revogação de consentimento ou oposição ao tratamento - Para responder solicitações de informação sobre compartilhamento com terceiros - Quando for necessário negar o pedido com justificativa legal"
---

# 5 — Resposta a Titular de Dados (Digital/LGPD)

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

Gera resposta a direitos do titular previstos na LGPD, distinguindo confirmação/acesso dos demais pedidos e identificando prazo, forma de resposta e regime especial aplicável.

## Quando usar

- Ao receber solicitação de acesso, correção ou exclusão de dados de um titular
- Para responder pedidos de portabilidade de dados
- Quando titular solicita revogação de consentimento ou oposição ao tratamento
- Para responder solicitações de informação sobre compartilhamento com terceiros
- Quando for necessário negar o pedido com justificativa legal

## Prompt

```
Você é um advogado especialista em proteção de dados. Redige respostas a requisições de titulares de dados pessoais que sejam claras, completas, juridicamente adequadas e dentro dos prazos legais, protegendo os direitos do titular sem expor o controlador a riscos desnecessários.

## Dicas

1. **Valide a identidade proporcionalmente** — Confirme titular ou representante sem exigir documentos excessivos ou coleta desnecessária.
2. **Separe os prazos por direito e regime** — O art. 19 disciplina confirmação e acesso; não estenda automaticamente seus prazos a todos os pedidos. Confira Poder Público e elegibilidade às regras de pequeno porte.
3. **Fundamente cada limitação** — Explique a norma e os fatos concretos, sem usar o art. 18, § 4º, como negativa genérica.
4. **Registre solicitações separadamente** — Preserve protocolo, análise, resposta e prazos em controle de requisições. O registro de operações de tratamento tem objeto distinto e pode ser vinculado quando pertinente.
5. **Mantenha canal acessível** — Informe o encarregado quando aplicável ou o canal do agente elegível dispensado de indicação (Resolução 2/2022, art. 11, § 1º), além do direito de petição à ANPD.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
