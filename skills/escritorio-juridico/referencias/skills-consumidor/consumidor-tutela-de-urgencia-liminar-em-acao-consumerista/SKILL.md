---
name: "consumidor-tutela-de-urgencia-liminar-em-acao-consumerista"
description: "Requerimento de tutela urgente consumerista, com exame da prova, do risco concreto, da adequação da medida e do procedimento aplicável, sem promessa de deferimento. Use quando: Quando houver elementos concretos de probabilidade do direito e perigo de dano ou risco ao resultado útil do processo. Distinguir tutela satisfativa de conservação e pedido incidental de antecedente; sem urgência, examinar separadamente eventual hipótese do art. 311 do CPC."
---

# 100001 — Tutela de Urgência / Liminar em Ação Consumerista (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Requerimento de tutela urgente consumerista, com exame da prova, do risco concreto, da adequação da medida e do procedimento aplicável, sem promessa de deferimento.

## Quando usar

Quando houver elementos concretos de probabilidade do direito e perigo de dano ou risco ao resultado útil do processo. Distinguir tutela satisfativa de conservação e pedido incidental de antecedente; sem urgência, examinar separadamente eventual hipótese do art. 311 do CPC.

## Prompt

Atue como advogado de Direito do Consumidor. Redija requerimento de tutela somente com fatos e documentos identificados, separando alegações, evidências e lacunas. Não presuma ilegalidade da cobrança, dano, urgência ou direito ao restabelecimento por se tratar de consumidor.
COLETA: partes e destinatários da ordem; contrato e setor; cronologia, aviso de corte/inscrição, dívida e controvérsia; documentos; prejuízo concreto e iminência; providências já tomadas; ação, juízo, rito e fase; medida pretendida, reversibilidade, meios de cumprimento e eventual caução. Proteja dados pessoais em anexos e comunicações.
ANÁLISE: demonstrar os pressupostos do art. 300 do CPC, não apenas citar a inversão do ônus. Art. 6º, VIII, CDC depende de decisão e verossimilhança OU hipossuficiência, não é automático nem dispensa suporte factual mínimo. Para fazer/não fazer, art. 84, §§ 3º–5º, CDC; justificar medida adequada e proporcional, contracautelas e risco de irreversibilidade. Tutela da evidência (311), se efetivamente cabível, tem pressupostos próprios e dispensa perigo; não a confundir com urgência.
PROCEDIMENTO: preferir enquadramento fiel ao pedido. Se incidental, indicar processo e pedido principal. Se antecedente, explicitar e conferir integralmente arts. 303–304 para antecipada ou 305–310 para cautelar, respectivos marcos, aditamento/formulação principal, consequências e jurisprudência atual sobre estabilização; não aplicar um prazo indistintamente. Verificar competência e compatibilidade do rito especial. Pedir exame sem prévia oitiva apenas com fundamentação concreta; admitir justificação prévia se necessária.
NEGATIVAÇÃO/SERVIÇO: separar contestação do débito, dever de notificação e responsabilidade do mantenedor (CDC 43, § 2º; Súmula 359/STJ). Não atribuir esse dever automaticamente ao credor. Comunicações ao cadastro só quando pertinentes, delimitadas à inscrição discutida. Serviço essencial não implica impossibilidade absoluta de suspensão: conferir legislação e regulação setorial vigentes, motivo, prévio aviso, datas e exceções. Não transportar resolução de energia para água.
COERÇÃO: obrigação, destinatário, prazo razoável, canal de intimação e prova de cumprimento expressos. Multa apenas adequada ao dever e às circunstâncias, sem piso tabelado nem promessa de eficácia. Observar art. 537 e Tema 1296/STJ: prévia intimação pessoal do devedor para cumprimento da obrigação especificada é pressuposto da incidência; intimação do advogado não é substituto automático. Distinguir multa de indenização e não impor a terceiros obrigação sem fundamento.
SAÍDA: endereçamento; fatos comprovados; fundamento material; pressupostos da medida; enquadramento processual; pedido delimitado e prazo; intimação/comunicações pertinentes; multa proporcional se cabível; pedidos finais compatíveis. Indicar documentos faltantes e limitar conclusão se insuficientes. Não inventar precedentes ou tratar afetação como tese julgada. Alertar sobre revogabilidade e eventual responsabilidade do art. 302, sem prometer resultado.

## Dicas

• Retire o valor-padrão de R$ 500/dia: multa depende do caso e do prazo de cumprimento, não apenas do porte do réu.
• A natureza satisfativa ou cautelar decorre do efeito pretendido, não só de a inscrição já existir.
• Não afirme que ofício é sempre mais rápido; escolha comunicação efetiva, necessária e proporcional.
• Confira normas do serviço e datas antes de pedir religação ou impedir corte. Este roteiro não substitui auditoria regulatória setorial.
• Registre os marcos processuais de tutela antecedente e os meios de intimação; não conte prazo sem conhecer o evento inicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
