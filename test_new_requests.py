from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/');time.sleep(.15)
    top=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.pipes.pipes.length=0;g.bird.y=10;g.bird.vy=-420;g.playing.update(.05);
      return [g.machine.name,g.bird.y,g.bird.vy];
    """)
    assert top[0]=='PLAYING' and top[1]>=15,f'top edge killed or escaped: {top}'

    ground=driver.execute_script("""
      const g=window.__game;g.startPlaying();g.pipes.pipes.length=0;g.bird.y=544;g.bird.vy=600;g.playing.update(.05);
      return [g.machine.name,g.bird.y,g.bird.y+g.bird.radius];
    """)
    assert ground[0]=='GAME_OVER' and ground[2]<=560,f'bird penetrated visible ground: {ground}'

    moving=driver.execute_script("""
      const g=window.__game;const before=g.background.buildingOffset;g.menu.update(.25);return [before,g.background.buildingOffset];
    """)
    assert moving[1]!=moving[0],f'buildings remained static: {moving}'

    leaderboard=driver.execute_script("return [typeof window.__game.username,Array.isArray(window.__game.leaderboard)]")
    assert leaderboard==['string',True],f'username/leaderboard unavailable: {leaderboard}'

    saved=driver.execute_script("""
      localStorage.removeItem('flappyCanvas.username');localStorage.removeItem('flappyCanvas.leaderboard');
      const g=window.__game;g.username='';g.leaderboard.length=0;g.machine.set('MENU',g.menu);
      window.dispatchEvent(new KeyboardEvent('keydown',{key:'A',code:'KeyA'}));
      window.dispatchEvent(new KeyboardEvent('keydown',{key:'L',code:'KeyL'}));
      window.dispatchEvent(new KeyboardEvent('keydown',{key:'I',code:'KeyI'}));
      g.startPlaying();g.score=7;g.endGame();
      return [g.username,g.leaderboard[0].name,g.leaderboard[0].score,localStorage.getItem('flappyCanvas.username')];
    """)
    assert saved==['ALI','ALI',7,'ALI'],f'username/score was not saved: {saved}'
    driver.refresh();time.sleep(.1)
    persisted=driver.execute_script("return [window.__game.username,window.__game.leaderboard[0].name,window.__game.leaderboard[0].score]")
    assert persisted==['ALI','ALI',7],f'leaderboard did not persist: {persisted}'
    print('NEW REQUEST REGRESSIONS PASS: boundaries, rollback, parallax, username and local leaderboard')
finally:driver.quit()
