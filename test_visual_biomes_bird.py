from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.set_window_size(1280,900);driver.get('http://127.0.0.1:8765/')
    deadline=time.time()+3
    while time.time()<deadline:
        if driver.execute_script("return window.__game && window.__game.fontReady"):break
        time.sleep(.04)
    for name in ('CITY','SUNSET','NIGHT'):
        driver.execute_script("const g=window.__game;g.biome=arguments[0];g.background.setBiome(arguments[0]);g.machine.set('MENU',g.menu)",name)
        time.sleep(.04);driver.save_screenshot(ROOT+f'/biome-{name.lower()}.png')
    driver.execute_script("""
      const g=window.__game;g.biome='SUNSET';g.background.setBiome('SUNSET');g.startPlaying();
      g.pipes.pipes.length=0;g.previousGhostCount=0;g.bird.y=315;g.bird.vy=-100;g.bird.flap();
    """)
    time.sleep(.025);driver.save_screenshot(ROOT+'/rounded-bird-flap.png')
    print('BIOME + BIRD VISUAL CAPTURES PASS')
finally:driver.quit()
