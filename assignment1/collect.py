import subprocess
import re
import sys

def compile_code():
    print("--- Compiling Source Files ---")
    cpp_cmd = ["g++", "-O2", "-fopenmp", "matrixproduct.cpp", "-o", "matrixproduct"]
    java_cmd = ["javac", "matrixproduct.java"]
    
    try:
        subprocess.run(cpp_cmd, check=True)
        print("[✓] C++ compiled successfully.")
        subprocess.run(java_cmd, check=True)
        print("[✓] Java compiled successfully.\n")
    except subprocess.CalledProcessError as e:
        print(f"[X] Compilation failed! Details: {e}")
        sys.exit(1)

def run_and_parse(cmd, use_perf=False):
    perf_events = "L1-dcache-load-misses,LLC-load-misses,mem_load_retired.l1_miss,mem_load_retired.l2_miss"
    
    actual_cmd = cmd
    if use_perf:
        actual_cmd = ["perf", "stat", "-x;", "-e", perf_events, "--"] + cmd

    try:
        result = subprocess.run(actual_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # 1. Parse Time
        time_match = re.search(r"Time:\s*([0-9.,]+)\s*seconds", result.stdout, re.IGNORECASE)
        
        if time_match:
            exec_time = float(time_match.group(1).replace(',', '.'))
        else:
            print(f"\n[!] ERROR: Could not find Time in stdout for command: {' '.join(actual_cmd)}")
            print(f"--- RAW STDERR ---\n{result.stderr.strip()}\n------------------")
            return None, None, None
            
        # 2. Parse Perf Stats
        l1_misses, l2_misses = None, None
        
        if use_perf:
            for line in result.stderr.splitlines():
                parts = line.split(';')
                if len(parts) >= 3:
                    val = parts[0]
                    event = parts[2]
                    
                    if "<not supported>" in val or "<not counted>" in val:
                        continue
                        
                    clean_val = re.sub(r'[^\d]', '', val)
                    
                    # Soma os misses dos P-cores e E-cores da tua arquitetura híbrida
                    if "L1-dcache-load-misses" in event or "mem_load_retired.l1_miss" in event:
                        if clean_val:
                            l1_misses = (l1_misses if l1_misses is not None else 0) + int(clean_val)
                    elif "LLC-load-misses" in event or "mem_load_retired.l2_miss" in event:
                        if clean_val:
                            l2_misses = (l2_misses if l2_misses is not None else 0) + int(clean_val)

        return exec_time, l1_misses, l2_misses

    except Exception as e:
        print(f"Execution error running {' '.join(actual_cmd)}: {e}")
        return None, None, None

def print_results(label, time_val, l1, l2, n_size=None):
    if time_val is None:
        return 
        
    time_str = f"{time_val:.3f}s"
    l1_str = f"{l1:,}" if l1 is not None else "Not Counted"
    l2_str = f"{l2:,}" if l2 is not None else "Not Counted"
    
    gflops_str = ""
    if time_val and n_size:
        gflops = (2 * (n_size**3)) / (time_val * 1e9)
        gflops_str = f" | GFlops={gflops:.2f}"
        
    print(f"  {label}: Time={time_str}{gflops_str} | L1 Misses={l1_str} | L2 Misses={l2_str}")

def main():
    compile_code()

    print("--- Part 1: Performance evaluation of a single core ---")
    
    for size in range(1024, 3073, 512):
        print(f"\nMatrix Size: {size}x{size}")
        
        t_cpp_std, l1_cpp_std, l2_cpp_std = run_and_parse(["./matrixproduct", "1", str(size)], use_perf=True)
        print_results("C++ Standard", t_cpp_std, l1_cpp_std, l2_cpp_std, size)
        
        t_cpp_line, l1_cpp_line, l2_cpp_line = run_and_parse(["./matrixproduct", "2", str(size)], use_perf=True)
        print_results("C++ Line", t_cpp_line, l1_cpp_line, l2_cpp_line, size)
        
        t_java_std, l1_java_std, l2_java_std = run_and_parse(["java", "-cp", ".", "MatrixMult", "1", str(size)], use_perf=True)
        print_results("Java Standard", t_java_std, l1_java_std, l2_java_std, size)
        
        t_java_line, l1_java_line, l2_java_line = run_and_parse(["java", "-cp", ".", "MatrixMult", "2", str(size)], use_perf=True)
        print_results("Java Line", t_java_line, l1_java_line, l2_java_line, size)

    print("\n[C++] Block Multiplication (Sizes 4096-10240, step 2048)")
    for size in range(4096, 10241, 2048):
        print(f"\nMatrix Size: {size}x{size}")
        for blk in [128, 256, 512]:
            t_blk, l1_blk, l2_blk = run_and_parse(["./matrixproduct", "3", str(size), str(blk)], use_perf=True)
            print_results(f"Block Size {blk}", t_blk, l1_blk, l2_blk, size)

    print("\n--- Part 2: Performance evaluation of a multi-core ---")
    print("\n[C++] Parallel Directives on 8192x8192")
    directives = {1: "parallel for", 2: "for simd", 3: "collapse(2)"}
    
    for t in [4, 8, 12, 16, 20, 24]:
        print(f"\nThreads: {t}")
        for dir_mode, dir_name in directives.items():
            t_val, l1_val, l2_val = run_and_parse(["./matrixproduct", "4", "8192", str(t), str(dir_mode)], use_perf=True)
            print_results(f"{dir_name}", t_val, l1_val, l2_val, 8192)

if __name__ == "__main__":
    main()