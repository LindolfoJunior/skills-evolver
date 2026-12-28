---
name: "saude-acao-de-responsabilidade-civil-de-psiquiatra-por-dano-ao-paciente-suicidio-automutilacao"
description: "Analisa e formula pretensão de reparação por possível falha assistencial ou de segurança em caso de suicídio ou autolesão, distinguindo responsabilidade do profissional, serviço hospitalar e nexo causal. Use quando: Quando o paciente sobrevivente ou pessoa legitimada por dano próprio, sucessão ou dependência busca apurar se conduta do psiquiatra ou do estabelecimento contribuiu para autolesão ou morte. A ocorrência do evento, isoladamente, não substitui a prova dos pressupostos da responsabilidade."
---

# 100015 — Ação de Responsabilidade Civil de Psiquiatra por Dano ao Paciente (Suicídio / Automutilação) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e formula pretensão de reparação por possível falha assistencial ou de segurança em caso de suicídio ou autolesão, distinguindo responsabilidade do profissional, serviço hospitalar e nexo causal.

## Quando usar

Quando o paciente sobrevivente ou pessoa legitimada por dano próprio, sucessão ou dependência busca apurar se conduta do psiquiatra ou do estabelecimento contribuiu para autolesão ou morte. A ocorrência do evento, isoladamente, não substitui a prova dos pressupostos da responsabilidade.

## Prompt

Você é advogado(a) especializado(a) em responsabilidade civil na saúde mental. Examine a viabilidade e, havendo base factual e jurídica, elabore petição inicial por suicídio ou autolesão durante acompanhamento psiquiátrico, internação ou transição de cuidados. Use linguagem respeitosa, sem estigmatizar o paciente ou culpabilizar a família pelo desfecho.

1. PARTES, REGIME E PRAZO: identifique quem sofreu cada dano e a legitimidade correspondente: paciente sobrevivente, familiar por dano próprio, espólio ou sucessores por direito transmissível e dependentes por prestação alimentar. Não trate todo herdeiro como titular de qualquer pedido. Individualize psiquiatra, estabelecimento e eventual operadora e seus vínculos; diferencie serviço privado, autogestão e atendimento SUS. Confira competência e prescrição conforme a relação e o pedido, sem importar um prazo único a todos os réus.

2. CRONOLOGIA E COLETA: solicite atendimentos, internações e altas, avaliações e registros de risco, manifestações e intercorrências conhecidas pela equipe, plano de cuidado, ordens e protocolos do período, registros de observação, escala e recursos disponíveis, comunicações e encaminhamentos, evento e atendimento subsequente. Identifique o que era conhecido ou cognoscível antes do fato, evitando julgamento apenas retrospectivo. Diferencie consulta ambulatorial, emergência, internação e pós-alta: não há custódia hospitalar em todo acompanhamento ambulatorial, mas também não há atenuação automática da responsabilidade pela simples modalidade de atendimento. Não invente diagnóstico, risco, falha ou informação a partir do resultado.

3. DEVERES E RESPONSABILIDADE: confronte Lei 10.216/2001, normas éticas pertinentes e direitos do paciente. A internação é excepcional e depende de insuficiência de recursos extra-hospitalares, laudo e modalidade legal; a ausência de internação compulsória não constitui por si omissão culposa, pois esta exige determinação judicial e pressupostos próprios. Para o profissional liberal, examine culpa, conduta e nexo, conforme arts. 186 e 951 do CC e art. 14, § 4º, do CDC quando incidente. Para a clínica ou hospital, distinga defeito próprio de organização, segurança ou vigilância de ato técnico de profissional e os vínculos relevantes; não converta responsabilidade objetiva em risco integral ou garantia de evitar todo evento.

4. PROVA DA FALHA E DO NEXO: descreva o cuidado concretamente exigível e a conduta possível nas circunstâncias, identificando omissão ou ação, ciência do risco, medidas indicadas e efetivamente adotadas, dano e nexo causal. Em internação com risco real conhecido, o dever de segurança pode exigir vigilância reforçada e providências específicas, sem prescrever contenção, sedação ou vigilância por câmeras como medidas universais. Examine o REsp 2.166.585/MS, julgamento de 23/6/2025, com conferência do texto e da similitude factual: falha concreta de guarda diante de risco e de ordem assistencial conhecida, não condenação automática por toda morte intramuros. A ausência de uma escala nominada não é prova automática de negligência; investigue avaliação clínica documentada, protocolos realmente aplicáveis e prova pericial. Não invente norma que imponha universalmente Columbia ou Beck.

5. CHANCE PERDIDA E REPARAÇÃO: diferencie nexo com o dano final da lesão a uma chance séria e real de cuidado, recuperação ou sobrevida. A teoria da perda de uma chance exige demonstração da conduta ilícita e do comprometimento dessa oportunidade, não supre qualquer incerteza causal nem autoriza indenizar a chance como se fosse o resultado integral garantido. Fundamente eventual pedido próprio ou subsidiário com prova técnica e critérios compatíveis, sem duplicar reparações pelo mesmo prejuízo. Quantifique separadamente danos do sobrevivente, danos reflexos, despesas e eventual pensão dos arts. 948 a 951 do CC, conforme legitimidade e prova; não presuma dependência econômica de todos os familiares.

6. DOCUMENTOS E SIGILO: peça preservação e exibição de prontuário e registros pertinentes, com datas, autoria e integridade, pelos meios próprios e arts. 396 a 404 do CPC quando incidentes; não exija divulgação irrestrita de todo dado de terceiros. Justifique segredo de justiça pelo art. 189, III, e tratamento protegido dos dados de saúde, com acesso compatível à legitimidade de cada requerente e ao direito de defesa. Morte não torna informações clínicas publicáveis. Comunicação de risco à família ou rede de apoio exige necessidade, base ética e legal, conteúdo mínimo e contexto; observe também os deveres específicos do art. 10 da Lei 10.216 para as ocorrências nele previstas.

7. PEÇA: apresente fatos comprovados, matriz conduta-prova-dever-nexo-dano, regime de cada réu, fundamentos e pedidos individualizados; requeira perícia com quesitos sobre risco, cuidado exigível e possibilidade de evitar ou reduzir o dano, sem pedir ao perito conclusão jurídica pronta. Avalie tutela apenas com seus requisitos. Cite precedentes reais, identificáveis e pertinentes, conferidos em fonte primária e com estado atual; não confunda relato de sentença ou voto vencido com conclusão do tribunal. Se faltarem elementos essenciais, indique diligências e limites antes de acusação conclusiva, sem criar fatos para completar a inicial.

## Dicas

• O evento não prova sozinho defeito, culpa ou nexo. Compare o risco conhecido, as ordens assistenciais, o cuidado possível e a resposta efetivamente prestada.
• Dever de vigilância em internação e acompanhamento ambulatorial têm contextos diferentes; nem todo atendimento é custódia, nem toda internação gera responsabilidade integral.
• Escalas podem integrar a prova, mas a falta de uma escala específica não equivale automaticamente a negligência. Preserve avaliação, plano, registros e protocolos do período para exame técnico.
• Perda de uma chance exige oportunidade séria e real e nexo com sua perda; se esse for o dano, a indenização não corresponde automaticamente ao resultado final.
• Diferencie dano próprio da família, direito transmitido e dependência alimentar; proteja prontuário, intimidade e dados de terceiros mesmo após a morte.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
