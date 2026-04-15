#  System Inventory & Format Recovery Tool

Bu araç, sistem formatı veya temiz kurulum öncesinde bilgisayarınızdaki kritik yapılandırmaları, yüklü uygulamaları, Python kütüphanelerini ve projeleri otomatik olarak tarayıp kategorize eden bir Python betiğidir.

##  Özellikler

- **Tüm Sürücü Desteği:** Sistemde takılı olan tüm diskleri (C, D, E, USB vb.) otomatik olarak tespit eder ve tarar.
- **Akıllı Kategorizasyon:** Dosyaları rastgele listelemek yerine; Yazılım Projeleri, Sanal Makineler ve Konfigürasyon Dosyaları olarak ayırır.
- **Gürültü Engelleme (Normalization):** VS Code eklentileri, sistem önbellekleri ve sürücü dosyaları gibi "çöp verileri" filtreleyerek sadece gerçek projelerinize odaklanır.
- **Python Ortam Kaydı:** Kurulu olan tüm `pip` paketlerini listeler, böylece format sonrası `requirements.txt` hazırlamanızı kolaylaştırır.
- **Sanallaştırma Desteği:** VMware (.vmx, .vmdk) ve VirtualBox (.ova, .vdi) dosyalarını otomatik olarak bulur.

##  Kurulum ve Kullanım

1. Bu depoyu klonlayın veya `inventory.py` dosyasını indirin.
2. Terminali açın ve projenin olduğu dizine gidin.
3. Aracı çalıştırın:
   ```bash
   python inventory.py
4. İşlem bittiğinde aynı klasörde system_inventory_report.json dosyası oluşacaktır.

## Güvenlik Notu
Bu araç yerel olarak çalışır ve tarama sonuçlarını sadece sizin bilgisayarınızda bir JSON dosyası olarak saklar. Oluşturulan rapor kişisel dosya yollarınızı içerebileceği için, bu raporu (.json) GitHub gibi halka açık platformlarda paylaşmamanız önerilir. Proje klasöründeki .gitignore dosyası bu raporun yanlışlıkla yüklenmesini engellemek için yapılandırılmıştır.