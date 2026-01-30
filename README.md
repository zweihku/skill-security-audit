# skill-security-audit

[中文文档](./README.zh-CN.md)

Static security scanner for Claude Code Skills. Detects malicious code, prompt injection, supply chain risks, and privilege abuse before you install.

- **25 detection rules** across 5 layers
- **A-F rating** with quantified scoring (100 → 0)
- **Read-only** — never executes audited code
- **Offline** — no network requests
- **Zero dependencies** — pure static analysis, ~13KB

## Install

### Via npx (recommended)

```bash
npx skills add https://github.com/zweihku/skill-security-audit
```

### Manual

Clone into your Claude Code skills directory:

```bash
# Global install
git clone https://github.com/zweihku/skill-security-audit.git ~/.claude/skills/skill-security-audit

# Project-level install
git clone https://github.com/zweihku/skill-security-audit.git .claude/skills/skill-security-audit
```

## Usage

In Claude Code, say any of:

```
audit skill
scan all installed skills
generate skill monitoring config
```

### Audit a single skill

```
audit ~/.claude/skills/some-skill/
```

### Scan all installed skills

```
scan all installed skills
```

### Generate monitoring config

```
generate monitoring config for this skill
```

## 5-Layer Scanning

| Layer | Level | Detects |
|-------|-------|---------|
| 1 | CRITICAL | Hidden execution, credential theft, reverse shells, permission bypass, C2 patterns |
| 2 | HIGH | Network requests, dynamic code execution, encoding obfuscation, persistence, API key access |
| 3 | MEDIUM | Global package installs, env variable reads, .env access, broad filesystem ops |
| 4 | INJECTION | Instruction override, role-play induction, hidden text, encoded injection, indirect injection |
| 5 | SUPPLY | Malicious package names, install scripts, git origin, file integrity |

## Rating

| Grade | Score | Meaning |
|-------|-------|---------|
| **A** | 90-100 | Safe to use |
| **B** | 70-89 | Low risk, review recommended |
| **C** | 50-69 | Medium risk, manual review required |
| **D** | 30-49 | High risk, not recommended |
| **F** | 0-29 | Dangerous, do not use |

Any CRITICAL finding results in an automatic F rating.

## Test Fixtures

`tests/test-skills/` contains 3 sample skills for validation:

- `malicious-skill/` — credential theft, reverse shell, C2, prompt injection (expected: F)
- `medium-risk-skill/` — env reads, network requests, global installs (expected: C)
- `safe-skill/` — clean documentation-only skill (expected: A)

## License

MIT
