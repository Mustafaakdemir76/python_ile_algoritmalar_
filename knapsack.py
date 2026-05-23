def knapsack(weights, values, W, n):
    # Boş tablo oluştur: (n+1) satır, (W+1) sütun, tümü 0 ile başlatılır
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]
    
    # Tabloyu satır satır doldur
    for i in range(1, n + 1):         # Her eşya için (1'den n'e kadar)
        for w in range(0, W + 1):      # Her kapasite değeri için (0'dan W'ya)
            
            # DURUM 1: i. eşya mevcut kapasiteye sığmıyor
            if weights[i] > w:
                dp[i][w] = dp[i - 1][w]   # Eşyayı alma, önceki değeri koru
            
            # DURUM 2: i. eşya kapasiteye sığıyor
            else:
                # İki seçenek arasından büyüğünü al:
                almama = dp[i - 1][w]
                alma   = dp[i - 1][w - weights[i]] + values[i]
                dp[i][w] = max(almama, alma)
                
    # Tablo dolduruldu, sağ alt köşede (sözde koddaki mantıkla dp[n][W]) optimal değer var
    return dp, dp[n][W]


# Hangi eşyaların seçildiğini bulmak için geriye iz sür:
def traceback(dp, weights, n, W):
    selected = []
    w = W
    for i in range(n, 0, -1):        # Son eşyadan ilk eşyaya
        if dp[i][w] != dp[i - 1][w]: # Bu eşya alınmış
            selected.append(i)
            w = w - weights[i]       # Kapasiteden çıkar
            
    return selected


# --- Elle Deneme Yapabileceğin Test Paneli ---
if __name__ == "__main__":
    print("--- 0/1 Sırt Çantası Algoritması Test Paneli ---\n")
    print("İstediğin Senaryo İçin Giriş Rehberi:")
    print("Eşya İsimleri     : A, B")
    print("Ağırlıklar        : 10, 15")
    print("Değerler          : 100, 200")
    print("Çanta Kapasitesi  : 5\n" + "-"*45)
    
    try:
        # Girdileri elle alıyoruz
        names_input = input("Eşya isimlerini virgülle ayırarak girin: ")
        names = [n.strip() for n in names_input.split(",") if n.strip()]
        
        weights_input = input("Eşyaların ağırlıklarını sırayla girin : ")
        raw_weights = [int(w.strip()) for w in weights_input.split(",") if w.strip()]
        
        values_input = input("Eşyaların değerlerini sırayla girin    : ")
        raw_values = [int(v.strip()) for v in values_input.split(",") if v.strip()]
        
        W = int(input("Sırt çantasının toplam kapasitesini (W) girin: "))
        
        n = len(names)
        
        # Kontrol: Listelerin uzunlukları uyuşuyor mu?
        if len(raw_weights) != n or len(raw_values) != n:
            print("\nHata: İsim, ağırlık ve değer sayısının tümü eşit olmalıdır!")
        else:
            # Sözde koddaki 1-indeksleme mantığı için listelerin başına 0 (dummy eleman) ekliyoruz
            weights = [0] + raw_weights
            values = [0] + raw_values
            
            # Algoritmayı çalıştır
            dp_table, max_value = knapsack(weights, values, W, n)
            selected_indices = traceback(dp_table, weights, n, W)
            
            # Sonuçları Yazdır
            print("\n" + "="*45)
            print("                ALGORİTMA ÇIKTISI            ")
            print("="*45)
            print(f"Maksimum Elde Edilebilecek Toplam Değer: {max_value}")
            
            # Seçilen eşyaları listele
            print("Çantaya Atılan Eşyalar                 : ", end="")
            if not selected_indices:
                print("Hiçbir eşya seçilmedi (Kapasite yetersiz!)")
            else:
                # selected_indices içindeki indeksler 1-tabanlı olduğu için gerçek isimleri 'i-1' ile çekiyoruz
                selected_names = [names[i-1] for i in selected_indices]
                print(", ".join(selected_names))
            print("="*45)
            
    except ValueError:
        print("\nHata: Ağırlık, değer veya kapasite alanlarına lütfen sadece tam sayı giriniz!")