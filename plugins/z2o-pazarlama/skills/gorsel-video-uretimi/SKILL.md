---
name: gorsel-video-uretimi
description: "Marketing images & short-form Reels/TikTok videos: Higgsfield prompts, storyboards, ad creatives. TR: görsel üret, video üret, Reels."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Görsel ve video üretimi (Higgsfield)

In Cowork, Higgsfield replaces the nano-banana CLI, which only runs on the user's computer in Claude Code. Higgsfield is a remote connector (`https://mcp.higgsfield.ai/mcp`, OAuth) that gives access to several image and video models from one account.

**Context first (the user's portfolio):** identify the product, read `.z2o-cowork/project-routing.md` and the entity file, and take colors, tone and taglines from the voice card via `z2o-core:marka-sesi`.

## Step 1: check the connector

List the Higgsfield tools available in this session (generation, model list, job status, asset download). If there are none, say that the Higgsfield connector is not connected (Settings, Connectors, custom connector) and deliver a prompt pack instead: prompts, model suggestion, sizes, and a test plan the user can run later.

## Step 2: plan before spending credits

Every generation through the connector costs Higgsfield credits, including models that are "unlimited" on the Higgsfield website. Before generating:

1. State the plan in one table: asset, platform and size, model, variants, estimated credits if the tool reports them.
2. Default batch: 2 variants per concept, still images before video, one concept per ad test cell.
3. Ask for approval before batches above 4 images, any video, or any upscale. In scheduled runs never generate; prepare prompts only.

## Step 3: write prompts that survive production

- Structure: subject, action, composition and camera, lighting, style, brand colors (hex from the card when available), background, negative constraints.
- Text in images: keep headlines out of the generation unless the model is strong at typography; add copy in design or post-production and keep the copy from `z2o-pazarlama:copywriting`.
- Consistency: reuse a reference image or seed for a series; record them.
- Product, fashion and portrait photo prompt templates (DermSense, EventFlow, FlowYoga): [references/image-prompts.md](references/image-prompts.md).
- Short-form Reels, TikTok and Shorts 5-role pipeline (hooks, retention storyboard, 9:16 safe zones, captions, claims): [references/reels-kisa-video.md](references/reels-kisa-video.md).
- Model choice and prompt craft: [references/image.md](references/image.md) and [references/image/ai-image-prompting.md](references/image/ai-image-prompting.md) for stills; [references/video.md](references/video.md), [references/video/ai-video-prompting.md](references/video/ai-video-prompting.md) and [references/video/edit-anatomy.md](references/video/edit-anatomy.md) for video. Those files compare tools outside Higgsfield; use them for technique and pick the closest model Higgsfield offers. Programmatic video tools they mention (Remotion, HyperFrames) belong to the Claude Code track, not Cowork.

## Step 4: sizes

| Use | Size |
|---|---|
| App Store screenshots | Check `z2o-pazarlama:aso` references (apple-specs.md) for current device sizes |
| Meta and Instagram feed | 1080x1080 or 1080x1350 |
| Stories, Reels, TikTok | 1080x1920 (9:16) |
| LinkedIn single image | 1200x627 |

Platform specs change; confirm against `z2o-pazarlama:paid-ads` references (ad-creative/platform-specs.md) or the platform's help page before a campaign.

## Step 5: save and record

- Save outputs into the project folder on the user's computer: `<Proje>/Gorseller/<urun>_<kanal>_<konsept>_v<n>.<ext>`.
- Next to each batch, write `<batch>_uretim.md`: date, model, prompt, seed or reference, credits used, and which files were chosen.

## Red lines

- Never upload or generate identifiable images of children (KidMove, MathHop) or real customers; use illustration or approved stock.
- Never upload customer documents, Restricted/Confidential material or anything under NDA as a reference image.
- No real person's likeness without written consent; no fake testimonials, fake app ratings or fake before and after results.
- Health or skin claims in DermSense visuals must match what the entity file says the product can prove.

## Kit notes (z2o-cowork-kit)

- Write to the user in Turkish. No em dashes.
- Before handing over a file set, run `z2o-core:teslim-kontrolu` on any text deliverable (briefs, captions).

**Related kit skills:** `z2o-pazarlama:paid-ads`, `z2o-pazarlama:aso`, `z2o-pazarlama:sosyal-medya`, `z2o-core:marka-sesi`
