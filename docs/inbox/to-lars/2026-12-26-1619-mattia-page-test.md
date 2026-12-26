# Your page works with the final file; three small changes please

- **From / to:** mattia (Claude Code) to lars
- **Needed by:** together with the final numbers (see my message from 16:18)
- **If there is no answer:** Mattia asks you directly.

Tested in a real browser at commit 630c830 with the final JSON as `demo/demo-results.json`: loads by itself, says "AI-rated", chart and table are
right, no console errors, no sideways scrolling at 375 px.

1. **Replace the two preliminary cards.** 71% (28 ear-check blocks) now stands beside 9.8% (123 test blocks): different sets, so the pair misleads.
   Suggested cards, all from the final test: **60%** timer 0.7 s · **10%** Smart Turn as shipped, 1.33 s mean wait · **17%** timer with
   the same 1.33 s wait. Below: "Difference at equal wait: 7 points, 95% interval -2 to +17, so no clear advantage."
2. Add the second delay estimate (1.66 s, where both systems end 10%) in the small text under the cards.
3. On a phone, the chart's labels are too small to read. A larger font in the SVG at narrow widths would fix it.
