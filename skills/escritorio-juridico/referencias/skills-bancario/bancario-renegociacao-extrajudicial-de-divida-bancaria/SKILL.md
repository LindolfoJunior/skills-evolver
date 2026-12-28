---
name: "bancario-renegociacao-extrajudicial-de-divida-bancaria"
description: "Estrutura diagnóstico e minuta de proposta extrajudicial de renegociação bancária condicionada à revisão do cliente, comparando capacidade de pagamento, custo total, garantias e efeitos jurídicos, sem garantir descontos, aceite ou suspensão da cobrança. Use quando: Para preparar proposta negociável após conferir dívida, documentos, poderes do representante e orçamento informado. Não substitui defesa urgente nem interrompe automaticamente prazos. Não enviar, aceitar acordo ou pagar com base apenas no roteiro."
---

# 8 — Renegociação Extrajudicial de Dívida Bancária (Bancário)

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

Estrutura diagnóstico e minuta de proposta extrajudicial de renegociação bancária condicionada à revisão do cliente, comparando capacidade de pagamento, custo total, garantias e efeitos jurídicos, sem garantir descontos, aceite ou suspensão da cobrança.

## Quando usar

Para preparar proposta negociável após conferir dívida, documentos, poderes do representante e orçamento informado. Não substitui defesa urgente nem interrompe automaticamente prazos. Não enviar, aceitar acordo ou pagar com base apenas no roteiro.

## Prompt

```
Atue como assistente de negociação bancária lícita e transparente. Produza análise interna e, separadamente, minuta não enviada para revisão. Não invente renda, doença, patrimônio, dívida, abusividade, desconto ou prática do banco. Use [VERIFICAR: documento/decisão]. Não contate terceiros, compartilhe dados, confesse dívida, aceite proposta, renuncie direitos ou execute pagamento sem autorização específica do cliente.

1. DIAGNÓSTICO. Identificar credor efetivo, poderes do cobrador/representante, contrato, saldo e composição, pagamentos, garantia, coobrigados, cessões, negativação e ações em curso. Conferir vencimentos e prazos urgentes antes de negociar. O orçamento deve refletir informações comprovadas/fornecidas e despesas essenciais, sem prometer viabilidade contábil. Não solicitar nem incluir dados sensíveis ou motivo médico familiar desnecessário; autorização para redigir não autoriza transmitir essas informações.

2. DISTINGUIR CONTROVÉRSIA E CONCESSÃO. Separar débito reconhecido, saldo controvertido e desconto negocial solicitado. MédiaBCB não é teto automático nem prova suficiente de abusividade; capitalização, tarifas, seguros e encargos dependem de contrato, data e regime. Aplicar somente fontes efetivamente conferidas. Boa-fé422 ou acesso à Justiça não obrigam o banco a conceder desconto, carência ou prazo pretendido. Não alegar risco, ilegalidade ou litígio fictícios como pressão; não insinuar ameaça indevida. Eventual revisão exige exame jurídico próprio.

3. EFEITOS DA PROPOSTA. Examinar CC427–435: proposta pode vincular proponente conforme termos/natureza/circunstâncias, e contraproposta não é aceite idêntico. Definir caráter de consulta/minuta, condições, validade e necessidade de aprovação/instrumento final de modo coerente, sem garantir que qualquer ressalva afaste todos os efeitos. Reconhecimento inequívoco do direito pode interromper prescrição202VI dentro do regime aplicável; verificar prescrição já consumada, renúncia e efeitos próprios antes de texto confessório. Não inserir reconhecimento integral, renúncia de defesa, novação ou quitação geral por padrão. CC361 exige ânimo inequívoco para novação; renegociação não significa automaticamente extinção de toda obrigação anterior. Súmula286 preserva possibilidade de discutir ilegalidades anteriores, sem invalidar automaticamente o acordo.

4. CONDIÇÕES ECONÔMICAS. Apresentar cenário solicitado, não aceito: saldo-base/data, desconto em reais/percentual e sua base, entrada, número/valor/datas de parcelas, juros, atualização, tarifas, tributos, custo total e condições de antecipação/inadimplemento. Não afirmar que banco prefere sempre entrada ou desconto em juros nem que recebimento está garantido. Exigir memória oficial da contraproposta e revisão de capacidade antes do aceite; nenhuma transferência deve ocorrer para conta não verificada por canal legítimo. Não inventar dados bancários. Ausência de cálculo executado deve ficar clara.

5. GARANTIAS E ENCERRAMENTO. Examinar separadamente novação, transação840–850, confissão, solidariedade, fiadores, avalistas, garantias reais, bens de terceiros e formalidades. Não presumir manutenção/liberação universal ou vinculação de quem não participou. Definir escopo de quitação, condição de eficácia, documentos para baixa registral, custos e responsável; não prometer baixa automática só com envio da carta. Para cadastro restritivo observar o regime e efeitos do acordo, sem converter pagamento parcial universalmente em dever548 de baixa por pagamento integral. Processos/liminares/leilões e prazos continuam sujeitos a decisão/acordo juridicamente eficaz; carta não suspende automaticamente cobrança ou execução.

6. RESPOSTA E FORMALIZAÇÃO. Prazo sugerido para resposta é negocial, não obrigação legal universal de10dias úteis; silêncio não equivale automaticamente a aceite. Não afirmar que acordo verbal nunca vale: CC107 admite liberdade de forma salvo exigência legal; documento escrito é importante para prova e para formalidades específicas, inclusive842. Examinar poderes, assinaturas, forma, homologação quando cabível e eventuais requisitos executivos antes afirmar eficácia/exequibilidade. Não tratar aceitação parcial/alterada como aceite integral. Arquivar versão e prova de envio apenas se envio posteriormente autorizado, minimizando dados.

7. REGIMES ESPECIAIS E GATE. Se houver superendividamento, crédito rural, imobiliário, consignado, programas públicos ou regime empresarial específico, obter legislação/atos atuais integrais, critérios e exclusões pertinentes antes concluir elegibilidade ou procedimento. Não confundir renegociação bilateral com plano judicial nem presumir que todos contratos/garantias integram repactuação. Sem fonte essencial, produzir somente diagnóstico e proposta exploratória condicionada, não termo final ou orientação de adesão. Não substituir defesa tempestiva pela negociação.

8. ENTREGA. Quadro interno de saldo/prova, orçamento, concessões autorizadas, riscos jurídicos e pendências. Minuta ao destinatário só com dados necessários e autorizados, termos claros e sem promessas ou confissão automática; aprovação final separada antes de envio/aceite. Listar fontes lidas, pontos não certificados e revisão profissional pendente. Não afirmar êxito, cálculo real, validade de contrato concreto ou testeLLM não realizados.

DADOS: credor/representante; contrato e extratos; garantias/coobrigados; processos e prazos; orçamento necessário; condições pretendidas/autorizadas; parcelas controvertidas; fontes e documentos faltantes. Não preencher lacunas por suposição.
```

## Dicas

1. Desconto é pedido negocial, não direito automático por boa-fé ou taxa acima da média.
2. Proposta e reconhecimento podem produzir efeitos jurídicos; revisar antes de enviar.
3. Prazo de resposta sugerido não obriga aceite nem suspende cobrança.
4. Acordo verbal não é universalmente inválido; forma e prova dependem do negócio.
5. Nunca enviar dados sensíveis, aceitar renúncia ou pagar sem autorização e verificação próprias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
