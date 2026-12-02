"""Spot check of Andrew's pronunciation rules (2 Dec 2026): each real sentence is recorded twice with Microsoft's Remy voice,
once plain (as the clips are made now) and once respelled with the rules the pages apply for the iPad voice. Output: voicetest/ (not published)."""
import asyncio, json, os, edge_tts
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'voicetest3')
async def main():
    os.makedirs(OUT, exist_ok=True)
    items = json.load(open(os.path.join(ROOT, '_tools', 'voicetest', 'samples3.json'), encoding='utf-8'))
    for i, it in enumerate(items):
        for k, t in (('p', it['plain']), ('r', it['respelled'])):
            for attempt in range(4):
                try:
                    await edge_tts.Communicate(t, 'fr-FR-RemyMultilingualNeural').save(os.path.join(OUT, '%02d%s.mp3' % (i, k)))
                    break
                except Exception:
                    await asyncio.sleep(3)
asyncio.run(main())
