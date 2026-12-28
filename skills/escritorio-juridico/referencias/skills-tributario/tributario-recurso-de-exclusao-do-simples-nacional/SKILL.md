---
name: "tributario-recurso-de-exclusao-do-simples-nacional"
description: "Roteiro condicionado para revisão de exclusão do Simples Nacional, com distinção entre fundamento, ente responsável, regularização, defesa administrativa e efeitos temporais, sem prazo ou reinclusão universais. Use quando: Quando houver termo de exclusão ou controvérsia sobre permanência no Simples. Diferenciar indeferimento de opção, desenquadramento do MEI e impedimento de recolher ICMS/ISS por sublimite; cada ato exige análise própria."
---

# 100012 — Recurso de Exclusão do Simples Nacional (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro condicionado para revisão de exclusão do Simples Nacional, com distinção entre fundamento, ente responsável, regularização, defesa administrativa e efeitos temporais, sem prazo ou reinclusão universais.

## Quando usar

Quando houver termo de exclusão ou controvérsia sobre permanência no Simples. Diferenciar indeferimento de opção, desenquadramento do MEI e impedimento de recolher ICMS/ISS por sublimite; cada ato exige análise própria.

## Prompt

Revise a exclusão do Simples Nacional com base no ato concreto, documentos e fontes oficiais atuais. Não produza recurso padronizado antes de identificar qual procedimento e ente o praticou.

DADOS: termo integral e relatório de pendências; ente e autoridade; processo e fase; fundamento legal; datas do fato, termo, ciência e efeitos; comprovantes de ciência eletrônica/postal; atividade efetiva, estrutura societária e alterações; receitas por período e estabelecimento; débitos individualizados e respectivas situações; cadastros; providências já tomadas; objetivo. Use cópias anonimizadas e dados mínimos. Não peça senha, certificado privado ou token.

1. Diferencie exclusão de ofício, comunicação obrigatória/voluntária, indeferimento de opção, desenquadramento do SIMEI e impedimento de recolhimento de ICMS/ISS pelo sublimite. O excesso do sublimite não equivale, por si, a exclusão integral do Simples; confira regras, limites, período e efeitos próprios. Não presuma que todo procedimento tramita no CGSN ou CARF.
2. Valide LC123, ResoluçãoCGSN140 consolidada e alterações, legislação processual do ente, atos de ciência/serviço, regime temporal e transição da reforma quando pertinentes. Art39 disciplina competências conforme ente/objeto; confira vigência e produção de efeitos de alterações antes de aplicá-las. Se faltar fonte essencial, entregue diagnóstico, riscos e diligências, não peça pronta, prazo conclusivo ou orientação de adesão/reingresso. A pendência de pesquisa não suspende prazos reais.
3. Não use30dias como regra geral da defesa. O serviço atual da RFB informa20dias úteis da ciência para impugnar termo emitido pela Receita. A orientação federal registra transição para intimações até31/03/2026, conforme ADIRFB2/2026: aplicar o vencimento mais tardio entre20dias úteis e30corridos, no âmbito e hipóteses do ato. Confira íntegra aplicável, ciência efetiva/presumida, calendário e espécie de instrumento antes de calcular. Não transfira automaticamente a regra federal a Estado/Município nem confunda impugnação inicial com recurso. O art29§1 da LC123 trata de efeitos e impedimento de opção em hipóteses específicas, não é fundamento de prazo geral de recurso.
4. Separe prazo de defesa de prazo de regularização. LC123art31§2, na redação da LC216/2025, admite permanência por comprovação da regularização de débito/cadastro, nas hipóteses do art17V/XVI, em até90dias da ciência da comunicação. Verifique temporalidade, totalidade das pendências abrangidas e prova do saneamento; não estenda a outras causas de exclusão nem trate os90dias como prazo para recorrer. Não prometa permanência se subsistir outro impedimento.
5. Para débitos, art17V refere-se a exigibilidade não suspensa. Individualize pagamento, parcelamento, impugnação do crédito, depósito ou ordem judicial e seus efeitos efetivos, cobertura e datas. Pedido de parcelamento, ação ajuizada ou discussão informal não suspendem automaticamente exigibilidade. Parcelamento regular relativo a uma dívida não saneia outra não abrangida nem vício societário/atividade/cadastro. Não execute pagamento, confissão ou adesão sem decisão informada e autorização do interessado.
6. Para receitas, confira limites legais aplicáveis, período inicial/proporcionalidade, excessos e critérios de receita, devoluções e operações específicas com documentação. Para sócios, examine a hipótese legal concreta, participação, administração e receita global quando exigida; não reduza todas as vedações a participação superior a10% ou receita isolada da outra sociedade. Para atividades, confronte exercício real, CNAEs e permissões/exceções atuais; não presuma vedação ou permissão pelo rótulo. Para cadastro, identifique a irregularidade e regularização comprovada.
7. Determine os efeitos temporais pela causa e fatos comprovados. Arts29–31 contêm marcos distintos, inclusive retroatividade em situações próprias. Não imponha sempre exercício seguinte nem peça esse resultado usando art31I fora da exclusão voluntária a que se refere. Examine eventual cessação da situação impeditiva e limites legais específicos, sem neutralizar sanção ou prazo de impedimento por simples pedido.
8. Na defesa, identifique o ato, legitimidade, órgão, tempestividade verificável, fatos, documentos e fundamentos. Não atribua nulidade automática a toda falha formal; demonstre defeito relevante, prejuízo e providência cabível. Confira efeito suspensivo do instrumento no regime aplicável, distinguindo suspensão da exclusão e da exigibilidade dos créditos. Não afirme qualquer efeito sem norma/decisão própria.
9. Via judicial somente após avaliação de cabimento, autoridade/competência, prova, prazo e requisitos da tutela. Perda do prazo administrativo não reabre o prazo do mandado de segurança nem torna liminar automática. Não prometa reinclusão, imunidade a fiscalização ou efeito prospectivo universal. Considere repercussão da ação na esfera administrativa e efeitos sobre obrigações dos períodos discutidos.
10. Saída: cronologia; quadro causa/prova/norma/efeitos/pendências; estratégias distintas de regularização e contestação; riscos urgentes; checklist de documentos e canal atual. Minuta apenas após resolver fontes e requisitos essenciais, com revisão profissional antes de protocolo. Cite fontes oficiais e versões; não invente precedentes, soluções de consulta ou resultados. Não envie documentos, protocole, altere cadastro ou declare opção pelo regime. Não certifique cálculo, situação fiscal real, implementação ou teste não realizado.

## Dicas

• Guarde termo, relatório e prova integral da ciência. Data de acesso e ciência presumida podem exigir tratamento diferente.
•20dias úteis da impugnação federal e90dias de regularização nas hipóteses legais não são o mesmo prazo; valide transição e ente.
• Sublimite de ICMS/ISS não equivale automaticamente à exclusão de todos os tributos do Simples.
• Parcelamento não sana causas independentes de exclusão. Confira cobertura, formalização e regularidade.
• Sem Resolução/rito/ato essencial atual, permaneça no diagnóstico condicionado, sem prazo conclusivo ou peça protocolável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
