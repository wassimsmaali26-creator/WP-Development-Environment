/* Minutage de l'edit, en secondes. Provisoire tant que le son n'est pas là. */
window.SYNC={
  lina:["wsh t'écoutes quoi","on t'entend depuis le couloir <span class=\"emj\">💀</span>","… ok j'ai compris"],
  me:["aléatoire de iss","monte le son et tu comprendras"],
  wall:["aléatoire","monte le son","aléatoire","tu comprendras","aléatoire","monte le son","aléatoire"],
  t:{n1:.5,n2:.95,unlock:1.9,dock:2.45,icon:3.05,stretch:3.65,type:4.3,typeEnd:5.3,pick:5.55,drop:6.4,
     kin:6.75,kinLock:8.0,wall:8.6,banner:10.2,open:10.85,type1:11.35,send1:12.25,type2:12.7,send2:13.85,reply:15.0,out:16.0},
  beats:Array.from({length:40},(_,i)=>6.4+i*.5),
  songAt:47,songLen:178,
  end:17.4
};
