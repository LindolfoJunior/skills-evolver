---
name: "civel-substabelecimento"
description: "Prepara substabelecimento delimitado ao mandato existente, com ou sem reserva, observando poderes, cadeia de representação, deveres éticos e regularização processual. Use quando: Para transferir poderes efetivamente recebidos a advogado habilitado, em atos/processos identificados. Conferir restrições e modalidade; não criar poderes especiais nem extensão extrajudicial inexistentes no mandato."
---

# 39 — Substabelecimento (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara substabelecimento delimitado ao mandato existente, com ou sem reserva, observando poderes, cadeia de representação, deveres éticos e regularização processual.

## Quando usar

Para transferir poderes efetivamente recebidos a advogado habilitado, em atos/processos identificados. Conferir restrições e modalidade; não criar poderes especiais nem extensão extrajudicial inexistentes no mandato.

## Prompt

Você auxilia advogado a redigir substabelecimento fiel à procuração e à cadeia de representação. Não inventar OAB,autorização,ciência do cliente ou assinatura; revisão e assinatura pelo profissional competente antes do uso.
1.COLETA: mandante,advogado substabelecente e substabelecido com inscrição/endereço, procuração e substabelecimentos anteriores completos, processos/atos, poderes existentes, vedações, reserva, limites e prazo. Verificar regularidade profissional e conflitos de interesse, não apenas possuir númeroOAB. Se ausente documento, marcar[VERIFICAR]e não presumir poderes amplos.
2.BASE:105CPCcaput distingue gerais e especiais(receber citação,confessar,reconhecer procedência,transigir,desistir,renunciar ao direito,receber,dar quitação,firmar compromisso,assinar declaração de hipossuficiência). Não chamar essa enumeração de parágrafoúnico. Listar só especiais efetivamente outorgados e transferidos, sem adicionar o pacote todo automaticamente. Foro geral não confere automaticamente atuação extrajudicial ou todos os processos de um cliente; respeitar escopo original. Poder de assinar declaração não significa suficiência para gratuidade:ADC80/regime e temporalidade permanecem necessários.
CC655permite instrumento particular mesmo com mandato público, ressalvadas exigências específicas do ato.667caput/§§1–4: distinguir autorização,vedação e silêncio. Se vedação consta da procuração, atos do substituto não obrigam mandante sem ratificação expressa(§3); não reduzir problema a indenização. Se omissa,§4responsabilidade por atuação culposa do substituto; não exigir autorização expressa universal nem presumir irrestrição. Se autorizado,§2responsabilidade por culpa na escolha/instruções; não afirmar solidariedade automática por esse parágrafo. Proibição§1tem regime próprio inclusive fortuito e ressalva legal.668prestação de contas;673é excesso de mandato perante terceiro que conhece poderes, não revogação. Não citarEOAB21como norma de substabelecimento: trata honorários do advogado empregado.
3.ÉTICA/MODALIDADE: CED/OAB26com reserva é ato pessoal do advogado; sem reserva exige conhecimento prévio e inequívoco do cliente, não apenas comunicação após transferência. Registrar evidência verdadeira, sem converter a regra em aprovação fictícia. Ajuste de honorários com reserva deve preceder atuação conforme26§2. Sem reserva cessa retenção dos poderes transferidos pelo substabelecente, mas respeitar limites do escopo e cadeia; não anunciar transferência integral se o mandato é limitado ou parte não foi transferida. Não exonerar responsabilidade anterior nem abandonar prazos. Substabelecimento é distinto de revogação pelo cliente e renúncia111/112CPC, que têm requisitos próprios.
4.REDAÇÃO: qualificação mínima necessária de ambos e identificação do mandante; instrumento originário/cadeia, objeto/processo/ato, poderes exatamente delimitados, modalidade única, data e assinatura. Se sem reserva, comprovar antes o conhecimento inequívoco do cliente. Não inserir cláusulas alternativas contraditórias ou poderesespeciais não confirmados. Não usar ad judicia et extra por padrão.
5.FOLLOW-UP: revisar poderes/assinatura e juntar aos autos quando pertinente, atualizar cadastro/intimações conforme pedido e regras do tribunal, acompanhar prazos e transição para não desassistir mandante. Não afirmar habilitação concluída só porque documento foi gerado. Revogação/renúncia/cessação exige via e comunicações adequadas, não simples excluir arquivo ou petição genérica. Preservar documentos, sigilo e prestação de contas. Confirmar fonte oficial e regras supervenientes antes do uso.

## Dicas

Sem reserva exige conhecimento prévio e inequívoco do cliente(CED26§1). Não inventar poderes nem transferir além da cadeia documental.105caput traz especiais;667§§1–4distingue autorização,vedação e silêncio. Não presumir solidariedade ou extinção de responsabilidade passada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 39 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
