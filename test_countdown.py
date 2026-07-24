from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.15)
    normal=driver.execute_script("""
      const g=window.__game;g.returnToMenu();g.menu.flap();
      const started=[g.machine.name,g.bird.vy];g.endGame();g.gameOver.flap();
      return [started,[g.machine.name,g.bird.vy]];
    """)
    assert normal==[['PLAYING',-420],['PLAYING',-420]],f'normal start/retry must not count down: {normal}'
    resumed=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.bird.y=333;g.pipes.pipes[0].x=321;g.background.groundOffset=17;
      g.togglePause();g.togglePause();
      const states=[[g.machine.name,g.countdown.style,g.countdown.getLabel(),g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset]];
      g.update(.99);states.push([g.countdown.getLabel(),g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset]);
      g.update(.02);states.push([g.countdown.getLabel(),g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset]);
      g.update(1);states.push([g.countdown.getLabel(),g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset]);
      g.update(1);states.push([g.machine.name,g.bird.y,g.pipes.pipes[0].x,g.background.groundOffset]);
      return states;
    """)
    assert resumed[0][:3]==['COUNTDOWN','digits-only','3'],resumed
    assert [resumed[1][0],resumed[2][0],resumed[3][0]]==['3','2','1'],resumed
    frozen=resumed[0][3:]
    assert all(row[1:]==frozen for row in resumed[1:4]),f'resume countdown moved world: {resumed}'
    assert resumed[4][0]=='PLAYING',resumed
    print('RESUME-ONLY COUNTDOWN PASS:',normal,resumed)
finally:driver.quit()
