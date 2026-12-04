// MA Marketing – originalna muzika za reels „mapa“ (13.5 s, 120 BPM, f-mol / As-dur)
// Rezovi u videu: 2.5 (drugi natpis), 5.0 (crveni ekran), 7.0 (rješenje), 10.0 (kraj), 13.5 (kraj videa)
// Takt = 0.5 s. Sve je fiksno (bez slučajnosti po renderu).
const NB = 'https://cdn.jsdelivr.net/gh/nbrosowsky/tonejs-instruments@master/samples/';
const GM = 'https://cdn.jsdelivr.net/gh/gleitz/midi-js-soundfonts@gh-pages/FluidR3_GM/';

function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

async function buildScore(log) {
  const R = rng(7);
  const B = 0.5;           // jedan takt (beat)
  const T = b => b * B;    // takt -> sekunde

  // --- busevi ---
  const master = new Tone.Compressor({ threshold: -14, ratio: 3, attack: 0.01, release: 0.2 }).toDestination();
  const rev = new Tone.Reverb({ decay: 2.6, wet: 1 }); await rev.generate();
  const revIn = new Tone.Filter(300, 'highpass').connect(rev); rev.connect(new Tone.Gain(0.35).connect(master));
  const bus = (db, send = 0) => { const g = new Tone.Gain(Tone.dbToGain(db)).connect(master); if (send) { const s = new Tone.Gain(send); g.connect(s); s.connect(revIn); } return g; };

  // --- instrumenti (pravi snimci) ---
  const pianoNotes = ['A1','A2','A3','A4','A5','C2','C3','C4','C5','C6','Ds2','Ds3','Ds4','Ds5','Fs2','Fs3','Fs4','Fs5'];
  const piano = new Tone.Sampler({ urls: Object.fromEntries(pianoNotes.map(n => [n.replace('s', '#'), n + '.mp3'])), baseUrl: NB + 'piano/', release: 1.2 });
  const pianoOut = bus(-6, 0.45); piano.connect(pianoOut);
  const mNotes = ['C4','Eb4','Gb4','A4','C5','Eb5','Gb5','A5','C6'];
  const marimba = new Tone.Sampler({ urls: Object.fromEntries(mNotes.map(n => [n, n + '.mp3'])), baseUrl: GM + 'marimba-mp3/', release: 0.6 });
  const marOut = bus(-9, 0.3); marimba.connect(new Tone.Panner(0.25).connect(marOut));
  const cNotes = ['A2','C3','E3','G3','A3','C4','E4','G4'];
  const cello = new Tone.Sampler({ urls: Object.fromEntries(cNotes.map(n => [n, n + '.mp3'])), baseUrl: NB + 'cello/', attack: 0.25, release: 1.5 });
  const celloOut = bus(-13, 0.6); cello.connect(celloOut);

  // --- ritam (sintetizovan, kao u modernoj produkciji) ---
  const kick = new Tone.MembraneSynth({ pitchDecay: 0.05, octaves: 6, envelope: { attack: 0.001, decay: 0.4, sustain: 0, release: 0.1 } }).connect(bus(-4));
  const hatF = new Tone.Filter(8000, 'highpass').connect(new Tone.Panner(-0.2).connect(bus(-20, 0.1)));
  const hat = new Tone.NoiseSynth({ noise: { type: 'white' }, envelope: { attack: 0.001, decay: 0.05, sustain: 0 } }).connect(hatF);
  const clapF = new Tone.Filter({ frequency: 1500, type: 'bandpass', Q: 0.8 }).connect(bus(-11, 0.35));
  const clap = new Tone.NoiseSynth({ noise: { type: 'pink' }, envelope: { attack: 0.002, decay: 0.16, sustain: 0 } }).connect(clapF);
  const bass = new Tone.MonoSynth({ oscillator: { type: 'sawtooth' }, filter: { Q: 1, type: 'lowpass' }, filterEnvelope: { attack: 0.005, decay: 0.15, sustain: 0.3, baseFrequency: 90, octaves: 2.2 }, envelope: { attack: 0.005, decay: 0.2, sustain: 0.7, release: 0.12 } }).connect(bus(-12));
  const sub = new Tone.Synth({ oscillator: { type: 'sine' }, envelope: { attack: 0.01, decay: 0.3, sustain: 0.8, release: 0.3 } }).connect(bus(-14));
  const riseF = new Tone.AutoFilter({ frequency: 0, baseFrequency: 400, octaves: 0 }).start();
  const riserF = new Tone.Filter(400, 'bandpass'); const riser = new Tone.NoiseSynth({ noise: { type: 'pink' }, envelope: { attack: 1.8, decay: 0.01, sustain: 1, release: 0.05 } }).connect(riserF);
  riserF.connect(bus(-16, 0.5));

  await Tone.loaded();
  log && log(1, 1);

  const hum = (t, amt = 0.012) => Math.max(0, t + (R() - 0.5) * amt);   // ljudski pomak
  const HATS = []; const hatAt = (d, t, v) => HATS.push([t, d, v]);
  const vel = (v, amt = 0.12) => Math.max(0.05, Math.min(1, v + (R() - 0.5) * amt));

  // g-mol: Gm – Eb – Bb – F. Rezovi: 2.0 (natpis), 4.5 (udar), 7.0 (groove), 10.0 (kraj)
  const CH = { Gm: ['G3','Bb3','D4'], Eb: ['Eb3','G3','Bb3'], Bb: ['Bb3','D4','F4'], F: ['F3','A3','C4'] };
  const BASS = { Gm: 'G1', Eb: 'Eb1', Bb: 'Bb1', F: 'F1' };
  // A: 0–4.5 s (takt 0–9): klavir u osminama + tihi kick od prvog takta
  const arpA = [['G4','Bb4','D5','Bb4'], ['G4','Bb4','D5','Bb4'], ['Eb4','G4','Bb4','G4'], ['F4','A4','C5','A4'], ['F4','A4','C5','A4']];
  for (let b = 0; b < 9; b += 0.5) {
    const bar = Math.min(4, Math.floor(b / 2)), i = Math.round((b % 2) * 2);
    piano.triggerAttackRelease(arpA[bar][i], 0.35, hum(T(b)), vel(0.45 + b * 0.025 + (i === 0 ? 0.08 : 0)));
  }
  piano.triggerAttackRelease(['G2', 'D3'], 2.2, 0, 0.55);
  piano.triggerAttackRelease(['Eb2', 'Bb2'], 1.2, T(4), 0.5);
  piano.triggerAttackRelease(['F2', 'C3'], 2.2, T(6), 0.55);
  cello.triggerAttackRelease('D3', 4.3, 0.02, 0.5);
  for (let b = 0; b < 9; b++) kick.triggerAttackRelease('C1', 0.3, T(b), 0.35 + b * 0.04);
  for (let b = 2; b < 9; b += 0.5) hatAt(0.03, hum(T(b), 0.006), vel(b % 1 ? 0.22 : 0.38));
  marimba.triggerAttackRelease('D5', 0.3, T(4), 0.6); marimba.triggerAttackRelease('F5', 0.3, T(4.5), 0.45);
  riser.triggerAttackRelease(1.6, T(5.8), 0.5);
  // B: 4.5–7.0 s (takt 9–14): udar, pa tišina
  kick.triggerAttackRelease('C1', 0.5, T(9.02), 1);
  piano.triggerAttackRelease(['G1', 'G2', 'D3', 'Bb3'], 2.0, T(9), 0.85);
  bass.triggerAttackRelease('G1', 0.9, T(9), 0.8);
  cello.triggerAttackRelease('G3', 2.0, T(9.1), 0.45);
  piano.triggerAttackRelease('D5', 0.5, T(11.5), 0.3); piano.triggerAttackRelease('Bb4', 0.5, T(12), 0.28);
  riser.triggerAttackRelease(1.0, T(12.1), 0.6);
  for (let b = 13; b < 14; b += 0.25) hatAt(0.02, T(b), 0.2 + (b - 13) * 0.4);
  // C+D: 7.0–13.5 s (takt 14–27)
  const prog = ['Bb', 'Bb', 'F', 'F', 'Gm', 'Gm', 'Eb', 'Eb', 'Bb', 'Bb', 'F', 'F', 'Bb'];
  let kt = 9.02;
  for (let b = 14; b < 27; b++) {
    const ch = prog[b - 14], end = b >= 26;
    kick.triggerAttackRelease('C1', 0.4, T(b), b === 14 || b === 20 ? 1 : 0.8);
    if (b % 2 === 1 && !end) clap.triggerAttackRelease(0.12, hum(T(b), 0.008), vel(0.7));
    if (!end) hatAt(0.03, hum(T(b + 0.5), 0.006), vel(b >= 20 ? 0.3 : 0.45));
    if (b < 20) { hatAt(0.02, hum(T(b + 0.25)), 0.18); hatAt(0.02, hum(T(b + 0.75)), 0.18); }
    bass.triggerAttackRelease(BASS[ch], 0.22, T(b), 0.75);
    if (!end) bass.triggerAttackRelease(BASS[ch].replace('1', '2'), 0.15, T(b + 0.5), 0.5);
    if (b % 2 === 0) piano.triggerAttackRelease(CH[ch], end ? 2.5 : 0.9, hum(T(b) + 0.01), vel(0.5));
  }
  const mel = [['D5', 14], ['F5', 14.5], ['G5', 15], ['F5', 15.75], ['C5', 16.5], ['D5', 17], ['F5', 17.5], ['A5', 18.25], ['G5', 19],
               ['F5', 20], ['D5', 20.5], ['Bb4', 21], ['C5', 22], ['D5', 22.5], ['F5', 23.5], ['D5', 24], ['C5', 24.5], ['D5', 26]];
  mel.forEach(([n, b], i) => marimba.triggerAttackRelease(n, 0.35, hum(T(b) + 0.025), vel(0.55 + 0.25 * Math.sin(i / mel.length * Math.PI))));
  cello.triggerAttackRelease('Bb2', 3.2, T(14), 0.4);
  cello.triggerAttackRelease('D3', 3.0, T(20), 0.35);
  piano.triggerAttackRelease(['Bb1', 'Bb2', 'F3', 'D4', 'F4', 'Bb4'], 3.0, T(26), 0.6);
  HATS.sort((a, b) => a[0] - b[0]); let last = -1;
  for (const [t, d, v] of HATS) { const tt = Math.max(t, last + 0.01); hat.triggerAttackRelease(d, tt, v); last = tt; }
}
