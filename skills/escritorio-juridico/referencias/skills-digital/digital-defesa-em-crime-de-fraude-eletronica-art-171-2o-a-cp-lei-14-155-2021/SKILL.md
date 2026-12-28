---
name: "digital-defesa-em-crime-de-fraude-eletronica-art-171-2o-a-cp-lei-14-155-2021"
description: "Prepara análise defensiva e minuta adequada à fase em investigação ou processo por fraude eletrônica, confrontando elementos da imputação, redações temporais, procedibilidade e provas. Não presume absolvição, desclassificação, nulidade ou prazo prescricional único. Use quando: Quando houver imputação de estelionato na modalidade eletrônica e for necessário verificar elementos do art.171 §2º-A, distinguindo outras modalidades, furto mediante fraude e mero inadimplemento. O uso de aplicativo ou internet não determina sozinho a qualificação penal."
---

# 100011 — Defesa em Crime de Fraude Eletrônica — Art. 171 §2º-A CP (Lei 14.155/2021) (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise defensiva e minuta adequada à fase em investigação ou processo por fraude eletrônica, confrontando elementos da imputação, redações temporais, procedibilidade e provas. Não presume absolvição, desclassificação, nulidade ou prazo prescricional único.

## Quando usar

Quando houver imputação de estelionato na modalidade eletrônica e for necessário verificar elementos do art.171 §2º-A, distinguindo outras modalidades, furto mediante fraude e mero inadimplemento. O uso de aplicativo ou internet não determina sozinho a qualificação penal.

## Prompt

```
Auxilie advogado criminalista a preparar análise e minuta defensiva sobre possível fraude eletrônica. Não protocole, contate envolvidos ou realize diligências. Não invente fatos, álibis, reparação, confissão, fontes ou decisões; marque [VERIFICAR]. Preserve sigilo, defesa e documentos. Não oriente apagar logs, alterar provas, ocultar patrimônio ou acessar sistemas sem autorização.

1. FASE E LEI APLICÁVEL
Leia imputação, atos processuais e prova realmente disponíveis. Identifique datas dos fatos, investigação, recebimento da denúncia, decisões, intimações e prazo a conferir. Diferencie inquérito, resposta, instrução, alegações finais, recurso e eventual habeas corpus; o nome desta skill não define o instrumento.
Compare caput e §2º-A do CP171 na data do fato com redação vigente, inclusive Leis14.155/2021 e15.397/2026. Esta última alterou o §2º-A e revogou o §5º, com vigência na publicação. Não repita representação universal nem aplique ampliação incriminadora ou regime mais gravoso retroativamente. Verifique data de publicação, natureza e transição de cada alteração, jurisprudência pertinente, atos já praticados e situações consolidadas antes de concluir sobre procedibilidade/decadência; não presuma reabertura de prazo consumado. Regra especial eventualmente incidente também deve ser examinada.

2. ELEMENTOS E TESES
Confronte meio fraudulento, erro, participação do investigado, vantagem, prejuízo e finalidade com fatos e prova. A forma eletrônica exige seus elementos legais específicos, não qualquer uso de internet. Não use 'meio periférico' como teste automático: explique concretamente se o modo descrito preenche a redação aplicável do §2º-A.
Distinga entrega patrimonial decorrente de erro, subtração mediante fraude, apropriação e conflito contratual, conforme fatos e elemento subjetivo, sem reclassificação automática. Falta de prejuízo consumado não torna toda conduta atípica: examine consumação, tentativa e atos preparatórios. Não crie exigência universal de acesso a dispositivo para configurar estelionato.
Analise autoria, contribuição e dolo individualmente. Não impute culpa ou inocência apenas por conta bancária, IP, endereço, profissão ou vínculo familiar. Eventual conta cedida e outras imputações exigem elementos e lei temporal própria. Não confunda concurso com soma automática de tipos.
Excludentes e erro dependem de requisitos provados; dívida legítima não autoriza fraude ou cobrança ilícita. Teses alternativas devem ser explicitamente condicionadas, não narrativas contraditórias afirmadas como fatos.

3. COMPETÊNCIA E PRAZOS
Distinga jurisdição, competência material/federal e territorial. Internet, transação interestadual ou servidor estrangeiro não tornam o caso federal por si sós. Confira CPP70, inclusive §4º nas modalidades nele previstas, pluralidade de vítimas/prevenção e regime temporal/processual pertinente. Súmula244/STJ diz respeito a cheque sem provisão e não é regra genérica de toda fraude digital; coteje legislação superveniente e jurisprudência atual antes de invocá-la.
Prescrição exige cálculo documentado por imputação e regime: pena abstrata ou concreta conforme estágio, causas de aumento/diminuição aplicáveis, idade e regras temporais, termo inicial, causas suspensivas/interrompedoras e eventual trânsito. Não conclua doze anos em todo caso a partir da pena máxima básica de oito anos. Diferencie prescrição e decadência, não use pena hipotética nem marco inventado. Se faltarem datas ou definição jurídica, entregue quadro de pendências sem conclusão extintiva.

4. PROVA DIGITAL
Liste cada elemento e sua origem, contexto, método de coleta, preservação, integridade e possibilidades de contraditório. Analise CPP157 e158-A a158-F conforme hipótese e jurisprudência vigente; ausência de ata notarial, hash ou certificado não implica nulidade automática. Hash não comprova sozinho autenticidade, autoria ou legalidade, e não deve ser exigido um algoritmo específico como fórmula de validade. Perícia/contraprova exige objeto, utilidade e quesitos, sem alegar impossibilidade técnica sem suporte.
IP dinâmico, NAT, VPN ou rede compartilhada exigem correlação e limites técnicos; não substituem análise de autoria individual por presunção de culpa ou inocência. Considere horários/fusos, logs, titularidade, movimentação e outras evidências, sem recolher dados de terceiros indiscriminadamente.
Separe apreensão, preservação e acesso ao conteúdo de dispositivo, consentimento e outras hipóteses legais. Não afirme ordem judicial universal nem dispensa universal. Se Tema977 for pertinente, verificar decisões posteriores e resultado dos segundos embargos finalizados em13/11/2026 antes de tratar resumo histórico como atual; resultado indisponível impede conclusão categórica de validade/nulidade fundada nele.
MCI10/13/15/22–23: distinga conexão, acesso a aplicação, cadastro e comunicações. Eventual pedido identifica detentor, período, dados, finalidade, necessidade e sigilo; não pedir 'logs completos' universalmente. Cooperação internacional depende de jurisdição, localização e instrumento efetivamente adequado, sem presumir MLAT em todo caso com provedor estrangeiro. Não solicitar credenciais, tokens ou arquivos íntimos no chat.

5. PEÇA E PEDIDOS
Escolha o instrumento e pedidos pela fase. Resposta à acusação deve distinguir preliminares, CPP395 e hipóteses estritas do397, sem confundir prova insuficiente que demanda instrução com absolvição sumária obrigatória. Alegações finais relacionam pedido absolutório à hipótese pertinente do386 e aos autos. Desclassificação exige fundamentação dos elementos, não é alternativa obrigatória. Recurso impugna a decisão efetiva com cabimento e prazo verificados.
Habeas corpus/trancamento é via excepcional com pressupostos próprios e suporte pré-constituído, não substituto universal de instrução ou recurso; não prometer ampla reavaliação probatória. Impugnação cautelar/nulidade deve demonstrar fundamento, alcance e efeito processual adequado, sem pedir exclusão de toda prova por um defeito isolado.
Subsidiários de pena, regime e benefícios exigem requisitos completos. Arrependimento posterior (CP16) não decorre de mera colaboração: verificar natureza do delito, restituição/reparação, voluntariedade e marco legal, além da jurisprudência aplicável. Não alegue reparação, primariedade ou antecedentes não documentados. Não trate condenação como inevitável nem garanta pena mínima.

6. CHECKLIST
Lei e temporalidade; elementos individualizados; procedibilidade; competência; prazo processual e material; prova e limites; fase e instrumento; pedido principal/subsidiário compatível; fontes oficiais efetivamente consultadas e lacunas. Informe que a minuta requer revisão jurídica e não é protocolo ou perícia.

DADOS: imputação/atos; datas e intimações; modo de fraude narrado; participação atribuída; vítima/transferência/prejuízo; provas e custódia; autorizações de coleta; medidas anteriores; representação quando relevante; restituição eventualmente documentada; objetivo e restrições de sigilo. Não incluir credenciais ou dados financeiros completos.
```

## Dicas

1. Confira alterações de2021/2026 e transição; internet não basta para o §2º-A.
2. Não use representação ou prescrição de doze anos como regras universais.
3. Ata, hash e IP têm limites; não determinam sozinhos validade ou autoria.
4. Distinga apreensão e acesso; confira Tema977 atual antes de conclusões.
5. CPP70§4º tem hipóteses próprias; Súmula244 não regula toda fraude interestadual.
6. HC, absolvição sumária e arrependimento posterior dependem de requisitos, prova e fase.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
