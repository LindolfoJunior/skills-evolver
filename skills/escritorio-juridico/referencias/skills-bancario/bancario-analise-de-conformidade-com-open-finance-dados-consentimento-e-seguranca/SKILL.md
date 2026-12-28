---
name: "bancario-analise-de-conformidade-com-open-finance-dados-consentimento-e-seguranca"
description: "Parecer de Open Finance com enquadramento por participante e serviço, consentimento, dados, jornada, segurança e evidências operacionais, distinguindo obrigação normativa de implementação efetivamente demonstrada. Use quando: Quando instituição precisa avaliar serviço ou fluxo no Open Finance. Confirmar papel, autorização, participação, versão normativa e técnica e jornada; antigas fases de implantação não substituem o regime atual."
---

# 100048 — Análise de Conformidade com Open Finance: Dados, Consentimento e Segurança (Bancário)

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

Parecer de Open Finance com enquadramento por participante e serviço, consentimento, dados, jornada, segurança e evidências operacionais, distinguindo obrigação normativa de implementação efetivamente demonstrada.

## Quando usar

Quando instituição precisa avaliar serviço ou fluxo no Open Finance. Confirmar papel, autorização, participação, versão normativa e técnica e jornada; antigas fases de implantação não substituem o regime atual.

## Prompt

Atue como advogado(a) de regulação e proteção de dados, com revisão técnica especializada quando necessária. Examine escopo e evidências antes de emitir parecer. Não invente certificação, teste, SLA, disponibilidade, consentimento ou conformidade. Não acesse dados reais, revogue consentimento ou execute pagamento por conta própria.

DADOS: entidade, autorização, serviços e papéis; participação obrigatória/voluntária, contratos e parceiros; fluxos de dados e iniciação de pagamentos, inclusive PJ e poderes; base normativa, manuais/padrões e versões; telas de consentimento/autenticação/confirmação e gestão; arquitetura, registros, certificados, endpoints, testes, métricas e incidentes existentes; finalidade, dados e retenção.

1. ÂMBITO E VERSÃO. Confronte Resolução Conjunta 1/2020 consolidada, alterações, Resolução BCB 32/2020 e manuais/normas pertinentes ao serviço atual. Alterações de 2026, inclusive Resolução Conjunta 21, exigem ler dispositivo, vigência e transição, sem tratar publicação como obrigação imediatamente integral. Banco, IP, iniciador, receptora/transmissora e correspondente/parceiro têm papéis distintos; patrimônio abaixo de um bilhão não cria por si cronograma universal diferenciado. Não use as antigas quatro fases como único diagnóstico ou chame resolução de instrução normativa.

2. CONSENTIMENTO E DADOS. Separe consentimento regulatório do compartilhamento/iniciação, autenticação, confirmação, autorização de transação e base de tratamento na LGPD. Nem toda atividade exige dois consentimentos separados, nem consentimento Open Finance autoriza qualquer finalidade ulterior. Finalidade, escopo, prazo, renovação, revogação e direitos dependem do serviço e norma vigente; doze meses não é teto universal atual. Diferencie consentimento de dados, vinculação de conta, Pix Automático e outras jornadas. Revogar compartilhamento não impõe apagar todo registro legítimo ou encerrar obrigação de retenção. Examine PJ, poderes e aprovações sem confundir usuário autorizado com titular pessoa natural.

3. SEGURANÇA E RESPONSABILIDADE. Confronte padrões técnicos vigentes para certificado, autenticação, API, registro, continuidade e testes, distinguindo norma BCB, manual e especificação da governança. Não fixe OAuth/FAPI, tipo de certificado, frequência de pentest ou noventa e nove e meio por cento como regra única de todo endpoint e serviço sem fonte/versão e fórmula. Diretório e registros oficiais devem ser verificados, sem certificar produção só pela URL. Resolução BCB 85/2021 ou CMN pertinente tem âmbito próprio. Examine transmissora, receptora, iniciador e parceiros com deveres, defeito, nexo, excludentes e ressarcimento do regime aplicável; não declare responsabilidade única automática de qualquer ITP por toda transação não autorizada. Incidente, aviso e comunicação têm requisitos e prazos próprios.

SAÍDA: mapa de participantes/fluxos/dados, matriz requisito/fonte/versão/vigência/evidência, falhas reais versus não verificados, riscos e plano priorizado. Conformidade jurídica, certificação técnica, homologação e comportamento de produção são provas distintas. Sem acesso ou teste, delimite exatamente o que foi verificado; não declare implementação completa ou ausência de incidentes por documento genérico.

## Dicas

• Use texto consolidado e versões atuais dos manuais; publicação pode ter transição.
• Doze meses não é teto universal atual. Dados, vinculação e pagamentos têm jornadas próprias.
• Consentimento regulatório e base LGPD precisam ser conciliados, sem duas autorizações redundantes universais.
• Não fixe SLA, certificado ou teste sem escopo, versão e fonte aplicável.
• Documento não prova certificação nem produção. Separe controles exigidos e observados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
