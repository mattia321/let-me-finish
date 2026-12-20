# Deep Opus review of the blind panel's top 5

**Final pick:** Let Me Finish: A Voice Assistant That Waits for People Who Stutter — **runner-up:** Blind Spot: A Privacy Check for Photos Blind People Send to AI

WP plays directly to the builder's demonstrated audio-ML strength: frozen speech encoder, small causal head, synthetic-to-real augmentation. It targets a sympathetic, documented failure in a social-good track with a clean baseline and a visceral split-screen demo. Its real risks are SEP-28k recovery, hand-timing the blocks and non-silent blocks, and all three are exposed by the Day-1 logistic-regression gate. ST is the strongest backup if that gate fails, but only if it is reframed as target-aware, since otherwise it blurs exactly what blind users are asking about.

## Let Me Finish: A Voice Assistant That Waits for People Who Stutter (Fable's idea, panel 7.53)
P(top 3 in track): 0.35 · execution risk: medium

**Fatal flaws.** 1) The label scheme probably does not exist in usable form. SEP-28k labels whole 3 s clips (Block, Prolongation, SoundRep, WordRep, Interjection). It gives no block onset or offset times. Many source podcast URLs have also died, so the download script recovers only part of the set. Every real test pause must be found and timed by hand. 300 well-timed pauses is a full day, not half of Day 2. 2) Many blocks are not silent. They contain audible tension, glottal noise or breath, so Silero VAD may never see a 'pause'. The method only covers silent blocks, and the README must say so. 3) There are too few 'done' events in the test set. SEP-28k is podcast monologue, and true turn ends inside held-out clips are rare. Without enough real endings, 'equal median response delay' cannot be measured on real data. You may be forced to measure delay on LibriSpeech, which weakens the headline comparison. 4) The splice does not match the target. Silence spliced at word onsets is not the same as a block that stops mid-word or mid-phoneme. LibriSpeech segment ends are also alignment cut points, not true turn ends, so the 'done' labels are noisy. The GRU may learn 'LibriSpeech read-speech ending prosody' rather than completeness. 5) The domain is wrong. Podcast conversation is not short assistant commands, and the pitch is about assistants. None of these is fatal if stated openly, but the logistic-regression go/no-go test is the real gate. If it is not clearly above the silence-duration feature on real pauses, stop on Day 1.

**How to win.** Get even a small amount of real in-domain data with consent. Ask 3-6 people who stutter (online stuttering communities, r/Stutter, NSA chapters, friends) to record 20 assistant-style commands each. Report cut-off rate on those alongside SEP-28k. Add one short quote from a user. That turns a careful proxy benchmark into a believable product for the impact and presentation criteria.

**Verify on day 1.**
- Apple study (Lea et al., CHI 2023, people who stutter and speech recognition): does it really report some users losing over half their requests to endpointing truncation? Quote the exact figure and context.
- ~1% stuttering prevalence in adults: cite a source.
- SEP-28k license (CC BY-NC?) and how many episodes and Block-labeled clips the download script actually recovers today.
- Whether FluencyBank (TalkBank, free registration) or LibriStutter can serve as a second real or semi-real test source, and their licenses.
- Silero VAD license (MIT) and its behavior on non-silent blocks.
- Whisper-tiny encoder on 3 s inputs: confirm that truncated or padded-input features behave sensibly, and measure the latency of 100 ms polling.

## Before the Water: Block-by-Block Flood Forecasts from New York's Street Sensors (Fable's idea, panel 7.33)
P(top 3 in track): 0.27 · execution risk: high

**Fatal flaws.** 1) The signal is not really in the input. Cloudbursts are hyperlocal, often a few km across, and airport ASOS gauges (LGA, JFK, EWR, Central Park) can be 5-15 km from a sensor. The model will mostly see rain that fell somewhere else. Gauge-adjusted radar (MRMS) is the right input, but it is a heavy pipeline for 6 days. 2) This is nowcasting from past rain, not forecasting. The 60-min horizon needs future rain the model never sees. Persistence plus a per-sensor rain threshold will likely match the TCN at 15 min and lose to nothing at 60 min. 3) The events table only holds floods. False alarms per sensor-month need continuous depth data or a safe 'no event means dry' assumption, plus every rain period with no flood. Without negatives the hit-rate metric is circular. 4) Many FloodNet floods are tidal or coastal and easy to predict from tide. These inflate the metrics unless storm-driven events are reported separately. 5) There are probably few independent 2025-2026 convective storms, so test-set confidence intervals will be wide. 6) There is no cheapest test or day plan, and the work is several data joins with no use of the builder's audio edge.

**How to win.** Replace airport gauges with MRMS radar rainfall at each sensor. Reframe the claim around storm-driven (non-tidal) events, with an honest comparison to persistence. If the TCN does not clearly beat the rain-threshold baseline, the project is a dashboard.

**Verify on day 1.**
- NYC Open Data 'FloodNet: Street Flooding Events': the 3,829-event count, its update cadence, whether depth profiles are included, and the license.
- Whether continuous raw FloodNet depth data (FloodNet API or dashboard) is public, for negatives and live updates.
- IEM ASOS 1-minute precipitation coverage and gaps for KNYC, KLGA, KJFK, KEWR in 2019-2026.
- NOAA CO-OPS station 8518750 (The Battery) data access.
- NWS flash flood warning archive (IEM VTEC shapefiles) for the warning baseline.
- The number of distinct storm days in 2025-2026 with FloodNet events.

## Blind Spot: A Privacy Check for Photos Blind People Send to AI (Fable's idea, panel 7.27)
P(top 3 in track): 0.3 · execution risk: high

**Fatal flaws.** 1) The core concept collides with the user's goal. Blind people photograph mail, pill bottles and statements precisely to have the private content read. Blurring the address or prescription label removes the answer. VizWiz-Priv found private content is often the subject of the question. The tool must tell the target object apart from incidental private items, or ask the user's intent, or it will be useless and a judge will spot this in one sentence. 2) The training data may already be sanitized. In the public VizWiz release, private regions were obfuscated or masked. Using it for pseudo-labels or as 'ordinary' negatives teaches the model about fill artifacts, and 'private' items will be missing from exactly the photos you rely on. 3) The label spaces do not line up. The Visual Redactions attributes, the BIV-Priv-Seg categories and the teacher's prompts all differ, so expect lossy mapping and category-specific failures. 4) BIV-Priv-Seg photos are staged with props by blind photographers. Say this. 5) Delivery is a mismatch. Real users use Be My Eyes or Seeing AI, not a browser page, so the adoption story is weak. 6) A large job for 6 days, and outside the builder's strongest area (audio): Grounding DINO plus SAM pseudo-labeling, segmentation training, ONNX web export and a phone camera UX.

**How to win.** Make the tool target-aware. Let the user state or speak the intent ('read this letter'), keep the target, and flag only incidental private items: 'You asked about the letter; there is also a bank card at bottom right.' Evaluate it on VizWiz-Priv questions. This removes the obvious objection and makes it the most original take in the track.

**Verify on day 1.**
- BIV-Priv-Seg: public availability (request form?), size (~1k images), the 16 categories, mask format, license.
- Visual Redactions Dataset (Orekondy et al. 2018): 8.5k images, 24 attributes, download availability and research-only license.
- VizWiz license (CC BY 4.0?) and whether public images have private regions masked (VizWiz-Priv).
- The 'about one in ten photos contain private content' figure: source and exact number (VizWiz-Priv, Gurari et al. CVPR 2019).
- Grounding DINO and SAM licenses (Apache-2.0) and their runtime on a 16 GB GPU for several thousand images.
- MobileNetV3 segmentation runtime in onnxruntime-web on a mid-range phone.

## Where Was This Taken? A Geolocation Leak Auditor That Masks Only What Gives You Away (pipeline top 7, panel 7.13)
P(top 3 in track): 0.17 · execution risk: high

**Fatal flaws.** 1) It defeats the wrong attacker. The real stalking threat is a frontier vision-language model or a GeoGuessr-level human reading signs, plates, vegetation and architecture. Fooling GeoCLIP, and StreetCLIP as the 'held-out' attacker, with 4% of pixels proves little, since both are CLIP-family models with similar failure modes. A VLM will likely still read the context. 2) The demo is cherry-picked. GeoCLIP is street-level accurate (1 km) on only a small fraction of Im2GPS3k, so 'within 1 km' is rare and most photos have little precise location to hide. A 900 km jump is not representative. 3) Training a mask network through an inpainting model is hard: it is non-differentiable or very costly. Without that, this collapses into adversarial perturbation or saliency plus inpainting. 4) The data is a mismatch. OSV-5000 is street view, not selfies, and StreetCLIP is weak on personal photos. 5) It is too big for 6 days with no plan. It is also far from the builder's skills, and prior geo-privacy and adversarial anti-geolocation work exists.

**How to win.** Drop the learned mask network. Use occlusion-saliency plus inpainting, and evaluate against a held-out frontier VLM geolocator as the main attacker, honestly reporting where masking fails. The credible story is 'audit what leaks', not 'make you safe'.

**Verify on day 1.**
- GeoCLIP weights and license, and its published Im2GPS3k accuracy at the 1 km, 25 km and 200 km thresholds.
- StreetCLIP availability and license.
- OSV-5000 and Im2GPS3k/YFCC download availability and licenses.
- Prior work on adversarial or obfuscation defenses against image geolocation (to position novelty).

## RoomMask: Audit and Scrub the Room Fingerprint in Your Voice Notes (Claude's idea, panel 7.07)
P(top 3 in track): 0.2 · execution risk: medium

**Fatal flaws.** 1) The threat model is niche, and judges may not believe room-based linking of voice notes is a real attack. Impact will score low unless a concrete persona (a source talking to a journalist) and prior acoustic-environment forensics work are cited. 2) There are very few real test rooms. ACE has about 7 rooms and BUT ReverbDB about 9. dEchorate is ONE room in different configurations, so it does not count as distinct rooms. AUROC on fewer than 20 rooms has huge confidence intervals, and microphone, position and noise differences confound same-room linking. 3) The adaptive attacker will probably win. Single-channel WPE leaves early reflections and coloration that survive random re-reverb, so 'drops toward chance' is unlikely. Also, re-reverberating a clip makes it sound worse and may raise WER. 4) The rule on substantial building during the event is a risk. The 200k-RIR pipeline was built this week, before the event, so it must be disclosed or rebuilt. 5) There is minor anti-forensics dual use.

**How to win.** Make the adaptive-attacker result the headline: an honest 'here is how much room linkability survives' benchmark. Add real rooms from crowd-recorded voice notes (record yourself and friends in 10-20 rooms). This makes the evaluation credible.

**Verify on day 1.**
- ACE Challenge corpus: number of rooms, recorded speech availability, license.
- BUT ReverbDB: number of rooms, retransmitted speech availability, license.
- dEchorate: confirm it is a single room with ~11 configurations.
- nara_wpe single-channel dereverberation quality on real rooms.
- ForgeHacks rules on reusing code or data pipelines built before Dec 20.
