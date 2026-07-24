from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time

options=Options(); options.add_argument('-headless'); options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service('/home/ali/flappy-canvas/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/'); time.sleep(.2)
    driver.execute_script("window.__game.startPlaying()")
    x1=driver.execute_script('return window.__game.pipes.pipes[0].x')
    time.sleep(.12)
    x2=driver.execute_script('return window.__game.pipes.pipes[0].x')
    assert x2<x1,(x1,x2)
    spawn=driver.execute_script("""
      const p=window.__game.pipes; p.pipes.length=0; p.pipes.push({x:180,gapY:300,gapHeight:150,passed:false}); p.update(0);
      return [p.pipes.length,p.pipes[1].x-p.pipes[0].x];
    """)
    assert spawn==[2,220],spawn
    cleanup=driver.execute_script("""
      const p=window.__game.pipes; const dead={x:-61,gapY:300,gapHeight:150,passed:false}; p.pipes.length=0; p.pipes.push(dead); p.update(0);
      return [p.pipes.includes(dead),p.pipes.length];
    """)
    assert cleanup==[False,1],cleanup
    collision=driver.execute_script("""
      const p=window.__game.pipes,b=window.__game.bird; p.pipes.length=0; p.pipes.push({x:90,gapY:300,gapHeight:150,passed:false}); b.y=100;
      const pipeHit=p.collides(b); p.pipes.length=0; b.y=550; const boundaryHit=p.collides(b); return [pipeHit,boundaryHit];
    """)
    assert collision==[True,True],collision
    errors=driver.execute_script('return window.__errors.slice()'); assert not errors,errors
    print(f'PHASE 2 PASS: movement={x1:.1f}->{x2:.1f}, spacing=220, dead pipe spliced, collisions reliable, errors=0')
finally:
    driver.quit()
