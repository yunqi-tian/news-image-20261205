# Sum up 5 December 2026's world news in one image

make.fun bounty: `news-image-20261205` — $100, 50 places paid.
Ends Mon, Dec 7, 2026, 00:00 UTC (08:00 CST).

## What it is
A deterministic Python program (`main.py`, standard library only,
no network) that copies a 1024×1024 newspaper front page summing
up Saturday 5 December 2026 to the output folder:

- Lead: F-16 down in the Gulf as the US-Iran standoff flares — pilot rescued by a drone boat
- Russia kills 12 in strikes on Kyiv and a Dnipro dam; the West presses Putin to talk
- China's Tianwen-2 samples asteroid Kamo'oalewa, the smallest body ever sampled
- Washington: Trump names Waltz press secretary; Bolton jailed 6 months; Fort Hood gunman executed
- $40 HIV drug reaches Zambia; Nvidia misses its filing, markets slide; MI6 warns on AI risks
- World in brief: Papua riots kill 64; Reko Diq hostages; Fujian tunnel fire kills 26; Tunisia boat sinks, 23 dead

## Run
```bash
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

Verified 2026-12-06: 1024×1024 PNG, 110873 bytes (< 1 MiB), two runs
produce identical bytes (sha256 55c00251aafba93b59cd582bcbb56d18a537d92f59a5dfb8af1679632a1f0940).
