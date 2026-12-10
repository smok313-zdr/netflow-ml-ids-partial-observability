from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
V3 = ROOT / "results" / "universal_v3"

split_file = V3 / "optimizer_K96" / "final_splits" / "data_splits_universal_v3_distribution_priority_seed42.npz"
row_component_file = V3 / "component_feature_profiles_v1" / "row_component_compact.npy"
features_file = V3 / "experiment_A_distribution_priority" / "K98_scenario_feature_definitions.json"

with np.load(split_file, allow_pickle=False) as z:
    train, val, test = (z[k] for k in ("train_idx", "val_idx", "test_idx"))

row_component = np.load(row_component_file, mmap_mode="r")
features = json.loads(features_file.read_text(encoding="utf-8"))

assert (len(train), len(val), len(test)) == (1_673_123, 358_067, 359_085)
assert len(row_component) == 2_390_275
assert len(np.unique(np.concatenate((train, val, test)))) == 2_390_275
assert [len(features[f"S{i}"]) for i in range(9)] == [37, 35, 30, 28, 26, 33, 33, 34, 31]

component_sets = [set(np.unique(row_component[idx]).tolist()) for idx in (train, val, test)]
assert not (component_sets[0] & component_sets[1] or component_sets[0] & component_sets[2] or component_sets[1] & component_sets[2])

print("Core V3 artifacts validated.")
print("Split sizes:", len(train), len(val), len(test))
print("Connected components:", [len(s) for s in component_sets])
