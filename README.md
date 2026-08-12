# nanogpt-lab

Docker + [uv](https://github.com/astral-sh/uv) 学习环境，基于 [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT) 做 GPT 训练入门（CPU 容器，适合 Apple Silicon）。

上游代码以目录形式 vendored 在本仓库中，保留各自 LICENSE；本仓库脚手架与笔记见 `notes/`。

## 快速开始

```bash
git clone git@github.com:liweinan/nanogpt-lab.git
cd nanogpt-lab
docker compose build
./scripts/first_run.sh
```

## 代理

宿主机（git clone / 本机 uv）：

```bash
export http_proxy=http://localhost:7890
export https_proxy=http://localhost:7890
```

容器内默认使用 `http://host.docker.internal:7890`（见 `docker-compose.yml`）。若本机未开代理，可清空：

```bash
export CONTAINER_HTTP_PROXY= CONTAINER_HTTPS_PROXY=
```

## 构建与进入

```bash
docker compose build
docker compose run --rm lab bash
```

镜像内已 `uv sync`，`PATH` 含 `.venv`。宿主机一条命令：

```bash
docker compose run --rm lab python train.py ...
```

需要 HuggingFace / wandb 时，在镜像构建里对项目执行 `uv sync --extra full`（见 `pyproject.toml`）。

## 常用脚本

| 脚本 | 作用 |
|------|------|
| `./scripts/first_run.sh` | Shakespeare 字符级短训 + 采样 |
| `./scripts/run_my_corpus.sh` | 自备语料小项目 |
| `docker compose run --rm lab python /workspace/scripts/inspect_shapes.py` | 打印 shape / 参数量 |

## 目录

| 路径 | 用途 |
|------|------|
| `nanoGPT/` | [nanoGPT](https://github.com/karpathy/nanoGPT) 代码（含本仓库额外 config） |
| `refs/micrograd` / `refs/makemore` | 学习阶梯参考仓库 |
| `data/` | 自备语料 |
| `out/` | checkpoint / 采样输出（不入库） |
| `notes/` | 学习笔记与阶段指引 |
| `scripts/` | 可复现脚本 |

## 致谢

- [Andrej Karpathy — nanoGPT](https://github.com/karpathy/nanoGPT)
- [micrograd](https://github.com/karpathy/micrograd) / [makemore](https://github.com/karpathy/makemore)
