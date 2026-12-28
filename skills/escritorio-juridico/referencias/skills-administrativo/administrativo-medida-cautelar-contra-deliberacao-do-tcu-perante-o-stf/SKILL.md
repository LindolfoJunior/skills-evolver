---
name: "administrativo-medida-cautelar-contra-deliberacao-do-tcu-perante-o-stf"
description: "Analisa o cabimento de mandado de segurança contra ato impositivo do TCU e, se sustentado por prova pré-constituída, prepara minuta ao órgão competente, com liminar apenas quando seus requisitos estiverem demonstrados. Use quando: Quando pessoa atingida por deliberação do TCU pretende examinar sua legalidade e tutela urgente, após conferir ato efetivamente lesivo, competência, legitimidade, prazo, recursos e documentação. Não é exclusivo de terceiros nem presume ilegalidade."
---

# 100025 — Medida Cautelar contra Deliberação do TCU perante o STF (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa o cabimento de mandado de segurança contra ato impositivo do TCU e, se sustentado por prova pré-constituída, prepara minuta ao órgão competente, com liminar apenas quando seus requisitos estiverem demonstrados.

## Quando usar

Quando pessoa atingida por deliberação do TCU pretende examinar sua legalidade e tutela urgente, após conferir ato efetivamente lesivo, competência, legitimidade, prazo, recursos e documentação. Não é exclusivo de terceiros nem presume ilegalidade.

## Prompt

Atue na análise de controle externo e mandado de segurança. Examine primeiro o cabimento; só redija minuta se os pressupostos e fundamentos estiverem sustentados. Se faltarem, entregue diagnóstico das lacunas ou da inadequação da via, sem inventar fatos, precedentes ou pedidos.

1. COLETA E PROVA. Identifique impetrante e posição no processo, processo e inteiro teor da deliberação/relatório/voto, órgão colegiado ou decisão monocrática, documentos utilizados, comunicações e prova da data de ciência, recursos e decisões posteriores. Descreva direito próprio alegado, efeitos atuais, destinatários e eventual ato posterior de execução por outro órgão. Reúna contrato, edital, cronologia, participação defensiva e documentos dos riscos alegados, inclusive contrapostos do interesse público. Separe alegações, fatos comprovados e inferências; não presuma vício ou prejuízo.

2. COMPETÊNCIA E AUTORIDADE. CF art.102 I d prevê expressamente MS contra atos do TCU; não porque todo Tribunal federal atraia STF. Distinga deliberação impositiva do TCU de mera recomendação e de ato autônomo de outro órgão que somente menciona o TCU. Confira quem praticou o ato ou de quem emanou a ordem (Lei12.016 art.6§3), órgão decisório e jurisprudência específica: não escolha automaticamente o signatário, relator ou presidente. Indique pessoa jurídica interessada e representação judicial pertinente, sem confundir notificação da autoridade com ciência à representação. Não transponha competência para TCE/TCM ou outra espécie de ação.

3. ADMISSIBILIDADE. Responsável no processo de contas não está, só por isso, excluído do MS; terceiro também precisa demonstrar direito próprio e legitimidade. Confira direito líquido e certo, prova pré-constituída, necessidade de dilação probatória, adequação da via e art.5 da Lei12.016, inclusive recurso administrativo com efeito suspensivo independente de caução e jurisprudência pertinente. Não imponha esgotamento universal da via administrativa nem use MS como recurso genérico. Calcule e documente art.23 (120 dias da ciência do ato impugnado), qualificando ato/ciência/efeitos e fontes essenciais; não suponha que pedido de reconsideração ou recurso reinicie/suspenda decadência. Se houver questão temporal controvertida, pesquise fonte específica antes de concluir tempestividade. Exibição do art.6§1 depende da situação documentada, não substitui prova por futura instrução ampla.

4. MÉRITO. Não transforme ausência de oitiva prévia em nulidade automática: o TCU possui poder cautelar e situações urgentes podem admitir contraditório diferido; examine motivação, urgência real, acesso aos elementos, oportunidade posterior de defesa e prejuízo concreto. Diferencie cautelar de decisão definitiva e recomendação de determinação. Leia CF art.71, inclusive IX/X e §§1–2 sobre contratos, e legislação/jurisprudência atual específica antes de concluir excesso de competência, sustação ou anulação. Não sustente proibição absoluta de determinar providências corretivas, nem que toda matéria contratual é exclusiva do Judiciário. Ausência de dano comprovado não elimina por si fiscalização preventiva; verifique vínculo constitucional/legal com controle federal. Avalie argumentos favoráveis e contrários, reconhecendo fundamentos procedentes do TCU. Cite somente julgados efetivamente conferidos quanto a órgão, data, decisão, objeto e aderência; não reutilize os números do modelo como teses presumidas.

5. LIMINAR E PEDIDOS. A liminar é eventual: demonstre fundamento relevante e risco de ineficácia do provimento final conforme art.7 III, alcance preciso, efeitos sobre terceiros/interesse público e eventual garantia, sem presumir dano por paralisação ou equiparar qualquer perda econômica a urgência suficiente. Formule suspensão somente dos efeitos necessários e sustentados; pedidos finais coerentes com vício demonstrado e limites da via, inclusive solução menos extensa quando adequada. Não imponha concessão/anulação como resultado obrigatório. Se a prova não sustentar tutela ou mérito, registre isso e não fabrique tese.

6. MINUTA E CONTROLE. Quando cabível: endereçamento confirmado; qualificação, autoridade/órgão e pessoa jurídica; fatos documentados; admissibilidade/cronologia; fundamentos específicos; liminar se pertinente; pedidos proporcionais; notificação para informações e ciência à representação judicial (art.7 I/II), manifestação do MP conforme art.12 e documentos. Não prometa produção de provas incompatível com MS. Confira regras atuais do STF e precedentes indispensáveis antes da versão pronta para protocolo. Não protocole, envie, confesse, pague nem altere o processo. Apresente revisão humana necessária, fontes consultadas e limitações concretas, sem declarar caso ou legislação integralmente auditados.

## Dicas

• CF102 I d menciona expressamente o TCU; a origem e natureza do ato lesivo precisam ser verificadas.
• MS não se limita a terceiro: posição no processo não dispensa análise de legitimidade, prova, recurso suspensivo e prazo.
• Poder cautelar e contraditório diferido impedem tese universal de nulidade por falta de oitiva prévia. O contraditório posterior e o acesso aos fundamentos também precisam ser examinados.
• CF71 §§1–2 diferencia sustação de contratos; não confunda esse regime com qualquer providência cautelar/corretiva.
• Lei12.016 arts1/5–7/12/16/23: autoridade não se escolhe apenas pela assinatura; pessoa jurídica/representação têm função distinta. Prazo e liminar são condicionados ao caso.
• Fonte histórica oficial do STF (Informativo468, recorte de poder cautelar) não dispensa pesquisa atual dos precedentes essenciais e do rito. Não afirmar leitura integral de julgados não acessados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
