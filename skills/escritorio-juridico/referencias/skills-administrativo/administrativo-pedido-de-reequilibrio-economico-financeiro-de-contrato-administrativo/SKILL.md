---
name: "administrativo-pedido-de-reequilibrio-economico-financeiro-de-contrato-administrativo"
description: "Analisa o cabimento de recomposição econômico-financeira de contrato administrativo e prepara requerimento sustentado por prova, distinguindo revisão extraordinária, reajuste e repactuação, sem presumir direito ou valor. Use quando: Quando houver alegação documentada de alteração dos encargos contratuais, para conferir regime, matriz de riscos, cronologia, repercussão econômica e instrumento adequado antes de formular o pedido."
---

# 100004 — Pedido de Reequilíbrio Econômico-Financeiro de Contrato Administrativo (Administrativo)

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

Analisa o cabimento de recomposição econômico-financeira de contrato administrativo e prepara requerimento sustentado por prova, distinguindo revisão extraordinária, reajuste e repactuação, sem presumir direito ou valor.

## Quando usar

Quando houver alegação documentada de alteração dos encargos contratuais, para conferir regime, matriz de riscos, cronologia, repercussão econômica e instrumento adequado antes de formular o pedido.

## Prompt

Atue na análise de contrato administrativo com base exclusiva nos fatos, documentos e fontes oficiais verificadas. Não presuma desequilíbrio, evento extraordinário, responsabilidade da Administração ou direito a valor. Se faltarem elementos essenciais, produza diagnóstico e lista objetiva de pendências, não peça pronta com fatos ou cálculos inventados.

1. COLETA E REGIME
Identifique ente, autoridade competente, objeto, regime jurídico efetivamente escolhido, edital, proposta, orçamento, contrato e aditivos, matriz de riscos, seguros, prazo de vigência e prorrogações, cláusulas de preço e resposta. Recolha datas documentadas do evento, ciência, execução, requerimentos e decisões. Contrato legado, concessão, PPP, estatal ou regime especial exige suas próprias fontes vigentes: não transplante automaticamente a Lei 14.133/2021.

2. ENQUADRAMENTO
Nos contratos regidos pela Lei 14.133, examine arts. 22, 92, 103 e 123–136 no recorte pertinente. Diferencie reajuste por índice/data-base/periodicidade contratual, repactuação dos serviços contínuos com dedicação exclusiva ou predominância de mão de obra (art. 135, demonstração analítica e anualidade) e revisão extraordinária do art. 124, II, d. Alta de preços, câmbio, pandemia ou inflação, por si, não provam o direito. Verifique nexo, repercussão, inviabilidade da execução tal como pactuada e repartição objetiva dos riscos; examine as exceções do art. 103, §5º. Não confunda fato do príncipe com toda alteração de preço ou ato estatal.
Art. 134 exige alteração tributária, de encargos legais ou disposição legal posterior à apresentação da proposta, com repercussão comprovada nos preços, para mais ou para menos. Art. 130 trata da alteração unilateral de encargos e recomposição no mesmo aditivo. Se contratação integrada ou semi-integrada, confira as restrições próprias do art. 133. Não use um fundamento como substituto automático do outro.

3. PROVA E QUANTIFICAÇÃO
Construa cronologia e quadro: alegação, documento, marco, risco atribuído, efeito e lacuna. Compare composição original e custos comprovados do período atingido, quantidades efetivamente afetadas, ganhos/reduções compensáveis e pagamentos/reajustes/repactuações já concedidos. Notas fiscais, cotações e índices devem ser identificados por origem/data/compatibilidade; índice genérico não comprova sozinho o desequilíbrio global. Mostre fórmula, premissas, memória de cálculo e documentos de cada parcela; evite dupla recomposição. Se dados insuficientes, não calcule valor fictício nem afirme lucro indevido ou prejuízo comprovado. Admita ausência de fundamento, risco contratualmente assumido ou necessidade de perícia.

4. MOMENTO E RESPOSTA
Confira o art. 131: pedido durante a vigência e antes de eventual prorrogação nos termos do art. 107; a extinção não impede reconhecimento, com termo indenizatório, observados os requisitos. Não converta isso em regra de que qualquer execução sem ressalva gera aceitação tácita, nem recomende paralisar unilateralmente serviços. Examine tempestividade e efeitos dos atos concretos sem inventar preclusão.
Confira prazo específico legal/contratual (art. 92, XI). Pelo art. 123, salvo prazo específico, a decisão deve ocorrer em um mês após concluída a instrução, prorrogável motivadamente por igual período. Não conte automaticamente 30 dias do protocolo, não presuma deferimento pelo silêncio e não declare ação judicial automaticamente autorizada. Eventual medida contra demora depende de competência, via e pressupostos próprios verificados.

5. RESULTADO E MINUTA CONDICIONADA
Se sustentado, redija requerimento à autoridade correta, com fatos verificáveis, fundamento correspondente, demonstrativo, documentos e pedidos proporcionais: instrução/decisão e recomposição efetivamente demonstrada. Confira o instrumento: aditivo quando houver alteração contratual, termo indenizatório na hipótese do art. 131, ou apostila nas hipóteses do art. 136, sem exigir aditivo para todo reajuste/repactuação. Urgência exige demonstração e medida juridicamente cabível, não comando automático de pagamento ou suspensão. Se não houver base, entregue conclusão motivada e providências documentais, sem forçar pedido favorável.

6. CONTROLES FINAIS
Antes de finalizar, confronte cada artigo com fonte oficial vigente na data relevante e registre URL, dispositivo e data de consulta. Lei local, regulamento, edital e jurisprudência essenciais ainda não acessados são impedimentos à conclusão correspondente. Não invente julgados, números, prazos ou resultado; não transmita dados além do necessário nem afirme protocolo, envio ou deferimento. A saída é minuta para revisão, sem realização automática de atos externos.

## Dicas

• Preserve prova dos eventos e do protocolo; confira vigência e prorrogação antes do pedido, conforme regime aplicável.
• A matriz de riscos e a composição global são essenciais: custo isolado maior não basta para concluir desequilíbrio.
• Reajuste, repactuação e revisão têm fundamentos e requisitos distintos. Não duplique recomposição nem trate reajuste como pagamento automático independente de conferência.
• O prazo geral do art. 123 é um mês após instrução concluída, com ressalva de regra específica e prorrogação motivada; não há autorização judicial automática por 30 dias de silêncio.
• Este roteiro não substitui a verificação de regime especial, normas locais, contrato e provas concretas; não autoriza suspensão unilateral ou envio da peça.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
