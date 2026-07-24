from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.2)
    loaded=driver.execute_async_script("""
      const done=arguments[0];document.fonts.ready.then(()=>done([
        document.fonts.check('10px "PixelArcade"'),
        getComputedStyle(document.querySelector('.game-tile')).fontFamily
      ]));
    """)
    source=open(ROOT+'/index.html',encoding='utf-8').read()
    assert loaded[0] and 'PixelArcade' in loaded[1],f'pixel font is not loaded/applied: {loaded}'
    assert 'Courier New' not in source,'legacy Courier font remains in the UI'
    print('RETRO PIXEL FONT PASS:',loaded)
finally:driver.quit()
