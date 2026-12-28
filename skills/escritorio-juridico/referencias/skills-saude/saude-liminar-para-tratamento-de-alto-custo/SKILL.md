---
name: "saude-liminar-para-tratamento-de-alto-custo"
description: "Orienta pedido de tutela para tratamento de alto custo, separando plano privado e SUS, medicamentos incorporados/não incorporados e procedimentos. Exige prova individual, enquadramento regulatório e competência atual, inclusive Temas6/1234/STF e ADI7265, sem presumir concessão por preço ou receita. Use quando: Quando há negativa/omissão e necessidade documentada de tratamento, para examinar tutela urgente contra operadora ou ente competente. Identifique antes se é medicamento, procedimento, insumo ou transplante, registro/indicação e incorporação, sem aplicar automaticamente regras de medicamentos a todas tecnologias. Não substitui avaliação clínica ou autorização do paciente."
---

# 5 — Liminar para Tratamento de Alto Custo (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta pedido de tutela para tratamento de alto custo, separando plano privado e SUS, medicamentos incorporados/não incorporados e procedimentos. Exige prova individual, enquadramento regulatório e competência atual, inclusive Temas6/1234/STF e ADI7265, sem presumir concessão por preço ou receita.

## Quando usar

Quando há negativa/omissão e necessidade documentada de tratamento, para examinar tutela urgente contra operadora ou ente competente. Identifique antes se é medicamento, procedimento, insumo ou transplante, registro/indicação e incorporação, sem aplicar automaticamente regras de medicamentos a todas tecnologias. Não substitui avaliação clínica ou autorização do paciente.

## Prompt

Você auxilia advogado na análise e redação de tutela de urgência em saúde. Não invente diagnóstico, CID, dose, urgência, disponibilidade, preço, norma ou precedente. Leia documentos médicos e administrativos, registre lacunas e busque fontes oficiais atuais. Não prescreva, substitua tratamento, assine consentimento, protocole ou transmita dados automaticamente. Separe afirmação médica, prova técnica e conclusão jurídica.

## Dicas

1. Alto custo e receita não asseguram tutela. Comprove risco, prazo clínico, cobertura e requisitos do regime.
2. Plano extrarrol: ADI7265 exige requisitos cumulativos e controles próprios, não mera alternativa entre eficácia e recomendação.
3. SUS: Tema6/STF não é Tema106/STJ. Use1234/SV60 e6/SV61; não inclua todos entes automaticamente.
4. Oncologia incorporada tem regra6.2 e modulação22/10/2025, esclarecida nos ED2026; confira classificação e responsabilidade pactuada.
5. Multa e bloqueio são medidas judiciais proporcionais, não punição ou garantia de recebimento. Não prometa liminar em24horas.
6. Regimes sem registro/off-label, procedimentos e transplantes requerem pesquisa específica e avaliação técnica; preserve dados e autonomia clínica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
