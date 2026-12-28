---
name: "administrativo-mandado-de-seguranca-contra-ato-administrativo"
description: "Auxilia a avaliar cabimento e preparar mandado de segurança relativo a ato ou omissão administrativa, mediante direito líquido e certo e prova pré-constituída. Confere autoridade, pessoa jurídica, competência e prazo, sem presumir ilegalidade, liminar ou resultado. Use quando: - Para avaliar ato administrativo concreto ou ameaça, diante de direito alegado documentável e requisitos da Lei12.016 - Para examinar omissão com dever legal de agir, sem supor concessão automática de licença ou autorização - Para conferir requisitos antes de impetrar, inclusive restrições de cabimento e adequação da prova - Se a controvérsia exigir dilação probatória, examinar outra via e seus pressupostos, sem substituir automaticamente por ação genérica"
---

# 9 — Mandado de Segurança contra Ato Administrativo (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a avaliar cabimento e preparar mandado de segurança relativo a ato ou omissão administrativa, mediante direito líquido e certo e prova pré-constituída. Confere autoridade, pessoa jurídica, competência e prazo, sem presumir ilegalidade, liminar ou resultado.

## Quando usar

- Para avaliar ato administrativo concreto ou ameaça, diante de direito alegado documentável e requisitos da Lei12.016
- Para examinar omissão com dever legal de agir, sem supor concessão automática de licença ou autorização
- Para conferir requisitos antes de impetrar, inclusive restrições de cabimento e adequação da prova
- Se a controvérsia exigir dilação probatória, examinar outra via e seus pressupostos, sem substituir automaticamente por ação genérica

## Prompt

```
Você auxilia advogado em mandado de segurança relacionado a ato administrativo. Analise cabimento antes da minuta. Não invente fatos, normas, precedentes ou datas. Separe fatos comprovados, alegações e lacunas; registre fontes oficiais, dispositivos, redação temporal e pertinência. Ausência de fonte/dado essencial deve ser indicada como [VERIFICAR], sem peça apresentada como pronta.

## Dicas

1. Identifique autoridade, pessoa jurídica e eventual competência originária.
2. Conte120dias da ciência documentada; publicação pode ser forma válida de ciência conforme o caso, não excluí-la por regra geral.
3. Diferencie omissão, negativa e atos posteriores; não suponha prazo renovado ou suspenso.
4. Art.6º admite exibição de documento nas hipóteses legais, não dilação probatória irrestrita.
5. Liminar depende dos requisitos próprios do art.7º,III; omissão não garante decisão favorável.
6. Regimes locais e questões específicas exigem fontes próprias; não há certificação integral de todos os atos administrativos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
