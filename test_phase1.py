from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time

options = Options()
options.add_argument('-headless')
options.binary_location = '/snap/firefox/7766/usr/lib/firefox/firefox'
service = Service(executable_path='/home/ali/flappy-canvas/geckodriver')
driver = webdriver.Firefox(options=options, service=service)
try:
    driver.get('http://127.0.0.1:8765/')
    time.sleep(0.25)
    immediate_vy = driver.execute_script("""
        window.__game.startPlaying();
        window.dispatchEvent(new KeyboardEvent('keydown', {code: 'Space', bubbles: true}));
        return window.__game.bird.vy;
    """)
    if immediate_vy != -420:
        raise AssertionError(f'flap velocity should be -420, got {immediate_vy}')
    time.sleep(0.2)
    later_vy = driver.execute_script('return window.__game.bird.vy')
    if not later_vy > immediate_vy:
        raise AssertionError(f'gravity did not increase velocity: {immediate_vy} -> {later_vy}')
    errors = driver.execute_script('return window.__errors.slice()')
    if errors:
        raise AssertionError(f'console/runtime errors: {errors}')
    print(f'PHASE 1 PASS: flap={immediate_vy}, gravity_after_200ms={later_vy:.1f}, errors=0')
finally:
    driver.quit()
