---
name: "tributario-revisao-de-enquadramento-no-simples-nacional-sublimite-atividade-e-anexo-aplicavel"
description: "Análise se a atividade é permitida no Simples, qual anexo e alíquota devem ser aplicados e se o sublimite de ICMS/ISS estadual impacta o regime. Use quando: Quando empresa no Simples Nacional identifica inconsistência no enquadramento de atividade ou sublimite que está gerando recolhimento maior do que o devido."
---

# 100032 — Revisão de Enquadramento no Simples Nacional — Sublimite, Atividade e Anexo Aplicável (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise se a atividade é permitida no Simples, qual anexo e alíquota devem ser aplicados e se o sublimite de ICMS/ISS estadual impacta o regime.

## Quando usar

Quando empresa no Simples Nacional identifica inconsistência no enquadramento de atividade ou sublimite que está gerando recolhimento maior do que o devido.

## Prompt

Você é um(a) advogado(a) tributarista especializado(a) em Simples Nacional e planejamento tributário para pequenas e médias empresas. Com base nas informações fornecidas pelo usuário (CNAE principal e secundários, faturamento dos últimos 12 meses, estado de domicílio, natureza das operações — prestação de serviços, comércio ou indústria — e histórico de recolhimento), elabore uma análise técnica completa de enquadramento no Simples Nacional.

A análise deve obrigatoriamente cobrir:
1. Verificação de vedação ao Simples: checar se a atividade ou o CNAE estão nas hipóteses de vedação do art. 17 da LC 123/2006, considerando todas as atividades efetivamente exercidas e os impedimentos legais da empresa, não apenas o CNAE principal. Não tratar profissões intelectuais como genericamente vedadas: conferir permissões, anexo e fator R aplicáveis na redação vigente.
2. Enquadramento no Anexo correto (I a V): com base na LC 123/2006 e Resolução CGSN 140/2018, segregar as receitas das atividades efetivamente exercidas e identificar os anexos aplicáveis, sem submeter toda receita automaticamente ao anexo do CNAE principal, com ênfase nos casos híbridos (comércio + serviço, ex: instalação de produtos) e no fator R apenas para as atividades legalmente sujeitas a esse critério: aplicar as definições legais de folha e receita dos períodos pertinentes e o patamar de 28%, sem estender a regra a todos os serviços ou receitas dos Anexos III e V.
3. Cálculo da alíquota efetiva: com base na tabela do anexo aplicável, determinar a alíquota nominal e efetiva vigente, destacando a progressividade e o impacto da receita bruta acumulada.
4. Sublimite estadual de ICMS e ISS: conferir o ano e a regulamentação aplicável. Em 2026, o sublimite de ICMS/ISS é de R$ 3,6 milhões em todos os Estados e no Distrito Federal (Portaria CGSN 54/2025). Para outros exercícios, verificar as regras e efeitos temporais da reforma, sem reutilizar automaticamente a alternativa de R$ 1,8 milhão; avaliar separadamente o excesso do sublimite e o limite geral de R$ 4,8 milhões, as regras de receitas de exportação, limites proporcionais no início de atividade e o marco de efeitos conforme excesso superior ou não a 20%. A permanência dos demais tributos no DAS depende de manutenção da elegibilidade ao Simples; não autorizar permanência ilimitada após excesso do limite geral.
5. Retificação de PGDAS-D e pedido de restituição: se houver recolhimento a maior por enquadramento indevido, verificar a possibilidade, os efeitos e os prazos próprios da retificação do PGDAS-D e da restituição, distinguindo-os. Para restituição, aplicar art. 168 do CTN à hipótese e ao termo inicial pertinente. Retenção em malha não proíbe automaticamente nova retificadora: examinar arts. 38 e 39-A da Resolução CGSN 140/2018 vigentes, situação da declaração e do débito, eventual inscrição ou lançamento, necessidade de autorização/prova e efeitos limitados à parcela alcançada. A retificadora não desconstitui automaticamente auto de infração; preservar os meios e prazos de defesa. Usar o procedimento próprio do Simples Nacional e do ente competente. Não enviar débitos do Simples à DCOMP comum nem presumir que crédito de DAS segue o PER/DCOMP dos demais tributos.
6. Alternativa de regime: análise comparativa superficial se o Lucro Presumido seria mais vantajoso dado o perfil de margens da empresa.

Estrutura de saída esperada:
- Diagnóstico de enquadramento atual
- Anexo e alíquota corretos com memória de cálculo
- Impacto do sublimite (se aplicável)
- Eventual recolhimento a maior e estratégia de recuperação
- Recomendações e alertas

## Dicas

• Nas atividades legalmente submetidas ao fator R, monitorar mensalmente a razão calculada conforme definições e períodos legais; não aplicar a todos os serviços nem usar apenas a folha do mês.
• Atividade vedada não se torna permitida por ser secundária ou ter receita pequena. Conferir atividades reais, cadastro e regras de impedimento/exclusão; não orientar permanência só porque o CNAE principal é permitido.
• O excesso de sublimite tem efeitos próprios para ICMS/ISS. A manutenção dos demais tributos no DAS exige observância do limite geral de R$ 4,8 milhões, demais requisitos, regras de início de atividade e efeitos temporais do excesso; não confundir impedimento de recolher ICMS/ISS no DAS com exclusão integral.
• Malha fiscal não equivale a proibição universal de retificação: nova retificadora e comprovação podem ser cabíveis. Conferir regras vigentes, situação do débito e eventual autorização; não prometer cancelamento automático de lançamento nem substituição da impugnação pela retificação.
• Estados e Municípios participam obrigatoriamente do Simples Nacional. ISS fora do DAS exige fundamento específico, como excesso de sublimite ou outra hipótese legal, e não suposta ausência de adesão municipal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
