"""QR code linking the poster to this repository."""
import segno
q = segno.make('https://github.com/kaoreill/nykredit-process-mining', error='m')
q.save('figures/qr.svg', scale=10, border=0, dark='#101b3b')
s = open('figures/qr.svg').read().replace('class="segno">', 'viewBox="0 0 330 330" class="segno">', 1)
open('figures/qr.svg', 'w').write(s)
