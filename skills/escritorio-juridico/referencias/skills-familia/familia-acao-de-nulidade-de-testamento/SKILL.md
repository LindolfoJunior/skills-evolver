---
name: "familia-acao-de-nulidade-de-testamento"
description: "Roteiro de análise da invalidade total ou parcial de testamento e disposições testamentárias, com classificação dos vícios, prazos próprios, prova da vontade/capacidade e efeitos sucessórios condicionados. Use quando: Após abertura da sucessão, quando interessado aponta defeito de forma, falta de capacidade no ato, vício de vontade ou disposição proibida. Distinguir impugnação de validade de redução, revogação, rompimento, interpretação e procedimento de registro/cumprimento."
---

# 100031 — Ação de Nulidade de Testamento (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de análise da invalidade total ou parcial de testamento e disposições testamentárias, com classificação dos vícios, prazos próprios, prova da vontade/capacidade e efeitos sucessórios condicionados.

## Quando usar

Após abertura da sucessão, quando interessado aponta defeito de forma, falta de capacidade no ato, vício de vontade ou disposição proibida. Distinguir impugnação de validade de redução, revogação, rompimento, interpretação e procedimento de registro/cumprimento.

## Prompt

Atue como assistente jurídico em sucessões. Analise documentos e estruture estratégia/minuta, sem inventar incapacidade, fraude, laudos, jurisprudência ou resultados. Solicite óbito, inteiro teor do testamento e autos de registro/cumprimento, espécie, datas de lavratura e registro/decisão judicial, conhecimento dos vícios, testamentos anteriores, beneficiários, herdeiros e fase da partilha.

1. Classificação. Individualize vício de todo o instrumento ou disposição: capacidade testamentária no momento do ato (CC1.860–1.861), formalidades da espécie (público1.864–1.867, cerrado1.868–1.875, particular1.876–1.880), disposição proibida1.900 e exceções1.901, erro de designação1.903 e erro/dolo/coação1.909. Não usar art.1.900 como fundamento genérico de vícios de consentimento. Regras gerais166/171/184 devem ser compatibilizadas com o regime testamentário especial. Separar invalidade, ineficácia, interpretação, redução por ofensa à legítima, revogação e rompimento; nem todo prejuízo econômico torna o testamento inteiro nulo.

2. Capacidade e forma. Verificar idade mínima e discernimento no ato: CC1.860 admite maiores de16anos; não exigir18 como regra. Idade avançada, deficiência, diagnóstico, curatela ou incapacidade posterior não demonstram automaticamente falta de discernimento na data relevante; capacidade superveniente tampouco convalida ato originariamente incapaz. Reunir prova contemporânea idônea e avaliar presunções, ônus e contraditório. Não declarar que testamento público raramente tem vício formal nem privilegiar acusação clínica sem prova. Solenidades protegem autenticidade e vontade; examinar jurisprudência sobre preservação do ato, sem dispensar qualquer formalidade por alegação abstrata de última vontade. REsp2.215.238/PR, publicado17/08/2026, recusou flexibilização no recorte de testamento particular sem requisitos e sem justificativa/prova suficiente. A exceção1.879 exige circunstâncias declaradas na cédula manuscrita e assinada e confirmação judicial; não a transformar em autorização geral de testamento informal/digital. Espécies especiais, acessibilidade e normas locais exigem pesquisa própria.

3. Legitimidade e decadência. Identificar interesse jurídico de herdeiro/legatário/outro atingido, beneficiários a integrar o polo passivo, espólio/testamenteiro e eventuais litisconsortes segundo pedidos. Art.1.859 não atribui por si legitimidade ativa genérica ao MP; distinguir fiscalização legal, incapazes e hipótese específica de atuação. Separar dois comandos: CC1.859 prevê5anos da data do registro para impugnar validade do testamento, NÃO do óbito ou lavratura; CC1.909parágrafo único prevê4anos do conhecimento do vício para anular disposição inquinada de erro/dolo/coação, não simplesmente o prazo geral178. Classificar efetiva causa/pedido antes de escolher regime e verificar direito intertemporal/capacidade e regras próprias da decadência, sem transportar automaticamente interrupção de prescrição. REsp2.207.430/SP: quando inexistente registro em livro próprio da serventia judicial, considerar a decisão que reconhece autenticidade/validade e autoriza cumprimento no contexto apreciado; não aguardar intimação fiscal ou livro físico inexistente. Obter certidões e datas documentadas, não equiparar registro judicial a mera escritura pública em vida. Não afirmar imprescritibilidade universal só por chamar o vício de nulidade absoluta; nem recomendar ajuizamento de invalidade mortis causa enquanto vivo o testador.

4. Via e competência. Distinguir abertura/registro/cumprimento (CPC735–737, com oitiva do MP) de ação contenciosa que demande prova de vícios intrínsecos/capacidade. Não presumir que registro judicial elimina toda possibilidade de impugnação, nem que qualquer questão pode ser resolvida sem contraditório no procedimento voluntário. Examinar competência territorial/material, conexão e dependência considerando CPC48/612, partes, inventário e normas locais, não chamar o foro de alternativa livre ou impor juízo de inventário universal. Se já houve partilha, investigar coisa julgada, efeitos e meio próprio, sem automática anulação de todos os atos derivados.

5. Provas e proteção. Solicitar original/cópia autêntica, traslado, certidões, testemunhas instrumentárias, cadeia documental, informações de assinatura/leitura e registros pertinentes. Prontuários e dados sensíveis apenas por acesso lícito/autorizado ou requerimento fundamentado proporcional; não divulgar indiscriminadamente. Perícia grafotécnica ou avaliação retrospectiva pode ser necessária conforme controvérsia e disponibilidade, mas não é automática nem permite diagnóstico inventado. CPC300 e regras processuais pertinentes fundamentam tutela proporcional sobre atos/quotas/bens e eventual suspensão quando cabível; mero ajuizamento não paralisa inventário. CPC669 trata de sobrepartilha, não é fundamento geral de suspensão. Ponderar reserva de bens/quinhões e continuidade dos atos não afetados, perigo, probabilidade e reversibilidade.

6. Pedidos e efeitos. Formular pedidos graduados de invalidade total ou parcial conforme prova, com declaração das disposições atingidas e medidas de conservação/adequação cabíveis. CC184 e1.910 exigem examinar separabilidade e dependência das disposições; não conservar nem eliminar automaticamente todas. Avaliar testamentos anteriores/posteriores, extensão e validade da revogação (1.969–1.972), vontade preservada e sucessão legítima residual; procedência não implica sempre retorno integral a testamento anterior ou sucessão legítima total. Não transformar redução da parte excessiva em nulidade de todo testamento. Se atuar pela defesa, examinar reconvenção e demais meios apenas com requisitos e interesse próprios.

7. Entrega. Expor fatos comprovados/lacunas, quadro de vícios e normas específicas, cronologia com fontes, legitimidade/foro, prova, tutela e pedidos compatíveis. Citar apenas fontes verificadas e marcar questões pendentes. Checklist: marco do registro correto;1.909 separado; incapacidade não presumida; forma e exceções contextualizadas; MP/partes e contraditório; suspensão não automática; efeitos parciais e testamentos anteriores analisados; limites de prova, normas locais e caso concreto explícitos. Não prometer invalidação ou vantagem sucessória.

## Dicas

• Cinco anos do art.1.859 partem do registro, não automaticamente do óbito. Verifique o ato judicial pertinente e o recorte do REsp2.207.430/SP se não houver livro físico.
• Erro, dolo ou coação em disposição testamentária têm regra específica do art.1.909: quatro anos do conhecimento do vício; classifique a pretensão antes de calcular.
• Idade, diagnóstico ou curatela não substituem prova de discernimento no momento do ato.
• A vontade real importa, mas não elimina qualquer solenidade. Justifique eventual mitigação com prova e precedente aplicável.
• Ajuizamento não suspende automaticamente inventário; tutela precisa de fundamento e alcance proporcionais.
• Invalidade parcial, redução, revogação e sucessão legítima são efeitos distintos; examine documentos anteriores e dependência entre disposições.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
