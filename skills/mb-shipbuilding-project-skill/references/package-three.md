# Package 3 / Paket 3

## Tanks, blocks and spaces / Tank, blok ve mahal

`mb spaces` — “What prevents closing TK-01 and B12?” Reuse the authorized hull registers. Lead with open NCRs, holds, missing releases, unresolved IDs and owners. Compare the location with the applicable drawings, ITP, production scope and approval matrix. Check weld/NDT records, penetration and leak tests, coating repairs, outfitting, cleanliness and final inspection where required. Treat a reopened boundary as a fresh review. Keep former permits in history.

`mb spaces` — “TK-01 ve B12’nin kapatılmasını ne engelliyor?” Teknenin izinli kayıtlarını kullan. Açık NCR, bekleme noktası, eksik izin, çözülemeyen bağlantı ve sorumluları öne al. Mahali geçerli resim, ITP, üretim kapsamı ve onay matrisiyle karşılaştır. Gerekli kaynak ve NDT kayıtlarını, geçişleri, sızdırmazlık deneylerini, boya tamirini, teçhizatı, temizliği ve son muayeneyi incele. Yeniden açılan mahali tekrar değerlendir. Önceki izinleri geçmişte koru.

`python3 tools/completion.py spaces path/to/nb-tracker "NB-DEMO" 2028-03-02 TK-01 B12`

Use the exact charter hull and yard. In 09 mark one final inspection per location with Space ID, Space type, Closure permit and Permit state. Example values are TK-01, Tank, CP-07 and Issued. Related IDs might contain `WLD-0001, COT-0001, ITP-0002`. Use exact IDs separated by commas or semicolons. The helper reads 05–09 and 11. It includes direct links and NCRs matching Location or referring back to selected IDs. A count of closed rows with populated fields measures record coverage only. Check free text, permits, dates, exclusions and unlinked work manually. The helper cannot issue permits or authorize entry or closure.

00 kaydındaki tekne ve tersane değerini aynen kullanın. 09’da mahal başına bir son muayene satırına mahal kodu, türü, kapatma izin referansı ve durumunu girin. Örnek değerler TK-01, Tank, CP-07 ve Issued. Related IDs alanına `WLD-0001, COT-0001, ITP-0002` gibi tam kimlikleri virgülle veya noktalı virgülle ayırarak yazın. Araç 05–09 ve 11’i okur. Doğrudan bağlantıları, mahal koduyla eşleşen veya seçili kayıtlara atıf yapan NCR’ları gösterir. Alanları dolu kapalı satır sayısı yalnız kayıt kapsamını gösterir. Serbest metni, izinleri, tarihleri, istisnaları ve bağlantısız işleri ayrıca inceleyin. Araç izin vermez, giriş veya kapatma yetkisi oluşturmaz.

Apply choices.md throughout Package 3. Skip questions for clear requests. Offer unresolved scopes together with multiple selection, Other / Your note and a text fallback like A+C. For older records, show an evidence draft with gaps. Never require a new form. A selection cannot grant approval.

Paket 3 boyunca choices.md kurallarını uygula. Açık isteği tekrar sorma. Belirsiz kapsamları tek seferde çoklu seçim, Diğer / Notunuz ve A+C gibi metin seçeneğiyle sun. Eski kayıtlarda eksikleri gösteren kanıt taslağı hazırla. Yeni form zorunluluğu getirme. Seçim onay sağlamaz.
