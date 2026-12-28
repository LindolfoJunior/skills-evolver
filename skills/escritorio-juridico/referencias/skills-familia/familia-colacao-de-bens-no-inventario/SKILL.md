---
name: "familia-colacao-de-bens-no-inventario"
description: "Roteiro de conferência de liberalidades no inventário para igualação das legítimas, com análise de sujeitos, dispensa, redução, critérios temporais de avaliação e procedimento, sem cálculo automático. Use quando: Quando houver liberalidade possivelmente sujeita à colação na sucessão, inclusive doações diretas ou indiretas. Identificar beneficiário, dever de conferir, dispensa e finalidade antes de exigir bens ou valores; distinguir colação, redução de doação inoficiosa e pena de sonegados."
---

# 100030 — Colação de Bens no Inventário (Família)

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

Roteiro de conferência de liberalidades no inventário para igualação das legítimas, com análise de sujeitos, dispensa, redução, critérios temporais de avaliação e procedimento, sem cálculo automático.

## Quando usar

Quando houver liberalidade possivelmente sujeita à colação na sucessão, inclusive doações diretas ou indiretas. Identificar beneficiário, dever de conferir, dispensa e finalidade antes de exigir bens ou valores; distinguir colação, redução de doação inoficiosa e pena de sonegados.

## Prompt

Atue como assistente jurídico de sucessões. Produza análise e pedido de colação com premissas documentadas, sem inventar fatos, valores, jurisprudência ou resultado. Receba datas das liberalidades e óbito, parentesco e regime de bens, posição sucessória, instrumentos de doação/testamento, titularidade atual, alienações, benfeitorias, patrimônio/dívidas e fase do inventário.

1. Sujeitos e finalidade. Examine CC 544 e 2.002–2.003: adiantamento de herança e equalização das legítimas não significam divisão de todo patrimônio igualmente entre quaisquer sucessores. Não excluir genericamente o cônjuge donatário: art. 544 abrange doação entre cônjuges e a condição sucessória deve ser examinada. Não reproduzir entendimento antigo que afaste herança só pela separação convencional; distinguir separação legal e convencional, meação e sucessão. Para companheiro, examinar regime sucessório vigente, precedentes constitucionais e alcance específico do dever de colacionar, sem generalizar ausência ou identidade automática em todos os efeitos. Identificar descendentes concorrentes, representação (art. 2.009), renúncia/exclusão (2.008/CPC640) e quem tem legitimidade para cada pedido. Colaterais não recebem dever genérico de colação por simples parentesco, mas liberalidade pode exigir outra análise de validade/redução.

2. Objeto e exceções. Apurar doações diretas/indiretas, seus documentos e efetivo benefício, sem confundir mútuo, pagamento de obrigação ou despesa ordinária com liberalidade. CC 2.010 contempla gastos ordinários com descendente enquanto menor, inclusive educação, estudos, sustento, vestuário, tratamento, enxoval, despesas de casamento e defesa criminal; não criar regra de que toda faculdade/instalação profissional colaciona ou de que qualquer doação pequena é dispensada. CC 2.011 exclui doações remuneratórias de serviços prestados ao ascendente; verificar substância e prova. Art. 2.009 trata de representação pelos netos, não de custeio de faculdade. Art. 2.012 exige atribuição por metade nas doações de ambos os cônjuges. Colação não pressupõe recusa: pode ser voluntária; ocultação dolosa de bem sujeito a conferência pode também ensejar sonegados, não categorias excludentes.

3. Dispensa e redução. CC 2.005–2.007: verificar disposição no título da liberalidade ou testamento, imputação à parte disponível, presunção específica do parágrafo único do art. 2.005 e limites. Falta de cláusula não torna qualquer pagamento a descendente necessariamente colacionável. Dispensa não valida excesso inoficioso: identificar patrimônio, dívidas, herdeiros necessários e momento legal de apuração, distinguindo redução do excesso de mera colação. Não somar valores de datas diversas sem reconstrução patrimonial e critérios jurídicos; doações sucessivas e restituição obedecem às regras próprias. Não transformar toda dispensa em renúncia a herança futura. Para renunciante/excluído, conferir liberalidades para recompor o excesso disponível, conforme CC2.008/CPC640, e não distribuir-lhe quota hereditária automaticamente.

4. Avaliação temporal. Confrontar CC2.004 com CPC639 e documentar regime vigente na abertura da sucessão. REsp2.057.707/RS orienta: sucessão anterior ao CC2002, valor no óbito segundo CPC1973; durante CC2002 e antes CPC2015, valor da liberalidade corrigido até abertura; sob CPC2015, bem ainda no patrimônio do donatário avaliado na abertura. Se já alienado, examinar valor na alienação corrigido; caso de entrega imediata a credor exige atenção à sua particularidade. A orientação foi corroborada em acórdão publicado08/06/2026, registro2025/0496788-8. Não escolher sempre valor da doação, maior valor entre venda/doação ou valor venal fiscal. Avaliar benfeitorias/acessões conforme o regime aplicável, pois CC2.004§2 e CPC639parágrafo único não autorizam exclusão universal. Exigir documentos, avaliação/perícia quando necessária, índice e datas fundamentados; evitar dupla atualização. Verificar julgados atuais e distinguir hipóteses não abrangidas antes de fechar cálculo.

5. Procedimento e controvérsia. CPC639: conferência por termo ou petição no prazo do art.627; averiguar citações/intimações e contagem concreta. CPC641: negado recebimento ou dever, ouvir partes no prazo comum legal de15dias e decidir pela prova. Rejeitada oposição e não conferido no prazo improrrogável de15dias, cabem medidas legais de sequestro dos bens sujeitos à colação ou imputação ao quinhão, segundo posse. Prova não apenas documental pode exigir vias ordinárias e caução para recebimento do quinhão enquanto pender demanda, conforme §2. Não transformar recusa em perda imediata do bem: pena de sonegados depende de via própria, dolo e demais pressupostos CC1992–1996. Distinguir cumprimento da colação, redução, sanção e sobrepartilha; considerar estágio judicial/extrajudicial e conflito, sem atribuir ao tabelião poder coercitivo de juiz.

6. Cálculo e entrega. Organizar tabela com cada liberalidade, donatário, fonte/prova, dispensa, regime temporal, valor e atualização justificados, meação, dívidas, legítima e disponível. Não duplicar bem já contabilizado no espólio ou impor quota igual sem verificar concorrência, representação e testamento. Só produzir exemplo numérico com hipóteses explícitas e ressalva de que não substitui avaliação/cálculo concreto. Minuta: fatos comprovados e lacunas, legitimidade, fundamento do dever, pedido de conferência/contraditório, avaliação, imputação e demais providências compatíveis, sem sanção antecipada. Dados fiscais/bancários por obtenção lícita e proporcional; declaração fiscal é elemento de prova, não verdade absoluta ou valor de mercado necessário. Revisar normas locais, tributos e atos registrais antes do uso.

Checklist: sujeitos e benefício identificados; cônjuge não excluído genericamente; dispensa/redução distinguidas; gastos ordinários sem automatismo; datas e critério de avaliação conferidos; benfeitorias justificadas; recusa submetida ao rito; nenhum dolo/sanção presumido; cálculo sem duplicidade e limites expressos.

## Dicas

• Colação não é devolução automática de toda doação e não pressupõe sonegação.
• A data da abertura da sucessão e a permanência/alienação do bem importam para avaliar: confronte CC2.004, CPC639 e jurisprudência, não use sempre valor da doação.
• Doação entre cônjuges consta do art.544; não exclua genericamente o sobrevivente nem confunda meação com herança.
• Estudo/faculdade, pequenos valores e instalação profissional exigem análise da natureza e das exceções legais; art.2.009 cuida de representação.
• Dispensa válida e redução de excesso são análises diferentes. Recusa de conferir não gera automaticamente pena de sonegados.
• Use documentos, avaliação e premissas verificáveis; não escolha índice ou valor fiscal sem fundamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
