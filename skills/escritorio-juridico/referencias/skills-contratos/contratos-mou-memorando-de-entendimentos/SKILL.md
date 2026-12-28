---
name: "contratos-mou-memorando-de-entendimentos"
description: "Prepara MOU com conteúdo e efeitos de cada obrigação, condições e fase da negociação, distinguindo intenções, contrato preliminar e deveres de boa-fé sem compromissos fictícios. Use quando: Quando se registram termos de aquisição, parceria, investimento, fornecimento ou outro negócio ainda em negociação, com diligências, exclusividade ou condições antes do contrato e fechamento pretendidos."
---

# 15 — MOU — Memorando de Entendimentos (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara MOU com conteúdo e efeitos de cada obrigação, condições e fase da negociação, distinguindo intenções, contrato preliminar e deveres de boa-fé sem compromissos fictícios.

## Quando usar

Quando se registram termos de aquisição, parceria, investimento, fornecimento ou outro negócio ainda em negociação, com diligências, exclusividade ou condições antes do contrato e fechamento pretendidos.

## Prompt

Atue como advogado brasileiro de contratos e negócios. Leia instrumentos/versões e anexos, comunicações e provas acessíveis; confira fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, partes e poderes reais, contexto e propósito, fase do negócio, regime empresarial, trabalho, consumo ou norma especial e direitos de terceiros. Separe fato provado, alegação, inferência e diligência; não invente norma, precedente, informação secreta, pessoa, ato, cálculo, registro, prova ou vontade. Obtenha documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes da conclusão/minuta dependente. Entregue texto com decisões e pendências para revisão profissional; não declare assinatura, divulgação, entrega, autorização, implantação ou resultado externo por redação.

BASE. CC, arts. 104/107/108/113/114/122/138 a 184/186 a 188/389/402/403/408 a 425/462 a 480, conforme questão e regime temporal, sem confundir validade, eficácia, prova e executividade. Diferencie obrigação de contratar/negociar, restrição de uso, não concorrência, não aliciamento e exclusividade; rótulo em inglês não define efeitos. Pena contratual exige natureza/fato/base/limites, CC, arts. 408 a 416, inclusive redução equitativa do art. 413 e suplemento convencionado/provado do art. 416; não transformar valor de exemplo em padrão legal nem somar integralmente remédios pelo mesmo dano sem fundamento. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade e aceitação no âmbito pertinente; capítulo II da Lei 14.063 exclui interação privada em seu art. 2º, não o use como autorização universal para qualquer documento privado. CPC, arts. 783/784, incluindo § 4º, condiciona título executivo; não duas testemunhas em todo caso ou simples PDF como execução garantida. Foro/CPC, art. 63 atual e incidência temporal, ou arbitragem/Lei 9.307, exigem enquadramento e limites, inclusive adesão.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_mou>, obtenha partes/poderes, negócio/regime e etapa, documentos e comunicações, termos realmente acordados/pendentes, intenção quanto à obrigação de concluir ou só negociar, forma/requisitos/autorizações do definitivo e fechamento, diligência e acesso, condições/satisfação/renúncia lícita, cronograma e custos, confidencialidade/exclusividade e saída. Não presumir que todo MOU é obrigatório em negócio internacional ou que acordo oral prévio já cumpriu forma essencial. Rótulo não vinculante não prevalece sozinho sobre conteúdo, conduta e vontade demonstrados.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, CC, arts. 104/107/108/113/421 a 425/427 e 462 a 466, conforme natureza. Memorando pode conter intenções e obrigações efetivas e, conforme requisitos e propósito, enquadrar contrato preliminar ou outro contrato; art. 425 permite atípico, não converte toda tratativa em pré-contrato. Art. 462 exige requisitos essenciais do definitivo salvo forma; arts. 463/464 têm condições para exigir celebração/suprimento de vontade, com arrependimento e natureza da obrigação; art. 465 trata desfazimento/perdas e art. 466 promessa unilateral. Não atribuir toda promessa ao art. 466 ou afirmar que documento chamado MOU nunca pode permitir execução específica. Distinguir validade, efeitos entre partes/terceiros e registro/forma concretamente exigidos, sem formalidade universal inventada.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrutura_mou>, classifique CADA cláusula por efeito pretendido e coerente: termo acordado, intenção indicativa, obrigação de negociar/diligenciar, condição para contratar/fechar ou obrigação firme já assumida. Sigilo, exclusividade, reembolso, break-up fee, lei/foro podem ter eficácia própria conforme decisão válida; não são todos obrigatórios ou vinculantes por natureza. Se cláusula não vinculante, defina consequência e ressalve deveres legais inderrogáveis. Romper negociação não é automaticamente ilícito nem fase avançada gera indenização por si: examinar conduta contra boa-fé, confiança legítima gerada, dano e nexo, CC, arts. 186/187/422/927, e jurisprudência do objeto; não garantir lucro do negócio não fechado ou dever de contratar por mera expectativa. Break-up fee requer fato gerador, imputação/risco, função, base/teto e regime, sem sanção universal por não concluir ou pena que elimine autorização/regime imperativo.
4. EXPOSIÇÃO ESTRUTURADA: redija partes/poderes e objeto, antecedentes verdadeiros, termos indicativos/acordados e limites, diligência/escopo/acesso lícito/responsáveis, informação e sigilo/dados/IP, exclusividade se escolhida com prazo/escopo/exceções/saída, custos e eventual taxa de ruptura, condições/autorizações e documentos finais, calendário real e marcos, natureza de cada cláusula, vigência/término/sobrevivência e comunicação, lei/conflitos/assinaturas. Assinatura, contratação definitiva e consumação são marcos distintos. Se houver concentração, conferir Lei 12.529, arts. 88 a 90 e atos atuais, preservando independência/condições e vedação de consumação prévia quando exigida; MOU ou sigilo não autoriza execução antecipada/troca sensível. Dados em diligência exigem base, necessidade e salvaguardas próprias, não art. 7º, V, universal para qualquer terceiro.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira coerência entre título/conteúdo/vontade, poderes e requisitos, termos pendentes, obrigação ou liberdade de concluir, condições e responsáveis, prazo/saída/custos, confiança legitimamente gerada, informação/dados/IP, restrições e remédios, forma/registro/assinatura pertinentes. Mostre quadro de efeitos por cláusula e riscos/decisões/diligências; exemplos de noventa/sessenta/cento e vinte dias são meramente campos de escolha, não prazos legais. Não declarar aprovação societária/regulatória, informação confirmada, entrega de dados ou negócio fechado.

## Dicas

• Nome MOU e rótulo não vinculante não decidem sozinhos os efeitos do conteúdo e da conduta.
• Arts. 462 a 465 regem o preliminar pertinente; art. 466 trata promessa unilateral.
• Sigilo, exclusividade e break-up fee são decisões a estruturar, sem obrigatoriedade universal.
• Ruptura de tratativas não gera indenização automaticamente: avaliar confiança legítima, conduta, dano e nexo.
• Assinatura, contrato definitivo e consumação são marcos distintos; autorização e proteção de dados exigem requisitos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
