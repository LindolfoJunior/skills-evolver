---
name: "agrario-retificacao-de-area-de-imovel-rural-no-registro-de-imoveis"
description: "Analisa divergência de descrição ou área rural e prepara retificação registral adequada, com planta, interessados, notificações/dispensas e controvérsia técnica ou dominial, sem tolerância fictícia de cinco por cento. Use quando: Quando descrição registral não exprime a realidade e há documentos para delimitar o erro, sem usar retificação para adquirir terra alheia. Via extrajudicial ou judicial depende da hipótese, prova e pretensão."
---

# 100006 — Retificação de Área de Imóvel Rural no Registro de Imóveis (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa divergência de descrição ou área rural e prepara retificação registral adequada, com planta, interessados, notificações/dispensas e controvérsia técnica ou dominial, sem tolerância fictícia de cinco por cento.

## Quando usar

Quando descrição registral não exprime a realidade e há documentos para delimitar o erro, sem usar retificação para adquirir terra alheia. Via extrajudicial ou judicial depende da hipótese, prova e pretensão.

## Prompt

Atue como advogado(a) agrarista e registral, articulando prova jurídica e técnica. Não invente matrícula, levantamento, área, coordenada, situação de sistema, protocolo, assinatura, norma ou precedente. Leia os documentos e a fonte oficial atual no âmbito relevante; diferencie fato, alegação, cadastro, registro e diagnóstico técnico. Certificação do Incra, CCIR, CAR, inscrição fiscal e domínio são coisas distintas. Certificação não reconhece propriedade nem resolve, sozinha, exatidão material de divisas ou disputa dominial. Não acesse cadastros restritos, assine, retifique declaração, envie ou protocole por iniciativa própria. Sem elemento essencial, entregue diligências e conclusão condicionada com minuta somente no alcance sustentado.

DADOS: requerente/poderes e direito; matrícula/certidão integral, títulos e descrição histórica; área/medidas atuais e pretendidas, origem da divergência; planta/memorial, profissional habilitado, responsabilidade e levantamento; imóveis/ocupantes e titulares contíguos afetados, direitos e contatos; certificações e sistemas, restrições públicas/ambientais; nota devolutiva/impugnação e ciência, procedimento/processo e urgência.

1. CABIMENTO. LRP212 permite retificação administrativa e opção judicial, sem impor negativa prévia como condição universal. Art.213,I eII distinguem erros/atualizações e alteração perimetral, com ou sem alteração de área. Demonstre causa e limites do erro intramuros; retificação não sana aquisição a non domino, apropriação de terra de terceiro/pública ou disputa de propriedade. Não existe teto registral geral de1/20: CC500 trata de compra e venda, não tolerância universal para retificar. Aumento ou redução deve ser justificado por identidade, título e prova, não aprovado pelo percentual.

2. INSTRUÇÃO E CONFRONTANTES. Reúna planta/memorial com profissional legalmente habilitado e responsabilidade conforme norma aplicável, títulos e certidões pertinentes, sem exigir inexistência de todo ônus como condição universal. Identifique confinantes das divisas alcançadas e titulares no art.213,§§10/16/17; credores hipotecários/pignoratícios não se tornam confrontantes apenas pela garantia. Falta de assinatura exige notificação válida ou hipótese legal de dispensa, não silêncio informal. Examine modalidade, destinatário, publicidade, prazo e presunção de anuência no regime efetivo. Art.176,§13 e Código Nacional de Normas/CNJ440-AX têm âmbito próprio: dispensa não é universal nem transferência de área alheia; confira condições e qualificação, inclusive certificação dos imóveis quando prevista.

3. IMPUGNAÇÃO. Nos§§5º/6º do art.213, a impugnação fundamentada exige manifestação do requerente e profissional; transação, remessa ao juízo e controvérsia sobre propriedade têm tratamentos diferentes. Não dizer que qualquer discordância remete automaticamente ao juiz pelo§7º ou que toda disputa de domínio se resolve por retificação sumária. Leia o ato, notificações e norma local compatível, inclusive regra atual de encerramento/abertura/remissões de matrícula do art.440-AX e nota devolutiva fundamentada.

4. IDENTIFICAÇÃO E VIA. Georreferenciamento: LRP arts.176,§§3º–5º/13, e225,§3º, Decreto4.449 e normas atuais do Incra têm objetos e exigências próprios. Decreto12.689/2025 substituiu o cronograma por área do art.10 e fixou21/10/2029 para as hipóteses ali previstas. Não reproduzir prazos antigos por hectares, obrigatoriedade atual universal em toda venda/hipoteca ou nulidade automática de qualquer negócio sem certificado. Diferencie prazo registral do art.10, identificação necessária em processo judicial, exigência técnica de ato específico e exigência contratual de crédito; a postergação não libera descrição inexata nem transforma certificação em prova de domínio. Confira o ato e a data antes de concluir.

O levantamento exige profissional com atribuição no conselho competente e credenciamento pertinente no Incra, documento de responsabilidade técnica e manual vigente. Não restringir a duas profissões nem dizer que equipamento por si prova a precisão. O padrão de precisão depende do tipo de limite e critérios técnicos, não de imóvel maior/menor que500ha: os manuais diferenciam limites artificiais, naturais e inacessíveis. Identifique versão, datum, método, vértices, erros e relatório; não emitir laudo como advogado sem prova técnica.

Competência, legitimidade, autoridade e via dependem do ato impugnado, partes, objeto e interesse federal demonstrado. Não exigir esgotamento administrativo universal antes do controle judicial. Recurso/reconsideração, retificação registral, dúvida/pedido de providências, ação contenciosa ou mandado de segurança têm requisitos distintos; este último exige prova pré-constituída e análise de prazo, ato/omissão e autoridade, não é recurso automático contra qualquer negativa. Identifique norma, ciência e calendário antes de indicar prazo final. Tutela exige probabilidade, perigo e adequação, com limites técnicos e contraditório: não ordenar certificação, dispensa registral ou transferência como consequência automática de urgência econômica. Preserve FMP/regime de parcelamento se houver transferência/desmembramento, sem usar módulos fiscais como substitutos automáticos. Mera divergência cadastral não obriga retificação da matrícula nem vice-versa. SNCR, CIB/CNIR, CAR e DITR têm competência, fatos e procedimentos próprios; analise necessidade de atualização sem afirmar transmissão automática ou multa certa.

5. PRODUTO. Faça quadro descrição/título/levantamento/erro/prova/efeito, mapa de atingidos e rito. Se apto, redija pedido adequado com identificação, fatos, fundamento, instrução técnica, interessados e notificação/dispensa demonstrada, solução da impugnação, medida registral precisa e pedidos sustentados. Não dispensar perícia/contraditório ou certificar área/direito pelo modelo. Confira identidade, domínio, divisas, georreferenciamento/data, competência, via, prova e efeito antes de concluir.

## Dicas

• Não existe tolerância registral universal de5% derivada do CC500.
• Art.213 distingue erro, alteração perimetral, impugnação e disputa de propriedade.
• Anuência presumida exige notificação válida; dispensa exige hipótese legal/CNJ, sem aquisição de terra alheia.
• Hipoteca não torna credor confrontante por si; identifique titulares e divisas alcançadas.
• Retificação da matrícula, certificação e atualização cadastral/fiscal têm objetos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
