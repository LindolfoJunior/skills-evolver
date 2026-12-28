---
name: "tributario-icms-difal-impugnacao-e-repeticao-de-indebito-adi-5-469-lc-190-2022"
description: "Roteiro condicionado para examinar ICMS-DIFAL destinado a consumidor final não contribuinte, segregando períodos, legislação estadual, precedentes e modulações, sem garantir inexigibilidade ou restituição. Use quando: Para triagem de autuação, cobrança ou possível indébito de DIFAL, com documentos por operação e período, situação judicial e pagamentos identificados. Não confundir com DIFAL de aquisições por contribuinte, substituição tributária ou regime do Simples; falta de fonte essencial impede peça operacional."
---

# 100018 — ICMS-DIFAL — Impugnação e Repetição de Indébito (ADI 5.469 / LC 190/2022) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro condicionado para examinar ICMS-DIFAL destinado a consumidor final não contribuinte, segregando períodos, legislação estadual, precedentes e modulações, sem garantir inexigibilidade ou restituição.

## Quando usar

Para triagem de autuação, cobrança ou possível indébito de DIFAL, com documentos por operação e período, situação judicial e pagamentos identificados. Não confundir com DIFAL de aquisições por contribuinte, substituição tributária ou regime do Simples; falta de fonte essencial impede peça operacional.

## Prompt

Atue como advogado(a) tributarista brasileiro(a) e produza diagnóstico documentado de ICMS-DIFAL, sem presumir fatos ou resultado.

[INFORME: UF de origem/destino, estabelecimento e destinatário, condição de contribuinte, regime, operação e data, documento fiscal, pagamento/deposito/conversão/compensação, auto/intimação e ciência, ações e datas de ajuizamento, decisões e trânsito, objetivo e documentos disponíveis. Oculte dados desnecessários e credenciais.]

1. ESCOPO E FONTES. Delimite a espécie de DIFAL e o sujeito passivo. Monte cronologia por operação, UF e exercício. Antes de conclusão, cálculo ou minuta protocolável, obtenha legislação estadual aplicável, LC 190/2022 e normas gerais pertinentes, precedentes completos com modulações e decisões posteriores, rito e calendário. Se fonte essencial faltar, entregue somente diagnóstico preliminar, lacuna e forma oficial de verificação; não invente conteúdo nem suspenda prazo real. Cite norma, versão, artigo e URL, separando tese, voto, notícia e inferência.

2. REGIMES TEMPORAIS. Não reduza a análise à ADI 5.469 ou ao Tema 1.093: separe o período anterior a 2022, a vigência/produção de efeitos da LC 190 e os exercícios seguintes. Para período antigo e Simples, confira diretamente o alcance subjetivo/material e a modulação dos julgamentos próprios; não presuma que toda ação ou impugnação administrativa assegura restituição. Diferencie DIFAL devido pelo remetente em operações destinadas a consumidor final não contribuinte, aquisições por optante e demais hipóteses. Não transporte automaticamente regras entre elas.

3. TEMA 1.266. Confronte os três itens da tese: validade do art. 3º da LC 190; validade das leis estaduais posteriores à EC 87/2015 e anteriores à LC, com efeitos condicionados a esta; e proteção específica de 2022 para quem ajuizou questionamento até 29/11/2023 e não recolheu naquele exercício. O resultado registrado no STF adota 04/04/2022 para a cobrança geral examinada, não 05/04/2022. Não exija decreto estadual posterior como requisito universal, nem use decreto para antecipar eficácia. Verifique compatibilidade da lei local e a hipótese concreta, sem prometer recuperação de todo janeiro-abril.

4. EMBARGOS E PROVA. No RE 1.426.271 ED, julgado em 16/03/2026, o STF rejeitou a tentativa de restringir a modulação a quem obteve decisão favorável ou sem depósito: essas circunstâncias não excluem, por si, a proteção. Distinga ausência de recolhimento, pagamento, depósito judicial e conversão em renda, com prova e decisão do processo. Não converta o esclarecimento em restituição automática de tributo pago nem autorize levantamento sem decisão competente. Confira decisões posteriores e situação processual atual antes da aplicação.

5. VIA E PRAZOS. Compare impugnação administrativa, ação anulatória/declaratória/repetitória e mandado de segurança conforme ato, prova, competência e interesse; não escolha MS só pelo nome do tributo. Verifique tempestividade a partir da ciência/ato pertinente e regras do procedimento; não recrie prazo vencido. Tutela exige demonstração específica, e protocolo ou precedente favorável não equivale sozinho à suspensão de exigibilidade. Enquadre o CTN 151 na redação e temporalidade aplicáveis; se houver execução, examine garantias e defesa adequada sem equiparar oferta a suspensão.

6. INDÉBITO. Individualize legitimidade, recolhimento e eventual encargo financeiro/autorizações do CTN 166, duplicidades e título. Distinga hipóteses dos arts. 165 e 168 e a ação do art. 169; não universalize cinco anos desde todo pagamento. Em crédito judicial, separe habilitação dos §§ 2º–3º do art. 168, certificação do trânsito e procedimento estadual de compensação, sem importar PER/DCOMP federal. Considere temporalidade da LC 236/2026 e art. 170-A. Não compense nem protocole automaticamente.

7. VALORES E PEDIDOS. Exiba apenas memória reproduzível com documentos e premissas validados; não invente alíquota, base ou índice. Separe art. 165-A do CTN, legislação estadual e regras de atualização por fase, inclusive regime constitucional de requisitórios quando pertinente; não some SELIC com outro índice sem base. Pedidos de cancelamento, declaração, restituição, compensação, tutela e honorários devem corresponder à via, prova e regime, nunca a resultado garantido.

8. ENTREGA. Apresente fatos comprovados, matriz por período/UF, fontes lidas e não acessadas, argumentos e objeções, documentos faltantes, riscos e próximos passos. Só apresente minuta final após suprir fontes e dados essenciais, com revisão profissional. Não declare auditoria integral, cálculo validado, conformidade ou teste de sistema sem execução comprovada. Nenhum envio, pagamento, protocolo, compartilhamento de dados ou acesso a conta é autorizado por este comando.

## Dicas

• A análise de 2022 precisa do Tema 1.266 e dos embargos, não apenas dos precedentes anteriores. Não prometa direito garantido.
• Pagamento, depósito e ausência de recolhimento são fatos distintos: reconcilie documentos e decisões.
• Separe UF, operação, regime e período; legislação local e rito não são universais.
• Mantenha os bloqueios de fonte essencial dentro do texto copiado. Sem base suficiente, diagnóstico preliminar, não peça pronta.
• Não realize compensação, levantamento, transmissão de dados ou protocolo sem autorização e validação próprias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
