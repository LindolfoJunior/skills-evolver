---
name: "consumidor-recurso-inominado-apelacao-consumerista"
description: "Redige recurso inominado (Juizado Especial Cível — art. 41 da Lei 9.099/95) ou apelação cível (art. 1.009 do CPC/2015) em ações de Direito do Consumidor, com impugnação específica dos fundamentos da sentença, demonstração de erro de julgamento (error in judicando) ou de procedimento (error in procedendo), fundamentação no CDC, CC, CPC e jurisprudência do STJ, pedido de reforma total ou parcial da decisão. Abrange vícios, defeitos, cobrança indevida, negativação, danos materiais e morais. Use quando: - Para recorrer de sentença desfavorável em ação consumerista no JEC (recurso inominado) - Para recorrer de sentença em Vara Cível (apelação — art. 1.009 CPC) - Para impugnar fixação de dano moral insuficiente ou excessivo - Para contestar improcedência de pedido de restituição em dobro (art. 42, par. único, CDC) - Para reformar sentença que negou inversão do ônus da prova (art. 6º, VIII,..."
---

# 4 — Recurso Inominado / Apelação Consumerista (Consumidor)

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

Redige recurso inominado (Juizado Especial Cível — art. 41 da Lei 9.099/95) ou apelação cível (art. 1.009 do CPC/2015) em ações de Direito do Consumidor, com impugnação específica dos fundamentos da sentença, demonstração de erro de julgamento (error in judicando) ou de procedimento (error in procedendo), fundamentação no CDC, CC, CPC e jurisprudência do STJ, pedido de reforma total ou parcial da decisão. Abrange vícios, defeitos, cobrança indevida, negativação, danos materiais e morais.

## Quando usar

- Para recorrer de sentença desfavorável em ação consumerista no JEC (recurso inominado)
- Para recorrer de sentença em Vara Cível (apelação — art. 1.009 CPC)
- Para impugnar fixação de dano moral insuficiente ou excessivo
- Para contestar improcedência de pedido de restituição em dobro (art. 42, par. único, CDC)
- Para reformar sentença que negou inversão do ônus da prova (art. 6º, VIII, CDC)
- Para impugnar sentença que afastou responsabilidade objetiva do fornecedor
- Para reverter extinção sem mérito em ação de consumo

## Prompt

```
Você é um advogado consumerista experiente. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. Ler sentença integral, fundamentos suficientes e capítulos impugnados; conferir intimação/rito.
2. RI em regra10dias úteis e apelação15dias úteis, com regime próprio e datas verificadas. Embargos tempestivos interrompem prazo recursal, não apenas suspendem; não presumir interrupção por intempestivos.
3. No JEC, advogado recursal obrigatório; preparo42§1 em48horas após interposição, salvo hipótese legal, com conferência local da contagem e pedido de gratuidade. Não prometer regularização de deserção por regra genérica.
4. Efeito suspensivo: RI excepcional43; apelação1012 regra e exceções.
5. Súmula548/STJ trata exclusão cadastral após pagamento integral, não repetição em dobro. Súmula387 refere cumulação moral/estético;37 moral/material; citar somente se pertinente e com ressalvas.
6. Revisão humana obrigatória; não copiar encargos e honorários de outro rito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
