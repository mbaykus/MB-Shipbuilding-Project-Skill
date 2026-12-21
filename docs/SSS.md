# Sık sorulan sorular · REV-09

[Kullanım kılavuzu](KULLANIM-KILAVUZU.md) · [English FAQ](FAQ.md) · [Ana sayfa](../README.md)

### 1. Yazılım bilmem gerekiyor mu?

Hayır. Kurulumdan sonra “Bu hafta geciken klas yorumlarını sorumlularıyla göster” diye yazabilirsiniz. Python yalnızca isteğe bağlı çevrimdışı profil önizlemesinde gerekir.

### 2. İlk olarak hangi bilgileri vermeliyim?

[Adım adım bilgi girişi](KULLANIM-KILAVUZU.md#adım-adım-bilgi-girişi) bölümündeki istemi kullanın. P0’da tekne, çalışma klasörü ve düzenleme kapsamı netleşir. Rol isteğe bağlıdır. Sonraki sorular tek tek gelir. Bu yöntem sohbet üzerinden uygulanır.

### 3. Bir bilgiyi bilmiyorsam ne olur?

“Bilmiyorum” deyin. Ajan TBD kaydeder. “Geç” derseniz soru beklemede kalır. N/A yalnızca uygulanmayan konular içindir. P0 eksikken taslak hazırlayın. Ödeme belgesi eksikse ödeme kararı vermeyin.

### 4. P0 bir emniyet sınıfı mı?

Hayır. Bu kılavuzdaki P0, kayıt açmadan önce gereken bilgiyi gösterir. NCR ve teslim engellerini proje kalite planına göre sınıflandırın.

### 5. Ana makinenin gemiye alınması her zaman milestone mu?

Hayır. Sözleşmeyi, ödeme planını ve onaylı iş programını inceleyin. Sadece üretim faaliyeti ise 06’da izleyebilirsiniz. [Örnek](KULLANIM-KILAVUZU.md#kilometre-taşları)

### 6. Bütçe ve satın alma modüllerini kapatabilir miyim?

Bu sürümde kalıcı anahtar yok. “Bu raporda fiyatları ve satın alma ayrıntılarını gösterme” diyebilirsiniz. Yetkisiz dosyalara erişimi ayrıca kısıtlayın. [Örnek](KULLANIM-KILAVUZU.md#modüller)

### 7. Gümrük durumu gibi özel alanları nasıl eklerim?

[Ek tabloyu](KULLANIM-KILAVUZU.md#özel-alanlar) 04’te PO kimliğiyle bağlayın. “Tamam” ve “Tamamlandı” aynı anlamda kullanılıyorsa hangi değerin geçerli olduğunu belirtin. Otomatik seçim menüsü yoktur.

### 8. Birden fazla gemi tipi seçebilir miyim?

Evet. Önce `profile preview 10 11` deneyin. Ortak kontrolün aynı ekipmanı kapsadığını doğrulayın. Kaydetmek için tam seçimle `profile apply 10 11` kullanın.

### 9. Proje hafızası nerede? Yarım kalan girişe nasıl dönerim?

Hafıza özel çalışma kopyasındaki nb-tracker/memory altında bulunur. Elle düzenlemeden sonra checkpoint kullanın. Sonraki oturumda resume çalıştırın. Taslakta kalan soru listesini ayrıca saklayıp “İlk bekleyen sorudan devam et” deyin.

### 10. Komut görünmüyor veya şablon bulunamıyor. Ne yapmalıyım?

Asistanın MB-Universal.txt veya beceri klasörünün tamamını okuyabildiğini kontrol edin. Talimatlar kendiliğinden bulunmazsa doğrudan SKILL.md dosyasını gösterin.

### 11. Güncelleme sırasında proje verilerimi nasıl korurum?

Özel klasörünüzü yedekleyin. Yalnızca kurulu beceri klasörünü güncelleyin. Eski çalışma kayıtlarının üzerine boş şablonları kopyalamayın. Güncelleme sonrası review çalıştırın.

### 12. Gerçek belgeleri veya ticari kayıtları GitHub’a koymalı mıyım?

Hayır. Özel kayıtları açık depodan ayrı tutun. AI sağlayıcısının saklama ayarlarını ve paylaşım izinlerini kontrol edin. [Lisans](../LICENSING.md) ve [emniyet](../DISCLAIMER.md) belgelerine bakın.

### 13. Formu eksik doldurup gönderebilir miyim?

Evet. [Boş formda](../templates/intake/MB-Form.xlsx) eksikleri Bilinmiyor olarak işaretleyip taslak isteyin. Dosyayı yüklemek otomatik kayıt veya yetki vermez.

### 14. 81 faaliyeti tek tek dolduracak mıyım?

Hayır. “Sırada ne var?” demeniz yeterli. Ajan mevcut kayıtlardan ilgili işleri seçer.

### 15. Her projede havuz listesi dolduracak mıyım?

Hayır. “Teslimi ne engelliyor?” diye sorun. Belgeli kapsam dışı işlerde havuza özgü kontroller atlanır. Belirsiz kapsam tek başlıkta gösterilir. Bağımsız yükümlülükler korunur.

### 16. ChatGPT’den Gemini’ye veya başka bir asistana geçebilir miyim?

Evet. Rehberi, devir özetini ve güncel kayıtları taşıyın. [Devir örneği](UNIVERSAL.md#türkçe).

### 17. Rol seçmek zorunda mıyım?

Hayır. Görevinizi kendi sözlerinizle anlatabilir, birden fazla görev belirtebilir veya yalnızca bir rapor için rol isteyebilirsiniz. Genel anlatıma dönmek için `role reset` yazın.

### 18. Gemi inşa mühendisi olduğumu söylersem bana otomatik hesap veya onay görevi atanır mı?

Hayır. Tasarım, saha veya klas görevlerinizi isterseniz tek cümleyle belirtin. “Borucuyum” demek boru işlerini öne çıkarmak için yeterlidir. Görev tanımı erişim veya kabul yetkisi vermez.

### 19. P0-03 öncelikliyse doldurmak zorunda mıyım?

Hayır. Kişiselleştirme için ilk bakılan bilgidir. Form!C7 hücresine veya sohbete tek cümle yazın. Boşsa genel yardım alırsınız. Fiyatları hariç tutmak kritik yükümlülükleri ve ilgili tarihleri kaldırmaz. Tercihleri temizlemek için `role reset` yazın.

### 20. Türkçe ve İngilizce terimleri birlikte kullanabilir miyim?

Evet. Örneğin “FAT sonrası punch list açıklarını göster” isteğine Türkçe yanıt verilir. İngilizce rapor da isteyebilirsiniz. [Revizyon planı](../REV-PLAN.md) her sürümde güncellenir.

### 21. Her gün yeni dosya doldurmam gerekiyor mu?

Hayır. [Haftalık plana](KULLANIM-KILAVUZU.md#haftalık-plan) bir kez iş girin. “Bugün ne var?” aynı planı ve erişilebilir kayıtları okur. Hatırlatma ancak istediğinizde taslak olarak hazırlanır.

### 22. Hafta bitince kalan iş ve eski termin ne oluyor?

“WP-0001 kalanını gelecek haftaya aktar ve kaydet” deyin. Önceki satır ve ilk termin korunur. Yeni haftada yalnızca kalan miktar hedeflenir. Yazma erişimi yoksa satırı kendiniz kaydedebilirsiniz.

### 23. Ayar dosyası açmak zorunlu mu?

Hayır. [Ayarlar](KULLANIM-KILAVUZU.md#ayarlar) mevcut bilgilerle çalışır. “Bu raporu İngilizce ver” kalıcı kayıt oluşturmaz. Kişisel seçimler ortak dosyaya yazılmaz.

### 24. Sıfırlama ile geri alma arasında ne fark var?

Sıfırlama seçili tercihi kaldırır ve altındaki geçerli değeri kullanır. Geri alma önceki işlemin etkisini tersine çevirir. Aynı alan sonradan değiştiyse işlem durur. Geçmiş korunur.

### 25. Ana makinenin gemiye alınması her projede kilometre taşı mı?

Hayır. [Kilometre taşı önizlemesi](KULLANIM-KILAVUZU.md#kilometre-taşları) ile bu teknenin sözleşmesini, ödeme koşullarını ve programını kontrol edin. Uygunsa iş 06’da faaliyet olarak izlenebilir.

### 26. Seçimi kaldırırsam eski tarihler silinir mi?

Hayır. Mevcut numara ve tarihler korunur. Faaliyetin takibi sürer. Aynı seçimi tekrar kaydetmek ikinci bir kayıt oluşturmaz.
