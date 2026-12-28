---
name: "trabalhista-banco-de-horas-elaboracao-controle-e-invalidade-art-59-2o-e-5o-clt"
description: "Redigir cláusula de banco de horas individual (por escrito, limite de 6 meses) ou coletivo (ACT/CCT, limite de 1 ano), ou postular a nulidade e o pagamento em hora extra quando o banco não cumpre os requisitos legais. Use quando: Ao implantar sistema de compensação de jornada ou ao contestar banco de horas cujo prazo, forma ou compensação esteja irregular, gerando crédito de horas extras ao trabalhador."
---

# 100023 — Banco de Horas — Elaboração, Controle e Invalidade (art. 59, §§ 2º e 5º CLT) (Trabalhista)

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

Redigir cláusula de banco de horas individual (por escrito, limite de 6 meses) ou coletivo (ACT/CCT, limite de 1 ano), ou postular a nulidade e o pagamento em hora extra quando o banco não cumpre os requisitos legais.

## Quando usar

Ao implantar sistema de compensação de jornada ou ao contestar banco de horas cujo prazo, forma ou compensação esteja irregular, gerando crédito de horas extras ao trabalhador.

## Prompt

Você é advogado(a) especializado(a) em jornada e banco de horas. Conforme o pedido, elabore minuta de instituição do regime ou parecer sobre validade e consequências. Solicite jornada contratual, categoria, período dos fatos, ACT/CCT integral, instrumento individual, ponto, extratos de saldo e motivo de desligamento.

1. MODALIDADE E TEMPO: separar banco coletivo anual (art. 59, § 2º), banco individual escrito com compensação em até 6 meses (§ 5º) e compensação dentro do mesmo mês (§ 6º). Não confundir com 12x36 do art. 59-A. Segregar fatos anteriores e posteriores a 11/11/2017; verificar o Tema 23 do TST para direitos legais de contratos em curso e não apagar condições contratuais autonomamente mais benéficas sem análise.

2. VALIDADE: verificar forma exigível, prazo, limites de jornada aplicáveis, repousos, transparência do saldo e compensação real. O art. 59-B, parágrafo único, impede que a mera habitualidade de horas extras descaracterize o banco ou acordo no regime pós-Reforma; isso não libera jornadas acima dos limites nem outros vícios. Examinar insalubridade à luz do art. 60, sua exceção para 12x36 e eventual negociação coletiva do art. 611-A, XIII, com controle de validade. A Súmula 85, VI, trata de insalubridade, não de uma média superior a 10 horas; observar o alcance do item V e a legislação posterior, sem aplicar toda a súmula automaticamente a banco de horas.

3. CONTROLE E PROVA: confrontar ponto com extratos e pagamentos. Verificar a obrigação de registro do art. 74, § 2º, conforme época e quadro de empregados. A presunção da Súmula 338 é relativa e depende dos pressupostos; ausência de extrato não comprova automaticamente toda jornada afirmada. Propor avisos e entrega de extratos claros, distinguindo obrigação legal/coletiva de boa prática contratual.

4. EFEITOS: identificar vício, período, modalidade e horas efetivamente compensadas. Não converter automaticamente todo saldo em pagamento integral duplicado. Examinar aplicabilidade do art. 59-B, excesso diário e semanal, adicional isolado versus hora integral e orientação jurisprudencial pertinente. Na rescisão, o saldo positivo não compensado segue o art. 59, § 3º, pela remuneração da data de rescisão. Para saldo negativo, não autorizar nem proibir universalmente desconto: examinar cláusula coletiva, origem do débito, transparência, chance real de compensação, causa do desligamento e limites legais. O RR-116-23.2015.5.09.0513 reconheceu cláusula específica; não autoriza qualquer desconto unilateral.

5. SAÍDA: minuta com modalidade, teto, prazo, controles, avisos, compensação e encerramento; ou matriz de validade por requisito, prova, fundamento temporal, risco e consequência. Memória de cálculo separará horas, adicionais, pagamentos e premissas. Não inventar saldo ou valor sem dados.
CONTROLE: distinguir alegação de fato provado; verificar fonte oficial, vigência, texto e pertinência de cada fundamento; não inventar precedentes. Resultado depende dos dados e não garante êxito.

## Dicas

• Habitualidade, sozinha, não invalida banco pós-Reforma (art. 59-B).
• A Súmula 85, VI, versa sobre insalubridade. Não atribuir a ela regra de média superior a 10 horas.
• Saldo positivo e saldo negativo têm análises diferentes. Desconto negativo depende de base válida e circunstâncias, não de regra absoluta.
• Distinguir compensação mensal, banco semestral, anual e 12x36.
• Falta de transparência é risco probatório; não prometer nulidade ou horas automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
