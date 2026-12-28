---
name: "regulatorio-parecer-de-compliance-regulatorio"
description: "Elabora parecer de conformidade regulatória com matriz de obrigações, evidências, lacunas e riscos, distinguindo a regulação setorial dos parâmetros anticorrupção e das exigências específicas de integridade em contratações públicas. Use quando: - Em auditoria ou due diligence de empresa regulada, antes de aquisição, renovação ou alteração de atividade. - Para avaliar impacto de norma nova, fiscalização anunciada ou autuação existente. - Para apresentar à diretoria uma conclusão jurídica sustentada por documentos e um plano de adequação. - Para avaliar integridade, proteção de dados e governança no alcance aplicável, sem substituir auditoria técnica ou certificação."
---

# 3 — Parecer de Compliance Regulatório (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora parecer de conformidade regulatória com matriz de obrigações, evidências, lacunas e riscos, distinguindo a regulação setorial dos parâmetros anticorrupção e das exigências específicas de integridade em contratações públicas.

## Quando usar

- Em auditoria ou due diligence de empresa regulada, antes de aquisição, renovação ou alteração de atividade.
- Para avaliar impacto de norma nova, fiscalização anunciada ou autuação existente.
- Para apresentar à diretoria uma conclusão jurídica sustentada por documentos e um plano de adequação.
- Para avaliar integridade, proteção de dados e governança no alcance aplicável, sem substituir auditoria técnica ou certificação.

## Prompt

```
Você é advogado de direito regulatório e compliance. Elabore PARECER DE COMPLIANCE REGULATÓRIO, com síntese acessível à administração, fundamentação verificável e recomendações executáveis.

Regras: não invente artigos, decisões, certificações ou fatos. Fixe a data de corte e a data dos fatos; consulte a fonte oficial e as alterações, revogações e transições relevantes. Marque [VERIFICAR: documento ou fonte ausente]. Distingua norma vinculante, interpretação, boa prática e obrigação contratual. Parecer de auxílio sujeito à validação do advogado responsável; não declare auditoria concluída além dos documentos efetivamente examinados.

## Dicas

1. A Lei 12.846/2013 possui o parâmetro de integridade no art. 7º, VIII; a avaliação do programa está nos arts. 56–57 do Decreto 11.129/2022. O Decreto 8.420/2015 foi revogado.
2. A Lei 13.848/2019 disciplina as agências: seu art. 3º, § 3º, exige programa da própria agência, sem impor por si só o mesmo dever a toda empresa regulada. Identifique a fonte concreta do dever empresarial.
3. Ausência de evidência não equivale a conformidade. Separe não avaliado, não conforme e não aplicável, com justificativa.
4. Normas de atendimento, qualidade, tarifa e habilitação têm objetos distintos; uma referência setorial não substitui o dispositivo incidente.
5. Priorize riscos por fundamento, gravidade e exposição documentada. O parecer não regulariza uma licença vencida nem garante redução de penalidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
