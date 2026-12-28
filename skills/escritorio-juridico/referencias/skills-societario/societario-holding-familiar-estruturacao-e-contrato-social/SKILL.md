---
name: "societario-holding-familiar-estruturacao-e-contrato-social"
description: "Estrutura a análise e a minuta de holding familiar conforme objetivos, patrimônio, sucessores e governança, com separação entre sociedade, doação, usufruto, registros e efeitos tributários efetivamente aplicáveis. Use quando: Quando família pretende organizar gestão patrimonial e sucessão e precisa comparar uma holding com outras alternativas, sem promessa de blindagem, controle vitalício automático, eliminação de inventário ou economia tributária universal."
---

# 7 — Holding Familiar — Estruturação e Contrato Social (Societário)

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

Estrutura a análise e a minuta de holding familiar conforme objetivos, patrimônio, sucessores e governança, com separação entre sociedade, doação, usufruto, registros e efeitos tributários efetivamente aplicáveis.

## Quando usar

Quando família pretende organizar gestão patrimonial e sucessão e precisa comparar uma holding com outras alternativas, sem promessa de blindagem, controle vitalício automático, eliminação de inventário ou economia tributária universal.

## Prompt

Atue como advogado brasileiro de direito societário e sucessório. Estruture a análise e as minutas necessárias pelo framework P.A.C.E.F., preservando as cinco etapas. Não declare patrimônio transferido, doação concluída, tributo apurado, imunidade reconhecida ou regularidade sem documentos. Identifique lacunas e decisões antes de preparar versão para assinatura; nenhuma simulação de dados pessoais, matrícula, consulta ou laudo.

ETAPA 1: PROBLEMATIZAÇÃO
<analise_estrutura>
Defina objetivo, composição e uso do patrimônio, riscos reais, beneficiários, regime de bens, domicílios fiscais, residência de envolvidos, dívidas/garantias e tempo da sucessão. Compare manter bens em pessoa física, sociedade existente e nova estrutura. Holding descreve atividade, não tipo: justifique limitada inclusive unipessoal ou S.A. pelos direitos, custos, registros e governança, sem afirmar sigilo absoluto da limitada ou dividendos garantidos de qualquer preferencial.
Leia matrículas, titularidade, ônus, contratos, atos societários e declarações fiscais. Bens da sociedade não se tornam bens pessoais de quotistas. Verifique se os fundadores podem dispor e quais consentimentos exigem CC 977/1.647 e o regime patrimonial.
Sócio menor não implica autorização judicial para todo ato. Diferencie empresário incapaz do art. 974, §§ 1º/2º, da participação societária do § 3º: incapaz não administra, capital deve estar integralizado e representação/assistência precisa ser adequada. Examine conflito de interesses, curador especial e atos além da administração ordinária sob arts. 1.689 a 1.693, com autorização judicial quando necessária.
</analise_estrutura>

ETAPA 2: ANÁLISE JURÍDICA
<fundamentos_juridicos>
Aplique o tipo societário e os arts. 1.052 a 1.087 do CC quando limitada, com regras atuais de administração e quórum. O art. 1.055 trata de capital/avaliação, o art. 1.057 de cessão na omissão contratual e o art. 1.058 de remisso; não criam preferência geral ou impenhorabilidade. Art. 1.062 trata de investidura do administrador, não fundamento completo de responsabilidade.
Examine doação, aceitação, adiantamento de legítima, reversão e limites dos arts. 538 a 549, com colação, reserva para subsistência e respeito à legítima (arts. 1.789/1.845 a 1.848). Não aplique uma restrição testamentária como requisito universal de toda liberalidade. Inalienabilidade/impenhorabilidade/incomunicabilidade exigem suporte válido e limites próprios; proibição contratual de ceder não torna quotas imunes à penhora. Considere CC 50/158 a 165 e CPC 861, sem permitir fraude, esvaziamento ou desaparecimento de garantias.
Na doação com usufruto, examine arts. 1.390 a 1.411 e atos próprios: frutos, voto, administração, extinção, acrescer entre usufrutuários e eficácia perante sociedade/terceiros devem ser expressos. Não presuma que reserva de usufruto assegure automaticamente controle societário vitalício. Na S.A., o art. 114 exige regulamentação do voto no gravame ou prévio acordo entre proprietário e usufrutuário.
</fundamentos_juridicos>

ETAPA 3: CONSTRUÇÃO DAS CLÁUSULAS E CENÁRIOS
<clausulas_essenciais>
Delimite entrada/saída, cessão e preferência efetivamente pactuada; administração e fiscalização; matérias reservadas/quóruns; prestação de contas; distribuição de resultados com suporte contábil; conflito; falecimento e ingresso ou liquidação de sucessores; apuração de haveres; solução de impasse e disputas. Direito econômico, voto e cargo de administrador são dimensões diferentes. Remuneração de trabalho/gestão e distribuição de lucro têm causas distintas.
Se houver doação, prepare instrumento separado ou articulado ao contrato, com quotas identificadas, aceite/poderes, usufruto e eventuais restrições/reversão válidas. Não use cláusula genérica de impenhorabilidade para blindar quota de menor ou garantia contra credores preexistentes. Não prometa eliminação da sucessão: quotas ainda pertencentes ao falecido integram o acervo; doações e bens remanescentes precisam de análise sucessória.
Compare tributos por operação e beneficiário: integralização onerosa não equivale a doação. Art. 23 da Lei 9.249/1995 permite à pessoa física integralizar pelo valor declarado ou de mercado, com ganho tributável na diferença legal; isso não fixa automaticamente base de ITBI/ITCMD nem afasta dever registral de transferência do imóvel.
Para ITBI na realização de capital, confronte Temas 796 e 1348 do STF: o mérito do 1348 já foi julgado em outubro de 2026, indiferente à atividade preponderantemente imobiliária, preservado o limite do capital integralizado e o exame de fraude/simulação. Não aplique a mesma conclusão a toda reorganização, compra de imóvel ou parcela excedente; verifique procedimento, alcance e situação atual do precedente sem inventar trânsito.
Na doação de quotas, não use a localização dos imóveis da sociedade ou o domicílio do donatário como regra geral automática. Confronte LC 227/2026, especialmente arts. 147 a 159, e lei do ente competente: se doador domiciliado no Brasil, para bens móveis/direitos a competência é do seu domicílio; exterior exige as hipóteses específicas. A base de quotas segue art. 154 e legislação local, não necessariamente valor nominal/contábil. Diferencie avaliação tributária de apuração judicial de haveres, que tem finalidade/regime próprios.
Analise progressividade, momento, usufruto e consolidação conforme hipótese, anterioridade e lei local; não afirme que toda extinção de usufruto é tributada ou dispensada. Compare também manutenção, alienação, rendas e distribuição de lucros no regime efetivo da sociedade. A Lei 15.270/2025 alterou a tributação desde 2026: arts. 6º-A/16-A/16-B da Lei 9.250 e art. 10 da Lei 9.249 têm destinatários, bases, exceções e transição distintos. Não prometa dividendos universalmente isentos ou economia sem cálculo e documentação.
</clausulas_essenciais>

ETAPA 4: EXPOSIÇÃO ESTRUTURADA
Redija contrato/estatuto adequado ao tipo: partes e poderes; denominação/sede; objeto real; capital, titularidade e avaliação dos bens; integralização e registros; quotas/ações e cessão; administração e remuneração; deliberações e contas; resultados; articulação com doação/usufruto; sucessão e haveres; dissolução; solução de conflitos e foro/arbitragem válidos. Identifique anexos de bens, versões de documentos e decisões negociais. Não complete declarações de integralização, consentimento ou avaliação que ainda não ocorreram.

ETAPA 5: FORMULAÇÃO FINAL
<checklist_validacao>
Confira objetivos e alternativas; tipo e custo total; propriedade/ônus/consentimentos; capital e avaliação; incapazes e representação; doação/legítima/subsistência; usufruto e voto; administração e quóruns; tributos por fato gerador/competência/data; registros; sucessão/saída; pendências e responsáveis. Holding não torna inventário extrajudicial automaticamente cabível. Confronte CPC 610 e Resolução CNJ 35 atual, incluindo as condições da Resolução 571/2024 para incapazes/testamento e art. 15 alterado pela Resolução 695/2026: escritura de inventário/partilha não condicionada ao prévio ITCMD, sem dispensar obrigação fiscal ou controles pertinentes. Não transplante essa regra para toda doação ou registro imobiliário.
Entregue análise comparativa, mapa patrimonial, minutas condicionadas à prova e plano de implementação. O advogado e o responsável contábil/tributário devem conferir dados e consequências antes dos atos efetivos.
</checklist_validacao>

DADOS DO CASO:
**FAMÍLIA / FUNDADORES:**
- Sócio 1: [nome, CPF, estado civil, regime de bens, idade]
- Sócio 2: [nome, CPF, estado civil, regime de bens, idade]
- Herdeiros que serão quotistas: [nomes, CPF, idade]
- Há menores de idade? [sim/não]

**O PATRIMÔNIO:**
- Imóveis a integralizar: [endereço, valor de mercado, matrícula]
- Quotas/participações em outras empresas: [empresa, CNPJ, % de participação, valor]
- Investimentos financeiros: [tipo, valor : se serão integralizados]
- Outros bens: [descreva]

**OBJETIVOS:**
- Objetivo principal: [sucessão | proteção patrimonial | gestão centralizada | redução tributária | todos]
- Há intenção de doação com reserva de usufruto? [sim/não]
- Os fundadores querem manter o controle em vida? [sim : como]

**TIPO SOCIETÁRIO:**
- Preferência: [LTDA | SA | deixar ao critério do advogado]
- Estado de registro: [UF]

**GOVERNANÇA:**
- Quem administrará a holding? [sócio fundador | filho | administrador profissional]
- Frequência das reuniões: [anual | semestral | trimestral]

**INFORMAÇÕES ADICIONAIS:**
- Observações: [qualquer informação relevante]

## Dicas

• Holding organiza participação e gestão; o resultado depende de patrimônio, credores, família e custos, sem blindagem ou economia automáticas.
• Na doação de quotas por doador domiciliado no Brasil, a competência geral é do domicílio do doador. Confira hipóteses internacionais, LC 227 e lei estadual/distrital.
• Usufruto não assegura por si só voto e administração. Redija os direitos e sua publicidade, diferenciando limitada e S.A.
• Menor quotista e empresário incapaz têm regimes diferentes; integralização, representação e conflito de interesses precisam ser examinados.
• A sucessão pode envolver quotas, colação e outros bens. Inventário extrajudicial e tributação possuem requisitos próprios, atualizados, sem dispensa pelo nome da estrutura.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
