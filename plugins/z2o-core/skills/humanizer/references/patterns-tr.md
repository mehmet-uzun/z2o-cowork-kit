# Türkçe AI Parmak İzi Sözlüğü

Humanizer skill'i girdiyi Türkçe olarak tespit ettiğinde yüklenen referans. Türkçe LLM çıktıları İngilizce'den farklı bir koku verir: çeviri tadında, fazla resmî, formülize, "bir"li, "-dir"li.

## Yüksek Şiddetli Kalıplar

### Aşırı Kullanılan Doldurma Kelimeleri

Sil değil, daha somut bir şeyle değiştir. Her boşluk kalan ritim kendi başına yapay durur.

| AI kelimesi | Yerine (bağlama göre) |
|-------------|------------------------|
| önem arz etmektedir | önemli, kritik, belirleyici |
| hayata geçirmek | yapmak, kurmak, başlatmak, devreye almak |
| söz konusu | bu, bahsi geçen, ilgili |
| esas itibarıyla / esasen | aslında, temelde |
| büyük bir titizlikle | dikkatli, özenli |
| kapsamlı bir şekilde | bütüncül, baştan sona |
| etkin bir biçimde | etkili, çalışır, işe yarar |
| son derece | çok, oldukça (veya tamamen sil) |
| öte yandan | ama, ayrıca |
| bununla birlikte | ama, yine de |
| dolayısıyla | bu yüzden, yani |
| bu bağlamda | bunda, burada (sık sık silinebilir) |
| günümüz dünyasında | bugün, şu anda |
| dijital çağda | (boş süs, genellikle silinebilir) |
| paradigma değişimi | büyük değişim, kırılma |
| köklü bir dönüşüm | büyük değişim |
| sürdürülebilir | kalıcı, uzun ömürlü |
| optimizasyon | iyileştirme, ayarlama |
| sinerji | birlikte iş, ortak etki |
| inovasyon | yenilik (özellikle metnin geri kalanı sade ise) |
| ekosistem | ortam, çevre (gerçekten ekosistem değilse) |
| sağlamak | vermek, kurmak, çıkarmak (aşırı kullanılır) |
| gerçekleştirmek | yapmak (her şeye gerçekleştirmek demeyi bırak) |
| ortaya koymak | göstermek, açıklamak |
| ele almak | konuşmak, incelemek, üstesinden gelmek |
| önemli ölçüde | %X kadar (gerçek sayıyı koy) |
| katkı sağlamak | katkı yapmak, yardımcı olmak |
| olarak ifade edilmektedir | deniyor, denir, diyorlar |
| vurgulamak gerekir ki | (genelde silinebilir) |
| şüphesiz ki | (sil: yanlış kesinlik işareti) |
| muazzam | büyük, devasa (muazzam'ı çok az gerçek bağlamda kullan) |
| nezdinde | için, gözünde |
| açısından | için, bakımından (tekrar tekrar geçiyorsa değiştir) |

### Çeviri Kokulu Yapılar

LLM Türkçe yazarken İngilizce dilbilgisini taşır. En yaygın işaretler:

- "X'e gelince..." → "X meselesi" veya cümleyi yeniden kur
- "X olduğu söylenebilir" → doğrudan iddiada bulun: "X'tir" / "X olabilir"
- "Bu noktada belirtmek gerekir ki..." → genelde silinebilir
- "Şu da unutulmamalıdır ki..." → silinebilir veya "Şunu da ekleyeyim:"
- "X olarak bilinmektedir" → "X'tir" veya "X deniyor"
- "İnsanlar, ... yapma eğilimindedir" → "İnsanlar... yapar" / "Çoğu insan..."
- "X için önemlidir" (her cümlede) → varyasyon: "X'in işi", "X'e yarıyor", "X olmadan olmuyor"
- "Bu, ... anlamına gelmektedir" → "Yani..." / "Bu da şu demek:"

### Belirsiz Otorite İddiaları (kaynak göster veya sil)

| Belirsiz | Düzelt |
|----------|--------|
| "Araştırmalar gösteriyor ki..." | hangi araştırma, yıl, örneklem |
| "Uzmanlar... diyor" | hangi uzmanlar |
| "Bilindiği üzere..." | kim biliyor |
| "Çoğu şirket..." | hangi şirketler |
| "Önemli ölçüde iyileşti" | yüzde kaç |
| "Son veriler gösteriyor ki..." | hangi veri, ne zaman |

### Yanlış Kesinlik

- "Şüphesiz" / "Hiç kuşkusuz"
- "Açıkça görülmektedir ki"
- "Herkes bilir ki"
- "Tartışmasız bir şekilde"

## Orta Şiddetli Kalıplar

### Yapısal AI İzleri

- **Uzun tire (U+2014) aşırı kullanımı**: 500 kelimede 2'den fazlası şüpheli
- **Üçlü liste sendromu**: her cümlede "X, Y ve Z" yapısı arka arkaya
- **"Sonuç olarak" aynalaması**: kapanış paragrafı giriş paragrafının kelime kelime tekrarı
- **Aynı paragraf ritmi**: her paragraf İddia → Açıklama → Örnek → Köprü sırasıyla ilerler
- **Sürekli resmî mektup tonu**: gerçek insan yazısı bu kadar düz olmaz
- **Aşırı uzun cümleler peş peşe**: 25+ kelimelik 4 cümle yan yana → AI imzası
- **Gereksiz özne tekrarı**: Türkçede özne genelde düşürülür; LLM düşürmüyor ("O, bunu yaptı. O, ardından..." → "Bunu yaptı. Ardından...")

### Bağlaç Aşırı Kullanımı

- Ardışık cümleleri "Ayrıca," "Bunun yanı sıra," "Öte yandan," "Bununla birlikte," ile başlatmak
- "Bir yandan... öte yandan..." üst üste
- "Birincisi... İkincisi... Üçüncüsü...": maddeler gerçekten sıralı değilse bu sayımı bırak

### Gereksiz "Bir" Kullanımı

LLM Türkçe'de İngilizce "a/an" kalıbı taşır. En sık tuzaklar:

- "Bu, **bir** önemli sorun" → "Bu önemli bir sorun" veya "Bu önemli bir mesele" (sıfat öncesi "bir" sayı vurgusu yapmıyorsa cümleyi yeniden kur)
- "Yeni **bir** başlangıç yapma zamanı" → "Yeni başlangıç zamanı"
- "Önemli **bir** karar verdik": bağlama göre "önemli bir" mi yoksa "önemli karar" mı? Sayı vurgusu yoksa sil
- Genel kural: "bir" sayı vurgusu yapmıyorsa, niteleyici tek başına ayakta duruyorsa, silinebilir

### "-dir / -dır" Eki Aşırı Kullanımı

Sözlü dilde düşer, AI yazısında her cümlede yapışık kalır:

- "Önemli**dir**, kritik**tir**, gerekli**dir**." → "Önemli. Kritik. Gerekli."
- "Bu, X'in temel özelliği**dir**." → "Bu X'in temel özelliği." veya "X'in temel özelliği bu."

Resmî bir kurum metni değilse, "-dir/-dır" eklerinin çoğu çıkarılabilir.

## Düşük Şiddetli Kalıplar

- Üç nokta (...) yerine üç ayrı nokta (. . .)
- Başlıklarda sürekli Title Case (Türkçede genelde sadece ilk kelime büyük)
- "ki" bağlacı aşırı kullanımı
- "ile" yerine "-(y)le" eki kullanılabilecek yerlerde tutarsızlık
- Yabancı kelime tercihi (kullanım vs. usage, etkileşim vs. interaction): markaya göre değişir

## Yerine Koyma Örnekleri (tam cümleler)

**Önce**: "Söz konusu platform, esasen kapsamlı bir şekilde operasyonel verimliliği artırmayı hayata geçirmektedir."
**Sonra**: "Platform operasyon süresini yarıya indiriyor. 12 müşteride denedik, hepsinde tuttu."
**Neden**: 4 doldurma kelimesi çıktı, soyut "verimlilik" yerine somut "süre yarıya", kanıt eklendi.

**Önce**: "Günümüz dünyasında, dijital dönüşüm büyük önem arz etmektedir ve şirketlerin bu alanda inovasyon yapmaları kaçınılmazdır."
**Sonra**: "Dijital dönüşüm artık zorunlu. Yapmayan şirket geride kalıyor. Geçen yıl üç müşterimizde gördük."
**Neden**: Klişe açılış silindi, soyut zorunluluk yerine somut sonuç ("geride kalıyor") ve kişisel kanıt ("üç müşterimizde gördük").

**Önce**: "Bu noktada belirtmek gerekir ki, bir yenilikçi yaklaşım sergileyen ekibimiz, bu süreci başarıyla yönetmiştir."
**Sonra**: "Ekibimiz farklı bir yol denedi. İşe yaradı."
**Neden**: Resmî "belirtmek gerekir ki" çıktı, parazit "bir" çıktı, "yönetmiştir" → "yaradı" (fiil çekimi sözlü dile yaklaştı).

**Önce**: "Araştırmalar, müşteri deneyiminin önemli ölçüde iyileştiğini göstermektedir."
**Sonra**: "İç anketlerimizde NPS 32'den 58'e çıktı. Üç çeyrekte." (Veri varsa)
**Neden**: Belirsiz "araştırmalar" → somut kaynak; belirsiz "önemli ölçüde" → gerçek sayı; pasif "iyileştiğini" → aktif olay.

**Önce**: "Müşterilerimizin memnuniyetini esas alarak, sürekli bir iyileştirme kültürü oluşturmayı hedefliyoruz."
**Sonra**: "Sürekli iyileştirme kültürü, ekip metriklerin silah olarak kullanılmayacağına güvendiğinde işliyor. Çoğu zaman, en başta güvenmiyor."
**Neden**: Genel niyet bildirimini, gerçek bir sürtünme noktasıyla değiştirdi. Bir pozisyon aldı.

## Patch Yerine Yeniden Yazım Gerektiği Anlar

500 kelimede 10+ yüksek şiddetli işaret varsa, kullanıcıya şunu söyle: bu metin yamayla düzelmez, sıfırdan yeniden yazmak gerekir. Sebep: AI'ın klişeleri sadece kelime değiştirmekle insan yazısına dönüşmez. Altta yatan tez yokluğu, somutluk eksikliği ve görüş yokluğu kalmaya devam eder.

## Türkçeye Özgü "Çeviri Kokusu" Tespiti

Bir Türkçe metin İngilizce'den çeviri gibi okunuyorsa şu işaretleri ara:

- Birleşik isim tamlamaları (İngilizce noun phrase çevirisi): "müşteri memnuniyet skoru iyileştirme stratejisi" → "müşteri memnuniyetini artırma stratejisi"
- "X'in Y'si" zincirinin uzaması: 3+ tamlayan üst üste → cümleyi böl
- "ile" yerine yapışkan "ile birlikte" / "vasıtasıyla" / "aracılığıyla"
- "yapılması gerekmektedir" yerine "yapılmalı" tercih edilir, kısa ve sözlü

## Ek kalıplar (2026-10)

<!-- adapted from https://github.com/RizgarOzan/turkce-humanizer @ main (fbdca89) SKILL.md, evals/ornek-7-eposta.md, evals/ornek-8-linkedin.md, evals/ornek-11-tubitak.md, evals/ornek-12-urun.md (MIT): items 1-5, 8, 9, 12-15, 22, 27, Düzeltirken -->
<!-- adapted from https://github.com/tahiryildiz/insanca @ main (77f6b56) SKILL.md (MIT): items 1, 3-9, 11-22, 26, Düzeltirken -->
<!-- adapted from https://github.com/durmazoguzhan/turkish-humanify @ master (debe15f) skills/turkish-humanify/references/layer-1-structure.md, skills/turkish-humanify/references/layer-2-sentence.md, skills/turkish-humanify/references/layer-3-surface.md (MIT): items 4, 6, 9, 10, 13-15, 22-25, 27 -->
<!-- adapted from https://github.com/bushrabeg/turkce-humanizer @ main (65a1a41) SKILL.md (MIT): items 3, 5, 6, 9, 14, 19, 20, 27 -->

Yukarıdaki listede olmayan, dört Türkçe humanizer reposunda gerçek Türkçe örnekle gösterilmiş kalıplar. Şiddet etiketi Mode 1 puanına girer. Tek görülme belirti sayılmaz, kümelenme sayılır. İş metinlerinde önce profesyonel-metin.md §3'teki işaretlenmeyecekler listesine bak: resmî kayıt, zorunlu şablon başlıkları ve hukuk dili yerinde kalır.

### Yüksek şiddetli

1. **Sohbet artığı, yağcılık, bilgi sınırı.** Sohbet robotunun selamı, övgüsü, teklifi ya da "kaynak bulamadım" itirafı metinde kalmış. Örnek: "İşte Kurtuluş Savaşı hakkında kapsamlı bir özet. Umarım yardımcı olur! Dilerseniz herhangi bir bölümü detaylandırabilirim." Diğer işaretler: "Harika bir soru!", "Kesinlikle haklısınız", "Bir yapay zeka dil modeli olarak", "kamuya açık kaynaklarda yer almamaktadır", konu duygusal değilken "Bunu hissetmeniz çok normal". Sargıyı sil, içeriği tut; tahmini olgu gibi bırakma.
2. **E-posta ve duyuru çeviri kalıpları.** İngilizce kalıpların birebir çevirisi. Örnek: "Umarım bu e-posta sizi iyi bulur.", "Bu e-postayı, 20 Kasım tarihinde teslim edilmesi gereken dönem projesi ile ilgili olarak yazıyorum.", "Herhangi bir sorunuz olursa benimle iletişime geçmekten çekinmeyin.", "Heyecanla duyurmak isterim ki yeni bir yolculuğa başlıyorum!" E-posta isteğin kendisiyle açılır, sonraki adımla biter. "Saygılarımızla", "Ekte teklifimizi bulabilirsiniz" gibi yerleşik satırlar kalır.
3. **"Sadece X değil, aynı zamanda Y" ailesi.** Kimsenin savunmadığı X reddedilir, Y büyür; "olmakla kalmayıp", "X değil Y'dir", "-den öte" de bu ailedendir. Örnek: "Bu sadece bir pazarlama taktiği değil, aynı zamanda bir zihniyet değişimi." Y'yi doğrudan söyle; iki yarı da bilgi taşıyorsa "hem X hem Y" kur. Bir metinde üçten fazla "değil" varsa kalıp iskelete dönmüştür.
4. **Şişirilmiş önem.** Sıradan bir olguya rol, dönüm noktası ya da miras yüklenir. Örnek: "Cache stratejisi, sistem performansı açısından kritik öneme sahiptir." → "Cache stratejisi performansı doğrudan belirliyor." Diğer işaretler: "önemli bir rol oynamaktadır", "kilit rol", "hayati bir önem taşımaktadır", "dönüm noktası", "çığır açan", "hayatımızın vazgeçilmez bir parçası haline geldi". Tablodaki "önem arz etmektedir" satırında da "kritik" yerine olgunun somut etkisini yaz.
5. **Broşür dili.** Yer, ürün ve kurum anlatımında reklam sıfatları. Örnek: "Ege'nin incisi İzmir'in kalbinde yer alan bu büyüleyici semt, eşsiz tarihi dokusu ve göz kamaştıran koylarıyla ziyaretçilerine unutulmaz bir deneyim sunuyor." Diğer işaretler: "eşsiz", "benzersiz", "adeta bir ...", "sizi bekliyor", "Kahve Keyfinizi Bir Üst Seviyeye Taşıyın!". Şeyin ne olduğunu ve ne yaptığını söyle.
6. **Çeviri deyim, metafor ve vurgu zarfı.** İngilizce deyimin kelime kelime çevirisi. Örnek: "Dijital pazarlamanın dinamik dünyasında siz de kendi markanızı büyütmek istiyorsanız, kendinize şu soruyu sorun: ..." Diğer işaretler: "günün sonunda", "oyun değiştirici", "oyunun kurallarını değiştirmek", "değer katmak", "bir adım öteye taşımak", "konfor alanından çıkmak"; dolgu vurgu olarak "tam da", "kelimenin tam anlamıyla", "gerçekten de", "nihayetinde" ("Peki ya kahvaltı? Kelimenin tam anlamıyla muhteşem."). Deyimi at, kastedilen somut şeyi yaz; vurguyu kelimeyle değil sözcük sırasıyla ver.
7. **Uydurma örnek ve vaka süsü.** Ortalama adlı hayali kişi, kaynaksız yuvarlak sonuç. Örnek: "Örneğin Ayşe Hanım, bu yöntemi uygulayarak e-ticaret sitesinin cirosunu 90 günde 3 katına çıkardı." Gerçek ve doğrulanabilir bir örnek ver, varsayımsal örneği varsayımsal diye işaretle ya da örneği at. Yeniden yazarken yeni örnek uydurma.

### Orta şiddetli

8. **Çeviri fiilleri ve koşaç kaçışı.** "has, offers, hosts, serves as" kalıplarının Türkçesi: düz "var" ve "-dır" yerine tören fiili. Örnek: "Merkezi İstanbul'da bulunmaktadır. Elli kişilik bir ekiple hizmet vermektedir." → "Merkezi İstanbul'da, ekip elli kişi." Diğer işaretler: "-e sahiptir" ("üç modüle sahiptir" → "üç modülü var"), "sunmaktadır", "ev sahipliği yapmaktadır", "olanak tanımaktadır", "işlevi görmektedir", "olarak hizmet vermektedir". Yukarıdaki "-dir" bölümü fazla eki anlatır; bu kalıp basit yüklemden kaçmaktır.
9. **"-mektedir" zinciri ve öznesiz edilgen.** Art arda "-mektedir/-maktadır" ve "-ılmıştır"; eylemi yapan gizlenir, cümle sonları kafiyelenir. Örnek: "Bu çalışmada anket yöntemi kullanılmıştır. Veriler SPSS ile analiz edilmiştir. Bulgular ilgili literatürle karşılaştırılmıştır." İş metninde: "Bu sorun tarafımızdan çözülmüştür." → "Bu sorunu çözdük." Sınır: akademik makalede, TÜBİTAK formunda ve resmî yazıda bu kip doğru kayıttır; belirti, bir paragrafta dört ve üstü tekrar ve gizlenen faildir.
10. **Sağa açılan yan cümle ve "ki".** İngilizce "which/that" yapısı: niteleme isimden sonra gelir. Örnek: "Bir özellik ekledik ki kullanıcılar artık kendi şablonlarını kaydedebiliyor." → "Kullanıcıların kendi şablonlarını kaydedebildiği bir özellik ekledik." Aynı yapı: "Bir sistem kurduk, bu sistem her gece verileri tarayıp raporluyor." → "Her gece verileri tarayıp raporlayan bir sistem kurduk." Sınır: "Öyle yoruldum ki", "demek ki", "belli ki", "ne var ki" Türkçedir; isimden önceki niteleme 10-12 kelimeyi geçerse iki cümleye böl.
11. **Bürokratik ek yığını.** "kapsamında, çerçevesinde, doğrultusunda, noktasında, sürecinde" üst üste. Örnek: "Dijitalleşme sürecinde, müşteri memnuniyeti noktasında, kurumsal hedeflerimiz doğrultusunda ve sürdürülebilirlik çerçevesinde önemli adımlar atılması kapsamında çalışmalar yürütülmektedir." Yapılan işi adıyla söyle. Tek "kapsamında" kurum dilinde olağandır.
12. **Yüzeysel "-arak/-erek" kuyruğu.** Cümleye anlam süsü takan zarf-fiil: "...na katkıda bulunarak", "...ni gözler önüne sererek", "...nın altını çizerek". Örnek: "Platform, kullanıcılarına kapsamlı bir deneyim sunarak dijital dönüşüm yolculuklarında kilit bir rol üstlenmekte, yenilikçi çözümleriyle sektöre değer katmaktadır." → "Platformda fatura kesme, tahsilat takibi ve basit stok yönetimi var." (özellikler kaynakta varsa). Kuyruk yalnız kaynaktaki bir iddiayı taşıyorsa kalır.
13. **Sahne kurma, anons ve şablon başlık.** Metin konuya girmek yerine ne yapacağını duyurur ya da samimiyet sahneler. Örnek: "Gelin, Next.js'te önbelleğe almanın nasıl çalıştığına birlikte yakından bakalım. İşte bilmeniz gereken her şey." → "Next.js veriyi birkaç katmanda önbelleğe alır: istek düzeyinde, veri katmanında ve yönlendiricide." Diğer işaretler: "...nin derinliklerine dalalım" ("delve"), "Bu yazıda ... ele alacağız", "Dürüst olmak gerekirse...", "Açık konuşalım:", "teknolojinin hızla gelişmesiyle"; başlıkta "X Nedir? Bilmeniz Gereken Her Şey", "X: Kapsamlı Bir Rehber". Sına: açılış başka bir konunun metnine de aynen yapışır mı? Yapışıyorsa kes. Arama için yazılan açıklayıcı başlık ("Fiyat-Kazanç Oranı (F/K) Nedir?") kalır.
14. **Aforizma ve iki noktalı vuruş.** Sıradan iddia vecizeye ya da "etiket: vuruş" kalıbına döner; "asıl" kelimesi her vurguyu taşır. Örnek: "Tasarım, güvenin dilidir. Sadelik bir tercih değil, bir yaşam biçimidir." ve "Asıl değer, aracı ekibin parçası yapınca ortaya çıkıyor. Ortak nokta şu: Yapay zeka işi devralmıyor." Diğer işaretler: "Sorun şu:", "Cevap basit:", "Kesin olan tek şey şudur:", "Göremediğin şeyi düzeltemezsin." İddiayı düz yaz; iki noktayı liste, alıntı ya da uzun açıklamadan önce kullan. Uzun tireyi iki noktaya çevirirken bu kalıbı üretme.
15. **Kesik cümle yığını.** Art arda kısa cümlelerle kurulan yapay gerilim. Örnek: "Sonra her şey değişti. Kurallar yıkıldı. Ezberler bozuldu." Teknik metinde: "Config sorunu değildi. Kod hatası değildi. Deploy eskiydi." → "Ne config sorunuydu ne de kod hatası, deploy eskiydi." Türkçe yazar kısa cümleleri çoğu zaman virgülle bağlar: "Tost güzeldi, çayı da iyiydi, hesap da uygun."
16. **Kurgulanmış soru-cevap.** Yazar sorar ve hemen cevaplar. Örnek: "Peki bu ne anlama geliyor? Cevap basit: Daha az maliyet, daha çok verim." → "Pratikte bu, aynı işin yarı maliyetle dönmesi demek." Kapanıştaki "Peki ya siz?" de bu ailedendir. Okurun gerçekten soracağı tek bir soru kalabilir.
17. **Boş doğrular.** Kimsenin itiraz etmeyeceği, sınanamaz cümle. Örnek: "Müşteri ilişkilerinde güven her şeydir. Güven zamanla inşa edilir ve tutarlılık bu sürecin temelini oluşturur." Sına: tersini savunan biri çıkar mı? Çıkmazsa sil ya da somut, tartışılabilir bir iddiaya çevir.
18. **Yalancı aralık.** Gerçek bir ölçek olmadan "X'ten Y'ye". Örnek: "Uygulama, günlük rutinlerden hayat değiştiren kararlara, küçük alışkanlıklardan büyük hedeflere kadar hayatınızın her alanında yanınızda." → "Uygulamada alışkanlık takibi, günlük not ve haftalık hedef planı var."
19. **Eş anlamlı döngüsü.** Aynı özneye her cümlede başka ad. Örnek: "Şirket geçen yıl üç ürün çıkardı. Firma bu yıl kadrosunu genişletti. Kuruluş, önümüzdeki dönemde yurt dışına açılmayı planlıyor." → "Şirket geçen yıl üç ürün çıkardı, bu yıl kadroyu genişletti. Sırada yurt dışı var." Sınır: "Türkiye, Ankara, cumhuriyet" gibi metonimi eş anlamlı döngüsü değildir.
20. **Sicil kayması.** Serpiştirilmiş argo ile resmî kalıp aynı metinde, çoğu zaman "insan gibi yaz" talimatının izi. Örnek: "Kanka bu uygulama resmen oyun değiştirici. Kullanıcılarına sunmuş olduğu kapsamlı özellikler sayesinde günlük iş akışınızı optimize etmenize olanak tanımaktadır." Metnin tamamı için tek sicil seç.
21. **Mühürleyen kapanış.** Her paragrafı ya da metni boş bir toparlama, uğurlama veya vecize kapatır; yukarıdaki "Sonuç olarak" aynalamasının paragraf ölçeği. Örnek: "Kısacası uyku, öğrenmenin vazgeçilmez bir parçasıdır." ve "Siz de bu heyecan verici yolculukta yerinizi alın!" Diğer işaretler: "gelecek parlak görünüyor", "Belki de asıl mesele hiç ... olmamıştı." Son olgu, karar ya da sonraki adımla bitir.
22. **İngilizce sayı ve noktalama.** Örnek: "Sistem 1,500 kullanıcıyı, 3.5 saniyede işler, ve önbellek sayesinde, tekrar isteklerde daha hızlıdır." → "Sistem 1.500 kullanıcıyı 3,5 saniyede işler. Önbellek sayesinde tekrar isteklerde daha hızlıdır." Türkçede ondalık virgül ve binlik nokta kullanılır, "ve"den önce virgül konmaz, "~%41" yerine "yaklaşık %41" yazılır, aralık kısa çizgiyle yazılır (04.30-05.00, U+2013 ile değil). Yüzde işareti TDK'ye göre başta gelir (%41); kaynak ya da kurum yazımı tutarlı biçimde tersini kullanıyorsa ona uy. Blog ve teknik metinde noktalı virgül çoğu zaman kaldırılan uzun tirenin yerine geçer: cümleyi böl. Bir listeyi noktalı virgüllerle tek cümleye zincirleme.
23. **Teknik terimi zorla çevirmek, eki yazılışa uydurmak.** Türk mühendislerin İngilizce söylediği terimi uydurma Türkçeye çevirmek: "çekme isteği" (pull request), "sıcak yeniden yükleme" (hot reload), "kap teknolojisi" (container). İngilizce terime ek okunuşa göre gelir: "cache'i" (keş), "SQL'i", "JSON'ı", "Google'ın"; "cache'ı" ve "SQL'ı" yanlıştır. Yerleşik Türkçe karşılık varsa onu kullan: geliştirici, doğrulama, pazaryeri.

### Düşük şiddetli

24. **Bağlamsız arayüz metni.** Tek başına duran düğme ve bildirim metninde öncülü olmayan "sonra", "önce", "buradan". Örnek: "Sonra izle", "Sonra hatırlat", "Buradan devam et" → "Daha sonra izle", "Daha sonra hatırlat", "Kaldığın yerden devam et". Paragraf içinde bu kelimeler doğrudur.
25. **Eş dizim hatası.** Anlamı doğru ama Türkçede o isimle kullanılmayan fiil. Örnek: "Sarımsaklı yoğurdu ezdim." → "Yoğurda sarımsak ezdim."; "Mantılar suya girdiğinde" → "Mantıları suya attığımda". Sına: bunu gerçekten yapan biri böyle anlatır mı? Alışılmamış ama doğru eşleşmeye dokunma.
26. **Parantez içi açıklama takıntısı.** Her terimin yanına karşılık ya da açılım. Örnek: "Şirket halka arz (IPO) sürecini tamamladı. Hisseler artık borsada (Borsa İstanbul) işlem görüyor." Okurun bilmeyebileceği bir kısaltmayı ilk geçişte bir kez açmak doğrudur.
27. **Türkçe anlatı araçlarının yokluğu (kişisel yazıda).** Bütün cümleler kurallı, her olay "-di" ile anlatılıyor. Örnek: "Kimse bu yazıları okumuyor." → "Kimse okumuyor bu yazıları."; kayıttan okunan olay için "Sunucu gece yeniden başladı." → "Sunucu gece yeniden başlamış." Sınır: teknik, hukuki ve akademik metinde devrik kurulmaz; kendi yaptığın iş "-di" ile anlatılır; bir yazıda iki üç devrik yeter ve süs olarak eklenmez.

### Düzeltirken

- Yeniden giydirme: kesilen kalıbın yerine aynı işi gören başka bir ifade koymak kalıbı korur ("kapsamlı ve kaliteli" → "eksiksiz ve özenli", "çekinmeyin" → "memnuniyetle yanıtlarım", "Sadece X yapmıyor, Y yapıyor" → "X'le kalmıyor, Y'ye ortak oluyor"). Kalıbı kestiysen yerini boş bırak ya da cümleyi baştan kur.
