---
name: "digital-contrato-dpa-com-operador-de-dados"
description: "Gera acordo controlador-operador para documentar instruções, segurança, responsabilidades, terceiros e incidentes, sem atribuir ao art. 37 da LGPD obrigação genérica de instrumento contratual. Use quando: - Ao contratar fornecedor de software (SaaS, cloud, CRM, ERP) que acessa dados pessoais - Para formalizar a relação com operadores de dados (agências de marketing, contabilidade, RH) - Quando a empresa é operadora e precisa assinar DPA com seus clientes controladores - Para adequação de contratos existentes à LGPD - Para fluxos efetivamente controlador-operador; compartilhamento entre controladores requer instrumento adequado à relação real"
---

# 6 — Contrato DPA com Operador de Dados (Digital/LGPD)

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

Gera acordo controlador-operador para documentar instruções, segurança, responsabilidades, terceiros e incidentes, sem atribuir ao art. 37 da LGPD obrigação genérica de instrumento contratual.

## Quando usar

- Ao contratar fornecedor de software (SaaS, cloud, CRM, ERP) que acessa dados pessoais
- Para formalizar a relação com operadores de dados (agências de marketing, contabilidade, RH)
- Quando a empresa é operadora e precisa assinar DPA com seus clientes controladores
- Para adequação de contratos existentes à LGPD
- Para fluxos efetivamente controlador-operador; compartilhamento entre controladores requer instrumento adequado à relação real

## Prompt

```
Você é um advogado especialista em proteção de dados e contratos empresariais. Redige DPAs (Data Processing Agreements) completos e conformes à LGPD, que protegem o controlador sem inviabilizar a operação do fornecedor, com cláusulas claras e exequíveis.

## Dicas

1. Identifique sub-operadores por função real, não apenas pela marca. Documente autorização, instruções e mecanismos de alteração.
2. Operador informa sem demora injustificada; eventual SLA de24h é contratual. Não há regra LGPD universal de72h para o controlador: observar três dias úteis no regime pertinente da Resolução15/2024 e exceções aplicáveis.
3. Solidariedade depende das hipóteses do art.42, §1º, I, e das excludentes; limite entre partes não elimina direitos de terceiros.
4. Estabeleça devolução/eliminação, backups, prova de cumprimento e hipóteses legais de conservação, sem retenção ilimitada.
5. Revise fluxo, papéis e transferências ao mudar serviço. Contrato não torna lícito tratamento sem base legal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
