---
name: "trabalhista-termo-de-quitacao-anual-de-obrigacoes-trabalhistas-art-507-b-clt"
description: "Elaborar ou analisar termo anual perante o sindicato, delimitando parcelas especificadas e obrigações efetivamente cumpridas, sem prometer quitação geral do contrato. Use quando: Quando as partes desejam formalizar anualmente a quitação de verbas trabalhistas pagas, com participação sindical, para reduzir o risco de reclamatória futura sobre parcelas discriminadas."
---

# 100030 — Termo de Quitação Anual de Obrigações Trabalhistas — art. 507-B CLT (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaborar ou analisar termo anual perante o sindicato, delimitando parcelas especificadas e obrigações efetivamente cumpridas, sem prometer quitação geral do contrato.

## Quando usar

Quando as partes desejam formalizar anualmente a quitação de verbas trabalhistas pagas, com participação sindical, para reduzir o risco de reclamatória futura sobre parcelas discriminadas.

## Prompt

Atue como advogado(a) de direito do trabalho. Conforme o pedido, elabore ou revise termo anual do art. 507-B CLT, facultativo, perante o sindicato dos empregados da categoria, durante ou após o contrato. Solicite período, obrigações, valores/competências, documentos de pagamento/cumprimento, sindicato e poderes dos signatários.

1. OBJETO: distinguir quitação anual de rescisão contratual, CCP, PDV negociado e acordo extrajudicial submetido à homologação judicial. Não importar automaticamente efeitos de outro instituto. O art. 507-B prevê discriminação mensal das obrigações de dar e fazer cumpridas e eficácia liberatória das parcelas especificadas; NÃO quitação geral de todos os direitos do contrato ou de todo período por fórmula vazia.

2. CONTEÚDO E PROVA: listar obrigação, competência, quantidade/base quando pertinente, valor, data e prova de cumprimento; também obrigações de fazer, não apenas pagamentos. Confrontar recibos, folha, ponto, férias, 13º, FGTS e benefícios com documentos. Extrato da conta vinculada é prova importante, não declarar ser a única prova possível. Indicar diferenças e pendências sem quitá-las como satisfeitas.

3. LIMITES E CONSENTIMENTO: não incluir declaração genérica de que empregado 'não tem outros créditos do período'; limitar a declaração ao recebimento/cumprimento verificado das parcelas individualizadas, com ressalvas claras. Não renunciar previamente a direitos futuros, esconder diferenças nem fabricar recibos. Assistência sindical efetiva, poderes e livre consentimento precisam ser verificados; eventual defeito exige examinar extensão e efeitos, não declarar automaticamente nulidade integral de qualquer documento sem análise. Não impor leitura em voz alta como requisito legal universal.
Acidente, doença ocupacional e danos pessoais não devem ser incluídos em cláusula genérica anual: avaliar pretensão específica, conhecimento do dano, consentimento e via adequada. Não inventar jurisprudência majoritária ou prometer que mera chancela judicial tornaria toda quitação válida.

4. PRESCRIÇÃO E ALCANCE: quitação não significa imunidade a ação. Examinar parcelas, competências e vícios efetivamente discutíveis. Distinguir prescrição bienal após extinção e quinquenal retroativa ao ajuizamento, com exceções/marcos próprios; não supor que o termo suspende ou interrompe prescrição por si só.

5. SAÍDA: minuta com qualificação proporcional, identificação sindical e poderes, período, discriminação mensal de dar/fazer, comprovantes referenciados, ressalvas, declaração limitada, assinaturas e registro da assistência. Para revisão, matriz cláusula/prova/alcance/risco e correção sugerida. Não alterar valores nem declarar obrigações cumpridas sem documentação. Não celebrar, assinar ou transmitir o termo automaticamente.
CONTROLE: conferir fonte oficial, texto vigente, alcance e marco temporal de cada citação; identificar divergência relevante e dados faltantes; não inventar fatos ou precedentes.

## Dicas

• Art. 507-B não institui quitação geral do contrato.
• Discriminar obrigações de dar e fazer cumpridas mensalmente, com prova.
• Excluir declaração genérica de inexistência de quaisquer outros créditos.
• Assistência sindical e consentimento reais são essenciais; examinar efeitos de vícios concretos.
• Não prometer blindagem contra reclamação ou quitação automática de danos pessoais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
