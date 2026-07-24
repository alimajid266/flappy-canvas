from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time

root=Path('/home/ali/flappy-canvas')
html=(root/'index.html').read_text()
assert html.count('createLinearGradient(')==1
assert '.filter(' not in html and '.map(' not in html
assert 'requestAnimationFrame' in html and 'Math.min((time - this.lastTime) / 1000, 0.1)' in html
assert 'splice(i, 1)' in html
for required in ('1400 * dt','this.vy = -420','Math.min(600','Math.min(300','Math.max(110','new StateMachine','class InputManager','class Storage','class SoundManager'):
    assert required in html,required

options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(str(root/'geckodriver')))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.35)
    canvas=driver.find_element(By.ID,'game')
    dimensions=driver.execute_script('return [game.width,game.height,game.clientWidth,game.clientHeight,window.devicePixelRatio||1,window.__game.background.clouds.length,window.__game.machine.name]')
    assert abs(dimensions[0]-dimensions[2]*dimensions[4])<=2 and abs(dimensions[1]-dimensions[3]*dimensions[4])<=2,dimensions
    assert dimensions[5:]==[4,'MENU'],dimensions
    driver.execute_script("localStorage.removeItem('flappyCanvas.muted');window.__game.sound.muted=false;window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyM'}))")
    muted=driver.execute_script("return [window.__game.sound.muted,localStorage.getItem('flappyCanvas.muted')]")
    assert muted==[True,'true'],muted
    driver.refresh();time.sleep(.25)
    assert driver.execute_script('return window.__game.sound.muted') is True
    canvas=driver.find_element(By.ID,'game')
    # Compose a stable gameplay frame for visual inspection.
    driver.execute_script("""
      const g=window.__game;g.startPlaying();g.bird.y=245;g.bird.vy=80;g.score=7;g.pipes.pipes.length=0;
      g.pipes.pipes.push({x:180,gapY:275,gapHeight:150,passed:false});g.pipes.pipes.push({x:400,gapY:330,gapHeight:150,passed:false});
    """)
    time.sleep(.08)
    canvas.screenshot(str(root/'flappy-preview.png'))
    errors=driver.execute_script('return window.__errors.slice()')
    assert not errors,errors
    print('PHASES 4-5 PASS: polished canvas rendered, 4 reusable clouds, persistent mute, Web Audio initialized safely, errors=0')
    print('FINAL PASS: optimization/source checks passed; preview saved to flappy-preview.png')
finally:
    driver.quit()
