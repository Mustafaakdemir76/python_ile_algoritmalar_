# Algoritmalar ve Veri Yapıları Çalışma Portfolyosu

Bu proje, bilgisayar mühendisliği müfredatında yer alan temel tasarım stratejilerini (Böl ve Yönet, Açgözlü Yaklaşım, Dinamik Programlama, Geri İzleme ve Graf Teorisi) pratik etmek amacıyla geliştirilmiş etkileşimli bir Python algoritma havuzudur. 

Tüm çalışmalar, teorik sınır durumları (edge cases) göz önünde bulundurularak kullanıcı etkileşimli (girdi/çıktı panelli) olarak kodlanmıştır.

---

##  Proje İçeriği ve Algoritmik Analizler

### 1. Karatsuba Çarpım Algoritması (`karatsuba.py`)
- **Strateji:** Böl ve Yönet (Divide and Conquer)
- **Açıklama:** Büyük tam sayıların çarpımını geleneksel yöntemden daha hızlı çözer. Bit düzeyinde (bit-shifting ve masking) kaydırma yapılarak optimize edilmiştir.
- **Zaman Karmaşıklığı:** $O(n^{\log_2 3}) \approx O(n^{1.585})$

### 2. Huffman Kodlama Ağacı (`huffman.py`)
- **Strateji:** Açgözlü Yaklaşım (Greedy Approach) & Min-Heap
- **Açıklama:** Karakter frekanslarına göre değişken uzunlukta benzersiz önek (prefix) kodları üreten veri sıkıştırma mimarisidir.
- **Sınır Durumu Testi:** Tüm karakter frekanslarının eşit olması durumunda ($A:10, B:10, C:10, D:10$) tam dengeli ikili ağaç oluşturarak sabit uzunluklu kodlama üretir.
- **Zaman Karmaşıklığı:** $O(n \log n)$

### 3. 0/1 Sırt Çantası Problemi (`knapsack.py`)
- **Strateji:** Dinamik Programlama (Dynamic Programming)
- **Açıklama:** Belirli bir kapasite kısıtı altında maksimum değeri elde etmek için eşya kombinasyonlarını matris tablosu (`dp[n+1][W+1]`) doldurarak çözer ve geriye iz sürme (traceback) ile seçilen elemanları listeler.
- **Sınır Durumu Testi:** Tüm eşya ağırlıklarının çanta kapasiteden büyük olması durumu ($W=5$, Ağırlıklar: 10, 15) başarıyla kontrol edilmiştir.
- **Zaman Karmaşıklığı:** $O(n \cdot W)$

### 4. N-Vezir Problemi (`n_queens.py`)
- **Strateji:** Geri İzleme (Backtracking) & Budama (Pruning)
- **Açıklama:** $N \times N$ boyutundaki bir satranç tahtasına $N$ adet veziri birbirini tehdit etmeyecek şekilde yerleştirme problemidir. Güvenli olmayan yolları erkenden budar.
- **Sınır Durumu Testi:** $N=2$ ve $N=3$ için geçerli bir çözüm olmadığını (0 çözüm) matematiksel olarak kanıtlar.
- **Zaman Karmaşıklığı:** $O(N!)$

### 5. Gelişmiş Graf Algoritmaları (`graf.py`)
- **Strateji:** Derinlik Öncelikli Arama (DFS) Tabanlı Graflar
- **İçerik:**
  - **DFS Tabanlı Topolojik Sıralama:** Yönlü asiklik graflarda (DAG) bağımlılık zinciri bitiş zamanlarına göre sıralama yapar. Üç durumlu renklendirme (`0: Beyaz`, `1: Gri`, `2: Siyah`) ile **Döngü Tespiti (Cycle Detection)** mekanizmasına sahiptir. Üçgen döngülerde ($A \rightarrow B \rightarrow C \rightarrow A$) topolojik sıralamanın imkansız olduğunu yakalar ve süreci güvenli şekilde sonlandırır.
  - **Kosaraju SCC Algoritması:** Grafın tersini (transpose) alarak çift yönlü güçlü bağlantılı bileşenleri (Strongly Connected Components) tespit eder.
- **Zaman Karmaşıklığı:** $O(V + E)$

---

## 🛠️ Nasıl Çalıştırılır?

Projeyi bilgisayarınıza klonladıktan veya indirdikten sonra terminal üzerinden herhangi bir dosyayı bağımsız olarak çalıştırıp girdilerinizi elinizle deneyebilirsiniz:

```bash
python karatsuba.py
python huffman.py
python knapsack.py
python n_queens.py
python graf.py