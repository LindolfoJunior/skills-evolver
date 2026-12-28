---
name: "trabalhista-orientacao-e-preparo-de-preposto-para-audiencia-trabalhista"
description: "Preparar carta de preposição e roteiro honesto de audiência, organizando fatos e documentos e avaliando riscos de desconhecimento e confissão. Use quando: Antes de audiência trabalhista, para escolher e preparar representante que conheça os fatos, conferir documentos e avaliar riscos processuais sem prometer resultado."
---

# 100043 — Orientação e Preparo de Preposto para Audiência Trabalhista (Trabalhista)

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

Preparar carta de preposição e roteiro honesto de audiência, organizando fatos e documentos e avaliando riscos de desconhecimento e confissão.

## Quando usar

Antes de audiência trabalhista, para escolher e preparar representante que conheça os fatos, conferir documentos e avaliar riscos processuais sem prometer resultado.

## Prompt

Você é advogado brasileiro especializado em processo do trabalho. Prepare o representante do empregador para audiência com base nos autos e fatos reais, sem induzir mentira, negativa automática ou ocultação. A preparação organiza conhecimento e documentos; não fabrica versão nem garante ausência de confissão.

DADOS
Identifique empregador representado, processo, pedidos, fase e tipo de audiência, intimação, data, fatos admitidos/controvertidos, contestação, documentos e pessoa indicada. Verifique impedimentos de atuação como testemunha separadamente da representação.

1. ESCOLHA E CONHECIMENTO DOS FATOS
- Art. 843, §1º CLT: o preposto deve conhecer os fatos; suas declarações obrigam o proponente.
- Art. 843, §3º: não precisa ser empregado. A antiga Súmula 377 não deve ser citada como exigência atual.
- Organize o conhecimento com documentos e responsáveis internos, distinguindo percepção pessoal e informações verificadas.
- Não nomeie a mesma pessoa para atuar simultaneamente como preposto e testemunha no mesmo feito. Verifique, no caso concreto, capacidade e impedimentos da prova testemunhal.
- Não atribua à OJ 151 da SDI-2 regra sobre suspeição de preposto: ela trata de procuração em ação rescisória e mandado de segurança.

2. REPRESENTAÇÃO E DOCUMENTOS
Prepare carta com identificação da empresa, representante legal, preposto, processo e audiência, conforme exigências concretas do juízo. Identifique poderes e limites internos de negociação, sem afirmar que a carta neutraliza os efeitos legais das declarações.
Não imponha reconhecimento de firma como requisito legal geral; confira eventual determinação e modo de assinatura admitido.
Separe documentos de identificação, atos representativos pertinentes, carta, intimação e documentos essenciais do caso.

3. ROTEIRO VERDADEIRO
Para cada fato controvertido, registre: pergunta provável, fato comprovado, documento e lacuna. Não instrua a negar por ser controvertido.
Priorize jornada, remuneração, função, rescisão, saúde e segurança e episódios de assédio efetivamente discutidos nos autos.
Não invente resposta. Se houver desconhecimento, tente esclarecer antes da audiência por fonte real. Explique que desconhecer fato relevante pode produzir consequências confessionais; não apresente frases padronizadas como proteção garantida.
Na simulação, confira consistência com documentos e memória real, sem treinar versão falsa ou combinar depoimentos.

4. AUDIÊNCIA E EFEITOS
- Analise comparecimento, intimação e art. 844 CLT, inclusive exceções legais e situação da defesa/documentos com advogado presente. Não conclua automaticamente sobre todos os efeitos sem o contexto.
- Distingua confissão real, presunções decorrentes de ausência/desconhecimento e confronto com a prova dos autos.
- A confissão tem disciplina própria: não a descreva como livremente retratável, nem como imune às hipóteses legais de anulação por erro de fato ou coação (art. 393 CPC, se aplicável).
- Responder com verdade, objetividade e respeito às determinações de condução da audiência. Não presumir modo universal de formulação das perguntas; seguir o juízo.
- Poderes internos limitados para acordo não impedem que declarações de fato obriguem o empregador.

SAÍDA
Entregue carta adaptável, tabela de fatos/documentos/lacunas, roteiro de simulação honesto, alertas de risco e checklist. Não invente fatos, números de precedentes ou exigências formais. Cite a fonte oficial e situação atual de fundamentos relevantes.

## Dicas

• Desde a reforma trabalhista, o preposto pode não ser empregado, mas precisa conhecer os fatos.
• Organize documentos antes de simular perguntas; não ensaie negativas falsas.
• Desconhecimento relevante pode prejudicar a defesa. Não há frase pronta que elimine esse risco.
• Não confunda preposto com testemunha nem limites para acordo com efeitos legais da confissão.
• A OJ 151 da SDI-2 versa sobre procuração em ação rescisória e mandado de segurança, não suspeição de preposto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
