from pathlib import Path
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'print' / 'VW-e-up-sale-plate.pdf'
QR = ROOT / 'print-qr.png'
OUT.parent.mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', 'C:/Windows/Fonts/arialbd.ttf'))
W, H = A4
c = Canvas(str(OUT), pagesize=A4)
c.setTitle('Volkswagen e-up! — QR sale plate')
c.setStrokeColor(black); c.setLineWidth(2.4); c.rect(10 * 2.83465, 10 * 2.83465, W - 20 * 2.83465, H - 20 * 2.83465)

def centered(text, y, size, font='Arial', colour=black):
    c.setFont(font, size); c.setFillColor(colour)
    c.drawCentredString(W / 2, y, text)

# Priority 1: sale signal, deliberately dominant at a glance.
c.setFillColor(HexColor('#e00018')); c.rect(10 * 2.83465, H - 172, W - 20 * 2.83465, 143, fill=1, stroke=0)
centered('PRODAJE SE', H - 125, 48, 'Arial-Bold', white)

# Priority 2: what is being sold, electric identity and price.
centered('VOLKSWAGEN', H - 208, 17, 'Arial-Bold', HexColor('#1c69d4'))
centered('e-up!', H - 270, 54, 'Arial')
centered('ELEKTRIČNI AUTOMOBIL', H - 302, 19, 'Arial-Bold', HexColor('#138a43'))
c.setFillColor(HexColor('#111111')); c.rect(57, H - 394, W - 114, 63, fill=1, stroke=0)
centered('EUR 8 000', H - 374, 40, 'Arial-Bold', white)

# Priority 3: compact facts for an attentive reader.
c.setStrokeColor(HexColor('#8a8a8a')); c.setLineWidth(.7)
c.line(57, H - 420, W - 57, H - 420); c.line(57, H - 467, W - 57, H - 467)
c.line(W / 2, H - 420, W / 2, H - 467)
centered('2014    |    82 000 km', H - 448, 17, 'Arial-Bold')
centered('110-140 km realni domet', H - 497, 17, 'Arial-Bold', HexColor('#1c69d4'))
centered('18 kWh (16.8 kWh iskoristivo)    |    60 kW / 82 hp', H - 524, 14, 'Arial')

# The QR uses the remaining central area at a practical scan size.
c.drawImage(str(QR), (W - 230) / 2, H - 740, 230, 230, mask='auto')
centered('SKENIRAJTE ZA DETALJNU PONUDU', H - 765, 13, 'Arial-Bold')
centered('+382 67 354 112', H - 784, 20, 'Arial-Bold')
centered('Telefon  -  Viber  -  WhatsApp', H - 806, 13, 'Arial')
c.save()
print(OUT)
