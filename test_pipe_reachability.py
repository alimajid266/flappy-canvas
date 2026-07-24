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
      const p=window.__game.pipes,oldRandom=Math.random;p.pipes.length=0;p.gapHeight=150;
      p.addPipe(0);p.pipes[0].gapY=450;Math.random=function(){return 0};p.addPipe(220);Math.random=oldRandom;
      return [p.pipes[0].gapY,p.pipes[1].gapY,p.pipes[1].gapY-p.pipes[0].gapY];
    """)
    assert -85<=result[2]<=110,f'next pipe transition is not reachability constrained: {result}'
    print('PIPE REACHABILITY PASS:',result)
finally:driver.quit()
