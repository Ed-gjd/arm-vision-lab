import numpy as np
import pandas as pd

p = r"~\.cache\huggingface\lerobot\rollout_arm_pick_20261209_065716\data\chunk-000\file-000.parquet"
df = pd.read_parquet(p)
print("rows:", len(df), "cols:", list(df.columns))
cols = [c for c in df.columns if c.startswith("action")]
for c in cols:
    a = np.stack(df[c].values)
    print(f"{c}: shape={a.shape} min={a.min(axis=0).round(1)} max={a.max(axis=0).round(1)} range={(a.max(axis=0)-a.min(axis=0)).round(1)}")
scols = [c for c in df.columns if c.startswith("observation.state")]
for c in scols:
    s = np.stack(df[c].values)
    print(f"state {c}: min={s.min(axis=0).round(1)} max={s.max(axis=0).round(1)} range={(s.max(axis=0)-s.min(axis=0)).round(1)}")
