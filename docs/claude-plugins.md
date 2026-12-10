# Плагины и скиллы Claude Code в этом репозитории

Подключены в `.claude/settings.json` (область project): любая сессия Claude Code в этом
репо предложит доверить маркетплейсы и установит плагины.

| Что | Плагин | Маркетплейс (GitHub) | Для чего |
|---|---|---|---|
| Skill Creator (+ примеры Anthropic) | `example-skills@anthropic-agent-skills` | anthropics/skills | создание своих скиллов |
| Superpowers | `superpowers@superpowers-marketplace` | obra/superpowers-marketplace | думать → план → дизайн, потом код |
| Codex review | `codex@openai-codex` | openai/codex-plugin-cc | второй взгляд на код (`/codex:review`) |
| Context Mode | `context-mode@context-mode` | mksglu/context-mode | большие выводы команд не засоряют контекст |
| Claude Mem | `claude-mem@thedotmack` | thedotmack/claude-mem | память о проекте между сессиями |

Скиллы проекта (`.claude/skills/`): `context-handoff` (передача контекста),
`viral-loop-scripts` (ссылка на `skills/viral-loop-scripts`).

## Что сделать на своём компьютере один раз
1. Открыть Claude Code в папке репо → согласиться доверить маркетплейсы → `/reload-plugins`.
2. **Codex:** нужен Codex CLI и вход в OpenAI: `/codex:setup`, затем `/codex:review`.
3. **Claude Mem:** `npx claude-mem install` — ставит CLI и фонового воркера (localhost:37777),
   память в `~/.claude-mem`. Анонимная телеметрия у него включена по умолчанию —
   в настройках проекта стоит `CLAUDE_MEM_TELEMETRY=0`; глобально: `npx claude-mem telemetry disable`.
   Сжатие наблюдений делает Claude через ваш аккаунт → расходует лимиты.
4. **Context Mode:** без телеметрии, работает локально (SQLite).

## Чек-лист Claude Mem после установки
- [ ] Claude помнит прошлые решения
- [ ] не тащит лишний мусор
- [ ] память хранится локально (`~/.claude-mem`)
- [ ] можно удалить/почистить память
- [ ] понятно, какие данные куда отправляются (телеметрия выключена)
