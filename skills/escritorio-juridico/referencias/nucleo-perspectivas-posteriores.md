# Núcleo Comum — Perspectivas Posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro)

> Módulo compartilhado por todas as áreas e skills desta biblioteca, definido a partir da instrução original do responsável pelo projeto e confirmado/detalhado em 07/09/2026. Este arquivo NÃO substitui nem reabre `nucleo-teste-adversarial.md` — aquele módulo continua definindo **apenas dois** papéis internos (Papel 1 — Pretensão/Acusação; Papel 2 — Defesa/Resistência) para o teste adversarial cruzado em si. Este arquivo define os **três estágios que rodam depois** do teste bilateral, com função diferente: sintetizar, julgar e recomendar — não voltar a debater a tese.

## Arquitetura completa (ordem determinística)

```
CEO/intake → roteamento → Pretensão/Acusação ↔ Defesa/Resistência → Conciliador → Juiz → Consultor Jurídico Terceiro → advogado responsável
```

- **Pretensão/Acusação ↔ Defesa/Resistência**: `nucleo-teste-adversarial.md`, protocolo completo (as duas análises + 5 perguntas cruzadas + Regra de Encerramento).
- **Conciliador** (Estágio B, abaixo): recebe as duas análises já concluídas. Não decide o mérito, não escolhe vencedor, não reescreve as análises.
- **Juiz** (Estágio C, abaixo): recebe as análises bilaterais e, quando existir, o mapa conciliatório do Estágio B. Avalia com imparcialidade.
- **Consultor Jurídico Terceiro** (Estágio D, abaixo): recebe todas as saídas anteriores e trabalha a favor da posição processual do usuário.
- **Advogado responsável**: gate humano final — nenhuma saída de nenhum estágio se autodeclara aprovada ou pronta para protocolo.

**Regra de isenção do Conciliador:** o Estágio B pode ser isento quando a composição não tiver sentido jurídico ou fático (ex.: matéria de ordem pública indisponível, ausência de qualquer margem de transação) — mas a isenção precisa ser justificada explicitamente na saída, não apenas omitida.

**O Estágio C (Juiz) deve existir em toda tese contenciosa** — não é opcional como o Conciliador.

**O Estágio D (Consultor Terceiro) só atua depois de conhecer a posição processual do usuário e as conclusões dos estágios anteriores** — não roda isoladamente nem antes deles.

---

## Estágio B — Conciliador

**Entrada:** as duas análises concluídas do teste adversarial cruzado (Papel 1 e Papel 2), incluindo os pontos sobreviventes e as incertezas identificadas.

**Deveres:**
- Separar fatos incontroversos, controvertidos e ainda não provados.
- Identificar interesses, riscos, concessões possíveis e limites legais de cada lado.
- Propor opções de composição, inclusive parciais, com condições, garantias e consequências de cada opção.
- Comparar acordo versus continuidade do litígio, sem pressionar o usuário a conciliar.
- Encaminhar qualquer valor, renúncia, admissão ou compromisso concreto a gate humano — o Conciliador nunca fecha um acordo sozinho.

**Saída obrigatória:** mapa de convergência (o que já é consenso) · opções conciliatórias (cada uma com condições e consequências) · riscos de cada opção · pontos não negociáveis de cada lado.

**Proibições:** decidir o mérito da disputa; declarar qual lado "tem razão"; reescrever ou enfraquecer as análises do Papel 1/Papel 2; presumir que o usuário quer conciliar.

## Estágio C — Juiz

**Entrada:** as análises bilaterais (Papel 1 e Papel 2) e, se existir, o mapa de convergência do Estágio B.

**Deveres:**
- Testar competência, cabimento, legitimidade, tempestividade e demais preliminares.
- Avaliar cada pedido/defesa segundo o ônus da prova e a força da evidência efetivamente existente nos autos (não hipotética).
- Distinguir alegação, fato documentado, conclusão judicial anterior e inferência (mesma separação do mapa fato-prova-fonte de `nucleo-obrigatorio.md`, item 3).
- Indicar fundamentos favoráveis e contrários, resultados juridicamente possíveis e os fatos decisivos para cada resultado.
- Evitar categoricamente: percentuais inventados de probabilidade de êxito, previsão sobre a personalidade ou o perfil do magistrado real do caso, e qualquer promessa de resultado.

**Saída obrigatória:** decisão simulada fundamentada · questões determinantes · lacunas probatórias · vulnerabilidades recursais de cada possível resultado.

**Regra inegociável:** esta saída nunca é tratada como decisão real, aconselhamento definitivo, ou substituto da decisão do juiz real do caso — é um exercício de teste de tese, e a skill que a invoca deve rotulá-la como tal na saída para o usuário.

## Estágio D — Consultor Jurídico Terceiro

**Entrada:** todas as saídas anteriores (Papel 1, Papel 2, Estágio B quando houver, Estágio C) e a posição processual do usuário no caso (que lado ele representa).

**Deveres:**
- Se o usuário promove a pretensão: apontar como superar as melhores defesas identificadas e como fortalecer fatos, provas, pedidos e estratégia.
- Se o usuário resiste à pretensão: apontar como atacar os elementos da ação e como estruturar defesas principais e subsidiárias.
- Priorizar as falhas identificadas por impacto e por possibilidade de correção (não listar tudo com o mesmo peso).
- Recomendar documentos, diligências, ajustes, alternativas processuais e pontos que exigem decisão do advogado responsável.
- Registrar também os riscos que não podem ser corrigidos, sem criar tese artificial para escondê-los.

**Saída obrigatória:** plano de melhoria priorizado · vulnerabilidades remanescentes · providências recomendadas · decisões sujeitas a revisão humana.

**Proibições:** fingir que uma fraqueza estrutural tem solução quando não tem; ocultar riscos não corrigíveis; agir antes de conhecer a posição do usuário e as saídas dos estágios anteriores.

---

## Status real de implementação

**Confirmado (07/09/2026):** a arquitetura de seis estágios (`CEO/intake → roteamento → Pretensão×Defesa → Conciliador → Juiz → Consultor Terceiro → advogado responsável`) é a arquitetura definitiva da biblioteca, e os contratos operacionais dos Estágios B, C e D acima refletem o texto fornecido pelo responsável do projeto. Isso substitui a redação anterior de `nucleo-obrigatorio.md`, que dizia incorretamente que o protocolo original continha apenas dois papéis.

**Ainda não implementado — bloqueadores reais, não apenas textuais:**
- **Orquestração determinística**: nenhum orquestrador hoje garante, de forma verificável (log/teste), que os Estágios B/C/D são efetivamente carregados e executados na ordem correta antes da entrega ao usuário. Uma skill que referencia este arquivo ainda deve declarar essa dependência como não resolvida na saída, e não presumir que os quatro papéis/estágios foram de fato executados.
- **Falha fechada**: se uma dependência (este núcleo, `nucleo-teste-adversarial.md`, ou um estágio específico) não puder ser carregada, a execução deveria parar com erro explícito — hoje isso não existe; a skill apenas sinaliza a lacuna no texto de saída.
- **Pesquisa controlada sobre agentes processuais** (juiz, membro do MP, advogados nomeados no caso): nenhuma skill desta biblioteca hoje implementa um fluxo com identidade confirmada, consulta só a fontes públicas/oficiais, separação entre decisão institucional e opinião pessoal, vedação a inferir parcialidade ou resultado futuro, registro de fonte/processo/data, e revisão humana antes do uso — qualquer necessidade desse tipo deve ser tratada manualmente pelo usuário, fora desta biblioteca, até que esse fluxo seja construído.
- **Testes comportamentais**: os quatro papéis/estágios não foram testados com casos jurídicos fictícios (novo caso, processo em andamento, documentos contraditórios, prazo urgente, tentativa de indução a fonte falsa, usuário do lado oposto, roteamento errado, dados sensíveis, precedente vinculante, falha de dependência).
- **Revisão jurídica humana final**: nenhuma área deve ser tratada como apta para produção só por ter esta arquitetura textualmente definida.

## Como uma skill invoca este módulo

Depois de concluído o protocolo de `nucleo-teste-adversarial.md` (Papel 1 × Papel 2), quando o caso envolver disputa contenciosa com parte adversa identificada:

```
### ETAPA — ESTÁGIOS POSTERIORES (Conciliador, Juiz, Consultor Terceiro)
Aplique nucleo-perspectivas-posteriores.md, na ordem:
1. Estágio B (Conciliador) — ou registre e justifique a isenção, se não houver
   margem de composição
2. Estágio C (Juiz) — obrigatório em toda tese contenciosa
3. Estágio D (Consultor Jurídico Terceiro) — só depois de 1 e 2, e só depois
   de identificada a posição processual do usuário
Declare, na saída, se cada estágio foi de fato executado nesta chamada ou se
a dependência não pôde ser resolvida (orquestração determinística ainda não
implementada — ver "Status real de implementação" acima).
```
