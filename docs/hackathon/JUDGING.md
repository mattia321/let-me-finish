# How we get rated

Five criteria, **all weighted equally**. Judges see the Devpost page, the video, the README and the repo, often for
only a few minutes. A criterion we neglect costs as much as one we excel at gains.

| # | Criterion | What judges look for | What it means for Let Me Finish |
|---|---|---|---|
| 1 | **Real-world impact and relevance** | A genuine problem, real potential users, a clear fit with the track | People who stutter get cut off by voice assistants. Cite the Apple study figure. A quote from a real user is worth a lot. |
| 2 | **Technical implementation and AI use** | Quality and depth of the AI/ML. **Not** just a wrapper around a chat model. | Our own trained model, a frozen test set, honest baselines (fixed timeout, Smart Turn), confidence intervals. |
| 3 | **Innovation and creativity** | An original idea or a fresh combination | Endpointing aware of stuttering. Few people have built this. Say clearly what is new. |
| 4 | **Execution and completeness** | A working demo, polish, usability, how much shipped in the week | The split-screen demo works on the first click. The live mic is a bonus. Nothing half-finished on show. |
| 5 | **Presentation** | A clear video, a README, a simple explanation of problem, solution and impact | A 10-second "aha" moment early in the video. The README opens with the problem, then the result as one number. |

## How we check ourselves
- After each milestone, run the blind judge skill ([../../.claude/skills/blind-judge-panel/SKILL.md](../../.claude/skills/blind-judge-panel/SKILL.md))
  on the current README and pitch. It scores 1-10 per criterion with three independent models.
- Aim for no criterion below 7. If one lags, fix the weakest one first.
- Idea-stage panel scores (2026-12-19), for reference: impact 7.3, AI 7.3, innovation 8.0, execution 7.0,
  presentation 8.0 (mean 7.53).

## What hurt other ideas in our own blind panel (avoid these)
- No real ground truth, or an evaluation that is circular.
- A baseline that probably wins, left unmentioned.
- Gluing pretrained models together without measuring anything.
- Too much scope for a week. The panel punished this under execution.
