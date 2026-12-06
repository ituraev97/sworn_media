#!/usr/bin/env python3
"""Score + SFX + voice mix at -14 LUFS.  usage: audio.py <workdir>  -> <workdir>/mix.wav
Music: slow D-minor pad + soft pulse (stops before a verdict stamp). SFX by scene type:
quote = typewriter synced to typing, doc/list = paper, list rows = ticks, verdict = stamp hit, chapter/title = whoosh + low hit."""
import json, sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
WD = sys.argv[1]; T = json.load(open(f"{WD}/timeline.json")); S = T["starts"]; TOT = T["total"]; SR = 48000; N = int(TOT * SR) + SR
t = np.arange(N) / SR; rng = np.random.default_rng(11)
lp = lambda x, f, o=4: sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
irl = int(2.2 * SR); ir = rng.standard_normal(irl) * np.exp(-np.arange(irl) / (0.5 * SR)); ir = lp(ir, 4500); ir /= np.sqrt(np.sum(ir ** 2)) * 3
chords = [[73.42, 110, 146.83, 174.61], [58.27, 116.54, 146.83, 174.61], [87.31, 130.81, 174.61, 220], [65.41, 130.81, 164.81, 196]]
pad = np.zeros(N); seg = 8.0
for k in range(int(TOT / seg) + 2):
    c = chords[k % 4]; a0 = int(k * seg * SR); L = int((seg + 2) * SR); tt = np.arange(L) / SR
    env = np.minimum(1, tt / 1.5) * np.minimum(1, np.maximum(0, (seg + 2 - tt) / 2))
    x = sum(np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt + j)) * (0.5 if j == 0 else 0.22) for j, f in enumerate(c))
    j1 = min(N, a0 + L)
    if a0 < N: pad[a0:j1] += (x * env)[:j1 - a0]
pad = lp(pad, 1800)
def thump(amp, f0=50):
    L = int(.45 * SR); tt = np.arange(L) / SR; f = f0 * (1 + 1.5 * np.exp(-tt * 30)); return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
pulse = np.zeros(N); x0 = 0.0
while x0 < TOT - 3:
    i0 = int(x0 * SR); th = thump(.5); pulse[i0:i0 + len(th)] += th[:max(0, min(len(th), N - i0))]; x0 += 1.2
fx = np.zeros(N)
def put(x, at):
    i0 = int(max(0, at) * SR); j = min(N, i0 + len(x))
    if i0 < N: fx[i0:j] += x[:j - i0]
def click(amp=.3):
    L = int(.035 * SR); tt = np.arange(L) / SR; x = bp(rng.standard_normal(L), 1500, 6000) * np.exp(-tt * 160) + np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 120) * .5
    return amp * x / np.abs(x).max()
def rustle(d=.7, amp=.3):
    L = int(d * SR); x = bp(rng.standard_normal(L), 900, 7000) * (np.abs(lp(rng.standard_normal(L), 18)) * 8) * np.sin(np.pi * np.arange(L) / L); return amp * x / np.abs(x).max()
def whoosh(amp=.25):
    L = int(.6 * SR); tt = np.arange(L) / SR; x = bp(rng.standard_normal(L), 400, 3500) * np.sin(np.pi * tt / tt[-1]) ** 2; return amp * x / np.abs(x).max()
def hit(amp=1.0, f0=42, dec=2.2):
    L = int(2.5 * SR); tt = np.arange(L) / SR; f = f0 * (1 + 2.2 * np.exp(-tt * 14))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * dec) + lp(rng.standard_normal(L), 2500) * np.exp(-tt * 28) * .9
    x = x + fftconvolve(x, ir)[:L] * .6; return amp * x / np.abs(x).max()
music_gain = np.ones(N)
for j, bl in enumerate(T["blocks"]):
    s = bl["spec"]; a, b = bl["a"], bl["b"]; ty = s.get("type")
    if j > 0 and ty not in ("chapter",): put(whoosh(.18), a - 0.3)
    if ty in ("title", "chapter"): put(whoosh(.35), a - 0.35); put(hit(.45 if ty == "chapter" else .7, 50, 3.0), a + 0.05)
    if ty in ("doc", "list", "photo"): put(rustle(.8, .25), a + 0.05)
    if ty == "list":
        n = len(s.get("items", [])); step = min(0.45, max(0.14, (b - a - 1) / max(1, n)))
        for i in range(n): put(click(.28), a + 0.15 + i * step)
    if ty == "quote":
        q = s.get("q", ""); d = (b - a) * 0.86; n = max(1, len(q)); step = d / n; c = 0
        while c < n: put(click(.2 + .08 * rng.random()), a + 0.15 + c * step + rng.random() * 0.01); c += max(1, int(round(0.075 / step)))
        put(click(.38), a + 0.15 + d)
    if ty == "verdict":
        k = a + s.get("at", 0.7); put(hit(1.0), k)
        g0, g1, g2 = int((k - 0.6) * SR), int((k + 0.05) * SR), int((k + 1.2) * SR)
        music_gain[g0:g1] *= np.linspace(1, 0.12, g1 - g0); music_gain[g1:g2] *= np.linspace(0.12, 1, g2 - g1)
        pulse[int((k - 1.0) * SR):int((k + 2.0) * SR)] = 0
    if ty == "end": put(hit(.5), a + 0.05)
music = pad * 0.55 + pulse * 0.4
music = music + fftconvolve(music, ir[:SR])[:N] * .2
fade = np.ones(N); fi = int(1.5 * SR); fade[:fi] = np.linspace(0, 1, fi); eo = int((TOT - 2.2) * SR); fade[eo:] = np.linspace(1, 0, N - eo)
music *= fade * music_gain
voice = np.zeros(N)
for i, s in enumerate(S):
    x, sr = sf.read(f"{WD}/vo/l_{i:02d}.wav"); i0 = int(s * SR); voice[i0:i0 + len(x)] += x[:N - i0]
clip_gain = np.ones(N)
# real footage with "audio": true -> original clip audio for the block (same mapping as clips.py: clip t = from + (t - a)),
# narration ducked to 25 %, music to 20 %, clip level matched to the narration RMS. Missing/silent clip -> nothing changes.
for bl in T["blocks"]:
    s = bl["spec"]
    if s.get("type") != "clip" or not s.get("audio") or not s.get("_path"): continue
    a, b = bl["a"], bl["b"]; i0, i1 = int(a * SR), min(N, int(b * SR))
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{float(s.get('from', 0)):.3f}", "-t", f"{b - a:.3f}", "-i", s["_path"],
                        "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    c = np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)[:i1 - i0]
    if r.returncode or len(c) < SR * 0.2 or np.abs(c).max() < 1e-4: print(f"audio: WARNING no usable audio in {s['_path']} — clip stays silent"); continue
    ramp = int(.12 * SR); g = np.ones(i1 - i0); g[:ramp] = np.linspace(0, 1, ramp); g[-ramp:] = np.linspace(1, 0, ramp)
    vact = voice[np.abs(voice) > 1e-3]; vr = np.sqrt(np.mean(vact ** 2)) if len(vact) else 0.1
    c = c / (np.sqrt(np.mean(c ** 2)) + 1e-9) * vr
    voice[i0:i1] *= 1 - 0.75 * g; voice[i0:i0 + len(c)] += c * g[:len(c)]; clip_gain[i0:i1] *= 1 - 0.8 * g
    print(f"audio: clip audio {a:.2f}-{b:.2f}s from {s['_path']}")
music *= clip_gain
# 2026-11-29 mixcheck (voice >= 12 dB over the background): the bed is set by LEVEL against the voice, not peak-normalised:
# music -18 dB under the speech RMS in the gaps, ducked a further 6 dB (-> -24 dB) while the voice speaks.
venv = np.convolve(np.abs(voice), np.ones(int(.25 * SR)) / int(.25 * SR), mode="same"); act = np.clip(venv / (venv.max() * .12 + 1e-9), 0, 1)
vsc = .9 / max(1e-9, np.abs(voice).max()); voice = voice * vsc
rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-12)
vr = rms(voice[act > .5]) if (act > .5).any() else rms(voice)
mg = music[act < .5] if (act < .5).sum() > SR else music
music = music * (vr * 10 ** (-26 / 20) / rms(mg)) * (1 - (1 - 10 ** (-12 / 20)) * act)  # 2026-12-05: -22/-9 (was -18/-6) so mixcheck >= 12 dB passes
fx = fx / max(1e-9, np.abs(fx).max()) * .35
for n, a in [("voice", voice), ("music", music), ("fx", fx)]:
    sf.write(f"{WD}/{n}.wav", a.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{WD}/voice.wav", "-i", f"{WD}/music.wav", "-i", f"{WD}/fx.wav", "-filter_complex",
    "[0:a]aformat=channel_layouts=stereo[v];[1:a]aformat=channel_layouts=stereo[m];[2:a]aformat=channel_layouts=stereo,volume=0.55[f];"
    "[v][m][f]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11", "-t", f"{TOT:.3f}", "-ar", "48000", f"{WD}/mix.wav"], check=True)
print("mix done")
