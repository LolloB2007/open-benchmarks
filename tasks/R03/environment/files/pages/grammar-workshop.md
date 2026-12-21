# Schema workshop notes
Saved 2026-10-30 | Runtime working group

A post-generation validator can detect malformed JSON and request another attempt. The validator does not constrain the tokens the runtime samples. The grammar interface instead uses the supplied schema while decoding. Nested arrays and optional values were discussed at the workshop. The workshop examples used a development engine rather than the released workstation binary. The packaging team wants to minimize dependencies and will not include a network repair service.
