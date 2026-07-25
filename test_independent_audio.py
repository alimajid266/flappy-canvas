from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time
options=Options();options.add_argument('-headless');options.binary_location='/snap/firefox/current/usr/lib/firefox/firefox'
driver=webdriver.Firefox(options=options,service=Service('/snap/bin/firefox.geckodriver'))
try:
    driver.get('http://127.0.0.1:8765/index.html');time.sleep(.25)
    driver.execute_script("localStorage.clear();location.reload()")
    time.sleep(.25)
    result=driver.execute_script("""
      const a=window.__game.sound,m=document.getElementById('music-toggle'),s=document.getElementById('sfx-toggle');
      if(!m||!s||!a.toggleMusic||!a.toggleSfx||!a.updateMusic)return null;
      m.click();const one=[a.musicMuted,a.sfxMuted,localStorage.getItem('flappyCanvas.musicMuted'),m.dataset.state,s.dataset.state];
      s.click();const two=[a.musicMuted,a.sfxMuted,localStorage.getItem('flappyCanvas.sfxMuted'),m.dataset.state,s.dataset.state];
      return [one,two,document.querySelector('.rail-audio')!==null];
    """)
    assert result==[[True,False,'true','off','on'],[True,True,'true','off','off'],True],result
    driver.refresh();time.sleep(.25)
    persisted=driver.execute_script("return [window.__game.sound.musicMuted,window.__game.sound.sfxMuted]")
    assert persisted==[True,True],persisted
    driver.execute_script("localStorage.clear();location.reload()")
    time.sleep(.25)
    initial=driver.execute_script("return [window.__game.sound.context===null,window.__game.machine.name,window.__errors.slice()]")
    assert initial==[True,'MENU',[]],initial
    driver.find_element('id','sfx-toggle').click();driver.find_element('id','sfx-toggle').click()
    scheduled=driver.execute_script("""
      const a=window.__game.sound;a.nextMusicTime=0;a.musicStep=0;a.updateMusic();const first=a.musicStep;a.updateMusic();
      return [a.context!==null,first,a.musicStep,a.musicBus.gain.value,a.sfxBus.gain.value,window.__errors.slice()];
    """)
    assert scheduled[0] and scheduled[1]>0 and scheduled[1]==scheduled[2] and scheduled[3:]==[1,1,[]],scheduled
    driver.find_element('id','music-toggle').click()
    music_only_off=driver.execute_script("return [__game.sound.musicMuted,__game.sound.sfxMuted,__game.sound.musicBus.gain.value,__game.sound.sfxBus.gain.value]")
    assert music_only_off==[True,False,0,1],music_only_off
    driver.find_element('id','sfx-toggle').click()
    both_off=driver.execute_script("return [__game.sound.musicMuted,__game.sound.sfxMuted,__game.sound.musicBus.gain.value,__game.sound.sfxBus.gain.value]")
    assert both_off==[True,True,0,0],both_off
    print('FLAPPY INDEPENDENT AUDIO PASS:',result,persisted,scheduled,music_only_off,both_off)
finally: driver.quit()
