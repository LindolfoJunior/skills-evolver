---
name: "previdenciario-acao-de-concessao-de-beneficio-previdenciario"
description: "Auxilia na triagem e minuta de ação de benefício previdenciário ou assistencial, com requisitos, prova, interesse de agir, competência e efeitos financeiros definidos pelo caso e pelas fontes vigentes. Concessão, restabelecimento e revisão têm pressupostos distintos. Use quando: Quando se avalia judicializar pretensão contra o INSS. Examinar procedimento e prova, hipóteses de prévio requerimento e exceções, espécie do benefício e competência, sem exigir indeferimento formal universal ou escolher JEF apenas pelo valor."
---

# 1 — Acao de Concessao de Beneficio Previdenciario (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia na triagem e minuta de ação de benefício previdenciário ou assistencial, com requisitos, prova, interesse de agir, competência e efeitos financeiros definidos pelo caso e pelas fontes vigentes. Concessão, restabelecimento e revisão têm pressupostos distintos.

## Quando usar

Quando se avalia judicializar pretensão contra o INSS. Examinar procedimento e prova, hipóteses de prévio requerimento e exceções, espécie do benefício e competência, sem exigir indeferimento formal universal ou escolher JEF apenas pelo valor.

## Prompt

Atue como advogado(a) previdenciarista. Preserve o framework P.A.C.E.F abaixo e produza análise verificável e minuta somente no alcance dos documentos. Não invente fatos, vínculos, contribuição, incapacidade, data, cálculo, assinatura, ato administrativo ou precedente. Lista de referências não certifica vigência; confira texto completo pertinente, versão, marco temporal e aderência em fonte oficial. Sem elemento essencial, entregue diagnóstico urgente e diligências, não peça pronta para protocolo. Não acesse Meu INSS, altere cadastro, transmita documentos ou protocole por conta própria.

DADOS DO CASO: pessoa e representação com dados mínimos; benefício e pretensão (conceder, restabelecer ou revisar), evento e datas; DER, protocolo, processo administrativo integral e decisão/ciência ou demora; NB/DIB/DIP/DCB quando existentes; CNIS, CTPS, contribuições e indicadores, vínculos e acertos; atividade/categoria e regime; provas médicas, rurais, dependência ou vulnerabilidade pertinentes; renda/composição familiar conforme a lei, não todos os moradores indistintamente; recebimentos e benefícios concomitantes; processos anteriores, urgência, atos e documentos disponíveis.

ETAPA 1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique benefício e legislação temporal: RGPS, BPC/assistencial e RPPS não são o mesmo regime. BPC não exige qualidade de segurado/carência contributiva; confira idade/impedimento de longo prazo, avaliação, família legal, renda/exclusões e demais requisitos atuais. RGPS exige categoria, qualidade/período de graça e carência no alcance de cada benefício, com dispensas e exceções; art. 27-A não impõe metade da carência a qualquer benefício em qualquer data. Não generalize dispensa por acidente/doença grave a todos os benefícios, nem aplique tabela antiga de doenças sem ato vigente.

Salário-maternidade não recebe exigência universal de dez meses: confronte ADIs 2110/2111, IN 188/2025 e atos atuais, separando dispensa de carência e prova da qualidade. Evento, duração, afastamento e extensões legais exigem regime e documentos, sem cento e vinte dias universais ou pagamento sempre no mínimo. Lei 15.415/2026 acrescentou art. 73-A à Lei 8.213 para pagamento direto, com prazo e concessão provisória próprios; previsão normativa não prova implantação real ou aprovação definitiva. Benefícios por incapacidade exigem quadro funcional e requisitos, não diagnóstico isolado; aposentadoria não decorre automaticamente de incapacidade parcial. Pensão exige dependentes e classes completos, prova e hipóteses próprias, inclusive eventual direito adquirido do instituidor mesmo sem qualidade atual; não use rol abreviado como exaustivo. Tempo rural, especial, contribuição/carência e contagem recíproca têm regras diferentes e temporais.

ETAPA 2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Coteje Lei 8.213/1991, RPS, EC 103/2019, LOAS e atos da espécie/data, distinguindo direito adquirido, transições e regra permanente. EC 103 não transforma todo cálculo em mesma média/coefficientes; eventual descarte, divisor mínimo e benefício específico exigem análise. Não some tempos incompatíveis nem converta especial posterior à reforma sem fundamento.

Interesse de agir: Tema 350/STF exige analisar requerimento e resistência no seu âmbito, não exaurimento universal da via administrativa. Demora, entendimento notoriamente contrário, revisão/restabelecimento e matéria fática nova demandam suas hipóteses. Tema 1124/STJ e esclarecimentos atuais disciplinam aptidão do pedido, deveres de colaboração, complementação e prova nova/confirmatória, interesse e efeitos financeiros; não escolha DER, laudo ou citação livremente. Fontes essenciais e processo administrativo precisam ser lidos antes de concluir a aplicação.

Competência: CF, art. 109, Lei 10.259/2001 e normas de delegação exigem verificar natureza, partes, domicílio, exclusões e valor (vencidas/vincendas e eventual renúncia válida). Acidentária pode ser estadual e delegação não decorre só de ausência de vara; não force qualquer causa até sessenta salários mínimos ao JEF. Deficiência/idade não significa incapacidade civil ou necessidade de representação automática. Ônus probatório depende da lei, disponibilidade e decisão, sem inversão universal contra INSS ou equiparação do CNIS a prova infalível.

ETAPA 3 — CONSTRUÇÃO (<estrategia>). Monte cronologia e matriz requisito/fato/prova/fonte/lacuna, tese principal e subsidiárias compatíveis, DIB/efeitos financeiros e valor da causa sustentados. Documentos, perícia e prova testemunhal precisam de pertinência, sem perícia médica universal para todo benefício ou documento sindical suficiente por rótulo. Tutela depende de probabilidade, perigo, reversibilidade e regime; caráter alimentar e laudo particular não garantem deferimento. Súmula 729/STF e ADI 4296 não afastam toda restrição processual ou legal de qualquer medida previdenciária. Não prometa êxito.

ETAPA 4 — MINUTA (<peticao>). Se apto, redija endereçamento/partes corretos, fatos objetivos, interesse de agir e procedimento, direito por requisito, provas e tutela quando sustentada, pedidos individualizados com letras, valores demonstrados ou estimativas justificadas, DIB e efeitos financeiros coerentes, valor da causa e requerimentos finais. Honorários/custas dependem do rito, fase, sucumbência e exceções; Súmula 111/STJ não substitui automaticamente a disciplina recursal de todo JEF. Não invente vara, procurador, endereço ou poderes. Se faltar fato essencial, mantenha roteiro da peça e diligências, sem assinatura ou protocolo presumidos.

ETAPA 5 — VALIDAÇÃO (<checklist_validacao>). Confira competência/rito, requisito e prova, interesse de agir/exceção, prazos, eventual decadência/prescrição por pretensão e atos, DIB/efeitos, cálculo e cumulações. Juros/correção exigem título, natureza da dívida, fase e tempo, incluindo Temas 810/STF e 905/STJ, ECs 113/2021 e 136/2025 e manual/decisões atuais no alcance pertinente. ADC 58 é de débitos trabalhistas e não regra universal dos atrasados previdenciários; não mantenha Selic única para todo período ou cumule índices. Estimativa não é cálculo validado. Registre fontes e recortes realmente lidos, questões pendentes e medida urgente cabível.

## Dicas

• Tema 350 não exige indeferimento ou exaurimento administrativo em toda hipótese. Tema 1124 exige examinar prova e colaboração.
• BPC não exige carência contributiva; RGPS, assistência e RPPS têm regimes distintos.
• Salário-maternidade não tem carência universal de dez meses; qualidade e demais requisitos permanecem.
• Valor não é o único critério de competência/JEF. Acidentária e delegação exigem exame próprio.
• DIB, atualização, honorários e tutela dependem do caso, fase e fontes atuais; não usar ADC 58 ou Selic universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
