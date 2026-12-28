---
name: "contratos-contrato-de-trespasse-compra-e-venda-de-estabelecimento-empresarial"
description: "Elabora trespasse com identificação do estabelecimento e ativos, preço e fechamento, publicidade e credores, separando sucessão civil, tributária e trabalhista e os consentimentos específicos de contratos e direitos. Use quando: Quando se negocia a transferência de estabelecimento empresarial físico ou virtual, para conferir ativos, passivos, contratos, trabalhadores, poderes, publicidade, condições de fechamento e responsabilidade entre vendedor e comprador."
---

# 100026 — Contrato de Trespasse — Compra e Venda de Estabelecimento Empresarial (Contratos)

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

Elabora trespasse com identificação do estabelecimento e ativos, preço e fechamento, publicidade e credores, separando sucessão civil, tributária e trabalhista e os consentimentos específicos de contratos e direitos.

## Quando usar

Quando se negocia a transferência de estabelecimento empresarial físico ou virtual, para conferir ativos, passivos, contratos, trabalhadores, poderes, publicidade, condições de fechamento e responsabilidade entre vendedor e comprador.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

OBJETO E PERÍMETRO. Obtenha partes/poderes/cliente, objeto e operação, documentos e datas, estabelecimento e atividade, ativos tangíveis/intangíveis e titularidade/ônus, contratos, pessoal, licenças e registros, passivos/credores e bens remanescentes do alienante, preço/condições e finalidade. CC 1.142 a 1.149: estabelecimento é complexo organizado e não se confunde com o local físico/virtual, venda de quotas, imóvel isolado ou qualquer inventário avulso. Defina ativos e exclusões por anexo, estoques e método de conferência, créditos/contratos/dados, transição e entrega. Nome empresarial não é alienável como bem comum: CC 1.164 permite uso pelo adquirente nos requisitos do parágrafo único. Marca, nome fantasia/domínio, licenças, alvarás, CNPJ e autorizações não se transferem todos automaticamente pelo trespasse; qualificar cada item e providência.

PASSIVOS E CREDORES. Art. 1.146: adquirente responde por débitos anteriores regularmente contabilizados; devedor primitivo permanece solidariamente obrigado por UM ANO, com marcos distintos para vencidos (publicação) e demais (vencimento). Não regra civil universal de solidariedade eterna ou exclusão de toda obrigação não contabilizada: tributos, trabalho, consumo e demais regimes têm pressupostos próprios. Due diligence deve cotejar livros, contratos, contingências, processos e certidões pertinentes e atuais, com limites/exceções reveladas, não certidão negativa universal como blindagem ou prova de ausência de todo passivo.
Art. 1.145 aplica-se se não restarem bens suficientes ao alienante: pagamento de todos os credores ou consentimento expresso/tácito em trinta dias da notificação, com prova e requisitos. Não todo silêncio em negociação vale consentimento, nem assinatura ou escrow substitui universalmente a proteção de credores. Art. 1.144 tem averbação e publicação para terceiros; conferir forma/regime registral atual e eventuais dispensas efetivamente aplicáveis, sem dispensar o ato por rótulo ME/EPP ou afirmar eficácia externa só por assinatura. Validade interna, eficácia, publicidade e passivos não são sinônimos.

TRIBUTOS E TRABALHO. CTN 133: aquisição e continuidade da exploração, tributos relativos ao estabelecimento e devidos até o ato, integral ou subsidiária conforme cessação/prosseguimento/nova atividade e marco de seis meses. Não usar só CNPJ, cláusula sem passivos ou rateio do preço para afastar sujeição legal. Alienação judicial em falência ou filial/UPI em recuperação tem exceções e ressalvas dos §§1º/2º, além dos requisitos da Lei 11.101, arts. 60/60-A/141/142; não toda venda por empresa em recuperação é aquisição judicial sem sucessão. Identificar modalidade, decisão/plano, adquirente/vínculos e fraude, sem certificar imunidade.
CLT 10/448/448-A: caracterização da sucessão e direitos/contratos dos empregados, sucessor pelas obrigações inclusive anteriores e solidariedade da sucedida se fraude comprovada no âmbito legal. Não dispensa automática, transferência de todo trabalhador por lista sem fatos ou perda de direitos por quitação empresarial. Retenção/indenização internas não vinculam trabalhador/Fisco e precisam de escopo, prova, duração, garantias e procedimento. Dois anos de escrow não são proteção universal de passivo trabalhista nem prescrição de todo crédito a contar do trespasse; contratos ativos, ciência, fatos e prazos próprios alteram a análise.

CONTRATOS, CRÉDITOS E RESTRIÇÕES. Art. 1.148: salvo disposição contrária, sub-rogação em contratos de exploração sem caráter pessoal; justa causa e noventa dias da publicação com responsabilidade do alienante nos termos legais. Conferir contrato e regime especial: locação exige Lei 8.245, art. 13, consentimento prévio escrito e seus mecanismos, não mera demora ou trespasse substituindo anuência necessária. Contratos públicos, concessões, franquia, bens gravados e licenças têm regras próprias. Créditos do estabelecimento seguem art. 1.149/publicação e pagamento de boa-fé ao cedente; não copiar toda regra de cessão isolada sem norma especial. Dados/clientela exigem base e finalidade, não domínio sobre clientes ou transferência livre de dados.
Art. 1.147: vedação de concorrência por cinco anos na falta de autorização expressa; arrendamento/usufruto têm período próprio. Definir alcance/objeto e consequências lícitas sem afirmar prazo único de um/dois anos ou proibição de qualquer atividade econômica. CADE, restrições e normas setoriais dependem do negócio real; contratação não certifica aprovação.

MINUTA E FECHAMENTO. Redigir partes/poderes, objeto/perímetro/exclusões e inventário, preço/alocação/ajuste e pagamento, diligência e declarações com exceções, consentimentos/credores/publicidade, condições precedentes, transição/entrega e trabalhadores, passivos e indenização interna, retenção/garantia/escrow quando escolhido, PI/dados/sigilo, não concorrência, prazo/resolução e acerto, comunicação/conflitos/assinaturas. Não prometer passagem automática de alvará, contrato, imóvel, CNPJ, título ou licença; cada condição precisa de responsável, evidência e prazo. Entregar minuta e lista de fechamento/documentos/providências, com riscos priorizados, sem declarar registro, quitação, entrega, pagamento ou ausência de passivos comprovados só por redação.

INPUT: objeto/operação, partes/poderes, estabelecimento/atividade e inventário, titularidade/ônus, contratos e empregados, passivos/credores e ativos remanescentes, preço/garantias, diligência e data de fechamento.

## Dicas

• CC 1.146 distingue responsabilidade do adquirente e um ano de solidariedade do alienante, com marcos próprios; outros regimes não seguem automaticamente a regra civil.
• Estabelecimento não é apenas ponto físico; quotas, nome empresarial, CNPJ, imóveis e licenças exigem qualificação própria.
• Publicidade e proteção de credores não são supridas universalmente por assinatura, certidão ou escrow.
• Locação e contratos especiais têm requisitos próprios; art. 1.148 não dispensa toda anuência.
• Não há prazo universal de dois anos para retenção e passivos trabalhistas. Sucessão fiscal/trabalhista e venda judicial precisam de fatos e requisitos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
