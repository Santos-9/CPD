import java.util.Scanner;
import java.util.Arrays;

public class MatrixMult {

    // Versão 1: Multiplicação padrão (Linha x Coluna)
    public static void onMult(int m_ar, int m_br) {
        double[] pha = new double[m_ar * m_ar];
        double[] phb = new double[m_ar * m_ar];
        double[] phc = new double[m_ar * m_ar];

        Arrays.fill(pha, 1.0);
        for (int i = 0; i < m_br; i++) {
            for (int j = 0; j < m_br; j++) {
                phb[i * m_br + j] = (double) (i + 1);
            }
        }

        long start = System.nanoTime();

        for (int i = 0; i < m_ar; i++) {
            for (int j = 0; j < m_br; j++) {
                double temp = 0;
                for (int k = 0; k < m_ar; k++) {
                    temp += pha[i * m_ar + k] * phb[k * m_br + j];
                }
                phc[i * m_ar + j] = temp;
            }
        }

        long end = System.nanoTime();
        double seconds = (end - start) / 1_000_000_000.0;
        
        System.out.println("Time: " + seconds + " seconds");
    }

    // Versão 2: Multiplicação otimizada (Elemento x Linha)
    public static void onMultLine(int m_ar, int m_br) {
        double[] pha = new double[m_ar * m_ar];
        double[] phb = new double[m_ar * m_ar];
        double[] phc = new double[m_ar * m_ar];

        Arrays.fill(pha, 1.0);
        for (int i = 0; i < m_br; i++) {
            for (int j = 0; j < m_br; j++) {
                phb[i * m_br + j] = (double) (i + 1);
            }
        }

        long start = System.nanoTime();
        Arrays.fill(phc, 0.0);

        // Algoritmo: Elemento da 1ª matriz pela linha correspondente da 2ª
        for (int i = 0; i < m_ar; i++) {
            for (int k = 0; k < m_ar; k++) {
                for (int j = 0; j < m_br; j++) {
                    phc[i * m_ar + j] += pha[i * m_ar + k] * phb[k * m_br + j];
                }
            }
        }

        long end = System.nanoTime();
        double seconds = (end - start) / 1_000_000_000.0;
        
        System.out.println("Time: " + seconds + " seconds");
    }

    public static void main(String[] args) {
        // Bloco CRÍTICO: Processamento de argumentos por linha de comandos para o script Python
        if (args.length >= 2) {
            int op = Integer.parseInt(args[0]);
            int size = Integer.parseInt(args[1]);
            
            if (op == 1) {
                onMult(size, size);
            } else if (op == 2) {
                onMultLine(size, size);
            }
            return; // Termina o programa aqui quando chamado pelo script
        }

        // Fallback interativo caso executes o programa manualmente no terminal
        Scanner scanner = new Scanner(System.in);
        int op;

        do {
            System.out.println("\n1. Multiplication");
            System.out.println("2. Line Multiplication");
            System.out.println("0. Exit");
            System.out.print("Selection?: ");
            
            if (!scanner.hasNextInt()) break;
            op = scanner.nextInt();

            if (op == 0) break;

            System.out.print("Dimensions: lins=cols ? ");
            int lin = scanner.nextInt();

            switch (op) {
                case 1:
                    onMult(lin, lin);
                    break;
                case 2:
                    onMultLine(lin, lin);
                    break;
            }
        } while (op != 0);

        scanner.close();
    }
}