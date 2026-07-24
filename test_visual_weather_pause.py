from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.set_window_size(1280,900);driver.get('http://127.0.0.1:8765/');time.sleep(.2)
    driver.execute_script("const g=window.__game;g.weatherMode='CLEAR';g.weather.setMode('CLEAR');g.machine.set('MENU',g.menu)")
    time.sleep(.08);driver.save_screenshot(ROOT+'/weather-clear-menu.png')
    driver.execute_script("const g=window.__game;g.weatherMode='RAIN';g.weather.setMode('RAIN');g.machine.set('MENU',g.menu)")
    time.sleep(.15);driver.save_screenshot(ROOT+'/weather-rain-menu.png')
    driver.execute_script("const g=window.__game;g.startPlaying();g.pipes.collides=()=>false;g.bird.y=300;g.bird.vy=0")
    time.sleep(.15);driver.save_screenshot(ROOT+'/weather-rain-playing.png')
    driver.execute_script("window.__game.togglePause()")
    time.sleep(.03);driver.save_screenshot(ROOT+'/paused-overlay.png')
    errors=driver.execute_script('return window.__errors.slice()');assert not errors,errors
    print('CLEAR + RAIN + PAUSE VISUAL CAPTURES PASS')
finally:driver.quit()
