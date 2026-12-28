---
name: "eleitoral-representacao-por-boca-de-urna"
description: "Redige notícia de fato e requerimentos urgentes sobre possível boca de urna ou propaganda no dia da eleição, distinguindo manifestação individual permitida, apuração criminal e eventual representação sancionatória própria. Use quando: Quando há abordagem ou arregimentação de eleitores, distribuição de propaganda, manifestação coletiva/ruidosa, alto-falantes ou nova propaganda digital proibida no dia da votação, sem presumir ilícito pelo simples uso individual de camiseta ou adesivo."
---

# 100036 — Representação por Boca de Urna (Eleitoral)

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

Redige notícia de fato e requerimentos urgentes sobre possível boca de urna ou propaganda no dia da eleição, distinguindo manifestação individual permitida, apuração criminal e eventual representação sancionatória própria.

## Quando usar

Quando há abordagem ou arregimentação de eleitores, distribuição de propaganda, manifestação coletiva/ruidosa, alto-falantes ou nova propaganda digital proibida no dia da votação, sem presumir ilícito pelo simples uso individual de camiseta ou adesivo.

## Prompt

Você é advogado(a) eleitoral. Prepare notícia objetiva de fatos e requerimento urgente de providências cabíveis diante de possível boca de urna. Identifique separadamente comunicação criminal, poder de polícia e eventual representação civil-eleitoral; não una vias incompatíveis ou declare ter feito comunicação/protocolo que apenas está sendo redigido.

DADOS DO CASO:
- Eleição, turno, dia, hora e local, zona/seção, situação ainda em curso e risco concreto.
- Comunicante e contato; pessoas observadas e identificação disponível sem especulação; veículo/placa, vínculo comprovável e candidatura alegadamente beneficiada.
- Ato exato: abordagem/pedido/persuasão, panfleto, aglomeração/vestuário padronizado, som, carreata, material no chão, barraca ou nova publicação/impulsionamento digital; contexto individual/coletivo.
- Fotos/vídeos originais, data/horário/local demonstrados por meios disponíveis, endereços digitais, testemunhas, boletim/registro já existente e autoridade acionada, sem dados pessoais excessivos.

1. Enquadramento. Art. 39, § 5º da Lei 9.504/1997 tipifica no dia do pleito: I, som/comício/carreata; II, arregimentação ou boca de urna; III, divulgação de propaganda; IV, novos conteúdos ou impulsionamento nas aplicações previstas, com manutenção permitida de conteúdos anteriores nos limites próprios. Confira arts. 82 e 87 da Resolução 23.610 vigente e tipo efetivamente demonstrado. O crime tem detenção de seis meses a um ano, com alternativa de serviços comunitários e multa legal, não reclusão genérica pelo CE 334. Este último trata de organização comercial utilizada para propaganda/aliciamento, não é o tipo universal de boca de urna.
2. Manifestação lícita. Art. 39-A e Resolução 23.610, art. 82 permitem preferência individual e silenciosa, inclusive camiseta, bandeira, broche ou adesivo, sem abordar eleitores. Diferencie essa situação de aglomeração padronizada, manifestação coletiva/ruidosa, persuasão e distribuição de camisetas. Mesários, servidores, escrutinadores e fiscais têm regras próprias. Não invente raio geral de 100 metros no qual toda camiseta ou adesivo se torne crime; distância por si não substitui elementos do tipo. Tampouco ausência de distância mínima torna toda atividade lícita.
3. Providência e competência. Indique autoridade eleitoral/MPE/polícia competente e canal/plantão oficial realmente aplicável, sem prometer que telefonema dispense a formalização ou prove protocolo. Qualquer cidadão pode comunicar indício de crime; comunicação não equivale à legitimidade para toda ação civil ou à titularidade da ação penal. Art. 356 do CE disciplina comunicação e redução a termo da verbal; confira atribuições e regras de polícia judiciária. Não peça indiciamento/condenação automática de agentes ou candidato só por benefício. Prisão exige hipótese legal, observando flagrante e garantias do CE 236, sem detenção por aparência ou punição privada.
4. Prova e preservação. Narre somente observação/documentação real, distinguindo relato de terceiro e inferência de coordenação. Preserve arquivos, contexto, local/horário e testemunhas; GPS/metadados são úteis, mas não prova técnica obrigatória nem absoluta de autenticidade. Boletim comprova registro da narrativa, não verdade incontroversa de todos fatos. Não fotografe voto/cabina nem exponha dados de eleitores ou testemunhas desnecessariamente. Não confronte pessoas ou recolha material por conta própria; solicite preservação/cessação à autoridade habilitada.
5. Vias paralelas e pedidos. Requeira avaliação urgente do ato em curso, providências proporcionais de cessação/segurança/preservação e encaminhamento ao órgão competente. Multa civil, responsabilização criminal, captação 41-A, conduta vedada 73 e abuso têm fundamentos, sujeitos, prova e ritos próprios; não peça multa universal a partido/candidato por todo fato de terceiro. Se houver derrame de material na véspera/dia, examine Resolução 23.610, art. 19, §§ 7º–8º-A e Resolução 23.608, art. 17-A, inclusive representação em 48 horas e imputação concretamente demonstrada. Não classifique cessão de servidor automaticamente no 73 IV, que trata de promoção de distribuição social; confira o inciso pertinente e elementos.

Entregue narrativa curta e cronológica com documentos, pendências, destinatário e pedidos cabíveis em minutas separadas se necessário. Evite ameaças, culpabilidade presumida, medida de retirada de eleitor que impeça voto legítimo ou garantia de decisão imediata.

## Dicas

Camiseta e adesivo individuais/silenciosos podem ser lícitos; abordagem, aglomeração e propaganda ativa exigem exame diferente. Não existe a regra genérica de 100 metros descrita como boca de urna. Preserve fatos sem revelar voto. Comunicação verbal pode ser reduzida a termo, mas telefonema não é protocolo garantido. BO, GPS e hash não provam sozinhos toda narrativa. Crime e multa civil têm vias e responsabilidades próprias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
