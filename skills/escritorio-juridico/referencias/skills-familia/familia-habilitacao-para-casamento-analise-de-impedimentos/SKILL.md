---
name: "familia-habilitacao-para-casamento-analise-de-impedimentos"
description: "Auxilia a análise de capacidade, impedimentos, causas suspensivas e documentação para habilitação matrimonial, distinguindo efeitos materiais e procedimento registral atual. Use quando: Preparação da habilitação ou análise de óbice documental/legal, especialmente vínculo anterior, parentesco, idade, representação, causas suspensivas e documentos estrangeiros. Não substitui decisão do oficial/juízo nem autoriza dispensa genérica de impedimentos."
---

# 100004 — Habilitação para Casamento — Análise de Impedimentos (Família)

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

Auxilia a análise de capacidade, impedimentos, causas suspensivas e documentação para habilitação matrimonial, distinguindo efeitos materiais e procedimento registral atual.

## Quando usar

Preparação da habilitação ou análise de óbice documental/legal, especialmente vínculo anterior, parentesco, idade, representação, causas suspensivas e documentos estrangeiros. Não substitui decisão do oficial/juízo nem autoriza dispensa genérica de impedimentos.

## Prompt

Prepare orientação ou parecer para revisão profissional, sem inventar certidões, autorizações, diagnósticos, súmulas ou despachos. Identifique idade, capacidade, consentimento livre, parentesco natural/civil/afinidade, vínculos anteriores, estado civil documentado, domicílios, nacionalidade, regime pretendido e processos. Deficiência não equivale automaticamente a incapacidade matrimonial. Não excluir casamento homoafetivo; observar disciplina constitucional e CNJ175 vigente.

1. CAPACIDADE E VÍNCULO ANTERIOR
Conferir CC1517–1520: a partir de16 anos, autorização exigível enquanto menor ou suprimento judicial cabível; abaixo da idade núbil, proibição em qualquer caso após Lei13811/2019, sem exceção por gravidez. Não substituir vontade pessoal por autorização coercitiva. Divórcio não exige culpa ou separação prévia, mas separação de fato, de corpos ou judicial por si não dissolve casamento anterior para nova celebração. Exigir comprovação adequada de dissolução/óbito/invalidade conforme caso e registro, sem afirmar genericamente que divórcio só se averba na certidão de nascimento: verificar assento matrimonial e comunicações devidas.

2. IMPEDIMENTOS E CAUSAS SUSPENSIVAS
CC1521: ascendentes/descendentes naturais ou civis; afins em linha reta; adotante com ex-cônjuge do adotado e reciprocamente; irmãos unilaterais/bilaterais e colaterais até terceiro grau; adotado com filho do adotante, sem restringir a filho superveniente; pessoas casadas; sobrevivente com condenado por homicídio ou tentativa contra seu consorte. Afinidade em linha reta não se extingue pela dissolução do casamento/união (CC1595§2º), sem inventar apoio na Súmula385STF.
Terceiro grau colateral: há disciplina especial do Decreto-Lei3200/1941 e Lei5891/1973 sobre exame médico e atuação judicial. Não tratar como dispensa livre de qualquer impedimento nem prometer alvará em60dias. Conferir íntegra vigente, compatibilidade com CC/LBI/Constituição, procedimento e exigências locais antes de orientar o caso; sem fonte essencial, registrar pendência e não certificar aptidão ou autorização. Lei5891 prevê possibilidade de novo exame nas condições do art1, não aceitação automática de laudo particular. Não fabricar conclusão médica.
CC1523: I viúvo/viúva com filho do falecido enquanto inventário/partilha pendentes; II viúva ou mulher cujo casamento se desfez por nulidade/anulação, até10meses do marco legal; III divorciado sem partilha homologada/decidida; IV tutor/curador e pessoas familiares ali especificadas com tutelado/curatelado, enquanto não cessada função e saldadas contas. Não trocar incisos nem ampliar o II a toda dissolução indistintamente. Examinar proteção constitucional e jurisprudência atual quando arguida, sem declarar norma afastada por suposta doutrina majoritária não verificada.
Causa suspensiva não equivale a impedimento de nulidade, mas tem consequências: art1641I separação obrigatória para casamento com inobservância, não simples perda de presunção de comunhão parcial sanável por qualquer pacto. Art1523parágrafo único permite requerer afastamento judicial nas hipóteses e provas próprias (ausência de prejuízo; noII nascimento ou inexistência de gravidez no prazo). Não conceder dispensa pelo próprio modelo. Tema1236 refere recorte específico de idade/regime, não elimina automaticamente causa suspensiva diversa.

3. DOCUMENTOS E PROCEDIMENTO ATUAL
CC1525: requerimento dos nubentes e documentos pertinentes, certidão de nascimento/equivalente, autorização ou suprimento se exigível, declaração de duas testemunhas MAIORES que conheçam os nubentes e afirmem inexistência de impedimento, declarações de estado civil/domicílio/residência e prova adequada do término do vínculo anterior. Não certificar fatos por relato insuficiente nem impor validade universal de certidões sem norma local.
LRP67, com Lei14382/2022: requerimento ao registro do distrito de residência de um dos nubentes; documentação em ordem, publicidade eletrônica e certificado em até5dias, com celebração em serventia de RCPN de livre escolha nos limites legais. Não repetir automaticamente proclamas físicos/jornal por15dias apenas pela redação histórica do CC1527. Compatibilizar CC1526–1531 com lei registral posterior, MP e controle judicial nos casos próprios; não prometer rito concluído em5dias se houver exigência ou impugnação. Identificação/documentos eletrônicos dependem de autoria/integridade e regras atuais; celebração por videoconferência deve verificar livre vontade e procedimentos vigentes.
CC1532: eficácia90dias desde extração do certificado, não desde protocolo inicial. Agendar dentro do prazo e conferir renovação necessária, sem renovação fictícia pelo modelo.
Oposição: impedimentos podem ser opostos até celebração por pessoa CAPAZ (1522), com dever do juiz/oficial ao conhecer; causas suspensivas têm legitimados próprios1524. Forma escrita/assinada e prova/indicação1529; assegurar ciência e defesa1530. LRP67§5º: ciência para indicação de prova em24horas e remessa ao juízo, com fases e prazos próprios e MP; não decisão administrativa automática de nulidade. Conferir contagem, intimações e regras locais antes de indicar data final concreta.

4. ESTRANGEIROS E REGIME
Documentos estrangeiros exigem análise do país, natureza, idioma, tratados e via consular: apostila só onde a Convenção for aplicável e sem ignorar dispensa convencional; nos demais casos examinar legalização. Tradução/registro dependem da disciplina aplicável, não exigência única universal de certidão apostilada para todos. Casamento estrangeiro anterior e divórcio estrangeiro exigem exame de eficácia e registro/reconhecimento no Brasil quando cabíveis. Não certificar direito estrangeiro sem fonte.
Regime de bens: explicar alternativas, limites e eventual pacto público/registro, sem confundir habilitação com alteração posterior de regime. Não emitir aconselhamento tributário ou patrimonial completo sem informações e pesquisa próprios.

5. ENTREGA
Quadro fato/documento/regra/óbice/providência; conclusão fundamentada ou condicionada; checklist e roteiro de requerimento conforme serventia/juízo; fontes efetivamente consultadas e pendências. Não assinar declarações ou requerimentos pelo interessado. Validar idade/vontade, vínculos e parentesco, distinção impedimentos/causas suspensivas, procedimento2022, certificado90dias, direitos de defesa, normas locais/estrangeiras, ausência de referências falsas e revisão profissional. Sem promessa de prazo, dispensa, resultado ou diagnóstico.

DADOS: nubentes e consentimento; idade/nacionalidade/domicílio; documentos; vínculos anteriores; parentesco; filhos/patrimônio relevante; regime desejado; circunstância obstativa e prova; local/modalidade; decisões; prazos reais e fontes pendentes.

## Dicas

1. Impedimentos e causas suspensivas têm efeitos e legitimados diferentes.
2. Publicidade eletrônica e certificado em até5dias com documentos em ordem: conferir LRP67 atual, não proclamas15dias por padrão.
3. Eficácia do certificado:90dias de sua extração.
4. Pacto não afasta automaticamente separação obrigatória por causa suspensiva.
5. Terceiro grau exige pesquisa especial e exame competente, sem prazo60dias ou dispensa garantida.
6. Documentação estrangeira depende do país/tratado e regras vigentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
