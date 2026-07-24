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
      const g=window.__game;g.startPlaying();g.score=9;g.togglePause();const l=g.paused.layout;
      if(!l.menu)return null;
      const inside=(b)=>b.x>=l.panel.x&&b.y>=l.panel.y&&b.x+b.width<=l.panel.x+l.panel.width&&b.y+b.height<=l.panel.y+l.panel.height;
      const handled=g.handleCanvasAction(l.menu.x+l.menu.width/2,l.menu.y+l.menu.height/2);
      return [g.paused.style,l.panel,l.resume,l.menu,inside(l.resume),inside(l.menu),handled,g.machine.name,g.score];
    """)
    assert result is not None,'pause card has no Main Menu action'
    style,panel,resume,menu,resume_inside,menu_inside,handled,state,score=result
    assert style=='pause-menu-card' and panel['width']<=270 and panel['height']<=225,result
    assert resume_inside and menu_inside and handled and state=='MENU' and score==0,result
    print('PAUSE RESUME + MAIN MENU CARD PASS:',result)
finally:driver.quit()
