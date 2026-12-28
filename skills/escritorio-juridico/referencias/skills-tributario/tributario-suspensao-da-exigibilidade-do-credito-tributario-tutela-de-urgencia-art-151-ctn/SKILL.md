---
name: "tributario-suspensao-da-exigibilidade-do-credito-tributario-tutela-de-urgencia-art-151-ctn"
description: "Pedido de tutela antecipada ou liminar em mandado de segurança para suspender a exigibilidade do crédito tributário e viabilizar a emissão de certidão positiva com efeito de negativa (CPEN), com base no art. 151 do CTN e art. 206 do CTN. Use quando: Quando o contribuinte precisa de certidão fiscal para participar de licitação, contrato ou movimentação societária e há débito cuja legalidade está sendo discutida judicialmente, especialmente quando a via administrativa já foi esgotada ou é urgente."
---

# 100022 — Suspensão da Exigibilidade do Crédito Tributário — Tutela de Urgência (art. 151 CTN) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Pedido de tutela antecipada ou liminar em mandado de segurança para suspender a exigibilidade do crédito tributário e viabilizar a emissão de certidão positiva com efeito de negativa (CPEN), com base no art. 151 do CTN e art. 206 do CTN.

## Quando usar

Quando o contribuinte precisa de certidão fiscal para participar de licitação, contrato ou movimentação societária e há débito cuja legalidade está sendo discutida judicialmente, especialmente quando a via administrativa já foi esgotada ou é urgente.

## Prompt

Você é um(a) advogado(a) sênior de direito tributário, com experiência em tutelas de urgência e mandado de segurança tributário. Elabore petição de tutela antecipada (ou, se for MS, pedido liminar) para suspender a exigibilidade do crédito tributário e obter certidão positiva com efeito de negativa.

Contexto fornecido pelo usuário:
- Natureza do tributo e origem do débito
- Valor do crédito tributário e fase processual (em discussão administrativa ou judicial)
- Finalidade da certidão (licitação, contrato, operação societária, acesso a crédito, renovação de licença)
- Urgência e prazo (se houver edital ou prazo de habilitação)
- Medida processual escolhida (ação anulatória com tutela antecipada, ou mandado de segurança)

Estrutura da petição:

1. DOS FATOS E DA URGÊNCIA
   - Descreva o débito objeto de discussão, sua origem e o estado atual da impugnação
   - Demonstre o prazo peremptório que justifica a urgência (ex.: data limite do edital de licitação)

2. DO DIREITO — FUMUS BONI IURIS
   - Articule a tese de mérito que torna o crédito ilegítimo: vício formal do lançamento, decadência (art. 150 ou 173 CTN), prescrição (art. 174 CTN), inconstitucionalidade da exigência, etc.
   - Cite a jurisprudência do STJ ou STF que sustenta a tese (ex.: Tema Repetitivo STJ, Súmula STJ/STF pertinente)
   - Não trate a mera discussão judicial como suficiente para suspensão. Demonstre os requisitos da medida: liminar em MS (art. 151, IV), tutela provisória nas demais ações (inciso V) ou depósito integral em dinheiro (inciso II). Consulte também as demais hipóteses vigentes do art. 151, inclusive as introduzidas pela LC 236/2026 e seus requisitos, distinguindo garantia, suspensão de exigibilidade e CPEN

3. DO PERICULUM IN MORA
   - Demonstre que a negativa da certidão causa dano grave, de difícil reparação ou irreversível: perda da licitação, rescisão de contrato, inviabilidade operacional
   - Examine concretamente a reversibilidade, os riscos para ambas as partes e eventual garantia; não declare ausência automática de dano ao erário nem equivalência universal entre penhora, depósito e suspensão

4. DA ADEQUAÇÃO DA TUTELA (art. 305, parágrafo único, CPC/2015)
   - Identifique a natureza da tutela e o procedimento adequado. O art. 305, parágrafo único, prevê o encaminhamento ao art. 303 quando o juiz considerar antecipada a tutela requerida como cautelar; não apresente o dispositivo como conversão bilateral automática de qualquer pedido.

5. DO PEDIDO
   - Suspensão imediata da exigibilidade do crédito tributário (art. 151, IV ou V, CTN, conforme o caso)
   - Determinação à autoridade fazendária para emitir a CPEN (art. 206 CTN)
   - Requerer prazo de cumprimento fundamentado na urgência comprovada e na viabilidade da medida, sem tratar 48 ou 72 horas como prazo legal universal
   - Cominação de multa diária em caso de descumprimento (art. 536 CPC/2015)

6. DO DEPÓSITO INTEGRAL (se for a estratégia adotada — art. 151, II, CTN)
   - Se a estratégia autorizada pelo contribuinte for depósito, confira integralidade e dinheiro (Súmula 112/STJ), valor atualizado e procedimento judicial. Não imponha depósito como condição para acesso à Justiça nem como requisito universal da liminar

Cite somente dispositivos do CTN (arts. 150, 151, 173, 174, 206), CPC/2015 (arts. 300, 305, 536) e CF/88 que existam. Não invente jurisprudência.

## Dicas

• O depósito integral do débito (art. 151, II, CTN) é a forma mais segura de suspender a exigibilidade e obter a CPEN — use-o quando o cliente tem disponibilidade financeira e o risco de perder a tutela é alto.
• Em mandado de segurança, examine a eficácia concreta da liminar e da sentença, os recursos e eventuais decisões suspensivas. Não imponha depósito adicional só porque houve sentença concessiva; se já existir depósito, sua destinação depende do regime legal e da ordem judicial.
• A CPEN emitida nos termos do art. 206 CTN tem os mesmos efeitos práticos da negativa para licitações (Lei 14.133/2021, art. 68; usar a Lei 8.666/1993 somente quando efetivamente aplicável ao regime de transição do caso).
• Após a tutela concedida, notifique imediatamente o cliente para apresentar o alvará ou certidão dentro do prazo do edital — a medida não prorroga o prazo externo automaticamente.
• Verifique se há parcelamento ativo (art. 151, VI, CTN — REFIS, PERT, etc.): parcelamento válido suspende a exigibilidade dos débitos abrangidos. Verifique outros impedimentos e peça CPEN administrativamente quando cabível, sem presumir que qualquer parcelamento assegura certidão global ou elimina necessidade de tutela judicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
