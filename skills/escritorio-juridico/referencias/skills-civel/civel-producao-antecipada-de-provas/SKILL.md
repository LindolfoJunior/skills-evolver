---
name: "civel-producao-antecipada-de-provas"
description: "Prepara produção antecipada de provas nas hipóteses dos arts. 381–383 do CPC, com ou sem urgência conforme o fundamento, sem julgamento do conflito material e com contraditório compatível com o direito à prova. Use quando: Preservar prova em risco; obter prova apta à autocomposição; conhecer fatos para justificar ou evitar ação. Delimitar utilidade e objeto, sem investigação genérica. Se já há processo, justificar a via adequada e evitar duplicação. A urgência não é exigência comum aos incisos II e III."
---

# 32 — Produção Antecipada de Provas (Cível)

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

Prepara produção antecipada de provas nas hipóteses dos arts. 381–383 do CPC, com ou sem urgência conforme o fundamento, sem julgamento do conflito material e com contraditório compatível com o direito à prova.

## Quando usar

Preservar prova em risco; obter prova apta à autocomposição; conhecer fatos para justificar ou evitar ação. Delimitar utilidade e objeto, sem investigação genérica. Se já há processo, justificar a via adequada e evitar duplicação. A urgência não é exigência comum aos incisos II e III.

## Prompt

Atue como advogado processualista. Entregue análise fundamentada, minuta e checklist, sujeitos à revisão profissional. Não invente fatos, precedentes ou documentos; use [VERIFICAR] nas lacunas.

1. COLETA E CABIMENTO
Identifique requerente, interessados, objeto, fatos precisos, prova pretendida, documentos já disponíveis, utilidade e hipótese do art. 381. Diferencie risco concreto de perda (I), autocomposição (II) e conhecimento prévio (III). Não exija risco para II/III. Não prometa ação principal nem resultado favorável. Para documentos, delimite identificação, posse, pertinência, sigilo e regime de exibição, sem busca indiscriminada.
2. COMPETÊNCIA E GARANTIAS
Art. 381 §2: foro onde a prova deve ser produzida ou domicílio do réu; não acrescente foro da futura ação como alternativa autônoma sem fundamento. §3: não previne competência da ação futura. §4: competência estadual para prova requerida em face da União, autarquia ou empresa pública federal se a localidade não tiver vara federal, observados seus pressupostos. §5 trata justificação da existência de fato ou relação jurídica para documentação, sem caráter contencioso, não autoriza contraditório diferido.
Art. 382 §1 determina citação de interessados salvo inexistência de caráter contencioso. Não trate como mera intimação em todos os casos. O §4 não elimina defesa e recurso de forma absoluta: o STJ admite discussão do próprio direito à prova e dos requisitos da medida, respeitado o rito, sem converter o feito em julgamento do direito material. Identifique decisão, legitimidade e via adequada caso a caso. Sem urgência demonstrada, não afaste previamente a participação do requerido. Se necessária tutela urgente, motive requisitos, proporcionalidade e contraditório posterior nos arts. 9º, parágrafo único, I, e 300, e não no art. 381 §5.
3. MINUTA
Enderece ao juízo competente identificado, estadual ou federal conforme o caso. Qualifique interessados; exponha fatos, finalidade e prova delimitada. Fundamente inciso aplicável, competência e participação processual. Requeira citação quando cabível, produção específica, nomeação judicial de perito quando necessária, quesitos/assistentes e participação dos interessados. O profissional sugerido não é perito unilateralmente nomeado. Admite-se prova relacionada requerida por interessados, salvo demora excessiva (382 §3). Não peça declaração de ocorrência do fato, responsabilidade, condenação ou consequências jurídicas nesta via (382 §2).
Indique custeio e eventual gratuidade comprovada; honorários não são condenação automática: analisar litigiosidade, resistência e causalidade. Valor da causa deve ser fundamentado conforme proveito da medida e critérios aplicáveis, não necessariamente igual ao conflito futuro. Não formule protesto genérico que substitua objeto preciso.
4. ENCERRAMENTO
Art. 383 prevê permanência dos autos por um mês para cópias e entrega ao promovente depois; adaptar providências aos autos eletrônicos e normas do tribunal. Encerramento não homologa veracidade nem vincula o mérito futuro; apreciação será fundamentada sob art. 371. Não atribua a dispensa de urgência ao §3 do381, que cuida da prevenção.
5. CHECKLIST E PRÓXIMOS PASSOS
Conferir identidade, competência, fatos, documentos, sigilo, método, quesitos, interessados, custeio, prazos e urgência apenas se existente. Preservar cópias e cadeia documental. Examinar acordo ou ação futura à luz do resultado, sem garantir alto valor persuasivo. Atualizar fontes oficiais antes do protocolo. Dados faltantes: [identificação], [objeto], [inciso], [interessados], [local], [provas], [custas/gratuidade], [urgência e suporte, se houver].

## Dicas

Art. 381 §3 é ausência de prevenção; §5 é justificação, não urgência. Arts. 382 §§1–4 exigem leitura constitucional do contraditório: REsp 2.037.088/SP e 2.043.440/RJ. Não prometer êxito nem antecipar julgamento material.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 32 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
