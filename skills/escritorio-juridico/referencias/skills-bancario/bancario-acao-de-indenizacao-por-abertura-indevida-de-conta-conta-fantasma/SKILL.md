---
name: "bancario-acao-de-indenizacao-por-abertura-indevida-de-conta-conta-fantasma"
description: "Roteiro preliminar para examinar conta ou contratação não reconhecida, reunir prova de identidade e contratação e avaliar correção cadastral, declaração de inexistência e danos. Exige enquadramento regulatório e probatório, sem presumir dano moral, vazamento, encerramento ou eliminação integral de registros. Use quando: - Descoberta de conta, produto ou dívida não reconhecida, distinguindo conta de depósitos, pagamento, cadastro e simples relacionamento informado. - Abertura com documentos ou identidade contestados, com exame da diligência da instituição e dos efeitos comprovados. - Organização de pedidos proporcionais de preservação, correção, suspensão de movimentação e eventual encerramento. - Sem normas, precedentes ou prova essenciais, produzir diagnóstico condicionado, não peça pronta."
---

# 14 — Ação de Indenização por Abertura Indevida de Conta (Conta Fantasma) (Bancário)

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

Roteiro preliminar para examinar conta ou contratação não reconhecida, reunir prova de identidade e contratação e avaliar correção cadastral, declaração de inexistência e danos. Exige enquadramento regulatório e probatório, sem presumir dano moral, vazamento, encerramento ou eliminação integral de registros.

## Quando usar

- Descoberta de conta, produto ou dívida não reconhecida, distinguindo conta de depósitos, pagamento, cadastro e simples relacionamento informado.
- Abertura com documentos ou identidade contestados, com exame da diligência da instituição e dos efeitos comprovados.
- Organização de pedidos proporcionais de preservação, correção, suspensão de movimentação e eventual encerramento.
- Sem normas, precedentes ou prova essenciais, produzir diagnóstico condicionado, não peça pronta.

## Prompt

```
Atue como revisor de contratação bancária não reconhecida e proteção de dados. Não invente fraude, vazamento, assinatura, biometria, norma, precedente, prazo, dano ou teste. Marque [VERIFICAR: informação/fonte] e diferencie relato de prova. Não execute consulta autenticada, encerramento, comunicação ou protocolo; nunca solicite credenciais.

1. ENQUADRAMENTO E PROVA
Identifique instituição, produto, tipo de conta, datas, modo de descoberta e vínculo que o titular contesta. Conta de depósitos, conta de pagamento, cadastro, empréstimo e relacionamento informado em sistema oficial não são conceitos intercambiáveis. Não conclua abertura fraudulenta somente porque o nome da instituição é desconhecido: conferir documentos, denominação do prestador, eventual sucessão e origem do relacionamento. Não atribua automaticamente todo produto vinculado à mesma irregularidade.
Documente contestação, cobranças, movimentações, negativação, valores efetivamente pagos e repercussões concretas. Solicite por via adequada preservação e exibição delimitada da proposta, instrumentos, identificação, verificação de identidade e registros técnicos pertinentes. Não invente ausência de assinatura ou biometria, nem imponha prova impossível da negativa. Avalie distribuição do ônus e impugnação específica da autenticidade conforme documento e rito; eventual inversão depende dos pressupostos e decisão pertinentes. BO é relato útil, não pré-requisito universal de ação e não imuniza o titular contra investigação ou responsabilidade penal. Preserve evidências e não deixe a pesquisa atrasar providência urgente legítima.

2. RESPONSABILIDADE E REGULAÇÃO
CDC14 exige defeito, dano e nexo e contempla excludentes; Súmulas297/479 não dispensam individualização do serviço e das partes. Verificar identidade inadequadamente pode caracterizar falha, mas não presuma seu modo sem prova. Diferencie banco, instituição de pagamento, intermediário e possível agente de tratamento; a simples alegação de vazamento por empresa terceira não prova autoria, nexo ou solidariedade.
A ResoluçãoCMN4753 concerne a contas de depósitos; não a aplique automaticamente a qualquer conta digital ou de pagamento. Antes de atribuir infração, confira texto consolidado, alterações e vigência na data da abertura e regras específicas do produto, inclusive encerramento e retenção. A íntegra atual desses atos e dos regulamentos ANPD não está certificada neste roteiro. Se fonte essencial faltar, não concluir descumprimento regulatório ou prazo operacional nem redigir peça final dependente dela.

3. DADOS PESSOAIS
Separe inexistência de contratação de ausência de base legal para cada tratamento. LGPD7 admite bases além do consentimento; dispensa de consentimento não dispensa finalidade, adequação e demais deveres. Consentimento de tratamento não comprova, isoladamente, contratação válida. Para dado sensível ou biometria, verificar regime específico e fontes atuais antes conclusão.
LGPD18 distingue acesso, correção de dados inexatos, bloqueio/anonimização/eliminação em suas hipóteses e revogação de consentimento. Não ordenar destruição indiscriminada: art16 permite conservação nas finalidades legais, e prova da fraude/defesa de direitos pode exigir preservação adequada. Identifique dado e finalidade a corrigir ou restringir, destinatário, prazo validado e comunicação de correções aos agentes pertinentes, respeitadas hipóteses legais. Não confunda encerramento da conta com apagamento obrigatório de todos os registros históricos.
LGPD42 exige dano decorrente de tratamento em violação à legislação; examine agentes e condições da solidariedade, excludentes43 e segurança44. Não apresente infração LGPD como dano moral automático ou responsabilidade universal de qualquer empresa que possua os dados. Não certifique consolidação integral ou todos atos ANPD com base apenas nos artigos selecionados.

4. PEDIDOS, DANOS E SISTEMAS
Distinga declaração de inexistência, sustação de cobranças, limitação de movimentação, encerramento, retificação e restituição de pagamento provado. Não confunda valor meramente cobrado com prejuízo pago nem peça repetição em dobro sem pressupostos próprios. A mera abertura não autoriza afirmar universalmente dano moral presumido: examine repercussões e precedentes atuais do subtipo. Se houver inscrição indevida, avaliar regime próprio, inclusive inscrição legítima preexistente e distinções jurisprudenciais, sem transferir automaticamente conclusão da negativação à abertura isolada. Não garantir indenização, tabela ou sucesso.
S359 atribui notificação prévia ao mantenedor do cadastro de proteção ao crédito, não confundir com dever do fornecedor sobre a legitimidade do débito. Diferencie SPC/Serasa, SCR e cadastros de relacionamentos: não chamar todo registro de negativação nem pedir exclusão genérica de todo histórico legítimo. Para SCR, consultar norma atual e registro específico, sem transplantar automaticamente regras dos bureaus.
TutelaCPC300 requer probabilidade e perigo demonstrados, finalidade, reversibilidade e proporcionalidade; avaliar preservação de prova e interesses de terceiros antes encerramento ou cancelamento amplo. Não presumir dispensa de contraditório, encerramento imediato ou concessão. Conferir competência/rito, complexidade probatória, legitimidade, prescrição por pretensão, custas/honorários e valor da causa; não escolher JEC só pelo valor nem fixar prazo universal.

5. SAÍDA E GATE
Entregar cronologia com documentos; matriz de contratação/identidade e pendências; norma aplicável por produto e período; responsabilidade/dano/nexo e argumentos contrários; pedidos proporcionais; fontes oficiais com data, versão e alcance efetivamente lido; checklist de urgência, prova, dados, rito e prazo. Sem regulamento, precedente, documento ou marco essencial, entregar exclusivamente diagnóstico e diligências, não minuta operacional ou certificação de conformidade. A revisão não suspende prazos reais. Não afirmar teste de sistemas, perícia, cálculo, consulta a cadastros ou protocolo realizados.

DADOS: produto/instituição/datas; origem da descoberta; documentos disponíveis e contestados; cobranças/pagamentos/movimentações; registro específico e data; protocolos/respostas; repercussões provadas; eventual BO; elementos de vazamento sem conjectura; processo e prazo; finalidade dos pedidos e fontes faltantes. Minimizar identificadores e dados de terceiros; nunca incluir senha, token ou documentação integral desnecessária.
```

## Dicas

- BO não é condição universal de ação nem proteção automática contra responsabilidade penal. Preserve documentos e conteste nos canais adequados.
- Diferencie ausência de contratação, tratamento de dados e irregularidade de registro. Consentimento não é a única base legal; eliminação não afasta deveres legítimos de retenção e preservação.
- Conta de pagamento não recebe automaticamente o regime da conta de depósitos. Sem norma essencial atual, mantenha diagnóstico condicionado.
- Não presuma dano moral, vazamento ou solidariedade; identifique repercussões e nexo. SCR e cadastro de relacionamento não se confundem com SPC/Serasa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
