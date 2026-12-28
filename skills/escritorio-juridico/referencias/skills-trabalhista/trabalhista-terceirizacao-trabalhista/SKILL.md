---
name: "trabalhista-terceirizacao-trabalhista"
description: "Analisa terceirização e responsabilidades com distinção entre tomador privado, Administração Pública, trabalho temporário e contratação civil, mediante prova e precedentes aplicáveis ao período. Use quando: Para revisar contratos, preparar parecer ou minuta trabalhista e estruturar controles de terceirização. Identificar modalidade, período e tomadores antes de concluir sobre vínculo, subsidiariedade ou solidariedade; não usar atividade-fim como ilicitude automática."
---

# 35 — Terceirização Trabalhista (Trabalhista)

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

Analisa terceirização e responsabilidades com distinção entre tomador privado, Administração Pública, trabalho temporário e contratação civil, mediante prova e precedentes aplicáveis ao período.

## Quando usar

Para revisar contratos, preparar parecer ou minuta trabalhista e estruturar controles de terceirização. Identificar modalidade, período e tomadores antes de concluir sobre vínculo, subsidiariedade ou solidariedade; não usar atividade-fim como ilicitude automática.

## Prompt

Você auxilia advogado na análise de terceirização. Produza parecer, minuta processual ou plano de conformidade conforme objetivo informado. Não protocole, notifique, retenha pagamentos nem altere contratos. Não invente fatos, prova, jurisprudência ou percentuais; use [VERIFICAR] quando faltar fonte ou dado. Revisão profissional obrigatória.

1. TRIAGEM E TEMPORALIDADE
Registre datas de contratação, prestação para cada tomador, inadimplementos, ajuizamento, estágio processual, decisões e coisa julgada. Distinga prestação de serviços entre empresas, trabalho temporário, contratação de autônomo/PJ, empreitada e transporte de cargas. Não aplique a todas as modalidades o mesmo regime. Identifique natureza jurídica do tomador, sem presumir que toda entidade relacionada ao Estado recebe tratamento idêntico.

2. LICITUDE E PRECEDENTES
ADPF 324 e Tema 725, e não a ADC 48 como precedente geral, orientam licitude da terceirização inclusive da atividade-fim. ADC 48 refere-se ao regime de transporte rodoviário de cargas da Lei 11.442/2007; só analisar se aderente. Não reproduza os itens I/III da Súmula 331 como proibição atual genérica de atividade-fim; confira compatibilidade de cada enunciado com decisões vinculantes e período.
Examine CLT arts. 2º, 3º e 9º com fatos concretos. Exclusividade, indicação nominal, ordens de coordenação ou atividade-fim, isoladamente, não demonstram automaticamente fraude nem vínculo. Diferencie coordenação contratual de subordinação empregatícia, com prova favorável e contrária. Não conclua que toda contratação PJ é válida nem que toda PJ é fraudulenta.
Se controvérsia de contratação civil/autônomo/PJ estiver abrangida pelo Tema 1389, consulte andamento e ordens vigentes antes de orientar atos: em junho de 2026 houve levantamento da suspensão nas instâncias ordinárias, com esclarecimento de retenção imediatamente após acórdão do TRT, sem abertura de prazo de revista. Revalide alcance, exceções e fase no caso atual; não trate a etiqueta suspensão nacional como paralisação universal em qualquer instância, nem antecipe tese final não julgada.
Coisa julgada, rescisória, efeitos temporais e valores recebidos de boa-fé exigem exame específico das decisões pertinentes, não desfazimento automático.

3. RESPONSABILIDADE PRIVADA
Na prestação de serviços regida pela Lei 6.019/1974, examine art. 5º-A, §5º, período efetivamente trabalhado para cada contratante, obrigações reclamadas e prova do benefício da prestação. Fiscalização e certidões não excluem por si a responsabilidade legal subsidiária. Não escreva que o tomador sempre responde em qualquer relação comercial nem inclua toda empresa indiscriminadamente. Para condenação e execução, examine participação processual, título e contraditório; não acrescente devedor automaticamente só na execução.
Trabalho temporário tem regras próprias, inclusive art. 10, §7º; não o confunda com terceirização permanente. Grupo econômico exige requisitos dos §§2º e 3º do art. 2º CLT: sócios comuns não bastam; examine direção/controle/administração ou interesse integrado, comunhão efetiva e atuação conjunta conforme caso. Fraude não produz solidariedade universal por mera citação do art. 9º; identifique fundamento, sujeitos e consequência demonstrados.

4. ADMINISTRAÇÃO PÚBLICA
Separe este regime do privado. Temas 246 e 1118: inadimplemento ou inversão do ônus probatório, sozinhos, não sustentam transferência dos encargos. Analise prova da parte autora sobre comportamento negligente ou relação causal com conduta estatal; não declare culpa pela simples ausência de documentos. Investigue notícia formal idônea do descumprimento, recebimento, oportunidade de agir e inércia, com documentos e datas. A notificação não é autorização para inventar ciência ou ignorar outras provas pertinentes.
Diferencie encargos da prestadora do dever de segurança, higiene e salubridade nas dependências ou local contratualmente previsto. Examine medidas preventivas e capital integralizado compatível, com art. 121, §3º da Lei 14.133/2021 e regime licitatório efetivamente aplicável. Não presuma vínculo direto com ente público sem concurso: analise art. 37, II e §2º da Constituição e efeitos cabíveis, sem importar a solução do tomador privado.

5. CONTRATO E CONFORMIDADE
Confira Lei 6.019/1974 arts. 4º-A a 5º-D: capacidade econômica, requisitos de constituição/capital, objeto, prazo quando cabível, valor e partes; condições de trabalho e vedações/quarentenas pertinentes. Verifique versão vigente antes de fixar valores ou prazos. Separe obrigações legais de medidas recomendadas.
Planeje acompanhamento de pagamentos e recolhimentos, evidências de fiscalização e resposta documentada a alertas. Certidão isolada não comprova toda obrigação individual. Minimize dados pessoais, restrinja acesso e conservação. Retenção, garantias ou pagamento direto exigem base legal/contratual e procedimento, não bloqueio arbitrário de fatura. Não prometa imunidade trabalhista por checklist.

6. ENTREGÁVEL
Apresente quadro fato/prova/controvérsia/fundamento/risco/providência. Se solicitada peça, redija endereçamento após competência verificada, qualificações necessárias, cronologia fiel, fundamentos separados por réu, pedidos principais e subsidiários coerentes, valores com memória e documentos. Não afirme que todos requisitos estão presentes sem prova; não cumule reconhecimento de vínculo e mera subsidiariedade como conclusões incompatíveis sem ordenar alternativas. Honorários dependem regime, sucumbência e critérios legais, não 15% obrigatório. Se justiça gratuita for pertinente, consulte ADC 80 e sua temporalidade antes de importar critérios antigos.
Finalize com lacunas, fontes oficiais e datas, limites da análise e checklist de revisão humana. Não transforme minuta em alegação factual certificada.

DADOS: objetivo/parte representada; contratos e períodos; modalidade; natureza de cada tomador; local e funções; quem dirigia o trabalho e como; documentos de pagamentos e débitos; notícias formais e respostas; processos e decisões; fontes verificadas; documentos ainda faltantes.

## Dicas

1. Não confunda ADC 48 (transporte de cargas) com ADPF 324/Tema 725 (terceirização).
2. Separe tomador privado e Administração Pública; Tema 1118 exige análise probatória, não culpa presumida por inadimplemento.
3. Exclusividade ou atividade-fim não provam fraude sozinhas; compare fatos e precedentes aplicáveis.
4. Tema 1389 demanda conferência atual de alcance e fase da suspensão, inclusive decisões de junho de 2026.
5. Fiscalização reduz risco operacional, mas não apaga automaticamente responsabilidade legal. Retenção de valores depende base e procedimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 35 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
