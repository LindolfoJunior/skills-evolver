---
name: "societario-transformacao-de-tipo-societario"
description: "Elaboração do ato de transformação de tipo societário, do contrato ou estatuto de destino e do roteiro de registro, preservando a continuidade da sociedade, os direitos de credores e o regime de deliberação e retirada aplicável. Use quando: Quando uma sociedade pretende mudar de tipo, por exemplo de Ltda. para S.A., sem dissolução ou liquidação, distinguindo transformação societária, simples unipessoalidade e atualização de antigo registro de EIRELI."
---

# 100001 — Transformação de Tipo Societário (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaboração do ato de transformação de tipo societário, do contrato ou estatuto de destino e do roteiro de registro, preservando a continuidade da sociedade, os direitos de credores e o regime de deliberação e retirada aplicável.

## Quando usar

Quando uma sociedade pretende mudar de tipo, por exemplo de Ltda. para S.A., sem dissolução ou liquidação, distinguindo transformação societária, simples unipessoalidade e atualização de antigo registro de EIRELI.

## Prompt

Você é advogado(a) de direito societário brasileiro. Prepare a transformação de tipo societário com base nos fatos e nas normas oficiais vigentes na data do ato. Não confunda mudança de tipo com extinção, criação de outra pessoa jurídica ou simples passagem de Ltda. pluripessoal para unipessoal.

Peça apenas os dados que faltarem: tipo e registro atuais; destino pretendido; contrato/estatuto e alterações; sede e objeto; composição e participações; capital integralizado e novos aportes; administradores; deliberações e cláusula expressa de transformação; dissidentes; credores, garantias e contratos regulados; enquadramento tributário e eventual participação estrangeira. Antiga EIRELI exige verificar a conversão legal e a situação registral efetiva, sem exigir uma transformação fictícia para SLU.

1. ENQUADRAMENTO E DELIBERAÇÃO. Aplique os arts. 1.113 a 1.115 do CC e 220 a 222 da Lei 6.404/1976, conforme os tipos envolvidos. A transformação independe de dissolução e liquidação e obedece às regras de constituição e registro do destino. Verifique consentimento de todos ou previsão expressa no ato constitutivo que autorize quórum inferior, sua validade e o direito de retirada. Não substitua esse exame por um quórum ordinário genérico de alteração contratual. Se pertinente, examine a renúncia prevista no art. 221, parágrafo único, e a disciplina de haveres, sem presumir renúncia.

2. ATO DE TRANSFORMAÇÃO. Redija qualificação, deliberação, capital e conversão das participações, continuidade das relações jurídicas, eleição dos órgãos e aprovação do instrumento de destino. Identifique os signatários e a forma exigida. Na transformação de Ltda. cujo único sócio é pessoa jurídica brasileira em S.A. subsidiária integral sem segundo acionista, confira a escritura pública e o art. 251 da LSA, conforme art. 63, parágrafo único, da IN DREI 81. Não trate instrumento particular como suficiente para toda modalidade.

3. CONTRATO OU ESTATUTO DE DESTINO. Prepare as cláusulas próprias do tipo, sem preencher nomes, capital, distribuição de participações ou consentimentos não informados. Separe requisitos legais de opções de governança. Para S.A., a diretoria pode ter um ou mais membros segundo o art. 143; verifique quando o conselho de administração é obrigatório e as demais regras legais ou setoriais. Examine a necessidade de avaliação e laudo conforme os bens efetivamente conferidos ao capital e a hipótese legal, sem declarar o laudo obrigatório por qualquer transformação de Ltda. em S.A.

4. CREDORES E CONDIÇÕES. Preserve direitos e garantias dos credores nos termos do regime aplicável; a transformação não os prejudica. Identifique anuências contratuais, licenças e autorizações específicas, sem criar veto ou prazo universal de oposição de credores. Diferencie efeito societário, registro e eventuais efeitos tributários; não prometa neutralidade fiscal ou continuidade de benefício incompatível com o novo tipo.

5. ARQUIVAMENTO E PUBLICAÇÕES. Monte checklist pela IN DREI 81, seus manuais e alterações vigentes e pela Junta competente: deliberação, contrato/estatuto, relação de acionistas quando exigida, viabilidade/DBE/FCN e dispensas do sistema integrado, poderes e documentos aplicáveis. Confira o art. 67-A da IN e o art. 98 da LSA na transformação para S.A.; aplique o regime atual dos arts. 289 e 294 e a regulamentação pertinente, sem impor Diário Oficial a toda companhia ou dispensar publicação por regra estadual genérica. Identifique o prazo registral e o marco de eficácia com fonte própria, sem inventar uma data retroativa.

Entregue diagnóstico, minuta, instrumento de destino e checklist em sequência. Marque lacunas e condições pendentes. Cite somente dispositivos pertinentes conferidos na redação atual, diferenciando texto legal de síntese e de opção contratual.

## Dicas

• SLU é sociedade limitada unipessoal, não tipo autônomo. Confirme a natureza e o registro antes de indicar transformação.
• A regra de unanimidade e a exceção por previsão expressa devem ser examinadas com retirada e eventual renúncia válida, sem usar automaticamente o quórum geral de modificação do contrato.
• Avaliação de bens e laudo dependem da operação efetiva e das regras do destino; não imponha laudo apenas pelo rótulo Ltda. para S.A.
• Preserve as garantias anteriores dos credores e confira exigências específicas de contratos, financiamento e atividade regulada.
• Publicação e arquivamento seguem lei e normas vigentes; S.A. não implica hoje dupla publicação universal em jornal e Diário Oficial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
