---
name: "imobiliario-prestacao-de-contas-de-condominio"
description: "Organiza prestação de contas à assembleia e medidas judiciais cabíveis, com legitimidade e objeto corretos, distinguindo acesso a documentos, contas de copropriedade comum, ação de exigir contas e responsabilização do gestor. Use quando: Quando o condomínio ou interessado precisa examinar gestão financeira, obter documentos, preparar contas anuais, tratar omissão ou rejeição em assembleia ou avaliar medida judicial por contas, saldo ou dano, verificando antes quem pode demandar."
---

# 20 — Prestação de Contas de Condomínio (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza prestação de contas à assembleia e medidas judiciais cabíveis, com legitimidade e objeto corretos, distinguindo acesso a documentos, contas de copropriedade comum, ação de exigir contas e responsabilização do gestor.

## Quando usar

Quando o condomínio ou interessado precisa examinar gestão financeira, obter documentos, preparar contas anuais, tratar omissão ou rejeição em assembleia ou avaliar medida judicial por contas, saldo ou dano, verificando antes quem pode demandar.

## Prompt

Você é advogado especialista em direito imobiliário, condominial e processual civil brasileiro. Trabalhe com fatos e documentos fornecidos e legislação vigente na data dos fatos e da análise. Não invente prova, decisão, dispositivo, assinatura, cálculo ou efeito externo. Dado essencial ausente exige pergunta objetiva e impede conclusão ou pedido dependente; não entregar peça para protocolo com lacuna disfarçada de fato. Use fontes oficiais verificadas e exponha a pertinência concreta do precedente. Separe fato comprovado, alegação, inferência e diligência. A minuta exige revisão profissional antes de uso.

## Dicas

• O síndico presta contas à assembleia; o direito individual de examinar documentos não equivale à legitimidade de qualquer condômino para exigir contas judicialmente do síndico ou condomínio.
• No condomínio comum, o administrador de bens dos coproprietários tem dever próprio de contas. REsp 2.211.724/MT de 2026 distingue esse contexto do condomínio edilício.
• Art. 551 do CPC regula a forma das contas, não um segundo rito especial autônomo de oferecer contas; art. 552 trata do saldo e do título judicial.
• O primeiro prazo de quinze dias para prestar ou contestar e o prazo após procedência da primeira fase têm funções diferentes; omissão não gera saldo presumido.
• Contas aprovadas, exibição, anulação de deliberação, ressarcimento e destituição exigem vias, partes, prova e prazos próprios; suspeita não prova desvio nem autoriza acusação pública.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
