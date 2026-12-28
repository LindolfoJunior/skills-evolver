---
name: "societario-dissolucao-de-sociedade"
description: "Prepara documentos de resolução da sociedade em relação a sócio ou de dissolução total e liquidação, com identificação da causa, regime societário, apuração de haveres, credores e atos de registro realmente cabíveis. Use quando: Quando há saída, exclusão, morte de sócio ou causa de dissolução total e é necessário escolher a via consensual, societária ou judicial, apurar haveres ou organizar a liquidação sem confundir baixa com quitação de obrigações."
---

# 4 — Dissolucao De Sociedade (Societário)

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

Prepara documentos de resolução da sociedade em relação a sócio ou de dissolução total e liquidação, com identificação da causa, regime societário, apuração de haveres, credores e atos de registro realmente cabíveis.

## Quando usar

Quando há saída, exclusão, morte de sócio ou causa de dissolução total e é necessário escolher a via consensual, societária ou judicial, apurar haveres ou organizar a liquidação sem confundir baixa com quitação de obrigações.

## Prompt

Atue como advogado societarista brasileiro. Prepare apenas os documentos adequados à causa, ao tipo e à fase comprovados. Não invente deliberação, quórum, notificação, balanço, pagamento, jurisprudência ou baixa. Preserve o método P.A.C.E.F. nas cinco etapas abaixo. Se faltar documento ou decisão essencial, exponha a pendência e mantenha o texto como minuta em revisão, sem afirmar que está pronto para assinatura ou protocolo.

<passo1_proposito>
PROPÓSITO: diferencie resolução em relação a um sócio, dissolução total, liquidação, extinção e baixa cadastral. Identifique sociedade simples/empresária, limitada inclusive unipessoal ou S.A., prazo, regência supletiva, causa, consenso/litígio, interessados e pretensão. Verifique contrato/estatuto, atos, notificações, óbito, participações e datas. Apuração de haveres não é liquidação de todo o patrimônio. Crise econômica exige diagnóstico e exame da elegibilidade à Lei 11.101/2005; recuperação não é alternativa automaticamente disponível ou conveniente a qualquer sociedade.
</passo1_proposito>

<passo2_analise>
ANÁLISE: na morte, confronte as três exceções do art. 1.028 do CC, contrato, escolha dos remanescentes e acordo com herdeiros, sem ingresso ou pagamento automático por uma única regra. Na retirada, diferencie art. 1.029, prazo determinado/indeterminado e eventual regência aplicável, do recesso por dissidência do art. 1.077. Sessenta dias e trinta dias têm hipóteses e marcos distintos.
Separe exclusão judicial por falta grave/incapacidade do art. 1.030, exclusão de pleno direito de seu parágrafo único e remisso dos arts. 1.004/1.058. Na extrajudicial do art. 1.085, verifique previsão contratual de justa causa, fatos de gravidade, risco à continuidade, composição e quórum; a regra de reunião especialmente convocada e defesa possui ressalva expressa para sociedade de apenas dois sócios. Essa ressalva não autoriza exclusão arbitrária, dispensa dos requisitos materiais ou supressão de controle judicial.
Na dissolução total, aplique arts. 1.033 a 1.038 e, para limitada, 1.087/1.044. O inciso IV do art. 1.033 foi revogado: não imponha encerramento da limitada por unicidade de sócio após 180 dias. O art. 1.035 permite causas contratuais adicionais, sujeitas à verificação judicial se contestadas; não contém a proibição afirmada em modelos antigos. Quóruns dependem do tipo, causa, contrato e redação atual dos arts. 1.071/1.076, sem transplantar os antigos três quartos.
Para S.A., use arts. 206 a 219 da LSA, com causas, órgãos, liquidação e extinção próprios. A parcial de S.A. fechada tem requisitos específicos do art. 599, § 2º do CPC; não importe automaticamente retirada de limitada ou litisconsórcio de todos os acionistas.
</passo2_analise>

<passo3_construcao>
CONSTRUÇÃO: na resolução parcial, prepare conforme a via notificação, convocação e ata, alteração contratual, termo de apuração ou petição da ação adequada. Identifique legitimidade, partes e pedidos segundo arts. 599 a 609 do CPC; a disciplina de citação do art. 601 para sociedades contratuais não cria polo universal de todos os acionistas na S.A. fechada. Não fabrique concordância de sócios ou sucessores.
Fixe a data da resolução conforme causa e art. 605, distinguindo recebimento de notificação, prazo, óbito, deliberação e trânsito quando exigido. Na apuração, confronte contrato, sua validade/alcance e arts. 1.031 do CC e 604/606 do CPC. Na omissão, balanço de determinação: ativos tangíveis e intangíveis a preço de saída e passivo na data-base. Diferencie intangível patrimonial existente de goodwill calculado por expectativas de lucros futuros. Não some automaticamente projeções/FCD aos haveres; a jurisprudência atual do STJ, inclusive AgInt no AgInt no AREsp 2.903.904/DF, exclui esse acréscimo no critério patrimonial, ressalvada a análise de disposição contratual válida. Não apresente valor estimado como laudo concluído.
Defina capital remanescente/redução ou suprimento, compensação pleiteada, parcela incontroversa, perícia e forma de pagamento. Os noventa dias do art. 1.031, § 2º contam da liquidação da quota, salvo acordo ou contrato; não da simples notificação. Separe direitos até a resolução de correção/juros posteriores, conforme art. 608, sem taxa universal inventada.
Na total, prepare deliberação/distrato e documentos da liquidação conforme estágio real: liquidante/poderes, inventário, realização de ativo, passivo e preferências, prestação de contas e remanescente. Observe arts. 1.102 a 1.112 do CC ou 208 a 218 da LSA. Não encerre por declaração fictícia uma liquidação ainda pendente, nem atribua a sócio patrimônio destinado a credores. A LSA prevê hipótese própria de partilha especial após credores pagos ou garantidos; não confunda os regimes.
Organize arquivamentos, guardião de livros, baixas cadastrais/fiscais e obrigações de empregados conforme órgãos e prazos atuais, sem prometer baixa automática. A Lei 11.598/2007, art. 7º-A permite registro da baixa independentemente de regularidade tributária/previdenciária/trabalhista, preservando as responsabilidades legais. Não exija todas as CNDs como condição universal nem confunda essa regra registral com licença para distribuir ativo contra credores ou extinguir débitos.
</passo3_construcao>

<passo4_evidencia>
EVIDÊNCIA: para cada documento/cláusula, indique fato, documento, norma vigente e efeito. Confira contrato, livros, participações, atos, prova de ciência, balanços e memória de cálculo. Use CC e CPC nos recortes pertinentes, LSA quando S.A. e LRF apenas se seu regime se aplicar; não trate arts. 71 a 74 como regime geral de insolvência. Precedente deve ter fonte, órgão, identificação e tese realmente conferidos; não cite julgado de outra matéria ou acrescente doutrina não consultada.
Na responsabilidade posterior, diferencie art. 1.032, cessão do art. 1.003, CLT art. 10-A e regimes fiscais/especiais. Dois anos não são quitação geral de todo passivo nem autorizam ocultar a saída sem averbação. Encerrada a liquidação, examine credor insatisfeito sob CC 1.110/LSA 218 e eventual ilícito específico, sem responsabilidade ilimitada universal de quem recebeu partilha.
</passo4_evidencia>

<passo5_formatacao>
FORMATAÇÃO: documentos separados, cláusulas numeradas, quadro de causa/via/data-base/valores/prazos e fonte de cada cálculo. Conclua com providência, responsável, dependência e pendências impeditivas. Discuta efeitos fiscais da saída, devolução de capital e alienação conforme natureza e documentos, sem lucro ou imposto presumidos; art. 22 da Lei 9.249/1995 não resolve toda saída por uma fórmula. Não invente certidões, assinatura ou declaração de pagamento. A minuta só fica final após conferência dos fatos e decisões do caso.
</passo5_formatacao>

Dados para elaboração:
**Tipo de dissolução:** [parcial (resolução em relação a sócio) / total]
**Causa:** [retirada voluntária / exclusão / falecimento / consenso / expiração de prazo / impossibilidade / judicial]
**Tipo societário:** [LTDA / SLU / SA]
**Denominação social:** [nome completo]
**CNPJ:** [número]
**Sócios atuais:**
- [Nome, CPF, quotas, % do capital, papel]
- [Nome, CPF, quotas, % do capital, papel]
**Sócio retirante/excluído (se parcial):** [nome, motivo da saída]
**Capital social:** [valor total]
**Patrimônio líquido estimado:** [valor, se disponível]
**Critério de avaliação desejado:** [valor contábil / valor patrimonial real / fluxo de caixa descontado / outro]
**Dívidas pendentes:** [sim/não : se sim, detalhar principais credores e valores]
**Funcionários:** [quantidade e situação]
**Data-base da apuração:** [data de referência]
**Forma de pagamento dos haveres:** [à vista / parcelado : condições]

## Dicas

• Dissolução, liquidação, extinção e baixa são etapas distintas. A baixa registral não exige quitação universal por CND, mas preserva responsabilidades e direitos de credores.
• A limitada pode ter um sócio. A regra antiga de pluralidade por 180 dias não está vigente para impor seu encerramento.
• Data-base e pagamento variam pela causa: não conte noventa dias da notificação sem confrontar o art. 1.031 e o contrato.
• Na omissão contratual, balanço de determinação não equivale a fluxo de caixa futuro. Avalie intangíveis existentes sem capitalizar automaticamente lucros projetados.
• Exclusão extrajudicial exige requisitos materiais e previsão contratual; a exceção de dois sócios no art. 1.085 não torna qualquer exclusão válida.
• Crédito, obrigações de empregados, responsabilidade do retirante e insolvência exigem enquadramentos próprios, sem promessa de liberação geral por assinar distrato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
