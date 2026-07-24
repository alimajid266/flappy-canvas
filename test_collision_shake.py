from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.1)
    result=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.endGame();const started=g.shakeTime;g.update(.1);const decayed=g.shakeTime;
      return [started,decayed,g.machine.name];
    """)
    assert isinstance(result[0],(int,float)) and result[0]>0 and 0<=result[1]<result[0] and result[2]=='GAME_OVER',result
    print('COLLISION SHAKE PASS:',result)
finally:driver.quit()
