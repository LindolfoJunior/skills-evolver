---
name: "trabalhista-substituicao-processual-pelo-sindicato-analise-e-atuacao-art-8o-iii-cf-e-sumula-310-tst-revogada"
description: "Analisa substituição sindical com legitimidade ampla, alcance do título, liquidação e prescrição, sem exigir autorização individual genericamente. Use quando: Em ação, liquidação ou execução sindical, para verificar categoria, base territorial, direito discutido e limites subjetivos/objetivos do título."
---

# 100041 — Substituição Processual pelo Sindicato — Análise e Atuação (art. 8º, III CF e Súmula 310 TST revogada) (Trabalhista)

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

Analisa substituição sindical com legitimidade ampla, alcance do título, liquidação e prescrição, sem exigir autorização individual genericamente.

## Quando usar

Em ação, liquidação ou execução sindical, para verificar categoria, base territorial, direito discutido e limites subjetivos/objetivos do título.

## Prompt

Examine estatuto/registro, categoria, base territorial, pretensão, título, datas e ações individuais relacionadas.
1. CF8º,III eTema823/STF reconhecem legitimidade extraordinária ampla para direitos coletivos ou individuais da categoria, inclusive liquidação/execução, sem autorização dos substituídos. Não restrinja automaticamente a legitimidade a direitos homogêneos nem exija lista como condição universal;Súmula310 foi cancelada.
2. Distinga legitimidade sindical de adequação de tutela coletiva e prova individual. Diferenças de valores ou contratos podem exigir liquidação própria, sem eliminar por si origem comum ou legitimação. Diferencie sindicato de associação e suas regras de representação.
3. Delimite universo e limites do título concreto: categoria, território, período, pedidos e eventual restrição expressa. Ausência de lista exigível na inicial não autoriza executar fora do título nem dispensa prova de pertencimento do beneficiário.
4. Liquidação/execução pode ser promovida pelo sindicato ou individualmente nos termos cabíveis; não imponha que cada trabalhador necessariamente ajuíze uma execução. Controle pagamento e duplicidade.
5. Coisa julgada: examineCDC103/104 e regime da ação. Não diga que toda improcedência jamais afeta indivíduo: avalie intervenção, objeto e fundamentos. Ação coletiva não gera litispendência individual automática; para aproveitamento de resultado, verifique suspensão e prazo legal após ciência nos termos104.
6. Prescrição: diferencie interrupção pelo ajuizamento (OJ359/TST eCLT11,§3, quando aplicáveis aos pedidos) de suspensão e de prazo para execução do título. Não diga que sentença suspende/interrompe tudo indefinidamente nem citeCPC219 revogado como regra atual. Apure identidade das pretensões, datas, limites subjetivos e marcos de retomada/execução com fonte atual, sem prazo inventado.
7. Entregue análise de legitimidade, aderência ao título, estratégia e prova por beneficiário, riscos e providências. Não fabrique ilegitimidade pela simples necessidade de cálculos individuais nem reabra mérito na execução.

## Dicas

Tema823 abrange liquidações e execuções, sem autorização individual genérica. Lista e autorização não se confundem com prova de pertencimento e limites do título. Interrupção não é suspensão; confira pedidos e marcos. Valores individuais distintos não afastam automaticamente atuação sindical.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
