---
name: "contratos-clausula-penal-elaboracao-e-revisao"
description: "Redige ou revisa pena contratual com fato gerador, natureza, base e limites próprios, controle equitativo e cumulações permitidas, preservando P.A.C.E.F e parâmetros realmente decididos pelas partes. Use quando: Quando se negocia multa por atraso ou descumprimento, se revisa penalidade excessiva ou se precisa distinguir pena compensatória, moratória, indenização suplementar e medidas de cumprimento."
---

# 21 — Cláusula Penal — Elaboração e Revisão (Contratos)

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

Redige ou revisa pena contratual com fato gerador, natureza, base e limites próprios, controle equitativo e cumulações permitidas, preservando P.A.C.E.F e parâmetros realmente decididos pelas partes.

## Quando usar

Quando se negocia multa por atraso ou descumprimento, se revisa penalidade excessiva ou se precisa distinguir pena compensatória, moratória, indenização suplementar e medidas de cumprimento.

## Prompt

Atue como advogado brasileiro de contratos e responsabilidade. Leia instrumentos/versões e anexos, documentos de execução, comunicações e autos, e fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, vontade/poderes e partes afetadas, natureza e regime, consumo/adesão/trabalho e norma especial. Separe fato provado, alegação, inferência e diligência; não invente artigo, precedente, assinatura, valor, evento, cálculo ou consentimento. Obtenha documentos acessíveis antes de pedir cópia já disponível. Falta essencial exige pergunta objetiva antes de minuta/conclusão dependente. Revisão profissional é necessária, e redação não comprova assinatura, envio, protocolo, registro, implementação ou resultado externo.

BASE. CC, arts. 104/107/108/112/113/138 a 184/187/421 a 425, conforme questão: validade, anulabilidade, eficácia, prova e força executiva são planos distintos. Rótulo empresarial não afasta lei imperativa, e presunção de paridade é afastável por elementos concretos e ressalva leis especiais. Dever de reparar depende de conduta/regime, dano e nexo, culpa quando exigida, e excludentes; CC, arts. 389/393/396/399/402/403/927, não torna toda perda material responsabilidade automática de quem assinou um termo. Não converter preferência comercial, preço de exemplo ou simples assimetria em nulidade sem fundamento/prova. Pacto entre partes não dispõe irrestritamente de direitos de terceiros, titulares de dados, poder sancionador ou dever legal inderrogável.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_clausula_penal>, obtenha contrato/regime e posição do cliente, obrigação concreta e valor/base, prazo/condições, importância/utilidade, fato gerador e imputação, pena atual/pretendida e negociação, execução parcial, outras penalidades/arras/indenizações e eventual cláusula limitativa. Distinguir pena moratória, por inexecução ou segurança de cláusula especial, astreinte judicial, arras e multa administrativa; não trocar seus regimes pelo mesmo nome multa. Confidencialidade/não concorrência exigem validade/escopo da obrigação antes da pena.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, CC, arts. 408 a 416: art. 408 exige descumprimento culposo ou mora conforme regime, não todo evento material sem imputação; art. 409 distingue hipótese; art. 410 torna pena de inexecução total alternativa em benefício do credor ao cumprimento; art. 411 permite pena moratória com desempenho. Não inserir ressalva genérica que permita pena compensatória e integral cumprimento como se o art. 410 não tivesse limite. Art. 412 compara pena à obrigação principal correspondente, não autoriza cem por cento do contrato inteiro em qualquer infração; art. 413 determina redução equitativa nas hipóteses legais, considerando natureza/finalidade, sem proporcionalidade matemática obrigatória ao percentual executado. Art. 416 dispensa alegar prejuízo para pena, mas suplemento exige convenção e prova do excedente. Não atribuir essa dispensa ao art. 408 nem substituir prova do fato gerador.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrutura_clausula>, defina hipóteses separadas, sujeitos e obrigação, valor/base/periodicidade e teto, termo e contagem, aviso/cura quando devidos, exclusões e risco assumido, penalidade versus cumprimento/resolução e reparação, parâmetros de redução e interação com demais cláusulas. Não fixar percentual comercial como padrão legal ou tornar juros moratórios legais um por cento mensal; CC, arts. 389/406, Lei 14.905 e Tema 1368 exigem regime temporal, pacto e índices sem duplicação. Lei especial pode prever multa/proporção própria, inclusive CDC, art. 52 e locação/incorporação; verificar antes da minuta dependente. Não supor que simples cobrança da pena resolve automaticamente o vínculo.
4. EXPOSIÇÃO ESTRUTURADA: redija cláusula adaptada ao contrato, com subcláusulas por fato gerador e base/memória possível, limite e contagem, hipótese de mora e cumprimento, resolução quando realmente cabível, suplemento expressamente escolhido e prova necessária, exclusões e relação com teto de responsabilidade. Não multiplicar multa por ocorrência indefinida sem critério que evite bis in idem ou pena ilimitada. Escolha sobre negociação não é autorização de afastar controle imperativo. Art. 413 tem natureza cogente: não redigir renúncia universal à redução nem tratar Súmula 381 de abusividade bancária como vedação absoluta de todo controle da pena. EDcl no REsp 1.956.370/SP de 27/04/2026 reconheceu exame equitativo em cumprimento de sentença no caso, sem transformar astreintes e pena contratual no mesmo instituto.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira obrigação válida/fato gerador e imputação, natureza, base/valor/teto e eventual lei especial, contagem e cura, redução equitativa e coerência, cumulação e suplemento, cláusulas de saída/risco e dados efetivos. Apresente texto, memória/critério e alternativas com pendências; não inventar percentual, juros ou valor residual. Prova de dano pode ser dispensada para pena, mas não para todo suplemento ou todo requisito, e cláusula escrita não prova inadimplemento.

## Dicas

• Art. 416 dispensa alegar prejuízo para pena; fato gerador e imputação continuam relevantes.
• Redução do art. 413 é equitativa, não necessariamente uma regra de três do cumprimento.
• Teto do art. 412 não torna cem por cento do contrato adequado para qualquer infração.
• Multa, astreinte, arras e reparação têm regimes e cumulações distintos.
• Não vincule resolução automática à cobrança da multa nem um por cento mensal legal a toda mora.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
