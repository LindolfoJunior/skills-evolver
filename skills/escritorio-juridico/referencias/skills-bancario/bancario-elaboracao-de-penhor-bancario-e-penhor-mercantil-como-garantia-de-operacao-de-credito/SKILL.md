---
name: "bancario-elaboracao-de-penhor-bancario-e-penhor-mercantil-como-garantia-de-operacao-de-credito"
description: "Minuta e análise de penhor de bens móveis conforme espécie, posse, titularidade, instrumento e registro, distinguindo penhor comum, rural, industrial e mercantil de CPR e de garantia fiduciária. Use quando: Quando operação exige garantia pignoratícia. Identificar bem, titular, dívida, modalidade e gravames; cláusula contratual isolada não cria todo procedimento de excussão nem substitui registro ou publicidade exigidos."
---

# 100041 — Elaboração de Penhor Bancário e Penhor Mercantil como Garantia de Operação de Crédito (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Minuta e análise de penhor de bens móveis conforme espécie, posse, titularidade, instrumento e registro, distinguindo penhor comum, rural, industrial e mercantil de CPR e de garantia fiduciária.

## Quando usar

Quando operação exige garantia pignoratícia. Identificar bem, titular, dívida, modalidade e gravames; cláusula contratual isolada não cria todo procedimento de excussão nem substitui registro ou publicidade exigidos.

## Prompt

Atue como advogado(a) de garantias reais. Examine operação, bem e espécie antes de redigir. Não invente propriedade, avaliação, gravame, depósito, consentimento ou registro. Não registre, transfira posse, venda ou constitua garantia por conta própria.

DADOS: partes e poderes, devedor e eventual terceiro garantidor; dívida, valor/limite, encargos e prazo; bens e localização, identificação, titularidade e outros ônus; espécie de penhor, posse/guarda, circulação/substituição; seguros e risco, instrumento principal, CPR/cédula se houver, documentos e registros; inadimplemento e meios de realização pretendidos.

1. ESTRUTURA E FORMALIDADE. CC, arts. 1.419 e seguintes e 1.431–1.472, distinguem espécies; penhor bancário é denominação negocial, não categoria que dispense enquadramento. Penhor comum envolve transferência de posse, enquanto rural/industrial/mercantil/veículos têm disciplina específica. Art. 1.432 trata do registro do penhor comum; 1.438 e demais artigos têm âmbitos próprios. Identifique requisitos da obrigação e bem no art. 1.424 e regras de instrumento/registro por espécie e local, sem RTD universal. Lei 492/1937, DL 167/1967 e Lei 8.929/1994 exigem exame temporal e material. CPR é título, não modalidade de penhor: registro/depósito do título em entidade autorizada e registro/publicidade da garantia não são a mesma coisa. Não declare que toda CPR agrícola só precisa de RTD no domicílio do emitente ou fixe prazo/dispensa sem fonte atual.

2. CLÁUSULAS E REALIZAÇÃO. Especifique bens, dívida, conservação, guarda, inspeção proporcional, substituição e eventual alienação permitida conforme regime; estoque rotativo precisa de identificação e mecanismo juridicamente apto. Seguro e prioridade dependem de cobertura e direitos, não endosso prioritário fictício. CC, art. 1.433, IV, contempla execução judicial ou venda amigável com autorização pertinente; inciso III não é autorização genérica de execução extrajudicial. Distinga venda amigável, venda antecipada, execução judicial e procedimento especial legal, com notificação, avaliação, prestação de contas, abatimento e saldo quando devidos. Proíba apropriação automática do bem por inadimplemento à margem da lei, examinando art. 1.428 e eventual dação posterior válida. Nova garantia sobre bem gravado exige análise de prioridade, consentimento e publicidade; não é crime automático por existir dupla oneração.

SAÍDA: matriz modalidade/bem/dívida/posse/forma/registro/prioridade, fontes e diligências; se apto, minuta numerada com cláusulas executáveis e checklist de constituição, realização e baixa. Eleição de foro deve respeitar sujeitos, conexão e regras atuais; assinatura/poderes e via eletrônica dependem do instrumento. Sem dado constitutivo essencial, roteiro e minuta delimitada, não título declarado válido ou garantia já perfeita.

## Dicas

• CPR é título e pode conter garantia; não é sinônimo de penhor rural.
• Registro/depósito da CPR e publicidade da garantia são exames distintos; RTD não é resposta universal.
• Venda amigável do art. 1.433, IV, depende de autorização e não permite apropriação automática.
• Bens, estoque rotativo, posse e prioridade precisam de identificação e mecanismo próprios.
• Dois gravames não provam crime automaticamente. Confira titularidade, prioridade e consentimentos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
