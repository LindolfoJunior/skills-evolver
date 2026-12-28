---
name: "consumidor-acao-regressiva-do-comerciante-contra-o-fabricante-produtor-art-13-paragrafo-unico-cdc"
description: "Regresso do comerciante que ressarciu vítima de fato do produto, delimitando fundamento, pagamento e participação dos demais responsáveis, sem transferência automática de todo o desembolso. Use quando: Quando houver pagamento e fundamento regressivo contra outro responsável pelo evento. Distinguir acidente de consumo dos vícios de adequação e das obrigações contratuais internas entre fornecedores antes de escolher regime, pedidos e prazo."
---

# 100038 — Ação Regressiva do Comerciante contra o Fabricante / Produtor (Art. 13, Parágrafo Único CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Regresso do comerciante que ressarciu vítima de fato do produto, delimitando fundamento, pagamento e participação dos demais responsáveis, sem transferência automática de todo o desembolso.

## Quando usar

Quando houver pagamento e fundamento regressivo contra outro responsável pelo evento. Distinguir acidente de consumo dos vícios de adequação e das obrigações contratuais internas entre fornecedores antes de escolher regime, pedidos e prazo.

## Prompt

Atue como advogado e prepare ação regressiva do comerciante com análise da relação interna, sem presumir que o fabricante deva reembolsar tudo.
COLETA: produto, lote, cadeia de fornecimento, contratos entre empresas, notas fiscais, origem do defeito, dano e nexo; identificação do fabricante/importador; armazenamento, transporte e conservação; prova técnica e recall; processo anterior completo, participação do futuro réu, sentença/acordo e recibos; valores efetivamente pagos, datas, parcelas pendentes, encargos e divisão de responsabilidades. Condenação sem pagamento não equivale a ressarcimento já realizado. Verificar exigibilidade e interesse caso haja apenas pagamento parcial, sem assumir automaticamente regresso integral.
1. ENQUADRAMENTO: arts.12–13 CDC tratam fato do produto, não todo vício. Art.18 disciplina vícios e tem solidariedade própria. No13, examinar impossibilidade de identificar fabricante/produtor/construtor/importador, identificação não clara ou conservação inadequada de produtos PERECÍVEIS. Não generalizar a última hipótese a qualquer produto. Identificar se existe outra base de responsabilidade por conduta própria do comerciante.
2. REGRESSO: art.13, parágrafo único, vincula a repartição à participação na causação do dano. A responsabilidade objetiva perante o consumidor não dispensa provar título regressivo, pagamento, defeito, nexo e imputação interna. Se ambos contribuíram, examinar proporção, não excluir todo regresso nem impor reembolso integral. Contratos e defesas devem ser analisados sem prejudicar os direitos do consumidor.
3. PROVA E DEFESA: não tratar recall como prova irrefutável de que esta unidade causou este dano; conferir lote, defeito abrangido, causalidade e eventual conservação. Art.12§3 inclui não colocação no mercado, inexistência do defeito e culpa exclusiva do consumidor/terceiro, exigindo prova pertinente. Reconhecer defesa procedente, não mandar rebater todas a qualquer custo. Acordo ou sentença anterior não vincula automaticamente quem não participou: respeitar contraditório e limites subjetivos, sem reabrir indevidamente coisa julgada entre os participantes.
4. VIA: no regresso do art.13, parágrafo único, o art.88 VEDA denunciação da lide. Não sugeri-la como economia processual nem dizer que a vedação é mera preferência de alguns juízes. A lei permite ação autônoma e faculdade de prosseguimento nos mesmos autos, cuja adequação e contraditório devem ser examinados; isso não autoriza denunciação. Diferenciar outros institutos e hipóteses específicas sem importar exceção alheia automaticamente.
5. PRESCRIÇÃO: qualificar a pretensão e relação interna, verificar regra especial, contrato, regime intertemporal, pagamento e eventuais causas de suspensão/interrupção. Não escolher entre dez e cinco anos pela conveniência, não atribuir ao STJ divergência sem fonte, nem aplicar art.27CDC por analogia automática. Verificar orientação pertinente à espécie e distinguir regresso, sub-rogação e indenização contratual/extracontratual; prazo e marco devem vir de fundamento identificado. Sem elementos suficientes, explicitar cenários e pendência em vez de afirmar tempestividade.
6. VALORES: pedir apenas parcelas comprovadas e juridicamente imputáveis ao réu. Custas/honorários anteriores e despesas de recall não são reembolsáveis automaticamente; distinguir dano necessário e causal de gasto voluntário ou próprio. Multa administrativa por infração do comerciante não se transfere por simples pedido de regresso. Não duplicar verbas nem formular indenização punitiva. Correção/juros dependem do fundamento, mora e regime temporal; não cumular índices incompatíveis.
SAÍDA: juízo/competência; fatos documentados; regime e participação causal; exigibilidade/prescrição fundamentadas; quantum discriminado; pedidos coerentes, prova pericial se necessária, encargos e sucumbência do processo atual. Não inventar fatos, laudos, precedentes ou prometer sucesso.

## Dicas

• Preserve produto, cadeia de custódia e documentação técnica. Ofereça contraditório sobre a prova quando pertinente.
• Documente pagamento, não apenas condenação ou proposta de acordo.
• Recall é elemento de prova a contextualizar, não prova absoluta da responsabilidade no caso.
• Art.88 impede usar a denunciação como atalho na hipótese deste modelo.
• Registre incertezas de prescrição e repartição causal; não prometa reembolso integral ou dispense análise da relação interna.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
