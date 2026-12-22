## Management dashboard / Yönetim raporu

`mb dashboard` — “Show only critical work and give me Excel and PDF.” Reuse the approved schedule, optional progress and role. Lead with finish and variance for managers, critical links for planners or assigned IDs for field staff. Keep project dates based on the full network. Never infer assignments or permissions. If the network is missing, show a text summary from available records and label gaps. Never invent a file.

`mb dashboard` — “Kritik işleri göster, Excel ve PDF ver.” Onaylı programı, varsa ilerleme kayıtlarını ve görev profilini kullan. Yöneticiye bitiş ve sapmayı, planlamacıya kritik bağlantıları, sahaya atanmış işleri önce göster. Proje bitişini tüm ağdan hesapla. Görev ve yetki varsayma. Ağ eksikse mevcut kayıtlardan metin özeti ver, eksikleri belirt. Üretilmeyen dosyayı hazır gösterme.

```bash
python3 tools/dashboard.py templates/planning/Schedule-Example.json Review.html --progress templates/planning/Progress-Example.json
python3 tools/dashboard.py templates/planning/Schedule-Example.json Critical.xlsx --critical
```

Open HTML locally and print to PDF in landscape. Excel requires `python3 -m pip install XlsxWriter`. Use a new output name. D1 is the first working day. For long schedules each Excel column starts at the indicated working day and ends before the next. ES and EF are working-day offsets. Only combine matching hull, cutoff and baseline. Keep progress scope visible. The files show the full network or all critical rows, so check access before sharing.

HTML dosyasını yerel açıp yatay PDF olarak yazdırın. Excel için XlsxWriter kurun. Yeni dosya adı kullanın. D1 ilk iş günüdür. Uzun programlarda Excel sütunu belirtilen iş gününden sonraki sütunun başlangıcına kadar uzanır. ES ve EF başlangıçtan itibaren iş günü sayılarıdır. Tekne, kesim tarihi ve baz plan eşleşmelidir. İlerleme kapsamını belirtin. Dosyalar tüm ağı veya tüm kritik işleri içerir. Paylaşmadan önce erişimi kontrol edin.

Apply choices.md across this package. Skip resolved questions. For unresolved choices use single or multiple selection as appropriate, Other / Your note and a text fallback (A Excel, B PDF, X note, e.g. A+B). Never change records from a selection alone.

Paket boyunca choices.md kurallarını uygula. Açık yanıtı tekrar sorma. Eksik kararlarda tekli veya çoklu seçim, Diğer / Notunuz ve metin alternatifi sun (A Excel, B PDF, X not, örneğin A+B). Seçim tek başına kayıt değiştirmez.

## Class and flag applicability / Klas ve bayrak uygulanabilirliği

`mb rules` — “Review flag requirements for the keel date.” Use register 03. Show one row per authority and clause with source edition, section, entry into force, event, threshold, evidence, written scope, owner, due date and next action. Verify vessel type, tonnage, service, flag, class notation, amendments and exceptions against current primary sources. Separate flag and class decisions. Never infer compliance, exemption or closure. Keep ordinary TQs without rule fields separate from the regulatory matrix.

`mb rules` — “Omurga tarihine göre bayrak gereklerini tara.” 03 kaydında her makam ve madde için kaynak baskısı, madde, yürürlük, olay, eşik, kanıt, yazılı kapsam kararı, sorumlu, termin ve sonraki işi göster. Gemi tipi, tonaj, sefer, bayrak, klas notasyonu, değişiklikler ve istisnaları güncel birincil kaynaklarla doğrula. Klas ve bayrak kararlarını ayrı tut. Uygunluk, muafiyet veya kapanış varsayma. Mevzuat alanı olmayan sıradan teknik soruları ayrı göster.

`python3 tools/review.py rules path/to/nb-tracker "NB-DEMO" 2027-01-08`

Use the exact charter hull and yard value. The helper reads one local tracker and skips cancelled rows. It only compares a single inclusive lower bound for contract, keel or delivery. Other triggers, multiple conditions and uncertain dates need manual review. No live regulatory feed. For older tables, map optional fields by name, keep unknowns as TBD. Use shared choices for missing decisions.

00 dosyasındaki tekne ve tersane değerini aynen kullanın. Araç tek proje klasörünü okur, iptal edilen kayıtları atlar. Yalnız contract, keel veya delivery için dahil alt sınırı karşılaştırır. Diğer koşullar, birleşik hükümler ve belirsiz tarihler elle incelenir. Canlı mevzuat bağlantısı yoktur. Eski tablolarda isteğe bağlı alanları adlarıyla eşleyin, bilinmeyenleri TBD bırakın. Eksik kararlarda ortak seçim kurallarını kullanın.
