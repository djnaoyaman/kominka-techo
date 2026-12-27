"""Rebuild into a new directory. Run from a checkout with Python 3.10+."""
import os, shutil, sys, tempfile, subprocess, argparse
from pathlib import Path
tools=Path(__file__).resolve().parent
root=tools.parent
ap=argparse.ArgumentParser()
ap.add_argument('output',type=Path,help='New directory outside this checkout')
target=ap.add_mutually_exclusive_group()
target.add_argument('--pages',action='store_true',default=True,help='Build for GitHub Pages (default)')
target.add_argument('--legacy',dest='pages',action='store_false',help='Reproduce the original pre-migration release')
ap.add_argument('--cards',action='store_true',help='Typeset fresh share artwork using Node and sharp')
a=ap.parse_args()
out=a.output.resolve()
if out.is_relative_to(root) or out.exists():ap.error('Choose a new directory outside the checkout.')
out.mkdir(parents=True)
for d in ('img','logo'):shutil.copytree(root/d,out/d)
for f in ('serif.woff','bold.woff','editorial.ttf','mark.svg','Noto-LICENSE.txt','Editorial-LICENSE.txt'):
 shutil.copyfile(root/f,out/f)
with tempfile.TemporaryDirectory() as tmp:
 src=Path(tmp)/'source'
 shutil.copytree(tools/'source',src)
 art=src/'release/art'
 art.mkdir()
 for key in ('og','favicon.ico','favicon.png','mask-icon.svg','icon-192.png','icon-512.png','icon-maskable-512.png'):
  if key=='og':shutil.copytree(root/key,art/key)
  else:shutil.copyfile(root/key,art/key)
 env={**os.environ,'TECHO_DIST':str(out),'TECHO_URL':'https://djnaoyaman.github.io/kominka-techo/' if a.pages else 'https://kominka-techo.mossyelf3.chatgpt.site/','TECHO_CANONICAL':''}
 def build():
  subprocess.run([sys.executable,'-B','build.py'],cwd=src,env=env,check=True)
 build()
 if a.cards:
  for script in ('make-art.cjs','check-art.cjs'):
   subprocess.run(['node',str(tools/'source/release'/script),str(out),str(art)],check=True)
  build()
 subprocess.run([sys.executable,str(tools/'check_release.py'),str(out)],check=True)
