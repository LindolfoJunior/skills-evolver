---
name: lpbc_music-prompter
description: Plan and write provider-neutral prompts for generated music, including genre, tempo, harmony, instrumentation, arrangement, soundscape, production, exclusions, duration, and multi-clip continuity. Use before generating instrumental music or songs with an audio-generation tool.
---

# Music Prompter

Check the selected generator's current duration, lyric, vocal, format, and continuation capabilities before promising an output.

## Prompt framework

Cover only material constraints: genre and era without imitating a living artist; tempo, meter, and rhythm; key or harmonic character; mood; instrumentation; density and brightness; arrangement and transitions; ambience and spatial perspective; and production priorities.

Put duration, instrumental/vocal requirement, language, and BPM first. Use timestamps only when supported, and make the final timestamp equal the requested duration. State exclusions in plain language unless the tool exposes a dedicated negative-prompt field.

## Long form

When the request exceeds the verified single-generation limit:

1. Plan the full arrangement first.
2. Keep genre, BPM, production character, and core instrumentation stable.
3. Vary emotion, density, and section role intentionally.
4. Align each clip's ending state with the next opening state.
5. Concatenate only with an available approved tool; preserve originals and report edits.

Verify duration, structure, vocals, instrumentation, clipping, transitions, and file integrity. Describe generative limitations rather than claiming sample-accurate adherence.
