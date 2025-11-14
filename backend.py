# REQUISITA E EXTRAI PARTE ÚTIL DE https://latin-dictionary.net/search/latin/PALAVRA

# REQUISITADOR PYTHON
# LPLA-br 14/11/2025

from html.parser import HTMLParser
import urllib.request
import argparse
import sys

class TratadorHTMLLatino( HTMLParser ):
    def handle_starttag( self, tag, attrs ):
        pass

    def handle_data( self, data ):
        print( data )
        pass

    def handle_endtag( self, tag ):
        pass

tratador = argparse.ArgumentParser( prog="latin-dictionary CLI",
                                   description='busque tradução em Inglês para palavras Latinas. use grep(1) para filtrar',
                                   epilog='Todos os créditos à API servidora de text/html em: https://latin-dictionary.net')

tratador.add_argument( 'palavralatina' ) # argumento posicional
tratador.add_argument( '-r', '--requisitar', action="store_true" )

argumentos = tratador.parse_args()

if not isinstance(argumentos.palavralatina, str) :
    print( "argumento da palavralatina não string", file=sys.stderr )
    exit(1)


url = 'https://latin-dictionary.net/search/latin/' + argumentos.palavralatina
print(argumentos.palavralatina)

if argumentos.requisitar :
    with urllib.request.urlopen(url) as response:
        html_bytedata = response.read()
        html = html_bytedata.decode('utf-8')

        tratadorLatino = TratadorHTMLLatino()

        # A PARTIR DAQUI PYTHON JOGA A BOLA
        # PARA O ADAPTADOR SHELLSCRIPT client.sh
        tratadorLatino.feed( html )
    exit(0)

