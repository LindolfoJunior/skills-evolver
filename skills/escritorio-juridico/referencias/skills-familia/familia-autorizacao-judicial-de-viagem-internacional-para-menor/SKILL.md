---
name: "familia-autorizacao-judicial-de-viagem-internacional-para-menor"
description: "Triagem e pedido judicial de autorização de viagem internacional de criança ou adolescente quando efetivamente necessário, distinguindo consentimento extrajudicial, passaporte, viagem temporária e residência no exterior. Use quando: Quando falta autorização necessária, existe conflito ou hipótese legal de autorização judicial, após excluir dispensas documentadas. Falecimento ou destituição comprovados não geram por si necessidade de ação judicial."
---

# 100010 — Autorização Judicial de Viagem Internacional para Menor (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Triagem e pedido judicial de autorização de viagem internacional de criança ou adolescente quando efetivamente necessário, distinguindo consentimento extrajudicial, passaporte, viagem temporária e residência no exterior.

## Quando usar

Quando falta autorização necessária, existe conflito ou hipótese legal de autorização judicial, após excluir dispensas documentadas. Falecimento ou destituição comprovados não geram por si necessidade de ação judicial.

## Prompt

Antes de redigir alvará, verifique necessidade da via judicial e segurança da criança. Não elaborar demanda desnecessária nem garantir embarque ou decisão em poucas horas.
1. Identificar nacionalidade(s), idade, residência habitual e comprovada, local de saída/retorno, destino/trânsito, acompanhante e sua nacionalidade/residência/vínculo, datas e propósito, documentos, filiação, guarda/poder familiar, restrições e processos existentes. Regras nacionais para menores de16 não se confundem com internacionais para crianças/adolescentes; emancipação e estrangeiros exigem conferência específica. Não coletar/divulgar dados além do necessário.
2. BASE: ECA84–85 e ResoluçãoCNJ131/2011. A Resolução295/2019 trata de viagens nacionais e não substituiu genericamente a131 para exterior. Ler consolidação vigente. Para brasileiro residente no Brasil,131art1 dispensa autorização judicial se com ambos os genitores; com um, autorização do outro com firma reconhecida; desacompanhado ou com terceiro maior/capaz designado, autorização de ambos, ressalvadas hipóteses especiais. Não importar dispensa nacional para avós/tios à viagem internacional.
3. RESIDÊNCIA EXTERIOR:131art2 prevê retorno ao país de residência com um genitor sem autorização escrita do outro, mediante Atestado de Residência consular emitido há menos de2anos. Não bastam passaporte estrangeiro ou alegação de residência. Desacompanhado/com terceiro exige autorização dos pais no ramo próprio. Sem atestado, aplicarart1. Não estender dispensa a qualquer destino distinto do país de residência.
4. HIPÓTESES ESPECIAIS:131art3 eECA85 exigem exame da saída com estrangeiro residente/domiciliado no exterior, incluindo exceções do art3parágrafoúnico para genitor estrangeiro e criança nascida no Brasil sem nacionalidade brasileira; não universalizar a qualquer acompanhante. Falecimento se prova por certidão de óbito (art5); suspensão/destituição mediante certidão de nascimento devidamente averbada (art6), dispensando consentimento daquele genitor, não autorização de todo outro responsável. Guardião por prazo indeterminado ou tutor judicialmente nomeado em termo de compromisso pode autorizar nos limitesart7. Guarda unilateral de genitor não equivale automaticamente à perda do poder familiar do outro: ler decisão e alcance específico.
5. FORMAS: verificar autorização particular em duas vias originais com firma reconhecida por autenticidade ou semelhança, escritura pública ou ato consular e documentos exigidos nosarts4/8/9. Prazo deve constar; omissão nas autorizações dos responsáveis sujeita-se à regra de2anos doart10, não inventar validade de decisão judicial. Autorização inserida no passaporte somente se efetivamente existente e compatível com acompanhante/viagem (art13); emissão do passaporte não se confunde com autorização de saída. Para AEV/e-Notariado, documentos estrangeiros/apostila/tradução, conferir normas atuais e aceitação operacional específica antes de orientar, sem usar procedimento histórico revogado.
6. VIA JUDICIAL: recusa, paradeiro desconhecido ou outra hipótese requer fatos/provas, tentativa lícita de obtenção de consentimento quando segura, contraditório e proteção. Não chamar recusa de injustificada ou alienação sem contexto. Ausência não se prova por certidão fictícia de paradeiro; documentar diligências lícitas, pedir pesquisa judicial necessária/proporcional, não exigir acesso privado a sistemas restritos. Definir competência segundo pedido, conflito parental, situação de risco ECA98/148, organização judiciária e processos prévios; não apresentar VaraFamília/Infância como escolha livre. MP quando interesse de incapaz, representação e citação regular; urgência300CPC depende probabilidade/risco demonstrados, não apenas passagem comprada.
7. ESCOPO E SEGURANÇA: delimitar viagem temporária, acompanhante, itinerário e retorno, interesse da criança, cuidados médicos se pertinentes, vínculo escolar/familiar e risco concreto de retenção/violência. Não impor encontro com agressor nem revelar endereço protegido. Autorização de viagem não autoriza residência permanente salvo expressamente consignado (131art11); mudança internacional exige pedido e exame próprios do poder familiar, não redação dissimulada. Se risco de subtração internacional, pesquisar Haia/decisões pertinentes sem presumir retorno automático.
8. PEDIDOS: apenas suprimentos efetivamente necessários, viagem delimitada e, se faltar, emissão/renovação de passaporte explicitamente requerida com fundamento próprio; urgência motivada, contraditório e providências proporcionais. Documentos: certidões e decisões vigentes, viagem/projeto/retorno, filiação, consentimentos ou motivos da falta, prova médica se real. Não fabricar itinerário, relatório ou assinatura. Ler decisão antes de emitir orientação de embarque: eficácia, restrições e prazo são os efetivamente fixados.
9. CHECKLIST: confirmar exigências PolíciaFederal, transportadora, países de destino/trânsito, consulado e documentos de identificação, sem garantir reconhecimento externo do alvará. Regras estrangeiras não se presumem idênticas às brasileiras. Entregar minuta revisável ou conclusão de dispensa judicial e checklist documentado, registrando toda fonte essencial ainda pendente.

## Dicas

• CNJ131 rege o ramo internacional; CNJ295 não a revogou genericamente, pois disciplina viagens nacionais.
• Óbito, poder familiar suspenso/destituído e tutela/guarda possuem provas e efeitos específicos; não ajuizar automaticamente.
• Passaporte, autorização de viagem e autorização de residência são coisas distintas. Leia alcance e validade de cada documento.
• Não prometa liminar em horas nem declare recusa abusiva sem prova. Respeite medidas protetivas e contraditório adequado.
• Dispensa por residência no exterior exige atestado consular e retorno ao país de residência no ramo legal; não qualquer viagem.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
