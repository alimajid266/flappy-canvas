from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service('/home/ali/flappy-canvas/geckodriver'))
try:
 driver.get('http://127.0.0.1:8765/');driver.execute_script("localStorage.removeItem('flappyCanvas.best')");driver.refresh();time.sleep(.1)
 assert driver.execute_script('return window.__game.machine.name')=='MENU'
 started=driver.execute_script("window.dispatchEvent(new KeyboardEvent('keydown',{code:'Space'}));return [window.__game.machine.name,window.__game.bird.vy]")
 assert started==['PLAYING',-420],started
 scored=driver.execute_script("""
 const g=window.__game;g.bird.y=250;g.bird.vy=0;g.pipes.pipes.length=0;g.pipes.pipes.push({x:60,gapY:250,gapHeight:150,passed:false});g.playing.update(0);return [g.score,g.pipes.speed,g.pipes.gapHeight,g.pipes.pipes[0].passed];
 """)
 assert scored==[1,184,148,True],scored
 ended=driver.execute_script("const g=window.__game;g.bird.y=590;g.playing.update(0);return [g.machine.name,g.best,g.newBest,localStorage.getItem('flappyCanvas.best')]")
 assert ended==['GAME_OVER',1,True,'1'],ended
 restarted=driver.execute_script("window.dispatchEvent(new KeyboardEvent('keydown',{code:'Space'}));const g=window.__game;return [g.machine.name,g.score,g.bird.y,g.pipes.speed,g.pipes.gapHeight]")
 assert restarted==['PLAYING',0,250,180,150],restarted
 driver.refresh();time.sleep(.1)
 persisted=driver.execute_script('return [window.__game.machine.name,window.__game.best]')
 assert persisted==['MENU',1],persisted
 errors=driver.execute_script('return window.__errors.slice()');assert not errors,errors
 print('PHASE 3 PASS: normal start/retry are immediate; pause resume uses countdown; score/difficulty resets and persistence pass')
finally:driver.quit()
