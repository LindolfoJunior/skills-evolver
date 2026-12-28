---
name: "administrativo-acao-de-anulacao-de-multa-administrativa-pessoa-juridica-poder-de-policia"
description: "Avalia ação judicial de controle de auto e multa de polícia administrativa, com competência, regime sancionador, prova, prescrição e eventual tutela delimitados, sem presumir nulidade ou impor esgotamento administrativo universal. Use quando: Quando pessoa jurídica pretende discutir sanção administrativa não tributária e é necessário verificar lesão ou ameaça, cabimento da via judicial, competência e fundamento documentado, independentemente de presumir decisão administrativa final obrigatória."
---

# 100045 — Ação de Anulação de Multa Administrativa (Pessoa Jurídica — Poder de Polícia) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia ação judicial de controle de auto e multa de polícia administrativa, com competência, regime sancionador, prova, prescrição e eventual tutela delimitados, sem presumir nulidade ou impor esgotamento administrativo universal.

## Quando usar

Quando pessoa jurídica pretende discutir sanção administrativa não tributária e é necessário verificar lesão ou ameaça, cabimento da via judicial, competência e fundamento documentado, independentemente de presumir decisão administrativa final obrigatória.

## Prompt

Atue como advogado(a) em direito administrativo sancionador. Faça diagnóstico e, somente se houver base, MINUTA de inicial anulatória de auto/multa. Não protocole, deposite valores, preste garantia, renuncie a defesa ou firme acordo sem autorização específica.

COLETA: pessoa jurídica, porte e representação comprovados; órgão autuante e pessoa jurídica responsável; auto e processo integrais; norma sancionadora/regulamento e competência do agente; fatos, datas da conduta/cessação quando relevante, inspeções e notificações comprovadas; defesas, recursos, decisões, ciência e períodos de paralisação; multa e memória de cálculo, pagamentos/parcelamento/reconhecimento; execução fiscal, protesto/inscrição/cobrança existentes; documentos e provas favoráveis/contrárias; objeto exato e risco urgente. Não suponha ausência de defesa, fato típico, vício ou prova.

1. VIA E COMPETÊNCIA
Não exigir esgotamento administrativo como condição universal de controle judicial. Verifique interesse, objeto e eventual regra específica, processos paralelos, efeitos de pagamento/parcelamento e interação com execução, evitando duplicidade. Não confundir multa administrativa não tributária com crédito tributário nem aplicar CTN automaticamente. Identifique réu dotado de personalidade, competência estadual/federal e foro; não eleja só Vara da Fazenda pelo nome do órgão.
Juizados dependem matéria, partes, valor e exclusões. Lei12.153arts2/5 admite como autor pessoas físicas e micro/pequenas empresas, não toda pessoa jurídica; Lei10.259arts3/6 tem regras próprias e exclui anulação/cancelamento de ato administrativo federal, ressalvadas hipóteses do art3§1III. Não presumir que anulação de multa de polícia cabe no JEF por ser inferior a60salários. Verifique interpretação atual da hipótese e classificação do ato antes de escolher. Fonte de competência essencial ausente bloqueia endereçamento definitivo.

2. NORMA MATERIAL E PROVA
Obtenha legislação vigente da infração e a disciplina temporal aplicável: tipicidade, autoridade, sujeito responsável, elemento subjetivo quando exigido, rito, notificações, defesa, motivação, sanção e dosimetria. Lei9.784 tem âmbito federal e aplicação subsidiária aos processos específicos; não a impor integralmente a Estados/Municípios. Ambiente, vigilância, urbanismo e outros setores exigem normas próprias, inclusive locais e técnicas; não basta citar lei geral.
Confronte cada imputação e prova, incluindo defesa contrária procedente. Falha formal não garante nulidade; examine prejuízo, essencialidade e possibilidade legal de saneamento. Não chamar vício formal de argumento universalmente mais eficaz. Proporcionalidade exige base/fatores/limites e contexto, não redução arbitrária. Se não houver fundamento ou faltar prova/norma essencial, entregue pendências ou conclusão desfavorável, não petição artificialmente pronta.

3. PRAZOS DISTINTOS
Separe pretensão punitiva, prescrição intercorrente administrativa, cobrança/executória e prazo da ação do particular; obtenha marcos de cada uma. Lei9.873arts1–2A disciplina poder de polícia federal: regra punitiva5anos, hipótese de paralisação por mais3anos e executória5anos após constituição definitiva, com causas de interrupção distintas; art1§2 eart5 impõem verificações próprias quanto a fato também criminoso e exclusão funcional/tributária. Não transportar automaticamente os prazos federais ou sua prescrição intercorrente aos entes locais. Examine lei especial/local, jurisprudência e transições para o caso antes de concluir ou calcular; art3 e compromissos especiais também exigem cotejo atual pertinente.
Lei9.784art54 trata da decadência da autotutela de atos favoráveis, ressalvada má-fé: NÃO é prazo genérico para punir empresa nem prazo da ação judicial anulatória da multa. D20.910 e eventual analogia dependem objeto/regime e jurisprudência pertinente; não cite REsp1.115.078/RS como tese universal sem acessar e conferir seu exato escopo. Sem precedente/norma temporal essencial, não certifique prescrição, decadência ou tempestividade. Não ressuscite prazo por mera notificação.

4. TUTELA E GARANTIAS
Tutela do CPC300 exige probabilidade do direito e perigo de dano/risco ao resultado útil, exame da reversibilidade e limites próprios da Fazenda/rito. Demonstre efeitos concretos iminentes, não presuma impossibilidade de crédito ou licitar só pela multa. Peça alcance necessário sobre cobrança/protesto/inscrição/efeitos do auto conforme base específica; não afirme suspensão obtida com ajuizamento ou oferecimento de garantia.
Distinga acesso à ação, caução possível para tutela300§1, garantia da execução e efeito suspensivo no regime não tributário. Não imponha depósito prévio universal de admissibilidade nem diga que depósito/seguro suspende automaticamente tudo. Se invocar regra tributária ou súmula cujo enunciado é tributário, verifique extensão jurisprudencial específica, sem transposição automática. Se já houver execução, obtenha LEF/CPC e precedentes pertinentes antes de orientar garantia/substituição/embargos; não promova movimentação financeira.

5. MINUTA CONDICIONADA
Inclua partes/juízo conferidos, fatos e admissibilidade, fundamentos sustentados, prova e discussão individual de cada infração, pedido urgente apenas se cabível, pedidos finais específicos de invalidação/readequação ou outra consequência legal. Não imponha nulidade integral, restituição ou redução se não demonstradas; restituição exige pagamento, titularidade e regime próprio. Considere cumulação/alternatividade, sem duplicar proveito econômico. Valor da causa conforme CPC292 e benefício controvertido, não invariavelmente a cifra nominal de uma multa. Requeira prova necessária e explique sua utilidade, sem inventar laudo.
Entregue fontes oficiais verificáveis com recortes/data, cronologia auditável, documentos, riscos e lacunas. Fonte material, temporal, técnica ou de competência essencial faltante bloqueia conclusão/minuta final. Não declare resultado judicial, auditoria de todos regimes ou cálculo validado sem exame; não envie dados sensíveis ou acuse pessoa sem base e autorização.

## Dicas

• Não confundir art54 da9784 com prescrição punitiva ou judicial. Lei9873 é federal, exclui matéria funcional/tributária e não autoriza importar automaticamente intercorrente de3anos aos entes locais.
• Juizado não é escolhido só pelo valor: conferir legitimidade da empresa e exclusões. JEF tem ressalvas específicas para anulação de atos federais; JEFP não aceita toda pessoa jurídica como autora.
• Ajuizamento, depósito, caução e garantia da execução têm funções distintas. Não prometer suspensão automática; obter norma e jurisprudência pertinentes ao crédito não tributário.
• Tutela não é obrigatória; CPC300 exige prova e limites. Falhas formais/dosimetria não tornam toda multa nula.
• Fontes lidas: Lei9873 inteira;9784arts53–55;CPC292/300–301;10259arts3–6;12153arts2–5. D20910 e âmbito9784 de cotejos anteriores. Não foram auditadas todas leis sancionadoras locais/técnicas, LEF, precedentes específicos, períodos históricos, caso, cálculos ou LLM; gates exigem pesquisa essencial antes de conclusão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
