# the episode. scene(t) -> who stands where, camera, light; fx runs after the figures are posed
from city2 import *
TALK=json.load(open(HERE+'/audio/talk.json')) if (json:=__import__('json')) else None
P=rig.pose;mix=rig.mix;DUR=52.5;CUTS=[1.42,3.66,5.10,6.92,7.92,8.95,10.22,11.85,13.52,14.42,15.72,17.02,18.9,21.22,22.44,24.72,26.32,27.32,29.36,31.22,33.02,34.72,36.22,38.24,39.82,41.66,43.93,45.05,46.36,47.86,49.5,51.05]
MOOD.update(cosmos=dict(sky=['#2b3f8f','#22307c','#161f5c','#0d1340','#070a28'],fog='#24347a',cloud='#2a3a86',bg=1.,amb0=(.06,.09,.24),amb1=(.20,.32,.66),sunc=(.06,.16,.30),neonc=(0,0,0),stagec=(.20,1.0,1.3),key2c=(.18,.34,.62)),
 redsky=dict(sky=['#ff6a34','#c42c3a','#6e1c3c','#34122f','#140a1e'],fog='#7a2c3c',cloud='#7c2440',bg=1.,amb0=(.13,.05,.12),amb1=(.42,.18,.28),sunc=(1.15,.36,.16),neonc=(0,0,0),stagec=(0,0,0),key2c=(.40,.15,.20)),
 duel=dict(sky=['#ffb066','#ee7a6a','#94568e','#474088','#1a2058'],fog='#a06a86',cloud='#c06a7a',bg=1.,amb0=(.14,.10,.26),amb1=(.42,.32,.58),sunc=(1.25,.62,.32),neonc=(0,0,0),stagec=(0,0,0),key2c=(.26,.22,.40)),
 stop=dict(sky=['#16306e','#122458','#0c1842','#080f2e','#04081c'],fog='#142a60',cloud='#1a3068',bg=1.,amb0=(.05,.08,.20),amb1=(.18,.30,.56),sunc=(.04,.10,.20),neonc=(0,0,0),stagec=(.3,1.1,1.4),key2c=(.16,.30,.55)),
 gold=dict(sky=['#6a5a8c','#4a4482','#2f3068','#1c1f4c','#0b0d28'],fog='#4c4470',cloud='#4a4274',bg=1.,amb0=(.09,.08,.18),amb1=(.28,.25,.46),sunc=(.30,.24,.40),neonc=(0,0,0),stagec=(1.5,.95,.30),key2c=(.28,.24,.40)))
LT=dict(both=dict(key=(-.5,-.6,.6),keyc='#ffffff',shade='#7d74b8',rim=(.6,.7,.35),rimc='#ff6a5a',aura=(0,0,0)),cyan=dict(key=(-.45,-.6,.62),keyc='#f6fdff',shade='#6f7cc8',rim=(.6,.75,.4),rimc='#5fe8ff',aura=(0,0,0)),under=dict(key=(-.25,-.75,-.10),keyc='#eafcff',shade='#5c66b4',rim=(.6,.7,.45),rimc='#8fdcff',aura=(0,0,0)),
 red=dict(key=(-.5,-.6,.6),keyc='#ffe9e2',shade='#8a5a84',rim=(.65,.7,.3),rimc='#ff5a48',aura=(0,0,0)),dusk=dict(key=(-.6,-.5,.6),keyc='#fff6ea',shade='#8f84bc',rim=(.6,.75,.3),rimc='#ffb27a',aura=(0,0,0)),gold=dict(key=(-.6,-.5,.55),keyc='#f4f0ff',shade='#6c69a6',rim=(.55,.8,.35),rimc='#ffc24a',aura=(0,0,0)),
 stop=dict(key=(-.5,-.5,.6),keyc='#eafaff',shade='#4c5ca4',rim=(.6,.7,.3),rimc='#4fe6ff',aura=(0,0,0)))
