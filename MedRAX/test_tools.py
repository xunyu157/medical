import os
from medrax.tools import XRayVQATool, ChestXRaySegmentationTool

img = "demo/chest/effusion1.png"

print("=== 1) CheXagent (Visual QA) ===")
vqa = XRayVQATool(cache_dir="model-weights", device="cuda")
out, meta = vqa._run([img], "Describe the findings in this chest X-ray in detail.")
print("回答:", str(out.get("response", out))[:600])
print("状态:", meta.get("analysis_status"))

print("\n=== 2) 分割工具 (PSPNet) ===")
seg = ChestXRaySegmentationTool(device="cuda")
out2, meta2 = seg._run(img, organs=["Right Lung", "Heart"])
print("分割图路径:", out2.get("segmentation_image_path"))
print("成功分割的器官:", list(out2.get("metrics", {}).keys()))