<!-- adapted from https://github.com/Eronred/aso-skills @ main (8de1ee1) skills/subscription-lifecycle/SKILL.md, skills/web-to-app-funnel/SKILL.md, skills/retention-optimization/SKILL.md (MIT) -->

# Subscription lifecycle after the paywall, web-to-app funnel and retention

Covers what happens after a trial start or purchase in FlowYoga and SleepSpark: trial to paid, renewal, failed payments, cancellation, win-back, refunds, and buying on the web first. Paywall design and paywall tests are in [paywalls.md](paywalls.md); cancel flows and dunning for web-billed subscriptions in `z2o-pazarlama:buyume-deneyleri` (churn-prevention); win-back e-mail copy in `z2o-pazarlama:email-sequence`; formulas in `z2o-strateji:saas-metrics`. Store facts were checked on 2026-10-01 on the pages listed at the end. Numbers come from RevenueCat, App Store Connect or Play Console exports that the user provides; a missing number is asked for, never estimated.

## 1. Stages and the store events that mark them

Read stages from server notifications (or a RevenueCat event export mapped to these rows), not from app opens.

| Aşama | App Store Server Notifications v2 | Google Play RTDN | Erişim |
|---|---|---|---|
| Deneme veya ilk satın alma | SUBSCRIBED (INITIAL_BUY) | SUBSCRIPTION_PURCHASED | Var |
| Yenileme, denemeden sonra ilk ödeme | DID_RENEW | SUBSCRIPTION_RENEWED | Var |
| Otomatik yenileme kapatıldı | DID_CHANGE_RENEWAL_STATUS (AUTO_RENEW_DISABLED) | SUBSCRIPTION_CANCELED | Dönem sonuna kadar |
| Ödeme alınamadı, ek süre | DID_FAIL_TO_RENEW (GRACE_PERIOD) | SUBSCRIPTION_IN_GRACE_PERIOD | Var |
| Ödeme alınamadı, ek süre yok veya bitti | DID_FAIL_TO_RENEW; GRACE_PERIOD_EXPIRED | SUBSCRIPTION_ON_HOLD | Yok (Apple'da tercihe bağlı) |
| Kurtarıldı | DID_RENEW (BILLING_RECOVERY) | SUBSCRIPTION_RECOVERED | Yeniden var |
| Sona erdi | EXPIRED (VOLUNTARY, BILLING_RETRY, PRICE_INCREASE) | SUBSCRIPTION_EXPIRED | Yok |
| Geri döndü | SUBSCRIBED (RESUBSCRIBE) | SUBSCRIPTION_RESTARTED before expiry; SUBSCRIPTION_PURCHASED with a new token after | Var |
| İade | CONSUMPTION_REQUEST, then REFUND or REFUND_DECLINED | SUBSCRIPTION_REVOKED when access is revoked | Kaldırılır |

## 2. Store settings to check once per app

| Ayar | App Store Connect | Play Console |
|---|---|---|
| Ödeme sorununda erişim | Billing Grace Period on: 3, 16 or 28 days, for all renewals or only paid ones; Apple retries for up to 60 days | Grace period keeps access; account hold (no access) defaults to 60 days minus the grace period |
| Ödeme bilgisi güncelleme | System sheet at launch asks for a new payment method (iOS 16.4 and later; can be delayed); link https://apps.apple.com/account/billing | Own in-app message on the grace and on-hold events |
| Aboneliği yönet | showManageSubscriptions in the app or https://apps.apple.com/account/subscriptions; keep the system cancel easy to reach | Pause on by default (1 to 3 months for monthly and annual plans); Resubscribe option per base plan |
| Geri kazanım teklifi | Win-back offers: eligibility by paid duration, time since expiry and time between offers; shown on the App Store, in Apple Account subscription settings, in the app as an automatic sheet, and by direct link | Offers with developer-determined eligibility for lapsed subscribers |
| Diğer teklifler | Introductory offer (one per subscription group), promotional offers for current or former subscribers, offer codes (one-time or custom) | New-customer and upgrade offers |
| Fiyat artışı | Apple notifies subscribers; some increases need opt-in, and without it the subscription expires; existing subscribers can stay on the old price | Separate rules; check Play Console help before any change |

## 3. Stage playbook

1. **Deneme:** the trial exists to reach first value, not to wait for the charge. Plan the trial days around the first completed session and a second one soon after; send a reminder before the first charge with date and price; it costs little and can head off "beklemediğim ücret" reviews. Metrics: trial start rate (trial starts / installs) and trial to paid (first paid / trial starts) on closed cohorts only.
2. **Yenileme:** read renewal by period number for each plan; find the period with the largest drop and work on engagement before it, not after.
3. **İptal:** cancellation happens in the store, so the in-app lever is an "Aboneliği yönet" screen: usage summary, a downgrade or an offer (Apple promotional offer; Play offer with developer-determined eligibility), then the system management sheet. Never hide the system cancel. A one-tap reason question after AUTO_RENEW_DISABLED is optional.
4. **Ödeme hatası:** turn the grace periods on; on the grace event show an in-app banner and a push with the billing link; lock premium only when access ends and keep user data, so recovery restores everything. Metric: recovery rate (recovered / entered grace or billing retry).
5. **Geri kazanım:** by lapse age: a lapsed-user in-app event (`z2o-pazarlama:aso`, arama-reklamlari-cpp.md), the win-back offer (before sending its direct link, check eligibleWinBackOfferIds from Get All Subscription Statuses), e-mail through `z2o-pazarlama:email-sequence`. Start with the softest step. Metric: resubscribe rate by lapse age.
6. **İade:** Apple decides App Store refunds. Answer a CONSUMPTION_REQUEST within 12 hours, and only when the user has consented to sharing consumption data (consent and notice: `z2o-uyum:kvkk-gdpr`). A refund requested inside the app turns auto-renew off. On Google Play users ask Google within 48 hours of purchase and the developer after that; Play Console offers "Refund and revoke" (access ends at once) or "Refund only". Metric: refund rate per paywall variant; a variant that converts more and refunds more is not a winner.
7. **Fiyat artışı:** plan it in `z2o-pazarlama:pricing`; track EXPIRED (PRICE_INCREASE) and cancellations after the notice.

## 4. Web-to-app funnel

| Model | Flow | Use when |
|---|---|---|
| A | Web page, store install, in-app paywall | Default; billing stays with the stores |
| B | Web quiz or landing page, web checkout, install, sign-in with the paid account | Paid social or SEO brings web traffic and the margin justifies running web billing |
| C | Web e-mail capture, install link, in-app paywall | Lower prices; the e-mail is kept for win-back |

| Kural | App Store | Google Play |
|---|---|---|
| Using a web-bought subscription in the app | Allowed when the same items are also offered as in-app purchases in the app (3.1.3(b)) | A consumption-only app may let users sign in and use what they bought elsewhere; purchases inside the app use Play billing unless a program applies |
| Links or buttons to web checkout in the app | US storefront: allowed; other storefronts: not allowed unless a StoreKit External Purchase Link entitlement covers that storefront | US: since 29 Oct 2025 Google does not prohibit links or other in-app payment methods; enrolled programs report transactions and pay fees from 1 Oct 2026. Elsewhere: only through alternative billing or external offers programs in eligible countries |
| Telling users about web prices outside the app | Allowed (3.1.3) | Allowed in the US; elsewhere check the Payments policy |

Model B steps:
1. Landing page or quiz (`z2o-pazarlama:page-cro`); collect the e-mail with a KVKK notice and consent (`z2o-uyum:kvkk-gdpr`); web sales terms and cancellation rules go to `z2o-uyum:sozlesme-hukuk` before launch.
2. Web checkout creates the account with the same e-mail; the back end records the entitlement.
3. Success page: Smart App Banner (`<meta name="apple-itunes-app" content="app-id=..., app-argument=...">`, Safari), store badges and a QR code for desktop buyers; pass context through app-argument or a universal link.
4. In the app: the first screen offers "Satın aldım, giriş yap" before any paywall; every paywall checks the entitlement first; restore stays visible.
5. Measure each step: visit, quiz start, e-mail, checkout, paid, install, sign-in, activation. Keep web revenue (payment provider) and store revenue (App Store Connect, Play Console) in separate columns, and count a person once even if they pay in both.

## 5. Retention levers

| Kaldıraç | Ne zaman | Ölçüt |
|---|---|---|
| First value in the first session ([minimum-path-to-value.md](minimum-path-to-value.md)) | Install day | Activation rate, D1 |
| Habit: reminders at the user's chosen time, streaks, a weekly progress summary | Days 1 to 30 | D7, D30, sessions per week |
| New content and in-app events | Monthly | Returning users, event opens |
| Plan fit: annual default, cross-grade or downgrade within the subscription group | Before renewal | Renewal rate |
| Billing recovery | Failed payment | Recovery rate |
| Win-back | After expiry | Resubscribe rate |

Read every rate on cohorts (install month, plan, channel, paywall variant) and compute it from summed counts; never average rates across cohorts or days.

## Checked on 2026-10-01

- Apple: https://developer.apple.com/app-store/subscriptions/, https://developer.apple.com/documentation/appstoreservernotifications/notificationtype, https://developer.apple.com/documentation/storekit/handling-subscriptions-billing
- Apple: https://developer.apple.com/documentation/storekit/supporting-win-back-offers-in-your-app, https://developer.apple.com/documentation/storekit/handling-refund-notifications, https://developer.apple.com/documentation/appstoreserverapi/send-consumption-information
- Apple: https://developer.apple.com/app-store/review/guidelines/ (3.1.1(a), 3.1.3, 3.1.3(b)), https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners
- Google Play: https://developer.android.com/google/play/billing/lifecycle/subscriptions, https://support.google.com/googleplay/android-developer/answer/140504, https://support.google.com/googleplay/android-developer/answer/16631229
- Google Play: https://support.google.com/googleplay/android-developer/answer/2741495, https://support.google.com/googleplay/answer/15574897, https://support.google.com/googleplay/android-developer/answer/9858738
- Google Play: https://support.google.com/googleplay/android-developer/answer/10281818 (consumption-only apps), https://support.google.com/googleplay/android-developer/answer/15582165 (US changes)
