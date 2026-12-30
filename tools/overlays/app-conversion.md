## the user's subscription apps

- SleepSpark runs paywalls on Superwall and subscriptions on RevenueCat; project IDs are in `memory-graph/entities/dream-chaser.md`. FlowYoga is also a subscription app; check its entity file for the current stack before recommending tools.
- Paywall experiments: build variants in Superwall (paywall, placement, audience), change one variable per test, and fix the primary metric (trial start rate or paid conversion per install) and the minimum run time before the test starts. Superwall's paywall experiment documentation is the reference for setup details.
- Revenue and trial numbers come from RevenueCat or App Store Connect exports that the user provides; neither is connected to Cowork, so ask for an export when numbers are needed.
- Children's apps (KidMove, MathHop): no dark patterns, a parental gate before any purchase or external link, and the App Store rules for the Kids category (Review Guideline 1.3) apply. Flag any tactic that could conflict with them.
