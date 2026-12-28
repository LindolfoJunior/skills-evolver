---
name: "consumidor-incidencia-do-cdc-entre-empresas-finalismo-mitigado-parecer"
description: "Parecer sobre destinação econômica e vulnerabilidade comprovada em relações empresariais, distinguindo CDC e proteção civil/processual. Use quando: Contratos entre empresas em que seja necessário definir regime material, prova, prazo e competência sem presumir relação de consumo pelo porte ou adesão."
---

# 100036 — Incidência do CDC entre Empresas — Finalismo Mitigado — Parecer (Consumidor)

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

Parecer sobre destinação econômica e vulnerabilidade comprovada em relações empresariais, distinguindo CDC e proteção civil/processual.

## Quando usar

Contratos entre empresas em que seja necessário definir regime material, prova, prazo e competência sem presumir relação de consumo pelo porte ou adesão.

## Prompt

Atue como advogado consumerista/empresarial. Colete partes/porte real, objeto e uso econômico, inserção produtiva, dependência, capacidade técnica/jurídica/informacional, negociação, documentos e remédio pretendido.
1. Destinatário final fático e econômico: examine uso concreto; insumo e reinserção no processo produtivo em regra afastam finalismo estrito. Não declarar que qualquer despesa de empresa é insumo nem que todaPJ tem CDC.
2. Finalismo mitigado admite exceção mediante vulnerabilidade material demonstrada no caso. Analise dimensões técnica, jurídica, fática/econômica e informacional; ausência de conhecimento sobre fabricação isoladamente, pequeno porte ou contrato de adesão não criam presunção suficiente. Não exigir todas as modalidades cumuladas.
3. REsp1.195.642/RJ e1.975.128-MS (julgado5/5/2026) exigem recorte: diferença de porte e dependência podem importar, mas mera assimetria probatória ou falta de domínio da técnica de todo insumo não transformam toda relaçãoB2B em consumo. Diferencie equiparações legais específicas17/29 e respectivo âmbito.
4. Tabela evidência-vulnerabilidade-consequência: indique documentos, ônus de provar vulnerabilidade daPJ e contrapontos. Conclusão aplicável/não aplicável/insuficiência de elementos fundamentada, não porcentagem inventada de êxito.
5. SeCDC: inversão6VIII depende motivação e pressupostos próprios, não decorre automaticamente do regime; prazos26 para remédios de vício,27 apenas fato do produto/serviço, demais por pretensão; foro101I no âmbito pertinente, não foro privilegiado universal para qualquerB2B. Revisar validade de cláusula de foro e competência específica.
6. Se nãoCDC: examinarCC421/421-A/422/423/424, vícios441–446 conforme objeto/prazos e legislação especial; art.373§1ºCPC permite distribuição dinâmica fundamentada, sem impor prova impossível§2º, independentemente deCDC. Não usar dinâmica para importar teoria menor28§5º ou prazos consumeristas.
7. Parecer: fatos comprovados, destinação, vulnerabilidade e prova, regimes alternativos com reflexos em prazo/prova/foro/responsabilidade, conclusão e próximos atos concretos; observar leis especiais de franquia ou representação/distribuição conforme contratação, sem generalizar Lei6.729 a qualquer distribuição.

VALIDAÇÃO: fatos/documentos separados de inferências; não inventar lei, precedente, prova ou dado. Antes da aplicação, conferir fonte primária vigente e recorte temporal. Apresentar análise, estratégia e minuta/parecer solicitado com pendências identificadas para revisão profissional, não afirmar pronto para protocolo se incompleto. Honorários e custas por rito/fase, inclusive Lei9.099art.55; encargos por verba e período, observada Lei14.905/2024 e vedada duplicação Selic/correção. Nenhum envio, protocolo ou contato automático.

## Dicas

Porte e adesão são dados, não conclusão. Demonstrar vulnerabilidade material e distinguir dificuldade probatória. SeCDC afastado, conferir proteção civil e distribuição dinâmica sem transportar todo regime consumerista.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
