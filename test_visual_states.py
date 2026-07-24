from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.25)
    canvas=driver.find_element('id','game');canvas.screenshot(ROOT+'/retro-menu.png')
    driver.execute_script("const g=window.__game;g.startPlaying();g.score=12;g.best=12;g.newBest=true;g.bird.y=400;g.endGame()")
    time.sleep(.1);canvas.screenshot(ROOT+'/retro-game-over.png')
    errors=driver.execute_script('return window.__errors.slice()');assert not errors,errors
    print('VISUAL STATES PASS: menu and frozen game-over frames captured, errors=0')
finally:driver.quit()
