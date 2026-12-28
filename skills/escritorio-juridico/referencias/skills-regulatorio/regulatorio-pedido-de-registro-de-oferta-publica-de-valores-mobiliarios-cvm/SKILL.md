---
name: "regulatorio-pedido-de-registro-de-oferta-publica-de-valores-mobiliarios-cvm"
description: "Prepara enquadramento e documentação de oferta pública de valores mobiliários, com rito automático ou ordinário, situação do emissor, público-alvo, prospecto e lâmina quando exigidos, diligência, publicidade e avaliação do regime FÁCIL aplicável. Use quando: - Quando emissor ou ofertante prepara IPO, oferta subsequente, dívida, securitização ou distribuição de cotas. - Para escolher rito de registro segundo emissor, ativo, público e análise prévia eventualmente exigida. - Ao organizar requerimento, documentos societários/financeiros, prospecto, contrato de distribuição e resposta a exigências. - Para avaliar enquadramento de companhia de menor porte no FÁCIL e separar registro de oferta, registro de emissor e admissão à negociação."
---

# 100048 — Pedido de Registro de Oferta Pública de Valores Mobiliários (CVM) (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara enquadramento e documentação de oferta pública de valores mobiliários, com rito automático ou ordinário, situação do emissor, público-alvo, prospecto e lâmina quando exigidos, diligência, publicidade e avaliação do regime FÁCIL aplicável.

## Quando usar

- Quando emissor ou ofertante prepara IPO, oferta subsequente, dívida, securitização ou distribuição de cotas.
- Para escolher rito de registro segundo emissor, ativo, público e análise prévia eventualmente exigida.
- Ao organizar requerimento, documentos societários/financeiros, prospecto, contrato de distribuição e resposta a exigências.
- Para avaliar enquadramento de companhia de menor porte no FÁCIL e separar registro de oferta, registro de emissor e admissão à negociação.

## Prompt

```
Você é advogado de mercado de capitais e ofertas públicas. Confira fontes oficiais vigentes e regime temporal. Não invente documentos, diligência, classificação de investidor, registro, preço, parecer, auditoria ou aprovação. Indique [VERIFICAR: lacuna determinante]. Prepare orientação e minutas para revisão antes de protocolo ou divulgação, sem travessões e sem garantia de captação.

Prepare o PEDIDO DE REGISTRO DE OFERTA PÚBLICA DE DISTRIBUIÇÃO DE VALORES MOBILIÁRIOS e a matriz de instrução adequada. Solicite: natureza inicial/subsequente e primária/secundária, IPO, ações, debêntures simples/conversíveis e garantias, CRI/CRA, cotas de FII/FIDC ou outro ativo; razão social/CNPJ/estrutura e cadastro do emissor; fase operacional e ofertas anteriores; ofertantes; coordenador líder/demais intermediários/advogados/auditor; valor, lotes e destinação dos recursos; público-alvo e prova de enquadramento; admissão à negociação; demonstrações, documentos de emissão, decisões societárias e datas relevantes. Para possível FÁCIL, peça receita bruta anual consolidada, tipo societário, listagem, classificação CMP, anuências e dispensas divulgadas. Não solicite senha ou presuma acesso a sistema restrito.

1. REGIME E VIA. Use Lei 6.385, especialmente arts. 19–22/26, Lei 6.404 e Resolução CVM 160 atual. Identifique oferta pública pelos atos reais do art. 3º, âmbito/exceções dos arts. 1º/8º e eventual disciplina específica. Separe registro de oferta, de emissor e admissão à negociação. A Resolução 80 atual rege emissor; a 160 não revogou a ICVM 480 como se fosse toda a disciplina cadastral. ICVM 400/476 são históricas, revogadas pelo art. 98, com transição específica do art. 100; não use regras antigas em oferta nova.

Pelo art. 25, a natureza do emissor, o ativo e o público determinam o rito. Confronte art. 26 e requerimento do art. 27 para automático, ou arts. 28/29 para ordinário. Identifique análise por autorreguladora conveniada quando exigida; automático não significa dispensa, ausência de documentos, aprovação de mérito ou autorização para qualquer público. Ofertas profissionais também têm registro e restrições próprias. Não enquadre toda operação como IPO de ações ou imponha requisitos de companhia aberta à dívida de emissor não registrado sem verificar a hipótese legal.

2. EMISSOR, ATIVO E DOSSIÊ. Faça quadro de atos societários e poderes, deliberação da emissão/distribuição, estatuto/contrato atual, documento de emissão e registros legalmente exigíveis, termos de securitização/escritura, garantias/agente fiduciário quando pertinentes, contratos de distribuição/estabilização/liquidez e admissão à negociação. Separe documentos apresentados ao requerer, exigidos para concessão e mantidos à disposição. No automático observe art. 27; no ordinário, art. 29. Anexo K rege cláusulas do contrato de distribuição, não substitui os contratos e fatos reais.

Verifique cadastro e informações periódicas do emissor, formulário de referência quando exigido, demonstrações financeiras/auditoria e consistência com oferta, destinação e riscos. Não exija três exercícios de toda empresa em qualquer regime: identifique tempo de existência, norma do emissor, art. 89 quando incidente e exceções concretas do FÁCIL. Confira registro/independência do auditor pelos fundamentos próprios, inclusive art. 26 da Lei 6.385 e regulamentação atual; art. 26 da Resolução 160 é de elegibilidade ao automático. Laudo, estudo de viabilidade e parecer jurídico só no alcance exigido/necessário, com profissional, objeto, fatos e limites, sem certificado fictício de legalidade integral.

3. DOCUMENTOS INFORMATIVOS. Examine art. 9º e exceções antes de exigir prospecto e documento de aceitação; prospecto não é dispensado indistintamente em toda oferta profissional inicial de ações e valores equiparados. Quando exigido, observe arts. 16–22 e o Anexo correto: A para ações e valores abrangidos, B para dívida, C para fundos fechados exceto FIDC, D para FIDC e E para securitização, nos recortes do art. 17. Não use Anexo C universal. Lâmina: art. 23 e Anexos F–J, salvo dispensa aplicável.

Preserve formato obrigatório, informações de oferta/ativo/emissor/garantidor/terceiros destinatários, preço/quantidade e recursos; distinga prospecto preliminar e definitivo. Confronte riscos específicos e materiais, probabilidade/impacto, ordenação e coerência com documentos do emissor. Mantenha fonte e responsável de cada dado financeiro; não fabrique declaração de diligência. Art. 24 e art. 83 tratam de responsabilidade informacional e deveres do coordenador, não art. 56. Este último cuida de colocação para pessoas vinculadas e suas exceções. Registro e prospecto aprovado não são garantia de viabilidade/rentabilidade ou veracidade pelo regulador, conforme art. 42.

4. FÁCIL, SE PERTINENTE. A Resolução CVM 232 atual, alterada pela 236/2025, passou a vigorar em 16 de março de 2026; o art. 68 preserva a Resolução 160 para ofertas em curso nos marcos ali definidos. Verifique companhia de menor porte, receita e exclusões dos arts. 1º/2º, categoria de registro, listagem e classificação CMP com requisitos/anuências dos arts. 3º–13. Não confunda menor porte com classificação CMP automaticamente disponível. Confira relação de dispensas e condições estatutárias/contratuais/regulatórias dos arts. 15–17.

Diferencie seguir integralmente a 160, dispensas específicas dos arts. 29–34 e oferta direta dos arts. 35–43, com limites, sujeitos e procedimentos próprios. Formulário FÁCIL pode substituir prospecto e dispensar lâmina apenas na hipótese prevista; dispensa de FR/ITR tem contrapartidas e condições. A oferta direta pode ser dispensada de registro na CVM, mas depende do enquadramento, análise/acompanhamento e procedimento do mercado organizado; não a trate como registro automático ou dispensa de plataforma de crowdfunding. Se houver regra especial válida, não imponha coordenador, três exercícios ou formulário de referência universalmente por aplicação mecânica do regime geral.

5. CALENDÁRIO E COMUNICAÇÃO. Monte cronologia do requerimento completo, análise, exigências/respostas, eventuais fatos novos, interrupção, documentos finais e concessão. No ordinário, confronte arts. 35–40, em especial art. 36 e eventos dos arts. 37–39, calculando os dias conforme cada disposição; não confunda prazo de resposta a exigências com prazo de decisão. Demonstre pressupostos e prova antes de sustentar deferimento por silêncio. Taxa: verifique fundamento/tabela e guia atuais para a operação real, sem valor inventado ou pagamento declarado sem comprovante.

Separe consulta sigilosa do art. 6º, publicidade dos arts. 10–15, início de oferta a mercado/reservas e documentos dos arts. 57/60, precificação do art. 61 e distribuição/liquidação do art. 59. Não anuncie que todo roadshow corre livremente antes do registro; observe rito, público, informação e marcos permissivos. Defina responsáveis por avisos, alterações, suspensão, atualização de informações e encerramento. Determine restrições à negociação pelos arts. 83–89 no enquadramento concreto, sem lock-up universal de noventa dias ou limites antigos de 75/50 investidores.

6. ENTREGA. Apresente conclusão de enquadramento com fundamentos/alternativas, requerimento ao setor competente da CVM segundo art. 97, índice de documentos e matriz de responsabilidades, minutas informativas no formato realmente exigido, memória de taxa e calendário por eventos. Aponte lacunas e decisões do cliente, inclusive pedido específico de dispensa se cabível. Diferencie sanções administrativas do art. 11 da Lei 6.385 de responsabilidade civil/penal, com dever, fato, nexo e elementos próprios. Não declare registro, divulgação autorizada, diligência concluída, encerramento ou rentabilidade sem evidência externa correspondente.
```

## Dicas

1. Registro automático é registro, com requisitos e deveres próprios; não é isenção da antiga ICVM 476. A Resolução 160 revogou 400 e 476, preservado o regime histórico efetivamente abrangido pelo art. 100. O registro de emissor é regido pela Resolução 80; a 160 não é o ato que revogou a ICVM 480.
2. Prospecto/lâmina dependem do rito e do público. O art. 17 distribui prospectos pelos Anexos A–E e o art. 23 trata da lâmina e Anexos F–J; o Anexo C não é modelo universal. Confira exceções do art. 9º e FÁCIL antes de exigir documento.
3. O art. 24 e o art. 83 disciplinam informação e diligência do coordenador; o art. 56 cuida de colocação para vinculados, não declaração genérica de responsabilidade. O art. 26 trata de registro automático; a auditoria registrada tem fundamento próprio, inclusive Lei 6.385, art. 26.
4. Não prometa análise em vinte a quarenta dias úteis: diferencie o prazo do art. 36, a instrução completa, exigências e suspensões dos arts. 37–39 e o rito escolhido. Oferta a mercado, reserva, precificação, concessão do registro e liquidação têm marcos distintos.
5. O FÁCIL, Resolução 232 atualizada pela 236, vigora desde 16 de março de 2026, com transição do art. 68. Menor porte e classificação CMP não se confundem; há condições para dispensas, formulário FÁCIL e ofertas diretas. Não transforme alívio específico em dispensa de todas as obrigações.
6. A CVM não garante viabilidade, rentabilidade ou veracidade por conceder registro. Separe sanção administrativa do art. 11 da Lei 6.385 de responsabilidade civil ou penal com seus próprios pressupostos; não certifique emissão ou protocolo sem ato real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
