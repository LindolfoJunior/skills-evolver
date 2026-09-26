---
name: lpbc_speech-transcription
description: Design and implement provider-neutral speech-to-text workflows for uploaded or recorded audio, including validation, language hints, timestamps, privacy, retention, retries, and result verification. Use for transcription features in web, mobile, backend, or batch systems.
---

# Speech Transcription

Verify provider formats, size and duration limits, languages, timestamps, diarization, pricing, and retention before coding.

1. Identify whether input is a controlled upload, local file, recording, or remote URL.
2. Prefer controlled uploads. For remote URLs, allowlist schemes and hosts, block private/link-local networks, cap redirects and bytes, and validate final content type.
3. Enforce size, duration, type, and authorization server-side; never trust client flags or extensions.
4. Store audio privately with short-lived access and explicit retention/deletion.
5. Use language hints only when known and treat detection as uncertain for short or mixed-language audio.
6. Request timestamps, segments, diarization, or confidence only when supported and needed.
7. Apply bounded retries and idempotency for asynchronous work.
8. Validate and normalize responses before application use.

Obtain recording/transcription consent. Treat audio and transcripts as sensitive, minimize logs, restrict access, and disclose third-party processing and retention. Verify names, numbers, punctuation, speakers, missing sections, timing drift, noise, silence, clipping, and corrupt files. Preserve uncertainty instead of rewriting unclear speech.
