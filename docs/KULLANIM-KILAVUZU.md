# MB Shipbuilding Project Skill · Kullanım kılavuzu

[English](USER-GUIDE.md) · [Sık sorulan sorular](SSS.md) · [Ana sayfa](../README.md)

**REV-09 · v1.9.0** — Excel ile toplu girişi de kapsar. Örnek proje NB-DEMO kurgusaldır. Önce boş bir deneme klasöründe çalışın. Aşağıdaki alıntıları ajana iletebilirsiniz. Dosya değişikliği istemiyorsanız “Yalnızca taslak göster” ekleyin.

[Kurulum](#kurulum) · [P0–P3 giriş](#adım-adım-bilgi-girişi) · [İlk kayıt](#kayıt-örneği) · [Kilometre taşları](#kilometre-taşları) · [Modüller](#modüller) · [Özel alanlar](#özel-alanlar) · [Oturum devri](#oturum-devri)

[Herhangi bir yapay zekâda başlayın](UNIVERSAL.md#türkçe) · [Tek dosya](../MB-Universal.txt)

ChatGPT, Gemini, Claude veya başka bir asistana örnekleri doğrudan yazın. Ön ek gerekmez. Yazma sütunu izinli çalışma klasörü için geçerlidir. Salt okunur sohbetlerde değişiklikler taslak olarak verilir.

## P0-03 · Göreve göre yardım

> Bu projede hangi tarafı temsil ediyorsunuz ve hangi işlerden sorumlusunuz?

Kişisel yardım istediğinizde ajan önce mevcut bilgileri kullanır. Gerekirse yukarıdaki soruyu bir kez sorar. Sohbete veya Form sayfasındaki C7 hücresine tek cümle yazın. Boş bırakırsanız genel yardım devam eder ve özet bu alanı atlanmış sayar. Eski formlar da kullanılabilir.

“Armatör adına makine ve boru işlerini takip ediyorum. Ticari ayrıntıları hariç tut.” Ajan muayene kanıtlarını ve açık testleri öne alır. Fiyat sormaz. Teslimi etkileyen bir bağımlılığı tutar vermeden belirtir. “Ödeme tarihlerini göster ama tutarları gizle” diyerek kapsamı daraltabilirsiniz. `role` tercihlerinizi gösterir. `role reset` bu sohbetteki profili ve kapsam dışı konuları temizler.

“Ben borucuyum. Bugün neyi takip edeyim?” demeniz yeterli. Excel’deki kendi P0-03 yanıtınızı da kullanabilirsiniz. [Görev ve disiplin örnekleri](../skills/mb-shipbuilding-project-skill/references/roles.md) var. Listeden seçim zorunlu değildir. “Hem çarkçıyım hem devreye almayı takip ediyorum” gibi bir ifade de geçerlidir.

Meslek, temsil ettiğiniz taraf, projedeki görevler ve disiplinler ayrı değerlendirilir. Sohbete veya Excel’deki mevcut P0-03 hücresine tek cümle yazabilirsiniz.

- “Gemi inşa mühendisiyim.” Genel yardım alırsınız. Stabilite veya onay görevi varsayılmaz.
- “Gemi inşa mühendisiyim, klas sörveyörüyüm.” Atanmış sörveyler ve açık klas maddeleri öne çıkar.
- “Tersane adına boru donatımı üretim mühendisiyim.” Boru imalatı ve bağımlılıkları öne çıkar. Makine montajı ayrıca eklenmez.
- “Devreye almayı da koordine ediyorum.” Bu görev eklenir. “Artık devreye almayı takip etmiyorum” diyerek çıkarabilirsiniz.

`role` yazarak nasıl anlaşıldığınızı kontrol edin. Düzeltmeler bu sohbette geçerlidir. Önceki tek ifadeli yanıtlar da kullanılabilir.

| Örnek | Sonuç |
|---|---|
| `role` | Şu anki bakış açısını gösterir |
| `role start-upçı` | Bu sohbette test ön koşullarını öne alır |
| `weekly sadece bu raporu planlamacı gözüyle hazırla` | Bir defaya mahsus tarih ve bağımlılıkları öne alır |
| `role reset` | Genel anlatıma döner |

Rol, dosya erişimi veya onay yetkisi vermez. Ortak proje kayıtlarına yazılmaz. Araç değiştirirken kişisel devir özetine rolünüzü eklemesini isteyebilirsiniz.

## Rapor ve ekran dili

“Main engine first start öncesi açık işleri göster” dediğinizde başlık “Ana makinenin ilk çalıştırması öncesi açık işler” olur. “Bu raporu armatöre İngilizce hazırla” diyerek tek raporun dilini değiştirebilirsiniz. [Terimler ve örnek ekran](../skills/mb-shipbuilding-project-skill/references/terminology.md).

`python3 skills/mb-shipbuilding-project-skill/preview.py 08` römorkör önizlemesini Türkçe gösterir. İngilizce için sonuna `--lang en` ekleyin. Özel profil metinleri girildiği biçimde kalır. “Revizyon planını göster” isteği [yazılım sürümlerini](../REV-PLAN.md) özetler.

## Komutlar

“Sırada ne var?” diye başlayabilirsiniz. [81 faaliyet](../skills/mb-shipbuilding-project-skill/references/activities.md) başvuru listesidir. Excel ve adım adım görüşme isteğe bağlıdır. Örnek kimlik, yol ve tarihleri değiştirin. Dosya değişikliği istemiyorsanız “yalnızca taslak” deyin.

| Örnek istek | Ne yapar, ne gösterir? | Nereye yazar? |
|---|---|---|
| `init /veri/templates/nb-tracker ile NB-DEMO kur` | Eksik takip dosyalarını kopyalar | Takip klasörü |
| `profile` | Tipleri veya bilinen tipin önizlemesini gösterir | Yazmaz |
| `profile preview 10 11` | Ro-Ro ve Ro-Pax kontrollerini birleştirir | Yazmaz |
| `profile apply 10 11` | Tam seçimi ilk kod ana profil olacak şekilde kaydeder | 00 ve hafıza |
| `profile custom X-barge` | Özel mavna şablonu oluşturur | profiles/ |
| `log CL-17 madde 4 yorumunu 03’e ekle, sorumlu Tasarım, termin 2027-06-10` | Klas yorumunu kaydeder ve kimliğini verir | 03 ve hafıza |
| `review 2027-06-11 itibarıyla kontrol et` | Gecikme, çelişki ve eksik kanıtları gösterir | Yazmaz |
| `review activities denize indirme sonrası` | Kayda göre sıradaki işleri önerir | Yazmaz |
| `weekly 2027-06-05 ile 2027-06-11 arası` | Haftayı ve varsayılan olarak sonraki 14 günü özetler | Yazmaz |
| `delivery 2027-12-01 itibarıyla` | Teslim engellerini, devir maddelerini ve eksik kanıtları ayırır | Yazmaz |
| `checkpoint elle yaptığım değişiklikleri özetle` | Devir kaydını günceller | Hafıza |
| `resume ana makine teslimatı` | Son kararı ve sıradaki işi gösterir | Yazmaz |

Yazma işlemlerinde tekne doğrulaması ve hafıza ayarları geçerlidir. İsteğe bağlı terminal aracı için depo kökünde `python3 skills/mb-shipbuilding-project-skill/preview.py 10 11` çalıştırın. Salt okunur tablo verir. Özel profil için sonuna `--custom /ozel/X-barge.md` ekleyin.

## Teslim öncesi

“Teslimi ne engelliyor?” demek veya `delivery` yazmak yeterli. Yeni form gerekmez. [İnceleme](../skills/mb-shipbuilding-project-skill/references/pre-delivery.md) yalnızca ilgili kapsamı ele alır. Başarısız test ile ona bağlı NCR aynı sorun olarak gösterilir. Eksik rapor tek başına testin başarısız olduğunu göstermez. İzinleri yetkili kişiler verir.

Aşağıdaki kısayollar isteğe bağlıdır. Hepsi salt okunur. Örneğin `final-painting iskele borda` yalnızca ilgili boya kayıtlarına odaklanır.

| Örnek istek | Ne gösterir? |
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

Sohbette MB-Universal.txt dosyasını ekleyip sorunuzu yazın. Proje dosyalarını yöneten ajanlarda [sürümü](https://github.com/mbaykus/mb-shipbuilding-project-skill/releases) açın ve skills/mb-shipbuilding-project-skill/SKILL.md dosyasını gösterin. Her tekne için özel bir klasöre templates/nb-tracker klasörünü kopyalayın. 00–13 dosyalarını kontrol edin. 00’a tekne bilgilerini girin. Römorkör için `profile preview 08` deneyin. Seçim kesinleşince kaydetmek için `profile apply 08` kullanın. [Profil kataloğu](../skills/mb-shipbuilding-project-skill/vessel-profiles/README.md)

## Adım adım bilgi girişi

Kurulumdan sonra aşağıdaki istemle başlayın. Öncelikler bu kılavuzun önerdiği görüşme sırasıdır. Yazılım bunları otomatik olarak zorunlu kılmaz. Seviyeler veri ihtiyacını gösterir. Uygunsuzluk dereceleri ayrıca değerlendirilir.

- **P0 · Kayıt öncesi zorunlu.** Tekne, klasör ve yazma kapsamı netleşmeden taslakta kalın. P0-03 kişiselleştirmede önceliklidir. Boş kalması genel yardımı engellemez.
- **P1 · İlgili karar öncesi zorunlu.** Örneğin ödeme dayanağı yoksa ödeme koşulunu doğrulanmış saymayın. Diğer işlere devam edin.
- **P2 · İşleme bağlı zorunlu.** Örneğin gecikme için termin, maliyet toplamı için para birimi gerekir.
- **P3 · İsteğe bağlı.** Dil ve görünüm tercihlerini sonra değiştirebilirsiniz.

> Taslak modunda başla. Aşağıdaki tabloyu kullan. Sadece izin verilen kaynakları oku. Doğrulanmış bilgileri kaynaklarıyla bir kez göster. Mevcut P0-03 yanıtımı kullan. Gerekirse bir kez sor. İlgisiz başlıkları atla ve her mesajda yalnızca ilgili bir eksik bilgiyi sor. Bir örnek ver ve bilgi eksik kalırsa neyin yapılamayacağını açıkla. Örnek değerleri kaydetme. “Bilmiyorum” için TBD yaz, “geç” dediğim soruyu beklemede tut, N/A için gerekçe al. Tekne, klasör veya yazma kapsamı eksikse dosyaya yazma. Bağımsız taslaklara devam et. Her kilometre taşını ve ödeme etkisini ayrı ayrı sor. Her seviye sonunda yanıtları, kanıtları ve eksikleri özetle. Sonunda dosya bazında değişiklik taslağını göster. Yalnızca “kaydet” dediğimde izin verdiğim değişiklikleri uygula. Sadece taslak izni verdiysem kapsamı değiştirene kadar yazma.

Ajan kılavuzu okuyamıyorsa tabloyu da isteme ekleyin. 03 örneğini işin takip edildiği dosyayla değiştirin.

| Seviye | Tek seferde bir soru | Örnek yanıt | Hedef | Eksik kalırsa |
|---|---|---|---|---|
| P0 | Tekne numarası nedir? | NB-DEMO | 00 | Yanlış tekneye yazma |
| P0 | Çalışma klasörü hangisi? | NB-DEMO/nb-tracker | Oturum / Session | Ana şablonun değişmesi |
| P0 | Bu projede hangi tarafı temsil ediyorsunuz ve hangi işlerden sorumlusunuz? | Armatör adına makine ve boru işlerini takip ediyorum. Fiyatları gösterme. | Oturum | Genel yardım |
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

**Elle düzenleme** için çalışma kopyasında 01’e olay başına bir satır girin. Baseline onaylı ilk tarih, Forecast güncel tahmin, Actual gerçekleşen tarihtir. Değişiklikleri History bölümüne yazın. Tekneye özel seçimler 01 içindeki isteğe bağlı **Proje seçimleri** tablosunda saklanır. Eski dosyanızda bu bölüm yoksa ilk yetkili kayıtta yalnızca bu tablo eklenir. Seçim satırları ayrıca iş olarak sayılmaz.

| Komut | Örnek istek | Sonuç |
|---|---|---|
| `milestones` | Bu teknenin kilometre taşlarını göster. | Bağlayıcı ve projeye özel olayları, tarihleri ve sapmaları gösterir. |
| `milestones preview` | Gemiye alınmayı faaliyet olarak izlemenin etkisini göster. | Mevcut ve önerilen takibi tek tabloda karşılaştırır. |
| `milestones impact` | MS-0003 hangi ödemeye ve sonraki işlere bağlı? | İlgili maddeleri, kayıtları ve eksik kanıtları listeler. |
| `milestones apply` | Önizlemedeki uygun üç seçimi kaydet. | Yetki ve güncel kaynaklar doğrulanırsa yalnızca belirtilen seçimleri işler. |
| `milestones history` | MS-0003 daha önce nasıl izleniyordu? | Önceki seçimleri, gerekçeyi ve kaynağı gösterir. |

Yalnızca `milestones apply` kayıt yapabilir. Dosya erişimi yoksa kopyalanabilir taslak alınır. “Bu raporda yalnızca FAT göster” isteği proje seçimini değiştirmez.

**Kurgusal kontrol** — SYS-0007 gemiye alınma kaydı olsun. Kontroller uygunsa seçim satırı `SYS-0007 | Ana makinenin gemiye alınması | Activity | N/A | Karar K-04, program R3` olabilir. Önceden MS-0003 varsa N/A yerine o numara korunur. Ödeme eki madde 5 bu olayı taksite bağlıyorsa faaliyet olarak tek başına izleme engellenir. Ödeme eki görülemiyorsa karar bekler. Tekrar kilometre taşı yapmak için aynı olayın önizlemesini isteyin. Eski kimlik yeniden kullanılır.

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
| `weekly` | Dönem raporu ve varsayılan olarak 14 günlük görünüm verir |
| `delivery` | Teslim engellerini ve eksik kanıtları listeler |
| `checkpoint` | Yalnızca proje hafızasına devir kaydı yazar |
| `resume` | Önceki durumu kayıtlarla karşılaştırarak özetler |

> 2027-06-05 ile 2027-06-11 arasındaki haftayı özetle. Önümüzdeki 14 günün işlerini kimlik, sorumlu ve terminle göster. Geçmiş yoksa dönem değişimini bilinmiyor olarak işaretle.

Elle düzenleme sonrasında `checkpoint` çalıştırın. Yeni oturumda aynı klasörde `resume` kullanın. Tekne numarasını ve sonraki işi doğrulayın. Uygulamayı kapatmak otomatik kayıt başlatmaz. Geri alma için önceden oluşturduğunuz özel yedekle karşılaştırın. Kayıt düzeltmelerini geçmişi koruyarak yapın.

[SSS ve sorun giderme](SSS.md) · [Emniyet ve sorumluluk](../DISCLAIMER.md)

## Haftalık plan

[Boş planı](../templates/weekly/HAFTALIK-PLAN.md) teknenin özel `nb-tracker/` klasörüne **bir kez** kopyalayın ve üstteki tekne bilgisini doldurun. Alternatif olarak “Bu tekne için haftalık planı oluştur ve kaydet” deyin. Tek dosyada her hafta için yeni satırlar kullanılır. Günlük dosya açılmaz. Sohbette dosya yazma izni yoksa taslak satırları kendi kopyanıza ekleyin. Sonraki oturumda güncel dosyayı paylaşın.

### İlk hafta örneği

1. “2027-06-07 haftasına makine dairesinde 10 boru devresi basınç testi ekle. Sorumlu boru ekibi, termin 11 Haziran. Haftalık plana kaydet.”
2. “9 Haziran saha notuna göre WP-0001 için bu hafta toplam 6 devre test edildi. Yalnızca planı güncelle ve kaydet.”
3. “10 Haziran tarihli saha notunda 2 devre daha test edildi. Plana işle ve kalanı göster.”

| Hafta başı | İş no | İş ve mahal | Sorumlu | Termin | Plan | Gerçekleşen | Durum | Sonraki iş | Kaynak |
|---|---|---|---|---|---|---|---|---|---|
| 2027-06-07 | WP-0001 | Makine dairesi basınç testleri | Boru ekibi | 2027-06-11 | 10 devre | 8 devre | In progress | 2 devreyi test et | 9 ve 10 Haziran saha notları |

“Kalanı 14 Haziran haftasına devret ve kaydet” derseniz aynı numarayla yeni satır açılır. Önceki hafta 8 olarak kalır. Yeni hedef 2 devredir. Gerçekleşen henüz bilinmiyor. İlk termin korunur. Testin yapılması kabul edildiği anlamına gelmez.

Elle girişte hafta başlangıcı, iş numarası ve işi yazın. Bilinmeyenleri TBD bırakın. Değişiklikleri Geçmiş tablosunda kaynakla izleyin. Dosyayı yükleyip “Bu haftanın planıyla gerçekleşeni karşılaştır” deyin. Tekne ve kayıtlar eşleşmeden aktarım yapılmaz.

### Komutlar ve örnekler

İlk iki satırda açıkça kaydetme isteği ve yazma yetkisi varsa plan güncellenir. Diğer sorgular salt okunurdur. Gün sonu devrinin ayrıca kaydedilmesi istenebilir.

| Komut | Söylemeniz yeterli | Sonuç |
|---|---|---|
| `weekly-plan` | Bu haftaya iki tank boya kontrolü ekle ve kaydet. | Haftalık hedef, gerçekleşme, kalan iş ve engeller |
| `daily-update` | WP-0001 için bugün 2 devre daha test edildi. | İlgili satırları tek taslakta gösterir |
| `daily` | Günaydın, ben boru işlerine bakıyorum. | Kritik engeller ve en fazla üç öncelikli iş |
| `today` | Bugün hangi testler var? | Bugünkü işler ve ayrı gecikme uyarıları |
| `tomorrow` | Yarınki ilk çalıştırma için bugün ne lazım? | Yarınki işler ve belgelenmiş ön koşullar |
| `overdue` | Termini geçen işleri göster. | Açık işlerin kaç gün geciktiği |
| `waiting` | Kimden ne bekliyorum? | Muhatap, beklenen cevap, termin ve kayıt |
| `follow-up` | Tersaneye program için hatırlatma taslağı hazırla. | Takip tarihi ve gönderilmemiş taslak |
| `blockers` | Denize inişi ne engelliyor? | Belgeli engeller ve bağlı işler |
| `lookahead 14` | Bugünden itibaren 14 günü göster. | Bugün ve sonraki 13 gün, tarihsiz işler ayrı |
| `missing` | Son havuz boya kontrollerinde hangi belgeler eksik? | Kapsama göre eksik kanıtlar ve doğrulanmış bulgular |
| `my-tasks` | Bana atanmış işler hangileri? | Atamalar ve göreve uygun öneriler ayrı |
| `end-day` | Bugünü kapatalım. | Tamamlananlar, yeni sorunlar, devredenler ve yarının ilk işi |
| `weekly` | Haftalık raporu hazırla. | Plan ve gerçekleşme farklarıyla dönem raporu |

Kısa görünüm varsayılandır. “Standart” ile bekleyen cevapları, “ayrıntılı” ile kaynak ve bağımlılıkları da görün. Örneğin “İskele 2 balast tankının boya kontrolü olumsuz. Yarın tekrar bakacağız.” İlk muayene korunur, tekrar kontrol ayrı bir deneme olarak önerilir. Kendiliğinden NCR açılmaz.

## Ayarlar

Form doldurmadan başlayın. “Armatör adına boru işlerini izliyorum. Cumartesi yarım gün çalışıyoruz. Haftalık rapor İngilizce olsun.” Bu cümle görev odağını ve çalışma tercihini bildirir. Ortak ayarları kalıcı yapmak için “Cumartesiyi yarım gün ve haftalık rapor dilini İngilizce olarak proje ayarlarına kaydet” deyin. Diğer günler hakkında varsayım yapılmaz.

| Komut | Örnek | Beklenen sonuç |
|---|---|---|
| `settings` | Ayarlarımı kaynaklarıyla göster. | Geçerli değerleri gösterir. İsterseniz kopyalanabilir özet verir. |
| `settings project` | Teknenin ortak ayarları neler? | Kişisel tercihler hariç proje görünümünü verir. |
| `settings personal` | Bu sohbette hangi tercihlerim geçerli? | Size özel tercihleri ve sürelerini gösterir. |
| `settings explain` | Haftalık rapor neden İngilizce? | Geçerli dilin kaynağını açıklar. |
| `settings history` | Bu ay rapor günü değişti mi? | Tarih, kaynak ve önceki değerleri listeler. |
| `settings update` | İleriye dönük takibi bu proje için 21 gün olarak kaydet. | Yetki varsa sonraki raporlarda 21 günlük dönem kullanır. |
| `settings reset` | Projenin haftalık dil tercihini sıfırla ve kaydet. | Yalnız o tercihi kaldırır ve devralınan dili gösterir. |
| `settings undo` | Projedeki SET-0002 işlemini geri al ve kaydet. | Sonraki düzenlemelerle çakışmıyorsa eski ayarı yeni işlemle geri getirir. |

İlk beş komut kayıt yapmaz. Diğer üçünde proje dosyasına yazmak için açık kayıt isteği ve yetki gerekir. İlk kayıtta [boş şablondan](../templates/settings/PROJECT-SETTINGS.md) özel `nb-tracker/PROJECT-SETTINGS.md` oluşturulur. Dosya erişimi olmayan sohbette değişiklik taslağını kendi kopyanıza aktarın. Bir sonraki oturumda güncel kopyayı paylaşın.

### Bir raporu Türkçe hazırlamak

Şirketin genel dili Türkçe, teknenin haftalık rapor dili İngilizce olsun. “Yalnızca bu raporu Türkçe ver” dediğinizde o çıktı Türkçe olur. Bir sonraki haftalık rapor İngilizce hazırlanır. “Bu sohbet boyunca kısa yanıt ver” tercihi oturum bitince sona erer.

Öncelik sırası genelden özele doğru genel ayarlar, gemi tipi, şirket, proje ve kişisel görünümdür. Tek seferlik talepler yalnızca ilgili çıktıya uygulanır. Kişisel görünüm ortak teslim şartlarını değiştirmez. Rol ve kapsam dışı konular sohbette kalır. Özel depolama yoksa kişisel tercihlerinizi kopyalanabilir özet olarak isteyin.

Örnek proje kaydında `weekly_language` değeri `en` ve `lookahead_days` değeri `21` olabilir. 1 Haziran başlangıçlı görünüm 21 Haziran dahil sürer. `lookahead 14` yalnızca o sorguda 14 Haziran dahil gösterir. Rapor günü seçimi otomatik gönderim başlatmaz.
