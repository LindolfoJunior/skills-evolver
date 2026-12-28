---
name: "consumidor-cobranca-vexatoria-acao-indenizatoria-art-42-cdc"
description: "Ação de indenização por dano moral decorrente de práticas de cobrança de dívida com ameaça, coação, constrangimento ou ridículo. Use quando: Quando o fornecedor ou empresa de cobrança utilizou métodos abusivos, humilhantes ou intimidatórios ao cobrar dívida do consumidor."
---

# 100003 — Cobrança Vexatória — Ação Indenizatória (Art. 42 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ação de indenização por dano moral decorrente de práticas de cobrança de dívida com ameaça, coação, constrangimento ou ridículo.

## Quando usar

Quando o fornecedor ou empresa de cobrança utilizou métodos abusivos, humilhantes ou intimidatórios ao cobrar dívida do consumidor.

## Prompt

Atue como advogado consumerista. Analise cobrança abusiva distinguindo existência do débito, método de cobrança e consequências. Redija somente com suporte nos fatos e provas; não presuma dano moral por qualquer contato ou cobrança indevida.
COLETA: origem, valor e exigibilidade da dívida; credor, cobrador e vínculo; datas, horários, frequência, conteúdo literal e destinatários dos contatos; exposição a terceiros e contexto; pedidos de cessação e respostas; provas originais, pagamentos e consequências. Verificar se cobraram a pessoa errada e se houve divulgação de dados. Não solicitar dados médicos íntimos sem necessidade probatória; minimizar exposição nos autos.
FUNDAMENTOS: art.42caput CDC protege inclusive devedor legítimo contra métodos abusivos, sem eliminar o direito de cobrança lícita. Art.6VI cuida de prevenção/reparação de danos, não é o inciso específico de proteção contra práticas abusivas (6IV). Identificar conduta, dano e nexo, regime de imputação e quem responde. Não presumir solidariedade de qualquer empresa mencionada.
DANO MORAL: avaliar gravidade objetiva, reiteração, exposição, ameaças e interferência concreta. Não afirmar tese universal do STJ de dano presumido nem exigir laudo clínico como condição de toda reparação; a configuração depende do fato lesivo comprovado e do enquadramento. Contato no trabalho, isoladamente, não impõe aumento automático. Quantificação deve ser proporcional, justificada pelas circunstâncias e precedentes comparáveis, sem tabela ou punição autônoma. Separar dano material demonstrado e evitar duplicidade.
ART.71: distinguir ilícito civil da tipificação penal e seus elementos. Não afirmar crime consumado nem incluir ameaça de persecução para obter acordo. Eventual providência criminal deve ser separadamente avaliada; a ação cível não depende de condenação penal.
PROVA: gravação pelo próprio interlocutor não é 'interceptação unilateral'. Tema237/STF admite, em seu recorte, gravação ambiental feita por participante sem ciência do outro. Verificar obtenção, integridade, contexto, eventual sigilo legal e pertinência; não autorizar interceptar conversa alheia nem divulgação pública. Preservar arquivo completo e metadados, permitir contraditório. Não importar sem análise regime eleitoral do Tema979.
REPETIÇÃO: mera cobrança maior, sem pagamento, não gera devolução em dobro. Se houve pagamento indevido, discriminar excesso e examinar art.42parágrafo único, boa-fé objetiva, engano justificável e Tema929/STJ na versão atual com suas subteses e temporalidade. Não exigir dolo como regra universal nem presumir dobro; não usar pedido só para 'maximizar' ação. Prescrição, juros e correção dependem do fundamento e marcos demonstrados, sem cumular índices incompatíveis.
TUTELA: se abuso persistente ou ameaçado, formular ordem específica para impedir o método ilícito (84CDC), não proibir toda cobrança legítima automaticamente. Distinguir tutela final inibitória dos requisitos próprios da urgência antecipada (300CPC), comprovando perigo quando esta for requerida. Delimitar destinatário, prazo e meios; multa proporcional se cabível, com prévia intimação pessoal para incidência conforme Tema1296/STJ.
SAÍDA: competência e rito; fatos comprovados; ilicitude do método; responsabilidade; dano e quantificação fundamentados; tutela adequada; restituição somente se cabível; pedidos/provas/valor/encargos compatíveis com rito. Se faltarem elementos, indicar limites e diligências sem inventar jurisprudência ou prometer êxito.

## Dicas

• Guarde histórico completo, não só trechos favoráveis; documente frequência e teor dos contatos.
• A legitimidade da dívida não legitima humilhação, mas também não torna abusiva toda tentativa regular de cobrança.
• Gravação por participante e interceptação por terceiro são diferentes; examine licitude e autenticidade antes de usar ou compartilhar.
• Repetição em dobro exige pagamento indevido e exame do regime jurídico, não apenas emissão de cobrança.
• Limite a ordem judicial ao abuso comprovado; não peça cessação irrestrita de cobrança legítima por automatismo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
