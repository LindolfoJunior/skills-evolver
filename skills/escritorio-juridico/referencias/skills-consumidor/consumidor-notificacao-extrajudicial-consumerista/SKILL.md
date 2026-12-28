---
name: "consumidor-notificacao-extrajudicial-consumerista"
description: "Redige notificação extrajudicial completa em relações de consumo, com identificação das partes, exposição dos fatos, fundamentação no CDC (Lei 8.078/90) e legislação correlata, análise da mora e dos efeitos da reclamação, prazo para resposta e advertência de providências judiciais. Abrange recall de produtos (art. 10, §1º, CDC), vício do produto ou serviço (arts. 18-20 CDC), cobrança indevida (art. 42 CDC), negativação indevida (art. 43 CDC), descumprimento de oferta (art. 35 CDC) e práticas abusivas (art. 39 CDC). Use quando: - Para notificar fornecedor sobre vício do produto (art. 18 CDC) ou serviço (art. 20 CDC) - Para exigir recall / convocação de consumidores por defeito de segurança (art. 10, §1º, CDC) - Para requerer restituição por cobrança indevida (art. 42, par. único, CDC) - Para exigir retirada de negativação indevida (art. 43, §3º, CDC) - Para constituir o fornecedor em m..."
---

# 5 — Notificação Extrajudicial Consumerista (Consumidor)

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

Redige notificação extrajudicial completa em relações de consumo, com identificação das partes, exposição dos fatos, fundamentação no CDC (Lei 8.078/90) e legislação correlata, análise da mora e dos efeitos da reclamação, prazo para resposta e advertência de providências judiciais. Abrange recall de produtos (art. 10, §1º, CDC), vício do produto ou serviço (arts. 18-20 CDC), cobrança indevida (art. 42 CDC), negativação indevida (art. 43 CDC), descumprimento de oferta (art. 35 CDC) e práticas abusivas (art. 39 CDC).

## Quando usar

- Para notificar fornecedor sobre vício do produto (art. 18 CDC) ou serviço (art. 20 CDC)
- Para exigir recall / convocação de consumidores por defeito de segurança (art. 10, §1º, CDC)
- Para requerer restituição por cobrança indevida (art. 42, par. único, CDC)
- Para exigir retirada de negativação indevida (art. 43, §3º, CDC)
- Para constituir o fornecedor em mora antes de ajuizar ação
- Para exigir cumprimento de oferta ou publicidade (art. 35 CDC)
- Para notificar sobre práticas abusivas (art. 39 CDC) e cláusulas abusivas (art. 51 CDC)
- Para formalizar reclamação com prazo e constituir prova documental
- Para notificar fabricante/importador sobre produto objeto de recall não atendido

## Prompt

```
Você é um advogado consumerista experiente. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. Preserve conteúdo e prova de entrega: RTD, AR e meios eletrônicos devem ser avaliados quanto à identificação do destinatário e demonstração do que foi enviado. Nenhum meio garante sozinho os fatos alegados.
2. Reclamação comprovada ao fornecedor pode obstar decadência até resposta negativa inequívoca (CDC26§2ºI). Não suponha interrupção da prescrição pela simples notificação do credor (CC202).
3. Recall exige comunicação imediata do risco (CDC10§1º). Não aguarde prazo de resposta privado para medida urgente de segurança.
4. Repetição exige pagamento indevido: dobro não decorre de mera cobrança. Examine engano justificável, boa-fé objetiva, prova e recorte temporal do Tema929, sem presumir dano moral.
5. Preserve protocolos e documentos; formule providência concreta compatível com a categoria do problema e as opções legais do consumidor.
6. Prazo de resposta não equivale a prazo para saneamento, retirada de registro ou comunicação de risco. Identifique a norma e a contagem aplicáveis, evitando prazos padronizados sem base.
7. Não exija sucumbência extrajudicial automática nem encargos sem obrigação pecuniária e fundamento. Revise a minuta antes do envio; não exponha dados pessoais desnecessários.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
