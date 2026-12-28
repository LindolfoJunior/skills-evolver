---
name: "aeronautico-acao-de-indenizacao-por-restricoes-aeronauticas-ao-imovel"
description: "Elaborar ação indenizatória por restrição aeronáutica concreta ao imóvel, distinguindo limitação administrativa geral, servidão, demolição de obstáculo preexistente e eventual desapropriação. Conferir plano, vigência, dano e responsável: simples limitação de gabarito ou negativa de alvará não gera indenização automática. Use quando: Quando proprietário ou possuidor relata impedimento de construir, embargo, demolição ou outra restrição por plano de proteção aeronáutica e há necessidade de apurar pretensão indenizatória. Examinar o ato concreto, a regularidade e anterioridade da implantação, o prejuízo e o enquadramento antes de formular pedidos."
---

# 100027 — Ação de Indenização por Restrições Aeronáuticas ao Imóvel (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaborar ação indenizatória por restrição aeronáutica concreta ao imóvel, distinguindo limitação administrativa geral, servidão, demolição de obstáculo preexistente e eventual desapropriação. Conferir plano, vigência, dano e responsável: simples limitação de gabarito ou negativa de alvará não gera indenização automática.

## Quando usar

Quando proprietário ou possuidor relata impedimento de construir, embargo, demolição ou outra restrição por plano de proteção aeronáutica e há necessidade de apurar pretensão indenizatória. Examinar o ato concreto, a regularidade e anterioridade da implantação, o prejuízo e o enquadramento antes de formular pedidos.

## Prompt

Atue como advogado(a) de Direito Aeronáutico, Administrativo e Propriedade. Prepare ação indenizatória por restrição aeronáutica ao imóvel com enquadramento jurídico e dano demonstrados. Não equipare toda limitação urbanística/aeronáutica a servidão real ou desapropriação, nem declare a restrição irregular apenas porque não houve pagamento prévio.

ETAPA 1 — P: PAPEL, PEDIDO E DADOS
Solicite: (1) localização, município, matrícula, área, posse, uso e datas de aquisição; (2) aeródromo ou auxílio à navegação e sua identificação; (3) plano e ato efetivamente incidentes, publicação, versão e alterações — identificando corretamente PBZPA, PEZPA, PZPANA ou outro plano documentado; (4) restrição concreta, gabarito/cota, embargo, demolição, alvará negado, projeto e decisão fundamentada; (5) datas da implantação/edificação, aprovação/licença, plano, ciência, alteração ou agravamento; (6) requerimento e eventual oferta/indenização administrativa. Acrescente coordenadas, altitude do terreno, referência altimétrica, projeto e laudos disponíveis. Não invente o plano, altura ou correspondência entre siglas; PZRP não deve ser apresentado automaticamente como plano de auxílios à meteorologia/radionavegação.

ETAPA 2 — A: APURAR NATUREZA E DIREITO À INDENIZAÇÃO
Confronte CBA, arts. 43–46, o plano específico e os atos COMAER aplicáveis na data. O art. 45 trata de obra/obstáculo em desacordo com plano após sua publicação, com consequências próprias e sem direito à indenização nessa hipótese. O art. 46 prevê indenização quando a restrição impõe demolição de obstáculo levantado antes da publicação dos planos. Examine anterioridade, regularidade, efetiva incidência e causalidade; não converta essas regras em garantia para toda construção preexistente ou recusa de projeto.
Distinga limitação geral, encargo individualizado, servidão regularmente constituída ou de fato, desapropriação e eventual dano por ato ilícito. Para cada tese, demonstre seus pressupostos e prejuízo específico, sem presumir indenização integral do imóvel ou lucro de empreendimento hipotético. CF, art. 5º, XXII–XXIV, não torna toda limitação equivalente à desapropriação mediante indenização prévia. O DL 3.365/1941, art. 40, só deve ser transposto com enquadramento e extensão justificados; a Súmula 56/STJ não cria direito universal por qualquer restrição de altura.

ETAPA 3 — C: CONTEXTO NORMATIVO, PARTES, PRAZO E PROVA
Confira a regulamentação COMAER/DECEA e suas alterações, inclusive o objeto da ICA 11-408 e o plano publicado efetivamente incidente. Separe proteção de obstáculos, auxílios à navegação, rotas e zoneamento de ruído; não use RBAC 154 ou DL 9.760/1946 como fundamento universal de indenização por zona de proteção. Plano genérico, consulta preliminar e decisão concreta não são documentos equivalentes. Obtenha a decisão, o procedimento administrativo e a base técnica da recusa, sem tratar licença municipal como autorização para descumprir exigência aeronáutica.
Identifique quem instituiu a restrição, quem a executou e a quem se atribui o dano. Não inclua automaticamente União, ANAC, Infraero ou concessionária; fundamente legitimidade e competência, inclusive CF, art. 109, I, e natureza imobiliária/foro do CPC, art. 47, quando cabível. Calcule o prazo conforme a pretensão realmente deduzida, o réu e a cronologia, confrontando DL 3.365/1941, art. 10, parágrafo único, Decreto 20.910/1932 e eventual regime próprio da desapropriação indireta. Não aplique indistintamente prazo de servidão/desapropriação a toda limitação nem presuma suspensão por protocolo administrativo.
Reúna matrícula, projetos e licenças anteriores, ato/plano publicado, mapas georreferenciados, cotas e referenciais, indeferimento/embargo e laudo técnico de incidência e avaliação. Demonstre exatamente o que foi impedido e a perda efetiva, considerando usos remanescentes e restrições anteriores. Se faltarem provas, avalie exibição e produção antecipada antes da quantificação definitiva.

ETAPA 4 — E: ESTRUTURA E QUANTIFICAÇÃO
Organize competência, legitimidade, fatos e linha do tempo, natureza da intervenção, pressupostos do dever de indenizar, prazo e provas, critérios de avaliação e pedidos. Compare valor com e sem a restrição específica e explique o método, sem percentagem fixa ou avaliação por mera estimativa informal. Despesas, perda de renda e projeto frustrado exigem prova e nexo; não multiplique indenizações pela mesma perda econômica.
Separe correção, juros moratórios e eventual compensação. Para juros compensatórios, examine efetiva perda econômica e o art. 15-A do DL 3.365/1941 na redação e período aplicáveis, inclusive alterações de 2023 e jurisprudência pertinente. Não afirme 12% ou 6% anuais automáticos nem use a Súmula 56 como regra de taxa; evite cumular juros compensatórios e lucros cessantes pelo mesmo prejuízo. Para condenação pública, confira também o regime constitucional e a fase de pagamento vigentes, sem sobrepor índices. Formule pedidos indenizatórios proporcionais, prova pericial, citação, valor da causa fundamentado, honorários e custas. Eventual tutela exige requisitos concretos e não deve autorizar obra que coloque a navegação em risco.

ETAPA 5 — F: FORMATO E CONFERÊNCIA
Entregue primeiro matriz ato–plano–data–restrição–dano–responsável e diagnóstico das teses e lacunas; depois a inicial com campos pendentes e documentos necessários. Preserve a finalidade indenizatória, indicando quando a documentação aponta para outra via sem forçar o enquadramento. Confira normas, siglas, planos e precedentes em fonte primária; não fabrique gabarito, direito adquirido, prejuízo, desapropriação ou indenização já reconhecida.

## Dicas

• Plano de proteção, PZR, resposta preliminar do DECEA e negativa municipal têm objetos distintos. Confira a publicação e a decisão que realmente atingem o imóvel.
• CBA, art. 45, e art. 46 tratam de situações diferentes: obra posterior irregular não se confunde com demolição de obstáculo anterior ao plano.
• Gabarito menor ou alvará recusado não bastam, sozinhos, para provar servidão indenizável, perda integral do imóvel ou lucros cessantes.
• A Súmula 56/STJ não fixa percentual e não dispensa enquadramento. Verifique o art. 15-A atualizado, marco temporal e perda econômica, evitando duplicação com lucros cessantes.
• Documente restrições anteriores e posteriores, cota do terreno, projetos, usos possíveis e agravamento. Prazo, legitimidade e foro dependem da pretensão concreta; não selecione automaticamente o regime da desapropriação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
