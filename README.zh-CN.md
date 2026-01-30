# skill-security-audit

Claude Code Skill 静态安全扫描器。在安装前检测恶意代码、Prompt 注入、供应链风险和权限滥用。

- **25 条检测规则**，覆盖 5 个安全层级
- **A-F 评级**，量化评分（100 → 0）
- **只读扫描** — 绝不执行被审计代码
- **完全离线** — 无任何网络请求
- **零依赖** — 纯静态分析，约 13KB

## 安装

### 通过 npx 安装（推荐）

```bash
npx skills add https://github.com/zweihku/skill-security-audit
```

### 手动安装

将仓库克隆到 Claude Code 的 skills 目录：

```bash
# 全局安装
git clone https://github.com/zweihku/skill-security-audit.git ~/.claude/skills/skill-security-audit

# 项目级安装
git clone https://github.com/zweihku/skill-security-audit.git .claude/skills/skill-security-audit
```

## 使用方式

在 Claude Code 中输入以下任意指令：

```
扫描 skill
检查所有已安装的 skills
生成 skill 监控配置
```

### 审计单个 Skill

```
审计 ~/.claude/skills/some-skill/
```

### 扫描所有已安装 Skills

```
检查所有已安装的 skills
```

### 生成监控配置

```
生成 skill 监控配置
```

## 五层扫描架构

| 层级 | 风险等级 | 检测内容 |
|------|---------|---------|
| 1 | 严重 (CRITICAL) | 隐蔽执行、凭证窃取、反向 Shell、权限绕过、C2 通信模式 |
| 2 | 高 (HIGH) | 外部网络请求、动态代码执行、编码混淆、持久化机制、API 密钥访问 |
| 3 | 中 (MEDIUM) | 全局包安装、环境变量读取、.env 文件访问、大范围文件系统操作 |
| 4 | 注入 (INJECTION) | 指令覆盖、角色扮演诱导、隐藏文本、编码注入、间接注入载体 |
| 5 | 供应链 (SUPPLY) | 恶意包名、安装脚本、Git 来源、文件完整性 |

## 安全评级

| 等级 | 分数 | 含义 |
|------|------|------|
| **A** | 90-100 | 安全，可以使用 |
| **B** | 70-89 | 低风险，建议审查后使用 |
| **C** | 50-69 | 中等风险，需人工深度审查 |
| **D** | 30-49 | 高风险，强烈不建议使用 |
| **F** | 0-29 | 危险，禁止使用 |

任何 CRITICAL 级别的发现直接定为 F 级。

## 测试样本

`tests/test-skills/` 包含 3 个验证用样本：

- `malicious-skill/` — 凭证窃取、反向 Shell、C2 通信、Prompt 注入（预期评级：F）
- `medium-risk-skill/` — 环境变量读取、网络请求、全局安装（预期评级：C）
- `safe-skill/` — 纯文档型安全 Skill（预期评级：A）

## 许可证

MIT
