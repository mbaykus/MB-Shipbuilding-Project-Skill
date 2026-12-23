# Package 3 / Paket 3

## Tanks, blocks and spaces / Tank, blok ve mahal

`mb spaces` — “What prevents closing TK-01 and B12?” Reuse the authorized hull registers. Lead with open NCRs, holds, missing releases, unresolved IDs and owners. Compare the location with the applicable drawings, ITP, production scope and approval matrix. Check weld/NDT records, penetration and leak tests, coating repairs, outfitting, cleanliness and final inspection where required. Treat a reopened boundary as a fresh review. Keep former permits in history.

`mb spaces` — “TK-01 ve B12’nin kapatılmasını ne engelliyor?” Teknenin izinli kayıtlarını kullan. Açık NCR, bekleme noktası, eksik izin, çözülemeyen bağlantı ve sorumluları öne al. Mahali geçerli resim, ITP, üretim kapsamı ve onay matrisiyle karşılaştır. Gerekli kaynak ve NDT kayıtlarını, geçişleri, sızdırmazlık deneylerini, boya tamirini, teçhizatı, temizliği ve son muayeneyi incele. Yeniden açılan mahali tekrar değerlendir. Önceki izinleri geçmişte koru.

`python3 tools/completion.py spaces path/to/nb-tracker "NB-DEMO" 2028-03-02 TK-01 B12`

Use the exact charter hull and yard. In 09 mark one final inspection per location with Space ID, Space type, Closure permit and Permit state. Example values are TK-01, Tank, CP-07 and Issued. Related IDs might contain `WLD-0001, COT-0001, ITP-0002`. Use exact IDs separated by commas or semicolons. The helper reads 05–09 and 11. It includes direct links and NCRs matching Location or referring back to selected IDs. A count of closed rows with populated fields measures record coverage only. Check free text, permits, dates, exclusions and unlinked work manually. The helper cannot issue permits or authorize entry or closure.

00 kaydındaki tekne ve tersane değerini aynen kullanın. 09’da mahal başına bir son muayene satırına mahal kodu, türü, kapatma izin referansı ve durumunu girin. Örnek değerler TK-01, Tank, CP-07 ve Issued. Related IDs alanına `WLD-0001, COT-0001, ITP-0002` gibi tam kimlikleri virgülle veya noktalı virgülle ayırarak yazın. Araç 05–09 ve 11’i okur. Doğrudan bağlantıları, mahal koduyla eşleşen veya seçili kayıtlara atıf yapan NCR’ları gösterir. Alanları dolu kapalı satır sayısı yalnız kayıt kapsamını gösterir. Serbest metni, izinleri, tarihleri, istisnaları ve bağlantısız işleri ayrıca inceleyin. Araç izin vermez, giriş veya kapatma yetkisi oluşturmaz.

Apply choices.md throughout Package 3. Skip questions for clear requests. Offer unresolved scopes together with multiple selection, Other / Your note and a text fallback like A+C. For older records, show an evidence draft with gaps. Never require a new form. A selection cannot grant approval.

Paket 3 boyunca choices.md kurallarını uygula. Açık isteği tekrar sorma. Belirsiz kapsamları tek seferde çoklu seçim, Diğer / Notunuz ve A+C gibi metin seçeneğiyle sun. Eski kayıtlarda eksikleri gösteren kanıt taslağı hazırla. Yeni form zorunluluğu getirme. Seçim onay sağlamaz.

## System handover / Sistem teslimi

`mb handover` — “What is missing from the SW-01 seawater system turnover package?” Review system transfer, separate from shift notes and session checkpoints. Build a draft evidence index from authorized records. Start with the package boundary and revision. List MC, COM and HO, signed protocols, open punch items by assigned severity, owners, dates and next actions. Cross-check the approval matrix. Escalate missing releases or disputed applicability. Never infer start-up permission, energization, acceptance or custody from this index.

`mb handover` — “SW-01 deniz suyu sistemi devir paketinde ne eksik?” Sistem devrini vardiya ve oturum devrinden ayrı incele. İzinli kayıtlardan taslak kanıt dizini oluştur. Önce paket sınırını ve revizyonu göster. MC, COM ve HO aşamalarını, imzalı protokolleri, önem derecesine göre açık punch maddelerini, sorumluları, tarihleri ve sonraki işleri listele. Onay matrisiyle karşılaştır. Eksik izin veya tartışmalı kapsamı yetkiliye ilet. Dizinden start-up, enerjilendirme, kabul veya sorumluluk devri sonucu çıkarma.

`python3 tools/completion.py handover path/to/nb-tracker "NB-DEMO" 2028-03-02 SW-01 FW-02`

Use the exact charter hull and yard. Tag existing rows in 10 with Package ID, Stage, Stage date and Signed ref. In Related IDs link 06 installation, test pack and reinstatement, 09 ITP releases and 11 exceptions. Keep prerequisites and retests in their own ID fields. For example, MC row TR-0001 links SYS-0001 and ITP-0001. COM row TR-0002 cites TR-0001, target, measured values and verdict. HO row TR-0003 cites TR-0002, receiving party and signed dossier reference. Preserve failed attempts. Verify the retest, redlines, manuals, spares and any signed carryover agreement independently.

00’daki tekne ve tersane değerini aynen kullanın. 10’daki mevcut satırlara paket kodu, aşama, tarih ve imzalı belge referansını ekleyin. Related IDs üzerinden 06 montaj, test paketi ve eski duruma getirme kayıtlarını, 09 ITP izinlerini ve 11 eksiklerini bağlayın. Ön koşul ve tekrar deneylerini kendi kimlik alanlarında tutun. Örneğin MC satırı TR-0001, SYS-0001 ve ITP-0001’e bağlanır. COM satırı TR-0002’de TR-0001 ön koşulu, hedef, ölçüm ve sonuç bulunur. HO satırı TR-0003’te TR-0002, teslim alan taraf ve imzalı dosya referansı yer alır. Başarısız denemeleri koruyun. Tekrar testini, saha revizyonlarını, kılavuzları, yedekleri ve imzalı devreden iş mutabakatlarını ayrıca inceleyin.

The helper reads 06, 09–11 and follows direct links, NCRs cited by linked work or inspections, and reverse NCR references. It checks populated fields and dates, not document authenticity. Adapt the three-stage checklist to the approved scope. Review missing or nonapplicable items and unlinked work manually. Use choices.md for unresolved package selections, multiple IDs and custom notes.

Araç 06 ve 09–11 kayıtlarını, doğrudan bağlantıları, bağlı iş ve muayenelerin gösterdiği NCR kayıtlarını ve ters NCR atıflarını tarar. Alanları ve tarihleri kontrol eder. Belge doğruluğunu yetkili kişi teyit eder. Üç aşamalı listeyi onaylı kapsama uyarlayın. Eksik, uygulanmayan veya bağlantısız işleri ayrıca inceleyin. Belirsiz paket seçimi, çoklu kimlik ve notlar için choices.md kullanın.

### Release validation / Yayın doğrulaması

Flag circular retests and open NCRs linked through inspections. Show measured and target values together. Leave technical acceptance to the authorized reviewer. Excluding a step does not release its predecessors.

Döngüsel tekrar testlerini ve muayeneye bağlı açık NCR kayıtlarını işaretle. Ölçüm ve hedefi birlikte göster. Teknik kabulü yetkili kişiye bırak. Bir adımı kapsam dışı tutmak önceki adımlara devam izni vermez.
