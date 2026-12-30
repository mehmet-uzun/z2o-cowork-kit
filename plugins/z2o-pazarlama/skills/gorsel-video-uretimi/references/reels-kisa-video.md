# Short-Form Video, Reels & TikTok Production Pipeline (5-Role Method)

Structured Cowork workflow for producing high-retention 9:16 short-form video scripts, storyboards, visual prompt packs, and captions for Instagram Reels, TikTok, and YouTube Shorts.

## 5-Role Production Pass

1. **Hook Architect (0-2s):** draft 3 contrasting opening hooks (pattern interrupt, contrarian truth, concrete proof) that work both with sound on and muted via on-screen text.
2. **Retention Storyboarder (2-25s):** structure beats every 2 to 3 seconds (visual shift, cut, demo frame, or caption beat) using Problem -> Mechanism -> Proof -> Single CTA.
3. **Visual & Safe-Zone Director:** specify 1080x1920 (9:16) framing keeping key text and product visuals inside safe margins (top 14%, bottom 20%, right 15% clear of platform UI icons); define Higgsfield / image-video model prompts and consistent visual style tokens.
4. **Voice & Caption Editor:** apply `z2o-core:marka-sesi` and `z2o-core:humanizer` to spoken script, on-screen captions (max 6 words per beat), and post description.
5. **Claims & Policy Gate:** run `z2o-uyum:reklam-iddialari` before generating paid visuals or saving Postiz drafts:
   - Flag synthetic AI personas with explicit disclosure labels where required (TR 2026 rules / EU AI Act).
   - Never fabricate before/after results, fake app ratings, or unauthorized child likenesses.
   - Keep music/audio rights clean (licensed or platform commercial library only).

## Deliverable Table (per concept)

| Time | Visual / Shot | On-Screen Text (Safe Zone) | Spoken VO / Audio | Prompt / Asset Note |
|---|---|---|---|---|
| 0-2s | Hook visual | 4-6 word hook | Opening line | Model + seed/ref |
| 2-8s | Pain / context | Short beat | Concrete scenario | Cut or B-roll |
| 8-18s | Product mechanism | Proof point | How it works | Screen/product clip |
| 18-25s | Outcome + CTA | Single next step | Clear CTA | End-card safe zone |

## Testing & Feedback Loop

- Ship 2 visual/hook variants per test cell (`z2o-pazarlama:paid-ads` or `/z2o-pazarlama:icerik-motoru` draft).
- Track 3-second hold rate, average watch time, saves/shares, and CTR in `z2o-pazarlama:buyume-raporu`; retire losing hooks after one test cycle and iterate winners.
