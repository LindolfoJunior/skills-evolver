# Document Lab

`document-lab` is a small orchestration layer for inspecting, rendering, and
testing office documents and Python tooling. Domain skills declare what should be checked;
Document Lab resolves how to execute the technical operation and returns
structured evidence.

The MVP supports `.pptx` files and emits schema-versioned JSON reports.

## Commands

```text
document-lab doctor
document-lab inspect INPUT.pptx [--output DIR]
document-lab render INPUT.pptx [--output DIR] [--executor auto|docker|local]
document-lab test INPUT.pptx [--profile PROFILE.json] [--render]
document-lab python [OPTIONS] SCRIPT.py [-- SCRIPT_ARGS]
document-lab test-python [OPTIONS] [TARGET]
document-lab validate-python [OPTIONS] [TARGET]
document-lab run MANIFEST.json
```

Use `--json` before the subcommand to print the complete report:

```powershell
.\scripts\document-lab.ps1 --json doctor
```

## Quick start on Windows

No package installation is required for structural inspection:

```powershell
cd tools\document-lab
.\scripts\document-lab.ps1 inspect `
  ..\..\docs\sales-deck-builder\example.pptx `
  --output .\.document-lab\example
```

Run the environment diagnostics:

```powershell
.\scripts\document-lab.ps1 --json doctor
```

Start the persistent test container (it builds itself when missing or stopped):

```powershell
.\scripts\test-container.ps1
```

The first build downloads LibreOffice, Poppler, fonts, and Python packages and
can take several minutes. Subsequent builds reuse Docker's layer cache.

`--executor auto` prefers Docker and falls back to local tools. The local
renderer uses LibreOffice + Poppler when available, then Microsoft PowerPoint
on Windows.

The PowerShell wrapper treats a failed test-container bootstrap as fatal. A
local fallback must be explicitly authorized for the current process after the
Docker failure and its reason have been documented:

```powershell
$env:DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK = '1'
.\scripts\document-lab.ps1 --json doctor --capability python
Remove-Item Env:DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK
```

Do not persist this variable in a profile or repository configuration.

Run a command in the persistent container. Extra Python or Node dependencies
are installed in its named home volume and never in the host global runtime:

```powershell
.\scripts\test-container.ps1 -- python -m pytest -p no:cacheprovider tools/document-lab/tests
.\scripts\test-container.ps1 -PythonRequirements skills/mcp-builder/scripts/requirements.txt -- python script.py
.\scripts\test-container.ps1 -NpmPackages typescript,tsx -- npm --version
```

## Python execution

Check the capability before running a skill-generated script:

```powershell
.\scripts\document-lab.ps1 --json doctor --capability python
```

Agents locate this wrapper through `AI_DOCUMENT_LAB_HOME`, beside
`AI_SKILLS_HOME`, or at the default shared hub path. The repository-level and
user-level `AGENTS.md`/`CLAUDE.md` policies require this check before direct
local Python execution.

Run a script with a read-only workspace and a dedicated writable output:

```powershell
.\scripts\document-lab.ps1 --json python `
  --workspace C:\path\to\project `
  --output C:\path\to\project\.document-lab\analysis `
  C:\path\to\project\scripts\analyze.py `
  -- input.pptx
```

Inside the script, write generated files to the directory exposed by the
`DOCUMENT_LAB_OUTPUT` environment variable. The Docker executor mounts the
workspace read-only and disables networking by default.

Run tests or syntax-check + test validation. Syntax checks compile source in
memory, so the read-only workspace never receives `__pycache__` files:

```powershell
.\scripts\document-lab.ps1 test-python --workspace C:\path\to\project tests
.\scripts\document-lab.ps1 validate-python --workspace C:\path\to\project tests
```

`pytest` is the default test runner; use `--runner unittest` when required.

## Python manifests

Multi-step operations use versioned JSON manifests. Each command must start
with `python` or `python3`; arbitrary shell commands are rejected.

```json
{
  "version": 1,
  "runtime": "python",
  "workspace": "..",
  "output": "../.document-lab/validation",
  "executor": "auto",
  "steps": [
    {"name": "compile", "command": ["python", "-m", "compileall", "-q", "src"]},
    {"name": "tests", "command": ["python", "-m", "pytest", "tests"]}
  ]
}
```

Run it with:

```powershell
.\scripts\document-lab.ps1 --json run .\manifests\example-python.json
```

## Output contract

Every operation returns an object with:

- `schema_version`
- `operation`, `input`, `status`, and `executor`
- `artifacts`: absolute paths to generated files
- `findings`: normalized QA findings with severity and optional slide number
- `data`: operation-specific structured evidence

The default profile lives at `profiles/presentation.json`. Specialized skills
should supply their own profile and interpret the resulting findings; they do
not need to know which executor produced the artifacts.

Image-only slides are reported separately from truly empty slides. The default
profile treats them as low severity because they remain visually valid, while
flagging their accessibility and editability limitation.

## Tests

```powershell
python -m unittest discover -s tests -v
```

Container smoke test:

```powershell
docker compose build worker
docker compose run --rm worker --json doctor
```

## Shell completion

PowerShell:

```powershell
. .\completions\document-lab.ps1
```

Bash:

```bash
source ./completions/document-lab.bash
```
