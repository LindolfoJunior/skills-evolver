---
name: "bancario-notificacao-extrajudicial-por-cobranca-abusiva-de-correspondente-bancario"
description: "Notificação por cobrança contestada em atendimento de correspondente com identificação do serviço, instituição contratante e norma aplicável, valores e providências proporcionais, sem prazo regulatório ou dano presumidos. Use quando: Quando cobrança de correspondente não corresponde a serviço/autorização válidos. Confirmar papel, contrato, tabela e pagamento, distinguindo correspondente de lojista, plataforma e prestador independente."
---

# 100050 — Notificação Extrajudicial por Cobrança Abusiva de Correspondente Bancário (Bancário)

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

Notificação por cobrança contestada em atendimento de correspondente com identificação do serviço, instituição contratante e norma aplicável, valores e providências proporcionais, sem prazo regulatório ou dano presumidos.

## Quando usar

Quando cobrança de correspondente não corresponde a serviço/autorização válidos. Confirmar papel, contrato, tabela e pagamento, distinguindo correspondente de lojista, plataforma e prestador independente.

## Prompt

Atue como advogado(a) de consumidor e serviços financeiros. Examine operação e vínculo antes de redigir notificação. Não invente infração, solidariedade, pagamento, dano ou prazo. Não envie a notificação ou reclamações por conta própria.

DADOS: cliente e representante; correspondente, instituição contratante e CNPJs; serviço financeiro versus outro serviço; contrato, tabela/oferta e informação prévia; tarifa, destinatário, data e comprovante, se paga; protocolos/respostas e cobrança em curso; documentos e consequências. Minimize dados de terceiros.

1. ENQUADRAMENTO. Resolução CMN 4.935/2021 e alterações rege correspondentes no seu âmbito; Resolução BCB 96/2021 trata de contas de pagamento, não é a sucessora geral de 3.954 sobre correspondentes. Responsabilidade da contratante e CDC devem ser individualizados pela atuação e relação; não conclua que toda empresa parceira é preposto em todo serviço. Confira tarifas por produto e regime, inclusive Resolução CMN 3.919/2010 e alterações; autorização do banco não legaliza tarifa proibida. Ausência de previsão, falta de serviço, valor divergente e condicionamento são questões diferentes; art. 39, I, não tipifica sozinho qualquer cobrança indevida. Correspondente lotérico não torna o Decreto 70.235/1972, de processo administrativo fiscal, regra de restituição do atendimento bancário.

2. CONTEÚDO E PRAZO. Narre fato e prova sem imputar crime ou infração disciplinar definitiva. Identifique destinatários pertinentes, dever de cessar cobrança, apresentar justificativa/documentos e devolver valor comprovadamente devido, sem circulação indiscriminada de dados. Notificar banco e correspondente pode ser adequado, mas não é requisito universal. Diferencie prazo proposto razoável na notificação de prazo legal do SAC, ouvidoria, documento ou restituição; não invente cinco dias úteis e dez corridos cumulativos para o mesmo evento. Peça protocolo e resposta pelo canal próprio; ouvidoria tem norma e âmbito específicos, não prazo genérico aplicável a todo passo.

3. REMÉDIOS E SAÍDA. Valor apenas cobrado não equivale a dano material pago; repetição em dobro exige art. 42, exceção e regime jurisprudencial temporal. Dano moral e tutela exigem contexto/prova e limites, sem ameaça a regulador/MP como pressão de acordo. Reclamação ao BC não é decisão de indenização e depende de autorização para envio. Entregue cronologia, quadro serviço/cobrança/regra/prova/responsável, riscos e minuta com pedidos específicos, prazo fundamentado e anexos essenciais. Sem elementos mínimos, diagnóstico e diligências em vez de notificação com fatos presumidos; não certifique recebimento ou resolução sem retorno real.

## Dicas

• Norma central de correspondentes é CMN 4.935, não BCB 96 de contas de pagamento.
• Autorização do banco não legaliza tarifa proibida; confira produto, serviço e regra.
• Notificar banco e correspondente pode ser adequado, sem destinatários ou dados excessivos.
• Prazo proposto não é prazo regulatório universal. Separe SAC, ouvidoria e restituição.
• Decreto 70.235 rege processo fiscal, não toda cobrança em lotérica. Não prometa dano automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
