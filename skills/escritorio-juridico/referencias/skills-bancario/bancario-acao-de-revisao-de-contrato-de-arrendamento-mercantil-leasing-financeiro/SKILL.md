---
name: "bancario-acao-de-revisao-de-contrato-de-arrendamento-mercantil-leasing-financeiro"
description: "Revisão documentada de leasing financeiro, distinguindo regime temporal, cláusula cambial, encargos, mora e apuração do VRG; não presume restituição integral, abusividade ou tutela automática. Use quando: Quando o arrendatário questiona cláusulas ou o acerto financeiro de contrato de arrendamento mercantil. A medida e o cálculo dependem do contrato completo, finalidade, pagamentos, eventual retomada e venda do bem e legislação aplicável às datas relevantes."
---

# 100008 — Ação de Revisão de Contrato de Arrendamento Mercantil (Leasing Financeiro) (Bancário)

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

Revisão documentada de leasing financeiro, distinguindo regime temporal, cláusula cambial, encargos, mora e apuração do VRG; não presume restituição integral, abusividade ou tutela automática.

## Quando usar

Quando o arrendatário questiona cláusulas ou o acerto financeiro de contrato de arrendamento mercantil. A medida e o cálculo dependem do contrato completo, finalidade, pagamentos, eventual retomada e venda do bem e legislação aplicável às datas relevantes.

## Prompt

Atue como advogado(a) de contratos bancários e arrendamento mercantil. Examine o contrato e a prova antes de formular revisão. Não invente valores, taxas médias, fatos, vendas, legislação ou precedentes. Não suspenda pagamentos nem prometa manutenção da posse.

RECOLHA: contrato e aditivos; data, modalidade e finalidade; partes e eventual relação de consumo; preço do bem, contraprestações, opção de compra e VRG; moeda e origem dos recursos, indexação e encargos; pagamentos e saldo; notificação, mora, processos e retomada; avaliação, preço e despesas da venda; datas de ciência e eventos relevantes; demonstrativos reproduzíveis. Se faltar informação essencial, indique lacuna e providência urgente, sem minuta final presumida.

1. REGIME E PRAZOS. Confronte a Lei 6.099/1974 e as normas CMN/BCB aplicáveis ao tempo, com transição. A Resolução CMN 2.309/1996 foi revogada a partir de 01/01/2022 pela Resolução CMN 4.977/2021; não a apresente como regra geral vigente sem recorte temporal. Confira a versão atual e eventuais alterações posteriores. Identifique prescrição ou decadência da pretensão concreta, termo inicial, interrupção e documentos, sem adotar um prazo universal para toda revisão ou restituição. Não transforme o art. 1.058 do CC/1916 em fundamento específico universal de revisão por imprevisão.

2. CÂMBIO E REVISÃO. Analise licitude da indexação e requisitos legais/regulatórios da operação, não presuma validade irrestrita ou nulidade de toda cláusula em moeda estrangeira. Diferencie revisão por imprevisão do Código Civil e regime consumerista, se aplicável, com respectivos pressupostos. Precedentes da desvalorização de 1999 não asseguram repartição de 50% ou troca por IPCA/IGP-M para qualquer evento posterior. Exija prova do desequilíbrio e aderência do precedente. Prestação superior ao valor atual do bem ou diferença ante índice alternativo não demonstra, isoladamente, abusividade. Apresente alternativas fundamentadas e respectivos efeitos no saldo.

3. VRG. A Súmula 293/STJ trata da preservação da natureza do leasing apesar da cobrança antecipada do VRG; não garante devolução integral automática. Para a reintegração de posse em arrendamento financeiro, confira o Tema 500 e a Súmula 564/STJ: apure o valor antecipado, o preço efetivo de venda e o VRG total pactuado, examinando a diferença e as deduções contratuais válidas de despesas e encargos. Não confunda VRG, preço de opção e contraprestações; não considere que soma de prestações e VRG superior ao preço à vista prova enriquecimento ilícito. Sem venda ou contas essenciais, examine a via própria de exibição e prestação de informações, sem inventar crédito líquido ou percentual de restituição. Leia e reproduza fielmente enunciados usados, a partir de fonte oficial, sem inverter seu alcance.

4. ENCARGOS E MORA. Examine cada rubrica, serviço e data, com precedentes realmente aderentes. Não transplante regra de tarifa ou taxa de outra modalidade por semelhança do nome. Média BCB é parâmetro técnico comparável, não teto ou prova automática de abusividade; valide modalidade, período e metodologia. Seguro exige análise de contratação e liberdade de escolha, sem afirmar que toda obrigação de segurar é inválida. Revisão ajuizada, pagamento continuado ou depósito unilateral não reconhecem nem afastam automaticamente a mora. Tutela exige probabilidade, perigo e análise da reversibilidade e garantias, sem pedido obrigatório de congelamento ou cessação integral de pagamento.

5. SAÍDA. Entregue cronologia, matriz cláusula/prova/fonte/conclusão, memória de cálculo ou sua limitação, riscos e via adequada. Se apto, formule pedidos individualizados de revisão, informação, acerto do VRG e restituição na extensão comprovada, com tutela apenas quando justificada. Diferencie devolução de saldo do VRG de repetição de cobrança indevida e seus requisitos. Dano moral, inversão do ônus, gratuidade e perícia dependem do caso; não os imponha por rotina. Declare o que foi efetivamente conferido e não certifique cálculo ou resultado sem evidência.

## Dicas

• A cobrança antecipada do VRG não descaracteriza o leasing e não implica devolução integral automática. Em retomada, apure contas conforme Tema 500 e Súmula 564/STJ.
• A norma temporal importa: Resolução CMN 2.309/1996 foi revogada em 2022; confira a Resolução CMN 4.977/2021 e suas alterações, preservando hipóteses históricas.
• A solução cambial de 1999 não se aplica automaticamente a qualquer desvalorização. Demonstre os requisitos da revisão no caso.
• Não oriente cessação de pagamento nem tutela obrigatória. A ação revisional e o pagamento continuado não resolvem, sozinhos, a mora ou a validade das cláusulas.
• Não use média de juros de modalidade diversa ou compare apenas prestação e valor do bem para declarar abusividade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
