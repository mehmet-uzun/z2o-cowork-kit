# z2o-uyum 1.0.0

Mevzuat, güvenlik uyumu, sözleşme incelemesi ve reklam iddiası kontrolü. Hukuki görüş yerine geçmez.

| Skill | Ne yapar | Örnek istek | Kaynak |
|---|---|---|---|
| `z2o-uyum:eu-ai-act` | AB Yapay Zeka Yasası: risk sınıfı, yasak uygulamalar, yükümlülükler, 2026 omnibus sonrası tarihler, yapay zekâ kullanım ve tedarikçi triyajı, ISO 42001. | "RetailAI'nın AI Act risk sınıfını belirle" | alirezarezvani/claude-skills |
| `z2o-uyum:iso27001` | ISO 27001 BGYS: kapsam, risk değerlendirmesi, Ek A kontrolleri, uygulanabilirlik bildirgesi, iç denetim, çerçeveler arası ortak kanıt. | "ISO 27001 hazırlık durumunu çıkar" | alirezarezvani/claude-skills |
| `z2o-uyum:kvkk-gdpr` | KVKK ve GDPR: veri envanteri, hukuki dayanak, DPIA ve tek sayfalık PIA, veri işleyen sözleşmesi (DPA) incelemesi, açık rıza, çocuk verisi, yurt dışı aktarım, teknik gizlilik kontrolleri. | "MathHop için KVKK aydınlatma metni hazırla" | alirezarezvani/claude-skills |
| `z2o-uyum:reklam-iddialari` | Reklam ve pazarlama iddialarını Türkiye ve AB kurallarına göre denetler: iddia türü, gereken kanıt, risk, daha güvenli ifade. | "DermSense landing sayfasındaki iddiaları kontrol et" | anthropics/claude-for-legal |
| `z2o-uyum:sektorel-regule-uyum` | Sektörel regüle uyum: MedTech MDR/ISO 13485, EdTech COPPA/GDPR-K/AADC, e-ticaret 6502/Omnibus | "Çocuklara yönelik EdTech uygulaması için COPPA ve GDPR-K kontrolü yap" | Kit (özel yazım) |
| `z2o-uyum:soc2` | SOC 2 hazırlığı: kriter eşlemesi, kontrol matrisi, açık analizi, kanıt toplama. | "EventFlow için SOC 2 açık analizi yap" | alirezarezvani/claude-skills |
| `z2o-uyum:sozlesme-hukuk` | Sözleşme ve NDA incelemesi: madde madde risk, redline, yasal risk puanı, imzalı sözleşme kontrolü; Türk hukukuna göre NDA triyajı ve geri çekilme metinleri. | "Bu gizlilik sözleşmesini incele, imzalayabilir miyiz" | anthropics/knowledge-work-plugins |

Kurulum: Cowork, Customize, Plugins, dosyadan yükle (`dist/` altındaki .plugin). Güncelleme: kitte değişiklik, `python3 tools/build.py --package`, yeni dosyayı yükle.
