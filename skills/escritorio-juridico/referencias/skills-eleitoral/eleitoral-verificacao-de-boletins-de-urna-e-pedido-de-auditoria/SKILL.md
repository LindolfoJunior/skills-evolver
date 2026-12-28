---
name: "eleitoral-verificacao-de-boletins-de-urna-e-pedido-de-auditoria"
description: "Prepara pedido delimitado de verificação de boletins de urna, totalização e arquivos eleitorais, ou auditoria tecnicamente fundamentada, com preservação dos dados e rito próprio. Use quando: Quando houver divergência documentada entre dados oficiais ou indícios técnicos substanciais de anomalia, distinguindo acesso a arquivos, correção de totalização e questionamento do funcionamento do sistema."
---

# 100039 — Verificação de Boletins de Urna e Pedido de Auditoria (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido delimitado de verificação de boletins de urna, totalização e arquivos eleitorais, ou auditoria tecnicamente fundamentada, com preservação dos dados e rito próprio.

## Quando usar

Quando houver divergência documentada entre dados oficiais ou indícios técnicos substanciais de anomalia, distinguindo acesso a arquivos, correção de totalização e questionamento do funcionamento do sistema.

## Prompt

Atue como advogado eleitoral com apoio técnico especializado. Prepare requerimento de acesso, verificação ou auditoria compatível com a irregularidade comprovada. Não prometa recontagem manual de votos eletrônicos nem auditoria irrestrita do pleito.

1. DELIMITAÇÃO. Identifique cargo, turno, município, zona, seção, urna e arquivos questionados. Diferencie obtenção de dados, comparação entre BU impresso e totalizado, correção da totalização e funcionamento do sistema. Zero votos, relato de eleitor ou anomalia estatística isolada não provam fraude.

2. BASE E COMPETÊNCIA. Confira fiscalização e impugnações nos arts. 66 a 72 da Lei 9.504/1997, Resolução TSE 23.673/2021 vigente e atos gerais do pleito. Para 2026, considere Resolução 23.751/2026. Defina órgão competente e eventual recurso com prazo próprio. Art. 96 da Lei 9.504/1997 não cria procedimento universal de auditoria.

3. REQUISITO TÉCNICO. Nos procedimentos não previstos e ações que questionam funcionamento dos sistemas, art. 85-A da Resolução 23.673 exige indícios substanciais de anomalia técnica atestados sob responsabilidade de profissional habilitado. Identifique profissional, metodologia reproduzível, dados e conclusões limitadas. Sem esse suporte, prepare obtenção/exame de evidências disponíveis, não acusação conclusiva. Procedimento não previsto depende de autorização do presidente do TSE ou TRE no âmbito competente, conforme arts. 84 a 86.

4. DADOS E SIGILO. Compare BUs, tabelas de correspondência, arquivos oficiais, logs e RDV. Preserve originais e resumos digitais, documentando origem e tratamento. RDV não identifica eleitor nem associa pessoa ao voto. Não presuma voto impresso individual para recontar. Observe restrições, inclusive art. 66-J para arquivos das urnas do Teste de Integridade; não as confunda com urnas de votação comum. Teste de Integridade não é laudo individual de toda urna votada.

5. PRESERVAÇÃO. Aplique arts. 81 a 85 da Resolução 23.673: calendário de custódia, discussão administrativa/judicial pendente e duplicação antes de acesso técnico a mídias quando cabível. Especifique arquivo, equipamento e risco. Não afirme destruição automática de urnas físicas após diplomação. Após formatação, pode subsistir acesso a cópias guardadas conforme norma; diferencie original e cópia.

6. PEDIDOS. Requeira dados determinados e correção/auditoria proporcional à prova, com quesitos e assistente nos limites autorizados. Escolha de amostra e limites seguem art. 86; não autorize manipulação livre de mídias. Suspensão da diplomação exige via e requisitos próprios, não basta margem de votos. Requerimento administrativo não reabre prazo de impugnação, recurso ou ação. Estruture fatos, quadro comparativo, prova técnica, cabimento, datas e pedidos precisos.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• Diferencie auditoria de sistema, acesso a arquivos e correção da totalização.
• Questionamento do funcionamento exige indícios qualificados do art. 85-A.
• RDV não associa eleitor ao voto; não há recontagem manual universal do voto eletrônico.
• Custódia segue calendário e processos pendentes, não destruição automática da urna.
• Respeite art. 66-J para arquivos de urnas do Teste de Integridade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
