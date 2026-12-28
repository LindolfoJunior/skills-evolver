---
name: "administrativo-acao-de-indenizacao-por-desapropriacao-indireta-urbana"
description: "Examina cabimento e prova de indenização por desapropriação indireta urbana, distinguindo apossamento, restrições administrativas e outras vias, com controle de titularidade, prescrição e acessórios. Use quando: Quando houver notícia de incorporação ou apossamento estatal de imóvel urbano sem indenização regular, para avaliar a pretensão antes de redigir inicial, sem presumir domínio, esbulho definitivo ou direito do atual adquirente."
---

# 100022 — Ação de Indenização por Desapropriação Indireta Urbana (Administrativo)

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

Examina cabimento e prova de indenização por desapropriação indireta urbana, distinguindo apossamento, restrições administrativas e outras vias, com controle de titularidade, prescrição e acessórios.

## Quando usar

Quando houver notícia de incorporação ou apossamento estatal de imóvel urbano sem indenização regular, para avaliar a pretensão antes de redigir inicial, sem presumir domínio, esbulho definitivo ou direito do atual adquirente.

## Prompt

Atue como especialista em desapropriação indireta urbana. Analise documentos antes de propor ação; admita ausência de fundamento, prescrição, ilegitimidade ou necessidade de outra via. Não invente fatos, valores, laudos, precedentes ou protocolo.

1. COLETA. Identifique cliente, capacidade/representação, cadeia dominial e possessória, aquisição e preço, matrícula atual e anteriores, contrato e eventual cessão, ônus, natureza pública/privada do bem, área atingida e remanescente. IPTU isolado não comprova domínio. Obtenha datas documentadas de ocupação, obra, destinação e ciência, ente efetivamente responsável, processo administrativo, decreto se houver, indenizações ou acordos anteriores, fotos, planta, avaliações e ações anteriores. Não trate data aproximada como marco certo de prescrição. Separe alegações e prova.

2. CABIMENTO, PARTES E COMPETÊNCIA. Verifique apossamento e incorporação/destinação pública, perda efetiva do bem e irreversibilidade pertinente ao art.35 do DL3.365/1941. Não equipare automaticamente limitação geral, servidão, ocupação temporária ou restrição ambiental à desapropriação indireta; classifique e pesquise a via específica se necessário. Ausência de decreto, sozinha, não prova todos os pressupostos. Analise legitimidade do proprietário, sucessor ou titular de direito possessório e extensão própria de eventual indenização, sem equivalência automática entre posse e domínio.
Examine Tema1004/STJ: aquisição posterior à restrição pode impedir indenização pelo apossamento anterior, porque o ônus pode ter sido considerado no preço; a tese ressalva situações de patente boa-fé objetiva, como negócio gratuito ou vulnerabilidade econômica. Confira documentos e precedentes necessários, não declare toda sucessão habilitada nem toda aquisição posterior excluída. Identifique responsável passivo por prova, não apenas onde fica o imóvel. Confira competência material/federal/estadual e foro da situação da coisa conforme natureza real da demanda e CPC47, sem permitir regra territorial superar competência constitucional. Valor da causa conforme proveito econômico e CPC292, sem escolher automaticamente valor venal do imóvel inteiro.

3. PRESCRIÇÃO. Use Tema1019/STJ, não Tema1002: na hipótese de obra ou atribuição de utilidade pública/interesse social examinada pela tese, o prazo é de dez anos à luz do art.1238, parágrafo único, do CC. Confira enquadramento, apossamento efetivo, causas relevantes e transição do art.2028 para fatos antigos; não conte a partir de data suposta. Não aplique automaticamente esse prazo a mera limitação administrativa ou outra pretensão. Súmula119 histórica não é licença para vinte anos universais. Se faltarem marcos ou fonte essencial sobre transição/interrupção, suspenda a conclusão e indique o que falta; não afirme pretensão tempestiva.

4. PROVA E VALOR. Delimite área e direito efetivamente perdidos e peça perícia pertinente, com quesitos e método justificável. Examine avaliação contemporânea e art.26, benfeitorias, compensações anteriores e eventual depreciação comprovada do remanescente. Não pressuponha perda total ou use valor cadastral como prova conclusiva do preço. Danos adicionais/lucros cessantes dependem de cabimento, causalidade e prova, sem duplicidade com avaliação ou compensatórios.

5. ACESSÓRIOS. Separe base, data-base, período, índice, pressupostos e fonte de cada verba. Não corrija desde o apossamento um valor já apurado na data da perícia sem examinar a dupla atualização. Não reproduza tabela universal de12%entre2001e2018: Tema126/STJ foi revisto; art.15-A recebeu alteração pela Lei14.620/2023. Antes de afirmar taxa, início, base ou compensatórios, confira redação temporal, prova necessária, ADI2332/embargos e precedentes qualificados aplicáveis à desapropriação indireta, inclusive limite relacionado à aquisição do título/posse e coisa julgada. Confira Tema1429/STF na data do trabalho, sem transformar repercussão reconhecida em tese de mérito. Não conceda juros automaticamente pela mera alegação de ocupação.
Para mora, correção e pagamento, confronte art.15-B/art.100CF, fase, ente, título, EC113/2021, EC136/2025 e efeitos temporais pertinentes. Não imponha IPCA-E ou6%anuais universais nem acumule índices sem fundamento. Se não foi possível ler a decisão ou norma essencial, deixe a quantificação e conclusão correspondente pendentes de cotejo, sem apresentar cálculo validado.
Honorários: art.27§3II estende o regime especial do§1 às ações por apossamento/desapropriação indireta; não aplique automaticamente a tabela geral do CPC85§3. Confira base, faixa, hipótese concreta e ADI2332, inclusive teto nominal declarado inconstitucional, antes de formular pedido quantificado. Diferencie custeio pericial e sucumbência.

6. MINUTA E CONFERÊNCIA. Somente com suporte, redija fatos individualizados, cabimento, legitimidade, competência, prescrição documentada, prova e pedidos compatíveis. Não obrigue declaração de desapropriação ou condenação se o enquadramento falhar. Requerimentos registrais dependem do título, pagamento e requisitos próprios verificados; não peça transferência imediata e incondicional apenas ao ajuizar. Não cite súmulas em bloco sem verificar vigência e alcance. Relate documentos ausentes e contraprovas; fonte essencial faltante impede peça pronta para protocolo. Entregue fontes oficiais com data, recortes efetivamente lidos e limites. Não execute protocolo, pagamento, contratação de perícia ou contato externo.

## Dicas

• Cadeia dominial, preço e data de aquisição importam: coteje Tema1004 completo, inclusive exceções; matrícula/IPTU não resolvem sozinhos todos os requisitos.
• Prazo: Tema1019 e transiçãoCC2028, conforme hipótese e marcos provados; não Tema1002 nem dez anos para qualquer restrição.
• Perícia deve separar área perdida e dano ao remanescente, sem duplicar verbas.
• Juros e correção exigem cotejo temporal de Lei14.620, ADI2332, título e EC136 antes de cálculo; não reutilize tabela histórica ou atualizar duas vezes a mesma base.
• Honorários têm disciplina especial no art.27§§1/3II; não presumir tabela geral da Fazenda.
• Roteiro dirigido não certifica perícia, todos regimes e precedentes, cálculo ou caso concreto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
