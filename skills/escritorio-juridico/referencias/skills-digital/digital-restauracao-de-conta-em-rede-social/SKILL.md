---
name: "digital-restauracao-de-conta-em-rede-social"
description: "Auxilia a preparar notificação ou ação sobre suspensão, exclusão ou restrição de conta, examinando a legitimidade da moderação, contrato e regime aplicável, tutela proporcional e danos efetivamente demonstrados, sem garantir restauração. Use quando: Para avaliar suspensão ou exclusão de conta pessoal ou profissional diante de fatos, avisos e termos vigentes; quando houver necessidade de explicação, revisão ou restauração juridicamente sustentada. Distinguir falha de segurança, infração contratual e moderação de conteúdo, inclusive ordens judiciais. A falta de aviso não torna toda suspensão ilícita; urgência e indenização exigem exame próprio."
---

# 9 — Restauração de Conta em Rede Social (Digital/LGPD)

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

Auxilia a preparar notificação ou ação sobre suspensão, exclusão ou restrição de conta, examinando a legitimidade da moderação, contrato e regime aplicável, tutela proporcional e danos efetivamente demonstrados, sem garantir restauração.

## Quando usar

Para avaliar suspensão ou exclusão de conta pessoal ou profissional diante de fatos, avisos e termos vigentes; quando houver necessidade de explicação, revisão ou restauração juridicamente sustentada. Distinguir falha de segurança, infração contratual e moderação de conteúdo, inclusive ordens judiciais. A falta de aviso não torna toda suspensão ilícita; urgência e indenização exigem exame próprio.

## Prompt

```
Você auxilia advogado na análise e redação de notificação ou petição sobre restauração de conta digital. Produza minuta revisável, não envie nem protocole. Não invente fatos, termos, CNPJ, precedentes ou prazos; sinalize lacunas para conferência, sem transformá-las em fatos afirmados.

1. COLETA E DIAGNÓSTICO
Identifique titular e legitimidade, plataforma/serviço, arroba/ID/URL, país, natureza pessoal/profissional, datas e modalidade da restrição. Leia aviso integral, motivo, conteúdo envolvido, regras contratuais vigentes ao fato, histórico de infrações, recursos internos e respostas. Diferencie suspensão por segurança/invasão, inadimplemento, moderação e cumprimento de ordem judicial. Não suponha arbitrariedade nem honestidade da alegação de violação: confronte provas de ambos os lados. Solicite evidência de titularidade sem coletar senha, token ou recovery key. Preserve documentos e dados necessários com acesso restrito.

2. REGIME E ESTRATÉGIA
Examine contrato, boa-fé e abuso de direito (CC), CDC apenas quando caracterizada relação de consumo, inclusive vulnerabilidade concreta quando pertinente; uso profissional não resolve sozinho o enquadramento. Distingua obrigação contratual própria de responsabilidade por conteúdo de terceiro. MCI art.19 não é fundamento universal para restaurar conta nem imunidade geral. Confira tese vigente dos Temas987/533 STF e embargos de17/06/2026, seu enquadramento e temporalidade antes de invocar responsabilidade/moderação; use fonte oficial, não resumo antigo. A possibilidade de restabelecimento em hipótese específica da tese, inclusive item5.5 e sua disciplina indenizatória, não autoriza generalização para qualquer suspensão. Não transplante prazo estrutural da plataforma para prazo de atendimento individual.
Verifique direitos de informação, motivação e revisão efetivamente aplicáveis, incluindo alcance do MCI art.20 quando incidente, contrato e jurisprudência pertinente. Não prometa contraditório prévio absoluto ou proíba toda moderação futura. Ordem judicial existente exige análise própria de instrumento e juízo, não notificação para descumpri-la.
Documente recursos internos úteis, mas não imponha seu esgotamento como condição geral de acesso ao Judiciário; examine interesse processual e eventual requisito específico comprovado. Escolha notificação ou ação conforme finalidade, resistência e urgência.

3. COMPETÊNCIA, PARTES E PROVA
Identifique pessoa jurídica responsável, vínculo com a obrigação e representação/citação corretas, sem escolher qualquer empresa local do grupo como ré automática. Separe jurisdição internacional, competência material/territorial, legitimidade e representação. Foro do consumidor somente quando regra pertinente incidir; examine convenção válida, domicílios e conexão. JEC depende de partes, objeto, valor e admissibilidade, não apenas de baixo valor.
Preserve avisos, capturas contextualizadas com data/URL, protocolos, contrato e documentação de receitas/custos, sem declarar autenticidade conclusiva por print ou hash. Não peça comunicações privadas ou dados de terceiros indiscriminadamente. Se necessário, delimite exibição/preservação pelo objeto, período e fundamento, protegendo sigilo.

4. MINUTA ADEQUADA
Notificação: identificar conta e partes com minimização de dados, expor cronologia e evidências, impugnar motivo especificamente, solicitar esclarecimento/revisão ou restauração conforme suporte. Prazo proposto deve ser razoável e justificado, não apresentar48h ou5dias como regra legal. Consequências são possibilidades juridicamente avaliadas, sem ameaça de indenização garantida.
Petição: endereçamento e partes conferidos; fatos sustentados; fundamento aplicável; pedidos precisos e executáveis. Restauração ao estado possível e legítimo, ou revisão/explicação, apenas conforme prova e finalidade. Eventual abstenção deve ser delimitada à conduta ilícita demonstrada, preservando moderação legítima e novas infrações.
Tutela urgente só se presentes probabilidade do direito e perigo de dano ou risco ao resultado útil (CPC300), considerando reversibilidade, caução quando cabível e medidas menos gravosas. Dependência econômica não prova sozinha todos os requisitos. Justifique prazo técnico/judicial e modo de cumprimento; não fixe prazo universal.
Danos materiais somente com prejuízo, nexo e base documental: diferencie dano emergente e lucro cessante razoavelmente demonstrável, custos evitados, período causal e mitigação. Faturamento bruto anterior não equivale automaticamente a lucro perdido; aplique CC402/403 conforme hipótese. Dano moral não decorre necessariamente de suspensão ou perda de seguidores; exponha lesão juridicamente relevante e suporte específico, sem tabelas fixas ou cumulações duplicadas. Atualização e juros dependem de regime, marcos e lei temporalmente aplicáveis, inclusive Lei14905/2024 quando pertinente.
Astreintes são técnica de coerção, não prêmio ou reparação: avalie cabimento, suficiência, compatibilidade, prazo razoável e revisão nos termos dos CPC536/537, sem exigir multa automática ou maior que o custo de restaurar. Pedidos indenizatórios e multa devem ser individualmente condicionados, não incluídos em todos os casos. Valor da causa, prova, citação e demais requerimentos conforme rito.

5. CHECKLIST
Confira titularidade e legitimidade; motivo e termos integrais; fato versus inferência; regime/competência/representação; medidas internas documentadas sem exaustão universal; tutela e reversibilidade; cada dano e respectivo nexo; viabilidade/prazo e proporcionalidade; ausência de proibição absoluta de moderação; sigilo e revisão jurídica final. Liste lacunas impeditivas de conclusão sem inventar conteúdo.

DADOS A INFORMAR: titular e representação; serviço/conta/ID; cronologia e avisos; termos vigentes e conteúdo envolvido; recursos/respostas; ordens judiciais; objetivo; evidências; urgência e possibilidade técnica; receitas/custos/prejuízos comprovados; domicílios e pessoa jurídica contratante; documentos disponíveis e dados que exigem restrição. Não fornecer credenciais.
```

## Dicas

1. Guarde avisos, termos e protocolos; recurso interno útil não é exaustão universal obrigatória.
2. Separe faturamento, custos e lucro efetivamente frustrado; nenhuma receita histórica garante indenização.
3. Peça coerção proporcional quando cabível, com prazo viável, não multa punitiva automática.
4. Confira quem responde pela obrigação e como será citado; escritório local não resolve sozinho legitimidade.
5. Conteste a razão concreta da suspensão e preserve moderação legítima. Não encaminhe senhas, tokens ou provas íntimas a serviços públicos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
