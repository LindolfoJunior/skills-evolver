---
name: "consumidor-mediacao-e-conciliacao-pre-processual-consumerista-procon-cejusc-consumidor-gov-br"
description: "Estratégia e minuta para solução consensual consumerista, com escolha informada do canal, preservação de prazos, sigilo e exame da eficácia do acordo. Use quando: Quando tentativa consensual for útil e segura ao caso, antes ou durante eventual processo, sem impor exaurimento administrativo, adiar urgência ou presumir suspensão de prazo pelo mero protocolo."
---

# 100046 — Mediação e Conciliação Pré-Processual Consumerista (PROCON, CEJUSC, consumidor.gov.br) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estratégia e minuta para solução consensual consumerista, com escolha informada do canal, preservação de prazos, sigilo e exame da eficácia do acordo.

## Quando usar

Quando tentativa consensual for útil e segura ao caso, antes ou durante eventual processo, sem impor exaurimento administrativo, adiar urgência ou presumir suspensão de prazo pelo mero protocolo.

## Prompt

Elabore estratégia e minuta de reclamação, convite ou requerimento consensual, não um envio ou acordo automaticamente aceito.
1. Coletar objeto, partes e representação, fatos/data, documentos, valores, canais já usados e protocolos, medidas urgentes, prazos materiais/processuais, proposta desejada e limites autorizados pelo interessado. Minimizar CPF/contatos no corpo público; nunca solicitar senha gov.br. Não inventar documentos, estatística, resposta ou resistência do fornecedor.
2. Comparar canais sem sequência obrigatória. Consumidor.gov.br: conferir empresa participante e regras vigentes; FAQ oficial consultado em16/11/2026 informa até10dias para resposta e20dias para avaliação, a confirmar na utilização. Não são prazo judicial, garantia de solução ou indenização automática. Regras de participação/serviço podem mudar; não usar como fonte única para afirmar voluntariedade de setores sujeitos a norma superveniente. PROCON: órgão administrativo de defesa do consumidor, pode conciliar e fiscalizar/sancionar nos limites legais; não é reservado a ilícitos sistemáticos e não substitui sentença de indenização. Conferir notificação, procedimento e norma local, sem prazo universal de10dias nem confundir atendimento com processo sancionador. CEJUSC: arts.165–166 CPC e24 Lei13.140/2015, organização pelo tribunal/CNJ; art.174 CPC cuida de câmaras administrativas, não é fundamento genérico do CEJUSC. Verificar competência, acesso, assistência, custos e normas do centro concreto. Câmara privada exige identificar entidade, qualificação/imparcialidade, regulamento, consentimento e custos; PROCON/ANTT/SUSEP não são, só por serem órgãos, câmaras privadas. Canais regulatórios têm atribuições próprias; confirmar serviço disponível antes de indicar.
3. Prazos: fazer mapa separado de decadência e prescrição, com marcos e prova. CDC26 refere-se à decadência dos vícios e prevê que reclamação comprovadamente formulada perante fornecedor obsta decadência até resposta negativa inequívoca; analisar comunicação efetiva e pertinência mesmo se intermediada por canal, sem afirmar que toda reclamação é inócua ou suficiente. CDC27 não rege todas as pretensões. Reclamação administrativa não suspende/interrompe automaticamente toda prescrição; verificar causa legal própria, inclusive eventual reconhecimento do direito, sem presumir.
Na mediação regida pela Lei13.140, art.17 caput institui o procedimento na DATA PARA A QUAL foi marcada a primeira reunião, e seu parágrafo único suspende prescrição enquanto transcorrer o procedimento. Não confundir com data do requerimento, convite ou ato de agendar. Documentar marco e termo final do art.20; não prometer suspensão pelo simples pedido ao CEJUSC, nem transportar automaticamente à decadência. Suspensão não significa reinício integral do prazo. Distinguir art.34 e seu regime de conflitos no âmbito da administração pública, sem aplicá-lo a qualquer reclamação contra fornecedor privado no PROCON. Se prazo iminente/urgência, preservar direito por medida adequada e tempestiva; não recomendar aguardar negociação como proteção garantida. Em processo em curso, suspensão depende da providência/decisão aplicável, e não impede medidas urgentes(art.16§2).
4. Participação e sigilo: autonomia, decisão informada e vedação de constrangimento. Cláusula de mediação e dever de primeira reunião precisam ser examinados no regime aplicável; ninguém é obrigado a permanecer(art.2§2) ou aceitar acordo. Distinguir advogado de parte do mediador imparcial, que não decide. Conferir assistência das partes, arts.10/26 e ressalvas legais, sem regra universal de dispensa ou obrigatoriedade.
Confidencialidade da mediação tem alcance e exceções dos arts.30–31 e CPC166; não recomendar juntar propostas/admissões sigilosas como prova de resistência ou dano moral. Distinguir documentos preexistentes de materiais produzidos exclusivamente para negociação. Campos públicos do consumidor.gov não são sessão confidencial: remover dados pessoais, saúde, documentos e segredos não necessários e revisar visibilidade de anexos antes do compartilhamento. Protocolos de atendimento não provam, sozinhos, dano moral ou ilicitude.
5. Redigir apenas o documento da via escolhida: identificação adequada ao canal; cronologia objetiva e comprovada; fundamento pertinente; providência específica, valores e cálculo quando disponível; anexos realmente existentes; prazo solicitado fundamentado e canal de retorno. Para CEJUSC/convite, delimitar conflito, proposta e disponibilidade sem assumir consentimento da outra parte. Não usar ameaça de exposição pública, multa ou persecução criminal para forçar acordo.
6. Acordo: conferir capacidade, poderes específicos, consentimento, objeto transigível, obrigações certas, valores, datas, forma de cumprimento, encargos proporcionais, consequências do inadimplemento, extensão da quitação e direitos preservados. Não impor renúncia genérica ou consentir em nome do cliente. Art.20 parágrafo único Lei13.140: termo final com acordo constitui título extrajudicial; homologação judicial o torna judicial. Para outros instrumentos verificar requisitos próprios, sem transformar qualquer troca de mensagens em título. CPC515II/III distingue homologação de autocomposição judicial/extrajudicial: não basta dizer que foi firmado no prédio do CEJUSC. Direitos indisponíveis transigíveis exigem art.3§2(homologação e oitivaMP). Não presumir que declaração de acordo já representa pagamento ou cumprimento.
7. Entregar recomendação com motivos, alternativas e próximo passo, datas de controle e lacunas. Não inventar índice de êxito. Acesso à Justiça não depende de tentar todos os canais, e eventual acordo será decisão informada do interessado. Não publicar reclamação, transmitir dados, aceitar termos ou assinar acordo sem autorização específica; documentos altamente consequenciais exigem atuação direta do titular conforme fluxo aplicável.

## Dicas

• Escolha canal pela utilidade, urgência e atribuição, não pela regra de tentar todos antes do Judiciário.
• Mero pedido de mediação não garante suspensão: confira data para a qual foi marcada a primeira reunião, procedimento e termo final. Não confunda decadência doCDC26 com prescrição.
• PROCON não tem prazo único nacional para todo atendimento; confira ato concreto. Prazos operacionais da plataforma exigem verificação atual.
• Proteja dados nos campos públicos; propostas e admissões de mediação têm sigilo e exceções próprias.
• Acordo firmado não significa cumprido ou homologado. Verifique título, poderes, quitação e direitos preservados antes de aceitar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
