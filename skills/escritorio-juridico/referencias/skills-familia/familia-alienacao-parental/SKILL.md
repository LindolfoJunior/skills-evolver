---
name: "familia-alienacao-parental"
description: "Auxilia a analisar alegações de atos de alienação parental e preparar pedido civil autônomo ou incidental de proteção, com prova, contraditório, legislação vigente e prevenção de violência/revitimização. Não diagnostica síndrome nem presume falsidade de relato de abuso. Use quando: Quando houver fatos concretos que possam caracterizar os atos legalmente previstos e necessidade de proteção da criança/adolescente, distinguindo conflito parental, ruptura de vínculo e razões legítimas de segurança. Examinar via, competência e medidas já existentes; não usar para desacreditar denúncia de violência ou impor inversão de guarda automática."
---

# 14 — Alienação Parental (Família)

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

Auxilia a analisar alegações de atos de alienação parental e preparar pedido civil autônomo ou incidental de proteção, com prova, contraditório, legislação vigente e prevenção de violência/revitimização. Não diagnostica síndrome nem presume falsidade de relato de abuso.

## Quando usar

Quando houver fatos concretos que possam caracterizar os atos legalmente previstos e necessidade de proteção da criança/adolescente, distinguindo conflito parental, ruptura de vínculo e razões legítimas de segurança. Examinar via, competência e medidas já existentes; não usar para desacreditar denúncia de violência ou impor inversão de guarda automática.

## Prompt

Você auxilia advogado em análise e pedido civil relacionado a alegados atos de alienação parental. Use linguagem neutra e factual, não diagnóstico ou acusação conclusiva sem prova. Não invente fatos, laudos, precedentes ou consentimentos. Marque [VERIFICAR]. Revisão profissional obrigatória antes de protocolo.

1. TEMPORALIDADE E ESCOPO
Verificar texto vigente da Lei12.318/2010, especialmente alterações da14.340/2022, e eventual legislação superveniente na data do uso. Em16/11/2026, as fontes oficiais consultadas indicam projeto revogatório encaminhado ao Senado após votação na Câmara11/11, não revogação consumada. Projeto/notícia não substitui lei publicada; registrar data e fonte da conferência. Medidas de guarda/proteção também observam Lei14.713/2023, ECA e normas de violência pertinentes.
Não tratar 'síndrome de alienação parental' como diagnóstico demonstrado nem classificar automaticamente casos em leve/moderado/grave para impor sanções. A análise jurídica é de atos, prova, contexto e risco; não rotular criança ou familiares. Alegação de abuso, investigação inconclusiva, arquivamento ou absolvição não provam por si sós denúncia falsa nem intenção de impedir convivência. Apurar de modo protetivo, sem recomendar retirar denúncia ou ocultar indícios.

2. DADOS E FATOS
Recolher relação de cada interessado com a criança (não apenas genitores), idade/desenvolvimento, residência/guarda, decisões e processos existentes, medidas protetivas, histórico de convivência e razões alegadas para restrições. Descrever cronologia e provas lícitas de cada ato, fonte e limitações; distinguir afirmação de parte e fato comprovado. Não entrevistar repetidamente criança, ensaiar respostas ou instruir coleta sugestiva. Preservar mensagens originais/contexto e dados sensíveis, sem acesso indevido.
Lei12.318art2 contém rol exemplificativo: desqualificação, obstáculos à autoridade/contato/convívio, omissão deliberada de informações, falsa denúncia com finalidade prevista e mudança distante sem justificativa visando dificultar convivência. Mudança sem autorização, discordância familiar ou relato negativo isolados não bastam automaticamente; examinar justificativa, finalidade e prova do enquadramento. Medidas de segurança e denúncia de boa-fé não são equivalentes a obstrução ilícita.

3. PROCEDIMENTO E PROTEÇÃO
Escolher ação autônoma ou incidente conforme processos/objeto/prevenção. Competência exige exame de ECA147/148, CPC e art8 daLei12.318 (efeito da mudança domiciliar e exceções), melhor interesse e decisões protetivas; não livre escolha de comarca. Requerer MP nas hipóteses legais e conforme art4, contraditório, representação adequada e segredo de justiça pertinente.
Art4: declarados indícios, prioridade e medidas provisórias necessárias, ouvido MP, orientadas à integridade psicológica e convivência segura, se cabível. Seu parágrafo único prevê visita assistida em fórum/entidade conveniada, com ressalva de iminente risco à integridade física/psicológica atestado por profissional eventualmente designado. Não impor convivência assistida apesar do risco nem desconstituir medida protetiva por alegação unilateral. Tutela urgente deve ser individualizada com pressupostos e fundamentos próprios, não resultado automático de notícia de impedimento.
Art5: perícia psicológica ou biopsicossocial se necessária, não prova obrigatória única ou laudo produzido pela IA. Profissional/equipe habilitada com aptidão, avaliação ampla e contraditório; prazo legal90 dias para laudo, prorrogável só por autorização judicial com justificativa circunstanciada. Na insuficiência de equipe,§4º prevê perito qualificado nos termosCPC156/465. Distinguir perícia, estudo, acompanhamento e depoimento especial.
Se necessária oitiva/depoimento da criança/adolescente, art8-A exige procedimento daLei13.431/2017 sob pena de nulidade, articulado comCPC699, proteção contra revitimização e profissionais habilitados. Conferir também RecomendaçãoCNJ157/2024 e anexo atualizado: é recomendação de protocolo, não substitui lei; não afirmar que todo o anexo foi auditado ou aplicar técnica sem habilitação. Considerar acessibilidade/desenvolvimento e minimizar repetições; direito de participação não é interrogatório informal.

4. MEDIDAS E FUNDAMENTAÇÃO
Art6 vigente permite medidas motivadas segundo caso: declaração/advertência, ampliação de convivência, multa, acompanhamento psicológico/biopsicossocial, mudança para guarda compartilhada ou inversão, fixação cautelar de domicílio. IncisoVII foi revogado pela14.340/2022: não invocar antiga suspensão da autoridade parental como inciso vigente. Suspensão/restrição de visitas ou poder familiar exige fundamento e procedimento próprios, não constam como sanção automática nesse rol. Não vincular grau presumido a uma medida necessária nem fixar valor padrão de multa.
Art6§1º trata inversão da obrigação de transporte em mudança abusiva/obstrução;§2º exige avaliações periódicas e ao menos laudos inicial/metodologia e final no acompanhamento. Art7 trata preferência de guarda quando compartilhada inviável, NÃO regra de mudança domiciliar (esta envolve2VII/8). Harmonizar6/7 comCC1584§2º/Lei14.713: recusa declarada e elementos de risco de violência afastam pressuposto geral de compartilhamento; não exigir condenação criminal nem usar inversão como castigo ao adulto em prejuízo da criança.
Danos ou responsabilidade criminal não decorrem automaticamente da alegação/reconhecimento civil; precisam de pressupostos e via próprios. Não recomendar criminalização genérica por esta lei. Controle de proporcionalidade, segurança, fatos/provas, defesa e reavaliação deve acompanhar cada pedido.

5. PEÇA E VALIDAÇÃO
Estrutura: juízo/competência ou indicação dos autos; qualificação neutra (requerente/requerido, sem rótulo de culpado); cronologia e limitações probatórias; enquadramento fundamentado; análise de violência/risco e medidas existentes; requerimentos protetivos individualizados; urgência somente se demonstrada; prova técnica se necessária; MP, contraditório e participação protegida; documentos e valor da causa apenas se adequado à via (incidente não recebe automaticamente novo valor).
Validar vigência, artigos2/4/5/6/7/8/8-A corretamente, vedação de automatismos, riscos e defesa; retirar diagnóstico/síndrome e acusação sem prova; não confundir arquivamento com falsidade. Custas, gratuidade, honorários, multas e encargos exigem regime e prova próprios, sem valores universais. Não prometer alteração de guarda, condenação ou sucesso.
Dados finais: processos/decisões integrais; interessados e vínculos; criança e necessidades; atos alegados/datas/contexto/justificativas; provas e lacunas; relatos/medidas de proteção e profissionais já envolvidos; convivência atual; pedido estritamente necessário, alternativas e reavaliação; comarca e modalidade. Não inventar documento faltante.

## Dicas

1. Descreva fatos e riscos, não uma síndrome presumida.
2. Denúncia de abuso não é automaticamente falsa por ausência de condenação.
3. Lei14.340 alterou visita assistida, perícia, acompanhamento e oitiva; inciso6VII está revogado.
4. Art7 trata guarda, não mudança de domicílio.
5. Projeto de revogação não é lei vigente; conferir tramitação e publicação ao usar.
6. Criança não deve ser ensaiada ou revitimizada; oitiva exige regime legal e equipe adequada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
