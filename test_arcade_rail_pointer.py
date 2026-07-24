from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.1)
    ui=driver.execute_script("""
      const rail=document.querySelector('.game-rail'),active=document.querySelectorAll('.game-tile.active').length;
      const future=document.querySelectorAll('.game-tile.future').length;
      const g=window.__game;g.startPlaying();g.endGame();const handled=g.handleCanvasAction(200,415);
      return [!!rail,active,future,handled,g.machine.name];
    """)
    assert ui[0] and ui[1]==1 and ui[2]>=1 and ui[3:] == [True,'MENU'],f'arcade rail or clickable Main Menu action missing: {ui}'
    print('ARCADE RAIL + POINTER MENU PASS:',ui)
finally:driver.quit()
