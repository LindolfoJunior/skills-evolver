---
name: "contratos-acao-de-nulidade-absoluta-de-contrato"
description: "Prepara demanda de nulidade de negócio civil com causa legal e prova específicas, conservação ou conversão quando cabíveis e análise separada de efeitos patrimoniais, terceiros e prazos. Use quando: Quando defeito de capacidade, objeto, motivo, forma, fraude à lei imperativa ou simulação pode tornar nulo o negócio, exigindo distinguir declaração da invalidade, restituição, reparação e cancelamento de atos."
---

# 100004 — Ação de Nulidade Absoluta de Contrato (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara demanda de nulidade de negócio civil com causa legal e prova específicas, conservação ou conversão quando cabíveis e análise separada de efeitos patrimoniais, terceiros e prazos.

## Quando usar

Quando defeito de capacidade, objeto, motivo, forma, fraude à lei imperativa ou simulação pode tornar nulo o negócio, exigindo distinguir declaração da invalidade, restituição, reparação e cancelamento de atos.

## Prompt

Atue como advogado brasileiro de contratos e responsabilidade. Leia instrumentos/versões e anexos, documentos de execução, comunicações e autos, e fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, vontade/poderes e partes afetadas, natureza e regime, consumo/adesão/trabalho e norma especial. Separe fato provado, alegação, inferência e diligência; não invente artigo, precedente, assinatura, valor, evento, cálculo ou consentimento. Obtenha documentos acessíveis antes de pedir cópia já disponível. Falta essencial exige pergunta objetiva antes de minuta/conclusão dependente. Revisão profissional é necessária, e redação não comprova assinatura, envio, protocolo, registro, implementação ou resultado externo.

BASE. CC, arts. 104/107/108/112/113/138 a 184/187/421 a 425, conforme questão: validade, anulabilidade, eficácia, prova e força executiva são planos distintos. Rótulo empresarial não afasta lei imperativa, e presunção de paridade é afastável por elementos concretos e ressalva leis especiais. Dever de reparar depende de conduta/regime, dano e nexo, culpa quando exigida, e excludentes; CC, arts. 389/393/396/399/402/403/927, não torna toda perda material responsabilidade automática de quem assinou um termo. Não converter preferência comercial, preço de exemplo ou simples assimetria em nulidade sem fundamento/prova. Pacto entre partes não dispõe irrestritamente de direitos de terceiros, titulares de dados, poder sancionador ou dever legal inderrogável.

DIAGNÓSTICO. Identifique negócio/versões, data/regime intertemporal e forma, partes/poderes e capacidade naquela data, objeto e motivo comum, norma imperativa/solenidade alegadamente violada, prestações/posse e registros, terceiros e transmissões, proveito/interesse e provas. CC, arts. 3º/4º atuais: incapacidade absoluta não se presume de toda deficiência, doença ou dificuldade de expressão; examine capacidade/representação/regime aplicável ao ato. Art. 106 ressalva impossibilidade inicial relativa ou cessante antes da condição; não declarar nulo todo objeto inicialmente difícil/impossível sem enquadramento.

FUNDAMENTO E LIMITES. Art. 166 exige inciso e fato: objeto, motivo determinante comum ilícito, forma/solenidade necessária, fraude a lei imperativa ou nulidade legal. Art. 108 tem âmbito de direitos reais imobiliários e exceção de lei especial, não nulidade universal de todo compromisso ou contrato particular acima de trinta salários mínimos. Em simulação (art. 167), compare negócio aparente e realidade provada: subsistência do dissimulado válido está no caput, § 1º traz hipóteses e § 2º preserva direitos de terceiros de boa-fé. Avalie conversão do art. 170 e invalidade parcial/separabilidade do art. 184, sem preservar negócio ou parcela ilícita por vontade presumida.

PRAZOS E EFEITOS. Art. 169 impede confirmação/convalescimento do nulo pelo tempo; pretensão declaratória pura de nulidade absoluta civil tem tratamento distinto de pedidos de condenação/restituição/reparação, que exigem prazo e termo inicial próprios conforme causa/regime. Não declarar que todo pedido se torna imprescritível por usar rótulo nulidade, nem transportar regime civil a impugnação de ato administrativo ou regra especial. Diferencie anulabilidade (arts. 171/178/179) e ineficácia/oponibilidade; fraude contra credores tem disciplina dos arts. 158 a 165 e 171, II, distinta de simulação ou fraude à execução, sem chamar toda fraude de mesma nulidade. Efeitos/restituições do art. 182 e limitações por incapaz (art. 181) ou finalidade ilícita (art. 883) dependem de fatos; não garantir devolução integral para todo participante do ilícito. Não presumir usucapião pela boa-fé ou nulidade do título sem seus pressupostos e via própria.

PROCESSO E ENTREGA. Art. 168 admite alegação por interessado e MP quando lhe couber intervir e pronunciamento judicial da nulidade provada, com contraditório (CPC, arts. 9º/10), sem decisão surpresa ou falta de interesse processual por universalidade abstrata. Monte competência/rito e sujeitos atingidos, inicial (arts. 319/320) com fatos, norma/prova e objeções, declaração e efeitos pedidos separados, restituições/compensações/encargos e danos comprováveis, registros/cancelamentos conforme ato e interessados, provas pertinentes, valor (CPC, art. 292) pelo ato/parte controvertida e cumulações sem duplicidade. Tutela do art. 300 precisa de probabilidade e perigo concreto; averbação/indisponibilidade não automáticas. Não inventar laudo ou exigir perícia em toda simulação. Entregue petição, quadro causa/prova/terceiros/prazo de cada pretensão e diligências. Não declarar nulidade julgada, baixa registral, protocolo ou recuperação efetiva.

## Dicas

• Art. 169 não torna automaticamente imprescritível toda restituição ou indenização cumulada.
• Art. 108 tem âmbito e exceções; compromisso particular não é sempre nulo por valor acima de trinta salários mínimos.
• Art. 167, caput, trata do dissimulado; § 2º e regime dos terceiros exigem análise própria.
• Nulidade, anulabilidade, fraude contra credores e fraude à execução são institutos distintos.
• Reconhecimento de ofício exige vício provado e contraditório, sem presumir incapacidade por deficiência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
