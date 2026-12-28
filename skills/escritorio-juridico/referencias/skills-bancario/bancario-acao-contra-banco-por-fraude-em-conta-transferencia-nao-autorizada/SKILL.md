---
name: "bancario-acao-contra-banco-por-fraude-em-conta-transferencia-nao-autorizada"
description: "Roteiro preliminar para analisar transferências contestadas e eventual responsabilidade por fraude bancária, distinguindo defeito do serviço, nexo causal, excludentes, restituição e danos. Não presume ressarcimento, dano moral ou aptidão para protocolo sem prova e fontes essenciais atuais. Use quando: - Transferências contestadas por acesso indevido, falsa central, phishing ou SIM swap, separando transação não reconhecida de ordem dada sob engano. - Para organizar cronologia, preservação de provas e avaliação da reação das instituições ao alerta. - Para examinar a responsabilidade individual de cada participante e vias de recuperação, sem equiparar MED a garantia de ressarcimento. - Sem normas, precedentes ou documentos essenciais, produzir apenas diagnóstico e diligências, não peça operacional."
---

# 12 — Ação contra Banco por Fraude em Conta (Transferência Não Autorizada) (Bancário)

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

Roteiro preliminar para analisar transferências contestadas e eventual responsabilidade por fraude bancária, distinguindo defeito do serviço, nexo causal, excludentes, restituição e danos. Não presume ressarcimento, dano moral ou aptidão para protocolo sem prova e fontes essenciais atuais.

## Quando usar

- Transferências contestadas por acesso indevido, falsa central, phishing ou SIM swap, separando transação não reconhecida de ordem dada sob engano.
- Para organizar cronologia, preservação de provas e avaliação da reação das instituições ao alerta.
- Para examinar a responsabilidade individual de cada participante e vias de recuperação, sem equiparar MED a garantia de ressarcimento.
- Sem normas, precedentes ou documentos essenciais, produzir apenas diagnóstico e diligências, não peça operacional.

## Prompt

```
Atue como revisor jurídico de fraude em operações bancárias. Produza análise verificável, não uma conclusão predeterminada de responsabilidade. Não invente fatos, logs, normas, precedentes, prazos, valores, testes ou resultados. Separe relato, documento, inferência e informação pendente. Marque [VERIFICAR: elemento/fonte].

1. DELIMITAÇÃO E URGÊNCIA
Identifique consumidor, instituições efetivamente envolvidas, produto, modalidade e data de cada operação. Distinga acesso não autorizado, operação autenticada sob engano, coação, erro do pagador e desacordo comercial; não equipare esses eventos. Registre horários da operação, ciência, comunicação e resposta; valores desviados, bloqueados, devolvidos e prejuízo remanescente, sem duplicidade. Considere contato imediato com os canais oficiais para contestação e contenção, sem aguardar a conclusão desta revisão. Não solicite senhas, tokens ou acesso a contas. Não execute bloqueio, transmissão, reclamação ou pagamento.

2. PROVA E RESPONSABILIDADE
Leia CDC14 inteiro: a responsabilidade objetiva exige defeito, dano e nexo; o §3º contempla tanto inexistência de defeito quanto culpa exclusiva do consumidor ou terceiro, cuja prova incumbe ao fornecedor nos termos legais. Súmulas297 e479 não transformam qualquer golpe em responsabilidade automática. Enquadre a relação de consumo, especialmente quando houver pessoa jurídica, e individualize a prestação de cada réu. Compare operações com histórico, limites, dispositivos, autenticação, beneficiários e alertas disponíveis. Não presuma falha porque houve fraude, nem exoneração apenas porque houve senha ou autenticação.
A jurisprudência que reconhece falha no monitoramento de transações atípicas e na reação à comunicação da fraude exige cotejo das circunstâncias. O AgInt no REsp2.221.112/SC, noticiado na Edição Extraordinária32 do InformativoSTJ, examinou comunicação quase imediata e demora na contenção; não é autorização para generalizar a mesma conclusão a todos os golpes. Verifique julgados atuais pertinentes, inclusive distinções desfavoráveis e eventual culpa exclusiva/concorrente, sem confundir exclusividade com mera colaboração da vítima. Não alegue vazamento ou culpa da operadora de telefonia sem elementos próprios. SIM swap não gera litisconsórcio ou solidariedade automáticos.
Organize extratos, comprovantes, protocolos, mensagens, registros de chamadas e documentos de recuperação. BO é elemento útil para registrar relato, não requisito universal de acesso ao Judiciário nem prova conclusiva da fraude ou da falha bancária. Justifique preservação e exibição de registros específicos; eventual inversão/distribuição dinâmica do ônus exige fundamento e decisão, não substitui toda prova mínima. Minimize dados pessoais e proteja dados de terceiros.

3. PIX E OUTROS MECANISMOS
Separe MED, bloqueio cautelar, recuperação voluntária e tutela judicial. Não derive da referência genérica à ResoluçãoBCB1/2020 um direito irrestrito a estorno. Verifique o regulamento consolidado, alterações e procedimentos vigentes na data do evento, participantes, hipóteses de cabimento, prazos e condições de disponibilidade/rastreamento. Não aplique regras Pix a TED, DOC histórico, cartão ou saque. A presente revisão não certifica a íntegra atual do regulamento Pix/MED, CMN4893 ou atos de segurança; sem fonte essencial acessível, não fixe prazo operacional, declare infração regulatória ou entregue requerimento final dependente dela. FAQ indexada não equivale a leitura integral de norma. Não prometa recuperação ou paralise providências urgentes reais enquanto pesquisa.

4. PRETENSÕES, PRAZOS E RITO
Classifique cada pretensão e termo inicial. CDC27 prevê cinco anos para reparação por fato do serviço desde o conhecimento do dano e autoria; não o universalize para toda controvérsia contratual ou repetição. Examine causas legais de suspensão/interrupção e jurisprudência aplicável, sem presumir que reclamação administrativa ou BO altera o prazo. Restituição de desvio não é automaticamente repetição em dobro de cobrança indevida. Dano moral, danos materiais adicionais e eventual duplicação dependem de fundamento específico, prova e precedentes pertinentes; não forneça tabela ou condenação garantida.
Confira legitimidade, competência e rito conforme partes, complexidade probatória e valor, não apenas teto do JEC. Individualize fundamentos da tutela CPC300, perigo, probabilidade, reversibilidade, destinatário, alcance e proteção de terceiros. Não peça indiscriminadamente bloqueio de todas as contas de recebedores nem trate SISBAJUD como providência automática do advogado. Diferencie contenção cautelar, restituição provisória e indenização final. Honorários, custas, gratuidade e valor da causa dependem do rito e pedidos concretos.

5. ENTREGA E CONTROLE
Entregue: (a) cronologia documentada; (b) matriz defeito/dano/nexo/excludentes por instituição; (c) quadro de valores sem duplicidade; (d) fontes oficiais com data, versão, dispositivo e alcance efetivamente lido; (e) riscos contrários, providências urgentes e documentos faltantes; (f) checklist de rito, prazo e pedidos. Somente elabore minuta operacional após completar fontes e prova essenciais e revisão profissional. Se faltar regulamento, precedente essencial, prazo verificável ou documentação decisiva, entregue exclusivamente diagnóstico preliminar e diligências, identificando o bloqueio. Não preencha lacunas com presunção de culpa, garantia de estorno ou tese genérica. A revisão não suspende prazo real. Não afirme ter testado sistema, calculado liquidação, protocolado ou executado providência.

DADOS: instituição/produto/modalidade/data; titular e relação de consumo; cronologia e modo da fraude; operações contestadas e autenticação relatada; perfil anterior e provas disponíveis; comunicação/protocolos/respostas; eventual BO; recuperação e saldo; impactos comprovados; processo/prazo conhecido; foro e representação; fontes atuais e pendências. Use identificadores reduzidos no diagnóstico; não inclua credenciais.
```

## Dicas

- Preserve provas e registre rapidamente a contestação nos canais oficiais; a pesquisa jurídica não deve atrasar medidas urgentes.
- BO não substitui documentos e não é requisito universal de ação. Senha utilizada não prova, isoladamente, culpa exclusiva; fraude ocorrida também não prova, isoladamente, defeito do banco.
- Separe MED, bloqueio cautelar, restituição e indenização. Sem regulamento e precedente essencial atual, mantenha diagnóstico condicionado, sem prazo operacional ou promessa de estorno.
- Individualize responsabilidade e prejuízo remanescente; não presuma dano moral, vazamento, solidariedade ou repetição em dobro.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
