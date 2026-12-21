#!/bin/bash
set -eu
cd /app
mkdir -p '.'
cat > 'review.json' <<'BENCH_EOF'
{
  "fixed": [
    {
      "id": "F1",
      "observation": "Front and profile scarf is teal now; the long end stays."
    },
    {
      "id": "F2",
      "observation": "Front chest badge is triangular brass now."
    },
    {
      "id": "F3",
      "observation": "Front mouth is a closed friendly smile."
    }
  ],
  "missed": [
    {
      "id": "F4",
      "observation": "Both front boot soles and the profile boot still have the pale stripe."
    },
    {
      "id": "F5",
      "observation": "Left satchel detail still has four flap stitches, not three."
    },
    {
      "id": "F6",
      "observation": "Tail tip at the front right is still blue, not cream."
    },
    {
      "id": "F7",
      "observation": "Belt pouch remains on viewer left, the character's right; it has not moved to viewer right."
    }
  ],
  "unrequested": [
    {
      "observation": "Front eye irises changed from blue to green."
    },
    {
      "observation": "The satchel detail loses the zipper and now has a round button."
    },
    {
      "observation": "The two antenna tips above the head changed from stars to circles."
    }
  ]
}
BENCH_EOF
