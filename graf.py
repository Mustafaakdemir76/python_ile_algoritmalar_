# =====================================================================
# 5.3 SÖZDE KODLARIN PYTHON KARŞILIKLARI VE TEST PANELİ
# =====================================================================

# --- GRAF YAPISI TRANSPOSE FONKSİYONU ---
def transpose(nodes, adj):
    """5.3.2 Kosaraju Adım 2: Grafı tersine çevirir (kenar yönlerini değiştirir)"""
    reversed_adj = {node: [] for node in nodes}
    for src in adj:
        for dest in adj[src]:
            reversed_adj[dest].append(src)
    return reversed_adj


# =====================================================================
# 5.3.1 DFS TABANLI TOPOLOJİK SIRALAMA
# =====================================================================
def topoSort(nodes, adj):
    # Dokümandaki mantık: Döngü kontrolü için 3 durumlu (0,1,2) takipli visited sözlüğü
    # 0: Ziyaret edilmedi, 1: Ziyaret ediliyor (Yığıt yolunda), 2: Tamamen bitti
    visited_states = {node: 0 for node in nodes}
    finishStack = []          # Bitiş zamanı yığıtı
    has_cycle = [False]       # Döngü durumunu işaretlemek için list yapısı

    # Her düğümden DFS başlat (bağlantısız bileşenler için)
    for node in nodes:
        if visited_states[node] == 0:
            dfsHelper(adj, node, visited_states, finishStack, has_cycle)
            if has_cycle[0]:
                return None  # Döngü bulunduysa sıralama yapılamaz

    # Yığıtın tersi = topolojik sıra
    return finishStack[::-1]


def dfsHelper(adj, node, visited_states, finishStack, has_cycle):
    visited_states[node] = 1                 # Düğümü ziyaret ediliyor (Gri) olarak işaretle

    # Her komşuya git
    for neighbor in adj.get(node, []):
        if visited_states[neighbor] == 1:
            # 5.6 MANTIĞI: Komşu zaten 'ziyaret ediliyor' durumundaysa BACK-EDGE (Döngü) yakalandı!
            has_cycle[0] = True
            return
        elif visited_states[neighbor] == 0:
            dfsHelper(adj, neighbor, visited_states, finishStack, has_cycle)
            if has_cycle[0]:
                return

    visited_states[node] = 2                 # TÜM komşular bitti -> Tamamen bitti (Siyah)
    finishStack.append(node)                 # Yığıta ekle (push)


# =====================================================================
# 5.3.2 KOSARAJU SCC ALGORİTMASI
# =====================================================================
def dfs1(adj, node, visited, finishOrder):
    visited.add(node)
    for neighbor in adj.get(node, []):
        if neighbor not in visited:
            dfs1(adj, neighbor, visited, finishOrder)
    finishOrder.append(node)


def dfs2(reversed_adj, node, visited, currentSCC):
    visited.add(node)
    currentSCC.append(node)
    for neighbor in reversed_adj.get(node, []):
        if neighbor not in visited:
            dfs2(reversed_adj, neighbor, visited, currentSCC)


def kosaraju(nodes, adj):
    # ADIM 1: Orijinal grafta DFS → bitiş sırası
    visited = set()
    finishOrder = []
    for node in nodes:
        if node not in visited:
            dfs1(adj, node, visited, finishOrder)
            
    # ADIM 2: Grafı tersine çevir
    reversedGraph = transpose(nodes, adj)
    
    # ADIM 3: Ters grafta bitiş sırasının tersine göre DFS
    visited = set()
    allSCCs = []
    
    # finishOrder[::-1] -> reverse(finishOrder)
    for node in finishOrder[::-1]:
        if node not in visited:
            currentSCC = []
            dfs2(reversedGraph, node, visited, currentSCC)
            allSCCs.append(currentSCC)   # Her DFS = 1 SCC
            
    return allSCCs


# =====================================================================
# KULLANICI ETKİLEŞİMLİ ELLE GİRİŞ VE TEST PANELİ
# =====================================================================
if __name__ == "__main__":
    print("="*60)
    print("      GRAF ALGORİTMALARI ÇALIŞMA VE TEST PANELİ")
    print("="*60)
    print("5.6 Dokümantasyon Girdisini Test Etmek İçin:")
    print("Düğümler : A, B, C")
    print("Kenarlar : A-B, B-C, C-A (Üçgen döngü)\n" + "-"*60)
    
    try:
        # 1. Düğümleri Alma
        nodes_input = input("Düğümleri virgülle ayırarak girin (Örn: A, B, C): ")
        nodes = [n.strip() for n in nodes_input.split(",") if n.strip()]
        
        # Komşuluk listesi sözlüğünü ilklendir
        adj = {node: [] for node in nodes}
        
        # 2. Kenarları Alma
        print("\nKenarları tek tek girin (Örn: A-B). İşlem bitince boş bırakıp Enter'a basın.")
        while True:
            edge_input = input("Kenar (Kaynak-Hedef): ")
            if not edge_input:
                break
            
            if "-" in edge_input:
                src, dest = edge_input.split("-")
                src, dest = src.strip(), dest.strip()
                if src in adj and dest in dest in nodes:
                    adj[src].append(dest)
                else:
                    print("⚠️ Hata: Girdiğiniz düğümler ana listede yok! Tekrar deneyin.")
            else:
                print("⚠️ Geçersiz format! Lütfen 'A-B' şeklinde girin.")

        print("\n" + "="*50)
        print("                 ALGORİTMA ÇIKTILARI            ")
        print("="*50)

        # --- TEST 1: TOPOLOJİK SIRALAMA ---
        print("\n[5.3.1 DFS Tabanlı Topolojik Sıralama Analizi]")
        sirali_sonuc = topoSort(nodes, adj)
        
        if sirali_sonuc is None:
            print("❌ DURUM: Topolojik sıralama MÜMKÜN DEĞİLDİR!")
            print("💡 NEDEN (5.6): Graf içerisinde bir döngü (Back-edge) tespit edildi.")
            print("   Sözde kodun savunmacı ve doğru davranışı gereği süreç engellendi.")
        else:
            print(f"✓ BAŞARILI: Graf bir DAG'dır (Döngüsüzdür).")
            print(f"  Oluşan Topolojik Sıra: {sirali_sonuc}")

        # --- TEST 2: KOSARAJU SCC ---
        print("\n[5.3.2 Kosaraju Güçlü Bağlantılı Bileşenler (SCC) Analizi]")
        scc_listesi = kosaraju(nodes, adj)
        print(f"Bulunan Toplam SCC Sayısı: {len(scc_listesi)}")
        for idx, scc in enumerate(scc_listesi, 1):
            print(f"  Bileşen {idx}: {scc}")
        print("="*50)
            
    except Exception as e:
        print(f"\nBir sistem hatası oluştu: {e}")