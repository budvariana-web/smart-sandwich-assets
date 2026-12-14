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
c.setStrokeColor(black); c.setLineWidth(3); c.rect(10 * 2.83465, 10 * 2.83465, W - 20 * 2.83465, H - 20 * 2.83465)

def centered(text, y, size, font='Arial', colour=black):
    c.setFont(font, size); c.setFillColor(colour)
    c.drawCentredString(W / 2, y, text)

centered('VOLKSWAGEN', H - 75, 16, 'Arial-Bold', HexColor('#1c69d4'))
centered('e-up!', H - 137, 48, 'Arial')
centered('2014  -  82 000 km  -  ELECTRIC', H - 170, 18, 'Arial-Bold')
centered('EUR 8 000', H - 232, 50, 'Arial-Bold')
c.drawImage(str(QR), (W - 290) / 2, H - 535, 290, 290, mask='auto')
centered('SCAN FOR DETAILS / SKENIRAJTE ZA DETALJE', H - 560, 13, 'Arial-Bold')
c.setStrokeColor(HexColor('#888888')); c.setLineWidth(.6); c.line(68, H - 587, W - 68, H - 587)
centered('18 kWh (16.8 kWh usable)', H - 615, 16)
centered('Real range / realni domet: 110-140 km', H - 644, 16)
centered('60 kW / 82 hp  -  Registered to 12/2026', H - 673, 16)
c.line(68, H - 693, W - 68, H - 693)
centered('+382 67 354 112', H - 742, 21, 'Arial-Bold')
centered('Phone  -  Viber  -  WhatsApp', H - 766, 14)
c.save()
print(OUT)
