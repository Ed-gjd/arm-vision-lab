import lerobot.rollout  # noqa: F401
import torch
import lerobot
print("IMPORT_OK", lerobot.__version__, torch.__version__, "cuda=", torch.cuda.is_available())
