---
name: aoc-lesson-summary
description: Summarize a completed AoC day and append Python learning points to solutions/dayN.ipynb.
---

# Advent of Code Lesson Summary

Use this skill when the user asks to summarize a completed day (for example: "summarize day 2's lessons for me").

## Workflow

1. Determine the requested day `N`.
2. Read `solutions/dayN.ipynb` and infer:
   - what was solved
   - key implementation choices
   - Python skills practiced
3. Write a concise reflection section with:
   - a short "Day N recap"
   - "Python learning points" as 4-8 bullet points tied to what was used in the notebook
   - a "Review" section covering improvements, adjustments, enhancements, and optimization opportunities in the current solution
   - a "Coaching" section with concrete next steps the learner can apply
   - an optional "Next practice ideas" list with 1-3 bullets
4. Append or update the reflection at the end of `solutions/dayN.ipynb` by running:

   ```bash
   python3 scripts/update_solution_lesson_summary.py --day N --stdin <<'EOF'
   ## Day N Lesson Summary
   ...reflection content...
   EOF
   ```

5. Verify the notebook was updated and that the summary cell is the final cell.

## Content rules

- Base the summary on the notebook work, not generic AoC advice.
- Focus on Python reasoning and techniques used in that day.
- Keep review/coaching constructive and specific, with actionable suggestions.
- Do not add full puzzle text.
- Keep the tone encouraging and specific to the learner's progress.
