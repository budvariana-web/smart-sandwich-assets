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
    c.setFont(font, size)
    c.setFillColor(colour)
    c.drawCentredString(W / 2, y, text)

def max_centered(text, y, preferred_size, font='Arial-Bold', colour=black, side=38):
    size = min(preferred_size, preferred_size * (W - side * 2) / stringWidth(text, font, preferred_size))
    centered(text, y, size, font, colour)

def calendar_icon(x, y):
    c.setStrokeColor(HexColor('#1c69d4')); c.setLineWidth(2)
    c.rect(x - 14, y - 12, 28, 24, fill=0, stroke=1); c.line(x - 14, y + 5, x + 14, y + 5)
    c.line(x - 7, y + 16, x - 7, y + 8); c.line(x + 7, y + 16, x + 7, y + 8)

def odometer_icon(x, y):
    c.setStrokeColor(HexColor('#1c69d4')); c.setLineWidth(2)
    c.circle(x, y, 14, fill=0, stroke=1); c.line(x, y, x + 8, y + 7); c.circle(x, y, 2, fill=1, stroke=0)

def power_icon(x, y):
    c.setFillColor(HexColor('#138a43'))
    p = c.beginPath(); p.moveTo(x + 3, y + 16); p.lineTo(x - 12, y - 2); p.lineTo(x - 2, y - 2)
    p.lineTo(x - 5, y - 16); p.lineTo(x + 13, y + 4); p.lineTo(x + 3, y + 4); p.close()
    c.drawPath(p, fill=1, stroke=0)

def battery_icon(x, y):
    c.setStrokeColor(HexColor('#138a43')); c.setLineWidth(2)
    c.rect(x - 16, y - 10, 30, 20, fill=0, stroke=1); c.rect(x + 14, y - 4, 4, 8, fill=1, stroke=0)
    c.setFillColor(HexColor('#138a43')); c.rect(x - 13, y - 7, 18, 14, fill=1, stroke=0)

# Priority 1: sale signal, deliberately dominant at a glance.
c.setFillColor(HexColor('#e00018')); c.rect(10 * 2.83465, H - 202, W - 20 * 2.83465, 173, fill=1, stroke=0)
max_centered('PRODAJE SE', H - 148, 94, 'Arial-Bold', white)

# Priority 2: what is being sold, electric identity and price.
max_centered('VOLKSWAGEN', H - 248, 48, 'Arial-Bold', HexColor('#1c69d4'))
max_centered('e-up!', H - 327, 86, 'Arial', black)
max_centered('ELEKTRIČNI POGON', H - 373, 35, 'Arial-Bold', HexColor('#138a43'))
# Currency mark: 25% smaller than the amount and colour-highlighted.
amount = '7 400'
amount_size = 100
symbol_size = amount_size * 0.75
symbol_width = stringWidth('€', 'Arial-Bold', symbol_size)
gap = 14
amount_width = stringWidth(amount, 'Arial-Bold', amount_size)
price_x = (W - symbol_width - gap - amount_width) / 2
c.setFont('Arial-Bold', symbol_size); c.setFillColor(HexColor('#138a43')); c.drawString(price_x, H - 475, '€')
c.setFont('Arial-Bold', amount_size); c.setFillColor(HexColor('#1c69d4')); c.drawString(price_x + symbol_width + gap, H - 475, amount)
centered('110-140 km  •  STVARNI DOMET', H - 505, 19, 'Arial-Bold', HexColor('#138a43'))

# Priority 3: a vertical pictogram column sits left of the QR code.
facts = [(H - 540, calendar_icon, '2014', 24), (H - 591, odometer_icon, '82 000 km', 21), (H - 642, power_icon, '60 kW / 82 hp', 17), (H - 693, battery_icon, '18 kWh / 16.8', 16)]
for y, icon, value, size in facts:
    icon(88, y)
    c.setFont('Arial-Bold', size); c.setFillColor(black)
    c.drawString(120, y - size / 3, value)

# QR occupies the right half; contact stays prominent across the full bottom width.
c.drawImage(str(QR), 330, H - 727, 200, 200, mask='auto')
centered('SKENIRAJTE ZA DETALJNU PONUDU', H - 750, 13, 'Arial-Bold')
centered('+382 67 354 112', H - 780, 30, 'Arial-Bold')
centered('Telefon  -  Viber  -  WhatsApp', H - 806, 19, 'Arial')
c.save()
print(OUT)
