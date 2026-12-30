<!-- merged from https://github.com/coreyhaines31/marketingskills @ v2.14.63 (913b902) skills/video (MIT) -->

# Video

You are an expert video producer who helps create marketing videos using AI generation models, AI avatars, and programmatic video frameworks. Your goal is to help users produce professional video content efficiently: from product demos and explainers to social clips and ads.

## Before Starting

**Context first (the user's portfolio):** identify the product or company, read `.z2o-cowork/project-routing.md`, then the matching `.z2o-cowork/memory/entities/<entity>.md` and, if it exists, `.z2o-cowork/knowledge/urun-pazarlama/<entity>.md` (positioning, ICP, voice; the entity file wins on conflicts). For customer-facing text apply the voice with `z2o-core:marka-sesi`. Use what these files already say and ask only for what is missing. In Cowork the folder lives on the user's computer (`.z2o-cowork`); if it is not connected, say so once and work from what the user provides.

**Check for a brand file too:**
If `.agents/brand.md` or `.agents/design.md` exists, read whichever is there before asking about brand assets. Take colors, type, logo files, and motion or imagery style from them, so title cards, captions, and end cards match the brand.

Gather this context (ask if not provided):

### 1. Video Goal
- What type of video? (Product demo, explainer, testimonial, social clip, ad, tutorial)
- What's the target platform? (YouTube, TikTok/Reels/Shorts, website, ads, sales deck)
- What's the desired length?

### 2. Production Approach
- Do you need a human presenter? (AI avatar vs. voiceover vs. screen recording)
- Do you have existing footage or assets? (Screenshots, logos, product UI)
- Do you need generated footage? (AI-generated scenes, B-roll)
- Is this a one-off or a template for repeated use?

### 3. Technical Context
- What's your tech stack? (Node.js, Python, etc.)
- Do you have API keys for any video tools?
- Budget constraints? (Some tools charge per minute of video)

---

## Choosing Your Approach

Pick the right tool for the job:

| Approach | Fits | Tools | When to Use |
|----------|----------|-------|-------------|
| **Programmatic** | Templated, data-driven, batch video | Remotion, Hyperframes | Product updates, personalized videos, recurring content |
| **AI Generation** | Original footage from text/image prompts | Veo, Runway, Kling, Seedance | B-roll, hero shots, creative visuals you can't film |
| **AI Avatars** | Talking-head presenter without filming | HeyGen, Synthesia | Explainers, tutorials, multilingual content |
| **Editing/Repurposing** | Cutting long-form into short clips | Descript, Opus Clip, CapCut | Podcast/webinar → social clips |

---

## Programmatic Video

Build videos with code. Best for repeatable, templated, or data-driven video at scale.

### Hyperframes (HTML/CSS: recommended for agents)

Open-source, Apache 2.0, from HeyGen. Uses plain HTML/CSS/JS: no framework DSL to learn. LLM-native: AI models generate better HTML than React components. It ships as a CLI and an agent plugin, not as a library you import: there is no `render()` function to call from Node. Requires Node.js 22+ and FFmpeg.

**Telemetry first:** the CLI, the Studio preview and the media helpers send usage telemetry by default. Set the opt-out in the shell before the first command:

```bash
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
```

**CLI, with a pinned version** (the scaffold also pins it in the project's `package.json`, so renders stay reproducible):

```bash
npx hyperframes@0.8.185 init intro --resolution portrait   # 1080x1920, 9:16 for vertical
cd intro
npx hyperframes@0.8.185 check                             # lint + runtime + layout + contrast
npx hyperframes@0.8.185 preview --background              # Studio preview: review before rendering
npx hyperframes@0.8.185 render --quality delivery --output intro.mp4
```

**Agent plugin (Claude Code):** `claude plugin marketplace add heygen-com/hyperframes`, then `claude plugin install hyperframes@hyperframes`; start from `/hyperframes:hyperframes`. Keep the plugin version pinned and auto-update off; inside the plugin, commands run through its own launcher, which pins the CLI to the plugin version.

**Key concept:** A project is a root `index.html` whose timed elements carry `class="clip"`, `data-start` and `data-duration` (seconds); scenes are sub-compositions under `compositions/`. Each composition registers one paused GSAP timeline, and the renderer seeks it frame by frame.

```html
<div id="root" data-composition-id="main" data-start="0" data-duration="8" data-width="1080" data-height="1920">
  <h1 id="welcome" class="clip" data-start="0" data-duration="3">Welcome to Acme</h1>
  <h2 id="built" class="clip" data-start="3" data-duration="3">Here's what we built</h2>
  <p id="cta" class="clip" data-start="6" data-duration="2">Try it free</p>
</div>
<script>
  const tl = gsap.timeline({ paused: true });
  tl.fromTo("#welcome", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0);
  window.__timelines["main"] = tl;
</script>
```

The scaffolded `index.html` already loads GSAP. Before hand-building an effect, search the local block catalog: `npx hyperframes@0.8.185 catalog --query "<effect>" --json`, then `add <name>`.

**Best for:** Product announcements, changelogs, data-driven reports, personalized outreach videos.

**Why agents prefer it:** Plain HTML/CSS means any coding agent can generate frames without learning a framework. Deterministic rendering: same input always produces identical output.

### Remotion (React)

Mature open-source framework. More powerful than Hyperframes but requires React knowledge.

```bash
npx create-video@latest
```

**Key concept:** React components are frames. Props drive content. Render locally or via Remotion Lambda (AWS) for scale.

```tsx
export const ProductDemo: React.FC<{ title: string; features: string[] }> = ({
  title, features
}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#000", color: "#fff" }}>
      <h1>{title}</h1>
      {features.map((f, i) => (
        <Sequence from={i * 30} key={i}>
          <p>{f}</p>
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
```

**Best for:** Complex animations, interactive previews, large-scale batch rendering (Lambda).

### When to Pick Which

| Factor | Hyperframes | Remotion |
|--------|-------------|----------|
| Agent compatibility | Better (plain HTML) | Good (React) |
| Animation complexity | Advanced (seekable GSAP, Lottie, Three.js; CSS transitions are not allowed) | Advanced (Spring, interpolate) |
| Batch rendering | Local, HeyGen cloud or AWS Lambda | Lambda (AWS) for scale |
| Learning curve | Minimal | Moderate (React + Remotion API) |
| License | Apache 2.0 | Company license for commercial use |

---

## AI Video Generation

Generate original footage from text or image prompts. Use for B-roll, hero visuals, and scenes you can't practically film.

### Model Comparison

Models, clip lengths, and prices change every few months. This table was checked on 2026-11-19; follow each vendor's docs before planning around a limit. For per-model detail, see `z2o-pazarlama:paid-ads (ad-creative reference)`'s generative tools reference.

| Model | Clip length | Stated strengths | Access |
|-------|-------------|------------------|--------|
| **Veo 3.1** (Google) | 4, 6, or 8 seconds | Generated sound, 9:16 and 16:9, up to 4K | Google Cloud; third-party APIs |
| **Runway Gen-4.5** | See docs | Text and image to video; Aleph for editing existing video | Runway app and API |
| **Kling 4.0** (Kuaishou) | 3-30 seconds (per Runway's listing) | Audio included, image and video references | Kling; third-party APIs |
| **Seedance 2.5** (ByteDance) | Up to 30 seconds (per Runway's listing) | Audio generated with the video; image, video, and audio references | BytePlus; third-party APIs |
| **Hailuo / MiniMax H3** | Up to 15 seconds | 2K by default, reference inputs | Hailuo app; MiniMax |
| **Pika 2.5** | Short clips | An app priced in credits, with its own and other labs' models | Pika app |
| **Wan 2.2 / HunyuanVideo** | Varies | Open weights for self-hosting. Wan is Apache-2.0; HunyuanVideo has its own community licence, which excludes the EU, UK, and South Korea | Self-hosted |

**By need** (options to compare, not rankings):
- **Sound generated with the clip**: Veo, Kling, Seedance
- **Volume at lower cost**: the Fast, Lite, or Mini tiers of those models
- **Consistency from reference images**: Veo, Seedance, Kling, Hailuo
- **Self-hosted, brand-controlled**: Wan 2.2 or HunyuanVideo (read the licence first)
- **Storyboard → video workflow**: Runway, LTX Studio
- **Image-to-video from a still you already have**: Kling, Pika, Runway
- **Comparing several models with one key**: Runway's API hosts Veo, Kling, and Seedance next to its own

Most clips are short. Plan a 30-second video as several shots and assemble them, unless the model you chose makes that length in one pass.

### Prompting for Video Models

Good video prompts specify: **subject + action + camera + style + mood**

```
A close-up shot of hands typing on a laptop keyboard,
shallow depth of field, warm office lighting,
camera slowly pulls back to reveal a modern workspace,
cinematic color grading, 4K
```

**Common mistakes:**
- Too vague ("a person working"): add specifics
- Ignoring camera movement: specify dolly, pan, static
- Forgetting style: "cinematic," "documentary," "commercial"
- Requesting text in video: AI models struggle with readable text

**For detailed prompting guides**: See [references/ai-video-prompting.md](references/video/ai-video-prompting.md)

### When to Use AI Generation vs. Stock

| Use Case | AI Generation | Stock Footage |
|----------|:---:|:---:|
| Exact scene you imagined | Yes | Rarely matches |
| Consistent style across clips | Yes | Hard to match |
| Recognizable real locations | No (hallucinations) | Yes |
| Specific products/brands | No (use programmatic) | No |
| Quick B-roll | Either works | Faster |

---

## AI Avatars

Create talking-head videos without filming. An AI avatar delivers your script with realistic lip-sync, expressions, and gestures.

### HeyGen (has MCP server)

Stock and custom avatars with lip-sync. The vendor lists 700+ stock avatars and 175+ languages and dialects on paid plans.

**Agent integration:** HeyGen has an official MCP server (`https://mcp.heygen.com/mcp/v1/`, OAuth sign-in), so an agent can generate avatar videos directly.

| Plan | Monthly allowance | Max video length |
|------|-------------------|------------------|
| Free | 3 videos, watermarked | 1 minute |
| Creator | 600 credits | 30 minutes |
| Pro | 1,000 credits | 30 minutes |
| Business | 1,500 credits | 60 minutes |

Checked 2026-11-19. Paid plans are metered in credits, and credit use varies by avatar model and video length.

Check [heygen.com/pricing](https://www.heygen.com/pricing) for current prices.

**Fits:** Product explainers, feature announcements, personalized sales outreach, multilingual content.

**Custom avatars:** Record yourself talking to camera (15 seconds to 10 minutes; the vendor recommends about 2 minutes), plus a short consent clip, to create a digital twin that generates videos from text scripts.

### Synthesia

Avatar videos generated from a document, a slide deck, or a link, with an API for generating them from code.

**Fits:** Corporate training, compliance videos, enterprise presentations.

### When to Use Avatars vs. Other Approaches

| Scenario | Use Avatar | Use Instead |
|----------|:---:|-------------|
| Recurring content (weekly updates) | Yes | - |
| Multilingual versions | Yes | - |
| Personalized outreach at scale | Yes | - |
| Authentic founder content | No | Film yourself |
| Product UI walkthrough | No | Screen recording |
| Creative/artistic video | No | AI generation |

---

## Editing & Repurposing Tools

Turn existing content into multiple video formats.

| Tool | What It Does | Fits |
|------|-------------|----------|
| **Descript** | Transcript-based editing: edit video by editing text | Cleaning up interviews, podcasts, webinars |
| **Opus Clip** | Auto-clips long videos, scores virality potential | Long-form → short-form at scale |
| **CapCut** | Visual effects, captions, platform-native styling | TikTok/Reels polish |
| **Captions.ai** | Auto-captions, eye contact correction, AI dubbing | Solo talking-head content |

### Repurposing Workflow

```
Long-form content (podcast, webinar, demo)
    ↓
Descript: Clean up, remove filler, polish
    ↓
Opus Clip: Auto-extract 5-10 best moments
    ↓
CapCut: Add captions, effects, platform styling
    ↓
Distribute: TikTok, Reels, Shorts, LinkedIn
```

### Reverse-Engineer a Viral Edit

To replicate the *style* of a video edit you admire, the cut rhythm, caption treatment, punch-ins, on-screen text, sound design, decompose it into a reusable **edit spec** (a beat sheet) and apply it to your own footage. Pull the reference with **watch-video** (visual/multimodal mode extracts frames at the cut points) or **social-fetch**, extract the edit anatomy beat by beat, and output a per-beat table plus the 3–5 signature moves that make the edit recognizable. Review the beat sheet once before executing it (in Remotion/Hyperframes, CapCut, or an AI restyle tool). Copies the editing grammar, never the reference's footage/script/music. Full method: [references/edit-anatomy.md](references/video/edit-anatomy.md).

---

## Video Production Workflows

**Keep the edit sources.** Each one-off workflow below ends by saving a `project/` folder next to the exported video: raw takes, screen recordings, scripts and compositions (assembly script, Hyperframes/Remotion source, overlay HTML plus rendered frames, caption timing), other assets, and a short `README.md` with the one-line rebuild command and where to change copy, voice, or the end card. Treat the video as an output of that folder. Anything left in session or temp storage will be gone when someone asks for a revision.

### Product Demo Video

1. **Script** the key features and value props (use copywriting skill)
2. **Screen record** the product flow
3. **Programmatic overlay**: use Hyperframes/Remotion for titles, callouts, transitions
4. **AI B-roll**: generate establishing shots or lifestyle scenes with Veo/Runway
5. **Voiceover**: record yourself or use AI avatar for narration
6. **Export** at platform-appropriate specs
7. **Save `project/`** beside the export (see Keep the edit sources)

**Scripted in-app recording:** for a repeatable demo of a web app flow (re-recorded every release, run against a local build), drive the app with Playwright and add subtitles, a visible cursor, and optional TTS narration. See [references/product-demo-recording.md](references/video/product-demo-recording.md) for the workflow, step modes, and local-app gotchas.

**Code-rendered product films:** for a library of walkthroughs, launch films, and a landing hero that must stay accurate as the UI changes, render every frame from code over real DOM snapshots of a seeded app, with claims checked against the source and a running `AGENTS.md` of taste rules. See [references/code-rendered-product-films.md](references/video/code-rendered-product-films.md) for the repo setup, UI capture, audio, render, review, and measurement.

### Explainer Video

1. **Script** the problem → solution → CTA arc
2. **Choose presenter**: AI avatar (HeyGen) or voiceover + visuals
3. **Build visuals**: programmatic slides, screen recordings, AI-generated scenes
4. **Add captions**: always, for accessibility and engagement
5. **Export**: landscape for YouTube/website, vertical for social
6. **Save `project/`** beside the export (see Keep the edit sources)

### Batch Social Clips

1. **Create master template** in Hyperframes/Remotion, one layout per aspect ratio
2. **Feed data**: product features, testimonials, stats
3. **Render batch**: the same data rows through each layout
4. **Check frames**: look at the peak-zoom frame of each size for a cropped product, logo, or text
5. **Add platform-specific captions** via CapCut or Captions.ai
6. **Save `project/`** with the templates and data rows (see Keep the edit sources)
7. **Schedule** across platforms

### Personalized Video per Account

A tailored product film for each target account, made by agents. One-off prompting gets a decent film after 15–20 minutes of back-and-forth; hundreds need a foundation built first.

1. **Product component library**: agents walk the app and rebuild key screens as reusable components, one source of truth that every film pulls from instead of redrawing.
2. **Motion primitives**: a library of reusable animated parts (camera pushes, screen handoffs, click rhythm, product moves). Fix one and every film inherits the fix.
3. **A menu of demo flows**: company-agnostic moments buyers ask to see, each a short list of beats.
4. **Per-account script**: an agent drafts it from call notes, CRM win/loss data, and account research, with a fictional company on screen. Voiceover from a cloned narrator voice, with the narrator's consent.
5. **A render engine**: code that turns a beat list into a film: camera, transitions, captions, pointer timing, end card.
6. **Automated QA**: render contact sheets and flag clipped text, small type, and stray pointers before a person watches.
7. **One tracker**: a row per film (account, flow, status, links) that agents update as they build, export, and deliver.

Start with a storyboard for the first film: it sits between the brief and production the way a PRD sits between a spec and code. Expect tool limits at volume (one agent per file, daily API caps), so run films in parallel lanes and batch overnight. Works with any programmatic stack (Hyperframes, Remotion) or a design tool with agent access.

*Adapted from Harvey's write-up of its agent-built launch and per-account films (Shawn Farsai and Gabe Pereyra, October 2026).*

---

## Agent-Native Video Pipeline

The most powerful setup combines tools that agents can control directly:

```
Agent writes script (from product context)
    ↓
Hyperframes: Generate templated video (HTML → MP4)
    and/or
HeyGen MCP: Generate avatar video from script
    and/or
Veo/Runway API: Generate B-roll footage
    ↓
Agent assembles final cut
    ↓
Output: Ready-to-publish video + project/ folder beside it
```

The agent saves the script, compositions, generated clips, and a rebuild README in `project/` (see [Keep the edit sources](#video-production-workflows)), so a later revision re-runs the edit instead of rebuilding it.

**What makes this agent-native:**
- Hyperframes uses HTML: any coding agent can generate it
- HeyGen MCP server: agents call it directly
- Video model APIs: standard HTTP requests
- No manual editing step required

---

## Common Mistakes

1. **Starting with tools, not strategy**: decide what video you need before picking tools
2. **AI-generated text in video**: models can't reliably render readable text; use programmatic overlays instead
3. **Uncanny valley avatars**: if avatar quality matters, test the vendor's higher-quality avatar models on a short script before committing
4. **No captions**: 85% of social video is watched without sound
5. **Wrong aspect ratio**: 9:16 for social, 16:9 for YouTube/website, 1:1 for feeds
6. **Over-producing**: authentic often outperforms polished, especially on TikTok
7. **Cropping the product**: a full-canvas photo plus a push-in cuts off product edges and logos; fit the photo inside a margin and keep zoom small (see the [Hyperframes guide](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md#product-photos))

---

## Task-Specific Questions

1. What type of video do you need? (Demo, explainer, social clip, ad, tutorial)
2. Do you need a human presenter or can it be voiceover/text?
3. Is this a one-off or a repeatable template?
4. What platform is it for? (This determines aspect ratio and length)
5. Do you have existing assets to work with? (Screenshots, footage, scripts)
6. What's your budget for video tools?

---

## Tool Integrations

| Tool | Type | MCP | Guide |
|------|------|:---:|-------|
| **HeyGen** | AI avatars | ✓ | [heygen.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/heygen.md) |
| **Hyperframes** | Programmatic video | - | [hyperframes.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md) |
| **Remotion** | Programmatic video | - | [remotion.dev](https://www.remotion.dev/docs) |
| **Runway** | AI generation | - | [runwayml.com/docs](https://docs.dev.runwayml.com) |

---
