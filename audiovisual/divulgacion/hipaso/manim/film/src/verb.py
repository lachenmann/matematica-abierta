from manim import *
import numpy as np
P='#F7F2E7';I='#163F41';T='#18776F';A='#AC5E26';G='#737B60';F='Lora'
config.pixel_width=1920;config.pixel_height=1080;config.frame_rate=24
config.background_color=P
class Verb(Scene):
 def construct(self):
  def tx(s,h,y,col=I,italic=False,f=F):
   return Text(s,font=f,color=col,slant=ITALIC if italic else NORMAL,disable_ligatures=True).set_height(h).move_to([0,y,0])
  def go(t):
   sec=round((t-72.5-self.time)*24)
   if sec>0:self.wait(sec/24)
  def beats(n):return dict(run_time=n/24)
  head=tx("01   /   EL TESTIMONIO DE UN ALUMNO",.2,2.95,T,f="Inter").to_edge(LEFT,buff=.88)
  line=Line([-6.2,2.57,0],[6.2,2.57,0],color=G,stroke_opacity=.6,stroke_width=1.35)
  self.add(head)
  def part(s,c=I):
   return Text(s,font=F,font_size=44,color=c,disable_ligatures=True)
  pieces=VGroup(*[part(s) for s in ['«Fue el primero que','nos','lo','explicó','».']]).arrange(RIGHT,buff=.165,aligned_edge=DOWN)
  pieces.scale_to_fit_width(11.52).move_to([-.28,.55,0])
  prefix,nos,lo,verb,marks=pieces
  def base(m,g=None):return (g if g is not None else m)[0].get_bottom()[1]
  for o,n in [(nos,0),(lo,0),(verb,0),(marks,1)]:
   o.shift(UP*(base(prefix)-o[n].get_bottom()[1]))
  marks.next_to(verb,RIGHT,buff=.02,coor_mask=RIGHT)
  # Drop final punctuation after the quotations, keeping the sentence intact.
  self.play(Create(line),FadeIn(prefix,shift=.11*UP),**beats(16))
  self.play(LaggedStart(*[FadeIn(p,shift=.11*UP) for p in pieces[1:]],lag_ratio=.25),**beats(30))
  go(75.8)
  bar=Line(nos.get_corner(DL)+.14*DOWN,nos.get_corner(DR)+.14*DOWN,color=A,stroke_width=4)
  self.play(Create(bar),nos.animate.set_color(A),**beats(18))
  lower=tx("El primero en esta sala",.37,-1.1,G,True)
  self.play(FadeIn(lower,shift=.15*UP),**beats(20))
  go(79.99)
  copy=nos.copy()
  self.play(nos.animate.shift(.72*DOWN).set_opacity(0),Uncreate(bar),FadeOut(lower),**beats(23))
  go(81.6)
  span=DashedLine(copy.get_corner(DL)+.09*DOWN,copy.get_corner(DR)+.09*DOWN,dash_length=.078,color=G,stroke_width=2)
  self.play(Create(span),**beats(14))
  go(84.96)
  local=tx("en esta sala",.43,-1.21,G,True).shift(LEFT*2.85)
  world=tx("en el mundo",.43,-1.21,T,True).shift(RIGHT*2.85)
  arrow=Arrow(LEFT*1.04+DOWN*1.21,RIGHT*1.04+DOWN*1.21,buff=0,stroke_width=3,max_tip_length_to_length_ratio=.12,color=A)
  self.play(FadeIn(local,shift=.18*RIGHT),**beats(16))
  go(87.61)
  self.play(GrowArrow(arrow),FadeIn(world,shift=.16*RIGHT),**beats(27))
  go(90.89)
  self.play(FadeOut(VGroup(local,arrow,world)),**beats(14))
  go(93.0)
  v=verb.copy()
  self.play(verb.animate.set_color(A),**beats(16))
  new=part("descubrió",T)
  new.scale(verb[0].height/new[1].height)
  new.move_to(verb.get_left(),aligned_edge=LEFT)
  new.shift(UP*(base(prefix)-base(new)))
  oldleft=new.get_left()
  if new.get_right()[0]>5.91:new.stretch_to_fit_width(5.91-new.get_left()[0]).move_to(oldleft,aligned_edge=LEFT)
  self.play(ReplacementTransform(verb,new),marks.animate.shift((new.get_right()[0]-v.get_right()[0])*RIGHT),**beats(23))
  go(96.34)
  row=VGroup(tx("Explicar",.45,0,G,True),tx("≠",.38,0,A,False,"DejaVu Sans"),tx("descubrir",.45,0,T,True)).arrange(RIGHT,buff=.4).move_to([0,-1.16,0])
  self.play(LaggedStart(*[FadeIn(p,shift=.15*UP) for p in row],lag_ratio=.42),**beats(37))
  go(102.48)
  self.play(*[FadeOut(p) for p in list(self.mobjects)],**beats(21))
  go(103.5)
