from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time

ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.15)
    frozen=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.background.groundOffset=12;g.background.clouds[0].x=42;g.endGame();
      const before=[g.background.groundOffset,g.background.clouds[0].x,g.background.buildingOffset,g.background.bushOffset];g.gameOver.update(.1);
      return [before,[g.background.groundOffset,g.background.clouds[0].x,g.background.buildingOffset,g.background.bushOffset]];
    """)
    assert frozen[0]==frozen[1],f'GAME_OVER scenery moved: {frozen}'

    stable_gap=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.bird.y=250;g.bird.vy=0;g.pipes.pipes.length=0;
      g.pipes.addPipe(60);const p=g.pipes.pipes[0];p.gapY=260;
      const topBefore=p.gapY-(p.gapHeight===undefined?g.pipes.gapHeight:p.gapHeight)/2;g.playing.update(0);
      const topAfter=p.gapY-(p.gapHeight===undefined?g.pipes.gapHeight:p.gapHeight)/2;
      return [topBefore,topAfter,g.pipes.gapHeight,p.gapHeight];
    """)
    assert stable_gap[0]==stable_gap[1],f'visible pipe gap resized on pass: {stable_gap}'
    print('MOTION REGRESSIONS PASS: GAME_OVER frozen and visible pipe gap remains stable')
finally:
    driver.quit()
