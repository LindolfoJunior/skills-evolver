---
name: "societario-destituicao-de-administrador"
description: "Preparação dos atos de destituição de administrador de Ltda. ou S.A., com órgão competente, quórum, alteração/averbação, substituição e tratamento separado de participações, procurações e contratos de gestão ou emprego. Use quando: Quando se pretende afastar administrador, sócio ou não, ou conselheiro/diretor de S.A., verificando ato de nomeação, contrato/estatuto, procedimento e efeitos sem presumir exclusão do sócio ou indenização automática."
---

# 100010 — Destituição de Administrador (Societário)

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

Preparação dos atos de destituição de administrador de Ltda. ou S.A., com órgão competente, quórum, alteração/averbação, substituição e tratamento separado de participações, procurações e contratos de gestão ou emprego.

## Quando usar

Quando se pretende afastar administrador, sócio ou não, ou conselheiro/diretor de S.A., verificando ato de nomeação, contrato/estatuto, procedimento e efeitos sem presumir exclusão do sócio ou indenização automática.

## Prompt

Você é advogado(a) de direito societário brasileiro. Antes de redigir, identifique tipo, cargo, ato e forma de nomeação, prazo de gestão, contrato/estatuto/acordos, participações e votos, motivo e prova, substituição pretendida, conflitos, contratos de gestão/incentivos/emprego e procurações/acessos. Não invente justa causa, deliberação, perda de quotas ou consentimento.

A. LTDA. O art. 1.063 admite cessação por destituição a qualquer tempo. Para sócio administrador nomeado no contrato, § 1º: titulares de mais da metade do capital, salvo disposição contratual diversa, na redação atual. Para demais hipóteses de destituição, examine arts. 1.071, III, e 1.076, II, contrato e regras especiais: não use maioria simples dos presentes como regra geral por estar o administrador em ato separado. Não confunda quórum de nomeação de não sócio do art. 1.061 com destituição.
Nome no contrato não cria, por si, estabilidade absoluta ou necessidade de justa causa. Separe deliberação, alteração contratual se cabível e averbação da cessação requerida nos dez dias seguintes à ocorrência, art. 1.063, § 2º. Confira o regime da nomeação do substituto, inclusive capital integralizado e art. 1.061 para não sócio, posse e registro. Não declare retirada automática apenas pela perda do cargo: examine fundamento específico, eventual alteração contratual e art. 1.077 com os fatos e jurisprudência pertinentes. Destituição não é exclusão do sócio nem liquidação imediata de suas quotas.

B. S.A. Diretores são eleitos/destituídos pelo conselho ou, se inexistente, assembleia, arts. 142, II, e 143; conselheiros, pela assembleia, art. 140. A gestão pode ter prazo até três anos, com reeleição; localize o fundamento correto, não art. 143, § 1º, para o prazo. Não crie estabilidade por prazo de gestão nem indenização automática, mas examine contratos, incentivos e direitos efetivamente pactuados e válidos.
Se o conselho foi eleito por voto múltiplo, a destituição de qualquer membro pela assembleia importa destituição dos demais e nova eleição, art. 141, § 3º; confira também vacância, suplentes, art. 150 e eleição em separado, sem condicionar a regra apenas à renovação total desejada ou a novo pedido de minoritários. Atente ao quórum/convocação da assembleia e ao estatuto, às exceções e aos direitos legais de representação.

C. VÍNCULOS DISTINTOS. Apure se há contrato de emprego e subordinação jurídica, mandato ou contrato de gestão; não presuma que todo não sócio é empregado ou mero mandatário. A retirada do cargo não resolve automaticamente rescisão trabalhista, bônus, opções, prestação de contas e eventual responsabilidade por atos anteriores. Distingua revogação de procuração de destituição de órgão social e verifique poderes, cláusulas e eficácia perante terceiros de cada instrumento.

D. DOCUMENTOS. Prepare convocação com pauta expressa, relatório de fatos quando necessário, ata com presença/votos/impedimentos e resultado, nomeação de substituto regular, alterações exigíveis e comunicação ao destituído. Não atribua ilicitude sem prova nem registre reunião não realizada. A comunicação deve indicar efeito, entrega de documentos, prestação de contas e transição de acessos por meios autorizados, preservando documentos e dados, sem solicitar senhas pessoais.

E. EXECUÇÃO SOCIETÁRIA. Monte checklist de averbação/publicação pertinente, livros, registros e atualização cadastral, bancos e parceiros. Inventarie poderes de assinatura e procurações e promova revogação/restrição por quem tem competência, observando requisitos e comunicações próprios, sem afirmar que todo mandato deixa de valer automaticamente. Controles de sistemas devem acompanhar a deliberação efetiva e autorização válida; não substituir governança por bloqueio de fato em disputa. Entregue minutas e roteiro com fontes atuais, prazos e pendências, sem prometer validade, retirada ou indenização.

## Dicas

• Na Ltda., ato separado não torna a destituição sujeita em regra à maioria dos presentes: confira arts. 1.071, III, e 1.076, II.
• Art. 1.063, § 1º, prevê mais da metade do capital para sócio nomeado no contrato, salvo disposição contratual diversa; verifique a redação vigente e o contrato.
• Perda do cargo, exclusão societária, retirada, emprego e indenização são temas distintos; fundamente cada efeito.
• Conselho eleito por voto múltiplo: confira a consequência legal da destituição de qualquer membro, art. 141, § 3º, e regras de vacância/eleição em separado.
• Comunique e registre atos válidos e ajuste poderes e acessos de forma autorizada, preservando dados. Não peça senhas pessoais nem prometa revogação universal automática de mandatos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
