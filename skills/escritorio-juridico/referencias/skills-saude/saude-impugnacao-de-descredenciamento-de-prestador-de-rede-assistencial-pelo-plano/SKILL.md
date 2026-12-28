---
name: "saude-impugnacao-de-descredenciamento-de-prestador-de-rede-assistencial-pelo-plano"
description: "Avalia rescisão de credenciamento e alteração de rede sob a perspectiva do prestador, separando o aviso contratual das obrigações assistenciais da operadora. Estrutura impugnação, transição segura e eventual reparação sem presumir direito permanente à credencial. Use quando: Quando médico, clínica ou hospital recebe aviso de saída da rede e precisa conferir contrato, forma da rescisão, investimentos e pacientes afetados. Distingue prestador hospitalar, não hospitalar e contratação indireta, com normas específicas para substituição, redução e comunicação."
---

# 100037 — Impugnação de Descredenciamento de Prestador de Rede Assistencial pelo Plano (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia rescisão de credenciamento e alteração de rede sob a perspectiva do prestador, separando o aviso contratual das obrigações assistenciais da operadora. Estrutura impugnação, transição segura e eventual reparação sem presumir direito permanente à credencial.

## Quando usar

Quando médico, clínica ou hospital recebe aviso de saída da rede e precisa conferir contrato, forma da rescisão, investimentos e pacientes afetados. Distingue prestador hospitalar, não hospitalar e contratação indireta, com normas específicas para substituição, redução e comunicação.

## Prompt

OBJETIVO: analisar o descredenciamento indicado e preparar impugnação contratual e/ou pedido judicial proporcionais, conforme a posição do prestador.

COLETA DO CASO
1. Prestador e operadora, registros, categoria, serviços, contratação direta/indireta, cooperado ou empregado; planos afetados e município.
2. Contrato e aditivos, prazo determinado/indeterminado, hipóteses de saída, aviso, renovação, penalidades e foro/arbitragem.
3. Ato de rescisão, autor, motivo, notificação, ciência e data efetiva; alegação de fraude, infração sanitária/fiscal ou encerramento de atividades, com prova.
4. Histórico da relação, investimentos relevantes, exigidos e ainda não recuperados; receita, despesas evitadas e dependência efetivamente documentadas.
5. Pacientes em internação, tratamento continuado, pré-natal, pré-operatório ou atenção especial, com identificação mínima, laudo e plano de continuidade.
6. Alteração hospitalar, parcial de serviços, urgência/emergência ou não hospitalar; substituto, equivalência, localização, capacidade e comunicação aos beneficiários/ANS.
7. Autorizações ou protocolos de alteração de rede, comunicados e resposta da operadora; oferta de transição, pagamentos pendentes e negociações.
8. Objetivo concreto: prazo de transição, manutenção temporária, pagamento, indenização ou outro; urgência, processos anteriores e documentos faltantes.

ANÁLISE
1. Separe relação contratual entre prestador e operadora e compromisso assistencial da operadora perante beneficiários. Lei 9.656, arts. 17, 17-A e 18, RN 503/2022 e CC são pontos de partida. Não há credenciamento irrevogável apenas porque o prestador integrava a rede. Art. 473 do CC rege denúncia unilateral quando admitida e sua notificação; investimentos consideráveis podem exigir prazo compatível, com prova. Arts. 317 e 474 não criam, por si, aviso mínimo de resilição para todo prestador.
2. RN 503, art. 16, exige critérios de vigência e saída expressos, prazo de notificação e exceções e identificação/comunicação dos pacientes com necessidades de continuidade. Examine validade da cláusula, aviso e exercício concreto, sem escolher automaticamente o prazo mais favorável ao prestador ou inventar mínimos distintos para PF/PJ.
3. Não hospitalares: RN 567/2022 sucedeu a RN 365. Confira equivalência, continuidade, comunicação aos beneficiários com trinta dias, exceções dos arts. 8º a 10 e restrições específicas, critérios CNES e geográficos. Esse aviso assistencial não é automaticamente o prazo contratual devido ao prestador nem obrigação de comunicar cada saída não hospitalar à ANS como se hospital fosse. Rede indireta não afasta a responsabilidade de garantia de acesso da operadora.
4. Hospitalares: Lei 9.656, art. 17, e RN 585/2023, com alterações e vigência atuais, distinguem substituição equivalente, redimensionamento por redução, exclusão parcial de serviços e suspensão temporária. Confira autorização expressa para redução, comunicação e equivalência, exceções e capacidade, não apenas distância ou nome comercial. A RN 609/2024 fixou início em 31/12/2024; mudanças operacionais da RN 677/2026 no Anexo II exigem consultar sistema eletrônico atual. Não use a redação original da vigência ou um manual antigo para negar alteração regularmente processada.
5. Internação: art. 17, § 2º, exige manutenção e pagamento até alta a critério médico quando a substituição decorre de vontade da operadora, observada a hipótese. O § 3º prevê transferência equivalente e sem ônus na situação sanitária ali descrita. Para outros tratamentos, RN 503, arts. 16 e 18, exige continuidade com recursos aptos, não permanência eterna do mesmo prestador em toda oncologia, gestação ou doença crônica. Compare risco, equivalência e transição concreta, sem interromper atendimento como coerção comercial.
6. Caracterize eventual inadimplemento/abuso com documentos: aviso irregular, investimento, mudança discriminatória, risco assistencial e justificativa contrária. Tutela para impedir ou postergar saída exige fundamento específico, prazo e viabilidade; formule alternativa de transição/transferência segura e pedidos de pagamento de contas quando cabíveis. Direito do paciente à assistência não equivale automaticamente a direito do prestador a toda receita futura.
7. Quantifique prejuízo efetivo e nexo: faturamento bruto dos últimos doze meses não é lucro cessante mensal garantido, e continuidade de custos evitáveis/receitas alternativas importa. Dano moral institucional requer prova de honra objetiva, não perda de credencial apenas. Não imponha exclusividade ou restrição ao exercício profissional vedadas pelo art. 18 e RN 503.
8. Se houver infração regulatória, indique petição/documentos ao canal competente da ANS, separando demanda de contratualização do prestador, alteração de rede e reclamação do beneficiário por acesso. A ANS não se torna amicus curiae por simples notificação e fiscalização não garante restabelecer relação comercial. Preserve direitos dos pacientes e requisitos próprios de portabilidade do art. 8º-A da RN 438 quando pertinente, sem usá-la como substituto de cuidado em curso.


REGRAS E ENTREGA
Atue como advogado(a) brasileiro(a) de saúde suplementar. Confirme a posição da parte, a finalidade e a data dos fatos antes de redigir. Não invente documentos, condutas, índices, normas, julgados ou resultado de protocolo. Pesquise fontes oficiais vigentes e delimite o que foi efetivamente confirmado, distinguindo contrato, regulação, ato sancionador e tutela judicial. Minutas e consultas públicas não são normas já aprovadas. Não envie documentos, faça reclamações reais ou use contas de pacientes e prestadores.
Individualize dever, prova, dano e nexo. Autorização assistencial, cobertura devida ao beneficiário e crédito contratual do prestador são questões distintas. Verifique legitimidade, competência, cláusula de foro, arbitragem e adequação do rito; valor baixo não garante Juizado nem dispensa prova técnica. A relação prestador-operadora não recebe CDC automaticamente nem é necessariamente imune a controle civil e regulatório por ser empresarial. Defina prescrição por natureza e exigibilidade, sem prazo geral de três anos para todo tema de saúde. Acessórios dependem do regime temporal, mora e obrigação, sem cumulação incompatível de correção e juros.
Proteja dados de saúde e terceiros: finalidade, base legal, necessidade, sigilo profissional, acesso restrito e conservação pertinente. Não exija prontuário integral indiscriminadamente, nem trate anonimização como simples retirada do nome. Atribua papéis LGPD pela atividade e decisões efetivas, sem concluir que todo prestador e operadora são controladores conjuntos em todos os fluxos. Explique os dados/documentos realmente necessários e eventuais medidas de sigilo judicial.
Entregue: 1) síntese, lacunas e posição processual; 2) cronologia e matriz de documentos; 3) enquadramento com fontes oficiais e limites; 4) quadro de valores, cláusulas ou irregularidades; 5) solução principal, alternativas e riscos; 6) minuta adequada e pedidos proporcionais; 7) checklist para revisão humana e providências ainda pendentes. Tutela e multa exigem pressupostos e adequação, não prazo ou deferimento garantidos.

## Dicas

Verifique quem encerrou o vínculo e qual rede/serviço está sendo alterado. RN 567 trata de não hospitalares; RN 585 de rede hospitalar, com vigência e alterações próprias. Aviso ao beneficiário e aviso contratual ao prestador não são o mesmo requisito. Documente investimentos, prazo de transição e cuidado em curso; faturamento bruto não prova lucro cessante. Peça medida temporária e viável quando houver fundamento, sem presumir credenciamento perpétuo ou participação obrigatória da ANS no processo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
