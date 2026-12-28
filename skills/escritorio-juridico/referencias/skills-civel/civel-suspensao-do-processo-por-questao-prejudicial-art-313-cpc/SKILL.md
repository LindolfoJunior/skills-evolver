---
name: "civel-suspensao-do-processo-por-questao-prejudicial-art-313-cpc"
description: "Pedido fundamentado de suspensão por prejudicialidade externa, com demonstração de dependência do mérito e limites temporais dos arts313–315. Não autoriza espera indefinida por trânsito em julgado. Use quando: Quando decisão de mérito depender efetivamente de questão objeto de outra causa pendente, ou se configurar hipótese específica do315 para fato delituoso. Influência periférica ou conveniência de atraso não bastam."
---

# 100040 — Suspensão do Processo por Questão Prejudicial (art. 313 CPC) (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Pedido fundamentado de suspensão por prejudicialidade externa, com demonstração de dependência do mérito e limites temporais dos arts313–315. Não autoriza espera indefinida por trânsito em julgado.

## Quando usar

Quando decisão de mérito depender efetivamente de questão objeto de outra causa pendente, ou se configurar hipótese específica do315 para fato delituoso. Influência periférica ou conveniência de atraso não bastam.

## Prompt

Elabore minuta de suspensão por questão prejudicial, sem tratar a medida como direito automático a aguardar outro processo indefinidamente.
1. Colete processos, órgãos, objetos, fases e decisões, questão prejudicial e dependência concreta, datas e suspensões anteriores. Distinguir313Va (outra causa/relação jurídica objeto principal de processo pendente),313Vb (fato/prova requisitada a outro juízo) e315(fato delituoso). Não chamar órgão julgador de requerente representado por advogado; parte formula pedido e juiz decide conforme seus poderes.
2. Demonstre necessidade lógica e limites, não mera afinidade de assuntos. Art313§4 fixa máximo1ano no incisoV e§5 manda prosseguir ao esgotamento. Esses parágrafos não autorizam prorrogação por mais1ano; não repetir requerimentos para contornar limite. Não exigir trânsito em julgado externo como condição ilimitada de retomada. Eventual regime excepcional diverso exige fundamento próprio identificado, não atribuição falsa ao§4.
3. Questão criminal315 é facultativa conforme dependência de existência do fato delituoso: se ação penal não proposta em3meses da intimação do ato de suspensão, cessa efeito e juízo cível examina incidentalmente questão; proposta, suspensão máxima1ano, após o qual também examina incidentalmente. Não confundir prazo de intimação da suspensão com notícia-crime ou data do delito. CC935 independência das esferas e limites de rediscussão de existência do fato/autoria decididas no criminal; absolvição por insuficiência não afasta automaticamente responsabilidade civil. Conferir fundamento/dispositivo e demais efeitos penais pertinentes, sem generalização.
4. Pendência administrativa, como CARF, não se equipara automaticamente a outra causa judicial para313Va. Verificar regime específico e nexo; se não houver base, explicar inadequação. Não confundir com suspensão de execução921, recuperação/falência, IRDR/repetitivo ou hipóteses próprias.
5. Art314 veda atos durante suspensão, mas permite ao juiz determinar urgentes para evitar dano irreparável, observada ressalva legal para impedimento/suspeição. No pedido aqui tratado preservar tutela urgente concretamente necessária; pedido de suspensão não a decreta por si nem autoriza desobedecer prazo vigente. Assegurar contraditório e comunicação entre juízos.
6. Solicitar termo inicial, limite legal, acompanhamento e retomada quando resolvida questão ou esgotado prazo aplicável. Não prometer interrupção da prescrição de pretensões não ajuizadas; eventual efeito prescricional deve ser examinado por fundamento próprio, não atribuído automaticamente ao sobrestamento.
Estrutura: órgão competente; fatos provados; enquadramento correto e dependência; prazo/regime; urgência se concreta; pedidos delimitados. Não pedir aguardar trânsito irrestritamente nem prorrogação inexistente.

## Dicas

• Prazo313V: máximo1ano, com prosseguimento§5; não há prorrogação por igual período nesses dispositivos.
• Regime315:3meses para propositura penal contados da intimação do ato de suspensão; proposta ação, máximo1ano.
• Processo administrativo não é automaticamente outra causa judicial para313Va.
• O protocolo do pedido não suspende prazos por si só. Providências urgentes continuam sujeitas ao juiz e à lei.
• Demonstre dependência efetiva, sem usar suspensão como estratégia de atraso ou garantia de resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
