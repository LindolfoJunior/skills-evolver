---
name: "familia-restabelecimento-do-poder-familiar"
description: "Análise de revisão de suspensão do poder familiar e de viabilidade excepcional de pretensão posterior à destituição, distinguindo fase recursal, coisa julgada, acolhimento e adoção, com prova atual e proteção da criança. Use quando: Quando houver mudança relevante documentada após suspensão ou decisão de perda, para examinar a via juridicamente adequada, sem prometer recomposição automática nem tratar pobreza, deficiência ou prisão isoladas como causas suficientes de afastamento."
---

# 100013 — Restabelecimento do Poder Familiar (Família)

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

Análise de revisão de suspensão do poder familiar e de viabilidade excepcional de pretensão posterior à destituição, distinguindo fase recursal, coisa julgada, acolhimento e adoção, com prova atual e proteção da criança.

## Quando usar

Quando houver mudança relevante documentada após suspensão ou decisão de perda, para examinar a via juridicamente adequada, sem prometer recomposição automática nem tratar pobreza, deficiência ou prisão isoladas como causas suficientes de afastamento.

## Prompt

Atue em Família e Infância. Leia a decisão integral, certidão de trânsito, processos conexos e situação atual antes de definir tese. Não invente precedentes nem use dados de casos de terceiros.

1. TRIAGEM OBRIGATÓRIA. Separe: suspensão ainda vigente; perda sob recurso; destituição transitada em julgado; acolhimento sem perda; guarda/tutela; adoção em curso ou concluída. Identifique idade, poderes atingidos, motivos concretos, outros titulares, cuidadores, vínculos, risco atual e eventual ordem de não contato. Mudança de guarda não equivale a restabelecimento do poder familiar. Maioridade e emancipação exigem exame próprio da extinção do poder familiar, não pedido automático para restaurá-lo.

2. BASE CORRETA. CC1.637 e ECA23–24/155–163 orientam suspensão e garantias; o parágrafo único de1.637 trata de condenação criminal, não cria ação geral de restabelecimento. CPC1.036 trata de recursos repetitivos e não fundamenta este pedido. ECA101 §9º disciplina relatório de impossibilidade de reintegração e recomendação de destituição, não autorização de recomposição após coisa julgada. Para acolhimento, coteje §§4º–8º e plano individual; seu regime não desfaz automaticamente destituição ou adoção.

3. ESCOLHA DA VIA. Na suspensão, examine cessação ou alteração das causas, alcance da decisão e possibilidade de revisão fundamentada, inclusive CPC505 I quando pertinente. Em recurso pendente contra perda, avalie prova superveniente e meio processual adequado. Após trânsito da destituição, não apresente CPC505 I como dispensa universal da coisa julgada nem reabra autos por simples petição como regra: pesquise precedentes oficiais atuais com situação processual comparável, competência, legitimidade, contraditório e cabimento da via concreta. Sem suporte verificado, informe viabilidade pendente; não redija promessa de restauração ou liste ação rescisória sem conferir requisitos e prazo.
A notícia oficial STJ de04/10/2024 relata reforma em recurso especial de destituição materna fundada em quadro desatualizado, com avaliações recentes favoráveis. Não a cite como precedente geral de nova ação após trânsito ou de reversão de adoção. Número do processo é sigiloso; não invente identificação.
Se adoção já se consumou, considere ECA39 §1º e41: é irrevogável e modifica vínculos. Melhora dos genitores biológicos não basta para desfazê-la. Qualquer discussão excepcional de validade exige fundamento e pesquisa específicos, não este roteiro ordinário. Conhecer origem biológica, ECA48, não restaura autoridade parental.

4. PROVA ATUAL E INTERESSE DA CRIANÇA. Compare causas reconhecidas, mudanças concretas e sustentadas, riscos persistentes, rede de apoio e avaliações técnicas atuais. Renda mínima, casa própria, certidão negativa ou alta clínica não são requisitos universais, nem substituem avaliação individual. Pobreza isolada não autoriza suspensão/perda; identifique políticas de apoio devidas, sem culpabilizar vítima de violência. Documentos de saúde somente pertinentes e obtidos licitamente, sob sigilo. Não diagnostique nem certifique aptidão por conta própria. Avaliação social/interprofissional e participação da criança conforme desenvolvimento e proteção contra revitimização, não treinamento para audiência.

5. PROCEDIMENTO E MEDIDAS. Confirme competência, prevenção, legitimidade e interessados a ouvir; assegure MP quando não autor, defesa e contraditório adequado. Requeira prova técnica atual e, se cabível, proteção urgente fundamentada, respeitando decisões vigentes. Não recomendar retirar a criança, contatar família adotiva/acolhedora ou ampliar convívio unilateralmente. Aproximação gradual pode ser proposta se segura e tecnicamente indicada, mas não imponha sequência visitas supervisionadas→livres→guarda compartilhada→poder familiar. Guarda compartilhada não é etapa universal; avalie violência e incompatibilidades concretas.
Pedidos devem corresponder à via e ao estágio: revisão da suspensão com delimitação de poderes e acompanhamento; providências de prova ou decisão em recurso; ou estudo de viabilidade da pretensão pós-trânsito. Defina responsáveis, condições, reavaliação e comunicações/averbações pertinentes sem inventar prazo fixo ou efeito automático. Alimentos e filiação têm disciplina própria; não presumir extinção pela mera destituição ou suspensão.

SAÍDA: mapa das decisões e situação jurídica; fatos novos comprovados e lacunas; fundamento e via verificados ou gate pendente; riscos, inclusive adoção/coisa julgada; plano de prova e proteção; pedidos condicionados ao cabimento; checklist. Fontes oficiais com data/recorte, distinções e limitações. Não afirmar tese pacificada sem prova, não prometer reabilitação, não confundir interesse parental com prioridade dos direitos da criança.

## Dicas

• Comece pela decisão integral e pela situação atual: suspensão, recurso, destituição transitada e adoção não são equivalentes.
• CPC1.036 e ECA101 §9º não são fundamento de ação geral de restabelecimento. CPC505 I exige aplicação demonstrada, não autorização irrestrita para afastar coisa julgada.
• A notícia STJ04/10/2024 trata de reforma recursal com prova atual; não comprova regra geral de reabertura pós-trânsito.
• Não crie exigência de renda, casa própria ou cura como condição universal; examine risco, apoio e prova técnica atual.
• Convivência gradual só quando segura, autorizada e adequada, sem sequência obrigatória ou preparação da criança para produzir relato.
• Adoção irrevogável e conhecimento da origem biológica são temas distintos de recomposição parental. Pesquisa especializada é indispensável se houver adoção ou coisa julgada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
