# E-Commerce, DTC & Marketplace Compliance (TR Law 6502 & EU Omnibus)

Operational readiness checklist for online stores, digital subscriptions, and marketplace sellers operating in Türkiye and/or the EU. Not legal advice.

## 1. Price Reductions & Promotional Claims

| Rule Area | Türkiye (Law 6502 & Yönetmelik) | EU (Omnibus Directive 98/6/EC Art. 6a) | Safe Combined Standard |
|---|---|---|---|
| Reference ("was") price | Lowest price applied in the last 10 days (for goods) before the discount | Lowest price applied in the last 30 days before the discount | Base cross-market discounts on the 30-day lowest price and log price history |
| Campaign dates & stock | State start/end dates and stock limits clearly | False scarcity ("only today" when recurring) is per-se unfair (UCPD Annex I/7) | Always show real end timestamp + timezone; never fake countdown timers |
| Drip pricing | Total payable price (taxes, mandatory fees) upfront | Total price including mandatory fees upfront | Show all mandatory fees and shipping thresholds before checkout |

## 2. Distance Sales, Withdrawal & Cancellation Parity

1. **Pre-contract information (Ön Bilgilendirme Formu & Mesafeli Satış Sözleşmesi):** seller identity, contact, total price, delivery timeline, withdrawal rights (14 days default, with explicit digital-content waiver rules where applicable).
2. **Subscription cancellation parity:** canceling a recurring plan must be as simple and accessible online as subscribing (no hidden phone-only cancel traps or dark-pattern confirmation loops).
3. **Renewal notices:** clearly state trial duration, post-trial renewal price, billing frequency, and how to cancel before charge on the paywall screen (`z2o-pazarlama:app-conversion`).
4. **Consumer reviews:** disclose how reviews are verified; never fabricate, buy, or selectively suppress genuine negative reviews.

## 3. Marketplace & Seller Operations Checklist

- **Invoice & e-commerce registration:** verify ETBİS / MERSİS (TR) or VAT OSS (EU) obligations with an accountant before cross-border launch.
- **Return & defect SLA:** align support macros (`z2o-operasyon:operasyon`) with statutory refund timelines (14-day refund window after withdrawal).
- **Commercial messaging:** honor explicit opt-in consent and İYS (TR Law 6563) / ePrivacy (EU) rules before lifecycle or win-back email/SMS campaigns (`z2o-pazarlama:email-sequence`).
