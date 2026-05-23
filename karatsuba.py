def karatsuba(X, Y):
    # Sayıların bit uzunluklarını alıyoruz
    len_X = X.bit_length()
    len_Y = Y.bit_length()
    
    # TABAN DURUMU: Sayılardan biri 1 bit veya daha azsa doğrudan çarp
    if len_X <= 1 or len_Y <= 1:
        return X * Y

    # BÖLE: Sayıyı iki yarıya ayır
    n = max(len_X, len_Y)
    m = n // 2                       

    X_high = X >> m                  
    X_low = X & ((1 << m) - 1)       

    Y_high = Y >> m
    Y_low = Y & ((1 << m) - 1)

    # 3 ÖZYİNELEMELİ ÇARPIM
    z0 = karatsuba(X_low, Y_low)                        
    z2 = karatsuba(X_high, Y_high)                      
    z1 = karatsuba(X_low + X_high, Y_low + Y_high) - z0 - z2

    # BİRLEŞTİR: Parçaları doğru konuma kaydırarak topla
    return (z2 << (2 * m)) + (z1 << m) + z0


# --- Elle Giriş (Kullanıcı Etkileşimi) ---
if __name__ == "__main__":
    print("--- Karatsuba Çarpım Algoritması ---")
    try:
        # Kullanıcıdan sayıları elle alıyoruz
        sayi1 = int(input("Birinci sayıyı giriniz: "))
        sayi2 = int(input("İkinci sayıyı giriniz: "))
        
        # Algoritmayı çalıştırıyoruz
        sonuc = karatsuba(sayi1, sayi2)
        
        print("\n--- Sonuçlar ---")
        print(f"Karatsuba Sonucu: {sonuc}")
        print(f"Normal Çarpım    : {sayi1 * sayi2} (Kontrol)")
        
    except ValueError:
        print("Lütfen sadece geçerli tam sayılar giriniz!")