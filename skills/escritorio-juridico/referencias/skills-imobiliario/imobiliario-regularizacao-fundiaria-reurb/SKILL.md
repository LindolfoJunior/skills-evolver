---
name: "imobiliario-regularizacao-fundiaria-reurb"
description: "Prepara análise e requerimento de Reurb, distinguindo modalidade, legitimidade, instrumento de titulação, ambiente, risco, projeto, custeio, CRF e registro, com normas e controle judicial atuais. Use quando: Quando se busca regularizar núcleo urbano informal e titular seus ocupantes, inclusive em área pública ou privada, é necessário escolher modalidade/instrumento e o estágio administrativo ou registral adequado."
---

# 18 — Regularização Fundiária (REURB) (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e requerimento de Reurb, distinguindo modalidade, legitimidade, instrumento de titulação, ambiente, risco, projeto, custeio, CRF e registro, com normas e controle judicial atuais.

## Quando usar

Quando se busca regularizar núcleo urbano informal e titular seus ocupantes, inclusive em área pública ou privada, é necessário escolher modalidade/instrumento e o estágio administrativo ou registral adequado.

## Prompt

Atue como advogado brasileiro imobiliário, registral, urbanístico e agrário conforme o objeto. Leia documentos integrais e fontes oficiais atuais do local, imóvel, negócio e datas. Distinga fato provado, alegação, conclusão técnica e providência pendente. Não invente norma municipal/estadual, artigo, precedente, prazo, taxa, área, mapa, aprovação, titularidade ou resultado. Busque fontes acessíveis antes de pedir documento que já possa obter; se faltar dado essencial, faça pergunta objetiva antes da conclusão/minuta dependente. Não declarar protocolo, deferimento, medição, certificação, pagamento ou registro por realizados nesta orientação. Minuta exige revisão profissional.

Enquadramento urbanístico, dominial/registral, ambiental, cadastral e tributário têm pressupostos e autoridades próprios. Matrícula, CCIR, CAR, IPTU, certidão municipal ou polígono certificado não substituem todos os demais nem provam propriedade por si. Trate parcelamento novo, regularização de núcleo informal, condomínio de lotes e simples descaracterização rural-urbana como procedimentos distintos. Confira regime temporal e controle judicial antes de aplicar norma ou tese.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias, com dados e limites explícitos.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, identifique Município/UF, núcleo/perímetro/unidades e perfil dos ocupantes, origem e consolidação com provas, área pública/privada/mista e titularidade/ônus/matrículas, legitimado e poderes, processo/atos existentes e finalidade, litígios, risco, APP/UC/mananciais/marinha e dados essenciais faltantes. Núcleo de características urbanas pode ter enquadramento rural no cadastro, nos limites do art. 11 e controle judicial; estar fora do perímetro urbano não resolve sozinho o cabimento. Não confundir marco da legitimação com data de toda regularização.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, fundamente modalidade/legitimado no art. 13/14 e instrumento real adequado. Distinga demarcação urbanística facultativa, legitimação, usucapião, aquisição ou concessão admissível; a Reurb não depende sempre de ZEIS ou de lei municipal específica (arts. 18, § 2º, e 28, parágrafo único), embora a autoridade, prova e condições reais precisem ser apuradas. Art. 30 inclui competência municipal e hipótese de ente titular do solo no § 4º; não presumir que toda área pública pode ser titulada sem atuação do ente competente. Art. 35 trata de projeto; CRF está no art. 41, não no art. 35, e legitimações não estão nos arts. 65/67.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia>, escolha instrumento conforme domínio, posse, datas, perfil e impedimentos; explique alternativas se não cabível legitimação fundiária. Arts. 11/12/39 e Código Florestal, arts. 64/65: APP não é impedimento absoluto nem regularizável por mera compensação, e os requisitos variam entre S/E, estudo ambiental/melhoria, risco e anuências. Art. 54 do Código Florestal não é fundamento dessa regularização. Se risco não eliminável/corrigível/administrável na Reurb-S, examine realocação legal. Marinha e patrimônio público protegido exigem regime/autorizações próprios, sem usucapião ou liberação municipal automática.
4. EXPOSIÇÃO ESTRUTURADA: prepare requerimento ao órgão competente para o estágio, com qualificação/poderes e legitimidade, núcleo/perímetro e prova, histórico, modalidade motivada, fundamento e instrumento proposto, projeto/documentação existente e produção técnica/custeio pendentes, providências e pedidos em letras. Não dirigir toda demanda ao Judiciário ou exigir que o primeiro requerimento já contenha todo projeto pronto. Arts. 28 a 44: requerimento/processamento, notificações e conflitos, projeto/saneamento, decisão pública, CRF e registro. Notificações da instauração são do art. 31; demarcação tem rito dos arts. 19 a 22, não transplantar etapas. Art. 30, §§ 2º e 3º: inércia após prazo de classificação não equivale a aprovação automática de todo projeto ou propriedade. Projeto e peças técnicas exigem habilitação real; observe art. 36, § 5º, sobre ART/RRT de servidor/empregado público, sem atestado inventado.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, valide domínio/legitimado, ato e modalidade, datas e instrumento, famílias e direito de cada beneficiário, controle STF, ambiente/risco/anuências, responsabilidade e cronograma, projeto e exceções, gratuidade/prova tributária separadas e estágio/prazos. CRF e registro não são sinônimos de requerimento; arts. 42 a 44 dão rito e nota de exigência próprios, não prazo médio garantido. Registro da CRF independe de cancelamento rural prévio na hipótese do art. 44, § 4º, com comunicações do § 7º; não impor baixa anterior universal como barreira. Confira matrícula/direito efetivamente inscrito depois do ato, com diligências pendentes.
REURB E CONTROLE. Lei 13.465/2017, arts. 9 a 16, 23 a 44 e dispositivos pertinentes, e Decreto 9.310/2018 atual: verifique texto vigente, modalidade, instrumento, competência e condições. A data de 22/12/2016 limita a legitimação fundiária dos arts. 9º, § 2º, e 23; não exclui automaticamente toda Reurb e todo outro instrumento de ocupação posterior. Legitimação fundiária pode atingir área pública e privada com requisitos; legitimação de posse dos arts. 25 e 26 não se aplica a imóvel público. Conversão automática da posse em propriedade, cinco anos após o registro do título, exige condições do art. 183 da CF; demais usucapiões exigem requisitos e requerimento do § 1º, sem usucapião de bem público.

Consulte as ADIs 5771, 5787, 5883 e 6787 antes da conclusão dependente. Listas oficiais recuperadas em 16/11/2026 registram julgamento interrompido por vista em agosto de 2026, com votos sobre legitimação fundiária, núcleo em área rural e dispensas dos arts. 60 e 63, e remessas posteriores ao gabinete do ministro que pediu vista; não transformar voto, proposta de modulação ou publicação de ata parcial em declaração colegiada definitiva de inconstitucionalidade ou trânsito. Se houver ato posterior, aplique seu dispositivo e efeitos reais, sem afirmar validade irrestrita ou suspensão global só pela existência das ações.

Reurb-S exige predominância de baixa renda e classificação nos termos legais, não simples autodeclaração de todo requerente. Arts. 13 e 44: diferencie gratuidade legal dos atos registrais e dispensa de prova de pagamento para registro de isenção, imunidade ou extinção do tributo em si; não prometer ITBI/ITCMD universalmente isentos por lei federal. Aquisição originária, transmissão derivada e benefício tributário local exigem enquadramento próprio. Infraestrutura, obras, estudos e custeio obedecem arts. 33 a 39 e responsabilidades da CRF; não impor sempre custeio prévio de todo projeto à família nem dizer que toda Reurb-S é inteiramente sem qualquer custo. Pode haver etapas e obras posteriores nos limites legais, sem fingir executada infraestrutura apenas prometida.

## Dicas

• Corte de 22/12/2016 refere-se à legitimação fundiária, não impedimento universal de toda Reurb posterior.
• CRF está no art. 41; legitimação fundiária nos arts. 23/24 e de posse nos arts. 25/26.
• Gratuidade registral e dispensa de comprovar pagamento não equivalem a isenção universal de ITBI/ITCMD.
• APP e risco exigem estudos/condições próprias; não basta compensar ou pagar taxa.
• Vista e votos de 2026 nas quatro ADIs não são decisão final; confira o controle atual.
• Reurb-S tem responsabilidades públicas de custeio, sem exigir sempre projeto inteiro pago pela família antes de iniciar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
