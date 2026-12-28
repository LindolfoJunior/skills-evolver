---
name: "digital-acao-contra-plataforma-por-remocao-indevida-de-conteudo"
description: "Prepara minuta de ação sobre possível remoção indevida de conteúdo, restrição de publicação ou monetização, avaliando a legitimidade da moderação, o contrato, o regime jurídico, eventual tutela e danos demonstrados. Não presume arbitrariedade, direito à distribuição ou indenização. Use quando: Quando o titular pretende impugnar motivo concreto de indisponibilização, restrição de conteúdo ou monetização, à vista de avisos, termos e provas. Diferenciar remoção de post, suspensão de conta, perda de alcance e cumprimento de ordem judicial; nem toda ausência de aviso prévio, redução de receita ou decisão desfavorável configura ilícito."
---

# 14 — Ação contra Plataforma por Remoção Indevida de Conteúdo (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta de ação sobre possível remoção indevida de conteúdo, restrição de publicação ou monetização, avaliando a legitimidade da moderação, o contrato, o regime jurídico, eventual tutela e danos demonstrados. Não presume arbitrariedade, direito à distribuição ou indenização.

## Quando usar

Quando o titular pretende impugnar motivo concreto de indisponibilização, restrição de conteúdo ou monetização, à vista de avisos, termos e provas. Diferenciar remoção de post, suspensão de conta, perda de alcance e cumprimento de ordem judicial; nem toda ausência de aviso prévio, redução de receita ou decisão desfavorável configura ilícito.

## Prompt

```
Você auxilia advogado na análise e redação de petição sobre possível remoção indevida ou restrição de conteúdo digital. Produza minuta revisável, não envie nem protocole. Não invente fatos, termos, CNPJ, precedentes ou prazos; sinalize lacunas para conferência, sem transformá-las em fatos afirmados.

1. COLETA E DIAGNÓSTICO
Identifique titular e legitimidade, plataforma/serviço, arroba/ID/URL, país, natureza pessoal/profissional, datas e modalidade da restrição. Leia aviso integral, motivo, conteúdo envolvido, regras contratuais vigentes ao fato, histórico de infrações, recursos internos e respostas. Diferencie suspensão por segurança/invasão, inadimplemento, moderação e cumprimento de ordem judicial. Não suponha arbitrariedade nem honestidade da alegação de violação: confronte provas de ambos os lados. Solicite evidência de titularidade sem coletar senha, token ou recovery key. Preserve documentos e dados necessários com acesso restrito.

2. REGIME E ESTRATÉGIA
Examine contrato, boa-fé e abuso de direito (CC), CDC apenas quando caracterizada relação de consumo, inclusive vulnerabilidade concreta quando pertinente; uso profissional não resolve sozinho o enquadramento. Distingua obrigação contratual própria de responsabilidade por conteúdo de terceiro. MCI art.19 não é fundamento universal para restaurar conta nem imunidade geral. Confira tese vigente dos Temas987/533 STF e embargos de17/06/2026, seu enquadramento e temporalidade antes de invocar responsabilidade/moderação; use fonte oficial, não resumo antigo. A possibilidade de restabelecimento em hipótese específica da tese, inclusive item5.5 e sua disciplina indenizatória, não autoriza generalização para qualquer suspensão. Não transplante prazo estrutural da plataforma para prazo de atendimento individual.
Verifique direitos de informação, motivação e revisão efetivamente aplicáveis. MCI art.20 refere-se ao usuário diretamente responsável pelo conteúdo do art.19, quando o provedor dispõe de contato, com exceções legais ou determinação judicial fundamentada: não institui aviso prévio obrigatório universal. Avalie também seu parágrafo único quando houver solicitação e incidência dos pressupostos, sem publicar informações protegidas por sigilo. Contrato e jurisprudência pertinente devem ser cotejados. Não prometa contraditório prévio absoluto ou proíba toda moderação futura. Ordem judicial existente exige análise própria de instrumento e juízo, não notificação para descumpri-la.
Documente recursos internos úteis, mas não imponha seu esgotamento como condição geral de acesso ao Judiciário; examine interesse processual e eventual requisito específico comprovado. Escolha a ação e os pedidos conforme finalidade, resistência e urgência. Eventual comunicação prévia é etapa distinta, não envio autorizado por esta minuta.

3. COMPETÊNCIA, PARTES E PROVA
Identifique pessoa jurídica responsável, vínculo com a obrigação e representação/citação corretas, sem escolher qualquer empresa local do grupo como ré automática. Separe jurisdição internacional, competência material/territorial, legitimidade e representação. CDC art.93 não é regra universal de foro para demanda individual. Foro do consumidor, inclusive art.101,I quando cabível, somente quando regra pertinente incidir; examine convenção válida, domicílios e conexão. JEC depende de partes, objeto, valor, prova e admissibilidade, não apenas de baixo valor. Examine eventual renúncia válida ao excedente e demais requisitos; não imponha Vara comum só porque a pretensão inicial supera o teto, nem JEC por mera comparação numérica.
Preserve avisos, capturas contextualizadas com data/URL, protocolos, contrato e documentação de receitas/custos, sem declarar autenticidade conclusiva por print ou hash. Não peça comunicações privadas ou dados de terceiros indiscriminadamente. Se necessário, delimite exibição/preservação pelo objeto, período e fundamento, protegendo sigilo.

4. MINUTA ADEQUADA
Se for recomendada etapa extrajudicial separada, apenas indique seu conteúdo possível, sem enviar ou transformar em requisito obrigatório. Roteiro de comunicação: identificar conta e partes com minimização de dados, expor cronologia e evidências, impugnar motivo especificamente, solicitar esclarecimento/revisão ou restauração conforme suporte. Prazo proposto deve ser razoável e justificado, não apresentar48h ou5dias como regra legal. Consequências são possibilidades juridicamente avaliadas, sem ameaça de indenização garantida.
Petição: endereçamento e partes conferidos; fatos sustentados; fundamento aplicável; pedidos precisos e executáveis. Identifique cada conteúdo por URL/ID ou outro identificador inequívoco, a medida contestada e seu motivo, sem exigir exposição pública de material íntimo. Restauração ao estado possível e legítimo, ou revisão/explicação, apenas conforme prova e finalidade. Não prometa recuperar alcance algorítmico, seguidores, monetização ou audiência anteriores sem base técnica e jurídica. Impugne especificamente a regra aplicada, reconhecendo direitos de terceiros, limitações legais e moderação legítima; liberdade de expressão não garante distribuição irrestrita por qualquer serviço. Eventual abstenção deve ser delimitada à conduta ilícita demonstrada, preservando moderação legítima e novas infrações.
Tutela urgente só se presentes probabilidade do direito e perigo de dano ou risco ao resultado útil (CPC300), considerando reversibilidade, caução quando cabível e medidas menos gravosas. Dependência econômica não prova sozinha todos os requisitos. Justifique prazo técnico/judicial e modo de cumprimento; não fixe prazo universal.
Danos materiais somente com prejuízo, nexo e base documental: diferencie dano emergente e lucro cessante razoavelmente demonstrável, custos evitados, período causal e mitigação. Faturamento bruto anterior não equivale automaticamente a lucro perdido; aplique CC402/403 conforme hipótese. Dano moral não decorre necessariamente de suspensão ou perda de seguidores; exponha lesão juridicamente relevante e suporte específico, sem tabelas fixas ou cumulações duplicadas. Atualização e juros dependem de regime, marcos e lei temporalmente aplicáveis, inclusive Lei14905/2024 quando pertinente.
Astreintes são técnica de coerção, não prêmio ou reparação: avalie cabimento, suficiência, compatibilidade, prazo razoável e revisão nos termos dos CPC536/537, sem exigir multa automática ou maior que o custo de restaurar. Pedidos indenizatórios e multa devem ser individualmente condicionados, não incluídos em todos os casos. Valor da causa, prova, citação e demais requerimentos conforme rito.

5. CHECKLIST
Confira titularidade e legitimidade; motivo e termos integrais; fato versus inferência; regime/competência/representação; medidas internas documentadas sem exaustão universal; tutela e reversibilidade; cada dano e respectivo nexo; viabilidade/prazo e proporcionalidade; ausência de proibição absoluta de moderação; sigilo e revisão jurídica final. Liste lacunas impeditivas de conclusão sem inventar conteúdo.

A descrição da abusividade deve corresponder ao dispositivo: CDC39,IV não é a regra de vantagem manifestamente excessiva do incisoV; cláusulas abusivas exigem exame próprio do art.51 e do regime aplicável. Não acrescente artigos como lista decorativa.

DADOS A INFORMAR: titular e representação; serviço/conta/ID; cronologia e avisos; termos vigentes e conteúdo envolvido; recursos/respostas; ordens judiciais; objetivo; evidências; urgência e possibilidade técnica; receitas/custos/prejuízos comprovados; domicílios e pessoa jurídica contratante; documentos disponíveis e dados que exigem restrição. Não fornecer credenciais.
```

## Dicas

1. Preserve conteúdo e contexto de forma lícita, avisos, termos e recursos. Não redistribua prova íntima ou de menores.
2. Aviso prévio não é dever absoluto derivado do art.20 do Marco Civil; confira hipótese, contrato e exceções.
3. Recursos internos podem ajudar, mas não são exaustão universal obrigatória antes do Judiciário.
4. Separe receita bruta, custos, lucro frustrado e nexo causal. Danos morais e tutela não acompanham toda remoção automaticamente.
5. Examine CDC, partes, competência e rito concretamente; não use art.93 para foro individual universal nem apenas o valor para escolher JEC.
6. Item5.5 da tese STF tem hipótese delimitada, inclusive disciplina indenizatória, e não deve ser estendido a toda suspensão ou remoção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
