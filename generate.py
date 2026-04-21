from kokoro import KPipeline
import soundfile as sf
import os

OUTPUT_DIR = "/app/output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

samples = [
    {
        "text": "Hoje vamos ler João, capítulo 1, versículo 1...No princípio, era o Verbo...",
        "voice": "pm_alex",
        "lang_code": "p",
        "filename": "sample_pt_pm_alex",
    },
    {
        "text": "Hoje vamos ler João, capítulo 1, versículo 1...No princípio, era o Verbo...",
        "voice": "pm_santa",
        "lang_code": "p",
        "filename": "sample_pt_pm_santa",
    },
    {
        "text": "Hoje vamos ler João, capítulo 1, versículo 1... No princípio, era o Verbo...",
        "voice": "am_michael",
        "lang_code": "a",
        "filename": "sample_en_am_michael",
    },
]

# Group samples by lang_code to reuse pipelines
pipelines: dict = {}

for sample in samples:
    # Skip if all chunks for this sample already exist (check _0.wav as sentinel)
    sentinel = os.path.join(OUTPUT_DIR, f"{sample['filename']}_0.wav")
    if os.path.exists(sentinel):
        print(f"Skipping (already exists): {sample['filename']}")
        continue

    print(f"Generating: {sample['filename']} (voice={sample['voice']})")

    lang = sample["lang_code"]
    if lang not in pipelines:
        pipelines[lang] = KPipeline(lang_code=lang)

    generator = pipelines[lang](sample["text"], voice=sample["voice"], speed=1)

    for i, (gs, ps, audio) in enumerate(generator):
        path = os.path.join(OUTPUT_DIR, f"{sample['filename']}_{i}.wav")
        sf.write(path, audio, 24000)
        print(f"  Saved: {path}")

print("\nDone! All audio files saved to", OUTPUT_DIR)
