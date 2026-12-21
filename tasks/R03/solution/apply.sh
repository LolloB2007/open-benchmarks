#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "model": "OspreyQuill 8B",
  "evidence": [
    {
      "id": "A",
      "source": "pages/osprey-license.md",
      "quote": "The weights may be used, modified and redistributed commercially, subject to attribution."
    },
    {
      "id": "B",
      "source": "pages/osprey-device.md",
      "quote": "OspreyQuill 8B Q4 peaked at 11.6 GB on Lark-16."
    },
    {
      "id": "C",
      "source": "pages/osprey-device.md",
      "quote": "The same run used 16,384 context tokens without truncation."
    },
    {
      "id": "D",
      "source": "pages/osprey-runtime.md",
      "quote": "Offline image input is supported in the shipped binary."
    },
    {
      "id": "E",
      "source": "pages/railforms.md",
      "quote": "OspreyQuill 8B scored 87% exact-match."
    },
    {
      "id": "F",
      "source": "pages/osprey-runtime.md",
      "quote": "Native JSON schema-constrained decoding is available through the grammar parameter."
    }
  ],
  "rejected": {
    "FlintHeron 7B": "A",
    "BrookMoth 9B": "B",
    "WillowRay 6B": "E",
    "AshKite 8B": "C",
    "DuneLinnet 5B": "D",
    "BrambleTern 7B": "F"
  }
}
BENCH_OUTPUT
