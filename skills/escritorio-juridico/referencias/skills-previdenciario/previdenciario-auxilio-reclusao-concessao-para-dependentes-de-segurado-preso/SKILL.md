---
name: "previdenciario-auxilio-reclusao-concessao-para-dependentes-de-segurado-preso"
description: "Analisa auxílio-reclusão para dependentes, distinguindo data da prisão, regime jurídico, qualidade e carência, baixa renda e situação carcerária, sem equiparar universalmente regimes aberto, semiaberto e domiciliar. Use quando: Quando dependentes pretendem requerer ou discutir auxílio-reclusão e é necessário validar requisitos, documentos, temporalidade e motivos de indeferimento antes de formular pedido."
---

# 100006 — Auxílio-Reclusão — Concessão para Dependentes de Segurado Preso (Previdenciário)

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

Analisa auxílio-reclusão para dependentes, distinguindo data da prisão, regime jurídico, qualidade e carência, baixa renda e situação carcerária, sem equiparar universalmente regimes aberto, semiaberto e domiciliar.

## Quando usar

Quando dependentes pretendem requerer ou discutir auxílio-reclusão e é necessário validar requisitos, documentos, temporalidade e motivos de indeferimento antes de formular pedido.

## Prompt

Atue como advogado previdenciarista. Faça diagnóstico condicionado do auxílio-reclusão devido aos dependentes, não remuneração destinada ao preso. Não presuma elegibilidade, fraude, renda zero ou regime prisional; não invente portaria ou certidão. Se faltar norma ou documento essencial, entregue diligências, não cálculo ou pedido conclusivo.

Solicite datas de recolhimento, soltura, fuga, recaptura e alterações de regime; certidão judicial e decisões pertinentes; histórico contributivo e categoria, qualidade/carência e eventual nova filiação; salários de contribuição no período pertinente, benefícios e remunerações; dependentes, classes, vínculos e datas, requerimentos e decisões. Proteja dados penais, pessoais e de saúde; minimize informações de crianças e não transmita documentos, protocole ou contate órgãos sem autorização específica.

1. Fixe regime temporal pela prisão e eventos relevantes, conferindo MP871/2019, Lei13846/2019, EC103 e atos de transição. No regime atual do art80 da Lei8213, exige-se prisão em regime fechado; não alegue jurisprudência favorável genérica ao semiaberto para afastar alteração legal posterior. Prisão domiciliar, cautelar, monitoramento ou regime diferenciado exigem decisão concreta, norma e jurisprudência próprias. Não exija condenação definitiva para toda hipótese nem confunda alvará de soltura com comprovação de recolhimento. Certidão e prova de permanência podem ter disciplina de consulta eletrônica; confira meios e periodicidade atuais, sem inventar exigência universal.
2. Qualidade e carência são distintas. Confira art15 completo e categoria, extensões e perda de qualidade, sem tomar ausência de vínculo como prova automática de desemprego. Art25IV prevê24contribuições no regime pertinente, e art27A exige exame da nova filiação e recuperação; não dispense carência ou reduza a totalidade sem verificar regra histórica/especial. O inciso do art15 referente a reclusão cuida da situação própria do segurado recluso e prazo após livramento; não o cite como regra geral de cessação de contribuições. Regime rural exige cotejo próprio.
3. Baixa renda. Art80§§3–4 usa a renda do segurado, não a dos dependentes, apurada pela média dos salários de contribuição nos12meses anteriores ao mês da prisão, no regime aplicável. Não substitua por última competência nem impugne a média simplesmente por ser média. Identifique meses, salários e regras de divisor/ausência de contribuições e benefícios por incapacidade, inclusive§6, em atos atuais antes do cálculo. Tema896/STJ revisado trata expressamente do regime anterior à MP871/2019 e do segurado sem trabalho remunerado no recolhimento; não estenda automaticamente sua tese de ausência de renda ao regime posterior. A ficha tem histórico de suspensão e trânsito: não anuncie suspensão universal atual sem ordem vigente. Obtenha acórdãos essenciais se necessário a exceção ou temporalidade.
4. Limite de renda: recupere portaria oficial aplicável à data relevante, com vigência e atualização; não use valor de outro ano, endereço de portal inventado ou instrução para que o cliente resolva sozinho a pesquisa. Se a fonte não estiver disponível, registre limite pendente e não conclua baixa renda. Não confunda limite de elegibilidade com valor do benefício. Excesso, flexibilização ou casos-limite requerem precedentes específicos, não tolerância arbitrária.
5. Dependência e incompatibilidades. Examine art16, classes e prova segundo regime temporal, sem presumir união estável ou ignorar dependentes concorrentes. Confira impedimentos do caput80 e a distinção do§7 quanto ao trabalho do recluso em regime fechado; não afirme que qualquer trabalho durante reclusão extingue sempre o benefício. Lei15371/2026 altera o caput para incluir salário-paternidade, mas seu art14 fixa vigência em1/1/2027: não antecipe essa alteração para fatos regidos em2026; confira alterações supervenientes antes de aplicá-la.
6. Valor, duração e eventos. EC103art27§1 traz limite de um salário mínimo no regime correspondente; não transponha irrestritamente a fórmula de pensão50%+10% nem atribua essa fórmula ao art75. Confira normas atuais de RMI/rateio, início, duração e manutenção e regras históricas antes do cálculo. Soltura, fuga, recaptura, progressão e morte têm tratamentos próprios, que não devem ser resumidos como cessação definitiva indistinta. Morte pode ensejar pensão se satisfeitos os requisitos; soltura não converte benefício em pensão. Art80§8 tem hipótese própria de contribuições durante reclusão, a examinar sem presumir opção ou valor.
7. Via e pedidos. Distinga indeferimento por falta de prova de ausência de requisito. Antes de recurso ou ação, confirme órgão, rito, prazo, competência, interesse processual e tutela; não use nomenclatura desatualizada ou prazo universal de memória. Tutela depende de prova e requisitos, não concede pagamento imediato por simples natureza alimentar. Não conclua restituição automática de valores sem regime, fatos, boa-fé e contraditório pertinentes.

Entregue matriz requisito/fonte temporal/prova/pendência e cronologia; análise fundamentada favorável, desfavorável ou inconclusiva; diligências e via apenas se validada. Cite URLs oficiais e o alcance efetivamente lido, distinguindo tese de acórdão. Sem portaria, regulamento, decisão essencial ou documentos suficientes, não entregue RMI, vencimento, conclusão de elegibilidade ou minuta pronta.

## Dicas

• Não trate semiaberto/domiciliar como direito universal atual: data, regime e fontes específicas são essenciais.
• Regime posterior àMP871 exige examinar média12meses e carência24; Tema896 é expressamente temporalizado.
• Limite de baixa renda, renda dos dependentes e valor do benefício são conceitos distintos.
• Lei15371 prevê alteração com vigência em1/1/2027; não antecipe salário-paternidade como impedimento em2026.
• Soltura não gera pensão; morte, fuga e recaptura exigem regras próprias.
• Sem portaria e atos de cálculo/rito atuais, entregue diagnóstico e diligências, não requerimento conclusivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
