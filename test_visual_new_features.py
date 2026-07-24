from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.set_window_size(1280,900);driver.get('http://127.0.0.1:8765/');time.sleep(.2)
    driver.save_screenshot(ROOT+'/updated-full-ui.png')
    driver.execute_script("window.__game.sound.muted=true")
    time.sleep(.03)
    driver.save_screenshot(ROOT+'/updated-muted.png')
    driver.execute_script("""
      const g=window.__game;g.startPlaying();g.previousGhostCount=300;
      for(let i=0;i<300;i++) g.previousGhost[i]=235+Math.sin(i*.08)*70;
      g.ghostPlaybackTime=1;g.bird.y=355;g.bird.vy=0;g.pipes.pipes.length=0;
    """);time.sleep(.04)
    driver.save_screenshot(ROOT+'/updated-ghost.png')
    driver.execute_script("const g=window.__game;g.endGame();g.shakeTime=0");time.sleep(.04)
    driver.save_screenshot(ROOT+'/updated-game-over.png')
    print('NEW VISUAL CAPTURES PASS')
finally:driver.quit()
