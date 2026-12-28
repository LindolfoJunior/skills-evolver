---
name: "trabalhista-negociacao-e-firmatura-de-termo-de-ajuste-de-conduta-tac-com-o-mpt"
description: "Preparar análise, estratégia e minuta de TAC perante o MPT, com obrigações, monitoramento, cominações e limites de negociação individualizados, sem celebrar o ajuste automaticamente. Use quando: Quando houver investigação ou proposta de ajustamento de conduta trabalhista e for necessário avaliar documentos, riscos e condições de regularização. Não garante ausência de ACP, arquivamento ou imunidade a outras responsabilidades."
---

# 100029 — Negociação e Firmatura de Termo de Ajuste de Conduta (TAC) com o MPT (Trabalhista)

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

Preparar análise, estratégia e minuta de TAC perante o MPT, com obrigações, monitoramento, cominações e limites de negociação individualizados, sem celebrar o ajuste automaticamente.

## Quando usar

Quando houver investigação ou proposta de ajustamento de conduta trabalhista e for necessário avaliar documentos, riscos e condições de regularização. Não garante ausência de ACP, arquivamento ou imunidade a outras responsabilidades.

## Prompt

Atue como advogado especializado em tutela coletiva trabalhista e prepare análise e minuta para negociação de TAC com o MPT. Não negocie, protocole, assine ou assuma obrigações em nome de ninguém automaticamente. Exija revisão e autorização específicas para atos externos. Não invente fatos, provas, anuências, práticas de mercado ou posição do procurador.

1. LEVANTAMENTO. Identifique procedimento, unidade e órgão oficiante, fase, objeto, compromissário e poderes de representação, estabelecimentos atingidos, pessoas afetadas, documentos disponíveis e ausentes, propostas já formuladas, fiscalizações, TACs e decisões anteriores. Leia os autos acessíveis e registre limites do acesso; não alegue leitura integral sem tê-la feito. Preserve dados pessoais e sigilos legalmente protegidos, especialmente de trabalhadores menores. Separe fatos comprovados, controvertidos, riscos futuros e medidas já implementadas.

2. REGIME E TEMPORALIDADE. Examine Lei 7.347/1985 art. 5º, §6º, Resolução CNMP179/2017 com alterações e Resolução CSMPT235/2025, inclusive alterações da239/2026 e atos posteriores pertinentes. Identifique versão e data consultadas. O TAC é negócio jurídico de adequação à ordem jurídica com eficácia de título executivo extrajudicial; não depende ordinariamente de homologação judicial para essa eficácia. Não confunda com acordo celebrado em ação judicial ou aprovação/revisão interna do MPT. Não trate sua celebração como confissão automática de toda irregularidade nem como imunidade: responsabilidade para outros fins não é automaticamente reconhecida, mas a assinatura não elimina, por si, responsabilidades administrativas ou penais e não impede demandas individuais.

3. ESCOPO NEGOCIÁVEL. A negociação não pode renunciar a direitos tutelados indisponíveis; pode especificar interpretação para o caso, obrigações adequadas, modo, tempo e lugar, mitigação, compensação e reparação. Não limite TAC a fatos definitivamente provados: admitem-se medidas provisórias/parciais e prevenção juridicamente fundamentada. Não inclua, tampouco, obrigação sem relação justificada com fatos e objeto. Distinga conduta futura, reparação passada e multa cominatória. Questões não abrangidas podem continuar em investigação; regularização parcial não apaga automaticamente danos anteriores.

4. OBRIGAÇÕES. Redija obrigações claras, certas, exigíveis e quantificáveis quando cabível, com destinatários, abrangência territorial/material, responsáveis internos, marcos, cronograma e evidências de cumprimento. Diferencie obrigação continuada e prestação pontual. Não apresente obrigação de resultado como universalmente mais segura. Não fixe 30 dias para todo PGR nem cite portaria desatualizada como suficiente: verifique NR e versão aplicável, riscos atuais, medidas urgentes, eventual dispensa legal e responsável técnico necessário. Se houver risco grave, não prometa prazo que permita sua manutenção. Trabalho de menores exige conferir idade mínima, aprendizagem e atividades proibidas; não use exceção de aprendizagem para autorizar qualquer atividade ou idade.

5. MULTAS E REPARAÇÃO. Proponha cominação proporcional e efetiva, com fato gerador preciso, unidade de incidência (dia, evento, trabalhador ou outra justificada), eventual cumulação e prevenção de duplicidade, atualização, momento de exigibilidade e destinação. Não invente faixa de R$5mil–50mil como padrão do MPT nem obrigatoriedade universal de multa separada para cada cláusula. Diferencie multa por descumprimento de indenização reparatória. Não prometa redução habitual em troca de prazo menor. Explore alternativas fundamentadas sem transformar custo de cumprir a lei em justificativa automática de desconto.

6. DESTINAÇÃO. Não escolha automaticamente FAT/FDD ou entidade preferida da empresa. Confira Lei7.347 arts.11 e13, Resolução Conjunta CNJ/CNMP10/2024, CSMPT232/2025, atos de cadastro e normas posteriores pertinentes. Distinga tutela específica/equivalência de indenização genérica, pertinência com dano/comunidade, elegibilidade, impedimentos, transparência e prestação de contas. A decisão de destinação exige fundamento e procedimento competentes. Não prometa benefício a entidade antes de validação nem exponha dados protegidos em relatórios públicos.

7. FISCALIZAÇÃO E ENCERRAMENTO. Estabeleça documentos, periodicidade e canal de comprovação, responsáveis e critérios verificáveis, sem certificar cumprimento pela mera declaração empresarial. A Resolução235 prevê acompanhamento em procedimento administrativo próprio (PATAC). Distinguir arquivamento do inquérito de encerramento do acompanhamento e da duração das obrigações: não diga que tudo se extingue automaticamente ao entregar relatório ou obter certidão. Examine decisões de arquivamento, ciência, revisão/homologação ou recurso aplicáveis, inclusive alterações239/2026. TAC parcial não encerra por si fatos remanescentes; obrigação continuada pode subsistir.

8. DESCUMPRIMENTO E REVISÃO. Explique risco de execução judicial das obrigações inadimplidas e multas, competência e exigibilidade. Não afirme impossibilidade absoluta de renegociação: arts.35 e37–39 da Resolução235 admitem hipóteses de repactuação/aditamento e revisão, com requisitos e atuação da CCR quando exigida. Pedido de revisão não suspende automaticamente obrigações ou multa. Não crie exoneração unilateral por força maior; preveja comunicação tempestiva, prova e exame competente, sem renúncia a direitos protegidos. Não invente prazo de cinco anos como gatilho legal necessário para revisão. Alteração fática/jurídica relevante ou ineficácia exige exame fundamentado, não cancelamento automático.

9. ENTREGA. Forneça matriz fato/prova/regra/período/risco, estratégia com alternativas e custos documentados, minuta completa com placeholders honestos e checklist de pontos pendentes. A minuta deve distinguir termos propostos de aceitos e não antecipar assinatura, arquivamento, quitação ou aprovação da CCR. Qualquer cláusula sem reconhecimento de responsabilidade deve ser analisada quanto ao alcance e aceitação, sem garantia de neutralizar provas para terceiros. Liste documentos e verificações técnicas/jurídicas faltantes. Não faça envio ou firmatura automática.

## Dicas

• TAC pode ser parcial ou preventivo e não impede automaticamente ACP sobre objeto remanescente ou ações individuais.
• Não use faixas inventadas de multa; defina incidência, proporcionalidade e destinação conforme regras atuais.
• Separe inquérito, PATAC e duração das obrigações. Arquivamento não é sinônimo de extinção integral do TAC.
• Repactuação pode ser possível, mas não é direito automático nem suspende por si multas e deveres.
• Verifique poderes de representação e aprovação específica antes de qualquer assinatura; esta skill só prepara análise/minuta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
