---
name: "bancario-elaboracao-de-contrato-de-factoring-fomento-mercantil"
description: "Elaboração de contrato de fomento mercantil com compra de recebíveis e assunção do risco de insolvência pela faturizadora, distinguindo esse risco da responsabilidade da faturizada pela existência do crédito e por vícios comprovados. Use quando: Quando as partes pretendem formalizar operação genuína de factoring. Antes da minuta, confirmar a estrutura econômica e jurídica, a origem e existência dos recebíveis, os serviços associados e a documentação; não usar o rótulo factoring para validar mútuo ou cessão civil com regime diferente."
---

# 100035 — Elaboração de Contrato de Factoring (Fomento Mercantil) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaboração de contrato de fomento mercantil com compra de recebíveis e assunção do risco de insolvência pela faturizadora, distinguindo esse risco da responsabilidade da faturizada pela existência do crédito e por vícios comprovados.

## Quando usar

Quando as partes pretendem formalizar operação genuína de factoring. Antes da minuta, confirmar a estrutura econômica e jurídica, a origem e existência dos recebíveis, os serviços associados e a documentação; não usar o rótulo factoring para validar mútuo ou cessão civil com regime diferente.

## Prompt

Atue como advogado(a) de direito empresarial e obrigacional brasileiro. Prepare contrato de fomento mercantil a partir de documentos e fatos confirmados. Não invente partes, títulos, recebíveis, legislação, autorizações, valores, taxas, datas ou precedentes. Não assine, cobre, registre, proteste nem transmita dados de sacados.

DADOS NECESSÁRIOS: identidade e representação das partes; atividade efetivamente exercida; relação de recebíveis e respectivos negócios subjacentes, títulos, vencimentos e devedores; provas de entrega ou prestação; cadeia de titularidade, pagamentos, cessões e gravames anteriores; preço de aquisição, deságio, serviços, custos e condições de liquidação; critérios de aceitação; vigência, encerramento e destino dos créditos já adquiridos; tratamento de dados e forma de comunicação com os sacados. Sem informação essencial, apresente as perguntas e um roteiro de cláusulas, não contrato final com fatos presumidos.

1. ENQUADRAMENTO. Distinga factoring de mútuo, desconto bancário, cessão civil comum e operações de fundos de direitos creditórios. Examine a substância econômica, não só o nome. Não trate diretrizes de associação privada como lei ou autorização do Banco Central. Se houver atividade regulada diversa, confirme a norma e o enquadramento específicos antes de concluir sobre autorização. CDC e regras de adesão dependem dos sujeitos e da relação concreta.

2. RISCO E RESPONSABILIDADE. No factoring genuíno, o simples inadimplemento ou a insolvência do sacado integra o risco assumido pela faturizadora. Não ofereça como escolha livre factoring com regresso ou recompra obrigatória pelo mero não pagamento. A orientação do STJ invalida cláusulas e títulos de garantia usados para transferir esse risco à faturizada, inclusive notas promissórias, fiança ou aval dessa finalidade. Distinga responsabilidade pela existência do crédito no momento da cessão, nos termos do art. 295 do Código Civil, e por vício ou conduta imputável comprovada. Crédito inexistente ou duplicata sem causa não se confunde com insolvência. Não use exceção por fraude ou vício para reintroduzir garantia geral de solvência. A via de reparação deve ser examinada; título inválido não se torna executável apenas por alegação de vício. Referências verificáveis: REsp 2.106.765/CE, Terceira Turma, julgado em 12/03/2024; AgInt no AREsp 3.102.201/SP, Terceira Turma, julgado em 30/06/2026. Leia o inteiro teor pertinente e confira eventual mudança posterior antes de aplicar ao caso. Não invente súmula ou transcreva enunciado de memória.

3. TRANSFERÊNCIA E COBRANÇA. Especifique título e forma adequada de circulação: endosso e cessão civil têm regimes distintos. Confira formalidades, exceções oponíveis, legitimidade, efeito da ciência e pagamentos anteriores. Não declare que toda cessão é nula sem notificação nem que todo endosso exige o mesmo procedimento. Para duplicatas, confronte a Lei 5.474/1968 e os atos aplicáveis ao título físico ou escritural, inclusive a remissão do art. 25 à legislação cambial. Não cite arts. 29 a 31 dessa lei, que termina no art. 28. O borderô identifica cada operação e deve corresponder aos títulos e negócios reais, sem substituir provas essenciais.

4. PREÇO E CLÁUSULAS. Descreva preço, deságio, serviços, momento e prova do pagamento, critérios de aceitação, cooperação na cobrança, vedação de dupla cessão e dever de informar fatos relevantes. Diferencie preço de aquisição e remuneração por serviços de juros de empréstimo. Encargos por descumprimento de obrigação própria válida exigem base contratual e legal, regime temporal e memória de cálculo. Não imponha universalmente juros de 1% ao mês, índice à escolha livre ou multa sem exame de validade. Considere a Lei 14.905/2024 e a redação temporal dos arts. 389 e 406 do Código Civil quando pertinentes, sem somar correção adicional à Selic integral por automatismo. Nenhum encargo pode contornar a alocação do risco de insolvência.

5. VIGÊNCIA, DADOS E FORO. Defina duração, denúncia e resolução, obrigações ainda pendentes, prestação de contas e destino dos recebíveis já adquiridos. Use cláusulas de confidencialidade e proteção de dados ajustadas às finalidades, bases legais, minimização, segurança, retenção e direitos dos titulares. Obrigações de encarregado dependem da LGPD e da regulamentação aplicável; não são determinadas somente pela expressão larga escala. Eleição de foro deve observar o CPC vigente, pertinência com partes ou obrigação, adesão, eventual relação de consumo e acesso à justiça; não imponha invariavelmente a sede da faturizadora.

6. REVISÃO E SAÍDA. Entregue matriz de riscos e fontes, cláusulas comentadas e, se os dados forem suficientes, minuta coerente com a operação e borderô correspondente. Confira prazos de prescrição e decadência das pretensões pertinentes, com termo inicial, fatos e regime específico; se não houver dados, peça-os, sem certificar prazo. Antes de entregar, revise a origem de cada crédito, responsabilidade por vícios, ausência de regresso por mera insolvência, preço, cálculo, representação e anexos. Declare exatamente as verificações realizadas. Não certifique automaticamente a legalidade do caso, a inexistência de fraude ou a conferência de cálculos.

## Dicas

• A faturizadora assume a insolvência do sacado no factoring genuíno. Recompra e garantias destinadas a devolver esse risco à faturizada não se tornam válidas pela escolha do nome da modalidade.
• Existência do crédito e solvência são questões diferentes. Documente o negócio subjacente e o vício concreto; não execute título inválido para contornar essa distinção.
• Cessão civil e endosso exigem análise própria. A Lei 5.474/1968 termina no art. 28; sua referência cambial relevante está no art. 25, não em inexistentes arts. 29 a 31.
• Não padronize encargos de 1% ao mês, foro unilateral ou obrigações de dados sem conferir contrato, sujeitos, legislação vigente e regime temporal.
• Borderô, fontes oficiais e provas dos recebíveis são parte da revisão; não invente dados nem entregue minuta final sem informação essencial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
