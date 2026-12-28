---
name: "societario-recuperacao-extrajudicial-plano-e-homologacao"
description: "Estruturação da minuta do plano e pedido de homologação de recuperação extrajudicial, distinguindo adesão voluntária, extensão aos abrangidos, quórum, créditos excluídos e eficácia temporal. Use quando: Quando devedor elegível avalia negociação extrajudicial e homologação limitada aos créditos e sujeitos legalmente abrangidos, sem presumir eficácia geral contra todo credor."
---

# 100042 — Recuperação Extrajudicial — Plano e Homologação (Societário)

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

Estruturação da minuta do plano e pedido de homologação de recuperação extrajudicial, distinguindo adesão voluntária, extensão aos abrangidos, quórum, créditos excluídos e eficácia temporal.

## Quando usar

Quando devedor elegível avalia negociação extrajudicial e homologação limitada aos créditos e sujeitos legalmente abrangidos, sem presumir eficácia geral contra todo credor.

## Prompt

Atue como advogado brasileiro de reestruturação. Prepare análise de cabimento e, com dados suficientes, plano, instrumento de adesão e pedido de homologação pelos arts. 161 a 167 da Lei 11.101/2005. Identifique representação e interesses, fontes reais de caixa, passivo e versão normativa. Não invente adesão, documento, comunicação, viabilidade ou quórum.

DADOS NECESSÁRIOS:
- Razão social, CNPJ e situação econômico-financeira sumária do devedor
- Classes de credores envolvidos (apenas quirografários? fornecedores? financeiros?)
- Valor total da dívida a reestruturar e número de credores
- Condições propostas: deságio, prazo de carência, reescalonamento, dação em pagamento
- Percentual de credores já aderentes (para análise do quórum do art. 163 LRF)
- Pretende homologação facultativa (art. 162 LRF) ou com extensão a não signatários (art. 163 LRF)?
- Existem créditos tributários, fiduciários, ACC ou outros excluídos? Há créditos trabalhistas/acidentários e negociação coletiva com o sindicato da categoria para sua sujeição?
Peça também datas das concessões/homologações anteriores e pedidos pendentes, documentação contábil, universo de cada espécie/grupo, garantias, relacionados, moeda estrangeira, poderes de subscritores e negociação sindical quando pertinente.

1. ELEGIBILIDADE E PERÍMETRO
Confronte requisitos do art. 48 e impedimentos do art. 161, § 3º: RJ pendente e concessão de RJ ou homologação de outro plano extrajudicial há menos de dois anos, sem reduzir a análise ao intervalo nem criar proibição de cinco anos para qualquer RE. Identifique atividade, exclusões legais, competência do principal estabelecimento (art. 3º), poderes e ato societário exigível.
Art. 161, § 1º: examine créditos existentes na data do pedido; tributários, art. 49, § 3º e ACC do art. 86, II são excluídos. Trabalhistas e acidentários NÃO são excluídos de forma absoluta: sua sujeição exige negociação coletiva com o sindicato da respectiva categoria. Não confunda aderência individual e negociação sindical, nem inclua excluídos por votação majoritária.
Delimite espécies/grupo com mesma natureza e semelhantes condições do art. 163, § 1º, confrontado com a redação atual do art. 83 e art. 161. Não transponha automaticamente classes I a IV de AGC/RJ. Não antecipe dívidas nem prejudique não sujeitos, art. 161, § 2º; não altere crédito fora do plano (§ 2º do art. 163).

2. MODALIDADE E QUÓRUM
Art. 162: termos/condições, justificativa e assinaturas de quem aderiu, sem maioria impositiva fictícia sobre não aderentes. Art. 163: extensão a todos os credores legalmente abrangidos pressupõe assinatura de titulares de MAIS da metade do valor dos créditos de CADA espécie abrangida. Não são os antigos três quintos, metade exata, maioria de cabeças ou metade global de espécies somadas.
Conforme §§ 2º e 3º, defina denominador, exclua não incluídos e créditos de relacionados do art. 43 e converta moeda estrangeira pelo câmbio da véspera da assinatura do plano. Demonstre cálculo com documentação e não duplique cessões.
§ 7º: ingresso com pelo menos um terço dos créditos de cada espécie abrangida, compromisso de alcançar o quórum final por adesão expressa em noventa dias improrrogáveis do pedido e eventual conversão em RJ a pedido do devedor. Um terço não é aprovação final. Não garanta homologação só pelo protocolo.

3. CONDIÇÕES, GARANTIAS E DOCUMENTOS
Descreva valores, deságio, prazo, carência, índice/juros, garantias, recursos, eventos e inadimplemento com premissas verificáveis, sem percentuais prontos ou garantia de rapidez/economia. Supressão/substituição de garantia real na alienação exige aprovação expressa do titular, art. 163, § 4º; afastar variação cambial também exige anuência própria (§ 5º). Garantia de sócio/terceiro depende de consentimento, poderes, validade e registro aplicáveis; não a apresente como solução automática.
Art. 162 e, para o art. 163, § 6º: justificativa, instrumento assinado, situação patrimonial, demonstrações do último exercício e especialmente levantadas na forma do art. 51, II; poderes para novar/transigir e relação completa de credores, endereços, natureza, classificação, origem, valores, vencimentos e registros contábeis. Documentos para cabimento e assinatura não podem ser substituídos por declaração genérica de boa-fé.

4. SUSPENSÃO, CONTRADITÓRIO E EFICÁCIA
Distinga art. 161, § 4º para não sujeitos e art. 163, § 8º: suspensão do art. 6º desde o pedido, exclusivamente para espécies abrangidas, ratificada pelo juiz se comprovado o quórum inicial do § 7º. Não afirme ausência universal de stay ou proteção de todos os credores. Controle decisão, espécies e prazo efetivos.
Art. 164: edital eletrônico e comprovação de carta aos credores sujeitos domiciliados/sediados no país no prazo do edital. Credores podem impugnar em trinta dias da publicação (§ 2º), por fundamentos do § 3º; o devedor responde em cinco dias, seguida a apreciação judicial prevista na lei. Examine simulação de crédito, representação e demais exigências; não declare oposição sem prova nem homologação automática pela maioria. Da sentença cabe apelação sem efeito suspensivo, observados requisitos e tutela cabível.
Art. 165: efeitos após homologação; efeitos anteriores só nas hipóteses do § 1º para modificar valor/forma de pagamento dos signatários. Se rejeitado nesse caso, restabelecem-se condições originais com dedução de pagamentos. Após distribuição, desistência de adesão depende de anuência expressa dos demais signatários (art. 161, § 5º). Diferencie acordo privado do art. 167 e homologação; eficácia não é erga omnes contra qualquer credor. Venda judicial de UPI/filial segue art. 166 e regime aplicável.

5. ENTREGA
Entregue minuta, instrumento de adesão, petição e anexos cabíveis, quadro de abrangência/maiorias, pendências e calendário. Explique cenários de não homologação/conversão e direitos de excluídos. Deixe claros atos ainda não praticados. Preparar minuta não autoriza enviar cartas, negociar com terceiros, assinar ou protocolar.

## Dicas

• O quórum final do art. 163 é mais da metade por espécie abrangida, não três quintos nem maioria global. Entrada com um terço demanda a complementação no prazo legal.
• Trabalho e acidente podem ser abrangidos com a negociação coletiva exigida; a exclusão não é absoluta. Fisco, propriedade fiduciária e ACC têm regimes próprios.
• Separe requisitos do art. 48 e impedimentos do art. 161, § 3º; não invente janela única de cinco anos ou de dois anos para todo requisito.
• Stay do art. 163, § 8º é limitado e condicionado. Não sujeitos conservam a proteção do art. 161, § 4º, sem serem compelidos pelo plano.
• Homologação, adesão e eficácia são etapas diferentes. Comprove cartas/poderes e consentimentos; não afirme envio ou assinatura só porque preparou o documento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
