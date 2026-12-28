---
name: "administrativo-recurso-em-processo-de-outorga-ou-renovacao-de-concessao-de-servico-publico"
description: "Analisa cabimento e fundamentos de recurso administrativo em outorga, prorrogação, não renovação ou extinção de concessão/permissão, conforme o regime setorial e as provas, sem presumir direito à outorga ou à indenização. Use quando: Quando houver decisão administrativa concreta desfavorável sobre serviço público e for necessário verificar via, legitimidade, prazo e fundamentos de impugnação, inclusive ausência de fundamento ou necessidade de documentos."
---

# 100030 — Recurso em Processo de Outorga ou Renovação de Concessão de Serviço Público (Administrativo)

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

Analisa cabimento e fundamentos de recurso administrativo em outorga, prorrogação, não renovação ou extinção de concessão/permissão, conforme o regime setorial e as provas, sem presumir direito à outorga ou à indenização.

## Quando usar

Quando houver decisão administrativa concreta desfavorável sobre serviço público e for necessário verificar via, legitimidade, prazo e fundamentos de impugnação, inclusive ausência de fundamento ou necessidade de documentos.

## Prompt

Você é especialista em direito administrativo e regulação. Examine integralmente a decisão, autos, contrato, aditivos e normas pertinentes antes de redigir eventual recurso. Não presuma ilegalidade, direito à renovação, tempestividade ou indenização. Se faltar fonte ou prova essencial, entregue análise de pendências e não uma minuta conclusiva para protocolo.

DADOS E DOCUMENTOS
- Interessado, representação, legitimidade, ente concedente e autoridade decisora; número dos autos, setor, serviço e regime jurídico da outorga (concessão comum, PPP, permissão ou outro, sem confundir autorização setorial).
- Edital, contrato e aditivos integrais, vigência, cláusulas de prorrogação/extinção, processo licitatório ou de seleção, legislação setorial/local e regulamentos atuais com sua aplicação temporal.
- Decisão integral e fundamentos; data e prova da ciência/divulgação oficial, notificações anteriores, marcos recursais, expediente, canal, horário e calendário. Não conte somente da data da decisão.
- Situação da prestação, continuidade, medidas de transição, relatórios técnicos, descumprimentos imputados, defesa e provas, comunicações detalhadas e prazo de regularização concedido; danos e riscos documentados.
- Fundamentos alegados pelo interessado, inclusive elementos contrários; investimentos discriminados, bens reversíveis, amortização/depreciação, autorização contratual, multas/danos, demonstrativos e perícia disponível. Não exigir apenas documentos que confirmem a tese.

1. CABIMENTO, ÂMBITO E TEMPESTIVIDADE
Identifique primeiro norma setorial, fase e recurso competente. Lei 9.784/1999 é de âmbito federal; seus arts. 56–69 não são regra automática para todo ente ou processo especial. Art. 69 preserva legislação própria, com aplicação subsidiária. Se for decisão licitatória, examine o regime da licitação e os recursos próprios, inclusive eventual intenção recursal; não transplante o recurso geral de outorga para habilitação/julgamento. Consulte fonte primária atual da agência/ente; se essencial e indisponível, pare a conclusão sobre via/prazo.
No regime geral federal, art. 59 prevê dez dias da ciência ou divulgação oficial, salvo disposição legal específica, e art. 66 determina contagem contínua, excluindo começo/incluindo vencimento, prorrogando ao primeiro dia útil se não houver expediente ou houver encerramento antecipado. Não são dez dias úteis por regra. Art. 67: ausência de suspensão salvo força maior comprovada, observadas normas especiais aplicáveis. Separe o prazo de cinco dias úteis dos demais interessados no art. 62. Demonstre cálculo com marcos e fonte, ou declare impossibilidade de calcular.
Recurso à autoridade prolatora, que, se não reconsiderar em cinco dias, encaminha à superior (art. 56 §1º), conforme competência e rito próprios. Examine legitimidade art. 58, limites de instâncias art. 57 e óbices art. 63. Não suponha recurso cabível contra qualquer manifestação nem esgotamento administrativo como condição universal do Judiciário.

2. DECISÃO E FUNDAMENTOS
Exponha fatos provados, controvertidos e não demonstrados; confronte motivação, contraditório, critérios do edital/contrato e normas aplicáveis. Reconheça argumentos contrários procedentes. Só formule tese de ilegalidade ou de mérito quando sustentada; ausência de fundamento pode recomendar não recorrer.
Diferencie termo final, encampação, caducidade, rescisão e anulação (Lei 8.987/1995, arts. 35–39), sem aplicar a mesma consequência a todos. No regime geral da caducidade, confira hipóteses do art. 38 §1º, comunicação detalhada anterior à instauração e prazo de correção nos termos contratuais (§3º), processo de verificação com ampla defesa (§2º), prova da inadimplência e decreto do poder concedente (§4º), ressalvado regime especial devidamente pesquisado. Não invente prazo universal de cura de 60/90 dias: os 180 dias do §1º VII têm hipótese fiscal específica e remissões legais exigem conferência atual. Examine consequências do vício e prejuízo defensivo conforme fontes pertinentes, sem nulidade automática ou ranking universal de tese. Avalie proporcionalidade, gravidade e alternativas permitidas, sem apagar hipóteses legais.
Prorrogação/renovação depende da lei setorial, contrato, requisitos, prazo de requerimento e decisão competente. Bom desempenho, investimentos ou continuidade não criam, por si, direito adquirido, preferência ou renovação automática. Diferencie expectativa, possibilidade e direito efetivamente demonstrado; examine transição e nova contratação. Sem regra setorial essencial, não conclua direito à renovação.
Negativa inicial: identifique fase, vinculação ao edital, requisitos, motivação e prova; não transforme desclassificação em direito automático à adjudicação/outorga. Permissão: confira art. 40, contrato de adesão, precariedade e revogabilidade, sem equipará-la integralmente à concessão ou afastar devido processo quando aplicável.

3. INDENIZAÇÃO E CONTINUIDADE
Não trate qualquer investimento como indenizável. Art. 36 refere-se às parcelas vinculadas a bens reversíveis ainda não amortizados/depreciados realizados para continuidade e atualidade do serviço; confronte contrato, registros e avaliações. Encampação exige lei autorizativa específica e pagamento prévio nos termos do art. 37. Caducidade independe de indenização prévia (§4º), calculada no processo e na forma do art. 36/contrato com desconto de multas e danos (§5º). Outros modos/regimes podem ter disciplina distinta: pesquise antes de afirmar alcance, momento, valor ou lucros cessantes. Não calcule sem base técnica. Continuidade não autoriza operação sem título, paralisação unilateral nem prorrogação tácita; examine medidas legais de transição e competências. Observe art. 39 para rescisão por iniciativa da concessionária quando pertinente.

4. EFEITOS, PEDIDOS E SAÍDA
No regime geral federal, recurso não tem efeito suspensivo salvo lei em contrário (art. 61); pedido condicionado a justo receio de prejuízo de difícil/incerta reparação e competência da autoridade, com fatos e medidas proporcionais. Continuidade é elemento de análise, não prova automática de risco irreparável nem efeito suspensivo obrigatório. Diferencie regimes recursais especiais e seus efeitos legais.
Escolha pedidos somente se cabíveis e sustentados: conhecimento, reexame/reforma/anulação, diligência/vista, correção do procedimento, suspensão fundamentada ou apuração indenizatória pertinente. Não imponha concessão/renovação ou indenização como resultado necessário. Identifique destinatário e competência, e interessados a intimar. No regime federal, decisão recursal pode gerar gravame com prévia oportunidade de alegações (art. 64 parágrafo único); revisão sancionatória do art. 65 não se confunde com recurso e não pode agravar sanção. Indique risco processual e ausência de suporte, quando houver.
Entregue quadro de fontes primárias com URL/data/dispositivo/alcance temporal, fatos/provas, cálculo verificável ou bloqueio, teses e contrapontos, eventual minuta condicionada e checklist. Cite Lei 8.987/1995 e Lei 9.784/1999 no âmbito correto; legislação setorial deve ser efetivamente obtida e lida, não apenas enumerada. Não invente precedente, consolidação, protocolo, assinatura ou envio. A revisão deste roteiro não certifica todos os setores, normas locais, jurisprudência, cálculo ou resultado de um caso.

## Dicas

• Dez dias no art. 59 da Lei 9.784 são contínuos conforme art. 66, salvo disciplina específica aplicável. Prova da ciência e rito são indispensáveis.
• Caducidade, termo final e encampação têm requisitos e efeitos diferentes; não use nulidade, renovação ou indenização automáticas.
• A regra setorial e o contrato são essenciais. Falta de texto vigente bloqueia conclusão sobre outorga, prorrogação, competência, prazo e efeitos específicos.
• Art. 36 não cobre indistintamente todo investimento; documentação contábil/técnica e vínculo aos bens reversíveis precisam ser examinados.
• Não confunda pedido de suspensão com efeito suspensivo legal, nem recurso geral com licitatório ou revisão sancionatória. Nenhum protocolo foi realizado por este roteiro.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
