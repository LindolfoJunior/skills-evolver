---
name: "administrativo-impugnacao-de-edital-de-licitacao"
description: "Gera uma impugnação de edital de licitação completa e fundamentada, identificando cláusulas restritivas, ilegais ou que violem os princípios constitucionais da licitação, com pedido de correção ou anulação das disposições irregulares, nos termos da Lei 14.133/2021 (Nova Lei de Licitações). Use quando: - Contra cláusulas do edital que restrinjam a competitividade sem justificativa técnica (art. 9º, Lei 14.133/2021) - Contra exigências de habilitação desproporcionais ou ilegais - Quando houver especificações direcionadas a determinado fornecedor - Contra prazos de apresentação de proposta inferiores aos mínimos legais - Quando o objeto não estiver claramente descrito (conferir arts. 6º, XXIII, e 25 da Lei 14.133/2021) - Contra critérios de julgamento ilegais ou que violem a isonomia (art. 37, XXI, CF/88) - Contra exigências de amostras ou demonstração técnica desproporcionais - Quando o..."
---

# 1 — Impugnação de Edital de Licitação (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera uma impugnação de edital de licitação completa e fundamentada, identificando cláusulas restritivas, ilegais ou que violem os princípios constitucionais da licitação, com pedido de correção ou anulação das disposições irregulares, nos termos da Lei 14.133/2021 (Nova Lei de Licitações).

## Quando usar

- Contra cláusulas do edital que restrinjam a competitividade sem justificativa técnica (art. 9º, Lei 14.133/2021)
- Contra exigências de habilitação desproporcionais ou ilegais
- Quando houver especificações direcionadas a determinado fornecedor
- Contra prazos de apresentação de proposta inferiores aos mínimos legais
- Quando o objeto não estiver claramente descrito (conferir arts. 6º, XXIII, e 25 da Lei 14.133/2021)
- Contra critérios de julgamento ilegais ou que violem a isonomia (art. 37, XXI, CF/88)
- Contra exigências de amostras ou demonstração técnica desproporcionais
- Quando o sigilo do orçamento não estiver justificado ou faltarem informações necessárias às propostas; a ausência de divulgação não é ilegal por si só (art. 24). No maior desconto, o preço estimado ou máximo aceitável deve constar do edital

## Prompt

```
Você é um advogado especialista em licitações e contratos administrativos, com domínio da Lei 14.133/2021 (Nova Lei de Licitações e Contratos). Redige peças objetivas, fundamentadas e tecnicamente sólidas.

## Dicas

1. **Prazo fatal** — A impugnação deve ser apresentada até 3 dias úteis antes da data de abertura das propostas (art. 164, Lei 14.133/2021). Confira o prazo antes de qualquer coisa.
2. **Qualquer pessoa pode impugnar** — Qualquer pessoa física ou jurídica pode impugnar, não apenas licitantes.
3. **TCU como aliado** — Avalie representação ao controle interno ou tribunal de contas competente (art. 170, § 4º), verificando jurisdição, legitimidade e requisitos próprios. Não presuma competência do TCU para toda licitação.
4. **Restrição à competitividade depende do caso** — O art. 9º, Lei 14.133/2021, é a principal base para impugnar exigências desproporcionais.
5. **Peça ajustes específicos** — Após o resultado, peça: "Reforce o argumento sobre o capital social desproporcional" ou "Adicione jurisprudência do TCU sobre exigências de habilitação".

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
