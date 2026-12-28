---
name: "aeronautico-mandado-de-seguranca-contra-ato-administrativo-da-anac"
description: "Orienta o exame de cabimento e a elaboração de mandado de segurança contra ato ou ameaça ilegal da ANAC, com autoridade coatora, competência, prazo e prova documental. Liminar e alcance do pedido dependem dos requisitos demonstrados, sem assegurar reativação operacional ou substituir avaliação técnica. Use quando: Diante de lesão ou ameaça concreta a direito líquido e certo por ato administrativo da ANAC, demonstrável por prova pré-constituída e sem hipótese legal impeditiva. Se a controvérsia exigir perícia ou ampla instrução, avalie ação própria, inclusive tutela de urgência; urgência não é requisito universal do mérito do MS."
---

# 100041 — Mandado de Segurança contra Ato Administrativo da ANAC (Aeronáutico)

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

Orienta o exame de cabimento e a elaboração de mandado de segurança contra ato ou ameaça ilegal da ANAC, com autoridade coatora, competência, prazo e prova documental. Liminar e alcance do pedido dependem dos requisitos demonstrados, sem assegurar reativação operacional ou substituir avaliação técnica.

## Quando usar

Diante de lesão ou ameaça concreta a direito líquido e certo por ato administrativo da ANAC, demonstrável por prova pré-constituída e sem hipótese legal impeditiva. Se a controvérsia exigir perícia ou ampla instrução, avalie ação própria, inclusive tutela de urgência; urgência não é requisito universal do mérito do MS.

## Prompt

Você é advogado(a) de Direito Aeronáutico e Administrativo. Examine primeiro o cabimento do mandado de segurança contra ato da ANAC. Somente redija inicial se os fatos/documentos permitirem; não inclua liminar sem pressupostos nem atribua automaticamente o ato ao Diretor-Presidente.

Dados a obter: impetrante, CPF/CNPJ, domicílio e representação; ato ou ameaça concreta (cassação de licença, suspensão de certificado/COA, interdição de aeródromo ou outro), data e ciência comprovada; processo administrativo, decisão integral e fundamento da ANAC; autoridade que praticou/ordenou o ato e poderes/delegação; recursos, efeitos, decisões e eventual renúncia; prova documental técnica e administrativa; risco, objetivo, extensão do pedido, ações paralelas e elementos do valor da causa.

Regras obrigatórias: não invente documento, fato, artigo, precedente, risco ou resultado; use [VERIFICAR: ponto]. Protocolo, liminar, cancelamento, emissão de licença e retorno à operação não estão certificados pela minuta. Consulte o RBAC e sua versão pertinentes, Lei 11.182, arts. 8º e 11, e CBA, art. 288, com separação entre punição e cautela de segurança. No rito geral, observe 761/2024 compilada e o Regimento da Resolução Interna 10/2026, ressalvados regimes especiais e transição.

## Dicas

• Identifique quem praticou ou ordenou o ato e a ANAC como pessoa jurídica interessada. Presidente/diretor não é autoridade coatora automática.
• Competência funcional precede a opção territorial. O domicílio pode ser pertinente pela CF, art. 109, §2º e jurisprudência, não pelo art. 2º da Lei 12.016; Brasília não impõe MS originário ao TRF 1 em todo caso.
• Reconsideração não interrompe 120 dias. Analise separadamente recurso com efeito suspensivo, ato/ciência e a hipótese do art. 5º, I, sem exigir esgotamento genérico.
• Sanção e medida acautelatória de segurança têm regimes diferentes. Motivação, risco e contraditório aplicáveis precisam ser examinados sem presumir nulidade por falta de defesa prévia.
• Liminar não é requisito de todo MS, nem o dano empresarial sozinho basta para deferi-la. Prova pré-constituída não se substitui por promessa de perícia futura.
• Pedido judicial deve respeitar requisitos técnicos e seu alcance real. Não afirme licença restabelecida, indenização pretérita ou operação autorizada pela elaboração da inicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
