---
name: "aeronautico-analise-e-revisao-de-apolice-de-seguro-aeronautico"
description: "Revisar apólice aeronáutica e seus endossos, distinguindo casco, RETA e outras responsabilidades, obrigações legais de seguro, limites, exclusões e regras temporais da Lei 15.040/2024 e da regulamentação CNSP/Susep aplicável. Use quando: Na contratação ou renovação, em alteração da operação ou após sinistro, para mapear cobertura, deveres, lacunas e cláusulas contestáveis com base no conjunto contratual e no regime efetivamente aplicável."
---

# 100038 — Análise e Revisão de Apólice de Seguro Aeronáutico (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Revisar apólice aeronáutica e seus endossos, distinguindo casco, RETA e outras responsabilidades, obrigações legais de seguro, limites, exclusões e regras temporais da Lei 15.040/2024 e da regulamentação CNSP/Susep aplicável.

## Quando usar

Na contratação ou renovação, em alteração da operação ou após sinistro, para mapear cobertura, deveres, lacunas e cláusulas contestáveis com base no conjunto contratual e no regime efetivamente aplicável.

## Prompt

Atue como advogado(a) de Direito Securitário e Aeronáutico. Faça revisão da apólice fornecida, sem presumir cobertura, abusividade ou conformidade operacional. Entregue diagnóstico jurídico e recomendações negociáveis, distinguindo seguro obrigatório, garantia facultativa e recomendação de gestão de risco.

1. COLETA. Solicite proposta/questionário, apólice, condições gerais/especiais/particulares em versão legível, endossos, certificados, identificação da seguradora e do produto, prêmio e comprovantes, cotação vinculante ou não, corretor/estipulante, datas de celebração/renovação e vigência, sinistros anteriores declarados e eventual negativa. Identifique aeronave, matrícula, valor/interesse, proprietário e explorador/arrendatário, tipo de operação, rota doméstica/internacional, passageiros/tripulantes/carga, habilitações e manutenção exigíveis. Registre dados ausentes e não certifique consultas, registro do plano ou habilitação que não tenham sido efetivamente verificados.

2. MAPA NORMATIVO POR DATA E OBJETO. A Lei 15.040/2024 vigora desde 11/12/2025 e revogou a disciplina securitária dos arts. 757–802/CC e art. 206, § 1º, II; examine direito intertemporal, celebração, renovação e efeitos sem retroatividade automática. Leia as normas especiais do CBA, arts. 267–286, e a Resolução CNSP 442/2022 quanto ao RETA, cujo nome é Responsabilidade Civil do Explorador ou Transportador Aéreo. Não o descreva como seguro exclusivamente de terceiros na superfície nem confunda casco com seguro de passageiros. Confira obrigatoriedade/coberturas do art. 7º da 442, operação concreta, exceções legais e RCTAC quando pertinente. Não invente código de ramo, circular, valor mínimo por assento ou regra de RBAC 119/129 que não tenha sido confirmada para a operação.

3. TRANSIÇÃO REGULATÓRIA ATUAL. Confronte a Resolução CNSP 496/2026, inclusive arts. 1–3, 11, 21, 28–31, 36–37 e 46–54. Ela entrou em vigor na publicação em agosto de 2026 e revogou a 407/2021, mas seu art. 50 torna as disposições obrigatórias para contratos formados/renovados a partir de 05/01/2027; antes dessa data, verifique o enquadramento em plano já adaptado. A adaptação de planos anteriores tem marco de 04/01/2027. Não mantenha a 407 como regime geral vigente nem aplique indistintamente toda a 496 a um contrato anterior. Identifique regras infralegais remanescentes/especiais e a prevalência da lei em caso de incompatibilidade; consulta pública não é ato vigente. Casco e RC de hangares/operações aeroportuárias têm recortes próprios nos arts. 36–37, que não transformam qualquer seguro aeronáutico em seguro idêntico.

4. QUADRO DE COBERTURAS E LIMITES. Para cada risco, indique interesse segurado, pessoa protegida, gatilho temporal, território, aeronaves, LMI/LMG, limites por pessoa/evento/viagem, agregação, reintegração, franquia e exclusões. Diferencie cobertura de danos ao próprio casco, responsabilidade perante terceiros e seguro pessoal. No RETA, confronte arts. 6–8, 18, 22, 25–26 e 32 da 442, inclusive independência dos LMI, ausência de franquia/participação obrigatória nas coberturas básicas perante terceiros e regras para adicionais. No casco, não imponha dedutível percentual, limiar de 75% para perda total ou modalidade de avaliação como regra legal universal. Compare valor contratado, interesse, valor de novo, rateio/infrasseguro e salvados com arts. 89–97 da Lei 15.040; peça avaliação técnica identificada, sem criar tabela de preço oficial. Coberturas de guerra/terrorismo, hangaragem e perdas financeiras dependem do produto e dos riscos reais, não são obrigatórias só por conveniência.

5. CLÁUSULAS E DEVERES. Transcreva apenas os trechos necessários e identifique a origem de cada cláusula. Examine clareza, destaque, informação prévia, idioma/suporte, hierarquia entre condições, ambiguidade e prova do fato excludente nos arts. 9, 13–18, 44–59 e 66–74 da Lei 15.040, no regime aplicável. CDC depende de relação de consumo demonstrada; pessoa jurídica não é consumidora automaticamente. Valide exigências de habilitação, manutenção e aeronavegabilidade por norma operacional e contrato, diferenciando declaração inicial, alteração relevante, exclusão e agravamento com nexo. Não chame qualquer exigência de manutenção de padrão necessariamente legítimo, nem sua violação de exclusão automática. Examine comunicação de alteração, falta de prêmio/notificação, renovação, cessão do interesse, terceiros e cosseguro nos dispositivos pertinentes, sem confundir resseguro com devedor direto de toda indenização.

6. SINISTRO E CONTENÇÃO. Confira canais de aviso, documentos essenciais previamente exigidos, relatórios de regulação/liquidação, recusa motivada, prazos legais de decidir e pagar, hipóteses de suspensão e eventual prazo especial. Não trate prazo de 120 dias dos seguros do Capítulo III da 496 como regra automática de todo RETA. Distinga despesas de contenção/salvamento, manutenção ordinária e custo de defesa, inclusive limite próprio dos arts. 67 e 98, § 2º, da Lei 15.040. Examine proteção de dados e acesso legal à prova SIPAER. A conclusão da regulação não depende necessariamente de encerramento da investigação preventiva.

7. OPERAÇÃO INTERNACIONAL E SAÍDA. Se houver exposição internacional, analise o contrato de transporte, Montreal e normas locais aplicáveis separadamente da apólice. Patamar de responsabilidade do transportador não é por si capital mínimo universal do seguro nem valor garantido de toda indenização; morte/lesão possui sistema em dois níveis, não simples teto. Use revisão de DES aplicável ao fato e fonte oficial. Mostre matriz requisito/fonte/cláusula/situação/prova/recomendação, separando conformidade demonstrada, risco e informação faltante; indique endosso ou ajuste a negociar, responsável e efeito concreto. Não prometa aceitação da seguradora nem dispense seguro obrigatório com base apenas na revisão documental.

## Dicas

• Confira o texto das condições ligado à proposta e a cadeia de endossos, não somente o resumo comercial do corretor.
• Separe o RETA básico de coberturas adicionais e casco: a regra de franquia de uma modalidade não se transfere à outra.
• A nova Lei 15.040 prevalece sobre norma infralegal incompatível no regime temporal pertinente. A Resolução CNSP 496/2026 contém transição própria, mesmo já publicada e vigente.
• Registre fonte, data, operação e método para atualizar limites obrigatórios; não use número histórico em OTN, capital em DES ou cotação sem memória de cálculo e base aplicável.
• Exija que o parecer identifique se uma lacuna é obrigação legal, risco operacional ou cobertura adicional a negociar. Não invente percentuais de perda total, prêmio ou limites comerciais.
• Verifique deveres relativos a manutenção e piloto por habilitação/escopo atual, com nexo e regime da cláusula; não transforme nomenclatura antiga de certificado em critério universal de perda de garantia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
