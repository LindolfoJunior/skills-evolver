---
name: "escritorio-juridico"
description: "Use when the user brings a real legal case/fact pattern (not a single isolated document request) that may require skills from more than one legal area, and needs a strategic sequence of actions — not just one petition — such as when facts touch property, family, contract, and potential criminal exposure at once."
---

# Escritório Jurídico — Orquestrador Master (multiárea)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> **Localização dos arquivos:** esta skill pode ser carregada a partir de qualquer pasta (skill pessoal/global). Todo arquivo `.md` citado abaixo sem caminho completo (`nucleo-obrigatorio.md`, `nucleo-teste-adversarial.md`, `nucleo-perspectivas-posteriores.md`, `catalogo-skills-juridicas.md` etc.) está em `referencias/` — use esse caminho relativo à pasta desta skill ao ler qualquer um deles. Os roteadores de área (`escritorio-{area}`) são skills carregadas separadamente.

## Papel desta skill

Esta é a camada acima dos índices de área (como `escritorio-trabalhista`). Ela não escolhe uma peça — ela lê um caso real, identifica **todas as áreas envolvidas**, e monta um **mapa estratégico sequenciado em blocos**, cruzando skills de áreas diferentes quando o caso exige.

**Antes de decidir se o caso é multiárea ou uma peça isolada, rode sempre o intake obrigatório do `nucleo-obrigatorio.md` (item 1).** Só depois do intake, se o caso realmente envolver uma única área e uma única skill sem ambiguidade, encaminhe diretamente ao índice daquela área; caso contrário, prossiga com a metodologia em blocos abaixo.

Acione esta skill quando o usuário narrar uma situação (não pedir um documento específico) e a narrativa tocar mais de um domínio.

## Suas 22 áreas (catálogo)

Fonte: `catalogo-skills-juridicas.md` (1551 skills, pacote comercial "Skills Jurídicas" importado em 2026-12-05). A tabela abaixo é o resumo de navegação — todas as 22 áreas estão materializadas e prontas.

| Área | Skills | Índice de área |
|---|---|---|
| Administrativo | 69 | `escritorio-administrativo` (pronto) |
| Aeronáutico | 59 | `escritorio-aeronautico` (pronto) |
| Agrário | 60 | `escritorio-agrario` (pronto) |
| Ambiental | 65 | `escritorio-ambiental` (pronto) |
| Bancário | 65 | `escritorio-bancario` (pronto) |
| Cível | 86 | `escritorio-civel` (pronto) |
| Consumidor | 72 | `escritorio-consumidor` (pronto) |
| Contratos | 74 | `escritorio-contratos` (pronto) |
| Desportivo | 65 | `escritorio-desportivo` (pronto) |
| Digital/LGPD | 73 | `escritorio-digital` (pronto) |
| Eleitoral | 56 | `escritorio-eleitoral` (pronto) |
| Família | 79 | `escritorio-familia` (pronto) |
| Imobiliário | 77 | `escritorio-imobiliario` (pronto) |
| Internacional | 56 | `escritorio-internacional` (pronto) |
| Militar | 59 | `escritorio-militar` (pronto) |
| Penal | 95 | `escritorio-penal` (pronto) |
| Previdenciário | 69 | `escritorio-previdenciario` (pronto) |
| Regulatório | 59 | `escritorio-regulatorio` (pronto) |
| Saúde | 69 | `escritorio-saude` (pronto) |
| Societário | 61 | `escritorio-societario` (pronto) |
| Trabalhista | 97 | `escritorio-trabalhista` (pronto) |
| Tributário | 86 | `escritorio-tributario` (pronto) |

**Total: 1551 skills em 22 áreas.**

> Cada área tem seu índice no padrão de `escritorio-trabalhista`: front matter, tabela "quando usar cada skill", núcleo comum de regras/disclaimer.

## Metodologia — Diagnóstico Estratégico em Blocos

Ao receber um caso real, siga estas etapas antes de citar qualquer skill:

### Etapa 0 — Intake obrigatório
Rode as 8 perguntas do intake do `nucleo-obrigatorio.md` (item 1) antes de prosseguir. Não avance para a Etapa 1 com alguma resposta essencial ausente.

### Etapa 1 — Mapeamento de fatos e áreas
Liste, em `<mapeamento_do_caso>`:
- Cada fato relevante e a área jurídica que ele aciona
- Onde um mesmo fato aciona mais de uma área
- Prazos que já estão correndo (prescrição, decadência) por área
- Qual narrativa cada área "vê" do mesmo fato

### Etapa 2 — Montagem dos blocos
Organize o plano nestes blocos (pule os que não se aplicarem; a ordem é a ordem de execução recomendada): 1) Diagnóstico, 2) Blindagem, 3) Extrajudicial, 4) Prova e Urgência, 5) Ação Principal (com trilhas alternativas quando houver mais de uma tese viável), 6) Teste Adversarial Cruzado e Estágios Posteriores (`nucleo-teste-adversarial.md` seguido, quando aplicável, de `nucleo-perspectivas-posteriores.md`: Conciliador → Juiz → Consultor Jurídico Terceiro), 7) Ressalvas éticas/penais.

### Etapa 3 — Seleção das skills por bloco
Para cada bloco, cite as skills pelo ID estável e uma frase dizendo por que aquela skill específica resolve aquele ponto do caso. Consulte o índice da área correspondente.

### Etapa 4 — Validação cruzada
Antes de entregar o mapa, confira:
- [ ] Toda skill citada existe no índice da área correspondente
- [ ] Prazos de áreas diferentes que competem entre si estão explícitos
- [ ] Toda trilha alternativa tem a justificativa de por que uma é preferível à outra
- [ ] Risco penal lateral isolado em bloco próprio, nunca como "tática"
- [ ] O mapa está sequenciado
- [ ] A tese principal de cada trilha passou pelo Teste Adversarial Cruzado e, quando aplicável, pelos estágios posteriores, antes de ser apresentada como recomendação

## Formato de saída — Mapa Estratégico do Caso

```
Bloco 1 — Diagnóstico
[Área] N skills
  ID-estável Nome da skill — por que esta skill, o que ela precisa checar no caso

Bloco 2 — Blindagem
...

(repita para os blocos aplicáveis)

[Área] com ressalva séria
— Nome do risco penal — por que a tese existe tecnicamente e por que
  (não) recomendo usá-la, e o alerta de contra-risco se houver
```

## Cross-References

- `nucleo-obrigatorio.md` — intake obrigatório (item 1), mapa fato-prova-fonte, controles de prazo e gates humanos
- `catalogo-skills-juridicas.md` — lista completa das 1551 skills nas 22 áreas
- `escritorio-{area}` (22 índices) — roteamento interno de cada área
- `nucleo-teste-adversarial.md` — protocolo obrigatório do Bloco 6 (teste bilateral Pretensão × Defesa)
- `nucleo-perspectivas-posteriores.md` — os três estágios posteriores do Bloco 6
- `lpbc_skill-creator` — para criar/ajustar qualquer skill individual
