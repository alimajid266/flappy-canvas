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
      const g=window.__game,l=g.gameOver.layout;
      if(!l)return null;
      g.startPlaying();g.endGame();g.shakeTime=0;
      const handled=g.handleCanvasAction(200,l.menuY+l.menuHeight/2);
      return [l.retryY,l.retryHeight,l.menuY,l.menuHeight,handled,g.machine.name];
    """)
    assert result is not None,'game-over layout is not explicit/testable'
    retry_y,retry_h,menu_y,menu_h,handled,state=result
    assert retry_y<=345 and menu_y+menu_h<=420 and menu_y-(retry_y+retry_h)>=7,result
    assert handled and state=='MENU',result
    print('GAME-OVER BUTTON LAYOUT PASS:',result)
finally:driver.quit()
