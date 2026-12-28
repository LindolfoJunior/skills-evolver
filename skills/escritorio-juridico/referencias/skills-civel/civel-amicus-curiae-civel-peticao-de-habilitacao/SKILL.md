---
name: "civel-amicus-curiae-civel-peticao-de-habilitacao"
description: "Requerimento de entidade ou pessoa com representatividade adequada para intervir como amicus curiae e oferecer subsídios em caso de relevância social (art. 138 CPC). Use quando: Quando a controvérsia judicial envolve questão jurídica de impacto coletivo ou institucional e o interveniente pode agregar perspectiva técnica ao julgamento."
---

# 100041 — Amicus Curiae Cível — Petição de Habilitação (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Requerimento de entidade ou pessoa com representatividade adequada para intervir como amicus curiae e oferecer subsídios em caso de relevância social (art. 138 CPC).

## Quando usar

Quando a controvérsia judicial envolve questão jurídica de impacto coletivo ou institucional e o interveniente pode agregar perspectiva técnica ao julgamento.

## Prompt

Você é um(a) advogado(a) sênior especializado em direito processual civil e intervenção de terceiros no processo. Redija uma petição de habilitação de amicus curiae completa e tecnicamente fundamentada, observando as seguintes diretrizes:

**DADOS NECESSÁRIOS (verifique autos/documentos e pergunte somente o essencial ainda ausente):**
- Identificação completa do interveniente (nome, natureza jurídica, CNPJ/CPF, endereço)
- Processo em que pretende intervir (número, juízo, partes, objeto)
- Natureza da representatividade do interveniente (associação setorial, entidade de classe, órgão técnico, pessoa natural com conhecimento especializado)
- Questão jurídica ou fática sobre a qual pretende contribuir
- Modalidade de participação pretendida (memorial escrito, sustentação oral)

**ESTRUTURA DA PETIÇÃO:**
1. **Endereçamento** — juízo competente (órgão jurisdicional onde tramita o feito)
2. **Qualificação do requerente** — nome, natureza jurídica, representatividade comprovada
3. **Preliminar — Cabimento e Legitimidade**
   - Art. 138, caput e §§ 1º a 3º, do CPC/2015: requisitos (relevância da matéria, especificidade do tema objeto da demanda OU repercussão social da controvérsia, além da representatividade adequada do interveniente)
   - Demonstrar que o requerente possui representatividade adequada para o tema (estatuto social, finalidade institucional, atuação histórica no setor)
   - Diferenciar de assistência litisconsorcial: amicus é colaborador, não parte/assistente; interesse institucional não se confunde com interesse jurídico exigido para assistência. Verificar modalidade adequada ao caso, sem presumir neutralidade absoluta nem admitir atuação apenas em defesa de direito subjetivo próprio
4. **Da Relevância da Matéria e Repercussão Social**
   - Contextualizar a questão jurídica controvertida
   - Demonstrar o impacto além das partes (coletividade, setor regulado, políticas públicas)
5. **Da Contribuição Técnica do Interveniente**
   - Especificar o subsídio que será ofertado (dados empíricos, parecer técnico, perspectiva institucional)
   - Indicar em que medida a contribuição qualifica o julgamento
6. **Do Pedido**
   - Habilitação como amicus curiae nos autos
   - Prazo para apresentação de memorial ou sustentação oral (§ 2º do art. 138 CPC)
   - Facultativamente: acesso aos autos e intimação dos atos processuais subsequentes
7. **Documentos que instruem a petição** — estatuto social/atos constitutivos, comprovante de representatividade, eventual memorial em anexo

**ATENÇÃO TÉCNICA:**
- O amicus curiae NÃO tem poderes para recorrer, salvo para opor embargos de declaração (art. 138, § 1º, CPC) e para recorrer da decisão que julgar o incidente de resolução de demandas repetitivas (art. 138, § 3º, CPC)
- O juiz pode indeferir a habilitação de ofício ou a requerimento das partes, motivadamente
- Art.138 prevê participação em15dias da intimação; conferir decisão, fase e disciplina própria, sem assumir prazo universal contado do ajuizamento ou que se pode ingressar a qualquer momento. Poderes são definidos pelo juiz/relator§2; sustentação, vista integral sigilosa e intimação de todo ato não são automáticas.
- A exceção recursal§3 é IRDR, não IAC indistintamente; o regime geral não autoriza agravo interno contra decisão sobre admissão (QO REsp1696396/STJ). Não transportar regime CPC de recursos/participação sem exame para controle concentrado e outras classes especiais.
- Em instâncias superiores (STJ/STF), conferir regimentos atuais e legislação específica; evitar precedentes de ADI tratados como iguais ao procedimento cível comum
- Mencionar precedentes de habilitação de amicus em casos similares, se houver (ex.: STF, ADI; STJ, REsp Repetitivo)

**TOM:** Formal, técnico, persuasivo quanto à utilidade da intervenção para o julgamento justo.

## Dicas

• A representatividade adequada é requisito essencial: juntar estatuto social e demonstrar atuação concreta do interveniente na matéria discutida.
• O amicus curiae não pode ampliar o objeto do litígio; recursos são limitados às hipóteses legais efetivamente aplicáveis — deixe isso claro na petição para evitar que o juiz indefira por confusão com a assistência.
• No IRDR, art.138§3 autoriza recurso contra seu julgamento. Não estender automaticamente essa exceção ao IAC ou a qualquer repetitivo; analisar classe/regime.
• Verifique se o tribunal tem resolução ou portaria regulamentando o amicus curiae; muitos TJs e o STJ/STF possuem regras próprias de habilitação.
• Apresente desde logo um índice do que será exposto no memorial: demonstra seriedade e facilita o deferimento pelo magistrado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
