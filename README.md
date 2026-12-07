# ScopeGuard

## Русский

Локальный журнал согласованных задач и дополнительных работ для фрилансеров. Создание проекта, расчёт стоимости, согласование изменений и экспорт отчёта. Без облака и юридических гарантий.

Python 3.11+. Запуск:

```bash
python -m scopeguard --db work.db project "Landing page" 500
python -m scopeguard --db work.db change 1 "Add checkout" 3 50
python -m scopeguard --db work.db decide 1 approved
python -m scopeguard --db work.db report 1
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Local scope and change-request ledger for freelancers. Track projects, calculate change costs, record approvals and export a report. No cloud or legal guarantees.

Python 3.11+. Usage:

```bash
python -m scopeguard --db work.db project "Landing page" 500
python -m scopeguard --db work.db change 1 "Add checkout" 3 50
python -m scopeguard --db work.db decide 1 approved
python -m scopeguard --db work.db report 1
```

Tests: `python -m unittest discover -s tests -v`.
