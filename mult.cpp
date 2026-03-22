#include <stdio.h>
#include <iostream>
#include <iomanip>
#include <time.h>
#include <cstdlib>
#include <omp.h>

using namespace std;

#define SYSTEMTIME clock_t

void OnMult(int m_ar, int m_br) {
    SYSTEMTIME Time1, Time2;
    char st[100];
    double temp;
    int i, j, k;

    double *pha, *phb, *phc;

    pha = (double *)malloc((m_ar * m_ar) * sizeof(double));
    phb = (double *)malloc((m_ar * m_ar) * sizeof(double));
    phc = (double *)malloc((m_ar * m_ar) * sizeof(double));

    for(i = 0; i < m_ar; i++)
        for(j = 0; j < m_ar; j++)
            pha[i*m_ar + j] = 1.0;

    for(i = 0; i < m_br; i++)
        for(j = 0; j < m_br; j++)
            phb[i*m_br + j] = (double)(i + 1);

    Time1 = clock();

    for(i = 0; i < m_ar; i++) {
        for(j = 0; j < m_br; j++) {
            temp = 0;
            for(k = 0; k < m_ar; k++) {    
                temp += pha[i*m_ar + k] * phb[k*m_br + j];
            }
            phc[i*m_ar + j] = temp;
        }
    }

    Time2 = clock();
    snprintf(st, sizeof(st), "Time: %3.3f seconds\n", (double)(Time2 - Time1) / CLOCKS_PER_SEC);
    cout << st;

    free(pha);
    free(phb);
    free(phc);
}

// Line-by-line matrix multiplication
void OnMultLine(int m_ar, int m_br) {
    SYSTEMTIME Time1, Time2;
    char st[100];
    int i, j, k;

    double *pha = (double *)malloc((m_ar * m_ar) * sizeof(double));
    double *phb = (double *)malloc((m_ar * m_ar) * sizeof(double));
    double *phc = (double *)calloc((m_ar * m_ar), sizeof(double));

    for(i = 0; i < m_ar; i++)
        for(j = 0; j < m_ar; j++)
            pha[i*m_ar + j] = 1.0;

    for(i = 0; i < m_br; i++)
        for(j = 0; j < m_br; j++)
            phb[i*m_br + j] = (double)(i + 1);

    Time1 = clock();

    for(i = 0; i < m_ar; i++) {
        for(k = 0; k < m_ar; k++) {
            for(j = 0; j < m_br; j++) {
                phc[i*m_ar + j] += pha[i*m_ar + k] * phb[k*m_br + j];
            }
        }
    }

    Time2 = clock();
    snprintf(st, sizeof(st), "Time: %3.3f seconds\n", (double)(Time2 - Time1) / CLOCKS_PER_SEC);
    cout << st;

    free(pha);
    free(phb);
    free(phc);
}

// Block matrix multiplication
void OnMultBlock(int m_ar, int m_br, int bkSize) {
    SYSTEMTIME Time1, Time2;
    char st[100];
    int i, j, k, i0, j0, k0;

    double *pha = (double *)malloc((m_ar * m_ar) * sizeof(double));
    double *phb = (double *)malloc((m_ar * m_ar) * sizeof(double));
    double *phc = (double *)calloc((m_ar * m_ar), sizeof(double));

    for(i = 0; i < m_ar; i++)
        for(j = 0; j < m_ar; j++)
            pha[i*m_ar + j] = 1.0;

    for(i = 0; i < m_br; i++)
        for(j = 0; j < m_br; j++)
            phb[i*m_br + j] = (double)(i + 1);

    Time1 = clock();

    for (i0 = 0; i0 < m_ar; i0 += bkSize) {
        for (k0 = 0; k0 < m_ar; k0 += bkSize) {
            for (j0 = 0; j0 < m_br; j0 += bkSize) {
                for (i = i0; i < min(i0 + bkSize, m_ar); i++) {
                    for (k = k0; k < min(k0 + bkSize, m_ar); k++) {
                        for (j = j0; j < min(j0 + bkSize, m_br); j++) {
                            phc[i*m_ar + j] += pha[i*m_ar + k] * phb[k*m_br + j];
                        }
                    }
                }
            }
        }
    }

    Time2 = clock();
    snprintf(st, sizeof(st), "Time: %3.3f seconds\n", (double)(Time2 - Time1) / CLOCKS_PER_SEC);
    cout << st;

    free(pha);
    free(phb);
    free(phc);
}

// Parallel Line-by-line matrix multiplication
void OnMultLineParallel(int m_ar, int m_br, int numThreads, int directiveMode) {
    double start_time, end_time;
    char st[100];
    int i, j, k;

    omp_set_num_threads(numThreads);

    double *pha = (double *)malloc((m_ar * m_ar) * sizeof(double));
    double *phb = (double *)malloc((m_ar * m_ar) * sizeof(double));
    double *phc = (double *)calloc((m_ar * m_ar), sizeof(double));

    for(i = 0; i < m_ar; i++)
        for(j = 0; j < m_ar; j++)
            pha[i*m_ar + j] = 1.0;

    for(i = 0; i < m_br; i++)
        for(j = 0; j < m_br; j++)
            phb[i*m_br + j] = (double)(i + 1);

    start_time = omp_get_wtime();

    if (directiveMode == 1) { // Standard Parallel For
        #pragma omp parallel for private(j, k)
        for (i = 0; i < m_ar; i++) {
            for (k = 0; k < m_ar; k++) {
                for (j = 0; j < m_br; j++) {
                    phc[i*m_ar + j] += pha[i*m_ar + k] * phb[k*m_br + j];
                }
            }
        }
    } else if (directiveMode == 2) { // SIMD
        #pragma omp parallel for private(j, k)
        for (i = 0; i < m_ar; i++) {
            for (k = 0; k < m_ar; k++) {
                #pragma omp simd
                for (j = 0; j < m_br; j++) {
                    phc[i*m_ar + j] += pha[i*m_ar + k] * phb[k*m_br + j];
                }
            }
        }
    } else if (directiveMode == 3) { // Collapse (2)
        #pragma omp parallel for collapse(2) private(j)
        for (i = 0; i < m_ar; i++) {
            for (k = 0; k < m_ar; k++) {
                for (j = 0; j < m_br; j++) {
                    phc[i*m_ar + j] += pha[i*m_ar + k] * phb[k*m_br + j];
                }
            }
        }
    }

    end_time = omp_get_wtime();
    snprintf(st, sizeof(st), "Time: %3.3f seconds\n", end_time - start_time);
    cout << st;

    free(pha);
    free(phb);
    free(phc);
}

int main(int argc, char *argv[]) {
    int op, lin, col, arg3 = 0, arg4 = 0;

    // Command-line execution
    if (argc > 2) {
        op = atoi(argv[1]);
        lin = atoi(argv[2]);
        col = lin;
        if (argc > 3) arg3 = atoi(argv[3]); 
        if (argc > 4) arg4 = atoi(argv[4]); 

        if (op == 1) OnMult(lin, col);
        else if (op == 2) OnMultLine(lin, col);
        else if (op == 3) OnMultBlock(lin, col, arg3);
        else if (op == 4) OnMultLineParallel(lin, col, arg3, arg4);
        
        return 0;
    }

    // Interactive fallback
    do {
        cout << "\n1. Multiplication\n2. Line Multiplication\n3. Block Multiplication\n0. Exit\nSelection?: ";
        cin >> op;
        if (op == 0) break;

        cout << "Dimensions: lins=cols ? ";
        cin >> lin;
        col = lin;

        switch (op) {
            case 1: OnMult(lin, col); break;
            case 2: OnMultLine(lin, col); break;
            case 3:
                cout << "Block Size? ";
                cin >> arg3;
                OnMultBlock(lin, col, arg3);
                break;
        }
    } while (op != 0);

    return 0;
}
