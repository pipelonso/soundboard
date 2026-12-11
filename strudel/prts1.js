setcpm(180)

const baserithm = [
  "<g5 a5 g5 f5 f5 g5 f5 d5 f5 g5 f5 f5>*2",
  "<g5 g5 g5 f5 f5 f5 d5 d5 d5 f5 f5 f5>*2",
  "<f5>*2",
  "<g4>*2",
  "<d4>*2",
  "<c3>*2",
  "<g3 g3 g3 f3 f3 f3 d3 d3 d3 f3 f3 f3>*2"
]

stack(

  s("<tr626_bd>*4")
    .gain(slider(1, 0, 1, 0.1))
    .lpf(slider(1500, 100, 1500, 50))

  ,
  s("<ms404_bd>")
    .gain(slider(1, 0, 1, 0.1))
  ,
    note("c3").s("gm_pizzicato_strings")
    .gain(slider(0, 0, 1, 0.1))
    .transpose(slider(4, 0, 4, 2))
  ,
  
  note(baserithm[5])
  .sound("gm_electric_guitar_clean")
  .room(1)
  .gain(slider(0.7, 0, 1, 0.1))
  .transpose(slider(0, 0, 4, 2))
  ,
  note("c3 c2")
    .sound("gm_epiano1")
    .gain(slider(0.7, 0, 1, 0.1))
    .transpose(slider(4, 0, 4, 2))
    .room(1)
    .lpf(1000)
  ,

  note("<e4 e4 e4 g4 g4 g4 d4 d4 d4>*2").s("gm_voice_oohs")
    .gain(slider(0.4, 0, 1, 0.1))
    .transpose(slider(0, 0, 12, 12))
    .room(slider(1, 0, 1, 1))
  
)