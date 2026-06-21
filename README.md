# MAT2 (Calculus II) Soru Çözüm Kılavuzu

Bu depo, Çok Değişkenli Kalkülüs (Calculus II / MAT2) dersine ait sınav sorularının görsel grafiklerle desteklenmiş, adım adım çözümlerini içermektedir.

## 📂 Depo İçeriği

*   **`index.html`**: Çözümlerin MathJax (LaTeX) ile formülize edildiği, bölgelerin grafikleriyle süslendiği, "Göster/Gizle" özellikli şık ve interaktif web sayfası. (GitHub Pages için varsayılan giriş sayfasıdır.)
*   **`generate_plots.py`**: Entegrasyon bölgelerini çizmek ve `images/` klasörüne kaydetmek için yazılmış Python betiği.
*   **`images/`**: `generate_plots.py` tarafından üretilen entegrasyon bölgesi grafikleri.
*   **`7916baec-2502-4c47-8428-d5b6d7e33367.png`**: Soruların yer aldığı orijinal sınav görseli.

## 🚀 Nasıl Kullanılır?

1.  Çözümleri interaktif olarak görüntülemek için **`index.html`** dosyasını herhangi bir web tarayıcısında (Chrome, Edge, Firefox vb.) açmanız yeterlidir.
2.  Bölge grafiklerini yeniden üretmek isterseniz, bilgisayarınızda Python yüklüyken terminalde şu komutları çalıştırabilirsiniz:
    ```bash
    pip install numpy matplotlib
    python generate_plots.py
    ```

## 🛠️ Çözülen Konular

1.  **Ardışık İntegraller** (İç/Dış integral mantığı)
2.  **Çift Katlı İntegraller** (Bölge entegrasyonu ve kısmi entegrasyon)
3.  **Logaritmik ve Üstel Limitli İntegraller**
4.  **Entegrasyon Sırasını Değiştirme** (Fubini Teoremi ile bölgeyi bölme)
5.  **Bölge Çizip İntegral Hesaplama** (Yazım hatalarının düzeltilmesi ve Fubini kullanımı)
6.  **Kutupsal Koordinat Dönüşümleri** (Çeyrek ve yarım çember bölgeleri)
