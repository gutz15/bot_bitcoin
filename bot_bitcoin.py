import ssl
import json

import websocket
import bitstamp.client

import credentials

def cliente():
    trading_client = bitstamp.client.Trading(username=credentials.USER, 
                                            key=credentials.KEY,
                                            secret=credentials.SECRET)

def comprar(quantidade):
    trading_client = cliente()
    trading_client.buy.market.order(quantidade)

def vender(quantidade):
    trading_client = cliente()
    trading_client.sell.market.order(quantidade)

def ao_abrir(ws):
    print('abriu conexao!')

    json_subscribe = '''
{
    "event": "bts:subscribe",
    "data": {
        "channel": "live_trades_btcusd"
    }
}
'''

    ws.send(json_subscribe)

def ao_fechar(ws):
    print('conexao fechou!')

def erro(ws, erro):
    print("Deu erro", repr(erro))

def receber_mensagens(ws, mensagem):
    mensagem = json.loads(mensagem)
    price = mensagem['data']['price']
    print(price)

    if price > 9000:
        vender()
    elif price < 8100:
        comprar()
    else:
        print('aguardar')

if __name__ == '__main__':
    ws = websocket.WebSocketApp("wss://ws.bitstamp.net.",
                                on_open=ao_abrir,
                                on_close=ao_fechar,
                                on_message=receber_mensagens,
                                on_error=erro)
    
    ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})