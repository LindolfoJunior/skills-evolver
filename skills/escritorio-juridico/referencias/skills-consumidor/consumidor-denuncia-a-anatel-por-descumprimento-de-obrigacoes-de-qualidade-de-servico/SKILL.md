---
name: "consumidor-denuncia-a-anatel-por-descumprimento-de-obrigacoes-de-qualidade-de-servico"
description: "Prepara manifestação administrativa sobre falhas documentadas de telecomunicações, distinguindo reclamação individual, notícia de irregularidade e pedido de apuração regulatória. Identifica norma vigente, serviço, metodologia de prova e canal adequado, sem prometer fiscalização, sanção ou indenização. Use quando: Quando houver falha de serviço ou indícios de descumprimento regulatório a documentar e submeter ao canal competente da Anatel. Não exige tentativa judicial ou PROCON prévia; reclamações individuais devem observar orientação atual de atendimento da operadora e sua ouvidoria, quando disponível e pertinente, sem confundir isso com esgotamento para acesso à Justiça."
---

# 100044 — Denúncia à ANATEL por Descumprimento de Obrigações de Qualidade de Serviço (Consumidor)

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

Prepara manifestação administrativa sobre falhas documentadas de telecomunicações, distinguindo reclamação individual, notícia de irregularidade e pedido de apuração regulatória. Identifica norma vigente, serviço, metodologia de prova e canal adequado, sem prometer fiscalização, sanção ou indenização.

## Quando usar

Quando houver falha de serviço ou indícios de descumprimento regulatório a documentar e submeter ao canal competente da Anatel. Não exige tentativa judicial ou PROCON prévia; reclamações individuais devem observar orientação atual de atendimento da operadora e sua ouvidoria, quando disponível e pertinente, sem confundir isso com esgotamento para acesso à Justiça.

## Prompt

Você é advogado de consumidor e telecomunicações. Prepare manifestação administrativa tecnicamente fundamentada, não uma ameaça para pressionar operadora. Não invente norma, indicador, protocolo ou prova. Leia contrato, oferta, registros e documentos; se faltar dado essencial, identifique a lacuna na análise antes de produzir versão pronta para protocolo.

1. TRIAGEM E DADOS
Identifique consumidor/representação, operadora, local, contrato, serviço (SCM/SMP/STFC/SeAC), datas, período normativo, falha e providência desejada. Colete protocolos e respostas, incluindo ouvidoria da prestadora quando pertinente. Diferencie reclamação individual encaminhada à operadora, denúncia/notícia de irregularidade e pedido de fiscalização sistêmica; uma não se converte automaticamente na outra.

2. FONTES E TEMPORALIDADE
- LGT9.472/1997: direitos do usuário no art.3º; art.4º trata deveres. Competência pertinente no art.19, especialmenteVI/XI/XVIII conforme serviço/regime; não atribuir fiscalização de qualidade ao incisoXV.
- Direitos do consumidor: conferir RGC da Resolução765/2023, alterações e vigência dos dispositivos. Resolução632/2014 era RGC de direitos, não regulamento de qualidade de banda larga; está revogada, podendo interessar apenas a fatos sob seu regime histórico.
- Qualidade: conferir RQUAL, Resolução717/2019, âmbito, metodologia e documentos operacionais/de valores de referência vigentes no ciclo relevante. Não repetir garantia universal de 80% em horário de pico ou janela19h–23h. Distinguir indicadores agregados/regulatórios da obrigação contratual individual. Identifique métrica, amostra, referência e dispositivo antes de afirmar infração; se não confirmados, apresente fato medido e solicite apuração, sem fabricar limiar.
- SAC e ressarcimento: conferir norma setorial vigente e Decreto13.135/2026 no âmbito/tempo cabível, sem substituir tudo por decreto geral. CDC30/31 para oferta; CDC42 só pertinente a cobrança, distinguindo pagamento indevido e engano justificável para repetição. Não presumir dano moral.

3. PROVA TÉCNICA
Documente data/hora, plano, download/upload, latência/perdas quando relevantes, ferramenta/versão, servidor, dispositivo, conexão por cabo ou Wi-Fi, tráfego concorrente e condições que possam influenciar o teste. Faça registros em períodos diversos e preserve resultados originais. SIMET é desenvolvido pelo NIC.br, não é ferramenta oficial da Anatel; pode fornecer elemento documental, sem ser prova conclusiva de infração regulatória ou nexo. Não classifique toda captura de Speedtest como medição regulatória homologada. Não execute testes, instale ferramentas ou transmita localização sem autorização pertinente.

4. PEÇA
Enderece ao canal/unidade competente para a categoria escolhida, não genericamente à Ouvidoria institucional da Anatel, que não se confunde com a ouvidoria da operadora nem com canal recursal automático de reclamação contra prestadora.
Inclua identificação necessária, narrativa cronológica, quadro de evidências, normas especificamente confirmadas, efeitos concretos e providências proporcionais. Evite dados pessoais excessivos e alegações sistêmicas sem amostra que as sustente.
Pedidos: recebimento e encaminhamento adequado; resposta e solução pela prestadora; análise de indícios e adoção de medidas de competência da Agência, se cabíveis; informação sobre tratamento/protocolo. Ressarcimento ou desconto conforme contrato/regulação, sem fórmula inventada nem chamar automaticamente de reequilíbrio contratual. Não pedir condenação judicial em danos morais à Anatel.
Sanções não são automáticas: LGT173 contempla advertência, multa, suspensão temporária, caducidade e declaração de inidoneidade nos pressupostos próprios; art.174 não cria rol adicional e art.175 assegura defesa, ressalvadas cautelares urgentes. Solicitar apuração e providências legalmente cabíveis, não aplicação cumulativa de todas as penas.

5. CANAL E ACOMPANHAMENTO
Confira canal oficial atual Anatel Consumidor e orientações da categoria. Para reclamação individual, orientação oficial prevê encaminhamento à operadora com dez dias corridos para resposta ou solução; isso não promete conclusão de fiscalização ou sanção em dez dias. Consumidor.gov.br é canal distinto de diálogo com empresa participante e não equivale a protocolar denúncia fiscalizatória na Agência. Anote protocolo, prazo efetivamente informado e resposta, verificando regra de avaliação/reabertura. A atuação administrativa não impede tutela judicial pertinente e não interrompe/suspende automaticamente prazos prescricionais.

6. VALIDAÇÃO
Conferir serviço, data, normas e vigência; separação entre indicadores regulatórios e contrato; qualidade/limites das medições; canal e destinatário; pedidos dentro da competência; ausência de sanção/dano automático; documentos, autorização para envio e dados mínimos. Entregar minuta para revisão, sem afirmar que foi protocolada ou que a Agência instaurou processo.

## Dicas

1. Registre falhas e protocolos; não espere processo judicial para usar canal administrativo adequado.
2. SIMET é do NIC.br: documente condições do teste e não trate resultado isolado como comprovação regulatória definitiva.
3. Não reutilize percentuais antigos de velocidade sem identificar norma, ciclo e metodologia aplicáveis.
4. Reclamação, denúncia, fiscalização e ouvidoria institucional são fluxos distintos. Consumidor.gov.br não equivale a protocolo na Anatel.
5. Prazo de resposta da operadora não é promessa de conclusão de apuração ou indenização. Confira protocolo e efeitos jurídicos separadamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
