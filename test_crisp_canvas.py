from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
ROOT='/home/ali/flappy-canvas'
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/7766/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service(ROOT+'/geckodriver'))
try:
    driver.set_window_size(1280,900);driver.get('http://127.0.0.1:8765/');time.sleep(.2)
    result=driver.execute_script("""
      const c=document.getElementById('game'),t=c.getContext('2d').getTransform(),dpr=window.devicePixelRatio||1;
      return [c.width,c.height,c.clientWidth,c.clientHeight,dpr,t.a,t.d,getComputedStyle(c).imageRendering];
    """)
    w,h,cw,ch,dpr,sx,sy,rendering=result
    assert abs(w-cw*dpr)<=2 and abs(h-ch*dpr)<=2 and sx>1 and sy>1,result
    assert rendering=='auto',f'CSS is forcing low-resolution nearest-neighbor scaling: {result}'
    print('CRISP RESPONSIVE CANVAS PASS:',result)
finally:driver.quit()
