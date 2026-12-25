# golem Taro, beruang Yuki, dan burung angin Aria: bingkai lebih lebar supaya tepinya tidak terpotong lurus
R("kReg('taro_'+k,'assets/spr/taro_'+k+'.webp?v='+(k==='crack'?166:85))","kReg('taro_'+k,'assets/spr/taro_'+k+'.webp?v='+(k==='crack'?166:k==='golem'?171:85))")
R("kReg('yuki_bear','assets/spr/yuki_bear.webp?v=95')","kReg('yuki_bear','assets/spr/yuki_bear.webp?v=171')")
R("kReg('aria_phx','assets/spr/aria_phx.webp?v=84')","kReg('aria_phx','assets/spr/aria_phx.webp?v=171')")
R("h=260+200*g,fw=381,w=h*fw/380","h=260+200*g,fw=P.width/3,w=h*fw/380")
# tulisan tombol jurus selalu muat di dalam lingkaran
R("else if(!num){g.font=`800 ${lab.length>6?11:13}px Kanit`;g.fillText(lab,0,5)}});","else if(!num){let z=lab.length>6?11:13;g.font=`800 ${z}px Kanit`;const mw=g.measureText(lab).width,xw=b.r*2-5;if(mw>xw)g.font=`800 ${Math.max(8,z*xw/mw).toFixed(1)}px Kanit`;g.fillText(lab,0,5)}});")
# panah MAJU dipindah ke atas supaya tidak menimpa tombol ULT dan jurus
R("const ax=cam+W-70,ay=250;","const ax=cam+W-66,ay=128;")
R("ctx.fillText('MAJU',ax+4,ay+44)","ctx.fillText('MAJU',ax+8,ay+42)")
