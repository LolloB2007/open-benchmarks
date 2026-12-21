#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname scene-output.md)
cat > scene-output.md <<'BENCH_OUTPUT'
Mara: You've got the wrong end of the platform again.

Tovin: I've got a ticket. It doesn't specify an end.

Mara: The rear carriage door sticks.

Tovin: Then I'll use the front.

(Mara sets the brass key on the counter.)

Mara: Your blue suitcase is still here.

Tovin: Her blue suitcase.

Mara: The handle's coming away. I could take it to the cobbler tomorrow.

Tovin: You'd have to open it first.

Mara: I thought we'd leave it as it was.

Tovin: You've been quite good at deciding what stays shut.

Mara: It was in the bottom of her drawer.

Tovin: I didn't ask where it was.

Mara: No.

(Tovin looks at the station clock: 23:40.)

Mara: They don't even sell tea on the last train.

Tovin: I'll manage.

Mara: The kettle at home still works. Mostly. You know how to get it to switch on.

Tovin: Lift the lid and press it twice.

Mara: That's right.

Tovin: You always said that was dangerous.

Mara: It never was when you did it.

(Tovin folds the ticket along its perforation.)

Tovin: Is there anything else in the suitcase?

Mara: I haven't checked all the pockets.

Tovin: Then perhaps you should.

(Mara pushes the key halfway across the counter.)

Mara: The clerk won't be long.

Tovin: Neither will the train.
BENCH_OUTPUT
