---
name: "civel-acao-de-exibicao-de-documento-ou-coisa"
description: "Exibição de documento/coisa: incidente, ação autônoma pelo procedimento comum ou produção antecipada conforme finalidade. Distingue regimes da parte e do terceiro, escusas, contraditório e medidas coercitivas. Use quando: Quando houver interesse concreto em documento/coisa ou categoria identificável, indícios de existência e posse e finalidade probatória ou direito à obtenção. Escolher via adequada; não exigir sempre litígio de mérito já instaurado nem alegar recusa inexistente."
---

# 100038 — Ação de Exibição de Documento ou Coisa (Cível)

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

Exibição de documento/coisa: incidente, ação autônoma pelo procedimento comum ou produção antecipada conforme finalidade. Distingue regimes da parte e do terceiro, escusas, contraditório e medidas coercitivas.

## Quando usar

Quando houver interesse concreto em documento/coisa ou categoria identificável, indícios de existência e posse e finalidade probatória ou direito à obtenção. Escolher via adequada; não exigir sempre litígio de mérito já instaurado nem alegar recusa inexistente.

## Prompt

Redija minuta revisável de exibição, após escolher modalidade e competência.
1. Incidente nos autos:396–404. Ação autônoma satisfativa admite procedimento comum318 (STJ REsp1803251/SC), aplicando396ss no que couber; não usar automaticamente5dias como prazo de contestação inicial. Produção antecipada381–383 tem requisitos e competência próprios, não confundir todos os ritos nem predeterminar juízo apenas pelo local do documento em qualquer ação. Valor da causa e requisitos319 para ação, não novo valor para mero incidente.
2. Art397 atualizado Lei14195/2021: descrição tão completa quanto possível, inclusive categorias de documentos/coisas; finalidade/fatos e circunstâncias que indicam existência e posse. Não exigir sempre número exato impossível nem permitir investigação genérica irrestrita. Colete detentor, vínculo, data, tentativas e resposta; não inventar notificação ou afirmar documento comum sem prova.
3. Contra parte: intimação para resposta5dias398. Se negar posse, permitir prova contrária. Recusa ilegítima399 se obrigação legal, referência com intuito probatório ou documento comum, observados limites e fundamento concreto. Art400I falta de exibição/declaração, II recusa ilegítima: presunção relativa quanto aos fatos delimitados, apreciada no conjunto, não procedência automática de qualquer pedido. Na ação probatória autônoma/antecipada, não decidir automaticamente mérito de futura demanda pela falta de exibição.
4. Medidas contra parte400parágrafo único: Tema1000/STJ no CPC2015 admite multa em exibição incidental/autônoma de documento relativo a direito disponível, com probabilidade da relação e existência do documento apurada em contraditório prévio, após tentativa de busca/apreensão ou outra medida coercitiva. Não aplicar proibição absoluta do antigo regime CPC1973 (Tema705/S372) nem impor multa automaticamente desde a primeira solicitação.
5. Contra terceiro: citação401 para resposta15dias. Negada obrigação/posse, audiência especial402 e decisão. Recusa injustificada: ordem403 de depósito em5dias, ressarcimento de despesas pelo requerente; descumprimento enseja apreensão e medidas do parágrafo único, inclusive multa, com proporcionalidade. Esses poderes não vêm de400II ou404. Não converter ausência do terceiro em confissão automática da parte.
6. Escusas da parte e terceiro estão no404: vida familiar, honra, desonra/perigo penal, dever de segredo, outros motivos graves ou disposição legal. Examinar justificativa, não negar sigilo profissional em bloco nem tratar segredo como blindagem absoluta. Se motivo só parcial, exibir parte não protegida na forma404parágrafo único. Considerar minimização, restrição de acesso e proteção de dados, sem requisitar prontuários/extratos de terceiros indiscriminadamente. Documento bancário/médico exige fundamento específico, legitimidade e sigilo; não presumir quebra autorizada por qualquer pedido.
7. Pedidos/custas/honorários conforme via, resistência, causalidade, gratuidade e regime; não condenação automática em incidente/produção antecipada. Documentos bancários: verificar recorte Tema648/STJ sobre relação, requerimento prévio não atendido em prazo razoável e pagamento de custo previsto/legítimo quando pertinente; não exigir prévio requerimento universal a toda exibição judicial. Competência e prazo devem constar condicionados no próprio modelo.

## Dicas

• Não troque os artigos:398parte5dias;401terceirocitado15dias;403depósito5dias e coerção;404escusas.
• Categorias podem ser descritas nos limites397, sem investigação ampla e desnecessária.
• Multa contra parte não é proibida de modo absoluto: observar todos requisitos do Tema1000.
• Ação autônoma comum, produção antecipada e incidente não têm prazos/competência intercambiáveis.
• Preserve dados alheios e sigilo legítimo; exibição parcial pode atender a prova sem exposição excessiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
