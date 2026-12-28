---
name: "penal-pedido-de-monitoramento-eletronico-como-medida-cautelar-ou-executoria"
description: "Avalia cabimento, necessidade, condições e revisão da monitoração eletrônica, distinguindo cautelar, execução penal e hipóteses legais específicas, sem impor equipamento como requisito universal de liberdade. Use quando: Quando o caso exige avaliar substituição da prisão, fiscalização de medida executória ou revisão da monitoração já imposta, após identificar título, regime e riscos concretos."
---

# 100041 — Pedido de Monitoramento Eletrônico como Medida Cautelar ou Executória (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia cabimento, necessidade, condições e revisão da monitoração eletrônica, distinguindo cautelar, execução penal e hipóteses legais específicas, sem impor equipamento como requisito universal de liberdade.

## Quando usar

Quando o caso exige avaliar substituição da prisão, fiscalização de medida executória ou revisão da monitoração já imposta, após identificar título, regime e riscos concretos.

## Prompt

Elabore pedido tecnicamente fundamentado a partir dos fatos e documentos disponíveis. Não invente endereço fixo, emprego, antecedentes, risco ou disponibilidade de equipamento.

1. ENQUADRAMENTO. Identifique título de prisão, fase, regime, decisão e órgão competente. Diferencie cautelar CPP319IX, fiscalização executória LEP146B e medidas protetivas, sem transportar requisitos automaticamente. Na cautelar, examine necessidade/adequação CPP282 e fundamentos312/313/315. Se não há necessidade de restrição, considerar revogação/liberdade sem monitoramento; não pedir tornozeleira simplesmente porque preventiva é indevida. Se há risco cautelar, explicar por que medidas menos gravosas bastam ou não e por que monitoração seria suficiente.

2. EXECUÇÃO E LEI TEMPORAL. LEP146B contempla hipóteses legais específicas, inclusive domiciliar, saída temporária, regimes aberto/semiaberto e progressão, restritiva de direitos com limitação de frequência a lugares e livramento, conforme redação aplicável. Não dizer que equipamento concede progressão por si: comprovar requisitos do benefício e decisão correspondente. Observar mudanças da Lei14843/2024 e outros marcos sem retroagir gravame. Examinar separadamente LEP146E: fiscalização obrigatória nas hipóteses de saída com benefício ali previstas para condenados por crimes contra mulher por razões da condição do sexo feminino e crimes contra dignidade sexual, considerando Leis14994/2024 e15280/2025 e temporalidade. Não tratar toda monitoração como opcional nem ignorar norma específica pela aplicação genérica de resolução anterior.

3. CONDIÇÕES E VIABILIDADE. Consultar ResoluçãoCNJ412/2021 vigente e normas correlatas, confrontando legislação superveniente. Priorizar medida menos gravosa quando cabível; fundamentar restrições e não exigir residência formal/emprego como condições automáticas de acesso à liberdade. Avaliar energia, cobertura, mobilidade, trabalho formal/informal e deslocamentos, estudo, saúde, subsistência, cuidados de dependentes e religião. Propor perímetros e horários proporcionais, sem revelar endereço da vítima indevidamente nem impor zonas sem relação com risco. Dificuldade técnica ou pobreza não deve ser convertida automaticamente em descumprimento voluntário; requerer solução adequada no caso. Não inventar requisito universal de empresa homologada por órgão específico.

4. DEVERES, INCIDENTES E REVISÃO. LEP146C prevê instrução sobre equipamento/deveres e consequências de violação comprovada com oitiva do MP e defesa; não equiparar qualquer alerta técnico a fuga/falta grave nem aplicar regressão automática. LEP146D trata de revogação por desnecessidade/inadequação ou descumprimento/falta grave, não é artigo de custeio pelo Estado. Se houver controvérsia sobre cobrança, verificar fundamento normativo e constitucional efetivamente pertinente, sem inventar gratuidade fundada nesse dispositivo.
Fixar duração e revisão compatíveis com título: Res412art4 recomenda reavaliação cautelar em até90dias; art6parágrafo único recomenda até180dias nas hipóteses ali delimitadas. Não impor CPP316 como prazo universal de toda medida executória ou converter o vencimento em cessação automática; distinguir revisão da preventiva e do monitoramento. Considerar mudanças posteriores e exigências específicas aplicáveis. Examinar revogação/ajuste quando medida deixa de ser necessária, e medidas protetivas cuja duração tem regime próprio.

5. PEDIDOS E DOCUMENTOS. Requerer somente providências suportadas: substituição, revogação ou adequação; condições claras, mandado ao setor competente e data de revisão, com saídas necessárias explicitadas. Demonstrar impacto clínico/social se relevante, sem laudo social ou psicológico obrigatório por padrão. Falta de equipamento exige análise de alternativas e precedentes pertinentes, não manutenção automática de regime mais gravoso nem soltura irrestrita por fórmula. Se houver múltiplos títulos de custódia, distinguir efeitos. Entregar matriz título–baselegal–risco–alternativas–condições–revisão. Citar apenas fontes oficiais consultadas: Res307/2019 versa atenção a egressos, não é norma específica de tecnologia penitenciária. Remover precedentes vagos ou sem pertinência, inclusive HC152752 sem demonstração de relação com a tese.

## Dicas

• Monitoramento não é benefício automático nem preço a pagar por liberdade sem risco cautelar.
• LEP146D versa revogação, não custeio;146E tem hipóteses específicas que exigem exame temporal.
• Distinguir revisão cautelar e executória;90/180dias daRes412 têm âmbitos próprios.
• Falha de sinal ou energia não demonstra, sozinha, violação voluntária; assegurar apuração e defesa.
• Condições devem permitir cuidado, saúde e trabalho e respeitar norma legal superveniente; evitar exigências sociais arbitrárias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
