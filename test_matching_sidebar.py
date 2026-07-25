from pathlib import Path
import re
roots=[Path('/home/ali/flappy-canvas/index.html'),Path('/home/ali/tower-defense-game/index.html')]
for path in roots:
    text=path.read_text()
    rail=re.search(r'<aside class="game-rail".*?</aside>',text,re.S)
    assert rail,'sidebar missing in '+str(path)
    html=rail.group(0)
    for required in ['PIXEL<br>ARCADE','FLAPPY CANVAS','ZOMBIE DEFENSE','music-toggle','sfx-toggle']:
        assert required in html,(path,required)
    assert re.search(r'class="game-tile active [^"]+"[^>]*>[^<]+<small>NOW PLAYING</small>',html),path
    assert re.search(r'class="game-tile available [^"]+"[^>]*>[^<]+<small>PLAY GAME</small>',html),path
    ids=re.findall(r'id="([^"]+)"',html)
    assert ids==['flappy-game-link','flappy-new-tab','zombie-game-link','zombie-new-tab','music-toggle','sfx-toggle'],(path,ids)
print('MATCHING PIXEL ARCADE SIDEBARS PASS')
