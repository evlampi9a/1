# Generates the two Go variants from src/go-base.html
src=open('src/go-base.html').read()
V={
 'd2-aji.html':dict(MODE='aji',TITLE='Data for AI that acts — variant D2 · aji',
   DEF='<b>aji</b> <i>(n., Go)</i> — latent potential left in a position. The sparks rising from the board are exactly that: contested points that are not moves yet, but shape every move that follows.',
   METRIC='AJI', HINT='INFLUENCE · <em>POLICY TOP-3</em> · <u>UNEXPECTED MOVES</u><br>CLICK AN INTERSECTION TO PLAY'),
 'd3-search.html':dict(MODE='search',TITLE='Data for AI that acts — variant D3 · search',
   DEF='<b>aji</b> <i>(n., Go)</i> — latent potential left in a position. Before every move the model grows the futures it is weighing: each branch is a line of play, each level one more move ahead.',
   METRIC='PLY SEARCHED', HINT='<em>SEARCH TREE</em> · 3 LINES × 5 PLY<br>CLICK AN INTERSECTION TO PLAY'),
}
for fn,v in V.items():
    s=src
    for k,val in v.items(): s=s.replace('%%'+k+'%%',val)
    assert '%%' not in s, fn
    open(fn,'w').write(s)
print('ok')
