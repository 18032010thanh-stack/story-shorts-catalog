"""Create real Vietnamese narration and strict boundary-derived timeline. No fabricated word timing."""
import asyncio, json, re, subprocess, unicodedata, sys
from pathlib import Path
import edge_tts

base=Path(sys.argv[1]); story=base/"public/truthmoney"; story.mkdir(parents=True,exist_ok=True)
marked=Path(sys.argv[2]).read_text(encoding="utf-8")
(story/"script_marked.txt").write_text(marked,encoding="utf-8")
text=" ".join(re.sub(r"\[\w+\]","",marked).split())
(story/"script.txt").write_text(text+"\n",encoding="utf-8")
def norm(s):
    return "".join(c for c in unicodedata.normalize("NFC",s).casefold() if c.isalnum())
def duration(path):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)]))
async def synth(rate):
    boundaries=[]
    with (story/"voice.mp3").open("wb") as f:
        async for ch in edge_tts.Communicate(text,"vi-VN-NamMinhNeural",rate=f"{rate:+d}%",boundary="WordBoundary").stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary":
                boundaries.append({"w":ch["text"],"s":ch["offset"]/1e7,"e":(ch["offset"]+ch["duration"])/1e7})
    return boundaries
async def main():
    rate=5
    for attempt in range(2):
        words=await asyncio.wait_for(synth(rate),timeout=180)
        d=duration(story/"voice.mp3")
        print(f"Voice: rate {rate:+d}%, {d:.3f}s, boundaries {len(words)}")
        if 55<=d<=65: break
        rate=max(-20,min(45,round((1+rate/100)*d/60*100-100)))
    (story/"tts_boundaries_raw.json").write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding="utf-8")
    tokens=text.split()
    # Refuse to infer per-word times if the provider did not return matching boundaries.
    if len(tokens)!=len(words) or any(norm(t)!=norm(w["w"]) for t,w in zip(tokens,words)):
        raise SystemExit("Boundary mismatch; real forced alignment required. Raw boundaries retained.")
    for t,w in zip(tokens,words): w["w"]=t
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(story/"voice.mp3"),"-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-ac","1",str(story/"voice.wav")],check=True)
    d=duration(story/"voice.wav")
    assert 55<=d<=65, f"Duration outside approved range: {d}"
    assert all(0<=w["s"]<=w["e"]<=d+0.05 for w in words)
    assert all(a["s"]<=b["s"] for a,b in zip(words,words[1:]))
    (story/"words_tl.json").write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"PASS: {len(words)} exact script tokens, {d:.3f}s")
asyncio.run(main())
# Copy author template into story-only directory, and patch Unicode in timeline tools.
import shutil
target=base/"src/videos/truthmoney"
shutil.copytree(base/"src/videos/01_example",target,dirs_exist_ok=True)
tool=base/"src/engine/tools/timeline.py"
src=tool.read_text()
old='norm = lambda s: re.sub(r"[^a-z0-9\\x27]", \\x27\\x27, s.lower())'
lines=src.splitlines()
i=next(i for i,l in enumerate(lines) if l.startswith("norm = lambda"))
lines[i]="import unicodedata\nnorm = lambda s: ''.join(c for c in unicodedata.normalize('NFC', s).casefold() if c.isalnum() or c == \"'\")"
tool.write_text("\n".join(lines)+"\n",encoding="utf-8")
subprocess.run([sys.executable,str(tool),str(story/"script_marked.txt"),str(story/"words_tl.json"),str(story/"voice.wav"),str(target/"timeline.ts")],check=True)
