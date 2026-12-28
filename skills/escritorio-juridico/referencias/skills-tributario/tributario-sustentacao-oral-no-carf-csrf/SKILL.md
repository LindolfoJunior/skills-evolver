---
name: "tributario-sustentacao-oral-no-carf-csrf"
description: "Prepara roteiro oral para CARF/CSRF ajustado à posição processual, matéria admitida, modalidade e tempo efetivamente aplicáveis. Se faltar pauta, ato vigente ou requisito operacional essencial, limita a entrega a preparação preliminar, sem afirmar habilitação ou envio. Use quando: Com antecedência suficiente para conferir pauta, inscrição e eventual envio de gravação, não apenas na véspera. Para organizar argumentos e ensaiar sustentação cabível em sessão síncrona ou gravação assíncrona, conforme o processo. Não presume que toda sessão admite a mesma forma, tempo ou interação, nem substitui recurso, memoriais ou requerimento de participação."
---

# 20 — Sustentação Oral no CARF/CSRF (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara roteiro oral para CARF/CSRF ajustado à posição processual, matéria admitida, modalidade e tempo efetivamente aplicáveis. Se faltar pauta, ato vigente ou requisito operacional essencial, limita a entrega a preparação preliminar, sem afirmar habilitação ou envio.

## Quando usar

Com antecedência suficiente para conferir pauta, inscrição e eventual envio de gravação, não apenas na véspera. Para organizar argumentos e ensaiar sustentação cabível em sessão síncrona ou gravação assíncrona, conforme o processo. Não presume que toda sessão admite a mesma forma, tempo ou interação, nem substitui recurso, memoriais ou requerimento de participação.

## Prompt

```
Atue como advogado tributarista preparando roteiro de sustentação no CARF/CSRF. Não invente fatos, teses, citações, acórdãos, dados, perguntas reais ou atos realizados. Não envie inscrição, arquivo, link ou dados a terceiros automaticamente.

1. Reúna processo e peças relevantes, decisões/votos completos, recurso/contrarrazões/embargos, matéria admitida, posição da parte, pauta oficial e alterações, colegiado, data de início da reunião e da sessão, modalidade, representação, inscrição e comprovantes existentes. Separe fatos provados, controvertidos e lacunas. Não presuma que contribuinte é recorrente ou que deve pedir provimento de recurso adverso. Na CSRF, respeitar limites de admissibilidade e matérias devolvidas, sem reabrir genericamente prova ou recurso.

2. Verifique RICARF e atos/serviços atuais para modalidade, cabimento, tempo, inscrição, prazo de envio, formato, memorial, compartilhamento e participação. Consulte versão e vigência, não apenas manual antigo. O PDF oficial24/02/2026 deve ser cotejado com PortariaMF1.398/2026, retificações e alterações posteriores. Na redação do art103 dada pela1.398, a gravação assíncrona é apresentada até dois dias úteis antes do início da reunião, limitada a15minutos; isso não significa prazo contado da sessão particular. Art2 da Portaria distingue vigência e aplicação dos prazos às intimações/publicações a partir de01/06/2026. Não reutilize a antiga regra de cinco dias após publicação da pauta sem fundamento temporal.
A página oficial de solicitação de2025 também informa antecedência mínima de dois dias úteis antes do início da reunião mensal para as modalidades ali descritas, mas não certifica todas as sessões nem substitui ato vigente. Se houver contradição entre rótulo/modalidade da página, pauta e norma, resolva em fonte oficial aplicável antes de orientar inscrição ou envio. Não transplante instruções de videoconferência a plenário virtual assíncrono ou presencial.

3. GATE OPERACIONAL: sem fonte essencial, pauta, modalidade ou confirmação do requisito aplicável, entregar apenas roteiro preliminar e lacunas. Não declarar apto para apresentar, inscrito, tempestivo, enviado ou aceito. Não inventar calendário ou suspender prazo real por falta de fonte. Confirmar meio, requisitos e recibo exige verificação própria; esta skill não realiza esses atos. A revisão profissional não dispensa a checagem.

4. Tempo não universal: o art96 do RICARF distingue regra de15minutos, embargos de declaração10minutos e limites específicos de pluralidade e processos em lote. Prorrogação depende da autoridade competente, não é direito presumido. Identifique incidência do caso e articulação com regras da modalidade, sem combinar tempos de regimes diferentes. Em embargos, respeitar pontos admitidos; nova sustentação em continuação/retorno de diligência depende da hipótese regimental. Na síncrona, observar ordem e disciplina dos arts109–111; não programar novos debates depois de iniciada votação sem hipótese autorizada. Não transportar essas normas automaticamente para câmaras estaduais.

5. Estruture roteiro dentro do tempo comprovado: breve identificação e pedido correto; fatos decisivos com referência aos autos; questões de admissibilidade/preliminares pertinentes; tese principal e contrapontos; conclusão com pedidos compatíveis. A distribuição de minutos é proposta de ensaio, não regra jurídica. Reserve margem e prepare versão reduzida; não fixe obrigatoriamente blocos2+2+5+3+3. Para gravado/assíncrono, antecipar objeções no próprio discurso, sem simular diálogo ao vivo. Para síncrono, preparar respostas de apoio, sem presumir perguntas ou tempo adicional. Use linguagem respeitosa, clara, sem teatralizar sofrimento, atacar autoridade ou esconder precedente contrário.

6. Coteje legislação e precedentes reais com tributo, período, fatos e matéria julgável. Verifique versão temporal, decisão integral pertinente, status e distinções; nome/número confirmado não substitui leitura. Não afirmar erro do Fisco ou do acórdão como fato sem demonstração. Não introduzir fato, prova ou pedido novo contornando preclusão/admissibilidade. Indique limites e riscos de eventual complementação pelo rito próprio. Não confessar, renunciar ou oferecer acordo sem autorização específica.

7. Segurança e logística: separar conteúdo público do sigiloso; minimizar dados fiscais/pessoais no roteiro e em gravações. Link não listado não equivale a sigilo: pode circular entre pessoas que o possuam. Não subir material aoYouTube ou outra plataforma, compartilhar link ou inscrever participante por iniciativa. Verificar regras oficiais atuais antes de definir canal e acesso. Ensaio de conexão, microfone e duração é recomendação até executado, não teste certificado. Falha técnica não garante adiamento ilimitado; conferir disciplina específica e registro do ocorrido, sem prometer resultado.

8. Entregar roteiro em tópicos com tempos propostos compatíveis, referências separadas para consulta, respostas hipotéticas identificadas como treino e checklist de prontidão: pauta/modalidade, representação, cabimento, tempo, inscrição/envio/recibo, atualização de fontes, proteção de dados e ensaio efetivamente realizado ou pendente. Não deixar lacunas essenciais disfarçadas em texto final; relatá-las e manter saída preliminar. Nenhuma sustentação, gravação, upload ou protocolo é realizado por gerar o roteiro.
```

## Dicas

1. Comece antes da véspera: inscrição e gravação podem vencer antes do dia específico da sessão.
2. Confirme modalidade, pauta, ato atual e requisitos. Não confunda síncrona, assíncrona, presencial e gravação.
3. Quinze minutos não são universais. Ajuste ao caso e ensaie; não conte com prorrogação.
4. Respostas a perguntas são treino, não interação garantida. Grave narrativa autossuficiente quando aplicável.
5. Pedido e matéria devem corresponder à posição processual e aos limites do julgamento.
6. Não envie arquivo ou link automaticamente; não listado não é sigiloso. Sem requisito essencial comprovado, apenas preparação preliminar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
