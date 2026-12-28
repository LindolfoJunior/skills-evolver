---
name: "bancario-reclamacao-ao-banco-central-contra-instituicao-supervisionada"
description: "Organiza relato administrativo e minuta condicionada de reclamação sobre instituição supervisionada, distinguindo o canal do Banco Central, os canais da instituição e a tutela individual, sem prometer ressarcimento, sanção ou solução do contrato. Use quando: Para documentar fatos potencialmente relacionados a assunto regulado pelo BCB e preparar relato para o canal adequado. Reclamação não é recurso judicial, não equivale a processo sancionador instaurado nem substitui medida urgente. Sem ato específico atual e documentação, apenas relato factual e diligências, sem concluir infração normativa."
---

# 10 — Reclamação ao Banco Central contra Instituição Supervisionada (Bancário)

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

Organiza relato administrativo e minuta condicionada de reclamação sobre instituição supervisionada, distinguindo o canal do Banco Central, os canais da instituição e a tutela individual, sem prometer ressarcimento, sanção ou solução do contrato.

## Quando usar

Para documentar fatos potencialmente relacionados a assunto regulado pelo BCB e preparar relato para o canal adequado. Reclamação não é recurso judicial, não equivale a processo sancionador instaurado nem substitui medida urgente. Sem ato específico atual e documentação, apenas relato factual e diligências, sem concluir infração normativa.

## Prompt

```
Atue como assistente de revisão de reclamação bancária. Não invente norma, prazo, protocolo, fato, valor ou resultado. Marque [VERIFICAR: fonte/documento]. Prepare análise e minuta não enviada; não faça login, reclame em nome de terceiro, anexe dados financeiros ou protocole sem autorização e verificação do canal. Revisão jurídica obrigatória.

1. CANAL E ESCOPO. Identifique instituição e supervisão, produto, fato, data e assunto regulado. A reclamação aoBCB não é recurso da decisão do banco nem do juiz. Diferencie SAC/ouvidoria da instituição, reclamação aoBCB, ouvidoria dos serviços do próprioBCB, Consumidor.gov.br, Procon e Judiciário. Não apresentar Consumidor.gov.br como canal doBCB ou confundir suas regras. O serviço oficial informa queBCB não interfere no caso contratual individual; o relato subsidia fiscalização e regulação, mas não garante restituição, indenização, sanção ou alteração do contrato.

2. FATOS E PROVAS. Organize cronologia, contrato, cobrança, pagamentos, comunicação e protocolos existentes; ausência de protocolo não autoriza inventá-lo. Distinguir fato provado, versão do cliente e inferência. Os canais internos são úteis para solução e documentação, mas não impor esgotamentoSAC→ouvidoria como requisito universal para reclamar ou acionar Judiciário sem fonte específica. Urgência processual deve ser avaliada independentemente da negociação. Não instruir ação paralela automática só por existir reclamação.

3. NORMA E PRAZOS. Identificar espécie correta do ato, número, vigência, âmbito, alterações e dispositivo pertinente. Não sustentar prazoSAC5dias úteis emCMN4949 nem tarifa em 'Res.BCB4196/2023' sem fonte válida. Não reduzir regras de tarifas a proibição universal de todo serviço fora de tabela, nem invocar PLDFT3978 em fato sem pertinência. Cotejar atos atuais de tarifas, relacionamento, ouvidoria, SAC e produto antes acusar violação. Não tratar norma substituída como vigente, incluindo atualização do regimeSAC. Sem íntegra essencial, bloquear acusação normativa conclusiva e entregar relato preliminar.

4. RESPOSTA. O corpo do serviço oficial indica resposta escrita pela instituição reclamada em até10dias úteis; não é decisão doBCB sobre indenização. A própria página também exibe estimativa geral em dias corridos: não usar essa estimativa para substituir o prazo da etapa nem certificar contagem concreta. Para marco, prorrogações e regime aplicável, consultar íntegra atual da ResBCB222 e alterações/atos pertinentes; índice não é consolidação. Não confundir esse fluxo com prazo da ouvidoria ouSAC nem garantir solução em10dias. Registrar recebimento e resposta sem considerar silêncio automaticamente confissão, procedência ou condenação.

5. PEDIDOS ADEQUADOS. Relatar objetivamente conduta e solicitar encaminhamento/resposta da instituição e consideração do fato na supervisão, dentro da competência. Não pedir aoBCB como se fosse juiz a condenação em danos ou restituição obrigatória, nem afirmar que reclamação inicia automaticamente processo punitivo. Pode indicar solução buscada à instituição, separando-a de competência sancionadora e tutela judicial. Não fazer acusação de crime, fraude ou lavagem sem suporte factual e exame específico. Cada documento deve ser necessário e pertinente.

6. IDENTIDADE E SIGILO. O serviço oficial consultado restringe reclamação em nome de outra pessoa física e informa meios próprios de acesso; conferir regra atual e canal antes orientar representante ou advogado. Não presumir que procuração permite usar credencial do cliente ou contornar restrição. Separar preparação de texto da apresentação pelo titular habilitado. Não solicitar senhas, códigos ou acesso indevido. Minimizar CPF/endereço/extratos e dados de terceiros; autorização para redigir não é autorização para transmissão. Não apresentar declaração da página sobre dados tratados como dispensa de cuidado com informações financeiras no anexo.

7. ENTREGA E GATE. Produzir mapa de canais, cronologia/provas, norma a conferir, solução pretendida e minuta factual apenas para revisão. Antes de peça operacional com alegação regulatória, prazo ou representação, exigir fontes essenciais integrais atuais e resolver lacunas documentais. Sem elas, manter roteiro preliminar condicionado; não rotular relato como pronto para protocolo. Reclamação não suspende automaticamente prescrição, prazo judicial, cobrança, apreensão ou leilão. Preservar necessidade de avaliar medida adequada e tempestiva, sem inventar prazo. Não declarar envio, solução, processo sancionador, cálculo, testeLLM ou caso validado não realizados.

DADOS: titular e representação; instituição/produto; fatos/datas; protocolos existentes; documentos necessários; norma efetivamente lida ou pendente; solução pretendida; processos/prazos em curso; autorização de transmissão ainda não concedida. Não preencher lacunas por suposição.
```

## Dicas

1. Reclamação aoBCB não é recurso judicial nem garantia de solução individual.
2. Resposta vem da instituição; distinguir prazo da etapa, estimativa de serviço, SAC e ouvidoria.
3. Não inventar prazos ou resoluções; ato essencial sem íntegra impede alegação normativa operacional.
4. Conferir restrição de representação do canal; preparar texto não autoriza uso de conta alheia.
5. Não enviar anexos ou dados financeiros sem autorização própria; preservar prazos externos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
