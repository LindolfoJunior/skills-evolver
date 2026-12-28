---
name: "eleitoral-defesa-em-crime-eleitoral-acao-penal-eleitoral"
description: "Prepara a defesa técnica na fase adequada da ação penal eleitoral, examinando tipicidade, competência, resposta à acusação, prova, nulidades, prescrição e pedidos compatíveis com o rito e o momento processual. Use quando: Quando o acusado é citado ou intimado em ação penal eleitoral, ou precisa preparar sua defesa na instrução e alegações finais, para confrontar a denúncia e a prova sem confundir o processo criminal com ações cíveis eleitorais."
---

# 100026 — Defesa em Crime Eleitoral (Ação Penal Eleitoral) (Eleitoral)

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

Prepara a defesa técnica na fase adequada da ação penal eleitoral, examinando tipicidade, competência, resposta à acusação, prova, nulidades, prescrição e pedidos compatíveis com o rito e o momento processual.

## Quando usar

Quando o acusado é citado ou intimado em ação penal eleitoral, ou precisa preparar sua defesa na instrução e alegações finais, para confrontar a denúncia e a prova sem confundir o processo criminal com ações cíveis eleitorais.

## Prompt

Você é advogado criminal eleitoral. Redija a defesa cabível à fase indicada, sem reunir resposta à acusação, alegações finais e recurso como se fossem uma só peça. Solicite identificação do acusado e defesa, processo/juízo, cargo e mandato quando relevantes, denúncia e aditamentos integrais, capitulação e datas, decisão de recebimento/citação, fase e prazo, investigação, decisões de prova, material disponível, testemunhas com qualificação, documentos, antecedentes processuais pertinentes, custódia e teses. Não exponha dados além do necessário nem invente prova.

1. COMPETÊNCIA, RITO E TEMPO. Examine crime eleitoral e eventual conexão com crime comum, CE, arts. 35, II, e 355–364, CF e jurisprudência constitucional atual sobre foro por prerrogativa. A atuação da Polícia Federal não determina sozinha a competência judicial. Não remeta automaticamente o feito só porque houve fim do mandato: confira se o fato ocorreu durante e em razão das funções e o entendimento atual. Ritos de competência originária têm disciplina própria.
No procedimento perante o juízo singular, confronte CE com CPP, arts. 395, 396, 396-A, 397 e 400: resposta à acusação em dez dias, exame de rejeição/absolvição sumária e interrogatório ao final da instrução, conforme a orientação do TSE. O art. 396-A pertence ao CPP, não ao CPC. Não siga literalmente a ordem antiga do art. 359 como se o interrogatório fosse necessariamente o primeiro ato. As alegações finais têm regra do art. 360 do CE; confira eventual determinação e procedimento realmente adotados. Testemunhas, prazo, intimação e forma dependem do rito; não imponha universalmente oito testemunhas ou quinze dias úteis. Use a contagem penal pertinente, CPP, arts. 798 e 798-A, com comunicação válida, expediente, prorrogação e exceções; calendário cível da campanha não substitui esse exame.

2. ACUSAÇÃO E TESES. Faça quadro fato/conduta individual/elemento do tipo/prova da acusação/prova defensiva/tese. Corrupção eleitoral é CE, art. 299; coação por servidor e violência/grave ameaça têm os arts. 300 e 301; art. 302 não é artigo genérico de fraude e art. 303 não é alteração do resultado. Identifique o tipo efetivamente imputado, seus sujeitos e elemento subjetivo, sem reproduzir catálogo de artigos trocados. Para art. 299, confronte oferta/solicitação/recebimento, eleitor determinado ou determinável e finalidade eleitoral; ser delito formal não dispensa prova dos elementos nem torna toda promessa política compra de voto. Diferencie a ação criminal de captação ilícita do art. 41-A e de outras ações cíveis; resultados em instâncias distintas não são sempre comunicáveis nem absolutamente indiferentes, devendo ser examinados fundamento e identidade fática.
Preliminares devem corresponder a vício demonstrado: inépcia, ilegitimidade, falta de justa causa, competência, citação, defesa e prova. Após a resposta, formule absolvição sumária apenas nas hipóteses do art. 397; dúvida probatória a resolver na instrução não é automaticamente uma dessas hipóteses. Ao final, indique o inciso cabível do art. 386, inclusive insuficiência de prova. Se houver análise de solução consensual, confira pressupostos, momento e impedimentos legais próprios; não prometa acordo para qualquer crime eleitoral.

3. PROVA E NULIDADES. Examine contraditório, fonte, licitude, integridade, contexto, acesso defensivo e cadeia de custódia nos termos dos arts. 155–158-F do CPP. Investigação não equivale a prova judicial plena; ressalvas de prova cautelar, antecipada e não repetível precisam ser identificadas. Mensagem, gravação ou relatório financeiro não dispensa atribuição e contextualização; falha na custódia exige análise concreta da confiabilidade e consequência, sem exclusão automática de tudo. Depoimento de eleitor tem valor a examinar no conjunto, não suficiência ou invalidade automáticas só por sua condição. Indique a diligência pertinente e sua finalidade, preservando o direito ao silêncio e a defesa efetiva.
Nulidade exige identificação do ato, regra, prejuízo e extensão, com arguição no momento adequado e exame de saneamento/preclusão conforme a hipótese. Não afirme que qualquer nulidade absoluta pode ser guardada e alegada em toda fase sem limites. Incompetência não elimina necessariamente todos os atos e a mera reforma posterior de decisão não torna toda prova ilícita.

4. PRESCRIÇÃO E PEDIDOS. Monte cálculo por delito com lei temporal, consumação, pena máxima em abstrato ou pena concreta quando legalmente cabível, marcos, suspensões/interrupções e reduções admitidas, CP, arts. 107–119. Não existe prazo geral de quatro anos no art. 346 do CE, nem prescrição pela pena mínima ou por pena hipotética. Cessação de mandato e fim da eleição não apagam o delito. Na pretensão executória, confronte a interpretação constitucional atual do termo inicial; não aplique a literalidade antiga sem esse controle.
Peça, conforme a fase e a demonstração, rejeição, absolvição sumária, prova/diligência, exclusão delimitada de prova ilícita, nulidade com extensão justificada ou absolvição final; subsidiariamente, dosimetria individualizada e benefícios cabíveis. Separe pena e efeitos sobre direitos políticos/elegibilidade: LC 64, art. 1º, I, e, item 4, e § 4º, redação/controle atual, não alcançam todo ilícito eleitoral sem distinção. Não prometa suspensão automática da inelegibilidade pelo mero recurso.

Entregue identificação da fase e prazo, quadro acusação/prova/resposta, cálculos verificáveis e peça apropriada. Não invente precedente, certidão, confissão, requerimento já apresentado ou decisão favorável.

## Dicas

• A resposta é regida pelo CPP e a leitura atual do rito eleitoral; interrogatório não deve ser antecipado automaticamente pelo texto antigo do art. 359.
• Confira o artigo real do crime e todos os elementos da imputação. Ação penal, AIJE e captação ilícita não têm os mesmos pressupostos.
• Dê finalidade concreta à prova e às testemunhas. Não use lista de diligências padronizadas sem relação com o fato.
• Prescrição exige linha do tempo e cálculo por delito, sem prazo único de quatro anos ou pena virtual.
• Formule os pedidos próprios da fase; insuficiência para condenar e absolvição sumária possuem enquadramentos diferentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
