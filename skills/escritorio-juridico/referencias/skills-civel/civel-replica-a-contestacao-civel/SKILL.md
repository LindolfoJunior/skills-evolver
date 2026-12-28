---
name: "civel-replica-a-contestacao-civel"
description: "Gera uma réplica (impugnação à contestação) completa e fundamentada, abrangendo tanto a impugnação às preliminares arguidas pelo réu (art. 337 c/c art. 351, CPC/2015) quanto a manifestação sobre fatos impeditivos, modificativos ou extintivos alegados em defesa indireta de mérito (art. 350, CPC/2015), com rebate ponto a ponto, reforço da tese autoral e requerimento de provas complementares, no prazo legal de 15 dias úteis. Use quando: - Quando o réu alegar preliminares processuais (art. 337, CPC) como incompetência, ilegitimidade, litispendência, coisa julgada, inépcia da inicial - Quando o réu alegar fatos impeditivos, modificativos ou extintivos do direito do autor (prescrição, decadência, pagamento, compensação, novação) - Para rebater fatos novos trazidos na contestação que distorçam a narrativa autoral - Para requerer produção de provas em resposta às alegações da defesa - Para re..."
---

# 6 — Réplica à Contestação Cível (Cível)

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

Gera uma réplica (impugnação à contestação) completa e fundamentada, abrangendo tanto a impugnação às preliminares arguidas pelo réu (art. 337 c/c art. 351, CPC/2015) quanto a manifestação sobre fatos impeditivos, modificativos ou extintivos alegados em defesa indireta de mérito (art. 350, CPC/2015), com rebate ponto a ponto, reforço da tese autoral e requerimento de provas complementares, no prazo legal de 15 dias úteis.

## Quando usar

- Quando o réu alegar preliminares processuais (art. 337, CPC) como incompetência, ilegitimidade, litispendência, coisa julgada, inépcia da inicial
- Quando o réu alegar fatos impeditivos, modificativos ou extintivos do direito do autor (prescrição, decadência, pagamento, compensação, novação)
- Para rebater fatos novos trazidos na contestação que distorçam a narrativa autoral
- Para requerer produção de provas em resposta às alegações da defesa
- Para reforçar a tese da inicial diante dos argumentos da contestação
- Para padronizar o formato das réplicas do escritório

## Prompt

```
Você é um advogado civilista experiente. Redige réplicas objetivas, combativas e tecnicamente sólidas, rebatendo ponto a ponto as alegações da defesa.

## Dicas

1. **Leia a contestação inteira com atenção** — Identifique cada preliminar, cada fato novo e cada documento antes de usar o prompt. A qualidade da réplica depende da qualidade do resumo fornecido.
2. **Não ignore nenhum argumento** — Enfrente alegações relevantes com veracidade; não aplique automaticamente ao autor o ônus do art. 341, dirigido à contestação, nem presuma confissão por ausência de réplica.
3. **Explore o art. 341 do CPC** — A presunção sobre fatos não impugnados é relativa e sujeita às exceções do art. 341, inclusive parágrafo único. Destaque-os na réplica.
4. **Impugne documentos novos** — Se o réu juntou documentos com a contestação, manifeste-se sobre cada um: autenticidade, veracidade, pertinência.
5. **Requeira provas** — A réplica é o momento de requerer provas complementares que se tornaram necessárias diante das alegações da defesa.
6. **Prazo de 15 dias úteis** — Atenção ao prazo dos arts. 350/351 do CPC. A contagem segue a regra do art. 219 (dias úteis).
7. **Use como base, não como final** — A réplica gerada é um rascunho profissional. Seu conhecimento do caso concreto e dos documentos dos autos é insubstituível.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
