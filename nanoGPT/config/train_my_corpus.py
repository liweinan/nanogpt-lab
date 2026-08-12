# Tiny custom-corpus config for nanogpt-lab phase 4 (CPU-friendly)
out_dir = "/workspace/out/my-corpus"
eval_interval = 50
eval_iters = 20
log_interval = 1
always_save_checkpoint = False

wandb_log = False
wandb_project = "my-corpus"
wandb_run_name = "mini-gpt"

dataset = "my_corpus"
gradient_accumulation_steps = 1
batch_size = 12
block_size = 64

n_layer = 2
n_head = 2
n_embd = 64
dropout = 0.0

learning_rate = 1e-3
max_iters = 200
lr_decay_iters = 200
min_lr = 1e-4
beta2 = 0.99
warmup_iters = 20

device = "cpu"
dtype = "float32"
compile = False
