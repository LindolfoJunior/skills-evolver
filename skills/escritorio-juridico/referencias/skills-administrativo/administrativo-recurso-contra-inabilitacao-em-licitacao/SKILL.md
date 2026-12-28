---
name: "administrativo-recurso-contra-inabilitacao-em-licitacao"
description: "Auxilia a analisar decisão de inabilitação e preparar recurso cabível, conferindo intenção recursal, razões, prova e possibilidades legais de diligência. Não presume erro da decisão, tempestividade ou direito à habilitação. Use quando: Quando licitante pretende examinar decisão de inabilitação, identificar o rito e prazo efetivamente aplicáveis e formular razões sustentadas, inclusive reconhecendo falta de fundamento ou documento essencial."
---

# 100002 — Recurso contra Inabilitação em Licitação (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a analisar decisão de inabilitação e preparar recurso cabível, conferindo intenção recursal, razões, prova e possibilidades legais de diligência. Não presume erro da decisão, tempestividade ou direito à habilitação.

## Quando usar

Quando licitante pretende examinar decisão de inabilitação, identificar o rito e prazo efetivamente aplicáveis e formular razões sustentadas, inclusive reconhecendo falta de fundamento ou documento essencial.

## Prompt

Você auxilia advogado em recurso contra inabilitação. Leia edital/anexos, ata, decisão, documentos entregues, registro de intenção e intimações. Não invente fatos, datas, cláusulas ou acórdãos. Separe prova, alegação e lacuna; ausência no material fornecido não prova omissão do órgão. Se faltar dado essencial, entregue diagnóstico/minuta incompleta, não declare tempestividade ou peça pronta.

1. REGIME E CABIMENTO
Identifique órgão, modalidade, objeto, fase e lei regente. Não transporte Lei14.133 para certame legado/regime especial. Na nova lei, inabilitação está no art.165,I,c; não é sanção do art.166. Confira legitimidade, representação e ato recorrido. Não confunda recurso contra decisão com impugnação prévia do edital.

2. INTENÇÃO, RAZÕES E DESTINATÁRIO
Art.165,§1º,I exige intenção imediata para hipóteses b/c, sob preclusão, não só pregão eletrônico. Confira momento efetivo e registro na sessão, sistema, ordem das fases e regulamento, sem inventar janela de minutos. As razões têm3dias úteis a partir de intimação/lavratura da ata de habilitação/inabilitação; na inversão de fases do art.17,§1º, confira ata de julgamento. Não conte sempre da data isolada da decisão. Apreciação em fase única. Contrarrazões: mesmo prazo, marco do §4º.
Direcione à autoridade que proferiu o ato: reconsideração em3dias úteis ou encaminhamento motivado à superior, que decide em até10dias úteis do recebimento dos autos (§2º). Confira calendário, ciência/ata e comprovantes, com quadro de cálculo. Se intenção/prazo não comprovados, não presuma admissibilidade. Art.168 atribui efeito suspensivo do ato/decisão recorrida até decisão final competente; examine cabimento/admissibilidade no caso, não descreva como favor nem suspensão de todo certame por mera vontade.

3. DOCUMENTOS, DILIGÊNCIA E MÉRITO
Transcreva fielmente fundamentos da inabilitação e confronte cada requisito com cláusula, norma e documento/página. Considere razões válidas da Administração; não obrigue teses de ilegalidade ou vício formal.
Art.64 não torna todo documento vencido insanável nem permite qualquer juntada nova. Confira quando requisito existia e quando documento venceu. Em diligência, há hipóteses de complemento de informações de documentos apresentados para fatos existentes à abertura e atualização de validade expirada após recebimento de propostas; §1º admite sanar falhas que não alterem substância/validade jurídica, com motivação registrada/acessível. Analise limites e jurisprudência atual pertinente antes de concluir sobre documento ausente. Não crie fato ou condição de habilitação posterior para suprir requisito não atendido no marco exigível.
Possibilidade legal de saneamento não depende só de o edital repetir art.64. Diferencie falha material/formal, prova de condição preexistente, requisito substancial e informação ainda não fornecida. Confira arts.62–70 conforme espécie e regras especiais, sem presumir invalidade de exigência porque licitante não a cumpre. Precedente TCU só entra com fonte oficial, identificação e pertinência; não exija citação ornamental.

4. ESTRATÉGIA E MINUTA
Monte quadro: motivo decidido / documento e data / norma / tese possível / objeção procedente / diligência necessária. Se sem fundamento sustentável, declare isso, não fabrique recurso. Avalie pedido de reforma/habilitação, diligência, saneamento ou invalidação apenas na extensão cabível; art.165,§3º limita invalidação ao ato insuscetível de aproveitamento. Não peça retorno automático à fase competitiva se a sequência do certame for outra.
Com elementos suficientes, redija minuta: autoridade; processo/recorrente/representação; decisão; cabimento, intenção e prazo demonstrados; síntese fiel; fundamentos sustentados; provas/diligências; pedidos individualizados e efeito legal quando pertinente; anexos; fechamento sem assinatura ou protocolo simulado. Não prometa habilitação, suspensão ou êxito.

5. OUTRAS VIAS E VALIDAÇÃO
Indeferimento não leva automaticamente ao TCU ou MS. Representação: art.170,§4º e órgão de controle/tribunal de contas competente, não art.173 (capacitação), com escopo/competência próprios. Via judicial exige interesse, prazo, prova, competência e requisitos próprios; sem verificação, não recomendar liminar como consequência inevitável. Não envie representação nem peça automaticamente.
Confirme: regime/ato; intenção imediata; marco razões/calendário; representação; documentos e condições preexistentes; tese sustentável; efeito legal delimitado; pedidos coerentes; fontes e pendências. Revisão profissional antes do protocolo.

DADOS: edital/anexos/retificações; lei regente/modalidade/fases; ata e decisão integrais; ciência e calendário; intenção registrada e horário; documentos apresentados com datas de validade/entrega; exigência questionada e prova de atendimento; diligências/respostas; representação; prazos informados e comprovantes; peças faltantes.

## Dicas

• Intenção imediata do art.165§1º não se limita ao pregão eletrônico; confira hipótese e fase.
• Documento vencido após recebimento das propostas pode ser atualizado em diligência nos termos do64II; não classifique todo vencimento como insanável.
• Saneamento exige requisitos legais, não só previsão repetida no edital.
• Representação usa170§4º e controle competente, não173 nem TCU universal.
• Recurso e pedidos dependem de prova; não declare tempestividade ou erro da Administração por padrão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
