from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.15)
    result=driver.execute_script("""
      const g=window.__game,initial=g.biome;
      const handled=g.handleMenuKey(new KeyboardEvent('keydown',{code:'ArrowRight',key:'ArrowRight'}));
      return [g.biomes && g.biomes.length,initial,g.biome,handled,g.background.biomeIndex,localStorage.getItem('flappyCanvas.biome')];
    """)
    assert result[0]>=3 and result[1]!=result[2] and result[3] and result[4]>=0 and result[5]==result[2],f'biome selector failed: {result}'
    selected=result[2];driver.refresh();time.sleep(.15)
    persisted=driver.execute_script("return window.__game.biome")
    assert persisted==selected,f'biome did not persist: {selected} -> {persisted}'
    print('BIOME SELECTION PASS:',result)
finally:driver.quit()
