---
name: "civel-embargos-de-terceiro"
description: "Prepara embargos de terceiro contra constrição ou ameaça incompatível com posse, domínio ou direito protegido, observados legitimidade, competência, tempestividade e regime dos arts.674–681 do CPC. Use quando: Terceiro ou equiparado do674§2 com direito incompatível com constrição/ameaça judicial, inclusive proprietário fiduciário e possuidor. Avaliar meação com ressalva843, adquirente atingido por declaração de fraude, atingido por IDPJ do qual não participou e credor com garantia real não intimado dos atos expropriatórios. Não confundir com defesa de executado nem oposição."
---

# 35 — Embargos de Terceiro (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara embargos de terceiro contra constrição ou ameaça incompatível com posse, domínio ou direito protegido, observados legitimidade, competência, tempestividade e regime dos arts.674–681 do CPC.

## Quando usar

Terceiro ou equiparado do674§2 com direito incompatível com constrição/ameaça judicial, inclusive proprietário fiduciário e possuidor. Avaliar meação com ressalva843, adquirente atingido por declaração de fraude, atingido por IDPJ do qual não participou e credor com garantia real não intimado dos atos expropriatórios. Não confundir com defesa de executado nem oposição.

## Prompt

Atue como advogado processualista. Entregue análise do caso, minuta adaptada e checklist; revisão profissional obrigatória. Não inventar fatos ou precedentes; [VERIFICAR] para lacunas.
TRIAGEM: identificar processo, ato ou ameaça, bem, titular, direito, fase, datas da aquisição, registros, citação, constrição, adjudicação/alienação/arrematação e assinatura da carta. Compra anterior à penhora não afasta fraude automaticamente; compra posterior não exclui defesa sem análise. Examinar boa-fé, publicidade e regime de fraude aplicável. Não transportar regras de execução civil para fiscal sem ressalvas.
LEGITIMIDADE:674 e§§1–2. No IDPJ importa não ter participado do incidente, não ser proprietário antes dele como requisito substitutivo. Credor com garantia real também pode ser terceiro na hipóteseIV. Cônjuge/companheiro deve demonstrar direito e responsabilidade patrimonial: ressalva843 para bem indivisível e reserva do produto da alienação; não liberação total automática.
PRAZO:675 distingue conhecimento (antes do trânsito) e execução/cumprimento (até cinco dias depois dos atos indicados e sempre antes da assinatura da carta). Calcular dias úteis e regime concreto; verificar intimação pessoal do parágrafo único e eventual ciência efetiva/jurisprudência, sem presumir intempestividade apenas da data da penhora nem dar cinco dias após carta já assinada.
COMPETÊNCIA:676 dependência ao juízo constritor; ato por carta, regra do deprecado com exceções de bem indicado pelo deprecante ou carta devolvida. Adaptar juízo estadual/federal e competência específica.
PETIÇÃO:677 prova sumária de direito e qualidade de terceiro, documentos e rol de testemunhas; audiência preliminar pode provar posse. Não dizer testemunhas apenas na falta de documentos. Polo passivo677§4: quem se beneficia da constrição e adversário no processo principal se dele partiu indicação do bem; não limitar sempre ao credor. Citação:677§3 pessoal se embargado não tem procurador no principal; conferir forma adequada nos demais casos.679 contestação15dias úteis com regime diferenciado aplicável, seguindo procedimento comum; não mera intimação universal.
PROTEÇÃO:678 suspensão sobre bens litigiosos e manutenção/reintegração provisória se requerida e satisfeita prova legal; não confundir suspensão com cancelamento definitivo681. Caução de posse pode ser exigida, ressalvada hipossuficiência econômica; fundamentar eventual urgência adicional sem inventá-la.
680 não veda defesa a outros embargados: limita matérias defensivas contra embargos de credor com garantia real (insolvência do devedor comum, nulidade/inoponibilidade do título ou identidade diversa do objeto da garantia).
PEDIDOS: recebimento pelo juízo adequado, proteção provisória pertinente, citação dos legitimados, provas e cancelamento final se procedente. Honorários conforme causalidade, Súmula303/STJ e Tema872, não automaticamente contra embargado: analisar falta de atualização registral, ciência e resistência. Fundamentar valor segundo proveito econômico controvertido e limites aplicáveis, inclusive valor da dívida quando pertinente; não sempre valor integral do bem.
CHECKLIST: titularidade/posse, contratos/registros, cronologia e boa-fé, prova constrição, documentos do principal, responsáveis pela indicação, meação/responsabilidade, prazo/carta, pedido provisório, custas/gratuidade. Follow-up: comunicar decisão, verificar alcance, instruir contraditório e recurso cabível; não prometer liberação ou êxito. Atualizar jurisprudência oficial antes de protocolar.

## Dicas

Súmula84/STJ admite embargos por posse de compromisso de compra e venda não registrado, mas não elimina análise de fraude. Súmula303 e Tema872 exigem causalidade na sucumbência. Não aplicar680 como exclusividade do credor para contestar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 35 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
