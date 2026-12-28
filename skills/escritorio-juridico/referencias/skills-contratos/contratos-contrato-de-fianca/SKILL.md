---
name: "contratos-contrato-de-fianca"
description: "Elabora ou revisa fiança escrita com obrigação garantida, limites, poderes, outorga quando necessária, benefício de ordem e exoneração, distinguindo prorrogação, aditamento e regime locatício sem garantia patrimonial fictícia. Use quando: Quando terceiro assume garantia pessoal de dívida de locação, mútuo, fornecimento ou serviço, para escolher e delimitar riscos do fiador, consentimentos, duração e consequências do descumprimento."
---

# 100023 — Contrato de Fiança (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora ou revisa fiança escrita com obrigação garantida, limites, poderes, outorga quando necessária, benefício de ordem e exoneração, distinguindo prorrogação, aditamento e regime locatício sem garantia patrimonial fictícia.

## Quando usar

Quando terceiro assume garantia pessoal de dívida de locação, mútuo, fornecimento ou serviço, para escolher e delimitar riscos do fiador, consentimentos, duração e consequências do descumprimento.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

INTAKE. Leia contrato principal e aditivos, obrigação e saldo, sujeitos/poderes, fiador PF/PJ e autorizações societárias, estado civil/regime e documentos, data/duração, garantias concorrentes, notificações e objetivo. Fiança, aval, solidariedade e garantia real são distintos; não os combinar por rótulo ou presumir fiança de administrador em nome próprio porque assinou pela empresa. CC 818 a 839 exige escrita e interpretação restrita; fiança pode ser dada sem anuência do devedor, mas não sem vontade/poder do garantidor.

EXTENSÃO E BENEFÍCIOS. Identifique dívida atual ou futura, cuja exigibilidade contra fiador depende de se tornar certa e líquida, valor máximo, obrigações, acessórios e prazo. Art. 822 inclui despesas judiciais desde a citação do fiador no regime ali previsto, não qualquer despesa ilimitada anterior. Art. 823 limita garantia mais onerosa ao principal. Benefício de ordem do art. 827 não obriga sempre a processar primeiro o devedor nem impede demanda conjunta: examinar alegação até contestação e indicação de bens nos requisitos legais. Renúncia expressa, obrigação como principal pagador/solidário e insolvência/falência têm hipóteses próprias no art. 828; renunciar à ordem não torna automaticamente todo fiador devedor principal em todos os demais efeitos. Escolher e explicar, sem recomendar renúncia por padrão. Pluralidade de fiadores, divisão, quotas e sub-rogação seguem arts. 829 a 834.

CONSENTIMENTO E PATRIMÔNIO. CC 1.647 a 1.650: verificar necessidade de outorga, regime, suprimento judicial e quem pode invocar o vício; assinatura do cônjuge como anuente não o faz automaticamente cofiador. Súmula 332/STJ trata ineficácia total da garantia sem autorização necessária; não ignorar essa orientação em favor de frase genérica de simples anulabilidade. Não exigir outorga em toda união estável ou separação absoluta sem examinar hipótese/jurisprudência aplicável. Conferir representação e interesse/poderes de fiador PJ, sem imóvel oferecido ficticiamente ou renúncia universal a impenhorabilidade.
Lei 8.009, art. 3º, VII, e Tema 1.127/STF admitem penhora de bem de família de fiador locatício residencial ou comercial, no âmbito da exceção; não penhora garantida em toda execução, nem imunidade absoluta de todo bem em outras fianças. Confrontar titularidade, direitos de terceiro, obrigação e demais exceções legais. Declaração de ciência de risco não cria garantia real sobre imóvel.

TEMPO E EXONERAÇÃO. Distinguir prazo contratual, prorrogação automática prevista, aditamento que amplia obrigações e moratória. Súmula 656/STJ admite cláusula de prorrogação automática e exige notificação de exoneração; Pela Súmula 214, o fiador não responde por obrigações de aditamento ao qual não anuiu. Não equiparar simples continuidade prevista a toda novação/moratória do art. 838. Art. 835 geral tem sessenta dias após notificação; locação tem regras especiais dos arts. 12/39/40 da Lei 8.245, inclusive cento e vinte dias quando incidentes, e não sessenta dias universais. Não perpetuar fiador nem dispensar exame da cláusula e comunicação.
Examinar arts. 836 a 839: herdeiros respondem nos limites temporal/patrimonial da herança; exceções próprias; moratória sem consentimento, prejuízo à sub-rogação e dação nos termos legais; art. 839 exige benefício invocado e prova da suficiência dos bens indicados no marco pertinente. Não simples dissolução automática por qualquer tolerância ou atraso do credor.

ENTREGA. Minuta própria ou cláusula com sujeitos, principal e limites, benefício de ordem/divisão e opção informada, prazo/aditivos, consentimentos, notificações, sub-rogação, exoneração e litígios/assinaturas. Anexe checklist de poderes, estado civil, capacidade e evidência de comunicação, sem coletar dados excessivos ou certificar solvência. Se locação, conferir garantia única e regras especiais; se obrigação principal inválida ou regime particular, analisar efeitos e art. 824 antes de prometer cobertura.

INPUT: contrato principal/aditivos, credor/devedor/fiador, obrigação e valor, prazo, garantias, regime de bens/poderes, benefícios escolhidos, notificações e finalidade.

## Dicas

• Benefício de ordem tem ônus e momento próprios; sua presença não impede sempre cobrar fiador e devedor juntos.
• Renúncia à ordem e assunção como principal pagador são escolhas diferentes, sem apagar todas as proteções legais.
• Prorrogação prevista, aditamento e moratória exigem análises distintas das Súmulas 656/214 e art. 838.
• Sessenta dias do CC 835 não substituem os prazos especiais locatícios quando incidentes.
• Outorga necessária e risco do bem de família devem ser explicados; assinatura de anuência não cria cofiador ou hipoteca.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
