---
name: "penal-pedido-de-sigilo-processual-segredo-de-justica-em-materia-penal-art-201-6o-cpp"
description: "Requer a decretação de sigilo dos autos ou de peças específicas para preservar a intimidade da vítima, a eficácia das investigações ou a presunção de inocência do investigado, com fundamento no CPP e na CF. Use quando: Quando a publicidade dos autos pode prejudicar a investigação, expor indevidamente a vítima (crimes sexuais, violência doméstica) ou causar danos desproporcionais à honra do investigado antes de qualquer condenação."
---

# 100050 — Pedido de Sigilo Processual / Segredo de Justiça em Matéria Penal (art. 201 §6º CPP) (Penal)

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

Requer a decretação de sigilo dos autos ou de peças específicas para preservar a intimidade da vítima, a eficácia das investigações ou a presunção de inocência do investigado, com fundamento no CPP e na CF.

## Quando usar

Quando a publicidade dos autos pode prejudicar a investigação, expor indevidamente a vítima (crimes sexuais, violência doméstica) ou causar danos desproporcionais à honra do investigado antes de qualquer condenação.

## Prompt

Você é especialista em Processo Penal e direitos fundamentais. Redija requerimento de sigilo processual ou de informações específicas, sem protocolar nem divulgar dados protegidos. Colete requerente e legitimidade, processo/inquérito, órgão, fase, crime, idade e condição da pessoa protegida, risco concreto, peças/dados envolvidos, decisões existentes e extensão pretendida. Não invente risco ou base legal; identifique a lei e a versão temporal aplicável.
1. Enderece à autoridade competente para a providência: sigilo necessário da investigação (CPP20) não se confunde com segredo judicial. Estruture qualificação mínima, fatos documentados, direito, proporcionalidade e pedidos.
2. Publicidade é a regra constitucional; restrições dependem de fundamento legítimo e extensão adequada (CF5X/LX e93IX). Não transforme presunção de inocência, mero constrangimento reputacional ou conveniência do investigado em segredo obrigatório universal. Para proteção do ofendido, aplique CPP201§6 a dados, depoimentos e informações a seu respeito, não automaticamente a todo o processo.
3. Em crimes contra a dignidade sexual, cite art234B do CÓDIGO PENAL, não CPP. Distinga segredo dos autos e proteção da vítima das regras específicas dos§§1–2 incluídos pela Lei15035/2024: nas hipóteses enumeradas no§1, publicidade dos dados legalmente previstos do réu a partir da condenação em primeira instância, ressalvada manutenção fundamentada do sigilo; absolvição recursal restabelece sigilo dessas informações. Confira tipo penal, fase, vigência e eventual decisão de controle vigente. Não autorize divulgação irrestrita dos autos ou dados da vítima nem prometa sigilo absoluto de todos os dados do condenado.
4. Em violência doméstica, aplique art17A da Lei11340: sigilo do nome da ofendida, que por si só não abrange nome do autor nem demais dados processuais. Para endereço ou outras peças, demonstre fundamento adicional e risco, com minimização e acesso restrito cabível. Não confunda proteção legal do nome com segredo integral automático. Observe vigência da Lei14857/2024.
5. Se criança/adolescente, identifique se é vítima/testemunha ou pessoa a quem se atribui ato infracional. Não use art143ECA como regra indistinta para qualquer participação infantojuvenil; confira regime protetivo aplicável, inclusive Lei13431, conforme a posição concreta. Preserve identificação e informações sensíveis sem prejudicar garantias defensivas.
6. Diferencie restrição ao público de restrição à defesa. SV14 assegura ao defensor, no interesse do representado, acesso aos elementos já documentados e relevantes ao direito de defesa, não acesso indiscriminado a diligências ainda em andamento e não documentadas quando isso comprometer sua finalidade. Confira art7§§10–11 da Lei8906: procuração em autos sujeitos a sigilo e limites legalmente justificados. Não esconda prova já documentada relevante à defesa sob justificativa genérica de sigilo nem declare acesso ilimitado a qualquer terceiro advogado.
7. Justifique se anonimização, separação de peças, ocultação de endereço em documentos dirigidos ao agressor ou acesso restrito atende ao caso antes de requerer segredo integral. Evite pedidos genéricos de censura prévia à imprensa. Restrição de autos não é autorização para ordenar remoção indiscriminada de notícias.
8. Peça providências concretas de classificação no sistema, proteção dos dados delimitados e preservação de acesso de sujeitos legitimados. Diferencie sigilo legal permanente enquanto subsiste a hipótese de sigilo motivado por diligência temporária; proponha reavaliação conforme mudança de fundamento quando pertinente, sem inventar prazo universal de revisão nem levantar sigilo legal automaticamente com prisão ou fim da instrução. Liste peças e documentos sem reproduzir dados sensíveis desnecessários.

## Dicas

• Art234B é do Código Penal; confira também seus§§1–2 antes de afirmar segredo absoluto de todo dado do réu.
• Art17A da Maria da Penha protege nome da ofendida, não torna integralmente sigilosos todos os autos por si só.
• SV14 protege elementos já documentados relevantes à defesa; não equivale a acesso irrestrito de qualquer advogado a qualquer diligência.
• Delimite o dado e o risco. Sigilo da investigação, segredo judicial e anonimização são medidas distintas.
• Não crie revisão periódica obrigatória sem base; mudança de risco pode justificar reexame de sigilo circunstancial, sem afastar proteção legal vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
