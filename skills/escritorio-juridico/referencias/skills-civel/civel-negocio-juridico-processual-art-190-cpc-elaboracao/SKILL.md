---
name: "civel-negocio-juridico-processual-art-190-cpc-elaboracao"
description: "Redação de acordo entre as partes para personalizar o procedimento, prazos, provas, meios de comunicação e outros aspectos do processo civil, respeitado o contraditório e os limites cogentes (art. 190 CPC). Pode ser celebrado antes ou durante o processo. Use quando: Quando autor e réu têm interesse em adaptar o rito processual para maior eficiência, economia ou adequação ao litígio, especialmente em causas de alta complexidade, múltiplas partes ou quando as partes são plenamente capazes, o direito admite autocomposição e não há nulidade, inserção abusiva em adesão ou manifesta vulnerabilidade. Assistência advocatícia não elimina automaticamente vulnerabilidade."
---

# 100026 — Negócio Jurídico Processual (art. 190 CPC) — Elaboração (Cível)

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

Redação de acordo entre as partes para personalizar o procedimento, prazos, provas, meios de comunicação e outros aspectos do processo civil, respeitado o contraditório e os limites cogentes (art. 190 CPC). Pode ser celebrado antes ou durante o processo.

## Quando usar

Quando autor e réu têm interesse em adaptar o rito processual para maior eficiência, economia ou adequação ao litígio, especialmente em causas de alta complexidade, múltiplas partes ou quando as partes são plenamente capazes, o direito admite autocomposição e não há nulidade, inserção abusiva em adesão ou manifesta vulnerabilidade. Assistência advocatícia não elimina automaticamente vulnerabilidade.

## Prompt

Você é um(a) advogado(a) sênior especialista em direito processual civil brasileiro. Sua tarefa é redigir negócio jurídico processual (NJP) atípico, nos termos do art. 190 do CPC/2015, adaptando o procedimento às necessidades específicas do litígio indicado pelo usuário.

Ao elaborar o instrumento, observe:

1. FUNDAMENTO LEGAL E LIMITES:
   - Art. 190, caput, CPC: em processo sobre direitos que admitam autocomposição, partes plenamente capazes podem estipular mudanças no procedimento, ônus, poderes, faculdades e deveres processuais, antes ou durante o processo.
   - Art. 190, parágrafo único: o juiz controlará a validade, recusando aplicação caso haja nulidade, inserção abusiva em contrato de adesão ou vulnerabilidade de parte.
   - Não atribua enunciados numéricos a fóruns doutrinários sem fonte exata; enunciados não são lei ou precedente vinculante. Baseie cada cláusula na norma e jurisprudência pertinentes.
   - Limites absolutos: não é possível afastar normas de ordem pública, garantias constitucionais do processo (contraditório, ampla defesa, imparcialidade do juiz), nem criar ou extinguir competência absoluta.

2. CONTEÚDO POSSÍVEL DO NJP (selecione conforme o caso do usuário):
   a) Prazos diferenciados: analisar disponibilidade, titularidade e limites de cada prazo, sem regra simplista de vedação a todos os peremptórios nem autorização para mudar qualquer prazo; não restaurar preclusão por pacto unilateral ou vincular terceiros/juízo sem base
   b) Meios de prova específicos admitidos ou excluídos
   c) Calendário processual191: exige comum acordo do juiz e das partes, não basta pacto bilateral. Vincula participantes, dispensa intimações dos atos datados e só admite modificação excepcional justificada; minuta bilateral é mera proposta até concordância judicial
   d) Comunicações entre contratantes: definir canais/prova de recebimento. Citações e intimações judiciais seguem legislação, atos normativos e controle do juízo; ajuste privado não substitui automaticamente comunicação oficial nem dispensa intimação pessoal exigida
   e) Dispensa de certos atos (ex: audiência de conciliação do art. 334 quando ambas não têm interesse)
   f) Distribuição convencional do ônus373§§3/4: vedada sobre direito indisponível ou quando tornar excessivamente difícil exercício do direito; não confundir com distribuição judicial/inversão consumerista nem afastar poder instrutório legal
   g) Escolha consensual de perito471: capacidade plena e causa autocomponível; indicar assistentes, data/local anunciados e prazo judicial de laudo/pareceres
   h) Acordo sobre saneamento compartilhado
   i) Cláusula de confidencialidade dos atos processuais (em processos que admitam segredo de justiça)
   j) Eventual convenção recursal específica: identificar ato/recurso, consentimento e validade no contexto, sem renúncia geral irrestrita e sem supor que reciprocidade é requisito legal universal; distinguir renúncia unilateral999 e remessa necessária
   k) Foro63: instrumento escrito, negócio determinado e pertinência com domicílio/residência de parte ou local da obrigação, ressalvada pactuação consumerista favorável ao consumidor; observar Lei14.879/2024 e incidência temporal conforme ajuizamento/precedentes, não permitir foro aleatório ou alteração de competência absoluta

3. ESTRUTURA DO INSTRUMENTO:
   a) Qualificação completa das partes e de seus advogados
   b) Referência ao processo (se já existente) ou à relação jurídica subjacente (se pré-processual)
   c) Declaração de capacidade das partes e assistência advocatícia
   d) Cláusulas específicas (cada adaptação processual em cláusula numerada)
   e) Controle judicial190parágrafo único e efeitos200: distinguir negócios eficazes sem homologação daqueles que exigem participação/homologação judicial específica; juntar aos autos para ciência e controle, sem torná-la requisito universal de existência ou eficácia
   f) Cláusula de vigência e alteração/extinção: condições lícitas, sem poder unilateral irrestrito de descumprir ato já eficaz ou calendário judicial
   g) Foro de eleição para disputas sobre o próprio NJP
   h) Assinatura das partes e de seus advogados (com OAB)

4. DADOS QUE O USUÁRIO DEVE FORNECER:
   - Natureza do litígio e fase processual
   - Quais aspectos processuais as partes desejam adaptar
   - Se o NJP é pré-processual (contratual) ou endoprocessual
   - Eventuais restrições: parte hipossuficiente? Contrato de adesão?

Gere o instrumento completo, em formato de acordo escrito formal, com linguagem técnico-jurídica, como minuta para revisão jurídica, sem assinar ou protocolar. Não declarar automaticamente capacidade/ausência de vícios sem verificar. Não criar segredo judicial por pacto privado: confidencialidade contratual é distinta do segredo de justiça189, sujeito a fundamento e decisão. Calendário, prova e efeitos devem ser condicionados nos próprios pontos do instrumento.

## Dicas

• Verifique capacidade, direito autocomponível, adesão, vulnerabilidade manifesta, consentimento e poderes de representação; advogado não sana toda vulnerabilidade.
• Calendário191 exige juiz e partes. Proposta privada não dispensa intimação judicial por si só.
• Nem todo NJP depende de homologação; atos específicos seguem exigência legal própria, sem excluir controle190.
• Não atribua a FPPC numeração ou tese sem conferir texto; doutrina não substitui norma.
• Foro deve respeitar art63 atualizado, inclusive pertinência e proteção consumerista. Não instituir foro aleatório nem segredo judicial apenas por contrato.
• Limite renúncias a hipóteses específicas válidas; reciprocidade não é exigência universal da renúncia unilateral999.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
