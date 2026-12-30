<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) commercial-legal/skills/nda-review/SKILL.md, commercial-legal/skills/vendor-agreement-review/SKILL.md, commercial-legal/CLAUDE.md (Apache-2.0) -->

# NDA triyajı ve inceleme (Türk hukuku)

Use this file for an NDA or gizlilik sözleşmesi that one of the user's companies signs with a customer, partner or supplier. [nda-triage.md](nda-triage.md) is the generic US-style checklist; this file adds Turkish practice, the user's known positions and ready fallback wording. Not legal advice: the "avukata" items in step 4 go to a lawyer before signature.

**Position source.** If `.z2o-cowork/knowledge/hukuk/sozlesme-pozisyonlari.md` exists, its NDA positions override every default below; say in the first line of the output which source was used. Without it, the defaults below apply and are labelled "standart varsayım". Rows marked (M) carry positions the user himself took in his 2026 NDA negotiations.

## Sıra

1. Parties and direction: which company signs (follow `.z2o-cowork/project-routing.md`), its full trade name, who discloses what (demos, architecture, prices, datasets, personal data), whose paper it is. Read the counterparty's memory-graph entity for an earlier NDA.
2. Scope check: an "NDA" that also carries exclusivity, a standstill, a licence, IP assignment, a right of first refusal, most-favoured terms, a non-compete or service terms is more than an NDA. Result at least SARI; the extra terms go to the lawyer. Investor, M&A and employee confidentiality agreements follow other rules: flag them instead of using this table.
3. Walk the table clause by clause and quote each clause. A missing clause is a finding too.
4. Overall result = worst row. YEŞİL on kit defaults means "no issue against the defaults", not "lawyer-approved"; say so. Always avukata: the cezai şart amount, foreign law or courts, IP assignment or licence, non-compete or exclusivity, personal data going abroad.
5. Output as below. the user decides; nothing is sent to the counterparty.

## Pozisyon tablosu

| Madde | YEŞİL | SARI | KIRMIZI |
|---|---|---|---|
| Karşılıklılık (M) | Truly mutual: "Bilgi Veren" and "Bilgi Alan" cover both parties and every obligation is symmetric; or one-way where only the user's company discloses | Titled mutual, but one clause (permitted disclosures, remedies, return) binds one side only | One-way in the counterparty's favour while the user's company also shares demos, architecture or prices |
| Gizli bilgi tanımı (M) | Broad ("all information disclosed") or "what a reasonable person would treat as confidential"; the user accepts a broad definition | Every document must be marked, or oral disclosures confirmed in writing within less than 15 days, while the user is the discloser | The definition sweeps in public or independently developed information |
| İstisnalar | All five: public without breach, already known, independently developed, received from a third party without restriction, disclosure required by law or an authority (with notice where allowed) | One is missing and the counterparty will add it | Independent development or legal compulsion missing and refused (the user's other products and customers become exposed) |
| Amaç | Use limited to evaluating or performing the named project | Vague purpose ("iş ilişkisi") | Purpose lets the counterparty use the information in its own products |
| Süre | Term 1 to 3 years; confidentiality survives 2 to 5 years; trade secrets while they stay secret | Survival of 5 to 10 years | Perpetual for everything, or perpetual for one side only |
| İade veya imha (M) | On request, return or destroy at the discloser's choice; automatic backups and legally required copies excepted (they stay confidential); confirmation by e-mail | No backup exception (ask for it); a notarised or sworn destruction statement | Immediate destruction of every copy, backups included, with no exception |
| Residuals | None | Unaided memory only; source code, model weights, datasets, trade secrets and patentable information excluded; no licence | Right to use notes, copies or general know-how taken from the information |
| Ayartmama, rekabet | None; or mutual non-solicit of staff who worked on the project, at most 12 months, general job ads excepted (it also protects the user's small team) | Mutual, but longer than 12 months or covering all staff | One-sided non-solicit, customer non-solicit, non-compete, exclusivity or standstill |
| Fikri mülkiyet, geri bildirim | "No transfer of rights, no licence"; reverse engineering of demo or pilot software, models and devices prohibited | Feedback clause that lets each party use only the feedback it receives | the user's ideas, roadmaps or feedback become freely usable by the counterparty; IP assignment inside the NDA |
| Yapay zeka ve model eğitimi (M) | No restriction, or one that expressly allows training, testing and improving models for the project | General ban on model training while the project does not yet involve training | Training banned although training on the counterparty's data is the work itself (the user: the value of that training returns to the customer through the contract price) |
| Kişisel veri | No personal data shared, or a separate data processing agreement is required before any is shared | Customer lists, camera footage or staff data will be shared and the NDA only mentions KVKK in general | Real personal data (above all biometric, health or children's data) shared under the NDA alone; transfer abroad with no mechanism |
| Cezai şart (M) | None; or the same amount for both parties, payable once the breach is established, damages above it only if proven (the user accepts a symmetric clause) | Symmetric but high for the size of the deal; penalty plus all damages cumulatively; indemnity "ilk yazılı talepte, mahkeme kararı aranmaksızın" | One-sided; multiplied per breach; a penalty payable on first demand or regardless of fault |
| Hukuk ve yetki | Turkish law; Ankara courts and enforcement offices | Turkish law with İstanbul or another city; neutral arbitration (for example ISTAC or ICC) with a foreign counterparty | Foreign law or courts between two Turkish companies; only the counterparty may choose the forum |
| Taraf ve imza | Correct company and full trade name; signed by the maintainer as CEO, wet signature or güvenli e-imza | Affiliates bound without being named; short or wrong trade name | the user's company promises performance by third parties it does not control |

Turkish practice behind the table (rules listed under Doğrulanmadı):
- Cezai şart is common and valid in Turkish NDAs. A merchant (tacir), which every A.Ş. is, generally cannot ask a court to reduce an excessive penalty, so read the amount as payable in full.
- Monetary disputes between companies usually go to mandatory mediation before court; no clause removes that step.
- A stated penalty amount can raise stamp duty (damga vergisi); ask the mali müşavir before an amount is written in.
- An NDA protects confidentiality; it is not a KVKK legal basis or a processor contract. EU personal data sent to Türkiye needs a GDPR Chapter V mechanism (Türkiye is not on the Commission's adequacy list, checked 2026-10-01). Processor terms: `z2o-uyum:kvkk-gdpr`, file dpa-inceleme.md.
- Counterparty size: large groups rarely accept redlines on their NDA; ask only for the must-haves (mutuality, independent development, backup exception, AI training carve-out) and list SARI items as optional, since the user has signed with only the mutuality fix before. Smaller counterparties usually accept the user's own form when one exists.

## Yedek metinler

Insert the smallest change that reaches the position: a word before a phrase, a phrase before a sentence, a whole clause only when a markup would be harder to read. Bracketed items are filled before anything leaves.

| Konu | Türkçe | English |
|---|---|---|
| Karşılıklılık | "Bilgi Veren" gizli bilgiyi açıklayan, "Bilgi Alan" gizli bilgiyi alan tarafı ifade eder; her iki taraf da duruma göre Bilgi Veren veya Bilgi Alan olabilir ve bu Sözleşme'deki yükümlülükler taraflar için karşılıklı ve eşit olarak uygulanır. | "Disclosing Party" means the party disclosing and "Receiving Party" the party receiving Confidential Information; either party may act in either capacity, and the obligations in this Agreement apply to both parties mutually and equally. |
| İstisnalar | Gizli bilgi, Bilgi Alan'ın gizli bilgiyi kullanmadan veya ona başvurmadan bağımsız olarak geliştirdiği bilgileri ve kanun, mahkeme kararı veya yetkili makam talebi gereği açıklanması zorunlu bilgileri kapsamaz; bu son hâlde Bilgi Alan, hukuken mümkün olduğu ölçüde Bilgi Veren'i önceden yazılı olarak bilgilendirir. | Confidential Information excludes information the Receiving Party develops independently without use of or reference to it, and information that must be disclosed by law, court order or a competent authority, in which case the Receiving Party gives prior written notice where legally permitted. |
| İade veya imha | Bilgi Alan, yazılı talepten itibaren otuz (30) gün içinde, Bilgi Veren'in tercihine göre gizli bilgileri iade eder veya imha eder ve bunu e-posta ile teyit eder. Otomatik yedekleme sistemlerinde kalan ve mevzuat gereği saklanması zorunlu kopyalar bu yükümlülüğün dışındadır; bu kopyalar için gizlilik yükümlülüğü devam eder. | Within thirty (30) days of a written request, the Receiving Party shall return or destroy the Confidential Information at the Disclosing Party's choice and confirm this by e-mail. Copies in automatic backup systems or retained as required by law are exempt and remain confidential. |
| Süre | Gizlilik yükümlülükleri Sözleşme'nin sona ermesinden itibaren üç (3) yıl, ticari sır niteliğindeki bilgiler için bu nitelik devam ettiği sürece geçerlidir. | Confidentiality obligations survive for three (3) years after termination and, for trade secrets, for as long as they remain trade secrets. |
| Residuals (yalnız ısrar edilirse) | Bu madde kaynak kod, model ağırlıkları, veri setleri, ticari sırlar ve patentlenebilir bilgiler için uygulanmaz ve hiçbir fikri mülkiyet hakkı üzerinde lisans vermez. | This clause does not apply to source code, model weights, datasets, trade secrets or patentable information and grants no licence under any intellectual property right. |
| Ayartmama | Taraflar, Sözleşme süresince ve sona ermesinden itibaren on iki (12) ay boyunca, projede birlikte çalıştıkları diğer taraf çalışanlarına doğrudan iş teklifinde bulunmaz; genel iş ilanlarına yapılan başvurular bu yasağın dışındadır. | During the term and for twelve (12) months after it, neither party shall directly solicit for employment the other party's employees who worked on the project; responses to general job advertisements are excluded. |
| Lisans yok, tersine mühendislik | Bu Sözleşme gizli bilgiler veya fikri mülkiyet hakları üzerinde hiçbir devir veya lisans sağlamaz. Bilgi Alan, demo, pilot veya test amacıyla sağlanan yazılım, model, cihaz ve belgeleri tersine mühendisliğe tabi tutamaz. | This Agreement transfers no rights in and grants no licence to any Confidential Information or intellectual property. The Receiving Party shall not reverse engineer any software, model, device or documentation provided for demonstration, pilot or testing. |
| Model eğitimi | Gizli bilgilerin, taraflar arasındaki proje amacıyla sınırlı olarak yapay zeka modellerinin eğitilmesi, test edilmesi ve iyileştirilmesi için kullanılması bu Sözleşme'ye aykırılık oluşturmaz. (the user bilgi veriyorsa tersi: "Bilgi Alan, gizli bilgileri herhangi bir yapay zeka modelini eğitmek veya iyileştirmek için kullanamaz.") | Use of Confidential Information to train, test and improve AI models solely for the parties' project does not breach this Agreement. (Reverse, when the user discloses: "The Receiving Party shall not use Confidential Information to train or improve any AI model.") |
| Kişisel veri | Gizli bilgiler kapsamında kişisel veri paylaşılması gerekirse taraflar 6698 sayılı Kişisel Verilerin Korunması Kanunu'na ve uygulandığı ölçüde (AB) 2016/679 sayılı Tüzük'e uygun davranır ve paylaşımdan önce ayrı bir veri işleme sözleşmesi imzalar. | If personal data must be shared as Confidential Information, the parties shall comply with Turkish Law No. 6698 and, where applicable, Regulation (EU) 2016/679, and sign a separate data processing agreement before any sharing. |
| Cezai şart | Gizlilik yükümlülüğünü ihlal eden taraf diğer tarafa [tutar] TL cezai şart öder; bu tutar her iki taraf için aynıdır. Cezai şart, ihlalin kesinleşmiş mahkeme kararı veya tarafların yazılı mutabakatı ile tespitinden sonra ödenir; aşan zarar ancak ispat edilirse talep edilebilir. | A party breaching its confidentiality obligations shall pay the other a penalty of TRY [amount], the same for both parties, once the breach is established by a final court decision or the parties' written agreement; damages above the penalty may be claimed only if proven. |
| Hukuk ve yetki | Bu Sözleşme Türk hukukuna tabidir. Sözleşmeden doğan uyuşmazlıklarda Ankara Mahkemeleri ve İcra Daireleri yetkilidir. | This Agreement is governed by the laws of the Republic of Türkiye; the courts and enforcement offices of Ankara have jurisdiction over disputes arising from it. |

## Çıktı

1. First line: "Hukuk: Türk hukuku varsayıldı. Pozisyon kaynağı: sozlesme-pozisyonlari.md (or: standart varsayım). Sonuç: YEŞİL, SARI or KIRMIZI."
2. Numbered table: Madde (clause number and a short quote), Risk, Öneri (the redline), Gerekçe (one line the user can reuse with the counterparty); mark the avukata rows. If a clause is legally fine but will stall the deal, say so in Gerekçe.
3. A clean NDA gets one line: "Kırmızı veya sarı bulgu yok; imzaya hazır."
4. Optionally one question outside this checklist, only if a real one exists (who else will see the information, whether the project needs personal data at all).
5. For the counterparty: an e-mail body listing the requested changes first, then the revised text as a Word file with track changes. Nothing that leaves the company carries internal labels (standart varsayım, (M), avukata, Doğrulanmadı). Run `z2o-core:teslim-kontrolu`; never send.

## Doğrulanmadı

mevzuat.gov.tr, kvkk.gov.tr and resmigazete.gov.tr could not be opened on 2026-10-01, so these rules are written as practice, without article numbers:
- Türk Borçlar Kanunu (6098) on cezai şart (performance and penalty together, damages above the penalty, judicial reduction) and the Türk Ticaret Kanunu (6102) rule that a merchant cannot ask for reduction of an excessive penalty.
- Jurisdiction agreements between merchants (HMK, 6100) and choice of law and forum with a foreign element (MÖHUK, 5718).
- Mandatory mediation (dava şartı arabuluculuk) for commercial monetary claims.
- KVKK rules on processors and transfer abroad (kit summary: `z2o-uyum:kvkk-gdpr`, file kvkk.md).
- Stamp duty on contracts that state a penalty amount (Damga Vergisi Kanunu, 488).
- Trade secret protection outside the contract (unfair competition, criminal law) and the evidential weight of simple e-signatures (Elektronik İmza Kanunu, 5070).
