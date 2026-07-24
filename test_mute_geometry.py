from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.1)
    extent=driver.execute_script("return window.__game.muteCrossExtent")
    assert isinstance(extent,(int,float)) and extent<=11,f'mute cross has no safe inner extent: {extent}'
    print('MUTE CROSS GEOMETRY PASS:',extent)
finally:driver.quit()
