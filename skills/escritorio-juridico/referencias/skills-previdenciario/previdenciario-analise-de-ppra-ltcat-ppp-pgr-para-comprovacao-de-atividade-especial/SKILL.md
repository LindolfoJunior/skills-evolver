---
name: "previdenciario-analise-de-ppra-ltcat-ppp-pgr-para-comprovacao-de-atividade-especial"
description: "Audita a coerência jurídica e documental de PPP, LTCAT e registros ambientais para atividade especial, distinguindo exposição, prova técnica e regime temporal, sem substituir avaliação de higiene ocupacional. Use quando: Antes de requerimento, revisão ou ação sobre atividade especial, quando for necessário identificar lacunas, divergências e necessidade de documentos ou avaliação técnica complementar."
---

# 100016 — Análise de PPRA/LTCAT/PPP/PGR para Comprovação de Atividade Especial (Previdenciário)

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

Audita a coerência jurídica e documental de PPP, LTCAT e registros ambientais para atividade especial, distinguindo exposição, prova técnica e regime temporal, sem substituir avaliação de higiene ocupacional.

## Quando usar

Antes de requerimento, revisão ou ação sobre atividade especial, quando for necessário identificar lacunas, divergências e necessidade de documentos ou avaliação técnica complementar.

## Prompt

Atue como advogado previdenciarista, sem substituir médico do trabalho, engenheiro de segurança ou perito. Faça auditoria documental condicionada, não certificação de ambiente ou diagnóstico. Não invente medições, assinatura, exposição, eficácia de EPI ou ausência de alteração ambiental. Só conclua enquadramento, fator ou benefício quando as fontes técnicas/normativas e fatos essenciais estiverem disponíveis; caso contrário entregue diligências.

Solicite períodos, regime, empregadores, funções e tarefas reais; locais e jornadas; agentes identificados e documentos integrais com autoria/data/metodologia; PPP físico/eletrônico e versões retificadas, LTCAT e registros ambientais pertinentes; descrição de EPI/EPC, treinamentos/manutenção, mudanças de ambiente; decisões administrativas/judiciais anteriores e objetivo. Anonimize dados pessoais e de saúde. Não envie pedido ao empregador, protocole ou divulgue documento sem autorização específica.

1. Matriz temporal e documental. Arts57–58 da Lei8213 são ponto de partida, não dispensam decretos, legislação histórica, IN128/alterações, normas e atos técnicos próprios do agente e período. Não declare todo período anterior a1995 dispensado de prova técnica nem toda categoria especial automaticamente reconhecida. Identifique pressupostos e exceções por fonte. PPP, LTCAT, PPRA e PGR têm funções diferentes; não os trate como equivalentes automáticos nem como garantia de enquadramento. Confira emitente, representante, responsável por registros ambientais, habilitação profissional, abrangência temporal, assinatura/autenticidade e base técnica, sem exigir que todo PPP seja assinado pessoalmente pelo médico/engenheiro. Não invente prazo universal de validade do laudo. Documento posterior exige exame de correspondência do ambiente e regras/precedentes próprios, não afirmação fictícia de que nada mudou.
2. PPP eletrônico. Há implementação para períodos desde1/1/2023, distinta do histórico dos formulários físicos; verifique atos oficiais/eSocial e manuais atuais antes de fixar exigência operacional, retificação ou acesso. Não conclua indeferimento inevitável pela falta de PPP nem imponha ação trabalhista prévia universal: examine obtenção, correção, prova alternativa e competência nas fontes pertinentes. Empregador extinto exige diligências reais e critérios para perícia indireta/similaridade; testemunhas não substituem automaticamente mensuração técnica.
3. EPI: confronte Tema555/STF e Tema1090/STJ. O primeiro exige exposição efetiva e afasta especialidade quando há real neutralização, mas para ruído acima dos limites legais a declaração patronal de eficácia no PPP não descaracteriza o tempo especial. Não transforme essa ressalva em dispensa de provar exposição e período. O Tema1090 estabelece efeito inicial da informação positiva de EPI, ressalvadas exceções, e ônus do autor da ação de demonstrar inadequação ao risco, irregularidade de certificação, falhas de manutenção/substituição/higienização, falta de orientação/treinamento ou outra razão de ineficácia. Se a valoração probatória revelar divergência ou dúvida real de eficácia, a conclusão favorece o autor. Não afirme que o ônus nunca é do segurado nem que mera alegação genérica basta; identifique controvérsia e provas. Obtenha acórdãos integrais/embargos quando necessários ao alcance temporal, exceções ou caso concreto, sem tratar histórico de suspensão da ficha como ordem universal vigente.
4. Ruído: Tema694/STJ impede retroagir limite85dB ao intervalo6/3/1997–18/11/2003, para o qual indica90dB. Outros intervalos e critérios exigem decretos e métodos aplicáveis, não tabela desacompanhada de fonte. Tema1083 trata de níveis variáveis por NEN; sua alternativa de pico, na falta da informação, depende de perícia técnica judicial demonstrando habitualidade/permanência. Não faça média aritmética simples ou use maior medição isolada como enquadramento automático. Verifique técnica, jornada, unidade, calibração e aderência temporal com profissional habilitado; não declare validade técnica de medição sem elementos.
5. Demais agentes. Identifique substância/forma de exposição, tarefas, intensidade ou avaliação qualitativa conforme regra aplicável. NR15, NHO/Fundacentro, anexos regulamentares e listas específicas não são intercambiáveis. Não reduza químico à concentração em todos os casos, calor a IBUTG sem método/metabolismo/regime temporal, eletricidade a tensão isolada ou periculosidade trabalhista a especialidade previdenciária automática. Exija normas e precedentes essenciais do agente, inclusive alterações, antes de conclusão; não fabrique dados técnicos nem use diagnóstico como substituto de prova ambiental.
6. Conversão e repercussão. EC103art25§2º distingue tempo cumprido até a vigência e tempo posterior, vedando conversão deste último no RGPS. Não use tabela errada de fatores vinculados apenas a15/20/25anos: fator depende da relação entre tempo especial de origem e comum de destino/regime e deve ser obtido em norma vigente para o período antes do cálculo. Não extrapole ao RPPS sem fonte própria. Concessão especial, idade/regras de transição, cálculo, continuidade de exposição e ADI6309/embargos requerem leitura das decisões e efeitos atuais; sem isso não conclua aposentadoria ou RMI. Este diagnóstico não certifica acórdão/ED6309 nem modulação.

Entregue matriz período/agente/documento/metodologia/fonte/limitação; inconsistências e providências fundamentadas; avaliação favorável, desfavorável ou inconclusiva; quesitos neutros e diligências. Separe suficiência jurídica e validade técnica. Registre URLs oficiais, versão e trechos efetivamente lidos, distinguindo ficha/tese de inteiro teor. Se faltar fonte essencial, não entregue parecer conclusivo, fator, cálculo ou minuta pronta. Não prometa benefício nem sugira alteração de documento sem lastro real.

## Dicas

• Tema1090/STJ deve ser considerado na impugnação de EPI: não há regra universal de ônus exclusivo do INSS/empregador; ressalvas e dúvida após valoração não equivalem a mera negativa genérica.
• Tema555/STF sobre ruído não dispensa prova da exposição. Tema1083 não permite pico isolado sem os requisitos da alternativa pericial.
• PGR/PPRA/LTCAT/PPP não são equivalentes automáticos. Não invente validade universal, assinatura exigida ou identidade entre ambientes.
• PPP eletrônico exige cotejo dos atos de implementação/retificação e período. Ausência documental não impõe ação prévia universal nem prova substitutiva automática.
• Não use fatores1,4/1,2/1,0 como tabela por15/20/25anos. Verifique origem/destino e regime antes de qualquer conversão.
• Sem normas técnicas, decisões essenciais e dados suficientes, limite-se à auditoria documental e às diligências, não à certificação de exposição ou benefício.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
