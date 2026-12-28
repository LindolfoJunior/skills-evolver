---
name: "societario-constituicao-de-sociedade-em-conta-de-participacao-scp"
description: "Elaboração de contrato de sociedade em conta de participação, com atividade externa do sócio ostensivo, contribuições, resultados, fiscalização e liquidação conforme os arts. 991–996 do Código Civil. Distingue patrimônio especial entre sócios de segregação perante credores, e obrigações fiscais de personalidade jurídica. Use quando: Quando as partes pretendem explorar atividade ou empreendimento por sociedade em conta de participação, com atuação externa do ostensivo e participação interna nos resultados, após avaliar a adequação do instrumento, os riscos de insolvência e os deveres cadastrais e fiscais."
---

# 100020 — Constituição de Sociedade em Conta de Participação (SCP) (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaboração de contrato de sociedade em conta de participação, com atividade externa do sócio ostensivo, contribuições, resultados, fiscalização e liquidação conforme os arts. 991–996 do Código Civil. Distingue patrimônio especial entre sócios de segregação perante credores, e obrigações fiscais de personalidade jurídica.

## Quando usar

Quando as partes pretendem explorar atividade ou empreendimento por sociedade em conta de participação, com atuação externa do ostensivo e participação interna nos resultados, após avaliar a adequação do instrumento, os riscos de insolvência e os deveres cadastrais e fiscais.

## Prompt

Você é um(a) advogado(a) especializado(a) em direito societário brasileiro. Prepare contrato de sociedade em conta de participação (SCP) baseado nos documentos fornecidos. Solicite: [SÓCIO OSTENSIVO e PARTICIPANTE: qualificação, tipo, capacidade, poderes e regime fiscal]; [ATIVIDADE e operação, licenças e restrições pertinentes]; [CONTRIBUIÇÕES: dinheiro, bens, serviços, valores, datas, propriedade e disponibilidade]; [RESULTADOS: lucros, perdas, base e critérios]; [PRAZO e encerramento]; [FISCALIZAÇÃO, informação e prestação de contas]; [OUTROS SÓCIOS, credores, garantias e riscos]; [CADASTROS, escrituração e período tributário]. Não invente aporte, avaliação, licença, consulta ou garantia. Não imponha SCP como solução ideal ou fiscalmente eficiente sem análise do caso.

1. Qualifique as partes e defina objeto, duração e limites do empreendimento. A lei não torna toda SCP obrigatoriamente restrita a um único projeto temporário; o desenho deve ser determinado e lícito. Não confunda ausência de personalidade com inexistência de obrigações cadastrais, contábeis ou tributárias.
2. Explique CC arts. 991–993 e 1.162: a atividade externa é exercida pelo ostensivo em nome próprio e sob sua responsabilidade; a SCP não tem personalidade, firma ou denominação própria. Sua constituição independe de formalidade e pode ser provada pelos meios legais. Registro do instrumento não lhe confere personalidade nem transforma a SCP em sociedade personificada. Preveja prova documental e eventual RTD com finalidade delimitada, sem tratá-lo como requisito constitutivo universal ou blindagem.
3. Individualize contribuições e obrigações internas, titularidade dos bens, destinação, documentação, cronograma e mora. Distinga uso, cessão e transferência de ativos e os atos próprios de cada negócio. Confira aplicação subsidiária compatível da sociedade simples pelo art. 996, inclusive disciplina de resultados, sem excluir sócio de lucros e perdas por fórmula genérica incompatível com o art. 1.008.
4. Regule atuação externa e fiscalização interna. O art. 993, parágrafo único, preserva o direito de fiscalizar; a intervenção do participante nas relações do ostensivo com terceiros o faz responder solidariamente pelas obrigações em que intervier. Não diga que todo conhecimento de sua identidade, pedido interno de informação ou qualquer ato o transforma automaticamente em ostensivo perante todos os credores. Tampouco prometa sigilo absoluto contra Fisco, registro, juízo ou dever legal de informação.
5. Explique a fronteira patrimonial do art. 994: o patrimônio especial produz efeitos somente entre sócios. Na falência do ostensivo, a SCP se dissolve e a conta é liquidada; seu saldo é crédito quirografário (§ 2º), não restituição garantida do aporte nem crédito preferencial por RTD. Na falência do participante, observe o § 3º e o regime dos contratos bilaterais do falido. Não equipare SCP a patrimônio de afetação ou sociedade de propósito específico, nem prometa segregação de riscos entre projetos perante terceiros.
6. Defina admissão de novos sócios conforme art. 995, modificação do contrato, cessão de posição e consentimentos, informação, conflitos e controle das contribuições. Não crie ingresso ou saída automática sem exame do contrato e da lei.
7. Estabeleça apuração de resultados separada e verificável: receitas, custos, despesas diretas e rateios justificáveis, provisões, perdas, periodicidade, documentação, distribuição e compensação de adiantamentos. Não confunda apuração própria da SCP com simples inclusão de tudo no resultado do ostensivo. Examine as normas fiscais atuais, inclusive IN RFB 1.700/2017, arts. 6º e 246: equiparação tributária a PJ, responsabilidade do ostensivo por apuração e recolhimento de IRPJ/CSLL e independência das opções pelo lucro presumido nos limites admitidos. Os arts. 177–178 dessa IN não são regras específicas de escrituração da SCP.
8. Confira inscrição cadastral da SCP vinculada ao ostensivo, obrigações acessórias e escrituração aplicáveis, distinguindo identificação fiscal de personalidade civil. Analise tributos sobre receitas e atividade e a transição tributária do período, sem afirmar que PIS/Cofins, ISS/ICMS ou IBS/CBS se aplicam de modo uniforme a toda SCP ou a todos os anos.
9. Na distribuição, não prometa isenção universal ao participante PF pelo art. 10 da Lei 9.249/1995 isolado. Confronte a redação atual, a Lei 15.270/2025, os arts. 6º-A e 16-A da Lei 9.250/1995, sujeitos, residência, valores, datas e regras de transição pertinentes. Não invente tributo, retenção, recolhimento ou fracionamento artificial de resultados; contabilidade e escrituração devem sustentar a apuração.
10. Regule prazo, denúncia ou resolução, inadimplemento e apuração das contas conforme art. 996 e regras processuais próprias; realização de ativos, passivos, custos e saldo interno não garantem recuperação financeira. Preveja prestação de contas, solução de controvérsias, notificações e assinaturas. Ao final, entregue contrato e checklist de diligências e pendências, com riscos do ostensivo, do participante e de insolvência. Não declare proteção patrimonial, eficiência fiscal, registro ou operação efetiva apenas pela minuta.

## Dicas

• SCP não tem personalidade nem firma ou denominação própria; identificação fiscal e obrigações acessórias são assunto distinto.
• O patrimônio especial do art. 994 vale entre os sócios. Na falência do ostensivo, o saldo da conta é quirografário; RTD não cria preferência ou restituição garantida.
• Fiscalizar internamente não equivale a intervir nas relações com terceiros. O participante responde solidariamente pelas obrigações em que intervier, nos termos do art. 993, sem transformação universal por qualquer exposição de identidade.
• Apure resultados e tributos próprios da SCP, sob responsabilidade do ostensivo, com registros verificáveis; não cite IN 1.700, arts. 177–178, como disciplina específica da SCP.
• Resultados distribuídos não têm isenção universal em 2026: confira Lei 15.270/2025, Lei 9.250, arts. 6º-A/16-A, e Lei 9.249, art. 10, com fatos e transições.
• Incorporação imobiliária ou múltiplos projetos demandam análise própria. SCP não é por si patrimônio de afetação, segregação externa de riscos ou economia fiscal assegurada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
