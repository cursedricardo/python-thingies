import sys
import cowsay

if len(sys.argv) < 2:
    print('ismini yaz lan zındık')
    sys.exit()

cikti = ' '.join(sys.argv[1:])

cowsay.tux('merhaba! ' + cikti)