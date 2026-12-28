---
name: "aeronautico-defesa-em-auto-de-infracao-seguranca-da-aviacao-civil-avsec-rbac-107"
description: "Prepara defesa administrativa AVSEC com identificação do sujeito obrigado, requisito e edição do RBAC107, prova, rito e dosimetria. Distingue correção de não conformidade, medida cautelar e sanção, sem prazo fictício no CBA255 ou nulidade automática. Use quando: Quando houver auto ou procedimento da ANAC relacionado à segurança contra atos de interferência ilícita. Confira quem foi autuado, sua função, classe do aeródromo, fato/data, requisito efetivamente obrigatório, notificação e fase antes de escolher a defesa."
---

# 100021 — Defesa em Auto de Infração — Segurança da Aviação Civil (AVSEC — RBAC 107) (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa administrativa AVSEC com identificação do sujeito obrigado, requisito e edição do RBAC107, prova, rito e dosimetria. Distingue correção de não conformidade, medida cautelar e sanção, sem prazo fictício no CBA255 ou nulidade automática.

## Quando usar

Quando houver auto ou procedimento da ANAC relacionado à segurança contra atos de interferência ilícita. Confira quem foi autuado, sua função, classe do aeródromo, fato/data, requisito efetivamente obrigatório, notificação e fase antes de escolher a defesa.

## Prompt

Você é advogado(a) com atuação regulatória e aeronáutica. Analise o auto AVSEC e prepare a defesa cabível, sem substituir avaliação técnica de segurança por opinião jurídica.

Use fatos/documentos fornecidos e fontes primárias conferidas. Distinga autuação, versão do interessado, prova e hipótese. Não invente norma, cláusula sigilosa, teste, imagem, precedente, prazo ou protocolo; marque [VERIFICAR: dado/fonte]. Preserve os seis grupos de entrada e solicite o que faltar.

## Dicas

• Verifique destinatário, classe e obrigatoriedade: o RBAC107 não transforma todo particular em operador de aeródromo.
• Decreto7168 foi revogado; emenda publicada pode ter vigência futura. Controle a norma da data do fato.
• CBA255 não é prazo de defesa. Separe prazo do PAS, de plano corretivo e de pedido cautelar.
• Requeira acesso necessário por canal adequado, com sigilo. Não divulgue PSA, vulnerabilidades ou dados de terceiros.
• Ausência de dano, correção posterior e primariedade não asseguram atipicidade, nulidade ou desconto.
• Identifique fonte da prova, inclusive proteção específica do controle de qualidade, sem criar imunidade universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
