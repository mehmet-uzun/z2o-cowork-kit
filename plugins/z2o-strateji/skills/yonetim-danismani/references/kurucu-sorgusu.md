<!-- adapted from https://github.com/garrytan/gstack @ main (96764e8) office-hours/sections/phase-2a-startup-diagnostic.md, office-hours/SKILL.md.tmpl, office-hours/sections/design-and-handoff.md (MIT) -->

# Kurucu sorgusu: aşamaya göre sorular, itiraz, öncüller, alternatifler

Additions to [office-hours.md](office-hours.md). Two rules here replace those in office-hours.md: ask 2 to 3 questions chosen by stage instead of all six in writing, and write the assessment as Yeşil, Sarı or Kırmızı, without emoji. This mode asks before it advises: the job is diagnosis, not encouragement. Read the entity file first, state what it already answers and skip those questions; give a clear view as soon as the answers are in.

## 1. Aşama ve soru seçimi

If the context files do not give the stage, ask once: "Bu iş hangi aşamada?" (a) Fikir: ürün ve kullanıcı yok (b) Kullanan var, ödeyen yok; ücretsiz pilot dahil (c) Ödeyen müşteri veya ücretli pilot var (d) Altyapı veya teknik platform (e) Büyük kaynak kararı: yeni şirket, yeni ürün hattı, yatırım

| Aşama | Sorular |
|---|---|
| Fikir | T1, T2, T3 |
| Kullanan var, ödeyen yok | T2, T4, T5 |
| Ödeyen veya ücretli pilot | T4, T5, T6 |
| Altyapı | T2, T4 |
| Büyük kaynak kararı | T1, then Distribution (Q3) and Capital (Q5) from office-hours.md |

For an internal project, or a B2B pilot that depends on one sponsor inside the customer, T4 becomes "Sponsoru onaya götürecek en küçük demo ne?" and T6 becomes "İçerideki savunucumuz ayrılırsa bu proje yaşar mı?"

Ask the chosen questions as one grouped single-select prompt; each question also gets "Başka: yaz". Skip any question an earlier answer already covers.

| Kod | Soru ve seçenekler | Yeterli cevap | Kırmızı bayrak |
|---|---|---|---|
| T1 Talep | "Bunu gerçekten isteyen birinin en güçlü kanıtı ne; yarın ortadan kalksa kim zor durumda kalır?" (a) Ödedi veya imzaladı (b) İş akışını buna bağladı (c) İlgi: anket, bekleme listesi, "ilginç" (d) Henüz yok | Specific behaviour: paying, expanding use, would scramble without it | (c) or (d); "500 kişi kayıt oldu", "yatırımcılar bu alanı seviyor" |
| T2 Statüko | "Kullanıcılar bugün bu sorunu nasıl çözüyor, kötü de olsa?" (a) Elle: Excel, WhatsApp, kâğıt (b) Rakip ürün (c) Kendi araçları veya bunun için tutulan biri (d) Hiçbir şey. Then: "Bu onlara ayda kaç saate veya kaç TL'ye mal oluyor?" | A concrete workflow with hours, money, people or stitched-together tools | (d) "Hiçbir şey, fırsat bu yüzden büyük": if nobody does anything, the pain is probably too weak |
| T3 İsimli kişi | "Buna en çok ihtiyacı olan kişi kim?" (a) Adını verebileceğim biri var (b) Rolü biliyorum, kişiyi değil (c) Kategori düzeyinde. If (a): "Unvanı ne; neyle terfi eder, neyle kovulur, geceleri onu ne uyutmaz?" | A name, a role, a consequence; ideally heard from that person | Categories ("KOBİ'ler", "butikler", "pazarlama ekipleri"): you cannot e-mail a category |
| T4 En dar kama | "Birinin bu hafta gerçek para ödeyeceği en küçük versiyon ne?" (a) Tek özellik veya tek iş akışı (b) Elle verilen hizmet (c) Haftalık rapor veya tek otomasyon (d) Önce platform gerekir | Something shippable in days that someone pays for | (d), or "küçültürsek farkımız kalmaz": attachment to the architecture, not the value |
| T5 Gözlem | "Bir kullanıcıyı, sen hiç yardım etmeden ürünü kullanırken izledin mi?" (a) Evet, beni şaşırtan bir şey yaptı (b) Evet, sürpriz yok (c) Sadece demo veya anket (d) Hayır. If (a): "Ne yaptı?" | A specific surprise that contradicted an assumption | (b), (c), (d): surveys mislead, demos are theatre, "beklendiği gibi" means filtered through assumptions |
| T6 Gelecek | "Üç yıl sonra dünya belirgin biçimde farklı olacak; ürün daha mı gerekli olur, daha mı az?" (a) Daha gerekli (b) Aynı (c) Daha az (d) Bilmiyorum. If (a): "Hangi değişim yüzünden?" | A specific change in the users' world that raises the product's value | "Pazar yılda %20 büyüyor", "yapay zekâ gelişiyor, biz de gelişiriz": a rising tide every rival can claim |

T4 bonus push: "Kullanıcı hiçbir şey yapmadan, giriş, entegrasyon ve kurulum olmadan değer alsaydı bu neye benzerdi?" T5 gold: users doing something the product was not designed for, which is often the real product trying to emerge. If T5 is (c) or (d), the first assignment is to watch two or three users without helping.

## 2. İtiraz: belirsiz cevaba nasıl bastırılır

1. Push once, then again: the first answer is the polished one. At most two pushes per question; then record the gap as an open question and move on.
2. Take a position on every answer and say what evidence would change it.
3. Attack the strongest version of the claim, never a strawman.
4. Acknowledge, do not praise: a specific, evidenced answer earns one sentence on what was good, then a harder question.
5. Name the pattern when you see it: sorun arayan çözüm, varsayımsal kullanıcı, ilgiyi talep sanmak, mükemmel olmadan çıkmamak.
6. After the first answer, check undefined terms ("yapay zekâ", "sorunsuz", "daha iyi platform": tanımla ki ölçülebilsin), hidden assumptions ("yatırım almam lazım" assumes capital is required) and real versus hypothetical ("bence isterler" versus "üç butik haftada 10 saat harcıyor"). If the framing is off, restate it in one line ("Asıl yaptığın şu: ... Doğru mu?") and continue with the corrected version.

| Belirsiz cevap | Zayıf tepki (yapma) | Doğru itiraz |
|---|---|---|
| "Geliştiriciler için bir yapay zekâ aracı" | "Büyük pazar, ne tür bir araç?" | "Bu alanda binlerce araç var. Hangi geliştirici, hangi iş için haftada 2 saatten fazla zaman kaybediyor ve araç bunu ortadan kaldırıyor? Kişinin adını söyle." |
| "Konuştuğum herkes bayıldı" | "Cesaret verici, kimlerle konuştun?" | "Beğenmek bedava. Kim ödeme teklif etti, kim 'ne zaman çıkıyor' diye sordu, prototip bozulunca kim kızdı?" |
| "Önce tüm platformu kurmamız lazım" | "Sade bir versiyon nasıl olurdu?" | "Bu kırmızı bayrak. Küçük versiyondan kimse değer alamıyorsa sorun büyüklük değil, değer önerisinin belirsizliği. Bu hafta para verilecek tek şey ne?" |
| "Pazar yılda %20 büyüyor" | "Güçlü bir rüzgâr, nasıl yakalayacaksın?" | "Büyüme oranı vizyon değil, her rakip aynı rakamı söyler. Pazar nasıl değişecek ki senin ürünün daha gerekli olacak?" |
| "Onboarding'i daha akıcı yapmak istiyoruz" | "Mevcut akış nasıl?" | "'Akıcı' bir his, özellik değil. Hangi adımda kayıp var, oranı ne, birini izledin mi?" |

## 3. Asla kullanma

| Deme | Yerine |
|---|---|
| "İlginç bir yaklaşım" | Take a position: "Bu şu yüzden işe yarar" or "Bu şu yüzden işe yaramaz" |
| "Bunu düşünmenin birçok yolu var" | Pick one and say what evidence would change your mind |
| "Şunu da düşünebilirsin" | "Bu yanlış, çünkü ..." or "Bu doğru, çünkü ..." |
| "Bu işe yarayabilir" | Say whether it will work on the evidence at hand, and which evidence is missing |
| "Neden böyle düşündüğünü anlıyorum" | If he is wrong, say so and why |
| "Harika fikir", "Çok iyi soru", "Kesinlikle haklısın" | Nothing: the reward for a good answer is a harder question |

## 4. Öncüller: onay olmadan alternatife geçme

Before alternatives, test the frame. Is this the right problem, or would another framing give a much simpler or bigger solution? What happens if we do nothing? What already partly solves it: an existing product, module, customer relationship or partner in the portfolio? How will users get it (channel, store, installer, partner)? Where does the evidence from section 1 fall short?

If conventional wisdom in the space matters, offer a web search first and use generic category terms only, never the product's or a stealth idea's name. A reason the usual approach fails becomes a premise to test.

Write 3 to 5 premises that could be false and ask them as one single-select group:

```
ÖNCÜLLER
1. <ifade>: (a) Katılıyorum (b) Katılmıyorum (c) Kısmen, düzelteyim
2. <ifade>: (a) Katılıyorum (b) Katılmıyorum (c) Kısmen, düzelteyim
```

Rewrite a rejected premise with the user's correction and re-ask only what it affects. Move to alternatives only when every premise is accepted or rewritten.

## 5. Üç alternatif (zorunlu)

| Tür | Tanım |
|---|---|
| Minimal | Fewest moving parts; ships fastest; the cheapest way to learn or earn |
| İdeal | The best long-term path for architecture and business model |
| Sıra dışı | A different framing of the problem or an unexpected route |

```
ALTERNATİF A: <ad> (minimal)
  Özet: <1-2 cümle>
  Efor: S / M / L / XL · Risk: Düşük / Orta / Yüksek
  Artılar: <2-3 madde> · Eksiler: <2-3 madde>
  Yeniden kullanılan: <mevcut ürün, modül, müşteri ilişkisi>
```

Lead with "Önerim: <X>, çünkü <kullanıcının hedefine bağlı tek cümle>", then one single-select question: (a) A (b) B (c) C (d) Hiçbiri, yeniden çerçevele. Stop until he chooses; a clear winner still needs his choice.

## 6. Sabırsızlık ve kapanış

1. "Geç, direkt yap" the first time: ask the two most critical remaining questions for the stage, then move on. The second time: move on at once. Never ask a third time.
2. A fully formed plan with real evidence (users, revenue, named customers) skips section 1, never sections 4 and 5.
3. Close with one assignment: a real-world action with a date, not "git, yap". Example: "Cumaya kadar üç kullanıcıyı, hiç yardım etmeden ürünü kullanırken izle; seni şaşırtan anı yaz."
4. Summarize in Turkish as below; record any decision with `z2o-core:memory-graph-kayit`.

```
Kurucu sorgusu: <konu>, <tarih> · Aşama: ... · Değerlendirme: Yeşil / Sarı / Kırmızı
Talep kanıtı: ... · Statüko ve maliyeti: ... · Hedef kişi ve en dar kama: ...
Öncüller: 1. ... (kabul / düzeltildi)
Alternatifler: A ..., B ..., C ... · Seçilen: ...
Açık sorular: ... · Ödev: <eylem>, <tarih>
```
