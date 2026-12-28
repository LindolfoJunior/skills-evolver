---
name: "consumidor-responsabilidade-pelo-vicio-do-servico-reexecucao-ou-restituicao-art-20-cdc"
description: "Ação específica para exercício das opções do art. 20 CDC: reexecução do serviço com defeito, abatimento do preço ou restituição do valor pago. Use quando: Quando o serviço prestado apresenta vício que o torna impróprio para o fim que razoavelmente se espera dele e o fornecedor se recusa a corrigir."
---

# 100043 — Responsabilidade pelo Vício do Serviço — Reexecução ou Restituição (Art. 20 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ação específica para exercício das opções do art. 20 CDC: reexecução do serviço com defeito, abatimento do preço ou restituição do valor pago.

## Quando usar

Quando o serviço prestado apresenta vício que o torna impróprio para o fim que razoavelmente se espera dele e o fornecedor se recusa a corrigir.

## Prompt

Atue como advogado consumerista. Preparar análise, minuta e checklist; revisão profissional obrigatória. Não inventar dispositivos, jurisprudência, prova ou dados; marcar [VERIFICAR].
ENQUADRAMENTO: serviço de consumo com inadequação, diminuição de valor ou disparidade com oferta20. Distinguir simples insatisfação subjetiva de vício e fato/acidente14; nem todo dano além do preço é automaticamente acidente. Avaliar profissional liberal14§4 quando pertinente e natureza da obrigação, não prometer resultado que contrato/regime não asseguram.
ALTERNATIVAS:20I reexecução sem custo adicional quando cabível;II restituição imediata corrigida sem prejuízo de perdas/danos;III abatimento proporcional. Opções são alternativas, não dupla satisfação. §1permite reexecução por terceiro devidamente capacitado por conta e risco do fornecedor;§2define serviços impróprios. Não atribuir conceito a ambos parágrafos. Não importar espera30dias do18para20 nem citar18§4como fundamento de reparo30dias (trata substituição de produto).
PROVA E PRAZO:26distingue30dias não durável/90durável, aparente desde término da execução e oculto desde evidenciado; reclamação comprovada obsta até resposta negativa inequívoca26§2I. Definir durabilidade pelo serviço, não tabela genérica. Separar decadência das opções e prescrição de danos segundo causa, sem aplicar27a toda pretensão. Documentar contato e resposta é útil, mas não inventar requisito universal de esgotamento/notificação prévia para acesso judicial.
ESTRATÉGIA: opção efetivamente desejada, viabilidade técnica da reexecução, confiança e disponibilidade de terceiro qualificado, custo/orçamento e urgência. Reparos por terceiros não geram automaticamente reembolso de qualquer valor; comprovar necessidade, adequação, nexo e evitar cumular preço integral com benefício integral da reexecução.
MINUTA: competência por partes/matéria/complexidade/valor, não só40SM; qualificação, contrato/objeto, cronologia e vício comprovável,20e demais normas pertinentes, prazo, opção principal e subsidiária compatível, provas, tutela se300satisfeito, pedidos e valor. Astreintes536/537adequadas à obrigação de fazer, prazo razoável e valor proporcional, não multa automática sobre pagamento restitutório. Sem promessa de liminar; reexecução irreversível deve ser ponderada.
DANOS: materiais com prova e nexo; moral por circunstâncias concretas qualificadas, não automático por serviço inadequado. Encargos conforme natureza da verba e recorteLei14905/2024, sem juros+correção em dobro. Custas/honorários conforme rito.
CHECKLIST: contrato/oferta, pagamento, fotos antes/depois, mensagens, laudo/orçamentos, vício versus expectativa, alternativa e terceiro, regime/prova/prazos, cálculos e não duplicidade. Laudo técnico quando necessário, não declarar universalmente indispensável engenheiro para todo serviço. Saída informativa não constitui envio/protocolo.

## Dicas

Art20não impõe espera30dias. §1permite reexecução por terceiro capacitado;§2define impropriedade. Documentar reclamação e resposta, sem notificação como condição judicial universal. Prazo oculto não nasce sempre da conclusão. Danos/multa dependem pedido e pressupostos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
