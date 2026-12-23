# Full-Stack Software & Systems Engineering Course

[![Full-Stack Engineering Labs CI](https://github.comsoftware-engineering-fullstack-course/actions/workflows/ci.yml/badge.svg)](https://github.comsoftware-engineering-fullstack-course/actions/workflows/ci.yml)

Синтезированный практический курс на основе 8 фундаментальных инженерных книг — от аппаратной логики процессора до распределённых API, ML-продакшена и корпоративной архитектуры (без дублирования тем).

## Программа курса (8 модулей)
1. **[Модуль 1. Аппаратура, ОС и компиляция](modules/01_hardware_and_vm.md)** (*Нисан, Шокен — Nand2Tetris*)
2. **[Модуль 2. Алгоритмы, структуры данных и NP-сложность](modules/02_algorithms_and_complexity.md)** (*Ахо, Хопкрофт, Ульман*)
3. **[Модуль 3. Параллельные процессы и Сети Петри](modules/03_concurrency_and_petri_nets.md)** (*Мараховский, Розенблюм, Яковлев*)
4. **[Модуль 4. Конструирование ПО и защитное программирование](modules/04_software_construction.md)** (*Стив Макконнелл — Совершенный код*)
5. **[Модуль 5. Программная инженерия в масштабе](modules/05_engineering_at_scale.md)** (*Винтерс и др. — Делай как в Google*)
6. **[Модуль 6. Архитектура API, шлюзы и Service Mesh](modules/06_api_architecture.md)** (*Гоф, Брайант, Оберн*)
7. **[Модуль 7. Enterprise Architecture и управление ИТ](modules/07_enterprise_architecture.md)** (*Вадим Алджанов*)
8. **[Модуль 8. Архитектура Transformer и ML-сервисы](modules/08_transformers_and_mlops.md)** (*Йылдырым, Асгари-Ченаглу*)

---

## Единое инженерное портфолио на GitHub

### 1. [ai-for-network-engineers](https://github.com) — AI-автоматизация и безопасный NetOps
- **Стек:** Python, Ollama (Local LLM), Pydantic, Jinja2, TextFSM / NTC-Templates, MCP SDK v2, Containerlab, Batfish, Docker, GitHub Actions.
- **Реализовано:** локальный контур анализа сетевых конфигураций и логов (Cisco IOS / Junos), парсинг CLI-выводов, проверка пересечений подсетей (`ipaddress`), `allow-list` read-only команд, автоматическое вырезание секретов и псевдонимизация IP (`ConfigRedactor`), собственный MCP-сервер для живых маршрутизаторов, статический анализ (`Batfish`) и блокирующий CI/CD-пайплайн.

### 2. [system_design](https://github.com) — Проектирование высоконагруженных распределённых систем
- **Стек:** System Design, OpenAPI 3.0, DBML, Mermaid, Cassandra, PostgreSQL, Redis, Kafka, S3/CDN.
- **Реализовано:**
  - **Мессенджер (WhatsApp, 200M DAU):** 6 итераций архитектуры от расчёта RPS/Storage до Polyglot Persistence (`Cassandra` + `Sharded PostgreSQL` + `Redis`), кворумной и полусинхронной репликации, `Transactional Outbox`, кросс-девайсной синхронизации (`AckRead`) и отказоустойчивости (`Circuit Breaker`, `Graceful Degradation`).
  - **Социальная сеть (ВКонтакте, 50M DAU):** спецификация REST API (OpenAPI 3.0), ER-модель БД (DBML) с шардированием (`4096 VBuckets` + `Debezium CDC`) и расчёт дисков на 5 лет.

### 3. [software-engineering-fullstack-course](https://github.com) — Фундаментальная программная и системная инженерия
- **Стек:** Python, FastAPI, Docker, Locust, GitHub Actions, Алгоритмы, Сети Петри, TOGAF / TCO.
- **Реализовано:** 8 практических модулей от 16-битного АЛУ на вентилях `NAND` и ассемблера Hack до оптимизированного `Union-Find`, верификации параллельных процессов на Сетях Петри (поиск deadlocks), защитного программирования (баррикады и табличные методы), `Fake`-тестов в стиле `DAMP`, `Feature Flags`, `Token Bucket Rate Limiter`, `Contract Testing`, расчёта 3-летнего `TCO`, `Self-Attention` и контейнеризованного `FastAPI`-сервиса с тестом `Locust`.
