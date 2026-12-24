import glob
t=open('story.tpl.js').read(); s=''.join(open(f).read() for f in sorted(glob.glob('shots[0-9].js'))); open('story.js','w').write(t.replace('  /*SHOTS*/\n',s).replace('/*OVERLAY*/\n',open('overlay.js').read()))
