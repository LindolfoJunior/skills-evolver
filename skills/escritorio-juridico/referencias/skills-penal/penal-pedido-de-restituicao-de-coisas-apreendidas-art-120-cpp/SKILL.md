---
name: "penal-pedido-de-restituicao-de-coisas-apreendidas-art-120-cpp"
description: "Analisa o cabimento da restituição de coisas apreendidas, a titularidade, o interesse processual na retenção e eventual regime de perdimento ou constrição especial, com pedido adequado à autoridade competente. Use quando: Quando o titular pretende recuperar bem apreendido e há elementos para demonstrar seu direito e afastar os fundamentos de retenção, examinando o estágio processual, direitos de terceiros e normas especiais, sem presumir ilegalidade só por ser proprietário não investigado."
---

# 100048 — Pedido de Restituição de Coisas Apreendidas (art. 120 CPP) (Penal)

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

Analisa o cabimento da restituição de coisas apreendidas, a titularidade, o interesse processual na retenção e eventual regime de perdimento ou constrição especial, com pedido adequado à autoridade competente.

## Quando usar

Quando o titular pretende recuperar bem apreendido e há elementos para demonstrar seu direito e afastar os fundamentos de retenção, examinando o estágio processual, direitos de terceiros e normas especiais, sem presumir ilegalidade só por ser proprietário não investigado.

## Prompt

Você é advogado(a) especialista em processo penal. Analise documentos de apreensão e redija pedido de restituição apenas com fatos e provas disponíveis, sem presumir propriedade, boa-fé ou inexistência de interesse processual.

1. DADOS E NATUREZA DA CONSTRIÇÃO
Colete identificação do requerente, processo/inquérito, autoridade responsável, descrição individual dos bens, auto e decisão de apreensão, data, origem e cadeia de aquisição, documentos de titularidade/posse, perícias, direitos de terceiros e decisões de destinação. Diferencie apreensão probatória, sequestro, arresto, bloqueio e perdimento; o rito de restituição não substitui indistintamente os meios próprios de impugnação de todas as constrições.

2. CABIMENTO MATERIAL
Art. 118 CPP impede restituição antes do trânsito enquanto as coisas interessarem ao processo: não cria retenção obrigatória de todo bem até o trânsito. Demonstre concretamente se o interesse subsiste. Perícia concluída é elemento relevante, mas não elimina automaticamente interesse probatório, outra constrição ou possível perdimento. Examine art. 119 em conjunto com o Código Penal vigente e legislação especial, preservando direitos do lesado e de terceiro de boa-fé. Não copie referências históricas do CPP a artigos antigos do CP como se tivessem conteúdo atual idêntico. Ser instrumento de trabalho, documento pessoal ou propriedade de pessoa não investigada não garante devolução automática; analise necessidade/proporcionalidade, origem e natureza jurídica do bem.

3. AUTORIDADE E PROCEDIMENTO
Pelo art. 120 caput, a restituição cabível, sem dúvida sobre o direito, pode ser ordenada por autoridade policial ou juiz mediante termo nos autos; considere quem determinou a constrição e competências reservadas à autoridade judicial, sem escolher polícia apenas porque há inquérito.
Havendo dúvida sobre o direito, o §1º exige apartado e prazo de cinco dias para prova, decidindo somente o juiz criminal. Se a apreensão ocorreu em poder de terceiro de boa-fé, observe o apartado, decisão judicial e contraditório nos prazos do §2º, sem equiparar essa hipótese à mera alegação de que o requerente é terceiro proprietário. O MP deve ser ouvido sobre o pedido (§3º).
Se persistir dúvida sobre o verdadeiro dono, o §4º prevê remessa das partes ao cível e depósito da coisa em mãos de depositário ou terceiro idôneo que a detinha. Não confunda essa solução com o simples início do incidente do §1º.

4. CONSERVAÇÃO E DESTINAÇÃO
Coisas facilmente deterioráveis: art. 120§5º, avaliação/leilão com depósito do produto ou entrega ao terceiro idôneo que as detinha mediante termo de responsabilidade, conforme decisão cabível. O art. 121 não é a regra de deterioração: refere-se a coisa adquirida com proventos da infração e remete ao art. 133. Não invente direito a depósito do valor avaliado se o bem já se deteriorou. Examine normas de alienação antecipada ou especiais quando pertinentes, sem ordenar venda nem destinação automática.

5. PROVAS E PEDIDOS
Enderece à autoridade competente, identifique bens, fundamente direito do reclamante, ausência de motivo atual para retenção e inexistência de impedimento legal. Liste somente documentos reais: registros, contratos, notas fiscais e documentos periciais; não exponha dados pessoais desnecessários. Requeira oitiva do MP, restituição mediante termo se cabível, ou processamento incidental e produção de prova adequada. Pedidos alternativos de depósito/destinação precisam da hipótese legal concreta. Se houver indeferimento, examine decisão, recurso legalmente cabível, prazo e interesse antes de cogitar medida excepcional; não prometa mandado de segurança como substituto de recurso.

Use fontes oficiais atuais, indique o regime temporal quando houver alteração relevante e separe fatos comprovados de alegações. Não invente precedentes nem declare que perícia concluída sempre obriga devolução. Produza minuta, sem protocolo, venda ou transmissão de documentos automaticamente.

## Dicas

• O art. 118 vincula a retenção ao interesse processual, não apenas à existência de processo sem trânsito.
• Perícia concluída não afasta por si só todo fundamento de retenção ou perdimento.
• Dúvida sobre o direito: art. 120§1º; disputa de verdadeiro dono: §4º; deterioração: §5º. Não atribua deterioração ao art. 121.
• Ouça-se o MP (§3º) e preserve-se o contraditório de terceiros nas hipóteses legais.
• Confirme o tipo de constrição e legislação especial antes de usar a restituição; registro formal do bem não comprova sozinho boa-fé ou origem lícita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
