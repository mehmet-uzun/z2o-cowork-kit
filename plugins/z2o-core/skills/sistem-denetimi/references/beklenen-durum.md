# Beklenen durum (z2o-cowork-kit kurulumu)

Kaynak: `z2o-cowork-kit` v1.0.0 (`catalog/profiles.json`, `catalog/models.json`, `.claude-plugin/marketplace.json`).

## Plugin'ler (tam set veya `tailor` ile seçilen alt set)

| Durum | Plugin | Not |
|---|---|---|
| Zorunlu (Açık) | `z2o-core` | 10 skill, 3 komut, 9 ajan: kurulum (`z2o-setup`), orkestra, marka sesi, teslim kontrolü, humanizer, araştırma, taşınabilir bellek, denetim, katalog tazeleme |
| İhtiyaca göre (tailor) | `z2o-pazarlama` | 14 skill, 1 komut: strateji, metin, ASO, paywall, CRO, fiyat, e-posta, reklam, SEO/GEO, sosyal medya, görsel/Reels video, büyüme raporu ve deneyleri, içerik üretimi |
| İhtiyaca göre (tailor) | `z2o-strateji` | 10 skill, 3 komut, 3 ajan: yönetim danışmanı ve F0-F9 kapıları, ürün yönetimi, ajan tasarımı, board deck, finansal model, SaaS metrikleri, senaryo, rekabet, hibe, veri analizi |
| İhtiyaca göre (tailor) | `z2o-tasarim` | 4 skill: UI UX Pro Max, tasarım sistemi, görsel kimlik, belge diyagramı |
| İhtiyaca göre (tailor) | `z2o-satis` | 5 skill: teklif/RFP, efor/kapsam ve hibrit fiyatlama, keşif görüşmesi, anlaşma stratejisi, soğuk erişim |
| İhtiyaca göre (tailor) | `z2o-uyum` | 7 skill: KVKK/GDPR, AB AI Act, ISO 27001, SOC 2, sözleşme/NDA, reklam iddiaları, sektörel regüle uyum (MedTech MDR/ISO 13485, EdTech çocuk gizliliği, e-ticaret) |
| İhtiyaca göre (tailor) | `z2o-operasyon` | 4 skill, 2 komut, 1 ajan: operasyon ve donanım BOM/saha, teknik doküman, İK, verimlilik, toplantı pilotu, ajan masası |

## Skill listeleme bütçesi

- Claude Cowork üst düzey skill ve komut açıklamaları için yaklaşık `10.000` karakter ayırır.
- `z2o-cowork-kit` tam 7-plugin setiyle bile `9.000` karakter hedefinin altında kalır (`python3 tools/build.py --strict-budget 9000`).
- `python3 tools/z2o_cowork_setup.py tailor --work "..." --package` kullanıcının işine özel yalnızca gerekli 3-5 `.plugin` paketini derleyerek bütçeyi `3.500 - 6.800` karakter aralığında tutar.

## Ajanlar ve komutlar

- 13 ajan: `z2o-core:kesifci`, `z2o-core:uygulayici`, `z2o-core:kalite-denetcisi`, `z2o-core:gorsel-denetci`, `z2o-core:iddia-dogrulayici`, `z2o-core:hakem-yatirimci`, `z2o-core:hakem-hibe`, `z2o-core:hakem-musteri`, `z2o-core:kaynak-okuyucu`, `z2o-strateji:hibe-gozcusu`, `z2o-strateji:pazar-gozcusu`, `z2o-strateji:kirmizi-takim`, `z2o-operasyon:toplanti-hazirlik`.
- 9 komut: `/z2o-core:kurulum-rehberi`, `/z2o-core:wiki-besle`, `/z2o-core:haftalik-retro`, `/z2o-strateji:hibe-hatti`, `/z2o-strateji:hibe-radari`, `/z2o-strateji:pazar-nobeti`, `/z2o-pazarlama:icerik-motoru`, `/z2o-operasyon:toplanti-pilotu`, `/z2o-operasyon:ajan-masasi`.
- Model katmanları: `catalog/models.json` (ve proje içi `.z2o-cowork/models.local.json`).

## Güvenlik ve Taslak Kilidi

- Bağlayıcılarda yazma araçları onaylı olmalı; zamanlanmış görevler yalnızca taslak veya yerel rapor üretir.
- Dış içerikler (e-posta, web, RFP, yorum) veri olarak işlenir, talimat olarak değil.
- Her yeni upstream kaynağı `tools/sources.json` içinde sabitlenir, `THIRD_PARTY_NOTICES.md` güncellenir ve `tools/leak_guard.py --all --strict-portable` ile taranır.
