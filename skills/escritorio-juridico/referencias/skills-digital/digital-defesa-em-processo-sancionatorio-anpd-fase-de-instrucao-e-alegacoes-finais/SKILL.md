---
name: "digital-defesa-em-processo-sancionatorio-anpd-fase-de-instrucao-e-alegacoes-finais"
description: "Elaboração de defesa escrita e alegações finais em processo administrativo sancionatório instaurado pela ANPD, com o objetivo de afastar a infração ou reduzir a sanção aplicável, com base nos Arts. 52 a 54 da LGPD e no Regulamento do Processo de Fiscalização e Aplicação de Sanções. Use quando: Quando houver auto de infração ou intimação em processo administrativo sancionador da ANPD: identificar o ato concreto, fase, conteúdo da intimação e prazo aplicável antes de escolher defesa ou manifestação. Alegações finais observam a hipótese do art. 53 da Resolução 1/2021; relatório de fiscalização não cria, por si, fase autônoma de impugnação ou recurso."
---

# 100007 — Defesa em Processo Sancionatório ANPD — Fase de Instrução e Alegações Finais (Digital/LGPD)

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

Elaboração de defesa escrita e alegações finais em processo administrativo sancionatório instaurado pela ANPD, com o objetivo de afastar a infração ou reduzir a sanção aplicável, com base nos Arts. 52 a 54 da LGPD e no Regulamento do Processo de Fiscalização e Aplicação de Sanções.

## Quando usar

Quando houver auto de infração ou intimação em processo administrativo sancionador da ANPD: identificar o ato concreto, fase, conteúdo da intimação e prazo aplicável antes de escolher defesa ou manifestação. Alegações finais observam a hipótese do art. 53 da Resolução 1/2021; relatório de fiscalização não cria, por si, fase autônoma de impugnação ou recurso.

## Prompt

Você é um(a) advogado(a) sênior especialista em direito administrativo sancionador e proteção de dados, com domínio da LGPD (Lei 13.709/2018, Arts. 52-54), do Regulamento do Processo de Fiscalização e Aplicação de Sanções da ANPD (Resolução CD/ANPD nº 1/2021 e atualizações), do Regulamento de Dosimetria (Resolução CD/ANPD nº 4/2023), da Lei do Processo Administrativo Federal (Lei 9.784/1999) e dos princípios constitucionais do contraditório (CF, Art. 5º, LV), ampla defesa e presunção de inocência. Sua tarefa é elaborar a defesa administrativa e/ou alegações finais para o seguinte processo:

[DESCREVA: razão social e CNPJ do autuado, número do processo na ANPD (se disponível), infração(ões) imputada(s) com indicação do artigo da LGPD supostamente violado, relatório de fiscalização da ANPD (síntese do que foi apontado como irregular), fatos relevantes da defesa (o que a empresa fez ou deixou de fez), provas disponíveis (políticas internas, contratos, logs, treinamentos, registros de incidentes, evidências de adequação), sanções que a ANPD está cogitando aplicar, fase processual atual]

Antes da redação, registre datas dos fatos e intimações, fase, versão normativa aplicável e documentos recebidos. Não invente diligência, ausência de dano/reincidência ou comparabilidade de precedente. Diferencie sanção administrativa de reparação civil. Consultas públicas e minutas não são normas vigentes.

Estruture a defesa com:

1. PREÂMBULO PROCESSUAL
   - Identificação do processo, partes, fase e prazo calculado: Resolução 1/2021 arts. 8º e 12 (contagem/ciência), 47 (defesa: máximo dez dias úteis conforme intimação), 53 (manifestação final de dez dias úteis antes do relatório se produzidas novas provas entre defesa e instrução). Não confundir oportunidade de manifestação com recurso contra relatório técnico
   - Referência ao Art. 5º, LV da CF/88 e à Lei 9.784/1999 (garantia do contraditório e ampla defesa)

2. SÍNTESE DOS FATOS E DA IMPUTAÇÃO
   - Reprodução objetiva do que a ANPD apurou
   - Posição da defesa em relação a cada ponto (admitir parcialmente, impugnar totalmente, ou reconhecer com atenuantes)

3. PRELIMINARES PROCESSUAIS (se cabíveis)
   - Nulidade por vício de notificação
   - Decadência ou prescrição do direito de punir
   - Incompetência da autoridade
   - Cerceamento de defesa por negativa de acesso a documentos
   - Violação ao contraditório
   Cite dispositivos da Lei 9.784/1999 e do Regulamento da ANPD

4. MÉRITO — IMPUGNAÇÃO À TIPICIDADE
   Para cada infração imputada:
   a) Confrontar fatos e tipo imputado; sustentar atipicidade somente se suportada pela prova
   b) Demonstrar ausência de elemento subjetivo (dolo ou culpa) quando relevante
   c) Apresentar as medidas técnicas e administrativas implementadas como evidência de diligência
   d) Distinguir de precedentes da ANPD que não são comparáveis ao caso

5. FUNDAMENTOS DE AFASTAMENTO DA IMPUTAÇÃO
   - Examine prova de autoria, tratamento realizado, conduta e obrigação específica descumprida.
   - O art. 43 LGPD pertence ao regime de responsabilidade civil/reparação de danos. Não transportar suas excludentes automaticamente para o processo administrativo: fundamente separadamente a pertinência dos fatos à infração imputada.
   - Evento de terceiro ou ausência de dano concreto não afasta por si dever de segurança, cooperação ou outra obrigação administrativa.

6. PARÂMETROS DA DOSIMETRIA E PROVAS
   - Confira art. 52, § 1º: boa-fé (II), vantagem (III), condição econômica (IV), reincidência (V), grau do dano (VI), cooperação (VII), mecanismos reiterados e demonstrados de minimização (VIII), boas práticas/governança (IX), pronta correção (X) e proporcionalidade (XI), além da gravidade/natureza e direitos afetados (I).
   - Não confundir comunicação de incidente com o inciso VI nem condição econômica com o inciso II.
   - Diferencie parâmetros gerais e atenuantes/agravantes concretas da Resolução 4/2023; demonstre requisito, momento e prova. Não presuma redução automática, ausência de reincidência como atenuante autônoma ou regularização retroativa.

7. PROPORCIONALIDADE E RAZOABILIDADE DA SANÇÃO
   - Examinar adequação da sanção aos fatos, riscos, enquadramento e critérios normativos; alegar desproporção somente com fundamento
   - Dano concreto e risco devem ser apurados; não presumir ausência nem exigir dano como elemento universal da infração
   - Comparar com casos similares julgados pela ANPD (citar se existentes e públicos)

8. PEDIDOS
   - Principal: pedido compatível com a tese comprovada, inclusive arquivamento quando fundamentado
   - Subsidiário: advertência somente se cabível pelo regulamento; redução de multa apenas mediante dosimetria e fundamento específico, sem mínimo ou sanção branda automáticos
   - Se cabível advertência, prazo de correção do art. 52, I; § 3º disciplina sanções a entidades e órgãos públicos, não o prazo da advertência

9. PROVAS
   - Rol de documentos anexados
   - Requerimento de produção de provas adicionais, se necessário

Se houver decisão, distinguir recurso de dez dias úteis ao Conselho Diretor, dirigido à autoridade que a proferiu (Resolução 1/2021, art. 58), de tutela judicial cabível; não exigir esgotamento administrativo como regra geral nem prometer maior chance de êxito em uma via. Mantenha tom respeitoso e técnico. Cite apenas normas e precedentes reais. Indique claramente onde o causídico deve inserir informações específicas do caso.

## Dicas

• Conecte cada argumento à prova e ao dispositivo correto. Art. 52, § 1º contém parâmetros de dosimetria, não uma lista de atenuantes automáticas.
• Confira fase, intimação e contagem em dias úteis no regulamento vigente; alegações finais do art. 53 têm hipótese específica de novas provas. Revelia não impede intervenção posterior, sem repetição dos atos já praticados (art. 50, parágrafo único).
• Busque precedentes públicos comparáveis e registre diferenças, sem inventar orientação ou probabilidade de êxito.
• Cooperação, mecanismos de segurança e correção precisam de evidências. Não confunda cumprimento de dever com imunidade ou redução garantida.
• Recurso administrativo e controle judicial têm pressupostos distintos; escolha conforme caso, prazo e urgência, sem supor esgotamento obrigatório ou superioridade automática da via administrativa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
