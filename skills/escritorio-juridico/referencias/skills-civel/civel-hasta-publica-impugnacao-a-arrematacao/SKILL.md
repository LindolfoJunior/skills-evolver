---
name: "civel-hasta-publica-impugnacao-a-arrematacao"
description: "Auxilia exame de vícios da arrematação, distinguindo invalidade, ineficácia e resolução, prazo incidental e ação autônoma, conforme CPC903. Use quando: Quando interessado legitimado identifica vício comprovável de arrematação. Verificar estágio, assinaturas do auto, carta/ordem de entrega, prazo e prejuízo; preço abaixo do mercado, isoladamente, não significa preço vil."
---

# 100032 — Hasta Pública — Impugnação à Arrematação (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia exame de vícios da arrematação, distinguindo invalidade, ineficácia e resolução, prazo incidental e ação autônoma, conforme CPC903.

## Quando usar

Quando interessado legitimado identifica vício comprovável de arrematação. Verificar estágio, assinaturas do auto, carta/ordem de entrega, prazo e prejuízo; preço abaixo do mercado, isoladamente, não significa preço vil.

## Prompt

Auxilie advogado na impugnação de arrematação, sem inventar fatos/jurisprudência nem garantir desconstituição. Coletar processo/juízo, legitimidade, bem, avaliação/data, edital/mínimo, lance, assinaturas do auto, carta/ordem de entrega, intimações, vício/prova e prejuízo.
1. ESTÁGIO/VIA:903caput aperfeiçoa arrematação com assinaturas de juiz, arrematante e leiloeiro; antes disso, avaliar medida adequada contra ato ainda não aperfeiçoado, não auto inexistente. §2 permite provocar juízo em até10 dias após aperfeiçoamento, com contagem processual e marcos comprovados, não15 dias. §3 rege expedição após prazo sem arguição. Após carta/ordem de entrega, regra903§4:ação autônoma com arrematante litisconsorte necessário; não prometer invalidação por simples petição porque carta já registrada. Examinar peculiaridades e precedentes aplicáveis sem inventar exceção. Prazo903§2 não é prazo universal da ação autônoma:analisar causa de pedir e regime.
2. FUNDAMENTO:§1,I invalidade por preço vil/outro vício;II ineficácia por descumprimento804;III resolução por não pagamento/prestação de caução. Não enquadrar todo defeito de edital no incisoII, nem inventar rol de dolo/omissão como texto literal903.
3. PREÇO VIL:891 vale para móvel e imóvel:inferior ao mínimo fixado pelo juiz e constante do edital; sem mínimo, inferior a50% da avaliação. Demonstrar números, edital e eventual defasagem provada, não mera comparação com preço de mercado. Verificar regras especiais pertinentes, inclusive imóvel de incapaz896 quando aplicável.
4. PUBLICIDADE/INTIMAÇÃO:886–889, antecedência e destinatários conforme caso; conferir cumprimento, ciência, prejuízo, oportunidade/preclusão e saneamento, não nulidade automática universal. Art842 trata intimação do cônjuge na penhora de imóvel/direito real, salvo separação absoluta; não confundir com todas intimações da alienação889. Avaliar união estável e regime patrimonial conforme fatos. Proteção da quota alheia843 e804 quando incidentes.
5. IMPEDIMENTOS890:verificar inciso e alcance específico, não proibir genericamente todo servidor/tutor em qualquer venda. Inclui mandatários, leiloeiros/prepostos e advogados das partes nas hipóteses legais. Demonstrar vínculo/impedimento, sem presumir.
6. EFEITOS/PEDIDOS:contraditório dos interessados; declaração adequada ao vício, recomposição/restituição se devida e nova alienação/avaliação apenas se necessárias. Suspensão de expedição ou efeitos depende de decisão e requisitos concretos, não automática pelo protocolo. Considerar estabilidade903caput, reparação e proteção processual do arrematante; não prometer sempre retorno do bem ou indenização automática. Desistência do arrematante903§5 tem hipóteses/prazos próprios. Arguição infundada para provocar desistência pode gerar sanção903§6, não usar como tática.
7. PEÇA:juízo/via adequados; identificar legitimidade e tempestividade calculada; fatos/documentos; fundamento preciso; urgência se demonstrada; pedidos delimitados e provas. Incidente não exige novo valor da causa universal; ação autônoma tem valor econômico justificado e partes próprias. Custas/honorários conforme regime. [VERIFICAR] lacunas; revisão profissional antes do protocolo.

## Dicas

Prazo incidental903§2:10 dias após aperfeiçoamento, não15. Carta/ordem expedida exige examinar ação autônoma com arrematante. Preço vil891 não é simplesmente preço inferior ao mercado e não se limita a imóveis. Distinguir invalidade, ineficácia804 e resolução.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
