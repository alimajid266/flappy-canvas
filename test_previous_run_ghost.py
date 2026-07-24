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
      const g=window.__game;g.startPlaying();
      g.currentGhostCount=0;g.bird.y=210;g.recordGhostSample();g.bird.y=180;g.recordGhostSample();g.endGame();
      const recorded=[g.previousGhostCount,g.previousGhost[0],g.previousGhost[1]];
      g.startPlaying();g.ghostPlaybackTime=1/30;const replayY=g.getGhostY();
      return [recorded,replayY,ArrayBuffer.isView(g.currentGhost),ArrayBuffer.isView(g.previousGhost)];
    """)
    assert result==[[2,210,180],180,True,True],f'previous run was not recorded/replayed: {result}'
    print('PREVIOUS-RUN GHOST PASS:',result)
finally:driver.quit()
