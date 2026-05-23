import heapq

# Düğüm (Node) Yapısı
class Node:
    def __init__(self, char=None, freq=0):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def isLeaf(self):
        return self.left is None and self.right is None

    def __lt__(self, other):
        return self.freq < other.freq


# Ağaç üzerinde DFS ile kodları atayan fonksiyon
def assignCodes(node, currentCode, codes):
    if node is None:
        return

    if node.isLeaf():
        codes[node.char] = currentCode
        return

    assignCodes(node.left,  currentCode + '0', codes)  # Sol -> 0
    assignCodes(node.right, currentCode + '1', codes)  # Sağ -> 1


# Huffman Kodlama Ana Fonksiyonu
def huffmanCoding(characters, frequencies):
    # Adım 1: Yaprak düğümleri min-heap'e ekle
    heap = []
    for i in range(len(characters)):
        node = Node(char=characters[i], freq=frequencies[i])
        heapq.heappush(heap, node)

    # Adım 2: Tek düğüm kalana kadar birleştir (Greedy Döngü)
    while len(heap) > 1:
        left  = heapq.heappop(heap)
        right = heapq.heappop(heap)

        parent = Node(char=None, freq=left.freq + right.freq)
        parent.left  = left
        parent.right = right
        
        heapq.heappush(heap, parent)

    # Adım 3: Kök düğümü al
    root = heapq.heappop(heap)

    # Adım 4: Kodları ata
    codes = {}
    assignCodes(root, '', codes)
    
    return codes


# --- Elle Deneme Yapabileceğin Test Bölümü ---
if __name__ == "__main__":
    print("--- Huffman Kodlama Test Paneli ---")
    print("Örnek Giriş Formatı:")
    print("Karakterler için : A, B, C, D")
    print("Frekanslar için  : 10, 10, 10, 10\n" + "-"*35)
    
    try:
        # Karakterleri elle alıyoruz
        char_input = input("Karakterleri virgülle ayırarak girin: ")
        characters = [c.strip() for c in char_input.split(",") if c.strip()]
        
        # Frekansları elle alıyoruz
        freq_input = input("Frekansları virgülle ayırarak girin : ")
        frequencies = [int(f.strip()) for f in freq_input.split(",") if f.strip()]
        
        # Kontrol: Eleman sayıları eşit mi?
        if len(characters) != len(frequencies):
            print("\nHata: Karakter sayısı ile frekans sayısı eşit olmalıdır!")
        elif len(characters) == 0:
            print("\nHata: En az bir karakter girmelisiniz!")
        else:
            # Algoritmayı çalıştır
            huffman_kodlari = huffmanCoding(characters, frequencies)
            
            # Sonuçları ekrana bas
            print("\n" + "="*35)
            print("         HUFFMAN SONUÇLARI        ")
            print("="*35)
            print(f"{'Karakter':<10} | {'Frekans':<8} | {'Oluşan Kod':<10}")
            print("-"*35)
            for i in range(len(characters)):
                char = characters[i]
                print(f"{char:<10} | {frequencies[i]:<8} | {huffman_kodlari[char]:<10}")
            print("="*35)

    except ValueError:
        print("\nHata: Frekans kısmına lütfen sadece tam sayı giriniz!")