import matplotlib.pyplot as plt

def main():
    print("Generating performance graphs...")

    # ==========================================
    # DATA: Part 1 - Standard vs Line
    # ==========================================
    sizes_part1 = [1024, 1536, 2048, 2560, 3072]
    
    # GFlops
    gflops_cpp_std = [0.90, 0.92, 0.55, 0.59, 0.33]
    gflops_cpp_line = [5.77, 5.78, 5.09, 4.44, 4.43]
    gflops_java_std = [1.15, 0.95, 0.54, 0.58, 0.33]
    gflops_java_line = [6.15, 6.01, 4.44, 4.52, 4.18]
    
    # L1 Misses (in billions for readability)
    l1_cpp_std = [2.03, 6.95, 17.40, 44.13, 80.11]
    l1_cpp_line = [0.26, 0.87, 0.83, 2.05, 3.37]
    l1_java_std = [2.11, 7.09, 17.76, 42.95, 78.83]
    l1_java_line = [0.01, 0.02, 1.22, 0.20, 1.31]

    # Plot 1: GFlops vs Matrix Size (Part 1)
    plt.figure(figsize=(10, 6))
    plt.plot(sizes_part1, gflops_cpp_std, marker='o', label='C++ Standard')
    plt.plot(sizes_part1, gflops_cpp_line, marker='s', label='C++ Line')
    plt.plot(sizes_part1, gflops_java_std, marker='^', label='Java Standard')
    plt.plot(sizes_part1, gflops_java_line, marker='d', label='Java Line')
    plt.title('Performance comparison (GFlops): Standard vs Line Computation')
    plt.xlabel('Matrix Size (N x N)')
    plt.ylabel('Performance (GFlop/s)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig('1_GFlops_Standard_vs_Line.png', bbox_inches='tight')
    plt.close()

    # Plot 2: L1 Misses vs Matrix Size (Part 1)
    plt.figure(figsize=(10, 6))
    plt.plot(sizes_part1, l1_cpp_std, marker='o', label='C++ Standard')
    plt.plot(sizes_part1, l1_cpp_line, marker='s', label='C++ Line')
    plt.plot(sizes_part1, l1_java_std, marker='^', label='Java Standard')
    plt.plot(sizes_part1, l1_java_line, marker='d', label='Java Line')
    plt.title('L1 Cache Misses: Standard vs Line Computation')
    plt.xlabel('Matrix Size (N x N)')
    plt.ylabel('L1 Cache Misses (Billions)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig('2_L1_Misses_Standard_vs_Line.png', bbox_inches='tight')
    plt.close()

    # ==========================================
    # DATA: Part 1 - Block Multiplication
    # ==========================================
    sizes_block = [4096, 6144, 8192, 10240]
    gflops_b128 = [5.53, 6.24, 5.52, 6.34]
    gflops_b256 = [6.14, 6.26, 6.16, 6.28]
    gflops_b512 = [6.57, 6.69, 4.56, 6.67]

    # Plot 3: GFlops vs Matrix Size for Blocks
    plt.figure(figsize=(10, 6))
    plt.plot(sizes_block, gflops_b128, marker='o', label='Block 128')
    plt.plot(sizes_block, gflops_b256, marker='s', label='Block 256')
    plt.plot(sizes_block, gflops_b512, marker='^', label='Block 512')
    plt.title('Performance of C++ Block Multiplication')
    plt.xlabel('Matrix Size (N x N)')
    plt.ylabel('Performance (GFlop/s)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig('3_GFlops_Block_Multiplication.png', bbox_inches='tight')
    plt.close()

    # ==========================================
    # DATA: Part 2 - Multi-core (8192x8192)
    # ==========================================
    threads = [4, 8, 12, 16, 20, 24]
    
    # Times in seconds
    time_par_for = [101.573, 71.737, 62.174, 56.147, 56.391, 54.346]
    time_simd = [88.419, 44.366, 48.130, 51.056, 49.528, 45.278]
    time_collapse = [101.792, 73.544, 58.043, 60.448, 56.534, 53.875]

    # GFlops
    gflops_par_for = [10.82, 15.33, 17.68, 19.58, 19.50, 20.23]
    gflops_simd = [12.44, 24.78, 22.84, 21.54, 22.20, 24.28]
    gflops_collapse = [10.80, 14.95, 18.94, 18.19, 19.45, 20.41]

    # Plot 4: GFlops vs Threads (Part 2) [cite: 64, 65]
    plt.figure(figsize=(10, 6))
    plt.plot(threads, gflops_par_for, marker='o', label='omp parallel for')
    plt.plot(threads, gflops_simd, marker='s', label='omp for simd')
    plt.plot(threads, gflops_collapse, marker='^', label='omp collapse(2)')
    plt.title('Parallel Scaling (GFlops) on 8192x8192 Matrix')
    plt.xlabel('Number of Threads')
    plt.ylabel('Performance (GFlop/s)')
    plt.xticks(threads)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig('4_GFlops_MultiCore.png', bbox_inches='tight')
    plt.close()

    # Calculate Speedup
    # Since we don't have a 1-thread execution for 8192x8192, we estimate a 
    # theoretical T1 baseline using your average single-core GFlops (~5.0 GFlops)
    # Operations for 8192 = 2 * (8192^3) = ~1,099 Billion ops.
    # T1_baseline = 1099.5 / 5.0 GFlops ≈ 220 seconds.
    T1_baseline = 220.0 
    
    speedup_par_for = [T1_baseline / t for t in time_par_for]
    speedup_simd = [T1_baseline / t for t in time_simd]
    speedup_collapse = [T1_baseline / t for t in time_collapse]

    # Plot 5: Speedup vs Threads (Part 2) [cite: 64, 65]
    plt.figure(figsize=(10, 6))
    plt.plot(threads, speedup_par_for, marker='o', label='omp parallel for')
    plt.plot(threads, speedup_simd, marker='s', label='omp for simd')
    plt.plot(threads, speedup_collapse, marker='^', label='omp collapse(2)')
    
    # Ideal linear speedup line
    plt.plot(threads, threads, linestyle=':', color='black', label='Ideal Linear Speedup')
    
    plt.title('Speedup vs Number of Threads (Baseline T1 ≈ 220s)')
    plt.xlabel('Number of Threads')
    plt.ylabel('Speedup (Sp = T1 / Tp)')
    plt.xticks(threads)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.savefig('5_Speedup_MultiCore.png', bbox_inches='tight')
    plt.close()

    print("Done! 5 PNG images have been saved to your folder.")

if __name__ == "__main__":
    main()