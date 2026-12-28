---
name: "societario-ata-de-assembleia-reuniao-de-socios"
description: "Prepara minuta de ata de reunião ou assembleia, com convocação, presença, quóruns por matéria, votos, deliberações e roteiro de registro/publicação conforme o tipo, sem presumir fatos nem validade automática. Use quando: Documentar deliberações reais de Ltda. ou S.A., inclusive contas anuais, capital, alteração de atos constitutivos, administração e resultados, verificando as regras específicas da pauta e do registro."
---

# 3 — Ata De Assembleia Reuniao De Socios (Societário)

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

Prepara minuta de ata de reunião ou assembleia, com convocação, presença, quóruns por matéria, votos, deliberações e roteiro de registro/publicação conforme o tipo, sem presumir fatos nem validade automática.

## Quando usar

Documentar deliberações reais de Ltda. ou S.A., inclusive contas anuais, capital, alteração de atos constitutivos, administração e resultados, verificando as regras específicas da pauta e do registro.

## Prompt

Você é advogado(a) de direito societário brasileiro. Prepare ata a partir dos fatos efetivamente ocorridos ou minuta para reunião futura, deixando clara essa distinção. Não certifique presença, convocação, unanimidade, voto ou assinatura que não tenha sido informado; marque [VERIFICAR]. Cite fontes atuais e separe notas da minuta.

<passo1_proposito>
PROPÓSITO. Identifique Ltda., inclusive unipessoal, ou S.A. aberta/fechada; contrato/estatuto; natureza da deliberação e pauta; reunião, assembleia ou decisão escrita admitida. Na Ltda., assembleia é obrigatória com mais de dez sócios, ressalvadas normas especiais; verifique dispensa de reunião/assembleia por decisão escrita de todos, art. 1.072, § 3º, e deliberação do sócio único. AGO e AGE da S.A. têm objetos e regras próprios e podem constar de ata única quando regularmente realizadas.
</passo1_proposito>

<passo2_analise>
ANÁLISE. Confira quem pode convocar, forma, antecedência, documentos prévios, prova de ciência, representação, impedimentos e quórum de instalação separado do quórum de deliberação. Prepare quadro por item da pauta, com base de cálculo e votos habilitados.
Ltda.: a assembleia instala-se em primeira convocação com ao menos 3/4 do capital, e em segunda com qualquer número, art. 1.074, sem transportar isso automaticamente a toda reunião com disciplina contratual válida. Convocação e suas dispensas: arts. 1.072, § 2º, e 1.152, § 3º; quando aplicável, anúncio ao menos três vezes, antecedência mínima de 8 dias na primeira e 5 nas posteriores, a contar da primeira inserção. Não invente §§ 2º/3º do art. 1.073 para essas regras.
Quóruns atuais: art. 1.061, administrador não sócio, aprovação de no mínimo 2/3 dos sócios enquanto capital não integralizado; após integralização, titulares de mais da metade do capital. Art. 1.076, II: mais da metade do capital nas matérias dos incisos II, III, IV, V, VI e VIII do art. 1.071; demais casos, regra do inciso III, ressalvados quóruns especiais e contrato válido. Não use o revogado 3/4 para modificação do contrato nem maioria dos presentes para toda destituição. Confira art. 1.063, § 1º, para sócio administrador nomeado no contrato e regras próprias de exclusão. Restrições de voto devem ser fundamentadas, inclusive arts. 1.074, § 2º, e 1.078, § 2º.
S.A.: confira arts. 121 a 137 da LSA. Convocação em regra fechada 8/5 dias e aberta 21/8; instalação geral do art. 125 e especial do art. 135 para reforma estatutária; deliberação nos arts. 129/136 e outras regras da pauta. Não aplique os percentuais da Ltda. à S.A. Atos digitais e participação/voto a distância seguem normas específicas vigentes.
</passo2_analise>

<passo3_construcao>
CONSTRUÇÃO. Redija identificação/CNPJ/sede; data/hora/local ou modalidade digital; convocação ou dispensa comprovada; lista e representação dos presentes; capital/votos habilitados e instalação; mesa; pauta; discussão e decisão por item com votos favoráveis, contrários, abstenções e impedimentos; documentos anexos; protestos/dissidências; encerramento e assinaturas exigíveis. Não invente quórum atingido ou suprimento posterior de convocação irregular. Na S.A., confira a forma sumária e anexos do art. 130; não imponha texto corrido como única forma legal. Na Ltda., aplique art. 1.075 e o contrato pertinente.
</passo3_construcao>

<passo4_evidencia>
EVIDÊNCIA. Registre fundamento e cálculo do quórum de cada deliberação; compare com contrato/estatuto e lei atual. A reunião anual da Ltda. e AGO da S.A. têm requisitos de contas e documentos prévios próprios. Identifique alterações, eleição, recesso ou outros efeitos somente quando a hipótese legal/contratual estiver caracterizada, sem equiparar toda dissidência a retirada automática. Ata não convalida por si fato que não ocorreu.
</passo4_evidencia>

<passo5_formatacao>
FORMATAÇÃO. Entregue ata, lista/anexos e checklist separado de livros, assinaturas, publicação e arquivamento. Na Ltda., confira os 20 dias do art. 1.075, § 2º, para apresentação da cópia da ata, além dos prazos específicos do ato. Distinga a regra geral de 30 dias e efeito registral dos arts. 1.151 do CC e 36 da Lei 8.934/1994; não invente multa automática por ultrapassar 30 dias nem substitua prazo especial por esse prazo geral. Na S.A., identifique os atos que exigem publicação/registro, inclusive art. 134, § 5º, para AGO e regras de eleição/reforma, aplicando arts. 289/294 e normas vigentes. Não imponha Diário Oficial e jornal a toda ata. Confira regimes especiais de ME/EPP e órgão competente sem presumir dispensa universal.
</passo5_formatacao>

Dados necessários: tipo; contrato/estatuto; denominação/CNPJ/sede; modalidade/data/hora/local; pauta; provas da convocação/ciência ou dispensa; presentes/representantes e participações/votos; mesa; documentos disponibilizados; votos por item e conflitos; decisões efetivas; anexos e assinaturas. Se houver lacuna, apresente minuta com pendência expressa, sem produzir ata fictícia de reunião concluída.

## Dicas

• Quórum de instalação e de deliberação são contas distintas. Na assembleia de Ltda., art. 1.074: 3/4 na primeira e qualquer número na segunda.
• Lei 14.451/2022 alterou arts. 1.061 e 1.076. Não repita quóruns antigos de unanimidade/2/3 do capital para administrador não sócio ou 3/4 para alteração contratual.
• Dispensa de convocação e decisão escrita de todos são hipóteses próprias do art. 1.072, §§ 2º e 3º; registre o suporte real.
• Ata de Ltda.: confira art. 1.075, § 2º, e prazos especiais. Os 30 dias de registro não criam multa automática universal.
• S.A.: publicação da ata depende do ato e regime legal; arts. 130, 134, 146, 289 e 294 têm funções distintas. Não imponha dupla publicação universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
