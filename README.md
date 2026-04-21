# corn

杂项定时任务集合。基于 [APScheduler](https://apscheduler.readthedocs.io/) 编排任务，任务配置通过 YAML 声明。

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'

# 列出可用任务
corn list

# 单次执行某个任务
corn run hello

# 按 config/jobs.yaml 启动调度器（前台阻塞）
corn -v schedule --config config/jobs.yaml
```

## 目录结构

- `src/corn/jobs/` —— 每个文件是一个任务，实现 `run()` 函数。
- `src/corn/scheduler.py` —— 从 YAML 加载任务并注册到 APScheduler。
- `src/corn/cli.py` —— 命令行入口（`corn list|run|schedule`）。
- `config/jobs.yaml` —— 任务调度配置。
- `tests/` —— 单元测试，使用 `pytest` 运行。

## 新增一个任务

1. 在 `src/corn/jobs/` 新建 `my_job.py`，实现 `run()`。
2. 在 `src/corn/jobs/__init__.py` 的 `JOBS` 中注册它。
3. 在 `config/jobs.yaml` 添加调度条目，`trigger` 可选 `interval` 或 `cron`。
4. 在 `tests/` 为其补充测试。

## 开发命令

```bash
ruff check .
pytest
corn -v schedule --config config/jobs.yaml
```
