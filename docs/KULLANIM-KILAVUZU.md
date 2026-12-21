# MB Shipbuilding Project Skill · Kullanım kılavuzu

[English](USER-GUIDE.md) · [Sık sorulan sorular](SSS.md) · [Ana sayfa](../README.md)

**REV-04 · v1.4.0** — Excel ile toplu girişi de kapsar. Örnek proje NB-DEMO kurgusaldır. Önce boş bir deneme klasöründe çalışın. Aşağıdaki alıntıları ajana iletebilirsiniz. Dosya değişikliği istemiyorsanız “Yalnızca taslak göster” ekleyin.

[Kurulum](#kurulum) · [P0–P3 giriş](#adım-adım-bilgi-girişi) · [İlk kayıt](#kayıt-örneği) · [Kilometre taşları](#kilometre-taşları) · [Modüller](#modüller) · [Özel alanlar](#özel-alanlar) · [Oturum devri](#oturum-devri)

## Komutlar

“Sırada ne var?” diye başlayabilirsiniz. [81 faaliyet](../skills/mb-shipbuilding-project-skill/references/activities.md) başvuru listesidir. Excel ve adım adım görüşme isteğe bağlıdır. Claude Code’da örneğin `/mb-shipbuilding-project-skill review activities` yazın. Aşağıdaki her örneğin başına aynı beceri adını ekleyin. Diğer editörlerde doğal dille isteyebilirsiniz. Örnek kimlik, yol ve tarihleri değiştirin. Dosya değişikliği istemiyorsanız “yalnızca taslak” deyin.

| Beceri adından sonra yazılacak örnek | Ne yapar, ne gösterir? | Nereye yazar? |
|---|---|---|
| `init /veri/templates/nb-tracker ile NB-DEMO kur` | Eksik takip dosyalarını kopyalar | Takip klasörü |
| `profile` | Tipleri veya bilinen tipin önizlemesini gösterir | Yazmaz |
| `profile preview 10 11` | Ro-Ro ve Ro-Pax kontrollerini birleştirir | Yazmaz |
| `profile apply 10 11` | Tam seçimi ilk kod ana profil olacak şekilde kaydeder | 00 ve hafıza |
| `profile custom X-barge` | Özel mavna şablonu oluşturur | profiles/ |
| `log CL-17 madde 4 yorumunu 03’e ekle, sorumlu Tasarım, termin 2027-06-10` | Klas yorumunu kaydeder ve kimliğini verir | 03 ve hafıza |
| `review 2027-06-11 itibarıyla kontrol et` | Gecikme, çelişki ve eksik kanıtları gösterir | Yazmaz |
| `review activities denize indirme sonrası` | Kayda göre sıradaki işleri önerir | Yazmaz |
| `weekly 2027-06-05 ile 2027-06-11 arası` | Haftayı ve sonraki 14 günü özetler | Yazmaz |
| `delivery 2027-12-01 itibarıyla` | Teslim engellerini, devir maddelerini ve eksik kanıtları ayırır | Yazmaz |
| `checkpoint elle yaptığım değişiklikleri özetle` | Devir kaydını günceller | Hafıza |
| `resume ana makine teslimatı` | Son kararı ve sıradaki işi gösterir | Yazmaz |

Yazma işlemlerinde tekne doğrulaması ve hafıza ayarları geçerlidir. İsteğe bağlı terminal aracı için depo kökünde `python3 skills/mb-shipbuilding-project-skill/preview.py 10 11` çalıştırın. Salt okunur tablo verir. Özel profil için sonuna `--custom /ozel/X-barge.md` ekleyin.

## Teslim öncesi

“Teslimi ne engelliyor?” demek veya `/mb-shipbuilding-project-skill delivery` yazmak yeterli. Yeni form gerekmez. [İnceleme](../skills/mb-shipbuilding-project-skill/references/pre-delivery.md) yalnızca ilgili kapsamı ele alır. Başarısız test ile ona bağlı NCR aynı sorun olarak gösterilir. Eksik rapor tek başına testin başarısız olduğunu göstermez. İzinleri yetkili kişiler verir.

Aşağıdaki kısayollar isteğe bağlıdır. Hepsi salt okunur. Örneğin `/mb-shipbuilding-project-skill final-painting iskele borda` yalnızca ilgili boya kayıtlarına odaklanır.

| Beceri adından sonra örnek | Ne gösterir? |
|---|---|
| `pre-delivery 2027-12-01 itibarıyla` | delivery ile aynı inceleme, teslim engelleri ve sıradaki işler |
| `final-docking tecrübeden önce` | Havuz rezervasyonu ve plan sırasının dayanaklarla uyumu |
| `docking-checklist yalnız açık işler` | Eksik havuz işleri ve muayene çağrıları |
| `underwater-inspection kıç bölge` | Şaft keçesi ve pervane bulgularının kanıtları |
| `final-painting iskele borda` | Boya ölçümleri ve suya indirme aralığının şartnameye göre durumu |
| `undocking-review açık bekleme noktaları` | Eksik çıkış izinleri ve ilgili su üstü kontrolleri |
| `cosmetic-review personel kamaraları` | Hasar, temizlik ve kabul eksikleri |

Örnek istek — “Son havuz planlanmadı. Hangi kanıt eksik?” Ajan önce sözleşmeyi ve varsa kabul edilmiş alternatif muayeneyi inceler. Takvimde havuz görünmemesi tek başına muafiyet sağlamaz.

## Excel ile hızlı giriş

Her tekneye ayrı bir [boş form](../templates/intake/MB-Form.xlsx) indirin. [Kurgusal örneği](../templates/intake/MB-Ornek.xlsx) rehber olarak kullanın. Form sayfasında C’ye yanıt, D’ye durum, E’ye dayanak veya gerekçe girin. Yanıt verdiğinizde Bildirildi seçin. Olaylar sayfasında faaliyet, kilometre taşı ve ödeme bağını ayrı belirtin. Başlangıç özeti yalnızca 20 soruyu sayar.

Dosyayı tekne numarasıyla kaydedin ve Excel okuyabilen yetkili özel oturuma yükleyin. “Formu incele, çelişkileri göster, P0’dan başlayarak sadece eksik bilgileri tek tek sor. Kaydetmeden önce taslağı göster.” Excel desteği yoksa Form ve Olaylar tablolarını metin olarak yapıştırın. Dolu formu açık GitHub deposuna yüklemeyin.

## Kurulum

1. [Sürüm paketini](https://github.com/mbaykus/mb-shipbuilding-project-skill/releases) açın. İçindeki `skills/mb-shipbuilding-project-skill` klasörünü tüm içeriğiyle kullanıcı dizininizdeki `.claude/skills/` altına kopyalayın. [Terminal ile kurulum](../README.md#install-in-claude-code) da mümkündür.
2. Açık depodan ayrı bir NB-DEMO klasörü oluşturun. `templates/nb-tracker` klasörünü buraya kopyalayın. `NB-DEMO/nb-tracker` içinde 00–13 numaralı 14 dosya görmelisiniz. Her tekneye ayrı klasör ayırın.
3. NB-DEMO içinde Claude Code’u açın. Diğer editörlerde [SKILL.md](../skills/mb-shipbuilding-project-skill/SKILL.md) dosyasını proje talimatı olarak tanıtın ve beceri klasörünü erişilebilir tutun.
4. [00 proje tanımında](../templates/nb-tracker/00-project-charter.md) tekne numarası, tip, yetkili kişiler, sözleşme dayanağı ve zaman dilimini girin. Bilinmeyen bilgiye TBD, uygulanmayana N/A yazın. Belge numarası, revizyon ve sayfa ya da maddeyi kaydedin.

Klasörü elle kopyalamadıysanız aşağıdaki ilk satırda gerçek şablon yolunu kullanın. Kopyaladıysanız ilk satırı atlayın. Diğer satırları sırayla çalıştırın.

```text
/mb-shipbuilding-project-skill init /tam/yol/templates/nb-tracker kaynağından NB-DEMO için kurulum yap.
/mb-shipbuilding-project-skill review
/mb-shipbuilding-project-skill profile preview 08
```

08 römorkör profilidir. Önizleme altı aday kontrol gösterir. Tekne tipini doğruladıktan sonra `profile apply 08` seçimi 00’a kaydeder. Örneğin `profile apply 10 11` her iki profili birlikte seçer. İlk kod ana profildir. Her uygulamada tam listeyi verin. [Profil kataloğu](../skills/mb-shipbuilding-project-skill/vessel-profiles/README.md) içindeki her kontrolün uygulanabilirliğini ayrıca doğrulayın.

## Adım adım bilgi girişi

Kurulumdan sonra aşağıdaki istemle başlayın. Öncelikler bu kılavuzun önerdiği görüşme sırasıdır. Yazılım bunları otomatik olarak zorunlu kılmaz. Seviyeler veri ihtiyacını gösterir. Uygunsuzluk dereceleri ayrıca değerlendirilir.

- **P0 · Kayıt öncesi zorunlu.** Tekne, klasör, rol ve yazma kapsamı netleşmeden taslakta kalın.
- **P1 · İlgili karar öncesi zorunlu.** Örneğin ödeme dayanağı yoksa ödeme koşulunu doğrulanmış saymayın. Diğer işlere devam edin.
- **P2 · İşleme bağlı zorunlu.** Örneğin gecikme için termin, maliyet toplamı için para birimi gerekir.
- **P3 · İsteğe bağlı.** Dil ve görünüm tercihlerini sonra değiştirebilirsiniz.

> Taslak modunda başla. Aşağıdaki tabloyu kullan. Sadece izin verilen kaynakları oku. Doğrulanmış bilgileri kaynaklarıyla bir kez göster. P0’dan başlayarak her mesajda yalnızca bir eksik bilgiyi sor ve yanıtımı bekle. Bir örnek ver ve bilgi eksik kalırsa neyin yapılamayacağını açıkla. Örnek değerleri kaydetme. “Bilmiyorum” için TBD yaz, “geç” dediğim soruyu beklemede tut, N/A için gerekçe al. P0 eksikse dosyaya yazma. Bağımsız taslaklara devam et. Her kilometre taşını ve ödeme etkisini ayrı ayrı sor. Her seviye sonunda yanıtları, kanıtları ve eksikleri özetle. Sonunda dosya bazında değişiklik taslağını göster. Yalnızca “kaydet” dediğimde izin verdiğim değişiklikleri uygula. Sadece taslak izni verdiysem kapsamı değiştirene kadar yazma.

Ajan kılavuzu okuyamıyorsa tabloyu da isteme ekleyin. 03 örneğini işin takip edildiği dosyayla değiştirin.

| Seviye | Tek seferde bir soru | Örnek yanıt | Hedef | Eksik kalırsa |
|---|---|---|---|---|
| P0 | Tekne numarası nedir? | NB-DEMO | 00 | Yanlış tekneye yazma |
| P0 | Çalışma klasörü hangisi? | NB-DEMO/nb-tracker | Oturum / Session | Ana şablonun değişmesi |
| P0 | Hangi roldesiniz? | Armatör temsilcisi / Owner rep. | 00 | Yetki belirsizliği |
| P0 | Hangi dosyalarda değişiklik yapılabilir? | Yalnız taslak / Draft only | Oturum / Session | Yetkisiz değişiklik |
| P1 | Gemi tipi nedir? | ASD tug | 00 | Yanlış profil |
| P1 | Hangi sözleşme revizyonu geçerli? | C-01 Rev B §8 | 00 | Yükümlülük belirsiz |
| P1 | Hangi teknik şartname geçerli? | TS-01 Rev C | 00 | Kapsam belirsiz |
| P1 | Bayrak devleti hangisi? | Türkiye | 00 | Bayrak incelemesi eksik |
| P1 | Klas kuruluşu hangisi? | Türk Loydu | 00 | Klas incelemesi eksik |
| P1 | Onaylı teslim tarihi nedir? | 2027-12-15 | 00, 01 | Teslim sapması hesaplanamaz |
| P1 | Hangi iş programı onaylı? | PLN-01 Rev 2 | 00, 01 | Baz tarihler belirsiz |
| P1 | Kilometre taşını kim kabul eder? | Armatör PM / Owner PM | 00 | Kapanış bekler |
| P1 | Ödeme hangi olaya bağlı? | FAT, C-01 §8.2 | 01, 12 | Ödeme etkisi bilinmez |
| P2 | Bu işin sorumlusu kim? | Tasarım / Design | 03 | Takip sahibi eksik |
| P2 | Son tarih nedir? | 2027-06-10 | 03 | Gecikme bilinmez |
| P2 | Hangi belge kanıt sağlar? | CL-17 Rev A §4 | 03 | Doğrulama eksik |
| P2 | Hangi saat dilimini kullanalım? | Europe/Istanbul | 00 | Rapor kesimi belirsiz |
| P2 | Bütçe hangi para biriminde? | EUR | 00, 12 | Toplam alınamaz |
| P3 | Rapor dili ne olsun? | Türkçe / Turkish | Oturum / Session | Dil tercihi açık |
| P3 | Raporda hangi bölümler görünsün? | QA, Engineering | Oturum / Session | Filtre belirtilmedi |

**Örnek görüşme**

- Ajan — Ana makinenin gemiye alınması bir kilometre taşı mı?
- Kullanıcı — Hayır, üretim faaliyeti olarak kalsın.
- Ajan — Sözleşmede bu olaya bağlı bir ödeme var mı?
- Kullanıcı — Bilmiyorum.
- Ajan — Ödeme kontrolünü beklemede tutuyorum. Ödeme planının belge numarası nedir?

Takip için her soruyu ayrı satırda saklayın. Örneğin `P1 | Ödeme koşulu | TBD | Plan eksik | Ticari ekip | Beklemede`. Sonraki oturumda bu listeyi verip ilk eksikten devam etmesini isteyin.

## Kayıt örneği

> NB-DEMO için 03’e klas yorumu ekle. CL-17 Rev A madde 4, ana makine temel resminin revizyonunu istiyor. Sorumlu Tasarım, son tarih 2027-06-10. Kabul belgesi yok.

Boş tabloda ilk kayıt TQ-0001 olur. Dolu tabloda ajanın verdiği kimliği kullanın. Ardından şunu deneyin.

> 2027-06-11 itibarıyla açık klas yorumlarını, sorumluları ve gecikme günlerini göster. Dosyaları değiştirme.

Yorum hâlâ açıksa bir gün gecikmiştir. Yanıt gönderildiğinde cevabı kaydedin. Kapatmak için yetkili kabul kanıtını ekleyin. Aynı olayın çizim ve muayene kayıtlarını Related IDs ile bağlayın.

## Kilometre taşları

> Bu projede ana makinenin gemiye alınmasını milestone olarak takip etme. Ana makine FAT, tersaneye teslim ve ilk çalıştırma tarihlerini kilometre taşı olarak takip et. Önce sözleşme ve ödeme planıyla çelişen noktaları göster. Henüz dosya değiştirme.

[01 kilometre taşları](../templates/nb-tracker/01-milestones.md) için aşağıdaki taslağı bekleyin. FAT, fabrika kabul testidir. Tarihleri onaylı programdan alın.

| Olay | Nerede takip edilir? | Örnek kanıt |
|---|---|---|
| Ana makine FAT | 01 ve 04 | İmzalı FAT raporu |
| Tersaneye teslim | 01 ve 04 | Mal kabul tutanağı |
| Gemiye alınma | 06 içinde faaliyet | Yerleştirme kaydı |
| İlk çalıştırma | 01 ve 10 | İmzalı test protokolü |

Sözleşmede gemiye alınma bir ödeme koşuluysa yükümlülüğü koruyun. Belge yoksa çelişki kontrolü tamamlanmamıştır. Var olan onaylı tarihi silmeyin. Yeni bir deneme projesinde kapsam doğrulandıktan sonra şu isteği kullanın.

> 01’e yalnızca üç seçili kilometre taşını ekle. 06’da gemiye alınma faaliyetini koru. Bilinmeyen tarihleri TBD bırak. Mükerrer kayıt açma. Değişen satırları göster.

**Elle düzenleme** için çalışma kopyasında 01’e olay başına bir satır girin. Baseline onaylı ilk tarih, Forecast güncel tahmin, Actual gerçekleşen tarihtir. Değişiklikleri History bölümüne yazın. Projeler arasında kalıcı açma ve kapatma anahtarı henüz yoktur.

## Modüller

**Armatör saha temsilcisi için örnek**

> Armatörün saha temsilcisiyim. Bu haftalık raporda bütçe ve satın alma ayrıntılarını dışarıda bırak. Kalite, mühendislik, üretim ve devreye alma konularını göster. Teslimi etkileyen engelleri fiyat vermeden özetle. Dosyaları değiştirme.

Raporu kontrol edin. 12’deki tutarlar ve 04’teki sipariş ayrıntıları görünmemeli. Örneğin geciken pompanın test tarihine etkisi fiyat belirtilmeden gösterilebilir.

**Yeniden dahil etmek için**

> Bu rapora satın alma terminlerini yeniden ekle. Bütçe tutarlarını gizli tut.

Bu sürümde seçim rapora özeldir. Kalıcı modül kapatma planlanıyor. “Bütçe ve satın alma modüllerini kapat” ifadesini bugün rapor kapsamıyla sınırlayın. 04 ve 12’yi silmeyin. Filtre dosya erişimini engellemez. Yetkisiz içeriği ajanla paylaşmayın.

## Özel alanlar

> Satın alma takibine menşe ülke, Incoterms teslim kuralı ve gümrük durumu eklemek istiyorum. Gümrük değerleri Bekliyor, İşlemde ve Tamamlandı olsun. PO kimliğiyle bağlı bir ek tablo tasarla. Ana tabloyu değiştirme.

[04 satın alma](../templates/nb-tracker/04-procurement-makers.md) dosyasının çalışma kopyasında ayrı bir başlık altında aşağıdaki örneği kullanın. PO-0025’i gerçek bir kayıtla değiştirin.

| PO ID | Menşe ülke | Incoterms kuralı, yer ve sürüm | Gümrük durumu | Kanıt |
|---|---|---|---|---|
| PO-0025 | TBD | TBD | Bekliyor | TBD |

Elle ekleyebilir veya “Bu ek tabloyu 04’e kaydet, mevcut satırları koru” diyebilirsiniz. Bir siparişte çok sayıda kalem varsa satır numarasını da anahtara ekleyin. Sözleşmedeki teslim yerini tahmin etmeyin.

> Ek tablodaki PO kimliklerini ana kayıtlarla karşılaştır. İzin verilen üç değer dışındaki gümrük durumlarını listele. Düzeltme yapma.

Metin, tarih, sayı, yüzde, para birimi ve belge bağlantıları bu yöntemle tutulabilir. Markdown otomatik açılır liste veya veri tipi denetimi sağlamaz. Özel alan yönetimi planlanıyor.

## Oturum devri

| İstem | Ne yapar? |
|---|---|
| `init` | Eksik şablonları kopyalar |
| `profile preview` / `profile apply` | Önizler / seçimi kaydeder |
| `log` | İstenen kaydı ekler veya günceller |
| `review` | Eksik kanıt ve gecikmeleri okur |
| `weekly` | Dönem raporu ve 14 günlük görünüm verir |
| `delivery` | Teslim engellerini ve eksik kanıtları listeler |
| `checkpoint` | Yalnızca proje hafızasına devir kaydı yazar |
| `resume` | Önceki durumu kayıtlarla karşılaştırarak özetler |

> 2027-06-05 ile 2027-06-11 arasındaki haftayı özetle. Önümüzdeki 14 günün işlerini kimlik, sorumlu ve terminle göster. Geçmiş yoksa dönem değişimini bilinmiyor olarak işaretle.

Elle düzenleme sonrasında `/mb-shipbuilding-project-skill checkpoint` çalıştırın. Yeni oturumda aynı klasörde `/mb-shipbuilding-project-skill resume` kullanın. Tekne numarasını ve sonraki işi doğrulayın. Uygulamayı kapatmak otomatik kayıt başlatmaz. Geri alma için önceden oluşturduğunuz özel yedekle karşılaştırın. Kayıt düzeltmelerini geçmişi koruyarak yapın.

[SSS ve sorun giderme](SSS.md) · [Emniyet ve sorumluluk](../DISCLAIMER.md)
