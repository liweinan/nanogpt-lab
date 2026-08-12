# 阶段 5：可选后置

## 云 GPU（同一套 Python）

1. 机器：RunPod / Lambda / vast.ai，NVIDIA + Docker
2. 基础镜像改为带 CUDA 的 PyTorch 镜像，或继续用本 Dockerfile 但去掉 `pytorch-cpu` index、改 `device=cuda`
3. `docker compose` 增加 GPU：

```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: 1
          capabilities: [gpu]
```

4. 训练命令加 `--device=cuda --compile=False`（或按环境打开 compile）

## llm.c（以后）

有 nanoGPT 地图后再看 https://github.com/karpathy/llm.c  
本目录主线不依赖它。
