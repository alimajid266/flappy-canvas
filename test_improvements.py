from pathlib import Path
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT=Path('/home/ali/flappy-canvas')
html=(ROOT/'index.html').read_text()
assert 'strokeText(String(this.game.score)' not in html
assert 'const DIGIT_BITMAPS' in html and 'drawScoreDigits(context, this.game.score)' in html
assert 'this.speed = 180' in html and 'Math.min(300, this.speed + 4)' in html
assert 'Short, closed, tapered beak.' in html
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(str(ROOT/'geckodriver')))
try:
    driver.set_window_size(1280,900)
    driver.get('http://127.0.0.1:8765/');time.sleep(.25)
    canvas=driver.find_element('id','game')
    rect=driver.execute_script("const r=document.getElementById('game').getBoundingClientRect();return [r.width,r.height,r.width/r.height]")
    assert rect[0]>400 and rect[1]>600 and abs(rect[2]-2/3)<.01,rect
    driver.execute_script("""
      const g=window.__game;g.startPlaying();g.score=14;g.bird.y=245;g.bird.vy=0;g.pipes.pipes.length=0;
      g.pipes.pipes.push({x:210,gapY:300,gapHeight:150,passed:false});
    """)
    time.sleep(.08)
    canvas.screenshot(str(ROOT/'improved-gameplay.png'))
    errors=driver.execute_script('return window.__errors.slice()');assert not errors,errors
    print(f'IMPROVEMENTS PASS: display={rect[0]:.0f}x{rect[1]:.0f}, ratio={rect[2]:.4f}, score=14 custom segments, speed=180, errors=0')
finally:driver.quit()
