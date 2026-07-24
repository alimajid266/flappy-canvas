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
      const b=window.__game.bird;b.reset();b.flap();const kick=b.wingAngle;
      const raisedTipY=-16*Math.sin(kick)-8*Math.cos(kick);
      b.flapHold=0;let low=99,high=-99;
      for(let i=0;i<30;i++){b.updateWing(1/60,true);low=Math.min(low,b.wingAngle);high=Math.max(high,b.wingAngle)}
      return [b.spriteStyle,b.tailStyle,kick,raisedTipY,low,high,high-low];
    """)
    assert result[0]=='rounded' and result[1]=='rounded',f'bird body/tail are not using rounded design: {result}'
    assert result[2]>.8 and result[3]<-12 and result[6]>.8,f'wing lacks a visible raised kick/full cycle: {result}'
    print('ROUNDED BIRD + FLAP PASS:',result)
finally:driver.quit()
