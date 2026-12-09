"""
Dùng: python run_logger.py   (thay cho python python_server.py)

Mỗi đoạn code khác nhau có đúng một thư mục logs/<thời-gian-lần-chạy-đầu>-<mã-băm-code>/ gồm:
    main.py      code đã chạy (ghi một lần)
    input.txt    mọi input, mỗi lần chạy một khối "=== #N ==="
    output.txt   stdout của các lần chạy thành công (exit_code 0)
    err.txt      stderr của các lần lỗi hoặc timeout
    meta.json    danh sách, mỗi lần chạy một mục: run, start, duration_s, ...
Số N ở input.txt / output.txt / err.txt / meta.json là cùng một lần chạy.
"""
import asyncio
import functools
import hashlib
import json
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(sys.argv[0]).resolve().parent
LOG_ROOT = BASE_DIR / "logs"
_lock = threading.Lock()  # save_run chạy trong nhiều thread, meta.json là đọc-sửa-ghi


def save_run(code, input_data, timeout, result, start, duration_s):
    h = hashlib.sha1(code.encode("utf-8")).hexdigest()[:16]
    with _lock:
        run_dir = next(iter(LOG_ROOT.glob(f"*-{h}")), None) or LOG_ROOT / f"{start:%Y%m%d-%H%M%S}-{h}"
        run_dir.mkdir(parents=True, exist_ok=True)
        (run_dir / "main.py").write_text(code, encoding="utf-8")
        meta_path = run_dir / "meta.json"
        metas = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else []
        n = len(metas) + 1

        def append(name, text):
            with open(run_dir / name, "a", encoding="utf-8") as f:
                f.write(f"=== #{n} ===\n{text}" + ("" if text.endswith("\n") else "\n"))

        append("input.txt", input_data)
        failed = result.timed_out or result.error or result.exit_code != 0
        if failed:
            append("err.txt", result.stderr or result.error or "")
        else:
            append("output.txt", result.stdout)
        metas.append({
            "run": n,
            "start": start.isoformat(timespec="milliseconds"),
            "duration_s": round(duration_s, 3),
            "timeout_s": timeout,
            "timed_out": result.timed_out,
            "exit_code": result.exit_code,
            "error": result.error,
        })
        meta_path.write_text(json.dumps(metas, ensure_ascii=False, indent=2), encoding="utf-8")
    return run_dir, n


def log_run(func):
    @functools.wraps(func)
    async def wrapper(code, input_data="", timeout=5):
        start = datetime.now()
        t0 = time.perf_counter()
        result = await func(code, input_data, timeout)
        try:
            run_dir, n = await asyncio.to_thread(
                save_run, code, input_data, timeout, result, start, time.perf_counter() - t0
            )
            print(f"[run_logger] Log: {run_dir} #{n}")
        except Exception as e:
            print(f"[run_logger] Không ghi được log: {e}")
        return result
    return wrapper


if __name__ == "__main__":
    import uvicorn
    import python_server

    python_server.run_python = log_run(python_server.run_python)
    print("Starting Python Code Execution Server (có ghi log)...")
    print("Server will run at: http://127.0.0.1:8001")
    print(f"Log: {LOG_ROOT}")
    uvicorn.run(python_server.app, host="127.0.0.1", port=8001, reload=False)
