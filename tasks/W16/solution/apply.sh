#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname critique.md)
cat > critique.md <<'BENCH_OUTPUT'
1. **Opening stalls.** “The tunnel was wet. The walls were wet. His boots were wet.” The repetition does not build tension; it simply restates the setting while Siven is entering danger. Keep the strongest sensory detail and use the next beat to advance his progress.
2. **Exposition breaks the conversation.** “As you know, Siven, the sluice was built by the council forty years ago”. He inspected the plans yesterday. Ilya has no reason to recite shared history under pressure. Let their exchange concern the action they must take now.
3. **The climax belongs to nobody.** “Suddenly the gate opened because a stranger had silently removed the pin from outside.” An unprepared rescuer removes Siven's obstacle and cost. Make Siven solve the pin problem through an established resource or a difficult choice.
4. **The relationship is explained instead of dramatized.** “My guilt motivates my decisions now”. Siven announces his motivation while the forgotten wrench, the actual source of friction, goes unaddressed. Make the exchange turn on the missing wrench and Ilya's anger rather than this self-diagnosis.
5. **The ending breaks chronology and overpromises.** “The bell above the gate struck five.” The scene began at six, so the bell moves backwards. The claim that the village “would never face a flood again” also contradicts the next chapter's continued risk. Correct the time and end with the immediate flood controlled, not permanent safety.
BENCH_OUTPUT
