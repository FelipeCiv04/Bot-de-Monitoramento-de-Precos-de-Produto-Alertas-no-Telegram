# Bot de Monitoramento de Preços + Alertas no Telegram

Este projeto é um bot em Python que monitora o preço de um produto em uma página web e envia uma notificação para o Telegram quando o valor cai abaixo de um limite definido.

## O que este projeto faz

O script:
- abre um navegador automático usando Playwright;
- acessa uma página de produto;
- localiza o preço exibido na página;
- extrai o valor numérico do texto;
- compara o preço com um limite pré-definido;
- envia uma mensagem para o Telegram quando o preço atinge a condição desejada.

Em outras palavras, ele funciona como um monitor de promoções simples, útil para acompanhar quedas de preço de produtos específicos.

## Para que serve

Este bot pode ser usado para:
- acompanhar ofertas e promoções;
- receber alertas instantâneos quando um produto fica mais barato;
- automatizar a monitoração de preços sem precisar ficar revisando o site manualmente.

## Como usar

1. Instale as dependências:
   ```bash
   pip install playwright requests
   ```

2. Instale o navegador Chromium para o Playwright:
   ```bash
   playwright install chromium
   ```

3. Ajuste no código:
   - o link da página do produto;
   - o nome do produto;
   - o valor limite de preço;
   - o token do bot do Telegram;
   - o ID do chat onde as mensagens serão enviadas.

4. Execute o script:
   ```bash
   python app.py
   ```

## Tecnologias utilizadas

- Python
- Playwright
- Requests
- Telegram Bot API
- Regex para extração de valores numéricos

## Observações importantes

- O projeto é um exemplo inicial e pode precisar de ajustes conforme o site mudar sua estrutura HTML.
- Os seletores usados no código podem precisar ser atualizados se a página for alterada.
- O bot usa um token e um chat ID fixos, então é importante configurá-los corretamente.

## Descrição curta para o GitHub

Bot em Python para monitorar preços de produtos em sites e enviar alertas para o Telegram quando ocorrer uma promoção.
