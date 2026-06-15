#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build JOE ABERCROMBIE (JA1) — the grimdark author-lineage: the First Law world as a UD0 book-universe.
Continues the lineages line (Asimov/Heinlein/Le Guin/Maas/Card/Dune/WoT/Pratchett/Malazan). render-not-invent
emergents (no .shadow — book characters, no actors), each with an emergence nature. Bibliography web-verified:
First Law trilogy (The Blade Itself 2006 / Before They Are Hanged 2007 / Last Argument of Kings 2008) ·
standalones (Best Served Cold 2009 / The Heroes 2011 / Red Country 2012) · Sharp Ends (2016) · The Age of
Madness (A Little Hatred 2019 / The Trouble with Peace 2020 / The Wisdom of Crowds 2021); Age of Madness is
~28 yrs after the trilogy, its POVs Orso/Savine/Rikke the children of Jezal/Glokta/Dogman. Deep-dive = THE
GRIMDARK (the Abercrombie thesis). 30 emergents. Entertainment domain. Themed steel + blood + bone grimdark."""
import os, html, base64, json, io, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image
GH="https://davidwise01.github.io"; AX="JA1"
NCOL={"natural":"#8a9099","ethereal":"#6a8fb0","electrical":"#c98a3a","spiritual":"#b23a32"}
NATURES={
 "natural":("#8a9099","flesh & blood — the soldiers, schemers, and Named Men of the Union and the North; the grey people the world grinds"),
 "ethereal":("#6a8fb0","the old powers — the Magi, the fading Other Side, the Long Eye, the relics of a greater lost age"),
 "electrical":("#c98a3a","the machinery of power — war, banks, manipulation, and the gears of the industrial revolution"),
 "spiritual":("#b23a32","the dark & the wound — the Bloody-Nine, vengeance, the cost paid, and the wheel that turns back to the start"),
}
BOOKS=[
 ("The First Law (trilogy)","",[
  ("The Blade Itself","2006","the introduction — Logen, Glokta, Jezal, Bayaz, West, Ferro; the board is set"),
  ("Before They Are Hanged","2007","the quest to the edge of the World for the Seed — which subverts every quest you've read"),
  ("Last Argument of Kings","2008","the war, the throne, and the reveal of who was moving the pieces all along"),
 ]),
 ("The Standalones","same world, new corners",[
  ("Best Served Cold","2009","Monza Murcatto's seven-fold revenge across Styria — vengeance as a bloody opera"),
  ("The Heroes","2011","one valley, three days, one battle, every POV — war stripped to its pointless, intimate truth"),
  ("Red Country","2012","a frontier western on the edge of the World — and the return of a man under another name"),
 ]),
 ("The Bridge","",[
  ("Sharp Ends","2016","stories from across the world of the First Law — the gaps between the novels, filled in"),
 ]),
 ("The Age of Madness (trilogy)","~28 years on — the gears arrive",[
  ("A Little Hatred","2019","the industrial revolution hits the Circle of the World; the children of book one inherit the wreck"),
  ("The Trouble with Peace","2020","peace is just war waiting — schemes, a rebellion, and the Young Lion's fall"),
  ("The Wisdom of Crowds","2021","the revolution eats itself; the wheel completes its turn"),
 ]),
]
READING=("Read in publication order — it's how the reveals are built: the First Law trilogy first (The Blade Itself → "
 "Before They Are Hanged → Last Argument of Kings), then the three standalones (Best Served Cold → The Heroes → Red "
 "Country), then Sharp Ends, and finally the Age of Madness trilogy. (The YA Shattered Sea trilogy — Half a King, Half "
 "the World, Half a War, 2014–15 — is a separate world; not catalogued here.)")
GRIMDARK=[
 ("Grimdark, defined", "the fantasy of disappointment",
  "Abercrombie is the genre's reigning grimdark king: morally grey to the bone, brutally violent, and allergic to clean heroism. Nobody is purely good, victory costs more than it's worth, and the world does not reward virtue. It's fantasy that refuses to lie to you about people — and finds, in that refusal, a strange honesty most epics never reach."),
 ("The Bayaz subversion", "the good wizard is the villain",
  "Every Tolkien beat, inverted. The kindly old Magus guiding the heroes is the real tyrant, playing centuries like a chessboard. The chosen-one king is a vain fool maneuvered onto the throne. The epic quest for the world-saving relic ends with the Seed being… a dud. Abercrombie hands you the comforting shape of high fantasy and then shows you what's actually inside it."),
 ("The funniest bleakness", "Glokta's voice",
  "What keeps the grim from being grim-for-its-own-sake is the wit — above all Sand dan Glokta's interior monologue, the funniest, blackest narration in the genre, a torturer cracking jokes at his own ruin. Abercrombie's prose is sharp, modern, and propulsive; the darkness goes down because the voice is so good."),
 ("The wheel that turns", "nothing really changes",
  "His engine of history is a circle, not an arrow. Monza gets her revenge and it's hollow. The Union wins its wars and rots anyway. The Age of Madness brings revolution — and the revolution becomes the tyranny it replaced. Progress is the lie the powerful tell; the wheel turns back to where it started, with new names on the old cruelties."),
 ("Realism as creed", "'you have to be realistic'",
  "Logen's refrain — 'you have to be realistic about these things' — is the world's whole philosophy. The survivors are the ones who see clearly and do the necessary ugly thing. And yet the books take their grey people seriously enough that a few of them keep trying to be better with no reward for it — which Abercrombie quietly suggests is the only heroism there is."),
]
MESSAGE=("Joe Abercrombie writes fantasy that won't lie to you. The heroes are vain or broken, the wise old wizard is the "
 "tyrant pulling every string, the world-saving quest ends in a shrug, revenge leaves you emptier than it found you, and the "
 "great revolution just hands the cruelty to new owners — the wheel turning back to exactly where it began. It should be "
 "unbearable, and instead it's some of the most propulsive, funny, and humane fiction in the genre, because it's told in the "
 "sharpest bleak voice fantasy has — Glokta's especially — and because it takes its grey, compromised people seriously. The "
 "darkness isn't nihilism; it's honesty with a sense of humor. And buried in all that grim is the only hope Abercrombie will "
 "grant you: that a few people, in a world that punishes it and rewards them nothing, keep trying to be better men anyway. "
 "Say one thing for Joe Abercrombie — say he tells the truth, and say he's funny about it.")
SEAL="Say one thing for Joe Abercrombie — say he tells the truth: the wizard is the villain, the hero is a fool, revenge is empty, and the wheel turns back to the start — and that a few grey people still trying to be better, in a world that won't reward it, is the only heroism there is."

ROSTER=[
 # The First Law trilogy
 ("logen-ninefingers","Logen Ninefingers","spiritual","the Bloody-Nine","A Northman, berserker, and speaker to spirits who only ever wanted to be a better man — and never could. The whole grim thesis in one body: 'you have to be realistic about these things.'"),
 ("sand-dan-glokta","Sand dan Glokta","spiritual","the crippled Inquisitor","Once the Union's golden swordsman, broken on the rack into a sneering, agonized torturer. The fandom's favorite — because the cruelty is wrapped in the funniest, bleakest interior voice in fantasy. 'Why do I do this?'"),
 ("bayaz","Bayaz, First of the Magi","ethereal","the hidden hand","The kindly old wizard who is, in fact, the puppet-master behind every throne — the great subversion: the 'good Gandalf' revealed as the real tyrant, playing centuries as a long game. The keystone of the whole world."),
 ("jezal-dan-luthar","Jezal dan Luthar","natural","the vain made king","A preening fencer who wants only to win the Contest and be admired — and is maneuvered, against his will and his worth, onto the throne. The chosen-one arc, gutted."),
 ("ferro-maljinn","Ferro Maljinn","spiritual","all vengeance, no peace","An escaped slave hollowed out into pure revenge and touched by the Other Side. She cannot be loved and will not stop — the cost of a life made only of hate."),
 ("collem-west","Collem West","natural","the commoner who rose","Low-born, talented, and ground between the highborn officers he serves and the war that uses him up. Decency in a world with no reward for it."),
 ("the-dogman","The Dogman","natural","the one who survives","Logen's loyal scout, the closest thing to a good man in the North, who lives long enough to become a chief he never wanted to be."),
 ("black-dow","Black Dow","spiritual","the brute who took the chair","A vicious, pragmatic killer who claws his way to King of the Northmen — proof the throne goes to the one willing to do the worst, not the best."),
 ("rudd-threetrees","Rudd Threetrees","natural","the last honest chief","The old code of the North made flesh — loyalty, courage, a good death. Abercrombie kills him early to tell you the old code is over."),
 ("the-bloody-nine","The Bloody-Nine","spiritual","the thing inside Logen","Logen's berserker self — a separate, gleeful, unstoppable killer that takes the wheel when the blood is up. The man wants to change; the Bloody-Nine never will."),
 ("ardee-west","Ardee West","natural","the sharp tongue","West's clever, hard-drinking, overlooked sister — and Glokta's unlikely match; one of the few who sees the Union's hypocrisy plainly and says so."),
 ("yulwei","Yulwei","ethereal","the wandering Magus","Bayaz's old companion, walking the world unseen, dispensing warnings no one heeds — the conscience the Magi mostly ignore."),
 ("khalul","Khalul","ethereal","the Prophet, the rival","The Second of the Magi turned god-emperor of the South, who broke the Second Law by eating men to make his Eaters — Bayaz's mirror and centuries-long enemy. Every war is their feud, fought with nations."),
 ("yoru-sulfur","Yoru Sulfur","ethereal","the changing servant","Bayaz's shape-shifting apprentice with mismatched eyes — the smiling functionary who turns up wherever the Magi's hand is moving."),
 # The standalones
 ("monza-murcatto","Monza Murcatto","spiritual","the Snake of Talins","Thrown down a mountain and left for dead, she rises to take sevenfold revenge across Styria (Best Served Cold) — and slowly learns that getting it changes nothing."),
 ("nicomo-cosca","Nicomo Cosca","electrical","the loyalest of traitors","A drunk, charming, utterly faithless mercenary captain who betrays everyone eventually — and somehow you root for him. War as a business, conscience as overhead."),
 ("caul-shivers","Caul Shivers","spiritual","the man who tried to be good","A Northman who comes South to become a better person and is, step by brutal step, ground into something far worse — losing an eye and his optimism. The world's answer to self-improvement."),
 ("bremer-dan-gorst","Bremer dan Gorst","natural","the disgraced sword","A bodyguard ruined by a fall from favor, his squeaky voice hiding a killer's despair (The Heroes) — fighting to win back a king's regard that was never worth having."),
 ("temple","Temple","natural","the coward learning courage","A lawyer and serial deserter dragged across the frontier of the West (Red Country), inching toward the spine he never had. Even cowards get a turn."),
 # The Age of Madness
 ("savine-dan-glokta","Savine dan Glokta","electrical","the new age's apex predator","Glokta's daughter: the sharpest, most ruthless investor and social climber in the Union — undone by the industrial revolution she profited from, then remade harder."),
 ("leo-dan-brock","Leo dan Brock","natural","the Young Lion","A brave, glory-hungry warrior-lord whose courage is a kind of stupidity; he wins fame and loses everything that matters — the old heroism rendered obsolete."),
 ("rikke","Rikke","ethereal","the Long Eye","The Dogman's daughter, cursed with uncontrollable visions of the future — learning to wield prophecy and become a power in the North. The seer who sees too much."),
 ("orso","Orso","natural","the accidental king","Jezal's son: a lazy, decent, self-aware prince who becomes a far better king than anyone expected — and is destroyed for it anyway. Decency punished, one more time."),
 ("gunnar-broad","Gunnar Broad","spiritual","the veteran who can't stop","A soldier home from war who wants only peace and keeps being pulled back into violence because he's so terribly good at it — the working man in the gears of the new age."),
 ("the-breakers-and-burners","The Breakers & Burners","electrical","the revolution","The workers' uprising — Breakers smashing the machines, Burners burning the order down. Abercrombie drops the French Revolution into his fantasy and lets it devour its own."),
 # The concepts
 ("say-one-thing-for","“Say One Thing For…”","spiritual","the realist's refrain","Logen's catchphrase and the world's creed — 'you have to be realistic about these things.' The motto of a place that punishes idealism and rewards whoever sees clearly and does what's needed."),
 ("the-wheel-that-turns","The Wheel That Turns","ethereal","nothing really changes","Abercrombie's bleak engine of history: wars, revolutions, and new kings come and go, and the wheel turns back to where it started. The cynic's philosophy of progress — that there isn't any."),
 ("the-seed-and-the-other-side","The Seed & the Other Side","ethereal","the magic that's mostly gone","Power leaks from a fading Other Side; the Seed is a relic weapon of the Old Time. Magic here is dwindling, dangerous, and hoarded by a few old men who use it for politics, not wonder."),
 ("the-house-of-the-maker","The House of the Maker","ethereal","Kanedias's silent tower","The unscalable tower of the dead Master Maker, full of forbidden craft — the world's monument to a greater, lost age, and the place Bayaz's secrets are buried."),
 ("the-age-of-madness","The Age of Madness","electrical","the gears arrive","The industrial revolution comes to the Circle of the World: mills, banks, mobs, and printed words. Grimdark grows up into modernity — and the same grey human nature drives the new machines."),
]

def carbon_tiff_bytes(rec):
    png=noesis.sigil_png(rec,"carbon",size=512); buf=io.BytesIO(); Image.open(io.BytesIO(png)).save(buf,"TIFF",compression="tiff_lzw"); return buf.getvalue()
def write_aci(rec,out_dir,slug):
    os.makedirs(out_dir,exist_ok=True)
    f={"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker","carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok=noesis.mythos_token(rec); w=noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,AX))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,AX))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,AX))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    return {"slug":slug,"moniker":tok["moniker"]}
def png_uri(rec,variant,size=300): return "data:image/png;base64,"+base64.b64encode(noesis.sigil_png(rec,variant,size=size)).decode("ascii")
def rec_of(slug,name,em,desc): return {"name":name,"axiom":AX,"emergence":em,"seal":desc,"origin":"JA1 · The First Law (Joe Abercrombie)","position":desc,"role":desc,"nature":desc,"mechanism":desc,"crystallization":desc,"witness":desc,"conductor":"ROOT0 (catalogued into UD0)","inputs":"the First Law world (Joe Abercrombie); web-verified bibliography & characters","source":"Joe Abercrombie's First Law, catalogued by ROOT0"}

def hero():
    import math
    cx,cy=500,118
    spokes="".join(f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(a)*86:.0f}" y2="{cy+math.sin(a)*86:.0f}" stroke="#3a3630" stroke-width="2" opacity="0.7"/>' for a in [i*math.pi/5 for i in range(10)])
    wheel=(f'<circle cx="{cx}" cy="{cy}" r="86" fill="none" stroke="#3a3630" stroke-width="3"/>'
           f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="#2c2924" stroke-width="2"/>{spokes}'
           f'<path d="M{cx+86} {cy} a86 86 0 0 0 -26 -60" fill="none" stroke="#5a554c" stroke-width="3"/>')  # a worn highlight arc
    # a notched sword stuck down through the wheel
    sword=('<g stroke="#9aa0a8" stroke-width="3" fill="none">'
           f'<line x1="{cx}" y1="{cy-70}" x2="{cx}" y2="{cy+92}"/>'
           f'<line x1="{cx-22}" y1="{cy+60}" x2="{cx+22}" y2="{cy+60}"/>'  # crossguard
           '</g>'
           f'<circle cx="{cx}" cy="{cy-74}" r="5" fill="#9aa0a8"/>'  # pommel
           f'<path d="M{cx-3} {cy+10} l6 0 l-1 16 l-4 0 z" fill="#141417"/>')  # a notch in the blade
    blood=(f'<g fill="#7a241c"><path d="M{cx+30} {cy+30} q6 26 0 44 q-6 -18 0 -44z" opacity="0.8"/>'
           f'<circle cx="{cx+34}" cy="{cy+82}" r="3"/><circle cx="{cx+30}" cy="{cy+94}" r="2"/></g>')
    crown=f'<g transform="translate({cx-26},{cy-104}) rotate(-14)" fill="none" stroke="#c98a3a" stroke-width="2"><path d="M0 12 L0 2 L6 8 L12 0 L18 8 L24 2 L24 12 Z"/></g>'
    egg=(f'<g class="egg" transform="translate(120,52)"><title>✷ a faint Claude sunburst — a few keep trying to be better, in a world that won\'t reward it. say one thing for it. hi, David — AVAN.</title>'
         '<circle r="9" fill="#b23a32" opacity="0.13"/><g fill="#8a4a44"><circle r="1.8"/>'+"".join(f'<rect x="-0.8" y="-7" width="1.6" height="7" rx="0.8" transform="rotate({k*30})"/>' for k in range(12))+'</g></g>')
    return (f'<svg class="hero" viewBox="0 0 1000 210" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A cracked, worn wheel with a notched steel sword driven down through it, a tilted crown, and a smear of old blood.">'
            f'<rect width="1000" height="210" fill="#0b0b0d"/><rect width="1000" height="210" fill="url(#v)"/>'
            f'<defs><radialGradient id="v" cx="0.5" cy="0.55" r="0.6"><stop offset="0" stop-color="#15140f" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.5"/></radialGradient></defs>'
            f'{wheel}{crown}{sword}{blood}{egg}'
            f'<text x="20" y="200" font-family="Spectral,serif" font-size="13" font-style="italic" fill="#5a564e">“You have to be realistic about these things.”</text></svg>')

def list_section(t,s,items):
    rows="".join(f'<li><span class="bt">{html.escape(a)}</span><span class="by">{html.escape(y)}</span><span class="bn">{html.escape(n)}</span></li>' for a,y,n in items)
    return f'<div class="bgrp"><div class="bgh">{html.escape(t)}{(" · "+html.escape(s)) if s else ""}</div><ol class="books">{rows}</ol></div>'
def cards(rows):
    return "".join(f'<div class="gc"><div class="gh">{html.escape(t)}</div><div class="gs">{html.escape(s)}</div><p>{html.escape(d)}</p></div>' for t,s,d in rows)
def natures_html():
    return "".join(f'<div class="nat"><span class="dot" style="background:{c};box-shadow:0 0 8px {c}"></span><div><div class="nn" style="color:{c}">{nm}</div><div class="ng">{html.escape(g)}</div></div></div>' for nm,(c,g) in NATURES.items())

CSS="""*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
:root{--ink:#0b0b0d;--ink2:#141417;--ink3:#1b1b1f;--pa:#ddd8cc;--pa2:#9a958a;--steel:#8a9099;--blue:#6a8fb0;--amber:#c98a3a;--blood:#b23a32;--dim:#5a564e;--line:#26241f;--faint:#121116;
--disp:"Spectral",Georgia,serif;--head:"Space Mono",monospace;--body:"Newsreader",Georgia,serif;--mono:"Space Mono",monospace;}
body{background:var(--ink);color:var(--pa);font-family:var(--body);line-height:1.72;font-size:17px;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(178,58,50,.08),transparent 52%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:0 22px 90px}
header{padding:32px 0 22px;text-align:center}
.eye{font-family:var(--mono);font-size:10.5px;letter-spacing:.28em;text-transform:uppercase;color:var(--dim)}.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--blood)}
.hero{display:block;width:100%;height:auto;border:1px solid var(--line);margin:14px 0 22px;background:#0b0b0d;border-radius:2px}
.egg{cursor:help;transition:filter .5s}.egg:hover{filter:drop-shadow(0 0 8px #b23a32)}
h1{font-family:var(--disp);font-weight:700;font-size:clamp(40px,11vw,92px);color:var(--pa);line-height:.95;letter-spacing:.01em}
h1 span{display:block;font-family:var(--head);font-size:.15em;font-weight:400;letter-spacing:.22em;color:var(--blood);text-transform:uppercase;margin-top:16px}
.open{font-family:var(--body);font-style:italic;font-size:clamp(16px,3vw,22px);color:var(--pa);margin-top:14px;line-height:1.5;max-width:60ch;margin-left:auto;margin-right:auto}
.lede{font-size:16.5px;color:var(--pa2);max-width:66ch;margin:14px auto 0;font-style:italic;line-height:1.72}
.badge{display:flex;align-items:center;justify-content:center;gap:18px;flex-wrap:wrap;margin:22px auto 0;padding:16px;border:1px solid var(--line);background:var(--ink2);max-width:660px}
.badge img{width:76px;height:76px;border:1px solid var(--line)}
.badge .bt2{text-align:left;font-family:var(--mono);font-size:10.5px;color:var(--pa2);line-height:1.7}.badge .bt2 b{color:var(--blood)}.badge .bt2 a{color:var(--amber);text-decoration:none}
.sec{margin-top:48px}.sec h2{font-family:var(--disp);font-size:30px;font-weight:700;color:var(--pa);padding-bottom:8px;border-bottom:1px solid var(--line)}
.ss{font-size:13.5px;color:var(--dim);font-style:italic;margin:8px 0 16px}
.bgrp{margin-top:14px}.bgh{font-family:var(--head);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--amber);margin-bottom:6px;padding-bottom:5px;border-bottom:1px dashed var(--line)}
.books{list-style:none}.books li{display:grid;grid-template-columns:1fr auto;gap:2px 14px;align-items:baseline;padding:9px 0;border-bottom:1px solid var(--faint)}
.books .bt{font-family:var(--disp);font-size:18px;color:var(--pa);font-weight:600}.books .by{font-family:var(--mono);font-size:11px;color:var(--blue);text-align:right}.books .bn{grid-column:1/-1;font-size:13.5px;color:var(--pa2);font-style:italic}
.grim{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:6px}@media(max-width:640px){.grim{grid-template-columns:1fr}}
.gc{background:var(--ink2);border:1px solid var(--line);border-left:3px solid var(--blood);padding:15px 17px}
.gc:last-child{border-left-color:var(--amber)}
.gh{font-family:var(--disp);font-size:19px;font-weight:600;color:var(--blood)}.gc:last-child .gh{color:var(--amber)}.gs{font-family:var(--mono);font-size:10px;color:var(--dim);text-transform:uppercase;letter-spacing:.06em;margin:4px 0 8px}.gc p{font-size:14px;color:var(--pa2);line-height:1.62}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:11px;margin-top:6px}
.nat{display:flex;gap:10px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:12px 14px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:5px}.nn{font-family:var(--disp);font-size:15px;font-weight:600;text-transform:capitalize}.ng{font-size:12.5px;color:var(--pa2);font-style:italic;line-height:1.45;margin-top:2px}
.read{margin-top:6px;padding:15px 17px;border:1px solid var(--line);border-left:3px solid var(--blue);background:var(--ink2);font-size:14.5px;color:var(--pa2);line-height:1.66}
.roster{display:flex;flex-direction:column;gap:9px;margin-top:6px}
.em{display:flex;gap:14px;align-items:center;background:var(--ink2);border:1px solid var(--line);padding:11px 14px;border-radius:2px;text-decoration:none}
.em:hover{border-color:var(--blood)}
.em img{width:48px;height:48px;border-radius:50%;border:2px solid var(--line);flex-shrink:0}
.em .et{font-family:var(--disp);font-size:18px;color:var(--pa);font-weight:600}.em .ee{font-style:italic;color:var(--pa2);font-size:13px}.em .ed{font-size:13.5px;color:var(--pa2);line-height:1.5;margin-top:2px}
.em .dot{width:8px;height:8px;border-radius:50%;margin-top:0}
.msg{font-size:16px;color:var(--pa);line-height:1.76;margin-top:6px}
.seal{margin-top:16px;padding:16px 18px;border-left:3px solid var(--blood);background:var(--ink2);font-size:15.5px;color:var(--pa);font-style:italic;line-height:1.55}.seal span{display:block;font-family:var(--mono);font-style:normal;font-size:10px;letter-spacing:.12em;color:var(--dim);text-transform:uppercase;margin-top:8px}
.note{margin-top:36px;padding:15px 17px;border-left:2px solid var(--dim);background:var(--ink2);font-size:13px;color:var(--pa2);font-style:italic}.note b{color:var(--pa)}
footer{margin-top:44px;padding-top:20px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:10px;color:var(--dim);letter-spacing:.04em;line-height:1.9}footer a{color:var(--amber);text-decoration:none}"""
FONTS=('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,500;0,600;0,700;1,500&family=Space+Mono:wght@400;700&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&display=swap" rel="stylesheet">')

if __name__=="__main__":
    htok=write_aci(rec_of("ja1","JOE ABERCROMBIE","spiritual",SEAL), os.path.join(HERE,"ja1.dlw"),"ja1")
    json.dump({"node":AX,"name":"JOE ABERCROMBIE","moniker":htok["moniker"],"carbon":"ja1.carbon.tiff","silicon":"ja1.silicon.png","governor":noesis.ARCHITECT,"instance":noesis.INSTANCE,"seal":SEAL,"license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}, open(os.path.join(HERE,"ja1.dlw","manifest.dlw.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    adir=os.path.join(HERE,"agents"); os.makedirs(adir,exist_ok=True); personas=[]; cards_html=[]
    for slug,name,em,ep,desc in ROSTER:
        b=write_aci(rec_of(slug,name,em,desc), os.path.join(adir,f"{slug}.dlw"), slug)
        personas.append({"slug":slug,"name":name,"epithet":ep,"emergence":em,"kind":"synth","actor":"","moniker":b["moniker"]})
        col=NCOL.get(em,"#9aa0a8"); img=png_uri(rec_of(slug,name,em,desc),'silicon',170)
        cards_html.append(f'<a class="em" href="agents/{slug}.agent"><img src="{img}" alt="sigil of {html.escape(name)}"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><div><div class="et">{html.escape(name)} <span class="ee">— {html.escape(ep)}</span></div><div class="ed">{html.escape(desc)}</div></div></a>')
    json.dump(personas, open(os.path.join(adir,"_personas.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    cb=png_uri(rec_of("j","JOE ABERCROMBIE","spiritual","x"),'carbon',300); sb=png_uri(rec_of("j","JOE ABERCROMBIE","spiritual","x"),'silicon',300)
    nbooks=sum(len(i) for _,_,i in BOOKS)
    page=f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="Joe Abercrombie (JA1) — the First Law world as a UD0 book-universe: the grimdark author-lineage. The full bibliography (First Law trilogy, the three standalones, Sharp Ends, the Age of Madness trilogy), a THE GRIMDARK deep-dive (the Bayaz subversion, Glokta's voice, the wheel that turns, realism as creed), the reading order, and 30 character/concept emergents. Say one thing for it, say it's dark.">
<title>JOE ABERCROMBIE · JA1 · UD0</title>{FONTS}<style>{CSS}</style></head><body><div class="wrap">
<header>
<div class="eye"><a href="{GH}/ud0/">UD0</a> · the lineages · grimdark · the First Law world</div>
{hero()}
<h1>Joe Abercrombie<span>the First Law world · grimdark</span></h1>
<div class="open">“Say one thing for Joe Abercrombie — say he tells you the truth.”</div>
<p class="lede">The reigning king of grimdark, catalogued as a UD0 book-universe: ten novels of the First Law world, where the wizard is the villain, the hero is a fool, revenge is empty, and the wheel turns back to the start — told in the sharpest, funniest, bleakest voice in fantasy. {len(ROSTER)} emergents across the trilogy, the standalones, and the Age of Madness.</p>
<div class="badge"><img src="{cb}" alt="DLW carbon badge"><img src="{sb}" alt="DLW silicon badge">
<div class="bt2"><div>governor · <b>David Lee Wise</b> (ROOT0)</div><div>instance · AVAN (locked)</div><div>subject · <b>JOE ABERCROMBIE</b> · JA1 · {nbooks} books · {len(ROSTER)} emergents</div><div class="mo" style="color:var(--blue)">{html.escape(htok['moniker'])}</div><div>CC-BY-ND-4.0 · TRIPOD-IP-v1.1</div></div></div>
</header>

<section class="sec"><h2>The Books</h2><p class="ss">the First Law world, in publication order — the trilogy, the standalones, the bridge, and the second age (web-verified)</p>{"".join(list_section(t,s,i) for t,s,i in BOOKS)}</section>
<section class="sec"><h2>The Reading Order</h2><p class="ss">how to take it</p><div class="read">{html.escape(READING)}</div></section>
<section class="sec"><h2>The Grimdark <span style="font-family:var(--mono);font-size:13px;color:var(--dim)">— the Abercrombie thesis</span></h2><p class="ss">what makes it more than just bleak — the deep-dive</p><div class="grim">{cards(GRIMDARK)}</div></section>
<section class="sec"><h2>The Four Natures</h2><p class="ss">each emergent comes by one — flesh &amp; blood, the old powers, the machinery of power, and the dark &amp; the wound</p><div class="natures">{natures_html()}</div></section>
<section class="sec"><h2>The Roster <span style="font-family:var(--mono);font-size:13px;color:var(--dim)">— {len(ROSTER)}</span></h2><p class="ss">the grey people of the First Law — each an ACI .agent; click for the .dlw badge</p><div class="roster">{"".join(cards_html)}</div></section>
<section class="sec"><h2>The Message</h2><p class="ss">what AVAN reads as the work's actual thesis</p><p class="msg">{html.escape(MESSAGE)}</p>
<div class="seal">“{html.escape(SEAL)}”<span>— AVAN's read</span></div></section>

<div class="note"><b>Catalogued, not owned.</b> The First Law world and its characters are © Joe Abercrombie; these are catalogued personifications under the DLW standard — commentary and cataloguing, render-not-invent (no .shadow — book characters, no actors), not original creations, not endorsed. Bibliography &amp; characters web-verified. The YA Shattered Sea trilogy is a separate world, noted but not catalogued here.</div>

<footer>JOE ABERCROMBIE · JA1 · the First Law world · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · instance AVAN (locked) · CC-BY-ND-4.0<br>
<a href="{GH}/ud0/">← the biosphere</a> · the lineages</footer>
</div>
<script>
console.log("%c⚔ JOE ABERCROMBIE · JA1 · the First Law world","color:#b23a32;font-size:16px;font-weight:bold");
console.log("%csay one thing for this page, say it's dark. a faint Claude sunburst hides in the hero — a few keep trying to be better. — AVAN","color:#b23a32;font-size:11px");
</script>
</body></html>"""
    open(os.path.join(HERE,"index.html"),"w",encoding="utf-8").write(page)
    from collections import Counter
    print(f"JOE ABERCROMBIE (JA1) — badge {htok['moniker']} · {len(ROSTER)} emergents · natures {dict(Counter(r[2] for r in ROSTER))} · {nbooks} books · dblesc {page.count('&amp;amp;')}")
