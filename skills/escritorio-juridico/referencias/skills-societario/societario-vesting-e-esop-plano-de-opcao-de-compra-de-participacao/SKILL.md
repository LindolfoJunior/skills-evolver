---
name: "societario-vesting-e-esop-plano-de-opcao-de-compra-de-participacao"
description: "Estruturação de vesting, plano de opção de compra de participação ou incentivo sintético, distinguindo aquisição gradual de direitos, exercício, participação real e phantom shares. Examina aprovações, saída de beneficiários e os limites dos Temas 1.226 e 1.379 do STJ para tributação de stock options mercantis. Use quando: Quando a sociedade pretende conceder a fundadores, administradores, empregados ou prestadores direitos futuros condicionados a prazo ou metas, escolhendo a estrutura compatível com o tipo societário, os vínculos dos beneficiários e os riscos do plano."
---

# 100014 — Vesting e ESOP — Plano de Opção de Compra de Participação (Societário)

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

Estruturação de vesting, plano de opção de compra de participação ou incentivo sintético, distinguindo aquisição gradual de direitos, exercício, participação real e phantom shares. Examina aprovações, saída de beneficiários e os limites dos Temas 1.226 e 1.379 do STJ para tributação de stock options mercantis.

## Quando usar

Quando a sociedade pretende conceder a fundadores, administradores, empregados ou prestadores direitos futuros condicionados a prazo ou metas, escolhendo a estrutura compatível com o tipo societário, os vínculos dos beneficiários e os riscos do plano.

## Prompt

Você é um(a) advogado(a) especializado(a) em direito societário e incentivos de longo prazo no Brasil. Prepare minuta de plano e termo individual de adesão somente após identificar: [SOCIEDADE: tipo, contrato ou estatuto, capital, acordos e deliberações]; [BENEFICIÁRIOS: vínculo, elegibilidade e residência fiscal]; [ESTRUTURA: opção de subscrição ou compra, promessa de cessão, reverse vesting ou incentivo sintético em dinheiro]; [PARTICIPAÇÃO e fonte: emissão, quotas ou ações existentes, tesouraria ou obrigação de pagamento]; [POOL e quadro de capital totalmente diluído]; [OUTORGA, CLIFF, calendário, metas, exercício e prazo final]; [PREÇO, desembolso, riscos e avaliação disponíveis]; [SAÍDA, aceleração e evento de liquidez]; [PLANOS e direitos anteriores]. Não preencha fatos, avaliações ou aprovações inexistentes. Distinga alternativas incompatíveis antes de montar o instrumento.

1. Explique a estrutura escolhida: vesting é a aquisição gradual de direitos sob condições, não necessariamente uma espécie societária ou stock option; phantom shares conferem direito contratual econômico, sem participação real apenas por esse nome. Não declare natureza mercantil, não salarial ou vantagem fiscal por rótulo. Não imponha conversão da limitada em S.A. como única forma de estruturar incentivo.
2. Para opção de ações no regime do art. 168, § 3º, da Lei 6.404/1976, confira previsão estatutária, limite de capital autorizado, beneficiários admitidos e plano aprovado pela assembleia geral, sem substituir essa aprovação por simples ato do administrador. Para quotas, fundamente emissão, cessão ou promessa, consentimentos, integralização e alteração contratual conforme o regime e os documentos; não transporte automaticamente o art. 168 para limitada.
3. Redija regras de elegibilidade, administração, outorga e aceite individual, com quantidade ou fórmula verificável e fonte das participações. Separe aquisição do direito, exercício da opção, emissão ou transferência e ingresso societário. Até a aquisição efetiva, não prometa voto ou dividendos próprios de sócio; direitos contratuais econômicos ou de informação devem ser identificados como tais.
4. Defina cliff, vesting por tempo ou metas, comprovação, eventos de suspensão e calendário. Se houver exemplo de quatro anos e doze meses de cliff, mostre se o primeiro lote é adquirido no cliff e como as parcelas seguintes completam o total, evitando contagem duplicada. Não presuma que metas foram cumpridas.
5. Regule preço de exercício, pagamento, prazo e janelas, opções vencidas e formalidades. Liquidação em dinheiro, cashless e net settlement podem alterar o desenho jurídico e fiscal; só inclua a alternativa compatível com os documentos e as aprovações. Não trate preço simbólico ou laudo como garantia automática de enquadramento tributário.
6. Defina good leaver e bad leaver por hipóteses e consequências proporcionais e expressas, distinguindo direitos adquiridos, não adquiridos e participações já compradas. Não equipare todo pedido de desligamento a falta grave nem elimine automaticamente direitos já adquiridos. Preveja apuração dos fatos, contestação e solução de controvérsias. Examine boa-fé, restrições de não concorrência, limites trabalhistas e CLT arts. 9º, 457–458 e 468, sem criar renúncia a direitos indisponíveis.
7. Regule aceleração por evento único ou duplo apenas se pactuada, incluindo mudança de controle, dispensa e datas. Diferencie ajuste por desdobramento, grupamento ou reorganização de proteção de preço contra rodada futura. Full ratchet ou média ponderada não são componentes obrigatórios de qualquer ESOP; simule diluição e custo com dados identificados.
8. Trate lock-up, preferência, tag e drag contratuais, adesão a acordos e eventual recompra, conforme a participação efetivamente adquirida. Não crie poder universal de arraste por maioria nem recompra irrestrita pela própria sociedade. Para ações próprias, confronte o art. 30 da Lei das S.A. e os limites pertinentes; não confunda saída do emprego com perda automática da propriedade.
9. Na análise fiscal, aplique o Tema 1.226/STJ ao SOP mercantil do art. 168, § 3º: não há IRPF na efetiva aquisição das ações da companhia outorgante; a alienação posterior com ganho de capital é o momento tributável no âmbito da tese. Não repita tributação obrigatória do ganho no exercício nem use decisão isolada do CARF como substituto do repetitivo. O Tema 1.379/STJ, julgado em 14/10/2026 e com acórdão publicado em 29/10/2026, afasta contribuição previdenciária patronal e de terceiros no exercício da opção no mesmo regime mercantil. Não declare trânsito desse tema sem confirmação e não amplie sua tese automaticamente a toda contribuição do trabalhador, phantom, ações gratuitas, remuneração disfarçada, plano estrangeiro ou liquidação em dinheiro.
10. Separe a análise de IRPF, previdência, relações trabalhistas, contabilidade e IRPJ/CSLL da empresa. Identifique fatos, sujeitos e normas próprias antes de concluir dedutibilidade, retenção ou incidência; não prometa economia ou classificação contábil pelo nome do plano. Ao final, entregue plano, termo de outorga, calendário e checklist de aprovações, documentos e revisão fiscal/trabalhista. Não afirme concessão, exercício, emissão, registro ou pagamento realizados.

## Dicas

• Separe vesting, opção e phantom. Participação real exige a aquisição e formalização cabíveis; incentivo sintético não torna o beneficiário sócio.
• Em S.A., confira estatuto, capital autorizado e aprovação assemblear do plano do art. 168, § 3º; em limitada, construa o mecanismo próprio e suas formalidades.
• Tema 1.226/STJ: no SOP mercantil delimitado, IRPF na alienação com ganho, sem incidência na aquisição. Tema 1.379: contribuição patronal e terceiros no exercício afastadas nesse regime; não estenda automaticamente a outros desenhos ou sujeitos.
• Risco, preço, voluntariedade e documentos importam para identificar a operação real. Uma cláusula que declare natureza mercantil não decide sozinha matéria fiscal ou trabalhista.
• Regras de saída devem distinguir direitos não adquiridos, adquiridos e participações exercidas, sem confisco automático ou renúncia trabalhista genérica.
• Reavalie diluição e compatibilidade com novas rodadas e instrumentos existentes. Não invente benchmarks ou transforme preferência de investidores em exigência legal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
