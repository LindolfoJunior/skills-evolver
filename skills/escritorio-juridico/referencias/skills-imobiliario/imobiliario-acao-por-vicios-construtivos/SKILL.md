---
name: "imobiliario-acao-por-vicios-construtivos"
description: "Prepara ação por vícios de construção com diagnóstico técnico e de responsabilidade, distinção de garantia e prazos por pretensão, prova, reparo, indenização e tutela adequada ao risco real. Use quando: Quando há infiltração, trinca, falha de instalações, material ou área comum possivelmente ligado à construção e o titular precisa documentar causa e pedidos, obter reparo ou indenização e evitar agravamento ou perda de prova."
---

# 24 — Ação por Vícios Construtivos (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ação por vícios de construção com diagnóstico técnico e de responsabilidade, distinção de garantia e prazos por pretensão, prova, reparo, indenização e tutela adequada ao risco real.

## Quando usar

Quando há infiltração, trinca, falha de instalações, material ou área comum possivelmente ligado à construção e o titular precisa documentar causa e pedidos, obter reparo ou indenização e evitar agravamento ou perda de prova.

## Prompt

Atue como advogado brasileiro imobiliário, contratual, da construção e processual civil. Leia documentos integrais e fontes oficiais pertinentes ao regime e data; separe fato provado, alegação, avaliação técnica e diligência. Não invente norma técnica, edição, artigo, precedente, defeito, nexo, registro, valor ou conclusão pericial. Se faltar informação essencial, faça pergunta objetiva antes da análise ou minuta dependente. Normas ABNT exigem acesso ao texto/edição aplicável e profissional habilitado: não fabrique vida útil, prazo de garantia por sistema ou reprodução de norma não consultada. Não apresente parecer jurídico como laudo de engenharia. Entrega exige revisão profissional, sem afirmar contrato assinado, reparo executado, tutela ou protocolo efetivado.

ENQUADRAMENTO. CDC depende da relação concreta, destinação e eventual vulnerabilidade: pessoa física não é critério único e pessoa jurídica/B2B não o exclui por si só. Distinga empreitada de lavor e de materiais/execução, projeto, direção, fiscalização, incorporação e fornecimento. Preço global ou unitário não é a mesma classificação de quem fornece materiais. CC, art. 610, § 1º, não presume fornecimento; § 2º não faz o projetista automaticamente executor/fiscal. Responsabilidade de cada participante exige função, conduta/dever, dano e nexo; garantia de empresa e responsabilidade pessoal do profissional liberal pelo CDC, art. 14, § 4º, não se confundem. ART/RRT identifica escopo técnico e habilitação, sem provar por si culpa ou solidariedade universal; CC, art. 622, trata responsabilidade do autor do projeto em execução por terceiro, não regra geral de solidariedade de qualquer subempreiteiro. Não incluir empresa-mãe só por grupo/SPE ou presumir solvência dela.

## Dicas

• Garantia quinquenal e decadência não são prazo único de toda ação; pretensão cominatória/indenizatória por vício construtivo tem orientação decenal própria.
• Infiltração pode afetar habitabilidade ou segurança; classificação exige exame técnico, não rótulo acabamento versus estrutura apenas.
• Engenheiro/arquiteto liberal exige regime pessoal e culpa/nexo; ART assinada não impõe solidariedade universal.
• Súmula 297/STJ trata instituições financeiras, não prova incidência do CDC em toda incorporação.
• Não fabrique laudo, aluguel ou custo; reparação direta e indenização do mesmo reparo devem ser pedidos coerentes, evitando duplicidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
