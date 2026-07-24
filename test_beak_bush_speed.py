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
      const g=window.__game;g.background.groundOffset=0;g.background.bushOffset=0;g.background.update(.1,180);
      return [g.bird.beakLength,g.background.groundOffset,g.background.bushOffset];
    """)
    assert isinstance(result[0],(int,float)) and result[0]<=14,f'beak is not explicitly shortened: {result}'
    assert abs(result[1]-result[2])<.001,f'bushes and ground use different scroll pace: {result}'
    print('BEAK AND BUSH SPEED PASS:',result)
finally:driver.quit()
