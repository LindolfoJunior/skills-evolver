---
name: "regulatorio-pedido-de-autorizacao-para-operacao-portuaria-antaq"
description: "Prepara requerimento relativo a terminal/instalação portuária autorizada ou a afretamento de embarcação, separando outorga, contrato de adesão, liberação da operação, registro/CAA, competência e documentação de cada via. Use quando: - Quando empresa planejar construir ou explorar TUP ou outra instalação portuária autorizada fora do porto organizado. - Para organizar contrato de adesão, documentação territorial/ambiental ou pedido de TLO. - Quando empresa de navegação pretender afretar embarcação e precisar definir autorização, dispensa, registro ou CAA. - Para distinguir cabotagem, longo curso, apoio marítimo/portuário e eventual habilitação no BR do Mar antes do pedido."
---

# 100045 — Pedido de Autorização para Operação Portuária (ANTAQ) (Regulatório)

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

Prepara requerimento relativo a terminal/instalação portuária autorizada ou a afretamento de embarcação, separando outorga, contrato de adesão, liberação da operação, registro/CAA, competência e documentação de cada via.

## Quando usar

- Quando empresa planejar construir ou explorar TUP ou outra instalação portuária autorizada fora do porto organizado.
- Para organizar contrato de adesão, documentação territorial/ambiental ou pedido de TLO.
- Quando empresa de navegação pretender afretar embarcação e precisar definir autorização, dispensa, registro ou CAA.
- Para distinguir cabotagem, longo curso, apoio marítimo/portuário e eventual habilitação no BR do Mar antes do pedido.

## Prompt

```
Você é advogado de direito portuário, aquaviário e regulatório. Confirme objeto, regime, datas, fatos, fonte oficial vigente e documentos reais. Não invente infração, outorga, prazo, protocolo, licença ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão antes de envio ou atuação.

Prepare REQUERIMENTO PORTUÁRIO OU DE AFRETAMENTO, escolhendo uma via principal conforme a necessidade real. Solicite CNPJ/poderes e estrutura societária, objeto e fase, localização/poligonal e relação com porto organizado, carga/passageiros e movimentação, projeto/investimento/cronograma, domínio/posse/área da União, estudos/licenças/consultas e autorizações existentes. Para embarcação, peça nome/IMO/bandeira/características, EBN/outorga, fretador/afretador e vínculo, modalidade, gestão náutica/tripulação, navegação/rota/carga, período, contrato, circularização/bloqueios anteriores e eventual BR do Mar. Não confunda as vias nem invente autorização, sistema ou documento.

1. INSTALAÇÃO PORTUÁRIA. Lei 12.815, arts. 1º–2º/8º–14, e Decreto 8.033, arts. 26–35-A, distinguem instalações fora do porto organizado, concessão/arrendamento e pré-qualificação de operador. TUP movimenta/armazena cargas; ETC, IP4 e turismo têm objetos próprios. Use Resolução ANTAQ 71/2022 vigente e alterações/instruções atuais. A autorização é formalizada por contrato de adesão com o poder concedente, com interveniência da ANTAQ, e não autoriza imediatamente toda obra ou operação. O prazo é de até vinte e cinco anos, com prorrogações condicionadas à manutenção da atividade e aos investimentos necessários, não renovação automática.

2. INSTRUÇÃO E PROCEDIMENTO PORTUÁRIO. Monte checklist do art. 4º da Resolução 71: adequação ao planejamento, cadastro, atos/poderes, memorial/planta e ART/RRT, perfil de carga/embarcação, investimento/cronograma, direitos sobre o terreno, consultas aduaneira/municipal, documento ambiental cabível e manifestação marítima quando exigida. Observe art. 14 da Lei 12.815 e requisitos atuais das autoridades, sem impor LP universal anterior ao protocolo: termo de referência, licença cabível ou dispensa são hipóteses distintas. Em área da União, confira SPU e títulos/cessão, inclusive certidão de disponibilidade e condição suspensiva nos casos admitidos; não substitua domínio/uso por mera anuência genérica. Separe outorga portuária, licenciamento ambiental e regularização territorial.

3. PUBLICIDADE, OUTORGA E OPERAÇÃO. Distinga anúncio público decorrente do requerimento e chamada por iniciativa do poder concedente, com prazo de trinta dias para interessados e análise de viabilidade locacional. Processo seletivo só quando o quadro legal exigir, não arrendamento disfarçado nem direito automático pelo primeiro protocolo. Após instrução e deliberação, identifique ato e contrato de adesão reais. Para início de operação, confira arts. 29–30 da Resolução 71: cronograma, TLO, vistoria ou meio admitido, licença ambiental e demais documentos, inclusive ANP/segurança/município quando cabíveis. HTI é distinta e condicionada aos requisitos próprios. Alteração, ampliação, transferência ou operação excepcional têm vias específicas; não prometa autorização irrestrita. Pré-qualificação de operador no porto organizado ocorre perante sua administração, na forma do art. 25 da Lei 12.815, não substitui outorga de TUP.

4. AFRETAMENTO. Identifique primeiro navegação marítima ou interior e a modalidade, bandeira e empresa autorizada. Para o campo marítimo/apoio da Resolução 129/2025, confronte arts. 3º–6º: hipótese de autorização, dispensa e dever de registro no SAMA são distintos; uma dispensa não elimina documentação ou segurança. Nas hipóteses pertinentes de cabotagem a casco nu com suspensão de bandeira, examine art. 10 da Lei 9.432 e art. 4º, § 10, da Resolução 129, inclusive liberação quantitativa desde janeiro de 2026 e restrição ao bloqueio; não imponha frota própria/construção ou circularização a todo caso. Para BR do Mar por tempo, verifique habilitação ministerial, outorga/condições ANTAQ e hipótese específica da Lei 14.301 e Decreto 12.555, sem misturá-lo à dispensa geral de bareboat. Navegação interior requer a norma própria, sem aplicação automática da 129.

5. CIRCULARIZAÇÃO E DOCUMENTOS DO AFRETAMENTO. Quando exigida, processe no SAMA segundo a Resolução 129: características, carga/rota, prazos por navegação, resposta/bloqueio, negociação e decisão de disponibilidade; não substitua por declaração unilateral ou anúncio genérico no DOU e não atribua preferência nominativa à Transpetro. Arts. 13–19 regem solicitação, autorização, CAA, contrato e encerramento. Diferencie afretador, que recebe o uso, de fretador, que o disponibiliza, e prova de titularidade/vínculo, embarcação/tripulação, seguros, registros e controles marítimo/aduaneiro. A autorização habilita a obtenção do CAA quando exigido; observe confirmação, comunicação e prazos reais, sem declarar serviço realizado por simples pedido. Proposta de consulta pública não altera norma enquanto não convertida em ato vigente.

6. ENTREGA. Redija um requerimento coerente com a via e fase escolhidas, com qualificação, objeto delimitado, fundamentos atuais, projeto ou dados da embarcação, justificativa e anexos efetivamente existentes. Entregue matriz de documento/fundamento/pendência, etapas por autoridade e calendário. Em exigência, indeferimento ou sanção, identifique o rito específico e eventual recurso, sem garantir deferimento, prioridade ou operação pelo protocolo. Não afirme anúncio publicado, SAMA consultado, contrato assinado, TLO/CAA expedido ou licença obtida sem evidência correspondente.
```

## Dicas

1. Lei 12.815/2013 e Resolução ANTAQ 71/2022 distinguem outorga da instalação, contrato de adesão com o poder concedente e TLO para iniciar operação. Pré-qualificação de operador dentro do porto organizado é outra via.
2. TUP não é arrendamento e passageiros podem exigir outra categoria de instalação. Anúncio/chamada públicos e viabilidade locacional precedem seleção apenas quando necessária; não se presume dispensa ou licitação universal.
3. Art. 4º, X, da Resolução 71 admite termo de referência ambiental, licença cabível ou dispensa na instrução; LP não é requisito único universal anterior a todo protocolo. Operação exige licença pertinente e TLO, com documentos específicos.
4. Domínio/posse ou instrumento de uso da área devem ser comprovados; em área da União há procedimento próprio/SPU e hipóteses condicionais. Nem toda matrícula privada exige outorga da SPU, nem a outorga portuária substitui direitos sobre a área.
5. Afretamento marítimo segue Lei 9.432, Resolução 129/2025 e, quando incidente, BR do Mar/Lei 14.301 e Decreto 12.555/2025. Autorização, dispensa, registro no SAMA e CAA são distintos; circularização não é pesquisa universal publicada no DOU.
6. Afretador recebe o uso da embarcação; fretador a disponibiliza, conforme modalidade. Não existe preferência genérica da Transpetro. Bareboat, bandeira, navegação, data e regras especiais determinam a rota, sem dispensa de segurança/aduana.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
