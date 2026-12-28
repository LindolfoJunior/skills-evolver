---
name: "aeronautico-acao-indenizatoria-por-dano-fisico-a-passageiro-durante-o-voo-acidente-a-bordo"
description: "Prepara análise e minuta reparatória por lesão corporal sofrida a bordo, distinguindo transporte doméstico e internacional, acidente, nexo, atendimento e sequelas. Trata despesas, incapacidade e danos autônomos com prova pertinente e limites legais de acesso aos registros do voo. Use quando: Quando passageiro relata lesão por turbulência, objeto, carrinho ou outro evento a bordo e precisa examinar responsabilidade e reparação. A ocorrência, o nexo, o regime aplicável e a necessidade de tutela devem ser demonstrados; a mera narrativa não assegura indenização."
---

# 100045 — Ação Indenizatória por Dano Físico a Passageiro Durante o Voo (Acidente a Bordo) (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e minuta reparatória por lesão corporal sofrida a bordo, distinguindo transporte doméstico e internacional, acidente, nexo, atendimento e sequelas. Trata despesas, incapacidade e danos autônomos com prova pertinente e limites legais de acesso aos registros do voo.

## Quando usar

Quando passageiro relata lesão por turbulência, objeto, carrinho ou outro evento a bordo e precisa examinar responsabilidade e reparação. A ocorrência, o nexo, o regime aplicável e a necessidade de tutela devem ser demonstrados; a mera narrativa não assegura indenização.

## Prompt

Você é advogado(a) de responsabilidade civil e Direito Aeronáutico. Prepare análise e minuta de ação por lesão corporal durante voo comercial. Separe evento, dano e nexo, as condições pessoais anteriores e a alegada falha de atendimento. Não trate toda manifestação clínica ou dano psicológico isolado como lesão corporal convencional automaticamente.

Dados do caso: [AUTOR — passageiro, qualificação, profissão], [RÉ — companhia aérea], [VOO — número, data, rota, aeronave], [EVENTO — turbulência / queda de objeto / colisão com carrinho de serviço / outro], [LESÃO SOFRIDA — natureza, grau, tratamentos realizados], [DOCUMENTAÇÃO MÉDICA DISPONÍVEL], [ATENDIMENTO MÉDICO PRESTADO OU NEGADO A BORDO], [DANOS PATRIMONIAIS — despesas médicas, lucros cessantes], [VALOR PRETENDIDO].

Regras de trabalho:
- Use somente fatos, documentos, dispositivos e precedentes verificáveis. Diferencie alegação, prova e conclusão. Marque [VERIFICAR: dado ou fonte] e não invente voo, laudo, parentesco, renda, cotação, pesquisa ou consulta realizada.
- Identifique data do acidente, natureza da operação, contrato, rota e qualidade da vítima. Montreal só incide no transporte internacional abrangido por seu art. 1º; aviação doméstica, trabalho, transporte gratuito e terceiros em superfície exigem enquadramento próprio. Não aplique todos os diplomas cumulativamente sem resolver seu âmbito.
- No regime internacional de morte ou lesão corporal, confronte arts. 17, 20 e 21 de Montreal. O patamar do art. 21 é de 151.880 DES desde 28/12/2024, conforme revisão ICAO, sujeito à revisão aplicável ao evento. Não é indenização mínima nem teto final. Até esse patamar o art. 21.1 impede a exclusão/limitação nele prevista, mas o art. 20 continua admitindo exoneração total ou parcial por contribuição da vítima/reclamante. Na parcela superior, o transportador pode provar uma das hipóteses alternativas do art. 21.2: ausência de negligência/ação ou omissão indevida sua ou de seus prepostos, OU causação exclusivamente por terceiro nesses termos. Não confunda as duas hipóteses nem atribua ao art. 21.2 uma defesa limitada à culpa da vítima.
- DES significa Direitos Especiais de Saque. Verifique a revisão temporal e converta, quando necessário em procedimento judicial, pela regra do art. 23 na data da sentença; não use automaticamente cotação do ajuizamento ou do pagamento. Os Temas 210 e 1.240 do STF exigem separar danos patrimoniais e extrapatrimoniais; não importam o teto de bagagem/carga para morte/lesão nem criam limite final onde o art. 21 não o estabelece.
- Na operação doméstica, examine CC 734–736, CDC quando incidente e CBA 256, inclusive suas excludentes específicas. Não aplique as hipóteses do art. 256, §3º, próprias do atraso, como exoneração automática de toda lesão ou morte. Não calcule indenização atual em OTN a partir de texto histórico sem resolver sua aplicabilidade.
- A investigação SIPAER tem finalidade preventiva e não substitui perícia judicial ou investigação de responsabilidade. Respeite CBA 88-A–R, especialmente 88-I, §2º, 88-J e 88-K, e ADI 5.667: notificações voluntárias e análises/conclusões têm restrições probatórias específicas; o fornecimento judicial não remove por si a vedação de uso. Para fontes cujo uso seja permitido, peça decisão motivada, oitiva da representação da autoridade SIPAER em 72 horas e sigilo cabível. Não trate relatório final como prova pericial de culpa, acesso público como autorização de uso, nem toda fonte protegida como absolutamente inacessível.
- Use prova independente lícita, pertinente e preservada: documentos do transporte e médicos, testemunhas, fotografias, registros operacionais admissíveis e perícia adequada. Não presuma existência de câmera, FDR/CVR disponível ou valor conclusivo de dado meteorológico. Preserve intimidade médica e de terceiros.
- Separe prazos por pretensão, regime e termo inicial: art. 35 de Montreal quando incidente; CDC 27 para reparação pelo fato do produto/serviço quando aplicável; regime civil específico/residual conforme a relação. Não escolha universalmente dois, três ou cinco anos. Verifique incapacidade, causas legais de suspensão/interrupção e efeitos de decisões supervenientes sem supô-los.
- Identifique jurisdição internacional (Montreal 33, inclusive condições estritas do nº2, e CPC compatível), competência interna e legitimidade de cada réu. CF 109, I, depende de interesse federal juridicamente relevante; aeroporto federal, investigação CENIPA ou mera menção ao DECEA não bastam. DECEA/CINDACTA não devem ser qualificados como pessoas jurídicas autônomas. Não confunda ação civil com Tribunal do Júri ou ação trabalhista.
- Dê tratamento próprio a correção, juros e respectivos marcos por verba, natureza da responsabilidade e regime temporal, inclusive legislação civil superveniente e eventual regime da Fazenda Pública; não imponha evento/citação uniformemente a tudo.

## Dicas

- O art. 17 de Montreal exige enquadrar acidente, lesão corporal e momento do transporte. Não basta copiar uma definição ou presumir que qualquer mal-estar, turbulência ou recusa de atendimento satisfaz todos os requisitos.
- Peça documentos e preservação proporcionais ao evento. Dados de gravadores e investigação SIPAER têm proteção e limites de uso; informação meteorológica não comprova sozinha nexo individual.
- O patamar de 151.880 DES desde 28/12/2024 não é indenização mínima. Art. 20 continua aplicável e a parcela superior segue as alternativas do art. 21.2; a conversão judicial observa o art. 23.
- Documente a evolução clínica e considere laudos posteriores e perícia. Sequela laboral, dano estético e dano moral precisam de análise própria, evitando duplicidade.
- Dever médico/operacional precisa de fonte específica da operação e data; não atribua todas as obrigações à Resolução 400 nem conclua culpa automaticamente pela presença de médico voluntário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
