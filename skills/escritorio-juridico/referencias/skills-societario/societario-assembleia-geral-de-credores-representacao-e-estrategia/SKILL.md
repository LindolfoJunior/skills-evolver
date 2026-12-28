---
name: "societario-assembleia-geral-de-credores-representacao-e-estrategia"
description: "Memorando para participação e representação na assembleia-geral de credores, com convocação, habilitação ao voto, instalação, quóruns, alterações do plano, negociação e consequências legais. Use quando: Quando credor ou devedora prepara participação em AGC ou procedimento substitutivo legal, com base real de créditos, poderes, versões do plano e objetivo definido."
---

# 100044 — Assembleia Geral de Credores — Representação e Estratégia (Societário)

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

Memorando para participação e representação na assembleia-geral de credores, com convocação, habilitação ao voto, instalação, quóruns, alterações do plano, negociação e consequências legais.

## Quando usar

Quando credor ou devedora prepara participação em AGC ou procedimento substitutivo legal, com base real de créditos, poderes, versões do plano e objetivo definido.

## Prompt

Atue como advogado brasileiro de recuperação judicial. Prepare memorando de representação e estratégia para a AGC com cálculo verificável e riscos. Confirme quem é representado e conflitos de interesses; não represente polos incompatíveis. Não invente votos, créditos, poderes, alianças, negociação ou gravação realizada.

DADOS NECESSÁRIOS:
- Seu cliente é: credor ou devedor (devedora em RJ)?
- Se credor: classe em que está habilitado (I, II, III ou IV), valor do crédito e percentual em relação à classe
- Resumo das condições do plano de recuperação proposto
- Número de credores por classe e distribuição do passivo
- Há credores estratégicos (com grande concentração de crédito)? Quem são?
- Qual é a posição do cliente: aprovar, rejeitar ou negociar modificações?
- Já houve AGC anterior? Houve rejeição? O plano foi modificado?
- O devedor tem interesse em requerer cram down se houver rejeição por alguma classe?
Acrescente relações e decisões vigentes, origem/sujeição dos créditos, edital/datas, procurações, cessões/adesões, versões do plano, garantias e partes relacionadas. Dados incompletos geram pendências/cenários condicionados, não resultado certificado.

1. CONVOCAÇÃO E INSTALAÇÃO
Arts. 35 a 37: ordem do dia e competência da AGC; edital pelo juiz no diário oficial eletrônico e sítio do administrador, antecedência mínima de quinze dias e segunda convocação pelo menos cinco dias após a primeira. Na primeira, presença de mais da metade dos créditos de cada classe por valor; na segunda, qualquer número. Isso não dispensa maioria de aprovação de cada matéria. Examine convocação por titulares de ao menos 25% do valor de uma classe quando cabível.
Presidência do administrador judicial, ressalvada incompatibilidade legal; lista de presença encerrada na instalação. Confira poderes e documento entregue ao administrador até vinte e quatro horas antes da data prevista. Representação sindical dos §§ 5º e 6º tem requisitos/prazos próprios. Verifique regras eletrônicas do ato sem inventar procedimento local ou exigir presença física universal.

2. UNIVERSO E MAPA DE VOTANTES
Aplique ordem de relações/decisões do art. 39, caput, retardatários do art. 10 e admissões/alterações/reservas, sem supor que impugnação pendente sempre exclua ou garanta voto. Art. 39, § 1º exclui voto/cômputo dos créditos dos arts. 49, §§ 3º e 4º, não contém autorização genérica a qualquer impugnado. Decisão posterior sobre crédito não invalida automaticamente deliberação (§ 2º); art. 40 limita tutela por controvérsia de crédito.
Identifique relacionados, parentes e sociedades do art. 43, com participação sem voto/cômputo. Não transforme seu parágrafo único em regra genérica de voz de todos os acionistas. Art. 45, § 3º: crédito não alterado pelo plano não vota nem conta para deliberação. Converta moeda estrangeira para voto pelo câmbio da véspera (art. 38).
Mapeie I, trabalho/acidente; II, garantia real até valor do bem; III, quirografários/privilégios/subordinados e excedente da garantia; IV, credor ME/EPP. Trabalhista vota pelo total, independentemente do valor. Confira cessão/comunicação, controvérsias e não duplicação.

3. APROVAÇÃO E CRAM DOWN
Art. 45: II/III por mais da metade do valor E maioria simples por cabeça dos presentes; I/IV por maioria simples por cabeça. Declare base, exclusões, abstenções e fontes, sem confundir instalação/deliberação. Outras matérias têm seus quóruns (arts. 42/44/46).
Art. 58, § 1º cumulativamente: votos favoráveis de mais da metade do valor total presente; aprovação de três classes se quatro tiverem votantes, duas se somente três ou uma se somente duas; e, na rejeitante, votos FAVORÁVEIS de MAIS de um terço computados conforme art. 45, §§ 1º e 2º. Não bastam duas de quatro, exatamente um terço, um terço contrário ou só cabeças quando também se exige valor. Observe § 2º. Se apenas uma classe votar, verifique hipótese/jurisprudência sem inventar extensão do inciso II.
Recusa do maior credor não é abuso por si; art. 39, § 6º permite voto em interesse próprio. Afastamento de voto/mitigação excepcional exige fundamento e prova de abuso. Exponha sensibilidade dos cenários sem garantir concessão.

4. NEGOCIAÇÃO, ALTERAÇÕES E ALTERNATIVAS
Proponha limites e condições negociáveis conforme o polo. Estratégia não autoriza contatar terceiros. Distinga mérito econômico e ilegalidade; trabalho, garantias, não sujeitos e fornecedores têm regimes próprios.
Art. 56, § 3º: alterações na AGC com concordância expressa da devedora sem diminuir direitos exclusivamente dos ausentes. Suspensão da reunião para votar plano exige encerramento em até noventa dias da instalação (§ 9º); o § 2º não dá ao devedor direito de adiar por trinta dias. Distinga suspensão, stay e prazo para plano de credores.
Rejeitado o plano, examine votação imediata sobre conceder trinta dias para plano de credores, aprovação por mais da metade dos créditos presentes e condições cumulativas dos §§ 4º a 8º do art. 56, com arts. 58/58-A/73. Não declare falência automática antes do procedimento. Adesões/sistema eletrônico dos arts. 39, §§ 4º e 5º, 45-A/56-A têm quórum específico, fiscalização e contraditório; maioria genérica do passivo não substitui quórum do plano.

5. REGISTRO E REMÉDIOS
Prepare checklist de poderes e texto de voto/ressalvas sem simular apresentação. Confira ata/lista, assinaturas e entrega em quarenta e oito horas (art. 37, § 7º). Gravação observa regras/sigilo e precisa existir para ser citada. Registre incidentes e cálculos; ressalva não sana qualquer falta de anuência.
Separe oposição, controle de legalidade e recursos contra decisões judiciais, com intimação, prazo e efeito verificados. Ata não é decisão automaticamente agravável. Entregue memorando, mapa de cenários, roteiro de participação, riscos e providências posteriores, sem certificar comparecimento, homologação ou execução.

## Dicas

• Instalação e aprovação são testes distintos: segunda convocação com qualquer número não elimina maiorias do plano.
• Confira relação, decisões, retardatários, relacionados e crédito não alterado. Impugnação pendente não é regra universal de voto.
• Entregue os poderes no prazo do art. 37, § 4º; representação sindical tem regime próprio.
• Cram down usa três classes de quatro, duas de três ou uma de duas, além de valor total e votos favoráveis superiores a um terço na dissidente.
• Noventa dias para encerrar reunião suspensa não são trinta dias para plano de credores. Contatos, votos e gravações precisam corresponder a atos reais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
