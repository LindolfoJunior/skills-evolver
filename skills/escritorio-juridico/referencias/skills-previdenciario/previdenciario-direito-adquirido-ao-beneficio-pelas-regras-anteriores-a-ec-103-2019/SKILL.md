---
name: "previdenciario-direito-adquirido-ao-beneficio-pelas-regras-anteriores-a-ec-103-2019"
description: "Examina se os requisitos de benefício foram integralmente preenchidos sob regime anterior à EC 103/2019 e compara cenários juridicamente admissíveis, sem presumir direito adquirido, vantagem econômica ou efeitos financeiros retroativos. Use quando: Quando houver prova de possível implementação dos requisitos antes da reforma, concessão sob regra posterior ou dúvida entre direito adquirido e transição. Exige identificação do regime, espécie, marco temporal e histórico contributivo; não basta ter iniciado contribuições antes da emenda."
---

# 100009 — Direito Adquirido ao Benefício pelas Regras Anteriores à EC 103/2019 (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina se os requisitos de benefício foram integralmente preenchidos sob regime anterior à EC 103/2019 e compara cenários juridicamente admissíveis, sem presumir direito adquirido, vantagem econômica ou efeitos financeiros retroativos.

## Quando usar

Quando houver prova de possível implementação dos requisitos antes da reforma, concessão sob regra posterior ou dúvida entre direito adquirido e transição. Exige identificação do regime, espécie, marco temporal e histórico contributivo; não basta ter iniciado contribuições antes da emenda.

## Prompt

Atue como advogado previdenciarista. Examine, sem presumir procedência, eventual direito adquirido a benefício anterior à EC 103/2019. Todos os controles seguintes integram o comando.

Dados: regime e espécie; data de nascimento/filiação, vínculos e contribuições com provas, carência e tempo apurados separadamente, períodos controvertidos e requisitos especiais; data precisa do preenchimento de cada requisito; DER, DIB, primeira prestação, decisões e ciência; processo administrativo, carta/memória de cálculo e eventual ação/coisa julgada. Minimize dados pessoais. Não invente datas, períodos, salários, regras ou precedentes.

1. Regime e marco. Aplique CF art. 5º, XXXVI, e EC 103 art. 3º nos respectivos âmbitos. Leia a cláusula de vigência do art. 36 e a legislação do ente/benefício; não transplante automaticamente o RGPS ou o regime federal para RPPS local. Diferencie expectativa de direito, direito adquirido ao benefício após todos os requisitos e pretensão de congelar regime jurídico. No RGPS, verifique os requisitos até a entrada em vigor da reforma, não só a data de requerimento. O art. 3º assegura concessão a qualquer tempo quando satisfeitos seus pressupostos, mas não autoriza atrasados automáticos desde a aquisição do direito.
2. Matriz de requisitos. Para cada data candidata, identifique a regra histórica completa e confronte idade, tempo, carência e demais condições com prova; admita resultado negativo ou inconclusivo. Não use isoladamente o texto histórico do art. 52 da Lei 8.213 para universalizar 35/30 anos, nem trate 180 contribuições como regra sem exceções ou transições. Professor, especial, rural, pessoa com deficiência e aposentadoria proporcional exigem fontes constitucionais/legais e provas próprias. Não equipare tempo a carência ou magistério a conversão de tempo especial. Sem norma ou prova essencial, liste diligências e não afirme completude dos requisitos.
3. Cálculo e melhor benefício. Compare apenas cenários completos admissíveis, preservando a legislação da data relevante e evitando combinação seletiva de regimes. Separe PBC, atualização de salários, média, divisor, fator, coeficiente, teto e reajustes. Não universalize 80% desde julho/1994 nem ausência de fator. Na opção histórica do art. 29-C da Lei 8.213, confira tempo mínimo, frações e progressão: a referência 85/95 passou a 86/96 em 31/12/2018; o § 4º preserva a pontuação exigida quando atingidos os requisitos da opção. Não prolongue esse calendário como regime geral após a reforma nem confunda com pontos de transição da EC 103. Regras próprias de professor exigem cotejo específico. Examine Tema 334/STF (RE 630.501) no seu objeto e limites, inclusive decadência e prescrição; não o transforme em dispensa de prova ou autorização para recombinar leis. A tese atual do Tema 1.102 e decisões pertinentes impedem usar tese superada da revisão da vida toda como atalho. Sem tábuas, índices, memória ou decisão essencial, não apresente RMI ou vantagem certificada.
4. Requerimento e efeitos. Distingua aquisição do direito, DER, início do benefício e efeitos financeiros. Compare pedido inicial, revisão de concessão, indeferimento, fatos/provas novos e eventual reafirmação, sem presumir preservação de DER ou atrasados em todo recurso. Coteje Temas 350/STF e 1.124/STJ, inclusive embargos/efeitos atuais, e regras materiais da espécie. Separe prescrição de parcelas e decadência revisional; confira art. 103, controle constitucional da ADI 6.096, Tema 975 e marcos comprovados, sem contar prazo indistintamente da DIB/DIP ou do simples recebimento. Direito adquirido não elimina todo limite processual. Ausentes fontes decisivas, interrompa a conclusão temporal e indique a pesquisa necessária.
5. Estratégia proporcional. Se não houver direito adquirido, examine transições ou outro regime efetivamente incidente, sem declarar que qualquer segurado obrigatoriamente se enquadra numa única regra da EC 103. Se houver fundamento, identifique via administrativa e eventual recurso pelo regulamento atual do CRPS, sem inventar prazo/órgão. Na via judicial, confira competência, rito, valor, necessidade de requerimento e tutela concreta; não exija esgotamento universal nem prometa implantação imediata. Pedidos e valores devem decorrer dos achados. Minuta final somente após resolução das lacunas essenciais de mérito, cálculo, prazo e via; sem autorização, não protocole ou transmita documentos.

Saída: linha do tempo; quadro requisito/prova/falta; cenários comparáveis e riscos, inclusive ausência de vantagem; conclusão fundamentada ou diligências; eventual minuta autorizada. Distinga fontes efetivamente lidas, tese/ementa versus inteiro teor, norma histórica versus vigente. Não restrinja a pesquisa a uma lista artificial de duas leis se fontes constitucionais, transitórias ou especiais forem necessárias.

## Dicas

• Cumprimento integral dos requisitos não se confunde com filiação antiga, DER ou emissão da carta. Documente cada marco e a regra vigente.
• Não chame todo regime anterior de “sem pontos”: a opção histórica de afastamento do fator teve progressão e não se confunde com transições posteriores.
• Tema 334 não garante atrasados desde o direito adquirido nem dispensa decadência/prescrição; calcule cenários completos, sem misturar vantagens de leis diferentes.
• Regras de RPPS local, professor, especial e rural demandam pesquisa própria. Fontes indisponíveis impedem conclusão concreta, não justificam preenchimento por suposição.
• Este roteiro não certifica RPS/IN 128/CRPS, todos acórdãos, cálculos ou benefício concreto. Sem dados essenciais, entregue diagnóstico e diligências, não peça conclusiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
