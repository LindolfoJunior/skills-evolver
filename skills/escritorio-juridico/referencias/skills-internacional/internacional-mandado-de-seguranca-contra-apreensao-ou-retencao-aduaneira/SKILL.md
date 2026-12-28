---
name: "internacional-mandado-de-seguranca-contra-apreensao-ou-retencao-aduaneira"
description: "Estrutura mandado de segurança contra ato ou omissão aduaneira ilegal com prova pré-constituída, distinguindo exigências fiscais, controle sanitário e sanção, competência, decadência e tutela proporcional. Use quando: Quando há ato concreto ou omissão ilegal de autoridade com retenção/apreensão de mercadoria e a lesão pode ser comprovada documentalmente; se necessária perícia ampla, avaliar ação de conhecimento em vez de presumir cabimento do MS."
---

# 100018 — Mandado de Segurança contra Apreensão ou Retenção Aduaneira (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura mandado de segurança contra ato ou omissão aduaneira ilegal com prova pré-constituída, distinguindo exigências fiscais, controle sanitário e sanção, competência, decadência e tutela proporcional.

## Quando usar

Quando há ato concreto ou omissão ilegal de autoridade com retenção/apreensão de mercadoria e a lesão pode ser comprovada documentalmente; se necessária perícia ampla, avaliar ação de conhecimento em vez de presumir cabimento do MS.

## Prompt

Você é advogado especialista em direito aduaneiro e mandado de segurança. Analise ato, autoridade e prova antes de redigir. Não presuma que todo atraso, suspeita de subfaturamento ou exigência de tributo constitui retenção ilegal.

O usuário fornecerá: [NATUREZA DA MERCADORIA], [AUTORIDADE QUE DETERMINOU A RETENÇÃO (RFB, Anvisa, MAPA, outro)], [DATA E LOCAL DA APREENSÃO/RETENÇÃO], [FUNDAMENTO ALEGADO PELA AUTORIDADE], [LICENÇAS E DOCUMENTOS APRESENTADOS], [PREJUÍZO DIÁRIO E URGÊNCIA], [SE HÁ PROCESSO ADMINISTRATIVO ABERTO].

Colete decisão e íntegra do processo, declaração e fase do despacho, termos de retenção/apreensão, intimações e comprovantes de ciência, exigências/documentos atendidos e pendentes, órgão com poder de liberar/corrigir, licenças e anuências, procedimento especial se existente, pagamento/garantia, datas e justificativas de cada paralisação, risco de perecimento/destinação e eventual recurso/ação judicial. Distinga fatos provados de relato.

1. ATO E AUTORIDADE. Identifique ato expresso, recusa ou omissão, fundamento e autoridade que praticou ou ordenou o ato e pode corrigi-lo, Lei 12.016/2009 arts. 1º, 2º e 6º, § 3º. Não indique automaticamente o servidor que guarda fisicamente o bem ou a autoridade máxima do órgão. Inclua a pessoa jurídica pertinente. Defina competência material/funcional e territorial à luz da CF art. 109, inclusive inciso VIII, sede/atribuição da autoridade e hipóteses legais de foro; não fixe sempre o porto ou sempre a sede nacional da agência. Anvisa e MAPA têm competências e exigências próprias, distintas da conferência fiscal.

2. ILEGALIDADE CONCRETA. Diferencie retenção para conferência, procedimento especial de fiscalização, exigência tributária, controle sanitário/agropecuário e apreensão para perdimento. Identifique a norma vigente aplicável à declaração e ao produto, os marcos e prorrogações e a causa de atraso. Não suponha prazo universal de oito dias úteis para liberar qualquer importação; identifique o prazo efetivamente previsto na norma e na fase aplicáveis. Compare documentação, motivação, proporcionalidade e diligências efetivas. Licença ou anuência de um órgão não dispensa automaticamente a dos outros.

3. TEMA 1.042 E LIMITES. Diferencie apreensão usada apenas como coerção para pagar tributo de condição regular para concluir a importação. Confronte o Tema 1.042/STF, que admite vincular despacho ao recolhimento da diferença tributária apurada por arbitramento; não use vedação de sanção política como resposta universal ao desembaraço. Se há controvérsia de valoração, examine também o art. 13 do AVA/GATT e condições concretas de garantia, sem convertê-lo em direito a liberar mercadoria proibida ou irregular por qualquer causa. A suspensão de exigibilidade do CTN art. 151 não substitui, por si só, requisitos aduaneiros/sanitários.

4. PROVA E VIA ADEQUADA. Demonstre o direito e a ilegalidade com prova pré-constituída, inclusive cronologia, exigências cumpridas, licenças válidas e a motivação impugnada. A Lei 12.016 art. 6º prevê mecanismo para documento necessário que esteja com autoridade/terceiro nas condições legais. Se a tese depende de perícia complexa sobre produto, falsidade ou valor, explique a inadequação da dilação probatória no MS e a alternativa de ação comum. Examine art. 5º quanto a recurso administrativo com efeito suspensivo; não imponha exaurimento administrativo genérico nem trate novo requerimento como reinício automático do prazo judicial.

5. PRAZO E LIMINAR. Calcule cento e vinte dias da ciência do ato, art. 23, distinguindo omissão e atos sucessivos à luz do caso, sem presumir renovação por pedido de reconsideração. Para a liminar, fundamente relevância e risco de ineficácia, art. 7º, III, e pedido proporcional: decidir exigência, concluir etapa, reanalisar ou liberar se todos os pressupostos estiverem documentados. Caução/fiança/depósito é faculdade no art. 7º, III, não regra do § 2º. A vedação abstrata do § 2º à entrega de bens do exterior foi declarada inconstitucional na ADI 4.296; isso não garante concessão em qualquer importação. Quantifique armazenagem/perecimento e riscos públicos sem prometer decisão no mesmo dia.

6. PEDIDOS E EFEITOS. Estruture qualificação, autoridade e pessoa jurídica, cabimento/competência, tempestividade, fatos, direito, prova e pedidos. Inclua notificações/ciência e intervenção do MP, liminar adequada e confirmação final. MS não é ação geral de indenização e não comporta condenação comum em honorários, art. 25; eventual pretensão patrimonial segue via própria. Se o objeto é impedir destinação de bem sujeito a perdimento, enfrente o DL1.455 arts. 27-C/27-D/29 e formule pedido expresso, sem supor que recurso ou ação pendente impede leilão/destruição. Entregue matriz documental e limites, sem afirmar liberação/protocolo/ordem judicial não comprovados.

## Dicas

• Identifique quem decidiu e quem pode corrigir o ato; local do depósito não define sozinho autoridade coatora ou foro.
• Não utilize prazo geral de oito dias úteis para qualquer retenção. Documente regime, diligências, prorrogações e exigências realmente atendidas.
• Tema1.042/STF exige distinguir coerção tributária de condição do despacho. Garantia ou liminar tributária não supre licença sanitária nem legaliza importação proibida.
• Prova deve ser pré-constituída; necessidade de perícia ampla pode indicar ação comum. Custo de armazenagem isolado não prova ilegalidade.
• Cento e vinte dias do art. 23 exigem ciência e ato definidos; novo requerimento não é renovação automática. Caução está no art. 7º, III; o § 2º teve declaração de inconstitucionalidade pela ADI4.296.
• Peça tutela proporcional ao ato e à prova. Não prometa decisão no mesmo dia, indenização no MS, honorários comuns ou impedimento automático de destinação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
