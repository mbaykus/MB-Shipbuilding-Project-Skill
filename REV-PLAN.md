# MB Shipbuilding Project Skill · Revizyon planı

**Güncel sürüm** — REV-06C · v1.6.3
**Sıradaki öneri** — REV-07 · v1.7.0 · Günlük proje asistanı
**Karar** — REV-07 kapsamı önerildi. Geliştirme için kullanıcı onayı bekleniyor.

[GitHub sürümleri](https://github.com/mbaykus/mb-shipbuilding-project-skill/releases) · [Değişiklik günlüğü](CHANGELOG.md) · [Rapor dili](skills/mb-shipbuilding-project-skill/references/terminology.md)

Bu plan yazılımın geliştirme sırasını gösterir. Bir teknenin iş programı için [ana faaliyet listesine](skills/mb-shipbuilding-project-skill/references/activities.md) bakın. “Revizyon planını göster” dendiğinde önce güncel sürümü, sıradaki işi ve bekleyen kararı özetleyin. Ayrıntıları istenirse açın.

## REV-07 · Günlük proje asistanı

**Amaç** — Yeni form açmadan sabah öncelikleri görmek, gün içindeki notları doğru kayıtlara bağlamak ve vardiyayı devretmek.

| Kullanıcının sözü | Planlanan davranış | Kabul ölçütü |
|---|---|---|
| Günaydın | Mevcut P0-03 yanıtına ve kayıtlara göre kısa özet | Tüm kritik engeller ve en fazla üç öncelikli iş. Veri yoksa kapsam açıkça belirtilir. |
| Kimden ne bekliyorum? | Açık yazışmalar ve taahhütler | Kayıt kimliği, muhatap ve bilinen termin. Mükerrer takip yok. |
| Önümüzdeki 14 gün | Yaklaşan işler, ön koşullar ve gözden kaçan kayıtlar | Eksik kanıt ile yapılmamış iş ayrılır. Kritik yol varsayılmaz. |
| Bugün yapılanlar… | Doğal dilden birden fazla kayıt taslağı | Tek özet, mükerrer kayıt kontrolü ve yalnızca yetki kapsamında yazma. |
| Bugünü kapatalım | Tamamlananlar, yarına kalanlar ve ilk öncelik | Dosya erişimi yoksa kopyalanabilir devir özeti. |

Kısa görünüm varsayılandır. Kullanıcı isterse standart veya ayrıntılı rapor alır. Takvim, otomatik bildirim ve dış hizmet yetenekleri kullanılan araca bağlıdır. Bu bölüm plan kapsamıdır. Mevcut sürümde kendiliğinden çalışan günlük servis yoktur.

## Sonraki işler

REV-08 ve sonrası için sıra öneridir. Numaralar kapsam onaylanınca kesinleşir. Tarih ve bütçe taahhüdü yoktur. Bir işin buraya yazılması geliştirme izni vermez.

| Aday revizyon | Kapsam | Tamamlandığında kullanıcı ne yapabilir? |
|---|---|---|
| REV-08 | Proje yapılandırması | Genel, gemi tipi, şirket, proje ve kişisel tercihlerin kaynağını görür. Ayar değişikliğini geçmişiyle izler. |
| REV-09 | Projeye özel kilometre taşları | Ana makinenin gemiye alınmasını yalnızca faaliyet olarak izler. Sözleşme ve ödeme bağlarını korur. |
| REV-10 | Modüller ve özel alanlar | Modülleri veri kaybetmeden gizler. Özel alan ekler ve değerleri denetler. |
| REV-11 | İş akışları ve onay matrisi | Resim, üretici, ITP ve NCR için yetkili onay adımlarını tanımlar. |
| REV-12 | Kurulum ve Excel aktarımı | Mevcut formu okuyup çelişkileri görür, kaldığı yerden devam eder ve onaylı farkları uygular. |
| REV-13 | Proje belgelerinin incelenmesi | Sözleşme, şartname ve iş programı farklarını madde ve sayfa referansıyla görür. |
| REV-14 | Şirket şablonları ve kardeş gemiler | Yapılandırmayı aktarır. Önceki teknenin gerçekleşmeleri ve özel kayıtları taşınmaz. |
| REV-15 | İş kırılım yapısı ve kodlama | İş paketi, sistem, mahal, ekipman, maliyet ve sorumluyu ayrı kodlarla ilişkilendirir. Yetkili SFI eşleştirmesi yerelde kalır. |
| REV-16 | Risk kaydı ve erken uyarı | Olasılık, etki, önlem ve kalan riski sorumlu ve terminle izler. |
| REV-17 | Fiziksel ilerleme ve kazanılmış değer | Onaylı ağırlık ve gerçekleşmelerle ilerleme, SPI, CPI ve maliyet tahminini denetler. |
| REV-18 | Kritik yol ve iş programı | Bağımlılıklar, süreler ve takvim yeterliyse kritik yolu, bollukları ve gecikme etkisini hesaplar. |

## Daha sonraki öneriler

Numara verilmemiş işler, mevcut kayıtların olası genişletmeleridir.

| Konu | Mevcut dayanak | Açık geliştirme |
|---|---|---|
| Klas ve bayrak | 03 ve gemi profilleri | Mevzuatın uygulanabilirlik ve yürürlük matrisi |
| Üretici ve satın alma | 04 | Uzun terminli ekipman, imalat ve sevkiyat takibi |
| Sözleşme ve talepler | 12–13 | İhbar süreleri, süre uzatımı, teminat ve talep kayıtları |
| Ağırlık ve stabilite | 02 ve 10 | Ağırlık değişimi, ağırlık merkezi ve onaylı hesap referansları |
| Tank, blok ve mahal | 05–09 | Mahal bazında tamamlanma ve kapatma izinleri |
| Sistem teslimi | 06, 09–11 | Mekanik tamamlama, devreye alma ve sistem devir paketleri |
| Raporlama | Mevcut metin raporları | İsteğe bağlı Excel, PDF, Gantt ve yönetim görünümü |
| Açık kaynak kalitesi | Testler ve katkı rehberi | Otomatik GitHub testleri, örnek proje, güvenlik ve katkı belgeleri |
| Ticari kapsam | Lisanslama rehberi | Eğitim, destek, özel kütüphaneler ve ERP bağlantıları için ayrı hak ve kapsam incelemesi |

## Sürüm geçmişi

| Revizyon | Git etiketi | Teslim edilen kapsam |
|---|---|---|
| REV-00 | v1.0.0 | 14 takip dosyası ve ortak talimatlar |
| REV-01 | v1.1.0 | Proje hafızası ve oturum devri |
| REV-01A | v1.1.1 | Lisanslama, katkı ve emniyet belgeleri |
| REV-02 | v1.2.0 | 17 gemi tipi ve özel profil |
| REV-02A | v1.2.1 | İki dilde kullanım kılavuzu, SSS ve P0–P3 görüşmesi |
| REV-02B | v1.2.2 | Excel başlangıç formu ve örnek tekne |
| REV-03 | v1.3.0 | 81 faaliyet ve aşama incelemesi |
| REV-04 | v1.4.0 | Son havuz ve teslim öncesi inceleme |
| REV-05 | v1.5.0 | Tek dosyalık evrensel sürüm ve ajan girişleri |
| REV-06 | v1.6.0 | Göreve göre yardım |
| REV-06A | v1.6.1 | Meslek, organizasyon, görev ve disiplin ayrımı |
| REV-06B | v1.6.2 | P0-03 profil önceliği ve kapsam tercihleri |
| REV-06C | v1.6.3 | Kalıcı revizyon planı, Türkçe rapor dili ve profil önizlemesi |

## Her revizyonda

1. Önce bu planı ve Git etiketlerini kontrol et. Önceki numaraları değiştirme. Yalnızca onaylanan kapsamı geliştir.
2. Tamamlanan işi geçmişe taşı. Güncel sürüm, sıradaki öneri ve bekleyen kararı birlikte güncelle. Ertelenen işleri koru.
3. VERSION, CHANGELOG, README, ortak talimatlar, kılavuzlar, SSS ve örnekleri eşleştir. Yalnızca gerekirse Excel’i değiştir. Evrensel dosyayı yeniden üret.
4. Testleri çalıştır. Her revizyonu ayrı commit, etiket ve tam ZIP ile kaydet. Birleşik arşive önceki ZIP’leri ve Git geçmişini ekle. GitHub yayımını doğrula.
5. Kullanıcıya sonucu ve sıradaki tek öneriyi bildir. Kapsam onayını ayrı al. Günlük proje sorularında bu planı kendiliğinden gösterme.
