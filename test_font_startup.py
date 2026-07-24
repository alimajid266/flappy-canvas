from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/')
    deadline=time.time()+3
    ready=False
    while time.time()<deadline:
        ready=driver.execute_script("return window.__game && window.__game.fontReady === true")
        if ready:break
        time.sleep(.05)
    assert ready,'game did not explicitly wait for PixelArcade before starting'
    canvas_fonts=driver.execute_script("""
      const c=document.getElementById('game').getContext('2d'),fonts=[],original=c.fillText;
      c.fillText=function(){fonts.push(this.font);return original.apply(this,arguments)};
      window.__game.menu.draw(c);c.fillText=original;return fonts;
    """)
    assert canvas_fonts and all('PixelArcade' in f for f in canvas_fonts),f'canvas draw calls are not using loaded arcade font: {canvas_fonts}'
    print('DETERMINISTIC CANVAS FONT PASS:',sorted(set(canvas_fonts)))
finally:driver.quit()
