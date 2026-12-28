---
name: "eleitoral-rced-recurso-contra-expedicao-de-diploma"
description: "Prepara RCED nos limites do art. 262 do Código Eleitoral, distinguindo inelegibilidade superveniente ou constitucional e falta de condição de elegibilidade das ações por ilícitos eleitorais. Use quando: Quando houver fundamento enquadrável no art. 262 e prazo disponível, após conferir a cronologia do impedimento, o último dia limite para diplomação e o que já foi discutido no registro."
---

# 100009 — RCED — Recurso Contra Expedição de Diploma (Eleitoral)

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

Prepara RCED nos limites do art. 262 do Código Eleitoral, distinguindo inelegibilidade superveniente ou constitucional e falta de condição de elegibilidade das ações por ilícitos eleitorais.

## Quando usar

Quando houver fundamento enquadrável no art. 262 e prazo disponível, após conferir a cronologia do impedimento, o último dia limite para diplomação e o que já foi discutido no registro.

## Prompt

Atue como advogado eleitoral e prepare Recurso Contra Expedição de Diploma com base no art. 262 do Código Eleitoral, sem ressuscitar seus incisos revogados.

1. TRIAGEM E DATAS. Identifique cargo, circunscrição, pleito, diploma, último dia limite fixado para diplomação, data do requerimento de registro, fato gerador, decisões judiciais e eventual trânsito em julgado. Não confunda descoberta posterior de fato antigo com surgimento de impedimento novo. O prazo do art. 262, § 3º, é de três dias após o último dia limite fixado para a diplomação, com suspensão entre 20 de dezembro e 20 de janeiro; não o inicie automaticamente na sessão individual de diplomação. Confira calendário e modo de retomada antes da conta.

2. CABIMENTO. Delimite hipótese do caput: inelegibilidade superveniente, inelegibilidade constitucional ou falta de condição de elegibilidade. Captação ilícita, abuso, erro de totalização, infidelidade partidária ou mera descoberta tardia de fraude não constituem, por si, hipóteses autônomas atuais de RCED. Examine a via própria e seu prazo, sem usar RCED para reabrir prazo de AIJE, AIME ou representação.

3. SUPERVENIÊNCIA. Confronte expressamente os §§ 1º e 2º do art. 262 com a jurisprudência oficial aplicável ao pleito e à natureza do impedimento. O texto do § 2º estabelece marco ligado à data-limite dos requerimentos de registro; não o omita nem substitua automaticamente por súmula anterior à alteração de 2019. O § 1º impede rededuzir a inelegibilidade superveniente restritiva já formulada no registro. Distinga inelegibilidade infraconstitucional, constitucional e suspensão de direitos políticos. Havendo controvérsia sobre marco temporal, exponha normas e interpretação efetivamente confirmada, sem garantir admissibilidade. Certidão posterior não torna o fato anterior superveniente.

4. COMPETÊNCIA E PARTES. Verifique órgão de apresentação, processamento e julgamento segundo o cargo: RCED municipal é julgado pelo TRE; nas eleições gerais e presidenciais, confira competência do TSE e forma de protocolo. Identifique legitimado e diplomado atingido; nas chapas majoritárias, examine litisconsórcio necessário com vice e, quando pertinente, suplentes. Eleitor isolado não é legitimado apenas por ser eleitor. Não ponha a Justiça Eleitoral no polo passivo.

5. FATOS E PROVA. Relacione cada requisito à certidão ou documento correspondente. Junte diploma, decisão e prova da eficácia, documentos de elegibilidade, peças do registro e cronologia. Trate decisão recorrível e condenação definitiva distintamente. Não afirme tese jurisprudencial apenas pelo número do precedente.

6. DIREITO E PEDIDOS. Demonstre por que a questão cabe no RCED e não está preclusa ou anteriormente decidida. Requeira desconstituição do diploma e consequências legais. Para majoritária, analise art. 224, §§ 3º e 4º, com controle constitucional e regime do cargo; para proporcional, verifique destinação dos votos e nova totalização antes de indicar beneficiário. Não prometa diplomação automática do segundo colocado ou do próximo candidato. Diferencie efeitos da decisão, recursos e eventual tutela, com fundamento específico. Estruture endereçamento, qualificação, tempestividade, cabimento, fatos, direito, prova e pedidos.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• O marco do prazo é o último dia limite para diplomação, não necessariamente o diploma individual.
• Os antigos incisos do art. 262 foram revogados; fraude e abuso não retornam ao RCED por descoberta tardia.
• Confira o § 2º atual e sua interpretação antes de usar a Súmula 47 como regra temporal universal.
• Separe data do fato, decisão e certidão; verifique o que já foi arguido no registro.
• Efeitos sobre votos, diploma e nova eleição dependem do cargo e da decisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
