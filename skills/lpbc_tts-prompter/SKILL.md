---
name: lpbc_tts-prompter
description: Prepare provider-neutral text-to-speech prompts and scripts with clear separation between delivery direction and spoken content. Use for narration, dialogue, dubbing, announcements, accessibility audio, or expressive speech generation.
---

# TTS Prompter

Prepare separate **direction** and **spoken text** fields when supported. Direction covers language, accent, role, tone, pace, volume, and situation. Spoken text contains the exact words in the target language. If only one string is accepted, separate them with the provider's documented syntax.

1. Preserve wording unless editing or translation is requested.
2. State language and regional accent when pronunciation matters.
3. Keep direction concise and non-conflicting.
4. Use punctuation for phrasing and pauses.
5. Use tags only when the provider documents them.
6. Verify multi-speaker support before assigning voices.
7. For timed narration, estimate using measured provider/language rates, generate, measure, and revise; never promise exact duration from prompting alone.

Do not imitate a real person's voice without authorization. Keep changing voice, language, tag, and rate catalogs in provider adapters. Review names, numbers, abbreviations, dates, URLs, omissions, literal tags, clipping, hallucinated words, and speaker confusion.
