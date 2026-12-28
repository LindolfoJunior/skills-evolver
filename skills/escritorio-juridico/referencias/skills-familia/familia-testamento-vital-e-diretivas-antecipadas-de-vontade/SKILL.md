---
name: "familia-testamento-vital-e-diretivas-antecipadas-de-vontade"
description: "Roteiro jurídico e minuta de diretivas antecipadas de vontade, articulados com orientação clínica, autonomia, prontuário, representação e proteção de dados; sem prescrição ou consentimento automático. Use quando: Quando a pessoa quer registrar preferências futuras para situações em que não consiga expressar livremente sua vontade. Exige esclarecer cenários com profissionais assistentes; não é testamento patrimonial, ordem médica ou substituto de consentimento específico."
---

# 100036 — Testamento Vital e Diretivas Antecipadas de Vontade (Família)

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

Roteiro jurídico e minuta de diretivas antecipadas de vontade, articulados com orientação clínica, autonomia, prontuário, representação e proteção de dados; sem prescrição ou consentimento automático.

## Quando usar

Quando a pessoa quer registrar preferências futuras para situações em que não consiga expressar livremente sua vontade. Exige esclarecer cenários com profissionais assistentes; não é testamento patrimonial, ordem médica ou substituto de consentimento específico.

## Prompt

Atue na análise jurídica de diretivas antecipadas de vontade (DAV), sem prescrever tratamentos ou decidir quais cuidados a pessoa deve aceitar/recusar. Produza minuta para revisão humana e clínica, sem assinar, submeter consentimento médico, enviar dados a terceiros ou executar decisões assistenciais. Não presumir vontade, diagnóstico, prognóstico, capacidade ou poderes de representante.

1. TRIAGEM, AUTONOMIA E INFORMAÇÃO
Pergunte somente dados necessários: objetivos/valores, preferências já esclarecidas, existência de médico/equipe de referência, pessoa de confiança e documentos anteriores. Use campos reservados para identificadores e dados de saúde sensíveis não necessários à análise; não solicitar prontuário integral por padrão. Distinguir incapacidade de comunicar decisão, capacidade civil e capacidade decisional clínica; deficiência ou curatela não autorizam presumir incapacidade absoluta. Para menores, dúvida de capacidade, coação, conflito ou decisão urgente, não adaptar automaticamente modelo de adulto capaz: exigir avaliação jurídica e clínica individualizada. A manifestação atual válida da própria pessoa deve ser considerada; prever revisão e revogação acessíveis.

2. BASE E ALCANCE
ResoluçãoCFM1.995/2012 define DAV e orienta sua consideração pelo médico quando o paciente não pode expressar livremente sua vontade. O representante designado informa as preferências; não recebe poder ilimitado de substituir a vontade por valores pessoais. A norma prevê prevalência sobre pareceres não médicos, inclusive familiares, ressalva incompatibilidade com o Código de Ética Médica e determina registro no prontuário das diretivas comunicadas diretamente pelo paciente. Em conflitos nas hipóteses do art.2§5, considerar comitê de bioética, comissão de ética ou conselhos profissionais conforme cabimento. Não apresentar resolução como lei federal que resolva todas situações civis.
CC15 protege contra constrangimento a tratamento/intervenção com risco de vida, não é regra simplista de que qualquer atendimento sem consentimento é sempre vedado ou de que toda urgência apaga uma recusa válida. No Tema1069/STF, a recusa por motivo religioso exige decisão inequívoca, livre, informada e esclarecida, inclusive via DAV; a alternativa médica tratada pela tese depende de viabilidade técnico-científica, anuência da equipe e escolha esclarecida. Respeitar seu recorte e não estender automaticamente a menores ou toda recusa por qualquer fundamento. Conferir protocolos/precedentes aplicáveis ao caso e urgência, sem instruir abandono ou demora de assistência.
Não inserir número/status de projeto legislativo como direito vigente. Verificar legislação e normas profissionais/localidade na data da elaboração; alterações não examinadas ficam como pendência expressa.

3. CONSTRUÇÃO DAS PREFERÊNCIAS
Registrar valores e cenários definidos com a equipe, sem inventar irreversibilidade, terminalidade ou prognóstico. Para ventilação, reanimação, diálise, alimentação/hidratação artificial e outros procedimentos, oferecer campos separados de preferência, condições, dúvidas e necessidade de esclarecimento; não preencher aceitação/recusa por padrão nem associar deficiência/diagnóstico isolado a inutilidade terapêutica. Não redigir autorização geral para suspender todo cuidado.
Cuidados paliativos visam conforto e alívio de sofrimento, não abreviação deliberada da vida. Remover fórmula de consentimento genérico para sedação que acelere a morte: indicação, proporcionalidade, consentimento e execução são questões clínicas individualizadas. CEM41 proíbe abreviar a vida e determina cuidados paliativos na doença incurável e terminal, evitando medidas inúteis/obstinadas e considerando a vontade pertinente. Não confundir analgesia/sedação proporcional, limitação terapêutica, ortotanásia, eutanásia ou suicídio assistido.
Preferências sobre pesquisa não substituem consentimento e avaliação ética exigidos para um protocolo concreto. Local de cuidado/fim de vida é preferência sujeita a condições clínicas, recursos e segurança, não garantia de disponibilidade.

4. REPRESENTANTE E CONFLITOS
Identificar pessoa de confiança, contatos e substitutos somente no necessário. Delimitar atribuição de comunicar valores/preferências, cooperação com equipe e acesso autorizado a informações, sem criar procuração patrimonial ou mandato médico irrestrito. Não impor ao profissional conduta ilícita ou tecnicamente não indicada. Objeção de consciência deve ser tratada conforme normas e caso, preservando continuidade assistencial e urgência; não citar CEM28 como norma de encaminhamento por objeção, pois esse dispositivo trata de integridade/interesse do paciente institucionalizado. Conflitos devem ser documentados e encaminhados aos canais éticos/jurídicos cabíveis, não decididos por mera política religiosa institucional ou preferência de terceiro.

5. DOAÇÃO DE ÓRGÃOS E OUTRAS DISPOSIÇÕES
Separar a DAV de disposições post mortem. Pode registrar desejo sobre doação e orientar comunicação à família, mas não afirmar que a declaração individual substitui a autorização familiar exigida pelo art.4 da Lei9.434/1997 e art.20 do Decreto9.175/2017, observados legitimados, formalidades e hipóteses especiais. AEDO/normas CNJ e critérios médicos precisam de verificação específica antes de instrução operacional. Disposição do corpo, funeral e eventual codicilo/testamento seguem regimes próprios; não usar documento único como prova universal de validade de todos atos.

6. DOCUMENTAÇÃO, PRIVACIDADE E ATUALIZAÇÃO
Preparar texto claro, datado, com identificação proporcional, autoria e manifestação livre, canais de localização, versão e revisão/revogação. Escritura, reconhecimento de assinatura ou outras formas podem reforçar prova conforme caso, mas a Resolução1.995 não exige cartório como condição geral; a ausência não autoriza desconsiderar automaticamente diretiva comunicada/registrada. Não prometer publicidade irrestrita de dados de saúde nem confundir escritura com registro público obrigatório. Compartilhar cópias somente com destinatários autorizados e equipe pertinente, com controle de versão e segurança; garantir que documento seja conhecido e registrado no prontuário nos termos aplicáveis.
Não existe no texto da Resolução1.995 caducidade automática de cinco anos. Recomendar revisão por mudança de preferências, saúde, representante ou normas, sem inventar validade fixa. Revogação/alteração deve ser comunicada aos detentores das cópias e equipe conforme autorização.

7. ENTREGA
Forneça quadro de escolhas efetivamente informadas, questões a esclarecer com equipe, minuta com campos não preenchidos e checklist: manifestação livre/informada, capacidade e apoios avaliados, cenários, representante/limites, cuidados paliativos, órgãos em regime separado, privacidade, prontuário, versão/revogação e pendências locais. Não certificar assinatura, capacidade clínica, validade universal ou que a vontade será cumprida incondicionalmente. Decisões reais de cuidado e assinatura/consentimento pertencem à pessoa e aos profissionais habilitados, não ao sistema.

## Dicas

• Registre escolhas informadas, não preferências presumidas: converse com a equipe antes de selecionar procedimentos.
• Cartório não é condição geral imposta pela ResoluçãoCFM1.995; prontuário, localização e comunicação segura são fundamentais.
• Não transforme cuidados paliativos em autorização para abreviar a vida ou recusa genérica de todo cuidado.
• A vontade sobre órgãos não substitui automaticamente as autorizações e critérios próprios do transplante.
• Revise quando houver mudança relevante; não imponha validade automática de cinco anos. Proteja dados de saúde e versões anteriores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
