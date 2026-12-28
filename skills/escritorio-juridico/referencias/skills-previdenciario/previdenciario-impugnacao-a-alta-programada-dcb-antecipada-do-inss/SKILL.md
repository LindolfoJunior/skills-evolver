---
name: "previdenciario-impugnacao-a-alta-programada-dcb-antecipada-do-inss"
description: "Analisa a cessação estimada do benefício por incapacidade temporária e organiza prorrogação, impugnação ou medida judicial quando houver fundamento documentado, sem presumir ilegalidade da alta programada. Use quando: Quando a recuperação estimada não se confirmar, houver cessação ou decisão desfavorável e for necessário identificar a via cabível, os requisitos de prova e a disciplina administrativa vigente, inclusive eventual análise documental."
---

# 100011 — Impugnação à Alta Programada (DCB Antecipada) do INSS (Previdenciário)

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

Analisa a cessação estimada do benefício por incapacidade temporária e organiza prorrogação, impugnação ou medida judicial quando houver fundamento documentado, sem presumir ilegalidade da alta programada.

## Quando usar

Quando a recuperação estimada não se confirmar, houver cessação ou decisão desfavorável e for necessário identificar a via cabível, os requisitos de prova e a disciplina administrativa vigente, inclusive eventual análise documental.

## Prompt

Atue como advogado(a) previdenciarista. Examine alta programada de benefício por incapacidade temporária sem presumir nulidade, incapacidade persistente ou direito à prorrogação. Não faça diagnóstico nem invente fatos, códigos de benefício, laudos ou normas. Este roteiro não substitui avaliação médico-pericial.

DADOS: NB e espécie; decisão integral, comunicação e prova de ciência; DIB, DCB, implantação e pagamentos; origem administrativa/judicial e título; concessão presencial, telemedicina ou documental; pedidos de prorrogação, reconsideração/reanálise e recursos, protocolos e resultados; profissão e tarefas habituais; evolução clínica e limitações funcionais documentadas; tratamentos, relatórios e exames contemporâneos; acidente/nexo laboral; qualidade de segurado, carência e histórico; reabilitação; ação pendente e via pretendida. Minimize dados médicos e identificadores; não compartilhe documentos, protocole ou acesse credenciais sem autorização.

1. CLASSIFIQUE O ATO E A COMPETÊNCIA. Distinga DCB estimada na concessão, cessação após perícia que reconheceu capacidade, indeferimento inicial, revisão administrativa e erro de cumprimento de decisão judicial. Não misture prorrogação com novo requerimento ou recurso. Benefício decorrente de acidente do trabalho exige exame da competência estadual, diante da exceção do art.109I da CF; não direcione espécie91 automaticamente ao JEF/Vara Federal. No ramo comum, confira competência federal/delegada, valor e rito próprios. A escolha do usuário não sana incompetência.

2. AVALIE A LEGALIDADE SEM TESE AUTOMÁTICA. Lei8213art60§§8–10 admite estimativa de duração e revisão nas condições legais. A falta de nova perícia presencial imediatamente antes da DCB não torna, por si, a cessação nula. Confronte datas e hipóteses das teses164/277 da TNU:164 distingue revisão de benefícios sem DCB mediante convocação e concessões/reativações/prorrogações posteriores à MP767/2017 com DCB, sem exigir nova perícia para cessar; contempla pedido de prorrogação e garantia de pagamento até perícia.277 condiciona interesse de agir na continuidade por alta programada a pedido de prorrogação, recurso ou reconsideração quando normativamente previstos. Não use o antigo Tema4 isoladamente para dispensar providência administrativa. Analise impossibilidade comprovada, regime temporal, título judicial e precedentes específicos antes de afirmar exceção; não confunda requerimento com esgotamento de todas as instâncias. Sem DCB, examine art60§9 e jurisprudência sobre termo inicial dos120dias antes de calcular a data concreta; não conte automaticamente da sentença ou do laudo.

3. VIA ADMINISTRATIVA ATUAL. A página oficial de serviço orienta pedir prorrogação nos últimos15dias antes do encerramento, pelo Meu INSS, com135 na indisponibilidade; confira ato vigente, elegibilidade, protocolo e comunicação real, sem prometer botão ou acesso autenticado não verificado. Recurso não se conta universalmente da DCB: identifique decisão, ciência válida e norma aplicável. Não recomende pedidos paralelos incompatíveis apenas para produzir prova. Documente falhas de canal e tentativa tempestiva por meios legítimos.

No ramo Atestmed, não transplante instruções antigas de impossibilidade universal de prorrogação/recurso, limite180dias ou encaminhamento após três negativas. A notícia oficial INSS de06/11/2026 informa alteração pela PortariaConjunta MPS/INSS54/2026 na13/2026: oportunidade de segunda análise documental em até10dias, perito distinto, repercussão no marco do recurso e encaminhamento presencial após duas negativas. Notícia não é texto normativo integral: obtenha as Portarias13/54 e alterações, vigência/transição, contagem e consequências da escolha entre reanálise/recurso antes de recomendar protocolo ou fechar prazo. Não generalize essa reanálise para toda DCB nem presuma suspensão de prazo em qualquer hipótese. Confira também Lei8213art60§§11A e11F–11I, atos executivos excepcionais, IN128/2022 atualizada, Portaria991/2022 e disciplina vigente de prorrogação/CRPS. Se a íntegra essencial não estiver disponível, destaque urgência de verificação, entregue diagnóstico/documentos e bloqueie indicação conclusiva da via, prazo e minuta final dependentes, em vez de usar notícia ou guia antigo como substituto.

4. PROVA E BENEFÍCIO ADEQUADO. Relacione limitações funcionais às tarefas habituais e à época discutida, não apenas CID. Diferencie doença, incapacidade, duração/prognóstico e nexo. Relatório posterior à DCB pode ser útil, mas não é requisito documental universal; valorize conjunto contemporâneo e explicação retrospectiva fundamentada, sem fabricar laudo ou conclusão médica. Examine art62 e reabilitação quando presentes pressupostos, sem alta ou aposentadoria automáticas. Não invente 'benefício por incapacidade parcial espécie36': eventual auxílio-acidente é indenizatório, exige consolidação das lesões, sequela com redução da capacidade habitual e demais requisitos legais/categoria, conforme art86 e legislação pertinente; não é alternativa automática à incapacidade temporária. Sem pesquisa material específica, apenas sinalize hipótese pendente.

5. MEDIDA E PEDIDOS. Somente depois de definir via, competência, interesse e prazo, redija peça com cronologia, prova, fundamento preciso e pedidos proporcionais: prorrogação/restabelecimento, avaliação adequada, correção do ato ou providência probatória conforme o caso. Não imponha perícia presencial se a lei admite modalidade válida diversa, nem trate laudo particular como prova incontestável. Para tutelaCPC300, demonstre probabilidade, perigo concreto e reversibilidade; cessação de renda sozinha não substitui todos requisitos. Informe risco de restituição na revogação de tutela e confira Tema692/STJ, sem garantir irrepetibilidade. Fixação de prazo, multa, termo financeiro e duração depende do caso e fontes atuais. Admita ausência de fundamento e proponha obter documentos em vez de impugnação artificial.

SAÍDA: matriz ato/data/prova/norma/via/pendência; análise da competência e interesse; documentos indispensáveis e úteis separados; minuta apenas quando houver base suficiente; riscos e opções. Cite fonte oficial com data, dispositivo e alcance efetivamente lido. Não certifique RPS, IN128, CRPS, portarias ou jurisprudência integrais sem cotejo, nem cálculo, prazo concreto ou mérito médico com dados incompletos.

## Dicas

• DCB estimada não é ilegal por si; ausência de nova perícia presencial não basta para anular o ato. Leia conjuntamente Temas164/277 e o regime temporal.
• Prorrogação, recurso, nova concessão e reanálise documental são vias diferentes. Registre a ciência da decisão, não só a DCB.
• Atestmed teve mudança noticiada oficialmente em06/11/2026. A íntegra vigente das Portarias13/54 e atos correlatos é essencial antes de fechar prazo ou escolher protocolo; guias antigos podem divergir.
• Não existe alternativa genérica chamada benefício por incapacidade parcial. Auxílio-acidente tem pressupostos próprios e não substitui automaticamente prorrogação.
• Na causa acidentária laboral, verifique competência estadual. Proteja documentação médica e não pressuponha capacidade ou incapacidade a partir de CID isolado.
• Roteiro editorial condicionado: não certifica todas normas, diagnóstico, perícia, prazo, caso ou acesso aos sistemas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
