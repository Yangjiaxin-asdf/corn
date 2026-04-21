# AGENTS.md

## Cursor Cloud specific instructions

这个仓库用于存放杂项定时任务，基于 Python + APScheduler。常用命令都已记录在 `README.md`，下面只补充 Cloud Agent 环境下容易踩的坑。

- 运行任何 Python 命令前请先激活 venv：`source .venv/bin/activate`。更新脚本会在 `.venv` 不存在时自动创建它并以可编辑模式安装 `.[dev]`。
- `corn schedule` 是前台阻塞进程；在 Cloud Agent 里做冒烟测试请加 `timeout`（例如 `timeout 7 corn -v schedule --config config/jobs.yaml`），否则会一直占用终端。
- 新增任务后务必同时更新 `src/corn/jobs/__init__.py` 的 `JOBS` 字典，否则 `corn list/run/schedule` 无法识别。
- 默认 Ubuntu 镜像里 `python3-venv` 可能未安装；如果 `python3 -m venv` 失败，运行 `sudo apt-get update && sudo apt-get install -y python3-venv` 即可，之后再执行更新脚本。
