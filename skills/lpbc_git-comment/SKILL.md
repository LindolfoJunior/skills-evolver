---
name: lpbc_git-comment
description: Generate commit messages (title and body) from file changes. Use when user asks for git commit message, commit comment, or writes '/create git comment @<path>'.
---

# Git Comment

Generate a commit message for changes in a specific file.

## Quick start

1. Identify the file path from the user's request.
2. Run `git diff HEAD -- <path>` to load all changes.
3. Summarize the changes into a concise title (max 72 chars) and a detailed body.
4. Return the text ready to copy, without running `git commit`.

## Rules

- Output in Portuguese (pt-BR) to match project conventions.
- Do not perform git mutations (add, commit, push, reset).
- Title should start with a verb in imperative form (e.g., refactor, feat, fix).
- Body should list the main changes as bullet points.
- Do not include a blank line between the title and the body.
- If the file has no changes, report that clearly.

## Example output

```
refactor(PropostaService): implementa fluxo completo de proposta
- Adiciona validação e atualização de proponente e representantes
- Cria métodos para beneficiários e locais de risco
- Implementa questionários de subvenção federal e estadual
- Gera parcelas e recalcula valores de subvenção
- Adiciona aceite/cancelamento com integrações
```
