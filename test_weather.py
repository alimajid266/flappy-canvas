from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.15)
    driver.execute_script("localStorage.setItem('flappyCanvas.weather','METEORS')")
    driver.refresh();time.sleep(.15)
    result=driver.execute_script("""
      const g=window.__game;
      const clean=[g.weatherModes.slice(),g.weatherMode,g.weather.mode,!('meteors' in g.weather)];
      g.cycleWeather(1);const stored=localStorage.getItem('flappyCanvas.weather');
      const before=g.weather.rain[0].y;g.weather.update(.1);const moved=g.weather.rain[0].y!==before;
      g.startPlaying();const frozen=g.weather.rain[0].y;g.togglePause();g.update(1);
      return [clean,g.weatherMode,stored,moved,g.weather.rain[0].y===frozen];
    """)
    assert result==[[['CLEAR','RAIN'],'CLEAR','CLEAR',True],'RAIN','RAIN',True,True],result
    print('RAIN-ONLY WEATHER PASS:',result)
finally:driver.quit()
