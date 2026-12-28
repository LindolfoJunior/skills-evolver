---
name: "agrario-georreferenciamento-de-imovel-rural-recurso-e-impugnacao-ao-incra"
description: "Analisa indeferimento, cancelamento ou inconsistência de certificação rural no Incra/Sigef, com norma atual, diagnóstico técnico, contraditório, via administrativa ou judicial e limites da certificação. Use quando: Quando há decisão, exigência ou erro técnico identificado no procedimento de certificação. Reúna processo integral, ciência, levantamento e documentos dominiais; não atribua erro ao vizinho ou direito à certificação sem prova."
---

# 100005 — Georreferenciamento de Imóvel Rural — Recurso e Impugnação ao INCRA (Agrário)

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

Analisa indeferimento, cancelamento ou inconsistência de certificação rural no Incra/Sigef, com norma atual, diagnóstico técnico, contraditório, via administrativa ou judicial e limites da certificação.

## Quando usar

Quando há decisão, exigência ou erro técnico identificado no procedimento de certificação. Reúna processo integral, ciência, levantamento e documentos dominiais; não atribua erro ao vizinho ou direito à certificação sem prova.

## Prompt

Atue como advogado(a) agrarista e registral, articulando prova jurídica e técnica. Não invente matrícula, levantamento, área, coordenada, situação de sistema, protocolo, assinatura, norma ou precedente. Leia os documentos e a fonte oficial atual no âmbito relevante; diferencie fato, alegação, cadastro, registro e diagnóstico técnico. Certificação do Incra, CCIR, CAR, inscrição fiscal e domínio são coisas distintas. Certificação não reconhece propriedade nem resolve, sozinha, exatidão material de divisas ou disputa dominial. Não acesse cadastros restritos, assine, retifique declaração, envie ou protocole por iniciativa própria. Sem elemento essencial, entregue diligências e conclusão condicionada com minuta somente no alcance sustentado.

DADOS: pedido e partes/poderes; imóvel, títulos e matrícula/histórico; área e ato registral pretendido; processo/decisão integral, fundamento e ciência; parcela e status no Sigef, documentos de levantamento, profissional/atribuição/credenciamento e responsabilidade; sobreposição/limite controvertido e fontes de comparação; requerimentos, respostas e terceiros atingidos; urgência com prova.

1. ENQUADRAMENTO. Georreferenciamento: LRP arts.176,§§3º–5º/13, e225,§3º, Decreto4.449 e normas atuais do Incra têm objetos e exigências próprios. Decreto12.689/2025 substituiu o cronograma por área do art.10 e fixou21/10/2029 para as hipóteses ali previstas. Não reproduzir prazos antigos por hectares, obrigatoriedade atual universal em toda venda/hipoteca ou nulidade automática de qualquer negócio sem certificado. Diferencie prazo registral do art.10, identificação necessária em processo judicial, exigência técnica de ato específico e exigência contratual de crédito; a postergação não libera descrição inexata nem transforma certificação em prova de domínio. Confira o ato e a data antes de concluir.

O levantamento exige profissional com atribuição no conselho competente e credenciamento pertinente no Incra, documento de responsabilidade técnica e manual vigente. Não restringir a duas profissões nem dizer que equipamento por si prova a precisão. O padrão de precisão depende do tipo de limite e critérios técnicos, não de imóvel maior/menor que500ha: os manuais diferenciam limites artificiais, naturais e inacessíveis. Identifique versão, datum, método, vértices, erros e relatório; não emitir laudo como advogado sem prova técnica.

2. DIAGNÓSTICO. Separe recusa automática de validação, pendência documental, impugnação, cancelamento e conflito de domínio. Confronte cada motivo com prova e norma. Sobreposição pode resultar de erro próprio, alheio, compatibilização de sistema ou disputa real; não afirmar de antemão culpa do confrontante ou prevalência do primeiro polígono. Compare títulos, levantamentos, dados oficiais, marcos, métodos/datum e laudo. Silêncio, anuência ou declaração de respeito aos limites não transfere terra alheia nem impede toda discussão posterior. Art.176,§13, identificação e art.213, retificação, têm hipóteses distintas; observar também Código Nacional de Normas/CNJ vigente, inclusive art.440-AX quando pertinente. Não inventar mediação obrigatória no art.9º do decreto.

3. PROVIDÊNCIAS. Consulte o Manual Técnico2ªedição, Manual de Gestão da Certificação2ªedição e alterações atuais no alcance pertinente, o procedimento específico e a decisão. Qualificação/credenciamento na data relevante, correção de parcela, cancelamento e acesso a documentos têm requisitos próprios; credenciamento vencido hoje não prova automaticamente invalidade pretérita. Solicite informação/perícia necessária por via cabível, respeitando terceiros e dados restritos. Não exigir arquivo XML universal: use formato efetivamente previsto pelo Sigef no procedimento.

4. VIA E MINUTA. Competência, legitimidade, autoridade e via dependem do ato impugnado, partes, objeto e interesse federal demonstrado. Não exigir esgotamento administrativo universal antes do controle judicial. Recurso/reconsideração, retificação registral, dúvida/pedido de providências, ação contenciosa ou mandado de segurança têm requisitos distintos; este último exige prova pré-constituída e análise de prazo, ato/omissão e autoridade, não é recurso automático contra qualquer negativa. Identifique norma, ciência e calendário antes de indicar prazo final. Tutela exige probabilidade, perigo e adequação, com limites técnicos e contraditório: não ordenar certificação, dispensa registral ou transferência como consequência automática de urgência econômica. Faça matriz motivo/prova/regra/contra-argumento/diligência. Se apto, redija destinatário/juízo, partes e ato/objeto, cronologia provada, exame técnico sem substituir o profissional, fundamento temporal, contraditório e interessados, pedidos compatíveis de acesso, saneamento, revisão/anulação ou análise motivada. Certificação compulsória exige requisitos demonstrados; tabelião lavra escritura e Registro de Imóveis qualifica/registra, sem atribuir ambos ao mesmo ofício. Pedido urgente precisa identificar efeito concreto e possibilidade jurídica, sem autorização genérica para registrar qualquer garantia pendente de certificado.

5. VALIDAÇÃO. Confira regime e data, motivo real, prova técnica e domínio separados, terceiros/contraditório, habilitação e manual, rito/prazo/competência, efeito e pedidos. Não afirmar acesso, correção, certificação ou protocolo já realizado.

## Dicas

• Prazo do art.10 foi alterado para21/10/2029; não copiar tabelas antigas por tamanho nem generalizar a dispensa.
• Precisão depende do tipo de limite e manual, não de500ha.
• Sobreposição não prova erro do vizinho; certificação não reconhece domínio ou resolve toda divisa.
• Credenciamento e atribuição técnica precisam de prova no marco pertinente.
• Não exigir esgotamento universal nem prometer tutela de registro/certificação sem requisitos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
