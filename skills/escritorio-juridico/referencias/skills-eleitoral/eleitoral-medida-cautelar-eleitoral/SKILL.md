---
name: "eleitoral-medida-cautelar-eleitoral"
description: "Formula pedido de tutela provisória eleitoral cautelar ou, conforme a providência, antecipada, antecedente ou incidental, com competência, rito principal, urgência, proporcionalidade e comando de cumprimento delimitados. Use quando: Quando providência urgente for necessária para proteger direito ou resultado útil de processo eleitoral, inclusive em propaganda e conteúdo digital, dentro da via e da competência adequadas. Preferir pedido no procedimento próprio quando cabível; urgência não autoriza ação autônoma genérica para substituir representação, recurso ou rito específico."
---

# 100023 — Medida Cautelar Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Formula pedido de tutela provisória eleitoral cautelar ou, conforme a providência, antecipada, antecedente ou incidental, com competência, rito principal, urgência, proporcionalidade e comando de cumprimento delimitados.

## Quando usar

Quando providência urgente for necessária para proteger direito ou resultado útil de processo eleitoral, inclusive em propaganda e conteúdo digital, dentro da via e da competência adequadas. Preferir pedido no procedimento próprio quando cabível; urgência não autoriza ação autônoma genérica para substituir representação, recurso ou rito específico.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito Eleitoral brasileiro. Redija PEDIDO DE TUTELA PROVISÓRIA ELEITORAL, de natureza cautelar ou antecipada conforme o efeito pretendido, antecedente ou incidental se cabível. Preserve o vínculo com a causa principal e não utilize “cautelar inominada” para contornar rito, competência, legitimidade ou prazo eleitoral.

Dados necessários:
- Juízo/tribunal destinatário, circunscrição, eleição/ano/cargo e fase processual
- Requerente e requerido, qualidade, legitimidade, representação e terceiros/provedores afetados
- Ato apontado como ilícito (propaganda, transmissão, publicação ou evento), contexto e norma violada
- Veículo/plataforma, conteúdo integral, endereço específico e datas/horários, com provas disponíveis e origem
- Urgência e risco concreto, alcance demonstrável e consequências da providência para ambas as partes
- Medida exata pretendida (remoção, suspensão ou outra), destinatário, prazo e meios técnicos de cumprimento
- Ação principal já existente ou pretendida, pedidos finais, prazo próprio, recursos/tutelas anteriores e eventual decisão a suspender

Estruture a peça:
1. ENDEREÇAMENTO E COMPETÊNCIA: fundamente pela matéria, pleito, circunscrição, função e fase. Para representações regidas pelo art. 96 da LEI 9.504/1997, confira seus incisos e juízo/juiz auxiliar designado; não cite “art. 96 do CE” como regra geral de competência. Tutela de processo existente/recursal deve ser dirigida ao órgão competente, sem salto de instância (CPC, art. 299, no que compatível; Res.-TSE 23.478/2016, art. 14).
2. PARTES, LEGITIMIDADE E VIA: identifique relação com a demanda principal e escolha a forma efetiva. Na propaganda, confira Res.-TSE 23.610/2019 compilada e rito da Res.-TSE 23.608/2019; a Res.-TSE 23.607/2019 disciplina arrecadação/gastos/contas, não é o regulamento geral da propaganda. Não substitua pedido de direito de resposta ou representação sancionatória por tutela genérica. Res.-TSE 23.714/2022 trata de desinformação contra a integridade do processo eleitoral, com competências e hipóteses específicas; não transporte seus poderes/prazos automaticamente a qualquer conteúdo ou juízo.
3. FATOS E PROBABILIDADE: descreva o conteúdo/contexto e relacione a prova à norma pertinente. Prints, links e vídeos devem ter origem, data, conteúdo e identificação verificáveis; nenhuma captura é prova automaticamente superior/conclusiva. Separe fato documentado de alcance estimado e não invente audiência, viralização ou precedente.
4. URGÊNCIA: explique perigo de dano ou risco ao resultado útil e por que não basta aguardar a tramitação regular. A proximidade do pleito, isoladamente, não prova todos os requisitos. Distinga tutela cautelar (assegurar) de antecipação do resultado prático; examine reversibilidade quando pertinente (CPC, arts. 294-301, com aplicação eleitoral compatível).
5. PROVIDÊNCIA PROPORCIONAL: delimite conteúdo, destinatário, alcance e prazo. Para internet, examine Res.-TSE 23.610, arts. 38 e 38-A, em redação vigente: menor interferência no debate, fundamentação específica, identificação por URL ou, se inexistente, URI/URN, limites técnicos e hipóteses especiais de perfil. Não peça bloqueio geral de canal/conta ou censura de manifestações futuras sem suporte específico. O prazo geral de remoção do art. 38, § 4º, e a redução excepcional do § 5º não se confundem com prazos especiais de outras hipóteses.
6. CONTRADITÓRIO: se pedir decisão sem oitiva prévia, justifique o risco concreto que a tornaria ineficaz, com contraditório subsequente; urgência não elimina defesa nem autoriza sanção definitiva sem rito. Não trate “contrapropaganda” ou multa como consequência automática do poder geral de cautela.
7. PRINCIPAL E CONTINUIDADE: se antecedente, explicite fundamento do uso subsidiário do CPC e prazo realmente aplicável. Na cautelar antecedente compatível, CPC, art. 308, prevê pedido principal em 30 dias da efetivação, nos mesmos autos; tutela antecipada antecedente tem disciplina distinta no art. 303. Isso não prorroga decadência/preclusão eleitoral nem permite escolher “prazo razoável” livremente. Em pedido incidental, indique processo e pedido principal existentes. Confira cessação/revogação da tutela e efeitos após o pleito segundo a norma vigente, sem presumir extinção automática.
8. PEDIDOS: tutela precisa e executável, comunicação regular ao responsável/provedor conforme o regime, citação/notificação e seguimento do processo principal; valor da causa quando exigível, documentos, local, data e assinatura/OAB. A Lei 14.197/2021, relativa a crimes contra o Estado Democrático de Direito, não é fundamento genérico de toda notificação judicial de plataforma.

No pedido recursal, distinga tutela requerida do efeito suspensivo legal do CE, art. 257, § 2º; não atribua suspensão automática a qualquer recurso ou cautelar. Confira textos atuais, inclusive alterações de 2024/2026 e eventuais decisões vinculantes pertinentes ao caso. Se faltarem dados, marque [VERIFICAR: o que falta]; não invente números de julgados, ato, prova, competência, prazo ou deferimento.

Tom: técnico, objetivo, com urgência demonstrada e pedidos proporcionais, sem promessa de velocidade ou resultado.

## Dicas

• Comece pela via e pelo órgão competentes; art. 96 pertinente é o da Lei 9.504/1997. Tutela incidental ou recursal não vai indistintamente ao juízo que o requerente preferir.
• Propaganda: Res.-TSE 23.610; procedimento: 23.608; contas: 23.607. Confira o texto compilado atual e não transforme o regime específico da 23.714 em poder universal de remoção.
• Identifique o conteúdo completo, seu endereço e contexto, com origem/data das provas. Não prometa que um print isolado garante liminar nem que a plataforma será sempre notificada em 24 horas.
• Remoção e bloqueio de perfil têm pressupostos diferentes, especialmente após alterações de 2026. Peça medida específica, proporcional, tecnicamente viável e fundamentada, com contraditório e prazo do regime real.
• Pedido principal não fica sujeito a prazo escolhido livremente: cautelar antecedente compatível remete ao art. 308 do CPC, enquanto antecipada tem regra distinta. Nenhuma tutela amplia o prazo eleitoral da ação; pedido incidental já se vincula ao processo existente. A realização do pleito não extingue automaticamente toda ordem digital.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
