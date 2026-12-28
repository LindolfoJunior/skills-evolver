---
name: "digital-acao-de-indenizacao-por-estelionato-digital-pix-fraudado-e-phishing"
description: "Prepara minuta cível sobre prejuízo por fraude envolvendo Pix, distinguindo participantes, defeito do serviço, nexo, excludentes e eventual reparação. Trata MED como procedimento próprio, sem garantir devolução ou presumir responsabilidade de qualquer banco. Use quando: Para avaliar providências e ação após transferência Pix relacionada a golpe, distinguindo operação não reconhecida, realizada sob engano ou coação e mero desacordo comercial. Examinar comunicação, resposta e mecanismos de segurança sem culpabilizar a vítima ou antecipar responsabilidade."
---

# 100010 — Ação de Indenização por Estelionato Digital — PIX Fraudado e Phishing (Digital/LGPD)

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

Prepara minuta cível sobre prejuízo por fraude envolvendo Pix, distinguindo participantes, defeito do serviço, nexo, excludentes e eventual reparação. Trata MED como procedimento próprio, sem garantir devolução ou presumir responsabilidade de qualquer banco.

## Quando usar

Para avaliar providências e ação após transferência Pix relacionada a golpe, distinguindo operação não reconhecida, realizada sob engano ou coação e mero desacordo comercial. Examinar comunicação, resposta e mecanismos de segurança sem culpabilizar a vítima ou antecipar responsabilidade.

## Prompt

```
Auxilie advogado a preparar minuta cível revisável sobre fraude envolvendo Pix. Não envie comunicação, registre ocorrência, acione MED ou protocole. Não invente falhas, normas, operações, laudos ou precedentes. Marque [VERIFICAR] e não converta hipótese em fato. Nunca peça senha, token, chave de recuperação ou extrato integral desnecessário no chat.

1. URGÊNCIA E FATOS
Organize cronologia, modo do golpe, transações e identificadores, valores, participantes e comunicação documentada. Diferencie operação desconhecida, indução a transferir, coação, falha operacional e desacordo comercial. Preserve evidências por canal seguro e oriente contato imediato com a instituição por canal oficial/contestação no aplicativo quando pertinente; não adie por falta de BO ou ata. BO pode auxiliar a apuração, mas não é requisito universal prévio para pedir MED ou ajuizar. Não suponha protocolos ou documentos já existentes.

2. MED E OUTRAS PROVIDÊNCIAS
Confira Regulamento Pix e manuais oficiais na versão vigente à operação e ao pedido, inclusive transições. Manual de experiência do usuário versão7.3 prevê contestação por golpe/fraude/crime dentro de80dias da transação, com acompanhamento e documentação complementar; não confunda esse prazo com prescrição cível ou prazo para contestar uma devolução. Verifique enquadramento e regras especiais antes de aplicá-lo. Não transplante versão7.4 anunciada para vigência01/03/2027 a fatos anteriores.
O procedimento não garante recuperação integral: análise e disponibilidade de recursos condicionam a devolução. Não o use para simples arrependimento, destinatário errado ou desacordo comercial sem fraude. Distinga Pix Automático e suas hipóteses específicas, sem generalizar prazo de24h a todo golpe. Registre o que a instituição fez ou deixou de fazer e o fundamento aplicável, sem declarar violação só por resultado negativo. MED não é ordem judicial de bloqueio nem chargeback irrestrito; medidas judiciais têm fundamento, requisitos, destinatários e alcance próprios. Se a fonte vigente não estiver disponível, sinalize pendência e não invente prazo operacional.

3. RESPONSABILIDADE E PROVA
Identifique a instituição pagadora, recebedora e outros agentes, papel concreto, relação com o autor e fundamento de legitimidade de cada réu. Não responsabilize todos pelo simples trânsito do dinheiro. Distinga instituição financeira e de pagamento; confira o âmbito de cada resolução antes de citar CMN4893/2021 ou outra norma como aplicável a todos.
CDC14 é referência para fato do serviço; art12 não deve ser rotulado genericamente como fato do serviço. Examine incidência do CDC, inclusive pessoa jurídica/equiparação quando pertinente. Súmula479/STJ trata de fortuito interno no âmbito de operações bancárias, não torna toda fraude eletrônica indenizável. Analise defeito, nexo e excludentes do art14§3º à luz da prova, sem afirmar culpa exclusiva ou afastá-la automaticamente por haver engenharia social.
Compare transações com perfil, horários, sequência, destinatários, dispositivos, limites e alertas, inclusive empréstimos atípicos, quando documentados. Não invente obrigação universal de dupla autenticação para determinado valor; cite norma/contrato efetivamente incidente. Autenticação ou senha não prova sozinha serviço adequado; fraude tampouco prova por si só falha bancária. Anulação de negócio por dolo não gera automaticamente responsabilidade de instituição que dele não participou.
Preserve e requeira prova proporcional: registros relevantes, alertas, histórico e tratamento da contestação, com período, objeto, detentor e sigilo. Inversão ou distribuição dinâmica do ônus exige fundamento e decisão cabível, não dispensa toda prova inicial. Perícia deve esclarecer questões abertas, não confirmar conclusão previamente afirmada. Print/ata/hash não garantem autenticidade nem são exigências universais.

4. PRETENSÕES E RITO
Danos materiais: apure prejuízo líquido, devoluções parciais, recuperações e outras compensações para evitar duplicidade. Dano moral exige fundamento concreto e contexto; não decorre automaticamente do golpe ou de contato ao banco. Evite tabela ou mínimo garantido. Juros e correção dependem da natureza da obrigação, marcos e lei temporalmente aplicável, inclusive Lei14905/2024; Súmula54 não impõe termo do evento em toda relação contratual. Não cumule índices incompatíveis.
Tutela CPC300 depende de probabilidade, perigo e reversibilidade; delimite medida tecnicamente executável, valor e destinatário, protegendo terceiros. Não peça estorno via MED como se o juiz pudesse garantir saldo disponível. Multa coercitiva, exibição e bloqueio exigem fundamento próprio, não são pedidos automáticos.
Defina competência e rito por partes, objeto, valor e admissibilidade, não apenas teto do JEC. Examine custas/honorários conforme estágio, inclusive exceções legais como má-fé e recurso no sistema dos juizados. Gratuidade exige análise e suporte, não concessão automática.

5. MINUTA
Produza endereçamento/partes conferidos, fatos sustentados, fundamentos individualizados, pedidos condicionados ao suporte, valor da causa e provas existentes. Liste pendências e fontes oficiais realmente consultadas, distinguindo informativo/notícia de acórdão integral. Não afirme que todos precedentes convergem sem cotejo. Revisão humana antes de uso; nenhuma garantia de devolução ou condenação.

DADOS: datas e valores; modalidade do golpe; instituições e respectivos papéis; identificadores com acesso restrito; perfil e alertas documentados; comunicação/MED e resposta; valores recuperados; prejuízos e urgência; documentos existentes; domicílios e partes; objetivo. Não inserir credenciais ou dados financeiros completos.
```

## Dicas

1. Contate a instituição por canal oficial rapidamente; não espere BO para a primeira contestação.
2. MED é procedimento condicionado, não garantia de reembolso nem bloqueio judicial.
3. Compare regras e versões aplicáveis;80dias de solicitação não são prescrição da ação.
4. Analise falha e nexo de cada instituição; engenharia social não resolve automaticamente a responsabilidade.
5. Deduzir recuperações evita cobrança duplicada. Dano moral, tutela e inversão do ônus têm requisitos próprios.
6. Preserve sigilo e não envie senhas, tokens ou extratos desnecessários.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
