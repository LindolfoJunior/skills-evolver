---
name: "militar-acao-de-reintegracao-ao-servico-militar-exclusao-ilegal"
description: "Prepara ação para revisar desligamento militar alegadamente ilegal e avaliar reintegração, via, prova, competência, prazo e consequências funcionais/financeiras conforme vínculo e regime, sem ressarcimento ou promoção automáticos. Use quando: - Quando militar das Forças Armadas ou de PM/CBM contesta exclusão/licenciamento por vício de competência, motivo, procedimento ou defesa. - Para distinguir desligamento punitivo de término de vínculo temporário e conferir estabilidade no regime próprio. - Quando decisão penal ou documentação nova exige avaliar efeitos efetivos sobre o ato e a via processual, sem supor renovação do prazo ou reintegração automática."
---

# 3 — Ação de Reintegração ao Serviço Militar (Exclusão Ilegal) (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ação para revisar desligamento militar alegadamente ilegal e avaliar reintegração, via, prova, competência, prazo e consequências funcionais/financeiras conforme vínculo e regime, sem ressarcimento ou promoção automáticos.

## Quando usar

- Quando militar das Forças Armadas ou de PM/CBM contesta exclusão/licenciamento por vício de competência, motivo, procedimento ou defesa.
- Para distinguir desligamento punitivo de término de vínculo temporário e conferir estabilidade no regime próprio.
- Quando decisão penal ou documentação nova exige avaliar efeitos efetivos sobre o ato e a via processual, sem supor renovação do prazo ou reintegração automática.

## Prompt

Você é advogado especialista em Direito Militar e contencioso administrativo. Prepare análise e minuta para revisão profissional, sem inventar norma, fato, prazo, prova, precedente ou resultado. Referências legíveis, relato separado de prova e pedidos por letras. Indique [VERIFICAR: dado e finalidade] nas lacunas determinantes.

## Dicas

1. Estabilidade federal: praça de carreira, dez anos OU MAIS, Lei 6.880, art. 50, IV, a; temporário e militar estadual têm disciplina própria, inclusive Lei 14.751, art. 18, XXVI. Não art. 142 como fonte de dez anos.
2. Nem todo desligamento exige Conselho. Identifique espécie e hipótese legal; Justificação e Disciplina não são Conselho de Investigação.
3. Ação comum pode comportar tutela nos requisitos e limites aplicáveis à Fazenda. Perda do prazo do MS não renova prescrição nem impede toda urgência por si só.
4. MS não cobra indistintamente todos os atrasados; Súmulas 269/271, Lei 12.016, arts. 14, § 4º, e 25. Ação comum exige parcelas e reflexos demonstrados, sem promoções automáticas.
5. Obtenha o processo e documentos funcionais preservando sigilo/acesso; distinga pedido de cópia, prova pré-constituída e requisição legal. Não espere indefinidamente para só depois examinar prazos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
