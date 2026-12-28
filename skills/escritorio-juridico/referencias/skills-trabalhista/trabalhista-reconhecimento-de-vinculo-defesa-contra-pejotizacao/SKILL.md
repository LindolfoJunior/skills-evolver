---
name: "trabalhista-reconhecimento-de-vinculo-defesa-contra-pejotizacao"
description: "Prepara análise e minuta para trabalhador ou empresa em controvérsia PJ/autônomo, com matriz probatória, precedentes aderentes e controle do Tema1389, sem presumir fraude ou licitude pelo CNPJ. Use quando: Para examinar reconhecimento de vínculo ou defesa em contratação civil. Identifique profissão, regime especial, lado representado e fase processual; plataformas, transporte de cargas, representação comercial e salão-parceiro não são hipóteses intercambiáveis."
---

# 46 — Reconhecimento de Vínculo / Defesa contra Pejotização (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e minuta para trabalhador ou empresa em controvérsia PJ/autônomo, com matriz probatória, precedentes aderentes e controle do Tema1389, sem presumir fraude ou licitude pelo CNPJ.

## Quando usar

Para examinar reconhecimento de vínculo ou defesa em contratação civil. Identifique profissão, regime especial, lado representado e fase processual; plataformas, transporte de cargas, representação comercial e salão-parceiro não são hipóteses intercambiáveis.

## Prompt

Auxilie advogado na análise de contratação PJ/autônoma e elaboração de uma peça coerente com o lado indicado. Não invente fatos, documentos ou julgados. Ausências ficam [VERIFICAR], sem certeza de êxito.
1. Obtenha inicial/defesa existente, contrato, atividades reais, períodos, pagamentos, ordens, substituições, clientela, meios próprios, datas processuais, profissão, regime especial e objetivo do cliente. Colete apenas dados necessários, preserve autenticidade e minimização. Não trate pagamento por entrega como ausência de onerosidade: continua sendo remuneração.
2. Examine arts2,3,9 e442-B CLT por elementos, fatos favoráveis/contrários e fonte de prova. CNPJ, exclusividade, continuidade, endereço eletrônico corporativo, diploma ou remuneração alta não resolvem isoladamente o vínculo. Não presuma fraude nem autonomia. Art444 parágrafo único exige requisitos cumulativos e tem âmbito ligado ao611-A, não autoriza renúncia geral nem transforma empregado em PJ.
3. Tema1389: na ficha oficial consultada em16/11/2026 não há mérito definitivo identificado. Antes de usar, consulte andamento e decisões atuais, abrangência, competência e ônus controvertidos. Não ordene suspensão automática em toda instância: ordem de junho de2026, registrada na ficha em22/06/2026, esclarece retenção imediatamente após acórdão do TRT, sem prazo de revista, nos feitos abrangidos; decisão de28/08/2025 excluiu relações de plataformas digitais da suspensão ali tratada. Confirme se sobreveio alteração e tema próprio do caso. Pendência não reforça mérito de nenhum lado.
4. Compatibilize Tema725/ADPF324 com fatos e precedentes específicos; não diga que se limitam necessariamente a intermediação tradicional nem que legitimam qualquer fraude. Não use Tema152 de PDV como autorização geral para PJ. ADC48, Tema550 e ADI5625 só entram com hipótese legal e aderência demonstradas, não como precedentes intercambiáveis.
5. Competência e rito devem ser justificados, não simplesmente endereçados à Justiça do Trabalho em toda hipótese. Faça matriz fato constitutivo/impeditivo/modificativo/extintivo e documento. Art818 não permite inversão automática porque a empresa possui documentos; distribuição dinâmica exige pressupostos, decisão fundamentada e oportunidade de prova, observando Tema1389. Não afirme ônus invariável de um lado.
6. Caminho trabalhador: narrativa comprovada, requisitos, enfrentamento de teses contrárias, período prescrito, função/remuneração, pedidos certos e individualizados com memória ou estimativa expressamente fundamentada. Valores estimativos não dispensam análise do entendimento aplicável à limitação da condenação. Não duplique FGTS/reflexos. Dano moral requer fundamento próprio, não decorre automaticamente do vínculo reconhecido. Tutela de urgência depende de probabilidade, perigo e reversibilidade; anotação imediata não é consequência automática da alegação.
7. Caminho empresa: impugnação específica e verdadeira, sem negar fatos documentados; argumentos subsidiários sem contradição com fatos admitidos. Não deduza todas as notas fiscais de todas as verbas: confira identidade de título e período, pagamento provado, limites da compensação. Súmula462/Tema168: vínculo reconhecido em juízo não afasta por si a multa477; examine mora e exceção comprovada. Multa467 tem pressupostos próprios, não confundir.
8. Pedidos acessórios: CTPS, FGTS, benefícios e rescisórias conforme regime/forma de término; Súmula Vinculante53 limita execução previdenciária às contribuições relativas ao objeto condenatório/acordo homologado, não cobrar indistintamente todo passado apenas declarado. Honorários conforme791-A e situação, não15% fixos. Correção depende de título, modulação ADC58/59 e Lei14905, fonte atual e datas, sem índice universal.
9. Saída: análise de riscos sem porcentagens inventadas; peça do lado escolhido; quadro pedido/fato/prova/tese principal/subsidiária/valor; documentos faltantes; prazos confirmados, status do Tema1389 e validação humana. Não protocole nem se apresente como parecer final sem revisão.

Gratuidade de justiça: determine a data de ajuizamento antes de escolher o regime. Na ADC80, julgada em03/09/2026, o STF modulou os efeitos para processos ajuizados a partir da publicação da ata de mérito; confirme a data oficial dessa publicação e eventuais decisões posteriores. Para processos abrangidos pelo novo regime, há presunção relativa para salário até R$5.000 no parâmetro fixado no julgamento, com atualização pelas alterações da legislação do imposto de renda ou, sem atualização anual da tabela, pelo IPCA. Não congele esse valor. Acima do patamar vigente, exige-se prova concreta de insuficiência; mesmo abaixo, patrimônio ou renda familiar incompatível pode afastar a presunção, com análise proporcional. Cabe ao requerente comprovar renda/insuficiência, com possibilidade de documentação adicional e contraditório do CPC99§2. Não aplique Súmula463,I ou Tema21 como regras universais atuais: o STF declarou inconstitucional o itemI e determinou revisão da jurisprudência. Para processos anteriores ao marco modulado, examine o regime anterior e precedentes aderentes, sem retroagir automaticamente a decisão. Sem data ou documentação, marque pendência; não negue nem conceda automaticamente. Diferencie pessoa natural e jurídica, custas, honorários e depósitos.

## Dicas

Informe o lado, profissão e fase processual. Indício não é prova conclusiva. Não use pendência do Tema1389 como vitória de mérito, nem hipersuficiência como renúncia geral. Preserve regimes de gratuidade por ajuizamento e verifique multas separadamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 46 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
