# Kapsam matrisi (0.2.0, 2026-09-30)

Bu klasör, kit'in popüler skill repolarından neyi aldığını ve neyi neden almadığını gösterir. `kapsam_matrisi.csv` her skill ve persona için bir satır içerir: repo, repo yıldızı, skill adı, repodaki yolu, karar, kit'teki konumu, kopyaysa seçilen daha iyi sürüm, gerekçe, satır sayısı.

## Yöntem

1. 19 repo tarandı: kullanıcının katalogundaki popüler skill repoları (v6, yıldız sayıları katalogdan) ve Anthropic'in resmi skill ve plugin repoları. Aynı skill'in ayna kopyaları (ör. `.gemini/` klasörü) tekilleştirildi: 1.157 öğe.
2. Her öğe aynı ölçütlerle değerlendirildi: kullanıcının işine uyum, içerik derinliği (satır, referans, betik, veri), güncellik, popülerlik, başka kaynakla örtüşme. Kaynağın Anthropic'e ait olması ya da mevcut kit'te olması ayrıcalık sağlamadı.
3. Kararlar: **Ana skill** (listede kendi girişi olan hub gövdesi), **Referans** (bir hub'ın altında tam sürüm olarak durur, hub'daki yönlendirme tablosuyla yüklenir), **Kit'te (v0.1)** (0.1.0'dan beri kit'te), **Ayrı plugin**, **Kopya** (aynı konuda daha iyi bir sürüm seçildi), **Claude Code tarafı** (yazılım geliştirme), **Alan dışı**, **İzle** (değerli ama uyarlama gerekiyor).
4. Neden hepsi ana skill değil: Cowork her skill'in adını listeler ama açıklamalara bağlamın yaklaşık yüzde birini ayırır (bu kurulumda yaklaşık 10.000 karakter). Kit 47 ana skill ile bu bütçenin içinde kalır; genişlik referanslardadır.

## Repo bazında sonuç

| Repo | Yıldız | Toplam | Ana skill | Referans | Kit'te (v0.1) | Ayrı plugin (açık) | İzle: yapıya alınmadı | Kopya: daha iyi sürüm seçildi | Claude Code tarafı | Alan dışı |
|---|---|---|---|---|---|---|---|---|---|---|
| claude-skills | 26.4k | 366 | 4 | 86 | 12 | 0 | 1 | 87 | 133 | 43 |
| agency-agents | 154.9k | 267 | 0 | 21 | 4 | 0 | 0 | 57 | 71 | 114 |
| knowledge-work-plugins | resmi (Anthropic) | 245 | 4 | 56 | 0 | 1 | 0 | 53 | 9 | 122 |
| marketingskills | 51.4k | 50 | 1 | 21 | 26 | 0 | 0 | 1 | 0 | 1 |
| mattpocock-skills | 268.8k | 37 | 0 | 6 | 0 | 0 | 0 | 4 | 26 | 1 |
| ai-marketing-skills | 3.6k | 35 | 0 | 1 | 0 | 0 | 0 | 16 | 1 | 17 |
| claude-ads | 9.5k | 34 | 0 | 1 | 0 | 0 | 0 | 22 | 1 | 10 |
| claude-seo | 17.6k | 33 | 0 | 5 | 0 | 0 | 0 | 15 | 2 | 11 |
| makerskills | 834 | 21 | 0 | 7 | 0 | 0 | 1 | 3 | 4 | 6 |
| anthropics/skills | resmi (Anthropic) | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 17 |
| superpowers | 290.9k | 15 | 0 | 0 | 0 | 0 | 0 | 1 | 14 | 0 |
| taste-skill | 90.6k | 13 | 0 | 3 | 0 | 0 | 0 | 1 | 8 | 1 |
| avoid-ai-writing | 4.7k | 7 | 0 | 1 | 0 | 0 | 0 | 6 | 0 | 0 |
| ui-ux-pro-max-skill | 130.3k | 7 | 1 | 2 | 2 | 0 | 0 | 1 | 1 | 0 |
| archify | 72.7k | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| impeccable | 70.6k | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| claude-code-aso-skill | 441 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| diagram-design | 42.6k | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| humanizer | 51.7k | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Toplam** | | **1157** | **11** | **211** | **44** | **1** | **2** | **269** | **275** | **344** |

## Yapıya alınmayan iki değerli öğe (İzle)

- makerskills `domain`: alan adı uygunluğu ve takip; Vercel CLI ve Namecheap API'sine bağlı. RDAP ve TÜRKPATENT ile uyarlanırsa `z2o-pazarlama:marketing-strategy` altına referans olarak eklenebilir.
- claude-skills `llm-wiki`: wiki bakım denetimi; Obsidian odaklı. memory-graph-lint zaten aynı işi yapıyor.

## Güncelleme

Kaynak sürümleri `tools/sources.json` içinde sabit. Aylık `z2o-core:katalog-tazeleme` yeni sürümleri ve lisans değişikliklerini raporlar; yeni ya da değişen kaynak güvenlik taramasından geçmeden kit'e girmez.
