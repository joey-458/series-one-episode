text = '"The 3:07 Envelope", show no. 693, written for my person. 4 episodes, one a day.\n1 TEAPOT. Moth, a bid-envelope stamper in a windowless basement, found her own… Chosen: Take the 6:10 bus and lose every memory stamped before today.\n2 TUNNEL. Moth took the 6:10 bus and lost every memory stamped before today. At… Chosen: Deliver the envelope unopened and learn who sent it.\n3 LANTERN. Moth delivers the unopened envelope to an old sorter at the last box… Chosen: Ask who \'she\' is before touching anything.\n4 NEST. …"She stamps one a night," he said. "Yours. So you stay forgotten one more day." Behind the photograph, something small and warm pulsed, like a heart in an envelope.\nNext? A: Follow the sorter to where she works tonight and watch her stamp. B: Take the photograph and deliver it to the address on its back — her own. (not chosen yet)\nThe Viewer: Her name on every envelope, in fresh ink, and her face turned away. 326 points.'
assert 1 <= len(text) <= 1000, len(text)  # series so far, episodes 1-4
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)

# Episodes 1-4, latest: who is she.
