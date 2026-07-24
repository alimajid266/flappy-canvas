from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.15)
    result=driver.execute_async_script("""
      const done=arguments[0],g=window.__game;g.startPlaying();
      g.pipes.collides=function(){return false;};
      g.bird.update=function(dt){this.y=260;this.vy=0;this.updateWing(dt,true);};
      let frames=0,start=performance.now(),last=start,maxDelta=0,totalDelta=0;
      function sample(now){const delta=now-last;last=now;if(delta>maxDelta)maxDelta=delta;totalDelta+=delta;frames++;
        if(now-start>=2000)done({fps:frames/((now-start)/1000),maxDelta:maxDelta,avgDelta:totalDelta/frames,startSpeed:g.pipes.speed});
        else requestAnimationFrame(sample);
      }requestAnimationFrame(sample);
    """)
    print('PERFORMANCE:',result)
    assert result['fps']>=50,f"Low rendering FPS: {result}"
finally:driver.quit()
