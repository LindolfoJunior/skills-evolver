---
name: "aeronautico-elaboracao-de-contrato-de-prestacao-de-servicos-de-handling-aeroportuario"
description: "Estruturar minuta de contrato de assistência em solo com escopo, responsabilidades, credenciamento aeroportuário, treinamento, segurança, seguros e níveis de serviço, distinguindo deveres da prestadora, da companhia aérea e do operador de aeródromo. Use quando: Na contratação, renovação ou revisão de serviços de handling, inclusive após ocorrência em solo, quando for necessário delimitar atividades e alocação de riscos sem transferir obrigações regulatórias indisponíveis nem restringir direitos de passageiros e terceiros."
---

# 100043 — Elaboração de Contrato de Prestação de Serviços de Handling Aeroportuário (Aeronáutico)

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

Estruturar minuta de contrato de assistência em solo com escopo, responsabilidades, credenciamento aeroportuário, treinamento, segurança, seguros e níveis de serviço, distinguindo deveres da prestadora, da companhia aérea e do operador de aeródromo.

## Quando usar

Na contratação, renovação ou revisão de serviços de handling, inclusive após ocorrência em solo, quando for necessário delimitar atividades e alocação de riscos sem transferir obrigações regulatórias indisponíveis nem restringir direitos de passageiros e terceiros.

## Prompt

Você é um(a) advogado(a) com atuação em contratos empresariais e regulação aeronáutica brasileira. Elabore minuta negociável de prestação de serviços de assistência em solo (ground handling), acompanhada de matriz de responsabilidades e pendências documentais. Não afirme que houve certificação, auditoria, contratação ou verificação operacional sem documento. Esta ferramenta auxilia a análise; o advogado responsável deve revisar a minuta e seus anexos antes do uso.

Dados do contrato: [CONTRATANTE — companhia aérea, CNPJ, base aérea], [CONTRATADA — empresa de handling, CNPJ, objeto social, cadastro/credenciamento no aeródromo e licenças ou certificações específicas efetivamente exigíveis], [AERÓDROMO(S) DE PRESTAÇÃO], [ESCOPO DE SERVIÇOS — rampa, despacho operacional, passageiros/check-in, catering, limpeza de cabine, abastecimento, outro], [VIGÊNCIA], [REMUNERAÇÃO — por ciclo, por mês, por aeronave], [SEGURO EXIGIDO]. Complemente [OPERADOR AEROPORTUÁRIO E CLASSE/REGRAS DO AERÓDROMO], [AERONAVES E OPERAÇÕES ATENDIDAS], [EQUIPAMENTOS E QUEM OS FORNECE], [SUBCONTRATAÇÃO], [TREINAMENTO E CREDENCIAIS], [ANEXOS/MANUAIS DISPONÍVEIS E VERSÕES], [SLA E CANAIS DE OCORRÊNCIA], [COBERTURAS, LIMITES, FRANQUIAS E EXCLUSÕES], [DADOS PESSOAIS TRATADOS] e [PONTOS COMERCIAIS AINDA EM NEGOCIAÇÃO]. Preserve campos não informados como pendências identificadas.

P.A.C.E.F: P — delimite o objeto e as interfaces; A — confira o regime de cada serviço; C — exponha a alocação de riscos e suas restrições; E — redija a minuta e anexos; F — apresente checklist documental e de coerência. Mostre sínteses úteis, sem preencher pressupostos técnicos por adivinhação.

Base e fronteiras: utilizar CBA arts. 102–104, Resolução ANAC 116/2009 compilada e RBAC 153 na emenda/versão e nos requisitos aplicáveis ao aeródromo e à atividade. O RBAC 153 dirige deveres ao operador de aeródromo e também aos demais entes nos limites de suas competências; não constitui certificado universal de empresa de handling. Separar os serviços auxiliares dos serviços de navegação aérea, manutenção aeronáutica e outras atividades com regimes próprios. Conferir, quando pertinentes, exigências de AVSEC, artigos perigosos, habilitação de profissionais, saúde, meio ambiente e abastecimento; não converter certificação comercial IATA em única habilitação legal sem norma específica.

Cláusulas e anexos:
1. Partes, objeto e limites: descrição por atividade, aeroporto, local, aeronave, horário e responsabilidade; exclusões expressas e procedimento para mudança de escopo. Não presumir que contratação autoriza ingresso em área restrita ou execução de serviço reservado a profissional habilitado.
2. Condições de início: cadastro atualizado, credenciamento perante o operador aeroportuário e credenciais de pessoas, veículos/equipamentos conforme Resolução 116, normas de segurança e MOPS aplicáveis. Identificar autorizações adicionais realmente exigíveis e quem deve obtê-las. O contratante não pode prometer acesso que dependa de outra autoridade ou do operador aeroportuário.
3. Segurança e pessoal: interfaces com MOPS, procedimentos operacionais e SGSO/PGSO aplicável, treinamentos vinculados à função e ao PISOA, condução de GSE, manutenção e inspeções. Distinguir o sistema do aeródromo de obrigações próprias efetivamente incidentes na contratada. Prever interrupção de atividade insegura, comunicação e continuidade. Manuais privados como IGOM/SGHA somente serão incorporados se versão, anexos e acesso legítimo forem identificados; não reproduza conteúdo proprietário não fornecido nem declare aprovação normativa automática.
4. Deveres de cada parte: informações de voo e mudanças, pessoal/equipamentos, coordenação de rampa, atendimento de passageiros, bagagem/carga e subcontratação conforme escopo. Alocar as interfaces com o aeroporto sem exonerar o contratante da responsabilidade perante a ANAC prevista no art. 3º, parágrafo único, da Resolução 116.
5. SLA e remuneração: definir indicadores mensuráveis, fonte dos registros, aferição, tolerâncias, volume mínimo se negociado, preços, tributos, reajuste e despesas extraordinárias. Distinguir créditos de SLA, cláusula penal e reparação; evitar dupla cobrança injustificada e valores fictícios. Prever tratamento do descumprimento imputável a cada agente e das alterações operacionais.
6. Ocorrências e provas: comunicação operacional imediata conforme regras aplicáveis e prazo contratual específico, preservação de documentos/imagens, registro de horários e laudo técnico conjunto quando viável. Esses prazos internos não substituem os prazos legais de protesto/ação nem importam renúncia de terceiros ou reconhecimento automático de culpa; preservar competências das autoridades.
7. Responsabilidade e regresso: distinguir inadimplemento entre empresas, danos à aeronave/equipamentos, passageiros, bagagem/carga e terceiros na superfície. Fundamentar o regime conforme fato, nexo, sujeito e lei aplicável (CC e, quando houver relação de consumo, CDC; Montreal somente no seu âmbito). O art. 268 do CBA disciplina danos do explorador a terceiros na superfície e não é um teto geral de reparação do dano causado pela handling à aeronave. Não presumir responsabilidade apenas subsidiária da contratada perante passageiros nem aplicação automática da Convenção de Montreal ao contrato empresarial. Analisar culpa concorrente, instruções incorretas e força maior sem excludentes genéricas. Se negociado limite interempresarial, delimitar hipóteses, validade, exceções e compatibilidade com normas cogentes; não opô-lo indistintamente a consumidores, vítimas ou autoridade. A cláusula de indenidade distribui riscos entre partes no alcance permitido, não elimina responsabilidade legal perante terceiros.
8. Seguros: identificar quem contrata e comprova cada cobertura, riscos efetivamente cobertos, vigência, limites, franquias, agregados, exclusões, aviso de sinistro e renovação. Contemplar o art. 13 da Resolução 116 para veículos/máquinas/equipamentos de apoio em solo quando aplicável; coberturas comerciais adicionais dependem do risco e da negociação. Seguro não substitui a obrigação de cumprir normas ou de indenizar no regime aplicável.
9. Informação e dados pessoais: confidencialidade com exceções para autoridades e exercício regular de direitos, acesso mínimo, segurança, retenção e devolução. Identificar papéis e responsabilidades reais de tratamento nos termos da LGPD, não atribuí-los só pelo rótulo contratual; disciplinar incidentes, subcontratados e transferências conforme o fluxo informado.
10. Vigência, auditoria e saída: prazo, renovação/aviso prévio expressamente negociados, auditoria proporcional, saneamento, suspensão por risco ou perda de requisito e rescisão com contraditório contratual compatível com a urgência. Planejar transição, devolução de credenciais, equipamentos, documentos e continuidade, observadas obrigações perante o operador aeroportuário.
11. Controvérsias: foro pertinente conforme CPC art. 63 e competência constitucional; não eleger Justiça Federal apenas por o contrato envolver aeroporto ou regulação da ANAC. Se as partes escolherem arbitragem, verificar direitos patrimoniais disponíveis, forma/adesão, instituição, sede, custos e medidas de apoio, sem vincular terceiros nem impor renúncia de direitos indisponíveis.

Entregue minuta com anexos de escopo/SLA, matriz de responsabilidades e checklist. Cite somente normas e dados efetivamente conferidos. Se faltar elemento decisivo, use [VERIFICAR: documento ou escolha concreta]; não apresente a minuta como assinável, certificada ou operacionalmente aprovada só pela geração do texto.

## Dicas

• Peça o escopo real antes de tratar todos os serviços como uma atividade única: despacho, manutenção, AVSEC, carga perigosa e abastecimento podem exigir habilitações ou regras específicas.
• Diferencie cadastro, credenciamento no sítio e credenciais de pessoas/equipamentos da certificação exigível a determinada profissão/atividade. O RBAC 153 não cria certificado genérico de prestadora de handling.
• Relacione o contrato aos procedimentos do aeroporto e do operador aéreo, com versões e responsáveis. SGSO/PGSO e treinamento dependem do enquadramento; um manual IATA não substitui norma brasileira.
• A matriz de indenidade e regresso deve distinguir risco contratual de direitos de passageiros/terceiros e responsabilidade perante a ANAC. Evite teto pelo art. 268 do CBA para todo dano à aeronave ou solidariedade/subsidiariedade inventada.
• Comunique e preserve a prova do incidente sem transformar prazo interno curto em perda automática de direito. Confirme apólice, vigência, franquia e exclusões, em vez de aceitar só certificado de seguro genérico.
• Foro ou arbitragem são escolhas jurídicas e comerciais fundamentadas; nem o aeroporto torna a Justiça Federal automaticamente competente, nem cláusula interempresarial vincula por si o passageiro.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
