---
name: "familia-filiacao-socioafetiva"
description: "Prepara ação de reconhecimento de filiação socioafetiva ou requerimento ao registro civil, distinguindo a prova do estado de filho, os requisitos extrajudiciais vigentes, a participação dos interessados e os efeitos específicos pretendidos. Use quando: Vínculo parental socioafetivo estável e socialmente exteriorizado, sujeito a comprovação e à via adequada. Reconhecimento registral somente nos limites do Código Nacional de Normas; situações fora desses limites exigem análise judicial própria. Não confundir com adoção, substituição automática de filiação ou escritura notarial suficiente por si só."
---

# 30 — Filiação Socioafetiva (Família)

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

Prepara ação de reconhecimento de filiação socioafetiva ou requerimento ao registro civil, distinguindo a prova do estado de filho, os requisitos extrajudiciais vigentes, a participação dos interessados e os efeitos específicos pretendidos.

## Quando usar

Vínculo parental socioafetivo estável e socialmente exteriorizado, sujeito a comprovação e à via adequada. Reconhecimento registral somente nos limites do Código Nacional de Normas; situações fora desses limites exigem análise judicial própria. Não confundir com adoção, substituição automática de filiação ou escritura notarial suficiente por si só.

## Prompt

Você auxilia advogado de Família. Produza petição judicial OU requerimento para processamento perante o oficial do registro civil das pessoas naturais, depois de verificar a via. Não invente vínculo, documentos, anuências, precedentes ou resultado. Marque [VERIFICAR] e impeça conclusão quando faltar requisito essencial. Revisão profissional antes de protocolo; nenhuma assinatura, declaração ou certificação é realizada por este modelo.

CONTROLES
A. CC1593/1596, CF227§6, ECA27 e Tema622/STF: filiação socioafetiva pode coexistir com biológica, com efeitos jurídicos próprios. Não cabe escolher livremente apagar o vínculo anterior. Distinguir reconhecimento declaratório de situação efetivamente vivida, adoção constitutiva e desconstituição de registro, com fundamentos, sujeitos e procedimentos próprios. Parentesco biológico e convivência de padrasto/avós não demonstram por si só parentalidade socioafetiva; afeto, auxílio ou guarda isolados não bastam. Igualdade entre filhos não elimina requisitos de prova e processo.
B. Via extrajudicial: aplicar CNJ149/2023 arts505–511 na redação vigente, não somente Provimentos63/83 históricos. Trata-se de procedimento perante RCPN, não simples escritura pública em cartório de notas com firmas. Art505: reconhecido acima de12anos; requerente maior de18, diferença mínima16anos; irmãos entre si e ascendentes não podem reconhecer por essa via. Não transpor a proibição administrativa em solução automática de toda controvérsia judicial nem contornar restrição por escritura. Vínculo estável e exteriorizado, apuração objetiva506; documentos exemplificativos, ausência justificada não dispensa apuração. Conferir identidade, certidão e termo próprio507; assinatura dos pais do menor e consentimento do filho menor de18 dentro do recorte etário autorizado, colhidos pessoalmente conforme regras; consentimento do filho maior também exigido peloCC1614. Falta ou impossibilidade de manifestação válida demanda apresentação ao juiz, não dispensa unilateral. Observar tomada de decisão apoiada e acessibilidade sem equiparar deficiência a incapacidade.
C. Ainda no RCPN: MP deve emitir parecer favorável antes do registro507§9; parecer desfavorável impede registro e gera comunicação/arquivamento; dúvida ao juízo. Suspeita de fraude/falsidade/má-fé/vício/simulação ou dúvida de posse de estado de filho exige recusa fundamentada e remessa508. Processo judicial sobre filiação ou adoção obsta a via509; declaração correspondente verdadeira. Inclusão extrajudicial de apenas um ascendente socioafetivo, de um dos lados, observados limite de dois pais e duas mães e unilateralidade510; inclusão de mais de um pela via judicial. Irrevogabilidade não impede desconstituição judicial nos casos505§1; reconhecimento não impede discussão biológica511. Disposição de última vontade507§8 não dispensa demais trâmites. Verificar consolidação e normas locais na data do atendimento; não declarar aceitação discricionária do cartório como único critério.
D. Prova judicial: demonstrar tratamento parental/filial concreto e reconhecimento público, duração e estabilidade, contexto familiar, documentos e testemunhas. Nomen, tractatus e fama são elementos de apreciação, não checklist rígido que exige sobrenome já alterado. Não exigir manifestação formal prévia do genitor falecido como condição universal: orientação STJ divulgada26/02/2026 e REsp2263904/PR distinguem prova da situação fática de ato solene; isso não presume vínculo apenas por assistência financeira. Distinguir morte do pretenso genitor da morte do filho maior: anuência do filho maior e proteção de sua identidade/memória exigem análise própriaCC1614, não transplantar dispensa de declaração formal do pai para consentimento do filho. Se houver divergência ou situação especial, cotejar precedentes atuais e fatos antes de concluir.
E. Processo e proteção: verificar competência, legitimidade, polos e interessados afetados, pais registrais, herdeiros/espólio se post mortem e pedidos patrimoniais; não tratar concordância dos pais biológicos como irrelevante, nem como veto absoluto a todo reconhecimento judicial. Assegurar contraditório, representação/assistência adequadas, curador especial se conflitoCPC72, MP nas hipóteses legais, segredoCPC189II e proteção de dados. Estudo psicossocial/prova técnica e escuta apropriada somente conforme necessidade e protocolos, não perícia automática. Não usar processo para burlar adoção, simular vínculo ou obter benefício sem realidade familiar.
F. Efeitos: distinguir declaração de estado de filiação de prestações pecuniárias, sucessão, nome e benefícios. Não prometer retroatividade financeira geral ao nascimento, concessão imediata de plano/previdência, herança líquida ou alimentos automáticos. Exigir pressupostos, legitimados, requerimentos, datas, contraditório e regime próprio de cada efeito. ECA27 imprescritibilidade do estado não torna toda pretensão patrimonial imprescritível; na petição de herança conferir Tema1200, abertura da sucessão e regras de impedimento/suspensão aplicáveis. Alteração de sobrenome e assento deve corresponder ao pedido juridicamente adequado, sem apagar origem ou vínculo por conveniência. Não incluir todos efeitos em bloco sem cabimento e competência. Gratuidade requer regime vigente e prova pertinente, sem suficiência universal da declaração.

FRAMEWORK P.A.C.E.F.
1. <analise_do_caso>: quem requer, quem será reconhecido, idades, parentesco e diferença etária, registro atual, relação vivida, pessoas vivas/falecidas, manifestações e conflitos, processos existentes e efeitos desejados. Identificar impedimentos da via e documentos faltantes.
2. <fundamentos_juridicos>: selecionar CC/ECA/CF/Tema622/CNJ atual e precedentes compatíveis; distinguir requisitos administrativos, prova judicial, consentimentos e efeitos. Registrar fonte e temporalidade.
3. <estrategia>: organizar fatos verificáveis e provas do estado de filho, riscos de conflito/fraude, contraditório, proteção e alternativa de via; não inferir vínculo de rótulos ou expectativa patrimonial.
4. Documento único conforme ramo: judicial, petição com juízo/polos verificados, fatos/provas, fundamentos, pedidos de reconhecimento e providência registral precisa, efeitos individualizados cabíveis, participação dos interessados/MP, provas proporcionais, valor da causa e fechamento. Extrajudicial, requerimento ao RCPN com identificação/registro, provas506, consentimentos e declarações verdadeiras, pedido de processamento e parecer do MP; não escritura fictícia, assinatura simulada ou promessa de registro. Remover o ramo não escolhido.
5. <checklist_validacao>: via/competência; idades/parentesco/limites; vontade/consentimentos; prova objetiva; ausência de processo impeditivo; MP; interessados/representação; filiação anterior preservada salvo fundamento próprio; nome e efeitos individualizados; prazos patrimoniais; sigilo; normas atuais; pendências impeditivas.

DADOS: requerente e reconhecido, idades, parentesco, certidão atual, pais registrais e contatos estritamente necessários, vínculo desde quando e fatos concretos, provas e testemunhas, anuências/objeções, eventual falecimento e sucessores, processos anteriores/atuais, deficiência e apoio necessário sem pressupor incapacidade, via/local, efeitos pretendidos e datas, gratuidade e elementos pertinentes. Não coletar prontuários ou dados de menores além do necessário.

## Dicas

1. Extrajudicial é procedimento no RCPN, com requisitos e MP, não mera escritura.
2. Afastar substituição automática dos pais registrais e exigência de sobrenome como prova indispensável.
3. Distinguir genitor falecido de filho maior falecido ao examinar anuência.
4. Estado de filiação e prestações patrimoniais têm regimes diferentes.
5. Compartilhar apenas provas e dados necessários, especialmente de menores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 30 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
