# Teslim kuralları ve kanonik adlar (portable)

## Genel kurallar

1. Yer tutucu, iç not ve uydurma bilgi yok. Doğrulanmamış noktalar sohbette listelenir.
2. Uzun tire yok; virgül, iki nokta, kısa tire (`-`) ya da ayrı cümle kullanılır.
3. Gereksiz sayfa sonu yok; PDF dışa aktarımı ayrıca kontrol edilir.
4. Sayı ve ad tutarlılığı: aynı kavram aynı sayıyla, aynı ürün aynı yazımla geçer.
5. Müşteri belgelerinde tedarikçi, alt yüklenici veya iç proje kod adları yalnızca kullanıcı açıkça onayladıysa geçer.
6. Farklı şirketlerin veya ürünlerin verileri birbirine karıştırılmaz.
7. Belge dili hedef okurun dilidir.

## Kanonik yazımları yapılandırma

Şirkete veya projeye özel yazımlar plugin içine sabit yazılmaz. Proje kökündeki `.z2o-cowork/canonical-names.json` dosyasında tutulur (`teslim_kontrol.py` bu dosyayı otomatik okur; istenirse `--kanonik <dosya>` ile verilir):

```json
{
  "rules": [
    {
      "pattern": "\\b(?:Acmecloud|ACMECLOUD)\\b",
      "canonical": "AcmeCloud",
      "note": "ürün adı yazımı"
    }
  ]
}
```

## Yasak terimleri yapılandırma

Müşteriye özel yasak terimler `.z2o-cowork/yasak-terimler.txt` içinde tutulur (satır başına bir terim, regex için `re:` öneki) ve otomatik veya `--yasak <dosya>` ile yüklenir.
