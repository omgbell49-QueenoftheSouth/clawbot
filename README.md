# Bell V2 – Autonomous Self-Improving Clawdbot

Initial local-first scaffold for a modular autonomous operator system:
- Perception
- Reasoning
- Execution
- Memory
- Reflection
- Skills

## Quick start

```bash
python -m bell.main_agent --goal "Open example.com and summarize" --max-steps 3
```

This first scaffold includes a typed action contract, world-state model,
SQLite memory schema, policy gate, and a basic autonomous loop suitable for
incremental extension.
