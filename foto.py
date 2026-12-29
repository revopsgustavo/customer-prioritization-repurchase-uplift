import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--no-sandbox'])
 t=b.new_page(viewport={'width':1440,'height':1000})
 t.goto('http://localhost:8531')
 t.get_by_text('486',exact=True).first.wait_for()
 t.wait_for_timeout(1500)
 t.screenshot(path='painel.png')
 for name in ['Histórico UCI','Experimento Hillstrom']:
  t.get_by_role('tab',name=name).click()
 t.get_by_text('Exportar cenário').first.wait_for()
 b.close()
