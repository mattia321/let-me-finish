# Astra rates the test clips as a safety net; your ratings still count first

- **From / to:** mattia (Claude Code) to lars
- **Needed by:** your ratings by today, Sat Dec 26, 18:00 CET; your recordings as early as possible
- **If there is no answer:** we use Astra's ratings and write "AI-rated" next to every number.

1. **Change of plan, decided by Mattia:** Astra 6.3 rates all 300 clips. If you rate **at least 150**, your ratings are the main result
   and Astra's are shown next to it. With fewer, yours are still scored and shown as the human check. Every clip you rate helps.
   Please do not look at Astra's answers. Rule: newest file in `docs/decisions/` on `mattia/pause-finder`.
2. **Your page works in a real browser** (tested at 12:07 on your 11:20 version, before today's changes): clip JSON, matching audio and
   `demo-results.json` from our tools all load, with no console errors.
3. **Please build the final results into the page.** Imports are gone after a reload, so a judge who opens it sees "pending". When you get
   `demo-results.json` (only totals, fine to commit), let the page load it by itself.
4. Until then, please do not write "human-labelled" or "blind human ratings" as a finished fact in the texts or the video.
