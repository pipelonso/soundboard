// 180 BPM reales en compás de 4/4 (180 beats / 4 tiempos por ciclo = 45 cpm)
setcpm(45)

const patterns = {
  leadMelody: "<g5 a5 g5 f5 f5 g5 f5 d5 f5 g5 f5 f5>*8",
  bassLine:   "<g3 g3 g3 f3 f3 f3 d3 d3 d3 f3 f3 f3>*8",
  pedalNote:  "c3*8",
  vocalOohs:  "<e4 e4 e4 g4 g4 g4 d4 d4 d4>*8" // Polirritmia de 9 pasos sobre base de 8
}

stack(
  // --- PERCUSIÓN ---
  s("tr626_bd*16")
    .gain(slider(0.7, 0, 1, 0.1))
    .lpf(slider(400, 100, 1500, 50)),

  s("ms404_bd*4")
    .gain(slider(1, 0, 1, 0.1)),

  // --- ARMONÍA Y BAJO ---
  note("c3*4")
    .s("gm_pizzicato_strings")
    .gain(slider(0.4, 0, 1, 0.1))
    .transpose(slider(4, 0, 4, 2)),

  note("<c3 c2>*8")
    .sound("gm_epiano1")
    .gain(slider(0.8, 0, 1, 0.1))
    .transpose(slider(0, 0, 4, 2))
    .room(0.4)
    .lpf(1000),

  // --- TEXTURAS Y MELODÍA ---
  note(patterns.pedalNote)
    .sound("gm_electric_guitar_clean")
    .gain(slider(0.7, 0, 1, 0.1))
    .transpose(slider(4, 0, 4, 2))
    .room(0.8),

  note(patterns.vocalOohs)
    .s("gm_voice_oohs")
    .gain(slider(0.4, 0, 1, 0.1))
    .transpose(slider(0, 0, 12, 12))
    .room(slider(1, 0, 1, 0.1))
)