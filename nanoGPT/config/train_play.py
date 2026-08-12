# Phase-2 play config: copy of CPU shakespeare_char with deliberate tweaks.
# Diff vs first_run defaults: smaller net, longer run — compare val loss yourself.
out_dir = "/workspace/out/play"
eval_interval = 50
eval_iters = 20
log_interval = 10
always_save_checkpoint = False

wandb_log = False
dataset = "shakespeare_char"
gradient_accumulation_steps = 1
batch_size = 12
block_size = 64

n_layer = 2
n_head = 2
n_embd = 64
dropout = 0.0

learning_rate = 1e-3
max_iters = 400
lr_decay_iters = 400
min_lr = 1e-4
beta2 = 0.99
warmup_iters = 20

device = "cpu"
dtype = "float32"
compile = False
