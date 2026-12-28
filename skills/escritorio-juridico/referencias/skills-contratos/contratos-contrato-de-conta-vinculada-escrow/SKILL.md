---
name: "contratos-contrato-de-conta-vinculada-escrow"
description: "Elabora escrow com titularidade, agente habilitado, retenção, instruções verificáveis e tratamento de disputa, delimitando responsabilidade e risco dos recursos sem segregação patrimonial ou rendimento presumidos. Use quando: Quando aquisição, investimento, compra de imóvel ou outro negócio prevê retenção de preço ou recursos até condições documentadas, para definir custódia, liberação, restituição e controvérsias entre as partes."
---

# 100029 — Contrato de Conta Vinculada (Escrow) (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora escrow com titularidade, agente habilitado, retenção, instruções verificáveis e tratamento de disputa, delimitando responsabilidade e risco dos recursos sem segregação patrimonial ou rendimento presumidos.

## Quando usar

Quando aquisição, investimento, compra de imóvel ou outro negócio prevê retenção de preço ou recursos até condições documentadas, para definir custódia, liberação, restituição e controvérsias entre as partes.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

INTAKE E ARQUITETURA. Obtenha operação principal e versões, partes/poderes, titular e beneficiários dos recursos, agente e habilitação/contrato da instituição, finalidade, valor/moeda e origem, local/residência, conta e pessoas autorizadas, condições/documentos, prazos, remuneração/aplicações, tributos/custos, riscos e disputas. Escrow é arranjo contratual a qualificar; não presume três sujeitos com papéis fixos nem agente sempre mandatário ou depositário. Confronte CC 421 a 425/627 a 645/653 a 692 conforme funções reais e Lei 4.595, arts. 17/18, para funções reguladas. Escritório neutro ou empresa especializada não recebe por esse rótulo autorização universal para custodiar/intermediar valores ou gerir investimento. Exigir aceitação e poderes do agente/instituição sem afirmar conta aberta.

RECURSOS E GARANTIAS. Identifique titularidade perante banco/agente, destino, acesso, limites de movimentação, registros e conciliação, insolvência/bloqueio e direitos de terceiros. Conta nominada vinculada, cláusula de sigilo ou segregação contábil não cria por si patrimônio separado ou imunidade a credores/penhora. Se houver garantia real, fundo ou outro regime legal de segregação, comprovar seus requisitos. CC 853-A disciplina agente de garantia e, no § 5º, produto da realização da garantia em período próprio: não estender essa separação a todo preço depositado em qualquer escrow. Conta, mandato e garantia são institutos distintos; nem autonomia da PJ torna cada saldo patrimônio separado.
Escolha de aplicação e rendimento exige autorização, produto permitido e risco e liquidez compatíveis com liberação. Não prometer CDB/fundo sem risco, taxa ou disponibilidade automática; titularidade dos rendimentos/perdas e tributos devem ser definidos, sem informação financeira inventada. Não operacionalizar remessa, investimento ou abertura apenas por redigir cláusula.

LIBERAÇÃO. Monte matriz evento/documento, responsável e padrão de verificação, prazo/canal seguro, valor/cálculo, favorecido, oposição e prova de execução. Defina se instrução conjunta, unilateral condicionada ou decisão competente é suficiente em cada evento; não instrução conjunta obrigatória quando desenho válido é outro. Três/cinco dias úteis, dezoito/vinte e quatro meses são escolhas a negociar segundo obrigações e viabilidade do agente, não prazos legais de escrow ou prescrição de todo passivo trabalhista/indenizatório. Retenção, prazo de reclamação, reserva disputada, liberação de saldo incontroverso, termo final e sobrevivência devem ser coordenados; não liberação automática de toda reserva mesmo com impugnação válida. Evitar parte interessada como única certificadora de fato litigioso sem mecanismo escolhido e explícito.

DISPUTA E AGENTE. Separar conferência documental objetiva de arbitramento do mérito, com procedimento e poderes válidos; agente não vira árbitro por contrato de conta. Prever oposição e comunicações, bloqueio apenas do montante pertinente quando cabível, conciliação/instrução conjunta ou determinação competente, preservando tutela urgente. Não exigir sempre trânsito em julgado para cumprir ordem judicial eficaz nem chamar toda decisão arbitral final de irrecorrível por qualquer vício. Conferir convenção, partes abrangidas, Lei 9.307 e competência/efeitos concretos; nome de câmara não garante administração/aceitação nem cria autorização para sua atuação.
Responsabilidade exige deveres e regime: diligência, autenticidade/segurança dos canais, erros e fraude, instruções conflitantes, subcontratação, conflito, prestação de contas e excludentes provadas. Não limitar obrigatoriamente tudo a dolo/culpa grave ou valor em conta nem excluir universalmente instrução/documento falso independentemente da diligência devida. Limitações dependem de validade, informação e normas imperativas/consumo quando incidente. Força maior não é exoneração automática, e falta de saldo não elimina dívida própria do agente.

MINUTA E ENCERRAMENTO. Redija partes/funções e vínculo com principal, valor/conta e condições de aporte, titularidade/movimentação e aplicações autorizadas, rendimentos/custos/tributos, matriz de liberação e reserva, oposição/disputa, deveres/sigilo/PLD e dados, responsabilidade e prova, substituição do agente e continuidade da guarda, prazo/destino/encerramento, lei/conflitos/assinaturas. Cumprir dever legal de informação sem aviso proibido; não sigilo absoluto contra autoridades. Confronte principal e escrow para evitar comandos incompatíveis. Entregue minuta, tabela de condições e checklist de aceitação, recursos, poderes, prova e riscos, sem certificar depósito, bloqueio, liberação ou cobertura não comprovados.

INPUT: operação/documentos, partes/poderes, valor e titularidade, agente/instituição, finalidade, condições/provas, prazo, aplicações/rendimentos/custos e regra de disputa pretendida.

## Dicas

• Nome escrow não cria conta aberta, patrimônio separado ou imunidade a credores.
• Defina quem verifica cada condição e quais instruções liberam cada montante, com prova e canal seguro.
• Retenção, reserva disputada e liberação do incontroverso precisam de regras compatíveis.
• Ordem judicial eficaz não exige sempre trânsito; o agente não vira árbitro por custodiar recursos.
• Aplicação, responsabilidade e continuidade do agente exigem escolha válida e aceitação real, sem rendimento ou segurança garantidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
