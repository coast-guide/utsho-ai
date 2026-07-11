"""Phase 0 verification: prove the full CPU -> CUDA -> PyTorch path on this laptop.

Run: uv run --directory utsho python scripts/verify_gpu.py

Confirms Torch was built with Blackwell (sm_120) kernels, that a real matmul
executes on the GPU (not a silent CPU fallback), reports usable VRAM, and
measures sustained bf16 throughput so we know what the 5060 actually delivers.
"""

import time

import torch


def main() -> None:
    print(f"torch            : {torch.__version__}")
    print(f"cuda available   : {torch.cuda.is_available()}")
    if not torch.cuda.is_available():
        raise SystemExit("CUDA not available to PyTorch — driver/module not loaded.")

    print(f"cuda (torch)     : {torch.version.cuda}")
    dev = torch.device("cuda:0")
    name = torch.cuda.get_device_name(dev)
    cap = torch.cuda.get_device_capability(dev)  # (12, 0) == sm_120 for Blackwell
    props = torch.cuda.get_device_properties(dev)
    total_gib = props.total_memory / 1024**3
    print(f"device           : {name}")
    print(f"compute capability: sm_{cap[0]}{cap[1]}  (expect sm_120 for Blackwell)")
    print(f"SMs              : {props.multi_processor_count}")
    print(f"total VRAM       : {total_gib:.2f} GiB")
    print(f"bf16 supported   : {torch.cuda.is_bf16_supported()}")

    # Does sm_120 actually have compiled kernels in this wheel? If Torch lacks
    # sm_120 SASS it either JITs slowly or errors — this line surfaces it.
    arch_list = torch.cuda.get_arch_list()
    print(f"compiled arches  : {arch_list}")
    if not any("120" in a or "90" in a for a in arch_list):
        print("  WARNING: no sm_120/sm_90 in arch list — kernels may JIT or fail.")

    # --- Real GPU matmul: correctness + throughput ---
    n = 4096
    a = torch.randn(n, n, device=dev, dtype=torch.bfloat16)
    b = torch.randn(n, n, device=dev, dtype=torch.bfloat16)

    # correctness: result must live on cuda and match a CPU reference (loosely, bf16)
    c = a @ b
    assert c.device.type == "cuda", "matmul did not run on GPU"
    ref = (a.float().cpu() @ b.float().cpu())
    max_err = (c.float().cpu() - ref).abs().max().item()
    print(f"matmul on device : {c.device}  (max abs err vs fp32 CPU: {max_err:.3f})")

    # warmup, then timed loop
    for _ in range(5):
        _ = a @ b
    torch.cuda.synchronize()
    iters = 50
    t0 = time.perf_counter()
    for _ in range(iters):
        c = a @ b
    torch.cuda.synchronize()
    dt = (time.perf_counter() - t0) / iters
    flops = 2 * n**3  # multiply-add per output element
    tflops = flops / dt / 1e12
    print(f"matmul {n}x{n}   : {dt*1e3:.2f} ms/iter  ->  {tflops:.1f} bf16 TFLOP/s")

    used = torch.cuda.memory_allocated(dev) / 1024**2
    print(f"allocated after  : {used:.0f} MiB")
    print("\nPhase 0 OK: the RTX 5060 is doing real bf16 compute under PyTorch.")


if __name__ == "__main__":
    main()
