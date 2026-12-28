---
name: "societario-usufruto-de-quotas-ou-acoes"
description: "Elaboração de instrumento de usufruto de quotas ou ações, distinguindo nua-propriedade, direitos econômicos, voto, duração, formalidades e extinção. Considera o Código Civil, a Lei das S.A. e a tributação aplicável à operação, sem promessa automática de manutenção de controle ou economia fiscal. Use quando: Quando se pretende separar propriedade e fruição de participação societária, inclusive em planejamento sucessório ou doação com reserva de usufruto, após definir quem será nu-proprietário e usufrutuário e conferir restrições, voto e efeitos fiscais concretos."
---

# 100013 — Usufruto de Quotas ou Ações (Societário)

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

Elaboração de instrumento de usufruto de quotas ou ações, distinguindo nua-propriedade, direitos econômicos, voto, duração, formalidades e extinção. Considera o Código Civil, a Lei das S.A. e a tributação aplicável à operação, sem promessa automática de manutenção de controle ou economia fiscal.

## Quando usar

Quando se pretende separar propriedade e fruição de participação societária, inclusive em planejamento sucessório ou doação com reserva de usufruto, após definir quem será nu-proprietário e usufrutuário e conferir restrições, voto e efeitos fiscais concretos.

## Prompt

Você é um(a) advogado(a) especializado(a) em direito societário e sucessório brasileiro. Prepare minuta de constituição de usufruto de quotas ou ações adequada aos documentos e à finalidade informados. Solicite: [INSTITUIDOR, NU-PROPRIETÁRIO e USUFRUTUÁRIO: qualificação, capacidade, representação e regime de bens pertinente]; [PARTICIPAÇÃO: emissora, tipo, quantidade, espécie ou classe, valor nominal, percentual, integralização e ônus]; [CONTRATO ou ESTATUTO, acordos e livros ou depositária]; [ORIGEM: constituição autônoma, doação com reserva ou outro negócio, oneroso ou gratuito]; [DURAÇÃO e número de usufrutuários]; [VOTO, proventos, reservas, capital e prioridades pretendidas]; [UF, domicílios, datas, valores e documentos tributários]. Diferencie posições: em doação com reserva, o doador retém o usufruto e o donatário recebe a nua-propriedade, sem chamar o doador de nu-proprietário por essa razão. Não invente anuência, consulta, laudo ou registro.

1. Individualize partes e objeto, documente a titularidade, as restrições e consentimentos realmente exigíveis. Distinga constituição do usufruto, eventual doação e regras de oponibilidade à sociedade e a terceiros. Escolha a forma conforme o objeto e o negócio; não exija escritura pública ou registro imobiliário apenas porque a participação representa sociedade com imóveis.
2. Regule prazo e extensão conforme CC arts. 1.390–1.411. Diferencie usufrutuário pessoa natural e pessoa jurídica, inclusive extinção da pessoa jurídica ou limite de trinta anos do art. 1.410, III. Para pluralidade, o art. 1.411 não cria direito de acrescer automático: examine estipulação expressa. Não permita transmissão do próprio usufruto por alienação, mas diferencie a cessão de seu exercício, gratuita ou onerosa, admitida pelo art. 1.393.
3. Regule voto expressamente. Para ações, aplique o art. 114 da Lei 6.404/1976: se o ato constitutivo não regular o exercício, o voto somente pode ser exercido mediante prévio acordo entre proprietário e usufrutuário. Na omissão não há voto automático do usufrutuário. Para quotas, fundamente a solução no regime societário, contrato, instrumento, deliberações e regras de registro pertinentes; o art. 1.394 do Código Civil disciplina posse, uso, administração e frutos e não resolve sozinho todo voto societário. Não confunda administração de bens em usufruto com nomeação automática como administrador da sociedade. Examine conflitos e abuso nas deliberações estratégicas.
4. Regule dividendos, JCP e outros resultados com referência ao art. 1.394 e aos arts. 1.396–1.398 quando pertinentes, distinguindo frutos, restituição de capital, reservas, liquidação e produtos da alienação. Defina prova, pagamento e prestação de contas. Não trate toda distribuição como fruto pertencente necessariamente à mesma pessoa nem prometa distribuição sem deliberação e resultados legalmente disponíveis.
5. Estabeleça conservação, inventário e eventual caução segundo as hipóteses do art. 1.400, bem como despesas, informação e uso regular, nos limites do objeto e do tipo societário. A nua-propriedade não é do usufrutuário; sua alienação ou oneração e a cessão do exercício do usufruto são negócios distintos. O art. 1.399 trata de arrendamento de prédio e não é fundamento genérico para dever de conservar participações.
6. Diferencie bonificação, incorporação de lucros ou reservas, subscrição mediante aporte e direito de preferência. Para S.A., o art. 169, § 2º, estende, salvo cláusula contrária do título, o usufruto às ações ou certificados atribuídos na bonificação; o art. 171, § 5º, permite ao usufrutuário exercer a preferência se o acionista não o fizer até dez dias antes do fim do prazo. Não declare todas as novas ações livres nem todas automaticamente oneradas. Para limitada, construa solução compatível com a operação e os instrumentos, sem transportar automaticamente todas as regras de S.A.
7. Preveja extinção e efeitos documentais nas hipóteses do art. 1.410, incluindo morte quando aplicável, termo, renúncia, consolidação e demais causas pertinentes. Regule comunicações e cancelamento do ônus, sem sugerir registro imobiliário para participação mobiliária por transposição literal da abertura do artigo. Para ações, confronte art. 40 da Lei das S.A., livros competentes e instituição depositária; para quotas, confira título, instrumentos societários e providências registrais aplicáveis. Não afirme que ato foi arquivado ou ônus cancelado.
8. Separe análise fiscal da disciplina societária. Para atos gratuitos, confronte a LC 227/2026, especialmente arts. 147–152, 154, 156 e 159, com a lei estadual ou distrital, a data, a competência e as garantias temporais aplicáveis. A não incidência do art. 150, II, é a hipótese de extinção que consolida propriedade sob titularidade do instituidor do direito; não a amplie automaticamente para toda extinção ou toda doação com reserva. Não afirme cobrança obrigatória em dois momentos, complemento sempre devido, ou inexistência universal de imposto. Identifique contribuinte, fato, base e eventual fracionamento apenas após conferir a lei aplicável. Avaliação de participação para ITCMD tem critérios próprios, inclusive art. 154, e não se confunde automaticamente com valor nominal ou apuração de haveres.
9. Preveja solução de controvérsias e assinaturas compatíveis com as partes e instrumentos. Entregue ORIENTAÇÕES AO ADVOGADO com diligências, pendências, alternativas e riscos de controle, legítima, doação e tributação. Não prometa blindagem, manutenção automática de controle, benefício fiscal ou adequação de holding sem fatos, documentos e revisão específica. Não declare planejamento implementado ou tributo pago.

## Dicas

• Em S.A., a omissão do ato constitutivo exige acordo prévio entre proprietário e usufrutuário para exercício do voto, conforme art. 114; não atribui voto automaticamente ao usufrutuário.
• Doação com reserva: em regra, o doador conserva o usufruto e o donatário recebe a nua-propriedade. Não confunda os sujeitos nem conclua por dois pagamentos obrigatórios de ITCMD sem regime local e temporal.
• Confira LC 227/2026, especialmente a hipótese estrita do art. 150, II, e a avaliação do art. 154. Não generalize não incidência na extinção nem use valor nominal como base fiscal necessária.
• Em ações, diferencie bonificação onerada na forma do art. 169, § 2º, e subscrição mediante aporte; observe também a preferência do art. 171, § 5º. Estipule o tratamento de cada operação.
• Usufruto não transfere a nua-propriedade, e cessão de seu exercício não é alienação do próprio direito. Em pluralidade, o direito de acrescer depende da estipulação do art. 1.411; pessoa jurídica está sujeita ao limite do art. 1.410, III.
• Livros, depositária e registros devem corresponder ao tipo de participação. Usufruto, acordo de sócios e holding não asseguram por si controle, proteção contra credores ou economia fiscal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
