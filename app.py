from playwright.sync_api import sync_playwright
import re
import requests

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        accept_downloads=True,
        locale="pt-BR",
    )
    page = context.new_page()
    page.set_default_timeout(30000) # 30s para ações/waits
    page.set_default_navigation_timeout(60000) # 60s para navegações
    preco_caiu = False
    while preco_caiu == False:
        # Navegar até o site
        page.goto('https://nikeclone-devaprender.netlify.app/',wait_until='domcontentloaded')
        
        chat_id = '-5008990385'
        
        def send_telegram_alert(chat_id, product_name, price, url):
            try:
                text = f"Alerta: {product_name} caiu para R$ {price:.2f}\nLink: {url}"
                requests.post(
                    f"https://api.telegram.org/bot8101178951:AAH7ZemD1W4eHJXKqJdey6-1lG0vV7312wM/sendMessage",
                    data={"chat_id": chat_id, "text": text},
                    timeout=10,
                )
            except Exception as e:
                print("Erro ao enviar Telegram:", e)
        
        # Encontrar o produto
        page.get_by_role('heading',level=3,name='Urban Drift Low').click()
        # Monitorar de 1 em 1 minuto o preço do produto
        preco = page.locator("#detail-price").inner_text()
        # Código gerado com IA para extrair o valor numérico do preço
        def extract_numeric_value(s: str):
            s = s.replace('\xa0', ' ').strip()
            m = re.search(r'[\d.,]+', s)
            if not m:
                return None
            num = m.group(0)
            if ',' in num and '.' in num:
                dec = ',' if num.rfind(',') > num.rfind('.') else '.'
                thou = '.' if dec == ',' else ','
            elif ',' in num:
                dec, thou = (',', '') if num.count(',') == 1 else ('', ',')
            else:
                dec, thou = ('.', '')
            if thou:
                num = num.replace(thou, '')
            if dec and dec != '.':
                num = num.replace(dec, '.')
            try:
                return float(num)
            except ValueError:
                return None

        preco_formatado = extract_numeric_value(preco)
        # Se cair abaixo de 400 reais, notificar via telegram
        if preco_formatado < 400:
            send_telegram_alert(chat_id,'Urban Drift Low',preco_formatado,page.url) 
            preco_caiu = True  
            page.wait_for_timeout(60000)
        else:
            page.wait_for_timeout(60000) 
    
    input('Digite ENTER para encerrar a automação')
    browser.close()