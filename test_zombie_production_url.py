from pathlib import Path
html=Path('/home/ali/flappy-canvas/index.html').read_text()
url='https://zombie-defense-alimajid266s-projects.vercel.app/'
assert url in html,'Flappy must link to the stable Zombie Defense Vercel project alias'
assert 'pixel-zombie-defense-ali.vercel.app' not in html,'temporary Zombie hostname must be removed'
print('ZOMBIE PRODUCTION ARCADE URL PASS:',url)
