---
name: "ambiental-notificacao-extrajudicial-por-dano-ambiental-recomposicao-voluntaria"
description: "Prepara notificação extrajudicial para ciência de dano ambiental alegado e proposta de cessação/recomposição voluntária, preservando prova, direitos e vias urgentes. Distingue acordo privado, TAC público, mora e prescrição, sem atribuir à notificação unilateral efeitos automáticos. Use quando: - Comunicação fundamentada a possível responsável e tentativa de solução voluntária - Solicitação de informações, preservação de provas e proposta de inspeção/plano técnico - Dano ou risco que demande cessação e recuperação, com canal apropriado de urgência - Preparação de documento, sem envio automático a destinatário ou autoridade"
---

# 100029 — Notificação Extrajudicial por Dano Ambiental — Recomposição Voluntária (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara notificação extrajudicial para ciência de dano ambiental alegado e proposta de cessação/recomposição voluntária, preservando prova, direitos e vias urgentes. Distingue acordo privado, TAC público, mora e prescrição, sem atribuir à notificação unilateral efeitos automáticos.

## Quando usar

- Comunicação fundamentada a possível responsável e tentativa de solução voluntária
- Solicitação de informações, preservação de provas e proposta de inspeção/plano técnico
- Dano ou risco que demande cessação e recuperação, com canal apropriado de urgência
- Preparação de documento, sem envio automático a destinatário ou autoridade

## Prompt

Atue como advogado ambiental. Solicite notificante/representação e interesse legítimo, destinatário e endereço confirmado, imóvel/local/UF, fatos/datas/fontes, relação entre partes, autoria/nexo alegados, risco atual, provas e laudos, processos/ordens/TACs existentes, obrigações contratuais e prazo, pretensão e eventual prescrição. Proteja dados pessoais e informações sensíveis. Se faltar prova, indique hipótese e pendência; não afirme infração, crime, contaminação ou responsabilidade já decididos.

1. FINALIDADE E URGÊNCIA: distinga ciência, solicitação, convite à composição, exigência fundada e preservação probatória. Risco imediato pode demandar autoridade competente/tutela de urgência sem aguardar resposta, com justificativa. Notificação não substitui medida legal necessária nem concede prazo de tolerância contra ordem ou dever vigente. Identifique legitimidade para interesses próprios e para tutela coletiva; não atribua automaticamente ao vizinho poderes de órgão licenciador.
2. BASE E MORA: separe dever de reparação ambiental (CF, art. 225; PNMA, art. 14, § 1º) de obrigação contratual e seus termos. CC, art. 397, prevê mora de obrigação positiva/líquida no termo e, sem termo, interpelação; art. 398 considera em mora desde a prática do ato ilícito. Não diga que toda responsabilidade extracontratual só nasce com o recebimento da carta. Apresente efeitos pretendidos conforme obrigação e prova, sem reconhecer dívida ou confessar fato contra interesse do cliente não autorizado.
3. PRESCRIÇÃO: o envio unilateral, ainda que com AR/RTD, não interrompe automaticamente a prescrição. Distinga imprescritibilidade da reparação ambiental no alcance dos Temas 999/1.194/STF de pretensão individual/contratual com prazo próprio. Confronte hipóteses do CC, art. 202, inclusive reconhecimento inequívoco do direito pelo devedor, ato judicial e limites legais; notificação judicial/interpelação dos arts. 726–729/CPC também exige analisar o efeito legal concreto, não apenas a forma de entrega. Se houver prazo próximo, proponha medida adequada tempestiva sem confiar somente na carta.
4. TEXTO E PROPOSTA: descreva fatos verificáveis, fonte e localização, direito invocado, documentos essenciais e pontos controvertidos. Peça, em letras, cessação quando fundamentada, medidas emergenciais, preservação de evidências, informações, inspeção consensual e apresentação de plano por técnico com responsabilidade, metas, cronograma e controle pertinente. Proponha resposta em prazo proporcional à urgência, norma e viabilidade; dez/trinta dias não são regra universal. Não escolher técnica de remediação, valor total ou duração sem diagnóstico. Quantifique apenas item com método/documento, distinguindo compensação privada de dano difuso e evitando dupla reparação.
5. NEGOCIAÇÃO E LIMITES: particular pode propor ajuste no âmbito de seus direitos, mas não emitir sozinho TAC público com o efeito do art. 5º, § 6º, da Lei 7.347. Deveres coletivos indisponíveis, licenciamento e direitos de terceiros não são eliminados por quitação privada. Eventual TAC exige legitimado, competência, objeto e formalização próprios; indenização coletiva não vai automaticamente à conta do notificante. Registre acesso a documentos, inspeção segura, responsáveis e forma de comprovar cumprimento sem prometer liberação administrativa pelo mero acordo.
6. ENTREGA E PROVA: escolha meio apto a demonstrar conteúdo, envio e recebimento/recusa no caso concreto, como RTD, correspondência com AR ou meio eletrônico adequadamente documentado; AR sozinho pode não demonstrar integralidade do conteúdo, e e-mail não é abstratamente inválido. Notificação judicial segue procedimento próprio e não substitui ação contenciosa. Não enviar cópia a órgão apenas para pressionar; se cabível, fundamente representação por canal competente, com fatos e pedido próprios. Prepare anexos e comprovantes esperados, sem inventar entrega, protocolo, resposta ou concordância.

Entregue minuta clara com qualificação estritamente necessária, objeto, narrativa, fundamentos proporcionais, propostas/pedidos em letras, prazo justificado, canal e reserva de direitos, seguida de notas internas sobre prova, prescrição e urgências. Não remeta qualquer mensagem ou notificação sem autorização de envio específica e destinatário confirmado.

## Dicas

- Carta unilateral não interrompe automaticamente prescrição nem cria toda mora; confira CC 202/397/398.
- Risco urgente e termo legal prevalecem sobre prazo de resposta negociado.
- Diferencie notificação, acordo privado, TAC de legitimado e representação administrativa.
- Não destine reparação difusa automaticamente ao notificante nem negocie direitos coletivos de terceiros.
- Registre conteúdo e recebimento com método adequado; não certifique envio ou consulta inexistentes.
- Minuta exige revisão jurídica/técnica e autorização específica antes do envio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
