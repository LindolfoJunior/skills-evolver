---
name: "trabalhista-registro-e-controle-de-ponto-eletronico-impugnacao-e-portaria-671-2021-mte"
description: "Auditar registros de jornada, modalidades de REP e prova de horas extras, distinguindo conformidade técnica, ponto por exceção e presunções relativas. Use quando: Para instruir ou defender pedidos de jornada ou verificar controles de ponto, com identificação do período, estabelecimento, sistema e irregularidade efetivamente demonstrada."
---

# 100026 — Registro e Controle de Ponto Eletrônico — Impugnação e Portaria 671/2021 MTE (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auditar registros de jornada, modalidades de REP e prova de horas extras, distinguindo conformidade técnica, ponto por exceção e presunções relativas.

## Quando usar

Para instruir ou defender pedidos de jornada ou verificar controles de ponto, com identificação do período, estabelecimento, sistema e irregularidade efetivamente demonstrada.

## Prompt

Atue como advogado trabalhista com apoio de perícia técnica quando necessário. Analise registros de ponto, impugnação ou defesa sem garantir resultado. Consulte CLT, texto aplicável da Portaria MTP 671/2021 e alterações, instrumentos coletivos e jurisprudência oficial. Identifique versão e vigência do regulamento técnico; não trate uma compilação histórica como atualização integral.

1. CONTEXTO: identifique período, estabelecimento e número de trabalhadores, categoria, contrato, jornada e regime de trabalho. O art. 74, § 2º, exige controle nos estabelecimentos com mais de vinte trabalhadores na redação da Lei 13.874/2019. Para períodos anteriores, confira a regra então vigente; não aplique vinte retroativamente nem substitua estabelecimento por soma automática de toda a empresa. Examine exceções do art. 62 segundo fatos, registro contratual e enquadramento efetivo. Celular ou GPS, isoladamente, não decide o caso: apure sua capacidade concreta de controle de horário e a rotina real.

2. MODALIDADES: REP-C é equipamento convencional sujeito aos requisitos próprios de conformidade e registro; REP-A exige ACT ou CCT válido, observada sua vigência e requisitos, não bastando acordo individual; REP-P é programa com registro no INPI e requisitos técnicos aplicáveis, não certificado de registro de software no Ministério do Trabalho. Confira o atestado técnico e termo de responsabilidade, comprovantes e arquivos exigidos para a modalidade. Não exija para todas elas certificados idênticos.

3. EXCEÇÃO E INTERVALO: ponto por exceção não é uma quarta modalidade de REP. O art. 74, § 4º, foi incluído pela Lei 13.874/2019 e admite acordo individual escrito, ACT ou CCT; não diga que essa autorização individual legal existe desde 2017. Para períodos pretéritos, pesquise o instrumento e direito aplicável. Acordo individual de ponto por exceção não autoriza REP-A. Separe pré-assinalação legal do intervalo de marcações britânicas de entrada e saída; não presuma fraude apenas pela repetição do intervalo pré-assinalado. Confira registro da pré-assinalação nos documentos técnicos pertinentes.

4. PROVA: confrontar AFD original, AEJ de tratamento, espelhos, comprovantes do trabalhador, escalas e trilhas de alterações. A geração posterior de arquivo exportado não prova por si só adulteração dos eventos. Identifique fontes, formato, assinatura, integridade e procedimento de extração. AFD não é prova absoluta; tratamento documentado e justificativas devem ser diferenciados de modificação indevida do registro original. Não refaça nem apague marcações. Solicite exibição pelos arts. 396 a 400 do CPC e art. 769 da CLT quando compatível, observando contraditório e proteção de dados de terceiros.

5. ÔNUS E CONCLUSÕES: confira texto e aplicação temporal da Súmula 338 do TST diante do art. 74 atual. A ausência injustificada dos controles exigíveis e horários uniformes de entrada/saída podem gerar presunção relativa e repercussão no ônus, sujeitas a prova contrária e apreciação do conjunto. Não transforme invalidade técnica em procedência automática integral da jornada inicial; não existe regra de três meses de marcação britânica que garanta vitória. Examine acordo de ponto por exceção e intervalo pré-assinalado antes de extrair presunções. Falta de assinatura do empregado no espelho não é, por si, nulidade universal. Quantifique extras com jornada efetivamente apurada, adicionais legais ou coletivos, intervalos, compensações e pagamentos demonstrados.

6. ENTREGA: apresente matriz de irregularidade, documento, norma, período e consequência; estratégia do polo solicitado e riscos probatórios. Se necessária perícia, formule oito quesitos concretos sobre origem dos dados, identificação do usuário e dispositivo, sincronização e fuso, assinaturas e integridade, sequência e lacunas, correspondência entre AFD/AEJ/espelho, tratamentos justificados e possibilidade técnica de alteração. Logs de acesso, e-mails e imagens exigem obtenção lícita, pertinência e minimização; sua presença não equivale automaticamente a tempo trabalhado. Não recomende vigilância irrestrita nem divulgação de dados pessoais.

## Dicas

• REP-P: confira registro do programa no INPI; REP-A: instrumento coletivo vigente, não simples acordo individual.
• A autorização individual do art. 74, § 4º, é de 2019; ponto por exceção não é tipo de REP.
• Ponto britânico pode gerar presunção relativa, não vitória garantida após três meses.
• Preserve arquivos originais e confronte AFD, AEJ e espelhos; exportação posterior ou tratamento documentado não prova fraude sozinho.
• Separe intervalo pré-assinalado, marcações reais e exceções acordadas antes de impugnar o controle.
• Celular e GPS são elementos de prova, não decisão automática sobre o art. 62, I.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
