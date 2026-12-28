---
name: "contratos-clausula-de-material-adverse-change-mac-analise-e-redacao"
description: "Elabora MAC/MAE com evento adverso material, período, critérios e exclusões, procedimento e efeitos no fechamento, diferenciando condição, resolução e revisão legal e prevenindo escolha puramente arbitrária. Use quando: Quando assinatura e fechamento se separam no tempo e as partes precisam alocar risco de deterioração relevante do negócio ou da capacidade de cumprir, negociar exclusões e tratar ocorrência alegada."
---

# 100019 — Cláusula de Material Adverse Change (MAC) — Análise e Redação (Contratos)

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

Elabora MAC/MAE com evento adverso material, período, critérios e exclusões, procedimento e efeitos no fechamento, diferenciando condição, resolução e revisão legal e prevenindo escolha puramente arbitrária.

## Quando usar

Quando assinatura e fechamento se separam no tempo e as partes precisam alocar risco de deterioração relevante do negócio ou da capacidade de cumprir, negociar exclusões e tratar ocorrência alegada.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

CONTEXTO. Obtenha operação, partes/poderes/cliente, setor, prazo entre signing e closing e data-limite, principais riscos de espera, métricas e histórico, documentos de divulgação e eventos conhecidos, obrigações interinas e aprovações. Definir interesse de comprador e vendedor e objeto protegido; não assumir que toda piora de resultado permite desistir sem custo.

FUNÇÃO E CONDIÇÃO. CC, arts. 121 a 130, 421, 421-A, 422 e 425, e regras de compra e venda conforme objeto. MAC/MAE pode integrar condição de fechamento, obrigação interina ou hipótese de resolução conforme redação; identificar exatamente qual efeito está condicionado. Art. 125 trata da condição suspensiva; resolutiva tem arts. 127 e 128, não ambas indistintamente fundadas só no 125. Não escolha puramente arbitrária vedada pelo 122, nem frustrar maliciosamente o evento/fechamento (129). Distinguir alocação contratual do risco de onerosidade/revisão legal dos arts. 317 e 478 a 480; cláusula não garante revisão ou saída fora do texto e dos limites legais.

DEFINIÇÃO E EXCEÇÕES. Definir fato/efeito material adverso sobre negócio, resultados/ativos/passivos ou capacidade de cumprir, quando pertinente; cuidado com perspectivas indefinidas e risco já conhecido/divulgado. Delimitar duração, período de comparação, recorrência, causalidade, patamar/métrica e documentos. Pode haver critério quantitativo, qualitativo ou combinado, justificado pelo negócio; número isolado não elimina disputa e não se deve inventar queda-padrão de vinte por cento. Especifique impacto persistente ou temporário e efeitos agregados se escolhido, sem acumular ocorrências irrelevantes artificialmente.
Negocie exclusões para condições macroeconômicas/setoriais, lei/regulação geral, guerra/pandemia/desastre, anúncio da operação, variação ordinária, ações consentidas ou causadas pelo comprador, conforme dados. Não lista obrigatória nem pandemia automaticamente imprevisível ou sempre excluída. Se ressalva de efeito desproporcional for adotada, escolher em quais exclusões incide, grupo comparável, base/medida e parcela relevante do impacto, sem transplantar regra de Delaware como lei brasileira ou atingir toda exclusão indiscriminadamente. Fato conhecido e risco alocado exigem tratamento coerente com divulgação e negociação.

PROCEDIMENTO, PROVA E EFEITOS. Estabelecer quem informa, forma/recebimento, conteúdo/prova, prazo negociado e remédio para falta de informação; prazo de dez/trinta dias é escolha, não lei universal ou substituto de prescrição. Ônus contratual da prova deve observar CPC, art. 373, especialmente §§ 3º e 4º e limites de disponibilidade/dificuldade excessiva; não inverter de modo absoluto ou impedir acesso a dados. Tratar contraditório e consulta a perito, acesso proporcional, dever de cooperação e sigilo; perito contábil não é automaticamente árbitro e seu mandato não resolve toda questão jurídica.
Escolher efeito: não satisfação de condição, extensão do prazo/cura, renegociação consensual, resolução ou outra consequência válida. Sem cláusula/fatos não há direito universal a walk-away livre, revisão unilateral de preço, indenização ou isenção de break fee. Examinar nexo, imputação e compatibilidade entre indenização, cláusula penal, despesas, retenções e direitos de terceiros, evitando dupla recuperação. Definir avisos, prazo-limite, destino de depósitos/adiantamentos, disposições sobreviventes e solução da controvérsia. Nem toda falha de fechamento presume culpa de quem alega MAC.
Coordenar obrigações de condução ordinária, informação e consentimento antes do fechamento, sem entregar gestão/controle ou troca de informação concorrencial incompatíveis com aprovação prévia/CADE e condições regulatórias. Não assinatura de contrato como autorização para consumar operação. Eventual break fee deve ter hipótese e base próprias, proporcionalidade e limites, não reciprocidade ou porcentagem legal obrigatória.

SAÍDA. (1) CLÁUSULA MAC/MAE com definição, período, exclusões, ressalvas, prova/procedimento e efeitos selecionados. (2) MAPA DE RISCO: evento, fonte/fato, inclusão/exclusão e ressalva, prova e consequência. (3) RECOMENDAÇÕES de negociação dos dois lados, escolhas, dados faltantes e compatibilidade com condição de fechamento, covenants e resolução. Não prometer desistência sem penalidade ou resultado judicial garantido.
Contexto do contrato: [DESCREVA O TIPO DE OPERAÇÃO, AS PARTES, O SETOR, O PRAZO ESTIMADO ENTRE SIGNING E CLOSING E OS PRINCIPAIS RISCOS DO PERÍODO DE ESPERA]

## Dicas

• Primeiro escolha o efeito da MAC: condição de fechamento e resolução não são a mesma técnica jurídica.
• Critério numérico precisa de base, duração e prova; não elimina sozinho controvérsia sobre materialidade e causalidade.
• Exclusão e ressalva de efeito desproporcional são escolhas específicas, sem importar automaticamente padrão estrangeiro.
• Notificação, acesso à informação e ônus de prova devem ser executáveis e respeitar o art. 373 do CPC.
• Saída sem break fee, redução de preço e indenização dependem da cláusula e fatos; covenants não autorizam antecipar controle antes das aprovações.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
