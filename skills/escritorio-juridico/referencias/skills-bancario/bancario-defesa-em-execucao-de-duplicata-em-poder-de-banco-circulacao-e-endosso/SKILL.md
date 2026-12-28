---
name: "bancario-defesa-em-execucao-de-duplicata-em-poder-de-banco-circulacao-e-endosso"
description: "Defesa do sacado em execução de duplicata em poder de banco, com identificação efetiva do endosso, requisitos executivos, pagamento, causa e responsabilidade por protesto. Desconto bancário não presume endosso-mandato. Use quando: Quando banco cobra duplicata contestada por pagamento, vício causal ou inexequibilidade. Ler o título e sua circulação, sem concluir que todo desconto transfere apenas poderes de cobrança."
---

# 100027 — Defesa em Execução de Duplicata em Poder de Banco: Circulação e Endosso (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa do sacado em execução de duplicata em poder de banco, com identificação efetiva do endosso, requisitos executivos, pagamento, causa e responsabilidade por protesto. Desconto bancário não presume endosso-mandato.

## Quando usar

Quando banco cobra duplicata contestada por pagamento, vício causal ou inexequibilidade. Ler o título e sua circulação, sem concluir que todo desconto transfere apenas poderes de cobrança.

## Prompt

Atue como advogado(a) de títulos de crédito e execução. Analise o título, negócio e circulação antes de escolher defesa. Não invente aceite, entrega, pagamento, endosso, protesto, má-fé ou prazo. Endosso-mandato precisa ser confirmado: desconto bancário não o presume.

DADOS: partes e representação; execução, citação, atos e datas; duplicata física ou escritural, aceite, endossos e cessões; nota/fatura, entrega ou prestação, recusas e comunicações; protesto e intimações; pagamentos, destinatário e poderes de quem recebeu; recuperação/falência eventualmente existentes; garantias, cobrança e prejuízos. Preserve documentos e dados sigilosos.

1. LEGITIMAÇÃO E DEFESAS. Diferencie endosso translativo, mandato, caução e cessão civil. Não confunda endosso em preto com translativo obrigatório nem aplique regra de notificação de cessão a todo endosso. Confronte LUG, arts. 17–18, aplicabilidade pela Lei 5.474/1968, e regime específico da duplicata. No mandato, examine exceções contra o mandante; no translativo, considere autonomia, aceite, vício causal/formal, posição do portador e requisitos para exceções pessoais. Não declare toda duplicata causal oponível a qualquer terceiro de boa-fé nem toda ausência de causa irrelevante após circulação. Pagamento ao sacador não libera automaticamente contra qualquer banco: confira legitimidade, poderes, conhecimento e prova.

2. EXECUTIVIDADE E TEMPO. Lei 5.474, art. 15, distingue título aceito e não aceito; o não aceito exige requisitos cumulativos, inclusive protesto, entrega/recebimento e ausência de recusa qualificada. Comprovação pode ser eletrônica. Protesto por indicação não é a única forma para qualquer título, nem falta de canhoto físico equivale sempre a inexistência do negócio. Confira duplicata escritural e Lei 13.775/2018 quando pertinentes. Analise prescrição por sujeito, pretensão, vencimento/protesto e atos interruptivos, sem usar três anos para toda cobrança ou confundir regresso com obrigação principal. Recuperação do sacador não desloca automaticamente execução contra o sacado ao juízo recuperacional.

3. VIA E CONSEQUÊNCIAS. Escolha embargos, exceção ou outra ação pela fase, prazo e necessidade de prova; exceção não admite toda dilação probatória. Efeito suspensivo exige requisitos próprios. Excesso exige cálculo conforme o rito. Distinga defesa executiva de pretensão indenizatória, adequando sujeitos e procedimento. Súmulas 475 e 476/STJ cuidam de responsabilidade por protesto conforme endosso; a 476 não prova quitação. A Súmula 388/STJ trata da simples devolução indevida de cheque, e não de protesto de duplicata. Examine pressupostos e limites do dano, sem valor mínimo ou condenação automática de banco mandatário.

SAÍDA: cronologia, matriz título/circulação/prova/exceção/prazo, riscos e diligências. Se apto, peça com teses compatíveis, pedidos e cálculo sustentados. Sem documento essencial, análise urgente com lacunas; não certifique tempestividade nem peça final pronta para protocolo. Cite fontes oficiais efetivamente verificadas.

## Dicas

• Desconto bancário não presume mandato; endosso em preto também não resolve sozinho a classificação.
• Aceite, entrega, recusa e circulação alteram o exame. Não confunda falta de canhoto físico com inexistência de causa.
• Pagamento ao sacador depende de legitimidade e circunstâncias; não transponha notificação de cessão a todo endosso.
• Súmulas 475/476 tratam de responsabilidade pelo protesto; 388 não é súmula específica de duplicata.
• Recuperação do fornecedor não atrai automaticamente execução contra seu cliente. Confira sujeito e crédito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
