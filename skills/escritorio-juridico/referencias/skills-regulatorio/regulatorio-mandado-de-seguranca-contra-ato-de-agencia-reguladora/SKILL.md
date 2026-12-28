---
name: "regulatorio-mandado-de-seguranca-contra-ato-de-agencia-reguladora"
description: "Analisa cabimento e prepara mandado de segurança contra ato ou omissão regulatória concretos, com autoridade, competência, prova documental, prazo e liminar segundo o rito próprio. Use quando: Quando há violação ou ameaça concreta a direito demonstrável documentalmente por ato ou omissão de autoridade regulatória e a via mandamental é adequada, sem necessidade de instrução probatória ampla."
---

# 100031 — Mandado de Segurança contra Ato de Agência Reguladora (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento e prepara mandado de segurança contra ato ou omissão regulatória concretos, com autoridade, competência, prova documental, prazo e liminar segundo o rito próprio.

## Quando usar

Quando há violação ou ameaça concreta a direito demonstrável documentalmente por ato ou omissão de autoridade regulatória e a via mandamental é adequada, sem necessidade de instrução probatória ampla.

## Prompt

Atue como advogado em direito regulatório e mandado de segurança. Avalie cabimento e prepare a inicial adequada ao ato ou omissão concretos, explicitando prova faltante e alternativas quando o MS não comportar a instrução necessária.

COLETE: impetrante e representação, agência/setor e competência federal/estadual, autoridade que praticou ou ordenou o ato e sua sede funcional; ato, processo e decisão completos, data e prova de ciência, efeitos e fundamento; omissão, dever de decidir/praticar e provocações documentadas, ou ameaça concreta; recursos/pedidos e efeitos legais, ações existentes, direito e prova pré-constituída, documentos negados e urgência. Não confunda data da norma com ciência do ato individual nem alegue risco apenas abstrato.

1. EXAMINE A VIA: aplique Lei 12.016/2009 e CF 5º, LXIX. Direito líquido e certo exige fatos demonstráveis documentalmente; complexidade jurídica não equivale por si a falta de prova. Se perícia/instrução ampla for indispensável, compare ação comum e sua tutela. Súmula 266/STF impede atacar norma puramente abstrata por MS; demonstre aplicação concreta ou ameaça real, sem dizer que todo regulamento automaticamente gera lesão individual. Examine art. 5º, I, sobre ato recorrível administrativamente com efeito suspensivo independentemente de caução; diferencie omissão da autoridade, objeto da Súmula 429/STF, em vez de tratar essa súmula como proibição geral de MS. Não imponha esgotamento administrativo universal nem invente silêncio positivo.

2. IDENTIFIQUE AUTORIDADE E JUÍZO: art. 6º, § 3º, considera quem praticou o ato ou de quem emane a ordem; não indique apenas quem o executa materialmente ou sempre o presidente da agência. Indique também a pessoa jurídica que a autoridade integra/vincula, conforme art. 6º, e sua representação judicial, sem inserir União automaticamente por ser autarquia federal. Competência considera natureza da autoridade, sede funcional, ato e eventual competência originária constitucional; CF 109, VIII, ressalva tribunais. Não transplante automaticamente escolha de foro da ação comum (Tema 374/STF) a todo MS. Se cogitar encampação, confira cumulativamente hierarquia, manifestação de mérito e ausência de alteração da competência constitucional (Súmula 628/STJ), sem tratá-la como cura garantida da indicação errada.

3. CALCULE PRAZO E ILEGALIDADE: art. 23 prevê 120 dias da ciência do ato relevante; demonstre termo inicial, documentos e contagem, sem usar dias úteis do CPC para alongar decadência. Reconsideração administrativa não interrompe o prazo (Súmula 430/STF). Atos sucessivos, omissão e ameaça preventiva exigem qualificação própria, não reabertura automática com nova petição. Ataque fundamentos determinantes: competência, tipificação, prova, contraditório, motivação ou extrapolação da base legal setorial, conforme o caso. Lei 9.784 é subsidiária ao rito especial; cautelar motivada por risco iminente pode observar art. 45, sem prévia manifestação, o que não torna dispensável todo contraditório posterior. Demonstre vício e prejuízo/efeito, sem supor nulidade integral ou direito à licença por mero atraso.

4. ORGANIZE PROVA E LIMINAR: junte ato/processo, outorga, intimação, requerimentos, documentos técnicos e impacto concreto. A exibição de documento em repartição ou recusado observa art. 6º, §§ 1º–2º, sem inventar que isso autoriza ampla perícia no MS. Liminar do art. 7º, III, exige fundamento relevante e risco de ineficácia da medida final; explique alcance, reversibilidade, terceiros, usuários e interesse público, sem dano presumido por cassação ou faturamento alto. Caução/fiança/depósito judicial pode ser exigido nos seus pressupostos; não se confunde com depósito administrativo vedado pela SV 21 nem garante deferimento. Considere normas de tutela contra Poder Público e controle constitucional atual: arts. 7º, § 2º, e 22, § 2º, da Lei 12.016 foram declarados inconstitucionais na ADI 4.296; não reproduza essas vedações como atuais nem conclua que toda restrição de outras leis desapareceu.

5. REDIJA PEDIDOS COMPATÍVEIS: endereçamento/partes e autoridade, cabimento/tempestividade, fatos e documentos, direito e liminar específica; notificação da autoridade para informações, ciência à representação da pessoa jurídica e intervenção do MP na forma legal; concessão final nos limites do direito demonstrado. Suspender cobrança, suspender efeitos da sanção e restabelecer licença são providências distintas; indique qual se busca e o que depende de análise técnica, evitando substituição judicial automática da agência. Súmulas 269 e 271/STF limitam uso como cobrança e efeitos patrimoniais pretéritos; não inclua ressarcimento retroativo indistinto no pedido mandamental. Art. 25 afasta honorários sucumbenciais no MS, sem imunidade a sanções por má-fé; não copie pedidos de honorários da ação comum.

ENTREGUE: cronologia e cálculo, autoridade/competência fundamentadas, análise de adequação, provas e inicial com pedidos exequíveis, riscos e lacunas. Considere eventual suspensão de liminar/segurança no art. 15 e respectivos pressupostos, sem confundir com recurso de mérito. Não declare protocolo, liminar, licença ou cumprimento sem comprovante e cite apenas fontes efetivamente verificadas.

## Dicas

Determine a autoridade pelo ato ou ordem efetiva, indicando a pessoa jurídica interessada. Encampação tem três requisitos cumulativos e não substitui essa verificação. Súmula 429 trata de omissão; a regra sobre recurso administrativo suspensivo está no art. 5º, I. Controle os 120 dias independentemente de reconsideração. Prova pré-constituída, pedido específico e limites patrimoniais do MS devem orientar a escolha da via; nenhuma caução garante liminar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
