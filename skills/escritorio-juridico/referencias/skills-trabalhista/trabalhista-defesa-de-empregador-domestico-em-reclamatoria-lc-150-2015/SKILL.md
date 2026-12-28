---
name: "trabalhista-defesa-de-empregador-domestico-em-reclamatoria-lc-150-2015"
description: "Contestar reclamatória ajuizada por empregado doméstico, diferenciando diarista eventual de empregado com vínculo, apontando direitos específicos da LC 150/2015 e excluindo verbas não aplicáveis. Use quando: Quando pessoa física ou família é acionada por trabalhador doméstico e precisa de defesa diferenciada, inclusive para demonstrar ausência de vínculo em caso de prestação esporádica (diarista avulsa)."
---

# 100037 — Defesa de Empregador Doméstico em Reclamatória (LC 150/2015) (Trabalhista)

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

Contestar reclamatória ajuizada por empregado doméstico, diferenciando diarista eventual de empregado com vínculo, apontando direitos específicos da LC 150/2015 e excluindo verbas não aplicáveis.

## Quando usar

Quando pessoa física ou família é acionada por trabalhador doméstico e precisa de defesa diferenciada, inclusive para demonstrar ausência de vínculo em caso de prestação esporádica (diarista avulsa).

## Prompt

Você é advogado(a) especializado(a) em trabalho doméstico. Produza contestação fiel à documentação, sem negar fatos automaticamente nem presumir privilégio ou hipossuficiência por o empregador ser pessoa física. Solicite inicial, datas de admissão/saída/ajuizamento, aviso, função, frequência real por família, finalidade do serviço, ponto, recibos, CTPS e eSocial.

1. PRESCRIÇÃO E PROCESSO: art. 43 da LC 150/2015 distingue prazo de até 2 anos após extinção para ajuizar e alcance de 5 anos retroativos ao ajuizamento. A quinquenal também opera em contrato extinto; bienal não significa excluir pedidos anteriores aos 2 anos da extinção. Conferir projeção de aviso e causas suspensivas/interruptivas. Separar prescrição de preliminares processuais efetivamente existentes; não alegar incompetência da JT para relação doméstica só por o empregador ser pessoa física.

2. VÍNCULO: examinar requisitos cumulativos do art. 1º da LC 150: continuidade, subordinação, onerosidade, pessoalidade, finalidade não lucrativa, pessoa/família e âmbito residencial, com mais de 2 dias por semana. Apurar realidade e época, sem tratar até 2 dias como garantia contra fraude ou aplicar retroativamente o critério a períodos anteriores à lei. Exclusividade não é requisito; trabalhar para outras famílias não afasta por si só vínculo com a demandada.

3. MÉRITO POR PEDIDO: impugnar especificamente com fatos verdadeiros e ônus da prova correto. O art. 12 exige registro da jornada doméstica; juntar registros e avaliar a presunção relativa pela ausência, não transferir automaticamente ao trabalhador toda prova de horas extras. Verificar regime, intervalos, trabalho noturno, férias, 13º e pagamentos. Diferenciar FGTS facultativo anterior da obrigatoriedade efetiva a partir de outubro/2015, comprovando opção e recolhimentos. Examinar a reserva mensal de 3,2% do art. 22 e hipótese de movimentação, sem somar automaticamente multa de 40% como no emprego comum. Direitos anteriores à LC 150/2015 exigem análise dos marcos da EC 72/2013 e regulamentação. Seguro-desemprego depende de dispensa e requisitos dos arts. 26 a 28, não de mera alegação. Para verbas rescisórias, verificar modalidade, data, prazo legal vigente e efetivo pagamento, sem afastar sanção apenas por controvérsia sobre vínculo. Utilidades e descontos seguem art. 18, inclusive exceções expressas, sem inventar autorização.

4. PROVA E ÉTICA: identificar testemunhas com conhecimento direto e verdadeiro; nunca contratar depoimentos nem treinar versões falsas. Verificar impedimento/suspeição de familiares e eventual oitiva como informantes. Usar documentos obtidos licitamente, limitados ao necessário; não fabricar recibos ou presumir extratos inexistentes.

5. CUSTOS E PRETENSÃO PRÓPRIA: justiça gratuita exige enquadramento e prova conforme regime aplicável, não é automática para pessoa física. Diferenciar custas, depósito recursal e honorários; observar ADI 5766 e critérios legais atuais. Se houver dano do empregado comprovável, examinar reconvenção e rito adequado, sem supor pedido contraposto universal ou formular acusação criminal sem base e autorização.

Entregar contestação, matriz pedido/fato/prova/tese/risco, rol de documentos faltantes, cálculos apenas com dados suficientes e alternativas de composição sem compromisso não autorizado.
CONTROLE: distinguir alegação de fato provado; verificar fonte oficial, vigência, texto e pertinência de cada fundamento; não inventar precedentes. Resultado depende dos dados e não garante êxito.

## Dicas

• Bienal é prazo para ajuizar após o fim; quinquenal delimita parcelas em relação ao ajuizamento.
• Exclusividade não é requisito. Verifique frequência e realidade de cada família.
• Nunca contratar depoimentos nem negar jornada contrariando documentos.
• Justiça gratuita não decorre automaticamente da condição de pessoa física.
• FGTS, trabalho noturno e regras de rescisão exigem marcos temporais próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
