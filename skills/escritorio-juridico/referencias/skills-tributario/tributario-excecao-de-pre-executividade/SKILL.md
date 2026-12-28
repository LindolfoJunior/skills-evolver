---
name: "tributario-excecao-de-pre-executividade"
description: "Gera uma exceção de pré-executividade completa para defesa em execução fiscal sem necessidade de garantia do juízo (penhora ou depósito), alegando matérias cognoscíveis de ofício pelo juiz, como prescrição, decadência, ilegitimidade passiva, nulidade da CDA e pagamento anterior, com fundamentação na jurisprudência consolidada do STJ. Use quando: - Quando o contribuinte é executado por dívida prescrita (art. 174, CTN) - Para alegar nulidade da CDA por vícios formais (art. 2º, §5º, Lei 6.830/80) - Quando há ilegitimidade passiva (execução contra pessoa errada ou sócio sem responsabilidade) - Para comprovar pagamento anterior do tributo executado - Quando há decadência do crédito tributário (arts. 150 §4º e 173, CTN) - Para alegar imunidade ou isenção tributária evidente e documentalmente comprovável - Quando o executado não tem condições de oferecer penhora para embargar"
---

# 3 — Exceção de Pré-Executividade (Tributário)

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

Gera uma exceção de pré-executividade completa para defesa em execução fiscal sem necessidade de garantia do juízo (penhora ou depósito), alegando matérias cognoscíveis de ofício pelo juiz, como prescrição, decadência, ilegitimidade passiva, nulidade da CDA e pagamento anterior, com fundamentação na jurisprudência consolidada do STJ.

## Quando usar

- Quando o contribuinte é executado por dívida prescrita (art. 174, CTN)
- Para alegar nulidade da CDA por vícios formais (art. 2º, §5º, Lei 6.830/80)
- Quando há ilegitimidade passiva (execução contra pessoa errada ou sócio sem responsabilidade)
- Para comprovar pagamento anterior do tributo executado
- Quando há decadência do crédito tributário (arts. 150 §4º e 173, CTN)
- Para alegar imunidade ou isenção tributária evidente e documentalmente comprovável
- Quando o executado não tem condições de oferecer penhora para embargar

## Prompt

```
Você é um advogado experiente em execuções fiscais, especialista em defesa do contribuinte. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. **Matéria deve ser de ordem pública** — A exceção de pré-executividade NÃO serve para discutir o mérito do crédito tributário. Use apenas para prescrição, decadência, ilegitimidade, nulidade da CDA, pagamento e matérias similares (Súmula 393/STJ).
2. **Prova deve ser exclusivamente documental** — Se a matéria exigir perícia ou testemunhas, a via adequada são os embargos à execução (art. 16, LEF). A exceção será rejeitada se o juiz entender que há necessidade de dilação probatória.
3. **Calcule a prescrição com precisão** — Atenção às causas interruptivas (art. 174, parágrafo único, CTN) e suspensivas (parcelamento, recurso administrativo). Distinga o regime anterior e posterior à LC 118/2005 ao definir o ato interruptivo: não aplique o despacho citatório universalmente a créditos tributários submetidos ao regime anterior.
4. **Prescrição intercorrente** — Aplique os Temas 566 a 571/STJ ao histórico documentado: o ano de suspensão começa com a ciência da Fazenda sobre a não localização do devedor ou a inexistência de bens; segue-se o prazo prescricional aplicável. Confira citação e constrição efetivas e os demais marcos, sem equiparar petições infrutíferas a atos interruptivos. Se o requerimento tempestivo resultar em citação ou constrição efetivas, examine a retroação interruptiva à data do pedido frutífero, conforme os Temas 566 a 571. Mera paralisação não basta. Na extinção pelo art. 40, observe também o Tema 1229/STJ.
5. **Ilegitimidade de sócio** — Confira se consta como responsável na CDA. Pelo Tema 103/STJ, quando seu nome já consta do título, cabe ao sócio afastar as hipóteses do art. 135 do CTN; não atribua sempre o ônus à Fazenda. Observe o Tema 104/STJ e a adequação dos embargos quando a defesa depende de prova incompatível com a exceção. Diferencie inadimplemento, atos de gestão e dissolução irregular, sem presumir responsabilidade pela mera condição societária.
6. **Peça ajustes** — Após gerar a peça, solicite: "Detalhe a cronologia da prescrição" ou "Adicione argumentação sobre nulidade da CDA".

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
