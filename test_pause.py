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
      const g=window.__game;g.startPlaying();g.pipes.collides=()=>false;
      g.bird.y=222;g.bird.vy=100;g.pipes.pipes[0].x=355;g.background.groundOffset=17;g.ghostPlaybackTime=.5;
      const handled=g.handleCanvasAction(327,28);
      const before=[g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset,g.ghostPlaybackTime];
      g.update(1);
      const after=[g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset,g.ghostPlaybackTime];
      return [handled,g.machine.name,before,after,g.pauseButton];
    """)
    assert result[0] and result[1]=='PAUSED',result
    assert result[2]==result[3],f'paused world moved: {result}'
    b=result[4];assert b and b['x']+b['width']<=350,result
    print('PAUSE + FROZEN WORLD PASS:',result)
finally:driver.quit()
