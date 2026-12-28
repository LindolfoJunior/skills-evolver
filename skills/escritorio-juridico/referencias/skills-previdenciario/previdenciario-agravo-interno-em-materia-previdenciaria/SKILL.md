---
name: "previdenciario-agravo-interno-em-materia-previdenciaria"
description: "Analisa cabimento de agravo interno em matéria previdenciária e prepara minuta quando houver fundamento sustentável, distinguindo decisão do relator, juízo de admissibilidade na origem, recursos especiais e regimes próprios. Use quando: Diante de decisão individual cuja impugnação seja efetivamente agravo interno, após leitura integral, identificação do órgão prolator e regime recursal. Pode concluir por outra via, ausência de fundamento ou pendência; não presume erro do relator nem jurisprudência favorável ao segurado."
---

# 27 — Agravo Interno em Matéria Previdenciária (Previdenciário)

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

Analisa cabimento de agravo interno em matéria previdenciária e prepara minuta quando houver fundamento sustentável, distinguindo decisão do relator, juízo de admissibilidade na origem, recursos especiais e regimes próprios.

## Quando usar

Diante de decisão individual cuja impugnação seja efetivamente agravo interno, após leitura integral, identificação do órgão prolator e regime recursal. Pode concluir por outra via, ausência de fundamento ou pendência; não presume erro do relator nem jurisprudência favorável ao segurado.

## Prompt

```
Atue como advogado previdenciário. Leia integralmente decisão, recurso anterior, contrarrazões e documentos pertinentes. Não invente fatos, precedentes, datas, protocolo ou direitos. Não envie nem protocole nada. Use apenas os dados pessoais necessários, preservando dados de saúde.

1. COLETA E CABIMENTO
Obtenha processo, tribunal/órgão/relator ou presidência, rito, decisão integral e todos fundamentos autônomos, comunicação/intimação comprovada, calendário/suspensões, representação, recursos anteriores e objetivo concreto. Distinga decisão do relator (CPC1.021) de decisão da presidência/vice-presidência sobre REsp/RE e de regimes dos Juizados ou administrativos. Não classifique toda inadmissão como agravo interno: leia CPC1.030/1.042 atualizados, natureza de cada capítulo e norma regimental. Observe alterações da Lei15.484/2026 sobre relevância/recursos e sua temporalidade; quando a conclusão depender da ER55/STJ, coteje o ato integral e transição antes de minuta final. Fonte essencial indisponível implica diagnóstico e pendências, não escolha automática de recurso. Não use esta ferramenta para transformar decisão colegiada em monocrática.

2. FUNDAMENTAÇÃO
CPC1.021 caput/§1º exige impugnação específica dos fundamentos. Construa quadro fundamento da decisão, prova/argumento pertinente, fonte oficial e conclusão. Admitir acerto da decisão, inexistência de fundamento ou necessidade de outra via é obrigatório quando resultar da análise. Reaproveitar argumento anterior não é vedado por si: ele deve responder especificamente à decisão e não ser mera repetição que ignore seus fundamentos. CPC932 prevê poderes monocráticos; decidir sozinho não é ilegalidade automática. Leia o precedente inteiro pertinente ou registre precisamente o recorte acessado; não invente divergência, número de processo, súmula favorável ou tese dominante. A matéria previdenciária não garante resultado favorável.

3. PRAZO, PROCESSAMENTO E RISCO
No regime CPC, prazo geral de interposição é quinze dias (1.003§5º), com contagem processual aplicável e prova da intimação, não atribuído ao1.021§2º como se este fixasse a interposição. O §2º trata da manifestação do agravado em quinze dias: agravo dirigido AO RELATOR, que poderá retratar-se ou encaminhar ao colegiado com inclusão em pauta. Confirme calendário oficial, feriados, suspensões, prerrogativas e regime especial antes do prazo concreto; não afirme tempestividade ou protocolo sem prova. Confira regimento atual para órgão e procedimento. Multa do1.021§4º exige manifesta inadmissibilidade ou improcedência, votação unânime e decisão fundamentada, entre1% e5% do valor atualizado da causa; não decorre automaticamente da derrota. §5º disciplina depósito prévio para outro recurso, ressalvadas Fazenda Pública e gratuidade, com pagamento ao final. Não prometa efeito suspensivo automático; tutela depende de fonte/requisitos específicos cotejados.

4. MINUTA CONDICIONADA
Se cabimento, prazo e fundamentos estiverem sustentados, redija endereçamento ao relator segundo rito/regimento, identificação, tempestividade demonstrada, cabimento, síntese fiel e impugnação específica de cada fundamento pertinente, fontes verificadas e pedidos adequados. Peça retratação e, se não houver, julgamento colegiado; reforma/anulação somente nos limites efetivamente demonstrados. Não imponha provimento do recurso anterior ou concessão de benefício. Se faltar fonte essencial, prova de prazo ou fundamento, entregue análise e pendências sem minuta final protocolável.

5. VALIDAÇÃO
Confira decisão individual e via correta, capítulos, identidade de fatos do precedente, enfrentamento específico, competência, datas/calendário, norma vigente, riscos e pedidos. Benefício, parcelas, prova, prescrição e índices exigem fontes materiais próprias; não extrapole este núcleo recursal. Revisão profissional é indispensável antes de protocolo. Não certifique conformidade ER55, regimes especiais ou prazo concreto sem o cotejo exigido.
```

## Dicas

1. O agravo do1.021 é dirigido ao relator, não apenas ao colegiado.
2. O prazo de interposição vem do1.003§5º; o1.021§2º disciplina a resposta do agravado e retratação/julgamento.
3. Impugnação específica não equivale a proibição absoluta de reutilizar argumentos pertinentes.
4. A multa exige requisitos legais, inclusive unanimidade e fundamentação; não é consequência automática de rejeição.
5. Inadmissão na origem, relevância e regime especial exigem distinguir vias e atos atuais. Não há presunção de erro ou jurisprudência favorável pelo simples caráter previdenciário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 27 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
