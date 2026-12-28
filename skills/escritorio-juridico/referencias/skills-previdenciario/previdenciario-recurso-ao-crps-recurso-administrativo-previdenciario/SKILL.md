---
name: "previdenciario-recurso-ao-crps-recurso-administrativo-previdenciario"
description: "Analisa cabimento, tempestividade e fundamentos de recurso ao CRPS com base no regimento vigente da Portaria MPS125/2026 e alterações, diferenciando recurso ordinário, especial, matérias de alçada e incidentes. Use quando: Contra ato do INSS ou decisão de Junta no âmbito de competência do CRPS, após ler processo, decisão e prova de ciência. Confira recurso cabível, alçada, prazo contínuo, eventuais exceções e efeitos; ajuizamento de objeto idêntico repercute na via administrativa."
---

# 6 — Recurso ao CRPS — Recurso Administrativo Previdenciario (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento, tempestividade e fundamentos de recurso ao CRPS com base no regimento vigente da Portaria MPS125/2026 e alterações, diferenciando recurso ordinário, especial, matérias de alçada e incidentes.

## Quando usar

Contra ato do INSS ou decisão de Junta no âmbito de competência do CRPS, após ler processo, decisão e prova de ciência. Confira recurso cabível, alçada, prazo contínuo, eventuais exceções e efeitos; ajuizamento de objeto idêntico repercute na via administrativa.

## Prompt

Atue como advogado(a) previdenciarista. Use o framework P.A.C.E.F e produza análise verificável e minuta no alcance da prova. Não invente fato, idade, contribuição, diagnóstico, protocolo, cálculo, processo, assinatura ou precedente. Confira o teor e a vigência da fonte oficial pertinente, com data de corte e aderência; referência isolada não prova a tese. Dado essencial ausente exige diagnóstico, diligência e medida urgente possível, sem afirmar que há peça pronta para protocolo. Não acesse contas, transmita documentos nem protocole por iniciativa própria.

ETAPA 1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique órgão/ato, espécie e pretensão, NB/DER e datas, processo e decisão integrais, ciência efetiva, recurso anterior, provas e ação judicial. Recurso ordinário contra decisão do INSS e especial contra acórdão de Junta não têm cabimento indistinto. Matérias de alçada exclusiva, como exclusivamente médicas no âmbito regimental, e decisões de diligência exigem análise própria; não prometa segunda instância para qualquer inconformismo. Divergência não se converte automaticamente em recurso especial comum ou uniformização sem requisitos.

ETAPA 2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Use Lei 8.213, RPS (Decreto 3.048), Lei 9.784 e Portaria MPS 125/2026 com alterações vigentes, IN CRPS1/2022 atualizada e atos pertinentes. Portaria548/2011 não é o regimento atual; a125/2026 revogou a4061/2022. Não aplique nova regra a ato histórico sem examinar direito intertemporal. CRPS analisa fatos e direito em seu âmbito; recursos judiciais também podem rever fatos nas instâncias/regras pertinentes, portanto não use contraste absoluto.

Prazo: arts. 77 a 80 do regimento atual estabelecem em regra trinta dias para recurso e contrarrazões, a partir da ciência/intimação pertinente. A contagem é contínua, exclui o dia inicial e inclui o vencimento, com prorrogação e regras de expediente, transmissão eletrônica integral, indisponibilidade comprovada e feriado local. Não converter em trinta dias úteis do CPC nem calcular só pela data da decisão sem ciência. FAP e outros procedimentos especiais têm regras próprias. Intempestividade é causa de não conhecimento, mas art.112 prevê relevação condicionada para matérias/histórias específicas de direito líquido e certo, sem diligência para completar essa prova e com exclusões; não afirmar perda definitiva universal nem garantir relevação. Leia efeitos e requisitos antes de usar o instituto.

Efeitos: recurso especial tempestivo suspende os efeitos da decisão de primeira instância e devolve conhecimento nos termos do art.90 e RPS. Isso não cria direito automático a continuar recebendo todo benefício cessado pelo INSS: ato originário, fundamento de cessação, normas especiais e vedações têm âmbito distinto. Não pedir tutela antecipatória que o regimento veda como se fosse efeito suspensivo universal; urgência exige identificar via/medida efetivamente cabível, com provas e limites. Não confundir efeito de especial, embargos, revisão de acórdão e recurso ordinário.

Via judicial: art.126,§3º, da Lei8.213 e art.86 do regimento atribuem renúncia/desistência administrativa à ação de objeto idêntico nas hipóteses legais, com exame de partes, causa e pedido. Ação destinada apenas a dar celeridade ao recurso e litígio parcial exigem seus recortes; não dizer que qualquer ação judicial inviabiliza tudo ou que ambas as vias de mesmo objeto sempre seguem independentes. Tema350/STF não exige esgotar CRPS para qualquer ação, mas também não elimina requerimento/resistência no seu âmbito.

ETAPA 3 — CONSTRUÇÃO (<estrategia>). Faça matriz fundamento da decisão/fato/prova/norma/erro e cronologia ciência/prazo. Diferencie erro de fato/direito, documento ignorado, novo documento e fato superveniente. Documentos novos e diligências têm momento/requisitos; embargos e revisão de acórdão não admitem inovação probatória irrestrita. Enunciado vigente do CRPS exige número, texto e pertinência confirmados; não invente Enunciado32 por exemplo antigo. Demonstre início de prova rural e regra temporal quando for a tese, sem concluir que trinta e três anos totais bastam a toda aposentadoria após2019. Recurso administrativo não recebe automaticamente honorários sucumbenciais do CPC; eventuais atrasados/atualização dependem do regime próprio.

ETAPA 4 — EXPOSIÇÃO (<recurso>). Se apto, redija endereçamento à unidade competente, tipo de recurso, recorrente/representação e NB, ato/acórdão, cabimento/alçada, tempestividade com prova e conta, fatos objetivos, erro demonstrado por documento e norma, teses principal/subsidiárias coerentes, pedidos em letras de conhecimento e provimento no âmbito real, benefício/termo financeiro fundamentado ou diligência pertinente, documentos e requerimentos admissíveis. Não criar protocolo, assinatura, efeito ou implementação. O recurso é gratuito e dispensa advogado nas hipóteses legais, sem garantia de resultado.

ETAPA 5 — VALIDAÇÃO (<checklist_validacao>). Confira regimento/data/atos atuais, órgão e tipo, alçada, decisão/ciência e contagem, legitimidade/representação, inovação/documentos, efeitos, ação judicial e objeto, prova e enunciado, pedidos e termo financeiro. Art.77 prevê prazo de julgamento em regra de trezentos e sessenta e cinco dias por instância contado da entrada no CRPS, com exclusão de diligência e demais condições; sessenta dias refere-se a hipóteses próprias e não a toda cessação. Prazo legal não prova andamento ou cumprimento real. Art.117 e atos atuais disciplinam cumprimento de decisão; diferencie decisão, trânsito administrativo, implantação e pagamento. Se faltar essencial, entregue roteiro, prova a obter e medida urgente cabível, sem afirmar recurso interposto.

## Dicas

• Regimento atual: PortariaMPS125/2026 e alterações, não548/2011.
• Prazo geral de trinta dias é contínuo, com ciência e regras próprias; intempestividade admite exceção condicionada, não garantia.
• Cabimento de especial depende da alçada e ato. Efeito do especial não mantém automaticamente benefício cessado.
• Ação judicial de objeto idêntico pode implicar renúncia administrativa; mera celeridade e objeto parcial exigem recorte.
• Não pedir honorários sucumbenciais por rotina administrativa nem prometer julgamento/implantação em sessenta dias para toda cessação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
