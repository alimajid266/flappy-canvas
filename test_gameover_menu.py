from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.12)
    result=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.endGame();
      const handled=g.handleMenuKey(new KeyboardEvent('keydown',{code:'Enter',key:'Enter'}));
      return [handled,g.machine.name,g.bird.y,g.score];
    """)
    assert result==[True,'MENU',250,0],f'Enter did not return to a reset main menu: {result}'
    print('MAIN MENU OPTION PASS')
finally:driver.quit()
