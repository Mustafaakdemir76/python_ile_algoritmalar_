# Bulunan tüm geçerli çözümleri saklamak için global bir liste
solutions = []
N = 0  # Kullanıcı girdisine göre güncellenecek küresel N değeri

def recordSolution(board):
    # Mevcut tahta kombinasyonunun bir kopyasını çözümlere ekle
    solutions.append(list(board))

def isSafe(board, row, col):
    # Önceki tüm satırları kontrol et
    for r in range(0, row):
        # Aynı sütun kontrolü
        if board[r] == col:
            return False
            
        # Çapraz çakışma kontrolü (mutlak fark eşitliği)
        if abs(board[r] - col) == abs(r - row):
            return False
            
    return True   # Güvenli, vezir buraya konulabilir

def solveNQueens(row, board):
    # TABAN DURUM: Tüm satırlar dolduruldu → geçerli çözüm bulundu
    if row == N:
        recordSolution(board)
        return

    # Bu satırdaki her sütunu sırayla dene
    for col in range(0, N):
        
        # BUDAMA NOKTASI: Bu pozisyon güvenli mi?
        if isSafe(board, row, col):
            board[row] = col          # Veziri yerleştir
            solveNQueens(row + 1, board)  # Bir sonraki satıra geç
            board[row] = -1           # BACKTRACK: Veziri kaldır, yeni kombinasyon dene


def printBoard(board_solution):
    """Bulunan sayısal tahta çözümünü görsel olarak çizer"""
    for row in range(N):
        line = ""
        for col in range(N):
            if board_solution[row] == col:
                line += " Q "  # Vezir
            else:
                line += " . "  # Boş kare
        print(line)


# --- Elle Deneme Yapabileceğin Test Bölümü ---
if __name__ == "__main__":
    print("--- N-Vezir Algoritması Test Paneli ---\n")
    
    try:
        # Tahta boyutunu (N) kullanıcıdan elle alıyoruz
        N = int(input("Tahta boyutunu giriniz (N): "))
        
        if N <= 0:
            print("Lütfen 0'dan büyük bir sayı giriniz!")
        else:
            # Sözde koddaki gibi başlangıçta içi boş (-1'lerle dolu) bir tahta oluşturuyoruz
            initial_board = [-1] * N
            
            # Algoritmayı 0. satırdan başlatıyoruz
            solutions = []  # Her çalıştırmada listeyi sıfırla
            solveNQueens(0, initial_board)
            
            # Sonuçları Yazdır
            print("\n" + "="*40)
            print(f"            {N}x{N} TAHTA SONUÇLARI        ")
            print("="*40)
            print(f"Toplam bulunan geçerli çözüm sayısı: {len(solutions)}")
            
            if len(solutions) == 0:
                print("\nBu tahta boyutu için GEÇERLİ BİR ÇÖZÜM YOKTUR.")
                print("Nedeni: Vezirler kaçınılmaz olarak birbirini tehdit eder.")
            else:
                for idx, sol in enumerate(solutions, 1):
                    print(f"\n--- Çözüm {idx} (Sütun İndeksleri: {sol}) ---")
                    printBoard(sol)
            print("="*40)
            
    except ValueError:
        print("\nHata: Lütfen geçerli bir tam sayı giriniz!")