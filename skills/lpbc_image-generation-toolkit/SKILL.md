---
name: lpbc_image-generation-toolkit
description: Choose the right AI image-generation engine (Codex built-in tool, Kimi gateway, CLI fallback, or others added later) for a raster-image task, apply cross-engine prompt/transparency/asset-management principles, and accumulate hub-owned learnings across engines and sources. Use when generating or editing a bitmap image and more than one engine could apply, or when a newly analyzed image-generation skill (from Manus, Kimi, or elsewhere) needs to feed durable improvements into the hub instead of being lost. Do not use for SVG/vector/code-native visuals — see canvas-design or explainer-graphic for those.
---

# Image Generation Toolkit

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Hub-owned decision layer and learnings ledger for AI image generation, sitting above the individual engine skills.

## Por que esta skill existe

`lpbc_imagegen` é a skill de engine propriamente dita: veio do bundle do Codex e hoje vive na raiz de `skills/`, versionada e com `LEARNINGS.md` próprio (a antiga pasta `skills/.system/` foi removida em `5cdf1ff`). Como a origem é externa, um resync futuro pode sobrescrevê-la — por isso o conhecimento que vale para mais de um engine mora aqui, e não lá. Esta skill é o lugar hub-owned que:

- decide qual engine usar entre os disponíveis;
- documenta princípios que valem para qualquer engine (prompt, transparência, versionamento de asset);
- recebe e acumula aprendizados de uso via `LEARNINGS.md`, inclusive os extraídos ao analisar novas skills de geração de imagem de pacotes externos (Manus, Kimi, etc.) que ainda não foram promovidas — ver grupo D em `MEMORY.md` na raiz do hub.

## Engines disponíveis

| Engine | Onde vive | Quando usar | Custo/requisito |
|---|---|---|---|
| Codex built-in (`image_gen`) | `lpbc_imagegen` (default mode) | Padrão para geração/edição, incluindo fundo transparente | Nenhuma chave necessária |
| CLI fallback (`gpt-image-2` / `gpt-image-1.5`) | `lpbc_imagegen` (fallback mode, `scripts/image_gen.py`) | Só quando o usuário pede explicitamente controle de CLI/API/modelo, ou confirma o fallback de `gpt-image-1.5` | Requer `OPENAI_API_KEY` |
| Kimi gateway | `lpbc_image_generation` (hub, promovida do pacote Kimi) | Quando o runtime é Kimi, ou quando o projeto já usa a agent-gw SDK e precisa de controle fino de resolução/proporção/imagens de referência via URL pública | Requer `KIMI_API_KEY` |

Novos engines (por exemplo, um futuro achado do Manus ou de outro pacote) entram nesta tabela e nas seções abaixo, não como skills soltas — a menos que o engine tenha um contrato de API/CLI grande o bastante para merecer skill própria (como já é o caso de `lpbc_image_generation`), caso em que esta skill referencia a skill dedicada em vez de duplicar o conteúdo.

## Como decidir

1. Sem indicação em contrário, prefira o built-in do Codex (sem chave, cobre a maioria dos casos, já suporta transparência nativa).
2. Se o projeto/tarefa já opera no runtime Kimi ou precisa de parâmetros que só a API Kimi expõe (resolução 4K, proporções fixas, imagem de referência via URL), use `lpbc_image_generation`.
3. Só caia para CLI fallback (`gpt-image-2`/`gpt-image-1.5`) se o usuário pedir explicitamente controle de modelo/API, ou confirmar o fallback de transparência nativa.
4. Nunca troque de engine silenciosamente por causa de uma limitação — avise o usuário e peça confirmação.

## Princípios cruzados entre engines

- **Transparência**: prefira sempre pedir fundo transparente nativo ao engine escolhido antes de recorrer a qualquer workaround de chroma-key; workarounds locais só valem a pena se o engine ativo não suportar alfa nativo.
- **Caminho de salvamento**: nunca deixe um asset referenciado pelo projeto apenas no diretório temporário/padrão do engine (`$CODEX_HOME/generated_images/...` ou equivalente) — mova/copie para o workspace antes de finalizar.
- **Nomenclatura de versão**: não sobrescreva um asset existente sem pedido explícito; use um nome irmão versionado (`hero-v2.png`).
- **Prompt**: normalize prompts já detalhados; só amplie prompts genéricos quando a ampliação melhorar materialmente o resultado. Ver `references/prompting.md` e `references/sample-prompts.md` de `lpbc_imagegen` como base de princípios (não copiar verbatim: reescrever aqui qualquer princípio que valha para todos os engines).
- **Imagens de referência**: cheque se o engine ativo aceita caminho local ou exige URL pública antes de montar o comando. Esse é um padrão recorrente entre provedores, não peculiaridade de um só: o gateway Kimi rejeita caminho local em `--reference-image`, e o mesmo vale para `file://`/blob URLs em chamadas de visão/edição de imagem em outras integrações — quando o engine exigir URL pública, faça upload para o storage do projeto primeiro e passe a URL resultante.

## Manutenção e evolução

- `lpbc_imagegen` veio de um bundle externo e um resync pode sobrescrevê-la — nunca dependa dela para reter conhecimento do hub. Qualquer capacidade nova encontrada lá que valha a pena generalizar deve ser reescrita aqui.
- Ao analisar uma skill de geração de imagem de um pacote externo ainda não promovido (Manus, Kimi, outros), o destino de aprendizado cross-engine é esta skill; detalhes de API/contrato específicos de um provedor continuam na skill dedicada daquele provedor (ex.: `lpbc_image_generation` para Kimi).
- Segue o protocolo normal de evolução de skills do hub (`LEARNINGS.md` nesta pasta, promoção após 3+ hits).
