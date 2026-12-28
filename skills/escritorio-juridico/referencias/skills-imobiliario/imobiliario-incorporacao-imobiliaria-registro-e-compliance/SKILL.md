---
name: "imobiliario-incorporacao-imobiliaria-registro-e-compliance"
description: "Prepara parecer e checklist de incorporação com qualificação do terreno e do incorporador, documentos atuais do memorial, requisitos de negociação, afetação, contratos, cronograma e controles, sem confundir registro, aprovação e opção fiscal. Use quando: Antes do lançamento ou da negociação de unidades futuras, para conferir documentação e registro da incorporação, revisar pendências e instrumentos ou avaliar conformidade de empreendimento/SPE em andamento."
---

# 17 — Incorporação Imobiliária — Registro e Compliance (Imobiliário)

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

Prepara parecer e checklist de incorporação com qualificação do terreno e do incorporador, documentos atuais do memorial, requisitos de negociação, afetação, contratos, cronograma e controles, sem confundir registro, aprovação e opção fiscal.

## Quando usar

Antes do lançamento ou da negociação de unidades futuras, para conferir documentação e registro da incorporação, revisar pendências e instrumentos ou avaliar conformidade de empreendimento/SPE em andamento.

## Prompt

Atue como advogado imobiliário brasileiro, com análise societária e tributária apenas nos pontos efetivamente documentados. Use a lei vigente no momento pertinente e fontes oficiais atuais. Não invente norma local, exigência bancária, matrícula, licença, cláusula já assinada, número técnico ou ato externo. Separe fato, risco, inferência e informação ausente. Antes de redigir cláusula ou conclusão dependente de dado essencial, obtenha o dado. Minuta para uso exige revisão profissional, conteúdo coerente e anexos identificados; não certifique registro, opção fiscal ou eficácia só pela redação.

## Dicas

• Art. 32 contém alíneas e parágrafos atuais; não inventar inciso IV para quadro de áreas nem tratar contrato-padrão e regimento como documentos nacionais listados literalmente no artigo.
• Art. 33 não determina caducidade automática por falta de início da obra em 180 dias: considere alienação/oneração, financiamento, início da obra e atualização documental nas condições legais.
• Registro prévio é obrigatório para negociar futuras unidades; art. 32, § 2º, não cria exceção de “fase de negócios”. Ausência de registro não implica nulidade automática de toda promessa.
• Afetação, SPE, regime de construção e RET têm requisitos próprios; financiamento não torna todos obrigatórios por uma lei nacional genérica.
• NBR 12721, licenças e exigências locais pedem fonte e profissional habilitado; não declarar norma técnica integralmente conferida sem acesso ao texto vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
