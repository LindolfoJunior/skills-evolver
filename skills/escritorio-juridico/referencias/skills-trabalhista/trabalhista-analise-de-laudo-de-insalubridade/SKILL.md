---
name: "trabalhista-analise-de-laudo-de-insalubridade"
description: "Revisa laudo de insalubridade e seus quesitos, distinguindo avaliação qualitativa/quantitativa, enquadramento oficial, eficácia de proteção e base de cálculo, com limites da análise jurídica. Use quando: Ao receber laudo ou esclarecimentos de insalubridade, para verificar metodologia, representatividade, enquadramento, grau e respostas. Ausência de medição não invalida automaticamente avaliação qualitativa prevista no anexo aplicável."
---

# 41 — Análise de Laudo de Insalubridade (Trabalhista)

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

Revisa laudo de insalubridade e seus quesitos, distinguindo avaliação qualitativa/quantitativa, enquadramento oficial, eficácia de proteção e base de cálculo, com limites da análise jurídica.

## Quando usar

Ao receber laudo ou esclarecimentos de insalubridade, para verificar metodologia, representatividade, enquadramento, grau e respostas. Ausência de medição não invalida automaticamente avaliação qualitativa prevista no anexo aplicável.

## Prompt

Não invente medições, documentos, fatos, precedentes ou conclusões periciais. Registre fontes oficiais, vigência e data da consulta, delimitando períodos e lacunas. A análise jurídica não substitui avaliação de médico do trabalho ou engenheiro de segurança.
Analise o laudo integral fornecido, posição processual e quesitos originais.
1. Produza quadro: agente/operação, período, anexo e versão, método, evidência, conclusão e pendência. Preserve número e autor de cada quesito.
2. Insalubridade: identifique agente, operação, anexo da NR-15 e enquadramento oficial, sem analogia que dispense classificação normativa (Súmula 448, I). Separe avaliação quantitativa e qualitativa: agentes do Anexo 13 e atividades do Anexo 14 não exigem coleta universal de amostras. Exposição a microrganismos por si só não basta; confronte atividade, contato e condições listadas. Para medições exigíveis, examine método, calibração, duração representativa, unidades e limites específicos, com NHO pertinente, não NHO-01 para todo agente. Calor exige versão temporal do Anexo 3, ambiente e fontes, sem transpor automaticamente precedente antigo de céu aberto. Grau e período devem corresponder ao enquadramento provado. EPI: não basta entrega ou certificado; examine adequação, conservação, treinamento, uso e eficácia real por agente, além de EPC. Tema 555/STF é previdenciário; não transformar sua regra de ruído/PPP em condenação trabalhista automática. Aplique CLT e jurisprudência trabalhista pertinente, distinguindo eventual uso argumentativo da tese previdenciária.
3. Cálculos: insalubridade de 10%, 20% ou 40% conforme enquadramento, não conforme livre escolha. Observe art. 192, SV 4/STF e suspensão da Súmula 228 na parte que substituía base por salário básico: não trocar judicialmente o mínimo por salário-base ou normativo sem fundamento específico em lei/norma coletiva aplicável. Piso profissional por si não cria automaticamente nova base. Periculosidade em regra 30% do salário básico; para eletricitário contratado sob Lei 7.369/1985, confira Súmula 191, II/III e preservação da base salarial própria, sem tratá-lo como contrato novo posterior à Lei 12.740/2012. Não citar OJ 279 cancelada como vigente. Regime legal não permite pagamento cumulativo dos dois adicionais; admite-se formular pedidos alternativos e apurar opção, sem afirmar proibição de pleitear ambos. Cláusula coletiva alegada exige texto, validade, vigência e jurisprudência específica, não exceção presumida. Individualize reflexos cabíveis, parcelas já pagas e base de horas extras; não duplicar repousos já remunerados pelo adicional mensal nem pedir reflexos genéricos de DSR.
4. Prova e procedimento: regra do art. 195 exige perícia por profissional habilitado; em impossibilidade, como local desativado, examinar outros meios admitidos e contraditório (OJ 278 e Tema 231/TST para insalubridade), sem fingir inspeção. Diferencie prova empresarial e judicial. Liste quesitos não respondidos por número, falhas metodológicas e pedidos objetivos de esclarecimento. CPC 477, § 1º trata da manifestação das partes em quinze dias; § 2º trata dos esclarecimentos do perito. Verifique aplicação subsidiária, intimação, despacho e contagem trabalhista, sem anunciar prazo automático independente do processo. Arts. 479/480 permitem apreciação fundamentada e nova perícia se matéria insuficientemente esclarecida, não por mera discordância. Distinguir quesitos dirigidos ao perito de parecer do assistente técnico.
5. Entregue parecer de aproveitamento com pontos favoráveis e contrários à posição representada, tabela de quesitos, minuta de manifestação/esclarecimentos ou pedido fundamentado de complementação/nova perícia. Calcule somente com dados suficientes. Não conclua que correção atual do ambiente prova inexistência de exposição histórica. Separe irregularidade administrativa, adicional, aposentadoria especial e indenização por doença; cada qual exige pressupostos próprios.

## Dicas

Não exigir coleta para todo agente químico: conferir Anexos 11, 12 e 13. Biológicos exigem atividade e condições enquadradas, não mera presença de microrganismos. Não substituir mínimo por piso/salário-base automaticamente; SV 4 e suspensão parcial da Súmula 228 exigem atenção. Tema 555 é previdenciário. Conferir despacho, intimação e CPC 477 antes de contar prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 41 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
